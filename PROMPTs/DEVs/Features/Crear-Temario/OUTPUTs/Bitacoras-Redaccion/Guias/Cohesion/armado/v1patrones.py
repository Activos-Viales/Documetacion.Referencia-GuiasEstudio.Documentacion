"""Patrones de la regla 1 (carta 037 §2) y de V1 del despacho 1163 §4, para el
control propio del armado. El verificador global (§3.7) escribe los suyos."""
import re

PATRONES = [
    ('ancla', re.compile(r'\b[A-Z][A-Za-z0-9-]*:L\d+')),
    ('ancla', re.compile(r'\bART L\d+')),
    ('ruta de bitácora', re.compile(r'(?<![\w.])(BR|CT|EXP1|EXP2|LAM|COH)/')),
    ('carta', re.compile(r'\bcartas? (\d{3}|`?EXP)', re.I)),
    ('fase', re.compile(r'\bfases? \d{4}\b', re.I)),
    ('presidencia', re.compile(r'presidencia', re.I)),
    ('quien pidió', re.compile(r'\bquien pidió', re.I)),
    ('revisión pendiente', re.compile(r'revisión pendiente', re.I)),
    ('SDD estándar', re.compile(r'SDD estándar', re.I)),
    ('estándar de la industria', re.compile(r'estándar de la industria', re.I)),
    ('del PO', re.compile(r'\bdel PO\b')),
]


def hallar(texto):
    """[(clase, n.º de renglón, fragmento)]"""
    out = []
    for clase, r in PATRONES:
        for m in r.finditer(texto):
            ln = texto.count('\n', 0, m.start()) + 1
            out.append((clase, ln, texto[max(0, m.start() - 40):m.end() + 30].replace('\n', ' ')))
    return out
