from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from catalogo.models import Categoria


@login_required
def inicio(request):
    rol = request.user.rol
    rol_nombre = (
        "Administrador"
        if request.user.is_superuser
        else rol.nombre_rol.title()
        if rol
        else "Sin rol"
    )
    total_categorias = Categoria.consultar().count()

    return render(
        request,
        "dashboard/inicio.html",
        {
            "rol_nombre": rol_nombre,
            "seccion_activa": "inicio",
            "titulo_pagina": "Panel principal",
            "descripcion_pagina": "Bienvenido al panel administrativo de Papas o Miedo.",
            "total_categorias": total_categorias,
        },
    )


@login_required
def productos(request):
    return render(
        request,
        "dashboard/productos.html",
        {
            "seccion_activa": "productos",
            "titulo_pagina": "Gestión de Productos",
            "descripcion_pagina": "Consulta y administra los productos del catálogo.",
        },
    )