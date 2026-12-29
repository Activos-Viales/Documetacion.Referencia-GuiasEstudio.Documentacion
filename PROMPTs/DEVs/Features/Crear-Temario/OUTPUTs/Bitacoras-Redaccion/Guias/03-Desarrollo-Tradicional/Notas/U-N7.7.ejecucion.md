# U-N7.7 · ejecución (fase 1151, 2026-12-09)

Ejecutor del capítulo 6 de la guía 3. Sin contenedores (despacho, decisión 6): ningún turno pedido ni usado.

| Ejemplo | Estado | Dónde | Turno |
| --- | --- | --- | --- |
| EJ-N7.10 | AC, construido y verificado como documento | `RG/Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/`: `README.md`, `Plan-Por-Horas-Porcion-B.md` (13.741 car.), `Contraejemplo.md`, `SALIDA.md` | ninguno: `grep` y `python3 -I` en el host, 14:36 |

Fila sumada en `RG/Ejemplos/README.md`. No va a `Ejemplos.sln`.

**Qué trae, para la mesa de escritura** (por tema):
- T-N7.7.1: tabla de hitos (§4): Encuentros 16/32/51/60 y contrastes 32/36/45, cada uno con lo que se comprueba; `milestone` de `0s`; la reserva es barra, no hito.
- T-N7.7.2: cita textual del Plan §7 («No tiene fechas…», `FPT:L821-L823`); tabla de horas (`PC:L378-L389`); `gantt` con `dateFormat X`, `axisFormat %s`, `tickInterval 10second`, la forma de la Figura 2 del Plan (`FPT:L827-L850`).
- T-N7.7.3: D-1 a D-4 (D-4 = tramo de A a las 39 h, `FPT:L1868-L1874`), quién espera a B (C), R-1 a R-5 del Anexo F (`FPT:L2077`, `L2081`, `L2092`, `L2086`, `L2108`) con el hito donde se mira; traslado del D.4 (`FPT:L1946-L1952`).
- Evaluación (punto 6 de `PA:L239`): §6, seguimiento a las 41 h ILUSTRATIVO con `done`/`active`/`crit` y un registro de avance con la forma de D.1 (`FPT:L1728-L1731`); responde las dos preguntas guía de N7 §4 (próximo contraste 45 h; el atraso frena a C).
- Falla provocada: `Contraejemplo.md` (fechas, hito de `1d`, riesgo como barra); `SALIDA.md` §3 y §4 la encuentran.

**Pasos con orden** (carta 026, l. 11): la sección 7 del documento da los cinco pasos para el plan propio; la verificación se reproduce con las órdenes de `SALIDA.md`.

**Fuentes y revisión.** `FPT` = `Final-Plan-Trabajo.md`, último commit del archivo `fbc6653` (2026-11-19); repo en `e8efd8c`. En `RG/` el Plan se cita por sección, sin ruta ni repo. Figura 2 exportada vista: eje de 0 a 60.

**SIN VERIFICAR:** el dibujo de los dos `gantt` (se captura en la 1165). Riesgo para esa captura: la documentación de mermaid (https://mermaid.js.org/syntax/gantt.html, 2026-12-09) lista `X` en `dateFormat` pero no `%s` en `axisFormat` (sí lo define d3-time-format: «seconds since UNIX epoch», https://d3js.org/d3-time-format); un informe de terceros (gitlab.eclipse.org, aidge_core MR 24) dice que tras una actualización `%s` mostró «0 ms». Si el eje sale mal, la captura anota la versión de mermaid y BLOQUEO para la presidencia.

**Decisiones técnicas (se avisan):** porción B (bacheo, E2), porque su dependencia del tramo de A muestra E1 → E2; el reparto 36-39/39-45/45-49 se deduce del D.2 y no va ILUSTRATIVO; los contrastes 36 y 45 sin participantes («en §7 y D.4 el Plan no le fija»).

`docker ps --filter name=guias-`: nada mío; corren `guias-g7-1155-*` (fase 1155), no se tocan.
