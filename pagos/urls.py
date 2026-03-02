from django.urls import path
from . import views

app_name = "pagos"

urlpatterns = [
    path('crear/<int:orden_id>/', views.crear_pago, name='crear_pago'),
]