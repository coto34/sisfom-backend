"""
Models for biblioteca app - Contenido de procedimientos.
"""
from django.db import models


class Seccion(models.Model):
    """Secciones principales de la biblioteca (Fundamentos, Cómo elaborar, etc.)."""
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    icono = models.CharField(max_length=10, default='📚')  # Emoji
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Sección'
        verbose_name_plural = 'Secciones'
        ordering = ['orden', 'nombre']

    def __str__(self):
        return self.nombre

    @property
    def total_articulos(self):
        return self.articulos.filter(activo=True).count()


class Dependencia(models.Model):
    """Dependencias municipales (DAFIM, DMP, etc.)."""
    nombre = models.CharField(max_length=200)
    nombre_corto = models.CharField(max_length=50)  # Abreviatura
    descripcion = models.TextField(blank=True)
    icono = models.CharField(max_length=10, default='📁')  # Emoji
    color = models.CharField(max_length=20, default='blue')  # Para UI
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Dependencia'
        verbose_name_plural = 'Dependencias'
        ordering = ['orden', 'nombre']

    def __str__(self):
        return self.nombre_corto

    @property
    def total_procedimientos(self):
        return self.articulos.filter(activo=True, tipo='procedimiento').count()


class Articulo(models.Model):
    """Artículos/Procedimientos de la biblioteca."""
    
    TIPO_CHOICES = [
        ('fundamento', 'Fundamento'),
        ('guia', 'Guía'),
        ('procedimiento', 'Procedimiento'),
        ('recurso', 'Recurso'),
        ('glosario', 'Glosario'),
    ]
    
    # Identificación
    titulo = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True)
    codigo = models.CharField(max_length=50, blank=True)  # Ej: DAFIM-001
    
    # Clasificación
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='procedimiento')
    seccion = models.ForeignKey(
        Seccion, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='articulos'
    )
    dependencia = models.ForeignKey(
        Dependencia, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='articulos'
    )
    
    # Contenido
    resumen = models.TextField(blank=True, help_text='Descripción corta para listados')
    contenido = models.TextField(help_text='Contenido completo en formato JSON o Markdown')
    
    # Metadatos del procedimiento
    objetivo = models.TextField(blank=True)
    alcance = models.TextField(blank=True)
    normativa = models.TextField(blank=True, help_text='Lista de normativa aplicable')
    documentos_adjuntos = models.TextField(blank=True, help_text='Lista de documentos')
    
    # Estadísticas
    tiempo_lectura = models.IntegerField(default=5, help_text='Minutos estimados')
    vistas = models.IntegerField(default=0)
    
    # Control
    activo = models.BooleanField(default=True)
    destacado = models.BooleanField(default=False)
    orden = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Artículo'
        verbose_name_plural = 'Artículos'
        ordering = ['dependencia', 'orden', 'titulo']

    def __str__(self):
        return self.titulo

    def incrementar_vistas(self):
        self.vistas += 1
        self.save(update_fields=['vistas'])


class PasoProcedimiento(models.Model):
    """Pasos individuales de un procedimiento."""
    articulo = models.ForeignKey(
        Articulo, 
        on_delete=models.CASCADE, 
        related_name='pasos'
    )
    numero = models.IntegerField()
    responsable = models.CharField(max_length=200)
    actividad = models.TextField()
    control_interno = models.TextField(blank=True)
    plazo = models.CharField(max_length=100, blank=True)
    
    class Meta:
        verbose_name = 'Paso del Procedimiento'
        verbose_name_plural = 'Pasos del Procedimiento'
        ordering = ['articulo', 'numero']
        unique_together = ['articulo', 'numero']

    def __str__(self):
        return f"{self.articulo.codigo} - Paso {self.numero}"


class TerminoGlosario(models.Model):
    """Términos del glosario con definiciones."""
    termino = models.CharField(max_length=100, unique=True)
    siglas = models.CharField(max_length=20, blank=True)
    definicion = models.TextField()
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Término del Glosario'
        verbose_name_plural = 'Términos del Glosario'
        ordering = ['termino']

    def __str__(self):
        if self.siglas:
            return f"{self.siglas} - {self.termino}"
        return self.termino


class CategoriaDocumento(models.Model):
    """Categorías para organizar documentos."""
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    icono = models.CharField(max_length=10, default='📁')
    orden = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Categoría de Documento'
        verbose_name_plural = 'Categorías de Documentos'
        ordering = ['orden', 'nombre']

    def __str__(self):
        return self.nombre

    @property
    def total_documentos(self):
        return self.documentos.filter(activo=True).count()


class Documento(models.Model):
    """Documentos descargables (PDFs, Word, etc.)."""
    
    TIPO_CHOICES = [
        ('pdf', 'PDF'),
        ('word', 'Word'),
        ('excel', 'Excel'),
        ('otro', 'Otro'),
    ]
    
    titulo = models.CharField(max_length=300)
    descripcion = models.TextField(blank=True)
    categoria = models.ForeignKey(
        CategoriaDocumento,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='documentos'
    )
    dependencia = models.ForeignKey(
        Dependencia,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='documentos'
    )
    archivo = models.FileField(upload_to='documentos/')
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES, default='pdf')
    tamano = models.CharField(max_length=20, blank=True)  # Ej: "2.5 MB"
    descargas = models.IntegerField(default=0)
    destacado = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Documento'
        verbose_name_plural = 'Documentos'
        ordering = ['-created_at']

    def __str__(self):
        return self.titulo

    def incrementar_descargas(self):
        self.descargas += 1
        self.save(update_fields=['descargas'])

    def save(self, *args, **kwargs):
        # Auto-detectar tipo por extensión
        if self.archivo:
            ext = self.archivo.name.split('.')[-1].lower()
            if ext == 'pdf':
                self.tipo = 'pdf'
            elif ext in ['doc', 'docx']:
                self.tipo = 'word'
            elif ext in ['xls', 'xlsx']:
                self.tipo = 'excel'
            else:
                self.tipo = 'otro'
        super().save(*args, **kwargs)
