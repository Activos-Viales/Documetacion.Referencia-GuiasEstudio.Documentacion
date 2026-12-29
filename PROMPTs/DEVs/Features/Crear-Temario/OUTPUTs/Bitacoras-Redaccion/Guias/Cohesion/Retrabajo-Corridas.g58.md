# Retrabajo de las corridas 1400 · g58 (EJ-N5.8, Testcontainers)

Carga antes de pedir el turno: 22:21:57, 12,72; 22:23:48, 12,37 (pasa de 12: espera); 22:25:52, 11,88; 22:25:55, 11,97 (pedido).

| Punto | Estado | Turno · rc · línea |
| --- | --- | --- |
| 1. `OneTimeTearDown` sin `DisposeAsync()` cuando `_base` es null | hecho | código: `if (_base is not null) { await _base.DisposeAsync(); }`. Comprobado sin el socket (G2-9), turno 1737 · rc 1 (lo esperado): `OneTimeSetUp: DotNet.Testcontainers.Builders.DockerUnavailableException : Docker is either not running or misconfigured.`; 0 líneas con `NullReferenceException` ni `TearDown` (grep). La traza muestra que falla en `AbstractBuilder.Validate()`, dentro de `Build()`: `_base` nunca se asigna |
| 2. G2-15, `--filter "Category=Testcontainers"` con el socket | hecho | turno 1738 · rc 0, en 17,7 s: `Passed La_base_de_un_solo_uso_tiene_la_cuenta_de_la_aplicacion_en_su_rol [147 ms]`, `Cuenta: tramos_app; en tramos_aplicacion: True`. Ryuk se fue solo entre 10 y 14 s después del final (la vez del 9/12, antes de los 10 s) |

Orden: la de `SALIDA-Testcontainers.md` (`mcr.microsoft.com/dotnet/sdk:10.0.403`, `--user 1000:1000`, `-e HOME=/tmp`, repo `:ro`, `--group-add 987` y socket sólo en el punto 2), más `NUGET_PACKAGES` en el scratchpad, `--name guias-rc-g58-sin-docker` / `guias-rc-g58-con-socket`, prioritario 2 CPU / 4 GB. No fijé puertos: los de la base los elige Testcontainers.

## Archivos

RG/: `Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/tests/EJ-N5.8.Tramos.PostGIS.Tests/ConTestcontainers/BaseDeUnSoloUsoTests.cs` (el `OneTimeTearDown`); `…/EJ-N5.8-PostGIS-Cuenta-App/SALIDA-Testcontainers.md` (nota en «Falla provocada» y sección nueva «La variante otra vez, con el código de hoy (2026-12-10)»). Sin nombres de fase ni turnos en la salida (grep).
Capítulos: `02-Pruebas/U-N5.4.md` L1774, sólo la fecha de las corridas («del 2026-12-09 y del 2026-12-10»). El fragmento que copia (L1623-L1644) no incluye el `OneTimeTearDown`: no cambia. Ninguna frase del capítulo nombraba la `NullReferenceException`.
`Corridas-Pendientes.md`: G2-15 marcada «hecho, 1400».

## Docker

Antes del primer turno y después del último (`docker ps -aq`, `volume ls -q`, `network ls -q`, `image ls -aq`): diferencia vacía. Ryuk (`testcontainers-ryuk-c6382790-…`) y la base los borró Testcontainers; no hizo falta borrar nada a mano. `docker ps --filter name=guias-`: vacío [fin]. Imágenes usadas, ya presentes: `mcr.microsoft.com/dotnet/sdk:10.0.403`, `postgis/postgis:18-3.7`, `testcontainers/ryuk:0.14.0`.

## Para la presidencia

- La restauración sigue mostrando `NU1902` (Identity 10.0.12, de EJ-N3.15), como D25; la sección nueva lo dice como aviso.
- «Sin contenedor» (.NET en el equipo) sigue SIN VERIFICAR en U-N5.4.
