from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    
    class Roles(models.TextChoices):
        ADMIN = 'ADMIN', 'Administrador'
        TRABAJADOR = 'TRABAJADOR', 'Trabajador'

    # Campo base para el rol
    role = models.CharField(
        max_length=50, 
        choices=Roles.choices, 
        default=Roles.TRABAJADOR
    )
    
    # Otros campos que puedas necesitar para un trabajador
    telefono = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.get_full_name() or self.username