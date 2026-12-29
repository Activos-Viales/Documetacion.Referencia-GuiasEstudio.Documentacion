#!/usr/bin/env python3
"""HC-01E 1.0 · verificador de la hoja compañera «Lo que se mapea fuera de las tablas».

Importa el generador (hc01e.py, que importa lg01e.py) y usa la misma maquetación: lo que
se dibuja es lo que se verifica. Toma del verificador de la LG-01E sus funciones de medida
(plano, contraste, cajas). No se publica.

Uso (desde la carpeta HC-01E):
  HC01E_PRIVADOS=<lista separada por comas> python3 Generadores/verificar_hc01e.py \\
      [--inventario ../Inventario-1.2.casos.json] [--anexo anexo.md] [--salida SALIDA.md]
      [--lg ../LG-01E/LG-01E.def.json] [--png HC-01E.png] [--def otra.def.json] [--plantar]

--anexo   el anexo publicado (copia de origin/main); sin él, el 2 y la parte literal del 3 y del 14 no corren.
--salida  la SALIDA.md de EJ-N2.15 (copia de origin/main); sin ella, el 4 y el 20 no corren.
--filas   la carpeta Filas/ de EJ-N2.15 (copia de origin/main); sin ella, el 18 no corre.
--p2      la parte 2 de la guía (copia de origin/main); sin ella, la parte del dueño del 21 no corre.
--plantar planta una falla por control, en una copia en memoria, y muestra que cada uno da rojo.
La lista privada se lee de HC01E_PRIVADOS (o de LG01E_PRIVADOS); vacía, el control 12 da rojo.

Controles (uno por elemento de la hoja):
 1 inventario: filas 14 y 15, caso, ejemplo vial, configuración (piezas con su unión), base y dueño
   iguales al inventario, y dibujados así en su poste
 2 anexo: cada fila literal contra su fila del anexo; la viga y el panel E literales de «Cómo se lee» (L10)
 3 código: cada renglón entero (sin partir), de 60 a 66 px, subcadena de la configuración del anexo; los
   que siguen empiezan con «.»
 4 el SQL que sale con la consulta de cada fila, literal de las líneas de SALIDA.md que cita (la consulta, en el 18)
 5 dueño: «→ T-N2.7.6» dibujado en la caja de dueño de cada poste
 6 la línea que ata la hoja a la LG-01E («Celdas 14 y 15 de la LG-01E»), y las celdas 14 y 15 de la
   LG-01E remiten a esta hoja
 7 posiciones: panel E bajo la viga, cada poste dentro del carril E y bajo su panel, con cabeza, placa,
   calzada, corte y consulta en ese orden
 8 cada texto dentro de su caja y del lienzo (margen 60)
 9 ningún texto se superpone con otro
10 tamaño mínimo (46 px) y código de 60 o más
11 contraste de cada texto contra su fondo, 4,5:1 o más
12 privado: lista de HC01E_PRIVADOS (vacía = rojo), en el SVG, la definición y el generador
13 lo publicable: definición (sin «fuentes») y generador sin palabras de trabajo interno, rutas ni máquinas
14 leyenda: toda figura dibujada con su muestra; lo que no lleva «(ad.)», literal del anexo
15 rótulo: id, versión, fecha, «ILUSTRATIVOS» y la versión de EF Core
16 anchos medidos: ningún carácter fuera de la tabla
17 formato: A3 apaisado, 4961 × 3508; con --png, el PNG de ese tamaño
Sumados en la 1.1 (cada uno visto en rojo contra la definición 1.0):
18 código del ejemplo: cada bloque de código de la tarjeta (la consulta, el método, el registro) es, sin
   espacios, el de las líneas del .cs que cita su etiqueta (la consulta, desde la entidad y sin «;»); con --filas
19 ningún renglón de texto empieza con puntuación («,», «;», «.», «:»)
20 sangría: cada renglón de SQL conserva la sangría relativa que tiene en SALIDA.md
21 dónde seguir: la leyenda nombra el tema dueño con el título literal del índice de la parte 2 (con --p2) y
   trae entera la línea 11 del anexo (con --anexo)
"""
import copy
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import hc01e  # noqa: E402
import lg01e  # noqa: E402  (hc01e ya lo puso en la ruta)
for cand in (os.path.join(hc01e.RAIZ, '..', 'LG-01E', 'Generadores'),):
    sys.path.insert(0, os.path.abspath(cand))
import verificar_lg01e as vl  # noqa: E402
from verificar_lg01e import plano, texto_dibujado, contraste, cajas_renglon, dentro, cruza  # noqa: E402

RAIZ = hc01e.RAIZ
N = 21
DUENIO = '→ T-N2.7.6'
ATA = 'Celdas 14 y 15 de la LG-01E'


def unir_dibujado(cfg):
    """Lo que se dibuja: la puntuación de una unión que sigue a un código no se dibuja (el código es literal)."""
    s = ''
    for k, e in enumerate(cfg):
        u = e['union'] if k else ''
        if k and cfg[k - 1]['modo'] == 'codigo':
            u = re.sub(r'[^\s]', '', u)
        s += u + ('`%s`' % e['t'] if e['modo'] == 'codigo' else e['t'])
    return s


def unir(cfg):
    s = ''
    for k, e in enumerate(cfg):
        s += (e['union'] if k else '') + ('`%s`' % e['t'] if e['modo'] == 'codigo' else e['t'])
    return s


def verificar(d, inventario=None, anexo=None, salida=None, lg=None, png=None, privados=None, mutar=None, filas_cs=None,
              p2=None):
    F = {k: [] for k in range(1, N + 1)}
    nc = {}
    L = hc01e.maquetar(d=d)
    if mutar:
        mutar(L)
    T = {t['id']: t for t in L.textos}
    casos = {c['n']: c for c in d['casos']}
    lineas = open(anexo, encoding='utf-8').read().split('\n') if anexo else None
    filas = {}
    for ln in lineas or []:
        m = re.match(r'^\| (\d+) \| (.+)$', ln)
        if m:
            filas[int(m.group(1))] = [plano(x) for x in m.group(2).rstrip(' |').split(' | ')]
    # 1 inventario
    inv = {c['n']: c for c in json.load(open(inventario, encoding='utf-8'))} if inventario else {}
    if sorted(casos) != [14, 15] or sorted(inv) != [14, 15]:
        F[1].append('filas %s, inventario %s' % (sorted(casos), sorted(inv)))
    for n, c in casos.items():
        i = inv.get(n, {})
        for k in ('caso', 'vial', 'duenio', 'base'):
            if c.get(k) != i.get(k):
                F[1].append('%d %s distinto del inventario' % (n, k))
        if unir(c['config']) != unir(i.get('config', [])):
            F[1].append('%d configuración distinta del inventario' % n)
        for k, sub in (('caso', 'caso'), ('vial', 'vial'), ('base', 'base')):
            t = T.get('p%02d-%s' % (n, sub))
            if not t or plano(texto_dibujado(t)) != plano(c[k]):
                F[1].append('p%02d-%s no dice lo del inventario' % (n, sub))
        cod = ''.join(texto_dibujado(t) for t in L.textos if t['id'].startswith('p%02d-cfg' % n))
        if re.sub(r'\s', '', cod) != re.sub(r'\s', '', plano(unir_dibujado(c['config']))):
            F[1].append('p%02d: configuración dibujada distinta' % n)
    # 2 anexo
    if lineas is None:
        nc[2] = 'sin --anexo'
    else:
        for n, c in casos.items():
            fa = filas.get(n)
            if not fa:
                F[2].append('fila %d no está en el anexo' % n)
                continue
            for k, j in (('caso', 0), ('vial', 1)):
                if plano(c[k]) != fa[j]:
                    F[2].append('%d %s no es literal' % (n, k))
            if plano(unir(c['config'])) != fa[2]:
                F[2].append('%d configuración no es literal' % n)
            if plano(c['base']) != fa[3]:
                F[2].append('%d base no es literal' % n)
            if c['duenio'] not in fa[4]:
                F[2].append('%d dueño no está en su fila' % n)
        pn = d['portico']['panel']
        l10 = plano(lineas[9]).lower()
        if ('%s, %s' % (pn['necesidad'], pn['filas_txt'])).lower() not in l10:
            F[2].append('panel E no es literal de L10')
        if plano(d['portico']['viga']).lower() not in l10:
            F[2].append('la viga no es literal de L10')
    # 3 código
    for t in L.textos:
        if t['rol'] != 'codigo':
            continue
        n = int(t['id'][1:3])
        for r in t['renglones']:
            if r['partido']:
                F[3].append('%s partido' % t['id'])
            if not 60 <= r['px'] <= 66:
                F[3].append('%s a %s px' % (t['id'], r['px']))
        s = texto_dibujado(t)
        if lineas is not None and n in filas and s not in filas[n][2]:
            F[3].append('%s no es subcadena de su celda' % t['id'])
        k = int(t['id'].split('cfg')[1])
        if k and casos[n]['config'][k - 1]['modo'] == 'codigo' and not s.startswith('.'):
            F[3].append('%s sigue a otro código y no empieza con «.»' % t['id'])
    # 4 la consulta y su SQL, contra SALIDA.md
    if not salida:
        nc[4] = nc[20] = 'sin --salida'
    else:
        sl = open(salida, encoding='utf-8').read().split('\n')
        for n, c in casos.items():
            u = c.get('uso')
            if not u:
                F[4].append('%d sin consulta' % n)
                continue
            base = min(len(sl[ln - 1]) - len(sl[ln - 1].lstrip()) for ln in u['sql_lineas'])
            for k, (s, ln) in enumerate(zip(u['sql'], u['sql_lineas'])):
                if texto_dibujado(T['p%02d-uso-s%d' % (n, k)]) != s or s.strip() != sl[ln - 1].strip():
                    F[4].append('%d: SQL «%s» no es L%d' % (n, s.strip()[:20], ln))
                # 20 la sangría relativa de SALIDA.md
                if s.replace('\u00a0', ' ') != sl[ln - 1][base:]:
                    F[20].append('%d: L%d sin su sangría' % (n, ln))
            if '(L%d-L%d)' % (u['sql_lineas'][0], u['sql_lineas'][-1]) not in u['sql_etiqueta']:
                F[4].append('%d: la etiqueta del SQL no cita sus líneas' % n)
    # 18 el código de la tarjeta es el del .cs que corrió
    if not filas_cs:
        nc[18] = 'sin --filas'
    else:
        for n, c in casos.items():
            u = c.get('uso') or {}
            bloques = [('p%02d-uso-p%d' % (n, j), b) for j, b in enumerate(u.get('previos', []))]
            bloques.append(('p%02d-uso' % n, u))
            for pre, b in bloques:
                if not b.get('archivo') or not b.get('lineas'):
                    F[18].append('%s: sin archivo ni líneas del código' % pre)
                    continue
                a, z = b['lineas']
                cs = open(os.path.join(filas_cs, b['archivo']), encoding='utf-8').read().split('\n')[a - 1:z]
                ref = re.sub(r'\s', '', ''.join(cs))
                if pre.endswith('-uso'):  # la consulta: desde la entidad del contexto, sin la asignación ni el «;»
                    ref = ref.split('db.', 1)[-1].rstrip(';')
                dib = re.sub(r'\s', '', ''.join(texto_dibujado(T['%s-c%d' % (pre, k)]) for k in range(len(b['codigo']))
                                                 if '%s-c%d' % (pre, k) in T))
                if dib != ref:
                    F[18].append('%s: el código dibujado no es %s L%d-L%d' % (pre, b['archivo'], a, z))
                cita = '`%s` L%d' % (b['archivo'], a) + ('-L%d' % z if z != a else '')
                if cita not in b['etiqueta']:
                    F[18].append('%s: la etiqueta no cita %s' % (pre, cita))
    # 19 ningún renglón de texto empieza con puntuación
    for t in L.textos:
        if t['rol'] in ('codigo', 'uso_codigo', 'uso_sql'):
            continue
        for r in t['renglones']:
            s = ''.join(cr[0] for cr in r['corridas']).lstrip()
            if s[:1] in (',', ';', '.', ':'):
                F[19].append('%s empieza con «%s»' % (t['id'], s[:1]))
    # 21 dónde seguir: el nombre del tema dueño y la línea 11 entera
    ley = plano(' '.join(texto_dibujado(t) for t in L.textos if t['id'].startswith('ley-')))
    if p2:
        m = re.search(r'\[(T-N2\.7\.6) ([^\]]+)\]', open(p2, encoding='utf-8').read())
        if not m or plano(m.group(2)) not in ley:
            F[21].append('la leyenda no nombra el tema dueño como el índice de la parte 2')
    else:
        nc[21] = 'sin --p2: el nombre del dueño'
    if lineas is not None:
        l11 = plano(lineas[10]).lstrip('- ').strip()
        if l11 not in ley:
            F[21].append('la leyenda no trae entera la línea 11 del anexo')
    # 5 dueño
    for n in casos:
        t, f = T.get('p%02d-due-t' % n), next((f for f in L.formas if f['id'] == 'p%02d-due' % n), None)
        if not t or plano(texto_dibujado(t)) != DUENIO or not f or not dentro(
                cajas_renglon(t['renglones'][0]), (f['x'], f['y'], f['x'] + f['w'], f['y'] + f['h'])):
            F[5].append('poste %d sin «%s» en su caja' % (n, DUENIO))
    # 6 la línea que ata con la LG-01E
    if not T.get('ata') or ATA not in texto_dibujado(T['ata']):
        F[6].append('falta «%s»' % ATA)
    if lg:
        dl = json.load(open(lg, encoding='utf-8'))
        ob = dl.get('obra', {})
        if (ob.get('remite') or {}).get('id') != d['id'] or sorted(c['n'] for c in ob.get('casos', [])) != sorted(casos):
            F[6].append('las celdas 14 y 15 de la LG-01E no remiten a %s' % d['id'])
    else:
        nc[6] = 'sin --lg: la remisión de la LG-01E'
    # 7 posiciones
    pe = L.paneles.get('E')
    viga = next((f for f in L.formas if f['id'] == 'viga'), None)
    if not pe or not viga or abs(pe[1] - (viga['y'] + viga['h'])) > 0.5:
        F[7].append('panel E no está bajo la viga')
    orden = ('cabeza', 'placa', 'calzada', 'corte', 'uso')
    for n, p in L.postes.items():
        if not any(dentro(p['caja'], r) for r in L.carriles.get('E', [])):
            F[7].append('poste %d fuera del carril E' % n)
        if pe and p['caja'][1] < pe[3]:
            F[7].append('poste %d sobre el panel' % n)
        ps = [p['partes'].get(k) for k in orden]
        if None in ps or any(ps[i][1] > ps[i + 1][0] + 0.5 for i in range(len(ps) - 1)) or ps[-1][1] > p['caja'][3]:
            F[7].append('poste %d: partes fuera de orden' % n)
    # 8 texto en su caja y en el lienzo
    W, H, M = d['lienzo']['ancho'], d['lienzo']['alto'], d['lienzo']['margen']
    for t in L.textos:
        for r in t['renglones']:
            c = cajas_renglon(r)
            if not dentro(c, (M, M, W - M, H - M)):
                F[8].append('%s fuera del lienzo' % t['id'])
            if r['ancho'] > t['w'] + 0.5:
                F[8].append('%s más ancho que su bloque' % t['id'])
            if t['caja'] and t['caja'][0] != 'rombo' and None not in t['caja'] and not dentro(c, t['caja'], 1):
                F[8].append('%s sale de su caja' % t['id'])
    # 9 superposición
    rens = [(t['id'], cajas_renglon(r)) for t in L.textos for r in t['renglones']]
    for i in range(len(rens)):
        for j in range(i + 1, len(rens)):
            if cruza(rens[i][1], rens[j][1], -2):
                F[9].append('%s y %s' % (rens[i][0], rens[j][0]))
    # 10 tamaño
    for t in L.textos:
        for r in t['renglones']:
            for c in r['corridas']:
                if c[3] < d['minimo']:
                    F[10].append('%s a %s px' % (t['id'], c[3]))
                if t['rol'] in ('codigo', 'uso_codigo', 'uso_sql') and c[1] == 'mono' and c[3] < d['codigo_min']:
                    F[10].append('%s: código a %s px' % (t['id'], c[3]))
    # 11 contraste
    L.peor_contraste = 99
    for t in L.textos:
        k = contraste(t['color'], t['fondo'])
        L.peor_contraste = min(L.peor_contraste, k)
        if k < 4.5:
            F[11].append('%s %.2f' % (t['id'], k))
    # 12 privado
    gen = open(os.path.join(AQUI, 'hc01e.py'), encoding='utf-8').read()
    todo = (lg01e.svg(L) + json.dumps(d, ensure_ascii=False) + gen).lower()
    terminos = [x.strip().lower() for x in (privados or '').split(',') if x.strip()]
    if not terminos:
        F[12].append('lista privada vacía')
    for x in terminos:
        if x in todo:
            F[12].append('un término de la lista aparece (%d caracteres)' % len(x))

    # 13 lo publicable
    def sin_fuentes(x):
        if isinstance(x, dict):
            return {k: sin_fuentes(v) for k, v in x.items() if k != 'fuentes'}
        if isinstance(x, list):
            return [sin_fuentes(v) for v in x]
        return x
    pub = json.dumps(sin_fuentes(d), ensure_ascii=False) + gen
    for rx in (vl.INTERNO, vl.RUTAS):
        for m in rx.finditer(pub):
            F[13].append('«%s»' % m.group(0))
    # 14 leyenda
    faltan = sorted(L.figuras - L.leyenda - {'poste', 'calzada', 'viga'})  # la viga lleva su rótulo
    if faltan:
        F[14].append('sin muestra: %s' % ', '.join(faltan))
    if lineas is not None:
        A = plano(' '.join(lineas)).lower()
        for tipo, s in d['leyenda']['items']:
            if tipo == 'texto' or '(ad.)' in s:
                continue
            for parte in re.split(r'\s*\(L\d+\)\s*', s):
                if plano(parte).strip(' .;').lower() not in A:
                    F[14].append('leyenda %s: «%s» no es literal' % (tipo, parte[:40]))
    else:
        nc[14] = 'sin --anexo: la parte literal'
    # 15 rótulo
    r0 = d['rotulo'][0]
    if not (r0.startswith(d['id']) and 'versión %s' % d['version'] in r0 and d['fecha'] in r0):
        F[15].append('rótulo sin id, versión o fecha')
    rt = ' '.join(texto_dibujado(T[k]) for k in ('rotulo-0', 'rotulo-1', 'rotulo-2') if k in T)
    if 'ILUSTRATIVOS' not in rt or 'EF Core 10.0.12' not in rt or r0 not in rt:
        F[15].append('rótulo dibujado incompleto')
    # 16 anchos
    if lg01e.FUERA:
        F[16].append('sin ancho: %s' % ''.join(sorted(lg01e.FUERA)))
    # 17 formato
    if (W, H) != (4961, 3508) or d['lienzo']['ppp'] != 300:
        F[17].append('lienzo %d × %d' % (W, H))
    if png:
        try:
            from PIL import Image
            if Image.open(png).size != (W, H):
                F[17].append('PNG %s' % (Image.open(png).size,))
        except ImportError:
            nc[17] = 'parte medida: sin PIL'
    return F, nc, L


def plantas(d, privados):
    """Una falla por control, en una copia: (control, definición, mutación del maquetado, lista privada)."""
    def c(f):
        x = copy.deepcopy(d)
        f(x)
        return x
    p1 = privados.split(',')[0] if privados else 'x'

    def mover(L):
        L.postes[15]['caja'] = (L.postes[15]['caja'][0], 10, L.postes[15]['caja'][2], 200)

    def fuera(L):
        r = next(t for t in L.textos if t['id'] == 'p14-vial')['renglones'][0]
        r['x'] += 5000

    def encima(L):
        T = {t['id']: t for t in L.textos}
        T['p15-caso']['renglones'] = copy.deepcopy(T['p15-vial']['renglones'])
    return [
        (1, c(lambda x: x['casos'][0].update(caso='Entidad sin llave')), None, privados),
        (2, c(lambda x: x['portico']['panel'].update(necesidad='leer lo que la base calcula')), None, privados),
        (3, c(lambda x: x['casos'][0]['config'][1].update(t='ToTable("BacheosDeTramo", t => t')), None, privados),
        (4, c(lambda x: x['casos'][0]['uso']['sql'].__setitem__(4, 'WHERE a."AreaM2" > 2.0')), None, privados),
        (5, c(lambda x: x['casos'][1].update(duenio='T-N2.7.5')), None, privados),
        (6, c(lambda x: x['cabecera'].update(ata='Hoja compañera del póster')), None, privados),
        (7, d, mover, privados),
        (8, d, fuera, privados),
        (9, d, encima, privados),
        (10, c(lambda x: x['niveles'].update(T5=[40, 'cond', False])), None, privados),
        (11, c(lambda x: x['paleta'].update(panel='#7FBF9F')), None, privados),
        (12, c(lambda x: x.update(titulo=x['titulo'] + ' ' + p1)), None, privados),
        (13, c(lambda x: x['cabecera'].update(supra=x['cabecera']['supra'] + ' · sesión')), None, privados),
        (14, c(lambda x: x['leyenda'].update(items=[i for i in x['leyenda']['items'] if i[0] != 'placa'])), None,
         privados),
        (15, c(lambda x: x['rotulo'].__setitem__(0, x['rotulo'][0].replace('versión', 'v.'))), None, privados),
        (16, c(lambda x: x['casos'][0].update(vial=x['casos'][0]['vial'] + ' ✪')), None, privados),
        (17, c(lambda x: x['lienzo'].update(alto=3400)), None, privados),
        (18, c(lambda x: x['casos'][1]['uso']['codigo'].pop(1)), None, privados),
        (19, c(lambda x: x['casos'][0]['config'][3].update(t=', y la lectura con', union='')), None, privados),
        (20, c(lambda x: x['casos'][0]['uso']['sql'].__setitem__(2, 'SELECT * FROM bacheos_de_tramo(@p0)')), None,
         privados),
        (21, c(lambda x: x['leyenda'].update(items=[i for i in x['leyenda']['items'] if 'SQL propio' not in i[1]])), None,
         privados),
    ]


def main(args):
    def arg(nombre, defecto=None):
        return args[args.index(nombre) + 1] if nombre in args else defecto
    d = hc01e.cargar(arg('--def', hc01e.DEF))
    priv = os.environ.get('HC01E_PRIVADOS', os.environ.get('LG01E_PRIVADOS', ''))
    kw = dict(inventario=arg('--inventario', os.path.join(RAIZ, '..', 'Inventario-1.2.casos.json')),
              anexo=arg('--anexo'), salida=arg('--salida'),
              lg=arg('--lg', os.path.join(RAIZ, '..', 'LG-01E', 'LG-01E.def.json')), filas_cs=arg('--filas'),
              p2=arg('--p2'))
    if '--plantar' in args:
        malos = []
        for k, dd, mut, pv in plantas(d, priv):
            F, _, _ = verificar(dd, privados=pv, mutar=mut, **kw)
            print('planta %2d: %s' % (k, 'ROJO' if F[k] else 'no se vio'))
            if not F[k]:
                malos.append(k)
        print('plantadas: %d de %d en rojo' % (N - len(malos), N))
        return 1 if malos else 0
    F, nc, L = verificar(d, png=arg('--png'), privados=priv, **kw)
    rojos = [k for k in F if F[k]]
    for k in rojos:
        print('ROJO %2d: %s%s' % (k, '; '.join(F[k][:6]), ' (+%d)' % (len(F[k]) - 6) if len(F[k]) > 6 else ''))
    avisos = '; '.join('%d %s: no corrió' % (k, v) for k, v in sorted(nc.items()))
    extra = 'contraste mínimo %.2f%s' % (L.peor_contraste, ' · ' + avisos if avisos else '')
    if rojos:
        print('ROJO: %d controles en rojo (%s) · %s' % (len(rojos), ', '.join(map(str, rojos)), extra))
        return 1
    print('VERDE: %d controles · %s' % (N, extra))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
