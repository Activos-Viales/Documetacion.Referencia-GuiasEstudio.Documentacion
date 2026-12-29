# Costura G3-b · ejecutor (fase 1328, 2026-12-09)

Capítulos U-N7.6, U-N7.7 y G3-Pruebas. Lista: `Pendientes-Presidencia-G3.md` («Para la 1328») y los «pendiente de corrida» de sus `*.aplicacion.md`. Sin turno ni contenedores: `grep`, `sed`, `awk` y `python3` 3.13.5 en el host, como en la 1151.

| Pendiente | Estado |
| --- | --- |
| U-N7.7 H1: el programa compara cada hito con su rótulo | **Hecho.** El programa nuevo está en `SALIDA.md`. Misma tabla, más cada hito contra su rótulo y «hitos fuera de su hora: N; m4 a las 60». La suma queda última y con otros nombres no se calcula. Resultado: 0 y `m4` a las 60. En el capítulo se pegó el tramo, se dijo que la falla 5b la encuentra y se ajustaron el párrafo de la parte 4 («El programa lo dice…») y las Fuentes de T-N7.7.2 («2, 5 y 5b»). |
| U-N7.7 H4: verificaciones 10 a 12, `python3 --version` y la orden del capítulo | **Hecho.** Verificación 0: Python 3.13.5. La 5 copia el programa de `SALIDA.md` a `simular.py`, lo corre con la orden del capítulo `python3 -I - Plan-Por-Horas-Porcion-B.md < simular.py` y después lo borra. 10: contrastes a 32, 36 y 45 h en el rótulo. 11: «Qué se comprueba» lleno en los 6 hitos. 12: un solo `after` a otra porción (`b1 after ma`), con su fila D-4; R-1 a R-5 tienen efecto, hito y mitigación. Corrida entera rehecha (20:28) en lugar de la de 14:36: la 1 a 4 y la 6 a 9 dan lo mismo, byte a byte, y se reproduce desde la `SALIDA.md` final. |
| U-N7.7 H3 en `RG/`: `README.md` y la línea 98 del plan | **Hecho.** Se cambió la línea 98 («la flecha `after`» pasa a «se ve por su posición, no por una flecha»). También la línea 78, que hace la misma afirmación («`after` dibuja la dependencia»): ahora coincide con la decisión de forma que copia el capítulo, en su l. 259. Se corrigieron además el `README.md` del ejemplo y la fila de EJ-N7.10 en `Ejemplos/README.md` («dibujada con `after`»). Los dos `gantt` del capítulo son iguales a los del plan (`cmp`). |
| G3-Pruebas: ver fallar TC-203, TC-205, TC-206 y TC-207, en la `SALIDA.md` de EJ-N5.9 | **No hecho, porque es de otra pieza** (carta 039 §1: se anota y no se toca). EJ-N5.9 es de U-N5.6 y U-N5.7 (G2-c), y a las 20:28 lo estaba editando la guía 2. **Riesgo:** `Pendientes-Presidencia-G2.md` no lo recoge (`grep TC-203`: 0), así que puede quedar sin dueño. Cuando se registre, en G3-Pruebas pasan a «sí» las filas HC-2.3, HC-2.4 y HC-2.5 de la tabla 8.1 y el párrafo de 8.4 (l. 113). Mientras tanto siguen SIN VERIFICAR. |
| U-N7.6 | **Nada que correr.** No tiene filas «Para la 1328» y su aplicación dice «Pendiente de corrida: ninguno». Render del mermaid: 1165. |

**Prueba aislada del programa (sobre copias en memoria):**

| Caso | Programa viejo | Programa nuevo |
| --- | --- | --- |
| `b1 after t5b` (barras solapadas) | 60 | 3 hitos MAL (`mb` 42, `m3` 48, `m4` 57) |
| Ids `c0`–`c2` | `KeyError: 'b0'` | Hitos bien; la suma no se calcula |
| Reserva de `0s` | — | `m3` 49 y `m4` 58 MAL |

**Qué pasaría (R2).** Un plan con el rótulo mal escrito y la hora mal puesta, de modo que coincidan, pasa la 5. Lo frenan la 6 y la 10, que fijan las horas del Plan en los rótulos. La 11 y la 12 miran que la casilla esté llena, no lo que dice (lo aclara `SALIDA.md`).

**Caracteres.** U-N7.7 pasa de 47.352 a 47.866 (+514, todo en T-N7.7.2, que queda en 15.384). `SALIDA.md` pasa de 9.391 a 14.865 bytes.

`docker ps --filter name=guias-`: nada mío. Corren `guias-g2a-*`, `guias-g6e-sdk0` y `guias-id1-i5-migrar`, que no se tocaron.
