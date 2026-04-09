from django import forms
from .models import Siniestro

class SiniestroForm(forms.ModelForm):
    class Meta:
        model = Siniestro
        # Incluimos todos los campos excepto los que no queremos
        fields = '__all__'
        # Personalizamos los widgets para que se vean bien (opcional)
        widgets = {
            'fecha_siniestro': forms.DateInput(attrs={'type': 'date'}),
        }