# U-N3.3 · Ejecución (fase 1214, cap. 29)

2026-12-09. Ejecutor (019 §2.2). Sin commit.

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N3.7 (E) | no se corre (`JWT/capturas/10-…`, `12-…`). `LD/` en `19fa5b9` = remoto, pero `Guides/RestAPI/` sin versionar: rige la compuerta de `DET`, como en EJ-N3.1 | — | — |
| EJ-N3.8 (E\*) | corrido, `LE/` limpio en `1f02f40` (`src/WebBlazor.Login` en `e9dea2a`), sin E2E | `RG/Ejemplos/01-Clean/EJ-N3.8-Credencial-Fija-De-Laboratorio/SALIDA.md` | 1043 |
| EJ-N3.9 (AC) | copia de EJ-N4.19 más el ingreso | `RG/Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/SALIDA.md`: 171/171 con base; 2 fallas | 1035, 1037 (base), 1040, 1044, 1049 (final), 1052 (sln) |

**La forma de la cookie (la heredan 3.11, 3.14, 3.15, 4.12).** Sólo la API ve las cuentas: Identity (`AddIdentityCore` + `AddSignInManager`, `CuentasDbContext` en el esquema `identidad`) verifica la clave y emite la cookie `Identity.Application`, `.Tramos.Sesion`. El panel (sólo `Contracts`) manda usuario y clave a `POST /api/cuentas/ingreso` y copia el `Set-Cookie` al navegador; la lee con `AddCookie` del mismo esquema y nombre, `SetApplicationName("Tramos")` y `PersistKeysToFileSystem(Sesion__DirectorioDeClaves)`; `ReenvioDeLaSesion` (DelegatingHandler + `IHttpContextAccessor`) la reenvía. Fuentes: learn.microsoft.com/aspnet/core/security/cookie-sharing («Data protection keys and the app name must be shared among apps»; el esquema «must be used consistently within and across the shared cookie apps»); …/blazor/security/additional-scenarios, «Use a token handler for web API calls» («The token handler only executes on the server, so using HttpContext is safe»). Cliente con `UseCookies = false` (si no, mezcla cookies de personas).

**Lo que el siguiente tiene que saber.** Constantes en `Contracts/Cuentas/Sesion.cs`; política por omisión en API y panel; `OnRedirectToAccessDenied` → 403 ya está, ninguna operación lo pide; `ApiConBase` crea `operador` con clave inventada e ingresa; `ClienteSinSesion()`, `SesionDePrueba.Cookie`. `dotnet ef` pide `--context`.

**Decisiones que se avisan.**
1. Identity como sistema de la plataforma: SIN VERIFICAR como requisito (P-12); el ejemplo lo usa como criterio del material.
2. `Identity.EntityFrameworkCore` 10.0.12 y no la vigente 10.0.16 (pide Relational 10.0.16; el .nuspec, leído). Sumada a la raíz.
3. Nuevo `GET /api/cuentas/sesion`: el inicio del panel muestra a quién reconoce la API.
4. Nombre de la carpeta de EJ-N3.8: mío.

**Medido, para la escritura.** .NET 10 no redirige en `[ApiController]`: sin el evento, 401 con `Location: /Account/Login` (coincide con «Cookie login redirects are disabled for known API endpoints»). Tras la salida, una copia de la cookie sigue valiendo en la API (200). SIN VERIFICAR: sello de seguridad, bloqueo por intentos, digest de PostGIS, `--launch-profile` del README.

**Host:** `docker run` con turno; base en `--tmpfs`, sin volúmenes. R5: «share authentication cookies ASP.NET».
