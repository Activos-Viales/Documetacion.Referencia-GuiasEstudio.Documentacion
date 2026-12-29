#!/usr/bin/env python3
"""V7 · El largo: los caracteres de cada capítulo, en BR/ y en RG/ (carta 037 §3.7; carta 026 §3,
líneas 12 y 13; §3.5, «Si un capítulo pierde más del 1 %»).

Capítulo de BR/: cada BR/Guias/<pieza>/{U-*,00-Como-Leer,G3-Pruebas,H-*,Anexo-*}.md (no el trazado,
el frontmatter, las notas ni los Insumos-* de la guía 7, que son de la bitácora: despacho 1163 §1).
Su lugar en RG/: el documento de Guias/<carpeta>/ que tiene su primer <a id>, desde ese ancla hasta
el primer ancla del capítulo siguiente que esté en el mismo documento.
Se mide en caracteres (como `wc -m`):
- BR bruto, BR sin comentarios (implementación propia, no la del armado) y RG;
- rojo si un capítulo no está en RG/ o si RG < 99 % de BR sin comentarios (texto visible perdido);
- alarma, no tope (carta 026 §3, l. 13): las secciones de RG/ de más de 30.000 caracteres y las que
  quedan fuera de 11.000 a 26.000 se cuentan; no dan rojo. Lo confirma D20 (Decisiones-Presidencia.md,
  1163): «Alarma, no tope» (carta 037 §1: no se parten secciones); lo que pase de 40.000 va a la 2.2 y
  se lista aparte (mas_de_40000), también sin rojo. El rojo sigue siendo sólo el texto visible perdido
  (D12: la regla del 1 % «Va»).
Lista vacía (--vacia, o ningún capítulo): rojo.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (GUIAS_BR, ROJO, VERDE, anclas_explicitas, args, leer, sin_comentarios, terminar)  # noqa: E402

PIEZAS = {'01-Arquitectura-NET-Clean': '01-Arquitectura-NET-Clean', '02-Pruebas': '02-Pruebas',
          '03-Desarrollo-Tradicional': '03-Desarrollo-Tradicional', '04-Agentes': '04-Agentes',
          '05-Desarrollo-Con-SDD': '05-Desarrollo-Con-SDD', '06-Capa-IA': '06-Capa-IA',
          '07-Aplicaciones-Moviles-UICascaron': '07-Aplicaciones-Moviles-UICascaron',
          '08-SDD-En-Equipo': '08-SDD-En-Equipo', 'Complemento-Entorno': 'Complemento-Entorno-Contenedores-Git-CI',
          'Complemento-Mapas-Y-GIS': 'Complemento-Mapas-Y-GIS'}
CAPITULO = re.compile(r'^(?:U-N\d+\.\d+|00-Como-Leer|G3-Pruebas|H-\d+|Anexo-[\w-]+)\.md$')
POS_AID = re.compile(r'<a\s+id="([^"]+)"\s*>\s*</a>')


def main():
    raiz, vacia, salida = args()
    filas, rojos, alarmas = [], [], {'mas_de_30000': [], 'mas_de_40000': [], 'fuera_11000_26000': 0, 'secciones': 0}
    for pieza, carpeta in sorted(PIEZAS.items()):
        dbr = os.path.join(GUIAS_BR, pieza)
        drg = os.path.join(raiz, 'Guias', carpeta)
        caps = [] if vacia or not os.path.isdir(dbr) else sorted(f for f in os.listdir(dbr) if CAPITULO.match(f))
        docs = {}
        if os.path.isdir(drg):
            for f in os.listdir(drg):
                if f.endswith('.md') and not f.startswith('Plantilla'):
                    docs[f] = leer(os.path.join(drg, f))
        # dueño de cada ancla: el capítulo de BR que la tiene (un capítulo puede ir partido en RG,
        # como U-N1.9, apertura y cierre); cada tramo de RG entre dos anclas es del dueño de la primera
        duenio = {}
        for f in caps:
            for a, _ in anclas_explicitas(leer(os.path.join(dbr, f))):
                duenio.setdefault(a, f)
        trozos = {}
        for d, t in docs.items():
            pos = [(m.start(), m.group(1)) for m in POS_AID.finditer(t)]
            for i, (p, a) in enumerate(pos):
                fin = pos[i + 1][0] if i + 1 < len(pos) else len(t)
                if a in duenio:
                    trozos.setdefault(duenio[a], []).append((d, a, t[p:fin]))
        for f in caps:
            br = leer(os.path.join(dbr, f))
            br_sc = sin_comentarios(br)
            fila = {'pieza': pieza, 'capitulo': f[:-3], 'br': len(br), 'br_sin_comentarios': len(br_sc)}
            filas.append(fila)
            if f not in trozos:
                fila['rg'] = None
                rojos.append(dict(fila, falla='no está en RG/'))
                continue
            rg = sum(len(x) for _, _, x in trozos[f])
            fila.update({'documentos': sorted({d for d, _, _ in trozos[f]}), 'rg': rg,
                         'rg_sobre_br_sc': round(rg / max(1, len(br_sc)), 4)})
            if rg < 0.99 * len(br_sc):
                rojos.append(dict(fila, falla='RG < 99 % de BR sin comentarios'))
            # secciones: desde un ancla t-… hasta la próxima t-… o u-… del mismo capítulo
            secs = {}
            actual = None
            for d, a, x in trozos[f]:
                if a.startswith('t-'):
                    actual = (d, a)
                elif a.startswith('u-'):
                    actual = None
                if actual:
                    secs[actual] = secs.get(actual, 0) + len(x)
            for (d, a), n in secs.items():
                alarmas['secciones'] += 1
                if n > 30000:  # D20: alarma; nunca entra en `rojos`
                    alarmas['mas_de_30000'].append({'capitulo': f[:-3], 'ancla': a, 'caracteres': n})
                if n > 40000:  # D20: va a la 2.2
                    alarmas['mas_de_40000'].append({'capitulo': f[:-3], 'ancla': a, 'caracteres': n})
                if not 11000 <= n <= 26000:
                    alarmas['fuera_11000_26000'] += 1
    if not filas:
        terminar('V7', ROJO, 'ningún capítulo que medir: el control no mira nada', {}, salida)
    tot = {k: sum(f.get(k) or 0 for f in filas) for k in ('br', 'br_sin_comentarios', 'rg')}
    res = ('%d capítulos: BR %d, BR sin comentarios %d, RG %d caracteres; rojos %d; secciones %d, '
           'de más de 30.000: %d (de más de 40.000, a la 2.2: %d); fuera de 11.000–26.000: %d (alarma, no tope: D20)'
           % (len(filas), tot['br'], tot['br_sin_comentarios'], tot['rg'], len(rojos), alarmas['secciones'],
              len(alarmas['mas_de_30000']), len(alarmas['mas_de_40000']), alarmas['fuera_11000_26000']))
    terminar('V7', ROJO if rojos else VERDE, res, {'totales': tot, 'rojos': rojos, 'alarmas': alarmas,
                                                   'capitulos': filas}, salida)


if __name__ == '__main__':
    main()
