from decimal import Decimal
from django.conf import settings
from apps.productos.models import Producto

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            # Save an empty cart in the session
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, producto, cantidad=1, override_cantidad=False):
        producto_id = str(producto.id)
        if producto_id not in self.cart:
            self.cart[producto_id] = {
                'cantidad': 0,
                'precio': str(producto.price if hasattr(producto, 'price') else producto.precio)
            }
        
        if override_cantidad:
            self.cart[producto_id]['cantidad'] = cantidad
        else:
            self.cart[producto_id]['cantidad'] += cantidad

        self.save()

    def remove(self, producto):
        producto_id = str(producto.id)
        if producto_id in self.cart:
            del self.cart[producto_id]
            self.save()

    def decrement(self, producto):
        producto_id = str(producto.id)
        if producto_id in self.cart:
            if self.cart[producto_id]['cantidad'] > 1:
                self.cart[producto_id]['cantidad'] -= 1
            else:
                del self.cart[producto_id]
            self.save()

    def save(self):
        self.session.modified = True

    def __iter__(self):
        producto_ids = self.cart.keys()
        # Query DB to get the actual product objects
        productos = Producto.objects.filter(id__in=producto_ids)
        
        # Copy the session cart to avoid mutating the original
        cart_copy = self.cart.copy()
        
        for producto in productos:
            producto_id = str(producto.id)
            cart_copy[producto_id]['producto'] = producto

        for item in cart_copy.values():
            # Ensure price is Decimal
            item['precio'] = Decimal(item['precio'])
            item['subtotal'] = item['precio'] * item['cantidad']
            yield item

    def __len__(self):
        # Return total number of items in the cart
        return sum(item['cantidad'] for item in self.cart.values())

    def get_total_price(self):
        # Return total cart price
        return sum(Decimal(item['precio']) * item['cantidad'] for item in self.cart.values())

    def clear(self):
        # Remove cart from session
        if 'cart' in self.session:
            del self.session['cart']
        self.cart = {}
        self.save()
