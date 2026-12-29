"""Lee la lista V2 del despacho de la fase 1163 al correr (no la copia).

clases() -> [(clase, regex compilada)]: sin distinguir mayúsculas, salvo «sesión».
"""
import os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
CT = os.path.normpath(os.path.join(AQUI, *['..'] * 5))
DESPACHO = os.path.join(CT, 'OUTPUTs', 'Expedientes', '0002-Construccion-Guias', 'evidencia',
                        '019-despachos', 'despacho-1163.md')


def clases():
    t = open(DESPACHO, encoding='utf-8').read()
    bloque = t.split('<!-- V2-INICIO -->', 1)[1].split('<!-- V2-FIN -->', 1)[0]
    out = []
    for ln in bloque.splitlines():
        if ln.startswith('```') or ':' not in ln:
            continue
        clase, expr = ln.split(':', 1)
        clase = clase.strip()
        flags = 0 if clase == 'sesión' else re.I
        out.append((clase, re.compile(expr.strip(), flags)))
    if len(out) < 5:
        # sin la lista entera, el control no corre: rojo, no verde (errata 2.1.3 §3)
        raise SystemExit('V2: la lista del despacho no dio sus cinco clases (%d)' % len(out))
    return out


def contar(texto):
    """{clase: n} de coincidencias en el texto."""
    return {c: len(r.findall(texto)) for c, r in clases() if r.search(texto)}
