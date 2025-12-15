"""
Views for users app.
"""
from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from django.utils import timezone

from .models import User, Municipalidad, Favorito, HistorialLectura
from .serializers import (
    UserSerializer, UserRegistrationSerializer, LoginSerializer,
    MunicipalidadSerializer, FavoritoSerializer, HistorialLecturaSerializer
)


class MunicipalidadViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para municipalidades (solo lectura)."""
    queryset = Municipalidad.objects.filter(activo=True)
    serializer_class = MunicipalidadSerializer
    permission_classes = [AllowAny]
    pagination_class = None  # Sin paginación para dropdown

    def get_queryset(self):
        queryset = super().get_queryset()
        departamento = self.request.query_params.get('departamento')
        if departamento:
            queryset = queryset.filter(departamento__icontains=departamento)
        return queryset


class RegisterView(generics.CreateAPIView):
    """Vista para registro de usuarios."""
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key
        }, status=status.HTTP_201_CREATED)


class LoginView(generics.GenericAPIView):
    """Vista para login de usuarios."""
    serializer_class = LoginSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data
        
        # Actualizar último acceso
        user.ultimo_acceso = timezone.now()
        user.save(update_fields=['ultimo_acceso'])
        
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key
        })


class LogoutView(generics.GenericAPIView):
    """Vista para logout de usuarios."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        request.user.auth_token.delete()
        return Response({'message': 'Sesión cerrada correctamente.'})


class ProfileView(generics.RetrieveUpdateAPIView):
    """Vista para ver y editar perfil del usuario actual."""
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


class ChangePasswordView(generics.GenericAPIView):
    """Vista para cambiar contraseña del usuario."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        current_password = request.data.get('current_password')
        new_password = request.data.get('new_password')

        if not current_password or not new_password:
            return Response(
                {'detail': 'Se requiere la contraseña actual y la nueva.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not user.check_password(current_password):
            return Response(
                {'detail': 'La contraseña actual es incorrecta.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if len(new_password) < 8:
            return Response(
                {'detail': 'La nueva contraseña debe tener al menos 8 caracteres.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user.set_password(new_password)
        user.save()
        return Response({'detail': 'Contraseña actualizada correctamente.'})


class CompleteOnboardingView(generics.GenericAPIView):
    """Vista para marcar onboarding como completado."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        request.user.onboarding_completado = True
        request.user.save(update_fields=['onboarding_completado'])
        return Response({'message': 'Onboarding completado.'})


class FavoritoViewSet(viewsets.ModelViewSet):
    """ViewSet para favoritos del usuario."""
    serializer_class = FavoritoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Favorito.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

    @action(detail=False, methods=['post'])
    def toggle(self, request):
        """Agregar o quitar de favoritos."""
        articulo_id = request.data.get('articulo_id')
        if not articulo_id:
            return Response(
                {'error': 'articulo_id es requerido.'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        favorito, created = Favorito.objects.get_or_create(
            usuario=request.user,
            articulo_id=articulo_id
        )
        
        if not created:
            favorito.delete()
            return Response({'favorito': False, 'message': 'Eliminado de favoritos.'})
        
        return Response({'favorito': True, 'message': 'Agregado a favoritos.'})


class HistorialLecturaViewSet(viewsets.ModelViewSet):
    """ViewSet para historial de lectura."""
    serializer_class = HistorialLecturaSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'patch']

    def get_queryset(self):
        return HistorialLectura.objects.filter(usuario=self.request.user)[:20]

    def perform_create(self, serializer):
        # Crear o actualizar el historial
        articulo_id = self.request.data.get('articulo')
        historial, created = HistorialLectura.objects.update_or_create(
            usuario=self.request.user,
            articulo_id=articulo_id,
            defaults={'progreso': self.request.data.get('progreso', 0)}
        )
        return historial

    @action(detail=False, methods=['post'])
    def registrar(self, request):
        """Registrar o actualizar lectura de un artículo."""
        articulo_id = request.data.get('articulo_id')
        progreso = request.data.get('progreso', 0)
        
        if not articulo_id:
            return Response(
                {'error': 'articulo_id es requerido.'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        historial, created = HistorialLectura.objects.update_or_create(
            usuario=request.user,
            articulo_id=articulo_id,
            defaults={'progreso': progreso}
        )
        
        return Response(HistorialLecturaSerializer(historial).data)
