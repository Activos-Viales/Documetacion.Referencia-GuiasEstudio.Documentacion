#!/usr/bin/env python3
"""LG-06E · proyección: hojas de 1920 × 1080 para hablar delante de otros.

Lee ../proyeccion.def.json y escribe ../hoja-NN.svg, una por hoja. Usa sólo la
biblioteca estándar. El SVG nunca se edita a mano: toda corrección va en la
definición.

Uso:  python3 Generadores/proyeccion.py      (desde la carpeta de la proyección)

Hereda del generador de la LG-05E la tabla de anchos de avance de DejaVu Sans,
Condensed y Mono (copiada sin cambios), el margen del 3 % y la idea de que el
verificador importe este módulo y use la misma maquetación. La maquetación es
otra: cada hoja es un lienzo fijo con piezas en rectángulos declarados (texto,
paso, servicio, cartel, placa, tabla, glifo, barra, casilla, escudo, ficha,
sello, «no es», ILUSTRATIVO y trazo), con la paleta y las figuras del póster.
"""
import json
import os
import sys
from xml.sax.saxutils import escape

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
DEF = os.path.join(RAIZ, 'proyeccion.def.json')

# ---------------------------------------------------------------------------
# Anchos de avance de DejaVu (unidades de 1/2048 em), los de la LG-05E. Un
# carácter fuera de la tabla cuenta 1300 (0,63 em). MARGEN cubre el redondeo.
# La cursiva usa los anchos de la regular (DejaVu Sans Oblique tiene el mismo
# avance); el verificador lo mide con Inkscape (--medir).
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
INTER = 1.3          # alto del renglón, en em
BASE = 1.0           # de la cabeza del renglón a la línea de base, en em


def ancho_texto(t, fam, peso, px):
    tabla = ANCHO[fam + ('-b' if peso == 'b' else '')]
    return sum(tabla.get(c, 1300) for c in t) / 2048.0 * px * MARGEN


class Hoja:
    def __init__(self, d, h, n, total):
        self.d, self.h, self.n, self.total = d, h, n, total
        self.W, self.H = d['lienzo']['ancho'], d['lienzo']['alto']
        self.M = d['lienzo']['margen']
        self.est, self.pal = d['estilos'], d['paleta']
        self.formas = []   # rect, path y patrones
        self.textos = []   # renglones
        self.trazos = []   # polilíneas
        self.piezas = []   # cada pieza con su caja, para el verificador

    # -- utilidades --------------------------------------------------------
    def color(self, k):
        return self.pal.get(k, k)

    def envolver(self, texto, fam, peso, px, ancho):
        lineas = []
        for parrafo in texto.split('\n'):
            actual = ''
            for p in parrafo.split(' '):
                prueba = p if not actual else actual + ' ' + p
                if not actual or ancho_texto(prueba, fam, peso, px) <= ancho:
                    actual = prueba
                else:
                    lineas.append(actual)
                    actual = p
            lineas.append(actual)
        return lineas

    def alto_texto(self, texto, estilo, ancho):
        e = self.est[estilo]
        n = len(self.envolver(texto, e['fam'], e.get('peso', 'n'), e['px'], ancho))
        return n * e['px'] * INTER

    def escribir(self, caja, texto, estilo, fondo='fondo', alinear='start', vertical='arriba', dueno=None):
        """Escribe un párrafo dentro de caja (x0, y0, x1, y1). Devuelve el y de abajo."""
        x0, y0, x1, y1 = caja
        e = self.est[estilo]
        px, fam, peso = e['px'], e['fam'], e.get('peso', 'n')
        lh = px * INTER
        lineas = self.envolver(texto, fam, peso, px, x1 - x0)
        y = y0
        if vertical == 'centro':
            y = (y0 + y1) / 2 - len(lineas) * lh / 2
        for li in lineas:
            w = ancho_texto(li, fam, peso, px)
            if alinear == 'middle':
                xa, xi = (x0 + x1) / 2, (x0 + x1) / 2 - w / 2
            elif alinear == 'end':
                xa, xi = x1, x1 - w
            else:
                xa, xi = x0, x0
            self.textos.append({
                'x': xa, 'base': y + px * BASE, 'texto': li, 'fam': fam, 'peso': peso,
                'px': px, 'italica': e.get('italica', False), 'ancla': alinear,
                'color': self.color(e.get('color', 'tinta')), 'fondo': self.color(fondo),
                'caja': (xi, y, xi + w, y + lh), 'limite': caja, 'dueno': dueno,
                'estilo': estilo, 'parrafo': texto})
            y += lh
        return y

    def rect(self, caja, relleno, borde=None, grosor=0, rx=0, guiones=None, clase='forma'):
        self.formas.append({'tipo': 'rect', 'caja': caja, 'relleno': self.color(relleno),
                            'borde': self.color(borde) if borde else None, 'grosor': grosor,
                            'rx': rx, 'guiones': guiones, 'clase': clase})

    def path(self, d, relleno, caja, borde=None, grosor=0, clase='forma'):
        self.formas.append({'tipo': 'path', 'd': d, 'relleno': self.color(relleno), 'caja': caja,
                            'borde': self.color(borde) if borde else None, 'grosor': grosor,
                            'clase': clase})

    def trazo(self, puntos, color, grosor, guiones=None, flecha=False, id=None):
        self.trazos.append({'puntos': [tuple(p) for p in puntos], 'color': self.color(color),
                            'clave': color, 'grosor': grosor, 'guiones': guiones,
                            'flecha': flecha, 'id': id})

    def registrar(self, p, caja):
        self.piezas.append({'t': p['t'], 'id': p.get('id'), 'caja': tuple(caja), 'pieza': p})

    # -- piezas ------------------------------------------------------------
    def p_texto(self, p):
        self.escribir(p['caja'], p['texto'], p.get('estilo', 'cuerpo'), p.get('fondo', 'fondo'),
                      p.get('alinear', 'start'), p.get('vertical', 'arriba'), p.get('id'))
        self.registrar(p, p['caja'])

    def p_paso(self, p):
        """Un paso: rectángulo redondeado blanco con borde del color de su camino."""
        x0, y0, x1, y1 = p['caja']
        g = self.d['figuras']['paso_borde']
        self.rect(p['caja'], 'blanco', p['camino'], g, rx=18, clase='paso')
        ti = p.get('sangria', 0)
        if p['texto']:
            self.escribir((x0 + 16 + ti, y0 + 10, x1 - 16, y1 - 10), p['texto'], p.get('estilo', 'cuerpo'),
                          'blanco', p.get('alinear', 'middle'), 'centro', p.get('id'))
        self.registrar(p, p['caja'])

    def p_servicio(self, p):
        """Un modelo: caja pizarra con enchufe arriba; texto en blanco."""
        x0, y0, x1, y1 = p['caja']
        self.rect(p['caja'], 'servicio', rx=10, clase='servicio')
        cx = p.get('enchufe_x', x0 + 60)
        self.rect((cx - 22, y0 - 18, cx + 22, y0 + 2), 'servicio', rx=4, clase='enchufe')
        self.rect((cx - 14, y0 - 34, cx - 8, y0 - 16), 'servicio', clase='enchufe')
        self.rect((cx + 8, y0 - 34, cx + 14, y0 - 16), 'servicio', clase='enchufe')
        y = y0 + p.get('relleno_arriba', 16)
        for t, est in p['textos']:
            y = self.escribir((x0 + 28, y, x1 - 28, y1), t, est, 'servicio', p.get('alinear', 'start'),
                              dueno=p.get('id'))
        self.registrar(p, p['caja'])

    def p_cartel(self, p):
        """La cita: cartel colgado de su servicio por un hilo."""
        x0, y0, x1, y1 = p['caja']
        hx, hy = p['hilo']
        self.trazo([(hx, hy), (hx, y0)], 'tinta', 4, id=p.get('id', 'cartel') + '-hilo')
        self.rect(p['caja'], 'blanco', 'tinta', 4, rx=6, clase='cartel')
        self.registrar(p, p['caja'])

    def p_placa(self, p):
        """Un nombre de .NET: placa gris con letra monoespaciada."""
        e = self.est[p.get('estilo', 'placa')]
        x, y = p['x'], p['y']
        w = ancho_texto(p['texto'], e['fam'], e.get('peso', 'n'), e['px']) + 28
        h = e['px'] * INTER + 8
        caja = (x, y, x + w, y + h)
        self.rect(caja, 'placa', rx=8, clase='placa')
        self.escribir((x + 14, y + 4, x + w - 14 + 1, y + h), p['texto'], p.get('estilo', 'placa'),
                      'placa', dueno=p.get('id'))
        self.registrar(p, caja)

    def p_tabla(self, p):
        """La tabla: cabecera y filas; la columna última es la del vector."""
        x0, y0, x1, y1 = p['caja']
        cols = p['columnas']
        hc = p['alto_cabecera']
        nf = p['filas']
        hf = (y1 - y0 - hc) / nf
        self.rect(p['caja'], 'tabla', 'tabla-borde', 4, clase='tabla')
        self.rect((x0, y0, x1, y0 + hc), 'tabla-cabecera', 'tabla-borde', 4, clase='tabla')
        xs = [x0]
        for c in cols:
            xs.append(xs[-1] + c['ancho'])
        for x in xs[1:-1]:
            self.trazo([(x, y0), (x, y1)], 'tabla-borde', 3, id='grilla')
        for k in range(1, nf):
            y = y0 + hc + k * hf
            self.trazo([(x0, y), (x1, y)], 'tabla-borde', 3, id='grilla')
        for k, c in enumerate(cols):
            if c.get('texto'):
                self.escribir((xs[k] + 12, y0, xs[k + 1] - 12, y0 + hc), c['texto'],
                              p.get('estilo', 'cuerpo'), 'tabla-cabecera', 'middle', 'centro',
                              p.get('id'))
        for k in range(nf):
            yc = y0 + hc + (k + 0.5) * hf
            self.glifo(xs[-2] + (xs[-1] - xs[-2]) / 2, yc, p['glifo_color'],
                       id='%s-glifo-%d' % (p.get('id', 'tabla'), k + 1))
        self.registrar(p, p['caja'])
        self.filas_y = [y0 + hc + (k + 0.5) * hf for k in range(nf)]

    def glifo(self, cx, cy, color, id=None):
        """Un vector: ocho celdas en fila."""
        g = self.d['figuras']['glifo']
        n, lado, sep = g['celdas'], g['lado'], g['separacion']
        w = n * lado + (n - 1) * sep
        x = cx - w / 2
        for k in range(n):
            self.rect((x + k * (lado + sep), cy - lado / 2, x + k * (lado + sep) + lado, cy + lado / 2),
                      color, clase='glifo')
        caja = (x, cy - lado / 2, x + w, cy + lado / 2)
        self.piezas.append({'t': 'glifo', 'id': id, 'caja': caja, 'pieza': {'color': color}})

    def p_glifo(self, p):
        self.glifo(p['cx'], p['cy'], p['color'], p.get('id'))

    def p_barra(self, p):
        """El permiso: barra llena entre la tabla y las ramas."""
        self.rect(p['caja'], 'barra', clase='barra')
        self.registrar(p, p['caja'])

    def p_casilla(self, p):
        x, y, l = p['x'], p['y'], p['lado']
        self.rect((x, y, x + l, y + l), 'blanco', 'tinta', 4, rx=4, clase='casilla')
        if p.get('tilde'):
            self.trazo([(x + l * 0.2, y + l * 0.52), (x + l * 0.42, y + l * 0.76), (x + l * 0.82, y + l * 0.22)],
                       'pregunta-verde', 7, id='tilde')
        self.registrar(p, (x, y, x + l, y + l))

    def p_escudo(self, p):
        """Lo que fija el código: escudo con su número."""
        x, y, w, h = p['x'], p['y'], p['ancho'], p['alto']
        d = ('M%g %g H%g V%g Q%g %g %g %g Q%g %g %g %g Z'
             % (x, y, x + w, y + h * 0.55, x + w, y + h * 0.85, x + w / 2, y + h,
                x, y + h * 0.85, x, y + h * 0.55))
        self.path(d, 'escudo', (x, y, x + w, y + h), clase='escudo')
        self.escribir((x, y + 2, x + w, y + h * 0.8), p['texto'], p.get('estilo', 'escudo'), 'escudo',
                      'middle', 'centro', p.get('id'))
        self.registrar(p, (x, y, x + w, y + h))

    def p_ficha(self, p):
        """Lo que se mide: ficha de borde punteado."""
        self.rect(p['caja'], 'blanco', 'tinta', 4, rx=6, guiones='4 10', clase='ficha')
        self.registrar(p, p['caja'])

    def p_sello(self, p):
        """SIN VERIFICAR: sello rayado de borde a trazos."""
        self.rect(p['caja'], 'url(#rayas)', 'tinta', 3, rx=4, guiones='12 8', clase='sello')
        self.registrar(p, p['caja'])

    def p_noes(self, p):
        """«Qué no es»: una cruz y el texto en gris."""
        x0, y0, x1, y1 = p['caja']
        e = self.est[p.get('estilo', 'noes')]
        c = e['px'] * 0.62
        cy = y0 + e['px'] * 0.62
        self.trazo([(x0, cy - c / 2), (x0 + c, cy + c / 2)], 'noes', 6, id='cruz')
        self.trazo([(x0, cy + c / 2), (x0 + c, cy - c / 2)], 'noes', 6, id='cruz')
        self.escribir((x0 + c + 18, y0, x1, y1), p['texto'], p.get('estilo', 'noes'),
                      p.get('fondo', 'fondo'), dueno=p.get('id'))
        self.registrar(p, p['caja'])

    def p_ilu(self, p):
        """ILUSTRATIVO: etiqueta amarilla con su rótulo."""
        x0, y0, x1, y1 = p['caja']
        self.rect(p['caja'], 'ilu', 'ilu-borde', 3, rx=6, clase='ilu')
        y = y0 + 10
        for t, est in p['textos']:
            y = self.escribir((x0 + 18, y, x1 - 18, y1), t, est, 'ilu', dueno=p.get('id'))
        self.registrar(p, p['caja'])

    def p_trazo(self, p):
        e = self.d['trazos'][p['estilo']]
        self.trazo(p['puntos'], e['color'], e['grosor'], e.get('guiones'), p.get('flecha', False), p.get('id'))

    def p_rect(self, p):
        self.rect(p['caja'], p['relleno'], p.get('borde'), p.get('grosor', 0), p.get('rx', 0),
                  clase=p.get('clase', 'forma'))
        self.registrar(p, p['caja'])

    # -- maquetación -------------------------------------------------------
    def maquetar(self):
        lz = self.d['lienzo']
        self.escribir((self.M, self.M, self.W - self.M, self.M + lz['alto_titulo']), self.h['titulo'],
                      'titulo', dueno='titulo')
        pie = self.d['pie'].format(n=self.n, total=self.total)
        e = self.est['pie']
        self.escribir((self.M, self.H - self.M - e['px'] * INTER, self.W - self.M, self.H - self.M), pie,
                      'pie', dueno='pie')
        for p in self.h['piezas']:
            getattr(self, 'p_' + p['t'])(p)
        return self

    # -- SVG ---------------------------------------------------------------
    def svg(self, ids_texto=False):
        def f2(v):
            return ('%.1f' % v).rstrip('0').rstrip('.')
        defs = ['<pattern id="rayas" patternUnits="userSpaceOnUse" width="20" height="20" '
                'patternTransform="rotate(45)"><rect width="20" height="20" fill="%s"/>'
                '<rect width="9" height="20" fill="%s"/></pattern>'
                % (self.color('blanco'), self.color('sin-verificar'))]
        colores = sorted({t['color'] for t in self.trazos if t['flecha']})
        for k, c in enumerate(colores):
            defs.append('<marker id="flecha%d" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.2" '
                        'markerHeight="3.2" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="%s"/></marker>'
                        % (k, c))
        out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
               % (self.W, self.H, self.W, self.H), '<defs>' + ''.join(defs) + '</defs>',
               '<rect x="0" y="0" width="%d" height="%d" fill="%s"/>' % (self.W, self.H, self.color('fondo'))]
        for r in self.formas:
            if r['tipo'] == 'rect':
                x0, y0, x1, y1 = r['caja']
                a = '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"' % (
                    f2(x0), f2(y0), f2(x1 - x0), f2(y1 - y0), f2(r['rx']), r['relleno'])
            else:
                a = '<path d="%s" fill="%s"' % (r['d'], r['relleno'])
            if r['borde']:
                a += ' stroke="%s" stroke-width="%s"' % (r['borde'], f2(r['grosor']))
                if r.get('guiones'):
                    a += ' stroke-dasharray="%s"' % r['guiones']
            out.append(a + '/>')
        for t in self.trazos:
            pts = ' '.join('%s,%s' % (f2(x), f2(y)) for x, y in t['puntos'])
            a = ('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"'
                 % (pts, t['color'], f2(t['grosor'])))
            if t['guiones']:
                a += ' stroke-dasharray="%s"' % t['guiones']
            if t['flecha']:
                a += ' marker-end="url(#flecha%d)"' % colores.index(t['color'])
            out.append(a + '/>')
        for k, t in enumerate(self.textos):
            a = '<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s"' % (
                f2(t['x']), f2(t['base']), FAMILIA[t['fam']], f2(t['px']), t['color'])
            if ids_texto:
                a += ' id="r%d"' % k
            if t['peso'] == 'b':
                a += ' font-weight="bold"'
            if t['italica']:
                a += ' font-style="italic"'
            if t['ancla'] != 'start':
                a += ' text-anchor="%s"' % t['ancla']
            out.append(a + '>%s</text>' % escape(t['texto']))
        out.append('</svg>')
        return '\n'.join(out) + '\n'


def cargar(ruta=DEF):
    with open(ruta, encoding='utf-8') as fh:
        return json.load(fh)


def maquetar(ruta=DEF):
    d = cargar(ruta)
    total = len(d['hojas'])
    return d, [Hoja(d, h, k + 1, total).maquetar() for k, h in enumerate(d['hojas'])]


def nombre_svg(n, raiz=RAIZ):
    return os.path.join(raiz, 'hoja-%02d.svg' % n)


def main():
    d, hojas = maquetar()
    for h in hojas:
        with open(nombre_svg(h.n), 'w', encoding='utf-8') as fh:
            fh.write(h.svg())
        print('hoja-%02d.svg: %d x %d px · %d formas · %d renglones · %d trazos'
              % (h.n, h.W, h.H, len(h.formas), len(h.textos), len(h.trazos)))


if __name__ == '__main__':
    sys.exit(main())
