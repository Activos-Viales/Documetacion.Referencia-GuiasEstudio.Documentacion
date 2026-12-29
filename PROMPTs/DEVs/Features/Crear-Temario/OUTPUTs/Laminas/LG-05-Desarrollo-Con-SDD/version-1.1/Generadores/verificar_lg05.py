"""LG-05 · verificador. Copia adaptada de LC-00-Conjunto/Generadores/verificar_lc00.py.
Usa la maquetación de lg05.py (la misma que dibuja) y comprueba:

1. inventario: cada elemento del concepto (Trazado G5 §6, elementos 1 a 20, y las filas P, S,
   0 a 4d y las dos vueltas de su tabla) está en la definición, con su texto literal;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lg05.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen, tocan sus bordes, están todas las que pide
   el concepto y cada vuelta y cada liga va del paso que dice al que dice;
5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px; 7. ninguna línea pasa sobre un texto;
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. puertos (no se usan en LG-05; el control queda);
10. ninguna decoración interna de una forma (ícono de persona, de asistente) cruza su texto;
11. orden: pasos y banda de izquierda a derecha, banda arriba del ciclo, pastillas bajo su paso;
12. cruces (1.1, H1): dos trazos sólo se cruzan donde uno de ellos marca el puente (`cruces`);
y lo privado: IP, rutas de máquina, URL y los términos de la variable LG05_PRIVADOS.

Uso:  python3 Generadores/verificar_lg05.py      (sale con 1 si algo falla)
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg05  # noqa: E402

# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos que su texto tiene que contener). Sale de la
#    especificación §3.4-§3.10 y del despacho (AJ-8, AJ-9, AJ-10). AJ-5 no se dibuja.
# ---------------------------------------------------------------------------
INVENTARIO = [
    # elemento 1: título
    ('TITULO', ['Guía 5 · Desarrollo con SDD: el mapa en dos niveles']),
    # elemento 2: pregunta de entrada (T-N8.0.1)
    ('ENTRADA', ['Si ya sé bajar de un problema a las tareas, ¿qué cambia cuando una porción se construye con SDD?']),
    # elemento 3: banda de producto, con las pastillas literales de LG-03 (1, 2, 3, 4, 6 y 9; la 5 la suma
    # el compositor, ver LEEME) y las filas P y S de la tabla
    ('BANDA-T', ['Nivel de producto (guía 3)', '¿Qué problema, visión, Goal, épicas e historias?',
                 '¿Qué historias entran en este período?', 'Sprint Goal y Sprint Backlog']),
    ('P1-A', ['Problema']), ('P2-A', ['Visión']), ('P3-A', ['Product Goal']), ('P4-A', ['Épicas']),
    ('P5-A', ['Funcionalidades descubiertas']), ('P6-A', ['Historia con criterios']),
    ('P9-A', ['Período (Sprint): hasta el próximo Encuentro']),
    ('P1-N', ['1']), ('P2-N', ['2']), ('P3-N', ['3']), ('P4-N', ['4']), ('P5-N', ['5']), ('P6-N', ['6']), ('P9-N', ['9']),
    # elemento 4: bajada (1.1, H2: nombra el Sprint Backlog, como la rama SDD de LG-03)
    ('BAJADA', ['Una historia del Sprint es la porción: una funcionalidad que atraviesa todas las capas',
                'sale del Sprint Backlog']),
    # elementos 5 a 12: pasos 0 a 3 y 4a a 4d, «número · pregunta → artefacto»
    ('S0', ['0', '¿Qué es siempre cierto en este proyecto?', 'Constitución', 'CLAUDE.md o AGENTS.md']),
    ('S1', ['1', '¿Qué existe, qué opciones hay y qué no sé?', 'Notas de una página, con fuente']),
    ('S2', ['2', '¿Qué debe hacer y por qué, sin decir cómo?', 'spec.md']),
    ('S3', ['3', '¿Qué quedó ambiguo o sin decir?', 'La spec corregida']),
    ('BUILD', ['4 · Build']),
    ('S4a', ['4a', 'plan', '¿Cómo se hace con nuestro stack y nuestras capas?', 'plan.md']),
    ('S4b', ['4b', 'tareas', '¿En qué orden, y qué criterio cierra cada paso?', 'La lista de tareas']),
    ('S4c', ['4c', 'implementar', '¿Cómo hago esta tarea sin decidir lo que la spec no dice?', 'El código de la tarea']),
    ('S4d', ['4d', 'verificar', '¿Hace lo que la spec pide?', 'Matriz criterio → prueba']),
    # elementos 13 a 16: pastillas de persona y de asistente
    ('PER-2', ['La firma']), ('ASI-1', ['Subagentes: cada uno investiga un área y devuelve un resumen']),
    ('PER-4a', ['Lo aprueba antes del código']), ('PER-4d', ['Revisa y firma']),
    ('H-PER', ['Persona']), ('H-ASI', ['Asistente']),
    # elementos 17 y 18: vueltas, con la pregunta de su fila
    ('V1-ROT', ['↺ Volver: primero la spec, después el código', '¿El código descubrió un caso que nadie previó?']),
    ('V2-ROT', ['↺ Mejorar el cómo: constitución o skill corregida', '¿Qué regla o procedimiento repetimos mal?']),
    # elemento 19: nota; elemento 20: pie
    ('NOTA', ['Lo que decide la persona no se delega']),
    # 1.1: el pie va en dos renglones (la leyenda creció); el salto de renglón reemplaza el «·» del concepto
    ('PIE', ['Parte 1, el diseño: pasos 0 a 4c', 'Parte 2, las pruebas: paso 4d y las vueltas']),
    # leyenda y rótulo (carta 014, §3.1)
    ('LEYENDA', ['Leyenda', 'número = paso', 'pastilla negra = artefacto', 'pastilla gris = paso de la guía 3',
                 'lo que hace la persona', 'pieza del asistente', 'vuelta a un paso anterior',
                 # 1.1 (H3, H5): las entradas de la familia
                 'cartel verde = la pregunta que abre', 'flecha vertical = la pregunta deja su artefacto',
                 'flecha horizontal = lleva al paso siguiente', 'azul a trazos = SDD (guía 5)']),
    ('ROTULO', ['LG-05 · borrador para la revisión de quien pidió · 2026-12-08', 'A3 apaisado', 'LG-05.def.json']),
]
# Conexiones que pide el concepto: el ciclo en orden, la banda en orden, la bajada, las dos vueltas
# y la liga de cada pastilla con su paso.
CONEXIONES = ['S0>S1', 'S1>S2', 'S2>S3', 'S3>S4a', 'S4a>S4b', 'S4b>S4c', 'S4c>S4d',
              'P1>P2', 'P2>P3', 'P3>P4', 'P4>P5', 'P5>P6', 'P6>P9', 'BAJ', 'V1', 'V2',
              'L-PER-2', 'L-PER-4a', 'L-PER-4d', 'L-ASI-1'] + \
    ['%s-P>%s-A' % (s, s) for s in ('S0', 'S1', 'S2', 'S3', 'S4a', 'S4b', 'S4c', 'S4d')]   # 1.1 (H6)
ORDEN_CICLO = ['S0', 'S1', 'S2', 'S3', 'S4a', 'S4b', 'S4c', 'S4d']
ORDEN_BANDA = ['P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P9']
BAJO_SU_PASO = {'PER-2': 'S2', 'ASI-1': 'S1', 'PER-4a': 'S4a', 'PER-4d': 'S4d'}
# Destino de cada vuelta y de cada liga (que vayan adonde dice el concepto, no sólo a un id que exista)
DESTINOS = {'V1': ('S4d', 'S2'), 'V2': ('S4d', 'S0'), 'BAJ': ('P9-A', 'S1'),   # 1.1 (H1): la porción entra por el paso 1
            'L-PER-2': ('S2', 'PER-2'), 'L-ASI-1': ('S1', 'ASI-1'),
            'L-PER-4a': ('BUILD', 'PER-4a'), 'L-PER-4d': ('BUILD', 'PER-4d')}
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LG05_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG05_PRIVADOS', '').split(',') if t.strip()]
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
    L = lg05.maquetar()
    fallas = {k: [] for k in ('inventario', 'texto', 'superposicion', 'conexiones', 'contraste', 'tamano',
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'orden',
                              'cruces', 'privado')}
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
    por_id = {c['id']: c for c in L.trazos}
    for cid, (de, a) in DESTINOS.items():
        c = por_id.get(cid)
        if c and (c.get('de'), c.get('a')) != (de, a):
            fallas['conexiones'].append('%s: va de %s a %s y debe ir de %s a %s' % (cid, c.get('de'), c.get('a'), de, a))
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
    lg05.Dibujo(L).svg()
    for nid, r in L.decos:
        for t in L.textos:
            if t['nodo'] == nid and not t.get('deco') and inter(r, caja_real(t)):
                fallas['decoraciones'].append('%s: la decoración %s cruza «%s»' % (
                    nid, tuple(round(v) for v in r), ''.join(s for s, _ in t['seg'])[:40]))
    # 11. orden de lectura: el ciclo y la banda se leen de izquierda a derecha en el orden del concepto,
    #     la banda queda arriba del ciclo y las pastillas de persona y asistente debajo de su paso
    for serie in (ORDEN_CICLO, ORDEN_BANDA):
        xs = [L.ids[i]['_r'][0] for i in serie if i in L.ids]
        if any(b <= a for a, b in zip(xs, xs[1:])):
            fallas['orden'].append('fuera de orden: ' + ' '.join(serie))
    if L.ids['BANDA']['_r'][3] >= L.ids['CICLO']['_r'][1]:
        fallas['orden'].append('la banda de producto no queda arriba del ciclo')
    for pid, paso in BAJO_SU_PASO.items():
        a, b = L.ids[pid]['_r'], L.ids[paso]['_r']
        if not (a[1] > b[3] and a[0] <= (b[0] + b[2]) / 2 <= a[2]):
            fallas['orden'].append('%s no queda debajo de %s' % (pid, paso))
    # 12. cruces: dos segmentos de trazos distintos que se cortan en el interior de ambos tienen que
    #     estar marcados como puente en uno de los dos (1.1, H1); los que se tocan en un extremo no cuentan
    def cortan(a, b, c, d):
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = a, b, c, d
        den = (bx - ax) * (dy - cy) - (by - ay) * (dx - cx)
        if abs(den) < 1e-9:
            return None
        t = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / den
        u = ((cx - ax) * (by - ay) - (cy - ay) * (bx - ax)) / den
        if 0.01 < t < 0.99 and 0.01 < u < 0.99:
            return (ax + t * (bx - ax), ay + t * (by - ay))
        return None
    for i, c1 in enumerate(L.trazos):
        for c2 in L.trazos[i + 1:]:
            for a, b in zip(c1['_p'], c1['_p'][1:]):
                for c, d in zip(c2['_p'], c2['_p'][1:]):
                    x = cortan(a, b, c, d)
                    if not x:
                        continue
                    marcados = [(L.valor(cr['p'][0]), L.valor(cr['p'][1]))
                                for cc in (c1, c2) for cr in cc.get('cruces', [])]
                    if not any(abs(mx - x[0]) <= 2 and abs(my - x[1]) <= 2 for mx, my in marcados):
                        fallas['cruces'].append('%s y %s se cruzan en (%.0f, %.0f) sin puente' % (
                            c1['id'], c2['id'], x[0], x[1]))
    # privado
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LG-05 · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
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
