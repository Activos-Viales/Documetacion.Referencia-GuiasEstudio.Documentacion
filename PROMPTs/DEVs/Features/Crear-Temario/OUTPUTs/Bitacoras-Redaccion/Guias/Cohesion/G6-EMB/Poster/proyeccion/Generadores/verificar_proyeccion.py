#!/usr/bin/env python3
"""Verificador de la proyección LG-06E (hojas de 1920 × 1080).

Uso:  python3 Generadores/verificar_proyeccion.py [--def <otra.def.json>] [--medir]
      (desde la carpeta de la proyección; --def sirve para las fallas plantadas)

Importa la maquetación del generador: lo que se verifica es lo que se dibuja.
Controles (cada uno se vio en rojo con una falla plantada):
  1 lienzo     cada hoja de 1920 × 1080, y su PNG, si existe, del mismo tamaño
  2 hojas      a lo sumo 6
  3 letra      ningún renglón bajo 40 px; título 72 y cuerpo 44
  4 dentro     ningún renglón fuera de la hoja ni del margen; cada renglón dentro de su caja
  5 encimados  dos renglones que se pisan
  6 trazos     un trazo que cruza un renglón, o dos trazos que se cruzan
  7 fuente     cada texto sale de la especificación del póster: §4.4 por número de
               elemento, o la línea de su hoja en §5; y sólo de los elementos de su hoja
  8 título y pie  el título es la idea de su hoja en §5; el pie, el de §5
  9 literales  la cita, la URL y la fecha, como en el capítulo; sin «recomienda»
 10 cifras     ni «%» ni decimales; el 60 nunca junto a «k»
 11 contraste  texto ≥ 4,5:1 contra su fondo; trazos ≥ 3:1 contra el fondo de la hoja
 12 caminos    K1 termina en el borde izquierdo del registro; K2 toca la barra por la
               derecha; los dos glifos a igual altura con la barra en medio; 28 mide lo que 27
 13 privado    términos de LG06E_PRIVADOS (separados por comas; vacía = rojo), IP, rutas y
               URL ajenas en el dibujo, la definición y el generador; y en la definición
               y el generador, palabras de la bitácora
 14 medir      (con --medir) cada renglón, medido por Inkscape, dentro de su caja
 15 gris       el azul de indexar y el ocre de preguntar, medidos en el PNG: separados en
               gris o con un segundo canal (rayas)
Desde la 1.1 (lo que la 1.0 no veía):
 16 encuentro  hoja 4: un trazo ocre va del primer glifo del registro al glifo de la lista
               por coseno, a su altura, y cruza la barra; «permiso antes» arranca en la
               barra y no queda sobre el registro
 17 comillas   hoja 1: la cita, entre «»
 18 vocabulario  ni «brazo» (no es del capítulo); el rótulo de los brazos es la R1 literal
Dos trazos del mismo camino (mismo prefijo K y número: K2, K2b, K2g) pueden cruzarse,
como los de un mismo grupo en el póster. Sin --medir, el 14 se informa como no corrido.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proyeccion as pr  # noqa: E402

ESPEC = os.environ.get('LG06E_ESPEC', os.path.normpath(os.path.join(pr.RAIZ, '..', 'Veredicto.md')))
CAPITULO = os.environ.get('LG06E_CAPITULO', os.path.normpath(os.path.join(
    pr.RAIZ, '..', '..', '..', '..', '06-Capa-IA', 'U-N12.4.md')))
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG06E_PRIVADOS', '').split(',') if t.strip()]
URL_CITA = 'https://platform.claude.com/docs/en/build-with-claude/embeddings'
CITA = 'Anthropic does not offer its own embedding model.'
FECHA_CITA = '2026-12-14'
URL_PERMITIDAS = {URL_CITA, 'http://www.w3.org/2000/svg'}
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|[\s"\'(])/(?:home|vm|vm_ext|mnt|opt|srv|tmp)/']
BITACORA = re.compile(r'\b(fases?|turnos?|sesi[oó]n(?:es)?|cartas?|mesas?|presidencia|costos?|despacho|'
                      r'folio|expediente|quien pidió|bitácora)\b', re.I)
# Un texto fuera de los números de su línea en §5, con su motivo (va a la nota):
# la hoja 4 dibuja el servicio de embeddings para que el brazo (9) salga de algo.
# Desde la 1.1, también la R1 (37): el rótulo de los brazos es la regla literal.
AGREGADOS = {4: {6, 37}}
# Erratas de ortografía de la especificación: el texto dibujado lleva la forma
# corregida (la pregunta indirecta «Dónde», como el póster y la hoja 3).
ERRATAS = {'Donde viven los vectores': 'Dónde viven los vectores'}
R1 = 'el mismo modelo indexa y consulta'
TOL = 1.0
# La tinta medida por Inkscape no es la caja de avance: la cursiva asoma unos 2 px a la
# izquierda del origen. Tolerancia de la medición, en px.
TINTA = 4.0
LETRA_MIN, TITULO, CUERPO = 40, 72, 44


def lum(hexa):
    h = hexa.lstrip('#')
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def norm(s):
    s = s.replace('`', '').replace('«', '').replace('»', '').replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def inter(a, b, h=TOL):
    return a[0] < b[2] - h and b[0] < a[2] - h and a[1] < b[3] - h and b[1] < a[3] - h


def segmentos(t):
    pts = t['puntos']
    return [(pts[k], pts[k + 1]) for k in range(len(pts) - 1)]


def seg_en_caja(p, q, caja, h=2.0):
    x0, y0, x1, y1 = caja
    if abs(p[1] - q[1]) < 0.01:
        y = p[1]
        a, b = sorted((p[0], q[0]))
        return y0 + h < y < y1 - h and a < x1 - h and b > x0 + h
    if abs(p[0] - q[0]) < 0.01:
        x = p[0]
        a, b = sorted((p[1], q[1]))
        return x0 + h < x < x1 - h and a < y1 - h and b > y0 + h
    # oblicuo (la cruz y la tilde): su rectángulo no puede tocar un renglón
    return inter((min(p[0], q[0]), min(p[1], q[1]), max(p[0], q[0]), max(p[1], q[1])), caja, h)


def cruce(s1, s2):
    """Cruce propio de un segmento horizontal y uno vertical (no en una punta)."""
    for (a, b), (c, d) in ((s1, s2), (s2, s1)):
        if abs(a[1] - b[1]) < 0.01 and abs(c[0] - d[0]) < 0.01:
            x, y = c[0], a[1]
            ax0, ax1 = sorted((a[0], b[0]))
            cy0, cy1 = sorted((c[1], d[1]))
            if ax0 + 1 < x < ax1 - 1 and cy0 + 1 < y < cy1 - 1:
                return True
    return False


def leer_espec(ruta):
    t = open(ruta, encoding='utf-8').read()
    b44 = t.split('**4.4 Elementos**', 1)[1].split('**4.5', 1)[0]
    elementos = {}
    for ln in b44.splitlines():
        if not ln.startswith('| ') or ln.startswith('| #') or ln.startswith('| ---'):
            continue
        celdas = [c.strip() for c in ln.strip().strip('|').split(' | ')]
        num, texto = celdas[0], celdas[1]
        if ' a ' in num:
            a, b = num.split(' a ')
            nums = range(int(a), int(b) + 1)
        else:
            nums = [int(x) for x in num.split(',')]
        for n in nums:
            for mal, bien in ERRATAS.items():
                texto = texto.replace(mal, bien)
            elementos[n] = norm(texto)
    b5 = t.split('## 5. Especificación de la proyección', 1)[1]
    pie = re.search(r'Pie, a 40 px: «(.+?)»', b5).group(1)
    hojas = {}
    for ln in b5.splitlines():
        m = re.match(r'^(\d)\. (.+?): (.*)$', ln)
        if m:
            nums = {int(x) for x in re.findall(r'(?<![\w.\-/])(\d{1,2})(?![\w.\-/])', m.group(3))}
            hojas[int(m.group(1))] = {'titulo': m.group(2), 'linea': norm(ln), 'nums': nums}
    return elementos, hojas, pie


def medir_con_inkscape(hoja, carpeta):
    ruta = os.path.join(carpeta, 'medir-%02d.svg' % hoja.n)
    with open(ruta, 'w', encoding='utf-8') as fh:
        fh.write(hoja.svg(ids_texto=True))
    r = subprocess.run(['timeout', '60', 'taskset', '-c', os.environ.get('LG06E_NUCLEO', '21'),
                        'inkscape', '--query-all', ruta], capture_output=True, text=True)
    cajas = {}
    for ln in r.stdout.splitlines():
        c = ln.split(',')
        if len(c) == 5 and re.match(r'^r\d+$', c[0]):
            x, y, w, h = (float(v) for v in c[1:])
            cajas[int(c[0][1:])] = (x, y, x + w, y + h)
    return cajas, r.returncode


def main():
    args = sys.argv[1:]
    ruta_def = pr.DEF
    if '--def' in args:
        ruta_def = args[args.index('--def') + 1]
    medir = '--medir' in args
    d, hojas = pr.maquetar(ruta_def)
    elementos, espec_hojas, pie_espec = leer_espec(ESPEC)
    capitulo = open(CAPITULO, encoding='utf-8').read()
    raiz_def = os.path.dirname(os.path.abspath(ruta_def))
    fallas = []

    def falla(control, msg):
        fallas.append((control, msg))

    W, H, M = d['lienzo']['ancho'], d['lienzo']['alto'], d['lienzo']['margen']

    # 1 y 2 -------------------------------------------------------------------
    if (W, H) != (1920, 1080):
        falla('1 lienzo', 'el lienzo mide %d x %d' % (W, H))
    if len(hojas) > 6:
        falla('2 hojas', '%d hojas' % len(hojas))
    try:
        from PIL import Image
    except ImportError:
        Image = None
    for h in hojas:
        png = os.path.join(raiz_def, 'hoja-%02d.png' % h.n)
        if Image and os.path.exists(png):
            tam = Image.open(png).size
            if tam != (1920, 1080):
                falla('1 lienzo', 'hoja-%02d.png mide %d x %d' % (h.n, tam[0], tam[1]))

    for h in hojas:
        hn = 'hoja %d' % h.n
        por_id = {}
        for p in h.h['piezas']:
            if p.get('id'):
                if p['id'] in por_id:
                    falla('7 fuente', '%s: id repetido %s' % (hn, p['id']))
                por_id[p['id']] = p
        esp = espec_hojas.get(h.n)

        # 3 letra -------------------------------------------------------------
        for t in h.textos:
            if t['px'] < LETRA_MIN:
                falla('3 letra', '%s: %g px en «%s»' % (hn, t['px'], t['texto']))
            if t['dueno'] == 'titulo' and t['px'] != TITULO:
                falla('3 letra', '%s: título de %g px' % (hn, t['px']))
        if d['estilos']['cuerpo']['px'] != CUERPO:
            falla('3 letra', 'cuerpo de %g px' % d['estilos']['cuerpo']['px'])

        # 4 dentro ------------------------------------------------------------
        for t in h.textos:
            x0, y0, x1, y1 = t['caja']
            if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
                falla('4 dentro', '%s: fuera de la hoja «%s»' % (hn, t['texto']))
            elif x0 < M - TOL or y0 < M - TOL or x1 > W - M + TOL or y1 > H - M + TOL:
                falla('4 dentro', '%s: en el margen «%s»' % (hn, t['texto']))
            lx0, ly0, lx1, ly1 = t['limite']
            if x0 < lx0 - TOL or x1 > lx1 + TOL or y0 < ly0 - TOL or y1 > ly1 + TOL:
                falla('4 dentro', '%s: «%s» no entra en su caja %s' % (hn, t['texto'], t['limite']))

        # 5 encimados ---------------------------------------------------------
        for i, a in enumerate(h.textos):
            for b in h.textos[i + 1:]:
                if inter(a['caja'], b['caja']):
                    falla('5 encimados', '%s: «%s» y «%s»' % (hn, a['texto'], b['texto']))

        # 6 trazos ------------------------------------------------------------
        # cada párrafo cuenta entero (la unión de sus renglones): un trazo que pasa
        # entre dos renglones del mismo párrafo también lo cruza
        bloques = {}
        for t in h.textos:
            k = (t['dueno'], t['parrafo'], tuple(t['limite']))
            b = bloques.get(k)
            c = t['caja']
            bloques[k] = c if not b else (min(b[0], c[0]), min(b[1], c[1]), max(b[2], c[2]), max(b[3], c[3]))
        for tr in h.trazos:
            for p, q in segmentos(tr):
                for (dueno, parrafo, _), caja in bloques.items():
                    if seg_en_caja(p, q, caja):
                        falla('6 trazos', '%s: el trazo %s cruza «%s»' % (hn, tr['id'], parrafo))
        libres = [tr for tr in h.trazos if tr['id'] not in ('grilla', 'cruz', 'tilde')]
        for i, a in enumerate(libres):
            for b in libres[i + 1:]:
                pa, pb = re.match(r'K\d+', a['id'] or ''), re.match(r'K\d+', b['id'] or '')
                if pa and pb and pa.group(0) == pb.group(0):
                    continue
                if any(cruce(s1, s2) for s1 in segmentos(a) for s2 in segmentos(b)):
                    falla('6 trazos', '%s: %s y %s se cruzan' % (hn, a['id'], b['id']))

        # 7 fuente y 8 título y pie --------------------------------------------
        if not esp:
            falla('7 fuente', '%s: la especificación no tiene esa hoja' % hn)
            continue
        if norm(h.h['titulo']) != norm(esp['titulo']):
            falla('8 título y pie', '%s: título «%s», la especificación dice «%s»'
                  % (hn, h.h['titulo'], esp['titulo']))
        pie = d['pie'].format(n=h.n, total=len(hojas))
        if pie != pie_espec.replace('hoja n de', 'hoja %d de' % h.n):
            falla('8 título y pie', '%s: pie «%s»' % (hn, pie))
        permitidos = esp['nums'] | AGREGADOS.get(h.n, set())
        vistos = set()
        for t in h.textos:
            if t['dueno'] in ('titulo', 'pie'):
                continue
            clave = (t['dueno'], t['parrafo'])
            if clave in vistos:
                continue
            vistos.add(clave)
            p = por_id.get(t['dueno'])
            fu = (p or {}).get('fuentes')
            if not fu:
                falla('7 fuente', '%s: «%s» sin «fuentes»' % (hn, t['parrafo']))
                continue
            corpus = []
            for f in fu:
                if f == 'hoja':
                    corpus.append(esp['linea'])
                elif isinstance(f, int) and f in elementos:
                    if f not in permitidos:
                        falla('7 fuente', '%s: el elemento %d no es de esta hoja («%s»)' % (hn, f, t['parrafo']))
                    corpus.append(elementos[f])
                else:
                    falla('7 fuente', '%s: fuente desconocida %r' % (hn, f))
            if not any(norm(t['parrafo']) in c for c in corpus):
                falla('7 fuente', '%s: «%s» no está en %s' % (hn, t['parrafo'], fu))

        todos = [t['texto'] for t in h.textos]
        parrafos = {t['parrafo'] for t in h.textos}

        # 9 literales ---------------------------------------------------------
        if h.n == 1:
            if CITA not in parrafos and '«%s»' % CITA not in parrafos:
                falla('9 literales', 'hoja 1: falta la cita literal')
            if '«' + CITA not in capitulo:
                falla('9 literales', 'la cita no está literal en el capítulo')
            if URL_CITA not in parrafos or URL_CITA not in capitulo:
                falla('9 literales', 'hoja 1: la URL de la cita no es la del capítulo')
            if not any(FECHA_CITA in s for s in parrafos) or 'consultada el 2026-12-12 y el ' + FECHA_CITA not in capitulo:
                falla('9 literales', 'hoja 1: la fecha de la cita no es la última del capítulo')
        for s in parrafos:
            if 'recomienda' in s.lower():
                falla('9 literales', '%s: «recomienda» en «%s»' % (hn, s))

        # 10 cifras -----------------------------------------------------------
        for s in parrafos:
            if '%' in s:
                falla('10 cifras', '%s: «%%» en «%s»' % (hn, s))
            if re.search(r'\d[.,]\d', s) and s != URL_CITA:
                falla('10 cifras', '%s: decimal en «%s»' % (hn, s))
            if re.search(r'\b60\b', s) and re.search(r'(?<![\w-])k(?![\w-])', s):
                falla('10 cifras', '%s: el 60 junto a «k» en «%s»' % (hn, s))

        # 11 contraste --------------------------------------------------------
        for t in h.textos:
            c = contraste(t['color'], t['fondo'])
            if c < 4.5:
                falla('11 contraste', '%s: %.2f en «%s»' % (hn, c, t['texto']))
        fondo = pr.Hoja(d, h.h, h.n, len(hojas)).color('fondo')
        for tr in h.trazos:
            c = contraste(tr['color'], fondo)
            if c < 3:
                falla('11 contraste', '%s: trazo %s de %.2f contra el fondo' % (hn, tr['id'], c))

        # 12 caminos ----------------------------------------------------------
        piezas = {p['id']: p for p in h.piezas if p.get('id')}
        trazos = {tr['id']: tr for tr in h.trazos}
        if h.n == 2:
            reg, k1 = piezas.get('registro'), trazos.get('K1')
            if not reg or not k1:
                falla('12 caminos', 'hoja 2: falta el registro o K1')
            else:
                x, y = k1['puntos'][-1]
                rx0, ry0, rx1, ry1 = reg['caja']
                cab = ry0 + reg['pieza']['alto_cabecera']
                if abs(x - rx0) > 2 or not (cab < y < ry1):
                    falla('12 caminos', 'hoja 2: K1 termina en (%g, %g), no en el borde izquierdo del registro' % (x, y))
        if h.n == 4:
            barra, k2 = piezas.get('barra'), trazos.get('K2')
            g1, g2 = piezas.get('registro-glifo-1'), piezas.get('glifo-pregunta')
            if not (barra and k2 and g1 and g2):
                falla('12 caminos', 'hoja 4: falta la barra, K2 o un glifo')
            else:
                bx0, by0, bx1, by1 = barra['caja']
                toca = False
                for p, q in segmentos(k2):
                    if abs(p[0] - q[0]) < 0.01 and abs(p[0] - k2['grosor'] / 2 - bx1) <= 1:
                        a, b = sorted((p[1], q[1]))
                        toca = toca or (a < by1 and b > by0)
                if not toca:
                    falla('12 caminos', 'hoja 4: K2 no toca la barra por la derecha')
                c1 = (g1['caja'][1] + g1['caja'][3]) / 2
                c2 = (g2['caja'][1] + g2['caja'][3]) / 2
                if abs(c1 - c2) > 1:
                    falla('12 caminos', 'hoja 4: los glifos a %g y %g de alto' % (c1, c2))
                if not (g1['caja'][2] <= bx0 and bx1 <= g2['caja'][0]):
                    falla('12 caminos', 'hoja 4: la barra no está entre los dos glifos')
        r27, r28 = piezas.get('rama-coseno'), piezas.get('rama-terminos')
        if r27 and r28:
            w27, h27 = r27['caja'][2] - r27['caja'][0], r27['caja'][3] - r27['caja'][1]
            w28, h28 = r28['caja'][2] - r28['caja'][0], r28['caja'][3] - r28['caja'][1]
            if abs(w27 - w28) > 1 or abs(h27 - h28) > 1:
                falla('12 caminos', '%s: 27 mide %gx%g y 28 %gx%g' % (hn, w27, h27, w28, h28))

        # 13 privado (el dibujo) ------------------------------------------------
        for s in todos:
            for pat in PATRONES:
                if re.search(pat, s):
                    falla('13 privado', '%s: patrón %s en «%s»' % (hn, pat, s))
            for u in re.findall(r'https?://\S+', s):
                if u not in URL_PERMITIDAS:
                    falla('13 privado', '%s: URL ajena en «%s»' % (hn, s))
            for w in PROHIBIDO:
                if w in s.lower():
                    falla('13 privado', '%s: término privado en «%s»' % (hn, s))

        # 16 encuentro, 17 comillas y 18 vocabulario (desde la 1.1) -------------
        if h.n == 4:
            g1, g2 = piezas.get('registro-glifo-1'), piezas.get('glifo-pregunta')
            barra, reg, perm = piezas.get('barra'), piezas.get('registro'), piezas.get('permiso')
            ok = False
            if g1 and g2 and barra:
                cy = (g1['caja'][1] + g1['caja'][3]) / 2
                for tr in h.trazos:
                    pts = tr['puntos']
                    if len(pts) != 2 or tr['color'] != h.color('preguntar'):
                        continue
                    (ax, ay), (bx, by) = pts
                    if abs(ay - cy) <= 1 and abs(by - cy) <= 1 and g1['caja'][2] <= ax <= g1['caja'][2] + 12 \
                            and g2['caja'][0] - 8 <= bx <= g2['caja'][0] and ax < barra['caja'][0] \
                            and bx > barra['caja'][2]:
                        ok = True
            if not ok:
                falla('16 encuentro', 'hoja 4: no hay trazo ocre del glifo del registro al de la lista por coseno')
            if not (perm and reg and barra and perm['caja'][0] >= reg['caja'][2]
                    and barra['caja'][0] <= perm['caja'][0] <= barra['caja'][2]):
                falla('16 encuentro', 'hoja 4: «permiso antes» no arranca en la barra o queda sobre el registro')
            if R1 not in parrafos:
                falla('18 vocabulario', 'hoja 4: el rótulo de los brazos no es la R1 literal')
        if h.n == 1 and '«%s»' % CITA not in parrafos:
            falla('17 comillas', 'hoja 1: la cita va sin «»')
        for s in parrafos:
            if re.search(r'\bbrazos?\b', s, re.I):
                falla('18 vocabulario', '%s: «brazo» en «%s»' % (hn, s))

    # 13 privado (lo que se publica) ------------------------------------------
    if not PROHIBIDO:
        falla('13 privado', 'LG06E_PRIVADOS vacía: sin la lista de términos el control no corrió')
    for nombre, ruta in (('definición', ruta_def), ('generador', os.path.abspath(pr.__file__))):
        txt = open(ruta, encoding='utf-8').read()
        for pat in PATRONES:
            if re.search(pat, txt):
                falla('13 privado', '%s: patrón %s' % (nombre, pat))
        for u in re.findall(r'https?://[^\s"\'<>)]+', txt):
            if u not in URL_PERMITIDAS:
                falla('13 privado', '%s: URL ajena %s' % (nombre, u))
        for m in BITACORA.finditer(txt):
            falla('13 privado', '%s: palabra de la bitácora «%s»' % (nombre, m.group(0)))
        low = txt.lower()
        for w in PROHIBIDO:
            if w in low:
                falla('13 privado', '%s: término privado (n.º %d de la lista)' % (nombre, PROHIBIDO.index(w) + 1))

    # 14 medir ----------------------------------------------------------------
    if medir:
        carpeta = tempfile.mkdtemp(prefix='lg06e-proy-')
        peor = 0.0
        for h in hojas:
            cajas, rc = medir_con_inkscape(h, carpeta)
            if rc != 0 or not cajas:
                falla('14 medir', 'hoja %d: Inkscape no midió (%d)' % (h.n, rc))
                continue
            for k, t in enumerate(h.textos):
                r = cajas.get(k)
                if not r:
                    continue
                lx0, ly0, lx1, ly1 = t['limite']
                est = t['caja'][2] - t['caja'][0]
                if est > 0:
                    peor = max(peor, (r[2] - r[0]) / est)
                if r[0] < lx0 - TINTA or r[2] > lx1 + TINTA or r[1] < ly0 - TINTA or r[3] > ly1 + TINTA:
                    falla('14 medir', 'hoja %d: «%s» medido %s, caja %s'
                          % (h.n, t['texto'], tuple(round(v) for v in r), t['limite']))
                if r[0] < M - TINTA or r[2] > W - M + TINTA or r[1] < M - TINTA or r[3] > H - M + TINTA:
                    falla('14 medir', 'hoja %d: «%s» medido fuera del margen' % (h.n, t['texto']))
        print('14 medir: el ancho real sobre el estimado llega a %.3f' % peor)

    # 15 gris -----------------------------------------------------------------
    if Image:
        muestras = {}
        for n, tid in ((2, 'K1a'), (4, 'K2')):
            png = os.path.join(raiz_def, 'hoja-%02d.png' % n)
            h = next((x for x in hojas if x.n == n), None)
            tr = h and next((x for x in h.trazos if x['id'] == tid), None)
            if not (tr and os.path.exists(png)):
                continue
            im = Image.open(png).convert('RGB')
            (xa, ya), (xb, yb) = tr['puntos'][0], tr['puntos'][1]
            grises = []
            for k in range(1, 40):
                x = xa + (xb - xa) * k / 40
                y = ya + (yb - ya) * k / 40
                r, g, b = im.getpixel((int(round(x)), int(round(y))))
                grises.append(0.299 * r + 0.587 * g + 0.114 * b)
            muestras[n] = (min(grises), bool(tr['guiones']))
        if len(muestras) == 2:
            dif = abs(muestras[2][0] - muestras[4][0])
            print('15 gris: indexar %.0f · preguntar %.0f (diferencia %.0f; preguntar a rayas: %s)'
                  % (muestras[2][0], muestras[4][0], dif, 'sí' if muestras[4][1] else 'no'))
            if dif < 40 and muestras[2][1] == muestras[4][1]:
                falla('15 gris', 'diferencia de %.0f sin segundo canal' % dif)

    print('Hojas: %d · renglones: %d · términos privados: %d'
          % (len(hojas), sum(len(h.textos) for h in hojas), len(PROHIBIDO)))
    if fallas:
        for c, m in fallas:
            print('ROJO %s: %s' % (c, m))
        print('ROJO: %d fallas' % len(fallas))
        return 1
    if medir:
        print('VERDE: 18 controles')
    else:
        print('VERDE: 17 controles (14 medir: no corrió; con --medir, 18)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
