from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render
from .forms import CambiarContrasenaForm, LoginForm
from .models import Usuario

# Create your views here.
class IniciarSesionView(LoginView):
    template_name = "usuarios/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs.pop("request", None)
        return kwargs

    def form_valid(self, form):
        inicio_correcto = Usuario.iniciarSesion(
            self.request,
            form.cleaned_data["username"],
            form.cleaned_data["password"],
        )
        if not inicio_correcto:
            form.add_error(None, "Usuario o contraseña incorrectos. Inténtalo de nuevo.")
            return self.form_invalid(form)

        if not form.cleaned_data.get("recordarme"):
            self.request.session.set_expiry(0)
        return HttpResponseRedirect(self.get_success_url())


class CerrarSesionView(LogoutView):
    def post(self, request, *args, **kwargs):
        Usuario.cerrarSesion(request)
        return HttpResponseRedirect(self.get_success_url())


@login_required
def cambiar_contrasena(request):
    if request.method == "POST":
        form = CambiarContrasenaForm(request.POST, usuario=request.user)
        if form.is_valid():
            cambio_correcto = request.user.cambiarContrasena(
                form.cleaned_data["actual"], form.cleaned_data["nueva"]
            )
            if cambio_correcto:
                update_session_auth_hash(request, request.user)
                messages.success(request, "Tu contraseña se actualizó correctamente.")
                return redirect("dashboard")
            form.add_error("actual", "No fue posible cambiar la contraseña.")
    else:
        form = CambiarContrasenaForm(usuario=request.user)

    return render(request, "usuarios/cambiar_contrasena.html", {"form": form})