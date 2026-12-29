#!/usr/bin/env python3
"""Prueba de que el armado no perdió ni agregó texto en los capítulos (carta 037 §3.5).

Para cada documento de RG/Guias/ (y el marco y las piezas): se le quita lo que agrega el
armado (frontmatter, título, índice, «La lámina», «Los cuatro documentos»), se deshacen
las remisiones reescritas («](ruta.md#id)» -> «](#id)»), los alias de imagen y las
revisiones («revisión `h`» -> «revisión `#`»), y se compara con los capítulos de BR/ sin
comentarios, en el orden del armado. Tiene que dar idéntico.
Además: cero «<!-- etapa 6», cero comentarios fuera del código (salvo en las cinco
plantillas de PLANTILLAS_CON_COMENTARIOS, D34), y las marcas <!--Blazor: de U-N4.1 intactas.
Uso: python3 prueba_identidad.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar  # noqa: E402
from comun import BR, GUIAS, RG, sin_comentarios, segmentos, COMENT  # noqa: E402

# D34: las cinco plantillas conservan sus comentarios a propósito. Son las preguntas que
# guían a quien completa la plantilla (y, en pull_request_template.md, lo que GitHub muestra
# en el editor del PR sin publicarlo): son contenido de la plantilla, no restos del armado.
# Por eso no cuentan como «comentarios fuera del código». La excepción es por ruta exacta:
# cualquier otro archivo de RG/Guias con un comentario sigue dando rojo, y una de estas cinco
# con un «<!-- etapa 6» también (la excepción no la cubre).
PLANTILLAS_CON_COMENTARIOS = {
    'Guias/02-Pruebas/Plantilla-Plan-De-Pruebas.md',
    'Guias/02-Pruebas/Plantilla-Caso-De-Prueba.md',
    'Guias/07-Aplicaciones-Moviles-UICascaron/Plantilla-Publicacion-De-Contenido.md',
    'Guias/07-Aplicaciones-Moviles-UICascaron/Plantilla-Capacidad-Del-Puente.md',
    'Guias/08-SDD-En-Equipo/Plantillas/pull_request_template.md',
}

REV = re.compile(r'revisión `[0-9a-f]{7,12}`')
ENL = re.compile(r'\]\((?:\.\./)*[^)#\s]*\.md#([^)\s]+)\)')


def normalizar(t):
    t = ENL.sub(r'](#\1)', t)
    for viejo, nuevo in armar.ALIAS_IMG.items():
        t = t.replace('](%s)' % nuevo, '](%s)' % viejo)
    return REV.sub('revisión `#`', t).strip('\n')


def cuerpo_rg(t):
    t = re.sub(r'^---\n.*?\n---\n\n# [^\n]*\n\n', '', t, count=1, flags=re.S)
    t = re.sub(r'^<a id="indice"></a>\n## Índice\n\n(?:[ -].*\n)*\n?', '', t, count=1)
    t = re.sub(r'<a id="lamina"></a>\n## La lámina de la guía\n.*?(?=\n<a id=")', '', t, count=1, flags=re.S)
    return t


def main():
    orden = armar.orden_del_despacho()
    malos = 0
    n = 0
    for pieza, (rg_dir, nombre, *_r) in armar.PIEZAS.items():
        caps = orden[pieza]
        limpio = {c: sin_comentarios(open(os.path.join(GUIAS, pieza, c + '.md'), encoding='utf-8').read())[0]
                  for c in caps}
        if pieza == '01-Arquitectura-NET-Clean':
            bloques = {}
            for c, t in limpio.items():
                if c in ('H-1', 'Anexo-Mapeos'):
                    continue
                for i, b in enumerate(armar.partir(t)):
                    bloques[(c, i)] = b
            seq = armar.bloques_g1()
            esperado = {}
            for nuc, doc, _ in armar.G1_PARTES:
                partes = [bloques[k] for k in seq if k[0].startswith('U-' + nuc + '.')]
                if nuc == 'N4':
                    partes.append(limpio['H-1'])
                esperado['Guias/%s/%s.md' % (rg_dir, doc)] = '\n\n'.join(p.strip('\n') for p in partes)
            esperado['Guias/%s/Anexo-Mapeos-EF-Core.md' % rg_dir] = limpio['Anexo-Mapeos'].strip('\n')
        else:
            esperado = {'Guias/%s/%s.md' % (rg_dir, nombre): '\n\n'.join(limpio[c].strip('\n') for c in caps)}
        for ruta, esp in esperado.items():
            real = open(os.path.join(RG, ruta), encoding='utf-8').read()
            a, b = normalizar(cuerpo_rg(real)), normalizar(esp)
            n += 1
            if a != b:
                malos += 1
                i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
                print('DISTINTO %s en %d: RG «%s» / BR «%s»' % (ruta, i, a[i:i + 60], b[i:i + 60]))
    for o, d in armar.OTRAS:
        esp = sin_comentarios(open(os.path.join(BR, o), encoding='utf-8').read())[0]
        real = open(os.path.join(RG, d), encoding='utf-8').read()
        n += 1
        if normalizar(real) != normalizar(esp):
            malos += 1
            print('DISTINTO %s' % d)
    # comentarios y marcas
    etapa6 = coment = blazor = 0
    for raiz, _, arch in os.walk(os.path.join(RG, 'Guias')):
        for f in arch:
            if f.endswith('.md'):
                t = open(os.path.join(raiz, f), encoding='utf-8').read()
                etapa6 += t.count('<!-- etapa 6')
                blazor += t.count('<!--Blazor:')
                if (os.path.relpath(os.path.join(raiz, f), RG).replace(os.sep, '/') in PLANTILLAS_CON_COMENTARIOS
                        and '<!-- etapa 6' not in t):
                    continue  # D34: ver PLANTILLAS_CON_COMENTARIOS (un «<!-- etapa 6» en ellas sigue en rojo)
                coment += len(t) - len(sin_comentarios(t)[0]) and 1 or 0
    b_br = open(os.path.join(GUIAS, '01-Arquitectura-NET-Clean', 'U-N4.1.md'), encoding='utf-8').read().count(
        '<!--Blazor:')
    print('documentos comparados: %d · distintos: %d · «<!-- etapa 6» en RG/Guias: %d · comentarios fuera del '
          'código: %d · marcas Blazor: %d (en BR U-N4.1: %d)' % (n, malos, etapa6, coment, blazor, b_br))
    return 1 if (malos or coment or blazor < b_br) else 0


if __name__ == '__main__':
    sys.exit(main())
