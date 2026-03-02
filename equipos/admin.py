from django.contrib import admin
from .models import Equipo


@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ('tipo', 'marca', 'modelo', 'cliente')
    list_filter = ('tipo', 'marca')
    search_fields = ('marca', 'modelo', 'numero_serie')


def has_module_permission(self, request):
    return not request.user.groups.filter(name='Tecnicos').exists()