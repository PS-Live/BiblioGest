from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from catalogo.models import Libro, Categoria


def configurar_roles():
    """
    Crea los grupos y asigna los permisos correspondientes
    para el sistema BiblioGest.
    """

    # Obtener permisos de los modelos bibliográficos.
    tipo_libro = ContentType.objects.get_for_model(Libro)
    tipo_categoria = ContentType.objects.get_for_model(Categoria)

    permisos_libros = Permission.objects.filter(
        content_type=tipo_libro
    )

    permisos_categorias = Permission.objects.filter(
        content_type=tipo_categoria
    )

    # Crear o recuperar grupos.
    administrador, _ = Group.objects.get_or_create(
        name="Administrador"
    )

    bibliotecario, _ = Group.objects.get_or_create(
        name="Bibliotecario"
    )

    lector, _ = Group.objects.get_or_create(
        name="Lector"
    )

    # Bibliotecario: gestionar libros y consultar categorías.
    permisos_bibliotecario = permisos_libros.filter(
        codename__in=[
            "add_libro",
            "change_libro",
            "view_libro",
        ]
    )

    permisos_bibliotecario_categorias = permisos_categorias.filter(
        codename="view_categoria"
    )

    bibliotecario.permissions.set(
        list(permisos_bibliotecario)
        + list(permisos_bibliotecario_categorias)
    )

    # Lector: únicamente consultar libros y categorías.
    permisos_lector = list(
        permisos_libros.filter(codename="view_libro")
    ) + list(
        permisos_categorias.filter(codename="view_categoria")
    )

    lector.permissions.set(permisos_lector)

    # El grupo Administrador no recibe permisos especiales aquí:
    # la administración completa se asignará mediante is_staff
    # e is_superuser a las cuentas autorizadas.

    return administrador, bibliotecario, lector
