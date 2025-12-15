"""
Serializers for chatbot app.
"""
from rest_framework import serializers
from .models import ConversacionChatbot, MensajeChatbot, RespuestaFrecuente


class MensajeChatbotSerializer(serializers.ModelSerializer):
    class Meta:
        model = MensajeChatbot
        fields = ['id', 'rol', 'contenido', 'created_at']


class ConversacionChatbotSerializer(serializers.ModelSerializer):
    mensajes = MensajeChatbotSerializer(many=True, read_only=True)
    articulo_titulo = serializers.CharField(
        source='articulo_contexto.titulo', 
        read_only=True,
        default=''
    )

    class Meta:
        model = ConversacionChatbot
        fields = ['id', 'articulo_contexto', 'articulo_titulo', 'activa', 'mensajes', 'created_at', 'updated_at']


class EnviarMensajeSerializer(serializers.Serializer):
    mensaje = serializers.CharField(max_length=2000)
    articulo_contexto_id = serializers.IntegerField(required=False, allow_null=True)


class RespuestaFrecuenteSerializer(serializers.ModelSerializer):
    class Meta:
        model = RespuestaFrecuente
        fields = ['id', 'pregunta', 'respuesta', 'usos']
