from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect

from .models import Libro, Categoria
from .forms import LibroForm, CategoriaForm


# =====================================================
# CATÁLOGO PÚBLICO
# =====================================================

def catalogo_libros(request):
    libros = Libro.objects.select_related("categoria").all()
    categorias = Categoria.objects.all()

    busqueda = request.GET.get("q", "").strip()
    categoria_id = request.GET.get("categoria", "").strip()

    if busqueda:
        libros = libros.filter(
            Q(titulo__icontains=busqueda)
            | Q(autor__icontains=busqueda)
            | Q(isbn__icontains=busqueda)
        )

    if categoria_id.isdigit():
        libros = libros.filter(categoria_id=int(categoria_id))

    contexto = {
        "libros": libros,
        "categorias": categorias,
        "busqueda": busqueda,
        "categoria_seleccionada": categoria_id,
    }

    return render(request, "catalogo/catalogo.html", contexto)


def detalle_libro(request, libro_id):
    libro = get_object_or_404(
        Libro.objects.select_related("categoria"),
        pk=libro_id,
    )

    return render(
        request,
        "catalogo/detalle_libro.html",
        {"libro": libro},
    )


# =====================================================
# GESTIÓN DE LIBROS
# =====================================================

@login_required(login_url="cuentas:login")
@permission_required("catalogo.add_libro", raise_exception=True)
def registrar_libro(request):
    if request.method == "POST":
        formulario = LibroForm(request.POST, request.FILES)

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "El libro se registró correctamente."
            )

            return redirect("catalogo:inicio")

    else:
        formulario = LibroForm()

    return render(
        request,
        "catalogo/gestion/form_libro.html",
        {
            "formulario": formulario,
            "titulo_pagina": "Registrar libro",
            "accion": "Registrar libro",
        },
    )


@login_required(login_url="cuentas:login")
@permission_required("catalogo.change_libro", raise_exception=True)
def editar_libro(request, libro_id):
    libro = get_object_or_404(Libro, pk=libro_id)

    if request.method == "POST":
        formulario = LibroForm(
            request.POST,
            request.FILES,
            instance=libro,
        )

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "El libro se actualizó correctamente."
            )

            return redirect("catalogo:detalle", libro_id=libro.id)

    else:
        formulario = LibroForm(instance=libro)

    return render(
        request,
        "catalogo/gestion/form_libro.html",
        {
            "formulario": formulario,
            "titulo_pagina": "Editar libro",
            "accion": "Guardar cambios",
            "libro": libro,
        },
    )


@login_required(login_url="cuentas:login")
@permission_required("catalogo.delete_libro", raise_exception=True)
def eliminar_libro(request, libro_id):
    libro = get_object_or_404(Libro, pk=libro_id)

    if request.method == "POST":
        titulo = libro.titulo
        libro.delete()

        messages.success(
            request,
            f'El libro "{titulo}" fue eliminado correctamente.'
        )

        return redirect("catalogo:inicio")

    return render(
        request,
        "catalogo/gestion/confirmar_eliminacion.html",
        {"libro": libro},
    )


# =====================================================
# GESTIÓN DE CATEGORÍAS
# =====================================================

@login_required(login_url="cuentas:login")
@permission_required("catalogo.view_categoria", raise_exception=True)
def listar_categorias(request):
    categorias = Categoria.objects.all().order_by("nombre")

    return render(
        request,
        "catalogo/gestion/categorias.html",
        {"categorias": categorias},
    )


@login_required(login_url="cuentas:login")
@permission_required("catalogo.add_categoria", raise_exception=True)
def registrar_categoria(request):
    if request.method == "POST":
        formulario = CategoriaForm(request.POST)

        if formulario.is_valid():
            categoria = formulario.save()

            messages.success(
                request,
                f'La categoría "{categoria.nombre}" fue registrada correctamente.'
            )

            return redirect("catalogo:categorias")

    else:
        formulario = CategoriaForm()

    return render(
        request,
        "catalogo/gestion/form_categoria.html",
        {
            "formulario": formulario,
            "titulo_pagina": "Registrar categoría",
            "accion": "Registrar categoría",
        },
    )


@login_required(login_url="cuentas:login")
@permission_required("catalogo.change_categoria", raise_exception=True)
def editar_categoria(request, categoria_id):
    categoria = get_object_or_404(
        Categoria,
        pk=categoria_id,
    )

    if request.method == "POST":
        formulario = CategoriaForm(
            request.POST,
            instance=categoria,
        )

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "La categoría se actualizó correctamente."
            )

            return redirect("catalogo:categorias")

    else:
        formulario = CategoriaForm(instance=categoria)

    return render(
        request,
        "catalogo/gestion/form_categoria.html",
        {
            "formulario": formulario,
            "titulo_pagina": "Editar categoría",
            "accion": "Guardar cambios",
            "categoria": categoria,
        },
    )


@login_required(login_url="cuentas:login")
@permission_required("catalogo.delete_categoria", raise_exception=True)
def eliminar_categoria(request, categoria_id):
    categoria = get_object_or_404(
        Categoria,
        pk=categoria_id,
    )

    if request.method == "POST":

        # Evita eliminar categorías que tengan libros asociados.
        tiene_libros = Libro.objects.filter(
            categoria=categoria
        ).exists()

        if tiene_libros:
            messages.error(
                request,
                "No se puede eliminar esta categoría porque tiene libros asociados."
            )

            return redirect("catalogo:categorias")

        nombre = categoria.nombre
        categoria.delete()

        messages.success(
            request,
            f'La categoría "{nombre}" fue eliminada correctamente.'
        )

        return redirect("catalogo:categorias")

    return render(
        request,
        "catalogo/gestion/confirmar_eliminacion_categoria.html",
        {"categoria": categoria},
    )