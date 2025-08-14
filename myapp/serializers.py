from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import FormField, Employee, EmployeeFieldValue

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "phone_number", "profile_picture"]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):
        user = User(
            username=validated_data["username"],
            email=validated_data.get("email", "")
        )
        user.set_password(validated_data["password"])
        user.save()
        return user


# ----------------- FORM FIELD SERIALIZER -----------------
class FormFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = FormField
        fields = ["id", "label", "field_type"]


# ----------------- EMPLOYEE SERIALIZERS -----------------
class EmployeeFieldValueSerializer(serializers.ModelSerializer):
    field_label = serializers.CharField(source="field.label", read_only=True)
    field_type = serializers.CharField(source="field.field_type", read_only=True)

    class Meta:
        model = EmployeeFieldValue
        fields = ["id", "field", "field_label", "field_type", "value"]


class EmployeeSerializer(serializers.ModelSerializer):
    field_values = EmployeeFieldValueSerializer(many=True, read_only=True)
    created_by_name = serializers.CharField(source="created_by.username", read_only=True)

    class Meta:
        model = Employee
        fields = ["id", "created_by", "created_by_name", "created_at", "field_values"]


class EmployeeCreateUpdateSerializer(serializers.ModelSerializer):
    field_values = EmployeeFieldValueSerializer(many=True, write_only=True)

    class Meta:
        model = Employee
        fields = ["id", "field_values"]

    def create(self, validated_data):
        field_values_data = validated_data.pop("field_values")
        employee = Employee.objects.create(**validated_data)
        for fv in field_values_data:
            EmployeeFieldValue.objects.create(employee=employee, **fv)
        return employee

    def update(self, instance, validated_data):
        field_values_data = validated_data.pop("field_values", [])
        instance.save()

        # Update existing or create new
        for fv in field_values_data:
            field_obj = fv.get("field")
            value = fv.get("value", "")
            emp_field, created = EmployeeFieldValue.objects.get_or_create(
                employee=instance, field=field_obj
            )
            emp_field.value = value
            emp_field.save()

        return instance
