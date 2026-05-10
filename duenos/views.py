from rest_framework import generics
from .models import Dueno
from .serializers import DuenoSerializer

class DuenoListCreateView(generics.ListCreateAPIView):

    queryset = Dueno.objects.all()
    serializer_class = DuenoSerializer


class DuenoDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Dueno.objects.all()
    serializer_class = DuenoSerializer