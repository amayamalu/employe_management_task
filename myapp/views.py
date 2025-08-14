from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from .models import FormField, Employee, EmployeeFieldValue
from rest_framework import viewsets, permissions
from .serializers import (
    UserSerializer,
    RegisterSerializer,
    FormFieldSerializer,
    EmployeeSerializer,
    EmployeeCreateUpdateSerializer
)
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


# ----------------- FORM FIELD MANAGEMENT -----------------
class FormFieldListCreateView(generics.ListCreateAPIView):
    queryset = FormField.objects.all()
    serializer_class = FormFieldSerializer
    permission_classes = [permissions.IsAuthenticated]


class FormFieldDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = FormField.objects.all()
    serializer_class = FormFieldSerializer
    permission_classes = [permissions.IsAuthenticated]


# ----------------- EMPLOYEE CRUD -----------------
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all().order_by('-created_at')
    serializer_class = EmployeeCreateUpdateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)