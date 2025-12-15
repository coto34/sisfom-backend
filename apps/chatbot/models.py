"""
Models for chatbot app.
"""
from django.db import models
from django.conf import settings


class ConversacionChatbot(models.Model):
    """Sesiones de conversación con el chatbot."""
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='conversaciones_chatbot'
    )
    titulo = models.CharField(max_length=100, default='Nueva conversación')
    articulo_contexto = models.ForeignKey(
        'biblioteca.Articulo',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        help_text='Artículo que el usuario estaba viendo al iniciar la conversación'
    )
    activa = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Conversación'
        verbose_name_plural = 'Conversaciones'
        ordering = ['-updated_at']

    def __str__(self):
        return f"Conversación #{self.id} - {self.usuario}"


class MensajeChatbot(models.Model):
    """Mensajes individuales en una conversación."""
    conversacion = models.ForeignKey(
        ConversacionChatbot,
        on_delete=models.CASCADE,
        related_name='mensajes'
    )
    contenido = models.TextField()
    es_usuario = models.BooleanField(default=True)
    uso_llm = models.BooleanField(default=False)
    tokens_usados = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Mensaje'
        verbose_name_plural = 'Mensajes'
        ordering = ['created_at']

    def __str__(self):
        origen = "Usuario" if self.es_usuario else "Asistente"
        return f"{origen}: {self.contenido[:50]}..."


class RespuestaFrecuente(models.Model):
    """Respuestas predefinidas para preguntas frecuentes (capa de keywords)."""
    pregunta = models.CharField(max_length=300)
    keywords = models.TextField(help_text='Palabras clave separadas por comas')
    respuesta = models.TextField()
    dependencia = models.ForeignKey(
        'biblioteca.Dependencia',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    articulo_relacionado = models.ForeignKey(
        'biblioteca.Articulo',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    usos = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Respuesta Frecuente'
        verbose_name_plural = 'Respuestas Frecuentes'
        ordering = ['-usos']

    def __str__(self):
        return self.pregunta

    def incrementar_usos(self):
        self.usos += 1
        self.save(update_fields=['usos'])


class EstadisticaChatbot(models.Model):
    """Estadísticas de uso del chatbot."""
    fecha = models.DateField(unique=True)
    total_conversaciones = models.IntegerField(default=0)
    total_mensajes = models.IntegerField(default=0)
    mensajes_llm = models.IntegerField(default=0)  # Que usaron GPT
    mensajes_cache = models.IntegerField(default=0)  # Que usaron respuestas cacheadas
    tokens_totales = models.IntegerField(default=0)
    costo_estimado = models.DecimalField(max_digits=10, decimal_places=4, default=0)

    class Meta:
        verbose_name = 'Estadística del Chatbot'
        verbose_name_plural = 'Estadísticas del Chatbot'
        ordering = ['-fecha']

    def __str__(self):
        return f"Estadísticas {self.fecha}"
