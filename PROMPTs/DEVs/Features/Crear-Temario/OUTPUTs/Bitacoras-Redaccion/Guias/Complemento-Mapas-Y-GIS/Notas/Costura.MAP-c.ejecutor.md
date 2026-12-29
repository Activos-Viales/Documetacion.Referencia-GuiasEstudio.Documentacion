Método: ejecutor de corridas (carta 039 §2.1; despacho 1328), fase 1328, grupo MAP-c
Fecha: 2026-12-09 · Quién: ejecutor de MAP-c (U-N9.4 y U-N9.5)

# MAP-c · ejecutor

Lista: `Pendientes-Presidencia-MAP.md`, «Para la 1328», filas de U-N9.4 y de U-N9.3 a U-N9.5. Las `aplicacion.md` sólo suman el hallazgo 2 de U-N9.4, que ya está en la lista. `RG/` = `Ejemplos/Complementos/Mapas/` y `Integracion/ID-3-…`.

| # | Pendiente | Estado |
| --- | --- | --- |
| 1 | EJ-N9.6, F1, paso 3, lado .NET: `dotnet run` a `.capa-invertida.geojson` con el cambio del paso 2 | **Hecho.** Turno 1466, `dotnet/sdk:10.0.403`, rc 0: 3 tramos y 2 bacheos, `head` con `-34.6, -58.4`. Al restituir: `diff` rc 0 y 5 de 5 pruebas. Pegado en `SALIDA.md` §4 y en el capítulo (paso 3), con la salida. |
| 2 | EJ-N9.6, F1, paso 3, lado Node: las copias, `npm test` y la vuelta atrás | **BLOQUEO, turno 1478**: 20 min en cola (de 20:49 a 21:09; i9dev con carga 24,7 de 24) y cancelado (carta 019 §7). En el capítulo, las copias siguen SIN VERIFICAR, con `head`, `npm test` y `cmp` del apartado 2. Se borró `.capa-invertida.geojson`. |
| 3 | `SALIDA.md` L32 (`.capa-invertida` «en lugar del fixture») | **Hecho.** Ahora dice lo que pasó: en los apartados 1 y 2 la capa se puso en lugar de `fixture/capa.geojson` y se restituyó, sin registrar las copias; el §4 da el lado .NET con las órdenes de la guía. |
| 4 | `SALIDA.md` L54 (`crs`) | **Hecho.** Lo quitado es declarar otro SRC (§4, cita literal) y, del Apéndice B.1, «the "crs" member of [GJ2008] is no longer used». Abierta hoy: rfc-editor.org/rfc/rfc7946.txt. |
| 5 | `SALIDA.md` L128 (`"tipo":rc: 0`) | **Hecho.** Salto de línea antes de `rc: 0`. Además, de forma: L527 y L599 tenían el cierre de bloque pegado a la fecha (`…+00:00```), y eso rompía el bloque: se separó. |
| 6 | U-N9.4, apertura L15, cláusula 3 («no se corrió aquí») | **Hecho.** «Qué muestra» suma EJ-N9.I: tras la baja, la API trae 1 tramo y el mapa dibuja 1 (`ID-3/SALIDA.md`, paso 6). «Qué no muestra»: que la fila sigue en la base, porque la corrida no la volvió a consultar (como dice el bloque de EJ-N9.I). |
| 7 | Revisión `372f648` en «Dónde» (decisión 2) | **Hecho** en EJ-N9.6, EJ-N9.7 y EJ-N9.I (U-N9.4) y en EJ-N9.8 y EJ-N9.9 (U-N9.5). En `372f648` están las cinco carpetas (`git show --stat`). Del comentario de EJ-N9.I sale «Revisión de RG/: la pone el commit de la presidencia…». |

**Código copiado:** no se cambió código en `RG/`. `CapaGeoJson.cs` se tocó dentro del contenedor y se restituyó (`diff` rc 0). En EJ-N9.6, `git status` muestra sólo `SALIDA.md`.

**Para el revisor:** en U-N9.4 y U-N9.5 no hay «pendiente de corrida». El SIN VERIFICAR de las copias (paso 3) queda, por el BLOQUEO. **Para el barrido** (`Corridas-Pendientes.md`): la fila 2, que tiene las órdenes y el guion en `node.sh` (abajo).

**Guiones** (scratchpad, fuera del repo): `c1328/net.sh` y `node.sh`, que registran cada orden con `$` y `rc:`. Para repetir la fila 2: los dos con turno, `node.sh` con `--network none` y `node@sha256:1314fb30…`, y `net.sh` primero.

**Cierre:** `docker ps --filter name=guias-`: ninguno de `guias-1328-mapc-*`. Turnos 1466 terminado y 1478 cancelado. Sin commit.
