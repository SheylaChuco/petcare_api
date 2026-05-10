from rest_framework import generics, filters
from .models import Mascota
from .serializers import MascotaSerializer

class MascotaListCreateView(generics.ListCreateAPIView):

    queryset = Mascota.objects.all()
    serializer_class = MascotaSerializer

    filter_backends = [filters.SearchFilter]

    search_fields = ['nombre', 'especie']


class MascotaDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Mascota.objects.all()
    serializer_class = MascotaSerializer