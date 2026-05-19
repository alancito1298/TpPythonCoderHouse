from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.shortcuts import redirect
from .forms import RegistroForm, PerfilForm, AboutForm
from .models import About
from .models import Perfil
from django.contrib.auth.forms import AuthenticationForm
from .forms import LoginForm

def registro(request):

    if request.method == 'POST':
        form = RegistroForm(request.POST)

        if form.is_valid():
            usuario = form.save()

            login(
                request,
                usuario
            )

            return redirect('/')

    else:
        form = RegistroForm()

    return render(
        request,
        'accounts/signup.html',
        {
            'form': form
        }
    )


@login_required
def perfil(request):

    return render(
        request,
        'accounts/perfil.html'
    )


@login_required
def editar_perfil(request):

    perfil, _ = Perfil.objects.get_or_create(
        usuario=request.user
    )

    if request.method == "POST":

        form = PerfilForm(
            request.POST,
            request.FILES,
            instance=perfil
        )

        if form.is_valid():

            form.save()

            return redirect(
                "perfil"
            )

    else:

        form = PerfilForm(
            instance=perfil
        )

    return render(
        request,
        "accounts/editar_perfil.html",
        {
            "form": form
        }
    )

@login_required
def about(request):

    about_usuario, creado = About.objects.get_or_create(
        usuario=request.user
    )

    return render(
        request,
        'accounts/about.html',
        {
            'about': about_usuario
        }
    )


@login_required
def editar_about(request):

    about_usuario, creado = About.objects.get_or_create(
        usuario=request.user
    )

    if request.method == 'POST':

        about_usuario.titulo = request.POST.get(
            'titulo'
        )

        about_usuario.descripcion = request.POST.get(
            'descripcion'
        )

        about_usuario.save()

        return redirect(
            'about'
        )

    return render(
        request,
        'accounts/editar_about.html',
        {
            'about': about_usuario
        }
    )
class CustomLoginView(LoginView):
    template_name = "accounts/login.html"


def cerrar_sesion(request):
    logout(request)
    return redirect("/")

@login_required
def perfil(request):

    perfil, _ = Perfil.objects.get_or_create(
        usuario=request.user
    )

    return render(
        request,
        "accounts/perfil.html",
        {
            "perfil": perfil
        }
    )


class CustomLoginView(LoginView):

    template_name = "accounts/login.html"

    authentication_form = LoginForm