Método: constructor (carta 019 §2.1, limitado a la lista; §2.2 y 039 §2.1 para correr), fase 1397
Fecha-hora: 2026-12-10T05:37-03:00

# Retrabajo de las pruebas de ID-1 · ejecución

Turnos prioritario 2/4 en i9dev, todos cerrados. Sin commit, sin push, sin etiquetas. Guiones y registros: `scratchpad/r1397/`.

| # | Punto | Turno | Resultado |
| --- | --- | --- | --- |
| 1 | P1 | 1517 | **Hecho.** `SistemaDesdeCeroTests.cs`: el id sale de `Location`, y se muestra en el registro. API sin tocar. `grep`: ninguna otra prueba lo lee del cuerpo de un 201. Salida: `< 201 Location: http://api:8080/api/tramos/fa73…`, `Passed HC9_las_rutas_…` |
| 2 | P2b | 1516, 1519, 1517 | **Hecho.** `integracion.sh` y `compilar.sh`: `{ grep … \|\| true; } \|\| fallas=1` (ya tenían `pipefail`) y `exit "$fallas"`. Lo que muestran no cambia. Falla provocada en una copia (borrada) con una prueba que pasa la 1.ª vez y falla la 2.ª: `compilar.sh` de `ec0b2e6` rc 0 con `Failed Falla_en_la_segunda_corrida`; el nuevo, rc 1; sobre el árbol, rc 0. `integracion.sh` con la falla, rc 1; sin ella, rc 0 |
| 3 | I5 desde cero | 1517, 1520 | **Corrida; la aceptación, rc 1.** `build --no-cache` rc 0. Base 1: `probar.sh` 95/1, porque corrió a la vez que PdC-1 y los dos escriben en el mismo `/tmp/respuesta.txt` (falla mía, de método). El reintento, solo (1520): «96 bien, 0 mal», rc 0. Base 2, la aceptación: las 6 suites rc 0, 309 pruebas en verde, PostGIS 13/13, HC-1 a HC-6 aceptadas y HC-9.2 cumple; **`informe: rc=1`** por HC-7.3 (sin caso) y HC-8.3, HC-9.1 y RNF-M.1 (parciales en la matriz). Ninguna prueba en rojo: es cobertura, fuera de este encargo. Base 3: `integracion.sh` rc 0, DesdeCero 5/5 |
| 4 | PdC-1 | 1518, 1521 | **Hecho.** Clon limpio de un repositorio de prueba (`ec0b2e6` y la corrección, commit `15b95ad`, ya borrado). `desde-cero.sh` necesitó P2: `down -v` y `up` antes del paso 6. rc 0; «96 bien, 0 mal»; **DesdeCero 5 de 5**; el paso 7, rc 1, lo esperado. La 1.ª vuelta (1518) no cuenta: chocó con I5. SALIDA.md nueva (B queda de 01:54) y README |
| 5 | EJ-N5.13, ID-3, PdC-5 | — | Sin tocar. Puertos 8280/8281 y 8380/8381; imágenes `i5-r1397` e `i5-cero` (no pisé `tramos-*:i5`) |
| 6 | Documentos | — | **Hecho.** SALIDA-I5 §6 nueva (§1-5 quedan); estado y §3. README de ID-1: estado de I5, PdC-1, «Cómo se comprueba», terminado y tabla de historias, sin el «en rojo» de HC-9.2. INSTALACION §8: la aceptación sobre otra base. README de RG: la fila de ID-1 |

**Para la presidencia**
- El código de ID-1 en `ec0b2e6` ya no es el de `id1-i5` (`1ccaf82`): `EJ-N4.12` (el ingreso, de la 1390) y TC201 de EJ-N5.9. La corrida es sobre `ec0b2e6` más estos cambios.
- La aceptación no sale con 0 por los cuatro criterios de cobertura. Para el verde hacen falta un caso de HC-7.3 (el panel, en un navegador) y cubrir las partes de HC-8.3, HC-9.1 y RNF-M.1.
- `probar.sh` usa `/tmp/respuesta.txt`, del equipo. Propuesta: `mktemp`.
- Ningún capítulo copia lo cambiado (`grep`).

**Archivos de RG/ que cambié:** `Integracion/ID-1-Compromiso-Desde-Cero/{tests/ID-1.Tramos.PostGIS.Tests/SistemaDesdeCeroTests.cs, pruebas/integracion.sh, pruebas/compilar.sh, SALIDA-I5.md, README.md, INSTALACION.md}`; `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/{pruebas/desde-cero.sh, SALIDA.md, README.md}`; `README.md`.

**Encendido:** 05:36 `docker ps -a --filter name=guias-id1` → 0 contenedores; volúmenes y redes `guias-id1` → 0; `tramos-*:i5-r1397` e `i5-cero` → borradas.
