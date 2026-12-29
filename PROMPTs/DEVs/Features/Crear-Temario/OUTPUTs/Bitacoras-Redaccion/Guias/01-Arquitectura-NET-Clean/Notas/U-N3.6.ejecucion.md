# U-N3.6 · Ejecución (fase 1214, cap. 32)

2026-12-09. Ejecutor (019 §2.2). Sin commit. Ruta en `RG/Ejemplos/01-Clean/`.

| Ejemplo | Estado | Salida | Turno |
| --- | --- | --- | --- |
| EJ-N3.15 (AC) | copia de EJ-N3.11 más el autor sobre las columnas de EJ-N2.11 | `EJ-N3.15-Autor-Sin-Suplantacion/SALIDA.md`: 197/197 con base (130 sin base); 2 fallas | 1088 (base), 1089 (sin cadena para `ef`), 1090 (migración), 1093 (final), 1095 (`sln add`) |

~10 min de cómputo. Digests en `SALIDA.md` (postgis `sha256:d15ce495…f21269`, sdk `sha256:212fe4cb…efe61e`), leídos con `docker image inspect`. Base en `--tmpfs`, sin volúmenes; `bin/obj` borrados.

**La forma.** Puerto, interceptor y `SinAutor` de EJ-N2.11, sin cambios. Nuevo: `WebAPI/Cuentas/AutorDeLaSesion.cs` (`IHttpContextAccessor`, `User.Identity.Name` sólo si `IsAuthenticated`; si no, lanza), registrado antes de `AddInfrastructure` (que usa `TryAddScoped<IAutorActual, SinAutor>`). El contrato y el Command no tienen campo de autor; `TramoResponse` no cambia.

**Medido.** Cuerpo con `autor`, `autorDelAlta` y `autorDeLaModificacion` falsos: 201 y la fila guarda `operador`; `otra.carga` firma con su nombre; fechas del servidor, alta = modificación. La app se conecta como `postgres`: la cuenta de base no es el autor (para T-N3.6.2). Falla 1 (autor del cuerpo, 3 archivos): `operador` deja el tramo firmado por `consulta`, nivel 1 sin permiso de alta, con 201. Falla 2 (sin registrar el adaptador): 500 y no escribe; el mensaje de `SinAutor` no se ve en la salida (deducido del código).

**Decisiones que se avisan.**
1. Sólo fecha y autor: la baja lógica de EJ-N2.11 no se trasladó (el despacho dice «columnas de fecha y autor»).
2. La migración `Trazabilidad` nueva (sobre `Bacheos`) da permisos también sobre `Bacheos`, sin `DELETE`.
3. La siembra de `ApiConBase` escribe los tramos con un contexto propio y el autor `siembra.de.prueba`: sin pedido no hay autor.
4. Sin corrida con `curl`: la API no publica el autor y la base de la app vacía da 422. El autor se mide con `WebApplicationFactory` contra PostgreSQL y SQL aparte.

**Pendiente.** HC-8, criterio 3 (ver con sesión fecha y autor de la última modificación) y 4 (bacheo): sin endpoint de modificación ni de bacheo en la cadena. La cuenta de base de la app en `tramos_aplicacion` sin superusuario no se probó (sólo `postgres`).

**Para la presidencia.** Sigue corriendo `guias-n36-pg` (turno 1010, de la 1146, activo desde 09:57 UTC): no es mío; no lo toqué.

**Fuente (abierta, 2026-12-09).** learn.microsoft.com/aspnet/core/fundamentals/use-http-context (act. 2026-12-03): «The `HttpContext.User` property is used to get or set the user, represented by `ClaimsPrincipal`, for the request. The `ClaimsPrincipal` is typically set by ASP.NET Core authentication»; «`IHttpContextAccessor.HttpContext` might be `null` if accessed outside of the request flow».

**Sin BLOQUEO.**
