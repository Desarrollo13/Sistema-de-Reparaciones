from .models import Notificacion

def notificar(usuario, mensaje):
    if usuario:
        Notificacion.objects.create(
            usuario=usuario,
            mensaje=mensaje
        )