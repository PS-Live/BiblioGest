from django.urls import path

from . import views

app_name = "cuentas"

urlpatterns = [
    path(
        "registro/",
        views.registro,
        name="registro",
    ),

    path(
        "login/",
        views.iniciar_sesion,
        name="login",
    ),

    path(
        "panel/",
        views.panel,
        name="panel",
    ),

    path(
        "logout/",
        views.cerrar_sesion,
        name="logout",
    ),
]
