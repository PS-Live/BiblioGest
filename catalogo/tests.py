from django.test import TestCase
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Categoria, Libro
from .validators import validar_isbn13
from cuentas.roles import configurar_roles


# =====================================================
# PRUEBAS DE VALIDACIÓN ISBN-13
# =====================================================

class ValidacionISBN13Tests(TestCase):

    def test_isbn13_valido(self):
        codigos = [
            "9780306406157",
            "9783161484100",
            "9780131103627",
        ]

        for codigo in codigos:
            with self.subTest(codigo=codigo):
                validar_isbn13(codigo)

    def test_isbn13_con_digito_control_incorrecto(self):
        with self.assertRaises(ValidationError):
            validar_isbn13("9780306406158")

    def test_isbn13_con_prefijo_invalido(self):
        with self.assertRaises(ValidationError):
            validar_isbn13("1234567890123")

    def test_isbn13_con_longitud_incorrecta(self):
        with self.assertRaises(ValidationError):
            validar_isbn13("BG-TEST-0001")


# =====================================================
# PRUEBAS DE GESTIÓN DE LIBROS
# =====================================================

class LibroTests(TestCase):

    def setUp(self):
        self.categoria = Categoria.objects.create(
            nombre="Tecnología",
            descripcion="Libros de tecnología y programación."
        )

    def crear_libro(self, **datos):
        valores = {
            "titulo": "Fundamentos de programación",
            "autor": "Autor de prueba",
            "isbn": "9780306406157",
            "editorial": "Editorial de prueba",
            "anio_publicacion": 2024,
            "descripcion": "Libro utilizado para pruebas.",
            "categoria": self.categoria,
            "cantidad_total": 5,
            "cantidad_disponible": 3,
        }

        valores.update(datos)

        libro = Libro(**valores)
        libro.full_clean()
        libro.save()

        return libro

    def test_registro_libro_correcto(self):
        libro = self.crear_libro()

        self.assertEqual(
            libro.titulo,
            "Fundamentos de programación"
        )
        self.assertEqual(libro.cantidad_total, 5)
        self.assertEqual(libro.cantidad_disponible, 3)

    def test_isbn_debe_ser_unico(self):
        self.crear_libro()

        with self.assertRaises(ValidationError):
            self.crear_libro(titulo="Otro libro")

    def test_cantidad_disponible_no_supera_total(self):
        with self.assertRaises(ValidationError):
            self.crear_libro(
                cantidad_total=2,
                cantidad_disponible=5,
            )

    def test_inventario_no_supera_total_en_base_de_datos(self):
        libro = self.crear_libro()

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Libro.objects.filter(pk=libro.pk).update(
                    cantidad_disponible=6
                )

    def test_anio_publicacion_futuro_no_es_valido(self):
        with self.assertRaises(ValidationError):
            self.crear_libro(anio_publicacion=9999)

    def test_libro_disponible(self):
        libro = self.crear_libro(cantidad_disponible=3)

        self.assertTrue(libro.esta_disponible)

    def test_libro_no_disponible(self):
        libro = self.crear_libro(cantidad_disponible=0)

        self.assertFalse(libro.esta_disponible)


# =====================================================
# PRUEBAS DE GESTIÓN DE CATEGORÍAS
# =====================================================

class CategoriaTests(TestCase):

    def test_registro_categoria(self):
        categoria = Categoria.objects.create(
            nombre="Ciencias",
            descripcion="Libros científicos."
        )

        self.assertEqual(categoria.nombre, "Ciencias")

    def test_nombre_categoria_debe_ser_unico(self):
        Categoria.objects.create(nombre="Historia")

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Categoria.objects.create(nombre="Historia")


# =====================================================
# PRUEBAS DE SEGURIDAD Y PERMISOS POR ROLES
# =====================================================

class PermisosRolesTests(TestCase):

    def setUp(self):

        # Configurar y recuperar los tres grupos.
        (
            self.grupo_admin,
            self.grupo_bibliotecario,
            self.grupo_lector,
        ) = configurar_roles()

        Usuario = get_user_model()

        # -------------------------------------------------
        # USUARIO ADMINISTRADOR
        # -------------------------------------------------

        self.admin = Usuario.objects.create_user(
            username="admin_prueba",
            password="PruebaSegura123!"
        )

        self.admin.is_staff = True
        self.admin.is_superuser = True
        self.admin.save()

        self.admin.groups.add(self.grupo_admin)

        # -------------------------------------------------
        # USUARIO BIBLIOTECARIO
        # -------------------------------------------------

        self.bibliotecario = Usuario.objects.create_user(
            username="bibliotecario_prueba",
            password="PruebaSegura123!"
        )

        self.bibliotecario.groups.add(
            self.grupo_bibliotecario
        )

        # -------------------------------------------------
        # USUARIO LECTOR
        # -------------------------------------------------

        self.lector = Usuario.objects.create_user(
            username="lector_prueba",
            password="PruebaSegura123!"
        )

        self.lector.groups.add(
            self.grupo_lector
        )

        # -------------------------------------------------
        # DATOS DE PRUEBA
        # -------------------------------------------------

        self.categoria = Categoria.objects.create(
            nombre="Categoría de prueba",
            descripcion="Categoría para pruebas de permisos."
        )

        self.libro = Libro.objects.create(
            titulo="Libro de prueba",
            autor="Autor de prueba",
            isbn="9780306406157",
            editorial="Editorial de prueba",
            anio_publicacion=2024,
            categoria=self.categoria,
            cantidad_total=5,
            cantidad_disponible=3,
        )

    # -------------------------------------------------
    # ADMINISTRADOR
    # -------------------------------------------------

    def test_administrador_tiene_acceso_completo(self):

        self.client.force_login(self.admin)

        rutas = [
            reverse("catalogo:registrar"),
            reverse("catalogo:editar", args=[self.libro.pk]),
            reverse("catalogo:eliminar", args=[self.libro.pk]),
            reverse("catalogo:categorias"),
            reverse("catalogo:registrar_categoria"),
            reverse(
                "catalogo:editar_categoria",
                args=[self.categoria.pk]
            ),
            reverse(
                "catalogo:eliminar_categoria",
                args=[self.categoria.pk]
            ),
        ]

        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)

                self.assertEqual(
                    respuesta.status_code,
                    200
                )

    # -------------------------------------------------
    # BIBLIOTECARIO
    # -------------------------------------------------

    def test_bibliotecario_puede_gestionar_libros(self):

        self.client.force_login(self.bibliotecario)

        rutas = [
            reverse("catalogo:registrar"),
            reverse("catalogo:editar", args=[self.libro.pk]),
            reverse("catalogo:categorias"),
        ]

        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)

                self.assertEqual(
                    respuesta.status_code,
                    200
                )

    def test_bibliotecario_no_puede_eliminar_libros(self):

        self.client.force_login(self.bibliotecario)

        respuesta = self.client.get(
            reverse(
                "catalogo:eliminar",
                args=[self.libro.pk]
            )
        )

        self.assertEqual(
            respuesta.status_code,
            403
        )

    def test_bibliotecario_no_puede_gestionar_categorias(self):

        self.client.force_login(self.bibliotecario)

        rutas = [
            reverse("catalogo:registrar_categoria"),
            reverse(
                "catalogo:editar_categoria",
                args=[self.categoria.pk]
            ),
            reverse(
                "catalogo:eliminar_categoria",
                args=[self.categoria.pk]
            ),
        ]

        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)

                self.assertEqual(
                    respuesta.status_code,
                    403
                )

    # -------------------------------------------------
    # LECTOR
    # -------------------------------------------------

    def test_lector_puede_consultar_catalogo(self):

        self.client.force_login(self.lector)

        rutas = [
            reverse("catalogo:inicio"),
            reverse(
                "catalogo:detalle",
                args=[self.libro.pk]
            ),
            reverse("catalogo:categorias"),
        ]

        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)

                self.assertEqual(
                    respuesta.status_code,
                    200
                )

    def test_lector_no_puede_gestionar_libros(self):

        self.client.force_login(self.lector)

        rutas = [
            reverse("catalogo:registrar"),
            reverse(
                "catalogo:editar",
                args=[self.libro.pk]
            ),
            reverse(
                "catalogo:eliminar",
                args=[self.libro.pk]
            ),
        ]

        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)

                self.assertEqual(
                    respuesta.status_code,
                    403
                )

    def test_lector_no_puede_modificar_categorias(self):

        self.client.force_login(self.lector)

        rutas = [
            reverse("catalogo:registrar_categoria"),
            reverse(
                "catalogo:editar_categoria",
                args=[self.categoria.pk]
            ),
            reverse(
                "catalogo:eliminar_categoria",
                args=[self.categoria.pk]
            ),
        ]

        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)

                self.assertEqual(
                    respuesta.status_code,
                    403
                )

    # -------------------------------------------------
    # USUARIOS NO AUTENTICADOS
    # -------------------------------------------------

    def test_usuario_no_autenticado_no_puede_gestionar_libros(self):

        respuesta = self.client.get(
            reverse("catalogo:registrar")
        )

        self.assertEqual(
            respuesta.status_code,
            302
        )

        self.assertIn(
            "/cuentas/login/",
            respuesta.url
        )