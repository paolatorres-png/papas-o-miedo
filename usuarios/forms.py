from django import forms
from django.contrib.auth.forms import AuthenticationForm


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Usuario o correo",
        widget=forms.TextInput(attrs={"class": "form-control", "autofocus": True}),
    )
    password = forms.CharField(
        label="Contraseña",
        strip=False,
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )
    recordarme = forms.BooleanField(
        required=False,
        label="Recordarme",
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )
    error_messages = {
        "invalid_login": "Usuario o contraseña incorrectos. Inténtalo de nuevo.",
        "inactive": "Esta cuenta está desactivada.",
    }