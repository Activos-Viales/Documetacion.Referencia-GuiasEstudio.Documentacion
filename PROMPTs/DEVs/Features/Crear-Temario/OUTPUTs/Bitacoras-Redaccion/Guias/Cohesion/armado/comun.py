"""Rutas y utilidades del armado de RG/ (fase 1163, carta 037 §3.5)."""
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
CT = os.path.normpath(os.path.join(AQUI, *['..'] * 5))
BR = os.path.join(CT, 'OUTPUTs', 'Bitacoras-Redaccion')
GUIAS = os.path.join(BR, 'Guias')
LAM = os.path.join(CT, 'OUTPUTs', 'Laminas')
ART = os.path.join(CT, 'ARTIFACTs', 'Tematrio-Descripcion-Contenido-Metologias.md')
EVID = os.path.join(CT, 'OUTPUTs', 'Expedientes', '0002-Construccion-Guias', 'evidencia')
DESPACHO = os.path.join(EVID, '019-despachos', 'despacho-1163.md')
RG = os.path.normpath(os.path.join(CT, *['..'] * 5, 'Documetacion.Referencia-GuiasEstudio'))

FENCE = re.compile(r'^\s{0,3}(`{3,}|~{3,})')
INLINE = re.compile(r'(`+)(?:(?!\1).)+?\1', re.S)
COMENT = re.compile(r'<!--(?!Blazor:).*?-->', re.S)


def segmentos(t):
    """[(es_codigo, texto)]: los bloques cercados por ``` o ~~~ son código."""
    out, buf, code = [], [], None
    for ln in t.splitlines(keepends=True):
        m = FENCE.match(ln)
        if code is None:
            if m:
                out.append((False, ''.join(buf)))
                buf, code = [ln], m.group(1)
            else:
                buf.append(ln)
        else:
            buf.append(ln)
            if m and m.group(1)[0] == code[0] and len(m.group(1)) >= len(code) and ln.strip() == m.group(1):
                out.append((True, ''.join(buf)))
                buf, code = [], None
    out.append((code is not None, ''.join(buf)))
    return [s for s in out if s[1]]


def en_prosa(t, f):
    """Aplica f(texto) sólo a la prosa: fuera de los bloques de código y del código en línea."""
    res = []
    for code, s in segmentos(t):
        if code:
            res.append(s)
            continue
        partes, last = [], 0
        for m in INLINE.finditer(s):
            partes.append(f(s[last:m.start()]))
            partes.append(m.group(0))
            last = m.end()
        partes.append(f(s[last:]))
        res.append(''.join(partes))
    return ''.join(res)


def _quitar_en_prosa(s):
    """Recorre la prosa: un comentario que empieza fuera del código en línea se quita entero
    (aunque traiga comillas invertidas adentro); el código en línea se salta."""
    out, i, quitado, n = [], 0, 0, len(s)
    while i < n:
        if s.startswith('<!--', i) and not s.startswith('<!--Blazor:', i):
            j = s.find('-->', i + 4)
            if j < 0:
                out.append(s[i:])
                break
            quitado += j + 3 - i
            i = j + 3
            continue
        if s[i] == '`':
            k = i
            while k < n and s[k] == '`':
                k += 1
            run = s[i:k]
            j = s.find(run, k)
            while j >= 0 and j + len(run) < n and s[j + len(run)] == '`':
                j = s.find(run, j + len(run) + 1)
            if j < 0:
                out.append(run)
                i = k
                continue
            out.append(s[i:j + len(run)])
            i = j + len(run)
            continue
        out.append(s[i])
        i += 1
    return ''.join(out), quitado


def sin_comentarios(t):
    """Quita los comentarios HTML fuera del código (carta 037 §3.5, «La limpieza»).
    Las marcas <!--Blazor:… no se tocan. Devuelve (texto, caracteres de comentario quitados)."""
    res, total = [], 0
    for code, s in segmentos(t):
        if code:
            res.append(s)
        else:
            s2, q = _quitar_en_prosa(s)
            res.append(s2)
            total += q
    return ''.join(res), total


def prosa(t):
    """Sólo la prosa (sin código), para buscar."""
    out = []
    en_prosa(t, lambda s: out.append(s) or s)
    return ''.join(out)


ANCLA = re.compile(r'<a id="([^"]+)"></a>')


def anclas(t):
    return ANCLA.findall(prosa(t))
