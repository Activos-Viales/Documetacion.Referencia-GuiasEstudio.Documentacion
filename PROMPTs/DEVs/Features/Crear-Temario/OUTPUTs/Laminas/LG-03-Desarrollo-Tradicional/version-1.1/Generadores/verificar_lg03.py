#!/usr/bin/env python3
"""LG-03 · verificador. Copia adaptada de LC-00/Generadores/verificar_lc00.py (2026-12-08).
Usa la maquetación de lg03.py (la misma que dibuja) y comprueba:

1. inventario: cada uno de los 20 elementos del concepto (trazado de la guía 3, §6) está en la
   definición, con su texto exacto; y los 15 pasos, en el orden de la tabla;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lg03.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes; están todas las del concepto;
5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px; 7. ninguna línea pasa sobre un texto;
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. puertos (ningún trazo de esta lámina los usa: queda por compatibilidad con LC-00);
10. ninguna decoración interna de una forma (riel, franja, círculo) cruza el texto de esa forma;
11. la cifra de cada círculo numerado entra en el círculo (versión 1.1, revisión H8);
y lo privado: IP, rutas de máquina, URL y los términos de la variable LG03_PRIVADOS. Sin esa
lista el control sale ROJO («SIN LISTA»): un verde sin lista no prueba nada (revisión H7).

Uso:  python3 Generadores/verificar_lg03.py      (sale con 1 si algo falla)
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg03 as lc00  # noqa: E402  (mismo nombre interno que en LC-00)

# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos que su texto tiene que contener). Sale del
#    trazado de la guía 3, §6, «Elementos, con su texto exacto» (20) y la tabla
#    «Las preguntas en orden, con su artefacto» (15 pasos).
# ---------------------------------------------------------------------------
PASOS = [
    ('¿Qué problema queremos resolver?', 'Problema'),
    ('¿Qué producto imaginamos para resolverlo?', 'Visión'),
    ('¿Cuál es el gran objetivo del producto en esta etapa?', 'Product Goal'),
    ('¿Qué grandes capacidades necesita el producto?', 'Épicas'),
    ('¿Cómo sabemos qué necesita cada rol del sistema?', 'Funcionalidades descubiertas'),
    ('¿Qué puede hacer un usuario concreto?', 'Historia con criterios'),
    ('¿Qué trabajo de implementación hace falta?', 'Tareas por capa: una porción vertical'),
    ('¿Qué trabajo conocido existe para hacer evolucionar el producto?', 'Product Backlog · refinamiento continuo'),
    ('¿Qué subconjunto de ese trabajo vamos a completar ahora?', 'Período (Sprint): hasta el próximo Encuentro'),
    ('¿Qué valor concreto queremos entregar al finalizar este período (Sprint)?',
     'Sprint Goal: un resultado, no una lista de tareas'),
    ('¿Qué plan reúne el porqué, el qué y el cómo de este período (Sprint)?',
     'Planning → Sprint Backlog (a trazos: opcionales)'),
    ('¿Cómo vamos hacia el objetivo del período y qué hay que ajustar?', 'Incidencia al día'),
    ('¿Cómo demuestro que la historia cumple sus criterios?', 'Casos y plan de pruebas (guía 2)'),
    ('¿Qué versión demostrable sale de este período?', 'Incremento: sólo lo que cumple el terminado'),
    ('¿Qué resultado dio el período y qué se adapta?', 'Compromiso validado'),
]
INVENTARIO = [
    # elemento 1
    ('TIT', ['Guía 3 · Desarrollo tradicional: del problema a las tareas del equipo']),
    ('SUB', ['Lo dibujado a trazos es opcional para la PPS']),
] + [
    # elementos 2 a 16: pregunta, número y pastilla de cada paso
    (x, [t]) for i, (q, a) in enumerate(PASOS, 1) for x, t in (('P%d-N' % i, str(i)), ('P%d-P' % i, q), ('P%d-A' % i, a))
] + [
    # elemento 17
    ('RETRO', ['Retrospective (opcional):', '¿Cómo trabajamos mejor el próximo período?']),
    # elemento 18 (las horas, condicionales: trazado §9.2)
    ('HITOS', ['Hitos por horas:', 'Encuentros a 16, 32, 51 y 60 h', 'No es trabajo. No tiene duración.',
               'Dependencias y riesgos: se declaran y se vigilan']),
    # elemento 19
    ('Z2', ['Disciplinas', 'Negocio', 'Producto', 'Proyectos', '(esenciales)', 'Sistemas', 'Software', 'Procesos']),
    # elemento 20
    ('SDD', ['Con SDD: cada historia elegida baja a una spec (guía 5)']),
    # leyenda y rótulo (carta 014 §3.1)
    ('Z3', ['Leyenda', 'opcional para la PPS', 'flecha = la pregunta deja su artefacto',
            'eje vertical = el artefacto lleva a la pregunta siguiente', 'Siglas', 'PPS práctica profesional supervisada',
            'SDD desarrollo guiado por especificaciones']),
    ('ROTULO', ['LG-03 · borrador para la revisión de quien pidió · 2026-12-08', 'A3 apaisado', 'LG-03.def.json']),
]
# Forma que el concepto fija: el paso 1 es el cartel de entrada; el 11, a trazos (opcional).
FORMA = [('P1-P', 'cartel'), ('P11-A', 'pastilla_opc'), ('SDD', 'sdd'), ('HITOS', 'riel')] + \
    [('DISC-%d' % i, 'disc') for i in range(1, 7)] + [('DISC-E', 'llave')]   # revisión H3: una sola forma
MARGEN_CIRCULO = 4    # px libres entre la cifra y el borde del círculo (revisión H8)
# Conexiones del concepto: una flecha por paso (pregunta → artefacto), la cadena del eje,
# el lazo 15 → 8 (elemento 17) y la bajada a SDD desde el paso 11 (elemento 20).
CONEXIONES = ['H%d' % i for i in range(1, 16)] + ['P%d-A>P%d-A' % (i, i + 1) for i in range(1, 15)] + ['LAZO', 'BAJADA']
EXTREMOS = {'LAZO': ('P15-A', 'P8-A'), 'BAJADA': ('P11-A', 'SDD')}
A_TRAZOS = ['H11', 'LAZO', 'BAJADA']
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LG03_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG03_PRIVADOS', '').split(',') if t.strip()]
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|mnt|opt|srv)/', r'https?://']
TOL = 1.0


def cifra_en_circulo(w, alto_cifra, diametro, margen=MARGEN_CIRCULO):
    """¿Entra un renglón de ancho w y alto de cifra alto_cifra en un círculo? Mide la cuerda del
    círculo a la altura del borde de la cifra (las cifras ocupan 0,73 em, altura de versal)."""
    r = diametro / 2
    h = alto_cifra / 2
    if h >= r:
        return False, 0.0
    media = (r * r - h * h) ** 0.5 - margen
    return w / 2 <= media, 2 * media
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
    L = lc00.maquetar()
    fallas = {k: [] for k in ('inventario', 'texto', 'superposicion', 'conexiones', 'contraste', 'tamano',
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'circulos', 'privado',
                              'forma')}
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
    # 1 bis. forma, orden de los pasos, extremos del lazo y de la bajada, y lo opcional a trazos
    for nid, tipo in FORMA:
        if nid in L.ids and L.ids[nid].get('tipo') != tipo:
            fallas['forma'].append('%s: tipo %s, se esperaba %s' % (nid, L.ids[nid].get('tipo'), tipo))
    # revisión H1: la placa de la Retrospective toca el lazo (su borde derecho sobre el tramo vertical)
    lazo = next((c for c in L.trazos if c['id'] == 'LAZO'), None)
    if lazo and 'RETRO' in L.ids:
        xl = lazo['_p'][1][0]
        if abs(L.ids['RETRO']['_r'][2] - xl) > 4:
            fallas['forma'].append('RETRO: su borde derecho (x %.0f) no toca el lazo (x %.0f)' % (L.ids['RETRO']['_r'][2], xl))
    # revisión H4: el riel lleva las horas bajo cada rombo y el 0 h
    if 'HITOS' in L.ids:
        hs = L.ids['HITOS'].get('hitos', [])
        rot = {''.join(x for x, _ in t['seg']) for t in L.textos if t['nodo'] == 'HITOS' and t.get('deco')}
        for h in [0] + hs:
            if '%d h' % h not in rot:
                fallas['forma'].append('HITOS: falta el rótulo «%d h» del riel' % h)
    ys = [L.ids['P%d-A' % i]['_r'][1] for i in range(1, 16) if 'P%d-A' % i in L.ids]
    if ys != sorted(ys) or len(ys) != 15:
        fallas['forma'].append('los 15 pasos no van de arriba abajo en orden')
    for c in L.trazos:
        if c['id'] in EXTREMOS and (c.get('de'), c.get('a')) != EXTREMOS[c['id']]:
            fallas['forma'].append('%s: va de %s a %s, se esperaba %s' % (c['id'], c.get('de'), c.get('a'), EXTREMOS[c['id']]))
        if c['id'] in A_TRAZOS and not L.d['trazos'][c['estilo']].get('dash'):
            fallas['forma'].append('%s: tiene que ir a trazos (opcional)' % c['id'])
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
    # 11. la cifra de cada círculo numerado entra en el círculo (el control 2 mide la caja, no el círculo)
    for n in L.formas:
        if n.get('tipo') != 'num':
            continue
        x0, y0, x1, y1 = n['_r']
        for t in L.textos:
            if t['nodo'] != n.get('id'):
                continue
            w = t['caja_txt'][2] - t['caja_txt'][0]
            px = max(L.niveles[e['n']] for _, e in t['seg'])
            ok, cabe = cifra_en_circulo(w, px * 0.73, min(x1 - x0, y1 - y0))
            if not ok:
                fallas['circulos'].append('%s: «%s» mide %.0f px y la cuerda útil del círculo de %.0f px es %.0f' % (
                    n.get('id'), ''.join(x for x, _ in t['seg']), w, min(x1 - x0, y1 - y0), cabe))
    # privado
    if not PROHIBIDO:
        fallas['privado'].append('SIN LISTA: cargar LG03_PRIVADOS (términos separados por comas)')
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LG-03 · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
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
