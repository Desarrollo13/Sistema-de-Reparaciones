from django.contrib import admin
from .models import Notificacion


@admin.register(Notificacion)
class NotificacionAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'mensaje', 'leida', 'creada_en')
    list_filter = ('leida',)
    readonly_fields = ('usuario', 'mensaje', 'creada_en')

    # -----------------------
    # VER SOLO SUS NOTIFICACIONES
    # -----------------------
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(usuario=request.user)

    # -----------------------
    # SOLO MARCAR COMO LEÍDA
    # -----------------------
    def has_change_permission(self, request, obj=None):
        if obj is None:
            return True
        return obj.usuario == request.user

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_add_permission(self, request):
        return False