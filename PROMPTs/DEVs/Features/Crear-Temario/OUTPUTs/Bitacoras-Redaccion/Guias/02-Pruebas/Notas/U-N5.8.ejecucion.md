Método: ejecutor del capítulo (carta 019 §2.2; despacho 1221, unidad 1)
Fecha-hora: 2026-12-09T15:1x-03:00
Quién: ejecutor de U-N5.8 (fase 1221)

# U-N5.8 · Ejecución

Precondiciones (`ls`): U-N5.4.md, EJ-N5.7, EJ-N5.8, U-N6.6.md y EJ-N6.15 (`ci.sh`, `ci.yml`), presentes.

| Ejemplo | Estado | SALIDA.md |
|---|---|---|
| EJ-N5.12 (AC, parte de CI) | **corrido**: verde (10 con base + 3 unitarias, rc 0), rojo provocado (1 unitaria en rojo, rc 4) y sólo unitarias (3, rc 0) | `RG/Ejemplos/02-Pruebas/EJ-N5.12-Suites-En-CI/SALIDA.md` |
| EJ-N5.12, matriz | A CONSTRUIR: guía 5 (1153) | — |

**Turno 1300**, `prioritario` 2/4, tarea 189, compose `-p guias-g2b-ci`. En cola 14:35, activo 14:42:31, cerrado 15:04:52 (`terminado`). Override fuera de `RG/` con etiquetas y límites. Dos intentos cayeron en el paso 1 por la carga de i9dev (27,7 sobre 24 hilos): base `unhealthy`, y después `pg_ctl: server does not shut down`. El tercero pasó con más reintentos, `PGCTLTIMEOUT=300` y db 1 CPU/2 GB. Un intento de unitarias con `--network none` falló en el restore (NU1301): error mío.

**Para la escritura:**
1. `ci.sh` sin tocar. EJ-N5.12 = `EJ-N5.12-Suites-En-CI.slnx` (EJ-N5.7 y EJ-N5.8, por ruta) + `compose.suites.yaml`, pasado con `COMPOSE_FILE`. El override monta la slnx donde `ci.sh` busca la de EJ-N5.8 y fija `VSTestTestCaseFilter=Category!=E2E&Category!=Testcontainers`.
2. El filtro se ve: `Running selected tests`, `discovered 10 of 10` (en EJ-N6.15, sin filtro: `all`, `10 of 11`, `Skipped`).
3. Rojo: `EstaIncompleto => false` en `Tramo.cs` de EJ-N3.16 (corrido sobre una copia). Falla `Un_tramo_sin_codigo_esta_incompleto`; las 10 de base siguen en verde. Sirve a T-N5.8.2.
4. Sin E2E en la solución: la exclusión es la línea, sin corrida (SIN VERIFICAR).

**Fuentes (9/12):** `VSTestTestCaseFilter="$(VSTestTestCaseFilter)"` en github.com/microsoft/vstest, `src/Microsoft.TestPlatform.Build/Microsoft.TestPlatform.targets`. «All environment variables that are valid MSBuild property names are available to the MSBuild project file as properties» (learn.microsoft.com/visualstudio/msbuild/how-to-use-environment-variables-in-a-build).

**Para la presidencia:**
1. El montaje sobre la slnx rodea que `ci.sh` fija la solución. Más limpio: que `ci.sh` acepte `SOLUCION` y `FILTRO`. Es carpeta de la 1150: no la toqué.
2. La 1165, al copiar `ci.yml`, tiene que sumar `env: COMPOSE_FILE` para correr las suites (SIN VERIFICAR).
3. La salida muestra `guias-g2b-ci`, el `-p` del despacho, como en la 1149.
4. Falta sumar EJ-N5.12 a `Ejemplos/README.md`: es compartido con otras unidades en paralelo, así que no lo toqué. `Ejemplos.sln` no cambia porque no hay proyecto nuevo.
5. Revisión: `RG@372f648`. EJ-N6.15 y EJ-N5.12 están sin integrar.

**Encendido:** `docker ps -a`, `volume ls` y `network ls` con `name=guias-g2b-ci` dan 0. No toqué nada ajeno. `RG/` sin commit.
