Método: aplicador de 02-Pruebas, cierre de la cohesión (carta 037 §3.3), vuelta 1 · 2026-12-10 · Copia previa: `Notas/antes-cierre/U-N5.4.md` · Diff: `Notas/diffs/cierre-aplicador.diff`

## Hallazgos

1. **V5 `Pruebas.md`:L6719** (`b2428a1`, última `aa7a889`, EJ-N1.11). **No hace falta cambio en BR:** U-N5.7:L1045 ya cita `aa7a889`. R11: `git diff --quiet b2428a1 aa7a889 -- Ejemplos/01-Clean/EJ-N1.11-Esqueleto` da igual (md5 de `SALIDA.md` igual en las dos), y `git log -1` de la carpeta da `aa7a889`. **BLOQUEO (armador):** el rojo lo pone `armar.py`, `revisiones()` (L401-L423). Toma la ruta que empieza más cerca del hash: `EJ-N3.16-DTO-Y-Mapeo/` (+21 caracteres, contra −65 de EJ-N1.11). Su última es `b2428a1`, y así reescribe `aa7a889` → `b2428a1`. Si el script no prefiere la ruta anterior al hash, el próximo armado vuelve a dar rojo. Es archivo del armador.
2. **V1 `Pruebas.md`:L3782** («la 1234»). No es de esta pieza: tiene dueño controles (relevamiento §4).
3. **V5 sin carpeta** (L1689, L1730 y L1732) y **externa SIN VERIFICAR** (L7012, `microsoft/vstest` `7ab575f`): V5 no los cuenta como rojo y no están en la lista. Sin cambio.
4. **D27, U-N5.4 L440: aplicado.** El extracto de «La corrida en verde» (L434-L470) pasa del paso 5 al **paso 12b** de `EJ-N5.8/SALIDA.md` (en `00047e9`). Cambian el motivo de `[Explicit]` («…y pide acceso a Docker.»), los tiempos (10, 22, <1 y <1 ms) y el `Total time` (4.7751). Control: cada renglón del extracto que no es `[…]` está literal en la salida del 12b (`grep -xF`, 0 faltantes). La tabla de L522 («paso 5») queda: compara resultados, y son los mismos en 5 y 12b.
5. **D28 a D30:** no le dan nada a esta pieza. Busqué «0 avisos» contra los `NU1903` de EJ-N4.19 (D27) con `grep -n '0 avisos\|sin avisos\|0 Warning\|EJ-N4.19\|NU190' U-N5.*.md`: ninguna línea nombra EJ-N4.19.
6. **Filas «hecho, 1398»** de `Corridas-Pendientes.md` para la guía 2 (G2-1, 6, 8, 9, 11, 12, 13 y 16): sus capítulos ya dicen lo de la corrida (U-N5.8 L219, L365 y L462; U-N5.4 L1664; U-N5.5 L307 y L593; U-N5.2 L245 y L414; U-N5.7 según g2b). G2-8: L1430 no contradice. Sin cambio. G3-Pruebas es de la guía 3.
7. **`Cierre.vis.md`, «No abiertas»:** «Ninguna». No hay nada que marcar SIN VERIFICAR.
8. **R6 y R2:** no hay «quien pidió» en los capítulos ni en `Plantillas/` (sólo en `Trazado.md`, que es bitácora). V1 no da anclas a la vista en esta pieza.

Observación, fuera de la lista: el 12b trae `NU1902` (Identity 10.0.12); U-N5.4 L1546 muestra `0 Warning(s)` de otro paso.

## Excepciones de V5

Ninguna. Esta pieza no conserva ninguna revisión vieja por R11.

## Porcentaje por capítulo (contra `antes-cierre/`)

| Capítulo | Cambio | Fuera de las decisiones exceptuadas |
| --- | --- | --- |
| U-N5.4 | 0,029 % (38 de 132.573 caracteres), todo D27 | 0 % |
| U-N5.1 a U-N5.3, U-N5.5 a U-N5.8, 00-Frontmatter, Plantillas | 0 % | 0 % |

Sin filas nuevas en `Corridas-Pendientes.md`. No se tocaron `RG/`, `ART` ni los protegidos. Sin commit.
