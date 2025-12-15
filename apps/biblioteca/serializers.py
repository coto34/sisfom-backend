"""
Serializers for biblioteca app.
"""
from rest_framework import serializers
from .models import Seccion, Dependencia, Articulo, PasoProcedimiento, TerminoGlosario, CategoriaDocumento, Documento


class SeccionSerializer(serializers.ModelSerializer):
    total_articulos = serializers.ReadOnlyField()

    class Meta:
        model = Seccion
        fields = ['id', 'nombre', 'descripcion', 'icono', 'orden', 'total_articulos']


class DependenciaSerializer(serializers.ModelSerializer):
    total_procedimientos = serializers.ReadOnlyField()

    class Meta:
        model = Dependencia
        fields = [
            'id', 'nombre', 'nombre_corto', 'descripcion', 
            'icono', 'color', 'orden', 'total_procedimientos'
        ]


class PasoProcedimientoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PasoProcedimiento
        fields = ['id', 'numero', 'responsable', 'actividad', 'control_interno', 'plazo']


class ArticuloListSerializer(serializers.ModelSerializer):
    """Serializer para listados (menos datos)."""
    dependencia_nombre = serializers.CharField(source='dependencia.nombre_corto', read_only=True)
    seccion_nombre = serializers.CharField(source='seccion.nombre', read_only=True)

    class Meta:
        model = Articulo
        fields = [
            'id', 'titulo', 'slug', 'codigo', 'tipo', 'resumen',
            'dependencia', 'dependencia_nombre', 'seccion', 'seccion_nombre',
            'tiempo_lectura', 'vistas', 'destacado'
        ]


class ArticuloDetailSerializer(serializers.ModelSerializer):
    """Serializer para detalle completo."""
    dependencia = DependenciaSerializer(read_only=True)
    seccion = SeccionSerializer(read_only=True)
    pasos = PasoProcedimientoSerializer(many=True, read_only=True)
    es_favorito = serializers.SerializerMethodField()

    class Meta:
        model = Articulo
        fields = [
            'id', 'titulo', 'slug', 'codigo', 'tipo',
            'seccion', 'dependencia',
            'resumen', 'contenido', 'objetivo', 'alcance',
            'normativa', 'documentos_adjuntos',
            'pasos', 'tiempo_lectura', 'vistas', 'destacado',
            'es_favorito', 'created_at', 'updated_at'
        ]

    def get_es_favorito(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.favoritos.filter(usuario=request.user).exists()
        return False


class TerminoGlosarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = TerminoGlosario
        fields = ['id', 'termino', 'siglas', 'definicion']


class CategoriaDocumentoSerializer(serializers.ModelSerializer):
    total_documentos = serializers.ReadOnlyField()

    class Meta:
        model = CategoriaDocumento
        fields = ['id', 'nombre', 'descripcion', 'icono', 'orden', 'total_documentos']


class DocumentoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    dependencia_nombre = serializers.CharField(source='dependencia.nombre_corto', read_only=True)
    archivo_url = serializers.SerializerMethodField()

    class Meta:
        model = Documento
        fields = [
            'id', 'titulo', 'descripcion', 'categoria', 'categoria_nombre',
            'dependencia', 'dependencia_nombre', 'archivo', 'archivo_url',
            'tipo', 'tamano', 'descargas', 'destacado', 'created_at'
        ]

    def get_archivo_url(self, obj):
        request = self.context.get('request')
        if obj.archivo and request:
            return request.build_absolute_uri(obj.archivo.url)
        return None


class BusquedaResultadoSerializer(serializers.Serializer):
    """Serializer para resultados de búsqueda."""
    tipo = serializers.CharField()
    id = serializers.IntegerField()
    titulo = serializers.CharField()
    descripcion = serializers.CharField(allow_blank=True)
    url = serializers.CharField()
    relevancia = serializers.FloatField()
