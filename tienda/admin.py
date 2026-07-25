from django.contrib import admin
from .models import Marca, Reloj, Coleccion, ConfiguracionTienda

# Registramos tus modelos para que aparezcan en el panel
@admin.register(Coleccion)
class ColeccionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)

@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'slug')
    prepopulated_fields = {'slug': ('nombre',)}

@admin.register(Reloj)
class RelojAdmin(admin.ModelAdmin):
    list_display = ('modelo', 'marca', 'coleccion', 'precio', 'stock', 'disponible')
    list_filter = ('marca', 'coleccion', 'movimiento', 'disponible')
    list_editable = ('precio', 'stock', 'disponible')

@admin.register(ConfiguracionTienda)
class ConfiguracionTiendaAdmin(admin.ModelAdmin):
    list_display = ('titulo_seccion',)