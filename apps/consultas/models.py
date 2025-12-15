"""
Models for consultas app - Sistema de consultas a expertos.
"""
from django.db import models
from django.conf import settings


class Consulta(models.Model):
    """Consultas enviadas por funcionarios a expertos."""
    
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_revision', 'En Revisión'),
        ('respondida', 'Respondida'),
        ('cerrada', 'Cerrada'),
    ]
    
    PRIORIDAD_CHOICES = [
        ('baja', 'Baja'),
        ('media', 'Media'),
        ('alta', 'Alta'),
        ('urgente', 'Urgente'),
    ]
    
    CATEGORIA_CHOICES = [
        ('procedimiento', 'Procedimiento Administrativo'),
        ('normativa', 'Normativa Legal'),
        ('tecnico', 'Aspecto Técnico'),
        ('otro', 'Otro'),
    ]
    
    # Datos del solicitante
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='consultas_realizadas'
    )
    
    # Clasificación
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES, default='procedimiento')
    dependencia_relacionada = models.ForeignKey(
        'biblioteca.Dependencia',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='consultas'
    )
    articulo_relacionado = models.ForeignKey(
        'biblioteca.Articulo',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='consultas'
    )
    
    # Contenido
    asunto = models.CharField(max_length=300)
    descripcion = models.TextField()
    adjunto = models.FileField(upload_to='consultas/adjuntos/', blank=True, null=True)
    
    # Estado y asignación
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')
    prioridad = models.CharField(max_length=20, choices=PRIORIDAD_CHOICES, default='media')
    experto_asignado = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='consultas_asignadas'
    )
    
    # Respuesta
    respuesta = models.TextField(blank=True)
    respondido_en = models.DateTimeField(null=True, blank=True)
    
    # Feedback
    calificacion = models.IntegerField(null=True, blank=True, help_text='1-5 estrellas')
    comentario_feedback = models.TextField(blank=True)
    
    # Tracking
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    leido_por_usuario = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Consulta'
        verbose_name_plural = 'Consultas'
        ordering = ['-created_at']

    def __str__(self):
        return f"#{self.id} - {self.asunto[:50]}"

    @property
    def tiempo_respuesta(self):
        """Calcular tiempo de respuesta en horas."""
        if self.respondido_en:
            delta = self.respondido_en - self.created_at
            return round(delta.total_seconds() / 3600, 1)
        return None


class NotaConsulta(models.Model):
    """Notas internas en una consulta (solo para expertos)."""
    consulta = models.ForeignKey(
        Consulta,
        on_delete=models.CASCADE,
        related_name='notas'
    )
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    contenido = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Nota de Consulta'
        verbose_name_plural = 'Notas de Consultas'
        ordering = ['created_at']

    def __str__(self):
        return f"Nota en #{self.consulta.id} por {self.autor}"


class Notificacion(models.Model):
    """Notificaciones para usuarios."""
    
    TIPO_CHOICES = [
        ('consulta_nueva', 'Nueva Consulta'),
        ('consulta_asignada', 'Consulta Asignada'),
        ('consulta_respondida', 'Consulta Respondida'),
        ('sistema', 'Sistema'),
    ]
    
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notificaciones'
    )
    tipo = models.CharField(max_length=30, choices=TIPO_CHOICES)
    titulo = models.CharField(max_length=200)
    mensaje = models.TextField()
    url = models.CharField(max_length=300, blank=True)  # URL para navegar
    consulta = models.ForeignKey(
        Consulta,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    leida = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Notificación'
        verbose_name_plural = 'Notificaciones'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.titulo} - {self.usuario}"
