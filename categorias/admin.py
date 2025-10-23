from django.contrib import admin
from .models import Categoria
# Register your models here.
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'slug', 'descripcion')
    prepopulated_fields = {'slug': ('nombre',)}
admin.site.register(Categoria, CategoriaAdmin)