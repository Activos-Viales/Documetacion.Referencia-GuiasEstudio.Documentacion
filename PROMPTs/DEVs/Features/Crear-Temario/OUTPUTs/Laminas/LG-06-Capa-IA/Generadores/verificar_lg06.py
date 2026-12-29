#!/usr/bin/env python3
"""LG-06 2.3 · verificador de la pizarra.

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

Desde la 2.3 (paso 5 extendido con T-N12.4.4 y T-N12.4.5):
 - la cobertura pide 35 temas: la §2 del trazado más lo que suman los capítulos
   U-N12.3 y U-N12.4; los únicos ids nuevos admitidos son T-N12.3.6, T-N12.4.4 y
   T-N12.4.5, valgan en la §2 o vengan del capítulo (si otro cambio los lleva a
   la §2, el control sigue en verde);
14. El paso 5: (a) la línea de los dos temas nuevos es la de su fila del
    temario, sin las citas; (b) el último peldaño de la escalera abre una rama
    con las tres preguntas del diseño, en orden, y la flecha sale de ese peldaño;
    (c) debajo, la ficha de la recuperación con sus tres filas ampliadas (leídas
    del capítulo) y la cuenta de las demás; (d) el ejemplo FL-3 → términos y
    «grietas a lo largo» → coseno, con su marca ILUSTRATIVO; (e) el malo/bueno
    de T-N12.4.5 (promediar / por puesto, con la fórmula de la línea); (f) el
    rótulo cuenta los temas y los ejemplos de la guía en las fuentes; (g) lo
    aprobado no se mueve: contra la versión anterior guardada, lo de arriba del
    paso 5 y lo ya aprobado dentro de él quedan iguales, y lo de abajo baja sólo
    el corrimiento declarado; (h) la fila «Consulta» de la ficha pregunta por
    cada cosa que el capítulo dice que esa fila suma (T-N12.4.5: «su fila
    «Consulta» suma …»), leída del capítulo.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg06  # noqa: E402

# OUTPUTs/, tres niveles arriba de Generadores/ (Laminas/LG-06-Capa-IA/Generadores).
OUTPUTS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TRAZADO = os.path.join(OUTPUTS, 'Bitacoras-Redaccion', 'Guias', '06-Capa-IA', 'Trazado.md')
ROTULO = 'LG-06 2.3 · pizarra · 2026-12-15'
CAPITULOS = [os.path.join(os.path.dirname(TRAZADO), 'U-N12.3.md'),
             os.path.join(os.path.dirname(TRAZADO), 'U-N12.4.md')]
CAP_4 = os.path.join(os.path.dirname(TRAZADO), 'U-N12.4.md')
DISENO_EMB = os.path.join(os.path.dirname(TRAZADO), '..', 'Cohesion', 'G6-EMB', 'Diseno.md')
TEMARIO = os.path.normpath(os.path.join(OUTPUTS, '..', 'ARTIFACTs', 'Tematrio-Descripcion-Contenido-Metologias.md'))
# Los ids que un capítulo puede sumar a la §2 del trazado, por unidad, y el total
NUEVOS_ADMITIDOS = {'U-N12.3': ['T-N12.3.6'], 'U-N12.4': ['T-N12.4.4', 'T-N12.4.5']}
TOTAL_TEMAS = 35
# 2.3: lo que el paso 5 creció (fila-U-N12.4: 551 -> 1356 px; 1327 antes de sumar a la fila
# «Consulta» «qué cuenta como evidencia», que el capítulo pide); todo lo de abajo baja esto
CORRIMIENTO_23 = 805
VERSION_ANTERIOR = 'version-2.2'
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


# ---------------------------------------------------------------------------
# 14. El paso 5 extendido (2.3)
# ---------------------------------------------------------------------------
NUM = {1: 'una', 2: 'dos', 3: 'tres', 4: 'cuatro', 5: 'cinco', 6: 'seis', 7: 'siete', 8: 'ocho',
       9: 'nueve', 10: 'diez', 11: 'once', 12: 'doce'}


def _plano(par):
    """Un párrafo (texto o lista de [estilo, texto]) como texto."""
    if isinstance(par, str):
        return par
    return ''.join(r[1] for r in par)


def _norm(t):
    return re.sub(r'\s+', ' ', t.replace(' ', ' ')).strip()


def linea_del_temario(tema):
    """La celda «qué es · no es» de la fila del tema en el temario, sin las citas a AIL."""
    for ln in open(TEMARIO, encoding='utf-8'):
        if re.match(r'\| \[?%s[\] ]' % re.escape(tema), ln):
            cel = ln.split('|')[2]
            cel = re.sub(r'\s*\(`AIL`[^)]*\)', '', cel).replace('`', '')
            return _norm(cel)
    return None


def ejemplos_del_temario():
    """Los ejemplos de la guía 6: la columna «Ejemplos» de las filas U-N12.k del temario
    (§5.6.1), con los rangos «12.a a 12.b» abiertos y EJ-N12.I. Devuelve el conjunto."""
    txt = open(TEMARIO, encoding='utf-8').read()
    sec = txt.split('#### 5.6.1 ', 1)[1].split('\n#', 1)[0]
    ids = set()
    for ln in sec.splitlines():
        if not re.match(r'\| U-N12\.\d+ ', ln):
            continue
        cel = ln.rstrip().rstrip('|').split('|')[-1]
        for m in re.finditer(r'(?:EJ-N|(?<![\w.-]))12\.(\d+|I)\b(?:\s+a\s+(?:EJ-N)?12\.(\d+))?', cel):
            if m.group(1) == 'I':
                ids.add('I')
                continue
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            ids.update(str(i) for i in range(a, b + 1))
    return ids


def preguntas_del_diseno():
    """Las tres preguntas de la rama, literales del diseño de la extensión (§5, «Centro»)."""
    txt = open(DISENO_EMB, encoding='utf-8').read()
    sec = txt.split('## 5. La LG-06', 1)[1].split('\n## ', 1)[0]
    centro = [ln for ln in sec.splitlines() if ln.startswith('- **Centro:**')]
    return re.findall(r'«(¿[^»]+\?)»', centro[0]) if centro else []


def ficha_del_capitulo():
    """(filas, ampliadas): las filas de la ficha de la recuperación (T-N12.4.3, parte 7) y
    las que T-N12.4.4 y T-N12.4.5 dicen que responden o amplían: una oración que nombra
    «fila(s) «…»» con «responde», «crece» o «suma». Una fila sólo citada («Es la fila
    «Fragmentación» … y no se repite aquí») no cuenta."""
    txt = open(CAP_4, encoding='utf-8').read()
    t3 = txt.split('### T-N12.4.3 ', 1)[1].split('### T-N12.4.4 ', 1)[0]
    anexo = t3.split('#### 7. Anexo', 1)[1]
    filas = []
    for ln in anexo.splitlines():
        m = re.match(r'\| ([^|]+?) \| ', ln)
        if m and m.group(1) not in ('Campo', '---'):
            filas.append(m.group(1))
    nuevos = txt.split('### T-N12.4.4 ', 1)[1]
    oraciones = re.split(r'(?<=\.)\s+|\n', nuevos)
    ampliadas = [f for f in filas if any(
        '«%s»' % f in o and re.search(r'\bfilas?\b', o) and re.search(r'\b(responde|crece|suma)\b', o)
        for o in oraciones)]
    return filas, ampliadas


def _maqueta_anterior():
    """La maquetación de la versión anterior guardada, con su propio generador."""
    import importlib.util
    sys.dont_write_bytecode = True
    carpeta = os.path.join(lg06.RAIZ, VERSION_ANTERIOR)
    spec = importlib.util.spec_from_file_location('lg06_anterior', os.path.join(carpeta, 'Generadores', 'lg06.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.maquetar(os.path.join(carpeta, 'LG-06.def.json'))


def _subarbol(pzx, raiz):
    hijos = {}
    for r in pzx.rects:
        hijos.setdefault(r['padre'], []).append(r['id'])
    out, pila = set(), [raiz]
    while pila:
        x = pila.pop()
        if x not in out:
            out.add(x)
            pila += hijos.get(x, [])
    return out


def control_14(pz, d, tr, rects):
    p5 = {p['id']: p for p in d['pasos']}.get('U-N12.4')
    if not p5:
        falla('14', 'falta el paso U-N12.4')
        return
    pc = plano_por_caja(pz)
    # (a) la línea de los temas nuevos es la de su fila del temario
    izq = {b.get('id'): b for b in p5['izq'] if b.get('tipo') == 'tema'}
    for t in NUEVOS_ADMITIDOS['U-N12.4']:
        esperado = linea_del_temario(t)
        if t not in izq:
            falla('14a', '%s no está a la izquierda del paso 5' % t)
        elif not esperado:
            falla('14a', 'el temario no tiene la fila de %s' % t)
        elif _norm(_plano(izq[t].get('linea') or '')).rstrip('.') != esperado.rstrip('.'):
            falla('14a', 'la línea de %s no es la «qué es · no es» de su fila del temario' % t)
    # (b) la rama de tres preguntas desde el último peldaño
    preguntas = preguntas_del_diseno()
    if len(preguntas) != 3:
        falla('14b', 'el diseño no dio tres preguntas: %d' % len(preguntas))
    cen = p5['centro']
    i = next((k for k, b in enumerate(cen) if b.get('tipo') == 'escalera'), None)
    esc = cen[i] if i is not None else None
    fila = cen[i + 1] if i is not None and i + 1 < len(cen) and cen[i + 1].get('tipo') == 'fila' else None
    if not esc or not fila:
        falla('14b', 'después de la escalera no hay una rama')
    else:
        ult = _norm(_plano(esc['items'][-1]))
        if ult != 'RAG con citas (fragmentos)':
            falla('14b', 'el último peldaño no es «RAG con citas (fragmentos)»: «%s»' % ult)
        cabezas = [_norm(_plano(h['p'][0])) for h in fila['hijos']]
        if cabezas != preguntas:
            falla('14b', 'la rama no trae las tres preguntas del diseño, en orden: %s' % cabezas)
        if any(h.get('termina') for h in fila['hijos']):
            falla('14b', 'una pregunta de la rama termina a trazos')
        pel = rects.get('%s.%d' % (esc['id'], len(esc['items']) - 1))
        lin = [l for l in pz.lineas if l['de'] == esc['id'] and l['a'] == fila['id']]
        if not pel or len(lin) != 1:
            falla('14b', 'la rama no se une a la escalera')
        else:
            x0, y0 = lin[0]['pts'][0]
            if not (pel['x'] < x0 < pel['x'] + pel['w'] and abs(y0 - (pel['y'] + pel['h'])) < 0.5):
                falla('14b', 'la flecha a la rama no sale del último peldaño')
    # (c) debajo de la rama, la ficha de la recuperación con sus tres filas ampliadas
    ficha = cen[i + 2] if fila and i + 2 < len(cen) else {}
    if ficha.get('tipo') != 'artefacto' or ficha.get('titulo') != 'Ficha de la recuperación':
        falla('14c', 'debajo de la rama no está el artefacto «Ficha de la recuperación»')
    else:
        filas, ampliadas = ficha_del_capitulo()
        if len(ampliadas) != 3:
            falla('14c', 'el capítulo no dio tres filas ampliadas: %s' % ampliadas)
        items = ficha.get('lista', [])
        nombres = [m.group(1) for m in (re.match(r'- ([^:]+):', it) for it in items) if m]
        if nombres != ampliadas:
            falla('14c', 'la ficha no trae las filas ampliadas del capítulo, en su orden: %s' % nombres)
        resto = len(filas) - len(ampliadas)
        if not any('otras %s filas' % NUM.get(resto, str(resto)) in it for it in items):
            falla('14c', 'la ficha no dice cuántas filas más tiene (%d)' % resto)
        if len([l for l in pz.lineas if l['de'] == fila['id'] and l['a'] == ficha.get('id')]) != 1:
            falla('14c', 'la rama no baja a la ficha')
    # (h) la fila «Consulta» cubre lo que el capítulo dice que suma
    if ficha.get('tipo') == 'artefacto':
        cap = open(CAP_4, encoding='utf-8').read()
        m = re.search(r'su fila «Consulta» suma (.+?)\.(?:\s|$)', cap)
        cons = [it for it in ficha.get('lista', []) if it.startswith('- Consulta:')]
        if not m or not cons:
            falla('14h', 'no se leyó qué suma la fila «Consulta» o la ficha no la tiene')
        else:
            partes = [x.strip() for x in re.split(r',\s*|\s+y\s+(?=qu[eé]\s)', m.group(1)) if x.strip()]
            vacias = {'que', 'qué', 'con', 'desde', 'pasa', 'como', 'cuenta', 'sin', 'del', 'las', 'los', 'una'}
            for parte in partes:
                claves = [w for w in re.findall(r'\w+', parte.lower()) if len(w) >= 5 and w not in vacias]
                if claves and not all(w in cons[0].lower() for w in claves):
                    falla('14h', 'la fila «Consulta» no pregunta por «%s» (capítulo)' % parte)

    # (d) el ejemplo: FL-3 -> términos; «grietas a lo largo» -> coseno
    hallado = False
    for e in (b for b in p5['der'] if b.get('tipo') == 'ejemplo'):
        pars = [_norm(_plano(x)) for x in e['p']]
        a = [x for x in pars if 'FL-3' in x]
        b = [x for x in pars if 'grietas a lo largo' in x]
        if a and b and '→ términos' in a[0] and 'coseno' not in a[0] and \
                '→ coseno' in b[0] and 'términos' not in b[0]:
            hallado = True
            if 'ILUSTRATIVO' not in e.get('marca', 'ILUSTRATIVO') or \
                    'ILUSTRATIVO' not in pc.get(e.get('id'), ''):
                falla('14d', 'el ejemplo de la búsqueda híbrida no lleva su marca ILUSTRATIVO')
    if not hallado:
        falla('14d', 'falta el ejemplo «FL-3» → términos y «grietas a lo largo» → coseno')
    # (e) malo/bueno de T-N12.4.5
    mbs = [b for b in p5['der'] if b.get('tipo') == 'malobueno' and b.get('tema') == 'T-N12.4.5']
    form = re.search(r'1/\(\d+ \+ puesto\)', _norm(_plano(izq.get('T-N12.4.5', {}).get('linea') or '')))
    if len(mbs) != 1:
        falla('14e', 'falta el malo/bueno de T-N12.4.5')
    else:
        mb = mbs[0]
        if 'promediar' not in mb['malo'] or 'por puesto' not in mb['bueno']:
            falla('14e', 'el malo/bueno no es «promediar puntajes / fusionar por puesto»')
        if not form or form.group(0) not in _norm(mb['bueno']):
            falla('14e', 'la fórmula del bueno no es la de la línea de T-N12.4.5')
    # (f) el rótulo cuenta en las fuentes
    cuentas = '%d capítulos · %d temas · %d ejemplos' % (len(tr), sum(len(v) for v in tr.values()),
                                                       len(ejemplos_del_temario()))
    if cuentas not in _norm(pc.get('N-rotulo-lamina', '')):
        falla('14f', 'el rótulo no dice «%s»' % cuentas)
    # (g) lo aprobado no se mueve
    ant = _maqueta_anterior()
    ra = {r['id']: r for r in ant.rects}
    fa, fn = ra.get('fila-U-N12.4'), rects.get('fila-U-N12.4')
    delta = fn['h'] - fa['h']
    if abs(delta - CORRIMIENTO_23) > 0.5:
        falla('14g', 'el paso 5 creció %+.1f px; el corrimiento declarado es %+d' % (delta, CORRIMIENTO_23))
    fin5 = fa['y'] + fa['h']
    s5a, s5n = _subarbol(ant, 'fila-U-N12.4'), _subarbol(pz, 'fila-U-N12.4')
    rm = _subarbol(ant, 'RM-5')
    movidos = []
    for r in ant.rects:
        n = rects.get(r['id'])
        if not n:
            movidos.append('%s desaparece' % r['id'])
            continue
        if r['id'] == 'fila-U-N12.4':
            esp = (r['x'], r['y'], r['w'])
            got = (n['x'], n['y'], n['w'])
        elif r['id'] in rm or r['id'] == 'N-rotulo-lamina':
            # la remisión del paso 5 baja dentro de su paso; el rótulo cambia de texto
            esp, got = (r['x'], r['w']), (n['x'], n['w'])
            if r['id'] == 'N-rotulo-lamina' and abs(n['y'] - (r['y'] + delta)) > 0.5:
                movidos.append(r['id'])
        else:
            dy = delta if (r['id'] not in s5a and r['y'] >= fin5 - 0.5) else 0
            esp = (r['x'], r['y'] + dy, r['w'], r['h'])
            got = (n['x'], n['y'], n['w'], n['h'])
        if any(abs(a - b) > 0.5 for a, b in zip(esp, got)):
            movidos.append(r['id'])
    # los textos de fuera del paso 5 (salvo el rótulo) y los ya aprobados dentro de él
    def _textos(pzx, s5, excluir):
        return [(x['caja'], x['x'], x['y'], tuple(x['runs'])) for x in pzx.textos
                if x['caja'] not in excluir and x['caja'] != 'N-rotulo-lamina']
    ta = _textos(ant, s5a, rm)
    tn = {(c, round(x, 1), round(y, 1), runs) for c, x, y, runs in _textos(pz, s5n, set())}
    for c, x, y, runs in ta:
        dy = delta if (c not in s5a and y >= fin5) else 0
        if (c, round(x, 1), round(y + dy, 1), runs) not in tn:
            movidos.append('texto «%s»' % ''.join(t for _, t in runs)[:30])
    la = [l for l in ant.lineas if l['de'] not in s5a and l['a'] not in s5a]
    ln_ = [l for l in pz.lineas if l['de'] not in s5n and l['a'] not in s5n]
    if len(la) != len(ln_):
        movidos.append('trazos fuera del paso 5: %d antes, %d ahora' % (len(la), len(ln_)))
    else:
        for a, b in zip(la, ln_):
            esp = [(x, y + (delta if y >= fin5 else 0)) for x, y in a['pts']]
            if len(esp) != len(b['pts']) or any(abs(p - q) > 0.5 for u, v in zip(esp, b['pts']) for p, q in zip(u, v)):
                movidos.append('trazo %s -> %s' % (a['de'], a['a']))
    for mv in movidos[:20]:
        falla('14g', 'se movió lo aprobado: %s' % mv)


def main():
    pz = lg06.maquetar(sys.argv[1] if len(sys.argv) > 1 else lg06.DEF)
    d = pz.d
    rects = {r['id']: r for r in pz.rects}
    todo = ' '.join(texto_plano(pz))
    todo_unido = re.sub(r'\s+', ' ', todo)

    # 1. cobertura
    tr = leer_trazado()
    # Cada id admitido vale en la §2 o sumado por su capítulo, pero sólo ésos (2.3: 35 temas)
    en_tr = {t for v in tr.values() for t in v}
    faltan_en_tr = [t for v in NUEVOS_ADMITIDOS.values() for t in v if t not in en_tr]
    base = TOTAL_TEMAS - len(faltan_en_tr)
    if len(tr) != 9 or sum(len(v) for v in tr.values()) != base:
        falla('1', 'el trazado no dio 9 unidades y %d temas: %d y %d' % (base, len(tr), sum(len(v) for v in tr.values())))
    nuevos = leer_capitulos(tr)
    if sorted(nuevos) != sorted(faltan_en_tr) or \
            any(t not in tr.get(u, []) for u, ts in NUEVOS_ADMITIDOS.items() for t in ts):
        falla('1', 'los capítulos no suman sólo %s: suman %s' % (faltan_en_tr, nuevos))
    if sum(len(v) for v in tr.values()) != TOTAL_TEMAS:
        falla('1', 'la guía no da %d temas: %d' % (TOTAL_TEMAS, sum(len(v) for v in tr.values())))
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

    control_14(pz, d, tr, rects)

    print('%d unidades y %d temas del trazado · %d cajas · %d renglones · %d trazos' % (
        len(tr), sum(len(v) for v in tr.values()), sum(1 for r in pz.rects if r['visible']),
        len(pz.textos), len(pz.lineas)))
    if fallas:
        print('ROJO: %d fallas' % len(fallas))
        for f in fallas[:80]:
            print('  ' + f)
        return 1
    print('VERDE: los catorce controles · temas nuevos de los capítulos: %s · corrimiento %+d px' % (
        ', '.join(nuevos) or 'ninguno (todos en el trazado)', CORRIMIENTO_23))
    return 0


if __name__ == '__main__':
    sys.exit(main())
