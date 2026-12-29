#!/usr/bin/env python3
"""LG-04 · verificador (copiado de LC-00 1.1 y adaptado). Usa la maquetación de lg04.py (la misma que dibuja) y comprueba:

1. inventario: cada elemento que la especificación ubica está en la definición, con su texto;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lg04.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes;
y, por la especificación §3.11: 5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px;
7. ninguna línea pasa sobre un texto;
y, por la revisión 1.0 (H13, versión 1.1):
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. cada tramo con puertos deja 40 px o más de trazo visible, y los puertos no se pisan entre sí;
10. ninguna decoración interna de una forma (franja, rombo, círculo, celda) cruza el texto de esa forma;
y, propio de LG-04 (Trazado §6, «Debe coincidir»):
11. la pregunta 9, los nombres de los marcos y el ejemplo común coinciden textuales con el bloque G4 de LC-00.

Uso:  python3 Generadores/verificar_lg04.py      (sale con 1 si algo falla)
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg04 as lc00  # noqa: E402  (el compositor de esta lámina)

# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos que su texto tiene que contener). Sale de la
#    especificación §3.4-§3.10 y del despacho (AJ-8, AJ-9, AJ-10). AJ-5 no se dibuja.
# ---------------------------------------------------------------------------
INVENTARIO = [
    # Los 18 elementos del concepto (Trazado §6, «Elementos con su texto exacto»)
    ('TIT', ['Guía 4 · Agentes, orquestación, skills y memoria']),                                     # 1
    ('PREG', ['¿Qué piezas hacen falta para que un asistente consulte un tramo y anote un bache por mí, '
              'y dónde pone esas piezas cada marco?']),                                                 # 2
    ('MON', ['Ejemplo común: el asistente de inspección de tramos', 'ILUSTRATIVO']),                    # 3
    ('TAR-1', ['¿Qué defectos abiertos tiene el tramo T-12?']),                                         # 3
    ('TAR-2', ['Anotá un bache en el km 3,2 del mismo tramo']),                                         # 3
    ('P-MOD', ['Modelo y contexto: lo que no está en el contexto no existe para el modelo']),           # 4
    ('P-HER', ['Herramienta: el modelo pide, el código ejecuta']),                                      # 5
    ('P-AGE', ['Agente: el modelo dirige el bucle']),                                                   # 6
    ('P-SUB', ['Subagente: otro agente, con su propio contexto']),                                      # 7
    ('P-ORQ', ['Orquestación: quién reparte, en qué orden y quién decide']),                            # 8
    ('P-SKI', ['Skill: instrucciones que el agente lee; no se ejecuta']),                               # 9
    ('P-MEM', ['Memoria: la de la conversación y la del proyecto']),                                    # 10
    ('P-MCP', ['MCP: de dónde vienen las herramientas']),                                               # 11
    ('ESC', ['Escalera de agencia', '0 Llamada única', '1 Con herramientas', '2 Workflow', '3 Agente']),  # 12
    ('BIF', ['¿El agente va a vivir dentro de mi aplicación o va a trabajar sobre mi proyecto?']),     # 13
    ('RAMA-I-M', ['Construir con código: LangChain · OpenAI Agents SDK · Semantic Kernel → Microsoft Agent Framework']),  # 14
    ('RAMA-D-M', ['Organizar agentes de desarrollo: BMAD Method · Agent OS · Agent Skills']),          # 15
    ('REL-T', ['BMAD 7 se instala como skills']),                                                       # 16
    ('GRILLA', ['Comparacion.md: una fila por marco · agente · herramienta · orquestación · memoria · skill · '
                'archivos que deja · se apoya en · versión · cuándo conviene']),                        # 17
    ('SAL-5', ['→ Guía 5: memoria, skills y subagentes en SDD']),                                       # 18
    ('SAL-6', ['→ Guía 6: la IA dentro de la aplicación']),                                             # 18
    # Las diez preguntas en orden, con su artefacto (Trazado §6, tabla)
    ('Q1', ['¿Qué texto tiene delante el modelo?', 'Lista del contexto']),
    ('Q2', ['¿Cómo hace algo más que escribir?', 'Firma de una herramienta']),
    ('Q3', ['¿Quién decide el próximo paso?', 'Decisión de escalón']),
    ('Q4', ['¿Conviene que otro lo haga, con su contexto?', 'Ficha de agente']),
    ('Q5', ['¿Quién reparte y quién decide al final?', 'Esquema de coordinación']),
    ('Q6', ['¿Cómo escribo una vez un procedimiento?', 'SKILL.md']),
    ('Q7', ['¿Qué recuerda entre sesiones?', 'CLAUDE.md']),
    ('Q8', ['¿Regla, memoria, skill, agente o MCP?', 'Decisión de mecanismo']),
    ('Q9', ['¿Vive en mi aplicación o trabaja sobre mi proyecto?', 'Familia elegida']),
    ('Q10', ['Mismo enunciado, ¿dónde pone cada pieza cada marco?', 'Comparacion.md']),
    # La grilla: una fila por marco (seis) y las columnas reales de T-N11.6.2
    ('GR-F1', ['LangChain']), ('GR-F2', ['Agents SDK']), ('GR-F3', ['MAF']),
    ('GR-F4', ['BMAD Method']), ('GR-F5', ['Agent OS']), ('GR-F6', ['Agent Skills']),
    ('GR-CAB', ['marco', 'agente', 'herramienta', 'orquestación', 'memoria', 'skill', 'archivos que deja', 'se apoya en',
                'versión', 'cuándo conviene']),
    ('ROTULO', ['LG-04 · borrador para la revisión de quien pidió · 2026-12-08', 'A3 apaisado', 'LG-04.def.json']),
]
# Coincidencia textual con el bloque G4 de LC-00 (Trazado §6, «Debe coincidir»): id de LG-04 -> id de LC-00
COINCIDE_LC00 = {'BIF': 'G4-PREG', 'RAMA-I-M': 'G4-MARCOS-1', 'RAMA-D-M': 'G4-MARCOS-2'}
COINCIDE_LC00_FRAG = {'MON': ('G4-MON', 'Ejemplo común: el asistente de inspección de tramos')}
LC00_DEF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'LC-00-Conjunto', 'LC-00.def.json')
CONEXIONES = ['C-BIF-I', 'C-BIF-D', 'C-BMAD'] + ['Q%d-A>Q%d-A' % (i, i + 1) for i in range(1, 10)]
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LG04_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG04_PRIVADOS', '').split(',') if t.strip()]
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
    L = lc00.maquetar()
    fallas = {k: [] for k in ('inventario', 'texto', 'superposicion', 'conexiones', 'contraste', 'tamano',
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'coincide-lc00', 'privado')}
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
    lc00.Dibujo(L).svg()
    for nid, r in L.decos:
        for t in L.textos:
            if t['nodo'] == nid and not t.get('deco') and inter(r, caja_real(t)):
                fallas['decoraciones'].append('%s: la decoración %s cruza «%s»' % (
                    nid, tuple(round(v) for v in r), ''.join(s for s, _ in t['seg'])[:40]))
    # 11. coincidencia textual con el bloque G4 de LC-00
    if os.path.exists(LC00_DEF):
        lc = lc00.Lamina(lc00.cargar(LC00_DEF)).componer()
        for mio, suyo in COINCIDE_LC00.items():
            if mio in L.ids and suyo in lc.ids and texto_de(L.ids[mio]) != texto_de(lc.ids[suyo]):
                fallas['coincide-lc00'].append('%s no coincide con %s de LC-00' % (mio, suyo))
            elif suyo not in lc.ids:
                fallas['coincide-lc00'].append('%s no está en LC-00' % suyo)
        for mio, (suyo, frag) in COINCIDE_LC00_FRAG.items():
            if suyo not in lc.ids or norm(frag) not in texto_de(lc.ids[suyo]) or norm(frag) not in texto_de(L.ids[mio]):
                fallas['coincide-lc00'].append('%s y %s no comparten «%s»' % (mio, suyo, frag))
    else:
        fallas['coincide-lc00'].append('no se encontró LC-00.def.json')
    # privado
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LG-04 · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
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
