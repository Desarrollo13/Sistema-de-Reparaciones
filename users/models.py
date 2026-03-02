from django.contrib.auth.models import User
from django.db import models

class Perfil(models.Model):
    ROL_CHOICES = (
        ('admin', 'Administrador'),
        ('tecnico', 'Técnico'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rol = models.CharField(max_length=20, choices=ROL_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.rol}"