#!/usr/bin/env python3
"""LG-01 2.1 · verificador de la pizarra.

Usa la misma maquetación que el compositor (lg01.py) y comprueba:

 1. Cobertura: cada capítulo de la §2 del trazado es un paso, en el mismo orden, con la
    misma unidad, y cada id de unidad y de tema de la §2 está en la definición, en su
    paso. Si falta uno, o sobra, rojo.
 2. Molde del mapa-simple: cada paso tiene «Paso n:», pregunta, artefacto en caja gris
    monoespaciada con al menos un renglón, y ejemplo marcado ILUSTRATIVO o con su fuente.
 3. Texto dentro de su caja: cada renglón cabe en el ancho que se le dio.
 4. Superposiciones: ningún renglón pisa a otro.
 5. Conexiones: la espina une cada artefacto con el siguiente y las vueltas apuntan a
    pasos que existen; sus extremos tocan las cajas.
 6. Ninguna línea cruza un renglón.
 7. Ningún texto bajo 22 px (el cuerpo de la pantalla, carta 018 §1).
 8. Contraste WCAG >= 4,5:1 de cada texto contra su fondo.
 9. Estilo: sólo DejaVu Sans y DejaVu Sans Mono; los artefactos, en monoespaciado.
10. Rótulo exacto de la carta 018 §3.
11. Nada privado: direcciones IP, rutas de máquina, URL, «de la casa», siglas de
    conocimientos privados (KB-…) y los términos de la variable LG01_PRIVADOS,
    separados por comas (la lista no se escribe acá porque irá a un repositorio público).
    Si la variable está vacía, el control da rojo: sin términos no hay control.
12. El stack contra el código (2.1, fase 1325): las flechas de dependencia que se
    dibujan son, una por una, las referencias de proyecto (<ProjectReference>) de los
    seis proyectos del primer y del último paso de la cadena (EJ-N1.11 y EJ-N3.16);
    ni una de más, ni una de menos. Si los dos pasos no coinciden, rojo.
13. Sin el trazado (D37, como el control 12 de la LG-05): ni los valores de la definición
    ni el SVG citan el trazado; citan la guía o el complemento publicado.

Sale con 1 si algo falla. Uso: python3 Generadores/verificar_lg01.py [definición]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lg01  # noqa: E402

RAIZ_WS = '/vm_ext/workspaces/workspace-dev'
ROTULO = 'LG-01 2.2.4 · pizarra · 2026-12-21'
TOL = 0.5
EJ_CLEAN = os.path.join(RAIZ_WS, 'GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio',
                        'Ejemplos/01-Clean')
CADENA = ['EJ-N1.11-Esqueleto', 'EJ-N3.16-DTO-Y-Mapeo']
CAPAS = ('Domain', 'Application', 'Infrastructure', 'Contracts', 'WebAPI', 'Panel')


def citas_del_trazado(texto):
    """Las citas al trazado (documento interno que el lector no tiene). Una ruta a Trazado.md
    es metadato de la bitácora, que el armado poda; «trazada» (al código) no es cita."""
    return re.findall(r'(?i)[^"\n]{0,40}\btrazado\b[^"\n]{0,40}', texto.replace('Trazado.md', ''))


def valores(o):
    """Los valores de texto de la definición, no las claves (la clave «trazado» es metadato)."""
    if isinstance(o, dict):
        return [v for x in o.values() for v in valores(x)]
    if isinstance(o, list):
        return [v for x in o for v in valores(x)]
    return [o] if isinstance(o, str) else []


def referencias_del_codigo(carpeta):
    """Las <ProjectReference> entre las seis capas de un paso de la cadena: {(de, a)}."""
    refs = set()
    src = os.path.join(EJ_CLEAN, carpeta, 'src')
    for proy in sorted(os.listdir(src)):
        de = proy.rsplit('.', 1)[-1]
        csproj = os.path.join(src, proy, proy + '.csproj')
        if de not in CAPAS or not os.path.exists(csproj):
            continue
        for m in re.finditer(r'<ProjectReference\s+Include="([^"]+)"', open(csproj, encoding='utf-8').read()):
            a = os.path.basename(m.group(1).replace('\\', '/')).rsplit('.', 2)[-2]
            if a in CAPAS:
                refs.add((de, a))
    return refs


def sumar_temario(caps, ruta_art):
    """Suma a cada capítulo los temas de su unidad que el temario tiene y el trazado no: las
    filas «| T-Nx.y.z …» de la tabla de temas. El primer capítulo de la unidad los recibe."""
    ids = re.findall(r'^\| (T-N\d+\.\d+\.\d+) ', open(ruta_art, encoding='utf-8').read(), re.M)
    vistos = set(t for _, _, ts in caps for t in ts)
    salida, hechas = [], set()
    for n, u, temas in caps:
        temas = list(temas)
        if u not in hechas:
            hechas.add(u)
            temas += [t for t in ids if 'U-' + t[2:].rsplit('.', 1)[0] == u and t not in vistos]
        salida.append((n, u, temas))
    return salida


def capitulos_del_trazado(ruta):
    """Lee la §2 del trazado: lista de (n, unidad, [temas])."""
    with open(ruta, encoding='utf-8') as f:
        lineas = f.read().split('\n')
    dentro, caps = False, []
    for l in lineas:
        if l.startswith('## 2.'):
            dentro = True
            continue
        if dentro and l.startswith('## '):
            break
        if not dentro:
            continue
        m = re.match(r'^(\d+)\. \*\*(U-N\d+\.\d+) ', l)
        if m:
            caps.append((int(m.group(1)), m.group(2), []))
            continue
        m = re.match(r'^\s+- (T-N\d+\.\d+\.\d+) ', l)
        if m and caps:
            caps[-1][2].append(m.group(1))
    return caps


def luminancia(hexa):
    hexa = hexa.lstrip('#')
    r, g, b = (int(hexa[i:i + 2], 16) / 255.0 for i in (0, 2, 4))

    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def caja_txt(t):
    return (t['x'], t['y'], t['x'] + t['w'], t['y'] + t['h'])


def se_pisan(a, b):
    return a[0] < b[2] - TOL and b[0] < a[2] - TOL and a[1] < b[3] - TOL and b[1] < a[3] - TOL


def segmento_cruza(p, q, r):
    """¿El segmento horizontal o vertical p-q entra en el rectángulo r?"""
    (x1, y1), (x2, y2) = p, q
    x0, y0, x3, y3 = r
    if abs(x1 - x2) < 1e-6:
        return x0 < x1 < x3 and min(y1, y2) < y3 and max(y1, y2) > y0
    if abs(y1 - y2) < 1e-6:
        return y0 < y1 < y3 and min(x1, x2) < x3 and max(x1, x2) > x0
    return False


def main():
    fallas = []
    ruta_def = sys.argv[1] if len(sys.argv) > 1 else lg01.DEF
    pz = lg01.maquetar(ruta_def)
    d = pz.d

    # 1. Cobertura
    caps = capitulos_del_trazado(os.path.join(RAIZ_WS, d['fuentes']['trazado']))
    pasos = [p for b in d['bandas'] for p in b['pasos']]
    if len(caps) != 41:
        fallas.append('cobertura: el trazado dio %d capítulos, se esperaban 41' % len(caps))
    if len(pasos) != len(caps):
        fallas.append('cobertura: %d pasos frente a %d capítulos' % (len(pasos), len(caps)))
    # Desde la 2.2.3 la cobertura es el trazado más los temas que el temario suma a sus unidades
    # después del trazado (2.4: T-N4.1.3, complementario, en U-N4.1).
    ruta_art = sys.argv[2] if len(sys.argv) > 2 else os.path.join(RAIZ_WS, d['fuentes']['art'])
    caps = sumar_temario(caps, ruta_art)
    for (n, u, temas), p in zip(caps, pasos):
        if p['n'] != n or p['u'] != u:
            fallas.append('cobertura: capítulo %d es %s y el paso dice %d %s' % (n, u, p['n'], p['u']))
        ids = [t[0] for t in p['temas']]
        if ids != temas:
            fallas.append('cobertura: paso %d (%s) tiene %s y el trazado %s' % (n, u, ids, temas))
    u_traz = sorted(set(u for _, u, _ in caps))
    t_traz = [t for _, _, ts in caps for t in ts]
    presentes = set(pz.ids_presentes)
    faltan = [i for i in u_traz + t_traz if i not in presentes]
    if faltan:
        fallas.append('cobertura: faltan %s' % faltan)
    # 129 temas desde la 2.2.4 (128 de la 2.2.3 más T-N1.7.4 del temario 2.5, en el paso 12)
    if len(u_traz) != 37 or len(t_traz) != 129 or len(set(t_traz)) != 129:
        fallas.append('cobertura: trazado y temario dieron %d unidades y %d temas (se esperan 37 y 129)' % (len(u_traz), len(t_traz)))
    cobertura = (len(u_traz), len(t_traz))
    # Lo que dice cada banda («· N pasos · N unidades · N temas») tiene que coincidir con sus pasos,
    # y la suma de las bandas con la cabecera.
    import re
    suma = 0
    for b in d['bandas']:
        m = re.search(r'(\d+) pasos · (\d+) unidades · (\d+) temas', b.get('sub', ''))
        reales = (len(b['pasos']), len(set(p['u'] for p in b['pasos'])), sum(len(p['temas']) for p in b['pasos']))
        if not m or tuple(int(x) for x in m.groups()) != reales:
            fallas.append('bandas: %s dice «%s» y tiene %d pasos, %d unidades y %d temas' % ((b.get('id'), b.get('sub')) + reales))
        suma += reales[2]
    m = re.search(r'(\d+) temas', d.get('cabecera', {}).get('cuentas', ''))
    if not m or int(m.group(1)) != suma:
        fallas.append('bandas: suman %d temas y la cabecera dice %s' % (suma, m.group(1) if m else '?'))

    # 2. Molde
    por_id = {t['id']: t for t in pz.textos}
    for p in pasos:
        n = p['n']
        if not por_id.get('P%d.paso.0' % n, {}).get('txt', '').startswith('Paso %d:' % n):
            fallas.append('molde: paso %d sin «Paso %d:»' % (n, n))
        if not p.get('preg', '').startswith('¿') and 'Dentro de' not in p.get('preg', ''):
            fallas.append('molde: paso %d sin pregunta' % n)
        if not p['art'].get('l'):
            fallas.append('molde: paso %d sin artefacto' % n)
        if not any(r['id'] == 'P%d.art' % n and r['fill'] == d['colores']['caja'] for r in pz.rects):
            fallas.append('molde: paso %d sin caja gris' % n)
        e = p.get('ejemplo', {})
        if not e.get('t') or not (e.get('ilus') or e.get('fuente')):
            fallas.append('molde: paso %d sin ejemplo marcado (ILUSTRATIVO o fuente)' % n)
    if not any(v['palabra'] == 'se realimenta' for v in d['vueltas']):
        fallas.append('molde: ninguna vuelta «se realimenta»')

    # 3. Texto dentro de su caja
    for t in pz.textos:
        if t['w'] > t['ancho_max'] + TOL:
            fallas.append('texto: «%s» (%s) mide %.0f y su ancho es %.0f' % (t['txt'], t['id'], t['w'], t['ancho_max']))
    for r in pz.rects:
        for t in pz.textos:
            if t['id'].startswith(r['id'] + '.') and r['rol'] in ('artefacto', 'nota', 'rama', 'remision', 'capa', 'banquina', 'rotulo'):
                c = caja_txt(t)
                if c[0] < r['x0'] - TOL or c[2] > r['x1'] + TOL or c[1] < r['y0'] - TOL or c[3] > r['y1'] + TOL:
                    fallas.append('texto: %s se sale de %s' % (t['id'], r['id']))

    # 4. Superposiciones entre renglones
    cajas = sorted((caja_txt(t), t['id']) for t in pz.textos)
    cajas.sort(key=lambda c: c[0][1])
    for i, (a, ida) in enumerate(cajas):
        for b, idb in cajas[i + 1:]:
            if b[1] >= a[3]:
                break
            if se_pisan(a, b):
                fallas.append('superposición: %s y %s' % (ida, idb))

    # 5. Conexiones
    ns = sorted(pz.pasos)
    for a, b in zip(ns, ns[1:]):
        l = [x for x in pz.lineas if x['id'] == 'S%d-%d' % (a, b)]
        if not l:
            fallas.append('conexión: falta la espina %d → %d' % (a, b))
            continue
        (x1, y1), (x2, y2) = l[0]['pts']
        if abs(y1 - pz.pasos[a]['art'][3]) > 1 or abs(y2 - pz.pasos[b]['art'][1]) > 1:
            fallas.append('conexión: la espina %d → %d no toca sus cajas' % (a, b))
    for v in d['vueltas']:
        if v['desde'] not in pz.pasos or v['hasta'] not in pz.pasos:
            fallas.append('conexión: la vuelta %s apunta a un paso que no existe' % v['id'])
            continue
        l = [x for x in pz.lineas if x['id'] == v['id']][0]
        ini, fin = l['pts'][0], l['pts'][-1]
        ra, rb = pz.pasos[v['desde']]['art'], pz.pasos[v['hasta']]['art']
        if ini[0] not in (ra[0], ra[2]) or not ra[1] <= ini[1] <= ra[3]:
            fallas.append('conexión: la vuelta %s no sale de su caja' % v['id'])
        if fin[0] not in (rb[0], rb[2]) or not rb[1] <= fin[1] <= rb[3]:
            fallas.append('conexión: la vuelta %s no llega a su caja' % v['id'])

    # 6. Ninguna línea cruza un renglón
    for l in pz.lineas:
        for p, q in zip(l['pts'], l['pts'][1:]):
            for t in pz.textos:
                if segmento_cruza(p, q, caja_txt(t)):
                    fallas.append('línea: %s cruza «%s» (%s)' % (l['id'], t['txt'], t['id']))

    # 7. Tamaño mínimo
    for t in pz.textos:
        if t['px'] < 22:
            fallas.append('tamaño: %s a %d px' % (t['id'], t['px']))

    # 8. Contraste
    for t in pz.textos:
        c = contraste(t['color'], t['fondo'])
        if c < 4.5:
            fallas.append('contraste: %s %.2f:1' % (t['id'], c))

    # 9. Estilo
    for t in pz.textos:
        if t['fam'] not in ('sans', 'mono'):
            fallas.append('estilo: %s en %s' % (t['id'], t['fam']))
        if re.match(r'P\d+\.art\.(t|l\d+)\.', t['id']) and t['fam'] != 'mono':
            fallas.append('estilo: el artefacto %s no es monoespaciado' % t['id'])

    # 10. Rótulo
    if d['rotulo'] != ROTULO or not any(t['txt'] == ROTULO for t in pz.textos):
        fallas.append('rótulo: no dice «%s»' % ROTULO)

    # 11. Nada privado
    privados = [x.strip().lower() for x in os.environ.get('LG01_PRIVADOS', '').split(',') if x.strip()]
    if not privados:
        fallas.append('privado: LG01_PRIVADOS está vacía; el control 11 no puede correr sin sus términos')
    for t in pz.textos:
        s = t['txt']
        if re.search(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', s):
            fallas.append('privado: dirección IP en %s' % t['id'])
        if re.search(r'(/vm|/home|/mnt|~/|[A-Za-z]:\\)', s) or re.search(r'https?://', s):
            fallas.append('privado: ruta o URL en %s' % t['id'])
        if 'de la casa' in s.lower() or re.search(r'\bKB-[A-Z]', s):
            fallas.append('privado: %s nombra algo privado' % t['id'])
        for p in privados:
            if p in s.lower():
                fallas.append('privado: «%s» en %s' % (p, t['id']))

    # 12. El stack contra el código
    codigo = [referencias_del_codigo(c) for c in CADENA]
    if any(not r for r in codigo):
        fallas.append('stack: no se leyeron referencias en %s' % ', '.join(c for c, r in zip(CADENA, codigo) if not r))
    elif codigo[0] != codigo[1]:
        fallas.append('stack: EJ-N1.11 y EJ-N3.16 no tienen las mismas referencias')
    else:
        dibujadas = set(pz.dependencias)
        for de, a in sorted(codigo[0] - dibujadas):
            fallas.append('stack: falta la flecha %s → %s, que el código tiene' % (de, a))
        for de, a in sorted(dibujadas - codigo[0]):
            fallas.append('stack: la flecha %s → %s no está en el código' % (de, a))

    # 13. Sin el trazado
    citas = citas_del_trazado('\n'.join(valores(d)))
    svg = ruta_def.replace('.def.json', '.svg')
    if os.path.isfile(svg):
        citas += citas_del_trazado(open(svg, encoding='utf-8').read())
    for c in citas:
        fallas.append('sin trazado: cita el trazado: «%s»' % c.strip())

    print('LG-01 %s · %d pasos · %d unidades y %d temas del trazado · %d renglones · %d cajas · %d trazos · alto %d px' % (
        d.get('version', '?'), len(pasos), cobertura[0], cobertura[1], len(pz.textos), len(pz.rects), len(pz.lineas), pz.alto))
    print('privados por variable: %d términos' % len(privados))
    if fallas:
        print('ROJO: %d fallas' % len(fallas))
        for f in fallas[:80]:
            print(' -', f)
        sys.exit(1)
    print('VERDE: los trece controles · referencias del código: %d' % len(codigo[0]))


if __name__ == '__main__':
    main()
