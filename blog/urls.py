from django.urls import path
from .views import *

urlpatterns = [
    path('', inicio),
    path('autor/', crear_autor),
    path('categoria/', crear_categoria),
    path('buscar/', buscar),
    path( "about/",about, name="about"),
    path(
        "",
        ver_post,
        name="ver_post"
    ),

    path(
        "crear/",
        crear_post,
        name="crear_post"
    ),

    path(
        "editar/<int:post_id>/",
        editar_post,
        name="editar_post"
    ),

    path(
        "eliminar/<int:post_id>/",
        eliminar_post,
        name="eliminar_post"
    ),
    path(
    "posts/",
    ListaPosts.as_view(),
    name="lista_posts"
),

]