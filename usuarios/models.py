from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db import models
# Create your models here.

class Rol(models.Model):
    nombre_rol = models.CharField(max_length=30, unique=True)
    descripcion = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.nombre_rol

class Usuario(AbstractUser):
    TIPOS_ID = [
        ("CC", "Cédula de ciudadanía"),
        ("CE", "Cédula de extranjería"),
        ("TI", "Tarjeta de identidad"),
        ("PAS", "Pasaporte"),
    ]

    email = models.EmailField(unique=True)
    rol = models.ForeignKey(
        Rol,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="usuarios",
    )
    tipo_identificacion = models.CharField(
        max_length=3, choices=TIPOS_ID, blank=True
    )
    numero_identificacion = models.CharField(
        max_length=20, unique=True, null=True, blank=True
    )

    def __str__(self):
        return self.get_full_name() or self.username