#!/usr/bin/env python3
"""LG-05E 1.3 · verificador de la pizarra «C · SDD (Spec Kit)».

Copia adaptada de LG-05-Desarrollo-Con-SDD/Generadores/verificar_lg05.py (2.0).
Importa lg05e.py y usa la misma maquetación: lo que se dibuja es lo que se
verifica. Sale con 1 si algún control da rojo.

Uso:  python3 Generadores/verificar_lg05e.py [--def <otra.def.json>]
      (desde LG-05E-SDD-Estandar; --def sirve para las pruebas aisladas)

Controles (carta 018 §1 y §3, carta 028 §0, §1 y §3.6):
 1. Cobertura: los pasos son los de la tabla de la §2 de la investigación de
    Spec Kit (SK-0 a SK-9), en su orden y sin sobrantes; cada paso nombra su
    comando, y lleva «(opcional)» si y sólo si la tabla lo marca así.
 2. Molde del mapa-simple: frase de arco; por paso, pregunta, artefacto en el
    centro y ejemplo a la derecha; ramas, notas, malo frente a bueno, lista
    dentro de un artefacto, vuelta «se realimenta» y remisiones. Además, el
    mapa de la estructura: las seis capas (la primera, quién orquesta) y las
    variantes de Spec Kit, Kiro y BMAD.
 3. Texto dentro de su caja o de su columna, y dentro del lienzo.
 4. Superposiciones: ningún bloque pisa a otro y ningún renglón pisa a otro.
 5. Conexiones: cada flecha une ids que existen y sus extremos tocan las cajas.
 6. Contraste WCAG >= 4,5:1 de cada renglón contra su fondo.
 7. Ningún texto bajo 22 px (carta 018 §1: cuerpo de 22 px como mínimo).
 8. Ninguna línea cruza un renglón.
 9. Lo ILUSTRATIVO: todo ejemplo sin fuente lleva la marca.
10. Lo privado: IP, rutas de máquina y URL siempre; además, los términos de la
    variable LG05E_PRIVADOS, separados por comas (la lista no se escribe acá).
11. El rótulo dice lo que pide la carta 018 §3, con el id y la fecha de esta.
12. Sin puente a Scrum ni equipo (carta 028 §0): ni Scrum, ni Sprint, ni
    Backlog, ni historia elegida, ni épica, ni Product Goal; «equipo» sólo en
    una remisión a la guía 8 (SDD en equipo).
13. (1.1, carta 029 §1.2) Ids de tema: cada concepto lleva un id T-N8.k.j, y
    todo id T-N8.k.j de la hoja está en la §2 del trazado de la guía (TR5).
14. (1.1, carta 029 §1.1) Lo que dice el temario: la parte de cada paso es la
    de los temas de ese paso en TR5 §2; converge no «verifica» ni corre
    pruebas; si la hoja nombra «uv tool install specify-cli», fija la versión
    con --from …@vX.Y.Z.
15. (1.1, carta 029 §1.3) La zona de contraste SDLC ↔ SDD: una tabla con las
    siete filas del esquema, la fila de las pruebas dice que choca con Spec
    Kit, y la fuente nombra el video, el canal y la fecha.
16. (1.2, carta 032 §1) El árbol del proyecto coincide con sus fuentes y con
    la nota de fuentes (NR/Lamina-LG-05E.v1-3.md desde la 1.3):
    a. están las piezas que pide la carta (.specify/, memory/, constitution.md,
       templates/, scripts/, la carpeta del agente, specs/, los ocho de la
       funcionalidad, src/ con las seis capas de la guía 1 y tests/), y
       spec.md, plan.md, tasks.md y constitution.md traen sus partes;
    b. cada referencia «SK:ruta:línea» abre en el clon de Spec Kit v1.4.9
       (LG05E_SPECKIT, commit 37ab63b) y cada texto buscado está a ±5 líneas;
       las «RG:» abren en el repo de las guías (LG05E_RG);
    c. cada nombre (y cada parte literal) sale de lo que se abrió; si no, el
       nodo lleva «ILUSTRATIVO» (o una carpeta de arriba que lo extiende con
       marca_hijos: src/ y tests/), y todo lo que viene de RG lo lleva;
    d. lo que lista una carpeta del clon (templates/, scripts/bash/ y los
       comandos) está completo, ni más ni menos;
    e. la etiqueta SK de cada pieza es la de los comandos que cita (SK-0 para
       el código de init; las partes, también por su plantilla), y sólo ésa;
       si no cita ninguno, sale de una lista de carpeta o de RG y lleva la
       etiqueta de su carpeta;
    f. la nota de fuentes nombra cada archivo de origen y cada pieza del árbol
       (salvo las que se contrastan con una carpeta entera), y no cita
       archivos de Spec Kit que el árbol no usa;
    g. (1.3, carta 034 §2.1) lo que deja specify init está completo, ni más ni
       menos: los archivos del árbol bajo .specify/ que llevan SK-0 son los del
       inventario de las pruebas de Spec Kit («Every file produced by specify
       init --integration <key> --script sh»: _expected_files, en
       tests/integrations/test_integration_base_skills.py, con la integración y
       los scripts de arbol.inventario), y las skills que nombra el árbol son
       las de _SKILL_COMMANDS. El 16d compara con las carpetas del clon, y por
       eso no veía lo que init suma desde su código (NR/Verificacion-3.md).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg05e as lg05  # noqa: E402

INVESTIGACION = os.path.normpath(os.path.join(lg05.RAIZ, '..', '..', 'Bitacoras-Redaccion', 'Guias',
                                              '05-Desarrollo-Con-SDD', 'Notas', 'Rediseno',
                                              'SpecKit.investigacion.md'))
ROTULO = 'LG-05E 1.5 · pizarra · 2026-12-12'
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG05E_PRIVADOS', '').split(',') if t.strip()]
CAPAS = ['quién orquesta', 'persona', 'agente', 'prompts estructurados y skills', 'constitución',
         'artefactos en el repo']
VARIANTES = ['Spec Kit', 'Kiro', 'BMAD']
SCRUM = ['scrum', 'sprint', 'backlog', 'historia elegida', 'épica', 'product goal']
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|mnt|opt|srv)/', r'https?://']
TOL = 1.0
CUERPO_MIN = 22
TRAZADO = os.path.normpath(os.path.join(lg05.RAIZ, '..', '..', 'Bitacoras-Redaccion', 'Guias',
                                        '05-Desarrollo-Con-SDD', 'Trazado.md'))
# 1.2: el árbol del proyecto (control 16)
SPECKIT = os.environ.get('LG05E_SPECKIT', '')
SPECKIT_COMMIT = '37ab63b'
RG = os.environ.get('LG05E_RG', os.path.normpath(os.path.join(lg05.RAIZ, *(['..'] * 8),
                                                              'Documetacion.Referencia-GuiasEstudio')))
NOTA = os.environ.get('LG05E_NOTA', os.path.normpath(os.path.join(
    lg05.RAIZ, '..', '..', 'Bitacoras-Redaccion', 'Guias', '05-Desarrollo-Con-SDD', 'Notas', 'Rediseno',
    'Lamina-LG-05E.v1-3.md')))
VENTANA = 5
REQUERIDOS = ['.specify/', 'memory/', 'constitution.md', 'templates/', 'scripts/', 'skills/', 'specs/', 'spec.md',
              'plan.md', 'research.md', 'data-model.md', 'contracts/', 'quickstart.md', 'checklists/', 'tasks.md',
              'src/', 'tests/']
CON_PARTES = {'spec.md': 5, 'plan.md': 5, 'tasks.md': 5, 'constitution.md': 3}
CAPAS_GUIA1 = ['Domain', 'Application', 'Infrastructure', 'Contracts', 'WebAPI', 'Panel']
# init no copia vscode-settings.json (shared_infra.py:451): no va en .specify/templates/
EXCLUIDOS = {'templates': {'vscode-settings.json'}}
PLANTILLA_COMANDO = {'spec': 'specify', 'plan': 'plan', 'tasks': 'tasks', 'checklist': 'checklist',
                     'constitution': 'constitution'}
SDLC = ['planificación', 'análisis de requisitos', 'diseño', 'desglose', 'implementación', 'pruebas',
        'mantenimiento']


def lum(hexa):
    h = hexa.lstrip('#')
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    # WCAG 2.1, definición de luminancia relativa (umbral 0.04045)
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def inter(a, b, h=0.0):
    return a[0] < b[2] - h and b[0] < a[2] - h and a[1] < b[3] - h and b[1] < a[3] - h


def seg_cruza(p, q, caja):
    """Un segmento horizontal o vertical, ¿entra en la caja?"""
    x0, y0, x1, y1 = caja
    if abs(p[1] - q[1]) < 0.01:      # horizontal
        y = p[1]
        a, b = sorted((p[0], q[0]))
        return y0 < y < y1 and a < x1 and b > x0
    if abs(p[0] - q[0]) < 0.01:      # vertical
        x = p[0]
        a, b = sorted((p[1], q[1]))
        return x0 < x < x1 and a < y1 and b > y0
    return False


def pasos_de_la_investigacion():
    """Filas «| SK-k | `comando` (opcional)? | …» de la §2 de la investigación."""
    with open(INVESTIGACION, encoding='utf-8') as fh:
        t = fh.read()
    ini = t.index('\n## 2.')
    fin = t.index('\n## 3.', ini)
    filas = re.findall(r'^\| (SK-\d+) \| `([^`]+)`([^|]*)\|', t[ini:fin], re.M)
    return [(i, c.split(' ')[-1] if c.startswith('/') else c, 'opcional' in resto) for i, c, resto in filas]


def temas_del_trazado(ruta=TRAZADO):
    """Ids T-N8.k.j de la §2 del trazado, con la parte en que los pone (1 o 2)."""
    with open(ruta, encoding='utf-8') as fh:
        t = fh.read()
    ini = t.index('\n## 2.')
    fin = t.index('\n## 3.', ini)
    parte, ids = None, {}
    for li in t[ini:fin].splitlines():
        m = re.match(r'^\*Parte (\d)', li)
        if m:
            parte = int(m.group(1))
        m = re.match(r'^\s+- (T-N8\.\d+\.\d+) ', li)
        if m and parte:
            ids[m.group(1)] = parte
    return ids


def abrir_ref(ref):
    """«SK:ruta[:línea]» o «RG:ruta[:línea]» -> (ruta completa, línea o None)."""
    origen, resto = ref.split(':', 1)
    m = re.match(r'^(.+?)(?::(\d+))?$', resto)
    base = SPECKIT if origen == 'SK' else RG
    return origen, m.group(1), os.path.join(base, m.group(1)), int(m.group(2)) if m.group(2) else None


def texto_ref(ref):
    """El texto que la referencia abre: la ventana de ±VENTANA líneas, el
    archivo entero si no da línea, o la lista de la carpeta."""
    origen, rel, full, linea = abrir_ref(ref)
    if os.path.isdir(full):
        return 'dir', sorted(x for x in os.listdir(full) if os.path.isfile(os.path.join(full, x)))
    with open(full, encoding='utf-8') as fh:
        lineas = fh.read().splitlines()
    if linea is None:
        return 'archivo', '\n'.join(lineas)
    if linea > len(lineas):
        raise ValueError('la línea %d no existe (%d)' % (linea, len(lineas)))
    return 'archivo', '\n'.join(lineas[max(0, linea - 1 - VENTANA):linea + VENTANA])


def inventario_init(inv_def):
    """(1.3) El inventario de specify init, leído de las pruebas de Spec Kit:
    las rutas bajo .specify/ de _expected_files para la integración y los
    scripts pedidos, y los comandos de _SKILL_COMMANDS. No copia la lista."""
    origen, rel, full, linea = abrir_ref(inv_def['ref'])
    with open(full, encoding='utf-8') as fh:
        lineas = fh.read().splitlines()
    ini = [k for k, li in enumerate(lineas) if 'def _expected_files' in li]
    if len(ini) != 1 or linea is None or abs(ini[0] + 1 - linea) > VENTANA:
        raise ValueError('_expected_files no está a ±%d líneas de %s' % (VENTANA, inv_def['ref']))
    fin = [k for k, li in enumerate(lineas) if k > ini[0] and 'return sorted(files)' in li]
    if not fin:
        raise ValueError('_expected_files sin su return')
    if not any('Every file produced by specify init' in li for li in lineas):
        raise ValueError('las pruebas no dicen «Every file produced by specify init»')
    bloque = '\n'.join(lineas[ini[0]:fin[0]])
    rutas = [r.replace('{self.KEY}', inv_def['integracion']) for r in re.findall(r'f?"(\.specify/[^"]+)"', bloque)]
    fuera = '/scripts/powershell/' if inv_def['script'] == 'sh' else '/scripts/bash/'
    rutas = {r for r in rutas if fuera not in r}
    m = re.search(r'_SKILL_COMMANDS = \[(.*?)\]', '\n'.join(lineas), re.S)
    comandos = set(re.findall(r'"(\w+)"', m.group(1))) if m else set()
    return rel, rutas, comandos


def nombre_en(nombre, textos):
    """Cada tramo del nombre (separado por «/» o « · ») aparece en lo abierto;
    «<…>» vale por cualquier cosa."""
    tramos = [t for t in re.split(r'/|\s·\s', nombre) if t.strip()]
    junto = '\n'.join(textos)
    for t in tramos:
        pat = re.escape(t.strip())
        pat = re.sub(r'\\<[^>]*\\>|<[^>]*>', '.+?', pat)
        if not re.search(pat, junto):
            return t
    return None


def main():
    ruta = sys.argv[sys.argv.index('--def') + 1] if '--def' in sys.argv else lg05.DEF
    p = lg05.maquetar(ruta)
    d = p.d
    rojo = []

    def falla(control, msg):
        rojo.append('%s: %s' % (control, msg))

    # 1. Cobertura ---------------------------------------------------------
    inv = pasos_de_la_investigacion()
    ids_inv = [i for i, _, _ in inv]
    if len(inv) < 2:
        falla('1 cobertura', 'no se leyó la tabla de la §2 de la investigación')
    orden = [paso['id'] for paso in d['pasos']]
    if orden != ids_inv:
        falla('1 cobertura', 'pasos %s, investigación %s' % (orden, ids_inv))
    cabeza = {}
    for paso in d['pasos']:
        for f in paso['filas']:
            for it in f.get('izq', []):
                if it['t'] == 'paso':
                    cabeza.setdefault(paso['id'], []).append(it)
    for i, cmd, opc in inv:
        ps = cabeza.get(i, [])
        if len(ps) != 1 or ps[0]['id'] != i:
            falla('1 cobertura', '%s: %d cabezas de paso con ese id' % (i, len(ps)))
            continue
        nombre = ps[0]['nombre']
        if cmd not in nombre:
            falla('1 cobertura', '%s no nombra su comando %s' % (i, cmd))
        if opc != ('(opcional)' in nombre):
            falla('1 cobertura', '%s: «(opcional)» no coincide con la investigación' % i)
    sobrantes = [k for k in cabeza if k not in ids_inv]
    if sobrantes:
        falla('1 cobertura', 'ids que no están en la investigación: %s' % sobrantes)
    unidades = ids_inv
    temas = [e for e in p.elementos if e['t'] == 'tema']

    # 2. Molde -------------------------------------------------------------
    tipos = [e['t'] for e in p.elementos]
    if not any(e['id'] == 'ARCO' for e in p.elementos):
        falla('2 molde', 'falta la frase del arco')
    for paso in d['pasos']:
        its = {c: [it for f in paso['filas'] for it in f.get(c, [])] for c in ('izq', 'cen', 'der')}
        if not any(it['t'] == 'paso' and it.get('pregunta') for it in its['izq']):
            falla('2 molde', '%s sin «Paso n» y su pregunta' % paso['id'])
        if not any(it['t'] == 'artefacto' for it in its['cen']):
            falla('2 molde', '%s sin artefacto en el centro' % paso['id'])
        if not any(it['t'] in ('ejemplo', 'tabla', 'malobueno') for it in its['der']):
            falla('2 molde', '%s sin ejemplo a la derecha' % paso['id'])
    for t, nombre in (('rama', 'ramas'), ('nota', 'notas'), ('malobueno', 'malo frente a bueno'),
                      ('remisiones', 'remisiones')):
        if t not in tipos:
            falla('2 molde', 'faltan %s' % nombre)
    if not any(e['t'] == 'artefacto' and len(e['item'].get('lineas', [])) >= 3 for e in p.elementos):
        falla('2 molde', 'ningún artefacto lleva su lista')
    if not d['vueltas'] or not any('se realimenta' in t['texto'] for t in p.textos):
        falla('2 molde', 'falta la vuelta «se realimenta»')
    capas = [e['item'] for e in p.elementos if e['t'] == 'capas']
    if len(capas) != 1:
        falla('2 molde', 'falta el mapa de la estructura (una zona «capas»)')
    else:
        nombres = [c['nombre'].lower() for c in capas[0]['capas']]
        for k, cap in enumerate(CAPAS):
            if not any(cap in n for n in nombres):
                falla('2 molde', 'falta la capa «%s»' % cap)
        if not nombres or 'orquesta' not in nombres[0]:
            falla('2 molde', 'la primera capa no es quién orquesta')
    tablas = [e['item'] for e in p.elementos if e['t'] == 'tabla' and e['columna'].startswith('mapa')]
    primeras = [f[0] for tb in tablas for f in tb['filas']]
    for v in VARIANTES:
        if not any(x.startswith(v) for x in primeras):
            falla('2 molde', 'falta la variante %s en el mapa' % v)

    # 3. Texto dentro ------------------------------------------------------
    for t in p.textos:
        a, b = t['limite']
        x0, y0, x1, y1 = t['caja']
        if x0 < a - TOL or x1 > b + TOL:
            falla('3 texto', '«%s» se sale %.0f px' % (t['texto'], max(a - x0, x1 - b)))
        if x0 < 0 or x1 > p.W or y1 > p.H:
            falla('3 texto', '«%s» fuera del lienzo' % t['texto'])
    for f in p.formas:
        fx0, fy0, fx1, fy1 = f['caja']
        if f['clase'] in ('artefacto', 'nota', 'banda-caja', 'capa', 'rama-caja', 'remision', 'rotulo',
                          'etiqueta', 'arbol-archivo'):
            for t in p.textos:
                x0, y0, x1, y1 = t['caja']
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                if fx0 < cx < fx1 and fy0 < cy < fy1:
                    if x0 < fx0 - TOL or x1 > fx1 + TOL or y0 < fy0 - TOL or y1 > fy1 + TOL:
                        falla('3 texto', '«%s» se sale de su caja %s' % (t['texto'], f['id'] or f['clase']))

    # 4. Superposiciones ---------------------------------------------------
    el = p.elementos
    for i in range(len(el)):
        for j in range(i + 1, len(el)):
            if inter(el[i]['caja'], el[j]['caja'], 0.5):
                falla('4 superposición', '%s/%s con %s/%s' % (el[i]['t'], el[i]['id'], el[j]['t'], el[j]['id']))
    tx = p.textos
    for i in range(len(tx)):
        for j in range(i + 1, len(tx)):
            if inter(tx[i]['caja'], tx[j]['caja'], 0.5):
                falla('4 superposición', 'renglones «%s» y «%s»' % (tx[i]['texto'], tx[j]['texto']))
    cajas_banda = list(p.banda.values())
    for i in range(len(cajas_banda)):
        for j in range(i + 1, len(cajas_banda)):
            if inter(cajas_banda[i], cajas_banda[j]):
                falla('4 superposición', 'cajas de la banda %d y %d' % (i, j))

    # 5. Conexiones --------------------------------------------------------
    cajas = dict(p.artefactos)
    cajas.update(p.banda)

    def toca(pt, c, h=4.0):
        x, y = pt
        return c[0] - h <= x <= c[2] + h and c[1] - h <= y <= c[3] + h
    n_con = 0
    for t in p.trazos:
        if t['clase'] in ('cadena', 'cadena-banda'):
            a, b = t['id'].split('>')
            if a not in cajas or b not in cajas:
                falla('5 conexiones', '%s apunta a un id que no existe' % t['id'])
                continue
            if not toca(t['puntos'][0], cajas[a]) or not toca(t['puntos'][-1], cajas[b]):
                falla('5 conexiones', '%s no toca sus cajas' % t['id'])
            n_con += 1
        if t['clase'] == 'vuelta':
            v = [x for x in d['vueltas'] if x['id'] == t['id']][0]
            if not toca(t['puntos'][0], cajas[v['desde']]) or not toca(t['puntos'][-1], cajas[v['hasta']]):
                falla('5 conexiones', '%s no toca sus cajas' % t['id'])
            n_con += 1
    # 2.0 (Revisión H2): un trazo de la cadena no atraviesa una caja de artefacto
    # que no sea uno de sus extremos (la flecha no dice «esta caja produce aquella»
    # pasando por encima de otra).
    for t in p.trazos:
        if t['clase'] != 'cadena':
            continue
        extremos = set(t['id'].split('>'))
        for a, b in zip(t['puntos'], t['puntos'][1:]):
            for k, c in p.artefactos.items():
                if k in extremos:
                    continue
                if seg_cruza(a, b, (c[0] + 1, c[1] + 1, c[2] - 1, c[3] - 1)):
                    falla('5 conexiones', '%s atraviesa la caja %s' % (t['id'], k))
    if p.orden_art and p.orden_art[0] != d['bajada']['entrada']:
        falla('5 conexiones', 'la cadena no arranca en la funcionalidad')
    if len(p.orden_art) < 2:
        falla('5 conexiones', 'la cadena de artefactos tiene menos de dos cajas')

    # 6. Contraste ---------------------------------------------------------
    peor = 99
    for t in p.textos:
        c = contraste(t['color'], t['fondo'])
        peor = min(peor, c)
        if c < 4.5:
            falla('6 contraste', '«%s» %.2f:1' % (t['texto'], c))

    # 7. Tamaño ------------------------------------------------------------
    for t in p.textos:
        if t['px'] < CUERPO_MIN:
            falla('7 tamaño', '«%s» a %s px' % (t['texto'], t['px']))

    # 8. Líneas sobre texto ------------------------------------------------
    for tr in p.trazos:
        pts = tr['puntos']
        for a, b in zip(pts, pts[1:]):
            for t in p.textos:
                x0, y0, x1, y1 = t['caja']
                if seg_cruza(a, b, (x0 + 1, y0 + 3, x1 - 1, y1 - 3)):
                    falla('8 líneas', '%s cruza «%s»' % (tr['id'] or tr['clase'], t['texto']))

    # 9. ILUSTRATIVO -------------------------------------------------------
    for e in p.elementos:
        it = e['item']
        if it['t'] in ('ejemplo', 'malobueno') and not it.get('fuente'):
            if 'ILUSTRATIVO' not in (it.get('marca') or ''):
                falla('9 ilustrativo', 'ejemplo sin fuente ni marca: %s' % (it.get('rotulo') or it.get('malo')))

    # 10. Privado ----------------------------------------------------------
    # 1163 (errata 2.1.3 §3): sin la lista, el control no corrió: rojo.
    if not PROHIBIDO:
        falla('10 privado', 'LG05E_PRIVADOS vacía: sin la lista de términos el control no corrió')
    todo = [t['texto'] for t in p.textos]
    for s in todo:
        for pat in PATRONES:
            if re.search(pat, s):
                falla('10 privado', 'patrón %s en «%s»' % (pat, s))
        for w in PROHIBIDO:
            if w in s.lower():
                falla('10 privado', 'término privado en «%s»' % s)

    # 11. Rótulo -----------------------------------------------------------
    if d['pie']['rotulo'] != ROTULO:
        falla('11 rótulo', 'dice «%s»' % d['pie']['rotulo'])

    # 12. Sin puente a Scrum ni equipo --------------------------------------
    remisiones = set()
    for e in p.elementos:
        if e['t'] == 'remisiones':
            remisiones.update(e['item']['items'])
    for t in p.textos:
        s = t['texto'].lower()
        for w in SCRUM:
            if re.search(r'\b%s' % re.escape(w), s):
                falla('12 sin puente', '«%s» en «%s»' % (w, t['texto']))
        if re.search(r'\bequipos?\b', s):
            if not any(t['texto'] in r and re.search(r'→ guía 8\b', r) for r in remisiones):
                falla('12 sin puente', '«equipo» fuera de la remisión a la guía 8: «%s»' % t['texto'])

    # 13. Ids de tema (1.1) -------------------------------------------------
    tr = temas_del_trazado(os.environ.get('LG05E_TRAZADO', TRAZADO))
    if len(tr) < 10:
        falla('13 ids', 'no se leyeron los temas de la §2 del trazado (%d)' % len(tr))
    for e in temas:
        tid = e['item'].get('id') or ''
        if not re.fullmatch(r'T-N8\.\d+\.\d+', tid):
            falla('13 ids', 'el concepto «%s» no lleva id de tema' % e['item']['titulo'])
    for t in p.textos:
        for tid in re.findall(r'T-N8\.\d+\.\d+', t['texto']):
            if tid not in tr:
                falla('13 ids', '%s no está en la §2 del trazado: «%s»' % (tid, t['texto']))

    # 14. Lo que dice el temario (1.1) --------------------------------------
    for paso in d['pasos']:
        its = [it for f in paso['filas'] for it in f.get('izq', [])]
        cab = [it for it in its if it['t'] == 'paso']
        partes = {tr[it['id']] for it in its if it['t'] == 'tema' and it.get('id') in tr}
        if cab and len(partes) == 1:
            n = partes.pop()
            if not cab[0]['parte'].startswith('Parte %d' % n):
                falla('14 temario', '%s dice «%s», y sus temas son de la parte %d' % (paso['id'], cab[0]['parte'], n))
    for t in p.textos:
        s = t['texto'].lower()
        if re.search(r'converge\s+(verifica|valida|prueba|corre las pruebas|ejecuta)', s):
            falla('14 temario', 'converge no verifica ni corre pruebas: «%s»' % t['texto'])
    for e in p.elementos:
        it = e['item']
        cuerpo = ' '.join(str(it.get(k, '')) for k in ('cita', 'texto'))
        if 'uv tool install specify-cli' in cuerpo and not re.search(r'--from\s+git\+[^\n]*@v\d', cuerpo):
            falla('14 temario', 'la instalación no fija la versión (--from …@vX.Y.Z)')

    # 15. Contraste SDLC ↔ SDD (1.1) ----------------------------------------
    cts = [e['item'] for e in p.elementos if e['t'] == 'tabla' and e['columna'].startswith('contraste')]
    if len(cts) != 1:
        falla('15 contraste', 'falta la tabla SDLC ↔ SDD en la zona de contraste')
    else:
        primeras = [f[0].lower() for f in cts[0]['filas']]
        if len(primeras) != len(SDLC):
            falla('15 contraste', '%d filas, el esquema da %d' % (len(primeras), len(SDLC)))
        for k, w in enumerate(SDLC):
            if not any(x.startswith(w) for x in primeras):
                falla('15 contraste', 'falta la fila «%s»' % w)
        pr = [f for f in cts[0]['filas'] if f[0].lower().startswith('pruebas')]
        if pr and not ('choca' in pr[0][-1].lower() and 'no corre pruebas' in pr[0][-1].lower()):
            falla('15 contraste', 'la fila de las pruebas no dice que choca con Spec Kit')
    fte = [t['texto'] for t in p.textos if t['texto']]
    bloque = ' '.join(e['item'].get('texto', '') for e in p.elementos if e['columna'].startswith('contraste'))
    for w in ('video', 'MoureDev', '2026'):
        if w not in bloque:
            falla('15 contraste', 'la fuente del esquema no dice «%s»' % w)

    # 16. El árbol del proyecto (1.2) ----------------------------------------
    n_nodos = n_partes = n_refs = n_init = 0
    arb = d.get('arbol')
    if not arb:
        falla('16 árbol', 'falta la columna del árbol del proyecto')
    else:
        nodos = arb['nodos']
        n_nodos = len(nodos)
        paso_de = {cmd.split('.')[-1]: i for i, cmd, _ in inv if cmd.startswith('/speckit.')}
        validos = set(ids_inv)
        # a. piezas que pide la carta
        for req in REQUERIDOS:
            if not any(n['nombre'].startswith(req) or n['nombre'].endswith(req) for n in nodos):
                falla('16 árbol', 'falta «%s»' % req)
        for nom, minimo in CON_PARTES.items():
            nn = [n for n in nodos if n['nombre'] == nom]
            if not nn or len(nn[0].get('partes', [])) < minimo:
                falla('16 árbol', '%s con menos de %d partes' % (nom, minimo))
        # padres, para heredar la marca y para listar hijos
        padres, pila = [], []
        for k, n in enumerate(nodos):
            while pila and nodos[pila[-1]]['nivel'] >= n['nivel']:
                pila.pop()
            padres.append(pila[-1] if pila else None)
            pila.append(k)

        def ilustrativo(k):
            """La marca vale para el nodo; para lo de adentro, sólo si el nodo
            la extiende (marca_hijos: src/ y tests/, que vienen de la guía 1)."""
            if 'ILUSTRATIVO' in (nodos[k].get('marca') or ''):
                return True
            k = padres[k]
            while k is not None:
                if 'ILUSTRATIVO' in (nodos[k].get('marca') or '') and nodos[k].get('marca_hijos'):
                    return True
                k = padres[k]
            return False
        src = [k for k, n in enumerate(nodos) if n['nombre'] == 'src/']
        hijos_src = [nodos[k]['nombre'] for k in range(len(nodos)) if src and padres[k] == src[0]]
        for capa in CAPAS_GUIA1:
            if not any(h.rstrip('/').endswith('.' + capa) for h in hijos_src):
                falla('16 árbol', 'src/ no trae la capa %s de la guía 1' % capa)
        # b, c, e. referencias, nombres y etiquetas
        if not SPECKIT or not os.path.isdir(SPECKIT):
            falla('16 árbol', 'falta el clon de Spec Kit v1.4.9 (LG05E_SPECKIT)')
        else:
            import subprocess
            head = subprocess.run(['git', '-C', SPECKIT, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout
            if not head.startswith(SPECKIT_COMMIT):
                falla('16 árbol', 'el clon no está en v1.4.9 (%s): HEAD %s' % (SPECKIT_COMMIT, head.strip()[:7]))
        usados = set()

        def revisar(dueno, pieza, es_parte, k):
            textos, mapeados, hay_rg, solo_listas = [], set(), False, True
            for f in pieza.get('fuentes', []):
                origen, rel, full, linea = abrir_ref(f['ref'])
                usados.add((origen, rel))
                hay_rg = hay_rg or origen == 'RG'
                solo_listas = solo_listas and (origen == 'RG' or os.path.isdir(full))
                try:
                    tipo, txt = texto_ref(f['ref'])
                except (OSError, ValueError) as ex:
                    falla('16 árbol', '%s: no abre %s (%s)' % (dueno, f['ref'], ex))
                    continue
                if tipo == 'dir':
                    for b in f['busca']:
                        if b not in txt:
                            falla('16 árbol', '%s: %s no está en %s' % (dueno, b, f['ref']))
                    if len(f['busca']) > 1:
                        pref = sorted({os.path.splitext(b)[1] for b in f['busca']})
                        todos = {x for x in txt if os.path.splitext(x)[1] in pref}
                        if todos != set(f['busca']):
                            falla('16 árbol', '%s: %s no lista entera la carpeta (%s)' % (dueno, f['ref'],
                                                                                       sorted(todos ^ set(f['busca']))))
                    textos.append('\n'.join(txt))
                else:
                    for b in f['busca']:
                        if b not in txt:
                            falla('16 árbol', '%s: «%s» no está a ±%d líneas de %s' % (dueno, b, VENTANA, f['ref']))
                    textos.append(txt)
                m = re.match(r'templates/commands/(\w+)\.md$', rel)
                if origen == 'SK' and m and m.group(1) in paso_de:
                    mapeados.add(paso_de[m.group(1)])
                elif origen == 'SK' and rel.startswith('src/') and not es_parte:
                    mapeados.add('SK-0')
                m = re.match(r'templates/(\w+)-template\.md$', rel)
                if origen == 'SK' and m and es_parte and PLANTILLA_COMANDO.get(m.group(1)) in paso_de:
                    mapeados.add(paso_de[PLANTILLA_COMANDO[m.group(1)]])
            if not pieza.get('fuentes'):
                falla('16 árbol', '%s sin fuente' % dueno)
            sk = pieza.get('sk', [])
            if not sk or any(x not in validos for x in sk):
                falla('16 árbol', '%s: etiqueta %s fuera de SK-0 a SK-9' % (dueno, sk))
            if mapeados and set(sk) != mapeados:
                falla('16 árbol', '%s: etiqueta %s, y sus fuentes dan %s' % (dueno, sk, sorted(mapeados)))
            elif not mapeados:
                # sin un comando (ni el código de init) que diga qué paso la deja: sólo
                # vale si sale de una lista de carpeta o de la guía 1, y entonces
                # lleva la etiqueta de su carpeta (o, si es una parte, la de su archivo)
                dueno_sk = nodos[k]['sk'] if es_parte else (nodos[padres[k]]['sk'] if padres[k] is not None else None)
                if not solo_listas:
                    falla('16 árbol', '%s: ninguna fuente dice qué paso lo deja' % dueno)
                elif dueno_sk is not None and set(sk) != set(dueno_sk):
                    falla('16 árbol', '%s: etiqueta %s, y la de su carpeta es %s' % (dueno, sk, dueno_sk))
            texto = pieza['texto'] if es_parte else pieza['nombre']
            if es_parte and pieza.get('descriptiva'):
                return
            if textos and not ilustrativo(k):
                falta = nombre_en(texto, textos)
                if falta:
                    falla('16 árbol', '%s: «%s» no sale de lo que se abrió y no lleva ILUSTRATIVO' % (dueno, falta))
            if hay_rg and not ilustrativo(k):
                falla('16 árbol', '%s viene de la guía 1 y no lleva ILUSTRATIVO' % dueno)
        if SPECKIT and os.path.isdir(SPECKIT):
            for k, n in enumerate(nodos):
                revisar(n['nombre'], n, False, k)
                for q in n.get('partes', []):
                    n_partes += 1
                    revisar('%s › %s' % (n['nombre'], q['texto']), q, True, k)
            for it in arb.get('notas', []):
                for f in it.get('fuentes', []):
                    origen, rel, full, linea = abrir_ref(f['ref'])
                    usados.add((origen, rel))
                    try:
                        tipo, txt = texto_ref(f['ref'])
                        for b in f['busca']:
                            if b not in txt:
                                falla('16 árbol', 'nota %s: «%s» no está en %s' % (it.get('id'), b, f['ref']))
                    except (OSError, ValueError) as ex:
                        falla('16 árbol', 'nota %s: no abre %s (%s)' % (it.get('id'), f['ref'], ex))
            n_refs = len(usados)
            # d. hermanos que salen de una misma carpeta: la carpeta entera
            grupos = {}
            for k, n in enumerate(nodos):
                fs = n.get('fuentes', [])
                if len(fs) == 1:
                    origen, rel, full, linea = abrir_ref(fs[0]['ref'])
                    if os.path.isdir(full) and len(fs[0]['busca']) == 1:
                        grupos.setdefault((padres[k], rel, full), []).append(n['nombre'])
            for (pk, rel, full), noms in grupos.items():
                todos = {x for x in os.listdir(full) if os.path.isfile(os.path.join(full, x))}
                todos -= EXCLUIDOS.get(rel, set())
                if set(noms) != todos:
                    falla('16 árbol', '%s: el árbol lista %d de %s, el clon %d (%s)'
                          % (nodos[pk]['nombre'] if pk is not None else '-', len(noms), rel, len(todos),
                             sorted(set(noms) ^ todos)))
            # g. (1.3) lo que deja specify init: el inventario de las pruebas de Spec Kit
            inv_def = arb.get('inventario')
            if not inv_def:
                falla('16 árbol', 'falta arbol.inventario: contra qué se contrasta lo que deja specify init')
            else:
                def ruta_de(k):
                    tramos = []
                    while k is not None and nodos[k]['nivel'] > 0:
                        tramos.append(nodos[k]['nombre'])
                        k = padres[k]
                    return ''.join(reversed(tramos))
                try:
                    rel_inv, esperado, comandos = inventario_init(inv_def)
                    usados.add(('SK', rel_inv))
                    del_arbol = {ruta_de(k) for k, n in enumerate(nodos)
                                 if n['tipo'] == 'archivo' and 'SK-0' in n.get('sk', [])
                                 and ruta_de(k).startswith('.specify/')}
                    if del_arbol != esperado:
                        falla('16 árbol', 'init: faltan en el árbol %s; sobran %s (inventario: %d en .specify/)'
                              % (sorted(esperado - del_arbol), sorted(del_arbol - esperado), len(esperado)))
                    sk = [n for n in nodos if n['nombre'].endswith('/SKILL.md')]
                    dichos = set(re.split(r'\s·\s', sk[0]['partes'][0].get('detalle', ''))) if sk and sk[0].get('partes') else set()
                    if dichos != comandos:
                        falla('16 árbol', 'init: las skills del árbol y _SKILL_COMMANDS difieren (%s)'
                              % sorted(dichos ^ comandos))
                    n_init = len(esperado) + len(comandos)
                except (OSError, ValueError, KeyError) as ex:
                    falla('16 árbol', 'init: no se pudo leer el inventario (%s)' % ex)
            n_refs = len(usados)
        # f. la nota de fuentes
        try:
            with open(NOTA, encoding='utf-8') as fh:
                nota = fh.read()
        except OSError:
            falla('16 árbol', 'falta la nota de fuentes %s' % NOTA)
            nota = None
        if nota is not None:
            for origen, rel in sorted(usados):
                clave = rel if origen == 'SK' else os.path.basename(rel)
                if clave not in nota:
                    falla('16 árbol', 'la nota no nombra %s' % clave)
            agrupados = {nm for (pk, rel, full), noms in (grupos.items() if SPECKIT and os.path.isdir(SPECKIT) else [])
                         for nm in noms}
            for k, n in enumerate(nodos):
                fs = n.get('fuentes', [])
                solo_rg = fs and all(f['ref'].startswith('RG:') for f in fs)
                if n['nombre'] in agrupados or solo_rg:
                    continue
                if n['nombre'] not in nota:
                    falla('16 árbol', 'la nota no nombra la pieza %s' % n['nombre'])
            rels = {rel for origen, rel in usados if origen == 'SK'}
            piezas = {n['nombre'] for n in nodos}
            for tok in set(re.findall(r'`((?:templates|src|docs|scripts|workflows)/[^`:\s]+)', nota)):
                if tok.rstrip('/') not in rels and tok not in piezas:
                    falla('16 árbol', 'la nota cita %s, que el árbol no usa' % tok)

    print('Lienzo %d x %d px · %d formas · %d renglones · %d trazos · %d bloques'
          % (p.W, p.H, len(p.formas), len(p.textos), len(p.trazos), len(p.elementos)))
    print('Cobertura: %d pasos de la §2 de la investigación (%s a %s); %d conceptos; %d conexiones; '
          'contraste mínimo %.2f:1; términos privados recibidos: %d'
          % (len(unidades), unidades[0] if unidades else '-', unidades[-1] if unidades else '-',
             len(temas), n_con, peor, len(PROHIBIDO)))
    if rojo:
        print('Árbol: %d nodos, %d partes, %d archivos de origen; inventario de init: %d archivos'
              % (n_nodos, n_partes, n_refs, n_init))
        print('ROJO: %d fallas' % len(rojo))
        for r in rojo[:60]:
            print(' -', r)
        return 1
    print('Árbol: %d nodos, %d partes, %d archivos de origen; inventario de init: %d archivos'
          % (n_nodos, n_partes, n_refs, n_init))
    print('VERDE: los dieciséis controles')
    return 0


if __name__ == '__main__':
    sys.exit(main())
