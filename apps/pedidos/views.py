from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from apps.carrito.cart import Cart
from .models import Pedido, DetallePedido
from .forms import PedidoConfirmarForm

def is_admin(user):
    return user.is_authenticated and user.is_staff

@login_required(login_url='usuarios:login')
def confirmar_pedido(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.error(request, "Tu carrito está vacío. Añade productos antes de realizar el pedido.")
        return redirect('productos:menu')

    if request.method == 'POST':
        form = PedidoConfirmarForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.usuario = request.user
            pedido.total = cart.get_total_price()
            pedido.save()

            # Save order details
            for item in cart:
                DetallePedido.objects.create(
                    pedido=pedido,
                    producto=item['producto'],
                    cantidad=item['cantidad'],
                    precio_unitario=item['precio']
                )

            # Clear cart
            cart.clear()
            messages.success(request, "¡Tu pedido ha sido procesado con éxito!")
            return redirect('pedidos:exito', pk=pedido.id)
        else:
            messages.error(request, "Por favor corrige los datos ingresados.")
    else:
        form = PedidoConfirmarForm()

    return render(request, 'pedidos/confirmar.html', {'form': form, 'cart': cart})

@login_required(login_url='usuarios:login')
def pedido_exito(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    # Ensure client is the owner of the order or is staff
    if pedido.usuario != request.user and not request.user.is_staff:
        messages.error(request, "No tienes permiso para ver esta orden.")
        return redirect('productos:menu')
        
    return render(request, 'pedidos/exito.html', {'pedido': pedido})

@user_passes_test(is_admin, login_url='usuarios:login')
def admin_pedidos(request):
    pedidos = Pedido.objects.all().order_by('-fecha')
    return render(request, 'pedidos/admin_pedidos.html', {'pedidos': pedidos})

@user_passes_test(is_admin, login_url='usuarios:login')
def actualizar_estado_pedido(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == 'POST':
        nuevo_estado = request.POST.get('estado')
        if nuevo_estado in dict(Pedido.ESTADOS):
            pedido.estado = nuevo_estado
            pedido.save()
            messages.success(request, f"Pedido #{pedido.id} actualizado a '{nuevo_estado}'.")
        else:
            messages.error(request, "Estado de pedido inválido.")
    return redirect('pedidos:admin_pedidos')
