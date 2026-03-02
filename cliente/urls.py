from django.urls import path
from . import views


app_name = "cliente"
urlpatterns = [
    path('crear/', views.crear_cliente, name='crear_cliente'),
]