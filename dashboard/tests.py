from django.test import TestCase
from django.urls import reverse
from usuarios.models import Rol, Usuario


class DashboardVistaTests(TestCase):
	def test_superusuario_ve_dashboard_comun_sin_secciones_admin(self):
		administrador = Usuario.objects.create_superuser(
			nombreUsuario="admin_panel",
			correo="admin_panel@example.com",
			password="ClaveAdmin!5729",
		)
		self.client.force_login(administrador)

		response = self.client.get(reverse("dashboard"))

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "Panel principal")
		self.assertContains(response, "Administrador")
		self.assertContains(response, "flex-column")
		self.assertContains(response, "Productos y menú")
		self.assertNotContains(response, "Informes de ventas")
		self.assertNotContains(response, "Usuarios activos")

	def test_vendedor_ve_el_mismo_dashboard_sencillo(self):
		rol_vendedor = Rol.objects.create(nombre_rol="VENDEDOR")
		vendedor = Usuario.objects.create_user(
			username="vendedor_panel",
			email="vendedor_panel@example.com",
			password="ClaveVendedor!5729",
			rol=rol_vendedor,
		)
		self.client.force_login(vendedor)

		response = self.client.get(reverse("dashboard"))

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "Panel principal")
		self.assertContains(response, "Vendedor")
		self.assertNotContains(response, "Informes de ventas")
