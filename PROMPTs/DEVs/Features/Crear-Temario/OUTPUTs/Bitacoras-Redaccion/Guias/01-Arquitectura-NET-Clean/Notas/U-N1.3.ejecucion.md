# U-N1.3 · ejecución (fase 1144, cap. 6)

**EJ-N1.14 (AC) · COMPLETO.** `RG/Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida/`, con `README.md` y `SALIDA.md`. SDK 10.0.403. Turno 974 (prueba, sin captura) y turno 985 (captura: 2026-12-09 09:14:08 a 09:14:45 UTC), perfil prioritario, 2 CPU, 4 GB. Sin volúmenes nombrados.
- Es copia de EJ-N1.13 (la cadena no se editó) más `AddApplication` (handler Scoped), `AddInfrastructure` con adaptadores en memoria (`AlmacenDeTramos` Singleton; `UnidadDeTrabajoEnMemoria` e `ITramoRepository` Scoped; `IConsultaDeRutas` Transient) y las dos llamadas en `Program.cs`. 4 pruebas nuevas en `CiclosDeVidaTests` (WebAPI.Tests, sobre el registro real, entorno Production); 36/36.
- Falla provocada: handler `AddSingleton` → las dos altas las confirma la unidad n.º 1, y los pedidos tenían la 2 y la 3 (rojo). La prueba de la superficie (sin entorno fijado) no arranca: `Cannot consume scoped service '…UnidadDeTrabajoEnMemoria' from singleton '…AltaDeTramoHandler'.`, en `WebApplicationBuilder.Build()`. Corregido a Scoped: 36/36.

**EJ-N1.2 y EJ-N1.3:** se citan desde el cap. 4 (TR §3); acá no se corren.

**Decisiones técnicas que se avisan:**
1. EJ-N1.14 parte de EJ-N1.13 (cap. 9) porque `AddApplication` necesita un caso de uso que registrar y la dependencia cautiva necesita una unidad de trabajo; el lector del cap. 6 lo lee por el registro, y la entidad y el alta se explican en los caps. 8 y 9. La escritura decide cómo presentarlo.
2. Base en memoria en Infrastructure (EF llega en N2). `UnidadDeTrabajoEnMemoria` es `IDisposable` y lleva número, para ver qué pedido usa cuál.
3. Paquete nuevo en la raíz: `Microsoft.Extensions.DependencyInjection.Abstractions` 10.0.12 (nuget.org, publicada 2026-09-08, consultada 2026-12-09), alineada con EF Core 10.0.12, que la arrastra (verificado en los nuspec: EF Core → Logging → DependencyInjection → Abstractions, todas 10.0.12). No es la vigente (11.0.1, 2026-12-08, salto mayor; la última 10.0 es 10.0.16). Grupo propio, al final de `Directory.Packages.props`.
4. En desarrollo la validación de ámbitos se vio de paso (EJ-N1.22 es la dueña del diagnóstico). Que `WebApplicationFactory` arranque en Development: SIN VERIFICAR (la corrida no lo imprime).

**Para la presidencia:** sumar EJ-N1.14 a `Ejemplos.sln` y a la tabla de `Ejemplos/README.md` (archivos compartidos: no los toqué). `bin/` y `obj/` quedaron en la carpeta (los ignora `.gitignore`). Del host sólo `docker version` y `docker run` con turno.
