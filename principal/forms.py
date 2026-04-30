from django import forms
from .models import Siniestro


# ModelForm genera automaticamente un formulario HTML a partir del modelo.
class SiniestroForm(forms.ModelForm):
    class Meta:
        model = Siniestro
        # Incluimos todos los campos excepto los que no queremos
        fields = '__all__'
        # Personalizamos widgets para mejorar la carga de datos en pantalla.
        widgets = {
            # Hace que el navegador muestre un selector de fecha.
            'fecha_siniestro': forms.DateInput(attrs={'type': 'date'}),
        }