#!/usr/bin/env python3
"""LG-06E 1.1 · verificador del póster «Embeddings y búsqueda vectorial en .NET».

Importa lg06e.py y usa la misma maquetación: lo que se dibuja es lo que se
verifica. Sale con 1 si algún control da rojo.

Uso:  python3 Generadores/verificar_lg06e.py [--def <otra.def.json>] [--png <LG-06E.png>]
      (desde la carpeta LG-06E; --def sirve para las fallas plantadas)

Variables de entorno:
  LG06E_PRIVADOS  términos privados separados por comas (la lista no se escribe
                  acá ni en ningún archivo); vacía, el control 14 da rojo.
  LG06E_CAPITULO  ruta del capítulo U-N12.4.md; si falta, se busca subiendo
                  hasta OUTPUTs/Bitacoras-Redaccion/Guias/06-Capa-IA/.

Controles:
 1. Inventario 6.1 a 6.9: las cuentas (2 modelos y 1 cita · 3 + 1 pasos de
    Indexar y 6 de Preguntar · 4 lugares · 5 criterios · 14 nombres · 1 fórmula
    · 7 reglas · 4 de después · 2 ejemplos) y los nombres literales; cada uno
    de los 14 nombres de .NET, en una sola placa.
 2. Literales: cada pregunta, igual a una línea en negrita del capítulo; la
    cita, igual a la del capítulo, con su URL y su fecha; nunca «recomienda».
 3. Cada texto dentro de su caja, cada nodo dentro de su zona y todo dentro
    del margen.
 4. Superposiciones: ningún renglón pisa a otro ni ningún nodo a otro.
 5. Conexiones: unen nodos que existen, sus extremos tocan las cajas y las
    líneas de grupos distintos no se cruzan.
 6. Contraste WCAG: texto >= 4,5:1 contra su fondo; líneas >= 3:1 contra la zona.
 7. Letra >= el mínimo de la definición (46 px = 11 pt a 300 ppp).
 8. Ninguna línea ni punta de flecha cruza un renglón.
 9. Los dos caminos: K1 entra por el borde izquierdo del registro y K2 toca la
    barra por el derecho; un solo modelo de embeddings, con un brazo a cada
    camino; los dos glifos a igual altura, con la barra en medio; la lista por
    términos mide lo que la de coseno.
10. Δ5: ninguna placa de almacén toca la fila de la memoria; el aviso está.
11. Sin cifras de calidad: ni «%» ni decimales (salvo el nombre del modelo).
12. Reservas vacías: R-PLAN y R-LUGAR, dentro de su zona y sin nada encima.
13. El 60 nunca junto a «k»; los ecos de SQL, sólo los cuatro; cada sigla
    usada, en la lista de siglas.
14. Privado: IP, rutas de máquina y URL (salvo la de la cita) siempre; además,
    los términos de LG06E_PRIVADOS y las palabras de trabajo interno, en lo
    que se dibuja.
15. Publicable: el generador y la definición (fuera de «fuentes») sin palabras
    de trabajo interno, rutas absolutas ni nombres de máquina.
16. El rótulo dice id, versión, formato, fecha y la marca de datos.
17. Cada carácter dibujado está en la tabla de anchos.
18. Marcas: cada ejemplo, en amarillo con ILUSTRATIVO; Voyage AI, sólo junto a
    un sello SIN VERIFICAR; lo que corre, con sello lleno.
19. Gris medido en el PNG (si se pasa --png o existe LG-06E.png): azul y ocre
    separados por 40 niveles o más; el ocre, además, a rayas.

Desde la 1.1 (lo que la 1.0 no veía):
20. El encuentro se dibuja: un trazo ocre, encima de las cajas, sale de la
    fila del glifo azul (dentro del registro, a su derecha), cruza la barra y
    llega al glifo ocre, a su altura; «aquí se encuentran» está en esa fila del
    registro y en ninguna caja de Preguntar; la leyenda dice qué es la barra.
21. HybridSearchAsync no está en una caja de paso ni en el panel de la
    fórmula: va en una nota unida a «fusión por puesto», con «sólo si el
    conector la trae»; y no hay placa a trazos sin su entrada en la leyenda.
22. Vocabulario: ni «brazo» (no es del capítulo); el rótulo de los brazos es
    la R1 literal; la pestaña del registro no da el almacén por hecho («si es
    un almacén»).
23. Sin estado: la lámina publicada no lleva estado de trabajo; ni la
    definición tiene «estado» en «meta» ni un renglón dibujado (ni el SVG
    escrito, si existe) dice «en revisión», «borrador» o «aprobada».

Además, el control 5 admite que una conexión salga de una marca o llegue a
ella («ancla_desde», «ancla_hasta») si la marca está dentro de su nodo.
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lg06e  # noqa: E402

PROHIBIDO = [t.strip().lower() for t in os.environ.get('LG06E_PRIVADOS', '').split(',') if t.strip()]
ESTADOS = ('en revisión', 'borrador', 'aprobada', 'aprobado')
INTERNO = re.compile(r'\b(fases?|turnos?|sesi[oó]n(es)?|cartas?|mesas?|presidencia|costos?|despachos?|folios?)\b', re.I)
PATRONES = [r'\b\d{1,3}(?:\.\d{1,3}){3}\b', r'(?:^|[\s"\'(])/(?:home|vm|vm_ext|mnt|opt|srv|tmp)/', r'https?://']
URL_CITA = 'https://platform.claude.com/docs/en/build-with-claude/embeddings'
CITA = '«Anthropic does not offer its own embedding model.»'
FECHA_CITA = 'consultada el 2026-12-14'
TOL = 1.0

NOMBRES_NET = [
    'IEmbeddingGenerator<string, Embedding<float>>', 'Microsoft.Extensions.VectorData', 'VectorStore',
    'VectorStoreCollection<TKey, TRecord>', '[VectorStoreKey]', '[VectorStoreData]',
    '[VectorStoreVector(Dimensiones, …)]', 'SearchAsync', 'HybridSearchAsync',
    'CommunityToolkit.VectorData.InMemory', 'CommunityToolkit.VectorData.PgVector', 'IBuscadorDeFragmentos',
    'IA__Embeddings__Modelo', 'IA__Busqueda__Almacen']
PASOS_INDEXAR = ['fuente', 'fragmentos con id, por título con tope', 'vector de cada fragmento']
PASOS_PREGUNTAR = ['pregunta', 'permiso antes', 'lista por términos', 'lista por coseno', 'evidencia',
                   'fusión por puesto', 'los k primeros con su fuente']
LUGARES = [('n19', ['memoria, a mano', 'BuscadorEnMemoria', 'la respuesta del caso']),
           ('n21', ['CommunityToolkit.VectorData.InMemory', 'sólo para prototipos', 'No es «memoria, a mano»']),
           ('n22', ['la base que la aplicación ya tiene, con su conector', 'CommunityToolkit.VectorData.PgVector']),
           ('n23', ['un motor dedicado'])]
CRITERIOS = ['Origen', 'Tamaño', 'Instancias', 'Híbrida', 'Permisos']
FORMULA = 'puntaje de un fragmento = suma, en cada lista, de 1/(60 + puesto), con el puesto desde 1'
REGLAS = ['el mismo modelo indexa y consulta', 'cambiar de modelo obliga a reindexar',
          'la dimensión se comprueba al arrancar', 'el permiso va antes de puntuar', 'sin evidencia, vacío',
          'sin modelo de embeddings, sólo términos', 'la cita se valida en código, y «No sé» es un camino previsto']
LUGAR_ESCUDO = {'R1': 'n6', 'R2': 'n26', 'R3': 'n26', 'R4': 'nbarra', 'R5': 'n30', 'R6': 'n28', 'R7': 'n11'}
SIN_VERIFICAR = ['los proveedores con clave (Voyage AI)', 'los vectores del modelo en el almacén',
                 'la fusión del conector con el modelo', 'los tiempos', 'el umbral de coseno (sin calibrar)',
                 'dónde deja de alcanzar la memoria']
EJEMPLOS = [('n27', '«grietas a lo largo de la calzada»'), ('n28', '«¿Qué dice el manual sobre la fisura FL-3?»')]
ECOS = ['INSERT', 'WHERE', 'TOP k', 'SELECT']
SIGLAS = ['RAG', 'RRF', 'MRR']
LEYENDA = 'n41'
REGLAS_NODO = 'n37'


def lum(hexa):
    h = hexa.lstrip('#')
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def gris(hexa):
    h = hexa.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return 0.299 * r + 0.587 * g + 0.114 * b


def inter(a, b, h=0.0):
    return a[0] < b[2] - h and b[0] < a[2] - h and a[1] < b[3] - h and b[1] < a[3] - h


def dentro(a, b, t=TOL):
    return a[0] >= b[0] - t and a[1] >= b[1] - t and a[2] <= b[2] + t and a[3] <= b[3] + t


def seg_cruza(p, q, caja):
    x0, y0, x1, y1 = caja
    if abs(p[1] - q[1]) < 0.01:
        a, b = sorted((p[0], q[0]))
        return y0 < p[1] < y1 and a < x1 and b > x0
    if abs(p[0] - q[0]) < 0.01:
        a, b = sorted((p[1], q[1]))
        return x0 < p[0] < x1 and a < y1 and b > y0
    return True   # sólo se dibujan tramos rectos


def segs_cruzan(a, b, c, d):
    """Dos tramos rectos (horizontal o vertical), ¿se cortan?"""
    def caja(p, q):
        return min(p[0], q[0]), min(p[1], q[1]), max(p[0], q[0]), max(p[1], q[1])
    A, B = caja(a, b), caja(c, d)
    return A[0] <= B[2] and B[0] <= A[2] and A[1] <= B[3] and B[1] <= A[3]


def en_borde(pt, caja, t=2.0):
    x, y = pt
    x0, y0, x1, y1 = caja
    sobre_v = (abs(x - x0) <= t or abs(x - x1) <= t) and y0 - t <= y <= y1 + t
    sobre_h = (abs(y - y0) <= t or abs(y - y1) <= t) and x0 - t <= x <= x1 + t
    return sobre_v or sobre_h


def buscar_capitulo():
    r = os.environ.get('LG06E_CAPITULO')
    if r:
        return r
    d = os.path.dirname(AQUI)
    while d and d != os.path.dirname(d):
        if os.path.basename(d) == 'OUTPUTs':
            return os.path.join(d, 'Bitacoras-Redaccion', 'Guias', '06-Capa-IA', 'U-N12.4.md')
        d = os.path.dirname(d)
    return ''


def sin_fuentes(v):
    if isinstance(v, dict):
        return {k: sin_fuentes(x) for k, x in v.items() if k not in ('fuentes', 'fuente_de_contenido')}
    if isinstance(v, list):
        return [sin_fuentes(x) for x in v]
    return v


def main(args):
    ruta = lg06e.DEF
    if '--def' in args:
        ruta = args[args.index('--def') + 1]
    png = os.path.join(lg06e.RAIZ, 'LG-06E.png')
    if '--png' in args:
        png = args[args.index('--png') + 1]
    d = lg06e.cargar(ruta)
    p = lg06e.Poster(d).maquetar()
    rojos = []

    def falla(control, msg):
        rojos.append((control, msg))

    T = p.textos
    N = p.nodos
    formas = p.formas
    chips = [q for q in formas if q['t'] == 'chip']

    def textos_de(nid):
        ts = sorted([t for t in T if t['dueno'] == nid], key=lambda t: (round(t['base']), t['x']))
        return ts

    def junto(nid):
        return re.sub(r'\s+', ' ', ' '.join(t['texto'] for t in textos_de(nid)))

    def chips_en(nid):
        return [c for c in chips if c['dueno'] == nid]

    def chip_texto(c):
        return [t['texto'] for t in T if t['dueno'] == c['dueno'] and dentro(t['caja'], c['caja'], 0.5)][0]

    todo = ' '.join(junto(n) for n in N)
    fuera_leyenda = [t for t in T if t['dueno'] != LEYENDA]

    # 1. Inventario --------------------------------------------------------
    serv = [n for n in N.values() if n['forma'] == 'servicio']
    titulos = sorted(textos_de(n['id'])[0]['texto'] for n in serv)
    if titulos != ['Modelo de chat', 'Modelo de embeddings']:
        falla('1 inventario', '6.1: los modelos son %s' % titulos)
    for nid, frase in (('n6', 'da los vectores'), ('n11', 'redacta')):
        if frase not in junto(nid):
            falla('1 inventario', '6.1: falta «%s» en %s' % (frase, nid))
    if [t['texto'] for t in T].count(CITA) != 1:
        falla('1 inventario', '6.1.3: la cita no está una vez, literal')
    for frase in ('un modelo por función', 'pueden ser de dos proveedores',
                  'No es: pedirle los vectores al modelo de chat'):
        if frase not in junto('n10'):
            falla('1 inventario', '6.1.4: falta «%s»' % frase)
    ops_ind = [n for n in N.values() if n['forma'] == 'op' and n['clase'] == 'indexar']
    ops_pre = [n for n in N.values() if n['forma'] == 'op' and n['clase'] == 'preguntar']
    if sorted(junto(n['id']) for n in ops_ind) != sorted(PASOS_INDEXAR):
        falla('1 inventario', '6.2: los pasos de Indexar son %s' % sorted(junto(n['id']) for n in ops_ind))
    if 'Dónde viven los vectores' not in junto('n17'):
        falla('1 inventario', '6.2: falta el cuarto paso de Indexar, «Dónde viven los vectores»')
    if len(ops_pre) != 6:
        falla('1 inventario', '6.2: Preguntar tiene %d cajas (5 pasos con dos listas, 6 cajas)' % len(ops_pre))
    for paso in PASOS_PREGUNTAR:
        if not any(junto(n['id']).startswith(paso) for n in ops_pre) and paso not in junto('n25'):
            falla('1 inventario', '6.2: falta el paso «%s»' % paso)
    for frase, nid in (('al arrancar o por lote', 'n12'), ('por pedido', 'n13')):
        if frase not in junto(nid):
            falla('1 inventario', '6.2: falta «%s»' % frase)
    filas = [n for n in N.values() if n['forma'] == 'fila']
    if len(filas) != 4:
        falla('1 inventario', '6.3: hay %d lugares' % len(filas))
    for nid, frases in LUGARES:
        for fr in frases:
            if nid not in N or fr not in junto(nid):
                falla('1 inventario', '6.3: falta «%s» en %s' % (fr, nid))
    cas = [q for q in formas if q['t'] == 'casilla']
    nombres_cas = []
    for c in sorted(cas, key=lambda q: q['caja'][1]):
        renglon = [t for t in T if t['dueno'] == c['dueno'] and abs((t['caja'][1] + t['caja'][3]) / 2 -
                                                                    (c['caja'][1] + c['caja'][3]) / 2) < 30]
        nombres_cas.append((renglon[0]['texto'] if renglon else '', c['on']))
    if [n for n, _ in nombres_cas] != CRITERIOS or [n for n, on in nombres_cas if on] != ['Origen']:
        falla('1 inventario', '6.4: las casillas son %s' % nombres_cas)
    if 'Sale de la aplicación y cambia con el despliegue: memoria' not in junto('n24'):
        falla('1 inventario', '6.4: falta la frase de Origen')
    textos_chip = [chip_texto(c) for c in chips]
    for nombre in NOMBRES_NET:
        n = textos_chip.count(nombre)
        if n != 1:
            falla('1 inventario', '6.5: «%s» está en %d placas' % (nombre, n))
    if 'recorte' not in junto('n26') or 'Dimensiones = 1024' not in textos_chip:
        falla('1 inventario', '6.5: el atributo recortado no dice «recorte» ni `Dimensiones = 1024`')
    hib = [c for c in chips if chip_texto(c) == 'HybridSearchAsync']
    if not hib or 'sólo si el conector la trae' not in junto(hib[0]['dueno']):
        falla('1 inventario', '6.5: HybridSearchAsync sin «sólo si el conector la trae»')
    if 'memoria' not in textos_chip or 'pgvector' not in textos_chip:
        falla('1 inventario', '6.5: faltan los valores de IA__Busqueda__Almacen')
    panel = junto('n32')
    for fr in (FORMULA, 'No es promediar puntajes.', '60 = la constante de RRF'):
        if fr not in panel:
            falla('1 inventario', '6.6: falta «%s»' % fr)
    regla_txt = []
    for t in textos_de(REGLAS_NODO):
        regla_txt.append(t['texto'])
    esc_reglas = sorted([q for q in formas if q['t'] == 'escudo' and q['dueno'] == REGLAS_NODO],
                        key=lambda q: q['caja'][1])
    nums = [[t['texto'] for t in T if t['dueno'] == REGLAS_NODO and dentro(t['caja'], q['caja'], 0.5)][0]
            for q in esc_reglas]
    if nums != ['R%d' % i for i in range(1, 8)]:
        falla('1 inventario', '6.7: los escudos de las reglas son %s' % nums)
    for r in REGLAS:
        if r not in regla_txt:
            falla('1 inventario', '6.7: falta la regla «%s»' % r)
    for t in ('Lo que fija el código', 'se prueban sin modelo'):
        if t not in regla_txt:
            falla('1 inventario', '6.7: falta «%s»' % t)
    escudos = [(q, [t['texto'] for t in T if t['dueno'] == q['dueno'] and dentro(t['caja'], q['caja'], 0.5)][0])
               for q in formas if q['t'] == 'escudo' and q['dueno'] not in (REGLAS_NODO, LEYENDA)]
    lugar = sorted((n, q['dueno']) for q, n in escudos)
    if lugar != sorted(LUGAR_ESCUDO.items()):
        falla('1 inventario', '6.7: los escudos en su lugar son %s' % lugar)
    for nid, frases in (('n35', ['contexto', '[Fuente: <id>]', 'el ejemplo sólo recupera']),
                        ('n39', ['Lo que se mide', 'tasa de acierto en k', 'rango recíproco medio (MRR)',
                                 'contra líneas base: el azar y la búsqueda por palabras compartidas']),
                        ('n36', ['El dato exacto se consulta', 'T-N12.4.1']),
                        ('n40', ['corre', 'las pruebas sin modelo', 'el servidor Ollama local', 'SIN VERIFICAR'] +
                         SIN_VERIFICAR)):
        for fr in frases:
            if nid not in N or fr not in junto(nid):
                falla('1 inventario', '6.8: falta «%s» en %s' % (fr, nid))
    ilus = [q for q in formas if q['t'] == 'ilu']
    for nid, ej in EJEMPLOS:
        caja = [q for q in ilus if q['dueno'] == nid]
        txt = ' '.join(t['texto'] for t in T if t['dueno'] == nid and caja and dentro(t['caja'], caja[0]['caja']))
        if ej not in txt or 'ILUSTRATIVO' not in txt:
            falla('1 inventario', '6.9: el ejemplo %s no está en amarillo con ILUSTRATIVO en %s' % (ej, nid))

    # 2. Literales contra el capítulo --------------------------------------
    cap = buscar_capitulo()
    if not cap or not os.path.exists(cap):
        falla('2 literales', 'no se encontró el capítulo (LG06E_CAPITULO)')
    else:
        lineas = open(cap, encoding='utf-8').read().splitlines()
        negritas = {ln[2:-2] for ln in lineas if ln.startswith('**¿') and ln.endswith('?**')}
        texto_cap = '\n'.join(lineas)
        pregs = []
        for nid in N:
            if nid == LEYENDA:
                continue
            ts = [t for t in textos_de(nid) if t['estilo'] == 'preg']
            if ts:
                pregs.append(' '.join(t['texto'] for t in ts))
        if len(pregs) != 10:
            falla('2 literales', 'hay %d preguntas de la guía (son 10)' % len(pregs))
        for s in pregs:
            if not s.startswith('-- ') or s[3:] not in negritas:
                falla('2 literales', 'pregunta que no es una línea en negrita del capítulo: «%s»' % s[:70])
        if CITA.strip('«»') not in texto_cap or URL_CITA.split('://')[1] not in texto_cap:
            falla('2 literales', 'la cita o su URL no están en el capítulo')
        if FECHA_CITA not in junto('n4') or '2026-12-14' not in texto_cap:
            falla('2 literales', 'la fecha de la cita no es la del capítulo')
        if URL_CITA not in textos_chip:
            falla('2 literales', 'falta la URL de la cita')
    if re.search(r'recomiend|recomend', todo, re.I):
        falla('2 literales', 'aparece «recomienda»')

    # 3. Cajas, zonas y margen ---------------------------------------------
    M = p.M
    lienzo = (M, M, p.W - M, p.H - M)
    for t in T:
        n = N[t['dueno']]
        caja = n['caja']
        if n['forma'] != 'libre':
            g = n['f'].get('grosor', 0) / 2
            caja = (caja[0] + g, caja[1] + g, caja[2] - g, caja[3] - g)
        if not dentro(t['caja'], caja):
            falla('3 caja', '«%s» sale de %s' % (t['texto'][:50], t['dueno']))
        if not dentro(t['caja'], lienzo):
            falla('3 caja', '«%s» sale del margen' % t['texto'][:50])
    for q in formas:
        if q['t'] not in ('nodo',) and q.get('dueno') in N and not dentro(q['caja'], N[q['dueno']]['caja']):
            falla('3 caja', 'una figura %s sale de %s' % (q['t'], q['dueno']))
    for n in N.values():
        z = p.zonas.get(n['zona'])
        if not z or not dentro(n['caja'], z['rect']):
            falla('3 caja', '%s no está dentro de su zona %s' % (n['id'], n['zona']))
        if n['natural'] > n['caja'][3] - n['caja'][1] + TOL:
            falla('3 caja', '%s: el contenido pide %d px de alto y tiene %d' % (
                n['id'], n['natural'], n['caja'][3] - n['caja'][1]))

    # 4. Superposiciones ---------------------------------------------------
    for i, a in enumerate(T):
        for b in T[i + 1:]:
            if inter(a['caja'], b['caja'], 1.0):
                falla('4 superposición', '«%s» pisa «%s»' % (a['texto'][:30], b['texto'][:30]))
    ns = list(N.values())
    for i, a in enumerate(ns):
        for b in ns[i + 1:]:
            if inter(a['caja'], b['caja'], 0.5):
                falla('4 superposición', '%s pisa %s' % (a['id'], b['id']))

    # 5. Conexiones --------------------------------------------------------
    for tr in p.trazos:
        for lado, idx in (('desde', 0), ('hasta', -1)):
            nid = tr.get(lado)
            if nid not in N:
                falla('5 conexiones', '%s: %s «%s» no existe' % (tr['id'], lado, nid))
                continue
            pt = tr['pts'][idx]
            ancla = tr.get('ancla_' + lado)
            if ancla:
                caja_a = p.cajas.get(ancla)
                if not caja_a or not dentro(caja_a, N[nid]['caja']):
                    falla('5 conexiones', '%s: la marca %s no está dentro de %s' % (tr['id'], ancla, nid))
                elif not en_borde(pt, caja_a):
                    falla('5 conexiones', '%s: el extremo %s no toca la marca %s' % (tr['id'], lado, ancla))
                continue
            if lado == 'desde' and tr['id'] != tr['grupo'] and not en_borde(pt, N[nid]['caja']):
                # un ramal sale de otro tramo de su grupo
                otros = [s for s in p.trazos if s['grupo'] == tr['grupo'] and s is not tr]
                if not any(pt in s['pts'] or any(segs_cruzan(pt, pt, a, b) for a, b in zip(s['pts'], s['pts'][1:]))
                           for s in otros):
                    falla('5 conexiones', '%s no arranca de %s ni de su grupo' % (tr['id'], nid))
            elif not en_borde(pt, N[nid]['caja']):
                falla('5 conexiones', '%s: el extremo %s no toca %s' % (tr['id'], lado, nid))
    for i, a in enumerate(p.trazos):
        for b in p.trazos[i + 1:]:
            if a['grupo'] == b['grupo']:
                continue
            for s in zip(a['pts'], a['pts'][1:]):
                for u in zip(b['pts'], b['pts'][1:]):
                    if segs_cruzan(s[0], s[1], u[0], u[1]):
                        falla('5 conexiones', '%s cruza %s' % (a['id'], b['id']))

    # 6. Contraste ---------------------------------------------------------
    for t in T:
        c = contraste(t['color'], t['fondo'])
        if c < 4.5:
            falla('6 contraste', '«%s»: %.2f:1' % (t['texto'][:40], c))
    for tr in p.trazos:
        (x0, y0), (x1, y1) = tr['pts'][0], tr['pts'][1]
        fondo = p.fondo_en((x0 + x1) / 2, (y0 + y1) / 2)
        c = contraste(tr['color'], fondo)
        if c < 3.0:
            falla('6 contraste', 'línea %s: %.2f:1' % (tr['id'], c))

    # 7. Letra mínima ------------------------------------------------------
    for t in T:
        if t['px'] < d['minimo']:
            falla('7 letra', '«%s» a %s px' % (t['texto'][:40], t['px']))

    # 8. Líneas sobre texto ------------------------------------------------
    for tr in p.trazos:
        pts = tr['pts']
        cajas_extra = []
        if tr['punta']:
            tri, _ = p.punta(tr)
            xs, ys = [a for a, _ in tri], [b for _, b in tri]
            cajas_extra.append((min(xs), min(ys), max(xs), max(ys)))
        for t in T:
            x0, y0, x1, y1 = t['caja']
            ch = (x0 + 1, y0 + 3, x1 - 1, y1 - 3)
            if any(seg_cruza(a, b, ch) for a, b in zip(pts, pts[1:])) or any(inter(c, ch) for c in cajas_extra):
                falla('8 líneas', '%s cruza «%s»' % (tr['id'], t['texto'][:40]))

    # 9. Los dos caminos ---------------------------------------------------
    K = {tr['id']: tr for tr in p.trazos}
    reg, barra = N.get('n26'), N.get('nbarra')
    if not reg or not barra:
        falla('9 caminos', 'faltan el registro o la barra')
    else:
        k1 = [tr for tr in p.trazos if tr['grupo'] == 'K1' and tr.get('hasta') == 'n26']
        if not k1 or abs(k1[0]['pts'][-1][0] - reg['caja'][0]) > TOL:
            falla('9 caminos', 'K1 no entra por el borde izquierdo del registro')
        k2 = [tr for tr in p.trazos if tr['grupo'] == 'K2']
        toca = any(abs(min(a[0], b[0]) - tr['ancho'] / 2 - barra['caja'][2]) <= TOL and abs(a[0] - b[0]) < 0.01 and
                   min(a[1], b[1]) < barra['caja'][3] and max(a[1], b[1]) > barra['caja'][1]
                   for tr in k2 for a, b in zip(tr['pts'], tr['pts'][1:]))
        if not toca:
            falla('9 caminos', 'K2 no toca la barra por su borde derecho')
        emb = [n for n in N.values() if n['forma'] == 'servicio' and 'Modelo de embeddings' in junto(n['id'])]
        brazos = [tr for tr in p.trazos if tr['clase'] == 'brazo']
        destinos = sorted(tr['hasta'] for tr in brazos)
        if len(emb) != 1 or len(brazos) != 2 or any(tr['desde'] != emb[0]['id'] for tr in brazos):
            falla('9 caminos', 'el modelo de embeddings no es uno con dos brazos')
        elif not (N[destinos[0]]['clase'] == 'indexar' and destinos[1] == 'n27') and \
                not (N[destinos[1]]['clase'] == 'indexar' and destinos[0] == 'n27'):
            falla('9 caminos', 'los brazos no llegan a un paso de Indexar y a la lista por coseno: %s' % destinos)
        ga, go = p.cajas.get('g-azul'), p.cajas.get('g-ocre')
        if not ga or not go:
            falla('9 caminos', 'faltan los glifos del encuentro')
        else:
            if abs((ga[1] + ga[3]) / 2 - (go[1] + go[3]) / 2) > TOL:
                falla('9 caminos', 'los glifos no están a igual altura')
            if not dentro(ga, reg['caja']) or not dentro(go, N['n27']['caja']):
                falla('9 caminos', 'los glifos no están en el registro y en la lista por coseno')
            if not (ga[2] <= barra['caja'][0] and barra['caja'][2] <= go[0]):
                falla('9 caminos', 'la barra no está entre los dos glifos')
            if not (barra['caja'][1] < (ga[1] + ga[3]) / 2 < barra['caja'][3]):
                falla('9 caminos', 'la barra no cubre la altura del encuentro')
        a27, a28 = N['n27']['caja'], N['n28']['caja']
        if abs((a27[2] - a27[0]) - (a28[2] - a28[0])) > TOL or abs((a27[3] - a27[1]) - (a28[3] - a28[1])) > TOL:
            falla('9 caminos', 'la lista por términos no mide lo que la de coseno')

    # 10. Δ5 ---------------------------------------------------------------
    fila1 = N.get('n19')
    almacen = ['Microsoft.Extensions.VectorData', 'VectorStore', 'CommunityToolkit.VectorData.InMemory',
               'CommunityToolkit.VectorData.PgVector', 'VectorStoreCollection<TKey, TRecord>', '[VectorStoreKey]',
               '[VectorStoreData]', '[VectorStoreVector(Dimensiones, …)]']
    for c in chips:
        if chip_texto(c) in almacen and fila1 and inter(c['caja'], fila1['caja'], -0.5):
            falla('10 Δ5', 'la placa %s toca la fila de la memoria' % chip_texto(c))
    if 'La tabla es la forma de los datos, no una base: los vectores pueden vivir en memoria' not in junto('n42'):
        falla('10 Δ5', 'falta el aviso de que la tabla no es una base')

    # 11. Sin cifras de calidad --------------------------------------------
    for t in T:
        s = t['texto']
        s2 = re.sub(r'[TU]-N\d+(?:\.\d+)*|qwen3-embedding:0\.6b|LG-06E? ' + re.escape(d['meta']['version']) +
                    r'|\d{4}-\d{2}-\d{2}', '', s)
        if '%' in s2 or re.search(r'\d[.,]\d', s2):
            falla('11 cifras', '«%s»' % s[:60])

    # 12. Reservas ---------------------------------------------------------
    for r in d.get('reservas', []):
        c = p.cajas[r['id']]
        if not any(dentro(c, z['rect']) for z in d['zonas']):
            falla('12 reserva', '%s fuera de toda zona' % r['id'])
        if any(inter(c, n['caja'], 0.5) for n in N.values()) or any(inter(c, t['caja']) for t in T):
            falla('12 reserva', '%s no está vacía' % r['id'])
        for tr in p.trazos:
            if any(seg_cruza(a, b, c) for a, b in zip(tr['pts'], tr['pts'][1:])):
                falla('12 reserva', '%s: la cruza %s' % (r['id'], tr['id']))
        if c[2] - c[0] < 100 or c[3] - c[1] < 100:
            falla('12 reserva', '%s mide menos de 100 px' % r['id'])

    # 13. El 60, los ecos y las siglas -------------------------------------
    for t in T:
        if re.search(r'\b60\b', t['texto']) and re.search(r'(?<![\w-])k(?![\w-])', t['texto']):
            falla('13 siglas', 'el 60 junto a «k»: «%s»' % t['texto'][:60])
    ecos = sorted(t['texto'] for t in fuera_leyenda if t['estilo'] == 'eco')
    if ecos != sorted(ECOS):
        falla('13 siglas', 'los ecos de SQL son %s' % ecos)
    ley = [t['texto'] for t in textos_de(LEYENDA)]
    for s in SIGLAS:
        if any(re.search(r'\b%s\b' % s, t['texto']) for t in fuera_leyenda) and \
                not any(l.startswith(s + ' = ') for l in ley):
            falla('13 siglas', 'la sigla %s no está en la lista' % s)
    if not any('k = los k primeros' in l for l in ley):
        falla('13 siglas', 'falta «k = los k primeros» en la lista')

    # 14. Privado ----------------------------------------------------------
    if not PROHIBIDO:
        falla('14 privado', 'LG06E_PRIVADOS vacía: sin la lista de términos el control no corrió')
    for t in T:
        s = t['texto']
        for pat in PATRONES:
            if re.search(pat, s) and s != URL_CITA:
                falla('14 privado', 'patrón %s en «%s»' % (pat, s[:60]))
        if INTERNO.search(s):
            falla('14 privado', 'palabra de trabajo interno en «%s»' % s[:60])
        for w in PROHIBIDO:
            if w in s.lower():
                falla('14 privado', 'término privado en «%s»' % s[:60])
    if [t['texto'] for t in T].count(URL_CITA) != 1:
        falla('14 privado', 'la única URL es la de la cita, una vez')

    # 15. Publicable -------------------------------------------------------
    gen = open(os.path.join(AQUI, 'lg06e.py'), encoding='utf-8').read()
    pub = json.dumps(sin_fuentes(d), ensure_ascii=False)
    for nombre, texto in (('generador', gen), ('definición', pub)):
        m = INTERNO.search(texto)
        if m:
            falla('15 publicable', '%s: «%s»' % (nombre, m.group(0)))
        for pat in PATRONES[:2]:
            if re.search(pat, texto):
                falla('15 publicable', '%s: patrón %s' % (nombre, pat))
        for w in PROHIBIDO:
            if w in texto.lower():
                falla('15 publicable', '%s: término privado' % nombre)
    if gen.count('RAIZ = os.path.dirname(AQUI)') != 1:
        falla('15 publicable', 'el generador no define RAIZ como las demás láminas')
    if re.search(r'https?://', pub.replace(URL_CITA, '')):
        falla('15 publicable', 'la definición trae una URL fuera de «fuentes» que no es la de la cita')

    # 16. Rótulo -----------------------------------------------------------
    m = d['meta']
    rot = '%s %s · póster · A2 apaisado · %s · datos ILUSTRATIVOS, sin cifras de calidad' % (
        m['id'], m['version'], m['fecha'])
    if rot not in [t['texto'] for t in T]:
        falla('16 rótulo', 'el rótulo no dice «%s»' % rot)

    # 17. Tabla de anchos --------------------------------------------------
    for t in T:
        f = lg06e.fuera_de_tabla(t['texto'])
        if f:
            falla('17 anchos', '«%s» tiene caracteres fuera de la tabla: %s' % (t['texto'][:40], f))

    # 18. Marcas -----------------------------------------------------------
    for q in ilus:
        if not any(t['texto'].endswith('ILUSTRATIVO') and dentro(t['caja'], q['caja']) for t in T):
            falla('18 marcas', 'una etiqueta amarilla de %s sin ILUSTRATIVO' % q['dueno'])
    for nid in N:
        if 'Voyage AI' in junto(nid) and not any(q['t'] == 'rayado' and q['dueno'] == nid for q in formas):
            falla('18 marcas', 'Voyage AI sin sello SIN VERIFICAR en %s' % nid)
    for nid in N:
        if 'Ollama' in junto(nid) and not any(q['t'] == 'sello' and q['dueno'] == nid for q in formas):
            falla('18 marcas', 'lo que corre sin sello lleno en %s' % nid)

    # 19. Gris medido en el PNG --------------------------------------------
    dif = abs(gris(p.color('indexar')) - gris(p.color('preguntar')))
    if not d['trazos']['preguntar'].get('dash'):
        falla('19 gris', 'el camino de Preguntar no tiene segundo canal (rayas)')
    medido = None
    if os.path.exists(png):
        try:
            from PIL import Image
            Image.MAX_IMAGE_PIXELS = None
            im = Image.open(png).convert('L')
            esc = im.size[0] / p.W
            muestras = {}
            for clase, tid in (('indexar', 'K1c'), ('preguntar', 'K2a')):
                tr = K[tid]
                (ax, ay), (bx, by) = tr['pts'][-2], tr['pts'][-1]
                vals = []
                for i in range(1, 40):
                    x = ax + (bx - ax) * i / 40
                    y = ay + (by - ay) * i / 40
                    vals.append(im.getpixel((int(x * esc), int(y * esc))))
                muestras[clase] = min(vals)   # el tramo pintado (las rayas dejan huecos)
            medido = abs(muestras['indexar'] - muestras['preguntar'])
            if medido < 40:
                falla('19 gris', 'azul %d y ocre %d en el PNG: %d niveles' % (
                    muestras['indexar'], muestras['preguntar'], medido))
        except ImportError:
            pass
    if dif < 40:
        falla('19 gris', 'azul y ocre a %d niveles de gris' % dif)

    # 20. El encuentro, dibujado -------------------------------------------
    enc = [tr for tr in p.trazos if tr.get('desde') == 'n26' and tr.get('hasta') == 'n27']
    ga, go = p.cajas.get('g-azul'), p.cajas.get('g-ocre')
    if len(enc) != 1 or not ga or not go or not reg or not barra:
        falla('20 encuentro', 'no hay un trazo del registro al glifo de la lista por coseno')
    else:
        tr = enc[0]
        (ax, ay), (bx, by) = tr['pts'][0], tr['pts'][-1]
        cyg = (ga[1] + ga[3]) / 2
        if tr['color'] != p.color('preguntar'):
            falla('20 encuentro', 'el trazo del encuentro no es ocre')
        if not tr.get('encima'):
            falla('20 encuentro', 'el trazo del encuentro queda debajo de la tabla y de la barra')
        if len(tr['pts']) != 2 or abs(ay - cyg) > TOL or abs(by - cyg) > TOL:
            falla('20 encuentro', 'el trazo no corre a la altura de los glifos')
        if not (ga[2] - TOL <= ax < reg['caja'][2] and abs(bx - go[0]) <= 2):
            falla('20 encuentro', 'el trazo no sale de la fila del glifo azul ni llega al glifo ocre')
        if not (ax < barra['caja'][0] and bx > barra['caja'][2]):
            falla('20 encuentro', 'el trazo no cruza la barra')
        rot = [t for t in T if t['texto'].startswith('aquí se encuentran')]
        if not any(t['dueno'] == 'n26' and t['caja'][1] < cyg < t['caja'][3] and t['caja'][2] <= ax + TOL
                   for t in rot):
            falla('20 encuentro', '«aquí se encuentran» no está en la fila del glifo azul, antes del trazo')
        if any(N[t['dueno']].get('clase') == 'preguntar' for t in rot):
            falla('20 encuentro', '«aquí se encuentran» está en una caja de Preguntar')
    if not any(q['t'] == 'muestra' and q.get('clase') == 'barra' and q['dueno'] == LEYENDA for q in formas) or \
            '= el permiso, un paso' not in junto(LEYENDA):
        falla('20 encuentro', 'la leyenda no dice qué es la barra')

    # 21. HybridSearchAsync, aparte ---------------------------------------
    if hib:
        dn = hib[0]['dueno']
        if N[dn]['forma'] in ('op', 'op-fino', 'panel') or FORMULA in junto(dn):
            falla('21 conector', 'HybridSearchAsync está en la caja %s (un paso o el panel de la fórmula)' % dn)
        if not any(tr.get('desde') == 'n31' and tr.get('hasta') == dn for tr in p.trazos):
            falla('21 conector', 'la nota de HybridSearchAsync no está unida a «fusión por puesto»')
    if any(c.get('clase') == 'trazos' for c in chips) and 'a trazos' not in junto(LEYENDA):
        falla('21 conector', 'hay una placa a trazos sin su entrada en la leyenda')

    # 22. Vocabulario --------------------------------------------------------
    if re.search(r'\bbrazos?\b', todo, re.I):
        falla('22 vocabulario', '«brazo» en el dibujo: no es del capítulo')
    if junto('n9') != REGLAS[0]:
        falla('22 vocabulario', 'el rótulo de los brazos es «%s», no la R1 literal' % junto('n9'))
    pest = junto('n26p')
    if 'almacén' in pest and 'si es un almacén' not in pest:
        falla('22 vocabulario', 'la pestaña del registro da el almacén por hecho: «%s»' % pest)

    # 23. Sin estado -------------------------------------------------------
    if 'estado' in m:
        falla('23 sin estado', 'la definición trae «estado» en «meta»: «%s»' % m['estado'])
    for t in T:
        for e in ESTADOS:
            if e in t['texto'].lower():
                falla('23 sin estado', 'un renglón dibujado dice «%s»: «%s»' % (e, t['texto'][:80]))
    svg = os.path.join(lg06e.RAIZ, 'LG-06E.svg')
    if os.path.exists(svg):
        sv = open(svg, encoding='utf-8').read().lower()
        for e in ESTADOS:
            if e in sv:
                falla('23 sin estado', 'LG-06E.svg dice «%s»' % e)

    controles = 23
    if rojos:
        vistos = sorted({c for c, _ in rojos}, key=lambda c: int(c.split()[0]))
        print('ROJO · %d fallas en %d de %d controles: %s' % (len(rojos), len(vistos), controles, ', '.join(vistos)))
        for c, m in rojos[:60]:
            print('  %s · %s' % (c, m))
        return 1
    print('VERDE · %d controles · %d nodos · %d renglones · %d trazos · %d placas · gris %d (calculado)%s' % (
        controles, len(N), len(T), len(p.trazos), len(chips), dif,
        (' · %d (medido en el PNG)' % medido) if medido is not None else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
