Método: constructor del retrabajo G2-5 (carta 019 §2.1, §2.2, §5 a §8; carta 039 §2), fase 1397
Fecha-hora: 2026-12-10T05:16-03:00
Quién: constructor de EJ-N5.13, ID-3 y PdC-5

# Retrabajo de pruebas · ejecución

Turno 1515, prioritario, 4/8, i9dev, de 04:53 a 05:16, cerrado como terminado. Árbol: HEAD `ec0b2e6` más los cambios de abajo.

| Punto | Estado | rc y línea |
| --- | --- | --- |
| 1 · EJ-N5.13 | hecho. Lo más simple: otro código, `RN99980510`. Grep en RG/: ningún conjunto lo usa, y la siembra de EJ-N4.20 llega a RN99980210. Corrida sola (`guias-g2-bloques`; un primer ensayo como `guias-1397-bloques` quedó afuera por el nombre) | rc 0, «Total tests: 19 / Passed: 19» |
| 2a · ID-3 | no hacía falta: ningún `dotnet test` con `\| grep … \|\| true`, y `probar.sh` toma el id de `Location` (L70) | — |
| 2b · hallazgo 8 | hecho: postgis y Playwright (compose), SDK y ASP.NET (los 2 Dockerfile), por digest | `build --no-cache` rc 0 |
| 2c · README | hecho: EJ-N9.I usa 8090/8091 y `guias-id3`. Para tener los dos arriba: `ID3_PUERTO_*` y `COMPOSE_PROJECT_NAME` en el archivo de variables (lo verifiqué con `compose config`: `guias-id3-sistema`, 8094/8095) | — |
| 2d · hallazgo 3 | hecho: desde cero sobre HEAD, con las imágenes sin caché. SALIDA §5 nueva, con el árbol; §1 a §4 quedan | rc 0, «rc final: 0» |
| 3 · hallazgo 1 | hecho: §5, UPDATE con `tramos_consulta` | «COMPRUEBA ✓ … (UPDATE): «permission denied for table Tramos»» |
| 3 · hallazgo 2 | hecho: se espera 19 y 0, y rc de dotnet test 0 | «COMPRUEBA ✓ EJ-N5.13: las que pasan y las que fallan: «19 0»» |
| 3 · hallazgo 4 | hecho: en M2, `jq` sobre la capa contra `ST_AsGeoJSON` | «COMPRUEBA ✓ M2-dibujo · la línea … es la de la base» |
| 3 · PdC-5 entera | hecho: `guias-pdc5`, 8092/8093, de 05:06 a 05:15; la capa a mano, ROJO en M1 y M3 | rc 0; «el sistema: 26 ✓ y 0 ✗», «rc final: 0» |
| 4 · capítulos | U-N5.4: sólo el bloque de la corrida en verde (dos líneas con el código y «[4 ms]»), igual a la corrida nueva. U-N9.4, bloque EJ-N9.I: no copia nada de lo que cambió (grep de imágenes, puertos y `sistema/`): sin cambios | — |

**«Pendiente de corrida» que se va.** Los hallazgos 1, 2, 3, 4 y 8. En el README de ID-3, HC-13 y el terminado pasan de «En parte» a «Cumple», con PdC-5 §5 como prueba. Las comprobaciones nuevas se vieron sólo en verde: su rojo no se provocó, y lo declaran el README y la SALIDA de PdC-5.

**Archivos de RG/ que cambié:**
- EJ-N5.13: `tests/…/LaCuentaDeConsultaTests.cs`, `README.md`, `SALIDA.md` (una sección nueva al final);
- ID-3 `sistema/`: `compose.yaml`, `imagenes/api/Dockerfile`, `imagenes/panel/Dockerfile`, `README.md`, `SALIDA.md` (§5);
- PdC-5: `pruebas/probar.sh`, `README.md`, `SALIDA.md` (la corrida nueva primero y la anterior en su sección).

Las capturas se regeneraron y git no las ve cambiadas.

**Capítulos que cambié:** `Guias/02-Pruebas/U-N5.4.md`, el bloque «La corrida en verde (paso 6)». Además, la fila G2-5 de `Cohesion/Corridas-Pendientes.md`.

**Sin tocar:** ID-1, `Guias/`, `00-Temario/` y EJ-N9.I. Sin commit. Grep en los archivos de RG/ que cambié: 0 fases, turnos ni hosts. Las claves y los módulos del scratchpad, borrados.

`docker ps --filter name=guias-id3 --filter name=guias-pdc5 --filter name=guias-g2-bloques --filter name=guias-1397-bloques -q | wc -l` → 0 (sin volúmenes, redes ni imágenes `guias-id3*`/`guias-pdc5*`)
