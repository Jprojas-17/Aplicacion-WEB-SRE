from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.core.paginator import Paginator
from .models import TarjetaRFID, RegistroAcceso
# Create your views here.

# Tu vista home adaptada para manejar el formulario y las tarjetas
def home(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add':
            
            # Guardar nueva tarjeta desde el formulario HTML
            uid = request.POST.get('uid_tarjeta')
            nombre = request.POST.get('nombre_usuario')
            if uid and nombre:
                TarjetaRFID.objects.create(codigo_uid=uid.upper(), nombre_usuario=nombre)
        elif action == 'delete':
            tarjeta_id = request.POST.get('tarjeta_id')
            if tarjeta_id:
                # Busca la tarjeta por el ID que seleccionaste en el menú desplegable y la borra
                TarjetaRFID.objects.filter(id=tarjeta_id).delete()
        
        # Redirige a la vista 'home' para limpiar el formulario tras guardar
        return redirect('home') 
    
    # Obtenemos las tarjetas para mostrarlas en tu index.html
    tarjetas = TarjetaRFID.objects.all()
    
    lista_registros = RegistroAcceso.objects.all().order_by('-fecha_hora')
    
    # 2. Le decimos a Django que los divida de 7 en 7
    paginador = Paginator(lista_registros, 7)
    
    # 3. Obtenemos el número de página actual desde la URL (ej: /?page=2). Si no hay, usa la 1.
    page_number = request.GET.get('page')
    page_obj = paginador.get_page(page_number)
    
    contexto = {
        'tarjetas': tarjetas,
        'page_obj': page_obj, 
    }
    
    # Renderizamos tu plantilla index.html
    return render(request, 'index.html', contexto)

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