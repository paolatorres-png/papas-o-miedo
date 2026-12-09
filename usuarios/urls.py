from django.urls import path
from .views import CerrarSesionView, IniciarSesionView, cambiar_contrasena

urlpatterns = [
    path("login/", IniciarSesionView.as_view(), name="login"),
    path("salir/", CerrarSesionView.as_view(), name="logout"),
    path("contrasena/", cambiar_contrasena, name="cambiar_contrasena"),
]