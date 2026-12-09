from django.db import models


class Categoria(models.Model):
    id_categoria = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    activa = models.BooleanField(default=True)

    class Meta:
        db_table = 'categoria'
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

    def registrar(self):
        self.activa = True
        self.save()

    @classmethod
    def consultar(cls):
        return cls.objects.filter(activa=True)

    def modificar(self, datos):
        self.nombre = datos.get('nombre', self.nombre)
        self.descripcion = datos.get('descripcion', self.descripcion)
        if 'activa' in datos:
            self.activa = datos['activa']
        self.save()

    def desactivar(self):
        self.activa = False
        self.save()

    def tieneProductosAsociados(self):
        if hasattr(self, 'productos'):
            return self.productos.filter(activo=True).exists()
        if hasattr(self, 'producto_set'):
            return self.producto_set.exists()
        return False