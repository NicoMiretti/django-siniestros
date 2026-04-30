from django.shortcuts import render, redirect, get_object_or_404 
from django.http import HttpResponse
from .models import Siniestro
from .forms import SiniestroForm
# Create your views here.


# Vista simple de prueba; no se usa en la ruta principal actual.
def home(request):
    return HttpResponse("<h1>Hello World</h1>")


# Muestra el listado de siniestros y aplica filtros opcionales desde la URL.
def lista_siniestros(request):
    # Consulta base: trae todos los siniestros de la tabla.
    siniestros = Siniestro.objects.all()

    # Lee filtros enviados por query string, por ejemplo /?cliente=Juan.
    f_sospechoso = request.GET.get('sospechoso')
    f_cliente = request.GET.get('cliente')
    f_poliza = request.GET.get('poliza')

    # Si el checkbox viene marcado, deja solo los siniestros sospechosos.
    if f_sospechoso:
        siniestros = siniestros.filter(sospechoso=True)
    # Busca coincidencias parciales por nombre de cliente relacionado.
    if f_cliente:
        siniestros = siniestros.filter(cliente__nombre__icontains=f_cliente)
    # Busca coincidencias parciales por numero de poliza del vehiculo relacionado.
    if f_poliza:
        siniestros = siniestros.filter(vehiculo__numero_poliza__icontains=f_poliza)

    # Renderiza el HTML y le pasa la lista ya filtrada.
    return render(request, 'siniestros.html', {'siniestros': siniestros})


# Crea un siniestro nuevo usando el formulario basado en el modelo.
def crear_siniestro(request):
    # POST significa que el usuario envio el formulario.
    if request.method == 'POST':
        form = SiniestroForm(request.POST)
        # Si los datos son validos, guarda el registro en SQLite.
        if form.is_valid():
            form.save()
            # Vuelve al listado una vez creado.
            return redirect('lista_siniestros')
    else:
        # GET: muestra el formulario vacio por primera vez.
        form = SiniestroForm()
    return render(request, 'formulario_siniestro.html', {'form': form, 'titulo': 'Nueva Denuncia'})


# Edita un siniestro existente identificado por su id.
def editar_siniestro(request, id):
    # Busca el objeto o devuelve error 404 si no existe.
    siniestro = get_object_or_404(Siniestro, id=id)
    if request.method == 'POST':
        # Reutiliza el mismo formulario, pero asociado al objeto encontrado.
        form = SiniestroForm(request.POST, instance=siniestro)
        if form.is_valid():
            # Guarda cambios sobre el mismo registro.
            form.save()
            return redirect('lista_siniestros')
    else:
        # GET: muestra los datos actuales ya cargados en el formulario.
        form = SiniestroForm(instance=siniestro)
    return render(request, 'formulario_siniestro.html', {'form': form, 'titulo': 'Editar Denuncia'})