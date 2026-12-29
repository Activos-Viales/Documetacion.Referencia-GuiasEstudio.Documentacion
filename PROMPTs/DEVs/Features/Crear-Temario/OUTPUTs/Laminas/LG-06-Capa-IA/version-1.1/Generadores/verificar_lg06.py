#!/usr/bin/env python3
"""LG-06 · verificador. Copia adaptada de LC-00/Generadores/verificar_lc00.py: usa la
maquetación de lg06.py (la misma que dibuja) y comprueba:

1. inventario: cada elemento del concepto (Trazado de la guía 6, §6) está en la definición, con su texto;
2. ningún texto se sale de su caja (ancho por carácter de DejaVu Sans, ver lg06.py);
3. no hay cajas superpuestas sin querer, y cada hija queda dentro de su madre;
4. las conexiones apuntan a elementos que existen y tocan sus bordes;
5. contraste WCAG >= 4,5:1; 6. ningún texto bajo 46 px (11 pt a 300 ppp);
7. ninguna línea pasa sobre un texto;
8. ningún elemento marcado `sobre` toca un renglón ajeno;
9. puertos (no los usa esta lámina; el control queda);
10. ninguna decoración interna (círculo del número) cruza el texto de su forma;
11. números: cada parte del dibujo lleva el número de su pregunta del recorrido;
y nada privado (IP, rutas de máquina, URL y los términos de LG06_PRIVADOS).

Uso:  python3 Generadores/verificar_lg06.py      (sale con 1 si algo falla)
"""
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg06  # noqa: E402

# ---------------------------------------------------------------------------
# 1. Inventario: (id, fragmentos que su texto tiene que contener). Sale del
#    concepto de la lámina (Trazado de la guía 6, §6): los 18 elementos con su
#    texto exacto (E1 a E18), las ocho zonas de la LD-01, las capas de la guía 1
#    con el puerto y el rótulo que pide la carta.
# ---------------------------------------------------------------------------
INVENTARIO = [
    # E1 a E18, el texto exacto del concepto (cuando el dibujo lo parte en cajas, por fragmentos)
    ('Z0-TIT', ['Guía 6 · La IA dentro de la aplicación vial']),                                     # E1
    ('INSP', ['Inspector (consulta o carga)']),                                                      # E2
    ('P1', ['1 ¿Hace falta un modelo? → la decisión, con el error tolerable',
            'No: una pantalla o una función sin modelo']),                                           # E3
    ('P2', ['2 ¿Dónde vive la llamada? → puerto propio en Application']),                           # E4
    ('P3', ['3 ¿Qué pregunta el inspector, con qué palabras? → mapa conversacional: anillos (contesta · deriva · rechaza) y palabras → pantallas']),  # E5
    ('COD', ['El código elige; el modelo redacta']),                                                 # E6
    ('P4', ['4 ¿Qué ve en el panel en cada estado? → tabla de estados de la consola V2']),          # E7
    ('ORIG', ['Respuesta fija', 'Redactado con IA: verificá']),                                      # E8
    ('P5', ['5 ¿Cómo hablo con el modelo, y cómo lo cambio? → IChatClient: un contrato, tres adaptadores']),  # E9
    ('PRV', ['Servidor Ollama local', 'Gemini (nivel gratuito)', 'Claude (API)', 'por configuración']),  # E10
    ('P6', ['6 ¿Qué sabe? → dato consultado, contexto fijo, prefijo o RAG con citas']),             # E11
    ('P7', ['7 ¿Qué puede hacer? → caso de uso como herramienta; escribir pide aprobación']),       # E12
    ('AUTOR', ['El autor sale de la identidad, nunca del modelo']),                                  # E13
    ('P8', ['8 ¿Garantía o conducta? → batería firmada: prueba sin modelo en cada build · k de M, con su rótulo']),  # E14
    ('P9', ['9 ¿Qué puede romperlo y qué decido? → ficha de riesgo (inyección, agencia excesiva) y ADR']),  # E15
    ('TELE', ['Telemetría sin el texto de la persona']),                                             # E16
    ('P10', ['10 ¿Qué cambió en la aplicación? → tabla de delta del asistente de inspección']),      # E17
    ('PIE', ['Datos inventados · todo corre también sin modelo']),                                   # E18
    # las ocho zonas de la LD-01 (LD01:L5-L29), con su parte de la guía 6
    ('ZU-T', ['Usuario']), ('ZI-T', ['Interfaz conversacional']), ('ZO-T', ['Orquestador del turno']),
    ('MEC-T', ['Mecanismos']), ('ZDAT-T', ['Datos y conocimiento']), ('ZRES-T', ['Respuesta']),
    ('PRV-T', ['Proveedores de IA']), ('ZGOB-T', ['Gobierno transversal']),
    ('CONS', ['Consola', 'V2', 'tabla de estados']), ('ANIL', ['Anillos', 'contesta', 'deriva', 'rechaza']),
    ('HERR', ['Caso de uso de la guía 1 como herramienta', 'escribir pide aprobación']),
    ('REDAC', ['Redacción']), ('ICHAT', ['IChatClient', 'un contrato, tres adaptadores']),
    ('SABE', ['dato consultado', 'contexto fijo', 'prefijo', 'RAG con citas', 'Una cifra va por un caso de uso']),
    ('LLAM', ['la llamada sale del puerto por el adaptador']),   # H2 de la revisión: la llamada en ejecución
    ('BAT', ['Batería firmada', 'prueba sin modelo en cada build', 'k de M']),
    ('RIES', ['Ficha de riesgo', 'inyección', 'agencia excesiva', 'ADR']),
    ('DELTA', ['Tabla de delta', 'asistente de inspección']),
    # lo que se ve primero: el puerto en Application, entre el dominio y los adaptadores
    ('CAP-T', ['La aplicación de la guía 1, en capas']), ('DOM', ['Domain']), ('APP', ['Application']),
    ('INF', ['Infrastructure / AI']), ('PUERTO', ['Puerto propio en Application']),
    # la pregunta que abre el recorrido, la leyenda y el rótulo
    ('ZR-TIT', ['El recorrido: diez preguntas']), ('Z0-LEE', ['Cómo se lee']),
    ('LEY', ['Leyenda', 'zonas de la LD-01', 'la pregunta n del recorrido', 'el turno, en ejecución', 'dependencia al compilar, hacia adentro']),
    ('SIG', ['Siglas', 'IA inteligencia artificial', 'ADR registro de decisión de arquitectura', 'RAG', 'V2', 'k de M']),
    ('ROT', ['LG-06 · borrador para la revisión de quien pidió · 2026-12-08', 'A3 apaisado', 'LG-06.def.json']),
]
# El turno de punta a punta (inspector → consola → anillos → caso de uso o redacción → respuesta),
# la dependencia hacia adentro y lo que sabe el modelo.
CONEXIONES = ['TA1', 'TA2', 'TA3', 'TA4', 'TA5', 'TR', 'TL', 'D1', 'D2', 'K1']
NUMEROS = {'P1-N': 1, 'P2-N': 2, 'P3-N': 3, 'P4-N': 4, 'P5-N': 5, 'P6-N': 6, 'P7-N': 7, 'P8-N': 8, 'P9-N': 9,
           'P10-N': 10, 'PUERTO': 2, 'ANIL': 3, 'CONS': 4, 'ICHAT': 5, 'SABE': 6, 'HERR': 7, 'BAT': 8, 'RIES': 9,
           'DELTA': 10}
# Lo privado no se escribe acá (el archivo irá a un repo público): la lista de
# términos prohibidos llega por la variable LG06_PRIVADOS, separada por comas.
# Siempre se buscan direcciones IP, rutas de máquina y URL.
PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG06_PRIVADOS', '').split(',') if t.strip()]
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
    L = lg06.maquetar()
    fallas = {k: [] for k in ('inventario', 'texto', 'superposicion', 'conexiones', 'contraste', 'tamano',
                              'linea-sobre-texto', 'sobre-sin-texto', 'puertos', 'decoraciones', 'numeros', 'privado')}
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
    lg06.Dibujo(L).svg()
    for nid, r in L.decos:
        for t in L.textos:
            if t['nodo'] == nid and not t.get('deco') and inter(r, caja_real(t)):
                fallas['decoraciones'].append('%s: la decoración %s cruza «%s»' % (
                    nid, tuple(round(v) for v in r), ''.join(s for s, _ in t['seg'])[:40]))
    # números: el círculo de cada parte repite el de su pregunta del recorrido
    for nid, k in NUMEROS.items():
        n = L.ids.get(nid)
        if n is None:
            fallas['numeros'].append('%s: no está' % nid)
            continue
        v = n.get('numero', (n.get('texto') or [''])[0])
        if str(v) != str(k):
            fallas['numeros'].append('%s: lleva %s y debería llevar %s' % (nid, v, k))
    # privado
    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()
    for p in PROHIBIDO:
        if p in todo:
            fallas['privado'].append('aparece «%s»' % p)
    for p in PATRONES:
        for m in re.findall(p, todo):
            fallas['privado'].append('patrón %s: «%s»' % (p, m.strip()))

    total = 0
    print('LG-06 · verificación: %d formas, %d renglones, %d trazos, %d elementos de inventario' % (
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
