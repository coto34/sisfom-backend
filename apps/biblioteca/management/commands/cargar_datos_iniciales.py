"""
Management command to load initial data for SISFOM.
"""
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from apps.biblioteca.models import Seccion, Dependencia, Articulo, PasoProcedimiento, TerminoGlosario, CategoriaDocumento
from apps.users.models import Municipalidad
from apps.chatbot.services import crear_respuestas_frecuentes_iniciales


class Command(BaseCommand):
    help = 'Carga datos iniciales para SISFOM'

    def handle(self, *args, **options):
        self.stdout.write('Cargando datos iniciales...')
        
        self.crear_secciones()
        self.crear_dependencias()
        self.crear_categorias_documentos()
        self.crear_glosario()
        self.crear_articulos_fundamentos()
        self.crear_procedimientos()
        self.crear_municipalidades_demo()
        crear_respuestas_frecuentes_iniciales()
        
        self.stdout.write(self.style.SUCCESS('✅ Datos iniciales cargados correctamente'))

    def crear_secciones(self):
        """Crear secciones principales de la biblioteca."""
        secciones = [
            {'nombre': 'Fundamentos', 'descripcion': '¿Qué son los procedimientos administrativos?', 'icono': '📖', 'orden': 1},
            {'nombre': 'Cómo Elaborar', 'descripcion': 'Guía paso a paso para crear procedimientos', 'icono': '✏️', 'orden': 2},
            {'nombre': 'Procedimientos', 'descripcion': 'Catálogo de procedimientos por dependencia', 'icono': '📋', 'orden': 3},
            {'nombre': 'Recursos', 'descripcion': 'Glosario, plantillas y base legal', 'icono': '📚', 'orden': 4},
        ]
        
        for s in secciones:
            Seccion.objects.get_or_create(nombre=s['nombre'], defaults=s)
        
        self.stdout.write('  - Secciones creadas')

    def crear_dependencias(self):
        """Crear las 13 dependencias municipales."""
        dependencias = [
            {'nombre': 'Secretaría Municipal', 'nombre_corto': 'Secretaría', 'icono': '📝', 'color': 'blue', 'orden': 1},
            {'nombre': 'Unidad de Auditoría Interna', 'nombre_corto': 'Auditoría', 'icono': '🔍', 'color': 'purple', 'orden': 2},
            {'nombre': 'Dirección de Administración Financiera Integrada Municipal', 'nombre_corto': 'DAFIM', 'icono': '💰', 'color': 'green', 'orden': 3},
            {'nombre': 'Dirección Municipal de Planificación', 'nombre_corto': 'DMP', 'icono': '📐', 'color': 'orange', 'orden': 4},
            {'nombre': 'Dirección Municipal de la Mujer', 'nombre_corto': 'DMM', 'icono': '👩', 'color': 'pink', 'orden': 5},
            {'nombre': 'Unidad de Acceso a la Información Pública', 'nombre_corto': 'UAIP', 'icono': '📢', 'color': 'cyan', 'orden': 6},
            {'nombre': 'Servicios Públicos', 'nombre_corto': 'Servicios', 'icono': '🏛️', 'color': 'teal', 'orden': 7},
            {'nombre': 'Juzgado de Asuntos Municipales', 'nombre_corto': 'JAM', 'icono': '⚖️', 'color': 'red', 'orden': 8},
            {'nombre': 'Recursos Humanos', 'nombre_corto': 'RRHH', 'icono': '👥', 'color': 'indigo', 'orden': 9},
            {'nombre': 'Organización Comunitaria', 'nombre_corto': 'Org. Comunitaria', 'icono': '🤝', 'color': 'amber', 'orden': 10},
            {'nombre': 'Policía Municipal', 'nombre_corto': 'PM', 'icono': '👮', 'color': 'slate', 'orden': 11},
            {'nombre': 'Policía Municipal de Tránsito', 'nombre_corto': 'PMT', 'icono': '🚦', 'color': 'yellow', 'orden': 12},
            {'nombre': 'Oficina de Ordenamiento Territorial', 'nombre_corto': 'Catastro', 'icono': '🗺️', 'color': 'lime', 'orden': 13},
        ]
        
        for d in dependencias:
            Dependencia.objects.get_or_create(nombre_corto=d['nombre_corto'], defaults=d)
        
        self.stdout.write('  - Dependencias creadas')

    def crear_categorias_documentos(self):
        """Crear categorías para organizar documentos."""
        categorias = [
            {'nombre': 'Manuales', 'descripcion': 'Manuales de organización, funciones y procedimientos', 'icono': '📘', 'orden': 1},
            {'nombre': 'Guías', 'descripcion': 'Guías metodológicas y de referencia', 'icono': '📗', 'orden': 2},
            {'nombre': 'Formatos', 'descripcion': 'Plantillas y formatos editables', 'icono': '📄', 'orden': 3},
            {'nombre': 'Normativa', 'descripcion': 'Leyes, reglamentos y acuerdos', 'icono': '⚖️', 'orden': 4},
            {'nombre': 'Capacitación', 'descripcion': 'Materiales de capacitación y talleres', 'icono': '🎓', 'orden': 5},
            {'nombre': 'Informes', 'descripcion': 'Informes y reportes oficiales', 'icono': '📊', 'orden': 6},
        ]
        
        for c in categorias:
            CategoriaDocumento.objects.get_or_create(nombre=c['nombre'], defaults=c)
        
        self.stdout.write('  - Categorías de documentos creadas')

    def crear_glosario(self):
        """Crear términos del glosario."""
        terminos = [
            {'termino': 'Contraloría General de Cuentas', 'siglas': 'CGC', 'definicion': 'Institución técnica descentralizada, con funciones fiscalizadoras de los ingresos, egresos y en general de todo interés hacendario de los organismos del Estado.'},
            {'termino': 'Consejo Departamental de Desarrollo', 'siglas': 'CODEDE', 'definicion': 'Órgano de coordinación del Sistema de Consejos de Desarrollo a nivel departamental.'},
            {'termino': 'Consejo Municipal de Desarrollo', 'siglas': 'COMUDE', 'definicion': 'Espacio de participación ciudadana a nivel municipal dentro del Sistema de Consejos de Desarrollo.'},
            {'termino': 'Dirección de Administración Financiera Integrada Municipal', 'siglas': 'DAFIM', 'definicion': 'Dependencia responsable de la gestión financiera, presupuestaria y contable de la municipalidad.'},
            {'termino': 'Dirección Municipal de la Mujer', 'siglas': 'DMM', 'definicion': 'Dependencia responsable de promover la equidad de género y el desarrollo integral de las mujeres en el municipio.'},
            {'termino': 'Dirección Municipal de Planificación', 'siglas': 'DMP', 'definicion': 'Dependencia responsable de la planificación territorial, permisos de construcción y coordinación de proyectos.'},
            {'termino': 'Instituto Nacional de Administración Pública', 'siglas': 'INAP', 'definicion': 'Institución rectora de la formación y capacitación del recurso humano del sector público.'},
            {'termino': 'Instituto de Fomento Municipal', 'siglas': 'INFOM', 'definicion': 'Institución autónoma que apoya el fortalecimiento de los gobiernos municipales de Guatemala.'},
            {'termino': 'Impuesto Único Sobre Inmuebles', 'siglas': 'IUSI', 'definicion': 'Impuesto que grava la propiedad inmueble, administrado por las municipalidades.'},
            {'termino': 'Juzgado de Asuntos Municipales', 'siglas': 'JAM', 'definicion': 'Dependencia encargada de conocer y resolver las faltas e infracciones a las ordenanzas y reglamentos municipales.'},
            {'termino': 'Ley de Acceso a la Información Pública', 'siglas': 'LAIP', 'definicion': 'Decreto 57-2008 que garantiza el derecho de toda persona a conocer información pública.'},
            {'termino': 'Policía Municipal', 'siglas': 'PM', 'definicion': 'Cuerpo de seguridad municipal encargado de velar por el orden y la seguridad en el municipio.'},
            {'termino': 'Policía Municipal de Tránsito', 'siglas': 'PMT', 'definicion': 'Dependencia responsable de ordenar y regular el tránsito vehicular y peatonal en el municipio.'},
            {'termino': 'Sistema de Contabilidad Integrada para Gobiernos Locales', 'siglas': 'SICOIN-GL', 'definicion': 'Sistema informático para la gestión financiera y contable de las municipalidades.'},
            {'termino': 'Unidad de Acceso a la Información Pública', 'siglas': 'UAIP', 'definicion': 'Unidad responsable de recibir y tramitar las solicitudes de información pública.'},
            {'termino': 'Consejo Comunitario de Desarrollo', 'siglas': 'COCODE', 'definicion': 'Organización comunitaria que representa a la población ante las autoridades municipales.'},
            {'termino': 'Plan de Ordenamiento Territorial', 'siglas': 'POT', 'definicion': 'Instrumento de planificación que regula el uso del suelo en el municipio.'},
            {'termino': 'Registro de Información Catastral', 'siglas': 'RIC', 'definicion': 'Institución pública encargada del registro y actualización de la información catastral.'},
        ]
        
        for t in terminos:
            TerminoGlosario.objects.get_or_create(siglas=t['siglas'], defaults=t)
        
        self.stdout.write('  - Glosario creado')

    def crear_articulos_fundamentos(self):
        """Crear artículos de fundamentos."""
        seccion_fundamentos = Seccion.objects.get(nombre='Fundamentos')
        
        articulos = [
            {
                'titulo': '¿Qué son los Procedimientos Administrativos?',
                'slug': 'que-son-procedimientos-administrativos',
                'codigo': 'FUND-001',
                'tipo': 'fundamento',
                'seccion': seccion_fundamentos,
                'resumen': 'Introducción a los procedimientos administrativos municipales y su importancia.',
                'contenido': '''# ¿Qué son los Procedimientos Administrativos?

Un **procedimiento administrativo** es un proceso decisional que implica tomar decisiones institucionales sobre recursos o asuntos de interés público.

## Características principales

Los procedimientos administrativos se caracterizan por:

- **Decisiones institucionales**: autorizar, aprobar, dictaminar, resolver, otorgar, adjudicar
- **Base legal**: se rigen por normas legales y controles internos
- **Documentación**: generan documentos de soporte y trazabilidad
- **Responsabilidad**: implican responsabilidad administrativa

## Diferencia con otros procedimientos

| Tipo | ¿Implica decisión? | Instrumento |
|------|-------------------|-------------|
| Procedimiento Administrativo | ✅ Sí | Manual de Normas y Procedimientos |
| Procedimiento Operativo | ❌ No | Manual Operativo |
| Procedimiento Técnico | ❌ No | Manual Técnico |
| Metodología | ❌ No | Manual Metodológico |

## Importancia

Los procedimientos administrativos garantizan:
- **Legalidad**: actuaciones conforme a la ley
- **Eficiencia**: optimización de recursos y tiempos
- **Transparencia**: trazabilidad de las decisiones
- **Control**: mecanismos de verificación y auditoría
''',
                'tiempo_lectura': 5,
                'destacado': True,
            },
            {
                'titulo': 'Principios y Reglas Técnicas',
                'slug': 'principios-reglas-tecnicas',
                'codigo': 'FUND-002',
                'tipo': 'fundamento',
                'seccion': seccion_fundamentos,
                'resumen': 'Principios de administración pública y reglas técnicas para procedimientos.',
                'contenido': '''# Principios y Reglas Técnicas

## Principios de Administración Pública

Los procedimientos administrativos se basan en:

1. **Legalidad**: toda actuación debe tener respaldo jurídico
2. **Responsabilidad**: cumplimiento del deber y consecuencias de los actos
3. **Eficacia y Eficiencia**: alcanzar objetivos con el mejor uso de recursos
4. **Transparencia y Rendición de Cuentas**: accesibilidad y responsabilidad ante la ciudadanía

## Reglas Técnicas

### 1. Segregación de Funciones

Dividir responsabilidades críticas entre diferentes personas para:
- Reducir riesgos de errores y fraude
- Evitar concentración de poder
- Fomentar supervisión cruzada

**Ejemplo**: Quien solicita el bien no puede ser quien autoriza el gasto.

### 2. Estandarización

Unificar y formalizar actividades, formatos y criterios para:
- Asegurar ejecución predecible y única
- Reducir ambigüedades y discrecionalidad
- Mejorar calidad y transparencia

### 3. Trazabilidad

Identificar, registrar y seguir cada etapa del proceso para:
- Permitir verificación y auditoría
- Detectar cuellos de botella
- Facilitar mejora continua
''',
                'tiempo_lectura': 7,
                'destacado': True,
            },
        ]
        
        for a in articulos:
            Articulo.objects.get_or_create(slug=a['slug'], defaults=a)
        
        self.stdout.write('  - Artículos de fundamentos creados')

    def crear_procedimientos(self):
        """Crear procedimientos de ejemplo (4 completos para el demo)."""
        seccion_proc = Seccion.objects.get(nombre='Procedimientos')
        
        # 1. Certificación de Actas - Secretaría
        dep_secretaria = Dependencia.objects.get(nombre_corto='Secretaría')
        art1, created = Articulo.objects.get_or_create(
            slug='certificacion-actas-concejo',
            defaults={
                'titulo': 'Certificación de Actas del Concejo Municipal',
                'codigo': 'SEC-001',
                'tipo': 'procedimiento',
                'seccion': seccion_proc,
                'dependencia': dep_secretaria,
                'resumen': 'Procedimiento para certificar actas del Concejo Municipal, dando fe pública del contenido aprobado.',
                'objetivo': 'Certificar actas del Concejo Municipal para dar fe pública que el contenido certificado fue aprobado en sesión válida.',
                'alcance': 'Aplica a Secretaría Municipal para todas las solicitudes de certificación internas y externas.',
                'normativa': '• Artículo 84 del Código Municipal\n• Normas internas de elaboración y archivo de actas',
                'documentos_adjuntos': '• Registro de certificaciones emitidas\n• Nota de entrega archivada',
                'tiempo_lectura': 5,
                'destacado': True,
            }
        )
        
        if created:
            pasos = [
                {'numero': 1, 'responsable': 'Recepcionista', 'actividad': 'Recibe solicitud interna o externa de certificación y traslada a Oficial.', 'control_interno': 'Registra solicitud'},
                {'numero': 2, 'responsable': 'Oficial', 'actividad': 'Revisión del acta en archivo físico o digital.', 'control_interno': 'Validación contra libro de Actas'},
                {'numero': 3, 'responsable': 'Oficial', 'actividad': 'Transcripción literal del acuerdo o resolución y redacción de la certificación.', 'control_interno': 'Formato de certificación con correlativo'},
                {'numero': 4, 'responsable': 'Secretario(a) Municipal', 'actividad': 'Firma del Secretario y asegura su registro en control de certificaciones.', 'control_interno': 'Firma y sello'},
                {'numero': 5, 'responsable': 'Recepcionista', 'actividad': 'Entrega al solicitante interno o externo.', 'control_interno': 'Nota de entrega con firma de recibido'},
            ]
            for p in pasos:
                PasoProcedimiento.objects.create(articulo=art1, **p)
        
        # 2. Constitución Fondo Rotativo - DAFIM
        dep_dafim = Dependencia.objects.get(nombre_corto='DAFIM')
        art2, created = Articulo.objects.get_or_create(
            slug='constitucion-fondo-rotativo',
            defaults={
                'titulo': 'Constitución del Fondo Rotativo',
                'codigo': 'DAF-001',
                'tipo': 'procedimiento',
                'seccion': seccion_proc,
                'dependencia': dep_dafim,
                'resumen': 'Procedimiento para establecer controles y criterios técnicos para el uso del fondo rotativo municipal.',
                'objetivo': 'Establecer controles y criterios técnicos para el uso, reposición y fiscalización del fondo rotativo.',
                'alcance': 'Aplica a DAFIM, Tesorería, Contabilidad y todas las unidades que utilizan el fondo rotativo.',
                'normativa': '• Manual de administración financiera integrada Municipal\n• Ley de Contrataciones y su Reglamento',
                'documentos_adjuntos': '• Solicitud con registros y firmas\n• Certificado del acuerdo de aprobación del Concejo\n• Expediente de constitución del fondo',
                'tiempo_lectura': 8,
                'destacado': True,
            }
        )
        
        if created:
            pasos = [
                {'numero': 1, 'responsable': 'Director(a) DAFIM', 'actividad': 'Elabora solicitud de constitución del Fondo Rotativo indicando el nombre del responsable y traslada a autoridad superior.', 'control_interno': 'No sobrepasa monto autorizado, incluye justificación y categorías de gasto permitidas'},
                {'numero': 2, 'responsable': 'Alcaldía o Gerencia', 'actividad': 'Analiza solicitud hasta dar su visto bueno. Traslada a Secretaría Municipal.', 'control_interno': 'Solicitud firmada y sellada'},
                {'numero': 3, 'responsable': 'Secretaría Municipal', 'actividad': 'Integra a la agenda del Concejo Municipal y lo presenta en próxima sesión.', 'control_interno': 'Certificación firmada y sellada'},
                {'numero': 4, 'responsable': 'Director(a) DAFIM', 'actividad': 'Con el acuerdo aprobado, traslada al Área de Contabilidad copia de la certificación.', 'control_interno': 'Constancia de recibido'},
                {'numero': 5, 'responsable': 'Jefatura de Contabilidad', 'actividad': 'Ingresa datos en SICOIN GL para la creación del fondo rotativo, aprueba expediente.', 'control_interno': 'Expediente y apertura en sistema'},
                {'numero': 6, 'responsable': 'Tesorería', 'actividad': 'Aprueba el pago y emite cheque a nombre de persona responsable del fondo.', 'control_interno': 'Registro en sistema'},
                {'numero': 7, 'responsable': 'Encargado(a) del fondo', 'actividad': 'Resguarda el fondo y atiende solicitudes de usuarios internos verificando requisitos.', 'control_interno': 'Verificar disponibilidad, formatos enumerados, montos máximos'},
            ]
            for p in pasos:
                PasoProcedimiento.objects.create(articulo=art2, **p)
        
        # 3. Licencias de Construcción - DMP
        dep_dmp = Dependencia.objects.get(nombre_corto='DMP')
        art3, created = Articulo.objects.get_or_create(
            slug='licencias-construccion',
            defaults={
                'titulo': 'Licencias de Construcción de Obra Mayor y Menor',
                'codigo': 'DMP-001',
                'tipo': 'procedimiento',
                'seccion': seccion_proc,
                'dependencia': dep_dmp,
                'resumen': 'Procedimiento para revisar, aprobar o rechazar licencias de construcción en la jurisdicción municipal.',
                'objetivo': 'Establecer el proceso para revisar, aprobar o rechazar la emisión de licencias de construcción.',
                'alcance': 'Aplica a DMP, Asesoría Jurídica y todas las dependencias involucradas en permisos de construcción.',
                'normativa': '• Plan de ordenamiento territorial (POT)\n• Reglamento de construcción del municipio\n• Normativa MARN, MSPAS, CONRED según tipo de obra',
                'documentos_adjuntos': '• Expediente de solicitud completo\n• Dictámenes técnicos y legales\n• Copia de licencia emitida\n• Informes de inspección',
                'tiempo_lectura': 12,
                'destacado': True,
            }
        )
        
        if created:
            pasos = [
                {'numero': 1, 'responsable': 'Ventanilla DMP', 'actividad': 'La persona interesada solicita requisitos en ventanilla.', 'control_interno': 'Formulario y requisitos'},
                {'numero': 2, 'responsable': 'Solicitante', 'actividad': 'Presenta formulario y expediente completo según el tipo de obra.', 'control_interno': 'Formulario oficial, expediente completo'},
                {'numero': 3, 'responsable': 'Ventanilla DMP', 'actividad': 'Verifica expediente completo, entrega acuse de recibo y asigna número.', 'control_interno': 'Acuse recibo y registro'},
                {'numero': 4, 'responsable': 'Encargado(a) de licencias', 'actividad': 'Asigna categoría al expediente y revisa cumplimiento de requisitos.', 'control_interno': 'Verificar apego a POT y normas'},
                {'numero': 5, 'responsable': 'Encargado(a) de licencias', 'actividad': 'Verificación del proyecto en mapas catastrales y en el sitio.', 'control_interno': 'Registros catastrales, mapas'},
                {'numero': 6, 'responsable': 'Encargado(a) de licencias', 'actividad': 'Elabora dictamen técnico que entrega a supervisor o jefatura DMP.', 'control_interno': 'Dictamen técnico firmado'},
                {'numero': 7, 'responsable': 'Asesoría Jurídica', 'actividad': 'Revisión legal del expediente y emisión de dictamen.', 'control_interno': 'Dictamen legal firmado'},
                {'numero': 8, 'responsable': 'Supervisor/Jefatura DMP', 'actividad': 'Si cumple requisitos, aprueba y entrega orden de pago. Si no cumple, notifica señalamientos.', 'control_interno': 'Licencia firmada y registrada'},
            ]
            for p in pasos:
                PasoProcedimiento.objects.create(articulo=art3, **p)
        
        # 4. Contratación de Personal - RRHH
        dep_rrhh = Dependencia.objects.get(nombre_corto='RRHH')
        art4, created = Articulo.objects.get_or_create(
            slug='contratacion-personal-011',
            defaults={
                'titulo': 'Contratación de Personal Municipal bajo Renglón 011',
                'codigo': 'RRH-001',
                'tipo': 'procedimiento',
                'seccion': seccion_proc,
                'dependencia': dep_rrhh,
                'resumen': 'Procedimiento para la selección y contratación de personal permanente en la municipalidad.',
                'objetivo': 'Establecer lineamientos para la selección y contratación de personal permanente bajo renglón 011.',
                'alcance': 'Aplica a RRHH, DAFIM, Asesoría Jurídica y todas las unidades municipales que solicitan personal.',
                'normativa': '• Ley de Servicio Municipal (Dto 1-87)\n• Código de Trabajo\n• Manual de Puestos y Funciones\n• Reglamento interior de trabajo',
                'documentos_adjuntos': '• Solicitud formal de vacante\n• Convocatoria y perfil de puesto\n• Expediente del candidato\n• Acuerdo de nombramiento y contrato',
                'tiempo_lectura': 10,
                'destacado': True,
            }
        )
        
        if created:
            pasos = [
                {'numero': 1, 'responsable': 'Jefatura solicitante', 'actividad': 'Solicita ante RRHH la apertura de vacante y justifica la necesidad.', 'control_interno': 'Solicitud formal, informe de necesidad'},
                {'numero': 2, 'responsable': 'RRHH y DAFIM', 'actividad': 'Verificación presupuestaria y existencia del puesto en el Manual de puestos.', 'control_interno': 'Nota que confirma o devuelve'},
                {'numero': 3, 'responsable': 'Recursos Humanos', 'actividad': 'Elabora convocatoria y publica la vacante de forma pública.', 'control_interno': 'Verificación de requisitos y perfil'},
                {'numero': 4, 'responsable': 'Recursos Humanos', 'actividad': 'Recibe y revisa expedientes de candidatos.', 'control_interno': 'Lista de cotejo de documentos'},
                {'numero': 5, 'responsable': 'Comité de selección', 'actividad': 'Evalúa y entrevista candidatos con base a guía aprobada.', 'control_interno': 'Guías de pruebas/entrevistas, informe de resultados'},
                {'numero': 6, 'responsable': 'Comité de selección', 'actividad': 'Selecciona candidato idóneo y recomienda nombramiento.', 'control_interno': 'Oficio y acta del comité'},
                {'numero': 7, 'responsable': 'Autoridad nominadora', 'actividad': 'Revisa expediente completo y emite acuerdo de nombramiento.', 'control_interno': 'Expediente completo'},
                {'numero': 8, 'responsable': 'RRHH', 'actividad': 'Notifica al candidato y solicita cumplir requisitos de ingreso.', 'control_interno': 'Documentos requeridos al ingreso'},
                {'numero': 9, 'responsable': 'RRHH y Asesoría', 'actividad': 'Elabora contrato, pasa a revisión jurídica y firma.', 'control_interno': 'Contrato firmado, registro en nóminas'},
                {'numero': 10, 'responsable': 'RRHH y Jefatura', 'actividad': 'Organiza y realiza la inducción de la persona al puesto.', 'control_interno': 'Plan de inducción entregado'},
            ]
            for p in pasos:
                PasoProcedimiento.objects.create(articulo=art4, **p)
        
        self.stdout.write('  - Procedimientos de ejemplo creados')

    def crear_municipalidades_demo(self):
        """Crear algunas municipalidades de ejemplo para el demo."""
        municipalidades = [
            {'nombre': 'Guatemala', 'departamento': 'Guatemala', 'codigo': 'GT-01'},
            {'nombre': 'Mixco', 'departamento': 'Guatemala', 'codigo': 'GT-02'},
            {'nombre': 'Villa Nueva', 'departamento': 'Guatemala', 'codigo': 'GT-03'},
            {'nombre': 'Quetzaltenango', 'departamento': 'Quetzaltenango', 'codigo': 'QZ-01'},
            {'nombre': 'Huehuetenango', 'departamento': 'Huehuetenango', 'codigo': 'HU-01'},
            {'nombre': 'Cobán', 'departamento': 'Alta Verapaz', 'codigo': 'AV-01'},
            {'nombre': 'Escuintla', 'departamento': 'Escuintla', 'codigo': 'ES-01'},
            {'nombre': 'Antigua Guatemala', 'departamento': 'Sacatepéquez', 'codigo': 'SA-01'},
        ]
        
        for m in municipalidades:
            Municipalidad.objects.get_or_create(codigo=m['codigo'], defaults=m)
        
        self.stdout.write('  - Municipalidades de ejemplo creadas')
        
        # Crear usuarios de demo
        self.crear_usuarios_demo()
    
    def crear_usuarios_demo(self):
        """Crear usuarios de demostración."""
        from apps.users.models import User
        
        # Municipalidad de Guatemala para el demo
        muni_gt = Municipalidad.objects.filter(codigo='GT-01').first()
        
        # Usuario funcionario demo
        if not User.objects.filter(username='demo').exists():
            User.objects.create_user(
                username='demo',
                email='demo@infom.gob.gt',
                password='demo1234',
                first_name='Usuario',
                last_name='Demo',
                role='funcionario',
                municipalidad=muni_gt,
            )
            self.stdout.write('  - Usuario demo creado (demo/demo1234)')
        
        # Usuario experto demo
        if not User.objects.filter(username='experto').exists():
            User.objects.create_user(
                username='experto',
                email='experto@infom.gob.gt',
                password='experto1234',
                first_name='Experto',
                last_name='INFOM',
                role='experto',
            )
            self.stdout.write('  - Usuario experto creado (experto/experto1234)')
        
        # Usuario admin demo
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@infom.gob.gt',
                password='admin1234',
                first_name='Admin',
                last_name='SISFOM',
                role='admin',
            )
            self.stdout.write('  - Usuario admin creado (admin/admin1234)')
