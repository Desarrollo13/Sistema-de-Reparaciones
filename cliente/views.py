from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ClienteForm


@login_required
def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')  # o donde quieras volver
    else:
        form = ClienteForm()

    return render(request, 'cliente/crear_cliente.html', {
        'form': form
    })