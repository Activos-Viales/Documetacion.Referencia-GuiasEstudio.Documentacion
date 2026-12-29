#!/usr/bin/env python3
"""LG-06 2.1 · verificador de la pizarra.

Usa la misma maquetación que dibuja (importa lg06.py) y sale con 1 si algo
falla. Controles:

 1. Cobertura: cada id de unidad (U-N12.k) y de tema (T-N12.k.j) de la §2 del
    trazado está en la definición, el tema dentro de su unidad, y no hay ids
    de unidad o de tema que el trazado no tenga.
 2. Molde del mapa-simple: arco arriba; cada paso con nombre, pregunta,
    artefacto al centro (caja gris, monoespaciado) y ejemplo a la derecha con
    su marca; al menos una rama, una nota «no es», un malo frente a bueno,
    remisiones, y la vuelta «se realimenta».
 3. Textos clave del concepto (Trazado §6) que la pizarra conserva.
 4. Rótulo exacto (carta 018 §3).
 5. Texto dentro de su caja.
 6. Superposiciones: hermanas sin pisarse; cada hija dentro de su madre.
 7. Conexiones: cada trazo une ids que existen.
 8. Ninguna línea sobre un texto.
 9. Tamaño: cuerpo de 22 px o más; nada por debajo de 20 px (ids y marcas).
10. Contraste WCAG >= 4,5:1 de cada texto contra su fondo.
11. Lo privado: IP, rutas de máquina, URL, y los términos de LG06_PRIVADOS
    (separados por comas; la lista no se escribe acá porque el material va a
    un repositorio público). La única IP admitida es 127.0.0.1, la de la propia
    máquina, que la zona del ecosistema nombra (2.1).
13. Sin el trazado (D34): ni la definición ni el SVG citan el trazado; citan la
    guía o el complemento publicado.

Desde la 2.1 (fase 1325):
 - la cobertura suma lo que el capítulo U-N12.3 ya escribió por la errata 2.1.3
   (T-N12.3.5 con su título nuevo y T-N12.3.6): el capítulo manda sobre la §2
   del trazado, que todavía no se rehízo; son 9 unidades y 33 temas;
 - la zona del ecosistema de IA local (control 12): tiene la forma de un paso
   (artefacto primero al centro, ejemplo con marca primero a la derecha,
   remisiones, una rama y una nota «No es:») y los 12 textos exactos del
   concepto (`Notas/Lamina-Ecosistema.concepto.md`), leídos del concepto.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg06  # noqa: E402

RAIZ_WS = '/vm_ext/workspaces/workspace-dev'
TRAZADO = os.path.join(
    RAIZ_WS, 'GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion',
    'PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/06-Capa-IA/Trazado.md')
ROTULO = 'LG-06 2.2 · pizarra · 2026-12-10'
CAPITULOS = [os.path.join(os.path.dirname(TRAZADO), 'U-N12.3.md')]
CONCEPTO_ECO = os.path.join(os.path.dirname(TRAZADO), 'Notas', 'Lamina-Ecosistema.concepto.md')
IP_ADMITIDAS = {'127.0.0.1'}
CLAVE = [
    'Guía 6 · La IA dentro de la aplicación vial',
    'Inspector (consulta o carga)',
    'No: una pantalla o una función sin modelo',
    'el puerto propio',
    'contesta · deriva · rechaza',
    'El código elige; el modelo redacta',
    'Tabla de estados de la consola V2',
    'Respuesta fija | Redactado con IA: verificá',
    'IChatClient: un contrato, tres adaptadores',
    'Servidor Ollama local', 'Gemini (nivel gratuito)', 'Claude (API)', 'por configuración',
    'RAG con citas', 'dato consultado', 'contexto fijo', 'prefijo estable',
    'Herramienta con aprobación',
    'El autor sale de la identidad, nunca del modelo',
    'prueba sin modelo en cada build', 'k de M, con su rótulo',
    'Ficha de riesgo y ADR',
    'Telemetría sin el texto de la persona',
    'Tabla de delta del asistente de inspección',
    'Datos inventados · todo corre también sin modelo',
]
CUERPO = {'n', 'b', 'ej', 'mono', 'monob', 'tema', 'preg', 'paso', 'titulo', 'arco', 'realim'}

fallas = []


def falla(ctrl, msg):
    fallas.append('[%s] %s' % (ctrl, msg))


TITULOS_TR = {}   # tema -> título de la §2 del trazado (sin acentos graves)
# Temas cuya ficha en ART no trae negación (ART:L583, medido con grep el
# 2026-12-08): su línea no lleva «· no …». Excepción declarada en el LEEME.
SIN_NEGACION = {'T-N12.6.2'}


def leer_trazado():
    txt = open(TRAZADO, encoding='utf-8').read()
    sec = txt.split('## 2. El índice de la guía', 1)[1].split('## 3.', 1)[0]
    unidades, actual = {}, None
    for ln in sec.splitlines():
        m = re.match(r'\*\*(U-N12\.\d+) ', ln)
        if m:
            actual = m.group(1)
            unidades[actual] = []
            continue
        m = re.match(r'- (T-N12\.\d+\.\d+) (.+)$', ln)
        if m and actual:
            unidades[actual].append(m.group(1))
            TITULOS_TR[m.group(1)] = m.group(2).replace('`', '').strip()
    return unidades


def leer_capitulos(unidades):
    """Suma los temas que ya escribió un capítulo (errata 2.1.3): el título del
    capítulo manda, y un id que el trazado no tiene entra en su unidad."""
    nuevos = []
    for ruta in CAPITULOS:
        for ln in open(ruta, encoding='utf-8').read().splitlines():
            m = re.match(r'### (T-N12\.(\d+)\.\d+) (.+)$', ln)
            if not m:
                continue
            t, u = m.group(1), 'U-N12.' + m.group(2)
            TITULOS_TR[t] = m.group(3).replace('`', '').strip()
            if u in unidades and t not in unidades[u]:
                unidades[u].append(t)
                nuevos.append(t)
    return nuevos


def textos_del_concepto():
    """Los textos exactos de los elementos del concepto de la lámina del ecosistema."""
    txt = open(CONCEPTO_ECO, encoding='utf-8').read()
    sec = txt.split('**Elementos, con su texto exacto**', 1)[1].split('**Boceto:**', 1)[0]
    return re.findall(r'^\d+\. «(.+)»$', sec, re.M)


def texto_plano(pz):
    return [''.join(t for _, t in x['runs']) for x in pz.textos]


def plano_por_caja(pz):
    por = {}
    for x in pz.textos:
        por.setdefault(x['caja'], []).append(''.join(t for _, t in x['runs']))
    return {k: ' '.join(v) for k, v in por.items()}


def lum(hexc):
    hexc = hexc.lstrip('#')
    rgb = [int(hexc[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    pz = lg06.maquetar(sys.argv[1] if len(sys.argv) > 1 else lg06.DEF)
    d = pz.d
    rects = {r['id']: r for r in pz.rects}
    todo = ' '.join(texto_plano(pz))
    todo_unido = re.sub(r'\s+', ' ', todo)

    # 1. cobertura
    tr = leer_trazado()
    # 2.1.3 (fase 1163): la errata ya llevó T-N12.3.6 al trazado (32 -> 33). Vale
    # que esté en el trazado o que lo sume el capítulo, pero sólo ése.
    en_trazado = 'T-N12.3.6' in tr.get('U-N12.3', [])
    base = 33 if en_trazado else 32
    if len(tr) != 9 or sum(len(v) for v in tr.values()) != base:
        falla('1', 'el trazado no dio 9 unidades y %d temas: %d y %d' % (base, len(tr), sum(len(v) for v in tr.values())))
    nuevos = leer_capitulos(tr)
    if nuevos != ([] if en_trazado else ['T-N12.3.6']) or 'T-N12.3.6' not in tr.get('U-N12.3', []):
        falla('1', 'T-N12.3.6 no está, o el capítulo U-N12.3 sumó otros: %s' % nuevos)
    pasos_def = {p['id']: p for p in d['pasos']}
    for u, temas in tr.items():
        if u not in pasos_def:
            falla('1', 'falta la unidad %s' % u)
            continue
        temas_def = [b['id'] for col in ('izq', 'centro', 'der') for b in pasos_def[u][col] if b.get('tipo') == 'tema']
        for t in temas:
            if t not in temas_def:
                falla('1', 'falta el tema %s en %s' % (t, u))
            elif t not in todo:
                falla('1', 'el tema %s está en la definición pero no se dibuja' % t)
        for t in temas_def:
            if t not in temas:
                falla('1', 'tema %s en %s que el trazado no tiene' % (t, u))
        # el id solo no alcanza: título igual al del trazado y línea «qué es · no es»
        for b in (b for col in ('izq', 'centro', 'der') for b in pasos_def[u][col] if b.get('tipo') == 'tema'):
            t = b['id']
            if t in TITULOS_TR and (b.get('titulo') or '').strip() != TITULOS_TR[t]:
                falla('1', 'el título de %s no es el del trazado: «%s»' % (t, b.get('titulo')))
            linea = b.get('linea')
            linea = linea if isinstance(linea, str) else ''.join(r[1] for r in (linea or []))
            if len(linea.strip()) < 20:
                falla('1', 'el tema %s no tiene su línea «qué es · no es»' % t)
            elif t not in SIN_NEGACION and not re.search(r'·\s*no\s', linea):
                falla('1', 'la línea de %s no dice qué no es' % t)
    for u in pasos_def:
        if u not in tr:
            falla('1', 'unidad %s que el trazado no tiene' % u)
    orden_tr = list(tr.keys())
    if [p['id'] for p in d['pasos']] != orden_tr:
        falla('1', 'el orden de los pasos no es el de la §2 del trazado')

    # 2. molde
    if not d.get('arco'):
        falla('2', 'falta la frase del arco')
    ramas = 0
    for p in d['pasos']:
        for campo in ('nombre', 'pregunta'):
            if not p.get(campo):
                falla('2', '%s sin %s' % (p['id'], campo))
        art = [b for b in p['centro'] if b.get('tipo') == 'artefacto']
        if not art or p['centro'][0].get('tipo') != 'artefacto':
            falla('2', '%s: el centro no empieza con su artefacto' % p['id'])
        ej = [b for b in p['der'] if b.get('tipo') == 'ejemplo']
        if not ej or p['der'][0].get('tipo') != 'ejemplo':
            falla('2', '%s: la derecha no empieza con su ejemplo' % p['id'])
        for e in ej:
            if 'ILUSTRATIVO' not in e.get('marca', 'ILUSTRATIVO') and 'fuente' not in e.get('marca', ''):
                falla('2', '%s: ejemplo sin marca' % p['id'])
        ramas += sum(1 for b in p['centro'] if b.get('tipo') in ('fila', 'anidado', 'escalera'))
        if not any(b.get('tipo') == 'etiquetas' for b in p['der']):
            falla('2', '%s sin remisiones' % p['id'])
    if ramas < 1:
        falla('2', 'no hay ramas')
    if not any(b.get('tipo') == 'malobueno' for p in d['pasos'] for b in p['der']):
        falla('2', 'no hay malo frente a bueno')
    if 'No es:' not in todo_unido:
        falla('2', 'no hay nota con «no es»')
    pc = plano_por_caja(pz)
    if 'se realimenta' not in pc.get('T-realimenta', '') or not any(l.get('bucle') for l in pz.lineas):
        falla('2', 'falta la vuelta «se realimenta»')
    for r in pz.rects:
        if r['tipo'] == 'artefacto' and r['fill'] == 'none':
            falla('2', 'artefacto %s sin caja gris' % r['id'])
    for x in pz.textos:
        r = rects.get(x['caja'])
        if r and r['tipo'] == 'artefacto' and any(pz.est[e]['fam'] != 'mono' for e, _ in x['runs']):
            falla('2', 'artefacto %s con texto que no es monoespaciado' % r['id'])

    # 3. textos clave
    for c in CLAVE:
        if c not in todo_unido:
            falla('3', 'falta el texto «%s»' % c)

    # 4. rótulo
    if ROTULO not in todo_unido:
        falla('4', 'el rótulo no dice «%s»' % ROTULO)

    # 5. texto dentro de su caja
    for x in pz.textos:
        r = rects.get(x['caja'])
        if not r:
            falla('5', 'texto sin caja: %s' % x['runs'][0][1][:40])
            continue
        if x['x'] < r['x'] - 0.5 or x['x'] + x['ancho'] > r['x'] + r['w'] + 0.5 or \
                x['top'] < r['y'] - 0.5 or x['bot'] > r['y'] + r['h'] + 0.5:
            if r['tipo'] != 'fila':  # el pie de una fila se mide contra la fila entera
                falla('5', 'se sale de %s: «%s»' % (r['id'], ''.join(t for _, t in x['runs'])[:50]))

    # 6. superposiciones
    hijos = {}
    for r in pz.rects:
        hijos.setdefault(r['padre'], []).append(r)
    for padre, rs in hijos.items():
        for i in range(len(rs)):
            for j in range(i + 1, len(rs)):
                a, b = rs[i], rs[j]
                if a['id'] == b['id']:
                    continue
                if a['x'] < b['x'] + b['w'] - 0.5 and b['x'] < a['x'] + a['w'] - 0.5 and \
                        a['y'] < b['y'] + b['h'] - 0.5 and b['y'] < a['y'] + a['h'] - 0.5:
                    falla('6', '%s pisa a %s' % (a['id'], b['id']))
        m = rects.get(padre)
        if m:
            for r in rs:
                if r['x'] < m['x'] - 0.5 or r['y'] < m['y'] - 0.5 or \
                        r['x'] + r['w'] > m['x'] + m['w'] + 0.5 or r['y'] + r['h'] > m['y'] + m['h'] + 0.5:
                    falla('6', '%s se sale de su madre %s' % (r['id'], padre))
    # columnas de una misma fila: ninguna caja cruza a la columna vecina
    for r in pz.rects:
        if r['padre'].startswith('fila-') or r['padre'] in ('entrada', 'cierre', 'bucle'):
            cols = [c for c in pz.col.values() if c[0] - 0.5 <= r['x'] <= c[1]]
            if not cols or r['x'] + r['w'] > cols[0][1] + 0.5:
                falla('6', '%s cruza de columna' % r['id'])

    # 7. conexiones
    ids = set(rects) | {'lienzo'}
    for l in pz.lineas:
        for k in ('de', 'a'):
            if l[k] not in ids:
                falla('7', 'trazo a un id que no existe: %s' % l[k])
    n_spine = sum(1 for l in pz.lineas if l['de'] != l['a'] and l.get('flecha'))
    if n_spine < 9:
        falla('7', 'la columna del centro tiene %d flechas entre cajas (se esperan 9 o más)' % n_spine)

    # 8. líneas sobre texto
    for l in pz.lineas:
        pts = l['pts']
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            xa, xb, ya, yb = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
            for x in pz.textos:
                if xa < x['x'] + x['ancho'] and xb > x['x'] and ya < x['bot'] and yb > x['top']:
                    falla('8', 'un trazo cruza «%s»' % ''.join(t for _, t in x['runs'])[:40])

    # 9. tamaño
    for x in pz.textos:
        for e, t in x['runs']:
            px = pz.est[e]['px']
            if px < 20 or (e in CUERPO and px < 22):
                falla('9', 'texto de %s px: «%s»' % (px, t[:40]))

    # 10. contraste
    for x in pz.textos:
        for e, t in x['runs']:
            c = contraste(pz.est[e]['color'], x['fondo'])
            if c < 4.5:
                falla('10', 'contraste %.2f en «%s»' % (c, t[:30]))

    # 11. lo privado
    for m in re.finditer(r'\b\d{1,3}(\.\d{1,3}){3}\b', todo):
        if m.group(0) not in IP_ADMITIDAS:
            falla('11', 'dirección IP en la lámina: %s' % m.group(0))
    pat = [r'/vm_ext|/home/|[A-Z]:\\\\', r'https?://']
    for p in pat:
        if re.search(p, todo):
            falla('11', 'patrón privado %s' % p)
    for t in [s.strip() for s in os.environ.get('LG06_PRIVADOS', '').split(',') if s.strip()]:
        if t.lower() in todo.lower():
            falla('11', 'término privado en la lámina')
    if not [s for s in os.environ.get('LG06_PRIVADOS', '').split(',') if s.strip()]:
        # 1163 (errata 2.1.3 §3): sin la lista, el control no corrió: rojo, no aviso
        falla('11', 'LG06_PRIVADOS vacía: sin la lista de términos el control no corrió')

    # 12. La zona del ecosistema de IA local (2.1)
    zonas = {z['id']: z for z in d.get('zonas', [])}
    z = zonas.get('Z-ecosistema')
    if not z:
        falla('12', 'falta la zona Z-ecosistema')
    else:
        if not z['centro'] or z['centro'][0].get('tipo') != 'artefacto':
            falla('12', 'la zona: el centro no empieza con su artefacto')
        if not z['der'] or z['der'][0].get('tipo') != 'ejemplo':
            falla('12', 'la zona: la derecha no empieza con su ejemplo')
        for e in (b for b in z['der'] if b.get('tipo') == 'ejemplo'):
            if 'ILUSTRATIVO' not in e.get('marca', 'ILUSTRATIVO') and 'fuente' not in e.get('marca', ''):
                falla('12', 'la zona: ejemplo sin marca')
        if not any(b.get('tipo') == 'etiquetas' for b in z['der']):
            falla('12', 'la zona: sin remisiones')
        if not any(b.get('tipo') in ('fila', 'anidado', 'escalera') for b in z['centro']):
            falla('12', 'la zona: sin rama')
        plano_zona = ' '.join(v for k, v in pc.items()
                              if rects.get(k) and (rects[k]['padre'] == 'fila-Z-ecosistema' or k.startswith(('cab-Z-eco', 'R-eco', 'A-eco', 'N-eco', 'E-eco', 'MB-eco', 'REM-eco'))))
        plano_zona = re.sub(r'\s+', ' ', plano_zona)
        if 'No es:' not in plano_zona:
            falla('12', 'la zona: sin nota «No es:»')
        elementos = textos_del_concepto()
        if len(elementos) != 12:
            falla('12', 'el concepto no dio 12 elementos: %d' % len(elementos))
        for t in elementos:
            if t not in plano_zona:
                falla('12', 'la zona no dice «%s»' % t)
        # 2.2 (fase 1163, nota 1 de la 1325): el gateway, dentro de «Tu máquina»
        gw, maq = rects.get('A-eco-gateway'), rects.get('R-eco-maquina')
        if not gw or not maq:
            falla('12', 'falta el gateway o el recuadro «Tu máquina»')
        elif not (maq['x'] <= gw['x'] and gw['x'] + gw['w'] <= maq['x'] + maq['w'] and
                  maq['y'] <= gw['y'] and gw['y'] + gw['h'] <= maq['y'] + maq['h']):
            falla('12', 'el gateway queda fuera del recuadro «Tu máquina»')

    # 13. Sin el trazado (D34): lo que se publica, la definición y el SVG, cita la guía o
    # el complemento publicado, nunca el trazado, que el lector no tiene. Una ruta a
    # Trazado.md es un metadato de la bitácora, que el armado poda.
    def _citas_del_trazado(texto):
        return re.findall(r'(?i)[^"\n]{0,40}\btrazado\b[^"\n]{0,40}', texto.replace('Trazado.md', ''))
    def _valores(o):
        if isinstance(o, dict):
            return [v for x in o.values() for v in _valores(x)]
        if isinstance(o, list):
            return [v for x in o for v in _valores(x)]
        return [o] if isinstance(o, str) else []
    # los valores, no las claves: la clave «trazado» con su ruta es metadato que el armado poda
    _citas = _citas_del_trazado('\n'.join(_valores(d)))
    _svg = (sys.argv[1] if len(sys.argv) > 1 else lg06.DEF).replace('.def.json', '.svg')
    if os.path.isfile(_svg):
        _citas += _citas_del_trazado(open(_svg, encoding='utf-8').read())
    for _c in _citas:
        falla('13', 'cita el trazado: «%s»' % _c.strip())

    print('%d unidades y %d temas del trazado · %d cajas · %d renglones · %d trazos' % (
        len(tr), sum(len(v) for v in tr.values()), sum(1 for r in pz.rects if r['visible']),
        len(pz.textos), len(pz.lineas)))
    if fallas:
        print('ROJO: %d fallas' % len(fallas))
        for f in fallas[:80]:
            print('  ' + f)
        return 1
    print('VERDE: los trece controles · temas nuevos del capítulo: %s' % (', '.join(nuevos) or 'ninguno (T-N12.3.6 ya en el trazado)'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
