from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import OrdenReparacion
from .forms import OrdenForm
from equipos.models import Equipo


# ==========================
# TÉCNICO - Ver solo sus órdenes
# ==========================
@login_required
def mis_ordenes(request):
    ordenes = OrdenReparacion.objects.filter(tecnico=request.user)

    return render(request, 'ordenes/mis_ordenes.html', {
        'ordenes': ordenes,
        'estado_choices': OrdenReparacion.ESTADO_CHOICES
    })


# ==========================
# TÉCNICO - Cambiar estado
# ==========================
@login_required
def cambiar_estado(request, pk):
    orden = get_object_or_404(
        OrdenReparacion,
        pk=pk,
        tecnico=request.user  # 🔒 Seguridad real
    )

    if request.method == "POST":
        nuevo_estado = request.POST.get("estado")

        if nuevo_estado in dict(OrdenReparacion.ESTADO_CHOICES):
            orden.estado = nuevo_estado
            orden.save()
            messages.success(request, "Estado actualizado correctamente")

    return redirect('ordenes:mis_ordenes')


# ==========================
# RECEPCIÓN - Crear orden
# ==========================
@login_required
def crear_orden(request):

    form = OrdenForm(request.POST or None)
    cliente_sin_equipos = False

    if request.method == "POST":
        if form.is_valid():
            orden = form.save()
            messages.success(request, "Orden creada correctamente")

            # 🔥 Redirección inteligente según rol
            if request.user.groups.filter(name="Tecnicos").exists():
                return redirect("ordenes:mis_ordenes")
            else:
                return redirect("ordenes:lista_ordenes")

    # Detectar si el cliente seleccionado no tiene equipos
    cliente_id = request.POST.get("cliente")
    if cliente_id:
        if not Equipo.objects.filter(cliente_id=cliente_id).exists():
            cliente_sin_equipos = True

    return render(request, "ordenes/crear_orden.html", {
        "form": form,
        "cliente_sin_equipos": cliente_sin_equipos
    })


# ==========================
# VER DETALLE (Recepción y técnico)
# ==========================
@login_required
def detalle_orden(request, pk):
    orden = get_object_or_404(OrdenReparacion, pk=pk)

    return render(request, "ordenes/detalle_orden.html", {
        "orden": orden
    })


# ==========================
# RECEPCIÓN / ADMIN - Ver todas
# ==========================
@login_required
def lista_ordenes(request):

    if not request.user.groups.filter(name="Recepcion").exists():
        messages.error(request, "No tenés permiso para acceder a esta sección.")
        return redirect("ordenes:mis_ordenes")

    ordenes = OrdenReparacion.objects.all().order_by("-creada_en")

    return render(request, "ordenes/lista_ordenes.html", {
        "ordenes": ordenes
    })