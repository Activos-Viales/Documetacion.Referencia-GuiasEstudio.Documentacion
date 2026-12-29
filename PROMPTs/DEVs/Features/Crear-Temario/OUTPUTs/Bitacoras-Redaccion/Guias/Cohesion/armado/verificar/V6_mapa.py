#!/usr/bin/env python3
"""V6 · Contra el mapa: `ART` 2.1.3 y los `traces` de cada guía, en los dos sentidos
(carta 037 §3.7).

El mapa: los ids de la primera columna de las tablas de `ART` §5 (U-…, T-…, H-…), con la guía que
les da la subsección (§5.1 a §5.10; §5.9, N10 transversal, no tiene guía).
Lo de RG/: por carpeta de guía, la unión de los `traces` del frontmatter de sus documentos y la
de sus secciones (<a id> con la forma de PL §5.1).
- hueco (rojo): un id del mapa sin sección en su guía, o fuera de sus traces. Los seis ids de la guía 7
  parte 2 (EXCEPCION_G7_P2, despacho 1163 §1 y D7) se cuentan aparte;
- sobrante (rojo): un id U/T/H de los traces o una sección u-n…/t-n… que el mapa no tiene;
- solapamiento (rojo): un id con sección en más de una guía, o en los traces de dos guías;
- contradicciones: las K de `ART` §4.6 remiten a secciones; la que no existe en RG/ es rojo.
  Las preguntas de §4.6 que no están «Resuelta…» se listan como abiertas (no dan rojo: el mapa
  las declara abiertas).
- EJ: los EJ de los traces que no aparecen en `ART` (también en las listas comprimidas «EJ-N1.5,
  1.13» y en §6) se listan como observación; el análisis de esas listas es aproximado.
Lista vacía (--vacia: mapa sin ids o ninguna guía con traces): rojo.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (ART, ROJO, VERDE, anclas_explicitas, args, id_a_ancla, leer, terminar)  # noqa: E402

CARPETAS = {'1': '01-Arquitectura-NET-Clean', '2': '02-Pruebas', '3': '03-Desarrollo-Tradicional',
            '4': '04-Agentes', '5': '05-Desarrollo-Con-SDD', '6': '06-Capa-IA',
            '7': '07-Aplicaciones-Moviles-UICascaron', '8': '08-SDD-En-Equipo',
            'N6': 'Complemento-Entorno-Contenedores-Git-CI', 'N9': 'Complemento-Mapas-Y-GIS',
            'N15': 'Complemento-CDD'}
ID = re.compile(r'(?:[UT]-N\d+(?:\.\d+){1,2}|H-\d+)\b')
# Excepciones por id, una por una (no por patrón: un id nuevo de la guía 7 que falte es hueco):
# - U-N13.8 y T-N13.8.1 a T-N13.8.4: la guía 7, parte 2 (1180), que no se escribe en esta versión
#   (despacho 1163 §1; D7 y D17 de Decisiones-Presidencia.md: queda «A CONSTRUIR»);
# - T-N13.4.4 (Cámara, audio y GPS): también de la parte 2, exceptuado «como U-N13.8» por D7.
EXCEPCION_G7_P2 = {'U-N13.8', 'T-N13.8.1', 'T-N13.8.2', 'T-N13.8.3', 'T-N13.8.4', 'T-N13.4.4'}


def mapa(art_txt):
    """{id: carpeta} de ART §5, y el texto de §4.6."""
    res, carpeta = {}, None
    sec5 = art_txt.split('\n## 5. ', 1)[1].split('\n## 6. ', 1)[0]
    for ln in sec5.splitlines():
        m = re.match(r'^### 5\.\d+ (?:Guía (\d)|Complementos|Transversal)', ln)
        if m:
            carpeta = CARPETAS.get(m.group(1)) if m.group(1) else None
            continue
        m = re.match(r'^#### 5\.8\.\d (N6|N9|N15)\b', ln)
        if m:
            carpeta = CARPETAS[m.group(1)]
            continue
        if ln.startswith('|') and carpeta:
            celda = ln.split('|')[1]
            m = ID.search(celda.replace('*', ''))
            if m and celda.replace('*', '').strip().startswith(m.group(0)):
                res.setdefault(m.group(0), carpeta)
    return res


def ej_del_mapa(art_txt):
    ids = set(re.findall(r'EJ-N\d+\.[\w]+', art_txt))
    for m in re.finditer(r'EJ-N(\d+)\.\d+((?:\s*(?:,|y|–|-)\s*(?:\1\.)?\d+)+)', art_txt):
        n = m.group(1)
        for x in re.findall(r'(?:' + n + r'\.)?(\d+)', m.group(2)):
            ids.add('EJ-N%s.%s' % (n, x))
    sec6 = art_txt.split('\n## 6. ', 1)[1].split('\n## 7. ', 1)[0]
    for ln in sec6.splitlines():
        m = re.match(r'^\| N(\d+)\b', ln)
        if m:
            n = m.group(1)
            for a, b in re.findall(r'\b' + n + r'\.(\d+)(?:–' + n + r'\.(\d+))?', ln):
                for k in range(int(a), int(b or a) + 1):
                    ids.add('EJ-N%s.%d' % (n, k))
    return ids


def traces(t):
    if not t.startswith('---'):
        return []
    fm = t.split('\n---', 1)[0]
    m = re.search(r'^traces:\s*\[(.*?)\]', fm, re.S | re.M)
    return [x.strip().strip('"\'') for x in m.group(1).split(',') if x.strip()] if m else []


def main():
    raiz, vacia, salida = args()
    art_txt = leer(ART)
    m_ids = {} if vacia else mapa(art_txt)
    guias = os.path.join(raiz, 'Guias')
    tr, secs = {}, {}
    for c in sorted(set(CARPETAS.values())):
        d = os.path.join(guias, c)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if not f.endswith('.md') or f.startswith('Plantilla'):
                continue
            t = leer(os.path.join(d, f))
            if not vacia:
                tr.setdefault(c, set()).update(traces(t))
            for a, _ in anclas_explicitas(t):
                secs.setdefault(c, set()).add(a)
    if not m_ids or not any(tr.values()):
        terminar('V6', ROJO, 'mapa sin ids o guías sin traces: el control no mira nada',
                 {'ids_mapa': len(m_ids), 'guias_con_traces': len(tr)}, salida)
    anc = {id_a_ancla(i): i for i in m_ids}
    huecos, exc, sobrantes, solap = [], [], [], []
    for i, c in sorted(m_ids.items()):
        falta = []
        if id_a_ancla(i) not in secs.get(c, set()):
            falta.append('sin sección')
        if i not in tr.get(c, set()):
            falta.append('fuera de traces')
        if falta:
            (exc if i in EXCEPCION_G7_P2 else huecos).append({'id': i, 'guia': c, 'falta': falta})
        con_sec = [g for g, s in secs.items() if id_a_ancla(i) in s]
        con_tr = [g for g, s in tr.items() if i in s]
        if len(con_sec) > 1 or len(con_tr) > 1:
            solap.append({'id': i, 'secciones_en': con_sec, 'traces_en': con_tr})
    for c, s in sorted(tr.items()):
        for i in sorted(s):
            if ID.fullmatch(i) and i not in m_ids:
                sobrantes.append({'id': i, 'guia': c, 'donde': 'traces'})
    for c, s in sorted(secs.items()):
        for a in sorted(s):
            if re.fullmatch(r'[ut]-n\d+(?:-\d+){1,2}', a) and a not in anc:
                sobrantes.append({'id': a, 'guia': c, 'donde': 'sección'})
    # contradicciones (ART §4.6)
    s46 = art_txt.split('### 4.6 ', 1)[1].split('\n## 5. ', 1)[0]
    todas = set().union(*secs.values()) if secs else set()
    k_rotas, k_total, abiertas = [], 0, []
    for ln in s46.splitlines():
        cel = [x.strip() for x in ln.split('|')]
        if len(cel) > 4 and not re.fullmatch(r'P-\d+', cel[1]) and re.search(r'\bK\d+', cel[2]):
            k_total += 1
            for i in ID.findall(cel[3]):
                if id_a_ancla(i) not in todas and not i in EXCEPCION_G7_P2:
                    k_rotas.append({'contradicciones': cel[2][:60], 'remite_a': i})
        if len(cel) > 4 and re.fullmatch(r'P-\d+', cel[1]) and not cel[3].startswith(('Resuelta', '**Resuelta')):
            abiertas.append({'id': cel[1], 'estado': cel[3][:120]})
    trazas_ej = set().union(*[{x for x in s if x.startswith('EJ-')} for s in tr.values()])
    ej_fuera = sorted(trazas_ej - ej_del_mapa(art_txt))
    rojo = bool(huecos or sobrantes or solap or k_rotas)
    res = ('mapa %d ids en %d guías; huecos %d (más %d de la guía 7 parte 2, excepción por id: despacho 1163 §1 y D7); '
           'sobrantes %d; solapamientos %d; K de §4.6: %d filas, %d remisiones sin sección; preguntas abiertas %d; '
           'EJ de traces sin mención en ART %d (observación)'
           % (len(m_ids), len(set(m_ids.values())), len(huecos), len(exc), len(sobrantes), len(solap), k_total,
              len(k_rotas), len(abiertas), len(ej_fuera)))
    terminar('V6', ROJO if rojo else VERDE, res,
             {'huecos': huecos, 'excepcion_guia7_parte2': exc, 'sobrantes': sobrantes, 'solapamientos': solap,
              'k_sin_seccion': k_rotas, 'preguntas_abiertas': abiertas, 'ej_traces_sin_mencion_en_art': ej_fuera},
             salida)


if __name__ == '__main__':
    main()
