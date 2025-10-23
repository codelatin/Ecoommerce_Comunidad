from django.contrib import admin
from .models import Producto
# Register your models here.
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'esta_disponible', 'fecha_creacion', 'fecha_modificacion')
    prepopulated_fields = {'slug': ('nombre',)}
admin.site.register(Producto, ProductoAdmin)