from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.contrib.auth.models import Group

from ordenes.models import OrdenReparacion
from notificaciones.models import Notificacion


# ==========================
# GUARDAR ESTADO ANTERIOR
# ==========================
@receiver(pre_save, sender=OrdenReparacion)
def guardar_estado_anterior(sender, instance, **kwargs):
    if instance.pk:
        instance._estado_anterior = (
            OrdenReparacion.objects
            .filter(pk=instance.pk)
            .values_list('estado', flat=True)
            .first()
        )
    else:
        instance._estado_anterior = None


# ==========================
# CREAR NOTIFICACIONES
# ==========================
@receiver(post_save, sender=OrdenReparacion)
def crear_notificaciones_orden(sender, instance, created, **kwargs):

    # 🧑‍🔧 ORDEN ASIGNADA A TÉCNICO
    if created and instance.tecnico:
        Notificacion.objects.create(
            usuario=instance.tecnico,
            titulo="Nueva orden asignada",
            mensaje=f"Se te asignó la orden #{instance.id}"
        )

    estado_anterior = getattr(instance, '_estado_anterior', None)

    # 🔄 SOLO SI CAMBIÓ EL ESTADO
    if estado_anterior != instance.estado:

        # ✅ LISTO → NOTIFICAR RECEPCIÓN
        if instance.estado == OrdenReparacion.LISTO:
            recepcion = Group.objects.get(name='Recepcion').user_set.all()
            for user in recepcion:
                Notificacion.objects.create(
                    usuario=user,
                    titulo="Orden lista",
                    mensaje=f"La orden #{instance.id} está lista para entregar"
                )

        # 📦 ENTREGADO → NOTIFICAR TÉCNICO
        if instance.estado == OrdenReparacion.ENTREGADO and instance.tecnico:
            Notificacion.objects.create(
                usuario=instance.tecnico,
                titulo="Orden entregada",
                mensaje=f"La orden #{instance.id} fue entregada al cliente"
            )