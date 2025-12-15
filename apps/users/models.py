"""
User models for SISFOM.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class Municipalidad(models.Model):
    """Modelo para municipalidades de Guatemala."""
    nombre = models.CharField(max_length=200)
    departamento = models.CharField(max_length=100)
    codigo = models.CharField(max_length=10, unique=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Municipalidad'
        verbose_name_plural = 'Municipalidades'
        ordering = ['departamento', 'nombre']

    def __str__(self):
        return f"{self.nombre}, {self.departamento}"


class User(AbstractUser):
    """Custom user model for SISFOM."""
    
    ROLE_CHOICES = [
        ('funcionario', 'Funcionario Municipal'),
        ('experto', 'Experto'),
        ('admin', 'Administrador'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='funcionario')
    municipalidad = models.ForeignKey(
        Municipalidad, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='usuarios'
    )
    cargo = models.CharField(max_length=200, blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    foto = models.ImageField(upload_to='usuarios/', blank=True, null=True)
    
    # Tracking
    onboarding_completado = models.BooleanField(default=False)
    ultimo_acceso = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return f"{self.get_full_name()} ({self.role})"

    @property
    def es_experto(self):
        return self.role == 'experto'

    @property
    def es_admin(self):
        return self.role == 'admin'


class Favorito(models.Model):
    """Artículos favoritos de un usuario."""
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favoritos')
    articulo = models.ForeignKey(
        'biblioteca.Articulo', 
        on_delete=models.CASCADE,
        related_name='favoritos'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Favorito'
        verbose_name_plural = 'Favoritos'
        unique_together = ['usuario', 'articulo']

    def __str__(self):
        return f"{self.usuario} - {self.articulo}"


class HistorialLectura(models.Model):
    """Historial de artículos leídos por usuario."""
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='historial')
    articulo = models.ForeignKey(
        'biblioteca.Articulo', 
        on_delete=models.CASCADE,
        related_name='lecturas'
    )
    progreso = models.IntegerField(default=0)  # Porcentaje de lectura
    ultima_lectura = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Historial de Lectura'
        verbose_name_plural = 'Historial de Lecturas'
        unique_together = ['usuario', 'articulo']
        ordering = ['-ultima_lectura']

    def __str__(self):
        return f"{self.usuario} leyó {self.articulo}"
