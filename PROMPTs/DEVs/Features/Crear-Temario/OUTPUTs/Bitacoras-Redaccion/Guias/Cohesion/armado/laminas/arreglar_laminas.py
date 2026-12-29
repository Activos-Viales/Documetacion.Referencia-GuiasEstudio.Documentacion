#!/usr/bin/env python3
"""Arreglos de las láminas en LAM/ antes de copiarlas a RG/ (fase 1163).

Toda corrección va en la definición (o en el verificador), nunca en el SVG: el
SVG y los PNG salen después del generador de cada carpeta (render.sh).

Qué arregla, y por qué:
- Errata 2.1.3 §3, las cuatro notas del verificador de la 1325
  (LAM/Ajuste-1325.md, «Verificador»):
    1. LG-06: el gateway queda fuera de «Tu máquina». Lo hace el generador
       (tipo `recuadro`, en lg06.py) y la definición (el gateway y la red
       interna, dentro del recuadro). Ese cambio ya se aplicó a mano con el
       script de esta fase y queda en el diff; acá sólo se comprueba.
    2. LEEME de la LG-06, renglón 7: medidas viejas. Lo arregla render.sh,
       que mide los PNG y reescribe las medidas.
    3. verificar_lc00.py da verde con LC00_PRIVADOS vacía: ahora rojo.
    4. LG-03 no dice qué es «C»: la nota 20 lo define.
  Y la de la 1251: verificar_lg05e.py da verde con LG05E_PRIVADOS vacía: rojo.
- Decisión 13 (carta 037) y despacho 1163 §3: «SDD estándar» y «estándar de la
  industria» pasan a «SDD (Spec Kit)» en LG-05E, LG-03 y LC-00 (definición,
  generador, verificador y LEEME); la LG-05E suma la línea de qué es Spec Kit.
- Decisión 6: la LG-05 dice «Variante: SDD continuo».
- Regla 1 de §2 (y V1 del despacho §4): ningún texto dibujado dice «quien
  pidió». Los rótulos pierden «borrador para la revisión de quien pidió» y
  «ajuste tras la aprobación de quien pidió»; los verificadores, igual.

Cada reemplazo es exacto y lleva la cuenta esperada: si no coincide, para.
Es idempotente: si ya está el texto nuevo y no el viejo, lo salta.
Uso: python3 arreglar_laminas.py
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
LAM = os.path.normpath(os.path.join(AQUI, *['..'] * 5, 'Laminas'))

Q_AJ = ' · ajuste tras la aprobación de quien pidió'
Q_BO = ' · borrador para la revisión de quien pidió'

VACIA_LC00 = (
    "    # privado\n"
    "    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()\n",
    "    # privado\n"
    "    # 1163 (errata 2.1.3 §3, nota 3 de la 1325): sin la lista, el control no\n"
    "    # corrió, y eso es rojo, no verde.\n"
    "    if not PROHIBIDO:\n"
    "        fallas['privado'].append('LC00_PRIVADOS vacía: sin la lista de términos el control no corrió')\n"
    "    todo = ' '.join(''.join(s for s, _ in t['seg']) for t in L.textos).lower()\n",
)
VACIA_LG05E = (
    "    # 10. Privado ----------------------------------------------------------\n"
    "    todo = [t['texto'] for t in p.textos]\n",
    "    # 10. Privado ----------------------------------------------------------\n"
    "    # 1163 (errata 2.1.3 §3): sin la lista, el control no corrió: rojo.\n"
    "    if not PROHIBIDO:\n"
    "        falla('10 privado', 'LG05E_PRIVADOS vacía: sin la lista de términos el control no corrió')\n"
    "    todo = [t['texto'] for t in p.textos]\n",
)

C_VIEJO_T = '"titulo": "Con C (guía 5): otra línea, como contraste"'
C_NUEVO_T = C_VIEJO_T  # el título nuevo no entraba en la caja (control «caja»): C se define en el texto
C_VIEJO_X = ('"texto": "El SDD estándar parte de una funcionalidad, con un desarrollador y su agente. '
             'No baja de la historia elegida ni sigue este recorrido."')
C_NUEVO_X = ('"texto": "C es el desarrollo con SDD de la guía 5, con Spec Kit: parte de una funcionalidad, '
             'con un desarrollador y su agente. No baja de la historia elegida ni sigue este recorrido."')

E_VIEJO = ('«Estándar» quiere decir aquí la herramienta abierta (MIT) que GitHub publicó el 2/9/2025 y '
           'mantiene con su personal y la comunidad; no es una norma de un organismo.')
E_NUEVO = ('Spec Kit es una herramienta abierta (MIT): la creó GitHub, que la publicó el 2/9/2025 y la '
           'mantiene con su personal y la comunidad. No es una norma de un organismo.')

# (carpeta, archivo relativo, viejo, nuevo, cuenta esperada del viejo)
CAMBIOS = [
    # --- LC-00 -------------------------------------------------------------
    ('LC-00-Conjunto', 'LC-00.def.json', Q_AJ, '', 1),
    ('LC-00-Conjunto', 'Generadores/verificar_lc00.py', "'ajuste tras la aprobación de quien pidió', ", '', 1),
    ('LC-00-Conjunto', 'Generadores/verificar_lc00.py', VACIA_LC00[0], VACIA_LC00[1], 1),
    ('LC-00-Conjunto', 'LEEME.md', 'SDD estándar de la industria', 'SDD (Spec Kit)', None),
    ('LC-00-Conjunto', 'LEEME.md', 'SDD estándar', 'SDD (Spec Kit)', None),
    # --- LG-01 -------------------------------------------------------------
    ('LG-01-Arquitectura-NET-Clean', 'LG-01.def.json', 'la forma de esta guía, por decisión de quien pidió',
     'la forma de esta guía, por decisión del proyecto', 1),
    ('LG-01-Arquitectura-NET-Clean', 'LG-01.def.json', 'LG-01 2.1 · pizarra' + Q_AJ, 'LG-01 2.1 · pizarra', 1),
    ('LG-01-Arquitectura-NET-Clean', 'Generadores/verificar_lg01.py', 'LG-01 2.1 · pizarra' + Q_AJ,
     'LG-01 2.1 · pizarra', 1),
    # --- LG-02 -------------------------------------------------------------
    ('LG-02-Pruebas', 'LG-02.def.json', 'LG-02 2.0 · pizarra' + Q_BO, 'LG-02 2.0 · pizarra', 1),
    # --- LG-03 -------------------------------------------------------------
    ('LG-03-Desarrollo-Tradicional', 'LG-03.def.json', C_VIEJO_X, C_NUEVO_X, 1),
    ('LG-03-Desarrollo-Tradicional', 'LG-03.def.json', 'LG-03 2.1 · pizarra' + Q_AJ + ' · 2026-12-09',
     'LG-03 2.2 · pizarra · 2026-12-10', 1),
    ('LG-03-Desarrollo-Tradicional', 'Generadores/verificar_lg03.py',
     'LG-03 2.1 · pizarra' + Q_AJ + ' · 2026-12-09', 'LG-03 2.2 · pizarra · 2026-12-10', 1),
    ('LG-03-Desarrollo-Tradicional', 'LEEME.md', 'SDD estándar', 'SDD (Spec Kit)', None),
    # --- LG-04 -------------------------------------------------------------
    ('LG-04-Agentes', 'LG-04.def.json', 'LG-04 2.0 · pizarra' + Q_BO, 'LG-04 2.0 · pizarra', 1),
    ('LG-04-Agentes', 'Generadores/verificar_lg04.py', 'LG-04 2.0 · pizarra' + Q_BO, 'LG-04 2.0 · pizarra', 1),
    # --- LG-05 (complementaria de la guía 5, decisión 6) ---------------------
    ('LG-05-Desarrollo-Con-SDD', 'LG-05.def.json', '"Guía 5 · Desarrollo con SDD: el mapa en dos niveles"',
     '"Guía 5 · Variante: SDD continuo · el mapa en dos niveles"', 1),
    ('LG-05-Desarrollo-Con-SDD', 'LG-05.def.json', 'LG-05 2.0 · pizarra' + Q_BO + ' · 2026-12-08',
     'LG-05 2.1 · pizarra · 2026-12-10', 1),
    ('LG-05-Desarrollo-Con-SDD', 'Generadores/verificar_lg05.py', 'LG-05 2.0 · pizarra' + Q_BO + ' · 2026-12-08',
     'LG-05 2.1 · pizarra · 2026-12-10', 1),
    # --- LG-05E ------------------------------------------------------------
    ('LG-05E-SDD-Estandar', 'LG-05E.def.json', '"Guía 5 · C, SDD estándar de la industria: el ciclo de Spec Kit"',
     '"Guía 5 · C · SDD (Spec Kit)"', 1),
    ('LG-05E-SDD-Estandar', 'LG-05E.def.json', '"Guía 5 · C, SDD estándar de la industria (Spec Kit)"',
     '"Guía 5 · C · SDD (Spec Kit)"', 1),
    ('LG-05E-SDD-Estandar', 'LG-05E.def.json', E_VIEJO, E_NUEVO, 1),
    ('LG-05E-SDD-Estandar', 'LG-05E.def.json', 'LG-05E 1.3 · pizarra' + Q_BO + ' · 2026-12-09',
     'LG-05E 1.4 · pizarra · 2026-12-10', 1),
    ('LG-05E-SDD-Estandar', 'Generadores/verificar_lg05e.py', 'LG-05E 1.3 · pizarra' + Q_BO + ' · 2026-12-09',
     'LG-05E 1.4 · pizarra · 2026-12-10', 1),
    ('LG-05E-SDD-Estandar', 'Generadores/verificar_lg05e.py', '«C · SDD estándar de la industria»',
     '«C · SDD (Spec Kit)»', 1),
    ('LG-05E-SDD-Estandar', 'Generadores/lg05e.py', '«C · SDD estándar de la industria»', '«C · SDD (Spec Kit)»', 1),
    ('LG-05E-SDD-Estandar', 'Generadores/verificar_lg05e.py', VACIA_LG05E[0], VACIA_LG05E[1], 1),
    ('LG-05E-SDD-Estandar', 'LEEME.md', 'SDD estándar de la industria', 'SDD (Spec Kit)', None),
    ('LG-05E-SDD-Estandar', 'LEEME.md', 'SDD estándar', 'SDD (Spec Kit)', None),
    # --- LG-06 -------------------------------------------------------------
    ('LG-06-Capa-IA', 'LG-06.def.json', 'LG-06 2.1 · pizarra' + Q_AJ + ' · 2026-12-09',
     'LG-06 2.2 · pizarra · 2026-12-10', 1),
    ('LG-06-Capa-IA', 'Generadores/verificar_lg06.py', 'LG-06 2.1 · pizarra' + Q_AJ + ' · 2026-12-09',
     'LG-06 2.2 · pizarra · 2026-12-10', 1),
    # --- LG-07 -------------------------------------------------------------
    ('LG-07-Aplicaciones-Moviles-UICascaron', 'LG-07.def.json', 'LG-07 2.0 · pizarra' + Q_BO, 'LG-07 2.0 · pizarra', 1),
    ('LG-07-Aplicaciones-Moviles-UICascaron', 'Generadores/verificar_lg07.py', 'LG-07 2.0 · pizarra' + Q_BO,
     'LG-07 2.0 · pizarra', 1),
    # --- LG-08 (borrador, decisión 4) ---------------------------------------
    ('LG-08-SDD-En-Equipo', 'LG-08.def.json',
     'Borrador: los ids de la guía 8 (EQ-n, U-N14.k y T-N14.k.j) son propuesta, hasta el OK de quien pidió. ',
     'Borrador de la lámina. ', 1),
    ('LG-08-SDD-En-Equipo', 'LG-08.def.json', 'LG-08 1.0 · pizarra' + Q_BO, 'LG-08 1.0 · pizarra · borrador', 1),
    ('LG-08-SDD-En-Equipo', 'Generadores/verificar_lg08.py',
     "    esperado = '%s %s · pizarra · borrador para la revisión de quien pidió · %s' % (",
     "    # 1163 (carta 037, regla 1 de §2): en la hoja, el rótulo del trazado §6 va sin\n"
     "    # «para la revisión de quien pidió»; el trazado no se toca.\n"
     "    rotulos = [x.replace(' para la revisión de quien pidió', '') for x in rotulos]\n"
     "    esperado = '%s %s · pizarra · borrador · %s' % (", 1),
    ('LG-08-SDD-En-Equipo', 'Generadores/verificar_lg08.py',
     "    for x in tz_textos:\n        aguja = limpio(x).rstrip(' ,.')\n",
     "    for x in tz_textos:\n        aguja = limpio(x.replace(' para la revisión de quien pidió', '')).rstrip(' ,.')\n", 1),
    # --- LG-ENT ------------------------------------------------------------
    ('LG-ENT-Entorno', 'LG-ENT.def.json', 'LG-ENT 2.0 · pizarra' + Q_BO, 'LG-ENT 2.0 · pizarra', 1),
    ('LG-ENT-Entorno', 'Generadores/verificar_lgent.py', 'LG-ENT 2.0 · pizarra' + Q_BO, 'LG-ENT 2.0 · pizarra', 1),
    # --- LG-MAP ------------------------------------------------------------
    ('LG-MAP-Mapas-Y-GIS', 'LG-MAP.def.json', 'PROPUESTA = la propone el trazado y la aprueba quien pidió',
     'PROPUESTA = criterio propio de esta guía', 1),
    ('LG-MAP-Mapas-Y-GIS', 'LG-MAP.def.json', 'LG-MAP 2.0 · pizarra' + Q_BO, 'LG-MAP 2.0 · pizarra', 1),
    ('LG-MAP-Mapas-Y-GIS', 'Generadores/verificar_lgmap.py', 'LG-MAP 2.0 · pizarra' + Q_BO, 'LG-MAP 2.0 · pizarra', 1),
]

# la versión de la definición (meta), en las que cambian de contenido
CAMBIOS += [
    ('LG-03-Desarrollo-Tradicional', 'LG-03.def.json', '\n  "version": "2.1",\n', '\n  "version": "2.2",\n', 1),
    ('LG-05-Desarrollo-Con-SDD', 'LG-05.def.json', '\n    "version": "2.0",\n', '\n    "version": "2.1",\n', 1),
    ('LG-05E-SDD-Estandar', 'LG-05E.def.json', '\n  "version": "1.3",\n', '\n  "version": "1.4",\n', 1),
    ('LG-06-Capa-IA', 'LG-06.def.json', '\n  "version": "2.1",\n', '\n  "version": "2.2",\n', 1),
]


def main():
    hechos = saltados = 0
    for carpeta, rel, viejo, nuevo, cuenta in CAMBIOS:
        ruta = os.path.join(LAM, carpeta, rel)
        t = open(ruta, encoding='utf-8').read()
        n = t.count(viejo)
        if n == 0 and (cuenta is None or not nuevo or nuevo in t):
            saltados += 1
            continue
        if cuenta is not None and n != cuenta:
            print('PARA: %s/%s: «%s…» aparece %d veces, se esperaban %d' % (carpeta, rel, viejo[:50], n, cuenta))
            return 1
        if n == 0:
            print('PARA: %s/%s: no está «%s…»' % (carpeta, rel, viejo[:50]))
            return 1
        open(ruta, 'w', encoding='utf-8').write(t.replace(viejo, nuevo))
        hechos += 1
    # la nota 1 de la 1325 (gateway dentro de «Tu máquina») ya está en la definición
    import json
    d = json.load(open(os.path.join(LAM, 'LG-06-Capa-IA', 'LG-06.def.json'), encoding='utf-8'))
    cen = d['zonas'][0]['centro']
    rec = [b for b in cen if b.get('id') == 'R-eco-maquina']
    if not rec or rec[0].get('tipo') != 'recuadro' or rec[0]['hijos'][0].get('id') != 'A-eco-gateway':
        print('PARA: LG-06: el gateway no está dentro del recuadro «Tu máquina»')
        return 1
    print('arreglos: %d aplicados, %d ya estaban' % (hechos, saltados))
    return 0


if __name__ == '__main__':
    sys.exit(main())
