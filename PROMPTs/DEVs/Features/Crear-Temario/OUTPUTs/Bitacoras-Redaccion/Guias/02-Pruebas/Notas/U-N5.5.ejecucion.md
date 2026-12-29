Método: ejecutor del capítulo (carta 019 §2.2; despacho 1149)
Fecha-hora: 2026-12-09T11:30-03:00
Quién: ejecutor de U-N5.5 (fase 1149)

# U-N5.5 · Ejecución

| Ejemplo | Estado | Dónde | Revisión | SALIDA |
|---|---|---|---|---|
| EJ-N5.4 (T-N5.5.2) | Er, **corrido** | `EJ02/EJ-N5.4-Componentes-bUnit/` (sólo `README.md` y `SALIDA.md`; sin código) | `LE@1f02f40`; `Componentes/` en `690a2b9` | `…/SALIDA.md`: 22/22 en verde; falla provocada (`MarkupString` en `TextoMarcado.razor`): 3/3 de `TextoMarcadoTests` en rojo; original: 3/3 en verde |
| EJ-N5.11 (T-N5.5.1, T-N5.5.4) | AC, **no se construye: pasa a la 1221** | — | — | la sonda no encontró `Microsoft.Playwright.NUnit` 1.62.1 (`Sonda-Versiones.md` §2; decisión 4) |
| EJ-N5.3 (T-N5.5.1, T-N5.5.4) | E, no se vuelve a correr | `LE/tests/MovilidadUrbana.E2ETests/` | clon `59399ba6678c56c3219988a5f9666fc4e0047160`; último cambio de la carpeta `946d0232b697…` (2026-09-18) | registrada en `LE/evidencia/2026-09-12-capas-y-api/movilidad-e2e-tras-extraer-capas.log` (22/22, `88e5caa`) y `…/2026-09-12-unificacion/movilidad-script-por-defecto.log` (22/22) |
| EJ-N5.5 (T-N5.5.3) | E, sede en T-N5.2.2 | `LE/tests/MovilidadUrbana.MAUI.Tests/TestEnvironment.cs` | `59399ba`; último cambio `946d023` | Appium en el teléfono: `LE/evidencia/2026-09-13-uitests/` (5/5 dos veces y su falsificación, `Appium.WebDriver` 8.0.0) |

**Turno:** 1228, prioritario, i9dev, 2 CPU / 4 GB, de 11:17:43 a 11:18:26 (≈ 0,01 h), terminado. Imagen `mcr.microsoft.com/dotnet/sdk:10.0.403` (`sha256:212fe4cb…efe61e`). Copia con `git archive 1f02f40` en una carpeta temporal, borrada al terminar; el clon no se tocó.

**Catálogo:** EJ-N5.4 entra en `Ejemplos/README.md`. No entra en `Ejemplos.sln`: no tiene proyecto, como EJ-N3.8, EJ-N4.3 y EJ-N4.5.

**Al terminar:** `docker ps -a --filter name=guias-g2a-n5` no muestra nada mío (sólo `guias-g2a-n57`, de U-N5.2) y no hay volúmenes `guias-g2a-*`.

**Para la escritura y la presidencia:**
1. Las salidas de EJ-N5.3 son del 2026-09-12, anteriores al renombre de `946d023` (arquitectura en inglés, dominio en español): cubren la suite, no la revisión `59399ba` exacta. Además, `1f02f40` suma `AsistenteTests.cs` y `CapturasDelAsistenteTests.cs` (264 líneas). Si la sección cita nombres de prueba, que los tome de `59399ba` y no dé por corrida esa revisión.
2. Sin EJ-N5.11 en esta fase, T-N5.5.1 y T-N5.5.4 quedan con EJ-N5.3 como único caso corrido; EJ-N5.11 va anunciado, A CONSTRUIR (1221).
3. bunit 2.15.2 se publicó en nuget.org el 2026-11-10 (registro de la API); es la del `.csproj` del laboratorio, no del props.
