#!/usr/bin/env python3
"""LG-02 · compositor de la lámina de la guía 2 (Pruebas). Adaptado de LC-00/Generadores/lc00.py.

Lee ../LG-02.def.json y escribe ../LG-02.svg. Usa sólo la biblioteca estándar.
El SVG nunca se edita a mano: toda corrección va en la definición.

Uso:  python3 Generadores/lg02.py            (desde la carpeta LG-02-Pruebas)

El verificador (verificar_lg02.py) importa este módulo y usa la misma
maquetación: lo que se dibuja es lo que se verifica.

Versión 1.1 (aplicación de la revisión, carta 014 §3.3): párrafos con «marca» (círculo
numerado del recorrido y sangría francesa), tipo «llave» (la E2E cubre las capas externas
sin unirlas por dentro), riel punteado de la cinta, íconos «dep», «sigue» y «paso» de
LG-01 y punta «flechaVerde».
"""
import json
import math
import os
import re
import sys
from xml.sax.saxutils import escape

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
DEF = os.path.join(RAIZ, 'LG-02.def.json')
SVG = os.path.join(RAIZ, 'LG-02.svg')

# ---------------------------------------------------------------------------
# Anchos de avance de DejaVu Sans (unidades de 1/2048 em), leídos una vez de
# los TTF instalados (hmtx) el 2026-12-08. Un carácter fuera de la tabla
# cuenta 1300 (0,63 em, por encima de casi todos). MARGEN cubre el redondeo.
# ---------------------------------------------------------------------------
CARS = ' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~áéíóúüñÁÉÍÓÚÜÑ¿¡«»·→←↓↑–—…“”‘’ªº×≥≤°'
ANCHOS = {
    'sans': '28b 335 3ae 6b4 517 79a 63d 233 31f 31f 400 6b4 28b 2e3 28b 2b2 517 517 517 517 517 517 517 517 517 517 2b2 2b2 6b4 6b4 6b4 43f 800 579 57d 596 629 50e 49a 633 604 25c 25c 53f 475 6e7 5fc 64c 4d3 64c 58f 514 4e3 5db 579 7e9 57b 4e3 57b 31f 2b2 31f 6b4 400 400 4e7 514 466 514 4ec 2d1 514 512 239 239 4a2 239 7cb 512 4e5 514 514 34a 42b 323 512 4bc 68b 4bc 4bc 433 517 2b2 517 6b4 4e7 4ec 239 4e5 512 512 512 579 50e 25c 64c 5db 5db 5fc 43f 335 4e5 4e5 28b 6b4 6b4 6b4 6b4 400 800 800 425 425 28b 28b 3c5 3c5 6b4 6b4 6b4 400',
    'sans-b': '2c9 3a6 42b 6b4 591 804 6fa 273 3a8 3a8 42f 6b4 30a 352 30a 2ec 591 591 591 591 591 591 591 591 591 591 333 333 6b4 6b4 6b4 4a4 800 631 619 5df 6a4 577 577 691 6b2 2fa 2fa 633 519 7f6 6b2 6cd 5dd 6cd 629 5c3 575 67f 631 8d3 62b 5cb 5cd 3a8 2ec 3a8 6b4 400 400 566 5ba 4be 5ba 56d 37b 5ba 5b2 2be 2be 552 2be 856 5b2 57f 5ba 5ba 3f2 4c3 3d3 5b2 537 764 529 537 4a8 5b2 2ec 5b2 6b4 566 56d 2be 57f 5b2 5b2 5b2 631 577 2fa 6cd 67f 67f 6b2 4a4 3a6 52b 52b 30a 6b4 6b4 6b4 6b4 400 800 800 542 542 30a 30a 483 483 6b4 6b4 6b4 400',
    'cond': '249 2e2 34f 608 494 6d7 59d 1fa 2cf 2cf 399 608 249 299 249 26d 494 494 494 494 494 494 494 494 494 494 26d 26d 608 608 608 3d2 733 4ec 4f0 507 58b 48c 424 594 56a 21f 21f 4b8 402 636 562 5aa 457 5aa 500 492 465 545 4ec 71e 4ee 465 4ee 2cf 26d 2cf 608 399 399 469 492 3f5 492 46e 288 492 490 200 200 42b 200 703 490 467 492 492 2f5 3c0 2d2 490 442 5e3 442 442 3c7 494 26d 494 608 469 46e 200 467 490 490 490 4ec 48c 21f 5aa 545 545 562 3d2 2e2 467 467 249 608 608 608 608 399 733 733 3ba 3ba 249 249 364 364 608 608 608 399',
    'cond-b': '281 348 3c0 608 502 736 647 234 34a 34a 3c3 608 2bc 2fd 2bc 2a1 502 502 502 502 502 502 502 502 502 502 2e1 2e1 608 608 608 42d 733 592 57c 548 5fa 4eb 4eb 5e8 606 2ad 2ad 594 496 72a 606 61e 546 61e 58b 52f 4e9 5d8 592 7f1 58d 536 538 34a 2a1 34a 608 399 399 4db 527 444 527 4e2 321 527 520 277 277 4c9 277 780 520 4f2 527 527 38d 449 371 520 4b1 6a6 4a4 4b1 430 520 2a1 520 608 4db 4e2 277 4f2 520 520 520 592 4eb 2ad 61e 5d8 5d8 606 42d 348 4a6 4a6 2bc 608 608 608 608 399 733 733 4bb 4bb 2bc 2bc 40f 40f 608 608 608 399',
    'mono': '4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1',
    'mono-b': '4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1 4d1',
}
MARGEN = 1.03
ANCHO = {k: dict(zip(CARS, (int(h, 16) for h in v.split()))) for k, v in ANCHOS.items()}
FAMILIA = {'sans': 'DejaVu Sans', 'cond': 'DejaVu Sans Condensed', 'mono': 'DejaVu Sans Mono'}
INTERLINEA = 1.2
# 1.1 (revisión H1): el círculo numerado de cada pregunta del recorrido, el de LG-01 (tinta,
# número blanco, aro blanco). R = 35 px es el menor que inscribe «13» en DejaVu Sans
# Condensed Bold a 46 px (59 × 34 px); la sangría francesa es el diámetro más MARCA_GAP.
MARCA_R = 35
MARCA_GAP = 12
MARCA_N = 'T5'


def fuente(fam, peso):
    return fam + ('-b' if peso == 'b' else '')


def ancho_texto(t, fam, peso, px):
    tabla = ANCHO[fuente(fam, peso)]
    return sum(tabla.get(c, 1300) for c in t) / 2048.0 * px * MARGEN


# ---------------------------------------------------------------------------
# Definición, paleta y tipos
# ---------------------------------------------------------------------------
class Lamina:
    def __init__(self, d):
        self.d = d
        self.paleta = d['paleta']
        self.niveles = d['niveles']
        self.tipos = d['tipos']
        self.ids = {}
        self.textos = []      # cada renglón dibujado, con su caja y su fondo
        self.formas = []      # cajas dibujadas: id, rect, padre, sobre
        self.trazos = []      # conexiones resueltas
        self.decos = []       # decoraciones internas dibujadas: (id del nodo, rect); las llena Dibujo
        self.marcas = []      # 1.1: círculos numerados del recorrido (nodo, número, centro, párrafo)

    def color(self, c):
        if c is None:
            return None
        return self.paleta.get(c, c)

    def prop(self, n, k, defecto=None):
        if k in n:
            return n[k]
        t = self.tipos.get(n.get('tipo', 'grupo'), {})
        return t.get(k, defecto)

    def estilo_texto(self, n):
        base = {'n': 'T5', 'peso': 'r', 'fam': 'sans', 'color': 'tinta', 'align': 'start'}
        base.update(self.tipos.get(n.get('tipo', 'grupo'), {}).get('txt', {}))
        base.update(n.get('txt', {}))
        return base

    # ---------------------------------------------------------------- texto
    def runs(self, parrafo, est):
        """Un párrafo es un str (con `código` y **negrita**), un dict con 't'
        y estilo propio, o una lista de corridas."""
        if isinstance(parrafo, dict):
            e = dict(est)
            e.update({k: v for k, v in parrafo.items() if k != 't'})
            return self.runs(parrafo['t'], e)
        if isinstance(parrafo, list):
            out = []
            for r in parrafo:
                out += self.runs(r, est)
            return out
        out = []
        for i, trozo in enumerate(re.split(r'(`[^`]*`|\*\*[^*]*\*\*)', parrafo)):
            if not trozo:
                continue
            e = dict(est)
            if trozo.startswith('`'):
                e['fam'] = 'mono'
                trozo = trozo[1:-1]
            elif trozo.startswith('**'):
                e['peso'] = 'b'
                trozo = trozo[2:-2]
            out.append((trozo, e))
        return out

    def partir(self, parrafo, est, ancho):
        """Devuelve renglones: [(segmentos, ancho, alto_px)]."""
        fichas = []
        for t, e in self.runs(parrafo, est):
            for f in re.findall(r'\n|[^\S\n]+|[^\s]+', t):
                fichas.append((f, e))
        renglones, seg, w, pend = [], [], 0.0, []

        def px(e):
            return self.niveles[e['n']]

        def cerrar():
            nonlocal seg, w
            if seg:
                alto = max(px(e) for _, e in seg)
            else:
                alto = px(est)
            renglones.append((seg, w, alto))
            seg, w = [], 0.0

        for f, e in fichas:
            if f == '\n':
                cerrar()
                pend = []
                continue
            if f.isspace():
                pend.append((' ', e))
                continue
            wf = ancho_texto(f, e['fam'], e['peso'], px(e))
            wp = sum(ancho_texto(s, ee['fam'], ee['peso'], px(ee)) for s, ee in pend)
            if seg and w + wp + wf > ancho:
                cerrar()
                pend = []
                wp = 0
            seg += (pend if seg else []) + [(f, e)]
            w += (wp if len(seg) > 1 else 0) + wf
            pend = []
        cerrar()
        # unir segmentos contiguos del mismo estilo
        out = []
        for seg, w, alto in renglones:
            u = []
            for t, e in seg:
                if u and u[-1][1] == e:
                    u[-1] = (u[-1][0] + t, e)
                else:
                    u.append((t, e))
            out.append((u, w, alto))
        return out

    def bloque(self, n, ancho):
        """Renglones del texto propio del nodo, con el espacio entre párrafos."""
        est = self.estilo_texto(n)
        filas = []
        sep = self.prop(n, 'sep', 10)
        for i, p in enumerate(n.get('texto', [])):
            e = dict(est)
            if isinstance(p, dict):
                e.update({k: v for k, v in p.items() if k not in ('t',)})
            # 1.1 (revisión H1): un párrafo con «marca» es una pregunta del recorrido; lleva su
            # círculo numerado a la izquierda y todos sus renglones van con sangría francesa.
            marca = p.get('marca') if isinstance(p, dict) else None
            dx = (2 * MARCA_R + MARCA_GAP) if marca else 0
            pp = {k: v for k, v in p.items() if k != 'marca'} if marca else p
            rr = self.partir(pp, est, ancho - dx)
            for j, (seg, w, alto) in enumerate(rr):
                filas.append({'seg': seg, 'w': w, 'alto': alto, 'align': e.get('align', 'start'),
                              'sep': sep if (i > 0 and j == 0) else 0, 'dx': dx,
                              'marca': marca if j == 0 else None,
                              'parrafo': ''.join(t for t, _ in self.runs(pp, est)) if marca else ''})
        return filas

    def alto_bloque(self, filas):
        return sum(f['alto'] * INTERLINEA + f['sep'] for f in filas)

    # ------------------------------------------------------------- medidas
    def caja_interior(self, n, r):
        pad = self.prop(n, 'pad', 0)
        x0, y0, x1, y1 = r
        return (x0 + pad + self.prop(n, 'sangria', 0), y0 + pad + self.prop(n, 'cabeza', 0),
                x1 - pad - self.prop(n, 'sangria_der', 0), y1 - pad - self.prop(n, 'pie', 0))

    def medir(self, n, W):
        if 'alto' in n:
            return n['alto']
        pad = self.prop(n, 'pad', 0)
        iw = W - 2 * pad - self.prop(n, 'sangria', 0) - self.prop(n, 'sangria_der', 0)
        ht = self.alto_bloque(self.bloque(n, iw)) if n.get('texto') else 0
        hc = self.alto_hijos(n, W - 2 * pad - self.prop(n, 'sangria_hijos', 0))
        gap = self.prop(n, 'gap', 12)
        h = 2 * pad + self.prop(n, 'cabeza', 0) + self.prop(n, 'pie', 0) + ht + (gap if ht and hc else 0) + hc
        return max(h, self.prop(n, 'min_alto', 0))

    def flujo(self, n):
        return [h for h in n.get('hijos', []) if 'rect' not in h and 'rel' not in h]

    def rect_fijo(self, n, h):
        if 'rect' in h:
            return tuple(self.valor(v) for v in h['rect'])
        q = h['rel']
        x0, y0, x1, y1 = n['_r']
        bx = x1 if q['esquina'][1] == 'd' else x0
        by = y0 if q['esquina'][0] == 's' else y1
        return (bx + q['dx'], by + q['dy'], bx + q['dx'] + q['w'], by + q['dy'] + q['h'])

    def anchos_fila(self, n, W, hijos):
        gap = self.prop(n, 'gap', 12)
        fijos = sum(h['ancho'] for h in hijos if 'ancho' in h)
        pesos = sum(h.get('peso', 1) for h in hijos if 'ancho' not in h) or 1
        resto = W - fijos - gap * (len(hijos) - 1)
        return [h['ancho'] if 'ancho' in h else resto * h.get('peso', 1) / pesos for h in hijos]

    def alto_hijos(self, n, W):
        hijos = self.flujo(n)
        if not hijos:
            return 0
        disp = self.prop(n, 'disp', 'pila')
        gap = self.prop(n, 'gap', 12)
        if disp == 'fila':
            return max(self.medir(h, w) for h, w in zip(hijos, self.anchos_fila(n, W, hijos)))
        if disp == 'grilla':
            k = self.prop(n, 'cols', 2)
            w = (W - gap * (k - 1)) / k
            filas = [hijos[i:i + k] for i in range(0, len(hijos), k)]
            return sum(max(self.medir(h, w) for h in f) for f in filas) + gap * (len(filas) - 1)
        return sum(self.medir(h, W) for h in hijos) + gap * (len(hijos) - 1)

    # ---------------------------------------------------------- colocación
    def fondo(self, n, heredado):
        f = self.color(self.prop(n, 'fill'))
        return f if f and f != 'none' else heredado

    def colocar(self, n, r, padre=None, fondo_padre=None):
        n['_r'] = [round(v, 1) for v in r]
        if n.get('id'):
            if n['id'] in self.ids:
                raise SystemExit('id repetido: ' + n['id'])
            self.ids[n['id']] = n
        fondo = self.fondo(n, fondo_padre)
        n['_fondo'] = fondo
        self.formas.append(n)
        n['_padre'] = padre
        x0, y0, x1, y1 = self.caja_interior(n, r)
        filas = self.bloque(n, x1 - x0) if n.get('texto') else []
        ht = self.alto_bloque(filas)
        hijos = self.flujo(n)
        gap = self.prop(n, 'gap', 12)
        y = y0
        if filas and not hijos and self.prop(n, 'valign', 'top') == 'middle':
            y = y0 + max(0, (y1 - y0 - ht) / 2)
        caja_txt = (x0, y0, x1, y1)
        for f in filas:
            y += f['sep']
            alto = f['alto'] * INTERLINEA
            if f['align'] == 'middle':
                xa = (x0 + x1) / 2
                xi = xa - f['w'] / 2
            elif f['align'] == 'end':
                xa = x1
                xi = x1 - f['w']
            else:
                xa = xi = x0 + f.get('dx', 0)
            if f.get('marca'):
                cx, cy = x0 + MARCA_R, y + MARCA_R
                self.marcas.append({'nodo': n.get('id', '?'), 'num': f['marca'], 'cx': cx, 'cy': cy,
                                    'parrafo': f['parrafo']})
                lim = (cx - MARCA_R * 0.86, cy - MARCA_R * 0.5, cx + MARCA_R * 0.86, cy + MARCA_R * 0.5)
                self.nuevo_texto(n, str(f['marca']), cx, cy, MARCA_N, 'b', 'cond', 'blanco', lim,
                                 self.color('tinta'), solo_cifras=True)
            self.textos.append({'nodo': n.get('id') or n.get('_ruta', '?'), 'seg': f['seg'], 'x': xa,
                                'base': y + (alto - f['alto'] * 1.164) / 2 + f['alto'] * 0.928,
                                'anchor': f['align'], 'caja_txt': [xi, y, xi + f['w'], y + alto],
                                'limite': caja_txt, 'fondo': fondo, 'rot': 0})
            y += alto
        # decoraciones con texto propio (insignias, códigos, rombos)
        self.texto_deco(n, fondo)
        if not hijos:
            for h in n.get('hijos', []):
                self.colocar(h, self.rect_fijo(n, h), n, fondo)
            return
        pad = self.prop(n, 'pad', 0)
        ax0 = r[0] + pad + self.prop(n, 'sangria_hijos', 0)
        ax1 = r[2] - pad
        ay0 = (y + gap) if filas else y0
        ay1 = r[3] - pad - self.prop(n, 'pie', 0)
        disp = self.prop(n, 'disp', 'pila')
        W = ax1 - ax0
        if disp == 'fila':
            xs = ax0
            for h, w in zip(hijos, self.anchos_fila(n, W, hijos)):
                hh = (ay1 - ay0) if self.prop(n, 'igualar', True) else self.medir(h, w)
                dy = (ay1 - ay0 - hh) / 2 if self.prop(n, 'centrar', False) else 0
                self.colocar(h, (xs, ay0 + dy, xs + w, ay0 + dy + hh), n, fondo)
                xs += w + gap
        elif disp == 'grilla':
            k = self.prop(n, 'cols', 2)
            w = (W - gap * (k - 1)) / k
            yy = ay0
            for i in range(0, len(hijos), k):
                fila = hijos[i:i + k]
                hh = max(self.medir(h, w) for h in fila)
                for j, h in enumerate(fila):
                    self.colocar(h, (ax0 + j * (w + gap), yy, ax0 + j * (w + gap) + w, yy + hh), n, fondo)
                yy += hh + gap
        else:
            altos = [self.medir(h, W) for h in hijos]
            libre = (ay1 - ay0) - sum(a for a, h in zip(altos, hijos) if not h.get('estirar')) \
                - gap * (len(hijos) - 1)
            yy = ay0
            for h, a in zip(hijos, altos):
                if h.get('estirar'):
                    a = libre
                self.colocar(h, (ax0, yy, ax1, yy + a), n, fondo)
                yy += a + gap
        for h in n.get('hijos', []):
            if 'rect' in h or 'rel' in h:
                self.colocar(h, self.rect_fijo(n, h), n, fondo)

    def nuevo_texto(self, n, t, x, ymid, nivel, peso, fam, color, limite, fondo, anchor='middle', rot=0,
                    solo_cifras=False):
        px = self.niveles[nivel]
        e = {'n': nivel, 'peso': peso, 'fam': fam, 'color': color}
        w = ancho_texto(t, fam, peso, px)
        alto = px * INTERLINEA
        caja_alto = px * 0.73 if solo_cifras else alto   # cifras y mayúsculas: altura de versal
        xi = x - w / 2 if anchor == 'middle' else x
        self.textos.append({'nodo': n.get('id', '?'), 'seg': [(t, e)], 'x': x,
                            'base': (ymid + px * 0.365) if solo_cifras else (ymid - alto / 2 + (alto - px * 1.164) / 2 + px * 0.928),
                            'anchor': anchor, 'caja_txt': [xi, ymid - caja_alto / 2, xi + w, ymid + caja_alto / 2],
                            'limite': limite, 'fondo': fondo, 'rot': rot, 'cx': x, 'cy': ymid, 'deco': True})

    def texto_deco(self, n, fondo):
        tipo = n.get('tipo')
        x0, y0, x1, y1 = n['_r']
        if tipo == 'cabecera' and 'numero' in n:
            r = 80
            cx, cy = x0 + r, y0 + r
            lim = (cx - r * 0.75, cy - r * 0.75, cx + r * 0.75, cy + r * 0.75)
            self.nuevo_texto(n, str(n['numero']), cx, cy, 'TN', 'b', 'sans', 'blanco', lim, self.color('tinta'),
                             solo_cifras=True)
        if tipo == 'piramide':
            # un rótulo por banda, centrado; el límite es el ancho de la banda a la altura del texto
            for (yt, yb, fill, rot) in self.bandas(n):
                cy = (yt + yb) / 2
                media = self.media_piramide(n, cy - self.niveles['T5'] * 0.6)
                self.nuevo_texto(n, rot, (x0 + x1) / 2, cy, 'T5', 'b', 'cond', n.get('color_' + rot, 'tinta'),
                                 ((x0 + x1) / 2 - media, cy - 40, (x0 + x1) / 2 + media, cy + 40), self.color(fill))

    def bandas(self, n):
        """Bandas de la pirámide, de arriba abajo: (y arriba, y abajo, relleno, rótulo)."""
        x0, y0, x1, y1 = n['_r']
        out, y = [], y0
        tot = sum(b['alto'] for b in n['bandas'])
        for b in n['bandas']:
            h = (y1 - y0) * b['alto'] / tot
            out.append((y, y + h, b['fill'], b['rotulo']))
            y += h
        return out

    def media_piramide(self, n, y):
        """Medio ancho del triángulo a la altura y (vértice arriba al centro, base abajo)."""
        x0, y0, x1, y1 = n['_r']
        return (x1 - x0) / 2 * max(0.0, (y - y0) / (y1 - y0))

    def puertos(self, c):
        """Puertos de una conexión: [(x, y, radio exterior)] en sus dos extremos."""
        est = self.d['trazos'][c['estilo']]
        if not est.get('puertos'):
            return []
        r = est.get('puerto_r', 18) + est.get('puerto_sw', 5) / 2
        return [(x, y, r) for x, y in (c['_p'][0], c['_p'][-1])]

    # ------------------------------------------------------------ expresión
    def valor(self, v):
        if isinstance(v, (int, float)):
            return float(v)
        m = re.fullmatch(r'\s*([A-Za-z0-9_\-]+)\.(x0|y0|x1|y1|cx|cy)\s*(?:([+\-])\s*([0-9.]+))?\s*', v)
        if not m:
            raise SystemExit('expresión no válida: ' + v)
        nid, attr, sig, num = m.groups()
        if nid not in self.ids:
            raise SystemExit('expresión a un id que no existe: ' + v)
        x0, y0, x1, y1 = self.ids[nid]['_r']
        base = {'x0': x0, 'y0': y0, 'x1': x1, 'y1': y1, 'cx': (x0 + x1) / 2, 'cy': (y0 + y1) / 2}[attr]
        if sig:
            base += float(num) * (1 if sig == '+' else -1)
        return base

    def resolver_conexiones(self):
        for c in self.d.get('conexiones', []):
            c['_p'] = [(self.valor(x), self.valor(y)) for x, y in c['puntos']]
            self.trazos.append(c)
        for cad in self.d.get('cadenas', []):
            ids = cad['ids']
            for a, b in zip(ids, ids[1:]):
                ra, rb = self.ids[a]['_r'], self.ids[b]['_r']
                x = (ra[0] + ra[2]) / 2
                self.trazos.append({'id': '%s>%s' % (a, b), 'de': a, 'a': b, 'estilo': cad['estilo'],
                                    '_p': [(x, ra[3]), (x, rb[1])]})

    def luces(self, c):
        """Tramos de una sonda dentro de cada capa encendible: [(id de la capa, rect de la luz)].
        La luz es el tramo de la sonda recortado a la capa y engrosado a `luz` px."""
        est = self.d['trazos'][c['estilo']]
        if not est.get('luz'):
            return []
        m = est['luz'] / 2
        out = []
        for cid in self.d.get('capas_encendibles', []):
            X0, Y0, X1, Y1 = self.ids[cid]['_r']
            for (ax, ay), (bx, by) in zip(c['_p'], c['_p'][1:]):
                sx0, sx1, sy0, sy1 = min(ax, bx), max(ax, bx), min(ay, by), max(ay, by)
                ix0, ix1, iy0, iy1 = max(sx0, X0), min(sx1, X1), max(sy0, Y0), min(sy1, Y1)
                if ix0 > ix1 or iy0 > iy1 or max(ix1 - ix0, iy1 - iy0) < 10:
                    continue
                if sx0 == sx1:      # vertical
                    r = (ix0 - m, iy0, ix0 + m, iy1)
                else:               # horizontal
                    r = (ix0, iy0 - m, ix1, iy0 + m)
                out.append((cid, (max(r[0], X0), max(r[1], Y0), min(r[2], X1), min(r[3], Y1))))
        return out

    def largo(self, c):
        return sum(math.hypot(bx - ax, by - ay) for (ax, ay), (bx, by) in zip(c['_p'], c['_p'][1:]))

    def componer(self):
        for z in self.d['zonas']:
            self.colocar(z, z['rect'], None, self.color(self.d['lienzo']['fondo']))
        self.resolver_conexiones()
        for c in self.trazos:
            c['_luces'] = self.luces(c)
        return self


# ---------------------------------------------------------------------------
# Dibujo
# ---------------------------------------------------------------------------
def f2(v):
    return ('%.1f' % v).rstrip('0').rstrip('.')


class Dibujo:
    def __init__(self, L):
        self.L = L
        self.o = []

    def c(self, k):
        return self.L.color(k)

    def deco(self, n, r):
        """Anota una decoración interna (no debe cruzar el texto de su nodo)."""
        self.L.decos.append((n.get('id', '?'), tuple(r)))

    def rect(self, r, fill, stroke=None, sw=0, rx=0, dash=None, extra=''):
        x0, y0, x1, y1 = r
        s = '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"' % (
            f2(x0), f2(y0), f2(x1 - x0), f2(y1 - y0), f2(rx), fill or 'none')
        if stroke and sw:
            s += ' stroke="%s" stroke-width="%s"' % (stroke, f2(sw))
        if dash:
            s += ' stroke-dasharray="%s"' % dash
        self.o.append(s + extra + '/>')

    def nodo(self, n):
        L = self.L
        tipo = n.get('tipo', 'grupo')
        r = n['_r']
        x0, y0, x1, y1 = r
        fill = self.c(L.prop(n, 'fill'))
        stroke = self.c(L.prop(n, 'stroke'))
        sw = L.prop(n, 'sw', 0)
        rx = L.prop(n, 'rx', 0)
        dash = L.prop(n, 'dash')
        g = getattr(self, 'd_' + tipo.replace('-', '_'), None)
        if g:
            g(n, r, fill, stroke, sw, rx, dash)
        elif fill or (stroke and sw):
            self.rect(r, fill, stroke, sw, rx, dash)
        for h in n.get('hijos', []):
            self.nodo(h)

    # ---------------------------------------------------- formas por tipo
    def d_cabecera(self, n, r, fill, stroke, sw, rx, dash):
        x0, y0, x1, y1 = r
        if 'numero' in n:
            self.o.append('<circle cx="%s" cy="%s" r="80" fill="%s"/>' % (f2(x0 + 80), f2(y0 + 80), self.c('tinta')))
            self.deco(n, (x0, y0, x0 + 160, y0 + 160))

    def d_cartel(self, n, r, fill, stroke, sw, rx, dash):
        x0, y0, x1, y1 = r
        self.rect((x0, y0, x1, y1), fill, stroke, sw, rx)
        self.rect((x0 + 8, y0 + 8, x1 - 8, y1 - 8), 'none', '#FFFFFF', 3, max(rx - 6, 2))

    def d_calzada(self, n, r, fill, stroke, sw, rx, dash):
        """La superficie del camino, como en LC-00 y LG-01: asfalto con la línea central."""
        x0, y0, x1, y1 = r
        self.rect(r, self.c('asfalto'), None, 0, 8)
        cy = (y0 + y1) / 2
        self.o.append('<path d="M%s %s H%s" stroke="#FFFFFF" stroke-width="8" stroke-dasharray="60 40"/>' % (
            f2(x0 + 20), f2(cy), f2(x1 - 20)))
        self.o.append('<path d="M%s %s H%s M%s %s H%s" stroke="#FFFFFF" stroke-width="4"/>' % (
            f2(x0 + 10), f2(y0 + 8), f2(x1 - 10), f2(x0 + 10), f2(y1 - 8), f2(x1 - 10)))

    def d_persona(self, n, r, fill, stroke, sw, rx, dash):
        """Quien usa la pantalla: por donde entra la E2E."""
        x0, y0, x1, y1 = r
        cx, w, h = (x0 + x1) / 2, x1 - x0, y1 - y0
        s = self.c('secundario')
        self.o.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f2(cx), f2(y0 + h * 0.2), f2(h * 0.2), s))
        self.o.append('<path d="M%s %s Q%s %s %s %s Z" fill="%s"/>' % (
            f2(x0 + w * 0.08), f2(y1), f2(cx), f2(y0 + h * 0.15), f2(x1 - w * 0.08), f2(y1), s))

    def d_base(self, n, r, fill, stroke, sw, rx, dash):
        """La base real (PostGIS): un cilindro fuera del corte, por donde entra la prueba contra el motor."""
        x0, y0, x1, y1 = r
        e = (y1 - y0) * 0.16
        t, f = self.c('tinta'), self.c('capa3')
        self.o.append('<path d="M%s %s V%s A%s %s 0 0 0 %s %s V%s Z" fill="%s" stroke="%s" stroke-width="5"/>' % (
            f2(x0), f2(y0 + e), f2(y1 - e), f2((x1 - x0) / 2), f2(e), f2(x1), f2(y1 - e), f2(y0 + e), f, t))
        self.o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" stroke="%s" stroke-width="5"/>' % (
            f2((x0 + x1) / 2), f2(y0 + e), f2((x1 - x0) / 2), f2(e), self.c('capa4'), t))

    def d_carril(self, n, r, fill, stroke, sw, rx, dash):
        """Rama B o C de la bifurcación: el carril con la trama de LC-00 a la izquierda."""
        x0, y0, x1, y1 = r
        self.rect(r, fill, None, 0, rx)
        pat = 'url(#rayaB)' if n.get('carril') == 'B' else 'url(#puntosC)'
        self.rect((x0 + sw / 2, y0 + rx * 0.6, x0 + sw / 2 + 28, y1 - rx * 0.6), pat)
        self.deco(n, (x0 + sw / 2, y0 + rx * 0.6, x0 + sw / 2 + 28, y1 - rx * 0.6))
        self.rect(r, 'none', stroke, sw, rx)

    def d_semaforo(self, n, r, fill, stroke, sw, rx, dash):
        """El semáforo: la prueba se ve en rojo antes de verse en verde."""
        x0, y0, x1, y1 = r
        self.rect(r, fill, stroke, sw, rx)
        p = self.L.prop(n, 'pad', 0)
        cy = (y0 + y1) / 2
        caja = (x0 + p, cy - 110, x0 + p + 110, cy + 110)
        self.rect(caja, self.c('tinta'), None, 0, 20)
        for k, col in enumerate(('#C0392B', '#2E8B57')):
            self.o.append('<circle cx="%s" cy="%s" r="38" fill="%s" stroke="#FFFFFF" stroke-width="4"/>' % (
                f2(x0 + p + 55), f2(cy - 52 + 104 * k), col))
        self.deco(n, caja)

    def d_piramide(self, n, r, fill, stroke, sw, rx, dash):
        x0, y0, x1, y1 = r
        L = self.L
        cx = (x0 + x1) / 2
        for (yt, yb, f, _) in L.bandas(n):
            at, ab = L.media_piramide(n, yt), L.media_piramide(n, yb)
            self.o.append('<path d="M%s %s L%s %s L%s %s L%s %s Z" fill="%s" stroke="%s" stroke-width="4"/>' % (
                f2(cx - at), f2(yt), f2(cx + at), f2(yt), f2(cx + ab), f2(yb), f2(cx - ab), f2(yb),
                self.c(f), self.c('tinta')))

    def d_cinta(self, n, r, fill, stroke, sw, rx, dash):
        """La cinta del pipeline: la banda verde y sus rodillos abajo."""
        x0, y0, x1, y1 = r
        self.rect(r, fill, stroke, sw, rx)
        pie = self.L.prop(n, 'pie', 0)
        yr = y1 - pie / 2 - 4
        # 1.1 (revisión H5): la parte de CI es opcional condicionada (ART U-N5.8): riel punteado,
        # el lenguaje de la leyenda («Punteada: opcional»)
        rdash = ' stroke-dasharray="40 22"' if n.get('riel') == 'punteado' else ''
        self.o.append('<path d="M%s %s H%s" stroke="#FFFFFF" stroke-width="6"%s/>' % (
            f2(x0 + 40), f2(y1 - pie), f2(x1 - 40), rdash))
        k = int((x1 - x0 - 120) // 140)
        for i in range(k + 1):
            x = x0 + 60 + i * (x1 - x0 - 120) / k
            self.o.append('<circle cx="%s" cy="%s" r="22" fill="none" stroke="#FFFFFF" stroke-width="5"/>' % (f2(x), f2(yr)))
        self.deco(n, (x0 + 30, y1 - pie, x1 - 30, y1))

    def d_llave(self, n, r, fill, stroke, sw, rx, dash):
        """1.1 (revisión H3): la llave punteada sobre las capas externas que la E2E ejercita sin
        atravesarlas en el dibujo. Ninguna línea une las capas por dentro."""
        x0, y0, x1, y1 = r
        est = self.L.d['trazos']['llave']
        col, w = self.c(est['color']), est['ancho']
        yl = y1 - w / 2 - 14
        d = 'M%s %s V%s H%s V%s' % (f2(x0 + w / 2), f2(y1), f2(yl), f2(x1 - w / 2), f2(y1))
        for x in n.get('dientes', []):
            xv = self.L.valor(x)
            d += ' M%s %s V%s' % (f2(xv), f2(yl), f2(y1))
        self.o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-dasharray="%s"/>' % (
            d, col, f2(w), est['dash']))
        self.deco(n, (x0, yl - w / 2, x1, y1))

    def d_icono(self, n, r, fill, stroke, sw, rx, dash):
        """Muestra de la leyenda."""
        x0, y0, x1, y1 = r
        cy = (y0 + y1) / 2
        k = n['icono']
        if k in ('llena', 'punteada'):
            est = self.L.d['trazos']['sonda' if k == 'llena' else 'sonda-op']
            self.o.append('<path d="M%s %s H%s" stroke="%s" stroke-width="%s"%s/>' % (
                f2(x0 + 4), f2(cy), f2(x1 - 4), self.c(est['color']), f2(est['ancho']),
                ' stroke-dasharray="%s"' % est['dash'] if est.get('dash') else ''))
        elif k == 'dep':
            # 1.1 (revisión H2): la flecha de dependencia, como en el corte y en LG-01
            self.o.append('<path d="M%s %s H%s" stroke="%s" stroke-width="10" marker-end="url(#flecha)"/>' % (
                f2(x0 + 4), f2(cy), f2(x1 - 20), self.c('tinta')))
        elif k == 'sigue':
            # 1.1: la flecha fina del recorrido, la de LG-01
            self.o.append('<path d="M%s %s H%s" stroke="%s" stroke-width="6" marker-end="url(#flechaVerde)"/>' % (
                f2(x0 + 4), f2(cy), f2(x1 - 10), self.c('preg')))
        elif k == 'paso':
            # 1.1 (revisión H1): el círculo de las preguntas, relleno como en LG-01
            self.o.append('<circle cx="%s" cy="%s" r="26" fill="%s"/>' % (f2((x0 + x1) / 2), f2(cy), self.c('tinta')))
        elif k == 'largo':
            col = self.c('rl1')
            # dos sondas que bajan desde distinta altura hasta el mismo fondo: la corta y la larga
            for j, h in enumerate((0.4, 1.0)):
                x = x0 + 22 + j * 36
                self.o.append('<path d="M%s %s V%s" stroke="%s" stroke-width="12"/>' % (
                    f2(x), f2(y1 - 2 - (y1 - y0 - 4) * h), f2(y1 - 2), col))
            self.o.append('<path d="M%s %s H%s" stroke="%s" stroke-width="3"/>' % (
                f2(x0 + 8), f2(y1 - 1), f2(x0 + 72), self.c('tinta')))

    def marcas(self):
        """1.1 (revisión H1): el círculo numerado de cada pregunta del recorrido."""
        for m in self.L.marcas:
            self.o.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="#FFFFFF" stroke-width="4"/>' % (
                f2(m['cx']), f2(m['cy']), f2(MARCA_R), self.c('tinta')))
            self.deco({'id': m['nodo']}, (m['cx'] - MARCA_R - 2, m['cy'] - MARCA_R - 2,
                                          m['cx'] + MARCA_R + 2, m['cy'] + MARCA_R + 2))

    def luces(self):
        """Las capas que atraviesa cada sonda se encienden: la luz va debajo del trazo."""
        for c in self.L.trazos:
            for _, r in c.get('_luces', []):
                self.rect(r, self.c('amarillo'), None, 0, 6)

    # --------------------------------------------------------------- texto
    def textos(self):
        L = self.L
        for t in L.textos:
            partes = []
            for s, e in t['seg']:
                attrs = 'font-family="%s" font-size="%s" fill="%s"' % (
                    FAMILIA[e['fam']], f2(L.niveles[e['n']]), L.color(e['color']))
                if e['peso'] == 'b':
                    attrs += ' font-weight="bold"'
                if e['fam'] == 'cond':
                    attrs += ' font-stretch="condensed"'
                partes.append('<tspan %s>%s</tspan>' % (attrs, escape(s)))
            anchor = {'middle': 'middle', 'end': 'end'}.get(t['anchor'], 'start')
            tr = ''
            if t['rot']:
                tr = ' transform="rotate(%s %s %s)"' % (t['rot'], f2(t['cx']), f2(t['cy']))
            self.o.append('<text x="%s" y="%s" text-anchor="%s" xml:space="preserve"%s>%s</text>' % (
                f2(t['x']), f2(t['base']), anchor, tr, ''.join(partes)))

    # ----------------------------------------------------------- conexiones
    def conexiones(self, capa):
        L = self.L
        for c in L.trazos:
            est = L.d['trazos'][c['estilo']]
            if est.get('capa', 'abajo') != capa:
                continue
            pts = c['_p']
            d = 'M' + ' L'.join('%s %s' % (f2(x), f2(y)) for x, y in pts)
            col = L.color(est['color'])
            w = est['ancho']
            if est.get('doble'):
                self.o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (
                    d, col, f2(w * 2 + est['doble'])))
                self.o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (
                    d, L.color(est.get('relleno', 'fondo')), f2(est['doble'])))
            else:
                extra = ''
                if est.get('dash'):
                    extra += ' stroke-dasharray="%s"' % est['dash']
                if est.get('cap'):
                    extra += ' stroke-linecap="%s"' % est['cap']
                if est.get('flecha'):
                    extra += ' marker-end="url(#%s)"' % {'sonda': 'flechaS', 'verde': 'flechaVerde'}.get(
                        est['flecha'], 'flecha')
                if est.get('fondo_blanco'):
                    self.o.append('<path d="%s" fill="none" stroke="#FFFFFF" stroke-width="%s" stroke-linejoin="round"/>' % (
                        d, f2(w + 8)))
                self.o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"%s/>' % (
                    d, col, f2(w), extra))
            if est.get('sentido'):
                self.sentido(c, est)
            if est.get('puertos'):
                for (x, y) in (pts[0], pts[-1]):
                    self.o.append('<circle cx="%s" cy="%s" r="%s" fill="#FFFFFF" stroke="%s" stroke-width="%s"/>' % (
                        f2(x), f2(y), f2(est.get('puerto_r', 18)), L.color('tinta'), f2(est.get('puerto_sw', 5))))

    def sentido(self, c, est):
        """Punta de flecha en la mitad del segmento más largo, en el sentido de la ruta (de → a)."""
        L = self.L
        segs = list(zip(c['_p'], c['_p'][1:]))
        (ax, ay), (bx, by) = max(segs, key=lambda s: math.hypot(s[1][0] - s[0][0], s[1][1] - s[0][1]))
        lg = math.hypot(bx - ax, by - ay)
        if lg == 0:
            return
        ux, uy = (bx - ax) / lg, (by - ay) / lg
        mx, my = (ax + bx) / 2, (ay + by) / 2
        largo, medio = est.get('flecha_largo', 26), est.get('flecha_ancho', 26) / 2
        px, py = mx + ux * largo / 2, my + uy * largo / 2          # punta
        qx, qy = mx - ux * largo / 2, my - uy * largo / 2          # base
        self.o.append('<path d="M%s %s L%s %s L%s %s Z" fill="%s" stroke="#FFFFFF" stroke-width="3" '
                      'stroke-linejoin="round" paint-order="stroke"/>' % (
                          f2(px), f2(py), f2(qx - uy * medio), f2(qy + ux * medio), f2(qx + uy * medio),
                          f2(qy - ux * medio), L.color(est.get('flecha_color', 'tinta'))))

    def defs(self):
        c = self.c
        return ''.join([
            '<defs>',
            '<pattern id="rayaB" width="24" height="24" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<rect width="24" height="24" fill="#F3E6D0"/><rect width="12" height="24" fill="%s"/></pattern>' % c('carrilB'),
            '<pattern id="puntosC" width="24" height="24" patternUnits="userSpaceOnUse">'
            '<rect width="24" height="24" fill="#DCEBF6"/><circle cx="12" cy="12" r="7" fill="%s"/></pattern>' % c('carrilC'),
            '<pattern id="obra" width="56" height="56" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<rect width="56" height="56" fill="%s"/><rect width="28" height="56" fill="%s"/></pattern>' % (
                c('amarillo'), c('tinta')),
            '<pattern id="barrera" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<rect width="40" height="40" fill="#FFFFFF"/><rect width="20" height="40" fill="%s"/></pattern>' % c('rl1'),
            '<marker id="flecha" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
            '<path d="M0 0 L10 5 L0 10 Z" fill="%s"/></marker>' % c('tinta'),
            '<marker id="flechaS" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3" markerHeight="3" orient="auto">'
            '<path d="M0 0 L10 5 L0 10 Z" fill="%s"/></marker>' % c('rl1'),
            # 1.1: la punta del recorrido, la de LG-01
            '<marker id="flechaVerde" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
            '<path d="M0 0 L10 5 L0 10 Z" fill="%s"/></marker>' % c('preg'),
            '</defs>'])

    def svg(self):
        L = self.L
        W, H = L.d['lienzo']['ancho'], L.d['lienzo']['alto']
        self.o = []
        self.rect((0, 0, W, H), self.c(L.d['lienzo']['fondo']))
        m = L.d['lienzo'].get('marco')
        if m:
            self.rect((m, m, W - m, H - m), 'none', self.c('tinta'), 4, 0)
        for z in L.d['zonas']:
            self.nodo(z)
        self.marcas()
        self.luces()
        self.conexiones('abajo')
        self.textos()
        self.conexiones('arriba')
        cab = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">\n'
               '<!-- LG-02 · generado por Generadores/lg02.py desde LG-02.def.json; no editar a mano -->\n') % (W, H, W, H)
        return cab + self.defs() + '\n' + '\n'.join(self.o) + '\n</svg>\n'


def cargar(ruta=DEF):
    with open(ruta, encoding='utf-8') as f:
        return json.load(f)


def maquetar(ruta=DEF):
    return Lamina(cargar(ruta)).componer()


def main():
    L = maquetar()
    s = Dibujo(L).svg()
    with open(SVG, 'w', encoding='utf-8') as f:
        f.write(s)
    print('LG-02.svg: %d formas, %d renglones, %d trazos' % (len(L.formas), len(L.textos), len(L.trazos)))


if __name__ == '__main__':
    main()
