from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Appointment
from .serializers import AppointmentSerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.is_staff or user.is_superuser:
            queryset = Appointment.objects.all().order_by('-scheduled_at')
        else:
            queryset = Appointment.objects.filter(pet__owner=user).order_by('-scheduled_at')

        pet = self.request.query_params.get('pet')
        professional = self.request.query_params.get('professional')
        status = self.request.query_params.get('status')
        appointment_type = self.request.query_params.get('appointment_type')

        if pet:
            queryset = queryset.filter(pet_id=pet)

        if professional and (user.is_staff or user.is_superuser):
            queryset = queryset.filter(professional_id=professional)

        if status:
            queryset = queryset.filter(status=status)

        if appointment_type:
            queryset = queryset.filter(appointment_type=appointment_type)

        return queryset