#!/usr/bin/env python3
"""LG-MAP 2.0 · verificador de la pizarra.

Importa lgmap.py y usa la misma maquetación que dibuja. Sale con 1 si algo
falla. Controles:

 1. Cobertura: cada id de unidad y de tema de la §2 del trazado está en la
    definición, en el mismo orden (carta 018 §3). Se lee el trazado vivo.
 2. Concepto: los 15 elementos de la §6 del trazado, con su texto exacto
    (la pregunta y el artefacto, por separado), están en lo dibujado.
 3. Texto dentro de su caja.
 4. Superposiciones: ni cajas hermanas ni renglones se pisan.
 5. Conexiones: cada flecha va a ids que existen y sus extremos tocan esas cajas.
 6. Ninguna línea ni decoración sobre un renglón.
 7. Contraste WCAG >= 4,5:1 de cada texto contra su fondo.
 8. Cuerpo de 22 px como mínimo (carta 018 §1).
 9. Lo privado: IP, rutas de máquina y URL siempre, más los términos de la
    variable LGMAP_PRIVADOS, separados por comas (la lista no se escribe aquí
    porque la lámina va a un repositorio público).
10. Ejemplos: cada uno lleva «ILUSTRATIVO» o su fuente.
11. Rótulo: el texto exacto de la carta 018 §3.
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lgmap  # noqa: E402

RAIZ_WS = '/vm_ext/workspaces/workspace-dev'
TRAZADO = os.path.join(
    RAIZ_WS, 'GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/'
    'PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Complemento-Mapas-Y-GIS/Trazado.md')
ROTULO = 'LG-MAP 2.0 · pizarra · 2026-12-08'
TOL = 1.0


def norm(s):
    s = unicodedata.normalize('NFC', s)
    return re.sub(r'\s+', ' ', s).strip()


def lum(hexa):
    h = hexa.lstrip('#')
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255.0
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * out[0] + 0.7152 * out[1] + 0.0722 * out[2]


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def inter(a, b, h=0.0):
    return a['x0'] < b['x1'] - h and b['x0'] < a['x1'] - h and a['y0'] < b['y1'] - h and b['y0'] < a['y1'] - h


def dentro(a, b, tol=TOL):
    return a['x0'] >= b['x0'] - tol and a['x1'] <= b['x1'] + tol and a['y0'] >= b['y0'] - tol and a['y1'] <= b['y1'] + tol


def seg_cruza(p, q, r):
    """¿El segmento p-q (horizontal, vertical u oblicuo) entra al rectángulo r?"""
    x0, y0, x1, y1 = r['x0'] + TOL, r['y0'] + TOL, r['x1'] - TOL, r['y1'] - TOL
    for k in range(0, 41):
        t = k / 40.0
        x = p[0] + (q[0] - p[0]) * t
        y = p[1] + (q[1] - p[1]) * t
        if x0 < x < x1 and y0 < y < y1:
            return True
    return False


def trazado():
    lineas = open(TRAZADO, encoding='utf-8').read().split('\n')
    sec2 = []
    sec6 = []
    zona = None
    for l in lineas:
        if l.startswith('## '):
            zona = l[:5]
        if zona == '## 2.':
            m = re.match(r'^\*\*(U-N9\.\d+) ', l) or re.match(r'^- (T-N9\.\d+\.\d+) ', l)
            if m:
                sec2.append(m.group(1))
        if zona == '## 6.':
            m = re.match(r'^(\d+)\. .*?«(.*)»', l)
            if m and int(m.group(1)) <= 15:
                sec6.append((int(m.group(1)), m.group(2)))
    return sec2, sec6


def main():
    pz = lgmap.maquetar()
    d = pz.d
    fallas = []

    def falla(control, msg):
        fallas.append('[%s] %s' % (control, msg))

    formas = {f['id']: f for f in pz.formas if f['id']}

    # 1. Cobertura ---------------------------------------------------------
    sec2, sec6 = trazado()
    en_def = []
    for p in d['pasos']:
        en_def.append(p['id'])
        en_def += [t['id'] for t in p['temas']]
    unidades = [x for x in sec2 if x.startswith('U-')]
    temas = [x for x in sec2 if x.startswith('T-')]
    if len(unidades) != 5 or len(temas) != 23:
        falla('cobertura', 'el trazado dio %d unidades y %d temas (se esperaban 5 y 23)' % (len(unidades), len(temas)))
    for x in sec2:
        if x not in en_def:
            falla('cobertura', 'falta %s' % x)
    if [x for x in en_def if x in sec2] != sec2:
        falla('cobertura', 'el orden no es el de la §2 del trazado')
    sobran = [x for x in en_def if x not in sec2]
    if sobran:
        falla('cobertura', 'ids que no están en la §2: %s' % sobran)
    dibujado = norm(' '.join(t['t'] for t in pz.textos))
    for x in sec2:
        if x not in dibujado:
            falla('cobertura', '%s no se dibuja' % x)

    # 2. Concepto del trazado ----------------------------------------------
    if len(sec6) != 15:
        falla('concepto', 'el trazado dio %d elementos (se esperaban 15)' % len(sec6))
    por_caja = {}
    for t in pz.textos:
        por_caja.setdefault(t['caja'], []).append(t['t'])
    textos_caja = [norm(' '.join(v)) for v in por_caja.values()]
    for n, txt in sec6:
        for frag in txt.split(' → '):
            frag = norm(frag)
            if not any(frag in tc for tc in textos_caja):
                falla('concepto', 'elemento %d: falta «%s»' % (n, frag))

    # 3. Texto dentro de su caja --------------------------------------------
    for t in pz.textos:
        caja = formas.get(t['caja'])
        if caja is None:
            falla('caja', 'renglón sin caja: %s' % t['t'][:40])
            continue
        if not dentro(t, caja):
            falla('caja', '«%s…» se sale de %s' % (t['t'][:40], t['caja']))
        if t['x1'] > pz.lz['ancho'] - pz.lz['margen'] + TOL or t['x0'] < pz.lz['margen'] - TOL:
            falla('caja', '«%s…» se sale del margen' % t['t'][:40])

    # 4. Superposiciones -----------------------------------------------------
    cajas = [f for f in pz.formas if f['clase'] == 'caja' and f['id']]
    for i, a in enumerate(cajas):
        for b in cajas[i + 1:]:
            if inter(a, b):
                falla('superposición', '%s pisa a %s' % (a['id'], b['id']))
    for i, a in enumerate(pz.textos):
        for b in pz.textos[i + 1:]:
            if inter(a, b, 0.5):
                falla('superposición', 'renglones «%s» y «%s»' % (a['t'][:30], b['t'][:30]))

    # 5. Conexiones ---------------------------------------------------------
    flechas = 0
    for tr in pz.trazos:
        if tr['clase'] != 'trazo':
            continue
        for k in ('de', 'a'):
            if tr[k] and tr[k] not in pz.ids:
                falla('conexión', '%s apunta a %s, que no existe' % (k, tr[k]))
        if tr['a']:
            flechas += 1
            fin = tr['puntos'][-1]
            b = formas.get(tr['a'])
            if b and not (abs(fin[1] - b['y0']) <= 2 and b['x0'] <= fin[0] <= b['x1']):
                falla('conexión', 'la flecha a %s no toca su borde de arriba' % tr['a'])
        if tr['de']:
            ini = tr['puntos'][0]
            if tr['de'] in pz.juntas:
                jx, jy = pz.juntas[tr['de']]
                if abs(ini[0] - jx) > 2 or abs(ini[1] - jy) > 2:
                    falla('conexión', 'la flecha desde %s no sale de la junta' % tr['de'])
            else:
                a = formas.get(tr['de'])
                if tr['de'] in pz.horquillas and abs(ini[1] - pz.horquillas[tr['de']]) <= 2:
                    continue   # pata de la horquilla: sale de la barra que abre la rama
                if a and not (abs(ini[1] - a['y1']) <= 2 and a['x0'] <= ini[0] <= a['x1']):
                    falla('conexión', 'la línea desde %s no sale de su borde de abajo' % tr['de'])
    # el descenso no se corta: cada paso recibe una flecha y cada artefacto del eje también
    destinos = set(tr['a'] for tr in pz.trazos if tr['a'])
    for p in d['pasos']:
        for i, it in enumerate(p['eje']):
            if (p is not d['pasos'][0] or i > 0) and it['id'] not in destinos:
                falla('conexión', 'al artefacto %s no le llega ninguna flecha' % it['id'])
            for h in it.get('rama', []):
                if h['id'] not in destinos:
                    falla('conexión', 'a la rama %s no le llega ninguna flecha' % h['id'])

    # 6. Líneas sobre texto ---------------------------------------------------
    for tr in pz.trazos:
        pts = tr['puntos']
        for p, q in zip(pts, pts[1:]):
            for t in pz.textos:
                if seg_cruza(p, q, t):
                    falla('línea', 'una línea (%s) cruza «%s»' % (tr['clase'], t['t'][:40]))
    for f in pz.formas:
        if f['clase'] == 'deco':
            for t in pz.textos:
                if inter(f, t, TOL):
                    falla('línea', 'una decoración pisa «%s»' % t['t'][:40])

    # 7. Contraste ---------------------------------------------------------
    for t in pz.textos:
        for c in t['colores']:
            r = contraste(c, t['fondo'])
            if r < 4.5:
                falla('contraste', '%.2f:1 en «%s»' % (r, t['t'][:40]))

    # 8. Cuerpo mínimo -------------------------------------------------------
    for t in pz.textos:
        if t['px'] < 22:
            falla('tamaño', '%d px en «%s»' % (t['px'], t['t'][:40]))

    # 9. Lo privado ----------------------------------------------------------
    todo = ' '.join(t['t'] for t in pz.textos)
    if re.search(r'\b\d{1,3}(\.\d{1,3}){3}\b', todo):
        falla('privado', 'hay una dirección IP')
    if re.search(r'https?://|(^|\s)/(home|vm|vm_ext|etc|opt)/', todo):
        falla('privado', 'hay una URL o una ruta de máquina')
    lista = [x.strip() for x in os.environ.get('LGMAP_PRIVADOS', '').split(',') if x.strip()]
    if not lista:  # D16: sin la lista, el control no mira nada
        falla('privado', 'SIN LISTA: LGMAP_PRIVADOS vacía; sin los términos el control no corrió')
    for termino in lista:
        if termino.lower() in todo.lower():
            falla('privado', 'aparece un término de la lista privada')

    # 10. Ejemplos -----------------------------------------------------------
    for p in d['pasos']:
        for e in p.get('ejemplos', []):
            if not e.get('ilustrativo') and not e.get('fuente'):
                falla('ejemplo', 'ejemplo sin ILUSTRATIVO ni fuente en %s' % p['id'])
    if 'RN99990020' in todo and 'ILUSTRATIVO' not in todo:
        falla('ejemplo', 'el código del tramo no se marca ILUSTRATIVO')

    # 11. Rótulo --------------------------------------------------------------
    if d['pie']['rotulo'] != ROTULO or ROTULO not in norm(' '.join(por_caja.get('ROTULO', []))):
        falla('rótulo', 'no dice «%s»' % ROTULO)

    print('LG-MAP 2.0: %d x %d px, %d formas, %d renglones, %d trazos, %d flechas' % (
        pz.lz['ancho'], pz.alto, len(pz.formas), len(pz.textos), len(pz.trazos), flechas))
    print('Cobertura: %d unidades y %d temas de la §2 del trazado; concepto: %d elementos de la §6' % (
        len(unidades), len(temas), len(sec6)))
    print('Privados de LGMAP_PRIVADOS: %d términos' % len(
        [x for x in os.environ.get('LGMAP_PRIVADOS', '').split(',') if x.strip()]))
    if fallas:
        print('ROJO: %d fallas' % len(fallas))
        for f in fallas[:80]:
            print('  ' + f)
        return 1
    print('VERDE: los 11 controles')
    return 0


if __name__ == '__main__':
    sys.exit(main())
