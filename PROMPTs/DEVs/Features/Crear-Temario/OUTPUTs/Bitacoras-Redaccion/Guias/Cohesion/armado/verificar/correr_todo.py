#!/usr/bin/env python3
"""Corre V1 a V9 sobre RG/ y deja salida/V<n>.json y salida/resumen.json (carta 037 §3.7).
Uso: python3 correr_todo.py   (sin argumentos; RG/ sólo se lee)"""
import json
import os
import subprocess
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
res = {}
for n in range(1, 10):
    script = [f for f in sorted(os.listdir(AQUI)) if f.startswith('V%d_' % n) and f.endswith('.py')][0]
    t0 = time.time()
    r = subprocess.run([sys.executable, os.path.join(AQUI, script)], capture_output=True, text=True)
    res['V%d' % n] = {'orden': 'python3 %s' % script, 'salida': r.returncode,
                      'veredicto': {0: 'VERDE', 1: 'ROJO', 2: 'BLOQUEO'}.get(r.returncode, 'ERROR'),
                      'resumen': (r.stdout or r.stderr).strip()[-600:], 'segundos': round(time.time() - t0, 1)}
    print(res['V%d' % n]['resumen'])
json.dump(res, open(os.path.join(AQUI, 'salida', 'resumen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
