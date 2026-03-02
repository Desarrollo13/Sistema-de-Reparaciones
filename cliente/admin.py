from django.contrib import admin
from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono', 'email', 'creado_en')
    search_fields = ('nombre', 'telefono', 'email')
    list_filter = ('creado_en',)



def has_module_permission(self, request):
    return not request.user.groups.filter(name='Tecnicos').exists()