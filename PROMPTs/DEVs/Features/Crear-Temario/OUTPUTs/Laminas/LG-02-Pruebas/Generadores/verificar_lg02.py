#!/usr/bin/env python3
"""LG-02 2.0 · verificador de la pizarra. Sale con 1 si algún control da rojo.

Usa la misma maquetación que dibuja (importa lg02.py): lo que se verifica es lo que se dibuja.

Controles:
 1. Cobertura: cada id de unidad y de tema de la §2 del trazado de la guía 2 está en la
    definición, como cabeza de paso o como tema (no basta con nombrarlo en un texto).
 2. Orden: los pasos siguen las unidades de la §2 y los temas, su orden dentro de la unidad.
 3. Molde del mapa-simple: arco arriba; cada paso con «Paso n», pregunta, al menos un
    artefacto en el centro, un ejemplo a la derecha y sus remisiones; en la lámina, ramas,
    notas al costado, malo frente a bueno, el corte en estratos y «se realimenta».
 4. Texto dentro de su caja (ancho estimado con la tabla de DejaVu, margen 3 %).
 5. Superposiciones: ninguna hermana pisa a otra y cada hija queda dentro de su madre.
 6. Conexiones: cada trazo con extremos nombrados apunta a cajas que existen y las toca.
 7. Tamaño: ningún texto bajo el mínimo de la definición (22 px en pantalla).
 8. Contraste WCAG 2.1 >= 4,5:1 de cada texto contra su fondo.
 9. Ninguna línea ni barra decorativa sobre un texto.
10. Ejemplos: cada ejemplo lleva «ILUSTRATIVO» o su «Fuente:».
11. Lo privado: IP, URL y rutas de máquina en lo dibujado, y los términos de la variable
    LG02_PRIVADOS (separados por comas) en toda la definición. La lista no se escribe acá
    porque la lámina irá a un repositorio público.
12. Sin el trazado (D37, como el control 12 de la LG-05): ni los valores de la definición
    ni el SVG citan el trazado; citan la guía o el complemento publicado.
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lg02  # noqa: E402

TRAZADO = os.path.normpath(os.path.join(lg02.RAIZ, '..', '..', 'Bitacoras-Redaccion', 'Guias',
                                        '02-Pruebas', 'Trazado.md'))
TOL = 0.5


def seccion_2():
    with open(TRAZADO, encoding='utf-8') as f:
        txt = f.read()
    ini = txt.index('## 2. El índice de la guía')
    fin = txt.index('## 3. La tabla de capítulos')
    sec = txt[ini:fin]
    unidades = []
    temas = {}
    for linea in sec.splitlines():
        m = re.match(r'- \*\*(U-N5\.\d+) ', linea)
        if m:
            unidades.append(m.group(1))
            temas[m.group(1)] = []
            continue
        if unidades and linea.startswith('  - T-N5.'):
            temas[unidades[-1]] = re.findall(r'T-N5\.\d+\.\d+', linea)
    return unidades, temas


def citas_del_trazado(texto):
    """Las citas al trazado (documento interno que el lector no tiene). Una ruta a Trazado.md
    es metadato de la bitácora, que el armado poda; «trazada» (al código) no es cita."""
    return re.findall(r'(?i)[^"\n]{0,40}\btrazado\b[^"\n]{0,40}', texto.replace('Trazado.md', ''))


def valores(o):
    """Los valores de texto de la definición, no las claves (la clave «trazado» es metadato)."""
    if isinstance(o, dict):
        return [v for x in o.values() for v in valores(x)]
    if isinstance(o, list):
        return [v for x in o for v in valores(x)]
    return [o] if isinstance(o, str) else []


def lum(hexa):
    h = hexa.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def se_pisan(a, b):
    return (min(a['x1'], b['x1']) - max(a['x0'], b['x0']) > TOL and
            min(a['y1'], b['y1']) - max(a['y0'], b['y0']) > TOL)


def dentro(h, m):
    return (h['x0'] >= m['x0'] - TOL and h['x1'] <= m['x1'] + TOL and
            h['y0'] >= m['y0'] - TOL and h['y1'] <= m['y1'] + TOL)


def caja_texto(t):
    return dict(x0=t['x'], y0=t['y'] - lg02.ASC * t['px'], x1=t['x'] + t['w'], y1=t['y'] + lg02.DESC * t['px'])


def segmento_corta(p, q, r):
    (x1, y1), (x2, y2) = p, q
    if abs(x1 - x2) < 0.01:  # vertical
        lo, hi = sorted((y1, y2))
        return r['x0'] + TOL < x1 < r['x1'] - TOL and min(hi, r['y1']) - max(lo, r['y0']) > TOL
    if abs(y1 - y2) < 0.01:  # horizontal
        lo, hi = sorted((x1, x2))
        return r['y0'] + TOL < y1 < r['y1'] - TOL and min(hi, r['x1']) - max(lo, r['x0']) > TOL
    return True  # sólo hay tramos rectos; uno oblicuo se marca


def toca(p, c):
    x, y = p
    en_x = c['x0'] - 2 <= x <= c['x1'] + 2
    en_y = c['y0'] - 2 <= y <= c['y1'] + 2
    borde = (abs(x - c['x0']) <= 2 or abs(x - c['x1']) <= 2 or abs(y - c['y0']) <= 2 or abs(y - c['y1']) <= 2)
    return en_x and en_y and borde


def main():
    dib = lg02.maquetar()
    d = dib.d
    rojos = {}

    def rojo(n, msg):
        rojos.setdefault(n, []).append(msg)

    # 1 y 2. Cobertura y orden
    unidades, temas = seccion_2()
    if len(unidades) != 8 or sum(len(v) for v in temas.values()) != 24:
        rojo(1, 'la §2 del trazado no dio 8 unidades y 24 temas: %d y %d' % (
            len(unidades), sum(len(v) for v in temas.values())))
    def_unid = []
    def_temas = {}
    for paso in d['pasos']:
        cab = [b for b in paso['izq'] if b['tipo'] == 'cabeza']
        u = cab[0]['unidad'] if cab else None
        def_unid.append(u)
        def_temas[u] = [b['id'] for b in paso['izq'] if b['tipo'] == 'tema']
    for u in unidades:
        if u not in def_unid:
            rojo(1, 'falta la unidad %s' % u)
        for t in temas[u]:
            if t not in def_temas.get(u, []):
                rojo(1, 'falta el tema %s (de %s)' % (t, u))
    if def_unid != unidades:
        rojo(2, 'orden de los pasos %s, y la §2 dice %s' % (def_unid, unidades))
    for u in unidades:
        if u in def_temas and [t for t in def_temas[u] if t in temas[u]] != temas[u]:
            rojo(2, 'orden de los temas de %s: %s contra %s' % (u, def_temas[u], temas[u]))

    # 3. Molde
    if not d['cabecera'].get('arco'):
        rojo(3, 'falta el arco arriba')
    tipos = [t for (t, _i, _p) in dib.bloques]
    for paso in d['pasos']:
        cab = [b for b in paso['izq'] if b['tipo'] == 'cabeza']
        if not cab or not cab[0].get('pregunta') or not cab[0].get('n'):
            rojo(3, '%s sin «Paso n» o sin pregunta' % paso['id'])
        if not any(b['tipo'] == 'artefacto' for b in paso['cen']):
            rojo(3, '%s sin artefacto en el centro' % paso['id'])
        if not any(b['tipo'] == 'ejemplo' for b in paso['der']):
            rojo(3, '%s sin ejemplo a la derecha' % paso['id'])
        if not any(b['tipo'] == 'remisiones' for b in paso['der']):
            rojo(3, '%s sin remisiones' % paso['id'])
    for t in ('rama', 'nota', 'malobueno', 'estratos', 'vuelta', 'ciclo'):
        if t not in tipos:
            rojo(3, 'no hay ningún bloque «%s»' % t)
    if not any('se realimenta' in t['t'] for t in dib.textos):
        rojo(3, 'no está escrito «se realimenta»')
    if not any(t['id'].startswith('vuelta:') for t in dib.trazos):
        rojo(3, 'falta la flecha de vuelta')

    # 4. Texto dentro de su caja
    for t in dib.textos:
        c = dib.ids.get(t['caja'])
        if c is None:
            rojo(4, 'renglón sin caja: %r' % t['t'])
            continue
        r = caja_texto(t)
        if r['x0'] < c['x0'] + c['pad'] - TOL or r['x1'] > c['x1'] - c['pad'] + TOL:
            rojo(4, 'se sale a lo ancho de %s: %r (%.0f px de más)' % (
                c['id'], t['t'], max(c['x0'] + c['pad'] - r['x0'], r['x1'] - c['x1'] + c['pad'])))
        if r['y0'] < c['y0'] - TOL or r['y1'] > c['y1'] + TOL:
            rojo(4, 'se sale a lo alto de %s: %r' % (c['id'], t['t']))

    # 5. Superposiciones
    hijos = {}
    for c in dib.cajas:
        hijos.setdefault(c['padre'], []).append(c)
        if c['padre'] is not None:
            m = dib.ids.get(c['padre'])
            if m is None:
                rojo(5, '%s: madre %s inexistente' % (c['id'], c['padre']))
            elif not dentro(c, m):
                rojo(5, '%s se sale de %s' % (c['id'], c['padre']))
    for grupo in hijos.values():
        for i, a in enumerate(grupo):
            for b in grupo[i + 1:]:
                if se_pisan(a, b):
                    rojo(5, '%s pisa a %s' % (a['id'], b['id']))

    # 6. Conexiones
    for tr in dib.trazos:
        for clave, punto in (('desde', tr['puntos'][0]), ('hacia', tr['puntos'][-1])):
            idc = tr[clave]
            if idc is None:
                continue
            c = dib.ids.get(idc)
            if c is None:
                rojo(6, '%s: %s %s no existe' % (tr['id'], clave, idc))
            elif not toca(punto, c):
                rojo(6, '%s: el extremo %s no toca %s' % (tr['id'], clave, idc))

    # 7. Tamaño
    minimo = d['letra']['minimo']
    for t in dib.textos:
        if t['px'] < minimo:
            rojo(7, '%r a %d px' % (t['t'], t['px']))

    # 8. Contraste
    for t in dib.textos:
        k = contraste(t['color'], t['fondo'])
        if k < 4.5:
            rojo(8, '%r: %.2f:1' % (t['t'], k))

    # 9. Líneas y barras sobre texto
    cajas_t = [(t, caja_texto(t)) for t in dib.textos]
    for tr in dib.trazos:
        pts = tr['puntos']
        for p, q in zip(pts, pts[1:]):
            for t, r in cajas_t:
                if segmento_corta(p, q, r):
                    rojo(9, '%s cruza %r' % (tr['id'], t['t']))
    for b in dib.barras:
        for t, r in cajas_t:
            if se_pisan(b, r):
                rojo(9, 'barra en (%.0f, %.0f) pisa %r' % (b['x0'], b['y0'], t['t']))

    # 10. Ejemplos
    for paso in d['pasos']:
        for b in paso['der']:
            if b['tipo'] == 'ejemplo' and not ('ILUSTRATIVO' in b['marca'] or b['marca'].startswith('Fuente:')):
                rojo(10, '%s sin ILUSTRATIVO ni fuente' % b['id'])

    # 11. Lo privado
    dibujado = '\n'.join(t['t'] for t in dib.textos)
    for patron, que in ((r'\b\d{1,3}(\.\d{1,3}){3}\b', 'una IP'), (r'https?://', 'una URL'),
                        (r'(^|\s)/(vm|home|etc|mnt|srv)\b', 'una ruta de máquina')):
        if re.search(patron, dibujado):
            rojo(11, 'lo dibujado tiene %s' % que)
    with open(lg02.DEF, encoding='utf-8') as f:
        crudo = f.read().lower()
    privados = [p.strip().lower() for p in os.environ.get('LG02_PRIVADOS', '').split(',') if p.strip()]
    if not privados:  # D16: sin la lista, el control no mira nada
        rojo(11, 'SIN LISTA: LG02_PRIVADOS vacía; sin los términos el control no corrió')
    for p in privados:
        if p in crudo:
            rojo(11, 'la definición nombra un término privado de la lista (n.º %d)' % (privados.index(p) + 1))

    # 12. Sin el trazado
    citas = citas_del_trazado('\n'.join(valores(d)))
    if os.path.isfile(lg02.SVG):
        with open(lg02.SVG, encoding='utf-8') as f:
            citas += citas_del_trazado(f.read())
    for c in citas:
        rojo(12, 'cita el trazado: «%s»' % c.strip())

    nombres = {1: 'cobertura', 2: 'orden', 3: 'molde', 4: 'texto en su caja', 5: 'superposiciones',
               6: 'conexiones', 7: 'tamaño', 8: 'contraste', 9: 'líneas sobre texto', 10: 'ejemplos',
               11: 'privado', 12: 'sin trazado'}
    for n in range(1, 13):
        estado = 'VERDE' if n not in rojos else 'ROJO (%d)' % len(rojos[n])
        print('%2d. %-20s %s' % (n, nombres[n], estado))
        for msg in rojos.get(n, [])[:8]:
            print('      - ' + msg)
    print('cobertura: %d unidades y %d temas de la §2; %d cajas visibles, %d renglones, %d trazos; '
          'términos privados revisados: %d' % (
              len(unidades), sum(len(v) for v in temas.values()),
              sum(1 for c in dib.cajas if c['visible']), len(dib.textos), len(dib.trazos), len(privados)))
    return 1 if rojos else 0


if __name__ == '__main__':
    sys.exit(main())
