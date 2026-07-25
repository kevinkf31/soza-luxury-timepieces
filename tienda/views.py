from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
import uuid
from .models import Reloj, ConfiguracionTienda, Coleccion, Marca 
from .forms import LoginFormSOZA, RegistroFormSOZA

# 🏠 VISTA PRINCIPAL (PROTEGIDA POR LOGIN)
@login_required(login_url='login')
def lista_relojes(request):
    colecciones = Coleccion.objects.all()
    marcas = Marca.objects.all()
    relojes_disponibles = Reloj.objects.filter(disponible=True)
    
    config = ConfiguracionTienda.objects.first()
    titulo = config.titulo_seccion if config else "Curaduría de Alta Gama"
    subtitulo = config.subtitulo_seccion if config else "Piezas seleccionadas — Edición Limitada"
    alerta = config.mensaje_alerta if config else None

    coleccion_id = request.GET.get('coleccion')
    if coleccion_id:
        relojes_disponibles = relojes_disponibles.filter(coleccion_id=coleccion_id)
        try:
            col_actual = Coleccion.objects.get(id=coleccion_id)
            titulo = f"Colección: {col_actual.nombre}"
            subtitulo = col_actual.descripcion or "Modelos seleccionados"
        except Coleccion.DoesNotExist: pass

    marca_id = request.GET.get('marca')
    if marca_id:
        relojes_disponibles = relojes_disponibles.filter(marca_id=marca_id)
        try:
            marca_actual = Marca.objects.get(id=marca_id)
            titulo = f"Casa: {marca_actual.nombre}"
            subtitulo = f"Catálogo exclusivo de la firma {marca_actual.nombre}"
        except Marca.DoesNotExist: pass

    query = request.GET.get('q', '')
    if query:
        relojes_disponibles = relojes_disponibles.filter(
            Q(modelo__icontains=query) | Q(marca__nombre__icontains=query)
        )

    relojes_exclusivos = relojes_disponibles.filter(exclusivo=True)
    relojes_exhibicion = relojes_disponibles.filter(pieza_exhibicion=True)
    
    reloj_destacado = relojes_exhibicion.first()
    if not reloj_destacado and not coleccion_id and not marca_id:
        reloj_destacado = relojes_disponibles.filter(exclusivo=False).first()

    relojes_catalogo = relojes_disponibles.exclude(exclusivo=True).exclude(pieza_exhibicion=True)
    if reloj_destacado:
        relojes_catalogo = relojes_catalogo.exclude(id=reloj_destacado.id)

    context = {
        'reloj_destacado': reloj_destacado,
        'relojes_exhibicion': relojes_exhibicion,  
        'relojes_catalogo': relojes_catalogo,      
        'relojes_exclusivos': relojes_exclusivos, 
        'colecciones': colecciones,    
        'marcas': marcas,            
        'titulo_seccion': titulo,      
        'subtitulo_seccion': subtitulo, 
        'mensaje_alerta': alerta,      
    }
    return render(request, 'tienda/lista_relojes.html', context)

# 🚀 VISTA NOVEDADES
def novedades_view(request):
    relojes_2027 = Reloj.objects.filter(coleccion__nombre="Novedades 2027")
    return render(request, 'tienda/novedades.html', {'reloj_novedades': relojes_2027})

# 🛒 GESTIÓN DEL CARRITO
def ver_carrito(request):
    cart = request.session.get('cart', {})
    carrito_data = []
    total = 0
    for reloj_id, cantidad in cart.items():
        reloj = get_object_or_404(Reloj, id=reloj_id)
        subtotal = reloj.precio * cantidad
        total += subtotal
        carrito_data.append({'reloj': reloj, 'cantidad': cantidad, 'subtotal': subtotal})
    return render(request, 'tienda/carrito.html', {'carrito': carrito_data, 'total': total})

def agregar_al_carrito(request, reloj_id):
    cart = request.session.setdefault('cart', {})
    id_str = str(reloj_id)
    cart[id_str] = cart.get(id_str, 0) + 1
    request.session.modified = True
    return redirect('ver_carrito')

def eliminar_del_carrito(request, reloj_id):
    cart = request.session.get('cart', {})
    if str(reloj_id) in cart:
        del cart[str(reloj_id)]
        request.session.modified = True
    return redirect('ver_carrito')

# 🔑 VISTA LOGIN
def login_view(request):
    if request.method == 'POST':
        form = LoginFormSOZA(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('lista_relojes')
    else:
        form = LoginFormSOZA()
    return render(request, 'tienda/login.html', {'form': form})

# 👤 VISTA REGISTRO
def registro_view(request):
    if request.method == 'POST':
        form = RegistroFormSOZA(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) 
            return redirect('lista_relojes')
    else:
        form = RegistroFormSOZA()
    return render(request, 'tienda/registro.html', {'form': form})

# 💳 CHECKOUT Y PAGO
@login_required(login_url='login')
def checkout_pago(request):
    cart = request.session.get('cart', {})
    if not cart: return redirect('ver_carrito')
    
    carrito_data = []
    total = 0
    for reloj_id, cantidad in cart.items():
        reloj = get_object_or_404(Reloj, id=reloj_id)
        subtotal = reloj.precio * cantidad
        total += subtotal
        carrito_data.append({'reloj': reloj, 'cantidad': cantidad, 'subtotal': subtotal})
    
    return render(request, 'tienda/checkout.html', {'carrito': carrito_data, 'total': total})

def procesar_pago_falso(request):
    if request.method == "POST":
        # Limpiar carrito
        request.session['cart'] = {}
        request.session.modified = True
        
        # Generar comprobante
        nro_transaccion = f"SZ-{uuid.uuid4().hex[:8].upper()}"
        
        return render(request, 'tienda/pago_exitoso.html', {'nro_transaccion': nro_transaccion})
    
    return redirect('lista_relojes')