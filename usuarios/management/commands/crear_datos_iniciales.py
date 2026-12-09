from django.core.management.base import BaseCommand
from usuarios.models import Rol, Usuario


class Command(BaseCommand):
    help = "Crea los roles y usuarios iniciales de prueba"

    def handle(self, *args, **kwargs):
        rol_admin, _ = Rol.objects.get_or_create(
            nombre_rol="ADMINISTRADOR",
            defaults={"descripcion": "Gestiona usuarios, categorías, productos e informes"},
        )
        rol_vend, _ = Rol.objects.get_or_create(
            nombre_rol="VENDEDOR",
            defaults={"descripcion": "Gestiona clientes y pedidos a domicilio"},
        )

        self._crear_usuario("admin", "admin@papasomiedo.com", "Admin12345", rol_admin, "Ana", "Admin")
        self._crear_usuario("vendedor", "vendedor@papasomiedo.com", "Vendedor12345", rol_vend, "Luis", "Vendedor")
        self.stdout.write(self.style.SUCCESS("Datos iniciales creados correctamente."))

    def _crear_usuario(self, username, email, password, rol, nombre, apellido):
        if not Usuario.objects.filter(nombreUsuario=username).exists():
            Usuario.objects.create_user(
                username=username,
                email=email,
                password=password,
                rol=rol,
                first_name=nombre,
                last_name=apellido,
            )