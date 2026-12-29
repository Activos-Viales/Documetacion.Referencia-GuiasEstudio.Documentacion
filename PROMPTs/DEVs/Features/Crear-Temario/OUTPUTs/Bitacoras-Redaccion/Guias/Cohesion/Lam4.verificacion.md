# Lam4 · verificación (ver) · 2026-12-12 08:38–08:45 · HECHO; ROJO en probar.py

**Al empezar:** HEAD `68cd591`; status: 29 M y 1 ??, los 16 del armado y los 14 de la presentación (sus notas). Al cerrar, igual. Temario: 98 unidades, 8 en G7, 7 en G8 (U-N13.8 sin enlace, L454).

| Control | Recuento sobre RG/ | Falla plantada (probar.py) · vacía | Veredicto |
|---|---|---|---|
| V1 | 5079 archivos; 0 (12 por excepción) | 0→4; D14-D19, D11 ×2 · rojo | VERDE |
| V2 | 0 por clase (3 por D13) | 0→4; D13-otro rojo; **D13-copia no** · rojo | VERDE |
| V3 | 0 hallazgos | 0→6 · rojo | VERDE |
| V4 | 618 docs, 12338 enlaces; 0 rotos | 38→42 · rojo | VERDE |
| V5 | 1001 citas, 0 rojas (9 por D10) | 0→2; D10 · rojo | VERDE |
| V6 | 442 ids; 0 huecos (6 por D7) | 0→2; V6-id · rojo | VERDE |
| V7 | 102 capítulos; 0 rojos | 0→1 · rojo | VERDE |
| V8 | 6/6 rutas, 41 enlaces | 28→31 · rojo | VERDE |
| V9 | 7 preguntas, 0 rojos | 0→2 · rojo | VERDE |

`probar.py`: rc 1, PASA 15 de 16. A mano, en `base/`, la copia del renglón de hoy (L180) al final del guion: V2 rc 1, «Guion.md L283». V2 está bien; la prueba quedó vieja.

**Láminas** (`verificar_todas.py LC-00-Conjunto LG-02-Pruebas LG-05-Desarrollo-Con-SDD`): salida 0 en las tres; `--vacia`, salida 1 en las tres. Copias `.prueba-lam4`, ya borradas, rc 1: LC-00 «OBRADOR no dice «117 con su salida»» y «G5 lleva la insignia N9…»; LG-05 «U-N8.4: la fila del temario pide U-N5.5…» y «U-N8.1: … pide U-N9.1, que la fila del temario no pone ahí»; LG-02 «X3 sin ILUSTRATIVO ni fuente». SVG y PNG de RG = LAM (cmp). Miré la satélite, la leyenda, el obrador, U-N8.4 y X2: se leen. Lo que suma el diff de RG (436 renglones): 0 términos de bitácora, 0 de la lista privada, 0 IP.
**Presentación** (`verificar.py`): rc 0, «RESULTADO: ok». Miré 17a y 04: se leen.

## Hallazgos rojos
1. `armado/verificar/probar.py:L201`: `l176 = …split('\n')[175]` toma un renglón fijo; con el minuto de la guía 8, el exceptuado D13 pasó de L176 a L180 y D13-copia planta un renglón sin término. Lo arregla `probar.py`: buscar el renglón por la huella de `EXC_D13` de `V2_privados.py`, no por número.

## Para la presidencia
- `verificar_lg02.py` no ve un ejemplo marcado «A CONSTRUIR» que tiene SALIDA.md (copia con X2 así: ningún rojo). Hoy LG-02 está bien (EJ-N5.7 a 5.13 con salida, «existente»; N7 sigue a construir), pero nada lo cuida.
- Siguen las de lc00, txt y pres; `02-Mapa-Conceptual/README.md:L209` cita el temario 2.1.2.
