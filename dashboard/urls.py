from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='dashboard'),
    path('productos/', views.productos, name='listar_productos'),
]