#!/usr/bin/env python3
"""LG-07 2.0 · verificador de la pizarra de la guía 7.

Importa lg07.py y usa su misma maquetación. Sale con 1 si algo falla.

Controles:
  1. cobertura: cada id de unidad y de tema de la §2 del trazado está en la
     definición (como paso o como tema) y se dibuja;
  2. los 18 elementos del concepto se leen de la §6 del trazado (no de la
     definición), la definición los copia igual y se dibujan con su texto;
  3. ningún renglón se sale de su caja o de su ancho;
  4. todo queda dentro del lienzo, entre márgenes;
  5. no hay superposiciones entre cajas y bloques de texto;
  6. las conexiones van a elementos que existen;
  7. nada privado (hosts, MyAI, PushDispatch, IA.Knowledge.Base, IP), y los
     términos de la variable LG07_PRIVADOS, separados por comas (la lista no
     se escribe acá; sin la variable, rojo «SIN LISTA», D16);
  8. cuerpo de 22 px como mínimo; ids, marcas y etiquetas de 18 px;
  9. el rótulo exacto de la carta 018 §3;
 10. todo ejemplo sin fuente lleva ILUSTRATIVO;
 11. estilo del mapa-simple: fondo blanco, sólo DejaVu Sans y DejaVu Sans Mono.

Uso:  LG07_PRIVADOS=a,b,c python3 Generadores/verificar_lg07.py   (desde la carpeta de LG-07)
"""
import itertools
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg07  # noqa: E402

RAIZ_WS = '/vm_ext/workspaces/workspace-dev'
TRAZADO = os.path.join(RAIZ_WS, 'GROUPs/Activo-Viales/Documentacion-Referencia/'
                       'Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/'
                       'Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/07-Aplicaciones-Moviles-UICascaron/'
                       'Trazado.md')
ROTULO = 'LG-07 2.3 · pizarra · 2026-12-20'
PRIVADO = re.compile(r'i9dev|hpdev|i7infra|m4dev|infravm|\bMyAI\b|PushDispatch|IA\.Knowledge\.Base|'
                     r'de la casa|\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', re.I)
MIN_CUERPO = 22
MIN_CHICO = 18
ROLES_CHICOS = {'id', 'etiqueta', 'marca'}


def ids_del_trazado():
    with open(TRAZADO, encoding='utf-8') as fh:
        texto = fh.read()
    sec = texto.split('\n## 2.', 1)[1].split('\n## 3.', 1)[0]
    unidades, temas = [], []
    for l in sec.splitlines():
        if l.startswith('**U-N13.'):
            unidades += re.findall(r'U-N13\.\d+', l)[:1]
        elif l.startswith('- T-N13.'):
            temas += re.findall(r'T-N13\.\d+\.\d+', l)
    return unidades, temas


def elementos_del_trazado():
    """Los 18 elementos del concepto, con su texto exacto, leídos de la §6 del trazado."""
    with open(TRAZADO, encoding='utf-8') as fh:
        texto = fh.read()
    sec = texto.split('\n## 6.', 1)[1].split('\n## 7.', 1)[0]
    linea = [l for l in sec.splitlines() if l.startswith('- **Elementos, con su texto exacto')][0]
    return [e for _, e in re.findall(r'(?<![\w-])(\d{1,2}) «([^»]*)»', linea)]


def main():
    d, P, alto = lg07.maquetar(lg07.DEF)
    fallas = []
    dibujado = {c['id']: ' '.join(r['t'] for r in c['renglones']) for c in P.cajas}
    todo = re.sub(r'\s+', ' ', ' '.join(dibujado.values()))

    # 1. cobertura
    unidades, temas = ids_del_trazado()
    en_def_u = {q['id'] for q in d['pasos']}
    en_def_t = {t['id'] for q in d['pasos'] for t in q['temas']}
    for u in unidades:
        if u not in en_def_u:
            fallas.append('cobertura: falta la unidad %s en la definición' % u)
        if not re.search(re.escape(u) + r'(?![\d.])', todo):
            fallas.append('cobertura: la unidad %s no se dibuja' % u)
    for t in temas:
        if t not in en_def_t:
            fallas.append('cobertura: falta el tema %s en la definición' % t)
        if not re.search(re.escape(t) + r'(?!\d)', todo):
            fallas.append('cobertura: el tema %s no se dibuja' % t)
    sobran = (en_def_u - set(unidades)) | (en_def_t - set(temas))
    for s in sorted(sobran):
        fallas.append('cobertura: %s está en la definición y no en la §2 del trazado' % s)
    # el orden de los pasos y de los temas es el de la §2
    if [q['id'] for q in d['pasos']] != unidades:
        fallas.append('cobertura: el orden de los pasos no es el de la §2')
    if [t['id'] for q in d['pasos'] for t in q['temas']] != temas:
        fallas.append('cobertura: el orden de los temas no es el de la §2')

    # 2. elementos del concepto: se leen de la §6 del trazado, no de la definición
    elementos = elementos_del_trazado()
    if len(elementos) != 18:
        fallas.append('concepto: la §6 del trazado da %d elementos y se esperaban 18' % len(elementos))
    if d['concepto'] != elementos:
        fallas.append('concepto: la lista de la definición no es la de la §6 del trazado')
    for e in elementos:
        if e not in todo:
            fallas.append('concepto: no se dibuja «%s» (trazado §6)' % e)

    # 3. renglones dentro de su caja
    for c in P.cajas:
        x0, y0, x1, y1 = c['limite']
        for r in c['renglones']:
            if r['x'] < x0 - 0.5 or r['x'] + r['w'] > x1 + 0.5:
                fallas.append('desborde: %s, «%s» (%.0f px de más)' % (c['id'], r['t'], r['x'] + r['w'] - x1))

    # 4. dentro del lienzo
    W, M = d['lienzo']['ancho'], d['lienzo']['margen']
    for c in P.cajas:
        x0, y0, x1, y1 = c['rect']
        if x0 < M - 1 or x1 > W - M + 1 or y0 < M - 1 or y1 > alto - M + 1:
            fallas.append('lienzo: %s sale de los márgenes' % c['id'])

    # 5. superposiciones
    for a, b in itertools.combinations(P.cajas, 2):
        ax0, ay0, ax1, ay1 = a['rect']
        bx0, by0, bx1, by1 = b['rect']
        if min(ax1, bx1) - max(ax0, bx0) > 0.5 and min(ay1, by1) - max(ay0, by0) > 0.5:
            fallas.append('superposición: %s y %s' % (a['id'], b['id']))

    # 6. conexiones
    for k in P.conexiones:
        for extremo in (k['de'], k['a']):
            if extremo not in P.ids:
                fallas.append('conexión: %s → %s va a un elemento que no existe' % (k['de'], k['a']))

    # 7. nada privado
    with open(lg07.DEF, encoding='utf-8') as fh:
        crudo = fh.read()
    for fuente, texto in (('definición', crudo), ('dibujo', todo)):
        for m in PRIVADO.finditer(texto):
            fallas.append('privado (%s): «%s»' % (fuente, m.group(0)))
    lista = [x.strip().lower() for x in os.environ.get('LG07_PRIVADOS', '').split(',') if x.strip()]
    if not lista:  # D16: sin la lista, el control no mira nada
        fallas.append('privado: SIN LISTA, LG07_PRIVADOS vacía; sin los términos el control no corrió')
    for n, w in enumerate(lista, 1):
        for fuente, texto in (('definición', crudo), ('dibujo', todo)):
            if w in texto.lower():
                fallas.append('privado (%s): término n.º %d de la lista' % (fuente, n))

    # 8. tamaños
    for c in P.cajas:
        for r in c['renglones']:
            minimo = MIN_CHICO if r['rol'] in ROLES_CHICOS else MIN_CUERPO
            if r['t'] and r['px'] < minimo:
                fallas.append('tamaño: %s, «%s» a %s px (mínimo %d)' % (c['id'], r['t'], r['px'], minimo))

    # 9. rótulo
    if d['rotulo'] != ROTULO or ROTULO not in todo:
        fallas.append('rótulo: no es «%s»' % ROTULO)

    # 10. ILUSTRATIVO
    for q in d['pasos']:
        casos = [q['ejemplo']] + ([q['ejemplo']['segundo']] if q['ejemplo'].get('segundo') else [])
        for k, c in enumerate(casos):
            marca = dibujado.get('ej-%d-marca%d' % (q['n'], k), '')
            if c.get('ilustrativo') and marca != 'ILUSTRATIVO':
                fallas.append('ILUSTRATIVO: falta en el ejemplo %d del paso %d' % (k + 1, q['n']))

    # 11. estilo
    svg = lg07.svg(P, d, alto)
    familias = set(re.findall(r'font-family="([^"]+)"', svg))
    if not familias <= {'DejaVu Sans', 'DejaVu Sans Mono'}:
        fallas.append('estilo: familias fuera del molde: %s' % sorted(familias))
    if d['lienzo']['fondo'].upper() != '#FFFFFF':
        fallas.append('estilo: el fondo no es blanco')

    n_ren = sum(len(c['renglones']) for c in P.cajas)
    print('LG-07 2.0: %d x %d px · %d pasos · %d temas · %d cajas · %d renglones · %d conexiones'
          % (W, alto, len(d['pasos']), len(en_def_t), len(P.cajas), n_ren, len(P.conexiones)))
    print('cobertura: %d de %d unidades y %d de %d temas de la §2 del trazado'
          % (len(set(unidades) & en_def_u), len(unidades), len(set(temas) & en_def_t), len(temas)))
    if fallas:
        print('ROJO: %d fallas' % len(fallas))
        for f_ in fallas:
            print('  - ' + f_)
        return 1
    print('VERDE: 11 controles sin fallas')
    return 0


if __name__ == '__main__':
    sys.exit(main())
