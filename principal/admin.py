from django.contrib import admin
from .models import Cliente, Vehiculo, Siniestro


admin.site.register(Cliente)
admin.site.register(Vehiculo)
admin.site.register(Siniestro)