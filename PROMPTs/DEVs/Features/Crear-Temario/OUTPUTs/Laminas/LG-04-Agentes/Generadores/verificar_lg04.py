#!/usr/bin/env python3
"""LG-04 2.0 · verificador de la pizarra (método de LC-00, adaptado a la carta 018).

Usa la maquetación de lg04.py (la misma que dibuja) y comprueba:
 1. cobertura: cada id de unidad y de tema de la §2 del trazado está en la definición,
    y cada U-N11.k y T-N11.k.j es un paso o un tema dibujado (si falta uno, rojo);
 2. inventario: los 18 elementos del concepto (trazado §6), las diez preguntas con su
    artefacto y el rótulo están en el texto dibujado;
 3. texto dentro de su caja;
 4. superposiciones: ninguna caja pisa a una hermana y cada hija queda dentro de su madre;
 5. conexiones: cada flecha apunta a cajas que existen y sus extremos las tocan;
 6. contraste WCAG >= 4,5:1 entre cada texto y su fondo;
 7. ningún texto bajo 22 px (cuerpo mínimo de la carta 018, versión de pantalla);
 8. ninguna línea cruza un texto;
 9. coincidencia con el bloque G4 de LC-00 (pregunta 9, marcos y ejemplo común);
10. lo privado: direcciones IP, rutas de máquina, URL y los términos de LG04_PRIVADOS.

Sale con 1 si algo falla. Uso: python3 Generadores/verificar_lg04.py
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lg04  # noqa: E402

RAIZ_WS = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))  # CT/OUTPUTs
TRAZADO = os.path.join(RAIZ_WS, 'Bitacoras-Redaccion', 'Guias', '04-Agentes', 'Trazado.md')
LC00_DEF = os.path.join(AQUI, '..', '..', 'LC-00-Conjunto', 'LC-00.def.json')
MIN_PX = 22
TOL = 1.0

# Elementos del concepto (Trazado §6), con los fragmentos que tienen que aparecer dibujados.
INVENTARIO = [
    ('E1 título', ['Guía 4 · Agentes, orquestación, skills y memoria']),
    ('E2 pregunta de apertura', ['¿Qué piezas hacen falta para que un asistente consulte un tramo y anote un bache por mí, y dónde pone esas piezas cada marco?']),
    ('E3 ejemplo común', ['Ejemplo común: el asistente de inspección de tramos', '¿Qué defectos abiertos tiene el tramo T-12?', 'Anotá un bache en el km 3,2 del mismo tramo', 'ILUSTRATIVO']),
    ('E4 modelo y contexto', ['Modelo y contexto: lo que no está en el contexto no existe para el modelo']),
    ('E5 herramienta', ['Herramienta: el modelo pide, el código ejecuta']),
    ('E6 agente', ['Agente: el modelo dirige el bucle']),
    ('E7 subagente', ['Subagente: otro agente, con su propio contexto']),
    ('E8 orquestación', ['Orquestación: quién reparte, en qué orden y quién decide']),
    ('E9 skill', ['Skill: instrucciones que el agente lee; no se ejecuta']),
    ('E10 memoria', ['Memoria: la de la conversación y la del proyecto']),
    ('E11 MCP', ['MCP: de dónde vienen las herramientas']),
    ('E12 escalera', ['0 Llamada única', '1 Con herramientas', '2 Workflow', '3 Agente']),
    ('E13 bifurcación', ['¿El agente va a vivir dentro de mi aplicación o va a trabajar sobre mi proyecto?']),
    ('E14 rama izquierda', ['Construir con código: LangChain · OpenAI Agents SDK · Semantic Kernel → Microsoft Agent Framework']),
    ('E15 rama derecha', ['Organizar agentes de desarrollo: BMAD Method · Agent OS · Agent Skills']),
    ('E16 flecha entre ramas', ['BMAD 7 se instala como skills']),
    ('E17 grilla', ['Comparacion.md: una fila por marco · agente · herramienta · orquestación · memoria · skill · archivos que deja · se apoya en · versión · cuándo conviene']),
    ('E18 salidas', ['→ Guía 5: memoria, skills y subagentes en SDD', '→ Guía 6: la IA dentro de la aplicación']),
    ('P1', ['¿Qué texto tiene delante el modelo?', 'Lista del contexto']),
    ('P2', ['¿Cómo hace algo más que escribir?', 'Firma de una herramienta']),
    ('P3', ['¿Quién decide el próximo paso?', 'Decisión de escalón']),
    ('P4', ['¿Conviene que otro lo haga, con su contexto?', 'Ficha de agente']),
    ('P5', ['¿Quién reparte y quién decide al final?', 'Esquema de coordinación']),
    ('P6', ['¿Cómo escribo una vez un procedimiento?', 'SKILL.md']),
    ('P7', ['¿Qué recuerda entre sesiones?', 'CLAUDE.md']),
    ('P8', ['¿Regla, memoria, skill, agente o MCP?', 'Decisión de mecanismo']),
    ('P9', ['¿Vive en mi aplicación o trabaja sobre mi proyecto?', 'Familia elegida']),
    ('P10', ['Mismo enunciado, ¿dónde pone cada pieza cada marco?', 'Comparacion.md']),
    ('molde: pasos', ['Paso 1:', 'Paso 2:', 'Paso 3:', 'Paso 4:', 'Paso 5:', 'Paso 6:']),
    ('molde: realimentación', ['se realimenta']),
    ('molde: malo frente a bueno', ['Malo:', 'Bueno:']),
    ('rótulo', ['LG-04 2.0 · pizarra · 2026-12-08']),
]

# Coincidencia con LC-00 (Trazado §6, «Debe coincidir»): id de LG-04 -> id de LC-00
COINCIDE = [('BIF', 'G4-PREG', 'igual'), ('RAMA-I', 'G4-MARCOS-1', 'igual'),
            ('RAMA-D', 'G4-MARCOS-2', 'igual'), ('MON', 'G4-MON', 'contiene')]


def norm(t):
    return re.sub(r'\s+', ' ', t.replace('**', '')).strip()


def ids_seccion2():
    with open(TRAZADO, encoding='utf-8') as f:
        txt = f.read()
    a = txt.index('## 2. El índice de la guía')
    b = txt.index('## 3. La tabla de capítulos')
    return sorted(set(re.findall(r'\b[UT]-N\d+(?:\.\d+)+\b', txt[a:b])))


def luminancia(hexa):
    h = hexa.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted([luminancia(a), luminancia(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def dentro(r, x, y, w, h, tol=TOL):
    return (x >= r['x'] - tol and y >= r['y'] - tol and x + w <= r['x'] + r['w'] + tol
            and y + h <= r['y'] + r['h'] + tol)


def pisa(a, b):
    return (a['x'] < b['x'] + b['w'] - TOL and b['x'] < a['x'] + a['w'] - TOL and
            a['y'] < b['y'] + b['h'] - TOL and b['y'] < a['y'] + a['h'] - TOL)


def cruza(seg, t):
    (x1, y1), (x2, y2) = seg
    bx0, by0, bx1, by1 = t['x'], t['y'] + 2, t['x'] + t['w'], t['y'] + t['h'] - 2
    if x1 == x2:
        return bx0 < x1 < bx1 and min(y1, y2) < by1 and max(y1, y2) > by0
    if y1 == y2:
        return by0 < y1 < by1 and min(x1, x2) < bx1 and max(x1, x2) > bx0
    return False


def toca(r, p, tol=3.0):
    x, y = p
    en_x = r['x'] - tol <= x <= r['x'] + r['w'] + tol
    en_y = r['y'] - tol <= y <= r['y'] + r['h'] + tol
    borde = (abs(x - r['x']) <= tol or abs(x - r['x'] - r['w']) <= tol or
             abs(y - r['y']) <= tol or abs(y - r['y'] - r['h']) <= tol)
    return en_x and en_y and borde


def main():
    p = lg04.maquetar()
    d = p.d
    fallas = {k: [] for k in ('cobertura', 'inventario', 'caja', 'superposicion', 'conexiones',
                              'contraste', 'tamano', 'cruce', 'coincide-lc00', 'privado')}
    idx = p.idx
    por_caja = {}
    for t in p.textos:
        por_caja.setdefault(t['caja'], []).append(''.join(x for x, _ in t['runs']))
    texto_caja = {k: norm(' '.join(v)) for k, v in por_caja.items()}
    todo = ' | '.join(texto_caja.values())

    # 1. cobertura
    defs = json.dumps(d, ensure_ascii=False)
    ids2 = ids_seccion2()
    for i in ids2:
        if i not in defs:
            fallas['cobertura'].append('%s (Trazado §2) no está en la definición' % i)
        if '-N11.' in i and i not in idx:
            fallas['cobertura'].append('%s no es un paso ni un tema dibujado' % i)
        if '-N11.' in i and i not in texto_caja.get(i, '') and i not in todo:
            fallas['cobertura'].append('%s no aparece escrito en la lámina' % i)

    # 2. inventario
    for nombre, frags in INVENTARIO:
        for f in frags:
            if norm(f) not in todo:
                fallas['inventario'].append('%s: falta «%s»' % (nombre, f))

    # 3. texto dentro de su caja
    for t in p.textos:
        r = idx.get(t['caja'])
        if r is None:
            fallas['caja'].append('renglón sin caja: %s' % t['runs'])
            continue
        if not dentro(r, t['x'], t['y'], t['w'], t['h']):
            fallas['caja'].append('%s: «%s» se sale' % (t['caja'], ''.join(x for x, _ in t['runs'])[:50]))

    # 4. superposiciones
    hijos = {}
    for r in p.rects:
        hijos.setdefault(r['padre'], []).append(r)
    for padre, hs in hijos.items():
        if padre is not None:
            m = idx[padre]
            for h in hs:
                if not dentro(m, h['x'], h['y'], h['w'], h['h']):
                    fallas['superposicion'].append('%s se sale de %s' % (h['id'], padre))
        for i in range(len(hs)):
            for j in range(i + 1, len(hs)):
                if pisa(hs[i], hs[j]):
                    fallas['superposicion'].append('%s pisa a %s' % (hs[i]['id'], hs[j]['id']))

    # 5. conexiones
    n_flechas = 0
    for tr in p.trazos:
        if tr['decor']:
            continue
        n_flechas += 1
        for extremo, pt in (('desde', tr['pts'][0]), ('hasta', tr['pts'][-1])):
            rid = tr[extremo]
            if rid is None:
                continue
            if rid not in idx:
                fallas['conexiones'].append('%s: %s=%s no existe' % (tr['id'], extremo, rid))
            elif not toca(idx[rid], pt):
                fallas['conexiones'].append('%s: el extremo %s no toca %s' % (tr['id'], extremo, rid))

    # 6. contraste y 7. tamaño
    for t in p.textos:
        s = p.est(t['est'])
        fondo = '#ffffff'
        r = idx.get(t['caja'])
        while r is not None:
            if r['visible'] and r['fill'] not in ('none', None):
                fondo = r['fill']
                break
            r = idx.get(r['padre']) if r['padre'] else None
        c = contraste(p.c[s['color']], fondo)
        if c < 4.5:
            fallas['contraste'].append('%s: %.2f:1' % (t['caja'], c))
        if s['px'] < MIN_PX:
            fallas['tamano'].append('%s: %d px' % (t['caja'], s['px']))

    # 8. ninguna línea cruza un texto
    for tr in p.trazos:
        for a, b in zip(tr['pts'], tr['pts'][1:]):
            for t in p.textos:
                if cruza((a, b), t):
                    fallas['cruce'].append('%s cruza «%s»' % (tr['id'], ''.join(x for x, _ in t['runs'])[:40]))

    # 8 bis. ninguna flecha atraviesa una caja dibujada que no sea su origen o su destino
    def ancestros(rid):
        out = set()
        while rid:
            out.add(rid)
            rid = idx[rid]['padre'] if rid in idx else None
        return out
    dibujadas = [r for r in p.rects if r['visible'] and (r['fill'] != 'none' or r['stroke'] != 'none')]
    for tr in p.trazos:
        if tr['decor']:
            continue
        libres = set()
        for e in (tr['desde'], tr['hasta']):
            if e:
                libres |= ancestros(e)
        for (x1, y1), (x2, y2) in zip(tr['pts'], tr['pts'][1:]):
            for r in dibujadas:
                if r['id'] in libres:
                    continue
                caja = {'x': r['x'], 'y': r['y'] - 2, 'w': r['w'], 'h': r['h'] + 4}
                if cruza(((x1, y1), (x2, y2)), caja):
                    fallas['cruce'].append('%s atraviesa la caja %s' % (tr['id'], r['id']))

    # 9. coincidencia con LC-00
    try:
        with open(LC00_DEF, encoding='utf-8') as f:
            lc = json.load(f)
        lc_txt = {}

        def walk(o):
            if isinstance(o, dict):
                if 'id' in o and 'texto' in o:
                    tx = o['texto']
                    partes = [x if isinstance(x, str) else (x.get('t', '') if isinstance(x, dict) else '') for x in (tx if isinstance(tx, list) else [tx])]
                    lc_txt[o['id']] = norm(' '.join(partes))
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(lc)
        for mio, suyo, modo in COINCIDE:
            if suyo not in lc_txt:
                fallas['coincide-lc00'].append('%s no está en LC-00' % suyo)
                continue
            mt = texto_caja.get(mio, '')
            if mio == 'MON':
                mt = texto_caja.get('MON', '')
            ok = (mt == lc_txt[suyo]) if modo == 'igual' else (lc_txt[suyo] in mt)
            if modo == 'igual' and not ok:
                # la caja de la rama lleva también la línea que explica la familia
                ok = mt.startswith(lc_txt[suyo])
            if not ok:
                fallas['coincide-lc00'].append('%s no coincide con %s de LC-00' % (mio, suyo))
    except FileNotFoundError:
        fallas['coincide-lc00'].append('no se encontró LC-00.def.json')

    # 10. lo privado
    pat = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'https?://', r'/home/', r'/vm_ext', r'/vm/']
    extra = [x.strip() for x in os.environ.get('LG04_PRIVADOS', '').split(',') if x.strip()]
    if not extra:  # D16: sin la lista, el control no mira nada
        fallas['privado'].append('SIN LISTA: LG04_PRIVADOS vacía; sin los términos el control no corrió')
    for q in pat:
        if re.search(q, todo):
            fallas['privado'].append('patrón %s' % q)
    for q in extra:
        if q.lower() in todo.lower() or q.lower() in defs.lower():
            fallas['privado'].append('término privado (%d caracteres)' % len(q))

    total = sum(len(v) for v in fallas.values())
    print('LG-04 2.0 · %d x %d · %d cajas · %d renglones · %d trazos (%d flechas) · %d ids de §2 · %d entradas de inventario · privados extra: %d'
          % (p.W, p.H, len(p.rects), len(p.textos), len(p.trazos), n_flechas, len(ids2), len(INVENTARIO), len(extra)))
    for k, v in fallas.items():
        print('%-14s %s' % (k, 'verde' if not v else 'ROJO (%d)' % len(v)))
        for x in v[:12]:
            print('    - ' + x)
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
