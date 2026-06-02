from django.contrib import admin
from .models import Pet


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'owner',
        'species',
        'breed',
        'weight_kg',
        'created_at'
    )

    list_filter = (
        'species',
        'sex',
        'body_condition'
    )

    search_fields = (
        'name',
        'owner__username',
        'owner__email',
        'breed'
    )