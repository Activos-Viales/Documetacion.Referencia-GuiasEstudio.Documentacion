#!/usr/bin/env python3
"""LG-01E 1.5 · verificador del póster «Mapeos de EF Core».

Importa el generador (lg01e.py) y usa la misma maquetación: lo que se dibuja es lo
que se verifica. No se publica.

Uso (desde la carpeta LG-01E):
  LG01E_PRIVADOS=<lista separada por comas> python3 Generadores/verificar_lg01e.py \\
      [--contrato ../Contrato.md] [--anexo anexo.md] [--png LG-01E.png] [--def otra.def.json]

--contrato  el contrato del pedido; de él se toma el inventario (la tabla de los 13 casos
            de la Carta que el contrato nombra). Por omisión, ../Contrato.md.
--anexo     el anexo publicado (copia de origin/main); sin él, el control 19 no corre.
--png       el PNG de impresión; sin él, la parte medida del control 21 no corre.
La lista privada se lee de LG01E_PRIVADOS; vacía, el control 14 da rojo.

Controles:
 1 inventario: 13 casos; caso, ejemplo vial, configuración, base y dueño literales contra el inventario
 2 código: cada renglón de código entero (sin partir), de 60 a 66 px, subcadena de su celda; los que
   siguen empiezan con «.»
 3 las «Lxxx» de la tabla y las dos de los códigos, contadas en la fuente y presentes en su poste
 4 necesidades: 4 paneles literales con sus filas; cada poste en el carril de su necesidad; 1 y 3
   bajo el panel blanco; la letra de cada celda del tablero es la del carril de su poste
 5 códigos de la base: 23505 sólo en 2, 8 y 9; 23503 sólo en 5 y 6; sellos sólo los previstos
 6 fuera de la base: la 13 fuera de todo carril, sin calzada ni corte; el filtro de la 12 no va en el corte
 7 cada caso nombra su dueño en su poste; 13 dueños, 9 distintos; «ver también» en 4 y 13
 8 cada texto dentro de su caja y del lienzo
 9 zonas: lo maquetado dentro de su zona; postes dentro de su carril
10 ningún texto se superpone con otro
11 tamaño mínimo (46 px) y código de 60 o más
12 ningún texto cruza una línea ni una figura que no es la suya
13 contraste de cada texto contra su fondo, 4,5:1 o más
14 privado: lista de LG01E_PRIVADOS (vacía = rojo), en el SVG, la definición y el generador
15 lo publicable: definición (sin «fuentes») y generador sin palabras de trabajo interno, rutas ni máquinas
16 toda figura dibujada está en la leyenda
17 cuentas (13 · 4 · 2 · 9), rótulo con versión y fecha, «4326» con «ILUSTRATIVO», «CASCADE» con su
   placa, la «Alternativa» a 64 o más
18 la reserva R1 de 480 px o más, vacía salvo la obra declarada (1.3: su panel, su carril y sus cabezas)
19 textos del marco, notas y leyenda literales contra el anexo (los «[…]» marcan cortes)
20 anchos medidos: ningún carácter fuera de la tabla, ningún renglón partido
21 gris: pares que distinguen algo, con su segundo canal; con --png, colores medidos en el PNG
Sumados en la 1.1, uno por defecto que la 1.0 no vio (Revision.md, H12):
22 marcas del tablero: la de cada celda es la de su necesidad (letra del panel, la marca del panel blanco
   para sus filas, sólo el rayado para la que no es un mapeo); el panel blanco repite su marca; ninguna
   palabra de la metáfora sin rótulo («banquina») y el marco rayado con su rótulo literal (H1, H3)
23 la nota 2 dibujada en un poste lleva su condición (`ComplexProperty`) (H2)
24 un renglón de código lleva sólo código: ninguna puntuación de la prosa pegada (H5)
25 muestras de la leyenda distintas entre tipos (forma y color), y el mojón con su franja (H6)
26 ningún nombre de la especificación (R1, M1…, S-B, C1…) en lo dibujado (H7)
27 el espacio entre prosa y código se dibuja con la prosa, no con la Mono (H11)
28 la placa de código lleva sólo la configuración; la «Alternativa» en su placa, bajo el corte (H9)
29 una columna de la leyenda que empieza sobre el título lleva título propio encima (H10)
Sumado en la 1.2:
30 la leyenda lleva un solo título, «Cómo leer este póster», encima de la leyenda entera: ninguna
   muestra ni texto de la leyenda empieza sobre él
Sumados en la 1.3, uno por defecto que la 1.2 no vio (Revision-1.1.md, H5):
31 filas del --anexo = casos dibujados + filas en obra (forma mínima) declaradas; cada fila en obra con su
   caso, su ejemplo vial y su dueño literales de su fila del anexo, su celda en el tablero con la letra de
   su panel, su panel literal de la línea «Cómo se lee» y su cabeza dibujada dentro de la reserva; el
   mojón cuenta las filas del anexo
32 cada «(Lnn)» de la leyenda y del rótulo del marco rayado resuelta contra el --anexo: la línea nn
   contiene el texto que la cita
Sumado en la 1.4:
33 las celdas 14 y 15 (filas en obra) remiten a la hoja compañera HC-01E: «→ HC-01E» dibujado dentro de
   su celda; la letra del panel sigue en la marca y la mira el 22
Sumados en la 1.5 (Revision-HC-01E.md, hallazgos 1, 5, 7 y 9):
34 la cabeza de cada fila en obra remite a la hoja: «→ HC-01E» dibujado dentro de la cabeza (P1)
35 la leyenda nombra la hoja compañera (un renglón con «HC-01E»); su placa es la L11 del anexo
   publicado, entera (el 19 la compara con el --anexo) (5 y 7)
36 ninguna cita de línea suelta «(L10)» o «(L6)» en la leyenda: son líneas del anexo y lo dicen,
   «(anexo L10)», porque entre paréntesis va la línea de SALIDA.md (9)
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lg01e  # noqa: E402

RAIZ = lg01e.RAIZ
ESPERADO_SELLOS = {2: ('disco', '23505'), 8: ('disco', '23505'), 9: ('disco', '23505'), 5: ('disco', '23503'),
                   6: ('disco', '23503'), 7: ('rombo', 'se guarda'), 11: ('rombo', 'acepta otro tipo'),
                   12: ('rombo', 'QGIS, ve 2')}
INTERNO = re.compile(r'\b(fases?|turnos?|sesi[oó]n(es)?|cartas?|mesas?|presidencia|costos|despacho|folio|'
                     r'bit[aá]cora|expediente)\b|quien pidió', re.I)
REMITE = ('HC-01E', '→ HC-01E')  # 1.4: la hoja compañera de las filas 14 y 15
RUTAS = re.compile(r'(/home/|/vm_ext|/vm/|/tmp/|[A-Z]:\\\\|\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b)')


def plano(s):
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)
    return re.sub(r'\s+', ' ', s.replace('**', '').replace('`', '')).strip()


def texto_dibujado(t):
    """El texto de un bloque; en el código, sólo la Mono (la puntuación de unión va aparte)."""
    if t['rol'] == 'codigo':
        return ' '.join(''.join(c[0] for c in r['corridas'] if c[1] == 'mono') for r in t['renglones'])
    return ' '.join(''.join(c[0] for c in r['corridas']) for r in t['renglones'])


def luminancia(h):
    h = h.lstrip('#')
    v = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    v = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def gris(h):
    h = h.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return round(0.299 * r + 0.587 * g + 0.114 * b)


def cajas_renglon(r):
    return (r['x'], r['base'] - r['px'] * 0.80, r['x'] + r['ancho'], r['base'] + r['px'] * 0.24)


def cruza(a, b, holgura=0):
    return a[0] < b[2] - holgura and b[0] < a[2] - holgura and a[1] < b[3] - holgura and b[1] < a[3] - holgura


def dentro(a, b, tol=0.5):
    return a[0] >= b[0] - tol and a[1] >= b[1] - tol and a[2] <= b[2] + tol and a[3] <= b[3] + tol


def leer_inventario(ruta_contrato):
    """La tabla de los 13 casos del inventario que nombra el contrato."""
    if not ruta_contrato or not os.path.exists(ruta_contrato):
        return None
    c = open(ruta_contrato, encoding='utf-8').read()
    m = re.search(r'Inventario:\s*(\S+\.md) §1', c)
    if not m:
        return None
    carta = os.path.join(os.path.dirname(ruta_contrato), m.group(1))
    if not os.path.exists(carta):
        return None
    t = open(carta, encoding='utf-8').read()
    sec = t.split('### 1.1', 1)[1].split('### 1.2', 1)[0]
    filas = {}
    for ln in sec.splitlines():
        mm = re.match(r'\| (\d+) \| ', ln)
        if mm:
            cel = [x.strip() for x in ln.strip().strip('|').split(' | ')]
            filas[int(cel[0])] = dict(caso=cel[1], vial=cel[2], config=cel[3], base=cel[4], duenio=cel[5])
    lectura = t.split('### 1.2', 1)[1].split('###', 1)[0]
    m2 = re.search(r'«(Se busca la fila.*?)»\n', lectura)
    return dict(filas=filas, como_se_lee=m2.group(1) if m2 else '', ruta=carta)


def verificar(d, contrato=None, anexo=None, png=None, privados=None, gen_texto=None, svg_texto=None):
    F = {k: [] for k in range(1, 37)}
    no_corrio = {}
    L = lg01e.maquetar(d=d)
    T = {t['id']: t for t in L.textos}
    casos = {c['n']: c for c in d['casos']}
    inv = leer_inventario(contrato)

    def textos_de(n):
        return [t for t in L.textos if t['id'].startswith('p%02d-' % n)]

    # 1 inventario
    if len(casos) != 13 or sorted(casos) != list(range(1, 14)):
        F[1].append('casos: %s' % sorted(casos))
    if inv is None:
        no_corrio[1] = 'sin contrato o sin inventario'
    else:
        if len(inv['filas']) != 13:
            F[1].append('el inventario trae %d filas' % len(inv['filas']))
        for n, f in inv['filas'].items():
            c = casos.get(n)
            if not c:
                F[1].append('falta el caso %d' % n)
                continue
            for k in ('caso', 'vial', 'duenio'):
                if c[k] != f[k]:
                    F[1].append('%d %s: «%s» ≠ «%s»' % (n, k, c[k], f[k]))
            rec = ''.join((e['union'] if i else '') + e['t'] for i, e in enumerate(c['config']))
            if plano(rec) != plano(f['config']):
                F[1].append('%d configuración no literal' % n)
            base = c['base'] + (' ' + c['alternativa'] if c.get('alternativa') else '')
            if plano(base) != plano(f['base']):
                F[1].append('%d base no literal' % n)
            # lo dibujado es la definición
            dib = ' '.join(texto_dibujado(T[i]) for i in ('p%02d-base' % n, 'p%02d-alt' % n) if i in T)
            if plano(dib) != plano(base):
                F[1].append('%d base dibujada distinta' % n)
            cod = [texto_dibujado(t) for t in textos_de(n) if t['rol'] == 'codigo']
            if cod != [e['t'] for e in c['config'] if e['modo'] == 'codigo']:
                F[1].append('%d código dibujado distinto' % n)
            if texto_dibujado(T['p%02d-caso' % n]) != c['caso'] or texto_dibujado(T['p%02d-vial' % n]) != c['vial']:
                F[1].append('%d caso o ejemplo vial dibujado distinto' % n)

    # 2 código
    for n, c in casos.items():
        cods = [t for t in textos_de(n) if t['rol'] == 'codigo']
        celda = plano(inv['filas'][n]['config']) if inv and n in inv['filas'] else None
        for k, t in enumerate(cods):
            if len(t['renglones']) != 1:
                F[2].append('%s partido en %d renglones' % (t['id'], len(t['renglones'])))
            for r in t['renglones']:
                for cc in r['corridas']:
                    if cc[1] == 'mono' and not (d['codigo_min'] <= cc[3] <= 66):
                        F[2].append('%s a %s px' % (t['id'], cc[3]))
            s = texto_dibujado(t)
            if celda is not None and s not in celda:
                F[2].append('%s no es subcadena de su celda' % t['id'])
        cfg = c['config']
        for i in range(1, len(cfg)):
            if cfg[i]['modo'] == 'codigo' and cfg[i - 1]['modo'] == 'codigo' and cfg[i]['union'] == '' \
                    and not cfg[i]['t'].startswith('.'):
                F[2].append('%d: renglón %d no empieza con «.»' % (n, i))
    if inv is None:
        no_corrio[2] = 'subcadena: sin inventario (el resto corrió)'

    # 3 Lxxx
    if inv is None:
        no_corrio[3] = 'sin inventario'
    else:
        cuenta = 0
        for n, f in inv['filas'].items():
            refs = re.findall(r'\bL\d+\b', f['base'] + ' ' + f['config'])
            cuenta += len(refs)
            dib = ' '.join(texto_dibujado(t) for t in textos_de(n))
            for r in refs:
                if not re.search(r'\b%s\b' % r, dib):
                    F[3].append('%d: falta %s' % (n, r))
        ley = ' '.join(texto_dibujado(t) for t in L.textos if t['rol'] == 'leyenda')
        for r in ('SALIDA.md:L320', 'SALIDA.md:L505'):
            cuenta += 1
            if r not in ley:
                F[3].append('leyenda: falta %s' % r)
        L.cuenta_lxxx = cuenta

    # 4 necesidades
    csl = plano(inv['como_se_lee']) if inv else None
    paneles = d['portico']['paneles']
    if len(paneles) != 4:
        F[4].append('%d paneles' % len(paneles))
    for pn in paneles:
        le = pn['letra']
        tn, tf = texto_dibujado(T['panel%s-n' % le]), texto_dibujado(T['panel%s-f' % le])
        if csl is not None and ('%s, %s' % (tn, tf) not in csl):
            F[4].append('panel %s no literal: «%s, %s»' % (le, tn, tf))
        numeros = [int(x) for x in re.findall(r'\d+', tf)]
        if sorted(set(numeros)) != sorted(set(pn['filas'] + pn.get('no_puede', []))):
            F[4].append('panel %s: filas %s' % (le, numeros))
        for n in pn['filas'] + pn.get('no_puede', []):
            p = L.postes.get(n)
            if not p or p['carril'] != le:
                F[4].append('poste %d fuera del carril %s' % (n, le))
            elif not any(dentro(p['caja'], r) for r in L.carriles[le]):
                F[4].append('poste %d no está dentro del carril %s' % (n, le))
    if csl is None:
        no_corrio[4] = 'literal de los paneles: sin inventario (el resto corrió)'
    d2 = L.paneles.get('D2')
    for n in d['portico']['blanco']['filas']:
        p = L.postes[n]
        if not d2 or p['caja'][1] < d2[3] or not any(dentro(p['caja'], r) and r[1] >= d2[3] for r in L.carriles['D']):
            F[4].append('poste %d no está bajo el panel blanco' % n)
    enobra = {c['n'] for c in d.get('obra', {}).get('casos', [])}
    for n in enobra:  # 1.3: la cabeza en obra va dentro del carril de su panel
        le = d['obra']['panel']['letra']
        if n not in L.obra_postes or not any(dentro(L.obra_postes[n]['caja'], r) for r in L.carriles.get(le, [])):
            F[4].append('cabeza %d fuera del carril %s' % (n, le))
    for n, ce in L.celdas.items():
        if n in enobra:
            continue
        if ce['letra'] != L.postes[n]['carril']:
            F[4].append('celda %d: letra %s, carril %s' % (n, ce['letra'], L.postes[n]['carril']))
    if sorted(L.celdas) != sorted(set(range(1, 14)) | enobra):
        F[4].append('celdas: %s' % sorted(L.celdas))

    # 5 códigos de la base
    for n in casos:
        dib = ' '.join(texto_dibujado(t) for t in textos_de(n))
        for cod, filas in (('23505', (2, 8, 9)), ('23503', (5, 6))):
            if (cod in dib) != (n in filas):
                F[5].append('%s en la fila %d' % (cod, n))
        s = casos[n].get('sello')
        esp = ESPERADO_SELLOS.get(n)
        if (s and (s['forma'], s['t']) != esp) or (not s and esp):
            F[5].append('sello de la fila %d: %s' % (n, s))
    for t in L.textos:
        for cod in re.findall(r'\b23\d{3}\b', texto_dibujado(t)):
            if cod not in ('23505', '23503'):
                F[5].append('código %s en %s' % (cod, t['id']))

    # 6 fuera de la base
    p13 = L.postes[13]
    if p13['carril'] != 'banquina' or any(cruza(p13['caja'], r) for rs in L.carriles.values() for r in rs):
        F[6].append('la 13 toca un carril')
    if 'calzada' in p13['partes'] or 'corte' in p13['partes'] or casos[13].get('sello'):
        F[6].append('la 13 tiene calzada, corte o sello')
    if not casos[13].get('no_es_mapeo'):
        F[6].append('la 13 sin marca «no es un mapeo»')
    if not any(f['rol'] == 'banquina' and f['fill'] == 'url(#rayado)' for f in L.formas):
        F[6].append('la banquina sin rayado')
    for n in casos:
        p = L.postes[n]
        if 'corte' not in p['partes']:
            continue
        c0, c1 = p['partes']['corte']
        for t in textos_de(n):
            if 'HasQueryFilter' in texto_dibujado(t):
                for r in t['renglones']:
                    b = cajas_renglon(r)
                    if b[1] < c1 and b[3] > c0:
                        F[6].append('HasQueryFilter bajo la calzada, en la fila %d' % n)
    if L.postes[12]['carril'] != 'D':
        F[6].append('la 12 fuera del carril D')

    # 7 dueños
    duenios = set()
    for n, c in casos.items():
        t = T.get('p%02d-due-t' % n)
        if not t or texto_dibujado(t) != '→ ' + c['duenio']:
            F[7].append('fila %d sin su dueño' % n)
        elif not dentro(cajas_renglon(t['renglones'][0]), L.postes[n]['caja']):
            F[7].append('el dueño de la fila %d fuera de su poste' % n)
        duenios.add(c['duenio'])
    # contados en la fuente: 8 temas dueños; con los «ver también», 9 ids
    ver = {re.search(r'T-N[\d.]+\d', c['ver']).group(0) for c in casos.values() if c.get('ver')}
    if len(duenios) != 8 or len(duenios | ver) != 9:
        F[7].append('%d dueños distintos, %d ids con «ver también»' % (len(duenios), len(duenios | ver)))
    for n, tema in ((4, 'T-N2.7.4'), (13, 'T-N2.7.5')):
        t = T.get('p%02d-ver' % n)
        if not t or tema not in texto_dibujado(t):
            F[7].append('fila %d sin «ver también %s»' % (n, tema))

    # 8 caja
    W, H, M = d['lienzo']['ancho'], d['lienzo']['alto'], d['lienzo']['margen']
    for t in L.textos:
        for r in t['renglones']:
            b = cajas_renglon(r)
            if not dentro(b, (M, M, W - M, H - M)):
                F[8].append('%s fuera del lienzo' % t['id'])
            if r['ancho'] > t['w'] + 0.5:
                F[8].append('%s más ancho que su bloque' % t['id'])
            cj = t['caja']
            if not cj:
                continue
            if cj[0] == 'rombo':
                _, cx, cy, diag = cj
                for (px_, py_) in ((b[0], b[1]), (b[2], b[1]), (b[0], b[3]), (b[2], b[3])):
                    if abs(px_ - cx) + abs(py_ - cy) > diag / 2.0 - 8:
                        F[8].append('%s sale del rombo' % t['id'])
                        break
            elif not dentro(b, cj):
                F[8].append('%s sale de su caja' % t['id'])

    # 9 zonas
    Z = d['zonas']
    for z, (x0, y0, x1, y1) in L.zonas_usadas.items():
        zx0, zx1, zy0, zy1 = Z[z]
        if x0 < zx0 - 0.5 or x1 > zx1 + 0.5 or y1 > (4771 if z in ('banquina', 'SB', 'S') else zy1) + 0.5:
            F[9].append('zona %s: %s fuera de %s' % (z, [round(v) for v in (x0, y0, x1, y1)], Z[z]))
    for le, rs in L.carriles.items():
        for r in rs:
            zz = Z.get(le) or (L.reserva[0], L.reserva[2])  # 1.3: el carril en obra, dentro de la reserva
            if r[3] > (L.reserva[3] if le not in Z else 4771) or r[0] < zz[0] - 0.5 or r[2] > zz[1] + 0.5:
                F[9].append('carril %s fuera de su zona' % le)
    for n, p in L.postes.items():
        if p['carril'] in L.carriles and not any(dentro(p['caja'], r) for r in L.carriles[p['carril']]):
            F[9].append('poste %d fuera de su carril' % n)
    if getattr(L, 'portico_fin', 0) > Z['P'][3] + 0.5:
        F[9].append('el pórtico pasa su zona')

    # 10 superposiciones de texto
    rens = [(t['id'], cajas_renglon(r)) for t in L.textos for r in t['renglones'] if r['ancho'] > 0]
    rens.sort(key=lambda a: a[1][1])
    for i in range(len(rens)):
        for j in range(i + 1, len(rens)):
            if rens[j][1][1] > rens[i][1][3]:
                break
            if rens[i][0] != rens[j][0] and cruza(rens[i][1], rens[j][1], 1):
                F[10].append('%s y %s' % (rens[i][0], rens[j][0]))

    # 11 tamaño mínimo
    for t in L.textos:
        for r in t['renglones']:
            for c in r['corridas']:
                if c[3] < d['minimo']:
                    F[11].append('%s a %s px' % (t['id'], c[3]))
                if t['rol'] == 'codigo' and c[1] == 'mono' and c[3] < d['codigo_min']:
                    F[11].append('%s código a %s px' % (t['id'], c[3]))

    # 12 líneas y figuras sobre texto
    for t in L.textos:
        for r in t['renglones']:
            b = cajas_renglon(r)
            for o in L.trazos:
                if o['id'] != t['propio'] and cruza(b, (o['x0'], o['y0'], o['x1'], o['y1']), 1):
                    F[12].append('%s cruza %s' % (t['id'], o['id']))

    # 13 contraste
    peor = 99
    for t in L.textos:
        k = contraste(t['color'], t['fondo'])
        peor = min(peor, k)
        if k < 4.5:
            F[13].append('%s %.2f' % (t['id'], k))
    L.peor_contraste = peor

    # 14 privado
    terminos = [x.strip() for x in (privados or '').split(',') if x.strip()]
    if not terminos:
        F[14].append('lista vacía: no se puede controlar lo privado')
    else:
        piezas = {'svg': svg_texto or lg01e.svg(L), 'definición': json.dumps(d, ensure_ascii=False),
                  'generador': gen_texto or open(os.path.join(AQUI, 'lg01e.py'), encoding='utf-8').read()}
        for nombre, txt in piezas.items():
            low = txt.lower()
            k = sum(1 for x in terminos if x.lower() in low)
            if k:
                F[14].append('%s: %d términos' % (nombre, k))

    # 15 publicable
    def sin_fuentes(x):
        if isinstance(x, dict):
            return {k: sin_fuentes(v) for k, v in x.items() if k != 'fuentes'}
        if isinstance(x, list):
            return [sin_fuentes(v) for v in x]
        return x
    pub = {'definición': json.dumps(sin_fuentes(d), ensure_ascii=False),
           'generador': gen_texto or open(os.path.join(AQUI, 'lg01e.py'), encoding='utf-8').read()}
    for nombre, txt in pub.items():
        for rx, que in ((INTERNO, 'palabra interna'), (RUTAS, 'ruta o máquina')):
            m = rx.search(txt)
            if m:
                F[15].append('%s: %s «%s»' % (nombre, que, m.group(0)))
    if pub['generador'].count('RAIZ = os.path.dirname(AQUI)') != 1:
        F[15].append('el generador no define RAIZ como las láminas vigentes')

    # 16 leyenda
    propias = {'viga', 'fondo'}
    faltan = L.figuras - L.leyenda - propias
    if faltan:
        F[16].append('sin muestra: %s' % sorted(faltan))

    # 17 cuentas, rótulo y marcas
    if (len(casos), len(paneles), 2, len(duenios | ver)) != (13, 4, 2, 9):
        F[17].append('cuentas %s' % [len(casos), len(paneles), len(duenios)])
    rot = texto_dibujado(T['rotulo'])
    if 'versión %s' % d['version'] not in rot or d['fecha'] not in rot or d['id'] not in rot:
        F[17].append('rótulo sin id, versión o fecha')
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', d['fecha']):
        F[17].append('fecha «%s»' % d['fecha'])
    for n in casos:
        dib = ' '.join(texto_dibujado(t) for t in textos_de(n))
        if '4326' in dib and 'ILUSTRATIVO' not in dib:
            F[17].append('«4326» sin «ILUSTRATIVO» en la fila %d' % n)
        if 'CASCADE' in dib and 'convención' not in dib:
            F[17].append('«CASCADE» sin su placa en la fila %d' % n)
    alt = T.get('p10-alt')
    if not alt or any(c[3] < d['minimo'] for r in alt['renglones'] for c in r['corridas']):
        F[17].append('la «Alternativa» falta o va a menos del mínimo')  # 1.1: 64 → mínimo (A17)

    # 18 reserva
    r1 = L.reserva
    if r1[3] - r1[1] < d['reserva']['alto_min']:
        F[18].append('R1 mide %d de alto' % (r1[3] - r1[1]))
    caja_r1 = (r1[0] + 1, r1[1] + 1, r1[2] - 1, r1[3] - 1)
    # 1.3 (H4): en la reserva sólo entra la obra declarada (su panel, su carril y sus cabezas)
    ob = d.get('obra', {})
    obra_ids = ('R1',) + ((('panel%s' % ob['panel']['letra'], 'carril%s' % ob['panel']['letra'],
                            'borde%s' % ob['panel']['letra'], 'fin%s' % ob['panel']['letra'])
                           + tuple('p%02d' % c['n'] for c in ob['casos'])) if ob else ())
    for t in L.textos:
        if not t['id'].startswith(obra_ids) and any(cruza(cajas_renglon(r), caja_r1) for r in t['renglones']):
            F[18].append('texto %s en R1' % t['id'])
    for f in L.formas:
        if f['id'].startswith(obra_ids) or f['rol'] == 'fondo':
            continue
        if f['tipo'] == 'rect' and cruza((f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h']), caja_r1):
            F[18].append('forma %s en R1' % f['id'])

    # 19 literales contra el anexo
    if not anexo or not os.path.exists(anexo):
        no_corrio[19] = 'sin --anexo'
    else:
        # los enlaces que sólo remiten (entre paréntesis) no se dibujan
        A = plano(re.sub(r' \(\[[^\]]+\]\([^)]*\)\)', '', open(anexo, encoding='utf-8').read()))

        def literal(s, donde):
            s = plano(re.sub(r'\s*\((?:ad\.|(?:anexo )?L\d+(?:-L\d+)?)\)\s*$', '', s))
            for trozo in re.split(r'\s*\[…\]\s*', s):
                trozo = trozo.strip(' «».')
                if trozo and trozo not in A and (trozo[:1].lower() + trozo[1:]) not in A:
                    F[19].append('%s: «%s»' % (donde, trozo[:60]))
        cab = d['cabecera']
        for k in ('m1', 'm3'):
            literal(cab[k], k)
        literal(d['tablero']['titulo'], 'tablero')
        literal(d['portico']['viga'], 'viga')
        for k in ('m2', 'm7'):
            literal(d['fichas'][k], k)
        for k, s in enumerate(d['fichas']['mojon']):
            literal(s, 'mojón %d' % k)
        literal(d['leyenda']['m5'], 'm5')
        for tipo, s in d['leyenda']['items']:
            if '(ad.)' in s or s.startswith('ad. ='):
                continue
            literal(s, 'leyenda %s' % tipo)
        for s in d['rotulo'][1:]:
            literal(s, 'rótulo')
        for c in d['casos']:
            for nt in c.get('notas', []):
                if '(ad.)' in nt['t']:
                    continue
                literal(nt['t'], 'nota de la fila %d' % c['n'])

    # 20 anchos
    if lg01e.FUERA:
        F[20].append('sin ancho: %s' % ''.join(sorted(lg01e.FUERA)))
    for t in L.textos:
        if any(r['partido'] for r in t['renglones']):
            F[20].append('%s partido' % t['id'])

    # 21 gris
    P = d['paleta']
    pares = [('panel', 'orla'), ('panel', 'asfalto'), ('orla', 'asfalto'), ('carril', 'corte'), ('codigo', 'corte')]
    L.grises = {k: gris(P[k]) for k in P}
    segundo = {('panel', 'orla'): 'forma (panel / aro)', ('panel', 'asfalto'): 'forma (panel / franja)',
               ('orla', 'asfalto'): 'forma (aro / franja)', ('carril', 'corte'): 'borde de la tarjeta',
               ('codigo', 'corte'): 'borde de la placa y calzada entre ambos'}
    for a, b in pares:
        if abs(gris(P[a]) - gris(P[b])) < 40 and (a, b) not in segundo:
            F[21].append('%s y %s sin segundo canal' % (a, b))
    if not png or not os.path.exists(png):
        no_corrio[21] = 'parte medida: sin --png'
    else:
        try:
            from PIL import Image
            Image.MAX_IMAGE_PIXELS = None
            im = Image.open(png).convert('RGB')
            esc = im.size[0] / float(W)
            muestras = {'panel': (L.paneles['A'][0] + 140 + 700, L.paneles['A'][3] - 12),
                        'corte': (L.postes[8]['caja'][0] + 12, (L.postes[8]['partes']['corte'][1] - 4))}
            L.medidos = {}
            for k, (x, y) in muestras.items():
                px = im.getpixel((int(x * esc), int(y * esc)))
                L.medidos[k] = px
                esp = tuple(int(P[k][i:i + 2], 16) for i in (1, 3, 5))
                if max(abs(px[i] - esp[i]) for i in range(3)) > 8:
                    F[21].append('%s medido %s, esperado %s' % (k, px, esp))
        except ImportError:
            no_corrio[21] = 'parte medida: sin PIL'
    # 22 marcas del tablero (H1, H3)
    pb = d['portico']['blanco']
    for n, ce in L.celdas.items():
        ob = d.get('obra')  # 1.3: el panel en obra cuenta como uno más
        pe = paneles + ([dict(letra=ob['panel']['letra'], filas=[c['n'] for c in ob['casos']])] if ob else [])
        esp = [pn['letra'] for pn in pe if n in pn['filas'] + pn.get('no_puede', [])]
        esp = esp[0] if esp else (pb['t1'] if n in pb['filas'] else 'rayado')
        marca = ce['letra'] if ce.get('remite') else ce.get('marca', ce['letra'])  # 1.4: la remisión la mira el 33
        if marca != esp:
            F[22].append('celda %d: marca «%s», su necesidad «%s»' % (n, ce.get('marca', ce['letra']), esp))
    if not any(f['id'] == 'panelD2-m' for f in L.formas):
        F[22].append('el panel blanco no repite su marca')
    for t in L.textos:
        if 'banquina' in texto_dibujado(t).lower():
            F[22].append('%s dice «banquina»' % t['id'])
    rq = T.get('banquina-rot-t')
    if not rq or texto_dibujado(rq).rsplit(' (', 1)[0] not in [s2.rsplit(' (', 1)[0] for tp, s2 in d['leyenda']['items'] if tp == 'rayado']:
        F[22].append('el marco rayado sin el rótulo de su muestra')
    # 23 nota 2 con su condición (H2)
    for t in L.textos:
        if t['rol'] == 'nota' and re.search(r'nota 2\b', texto_dibujado(t)) and 'ComplexProperty' not in texto_dibujado(t):
            F[23].append('%s: nota 2 sin «ComplexProperty»' % t['id'])
    # 24 código puro (H5)
    for t in L.textos:
        if t['rol'] == 'codigo':
            for r in t['renglones']:
                otros = [c[0] for c in r['corridas'] if c[1] != 'mono' and c[0].strip()]
                if otros:
                    F[24].append('%s lleva «%s»' % (t['id'], ''.join(otros)))
    # 25 muestras distintas (H6)
    firmas = {}
    for f in L.formas:
        m = re.match(r'^m-(.+)-\d+', f['id'])
        if f['rol'] == 'muestra' and m:
            firmas.setdefault(m.group(1), []).append((f['tipo'], f.get('fill'), f.get('stroke') or '',
                                                     f.get('d', '').count('L') + f.get('d', '').count('C')))
    vistos = {}
    for tipo, fs in firmas.items():
        k = tuple(sorted(fs))
        if k in vistos:
            F[25].append('muestras iguales: %s y %s' % (vistos[k], tipo))
        vistos[k] = tipo
    if not any(x[1] == d['paleta']['orla'] for x in firmas.get('mojon', [])):
        F[25].append('el mojón de la leyenda sin su franja')
    # 26 nombres de la especificación (H7)
    for t in L.textos:
        m = re.search(r'\b(R\d|M\d|S-B|C[1-3])\b', texto_dibujado(t))
        if m:
            F[26].append('%s dice «%s»' % (t['id'], m.group(1)))
    # 27 espacio con la prosa (H11)
    for t in L.textos:
        for r in t['renglones']:
            cs = r['corridas']
            for i in range(1, len(cs)):
                if cs[i][1] == 'mono' and cs[i][0].startswith(' ') and cs[i - 1][1] != 'mono':
                    F[27].append('%s: espacio en Mono antes de «%s»' % (t['id'], cs[i][0][1:21]))
    # 28 placa sólo con la configuración (H9)
    for t in L.textos:
        c0 = t.get('caja')
        if c0 and t['rol'] not in ('codigo', 'config_texto') and re.match(r'^p\d\d-', t['id']):
            pl = [f for f in L.formas if f['id'] == t['id'][:3] + '-placa']
            if pl and dentro(cajas_renglon(t['renglones'][0]), (pl[0]['x'], pl[0]['y'], pl[0]['x'] + pl[0]['w'],
                                                                pl[0]['y'] + pl[0]['h'])):
                F[28].append('%s (%s) dentro de la placa' % (t['id'], t['rol']))
    if alt:
        co = [f for f in L.formas if f['id'] == 'p10-corte']
        if not co or alt['y'] < co[0]['y'] + co[0]['h']:
            F[28].append('la «Alternativa» no va bajo el corte')
    # 29 columnas de la leyenda (H10)
    ytit = T['ley-tit']['y']
    for t in L.textos:
        if t['rol'] in ('leyenda', 'm5') and t['y'] < ytit:
            if not any(u['id'].startswith('ley-tit-') and 0 <= t['x'] - u['x'] <= 200 and u['y'] < t['y']
                       for u in L.textos):
                F[29].append('%s empieza sobre el título, sin título propio' % t['id'])
    # 30 un solo título de la leyenda, encima de la leyenda entera
    tit = [t for t in L.textos if t['rol'] == 'leyenda_titulo']
    if len(tit) != 1:
        F[30].append('títulos de la leyenda: %d (se espera 1)' % len(tit))
    if tit:
        if texto_dibujado(tit[0]) != d['leyenda']['titulo']:
            F[30].append('título de la leyenda: «%s»' % texto_dibujado(tit[0]))
        y_pie = tit[0]['y']
        for t in L.textos:
            if t['rol'] in ('leyenda', 'm5') and t['y'] <= y_pie:
                F[30].append('%s empieza a la altura del título o sobre él' % t['id'])
        for f in L.formas:
            if f.get('rol') == 'muestra' and f.get('y', y_pie + 1) <= y_pie:
                F[30].append('%s (muestra) sobre el título' % f['id'])
    # 31 y 32 (1.3, H5): filas del anexo y citas de línea
    if not anexo or not os.path.exists(anexo):
        no_corrio[31] = no_corrio[32] = 'sin --anexo'
    else:
        lineas = open(anexo, encoding='utf-8').read().split('\n')
        filas = {}
        for ln in lineas:
            m = re.match(r'^\| (\d+) \| (.+)$', ln)
            if m:
                filas[int(m.group(1))] = [plano(x) for x in m.group(2).rstrip(' |').split(' | ')]
        ob = d.get('obra', {})
        enobra = {c['n']: c for c in ob.get('casos', [])}
        dib = set(casos) | set(enobra)
        if set(filas) != dib:
            F[31].append('filas del anexo %s; dibujadas %s, en obra %s' % (
                sorted(set(filas) - dib) or sorted(filas), sorted(casos), sorted(enobra)))
        if not any('las %d filas' % len(filas) in m0 for m0 in d['fichas']['mojon']):
            F[31].append('el mojón no cuenta las %d filas del anexo' % len(filas))
        r1 = L.reserva
        for n, c in sorted(enobra.items()):
            fa = filas.get(n)
            if not fa:
                F[31].append('fila %d en obra sin fila en el anexo' % n)
                continue
            for k, i in (('caso', 0), ('vial', 1)):
                if plano(c[k]) != fa[i]:
                    F[31].append('fila %d: %s «%s» ≠ «%s»' % (n, k, c[k], fa[i]))
            if c['duenio'] not in fa[-1]:
                F[31].append('fila %d: dueño %s no está en el anexo' % (n, c['duenio']))
            ce = L.celdas.get(n)
            if not ce or ce.get('letra') != ob['panel']['letra']:
                F[31].append('celda %d sin la letra %s' % (n, ob['panel']['letra']))
            for sub in ('caso', 'vial', 'due-t'):
                t = T.get('p%02d-%s' % (n, sub))
                if not t or not dentro(cajas_renglon(t['renglones'][0]), r1):
                    F[31].append('p%02d-%s no está dibujado en la reserva' % (n, sub))
        if enobra:
            A10 = plano(' '.join(lineas)).lower()
            for k in ('necesidad',):
                if plano(ob['panel'][k]).lower() not in A10:
                    F[31].append('panel %s: «%s» no es literal' % (ob['panel']['letra'], ob['panel'][k]))
            if ob['panel']['letra'] not in L.paneles:
                F[31].append('panel %s sin dibujar' % ob['panel']['letra'])
        citas = [s for _, s in d['leyenda']['items']] + [d['banquina']['rotulo']]
        for s in citas:
            for m in re.finditer(r'([^;()]*?)\s*\((?:anexo )?L(\d+)\)', s):
                txt, n = plano(m.group(1)).strip(' .«»').lower(), int(m.group(2))
                ln = plano(lineas[n - 1]).lower() if 0 < n <= len(lineas) else ''
                if txt not in ln:
                    F[32].append('«%s (L%d)»: la línea %d dice «%s»' % (txt[:40], n, n, ln[:40]))
    # 33 (1.4) las celdas de las filas en obra remiten a la hoja compañera que lleva sus postes completos
    for c in d.get('obra', {}).get('casos', []):
        n = c['n']
        ce = L.celdas.get(n)
        if not ce or ce.get('remite') != REMITE[0]:
            F[33].append('celda %d no remite a %s' % (n, REMITE[0]))
            continue
        ts = [t for t in L.textos if t['id'].startswith('celda%02d' % n) and REMITE[1] in texto_dibujado(t)]
        if not ts or not all(dentro(cajas_renglon(r), ce['caja']) for t in ts for r in t['renglones']):
            F[33].append('celda %d: «%s» no está dibujado dentro de la celda' % (n, REMITE[1]))
    # 34 (1.5) la cabeza de cada fila en obra remite a la hoja, no sólo su celda del tablero
    T2 = {t['id']: t for t in L.textos}
    for c in d.get('obra', {}).get('casos', []):
        n = c['n']
        t, op = T2.get('p%02d-hoja' % n), L.obra_postes.get(n)
        if not t or REMITE[1] not in texto_dibujado(t) or not op:
            F[34].append('cabeza %d sin «%s»' % (n, REMITE[1]))
        elif not all(dentro(cajas_renglon(r), op['caja']) for r in t['renglones']):
            F[34].append('cabeza %d: «%s» fuera de la cabeza' % (n, REMITE[1]))
    # 35 (1.5) la leyenda nombra la hoja compañera y su placa es la L11 publicada (literal, en el 19)
    ley = dict((tipo, s) for tipo, s in d['leyenda']['items'] if tipo != 'texto')
    if not any(REMITE[0] in s for _, s in d['leyenda']['items']):
        F[35].append('la leyenda no nombra %s' % REMITE[0])
    if 'El código completo' not in ley.get('placa', ''):
        F[35].append('la placa no trae la L11 entera: «%s»' % ley.get('placa', '')[:50])
    # 36 (1.5) las citas de línea del anexo en la leyenda dicen que son del anexo
    for _, s in d['leyenda']['items']:
        for m in re.finditer(r'\((L10|L6)\)', s):
            F[36].append('«(%s)» sin atribuir al anexo' % m.group(1))
    return F, no_corrio, L


def main(args):
    def arg(nombre, defecto=None):
        return args[args.index(nombre) + 1] if nombre in args else defecto
    d = lg01e.cargar(arg('--def', lg01e.DEF))
    F, nc, L = verificar(d, contrato=arg('--contrato', os.path.join(RAIZ, '..', 'Contrato.md')),
                         anexo=arg('--anexo'), png=arg('--png'),
                         privados=os.environ.get('LG01E_PRIVADOS', ''))
    rojos = [k for k in F if F[k]]
    for k in sorted(F):
        if F[k]:
            print('ROJO %2d: %s%s' % (k, '; '.join(F[k][:6]), ' (+%d)' % (len(F[k]) - 6) if len(F[k]) > 6 else ''))
    extra = 'Lxxx %s · contraste mínimo %.2f · gris panel/orla/asfalto %d/%d/%d' % (
        getattr(L, 'cuenta_lxxx', '-'), L.peor_contraste, L.grises['panel'], L.grises['orla'], L.grises['asfalto'])
    if getattr(L, 'medidos', None):
        extra += ' · medido %s' % L.medidos
    corrieron = len(F) - len([k for k in nc if 'el resto corrió' not in nc[k] and 'parte medida' not in nc[k]])
    avisos = '; '.join('%d %s: no corrió' % (k, v) for k, v in sorted(nc.items()))
    if rojos:
        print('ROJO: %d controles en rojo (%s) · %s%s' % (len(rojos), ', '.join(map(str, rojos)), extra,
                                                          ' · ' + avisos if avisos else ''))
        return 1
    print('VERDE: %d controles · %s%s' % (corrieron, extra, ' · ' + avisos if avisos else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
