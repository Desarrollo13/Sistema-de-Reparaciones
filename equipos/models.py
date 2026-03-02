from django.db import models
from cliente.models import Cliente 

class Equipo(models.Model):
    TIPO_EQUIPO_CHOICES = [
        ('laptop', 'Laptop'),
        ('celular', 'Celular'),
        ('electrodomestico', 'Electrodoméstico'),
        ('lavadora', 'Lavadora'),
        ('otro', 'Otro'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=50, choices=TIPO_EQUIPO_CHOICES)
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    numero_serie = models.CharField(max_length=100, blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.tipo} - {self.marca} {self.modelo}"