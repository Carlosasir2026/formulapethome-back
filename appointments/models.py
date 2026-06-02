from django.db import models
from django.contrib.auth.models import User
from pets.models import Pet


class Appointment(models.Model):

    class Status(models.TextChoices):
        PENDING = 'pending', 'Pendiente'
        CONFIRMED = 'confirmed', 'Confirmada'
        COMPLETED = 'completed', 'Completada'
        CANCELLED = 'cancelled', 'Cancelada'

    class AppointmentType(models.TextChoices):
        FIRST_VISIT = 'first_visit', 'Primera consulta'
        FOLLOW_UP = 'follow_up', 'Seguimiento'
        DIET_REVIEW = 'diet_review', 'Revisión de dieta'
        OTHER = 'other', 'Otro'

    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    professional = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='professional_appointments'
    )

    appointment_type = models.CharField(
        max_length=30,
        choices=AppointmentType.choices,
        default=AppointmentType.FIRST_VISIT
    )

    status = models.CharField(
        max_length=30,
        choices=Status.choices,
        default=Status.PENDING
    )

    scheduled_at = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(default=30)

    reason = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'cita'
        verbose_name_plural = 'citas'
        ordering = ['-scheduled_at']

    def __str__(self):
        return f"{self.pet.name} - {self.scheduled_at:%d/%m/%Y %H:%M}"