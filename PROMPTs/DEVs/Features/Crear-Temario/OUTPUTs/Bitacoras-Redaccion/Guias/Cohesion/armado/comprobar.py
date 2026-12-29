#!/usr/bin/env python3
"""Comprobación propia del armado (no reemplaza al verificador global, §3.7).

Sobre lo que escribió el armado en RG/ (Guias/, 00-Temario/, 01-Marco-De-Referencia/,
las piezas de la 1160, tools/laminas/ y la Presentación 001):
- V1: términos de la regla 1 y del despacho §4, por archivo y clase (sólo cuenta);
- V2: la lista del despacho, por clase, sin los términos;
- enlaces: cada enlace relativo de la prosa abre un archivo, su #ancla existe en el
  destino (<a id> o encabezado) y cada imagen existe;
- anclas repetidas dentro de un documento.
Uso: python3 comprobar.py [--plantar DIR]  (con --plantar, corre sobre DIR: la prueba aislada)
Sale con 1 si hay enlaces rotos, anclas repetidas o coincidencias V1/V2.
"""
import json
import os
import re
import sys
from urllib.parse import unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import AQUI, RG, prosa, anclas  # noqa: E402
import v1patrones  # noqa: E402
import v2lista  # noqa: E402

ZONAS = ['Guias', '00-Temario', '01-Marco-De-Referencia', '02-Mapa-Conceptual/README.md',
         '02-Mapa-Conceptual/Mapa-Simple.md', '02-Mapa-Conceptual/Rutas-De-Lectura.md',
         '02-Mapa-Conceptual/Preguntas-De-Consulta.md', '02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md',
         '02-Mapa-Conceptual/LC-00.def.json', '02-Mapa-Conceptual/LC-00.svg',
         '03-Metodos-Y-Marcos/README.md', 'Anexos', 'tools/laminas', 'Presentaciones/Presentacion-001/Guion.md',
         'Presentaciones/Presentacion-001/Laminas/LEEME.md']
LINK = re.compile(r'(!?)\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')


def slug(titulo):
    s = re.sub(r'<[^>]+>', '', titulo).strip().lower()
    s = re.sub(r'[^\w\- ]', '', s)
    return s.replace(' ', '-')


def archivos(raiz):
    for z in ZONAS:
        p = os.path.join(raiz, z)
        if os.path.isfile(p):
            yield p
        elif os.path.isdir(p):
            for r, _, arch in os.walk(p):
                for a in arch:
                    if a.endswith(('.md', '.json', '.svg', '.py', '.yml')) or a == 'CODEOWNERS':
                        yield os.path.join(r, a)


_ANC = {}


def anclas_de(p):
    if p not in _ANC:
        t = open(p, encoding='utf-8').read()
        _ANC[p] = set(anclas(t)) | {slug(h) for h in re.findall(r'^#{1,6} (.+)$', prosa(t), re.M)}
    return _ANC[p]


def main(args):
    raiz = args[args.index('--plantar') + 1] if '--plantar' in args else RG
    inf = {'v1': {}, 'v2': {}, 'rotos': [], 'repetidas': []}
    for p in archivos(raiz):
        rel = os.path.relpath(p, raiz)
        t = open(p, encoding='utf-8', errors='replace').read()
        for c, _, _ in v1patrones.hallar(t):
            inf['v1'].setdefault(rel, {}).setdefault(c, 0)
            inf['v1'][rel][c] += 1
        for c, n in v2lista.contar(t).items():
            inf['v2'].setdefault(rel, {})[c] = n
        if not p.endswith('.md'):
            continue
        ids = anclas(t)
        rep = sorted({i for i in ids if ids.count(i) > 1})
        if rep:
            inf['repetidas'].append({'doc': rel, 'anclas': rep})
        for m in LINK.finditer(prosa(t)):
            img, dest = m.groups()
            if re.match(r'^[a-z]+:', dest) or dest.startswith('mailto:'):
                continue
            ruta, _, ancla = dest.partition('#')
            ruta = unquote(ruta)
            objetivo = os.path.normpath(os.path.join(os.path.dirname(p), ruta)) if ruta else p
            if not os.path.exists(objetivo):
                inf['rotos'].append({'doc': rel, 'enlace': dest, 'falla': 'no existe'})
                continue
            if ancla and objetivo.endswith('.md') and unquote(ancla) not in anclas_de(objetivo):
                inf['rotos'].append({'doc': rel, 'enlace': dest, 'falla': 'sin ancla'})
    os.makedirs(os.path.join(AQUI, 'salida'), exist_ok=True)
    nombre = 'comprobar.json' if raiz == RG else 'comprobar-plantada.json'
    json.dump(inf, open(os.path.join(AQUI, 'salida', nombre), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    nv1 = sum(sum(v.values()) for v in inf['v1'].values())
    porclase = {}
    for v in inf['v2'].values():
        for c, n in v.items():
            porclase[c] = porclase.get(c, 0) + n
    print('V1: %d en %d archivos · V2 por clase: %s · enlaces rotos: %d · anclas repetidas: %d docs' % (
        nv1, len(inf['v1']), porclase, len(inf['rotos']), len(inf['repetidas'])))
    return 1 if (nv1 or porclase or inf['rotos'] or inf['repetidas']) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
