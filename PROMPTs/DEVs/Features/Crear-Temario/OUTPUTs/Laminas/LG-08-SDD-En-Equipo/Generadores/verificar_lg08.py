#!/usr/bin/env python3
"""LG-08 1.2 · verificador de la pizarra «SDD en equipo: el recorrido de un requerimiento».

Copia adaptada de LG-05E-SDD-Estandar/Generadores/verificar_lg05e.py (1.3), por
la carta 038 §3.4. Importa lg08.py y usa la misma maquetación: lo que se dibuja
es lo que se verifica. Sale con 1 si algún control da rojo.

Uso:  LG08_PRIVADOS="<términos,separados,por,comas>" python3 Generadores/verificar_lg08.py [--def <otra.def.json>]
      (desde LG-08-SDD-En-Equipo; --def sirve para las pruebas aisladas)

Del 3 al 9 son los de la LG-05E, copiados (el 9 suma la tabla del caso). El 1,
el 2 y del 10 al 18 son de esta lámina: leen el trazado de la guía 8 (§2 y §6),
el catálogo de la investigación y la definición de la LG-05E cada vez que
corren, y no copian sus listas.

Controles:
 1. Cobertura: los pasos son los de la tabla de la §6 del trazado (EQ-1 a
    EQ-8), en su orden y sin sobrantes; cada uno con su nombre, su pregunta
    (texto exacto) y «(opcional)» y «★» si y sólo si la tabla los trae. Lo que
    la tabla nombra entre acentos graves en «Lo que deja» está en la caja, y la
    caja lleva «Persona:», «Agente:» y «GitHub:» si y sólo si la columna
    «Quién» los nombra.
 2. Molde de la serie: frase de arco; por paso, pregunta, artefacto en el
    centro y el caso a la derecha; ramas, notas, malo frente a bueno, lista
    dentro de un artefacto, la vuelta ↺ y remisiones. Además, «Quién pone qué»
    con sus tres estratos (Spec Kit, GitHub y el equipo) y los tres niveles de
    reparto; al menos una caja con la línea «GitHub:».
 3. Texto dentro de su caja o de su columna, y dentro del lienzo.
 4. Superposiciones: ningún bloque pisa a otro y ningún renglón pisa a otro.
 5. Conexiones: cada flecha une ids que existen y sus extremos tocan las cajas.
 6. Contraste WCAG >= 4,5:1 de cada renglón contra su fondo.
 7. Ningún texto bajo 22 px (carta 018 §1: cuerpo de 22 px como mínimo).
 8. Ninguna línea cruza un renglón.
 9. Lo ILUSTRATIVO: todo ejemplo sin fuente lleva la marca.
10. Lo privado: IP, rutas de máquina y URL siempre; además, los términos de la
    variable LG08_PRIVADOS, separados por comas (la lista no se escribe acá ni
    en ningún archivo). SI LA VARIABLE ESTÁ VACÍA, EL CONTROL DA ROJO: sin la
    lista no corrió, y no se da por pasado. Mira lo que se dibuja, todas las
    cadenas de la definición (anclas y meta incluidas) y los archivos de la
    carpeta de la lámina (LEEME.md, el SVG y los generadores).
11. El rótulo tiene la forma del trazado §6, con el id, la versión y la fecha de la definición.
12. Las reglas de la carta 038 §2: sólo GitHub (ningún otro gestor); la
    convención va como convención (la zona «Convención de esta guía» dice que
    no la prescriben Spec Kit ni GitHub y que no está probada con un equipo, y
    ningún texto dice que alguien la prescribe); las ausencias dicen «no
    aparece» o «sin probar», nunca «no existe»; «Scrum» sólo como hipótesis
    sin probar o en una remisión; la vista previa lleva su fecha.
13. Ids de tema: cada concepto lleva un id T-N14.k.j que está en la §2 del
    trazado; cada id que aparece en la hoja tiene, en algún concepto, el
    título que le da la §2; los temas que la §6 pone en un paso están en ese
    paso, y la unidad de cada paso es la de su primer tema, con su nombre.
14. Los textos de la §6: cada texto entre «» de la §6 del trazado (la pregunta
    que abre, la frase del arco, «cómo se lee», los estratos, las ramas, la
    vuelta, las dos zonas, las notas y el rótulo) está en la hoja.
15. Claves: cada bloque de la definición lleva su ancla; cada clave de la
    investigación que nombra un ancla está en IS/Fuentes.md o IS/Busquedas.md,
    y cada bloque de contenido nombra una clave, un tema o «La lámina de la
    guía» (la sección de la guía 8 que la presenta).
16. La zona «Lo que no se sabe»: está, y cada línea dice «no aparece» o «sin
    probar».
17. El molde de la serie SDD: las columnas, la paleta y cada estilo de esta
    lámina son los de LG-05E.def.json, que se lee y no se toca.
18. El SVG de la carpeta es el que sale de la definición (sin --def).
19. Sin el trazado (D34): ni la definición ni el SVG citan el trazado; citan la
    guía o el complemento publicado.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg08  # noqa: E402

BR = os.path.normpath(os.path.join(lg08.RAIZ, '..', '..', 'Bitacoras-Redaccion', 'Guias'))
TRAZADO = os.environ.get('LG08_TRAZADO', os.path.join(BR, '08-SDD-En-Equipo', 'Trazado.md'))
IS = os.environ.get('LG08_IS', os.path.join(BR, '05-Desarrollo-Con-SDD', 'Notas', 'Investigacion-SDD'))
HERMANA = os.environ.get('LG08_HERMANA', os.path.normpath(os.path.join(lg08.RAIZ, '..', 'LG-05E-SDD-Estandar',
                                                                     'LG-05E.def.json')))
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG08_PRIVADOS', '').split(',') if t.strip()]
# D8: donde el capítulo corrigió a la §6 del trazado, la hoja sigue al capítulo. Por texto de la
# §6: el texto que lleva la hoja y el trozo literal del capítulo que lo sostiene. Si el capítulo
# cambia y el trozo ya no está, el control 14 vuelve a rojo.
SIGUE_AL_CAPITULO = {
    'SDD dentro de Scrum: una lectura de esta guía, sin probar; se leyó un solo analista, y en parte.': (
        'SDD dentro de Scrum: una lectura de esta guía, sin probar; en lo leído, la trata un solo analista.',
        os.path.join(BR, '08-SDD-En-Equipo', 'U-N14.1.md'),
        'En lo leído, un solo analista trata SDD dentro de Scrum.'),
}
# D8: lo que la hoja tiene que decir en un paso porque lo dice el capítulo: paso, texto de la hoja,
# capítulo y trozo literal que lo sostiene.
DICE_EL_CAPITULO = [
    ('EQ-8', 'los PR contra la rama de la spec entran sin regla',
     os.path.join(BR, '08-SDD-En-Equipo', 'U-N14.6.md'), 'Los PR contra la rama de una spec quedan afuera'),
]
ESTRATOS = ['spec kit', 'github', 'el equipo']
NIVELES = ['spec', 'historia', 'tarea']
OTROS_GESTORES = ['gitlab', 'bitbucket', 'jira', 'trello', 'azure devops', 'linear']
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|mnt|opt|srv)/', r'https?://']
TOL = 1.0
CUERPO_MIN = 22
CLAVE = r'\b(?:I\d|R|GE)-[A-Z]\d+\b'
TEMA = r'T-N14\.\d+\.\d+'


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


def limpio(s):
    """Sin acentos graves ni asteriscos, con un solo espacio, en minúsculas."""
    return re.sub(r'\s+', ' ', s.replace('`', '').replace('*', '').replace(' ', ' ')).strip().lower()


def seccion(t, n):
    ini = t.index('\n## %d.' % n)
    return t[ini:t.index('\n## %d.' % (n + 1), ini)]


def leer_trazado(ruta=TRAZADO):
    """De la §6: los pasos de la tabla y los textos entre «». De la §2: las
    unidades y los temas, con su título."""
    with open(ruta, encoding='utf-8') as fh:
        t = fh.read()
    s2, s6 = seccion(t, 2), seccion(t, 6)
    pasos = []
    for m in re.finditer(r'^\| (EQ-\d+) · ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|\s*$', s6, re.M):
        i, nombre, pregunta, deja, quien, temas = m.groups()
        pasos.append({'id': i, 'nombre': nombre.replace('`', ''), 'pregunta': pregunta, 'deja': re.findall(r'`([^`]+)`', deja),
                      'quien': quien.lower(), 'temas': re.findall(TEMA, temas)})
    ini = s6.index('**La pregunta que abre')
    fin = s6.index('**Boceto')
    prosa = '\n'.join(li for li in s6[ini:fin].splitlines() if not li.startswith('|'))
    textos = [x for x in re.findall(r'«([^«»]+)»', prosa)]
    unidades = {m.group(1): m.group(2).strip() for m in re.finditer(r'\*\*(U-N14\.\d+) ([^*]+)\*\*', s2)}
    temas = {}
    for li in s2.splitlines():
        if re.match(r'^\s+T-N14\.', li):
            for trozo in li.strip().split(' · '):
                m = re.match(r'(%s) (.+)' % TEMA, trozo)
                if m:
                    temas[m.group(1)] = m.group(2).strip()
    return pasos, textos, unidades, temas


def claves_de_la_investigacion(carpeta=IS):
    """La primera celda de cada fila de IS/Fuentes.md e IS/Busquedas.md."""
    claves = set()
    for nombre in ('Fuentes.md', 'Busquedas.md'):
        with open(os.path.join(carpeta, nombre), encoding='utf-8') as fh:
            claves.update(re.findall(r'^\| ([A-Z][A-Z0-9]*-[A-Z]\d+) \|', fh.read(), re.M))
    return claves


def cadenas(v, con_anclas=True):
    """Todas las cadenas de un trozo de la definición."""
    if isinstance(v, str):
        yield v
    elif isinstance(v, list):
        for x in v:
            yield from cadenas(x, con_anclas)
    elif isinstance(v, dict):
        for k, x in v.items():
            if con_anclas or k != 'ancla':
                yield from cadenas(x, con_anclas)


def bloques(v):
    """Los bloques de la definición: todo diccionario con «t»."""
    if isinstance(v, list):
        for x in v:
            yield from bloques(x)
    elif isinstance(v, dict):
        if 't' in v:
            yield v
        for x in v.values():
            yield from bloques(x)


def texto_de(it):
    """Lo que un bloque dibuja, en una sola cadena."""
    partes = list(cadenas(it, con_anclas=False))
    for r in it.get('ramas', []):
        partes.append('%s: %s' % (r['titulo'], r['texto']))
    return ' '.join(partes)


def main():
    ruta = sys.argv[sys.argv.index('--def') + 1] if '--def' in sys.argv else lg08.DEF
    p = lg08.maquetar(ruta)
    d = p.d
    rojo = []

    def falla(control, msg):
        rojo.append('%s: %s' % (control, msg))

    tz_pasos, tz_textos, tz_unidades, tz_temas = leer_trazado()
    blq = list(bloques(d))

    # 1. Cobertura ---------------------------------------------------------
    ids_tz = [x['id'] for x in tz_pasos]
    if len(tz_pasos) < 2:
        falla('1 cobertura', 'no se leyó la tabla de pasos de la §6 del trazado')
    orden = [paso['id'] for paso in d['pasos']]
    if orden != ids_tz:
        falla('1 cobertura', 'pasos %s, trazado %s' % (orden, ids_tz))
    por_paso = {}
    for paso in d['pasos']:
        its = {c: [it for f in paso['filas'] for it in f.get(c, [])] for c in ('izq', 'cen', 'der')}
        por_paso[paso['id']] = its
    for k, x in enumerate(tz_pasos):
        its = por_paso.get(x['id'])
        if not its:
            continue
        ps = [it for it in its['izq'] if it['t'] == 'paso']
        if len(ps) != 1 or ps[0]['id'] != x['id']:
            falla('1 cobertura', '%s: %d cabezas de paso con ese id' % (x['id'], len(ps)))
            continue
        if ps[0]['nombre'] != x['nombre']:
            falla('1 cobertura', '%s se llama «%s», y en el trazado «%s»' % (x['id'], ps[0]['nombre'], x['nombre']))
        if ps[0]['n'] != k + 1:
            falla('1 cobertura', '%s lleva el número %s' % (x['id'], ps[0]['n']))
        if ps[0]['pregunta'] != x['pregunta']:
            falla('1 cobertura', '%s: la pregunta no es la del trazado («%s»)' % (x['id'], x['pregunta']))
        arts = [it for it in its['cen'] if it['t'] == 'artefacto']
        if not arts:
            continue
        caja = limpio(' '.join([arts[0]['titulo']] + arts[0].get('lineas', [])))
        for tok in x['deja']:
            if limpio(tok) not in caja:
                falla('1 cobertura', '%s: la caja no trae «%s», que el trazado pone en lo que deja' % (x['id'], tok))
        for clave, palabra in (('persona', 'persona'), ('agente', 'agente'), ('github', 'github')):
            if bool(arts[0].get(clave)) != (palabra in x['quien']):
                falla('1 cobertura', '%s: la línea «%s:» no coincide con la columna «Quién» del trazado'
                      % (x['id'], clave))
    sobrantes = [k for k in por_paso if k not in ids_tz]
    if sobrantes:
        falla('1 cobertura', 'ids que no están en el trazado: %s' % sobrantes)
    unidades = ids_tz
    temas = [e for e in p.elementos if e['t'] == 'tema']

    # 2. Molde -------------------------------------------------------------
    tipos = [e['t'] for e in p.elementos]
    if not any(e['id'] == 'ARCO' for e in p.elementos):
        falla('2 molde', 'falta la frase del arco')
    for paso in d['pasos']:
        its = por_paso[paso['id']]
        if not any(it['t'] == 'paso' and it.get('pregunta') for it in its['izq']):
            falla('2 molde', '%s sin «Paso n» y su pregunta' % paso['id'])
        if not any(it['t'] == 'artefacto' for it in its['cen']):
            falla('2 molde', '%s sin artefacto en el centro' % paso['id'])
        if not any(it['t'] in ('ejemplo', 'tabla', 'malobueno') or
                   (it['t'] == 'nota' and 'A CONSTRUIR' in texto_de(it)) for it in its['der']):
            falla('2 molde', '%s sin el caso a la derecha (o su «A CONSTRUIR»)' % paso['id'])
    for t, nombre in (('rama', 'ramas'), ('nota', 'notas'), ('malobueno', 'malo frente a bueno'),
                      ('remisiones', 'remisiones')):
        if t not in tipos:
            falla('2 molde', 'faltan %s' % nombre)
    if not any(e['t'] == 'artefacto' and len(e['item'].get('lineas', [])) >= 3 for e in p.elementos):
        falla('2 molde', 'ningún artefacto lleva su lista')
    if not d['vueltas'] or not any('↺' in t['texto'] for t in p.textos):
        falla('2 molde', 'falta la vuelta ↺')
    if not any(e['t'] == 'artefacto' and e['item'].get('github') for e in p.elementos):
        falla('2 molde', 'ninguna caja lleva la línea «GitHub:»')
    capas = [e['item'] for e in p.elementos if e['t'] == 'capas']
    if len(capas) != 1:
        falla('2 molde', 'falta «Quién pone qué» (una zona «capas»)')
    else:
        nombres = [c['nombre'].lower() for c in capas[0]['capas']]
        if len(nombres) != len(ESTRATOS):
            falla('2 molde', '«Quién pone qué» tiene %d estratos, y son %d' % (len(nombres), len(ESTRATOS)))
        for est in ESTRATOS:
            if not any(n.startswith(est) for n in nombres):
                falla('2 molde', 'falta el estrato «%s»' % est)
    tablas = [e['item'] for e in p.elementos if e['t'] == 'tabla' and e['columna'].startswith('mapa')]
    primeras = ' '.join(f[0].lower() for tb in tablas for f in tb['filas'])
    for v in NIVELES:
        if v not in primeras:
            falla('2 molde', 'falta el nivel de reparto «%s» en el mapa' % v)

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
        falla('5 conexiones', 'la cadena no arranca en el issue de entrada')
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
    # LG-08: también la tabla del caso (a la derecha de un paso) lleva la marca
    for e in p.elementos:
        it = e['item']
        caso = it['t'] in ('ejemplo', 'malobueno') or (it['t'] == 'tabla' and e['columna'] == 'der')
        if caso and not it.get('fuente'):
            if 'ILUSTRATIVO' not in (it.get('marca') or ''):
                falla('9 ilustrativo', 'ejemplo sin fuente ni marca: %s'
                      % (it.get('rotulo') or it.get('titulo') or it.get('malo')))

    # 10. Privado ----------------------------------------------------------
    if not PROHIBIDO:
        falla('10 privado', 'LG08_PRIVADOS está vacía: sin la lista de términos el control no corrió, '
                            'y no se da por pasado')
    dibujado = [t['texto'] for t in p.textos]
    definicion = list(cadenas(d))
    for origen, lista in (('la hoja', dibujado), ('la definición', definicion)):
        for s in lista:
            for pat in PATRONES:
                if re.search(pat, s):
                    falla('10 privado', 'patrón %s en %s: «%s»' % (pat, origen, s[:80]))
            for w in PROHIBIDO:
                if w in s.lower():
                    falla('10 privado', 'término privado en %s: «%s»' % (origen, s[:80]))
    archivos = [os.path.join(lg08.RAIZ, 'LEEME.md'), lg08.SVG] + sorted(
        os.path.join(lg08.AQUI, f) for f in os.listdir(lg08.AQUI) if f.endswith('.py'))
    n_arch = 0
    for a in archivos:
        if not os.path.exists(a):
            continue
        n_arch += 1
        with open(a, encoding='utf-8') as fh:
            for k, li in enumerate(fh, 1):
                for pat in PATRONES[:2]:
                    if re.search(pat, li):
                        falla('10 privado', 'patrón %s en %s:%d' % (pat, os.path.basename(a), k))
                for w in PROHIBIDO:
                    if w in li.lower():
                        falla('10 privado', 'término privado en %s:%d' % (os.path.basename(a), k))

    # 11. Rótulo -----------------------------------------------------------
    rotulos = [x for x in tz_textos if x.startswith(d['meta']['id'] + ' ')]
    # 1163 (carta 037, regla 1 de §2): en la hoja, el rótulo del trazado §6 va sin
    # «para la revisión de quien pidió»; el trazado no se toca.
    rotulos = [x.replace(' para la revisión de quien pidió', '') for x in rotulos]
    # Publicada, la hoja deja de ser borrador: el rótulo pierde «borrador».
    rotulos = [x.replace(' · borrador', '') for x in rotulos]
    esperado = '%s %s · pizarra · %s' % (
        d['meta']['id'], d['meta']['version'], d['meta']['fecha'])
    if d['meta']['id'] != 'LG-08':
        falla('11 rótulo', 'el id de la lámina es «%s»' % d['meta']['id'])
    # La forma del rótulo es la del trazado §6; la versión y la fecha, las de la definición, que
    # suben con el control de cambios del LEEME. El trazado no se toca: su rótulo, con la versión y
    # la fecha de la definición en lugar de las suyas, tiene que dar el rótulo de la hoja.
    forma = [re.sub(r'^(\S+) [\d.]+ (.*) · \d{4}-\d{2}-\d{2}$', r'\1 %s \2 · %s' % (
        d['meta']['version'], d['meta']['fecha']), x) for x in rotulos]
    if d['pie']['rotulo'] != esperado or d['pie']['rotulo'] not in forma:
        falla('11 rótulo', 'dice «%s»; el trazado §6, %s' % (d['pie']['rotulo'], rotulos))

    # 12. Las reglas de la carta 038 §2 --------------------------------------
    por_bloque = [(e, texto_de(e['item'])) for e in p.elementos if 't' in e['item'] and len(e['item']) > 2]
    for t in p.textos:
        s = t['texto'].lower()
        for w in OTROS_GESTORES:
            if re.search(r'\b%s\b' % re.escape(w), s):
                falla('12 reglas', 'otro gestor, «%s», en «%s»' % (w, t['texto']))
        if 'no existe' in s:
            falla('12 reglas', 'una ausencia dice «no existe»: «%s»' % t['texto'])
    for e, s in por_bloque:
        b = s.lower()
        if re.search(r'prescri|recomiend', b) and not re.search(r'\bno\b[^.]*prescri', b):
            falla('12 reglas', 'la convención, presentada como prescripción: «%s»' % s[:90])
        if 'scrum' in b and e['t'] != 'remisiones' and not ('sin probar' in b or 'hipótesis' in b):
            falla('12 reglas', '«Scrum» fuera de la hipótesis: «%s»' % s[:90])
        if 'vista previa' in b and not re.search(r'\b\d{1,2}/\d{1,2}/\d{4}\b', b):
            falla('12 reglas', 'la vista previa va sin fecha: «%s»' % s[:90])
    conv = [s.lower() for e, s in por_bloque if e['id'] == 'Z-CONVENCION']
    if len(conv) != 1:
        falla('12 reglas', 'falta la zona «Convención de esta guía»')
    else:
        for frase in ('convención de esta guía', 'no la prescriben spec kit ni github', 'no está probada con un equipo'):
            if frase not in conv[0]:
                falla('12 reglas', 'la zona de la convención no dice «%s»' % frase)

    # 13. Ids de tema --------------------------------------------------------
    if len(tz_temas) < 10 or len(tz_unidades) < 3:
        falla('13 ids', 'no se leyeron los temas de la §2 del trazado (%d temas, %d unidades)'
              % (len(tz_temas), len(tz_unidades)))
    titulos = {}
    for e in temas:
        tid = e['item'].get('id') or ''
        if not re.fullmatch(TEMA, tid):
            falla('13 ids', 'el concepto «%s» no lleva id de tema' % e['item']['titulo'])
        titulos.setdefault(tid, []).append(limpio(e['item']['titulo'].replace('★', '')))
    en_hoja = set()
    for t in p.textos:
        for tid in re.findall(TEMA, t['texto']):
            en_hoja.add(tid)
            if tid not in tz_temas:
                falla('13 ids', '%s no está en la §2 del trazado: «%s»' % (tid, t['texto']))
    for tid, tits in titulos.items():
        if tid in tz_temas and limpio(tz_temas[tid]) not in tits:
            falla('13 ids', '%s: ningún concepto lleva su título del trazado («%s»)' % (tid, tz_temas[tid]))
    for x in tz_pasos:
        its = por_paso.get(x['id'])
        if not its:
            continue
        del_paso = [it.get('id') for it in its['izq'] if it['t'] == 'tema']
        for tid in x['temas']:
            if tid not in del_paso:
                falla('13 ids', '%s: falta el tema %s, que el trazado pone en ese paso' % (x['id'], tid))
        cab = [it for it in its['izq'] if it['t'] == 'paso']
        if cab and del_paso and del_paso[0]:
            u = 'U-N14.' + del_paso[0].split('.')[1]
            if cab[0]['unidad'] != '%s %s' % (u, tz_unidades.get(u, '?')):
                falla('13 ids', '%s dice «%s», y su primer tema es de «%s %s»'
                      % (x['id'], cab[0]['unidad'], u, tz_unidades.get(u, '?')))

    # 14. Los textos de la §6 -------------------------------------------------
    pajar = limpio(' \n '.join([texto_de(b) for b in blq] +
                               [texto_de(d[k]) for k in ('mapa', 'cierre', 'bajada', 'pie')]))
    if len(tz_textos) < 20:
        falla('14 textos', 'no se leyeron los textos de la §6 del trazado (%d)' % len(tz_textos))
    n_txt = 0
    for x in tz_textos:
        if x.startswith(d['meta']['id'] + ' '):
            continue  # el rótulo: lo mira el control 11, con la versión y la fecha de la definición
        aguja = limpio(x.replace(' para la revisión de quien pidió', '')).rstrip(' ,.')
        n_txt += 1
        if x in SIGUE_AL_CAPITULO:
            hoja, cap, trozo = SIGUE_AL_CAPITULO[x]
            if not os.path.isfile(cap) or trozo not in open(cap, encoding='utf-8').read():
                falla('14 textos', 'D8: el capítulo %s ya no dice «%s»' % (os.path.basename(cap), trozo))
            aguja = limpio(hoja).rstrip(' ,.')
        if aguja not in pajar:
            falla('14 textos', 'la hoja no trae «%s», que da la §6 del trazado' % x)

    for paso, hoja, cap, trozo in DICE_EL_CAPITULO:
        if not os.path.isfile(cap) or trozo not in open(cap, encoding='utf-8').read():
            falla('14 textos', 'D8: el capítulo %s ya no dice «%s»' % (os.path.basename(cap), trozo))
        bloque = next((b for b in d['pasos'] if b.get('id') == paso), None)
        if bloque is None or limpio(hoja) not in limpio(json.dumps(bloque, ensure_ascii=False)):
            falla('14 textos', 'D8: %s no dice «%s», como el capítulo' % (paso, hoja))

    # 15. Claves ---------------------------------------------------------------
    conocidas = claves_de_la_investigacion()
    if len(conocidas) < 50:
        falla('15 claves', 'no se leyó el catálogo de la investigación (%d claves)' % len(conocidas))
    con_ancla = blq + [d[k] for k in ('mapa', 'cierre', 'bajada', 'pie')] + d['vueltas']
    n_claves = set()
    for b in con_ancla:
        nombre = b.get('id') or b.get('titulo') or b.get('rotulo') or b.get('t') or '?'
        anc = b.get('ancla') or ''
        if not anc.strip():
            falla('15 claves', 'el bloque «%s» no lleva ancla' % nombre)
            continue
        for k in re.findall(CLAVE, anc):
            n_claves.add(k)
            if k not in conocidas:
                falla('15 claves', 'la clave %s (bloque «%s») no está en IS/Fuentes.md ni en IS/Busquedas.md'
                      % (k, nombre))
        for tid in re.findall(TEMA, anc):
            if tid not in tz_temas:
                falla('15 claves', 'el ancla de «%s» nombra %s, que no está en la §2 del trazado' % (nombre, tid))
        if b.get('t') in ('tema', 'artefacto', 'nota', 'rama', 'tabla', 'capas', 'ejemplo', 'malobueno'):
            if not (re.search(CLAVE, anc) or re.search(TEMA, anc) or '«La lámina de la guía»' in anc):
                falla('15 claves', 'el ancla de «%s» no nombra una clave, un tema ni «La lámina de la guía»' % nombre)

    # 16. Lo que no se sabe ------------------------------------------------------
    nss = [e['item'] for e in p.elementos if e['id'] == 'Z-NO-SE-SABE']
    if len(nss) != 1 or len(nss[0].get('lineas', [])) < 3:
        falla('16 no se sabe', 'falta la zona «Lo que no se sabe», con sus tres líneas')
    else:
        if 'lo que no se sabe' not in (nss[0].get('titulo') or '').lower():
            falla('16 no se sabe', 'la zona no lleva su título')
        for li in nss[0]['lineas']:
            if not ('no aparece' in li.lower() or 'sin probar' in li.lower()):
                falla('16 no se sabe', 'la línea no dice «no aparece» ni «sin probar»: «%s»' % li)

    # 17. El molde de la serie SDD ---------------------------------------------
    if not os.path.exists(HERMANA):
        falla('17 serie', 'no se pudo leer la definición de la LG-05E')
    else:
        with open(HERMANA, encoding='utf-8') as fh:
            h = json.load(fh)
        if d['columnas'] != h['columnas']:
            falla('17 serie', 'las columnas no son las de la LG-05E')
        if d['paleta'] != h['paleta']:
            falla('17 serie', 'la paleta no es la de la LG-05E')
        for k, v in d['estilos'].items():
            if h['estilos'].get(k) != v:
                falla('17 serie', 'el estilo «%s» no es el de la LG-05E' % k)
        for k in ('margen', 'separacion_items', 'separacion_filas', 'separacion_artefactos'):
            if d['lienzo'].get(k) != h['lienzo'].get(k):
                falla('17 serie', 'lienzo.%s no es el de la LG-05E' % k)
        if d['lienzo']['ancho'] != h['lienzo'].get('ancho_ciclo', h['lienzo']['ancho']):
            falla('17 serie', 'el ancho no es el del ciclo de la LG-05E')

    # 18. El SVG es el de la definición ------------------------------------------
    if '--def' not in sys.argv:
        if not os.path.exists(lg08.SVG):
            falla('18 svg', 'falta LG-08.svg: se genera con lg08.py')
        else:
            with open(lg08.SVG, encoding='utf-8') as fh:
                if fh.read() != p.svg():
                    falla('18 svg', 'LG-08.svg no es el que sale de la definición: hay que regenerarlo')

    # 19. Sin el trazado (D34): lo que se publica, la definición y el SVG, cita la guía o
    # el complemento publicado, nunca el trazado, que el lector no tiene. Una ruta a
    # Trazado.md es un metadato de la bitácora, que el armado poda.
    def _citas_del_trazado(texto):
        return re.findall(r'(?i)[^"\n]{0,40}\btrazado\b[^"\n]{0,40}', texto.replace('Trazado.md', ''))
    def _valores(o):
        if isinstance(o, dict):
            return [v for x in o.values() for v in _valores(x)]
        if isinstance(o, list):
            return [v for x in o for v in _valores(x)]
        return [o] if isinstance(o, str) else []
    # los valores, no las claves: la clave «trazado» con su ruta es metadato que el armado poda
    _citas = _citas_del_trazado('\n'.join(_valores(d)))
    _svg = ruta.replace('.def.json', '.svg')
    if os.path.isfile(_svg):
        _citas += _citas_del_trazado(open(_svg, encoding='utf-8').read())
    for _c in _citas:
        falla('19 sin trazado', 'cita el trazado: «%s»' % _c.strip())

    print('Lienzo %d x %d px · %d formas · %d renglones · %d trazos · %d bloques'
          % (p.W, p.H, len(p.formas), len(p.textos), len(p.trazos), len(p.elementos)))
    print('Cobertura: %d pasos de la §6 del trazado (%s a %s); %d conceptos; %d conexiones; contraste mínimo %.2f:1'
          % (len(unidades), unidades[0] if unidades else '-', unidades[-1] if unidades else '-',
             len(temas), n_con, peor))
    print('Trazado: %d textos de la §6, %d temas y %d unidades de la §2; %d claves citadas, de %d del catálogo'
          % (n_txt, len(tz_temas), len(tz_unidades), len(n_claves), len(conocidas)))
    print('Privado: %d términos recibidos; %d archivos de la carpeta mirados' % (len(PROHIBIDO), n_arch))
    if rojo:
        print('ROJO: %d fallas' % len(rojo))
        for r in rojo[:60]:
            print(' -', r)
        return 1
    print('VERDE: los diecinueve controles')
    return 0


if __name__ == '__main__':
    sys.exit(main())
