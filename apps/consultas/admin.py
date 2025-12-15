"""
Admin configuration for consultas app.
"""
from django.contrib import admin
from .models import Consulta, NotaConsulta, Notificacion


class NotaConsultaInline(admin.TabularInline):
    model = NotaConsulta
    extra = 0
    readonly_fields = ['autor', 'created_at']


@admin.register(Consulta)
class ConsultaAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'asunto', 'usuario', 'categoria', 'estado', 
        'prioridad', 'experto_asignado', 'created_at'
    ]
    list_filter = ['estado', 'prioridad', 'categoria', 'created_at']
    search_fields = ['asunto', 'descripcion', 'usuario__username', 'usuario__email']
    readonly_fields = ['created_at', 'updated_at', 'respondido_en']
    inlines = [NotaConsultaInline]
    
    fieldsets = (
        ('Solicitante', {
            'fields': ('usuario',)
        }),
        ('Contenido', {
            'fields': ('categoria', 'dependencia_relacionada', 'articulo_relacionado',
                      'asunto', 'descripcion', 'adjunto')
        }),
        ('Estado', {
            'fields': ('estado', 'prioridad', 'experto_asignado')
        }),
        ('Respuesta', {
            'fields': ('respuesta', 'respondido_en')
        }),
        ('Feedback', {
            'fields': ('calificacion', 'comentario_feedback')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Notificacion)
class NotificacionAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'usuario', 'tipo', 'leida', 'created_at']
    list_filter = ['tipo', 'leida', 'created_at']
    search_fields = ['titulo', 'mensaje', 'usuario__username']
