#!/usr/bin/env python3
"""LG-07 · verificador. Usa la maquetación de lg07.py (la misma que dibuja) y comprueba:

1. inventario: cada elemento que la especificación ubica está en la definición, con su texto;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lg07.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes;
y, como LC-00: 5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px;
7. ninguna línea pasa sobre un texto;
y, heredados de LC-00 1.1:
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. cada tramo con puertos deja 40 px o más de trazo visible, y los puertos no se pisan entre sí;
10. ninguna decoración interna de una forma (ranura, semáforo, bandejas, flechas del puente) cruza su texto;
y, propios de LG-07:
11. cada marca Pn del teléfono está dentro del elemento que la pregunta n responde;
12. cada flecha del recorrido (de un artefacto al siguiente) deja 30 px o más a la vista.

Partido de LC-00-Conjunto/Generadores/verificar_lc00.py (1.1); cambian el inventario,
las conexiones y la variable de lo privado (LG07_PRIVADOS), y se suman 11 y 12.

Uso:  python3 Generadores/verificar_lg07.py      (sale con 1 si algo falla)
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg07 as lc00  # noqa: E402

# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos que su texto tiene que contener). Sale del
#    concepto de la lámina (Trazado de la guía 7, §6): los 18 elementos con su
#    texto exacto, las 8 preguntas con su artefacto y su unidad, y el rótulo de
#    la carta 014 (§3.1). El texto se compara sin las marcas `código` y **negrita**.
# ---------------------------------------------------------------------------
ELEMENTOS = [
    ('PREG', ['¿Cómo anota la cuadrilla un problema sin señal?']),                       # 1
    ('NATIVO', ['Contenedor nativo (MAUI) · se instala por tienda']),                   # 2
    ('CONTENIDO', ['Contenido (Blazor WebAssembly) · llega por el canal']),             # 3
    ('WEBVIEW', ['HybridWebView']),                                                      # 4
    ('PUENTE', ['Puente: un solo método']),                                              # 5
    ('PUENTE', ['Catálogo: requires / optional']),                                       # 6
    ('OTA-7', ['Índice firmado · se verifica antes de leer']),                           # 7
    ('OTA-8', ['Bajar no es aplicar: se activa al abrir la app cerrada']),               # 8
    ('OTA-9', ['Sin “Listo”, vuelve a la anterior']),                                    # 9
    ('BASE', ['Base local (SQLite)']),                                                   # 10
    ('OUTBOX', ['Outbox: espera la señal']),                                             # 11
    ('ENVIO-T', ['Se envía una vez, con su autor']),                                     # 12
    ('COMPUERTA', ['Compuerta: rojo visto antes del verde']),                            # 13
    ('API', ['API de la guía 1']),                                                       # 14
    ('TOQUE', ['Un toque crea el hallazgo (E5 · PdC-8)']),                               # 15
    ('NOTA-16', ['Blazor Hybrid: no es esto']),                                          # 16
    ('TIENDA', ['Tienda']),                                                              # 17
    ('CANAL', ['Canal firmado']),                                                        # 18
]
RECORRIDO = [
    ('¿Por qué el panel no sirve en el camino?', 'La tabla «por tienda / por el canal»', 'U-N13.1'),
    ('¿Qué se instala y qué arranca primero?', 'El MauiProgram leído y comentado', 'U-N13.2'),
    ('¿Dónde corren las pantallas?', 'La versión activa servida al HybridWebView', 'U-N13.3'),
    ('¿Cómo pide una pantalla el GPS o la cámara?', 'La declaración requires / optional', 'U-N13.4'),
    ('¿Cómo llega una pantalla nueva, y quién la firmó?', 'La publicación firmada, vista en rojo y en verde', 'U-N13.5'),
    ('¿Dónde espera el hallazgo sin señal, y en nombre de quién sale?', 'La fila en el outbox', 'U-N13.6'),
    ('¿Cómo sé que no rompí nada?', 'El rojo provocado y su salida', 'U-N13.7'),
    ('¿Cómo llega a la base de la guía 1?', 'El hallazgo con su autor, PdC-8', 'U-N13.8'),
]
# La pregunta n del recorrido lleva su número Pn en el teléfono, junto al elemento que la responde
# (boceto del concepto): P1 en la tienda y en el canal, P5 en el canal, P8 en la API y en el toque.
MARCAS = {'P1-T': ('P1', 'TIENDA'), 'P1-C': ('P1', 'CANAL'), 'P2': ('P2', 'NATIVO'), 'P3': ('P3', 'CONTENIDO'),
          'P4': ('P4', 'PUENTE'), 'P5': ('P5', 'CANAL'), 'P6': ('P6', 'BASE'), 'P7': ('P7', 'COMPUERTA'),
          'P8-A': ('P8', 'API'), 'P8-T': ('P8', 'TOQUE')}
INVENTARIO = ELEMENTOS + [
    ('Q%d' % (i + 1), [q, u]) for i, (q, a, u) in enumerate(RECORRIDO)] + [
    ('A%d' % (i + 1), [a]) for i, (q, a, u) in enumerate(RECORRIDO)] + [
    ('R%d-N' % (i + 1), ['P%d' % (i + 1)]) for i in range(8)] + [
    (m, [t]) for m, (t, _) in MARCAS.items()] + [
    ('Z0-TIT', ['Aplicaciones móviles con UICascaron']),
    ('Z0-SUB', ['8 unidades', 'N13', 'E5']),
    ('Z0-RUTA', ['RL-6']),
    ('PREG', ['y cómo llega a la oficina sin perderse ni repetirse']),
    ('Z2-TIT', ['El recorrido, de P1 a P8']),
    ('SIG', ['Siglas', 'API interfaz de programación', 'E escenario', 'GPS posicionamiento satelital', 'N núcleo',
             'PdC prueba de concepto', 'PPS práctica profesional supervisada', 'RL ruta de lectura', 'U unidad']),
    ('ROTULO', ['LG-07 · borrador para la revisión de quien pidió · 2026-12-08', 'A3 apaisado', 'LG-07.def.json']),
]
CONEXIONES = ['C-TIENDA', 'C-CANAL', 'C-LLEGADA', 'C-16', 'C-OUTBOX', 'C-ENVIO'] + [
    'A%d>A%d' % (i, i + 1) for i in range(1, 8)]
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LG07_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG07_PRIVADOS', '').split(',') if t.strip()]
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
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'privado')}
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
    # 11. marcas Pn dentro de su elemento
    fallas['marcas'] = []
    for m, (t, dueno) in MARCAS.items():
        if m in L.ids and dueno in L.ids and not dentro(L.ids[m]['_r'], L.ids[dueno]['_r']):
            fallas['marcas'].append('%s no está dentro de %s' % (m, dueno))
    # 12. flechas del recorrido a la vista
    fallas['recorrido'] = []
    for c in L.trazos:
        if '>' in c['id']:
            (ax, ay), (bx, by) = c['_p'][0], c['_p'][-1]
            if by - ay < 30:
                fallas['recorrido'].append('%s: %.0f px a la vista (mínimo 30)' % (c['id'], by - ay))
    # privado
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LG-07 · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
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
