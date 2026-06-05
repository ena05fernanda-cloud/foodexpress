from django.core.management.base import BaseCommand
from apps.productos.models import Producto

class Command(BaseCommand):
    help = 'Puebla la base de datos con productos de muestra para FoodExpress'

    def handle(self, *args, **kwargs):
        self.stdout.write('Limpiando base de datos de productos...')
        Producto.objects.all().delete()

        productos_data = [
            {
                'nombre': 'Hamburguesa Clásica con Queso',
                'descripcion': 'Carne de res premium de 150g, queso cheddar derretido, lechuga fresca, tomate y salsa especial de la casa en pan brioche artesanal.',
                'precio': 8.99,
                'categoria': 'Hamburguesas',
                'imagen_url': 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Hamburguesa BBQ Bacon',
                'descripcion': 'Doble carne de res premium (300g total), tiras de tocino crujiente, cebolla caramelizada, queso cheddar doble y nuestra salsa barbacoa ahumada.',
                'precio': 11.50,
                'categoria': 'Hamburguesas',
                'imagen_url': 'https://images.unsplash.com/photo-1553979459-d2229ba7433b?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Pizza Pepperoni Suprema',
                'descripcion': 'Masa fina artesanal, salsa de tomate sazonada, abundante queso mozzarella y rebanadas de pepperoni premium crujientes al horno de piedra.',
                'precio': 12.99,
                'categoria': 'Pizzas',
                'imagen_url': 'https://images.unsplash.com/photo-1628840042765-356cda07504e?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Pizza Margarita Italiana',
                'descripcion': 'Masa tradicional italiana, salsa de tomate fresco, rodajas de mozzarella di bufala, hojas de albahaca fresca y un toque de aceite de oliva extra virgen.',
                'precio': 10.99,
                'categoria': 'Pizzas',
                'imagen_url': 'https://images.unsplash.com/photo-1513104890138-7c749659a591?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Papas Fritas Rústicas',
                'descripcion': 'Corte grueso con piel, fritas a la perfección con un exterior crujiente e interior suave. Sazonadas con sal marina y pimentón ahumado.',
                'precio': 3.50,
                'categoria': 'Entradas',
                'imagen_url': 'https://images.unsplash.com/photo-1573080496219-bb080dd4f877?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Aros de Cebolla Crujientes',
                'descripcion': 'Aros de cebolla dulce sumergidos en tempura de cerveza y cubiertos de panko crujiente. Servidos con aderezo ranchero de la casa.',
                'precio': 4.00,
                'categoria': 'Entradas',
                'imagen_url': 'https://images.unsplash.com/photo-1639024471283-2bc7b3c6a267?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Coca Cola Original',
                'descripcion': 'Gaseosa refrescante de 350ml servida bien fría en vaso con hielo y rodaja de limón.',
                'precio': 1.80,
                'categoria': 'Bebidas',
                'imagen_url': 'https://images.unsplash.com/photo-1622483767028-3f66f32aef97?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Limonada de Coco',
                'descripcion': 'Bebida frozen refrescante licuada con jugo de limón fresco, crema de coco endulzada y hielo granizado.',
                'precio': 2.50,
                'categoria': 'Bebidas',
                'imagen_url': 'https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Volcán de Chocolate caliente',
                'descripcion': 'Delicioso bizcocho de chocolate amargo con centro fundido caliente de fudge. Servido con una bola de helado de vainilla.',
                'precio': 4.99,
                'categoria': 'Postres',
                'imagen_url': 'https://images.unsplash.com/photo-1606313564200-e75d5e30476c?q=80&w=600&auto=format&fit=crop'
            },
            {
                'nombre': 'Cheesecake de Frutos Rojos',
                'descripcion': 'Tarta de queso crema suave y sedosa sobre base de galleta crujiente de mantequilla, bañada en coulis casero de fresas, moras y arándanos.',
                'precio': 5.50,
                'categoria': 'Postres',
                'imagen_url': 'https://images.unsplash.com/photo-1524351199679-46cddf530c04?q=80&w=600&auto=format&fit=crop'
            }
        ]

        for prod in productos_data:
            Producto.objects.create(**prod)
            self.stdout.write(self.style.SUCCESS(f"Producto '{prod['nombre']}' creado con éxito."))

        self.stdout.write(self.style.SUCCESS('Base de datos de productos poblada correctamente.'))
