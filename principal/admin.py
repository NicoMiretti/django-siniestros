from django.contrib import admin
from .models import Cliente, Vehiculo, Siniestro


# Registrar los modelos permite administrarlos desde /admin.
admin.site.register(Cliente)
admin.site.register(Vehiculo)
admin.site.register(Siniestro)