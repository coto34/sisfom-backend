"""
Serializers for consultas app.
"""
from rest_framework import serializers
from .models import Consulta, NotaConsulta, Notificacion
from apps.users.serializers import UserSerializer
from apps.biblioteca.serializers import DependenciaSerializer, ArticuloListSerializer


class NotaConsultaSerializer(serializers.ModelSerializer):
    autor_nombre = serializers.CharField(source='autor.get_full_name', read_only=True)

    class Meta:
        model = NotaConsulta
        fields = ['id', 'autor', 'autor_nombre', 'contenido', 'created_at']
        read_only_fields = ['id', 'autor', 'created_at']


class ConsultaListSerializer(serializers.ModelSerializer):
    """Serializer para listados de consultas."""
    usuario_nombre = serializers.CharField(source='usuario.get_full_name', read_only=True)
    usuario_municipalidad = serializers.CharField(
        source='usuario.municipalidad.nombre', 
        read_only=True,
        default=''
    )
    dependencia_nombre = serializers.CharField(
        source='dependencia_relacionada.nombre_corto', 
        read_only=True,
        default=''
    )
    experto_nombre = serializers.CharField(
        source='experto_asignado.get_full_name', 
        read_only=True,
        default=''
    )

    class Meta:
        model = Consulta
        fields = [
            'id', 'asunto', 'categoria', 'estado', 'prioridad',
            'usuario', 'usuario_nombre', 'usuario_municipalidad',
            'dependencia_relacionada', 'dependencia_nombre',
            'experto_asignado', 'experto_nombre',
            'created_at', 'respondido_en', 'leido_por_usuario'
        ]


class ConsultaDetailSerializer(serializers.ModelSerializer):
    """Serializer para detalle de consulta."""
    usuario = UserSerializer(read_only=True)
    experto_asignado = UserSerializer(read_only=True)
    dependencia_relacionada = DependenciaSerializer(read_only=True)
    articulo_relacionado = ArticuloListSerializer(read_only=True)
    notas = NotaConsultaSerializer(many=True, read_only=True)
    tiempo_respuesta = serializers.ReadOnlyField()

    class Meta:
        model = Consulta
        fields = [
            'id', 'usuario', 'categoria', 'dependencia_relacionada',
            'articulo_relacionado', 'asunto', 'descripcion', 'adjunto',
            'estado', 'prioridad', 'experto_asignado',
            'respuesta', 'respondido_en', 'tiempo_respuesta',
            'calificacion', 'comentario_feedback',
            'notas', 'created_at', 'updated_at', 'leido_por_usuario'
        ]


class ConsultaCreateSerializer(serializers.ModelSerializer):
    """Serializer para crear consultas."""

    class Meta:
        model = Consulta
        fields = [
            'categoria', 'dependencia_relacionada', 'articulo_relacionado',
            'asunto', 'descripcion', 'adjunto', 'prioridad'
        ]

    def create(self, validated_data):
        validated_data['usuario'] = self.context['request'].user
        return super().create(validated_data)


class ConsultaResponderSerializer(serializers.Serializer):
    """Serializer para responder consultas."""
    respuesta = serializers.CharField()

    def update(self, instance, validated_data):
        from django.utils import timezone
        instance.respuesta = validated_data['respuesta']
        instance.estado = 'respondida'
        instance.respondido_en = timezone.now()
        instance.save()
        
        # Crear notificación para el usuario
        Notificacion.objects.create(
            usuario=instance.usuario,
            tipo='consulta_respondida',
            titulo='Tu consulta fue respondida',
            mensaje=f'Se ha respondido tu consulta: {instance.asunto}',
            url=f'/consultas/{instance.id}',
            consulta=instance
        )
        
        return instance


class ConsultaFeedbackSerializer(serializers.Serializer):
    """Serializer para feedback de consultas."""
    calificacion = serializers.IntegerField(min_value=1, max_value=5)
    comentario = serializers.CharField(required=False, allow_blank=True)

    def update(self, instance, validated_data):
        instance.calificacion = validated_data['calificacion']
        instance.comentario_feedback = validated_data.get('comentario', '')
        instance.estado = 'cerrada'
        instance.save()
        return instance


class NotificacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notificacion
        fields = ['id', 'tipo', 'titulo', 'mensaje', 'url', 'leida', 'created_at']
        read_only_fields = ['id', 'tipo', 'titulo', 'mensaje', 'url', 'created_at']
