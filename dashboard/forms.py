from django import forms
from .models import Categoria


class CategoriaForm(forms.ModelForm):

    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion", "activa"]

        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre de la categoría"
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Descripción de la categoría",
                "rows": 3
            }),
            "activa": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            }),
        }