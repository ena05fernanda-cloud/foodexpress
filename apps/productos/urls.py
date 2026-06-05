from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('', views.menu, name='menu'),
    path('admin-productos/', views.admin_productos, name='admin_productos'),
    path('admin-productos/crear/', views.crear_producto, name='crear_producto'),
    path('admin-productos/editar/<int:pk>/', views.editar_producto, name='editar_producto'),
    path('admin-productos/eliminar/<int:pk>/', views.eliminar_producto, name='eliminar_producto'),
]
