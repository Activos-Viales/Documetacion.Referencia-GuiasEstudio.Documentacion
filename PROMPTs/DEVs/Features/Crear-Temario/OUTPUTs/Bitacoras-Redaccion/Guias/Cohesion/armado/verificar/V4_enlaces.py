#!/usr/bin/env python3
"""V4 · Enlaces y anclas en RG/ (carta 037 §3.7).

En cada .md que se publicaría, en la prosa (no en el código):
- cada enlace relativo abre un archivo dentro de RG/ (rojo: «sin-archivo» o «fuera» del repo);
- cada #ancla tiene su <a id> (o <a name>) en el destino. Si sólo coincide con el ancla automática
  de un título (regla de docs.github.com, «Section links»), no da rojo: se cuenta como
  «ok-titulo» y queda SIN VERIFICAR en la vista de GitHub (decisión 8; fase 1165);
- cada imagen existe;
- ningún <a id> se repite dentro de un documento (rojo). Los ids de tema repetidos entre
  documentos de las guías también son rojos: una remisión por id no sabría a cuál ir.
Los enlaces externos (http, mailto…) se cuentan y no se abren.
Lista vacía (--vacia, o ningún enlace en la raíz): rojo.
Sin excepciones, a propósito: los enlaces a la guía 7, parte 2 (#u-n13-8 y sus temas) se quitan en
la fuente, sin enlace y con «A CONSTRUIR» (R8; D17 de Decisiones-Presidencia.md). Un enlace roto
a la parte 2 es rojo y lo arregla el dueño del archivo, no este control.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (ROJO, VERDE, Anclas, anclas_explicitas, archivos, args, enlaces, leer, resolver,
                     terminar)  # noqa: E402


def zona(rel):
    p = rel.split('/')
    return p[0] if len(p) > 1 else '(raíz)'


def main():
    raiz, vacia, salida = args()
    mds = [] if vacia else archivos(raiz, solo_md=True)
    cache = Anclas()
    cuenta = {'ok-id': 0, 'ok-titulo': 0, 'sin-archivo': 0, 'sin-ancla': 0, 'fuera': 0, 'externo': 0}
    rotos, titulo, repetidas, por_zona = [], [], [], {}
    ids_guias = {}
    total = 0
    for rel in mds:
        t = leer(os.path.join(raiz, rel))
        ids = anclas_explicitas(t)
        vistos = {}
        for a, ln in ids:
            vistos.setdefault(a, []).append(ln)
            if rel.startswith('Guias/') and a.startswith(('u-n', 't-n', 'h-', 'ej-n')):
                ids_guias.setdefault(a, set()).add(rel)
        for a, lns in vistos.items():
            if len(lns) > 1:
                repetidas.append({'archivo': rel, 'id': a, 'L': lns})
        for tipo, dest, ln in enlaces(t):
            total += 1
            est, obj = resolver(raiz, rel, dest, cache)
            cuenta[est] += 1
            if est in ('sin-archivo', 'sin-ancla', 'fuera'):
                rotos.append({'archivo': rel, 'L': ln, 'tipo': tipo, 'destino': dest, 'falla': est})
                por_zona[zona(rel)] = por_zona.get(zona(rel), 0) + 1
            elif est == 'ok-titulo':
                titulo.append({'archivo': rel, 'L': ln, 'destino': dest})
    entre_docs = [{'id': a, 'documentos': sorted(d)} for a, d in sorted(ids_guias.items()) if len(d) > 1]
    if total == 0:
        terminar('V4', ROJO, 'ningún enlace que revisar: el control no mira nada', {'cuenta': cuenta}, salida)
    rojo = bool(rotos or repetidas or entre_docs)
    res = ('%d documentos, %d enlaces: %d con <a id>, %d sólo por título, %d externos; rotos %d '
           '(sin archivo %d, sin ancla %d, fuera %d); <a id> repetidos %d en el documento y %d entre documentos'
           % (len(mds), total, cuenta['ok-id'], cuenta['ok-titulo'], cuenta['externo'], len(rotos),
              cuenta['sin-archivo'], cuenta['sin-ancla'], cuenta['fuera'], len(repetidas), len(entre_docs)))
    terminar('V4', ROJO if rojo else VERDE, res,
             {'documentos': len(mds), 'cuenta': cuenta, 'rotos_por_zona': por_zona, 'rotos': rotos,
              'repetidas': repetidas, 'repetidas_entre_documentos': entre_docs, 'solo_por_titulo': titulo},
             salida)


if __name__ == '__main__':
    main()
