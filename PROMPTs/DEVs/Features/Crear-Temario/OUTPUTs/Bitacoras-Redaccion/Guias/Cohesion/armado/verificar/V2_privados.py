#!/usr/bin/env python3
"""V2 · Ningún host ni repo privado en RG/ (carta 037 §3.7; decisión 11; despacho 1163 §4).

1. La lista: se lee al correr del bloque V2-INICIO/V2-FIN del despacho 1163. No se copia aquí
   ni a ningún informe: la salida da clase, archivo y renglón, nunca el término ni la cita.
   Sin distinguir mayúsculas, salvo la clase «sesión».
2. Los repositorios citados (URL https://github.com/<owner>/<repo>): cada uno tiene que estar
   como público en VIS. El que no tiene fila en VIS se mide sin credenciales
   (`git ls-remote` anónimo, como VIS §2.1); si no responde, es rojo.
Rojo: una coincidencia de la lista, un repo privado en VIS o uno sin fila que no responde.
Lista vacía o con menos de cinco clases: rojo.
"""
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (DESPACHO, ROJO, VERDE, VIS, archivos, args, leer, renglon, terminar)  # noqa: E402

CLASES = ('host', 'ruta local', 'repositorio u organización privada', 'sesión', 'persona')
NO_REPO = {'en', 'repos', 'advisories', 'sponsors', 'orgs', 'settings', 'features', 'marketplace',
           'login', 'topics', 'apps', 'users', 'site', 'about', 'pricing', 'security', 'collections'}
URL_REPO = re.compile(r'https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)')

# D13 (Decisiones-Presidencia.md, 1163): el guion del expositor nombra la sigla del CDD en dos renglones
# y queda así: el guion es del expositor, la lámina del CDD no está en el repositorio y el texto no da
# ninguna ruta. Se exceptúa por archivo y por el texto de cada renglón, no por número ni por el archivo
# entero. El texto va como sha256 (20 primeros hex) del renglón sin espacios en los bordes, para no copiar
# aquí un término de la lista (punto 1 de arriba). Cada texto se exceptúa una sola vez: una copia del
# renglón en otro lugar del guion, o el renglón cambiado, vuelve a dar rojo.
EXC_D13 = {}  # D114 (21/12): retirada; la sigla del método salió de la lista y los dos renglones ya no coinciden


def huella(linea):
    return hashlib.sha256(linea.strip().encode('utf-8')).hexdigest()[:20]


def lista(despacho, vacia):
    t = leer(despacho)
    if vacia or '<!-- V2-INICIO -->' not in t:
        return []
    bloque = t.split('<!-- V2-INICIO -->', 1)[1].split('<!-- V2-FIN -->', 1)[0]
    out = []
    for ln in bloque.splitlines():
        if ln.startswith('```') or ':' not in ln:
            continue
        clase, expr = ln.split(':', 1)
        clase = clase.strip()
        if clase in CLASES and expr.strip():
            out.append((clase, re.compile(expr.strip(), 0 if clase == 'sesión' else re.I)))
    return out


def vis():
    """{owner/repo (minúsculas): 'público'|'privado'} desde la tabla de VIS."""
    res = {}
    for ln in leer(VIS).splitlines():
        c = [x.strip() for x in ln.split('|')]
        if len(c) > 5 and '/' in c[3] and not c[3].startswith('---'):
            vis_ = 'privado' if 'privado' in c[4].lower() else ('público' if 'público' in c[4].lower() else '?')
            res[c[3].strip('`').lower()] = vis_
    return res


def responde(repo):
    env = dict(os.environ, GIT_TERMINAL_PROMPT='0', GIT_ASKPASS='/bin/false', SSH_ASKPASS='/bin/false')
    try:
        r = subprocess.run(['git', '-c', 'credential.helper=', 'ls-remote', 'https://github.com/%s' % repo, 'HEAD'],
                           capture_output=True, timeout=25, env=env)
        return r.returncode == 0
    except subprocess.TimeoutExpired:
        return False


def main():
    raiz, vacia, salida = args()
    clases = lista(DESPACHO, vacia)
    if len({c for c, _ in clases}) < len(CLASES):
        terminar('V2', ROJO, 'la lista del despacho no dio sus cinco clases (%d): el control no corre'
                 % len({c for c, _ in clases}), {'hallazgos': []}, salida)
    tabla = vis()
    lst = archivos(raiz)
    if not lst:
        terminar('V2', ROJO, 'ningún archivo que revisar en la raíz', {'hallazgos': []}, salida)
    hall, exc, por_clase, repos = [], [], {c: 0 for c in CLASES}, {}
    for rel in lst:
        t = leer(os.path.join(raiz, rel))
        nombre_coincide = any(r.search(rel) for _, r in clases)
        donde = '(ruta que coincide con la lista)' if nombre_coincide else rel
        lineas, usadas = t.split('\n'), {}
        for clase, r in clases:
            for m in r.finditer(t):
                ln = renglon(t, m.start())
                hu = huella(lineas[ln - 1]) if rel in EXC_D13 else None
                if hu in EXC_D13.get(rel, ()) and usadas.setdefault(hu, ln) == ln:
                    exc.append({'archivo': rel, 'L': ln, 'clase': clase, 'decision': 'D13'})
                    continue
                por_clase[clase] += 1
                hall.append({'archivo': donde, 'L': ln, 'clase': clase})
        for m in URL_REPO.finditer(t):
            owner, repo = m.group(1), re.sub(r'\.git$', '', m.group(2)).rstrip('.')
            if owner.lower() in NO_REPO or not repo:
                continue
            k = '%s/%s' % (owner, repo)
            repos.setdefault(k.lower(), {'repo': k, 'citas': []})['citas'].append(
                '%s:L%d' % (donde, renglon(t, m.start())))
    repos_mal, repos_ok = [], []
    for k, d in sorted(repos.items()):
        estado = tabla.get(k)
        if estado is None:
            estado = 'fuera de VIS; responde sin credenciales' if responde(d['repo']) else \
                'fuera de VIS; NO responde sin credenciales'
        fila = {'repo_en_lista': any(r.search(d['repo']) for _, r in clases),
                'estado': estado, 'citas': len(d['citas']), 'primera': d['citas'][0]}
        # el nombre del repo sólo se escribe si no coincide con la lista
        if not fila['repo_en_lista']:
            fila['repo'] = d['repo']
        (repos_mal if ('privado' in estado or 'NO responde' in estado) else repos_ok).append(fila)
    rojo = bool(hall or repos_mal)
    res = ('%d archivos; coincidencias de la lista por clase: %s (más %d por excepción D13); repos citados: %d '
           '(%d sin respaldo público)') % (
        len(lst), ', '.join('%s %d' % (c, n) for c, n in por_clase.items()), len(exc), len(repos), len(repos_mal))
    terminar('V2', ROJO if rojo else VERDE, res,
             {'archivos': len(lst), 'por_clase': por_clase, 'hallazgos': hall, 'excepciones_d13': exc,
              'repos_sin_respaldo': repos_mal, 'repos_ok': repos_ok}, salida)


if __name__ == '__main__':
    main()
