#!/usr/bin/env python3
"""LG-02 · verificador. Adaptado de LC-00/Generadores/verificar_lc00.py.

Usa la maquetación de lg02.py (la misma que dibuja) y comprueba:

1. inventario: los 19 elementos del concepto (Trazado G2 §6) y las 14 preguntas de N5
   (la de apertura y las 13 de la tabla), cada una en el elemento de su columna «En»;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lg02.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes; están las que pide
   el concepto (las cuatro flechas de dependencia de G1 §6, las cinco sondas y la escalera);
5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px; 7. ninguna línea (ni la luz de una
   sonda) pasa sobre un texto; 8. ninguna decoración interna cruza el texto de su forma;
9. sondas, la única medida (concepto: «el largo de la sonda es cuánto de lo real participa»):
   - las capas que la sonda atraviesa en el dibujo son las que declara `enciende`;
   - todas tienen el mismo ancho, y su largo crece con lo real que participa:
     unitaria < con dobles < en proceso < PostGIS real < E2E;
   - sólo la E2E es punteada (opcional);
10. ninguna flecha de dependencia sale del núcleo hacia afuera;
Desde la 1.1 (aplicación de la revisión, carta 014 §3.3):
11. recorrido: los círculos 1 a 13, uno por número, cada uno en el elemento y en la pregunta que
    le da la columna «#» del Trazado G2 §6 (H1);
12. ninguna sonda une por dentro dos capas externas (H3): la E2E baja recta por el Panel y la
    llave punteada cubre las capas externas que ejercita; la sonda opcional lleva el cabezal
    punteado y las esenciales, lleno (H6);
13. la escalera: B llega a la historia, C a la matriz y la historia sigue a la matriz (H4); sus
    flechas son las finas del recorrido y las de dependencia, las gruesas (H2); la cinta lleva el
    riel punteado y la condición de ART U-N5.8 (H5);
y lo privado: IP, rutas de máquina, URL, términos por huella SHA-256 (la lista en claro no se
escribe porque el archivo puede ir a un repo público) y los de la variable LG02_PRIVADOS.

Uso:  python3 Generadores/verificar_lg02.py      (sale con 1 si algo falla)
"""
import hashlib
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg02  # noqa: E402


def P(q, art):
    return q + ' → ' + art


# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos). Elementos 1 a 19 del concepto y, en cada uno,
#    la pregunta literal de ART §5.2.1 con su artefacto (columna «En» del Trazado).
# ---------------------------------------------------------------------------
INVENTARIO = [
    ('Z0', ['Guía 2 · Pruebas: ¿qué prueba lleva cada capa?']),                                   # 1
    ('APERTURA', ['¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio?']),  # 2
    ('DOM', ['Domain · lo que es verdad del tramo']),                                               # 3 (12 de LG-01)
    ('APP', ['Application · lo que quiere hacer el usuario']),                                      # 3 (13)
    ('INFRA', ['Infrastructure · EF Core · PostgreSQL con PostGIS']),                               # 3 (14)
    ('WEBAPI', ['WebAPI · Web API REST con OpenAPI']),                                              # 3 (15)
    ('PANEL', ['Panel · Blazor Interactive Server para el panel']),                                 # 3 (16)
    ('E17', ['Las dependencias apuntan hacia adentro · todo sobre .NET 10 y C#']),                  # 3 (17)
    ('S-UNI', ['Unitaria · una regla del tramo · sin base ni pantalla',                             # 4
               P('¿Cómo verifico una regla del tramo sin base ni pantalla?', 'Una unitaria por regla, vista en rojo')]),
    ('S-DOB', ['Unitaria con dobles · el repositorio reemplazado',                                  # 5
               P('¿Qué pongo en lugar de un colaborador que no quiero ejercitar?', 'El doble elegido: stub, fake o mock')]),
    ('S-PROC', ['Integración en proceso · 201 y 400 · sin red',                                     # 6
                P('¿Cómo entro como un cliente, pero sin red?', 'La prueba en proceso: 201 y 400')]),
    ('S-PG', ['PostGIS real · cuenta de la app · fecha y autor',                                    # 7
              P('¿Cómo verifico lo que sólo la base sabe?', 'La prueba contra PostGIS con la cuenta de la app')]),
    ('S-E2E', ['E2E · entra por donde entra la persona · opcional',                                 # 8
               P('¿Cómo compruebo en cada cambio, sin una persona, que la pantalla cumple?', 'El caso E2E (opcional)'),
               P('¿Por qué esta prueba pasa una vez y falla otra sin que nadie haya tocado el código?',
                 'El caso E2E estable')]),
    ('REGLA', ['La capa más adentro que pueda responder',                                           # 9
               P('¿Cuál es la capa más adentro donde puedo responder la pregunta de esta prueba?', 'La capa de la prueba')]),
    ('PIR-T', ['La de interfaz es la más cara y no la única']),                                     # 10
    ('PIR', []),
    ('SEMAFORO', ['¿Se vio fallar una vez?']),                                                      # 11
    ('E12', ['Historia: dado, cuando, entonces', 'Matriz criterio → caso']),                        # 12
    ('E13', ['Terminado: seis puntos',                                                              # 13
             P('¿Cuándo puedo decir que una historia está hecha?',
               'La matriz criterio → caso y los seis puntos de terminado')]),
    ('E14', ['Plan de una página: qué no se prueba y quién lo firmó',                               # 14
             P('¿Qué decidimos no probar, y quién lo firmó?', 'El plan de una página')]),
    ('E15', ['Usabilidad breve: un tramo y un bacheo, una persona',                                 # 15
             P('¿Puede una persona dar de alta un tramo y un bacheo sin ayuda?', 'El registro de defectos')]),
    ('E16', ['Informe de aceptación y de usabilidad',                                               # 16
             P('¿Cómo muestro, al cerrar el compromiso, que cada historia cumple lo acordado?',
               'El informe de aceptación y de usabilidad')]),
    ('CINTA', ['Cada integración, en verde: el pipeline corre las suites',                          # 17
               'El pipeline: complemento de Entorno',
               P('¿Cómo sé que cada integración deja las pruebas en verde sin correrlas a mano?', 'El pipeline en verde')]),
    ('BIF-B', ['B: el caso sale de la historia']), ('BIF-C', ['C: el caso sale de la spec']),        # 18
    ('LEY', ['Línea llena: esencial', 'Punteada: opcional', 'Largo de la sonda: cuánto de lo real participa',  # 19
             P('¿Cuánto de lo real tiene que participar para responderla?', 'El nivel elegido'),
             'flecha gruesa = depende de', 'flecha fina = lo que sigue en la escalera',     # 1.1: H2
             'círculo = paso del recorrido']),                                              # 1.1: H1
    ('LLAVE-E2E', ['la E2E, todas, desde el panel']),                     # 1.1: H3, literal del concepto
    ('CINTA', ['la parte de CI, opcional condicionada (U-N6.6)']),         # 1.1: H5, literal de ART:L914
    ('E12-H', ['Historia: dado, cuando, entonces']), ('E12-M', ['Matriz criterio → caso']),   # 1.1: H4
    ('NUC', ['núcleo']), ('CALZADA', []), ('PERSONA', []), ('BASE', []),
    ('ROTULO', ['LG-02 · borrador para la revisión de quien pidió · 2026-12-08']),
]
CONEXIONES = ['DEP-PANEL', 'DEP-WEBAPI', 'DEP-INFRA', 'DEP-APP',
              'SONDA-UNI', 'SONDA-DOB', 'SONDA-PROC', 'SONDA-PG', 'SONDA-E2E',
              'BIF-B>E12-H', 'BIF-C>E12-M', 'E12-H>E12-M', 'E12-M>E13', 'E13>E14', 'E14>E15', 'E15>E16']
# 1.1 (H1): el recorrido, columna «#» del Trazado G2 §6: número → (elemento, comienzo de la pregunta)
RECORRIDO = {1: ('LEY-Q', '¿Cuánto de lo real'), 2: ('REGLA', '¿Cuál es la capa más adentro'),
             3: ('S-UNI', '¿Cómo verifico una regla'), 4: ('S-DOB', '¿Qué pongo en lugar'),
             5: ('S-PROC', '¿Cómo entro como un cliente'), 6: ('S-PG', '¿Cómo verifico lo que sólo'),
             7: ('S-E2E', '¿Cómo compruebo en cada cambio'), 8: ('S-E2E', '¿Por qué esta prueba'),
             9: ('E13', '¿Cuándo puedo decir'), 10: ('E16', '¿Cómo muestro'), 11: ('E14', '¿Qué decidimos'),
             12: ('E15', '¿Puede una persona'), 13: ('CINTA', '¿Cómo sé que cada integración')}
# 1.1 (H6): el cabezal de cada sonda
CABEZAL = {'SONDA-UNI': 'S-UNI', 'SONDA-DOB': 'S-DOB', 'SONDA-PROC': 'S-PROC', 'SONDA-PG': 'S-PG', 'SONDA-E2E': 'S-E2E'}
# 1.1 (H4, H2): las flechas de la escalera y su trazo
ESCALERA = {'BIF-B>E12-H': ('BIF-B', 'E12-H'), 'BIF-C>E12-M': ('BIF-C', 'E12-M'), 'E12-H>E12-M': ('E12-H', 'E12-M'),
            'E12-M>E13': ('E12-M', 'E13'), 'E13>E14': ('E13', 'E14'), 'E14>E15': ('E14', 'E15'), 'E15>E16': ('E15', 'E16')}
EXTERNAS = ['PANEL', 'WEBAPI', 'INFRA']
# Las flechas de dependencia de G1 §6: de → a. Ninguna sale del núcleo.
DEPENDENCIAS = {'DEP-PANEL': ('PANEL', 'APP'), 'DEP-WEBAPI': ('WEBAPI', 'APP'), 'DEP-INFRA': ('INFRA', 'APP'),
                'DEP-APP': ('APP', 'DOM')}
NUCLEO = {'APP', 'DOM'}
# Orden de lo real que participa (concepto, elementos 4 a 8): el largo tiene que crecer en este orden.
ORDEN_SONDAS = ['SONDA-UNI', 'SONDA-DOB', 'SONDA-PROC', 'SONDA-PG', 'SONDA-E2E']
OPCIONALES = {'SONDA-E2E'}

# Lo privado: huellas SHA-256 (16 primeros hex) de los términos prohibidos por la carta (regla 4)
# y por la regla de datos (ninguno real del organismo); se comparan contra palabras, pares y ternas.
HUELLAS = {'c1ce92f4980cf3f5', '5fc9ec8076d8c6bf', '53970d13b36105a2', '23fb7830a890976e', '28609a3035d73b5d',
           'c84eccd5d1c61841', 'fa2070a517ab5002', '407a9e8a15ffde05', 'f42e6ebefdfe3000', 'd0a483c8590a3f5f',
           '88841fc797e624c8'}
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG02_PRIVADOS', '').split(',') if t.strip()]
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|mnt|opt|srv)/', r'https?://']
TOL = 1.0


def norm(s):
    return unicodedata.normalize('NFC', ' '.join(s.split()))


def plano(p):
    if isinstance(p, dict):
        return plano(p['t'])
    if isinstance(p, list):
        return ''.join(plano(x) for x in p)
    return p


def texto_de(n):
    out = []

    def rec(m):
        for p in m.get('texto', []):
            out.append(plano(p))
        for h in m.get('hijos', []):
            rec(h)
    rec(n)
    return norm(' '.join(out)).replace('`', '').replace('**', '')


def lum(hexa):
    h = hexa.lstrip('#')
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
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


def main(L=None, mudo=False):
    L = L or lg02.maquetar()
    fallas = {k: [] for k in ('inventario', 'texto', 'superposicion', 'conexiones', 'contraste', 'tamano',
                              'linea-sobre-texto', 'decoraciones', 'sondas', 'dependencias', 'recorrido',
                              'capas-externas', 'escalera', 'privado')}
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
            fallas['texto'].append('%s: «%s» se sale %.0f px' % (t['nodo'], ''.join(s for s, _ in t['seg'])[:50], exceso))
    # 3. superposiciones
    for n in L.formas:
        hijos = n.get('hijos', [])
        for h in hijos:
            if not dentro(h['_r'], n['_r']):
                fallas['superposicion'].append('%s se sale de %s' % (h.get('id', '?'), n.get('id', '?')))
        for i, a in enumerate(hijos):
            for b in hijos[i + 1:]:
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
    # 7. ninguna línea ni luz sobre un texto
    for c in L.trazos:
        est = L.d['trazos'][c['estilo']]
        m = max(est['ancho'] / 2, est.get('luz', 0) / 2) + 4
        for (ax, ay), (bx, by) in zip(c['_p'], c['_p'][1:]):
            seg = (min(ax, bx) - m, min(ay, by) - m, max(ax, bx) + m, max(ay, by) + m)
            for t in L.textos:
                if inter(seg, caja_real(t)):
                    fallas['linea-sobre-texto'].append('%s cruza «%s» (%s)' % (
                        c['id'], ''.join(s for s, _ in t['seg'])[:40], t['nodo']))
    # 8. decoraciones internas contra el texto de su propia forma
    lg02.Dibujo(L).svg()
    for nid, r in L.decos:
        for t in L.textos:
            if t['nodo'] == nid and not t.get('deco') and inter(r, caja_real(t)):
                fallas['decoraciones'].append('%s: la decoración %s cruza «%s»' % (
                    nid, tuple(round(v) for v in r), ''.join(s for s, _ in t['seg'])[:40]))
    # 9. sondas: capas encendidas, una sola medida y su orden
    tr = {c['id']: c for c in L.trazos}
    largos, anchos = [], set()
    for sid in ORDEN_SONDAS:
        c = tr.get(sid)
        if c is None:
            fallas['sondas'].append('%s: falta' % sid)
            continue
        est = L.d['trazos'][c['estilo']]
        anchos.add(est['ancho'])
        vistas = {k for k, _ in c['_luces']}
        if c.get('llave'):
            # 1.1 (H3): la llave cubre las capas externas que están enteras debajo de ella
            ll = L.ids.get(c['llave'])
            if ll is None:
                fallas['sondas'].append('%s: la llave %s no existe' % (sid, c['llave']))
            else:
                lx0, ly0, lx1, ly1 = ll['_r']
                cub = {k for k in EXTERNAS if lx0 - TOL <= L.ids[k]['_r'][0] and L.ids[k]['_r'][2] <= lx1 + TOL
                       and ly1 <= L.ids[k]['_r'][1]}
                if cub != set(ll.get('cubre', [])):
                    fallas['sondas'].append('%s: la llave cubre %s y declara %s' % (sid, sorted(cub), sorted(ll.get('cubre', []))))
                vistas |= cub
        cab = L.ids.get(CABEZAL[sid], {})
        if bool(L.prop(cab, 'dash')) != (sid in OPCIONALES):
            fallas['sondas'].append('%s: el cabezal %s no coincide con la sonda (%s)' % (
                sid, CABEZAL[sid], 'punteado' if L.prop(cab, 'dash') else 'lleno'))
        if vistas != set(c.get('enciende', [])):
            fallas['sondas'].append('%s: atraviesa %s y declara %s' % (sid, sorted(vistas), sorted(c.get('enciende', []))))
        if bool(est.get('dash')) != (sid in OPCIONALES):
            fallas['sondas'].append('%s: %s' % (sid, 'punteada sin ser opcional' if est.get('dash') else 'opcional y llena'))
        largos.append((sid, L.largo(c)))
    if len(anchos) > 1:
        fallas['sondas'].append('las sondas tienen anchos distintos: %s' % sorted(anchos))
    for (a, la), (b, lb) in zip(largos, largos[1:]):
        if not la < lb:
            fallas['sondas'].append('%s (%.0f px) no es más corta que %s (%.0f px)' % (a, la, b, lb))
    # 10. dependencias hacia adentro
    for cid, (de, a) in DEPENDENCIAS.items():
        c = tr.get(cid)
        if c is None:
            continue
        if (c['de'], c['a']) != (de, a):
            fallas['dependencias'].append('%s va de %s a %s' % (cid, c['de'], c['a']))
        if L.d['trazos'][c['estilo']].get('flecha') is not True:
            fallas['dependencias'].append('%s sin punta' % cid)
    for c in L.trazos:
        if c['estilo'] == 'dep' and c['de'] in NUCLEO and c['a'] not in NUCLEO:
            fallas['dependencias'].append('%s sale del núcleo hacia %s' % (c['id'], c['a']))
    # 11. recorrido (1.1, H1)
    vistos_n = {}
    for m in L.marcas:
        vistos_n.setdefault(m['num'], []).append(m)
    for k, (nid, q) in RECORRIDO.items():
        ms = vistos_n.get(k, [])
        if len(ms) != 1:
            fallas['recorrido'].append('el círculo %d aparece %d veces' % (k, len(ms)))
            continue
        if ms[0]['nodo'] != nid or not ms[0]['parrafo'].startswith(q):
            fallas['recorrido'].append('el círculo %d está en %s («%s») y va en %s («%s»)' % (
                k, ms[0]['nodo'], ms[0]['parrafo'][:30], nid, q))
    for k in vistos_n:
        if k not in RECORRIDO:
            fallas['recorrido'].append('el círculo %s no está en el Trazado' % k)
    # 12. ninguna sonda une por dentro dos capas externas (1.1, H3)
    for sid in ORDEN_SONDAS:
        c = tr.get(sid)
        if c is None:
            continue
        for (ax, ay), (bx, by) in zip(c['_p'], c['_p'][1:]):
            seg = (min(ax, bx), min(ay, by), max(ax, bx), max(ay, by))
            tocadas = [k for k in EXTERNAS if inter((seg[0] - 1, seg[1] - 1, seg[2] + 1, seg[3] + 1), L.ids[k]['_r'])]
            if ay == by and tocadas:
                fallas['capas-externas'].append('%s: un tramo horizontal corre dentro de %s' % (sid, tocadas))
            elif len(tocadas) > 1:
                fallas['capas-externas'].append('%s: un tramo une %s' % (sid, tocadas))
    # 13. la escalera, las flechas y la cinta (1.1, H4, H2, H5)
    for cid, (de, a) in ESCALERA.items():
        c = tr.get(cid)
        if c is None:
            continue
        if (c['de'], c['a']) != (de, a):
            fallas['escalera'].append('%s va de %s a %s y debe ir de %s a %s' % (cid, c['de'], c['a'], de, a))
        if c['estilo'] != 'sigue':
            fallas['escalera'].append('%s con trazo %s y no el fino del recorrido' % (cid, c['estilo']))
    for cid in DEPENDENCIAS:
        if cid in tr and tr[cid]['estilo'] != 'dep':
            fallas['escalera'].append('%s sin el trazo grueso de dependencia' % cid)
    if L.d['trazos'].get('sigue', {}).get('ancho', 99) >= L.d['trazos']['dep']['ancho']:
        fallas['escalera'].append('la flecha fina no es más fina que la de dependencia')
    if L.ids.get('CINTA', {}).get('riel') != 'punteado':
        fallas['escalera'].append('la cinta no lleva el riel punteado de su condición (ART U-N5.8)')
    # lo privado
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    palabras = re.findall(r'[\wáéíóúñü.]+', todo)
    palabras = [w.strip('.') for w in palabras]
    grupos = palabras + [' '.join(palabras[i:i + 2]) for i in range(len(palabras) - 1)] + \
        [' '.join(palabras[i:i + 3]) for i in range(len(palabras) - 2)]
    for g in set(grupos):
        if hashlib.sha256(g.encode()).hexdigest()[:16] in HUELLAS:
            fallas['privado'].append('aparece un término prohibido: «%s»' % g)
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = sum(len(v) for v in fallas.values())
    if mudo:
        return fallas
    total = 0
    print('LG-02 · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
        len(L.formas), len(L.textos), len(L.trazos), len(INVENTARIO)))
    print('  largos de las sondas: ' + ' < '.join('%s %.0f' % (s.replace('SONDA-', ''), v) for s, v in largos))
    for k, v in fallas.items():
        total += len(v)
        print('  %-18s %s' % (k, 'ok' if not v else '%d FALLAS' % len(v)))
        for x in v[:60]:
            print('      - ' + x)
    print('== verificación: %s' % ('verde' if total == 0 else 'ROJO (%d)' % total))
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
