from django.core.management.base import BaseCommand
from cuentas.roles import configurar_roles


class Command(BaseCommand):
    help = "Configura los roles y permisos de BiblioGest"

    def handle(self, *args, **options):
        configurar_roles()

        self.stdout.write(
            self.style.SUCCESS(
                "Los grupos y permisos de BiblioGest se configuraron correctamente."
            )
        )
