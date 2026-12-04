from django.contrib import admin

from .models import Articulo, Especie, MensajeContacto

admin.site.site_header = 'EcoVerde RD · Administración'
admin.site.site_title = 'EcoVerde RD'
admin.site.index_title = 'Gestión del contenido del sitio'


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'autor', 'fecha', 'publicado')
    list_filter = ('categoria', 'publicado', 'fecha')
    list_editable = ('publicado',)
    search_fields = ('titulo', 'resumen', 'contenido')
    prepopulated_fields = {'slug': ('titulo',)}
    date_hierarchy = 'fecha'


@admin.register(Especie)
class EspecieAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'nombre_cientifico', 'tipo', 'estado', 'endemica')
    list_filter = ('tipo', 'estado', 'endemica')
    list_editable = ('estado',)
    search_fields = ('nombre', 'nombre_cientifico', 'habitat')


@admin.register(MensajeContacto)
class MensajeContactoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'asunto', 'fecha')
    search_fields = ('nombre', 'correo', 'asunto', 'mensaje')
    readonly_fields = ('nombre', 'correo', 'asunto', 'mensaje', 'fecha')
