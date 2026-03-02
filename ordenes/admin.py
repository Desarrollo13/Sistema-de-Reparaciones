from django.contrib import admin
from django.core.exceptions import ValidationError
from notificaciones.utils import notificar

from .models import OrdenReparacion
from pagos.models import Pago


# ==========================
# INLINE DE PAGOS
# ==========================
class PagoInline(admin.TabularInline):
    model = Pago
    extra = 0

    def has_add_permission(self, request, obj=None):
        # Técnicos NO pueden agregar pagos
        if request.user.groups.filter(name='Tecnicos').exists():
            return False
        return True

    def has_change_permission(self, request, obj=None):
        # Técnicos NO pueden modificar pagos
        if request.user.groups.filter(name='Tecnicos').exists():
            return False
        return True

    def has_delete_permission(self, request, obj=None):
        # Técnicos NO pueden borrar pagos
        if request.user.groups.filter(name='Tecnicos').exists():
            return False
        return True


# ==========================
# ORDEN DE REPARACIÓN
# ==========================
@admin.register(OrdenReparacion)
class OrdenReparacionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'equipo',
        'tecnico',
        'estado',
        'costo_total',
        'creada_en',
    )

    list_filter = ('estado',)
    readonly_fields = ('creada_en', 'actualizada_en')
    inlines = [PagoInline]

    # ----------------------
    # SOLO VER SUS ÓRDENES (TÉCNICO)
    # ----------------------
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.groups.filter(name='Tecnicos').exists():
            return qs.filter(tecnico=request.user)
        return qs

    # ----------------------
    # CAMPOS BLOQUEADOS POR ROL
    # ----------------------
    def get_readonly_fields(self, request, obj=None):
        ro = list(self.readonly_fields)

        # Técnico: solo diagnóstico y estado
        if request.user.groups.filter(name='Tecnicos').exists():
            ro += [
                'equipo',
                'tecnico',
                'costo_total',
            ]

        # Recepción: no puede tocar costo
        if request.user.groups.filter(name='Recepcion').exists():
            ro += ['costo_total']

        return ro

    # ----------------------
    # OCULTAR PAGOS AL TÉCNICO
    # ----------------------
    def get_inline_instances(self, request, obj=None):
        if request.user.groups.filter(name='Tecnicos').exists():
            return []
        return super().get_inline_instances(request, obj)

    # ----------------------
    # FLUJO DE ESTADOS POR ROL
    # ----------------------
    def formfield_for_choice_field(self, db_field, request, **kwargs):
        if db_field.name == "estado":

            if request.user.groups.filter(name='Tecnicos').exists():
                kwargs["choices"] = [
                    (OrdenReparacion.DIAGNOSTICO, 'En diagnóstico'),
                    (OrdenReparacion.REPARACION, 'En reparación'),
                    (OrdenReparacion.LISTO, 'Listo'),
                ]

            elif request.user.groups.filter(name='Recepcion').exists():
                kwargs["choices"] = [
                    (OrdenReparacion.RECIBIDO, 'Recibido'),
                    (OrdenReparacion.ENTREGADO, 'Entregado'),
                ]

        return super().formfield_for_choice_field(db_field, request, **kwargs)

    # ----------------------
    # VALIDACIONES DE NEGOCIO
    # ----------------------
    def save_model(self, request, obj, form, change):

        # Detectar cambios
        estado_anterior = None
        tecnico_anterior = None

        if change:
            original = OrdenReparacion.objects.get(pk=obj.pk)
            estado_anterior = original.estado
            tecnico_anterior = original.tecnico

        # ❌ Recepción NO puede entregar con saldo
        if request.user.groups.filter(name='Recepcion').exists():
            if obj.estado == OrdenReparacion.ENTREGADO and obj.saldo_pendiente() > 0:
                raise ValidationError(
                    "❌ No se puede entregar una orden con saldo pendiente"
                )

        super().save_model(request, obj, form, change)

    # ==========================
    # 🔔 NOTIFICACIONES
    # ==========================

        # Técnico asignado
        if obj.tecnico and tecnico_anterior != obj.tecnico:
            notificar(
                obj.tecnico,
                f"🛠 Nueva orden asignada: #{obj.id}"
            )

        # Cambio de estado
        if estado_anterior and estado_anterior != obj.estado:

            if obj.estado == OrdenReparacion.DIAGNOSTICO:
                notificar(obj.tecnico, f"🔍 Orden #{obj.id} en diagnóstico")

            elif obj.estado == OrdenReparacion.REPARACION:
                notificar(obj.tecnico, f"🔧 Orden #{obj.id} en reparación")

            elif obj.estado == OrdenReparacion.LISTO:
                notificar(obj.tecnico, f"✅ Orden #{obj.id} lista para entregar")

            elif obj.estado == OrdenReparacion.ENTREGADO:
                notificar(obj.tecnico, f"📦 Orden #{obj.id} entregada")

    # ----------------------
    # MÉTRICAS
    # ----------------------
    def total_pagado(self, obj):
        return obj.total_pagado()
    total_pagado.short_description = 'Pagado'

    def saldo(self, obj):
        return obj.saldo_pendiente()
    saldo.short_description = 'Saldo'