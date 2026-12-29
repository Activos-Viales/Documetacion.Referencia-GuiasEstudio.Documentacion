Método: ejecutor de la cadena SDD, tramo 3 (despacho 1153)
Fecha-hora: 2026-12-09T19:55-03:00

# Cadena 3: converge de EJ-N8.9, matriz, E2, EJ-N5.12 y EJ-N8.17

**Partida.** Un intento anterior del tramo 3 (16:52–17:20, sin nota) dejó converge 1 a 3, el cambio de E2 y el caso de la parte a; los tomé de sus sesiones, y volví a correr con turno la suite y los mutantes.

| Paso | Reloj | Resultado |
| --- | --- | --- |
| SK-9 converge 1 | 117 s | T081 (CRITICAL, const. III: el panel sacaba la ruta con `[..6]`) |
| SK-8 implement 2 | 147 s | T081 |
| SK-9 converge 2 | 83 s | `converged` |
| E2: spec, plan, tasks | 201 s | CA-3.7 a CA-3.10, fase 8 |
| E2: analyze | 109 s | 8 hallazgos (2 MEDIUM), sin aplicar |
| E2: implement | 245 s | 118 pruebas |
| SK-9 converge 3 | 67 s | `converged` |
| 17 b: specify, clarify, plan, tasks, implement | 181, 52, 395, 129, 463 s | spec 002, 36 tareas, 10 casos |

**SALIDA:** `RG/Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/` (repo en `5e27477`, secciones 5 a 11, `matriz/`) y `…/EJ-N8.17-E2E-Desde-La-Spec/` (`a/`, `b/` en `4f5da8d`). EJ-N5.12: sólo el bloque de la matriz en su README.

**Comprobación propia.** 118 de 118 en verde; 28 criterios, 0 filas vacías, las clases `[U]`/`[I]` pedidas. 18 mutantes: 21 criterios vistos en rojo, 7 sin mutante.

**Para ID-2 (d. 15).** Vueltas de converge: 3 (2 en E1, 1 en E2). Defectos:
- T081: lo vio converge, ninguna prueba.
- M12: las pruebas de CA-2.8 siguen en verde (lo ve una de CA-2.7).
- E2E 1.ª corrida: la API salió con 139 al 2.º `up`; la batería de b dio 10 omitidas y código 0 (FR de la spec 002). Causa SIN VERIFICAR.
- Analyze de E2: textos de `tasks.md` atrasados (24 criterios), sin aplicar.
- Parte b: ningún caso visto en rojo (T017…T032 pendientes). La parte a sí: rojo con la API apagada.

**Defectos míos.** Un `git stash` en el repo mientras corría implement b: sacó la línea del `.slnx` ~1 min; la repuse con `stash pop` y el agente no lo notó. Con M01 y M14, la solución entera dio 35 en rojo en WebAPI; corrida sola, dos veces, 5 y 1: la matriz usa esas. Causa SIN VERIFICAR.

**Turnos** (todos cerrados): 1412 base; 1413 verde y mutantes; 1419 repetición; 4 de `dotnet` del agente; 1424 compose `guias-sdd-e1` (a y b) y 1425 (b, 2.ª corrida, tras el 139).

**Al cerrar.** `guias-sdd-1153-db` parada y su volumen borrado; `compose down -v` en las dos corridas; `docker ps --filter name=guias-` vacío; imágenes `guias-sdd-e1-*` borradas. Borré `scratchpad/sdd-1153/`. Quedan los registros en `sdd-1153-aux2/`, `-consignas3/` y `-e2e/` (con `nuget/`), para medir.
