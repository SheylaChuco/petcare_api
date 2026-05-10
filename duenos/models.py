from django.db import models

class Dueno(models.Model):

    nombre = models.CharField(max_length=100)

    telefono_contacto = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre