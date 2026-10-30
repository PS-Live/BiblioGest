from django.db import models
from django.db.models import Q
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

from .validators import validar_isbn13


class Categoria(models.Model):
    nombre = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nombre de la categoría",
    )

    descripcion = models.TextField(
        blank=True,
        verbose_name="Descripción",
    )

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    titulo = models.CharField(
        max_length=200,
        verbose_name="Título",
    )

    portada = models.ImageField(
        upload_to="portadas/",
        blank=True,
        null=True,
        verbose_name="Portada del libro",
    )

    autor = models.CharField(
        max_length=150,
        verbose_name="Autor",
    )

    isbn = models.CharField(
        max_length=13,
        unique=True,
        validators=[validar_isbn13],
        verbose_name="ISBN-13",
    )

    editorial = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Editorial",
    )

    anio_publicacion = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(timezone.now().year),
        ],
        verbose_name="Año de publicación",
    )

    descripcion = models.TextField(
        blank=True,
        verbose_name="Descripción",
    )

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="libros",
        verbose_name="Categoría",
    )

    cantidad_total = models.PositiveIntegerField(
        default=1,
        verbose_name="Cantidad total",
    )

    cantidad_disponible = models.PositiveIntegerField(
        default=1,
        verbose_name="Cantidad disponible",
    )

    fecha_registro = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de registro",
    )

    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"
        ordering = ["titulo"]

        constraints = [
            models.CheckConstraint(
                condition=Q(cantidad_disponible__lte=models.F("cantidad_total")),
                name="disponible_no_supera_total",
            ),
        ]

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

    @property
    def esta_disponible(self):
        return self.cantidad_disponible > 0