from django.db import models
from django.contrib.auth.models import User


class Perfil(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    avatar = models.ImageField(
        upload_to="avatars/",
        blank=True,
        null=True
    )

    biografia = models.TextField(
        blank=True
    )

    fecha_nacimiento = models.DateField(
        blank=True,
        null=True
    )

    def __str__(self):

        return self.usuario.username

class About(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    descripcion = models.TextField()

    foto = models.ImageField(
        upload_to="about/",
        blank=True,
        null=True
    )

    link = models.URLField(
        blank=True
    )

    def __str__(self):

        return self.usuario.username