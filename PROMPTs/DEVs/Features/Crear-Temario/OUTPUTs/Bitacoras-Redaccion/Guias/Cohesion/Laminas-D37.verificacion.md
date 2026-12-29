# D37 · verificación (ver) · 2026-12-11 00:06 · HECHO; ROJO en LC-00

**Al empezar (00:02):** HEAD `9bf0c52`; status: 23 M, los 16 del armado y los 7 de la presentación. Ningún V015 «EN CURSO».

| Control | Recuento sobre RG/ | Falla plantada · vacía | Veredicto |
|---|---|---|---|
| V1 | 5079 archivos; 0 (12 por excepción) | 0→4, con renglón; D14-D19, D11 ×2 · rojo | VERDE |
| V2 | 0 por clase (3 por D13) | 0→4; D13 ×2 · rojo | VERDE |
| V3 | 0 hallazgos | 0→6 · rojo | VERDE |
| V4 | 618 docs, 12337 enlaces; 0 rotos, 0 ids repetidos | 38→42 · rojo | VERDE |
| V5 | 1001 citas, 0 rojas (9 por D10) | 0→2; D10 · rojo | VERDE |
| V6 | 442 ids; 0 huecos (6 por D7) | 0→2; V6-id · rojo | VERDE |
| V7 | 102 capítulos; 0 rojos | 0→1 · rojo | VERDE |
| V8 | 6/6 rutas, 41 enlaces; CHANGELOG 0 rotos | 28→31 · rojo | VERDE |
| V9 | 7 preguntas, 0 rojos | 0→2 · rojo | VERDE |

`probar.py`: PASA en 16 de 16.

**Láminas** (`verificar_todas.py`): LG-01, LG-02 y LG-05 en verde; `--vacia`, rc 1 en las tres. Fallas plantadas en copias `.prueba-d37`, ya borradas, rc 1 y nombradas: LG-01 «cita el trazado: «Hilo n (trazado §6)»»; LG-02 «12. sin trazado ROJO»; LG-05 «13 antes: U-N8.0 … pide U-N7.3». SVG y PNG iguales en LAM y RG. Miré U-N8.1, U-N8.2, X4b y «Hilo n»: se leen bien. Las 152 líneas que suma el diff de RG no tienen «trazad», bitácora ni infraestructura.
**Presentación** (`verificar.py`): rc 0, «RESULTADO: ok». Miré 05 y 29: se leen bien.

## Hallazgos rojos (D37, sin hacer)
1. `02-Mapa-Conceptual/LC-00.svg:L460`: «7 guías · 2 complementos · 91 unidades», contra `README.md:L72`: «ocho guías… 98». Lo arregla `Laminas/LC-00-Conjunto/` (definición y Generadores); BLOQUEO por falta de lugar (lc00).
2. `02-Mapa-Conceptual/README.md:L87`: «5 · Desarrollo con SDD»; la tabla no tiene la 8, y L106 dice «Lo usan las guías 1, 2, 3, 5 y 7» (la ampliación pide «…7 y 8»). Lo arregla `Piezas/02-Mapa-Conceptual/README.md`, con la LC-00.
3. `Laminas/LC-00-Conjunto/Generadores/verificar_lc00.py:L54`: las cifras siguen copiadas («7 guías», «91 unidades»), y la ampliación pide leerlas del temario (R2). Se arregla en ese archivo.
4. `Presentaciones/Presentacion-001/Guion.md:L37` dice «ocho… noventa y ocho», y los recortes de LC-00 siguen mostrando 7 y 91. Lo arregla `recortes.py`, después de 1.

## Para la presidencia
- De lc00, lgs y pres: la insignia N9 en G5; LG-02 X4b dice «A CONSTRUIR» y T-N5.4.2, «construido»; `Marco` L197 llega hasta la guía 7; la agenda no incluye la 8.
