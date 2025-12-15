"""
URL routes for biblioteca app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SeccionViewSet, DependenciaViewSet, ArticuloViewSet,
    TerminoGlosarioViewSet, BusquedaView,
    CategoriaDocumentoViewSet, DocumentoViewSet
)

router = DefaultRouter()
router.register('secciones', SeccionViewSet)
router.register('dependencias', DependenciaViewSet)
router.register('articulos', ArticuloViewSet)
router.register('glosario', TerminoGlosarioViewSet)
router.register('buscar', BusquedaView, basename='buscar')
router.register('categorias-documentos', CategoriaDocumentoViewSet)
router.register('documentos', DocumentoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
