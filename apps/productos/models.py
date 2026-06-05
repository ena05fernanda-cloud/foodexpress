from django.db import models

class Producto(models.Model):
    CATEGORIAS = [
        ('Hamburguesas', 'Hamburguesas'),
        ('Pizzas', 'Pizzas'),
        ('Bebidas', 'Bebidas'),
        ('Postres', 'Postres'),
        ('Entradas', 'Entradas'),
    ]

    nombre = models.CharField(max_length=150, verbose_name="Nombre")
    descripcion = models.TextField(verbose_name="Descripción")
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    categoria = models.CharField(max_length=50, choices=CATEGORIAS, default='Hamburguesas', verbose_name="Categoría")
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True, verbose_name="Imagen subida")
    imagen_url = models.URLField(max_length=500, blank=True, null=True, verbose_name="URL de Imagen Externa")

    @property
    def get_image_url(self):
        if self.imagen:
            return self.imagen.url
        elif self.imagen_url:
            return self.imagen_url
        return '/static/imagenes/default-food.jpg'

    def __str__(self):
        return f"{self.nombre} - ${self.precio}"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
