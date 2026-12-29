#!/usr/bin/env python3
"""LG-05 2.0 · verificador de la pizarra.

Importa lg05.py y usa la misma maquetación: lo que se dibuja es lo que se
verifica. Sale con 1 si algún control da rojo.

Uso:  python3 Generadores/verificar_lg05.py     (desde LG-05-Desarrollo-Con-SDD)

Controles (carta 014 §3.1 y carta 018 §1 y §3):
 1. Cobertura de su propio alcance (D15): el título dice «Variante: SDD
    continuo», y cada id de unidad y de tema de la §2 del trazado, salvo los
    «Nuevos» de la §3 (los que suma TR5 2.2, que cubre la LG-05E), está en la
    definición, como paso o como tema, y cada tema cae dentro de su unidad.
 2. Molde del mapa-simple: frase de arco; por paso, pregunta, artefacto en el
    centro y ejemplo a la derecha; ramas, notas, malo frente a bueno, lista
    dentro de un artefacto, vuelta «se realimenta» y remisiones.
 3. Texto dentro de su caja o de su columna, y dentro del lienzo.
 4. Superposiciones: ningún bloque pisa a otro y ningún renglón pisa a otro.
 5. Conexiones: cada flecha une ids que existen y sus extremos tocan las cajas.
 6. Contraste WCAG >= 4,5:1 de cada renglón contra su fondo.
 7. Ningún texto bajo 22 px (carta 018 §1: cuerpo de 22 px como mínimo).
 8. Ninguna línea cruza un renglón.
 9. Lo ILUSTRATIVO: todo ejemplo sin fuente lleva la marca.
10. Lo privado: IP, rutas de máquina y URL siempre; además, los términos de la
    variable LG05_PRIVADOS, separados por comas (la lista no se escribe acá;
    sin la variable, rojo «SIN LISTA», D16).
11. El rótulo dice lo que pide la carta 018 §3.
12. Sin el trazado (D34): ni la definición ni el SVG citan el trazado; citan la
    guía o el complemento publicado.
13. Lo que se pide antes (D37): cada remisión «Antes:» de un paso nombra sólo
    unidades de la columna «Prerreq.» de su fila del temario (00-Temario/README.md),
    y cada «Recomendadas, no requisito:», sólo las que la fila pone en ese rótulo.
    Al revés también (D39): cada unidad de otra guía que la fila pide como
    prerrequisito directo aparece en el «Antes:» del paso. No cuentan las de la
    propia guía 5 (U-N8.*), que la lámina recorre en orden, ni las que la fila nombra
    como «su prerrequisito» de otra (U-N11.1 en U-N8.0): las pide la unidad de la
    otra guía, no este paso.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg05  # noqa: E402

TRAZADO = os.path.normpath(os.path.join(lg05.RAIZ, '..', '..', 'Bitacoras-Redaccion', 'Guias',
                                        '05-Desarrollo-Con-SDD', 'Trazado.md'))
TEMARIO = os.path.normpath(os.path.join(lg05.RAIZ, *(['..'] * 8), 'Documetacion.Referencia-GuiasEstudio',
                                        '00-Temario', 'README.md'))
ROTULO = 'LG-05 2.2 · pizarra · 2026-12-20'
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG05_PRIVADOS', '').split(',') if t.strip()]
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|\s)/(?:home|vm|mnt|opt|srv)/', r'https?://']
TOL = 1.0
CUERPO_MIN = 22


def lum(hexa):
    h = hexa.lstrip('#')
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    # WCAG 2.1, definición de luminancia relativa (umbral 0.04045)
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def inter(a, b, h=0.0):
    return a[0] < b[2] - h and b[0] < a[2] - h and a[1] < b[3] - h and b[1] < a[3] - h


def seg_cruza(p, q, caja):
    """Un segmento horizontal o vertical, ¿entra en la caja?"""
    x0, y0, x1, y1 = caja
    if abs(p[1] - q[1]) < 0.01:      # horizontal
        y = p[1]
        a, b = sorted((p[0], q[0]))
        return y0 < y < y1 and a < x1 and b > x0
    if abs(p[0] - q[0]) < 0.01:      # vertical
        x = p[0]
        a, b = sorted((p[1], q[1]))
        return x0 < x < x1 and a < y1 and b > y0
    return False


def ids_de(texto):
    """Los ids de unidad de un texto, con los rangos abiertos: «U-N7.3 a U-N7.5», «U-N1.4–U-N1.6»."""
    ids = set()
    for m in re.finditer(r'U-N(\d+)\.(\d+)(?:\s*(?:a|–)\s*U-N\1\.(\d+))?', texto):
        for k in range(int(m.group(2)), int(m.group(3) or m.group(2)) + 1):
            ids.add('U-N%s.%d' % (m.group(1), k))
    return ids


def prerrequisitos(unidad):
    """De la fila de la unidad en el temario, columna «Prerreq.»: (requeridas, recomendadas).
    Las frases que niegan («Sin U-N7.3: …», «La guía 3 deja de ser…») no piden nada."""
    with open(TEMARIO, encoding='utf-8') as fh:
        for linea in fh:
            if linea.startswith('| [%s](' % unidad):
                col = linea.split('|')[4]
                req, _, rec = col.partition('Recomendadas, no requisito:')
                req = ' '.join(f for f in re.split(r'\.\s+', req) if not f.strip().startswith(('Sin ', 'La guía')))
                return ids_de(req), ids_de(rec)
    return None


def de_otra(unidad):
    """Las unidades que la fila nombra como «su prerrequisito» de otra unidad
    («U-N11.2 y U-N11.3 (guía 4), con su prerrequisito U-N11.1»): no las pide el paso."""
    with open(TEMARIO, encoding='utf-8') as fh:
        for linea in fh:
            if linea.startswith('| [%s](' % unidad):
                col = linea.split('|')[4]
                ids = set()
                for m in re.finditer(r'\bsus? prerrequisitos?\s+([^;]*?)(?:;|\.\s|\.?\s*$)', col):
                    ids |= ids_de(m.group(1))
                return ids
    return set()


def ids_del_trazado():
    with open(TRAZADO, encoding='utf-8') as fh:
        t = fh.read()
    ini = t.index('\n## 2.')
    fin = t.index('\n## 3.', ini)
    sec = t[ini:fin]
    unidades = list(dict.fromkeys(re.findall(r'\bU-N8\.\d+\b', sec)))
    temas = list(dict.fromkeys(re.findall(r'\bT-N8\.\d+\.\d+\b', sec)))
    # D15 y D113: la LG-05 es la variante «SDD ágil»; los temas que suma TR5 2.2
    # («Nuevos», en la §3) son de la LG-05E y quedan fuera de su alcance.
    s3 = t[fin:t.index('\n## 4.', fin)]
    m = re.search(r'\*\*Nuevos:\*\*([^\n]*)', s3)
    nuevos = re.findall(r'\bT-N8\.\d+\.\d+\b', m.group(1)) if m else None
    return unidades, temas, nuevos


def main():
    p = lg05.maquetar()
    d = p.d
    rojo = []

    def falla(control, msg):
        rojo.append('%s: %s' % (control, msg))

    # 1. Cobertura ---------------------------------------------------------
    unidades, temas, nuevos = ids_del_trazado()
    if nuevos is None:
        falla('1 cobertura', 'no se leyó la fila «Nuevos» de la §3 del trazado (alcance de la variante)')
        nuevos = []
    temas = [t for t in temas if t not in nuevos]
    if not any('Variante: SDD ágil' in t['texto'] for t in p.textos):
        falla('1 cobertura', 'la lámina no dice su alcance: «Variante: SDD ágil»')
    en_def = {}
    for paso in d['pasos']:
        for f in paso['filas']:
            for col in ('izq', 'cen', 'der'):
                for it in f.get(col, []):
                    if it['t'] in ('paso', 'tema'):
                        en_def.setdefault(it['id'], []).append(paso['id'])
    for u in unidades:
        if u not in en_def:
            falla('1 cobertura', 'falta la unidad %s' % u)
    for t in temas:
        if t not in en_def:
            falla('1 cobertura', 'falta el tema %s' % t)
        else:
            unidad = 'U-N8.%s' % t.split('.')[1]
            if en_def[t] != [unidad]:
                falla('1 cobertura', '%s está en %s y no en %s' % (t, en_def[t], unidad))
    orden = [paso['id'] for paso in d['pasos']]
    if orden != unidades:
        falla('1 cobertura', 'orden de los pasos %s, trazado %s' % (orden, unidades))
    sobrantes = [k for k in en_def if k not in unidades and k not in temas]
    if sobrantes:
        falla('1 cobertura', 'ids que no están en la §2 del trazado: %s' % sobrantes)

    # 2. Molde -------------------------------------------------------------
    tipos = [e['t'] for e in p.elementos]
    if not any(e['id'] == 'ARCO' for e in p.elementos):
        falla('2 molde', 'falta la frase del arco')
    for paso in d['pasos']:
        its = {c: [it for f in paso['filas'] for it in f.get(c, [])] for c in ('izq', 'cen', 'der')}
        if not any(it['t'] == 'paso' and it.get('pregunta') for it in its['izq']):
            falla('2 molde', '%s sin «Paso n» y su pregunta' % paso['id'])
        if not any(it['t'] == 'artefacto' for it in its['cen']):
            falla('2 molde', '%s sin artefacto en el centro' % paso['id'])
        if not any(it['t'] in ('ejemplo', 'tabla', 'malobueno') for it in its['der']):
            falla('2 molde', '%s sin ejemplo a la derecha' % paso['id'])
    for t, nombre in (('rama', 'ramas'), ('nota', 'notas'), ('malobueno', 'malo frente a bueno'),
                      ('remisiones', 'remisiones')):
        if t not in tipos:
            falla('2 molde', 'faltan %s' % nombre)
    if not any(e['t'] == 'artefacto' and len(e['item'].get('lineas', [])) >= 3 for e in p.elementos):
        falla('2 molde', 'ningún artefacto lleva su lista')
    if not d['vueltas'] or not any('se realimenta' in t['texto'] for t in p.textos):
        falla('2 molde', 'falta la vuelta «se realimenta»')

    # 3. Texto dentro ------------------------------------------------------
    for t in p.textos:
        a, b = t['limite']
        x0, y0, x1, y1 = t['caja']
        if x0 < a - TOL or x1 > b + TOL:
            falla('3 texto', '«%s» se sale %.0f px' % (t['texto'], max(a - x0, x1 - b)))
        if x0 < 0 or x1 > p.W or y1 > p.H:
            falla('3 texto', '«%s» fuera del lienzo' % t['texto'])
    for f in p.formas:
        fx0, fy0, fx1, fy1 = f['caja']
        if f['clase'] in ('artefacto', 'nota', 'banda-caja', 'rama-caja', 'remision', 'rotulo'):
            for t in p.textos:
                x0, y0, x1, y1 = t['caja']
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                if fx0 < cx < fx1 and fy0 < cy < fy1:
                    if x0 < fx0 - TOL or x1 > fx1 + TOL or y0 < fy0 - TOL or y1 > fy1 + TOL:
                        falla('3 texto', '«%s» se sale de su caja %s' % (t['texto'], f['id'] or f['clase']))

    # 4. Superposiciones ---------------------------------------------------
    el = p.elementos
    for i in range(len(el)):
        for j in range(i + 1, len(el)):
            if inter(el[i]['caja'], el[j]['caja'], 0.5):
                falla('4 superposición', '%s/%s con %s/%s' % (el[i]['t'], el[i]['id'], el[j]['t'], el[j]['id']))
    tx = p.textos
    for i in range(len(tx)):
        for j in range(i + 1, len(tx)):
            if inter(tx[i]['caja'], tx[j]['caja'], 0.5):
                falla('4 superposición', 'renglones «%s» y «%s»' % (tx[i]['texto'], tx[j]['texto']))
    cajas_banda = list(p.banda.values())
    for i in range(len(cajas_banda)):
        for j in range(i + 1, len(cajas_banda)):
            if inter(cajas_banda[i], cajas_banda[j]):
                falla('4 superposición', 'cajas de la banda %d y %d' % (i, j))

    # 5. Conexiones --------------------------------------------------------
    cajas = dict(p.artefactos)
    cajas.update(p.banda)

    def toca(pt, c, h=4.0):
        x, y = pt
        return c[0] - h <= x <= c[2] + h and c[1] - h <= y <= c[3] + h
    n_con = 0
    for t in p.trazos:
        if t['clase'] in ('cadena', 'cadena-banda'):
            a, b = t['id'].split('>')
            if a not in cajas or b not in cajas:
                falla('5 conexiones', '%s apunta a un id que no existe' % t['id'])
                continue
            if not toca(t['puntos'][0], cajas[a]) or not toca(t['puntos'][-1], cajas[b]):
                falla('5 conexiones', '%s no toca sus cajas' % t['id'])
            n_con += 1
        if t['clase'] == 'vuelta':
            v = [x for x in d['vueltas'] if x['id'] == t['id']][0]
            if not toca(t['puntos'][0], cajas[v['desde']]) or not toca(t['puntos'][-1], cajas[v['hasta']]):
                falla('5 conexiones', '%s no toca sus cajas' % t['id'])
            n_con += 1
    # 2.0 (Revisión H2): un trazo de la cadena no atraviesa una caja de artefacto
    # que no sea uno de sus extremos (la flecha no dice «esta caja produce aquella»
    # pasando por encima de otra).
    for t in p.trazos:
        if t['clase'] != 'cadena':
            continue
        extremos = set(t['id'].split('>'))
        for a, b in zip(t['puntos'], t['puntos'][1:]):
            for k, c in p.artefactos.items():
                if k in extremos:
                    continue
                if seg_cruza(a, b, (c[0] + 1, c[1] + 1, c[2] - 1, c[3] - 1)):
                    falla('5 conexiones', '%s atraviesa la caja %s' % (t['id'], k))
    if len(p.orden_art) < 2:
        falla('5 conexiones', 'la cadena de artefactos tiene menos de dos cajas')

    # 6. Contraste ---------------------------------------------------------
    peor = 99
    for t in p.textos:
        c = contraste(t['color'], t['fondo'])
        peor = min(peor, c)
        if c < 4.5:
            falla('6 contraste', '«%s» %.2f:1' % (t['texto'], c))

    # 7. Tamaño ------------------------------------------------------------
    for t in p.textos:
        if t['px'] < CUERPO_MIN:
            falla('7 tamaño', '«%s» a %s px' % (t['texto'], t['px']))

    # 8. Líneas sobre texto ------------------------------------------------
    for tr in p.trazos:
        pts = tr['puntos']
        for a, b in zip(pts, pts[1:]):
            for t in p.textos:
                x0, y0, x1, y1 = t['caja']
                if seg_cruza(a, b, (x0 + 1, y0 + 3, x1 - 1, y1 - 3)):
                    falla('8 líneas', '%s cruza «%s»' % (tr['id'] or tr['clase'], t['texto']))

    # 9. ILUSTRATIVO -------------------------------------------------------
    for e in p.elementos:
        it = e['item']
        if it['t'] in ('ejemplo', 'malobueno') and not it.get('fuente'):
            if 'ILUSTRATIVO' not in (it.get('marca') or ''):
                falla('9 ilustrativo', 'ejemplo sin fuente ni marca: %s' % (it.get('rotulo') or it.get('malo')))

    # 10. Privado ----------------------------------------------------------
    todo = [t['texto'] for t in p.textos]
    if not PROHIBIDO:  # D16: sin la lista, el control no mira nada
        falla('10 privado', 'SIN LISTA: LG05_PRIVADOS vacía; sin los términos el control no corrió')
    for s in todo:
        for pat in PATRONES:
            if re.search(pat, s):
                falla('10 privado', 'patrón %s en «%s»' % (pat, s))
        for w in PROHIBIDO:
            if w in s.lower():
                falla('10 privado', 'término privado en «%s»' % s)

    # 11. Rótulo -----------------------------------------------------------
    if d['pie']['rotulo'] != ROTULO:
        falla('11 rótulo', 'dice «%s»' % d['pie']['rotulo'])

    # 12. Sin el trazado (D34): lo que se publica, la definición y el SVG, cita la guía o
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
    _svg = lg05.DEF.replace('.def.json', '.svg')
    if os.path.isfile(_svg):
        _citas += _citas_del_trazado(open(_svg, encoding='utf-8').read())
    for _c in _citas:
        falla('12 sin trazado', 'cita el trazado: «%s»' % _c.strip())

    # 13. Lo que se pide antes, contra el temario (D37) ------------------------
    def _remisiones(o):
        if isinstance(o, dict):
            return ([o] if o.get('t') == 'remisiones' else []) + [r for x in o.values() for r in _remisiones(x)]
        if isinstance(o, list):
            return [r for x in o for r in _remisiones(x)]
        return []
    for paso in d['pasos']:
        fila = prerrequisitos(paso['id']) if os.path.isfile(TEMARIO) else None
        if fila is None:
            falla('13 antes', '%s: no se leyó su fila en el temario (%s)' % (paso['id'], os.path.basename(TEMARIO)))
            continue
        for rm in _remisiones(paso):
            permitidas = {'Antes:': fila[0], 'Recomendadas, no requisito:': fila[1]}.get(rm.get('rotulo'))
            if permitidas is None:
                continue
            for it in rm['items']:
                ids = ids_de(it)
                if not ids:
                    falla('13 antes', '%s: «%s %s» no nombra unidades' % (paso['id'], rm['rotulo'], it))
                for u in sorted(ids - permitidas):
                    falla('13 antes', '%s: «%s %s» pide %s, que la fila del temario no pone ahí' % (
                        paso['id'], rm['rotulo'], it, u))
        # Faltantes: las de otra guía que la fila pide y el «Antes:» no nombra.
        en_antes = set()
        for rm in _remisiones(paso):
            if rm.get('rotulo') == 'Antes:':
                for it in rm['items']:
                    en_antes |= ids_de(it)
        otras = {u for u in fila[0] if not u.startswith('U-N8.')} - de_otra(paso['id'])
        for u in sorted(otras - en_antes):
            falla('13 antes', '%s: la fila del temario pide %s y el «Antes:» no la nombra' % (paso['id'], u))

    print('Lienzo %d x %d px · %d formas · %d renglones · %d trazos · %d bloques'
          % (p.W, p.H, len(p.formas), len(p.textos), len(p.trazos), len(p.elementos)))
    print('Cobertura: %d unidades y %d temas de la §2 del trazado; %d conexiones; contraste mínimo %.2f:1; '
          'términos privados recibidos: %d' % (len(unidades), len(temas), n_con, peor, len(PROHIBIDO)))
    if rojo:
        print('ROJO: %d fallas' % len(rojo))
        for r in rojo[:60]:
            print(' -', r)
        return 1
    print('VERDE: los trece controles')
    return 0


if __name__ == '__main__':
    sys.exit(main())
