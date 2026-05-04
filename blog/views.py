from django.shortcuts import render
from .forms import *
from .models import Post



def inicio(request):
    posts = Post.objects.all().order_by('-id')  # últimos primero
    return render(request, "blog/inicio.html", {"posts": posts})


def crear_autor(request):
    form = AutorForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request, "blog/form_autor.html", {"form": form})


def crear_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request, "blog/form_categoria.html", {"form": form})


def crear_post(request):
    form = PostForm(request.POST or None)
    if form.is_valid():
        form.save()
    return render(request, "blog/form_post.html", {"form": form})


def buscar(request):
    resultados = []
    form = BuscarPostForm(request.POST or None)

    if form.is_valid():
        titulo = form.cleaned_data["titulo"]
        resultados = Post.objects.filter(titulo__icontains=titulo)

    return render(request, "blog/buscar.html", {
        "form": form,
        "resultados": resultados
    })