#!/usr/bin/env python3
"""V1 · Nada de la bitácora en RG/ (carta 037 §2, regla 1; decisión 13; despacho 1163 §4).

Busca en todo archivo de texto que se publicaría (rastreado o no ignorado), en la prosa y en el
código, y separa los dos. Rojo si hay una coincidencia fuera de las excepciones que asienta el
despacho 1163 §3. La lista de patrones vacía (--vacia) es rojo: un control sin patrones no mira nada.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (ROJO, VERDE, archivos, args, leer, mascara_prosa, renglon, terminar)  # noqa: E402

PATRONES = [
    # anclas de la bitácora: sigla en mayúsculas y renglón (PC:L12, DEV:L266, TR5:L3, N10:L103)
    ('ancla de bitácora', re.compile(r'(?<![\w./-])[A-Z][A-Z0-9]{0,5}(?:-[A-Z0-9]{1,4})?:L\d+')),
    ('ancla de bitácora', re.compile(r'`ART`\s*(?:L\d+|§)|\bART L\d+|\bART §\d')),
    ('ruta de bitácora', re.compile(r'(?<![\w.-])(?:BR|CT|EXP1|EXP2|LAM|COH|PI|KB)/')),
    ('ruta de bitácora', re.compile(r'Bitacoras(?:-Redaccion)?/|Expedientes/|Mis-Devoluciones|PROMPTs/DEVs')),
    ('carta', re.compile(r'\bcartas? (?:\d{3}\b|`?EXP)', re.I)),
    ('fase', re.compile(r'\bfases? \d{4}\b', re.I)),
    # \s+ y no un espacio: el número puede quedar en el renglón siguiente («el verificador de la\n1325»,
    # LG-06/lg06.py en el cierre; con un espacio solo, V1 no lo veía: R2, Cierre.armado-0.md, BLOQUEO 1)
    ('fase (número suelto, posible)', re.compile(r'\b(?:la|de la|en la|tras la|desde la|por la|a la)\s+1[1-4]\d\d\b(?![.,]\d)')),
    ('presidencia', re.compile(r'presidencia', re.I)),
    ('quien pidió', re.compile(r'\bquien pidió', re.I)),
    ('revisión pendiente', re.compile(r'revisión pendiente', re.I)),
    ('marca de etapa', re.compile(r'<!--\s*etapa 6')),
    # despacho 1163 §4 y decisión 13
    ('SDD estándar', re.compile(r'SDD estándar', re.I)),
    ('estándar de la industria', re.compile(r'estándar de la industria', re.I)),
    ('del PO', re.compile(r'\bdel PO\b')),
    # D14 (rótulo de LG-ENT) y D19 (00-Temario/README.md): jerga de la mesa que escribió las guías
    ('la mesa de escritura', re.compile(r'\bla mesa de escritura\b', re.I)),
    ('inferencia de la mesa', re.compile(r'\binferencia de la mesa\b', re.I)),
]

# D11 (Decisiones-Presidencia.md, 1163; rige R6): de «quien pidió» quedan dos clases de renglones, y
# V1 las exceptúa por su contenido, nunca por número de renglón ni por archivo entero:
# 1. Los del dominio: «quien pidió» es la persona que pide el alta o la funcionalidad, y el texto es
#    salida de un agente o un archivo del ejemplo (no es la bitácora). Va cada archivo con un trozo
#    literal de su renglón; si el renglón cambia, el trozo ya no está y el hallazgo vuelve a rojo.
EXC_DOMINIO = [
    # despacho 1163 §3: la idea del assessment (salida del agente de EJ-N14.4)
    ('Ejemplos/08-SDD-En-Equipo/EJ-N14.4-Assess/.specify/assessments/prioridad-de-reparacion/concept.md',
     'Se identifica a quien pidió la funcionalidad'),
    # el Agent Skill de EJ-N11 (`autorAlta`): la cuenta de la persona que pidió el registro
    ('Ejemplos/04-Agentes/06-Agent-Skills/registrar-bacheo/SKILL.md',
     '`autorAlta` con el nombre de la cuenta de quien pidió.'),
    ('Ejemplos/04-Agentes/06-Agent-Skills/registrar-bacheo/references/formato-del-registro.md',
     '| `autorAlta` | El nombre de la cuenta de quien pidió el alta |'),
    # FR-015: la lista de control que escribió el agente de Spec Kit (EJ-N8.6 y las copias de E1 y ID-2)
    ('Ejemplos/05-SDD/EJ-N8.6-Spec-E1/specs/001-alta-tramo/checklists/requirements.md',
     'porque quien pidió la funcionalidad lo exige explícitamente para las pruebas de integración'),
    ('Ejemplos/05-SDD/EJ-N8.7-Clarify-E1/specs/001-alta-tramo/checklists/requirements.md',
     'porque quien pidió la funcionalidad lo exige explícitamente para las pruebas de integración'),
    ('Ejemplos/05-SDD/EJ-N8.8-Plan-Y-Tareas-E1/specs/001-alta-tramo/checklists/requirements.md',
     'porque quien pidió la funcionalidad lo exige explícitamente para las pruebas de integración'),
    ('Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/specs/001-alta-tramo/checklists/requirements.md',
     'porque quien pidió la funcionalidad lo exige explícitamente para las pruebas de integración'),
    ('Ejemplos/05-SDD/EJ-N8.17-E2E-Desde-La-Spec/b/specs/001-alta-tramo/checklists/requirements.md',
     'porque quien pidió la funcionalidad lo exige explícitamente para las pruebas de integración'),
    ('Integracion/ID-2-Misma-Porcion-B-Y-C/C-Con-SDD/specs/001-alta-tramo/checklists/requirements.md',
     'porque quien pidió la funcionalidad lo exige explícitamente para las pruebas de integración'),
    # D11: FR-015 citado en la guía 5 (U-N8.x), entre comillas, de la lista de control de EJ-N8.6
    ('Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md',
     '«FR-015 nombra PostgreSQL con PostGIS porque quien pidió la funcionalidad lo exige'),
]
# 2. Los que reproducen literal un renglón de un archivo de RG/ (la guía 4 copia el Skill y su
#    referencia). Va la guía y el archivo que reproduce: el renglón entero (sin sangría ni «>») tiene que
#    ser igual a un renglón de ese archivo; si se aparta, deja de ser copia y es rojo.
EXC_COPIA = [
    ('Guias/04-Agentes/Agentes.md', 'Ejemplos/04-Agentes/06-Agent-Skills/registrar-bacheo/SKILL.md'),
    ('Guias/04-Agentes/Agentes.md',
     'Ejemplos/04-Agentes/06-Agent-Skills/registrar-bacheo/references/formato-del-registro.md'),
]
# Las tres de 00-Temario/README.md y la del marco no se exceptúan: D11 y D1 las mandan reescribir.

# «quien pidió el alta», «quien pidió la funcionalidad»: posible sentido del dominio. Sólo marca el
# hallazgo (posible_dominio) y sigue contando: lo que exceptúa es la lista de D11, no esta forma.
DOMINIO = re.compile(r'quien pidió (?:el|la|los|las|un|una) \w+', re.I)


def _limpio(s):
    return re.sub(r'^[\s>]*', '', s).rstrip()


def exceptuada(raiz, rel, clase, linea, cache):
    """D11: True si el renglón con «quien pidió» es del dominio o copia literal de un archivo de RG/."""
    if clase != 'quien pidió':
        return False
    if any(rel == a and frag in linea for a, frag in EXC_DOMINIO):
        return True
    for a, fuente in EXC_COPIA:
        if rel != a:
            continue
        if fuente not in cache:
            pf = os.path.join(raiz, fuente)
            cache[fuente] = {_limpio(x) for x in leer(pf).splitlines()} if os.path.isfile(pf) else set()
        if _limpio(linea) in cache[fuente]:
            return True
    return False


def zona(rel):
    p = rel.split('/')
    return p[0] if len(p) > 1 else '(raíz)'


def main():
    raiz, vacia, salida = args()
    patrones = [] if vacia else PATRONES
    if not patrones:
        terminar('V1', ROJO, 'lista de patrones vacía: el control no mira nada', {'hallazgos': []}, salida)
    lista = archivos(raiz)
    if not lista:
        terminar('V1', ROJO, 'ningún archivo que revisar en la raíz', {'hallazgos': []}, salida)
    hall, exc, cache = [], [], {}
    for rel in lista:
        t = leer(os.path.join(raiz, rel))
        pro = mascara_prosa(t) if rel.endswith('.md') else None
        for clase, r in patrones:
            for m in r.finditer(t):
                ln = renglon(t, m.start())
                donde = 'prosa' if pro is not None and pro[m.start()] != ' ' else (
                    'código' if pro is not None else 'archivo no md')
                cita = t[max(0, m.start() - 50):m.end() + 40].replace('\n', ' ')
                h = {'archivo': rel, 'L': ln, 'clase': clase, 'donde': donde, 'cita': cita}
                if clase == 'quien pidió' and DOMINIO.search(t[m.start():m.end() + 30]):
                    h['posible_dominio'] = True
                linea = t[t.rfind('\n', 0, m.start()) + 1:(t.find('\n', m.start()) + 1 or len(t) + 1) - 1]
                (exc if exceptuada(raiz, rel, clase, linea, cache) else hall).append(h)
    por_clase, por_zona = {}, {}
    for h in hall:
        por_clase[h['clase']] = por_clase.get(h['clase'], 0) + 1
        por_zona[zona(h['archivo'])] = por_zona.get(zona(h['archivo']), 0) + 1
    res = '%d archivos; %d coincidencias (%d por excepción: despacho 1163 §3 y D11)' % (len(lista), len(hall), len(exc))
    terminar('V1', ROJO if hall else VERDE, res,
             {'archivos': len(lista), 'por_clase': por_clase, 'por_zona': por_zona,
              'hallazgos': hall, 'excepciones': exc}, salida)


if __name__ == '__main__':
    main()
