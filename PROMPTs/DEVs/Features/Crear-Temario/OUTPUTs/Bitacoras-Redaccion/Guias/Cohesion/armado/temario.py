#!/usr/bin/env python3
"""00-Temario/ desde ART 2.1.3, con la limpieza de la regla 1 (carta 037, decisión 7).

ART es un documento de trabajo: casi todo su texto lleva anclas a fuentes internas,
rutas privadas y decisiones de la bitácora. Lo que se publica es su núcleo, que se
puede limpiar sin redactar: por guía, las tablas de cada unidad («Unidad | Foco ·
esc. | Objetivo | …») y de sus temas («Tema | Contenido: qué es · qué no es | Pregunta
identificadora | Marca PPS»), de ART §5. No van el encabezado, §0, §1, §3, §4 y §6 a
§12 (convenciones, fuentes, catálogo con rutas privadas, dictamen, control de cambios),
ni la prosa de §5 (propósito, metodología, ejemplos, orden), porque limpiarlas pide
redactar.

La limpieza sólo quita: anclas (`X:Lnnn`), siglas de fuentes en código (`ARQ`, `MS`…),
su «§n», las clases de evidencia ([E1], [F18]) y los paréntesis que quedan vacíos. Después
quita los restos de esa limpieza (D19): los números de renglón que quedaron sin su sigla
(«(, L790-L826)»), la puntuación suelta en los paréntesis («(, », «,; », «; )») y el «de :»
de una sigla quitada. Y reescribe, con cuenta esperada, las frases de la bitácora que la
limpieza no puede quitar sin redactar (D11 y D19): «quien pidió» pasa a «quien hizo el
pedido»; «la corrida de la mesa de escritura» y «la inferencia de la mesa» toman el texto de
la guía que enseña ese tema (Capa-IA, frontmatter; SDD-En-Equipo, U-N14.1). Cada
U- y T- de la primera columna enlaza a su sección en la guía (las rutas, revisadas: el
destino existe). Lo que queda con bitácora se cuenta y se lista (salida/temario.json).
Uso: python3 temario.py [--seco]     (después de armar.py: lee los <a id> de RG/Guias/)
"""
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import AQUI, ART, RG, anclas, en_prosa  # noqa: E402
import v1patrones  # noqa: E402
import v2lista  # noqa: E402

DESTINO = os.path.join(RG, '00-Temario', 'README.md')

LIMPIEZA = [
    (re.compile(r'\s*\[(?:[EF]\d+(?:[-–]\d+)?(?:, ?)?)+\]'), ''),                      # [E1], [E2, F18]
    (re.compile(r'`[A-Za-z0-9_.-]+:L\d+(?:[-–]L?\d+)?`(?:, ?L\d+(?:[-–]L?\d+)?)*'), ''),  # `ARQ:L2111`
    (re.compile(r'\b[A-Z][A-Za-z0-9-]*:L\d+(?:[-–]L?\d+)?'), ''),                       # PC:L255
    (re.compile(r'`[A-Z][A-Z0-9-]{0,12}`(?: §[\d.]+(?:[-–]§?[\d.]+)?| \d+(?:\.\d+)*(?=[);,.\s]))?'), ''),  # `ARQ` §7.6, `REF` 5
    (re.compile(r'\((?:\s|[;,.]|y|§[\d.]+)*\)'), ''),                                    # paréntesis vacíos
    (re.compile(r' {2,}'), ' '),
    (re.compile(r' ([,;.])(?=\s|$)'), r'\1'),
]


# D19: los restos de la limpieza. El número de renglón suelto es el ancla de una sigla ya
# quitada («`CDF` §3.1, L790-L826» → «, L790-L826»); no se toca dentro del código en línea.
ANCLA_SUELTA = re.compile(r'(?<![\w/.#:-])L\d+(?:[-–]L?\d+)?(?![\w])')
RESTOS = [
    (re.compile(r'\s+de\s*:(?=\s)'), ':'),                        # «Traducción de : el» → «Traducción: el»
    (re.compile(r'\(\s*[,;]+\s*'), '('),                           # «(, de EJ-N1.3)» → «(de EJ-N1.3)»
    (re.compile(r'\s*[,;]+\s*\)'), ')'),                           # «(alta del tramo, )» → «(alta del tramo)»
    (re.compile(r',\s*;'), ';'),                                    # «a 32 h,; versiones» → «a 32 h; versiones»
    (re.compile(r';\s*,'), ';'),                                    # «L436-L479;, L1883»
    (re.compile(r'\((?:\s|[;,.]|y|§[\d.]+|[-–])*\)'), ''),          # paréntesis que quedan vacíos
    (re.compile(r' {2,}'), ' '),
    (re.compile(r' ([,;.:])(?=\s|$)'), r'\1'),
]
RESTO_VISIBLE = re.compile(r' de :|\(\s*[,;]|[,;]\s*\)|,\s*;|;\s*,|\(\s*\)|\( \d|cohesión|escribió el cierre')
# D11 y D19: (texto de ART limpio, texto en RG, cuenta esperada). El reemplazo de la mesa es
# el texto de la guía que enseña el tema.
REESCRITURAS = [
    ('por decisión de quien pidió', 'por decisión de quien hizo el pedido', 1),            # T-N3.1.2 (D11)
    ('Lo pidió quien pidió:', 'Lo pidió quien hizo el pedido:', 1),                        # T-N11.3.4 (D11)
    ('Quien pidió nombró', 'Quien hizo el pedido nombró', 1),                              # T-N11.4.3 (D11)
    ('queda SIN VERIFICAR hasta la corrida de la mesa de escritura',                      # T-N12.x (D19)
     'queda SIN VERIFICAR: hace falta la clave propia de cada pasante', 1),               # Capa-IA, frontmatter
    ('que es inferencia de la mesa', 'que es una inferencia de esta guía', 1),             # T-N14.1.3 (D19)
    ('; la sección la escribió el cierre', '', 1),                                         # T-N2.9.4 (regla 1)
]
MESA = re.compile(r'\bla mesa de escritura\b|\binferencia de la mesa\b|\bde la mesa\b', re.I)


def sin_restos(s):
    """D19: quita lo que la limpieza deja a la vista, sólo en la prosa (no en el código en línea)."""
    def f(x):
        x = ANCLA_SUELTA.sub('', x)
        for _ in range(4):
            antes = x
            for r, n in RESTOS:
                x = r.sub(n, x)
            if x == antes:
                break
        return x
    return en_prosa(s, f)


MARCA = re.compile(r'AJ-\d|`(?:CT|BR|COH|EXP2|LAM|RG)/|\bcartas? \d|quien pidió|despacho|\bfolio|errata|ENM-|'
                   r'\bK-[A-Z0-9]|decidid[oa] por|decisión de|presidencia|\bfase \d|\bP-ENM|\bPP-\d|\bDEV\b|\bREV\b|'
                   r'Plan-De-Desarrollo|cohesión', re.I)
INTERIOR = re.compile(r'\(([^()]*)\)')


def sin_parentesis_de_bitacora(s):
    """Borra los paréntesis cuyo contenido es de bitácora, de adentro hacia afuera (los
    paréntesis limpios se marcan para dejar ver a los de afuera, y al final se restituyen)."""
    while True:
        m = INTERIOR.search(s)
        if not m:
            break
        if MARCA.search(m.group(1)):
            s = s[:m.start()].rstrip(' ') + s[m.end():]
        else:
            s = s[:m.start()] + '\u2985' + m.group(1) + '\u2986' + s[m.end():]
    return s.replace('\u2985', '(').replace('\u2986', ')')


def limpiar(s):
    for r, n in LIMPIEZA[:3]:
        s = r.sub(n, s)
    s = sin_parentesis_de_bitacora(s)
    for r, n in LIMPIEZA[3:]:
        s = r.sub(n, s)
    return sin_restos(s)


def tabla_destinos():
    t = {}
    for raiz, _, arch in os.walk(os.path.join(RG, 'Guias')):
        for a in arch:
            if a.endswith('.md'):
                p = os.path.join(raiz, a)
                for i in anclas(open(p, encoding='utf-8').read()):
                    t.setdefault(i, os.path.relpath(p, os.path.dirname(DESTINO)).replace(os.sep, '/'))
    return t


def enlazar(celda, destinos, sin_destino):
    m = re.match(r'\s*((?:U|T)-N\d+\.\d+(?:\.\d+)?)\b(.*)$', celda)
    if not m:
        return celda
    ident, resto = m.groups()
    aid = ident.lower().replace('.', '-')
    if aid in destinos:
        return ' [%s](%s#%s)%s' % (ident, destinos[aid], aid, resto)
    sin_destino.append(ident)
    return celda


def main(args):
    seco = '--seco' in args
    t = open(ART, encoding='utf-8').read()
    version = re.search(r'^\| Versión \| ([^|]+) \|', t, re.M).group(1).strip()
    fecha = re.search(r'^\| Fecha \| ([^|]+) \|', t, re.M).group(1).strip()
    sec5 = t.split('\n## 5. Unidades y temas', 1)[1].split('\n## 6.', 1)[0]
    destinos = tabla_destinos()
    sin_destino, out = [], []
    out.append('# Temario de las guías de estudio\n')
    out.append('Versión %s del temario, %s. Por guía, cada unidad con su objetivo, su marca PPS y su '
               'evaluación, y cada tema con lo que es y lo que no es y la pregunta que lo identifica. Cada id '
               'lleva a su sección en la guía.\n' % (version, fecha))
    indice = []
    cuerpo = []
    for bloque in re.split(r'\n(?=### 5\.\d+ )', sec5)[1:]:
        cab = bloque.splitlines()[0]
        tit = re.sub(r'^### 5\.\d+ ', '', cab).strip()
        if tit.startswith('Transversal'):
            continue                     # N10: el método de la producción, no un tema de estudio
        base = unicodedata.normalize('NFKD', tit.lower().split('·')[0]).encode('ascii', 'ignore').decode()
        aid = 'tm-' + re.sub(r'[^a-z0-9]+', '-', base).strip('-')
        indice.append('- [%s](#%s)' % (tit, aid))
        cuerpo.append('<a id="%s"></a>\n## %s\n' % (aid, tit))
        for sub in re.split(r'\n(?=#### )', bloque)[1:]:
            stit = re.sub(r'^#### 5\.\d+\.\d+ ', '', sub.splitlines()[0]).strip()
            cuerpo.append('### %s\n' % limpiar(stit))
            for tabla in re.findall(r'(?:^\|.*\|\n)+', sub + '\n', re.M):
                filas = tabla.strip('\n').splitlines()
                if not re.match(r'^\| (Unidad|Tema) \|', filas[0]):
                    continue
                nuevas = filas[:2]
                for f in filas[2:]:
                    celdas = f.split(' | ')
                    celdas[0] = '|' + enlazar(celdas[0][1:], destinos, sin_destino)
                    nuevas.append(limpiar(' | '.join(celdas)))
                cuerpo.append('\n'.join(nuevas) + '\n')
    texto = '\n'.join(out) + '\n## Índice\n\n' + '\n'.join(indice) + '\n\n' + '\n'.join(cuerpo)
    reescritas = {}
    for viejo, nuevo, cuenta in REESCRITURAS:
        n = texto.count(viejo)
        reescritas[viejo] = n
        if n == cuenta:
            texto = texto.replace(viejo, nuevo)
        elif not (n == 0 and nuevo in texto):
            print('BLOQUEO: «%s» aparece %d veces (se esperaban %d); no se reescribe' % (viejo, n, cuenta))
    resto = v1patrones.hallar(texto)
    for m in MESA.finditer(texto):
        resto.append(('la mesa', texto.count('\n', 0, m.start()) + 1,
                      texto[max(0, m.start() - 40):m.end() + 30].replace('\n', ' ')))
    restos = []
    for i, ln in enumerate(texto.split('\n'), 1):
        for m in RESTO_VISIBLE.finditer(ln):
            restos.append((i, ln[max(0, m.start() - 30):m.end() + 20]))
        if ln.startswith('|'):
            for c in ln.split(' | '):
                if c.count('(') != c.count(')'):
                    restos.append((i, 'paréntesis sin cerrar: ' + c[:50]))
    resto_v2 = v2lista.contar(texto)
    jerga = re.findall(r'`[A-Z]{2,}[A-Z0-9-]*`|\b(?:ENM-[A-Z]|DEV|REV|PC|PLAN|folio \d+|K-[A-Z0-9.]+)\b', texto)
    inf = {'caracteres': len(texto), 'ids_sin_destino': sin_destino, 'v1': [(c, l, f) for c, l, f in resto],
           'reescrituras': reescritas, 'restos_de_la_limpieza': restos,
           'v2': resto_v2, 'jerga_que_queda': len(jerga), 'muestra_jerga': sorted(set(jerga))[:40]}
    os.makedirs(os.path.join(AQUI, 'salida'), exist_ok=True)
    json.dump(inf, open(os.path.join(AQUI, 'salida', 'temario.json'), 'w', encoding='utf-8'), ensure_ascii=False,
              indent=1)
    if not seco:
        os.makedirs(os.path.dirname(DESTINO), exist_ok=True)
        open(DESTINO, 'w', encoding='utf-8').write(texto)
    print('00-Temario: %d caracteres · ids sin destino %d · V1 %d · V2 %s · siglas de fuente que quedan %d · '
          'restos de la limpieza %d · reescrituras %s' % (
        len(texto), len(sin_destino), len(resto), resto_v2, len(jerga), len(restos),
        sum(1 for (v, _, c) in REESCRITURAS if reescritas[v] == c)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
