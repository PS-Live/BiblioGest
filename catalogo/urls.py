from django.urls import path
from . import views

app_name = "catalogo"

urlpatterns = [
    # Catálogo público
    path("", views.catalogo_libros, name="inicio"),

    # Detalle de libros
    path(
        "libro/<int:libro_id>/",
        views.detalle_libro,
        name="detalle",
    ),

    # Gestión de libros
    path(
        "gestion/libros/registrar/",
        views.registrar_libro,
        name="registrar",
    ),

    path(
        "gestion/libros/editar/<int:libro_id>/",
        views.editar_libro,
        name="editar",
    ),

    path(
        "gestion/libros/eliminar/<int:libro_id>/",
        views.eliminar_libro,
        name="eliminar",
    ),

    # Gestión de categorías
    path(
        "gestion/categorias/",
        views.listar_categorias,
        name="categorias",
    ),

    path(
        "gestion/categorias/registrar/",
        views.registrar_categoria,
        name="registrar_categoria",
    ),

    path(
        "gestion/categorias/editar/<int:categoria_id>/",
        views.editar_categoria,
        name="editar_categoria",
    ),

    path(
        "gestion/categorias/eliminar/<int:categoria_id>/",
        views.eliminar_categoria,
        name="eliminar_categoria",
    ),
]
