#!/usr/bin/env python3
"""Corre el verificador de cada lámina de LAM/ con la lista de términos privados.

La lista no se escribe acá ni en ningún informe: se lee, al correr, del bloque
V2 del despacho de la fase 1163 (entre <!-- V2-INICIO --> y <!-- V2-FIN -->),
y se pasa a cada verificador por su variable <ID>_PRIVADOS. De cada expresión
regular se toman las alternativas literales (sin \\b, con \\. como punto).

Además, por lámina, el control de las marcas «A CONSTRUIR» (marcas.py, D45): una marca
que nombra un ejemplo construido o una pieza publicada da rojo, salvo excepción escrita
en la definición. Se imprime en un segundo renglón, y cada rojo en el suyo.

Uso:  python3 verificar_todas.py [--vacia] [carpeta ...]
      --vacia corre con la variable vacía (prueba: tiene que dar rojo).
      Una carpeta «<carpeta>.prueba-<algo>» (copia hermana para una falla plantada) corre
      con el verificador de <carpeta>.
Sale con 1 si algún verificador da rojo. Imprime sólo el veredicto por lámina.
"""
import os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import marcas  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
CT = os.path.normpath(os.path.join(AQUI, *['..'] * 6))
LAM = os.path.join(CT, 'OUTPUTs', 'Laminas')
DESPACHO = os.path.join(CT, 'OUTPUTs', 'Expedientes', '0002-Construccion-Guias', 'evidencia',
                        '019-despachos', 'despacho-1163.md')
SPECKIT = os.environ.get('LG05E_SPECKIT', '')
BR = os.path.join(CT, 'OUTPUTs', 'Bitacoras-Redaccion', 'Guias')
# D14: la ruta del trazado no va en la definición que se publica; el verificador la recibe acá.
# El repositorio de las guías: la LG-01E se verifica contra el anexo armado que se publica.
RG = os.path.normpath(os.path.join(CT, *['..'] * 5, 'Documetacion.Referencia-GuiasEstudio'))
ARGS = {
    'LG-03-Desarrollo-Tradicional': ['--trazado', os.path.join(BR, '03-Desarrollo-Tradicional', 'Trazado.md')],
    'LG-01E-Mapeos-EF-Core': ['--contrato', os.path.join(BR, 'Cohesion', 'G1-MAP', 'Poster', 'Contrato.md'),
                              '--inventario', os.path.join(BR, 'Cohesion', 'G1-MAP', 'Poster', 'Carta.md'),
                              '--anexo', os.path.join(RG, 'Guias', '01-Arquitectura-NET-Clean', 'Anexo-Mapeos-EF-Core.md')],
    'HC-01E-Fuera-De-Las-Tablas': ['--anexo', os.path.join(RG, 'Guias', '01-Arquitectura-NET-Clean', 'Anexo-Mapeos-EF-Core.md'),
           '--inventario', os.path.join(BR, 'Cohesion', 'G1-MAP', 'Poster', 'Inventario-1.2.casos.json'),
           '--lg', os.path.join(LAM, 'LG-01E-Mapeos-EF-Core', 'LG-01E.def.json'),
           '--salida', os.path.join(RG, 'Ejemplos', '01-Clean', 'EJ-N2.15-Anexo-Mapeos', 'SALIDA.md'),
           '--png', 'HC-01E.png',
           '--filas', os.path.join(RG, *'Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/src/EJ-N2.15.Anexo.Mapeos/Filas'.split('/')),
           '--p2', os.path.join(RG, 'Guias', '01-Arquitectura-NET-Clean', 'Arquitectura-NET-Clean-2-Persistencia-EF-Core.md')],
}

VERIF = {  # carpeta -> (script, variable)
    'LC-00-Conjunto': ('verificar_lc00.py', 'LC00_PRIVADOS'),
    'LG-01-Arquitectura-NET-Clean': ('verificar_lg01.py', 'LG01_PRIVADOS'),
    'LG-01E-Mapeos-EF-Core': ('verificar_lg01e.py', 'LG01E_PRIVADOS'),
    'HC-01E-Fuera-De-Las-Tablas': ('verificar_hc01e.py', 'HC01E_PRIVADOS'),
    'LG-02-Pruebas': ('verificar_lg02.py', 'LG02_PRIVADOS'),
    'LG-03-Desarrollo-Tradicional': ('verificar_lg03.py', 'LG03_PRIVADOS'),
    'LG-04-Agentes': ('verificar_lg04.py', 'LG04_PRIVADOS'),
    'LG-05-Desarrollo-Con-SDD': ('verificar_lg05.py', 'LG05_PRIVADOS'),
    'LG-05E-SDD-Estandar': ('verificar_lg05e.py', 'LG05E_PRIVADOS'),
    'LG-06E-Embeddings': ('verificar_lg06e.py', 'LG06E_PRIVADOS'),
    'LG-06-Capa-IA': ('verificar_lg06.py', 'LG06_PRIVADOS'),
    'LG-07-Aplicaciones-Moviles-UICascaron': ('verificar_lg07.py', 'LG07_PRIVADOS'),
    'LG-08-SDD-En-Equipo': ('verificar_lg08.py', 'LG08_PRIVADOS'),
    'LG-ENT-Entorno': ('verificar_lgent.py', 'LGENT_PRIVADOS'),
    'LG-MAP-Mapas-Y-GIS': ('verificar_lgmap.py', 'LGMAP_PRIVADOS'),
}


def terminos():
    t = open(DESPACHO, encoding='utf-8').read()
    bloque = t.split('<!-- V2-INICIO -->', 1)[1].split('<!-- V2-FIN -->', 1)[0]
    out = []
    for ln in bloque.splitlines():
        if ':' not in ln or ln.startswith('```'):
            continue
        expr = ln.split(':', 1)[1].strip()
        for alt in expr.split('|'):
            lit = alt.replace('\\b', '').replace('\\.', '.').strip()
            # Una sigla corta con \b (o de la clase «sesión», que distingue
            # mayúsculas) no sirve como subcadena sin mayúsculas: daría falsos
            # positivos («Infrastructure»). Ésas las mira el control V2 del armado,
            # con la expresión entera (armado/v2lista.py).
            if '\\b' in alt and len(lit) <= 5 and lit.upper() == lit:
                continue
            if lit:
                out.append(lit)
    return out


def main(args):
    vacia = '--vacia' in args
    carpetas = [a for a in args if not a.startswith('-')] or list(VERIF)
    lista = '' if vacia else ','.join(terminos())
    rojo = 0
    for c in carpetas:
        base = re.sub(r'\.prueba-[\w-]+$', '', c)
        script, var = VERIF[base]
        env = dict(os.environ)
        for v in [x[1] for x in VERIF.values()]:
            env.pop(v, None)
        env[var] = lista
        if SPECKIT:
            env['LG05E_SPECKIT'] = SPECKIT
        p = subprocess.run([sys.executable, os.path.join('Generadores', script)] + ARGS.get(base, []),
                           cwd=os.path.join(LAM, c),
                           env=env, capture_output=True, text=True)
        salida = (p.stdout + p.stderr).strip().splitlines()
        ult = [l for l in salida if l.startswith(('VERDE', 'ROJO', 'Traceback'))] or salida[-1:]
        print('%-40s salida %d · %s' % (c, p.returncode, (ult[0] if ult else '')[:110]))
        if p.returncode != 0:
            rojo = 1
            if '-v' in args:
                for l in salida[-15:]:
                    # nunca se imprime la lista: los verificadores no la repiten
                    print('    ' + l[:200])
        n, rojos, usadas = marcas.controlar_carpeta(os.path.join(LAM, c))
        distintas = len({(r[0], r[3]) for r in rojos})
        print('%-40s A CONSTRUIR · %s · %d marcas, %d en rojo, %d excepciones' % (
            '', 'ROJO' if rojos else 'VERDE', n, distintas, len(usadas)))
        for r in rojos:
            print('    ROJO %s · %s · %s (%s)%s' % (c, r[0], r[1], r[2], (' · «%s»' % r[3][:70]) if r[3] else ''))
        if rojos:
            rojo = 1
    return rojo


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
