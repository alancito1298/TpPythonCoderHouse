from django.urls import path
from .views import (
    registro,
    perfil,
    editar_perfil,
    about,
    editar_about,
    CustomLoginView,
    cerrar_sesion
)
from .views import (
    registro,
    perfil,
    editar_perfil,
    about,
    editar_about
)

urlpatterns = [

    path(
        'signup/',
        registro,
        name='signup'
    ),

    path(
        'perfil/',
        perfil,
        name='perfil'
    ),

    path(
        'perfil/editar/',
        editar_perfil,
        name='editar_perfil'
    ),

    path(
        'about/',
        about,
        name='about'
    ),

    path(
        'about/editar/',
        editar_about,
        name='editar_about'
    ),
    path(
    "login/",
    CustomLoginView.as_view(),
    name="login"
    ),

    path(
    "logout/",
    cerrar_sesion,
    name="logout"
    ),
    path(
    "login/",
    CustomLoginView.as_view(),
    name="login"
),
]

