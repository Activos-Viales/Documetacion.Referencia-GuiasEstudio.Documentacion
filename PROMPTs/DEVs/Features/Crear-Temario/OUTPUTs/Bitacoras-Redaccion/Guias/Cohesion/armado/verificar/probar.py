#!/usr/bin/env python3
"""Prueba aislada de V1 a V9 antes de correrlos sobre RG/ (carta 037 §3.7; R4).

Uso: python3 probar.py DIR_TEMPORAL
Arma en DIR_TEMPORAL (fuera de RG/ y de BR/):
- base/: copia de RG/ sin Ejemplos/, Integracion/ ni .git (138 MB);
- mini-git/: clon local de RG/ (`git clone --shared --no-checkout`, sólo lectura del original) con
  una carpeta de ejemplo, para V5;
- limpia/: tres archivos sin nada que objetar, para ver que V1 a V4 pueden dar verde.
Por control, cuatro corridas: la limpia (si aplica: verde), la base, la plantada (rojo, con más
hallazgos que la base y con el hallazgo plantado encontrado por archivo y renglón) y la de la
lista vacía (--vacia: rojo). V9 además sin Preguntas-De-Consulta.md: BLOQUEO.
Cada falla se planta y se deshace sobre la copia; RG/ no se toca.
"""
import json
import os
import random
import re
import shutil
import string
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from comun_v import DESPACHO, RG, leer  # noqa: E402

TMP = os.path.abspath(sys.argv[1])
BASE = os.path.join(TMP, 'base')
MINI = os.path.join(TMP, 'mini-git')
LIMPIA = os.path.join(TMP, 'limpia')
OUT = os.path.join(TMP, 'salidas')


def correr(control, raiz, *extra):
    sal = os.path.join(OUT, '%s-%s%s.json' % (control, os.path.basename(raiz), ''.join(extra).replace('-', '')))
    script = [f for f in os.listdir(AQUI) if f.startswith(control + '_') and f.endswith('.py')][0]
    r = subprocess.run([sys.executable, os.path.join(AQUI, script), '--raiz', raiz, '--salida', sal] + list(extra),
                       capture_output=True, text=True)
    d = json.load(open(sal, encoding='utf-8')) if os.path.isfile(sal) else {}
    return r.returncode, d, (r.stdout + r.stderr).strip()[-300:]


def n_hall(c, d):
    k = {'V1': ['hallazgos'], 'V2': ['hallazgos', 'repos_sin_respaldo'], 'V3': ['hallazgos'],
         'V4': ['rotos', 'repetidas', 'repetidas_entre_documentos'], 'V5': ['rojos'],
         'V6': ['huecos', 'sobrantes', 'solapamientos', 'k_sin_seccion'], 'V7': ['rojos'], 'V8': ['rojos'],
         'V9': ['rojos']}[c]
    return sum(len(d.get(x, [])) for x in k)


class Plantar:
    """Agrega o reemplaza texto en un archivo de la copia y lo deshace al salir."""

    def __init__(self, raiz, rel, agregar=None, reemplazos=(), borrar=False):
        self.p = os.path.join(raiz, rel)
        self.agregar, self.reemplazos, self.borrar = agregar, reemplazos, borrar

    def __enter__(self):
        self.orig = open(self.p, encoding='utf-8').read() if os.path.isfile(self.p) else None
        if self.borrar:
            os.rename(self.p, self.p + '.quitado')
            return 0
        t = self.orig or ''
        for a, b in self.reemplazos:
            assert a in t, 'no está lo que se reemplaza en %s: %r' % (self.p, a[:60])
            t = t.replace(a, b, 1)
        linea = None
        if self.agregar is not None:
            if not t.endswith('\n'):
                t += '\n'
            linea = t.count('\n') + 1
            t += self.agregar + '\n'
        os.makedirs(os.path.dirname(self.p), exist_ok=True)
        open(self.p, 'w', encoding='utf-8').write(t)
        return linea

    def __exit__(self, *a):
        if self.borrar:
            os.rename(self.p + '.quitado', self.p)
        elif self.orig is None:
            os.remove(self.p)
        else:
            open(self.p, 'w', encoding='utf-8').write(self.orig)


def literal_de(clase):
    """Un término de la clase de la lista V2, leído del despacho al correr (no se copia aquí)."""
    bloque = leer(DESPACHO).split('<!-- V2-INICIO -->', 1)[1].split('<!-- V2-FIN -->', 1)[0]
    for ln in bloque.splitlines():
        if ln.startswith(clase + ':'):
            alt = ln.split(':', 1)[1].strip().split('|')[0]
            return alt.replace('\\b', '').replace('\\.', '.')
    raise SystemExit('sin la clase %s en la lista' % clase)


def preparar():
    os.makedirs(OUT, exist_ok=True)
    if not os.path.isdir(BASE):
        subprocess.run(['rsync', '-a', '--exclude=.git', '--exclude=/Ejemplos', '--exclude=/Integracion', RG + '/', BASE + '/'],
                       check=True)
    # D11: la excepción por copia lee el archivo de RG/Ejemplos que la guía 4 reproduce; la base no
    # trae Ejemplos/, así que se suma sólo esa carpeta (un Skill, tres archivos)
    skill = 'Ejemplos/04-Agentes/06-Agent-Skills/registrar-bacheo/'
    if not os.path.isdir(os.path.join(BASE, skill)):
        os.makedirs(os.path.join(BASE, skill), exist_ok=True)
        subprocess.run(['rsync', '-a', os.path.join(RG, skill), os.path.join(BASE, skill)], check=True)
    if not os.path.isdir(MINI):
        subprocess.run(['git', 'clone', '-q', '--shared', '--no-checkout', RG, MINI], check=True)
        subprocess.run(['git', '-C', MINI, 'sparse-checkout', 'set', '--no-cone', '/README.md',
                        '/Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/'], check=True)
        # la rama de trabajo de RG/ (la que tiene los commits de los ejemplos)
        rama = subprocess.run(['git', '-C', RG, 'rev-parse', '--abbrev-ref', 'HEAD'], capture_output=True,
                              text=True).stdout.strip()
        subprocess.run(['git', '-C', MINI, 'checkout', '-q', 'origin/' + rama], check=True)
    os.makedirs(LIMPIA, exist_ok=True)
    open(os.path.join(LIMPIA, 'README.md'), 'w').write(
        '# Prueba limpia\n\n<a id="a-uno"></a>\n## Uno\n\nVer [el otro](otro.md#b-uno) y ![una imagen](img.png).\n')
    open(os.path.join(LIMPIA, 'otro.md'), 'w').write('<a id="b-uno"></a>\n## Otro\n\nTexto sin nada que objetar.\n')
    open(os.path.join(LIMPIA, 'img.png'), 'wb').write(b'\x89PNG\r\n')


def encontrado(d, rel, linea=None):
    txt = json.dumps(d, ensure_ascii=False)
    return rel in txt and (linea is None or ('"L": %d' % linea) in txt or ('L%d' % linea) in txt)


def main():
    preparar()
    rnd = random.Random(1163)
    res = {}
    git_ult = subprocess.run(['git', '-C', RG, 'log', '--format=%h', '-3', '--',
                              'Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion'], capture_output=True, text=True
                             ).stdout.split()
    ej = 'Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/'
    host, repo = literal_de('host'), literal_de('repositorio u organización privada')
    token = 'ghp_' + ''.join(rnd.choice(string.ascii_letters + string.digits) for _ in range(36))
    clave = ''.join(rnd.choice(string.ascii_letters + string.digits + '!#%') for _ in range(24))
    plantas = {
        'V1': [('Guias/02-Pruebas/Pruebas.md',
                dict(agregar='Lo dice `PC:L123` (carta 019 §5), según la presidencia y quien pidió.'))],
        'V2': [('Guias/04-Agentes/Agentes.md',
                dict(agregar='Corre en %s; ver https://github.com/%s/x y https://github.com/ejemplo-inexistente-1163/no-existe.'
                     % (host, repo)))],
        'V3': [('Guias/06-Capa-IA/Capa-IA.md',
                dict(agregar='token: %s · https://usuaria:secreta@ejemplo.com.ar/repo · password = "%s" · persona@gmail.com'
                     % (token, clave)))],
        'V4': [('Guias/02-Pruebas/Pruebas.md',
                dict(agregar='[roto](no-existe.md) [sin ancla](Pruebas.md#no-hay-tal) ![sin imagen](falta.png) '
                             '<a id="t-n5-1-1"></a>'))],
        'V6': [('Guias/02-Pruebas/Pruebas.md',
                dict(reemplazos=[('<a id="t-n5-1-2"></a>', '<a id="t-n5-1-9"></a>')]))],
        'V7': [('Guias/02-Pruebas/Pruebas.md', None)],  # se arma abajo: recorta U-N5.3
        'V8': [('README.md', dict(reemplazos=[('| RL-6 |', '| RL-X |'), ('#u-n12-1)', '#u-n12-no-existe)')],
                                  agregar='```text\n'))],  # el árbol: se arma abajo
        'V9': [('02-Mapa-Conceptual/Preguntas-De-Consulta.md',
                dict(reemplazos=[('#t-n1-5-2)', '#t-n1-5-no-existe)'), ('### CON-7', '### Ex-7'),
                                 ('| CON-7 |', '| Ex-7 |')]))],
    }
    # V7: quita la mitad de la primera sección de U-N5.3 en la copia (texto visible perdido)
    p = os.path.join(BASE, 'Guias/02-Pruebas/Pruebas.md')
    t = leer(p)
    i = t.index('<a id="t-n5-3-1"></a>')
    j = t.index('<a id="', i + 10)
    trozo = t[i + 30:i + 30 + (j - i) // 2]
    plantas['V7'] = [('Guias/02-Pruebas/Pruebas.md', dict(reemplazos=[(trozo, '')]))]
    # V8: el árbol nombra una carpeta que no existe
    rd = leer(os.path.join(BASE, 'README.md'))
    plantas['V8'][0][1]['agregar'] = None
    plantas['V8'][0][1]['reemplazos'].append(('├── Anexos/', '├── Carpeta-Que-No-Existe/\n├── Anexos/'))
    assert '├── Anexos/' in rd
    for c in ['V1', 'V2', 'V3', 'V4', 'V6', 'V7', 'V8', 'V9']:
        fila = {}
        if c in ('V1', 'V2', 'V3', 'V4'):
            fila['limpia'] = correr(c, LIMPIA)[0]
        e0, d0, _ = correr(c, BASE)
        fila['base'] = {'salida': e0, 'hallazgos': n_hall(c, d0)}
        rel, kw = plantas[c][0]
        with Plantar(BASE, rel, **kw) as ln:
            e1, d1, txt = correr(c, BASE)
        fila['plantada'] = {'archivo': rel, 'renglon': ln, 'salida': e1, 'hallazgos': n_hall(c, d1),
                            'encontrada': encontrado(d1, rel.split('/')[-1] if c != 'V6' else 't-n5-1-9', ln)
                            if c not in ('V6', 'V7', 'V8', 'V9') else None}
        if c == 'V6':
            fila['plantada']['encontrada'] = encontrado(d1, 'T-N5.1.2') and encontrado(d1, 't-n5-1-9')
        if c == 'V7':
            fila['plantada']['encontrada'] = encontrado(d1, 'U-N5.3')
        if c == 'V8':
            fila['plantada']['encontrada'] = all(encontrado(d1, x) for x in ('RL-6', 'u-n12-no-existe', 'Carpeta-Que-No-Existe'))
        if c == 'V9':
            fila['plantada']['encontrada'] = encontrado(d1, 't-n1-5-no-existe') and encontrado(d1, 'CON-7')
        fila['vacia'] = correr(c, BASE, '--vacia')[0]
        if c == 'V9':
            with Plantar(BASE, '02-Mapa-Conceptual/Preguntas-De-Consulta.md', borrar=True):
                fila['sin_archivo'] = correr(c, BASE)[0]
        res[c] = fila
        print(c, json.dumps(fila, ensure_ascii=False))
    # Lo que suma el cierre: cada excepción y cada patrón nuevo, con su falla plantada (consigna del
    # verificador del cierre). Cada una tiene que dar rojo, con más hallazgos que la base y encontrada.
    guion = 'Presentaciones/Presentacion-001/Guion.md'
    # D13 se retiró con D114 (la sigla del método ya no está en la lista privada): su prueba de copia salió.
    g7 = 'Guias/07-Aplicaciones-Moviles-UICascaron/Aplicaciones-Moviles-UICascaron.md'
    extras = [
        # D14 y D19: los dos patrones nuevos; y el número partido por un salto (R2 del cierre)
        ('V1', 'D14-D19', 'Guias/02-Pruebas/Pruebas.md',
         dict(agregar='Lo escribió la mesa de escritura, por inferencia de la mesa; lo pidió el verificador de la\n1325.'),
         lambda d, ln: all(any(h['clase'] == k and h['L'] == ln and h['archivo'].endswith('Pruebas.md')
                               for h in d.get('hallazgos', []))
                           for k in ('la mesa de escritura', 'inferencia de la mesa', 'fase (número suelto, posible)'))),
        # D11, copia: el renglón de `autorAlta` cambiado deja de ser copia del Skill y es rojo
        ('V1', 'D11-copia', 'Guias/04-Agentes/Agentes.md',
         dict(agregar='| `autorAlta` | El nombre de la cuenta de quien pidió el alta | `otra.cuenta` |'),
         lambda d, ln: encontrado(d, 'Agentes.md', ln)),
        # D11, dominio: otro «quien pidió» en el archivo de FR-015 no entra por el archivo
        ('V1', 'D11-dominio', 'Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md',
         dict(agregar='Así lo resolvió quien pidió la guía.'),
         lambda d, ln: encontrado(d, 'Desarrollo-Con-SDD.md', ln)),
        # D13: un término de la lista en el guion, fuera de los dos renglones exceptuados
        ('V2', 'D13-otro', guion, dict(agregar='Ver %s.' % repo), lambda d, ln: encontrado(d, 'Guion.md', ln)),
        # V6: la excepción va por id; un tema de la guía 7 que no está en la lista es hueco
        ('V6', 'V6-id', g7, dict(reemplazos=[('<a id="t-n13-4-3"></a>', '<a id="t-n13-4-9"></a>')]),
         lambda d, ln: any(h['id'] == 'T-N13.4.3' for h in d.get('huecos', []))),
    ]
    for c, nombre, rel, kw, ver in extras:
        e0, d0, _ = correr(c, BASE)
        with Plantar(BASE, rel, **kw) as ln:
            e1, d1, _ = correr(c, BASE)
        fila = {'control': c, 'archivo': rel, 'renglon': ln, 'base': n_hall(c, d0), 'salida': e1,
                'hallazgos': n_hall(c, d1), 'encontrada': bool(ver(d1, ln))}
        res['%s+%s' % (c, nombre)] = fila
        print(c, nombre, json.dumps(fila, ensure_ascii=False))
    # V5, en el clon mini
    fila = {}
    with Plantar(MINI, 'Guias/Prueba-V5.md', agregar='Ver `%s`, revisión `%s`.' % (ej, git_ult[0])):
        fila['limpia'] = correr('V5', MINI)[0]
    with Plantar(MINI, 'Guias/Prueba-V5.md',
                 agregar='Ver `%s`, revisión `%s`.\nOtra cita: revisión `abc1234`.' % (ej, git_ult[2])) as ln:
        e1, d1, _ = correr('V5', MINI)
    fila['plantada'] = {'salida': e1, 'hallazgos': n_hall('V5', d1),
                        'encontrada': encontrado(d1, git_ult[2]) and encontrado(d1, 'abc1234')}
    with Plantar(MINI, 'Guias/Prueba-V5.md', agregar='Ver `%s`, revisión `%s`.' % (ej, git_ult[0])):
        fila['vacia'] = correr('V5', MINI, '--vacia')[0]
    res['V5'] = fila
    print('V5', json.dumps(fila, ensure_ascii=False))
    # V5, excepción D10 (por contenido): con el trozo literal exceptúa; con el renglón cambiado, rojo
    cap = 'Guias/06-Capa-IA/Capa-IA.md'
    with Plantar(MINI, cap, agregar='`%s`: el panel está copiado de EJ-N4.20 en el commit `e22d41d`.' % ej):
        e0, d0, _ = correr('V5', MINI)
    with Plantar(MINI, cap, agregar='`%s`: el panel está copiado de EJ-N4.21 en el commit `e22d41d`.' % ej) as ln:
        e1, d1, _ = correr('V5', MINI)
    fila = {'control': 'V5', 'archivo': cap, 'renglon': ln, 'base': n_hall('V5', d0), 'salida': e1,
            'hallazgos': n_hall('V5', d1), 'encontrada': encontrado(d1, 'Capa-IA.md', ln),
            'exceptuada_con_el_trozo': e0 == 0 and len(d0.get('excepciones_d10', [])) == 1}
    fila['encontrada'] = fila['encontrada'] and fila['exceptuada_con_el_trozo']
    res['V5+D10-renglon-cambiado'] = fila
    print('V5 D10-renglon-cambiado', json.dumps(fila, ensure_ascii=False))
    ok = {}
    for c, f in res.items():
        if '+' in c:
            ok[c] = f['salida'] == 1 and f['encontrada'] and f['hallazgos'] > f['base']
            continue
        ok[c] = (f.get('limpia', 0) == 0 and f['plantada']['salida'] == 1 and bool(f['plantada']['encontrada'])
                 and f['vacia'] == 1 and f['plantada']['hallazgos'] > f.get('base', {}).get('hallazgos', 0)
                 and f.get('sin_archivo', 2) == 2)
    json.dump({'resultados': res, 'pasa': ok}, open(os.path.join(AQUI, 'salida', 'pruebas.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('PASA:', ok)
    sys.exit(0 if all(ok.values()) else 1)


if __name__ == '__main__':
    main()
