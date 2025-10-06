from django import forms
from .models import Usuario, Video

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ["nombre", "email", "telefono"]
        labels = {"nombre": "Nombre", "email": "Correo", "telefono": "Teléfono"}
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "telefono": forms.TextInput(attrs={"class": "form-control"}),
        }

class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ["titulo", "url", "descripcion", "nivel"]
        labels = {
            "titulo": "Título",
            "url": "URL del video",
            "descripcion": "Descripción",
            "nivel": "Nivel",
        }
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control"}),
            "url": forms.URLInput(attrs={"class": "form-control"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "nivel": forms.Select(attrs={"class": "form-select"}),
        }
