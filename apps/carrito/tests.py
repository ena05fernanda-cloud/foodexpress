from decimal import Decimal
from django.test import TestCase, RequestFactory
from django.contrib.sessions.middleware import SessionMiddleware
from apps.productos.models import Producto
from apps.carrito.cart import Cart

class CartTests(TestCase):
    def setUp(self):
        # Create request factory
        self.factory = RequestFactory()
        
        # Create a sample product
        self.producto = Producto.objects.create(
            nombre="Hamburguesa Test",
            descripcion="Descripción de prueba",
            precio=9.99,
            categoria="Hamburguesas"
        )

    def _get_request_with_session(self):
        request = self.factory.get('/')
        # Set up Django session middleware on the request
        middleware = SessionMiddleware(lambda req: None)
        middleware.process_request(request)
        request.session.save()
        return request

    def test_add_product_to_cart(self):
        request = self._get_request_with_session()
        cart = Cart(request)
        
        # Check initial cart is empty
        self.assertEqual(len(cart), 0)
        self.assertEqual(cart.get_total_price(), 0)

        # Add product
        cart.add(self.producto, cantidad=2)
        self.assertEqual(len(cart), 2)
        self.assertEqual(cart.get_total_price(), Decimal('19.98'))

    def test_decrement_product_in_cart(self):
        request = self._get_request_with_session()
        cart = Cart(request)
        
        cart.add(self.producto, cantidad=3)
        cart.decrement(self.producto)
        self.assertEqual(len(cart), 2)

    def test_remove_product_from_cart(self):
        request = self._get_request_with_session()
        cart = Cart(request)
        
        cart.add(self.producto, cantidad=2)
        cart.remove(self.producto)
        self.assertEqual(len(cart), 0)

    def test_clear_cart(self):
        request = self._get_request_with_session()
        cart = Cart(request)
        
        cart.add(self.producto, cantidad=5)
        cart.clear()
        self.assertEqual(len(cart), 0)
