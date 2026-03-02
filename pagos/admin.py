from django.contrib import admin
from .models import Pago


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('orden', 'monto', 'metodo', 'fecha_pago')
    list_filter = ('metodo', 'fecha_pago')

def has_module_permission(self, request):
    return not request.user.groups.filter(name='Tecnicos').exists()