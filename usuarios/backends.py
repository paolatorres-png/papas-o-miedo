from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q


class UsuarioOCorreoBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        Usuario = get_user_model()
        if not username or not password:
            return None
        try:
            user = Usuario.objects.get(
                Q(nombreUsuario__iexact=username) | Q(correo__iexact=username)
            )
        except (Usuario.DoesNotExist, Usuario.MultipleObjectsReturned):
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None