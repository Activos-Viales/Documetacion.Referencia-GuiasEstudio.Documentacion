#!/usr/bin/env python3
"""LC-00 · verificador. Usa la maquetación de lc00.py (la misma que dibuja) y comprueba:

1. inventario: cada elemento que la especificación ubica está en la definición, con su texto;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lc00.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes;
y, por la especificación §3.11: 5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px;
7. ninguna línea pasa sobre un texto;
y, por la revisión 1.0 (H13, versión 1.1):
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. cada tramo con puertos deja 40 px o más de trazo visible, y los puertos no se pisan entre sí;
10. ninguna decoración interna de una forma (franja, rombo, círculo, poste) cruza el texto de esa forma;
y, desde la lámina 2.1:
11. guía 5: los nombres de sus cinco unidades se leen del trazado de la guía 5 (no de una lista copiada) y están
    en G5-TEMAS, hasta los dos puntos; ninguna forma dice «dos niveles» ni «une los dos descensos», y los nodos de la
    guía 5 (G5-*, COLC-*, C1 a C6) no dicen «asistente»;
y, desde la lámina 2.2:
12. cifras: las unidades, las guías y los complementos se cuentan en el temario (00-Temario/README.md del repo de las
    guías), y los ejemplos y los que tienen su salida, con la regla del LEEME (ver `cifras()`); el encabezado (Z0-CTA),
    la leyenda (LEY-3 y LEY-4) y el obrador dicen esas cifras. La guía 5 no lleva la insignia N9 ni el parador N9 la
    nombra, porque el temario no le pide ninguna U-N9;
13. satélite: la guía 8, que especializa la 5, está dibujada como ciudad satélite (G8), hermana de G5, a 40 px o menos
    de G5 y a más de 40 px de toda otra ciudad, unida a G5 por un camino (C14) y con su signo en la leyenda (LEY-14);
    o bien la leyenda declara, en una línea, que la guía 8 todavía no está dibujada;
y, desde la lámina 2.2.1:
14. insignias: cada ciudad lleva la insignia de un complemento (N6, N9) si alguna unidad de su guía lo pide en la
    columna «Prerreq.» del temario (leída al correr), o si la definición la declara en `insignias_documentadas` con su
    fuente (archivo del repo de las guías y renglón) y ese renglón dice el texto citado; ninguna otra. El parador de
    cada complemento nombra exactamente esas guías.

Uso:  python3 Generadores/verificar_lc00.py      (sale con 1 si algo falla)
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lc00  # noqa: E402

# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos que su texto tiene que contener). Sale de la
#    especificación §3.4-§3.10 y de los ajustes AJ-8, AJ-9 y AJ-10. AJ-5 no se dibuja.
#    Versión 2.0 de la lámina (temario 2.1): RL-6 y rótulo. Las cifras del temario las comprueba el control 12.
# ---------------------------------------------------------------------------
TR5 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'Bitacoras-Redaccion', 'Guias',
                   '05-Desarrollo-Con-SDD', 'Trazado.md')


def unidades_g5():
    """Los nombres de las unidades de la guía 5, de la sección 2 de su trazado: «1. **U-N8.0 Nombre** — …»."""
    txt = open(TR5, encoding='utf-8').read()
    sec = txt.split('## 2.', 1)[1].split('## 3.', 1)[0]
    return [m.group(2).strip() for m in re.finditer(r'^\d+\. \*\*(U-N8\.\d+) ([^*]+)\*\*', sec, re.M)]


UNIDADES_G5 = unidades_g5()
# en la ciudad va el nombre hasta los dos puntos (el de U-N8.0 sigue «: de una funcionalidad al código»), por lugar
UNIDADES_G5_CIUDAD = [u.split(':')[0] for u in UNIDADES_G5]

# ---------------------------------------------------------------------------
# 12. Cifras: se cuentan en el repo de las guías, no se copian.
#    El repo se busca al lado de esta carpeta de documentación, o en la variable LC00_REPO.
# ---------------------------------------------------------------------------
REPO = os.environ.get('LC00_REPO') or os.path.join(os.path.dirname(os.path.abspath(__file__)), *(['..'] * 9),
                                                   'Documetacion.Referencia-GuiasEstudio')
TEMARIO = os.path.join(REPO, '00-Temario', 'README.md')


def sin_parentesis(t):
    """Quita lo que va entre paréntesis (también anidado): «(sobre EJ-N4.21)» no se cuenta."""
    antes = None
    while antes != t:
        antes, t = t, re.sub(r'\([^()]*\)', '', t)
    return t


def ids_de_ejemplo(t):
    """Los ids de ejemplo que nombra un texto, con las abreviaturas expandidas: una lista del mismo
    núcleo («EJ-N14.3, 14.4», «EJ-N2.17 y 2.18») da cada uno, y un rango («EJ-N2.1–2.3», «EJ-N1.20 a 1.22»)
    da todos los del medio."""
    out = set()
    for m in re.finditer(r'EJ-N(\d+)\.(\d+)(?!\d)', t):
        n, ult = int(m.group(1)), int(m.group(2))
        out.add((n, ult))
        pos = m.end()
        while True:
            s = re.match(r'(\s*(?:,|y|–|a)\s*)(\d+)\.(\d+)(?![\d.])', t[pos:])
            if not s or int(s.group(2)) != n:
                break
            b = int(s.group(3))
            if s.group(1).strip() in ('–', 'a'):
                out.update((n, k) for k in range(ult, b + 1))
            else:
                out.add((n, b))
            ult, pos = b, pos + s.end()
    return out


def con_salida(ids):
    """De esos ids, los que tienen en Ejemplos/ o Integracion/ una carpeta de nombre exacto, «EJ-N<n>.<m>»
    o «EJ-N<n>.<m>-…» (el guion evita que EJ-N1.1 tome EJ-N1.11), con un SALIDA*.md adentro."""
    hay = set()
    for base in ('Ejemplos', 'Integracion'):
        for raiz, dirs, archivos in os.walk(os.path.join(REPO, base)):
            dirs[:] = [x for x in dirs if x not in ('.git', 'bin', 'obj', 'node_modules')]
            m = re.match(r'EJ-N(\d+)\.(\d+)(?:-|$)', os.path.basename(raiz))
            if m and any(re.match(r'SALIDA.*\.md$', a) for a in archivos):
                hay.add((int(m.group(1)), int(m.group(2))))
    return ids & hay


def cifras():
    """Unidades (filas de unidad, con enlace o sin él), unidades por guía, guías, complementos, ejemplos
    y ejemplos con su salida, del temario y del repo."""
    txt = open(TEMARIO, encoding='utf-8').read()
    seccion, por_guia, complementos = None, {}, 0
    for linea in txt.splitlines():
        m = re.match(r'## (?:Guía (\d+) · |(Complementos))', linea)
        if m:
            seccion = int(m.group(1)) if m.group(1) else 'C'
        elif seccion == 'C' and re.match(r'### N\d+ ', linea):
            complementos += 1
        if re.match(r'\| \[?U-N\d+\.\d+\b', linea):
            por_guia[seccion] = por_guia.get(seccion, 0) + 1
    ejemplos = ids_de_ejemplo(sin_parentesis(txt))
    return {'unidades': sum(por_guia.values()), 'por_guia': por_guia,
            'guias': len([k for k in por_guia if k != 'C']), 'complementos': complementos,
            'ejemplos': len(ejemplos), 'con_salida': len(con_salida(ejemplos))}


COMPLEMENTOS = ('N6', 'N9')
# un complemento pedido en la columna: «U-N6.2», «T-N6.1.2» o el núcleo solo, «N6 (CI)»
PIDE = re.compile(r'(?<![\w-])(?:[UT]-)?(N6|N9)(?![\d])')


def prerreq_complementos():
    """{guía: {complemento: [(unidad, renglón del temario)]}}, de la columna «Prerreq.» de cada tabla de unidades."""
    out, guia, col = {}, None, None
    for i, linea in enumerate(open(TEMARIO, encoding='utf-8').read().splitlines(), 1):
        m = re.match(r'## (?:Guía (\d+) · |(Complementos))', linea)
        if m:
            guia = int(m.group(1)) if m.group(1) else None
        if linea.startswith('| Unidad'):
            celdas = [c.strip() for c in linea.strip().strip('|').split('|')]
            col = celdas.index('Prerreq.') if 'Prerreq.' in celdas else None
            continue
        if guia is None or col is None or not re.match(r'\| \[?U-N\d+\.\d+\b', linea):
            continue
        celdas = [c.strip() for c in linea.strip().strip('|').split('|')]
        unidad = re.search(r'U-N\d+\.\d+', celdas[0]).group(0)
        for c in set(PIDE.findall(celdas[col]) if col < len(celdas) else []):
            out.setdefault(guia, {}).setdefault(c, []).append((unidad, i))
    return out


def insignias_documentadas(d):
    """Las excepciones de la definición que se pueden comprobar: (guía, complemento) -> fuente; y las fallas."""
    ok, malas = {}, []
    for e in d.get('insignias_documentadas', []):
        g, c, fuente, dice = e.get('guia'), e.get('insignia'), e.get('fuente', ''), e.get('dice', '')
        m = re.match(r'(.+):L(\d+)$', fuente)
        renglon = ''
        if m and os.path.isfile(os.path.join(REPO, m.group(1))):
            lineas = open(os.path.join(REPO, m.group(1)), encoding='utf-8').read().splitlines()
            renglon = lineas[int(m.group(2)) - 1] if 0 < int(m.group(2)) <= len(lineas) else ''
        if not dice or dice not in renglon or not re.search(r'U-' + re.escape(str(c)) + r'\.\d', renglon):
            malas.append('excepción G%s-%s: «%s» no dice «%s» ni nombra una unidad de %s' % (g, c, fuente, dice, c))
        else:
            ok[(g, c)] = fuente
    return ok, malas


INVENTARIO = [
    ('Z0-SUP', ['Guías de estudio', 'Activos viales']), ('Z0-TIT', ['El mapa de las guías']),
    ('Z0-SUB', ['desarrolladores que recién empiezan', 'caso de estudio vial']),
    ('FOCO-A', ['Arquitectura .NET Clean']), ('FOCO-B', ['Desarrollo tradicional']),
    ('FOCO-C', ['Desarrollo con SDD asistido por IA']),
    ('Z0-CTA', ['guías', 'complementos', 'unidades', 'temario 2.1']),   # las cifras, control 12
    ('Z1-T1', ['Cómo se construye']), ('ET0', ['0 · Trazado y láminas']), ('ET1', ['1 · Piloto']),
    ('ET2', ['2 · Escritura']), ('ET3', ['3 · Revisión por capítulo']), ('ET4', ['4 · Integración del caso']),
    ('ET5', ['5 · Piezas transversales']), ('ET6', ['6 · Cohesión final']),
    ('Z1-T2', ['Las piezas del repo']), ('PZ1', ['Marco de referencia']),
    ('PZ2', ['Mapa conceptual', 'estoy acá → qué aplico', 'preguntas de consulta', 'mapa-simple']),
    ('PZ3', ['Métodos y marcos']), ('PZ4', ['Guías']), ('PZ5', ['Ejemplos']), ('PZ6', ['Integración']), ('PZ7', ['Anexos']),
    # Z2, la red
    ('G1-CAB', ['Arquitectura .NET Clean', '37 unidades', 'foco A']),
    ('G1-PREG', ['¿Hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base?']),
    ('G1-PUERTA', ['Puerta U-N1.9', 'vista, servicio y DAL a Clean']),
    ('G1-N1', ['N1 · Clean y dependencias', 'Regla de dependencia y Clean', 'Inversión e inyección',
               'Domain: lo que es verdad del tramo', 'Application: caso de uso y prueba', 'Escalera, ADR y dependencias']),
    ('G1-N2', ['N2 · Persistencia y esquema versionado', 'PostgreSQL con PostGIS desde .NET', 'Evolución versionada del esquema']),
    ('G1-N3', ['N3 · Web API, identidad y autorización', 'La API como adaptador de entrada', 'El contrato: OpenAPI',
               'Autenticación y autorización por niveles', 'Secretos y configuración']),
    ('G1-N4', ['N4 · Interfaz Blazor y flujo de usuario', 'Página Interactive Server', 'Formularios, validación y ABM',
               'Interop con JavaScript', 'Captura sin conexión']),
    ('AJ-1', ['AJ-1', 'EF Core', 'DbContext', 'cambios', 'relaciones', 'consulta', 'migraciones', 'CLI', 'scaffold',
              'DAO', 'transacción propagada', 'mapeos']),
    ('AJ-3', ['AJ-3', 'Herencia en el mapeo', 'TPH', 'TPT', 'TPC']),
    ('AJ-6', ['AJ-6', 'Sistema de diseño V2 del panel', 'bundle JS', 'Leaflet']),
    ('AJ-8', ['AJ-8', 'controladores', 'DTO', 'mapeo', 'Minimal APIs']),
    ('AJ-9', ['AJ-9', 'arranque', 'Program.cs', 'registro de servicios']),
    ('G1-N6', ['N6']),
    ('G2-CAB', ['Pruebas: unitarias, de integración y E2E', '8 unidades', 'N5']), ('G2-PREG', ['¿Qué prueba lleva cada capa?']),
    ('G2-TEMAS', ['Unitarias y dobles', 'Integración en proceso de la API', 'Integración contra PostGIS real',
                  'E2E y componentes', 'Del criterio al caso', 'Prueba en CI y como verificación de la spec']), ('G2-N6', ['N6']),
    ('G4-CAB', ['Agentes, orquestación, skills y memoria', '6 unidades', 'N11']),
    ('G4-PREG', ['¿El agente va a vivir dentro de mi aplicación o va a trabajar sobre mi proyecto?']),
    ('G4-TEMAS', ['Modelo, contexto y herramienta', 'Agente, subagente y orquestación', 'Skills y memoria']),
    ('G4-MARCOS-1', ['Construir con código', 'LangChain', 'OpenAI Agents SDK', 'Semantic Kernel', 'Microsoft Agent Framework']),
    ('G4-MARCOS-2', ['Organizar agentes de desarrollo', 'BMAD Method', 'Agent OS', 'Agent Skills']),
    ('G4-MON', ['Ejemplo común: el asistente de inspección de tramos']),
    ('G6-CAB', ['Capa de IA y aplicaciones conversacionales', '9 unidades', 'N12']),
    ('G6-PREG', ['¿Hace falta un modelo, y dónde vive la capa de IA?']),
    ('G6-TEMAS', ['Diseño conversacional: frontera, vocabulario y forma', '¿Qué sabe el modelo? La escalera de conocimiento',
                  '¿Qué puede hacer el modelo? Herramientas y aprobación', 'Probar y medir',
                  'Integración: el asistente de inspección en la aplicación vial']),
    ('AJ-4', ['AJ-4', 'servidor Ollama local', 'nube']),
    ('PAN-TIT', ['AJ-7 (guía 6)']),
    ('AJ-7', ['AJ-7', 'asistente', 'panel']),
    ('AJ-10', ['AJ-10', 'Cambio de adaptador', 'servidor Ollama local', 'Gemini', 'nivel gratuito', 'Claude por API']),
    ('G3-CAB', ['Desarrollo tradicional', '7 unidades', 'N7', 'foco B', 'Scrum']), ('G3-PREG', ['¿Qué problema queremos resolver?']),
    ('G3-TEMAS', ['Del problema al Product Goal', 'Épicas e historias', 'De la historia a la tarea', 'Backlog e incrementos',
                  'El Sprint', 'Hitos, dependencias y riesgos']), ('G3-N6', ['N6']), ('G3-N9', ['N9']),
    ('G5-CAB', ['SDD (Spec Kit)', '5 unidades', 'N8', 'foco C', 'Spec Kit']),
    ('G5-PREG', ['Una funcionalidad', 'con mi agente', 'un código que cumple la spec']),
    ('G5-TEMAS', UNIDADES_G5_CIUDAD + ['lámina LG-05E']),
    ('G5-N6', ['N6']), ('G6-N6', ['N6']),   # las insignias, control 14
    ('G8', ['8 · SDD en equipo', 'N14']), ('G8-N6', ['N6']),   # las unidades, control 13
    ('G7-CAB', ['Aplicaciones móviles con UICascaron', '8 unidades · N13']), ('AJ-2', ['AJ-2', 'nueva', 'espera a UICascaron']),
    ('G7-N6', ['N6']), ('G7-N9', ['N9']),
    ('G7-PREG', ['¿Cómo se registra un hallazgo sin señal y sin detenerse?']),
    ('G7-TEMAS', ['MAUI y Blazor WebAssembly en HybridWebView', 'Puente de capacidades', 'OTA firmada',
                  'Sin red, con outbox', 'Cámara, audio y GPS', 'Integrador: RelevamientoVial']),
    ('G7-PIE', ['Ruta RL-6: 1, 2, Entorno, Mapas y 7']),
    ('N6', ['Complemento · Entorno, contenedores, Git y CI', 'Git · contenedores · Compose desde cero · CI', '6 unidades', 'Lo usan las guías']),   # la lista, control 14
    ('N9', ['Complemento · Mapas y GIS', '5 unidades', 'QGIS · PostGIS · Leaflet · el tramo en el mapa', 'Lo usan las guías', 'ID-3']),   # la lista, control 14
    ('ID2', ['ID-2 · el caso completo por las dos líneas, B y C', 'Comparacion.md', 'PdC-6']),
    ('RUT', ['Rutas de lectura']), ('RUT-1-T', ['RL-1 · el novato: entra por el caso; 1, 2 y 3, después 4 y 5']),
    ('RUT-2-T', ['RL-2 · de tradicional a SDD: 1, 2, 4 y 5']), ('RUT-3-T', ['RL-3 · quien integra IA: 1, 2, 4 y 6']),
    ('RUT-6-T', ['RL-6 · app móvil de la PPS: 1, 2, Entorno, Mapas y 7']),
    ('ENT-PREG', ['Estoy acá → ¿qué aplico?']), ('ENT-T', ['La entrada del mapa conceptual']),
    ('INF', ['RL-5 · un tema suelto: por pregunta, a su sección dueña']),
    ('PAN-TIT', ['El panel V2 y su asistente conversacional', 'AJ-6 (guía 1) + AJ-7 (guía 6)']),
    ('PAN-PREG', ['¿Qué va a preguntar, con qué palabras, y qué queda afuera?']),
    ('PAN-MENU', ['Menú lateral']), ('PAN-BARRA', ['Barra superior · filtros · orden · botones']),
    ('PAN-GRILLA', ['Grilla de tramos · ABM · paginado · asistentes']), ('PAN-BUNDLE', ['bundle JS: mapa Leaflet']),
    ('PAN-CONSOLA', []), ('PAN-MARCO', []),
    ('CON-CAB', ['Cabecera · Solo lectura']), ('CON-CHIP', ['Chip de contexto: Tramos']), ('CON-LISTA', ['Lista del diálogo']),
    ('CON-TARJ', ['Tarjeta de respuesta · rótulo de origen']), ('CON-SUG', ['Sugerencias']),
    ('CON-COMP', ['Compositor · Enter envía']),
    ('PAN-SUP', ['Una conversación, tres superficies: lateral · hoja inferior · pantalla completa',
                 'Lo irreversible no se confirma en la consola']),
    # Z3, el tramo
    ('ORIGEN', []), ('ORIGEN-T', ['RL-1 entra por el caso']), ('Z3-TIT', ['El caso de estudio']),
    ('Z3-CASO', ['tiene que conocer el estado de sus caminos y puentes para planificar su mantenimiento']),
    ('ID1', ['ID-1 · el compromiso desde cero, por incrementos']), ('ID3', ['ID-3 · el tramo en el mapa']), ('CALZADA', []),
] + [('I%d' % i, ['I%d' % i]) for i in range(8)] + [
    ('E1', ['Alta de un tramo con superficie y consulta']), ('E2', ['Alta de un activo (bacheo) con catálogo']),
    ('E3', ['Edición de geometría desde QGIS']), ('E4', ['Demostración en otra computadora, desde cero']),
    ('E5', ['Relevamiento sin señal']), ('E6', ['Revisión en oficina']), ('E7', ['Del problema a las tareas del equipo']),
    ('PdC-1', ['PdC-1', 'Desde cero']), ('PdC-2', ['PdC-2', 'El panel pasa por la API']),
    ('PdC-3', ['PdC-3', 'Autor sin suplantación']), ('PdC-4', ['PdC-4', 'Dirección de dependencias']),
    ('PdC-5', ['PdC-5', 'Tramo en el mapa']), ('PdC-6', ['PdC-6', 'Dos métodos']), ('PdC-7', ['PdC-7', 'CI condicionada']),
    ('PdC-8', ['PdC-8', 'Captura sin conexión']),
    ('OBRADOR', ['Material práctico', 'ejemplos', 'con su salida',   # las cifras, control 12
                 'Las integraciones demostrativas', 'Las plantillas de cada guía']),
    # Z4, el método
    ('Z4-TIT', ['El método: cada concepto es una pregunta']),
    ('Z4-SUB', ['La respuesta deja el artefacto que lleva a la pregunta siguiente', 'N10 no es una guía']),
    ('COLB-T', ['Guía 3 · el mapa-simple']), ('COLC-T', ['Guía 5 · SDD con Spec Kit']),
    ('B-VUELTA', ['se realimenta']), ('C-VUELTA', ['deriva: vuelve a la spec']),
    ('U-N8.0', ['Lado a lado, sin puente: la guía 5 parte de una funcionalidad, no de una historia del Sprint']),
    ('B1-P', ['¿Qué problema queremos resolver?']), ('B1-A', ['Problema / Necesidad']),
    ('B2-P', ['¿Qué producto imaginamos para resolverlo?']), ('B2-A', ['Visión del negocio']),
    ('B3-P', ['¿Cuál es el gran objetivo del producto en esta etapa?']), ('B3-A', ['Product Goal']),
    ('B4-P', ['¿Qué grandes capacidades necesita el producto?']), ('B4-A', ['Épicas']),
    ('B5-P', ['¿Qué puede hacer un usuario concreto?']), ('B5-A', ['Historias de usuario']),
    ('B6-P', ['¿Qué trabajo de implementación hace falta?']), ('B6-A', ['Tareas técnicas']),
    ('B7-P', ['¿Qué trabajo conocido existe para hacer evolucionar el producto?']), ('B7-A', ['Product Backlog']),
    ('B8-P', ['¿Qué subconjunto de ese trabajo vamos a completar ahora?']), ('B8-A', ['Sprint Backlog']),
    # guía 5 (lámina 2.1): las preguntas de la LG-05E 1.2, literales (SK-1, SK-2, SK-4, SK-6, SK-8 y SK-9)
    ('C1-P', ['¿Qué principios valen para todas las funcionalidades del proyecto?']), ('C1-A', ['Constitución']),
    ('C2-P', ['¿Qué debe hacer la funcionalidad, y por qué, sin decir con qué?']), ('C2-A', ['Especificación', 'spec.md']),
    ('C3-P', ['¿Con qué stack y con qué diseño se construye, sin romper la constitución?']), ('C3-A', ['Plan', 'plan.md']),
    ('C4-P', ['¿En qué tareas, y en qué orden, se construye?']), ('C4-A', ['Tareas', 'tasks.md']),
    ('C5-P', ['¿Cómo se pasa de las tareas al código?']), ('C5-A', ['Código', 'implement']),
    ('C6-P', ['¿El código hace lo que dicen la spec, el plan y las tareas?']), ('C6-A', ['Converge', 'Converged', 'tareas nuevas']),
    # Z5, el corte
    ('Z5-TIT', ['El stack, en corte']), ('STK-IA', ['Microsoft.Extensions.AI', 'modelos locales (Ollama) o en la nube']),
    ('STK-1', ['Blazor Interactive Server para el panel']), ('STK-2', ['Web API REST con OpenAPI']),
    ('STK-3', ['EF Core · PostgreSQL con PostGIS']), ('STK-4', ['.NET 10 y C#']),
    ('STK-BQ-I', ['Contenedores: Docker Engine y Compose · Git y CI']), ('STK-BQ-D', ['QGIS · Leaflet con OpenStreetMap']),
    ('STK-MOVIL', ['Móvil (guía 7): MAUI y Blazor WebAssembly']), ('STK-PIE', ['Lo fija el Plan de Trabajo y las guías lo usan']),
    # Z6, leyenda y rótulo
    ('LEY-5-I', ['N6']),
    # placas RL de los tramos (revisión H2): las del haz y las de los pasillos de la columna 2
    ('PL-RL2-1', ['RL-2']), ('PL-RL3-1', ['RL-3']), ('PL-RL1-2', ['RL-1']), ('PL-RL2-2', ['RL-2']),
    ('PL-RL2-P1', ['RL-2']), ('PL-RL3-P1', ['RL-3']), ('PL-RL3-P2', ['RL-3']), ('PL-RL6-1', ['RL-6']),
    ('LEY', ['Leyenda', 'RL-4 · la PPS: según su plan, con las marcas PPS (no se traza)', 'i · RL-5', 'ciudad = guía',
             'satélite = guía que especializa otra', 'RL-1 y RL-2 llegan a la 8 por el camino corto de la 5',
             'parador = complemento', 'insignia N6/N9 = lo usa', 'cartel verde = pregunta', 'etiqueta 2.1 = ajuste de la 2.1',
             'franjas = en obra', 'mojón = incremento', 'señal = escenario', 'peaje = prueba de concepto',
             'puente = integración demostrativa', 'doble línea verde = mismo ejemplo']),
    ('SIG', ['Siglas', 'AJ ajuste de la revisión', 'RL ruta de lectura', 'E escenario', 'I incremento',
             'ID integración demostrativa', 'PdC prueba de concepto', 'N núcleo', 'U unidad',
             'SDD desarrollo guiado por especificaciones', 'ADR registro de decisión de arquitectura',
             'ABM alta, baja y modificación', 'DAL capa de acceso a datos', 'DAO objeto de acceso a datos',
             'DTO objeto de transferencia de datos',
             'TPH, TPT, TPC tabla por jerarquía, por tipo y por tipo concreto', 'E2E de punta a punta',
             'CI integración continua', 'CLI línea de comandos', 'OTA actualización por aire',
             'GIS sistema de información geográfica', 'PPS práctica profesional supervisada', 'API interfaz de programación',
             'IA inteligencia artificial', 'SDK kit de desarrollo', 'REST estilo de API web', 'V2 versión 2']),
    ('ROTULO', ['LC-00 · Lámina del conjunto', 'temario 2.1', 'lámina 2.2.1, 2026-12-12', 'A2 apaisado',
                'LC-00.def.json']),
]
CONEXIONES = ['C1', 'C2', 'C3-1', 'C3-2', 'C3-3', 'C4', 'C5', 'C6-2', 'C6-3', 'C7-1', 'C7-2', 'C8', 'C9', 'C10',
              'C11-B', 'C11-C', 'C12', 'VB', 'VC',
              'C13-1', 'C13-2', 'C13-3', 'C13-4',   # RL-6, desde la 2.0 de la lámina
              'C14']                                 # el camino corto de la 5 a su satélite, desde la 2.2
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LC00_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LC00_PRIVADOS', '').split(',') if t.strip()]
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|mnt|opt|srv)/', r'https?://']
TOL = 1.0
SATELITE_MAX = 40    # px: la satélite va pegada a su ciudad, con un camino corto, y lejos de las demás
VISIBLE_MIN = 40      # px de trazo a la vista entre los dos puertos de un tramo (revisión, H1 y H13)


def norm(s):
    return unicodedata.normalize('NFC', ' '.join(s.split()))


def texto_de(n):
    """Todo el texto de un nodo y sus hijos, tal como se dibujó."""
    out = []

    def rec(m):
        for t in L.textos:
            pass
        for p in m.get('texto', []):
            out.append(plano(p))
        for k in ('rotulo', 'letra', 'codigo'):
            if k in m:
                out.append(m[k])
        for h in m.get('hijos', []):
            rec(h)
    rec(n)
    return norm(' '.join(out)).replace('`', '').replace('**', '')


def plano(p):
    if isinstance(p, dict):
        return plano(p['t'])
    if isinstance(p, list):
        return ''.join(plano(x) for x in p)
    return p


def lum(hexa):
    h = hexa.lstrip('#')
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    # WCAG 2.1, definición de luminancia relativa (umbral 0.04045)
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def caja_real(t):
    x0, y0, x1, y1 = t['caja_txt']
    if t['rot']:
        cx, cy = t['cx'], t['cy']
        w, h = x1 - x0, y1 - y0
        return (cx - h / 2, cy - w / 2, cx + h / 2, cy + w / 2)
    return (x0, y0, x1, y1)


def inter(a, b, holgura=0.0):
    return (min(a[2], b[2]) - max(a[0], b[0]) > holgura) and (min(a[3], b[3]) - max(a[1], b[1]) > holgura)


def dentro(a, b, tol=TOL):
    return a[0] >= b[0] - tol and a[1] >= b[1] - tol and a[2] <= b[2] + tol and a[3] <= b[3] + tol


def main():
    global L
    L = lc00.maquetar(*([os.path.abspath(sys.argv[1])] if len(sys.argv) > 1 else []))
    fallas = {k: [] for k in ('inventario', 'texto', 'superposicion', 'conexiones', 'contraste', 'tamano',
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'privado',
                              'guia-5', 'cifras', 'satelite', 'insignias')}
    # 1. inventario
    for nid, frags in INVENTARIO:
        n = L.ids.get(nid)
        if n is None:
            fallas['inventario'].append('%s: no está en la definición' % nid)
            continue
        tx = texto_de(n)
        for f in frags:
            if norm(f) not in tx:
                fallas['inventario'].append('%s: falta «%s»' % (nid, f))
    # 2. texto dentro de su caja
    for t in L.textos:
        if not dentro(caja_real(t), t['limite']):
            cr, lim = caja_real(t), t['limite']
            exceso = max(cr[2] - lim[2], lim[0] - cr[0], cr[3] - lim[3], lim[1] - cr[1])
            fallas['texto'].append('%s: «%s» se sale %.0f px' % (
                t['nodo'], ''.join(s for s, _ in t['seg'])[:50], exceso))
    # 3. superposiciones: hermanas entre sí y cada hija dentro de su madre
    for n in L.formas:
        hijos = n.get('hijos', [])
        for h in hijos:
            if not h.get('sobre') and not dentro(h['_r'], n['_r']):
                fallas['superposicion'].append('%s se sale de %s' % (h.get('id', '?'), n.get('id', '?')))
        for i, a in enumerate(hijos):
            for b in hijos[i + 1:]:
                if a.get('sobre') or b.get('sobre'):
                    continue
                if inter(a['_r'], b['_r']):
                    fallas['superposicion'].append('%s y %s se superponen' % (a.get('id', '?'), b.get('id', '?')))
    zs = L.d['zonas']
    for i, a in enumerate(zs):
        for b in zs[i + 1:]:
            if inter(a['_r'], b['_r']):
                fallas['superposicion'].append('zonas %s y %s se superponen' % (a['id'], b['id']))
    # 4. conexiones
    vistos = set()
    for c in L.trazos:
        vistos.add(c['id'])
        for lado, punto in (('de', c['_p'][0]), ('a', c['_p'][-1])):
            nid = c.get(lado)
            if nid not in L.ids:
                fallas['conexiones'].append('%s: «%s» no existe' % (c['id'], nid))
                continue
            x0, y0, x1, y1 = L.ids[nid]['_r']
            px, py = punto
            if not (x0 - 2 <= px <= x1 + 2 and y0 - 2 <= py <= y1 + 2):
                fallas['conexiones'].append('%s: el extremo (%.0f, %.0f) no toca %s' % (c['id'], px, py, nid))
        if c['estilo'] not in L.d['trazos']:
            fallas['conexiones'].append('%s: estilo %s no definido' % (c['id'], c['estilo']))
    for cid in CONEXIONES:
        if cid not in vistos:
            fallas['conexiones'].append('%s: falta' % cid)
    # 5 y 6. contraste y tamaño
    for t in L.textos:
        for s, e in t['seg']:
            px = L.niveles[e['n']]
            if px < L.d['minimo_px']:
                fallas['tamano'].append('%s: «%s» a %s px' % (t['nodo'], s[:40], px))
            fg = L.color(e['color'])
            k = contraste(fg, t['fondo'])
            if k < 4.5:
                fallas['contraste'].append('%s: %s sobre %s = %.2f:1' % (t['nodo'], fg, t['fondo'], k))
    # 7. ninguna línea sobre un texto (segmentos engrosados a la mitad de su ancho + 4 px)
    for c in L.trazos:
        est = L.d['trazos'][c['estilo']]
        m = est['ancho'] / 2 + est.get('doble', 0) / 2 + 4
        for (ax, ay), (bx, by) in zip(c['_p'], c['_p'][1:]):
            seg = (min(ax, bx) - m, min(ay, by) - m, max(ax, bx) + m, max(ay, by) + m)
            for t in L.textos:
                if inter(seg, caja_real(t)):
                    fallas['linea-sobre-texto'].append('%s cruza «%s» (%s)' % (
                        c['id'], ''.join(s for s, _ in t['seg'])[:40], t['nodo']))
    # 8. lo marcado `sobre` no toca renglones ajenos (los propios y los de sus hijas no cuentan)
    def ids_de(n):
        out = {n.get('id', '?')}
        for h in n.get('hijos', []):
            out |= ids_de(h)
        return out
    for n in L.formas:
        if not n.get('sobre'):
            continue
        propios = ids_de(n)
        for t in L.textos:
            if t['nodo'] in propios:
                continue
            if inter(n['_r'], caja_real(t)):
                fallas['sobre-sin-texto'].append('%s toca «%s» (%s)' % (
                    n.get('id', '?'), ''.join(s for s, _ in t['seg'])[:40], t['nodo']))
    # 9. puertos: trazo visible entre los puertos de cada tramo, y puertos sin pisarse
    todos = []
    for c in L.trazos:
        ps = L.puertos(c)
        if not ps:
            continue
        largo = sum(((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5 for (ax, ay), (bx, by) in zip(c['_p'], c['_p'][1:]))
        visible = largo - ps[0][2] - ps[1][2]
        if visible < VISIBLE_MIN:
            fallas['puertos'].append('%s: %.0f px de trazo visible (mínimo %d)' % (c['id'], visible, VISIBLE_MIN))
        todos += [(c['id'], p) for p in ps]
    for i, (ca, (ax, ay, ar)) in enumerate(todos):
        for cb, (bx, by, br) in todos[i + 1:]:
            if ca != cb and ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5 < ar + br:
                fallas['puertos'].append('puertos de %s y %s se pisan en (%.0f, %.0f)' % (ca, cb, ax, ay))
    # 10. decoraciones internas contra el texto de su propia forma (las anota el dibujo)
    lc00.Dibujo(L).svg()
    for nid, r in L.decos:
        for t in L.textos:
            if t['nodo'] == nid and not t.get('deco') and inter(r, caja_real(t)):
                fallas['decoraciones'].append('%s: la decoración %s cruza «%s»' % (
                    nid, tuple(round(v) for v in r), ''.join(s for s, _ in t['seg'])[:40]))
    # 11. guía 5 rediseñada (lámina 2.1)
    if len(UNIDADES_G5) != 5:
        fallas['guia-5'].append('TR5 §2 no dio cinco unidades: %s' % UNIDADES_G5)
    for t in L.textos:
        tx = ''.join(s for s, _ in t['seg'])
        if re.search(r'dos niveles|une los dos descensos', tx, re.I):
            fallas['guia-5'].append('«%s» (%s)' % (tx[:50], t['nodo']))
        if re.match(r'(G5|COLC|C[1-6])(-|$)', t['nodo']) and 'asistente' in tx.lower():
            fallas['guia-5'].append('«asistente» en %s' % t['nodo'])
    # 12. cifras del temario y del repo, en el encabezado, la leyenda y el obrador
    k = cifras()
    esperado = {
        'Z0-CTA': ['%d guías' % k['guias'], '%d complementos' % k['complementos'], '%d unidades' % k['unidades']],
        'LEY-3': ['%d guías' % k['guias'], '%d unidades' % k['unidades']],
        'LEY-4': ['complemento (%d)' % k['complementos']],
        'OBRADOR': ['%d ejemplos' % k['ejemplos'], '%d con su salida' % k['con_salida']],
    }
    for nid, frags in esperado.items():
        tx = texto_de(L.ids[nid]) if nid in L.ids else ''
        for f in frags:
            if not re.search(r'(?<![\d.])' + re.escape(f), tx):
                fallas['cifras'].append('%s no dice «%s» (temario y repo)' % (nid, f))
    g5 = L.ids.get('G5')
    if g5 and any('N9' in texto_de(h) for h in g5.get('hijos', []) if h.get('tipo') == 'servicio'):
        fallas['cifras'].append('G5 lleva la insignia N9 y el temario no le pide ninguna U-N9')
    if 'N9' in L.ids and re.search(r'Lo usan las guías [^·]*\b5\b', texto_de(L.ids['N9'])):
        fallas['cifras'].append('el parador N9 nombra la guía 5')
    # 13. la guía 8, ciudad satélite de la 5 (o la contradicción declarada en la leyenda)
    g8 = L.ids.get('G8')
    ley = texto_de(L.ids['LEY']) if 'LEY' in L.ids else ''
    if g8 is None:
        if not re.search(r'guía 8[^·]*todavía no está dibujada', ley):
            fallas['satelite'].append('no hay G8 ni la línea de la leyenda que dice que la guía 8 todavía no está dibujada')
    else:
        def separacion(a, b):
            dx = max(0, b[0] - a[2], a[0] - b[2])
            dy = max(0, b[1] - a[3], a[1] - b[3])
            return (dx * dx + dy * dy) ** 0.5
        if g8.get('_padre') is not (g5 or {}).get('_padre'):
            fallas['satelite'].append('G8 no es hermana de G5')
        if g5 is None or separacion(g8['_r'], g5['_r']) > SATELITE_MAX:
            fallas['satelite'].append('G8 no toca a G5 (separación %.0f px; máximo %d)' % (
                separacion(g8['_r'], g5['_r']) if g5 else -1, SATELITE_MAX))
        for n in L.formas:
            if n.get('tipo') == 'ciudad' and n.get('id') not in ('G5', 'G8') and \
                    separacion(g8['_r'], n['_r']) <= SATELITE_MAX:
                fallas['satelite'].append('G8 toca a %s (%.0f px)' % (n['id'], separacion(g8['_r'], n['_r'])))
        if not any(c.get('de') == 'G5' and c.get('a') == 'G8' for c in L.trazos):
            fallas['satelite'].append('falta el camino de G5 a G8')
        t8 = texto_de(g8)
        for f in ['8', 'SDD en equipo', '%d unidades' % k['por_guia'].get(8, -1), 'N14']:
            if f not in t8:
                fallas['satelite'].append('G8 no dice «%s»' % f)
        if not any(h.get('tipo') == 'servicio' and 'N6' in texto_de(h) for h in g8.get('hijos', [])):
            fallas['satelite'].append('G8 sin la insignia N6')
        signo = [n for n in L.formas if n.get('icono') == 'satelite']
        if not signo or 'satélite = guía que especializa otra' not in ley:
            fallas['satelite'].append('la leyenda no tiene el signo de la ciudad satélite')
        if not re.search(r'llegan a la 8 por el camino corto de la 5', ley):
            fallas['satelite'].append('LEY-1 no dice cómo llega la ruta a la 8')
    # 14. insignias: la columna «Prerreq.» del temario, más las excepciones documentadas con su fuente
    pide = prerreq_complementos()
    doc, malas = insignias_documentadas(L.d)
    fallas['insignias'] += malas
    guias = sorted(x for x in k['por_guia'] if isinstance(x, int))
    usan = {c: set() for c in COMPLEMENTOS}
    for g in guias:
        ciudad = L.ids.get('G%d' % g)
        lleva = set()
        for h in (ciudad or {}).get('hijos', []):
            if h.get('tipo') == 'servicio':
                lleva |= {c for c in COMPLEMENTOS if c == texto_de(h)}
        for c in COMPLEMENTOS:
            filas = pide.get(g, {}).get(c, [])
            debe = bool(filas) or (g, c) in doc
            if debe:
                usan[c].add(g)
            if debe and c not in lleva:
                fallas['insignias'].append('G%d no lleva %s y la pide %s' % (
                    g, c, ', '.join('%s (temario L%d)' % f for f in filas) if filas else doc[(g, c)]))
            if c in lleva and not debe:
                fallas['insignias'].append('G%d lleva %s y ni la columna «Prerreq.» ni una excepción documentada la piden'
                                           % (g, c))
    for c in COMPLEMENTOS:
        tx = texto_de(L.ids[c]) if c in L.ids else ''
        m = re.search(r'Lo usan las guías ([^·]*)', tx)
        dice = {int(x) for x in re.findall(r'\d+', m.group(1))} if m else set()
        if dice != usan[c]:
            fallas['insignias'].append('el parador %s dice las guías %s y las insignias son %s' % (
                c, sorted(dice), sorted(usan[c])))
    # privado
    # sin la lista, el control no corrió, y eso es rojo, no verde.
    if not PROHIBIDO:
        fallas['privado'].append('LC00_PRIVADOS vacía: sin la lista de términos el control no corrió')
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LC-00 · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
        len(L.formas), len(L.textos), len(L.trazos), len(INVENTARIO)))
    for k, v in fallas.items():
        total += len(v)
        print('  %-18s %s' % (k, 'ok' if not v else '%d FALLAS' % len(v)))
        for x in v[:60]:
            print('      - ' + x)
    print('== verificación: %s' % ('verde' if total == 0 else 'ROJO (%d)' % total))
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
