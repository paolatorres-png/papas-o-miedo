from django import forms
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


class LoginForm(forms.Form):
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


class CambiarContrasenaForm(forms.Form):
    actual = forms.CharField(
        label="Contraseña actual",
        strip=False,
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )
    nueva = forms.CharField(
        label="Nueva contraseña",
        strip=False,
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )
    confirmar = forms.CharField(
        label="Confirmar nueva contraseña",
        strip=False,
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )

    def __init__(self, *args, usuario, **kwargs):
        self.usuario = usuario
        super().__init__(*args, **kwargs)

    def clean_actual(self):
        actual = self.cleaned_data["actual"]
        if not self.usuario.check_password(actual):
            raise ValidationError("La contraseña actual no es correcta.")
        return actual

    def clean(self):
        cleaned_data = super().clean()
        nueva = cleaned_data.get("nueva")
        confirmar = cleaned_data.get("confirmar")
        actual = cleaned_data.get("actual")

        if nueva and confirmar and nueva != confirmar:
            self.add_error("confirmar", "Las contraseñas nuevas no coinciden.")
        if nueva and actual and nueva == actual:
            self.add_error("nueva", "La nueva contraseña debe ser diferente.")
        if nueva:
            try:
                validate_password(nueva, user=self.usuario)
            except ValidationError as error:
                self.add_error("nueva", error)

        return cleaned_data
