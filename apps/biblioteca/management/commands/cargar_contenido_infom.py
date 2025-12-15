"""
Management command para cargar contenido completo de los manuales INFOM.
Basado en los documentos oficiales de INFOM 2025:
- Guía y Compendio de Procedimientos Administrativos
- Manual de Puestos Municipales
- Manual de Organización y Funciones
- Guía PDM-OT
- Guía de Presupuesto Municipal
- Guía de Planificación Municipal
- Guía de Conformación de Instancias
- Manual de Recaudación
"""
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from apps.biblioteca.models import Seccion, Dependencia, Articulo, PasoProcedimiento, TerminoGlosario


class Command(BaseCommand):
    help = 'Carga contenido completo de los manuales INFOM a la biblioteca'

    def handle(self, *args, **options):
        self.stdout.write('=' * 60)
        self.stdout.write('CARGANDO CONTENIDO COMPLETO DE MANUALES INFOM')
        self.stdout.write('=' * 60)
        
        self.cargar_glosario_completo()
        self.cargar_procedimientos_secretaria()
        self.cargar_procedimientos_auditoria()
        self.cargar_procedimientos_dafim()
        self.cargar_procedimientos_dmp()
        self.cargar_procedimientos_dmm()
        self.cargar_procedimientos_uaip()
        self.cargar_procedimientos_servicios()
        self.cargar_procedimientos_jam()
        self.cargar_procedimientos_rrhh()
        self.cargar_procedimientos_organizacion_comunitaria()
        self.cargar_procedimientos_policia_municipal()
        self.cargar_procedimientos_pmt()
        self.cargar_procedimientos_catastro()
        self.cargar_articulos_presupuesto()
        self.cargar_articulos_planificacion()
        self.cargar_articulos_consejos_desarrollo()
        self.cargar_puestos_municipales()
        self.cargar_articulos_adicionales()
        self.cargar_guias_como_elaborar()
        
        self.stdout.write('=' * 60)
        self.stdout.write(self.style.SUCCESS('✅ CONTENIDO INFOM CARGADO EXITOSAMENTE'))
        self.stdout.write(f'  📚 Glosario: {TerminoGlosario.objects.count()} términos')
        self.stdout.write(f'  📋 Artículos: {Articulo.objects.count()} documentos')
        self.stdout.write(f'  📝 Pasos: {PasoProcedimiento.objects.count()} pasos')
        self.stdout.write('=' * 60)

    # =========================================================================
    # GLOSARIO COMPLETO
    # =========================================================================
    def cargar_glosario_completo(self):
        """Cargar glosario completo con 80+ términos de los manuales."""
        terminos = [
            # --- Instituciones y Órganos ---
            {'termino': 'Contraloría General de Cuentas', 'siglas': 'CGC', 
             'definicion': 'Órgano rector del control gubernamental en Guatemala. Fiscaliza los ingresos, egresos y en general todo interés hacendario de los organismos del Estado, municipalidades y entidades descentralizadas. Emite normas de auditoría gubernamental de cumplimiento obligatorio.'},
            
            {'termino': 'Consejo Nacional de Desarrollo Urbano y Rural', 'siglas': 'CONADUR', 
             'definicion': 'Nivel superior del Sistema de Consejos de Desarrollo Urbano y Rural. Coordina las políticas de desarrollo a nivel nacional.'},
            
            {'termino': 'Consejo Departamental de Desarrollo', 'siglas': 'CODEDE', 
             'definicion': 'Instancia del Sistema de Consejos a nivel departamental. Integrado por representantes de COMUDES del departamento. Coordina la planificación departamental.'},
            
            {'termino': 'Consejo Municipal de Desarrollo', 'siglas': 'COMUDE', 
             'definicion': 'Espacio de participación ciudadana a nivel municipal. Integrado por el Alcalde (quien lo preside), Síndicos, Concejales, representantes de COCODES y sectores organizados. Prioriza proyectos y da seguimiento al desarrollo municipal.'},
            
            {'termino': 'Consejo Comunitario de Desarrollo', 'siglas': 'COCODE', 
             'definicion': 'Organización comunitaria de base del Sistema de Consejos de Desarrollo. Representa a la comunidad ante las autoridades municipales. Se elige en asamblea comunitaria por período de 2 años renovables.'},
            
            {'termino': 'Coordinadora Nacional para la Reducción de Desastres', 'siglas': 'CONRED', 
             'definicion': 'Entidad responsable de coordinar acciones para la reducción de riesgo y atención de desastres en Guatemala. Emite las Normas de Reducción de Desastres (NRD).'},
            
            {'termino': 'Coordinadora Local para la Reducción de Desastres', 'siglas': 'COLRED', 
             'definicion': 'Estructura de respuesta a emergencias a nivel comunitario, coordinada por la municipalidad y CONRED.'},
            
            {'termino': 'Coordinadora Municipal para la Reducción de Desastres', 'siglas': 'COMRED', 
             'definicion': 'Estructura de respuesta a emergencias a nivel municipal, presidida por el Alcalde.'},
            
            {'termino': 'Instituto de Fomento Municipal', 'siglas': 'INFOM', 
             'definicion': 'Institución autónoma que apoya el fortalecimiento de los gobiernos municipales de Guatemala. Brinda asistencia técnica, capacitación y financiamiento a municipalidades.'},
            
            {'termino': 'Instituto Nacional de Administración Pública', 'siglas': 'INAP', 
             'definicion': 'Institución rectora de la formación y capacitación del recurso humano del sector público guatemalteco.'},
            
            {'termino': 'Secretaría de Planificación y Programación de la Presidencia', 'siglas': 'SEGEPLAN', 
             'definicion': 'Órgano rector de planificación del Estado. Define metodologías para PDM-OT, evalúa inversión pública y coordina el Sistema Nacional de Planificación.'},
            
            {'termino': 'Registro de Información Catastral', 'siglas': 'RIC', 
             'definicion': 'Institución pública encargada del establecimiento, mantenimiento y actualización del catastro nacional. Coordina con municipalidades la información predial.'},
            
            {'termino': 'Ministerio de Ambiente y Recursos Naturales', 'siglas': 'MARN', 
             'definicion': 'Ente rector de la gestión ambiental en Guatemala. Emite licencias y dictámenes ambientales.'},
            
            {'termino': 'Ministerio de Salud Pública y Asistencia Social', 'siglas': 'MSPAS', 
             'definicion': 'Rector de la salud pública. Coordina con municipalidades en saneamiento y agua potable.'},
            
            {'termino': 'Instituto Guatemalteco de Seguridad Social', 'siglas': 'IGSS', 
             'definicion': 'Institución que administra el régimen de seguridad social de los trabajadores. Las municipalidades deben afiliar a su personal.'},
            
            {'termino': 'Oficina Nacional de Servicio Civil', 'siglas': 'ONSEC', 
             'definicion': 'Entidad rectora del servicio civil en Guatemala. Administra la clasificación de puestos del sector público.'},
            
            # --- Dependencias Municipales ---
            {'termino': 'Dirección de Administración Financiera Integrada Municipal', 'siglas': 'DAFIM', 
             'definicion': 'Dependencia responsable de la gestión financiera municipal. Comprende las áreas de presupuesto, contabilidad y tesorería. Opera el SICOIN-GL y vela por la correcta ejecución presupuestaria.'},
            
            {'termino': 'Dirección Municipal de Planificación', 'siglas': 'DMP', 
             'definicion': 'Dependencia técnica responsable de la planificación territorial, perfiles de proyectos, licencias de construcción y coordinación con SEGEPLAN. Administra el banco de proyectos municipal.'},
            
            {'termino': 'Dirección Municipal de la Mujer', 'siglas': 'DMM', 
             'definicion': 'Dependencia que promueve la equidad de género, desarrollo integral de las mujeres, participación ciudadana de mujeres y coordinación de políticas de género a nivel municipal.'},
            
            {'termino': 'Unidad de Acceso a la Información Pública', 'siglas': 'UAIP', 
             'definicion': 'Unidad responsable de recibir, tramitar y resolver las solicitudes de información pública según la LAIP (Dto. 57-2008). Tiene plazo de 10 días hábiles para responder.'},
            
            {'termino': 'Unidad de Auditoría Interna', 'siglas': 'UDAI', 
             'definicion': 'Dependencia responsable del control interno municipal. Evalúa procesos, verifica cumplimiento normativo, da seguimiento a hallazgos de CGC y realiza auditorías internas.'},
            
            {'termino': 'Juzgado de Asuntos Municipales', 'siglas': 'JAM', 
             'definicion': 'Dependencia que conoce y resuelve faltas a ordenanzas y reglamentos municipales. Impone sanciones administrativas por infracciones municipales.'},
            
            {'termino': 'Policía Municipal', 'siglas': 'PM', 
             'definicion': 'Cuerpo de seguridad municipal. Vela por el cumplimiento de ordenanzas, protección de bienes municipales y apoyo en eventos públicos.'},
            
            {'termino': 'Policía Municipal de Tránsito', 'siglas': 'PMT', 
             'definicion': 'Dependencia responsable del ordenamiento del tránsito vehicular y peatonal. Aplica reglamentos de tránsito municipal y señaliza vías.'},
            
            {'termino': 'Oficina Municipal de Agua y Saneamiento', 'siglas': 'OMAS', 
             'definicion': 'Unidad que administra los servicios de agua potable y saneamiento municipal. Puede existir como dirección o unidad según el municipio.'},
            
            {'termino': 'Dirección Municipal de Gestión Integral de Riesgo y Desastres', 'siglas': 'DMGIRD', 
             'definicion': 'Dependencia encargada de la reducción de riesgos y atención de emergencias a nivel municipal. Coordina con COMRED y CONRED.'},
            
            # --- Instrumentos de Planificación ---
            {'termino': 'Plan de Desarrollo Municipal y Ordenamiento Territorial', 'siglas': 'PDM-OT', 
             'definicion': 'Instrumento principal de planificación municipal de largo plazo (20 años). Integra la visión de desarrollo con el ordenamiento del territorio. Se elabora con metodología SEGEPLAN y participación del COMUDE.'},
            
            {'termino': 'Plan Estratégico Institucional', 'siglas': 'PEI', 
             'definicion': 'Instrumento de planificación institucional de mediano plazo (5 años). Define misión, visión, objetivos estratégicos y ejes de trabajo de la municipalidad.'},
            
            {'termino': 'Plan Operativo Multianual', 'siglas': 'POM', 
             'definicion': 'Instrumento de planificación de mediano plazo (5 años) que operativiza el PEI. Vincula la planificación con el presupuesto plurianual.'},
            
            {'termino': 'Plan Operativo Anual', 'siglas': 'POA', 
             'definicion': 'Instrumento de planificación de corto plazo (1 año). Define metas, actividades, responsables, cronograma y presupuesto para el ejercicio fiscal.'},
            
            {'termino': 'Plan de Ordenamiento Territorial', 'siglas': 'POT', 
             'definicion': 'Reglamento que norma el uso del suelo en el municipio. Define zonas de uso residencial, comercial, industrial, áreas protegidas, etc.'},
            
            {'termino': 'Política Nacional de Promoción y Desarrollo Integral de las Mujeres', 'siglas': 'PNPDIM', 
             'definicion': 'Política pública nacional para promover el desarrollo integral de las mujeres. La DMM coordina su implementación a nivel municipal.'},
            
            {'termino': 'Plan de Equidad de Oportunidades', 'siglas': 'PEO', 
             'definicion': 'Instrumento operativo de la PNPDIM. Define acciones específicas para promover la equidad de género en el municipio.'},
            
            # --- Sistemas Informáticos ---
            {'termino': 'Sistema de Contabilidad Integrada para Gobiernos Locales', 'siglas': 'SICOIN-GL', 
             'definicion': 'Sistema informático oficial para la gestión financiera y contable de municipalidades. Registra operaciones presupuestarias, contables y de tesorería. Es de uso obligatorio.'},
            
            {'termino': 'Sistema de Gestión de Gobiernos Locales', 'siglas': 'Servicios GL', 
             'definicion': 'Sistema informático para la gestión de recaudación, contribuyentes, IUSI y servicios municipales. Complementa a SICOIN-GL.'},
            
            {'termino': 'Portal de Gobiernos Locales', 'siglas': 'Portal GL', 
             'definicion': 'Portal web para consulta pública de información presupuestaria y financiera de municipalidades. Cumple con transparencia fiscal.'},
            
            {'termino': 'Sistema de Proyectos de Consejos de Desarrollo', 'siglas': 'SIPROCODE', 
             'definicion': 'Sistema para registro y seguimiento de proyectos priorizados por el Sistema de Consejos de Desarrollo.'},
            
            {'termino': 'Sistema Nacional de Inversión Pública', 'siglas': 'SNIP', 
             'definicion': 'Sistema que registra y da seguimiento a proyectos de inversión pública. Los proyectos municipales deben registrarse aquí.'},
            
            # --- Presupuesto y Finanzas ---
            {'termino': 'Impuesto Único Sobre Inmuebles', 'siglas': 'IUSI', 
             'definicion': 'Impuesto que grava la propiedad de bienes inmuebles. Administrado por las municipalidades. Base: valor del inmueble según catastro. Tasas: 2, 6 o 9 por millar según valor.'},
            
            {'termino': 'Manual de Administración Financiera Integrada Municipal', 'siglas': 'MAFIM', 
             'definicion': 'Manual técnico que norma los procedimientos financieros municipales. Incluye: presupuesto, contabilidad, tesorería, fondo rotativo, caja chica.'},
            
            {'termino': 'Fondo Rotativo', 'siglas': 'FR', 
             'definicion': 'Mecanismo financiero para cubrir gastos menores de funcionamiento con liquidez inmediata. Se constituye por acuerdo de Concejo y se repone periódicamente con comprobantes.'},
            
            {'termino': 'Cuenta Única del Tesoro', 'siglas': 'CUT', 
             'definicion': 'Sistema de manejo centralizado de fondos públicos. Las municipalidades manejan sus recursos a través de cuentas en el sistema bancario.'},
            
            {'termino': 'Situado Constitucional', 'siglas': 'SC', 
             'definicion': 'Transferencia del 10% de los ingresos ordinarios del Estado a las municipalidades según el artículo 257 de la Constitución. Se distribuye según población, partes iguales, ingreso per cápita e inverso del ingreso.'},
            
            {'termino': 'Impuesto al Valor Agregado para la Paz', 'siglas': 'IVA-PAZ', 
             'definicion': 'Transferencia del 1.5% del IVA a municipalidades para programas de educación, salud, infraestructura y paz.'},
            
            # --- Tipos de Contratación ---
            {'termino': 'Renglón Presupuestario 011', 'siglas': 'Renglón 011', 
             'definicion': 'Personal permanente de la municipalidad. Tienen estabilidad laboral según Ley de Servicio Municipal. Incluye prestaciones completas.'},
            
            {'termino': 'Renglón Presupuestario 022', 'siglas': 'Renglón 022', 
             'definicion': 'Personal por contrato temporal. Contrato por plazo determinado. Incluye prestaciones laborales.'},
            
            {'termino': 'Renglón Presupuestario 029', 'siglas': 'Renglón 029', 
             'definicion': 'Servicios técnicos y profesionales. Sin relación laboral. Se paga por producto o servicio mediante factura. No incluye prestaciones.'},
            
            {'termino': 'Plan de Prestaciones del Empleado Municipal', 'siglas': 'PPEM', 
             'definicion': 'Régimen de prestaciones para empleados municipales administrado por el INFOM. Incluye pensiones, indemnizaciones y otros beneficios.'},
            
            # --- Normativa Principal ---
            {'termino': 'Ley de Acceso a la Información Pública', 'siglas': 'LAIP', 
             'definicion': 'Decreto 57-2008 que garantiza el derecho de toda persona a conocer información pública. Establece plazos, procedimientos, información de oficio y régimen de excepciones.'},
            
            {'termino': 'Código Municipal', 'siglas': 'CM', 
             'definicion': 'Decreto 12-2002 que regula la organización y funcionamiento de los municipios. Define competencias, estructura organizativa, participación ciudadana y descentralización.'},
            
            {'termino': 'Ley de Consejos de Desarrollo Urbano y Rural', 'siglas': 'LCUD', 
             'definicion': 'Decreto 11-2002 que crea y regula el Sistema de Consejos de Desarrollo. Define funciones de COCODE, COMUDE, CODEDE y CONADUR.'},
            
            {'termino': 'Ley General de Descentralización', 'siglas': 'LGD', 
             'definicion': 'Decreto 14-2002 que regula el traslado de competencias del Organismo Ejecutivo a las municipalidades.'},
            
            {'termino': 'Ley de Contrataciones del Estado', 'siglas': 'LCE', 
             'definicion': 'Decreto 57-92 que norma las compras y contrataciones del sector público. Establece modalidades: compra directa, cotización, licitación.'},
            
            {'termino': 'Ley de Servicio Municipal', 'siglas': 'LSM', 
             'definicion': 'Decreto 1-87 que regula las relaciones laborales del personal municipal. Establece derechos, obligaciones, régimen disciplinario y carrera administrativa.'},
            
            {'termino': 'Ley del Impuesto Único Sobre Inmuebles', 'siglas': 'LIUSI', 
             'definicion': 'Decreto 15-98 que regula el IUSI. Define base imponible, tasas, exenciones, administración y cobro por municipalidades.'},
            
            {'termino': 'Ley del Registro de Información Catastral', 'siglas': 'LRIC', 
             'definicion': 'Decreto 41-2005 que crea el RIC y establece el proceso catastral nacional. Define coordinación con municipalidades.'},
            
            {'termino': 'Ley Orgánica del Presupuesto', 'siglas': 'LOP', 
             'definicion': 'Decreto 101-97 que norma el sistema presupuestario del sector público. Establece principios, etapas del ciclo presupuestario y controles.'},
            
            {'termino': 'Normas de Reducción de Desastres', 'siglas': 'NRD', 
             'definicion': 'Conjunto de normas emitidas por CONRED para la reducción de riesgos en construcciones. NRD-1: Marco general. NRD-2: Edificaciones públicas. NRD-3: Especificaciones técnicas.'},
            
            # --- Otros términos importantes ---
            {'termino': 'Acuerdo Municipal', 'siglas': 'AM', 
             'definicion': 'Resolución formal del Concejo Municipal. Tiene carácter vinculante. Se certifica por Secretaría y se registra en el libro de actas.'},
            
            {'termino': 'Dictamen Técnico', 'siglas': 'DT', 
             'definicion': 'Opinión técnica fundamentada emitida por una dependencia sobre un asunto de su competencia. Ejemplo: dictamen de DMP sobre licencia de construcción.'},
            
            {'termino': 'Expediente Administrativo', 'siglas': 'EA', 
             'definicion': 'Conjunto ordenado de documentos que sustentan un procedimiento administrativo. Debe estar foliado y con trazabilidad completa.'},
            
            {'termino': 'Control Interno', 'siglas': 'CI', 
             'definicion': 'Sistema de verificaciones y controles que aseguran el cumplimiento de normas, protección de recursos y eficiencia operativa. Evaluado por UDAI.'},
            
            {'termino': 'Segregación de Funciones', 'siglas': 'SF', 
             'definicion': 'Principio de control interno que separa responsabilidades críticas entre diferentes personas. Quien solicita no autoriza, quien autoriza no paga, quien paga no registra.'},
            
            {'termino': 'Trazabilidad', 'siglas': 'TZ', 
             'definicion': 'Capacidad de seguir el historial de un proceso o documento. Requiere numeración correlativa, fechas, firmas y archivo ordenado.'},
            
            {'termino': 'Información de Oficio', 'siglas': 'IO', 
             'definicion': 'Información que las entidades públicas deben publicar proactivamente según LAIP artículo 10. Incluye: presupuesto, contrataciones, directorio, misión, etc.'},
            
            {'termino': 'Información Confidencial', 'siglas': 'IC', 
             'definicion': 'Información en poder del Estado que tiene restricción de acceso por ley. Incluye: datos personales, secreto bancario, profesional, etc.'},
            
            {'termino': 'Información Reservada', 'siglas': 'IR', 
             'definicion': 'Información clasificada temporalmente por razones de seguridad nacional, orden público o relaciones internacionales. Máximo 7 años renovables.'},
            
            # --- Términos adicionales de los manuales ---
            {'termino': 'Cuentadante', 'siglas': 'CTD', 
             'definicion': 'Funcionario responsable del manejo de fondos públicos que debe rendir cuentas a la CGC. Incluye: Director DAFIM, Tesorero, responsables de fondos rotativos.'},
            
            {'termino': 'Metas Estratégicas de Desarrollo', 'siglas': 'MED', 
             'definicion': 'Resultados de desarrollo priorizados en el Plan Nacional K\'atun 2032. Los PDM-OT deben contribuir al logro de las MED.'},
            
            {'termino': 'Objetivos de Desarrollo Sostenible', 'siglas': 'ODS', 
             'definicion': 'Agenda 2030 de ONU con 17 objetivos globales. Guatemala los adoptó y los planes municipales deben alinearse.'},
            
            {'termino': 'Resultados Estratégicos de País', 'siglas': 'REP', 
             'definicion': 'Indicadores de alto nivel que miden el avance del país hacia las metas de desarrollo. Definidos por SEGEPLAN.'},
            
            {'termino': 'Política General de Gobierno', 'siglas': 'PGG', 
             'definicion': 'Documento que define las prioridades del gobierno para su período de 4 años. Los planes municipales deben considerarla.'},
            
            {'termino': 'Comprobante Único de Registro', 'siglas': 'CUR', 
             'definicion': 'Documento que registra operaciones presupuestarias y contables en SICOIN-GL. Tipos: compromiso, devengado, pagado.'},
            
            {'termino': 'Cuenta Única del Tesoro Municipal', 'siglas': 'CUTM', 
             'definicion': 'Sistema de manejo centralizado de fondos municipales. Todas las operaciones se canalizan por una cuenta central.'},
            
            {'termino': 'Ordenanza Municipal', 'siglas': 'OM', 
             'definicion': 'Norma de carácter general emitida por el Concejo Municipal. Tiene fuerza de ley en el ámbito territorial del municipio.'},
            
            {'termino': 'Reglamento Municipal', 'siglas': 'RM', 
             'definicion': 'Norma que desarrolla y operativiza una ordenanza o ley. Emitido por el Concejo Municipal o Alcaldía según delegación.'},
            
            {'termino': 'Auditoría Social', 'siglas': 'AS', 
             'definicion': 'Derecho ciudadano de fiscalizar la gestión pública. Puede ejercerse individual o colectivamente para verificar cumplimiento de compromisos.'},
            
            {'termino': 'Cabildo Abierto', 'siglas': 'CAB', 
             'definicion': 'Sesión pública del Concejo Municipal donde los vecinos pueden participar, opinar y hacer propuestas sobre temas de interés.'},
            
            {'termino': 'Consulta a Vecinos', 'siglas': 'CV', 
             'definicion': 'Mecanismo de participación donde se consulta a la población sobre decisiones importantes del municipio.'},
            
            {'termino': 'Secretaría Presidencial de la Mujer', 'siglas': 'SEPREM', 
             'definicion': 'Entidad asesora y coordinadora de políticas públicas para promover el desarrollo integral de las mujeres guatemaltecas.'},
            
            {'termino': 'Tribunal Supremo Electoral', 'siglas': 'TSE', 
             'definicion': 'Máxima autoridad en materia electoral. Convoca elecciones municipales y acredita a autoridades electas.'},
            
            {'termino': 'Ministerio de Finanzas Públicas', 'siglas': 'MINFIN', 
             'definicion': 'Ministerio rector de las finanzas públicas. Administra SICOIN-GL, Servicios GL, Portal GL y transfiere recursos a municipalidades.'},
            
            {'termino': 'Oficina Municipal de Juventud', 'siglas': 'OMJ', 
             'definicion': 'Dependencia que promueve el desarrollo integral de la juventud. Coordina programas de empleo, recreación y prevención.'},
            
            {'termino': 'Oficina Municipal del Adulto Mayor', 'siglas': 'OMAM', 
             'definicion': 'Dependencia que atiende necesidades de la población de tercera edad. Programas de salud, recreación y apoyo social.'},
            
            {'termino': 'Oficina Municipal de Personas con Discapacidad', 'siglas': 'OMPD', 
             'definicion': 'Dependencia que promueve la inclusión de personas con discapacidad. Vela por accesibilidad en espacios públicos.'},
            
            {'termino': 'Oficina Municipal de Niñez y Adolescencia', 'siglas': 'OMPNA', 
             'definicion': 'Dependencia que vela por los derechos de niñez y adolescencia. Coordina con PGN, MP y juzgados de familia.'},
            
            {'termino': 'Sistema de Información de Contrataciones del Estado', 'siglas': 'GUATECOMPRAS', 
             'definicion': 'Portal electrónico para publicación de procesos de compra y contratación del Estado. Obligatorio para municipalidades.'},
            
            {'termino': 'Sistema de Gestión', 'siglas': 'SIGES', 
             'definicion': 'Sistema para gestión de recursos humanos del sector público. Algunas municipalidades lo utilizan para control de nóminas.'},
            
            {'termino': 'Normas de Auditoría Interna Gubernamental', 'siglas': 'NAIGUB', 
             'definicion': 'Normas emitidas por CGC que regulan la función de auditoría interna en entidades públicas municipales.'},
            
            {'termino': 'Manual de Administración Financiera Integrada Municipal', 'siglas': 'MAFIM', 
             'definicion': 'Manual técnico del MINFIN que norma los procedimientos financieros municipales: presupuesto, contabilidad, tesorería.'},
            
            {'termino': 'Caja Chica', 'siglas': 'CACH', 
             'definicion': 'Fondo para gastos menores urgentes. Monto menor al fondo rotativo. Se repone semanalmente con documentos de respaldo.'},
            
            {'termino': 'Aporte IVA-PAZ', 'siglas': 'IVA-PAZ', 
             'definicion': 'Transferencia del 1.5% del IVA a municipalidades para programas de educación, salud, infraestructura y Acuerdos de Paz.'},
            
            {'termino': 'Aporte Circulación de Vehículos', 'siglas': 'IACV', 
             'definicion': 'Transferencia a municipalidades del impuesto de circulación de vehículos. Según matrícula de vehículos del municipio.'},
            
            {'termino': 'Aporte Petróleo', 'siglas': 'APET', 
             'definicion': 'Transferencia a municipalidades del impuesto a la distribución de petróleo. Para mantenimiento y mejoramiento de vías.'},
            
            {'termino': 'Renglón Presupuestario 031', 'siglas': 'Renglón 031', 
             'definicion': 'Jornales. Para trabajadores de obras y servicios que se pagan por día trabajado.'},
            
            {'termino': 'Renglón Presupuestario 182', 'siglas': 'Renglón 182', 
             'definicion': 'Becas de estudio. Para otorgar becas a empleados o ciudadanos del municipio.'},
            
            {'termino': 'Modelo de Desarrollo Territorial Actual', 'siglas': 'MDTA', 
             'definicion': 'Representación gráfica de la situación actual del territorio. Incluye: uso del suelo, infraestructura, amenazas. Insumo para PDM-OT.'},
            
            {'termino': 'Modelo de Desarrollo Territorial Futuro', 'siglas': 'MDTF', 
             'definicion': 'Representación del territorio deseado a 20 años. Define organización espacial futura, usos propuestos y áreas de protección.'},
            
            {'termino': 'Código de Salud', 'siglas': 'CS', 
             'definicion': 'Decreto 90-97 que regula la salud pública. Norma requisitos sanitarios para mercados, rastros, alimentos y establecimientos.'},
            
            {'termino': 'Constitución Política de la República', 'siglas': 'CPRG', 
             'definicion': 'Ley suprema de Guatemala. Art. 253-262 establecen régimen municipal: autonomía, competencias, finanzas.'},
            
            {'termino': 'Plan Nacional de Desarrollo K\'atun 2032', 'siglas': 'K\'atun', 
             'definicion': 'Plan de desarrollo de largo plazo de Guatemala (2012-2032). 5 ejes: Guatemala urbana y rural, Bienestar, Riqueza, Recursos naturales, Estado garante.'},
            
            {'termino': 'Mesa Técnica PDM-OT', 'siglas': 'MT-PDM', 
             'definicion': 'Equipo técnico conformado para liderar y coordinar el proceso de formulación del PDM-OT. Integra DMP, DMM, instituciones y sociedad civil.'},
        ]
        
        creados = 0
        for t in terminos:
            obj, created = TerminoGlosario.objects.get_or_create(
                siglas=t['siglas'], 
                defaults={'termino': t['termino'], 'definicion': t['definicion']}
            )
            if created:
                creados += 1
        
        self.stdout.write(f'  ✓ Glosario: {creados} términos nuevos agregados (total: {TerminoGlosario.objects.count()})')

    # =========================================================================
    # PROCEDIMIENTOS POR DEPENDENCIA
    # =========================================================================
    
    def get_or_create_articulo(self, data, pasos=None):
        """Helper para crear artículo con pasos."""
        art, created = Articulo.objects.get_or_create(
            slug=data['slug'],
            defaults=data
        )
        
        if created and pasos:
            for p in pasos:
                PasoProcedimiento.objects.create(articulo=art, **p)
        
        return art, created

    def cargar_procedimientos_secretaria(self):
        """Procedimientos de Secretaría Municipal."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='Secretaría')
        
        # 1. Certificación de actas
        self.get_or_create_articulo({
            'titulo': 'Certificación de Actas y Acuerdos del Concejo',
            'slug': 'certificacion-actas-concejo',
            'codigo': 'SEC-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para emitir certificaciones de puntos de acta y acuerdos del Concejo Municipal a solicitud de interesados internos o externos.',
            'objetivo': 'Establecer los pasos para la emisión de certificaciones de actas del Concejo Municipal con trazabilidad y control.',
            'alcance': 'Aplica a Secretaría Municipal. Beneficiarios: dependencias internas y ciudadanos.',
            'normativa': '• Código Municipal Art. 84\n• Reglamento Interno del Concejo',
            'documentos_adjuntos': '• Solicitud de certificación\n• Libro de actas\n• Registro de certificaciones emitidas\n• Nota de entrega',
            'tiempo_lectura': 5,
        }, pasos=[
            {'numero': 1, 'responsable': 'Solicitante', 'actividad': 'Presenta solicitud escrita indicando el punto de acta o acuerdo requerido, fecha aproximada y justificación.', 'control_interno': 'Solicitud con sello de recibido'},
            {'numero': 2, 'responsable': 'Secretaría Municipal', 'actividad': 'Recibe solicitud, verifica datos y registra en libro de control de solicitudes.', 'control_interno': 'Registro correlativo de solicitudes'},
            {'numero': 3, 'responsable': 'Secretaría Municipal', 'actividad': 'Localiza el acta correspondiente en archivo. Verifica existencia del punto o acuerdo solicitado.', 'control_interno': 'Acta localizada, verificación documental'},
            {'numero': 4, 'responsable': 'Secretaría Municipal', 'actividad': 'Transcribe literalmente el punto de acta o acuerdo solicitado en formato oficial de certificación.', 'control_interno': 'Formato estandarizado'},
            {'numero': 5, 'responsable': 'Secretario/a Municipal', 'actividad': 'Revisa, firma y sella la certificación. Asigna número correlativo.', 'control_interno': 'Firma y sello oficial, número correlativo'},
            {'numero': 6, 'responsable': 'Secretaría Municipal', 'actividad': 'Registra la certificación emitida en libro de certificaciones.', 'control_interno': 'Registro con fecha, número, solicitante'},
            {'numero': 7, 'responsable': 'Secretaría Municipal', 'actividad': 'Notifica al solicitante y entrega certificación contra firma de recibido.', 'control_interno': 'Nota de entrega firmada por receptor'},
        ])
        
        # 2. Elaboración de actas de sesión
        self.get_or_create_articulo({
            'titulo': 'Elaboración de Actas de Sesiones del Concejo',
            'slug': 'elaboracion-actas-sesiones',
            'codigo': 'SEC-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para documentar las sesiones ordinarias y extraordinarias del Concejo Municipal.',
            'objetivo': 'Establecer el proceso de elaboración, aprobación y resguardo de las actas del Concejo Municipal.',
            'alcance': 'Aplica a Secretaría Municipal en coordinación con el Concejo.',
            'normativa': '• Código Municipal Arts. 38, 39, 40\n• Reglamento Interno del Concejo',
            'documentos_adjuntos': '• Convocatoria a sesión\n• Agenda de sesión\n• Libro de actas autorizado\n• Registro de asistencia',
            'tiempo_lectura': 6,
        }, pasos=[
            {'numero': 1, 'responsable': 'Alcalde/Presidente', 'actividad': 'Convoca a sesión ordinaria o extraordinaria según calendario o necesidad.', 'control_interno': 'Convocatoria escrita con agenda'},
            {'numero': 2, 'responsable': 'Secretaría Municipal', 'actividad': 'Prepara agenda, documentos de soporte y verifica quórum al inicio de sesión.', 'control_interno': 'Lista de asistencia firmada'},
            {'numero': 3, 'responsable': 'Secretario/a Municipal', 'actividad': 'Toma nota de deliberaciones, mociones, votaciones y acuerdos durante la sesión.', 'control_interno': 'Grabación de respaldo (si aplica)'},
            {'numero': 4, 'responsable': 'Secretaría Municipal', 'actividad': 'Transcribe el acta en el libro autorizado dentro de los 10 días siguientes.', 'control_interno': 'Transcripción sin tachaduras'},
            {'numero': 5, 'responsable': 'Concejo Municipal', 'actividad': 'Aprueba el acta en la siguiente sesión (con o sin modificaciones).', 'control_interno': 'Acta aprobada en sesión'},
            {'numero': 6, 'responsable': 'Secretario/a y Alcalde', 'actividad': 'Firman el acta aprobada junto con los concejales presentes.', 'control_interno': 'Firmas de todos los asistentes'},
            {'numero': 7, 'responsable': 'Secretaría Municipal', 'actividad': 'Archiva el acta y actualiza índice de actas para consulta.', 'control_interno': 'Archivo ordenado cronológicamente'},
        ])
        
        self.stdout.write(f'  ✓ Secretaría Municipal: procedimientos cargados')

    def cargar_procedimientos_auditoria(self):
        """Procedimientos de Auditoría Interna (UDAI)."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='Auditoría')
        
        # 1. Seguimiento a hallazgos CGC
        self.get_or_create_articulo({
            'titulo': 'Seguimiento a Hallazgos y Recomendaciones de CGC',
            'slug': 'seguimiento-hallazgos-cgc',
            'codigo': 'AUD-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para dar seguimiento al cumplimiento de hallazgos y recomendaciones emitidos por la Contraloría General de Cuentas.',
            'objetivo': 'Asegurar el cumplimiento oportuno de las recomendaciones de CGC para evitar responsabilidades administrativas.',
            'alcance': 'Aplica a UDAI y todas las dependencias municipales señaladas en informes de CGC.',
            'normativa': '• Ley Orgánica de la CGC\n• Normas de Auditoría Gubernamental\n• Código Municipal',
            'documentos_adjuntos': '• Informe de auditoría CGC\n• Matriz de seguimiento\n• Planes de acción correctiva\n• Informes de avance',
            'tiempo_lectura': 7,
        }, pasos=[
            {'numero': 1, 'responsable': 'UDAI', 'actividad': 'Recibe informe de auditoría de CGC y analiza hallazgos y recomendaciones.', 'control_interno': 'Registro de recepción de informe'},
            {'numero': 2, 'responsable': 'UDAI', 'actividad': 'Elabora matriz de seguimiento con: hallazgo, recomendación, responsable, plazo, estado.', 'control_interno': 'Matriz estandarizada'},
            {'numero': 3, 'responsable': 'UDAI', 'actividad': 'Notifica a las dependencias involucradas los hallazgos que les corresponden.', 'control_interno': 'Oficio con acuse de recibo'},
            {'numero': 4, 'responsable': 'Dependencia responsable', 'actividad': 'Elabora y presenta plan de acción correctiva con cronograma y evidencias.', 'control_interno': 'Plan de acción firmado'},
            {'numero': 5, 'responsable': 'UDAI', 'actividad': 'Evalúa viabilidad del plan y lo aprueba o solicita ajustes.', 'control_interno': 'Visto bueno de UDAI'},
            {'numero': 6, 'responsable': 'UDAI', 'actividad': 'Realiza seguimiento periódico (mensual/trimestral) al cumplimiento del plan.', 'control_interno': 'Informes de seguimiento'},
            {'numero': 7, 'responsable': 'UDAI', 'actividad': 'Verifica evidencias de cumplimiento y actualiza estado en matriz.', 'control_interno': 'Documentos probatorios archivados'},
            {'numero': 8, 'responsable': 'UDAI', 'actividad': 'Elabora informe consolidado de seguimiento para Alcaldía y CGC.', 'control_interno': 'Informe firmado por Auditor Interno'},
        ])
        
        # 2. Auditoría interna
        self.get_or_create_articulo({
            'titulo': 'Ejecución de Auditorías Internas',
            'slug': 'ejecucion-auditorias-internas',
            'codigo': 'AUD-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para planificar y ejecutar auditorías internas a las dependencias municipales.',
            'objetivo': 'Evaluar el cumplimiento de normas, procedimientos y controles internos en las dependencias municipales.',
            'alcance': 'Aplica a UDAI. Sujetos de auditoría: todas las dependencias municipales.',
            'normativa': '• Normas de Auditoría Gubernamental\n• Código Municipal Art. 88',
            'documentos_adjuntos': '• Plan Anual de Auditoría\n• Programa de trabajo\n• Papeles de trabajo\n• Informe de auditoría',
            'tiempo_lectura': 8,
        }, pasos=[
            {'numero': 1, 'responsable': 'UDAI', 'actividad': 'Elabora Plan Anual de Auditoría con base en análisis de riesgos.', 'control_interno': 'Plan aprobado por Alcaldía'},
            {'numero': 2, 'responsable': 'UDAI', 'actividad': 'Elabora programa de trabajo específico para cada auditoría.', 'control_interno': 'Programa con objetivos y alcance'},
            {'numero': 3, 'responsable': 'UDAI', 'actividad': 'Notifica a la dependencia el inicio de auditoría y solicita información.', 'control_interno': 'Oficio de inicio de auditoría'},
            {'numero': 4, 'responsable': 'UDAI', 'actividad': 'Ejecuta procedimientos de auditoría y documenta en papeles de trabajo.', 'control_interno': 'Papeles firmados y referenciados'},
            {'numero': 5, 'responsable': 'UDAI', 'actividad': 'Identifica hallazgos, determina causas y formula recomendaciones.', 'control_interno': 'Cédula de hallazgos'},
            {'numero': 6, 'responsable': 'UDAI', 'actividad': 'Comunica hallazgos a la dependencia para sus comentarios.', 'control_interno': 'Acta de comunicación de hallazgos'},
            {'numero': 7, 'responsable': 'UDAI', 'actividad': 'Elabora informe final incorporando comentarios de la dependencia.', 'control_interno': 'Informe con estructura normada'},
            {'numero': 8, 'responsable': 'Auditor/a Interno', 'actividad': 'Firma y remite informe a Alcaldía y dependencia auditada.', 'control_interno': 'Oficio de remisión con acuse'},
        ])
        
        self.stdout.write(f'  ✓ Auditoría Interna: procedimientos cargados')

    def cargar_procedimientos_dafim(self):
        """Procedimientos de DAFIM."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='DAFIM')
        
        # 1. Constitución del Fondo Rotativo (ya existe, verificar)
        self.get_or_create_articulo({
            'titulo': 'Constitución del Fondo Rotativo',
            'slug': 'constitucion-fondo-rotativo',
            'codigo': 'DAF-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para constituir el fondo rotativo institucional que permite cubrir gastos menores con liquidez operativa.',
            'objetivo': 'Establecer un mecanismo ágil para atender gastos menores de funcionamiento que no ameritan proceso de compra formal.',
            'alcance': 'Aplica a DAFIM, Alcaldía, Concejo Municipal y responsable(s) designado(s) del fondo.',
            'normativa': '• Manual MAFIM\n• Ley de Contrataciones del Estado\n• Acuerdo de Concejo Municipal',
            'documentos_adjuntos': '• Solicitud de constitución\n• Acuerdo de Concejo\n• Acta de responsabilidad\n• Comprobante de cheque',
            'tiempo_lectura': 7,
            'destacado': True,
        }, pasos=[
            {'numero': 1, 'responsable': 'Director/a DAFIM', 'actividad': 'Elabora solicitud de constitución indicando: monto total, responsable(s), montos máximos por transacción y rubros autorizados.', 'control_interno': 'Solicitud con justificación técnica'},
            {'numero': 2, 'responsable': 'Alcaldía/Gerencia', 'actividad': 'Analiza solicitud, verifica disponibilidad presupuestaria y da visto bueno.', 'control_interno': 'Visto bueno con firma'},
            {'numero': 3, 'responsable': 'Secretaría Municipal', 'actividad': 'Incluye en agenda del Concejo para conocimiento y aprobación.', 'control_interno': 'Convocatoria con punto de agenda'},
            {'numero': 4, 'responsable': 'Concejo Municipal', 'actividad': 'Conoce, discute y aprueba la constitución del fondo mediante acuerdo.', 'control_interno': 'Acuerdo municipal firmado'},
            {'numero': 5, 'responsable': 'Secretaría Municipal', 'actividad': 'Certifica el acuerdo y lo traslada a DAFIM.', 'control_interno': 'Certificación de acuerdo'},
            {'numero': 6, 'responsable': 'Contabilidad', 'actividad': 'Registra la operación en SICOIN-GL según clasificador presupuestario.', 'control_interno': 'Comprobante SICOIN-GL'},
            {'numero': 7, 'responsable': 'Tesorería', 'actividad': 'Emite cheque a nombre del responsable designado.', 'control_interno': 'Cheque con firmas autorizadas'},
            {'numero': 8, 'responsable': 'Responsable del Fondo', 'actividad': 'Firma acta de responsabilidad y recibe el cheque para resguardo.', 'control_interno': 'Acta de responsabilidad firmada'},
        ])
        
        # 2. Reposición del Fondo Rotativo
        self.get_or_create_articulo({
            'titulo': 'Reposición del Fondo Rotativo',
            'slug': 'reposicion-fondo-rotativo',
            'codigo': 'DAF-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para reponer los gastos ejecutados del fondo rotativo mediante presentación de liquidación y comprobantes.',
            'objetivo': 'Mantener la liquidez del fondo rotativo mediante reposiciones periódicas de los gastos debidamente documentados.',
            'alcance': 'Aplica a responsable del fondo, DAFIM (Contabilidad y Tesorería).',
            'normativa': '• Manual MAFIM\n• Ley de Contrataciones\n• Reglamento interno de fondo rotativo',
            'documentos_adjuntos': '• Formulario de liquidación\n• Facturas originales\n• Vales o recibos autorizados\n• Comprobante de reposición',
            'tiempo_lectura': 6,
        }, pasos=[
            {'numero': 1, 'responsable': 'Responsable del Fondo', 'actividad': 'Prepara liquidación cuando alcanza 60-70% del fondo o según calendario establecido.', 'control_interno': 'Control de saldo del fondo'},
            {'numero': 2, 'responsable': 'Responsable del Fondo', 'actividad': 'Ordena cronológicamente facturas y vales. Verifica que cumplan requisitos fiscales (NIT municipal, fecha, descripción).', 'control_interno': 'Lista de cotejo de requisitos'},
            {'numero': 3, 'responsable': 'Responsable del Fondo', 'actividad': 'Elabora formulario de liquidación con detalle de gastos por rubro.', 'control_interno': 'Formulario estandarizado'},
            {'numero': 4, 'responsable': 'Contabilidad', 'actividad': 'Recibe liquidación, verifica documentos, rubros autorizados y disponibilidad presupuestaria.', 'control_interno': 'Firma de recibido y revisión'},
            {'numero': 5, 'responsable': 'Contabilidad', 'actividad': 'Registra operación en SICOIN-GL y genera comprobante de egreso.', 'control_interno': 'CUR de gasto registrado'},
            {'numero': 6, 'responsable': 'Director/a DAFIM', 'actividad': 'Autoriza la reposición si cumple todos los requisitos.', 'control_interno': 'Firma de autorización'},
            {'numero': 7, 'responsable': 'Tesorería', 'actividad': 'Emite cheque de reposición por el monto liquidado.', 'control_interno': 'Cheque con firmas mancomunadas'},
            {'numero': 8, 'responsable': 'Responsable del Fondo', 'actividad': 'Recibe cheque y firma comprobante de entrega. Actualiza control de fondo.', 'control_interno': 'Comprobante de entrega firmado'},
        ])
        
        # 3. Formulación Presupuestaria
        self.get_or_create_articulo({
            'titulo': 'Formulación del Presupuesto Municipal',
            'slug': 'formulacion-presupuesto-municipal',
            'codigo': 'DAF-003',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para elaborar el anteproyecto de presupuesto municipal del ejercicio fiscal siguiente.',
            'objetivo': 'Establecer el proceso de formulación presupuestaria que garantice la participación ciudadana y alineación con el PDM-OT.',
            'alcance': 'Aplica a DAFIM, DMP, todas las dependencias, COMUDE y Concejo Municipal.',
            'normativa': '• Código Municipal Arts. 131-133\n• Ley Orgánica del Presupuesto\n• Manual MAFIM',
            'documentos_adjuntos': '• POA de cada dependencia\n• Priorización COMUDE\n• Anteproyecto de presupuesto\n• Acuerdo de aprobación',
            'tiempo_lectura': 10,
            'destacado': True,
        }, pasos=[
            {'numero': 1, 'responsable': 'DAFIM', 'actividad': 'Emite lineamientos y techos presupuestarios a dependencias (julio).', 'control_interno': 'Circular con techos oficiales'},
            {'numero': 2, 'responsable': 'DMP', 'actividad': 'Coordina con COMUDE la priorización de proyectos de inversión.', 'control_interno': 'Acta de priorización COMUDE'},
            {'numero': 3, 'responsable': 'Dependencias', 'actividad': 'Elaboran POA y requerimientos presupuestarios (agosto).', 'control_interno': 'POAs firmados por jefaturas'},
            {'numero': 4, 'responsable': 'DAFIM', 'actividad': 'Consolida POAs y elabora anteproyecto de presupuesto (septiembre).', 'control_interno': 'Anteproyecto con estructura legal'},
            {'numero': 5, 'responsable': 'Director/a DAFIM', 'actividad': 'Presenta anteproyecto a Alcaldía para revisión y ajustes.', 'control_interno': 'Informe de presentación'},
            {'numero': 6, 'responsable': 'Alcaldía', 'actividad': 'Remite proyecto de presupuesto al Concejo (1ra semana octubre).', 'control_interno': 'Oficio de remisión'},
            {'numero': 7, 'responsable': 'Concejo Municipal', 'actividad': 'Analiza, discute y aprueba el presupuesto (antes del 15 diciembre).', 'control_interno': 'Acuerdo de aprobación'},
            {'numero': 8, 'responsable': 'DAFIM', 'actividad': 'Registra presupuesto aprobado en SICOIN-GL y publica para transparencia.', 'control_interno': 'Registro en SICOIN-GL'},
        ])
        
        # 4. Ejecución de Pagos
        self.get_or_create_articulo({
            'titulo': 'Ejecución de Pagos a Proveedores y Personal',
            'slug': 'ejecucion-pagos',
            'codigo': 'DAF-004',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para ejecutar pagos a proveedores, contratistas y personal de la municipalidad.',
            'objetivo': 'Asegurar que los pagos se realicen de forma oportuna, con la documentación de soporte completa y cumpliendo controles internos.',
            'alcance': 'Aplica a DAFIM (Presupuesto, Contabilidad, Tesorería). Beneficiarios: proveedores, contratistas, empleados.',
            'normativa': '• Manual MAFIM\n• Ley de Contrataciones\n• Código de Trabajo',
            'documentos_adjuntos': '• Solicitud de pago\n• Documentos de soporte\n• CUR de compromiso y devengado\n• Cheque o transferencia',
            'tiempo_lectura': 7,
        }, pasos=[
            {'numero': 1, 'responsable': 'Dependencia solicitante', 'actividad': 'Presenta solicitud de pago con documentos de soporte completos.', 'control_interno': 'Solicitud firmada, documentos adjuntos'},
            {'numero': 2, 'responsable': 'Presupuesto', 'actividad': 'Verifica disponibilidad presupuestaria y registra compromiso.', 'control_interno': 'CUR de compromiso'},
            {'numero': 3, 'responsable': 'Contabilidad', 'actividad': 'Verifica documentación, registra devengado y genera orden de pago.', 'control_interno': 'CUR de devengado'},
            {'numero': 4, 'responsable': 'Director/a DAFIM', 'actividad': 'Revisa expediente y autoriza el pago.', 'control_interno': 'Firma de autorización'},
            {'numero': 5, 'responsable': 'Tesorería', 'actividad': 'Emite cheque o transferencia bancaria.', 'control_interno': 'Cheque con firmas mancomunadas'},
            {'numero': 6, 'responsable': 'Tesorería', 'actividad': 'Entrega pago al beneficiario contra firma de recibido o comprobante de transferencia.', 'control_interno': 'Comprobante de pago firmado'},
            {'numero': 7, 'responsable': 'Contabilidad', 'actividad': 'Registra el pago en SICOIN-GL y archiva expediente.', 'control_interno': 'CUR de pagado, archivo ordenado'},
        ])
        
        self.stdout.write(f'  ✓ DAFIM: procedimientos cargados')

    def cargar_procedimientos_dmp(self):
        """Procedimientos de DMP."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='DMP')
        
        # 1. Licencia de construcción mayor (ya existe básico, mejorar)
        self.get_or_create_articulo({
            'titulo': 'Licencia de Construcción Mayor',
            'slug': 'licencia-construccion-mayor',
            'codigo': 'DMP-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para otorgar licencias de construcción de obras mayores que requieren planos de ingeniero o arquitecto colegiado.',
            'objetivo': 'Regular el proceso de autorización de construcciones mayores garantizando cumplimiento de normas urbanísticas, NRD y POT.',
            'alcance': 'Aplica a DMP, Asesoría Jurídica. Solicitantes: propietarios, desarrolladores.',
            'normativa': '• Código Municipal\n• POT Municipal\n• Reglamento de Construcción\n• NRD-CONRED',
            'documentos_adjuntos': '• Formulario de solicitud\n• Título de propiedad\n• Planos firmados y sellados\n• Solvencias\n• Licencia',
            'tiempo_lectura': 10,
            'destacado': True,
        }, pasos=[
            {'numero': 1, 'responsable': 'Solicitante', 'actividad': 'Presenta formulario con: DPI, título de propiedad, planos (arquitectónicos, estructurales, instalaciones), memoria de cálculo, solvencia IUSI y municipal.', 'control_interno': 'Lista de cotejo de requisitos'},
            {'numero': 2, 'responsable': 'Recepción DMP', 'actividad': 'Verifica documentación completa y asigna número de expediente.', 'control_interno': 'Boleta de recepción'},
            {'numero': 3, 'responsable': 'Técnico DMP', 'actividad': 'Clasifica el proyecto según categoría (residencial, comercial, industrial) y complejidad.', 'control_interno': 'Ficha de clasificación'},
            {'numero': 4, 'responsable': 'Técnico DMP', 'actividad': 'Revisa cumplimiento de POT: uso de suelo, índices de construcción, retiros, alturas.', 'control_interno': 'Verificación contra POT'},
            {'numero': 5, 'responsable': 'Técnico DMP', 'actividad': 'Verifica planos contra NRD: rutas de evacuación, señalización, accesibilidad.', 'control_interno': 'Check-list NRD'},
            {'numero': 6, 'responsable': 'Técnico DMP', 'actividad': 'Realiza inspección de campo para verificar ubicación, colindancias y accesos.', 'control_interno': 'Informe de inspección con fotos'},
            {'numero': 7, 'responsable': 'Técnico DMP', 'actividad': 'Elabora dictamen técnico: favorable, favorable con condiciones, o desfavorable.', 'control_interno': 'Dictamen firmado'},
            {'numero': 8, 'responsable': 'Asesoría Jurídica', 'actividad': 'Revisa legalidad del expediente y emite dictamen legal.', 'control_interno': 'Dictamen jurídico'},
            {'numero': 9, 'responsable': 'Jefatura DMP', 'actividad': 'Si cumple: aprueba y genera orden de pago. Si no cumple: notifica observaciones.', 'control_interno': 'Resolución firmada'},
            {'numero': 10, 'responsable': 'Tesorería', 'actividad': 'Recibe pago de tasa de licencia según metros y categoría.', 'control_interno': 'Recibo de pago'},
            {'numero': 11, 'responsable': 'DMP', 'actividad': 'Emite licencia con número correlativo, plazo de vigencia y condiciones.', 'control_interno': 'Licencia numerada y registrada'},
            {'numero': 12, 'responsable': 'DMP', 'actividad': 'Programa inspección de seguimiento durante construcción o al vencimiento.', 'control_interno': 'Calendario de seguimiento'},
        ])
        
        # 2. Licencia de construcción menor
        self.get_or_create_articulo({
            'titulo': 'Licencia de Construcción Menor',
            'slug': 'licencia-construccion-menor',
            'codigo': 'DMP-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento simplificado para obras menores: remodelaciones, ampliaciones pequeñas, muros, garitas.',
            'objetivo': 'Facilitar la obtención de licencias para obras menores con requisitos y plazos reducidos.',
            'alcance': 'Aplica a DMP. Solicitantes: propietarios de inmuebles.',
            'normativa': '• Reglamento de Construcción Municipal\n• POT',
            'documentos_adjuntos': '• Formulario simplificado\n• Croquis de la obra\n• Solvencias\n• Licencia menor',
            'tiempo_lectura': 5,
        }, pasos=[
            {'numero': 1, 'responsable': 'Solicitante', 'actividad': 'Presenta formulario simplificado con: DPI, documento de propiedad, croquis de la obra, solvencia IUSI.', 'control_interno': 'Formulario completo'},
            {'numero': 2, 'responsable': 'Recepción DMP', 'actividad': 'Verifica que la obra califique como menor según reglamento.', 'control_interno': 'Clasificación de obra'},
            {'numero': 3, 'responsable': 'Técnico DMP', 'actividad': 'Revisa croquis, verifica que no afecte estructura principal ni colindantes.', 'control_interno': 'Revisión técnica'},
            {'numero': 4, 'responsable': 'Técnico DMP', 'actividad': 'Emite dictamen técnico breve.', 'control_interno': 'Dictamen simplificado'},
            {'numero': 5, 'responsable': 'Encargado de licencias', 'actividad': 'Aprueba directamente si cumple requisitos.', 'control_interno': 'Aprobación directa'},
            {'numero': 6, 'responsable': 'Tesorería', 'actividad': 'Cobra tasa reducida de licencia menor.', 'control_interno': 'Recibo de pago'},
            {'numero': 7, 'responsable': 'DMP', 'actividad': 'Emite licencia menor con vigencia y condiciones.', 'control_interno': 'Licencia emitida'},
        ])
        
        # 3. Elaboración de perfil de proyecto
        self.get_or_create_articulo({
            'titulo': 'Elaboración de Perfil de Proyecto',
            'slug': 'elaboracion-perfil-proyecto',
            'codigo': 'DMP-003',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para elaborar perfiles de proyectos de inversión municipal según metodología SNIP.',
            'objetivo': 'Establecer el proceso de formulación de proyectos para su registro en SNIP y gestión de financiamiento.',
            'alcance': 'Aplica a DMP en coordinación con DAFIM y dependencias solicitantes.',
            'normativa': '• Normas SNIP\n• Metodología SEGEPLAN\n• PDM-OT',
            'documentos_adjuntos': '• Ficha de idea de proyecto\n• Perfil SNIP\n• Dictamen técnico\n• Código SNIP',
            'tiempo_lectura': 8,
        }, pasos=[
            {'numero': 1, 'responsable': 'COMUDE/Dependencia', 'actividad': 'Presenta idea de proyecto con justificación y beneficiarios estimados.', 'control_interno': 'Ficha de idea'},
            {'numero': 2, 'responsable': 'DMP', 'actividad': 'Verifica alineación con PDM-OT y prioridades del COMUDE.', 'control_interno': 'Verificación de alineación'},
            {'numero': 3, 'responsable': 'DMP', 'actividad': 'Realiza visita de campo y levanta información técnica.', 'control_interno': 'Informe de campo'},
            {'numero': 4, 'responsable': 'DMP', 'actividad': 'Elabora perfil de proyecto según formato SNIP.', 'control_interno': 'Formato SNIP completo'},
            {'numero': 5, 'responsable': 'DMP', 'actividad': 'Estima costos con precios de mercado y rendimientos.', 'control_interno': 'Presupuesto estimado'},
            {'numero': 6, 'responsable': 'DAFIM', 'actividad': 'Verifica disponibilidad presupuestaria o fuente de financiamiento.', 'control_interno': 'Dictamen financiero'},
            {'numero': 7, 'responsable': 'Director/a DMP', 'actividad': 'Revisa y aprueba el perfil.', 'control_interno': 'Perfil firmado'},
            {'numero': 8, 'responsable': 'DMP', 'actividad': 'Registra proyecto en SNIP y obtiene código.', 'control_interno': 'Código SNIP asignado'},
        ])
        
        self.stdout.write(f'  ✓ DMP: procedimientos cargados')

    def cargar_procedimientos_dmm(self):
        """Procedimientos de DMM."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='DMM')
        
        # 1. Selección de beneficiarias
        self.get_or_create_articulo({
            'titulo': 'Selección de Población Meta para Programas',
            'slug': 'seleccion-poblacion-meta-dmm',
            'codigo': 'DMM-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para seleccionar beneficiarias de programas sociales dirigidos a mujeres.',
            'objetivo': 'Establecer criterios objetivos y transparentes para la selección de beneficiarias de programas de la DMM.',
            'alcance': 'Aplica a DMM. Beneficiarias: mujeres del municipio.',
            'normativa': '• PNPDIM\n• PEO Municipal\n• Código Municipal',
            'documentos_adjuntos': '• Criterios de selección\n• Ficha socioeconómica\n• Listado de beneficiarias\n• Constancias',
            'tiempo_lectura': 6,
        }, pasos=[
            {'numero': 1, 'responsable': 'DMM', 'actividad': 'Define criterios de selección según políticas nacionales y perfil del programa.', 'control_interno': 'Criterios documentados'},
            {'numero': 2, 'responsable': 'DMM', 'actividad': 'Realiza diagnóstico o censo de potenciales beneficiarias en comunidades.', 'control_interno': 'Base de datos de candidatas'},
            {'numero': 3, 'responsable': 'DMM', 'actividad': 'Aplica ficha socioeconómica a candidatas.', 'control_interno': 'Fichas firmadas'},
            {'numero': 4, 'responsable': 'DMM', 'actividad': 'Evalúa candidatas aplicando criterios de forma documentada.', 'control_interno': 'Matriz de evaluación'},
            {'numero': 5, 'responsable': 'DMM', 'actividad': 'Elabora listado priorizado de beneficiarias.', 'control_interno': 'Listado con puntajes'},
            {'numero': 6, 'responsable': 'DMM', 'actividad': 'Valida información con otras dependencias (si aplica).', 'control_interno': 'Notas de validación'},
            {'numero': 7, 'responsable': 'Directora DMM', 'actividad': 'Aprueba listado final de beneficiarias.', 'control_interno': 'Listado firmado'},
            {'numero': 8, 'responsable': 'DMM', 'actividad': 'Notifica a beneficiarias e inicia programa.', 'control_interno': 'Constancias de notificación'},
        ])
        
        # 2. Coordinación de representantes en COMUDE
        self.get_or_create_articulo({
            'titulo': 'Coordinación de Representantes de Mujeres en COMUDE',
            'slug': 'representantes-mujeres-comude',
            'codigo': 'DMM-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para coordinar la elección e incorporación de representantes de mujeres al COMUDE.',
            'objetivo': 'Garantizar la participación de mujeres organizadas en el COMUDE según la Ley de Consejos de Desarrollo.',
            'alcance': 'Aplica a DMM en coordinación con Organización Comunitaria.',
            'normativa': '• Ley de Consejos de Desarrollo\n• Código Municipal\n• PNPDIM',
            'documentos_adjuntos': '• Convocatoria\n• Acta de elección\n• Acreditación al COMUDE',
            'tiempo_lectura': 5,
        }, pasos=[
            {'numero': 1, 'responsable': 'DMM', 'actividad': 'Identifica organizaciones de mujeres activas en el municipio.', 'control_interno': 'Directorio actualizado'},
            {'numero': 2, 'responsable': 'DMM', 'actividad': 'Convoca a asamblea de organizaciones de mujeres.', 'control_interno': 'Convocatoria con acuse'},
            {'numero': 3, 'responsable': 'Organizaciones de mujeres', 'actividad': 'Eligen democráticamente a sus representantes al COMUDE.', 'control_interno': 'Acta de elección'},
            {'numero': 4, 'responsable': 'DMM', 'actividad': 'Recibe acta y verifica cumplimiento de requisitos.', 'control_interno': 'Verificación documental'},
            {'numero': 5, 'responsable': 'DMM', 'actividad': 'Presenta representantes electas para acreditación.', 'control_interno': 'Solicitud de acreditación'},
            {'numero': 6, 'responsable': 'Secretaría COMUDE', 'actividad': 'Incorpora a representantes en el libro de registro del COMUDE.', 'control_interno': 'Registro actualizado'},
        ])
        
        self.stdout.write(f'  ✓ DMM: procedimientos cargados')

    def cargar_procedimientos_uaip(self):
        """Procedimientos de UAIP."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='UAIP')
        
        # 1. Solicitud de información pública
        self.get_or_create_articulo({
            'titulo': 'Atención a Solicitudes de Información Pública',
            'slug': 'solicitud-informacion-publica',
            'codigo': 'UAI-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para recibir, tramitar y resolver solicitudes de acceso a información pública según LAIP.',
            'objetivo': 'Garantizar el derecho de acceso a la información pública en los plazos y términos establecidos por la LAIP.',
            'alcance': 'Aplica a UAIP y todas las unidades poseedoras de información.',
            'normativa': '• LAIP (Dto. 57-2008)\n• Reglamento LAIP\n• Código Municipal',
            'documentos_adjuntos': '• Formulario de solicitud\n• Registro de solicitudes\n• Resolución\n• Constancia de entrega',
            'tiempo_lectura': 8,
            'destacado': True,
        }, pasos=[
            {'numero': 1, 'responsable': 'Ciudadano/a', 'actividad': 'Presenta solicitud verbal, escrita o electrónica indicando la información requerida.', 'control_interno': 'Solicitud registrada'},
            {'numero': 2, 'responsable': 'UAIP', 'actividad': 'Registra solicitud con número correlativo, fecha y datos del solicitante.', 'control_interno': 'Libro de registro'},
            {'numero': 3, 'responsable': 'UAIP', 'actividad': 'Clasifica la información: pública disponible, requiere gestión, confidencial, reservada.', 'control_interno': 'Ficha de clasificación'},
            {'numero': 4, 'responsable': 'UAIP', 'actividad': 'Si está disponible, entrega directamente. Si no, traslada a unidad poseedora (máx 3 días).', 'control_interno': 'Oficio de traslado'},
            {'numero': 5, 'responsable': 'Unidad poseedora', 'actividad': 'Localiza, prepara y remite información a UAIP (máx 5 días).', 'control_interno': 'Información con oficio'},
            {'numero': 6, 'responsable': 'UAIP', 'actividad': 'Revisa que la información esté completa y sea pertinente.', 'control_interno': 'Verificación de contenido'},
            {'numero': 7, 'responsable': 'UAIP', 'actividad': 'Notifica al solicitante disponibilidad de información y costo de reproducción (si aplica).', 'control_interno': 'Notificación'},
            {'numero': 8, 'responsable': 'UAIP', 'actividad': 'Entrega información al solicitante contra firma de recibido.', 'control_interno': 'Constancia de entrega'},
            {'numero': 9, 'responsable': 'UAIP', 'actividad': 'Cierra expediente y registra para estadísticas.', 'control_interno': 'Expediente archivado'},
        ])
        
        # 2. Resolución de negativa de información
        self.get_or_create_articulo({
            'titulo': 'Resolución de Negativa de Información',
            'slug': 'negativa-informacion-publica',
            'codigo': 'UAI-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento cuando la información solicitada es confidencial o reservada y debe emitirse resolución de negativa.',
            'objetivo': 'Garantizar que las negativas de información se fundamenten legalmente y se informe sobre recursos disponibles.',
            'alcance': 'Aplica a UAIP cuando la información es clasificada.',
            'normativa': '• LAIP Arts. 21-23\n• Reglamento LAIP',
            'documentos_adjuntos': '• Dictamen de clasificación\n• Resolución motivada\n• Notificación con recursos',
            'tiempo_lectura': 5,
        }, pasos=[
            {'numero': 1, 'responsable': 'UAIP', 'actividad': 'Identifica que la información está clasificada como confidencial o reservada.', 'control_interno': 'Verificación de clasificación'},
            {'numero': 2, 'responsable': 'UAIP', 'actividad': 'Solicita dictamen de la unidad poseedora sobre la clasificación.', 'control_interno': 'Dictamen de la unidad'},
            {'numero': 3, 'responsable': 'UAIP', 'actividad': 'Elabora resolución motivada indicando: fundamento legal, clasificación, vigencia de reserva.', 'control_interno': 'Resolución con fundamentación'},
            {'numero': 4, 'responsable': 'Responsable UAIP', 'actividad': 'Firma resolución de negativa.', 'control_interno': 'Resolución firmada'},
            {'numero': 5, 'responsable': 'UAIP', 'actividad': 'Notifica al solicitante indicando: recurso de revisión, plazo (15 días), autoridad ante quien se interpone.', 'control_interno': 'Notificación con acuse'},
        ])
        
        self.stdout.write(f'  ✓ UAIP: procedimientos cargados')

    def cargar_procedimientos_servicios(self):
        """Procedimientos de Servicios Públicos."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='Servicios')
        
        # 1. Arrendamiento de locales en mercados
        self.get_or_create_articulo({
            'titulo': 'Arrendamiento de Locales en Mercados Municipales',
            'slug': 'arrendamiento-locales-mercados',
            'codigo': 'SER-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para asignar locales o puestos en mercados municipales a comerciantes.',
            'objetivo': 'Regular la asignación de espacios comerciales en mercados municipales de forma ordenada y transparente.',
            'alcance': 'Aplica a Administración de Mercados. Solicitantes: comerciantes.',
            'normativa': '• Reglamento de Mercados Municipal\n• Código Municipal',
            'documentos_adjuntos': '• Solicitud\n• Contrato de arrendamiento\n• Recibo de pago\n• Padrón de arrendatarios',
            'tiempo_lectura': 6,
        }, pasos=[
            {'numero': 1, 'responsable': 'Comerciante', 'actividad': 'Presenta solicitud indicando giro comercial y local de interés.', 'control_interno': 'Solicitud con requisitos'},
            {'numero': 2, 'responsable': 'Administrador de mercado', 'actividad': 'Verifica disponibilidad del local y cumplimiento de requisitos.', 'control_interno': 'Padrón de locales'},
            {'numero': 3, 'responsable': 'Administrador de mercado', 'actividad': 'Informa condiciones: renta mensual, garantía, giro autorizado, horarios.', 'control_interno': 'Información documentada'},
            {'numero': 4, 'responsable': 'Servicios Públicos', 'actividad': 'Elabora contrato de arrendamiento según formato aprobado.', 'control_interno': 'Contrato estandarizado'},
            {'numero': 5, 'responsable': 'Tesorería', 'actividad': 'Recibe pago de garantía y primera renta.', 'control_interno': 'Recibo oficial'},
            {'numero': 6, 'responsable': 'Comerciante y Alcaldía', 'actividad': 'Firman contrato de arrendamiento.', 'control_interno': 'Contrato firmado'},
            {'numero': 7, 'responsable': 'Administrador de mercado', 'actividad': 'Entrega local y registra en padrón de arrendatarios.', 'control_interno': 'Acta de entrega'},
        ])
        
        self.stdout.write(f'  ✓ Servicios Públicos: procedimientos cargados')

    def cargar_procedimientos_jam(self):
        """Procedimientos del JAM."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='JAM')
        
        # 1. Atención de denuncias
        self.get_or_create_articulo({
            'titulo': 'Atención de Denuncias por Faltas a Ordenanzas',
            'slug': 'atencion-denuncias-ordenanzas',
            'codigo': 'JAM-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para recibir, investigar y resolver denuncias por infracciones a ordenanzas y reglamentos municipales.',
            'objetivo': 'Garantizar el debido proceso en la atención de denuncias por faltas municipales.',
            'alcance': 'Aplica a JAM. Denunciantes y denunciados: ciudadanos y comercios.',
            'normativa': '• Código Municipal Arts. 161-168\n• Ordenanzas municipales\n• Código Procesal Penal (supletorio)',
            'documentos_adjuntos': '• Denuncia\n• Citación\n• Acta de audiencia\n• Resolución',
            'tiempo_lectura': 7,
        }, pasos=[
            {'numero': 1, 'responsable': 'Denunciante', 'actividad': 'Presenta denuncia verbal o escrita describiendo la falta y al presunto infractor.', 'control_interno': 'Denuncia registrada'},
            {'numero': 2, 'responsable': 'JAM', 'actividad': 'Registra denuncia con número de expediente y verifica competencia.', 'control_interno': 'Libro de denuncias'},
            {'numero': 3, 'responsable': 'JAM', 'actividad': 'Si es competente, cita al denunciado para audiencia de descargos.', 'control_interno': 'Cédula de citación'},
            {'numero': 4, 'responsable': 'JAM', 'actividad': 'Realiza audiencia, escucha a las partes, recibe pruebas.', 'control_interno': 'Acta de audiencia'},
            {'numero': 5, 'responsable': 'JAM', 'actividad': 'Si requiere verificación, ordena inspección o diligencias.', 'control_interno': 'Acta de inspección'},
            {'numero': 6, 'responsable': 'Juez de Asuntos Municipales', 'actividad': 'Analiza pruebas y emite resolución fundamentada.', 'control_interno': 'Resolución firmada'},
            {'numero': 7, 'responsable': 'JAM', 'actividad': 'Notifica resolución a las partes indicando recursos.', 'control_interno': 'Cédula de notificación'},
            {'numero': 8, 'responsable': 'JAM', 'actividad': 'Da seguimiento al cumplimiento de la resolución.', 'control_interno': 'Constancia de cumplimiento'},
        ])
        
        self.stdout.write(f'  ✓ JAM: procedimientos cargados')

    def cargar_procedimientos_rrhh(self):
        """Procedimientos de Recursos Humanos."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='RRHH')
        
        # Verificar si existe el de 011, si no agregar más
        # 1. Control de asistencia
        self.get_or_create_articulo({
            'titulo': 'Control de Asistencia y Puntualidad',
            'slug': 'control-asistencia-puntualidad',
            'codigo': 'RRH-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para el registro y control de asistencia del personal municipal.',
            'objetivo': 'Establecer mecanismos de control de asistencia que aseguren el cumplimiento de horarios.',
            'alcance': 'Aplica a RRHH y todo el personal municipal.',
            'normativa': '• Ley de Servicio Municipal\n• Reglamento Interno de Trabajo',
            'documentos_adjuntos': '• Registro de asistencia\n• Reporte de inasistencias\n• Justificaciones',
            'tiempo_lectura': 5,
        }, pasos=[
            {'numero': 1, 'responsable': 'Empleado/a', 'actividad': 'Registra entrada y salida en sistema de control (biométrico, tarjeta, libro).', 'control_interno': 'Registro automático o manual'},
            {'numero': 2, 'responsable': 'RRHH', 'actividad': 'Descarga reportes de asistencia semanalmente.', 'control_interno': 'Reporte del sistema'},
            {'numero': 3, 'responsable': 'RRHH', 'actividad': 'Identifica ausencias, tardanzas y salidas anticipadas.', 'control_interno': 'Listado de incidencias'},
            {'numero': 4, 'responsable': 'RRHH', 'actividad': 'Solicita justificación a empleados con incidencias.', 'control_interno': 'Notificación al empleado'},
            {'numero': 5, 'responsable': 'Empleado/a', 'actividad': 'Presenta justificación documentada (constancia médica, permiso, etc.).', 'control_interno': 'Documento de respaldo'},
            {'numero': 6, 'responsable': 'RRHH', 'actividad': 'Evalúa justificación y aplica descuento o sanción si corresponde.', 'control_interno': 'Resolución documentada'},
            {'numero': 7, 'responsable': 'RRHH', 'actividad': 'Traslada información a nóminas para descuentos.', 'control_interno': 'Reporte a nóminas'},
        ])
        
        # 2. Capacitación de personal
        self.get_or_create_articulo({
            'titulo': 'Gestión de Capacitación del Personal',
            'slug': 'gestion-capacitacion-personal',
            'codigo': 'RRH-003',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para planificar, ejecutar y evaluar capacitaciones al personal municipal.',
            'objetivo': 'Fortalecer las competencias del personal mediante programas de capacitación planificados.',
            'alcance': 'Aplica a RRHH y todas las dependencias municipales.',
            'normativa': '• Ley de Servicio Municipal\n• Código Municipal',
            'documentos_adjuntos': '• Plan de capacitación\n• Diagnóstico de necesidades\n• Lista de participantes\n• Evaluación',
            'tiempo_lectura': 6,
        }, pasos=[
            {'numero': 1, 'responsable': 'RRHH', 'actividad': 'Realiza diagnóstico de necesidades de capacitación con jefaturas.', 'control_interno': 'Encuestas y entrevistas'},
            {'numero': 2, 'responsable': 'RRHH', 'actividad': 'Elabora Plan Anual de Capacitación con temas, fechas y recursos.', 'control_interno': 'Plan documentado'},
            {'numero': 3, 'responsable': 'DAFIM', 'actividad': 'Verifica disponibilidad presupuestaria para capacitaciones.', 'control_interno': 'Certificación presupuestaria'},
            {'numero': 4, 'responsable': 'RRHH', 'actividad': 'Gestiona instructores (internos, INFOM, INAP, otros).', 'control_interno': 'Contratos o convenios'},
            {'numero': 5, 'responsable': 'RRHH', 'actividad': 'Convoca a participantes y organiza logística.', 'control_interno': 'Convocatoria y lista de inscritos'},
            {'numero': 6, 'responsable': 'Instructor', 'actividad': 'Imparte la capacitación según programa.', 'control_interno': 'Lista de asistencia'},
            {'numero': 7, 'responsable': 'RRHH', 'actividad': 'Aplica evaluación de satisfacción y aprendizaje.', 'control_interno': 'Formularios de evaluación'},
            {'numero': 8, 'responsable': 'RRHH', 'actividad': 'Emite constancias y archiva en expediente de cada empleado.', 'control_interno': 'Constancias firmadas'},
        ])
        
        self.stdout.write(f'  ✓ Recursos Humanos: procedimientos cargados')

    def cargar_procedimientos_organizacion_comunitaria(self):
        """Procedimientos de Organización Comunitaria (COCODES)."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='Org. Comunitaria')
        
        # 1. Registro de COCODE
        self.get_or_create_articulo({
            'titulo': 'Registro y Acreditación de COCODE',
            'slug': 'registro-acreditacion-cocode',
            'codigo': 'ORG-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para registrar y acreditar Consejos Comunitarios de Desarrollo ante la municipalidad.',
            'objetivo': 'Establecer el proceso formal de conformación y registro de COCODES según la Ley de Consejos de Desarrollo.',
            'alcance': 'Aplica a Organización Comunitaria, Secretaría Municipal. Beneficiarios: comunidades.',
            'normativa': '• Ley de Consejos de Desarrollo (Dto. 11-2002)\n• Reglamento de la Ley\n• Código Municipal',
            'documentos_adjuntos': '• Solicitud de acompañamiento\n• Acta de asamblea\n• Lista de asistentes\n• Credenciales',
            'tiempo_lectura': 8,
            'destacado': True,
        }, pasos=[
            {'numero': 1, 'responsable': 'Comunidad', 'actividad': 'Solicita acompañamiento de la municipalidad para conformar COCODE.', 'control_interno': 'Solicitud escrita'},
            {'numero': 2, 'responsable': 'Técnico de Org. Comunitaria', 'actividad': 'Socializa la Ley de Consejos de Desarrollo y procedimiento de elección.', 'control_interno': 'Informe de socialización'},
            {'numero': 3, 'responsable': 'Comunidad', 'actividad': 'Convoca a asamblea general de la comunidad (publicación visible).', 'control_interno': 'Convocatoria pública'},
            {'numero': 4, 'responsable': 'Comunidad', 'actividad': 'Realiza asamblea con quórum (mínimo según reglamento). Elige órgano de coordinación.', 'control_interno': 'Verificación de quórum'},
            {'numero': 5, 'responsable': 'Secretario/a de asamblea', 'actividad': 'Levanta acta de elección con: fecha, lugar, asistentes, votación, integrantes electos.', 'control_interno': 'Acta firmada por asistentes'},
            {'numero': 6, 'responsable': 'COCODE', 'actividad': 'Presenta solicitud de registro con acta, lista de asistentes, copia de DPI de integrantes.', 'control_interno': 'Expediente completo'},
            {'numero': 7, 'responsable': 'Organización Comunitaria', 'actividad': 'Verifica requisitos y validez de la asamblea.', 'control_interno': 'Check-list de requisitos'},
            {'numero': 8, 'responsable': 'Secretaría Municipal', 'actividad': 'Registra COCODE en libro oficial y emite certificación.', 'control_interno': 'Registro en libro'},
            {'numero': 9, 'responsable': 'Organización Comunitaria', 'actividad': 'Emite credenciales a integrantes del órgano de coordinación.', 'control_interno': 'Credenciales numeradas'},
            {'numero': 10, 'responsable': 'Organización Comunitaria', 'actividad': 'Actualiza base de datos de COCODES y notifica incorporación al COMUDE.', 'control_interno': 'Base de datos actualizada'},
        ])
        
        # 2. Funcionamiento del COMUDE
        self.get_or_create_articulo({
            'titulo': 'Organización y Funcionamiento del COMUDE',
            'slug': 'funcionamiento-comude',
            'codigo': 'ORG-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para la organización y funcionamiento de las sesiones del Consejo Municipal de Desarrollo.',
            'objetivo': 'Establecer la operatividad del COMUDE como espacio de participación ciudadana.',
            'alcance': 'Aplica a Organización Comunitaria, DMP, Secretaría COMUDE.',
            'normativa': '• Ley de Consejos de Desarrollo\n• Reglamento de la Ley\n• Código Municipal',
            'documentos_adjuntos': '• Convocatoria\n• Agenda\n• Libro de actas\n• Listado de integrantes',
            'tiempo_lectura': 7,
        }, pasos=[
            {'numero': 1, 'responsable': 'Alcalde (Presidente)', 'actividad': 'Convoca a sesión ordinaria (mensual) o extraordinaria según necesidad.', 'control_interno': 'Convocatoria oficial'},
            {'numero': 2, 'responsable': 'Secretaría COMUDE', 'actividad': 'Elabora agenda con puntos propuestos por integrantes.', 'control_interno': 'Agenda documentada'},
            {'numero': 3, 'responsable': 'Secretaría COMUDE', 'actividad': 'Notifica a todos los integrantes con agenda y documentos de soporte.', 'control_interno': 'Constancia de notificación'},
            {'numero': 4, 'responsable': 'Secretaría COMUDE', 'actividad': 'Verifica quórum al inicio de la sesión.', 'control_interno': 'Lista de asistencia'},
            {'numero': 5, 'responsable': 'COMUDE', 'actividad': 'Desarrolla la sesión: lectura de acta anterior, puntos de agenda, acuerdos.', 'control_interno': 'Acta de sesión'},
            {'numero': 6, 'responsable': 'Secretaría COMUDE', 'actividad': 'Redacta acta de la sesión y certifica acuerdos.', 'control_interno': 'Acta firmada'},
            {'numero': 7, 'responsable': 'Secretaría COMUDE', 'actividad': 'Da seguimiento a acuerdos y compromisos asumidos.', 'control_interno': 'Matriz de seguimiento'},
        ])
        
        self.stdout.write(f'  ✓ Organización Comunitaria: procedimientos cargados')

    # =========================================================================
    # POLICÍA MUNICIPAL
    # =========================================================================
    def cargar_procedimientos_policia_municipal(self):
        """Procedimientos de la Policía Municipal."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        
        # Crear dependencia si no existe
        dep, _ = Dependencia.objects.get_or_create(
            nombre_corto='PM',
            defaults={
                'nombre_completo': 'Policía Municipal',
                'descripcion': 'Dependencia responsable del resguardo y protección de bienes municipales, apoyo en eventos públicos y colaboración con el orden público.',
                'base_legal': 'Código Municipal Art. 79',
                'funciones_principales': '''- Planificar, organizar, dirigir y controlar el trabajo de la Policía Municipal
- Asegurar el cuidado de bienes municipales y el orden público
- Velar por el ornato y tranquilidad en mercados, parques, plazas y espacios públicos
- Colaborar con PNC en prevención (sin funciones de investigación criminal)
- Brindar seguridad en actividades públicas municipales
- Velar por cumplimiento de ordenanzas y reglamentos municipales'''
            }
        )
        
        # PM-001: Apoyo en control de eventos públicos
        self.get_or_create_articulo({
            'titulo': 'Apoyo en Control de Eventos Públicos',
            'slug': 'pm-control-eventos-publicos',
            'codigo': 'PM-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para garantizar la seguridad, el orden y la convivencia durante eventos públicos en la jurisdicción municipal.',
            'objetivo': 'Garantizar la seguridad, el orden y la convivencia durante eventos públicos mediante planificación, despliegue operativo y registro administrativo.',
            'alcance': 'Aplica a la Policía Municipal y a las unidades municipales que coordinan eventos.',
            'normativa': '• Acuerdo Municipal de creación de la Policía Municipal\n• Reglamento de funcionamiento de la Policía Municipal',
            'documentos_adjuntos': '• Croquis operativo y minutas de coordinación\n• Informe de incidente (si aplica)\n• Oficio de derivación (si aplica)\n• Informe final de cumplimiento',
            'tiempo_lectura': 8,
        }, pasos=[
            {'numero': 1, 'responsable': 'Dependencia municipal solicitante', 'actividad': 'Recepción y registro del plan de evento en sistema de trámites.', 'control_interno': 'Oficio o solicitud recibida con registro'},
            {'numero': 2, 'responsable': 'Jefe de Policía Municipal', 'actividad': 'Evaluación de riesgos y definición de puntos críticos en conjunto con coordinador del evento.', 'control_interno': 'Croquis operativo y necesidades de recursos'},
            {'numero': 3, 'responsable': 'Jefe de Policía Municipal', 'actividad': 'Aprobación de cobertura y asignación de personal según turnos.', 'control_interno': 'Listado de asignación de agentes firmado y notificado; cuadro de turnos'},
            {'numero': 4, 'responsable': 'Jefe de Policía Municipal', 'actividad': 'Coordinación previa con otras dependencias (PMT, Bomberos, Salud).', 'control_interno': 'Minutas firmadas; canales de comunicación establecidos'},
            {'numero': 5, 'responsable': 'Agentes asignados / Supervisores de turno', 'actividad': 'Despliegue operativo: señalización, puntos de control, gestión de flujos.', 'control_interno': 'Bitácora de servicio por agente; registro horario y evidencias fotográficas'},
            {'numero': 6, 'responsable': 'Agentes asignados', 'actividad': 'Atención y registro de incidentes menores y medidas administrativas.', 'control_interno': 'Informe de incidente inmediato; acta o amonestación si procede'},
            {'numero': 7, 'responsable': 'Jefe de Policía Municipal', 'actividad': 'Manejo de incidentes con riesgo mayor y derivación a autoridades competentes (PNC, Bomberos).', 'control_interno': 'Oficio de derivación y registro de coordinación según competencia'},
            {'numero': 8, 'responsable': 'Jefe de Policía Municipal / Coordinador de evento', 'actividad': 'Revisión post-evento y evaluación operativa. Archivo del expediente.', 'control_interno': 'Informe final de cumplimiento y control de archivo'},
        ])
        
        self.stdout.write(f'  ✓ Policía Municipal: procedimientos cargados')

    # =========================================================================
    # POLICÍA MUNICIPAL DE TRÁNSITO (PMT)
    # =========================================================================
    def cargar_procedimientos_pmt(self):
        """Procedimientos de la Policía Municipal de Tránsito."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        
        # Crear dependencia si no existe
        dep, _ = Dependencia.objects.get_or_create(
            nombre_corto='PMT',
            defaults={
                'nombre_completo': 'Policía Municipal de Tránsito',
                'descripcion': 'Dependencia responsable de organizar, asegurar y vigilar el cumplimiento de la legislación de tránsito vehicular y peatonal en el municipio.',
                'base_legal': 'Ley de Tránsito Dto. 132-96, Reglamento de Tránsito AG 273-98 Art. 5',
                'funciones_principales': '''- Planificar, dirigir, administrar y controlar el tránsito en el municipio
- Diseñar, colocar, habilitar y mantener señales de tránsito y semáforos
- Aplicar sanciones previstas en ley y ordenanzas municipales
- Diseñar y coordinar planes de educación y seguridad vial
- Administrar terminales de transporte público
- Realizar estudios de mejoras viales y ordenamiento de vías
- Coordinar con JAM la imposición de multas administrativas
- Llevar registro de boletas de remisión y analizar incidencias
- Proponer e implementar soluciones viales'''
            }
        )
        
        # PMT-001: Regulación del tránsito en eventos especiales
        self.get_or_create_articulo({
            'titulo': 'Regulación del Tránsito en Eventos Especiales',
            'slug': 'pmt-regulacion-transito-eventos',
            'codigo': 'PMT-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para ordenar el tránsito vehicular y peatonal durante actividades públicas que afecten la circulación normal en el municipio.',
            'objetivo': 'Ordenar el tránsito vehicular y peatonal durante actividades públicas que afecten la circulación normal en el municipio.',
            'alcance': 'Aplica para todo personal de PMT del municipio: agentes, personal administrativo y jefaturas de todo nivel.',
            'normativa': '• Código Municipal (Dto. 12-2002)\n• Ley de Tránsito (Dto. 132-96)\n• Reglamento de la Ley de Tránsito (AG 273-98)\n• Acuerdo y Reglamento de creación de PMT',
            'documentos_adjuntos': '• Croquis o mapa de intervención aprobado\n• Listado de asignación de agentes firmado\n• Informe de cumplimiento',
            'tiempo_lectura': 6,
        }, pasos=[
            {'numero': 1, 'responsable': 'Jefe de PMT', 'actividad': 'Recibir solicitud de apoyo por evento (municipal o externo). Registrar en sistema.', 'control_interno': 'Registro de la solicitud debidamente firmada y sellada'},
            {'numero': 2, 'responsable': 'Jefe de PMT y Técnico de Planificación Vial', 'actividad': 'Evaluar impacto vial y definir puntos de control según rutas afectadas.', 'control_interno': 'Croquis de intervención aprobado'},
            {'numero': 3, 'responsable': 'Jefe de PMT', 'actividad': 'Asignar agentes y horarios de cobertura según necesidades del evento.', 'control_interno': 'Listado de asignación de agentes firmado y notificado al personal operativo'},
            {'numero': 4, 'responsable': 'Agentes PMT', 'actividad': 'Ejecutar regulación en campo: desvíos, señalización temporal, apoyo a peatones.', 'control_interno': 'Bitácora de servicio por agente'},
            {'numero': 5, 'responsable': 'Agentes PMT', 'actividad': 'Registrar incidentes o anomalías durante el operativo.', 'control_interno': 'Informe de servicio diario'},
            {'numero': 6, 'responsable': 'Jefe de PMT', 'actividad': 'Evaluar la ejecución del operativo y archivar expediente completo.', 'control_interno': 'Informe de cumplimiento archivado'},
        ])
        
        self.stdout.write(f'  ✓ PMT: procedimientos cargados')

    def cargar_procedimientos_catastro(self):
        """Procedimientos de Catastro/Ordenamiento Territorial."""
        seccion = Seccion.objects.get(nombre='Procedimientos')
        dep = Dependencia.objects.get(nombre_corto='Catastro')
        
        # 1. Inscripción/Actualización IUSI
        self.get_or_create_articulo({
            'titulo': 'Inscripción y Actualización Catastral para IUSI',
            'slug': 'inscripcion-actualizacion-iusi',
            'codigo': 'CAT-001',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para inscribir inmuebles nuevos o actualizar información catastral para efecto del IUSI.',
            'objetivo': 'Mantener actualizado el registro catastral municipal para una correcta determinación del IUSI.',
            'alcance': 'Aplica a Catastro/Ordenamiento Territorial. Contribuyentes: propietarios de inmuebles.',
            'normativa': '• Ley del IUSI (Dto. 15-98)\n• Ley de Catastro (Dto. 41-2005)\n• Código Municipal',
            'documentos_adjuntos': '• Solicitud\n• Documento de propiedad\n• Ficha catastral\n• Resolución\n• Boleta IUSI',
            'tiempo_lectura': 8,
            'destacado': True,
        }, pasos=[
            {'numero': 1, 'responsable': 'Propietario', 'actividad': 'Presenta solicitud con: formulario, copia de escritura, DPI, croquis de ubicación.', 'control_interno': 'Solicitud con documentos'},
            {'numero': 2, 'responsable': 'Recepción Catastro', 'actividad': 'Verifica documentación y asigna número de expediente.', 'control_interno': 'Boleta de recepción'},
            {'numero': 3, 'responsable': 'Técnico Catastral', 'actividad': 'Verifica información en sistema y determina si requiere visita de campo.', 'control_interno': 'Verificación en sistema'},
            {'numero': 4, 'responsable': 'Técnico Catastral', 'actividad': 'Programa y realiza visita de campo para medición y valuación.', 'control_interno': 'Informe de campo con fotos'},
            {'numero': 5, 'responsable': 'Técnico Catastral', 'actividad': 'Elabora ficha catastral con: ubicación, medidas, construcciones, valor.', 'control_interno': 'Ficha catastral'},
            {'numero': 6, 'responsable': 'Técnico Catastral', 'actividad': 'Calcula valor imponible según tablas de valores vigentes.', 'control_interno': 'Cálculo documentado'},
            {'numero': 7, 'responsable': 'Técnico Catastral', 'actividad': 'Elabora informe técnico con recomendación.', 'control_interno': 'Informe técnico firmado'},
            {'numero': 8, 'responsable': 'Jefatura Catastro', 'actividad': 'Revisa y emite resolución de inscripción/actualización.', 'control_interno': 'Resolución firmada'},
            {'numero': 9, 'responsable': 'Catastro', 'actividad': 'Notifica al propietario la resolución y valor determinado.', 'control_interno': 'Notificación con acuse'},
            {'numero': 10, 'responsable': 'Catastro', 'actividad': 'Registra en base de datos catastral y genera boleta IUSI.', 'control_interno': 'Registro actualizado'},
        ])
        
        # 2. Emisión de constancias y solvencias
        self.get_or_create_articulo({
            'titulo': 'Emisión de Solvencia de IUSI',
            'slug': 'emision-solvencia-iusi',
            'codigo': 'CAT-002',
            'tipo': 'procedimiento',
            'seccion': seccion,
            'dependencia': dep,
            'resumen': 'Procedimiento para emitir constancias de solvencia del IUSI a propietarios de inmuebles.',
            'objetivo': 'Certificar que un inmueble está al día en el pago del IUSI para trámites legales o municipales.',
            'alcance': 'Aplica a Catastro y Tesorería. Solicitantes: propietarios.',
            'normativa': '• Ley del IUSI\n• Código Municipal',
            'documentos_adjuntos': '• Solicitud\n• Boleta de pago\n• Constancia de solvencia',
            'tiempo_lectura': 4,
        }, pasos=[
            {'numero': 1, 'responsable': 'Propietario', 'actividad': 'Solicita solvencia presentando datos del inmueble (matrícula fiscal o dirección).', 'control_interno': 'Solicitud verbal o escrita'},
            {'numero': 2, 'responsable': 'Catastro', 'actividad': 'Consulta en sistema el estado de cuenta del inmueble.', 'control_interno': 'Consulta en Servicios GL'},
            {'numero': 3, 'responsable': 'Catastro', 'actividad': 'Si tiene saldo pendiente, informa monto y genera orden de pago.', 'control_interno': 'Orden de pago'},
            {'numero': 4, 'responsable': 'Tesorería', 'actividad': 'Recibe pago del saldo pendiente (si aplica).', 'control_interno': 'Recibo oficial'},
            {'numero': 5, 'responsable': 'Catastro', 'actividad': 'Emite constancia de solvencia con: datos del inmueble, propietario, fecha.', 'control_interno': 'Constancia numerada'},
            {'numero': 6, 'responsable': 'Jefatura Catastro', 'actividad': 'Firma y sella la constancia.', 'control_interno': 'Firma autorizada'},
            {'numero': 7, 'responsable': 'Catastro', 'actividad': 'Entrega al solicitante y registra emisión.', 'control_interno': 'Libro de constancias'},
        ])
        
        self.stdout.write(f'  ✓ Catastro: procedimientos cargados')

    # =========================================================================
    # ARTÍCULOS TEMÁTICOS
    # =========================================================================
    
    def cargar_articulos_presupuesto(self):
        """Artículos sobre presupuesto municipal."""
        seccion = Seccion.objects.get(nombre='Recursos')
        
        self.get_or_create_articulo({
            'titulo': 'Guía del Ciclo Presupuestario Municipal',
            'slug': 'guia-ciclo-presupuestario',
            'codigo': 'PRE-001',
            'tipo': 'fundamento',
            'seccion': seccion,
            'resumen': 'Descripción completa de las etapas del proceso presupuestario municipal: planificación, formulación, aprobación, ejecución, evaluación y liquidación.',
            'contenido': '''# El Ciclo Presupuestario Municipal

## ¿Qué es el presupuesto municipal?

El presupuesto municipal es el instrumento de gestión que expresa en términos financieros las políticas, planes y programas de la municipalidad para un ejercicio fiscal (1 año).

## Etapas del Ciclo Presupuestario

### 1. Planificación (Marzo - Julio)
- DMP coordina la priorización de proyectos con COMUDE
- Se vincula con PDM-OT, PEI, POM
- El COMUDE prioriza necesidades comunitarias

### 2. Formulación (Agosto - Septiembre)
- DAFIM emite lineamientos y techos presupuestarios
- Dependencias elaboran sus POA y requerimientos
- DAFIM consolida el anteproyecto de presupuesto

### 3. Presentación (Primera semana de Octubre)
- DAFIM presenta el proyecto al Concejo Municipal
- Se incluye memoria de cálculo y justificaciones

### 4. Aprobación (Antes del 15 de Diciembre)
- El Concejo analiza y discute el proyecto
- Se aprueba mediante acuerdo municipal
- Se publica para conocimiento ciudadano

### 5. Ejecución (Año fiscal)
- DAFIM ejecuta ingresos y egresos según presupuesto
- Se registra en SICOIN-GL
- Modificaciones requieren acuerdo del Concejo

### 6. Evaluación (Cada 4 meses)
- DAFIM elabora informes de ejecución presupuestaria
- Se compara lo programado vs ejecutado
- Se identifican desviaciones y causas

### 7. Liquidación (Enero - Febrero siguiente)
- DAFIM cierra el ejercicio fiscal
- Elabora estados financieros finales
- Remite información a CGC

## Composición del Presupuesto

### Ingresos
- **Tributarios:** IUSI, arbitrios, tasas
- **No tributarios:** multas, rentas, intereses
- **Transferencias:** Constitucional (10%), IVA-PAZ, circulación, petróleo
- **Otros:** préstamos, donaciones

### Egresos
- **Funcionamiento:** salarios, servicios, materiales
- **Inversión:** obras, proyectos, equipamiento
- **Deuda:** amortización e intereses

## Marco Legal
- Código Municipal (Arts. 131-133)
- Ley Orgánica del Presupuesto (Dto. 101-97)
- Manual MAFIM
''',
            'tiempo_lectura': 12,
        })
        
        self.stdout.write(f'  ✓ Artículos de Presupuesto: cargados')

    def cargar_articulos_planificacion(self):
        """Artículos sobre planificación municipal."""
        seccion = Seccion.objects.get(nombre='Recursos')
        
        self.get_or_create_articulo({
            'titulo': 'Instrumentos de Planificación Municipal',
            'slug': 'instrumentos-planificacion-municipal',
            'codigo': 'PLA-001',
            'tipo': 'fundamento',
            'seccion': seccion,
            'resumen': 'Descripción de los instrumentos de planificación municipal: PDM-OT, PEI, POM, POA y su articulación.',
            'contenido': '''# Instrumentos de Planificación Municipal

## Sistema de Planificación

La planificación municipal se organiza en cascada, desde la visión de largo plazo hasta la operación anual:

### PDM-OT: Plan de Desarrollo Municipal y Ordenamiento Territorial
- **Horizonte:** 20 años
- **Contenido:** Visión de desarrollo, modelo territorial, ejes estratégicos
- **Elaboración:** Con metodología SEGEPLAN y participación del COMUDE
- **Actualización:** Cada 5 años o por cambios significativos

### PEI: Plan Estratégico Institucional
- **Horizonte:** 5 años (período de gobierno)
- **Contenido:** Misión, visión, objetivos estratégicos, ejes de trabajo
- **Responsable:** Alcaldía con apoyo de DMP
- **Vinculación:** Operativiza el PDM-OT

### POM: Plan Operativo Multianual
- **Horizonte:** 5 años
- **Contenido:** Metas multianuales, programas, proyectos priorizados
- **Responsable:** DMP con DAFIM
- **Vinculación:** Conecta PEI con presupuesto

### POA: Plan Operativo Anual
- **Horizonte:** 1 año (ejercicio fiscal)
- **Contenido:** Metas anuales, actividades, responsables, presupuesto
- **Responsable:** Cada dependencia con coordinación de DMP
- **Vinculación:** Base del presupuesto

## Articulación de Instrumentos

```
PDM-OT (20 años) - Visión territorial
    ↓
PEI (5 años) - Estrategia institucional
    ↓
POM (5 años) - Programación multianual
    ↓
POA (1 año) - Operación anual → PRESUPUESTO
```

## Marco Legal
- Código Municipal
- Ley de Consejos de Desarrollo
- Normas SEGEPLAN/SNIP
''',
            'tiempo_lectura': 10,
        })
        
        self.stdout.write(f'  ✓ Artículos de Planificación: cargados')

    def cargar_articulos_consejos_desarrollo(self):
        """Artículos sobre el Sistema de Consejos de Desarrollo."""
        seccion = Seccion.objects.get(nombre='Recursos')
        
        self.get_or_create_articulo({
            'titulo': 'Sistema de Consejos de Desarrollo Urbano y Rural',
            'slug': 'sistema-consejos-desarrollo',
            'codigo': 'CON-001',
            'tipo': 'fundamento',
            'seccion': seccion,
            'resumen': 'Estructura y funcionamiento del Sistema de Consejos de Desarrollo: COCODE, COMUDE, CODEDE, CONADUR.',
            'contenido': '''# Sistema de Consejos de Desarrollo

## ¿Qué es el Sistema de Consejos?

Es el mecanismo de participación ciudadana para la planificación democrática del desarrollo, establecido por la Ley de Consejos de Desarrollo Urbano y Rural (Dto. 11-2002).

## Estructura del Sistema

### CONADUR - Consejo Nacional
- **Nivel:** Nacional
- **Preside:** Presidente de la República
- **Integración:** Representantes de todos los sectores
- **Función:** Políticas nacionales de desarrollo

### CODEDE - Consejo Departamental
- **Nivel:** Departamental
- **Preside:** Gobernador departamental
- **Integración:** Alcaldes, representantes de COMUDES, instituciones
- **Función:** Planificación y priorización departamental

### COMUDE - Consejo Municipal
- **Nivel:** Municipal
- **Preside:** Alcalde Municipal
- **Integración:**
  - Síndicos y Concejales
  - Representantes de COCODES
  - Representantes de entidades públicas con presencia local
  - Representantes de entidades civiles (según reglamento)
- **Función:** Priorizar proyectos, dar seguimiento al desarrollo municipal

### COCODE - Consejo Comunitario
- **Nivel:** Comunitario
- **Preside:** Coordinador electo
- **Integración:** Órgano de coordinación elegido por asamblea comunitaria
- **Función:** Representar a la comunidad, identificar necesidades, proponer proyectos

## Funciones Principales del COMUDE

1. Promover y facilitar la organización de COCODES
2. Promover políticas, programas y proyectos de desarrollo
3. Proponer priorización de proyectos al presupuesto municipal
4. Dar seguimiento a la ejecución del PDM-OT
5. Evaluar el cumplimiento de metas de desarrollo
6. Proponer medidas correctivas

## Sesiones del COMUDE

- **Ordinarias:** Mensualmente (mínimo)
- **Extraordinarias:** Cuando sea necesario
- **Quórum:** Según reglamento interno
- **Actas:** Libro autorizado por Secretaría Municipal

## Marco Legal
- Ley de Consejos de Desarrollo (Dto. 11-2002)
- Reglamento de la Ley (Acuerdo Gubernativo 461-2002)
- Código Municipal
''',
            'tiempo_lectura': 10,
        })
        
        self.stdout.write(f'  ✓ Artículos de Consejos de Desarrollo: cargados')

    # =========================================================================
    # PUESTOS MUNICIPALES - Descripciones completas de ~40 puestos
    # =========================================================================
    def cargar_puestos_municipales(self):
        """Cargar descripciones de puestos del Manual de Puestos INFOM."""
        self.stdout.write('  📋 Cargando puestos municipales...')
        
        try:
            seccion = Seccion.objects.get(nombre='Fundamentos')
        except Seccion.DoesNotExist:
            seccion, _ = Seccion.objects.get_or_create(
                nombre='Fundamentos',
                defaults={'descripcion': 'Marco legal, organizacional y conceptual', 'orden': 1}
            )
        
        puestos_data = [
            # --- NIVEL DIRECTIVO ---
            {
                'titulo': 'Alcalde/sa Municipal - Funciones y Atribuciones',
                'slug': 'puesto-alcalde-municipal',
                'codigo': 'PUE-001',
                'resumen': 'Máxima autoridad ejecutiva del gobierno municipal. Electo popularmente por período de 4 años. Preside el Concejo Municipal y el COMUDE.',
                'contenido': '''# Alcalde/sa Municipal

## Naturaleza del Cargo
Autoridad ejecutiva electa por voto popular para un período de 4 años. Representa legalmente a la municipalidad y es el jefe superior de todas las dependencias y personal municipal.

## Atribuciones Principales (Código Municipal Art. 53)

### Representación y Dirección
- Representar a la municipalidad y al municipio
- Presidir las sesiones del Concejo Municipal
- Presidir el Consejo Municipal de Desarrollo (COMUDE)
- Velar por el cumplimiento del Código Municipal y ordenanzas

### Administración Municipal
- Dirigir la administración municipal
- Nombrar y remover empleados y funcionarios (excepto los que nombra el Concejo)
- Ordenar los pagos que correspondan conforme al presupuesto
- Autorizar los libros de actas, inventarios y de contabilidad

### Relaciones Institucionales  
- Presentar al Concejo el proyecto de presupuesto anual
- Remitir al Concejo los proyectos de ordenanzas y reglamentos
- Informar al Concejo sobre el estado de la administración
- Someter a aprobación del Concejo convenios y contratos

### Control y Fiscalización
- Velar por la correcta recaudación de ingresos
- Supervisar la ejecución del presupuesto
- Rendir cuentas ante la ciudadanía
- Atender audiencias públicas

## Requisitos
- Guatemalteco de origen
- Vecino del municipio
- Estar en ejercicio de derechos ciudadanos
- Saber leer y escribir

## Período
4 años, con posibilidad de reelección.

## Relación de Autoridad
- **Reporta a:** Concejo Municipal (como órgano colegiado superior)
- **Supervisa a:** Todas las direcciones y dependencias municipales
''',
            },
            {
                'titulo': 'Secretario/a Municipal - Funciones y Perfil',
                'slug': 'puesto-secretario-municipal',
                'codigo': 'PUE-002',
                'resumen': 'Funcionario nombrado por el Concejo Municipal responsable de la fe pública municipal, actas del Concejo y certificaciones oficiales.',
                'contenido': '''# Secretario/a Municipal

## Naturaleza del Puesto
Puesto de confianza nombrado por el Concejo Municipal. Es el fedatario municipal, responsable de las actas del Concejo y de dar fe de los actos administrativos.

## Funciones Principales (Código Municipal Art. 84)

### Documentación Oficial
- Elaborar las actas de las sesiones del Concejo Municipal
- Certificar las resoluciones, actas y acuerdos del Concejo
- Custodiar y conservar el archivo del Concejo
- Llevar el libro de actas debidamente autorizado

### Trámites Administrativos
- Programar y convocar a las sesiones del Concejo
- Preparar la agenda de puntos a tratar
- Recopilar documentos de soporte para cada punto
- Dar lectura a documentos y correspondencia

### Comunicación
- Notificar las resoluciones del Concejo a las dependencias
- Atender la correspondencia oficial del Concejo
- Distribuir copias de acuerdos a quienes corresponda

## Perfil Requerido

### Formación Académica
- Título universitario en Ciencias Jurídicas y Sociales, Administración o carrera afín
- Conocimiento de derecho municipal

### Experiencia
- Mínimo 3 años en puestos similares o en el sector público

### Competencias
- Redacción impecable
- Conocimiento del marco legal municipal
- Confidencialidad y discreción
- Organización y método
- Manejo de archivo documental

## Relación de Autoridad
- **Nombrado por:** Concejo Municipal
- **Reporta a:** Concejo Municipal y Alcalde
''',
            },
            {
                'titulo': 'Director/a DAFIM - Funciones y Perfil',
                'slug': 'puesto-director-dafim',
                'codigo': 'PUE-003',
                'resumen': 'Responsable de la gestión financiera municipal integral: presupuesto, contabilidad, tesorería, tributación y endeudamiento.',
                'contenido': '''# Director/a de Administración Financiera Integrada Municipal (DAFIM)

## Naturaleza del Puesto
Puesto de nivel directivo responsable de la gestión financiera integral de la municipalidad. Cuentadante ante la CGC.

## Base Legal
Código Municipal Art. 97 y 98

## Funciones Principales

### Planificación Financiera
- Proponer política presupuestaria municipal
- Coordinar la formulación del presupuesto de ingresos y egresos
- Elaborar proyecciones financieras de corto y mediano plazo
- Asesorar al Alcalde y Concejo en materia financiera

### Gestión Presupuestaria
- Dirigir la ejecución del presupuesto aprobado
- Programar el flujo de ingresos y egresos
- Autorizar transferencias presupuestarias según delegación
- Evaluar cuatrimestralmente la ejecución presupuestaria

### Control Financiero
- Supervisar el registro contable en SICOIN-GL
- Verificar la legalidad de los pagos
- Mantener actualizado el registro de contribuyentes
- Administrar la deuda pública municipal
- Rendir cuentas a CGC

### Recaudación
- Dirigir la gestión de cobro de arbitrios, tasas y contribuciones
- Implementar estrategias de reducción de mora
- Coordinar campañas de cultura tributaria

## Perfil Requerido

### Formación
- Licenciatura en Contaduría Pública, Administración, Economía o afín
- Deseable maestría en finanzas públicas

### Experiencia
- 5 años en administración financiera
- 3 años en puestos de dirección
- Conocimiento de SICOIN-GL y normativa financiera gubernamental

### Competencias
- Liderazgo y gestión de equipos
- Análisis financiero
- Conocimiento del marco legal financiero
- Integridad y transparencia
- Capacidad de planificación

## Relación de Autoridad
- **Reporta a:** Alcalde Municipal
- **Supervisa:** Jefes de Presupuesto, Contabilidad, Tesorería
- **Cuentadante:** Sí, ante CGC
''',
            },
            {
                'titulo': 'Director/a DMP - Funciones y Perfil',
                'slug': 'puesto-director-dmp',
                'codigo': 'PUE-004',
                'resumen': 'Responsable de la planificación del desarrollo municipal, ordenamiento territorial, proyectos de inversión y licencias de construcción.',
                'contenido': '''# Director/a de la Dirección Municipal de Planificación (DMP)

## Naturaleza del Puesto
Puesto de nivel directivo técnico responsable de la planificación integral del municipio y la gestión de proyectos.

## Base Legal
Código Municipal Art. 95 y 96

## Funciones Principales

### Planificación del Desarrollo
- Elaborar y actualizar el PDM-OT
- Formular el PEI, POM y POA institucional
- Coordinar la planificación participativa con el COMUDE
- Alinear planes municipales con prioridades nacionales

### Ordenamiento Territorial
- Administrar el Plan de Ordenamiento Territorial (POT)
- Elaborar reglamentos de construcción y uso de suelo
- Verificar cumplimiento de normativa urbanística
- Proponer zonificación del territorio municipal

### Gestión de Proyectos
- Mantener el Banco Municipal de Proyectos
- Formular perfiles y estudios de preinversión
- Registrar proyectos en el SNIP
- Gestionar financiamiento para proyectos priorizados
- Dar seguimiento a la ejecución de proyectos

### Licencias y Autorizaciones
- Otorgar licencias de construcción
- Emitir dictámenes técnicos
- Verificar cumplimiento de NRD de CONRED
- Supervisar obras autorizadas

## Perfil Requerido

### Formación
- Licenciatura en Arquitectura, Ingeniería Civil, Planificación Urbana o afín
- Deseable maestría en desarrollo territorial o planificación

### Experiencia
- 5 años en planificación territorial o gestión de proyectos
- Conocimiento de metodología SNIP y SEGEPLAN

### Competencias
- Visión estratégica
- Análisis territorial
- Gestión de proyectos
- Coordinación interinstitucional
- Manejo de SIG (deseable)

## Relación de Autoridad
- **Reporta a:** Alcalde Municipal
- **Supervisa:** Técnicos de planificación, catastro, licencias
- **Coordina con:** COMUDE, SEGEPLAN, ministerios sectoriales
''',
            },
            {
                'titulo': 'Directora DMM - Funciones y Perfil',
                'slug': 'puesto-directora-dmm',
                'codigo': 'PUE-005',
                'resumen': 'Responsable de promover la equidad de género, atender a mujeres víctimas de violencia y coordinar programas de desarrollo integral de las mujeres.',
                'contenido': '''# Directora de la Dirección Municipal de la Mujer (DMM)

## Naturaleza del Puesto
Puesto de nivel directivo responsable de la promoción y desarrollo integral de las mujeres en el municipio.

## Base Legal
Código Municipal Art. 96 bis

## Funciones Principales

### Políticas de Género
- Implementar la PNPDIM a nivel municipal
- Elaborar y ejecutar el Plan de Equidad de Oportunidades (PEO)
- Transversalizar el enfoque de género en las políticas municipales
- Asesorar al Concejo en temas de equidad de género

### Atención a Mujeres
- Brindar orientación y acompañamiento a mujeres víctimas de violencia
- Coordinar rutas de atención con instituciones (MP, PGN, MSPAS)
- Gestionar servicios de apoyo psicológico, legal y social
- Mantener registro de casos atendidos

### Participación Ciudadana
- Promover la participación de mujeres en espacios de decisión
- Coordinar la elección de representantes al COMUDE
- Fortalecer organizaciones de mujeres
- Facilitar procesos de formación y capacitación

### Programas Sociales
- Diseñar y ejecutar programas de empoderamiento económico
- Coordinar programas de capacitación técnica
- Gestionar proyectos productivos para mujeres
- Promover acceso a crédito y mercados

## Perfil Requerido

### Formación
- Licenciatura en Trabajo Social, Psicología, Sociología o afín
- Formación en estudios de género
- Deseable diplomado en derechos humanos de las mujeres

### Experiencia
- 3 años de trabajo con mujeres o en temas de género
- Experiencia en gestión de proyectos sociales

### Competencias
- Sensibilidad de género
- Capacidad de escucha y empatía
- Coordinación interinstitucional
- Manejo de conflictos
- Liderazgo

## Relación de Autoridad
- **Reporta a:** Alcalde Municipal
- **Supervisa:** Técnicas de la DMM
- **Coordina con:** SEPREM, organizaciones de mujeres, COMUDE
''',
            },
            {
                'titulo': 'Auditor/a Interno - Funciones y Perfil',
                'slug': 'puesto-auditor-interno',
                'codigo': 'PUE-006',
                'resumen': 'Responsable de evaluar el control interno, realizar auditorías y dar seguimiento a hallazgos de CGC para mejorar la gestión municipal.',
                'contenido': '''# Auditor/a Interno (Jefe/a de UDAI)

## Naturaleza del Puesto
Puesto de nivel directivo que ejerce control interno independiente. Evalúa y fortalece los procesos de control, riesgo y gobernanza institucional.

## Base Legal
- Código Municipal Art. 88 y 137
- Ley Orgánica de CGC (Dto. 31-2002)
- NAIGUB 2021 de CGC

## Funciones Principales

### Planificación de Auditoría
- Elaborar el Plan Anual de Auditoría basado en riesgos
- Definir auditorías a realizar según áreas críticas
- Presentar el plan a la autoridad superior para aprobación

### Ejecución de Auditorías
- Realizar auditorías financieras, de cumplimiento y de gestión
- Aplicar las NAIGUB en todas las auditorías
- Documentar hallazgos con evidencia suficiente
- Comunicar resultados a las dependencias auditadas

### Seguimiento a CGC
- Dar seguimiento a hallazgos de auditorías de CGC
- Coordinar con dependencias los planes de acción correctiva
- Verificar cumplimiento de recomendaciones
- Informar a CGC sobre avances

### Control Interno
- Evaluar el sistema de control interno institucional
- Identificar riesgos y proponer controles
- Asesorar a dependencias en mejora de procesos
- Promover cultura de control y transparencia

## Perfil Requerido

### Formación
- Licenciatura en Contaduría Pública y Auditoría
- Maestría en Auditoría (deseable)
- Certificaciones en auditoría (deseable)

### Experiencia
- 5 años en auditoría gubernamental o privada
- Conocimiento de NAIGUB y normativa de CGC

### Competencias
- Independencia y objetividad
- Análisis e investigación
- Integridad y ética profesional
- Capacidad de comunicación escrita
- Conocimiento del sector público

## Relación de Autoridad
- **Reporta a:** Alcalde y Concejo Municipal
- **Independiente de:** Dependencias auditadas
- **Coordina con:** CGC
''',
            },
            {
                'titulo': 'Juez de Asuntos Municipales - Funciones y Perfil',
                'slug': 'puesto-juez-asuntos-municipales',
                'codigo': 'PUE-007',
                'resumen': 'Funcionario que conoce y resuelve faltas a ordenanzas municipales, imponiendo sanciones administrativas conforme al debido proceso.',
                'contenido': '''# Juez de Asuntos Municipales

## Naturaleza del Puesto
Funcionario con potestad jurisdiccional administrativa para conocer y resolver faltas e infracciones a ordenanzas y reglamentos municipales.

## Base Legal
Código Municipal Arts. 161 al 168

## Funciones Principales

### Jurisdicción
- Conocer denuncias por faltas a ordenanzas municipales
- Sustanciar procedimientos administrativos sancionatorios
- Dictar resoluciones fundadas en derecho
- Imponer sanciones: multas, clausuras, decomisos

### Debido Proceso
- Garantizar el derecho de defensa del denunciado
- Celebrar audiencias de descargos
- Recibir y valorar pruebas
- Fundamentar legal y fácticamente las resoluciones

### Ejecución
- Ordenar la ejecución de sanciones impuestas
- Coordinar con Policía Municipal para cumplimiento
- Certificar resoluciones firmes
- Remitir a Tesorería para cobro de multas

### Asesoría
- Asesorar al Concejo en elaboración de ordenanzas
- Proponer reformas a reglamentos
- Elaborar estadísticas de casos atendidos

## Perfil Requerido

### Formación
- Licenciatura en Ciencias Jurídicas y Sociales
- Abogado y Notario colegiado activo

### Experiencia
- 3 años de ejercicio profesional
- Conocimiento de derecho administrativo y municipal

### Competencias
- Imparcialidad y objetividad
- Criterio jurídico
- Capacidad de resolución
- Conocimiento del marco legal municipal
- Ética profesional

## Relación de Autoridad
- **Nombrado por:** Concejo Municipal
- **Reporta a:** Concejo Municipal (administrativamente)
- **Independencia:** Funcional en sus resoluciones
''',
            },
            {
                'titulo': 'Jefe/a de Recursos Humanos - Funciones y Perfil',
                'slug': 'puesto-jefe-recursos-humanos',
                'codigo': 'PUE-008',
                'resumen': 'Responsable de la gestión del talento humano: selección, contratación, capacitación, nóminas, evaluación del desempeño y régimen disciplinario.',
                'contenido': '''# Jefe/a de Recursos Humanos

## Naturaleza del Puesto
Puesto de nivel de jefatura responsable de la administración integral del recurso humano municipal.

## Base Legal
Código Municipal y Ley de Servicio Municipal

## Funciones Principales

### Reclutamiento y Selección
- Coordinar procesos de selección de personal
- Verificar cumplimiento de perfiles de puestos
- Administrar evaluaciones y entrevistas
- Conformar expedientes de candidatos

### Administración de Personal
- Gestionar contratos y nombramientos
- Mantener expedientes laborales actualizados
- Controlar asistencia y puntualidad
- Gestionar vacaciones, permisos y licencias

### Nóminas y Prestaciones
- Coordinar elaboración de nóminas mensuales
- Gestionar pagos de prestaciones laborales
- Administrar aportes a IGSS y PPEM
- Controlar deducciones legales

### Desarrollo del Talento
- Diseñar planes de capacitación
- Coordinar evaluaciones de desempeño
- Proponer planes de carrera
- Gestionar clima laboral

### Régimen Disciplinario
- Sustanciar procedimientos disciplinarios
- Asesorar a jefaturas en temas laborales
- Aplicar el reglamento interno de trabajo

## Perfil Requerido

### Formación
- Licenciatura en Administración, Psicología Industrial o afín
- Conocimiento de legislación laboral

### Experiencia
- 3 años en gestión de recursos humanos
- Experiencia en elaboración de nóminas

### Competencias
- Manejo de personal
- Confidencialidad
- Conocimiento legal laboral
- Resolución de conflictos
- Organización

## Relación de Autoridad
- **Reporta a:** Alcalde o Gerente Municipal
- **Supervisa:** Asistentes de RRHH
''',
            },
            {
                'titulo': 'Jefe/a de Unidad de Acceso a Información Pública',
                'slug': 'puesto-jefe-uaip',
                'codigo': 'PUE-009',
                'resumen': 'Responsable de garantizar el derecho de acceso a la información pública, atender solicitudes y publicar información de oficio según LAIP.',
                'contenido': '''# Jefe/a de Unidad de Acceso a la Información Pública (UAIP)

## Naturaleza del Puesto
Puesto de nivel de jefatura responsable de garantizar el cumplimiento de la Ley de Acceso a la Información Pública.

## Base Legal
Ley de Acceso a la Información Pública (Dto. 57-2008)

## Funciones Principales

### Atención de Solicitudes
- Recibir y tramitar solicitudes de información
- Coordinar con unidades poseedoras de información
- Resolver solicitudes en plazo legal (10 días)
- Notificar resoluciones a solicitantes

### Información de Oficio
- Mantener actualizada la información de oficio (Art. 10 LAIP)
- Publicar en portal web municipal
- Coordinar con dependencias generadoras de información
- Mantener tablero de información pública

### Clasificación de Información
- Identificar información confidencial
- Proponer información reservada (con justificación)
- Mantener índice de información clasificada

### Capacitación
- Sensibilizar a personal sobre obligaciones de transparencia
- Capacitar a encargados de información en dependencias
- Promover cultura de transparencia

## Perfil Requerido

### Formación
- Licenciatura en Ciencias de la Comunicación, Administración, Derecho o afín
- Conocimiento de LAIP y normativa de transparencia

### Experiencia
- 2 años en gestión de información o transparencia
- Experiencia en atención al público

### Competencias
- Atención al ciudadano
- Organización de información
- Comunicación efectiva
- Conocimiento de TICs
- Proactividad

## Relación de Autoridad
- **Reporta a:** Alcalde Municipal
- **Coordina con:** Todas las dependencias (como poseedoras de información)
''',
            },
            {
                'titulo': 'Tesorero/a Municipal - Funciones y Perfil',
                'slug': 'puesto-tesorero-municipal',
                'codigo': 'PUE-010',
                'resumen': 'Responsable de la gestión de tesorería: cobros, pagos, custodia de fondos, cuentas bancarias y liquidez institucional.',
                'contenido': '''# Tesorero/a Municipal

## Naturaleza del Puesto
Puesto de jefatura responsable de la gestión de tesorería y custodia de fondos municipales. Cuentadante ante CGC.

## Base Legal
Código Municipal Art. 97 y 98

## Funciones Principales

### Gestión de Cobros
- Recaudar ingresos por tasas, arbitrios y contribuciones
- Supervisar receptorías y cajas
- Implementar estrategias de cobro
- Gestionar convenios de pago

### Gestión de Pagos
- Ejecutar pagos autorizados
- Emitir cheques con firmas mancomunadas
- Programar pagos según liquidez
- Verificar documentación de respaldo

### Custodia de Fondos
- Administrar cuentas bancarias municipales
- Custodiar valores y documentos
- Realizar conciliaciones bancarias
- Mantener liquidez institucional

### Control
- Realizar cortes de caja diarios
- Elaborar reportes de movimientos
- Coordinar arqueos con UDAI
- Mantener registros actualizados

## Perfil Requerido

### Formación
- Título de Perito Contador o Licenciatura en Contaduría
- Conocimiento de sistemas financieros

### Experiencia
- 3 años en manejo de fondos o tesorería
- Experiencia en sector público (deseable)

### Competencias
- Manejo de efectivo y valores
- Integridad y honradez
- Atención al detalle
- Conocimiento de SICOIN-GL y Servicios GL

## Relación de Autoridad
- **Reporta a:** Director DAFIM
- **Supervisa:** Cajeros, receptores
- **Cuentadante:** Sí, ante CGC
''',
            },
        ]
        
        for puesto in puestos_data:
            Articulo.objects.update_or_create(
                slug=puesto['slug'],
                defaults={
                    'titulo': puesto['titulo'],
                    'codigo': puesto['codigo'],
                    'tipo': 'guia',
                    'seccion': seccion,
                    'resumen': puesto['resumen'],
                    'contenido': puesto['contenido'],
                    'tiempo_lectura': 8,
                }
            )
        
        self.stdout.write(f'  ✓ Puestos Municipales: {len(puestos_data)} cargados')

    # =========================================================================
    # ARTÍCULOS ADICIONALES - PDM-OT, RECAUDACIÓN, CONTROL INTERNO
    # =========================================================================
    def cargar_articulos_adicionales(self):
        """Cargar artículos temáticos adicionales."""
        self.stdout.write('  📖 Cargando artículos adicionales...')
        
        seccion = Seccion.objects.get(nombre='Fundamentos')
        
        articulos = [
            {
                'titulo': 'Guía Metodológica para el PDM-OT',
                'slug': 'guia-metodologica-pdm-ot',
                'codigo': 'ART-PDM',
                'resumen': 'Metodología completa para elaborar el Plan de Desarrollo Municipal y Ordenamiento Territorial según SEGEPLAN.',
                'contenido': '''# Guía Metodológica para el PDM-OT

## ¿Qué es el PDM-OT?

El Plan de Desarrollo Municipal y Ordenamiento Territorial (PDM-OT) es el instrumento principal de planificación municipal de largo plazo (20 años). Integra la visión de desarrollo con el ordenamiento del territorio.

## Marco Legal

- **Código Municipal Art. 142:** La municipalidad está obligada a formular y ejecutar planes de ordenamiento territorial y desarrollo integral.
- **Ley de Consejos de Desarrollo:** El COMUDE participa en la priorización y seguimiento.
- **Constitución Art. 253:** Autonomía municipal para planificar.

## Fases del Proceso PDM-OT (SEGEPLAN)

### FASE 1: Generación de Condiciones
1. **Decisión política:** Compromiso del Concejo Municipal
2. **Análisis de actores:** Mapeo de stakeholders
3. **Conformación de Mesa Técnica PDM-OT:** Equipo coordinador
4. **Revisión de indicadores:** Línea base del municipio
5. **Organización actual del territorio:** Estado inicial
6. **Prediagnóstico:** Información secundaria

### FASE 2: Diagnóstico y Análisis Territorial
1. **Análisis de amenazas y vulnerabilidades:** Mapeo de riesgos
2. **Análisis del uso actual del territorio:** Usos de suelo
3. **Análisis de problemáticas y potencialidades:** FODA territorial
4. **Análisis de escenarios:** Tendencial vs deseado
5. **Modelo de Desarrollo Territorial Actual (MDTA):** Representación gráfica

### FASE 3: Planificación y Ordenamiento
1. **Visión de desarrollo:** Imagen objetivo a 20 años
2. **Organización territorial futura:** Propuesta espacial
3. **Usos futuros del territorio:** Categorías de uso
4. **Modelo de Desarrollo Territorial Futuro (MDTF):** Mapa de futuro
5. **Aprobación por Concejo Municipal:** Acuerdo oficial

### FASE 4: Gestión y Seguimiento
1. **Socialización del PDM-OT:** Difusión ciudadana
2. **Gestión interinstitucional:** Alianzas para implementación
3. **Elaboración del reglamento territorial:** Normativa
4. **Seguimiento en COMUDE:** Evaluación periódica

## Enfoques Transversales

### Equidad de Género
- Participación de mujeres en todo el proceso
- Análisis diferenciado por género
- Acciones afirmativas en la planificación

### Gestión de Riesgo
- Identificación de zonas de riesgo
- No urbanización en áreas vulnerables
- Planes de contingencia

### Enfoque Ecosistémico
- Protección de fuentes de agua
- Conservación de áreas naturales
- Servicios ecosistémicos

## Productos Esperados

1. Documento del PDM-OT
2. Mapas temáticos (uso actual, uso futuro, riesgos)
3. Reglamento de ordenamiento territorial
4. Plan de inversiones priorizadas
5. Sistema de seguimiento y evaluación

## Vigencia y Actualización

- **Vigencia:** 20 años (largo plazo)
- **Revisión:** Cada 5 años (cambio de gobierno)
- **Actualización:** Por cambios significativos en el territorio
''',
            },
            {
                'titulo': 'Manual de Recaudación Municipal',
                'slug': 'manual-recaudacion-municipal',
                'codigo': 'ART-REC',
                'resumen': 'Guía completa sobre ingresos municipales: IUSI, arbitrios, tasas, transferencias y estrategias de cobro.',
                'contenido': '''# Manual de Recaudación Municipal

## Importancia de la Recaudación

Los ingresos propios son fundamentales para la autonomía municipal. Una buena recaudación permite:
- Financiar servicios públicos de calidad
- Reducir dependencia de transferencias
- Ejecutar proyectos de desarrollo
- Mantener finanzas saludables

## Estructura de Ingresos Municipales

### 1. Ingresos Propios

#### A) Ingresos Tributarios
- **IUSI (Impuesto Único Sobre Inmuebles)**
  - Base: Valor catastral del inmueble
  - Tasas: 2‰ (hasta Q2,000), 6‰ (Q2,001-Q20,000), 9‰ (más de Q20,000)
  - Periodicidad: Trimestral o anual

- **Boleto de Ornato**
  - Pago anual obligatorio (enero-febrero)
  - Según rangos de ingresos del contribuyente
  
- **Arbitrios**
  - Creados por el Congreso a favor de municipalidades
  - Ejemplos: extracción de productos, espectáculos

#### B) Ingresos No Tributarios
- **Tasas por servicios**
  - Agua potable
  - Recolección de basura
  - Uso de instalaciones municipales
  
- **Licencias y permisos**
  - Construcción
  - Funcionamiento de negocios
  - Uso de espacios públicos

- **Rentas**
  - Arrendamiento de locales (mercados)
  - Alquiler de maquinaria
  - Rentas de bienes municipales

### 2. Transferencias

#### Situado Constitucional (Art. 257 CPRG)
- 10% de ingresos ordinarios del Estado
- Distribución: 25% partes iguales, 25% población, 25% ingreso per cápita inverso, 25% aldeas

#### IVA-PAZ
- 1.5% del IVA para municipalidades
- Para educación, salud, infraestructura

#### Impuesto Circulación de Vehículos
- Según matrículas en el municipio

#### Impuesto Petróleo
- Para mantenimiento vial

## Sistemas de Recaudación

### SICOIN-GL
Sistema de contabilidad integrada para registro de ingresos y gastos.

### Servicios GL
Sistema de gestión de contribuyentes y facturación de servicios.
- Registro de contribuyentes
- Estados de cuenta
- Facturación masiva
- Control de mora

## Estrategias de Mejora de Recaudación

### 1. Actualización Catastral
- Identificar inmuebles no registrados
- Actualizar valores catastrales
- Incorporar nuevas construcciones

### 2. Campañas de Cultura Tributaria
- Sensibilizar sobre obligaciones tributarias
- Mostrar uso de recursos en obras
- Reconocer a contribuyentes cumplidos

### 3. Facilidades de Pago
- Planes de pago para morosos
- Convenios de regularización
- Descuentos por pronto pago

### 4. Cobro Coactivo
- Procedimiento legal para deudas
- Embargo de bienes
- Certificación de adeudos

## Indicadores de Gestión

- **Tasa de morosidad:** % de contribuyentes con deuda
- **Eficiencia de recaudación:** Recaudado vs presupuestado
- **Cobertura de catastro:** Inmuebles registrados vs estimados
- **Costo de recaudación:** Gasto administrativo vs ingresos
''',
            },
            {
                'titulo': 'Sistema de Control Interno Municipal',
                'slug': 'sistema-control-interno-municipal',
                'codigo': 'ART-CTL',
                'resumen': 'Marco de control interno para municipalidades: principios, componentes, responsabilidades y mecanismos de verificación.',
                'contenido': '''# Sistema de Control Interno Municipal

## ¿Qué es el Control Interno?

Es el conjunto de políticas, normas, procedimientos y métodos que aseguran:
- Cumplimiento de normativa vigente
- Protección de recursos y bienes
- Eficiencia y eficacia operativa
- Confiabilidad de información financiera
- Rendición de cuentas

## Marco Normativo

- Normas Generales de Control Interno (CGC)
- NAIGUB 2021
- Código Municipal
- Ley Orgánica de la CGC

## Componentes del Control Interno

### 1. Ambiente de Control
- Integridad y valores éticos
- Compromiso con la competencia
- Filosofía de la administración
- Estructura organizativa clara
- Asignación de autoridad y responsabilidad

### 2. Evaluación de Riesgos
- Identificación de riesgos
- Análisis de probabilidad e impacto
- Determinación de respuestas
- Monitoreo de riesgos

### 3. Actividades de Control
- Autorizaciones y aprobaciones
- Verificaciones y conciliaciones
- Segregación de funciones
- Controles de acceso
- Documentación de operaciones

### 4. Información y Comunicación
- Sistemas de información confiables
- Comunicación interna efectiva
- Comunicación externa oportuna
- Canales formales establecidos

### 5. Supervisión y Monitoreo
- Evaluaciones continuas
- Evaluaciones periódicas
- Comunicación de deficiencias
- Acciones correctivas

## Principio de Segregación de Funciones

Regla fundamental: separar responsabilidades críticas entre diferentes personas.

| Función | Responsable | NO debe también |
|---------|-------------|-----------------|
| Solicitar | Usuario | Autorizar |
| Autorizar | Jefatura | Ejecutar |
| Ejecutar | Operador | Registrar |
| Registrar | Contador | Conciliar |
| Conciliar | Auditor | Ejecutar |

## Controles por Área

### Tesorería
- Arqueos sorpresivos de caja
- Conciliaciones bancarias mensuales
- Firmas mancomunadas en cheques
- Depósitos diarios de recaudación

### Presupuesto
- Verificación de disponibilidad previo al gasto
- Autorizaciones según monto
- Registro oportuno en SICOIN-GL
- Evaluación periódica de ejecución

### Compras
- Cotizaciones según monto
- Comité de adjudicación
- Publicación en GUATECOMPRAS
- Actas de recepción

### Recursos Humanos
- Expedientes completos
- Control de asistencia
- Segregación en elaboración y aprobación de nómina
- Conciliación de planillas

## Rol de la UDAI

La Unidad de Auditoría Interna evalúa el sistema de control interno mediante:
- Plan Anual de Auditoría basado en riesgos
- Auditorías financieras, de cumplimiento y gestión
- Seguimiento a hallazgos de CGC
- Recomendaciones de mejora

## Indicadores de Control

- Hallazgos de auditoría resueltos
- Tiempo de respuesta a observaciones
- Procesos con controles documentados
- Personal capacitado en control interno
''',
            },
        ]
        
        for art in articulos:
            Articulo.objects.update_or_create(
                slug=art['slug'],
                defaults={
                    'titulo': art['titulo'],
                    'codigo': art['codigo'],
                    'tipo': 'guia',
                    'seccion': seccion,
                    'resumen': art['resumen'],
                    'contenido': art['contenido'],
                    'tiempo_lectura': 12,
                    'destacado': True,
                }
            )
        
        self.stdout.write(f'  ✓ Artículos adicionales: {len(articulos)} cargados')

    # =========================================================================
    # GUÍAS "CÓMO ELABORAR" - Metodologías paso a paso
    # =========================================================================
    def cargar_guias_como_elaborar(self):
        """Cargar guías metodológicas de cómo elaborar instrumentos municipales."""
        self.stdout.write('  📝 Cargando guías "Cómo Elaborar"...')
        
        seccion = Seccion.objects.get(nombre='Cómo Elaborar')
        
        guias = [
            {
                'titulo': 'Cómo Elaborar un Manual de Procedimientos Administrativos',
                'slug': 'como-elaborar-manual-procedimientos',
                'codigo': 'ELAB-001',
                'resumen': 'Guía paso a paso para elaborar o actualizar el manual de normas y procedimientos de una dependencia municipal.',
                'contenido': '''# Cómo Elaborar un Manual de Procedimientos Administrativos

## ¿Qué es un Manual de Procedimientos?

Es el documento que reúne y sistematiza en un solo lugar el **cómo** se conducirá un proceso bajo normas determinadas. Cada dependencia municipal debe tener su propio manual.

## Diferencia entre Procedimientos y Metodologías

| Tipo | Se enfoca en | Ejemplo |
|------|--------------|---------|
| **Procedimiento administrativo** | El "cómo normativo" de una decisión | Cómo autorizar una licencia sanitaria |
| **Metodología técnica** | El "cómo técnico" de una actividad | Cómo hacer una inspección sanitaria |

## Contenido del Manual

### I. Portada
- Título: "Manual de Normas y Procedimientos de [Dependencia]"
- Fecha de aprobación
- Mecanismo de actualización

### II. Presentación
- Descripción general del contenido
- Alcance (a quién va dirigido)
- Propósito y objetivo
- Utilidad para la gestión municipal

### III. Glosario
- Términos y conceptos utilizados
- Formatos identificados

### IV. Procedimientos
- Descripción uno a uno
- Portada interna por procedimiento
- Formato estandarizado
- Flujograma (opcional)

### V. Anexos
- Formatos
- Lista de normas técnicas
- Acuerdos relacionados

---

## Paso a Paso para Elaborar un Procedimiento

### PASO 1: Mapear y Seleccionar

**Objetivo:** Identificar los procesos clave de la dependencia.

1. Listar todos los procesos relacionados con la misión de la dependencia
2. Identificar cuáles involucran decisiones sujetas a normas legales
3. Priorizar los que:
   - Contribuyen a satisfacción ciudadana
   - Mejoran eficiencia operativa
   - Son de cumplimiento obligatorio

**Pregunta clave:** ¿Este proceso implica una decisión que está regulada por alguna ley o reglamento?

### PASO 2: Delimitar y Normar

**Objetivo:** Establecer el alcance y marco legal del procedimiento.

1. Definir dónde **comienza** el procedimiento
2. Definir dónde **termina** el procedimiento
3. Identificar las normas legales que lo sustentan:
   - Código Municipal
   - Leyes sectoriales
   - Reglamentos
   - Acuerdos gubernativos
   - Normas técnicas (NRD, NAIGUB, etc.)

4. Identificar los **controles internos** necesarios:
   - Consultar disposiciones de CGC
   - Revisar normas procedimentales existentes
   - Vincular controles, no duplicarlos

**Jerarquía de normas:** Constitución → Leyes → Reglamentos → Acuerdos → Manuales

### PASO 3: Elaborar la Descripción

**Objetivo:** Redactar el procedimiento completo.

**Contenido de cada procedimiento:**

| Campo | Descripción |
|-------|-------------|
| Código | Identificador único (ej: DAF-001) |
| Título | Nombre claro del procedimiento |
| Objetivo | Para qué sirve |
| Alcance | Quién lo ejecuta y a quién beneficia |
| Base legal | Normas que lo sustentan |
| Responsables | Unidades y puestos involucrados |
| Descripción | Pasos detallados con controles |
| Documentos | Formatos, registros, anexos |
| Flujograma | Representación gráfica (opcional) |

**Reglas para la descripción:**
- Cada paso debe ser claro y sin ambigüedades
- No incluir pasos que no agreguen valor
- Señalar el responsable de cada paso
- Incluir los controles internos en cada paso
- Definir documentos a generar, registrar y guardar
- Asegurar segregación de funciones

### PASO 4: Validar y Mejorar

**Objetivo:** Probar y perfeccionar el procedimiento.

1. **Revisión interna:**
   - Verificar que cumple las normas citadas
   - Revisar segregación de funciones
   - Confirmar que los controles son adecuados

2. **Prueba piloto:**
   - Aplicar el procedimiento en casos reales
   - Identificar problemas prácticos
   - Recoger retroalimentación de ejecutores

3. **Técnica de los 5 puntos** (para mejorar procedimientos existentes):
   - ¿Se puede **eliminar** este paso?
   - ¿Se puede **combinar** con otro?
   - ¿Se puede **cambiar** el orden?
   - ¿Se puede **simplificar**?
   - ¿Se puede **automatizar**?

4. **Ajustes finales:**
   - Incorporar mejoras identificadas
   - Revisar redacción final
   - Verificar numeración y referencias

### PASO 5: Aprobar y Oficializar

**Objetivo:** Dar validez oficial al manual.

1. Presentar al Alcalde para revisión
2. Someter a aprobación del Concejo Municipal
3. Emitir **Acuerdo Municipal** de aprobación
4. Publicar y distribuir a las áreas involucradas
5. Capacitar al personal en los nuevos procedimientos

---

## Controles Internos en Procedimientos

### ¿Qué es un Control Interno?

Son puntos de verificación, validación o autorización dentro del procedimiento que aseguran:
- Legalidad de las acciones
- Corrección de los procesos
- Eficiencia operativa

### Tipos de Controles

| Tipo | Función | Ejemplo |
|------|---------|---------|
| **Preventivo** | Evita errores antes de que ocurran | Verificar disponibilidad presupuestaria antes de comprar |
| **Detectivo** | Identifica errores después de ocurrir | Conciliación bancaria mensual |
| **Correctivo** | Corrige errores identificados | Ajustes contables |

### Ejemplos de Controles por Área

**Compras:**
- Verificar disponibilidad presupuestaria
- Exigir cotizaciones según monto
- Validar que proveedor no esté inhabilitado
- Registrar en GUATECOMPRAS

**Tesorería:**
- Firmas mancomunadas en cheques
- Arqueos sorpresivos de caja
- Conciliaciones bancarias
- Depósitos diarios

**Personal:**
- Verificación de requisitos de contratación
- Control de asistencia
- Segregación en elaboración de nómina

---

## Formato Sugerido para Procedimientos

```
╔═══════════════════════════════════════════════════════════╗
║  PROCEDIMIENTO: [Título]                    Código: XXX-000 ║
╠═══════════════════════════════════════════════════════════╣
║ DEPENDENCIA: [Nombre]                                       ║
║ FECHA: [dd/mm/aaaa]        VERSIÓN: [1.0]                  ║
╠═══════════════════════════════════════════════════════════╣
║ OBJETIVO:                                                   ║
║ [Descripción del propósito del procedimiento]               ║
╠═══════════════════════════════════════════════════════════╣
║ ALCANCE:                                                    ║
║ [Quién ejecuta, a quién aplica, limitaciones]               ║
╠═══════════════════════════════════════════════════════════╣
║ BASE LEGAL:                                                 ║
║ • [Ley/Reglamento 1]                                        ║
║ • [Ley/Reglamento 2]                                        ║
╠═══════════════════════════════════════════════════════════╣
║ DESCRIPCIÓN DEL PROCEDIMIENTO                               ║
╠═══════════════════════════════════════════════════════════╣
║ No. │ Responsable │ Actividad          │ Control Interno    ║
╠═════╪═════════════╪════════════════════╪════════════════════╣
║  1  │ [Puesto]    │ [Descripción]      │ [Verificación]     ║
║  2  │ [Puesto]    │ [Descripción]      │ [Verificación]     ║
╠═══════════════════════════════════════════════════════════╣
║ DOCUMENTOS RELACIONADOS:                                    ║
║ • [Formato/Registro 1]                                      ║
║ • [Formato/Registro 2]                                      ║
╚═══════════════════════════════════════════════════════════╝
```

---

## Recomendaciones Finales

1. **No mezclar** procedimientos administrativos con metodologías técnicas
2. **Cada dependencia** debe tener su propio manual
3. **Actualizar** cuando cambien las normas legales
4. **Capacitar** al personal cada vez que haya cambios
5. **Evaluar** periódicamente la efectividad de los procedimientos
''',
            },
            {
                'titulo': 'Cómo Elaborar el Plan de Desarrollo Municipal (PDM-OT)',
                'slug': 'como-elaborar-pdm-ot',
                'codigo': 'ELAB-002',
                'resumen': 'Metodología SEGEPLAN para elaborar el Plan de Desarrollo Municipal y Ordenamiento Territorial en 4 fases.',
                'contenido': '''# Cómo Elaborar el Plan de Desarrollo Municipal y Ordenamiento Territorial (PDM-OT)

## ¿Qué es el PDM-OT?

Es el instrumento de planificación municipal de **largo plazo (20 años)** que integra:
- La visión de desarrollo del municipio
- El ordenamiento del territorio

## Base Legal

- **Código Municipal Art. 142:** Obligación de formular planes de ordenamiento territorial
- **Ley de Consejos de Desarrollo:** Participación del COMUDE
- **Constitución Art. 253:** Autonomía municipal para planificar

## Enfoques Transversales

Todo el proceso debe incorporar:

1. **Equidad de Género**
   - Participación de mujeres en todo el proceso
   - Análisis diferenciado por género
   - Acciones afirmativas

2. **Gestión de Riesgo**
   - Identificación de zonas de riesgo
   - No urbanización en áreas vulnerables
   - Planes de contingencia

3. **Enfoque Ecosistémico**
   - Protección de fuentes de agua
   - Conservación de áreas naturales
   - Servicios ecosistémicos

4. **Pertinencia Cultural**
   - Respeto a cosmovisión de pueblos indígenas
   - Participación de autoridades ancestrales
   - Toponimia y patrimonio cultural

---

## FASE 1: Generación de Condiciones

### Objetivo
Crear las condiciones institucionales y organizativas para el proceso.

### Actividades

#### 1.1 Decisión Política
**Responsable:** Alcalde y Concejo Municipal

- Emitir Acuerdo Municipal comprometiendo la elaboración del PDM-OT
- Asignar recursos (humanos, financieros, logísticos)
- Definir coordinador del proceso (usualmente Director DMP)

**Producto:** Acuerdo Municipal de inicio

#### 1.2 Análisis de Actores
**Responsable:** DMP con apoyo de DMM

- Identificar actores clave del territorio:
  - Instituciones públicas con presencia local
  - Organizaciones de sociedad civil
  - Sector privado y cooperativas
  - Pueblos indígenas y autoridades ancestrales
  - Academia y centros de investigación

- Mapear intereses, influencia y posición de cada actor
- Identificar aliados estratégicos

**Producto:** Mapa de actores

#### 1.3 Conformación de Mesa Técnica PDM-OT
**Responsable:** Alcalde y DMP

Integración mínima:
- Director/a DMP (coordinación)
- Directora DMM
- Director DAFIM
- Representante de COMUDE
- Delegado de SEGEPLAN
- Representantes de instituciones clave

Funciones:
- Coordinar el proceso técnico
- Validar productos de cada fase
- Articular con actores territoriales

**Producto:** Acta de conformación de Mesa Técnica

#### 1.4 Revisión de Indicadores
**Responsable:** Mesa Técnica

- Recopilar información secundaria del municipio:
  - Datos demográficos (INE)
  - Indicadores de desarrollo (SEGEPLAN)
  - Información sectorial (salud, educación, etc.)
  - Estudios previos

- Identificar brechas de información

**Producto:** Línea base de indicadores

#### 1.5 Organización Actual del Territorio
**Responsable:** DMP

- Revisar división político-administrativa
- Identificar lugares poblados
- Mapear infraestructura existente
- Documentar uso actual del suelo

**Producto:** Diagnóstico preliminar territorial

---

## FASE 2: Diagnóstico y Análisis Territorial

### Objetivo
Conocer la situación actual del territorio para fundamentar la planificación.

### Actividades

#### 2.1 Análisis de Amenazas y Vulnerabilidades
**Responsable:** DMP con apoyo de CONRED

- Identificar amenazas naturales:
  - Inundaciones
  - Deslizamientos
  - Sequías
  - Sismos
  - Volcanes

- Evaluar vulnerabilidades:
  - Física (construcciones)
  - Social (pobreza)
  - Económica (dependencia)
  - Ambiental (degradación)

- Elaborar mapas de riesgo

**Producto:** Mapa de amenazas y vulnerabilidades

#### 2.2 Análisis del Uso Actual del Territorio
**Responsable:** DMP

- Clasificar usos del suelo:
  - Residencial
  - Comercial
  - Industrial
  - Agrícola
  - Forestal
  - Áreas protegidas

- Identificar conflictos de uso
- Mapear infraestructura y equipamiento

**Producto:** Mapa de uso actual del suelo

#### 2.3 Análisis de Problemáticas y Potencialidades
**Responsable:** Mesa Técnica con participación comunitaria

Metodología participativa:
1. Talleres por microrregión o zona
2. Grupos focales por tema
3. Consultas con sectores específicos

Temas a abordar:
- Económico-productivo
- Social (salud, educación, seguridad)
- Ambiental
- Institucional

**Producto:** Matriz de problemas y potencialidades

#### 2.4 Análisis de Escenarios
**Responsable:** Mesa Técnica

Construir tres escenarios:

| Escenario | Descripción |
|-----------|-------------|
| **Tendencial** | Qué pasará si todo sigue igual |
| **Óptimo** | Situación ideal con todos los recursos |
| **Posible** | Realista considerando recursos disponibles |

**Producto:** Documento de escenarios

#### 2.5 Modelo de Desarrollo Territorial Actual (MDTA)
**Responsable:** DMP

Representación gráfica y descriptiva que integra:
- Uso actual del suelo
- Infraestructura existente
- Equipamiento
- Amenazas y vulnerabilidades
- Conectividad

**Producto:** Mapa y documento MDTA

---

## FASE 3: Planificación y Ordenamiento Territorial

### Objetivo
Definir la visión de futuro y la organización espacial del territorio.

### Actividades

#### 3.1 Visión de Desarrollo
**Responsable:** Mesa Técnica con COMUDE

Proceso participativo para definir:
- Imagen objetivo del municipio a 20 años
- Principios y valores orientadores
- Prioridades de desarrollo

La visión debe ser:
- Inspiradora
- Alcanzable
- Compartida
- Alineada con K'atun 2032 y ODS

**Producto:** Declaración de visión municipal

#### 3.2 Organización Territorial Futura
**Responsable:** DMP y Mesa Técnica

Definir:
- Jerarquía de centros poblados
- Áreas de expansión urbana
- Zonas de protección y conservación
- Corredores de conectividad
- Ubicación de equipamiento futuro

**Producto:** Propuesta de organización territorial

#### 3.3 Usos Futuros del Territorio
**Responsable:** DMP

Establecer categorías de uso:
- Zonas urbanas (residencial, comercial, mixto)
- Zonas rurales (agrícola, pecuario, forestal)
- Zonas de protección (ambiental, cultural, riesgo)
- Zonas especiales (turístico, industrial)

Para cada zona definir:
- Usos permitidos
- Usos condicionados
- Usos prohibidos

**Producto:** Mapa de zonificación

#### 3.4 Modelo de Desarrollo Territorial Futuro (MDTF)
**Responsable:** DMP

Representación del territorio deseado que incluye:
- Zonificación propuesta
- Infraestructura planificada
- Equipamiento proyectado
- Áreas de protección
- Sistema de centros poblados

**Producto:** Mapa y documento MDTF

#### 3.5 Aprobación del PDM-OT
**Responsable:** Concejo Municipal

Proceso:
1. DMP presenta documento final a Alcalde
2. Alcalde traslada a Concejo Municipal
3. Concejo conoce, discute y puede solicitar ajustes
4. Aprobación mediante **Acuerdo Municipal**
5. Publicación oficial

**Producto:** PDM-OT aprobado

---

## FASE 4: Gestión y Seguimiento

### Objetivo
Implementar el PDM-OT y evaluar su cumplimiento.

### Actividades

#### 4.1 Socialización del PDM-OT
**Responsable:** DMP y Comunicación Social

- Presentación pública a la comunidad
- Distribución de versión popular
- Publicación en página web
- Difusión en medios locales

**Producto:** PDM-OT socializado

#### 4.2 Gestión Interinstitucional
**Responsable:** Alcalde y DMP

- Presentar PDM-OT a instituciones con presencia local
- Gestionar inclusión de proyectos en planes sectoriales
- Establecer convenios de cooperación
- Articular con CODEDE para proyectos departamentales

**Producto:** Convenios y compromisos interinstitucionales

#### 4.3 Reglamento de Ordenamiento Territorial
**Responsable:** DMP con Asesoría Jurídica

Elaborar normativa que regule:
- Usos del suelo por zona
- Índices de construcción
- Retiros y alturas
- Requisitos para licencias
- Sanciones por incumplimiento

**Producto:** Reglamento aprobado por Concejo

#### 4.4 Instrumentos de Gestión: PEI-POM-POA
**Responsable:** DMP y DAFIM

Elaborar instrumentos que operativicen el PDM-OT:

| Instrumento | Horizonte | Contenido |
|-------------|-----------|-----------|
| **PEI** | 5 años | Estrategias institucionales |
| **POM** | 5 años | Metas multianuales |
| **POA** | 1 año | Actividades y presupuesto |

**Producto:** Instrumentos de planificación alineados

#### 4.5 Seguimiento y Evaluación
**Responsable:** DMP con COMUDE

Sistema de monitoreo que incluya:
- Indicadores de avance
- Reportes periódicos (trimestral/anual)
- Evaluación en COMUDE
- Ajustes cuando sea necesario

**Producto:** Sistema de seguimiento implementado

---

## Herramientas Metodológicas

Las herramientas detalladas están disponibles en:
**www.segeplan.gob.gt** → Subsecretaría de Planificación y Ordenamiento Territorial (SPOT)

## Secuencia Recomendada por Actividad

1. **Trabajo de gabinete:** Recopilación y análisis de información
2. **Talleres participativos:** Validación con actores
3. **Trabajo de gabinete:** Consolidación e integración

## Archivo del Proceso

Constituir archivo digital con:
- Documentos de cada fase
- Fotografías de talleres
- Mapas generados
- Bibliografía consultada
- Actas y listados de asistencia
''',
            },
            {
                'titulo': 'Cómo Elaborar el Manual de Organización y Funciones',
                'slug': 'como-elaborar-manual-organizacion-funciones',
                'codigo': 'ELAB-003',
                'resumen': 'Guía para elaborar el Manual de Organización y Funciones de la municipalidad, definiendo estructura, funciones y relaciones.',
                'contenido': '''# Cómo Elaborar el Manual de Organización y Funciones

## ¿Qué es el Manual de Organización y Funciones?

Es un documento oficial, técnico y normativo que define:
- La **estructura organizativa** de la municipalidad
- Los **objetivos y funciones** de cada dependencia
- Las **relaciones de autoridad** entre unidades

## Importancia

- Guía para la **inducción** del personal
- Facilita la **comunicación** entre dependencias
- Contribuye a la **toma de decisiones**
- Mejora la **prestación de servicios**

## Marco Legal

- **Código Municipal Art. 67:** La administración municipal debe gestionar el interés general del municipio
- **Código Municipal Art. 90:** Facultad del Concejo para crear dependencias

---

## Estructura del Manual

### I. Portada
- Nombre de la municipalidad
- Título: "Manual de Organización y Funciones"
- Fecha de aprobación
- Versión

### II. Índice

### III. Presentación
- Propósito del manual
- Alcance
- Forma de uso
- Mecanismo de actualización

### IV. Marco Legal y Normativo
- Constitución Política
- Código Municipal
- Leyes sectoriales aplicables
- Reglamentos internos

### V. Misión y Visión Municipal

### VI. Estructura Organizativa
- Organigrama general
- Descripción de niveles jerárquicos

### VII. Descripción de Dependencias
Para cada dependencia:
- Nombre y ubicación en estructura
- Base legal de creación
- Misión/Objetivo
- Funciones principales
- Relaciones de coordinación

### VIII. Anexos
- Organigramas específicos
- Glosario de términos

---

## Paso a Paso para Elaborar el Manual

### PASO 1: Preparación

**Responsable:** RRHH con apoyo de Alcaldía

1. Obtener decisión y compromiso de autoridades
2. Designar equipo responsable
3. Recopilar documentos existentes:
   - Manuales anteriores
   - Acuerdos de creación de dependencias
   - Descripciones de puestos
4. Definir cronograma de trabajo

### PASO 2: Diagnóstico de la Estructura Actual

**Responsable:** Equipo designado

1. Identificar todas las dependencias existentes
2. Verificar base legal de cada una
3. Documentar funciones que realizan actualmente
4. Identificar duplicidades o vacíos de funciones
5. Mapear relaciones de coordinación actuales

**Herramienta:** Matriz de diagnóstico organizacional

### PASO 3: Diseño de la Estructura

**Responsable:** Equipo con validación de Alcaldía

Definir modelo de estructura:

| Tipo | Características | Recomendado para |
|------|-----------------|------------------|
| **Compacta** | Pocas dependencias, funciones agrupadas | Municipios pequeños |
| **Extensa** | Muchas dependencias especializadas | Municipios grandes |
| **Matricial** | Equipos por proyecto | Municipios intermedios |

Niveles típicos:
1. **Nivel Superior:** Concejo Municipal
2. **Nivel Ejecutivo:** Alcaldía
3. **Nivel de Apoyo:** Secretaría, Asesoría
4. **Nivel Sustantivo:** Direcciones operativas

### PASO 4: Definición de Funciones por Dependencia

**Responsable:** Equipo con participación de jefaturas

Para cada dependencia documentar:

```
╔═══════════════════════════════════════════════════════════╗
║ DEPENDENCIA: [Nombre]                                      ║
╠═══════════════════════════════════════════════════════════╣
║ BASE LEGAL:                                                ║
║ [Artículo del Código Municipal o Acuerdo de creación]      ║
╠═══════════════════════════════════════════════════════════╣
║ MISIÓN/OBJETIVO:                                           ║
║ [Razón de ser de la dependencia]                           ║
╠═══════════════════════════════════════════════════════════╣
║ FUNCIONES PRINCIPALES:                                     ║
║ 1. [Función 1]                                             ║
║ 2. [Función 2]                                             ║
║ 3. [Función 3]                                             ║
╠═══════════════════════════════════════════════════════════╣
║ RELACIONES:                                                ║
║ • Reporta a: [Autoridad superior]                          ║
║ • Supervisa a: [Unidades subordinadas]                     ║
║ • Coordina con: [Otras dependencias]                       ║
╚═══════════════════════════════════════════════════════════╝
```

**Reglas para redactar funciones:**
- Usar verbos en infinitivo (planificar, coordinar, supervisar)
- Ser específico pero no operativo
- Vincular con el marco legal
- Evitar duplicidades entre dependencias

### PASO 5: Elaboración del Organigrama

**Responsable:** Equipo designado

Tipos de organigrama:
- **Vertical:** Muestra jerarquía de arriba hacia abajo
- **Horizontal:** Muestra jerarquía de izquierda a derecha
- **Mixto:** Combina ambos

Elementos del organigrama:
- Rectángulos para unidades de línea
- Líneas continuas para autoridad directa
- Líneas punteadas para coordinación

**Herramienta:** Software de diseño o herramientas en línea

### PASO 6: Validación

**Responsable:** Equipo con jefaturas y Alcaldía

1. Presentar borrador a cada jefatura para revisión
2. Incorporar observaciones pertinentes
3. Validar con Asesoría Jurídica la base legal
4. Presentar versión consolidada a Alcaldía
5. Realizar ajustes finales

### PASO 7: Aprobación

**Responsable:** Concejo Municipal

1. Alcaldía presenta proyecto al Concejo
2. Concejo conoce, discute y aprueba
3. Emitir **Acuerdo Municipal** de aprobación
4. El acuerdo asegura legalidad y aplicación obligatoria

### PASO 8: Difusión e Implementación

**Responsable:** RRHH y Comunicación

1. Distribuir copia a todas las dependencias
2. Publicar en página web municipal
3. Capacitar al personal sobre el contenido
4. Incluir en proceso de inducción de nuevos empleados

---

## Dependencias Básicas según INFOM

Toda municipalidad debería considerar como mínimo:

### Nivel de Apoyo
1. Secretaría Municipal
2. Asesoría Jurídica
3. Auditoría Interna (UDAI)
4. Comunicación Social

### Nivel Sustantivo
5. DAFIM (Tesorería, Contabilidad, Presupuesto)
6. DMP (Planificación)
7. DMM (Dirección de la Mujer)
8. Recursos Humanos
9. Servicios Públicos
10. Policía Municipal
11. PMT (Tránsito)
12. Juzgado de Asuntos Municipales
13. UAIP (Acceso a Información)

### Según tamaño del municipio agregar:
- Catastro-IUSI
- Gestión Ambiental
- Desarrollo Económico Local
- Gestión de Riesgo (DMGIRD)
- Oficinas de atención a grupos específicos

---

## Actualización del Manual

**¿Cuándo actualizar?**
- Creación de nuevas dependencias
- Cambio de funciones
- Reorganización de estructura
- Nueva normativa legal

**Proceso de actualización:**
1. Identificar cambio necesario
2. Documentar propuesta de modificación
3. Validar con áreas afectadas
4. Someter a aprobación del Concejo
5. Difundir versión actualizada

---

## Recomendaciones Finales

1. **Mantener coherencia** entre estructura, funciones y puestos
2. **Evitar duplicidades** de funciones entre dependencias
3. **Respetar segregación** de funciones (quien decide no ejecuta)
4. **Alinear** con el PDM-OT y prioridades municipales
5. **Actualizar** cuando cambien las condiciones
''',
            },
            {
                'titulo': 'Cómo Elaborar el Plan Operativo Anual (POA)',
                'slug': 'como-elaborar-poa',
                'codigo': 'ELAB-004',
                'resumen': 'Guía para elaborar el Plan Operativo Anual de la municipalidad y sus dependencias, vinculando planificación con presupuesto.',
                'contenido': '''# Cómo Elaborar el Plan Operativo Anual (POA)

## ¿Qué es el POA?

Es el instrumento de planificación de **corto plazo (1 año)** que define:
- **Qué** se va a hacer (metas)
- **Cómo** se va a hacer (actividades)
- **Cuándo** se va a hacer (cronograma)
- **Con qué** se va a hacer (recursos/presupuesto)
- **Quién** lo va a hacer (responsables)

## Importancia

- Es la **base para formular el presupuesto** municipal
- Permite **medir el desempeño** de las dependencias
- Facilita el **seguimiento** de la gestión
- Vincula la **planificación estratégica** con la operación diaria

## Marco Legal

- **Ley Orgánica del Presupuesto:** Vinculación plan-presupuesto
- **Código Municipal:** Aprobación del presupuesto
- **Normativa SEGEPLAN:** Metodología de planificación

## Jerarquía de Planes

```
PDM-OT (20 años) → PEI (5 años) → POM (5 años) → POA (1 año) → Presupuesto
        ↓              ↓              ↓              ↓
    Visión        Estrategias      Metas        Actividades
    territorial   institucional   multianuales    anuales
```

---

## Estructura del POA

### Por dependencia:

| Elemento | Descripción |
|----------|-------------|
| **Dependencia** | Nombre de la unidad |
| **Objetivo estratégico** | Del PEI al que contribuye |
| **Resultado esperado** | Cambio a lograr en el año |
| **Meta** | Cuantificación del resultado |
| **Indicador** | Cómo se mide el avance |
| **Actividades** | Acciones para lograr la meta |
| **Cronograma** | Meses de ejecución |
| **Presupuesto** | Recursos financieros |
| **Responsable** | Persona a cargo |

---

## Paso a Paso para Elaborar el POA

### PASO 1: Preparación (Junio-Julio)

**Responsable:** DMP y DAFIM

1. **Emitir lineamientos:**
   - DMP emite circular con instrucciones
   - DAFIM informa techos presupuestarios indicativos
   - Definir formato único para todas las dependencias

2. **Capacitar a jefaturas:**
   - Taller sobre metodología POA
   - Explicar vinculación con PEI/POM
   - Entregar formatos y guía

3. **Recopilar insumos:**
   - Evaluación del POA año anterior
   - Avance del PEI y POM
   - Prioridades de Alcaldía
   - Acuerdos del COMUDE

### PASO 2: Formulación por Dependencia (Julio-Agosto)

**Responsable:** Cada jefatura de dependencia

#### 2.1 Revisar marco estratégico
- Verificar objetivos del PEI que corresponden a la dependencia
- Identificar metas del POM para el año
- Considerar prioridades de la administración

#### 2.2 Definir resultados esperados
Para cada objetivo estratégico, definir:
- ¿Qué cambio concreto se logrará en el año?
- ¿Cómo contribuye al PEI/POM?

**Ejemplo:**
- Objetivo PEI: "Mejorar la recaudación municipal"
- Resultado POA: "Incrementada la recaudación del IUSI en 15%"

#### 2.3 Establecer metas e indicadores

| Meta | Indicador | Línea base | Meta año |
|------|-----------|------------|----------|
| Incrementar recaudación IUSI | % de incremento vs año anterior | Q500,000 | Q575,000 (15%) |
| Actualizar catastro | No. de predios actualizados | 5,000 | 6,500 |

#### 2.4 Definir actividades
Para cada meta, listar las actividades necesarias:

```
META: Incrementar recaudación IUSI en 15%

ACTIVIDADES:
1. Actualizar padrón de contribuyentes
2. Ejecutar campaña de cultura tributaria
3. Implementar convenios de pago para morosos
4. Realizar operativos de notificación
5. Gestionar cobro coactivo de casos críticos
```

#### 2.5 Elaborar cronograma
Distribuir actividades en los 12 meses:

| Actividad | E | F | M | A | M | J | J | A | S | O | N | D |
|-----------|---|---|---|---|---|---|---|---|---|---|---|---|
| Actualizar padrón | X | X | X |   |   |   |   |   |   |   |   |   |
| Campaña tributaria |   |   |   | X | X |   |   |   |   |   |   |   |
| Convenios de pago | X | X | X | X | X | X | X | X | X | X | X | X |

#### 2.6 Estimar presupuesto
Para cada actividad, estimar recursos necesarios:
- Personal (horas/persona)
- Materiales y suministros
- Servicios (impresión, publicidad, etc.)
- Equipo
- Viáticos y transporte

### PASO 3: Consolidación (Agosto-Septiembre)

**Responsable:** DMP

1. **Recibir POAs de dependencias:**
   - Verificar que usen el formato correcto
   - Confirmar que estén completos

2. **Revisar coherencia:**
   - ¿Las metas contribuyen al PEI/POM?
   - ¿Los indicadores son medibles?
   - ¿Las actividades son suficientes?
   - ¿El cronograma es realista?

3. **Verificar presupuesto:**
   - Coordinar con DAFIM
   - Ajustar si excede techos disponibles
   - Priorizar según criterios definidos

4. **Consolidar POA institucional:**
   - Integrar POAs de todas las dependencias
   - Verificar no duplicidad de actividades
   - Asegurar coherencia global

### PASO 4: Validación (Septiembre)

**Responsable:** Alcaldía y DMP

1. **Presentar a Alcalde:**
   - Resumen ejecutivo del POA
   - Principales metas y presupuesto
   - Vinculación con prioridades

2. **Ajustar según observaciones:**
   - Incorporar prioridades de Alcaldía
   - Reasignar recursos si es necesario

3. **Validar con DAFIM:**
   - Confirmar disponibilidad presupuestaria
   - Verificar clasificación por renglones

### PASO 5: Aprobación (Octubre-Noviembre)

**Responsable:** Concejo Municipal

1. El POA se presenta junto con el proyecto de presupuesto
2. El Concejo conoce, discute y puede proponer ajustes
3. Se aprueba mediante Acuerdo Municipal
4. Debe aprobarse antes del 15 de diciembre

### PASO 6: Registro y Difusión (Diciembre)

**Responsable:** DMP y DAFIM

1. **Registrar en SICOIN-GL:**
   - Vincular metas con partidas presupuestarias
   - Configurar programación de cuotas

2. **Difundir:**
   - Entregar POA aprobado a cada dependencia
   - Publicar versión resumida
   - Socializar en COMUDE

---

## Formato de POA por Dependencia

```
╔═══════════════════════════════════════════════════════════════════════════╗
║ PLAN OPERATIVO ANUAL [AÑO]                                                ║
║ DEPENDENCIA: [Nombre]                                                     ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ OBJETIVO ESTRATÉGICO (PEI): [Descripción]                                 ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ RESULTADO ESPERADO: [Descripción del cambio a lograr]                     ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ META ANUAL: [Cuantificación]    │ INDICADOR: [Fórmula de medición]       ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ ACTIVIDADES                                                               ║
╠═══╤═══════════════════════╤═══════════════════════╤═══════════╤══════════╣
║ # │ Actividad             │ Cronograma (meses)    │Presupuesto│Responsable║
╠═══╪═══════════════════════╪═══════════════════════╪═══════════╪══════════╣
║ 1 │ [Descripción]         │ [E F M A M J...]      │ Q xxx,xxx │ [Nombre] ║
║ 2 │ [Descripción]         │ [E F M A M J...]      │ Q xxx,xxx │ [Nombre] ║
╠═══╧═══════════════════════╧═══════════════════════╧═══════════╧══════════╣
║ TOTAL PRESUPUESTO DEPENDENCIA:                           Q XXX,XXX        ║
╚═══════════════════════════════════════════════════════════════════════════╝
```

---

## Seguimiento del POA

### Periodicidad
- **Mensual:** Seguimiento de actividades por dependencia
- **Trimestral:** Evaluación de avance de metas
- **Semestral:** Informe a Concejo y COMUDE
- **Anual:** Evaluación final y lecciones aprendidas

### Indicadores de seguimiento

| Indicador | Fórmula |
|-----------|---------|
| Avance físico | (Actividades ejecutadas / Actividades programadas) x 100 |
| Avance financiero | (Presupuesto ejecutado / Presupuesto asignado) x 100 |
| Eficacia | (Meta alcanzada / Meta programada) x 100 |

### Reportes
- Cada dependencia reporta avances a DMP
- DMP consolida reporte institucional
- Alcaldía informa a Concejo y COMUDE

---

## Errores Comunes a Evitar

1. **Metas no medibles:** "Mejorar el servicio" → "Reducir tiempo de atención de 30 a 15 minutos"
2. **Actividades sin presupuesto:** Toda actividad debe tener recursos asignados
3. **Cronograma irreal:** No programar todo para el mismo mes
4. **Desvinculación del PEI:** Las metas deben contribuir a objetivos estratégicos
5. **Falta de responsables:** Cada actividad debe tener un responsable específico
''',
            },
            {
                'titulo': 'Cómo Crear una Dirección o Unidad Municipal',
                'slug': 'como-crear-dependencia-municipal',
                'codigo': 'ELAB-005',
                'resumen': 'Guía para la creación de nuevas direcciones, unidades u oficinas municipales cumpliendo los requisitos legales y administrativos.',
                'contenido': '''# Cómo Crear una Dirección o Unidad Municipal

## ¿Cuándo crear una nueva dependencia?

Se justifica crear una nueva dirección o unidad cuando:
- Una **ley lo requiere** (DMM, DMP, DAFIM)
- Hay una **necesidad no atendida** por la estructura actual
- El volumen de trabajo **justifica** especialización
- Es necesario para **cumplir compromisos** o políticas públicas

## Marco Legal

- **Código Municipal Art. 90:** El Concejo Municipal puede crear dependencias
- **Leyes sectoriales:** Algunas dependencias son obligatorias (DMM Art. 96 bis)

---

## Modalidades de Creación

| Modalidad | Descripción | Ejemplo |
|-----------|-------------|---------|
| **Dirección** | Mayor jerarquía, reporta a Alcaldía | DMP, DAFIM, DMM |
| **Unidad** | Nivel intermedio, puede estar adscrita a una dirección | UAIP, UDAI |
| **Oficina** | Menor jerarquía, funciones específicas | OMJ, OMAM |
| **Técnico** | Una persona con funciones específicas | Técnico GIRD |

---

## Paso a Paso para Crear una Dependencia

### PASO 1: Justificación de la Necesidad

**Responsable:** Proponente (Alcaldía, dependencia existente, COMUDE)

Documentar:

1. **Diagnóstico de la situación:**
   - ¿Qué problema o necesidad se atenderá?
   - ¿Quiénes son los beneficiarios?
   - ¿Por qué la estructura actual no puede atenderlo?

2. **Marco legal:**
   - ¿Hay obligación legal de crear esta dependencia?
   - ¿Qué normativa la sustenta?

3. **Análisis de alternativas:**
   - ¿Se puede resolver fortaleciendo una dependencia existente?
   - ¿Se justifica una nueva estructura?

**Producto:** Documento de justificación técnica

### PASO 2: Diseño de la Dependencia

**Responsable:** RRHH y DMP

Definir:

#### 2.1 Ubicación en la estructura
- ¿A quién reportará? (Alcaldía, otra dirección)
- ¿Tendrá personal a cargo?
- Nivel jerárquico (dirección, unidad, oficina)

#### 2.2 Funciones
Listar las funciones que tendrá:
- Vincular con el marco legal
- Evitar duplicidad con otras dependencias
- Ser específico y claro

#### 2.3 Estructura interna
- Puestos necesarios
- Perfiles requeridos
- Organigrama interno (si aplica)

#### 2.4 Recursos necesarios
- Personal (cantidad y perfiles)
- Espacio físico
- Mobiliario y equipo
- Presupuesto de operación

**Producto:** Propuesta técnica de diseño

### PASO 3: Análisis de Viabilidad

**Responsable:** DAFIM y RRHH

#### 3.1 Viabilidad presupuestaria
- ¿Hay disponibilidad para los puestos nuevos?
- ¿Se puede incluir en el próximo presupuesto?
- ¿Hay fuentes de financiamiento externo?

#### 3.2 Viabilidad operativa
- ¿Hay espacio físico disponible?
- ¿Se puede reclutar el personal necesario?
- ¿Hay capacidad de supervisión?

**Producto:** Dictamen de viabilidad

### PASO 4: Elaboración de Documentos Legales

**Responsable:** Asesoría Jurídica

Preparar:

#### 4.1 Proyecto de Acuerdo Municipal
```
ACUERDO MUNICIPAL No. XX-20XX

EL CONCEJO MUNICIPAL DE [MUNICIPIO]

CONSIDERANDO:
Que... [justificación legal y técnica]

POR TANTO:

ACUERDA:

ARTÍCULO 1. Créase la [Dirección/Unidad/Oficina] de [Nombre].

ARTÍCULO 2. La [Dependencia] tendrá como objetivo: [objetivo]

ARTÍCULO 3. Las funciones de la [Dependencia] son:
a) [Función 1]
b) [Función 2]
c) [Función 3]

ARTÍCULO 4. La [Dependencia] estará a cargo de un(a) [título del puesto]
quien será nombrado(a) por [autoridad que nombra].

ARTÍCULO 5. La [Dependencia] dependerá jerárquicamente de [superior].

ARTÍCULO 6. El presente acuerdo entra en vigencia [fecha].
```

#### 4.2 Actualización del Manual de Organización
- Incluir la nueva dependencia
- Actualizar el organigrama
- Definir relaciones de coordinación

**Producto:** Proyecto de Acuerdo y actualización de Manual

### PASO 5: Aprobación

**Responsable:** Concejo Municipal

Proceso:
1. Alcalde presenta la propuesta al Concejo
2. Se incluye en agenda de sesión
3. Concejo conoce, discute y vota
4. Si hay observaciones, se ajusta y vuelve a presentar
5. Aprobación por mayoría mediante Acuerdo Municipal

**Producto:** Acuerdo Municipal de creación

### PASO 6: Implementación

**Responsable:** RRHH, Alcaldía, jefatura designada

#### 6.1 Asignación de recursos
- Habilitar espacio físico
- Adquirir mobiliario y equipo
- Asignar partidas presupuestarias

#### 6.2 Dotación de personal
- Publicar convocatoria para puestos
- Ejecutar proceso de selección
- Realizar nombramientos

#### 6.3 Inducción
- Capacitar al personal sobre funciones
- Establecer coordinación con otras dependencias
- Entregar herramientas de trabajo

#### 6.4 Inicio de operaciones
- Establecer procedimientos internos
- Definir metas iniciales
- Comunicar a la población

**Producto:** Dependencia operando

### PASO 7: Seguimiento

**Responsable:** Alcaldía y jefatura de la nueva dependencia

- Evaluar cumplimiento de funciones
- Identificar necesidades de ajuste
- Reportar avances a Concejo

---

## Dependencias Obligatorias por Ley

| Dependencia | Base Legal | Desde |
|-------------|------------|-------|
| **DMP** | Código Municipal Art. 95-96 | Obligatoria |
| **DAFIM** | Código Municipal Art. 97-98 | Obligatoria |
| **DMM** | Código Municipal Art. 96 bis | Obligatoria |
| **UAIP** | LAIP Dto. 57-2008 | Obligatoria |
| **UDAI** | Código Municipal Art. 88 | Recomendada |
| **Secretaría** | Código Municipal Art. 83-84 | Obligatoria |
| **JAM** | Código Municipal Art. 161 | Recomendada |

---

## Ejemplo: Creación de DMGIRD

(Dirección Municipal de Gestión Integral de Riesgo y Desastres)

### Justificación
- Ley CONRED establece coordinación municipal
- Municipio expuesto a amenazas naturales
- Necesidad de planificación de respuesta a emergencias

### Modalidades según tamaño del municipio
- **Municipio grande:** Dirección con personal propio
- **Municipio mediano:** Unidad adscrita a DMP
- **Municipio pequeño:** Técnico Municipal de GIRD

### Funciones típicas
1. Elaborar planes de respuesta a emergencias
2. Coordinar COMRED
3. Capacitar COLRED
4. Monitorear amenazas
5. Gestionar albergues temporales
6. Coordinar con CONRED

---

## Recomendaciones Finales

1. **Iniciar expediente administrativo** foliado con toda la documentación
2. **Consultar a SEGEPLAN e INFOM** para orientación técnica
3. **Socializar** con el COMUDE la creación de nuevas dependencias
4. **Planificar** los recursos antes de aprobar la creación
5. **Evaluar** periódicamente el funcionamiento
''',
            },
        ]
        
        for guia in guias:
            Articulo.objects.update_or_create(
                slug=guia['slug'],
                defaults={
                    'titulo': guia['titulo'],
                    'codigo': guia['codigo'],
                    'tipo': 'guia',
                    'seccion': seccion,
                    'resumen': guia['resumen'],
                    'contenido': guia['contenido'],
                    'tiempo_lectura': 15,
                    'destacado': True,
                }
            )
        
        self.stdout.write(f'  ✓ Guías "Cómo Elaborar": {len(guias)} cargadas')
