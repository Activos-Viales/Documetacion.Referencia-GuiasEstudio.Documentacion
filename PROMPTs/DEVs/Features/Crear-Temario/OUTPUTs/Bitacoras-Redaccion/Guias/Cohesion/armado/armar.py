#!/usr/bin/env python3
"""Armado de RG/Guias/ (carta 037 §3.5 y decisiones 5 a 8; despacho de la fase 1163).

Lee los capítulos de BR/Guias/<pieza>/, ya cohesionados, y escribe en RG/:
- Guias/<nn>-<Nombre>/<Nombre>.md: frontmatter, título, lámina, índice y
  capítulos en el orden de lectura (despacho §2, que sigue la §2 de cada trazado).
  La guía 1 va en cuatro documentos, uno por núcleo, y un índice común (PL §3).
- La lámina de cada guía (PNG, SVG y la definición sin metadatos de bitácora) y su
  generador en tools/laminas/ (lo hace laminas_rg.py, que este script NO llama: se
  corre aparte, después de armar.py).
- Las plantillas, el anexo de mapeos de la guía 1, el marco (01-Marco-De-Referencia/)
  y las piezas de la 1160 (02-Mapa-Conceptual/, 03-Metodos-Y-Marcos/, Anexos/),
  porque las remisiones de las guías llegan a ellos (despacho 1160, «la 1163 los
  lleva a RG/»).
- 00-Temario/ desde ART 2.1.3 (decisión 7): temario.py, que también se corre aparte,
  después de laminas_rg.py (la tabla de anclas de este script lee el temario previo).

La limpieza: quita los comentarios fuera de los bloques de código (y con ellos el
«<!-- etapa 6 -->»); las marcas <!--Blazor:… quedan. Mide la pérdida por capítulo.
Las remisiones: con la tabla id -> documento hecha de los <a id>, reescribe toda
remisión «](#id)» cuyo destino quedó en otro documento. La que no resuelve se lista.
Las revisiones: «revisión `h`» pasa a la última revisión de la carpeta del ejemplo
cuya ruta lo precede en el renglón (git -C RG log -1 --format=%h -- <carpeta>); el
renglón que una excepción D10 de V5 (verificar/V5_hashes.py, EXC_D10) conserva no se toca.

Uso:  python3 armar.py [--seco]     (--seco: mide y lista, no escribe)
Escribe el informe de máquina en armado/salida/armado.json.
"""
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import (AQUI, BR, GUIAS, DESPACHO, RG, LAM, segmentos, en_prosa, sin_comentarios,  # noqa: E402
                   prosa, anclas)

SALIDA = os.path.join(AQUI, 'salida')
HOY = '2026-12-10'
# D70: la publicación 0.2.0 fija version y last_review sólo en los documentos que cambia
# (git diff origin/main). Los encabezados que se arman desde TR §7 (guías 1 y 7: HOY es común
# y la guía 1 comparte un trazado entre sus documentos) los toman de acá; la guía 6, de su
# 00-Frontmatter.md.
PUBLICADOS = {
    'Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-1-Clean-Y-Arranque.md': ('0.7.0', '2026-12-21'),  # D110: T-N1.7.4 y la Plantilla-ADR, temario 2.5 (antes 0.1.0)
    'Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean.md': ('0.7.0', '2026-12-21'),  # D110: traces con T-N1.7.4, temario 2.5; D115: instala la HC-01E (antes 0.6.0)
    'Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md': ('0.6.0', '2026-12-21'),  # D115: cita de la HC-01E (antes 0.2.0)
    'Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-3-API.md': ('0.4.0', '2026-12-20'),  # PRE-24: versión 0.4.0
    'Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-4-Panel.md': ('0.6.0', '2026-12-21'),  # D109 y D110: T-N4.1.3, temario 2.4 (antes 0.4.0)
    'Guias/07-Aplicaciones-Moviles-UICascaron/Aplicaciones-Moviles-UICascaron.md': ('0.4.0', '2026-12-20'),  # D99: 0.3.0; PRE-24: 0.4.0
    'Guias/Complemento-Mapas-Y-GIS/Complemento-Mapas-Y-GIS.md': ('0.4.0', '2026-12-20'),  # PRE-24: versión 0.4.0
    'Guias/Complemento-CDD/Complemento-CDD.md': ('0.5.0', '2026-12-20'),  # D108 y D110: temario 2.3, versión 0.5.0
    'Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md': ('0.5.0', '2026-12-20'),  # D113: la variante pasa a «SDD ágil»
}

# pieza de BR -> (carpeta de RG, nombre del documento, láminas [principal, complementarias],
#                 la lámina ya se muestra en el capítulo «Cómo leer», destino de las plantillas)
PIEZAS = {
    '01-Arquitectura-NET-Clean': ('01-Arquitectura-NET-Clean', 'Arquitectura-NET-Clean',
                                  ['LG-01-Arquitectura-NET-Clean', 'LG-01E-Mapeos-EF-Core',
                                   'HC-01E-Fuera-De-Las-Tablas'], False, '.'),
    '02-Pruebas': ('02-Pruebas', 'Pruebas', ['LG-02-Pruebas'], False, '.'),
    '03-Desarrollo-Tradicional': ('03-Desarrollo-Tradicional', 'Desarrollo-Tradicional',
                                  ['LG-03-Desarrollo-Tradicional'], True, '.'),
    '04-Agentes': ('04-Agentes', 'Agentes', ['LG-04-Agentes'], False, '.'),
    '05-Desarrollo-Con-SDD': ('05-Desarrollo-Con-SDD', 'Desarrollo-Con-SDD',
                              ['LG-05E-SDD-Estandar', 'LG-05-Desarrollo-Con-SDD'], False, '.'),
    '06-Capa-IA': ('06-Capa-IA', 'Capa-IA', ['LG-06-Capa-IA'], True, '.'),
    '07-Aplicaciones-Moviles-UICascaron': ('07-Aplicaciones-Moviles-UICascaron', 'Aplicaciones-Moviles-UICascaron',
                                           ['LG-07-Aplicaciones-Moviles-UICascaron'], False, '.'),
    '08-SDD-En-Equipo': ('08-SDD-En-Equipo', 'SDD-En-Equipo', ['LG-08-SDD-En-Equipo'], False, 'Plantillas'),
    'Complemento-Entorno': ('Complemento-Entorno-Contenedores-Git-CI', 'Complemento-Entorno-Contenedores-Git-CI',
                            ['LG-ENT-Entorno'], False, '.'),
    'Complemento-Mapas-Y-GIS': ('Complemento-Mapas-Y-GIS', 'Complemento-Mapas-Y-GIS', ['LG-MAP-Mapas-Y-GIS'],
                                False, '.'),
    # D108: complemento opcional, núcleo N15; sin lámina propia (cita LG-05E y LG-05 de la guía 5 en su texto)
    'Complemento-CDD': ('Complemento-CDD', 'Complemento-CDD', [], False, '.'),
}
# capítulos que se suman después del despacho de la 1163 (su §2 sólo trae la parte 1 de la guía 7):
# la parte 2 de la guía 7 (folio 003, §2), escrita sobre UICascaron v0.5.3 (D101).
AGREGADOS = {
    '07-Aplicaciones-Moviles-UICascaron': ['U-N13.8'],
    # D111 (temario 2.5): el traspaso, capítulo 9 de la guía 3, después de G3-Pruebas
    '03-Desarrollo-Tradicional': ['U-N7.8'],
    # el complemento de CDD (D108, temario 2.3) no está en el despacho de la 1163: entra entero por acá
    'Complemento-CDD': ['U-N15.1', 'U-N15.2', 'U-N15.3'],
}
# imágenes de lámina que los capítulos nombran con otro nombre
ALIAS_IMG = {'Lamina-Capa-IA.png': 'LG-06-pantalla.png', 'Lamina-Workflow.png': 'LG-03-pantalla.png'}
# la guía 1, en cuatro documentos (PL §3; TR-G1 §2, sus tres partes, con la 3 partida en N3 y N4)
G1_PARTES = [
    ('N1', 'Arquitectura-NET-Clean-1-Clean-Y-Arranque', 'Parte 1 · Clean y el arranque'),
    ('N2', 'Arquitectura-NET-Clean-2-Persistencia-EF-Core', 'Parte 2 · Persistencia con EF Core'),
    ('N3', 'Arquitectura-NET-Clean-3-API', 'Parte 3 · La API'),
    ('N4', 'Arquitectura-NET-Clean-4-Panel', 'Parte 4 · El panel'),
]
# piezas de la 1160 y marco: origen en BR -> destino en RG
OTRAS = [
    ('01-Marco-De-Referencia/Marco-De-Referencia.md', '01-Marco-De-Referencia/Marco-De-Referencia.md'),
    ('01-Marco-De-Referencia/Caso-De-Estudio.md', '01-Marco-De-Referencia/Caso-De-Estudio.md'),
    ('Piezas/02-Mapa-Conceptual/README.md', '02-Mapa-Conceptual/README.md'),
    ('Piezas/02-Mapa-Conceptual/Mapa-Simple.md', '02-Mapa-Conceptual/Mapa-Simple.md'),
    ('Piezas/02-Mapa-Conceptual/Rutas-De-Lectura.md', '02-Mapa-Conceptual/Rutas-De-Lectura.md'),
    ('Piezas/02-Mapa-Conceptual/Preguntas-De-Consulta.md', '02-Mapa-Conceptual/Preguntas-De-Consulta.md'),
    ('Piezas/02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md', '02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md'),
    ('Piezas/03-Metodos-Y-Marcos/README.md', '03-Metodos-Y-Marcos/README.md'),
    ('Piezas/Anexos/Glosario.md', 'Anexos/Glosario.md'),
    ('Piezas/Anexos/Listas-De-Verificacion/README.md', 'Anexos/Listas-De-Verificacion/README.md'),
    ('Piezas/Anexos/Listas-De-Verificacion/Guia-2-Pruebas.md', 'Anexos/Listas-De-Verificacion/Guia-2-Pruebas.md'),
    ('Piezas/Anexos/Listas-De-Verificacion/Guia-5-SDD.md', 'Anexos/Listas-De-Verificacion/Guia-5-SDD.md'),
]

REG = {'piezas': {}, 'otras': {}, 'no_resuelven': [], 'ambiguas': [], 'revisiones': {}, 'plantillas': {},
       'frontmatter_armado': [], 'perdida': {}, 'imagenes': [], 'duplicadas': []}


# ---------------------------------------------------------------------------
# El orden de lectura (despacho §2) y los bloques de la guía 1 (TR-G1 §2)

def orden_del_despacho():
    t = open(DESPACHO, encoding='utf-8').read()
    sec = t.split('## 2. Los lectores', 1)[1].split('## 3.', 1)[0]
    orden = {}
    for ln in sec.splitlines():
        m = re.match(r'\| `([^`]+)` \| \d+ de \d+ \| ([^|]+) \| [\d.]+ \|$', ln)
        if m:
            orden.setdefault(m.group(1), []).extend(x.strip() for x in m.group(2).split(','))
    # los agregados van acá para que todos los que leen el orden (prueba_identidad.py) lo vean igual
    for pieza, extra in AGREGADOS.items():
        orden.setdefault(pieza, []).extend(c for c in extra if c not in orden.get(pieza, []))
    return orden


def bloques_g1():
    """[(unidad, n.º de bloque)] en el orden de TR-G1 §2; la 2.ª aparición es el 2.º bloque."""
    t = open(os.path.join(GUIAS, '01-Arquitectura-NET-Clean', 'Trazado.md'), encoding='utf-8').read()
    sec = t.split('## 2. El índice de la guía', 1)[1].split('## 3.', 1)[0]
    vistos, out = {}, []
    for ln in sec.splitlines():
        m = re.match(r'\d+\. \*\*(U-N\d+\.\d+) ', ln)
        if m:
            u = m.group(1)
            out.append((u, vistos.get(u, 0)))
            vistos[u] = vistos.get(u, 0) + 1
    return out


SEGUNDO = re.compile(r'^<a id="u-n\d+-\d+-(cierre|continuacion)"></a>$', re.M)


def partir(texto):
    """Un capítulo partido (PL §11.1) va en un archivo con dos bloques: los separa."""
    pos = [m.start() for m in SEGUNDO.finditer(texto) if m.start() in _inicios_prosa(texto)]
    if not pos:
        return [texto]
    return [texto[:pos[0]].rstrip('\n') + '\n', texto[pos[0]:]]


def _inicios_prosa(texto):
    ok, off = set(), 0
    for code, s in segmentos(texto):
        if not code:
            for m in SEGUNDO.finditer(s):
                ok.add(off + m.start())
        off += len(s)
    return ok


# ---------------------------------------------------------------------------
# Frontmatter

def frontmatter_de(pieza):
    ruta = os.path.join(GUIAS, pieza, '00-Frontmatter.md')
    if os.path.exists(ruta):
        t = open(ruta, encoding='utf-8').read().strip()
        m = re.match(r'^---\n(.*?)\n---', t, re.S)
        return (m.group(1) if m else t), '00-Frontmatter.md'
    return None, None


def yaml_del_trazado(pieza):
    t = open(os.path.join(GUIAS, pieza, 'Trazado.md'), encoding='utf-8').read()
    sec = t.split('## 7.', 1)[1]
    m = re.search(r'```yaml\n(.*?)```', sec, re.S)
    y = m.group(1).strip()
    y = '\n'.join(l for l in y.splitlines() if l.strip() != '---')
    return y


def _sin_comentario_yaml(l):
    i = l.find(' #')
    while i >= 0:
        antes = l[:i]
        if antes.count('"') % 2 == 0 and antes.count("'") % 2 == 0:
            return antes.rstrip()
        i = l.find(' #', i + 1)
    return l


def ids_de(textos):
    """U-, T-, H- y EJ- del contenido (encabezados y líneas «Ejemplos:»). Las fichas de hueco
    (H-1, «### H-1 …») van a traces (D7 y D22)."""
    us, ts, hs, ejs = [], [], [], []
    for t in textos:
        p = prosa(t)
        for m in re.finditer(r'^## (U-N\d+\.\d+)\b', p, re.M):
            if m.group(1) not in us:
                us.append(m.group(1))
        for m in re.finditer(r'^### (T-N\d+\.\d+\.\d+)\b', p, re.M):
            if m.group(1) not in ts:
                ts.append(m.group(1))
        for m in re.finditer(r'^#{2,3} (H-\d+)\b', p, re.M):
            if m.group(1) not in hs:
                hs.append(m.group(1))
        for ln in re.findall(r'^(?:Marca PPS:.*?)?Ejemplos?:.*$|^.*· Ejemplos?:.*$', p, re.M):
            for e in re.findall(r'\bEJ-N\d+\.(?:\d+|I)\b', ln):
                if e not in ejs:
                    ejs.append(e)
    return us, ts, hs, ejs


def sdk_capturado(carpeta_ej):
    """Los entornos que dicen las SALIDA.md de la carpeta de ejemplos (sólo lo capturado)."""
    pats = [('SDK', r'\bSDK (\d+\.\d+\.\d{3})\b'), ('Python', r'\bPython (3\.\d+\.\d+)\b'),
            ('Node.js', r'\bNode(?:\.js)? v?(\d+\.\d+\.\d+)\b'), ('PostgreSQL', r'\bPostgreSQL (1[2-9]\.\d+)\b'),
            ('PostGIS', r'\bPostGIS (\d+\.\d+\.\d+)\b'), ('Playwright', r'\bPlaywright (\d+\.\d+\.\d+)\b'),
            ('servidor Ollama local', r'\bOllama local (\d+\.\d+\.\d+)\b'), ('modelo', r'\b(qwen[\d.]+:\d+b)\b'),
            ('Android', r'\bAndroid (\d{2})\b'), ('WebView', r'\bWebView (\d{2,3})\b')]
    cuenta = {}
    for raiz, _, archivos in os.walk(carpeta_ej):
        for a in archivos:
            if a.startswith('SALIDA') and a.endswith('.md'):
                t = open(os.path.join(raiz, a), encoding='utf-8', errors='replace').read()
                for nom, p in pats:
                    for v in re.findall(p, t):
                        cuenta[(nom, v)] = cuenta.get((nom, v), 0) + 1
    partes = []
    for nom, _ in pats:
        vs = sorted([(n, v) for (k, v), n in cuenta.items() if k == nom], reverse=True)
        if vs:
            partes.append('%s %s' % (nom, ', '.join(v for _, v in vs)))
    return '; '.join(partes), cuenta


def armar_frontmatter(pieza, textos, carpeta_ej, extra=None):
    """Frontmatter desde TR §7 (decisión 5: guías 1 y 4; la 7, hasta la 1180), con
    traces de los ids del contenido y sdk_validado de las SALIDA.md."""
    y = yaml_del_trazado(pieza)
    us, ts, hs, ejs = ids_de(textos)
    sdk, cuenta = sdk_capturado(carpeta_ej)
    lineas, saltar = [], False
    for l in y.splitlines():
        if saltar:
            if re.match(r'^[a-z_]+:', l):
                saltar = False
            else:
                continue
        l = _sin_comentario_yaml(l)
        if l.startswith('owner:'):
            l = 'owner: "<responsable del repo de guías>"'
        elif l.startswith('last_review:'):
            l = 'last_review: %s' % HOY
        elif l.startswith('sdk_validado:'):
            l = 'sdk_validado: "%s"' % (sdk or 'sin salida capturada')
        elif l.startswith('traces:'):
            l = 'traces: [%s]' % ', '.join(us + ts + hs + ejs)
            saltar = True
        lineas.append(l)
    for k, v in (extra or {}).items():
        lineas = [('%s: %s' % (k, v)) if re.match(r'^%s:' % k, x) else x for x in lineas]
    REG['frontmatter_armado'].append({'pieza': pieza, 'sdk': sdk, 'cuenta_sdk': {'%s %s' % k: n for k, n in cuenta.items()},
                                      'u': len(us), 't': len(ts), 'h': hs, 'ej': len(ejs)})
    return '\n'.join(lineas)


def titulo_de(yaml):
    m = re.search(r'^title:\s*"?(.*?)"?\s*$', yaml, re.M)
    return m.group(1) if m else ''


# ---------------------------------------------------------------------------
# La lámina en el documento

def leeme_que_es(carpeta):
    """El primer párrafo de «Qué es» del LEEME, sin las oraciones de bitácora."""
    sys.path.insert(0, AQUI)
    import v1patrones
    import v2lista
    t = open(os.path.join(LAM, carpeta, 'LEEME.md'), encoding='utf-8').read()
    m = re.search(r'^## (?:\d\. )?Qué es\n+(.+?)\n\n', t, re.M | re.S) or \
        re.search(r'^\*\*Qué es\.\*\* (.+?)\n\n', t, re.M | re.S)
    if not m:
        return ''
    par = m.group(1).strip()
    jerga = re.compile(r'carta|fase \d|versión \d|\b\d\.\d\b|`[^`]*/[^`]*`|LEEME|trazado|Trazado|EXP2|BR/|'
                       r'quien pidió|presidencia|pedido de|aprob', re.I)
    oraciones = re.split(r'(?<=[.!?»])\s+(?=[A-ZÁÉÍÓÚÑ¿«*])', par)
    buenas = [o for o in oraciones if not jerga.search(o) and not v1patrones.hallar(o) and not v2lista.contar(o)]
    return ' '.join(buenas)


def seccion_lamina(rg_dir, laminas, ya_en_como_leer):
    """«La lámina» va primero (PLAN §5.2): imagen, explicación y la fuente al lado."""
    if ya_en_como_leer or not laminas:   # sin lámina propia (Complemento-CDD): no hay sección
        return ''
    out = ['<a id="lamina"></a>', '## La lámina de la guía', '']
    for i, c in enumerate(laminas):
        lid = c.split('-')[0] + '-' + c.split('-')[1]
        if c.startswith('LG-05E'):
            lid = 'LG-05E'
        expl = leeme_que_es(c)
        if lid == 'LG-05':
            # decisión 6 (D113, nombre): en RG/ su rótulo dice «Variante: SDD ágil», con su origen público
            # y la línea de por qué se llama así;
            # la frase de la variante es la del guion de la Presentación 001 (ya en RG/)
            expl = ('Variante: SDD ágil (origen público: Lab-Documentos). Se llama así porque los agentes que '
                    'intervienen trabajan con métodos ágiles (Scrum, backlog y sprints), aunque el flujo arma la '
                    'especificación entera antes de codificar; no quiere decir que Spec Kit no sea ágil. '
                    'Es la segunda lámina de la serie de '
                    'contraste: el mismo descenso del producto, pero cada porción se ejecuta con SDD.')
        if i == 0:
            out += ['![%s](%s-pantalla.png)' % (lid, lid), '']
        else:
            out += ['**Lámina complementaria, %s.** ![%s](%s-pantalla.png)' % (lid, lid, lid), '']
        if expl:
            out += [expl, '']
        out += ['Archivos: [%s-pantalla.png](%s-pantalla.png) (pantalla), [%s.png](%s.png) (impresión), '
                '[%s.svg](%s.svg) y su definición, [%s.def.json](%s.def.json). Toda corrección va en la '
                'definición; el generador está en [`tools/laminas/`](../../tools/laminas/).'
                % (lid, lid, lid, lid, lid, lid, lid, lid), '']
    return '\n'.join(out)


# ---------------------------------------------------------------------------
# Índice

def indice(cuerpo):
    p = ''.join(s for code, s in segmentos(cuerpo) if not code)   # prosa con su código en línea
    items = []
    for m in re.finditer(r'<a id="([^"]+)"></a>\n(#{2,3}) (.+)', p):
        aid, niv, tit = m.groups()
        if aid == 'lamina':
            continue
        if niv == '##':
            items.append('- [%s](#%s)' % (tit.strip(), aid))
        elif re.match(r'(T-N|H-)', tit):
            items.append('  - [%s](#%s)' % (tit.strip(), aid))
    return '<a id="indice"></a>\n## Índice\n\n' + '\n'.join(items) + '\n'


# ---------------------------------------------------------------------------
# Remisiones, imágenes y revisiones

def relativa(desde, hasta):
    return os.path.relpath(hasta, os.path.dirname(desde)).replace(os.sep, '/')


def tabla_de_anclas(docs):
    """docs: {ruta RG relativa: texto}. -> {id: [rutas]}"""
    tabla = {}
    for ruta, t in docs.items():
        for a in anclas(t):
            tabla.setdefault(a, []).append(ruta)
    return tabla


ENL = re.compile(r'\]\(#([^)\s]+)\)')


def slug(titulo):
    """El ancla automática de GitHub para un encabezado (minúsculas, sin puntuación,
    espacios a guiones). Vale sólo dentro del mismo documento; SIN VERIFICAR en la vista
    del repo hasta la 1165 (decisión 8)."""
    s = re.sub(r'<[^>]+>', '', titulo).strip().lower()
    s = re.sub(r'[^\w\- ]', '', s)
    return s.replace(' ', '-')


def reescribir(ruta, texto, tabla, dueno):
    propias = set(anclas(texto)) | {slug(h) for h in re.findall(r'^#{1,6} (.+)$', prosa(texto), re.M)}

    def f(s):
        def rep(m):
            aid = m.group(1)
            if aid in propias:
                return m.group(0)
            destinos = [d for d in tabla.get(aid, []) if d != ruta]
            if not destinos:
                REG['no_resuelven'].append({'doc': ruta, 'ancla': aid})
                return m.group(0)
            if len(set(destinos)) > 1:
                elegido = dueno.get(aid)
                if elegido not in destinos:
                    REG['ambiguas'].append({'doc': ruta, 'ancla': aid, 'destinos': sorted(set(destinos))})
                    elegido = sorted(set(destinos))[0]
            else:
                elegido = destinos[0]
            return '](%s#%s)' % (relativa(ruta, elegido), aid)
        s = ENL.sub(rep, s)
        for viejo, nuevo in ALIAS_IMG.items():
            s = s.replace('](%s)' % viejo, '](%s)' % nuevo)
        return s
    return en_prosa(texto, f)


_HASH_CACHE = {}


def ultima_revision(carpeta):
    if carpeta not in _HASH_CACHE:
        r = subprocess.run(['git', '-C', RG, 'log', '-1', '--format=%h', '--', carpeta], capture_output=True, text=True)
        _HASH_CACHE[carpeta] = r.stdout.strip()
    return _HASH_CACHE[carpeta]


_COMMIT = {}


def es_commit_rg(h):
    if h not in _COMMIT:
        _COMMIT[h] = subprocess.run(['git', '-C', RG, 'cat-file', '-e', h + '^{commit}'],
                                    capture_output=True).returncode == 0
    return _COMMIT[h]


RUTA_RG = re.compile(r'(?:\.\./)*((?:Ejemplos|Integracion)/[^\s`)\]>"\']+)')
REV = re.compile(r'revisión `([0-9a-f]{7,12})`')


def carpeta_de_ejemplo(ruta):
    partes = ruta.strip('/').split('/')
    for i, p in enumerate(partes):
        if p.startswith(('EJ-', 'ID-', 'PdC-')):
            return '/'.join(partes[:i + 1])
    if partes[0] == 'Integracion' and len(partes) > 1:
        return '/'.join(partes[:2])
    return None


def _exc_d10():
    """Las excepciones de D10 (R11) de V5: (documento de RG, revisión, trozo literal, origen en BR)."""
    sys.path.insert(0, os.path.join(AQUI, 'verificar'))
    try:
        from V5_hashes import EXC_D10
    finally:
        sys.path.pop(0)
    return EXC_D10


EXC_D10 = _exc_d10()


def _carpetas(tramo):
    cs = [carpeta_de_ejemplo(m.group(1)) for m in RUTA_RG.finditer(tramo)]
    return [c for c in cs if c and os.path.exists(os.path.join(RG, c))]


def ultima_de_varias(carpetas):
    """La última revisión entre varias carpetas: la más nueva que toca alguna de ellas."""
    if len(set(carpetas)) == 1:
        return ultima_revision(carpetas[0])
    r = subprocess.run(['git', '-C', RG, 'log', '-1', '--format=%h', '--'] + sorted(set(carpetas)),
                       capture_output=True, text=True)
    return r.stdout.strip()


def revisiones(doc, texto):
    """«revisión `h`» -> la última revisión de la carpeta del ejemplo a la que se refiere.

    La carpeta es la ruta que precede al hash en el renglón (desde el hash anterior; si no hay, la
    última antes; si tampoco, la primera después). «revisión `h`: `A/`, `B/`» toma las rutas que
    siguen, hasta el «;» o el hash siguiente, y la revisión más nueva entre ellas.
    El renglón que conserva una revisión vieja por D10 (R11) no se toca: la excepción de V5
    (V5_hashes.EXC_D10) da el documento, la revisión y un trozo literal del renglón."""
    out = []
    for ln in texto.splitlines(keepends=True):
        if 'revisión `' not in ln:
            out.append(ln)
            continue
        exc = [e for e in EXC_D10 if e[0] == doc and e[2] in ln]
        if exc:
            for e in exc:
                REG['revisiones'].setdefault('d10', []).append({'doc': doc, 'hash': e[1], 'origen': e[3]})
            out.append(ln)
            continue
        ms = list(REV.finditer(ln))
        nuevo_ln, ult = [], 0
        for i, m in enumerate(ms):
            h = m.group(1)
            nuevo_ln.append(ln[ult:m.start()])
            ult = m.end()
            if not es_commit_rg(h):
                nuevo_ln.append(m.group(0))          # otro repositorio (Lab-Documentos, Spec Kit…)
                continue
            sig = ms[i + 1].start() if i + 1 < len(ms) else len(ln)
            despues = ln[m.end():sig]
            if re.match(r'\s*:', despues):
                cs = _carpetas(re.split(r';', despues, maxsplit=1)[0])
            else:
                prev = ms[i - 1].end() if i else 0
                cs = _carpetas(ln[prev:m.start()])[-1:] or _carpetas(ln[:m.start()])[-1:] or _carpetas(despues)[:1]
            if not cs:
                REG['revisiones'].setdefault('sin_ruta', []).append({'doc': doc, 'hash': h})
                nuevo_ln.append(m.group(0))
                continue
            nuevo = ultima_de_varias(cs)
            k = '%s -> %s (%s)' % (h, nuevo, ', '.join(cs))
            REG['revisiones'][k] = REG['revisiones'].get(k, 0) + 1
            nuevo_ln.append('revisión `%s`' % nuevo if nuevo else m.group(0))
        nuevo_ln.append(ln[ult:])
        out.append(''.join(nuevo_ln))
    return ''.join(out)


# ---------------------------------------------------------------------------

def leer(ruta):
    return open(ruta, encoding='utf-8').read()


def limpiar(nombre, texto):
    limpio, quitado = sin_comentarios(texto)
    visible_antes = len(texto) - quitado
    REG['perdida'][nombre] = {'antes': len(texto), 'comentarios': quitado, 'despues': len(limpio),
                              'perdida_total_pct': round(100.0 * (len(texto) - len(limpio)) / max(1, len(texto)), 2),
                              'perdida_visible': visible_antes - len(limpio)}
    return limpio


def main(args):
    seco = '--seco' in args
    orden = orden_del_despacho()
    docs = {}            # ruta RG relativa -> texto (sin frontmatter todavía)
    meta = {}            # ruta -> (yaml, título)
    copias = []          # (origen, destino RG relativo)

    for pieza, (rg_dir, nombre, laminas, en_como_leer, dest_pl) in PIEZAS.items():
        caps = orden.get(pieza)
        if not caps:
            print('BLOQUEO: el despacho no da el orden de %s' % pieza)
            return 1
        base = os.path.join(GUIAS, pieza)
        archivos = {}
        for c in caps:
            ruta = os.path.join(base, c + '.md')
            if not os.path.exists(ruta):
                print('BLOQUEO: falta %s/%s.md' % (pieza, c))
                return 1
            archivos[c] = limpiar('%s/%s' % (pieza, c), leer(ruta))
        carpeta_ej = {'01': '01-Clean', '02': '02-Pruebas', '03': '03-Tradicional', '04': '04-Agentes',
                      '05': '05-SDD', '06': '06-Capa-IA', '07': '07-Movil', '08': '08-SDD-En-Equipo'}.get(
            pieza[:2], 'Complementos')
        carpeta_ej = os.path.join(RG, 'Ejemplos', carpeta_ej)
        rg_base = 'Guias/%s' % rg_dir
        REG['piezas'][pieza] = {'rg': rg_base, 'capitulos': caps}

        if pieza == '01-Arquitectura-NET-Clean':
            anexo = archivos.pop('Anexo-Mapeos')
            h1 = archivos.pop('H-1')
            bloques = {}
            for c, t in archivos.items():
                for i, b in enumerate(partir(t)):
                    bloques[(c, i)] = b
            seq = bloques_g1()
            usados = set(seq)
            sobran = [k for k in bloques if k not in usados]
            if sobran or any(k not in bloques for k in seq):
                print('BLOQUEO: los bloques de la guía 1 no coinciden con TR-G1 §2: %s' % sobran)
                return 1
            yaml_g, fuente = frontmatter_de(pieza)
            if not yaml_g:
                yaml_g = armar_frontmatter(pieza, list(archivos.values()) + [h1], carpeta_ej)
            for n, (nuc, doc, rot) in enumerate(G1_PARTES, 1):
                partes = [bloques[k] for k in seq if k[0].startswith('U-' + nuc + '.')]
                if nuc == 'N4':
                    partes.append(h1)
                otros = ['Guias/%s/%s.md' % (rg_dir, d) for (_, d, _) in G1_PARTES if d != doc]
                y = armar_frontmatter(pieza, partes, carpeta_ej, {
                    'doc_id': 'guia-01-arquitectura-net-clean-parte-%d' % n,
                    'title': '"Guía 1 · Arquitectura .NET Clean · %s"' % rot,
                    'related': '[%s]' % ', '.join(['Guias/%s/%s.md' % (rg_dir, nombre)] + otros +
                                                   ['Ejemplos/01-Clean/']),
                    'nucleos': '[%s]' % nuc})
                ruta = '%s/%s.md' % (rg_base, doc)
                docs[ruta] = '\n\n'.join(p.strip('\n') for p in partes) + '\n'
                meta[ruta] = (y, 'Guía 1 · Arquitectura .NET Clean · %s' % rot, None)
            # el índice común, con el frontmatter de la guía entera
            ruta = '%s/%s.md' % (rg_base, nombre)
            lista = []
            for (nuc, doc, rot) in G1_PARTES:
                lista.append('- [%s](%s.md)' % (rot, doc))
            lista.append('- [Anexo · Mapeos de EF Core](Anexo-Mapeos-EF-Core.md)')
            docs[ruta] = ('<a id="partes"></a>\n## Los cuatro documentos\n\n'
                          'La guía 1 se lee en cuatro documentos, uno por núcleo, en este orden:\n\n' +
                          '\n'.join(lista) + '\n')
            meta[ruta] = (yaml_g, titulo_de(yaml_g), laminas)
            docs['%s/Anexo-Mapeos-EF-Core.md' % rg_base] = anexo
            meta['%s/Anexo-Mapeos-EF-Core.md' % rg_base] = (None, None, None)
            if fuente is None:
                REG['piezas'][pieza]['frontmatter'] = 'armado desde TR §7 y las SALIDA.md (decisión 5)'
        else:
            yaml_g, fuente = frontmatter_de(pieza)
            if not yaml_g:
                yaml_g = armar_frontmatter(pieza, list(archivos.values()), carpeta_ej)
                REG['piezas'][pieza]['frontmatter'] = 'armado desde TR §7 y las SALIDA.md (decisión 5)'
            else:
                REG['piezas'][pieza]['frontmatter'] = fuente
            ruta = '%s/%s.md' % (rg_base, nombre)
            docs[ruta] = '\n\n'.join(archivos[c].strip('\n') for c in caps) + '\n'
            meta[ruta] = (yaml_g, titulo_de(yaml_g), (laminas, en_como_leer))
        # plantillas e imágenes
        pl = os.path.join(base, 'Plantillas')
        REG['plantillas'][pieza] = []
        if os.path.isdir(pl):
            for a in sorted(os.listdir(pl)):
                destino = '%s/%s' % (rg_base, a) if dest_pl == '.' else '%s/Plantillas/%s' % (rg_base, a)
                copias.append((os.path.join(pl, a), destino))
                REG['plantillas'][pieza].append(destino)
        if os.path.isdir(os.path.join(base, 'Images')):
            REG['imagenes'].append(pieza)
            for raiz, _, arch in os.walk(os.path.join(base, 'Images')):
                for a in arch:
                    o = os.path.join(raiz, a)
                    copias.append((o, '%s/Images/%s' % (rg_base, os.path.relpath(o, os.path.join(base, 'Images')))))

    for o, d in OTRAS:
        t = limpiar(o, leer(os.path.join(BR, o)))
        docs[d] = t
        meta[d] = (None, None, None)
        REG['otras'][o] = d

    # tabla de anclas: los documentos y el temario (00-Temario, si ya está armado)
    tabla = tabla_de_anclas(docs)
    temario = os.path.join(RG, '00-Temario', 'README.md')
    if os.path.exists(temario):
        for a in anclas(leer(temario)):
            tabla.setdefault(a, []).append('00-Temario/README.md')
    # dueño de un id repetido: el documento de la guía cuyo núcleo es el del id
    dueno = {}
    for aid, rutas in tabla.items():
        if len(set(rutas)) > 1:
            REG['duplicadas'].append({'ancla': aid, 'docs': sorted(set(rutas))})
            m = re.match(r'[tu]-n(\d+)-', aid)
            if m:
                n = int(m.group(1))
                cand = [r for r in rutas if r.startswith('Guias/') and _nucleo_de_doc(r, n)]
                if len(set(cand)) == 1:
                    dueno[aid] = cand[0]

    escritos = {}
    for ruta, cuerpo in docs.items():
        yaml, titulo, lam = meta[ruta]
        if yaml is not None and ruta in PUBLICADOS:
            ver, fecha = PUBLICADOS[ruta]
            yaml = re.sub(r'^version:.*$', 'version: %s' % ver, yaml, flags=re.M)
            yaml = re.sub(r'^last_review:.*$', 'last_review: %s' % fecha, yaml, flags=re.M)
        lam_sec = ''
        if lam:
            laminas, en_cl = lam if isinstance(lam, tuple) else (lam, False)
            lam_sec = seccion_lamina(os.path.dirname(ruta), laminas, en_cl)
        if yaml is not None:
            cuerpo_c = (lam_sec + '\n' if lam_sec else '') + cuerpo
            texto = '---\n%s\n---\n\n# %s\n\n%s\n%s' % (yaml, titulo, indice(cuerpo_c), cuerpo_c)
        else:
            texto = cuerpo
        texto = reescribir(ruta, texto, tabla, dueno)
        texto = revisiones(ruta, texto)
        escritos[ruta] = texto

    os.makedirs(SALIDA, exist_ok=True)
    resumen = {}
    for ruta, t in escritos.items():
        resumen[ruta] = {'caracteres': len(t), 'remisiones': len(ENL.findall(prosa(t))) +
                         len(re.findall(r'\]\([^)#]+\.md#', prosa(t)))}
    REG['documentos'] = resumen
    REG['copias'] = [d for _, d in copias]
    if not seco:
        for ruta, t in escritos.items():
            p = os.path.join(RG, ruta)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'w', encoding='utf-8').write(t)
        for o, d in copias:
            p = os.path.join(RG, d)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            shutil.copyfile(o, p)
    json.dump(REG, open(os.path.join(SALIDA, 'armado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('documentos: %d · copias: %d · remisiones sin destino: %d · ambiguas: %d · ids repetidos: %d' % (
        len(escritos), len(copias), len(REG['no_resuelven']), len(REG['ambiguas']), len(REG['duplicadas'])))
    print('revisiones cambiadas: %s; renglones conservados por D10: %s' % (
        sum(v for k, v in REG['revisiones'].items() if k not in ('sin_ruta', 'd10')),
        len(REG['revisiones'].get('d10', []))))
    return 0


def _nucleo_de_doc(ruta, n):
    m = {1: '01-', 2: '01-', 3: '01-', 4: '01-', 5: '02-', 6: 'Complemento-Entorno', 7: '03-', 8: '05-',
         9: 'Complemento-Mapas', 11: '04-', 12: '06-', 13: '07-', 14: '08-', 15: 'Complemento-CDD'}.get(n)
    if not m or not ruta.startswith('Guias/' + m):
        return False
    if n <= 4:
        return ruta.endswith('-%d-%s.md' % (n, {1: 'Clean-Y-Arranque', 2: 'Persistencia-EF-Core', 3: 'API',
                                                4: 'Panel'}[n]))
    return True


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
