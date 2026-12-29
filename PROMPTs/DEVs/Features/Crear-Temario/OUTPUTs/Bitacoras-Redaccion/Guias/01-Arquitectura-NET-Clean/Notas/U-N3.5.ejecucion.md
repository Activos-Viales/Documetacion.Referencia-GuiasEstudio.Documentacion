# U-N3.5 · Ejecución (fase 1214, cap. 31)

2026-12-09. Ejecutor (019 §2.2). Sin commit.

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N3.14 (AC) | copia de EJ-N3.9 más los secretos | `RG/Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo/SALIDA.md`: 124 sin base, 173 con base; 3 fallas | 1058 (base), 1059, 1074 (paso 5), 1078 (sln) |
| EJ-N3.13 (E) | no se corre. `REST` §4.6 (L1076) y §11.3 (L4450); `JWT/src/RestApiJwt.{Auth,Api}/appsettings.json:L11`, `SigningKey` «SOLO-DESARROLLO-…» [E1: grep]. `LD/` en `19fa5b9`, pero `Guides/RestAPI/` sin versionar: no está en el remoto público; se cita como en EJ-N3.7 | — | — |
| EJ-N3.8 («malo») | ya corrido por U-N3.3; su `SALIDA.md` trae el `grep` de la constante | `…/EJ-N3.8-Credencial-Fija-De-Laboratorio/SALIDA.md` | — |

**Lo que suma EJ-N3.14.** `UserSecretsId` (de `dotnet user-secrets init`, con BOM); `Configuracion/OpcionesDeLaBase.cs` (`[Required]` con mensaje) + `AddOptions…BindConfiguration("ConnectionStrings").ValidateDataAnnotations().ValidateOnStart()`; `tests/…WebAPI.Tests/Secretos/` (no arranca sin cadena; ningún `appsettings*.json` de `src/` con secreto) y `ApiSinBase.cs` (`Host=sin-base`, para las 2 pruebas sin base). Panel sin cambios. Sin paquetes nuevos.

**Medido, para la escritura.** Secret Manager sólo en `Development` (en `Production` no arranca, rc 134); `dotnet ef` lee Secret Manager; `secrets.json` en `~/.microsoft/usersecrets/<id>/`, `-rw-------`, JSON plano; `grep` de las claves en la carpeta: nada; otro `HOME` (otra computadora): no arranca; con `ConnectionStrings__Tramos`, sí. La prueba no ve constantes en C# (EJ-N3.8).

**Fuentes (abiertas hoy).** learn.microsoft.com/aspnet/core/security/app-secrets (act. 2026-12-04): «It's for development purposes only»; «calls the AddUserSecrets method when the EnvironmentName property is Development»; «All platforms support the double underscore (`__`) syntax»; ruta `~/.microsoft/usersecrets/<user_secrets_id>/secrets.json`. learn.microsoft.com/dotnet/core/extensions/options (act. 2026-12-02): «The validation occurs at runtime, but you can configure it to occur at startup by instead chaining a call to `ValidateOnStart`».

**Decisiones que se avisan.**
1. T-N3.5.3 con la cadena de conexión y no con `JwtOptions` (sin fuente): el patrón de opciones tiene fuente oficial.
2. Sólo la API usa Secret Manager; la ruta del anillo de claves no es secreta (`Sesion__DirectorioDeClaves`).
3. La contraseña de la base de la corrida se generó y no es `guias` (sí en la falla del paso 6, a propósito).

**Incidencias.** `parar` del guion usó SIGINT, que bash ignora en procesos de fondo: la API quedó viva 10 min en 7.3. Maté mis dos procesos `Tramos.WebAPI` (uid propio) con `kill -TERM`; no los de EJ-N3.11. El primer paso 5 (`~Secretos`) corrió las 37 de la API (SIN EXPLICAR): repetido con el nombre completo (1074). Digest de PostGIS: SIN VERIFICAR. `Ejemplos.sln`: sólo altas (174 líneas, 0 bajas). R5: «user secrets ValidateOnStart».
