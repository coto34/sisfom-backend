"""
URL routes for consultas app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ConsultaViewSet, NotificacionViewSet

router = DefaultRouter()
router.register('consultas', ConsultaViewSet, basename='consultas')
router.register('notificaciones', NotificacionViewSet, basename='notificaciones')

urlpatterns = [
    path('', include(router.urls)),
]
