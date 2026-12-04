from django.urls import path
from . import views

urlpatterns = [
    # Dashboard principal
    path("", views.inicio, name="dashboard"),

    # Gestión de categorías
    path("categorias/", views.listar_categorias, name="listar_categorias"),
    path("categorias/crear/", views.crear_categoria, name="crear_categoria"),
    path("categorias/editar/<int:id_categoria>/", views.editar_categoria, name="editar_categoria"),
    path("categorias/eliminar/<int:id_categoria>/", views.eliminar_categoria, name="eliminar_categoria"),
    
    # Gestión de productos
    path("productos/", views.listar_productos, name="listar_productos"),
]