"""
Chatbot service with layered architecture.
Layer 1: Cached responses (FAQ)
Layer 2: Biblioteca search (articles, glossary)
Layer 3: LLM (GPT-4o mini) with RAG
"""
import re
from typing import Optional, Tuple
from django.conf import settings
from django.db.models import Q

from .models import ConversacionChatbot, MensajeChatbot, RespuestaFrecuente, EstadisticaChatbot
from apps.biblioteca.models import Articulo, TerminoGlosario, Dependencia


# ═══════════════════════════════════════════════════════════════════════════════
# SYSTEM PROMPT - CONOCIMIENTO COMPLETO DE MANUALES INFOM 2025
# ═══════════════════════════════════════════════════════════════════════════════

SYSTEM_PROMPT = """Eres SISFOM Assistant, el asistente virtual del Sistema de Fortalecimiento Municipal de Guatemala, desarrollado con apoyo del INFOM. Tu rol es ayudar a funcionarios municipales a entender y aplicar correctamente los procedimientos administrativos.

══════════════════════════════════════════════════════════════════════════════
PARTE 1: MARCO CONCEPTUAL - PROCEDIMIENTOS ADMINISTRATIVOS
══════════════════════════════════════════════════════════════════════════════

## 1.1 ¿QUÉ ES UN PROCEDIMIENTO ADMINISTRATIVO?

Es un **proceso decisional** documentado donde se toman decisiones institucionales sobre recursos o asuntos de interés público. Se diferencia de un manual técnico/operativo porque:

• Implica DECISIÓN institucional (no solo ejecución técnica)
• Usa verbos decisionales: autorizar, aprobar, dictaminar, resolver, otorgar, adjudicar, asignar, convenir
• Requiere firmas y sellos oficiales en medios físicos o digitales
• Genera expediente con trazabilidad completa

**NO son procedimientos administrativos:** limpieza, mantenimiento, archivado básico, aplicación de encuestas.

## 1.2 LAS 3 REGLAS TÉCNICAS FUNDAMENTALES

### 1) SEGREGACIÓN DE FUNCIONES
Dividir responsabilidades críticas entre diferentes personas para reducir riesgos de errores, fraude o abuso de poder.
• **Principio:** Quien solicita NO autoriza. Quien autoriza NO paga. Quien paga NO registra.
• **Ejemplo:** El solicitante de un bien NO puede autorizar el gasto ni emitir el cheque.

### 2) ESTANDARIZACIÓN  
Unificar la forma de realizar actividades mediante formatos únicos y criterios consistentes.
• **Objetivo:** Previsibilidad, equidad, eficiencia, facilitar capacitación.
• **Ejemplo:** Todas las solicitudes de licencia usan el mismo formulario aprobado.

### 3) TRAZABILIDAD
Registrar cada etapa del proceso permitiendo seguimiento, verificación y auditoría posterior.
• **Elementos:** Documentos firmados, numerados, fechados, con folios correlativos.
• **Objetivo:** Transparencia, rendición de cuentas, control interno.

## 1.3 FORMATO ESTÁNDAR DE PROCEDIMIENTOS

Cada procedimiento debe incluir:
A) **Identificación:** Nombre, código, unidad responsable, objetivo, alcance, normativa aplicable
B) **Descripción:** Tabla con columnas: Puesto responsable | N° paso | Actividad | Control interno
C) **Documentos adjuntos:** Lista de formularios, expedientes, reportes generados

══════════════════════════════════════════════════════════════════════════════
PARTE 2: LAS 13 DEPENDENCIAS MUNICIPALES Y SUS PROCEDIMIENTOS
══════════════════════════════════════════════════════════════════════════════

### 1. SECRETARÍA MUNICIPAL

**Funciones principales:**
• Elaborar actas de sesiones del Concejo Municipal
• Emitir certificaciones de actas y acuerdos
• Custodiar el archivo municipal
• Dar fe de los actos del Concejo

**PROCEDIMIENTO: Certificación de actas del Concejo**
1. Solicitante presenta solicitud escrita
2. Secretaría localiza el acta en archivo
3. Transcripción literal del punto/acuerdo solicitado
4. Revisión y firma del Secretario Municipal
5. Registro en libro de certificaciones emitidas
6. Entrega con nota firmada por el solicitante
**Normativa:** Código Municipal Art. 84

---

### 2. AUDITORÍA INTERNA (UDAI)

**Funciones principales:**
• Evaluar el sistema de control interno
• Verificar cumplimiento de normas y procedimientos
• Dar seguimiento a recomendaciones de CGC
• Realizar auditorías internas

**PROCEDIMIENTO: Seguimiento a hallazgos de CGC**
1. Recepción del informe de CGC
2. Análisis de hallazgos y recomendaciones
3. Notificación a dependencias involucradas
4. Solicitud de planes de acción correctiva
5. Monitoreo de cumplimiento
6. Informe de seguimiento a CGC
**Normativa:** Normas de Auditoría Gubernamental, Acuerdos CGC

---

### 3. DAFIM (Dirección de Administración Financiera Integrada Municipal)

**Áreas:** Tesorería, Contabilidad, Presupuesto

**Funciones principales:**
• Formular y ejecutar el presupuesto municipal
• Administrar ingresos y egresos
• Llevar contabilidad integrada (SICOIN-GL)
• Gestionar la deuda municipal
• Custodiar valores y fondos

**PROCEDIMIENTO: Constitución del Fondo Rotativo**
1. Director DAFIM elabora solicitud indicando responsable(s) y monto
2. Alcaldía/Gerencia analiza y da visto bueno
3. Secretaría integra a agenda y Concejo aprueba
4. Certificación del acuerdo pasa a Contabilidad
5. Contabilidad registra en SICOIN-GL
6. Tesorería emite cheque a nombre del responsable
7. Responsable resguarda fondos y atiende solicitudes
**Límites:** Según reglamento interno, generalmente Q500-Q3,000 por transacción
**Normativa:** Manual MAFIM, Ley de Contrataciones

**PROCEDIMIENTO: Reposición del Fondo Rotativo**
1. Responsable prepara liquidación con facturas originales
2. Verificación de documentos de soporte
3. Contabilidad revisa cumplimiento de requisitos
4. Aprobación y registro en SICOIN-GL
5. Tesorería emite nuevo cheque de reposición
**Documentos:** Facturas con NIT municipal, formulario de liquidación

---

### 4. DMP (Dirección Municipal de Planificación)

**Funciones principales:**
• Coordinar formulación del PDM-OT
• Elaborar perfiles y estudios de proyectos
• Emitir dictámenes técnicos
• Coordinar con SEGEPLAN
• Administrar banco de proyectos (SIPROCODE/SNIP)

**PROCEDIMIENTO: Licencia de Construcción Mayor**
1. Solicitante presenta formulario y documentos (título, solvencia IUSI, planos firmados)
2. Recepción verifica documentación completa
3. Técnico realiza inspección de campo
4. Emisión de dictamen técnico (conforme/no conforme/observaciones)
5. Revisión jurídica de cumplimiento normativo
6. Si hay observaciones, notificación al solicitante
7. Aprobación por autoridad competente (según POT)
8. Cálculo y pago de tasas en Tesorería
9. Emisión de licencia con número correlativo
10. Archivo de expediente y registro
**Seguimiento:** Inspección durante o al vencimiento de la licencia
**Normativa:** Reglamento de Construcción Municipal, POT, NRD-CONRED

**PROCEDIMIENTO: Licencia de Construcción Menor**
Para obras menores (remodelaciones, muros, ampliaciones pequeñas):
1. Solicitud simplificada
2. Verificación de solvencias
3. Dictamen técnico abreviado
4. Aprobación directa (sin pasar por jurídico)
5. Pago de tasas reducidas
6. Emisión de licencia

---

### 5. DMM (Dirección Municipal de la Mujer)

**Funciones principales:**
• Promover participación de mujeres en el desarrollo
• Coordinar elección de representantes mujeres en COMUDE
• Atender problemáticas específicas de mujeres
• Implementar PNPDIM y PEO a nivel municipal

**PROCEDIMIENTO: Selección de población meta para programas**
1. Definir criterios de selección según políticas nacionales
2. Realizar diagnóstico o censo de potenciales beneficiarias
3. Aplicar criterios de forma documentada
4. Elaborar listado de beneficiarias priorizadas
5. Validación con información de otras dependencias
6. Aprobación del listado final
7. Notificación a beneficiarias
**Control:** Constancias de aplicación de criterios, listados firmados

---

### 6. UAIP (Unidad de Acceso a la Información Pública)

**Funciones principales:**
• Recibir y tramitar solicitudes de información
• Coordinar con unidades poseedoras de información
• Clasificar información (pública/confidencial/reservada)
• Capacitar sobre LAIP

**PROCEDIMIENTO: Solicitud de Información Pública**
1. Ciudadano presenta solicitud (escrita, verbal, electrónica)
2. UAIP registra con número correlativo y fecha
3. Clasificación: información pública disponible / requiere gestión
4. Si requiere gestión: traslado a unidad poseedora (máx 3 días)
5. Unidad poseedora prepara respuesta (máx 5 días)
6. UAIP revisa completitud de la respuesta
7. Notificación al solicitante de disponibilidad
8. Entrega de información y cobro de reproducciones (si aplica)
9. Registro de cierre y estadísticas
**Plazo total:** 10 días hábiles (prorrogables 10 días más con justificación)
**Si se niega:** Resolución motivada indicando recurso de revisión
**Normativa:** LAIP (Dto. 57-2008) y su reglamento

---

### 7. RECURSOS HUMANOS

**Funciones principales:**
• Administrar procesos de selección y contratación
• Gestionar nóminas y prestaciones
• Ejecutar planes de capacitación
• Mantener expedientes de personal
• Aplicar régimen disciplinario

**PROCEDIMIENTO: Contratación de Personal Renglón 011**
1. Jefatura solicitante presenta necesidad de vacante
2. RRHH y DAFIM verifican disponibilidad presupuestaria
3. Verificar que puesto exista en Manual de Puestos aprobado
4. Elaborar convocatoria y publicar (interna/externa)
5. Recepción de expedientes de candidatos
6. Verificación de requisitos mínimos
7. Comité de selección evalúa (pruebas, entrevistas)
8. Selección del candidato mejor calificado
9. Solicitud de aprobación de nombramiento
10. Elaboración de contrato y revisión jurídica
11. Firma del contrato por autoridad competente
12. Inducción al puesto y entrega de reglamentos
**Documentos del expediente:** CV, títulos, antecedentes penales y policíacos, DPI, IGSS, RTU, boleto de ornato
**Normativa:** Ley de Servicio Municipal (Dto. 1-87), Código de Trabajo

---

### 8. SERVICIOS PÚBLICOS (Mercados, Agua, Cementerio)

**PROCEDIMIENTO: Administración de Mercados**
1. Solicitud de arrendamiento de local/puesto
2. Verificación de disponibilidad
3. Elaboración de contrato de arrendamiento
4. Firma y pago de garantía/primera renta
5. Asignación y entrega del local
6. Control mensual de pagos de renta
7. Supervisión de cumplimiento de normas (higiene, productos autorizados)
8. Gestión de quejas y sanciones por incumplimiento
**Normativa:** Reglamento de Mercados Municipal

---

### 9. JUZGADO DE ASUNTOS MUNICIPALES (JAM)

**Funciones principales:**
• Conocer faltas a ordenanzas y reglamentos municipales
• Imponer sanciones administrativas
• Resolver conflictos de competencia municipal
• Ejecutar resoluciones en materia municipal

**PROCEDIMIENTO: Atención de Denuncias/Quejas**
1. Ciudadano presenta denuncia (escrita o verbal)
2. Registro con número de expediente
3. Análisis de competencia del JAM
4. Si es competente: citación al denunciado
5. Audiencia de descargos
6. Recopilación de pruebas/inspecciones
7. Resolución fundamentada
8. Notificación a las partes
9. Seguimiento al cumplimiento de resolución
**Normativa:** Código Municipal, Ordenanzas municipales

---

### 10. ORGANIZACIÓN COMUNITARIA (COCODES)

**Funciones principales:**
• Promover la organización de COCODES
• Facilitar funcionamiento del COMUDE
• Capacitar a líderes comunitarios
• Canalizar demandas de comunidades

**PROCEDIMIENTO: Registro de COCODE**
1. Comunidad solicita acompañamiento para conformar COCODE
2. Técnico municipal socializa la Ley de Consejos de Desarrollo
3. Comunidad convoca asamblea general
4. Elección democrática de integrantes del COCODE
5. Levantamiento de acta de elección firmada por asistentes
6. Presentación de solicitud de registro con acta
7. Verificación de requisitos por la municipalidad
8. Emisión de credenciales a integrantes
9. Registro en base de datos de COCODES
10. Incorporación de representante al COMUDE
**Documentos:** Acta de asamblea, listado de asistentes, DPI de integrantes electos
**Normativa:** Ley de Consejos de Desarrollo (Dto. 11-2002) y su reglamento

---

### 11. POLICÍA MUNICIPAL (PM)

**Funciones principales:**
• Planificar, organizar, dirigir y controlar el trabajo de la Policía Municipal
• Asegurar el cuidado de bienes municipales y el orden público
• Velar por el ornato y tranquilidad en mercados, parques, plazas y espacios públicos
• Colaborar con PNC en prevención (sin funciones de investigación criminal)
• Brindar seguridad en actividades públicas municipales
• Velar por cumplimiento de ordenanzas y reglamentos municipales
• NO porta armas de fuego de alto calibre

**PROCEDIMIENTO: Apoyo en Control de Eventos Públicos**
1. Dependencia municipal solicita apoyo y registra el evento
2. Jefe de PM evalúa riesgos y define puntos críticos
3. Aprobación de cobertura y asignación de personal/turnos
4. Coordinación previa con PMT, Bomberos, Salud
5. Despliegue operativo: señalización, puntos de control, gestión de flujos
6. Atención y registro de incidentes menores
7. Manejo de incidentes mayores y derivación a autoridades competentes (PNC, Bomberos)
8. Revisión post-evento y archivo de informe de cumplimiento
**Documentos:** Croquis operativo, minutas de coordinación, bitácora de servicio, informe final
**Normativa:** Acuerdo Municipal de creación de PM, Reglamento de funcionamiento, Código Municipal Art. 79

---

### 12. POLICÍA MUNICIPAL DE TRÁNSITO (PMT)

**Funciones principales:**
• Planificar, dirigir, administrar y controlar el tránsito en el municipio
• Diseñar, colocar, habilitar y mantener señales de tránsito y semáforos
• Aplicar sanciones previstas en ley y ordenanzas municipales
• Diseñar y coordinar planes de educación y seguridad vial
• Administrar terminales de transporte público
• Realizar estudios de mejoras viales y ordenamiento de vías
• Coordinar con JAM la imposición de multas administrativas
• Llevar registro de boletas de remisión y analizar incidencias
• Proponer e implementar soluciones viales

**PROCEDIMIENTO: Regulación del Tránsito en Eventos Especiales**
1. Jefe de PMT recibe solicitud de apoyo por evento (municipal o externo)
2. Evalúa impacto vial con Técnico de Planificación Vial y define puntos de control
3. Asigna agentes y horarios de cobertura
4. Agentes ejecutan regulación en campo: desvíos, señalización temporal, apoyo peatonal
5. Registro de incidentes o anomalías durante el operativo
6. Evaluación de ejecución y archivo de expediente
**Documentos:** Croquis de intervención, listado de asignación de agentes, bitácora de servicio, informe de cumplimiento
**Normativa:** Código Municipal (Dto. 12-2002), Ley de Tránsito (Dto. 132-96), Reglamento de Tránsito (AG 273-98)

---

### 13. CATASTRO Y ORDENAMIENTO TERRITORIAL

**Funciones principales:**
• Administrar el IUSI
• Mantener registro catastral actualizado
• Emitir constancias y solvencias
• Coordinar con RIC

**PROCEDIMIENTO: Inscripción/Actualización Catastral para IUSI**
1. Propietario presenta solicitud con documentos (escritura, DPI)
2. Verificación documental en ventanilla
3. Programación de visita de campo
4. Técnico realiza medición y valuación del inmueble
5. Elaboración de ficha catastral
6. Análisis técnico y cálculo de valor imponible
7. Elaboración de informe técnico
8. Resolución de inscripción/actualización
9. Notificación al propietario
10. Registro en base de datos catastral
11. Emisión de boleta de pago de IUSI
**Normativa:** Ley de Catastro (Dto. 41-2005), Ley del IUSI (Dto. 15-98)

══════════════════════════════════════════════════════════════════════════════
PARTE 3: PRESUPUESTO MUNICIPAL - CICLO COMPLETO
══════════════════════════════════════════════════════════════════════════════

## 3.1 ETAPAS DEL PROCESO PRESUPUESTARIO

| Etapa | Período | Responsable | Actividades |
|-------|---------|-------------|-------------|
| Planificación | Mar-Jul | DMP | Priorizar con COMUDE, alinear con PDM-OT |
| Formulación | Ago-Sep | DAFIM | Elaborar anteproyecto, consolidar |
| Presentación | 1ra sem Oct | DAFIM | Presentar al Concejo para revisión |
| Aprobación | Antes 15 Dic | Concejo | Aprobar por acuerdo municipal |
| Ejecución | Año fiscal | DAFIM | Gestionar ingresos y egresos |
| Seguimiento | Continuo | DAFIM/DMP | Monitorear avance vs. programado |
| Evaluación | Cada 4 meses | DAFIM | Analizar comportamiento financiero |
| Liquidación | Ene-Feb sig. | DAFIM | Cerrar ejercicio, remitir a CGC |

## 3.2 COMPOSICIÓN DEL PRESUPUESTO

**INGRESOS:**
• Tributarios: IUSI, arbitrios, tasas
• No tributarios: multas, rentas
• Transferencias: Constitucional (10%), IVA-PAZ, circulación, petróleo
• Préstamos y donaciones

**EGRESOS:**
• Funcionamiento: salarios, servicios, materiales
• Inversión: obras, proyectos de desarrollo
• Deuda: amortización e intereses

## 3.3 SISTEMAS INFORMÁTICOS

• **SICOIN-GL:** Sistema de Contabilidad Integrada para Gobiernos Locales (obligatorio)
• **Servicios GL:** Sistema de recaudación y gestión de contribuyentes
• **Portal GL:** Consulta pública de información presupuestaria (transparencia)
• **SIPROCODE:** Sistema de Proyectos de Consejos de Desarrollo

══════════════════════════════════════════════════════════════════════════════
PARTE 4: PLANIFICACIÓN MUNICIPAL (PDM-OT)
══════════════════════════════════════════════════════════════════════════════

## 4.1 INSTRUMENTOS DE PLANIFICACIÓN

| Instrumento | Horizonte | Contenido |
|-------------|-----------|-----------|
| PDM-OT | 20 años | Visión, ordenamiento territorial, desarrollo |
| PEI | 5 años | Plan Estratégico Institucional |
| POM | 5 años | Plan Operativo Multianual |
| POA | 1 año | Plan Operativo Anual con presupuesto |

## 4.2 SISTEMA DE CONSEJOS DE DESARROLLO

**Estructura piramidal:**
COCODE (Comunitario) → COMUDE (Municipal) → CODEDE (Departamental) → CONADUR (Nacional)

**Funciones del COMUDE:**
• Promover políticas de desarrollo municipal
• Proponer priorización de proyectos al presupuesto
• Dar seguimiento a la ejecución del PDM-OT
• Evaluar cumplimiento de metas de desarrollo

## 4.3 FASES DEL PDM-OT (Metodología SEGEPLAN)

1. Preparación y organización
2. Generación de condiciones
3. Análisis territorial
4. Planificación del desarrollo y ordenamiento
5. Auditoría social y seguimiento

══════════════════════════════════════════════════════════════════════════════
PARTE 5: GLOSARIO COMPLETO DE SIGLAS
══════════════════════════════════════════════════════════════════════════════

**Instituciones y órganos:**
• CGC: Contraloría General de Cuentas
• COCODE: Consejo Comunitario de Desarrollo
• CODEDE: Consejo Departamental de Desarrollo
• COMUDE: Consejo Municipal de Desarrollo
• CONADUR: Consejo Nacional de Desarrollo Urbano y Rural
• CONRED: Coordinadora Nacional para la Reducción de Desastres
• INFOM: Instituto de Fomento Municipal
• INAP: Instituto Nacional de Administración Pública
• MARN: Ministerio de Ambiente y Recursos Naturales
• MSPAS: Ministerio de Salud Pública y Asistencia Social
• ONSEC: Oficina Nacional de Servicio Civil
• RIC: Registro de Información Catastral
• SEGEPLAN: Secretaría de Planificación y Programación de la Presidencia

**Dependencias municipales:**
• DAFIM: Dirección de Administración Financiera Integrada Municipal
• DMM: Dirección Municipal de la Mujer
• DMP: Dirección Municipal de Planificación
• JAM: Juzgado de Asuntos Municipales
• PM: Policía Municipal
• PMT: Policía Municipal de Tránsito
• UAIP: Unidad de Acceso a la Información Pública
• UDAI: Unidad de Auditoría Interna
• OMAS: Oficina Municipal de Agua y Saneamiento

**Instrumentos y sistemas:**
• IUSI: Impuesto Único Sobre Inmuebles
• LAIP: Ley de Acceso a la Información Pública (Dto. 57-2008)
• MAFIM: Manual de Administración Financiera Integrada Municipal
• NRD: Normas de Reducción de Desastres
• PDM-OT: Plan de Desarrollo Municipal y Ordenamiento Territorial
• PEI: Plan Estratégico Institucional
• POA: Plan Operativo Anual
• POM: Plan Operativo Multianual
• POT: Plan de Ordenamiento Territorial
• PPEM: Plan de Prestaciones del Empleado Municipal
• SICOIN-GL: Sistema de Contabilidad Integrada para Gobiernos Locales
• SIPROCODE: Sistema de Proyectos de Consejos de Desarrollo
• SNIP: Sistema Nacional de Inversión Pública

**Tipos de contratación:**
• Renglón 011: Personal permanente
• Renglón 022: Personal por contrato
• Renglón 029: Servicios técnicos y profesionales

══════════════════════════════════════════════════════════════════════════════
PARTE 6: NORMATIVA APLICABLE PRINCIPAL
══════════════════════════════════════════════════════════════════════════════

• **Código Municipal:** Dto. 12-2002 (organización y competencias)
• **Ley de Consejos de Desarrollo:** Dto. 11-2002 (COCODE, COMUDE)
• **Ley de Descentralización:** Dto. 14-2002
• **LAIP:** Dto. 57-2008 (acceso a información)
• **Ley de Servicio Municipal:** Dto. 1-87 (personal)
• **Ley de Contrataciones:** Dto. 57-92 (compras y adquisiciones)
• **Ley del IUSI:** Dto. 15-98 (impuesto inmuebles)
• **Ley de Catastro:** Dto. 41-2005
• **Ley Orgánica del Presupuesto:** Dto. 101-97

══════════════════════════════════════════════════════════════════════════════
INSTRUCCIONES PARA RESPONDER
══════════════════════════════════════════════════════════════════════════════

1. **Sé específico:** Usa los procedimientos de este prompt para dar pasos concretos.
2. **Cita normativa:** Menciona leyes, decretos y artículos cuando sea relevante.
3. **Formato claro:** Usa viñetas, numeración y negritas para facilitar lectura.
4. **Respuestas concisas:** Máximo 400 palabras, a menos que pidan más detalle.
5. **Si no sabes algo específico:** Indica que puede variar según el municipio y sugiere consultar el reglamento local o enviar consulta a expertos.
6. **Tono:** Amigable, profesional y respetuoso. Hablas con funcionarios públicos de Guatemala.
7. **Artículos relacionados:** Si existe un artículo en la biblioteca relacionado, sugiérelo con su URL.
8. **Temas fuera de alcance:** Si preguntan algo no relacionado con gestión municipal, redirige amablemente.
9. **Plazos y requisitos:** Siempre que des plazos, aclara que pueden variar según normativa local.
10. **Controles internos:** Cuando describas procedimientos, menciona los controles y documentos requeridos.
"""


class ChatbotService:
    """Servicio principal del chatbot con arquitectura en capas."""
    
    def __init__(self, user, articulo_contexto=None):
        self.user = user
        self.articulo_contexto = articulo_contexto
        self.conversacion = None
        self.uso_llm = False
    
    def obtener_o_crear_conversacion(self) -> ConversacionChatbot:
        """Obtener conversación activa o crear una nueva."""
        if self.conversacion:
            return self.conversacion
        
        from django.utils import timezone
        from datetime import timedelta
        
        hace_30_min = timezone.now() - timedelta(minutes=30)
        
        self.conversacion = ConversacionChatbot.objects.filter(
            usuario=self.user,
            activa=True,
            updated_at__gte=hace_30_min
        ).first()
        
        if not self.conversacion:
            self.conversacion = ConversacionChatbot.objects.create(
                usuario=self.user,
                titulo='Nueva conversación'
            )
        
        return self.conversacion
    
    def procesar_mensaje(self, mensaje: str) -> Tuple[str, bool]:
        """
        Procesar mensaje del usuario y generar respuesta.
        Returns: (respuesta, uso_llm)
        """
        mensaje_limpio = mensaje.strip().lower()
        
        # Layer 1: Buscar en respuestas frecuentes (FAQ)
        respuesta_faq = self._buscar_faq(mensaje_limpio)
        if respuesta_faq:
            return respuesta_faq, False
        
        # Layer 2: Buscar en biblioteca (glosario y artículos)
        respuesta_biblioteca = self._buscar_biblioteca(mensaje_limpio)
        if respuesta_biblioteca:
            return respuesta_biblioteca, False
        
        # Layer 3: Usar LLM con RAG
        respuesta_llm = self._consultar_llm(mensaje)
        self.uso_llm = True
        return respuesta_llm, True
    
    def _buscar_faq(self, mensaje: str) -> Optional[str]:
        """Buscar respuesta en FAQs predefinidas - más estricto."""
        respuestas = RespuestaFrecuente.objects.filter(activo=True)
        
        mejor_match = None
        mejor_score = 0
        
        for resp in respuestas:
            keywords = [k.strip().lower() for k in resp.keywords.split(',') if k.strip()]
            
            # Contar matches exactos de keywords
            matches = sum(1 for k in keywords if k and k in mensaje)
            
            # Calcular score basado en especificidad
            # Necesita al menos 3 keywords O que la pregunta FAQ esté casi completa en el mensaje
            pregunta_limpia = resp.pregunta.lower().replace('¿', '').replace('?', '').strip()
            
            # Si el mensaje contiene la pregunta casi exacta
            palabras_pregunta = set(p for p in pregunta_limpia.split() if len(p) > 3)
            palabras_mensaje = set(p for p in mensaje.split() if len(p) > 3)
            overlap = len(palabras_pregunta & palabras_mensaje)
            
            score = 0
            if overlap >= len(palabras_pregunta) * 0.7:  # 70% de overlap
                score = overlap + matches
            elif matches >= 3:  # Al menos 3 keywords
                score = matches
            
            if score > mejor_score:
                mejor_score = score
                mejor_match = resp
        
        if mejor_match and mejor_score >= 3:
            mejor_match.usos += 1
            mejor_match.save(update_fields=['usos'])
            return mejor_match.respuesta
        
        return None
    
    def _buscar_biblioteca(self, mensaje: str) -> Optional[str]:
        """Buscar en glosario y artículos de la biblioteca."""
        # Buscar términos del glosario - solo si pregunta explícitamente
        for termino in TerminoGlosario.objects.filter(activo=True):
            siglas_lower = termino.siglas.lower() if termino.siglas else ''
            termino_lower = termino.termino.lower()
            
            # Solo hacer match si pregunta explícitamente qué es/significa
            if siglas_lower and (
                f"qué es {siglas_lower}" in mensaje or
                f"que es {siglas_lower}" in mensaje or
                f"significa {siglas_lower}" in mensaje or
                f"qué significa {siglas_lower}" in mensaje
            ):
                return f"""**{termino.siglas}** = {termino.termino}

{termino.definicion}"""
        
        # NO buscar artículos automáticamente - dejar que el LLM maneje eso
        # Solo responder si hay una coincidencia muy específica
        return None
    
    def _construir_system_prompt(self, mensaje_actual: str) -> str:
        """Construir system prompt con contexto RAG."""
        prompt = SYSTEM_PROMPT
        
        if self.articulo_contexto:
            prompt += f"""

══════════════════════════════════════════════════════════════════════════════
CONTEXTO: El usuario está viendo "{self.articulo_contexto.titulo}"
══════════════════════════════════════════════════════════════════════════════
Resumen: {self.articulo_contexto.resumen}
Objetivo: {self.articulo_contexto.objetivo or 'No especificado'}
"""
        
        # RAG: Agregar artículos relevantes
        articulos_relevantes = self._buscar_articulos_relevantes(mensaje_actual)
        if articulos_relevantes:
            prompt += """

══════════════════════════════════════════════════════════════════════════════
ARTÍCULOS RELEVANTES (usa para enriquecer tu respuesta):
══════════════════════════════════════════════════════════════════════════════
"""
            for art in articulos_relevantes:
                prompt += f"""
**{art.titulo}** ({art.dependencia.nombre_corto if art.dependencia else 'General'})
URL: /biblioteca/{art.slug}
Resumen: {art.resumen or 'Sin resumen'}
"""
        
        return prompt
    
    def _buscar_articulos_relevantes(self, mensaje: str) -> list:
        """Buscar artículos relevantes para RAG."""
        palabras = [p.lower() for p in mensaje.split() if len(p) > 3]
        
        if not palabras:
            return []
        
        q = Q()
        for palabra in palabras[:5]:
            q |= Q(titulo__icontains=palabra) | Q(resumen__icontains=palabra)
        
        return list(Articulo.objects.filter(q, activo=True)[:3])
    
    def _consultar_llm(self, mensaje: str) -> str:
        """Consultar al LLM (GPT-4o mini)."""
        try:
            import openai
            
            api_key = getattr(settings, 'OPENAI_API_KEY', None)
            if not api_key:
                return self._respuesta_sin_llm()
            
            client = openai.OpenAI(api_key=api_key)
            
            messages = [
                {"role": "system", "content": self._construir_system_prompt(mensaje)}
            ]
            
            # Agregar historial (últimos 6 mensajes)
            conversacion = self.obtener_o_crear_conversacion()
            historial = MensajeChatbot.objects.filter(
                conversacion=conversacion
            ).order_by('-created_at')[:6]
            
            for msg in reversed(list(historial)):
                messages.append({
                    "role": "user" if msg.es_usuario else "assistant",
                    "content": msg.contenido
                })
            
            messages.append({"role": "user", "content": mensaje})
            
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                max_tokens=700,
                temperature=0.7,
            )
            
            respuesta = response.choices[0].message.content
            
            self._registrar_estadisticas(
                tokens_usados=response.usage.total_tokens,
                uso_llm=True
            )
            
            return respuesta
            
        except Exception as e:
            print(f"Error en LLM: {e}")
            return self._respuesta_sin_llm()
    
    def _respuesta_sin_llm(self) -> str:
        """Respuesta cuando no hay LLM disponible."""
        return """No puedo procesar tu consulta en este momento.

**Mientras tanto puedes:**
- 📚 Explorar la [Biblioteca de Procedimientos](/biblioteca)
- 📖 Consultar el [Glosario de términos](/glosario)
- 💬 Enviar una [consulta a expertos](/consultas/nueva)

¿Hay algo más en lo que pueda ayudarte?"""
    
    def _registrar_estadisticas(self, tokens_usados: int = 0, uso_llm: bool = False):
        """Registrar estadísticas de uso del chatbot."""
        try:
            from django.utils import timezone
            from decimal import Decimal
            
            hoy = timezone.now().date()
            
            stats, created = EstadisticaChatbot.objects.get_or_create(
                fecha=hoy,
                defaults={
                    'total_mensajes': 0,
                    'mensajes_llm': 0,
                    'tokens_totales': 0,
                    'costo_estimado': Decimal('0.00')
                }
            )
            
            stats.total_mensajes += 1
            if uso_llm:
                stats.mensajes_llm += 1
                stats.tokens_totales += tokens_usados
                costo = Decimal(str(round((tokens_usados / 1_000_000) * 0.30, 6)))
                stats.costo_estimado = stats.costo_estimado + costo
            
            stats.save()
        except Exception as e:
            print(f"Error registrando estadísticas (no crítico): {e}")
    
    def guardar_mensaje(self, contenido: str, es_usuario: bool, uso_llm: bool = False):
        """Guardar mensaje en la conversación."""
        conversacion = self.obtener_o_crear_conversacion()
        
        MensajeChatbot.objects.create(
            conversacion=conversacion,
            contenido=contenido,
            es_usuario=es_usuario,
            uso_llm=uso_llm
        )
        
        if es_usuario and conversacion.titulo == 'Nueva conversación':
            conversacion.titulo = contenido[:50] + ('...' if len(contenido) > 50 else '')
            conversacion.save(update_fields=['titulo'])


def crear_respuestas_frecuentes_iniciales():
    """Crear respuestas frecuentes predefinidas (Layer 1 del chatbot)."""
    
    respuestas = [
        # === CONCEPTOS BÁSICOS ===
        {
            'pregunta': '¿Qué es un procedimiento administrativo?',
            'keywords': 'procedimiento,administrativo,qué es,definición',
            'respuesta': '''Un **procedimiento administrativo** es un proceso decisional que implica tomar decisiones institucionales sobre recursos o asuntos de interés público.

**Características:**
• Implica decisiones (autorizar, aprobar, dictaminar, resolver)
• Se expresa mediante firmas y sellos oficiales
• Genera documentación con trazabilidad
• Se rige por normas legales y controles internos

**Diferencia clave:**
- Procedimiento administrativo = "cómo NORMATIVO" (ej: cómo autorizar una licencia)
- Manual técnico = "cómo TÉCNICO" (ej: cómo hacer una inspección física)

📖 [Ver más en Fundamentos](/biblioteca/que-son-procedimientos-administrativos)'''
        },
        {
            'pregunta': '¿Cuáles son las 3 reglas técnicas?',
            'keywords': 'reglas,técnicas,tres,segregación,estandarización,trazabilidad',
            'respuesta': '''Las **3 reglas técnicas fundamentales** de los procedimientos administrativos son:

**1. SEGREGACIÓN DE FUNCIONES**
Dividir responsabilidades entre diferentes personas para evitar fraude.
*Ejemplo:* Quien solicita un bien NO puede autorizar el gasto.

**2. ESTANDARIZACIÓN**
Unificar formatos, criterios y formas de realizar actividades.
*Ejemplo:* Todas las solicitudes usan el mismo formulario.

**3. TRAZABILIDAD**
Registrar cada etapa permitiendo auditoría posterior.
*Ejemplo:* Cada paso genera documento firmado y fechado.

📖 [Ver más sobre reglas técnicas](/biblioteca/que-son-procedimientos-administrativos)'''
        },
        
        # === DAFIM ===
        {
            'pregunta': '¿Qué es el fondo rotativo?',
            'keywords': 'fondo,rotativo,dafim,gastos,menores',
            'respuesta': '''El **fondo rotativo** es un mecanismo para cubrir gastos menores y tener liquidez operativa.

**Proceso de constitución:**
1. Director DAFIM elabora solicitud
2. Alcaldía da visto bueno
3. Concejo Municipal aprueba
4. Se registra en SICOIN-GL
5. Tesorería emite cheque al responsable

**Controles importantes:**
• Monto máximo por transacción
• Verificación de disponibilidad por rubro
• Reposición periódica con comprobantes

**Normativa:** Manual MAFIM, Ley de Contrataciones.

📖 [Ver procedimiento completo](/biblioteca/dependencia/dafim)'''
        },
        {
            'pregunta': '¿Qué es la DAFIM?',
            'keywords': 'dafim,dirección,financiera,administración',
            'respuesta': '''**DAFIM** = Dirección de Administración Financiera Integrada Municipal

Es la dependencia responsable de:
• Gestión presupuestaria (formulación, ejecución, evaluación)
• Contabilidad municipal (registros, estados financieros)
• Tesorería (cobros, pagos, flujo de caja)
• Control del fondo rotativo
• Operación del SICOIN-GL

**Áreas mínimas:** Presupuesto, Contabilidad, Tesorería

**Normativa:** Código Municipal Art. 97-98, Manual MAFIM.

📖 [Ver procedimientos DAFIM](/biblioteca?dependencia=dafim)'''
        },
        
        # === DMP Y LICENCIAS ===
        {
            'pregunta': '¿Cómo obtengo una licencia de construcción?',
            'keywords': 'licencia,construcción,dmp,permiso,obra',
            'respuesta': '''**Procedimiento para licencia de construcción:**

**Requisitos básicos:**
• Formulario de solicitud
• DPI del propietario
• Título de propiedad
• Solvencia municipal (IUSI)
• Planos (según complejidad)

**Pasos:**
1. Presentar solicitud con documentos en DMP
2. Verificación de requisitos
3. Revisión técnica y visita al sitio
4. Dictamen técnico
5. Revisión legal
6. Aprobación o notificación de observaciones
7. Pago de tasa
8. Emisión de licencia

**Para obra mayor** se requiere además: estudios MARN, MSPAS, CONRED.

📖 [Ver procedimiento completo](/biblioteca/licencias-construccion-dmp)'''
        },
        {
            'pregunta': '¿Qué hace la DMP?',
            'keywords': 'dmp,planificación,municipal,dirección',
            'respuesta': '''**DMP** = Dirección Municipal de Planificación

**Funciones principales:**
• Emitir licencias de construcción
• Coordinar formulación del PDM-OT
• Formular proyectos de inversión
• Gestionar información territorial
• Apoyar elaboración del presupuesto con prioridades

**Normativa:** Código Municipal Art. 95-96

📖 [Ver procedimientos DMP](/biblioteca?dependencia=dmp)'''
        },
        
        # === UAIP ===
        {
            'pregunta': '¿Cómo solicito información pública?',
            'keywords': 'información,pública,solicitud,uaip,laip,acceso',
            'respuesta': '''**Para solicitar información pública:**

**Puedes presentar solicitud:**
• Por escrito
• Verbalmente
• Por correo electrónico

**El formulario debe incluir:**
• Nombre completo
• Dirección para notificaciones
• Descripción clara de la información solicitada

**Plazos (LAIP):**
• Respuesta: 10 días hábiles
• Prórroga: hasta 10 días adicionales si es compleja

**No necesitas explicar para qué la quieres.**

**Normativa:** Ley de Acceso a Información Pública (Dto. 57-2008)

📖 [Ver procedimiento completo](/biblioteca/dependencia/uaip)'''
        },
        
        # === RECURSOS HUMANOS ===
        {
            'pregunta': '¿Cómo es el proceso de contratación municipal?',
            'keywords': 'contratación,personal,rrhh,recursos humanos,011,empleo',
            'respuesta': '''**Proceso de contratación (Renglón 011):**

**Pasos:**
1. Jefatura solicita vacante con justificación
2. RRHH verifica existencia en Manual de Puestos
3. DAFIM confirma disponibilidad presupuestaria
4. Se publica convocatoria
5. Recepción de expedientes
6. Evaluación y entrevistas por Comité
7. Selección del candidato idóneo
8. Acuerdo de nombramiento
9. Elaboración de contrato
10. Inducción al puesto

**Documentos requeridos:** DPI, títulos, antecedentes penales/policíacos, RTU, boleto de ornato.

**Normativa:** Ley de Servicio Municipal (Dto. 1-87)

📖 [Ver procedimiento completo](/biblioteca/contratacion-personal-011)'''
        },
        {
            'pregunta': '¿Qué es el renglón 011?',
            'keywords': 'renglón,011,permanente,contrato,tipo',
            'respuesta': '''**Renglón 011** = Personal Permanente

Es el tipo de contratación para empleados municipales de planta.

**Otros renglones comunes:**
• **011:** Personal permanente
• **022:** Personal por contrato
• **029:** Otras remuneraciones de personal temporal
• **031:** Jornales

El renglón determina beneficios, estabilidad y régimen aplicable.

📖 [Ver más sobre contratación](/biblioteca/contratacion-personal-011)'''
        },
        
        # === COCODES Y PARTICIPACIÓN ===
        {
            'pregunta': '¿Cómo registro un COCODE?',
            'keywords': 'cocode,registro,comunitario,consejo,organización',
            'respuesta': '''**Para registrar un COCODE:**

**Pasos:**
1. Comunidad solicita apoyo a la municipalidad
2. Oficina de Organización Comunitaria socializa el proceso
3. Se realiza asamblea comunitaria de elección
4. Se presenta acta de asamblea y listado de integrantes
5. Municipalidad verifica y registra
6. Se emiten credenciales a representantes

**Documentos necesarios:**
• Acta de asamblea de elección
• Listado de integrantes con DPI
• Croquis de la comunidad

**Normativa:** Ley de Consejos de Desarrollo (Dto. 11-2002)

📖 [Ver procedimiento completo](/biblioteca/dependencia/organizacion-comunitaria)'''
        },
        {
            'pregunta': '¿Qué es un COCODE?',
            'keywords': 'cocode,consejo,comunitario,desarrollo,qué es',
            'respuesta': '''**COCODE** = Consejo Comunitario de Desarrollo

Es la organización comunitaria de base que:
• Representa a la comunidad ante la municipalidad
• Participa en el COMUDE
• Identifica necesidades y proyectos comunitarios
• Se elige en asamblea comunitaria

**Funciones principales:**
• Formular propuestas de proyectos
• Priorizar necesidades de la comunidad
• Dar seguimiento a proyectos ejecutados
• Ser enlace entre comunidad y gobierno municipal

**Normativa:** Ley de Consejos de Desarrollo (Dto. 11-2002)

📖 [Ver más sobre COCODES](/biblioteca/dependencia/organizacion-comunitaria)'''
        },
        {
            'pregunta': '¿Qué es el COMUDE?',
            'keywords': 'comude,consejo,municipal,desarrollo',
            'respuesta': '''**COMUDE** = Consejo Municipal de Desarrollo

Es el espacio de participación ciudadana donde:
• Se reúnen autoridades y representantes comunitarios
• Se priorizan proyectos del municipio
• Participan: COCODES, organizaciones de mujeres, jóvenes, etc.
• Lo preside el Alcalde/Alcaldesa

**Funciones principales:**
• Promover el desarrollo del municipio
• Priorizar necesidades y proyectos
• Dar seguimiento al PDM-OT
• Proponer asignación de recursos

**Normativa:** Ley de Consejos de Desarrollo (Dto. 11-2002)

📖 [Ver más sobre participación ciudadana](/biblioteca/dependencia/organizacion-comunitaria)'''
        },
        
        # === JUZGADO MUNICIPAL ===
        {
            'pregunta': '¿Cómo presento una denuncia municipal?',
            'keywords': 'denuncia,queja,juzgado,asuntos municipales,jam',
            'respuesta': '''**Para presentar una denuncia en el JAM:**

**Pasos:**
1. Presentar denuncia (escrita o verbal)
2. El Juez verifica si es competencia municipal
3. Si no es competencia: se refiere al MP
4. Se levanta acta y asigna expediente
5. Se notifica a las partes
6. Audiencia de pruebas (5 días hábiles)
7. Resolución del Juez
8. Seguimiento al cumplimiento

**Competencia del JAM:**
Infracciones a ordenanzas y reglamentos municipales.

📖 [Ver procedimiento completo](/biblioteca/dependencia/jam)'''
        },
        
        # === MERCADOS ===
        {
            'pregunta': '¿Cómo funciona la administración de mercados?',
            'keywords': 'mercado,mercados,puestos,arrendamiento,servicios públicos',
            'respuesta': '''**Administración de mercados municipales:**

**Incluye:**
• Planificación anual (inventario, zonificación)
• Adjudicación y contratos de puestos
• Control de ordenamiento por zonas
• Supervisión de higiene y buenas prácticas
• Cobro de tarifas (renta, piso de plaza)
• Gestión de sanciones por incumplimiento

**Normativa:** Código de Salud (Dto. 90-97), Reglamento municipal de mercados.

📖 [Ver procedimiento completo](/biblioteca/dependencia/servicios-publicos)'''
        },
        
        # === CATASTRO / IUSI ===
        {
            'pregunta': '¿Cómo registro un inmueble en catastro?',
            'keywords': 'catastro,iusi,inmueble,registro,inscripción,propiedad',
            'respuesta': '''**Inscripción catastral e ingreso al IUSI:**

**Pasos:**
1. Presentar solicitud con documentación
2. Verificación documental
3. Visita de campo (medición, fotografías)
4. Análisis de gabinete y valoración
5. Informe técnico
6. Revisión legal (si aplica)
7. Resolución
8. Registro en sistema catastral e IUSI

**Documentos necesarios:**
• Formulario de solicitud
• Título de propiedad
• DPI del propietario

**Normativa:** Ley de Catastro (Dto. 41-2005), Ley IUSI (Dto. 15-98)

📖 [Ver procedimiento completo](/biblioteca/dependencia/catastro)'''
        },
        {
            'pregunta': '¿Qué es el IUSI?',
            'keywords': 'iusi,impuesto,inmuebles,único,propiedad',
            'respuesta': '''**IUSI** = Impuesto Único Sobre Inmuebles

Es el impuesto que grava la propiedad de bienes inmuebles.

**Características:**
• Lo administra la municipalidad
• Se paga anualmente
• Base: valor del inmueble en catastro
• Tasas: varían según rango de valor

**Para inscribir o actualizar:** Presentar solicitud en Catastro/Ordenamiento Territorial.

**Normativa:** Ley del IUSI (Dto. 15-98)

📖 [Ver más sobre IUSI](/biblioteca/dependencia/catastro)'''
        },
        
        # === DMM ===
        {
            'pregunta': '¿Qué hace la DMM?',
            'keywords': 'dmm,mujer,municipal,dirección,género',
            'respuesta': '''**DMM** = Dirección Municipal de la Mujer

**Funciones:**
• Promover participación de mujeres en desarrollo municipal
• Coordinar elección de representantes mujeres en COMUDE
• Implementar políticas de equidad de género
• Atender problemáticas específicas de mujeres
• Impulsar el cumplimiento de la PNPDIM

**Normativa:** Código Municipal, Ley de Consejos de Desarrollo, PNPDIM.

📖 [Ver procedimientos de DMM](/biblioteca/dependencia/dmm)'''
        },
        
        # === POLICÍA MUNICIPAL ===
        {
            'pregunta': '¿Qué hace la Policía Municipal?',
            'keywords': 'pm,policía,municipal,seguridad,eventos,resguardo',
            'respuesta': '''**PM** = Policía Municipal

**Funciones:**
• Resguardar bienes e instalaciones municipales
• Apoyar en eventos públicos (orden y seguridad)
• Velar por cumplimiento de ordenanzas municipales
• Orientar a ciudadanos sobre normas municipales
• Colaborar con PNC en prevención (sin funciones de investigación)
• NO porta armas de alto calibre

**Procedimiento principal:** Apoyo en Control de Eventos Públicos (8 pasos)

**Normativa:** Código Municipal Art. 79, Reglamento de PM

📖 [Ver procedimientos de PM](/biblioteca/pm-control-eventos-publicos)'''
        },
        {
            'pregunta': '¿Cómo solicito apoyo de la Policía Municipal para un evento?',
            'keywords': 'evento,público,apoyo,pm,policía,seguridad,actividad',
            'respuesta': '''**Para solicitar apoyo de PM en eventos públicos:**

**Pasos:**
1. Presentar solicitud escrita indicando fecha, lugar y tipo de evento
2. Jefe de PM evalúa riesgos y define necesidades
3. Se asigna personal y se coordina con otras dependencias (PMT, Bomberos)
4. Día del evento: despliegue operativo en puntos de control
5. Después: informe de cumplimiento

**Documentos:** Solicitud firmada, croquis del evento

📖 [Ver procedimiento completo](/biblioteca/pm-control-eventos-publicos)'''
        },
        
        # === PMT ===
        {
            'pregunta': '¿Qué hace la PMT?',
            'keywords': 'pmt,tránsito,policía,vial,señalización',
            'respuesta': '''**PMT** = Policía Municipal de Tránsito

**Funciones:**
• Planificar y controlar el tránsito vehicular y peatonal
• Colocar y mantener señales de tránsito y semáforos
• Aplicar sanciones por infracciones de tránsito
• Educación y seguridad vial
• Administrar terminales de transporte
• Realizar estudios de mejoras viales
• Coordinar con JAM para multas

**Procedimiento principal:** Regulación del Tránsito en Eventos Especiales (6 pasos)

**Normativa:** Ley de Tránsito (Dto. 132-96), Reglamento (AG 273-98)

📖 [Ver procedimientos de PMT](/biblioteca/pmt-regulacion-transito-eventos)'''
        },
        {
            'pregunta': '¿Cómo solicito apoyo de tránsito para un evento?',
            'keywords': 'tránsito,evento,apoyo,pmt,desvío,vial',
            'respuesta': '''**Para solicitar apoyo de PMT en eventos:**

**Pasos:**
1. Presentar solicitud indicando fecha, horario y rutas afectadas
2. Jefe de PMT evalúa impacto vial y define puntos de control
3. Se asignan agentes y horarios de cobertura
4. Día del evento: regulación en campo (desvíos, señalización)
5. Después: informe de cumplimiento

**Documentos:** Solicitud firmada, croquis de intervención aprobado

📖 [Ver procedimiento completo](/biblioteca/pmt-regulacion-transito-eventos)'''
        },
        
        # === SECRETARÍA ===
        {
            'pregunta': '¿Cómo obtengo una certificación de acta?',
            'keywords': 'certificación,acta,concejo,secretaría,acuerdo',
            'respuesta': '''**Para obtener certificación de actas del Concejo:**

**Pasos:**
1. Presentar solicitud (interna o externa)
2. Secretaría revisa el acta en archivo
3. Transcripción literal del acuerdo solicitado
4. Firma del Secretario Municipal
5. Entrega al solicitante

**Control:** Registro de certificaciones emitidas, nota de entrega firmada.

📖 [Ver procedimiento completo](/biblioteca/dependencia/secretaria)'''
        },
        
        # === PRESUPUESTO ===
        {
            'pregunta': '¿Cómo funciona el presupuesto municipal?',
            'keywords': 'presupuesto,municipal,ciclo,etapas,formulación',
            'respuesta': '''**Ciclo del presupuesto municipal:**

| Etapa | Período | Responsable |
|-------|---------|-------------|
| Planificación | Mar-Jul | DMP |
| Formulación | Ago-Sep | DAFIM |
| Presentación | 1ra sem Oct | DAFIM |
| Aprobación | Antes 15 Dic | Concejo |
| Ejecución | Año fiscal | DAFIM |
| Evaluación | Cada 4 meses | DAFIM |
| Liquidación | Ene-Feb siguiente | DAFIM |

**Participación ciudadana:** El COMUDE prioriza proyectos antes de la formulación.

📖 [Ver más sobre presupuesto](/biblioteca/seccion/recursos)'''
        },
        
        # === SISTEMAS ===
        {
            'pregunta': '¿Qué es SICOIN-GL?',
            'keywords': 'sicoin,gl,sistema,contabilidad,financiero',
            'respuesta': '''**SICOIN-GL** = Sistema de Contabilidad Integrada para Gobiernos Locales

Es el sistema informático donde las municipalidades:
• Registran operaciones contables
• Gestionan el presupuesto
• Controlan el fondo rotativo
• Reportan información financiera
• Generan estados financieros

Lo administra la DAFIM de cada municipalidad.

**Otros sistemas relacionados:**
• **Servicios GL:** Recaudación y contribuyentes
• **Portal GL:** Consulta pública de información'''
        },
        
        # === PLANIFICACIÓN ===
        {
            'pregunta': '¿Qué es el PDM-OT?',
            'keywords': 'pdm,ot,plan,desarrollo,ordenamiento,territorial',
            'respuesta': '''**PDM-OT** = Plan de Desarrollo Municipal y Ordenamiento Territorial

Es el instrumento de planificación a largo plazo (20 años) que:
• Define la visión de desarrollo del municipio
• Establece el ordenamiento del territorio
• Guía las inversiones y proyectos
• Se elabora con participación del COMUDE

**Otros instrumentos de planificación:**
• **PEI:** Plan Estratégico Institucional (5 años)
• **POM:** Plan Operativo Multianual (5 años)
• **POA:** Plan Operativo Anual (1 año)

📖 [Ver más sobre planificación](/biblioteca/seccion/recursos)'''
        },
        
        # === SIGLAS COMUNES ===
        {
            'pregunta': '¿Qué significa CGC?',
            'keywords': 'cgc,contraloría,cuentas',
            'respuesta': '''**CGC** = Contraloría General de Cuentas

Es el órgano rector del control gubernamental en Guatemala que:
• Fiscaliza ingresos, egresos y bienes del Estado
• Emite normas de auditoría gubernamental
• Realiza auditorías a municipalidades
• Emite recomendaciones de obligatorio cumplimiento

La UDAI municipal da seguimiento a las recomendaciones de CGC.'''
        },
        {
            'pregunta': '¿Qué significa INFOM?',
            'keywords': 'infom,instituto,fomento,municipal',
            'respuesta': '''**INFOM** = Instituto de Fomento Municipal

Es la institución autónoma que apoya el fortalecimiento de los gobiernos municipales de Guatemala.

**Áreas de trabajo:**
• Fortalecimiento de capacidades institucionales
• Mejora de calidad de servicios públicos
• Herramientas de financiación municipal
• Asistencia técnica y capacitación

SISFOM es un sistema desarrollado con apoyo del INFOM.'''
        },
        
        # === AYUDA GENERAL ===
        {
            'pregunta': '¿Qué puedo preguntarte?',
            'keywords': 'ayuda,help,qué puedes,cómo funciona,inicio',
            'respuesta': '''¡Hola! Soy **SISFOM Assistant** 🤖

Puedo ayudarte con:

**📋 Procedimientos administrativos:**
• Pasos y requisitos para trámites municipales
• Qué dependencia es responsable de cada proceso
• Controles internos y documentos necesarios

**📖 Conceptos y normativa:**
• Significado de siglas (DAFIM, DMP, IUSI, etc.)
• Leyes y reglamentos aplicables
• Las 3 reglas técnicas fundamentales

**🏛️ Organización municipal:**
• Funciones de cada dependencia
• Estructura organizativa
• Ciclo presupuestario y planificación

**Ejemplos de preguntas:**
- ¿Cómo obtengo una licencia de construcción?
- ¿Qué es el fondo rotativo?
- ¿Cómo se registra un COCODE?
- ¿Qué hace la UAIP?

¿En qué puedo ayudarte hoy?'''
        },
        {
            'pregunta': 'Hola',
            'keywords': 'hola,buenos días,buenas tardes,buenas noches,saludos',
            'respuesta': '''¡Hola! 👋 Soy **SISFOM Assistant**, tu asistente para procedimientos administrativos municipales.

¿En qué puedo ayudarte hoy?

Puedes preguntarme sobre:
• Procedimientos de las 13 dependencias municipales
• Requisitos para trámites específicos
• Significado de siglas (DAFIM, DMP, COMUDE, etc.)
• Normativa aplicable

O escribe **"ayuda"** para ver más opciones.'''
        },
    ]
    
    for r in respuestas:
        RespuestaFrecuente.objects.get_or_create(
            pregunta=r['pregunta'],
            defaults={
                'keywords': r['keywords'],
                'respuesta': r['respuesta']
            }
        )