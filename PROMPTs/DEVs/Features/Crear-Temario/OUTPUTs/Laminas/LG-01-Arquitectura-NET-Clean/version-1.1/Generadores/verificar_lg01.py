#!/usr/bin/env python3
"""LG-01 · verificador (copia adaptada de verificar_lc00.py). Usa la maquetación de lg01.py (la misma que dibuja) y comprueba:

1. inventario: cada elemento que la especificación ubica está en la definición, con su texto;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lg01.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes;
y, por la especificación §3.11: 5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px;
7. ninguna línea pasa sobre un texto;
y, por la revisión 1.0 (H13, versión 1.1):
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. cada tramo con puertos deja 40 px o más de trazo visible, y los puertos no se pisan entre sí;
10. ninguna decoración interna de una forma (franja, rombo, círculo, poste) cruza el texto de esa forma.

y, por el concepto del trazado §6:
11. las flechas de dependencia son las cuatro del concepto, ninguna sale del núcleo hacia afuera,
    Application no queda encima de Infrastructure y las capas externas van lado a lado;
12. cada capa lleva la marca del paso que le toca, con el mismo círculo que el de las tarjetas
    (relleno de tinta, número blanco: revisión H2, versión 1.1);
13. el recorrido usa sólo el trazo fino «sigue» (revisión H1) y la placa de las historias
    queda unida al paso 4 (revisión H6).

Uso:  python3 Generadores/verificar_lg01.py      (sale con 1 si algo falla)
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg01 as lc00  # noqa: E402

# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos que su texto tiene que contener). Sale de la
#    especificación §3.4-§3.10 y del despacho (AJ-8, AJ-9, AJ-10). AJ-5 no se dibuja.
# ---------------------------------------------------------------------------
INVENTARIO = [
    ('E01', ['Guía 1 · Arquitectura .NET Clean']),
    ('E02', ['¿Dónde va cada pieza del alta de un tramo, y quién puede depender de quién?']),
    ('K0', ['0', '¿Qué duele del esquema que ya conozco?', 'el alta clásica anotada (EJ-N1.17)']),
    ('K1', ['1', '¿Hacia dónde apuntan las flechas?', 'el mapa de referencias (EJ-N1.11)']),
    ('K2', ['2', '¿Quién arma la aplicación antes del primer pedido?',
            'el arranque en sus versiones (EJ-N1.21, cap. 4; el Program.cs comentado, EJ-N1.20, llega al cerrar la API)']),
    ('K3', ['3', '¿Qué es verdad del tramo, se guarde como se guarde?', 'la entidad Tramo (EJ-N1.12)']),
    ('K4', ['4', '¿Qué quiere hacer el usuario?', 'el caso de uso con su prueba sin base (EJ-N1.13)']),
    ('K5', ['5', '¿Cómo decido y dejo constancia?', 'el ADR (EJ-N1.15, cap. 12, antes de la persistencia)']),
    ('K6', ['6', '¿Cómo se vuelve fila y cómo cambia la tabla sin perder la cuenta?', 'la migración (EJ-N2.7, EJ-N2.8)']),
    ('K7', ['7', '¿Qué publica la API y quién puede llamarla?',
            'el contrato y la matriz nivel × operación (EJ-N3.6, EJ-N3.11)']),
    ('K8', ['8', '¿Qué ve la persona y por dónde navega?', 'el flujo del alta y el panel (EJ-N4.10, EJ-N4.20)']),
    ('E12', ['Domain · lo que es verdad del tramo']),
    ('E13', ['Application · lo que quiere hacer el usuario']),
    ('E14', ['Infrastructure · EF Core · PostgreSQL con PostGIS']),
    ('E15', ['WebAPI · Web API REST con OpenAPI']),
    ('E16', ['Panel · Blazor Interactive Server para el panel']),
    ('E17', ['Las dependencias apuntan hacia adentro · todo sobre .NET 10 y C#']),
    ('E18', ['Contenedores, Git y CI: complemento de Entorno']),
    ('E19', ['Mapa: bundle JS con Leaflet; sigue en el complemento de Mapas']),
    ('E20', ['Las historias llegan dadas del caso: se aprenden a producir en la guía 3']),
    ('NUC', ['núcleo']),
    ('ROTULO', ['LG-01 · borrador para la revisión de quien pidió · 2026-12-08']),
]
# Las cuatro flechas de dependencia del concepto (trazado §6): de -> a. Ninguna otra.
DEPENDENCIAS = {('E14', 'E13'), ('E15', 'E13'), ('E16', 'E13'), ('E13', 'E12')}
NUCLEO = {'E12', 'E13'}
# Marca de paso de cada capa (boceto del trazado §6: Panel 8, WebAPI 7, Infra 6, núcleo 3 y 4)
MARCAS = {'E16': '8', 'E15': '7', 'E14': '6', 'E13': '4', 'E12': '3'}
CONEXIONES = ['D-PAN', 'D-API', 'D-INF', 'D-APP', 'H-K4'] + ['R%d' % i for i in range(8)]
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LG01_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG01_PRIVADOS', '').split(',') if t.strip()]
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
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'concepto', 'privado')}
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
    # 11. reglas del concepto (trazado §6)
    deps = {(c['de'], c['a']) for c in L.trazos if c['estilo'] == 'dep'}
    if deps != DEPENDENCIAS:
        fallas['concepto'].append('flechas de dependencia: sobran %s, faltan %s' % (
            sorted(deps - DEPENDENCIAS), sorted(DEPENDENCIAS - deps)))
    for de, a in deps:
        if de in NUCLEO and a not in NUCLEO:
            fallas['concepto'].append('la flecha %s -> %s sale del núcleo hacia afuera' % (de, a))
    for c in L.trazos:
        if c['estilo'] == 'dep':
            (ax, ay), (bx, by) = c['_p'][0], c['_p'][-1]
            x0, y0, x1, y1 = L.ids[c['a']]['_r']
            if not (x0 <= bx <= x1 and abs(by - y0) <= 2):
                fallas['concepto'].append('%s no llega al borde de %s' % (c['id'], c['a']))
    if 'E13' in L.ids and 'E14' in L.ids and L.ids['E13']['_r'][3] <= L.ids['E14']['_r'][1]:
        fallas['concepto'].append('Application queda apilada encima de Infrastructure')
    ext = [L.ids[k]['_r'] for k in ('E14', 'E15', 'E16') if k in L.ids]
    if len({round(r[1]) for r in ext}) != 1 or len({round(r[3]) for r in ext}) != 1:
        fallas['concepto'].append('las capas externas no van lado a lado (alturas distintas)')
    nuc = L.ids.get('NUC')
    if nuc:
        for k in NUCLEO:
            if k in L.ids and not dentro(L.ids[k]['_r'], nuc['_r']):
                fallas['concepto'].append('%s no está dentro del núcleo' % k)
    # 12. marca de paso de cada capa
    for k, num in MARCAS.items():
        m = L.ids.get(k + '-M')
        if m is None or texto_de(m) != num:
            fallas['concepto'].append('%s: falta la marca del paso %s' % (k, num))
            continue
        kn = L.ids.get('K%s-N' % num)
        if kn and L.prop(m, 'fill') != L.prop(kn, 'fill'):
            fallas['concepto'].append('%s: la marca no usa el círculo de la tarjeta %s' % (k, num))
    # 13. el recorrido con su trazo propio; la placa de las historias, unida al paso 4
    for c in L.trazos:
        if (c['id'].startswith('R') or c['id'].startswith('K')) and c['estilo'] != 'sigue':
            fallas['concepto'].append('%s: el recorrido usa el trazo %s' % (c['id'], c['estilo']))
    if not any(c['de'] == 'E20' and c['a'] == 'K4' for c in L.trazos):
        fallas['concepto'].append('la placa de las historias no está unida al paso 4')
    # privado
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LG-01 · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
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
