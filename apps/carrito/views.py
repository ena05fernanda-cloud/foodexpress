from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from apps.productos.models import Producto
from .cart import Cart

def ver_carrito(request):
    cart = Cart(request)
    return render(request, 'carrito/ver_carrito.html', {'cart': cart})

@require_POST
def agregar_al_carrito(request, producto_id):
    cart = Cart(request)
    producto = get_object_or_404(Producto, id=producto_id)
    cantidad = int(request.POST.get('cantidad', 1))
    cart.add(producto=producto, cantidad=cantidad)
    messages.success(request, f"¡'{producto.nombre}' fue añadido a tu carrito!")
    return redirect('productos:menu')

def incrementar_al_carrito(request, producto_id):
    cart = Cart(request)
    producto = get_object_or_404(Producto, id=producto_id)
    cart.add(producto=producto, cantidad=1)
    return redirect('carrito:ver_carrito')

def restar_del_carrito(request, producto_id):
    cart = Cart(request)
    producto = get_object_or_404(Producto, id=producto_id)
    cart.decrement(producto=producto)
    return redirect('carrito:ver_carrito')

def eliminar_del_carrito(request, producto_id):
    cart = Cart(request)
    producto = get_object_or_404(Producto, id=producto_id)
    cart.remove(producto=producto)
    messages.warning(request, f"'{producto.nombre}' fue retirado del carrito.")
    return redirect('carrito:ver_carrito')

def limpiar_carrito(request):
    cart = Cart(request)
    cart.clear()
    messages.info(request, "Has vaciado tu carrito de compras.")
    return redirect('productos:menu')
