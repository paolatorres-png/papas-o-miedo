from django.contrib import admin
from .models import Categoria
# Register your models here.

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id_categoria', 'nombre', 'descripcion', 'activa')
    search_fields = ('nombre',)
    list_filter = ('activa',)