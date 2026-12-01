from django.shortcuts import render
from django.contrib.auth.views import LoginView
from .forms import LoginForm

# Create your views here.
class IniciarSesionView(LoginView):
    template_name = "usuarios/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        response = super().form_valid(form)
        if not form.cleaned_data.get("recordarme"):
            self.request.session.set_expiry(0)
        return response