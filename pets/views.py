from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Pet
from .serializers import PetSerializer


class PetViewSet(viewsets.ModelViewSet):
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Pet.objects.all().order_by('name')

        owner = self.request.query_params.get('owner')
        species = self.request.query_params.get('species')

        if owner:
            queryset = queryset.filter(owner_id=owner)

        if species:
            queryset = queryset.filter(species=species)

        return queryset

    def perform_create(self, serializer):
        serializer.save()