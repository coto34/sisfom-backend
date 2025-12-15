"""
Views for chatbot app.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import ConversacionChatbot, MensajeChatbot, RespuestaFrecuente
from .serializers import (
    ConversacionChatbotSerializer, MensajeChatbotSerializer,
    EnviarMensajeSerializer, RespuestaFrecuenteSerializer
)
from .services import ChatbotService
from apps.biblioteca.models import Articulo


class ChatbotViewSet(viewsets.ViewSet):
    """ViewSet para el chatbot."""
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['post'])
    def enviar(self, request):
        """Enviar mensaje al chatbot y obtener respuesta."""
        serializer = EnviarMensajeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        mensaje = serializer.validated_data['mensaje']
        articulo_id = serializer.validated_data.get('articulo_contexto_id')
        
        # Obtener artículo de contexto si existe
        articulo_contexto = None
        if articulo_id:
            try:
                articulo_contexto = Articulo.objects.get(id=articulo_id)
            except Articulo.DoesNotExist:
                pass
        
        # Procesar mensaje
        service = ChatbotService(
            user=request.user,
            articulo_contexto=articulo_contexto
        )
        
        respuesta, uso_llm = service.procesar_mensaje(mensaje)
        
        # Guardar mensajes en la conversación
        service.guardar_mensaje(mensaje, es_usuario=True)
        service.guardar_mensaje(respuesta, es_usuario=False, uso_llm=uso_llm)
        
        return Response({
            'respuesta': respuesta,
            'uso_llm': uso_llm,
            'sugerencias': self._obtener_sugerencias(articulo_contexto)
        })
    
    def _obtener_sugerencias(self, articulo_contexto=None):
        """Obtener sugerencias contextuales."""
        sugerencias = [
            "¿Qué es el fondo rotativo?",
            "¿Cómo se registra un COCODE?",
            "¿Cuáles son las 3 reglas técnicas?",
            "¿Qué hace la DAFIM?"
        ]
        
        if articulo_contexto:
            if articulo_contexto.dependencia:
                sugerencias = [
                    f"¿Qué procedimientos tiene {articulo_contexto.dependencia.nombre_corto}?",
                    f"¿Cuál es la normativa de {articulo_contexto.dependencia.nombre_corto}?",
                ] + sugerencias[:2]
        
        return sugerencias[:4]

    @action(detail=False, methods=['get'])
    def conversacion_actual(self, request):
        """Obtener conversación activa actual."""
        from django.utils import timezone
        from datetime import timedelta
        
        hace_30_min = timezone.now() - timedelta(minutes=30)
        
        conversacion = ConversacionChatbot.objects.filter(
            usuario=request.user,
            activa=True,
            updated_at__gte=hace_30_min
        ).first()
        
        if not conversacion:
            return Response({'conversacion': None})
        
        return Response({
            'conversacion': ConversacionChatbotSerializer(conversacion).data
        })

    @action(detail=False, methods=['get'])
    def historial(self, request):
        """Obtener historial de conversaciones."""
        conversaciones = ConversacionChatbot.objects.filter(
            usuario=request.user
        ).order_by('-updated_at')[:10]
        
        return Response({
            'conversaciones': ConversacionChatbotSerializer(conversaciones, many=True).data
        })

    @action(detail=False, methods=['post'])
    def nueva_conversacion(self, request):
        """Iniciar nueva conversación."""
        # Cerrar conversaciones anteriores
        ConversacionChatbot.objects.filter(
            usuario=request.user,
            activa=True
        ).update(activa=False)
        
        # Crear nueva
        articulo_id = request.data.get('articulo_contexto_id')
        articulo_contexto = None
        
        if articulo_id:
            try:
                articulo_contexto = Articulo.objects.get(id=articulo_id)
            except Articulo.DoesNotExist:
                pass
        
        conversacion = ConversacionChatbot.objects.create(
            usuario=request.user,
            articulo_contexto=articulo_contexto
        )
        
        return Response({
            'conversacion': ConversacionChatbotSerializer(conversacion).data
        })

    @action(detail=False, methods=['get'])
    def sugerencias(self, request):
        """Obtener sugerencias contextuales."""
        articulo_id = request.query_params.get('articulo_id')
        
        articulo_contexto = None
        if articulo_id:
            try:
                articulo_contexto = Articulo.objects.get(id=articulo_id)
            except Articulo.DoesNotExist:
                pass
        
        return Response({
            'sugerencias': self._obtener_sugerencias(articulo_contexto)
        })

    @action(detail=False, methods=['get'])
    def preguntas_frecuentes(self, request):
        """Obtener preguntas frecuentes para mostrar."""
        preguntas = RespuestaFrecuente.objects.filter(
            activo=True
        ).order_by('-usos')[:6]
        
        return Response({
            'preguntas': RespuestaFrecuenteSerializer(preguntas, many=True).data
        })
