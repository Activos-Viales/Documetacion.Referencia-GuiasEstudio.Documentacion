Método: ejecutor del capítulo (carta 019 §2.2; despacho 1149)
Fecha-hora: 2026-12-09T11:25-03:00
Quién: ejecutor de U-N5.2 (fase 1149)

# U-N5.2 · Ejecución

| Ejemplo | Estado | Dónde | Revisión | SALIDA.md |
|---|---|---|---|---|
| EJ-N5.7 | AC, construido y corrido | `RG/Ejemplos/02-Pruebas/EJ-N5.7-Tramo-Incompleto/` | sin commit (lo hace la presidencia) | `…/EJ-N5.7-Tramo-Incompleto/SALIDA.md` (2026-12-09, 11:20:00–11:20:15) |
| EJ-N5.1 | E, se cita | `LE/tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs` | `59399ba6678c56c3219988a5f9666fc4e0047160` (`git rev-parse`; último commit que lo toca, `946d023`, 2026-09-18) | no se corre |
| EJ-N5.5 | E, se cita (dobles de la plataforma) | `LE/tests/MovilidadUrbana.MAUI.Tests/TestEnvironment.cs` | `59399ba` (ídem; `946d023`) | no se corre |

**EJ-N5.7, lo que tiene.** Un solo proyecto de pruebas, `tests/EJ-N5.7.Tramos.Domain.UnitTests/` (ensamblado `Tramos.Domain.UnitTests`), que referencia por ruta relativa `01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Domain/` (P-CENT.2; EJ-N3.16 es el punto de partida que fija `Cadena.5.md` para la guía 2). Sin código de producción copiado. Tres pruebas en `TramoIncompletoTests.cs`: sin código → `EstaIncompleto` verdadero; con `RN99990020` → falso; sin código → `Codigo?.Ruta` nulo («sin ruta o código → incompleto», N, fila de EJ-N5.7). Con `.slnx`, `README.md` y `SALIDA.md`; fila en `Ejemplos/README.md`, y el proyecto en `Ejemplos.sln` (con `dotnet sln add`, carpeta `02-Pruebas/EJ-N5.7-Tramo-Incompleto/tests`; el diff contra la copia previa sólo suma esas líneas).

**Resultado.** Compila, 0 avisos. 3/3 en verde. Falla provocada: `EstaIncompleto => false` en `Tramo.cs` → `Failed Un_tramo_sin_codigo_esta_incompleto`, `Expected: True But was: False`, rc 1, 2 en verde. Repuesto: 3/3.

**Para la mesa de escritura.**
- La captura se hizo sobre una copia del repo dentro del contenedor (tmpfs), para que la falla no tocara el `Tramo.cs` de EJ-N3.16 en el disco. Las órdenes son las del lector. `SALIDA.md` lo dice.
- La cadena ya trae una prueba parecida (`Crear_sin_codigo_da_un_tramo_incompleto`, en las `Domain.Tests` desde EJ-N1.12). EJ-N5.7 es la mirada de la guía 2: una sola regla, una entrada y una salida, y el rojo provocado.
- P-ENM-A.3: NUnit queda en 4.3.2 (con NUnit3TestAdapter 5.0.0 y Test.Sdk 17.14.0). No se corrió 5.0.0.

**Turno.** 1229 (prioritario, i9dev, 2 CPU / 4 GB, 0,5 h pedidas): activo al pedirlo (11:19:56), cerrado «terminado» a las 11:20:20 (≈ 0,01 h). Imagen `mcr.microsoft.com/dotnet/sdk:10.0.403@sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`, el digest de la sonda, fijado en la orden. Contenedor `guias-g2a-n57`, con `--rm`.

**Al terminar.** `docker ps -a --filter name=guias-` vacío; sin volúmenes `guias-g2a-*`: el ejemplo no crea ninguno.

**Aviso.** `EJ-N3.16-DTO-Y-Mapeo/SALIDA.md` tiene 74 líneas sin commit (modificado a las 11:18:44, antes de esta corrida): no son de este rol.
