from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import TarjetaRFID, RegistroAcceso
# Create your views here.

# Tu vista home adaptada para manejar el formulario y las tarjetas
def home(request):
    if request.method == 'POST':
        # Guardar nueva tarjeta desde el formulario HTML
        uid = request.POST.get('uid_tarjeta')
        nombre = request.POST.get('nombre_usuario')
        if uid and nombre:
            TarjetaRFID.objects.create(codigo_uid=uid.upper(), nombre_usuario=nombre)
        
        # Redirige a la vista 'home' para limpiar el formulario tras guardar
        return redirect('home') 
    
    # Obtenemos las tarjetas para mostrarlas en tu index.html
    tarjetas = TarjetaRFID.objects.all()
    
    # Renderizamos tu plantilla index.html
    return render(request, 'index.html', {'tarjetas': tarjetas})

# Esta vista se mantiene igual, es la API para la actualización en vivo
def api_registros(request):
    ultimos = RegistroAcceso.objects.all().order_by('-fecha_hora')[:10]
    data = []
    for r in ultimos:
        data.append({
            'hora': r.fecha_hora.strftime('%H:%M:%S'),
            'uid': r.codigo_leido,
            'usuario': r.usuario.nombre_usuario if r.usuario else 'Desconocido',
            'estado': 'CONCEDIDO' if r.acceso_concedido else 'DENEGADO'
        })
    return JsonResponse({'registros': data})