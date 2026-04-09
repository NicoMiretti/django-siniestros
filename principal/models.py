from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre

class Vehiculo(models.Model):
    modelo = models.CharField(max_length=100)
    anio = models.IntegerField()
    valor_auto = models.DecimalField(max_digits=12, decimal_places=2)
    numero_poliza = models.CharField(max_length=50)
    fecha_alta_poliza = models.DateField()

    def __str__(self):
        return f"{self.modelo} - Poliza: {self.numero_poliza}"

class Siniestro(models.Model):
    numero_siniestro = models.CharField(max_length=50, unique=True)
    fecha_siniestro = models.DateField()
    descripcion = models.TextField()
    monto_estimado = models.DecimalField(max_digits=12, decimal_places=2)
    sospechoso = models.BooleanField(default=False)
    
    # Relaciones
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE)

    def __str__(self):
        return f"Siniestro {self.numero_siniestro}"