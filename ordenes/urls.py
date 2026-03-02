from django.urls import path
from . import views

app_name = "ordenes"

urlpatterns = [

    path('', views.lista_ordenes, name='lista_ordenes'),
    
    path('crear/', views.crear_orden, name='crear_orden'),
    path('<int:pk>/', views.detalle_orden, name='detalle_orden'),
    path('mis-ordenes/', views.mis_ordenes, name='mis_ordenes'),
    
    
    path('cambiar-estado/<int:pk>/', views.cambiar_estado, name='cambiar_estado'),
    
]
