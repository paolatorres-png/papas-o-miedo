from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Categoria
from .forms import CategoriaForm
from django.contrib import messages


@login_required
def inicio(request):
    return render(request, "dashboard/inicio.html", {
        "seccion_activa": "inicio",
        "titulo_pagina": "Panel principal",
        "descripcion_pagina": "Resumen general de Papas o Miedo"
    })

# Listar categorías
@login_required
def listar_categorias(request):
    categorias = Categoria.objects.all()

    return render(request, "dashboard/categorias/listar.html", {
        "categorias": categorias,
        "seccion_activa": "categorias",
        "titulo_pagina": "Gestión de categorías",
        "descripcion_pagina": "Administra las categorías de productos"
    })


# Crear categoría
@login_required
def crear_categoria(request):
    if request.method == "POST":
        formulario = CategoriaForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Categoría creada correctamente.")
            return redirect("listar_categorias")
    else:
        formulario = CategoriaForm()

    return render(request, "dashboard/categorias/formulario.html", {
    "formulario": formulario,
    "titulo": "Nueva categoría",
    "seccion_activa": "categorias",
    "titulo_pagina": "Gestión de categorías",
    "descripcion_pagina": "Registro y administración de categorías"
})


# Editar categoría
@login_required
def editar_categoria(request, id_categoria):
    categoria = get_object_or_404(Categoria, id_categoria=id_categoria)

    if request.method == "POST":
        formulario = CategoriaForm(request.POST, instance=categoria)

        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Categoría actualizada correctamente.")
            return redirect("listar_categorias")
    else:
        formulario = CategoriaForm(instance=categoria)

    return render(request, "dashboard/categorias/formulario.html", {
    "formulario": formulario,
    "titulo": "Editar categoría",
    "seccion_activa": "categorias",
    "titulo_pagina": "Gestión de categorías",
    "descripcion_pagina": "Actualización de información de categorías"
})


# Eliminar categoría
@login_required
def eliminar_categoria(request, id_categoria):
    categoria = get_object_or_404(Categoria, id_categoria=id_categoria)

    if request.method == "POST":
        categoria.activa = False
        categoria.save()
        messages.success(request, "Categoría eliminada correctamente.")
        return redirect("listar_categorias")

    return render(request, "dashboard/categorias/eliminar.html", {
    "categoria": categoria,
    "seccion_activa": "categorias",
    "titulo_pagina": "Gestión de categorías",
    "descripcion_pagina": "Desactivación de registros"
})

# Mostrar productos
@login_required
def listar_productos(request):
    return render(request, "dashboard/productos.html", {
        "seccion_activa": "productos",
        "titulo_pagina": "Gestión de productos",
        "descripcion_pagina": "Consulta el inventario de Papas o Miedo"
    })