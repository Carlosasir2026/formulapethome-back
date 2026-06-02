from rest_framework import serializers
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    pet_name = serializers.CharField(source='pet.name', read_only=True)
    professional_username = serializers.CharField(
        source='professional.username',
        read_only=True
    )

    class Meta:
        model = Appointment
        fields = [
            'id',
            'pet',
            'pet_name',
            'professional',
            'professional_username',
            'appointment_type',
            'status',
            'scheduled_at',
            'duration_minutes',
            'reason',
            'notes',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]