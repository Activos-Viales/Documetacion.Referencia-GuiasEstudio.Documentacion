Método: verificador global del cierre, vuelta 1 (carta 037 §3.7) · 2026-12-10 · RG en `3990f2f` más 64 cambios sin commit

# Cierre: verificación, vuelta 1

Órdenes: `python3 correr_todo.py` y `python3 probar.py <tmp>` (`armado/verificar/`). Antes, V5 suma `EXC_D10`: las 9 citas de «Excepciones de V5» de `Notas/Cierre.aplicacion-1.md` (guía 1: 2, guía 6: 3, Entorno: 4), por archivo, revisión y trozo literal. Diff: `diffs/cierre-verificador-1.diff`. `probar.py` pasa 16 de 16; la nueva prueba `V5+D10` da verde con el trozo y rojo con el renglón cambiado.

| Control | Recuento | Falla plantada (base → plantada) · lista vacía | Veredicto |
| --- | --- | --- | --- |
| V1 | 5.079 archivos; 1 (12 por excepción D11) | rojo, 190 → 194 · rojo | ROJO |
| V2 | 0 (3 por excepción D13); 26 repos con respaldo | rojo, 0 → 4 · rojo | VERDE |
| V3 | 0 | rojo, 0 → 6 · rojo | VERDE |
| V4 | 12.332 enlaces; 0 rotos, 0 `<a id>` repetidos | rojo, 40 → 44 · rojo | VERDE |
| V5 | 986 citas; rojo 8; 3 por excepción D10; 6 excepciones sin cita en RG | rojo, 0 → 2 · rojo | ROJO |
| V6 | 442 ids; 0 huecos (6 de la guía 7 parte 2, D7) | rojo, 1 → 3 · rojo | VERDE |
| V7 | 102 capítulos; 49 secciones > 30.000 (21 > 40.000) | rojo, 3 → 4 · rojo | VERDE (alarma, D20) |
| V8 | 6 de 6 rutas; CHANGELOG 46 enlaces, 0 rotos | rojo, 25 → 28 · rojo | VERDE |
| V9 | 7 preguntas, 0 rojos | rojo, 0 → 2 · rojo; sin archivo: BLOQUEO | VERDE |

## Hallazgos rojos

Rutas relativas a `RG/Guias/`. A1 = `01-…/Arquitectura-NET-Clean-1-Clean-Y-Arranque.md`, A2 = `…-2-Persistencia-EF-Core.md`, A3 = `…-3-API.md`, EN = `Complemento-Entorno-Contenedores-Git-CI/…md`.

**V1 (1).** `02-Pruebas/Pruebas.md`:L3782, «su Chromium es la revisión que pide la 1.62.0, la 1234»: clase «fase (número suelto)». Es la revisión de Chromium (`EJ-N5.3/SALIDA.md`:L11), pero se lee como fase. Origen: `BR/Guias/02-Pruebas/U-N5.5.md`:L169. Lo arregla la guía 2 («la revisión 1234 de Chromium»).

**V5 (8): el armado asocia mal la revisión.** `armar.py`, `revisiones()`, asigna a cada «revisión `h`» la carpeta cuyo inicio está más cerca, que suele ser la ruta que sigue y no la que la precede. En BR las 8 están bien:
- A1:L229 (`EJ-N2.14`, `b2428a1`; BR U-N1.0:L152 dice `883da15`);
- A2:L2733 (`EJ-N2.14`, `aa7a889`; U-N2.7:L766, `883da15`);
- A2:L3508 y A2:L3914 (`EJ-N2.8`, `aa7a889`; U-N2.3:L305 y L711, `264647b`);
- A2:L4622 (`EJ-N2.16`, `883da15`; U-N2.8:L707, `aa7a889`);
- A3:L664 (`EJ-N3.3` y `EJ-N3.2`, cruzadas; U-N3.1:L609);
- `02-Pruebas/Pruebas.md`:L6719 (`EJ-N1.11`, `b2428a1`; U-N5.7:L1045, `aa7a889`).

Dueño: armado.

**V5, alarma: el armado borra lo que D10 conserva (6 excepciones sin cita).** El mismo `revisiones()` pasa a la última revisión las citas que R11 y D10 mandan dejar, y el texto queda falso:
- EN:L1979: «se transcriben como están en la revisión `fa24733`; después ID-1 les sumó […] (revisión `fa24733`)»;
- EN:L2557: ID-1 «en la revisión `bb0be81`» (BR `95c5fdd`);
- EN:L1031: «Se corrió el 2026-12-09 sobre la revisión `00047e9`», un commit del 10/12 (BR `79d501f` y `329bfb0`);
- EN:L1208 (`00047e9`, BR `329bfb0`);
- A2:L2733 y A2:L5319: `EJ-N2.15` (`aa7a889`, BR `8c59f17`).

V5 no lo ve, porque la cita queda «última». Dueño: armado. El arreglo es que `revisiones()` respete `EXC_D10` o la ruta que precede.

Sin corridas pendientes nuevas. Ningún BLOQUEO.
