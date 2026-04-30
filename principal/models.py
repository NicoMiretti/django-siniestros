from django.db import models


# Cliente representa a la persona asegurada que realiza la denuncia.
class Cliente(models.Model):
    # Datos basicos del cliente.
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        # Texto legible que Django muestra en admin y formularios.
        return self.nombre


# Vehiculo almacena la informacion del auto asociado a una poliza.
class Vehiculo(models.Model):
    # Datos del vehiculo y de la poliza activa.
    modelo = models.CharField(max_length=100)
    anio = models.IntegerField()
    valor_auto = models.DecimalField(max_digits=12, decimal_places=2)
    numero_poliza = models.CharField(max_length=50)
    fecha_alta_poliza = models.DateField()

    def __str__(self):
        # Se devuelve modelo + poliza para identificarlo facil en selects.
        return f"{self.modelo} - Poliza: {self.numero_poliza}"


# Siniestro concentra el evento denunciado y lo relaciona con cliente y vehiculo.
class Siniestro(models.Model):
    # Datos principales de la denuncia.
    numero_siniestro = models.CharField(max_length=50, unique=True)
    fecha_siniestro = models.DateField()
    descripcion = models.TextField()
    monto_estimado = models.DecimalField(max_digits=12, decimal_places=2)
    sospechoso = models.BooleanField(default=False)
    
    # Relaciones: cada siniestro apunta a un cliente y a un vehiculo existentes.
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE)

    def __str__(self):
        # Etiqueta legible del siniestro.
        return f"Siniestro {self.numero_siniestro}"