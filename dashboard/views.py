from django.contrib.auth.decorators import login_required
from django.shortcuts import render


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
    return render(
        request,
        "dashboard/inicio.html",
        {"rol_nombre": rol_nombre},
    )