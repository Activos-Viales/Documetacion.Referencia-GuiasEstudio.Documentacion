#!/usr/bin/env python3
"""Decisión 13 (carta 037) en la Presentación 001 de RG/ (despacho 1163 §3).

«SDD estándar» pasa a «SDD (Spec Kit)», con la línea de qué es Spec Kit, y la
serie de contraste se alinea: «SDD (Spec Kit)» (guía 5, LG-05E), «Variante: SDD
continuo» (LG-05, decisión 6) y «la evolución, el CDD». Toca el guion, el LEEME de
las láminas y los rótulos de los recortes (fuentes/recortes.def.json). Los PNG de
los recortes los rehace después el generador de la presentación (recortes.py).
Reemplazos exactos con cuenta esperada; idempotente.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RG = os.path.normpath(os.path.join(AQUI, *['..'] * 11, 'Documetacion.Referencia-GuiasEstudio'))
P = os.path.join(RG, 'Presentaciones', 'Presentacion-001')

SK = ('Spec Kit es una herramienta abierta: la creó GitHub y la mantiene con su comunidad. '
      'No es una norma.')

CAMBIOS = [
    ('Guion.md',
     '2. `Laminas/28-LG-05E-arbol-del-proyecto.png`, el SDD estándar, con Spec Kit: lo que queda en el '
     'repositorio por cada funcionalidad.',
     '2. `Laminas/28-LG-05E-arbol-del-proyecto.png`, SDD (Spec Kit): lo que queda en el repositorio por cada '
     'funcionalidad. ' + SK, 1),
    ('Guion.md',
     '3. `Laminas/29-LG-05-mapa-en-dos-niveles.png`, la variante: el mapa en dos niveles.',
     '3. `Laminas/29-LG-05-mapa-en-dos-niveles.png`, la variante, SDD continuo: el mapa en dos niveles.', 1),
    ('Guion.md',
     'La primera es el SDD estándar, con Spec Kit, la que acaban de ver. La segunda es una variante: el mismo '
     'descenso del producto, pero cada porción se ejecuta con SDD. La tercera es otra variante, el CDD:',
     'La primera es SDD (Spec Kit), la que acaban de ver. ' + SK + ' La segunda es una variante, SDD continuo: '
     'el mismo descenso del producto, pero cada porción se ejecuta con SDD. La tercera es la evolución, el CDD:',
     1),
    ('Laminas/LEEME.md', '| La variante del mapa en dos niveles · apoyo |',
     '| Variante: SDD continuo, el mapa en dos niveles · apoyo |', 1),
    ('Laminas/LEEME.md', '| SDD con Spec Kit: lo que queda en el repo por funcionalidad |',
     '| SDD (Spec Kit): lo que queda en el repo por funcionalidad |', 1),
    ('Laminas/LEEME.md', '| Guía 5, SDD, en el mapa |', '| Guía 5, SDD (Spec Kit), en el mapa |', 1),
    ('Laminas/LEEME.md', '| Guía 5 por dentro (Spec Kit): el paso de especificar |',
     '| Guía 5 por dentro, SDD (Spec Kit): el paso de especificar |', 1),
    ('Laminas/fuentes/recortes.def.json', '"rotulo": "SDD con Spec Kit: especificar"',
     '"rotulo": "SDD (Spec Kit): especificar"', 1),
    ('Laminas/fuentes/recortes.def.json', '"rotulo": "SDD con Spec Kit: lo que queda en el repo"',
     '"rotulo": "SDD (Spec Kit): lo que queda en el repo"', 1),
    ('Laminas/fuentes/recortes.def.json', '"rotulo": "Otra variante: el mapa en dos niveles"',
     '"rotulo": "Variante: SDD continuo, el mapa en dos niveles"', 1),
    ('Laminas/fuentes/recortes.def.json', '"rotulo": "Guía 5 · Desarrollo con SDD"',
     '"rotulo": "Guía 5 · SDD (Spec Kit)"', 1),
]


def main():
    hechos = 0
    for rel, viejo, nuevo, cuenta in CAMBIOS:
        ruta = os.path.join(P, rel)
        t = open(ruta, encoding='utf-8').read()
        n = t.count(viejo)
        if n == 0 and nuevo in t:
            continue
        if n != cuenta:
            print('PARA: %s: «%s…» aparece %d veces (se esperaban %d)' % (rel, viejo[:60], n, cuenta))
            return 1
        open(ruta, 'w', encoding='utf-8').write(t.replace(viejo, nuevo))
        hechos += 1
    print('presentación: %d cambios aplicados' % hechos)
    return 0


if __name__ == '__main__':
    sys.exit(main())
