from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from .forms import RegistroForm, LoginForm



def registro(request):
    """
    Registra nuevos usuarios y les asigna automáticamente
    el grupo Lector.
    """

    if request.user.is_authenticated:
        return redirect("cuentas:panel")

    if request.method == "POST":
        formulario = RegistroForm(request.POST)

        if formulario.is_valid():
            from django.contrib.auth.models import Group
            from django.db import transaction

            with transaction.atomic():
                usuario = formulario.save()

                grupo_lector = Group.objects.get(
                    name="Lector"
                )

                usuario.groups.add(grupo_lector)

            messages.success(
                request,
                "Tu cuenta se creó correctamente. Ya puedes iniciar sesión."
            )

            return redirect("cuentas:login")

    else:
        formulario = RegistroForm()

    return render(
        request,
        "cuentas/registro.html",
        {"formulario": formulario},
    )



def iniciar_sesion(request):
    """
    Autentica usuarios mediante el sistema integrado de Django.
    """

    if request.user.is_authenticated:
        return redirect("cuentas:panel")

    if request.method == "POST":
        formulario = LoginForm(
            request,
            data=request.POST,
        )

        if formulario.is_valid():
            usuario = formulario.get_user()
            login(request, usuario)

            destino = request.POST.get("next")

            if destino and destino.startswith("/") and not destino.startswith("//"):
                return redirect(destino)

            return redirect("cuentas:panel")

        messages.error(
            request,
            "Usuario o contraseña incorrectos."
        )

    else:
        formulario = LoginForm(request)

    return render(
        request,
        "cuentas/login.html",
        {"formulario": formulario},
    )


@login_required(login_url="cuentas:login")
def panel(request):
    """
    Panel inicial para usuarios autenticados.
    """

    grupos = request.user.groups.values_list(
        "name",
        flat=True,
    )

    if request.user.is_superuser or request.user.is_staff:
        rol = "Administrador"

    elif "Bibliotecario" in grupos:
        rol = "Bibliotecario"

    else:
        rol = "Lector"

    contexto = {
        "usuario": request.user,
        "rol": rol,
    }

    return render(
        request,
        "cuentas/panel.html",
        contexto,
    )


@login_required(login_url="cuentas:login")
@require_POST
def cerrar_sesion(request):
    """
    Cierra la sesión mediante una solicitud POST.
    """

    logout(request)

    messages.success(
        request,
        "Has cerrado sesión correctamente."
    )

    return redirect("cuentas:login")
