#!/usr/bin/env python3
"""V3 · Ningún secreto en RG/: tokens, claves, URL con usuario y datos personales (carta 037 §3.7).

Patrones de tokens tomados de la configuración oficial de gitleaks
(https://raw.githubusercontent.com/gitleaks/gitleaks/master/config/gitleaks.toml, leída el 2026-12-10):
github-pat, github-fine-grained-pat, github-oauth (y los prefijos ghu_/ghs_/ghr_ de la misma familia),
aws-access-token, private-key, slack-bot-token, anthropic-api-key, gcp-api-key y jwt.
Propios del verificador (R4: probados con su falla plantada):
- URL con usuario: esquema://usuario[:clave]@host;
- asignación de clave (password, secret, token, api_key…) con valor de alta entropía
  (≥ 16 caracteres y ≥ 3,5 bits por carácter): rojo. La de valor bajo (p. ej. «postgres») se cuenta
  aparte como «clave de ejemplo» y no da rojo: es lo esperado en un ejemplo local;
- correo: rojo salvo dominios reservados para ejemplos (RFC 2606), de respuesta automática o
  direcciones de rol de una organización (contact@, support@…), que no son de una persona;
- CUIT/CUIL (nn-nnnnnnnn-n): rojo.
Salida: archivo, renglón y clase; el valor sale enmascarado. Lista de patrones vacía: rojo.
"""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun_v import (ROJO, VERDE, archivos, args, leer, renglon, terminar)  # noqa: E402

TOKENS = [
    ('token de GitHub', re.compile(r'\bgh[pousr]_[0-9a-zA-Z]{36}\b')),
    ('token de GitHub', re.compile(r'\bgithub_pat_\w{82}')),
    ('clave de AWS', re.compile(r'\b(?:A3T[A-Z0-9]|AKIA|ASIA|ABIA|ACCA)[A-Z2-7]{16}\b')),
    ('clave privada', re.compile(r'-----BEGIN[ A-Z0-9_-]{0,100}PRIVATE KEY(?: BLOCK)?-----')),
    ('token de Slack', re.compile(r'\bxox[bpas]-[0-9]{10,13}-[0-9A-Za-z-]+')),
    ('clave de Anthropic', re.compile(r'\bsk-ant-(?:api|admin)\d{2}-[a-zA-Z0-9_\-]{80,}')),
    ('clave de OpenAI', re.compile(r'\bsk-(?:proj|svcacct|admin)-[A-Za-z0-9_-]{40,}')),
    ('clave de Google', re.compile(r'\bAIza[\w-]{35}\b')),
    ('JWT', re.compile(r'\bey[a-zA-Z0-9]{17,}\.ey[a-zA-Z0-9/\\_-]{17,}\.[a-zA-Z0-9/\\_-]{10,}')),
    ('URL con usuario', re.compile(r'\b[a-z][a-z0-9+.-]{1,15}://[^\s/:@"\'`<>()]+(?::[^\s/@"\'`<>()]*)?@[A-Za-z0-9.-]+')),
    ('CUIT/CUIL', re.compile(r'\b(?:20|23|24|27|30|33|34)-\d{8}-\d\b')),
]
ASIGNACION = re.compile(
    r'(?i)\b[\w.-]{0,30}(?:passw(?:or)?d|secret|secreto|token|api[_-]?key|apikey|access[_-]?key|client[_-]?secret)'
    r'[\w.-]{0,20}[ \t]*(?:[:=]|=>|:=)[ \t]*["\']?([^\s"\'`,;<>{}()&]{4,})')
CORREO = re.compile(r'\b[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)\b')
DOMINIOS_EJEMPLO = re.compile(
    r'(?:^|\.)(?:example\.(?:com|org|net)|example|test|invalid|localhost|users\.noreply\.github\.com|'
    r'noreply\.github\.com|noreply\.anthropic\.com|ejemplo\.(?:com|org|gob\.ar|local)|local|localdomain)$', re.I)
DOMINIO_REAL = re.compile(r'\.(?:com|org|net|ar|io|dev|edu|gov|gob|es|uy|cl|mx|br|co)$', re.I)
# lo que parece correo y no lo es: paquete@versión, imagen@sha256, usuario@host de un ejemplo de ssh
# dirección de rol de una organización (no es dato de una persona)
ROL = re.compile(r'(?i)(?:contact|info|support|soporte|hello|hola|security|noreply|no-reply|admin|webmaster|press)@')
NO_CORREO = re.compile(r'@(?:\d|sha256|latest|v\d)')


def entropia(s):
    if not s:
        return 0.0
    n = len(s)
    return -sum(c / n * math.log2(c / n) for c in (s.count(x) for x in set(s)))


def enmascarar(v):
    return v[:3] + '…' + ('(%d)' % len(v))


def main():
    raiz, vacia, salida = args()
    tokens = [] if vacia else TOKENS
    if not tokens:
        terminar('V3', ROJO, 'lista de patrones vacía: el control no mira nada', {'hallazgos': []}, salida)
    lst = archivos(raiz)
    if not lst:
        terminar('V3', ROJO, 'ningún archivo que revisar en la raíz', {'hallazgos': []}, salida)
    hall, ejemplo, correos_ej = [], {}, 0
    for rel in lst:
        t = leer(os.path.join(raiz, rel))
        for clase, r in tokens:
            for m in r.finditer(t):
                hall.append({'archivo': rel, 'L': renglon(t, m.start()), 'clase': clase,
                             'valor': enmascarar(m.group(0))})
        for m in ASIGNACION.finditer(t):
            v = m.group(1)
            if v.startswith(('$', '%', '{{', '<', '[', '*', '/')) or v.lower() in ('null', 'none', 'true', 'false'):
                continue
            # palabras en minúscula unidas por guiones («solo-prueba»): valor de ejemplo legible
            if re.fullmatch(r'[a-z0-9]+(?:[-_][a-z0-9]+)+', v):
                ejemplo[rel] = ejemplo.get(rel, 0) + 1
                continue
            if len(v) >= 16 and entropia(v) >= 3.5 and not re.fullmatch(r'[A-Za-z_.:-]+', v):
                hall.append({'archivo': rel, 'L': renglon(t, m.start()), 'clase': 'clave en asignación (alta entropía)',
                             'valor': enmascarar(v)})
            else:
                ejemplo[rel] = ejemplo.get(rel, 0) + 1
        for m in CORREO.finditer(t):
            dom = m.group(1)
            if NO_CORREO.search(m.group(0)) or not DOMINIO_REAL.search(dom):
                continue
            if DOMINIOS_EJEMPLO.search(dom) or ROL.match(m.group(0)):
                correos_ej += 1
                continue
            hall.append({'archivo': rel, 'L': renglon(t, m.start()), 'clase': 'correo',
                         'valor': enmascarar(m.group(0)) + '@' + dom})
    por_clase = {}
    for h in hall:
        por_clase[h['clase']] = por_clase.get(h['clase'], 0) + 1
    res = '%d archivos; %d hallazgos %s; %d asignaciones de clave de ejemplo en %d archivos; %d correos de ejemplo' % (
        len(lst), len(hall), por_clase or '', sum(ejemplo.values()), len(ejemplo), correos_ej)
    terminar('V3', ROJO if hall else VERDE, res,
             {'archivos': len(lst), 'por_clase': por_clase, 'hallazgos': hall,
              'claves_de_ejemplo_por_archivo': ejemplo, 'correos_de_ejemplo': correos_ej}, salida)


if __name__ == '__main__':
    main()
