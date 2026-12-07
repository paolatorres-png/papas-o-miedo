from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Categoria
from .forms import CategoriaForm


@login_required
def listar_categorias(request):
    categorias = Categoria.consultar()
    return render(request, 'dashboard/categorias/listar.html', {
        'categorias': categorias,
        'seccion_activa': 'categorias',
        'titulo_pagina': 'Gestión de Categorías',
        'descripcion_pagina': 'Consulta y administra las categorías del catálogo.'
    })


@login_required
def crear_categoria(request):
    if request.method == 'POST':
        formulario = CategoriaForm(request.POST)
        if formulario.is_valid():
            categoria = formulario.save(commit=False)
            categoria.registrar()
            messages.success(request, f'Categoría "{categoria.nombre}" creada correctamente.')
            return redirect('listar_categorias')
    else:
        formulario = CategoriaForm()

    return render(request, 'dashboard/categorias/formulario.html', {
        'formulario': formulario,
        'titulo': 'Nueva categoría',
        'seccion_activa': 'categorias',
        'titulo_pagina': 'Nueva Categoría',
        'descripcion_pagina': 'Registra una nueva categoría en el sistema.'
    })


@login_required
def editar_categoria(request, id_categoria):
    categoria = get_object_or_404(Categoria, id_categoria=id_categoria, activa=True)

    if request.method == 'POST':
        formulario = CategoriaForm(request.POST, instance=categoria)
        if formulario.is_valid():
            categoria.modificar(formulario.cleaned_data)
            messages.success(request, f'Categoría "{categoria.nombre}" actualizada correctamente.')
            return redirect('listar_categorias')
    else:
        formulario = CategoriaForm(instance=categoria)

    return render(request, 'dashboard/categorias/formulario.html', {
        'formulario': formulario,
        'categoria': categoria,
        'titulo': f'Editar categoría: {categoria.nombre}',
        'seccion_activa': 'categorias',
        'titulo_pagina': 'Editar Categoría',
        'descripcion_pagina': 'Modifica los datos de la categoría seleccionada.'
    })


@login_required
def eliminar_categoria(request, id_categoria):
    categoria = get_object_or_404(Categoria, id_categoria=id_categoria, activa=True)

    if request.method == 'POST':
        if categoria.tieneProductosAsociados():
            messages.error(
                request,
                f'No se puede desactivar "{categoria.nombre}" porque tiene productos asociados.'
            )
            return redirect('listar_categorias')

        categoria.desactivar()
        messages.success(request, f'Categoría "{categoria.nombre}" desactivada correctamente.')
        return redirect('listar_categorias')

    return render(request, 'dashboard/categorias/eliminar.html', {
        'categoria': categoria,
        'seccion_activa': 'categorias',
        'titulo_pagina': 'Desactivar Categoría',
        'descripcion_pagina': 'Confirma la desactivación lógica de la categoría.'
    })