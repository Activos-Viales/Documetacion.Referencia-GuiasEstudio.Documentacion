# Corridas 1398 · g58 (EJ-N5.8 y lo que lo monta)

| Fila | Estado | Turno · rc · línea |
| --- | --- | --- |
| G2-15 | BLOQUEO | código cambiado (`[Explicit]` y comentario). 1529: rc 1, error mío (NuGet en /tmp/.nuget), corregido; 1535: rc 1, `TaskCanceledException` en `RunAsync` al crear la base (carga 24,9/24). Sin otro intento |
| G2-9 | hecho | 1542 · rc 1 (lo esperado): `DockerUnavailableException : Docker is either not running or misconfigured`. «Sin contenedor» (.NET en el equipo) sigue SIN VERIFICAR |
| G2-8 | hecho | 1550 · rc 1: `required variable TRAMOS_APP_CLAVE is missing a value: falta TRAMOS_APP_CLAVE…`; y 12b, rc 0, 10/10 y `Skipped` con el motivo nuevo |
| MAP-8 | hecho | sin corrida: cita EJ-N9.4 (paso 2, la tabla; paso 6, `42501`) |
| MAP-3 | hecho | 1556 · rc 0: `tramos_tecnico | tramos_qgis`; autor `tramos_tecnico`; `SET ROLE tramos_aplicacion` → 42501 |
| MAP-4 | hecho | 1556 · las tres cuentas: `must be owner of table Tramos`, 42501; regla `O` |
| G2-1 | hecho | 1558 (verde rc 0: `Total tests: 2 Passed: 2`, `CI: VERDE`; rojo rc 4, en clon: `Passed: 1 Failed: 1`); 1562 (sólo unitarias, rc 0, 2) |
| G2-6 | hecho | 1563 · rc 0: `No test matches … in …/Tramos.E2E.dll` |
| ENT-C2 | hecho | sin turno: `ci.yml` sin `paths` en `pull_request` (lectura YAML con PyYAML); en GitHub, SIN VERIFICAR |

**T-N5.8.2 (G2-1):** se apoya en la corrida nueva (§5b). Con dos pruebas no hay falso verde: el ejemplo pasa a la corrida del 9/12 (§2), presentada como anterior.

## Archivos

RG/: `EJ-N5.8/…/ConTestcontainers/BaseDeUnSoloUsoTests.cs`, `SALIDA.md` (§12, filas 12a y 12b), `SALIDA-Testcontainers.md` (falla provocada); `EJ-N5.12/README.md`, `SALIDA.md` (§5 y §6); `EJ-N9.5/README.md`, `SALIDA.md` (3c, 3d), `tests/cambio-de-rol.sql` y `tests/sin-estructura.sql` (nuevos); `EJ-N6.15/ci.yml`, `README.md`, `SALIDA.md` (§4).
Capítulos: `02-Pruebas/U-N5.4.md`, `02-Pruebas/U-N5.8.md`, `Complemento-Mapas-Y-GIS/U-N9.1.md`, `U-N9.3.md`, `Complemento-Entorno/U-N6.6.md`.

## Para la presidencia

- G2-15: otra corrida con el socket, con i9dev menos cargado. Testcontainers crea la base y Ryuk por la API, sin etiqueta de turno y con un puerto al azar: la guarda no los ve.
- `OneTimeTearDown` llama a `_base.DisposeAsync()` con `_base` en null cuando Docker falta (`TearDown : NullReferenceException`). Lo dice la SALIDA; no lo cambié.
- Hay `NU1902` nuevos (Identity 10.0.12, de EJ-N3.15) en la restauración de EJ-N5.8 y EJ-N5.12: el mismo caso que D25.
- En las salidas nuevas aparecen nombres `guias-1398-g58-…`, que dejan ver el número de la fase. Son la salida real: decidir si se aceptan.
- U-N5.4 L440 (T-N5.4.1) copia el paso 5 anterior, con el motivo viejo de `[Explicit]`, y es fiel a ese paso. Si se quiere el motivo nuevo, va el 12b.
- EJ-N6.15 `SALIDA.md` §1-2 y EJ-N5.8 `SALIDA.md` pasos 5 y 10 muestran el motivo viejo: son corridas anteriores.

docker ps --filter name=guias- : (vacío) [fin], 06:33
