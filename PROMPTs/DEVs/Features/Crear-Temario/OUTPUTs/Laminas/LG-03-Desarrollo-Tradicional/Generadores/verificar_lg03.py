#!/usr/bin/env python3
"""LG-03 2.1 · verificador de la pizarra. Sale con 1 si algún control da rojo.

Importa lg03.py y usa la misma maquetación: lo que se dibuja es lo que se verifica.

Controles:
  1. cobertura   cada id de unidad y de tema de la §2 del trazado está en la
                 definición y se dibuja (carta 018 §3)
  2. fidelidad   título y línea «qué es · qué no es» de cada tema = la fila de
                 ART §5.3.1 (salvo «adaptado», con motivo)
  3. pastillas   las 15 pastillas del concepto (trazado §6) están en el eje,
                 con su texto exacto y en orden (P5)
  4. molde       cada paso tiene «Paso n:», pregunta, artefacto y ejemplo; el
                 lazo «se realimenta» existe; el rótulo es el de la carta
  5. caja        ningún texto se sale de su caja; las cajas no se pisan
  6. texto       ningún texto pisa otro texto ni una caja ajena
  7. líneas      ninguna línea cruza un texto
  8. conexiones  cada conexión va a un artefacto que existe
  9. tamaño      ningún texto bajo el mínimo (22 px en pantalla)
 10. contraste   WCAG 4,5:1 o más contra su fondo
 11. privado     sin IP, rutas de máquina ni URL; sin los términos de
                 LG03_PRIVADOS (sin la variable: rojo, «SIN LISTA»)
 12. lienzo      todo dentro del ancho de 2400 px
 13. preguntas   cada pastilla lleva la pregunta del trazado §6, exacta, y
                 se dibuja entera dentro de su caja (aplicación 2.0, H1)
 14. sin puente  (2.1, fase 1325) la guía 3 no promete nada a la guía 5: no
                 hay bajada desde una pastilla a la caja de C, ni un texto que
                 diga que la historia «baja a una spec» (despacho de la 1151,
                 decisión 5)
 15. sin trazado Sin el trazado (D34): ni la definición ni el SVG citan el trazado; citan la
                 guía o el complemento publicado.
 16. temario    (2.3) cada unidad y cada tema de la §5.3.1 del temario (2.5: U-N7.8
                 y sus tres temas) está en la definición y se dibuja; --temario
                 cambia la ruta del temario (por defecto, fuentes.art).

Uso:  LG03_PRIVADOS=a,b,c python3 Generadores/verificar_lg03.py --trazado <Trazado.md> [--temario <ART>] [definición]

La ruta del trazado no está en la definición, que se publica (D14): se pasa
por argumento. Sin --trazado, el control 1 da rojo.
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg03  # noqa: E402

TOL = 0.5
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|vm_ext|mnt|opt|srv)/', r'https?://']


def norm(s):
    s = unicodedata.normalize('NFC', s).replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip().rstrip('.').lower()


def inter(a, b, h=0.0):
    return a[0] < b[2] - h and b[0] < a[2] - h and a[1] < b[3] - h and b[1] < a[3] - h


def dentro(a, b, tol=TOL):
    return a[0] >= b[0] - tol and a[1] >= b[1] - tol and a[2] <= b[2] + tol and a[3] <= b[3] + tol


def lum(h):
    h = h.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def seg_rect(p, q, r, h=1.0):
    """Segmento horizontal o vertical contra rectángulo (con holgura h)."""
    x0, y0, x1, y1 = r[0] - h, r[1] - h, r[2] + h, r[3] + h
    if abs(p[1] - q[1]) < 1e-6:
        y = p[1]
        a, b = sorted((p[0], q[0]))
        return y0 < y < y1 and a < x1 and b > x0
    if abs(p[0] - q[0]) < 1e-6:
        x = p[0]
        a, b = sorted((p[1], q[1]))
        return x0 < x < x1 and a < y1 and b > y0
    return True   # oblicuo: no se usa; si aparece, se marca


def main():
    args = sys.argv[1:]
    ruta_trazado = None
    if '--trazado' in args:
        i = args.index('--trazado')
        ruta_trazado = args[i + 1] if i + 1 < len(args) else None
        del args[i:i + 2]
    ruta_temario = None
    if '--temario' in args:
        i = args.index('--temario')
        ruta_temario = args[i + 1] if i + 1 < len(args) else None
        del args[i:i + 2]
    ruta = args[0] if args else lg03.DEF
    pz = lg03.maquetar(ruta)
    d = pz.d
    base = os.path.dirname(os.path.abspath(ruta))
    rojo = []

    def falla(control, msg):
        rojo.append('%s: %s' % (control, msg))

    dibujado = '\n'.join(t['t'] for t in pz.textos)
    temas = {t['id']: t for p in d['pasos'] for t in p['temas']}
    unidades = {p['unidad'] for p in d['pasos'] if p['unidad']}

    # 1. cobertura
    if 'trazado' in d.get('fuentes', {}):
        falla('cobertura', 'la definición lleva la ruta del trazado; va por argumento (D14)')
    if not ruta_trazado or not os.path.isfile(ruta_trazado):
        falla('cobertura', 'falta el trazado: --trazado <ruta> (%s)' % ruta_trazado)
        trazado = ''
    else:
        trazado = open(ruta_trazado, encoding='utf-8').read()
    m = re.search(r'^## 2\..*?(?=^## 3\.)', trazado, re.S | re.M)
    seccion = m.group(0) if m else ''
    ids = sorted(set(re.findall(r'\b(U-N7\.\d+|T-N7\.\d+\.\d+)\b', seccion)))
    if len(ids) < 33:
        falla('cobertura', 'la §2 del trazado dio %d ids (se esperan 7 U y 26 T)' % len(ids))
    for i in ids:
        if i not in temas and i not in unidades:
            falla('cobertura', '%s no está en la definición' % i)
        elif not re.search(r'(?<![\w.])' + re.escape(i) + r'(?![\w.])', dibujado):
            falla('cobertura', '%s está en la definición pero no se dibuja' % i)
    # 2. fidelidad contra ART §5.3.1
    art = open(ruta_temario or os.path.join(base, d['fuentes']['art']), encoding='utf-8').read()
    # 16. temario 2.5 (2.3): cada unidad y cada tema de la guía 3 que el temario define
    #     (sus filas «| U-N7.n …» y «| T-N7.n.m …» de §5.3.1) está en la definición y se
    #     dibuja; desde la 2.5 suma U-N7.8 y sus tres temas, que la §2 del trazado no trae
    m531 = re.search(r'^#### 5\.3\.1 .*?(?=^#### )', art, re.S | re.M)
    ids_t = sorted(set(re.findall(r'^\| (U-N7\.\d+|T-N7\.\d+\.\d+) ', m531.group(0) if m531 else '', re.M)))
    if len(ids_t) < 37:
        falla('temario', 'la §5.3.1 del temario dio %d ids (se esperan 8 U y 29 T, temario 2.5)' % len(ids_t))
    for i in ids_t:
        if i not in temas and i not in unidades:
            falla('temario', '%s no está en la definición' % i)
        elif not re.search(r'(?<![\w.])' + re.escape(i) + r'(?![\w.])', dibujado):
            falla('temario', '%s está en la definición pero no se dibuja' % i)
    filas = {}
    for ln in art.split('\n'):
        mm = re.match(r'^\| (T-N7\.\d+\.\d+) (.+?) \| (.+?) \| (.+?) \|$', ln)
        if mm:
            filas[mm.group(1)] = (mm.group(2), mm.group(3))
    for tid, t in temas.items():
        if not tid.startswith('T-'):
            if not t.get('fuente'):
                falla('fidelidad', '%s sin id y sin fuente declarada' % tid)
            continue
        if tid not in filas:
            falla('fidelidad', '%s no está en ART §5.3.1' % tid)
            continue
        titulo, linea = filas[tid]
        if norm(t['titulo']) != norm(titulo):
            falla('fidelidad', '%s: título «%s» ≠ ART «%s»' % (tid, t['titulo'], titulo))
        if norm(t['linea']) != norm(linea) and not t.get('adaptado'):
            falla('fidelidad', '%s: línea distinta de ART sin «adaptado»' % tid)
    # 3. pastillas (trazado §6)
    m6 = re.search(r'^## 6\..*?(?=^## 7\.)', trazado, re.S | re.M)
    tabla = re.findall(r'^\| (\d+) \| (.+?) \| (.+?) \|$', m6.group(0) if m6 else '', re.M)
    concepto = {int(n): a.strip() for n, _, a in tabla}
    if len(concepto) != 15:
        falla('pastillas', 'la tabla del trazado §6 dio %d filas' % len(concepto))
    eje = [a for p in d['pasos'] for a in p['centro'] if 'pastilla' in a]
    vistos = [a['pastilla'] for a in eje]
    if vistos != sorted(vistos) or sorted(vistos) != list(range(1, 16)):
        falla('pastillas', 'orden o juego de pastillas: %s' % vistos)
    for a in eje:
        if a['texto'] != concepto.get(a['pastilla']):
            falla('pastillas', '%d: «%s» ≠ concepto «%s»' % (a['pastilla'], a['texto'], concepto.get(a['pastilla'])))
    ys = [pz.nodos[a['id']][1] for a in eje]
    if ys != sorted(ys):
        falla('pastillas', 'las pastillas no bajan en orden')
    # 13. preguntas (aplicación 2.0, H1): cada pastilla lleva la pregunta del
    #     trazado §6, exacta, y se dibuja dentro de su caja
    pregunta6 = {int(n): q.strip() for n, q, _ in tabla}
    for a in eje:
        q = a.get('pregunta', '')
        if q != pregunta6.get(a['pastilla']):
            falla('preguntas', '%d: «%s» ≠ trazado «%s»' % (a['pastilla'], q, pregunta6.get(a['pastilla'])))
            continue
        dib = ' '.join(t['t'] for t in pz.textos if t['cont'] == a['id'] and t['rol'] == 'pregunta-pastilla')
        if norm(dib) != norm(q):
            falla('preguntas', '%d: la pregunta no se dibuja entera en su caja' % a['pastilla'])
    # 4. molde
    for p in d['pasos']:
        if not any(t['t'].startswith('Paso %d:' % p['capitulo']) for t in pz.textos if t['rol'] == 'paso'):
            falla('molde', '%s sin «Paso n:»' % p['id'])
        if not p.get('pregunta', '').startswith('¿'):
            falla('molde', '%s sin pregunta identificadora' % p['id'])
        if not p['centro']:
            falla('molde', '%s sin artefacto' % p['id'])
        if not any(b['tipo'] == 'ejemplo' for b in p['derecha']):
            falla('molde', '%s sin ejemplo' % p['id'])
        for b in p['derecha']:
            txt = b.get('texto', '') + b.get('malo', '') + b.get('bueno', '')
            if b['tipo'] in ('ejemplo', 'malo_bueno') and '«' not in txt:
                falla('molde', '%s: ejemplo sin comillas' % b['id'])
    if not any(l['id'] == 'LAZO' for l in pz.lineas) or not any(t['rol'] == 'rotulo-lazo' and 'se realimenta' in t['t'] for t in pz.textos):
        falla('molde', 'falta el lazo «se realimenta»')
    if d['rotulo'] != 'LG-03 2.3 · pizarra · 2026-12-21':
        falla('molde', 'rótulo distinto del de la carta')
    # 5. caja y 6. texto
    cajas = {c['id']: c for c in pz.cajas}
    for t in pz.textos:
        if t['cont']:
            c = cajas.get(t['cont'])
            if c is None:
                falla('caja', 'texto «%s» con contenedor inexistente %s' % (t['t'][:30], t['cont']))
            elif not dentro(t['rect'], c['rect']):
                falla('caja', '«%s» se sale de %s' % (t['t'][:40], t['cont']))
        for c in pz.cajas:
            if c['id'] != t['cont'] and inter(t['rect'], c['rect']):
                # vale si el texto está en una caja hija de c
                hijo = cajas.get(t['cont'])
                if not (hijo and hijo.get('padre') == c['id']):
                    falla('texto', '«%s» pisa la caja %s' % (t['t'][:40], c['id']))
    for i, c in enumerate(pz.cajas):
        for c2 in pz.cajas[i + 1:]:
            if inter(c['rect'], c2['rect']) and c.get('padre') != c2['id'] and c2.get('padre') != c['id']:
                falla('caja', 'las cajas %s y %s se pisan' % (c['id'], c2['id']))
    ts = sorted(pz.textos, key=lambda t: t['rect'][1])
    for i, a in enumerate(ts):
        for b in ts[i + 1:]:
            if b['rect'][1] >= a['rect'][3]:
                break
            if inter(a['rect'], b['rect'], 0.3):
                falla('texto', '«%s» pisa «%s»' % (a['t'][:30], b['t'][:30]))
    # 7. líneas sobre texto
    for ln in pz.lineas:
        for p, q in zip(ln['pts'], ln['pts'][1:]):
            for t in pz.textos:
                if seg_rect(p, q, t['rect']):
                    falla('líneas', '%s cruza «%s»' % (ln['id'], t['t'][:30]))
    # 8. conexiones
    for ln in pz.lineas:
        for extremo in (ln['de'], ln['a']):
            if extremo is not None and extremo not in pz.nodos:
                falla('conexiones', '%s va a %s, que no existe' % (ln['id'], extremo))
    conexiones = [l for l in pz.lineas if l['de']]
    # 9. tamaño
    minimo = d['tipos']['minimo']
    for t in pz.textos:
        if t['px'] < minimo:
            falla('tamaño', '«%s» a %s px' % (t['t'][:30], t['px']))
    # 10. contraste
    for t in pz.textos:
        r = contraste(t['color'], t['fondo'])
        if r < 4.5:
            falla('contraste', '«%s» %.2f:1' % (t['t'][:30], r))
    # 11. privado
    lista = [x.strip().lower() for x in os.environ.get('LG03_PRIVADOS', '').split(',') if x.strip()]
    if not lista:
        falla('privado', 'SIN LISTA: falta LG03_PRIVADOS')
    for t in pz.textos:
        for pat in PATRONES:
            if re.search(pat, t['t']):
                falla('privado', '«%s» coincide con %s' % (t['t'][:40], pat))
        for x in lista:
            if x in t['t'].lower():
                falla('privado', '«%s» contiene un término privado' % t['t'][:40])
    # 14. sin puente a la guía 5
    # 2.2 (fase 1163, nota 4 de la 1325): la nota de C dice qué es C
    if not any(re.search(r'\bC es ', t['t']) for t in pz.textos):
        falla('sin puente', 'la nota de C no dice qué es C («C es …»)')
    if any(l['id'] == 'BAJA-SDD' for l in pz.lineas):
        falla('sin puente', 'hay una bajada de una pastilla a la guía 5')
    for t in pz.textos:
        if re.search(r'baja(n)? a una spec|historia elegida baja', t['t']):
            falla('sin puente', '«%s» promete el puente a la guía 5' % t['t'][:50])
    # 12. lienzo
    W = d['lienzo']['ancho']
    for t in pz.textos:
        if t['rect'][0] < 0 or t['rect'][2] > W:
            falla('lienzo', '«%s» fuera del ancho' % t['t'][:30])

    # 15. Sin el trazado (D34): lo que se publica, la definición y el SVG, cita la guía o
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
    _svg = ruta.replace('.def.json', '.svg')
    if os.path.isfile(_svg):
        _citas += _citas_del_trazado(open(_svg, encoding='utf-8').read())
    for _c in _citas:
        falla('sin trazado', 'cita el trazado: «%s»' % _c.strip())

    print('LG-03 2.3 · %d ids de la §2 del trazado · %d temas · %d pastillas · %d textos · %d cajas · %d líneas (%d conexiones)' % (
        len(ids), len(temas), len(eje), len(pz.textos), len(pz.cajas), len(pz.lineas), len(conexiones)))
    if rojo:
        print('ROJO (%d):' % len(rojo))
        for r in rojo:
            print('  ' + r)
        sys.exit(1)
    print('VERDE: los 16 controles')


if __name__ == '__main__':
    main()
