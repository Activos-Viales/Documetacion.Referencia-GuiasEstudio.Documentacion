#!/usr/bin/env python3
"""V8 · README y CHANGELOG (carta 037 §3.6 y §3.7).

README.md:
- están las rutas RL-1 a RL-8 (`ART` §4.3.2; la RL-7, «Entity Framework y Clean», es de la 0.5.0; la RL-8, «Recibo un sistema hecho», de la 0.7.0), cada una en su fila, con al menos un enlace;
- cada enlace de cada ruta lleva a un archivo que existe y a una sección que existe
  (<a id> o, si no, ancla de título, que se cuenta aparte);
- el árbol de su §5 («El árbol del repositorio») nombra carpetas y archivos que existen.
CHANGELOG.md:
- dice el temario 2.1.3;
- tiene una fila por guía (1 a 8) y por complemento (Entorno, Mapas), con enlace que resuelve;
- todo enlace suyo resuelve.
Lista vacía (--vacia: ninguna ruta RL que buscar) o README ausente: rojo.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (BLOQUEO, ROJO, VERDE, Anclas, bloques, enlaces, leer, resolver, args, terminar)  # noqa: E402

RUTAS = ['RL-%d' % i for i in range(1, 9)]  # ocho desde la 0.7.0 (RL-8)
PIEZAS_CL = ['Guias/01-', 'Guias/02-', 'Guias/03-', 'Guias/04-', 'Guias/05-', 'Guias/06-', 'Guias/07-', 'Guias/08-',
             'Guias/Complemento-Entorno', 'Guias/Complemento-Mapas']
NOMBRE = re.compile(r'^[\w.-]+/?$')


def arbol(t):
    """[(ruta, renglón)] del bloque de código de la sección del árbol."""
    sec = re.split(r'^## ', t, flags=re.M)
    cuerpo = next((s for s in sec if re.match(r'\d+\. El árbol', s)), None)
    if cuerpo is None:
        return None
    off = t.index(cuerpo)
    out, pila = [], []
    for cod, ini, s in bloques(cuerpo):
        if not cod:
            continue
        for k, ln in enumerate(s.splitlines()[1:-1]):
            m = re.match(r'^((?:│   |    )*)(?:├── |└── )(.*)$', ln)
            if not m:
                continue
            nivel = len(m.group(1)) // 4
            # el primer token es un nombre; los siguientes, sólo si forman una lista de carpetas
            nombres, sep_previo = [], None
            for tok in re.finditer(r'(\S+)(\s*)', m.group(2).strip()):
                # en una lista de carpetas («01-Clean/  02-Pruebas/») van a dos espacios y con «/»;
                # el comentario de la columna de la derecha va más lejos o no es un nombre
                if not NOMBRE.match(tok.group(1)) or (sep_previo is not None and (
                        sep_previo != '  ' or not tok.group(1).endswith('/'))):
                    break
                nombres.append(tok.group(1))
                sep_previo = tok.group(2)
            if not nombres:
                continue
            pila = pila[:nivel]
            renglon = t.count('\n', 0, off + ini) + 2 + k
            for n in nombres:
                out.append(('/'.join(pila + [n.rstrip('/')]), renglon))
            if nombres[0].endswith('/') and len(nombres) == 1:
                pila.append(nombres[0].rstrip('/'))
    return out


def main():
    raiz, vacia, salida = args()
    rd, cl = os.path.join(raiz, 'README.md'), os.path.join(raiz, 'CHANGELOG.md')
    if not os.path.isfile(rd):
        terminar('V8', ROJO, 'no hay README.md en la raíz', {}, salida)
    rutas = [] if vacia else RUTAS
    if not rutas:
        terminar('V8', ROJO, 'lista de rutas vacía: el control no mira nada', {}, salida)
    t = leer(rd)
    cache, rojos, titulo = Anclas(), [], []
    filas = {}
    for i, ln in enumerate(t.splitlines(), 1):
        m = re.match(r'^\|\s*(RL-\d+)\s*\|', ln)
        if m:
            filas[m.group(1)] = (i, ln)
    detalle = {}
    for r in rutas:
        if r not in filas:
            rojos.append({'archivo': 'README.md', 'ruta': r, 'falla': 'la ruta no está'})
            continue
        i, ln = filas[r]
        enl = enlaces(ln)
        detalle[r] = {'L': i, 'enlaces': len(enl)}
        if not enl:
            rojos.append({'archivo': 'README.md', 'L': i, 'ruta': r, 'falla': 'la ruta no tiene enlaces'})
        for _, dest, _ in enl:
            est, _ = resolver(raiz, 'README.md', dest, cache)
            if est in ('sin-archivo', 'sin-ancla', 'fuera'):
                rojos.append({'archivo': 'README.md', 'L': i, 'ruta': r, 'destino': dest, 'falla': est})
            elif est == 'ok-titulo':
                titulo.append({'L': i, 'destino': dest})
    # el árbol
    nodos = arbol(t)
    if nodos is None:
        rojos.append({'archivo': 'README.md', 'falla': 'no hay sección del árbol'})
        nodos = []
    for ruta, ln in nodos:
        if not os.path.exists(os.path.join(raiz, ruta)):
            rojos.append({'archivo': 'README.md', 'L': ln, 'arbol': ruta, 'falla': 'no existe'})
    # el CHANGELOG
    cl_res = {}
    if not os.path.isfile(cl):
        rojos.append({'archivo': 'CHANGELOG.md', 'falla': 'no existe'})
    else:
        c = leer(cl)
        if '2.1.3' not in c:
            rojos.append({'archivo': 'CHANGELOG.md', 'falla': 'no nombra el temario 2.1.3'})
        enl = enlaces(c)
        for p in PIEZAS_CL:
            if not any(d.startswith(p) for _, d, _ in enl):
                rojos.append({'archivo': 'CHANGELOG.md', 'pieza': p, 'falla': 'sin fila con enlace'})
        malos = 0
        for _, dest, ln in enl:
            est, _ = resolver(raiz, 'CHANGELOG.md', dest, cache)
            if est in ('sin-archivo', 'sin-ancla', 'fuera'):
                malos += 1
                rojos.append({'archivo': 'CHANGELOG.md', 'L': ln, 'destino': dest, 'falla': est})
        cl_res = {'enlaces': len(enl), 'rotos': malos}
    res = ('README: %d de %d rutas, %d enlaces en las rutas (%d sólo por título); árbol: %d nodos; '
           'CHANGELOG: %s; rojos %d' % (len(detalle), len(RUTAS), sum(d['enlaces'] for d in detalle.values()), len(titulo),
                                        len(nodos), cl_res or 'falta', len(rojos)))
    terminar('V8', ROJO if rojos else VERDE, res, {'rutas': detalle, 'rojos': rojos, 'solo_por_titulo': titulo,
                                                   'arbol': [n for n, _ in nodos], 'changelog': cl_res}, salida)


if __name__ == '__main__':
    main()
