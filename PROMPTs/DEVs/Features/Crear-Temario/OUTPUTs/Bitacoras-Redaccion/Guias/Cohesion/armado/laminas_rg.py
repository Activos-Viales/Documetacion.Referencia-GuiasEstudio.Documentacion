#!/usr/bin/env python3
"""Lleva las láminas de LAM/ a RG/ (carta 037 §3.5, «La lámina y su fuente»).

Por lámina van los dos PNG, el SVG y la definición a la carpeta de su guía (la LC-00, a
02-Mapa-Conceptual/), y el generador a tools/laminas/<ID>/. No van Revision.md,
Aplicacion.md, recortes/, version-*, el LEEME ni el verificador.

En RG/ no va nada de la bitácora (regla 1 de §2):
- La definición pierde las claves de metadatos de bitácora (anclas, fuentes, cartas,
  trazados…). Prueba: el generador, con la definición podada, da un SVG idéntico byte a
  byte al de LAM/; una clave cuya poda cambia el SVG se restituye (se dibuja).
- Además, todo campo «fuentes» (y «fuente_de_contenido») sale de la definición, en
  cualquier nivel: el trazado, ART, las rutas a la bitácora y las referencias que usa el
  verificador (D14). Prueba: el SVG con la definición sin «fuentes» es idéntico byte a byte
  al de LAM/; si no lo es, BLOQUEO y el campo queda.
- El generador pierde en sus comentarios las citas de cartas y fases, y su RAIZ apunta a
  la carpeta de la guía en RG/. Prueba: corrido en una copia de RG/ en el scratchpad, da
  el mismo SVG.
Uso: python3 laminas_rg.py [--seco]
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import AQUI, LAM, RG  # noqa: E402
import v1patrones  # noqa: E402
import v2lista  # noqa: E402

LAMINAS = [  # carpeta de LAM, id, generador, destino en RG
    ('LC-00-Conjunto', 'LC-00', 'lc00.py', '02-Mapa-Conceptual'),
    ('LG-01E-Mapeos-EF-Core', 'LG-01E', 'lg01e.py', 'Guias/01-Arquitectura-NET-Clean'),
    ('HC-01E-Fuera-De-Las-Tablas', 'HC-01E', 'hc01e.py', 'Guias/01-Arquitectura-NET-Clean'),
    ('LG-01-Arquitectura-NET-Clean', 'LG-01', 'lg01.py', 'Guias/01-Arquitectura-NET-Clean'),
    ('LG-02-Pruebas', 'LG-02', 'lg02.py', 'Guias/02-Pruebas'),
    ('LG-03-Desarrollo-Tradicional', 'LG-03', 'lg03.py', 'Guias/03-Desarrollo-Tradicional'),
    ('LG-04-Agentes', 'LG-04', 'lg04.py', 'Guias/04-Agentes'),
    ('LG-05E-SDD-Estandar', 'LG-05E', 'lg05e.py', 'Guias/05-Desarrollo-Con-SDD'),
    ('LG-05-Desarrollo-Con-SDD', 'LG-05', 'lg05.py', 'Guias/05-Desarrollo-Con-SDD'),
    ('LG-06E-Embeddings', 'LG-06E', 'lg06e.py', 'Guias/06-Capa-IA'),
    ('LG-06-Capa-IA', 'LG-06', 'lg06.py', 'Guias/06-Capa-IA'),
    ('LG-07-Aplicaciones-Moviles-UICascaron', 'LG-07', 'lg07.py', 'Guias/07-Aplicaciones-Moviles-UICascaron'),
    ('LG-08-SDD-En-Equipo', 'LG-08', 'lg08.py', 'Guias/08-SDD-En-Equipo'),
    ('LG-ENT-Entorno', 'LG-ENT', 'lgent.py', 'Guias/Complemento-Entorno-Contenedores-Git-CI'),
    ('LG-MAP-Mapas-Y-GIS', 'LG-MAP', 'lgmap.py', 'Guias/Complemento-Mapas-Y-GIS'),
]
JERGA = re.compile(r'\b(cartas?|despacho|EXP2|folio|fase \d{4}|ART:L|DEV:L|PC:L)\b|quien pidió|presidencia|'
                   r'(?<![\w.])(BR|CT|LAM|EXP2)/', re.I)
# Lo que V1 (D14, D19) mide y v1patrones no: el número de fase suelto («despacho de la 1151»,
# «de la↵1325»), «ART §», la mesa y las rutas de la bitácora. La poda de la 1163 los dejaba pasar
# (Cierre.armado-0, BLOQUEO 1).
JERGA_V1 = [
    ('fase (número suelto)', re.compile(r'\b(?:la|de la|en la|tras la|desde la|por la|a la)\s+1[1-4]\d\d\b(?![.,]\d)')),
    ('ancla', re.compile(r'`ART`\s*(?:L\d+|§)|\bART L\d+|\bART §\d')),
    ('la mesa de escritura', re.compile(r'\bla mesa de escritura\b|\binferencia de la mesa\b', re.I)),
    ('ruta de bitácora', re.compile(r'Bitacoras(?:-Redaccion)?/|Expedientes/|PROMPTs/DEVs')),
]
SCRATCH = os.environ.get('SCRATCH') or tempfile.gettempdir()


USA = {'HC-01E': [('LG-01E-Mapeos-EF-Core', 'LG-01E', 'lg01e.py')]}


def hallar_v1(texto):
    """v1patrones más JERGA_V1: [(clase, n.º de renglón, fragmento)]"""
    out = list(v1patrones.hallar(texto))
    for clase, r in JERGA_V1:
        for m in r.finditer(texto):
            out.append((clase, texto.count('\n', 0, m.start()) + 1,
                        texto[max(0, m.start() - 40):m.end() + 30].replace('\n', ' ')))
    return out


def con_bitacora(v):
    return bool(JERGA.search(v) or hallar_v1(v) or v2lista.contar(v))


def rutas_sospechosas(d, ruta=(), out=None):
    """Rutas (claves e índices) de las entradas de un dict cuyo valor (texto o lista de
    textos) trae bitácora."""
    out = [] if out is None else out
    if isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, str) and con_bitacora(v):
                out.append(ruta + (k,))
            elif isinstance(v, list) and v and all(isinstance(x, str) for x in v) and any(con_bitacora(x) for x in v):
                out.append(ruta + (k,))
            else:
                rutas_sospechosas(v, ruta + (k,), out)
    elif isinstance(d, list):
        for i, x in enumerate(d):
            rutas_sospechosas(x, ruta + (i,), out)
    return out


CAMPOS_FUENTES = ('fuentes', 'fuente_de_contenido')


def rutas_fuentes(d, ruta=(), out=None):
    """Rutas de todo campo «fuentes» de la definición, en cualquier nivel (D14)."""
    out = [] if out is None else out
    if isinstance(d, dict):
        for k, v in d.items():
            if k in CAMPOS_FUENTES:
                out.append(ruta + (k,))
            else:
                rutas_fuentes(v, ruta + (k,), out)
    elif isinstance(d, list):
        for i, x in enumerate(d):
            rutas_fuentes(x, ruta + (i,), out)
    return out


def podar(d, ruta):
    """Copia de d sin la entrada de la ruta."""
    import copy
    c = copy.deepcopy(d)
    x = c
    for k in ruta[:-1]:
        x = x[k]
    del x[ruta[-1]]
    return c


def svg_de(carpeta, gen, ident, d, tmp):
    """Corre el generador de LAM en una copia, con la definición d. Devuelve el SVG."""
    dst = os.path.join(tmp, carpeta)
    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(os.path.join(dst, 'Generadores'))
    for a in os.listdir(os.path.join(LAM, carpeta, 'Generadores')):
        if a.endswith('.py'):
            shutil.copy(os.path.join(LAM, carpeta, 'Generadores', a), os.path.join(dst, 'Generadores', a))
    for extra in ('insumos', 'conceptos'):
        if os.path.isdir(os.path.join(LAM, carpeta, extra)):
            shutil.copytree(os.path.join(LAM, carpeta, extra), os.path.join(dst, extra))
    json.dump(d, open(os.path.join(dst, ident + '.def.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    r = subprocess.run([sys.executable, os.path.join('Generadores', gen)], cwd=dst, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    return open(os.path.join(dst, ident + '.svg'), encoding='utf-8').read()


def generador_publico(texto, destino):
    """Comentarios sin citas de cartas ni fases; RAIZ a la carpeta de la guía en RG/."""
    t = re.sub(r'\s*\((?:[^()]*\b(?:carta|fase|LAM/)[^()]*)\)', '', texto)
    t = re.sub(r'\bcartas? \d{3}(?: §[\d.]+)?(?:, (?:regla|§)\s?[\d.]+)?', 'el molde', t)
    n = t.count('RAIZ = os.path.dirname(AQUI)')
    if n != 1:
        raise SystemExit('BLOQUEO: el generador no define RAIZ como se esperaba (%d)' % n)
    t = t.replace('RAIZ = os.path.dirname(AQUI)',
                  "# En el repo de las guías: la definición y el SVG viven en la carpeta de la lámina.\n"
                  "RAIZ = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(AQUI))), %s)"
                  % ', '.join(repr(p) for p in destino.split('/')))
    return t


def main(args):
    seco = '--seco' in args
    tmp = os.path.join(SCRATCH, '1163-laminas')
    os.makedirs(tmp, exist_ok=True)
    informe = {}
    for carpeta, ident, gen, destino in LAMINAS:
        src = os.path.join(LAM, carpeta)
        d = json.load(open(os.path.join(src, ident + '.def.json'), encoding='utf-8'))
        svg_lam = open(os.path.join(src, ident + '.svg'), encoding='utf-8').read()
        base = svg_de(carpeta, gen, ident, d, tmp)
        if base != svg_lam:
            print('BLOQUEO: %s: el generador no reproduce el SVG de LAM/ (¿falta regenerar?)' % ident)
            return 1
        podadas, dibujadas = [], []
        # de atrás hacia adelante, para que la poda de una ruta no corra los índices de otra
        for r in sorted(rutas_sospechosas(d), key=lambda r: [str(x).zfill(6) for x in r], reverse=True):
            prueba = podar(d, r)
            nombre = '/'.join(str(x) for x in r)
            if svg_de(carpeta, gen, ident, prueba, tmp) == svg_lam:
                d = prueba
                podadas.append(nombre)
            else:
                dibujadas.append(nombre)
        # D14: los campos «fuentes», todos; primero juntos y, si el SVG cambia, uno por uno
        fuentes = sorted(rutas_fuentes(d), key=lambda r: [str(x).zfill(6) for x in r], reverse=True)
        fuentes_podadas, fuentes_dibujadas = [], []
        if fuentes:
            prueba = d
            for r in fuentes:
                prueba = podar(prueba, r)
            if svg_de(carpeta, gen, ident, prueba, tmp) == svg_lam:
                d = prueba
                fuentes_podadas = ['/'.join(str(x) for x in r) for r in fuentes]
            else:
                for r in fuentes:
                    prueba = podar(d, r)
                    nombre = '/'.join(str(x) for x in r)
                    if svg_de(carpeta, gen, ident, prueba, tmp) == svg_lam:
                        d = prueba
                        fuentes_podadas.append(nombre)
                    else:
                        fuentes_dibujadas.append(nombre)
                        print('BLOQUEO: %s: quitar «%s» cambia el SVG; el campo queda' % (ident, nombre))
        quedan_fuentes = ['/'.join(str(x) for x in r) for r in rutas_fuentes(d)]
        def_txt = json.dumps(d, ensure_ascii=False, indent=1) + '\n'
        resto = hallar_v1(def_txt)
        resto_v2 = v2lista.contar(def_txt)
        gen_pub = generador_publico(open(os.path.join(src, 'Generadores', gen), encoding='utf-8').read(), destino)
        resto_gen = hallar_v1(gen_pub)
        if resto_gen:
            print('BLOQUEO: %s: el generador público trae bitácora: %s' % (ident, [c for c, _, _ in resto_gen]))
        # prueba del generador público en una copia de RG/
        rg_tmp = os.path.join(tmp, 'RG')
        if os.path.exists(rg_tmp):
            shutil.rmtree(rg_tmp)
        os.makedirs(os.path.join(rg_tmp, destino))
        os.makedirs(os.path.join(rg_tmp, 'tools', 'laminas', ident))
        open(os.path.join(rg_tmp, destino, ident + '.def.json'), 'w', encoding='utf-8').write(def_txt)
        open(os.path.join(rg_tmp, 'tools', 'laminas', ident, gen), 'w', encoding='utf-8').write(gen_pub)
        # una hoja compañera usa el compositor de su lámina, publicado en tools/laminas/<id>/ (HC-01E -> LG-01E)
        for dep_c, dep_id, dep_gen in USA.get(ident, []):
            os.makedirs(os.path.join(rg_tmp, 'tools', 'laminas', dep_id))
            open(os.path.join(rg_tmp, 'tools', 'laminas', dep_id, dep_gen), 'w', encoding='utf-8').write(
                generador_publico(open(os.path.join(LAM, dep_c, 'Generadores', dep_gen), encoding='utf-8').read(), destino))
        for extra in ('insumos', 'conceptos'):
            if os.path.isdir(os.path.join(src, extra)):
                shutil.copytree(os.path.join(src, extra), os.path.join(rg_tmp, destino, extra))
        r = subprocess.run([sys.executable, os.path.join(rg_tmp, 'tools', 'laminas', ident, gen)],
                           cwd=os.path.join(rg_tmp, 'tools', 'laminas', ident), capture_output=True, text=True)
        svg_rg = os.path.join(rg_tmp, destino, ident + '.svg')
        igual = r.returncode == 0 and os.path.exists(svg_rg) and open(svg_rg, encoding='utf-8').read() == svg_lam
        informe[ident] = {'destino': destino, 'podadas': podadas, 'dibujadas_con_bitacora': dibujadas,
                          'fuentes_podadas': len(fuentes_podadas), 'fuentes_que_quedan': quedan_fuentes,
                          'v1_def': [(c, l, f) for c, l, f in resto], 'v2_def': resto_v2,
                          'v1_generador': [(c, l, f) for c, l, f in resto_gen], 'generador_reproduce_svg': igual,
                          'error': r.stderr[-300:] if r.returncode else ''}
        if not igual:
            print('BLOQUEO: %s: el generador público no reproduce el SVG' % ident)
        if not seco:
            dd = os.path.join(RG, destino)
            os.makedirs(dd, exist_ok=True)
            open(os.path.join(dd, ident + '.def.json'), 'w', encoding='utf-8').write(def_txt)
            shutil.copyfile(os.path.join(src, ident + '.svg'), os.path.join(dd, ident + '.svg'))
            for png in (ident + '.png', ident + '-pantalla.png'):
                shutil.copyfile(os.path.join(src, png), os.path.join(dd, png))
            gd = os.path.join(RG, 'tools', 'laminas', ident)
            os.makedirs(gd, exist_ok=True)
            open(os.path.join(gd, gen), 'w', encoding='utf-8').write(gen_pub)
        print('%-7s podadas %-2d dibujadas %-2d fuentes podadas %-2d quedan %d v1 def %-2d v2 def %-2s v1 gen %d · '
              'generador %s' % (
            ident, len(podadas), len(dibujadas), len(fuentes_podadas), len(quedan_fuentes), len(resto),
            sum(resto_v2.values()), len(resto_gen),
            'reproduce el SVG' if igual else 'NO reproduce'))
    os.makedirs(os.path.join(AQUI, 'salida'), exist_ok=True)
    json.dump(informe, open(os.path.join(AQUI, 'salida', 'laminas.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
