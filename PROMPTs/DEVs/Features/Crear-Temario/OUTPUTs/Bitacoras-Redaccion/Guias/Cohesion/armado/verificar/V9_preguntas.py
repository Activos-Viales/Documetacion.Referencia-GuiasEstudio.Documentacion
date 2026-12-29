#!/usr/bin/env python3
"""V9 · Preguntas de consulta: cada una con su recorrido (carta 037 §3.7; `PLAN` §6.3).

Sobre RG/02-Mapa-Conceptual/Preguntas-De-Consulta.md (la escribe la 1160; si no está: BLOQUEO).
- El criterio (`PLAN` §6.3): CON-1 y CON-2 tienen su sección con una tabla de pasos; CON-2 con
  sus cinco pasos como mínimo («con su recorrido de cinco pasos (ENM-A, A4)»). Rojo si falta.
- Las candidatas: CON-4 a CON-12 como piso fijo (si una desaparece, rojo), más toda CON-k (k >= 4)
  que el archivo nombre en un encabezado o una fila de tabla (1869: así una pregunta nueva entra sola).
  Cada una con al menos un enlace. CON-3 está retirada: si aparece como pregunta, rojo.
- Cada enlace del recorrido resuelve: archivo y <a id> (el ancla de título se cuenta aparte).
- «Responder no es nombrar» (`PLAN` §6.3, «El límite»): la sección de destino tiene que tener
  cuerpo. Se mide su largo en RG/, desde su ancla hasta la siguiente del mismo nivel (una t-…
  hasta la próxima t-/u-; una u-… hasta la próxima u-); menos de 2.000 caracteres es rojo.
  Es necesario y no suficiente: un recorrido que lleva a una sección larga que no responde lo pasa.
Lista vacía (--vacia: ninguna pregunta que buscar): rojo.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (BLOQUEO, ROJO, VERDE, Anclas, enlaces, leer, resolver, args, terminar)  # noqa: E402

CRITERIO = {'CON-1': 1, 'CON-2': 5}
PISO = ['CON-%d' % k for k in range(4, 13)]  # CON-4 a CON-12; las nuevas se suman desde el archivo
MIN_CUERPO = 2000
POS = re.compile(r'<a\s+id="([^"]+)"\s*>\s*</a>')


def secciones(t):
    """{CON-k: [texto]} por encabezado que nombra la pregunta, y la fila de la tabla de §5."""
    res = {}
    partes = re.split(r'^(#{2,3} .*)$', t, flags=re.M)
    for i in range(1, len(partes), 2):
        m = re.match(r'^#{2,3} (?:\d+\. )?CON-(\d+)\b', partes[i])
        if m:
            res.setdefault('CON-' + m.group(1), []).append(partes[i] + partes[i + 1])
    for ln in t.splitlines():
        m = re.match(r'^\|\s*(CON-\d+)\s*\|', ln)
        if m:
            res.setdefault(m.group(1), []).append(ln)
    return res


def cuerpo(raiz, origen, dest):
    ruta, _, ancla = dest.partition('#')
    p = os.path.normpath(os.path.join(os.path.dirname(os.path.join(raiz, origen)), ruta))
    t = leer(p)
    pos = [(m.start(), m.group(1)) for m in POS.finditer(t)]
    for i, (ini, a) in enumerate(pos):
        if a != ancla:
            continue
        corta = ('t-', 'u-') if a.startswith('t-') else ('u-',) if a.startswith('u-') else None
        fin = len(t)
        for q, b in pos[i + 1:]:
            if corta is None or b.startswith(corta):
                fin = q
                break
        return fin - ini
    return None


def main():
    raiz, vacia, salida = args()
    rel = '02-Mapa-Conceptual/Preguntas-De-Consulta.md'
    if not os.path.isfile(os.path.join(raiz, rel)):
        terminar('V9', BLOQUEO, 'BLOQUEO: no está %s (la escribe la 1160)' % rel, {}, salida)
    t = leer(os.path.join(raiz, rel))
    secs = secciones(t)
    nuevas = [c for c in secs if int(c.split('-')[1]) >= 4 and c not in PISO]
    candidatas = sorted(set(PISO) | set(nuevas), key=lambda c: int(c.split('-')[1]))
    preguntas = [] if vacia else list(CRITERIO) + candidatas
    if not preguntas:
        terminar('V9', ROJO, 'lista de preguntas vacía: el control no mira nada', {}, salida)
    cache, rojos, detalle, titulo = Anclas(), [], {}, []
    for c in preguntas:
        if c not in secs:
            rojos.append({'pregunta': c, 'falla': 'no está'})
            continue
        txt = '\n'.join(secs[c])
        pasos = len(re.findall(r'^\|\s*\d+\s*\|', txt, re.M))
        enl = [d for _, d, _ in enlaces(txt)]
        detalle[c] = {'pasos': pasos, 'enlaces': len(enl)}
        if c in CRITERIO and pasos < CRITERIO[c]:
            rojos.append({'pregunta': c, 'falla': 'tiene %d pasos; pide %d' % (pasos, CRITERIO[c])})
        if not enl:
            rojos.append({'pregunta': c, 'falla': 'sin recorrido (ningún enlace)'})
        cortas = []
        for d in enl:
            est, _ = resolver(raiz, rel, d, cache)
            if est in ('sin-archivo', 'sin-ancla', 'fuera'):
                rojos.append({'pregunta': c, 'destino': d, 'falla': est})
                continue
            if est == 'ok-titulo':
                titulo.append({'pregunta': c, 'destino': d})
                continue
            if '#' in d and d.split('#', 1)[0].endswith('.md') and d.split('#', 1)[1][:2] in ('t-', 'u-'):
                n = cuerpo(raiz, rel, d)
                if n is not None and n < MIN_CUERPO:
                    cortas.append(d)
                    rojos.append({'pregunta': c, 'destino': d, 'falla': 'sección de %d caracteres (< %d)' % (n, MIN_CUERPO)})
        detalle[c]['secciones_cortas'] = len(cortas)
    if re.search(r'^#{2,3} .*\bCON-3\b|^\|\s*CON-3\s*\|', t, re.M):
        rojos.append({'pregunta': 'CON-3', 'falla': 'retirada (PLAN §6.3) y aparece como pregunta'})
    res = '%d preguntas: %s; rojos %d; enlaces sólo por título %d' % (
        len(detalle), ', '.join('%s %d pasos/%d enlaces' % (k, v['pasos'], v['enlaces']) for k, v in detalle.items()),
        len(rojos), len(titulo))
    terminar('V9', ROJO if rojos else VERDE, res, {'preguntas': detalle, 'rojos': rojos, 'solo_por_titulo': titulo},
             salida)


if __name__ == '__main__':
    main()
