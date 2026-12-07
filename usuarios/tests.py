from django.test import TestCase
from io import StringIO
from unittest.mock import patch

from django.contrib.auth import SESSION_KEY
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from .models import Usuario


class TTYStringIO(StringIO):
	def isatty(self):
		return True


class UsuarioSesionTests(TestCase):
	@classmethod
	def setUpTestData(cls):
		cls.usuario = Usuario.objects.create_user(
			username="vendedor",
			email="vendedor@example.com",
			password="ClaveSegura123!",
		)

	def test_raiz_redirige_a_login(self):
		for request in (self.client.get, self.client.post):
			response = request(reverse("home"))

			self.assertRedirects(response, reverse("login"))

	def test_login_se_muestra_en_la_ruta_login(self):
		response = self.client.get(reverse("login"))

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, f'action="{reverse("login")}"')

	def test_iniciar_sesion_con_nombre_usuario(self):
		response = self.client.post(
			reverse("login"),
			{"username": "vendedor", "password": "ClaveSegura123!"},
		)

		self.assertRedirects(response, reverse("dashboard"))
		self.assertEqual(self.client.session[SESSION_KEY], str(self.usuario.pk))

	def test_iniciar_sesion_con_correo(self):
		response = self.client.post(
			reverse("login"),
			{"username": "vendedor@example.com", "password": "ClaveSegura123!"},
		)

		self.assertRedirects(response, reverse("dashboard"))
		self.assertEqual(self.client.session[SESSION_KEY], str(self.usuario.pk))

	def test_rechaza_contrasena_incorrecta(self):
		response = self.client.post(
			reverse("login"),
			{"username": "vendedor", "password": "incorrecta"},
		)

		self.assertEqual(response.status_code, 200)
		self.assertNotIn(SESSION_KEY, self.client.session)

	def test_cerrar_sesion_elimina_la_sesion_autenticada(self):
		self.client.force_login(self.usuario)

		response = self.client.post(reverse("logout"))

		self.assertRedirects(response, reverse("login"))
		self.assertNotIn(SESSION_KEY, self.client.session)

	def test_cambiar_contrasena_actualiza_el_hash(self):
		cambio_correcto = self.usuario.cambiarContrasena(
			"ClaveSegura123!", "NuevaClaveSegura456!"
		)

		self.assertTrue(cambio_correcto)
		self.usuario.refresh_from_db()
		self.assertFalse(self.usuario.check_password("ClaveSegura123!"))
		self.assertTrue(self.usuario.check_password("NuevaClaveSegura456!"))

	def test_cambiar_contrasena_rechaza_actual_incorrecta(self):
		cambio_correcto = self.usuario.cambiarContrasena(
			"incorrecta", "NuevaClaveSegura456!"
		)

		self.assertFalse(cambio_correcto)
		self.assertTrue(self.usuario.check_password("ClaveSegura123!"))

	def test_cambiar_contrasena_rechaza_nueva_debil(self):
		cambio_correcto = self.usuario.cambiarContrasena(
			"ClaveSegura123!", "123"
		)

		self.assertFalse(cambio_correcto)
		self.assertTrue(self.usuario.check_password("ClaveSegura123!"))

	def test_pagina_cambiar_contrasena_requiere_autenticacion(self):
		response = self.client.get(reverse("cambiar_contrasena"))

		self.assertRedirects(
			response,
			f"{reverse('login')}?next={reverse('cambiar_contrasena')}",
		)

	def test_pagina_cambiar_contrasena_actualiza_clave_y_conserva_sesion(self):
		self.client.force_login(self.usuario)

		response = self.client.post(
			reverse("cambiar_contrasena"),
			{
				"actual": "ClaveSegura123!",
				"nueva": "OtraClaveFuerte!572",
				"confirmar": "OtraClaveFuerte!572",
			},
		)

		self.assertRedirects(response, reverse("dashboard"))
		self.usuario.refresh_from_db()
		self.assertTrue(self.usuario.check_password("OtraClaveFuerte!572"))
		self.assertEqual(self.client.get(reverse("dashboard")).status_code, 200)

	def test_pagina_cambiar_contrasena_muestra_error_si_actual_es_incorrecta(self):
		self.client.force_login(self.usuario)

		response = self.client.post(
			reverse("cambiar_contrasena"),
			{
				"actual": "incorrecta",
				"nueva": "OtraClaveFuerte!572",
				"confirmar": "OtraClaveFuerte!572",
			},
		)

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "La contraseña actual no es correcta.")
		self.assertTrue(self.usuario.check_password("ClaveSegura123!"))

	def test_pagina_cambiar_contrasena_rechaza_confirmacion_distinta(self):
		self.client.force_login(self.usuario)

		response = self.client.post(
			reverse("cambiar_contrasena"),
			{
				"actual": "ClaveSegura123!",
				"nueva": "OtraClaveFuerte!572",
				"confirmar": "NoEsLaMisma!852",
			},
		)

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "Las contraseñas nuevas no coinciden.")
		self.assertTrue(self.usuario.check_password("ClaveSegura123!"))

	def test_modelo_declara_los_atributos_del_diagrama(self):
		nombres_campos = {campo.name for campo in Usuario._meta.get_fields()}
		atributos_diagrama = {
			"idUsuario",
			"nombres",
			"apellidos",
			"tipoIdentificacion",
			"numeroIdentificacion",
			"correo",
			"nombreUsuario",
			"contraseñaHash",
			"rol",
			"activo",
		}

		self.assertTrue(atributos_diagrama.issubset(nombres_campos))

	def test_comando_inicial_crea_usuarios_con_campos_del_diagrama(self):
		call_command("crear_datos_iniciales", stdout=StringIO())

		administrador = Usuario.objects.get(nombreUsuario="admin")
		self.assertEqual(administrador.nombres, "Ana")
		self.assertEqual(administrador.apellidos, "Admin")

	def test_createsuperuser_acepta_los_nombres_del_modelo(self):
		call_command(
			"createsuperuser",
			interactive=False,
			nombreUsuario="administrador",
			correo="admin@example.com",
			stdout=StringIO(),
	)

		administrador = Usuario.objects.get(nombreUsuario="administrador")
		self.assertTrue(administrador.is_staff)
		self.assertTrue(administrador.is_superuser)

	def test_createsuperuser_pide_y_guarda_contrasena(self):
		contrasena = "FuerteClave!8392"
		with patch(
			"usuarios.management.commands.createsuperuser.getpass.getpass",
			side_effect=[contrasena, contrasena],
		):
			call_command(
				"createsuperuser",
				interactive=True,
				nombreUsuario="supervisor",
				correo="supervisor@example.com",
				stdin=TTYStringIO(),
				stdout=StringIO(),
			)

		administrador = Usuario.objects.get(nombreUsuario="supervisor")
		self.assertTrue(administrador.has_usable_password())
		self.assertTrue(administrador.check_password(contrasena))
