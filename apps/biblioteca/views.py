"""
Views for biblioteca app.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q

from .models import Seccion, Dependencia, Articulo, PasoProcedimiento, TerminoGlosario, CategoriaDocumento, Documento
from .serializers import (
    SeccionSerializer, DependenciaSerializer,
    ArticuloListSerializer, ArticuloDetailSerializer,
    PasoProcedimientoSerializer, TerminoGlosarioSerializer,
    BusquedaResultadoSerializer, CategoriaDocumentoSerializer, DocumentoSerializer
)


class SeccionViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para secciones de la biblioteca."""
    queryset = Seccion.objects.filter(activo=True)
    serializer_class = SeccionSerializer
    permission_classes = [AllowAny]
    pagination_class = None


class DependenciaViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para dependencias municipales."""
    queryset = Dependencia.objects.filter(activo=True)
    serializer_class = DependenciaSerializer
    permission_classes = [AllowAny]
    pagination_class = None

    @action(detail=True, methods=['get'])
    def articulos(self, request, pk=None):
        """Obtener artículos de una dependencia."""
        dependencia = self.get_object()
        articulos = Articulo.objects.filter(
            dependencia=dependencia, 
            activo=True
        )
        serializer = ArticuloListSerializer(articulos, many=True)
        return Response(serializer.data)


class ArticuloViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para artículos/procedimientos."""
    queryset = Articulo.objects.filter(activo=True)
    permission_classes = [AllowAny]
    lookup_field = 'slug'

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ArticuloDetailSerializer
        return ArticuloListSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtros
        tipo = self.request.query_params.get('tipo')
        seccion = self.request.query_params.get('seccion')
        dependencia = self.request.query_params.get('dependencia')
        destacado = self.request.query_params.get('destacado')
        
        if tipo:
            queryset = queryset.filter(tipo=tipo)
        if seccion:
            # Handle both ID and name
            if seccion.isdigit():
                queryset = queryset.filter(seccion_id=seccion)
            else:
                queryset = queryset.filter(seccion__nombre__iexact=seccion)
        if dependencia:
            # Handle both ID and name_corto
            if dependencia.isdigit():
                queryset = queryset.filter(dependencia_id=dependencia)
            else:
                queryset = queryset.filter(dependencia__nombre_corto__iexact=dependencia)
        if destacado:
            queryset = queryset.filter(destacado=True)
            
        return queryset

    def retrieve(self, request, *args, **kwargs):
        """Override para incrementar vistas."""
        instance = self.get_object()
        instance.incrementar_vistas()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def destacados(self, request):
        """Obtener artículos destacados."""
        articulos = self.get_queryset().filter(destacado=True)[:6]
        serializer = ArticuloListSerializer(articulos, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def recientes(self, request):
        """Obtener artículos más recientes."""
        articulos = self.get_queryset().order_by('-created_at')[:10]
        serializer = ArticuloListSerializer(articulos, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def populares(self, request):
        """Obtener artículos más vistos."""
        articulos = self.get_queryset().order_by('-vistas')[:10]
        serializer = ArticuloListSerializer(articulos, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def relacionados(self, request, slug=None):
        """Obtener artículos relacionados."""
        articulo = self.get_object()
        relacionados = self.get_queryset().filter(
            Q(dependencia=articulo.dependencia) | Q(seccion=articulo.seccion)
        ).exclude(id=articulo.id)[:5]
        serializer = ArticuloListSerializer(relacionados, many=True)
        return Response(serializer.data)


class TerminoGlosarioViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para términos del glosario."""
    queryset = TerminoGlosario.objects.filter(activo=True)
    serializer_class = TerminoGlosarioSerializer
    permission_classes = [AllowAny]
    pagination_class = None

    def get_queryset(self):
        queryset = super().get_queryset()
        buscar = self.request.query_params.get('buscar')
        if buscar:
            queryset = queryset.filter(
                Q(termino__icontains=buscar) | Q(siglas__icontains=buscar)
            )
        return queryset

    @action(detail=False, methods=['get'])
    def por_sigla(self, request):
        """Buscar término por sigla exacta."""
        sigla = request.query_params.get('sigla', '').upper()
        if not sigla:
            return Response({'error': 'Parámetro sigla requerido'}, status=400)
        
        try:
            termino = TerminoGlosario.objects.get(siglas__iexact=sigla)
            return Response(TerminoGlosarioSerializer(termino).data)
        except TerminoGlosario.DoesNotExist:
            return Response({'error': 'Término no encontrado'}, status=404)


class CategoriaDocumentoViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para categorías de documentos."""
    queryset = CategoriaDocumento.objects.filter(activo=True)
    serializer_class = CategoriaDocumentoSerializer
    permission_classes = [AllowAny]
    pagination_class = None


class DocumentoViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para documentos descargables."""
    queryset = Documento.objects.filter(activo=True)
    serializer_class = DocumentoSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtros
        categoria = self.request.query_params.get('categoria')
        dependencia = self.request.query_params.get('dependencia')
        tipo = self.request.query_params.get('tipo')
        destacado = self.request.query_params.get('destacado')
        buscar = self.request.query_params.get('buscar')
        
        if categoria:
            queryset = queryset.filter(categoria_id=categoria)
        if dependencia:
            queryset = queryset.filter(dependencia_id=dependencia)
        if tipo:
            queryset = queryset.filter(tipo=tipo)
        if destacado:
            queryset = queryset.filter(destacado=True)
        if buscar:
            queryset = queryset.filter(
                Q(titulo__icontains=buscar) | Q(descripcion__icontains=buscar)
            )
            
        return queryset

    @action(detail=True, methods=['post'])
    def descargar(self, request, pk=None):
        """Registrar descarga y devolver URL."""
        documento = self.get_object()
        documento.incrementar_descargas()
        return Response({
            'url': request.build_absolute_uri(documento.archivo.url),
            'descargas': documento.descargas
        })

    @action(detail=False, methods=['get'])
    def destacados(self, request):
        """Obtener documentos destacados."""
        documentos = self.get_queryset().filter(destacado=True)[:6]
        serializer = self.get_serializer(documentos, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def recientes(self, request):
        """Obtener documentos más recientes."""
        documentos = self.get_queryset().order_by('-created_at')[:10]
        serializer = self.get_serializer(documentos, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def populares(self, request):
        """Obtener documentos más descargados."""
        documentos = self.get_queryset().order_by('-descargas')[:10]
        serializer = self.get_serializer(documentos, many=True)
        return Response(serializer.data)


class BusquedaView(viewsets.ViewSet):
    """ViewSet para búsqueda global (Spotlight)."""
    permission_classes = [AllowAny]

    def list(self, request):
        """Búsqueda global en todo el contenido."""
        query = request.query_params.get('q', '').strip()
        if len(query) < 2:
            return Response([])

        resultados = []

        # Buscar en artículos
        articulos = Articulo.objects.filter(
            activo=True
        ).filter(
            Q(titulo__icontains=query) |
            Q(resumen__icontains=query) |
            Q(codigo__icontains=query) |
            Q(contenido__icontains=query)
        )[:10]

        for art in articulos:
            relevancia = 1.0
            if query.lower() in art.titulo.lower():
                relevancia = 2.0
            if art.codigo and query.lower() in art.codigo.lower():
                relevancia = 2.5
                
            resultados.append({
                'tipo': 'articulo',
                'id': art.id,
                'titulo': art.titulo,
                'descripcion': art.resumen[:100] if art.resumen else '',
                'url': f'/biblioteca/{art.slug}',
                'relevancia': relevancia
            })

        # Buscar en dependencias
        dependencias = Dependencia.objects.filter(
            activo=True
        ).filter(
            Q(nombre__icontains=query) |
            Q(nombre_corto__icontains=query)
        )[:5]

        for dep in dependencias:
            resultados.append({
                'tipo': 'dependencia',
                'id': dep.id,
                'titulo': dep.nombre,
                'descripcion': f'{dep.total_procedimientos} procedimientos',
                'url': f'/biblioteca/dependencia/{dep.id}',
                'relevancia': 1.5
            })

        # Buscar en glosario
        terminos = TerminoGlosario.objects.filter(
            activo=True
        ).filter(
            Q(termino__icontains=query) |
            Q(siglas__icontains=query)
        )[:5]

        for term in terminos:
            resultados.append({
                'tipo': 'glosario',
                'id': term.id,
                'titulo': term.siglas or term.termino,
                'descripcion': term.definicion[:100],
                'url': f'/recursos/glosario#{term.id}',
                'relevancia': 1.2
            })

        # Buscar en documentos
        documentos = Documento.objects.filter(
            activo=True
        ).filter(
            Q(titulo__icontains=query) |
            Q(descripcion__icontains=query)
        )[:5]

        for doc in documentos:
            resultados.append({
                'tipo': 'documento',
                'id': doc.id,
                'titulo': doc.titulo,
                'descripcion': f'{doc.tipo.upper()} - {doc.descargas} descargas',
                'url': f'/recursos/documentos#{doc.id}',
                'relevancia': 1.3
            })

        # Ordenar por relevancia
        resultados.sort(key=lambda x: x['relevancia'], reverse=True)
        
        return Response(resultados[:15])
