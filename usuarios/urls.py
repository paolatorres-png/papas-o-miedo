from django.contrib.auth.views import LogoutView
from django.urls import path
from .views import IniciarSesionView

urlpatterns = [
    path("", IniciarSesionView.as_view(), name="login"),
    path("salir/", LogoutView.as_view(), name="logout"),
]