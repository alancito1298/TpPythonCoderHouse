from django.db import models
from django.contrib.auth.models import User

class Autor(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    nombre = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):

        return self.nombre


class Categoria(models.Model):

    nombre = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):

        return self.nombre


class Post(models.Model):

    titulo = models.CharField(
        max_length=100
    )

    subtitulo = models.CharField(
        max_length=100
    )

    contenido = models.TextField()

    fecha = models.DateField()

    imagen = models.ImageField(
        upload_to="posts/",
        blank=True,
        null=True
)

    autor = models.ForeignKey(
        Autor,
        on_delete=models.CASCADE
    )

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE
    )
  
    def __str__(self):

        return self.titulo