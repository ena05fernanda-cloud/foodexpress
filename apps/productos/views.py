from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Producto
from .forms import ProductoForm

def is_admin(user):
    return user.is_authenticated and user.is_staff

def menu(request):
    categoria = request.GET.get('categoria')
    if categoria:
        productos = Producto.objects.filter(categoria=categoria)
    else:
        productos = Producto.objects.all()

    categorias = [choice[0] for choice in Producto.CATEGORIAS]
    
    context = {
        'productos': productos,
        'categorias': categorias,
        'categoria_seleccionada': categoria,
    }
    return render(request, 'productos/menu.html', context)

@user_passes_test(is_admin, login_url='usuarios:login')
def admin_productos(request):
    productos = Producto.objects.all().order_by('categoria', 'nombre')
    return render(request, 'productos/admin_productos.html', {'productos': productos})

@user_passes_test(is_admin, login_url='usuarios:login')
def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f"Producto '{producto.nombre}' creado con éxito.")
            return redirect('productos:admin_productos')
    else:
        form = ProductoForm()
    
    return render(request, 'productos/form_producto.html', {
        'form': form,
        'titulo': 'Crear Nuevo Producto',
        'boton_texto': 'Guardar Producto'
    })

@user_passes_test(is_admin, login_url='usuarios:login')
def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, f"Producto '{producto.nombre}' actualizado con éxito.")
            return redirect('productos:admin_productos')
    else:
        form = ProductoForm(instance=producto)
        
    return render(request, 'productos/form_producto.html', {
        'form': form,
        'titulo': f'Editar Producto: {producto.nombre}',
        'boton_texto': 'Actualizar Producto'
    })

@user_passes_test(is_admin, login_url='usuarios:login')
def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f"Producto '{nombre}' fue eliminado correctamente.")
    return redirect('productos:admin_productos')
