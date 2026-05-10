from rest_framework import serializers
from .models import Mascota

class MascotaSerializer(serializers.ModelSerializer):

    dueno_nombre = serializers.CharField(
        source='dueno.nombre',
        read_only=True
    )

    class Meta:
        model = Mascota
        fields = '__all__'