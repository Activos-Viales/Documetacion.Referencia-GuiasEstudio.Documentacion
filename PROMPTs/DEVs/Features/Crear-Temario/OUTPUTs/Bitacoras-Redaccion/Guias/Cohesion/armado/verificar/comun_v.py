"""Base común de los controles V1 a V9 del verificador global (fase 1163, carta 037 §3.7).

Escrita aparte del armado (no importa `armado/comun.py`): el verificador no se mide con
la regla de quien construyó.

Convención de todos los controles:
  python3 Vn_….py [--raiz DIR] [--vacia] [--salida ARCHIVO]
  --raiz   corre sobre otra copia de RG/ (la prueba con la falla plantada);
  --vacia  vacía la lista de entrada del control (la prueba de la lista vacía, errata 2.1.3 §3);
  salida   0 = verde, 1 = rojo, 2 = BLOQUEO (falta un insumo). Una lista vacía es rojo, nunca verde.
"""
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote

AQUI = os.path.dirname(os.path.abspath(__file__))
CT = os.path.normpath(os.path.join(AQUI, *['..'] * 6))
BR = os.path.join(CT, 'OUTPUTs', 'Bitacoras-Redaccion')
GUIAS_BR = os.path.join(BR, 'Guias')
ART = os.path.join(CT, 'ARTIFACTs', 'Tematrio-Descripcion-Contenido-Metologias.md')
VIS = os.path.join(GUIAS_BR, 'Visibilidad-Fuentes.md')
DESPACHO = os.path.join(CT, 'OUTPUTs', 'Expedientes', '0002-Construccion-Guias', 'evidencia',
                        '019-despachos', 'despacho-1163.md')
RG = os.path.normpath(os.path.join(CT, *['..'] * 5, 'Documetacion.Referencia-GuiasEstudio'))
RAIZ_WS = os.path.normpath(os.path.join(RG, *['..'] * 4))

VERDE, ROJO, BLOQUEO = 0, 1, 2
EXT_TEXTO = ('.md', '.txt', '.json', '.yml', '.yaml', '.cs', '.csproj', '.props', '.targets', '.razor',
             '.py', '.sh', '.ps1', '.js', '.ts', '.tsx', '.jsx', '.css', '.html', '.svg', '.xml', '.toml',
             '.ini', '.cfg', '.env', '.sql', '.http', '.sln', '.slnx', '.config', '.dockerfile', '.feature',
             '.kt', '.java', '.swift', '.gradle', '.plist', '.editorconfig', '.gitignore', '.gitattributes')
MAX_BYTES = 3_000_000


def args():
    a = sys.argv[1:]
    raiz = a[a.index('--raiz') + 1] if '--raiz' in a else RG
    salida = a[a.index('--salida') + 1] if '--salida' in a else None
    return os.path.abspath(raiz), ('--vacia' in a), salida


def archivos(raiz, solo_md=False, excluir=()):
    """Lo que se publicaría: lo rastreado y lo no ignorado (`git ls-files -co --exclude-standard`).
    Si la raíz no es un repo git (copia de prueba), recorre el árbol."""
    try:
        out = subprocess.run(['git', '-C', raiz, 'ls-files', '-co', '--exclude-standard', '-z'],
                             capture_output=True, check=True).stdout.decode('utf-8', 'replace')
        rels = [r for r in out.split('\0') if r]
    except subprocess.CalledProcessError:
        rels = []
        for r, ds, fs in os.walk(raiz):
            ds[:] = [d for d in ds if d != '.git']
            rels += [os.path.relpath(os.path.join(r, f), raiz) for f in fs]
    res = []
    for rel in sorted(set(rels)):
        if any(rel == e or rel.startswith(e.rstrip('/') + '/') for e in excluir):
            continue
        p = os.path.join(raiz, rel)
        if not os.path.isfile(p) or os.path.getsize(p) > MAX_BYTES:
            continue
        base = os.path.basename(rel).lower()
        if solo_md and not base.endswith('.md'):
            continue
        if not solo_md and not (base.endswith(EXT_TEXTO) or base in ('dockerfile', 'codeowners', 'license', 'makefile')):
            continue
        res.append(rel)
    return res


def leer(p):
    with open(p, encoding='utf-8', errors='replace') as f:
        return f.read()


def renglon(t, pos):
    return t.count('\n', 0, pos) + 1


# --- prosa y código --------------------------------------------------------------------------
_CERCO = re.compile(r'^ {0,3}(`{3,}|~{3,})')


def bloques(t):
    """[(es_codigo, desplazamiento, texto)] según los cercos ``` / ~~~ (CommonMark)."""
    out, ini, cerco, pos = [], 0, None, 0
    for ln in t.splitlines(keepends=True):
        m = _CERCO.match(ln)
        if cerco is None and m:
            if pos > ini:
                out.append((False, ini, t[ini:pos]))
            ini, cerco = pos, m.group(1)
        elif cerco is not None and m and m.group(1)[0] == cerco[0] and len(m.group(1)) >= len(cerco) \
                and ln.strip() == m.group(1):
            out.append((True, ini, t[ini:pos + len(ln)]))
            ini, cerco = pos + len(ln), None
        pos += len(ln)
    if pos > ini:
        out.append((cerco is not None, ini, t[ini:pos]))
    return out


_EN_LINEA = re.compile(r'(`+)(?!`)(.+?)(?<!`)\1(?!`)', re.S)


def mascara_prosa(t):
    """Copia del texto con el código (cercado y en línea) cambiado por espacios: las posiciones
    se conservan, así los renglones de un hallazgo son los del archivo."""
    chars = list(t)
    for cod, ini, s in bloques(t):
        if cod:
            for i in range(ini, ini + len(s)):
                if chars[i] != '\n':
                    chars[i] = ' '
        else:
            for m in _EN_LINEA.finditer(s):
                for i in range(ini + m.start(), ini + m.end()):
                    if chars[i] != '\n':
                        chars[i] = ' '
    return ''.join(chars)


_COMENT = re.compile(r'<!--(?!Blazor:).*?-->', re.S)


def sin_comentarios(t):
    """Quita los comentarios HTML de la prosa (no los de los bloques de código ni las marcas
    <!--Blazor:…). Implementación propia del verificador, para comparar con el armado."""
    partes = []
    for cod, _, s in bloques(t):
        partes.append(s if cod else _COMENT.sub('', s))
    return ''.join(partes)


# --- anclas ---------------------------------------------------------------------------------
_AID = re.compile(r'<a\s+(?:id|name)="([^"]+)"\s*>\s*</a>', re.I)
_TIT = re.compile(r'^ {0,3}(#{1,6})\s+(.+?)\s*#*\s*$', re.M)


def anclas_explicitas(t):
    """Los <a id="…"></a> (y <a name>) de la prosa, con su renglón."""
    m = mascara_prosa(t)
    return [(x.group(1), renglon(t, x.start())) for x in _AID.finditer(m)]


def slug_github(titulo):
    """Ancla automática de GitHub para un título (docs.github.com, «Basic writing and formatting
    syntax», «Section links»: minúsculas; espacios a guiones; se quita la otra puntuación; se quita
    el formato). Lo que GitHub hace con los casos raros queda SIN VERIFICAR."""
    s = re.sub(r'<[^>]+>', '', titulo)
    s = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = s.replace('`', '').replace('*', '')
    s = s.strip().lower()
    s = re.sub(r'[^\w\- ]', '', s)
    return s.replace(' ', '-')


def anclas_titulo(t):
    m = mascara_prosa(t)
    vistos, res = {}, set()
    for x in _TIT.finditer(m):
        txt = t[x.start(2):x.end(2)]
        s = slug_github(txt)
        n = vistos.get(s, 0)
        res.add(s if n == 0 else '%s-%d' % (s, n))
        vistos[s] = n + 1
    return res


def id_a_ancla(i):
    """T-N1.1.2 → t-n1-1-2 (la forma de PL §5.1)."""
    return i.lower().replace('.', '-')


# --- enlaces --------------------------------------------------------------------------------
_ENL = re.compile(r'(!?)\[((?:[^\[\]]|\[[^\]]*\])*)\]\(\s*<?([^)\s>]+)>?(?:\s+["\'][^)]*["\'])?\s*\)')
_REF = re.compile(r'^ {0,3}\[([^\]]+)\]:\s*<?(\S+?)>?(?:\s+.*)?$', re.M)
_SRC = re.compile(r'<img\b[^>]*\bsrc="([^"]+)"', re.I)
_HREF = re.compile(r'<a\b[^>]*\bhref="([^"]+)"', re.I)


def enlaces(t):
    """[(tipo, destino, renglón)] en la prosa: tipo es 'img' o 'enlace'."""
    m = mascara_prosa(t)
    out = []
    for x in _ENL.finditer(m):
        out.append(('img' if x.group(1) else 'enlace', x.group(3), renglon(t, x.start())))
    for x in _REF.finditer(m):
        out.append(('enlace', x.group(2), renglon(t, x.start())))
    for x in _SRC.finditer(m):
        out.append(('img', x.group(1), renglon(t, x.start())))
    for x in _HREF.finditer(m):
        out.append(('enlace', x.group(1), renglon(t, x.start())))
    return out


def externo(dest):
    return bool(re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', dest)) or dest.startswith('//')


class Anclas:
    """Caché de anclas por archivo: explícitas y de título."""

    def __init__(self):
        self.c = {}

    def de(self, p):
        if p not in self.c:
            t = leer(p)
            self.c[p] = ({a for a, _ in anclas_explicitas(t)}, anclas_titulo(t))
        return self.c[p]


def resolver(raiz, origen_rel, dest, cache):
    """Devuelve (estado, destino_rel). estado: ok-id, ok-titulo, sin-archivo, sin-ancla, fuera,
    externo."""
    if externo(dest):
        return 'externo', None
    ruta, _, ancla = dest.partition('#')
    ruta, ancla = unquote(ruta), unquote(ancla)
    base = os.path.dirname(os.path.join(raiz, origen_rel))
    obj = os.path.normpath(os.path.join(raiz, ruta.lstrip('/')) if ruta.startswith('/') else os.path.join(base, ruta)) \
        if ruta else os.path.join(raiz, origen_rel)
    rel = os.path.relpath(obj, raiz)
    if rel.startswith('..'):
        return 'fuera', rel
    if not os.path.exists(obj):
        return 'sin-archivo', rel
    if not ancla or not obj.endswith('.md') or os.path.isdir(obj):
        return 'ok-id', rel
    ids, tits = cache.de(obj)
    if ancla in ids:
        return 'ok-id', rel
    if ancla in tits or ancla.lower() in tits:
        return 'ok-titulo', rel
    return 'sin-ancla', rel


def informe(nombre, datos, salida=None):
    destino = salida or os.path.join(AQUI, 'salida', '%s.json' % nombre)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    return destino


def terminar(nombre, veredicto, resumen, datos, salida=None):
    datos = dict(datos)
    datos['control'], datos['veredicto'], datos['resumen'] = nombre, \
        {VERDE: 'VERDE', ROJO: 'ROJO', BLOQUEO: 'BLOQUEO'}[veredicto], resumen
    informe(nombre, datos, salida)
    print('%s %s · %s' % (nombre, datos['veredicto'], resumen))
    sys.exit(veredicto)
