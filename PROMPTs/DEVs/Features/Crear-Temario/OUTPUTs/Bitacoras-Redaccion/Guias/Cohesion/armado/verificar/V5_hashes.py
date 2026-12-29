#!/usr/bin/env python3
"""V5 · Hashes: cada revisión citada existe en `git -C RG` y es la última de su carpeta
(carta 037 §3.7 y §3.5, «Los hashes»).

Dónde: los .md que se publicarían fuera de Ejemplos/ e Integracion/ (esos son de las corridas,
no de la cohesión; carta §1).
Qué es una revisión citada: un hash de 7 a 40 hex entre comillas invertidas (`aa7a889`) o tras @.
Cómo se clasifica cada cita:
- existe en RG: se busca en el mismo renglón la carpeta de Ejemplos/ o Integracion/ más cercana
  antes del hash; si la hay, `git -C RG log -1 --format=%h -- <carpeta>` tiene que ser ese hash
  (rojo si no). Sin carpeta en el renglón: se lista («sin carpeta») y no da rojo;
- no existe en RG: se busca en los clones locales de los repos públicos de VIS. Si está, es
  «externa verificada». Si el renglón nombra otro repositorio (URL, «repositorio», «etiqueta», un
  nombre de VIS) y no hay clon, es «externa SIN VERIFICAR» y no da rojo. Si no hay nada de eso: rojo.
Lista vacía (--vacia, o ninguna cita): rojo.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (RAIZ_WS, ROJO, VERDE, VIS, archivos, args, leer, renglon, terminar)  # noqa: E402

HASH = re.compile(r'(?:`([0-9a-f]{7,40})`|@([0-9a-f]{7,40})\b)')
CARPETA = re.compile(r'((?:\.\./)*(?:Ejemplos|Integracion)/[A-Za-z0-9._/-]+)')
# lo que no es una revisión: el digest de una imagen o de un modelo, un sha1sum, un color
NO_REV = re.compile(r'digest|sha\d*|sha1sum|color|estilo|kml|`@`?$', re.I)
EXTERNO = re.compile(r'github\.com|repositorio|etiqueta|\btag\b|Spec Kit|BMAD|Lab-|UICascaron|eShop|upstream|imagen|digest',
                     re.I)


# D10 (Decisiones-Presidencia.md, 1163; rige R11): una cita que conserva una revisión vieja porque el
# archivo cambió después queda, y V5 la exceptúa por su contenido, nunca por número de renglón ni por
# archivo entero: archivo de RG/, la revisión exceptuada y un trozo literal del renglón. Si el renglón
# cambia, el trozo ya no está y la cita vuelve a rojo. La lista es la de las secciones «Excepciones de
# V5» de BR/Guias/*/Notas/Cierre.aplicacion-*.md (y sólo esas); lo que va al lado es su origen en BR/.
EXC_D10 = [
    # 01-Arquitectura-NET-Clean/Notas/Cierre.aplicacion-1.md
    ('Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md', '8c59f17',
     '`Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` (revisión `8c59f17`), con sus `SALIDA.md`', 'U-N2.7:L766'),
    ('Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md', '8c59f17',
     '`Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` (revisión `8c59f17`); `01-Marco-De-Referencia/', 'U-N2.4:L696'),
    # 06-Capa-IA/Notas/Cierre.aplicacion-1.md
    ('Guias/06-Capa-IA/Capa-IA.md', 'e22d41d', 'está copiado de EJ-N4.20 en el commit `e22d41d`', 'U-N12.9:L33'),
    ('Guias/06-Capa-IA/Capa-IA.md', 'e22d41d',
     '`Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/`, en el commit `e22d41d`', 'U-N12.9:L2821'),
    ('Guias/06-Capa-IA/Capa-IA.md', '95c5fdd', 'frente al de EJ-N6.10 en `95c5fdd`', 'U-N12.8:L269'),
    # Complemento-Entorno/Notas/Cierre.aplicacion-1.md
    ('Guias/Complemento-Entorno-Contenedores-Git-CI/Complemento-Entorno-Contenedores-Git-CI.md', '95c5fdd',
     'se transcriben como están en la revisión `95c5fdd`', 'U-N6.4:L24'),
    ('Guias/Complemento-Entorno-Contenedores-Git-CI/Complemento-Entorno-Contenedores-Git-CI.md', '95c5fdd',
     '(corridas del 2026-12-09), en la revisión `95c5fdd`', 'U-N6.5:L27'),
    ('Guias/Complemento-Entorno-Contenedores-Git-CI/Complemento-Entorno-Contenedores-Git-CI.md', '329bfb0',
     'y está en la revisión `329bfb0` del repositorio de guías', 'U-N6.2:L311'),
    ('Guias/Complemento-Entorno-Contenedores-Git-CI/Complemento-Entorno-Contenedores-Git-CI.md', '329bfb0',
     '(corrido el 2026-12-09; revisión `329bfb0`)', 'U-N6.2:L484'),
]


def exceptuada_d10(rel, hashes, linea):
    """La excepción de D10 que cubre la cita, o None."""
    for e in EXC_D10:
        if rel == e[0] and e[1] in hashes and e[2] in linea:
            return e
    return None


def git(raiz, *a):
    r = subprocess.run(['git', '-C', raiz] + list(a), capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def es_commit(repo, h):
    return git(repo, 'cat-file', '-e', h + '^{commit}')[0] == 0


def clones_publicos():
    out = []
    for ln in leer(VIS).splitlines():
        c = [x.strip() for x in ln.split('|')]
        if len(c) > 5 and 'público' in c[4] and '`' in c[2]:
            ruta = os.path.join(RAIZ_WS, c[2].strip('`'))
            if os.path.isdir(ruta) and git(ruta, 'rev-parse', '--git-dir')[0] == 0:
                out.append((c[3], ruta))
    return out


def carpeta_de(rg, ruta):
    """La carpeta del ejemplo: Ejemplos/<guía>/<EJ…>, Integracion/<ID…> o
    Integracion/Pruebas-De-Concepto/<PdC…>; None si no existe."""
    p = re.sub(r'^(?:\.\./)+', '', ruta).rstrip('/.').split('/')
    n = 3 if p[0] == 'Ejemplos' or (len(p) > 1 and p[1] == 'Pruebas-De-Concepto') else 2
    if p[0] == 'Ejemplos' and len(p) > 1 and p[1] == 'Complementos':
        n = 4  # Ejemplos/Complementos/<complemento>/<EJ…>
    if len(p) < n:
        return None
    cand = '/'.join(p[:n])
    return cand if os.path.isdir(os.path.join(rg, cand)) else None


def asociar(linea, hashes):
    """[(hash, [rutas])] en un renglón. «revisión `h`: `A/`, `B/`» asocia lo que sigue hasta el
    hash siguiente; si no, la ruta más cercana antes del hash (o, si no hay, la primera después)."""
    out = []
    for i, (h, ini, fin) in enumerate(hashes):
        sig = hashes[i + 1][1] if i + 1 < len(hashes) else len(linea)
        despues = linea[fin:sig]
        if re.match(r'\s*:', despues):
            out.append((h, CARPETA.findall(despues)))
            continue
        prev_fin = hashes[i - 1][2] if i else 0
        antes = CARPETA.findall(linea[prev_fin:ini]) or CARPETA.findall(linea[:ini])
        out.append((h, antes[-1:] if antes else CARPETA.findall(despues)[:1]))
    return out


def main():
    raiz, vacia, salida = args()
    mds = [] if vacia else archivos(raiz, solo_md=True, excluir=('Ejemplos', 'Integracion'))
    clones = clones_publicos()
    citas, rojos, sin_carpeta, ext_ok, ext_sv, no_rev = 0, [], [], 0, [], []
    exc, usadas = [], set()
    ultimo = {}
    for rel in mds:
        t = leer(os.path.join(raiz, rel))
        pos = 0
        for linea in t.splitlines(keepends=True):
            hs = []
            for m in HASH.finditer(linea):
                h = m.group(1) or m.group(2)
                if re.search(r'[a-f]', h) and re.search(r'\d', h):  # 1234567 o «deadbee» no son revisiones
                    hs.append((h, m.start(), m.end()))
            ln = renglon(t, pos)
            pos += len(linea)
            if not hs:
                continue
            por_carpeta = {}
            for h, rutas in asociar(linea, hs):
                citas += 1
                fila = {'archivo': rel, 'L': ln, 'hash': h}
                if es_commit(raiz, h):
                    carpetas = [c for c in (carpeta_de(raiz, r) for r in rutas) if c]
                    if not carpetas:
                        sin_carpeta.append(fila)
                    for c in carpetas:
                        por_carpeta.setdefault(c, set()).add(h)
                    continue
                if any(es_commit(r, h) for _, r in clones):
                    ext_ok += 1
                elif NO_REV.search(linea[max(0, linea.find(h) - 160):linea.find(h)]):
                    no_rev.append(fila)
                elif EXTERNO.search(linea):
                    ext_sv.append(fila)
                else:
                    rojos.append(dict(fila, falla='no existe en RG ni en los clones públicos', cita=linea.strip()[:200]))
            # varias revisiones de una misma carpeta en el renglón: basta con que una sea la última
            for c, hs_c in por_carpeta.items():
                if c not in ultimo:
                    ultimo[c] = git(raiz, 'log', '-1', '--format=%H', '--', c)[1]
                if not any(ultimo[c].startswith(h) for h in hs_c):
                    e = exceptuada_d10(rel, hs_c, linea)
                    if e:
                        exc.append({'archivo': rel, 'L': ln, 'hash': e[1], 'carpeta': c, 'ultima': ultimo[c][:7],
                                    'origen': e[3], 'razon': 'D10 (R11)'})
                        usadas.add(e)
                        continue
                    rojos.append({'archivo': rel, 'L': ln, 'hash': ', '.join(sorted(hs_c)), 'carpeta': c,
                                  'ultima': ultimo[c][:7], 'falla': 'no es la última de su carpeta'})
    if citas == 0:
        terminar('V5', ROJO, 'ninguna revisión citada que revisar: el control no mira nada', {}, salida)
    # una excepción cuyo trozo no está en RG/ no exceptúa nada: se lista (alarma, no rojo), porque la cita
    # que conservaba la revisión vieja cambió o la reescribió el armado
    sin_uso = [{'archivo': e[0], 'hash': e[1], 'trozo': e[2], 'origen': e[3]} for e in EXC_D10 if e not in usadas]
    res = ('%d documentos, %d citas: rojo %d (más %d por excepción D10; %d excepciones sin cita en RG); '
           'sin carpeta en el renglón %d; externas verificadas en clon público %d; '
           'externas SIN VERIFICAR %d; no son revisiones (digest, sha1sum, color) %d' % (
               len(mds), citas, len(rojos), len(exc), len(sin_uso), len(sin_carpeta), ext_ok, len(ext_sv),
               len(no_rev)))
    terminar('V5', ROJO if rojos else VERDE, res,
             {'documentos': len(mds), 'citas': citas, 'clones': [r for r, _ in clones], 'rojos': rojos,
              'sin_carpeta': sin_carpeta, 'externas_sin_verificar': ext_sv, 'no_son_revisiones': no_rev,
              'excepciones_d10': exc, 'excepciones_d10_sin_cita': sin_uso}, salida)


if __name__ == '__main__':
    main()
