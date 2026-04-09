from django.shortcuts import render, redirect, get_object_or_404 
from django.http import HttpResponse
from .models import Siniestro
from .forms import SiniestroForm
# Create your views here.

def home(request):
    return HttpResponse("<h1>Hello World</h1>")

def lista_siniestros(request):
    siniestros = Siniestro.objects.all()

    # Filtros
    f_sospechoso = request.GET.get('sospechoso')
    f_cliente = request.GET.get('cliente')
    f_poliza = request.GET.get('poliza')

    if f_sospechoso:
        siniestros = siniestros.filter(sospechoso=True)
    if f_cliente:
        siniestros = siniestros.filter(cliente__nombre__icontains=f_cliente)
    if f_poliza:
        siniestros = siniestros.filter(vehiculo__numero_poliza__icontains=f_poliza)

    return render(request, 'siniestros.html', {'siniestros': siniestros})

def crear_siniestro(request):
    if request.method == 'POST':
        form = SiniestroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_siniestros')
    else:
        form = SiniestroForm()
    return render(request, 'formulario_siniestro.html', {'form': form, 'titulo': 'Nueva Denuncia'})

def editar_siniestro(request, id):
    siniestro = get_object_or_404(Siniestro, id=id)
    if request.method == 'POST':
        form = SiniestroForm(request.POST, instance=siniestro)
        if form.is_valid():
            form.save()
            return redirect('lista_siniestros')
    else:
        form = SiniestroForm(instance=siniestro)
    return render(request, 'formulario_siniestro.html', {'form': form, 'titulo': 'Editar Denuncia'})