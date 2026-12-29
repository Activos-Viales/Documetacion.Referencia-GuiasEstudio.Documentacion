# Retrabajo de las corridas · grupo g420 (EJ-N4.20, categoría `Api`), 2026-12-10

Turnos prioritarios en i9dev, activos al pedirlos: 1734 (base, `postgis/postgis:18-3.7`, «terminado») y 1735 (SDK, `mcr.microsoft.com/dotnet/sdk:10.0.403`; cerrado «cancelado» porque `docker stop` lo terminó con rc 137; no es una falla). Lo demás, `docker exec` en esos dos.

| Punto | Estado |
| --- | --- |
| Causa | hecho. Reproducida: 3 de 5, rc 1, «No elements were found that matches the selector '#alta-codigo'». Medida en la copia: «clic completo al volver=False … #alta-codigo=0» y, tras esperarlo, «=1». `Lista()` sale de `WaitForState` adentro del dibujo de la lista, el renderer todavía tiene la vuelta en curso, el clic queda en cola y `Click()` de bUnit descarta la tarea (`_ = TriggerEventAsync(...)`, `TriggerEventDispatchExtensions.cs` de bUnit, main, leído el 10/12). No está en `src/` ni en `sembrar.sql` |
| Arreglo | hecho, en `tests/`: `Lista()` suma `cut.InvokeAsync(() => { }).GetAwaiter().GetResult();`. Mismas afirmaciones. Con el arreglo: «clic completo al volver=True … #alta-codigo=1» |
| Tanda 1 | hecho. rc 0: base borrada (`DROP DATABASE … WITH (FORCE)`), migrada, sembrada, API en 5080: «Total tests: 5 / Passed: 5», «Acuse: Tramo RN99990040 guardado.; 24 tramos · página 1 de 3» |
| Tanda 2 | hecho. rc 0, lo mismo: «Passed: 5» |
| Paso 8 completo | hecho. Es la tanda 1 (migración, semilla, API y prueba), paso 21 |
| Control (R2) | hecho. Con la falla 1 (acuse antes de la API), las dos pruebas del alta en rojo («But was: "Tramo guardado."»). Deshecha, el panel sin API: «Passed: 54, Skipped: 5», rc 0. La copia, «iguales» al original |

## Archivos que cambié

`RG/` (sin commit; rama `construccion/escritura`, la que estaba):
- `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/tests/EJ-N4.20.Tramos.Panel.Tests/PanelConApiTests.cs`
- `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/SALIDA.md`: sección nueva «Cuarta corrida», pasos 21 y 22

Capítulos:
- `01-Arquitectura-NET-Clean/U-N4.3.md`: L29 (el recuento: las 5 en verde), L68 (el paso 8: las 5, dos veces, y la causa) y el bloque del paso 8 (L2700, L2703, L2706 y L2709, con la salida nueva)

Ningún capítulo copia `PanelConApiTests.cs` de EJ-N4.20 (`grep` en `BR/Guias/*/U-*.md`). `Corridas-Pendientes.md`: sin fila mía, no lo toqué. Los de EJ-N9.4, N9.8 y N9.9 en `git diff` no son míos.

## Docker, antes y después

`docker ps -aq`, `volume ls -q`, `network ls -q` e `image ls -q`: diferencia vacía en los cuatro (111, 4, 22 y 83 antes y después). Sin puertos publicados ni volúmenes (base en `--tmpfs`); este ejemplo no usa Testcontainers. Nombres: `guias-rc-g420-db` y `-sdk`.

## Para la presidencia

1. `Click()` de bUnit no espera a que se atienda el clic. Otra prueba bUnit contra una API de verdad que haga clic tras una espera puede tener la misma carrera; EJ-N4.11 no lo medí.
2. El orden de la tanda importa todavía: «24 tramos» supone que el alta corre antes que la baja (orden alfabético de NUnit); no lo cambié.
