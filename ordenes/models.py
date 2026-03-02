from django.db import models
from django.contrib.auth.models import User
from simple_history.models import HistoricalRecords

from equipos.models import Equipo


class OrdenReparacion(models.Model):

    # ==========================
    # ESTADOS (CONSTANTES)
    # ==========================
    RECIBIDO = 'recibido'
    DIAGNOSTICO = 'diagnostico'
    REPARACION = 'reparacion'
    LISTO = 'listo'
    ENTREGADO = 'entregado'

    ESTADO_CHOICES = [
        (RECIBIDO, 'Recibido'),
        (DIAGNOSTICO, 'En diagnóstico'),
        (REPARACION, 'En reparación'),
        (LISTO, 'Listo'),
        (ENTREGADO, 'Entregado'),
    ]

    # ==========================
    # CAMPOS
    # ==========================
    equipo = models.ForeignKey(
        Equipo,
        on_delete=models.CASCADE,
        related_name='ordenes'
    )

    tecnico = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='ordenes'
    )

    descripcion_falla = models.TextField()
    diagnostico = models.TextField(blank=True, null=True)

    costo_total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default=RECIBIDO
    )

    creada_en = models.DateTimeField(auto_now_add=True)
    actualizada_en = models.DateTimeField(auto_now=True)

    # ==========================
    # AUDITORÍA
    # ==========================
    history = HistoricalRecords()

    # ==========================
    # MÉTODOS DE NEGOCIO
    # ==========================
    def total_pagado(self):
        return sum(p.monto for p in self.pagos.all())

    def saldo_pendiente(self):
        return self.costo_total - self.total_pagado()

    def esta_pagada(self):
        return self.saldo_pendiente() <= 0

    def __str__(self):
        return f"Orden #{self.id} - {self.equipo}"