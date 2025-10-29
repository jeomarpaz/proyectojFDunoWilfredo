from django.contrib import admin
import data_wizard

from .models import Inventario


@admin.register(Inventario)
class InventarioAdmin(admin.ModelAdmin):
    list_display = ('codigo_producto', 'descripcion', 'existencias', 'precio', 'suma')
    list_filter = ('existencias',)
    search_fields = ('codigo_producto', 'descripcion')
    ordering = ('codigo_producto',)


data_wizard.register(Inventario)