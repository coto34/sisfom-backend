"""
Admin configuration for biblioteca app.
"""
from django.contrib import admin
from .models import Seccion, Dependencia, Articulo, PasoProcedimiento, TerminoGlosario, CategoriaDocumento, Documento


@admin.register(Seccion)
class SeccionAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'icono', 'orden', 'activo', 'total_articulos']
    list_filter = ['activo']
    search_fields = ['nombre']
    ordering = ['orden']


@admin.register(Dependencia)
class DependenciaAdmin(admin.ModelAdmin):
    list_display = ['nombre_corto', 'nombre', 'icono', 'color', 'orden', 'activo', 'total_procedimientos']
    list_filter = ['activo']
    search_fields = ['nombre', 'nombre_corto']
    ordering = ['orden']


class PasoProcedimientoInline(admin.TabularInline):
    model = PasoProcedimiento
    extra = 1
    ordering = ['numero']


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'codigo', 'tipo', 'dependencia', 'seccion', 'vistas', 'destacado', 'activo']
    list_filter = ['tipo', 'dependencia', 'seccion', 'activo', 'destacado']
    search_fields = ['titulo', 'codigo', 'contenido']
    prepopulated_fields = {'slug': ('titulo',)}
    inlines = [PasoProcedimientoInline]
    
    fieldsets = (
        ('Identificación', {
            'fields': ('titulo', 'slug', 'codigo', 'tipo')
        }),
        ('Clasificación', {
            'fields': ('seccion', 'dependencia')
        }),
        ('Contenido', {
            'fields': ('resumen', 'contenido', 'objetivo', 'alcance', 'normativa', 'documentos_adjuntos')
        }),
        ('Metadatos', {
            'fields': ('tiempo_lectura', 'orden', 'destacado', 'activo')
        }),
    )


@admin.register(TerminoGlosario)
class TerminoGlosarioAdmin(admin.ModelAdmin):
    list_display = ['termino', 'siglas', 'activo']
    list_filter = ['activo']
    search_fields = ['termino', 'siglas', 'definicion']
    ordering = ['termino']


@admin.register(CategoriaDocumento)
class CategoriaDocumentoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'icono', 'orden', 'total_documentos', 'activo']
    list_filter = ['activo']
    search_fields = ['nombre']
    ordering = ['orden']


@admin.register(Documento)
class DocumentoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'categoria', 'dependencia', 'tipo', 'descargas', 'destacado', 'activo', 'created_at']
    list_filter = ['tipo', 'categoria', 'dependencia', 'activo', 'destacado']
    search_fields = ['titulo', 'descripcion']
    ordering = ['-created_at']
    readonly_fields = ['descargas', 'tamano', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Información', {
            'fields': ('titulo', 'descripcion', 'archivo')
        }),
        ('Clasificación', {
            'fields': ('categoria', 'dependencia')
        }),
        ('Opciones', {
            'fields': ('destacado', 'activo')
        }),
        ('Estadísticas', {
            'fields': ('tipo', 'tamano', 'descargas', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
