from django.contrib import admin
from .models import Pedido, DetallePedido

class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 0
    readonly_fields = ('producto', 'cantidad', 'precio_unitario', 'subtotal')

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'fecha', 'estado', 'total', 'telefono')
    list_filter = ('estado', 'fecha')
    search_fields = ('usuario__username', 'direccion_entrega', 'telefono')
    inlines = [DetallePedidoInline]
    list_editable = ('estado',)
