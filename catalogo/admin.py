
from django.contrib import admin
from .models import Categoria, Libro


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "descripcion")
    search_fields = ("nombre",)
    ordering = ("nombre",)


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = (
        "titulo",
        "autor",
        "isbn",
        "categoria",
        "cantidad_total",
        "cantidad_disponible",
    )

    list_filter = ("categoria",)
    search_fields = ("titulo", "autor", "isbn", "editorial")
    list_select_related = ("categoria",)
    ordering = ("titulo",)
    readonly_fields = ("fecha_registro",)

    fieldsets = (
        (
            "Información bibliográfica",
            {
                "fields": (
                    "titulo",
                    "portada",
                    "autor",
                    "isbn",
                    "editorial",
                    "anio_publicacion",
                    "descripcion",
                    "categoria",
                )
            },
        ),
        (
            "Control de ejemplares",
            {
                "fields": (
                    "cantidad_total",
                    "cantidad_disponible",
                    "fecha_registro",
                )
            },
        ),
    )
