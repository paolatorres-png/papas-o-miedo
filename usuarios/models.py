from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import validators as auth_validators
from django.contrib.auth.models import AbstractUser, UserManager
from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import validators as auth_validators
from django.contrib.auth.models import AbstractUser, UserManager
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _

class Rol(models.Model):
    id_rol = models.BigAutoField(primary_key=True, db_column="id_rol")
    nombre_rol = models.CharField(max_length=30, unique=True)
    descripcion = models.CharField(max_length=150, blank=True)

    class Meta:
        db_table = "ROL"
        verbose_name = "Rol"
        verbose_name_plural = "Roles"

    def __str__(self):
        return self.nombre_rol


class UsuarioManager(UserManager):
    use_in_migrations = True

    def create_superuser(
        self, nombreUsuario=None, correo=None, password=None, **extra_fields
    ):
        if nombreUsuario is None:
            nombreUsuario = extra_fields.pop("username", None)
        if correo is None:
            correo = extra_fields.pop("email", None)
        if not nombreUsuario:
            raise ValueError("El nombreUsuario es obligatorio.")

        return super().create_superuser(
            username=nombreUsuario,
            email=correo,
            password=password,
            **extra_fields,
        )


class Usuario(AbstractUser):
    objects = UsuarioManager()

    idUsuario = models.BigAutoField(
        auto_created=True,
        primary_key=True,
        serialize=False,
        verbose_name="ID",
        db_column="id_usuario",
    )
    contraseñaHash = models.CharField(
        _("password"), max_length=128, db_column="contrasena_hash"
    )
    nombreUsuario = models.CharField(
        _("username"),
        max_length=150,
        unique=True,
        db_column="nombre_usuario",
        help_text=_(
            "Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only."
        ),
        validators=[auth_validators.UnicodeUsernameValidator()],
        error_messages={
            "unique": _("A user with that username already exists.")
        },
    )
    nombres = models.CharField(
        _("first name"), max_length=150, blank=True, db_column="nombres"
    )
    apellidos = models.CharField(
        _("last name"), max_length=150, blank=True, db_column="apellidos"
    )
    correo = models.EmailField(unique=True, db_column="correo")
    activo = models.BooleanField(
        _("active"),
        default=True,
        db_column="activo",
        help_text=(
            "Designates whether this user should be treated as active. "
            "Unselect this instead of deleting accounts."
        ),
    )
    tipoIdentificacion = models.CharField(
        max_length=3,
        choices=[
            ("CC", "Cédula de ciudadanía"),
            ("CE", "Cédula de extranjería"),
            ("TI", "Tarjeta de identidad"),
            ("PAS", "Pasaporte"),
        ],
        blank=True,
        db_column="tipo_identificacion",
    )
    numeroIdentificacion = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True,
        db_column="numero_identificacion",
    )
    rol = models.ForeignKey(
        Rol,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="usuarios",
        db_column="id_rol",
    )
    date_joined = models.DateTimeField(
        _("date joined"), auto_now_add=True, db_column="fecha_creacion"
    )

    username = property(
        lambda self: self.nombreUsuario,
        lambda self, value: setattr(self, "nombreUsuario", value),
    )
    password = property(
        lambda self: self.contraseñaHash,
        lambda self, value: setattr(self, "contraseñaHash", value),
    )
    email = property(
        lambda self: self.correo,
        lambda self, value: setattr(self, "correo", value),
    )
    first_name = property(
        lambda self: self.nombres,
        lambda self, value: setattr(self, "nombres", value),
    )
    last_name = property(
        lambda self: self.apellidos,
        lambda self, value: setattr(self, "apellidos", value),
    )
    is_active = property(
        lambda self: self.activo,
        lambda self, value: setattr(self, "activo", value),
    )

    USERNAME_FIELD = "nombreUsuario"
    EMAIL_FIELD = "correo"
    REQUIRED_FIELDS = ["correo"]

    class Meta:
        db_table = "USUARIO"
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    @classmethod
    def iniciarSesion(cls, request, usuario, contrasena):
        usuario_autenticado = authenticate(
            request, username=usuario, password=contrasena
        )
        if not isinstance(usuario_autenticado, cls):
            return False

        login(request, usuario_autenticado)
        return True

    @staticmethod
    def cerrarSesion(request):
        logout(request)

    def cambiarContrasena(self, actual, nueva):
        if not actual or not nueva or actual == nueva:
            return False
        if not self.check_password(actual):
            return False

        try:
            validate_password(nueva, user=self)
        except ValidationError:
            return False

        self.set_password(nueva)
        self.save(update_fields=["contraseñaHash"])
        return True

    def __str__(self):
        return self.get_full_name() or self.nombreUsuario