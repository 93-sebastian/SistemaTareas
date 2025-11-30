from django import forms
from .models import Tarea

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'asignado', 'vencimiento', 'completada']
        widgets = {
            'vencimiento': forms.DateInput(attrs={'type': 'date'}),
        }