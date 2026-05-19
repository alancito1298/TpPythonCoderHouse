from django import forms
from .models import Autor, Categoria, Post

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = '__all__'


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = '__all__'

class PostForm(forms.ModelForm):

    class Meta:

        model = Post

        fields = [
            "titulo",
            "subtitulo",
            "contenido",
            "fecha",
            "imagen",
            "categoria"
            
        ]

        widgets = {

            "titulo": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "subtitulo": forms.TextInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "contenido": forms.Textarea(
                attrs={
                    "class": "form-control"
                }
            ),

            "fecha": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "categoria": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),
            "imagen": forms.FileInput(
                attrs={
                    "class": "form-control"
                }
),
        }

class BuscarPostForm(forms.Form):
    titulo = forms.CharField(max_length=100)