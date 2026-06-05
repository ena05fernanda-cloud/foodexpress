from django.test import TestCase
from django.contrib.auth.models import User
from apps.productos.models import Producto
from apps.pedidos.models import Pedido, DetallePedido
from apps.pedidos.forms import PedidoConfirmarForm

class PedidosTests(TestCase):
    def setUp(self):
        # Create user
        self.user = User.objects.create_user(
            username="testuser",
            password="testpassword123",
            first_name="Juan"
        )
        # Create product
        self.producto = Producto.objects.create(
            nombre="Pizza Test",
            descripcion="Pizza para pruebas",
            precio=14.50,
            categoria="Pizzas"
        )

    def test_pedido_creation(self):
        # Create a sample order
        pedido = Pedido.objects.create(
            usuario=self.user,
            total=14.50,
            direccion_entrega="Av Siempre Viva 742",
            telefono="555-0199"
        )
        
        # Create order detail item
        detalle = DetallePedido.objects.create(
            pedido=pedido,
            producto=self.producto,
            cantidad=1,
            precio_unitario=14.50
        )

        self.assertEqual(pedido.usuario, self.user)
        self.assertEqual(pedido.estado, "Pendiente")
        self.assertEqual(pedido.detalles.count(), 1)
        self.assertEqual(detalle.subtotal, 14.50)

    def test_form_validation(self):
        # Valid data
        form = PedidoConfirmarForm(data={
            'direccion_entrega': 'Av Siempre Viva 742',
            'telefono': '555-0199'
        })
        self.assertTrue(form.is_valid())

        # Invalid data (missing fields)
        form_invalid = PedidoConfirmarForm(data={})
        self.assertFalse(form_invalid.is_valid())

    def test_status_transitions(self):
        pedido = Pedido.objects.create(
            usuario=self.user,
            total=14.50,
            direccion_entrega="Av Siempre Viva 742",
            telefono="555-0199"
        )
        
        # Test updating status
        pedido.estado = "Preparando"
        pedido.save()
        self.assertEqual(Pedido.objects.get(id=pedido.id).estado, "Preparando")

        pedido.estado = "Enviado"
        pedido.save()
        self.assertEqual(Pedido.objects.get(id=pedido.id).estado, "Enviado")
