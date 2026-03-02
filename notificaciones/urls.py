from django.urls import path
from .views import lista_notificaciones,marcar_leida

urlpatterns = [
    path('', lista_notificaciones, name='notificaciones'),
    path('<int:pk>/leida/', marcar_leida, name='notificacion_leida'),
]