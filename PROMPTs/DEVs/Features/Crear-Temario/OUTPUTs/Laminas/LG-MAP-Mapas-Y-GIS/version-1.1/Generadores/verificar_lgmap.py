#!/usr/bin/env python3
"""LG-MAP · verificador. Copiado de verificar_lc00.py (LC-00 1.1) y adaptado. Usa la maquetación
de lgmap.py (la misma que dibuja) y comprueba:

1. inventario: cada uno de los 15 elementos del concepto (Trazado §6) está en la definición, con su
   texto exacto, más los elementos que la lámina suma (etiquetas del tramo, stack, leyenda, rótulo);
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lgmap.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes; están todas las que pide el concepto;
5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px; 7. ninguna línea pasa sobre un texto;
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. cada tramo con puertos deja 40 px de trazo visible (LG-MAP no usa puertos: queda por herencia);
10. ninguna decoración interna de una forma cruza el texto de esa forma;
11. (nuevo) ninguna línea cruza una caja opaca que no sea su origen o su destino: el tramo no pasa
    por debajo de una etiqueta y las flechas no atraviesan pastillas;
y lo privado: IP, rutas de máquina, URL y los términos de LGMAP_PRIVADOS.

Uso:  python3 Generadores/verificar_lgmap.py      (sale con 1 si algo falla)
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lgmap as lc00  # noqa: E402  (el resto del código conserva el nombre)

# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos que su texto tiene que contener). Sale de la
#    especificación §3.4-§3.10 y del despacho (AJ-8, AJ-9, AJ-10). AJ-5 no se dibuja.
# ---------------------------------------------------------------------------
INVENTARIO = [
    # los 15 elementos del concepto (Trazado §6), con su texto exacto
    ('E01', ['Mapas y GIS: dónde está el tramo y quién lo ve']),
    ('F1', ['¿Sólo mostrar dónde está, o también gestionarlo por su ubicación?', 'API de mapas: muestra · GIS: gestiona y analiza']),
    ('F2', ['¿Con qué se ubica un bache sin coordenada?', 'Progresiva: ruta + km, el dato de negocio']),
    ('F3', ['¿Cómo le describo a la computadora la forma del tramo?', 'Geometría: una línea por tramo, un tipo por capa']),
    ('F4', ['¿Cómo sé que el largo sale en metros?', 'Un SRC para todo: metros, no grados']),
    ('F5', ['¿En qué archivo llega hoy la red?', 'El KMZ que exporta Google Earth']),
    ('F6', ['¿Dónde se guarda para que la base la mida y la valide?', 'PostGIS: guarda, mide y frena lo que cae fuera de la provincia']),
    ('F7', ['¿Cómo corrige un técnico sin perder quién lo hizo?', 'QGIS con su cuenta: queda fecha y autor']),
    ('F8', ['¿Qué ve quien sólo consulta?', 'Capa publicada: sin bajas, con el código de ruta, el de tramo y la progresiva para cruzarla con otros datos']),
    ('F9', ['¿Cómo lo ve el usuario del panel sin instalar nada?', 'Leaflet + OpenStreetMap: el componente de mapa']),
    ('F10', ['¿Y la cuadrilla, en el camino y sin señal? (opcional)', 'El mapa del tramo en el teléfono, con teselas propias']),
    ('E12', ['El mismo tramo, dos datos: progresiva y geometría']),
    ('E13', ['© OpenStreetMap a la vista: condición para usar el fondo']),
    ('E14', ['Componente aislado: cambiar de librería sin tocar las páginas']),
    ('Z5', ['Cómo cruza el dato de C# al mapa: guía 1, U-N4.10. Qué capa cruza: este complemento']),
    # lo que la lámina suma: el qué-se-ve-primero, las unidades, el stack (L4 de la coordinación), leyenda y rótulo
    ('TAG-P', ['progresiva']), ('TAG-G', ['geometría']), ('COD', ['RN99990020', 'ILUSTRATIVO']),
    ('K1', ['km']), ('K2', ['km']), ('MAPA', []), ('VG', []),
    ('U1', ['U-N9.1']), ('U2', ['U-N9.2']), ('U3', ['U-N9.3']), ('U4', ['U-N9.4']), ('U5', ['U-N9.5', 'opcional']),
    ('CP1', ['Panel · Blazor Interactive Server para el panel']), ('CP2', ['WebAPI · Web API REST con OpenAPI']),
    ('CP3', ['Infrastructure · EF Core · PostgreSQL con PostGIS']), ('BQ-Q', ['5', 'KMZ', '7', 'QGIS']),
    ('NUC', ['núcleo', 'Application', 'Domain']),
    ('LEY-T', ['Leyenda']), ('LEY-G', ['la pregunta que abre', 'artefacto', 'opcional', 'número de la pregunta',
                                       'cartel km: progresiva de origen y de destino', 'el tramo y sus vértices']),
    ('Z0R', ['RL-1', 'RL-2', 'RL-4', 'RL-5', 'RL-6']),
    ('LEY', ['→ la pregunta deja su artefacto', '↓ la respuesta abre la pregunta siguiente', 'Siglas', 'ILUSTRATIVO',
             'SRC sistema de referencia de coordenadas', 'GIS sistema de información geográfica',
             'KML y KMZ formato estándar para intercambiar geometrías', 'RL ruta de lectura',
             'PPS práctica profesional supervisada']),
    ('Z1-SUB', ['→ la pregunta deja su artefacto', '↓ la respuesta abre la siguiente']),
    ('ROTULO', ['LG-MAP · borrador para la revisión de quien pidió · 2026-12-08', 'A3 apaisado', 'LG-MAP.def.json']),
]
# flechas pregunta → artefacto (una por fila), el tramo y las guías de las dos etiquetas; las del eje salen de `cadenas`
CONEXIONES = ['R%d' % n for n in range(1, 11)] + ['TRAMO', 'G-P1', 'G-P2', 'G-G'] + \
    ['A%d>A%d' % (n, n + 1) for n in range(1, 10)]
# tipos opacos que ninguna línea ajena puede cruzar (control 11)
OPACOS = {'apertura', 'artefacto', 'artefacto_opc', 'placa', 'tag', 'mojon', 'num', 'numb', 'capa', 'banquina',
          'pie', 'rotulo'}
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LGMAP_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LGMAP_PRIVADOS', '').split(',') if t.strip()]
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
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'linea-sobre-caja', 'privado')}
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
    # 1.1 (revisión H1): la errata de E3 (Trazado L157) no se repite en ningún texto
    for t in L.textos:
        tx = ''.join(x for x, _ in t['seg'])
        if re.search(r'\bE3\b', tx):
            fallas['inventario'].append('%s: repite la errata «E3»' % t['nodo'])
    # 1.2 (revisión H6): «geometría» apunta a la línea, no a un vértice
    gg = [c for c in L.d['conexiones'] if c['id'] == 'G-G']
    if not gg or gg[0]['a'] in ('V1', 'V2', 'V3', 'V4', 'V5'):
        fallas['inventario'].append('G-G: la etiqueta «geometría» apunta a un vértice')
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
    # 11. ninguna línea cruza una caja opaca ajena (ni su madre ni sus hijas cuentan si son origen o destino)
    def linaje(nid):
        out, n = set(), L.ids.get(nid)
        while n is not None:
            out.add(n.get('id'))
            n = n.get('_padre')
        return out
    for c in L.trazos:
        est = L.d['trazos'][c['estilo']]
        m = est['ancho'] / 2
        exentos = linaje(c.get('de')) | linaje(c.get('a'))
        for (ax, ay), (bx, by) in zip(c['_p'], c['_p'][1:]):
            seg = (min(ax, bx) - m, min(ay, by) - m, max(ax, bx) + m, max(ay, by) + m)
            for f in L.formas:
                if f.get('tipo') not in OPACOS or f.get('id') in exentos:
                    continue
                if f.get('_padre') is not None and f['_padre'].get('id') in (c.get('de'), c.get('a')):
                    continue
                if inter(seg, f['_r'], 1.0):
                    fallas['linea-sobre-caja'].append('%s cruza la caja %s' % (c['id'], f.get('id', '?')))
    # privado
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LG-MAP · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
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
