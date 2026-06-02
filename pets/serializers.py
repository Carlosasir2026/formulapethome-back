from rest_framework import serializers
from .models import Pet


class PetSerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Pet
        fields = [
            'id',
            'owner',
            'owner_username',
            'name',
            'species',
            'breed',
            'sex',
            'birth_date',
            'weight_kg',
            'body_condition',
            'allergies',
            'diseases',
            'medication',
            'notes',
            'photo_url',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]