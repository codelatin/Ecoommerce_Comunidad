from django.db import models
from categorias.models import Categoria
# Create your models here.
class Producto(models.Model):
    nombre = models.CharField(max_length=200,unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    precio=models.IntegerField()
    imagen = models.ImageField(upload_to='fotos/productos')
    stock = models.IntegerField()
    descripcion = models.TextField(max_length=200, blank=True)

    esta_disponible=models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.nombre