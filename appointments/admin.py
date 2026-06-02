from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'pet',
        'professional',
        'appointment_type',
        'status',
        'scheduled_at',
        'duration_minutes'
    )

    list_filter = (
        'status',
        'appointment_type',
        'scheduled_at'
    )

    search_fields = (
        'pet__name',
        'professional__username',
        'reason'
    )