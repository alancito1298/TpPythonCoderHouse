from django.shortcuts import render, redirect, get_object_or_404
from .forms import *
from .models import Post, Autor
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.views.generic import ListView

def inicio(request):

    posts = Post.objects.all().order_by('-id')

    return render(
        request,
        "blog/inicio.html",
        {
            "posts": posts
        }
    )


def crear_autor(request):

    form = AutorForm(
        request.POST or None
    )

    if form.is_valid():

        form.save()

    return render(
        request,
        "blog/form_autor.html",
        {
            "form": form
        }
    )


def crear_categoria(request):

    form = CategoriaForm(
        request.POST or None
    )

    if form.is_valid():

        form.save()

    return render(
        request,
        "blog/form_categoria.html",
        {
            "form": form
        }
    )


@login_required
def crear_post(request):

    if request.method == "POST":

        form = PostForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            post = form.save(
                commit=False
            )

            autor, _ = Autor.objects.get_or_create(
                usuario=request.user,
                defaults={
                    "nombre": request.user.username
                }
            )

            post.autor = autor

            post.save()

            return redirect("/")

    else:

        form = PostForm()

    return render(
        request,
        "blog/crear_post.html",
        {
            "form": form
        }
    )


def buscar(request):

    resultados = []

    form = BuscarPostForm(
        request.POST or None
    )

    if form.is_valid():

        titulo = form.cleaned_data["titulo"]

        resultados = Post.objects.filter(
            titulo__icontains=titulo
        )

    return render(
        request,
        "blog/buscar.html",
        {
            "form": form,
            "resultados": resultados
        }
    )


def about(request):

    return render(
        request,
        "accounts/about.html"
    )


@login_required
def eliminar_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if post.autor.nombre != request.user.username:

        return HttpResponseForbidden(
            "No tenés permisos"
        )

    if request.method == "POST":

        post.delete()

        return redirect("/")

    return render(
        request,
        "blog/eliminar_post.html",
        {
            "post": post
        }
    )


@login_required
def editar_post(request, post_id):

    post = Post.objects.get(
        id=post_id
    )

    if post.autor.nombre != request.user.username:

        return HttpResponseForbidden(
            "No tenés permisos"
        )

    if request.method == "POST":

        form = PostForm(
            request.POST,
            instance=post
        )

        if form.is_valid():

            form.save()

            return redirect(
                "ver_post"
            )

    else:

        form = PostForm(
            instance=post
        )

    return render(
        request,
        "blog/editar_post.html",
        {
            "form": form
        }
    )

def ver_post(request):

    posts = Post.objects.all().order_by('-id')

    return render(
        request,
        "blog/ver_post.html",
        {
            "posts": posts
        }
    )







class ListaPosts(ListView):

    model = Post

    template_name = "blog/ver_post.html"

    context_object_name = "posts"

    ordering = ["-id"]