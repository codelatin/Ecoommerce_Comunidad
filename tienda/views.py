
# Create your views here.
from django.shortcuts import render
from tienda.models import Producto
def tienda(request):
    productos = Producto.objects.all().filter(esta_disponible=True)[:8]
    context = {
        'productos': productos,
    }
    
    return render(request, 'tienda/tienda.html', context)
