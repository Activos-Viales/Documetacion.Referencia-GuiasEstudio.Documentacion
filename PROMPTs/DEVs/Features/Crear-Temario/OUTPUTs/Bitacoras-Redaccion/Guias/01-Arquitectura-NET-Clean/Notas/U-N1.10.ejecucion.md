# U-N1.10 · Ejecución (fase 1144, caps. 4 y 7)

Fecha: 2026-12-09. Rol: ejecutor (carta 019 §2.2; despacho 1144). SDK 10.0.403 (ASP.NET Core 10.0.14). Rutas en `RG/Ejemplos/01-Clean/`.

| Ejemplo | Cap. | Estado | Salida | Turno |
| --- | --- | --- | --- | --- |
| EJ-N1.21 (AC) | 4 (V1, V2) y 7 (V3) | construido y corrido | `EJ-N1.21-Arranque-Tres-Versiones/SALIDA.md` | 981, 09:10–09:10 UTC |
| EJ-N1.22 (AC) | 7; falla 3 → cap. 30 | completo, corrido | `EJ-N1.22-Errores-De-Arranque/SALIDA.md` | 990, 09:25–09:26 |
| EJ-N1.2 (E\*) | 4 | corrido en `LD@19fa5b9` | `EJ-N1.2-Conceptos-DI/SALIDA.md` (README y SALIDA, sin `src/`) | 989, 09:23 |
| EJ-N1.7 (E\*) | 7 | corrido en `LE@59399ba` | `EJ-N1.7-AddApplication/SALIDA.md` (ídem) | 991, 09:24–09:25 |
| EJ-N1.3 (E) | 4 | no se corre | ya registrada: `LAB/capturas/L13-arranque.txt` (SDK 10.0.400; API en memoria) y `L17` (SQLite) | — |

EJ-N1.3: `LD/…/MyProject/src/Backend/MyProject.WebAPI/Program.cs`, `git rev-parse HEAD` = `19fa5b9b4edd788e3c94485f5fa160e2df16af5d` (último commit del archivo `203ebd7`).

**Lo medido que la escritura usa:**
- EJ-N1.21: las tres versiones dan la misma salida (`diff` rc 0): 201, tres 422 y las consultas. V1 y V2 comparten `Tramos.cs`; sólo cambia `Program.cs`. V2 registra por instancia y por tipo; V3, por interfaz y por fábrica, con `AddApplication`/`AddInfrastructure`. `Rutas__Conocidas__3=RN1234` suma una ruta sin tocar el código (T-N1.10.6). Host: «Now listening on», «Hosting environment: Production».
- EJ-N1.22: **T-N1.10.7 queda medido**: con `WebApplication.CreateBuilder`, en Development, fallas 1 y 2 detienen `builder.Build()` (rc 134; «Unable to resolve service…», «Cannot consume scoped service 'UsuarioActual' from singleton 'AltaDeTramo'.»). En Production arrancan: falla 1 da 500 por pedido; falla 2 guarda el tramo de `beto` como `"registradoPor":"ana"` sin error. Falla 3: 401 con usuario, en los dos entornos.
- EJ-N1.2: `Mate;3500` en los tres pasos; `Paso2` sin registro: excepción en `GetRequiredService` (sin host no se valida al construir).
- EJ-N1.7: sin `AddApplication` la app **arranca** en Development y `/localidades` da 500 («There is no registered service of type …LocalidadService»): los componentes con `[Inject]` no se validan al construir.

**Decisiones que se avisan:**
1. Carpetas de los E\* (PROPUESTA): `EJ-N1.2-Conceptos-DI/` y `EJ-N1.7-AddApplication/`, con README y SALIDA (forma de los E\* de `ART` §6).
2. EJ-N1.22: la autenticación es de juguete (encabezado `X-Usuario`, ILUSTRATIVO); `Program.cs` queda correcto y cada falla se provoca con una línea.
3. `Microsoft.Extensions.DependencyInjection.Abstractions` 10.0.12 ya estaba en la raíz (la sumó otra fase); no toqué `Directory.Packages.props`.
4. Sin volúmenes; se borraron dos volcados `core.*` que dejaron las fallas de rc 134.

**Para la presidencia:** sumar los 8 proyectos a `Ejemplos.sln` y las 4 filas al catálogo de `Ejemplos/README.md` (archivos comunes: no los toqué).

**Sin BLOQUEO.**
