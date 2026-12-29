# Corridas 1398 · grupo g2b (2026-12-10)

| Fila | Estado | rc y salida |
| --- | --- | --- |
| G2-11 | hecho, turno 1536 | sin la espera: rc 1,1,1,1,0, «But was: 'ErrorDeEntrada'» (se perdió el código o la superficie); sin `ConfirmarAsync`: rc 1, «But was: 0 matching items», en la base 0 filas |
| G2-12 | hecho, turno 1532 | rc 0, «Total tests: 1 · Passed: 1» desde `tests/MovilidadUrbana.E2ETests/` de `59399ba`, con el SDK 10.0.403 |
| G2-13 | hecho, sin cómputo | `git show 59399ba`: UnitTests 46 `[TestCase]` + 3 `[Test]` = 49; MAUI.Tests 7+6+5 = 18; lo mismo en `946d023^` |
| G2-16 | hecho, turno 1527 | build 0/0; 14 de 14; `dotnet run` rc 0, «Registro: 4 defectos, sin problemas de forma.» |
| G3-Pruebas L113 | hecho, turnos 1534 (inválido) y 1548 | D1 a D4 rc 1: TC-203 «Expected: String containing "RN, RH o RI"»; TC-205 «But was: null»; TC-206 y TC-207 «But was: InternalServerError» |
| G2-5 | queda | suman casos y la cohesión no agrega |
| G2-10 | queda | fuera de las imágenes fijadas |
| G2-14 | queda | sin lector de pantalla |

Turno 1534: las pruebas con base dieron «Name or service not known» porque `db` no resolvió. El reintento (1548) agregó `getent hosts db` y resolvió desde el principio. Hubo un solo reintento.

## Archivos cambiados

`RG/Ejemplos/02-Pruebas/`:
- `EJ-N5.10-Usabilidad-Defectos/`: `defectos.psv`, `Guion-De-Usabilidad.md`, `Registro-De-Defectos.md` e `Informe-De-Usabilidad.md` (los dos regenerados) y `SALIDA.md`;
- `SALIDA.md` de `EJ-N5.11-E2E-Alta-Tramo/`, `EJ-N5.3-E2E-Laboratorio/` y `EJ-N5.9-Matriz-Y-Aceptacion/`, con una sección nueva en cada una.

Capítulos:
- `02-Pruebas/U-N5.2.md`: L245 y L414 (el recuento);
- `02-Pruebas/U-N5.5.md`: L307, L585 y L593;
- `03-Desarrollo-Tradicional/G3-Pruebas.md`: tabla 8.1 (tres filas) y el párrafo de 8.4.

U-N5.7 no se tocó, porque ya coincide con `RG/`: cada línea de `defectos.psv` y del guion está en el capítulo.

`Corridas-Pendientes.md`: G2-5, G2-10 a G2-14, G2-16 y la fila de G3, con Edit.

## Para la presidencia

1. Las mutaciones se hicieron en copias dentro del contenedor (`/tmp/w`), con el repo montado en sólo lectura. EJ-N4.10 y EJ-N4.11 quedaron intactos.
2. En D3 y D4, el 500 corta el caso antes de contar los tramos: la parte «sin guardar nada» de TC-206 y TC-207 no se vio fallar sola. El capítulo lo dice.
3. El aviso de reconexión: sin la espera, el caso cae 4 de 5 veces. Si U-N5.5, parte 2, dice que la espera es necesaria, ahora tiene salida.
4. Para el armado: `RG/Guias/` todavía tiene los SIN VERIFICAR viejos de U-N5.2, U-N5.5 y G3. El rearmado los recoge.
5. `Registro-De-Defectos.md` lleva la versión «68cd7e2, con EJ-N5.10 sin confirmar». Al confirmar se puede regenerar con el hash nuevo.
6. Una orden auxiliar quedó colgada en EJ-N5.11 (`tail` de `/proc/1/fd/1`). Se cortó a mano y costó unos 15 min de turno. La `SALIDA.md` lo declara.

`docker ps --filter name=guias-` (06:20): guias-1398-g7-ci guias-1398-g58-n58-pruebas-run-7a1d545990d5 guias-1398-g1b-nav19 guias-1398-g58-n58-db-1 guias-id1-cero-integracion-run-2f7bda6081a0 guias-id1-cero-panel-1 guias-id1-cero-api-1 guias-id1-cero-db-1 guias-ej-n6-6-d (ninguno es de g2b)
