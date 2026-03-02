from django.contrib.auth.decorators import login_required,user_passes_test
from django.shortcuts import render,redirect
from .models import Equipo
from .forms import EquipoForm

@login_required
def lista_equipos(request):
    equipos = Equipo.objects.select_related('cliente')
    return render(request, 'equipo/lista_equipos.html', {'equipos': equipos})





def es_recepcion(user):
    return user.groups.filter(name="Recepcion").exists()





@login_required
def crear_equipo(request):
    if request.method == 'POST':
        form = EquipoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('equipos:lista_equipos')
    else:
        form = EquipoForm()

    return render(request, 'equipo/crear_equipo.html', {
        'form': form
    })