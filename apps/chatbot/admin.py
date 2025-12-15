"""
Admin configuration for chatbot app.
"""
from django.contrib import admin
from .models import ConversacionChatbot, MensajeChatbot, RespuestaFrecuente, EstadisticaChatbot


class MensajeChatbotInline(admin.TabularInline):
    model = MensajeChatbot
    extra = 0
    readonly_fields = ['es_usuario', 'contenido', 'uso_llm', 'tokens_usados', 'created_at']
    can_delete = False


@admin.register(ConversacionChatbot)
class ConversacionChatbotAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'titulo', 'activa', 'created_at', 'updated_at']
    list_filter = ['activa', 'created_at']
    search_fields = ['usuario__username', 'titulo']
    inlines = [MensajeChatbotInline]


@admin.register(RespuestaFrecuente)
class RespuestaFrecuenteAdmin(admin.ModelAdmin):
    list_display = ['pregunta', 'dependencia', 'usos', 'activo']
    list_filter = ['activo', 'dependencia']
    search_fields = ['pregunta', 'keywords', 'respuesta']


@admin.register(EstadisticaChatbot)
class EstadisticaChatbotAdmin(admin.ModelAdmin):
    list_display = ['fecha', 'total_conversaciones', 'total_mensajes', 'mensajes_llm', 'tokens_totales', 'costo_estimado']
    ordering = ['-fecha']