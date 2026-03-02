from django.contrib.auth.decorators import login_required
from django.shortcuts import render,get_object_or_404, redirect
from .models import Notificacion

@login_required
def lista_notificaciones(request):
    notificaciones = request.user.notificaciones.all().order_by('-creada_en')

    # marcar como leídas
    notificaciones.filter(leida=False).update(leida=True)

    return render(
        request,
        'notificaciones/lista.html',
        {
            'notificaciones': notificaciones
        }
    )


@login_required
def marcar_leida(request, pk):
    notificacion = get_object_or_404(
        Notificacion,
        pk=pk,
        usuario=request.user
    )
    notificacion.leida = True
    notificacion.save()
    return redirect('notificaciones')