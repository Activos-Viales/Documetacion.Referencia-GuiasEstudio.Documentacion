#!/usr/bin/env python3
"""Control de las marcas «A CONSTRUIR» de una lámina (D45).

«A CONSTRUIR» quiere decir «lo produce la construcción». En lo que se publica, una marca
que nombra un ejemplo ya construido, o una pieza ya publicada, quedó vieja: da rojo.

Qué nombra una marca. Se toma la cadena de la definición que dice «A CONSTRUIR» y se parte
por « · » (el separador de las láminas). Si el trozo que lleva la marca nombra ejemplos
(«EJ-N4.17 A CONSTRUIR»), la marca nombra ésos. Si no nombra ninguno («A CONSTRUIR»,
«A CONSTRUIR · Razor»), la marca habla de su elemento: nombra los ejemplos de todas las
cadenas del elemento (el diccionario o la lista que la contiene, con sus listas de cadenas),
por ejemplo el «t» de la caja del artefacto o las «lineas» de una nota.
Las piezas: «guía N», «LG-xx» o «LC-00» en el trozo de la marca, y «guía aparte» o
«lámina aparte» (una pieza sin nombre, que queda vieja cuando todas las guías del temario
están publicadas).

Construido (la regla del obrador de LC-00): una carpeta en Ejemplos/ o Integracion/ del
repositorio de las guías cuyo nombre es el id exacto, solo o seguido de «-», con un
SALIDA*.md adentro. Publicado: la guía N tiene carpeta «0N-…» con un .md en Guias/; la
lámina tiene su .def.json en Guias/ o en 02-Mapa-Conceptual/.

Excepciones: en la definición, clave «excepciones_a_construir», lista de
{"elemento": <id del elemento o su ruta>, "nombra": [<ejemplos o piezas>], "motivo": <texto>}.
Una excepción sin motivo, o que ya no corresponde a ninguna marca en rojo, también da rojo.
"""
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
CT = os.path.normpath(os.path.join(AQUI, *['..'] * 6))
RG = os.path.normpath(os.path.join(CT, *['..'] * 5, 'Documetacion.Referencia-GuiasEstudio'))
TEMARIO = os.path.join(RG, '00-Temario', 'README.md')
CLAVE = 'excepciones_a_construir'
MARCA = 'A CONSTRUIR'
ID_EJ = r'EJ-N\d+\.[0-9A-Za-z]+'
SEP = ' · '


def construidos(repo=RG):
    hay = set()
    for base in ('Ejemplos', 'Integracion'):
        for raiz, dirs, archivos in os.walk(os.path.join(repo, base)):
            dirs[:] = [x for x in dirs if x not in ('.git', 'bin', 'obj', 'node_modules')]
            m = re.match(r'(%s|ID-\d+)(?:-|$)' % ID_EJ, os.path.basename(raiz))
            if m and any(re.match(r'SALIDA.*\.md$', a) for a in archivos):
                hay.add(m.group(1))
    return hay


def publicadas(repo=RG):
    """Guías publicadas (números), guías del temario y láminas publicadas (ids)."""
    guias = set()
    gdir = os.path.join(repo, 'Guias')
    for c in os.listdir(gdir) if os.path.isdir(gdir) else []:
        m = re.match(r'0?(\d+)-', c)
        if m and any(a.endswith('.md') for a in os.listdir(os.path.join(gdir, c))):
            guias.add(int(m.group(1)))
    temario = set()
    if os.path.isfile(TEMARIO):
        temario = {int(n) for n in re.findall(r'^## Guía (\d+) · ', open(TEMARIO, encoding='utf-8').read(), re.M)}
    laminas = set()
    for base in ('Guias', '02-Mapa-Conceptual'):
        for raiz, dirs, archivos in os.walk(os.path.join(repo, base)):
            for a in archivos:
                if a.endswith('.def.json'):
                    laminas.add(a[:-len('.def.json')])
    return guias, temario, laminas


def expandir(texto):
    """Ids de ejemplo de un texto, con las abreviaturas «EJ-N4.11 · 4.12 · 4.20» y «EJ-N3.4 y 3.5»."""
    out = []
    for m in re.finditer(r'(EJ-N(\d+)\.[0-9A-Za-z]+)((?:\s*(?:·|,|y|a)\s*(?:EJ-N\d+\.)?\d+\.[0-9A-Za-z]+)*)', texto):
        out.append(m.group(1))
        for x in re.findall(r'(?:EJ-N\d+\.)?(\d+)\.([0-9A-Za-z]+)', m.group(3)):
            out.append('EJ-N%s.%s' % x)
    return out


def cadenas(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            if isinstance(v, str):
                yield v
            elif isinstance(v, list):
                for x in v:
                    if isinstance(x, str):
                        yield x
    elif isinstance(o, list):
        for x in o:
            if isinstance(x, str):
                yield x


def nombre_de(elemento, ruta):
    if isinstance(elemento, dict):
        for k in ('id', 'u'):
            if isinstance(elemento.get(k), str):
                return elemento[k]
    return '/'.join(str(x) for x in ruta)


def recorrer(o, ruta=(), elemento=None, ruta_el=()):
    """(cadena con la marca, elemento que la contiene, nombre del elemento)."""
    if isinstance(o, dict):
        if CLAVE in o and not ruta:
            o = {k: v for k, v in o.items() if k != CLAVE}
        for k, v in o.items():
            if isinstance(v, str):
                if MARCA in v:
                    yield v, o, nombre_de(o, ruta)
            else:
                yield from recorrer(v, ruta + (k,), o, ruta)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                if MARCA in v:
                    # una lista de cadenas es el elemento: su nombre es su primer id («T-N1.0.2»)
                    # o, si no lo tiene, el del diccionario que la contiene más la ruta
                    if isinstance(o[0], str) and re.match(r'(T|U|EJ|N|H)-[\w.-]+$', o[0]):
                        yield v, o, o[0]
                    else:
                        yield v, o, '%s/%s' % (nombre_de(elemento, ruta_el), '/'.join(str(x) for x in ruta[len(ruta_el):]))
            else:
                yield from recorrer(v, ruta + (i,), elemento, ruta_el)


def nombrados(cadena, elemento):
    """Lo que nombra la marca: ejemplos y piezas."""
    trozos = [t for t in cadena.split(SEP) if MARCA in t] or [cadena]
    ejs, piezas = [], []
    for t in trozos:
        ejs += expandir(t)
        piezas += ['guía %s' % n for n in re.findall(r'\bguía (\d+)\b', t, re.I)]
        piezas += re.findall(r'\b(L[GC]-[0-9A-Z]+)\b', t)
        piezas += [x.lower() for x in re.findall(r'\b(guía aparte|lámina aparte)\b', t, re.I)]
    if not ejs:
        for c in cadenas(elemento):
            ejs += expandir(c)
    return list(dict.fromkeys(ejs)), list(dict.fromkeys(piezas))


def controlar(defn, ident=None):
    """Devuelve (marcas, rojos, excepciones usadas). Cada rojo: (elemento, nombrado, por qué)."""
    hay = construidos()
    guias, temario, laminas = publicadas()
    exc = defn.get(CLAVE, []) if isinstance(defn, dict) else []
    rojos, marcas, usadas = [], 0, set()
    for cadena, elemento, nombre in recorrer(defn):
        marcas += 1
        ejs, piezas = nombrados(cadena, elemento)
        viejos = [(e, 'construido') for e in ejs if e in hay]
        for p in piezas:
            if p.startswith('guía ') and p[5:].isdigit() and int(p[5:]) in guias:
                viejos.append((p, 'publicada'))
            elif p in laminas and p != ident:
                viejos.append((p, 'publicada'))
            elif p in ('guía aparte', 'lámina aparte') and temario and temario <= guias:
                viejos.append((p, 'todas las guías del temario están publicadas'))
        for x, por in viejos:
            k = next((i for i, e in enumerate(exc) if e.get('elemento') == nombre and x in e.get('nombra', [])), None)
            if k is not None and str(exc[k].get('motivo', '')).strip():
                usadas.add(k)
                continue
            rojos.append((nombre, x, por, cadena))
    for i, e in enumerate(exc):
        if not str(e.get('motivo', '')).strip():
            rojos.append((e.get('elemento', '?'), ', '.join(e.get('nombra', [])), 'excepción sin motivo', ''))
        elif i not in usadas:
            rojos.append((e.get('elemento', '?'), ', '.join(e.get('nombra', [])), 'excepción sin uso', ''))
    return marcas, rojos, usadas


def controlar_carpeta(carpeta):
    defs = [a for a in os.listdir(carpeta) if a.endswith('.def.json')]
    if len(defs) != 1:
        return 0, [('?', '?', 'no hay una sola definición en la carpeta', '')], set()
    d = json.load(open(os.path.join(carpeta, defs[0]), encoding='utf-8'))
    return controlar(d, defs[0][:-len('.def.json')])


if __name__ == '__main__':
    import sys
    rc = 0
    for c in sys.argv[1:]:
        n, rojos, usadas = controlar_carpeta(c)
        print('%s: %d marcas, %d en rojo, %d excepciones' % (os.path.basename(c.rstrip('/')), n, len(rojos), len(usadas)))
        for r in rojos:
            print('  ROJO %s · %s (%s) · «%s»' % (r[0], r[1], r[2], r[3][:90]))
        rc |= bool(rojos)
    sys.exit(rc)
