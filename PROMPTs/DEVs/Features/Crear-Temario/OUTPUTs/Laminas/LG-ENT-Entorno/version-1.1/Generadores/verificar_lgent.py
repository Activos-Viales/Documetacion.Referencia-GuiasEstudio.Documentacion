#!/usr/bin/env python3
"""LG-ENT · verificador. Copia adaptada de LC-00-Conjunto/Generadores/verificar_lc00.py.
Usa la maquetación de lgent.py (la misma que dibuja) y comprueba:

1. inventario: cada elemento del concepto (Trazado §6) está en la definición, con su texto exacto;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lc00.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes;
y, por la especificación §3.11: 5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px;
7. ninguna línea pasa sobre un texto;
y, por la revisión 1.0 (H13, versión 1.1):
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. cada tramo con puertos deja 40 px o más de trazo visible, y los puertos no se pisan entre sí;
10. ninguna decoración interna de una forma (franja, rombo, círculo, poste) cruza el texto de esa forma.

y, por el concepto de la lámina (Trazado §6):
11. recorrido: cada caja tiene su flecha a la siguiente, de la guía de instalación sale la flecha
    al destino y la CI va punteada; cada caja está en su franja;
12. lo que se ve primero: el destino es la caja más grande, está a la derecha de todo, y el
    repositorio (caja 1·2) está a la izquierda de todo y arriba.

Uso:  python3 Generadores/verificar_lgent.py     (sale con 1 si algo falla)
Lo privado: los términos llegan por la variable LGENT_PRIVADOS (o LC00_PRIVADOS), separados por comas.
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lgent as lc00  # noqa: E402  (mismo nombre interno que en LC-00)

# ---------------------------------------------------------------------------
# 1. Inventario: los 16 elementos del concepto (Trazado §6, tabla «Elementos,
#    con su texto exacto»), con id y los fragmentos que su texto tiene que
#    contener. Las cajas 3 a 11 y 13 se parten en pregunta y artefacto: la
#    flecha «→» del texto exacto es la flechita dibujada entre las dos.
#    Suma lo que la lámina agrega para leerse (franjas, siglas, rótulo).
# ---------------------------------------------------------------------------
PASOS = [  # (id, pregunta, artefacto) — texto exacto del concepto, sin las comillas invertidas
    ('C3', '¿Quién cambió qué y cómo entra mi cambio?', 'Repositorio, rama corta y PR (pedido de integración) revisado'),
    ('C4', '¿Qué no viaja con el clon?', '.gitignore y .env.example'),
    ('C5', '¿De quién es cada parte?', 'Licencia y avisos de terceros'),
    ('C6', '¿Cómo corre la base sin instalarla?', 'PostGIS en un contenedor'),
    ('C7', '¿Y si lo borro?', 'Volumen: los datos sobreviven'),
    ('C8', '¿Compilamos todos con lo mismo?', 'global.json, etiquetas, .gitattributes'),
    ('C9', '¿Cómo corre donde no hay SDK?', 'Imagen de la API y del panel'),
    ('C10', '¿Todo con un comando y en orden?', 'compose.yaml: base → API → panel'),
    ('C11', '¿Qué lee quien instala sin nosotros?', 'Guía de instalación'),
    ('C13', '¿Quién comprueba cada cambio?', 'CI (integración continua): cada PR, en verde o en rojo (opcional)'),
]
INVENTARIO = [
    ('TITULO', ['Entorno, contenedores, Git y CI: el mismo repositorio, el mismo sistema']),          # 1
    ('APERTURA', ['¿Cómo levanta el sistema en una computadora que nunca lo tuvo?']),                 # 2
] + [(i, [q, a]) for i, q, a in PASOS] + [                                                           # 3 a 11, 13
    ('D12', ['Otra computadora: sistema desde cero (E4)']),                                          # 12
    ('LEY-FRANJAS', ['Antes de la guía 1', 'Después de la guía 1', 'Con la guía 2']),                # 15
    ('NOTA', ['Mismo SDK no es misma imagen: eso pide digest (opcional)']),                           # 16
    ('F1-T', ['Antes de la guía 1']), ('F2-T', ['Después de la guía 1']), ('F3-T', ['Con la guía 2']),
    ('SIGLAS', ['PR pedido de integración', 'CI integración continua', 'SDK', 'E4']),
    ('ROTULO', ['LG-ENT · borrador para la revisión de quien pidió · 2026-12-08', 'A3 apaisado', 'LG-ENT.def.json']),
]
# Franja de cada caja (el recorrido va en tres franjas, una por parte de la guía; Trazado §2 y §6)
FRANJA = {'C3': 'F1', 'C4': 'F1', 'C5': 'F1', 'C6': 'F1', 'C7': 'F1', 'C8': 'F1',
          'C9': 'F2', 'C10': 'F2', 'C11': 'F2', 'C13': 'F3'}
# 14. Flechas: de cada artefacto al siguiente y de la guía de instalación al destino; la CI, punteada
RECORRIDO = ['C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9', 'C10', 'C11', 'D12']
PUNTEADAS = [('C13', 'D12')]
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LC00_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LGENT_PRIVADOS', os.environ.get('LC00_PRIVADOS', '')).split(',')
             if t.strip()]
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|mnt|opt|srv)/', r'https?://']
TOL = 1.0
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
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'recorrido',
                              'lo-que-se-ve-primero', 'privado')}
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
    # 11. recorrido (elemento 14) y franjas (elemento 15)
    pares = {(c.get('de'), c.get('a')): c for c in L.trazos}
    for a, b in zip(RECORRIDO, RECORRIDO[1:]):
        c = pares.get((a, b))
        if c is None:
            fallas['recorrido'].append('falta la flecha %s → %s' % (a, b))
        elif L.d['trazos'][c['estilo']].get('dash') or not L.d['trazos'][c['estilo']].get('flecha'):
            fallas['recorrido'].append('%s → %s no es una flecha llena' % (a, b))
    for a, b in PUNTEADAS:
        c = pares.get((a, b))
        if c is None or not L.d['trazos'][c['estilo']].get('dash'):
            fallas['recorrido'].append('%s → %s tiene que ir punteada' % (a, b))
        if not L.ids.get(a, {}).get('dash') and not L.prop(L.ids.get(a, {}), 'dash'):
            fallas['recorrido'].append('la caja %s tiene que ser punteada' % a)
    for cid, fid in FRANJA.items():
        if cid in L.ids and fid in L.ids and not dentro(L.ids[cid]['_r'], L.ids[fid]['_r']):
            fallas['recorrido'].append('%s no está dentro de la franja %s' % (cid, fid))
    # 12. lo que se ve primero: destino, la más grande y a la derecha; el repositorio, a la izquierda
    def area(r):
        return (r[2] - r[0]) * (r[3] - r[1])
    cajas = [L.ids[c] for c in FRANJA if c in L.ids]
    if 'D12' in L.ids and cajas:
        d12 = L.ids['D12']['_r']
        if any(area(c['_r']) >= area(d12) for c in cajas):
            fallas['lo-que-se-ve-primero'].append('el destino no es la caja más grande')
        if any(c['_r'][2] > d12[0] for c in cajas):
            fallas['lo-que-se-ve-primero'].append('hay una caja a la derecha del borde izquierdo del destino')
        c3 = L.ids['C3']['_r']
        if any(c['_r'][0] < c3[0] - TOL or c['_r'][1] < c3[1] - TOL for c in cajas):
            fallas['lo-que-se-ve-primero'].append('el repositorio (C3) no está a la izquierda y arriba')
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
    # privado
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LG-ENT · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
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
