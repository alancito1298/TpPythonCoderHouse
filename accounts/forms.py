from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Perfil, About
from django.contrib.auth.forms import AuthenticationForm


class RegistroForm(UserCreationForm):

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                "class": "form-control"
            }
        )
    )

    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "class": "form-control"
            }
        )
    )

    password1 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control"
            }
        )
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control"
            }
        )
    )

    class Meta:

        model = User

        fields = [
            "username",
            "email",
            "password1",
            "password2"
        ]

class PerfilForm(forms.ModelForm):

    class Meta:

        model = Perfil

        fields = [
            "avatar",
            "biografia"
        ]

        widgets = {

            "avatar": forms.FileInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "biografia": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4
                }
            ),
        }

class AboutForm(forms.ModelForm):

    class Meta:

        model = About

        fields = [
            "descripcion",
            "foto",
            "link"
        ]

class LoginForm(AuthenticationForm):

    username = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "class": "form-control"
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control"
            }
        )
    )