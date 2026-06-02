from django.db import models
from django.contrib.auth.models import User


class Pet(models.Model):

    class Species(models.TextChoices):
        DOG = 'dog', 'Perro'
        CAT = 'cat', 'Gato'
        OTHER = 'other', 'Otro'

    class Sex(models.TextChoices):
        MALE = 'male', 'Macho'
        FEMALE = 'female', 'Hembra'
        UNKNOWN = 'unknown', 'No indicado'

    class BodyCondition(models.TextChoices):
        THIN = 'thin', 'Delgado'
        IDEAL = 'ideal', 'Ideal'
        OVERWEIGHT = 'overweight', 'Sobrepeso'

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='pets'
    )

    name = models.CharField(max_length=255)
    species = models.CharField(max_length=20, choices=Species.choices)
    breed = models.CharField(max_length=100, blank=True)
    sex = models.CharField(
        max_length=20,
        choices=Sex.choices,
        default=Sex.UNKNOWN
    )

    birth_date = models.DateField(null=True, blank=True)

    weight_kg = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    body_condition = models.CharField(
        max_length=20,
        choices=BodyCondition.choices,
        blank=True
    )

    allergies = models.TextField(blank=True)
    diseases = models.TextField(blank=True)
    medication = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    photo_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'mascota'
        verbose_name_plural = 'mascotas'
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.get_species_display()})"