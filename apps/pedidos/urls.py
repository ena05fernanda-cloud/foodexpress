from django.urls import path
from . import views

app_name = 'pedidos'

urlpatterns = [
    path('confirmar/', views.confirmar_pedido, name='confirmar'),
    path('exito/<int:pk>/', views.pedido_exito, name='exito'),
    path('admin-pedidos/', views.admin_pedidos, name='admin_pedidos'),
    path('admin-pedidos/actualizar/<int:pk>/', views.actualizar_estado_pedido, name='actualizar_estado'),
]
