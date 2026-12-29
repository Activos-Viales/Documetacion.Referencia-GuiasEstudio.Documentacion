#!/usr/bin/env python3
"""Asienta en el LEEME de cada lámina de LAM/ lo que cambió en la fase 1163.

- LG-06, nota 2 de la 1325: las medidas del renglón 7 (y las de «Zonas») se
  reescriben con lo que miden los PNG renderizados (no se copian de memoria).
- En todas: una sección final «Fase 1163 (armado)» con el cambio, idempotente.
Uso: python3 leeme_1163.py
"""
import os
import re
import sys

from PIL import Image

Image.MAX_IMAGE_PIXELS = None
AQUI = os.path.dirname(os.path.abspath(__file__))
LAM = os.path.normpath(os.path.join(AQUI, *['..'] * 5, 'Laminas'))
MARCA = '## Fase 1163 (armado)'

COMUN = ('El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien '
         'pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; '
         'despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador '
         'de esta carpeta y `armado/laminas/render.sh`.')

NOTAS = {
    'LC-00-Conjunto': COMUN + ' **Nota 3 de la 1325:** `verificar_lc00.py` da rojo con `LC00_PRIVADOS` vacía '
                      '(antes, verde). Decisión 13: este LEEME dice «SDD (Spec Kit)».',
    'LG-01-Arquitectura-NET-Clean': COMUN + ' La rama «Controladores» dice «por decisión del proyecto».',
    'LG-02-Pruebas': COMUN,
    'LG-03-Desarrollo-Tradicional': COMUN + ' **2.2. Nota 4 de la 1325:** la nota 20 dice qué es C («C es el '
                                    'desarrollo con SDD de la guía 5, con Spec Kit…»); el control 14 lo exige '
                                    '(falla plantada: sin «C es», rojo). Decisión 13: sin «SDD estándar».',
    'LG-04-Agentes': COMUN,
    'LG-05-Desarrollo-Con-SDD': COMUN + ' **2.1. Decisión 6:** el título dice «Variante: SDD continuo»; es la '
                                'lámina complementaria de la guía 5. El control 1 (cobertura) da rojo contra '
                                '`TR5` 2.2 (faltan T-N8.0.5, T-N8.0.6, T-N8.3.4 y T-N8.4.4): la cobertura de la '
                                'guía 5 es de la LG-05E. Queda para la presidencia.',
    'LG-05E-SDD-Estandar': COMUN + ' **1.4. Decisión 13:** el título es «Guía 5 · C · SDD (Spec Kit)», y la '
                           'nota del mapa dice qué es Spec Kit (abierta, la creó y la mantiene GitHub; no es '
                           'una norma). `verificar_lg05e.py` da rojo con `LG05E_PRIVADOS` vacía (lo vio la '
                           'presidencia al cerrar la 1251).',
    'LG-06-Capa-IA': COMUN + ' **2.2. Nota 1 de la 1325:** el gateway va dentro de «Tu máquina», con un tipo '
                     'nuevo del generador, `recuadro` (rótulo arriba y bloques encadenados adentro); el control '
                     '12 lo exige (falla plantada: el gateway afuera, rojo). **Nota 2:** las medidas de este '
                     'LEEME son las de los PNG. El control 1 acepta T-N12.3.6 en el trazado (la errata ya lo '
                     'llevó). `LG06_PRIVADOS` vacía da rojo (antes, aviso).',
    'LG-07-Aplicaciones-Moviles-UICascaron': COMUN,
    'LG-08-SDD-En-Equipo': COMUN + ' La nota de entrada pierde «son propuesta, hasta el OK de quien pidió» '
                           '(el OK llegó: carta 037, decisión 12). El verificador toma el rótulo del trazado §6 '
                           'sin «para la revisión de quien pidió»; el trazado no se tocó.',
    'LG-ENT-Entorno': COMUN,
    'LG-MAP-Mapas-Y-GIS': COMUN + ' La leyenda dice «PROPUESTA = criterio propio de esta guía».',
}


def tam(ruta):
    return Image.open(ruta).size


def main():
    # LG-06: medidas reales
    d = os.path.join(LAM, 'LG-06-Capa-IA')
    wp, hp = tam(os.path.join(d, 'LG-06-pantalla.png'))
    wi, hi = tam(os.path.join(d, 'LG-06.png'))
    ruta = os.path.join(d, 'LEEME.md')
    t = open(ruta, encoding='utf-8').read()
    t2 = re.sub(r'`LG-06-pantalla\.png` \(\d+ × \d+ px\) y `LG-06\.png` \(impresión, \d+ × \d+ px\)',
                '`LG-06-pantalla.png` (%d × %d px) y `LG-06.png` (impresión, %d × %d px)' % (wp, hp, wi, hi), t,
                count=1)
    t2 = re.sub(r'el alto lo da el contenido \(\d+ px\)', 'el alto lo da el contenido (%d px)' % hp, t2, count=1)
    if t2 != t:
        open(ruta, 'w', encoding='utf-8').write(t2)
    n = 0
    for carpeta, nota in NOTAS.items():
        ruta = os.path.join(LAM, carpeta, 'LEEME.md')
        t = open(ruta, encoding='utf-8').read()
        if MARCA in t:
            continue
        open(ruta, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n\n' + MARCA + '\n\n2026-12-10, armador '
                                                 '(carta 037 §3.5; despacho 1163 §3). ' + nota + '\n')
        n += 1
    print('LG-06: pantalla %d × %d, impresión %d × %d · LEEME asentados: %d' % (wp, hp, wi, hi, n))
    return 0


if __name__ == '__main__':
    sys.exit(main())
