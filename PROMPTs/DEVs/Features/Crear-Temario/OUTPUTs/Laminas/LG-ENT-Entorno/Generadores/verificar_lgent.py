#!/usr/bin/env python3
"""LG-ENT 2.0 · verificador de la pizarra.

Importa lgent.py y usa la misma maquetación que dibuja. Sale con 1 si algo
falla. Controles:
  1. Cobertura: cada id de unidad, de tema y de ficha de hueco de la §2 del
     trazado está en la definición (como id) y en el dibujo (como texto).
  2. Molde: cada paso tiene pregunta, artefacto, temas con su línea, ejemplo
     con marca; está la vuelta «se realimenta» y el rótulo de la carta 018.
  3. Texto dentro de su caja.
  4. Superposiciones: ni cajas hermanas ni renglones se pisan.
  5. Conexiones: cada flecha va de una caja que existe a otra que existe y
     sus extremos las tocan.
  6. Ninguna línea cruza un renglón ni una caja ajena.
  7. Tamaño: ningún texto bajo 22 px (cuerpo mínimo de la carta 018 §1).
  8. Contraste WCAG 2.1 de 4,5:1 o más contra su fondo.
  9. Nada privado: IP, rutas de máquina, URL y los términos de la variable
     LGENT_PRIVADOS (o LC00_PRIVADOS), separados por comas.
 10. Sin el trazado (D34): ni la definición ni el SVG citan el trazado.

Uso:  python3 Generadores/verificar_lgent.py      (desde LG-ENT-Entorno)
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lgent  # noqa: E402

TRAZADO = os.path.normpath(os.path.join(lgent.RAIZ, '..', '..', 'Bitacoras-Redaccion', 'Guias',
                                        'Complemento-Entorno', 'Trazado.md'))
ROTULO = 'LG-ENT 2.0 · pizarra · 2026-12-08'
TOL = 1.0
MIN_PX = 22
_priv = os.environ.get('LGENT_PRIVADOS') or os.environ.get('LC00_PRIVADOS') or ''
PROHIBIDO = [t.strip().lower() for t in _priv.split(',') if t.strip()]
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|mnt|opt|srv)/', r'https?://']


def ids_del_trazado():
    with open(TRAZADO, encoding='utf-8') as f:
        txt = f.read()
    sec = txt.split('\n## 2. ', 1)[1].split('\n## 3. ', 1)[0]
    # sólo las líneas del índice (capítulos y secciones), no la cuenta del final
    lineas = [ln for ln in sec.splitlines() if ln.lstrip().startswith('- ')]
    ids = []
    for ln in lineas:
        m = re.search(r'\b(U-N6\.\d+|T-N6\.\d+\.\d+|H-\d+)\b', ln)
        if m and m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def ids_de_la_definicion(d):
    ids = set()
    for parte in d['partes']:
        for p in parte['pasos']:
            ids.add(p['id'])
            ids.update(t['id'] for t in p['temas'])
            ids.update(n['id'] for n in p['notas'])
    return ids


def lum(h):
    h = h.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def inter(a, b, h=0.0):
    return (a['x0'] + h < b['x1'] and b['x0'] + h < a['x1'] and
            a['y0'] + h < b['y1'] and b['y0'] + h < a['y1'])


def dentro(a, b, tol=TOL):
    return (a['x0'] >= b['x0'] - tol and a['x1'] <= b['x1'] + tol and
            a['y0'] >= b['y0'] - tol and a['y1'] <= b['y1'] + tol)


def seg_rect(p, q, r, h=1.0):
    """¿El segmento eje-alineado p-q cruza el interior del rectángulo r?"""
    x0, x1 = sorted((p[0], q[0]))
    y0, y1 = sorted((p[1], q[1]))
    return (x0 < r['x1'] - h and x1 > r['x0'] + h and y0 < r['y1'] - h and y1 > r['y0'] + h)


def toca(pt, c, tol=3.0):
    x, y = pt
    en_x = c['x0'] - tol <= x <= c['x1'] + tol
    en_y = c['y0'] - tol <= y <= c['y1'] + tol
    borde = (abs(x - c['x0']) <= tol or abs(x - c['x1']) <= tol or
             abs(y - c['y0']) <= tol or abs(y - c['y1']) <= tol)
    return en_x and en_y and borde


def main():
    d = lgent.cargar()
    pz = lgent.maquetar()
    fallas = {}

    def falla(k, msg):
        fallas.setdefault(k, []).append(msg)

    # 1. Cobertura
    esperados = ids_del_trazado()
    en_def = ids_de_la_definicion(d)
    dibujado = ' '.join(t['t'] for t in pz.textos)
    for i in esperados:
        if i not in en_def:
            falla('1 cobertura', '%s no está en la definición' % i)
        if not re.search(re.escape(i) + r'(?![\d.]*\d)', dibujado):
            falla('1 cobertura', '%s no está dibujado' % i)
    if len(esperados) < 27:
        falla('1 cobertura', 'el trazado dio %d ids (se esperaban 6 + 20 + H-2)' % len(esperados))

    # 2. Molde del mapa-simple
    for parte in d['partes']:
        for p in parte['pasos']:
            for campo in ('pregunta', 'artefactos', 'temas', 'ejemplo'):
                if not p.get(campo):
                    falla('2 molde', '%s sin %s' % (p['id'], campo))
            for t in p['temas']:
                if not t.get('es'):
                    falla('2 molde', '%s sin su línea de qué es' % t['id'])
                if bool(t.get('malo')) != bool(t.get('bueno')):
                    falla('2 molde', '%s: malo sin bueno o al revés' % t['id'])
            if not p['ejemplo'].get('marca'):
                falla('2 molde', '%s: el ejemplo no dice si es ILUSTRATIVO o de qué ejemplo sale' % p['id'])
    if not any(t['tipo'] == 'vuelta' for t in pz.trazos):
        falla('2 molde', 'falta la vuelta «se realimenta»')
    if d['meta']['rotulo'] != ROTULO or ROTULO not in dibujado:
        falla('2 molde', 'el rótulo no es el de la carta 018')

    # 3. Texto dentro de su caja
    for t in pz.textos:
        c = pz.ids.get(t['caja'])
        if c is None:
            falla('3 texto en caja', 'renglón sin caja: %r' % t['t'][:40])
        elif not dentro(t, c):
            falla('3 texto en caja', '%s: %r sale (%.0f > %.0f)' % (c['id'], t['t'][:40], t['x1'], c['x1']))

    # 4. Superposiciones
    def ancestros(c):
        out = set()
        while c and c.get('padre'):
            out.add(c['padre'])
            c = pz.ids.get(c['padre'])
        return out
    vis = [c for c in pz.cajas if c['tipo'] != 'zona']
    for i, a in enumerate(vis):
        for b in vis[i + 1:]:
            if not inter(a, b, 0.5):
                continue
            if (a['id'] and a['id'] in ancestros(b)) or (b['id'] and b['id'] in ancestros(a)):
                continue
            falla('4 superposiciones', '%s pisa a %s' % (a['id'] or a['tipo'], b['id'] or b['tipo']))
    for i, a in enumerate(pz.textos):
        for b in pz.textos[i + 1:]:
            if inter(a, b, 0.5):
                falla('4 superposiciones', 'renglones: %r y %r' % (a['t'][:30], b['t'][:30]))

    # 5. Conexiones
    n_con = 0
    for tr in pz.trazos:
        if tr['de'] is None and tr['a'] is None:
            continue
        n_con += 1
        de, a = pz.ids.get(tr['de']), pz.ids.get(tr['a'])
        if de is None or a is None:
            falla('5 conexiones', '%s → %s: no existe' % (tr['de'], tr['a']))
            continue
        if not toca(tr['puntos'][0], de) or not toca(tr['puntos'][-1], a):
            falla('5 conexiones', '%s → %s: los extremos no tocan las cajas' % (tr['de'], tr['a']))

    # 6. Líneas sobre texto o sobre cajas ajenas
    for tr in pz.trazos:
        pts = tr['puntos']
        for p, q in zip(pts, pts[1:]):
            for t in pz.textos:
                if seg_rect(p, q, t):
                    falla('6 líneas', '%s cruza el renglón %r' % (tr['id'] or tr['tipo'], t['t'][:30]))
            for c in vis:
                if c['id'] in (tr['de'], tr['a']) or c['tipo'] in ('mb', 'tema', 'rama', 'simbolo'):
                    continue
                if seg_rect(p, q, c):
                    falla('6 líneas', '%s cruza la caja %s' % (tr['id'] or tr['tipo'], c['id'] or c['tipo']))

    # 7. Tamaño mínimo
    for t in pz.textos:
        if t['px'] < MIN_PX:
            falla('7 tamaño', '%r a %d px' % (t['t'][:30], t['px']))

    # 8. Contraste
    for t in pz.textos:
        c, fondo = pz.ids.get(t['caja']), None
        while c is not None and fondo is None:
            if c['fill'] != 'none':
                fondo = c['fill']
            c = pz.ids.get(c.get('padre'))
        fondo = fondo or d['paleta']['fondo']
        r = contraste(t['color'], fondo)
        if r < 4.5:
            falla('8 contraste', '%r: %.2f:1' % (t['t'][:30], r))

    # 9. Lo privado
    if not PROHIBIDO:  # D16: sin la lista, el control no mira nada
        falla('9 privado', 'SIN LISTA: LGENT_PRIVADOS vacía; sin los términos el control no corrió')
    textos = [t['t'] for t in pz.textos] + [json.dumps(d, ensure_ascii=False)]
    for s in textos:
        for pat in PATRONES:
            if re.search(pat, s):
                falla('9 privado', 'patrón %s en %r' % (pat, s[:50]))
        low = s.lower()
        for w in PROHIBIDO:
            if w in low:
                falla('9 privado', 'término prohibido en %r' % s[:50])

    # 10. Sin el trazado (D34): lo que se publica, la definición y el SVG, cita la guía o
    # el complemento publicado, nunca el trazado, que el lector no tiene. Una ruta a
    # Trazado.md es un metadato de la bitácora, que el armado poda.
    def _citas_del_trazado(texto):
        return re.findall(r'(?i)[^"\n]{0,40}\btrazado\b[^"\n]{0,40}', texto.replace('Trazado.md', ''))
    def _valores(o):
        if isinstance(o, dict):
            return [v for x in o.values() for v in _valores(x)]
        if isinstance(o, list):
            return [v for x in o for v in _valores(x)]
        return [o] if isinstance(o, str) else []
    # los valores, no las claves: la clave «trazado» con su ruta es metadato que el armado poda
    _citas = _citas_del_trazado('\n'.join(_valores(d)))
    _svg = lgent.DEF.replace('.def.json', '.svg')
    if os.path.isfile(_svg):
        _citas += _citas_del_trazado(open(_svg, encoding='utf-8').read())
    for _c in _citas:
        falla('10 sin trazado', 'cita el trazado: «%s»' % _c.strip())

    nombres = ['1 cobertura', '2 molde', '3 texto en caja', '4 superposiciones', '5 conexiones',
               '6 líneas', '7 tamaño', '8 contraste', '9 privado', '10 sin trazado']
    for k in nombres:
        fl = fallas.get(k, [])
        print('%-20s %s' % (k, 'verde' if not fl else 'ROJO (%d)' % len(fl)))
        for m in fl[:12]:
            print('    - ' + m)
    print('Cobertura: %d ids del trazado (§2): %s' % (len(esperados), ', '.join(esperados)))
    print('%d formas, %d renglones, %d trazos, %d conexiones; lista de privados: %d términos'
          % (len(pz.cajas), len(pz.textos), len(pz.trazos), n_con, len(PROHIBIDO)))
    return 1 if fallas else 0


if __name__ == '__main__':
    sys.exit(main())
