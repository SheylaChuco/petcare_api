from django.db import models
from duenos.models import Dueno

class Mascota(models.Model):

    nombre = models.CharField(max_length=100)

    especie = models.CharField(max_length=100)

    edad = models.IntegerField()

    dueno = models.ForeignKey(
        Dueno,
        on_delete=models.CASCADE,
        related_name='mascotas'
    )

    def __str__(self):
        return self.nombre