from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from ordenes.models import OrdenReparacion
from django.db.models import Sum
from datetime import date
from django.shortcuts import redirect



@login_required
def dashboard(request):

    user = request.user
    # grupo = user.groups.first().name if user.groups.exists() else None
    es_recepcion = user.groups.filter(name="Recepcion").exists()
    es_tecnico = user.groups.filter(name="Tecnicos").exists()

    # context = {
    #     "grupo": grupo
    # }
    context = {
    "es_recepcion": es_recepcion,
    "es_tecnico": es_tecnico,
    }

    # =========================
    # RECEPCIÓN
    # =========================
    if es_recepcion:
        context.update({
            "recibidas": OrdenReparacion.objects.filter(estado="recibido").count(),
            "listas": OrdenReparacion.objects.filter(estado="listo").count(),
            "entregadas": OrdenReparacion.objects.filter(estado="entregado").count(),
            "ingresos_hoy": OrdenReparacion.objects.filter(
                actualizada_en__date=date.today()
            ).aggregate(total=Sum("costo_total"))["total"] or 0
        })

    # =========================
    # TÉCNICO
    # =========================
    elif es_tecnico:
        ordenes = OrdenReparacion.objects.filter(tecnico=user)

        context.update({
            "asignadas": ordenes.count(),
            "diagnostico": ordenes.filter(estado="diagnostico").count(),
            "reparacion": ordenes.filter(estado="reparacion").count(),
            "listas": ordenes.filter(estado="listo").count(),
        })

    # =========================
    # ADMIN
    # =========================
    elif user.is_superuser:
        context.update({
            "total_ordenes": OrdenReparacion.objects.count(),
            "pendientes": OrdenReparacion.objects.exclude(estado="entregado").count(),
            "ingresos_totales": OrdenReparacion.objects.aggregate(
                total=Sum("costo_total")
            )["total"] or 0
        })

    return render(request, "dashboard/dashboard.html", context)





def inicio(request):

    if not request.user.is_authenticated:
        return redirect("login")

    if request.user.is_superuser:
        return redirect("dashboard")

    if request.user.groups.filter(name="Tecnicos").exists():
        return redirect("ordenes:mis_ordenes")

    if request.user.groups.filter(name="Recepcion").exists():
        return redirect("ordenes:lista_ordenes")

    return redirect("dashboard")