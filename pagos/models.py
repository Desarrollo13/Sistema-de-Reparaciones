from django.db import models
from ordenes.models import OrdenReparacion

class Pago(models.Model):
    METODO_PAGO_CHOICES = [
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
        ('mercado_pago', 'Mercado Pago'),
        ('transferencia', 'Transferencia'),
    ]

    orden = models.ForeignKey(
        OrdenReparacion,
        on_delete=models.CASCADE,
        related_name='pagos'
    )
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    metodo = models.CharField(max_length=50, choices=METODO_PAGO_CHOICES)
    fecha_pago = models.DateTimeField(auto_now_add=True)
    referencia = models.CharField(max_length=150, blank=True, null=True)

    def __str__(self):
        return f"{self.metodo} - {self.monto}"