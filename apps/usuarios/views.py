from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistroForm

def registro_usuario(request):
    if request.user.is_authenticated:
        return redirect('productos:menu')
        
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "¡Registro completado con éxito! Ahora puedes iniciar sesión.")
            return redirect('usuarios:login')
        else:
            messages.error(request, "Por favor corrige los errores del formulario.")
    else:
        form = RegistroForm()
    
    return render(request, 'usuarios/registro.html', {'form': form})

def login_usuario(request):
    if request.user.is_authenticated:
        return redirect('productos:menu')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"¡Bienvenido de nuevo, {user.first_name or user.username}!")
                # Redirect to next parameter if exists
                next_url = request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                return redirect('productos:menu')
        else:
            messages.error(request, "Nombre de usuario o contraseña incorrectos.")
    else:
        form = AuthenticationForm()
        
    return render(request, 'usuarios/login.html', {'form': form})

def logout_usuario(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, "Has cerrado tu sesión correctamente. ¡Hasta luego!")
    return redirect('productos:menu')

@login_required(login_url='usuarios:login')
def historial_pedidos(request):
    # Fetch all orders for the current user and their order items
    pedidos = request.user.pedidos.all().prefetch_related('detalles__producto')
    return render(request, 'usuarios/historial.html', {'pedidos': pedidos})
