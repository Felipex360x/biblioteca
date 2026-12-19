# QUÉ ES: los formularios (las cajas donde la persona escribe).
# PARA QUÉ SIRVE: definen qué campos se piden y cómo se ven. Django también
# los usa para revisar que lo escrito sea válido antes de guardarlo.
from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Tarea


# Formulario para crear o editar una tarea: pide título, descripción y si está terminada.
class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ["titulo", "descripcion", "terminada"]
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "terminada": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


# Formulario para crear una cuenta nueva (usuario y contraseña, con revisión automática).
class RegistroForm(UserCreationForm):
    """Formulario de registro con las clases de Bootstrap."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "form-control"
