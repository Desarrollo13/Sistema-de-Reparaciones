from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Pago
from ordenes.models import OrdenReparacion
from .forms import PagoForm


@login_required
def crear_pago(request, orden_id):
    orden = get_object_or_404(OrdenReparacion, id=orden_id)

    if request.method == "POST":
        form = PagoForm(request.POST)
        if form.is_valid():
            pago = form.save(commit=False)
            pago.orden = orden
            pago.save()
            return redirect('ordenes:detalle_orden', pk=orden.id)
    else:
        form = PagoForm()

    return render(request, 'pagos/crear_pago.html', {
        'form': form,
        'orden': orden
    })