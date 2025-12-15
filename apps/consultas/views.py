"""
Views for consultas app.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q, Count
from django.utils import timezone

from .models import Consulta, NotaConsulta, Notificacion
from .serializers import (
    ConsultaListSerializer, ConsultaDetailSerializer, ConsultaCreateSerializer,
    ConsultaResponderSerializer, ConsultaFeedbackSerializer,
    NotaConsultaSerializer, NotificacionSerializer
)


class IsExpertoPermission:
    """Permiso para verificar si es experto."""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ['experto', 'admin']


class ConsultaViewSet(viewsets.ModelViewSet):
    """ViewSet para consultas."""
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'create':
            return ConsultaCreateSerializer
        if self.action == 'retrieve':
            return ConsultaDetailSerializer
        if self.action == 'responder':
            return ConsultaResponderSerializer
        if self.action == 'feedback':
            return ConsultaFeedbackSerializer
        return ConsultaListSerializer

    def get_queryset(self):
        user = self.request.user
        
        # Los expertos ven todas las consultas
        if user.role in ['experto', 'admin']:
            queryset = Consulta.objects.all()
        else:
            # Los funcionarios solo ven sus propias consultas
            queryset = Consulta.objects.filter(usuario=user)
        
        # Filtros
        estado = self.request.query_params.get('estado')
        prioridad = self.request.query_params.get('prioridad')
        categoria = self.request.query_params.get('categoria')
        
        if estado:
            queryset = queryset.filter(estado=estado)
        if prioridad:
            queryset = queryset.filter(prioridad=prioridad)
        if categoria:
            queryset = queryset.filter(categoria=categoria)
            
        return queryset

    def retrieve(self, request, *args, **kwargs):
        """Override para marcar como leída."""
        instance = self.get_object()
        
        # Marcar como leída si es el usuario que la creó
        if instance.usuario == request.user and not instance.leido_por_usuario:
            if instance.estado == 'respondida':
                instance.leido_por_usuario = True
                instance.save(update_fields=['leido_por_usuario'])
        
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def mis_consultas(self, request):
        """Obtener consultas del usuario actual."""
        consultas = Consulta.objects.filter(usuario=request.user)
        serializer = ConsultaListSerializer(consultas, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def pendientes(self, request):
        """Obtener consultas pendientes (para expertos)."""
        if request.user.role not in ['experto', 'admin']:
            return Response(
                {'error': 'No autorizado'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        consultas = Consulta.objects.filter(
            estado__in=['pendiente', 'en_revision']
        ).order_by('-prioridad', 'created_at')
        
        serializer = ConsultaListSerializer(consultas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def asignar(self, request, pk=None):
        """Asignar consulta a un experto."""
        if request.user.role not in ['experto', 'admin']:
            return Response(
                {'error': 'No autorizado'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        consulta = self.get_object()
        experto_id = request.data.get('experto_id', request.user.id)
        
        consulta.experto_asignado_id = experto_id
        consulta.estado = 'en_revision'
        consulta.save()
        
        return Response({'message': 'Consulta asignada correctamente.'})

    @action(detail=True, methods=['post'])
    def responder(self, request, pk=None):
        """Responder una consulta."""
        if request.user.role not in ['experto', 'admin']:
            return Response(
                {'error': 'No autorizado'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        consulta = self.get_object()
        serializer = ConsultaResponderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.update(consulta, serializer.validated_data)
        
        return Response({
            'message': 'Consulta respondida correctamente.',
            'consulta': ConsultaDetailSerializer(consulta).data
        })

    @action(detail=True, methods=['post'])
    def feedback(self, request, pk=None):
        """Enviar feedback de una consulta."""
        consulta = self.get_object()
        
        if consulta.usuario != request.user:
            return Response(
                {'error': 'Solo puedes calificar tus propias consultas'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        if consulta.estado != 'respondida':
            return Response(
                {'error': 'Solo puedes calificar consultas respondidas'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = ConsultaFeedbackSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.update(consulta, serializer.validated_data)
        
        return Response({'message': 'Gracias por tu feedback.'})

    @action(detail=True, methods=['post'])
    def agregar_nota(self, request, pk=None):
        """Agregar nota interna a una consulta."""
        if request.user.role not in ['experto', 'admin']:
            return Response(
                {'error': 'No autorizado'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        consulta = self.get_object()
        contenido = request.data.get('contenido', '')
        
        if not contenido:
            return Response(
                {'error': 'El contenido es requerido'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        nota = NotaConsulta.objects.create(
            consulta=consulta,
            autor=request.user,
            contenido=contenido
        )
        
        return Response(NotaConsultaSerializer(nota).data)

    @action(detail=False, methods=['get'])
    def estadisticas(self, request):
        """Estadísticas de consultas."""
        user = request.user
        
        if user.role in ['experto', 'admin']:
            base_qs = Consulta.objects.all()
        else:
            base_qs = Consulta.objects.filter(usuario=user)
        
        stats = {
            'total': base_qs.count(),
            'pendientes': base_qs.filter(estado='pendiente').count(),
            'en_revision': base_qs.filter(estado='en_revision').count(),
            'respondidas': base_qs.filter(estado='respondida').count(),
            'cerradas': base_qs.filter(estado='cerrada').count(),
        }
        
        if user.role in ['experto', 'admin']:
            # Estadísticas adicionales para expertos
            stats['sin_asignar'] = base_qs.filter(
                estado='pendiente', 
                experto_asignado__isnull=True
            ).count()
            stats['mis_asignadas'] = base_qs.filter(
                experto_asignado=user,
                estado__in=['pendiente', 'en_revision']
            ).count()
        
        return Response(stats)


class NotificacionViewSet(viewsets.ModelViewSet):
    """ViewSet para notificaciones."""
    serializer_class = NotificacionSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'patch']

    def get_queryset(self):
        return Notificacion.objects.filter(usuario=self.request.user)

    @action(detail=False, methods=['get'])
    def no_leidas(self, request):
        """Obtener notificaciones no leídas."""
        notificaciones = self.get_queryset().filter(leida=False)[:10]
        serializer = self.get_serializer(notificaciones, many=True)
        return Response({
            'count': self.get_queryset().filter(leida=False).count(),
            'notificaciones': serializer.data
        })

    @action(detail=False, methods=['post'])
    def marcar_todas_leidas(self, request):
        """Marcar todas las notificaciones como leídas."""
        self.get_queryset().filter(leida=False).update(leida=True)
        return Response({'message': 'Notificaciones marcadas como leídas.'})

    @action(detail=True, methods=['post'])
    def marcar_leida(self, request, pk=None):
        """Marcar una notificación como leída."""
        notificacion = self.get_object()
        notificacion.leida = True
        notificacion.save()
        return Response({'message': 'Notificación marcada como leída.'})
