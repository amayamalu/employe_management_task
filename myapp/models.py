from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom user model for authentication
class User(AbstractUser):
    # Additional fields if needed
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.username


# Model for Dynamic Form Fields
class FormField(models.Model):
    FIELD_TYPES = [
        ('text', 'Text'),
        ('number', 'Number'),
        ('date', 'Date'),
        ('password', 'Password'),
        ('email', 'Email'),
    ]
    
    label = models.CharField(max_length=255)
    field_type = models.CharField(max_length=20, choices=FIELD_TYPES)
    order = models.PositiveIntegerField(default=0)  # For drag-and-drop ordering

    def __str__(self):
        return f"{self.label} ({self.field_type})"


# Employee Model storing dynamic field values
class Employee(models.Model):
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Employee ID: {self.id}"


# Store values for each dynamic field for each employee
class EmployeeFieldValue(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='field_values')
    field = models.ForeignKey(FormField, on_delete=models.CASCADE)
    value = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.field.label}: {self.value}"
