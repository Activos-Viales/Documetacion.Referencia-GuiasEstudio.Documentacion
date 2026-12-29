<a id="u-n3-3"></a>
## U-N3.3 Autenticación

Marca PPS: esencial<!-- etapa 6: PC:L277 --> · el token Bearer (JWT) de la API, sin fuente en el Plan

**Qué es.** Al terminar [U-N3.2](#u-n3-2), la API del tramo pide una credencial en cada operación, pero el token con que se la prueba lo firma la propia prueba; y el panel de [U-N4.9](#u-n4-9)<!-- etapa 6 --> muestra un «Usuario de ejemplo» que nadie eligió. Nadie ingresa de verdad. Esta unidad resuelve las dos cosas con una sola pieza: la persona escribe su usuario y su clave en el panel, el sistema de identidad de la plataforma la reconoce y, desde ahí, cada pedido lleva una credencial con la que la API sabe quién llama. Distingue además las dos respuestas de rechazo, 401 («no sé quién sos») y 403 («sé quién sos, y no podés»). Qué puede hacer cada nivel, la otra mitad del 403, es de [U-N3.4](#u-n3-4).

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), que construye el ingreso del esqueleto. Toca las porciones del tramo (E1) y del bacheo (E2), porque las dos operaciones piden ahora una persona identificada, en el panel web Blazor Interactive Server (C2). E1 a E7 son los escenarios del caso y C1 a C5 sus contextos, definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 -->, [contextos](#mr-contextos)<!-- etapa 6 -->); C1, por ejemplo, es el método: tradicional o SDD.

**Qué deja.** Configurar el ingreso del panel con la cuenta guardada por el sistema de identidad, y demostrar, con la API y con el panel corriendo, que una consulta sin credencial responde 401 y la misma consulta con la cookie del ingreso responde 200. Se comprueba como pide esta unidad, con el 401 y el 200 mostrados ante un compañero, que es el punto 1 de la definición de terminado del Plan de Trabajo de la PPS: «criterios de aceptación demostrados ante un compañero»<!-- etapa 6: PA:L239 -->; aquí, con las pruebas del ingreso de EJ-N3.9 en verde y el recorrido de punta a punta del paso 7 de su `SALIDA.md` repetido ante otra persona.

**Qué hay que saber antes.**
- [U-N3.1](#u-n3-1) (guía 1, la API del tramo): la API que aquí se protege.
- [U-N3.2](#u-n3-2) (guía 1, el contrato): la política de respaldo, el requisito de seguridad en el documento y el token de prueba; aquí el documento cambia el esquema que declara.
- [U-N4.1](#u-n4-1)<!-- etapa 6 --> y [U-N4.9](#u-n4-9)<!-- etapa 6 --> (guía 1, la página Interactive Server y el cascarón del panel): el panel al que se ingresa.
- [U-N1.10](#u-n1-10)<!-- etapa 6 --> (guía 1, `Program.cs` y el pipeline): aquí se suman servicios y dos piezas del pipeline, `UseAuthentication` y `UseAuthorization`.
- [U-N2.3](#u-n2-3)<!-- etapa 6 --> (guía 1, las migraciones): las cuentas llegan a la base con una migración propia.
- **Prerrequisito invertido.** La matriz nivel × operación se da hecha en `Caso-De-Estudio.md` §6; esta unidad usa sólo su columna «Sin identificar» (401). Se aprende a convertir en políticas en [U-N3.4](#u-n3-4).

**Ejemplo base: EJ-N3.9 (AC, construido).** Atraviesa las tres secciones; cada una lo nombra y usa una parte.
- **Qué demuestra:** cómo sabe la API quién llama y cómo ingresa la persona al panel. Sin cookie, la API responde 401 y el panel manda a la página de ingreso; la API verifica la clave con ASP.NET Core Identity y emite una cookie de sesión; el panel la lee con las mismas claves y se la reenvía a la API en cada pedido; con la cookie, la misma consulta da 200.
- **Precondiciones:** la carpeta de EJ-N3.16 ([T-N3.1.5](#t-n3-1-5)) con el panel de EJ-N4.19 ([U-N4.9](#u-n4-9)<!-- etapa 6 -->), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base y el recorrido de punta a punta, `postgis/postgis:18-3.7`. Las cuentas y sus claves se inventan en cada corrida: ILUSTRATIVAS.
- **Qué suma:** las cuentas (`CuentasDbContext`, en el esquema `identidad`, con su migración `Cuentas`); Identity, la cookie de sesión y el anillo de claves compartido en la API; el ingreso, la sesión y la salida como endpoints de la API; el primer administrador; la cookie como esquema de seguridad del documento OpenAPI; en el panel, la misma cookie, la página de ingreso, el reenvío de la cookie y el usuario de la sesión en el menú.
- **Paquetes:** `Microsoft.AspNetCore.Identity.EntityFrameworkCore` 10.0.12, la versión de EF Core del repositorio (la [10.0.16](https://www.nuget.org/packages/Microsoft.AspNetCore.Identity.EntityFrameworkCore/10.0.16), vigente en nuget.org el 2026-12-09, pide EF Core Relational 10.0.16 entre sus dependencias, y el repositorio fija 10.0.12); `Microsoft.AspNetCore.OpenApi` 10.0.16, como en EJ-N3.6. La cookie, Data Protection y `SignInManager` vienen con el framework (`Directory.Packages.props` de la raíz del repositorio de guías).
- **Resultado esperado, medido:** 122 pruebas en verde sin base (y 49 ignoradas, las de base) y 171 con base; dos fallas provocadas (la API sin el evento del 401, y el panel con otro directorio de claves).
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `aa7a889`.

**Temas.** [T-N3.3.1 Autenticación frente a autorización](#t-n3-3-1) · [T-N3.3.2 Cookie y token Bearer](#t-n3-3-2) · [T-N3.3.3 Sistema de identidad de la plataforma](#t-n3-3-3)

<a id="t-n3-3-1"></a>
### T-N3.3.1 Autenticación frente a autorización

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.9 (AC, construido; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A separar las dos preguntas que el servidor se hace ante cada pedido, quién es y qué puede hacer, a contestar cada rechazo con su código (401 o 403) y a escribir la prueba que se pone en rojo si la API, en vez de contestar, manda a una página de ingreso.

**Qué se necesita.** La API del tramo de [U-N3.1](#u-n3-1) y la política de respaldo de [T-N3.2.2](#t-n3-2-2).

HTTP no recuerda a nadie: cada pedido llega solo, y el servidor tiene que averiguar de nuevo quién lo manda. Esa averiguación es la autenticación, y es distinta de la decisión que viene después, si esa persona puede hacer lo que pide. Confundirlas lleva a contestar mal: a decirle «no tenés permiso» a quien todavía no se identificó, o a mandar a una página de ingreso a un programa que no tiene pantalla. La sección muestra las dos piezas en el pipeline de la API y las respuestas medidas en EJ-N3.9. Le sirve a quien construye la API y a quien escribe sus pruebas.

#### 2. Definición

**Si HTTP no recuerda al cliente, ¿cómo sabe el servidor quién llama?**

**Respuesta: por la autenticación, que en cada pedido reconstruye la identidad de quien llama a partir de una credencial que el pedido trae.**

Microsoft la define así: «Authentication is the process of determining a user's identity. Authorization is the process of determining whether a user has access to a resource» ([Microsoft Learn, *Overview of ASP.NET Core Authentication*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/?view=aspnetcore-10.0), vista 10.0). En ASP.NET Core, el resultado es un `ClaimsPrincipal` en `HttpContext.User`: la identidad de quien llama, con sus datos (*claims*, [T-N3.3.2](#t-n3-3-2)). **Qué no es:** la autorización. La autenticación contesta «¿quién sos?»; la autorización, «¿podés hacer esto?», y necesita la respuesta de la primera. Tampoco es el ingreso: el ingreso pasa una vez, cuando la persona escribe su clave ([T-N3.3.3](#t-n3-3-3)); la autenticación pasa en cada pedido, con la credencial que dejó el ingreso.

**¿Qué le contesta la API a quien no pudo identificar, y qué a quien identificó pero no deja pasar?**

**Respuesta: 401 a quien no trae una credencial válida, y 403 a quien la trae pero no tiene permiso para esa operación.**

La especificación de HTTP: «The 401 (Unauthorized) status code indicates that the request has not been applied because it lacks valid authentication credentials for the target resource» ([RFC 9110, §15.5.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2)); «The 403 (Forbidden) status code indicates that the server understood the request but refuses to fulfill it» ([RFC 9110, §15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4)). El nombre del 401, *Unauthorized*, engaña: el código habla de credenciales, no de permisos. Resuelve que quien llama sepa qué hacer: con un 401, conseguir una credencial (ingresar); con un 403, nada, porque ingresar de nuevo no le da el permiso. **Qué no es:** un rechazo de negocio. Que un tramo no pueda darse de alta porque su ruta no existe es una regla del caso, y contesta 422 aunque la persona tenga todos los permisos: «La autorización no es validación de negocio. […] su incumplimiento produce `409` o `422`, no `403`» ([Lab-Documentos, *Autenticación y autorización*, L46](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md#L46); en adelante, `TAUTH`). La matriz del caso fija los tres valores para cada operación: «403 es "identificado, sin permiso"; 401, "no identificado"» (`Caso-De-Estudio.md` §6).

**¿Qué hace el servidor cuando una operación pide identidad y el pedido no la trae?**

**Respuesta: lanza un desafío (*challenge*), y la forma del desafío la decide el esquema de la credencial: la cookie manda a una página de ingreso; el token contesta 401.**

«An authentication challenge is invoked by Authorization when an unauthenticated user requests an endpoint that requires authentication»; sus ejemplos: «A cookie authentication scheme redirecting the user to a login page» y «A JWT bearer scheme returning a 401 result with a `www-authenticate: bearer` header». El caso del 403 se llama *forbid*: «A cookie authentication scheme redirecting the user to a page indicating access was forbidden» y «A JWT bearer scheme returning a 403 result» (las dos, de [*Overview of ASP.NET Core Authentication*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/?view=aspnetcore-10.0)). Ahí está la trampa de esta unidad: el panel y la API usan la misma cookie, y la redirección que le sirve a una persona en el navegador no le sirve a un programa. **Qué no es:** el 401. El desafío es la acción del servidor; el 401 es una de sus formas, y la redirección a una página de ingreso es otra. Tampoco es una regla de la API. Es el comportamiento del esquema, y en una API se cambia: desde .NET 10, «unauthenticated and unauthorized requests made to known API endpoints protected by cookie authentication now result in 401 and 403 responses rather than redirecting to a login or access-denied URI», pero «The 401 and 403 responses still include a `Location` header holding the login or access-denied URI. Only the status code changes» ([Microsoft Learn, *Cookie login redirects are disabled for known API endpoints*](https://learn.microsoft.com/en-us/aspnet/core/breaking-changes/10/cookie-authentication-api-endpoints?view=aspnetcore-10.0), actualizada el 2026-11-11). EJ-N3.9 lo midió: sin el evento que lo corrige, la API contesta 401 con un `Location` hacia una página que no tiene (parte 4, falla provocada).

**¿Dónde, en el camino del pedido, se hace cada pregunta?**

**Respuesta: en dos piezas del pipeline, en este orden: `UseAuthentication`, que lee la credencial y arma la identidad, y `UseAuthorization`, que decide con esa identidad si el pedido sigue.**

Resuelve que el controlador no tenga que preguntar nada: cuando el pedido llega a la acción, ya pasó las dos. Microsoft pide el orden: «Call `UseAuthentication` before any middleware that depends on users being authenticated» (*Overview of ASP.NET Core Authentication*). **Qué no es:** la protección de una operación. Configurar la autenticación no protege nada por sí solo: «Configuring authentication doesn't automatically restrict access to endpoints. To require authenticated users by default in a server-side app, configure a fallback authorization policy» (misma página). EJ-N3.9 conserva la política de respaldo de [T-N3.2.2](#t-n3-2-2): todo pide sesión salvo lo marcado `AllowAnonymous`. Por qué una operación nueva queda protegida sin marcarla se trata en [T-N3.4.2](#t-n3-4-2).

```mermaid
flowchart LR
  P["Pedido"] --> A["UseAuthentication<br/>¿trae una credencial válida?<br/>arma HttpContext.User"]
  A --> Z{"UseAuthorization<br/>¿la operación pide algo?"}
  Z -- "AllowAnonymous" --> C["Controlador"]
  Z -- "pide sesión y no hay identidad" --> R401["challenge: 401"]
  Z -- "hay identidad y no alcanza" --> R403["forbid: 403<br/>(los niveles, U-N3.4)"]
  Z -- "hay identidad y alcanza" --> C
  C --> N["Regla del caso:<br/>422 si no se cumple"]
```

Términos de apoyo: autenticación, autorización, credencial, identidad (`ClaimsPrincipal`), desafío (*challenge*), prohibición (*forbid*), esquema de autenticación.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Consultar un tramo pide una persona identificada: sin ella, 401 (`Caso-De-Estudio.md` §6, HC-3). Dar de alta un tramo también; el 403 del nivel 1 llega con [U-N3.4](#u-n3-4) | C2: en el panel web, el 401 se ve como una vuelta a la página de ingreso; en la API, como el código. C1: igual con B y con C |
| E2 | Lo mismo para el bacheo (HC-5): la columna «Sin identificar» es 401 en cada fila | Igual que en E1 |
| E3 | No aplica en esta unidad: el técnico QGIS trabaja contra la base, no por la API (`Caso-De-Estudio.md` §6, «Lo que la matriz no cubre»); su cuenta de base es de la guía 1, N2 | — |
| E4 | Al levantar desde cero, la API tiene que responder 401 sin credencial igual que en la computadora de desarrollo: es una de las respuestas que la demostración puede mostrar | C3: vale en el compromiso |
| E5 | No aplica aquí: el ingreso en la app de teléfono lo enseña la guía 7, [T-N13.6.5](#t-n13-6-5)<!-- etapa 6 --> | C2 (captura MAUI) |
| E6 | No aplica: la extensión no se construye en el compromiso | — |
| E7 | La columna «Sin identificar» de la matriz es un criterio de aceptación más de cada historia: «dado alguien sin identificar, cuando consulta, entonces 401» | C1: con B, sale de la tarea; con C, de la spec |

En C1 no hay diferencia de método: con B o con C, el 401 y el 403 son los mismos; cambia sólo dónde se escriben como criterio.

#### 4. Ejemplos concretos

**EJ-N3.9 (AC, construido; ver la apertura).** Esta sección usa el `Program.cs` de la API y las pruebas del ingreso. Precondiciones: las de la apertura. Resultado esperado: sin cookie, 401 con `application/problem+json` y sin `Location`; con la cookie del ingreso, 200; con una cookie alterada, 401; sin el evento `OnRedirectToLogin`, la prueba del 401 en rojo. Dónde: `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/`, `SALIDA.md` (pasos 5, 6 y 7.1), en la revisión `aa7a889`.

**`src/EJ-N3.9.Tramos.WebAPI/Program.cs`**, completo. Respecto de EJ-N3.6 cambian el anillo de claves, la identidad, la cookie con sus dos eventos, el esquema del documento y el primer administrador; la política de respaldo ya estaba. Las líneas del anillo de claves se explican en [T-N3.3.2](#t-n3-3-2), y las de Identity y el primer administrador, en [T-N3.3.3](#t-n3-3-3).

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.DataProtection;
using Microsoft.AspNetCore.Identity;
using Tramos.Application.AltaDeTramo;
using Tramos.Application.Lectura;
using Tramos.Contracts.Cuentas;
using Tramos.Infrastructure;
using Tramos.WebAPI.Cuentas;
using Tramos.WebAPI.OpenApi;

// Primera mitad: registrar en el contenedor lo que la aplicación usa.
var builder = WebApplication.CreateBuilder(args);

// La base: la cadena de conexión «Tramos» sale de la configuración (en desarrollo, de la variable de entorno
// ConnectionStrings__Tramos; nunca del repositorio). Program.cs no nombra el motor: lo elige AddInfrastructure.
builder.Services.AddInfrastructure(builder.Configuration.GetConnectionString("Tramos"));

builder.Services.AddControllers();                 // los controladores, con su validación
builder.Services.AddProblemDetails();              // los errores, en formato ProblemDetails
builder.Services.AddScoped<AltaDeTramoHandler>();  // el caso de uso del alta, tal cual
builder.Services.AddScoped<ObtenerTramoPorIdHandler>(); // la consulta por Id, que devuelve el modelo de lectura

// El anillo de claves con que se cifra la cookie. Para que el panel lea la cookie que emite esta API, las dos usan el
// mismo nombre de aplicación y el mismo directorio de claves (Sesion__DirectorioDeClaves, fuera del repositorio:
// quien tiene las claves puede fabricar una sesión). Sin directorio, las claves van al lugar que ASP.NET Core elige
// según el entorno (con HOME, la carpeta .aspnet/DataProtection-Keys del usuario; si no hay ninguno, sólo la memoria
// del proceso), y en un contenedor se pierden con él: las sesiones dejan de valer.
var proteccion = builder.Services.AddDataProtection().SetApplicationName(Sesion.Aplicacion);
var directorioDeClaves = builder.Configuration["Sesion:DirectorioDeClaves"];
if (!string.IsNullOrEmpty(directorioDeClaves))
    proteccion.PersistKeysToFileSystem(new DirectoryInfo(directorioDeClaves));

// Quién llama: el sistema de identidad de la plataforma (ASP.NET Core Identity) guarda las cuentas y verifica la
// clave; la sesión viaja en una cookie con el esquema Identity.Application.
builder.Services.AddAuthentication(IdentityConstants.ApplicationScheme)
    .AddIdentityCookies();
builder.Services.AddIdentityCore<IdentityUser>()
    .AddSignInManager()            // el ingreso: verifica la clave, cuenta los intentos y emite la cookie
    .AddAlmacenDeCuentas();        // dónde están las cuentas: lo decide Infrastructure
builder.Services.ConfigureApplicationCookie(opciones =>
{
    opciones.Cookie.Name = Sesion.Cookie;
    opciones.Cookie.HttpOnly = true;               // el JavaScript de la página no la puede leer
    opciones.Cookie.SameSite = SameSiteMode.Lax;   // desde otro sitio viaja sólo al navegar con GET, nunca en su POST
    opciones.ExpireTimeSpan = TimeSpan.FromHours(8);
    opciones.SlidingExpiration = true;

    // Una API no manda a nadie a una página de ingreso: responde con el código y nada más. Desde .NET 10, en los
    // controladores con [ApiController] el manejador de la cookie ya responde 401 y 403 en lugar de redirigir, pero
    // deja un encabezado Location hacia /Account/Login, una página que esta API no tiene. Con estas dos líneas sale
    // sólo el código, y en todos los endpoints.
    opciones.Events.OnRedirectToLogin = contexto =>
    {
        contexto.Response.StatusCode = StatusCodes.Status401Unauthorized;   // no sé quién sos
        return Task.CompletedTask;
    };
    opciones.Events.OnRedirectToAccessDenied = contexto =>
    {
        contexto.Response.StatusCode = StatusCodes.Status403Forbidden;      // sé quién sos, y no podés
        return Task.CompletedTask;
    };
});

// Toda operación pide sesión salvo la que se marca pública a propósito (AllowAnonymous). Es la fila «Sin
// identificar → 401» de la matriz nivel × operación del caso. Los niveles 1 y 2 (403) todavía no están.
builder.Services.AddAuthorization(opciones =>
    opciones.FallbackPolicy = new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build());

// El documento OpenAPI declara el esquema de la cookie y, en cada operación que la pide, el requisito y su 401.
builder.Services.AddOpenApi(opciones =>
{
    opciones.AddDocumentTransformer<EsquemaDeCookie>();
    opciones.AddOperationTransformer<SeguridadDeCadaOperacion>();
});

// Segunda mitad: armar el pipeline que recorre cada pedido.
var app = builder.Build();

app.UseExceptionHandler();   // una excepción que nadie capturó sale como 500, en ProblemDetails y sin detalles internos
app.UseStatusCodePages();    // un 401, un 404 o un 405 sin cuerpo también sale en ProblemDetails

app.UseAuthentication();     // lee la cookie, si viene
app.UseAuthorization();      // decide: sin usuario identificado, 401

// El documento, sólo en desarrollo y público a propósito: quien llama lo lee antes de tener sesión.
if (app.Environment.IsDevelopment())
    app.MapOpenApi().AllowAnonymous();

// Las capas que la WebAPI alcanza por sus referencias. No es una operación del caso: queda pública y fuera del
// documento, como en los pasos anteriores.
app.MapGet("/capas", () => new[]
{
    Tramos.Domain.Capa.Nombre,
    Tramos.Application.Capa.Nombre,
    Tramos.Infrastructure.Capa.Nombre,
    Tramos.Contracts.Capa.Nombre,
}).AllowAnonymous().ExcludeFromDescription();

app.MapControllers();        // sin esta línea, ningún controlador recibe pedidos

// El primer arranque: si no hay cuentas y la configuración trae AdministradorInicial, se crea esa cuenta.
await PrimerAdministrador.CrearSiFaltaAsync(app.Services, app.Configuration);

app.Run();
```

Qué mirar: los dos eventos de la cookie cambian la redirección por el código, y nada más; `UseAuthentication` va antes de `UseAuthorization`; el documento y `/capas` son públicos a propósito.

**`tests/EJ-N3.9.Tramos.WebAPI.Tests/Api/IngresoTests.cs`**, completo. Son pruebas con base (`[Category("Base")]`): levantan la API contra PostgreSQL. La prueba del 401 afirma tres cosas: el código, que no haya `Location` y que el cuerpo sea ProblemDetails.

```csharp
using System.Net.Http.Json;
using Tramos.Contracts.Cuentas;

namespace Tramos.WebAPI.Tests.Api;

/// <summary>
/// Quién llama: sin cookie, 401; con la cookie que emitió el ingreso, la misma consulta da 200. El valor de la cookie
/// es un secreto mientras dura la sesión: la salida de las pruebas lo muestra tapado.
/// </summary>
[Category("Base")]
[TestFixture]
public class IngresoTests : ApiConBase
{
    private const string Consulta = "/api/tramos?ruta=RN9999";

    private static string Tapar(string setCookie)
    {
        var (par, atributos) = (setCookie.Split(';', 2)[0], setCookie.Contains(';') ? setCookie[setCookie.IndexOf(';')..] : "");
        var valor = par[(par.IndexOf('=') + 1)..];
        return $"{par[..par.IndexOf('=')]}=<{valor.Length} caracteres>{atributos}";
    }

    private async Task<string> IngresarAsync(HttpClient cliente)
    {
        var ingreso = await cliente.PostAsJsonAsync("/api/cuentas/ingreso", new IngresoRequest(Operador, ClaveDelOperador));
        Assert.That((int)ingreso.StatusCode, Is.EqualTo(204));
        var setCookie = ingreso.Headers.GetValues("Set-Cookie").Single(v => v.StartsWith(Sesion.Cookie + "="));
        TestContext.Out.WriteLine($"< 204; Set-Cookie: {Tapar(setCookie)}");
        return setCookie;
    }

    [Test]
    public async Task Sin_cookie_la_consulta_responde_401_y_no_redirige()
    {
        using var anonimo = ClienteSinSesion();

        var respuesta = await anonimo.GetAsync(Consulta);
        var cuerpo = await respuesta.Content.ReadAsStringAsync();
        TestContext.Out.WriteLine($"GET {Consulta}, sin cookie -> {(int)respuesta.StatusCode} {respuesta.Content.Headers.ContentType}");
        TestContext.Out.WriteLine(cuerpo);

        Assert.That((int)respuesta.StatusCode, Is.EqualTo(401));
        Assert.That(respuesta.Headers.Location, Is.Null, "una API no manda a una página de ingreso");
        Assert.That(respuesta.Content.Headers.ContentType?.MediaType, Is.EqualTo("application/problem+json"));
    }

    [Test]
    public async Task Con_la_cookie_del_ingreso_la_misma_consulta_responde_200()
    {
        using var cliente = ClienteSinSesion();
        var setCookie = await IngresarAsync(cliente);

        Assert.That(setCookie.ToLowerInvariant(), Does.Contain("httponly").And.Contain("samesite=lax").And.Contain("path=/"));

        using var pedido = new HttpRequestMessage(HttpMethod.Get, Consulta);
        pedido.Headers.Add("Cookie", setCookie.Split(';')[0]);
        var respuesta = await cliente.SendAsync(pedido);
        TestContext.Out.WriteLine($"GET {Consulta}, con la cookie -> {(int)respuesta.StatusCode}");
        TestContext.Out.WriteLine(await respuesta.Content.ReadAsStringAsync());

        Assert.That((int)respuesta.StatusCode, Is.EqualTo(200));
    }

    [TestCase(Operador, "Clave-equivocada-1")]
    [TestCase("nadie", "Clave-equivocada-1")]
    public async Task Un_ingreso_rechazado_da_401_sin_cookie_y_sin_decir_que_fallo(string usuario, string clave)
    {
        using var cliente = ClienteSinSesion();

        var respuesta = await cliente.PostAsJsonAsync("/api/cuentas/ingreso", new IngresoRequest(usuario, clave));
        var cuerpo = await respuesta.Content.ReadAsStringAsync();
        TestContext.Out.WriteLine($"POST ingreso ({usuario}) -> {(int)respuesta.StatusCode} {cuerpo}");

        Assert.That((int)respuesta.StatusCode, Is.EqualTo(401));
        Assert.That(respuesta.Headers.TryGetValues("Set-Cookie", out var cookies)
            && cookies.Any(c => c.StartsWith(Sesion.Cookie + "=")), Is.False, "sin cookie de sesión");
        Assert.That(cuerpo, Does.Contain("Usuario o clave incorrectos."));
    }

    [Test]
    public async Task La_sesion_dice_a_quien_reconoce_la_API()
    {
        var (estado, _, cuerpo) = await PedirAsync(HttpMethod.Get, "/api/cuentas/sesion");

        Assert.That((int)estado, Is.EqualTo(200));
        Assert.That(cuerpo, Is.EqualTo("""{"usuario":"operador"}"""));
    }

    [Test]
    public async Task Una_cookie_alterada_da_401()
    {
        using var cliente = ClienteSinSesion();
        var par = (await IngresarAsync(cliente)).Split(';')[0];
        var medio = par.Length / 2;
        var alterada = par[..medio] + (par[medio] == 'A' ? 'B' : 'A') + par[(medio + 1)..];

        using var pedido = new HttpRequestMessage(HttpMethod.Get, Consulta);
        pedido.Headers.Add("Cookie", alterada);
        var respuesta = await cliente.SendAsync(pedido);
        TestContext.Out.WriteLine($"GET {Consulta}, con un carácter cambiado en la cookie -> {(int)respuesta.StatusCode}");

        Assert.That((int)respuesta.StatusCode, Is.EqualTo(401));
    }

    [Test]
    public async Task La_salida_le_pide_al_navegador_que_borre_la_cookie()
    {
        var respuesta = await Cliente.PostAsync("/api/cuentas/salida", null);
        var setCookie = respuesta.Headers.GetValues("Set-Cookie").Single(v => v.StartsWith(Sesion.Cookie + "="));
        TestContext.Out.WriteLine($"POST salida -> {(int)respuesta.StatusCode}; Set-Cookie: {setCookie}");

        Assert.That((int)respuesta.StatusCode, Is.EqualTo(204));
        Assert.That(setCookie, Does.StartWith($"{Sesion.Cookie}=;").And.Contain("expires=Thu, 01 Jan 1970"));
    }
}
```

**`tests/EJ-N3.9.Tramos.WebAPI.Tests/Api/ApiConBase.cs`**, completo. Es la base de las pruebas con base de EJ-N3.16; ahora, antes de cada prueba, crea la cuenta `operador` con una clave inventada en la corrida e ingresa con ella, y ofrece `ClienteSinSesion()`, un cliente que no guarda cookies ni sigue redirecciones.

```csharp
using System.Net;
using System.Net.Http.Json;
using System.Text;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Npgsql;
using Tramos.Contracts.Cuentas;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence;
using Tramos.Infrastructure.Persistence.Cuentas;

namespace Tramos.WebAPI.Tests.Api;

/// <summary>
/// La API entera dentro del proceso de la prueba (WebApplicationFactory), contra PostgreSQL. Cada prueba parte de
/// la base del conjunto de ejemplo del caso: borrada, migrada y sembrada (zonas 1 y 2; rutas RN9999, RN9998 y
/// RH0001; tramos RN99990020 y RN99990030).
///
/// La conexión sale de la variable ConnectionStrings__TramosPruebas, propia de las pruebas, con «_api» al final del
/// nombre de la base: así no choca con las pruebas de Infrastructure, que usan la misma variable y pueden correr a
/// la vez. Se le pasa a la API como su cadena «Tramos», y la base de la aplicación no se toca aunque su variable
/// esté puesta. Sin la variable de las pruebas, quedan ignoradas, no fallan. Cada clase que hereda lleva la
/// categoría «Base».
///
/// La API pide sesión. Cada prueba parte también con una cuenta, «operador», cuya clave se inventa en cada corrida
/// (no está escrita en ningún lado), y el cliente de las pruebas ingresa con ella: guarda la cookie y la manda sola.
/// </summary>
public abstract class ApiConBase
{
    public const string Variable = "ConnectionStrings__TramosPruebas";
    protected const string Operador = "operador";
    protected static readonly string ClaveDelOperador = $"Prueba-1{Guid.NewGuid():N}";

    private string _conexion = "";
    private WebApplicationFactory<Program> _fabrica = null!;
    protected HttpClient Cliente { get; private set; } = null!;
    protected IServiceProvider Servicios => _fabrica.Services;

    /// <summary>Un cliente sin sesión, que no guarda cookies ni sigue redirecciones: lo que llega es lo que se ve.</summary>
    protected HttpClient ClienteSinSesion() =>
        _fabrica.CreateClient(new WebApplicationFactoryClientOptions { HandleCookies = false, AllowAutoRedirect = false });

    [OneTimeSetUp]
    public void LevantarLaApi()
    {
        var variable = Environment.GetEnvironmentVariable(Variable) ?? "";
        if (variable == "")
            Assert.Ignore($"Sin base: falta la variable {Variable}.");

        var cadena = new NpgsqlConnectionStringBuilder(variable);
        cadena.Database = (cadena.Database ?? cadena.Username) + "_api";
        _conexion = cadena.ConnectionString;

        _fabrica = new WebApplicationFactory<Program>().WithWebHostBuilder(web =>
        {
            web.UseSetting("ConnectionStrings:Tramos", _conexion);
            web.UseSetting("Logging:LogLevel:Microsoft.EntityFrameworkCore", "Warning");
        });
        Cliente = _fabrica.CreateClient();
    }

    [OneTimeTearDown]
    public void Apagar()
    {
        Cliente?.Dispose();
        _fabrica?.Dispose();
    }

    [SetUp]
    public async Task BaseDelConjuntoDeEjemplo()
    {
        await using var ambito = _fabrica.Services.CreateAsyncScope();
        var db = ambito.ServiceProvider.GetRequiredService<TramosDbContext>();

        // La API de la prueba trabaja sobre la base de las pruebas, no sobre la de la aplicación.
        Assert.That(db.Database.GetDbConnection().Database,
            Is.EqualTo(new NpgsqlConnectionStringBuilder(_conexion).Database));

        await db.Database.EnsureDeletedAsync();
        await db.Database.MigrateAsync();
        db.Zonas.AddRange(Zona.Crear(1, "Zona Norte"), Zona.Crear(2, "Zona Sur"));
        db.Rutas.AddRange(
            Ruta.Crear("RN9999", "Ruta de ejemplo", 1),
            Ruta.Crear("RN9998", "Ruta del puerto", 1),
            Ruta.Crear("RH0001", "Ruta del sur", 2));
        var tramos = ambito.ServiceProvider.GetRequiredService<ITramoRepository>();
        await tramos.AddAsync(Tramo.Crear(CodigoDeTramo.Crear("RN99990020"), Superficie.Pavimentada, 0m, 12.5m));
        await tramos.AddAsync(Tramo.Crear(CodigoDeTramo.Crear("RN99990030"), Superficie.NoPavimentada, 12.5m, 20m));
        await db.SaveChangesAsync();

        // Las cuentas, en su esquema, con su propia migración; y la cuenta de las pruebas.
        await ambito.ServiceProvider.GetRequiredService<CuentasDbContext>().Database.MigrateAsync();
        var cuentas = ambito.ServiceProvider.GetRequiredService<UserManager<IdentityUser>>();
        var creada = await cuentas.CreateAsync(new IdentityUser(Operador), ClaveDelOperador);
        Assert.That(creada.Succeeded, Is.True, string.Join(" ", creada.Errors.Select(e => e.Description)));

        var ingreso = await Cliente.PostAsJsonAsync("/api/cuentas/ingreso", new IngresoRequest(Operador, ClaveDelOperador));
        Assert.That((int)ingreso.StatusCode, Is.EqualTo(204), "el ingreso de la cuenta de las pruebas");
    }

    /// <summary>Cuántos tramos con ese código hay en la base, leído aparte de la API.</summary>
    protected async Task<int> TramosConCodigoAsync(string codigo)
    {
        await using var ambito = _fabrica.Services.CreateAsyncScope();
        var db = ambito.ServiceProvider.GetRequiredService<TramosDbContext>();
        var valor = CodigoDeTramo.Crear(codigo);
        return await db.Tramos.CountAsync(t => t.Codigo == valor);
    }

    /// <summary>Un pedido HTTP: lo imprime, con la respuesta entera (estado, encabezados y cuerpo).</summary>
    protected async Task<(HttpStatusCode Estado, HttpResponseMessage Respuesta, string Cuerpo)> PedirAsync(
        HttpMethod metodo, string ruta, string? json = null)
    {
        using var pedido = new HttpRequestMessage(metodo, ruta);
        if (json is not null)
            pedido.Content = new StringContent(json, Encoding.UTF8, "application/json");

        var respuesta = await Cliente.SendAsync(pedido);
        var cuerpo = await respuesta.Content.ReadAsStringAsync();

        TestContext.Out.WriteLine($"> {metodo} {ruta}");
        if (json is not null)
            TestContext.Out.WriteLine($"> {json}");
        TestContext.Out.WriteLine($"< {(int)respuesta.StatusCode} {respuesta.ReasonPhrase}");
        foreach (var (nombre, valores) in respuesta.Headers.Concat(respuesta.Content.Headers)
                     .Where(h => h.Key is "Location" or "Allow" or "Content-Type"))
            TestContext.Out.WriteLine($"< {nombre}: {string.Join(", ", valores)}");
        if (cuerpo != "")
            TestContext.Out.WriteLine($"< {cuerpo}");
        TestContext.Out.WriteLine("");

        return (respuesta.StatusCode, respuesta, cuerpo);
    }
}
```

**Cómo se corre** (`SALIDA.md`, «Qué se corrió» y pasos 1 y 5). La base y el SDK, en contenedores, desde la raíz del repositorio de guías; dentro del SDK, la compilación y las pruebas del ingreso (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run -d --rm --name ej-n3-9-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

docker run --rm -it --network container:ej-n3-9-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

dotnet build EJ-N3.9-Ingreso-Panel.slnx -v q -nologo
dotnet test tests/EJ-N3.9.Tramos.WebAPI.Tests --no-build --filter "FullyQualifiedName~IngresoTests|FullyQualifiedName~PrimerAdministradorTests|FullyQualifiedName~DocumentoDeLaSesionTests" --logger "console;verbosity=normal"
dotnet test tests/EJ-N3.9.Tramos.Panel.Tests --no-build --filter "FullyQualifiedName~IngresoTests" --logger "console;verbosity=normal"

docker stop ej-n3-9-pg   # al terminar
```

**Lo medido** (`SALIDA.md`, paso 5). Lo que imprimen las pruebas del ingreso: sin cookie, con la cookie, la salida, a quién reconoce la API y los dos ingresos rechazados.

```text
< 204; Set-Cookie: .Tramos.Sesion=<624 caracteres>; path=/; samesite=lax; httponly
GET /api/tramos?ruta=RN9999, con la cookie -> 200
[{"id":"4f36793e-43eb-4e72-ad4d-51d015607814","codigo":"RN99990020","superficie":"Pavimentada","progresivaOrigenKm":0.000,"progresivaDestinoKm":12.500},{"id":"ac2b7eb1-64f2-4dd0-bd24-14ff1b235216","codigo":"RN99990030","superficie":"NoPavimentada","progresivaOrigenKm":12.500,"progresivaDestinoKm":20.000}]

POST salida -> 204; Set-Cookie: .Tramos.Sesion=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/; samesite=lax; httponly

> GET /api/cuentas/sesion
< 200 OK
< Content-Type: application/json; charset=utf-8
< {"usuario":"operador"}


GET /api/tramos?ruta=RN9999, sin cookie -> 401 application/problem+json; charset=utf-8
{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-5585f3f8824930a34abf1fc5be07e64c-e6aa05a00ff84a69-00"}

POST ingreso (operador) -> 401 {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Usuario o clave incorrectos.","status":401,"traceId":"00-131aacb6f2173bb40382250f12ccad2b-6019682baa56f358-00"}

POST ingreso (nadie) -> 401 {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Usuario o clave incorrectos.","status":401,"traceId":"00-ad05c4eea57eda3367bd7c571c54f98e-7a13c748197acbcc-00"}
```

**La falla provocada** (`SALIDA.md`, paso 6): se borran las cinco líneas de `OnRedirectToLogin` y se corre la prueba del 401. La API **sigue respondiendo 401** (el cambio de .NET 10), pero con un `Location` hacia `/Account/Login`, una página que esta API no tiene.

```text
### 6. Falla provocada: la API sin la línea que cambia la redirección por 401
51,55d50
<     opciones.Events.OnRedirectToLogin = contexto =>
<     {
<         contexto.Response.StatusCode = StatusCodes.Status401Unauthorized;   // no sé quién sos
<         return Task.CompletedTask;
<     };
[rc=1]
$ dotnet test tests/EJ-N3.9.Tramos.WebAPI.Tests --filter FullyQualifiedName~Sin_cookie_la_consulta_responde_401_y_no_redirige --logger console;verbosity=normal -v q
Test run for /rg/Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/tests/EJ-N3.9.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll (.NETCoreApp,Version=v10.0)
A total of 1 test files matched the specified pattern.
NUnit Adapter 5.0.0.0: Test execution started
Running selected tests in /rg/Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/tests/EJ-N3.9.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll
   NUnit3TestExecutor discovered 1 of 1 NUnit test cases using Current Discovery mode, Non-Explicit run
GET /api/tramos?ruta=RN9999, sin cookie -> 401 application/problem+json; charset=utf-8
{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-e13cdf5acee5f52021cf44ccf4038ec9-657c7a1dd3ac1352-00"}

NUnit Adapter 5.0.0.0: Test execution complete
  Failed Sin_cookie_la_consulta_responde_401_y_no_redirige [2 s]
  Error Message:
     una API no manda a una página de ingreso
Assert.That(respuesta.Headers.Location, Is.Null)
  Expected: null
  But was:  <http://localhost/Account/Login?ReturnUrl=%2Fapi%2Ftramos%3Fruta%3DRN9999>
```

La orden que la pone en rojo (`SALIDA.md`, paso 6):

```bash
dotnet test tests/EJ-N3.9.Tramos.WebAPI.Tests --filter "FullyQualifiedName~Sin_cookie_la_consulta_responde_401_y_no_redirige" --logger "console;verbosity=normal" -v q
```

Las que la provocan y la deshacen (`SALIDA.md`, paso 10.1): `cp` guarda el archivo, `sed` borra el bloque del evento y el mismo `cp`, al revés, lo devuelve; el `diff` sin salida y la prueba otra vez en verde lo confirman:

```bash
cp src/EJ-N3.9.Tramos.WebAPI/Program.cs /tmp/Program.cs.orig
sed -i '/opciones.Events.OnRedirectToLogin/,/};/d' src/EJ-N3.9.Tramos.WebAPI/Program.cs
dotnet test tests/EJ-N3.9.Tramos.WebAPI.Tests --filter FullyQualifiedName~Sin_cookie_la_consulta_responde_401_y_no_redirige   # rc 1
cp /tmp/Program.cs.orig src/EJ-N3.9.Tramos.WebAPI/Program.cs
diff /tmp/Program.cs.orig src/EJ-N3.9.Tramos.WebAPI/Program.cs   # rc 0, sin salida
dotnet test tests/EJ-N3.9.Tramos.WebAPI.Tests --filter FullyQualifiedName~Sin_cookie_la_consulta_responde_401_y_no_redirige   # rc 0: 1 de 1 en verde
```

Por qué importa si el código ya es 401: el encabezado le dice a quien llama que vaya a una página que no existe, y un cliente que sigue redirecciones la va a pedir. Con el evento, sale sólo el código.

La API y el panel se levantan así, dentro del contenedor del SDK (`SALIDA.md`, paso 7). La `SALIDA.md` abrevia las tres órdenes `dotnet ef`; aquí van completas, con el proyecto y el de arranque de su paso 2, y las dos `dotnet run`, el entorno y `--no-launch-profile` que dice «Qué se corrió». La clave es una que inventás:

```bash
dotnet ef database drop --force --context TramosDbContext --project src/EJ-N3.9.Tramos.Infrastructure --startup-project src/EJ-N3.9.Tramos.WebAPI
dotnet ef database update --context TramosDbContext --project src/EJ-N3.9.Tramos.Infrastructure --startup-project src/EJ-N3.9.Tramos.WebAPI
dotnet ef database update --context CuentasDbContext --project src/EJ-N3.9.Tramos.Infrastructure --startup-project src/EJ-N3.9.Tramos.WebAPI
ASPNETCORE_ENVIRONMENT=Development Sesion__DirectorioDeClaves=/tmp/claves AdministradorInicial__Usuario=admin AdministradorInicial__Clave='<clave inventada>' dotnet run --project src/EJ-N3.9.Tramos.WebAPI --no-launch-profile --urls http://localhost:5071 &
ASPNETCORE_ENVIRONMENT=Development Sesion__DirectorioDeClaves=/tmp/claves Api__Direccion=http://localhost:5071/ dotnet run --project src/EJ-N3.9.Tramos.Panel --no-launch-profile --urls http://localhost:5256 &
```

**De punta a punta** (`SALIDA.md`, paso 7.1), con `curl` contra la API corriendo:

```text
### 7.1 La API, sin cookie
$ curl -s -i http://localhost:5071/api/cuentas/sesion
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Wed, 09 Dec 2026 10:49:33 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-fa07496363d622153c2064eae7e4e816-f90a9c947debf9e8-00"}
[rc=0]
```

**Lo que no se midió todavía.** El 403: el evento `OnRedirectToAccessDenied` está configurado, pero ninguna operación lo pide hasta que lleguen los niveles (EJ-N3.11, [U-N3.4](#u-n3-4)); su respuesta queda SIN VERIFICAR en este ejemplo. Y un desvío de la norma, que este ejemplo no corrige: un 401 debe llevar un encabezado `WWW-Authenticate` (Microsoft lo recuerda citando la RFC 9110: «The server generating a 401 response MUST send a `WWW-Authenticate` header field», [*Configure JWT bearer authentication*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/configure-jwt-bearer-authentication?view=aspnetcore-10.0)). El token de EJ-N3.6 lo manda (`WWW-Authenticate: Bearer`, [T-N3.3.2](#t-n3-3-2)); en los encabezados del paso 7.1, la cookie no lo manda. Es un MUST de la norma, no un detalle, y aquí queda declarado como desvío, con su motivo: los únicos clientes de la API son el panel y las pruebas, que reconocen el 401 por el código y no leen ese encabezado. Un cliente que siga la norma al pie de la letra sí lo extrañaría.

#### 5. Preguntas guía

- ¿Qué código devuelve una consulta de tramos sin credencial, y cuál con una credencial válida? Escribilo antes de correr EJ-N3.9 y compará con el paso 5.
  *Pista:* [T-N3.3.1, parte 2](#t-n3-3-1), la pregunta «¿Qué le contesta la API a quien no pudo identificar…?»; lo medido, en la parte 4, «Lo medido» (paso 5).
- Reproducí la tabla del anexo para el alta y la consulta del tramo: ¿qué celdas podés llenar con lo medido aquí, y cuáles quedan para [U-N3.4](#u-n3-4)?
  *Pista:* la tabla está en la [parte 7 de T-N3.3.1](#t-n3-3-1); lo medido, en la parte 4 (pasos 5 y 7.1) y en su párrafo «Lo que no se midió todavía».
- Leyendo una prueba ajena: ¿afirma sólo el código, o también que no haya `Location`? ¿Pasaría con la falla provocada del paso 6?
  *Pista:* en la parte 4 de [T-N3.3.1](#t-n3-3-1), `IngresoTests.cs` y «La falla provocada» (paso 6); la parte 6 compara la prueba mala con la buena.
- ¿Cuándo no aplica? Cuando el rechazo no es por quién llama sino por la regla del caso: una ruta que no existe o un dato fuera del diccionario dan 422 aunque quien llama tenga todos los permisos ([T-N3.4.1](#t-n3-4-1)). Y en lo público a propósito, como el documento OpenAPI, donde no hay nada que rechazar.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La consulta sin credencial responde 403, o 302 a una página de ingreso | Responde 401, sin `Location`, con ProblemDetails (paso 5) |
| Un dato fuera del diccionario responde 403 «porque no se puede» | Responde 422: es una regla del caso, no un permiso (`TAUTH`<!-- etapa 6: TAUTH:L46 -->) |
| La prueba del 401 afirma sólo el código | Afirma el código, que no hay `Location` y el tipo del cuerpo: así se pone en rojo con la falla del paso 6 |
| `UseAuthorization` antes de `UseAuthentication` | Primero se arma la identidad, después se decide con ella |
| Cada controlador lleva `[Authorize]` y alguien se olvida de uno | Política de respaldo: lo público es lo que se marca `AllowAnonymous` |

**Antipatrones.** Usar 401 y 403 como sinónimos; probar el rechazo con un navegador que sigue la redirección y «ve la página de ingreso», en lugar de mirar el código; comprobar dentro del controlador si hay usuario (`if (User.Identity is null)`), cuando el pipeline ya lo resolvió.

**Puntos clave.**
- Autenticación: quién sos, en cada pedido. Autorización: qué podés hacer, con esa identidad.
- 401, «no sé quién sos»; 403, «sé quién sos, y no podés»; 422, «la regla del caso no se cumple».
- La forma del desafío la decide el esquema: en la API, sólo el código.
- Configurar la autenticación no protege nada: protege la política.

#### 7. Anexo

**La tabla de decisión 401 / 403 de una operación.** Sin archivo propio: se llena aquí, una fila por operación, y sale de la matriz del caso.

| Campo | Pregunta que lo completa |
| --- | --- |
| Operación | ¿Qué hace, en palabras de la historia (HC-…)? |
| Sin credencial | ¿Qué responde si el pedido no trae cookie ni token? (401, o «pública a propósito» y por qué) |
| Credencial inválida | ¿Qué responde con una cookie alterada, vencida o de otras claves? (401) |
| Identificado, sin permiso | ¿Qué nivel no la puede hacer, y qué responde? (403; se llena con [U-N3.4](#u-n3-4)) |
| Identificado, con permiso | ¿Qué responde cuando todo está bien? (200, 201) |
| Regla del caso | ¿Qué dato hace que, aun con permiso, se rechace, y con qué código? (422) |
| Prueba | ¿Qué prueba afirma cada celda, y qué falla provocada la pone en rojo? |

**Lista de verificación.**
- [ ] Ninguna operación responde 403 a quien no se identificó.
- [ ] La API no responde con una redirección: sin `Location` en el 401 ni en el 403.
- [ ] `UseAuthentication` va antes de `UseAuthorization`.
- [ ] Lo público está marcado `AllowAnonymous` y es lo único público.
- [ ] Ningún rechazo de negocio usa 403.
- [ ] Cada celda medida tiene su prueba; las del 403 esperan a [U-N3.4](#u-n3-4).

**Fuentes.** [Microsoft Learn, *Overview of ASP.NET Core Authentication*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [Microsoft Learn, *Cookie login redirects are disabled for known API endpoints*](https://learn.microsoft.com/en-us/aspnet/core/breaking-changes/10/cookie-authentication-api-endpoints?view=aspnetcore-10.0) (actualizada el 2026-11-11; consultada el 2026-12-09); [Microsoft Learn, *Configure JWT bearer authentication in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/configure-jwt-bearer-authentication?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [RFC 9110, §15.5.2 y §15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2) (consultada el 2026-12-09); `TAUTH`, [Lab-Documentos, *Autenticación y autorización*, en `19fa5b9`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md), L46; `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/SALIDA.md` (2026-12-09); `01-Marco-De-Referencia/Caso-De-Estudio.md` §6.

<a id="t-n3-3-2"></a>
### T-N3.3.2 Cookie y token Bearer

Marca PPS: la cookie del panel, esencial; el token Bearer, sin fuente en el Plan · Escenarios: E1, E2 · Ejemplos: EJ-N3.9 (AC, construido; ver la apertura); EJ-N3.8 (E: código existente en el laboratorio público, salida del 2026-12-09; el «malo»); EJ-N3.6 (AC, de [U-N3.2](#u-n3-2): el token de prueba); EJ-N3.7 (Ext pendiente: todavía no está publicado en su fuente)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer las dos formas de la credencial que viaja en cada pedido, la cookie y el token Bearer; a configurar la cookie de sesión para que la emita la API y la lea el panel; a reenviarla del panel a la API; y a saber qué pasa con una credencial copiada después de que la persona salió.

**Qué se necesita.** La autenticación de [T-N3.3.1](#t-n3-3-1) y el token de prueba de [T-N3.2.4](#t-n3-2-4).

Después del ingreso, la persona no vuelve a escribir su clave: lo que viaja en cada pedido es otra cosa, una credencial que el servidor sabe verificar. En el navegador esa credencial es una cookie, que el navegador manda solo. Un programa sin navegador suele mandar un token en un encabezado. En los ejemplos de esta guía, el panel consume la API, así que la cookie tiene que servir en los dos lados, y el panel tiene que pasársela a la API en nombre de la persona. La sección arma ese camino con EJ-N3.9, muestra el «malo» de EJ-N3.8 y deja el token Bearer como la otra forma, con lo medido en EJ-N3.6. Le sirve a quien construye el panel y la API.

#### 2. Definición

**Si HTTP no recuerda al cliente, ¿qué presenta en cada petición para que el servidor lo reconozca?**

**Respuesta: una credencial que el servidor sabe verificar sin preguntarle nada a la persona: una cookie de sesión o un token en el encabezado `Authorization`.**

Microsoft compara las dos: con el token, «the identity provider issues a JWT or tokens when authentication succeeds. You can send these tokens to other servers to authenticate, unlike cookies which you only send back to the issuing domain» ([*Configure JWT bearer authentication in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/configure-jwt-bearer-authentication?view=aspnetcore-10.0), vista 10.0). Resuelve que la clave viaje una sola vez, en el ingreso. **Qué no es:** la clave. Si la clave viajara en cada pedido, cualquier registro de pedidos la tendría; la credencial vence y se puede descartar sin cambiar la clave.

**¿Qué guarda el navegador después del ingreso para no pedir la clave en cada página?**

**Respuesta: la cookie de autenticación, un valor cifrado con las claves del servidor que lleva adentro la identidad de la persona, y que el navegador devuelve en cada pedido al mismo sitio.**

En EJ-N3.9 se llama `.Tramos.Sesion`, la emite la API en el ingreso y mide 624 caracteres (`SALIDA.md`, paso 7.4). Lleva los datos de la identidad adentro: por eso Microsoft pide no cargarla, «developers should minimize the number of claim information included to just that necessary for their needs» ([Microsoft Learn, *Share authentication cookies among ASP.NET apps*](https://learn.microsoft.com/en-us/aspnet/core/security/cookie-sharing?view=aspnetcore-10.0)). Dos atributos la protegen en el navegador, y se configuran en el `Program.cs` de la API ([T-N3.3.1](#t-n3-3-1)): `HttpOnly`, que impide que el JavaScript de la página la lea, y `SameSite=Lax`, que la deja afuera de casi todos los pedidos que otro sitio arma por la persona, pero no de todos. Viaja igual cuando la persona sigue un enlace desde otro sitio: con `Lax`, el navegador la manda «for cross-site requests that meet both of the following criteria: The request is a top-level navigation […] The request uses a safe method», y un método seguro excluye «POST, PUT, and DELETE» ([MDN, *Set-Cookie*](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)). Por eso lo que cambia algo, como el ingreso y la salida, va por `POST`. Un tercer atributo, `Secure`, «Indicates that the cookie is sent to the server only when a request is made with the `https:` scheme (except on localhost)» (misma página), y en EJ-N3.9 depende de cómo llegó el navegador al panel: por HTTP, el `Set-Cookie` del paso 7.4 dice `path=/; samesite=lax; httponly`; por HTTPS, el panel le suma `secure` (paso 9). Ver la fila E4 de la parte 3. **Qué no es:** un número de sesión que se busca en una tabla. Quien tiene las claves con que se cifró la puede leer, y quien no las tiene, no: una cookie con un carácter cambiado da 401 (paso 5).

**¿Cómo lee el panel una cookie que emitió la API?**

**Respuesta: compartiendo con la API cuatro cosas: el nombre de la cookie, el esquema, el nombre de aplicación de Data Protection y el anillo de claves.**

El anillo de claves es el conjunto de claves con que Data Protection, la biblioteca de cifrado de ASP.NET Core, cifra y descifra la cookie. Microsoft lo dice para Identity: «Data protection keys and the app name must be shared among apps», y del esquema: «Whatever scheme is used, it must be used consistently *within and across* the shared cookie apps […] The scheme is used when encrypting and decrypting cookies» ([*Share authentication cookies among ASP.NET apps*](https://learn.microsoft.com/en-us/aspnet/core/security/cookie-sharing?view=aspnetcore-10.0), actualizada el 2026-12-04). En EJ-N3.9, el nombre y la aplicación son constantes de `Contracts` (`Sesion.Cookie`, `Sesion.Aplicacion`), el esquema es `Identity.Application` en los dos, y el directorio de claves sale de la configuración (`Sesion__DirectorioDeClaves`), fuera del repositorio, porque quien tiene las claves puede fabricar una sesión ([U-N3.5](#u-n3-5)). Que nadie configure el directorio no quiere decir que las claves queden dentro de un proceso: Data Protection busca un lugar solo, «If the user profile is available, keys are persisted to the *%LOCALAPPDATA%\ASP.NET\DataProtection-Keys* folder», y sólo cuando no encuentra ninguno, «keys aren't persisted outside of the current process» ([Microsoft Learn, *Data Protection key management and lifetime in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/data-protection/configuration/default-settings?view=aspnetcore-10.0), actualizada el 2026-12-04). En el contenedor de las pruebas, ese lugar fue `/tmp/.aspnet/DataProtection-Keys` (paso 5). De las dos citas se deduce que dos aplicaciones del mismo usuario, en la misma máquina y con el mismo nombre de aplicación, compartirían las claves sin haberlo decidido (no se midió en EJ-N3.9). Por eso el ejemplo fija el directorio por configuración: dónde están las claves es una decisión, no un efecto del entorno. **Qué no es:** un ingreso único entre organizaciones. Compartir la cookie sirve entre aplicaciones de un mismo sitio que se confían; que una aplicación acepte el ingreso que hizo otra organización es OpenID Connect ([U-N3.7](#u-n3-7)). La falla provocada lo mide: con otro directorio de claves, el panel no puede descifrar la cookie y vuelve a mandar a ingresar (paso 7.7).

**Si el que llama a la API es el panel, ¿cómo llega a la API la identidad de la persona?**

**Respuesta: el panel copia la cookie de la persona en cada pedido que le hace a la API, con un `DelegatingHandler` en su cliente HTTP.**

Es una decisión de los ejemplos de esta guía, que se asienta como ADR ([U-N1.7](#u-n1-7)<!-- etapa 6 -->): el panel consume la API por *loopback*, con la cookie de la persona. *Loopback* quiere decir que la API y el panel se hablan dentro de la misma máquina, por `localhost`. El patrón es el de Microsoft para llamar a una API desde una Blazor Web App, con la cookie en lugar del token: «Subclass `DelegatingHandler` to attach a user's access token to outgoing requests. The token handler only executes on the server, so using `HttpContext` is safe» ([Microsoft Learn, *ASP.NET Core Blazor additional server-side security scenarios*](https://learn.microsoft.com/en-us/aspnet/core/blazor/security/additional-scenarios?view=aspnetcore-10.0), «Use a token handler for web API calls», actualizada el 2026-12-02). Ese «safe» vale para lo que se dibuja en el servidor dentro del pedido del navegador; desde el evento de un componente interactivo no siempre, y por eso el panel llama a la API sólo desde páginas sin `@rendermode` y desde endpoints (medido en EJ-N3.9, paso 8; se cuenta en la parte 4). Un detalle que el ejemplo resolvió: el cliente se crea con `UseCookies = false`. El manejador HTTP se comparte entre pedidos, y si guardara cookies, la de una persona viajaría en el pedido de otra. **Qué no es:** una cuenta propia del panel. Si el panel llamara a la API con su propia credencial, todas las altas quedarían a nombre del panel y la API no podría decidir por nivel ([U-N3.6](#u-n3-6), [U-N3.7](#u-n3-7)).

**¿Qué datos de la identidad viajan con la credencial para que la política decida?**

**Respuesta: los *claims*, pares de tipo y valor sobre la persona (su nombre, su nivel) que la credencial lleva y que la API lee de `HttpContext.User`.**

En EJ-N3.9 alcanza con el nombre: `GET /api/cuentas/sesion` devuelve `{"usuario":"admin"}` con la cookie que llegó desde el panel (paso 7.6), y el menú del panel muestra el mismo nombre (paso 7.5). El nivel como *claim* y la política que lo lee son de [U-N3.4](#u-n3-4). **Qué no es:** un dato que manda el cliente en el cuerpo. El autor de un alta sale de la identidad, nunca del pedido ([U-N3.6](#u-n3-6)).

**¿Qué presenta un programa sin navegador, que no guarda cookies?**

**Respuesta: un token Bearer, una credencial que el programa manda en el encabezado `Authorization: Bearer <token>`; en ASP.NET Core suele ser un JWT, un token firmado que lleva adentro sus *claims* y su vencimiento.**

«A JWT is a self-contained token that encapsulates information for an API resource or a client. The client that requests the JWT can request data from an API resource by using the Authorization header and a bearer token» (*Configure JWT bearer authentication*). La API lo valida sin consultar a nadie: firma, emisor, audiencia y vencimiento. Es la forma de EJ-N3.6, donde el token lo firma la prueba ([T-N3.2.4](#t-n3-2-4)), y lo medido allí muestra lo que pasa con un token vencido y con uno firmado con otra clave (parte 4). Nivel: sin fuente en el Plan de Trabajo, que no nombra JWT; en los ejemplos, el panel no lo usa. **Qué no es:** un token que el proyecto fabrica a partir del usuario y la clave. Microsoft lo desaconseja: «You should **NOT** create an access token from a username/password request», y para una aplicación web: «Only a secure HTTP only cookie is shared on the client browser» (*Configure JWT bearer authentication*). Por eso EJ-N3.7, que emite el token desde un servicio propio con usuario y clave, se cita para ver el token por dentro y no como modelo.

**¿Qué pasa con una credencial copiada después de que la persona salió?**

**Respuesta: sigue valiendo hasta que vence, porque el servidor la verifica con sus claves y no con una lista de sesiones abiertas; la salida sólo le pide al navegador que la borre.**

Del token, lo dice `TAUTH`: «Un JWT firmado es autocontenido: la API lo valida verificando la firma y los *claims*, sin consultar a nadie. Esa es exactamente la propiedad que lo hace escalable y la que hace que **no exista forma de invalidarlo antes de su `exp`** dentro del mecanismo» ([`TAUTH`<!-- etapa 6: TAUTH:L162 -->](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md#L162)). Con la cookie, EJ-N3.9 lo midió: después de la salida, el panel vuelve a mandar a ingresar, pero una copia de la cookie tomada antes sigue dando 200 en la API (paso 7.8). Lo que acota la ventana es el vencimiento (8 horas, renovables, en el ejemplo) y, con Identity, el sello de seguridad: «Custom C# code that's required to force a sign out on a user can call `UserManager<TUser>.UpdateSecurityStampAsync`, which immediately invalidates existing cookies the next time they're checked» ([Microsoft Learn, *ASP.NET Core Blazor authentication and authorization*](https://learn.microsoft.com/en-us/aspnet/core/blazor/security/?view=aspnetcore-10.0)). La misma página dice cuándo se comprueba: el validador del sello «hooks into the `CookieAuthenticationEvents.OnValidatePrincipal` event of an authentication cookie and queries the user datastore», y su intervalo, `SecurityStampValidatorOptions.ValidationInterval`, «defaults to 30 minutes because validating users on every request triggers a database query on every request for every user». En EJ-N3.9 no se midió: SIN VERIFICAR. Y hay una asimetría que se ve en el código: la API registra Identity, pero el panel lee la cookie con `AddCookie`, sin Identity y sin acceso a las cuentas. Que el panel siga aceptando una cookie después de un cambio del sello queda SIN VERIFICAR. **Qué no es:** borrar la cookie del navegador. «Lo que no es una salida es suponer que borrar el token del cliente lo invalida» (`TAUTH`<!-- etapa 6: TAUTH:L166 -->).

```mermaid
sequenceDiagram
  participant N as Navegador
  participant P as Panel
  participant A as API
  N->>P: POST /cuenta/ingreso (usuario, clave)
  P->>A: POST /api/cuentas/ingreso (loopback)
  A-->>P: 204 + Set-Cookie .Tramos.Sesion
  P-->>N: 302 a / + la misma Set-Cookie
  N->>P: GET / con la cookie
  Note over P: la lee con el mismo esquema,<br/>nombre, aplicación y claves
  P->>A: GET /api/cuentas/sesion<br/>+ Cookie (ReenvioDeLaSesion)
  A-->>P: 200 {"usuario":"admin"}
  P-->>N: 200, la página
```

Términos de apoyo: cookie de autenticación, `HttpOnly`, `SameSite`, Data Protection, anillo de claves, loopback, `DelegatingHandler`, *claim*, token Bearer, JWT, vencimiento, sello de seguridad.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La cookie del ingreso viaja en cada consulta y en cada alta de un tramo, del navegador al panel y del panel a la API | C2: es la credencial del panel web; C1: igual con B y con C |
| E2 | Lo mismo para el bacheo | Igual que en E1 |
| E3 | No aplica: el técnico QGIS no usa cookie ni token; entra con su cuenta de base | — |
| E4 | En contenedores, el directorio de claves tiene que ser el mismo para la API y el panel y sobrevivir a un reinicio: si no, las sesiones dejan de valer. Las pruebas que no lo configuran ya lo advierten: «Storing keys in a directory '/tmp/.aspnet/DataProtection-Keys' that may not be persisted outside of the container» (`SALIDA.md`, paso 5). Microsoft lo pide así: «When hosting in a Docker container, keys should be persisted in a folder that's a Docker volume» (*Data Protection key management and lifetime*, parte 2). Cómo se comparte entre contenedores, en el complemento de Entorno, [U-N6.5](#u-n6-5)<!-- etapa 6 -->. Con HTTPS en el panel, falta `Secure`: la API arma la cookie en un pedido HTTP por *loopback*, y su atributo `Secure` «is determined from the `HttpContext`» que la emite ([Microsoft Learn, `CookieBuilder.SecurePolicy`](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.http.cookiebuilder.securepolicy?view=aspnetcore-10.0)). Copiada tal cual, llegaba al navegador sin `Secure` también con el panel en HTTPS (medido); por eso el panel se lo suma cuando el pedido del navegador es HTTPS (`EndpointsDeSesion.cs`; `SALIDA.md`, paso 9) | C3: vale en el compromiso. El volumen compartido: SIN VERIFICAR en este ejemplo, que corrió los dos en el mismo contenedor. Detrás de un proxy que termina el TLS, el panel ve HTTP: `Secure` depende de que reciba el esquema original (SIN VERIFICAR) |
| E5 | La app de teléfono no guarda cookies del panel: su sesión es de la guía 7, [T-N13.6.5](#t-n13-6-5)<!-- etapa 6 --> | C2 (captura MAUI) |
| E6 | No aplica: la extensión no se construye en el compromiso | — |
| E7 | No aplica: la forma de la credencial no es un criterio de la historia, sino una decisión técnica: el ADR de los ejemplos de esta guía que dice que el panel consume la API con la cookie de la persona ([U-N1.7](#u-n1-7)<!-- etapa 6 -->) | — |

En C1 no hay diferencia: la cookie es la misma con B y con C. Con C, la spec puede nombrar el esquema de seguridad del contrato ([T-N3.2.3](#t-n3-2-3)).

#### 4. Ejemplos concretos

**EJ-N3.9 (AC, construido; ver la apertura).** Esta sección usa la parte del panel: la constante compartida, el `Program.cs` del panel, el reenvío, los endpoints del ingreso y la salida, y el documento que declara la cookie. Precondiciones: las de la apertura. Resultado esperado: sin cookie, el panel manda a `/ingreso`; con la cookie, 200 y la API reconoce a la persona; con otro directorio de claves, el panel no lee la cookie; después de la salida, una copia de la cookie sigue valiendo en la API. Dónde: `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/`, `SALIDA.md` (pasos 5 y 7), en la revisión `aa7a889`.

**`src/EJ-N3.9.Tramos.Contracts/Cuentas/Sesion.cs`**, completo: lo que el panel y la API acuerdan. Va en `Contracts` porque es el único proyecto que los dos referencian.

```csharp
namespace Tramos.Contracts.Cuentas;

/// <summary>
/// Lo que el panel y la API tienen que acordar para que la cookie que emite una la lea la otra. Además de estos dos
/// valores, las dos usan el mismo esquema (Identity.Application) y el mismo anillo de claves (un directorio que se
/// configura con Sesion__DirectorioDeClaves, fuera del repositorio).
/// </summary>
public static class Sesion
{
    /// <summary>El nombre de la cookie de sesión.</summary>
    public const string Cookie = ".Tramos.Sesion";

    /// <summary>El nombre de aplicación de Data Protection: con otro, las claves no se comparten.</summary>
    public const string Aplicacion = "Tramos";
}
```

**`src/EJ-N3.9.Tramos.Panel/Program.cs`**, completo. El panel no registra Identity ni ve la base de cuentas: sólo sabe leer la cookie. Sigue referenciando sólo `Contracts`.

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.DataProtection;
using Microsoft.AspNetCore.Identity;
using Tramos.Contracts.Cuentas;
using Tramos.Panel.Components;
using Tramos.Panel.Cuentas;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
builder.Services.AddRazorComponents()
    .AddInteractiveServerComponents();

// La sesión es la cookie que emite la API. El panel la lee con el mismo esquema, el mismo nombre de cookie, el mismo
// nombre de aplicación y el mismo directorio de claves (Sesion__DirectorioDeClaves, fuera del repositorio).
var proteccion = builder.Services.AddDataProtection().SetApplicationName(Sesion.Aplicacion);
var directorioDeClaves = builder.Configuration["Sesion:DirectorioDeClaves"];
if (!string.IsNullOrEmpty(directorioDeClaves))
    proteccion.PersistKeysToFileSystem(new DirectoryInfo(directorioDeClaves));

builder.Services.AddAuthentication(IdentityConstants.ApplicationScheme)
    .AddCookie(IdentityConstants.ApplicationScheme, opciones =>
    {
        opciones.Cookie.Name = Sesion.Cookie;
        opciones.LoginPath = "/ingreso";          // sin sesión, el panel manda a la persona a ingresar
    });

// Todo el panel pide sesión, salvo lo que se marca público a propósito: la página de ingreso y las hojas de estilo.
builder.Services.AddAuthorization(opciones =>
    opciones.FallbackPolicy = new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build());
builder.Services.AddCascadingAuthenticationState();   // los componentes saben quién ingresó

// La API, por loopback, con la cookie de quien pide. UseCookies = false: el cliente no guarda cookies propias.
// Si las guardara, la cookie de una persona viajaría en los pedidos de otra, porque el manejador se comparte.
builder.Services.AddHttpContextAccessor();
builder.Services.AddTransient<ReenvioDeLaSesion>();
builder.Services.AddHttpClient(ApiDeTramos.Nombre, cliente =>
        cliente.BaseAddress = new Uri(builder.Configuration["Api:Direccion"]
            ?? throw new InvalidOperationException("Falta la dirección de la API (Api:Direccion).")))
    .ConfigurePrimaryHttpMessageHandler(() => new SocketsHttpHandler { UseCookies = false })
    .AddHttpMessageHandler<ReenvioDeLaSesion>();

var app = builder.Build();

// Configure the HTTP request pipeline.
if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Error", createScopeForErrors: true);
    // The default HSTS value is 30 days. You may want to change this for production scenarios, see https://aka.ms/aspnetcore-hsts.
    app.UseHsts();
}
app.UseStatusCodePagesWithReExecute("/not-found", createScopeForStatusCodePages: true);
app.UseHttpsRedirection();

app.UseAuthentication();
app.UseAuthorization();
app.UseAntiforgery();

app.MapStaticAssets().AllowAnonymous();   // las hojas y los scripts: la página de ingreso también los usa
app.MapRazorComponents<App>()
    .AddInteractiveServerRenderMode();
app.MapearSesion();

app.Run();
```

**`src/EJ-N3.9.Tramos.Panel/Cuentas/ReenvioDeLaSesion.cs`** y **`ApiDeTramos.cs`**, completos:

```csharp
using Tramos.Contracts.Cuentas;

namespace Tramos.Panel.Cuentas;

/// <summary>
/// Cada pedido que el panel le hace a la API lleva la cookie de sesión de la persona que está usando el panel. La
/// cookie la trajo el navegador en su pedido al panel; este manejador la copia en el pedido a la API. Sólo copia esa
/// cookie: las demás del navegador no son asunto de la API.
/// Es el patrón de Microsoft para llamar a una API desde un Blazor Web App (un DelegatingHandler que lee el
/// HttpContext del servidor), con la cookie en lugar de un token. Vale en lo que se dibuja en el servidor dentro del
/// pedido del navegador (páginas sin @rendermode y endpoints), que es donde el panel llama a la API. Desde el evento
/// de un componente interactivo no sirve: sin WebSocket no hay HttpContext y la API responde 401; con WebSocket viaja
/// la cookie que el navegador mandó al abrir el circuito, aunque después la haya borrado.
/// </summary>
public sealed class ReenvioDeLaSesion(IHttpContextAccessor contexto) : DelegatingHandler
{
    protected override Task<HttpResponseMessage> SendAsync(HttpRequestMessage pedido, CancellationToken cancelacion)
    {
        var valor = contexto.HttpContext?.Request.Cookies[Sesion.Cookie];
        if (!string.IsNullOrEmpty(valor))
            pedido.Headers.Add("Cookie", $"{Sesion.Cookie}={valor}");

        return base.SendAsync(pedido, cancelacion);
    }
}
```

```csharp
namespace Tramos.Panel.Cuentas;

/// <summary>El cliente HTTP con que el panel llama a la API, por loopback. Su dirección sale de la configuración (Api:Direccion).</summary>
public static class ApiDeTramos
{
    public const string Nombre = "Api";
}
```

La dirección de la API va en `appsettings.json` del panel, como dato de desarrollo (no es un secreto):

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  },
  "AllowedHosts": "*",
  "Api": {
    "Direccion": "http://localhost:5071/"
  }
}
```

**`src/EJ-N3.9.Tramos.Panel/Cuentas/EndpointsDeSesion.cs`**, completo. El ingreso y la salida son endpoints y no código de un componente: la cookie se escribe en la respuesta HTTP, y con el circuito de Blazor abierto esa respuesta ya se mandó. El panel no verifica la clave ni arma la cookie: le pasa al navegador la que emitió la API.

```csharp
using System.Net;
using Microsoft.AspNetCore.Authentication;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Tramos.Contracts.Cuentas;

namespace Tramos.Panel.Cuentas;

/// <summary>
/// El ingreso y la salida del panel. Son endpoints y no código de un componente porque la cookie se escribe en la
/// respuesta HTTP: con el circuito ya abierto, esa respuesta ya se mandó.
/// </summary>
public static class EndpointsDeSesion
{
    public static void MapearSesion(this IEndpointRouteBuilder app)
    {
        // El ingreso: el panel no verifica la clave ni arma la cookie. Le pasa el usuario y la clave a la API, y si la
        // API acepta, le pasa al navegador la cookie que emitió la API, tal cual.
        app.MapPost("/cuenta/ingreso", async (HttpContext http, [FromForm] string? usuario, [FromForm] string? clave,
            [FromForm] string? returnUrl, IHttpClientFactory clientes) =>
        {
            var api = clientes.CreateClient(ApiDeTramos.Nombre);
            using var respuesta = await api.PostAsJsonAsync("api/cuentas/ingreso",
                new IngresoRequest(usuario ?? "", clave ?? ""));

            if (respuesta.StatusCode != HttpStatusCode.NoContent
                || !respuesta.Headers.TryGetValues("Set-Cookie", out var cookies))
                return Results.Redirect($"/ingreso?estado=rechazado&ReturnUrl={Uri.EscapeDataString(DestinoLocal(returnUrl))}");

            // La API la arma en un pedido HTTP (loopback), y por eso sin Secure. Si el navegador llegó por HTTPS, el
            // panel se lo pone: así la cookie no viaja nunca por HTTP.
            foreach (var cookie in cookies)
                http.Response.Headers.Append("Set-Cookie",
                    http.Request.IsHttps && !cookie.Contains("; secure", StringComparison.OrdinalIgnoreCase)
                        ? cookie + "; secure"
                        : cookie);
            return Results.Redirect(DestinoLocal(returnUrl));
        }).AllowAnonymous();

        // La salida: el navegador borra la cookie. Es un POST con su token antifalsificación (IFormCollection lo pide),
        // no un enlace: un enlace lo puede disparar otra página.
        app.MapPost("/cuenta/salida", async (HttpContext http, IFormCollection formulario) =>
        {
            await http.SignOutAsync(IdentityConstants.ApplicationScheme);
            return Results.Redirect("/ingreso?estado=salida");
        });
    }

    /// <summary>
    /// Sólo se vuelve a una dirección del panel: con una dirección de afuera, el ingreso serviría para mandar a la
    /// persona a otro sitio (una redirección abierta).
    /// </summary>
    public static string DestinoLocal(string? returnUrl) =>
        !string.IsNullOrEmpty(returnUrl) && returnUrl.StartsWith('/')
        && !returnUrl.StartsWith("//") && !returnUrl.StartsWith("/\\")
            ? returnUrl
            : "/";
}
```

**El inicio del panel pregunta a quién reconoce la API.** Es la prueba visible del reenvío. El bloque `@code` de `Components/Pages/Home.razor`, que se suma a la página de [U-N4.9](#u-n4-9)<!-- etapa 6 -->, más el `@inject IHttpClientFactory Clientes` y el párrafo `<p id="sesion-en-la-api">@reconocimiento</p>` en la cabecera:

```razor
@code {
    private string reconocimiento = "";

    // La página se dibuja en el servidor, dentro del pedido del navegador: el cliente «Api» toma de ese pedido la
    // cookie de sesión y se la pasa a la API (ReenvioDeLaSesion).
    protected override async Task OnInitializedAsync()
    {
        try
        {
            var api = Clientes.CreateClient(ApiDeTramos.Nombre);
            using var respuesta = await api.GetAsync("api/cuentas/sesion");
            reconocimiento = respuesta.IsSuccessStatusCode
                ? $"La API te reconoce como «{(await respuesta.Content.ReadFromJsonAsync<SesionResponse>())?.Usuario}»."
                : $"La API no reconoce la sesión: respondió {(int)respuesta.StatusCode}.";
        }
        catch (HttpRequestException)
        {
            reconocimiento = "La API no respondió.";
        }
    }
}
```

**El menú de usuario muestra la sesión.** En `Components/Layout/Navegacion.razor` de [U-N4.9](#u-n4-9)<!-- etapa 6 --> cambian tres cosas: el nombre y las iniciales salen de la sesión, la salida pasa a ser un formulario `POST` con su token antifalsificación, y el componente recibe el estado de la sesión. El token antifalsificación es un valor que el servidor pone en el formulario y comprueba cuando el formulario vuelve, para que otro sitio no pueda mandarlo en nombre de la persona: «The server sends a token associated with the current user's identity to the client», el cliente lo devuelve, y «If the server receives a token that doesn't match the authenticated user's identity, the request is rejected» ([Microsoft Learn, *Prevent Cross-Site Request Forgery (XSRF/CSRF) attacks in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/anti-request-forgery?view=aspnetcore-10.0), actualizada el 2026-12-04). Los cambios, en el formato de `diff` (`<` lo de EJ-N4.19, `>` lo de EJ-N3.9):

```diff
5a6
> @using Microsoft.AspNetCore.Components.Authorization
44c45
<         @* El usuario es ILUSTRATIVO: el ingreso real llega con la autenticación. *@
---
>         @* El usuario es el de la sesión: el nombre viaja en la cookie que emitió la API. *@
48,49c49,50
<                 <span class="avatar" aria-hidden="true">UE</span>
<                 <span>Usuario de ejemplo</span>
---
>                 <span class="avatar" aria-hidden="true">@Iniciales</span>
>                 <span>@usuario</span>
53c54
<                     <span class="avatar" aria-hidden="true">UE</span>
---
>                     <span class="avatar" aria-hidden="true">@Iniciales</span>
55,56c56,57
<                         <div class="user-menu__name">Usuario de ejemplo</div>
<                         <div class="user-menu__email">usuario@ejemplo.test</div>
---
>                         <div class="user-menu__name">@usuario</div>
>                         <div class="user-menu__email">Sesión del panel</div>
64,66c65,70
<                 @* El lugar del cierre de sesión. Su forma real es un formulario POST con el botón adentro,
<                    y se arma con el ingreso; mientras tanto, el botón está deshabilitado. *@
<                 <button type="button" class="user-menu__item user-menu__item--danger" disabled>Cerrar sesión</button>
---
>                 @* El cierre de sesión es un formulario POST con el botón adentro y su token antifalsificación:
>                    un enlace lo podría disparar otra página. data-enhance="false": lo envía el navegador. *@
>                 <form method="post" action="cuenta/salida" data-enhance="false">
>                     <AntiforgeryToken />
>                     <button type="submit" class="user-menu__item user-menu__item--danger">Cerrar sesión</button>
>                 </form>
106a111,123
>     private string usuario = "";
> 
>     /// <summary>Quién ingresó. Lo da AddCascadingAuthenticationState, a partir de la cookie.</summary>
>     [CascadingParameter]
>     private Task<AuthenticationState>? EstadoDeSesion { get; set; }
> 
>     private string Iniciales => usuario.Length == 0 ? "?" : usuario[..Math.Min(2, usuario.Length)].ToUpperInvariant();
> 
>     protected override async Task OnInitializedAsync()
>     {
>         if (EstadoDeSesion is not null)
>             usuario = (await EstadoDeSesion).User.Identity?.Name ?? "";
>     }
```

**El documento declara la cookie.** [T-N3.2.2](#t-n3-2-2) dejó dicho que el requisito no depende del esquema; aquí cambia el esquema que el requisito nombra. En OpenAPI, una cookie se describe como una clave de API que viaja en una cookie. Los dos transformers, completos:

```csharp
using Microsoft.AspNetCore.OpenApi;
using Microsoft.OpenApi;
using Tramos.Contracts.Cuentas;

namespace Tramos.WebAPI.OpenApi;

/// <summary>
/// Transformer de documento: declara el esquema de seguridad de la API, la cookie de sesión. En OpenAPI, una cookie
/// se describe como una clave de API que viaja en una cookie (type: apiKey, in: cookie, name: el nombre de la cookie).
/// El generador describe rutas y modelos, pero no sabe cómo se identifica quien llama: eso lo agrega este transformer.
/// Tipos de Microsoft.OpenApi 2.x, los de .NET 10.
/// </summary>
internal sealed class EsquemaDeCookie : IOpenApiDocumentTransformer
{
    public const string Nombre = "Sesion";

    public Task TransformAsync(OpenApiDocument document, OpenApiDocumentTransformerContext context, CancellationToken cancellationToken)
    {
        document.Components ??= new OpenApiComponents();
        document.Components.SecuritySchemes ??= new Dictionary<string, IOpenApiSecurityScheme>();
        document.Components.SecuritySchemes[Nombre] = new OpenApiSecurityScheme
        {
            Type = SecuritySchemeType.ApiKey,
            In = ParameterLocation.Cookie,
            Name = Sesion.Cookie,
            Description = "La cookie de sesión que emite POST /api/cuentas/ingreso. El panel la reenvía en cada pedido.",
        };
        return Task.CompletedTask;
    }
}
```

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.OpenApi;
using Microsoft.OpenApi;

namespace Tramos.WebAPI.OpenApi;

/// <summary>
/// Transformer de operación: en cada operación que pide sesión, agrega el requisito «Sesion» y la respuesta 401.
/// Sigue la misma regla que la API: todo pide sesión (la política de respaldo de Program.cs) salvo lo marcado con
/// AllowAnonymous. Así el documento dice, operación por operación, lo mismo que la API exige.
/// </summary>
internal sealed class SeguridadDeCadaOperacion : IOpenApiOperationTransformer
{
    public Task TransformAsync(OpenApiOperation operation, OpenApiOperationTransformerContext context, CancellationToken cancellationToken)
    {
        if (context.Description.ActionDescriptor.EndpointMetadata.OfType<IAllowAnonymous>().Any())
            return Task.CompletedTask;   // pública a propósito: sin requisito y sin 401

        operation.Security ??= [];
        operation.Security.Add(new OpenApiSecurityRequirement
        {
            [new OpenApiSecuritySchemeReference(EsquemaDeCookie.Nombre, context.Document)] = [],
        });

        operation.Responses ??= new OpenApiResponses();
        operation.Responses.TryAdd("401", new OpenApiResponse { Description = "Sin identificar: falta la cookie de sesión o no es válida." });
        return Task.CompletedTask;
    }
}
```

```csharp
using System.Text.Json;
using Microsoft.AspNetCore.Mvc.Testing;
using Tramos.Contracts.Cuentas;

namespace Tramos.WebAPI.Tests;

/// <summary>
/// El documento OpenAPI dice cómo se identifica quien llama: la cookie de sesión, como clave de API en una cookie.
/// No pide base: el documento sale del código.
/// </summary>
public class DocumentoDeLaSesionTests
{
    [Test]
    public async Task El_documento_declara_la_cookie_y_la_pide_en_cada_operacion_salvo_el_ingreso()
    {
        await using var fabrica = new WebApplicationFactory<Program>();
        using var cliente = fabrica.CreateClient();

        using var doc = JsonDocument.Parse(await cliente.GetStringAsync("/openapi/v1.json"));
        var raiz = doc.RootElement;
        var esquema = raiz.GetProperty("components").GetProperty("securitySchemes").GetProperty("Sesion");
        TestContext.Out.WriteLine($"securitySchemes.Sesion: {esquema}");

        Assert.That(esquema.GetProperty("type").GetString(), Is.EqualTo("apiKey"));
        Assert.That(esquema.GetProperty("in").GetString(), Is.EqualTo("cookie"));
        Assert.That(esquema.GetProperty("name").GetString(), Is.EqualTo(Sesion.Cookie));

        var paths = raiz.GetProperty("paths");
        var consulta = paths.GetProperty("/api/tramos/{id}").GetProperty("get");
        var ingreso = paths.GetProperty("/api/cuentas/ingreso").GetProperty("post");

        Assert.That(consulta.GetProperty("security")[0].TryGetProperty("Sesion", out _), Is.True);
        Assert.That(consulta.GetProperty("responses").TryGetProperty("401", out _), Is.True);
        Assert.That(ingreso.TryGetProperty("security", out _), Is.False, "el ingreso es público");
    }
}
```

**Las pruebas del panel** (enteras, en el repositorio de guías; aquí, el ayudante que fabrica la cookie y una prueba de cada archivo): sin sesión, la página de ingreso, una cookie de otras claves y el reenvío. No necesitan la API ni la base: la cookie la fabrica la prueba con las claves del panel.

```csharp
using System.Security.Claims;
using Microsoft.AspNetCore.Authentication;
using Microsoft.AspNetCore.Authentication.Cookies;
using Microsoft.AspNetCore.Identity;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Options;
using Tramos.Contracts.Cuentas;

namespace Tramos.Panel.Tests;

/// <summary>
/// Una cookie de sesión para las pruebas del panel, cifrada con las claves del panel que corre en la prueba: es la
/// misma que emitiría la API si compartiera esas claves. Así las pruebas de las páginas no necesitan la API.
/// </summary>
internal static class SesionDePrueba
{
    /// <summary>Una dirección donde nadie escucha: el panel de la prueba no tiene API.</summary>
    public const string ApiAusente = "http://127.0.0.1:9/";

    public static string Cookie(IServiceProvider servicios, string usuario)
    {
        var opciones = servicios.GetRequiredService<IOptionsMonitor<CookieAuthenticationOptions>>()
            .Get(IdentityConstants.ApplicationScheme);
        return $"{Sesion.Cookie}={opciones.TicketDataFormat.Protect(Ticket(usuario))}";
    }

    public static AuthenticationTicket Ticket(string usuario) => new(
        new ClaimsPrincipal(new ClaimsIdentity([new Claim(ClaimTypes.Name, usuario)], IdentityConstants.ApplicationScheme)),
        IdentityConstants.ApplicationScheme);
}
```

```csharp
// …
public class IngresoTests
// …
    [TestCase("/")]
    [TestCase("/tramos")]
    [TestCase("/bacheos")]
    public async Task Sin_sesion_cada_pagina_manda_a_ingresar(string ruta)
    {
        var respuesta = await cliente.GetAsync(ruta);

        TestContext.Out.WriteLine($"GET {ruta} -> {(int)respuesta.StatusCode} {respuesta.Headers.Location}");
        Assert.That((int)respuesta.StatusCode, Is.EqualTo(302));
        Assert.That(respuesta.Headers.Location!.PathAndQuery,
            Is.EqualTo($"/ingreso?ReturnUrl={Uri.EscapeDataString(ruta)}"));
    }

// … (el resto, en el archivo)
```

```csharp
// …
public class ReenvioDeLaSesionTests
// …
    [Test]
    public async Task Pasa_la_cookie_de_sesion_y_ninguna_otra()
    {
        var pedido = await Reenviar($"tema=oscuro; {Sesion.Cookie}=valor-cifrado; otra=1");

        Assert.That(pedido.Headers.GetValues("Cookie"), Is.EqualTo(new[] { $"{Sesion.Cookie}=valor-cifrado" }));
    }

// … (el resto, en el archivo)
```

**Lo medido.** El documento (paso 5):

```text
securitySchemes.Sesion: {
        "type": "apiKey",
        "description": "La cookie de sesión que emite POST /api/cuentas/ingreso. El panel la reenvía en cada pedido.",
        "name": ".Tramos.Sesion",
        "in": "cookie"
      }
```

Las pruebas del panel (paso 5):

```text
GET / -> 302 http://localhost/ingreso?ReturnUrl=%2F

GET /tramos -> 302 http://localhost/ingreso?ReturnUrl=%2Ftramos

  Passed Con_la_cookie_la_pagina_responde_200 [246 ms]
  Passed Despues_de_ingresar_solo_se_vuelve_a_una_pagina_del_panel("/tramos","/tramos") [< 1 ms]
  Passed Despues_de_ingresar_solo_se_vuelve_a_una_pagina_del_panel("https://otro.sitio/","/") [< 1 ms]
  Passed Despues_de_ingresar_solo_se_vuelve_a_una_pagina_del_panel("//otro.sitio/","/") [< 1 ms]
  Passed Despues_de_ingresar_solo_se_vuelve_a_una_pagina_del_panel(null,"/") [< 1 ms]
  Passed La_pagina_de_ingreso_es_publica_y_trae_el_formulario [111 ms]
  Passed Las_hojas_de_estilo_son_publicas [21 ms]
  Passed Sin_sesion_cada_pagina_manda_a_ingresar("/") [4 ms]
  Passed Sin_sesion_cada_pagina_manda_a_ingresar("/tramos") [< 1 ms]
GET /bacheos -> 302 http://localhost/ingreso?ReturnUrl=%2Fbacheos

GET / con otra clave -> 302 http://localhost/ingreso?ReturnUrl=%2F
```

De punta a punta (pasos 7.2 y 7.5 a 7.8; el 7.4, el ingreso, está en [T-N3.3.3](#t-n3-3-3)): sin cookie, el panel manda a ingresar; con la cookie, el panel y la API reconocen a `admin`; con otro directorio de claves, el panel no lee la cookie; y después de la salida, la copia sigue valiendo en la API.

```text
### 7.2 El panel, sin cookie
$ curl -s -i http://localhost:5256/
HTTP/1.1 302 Found
Location: http://localhost:5256/ingreso?ReturnUrl=%2F
[rc=0]
```

```text
### 7.5 El panel con la cookie: la página y lo que la API le contestó al panel
$ curl -s -i -b sesion.txt http://localhost:5256/
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
<p id="sesion-en-la-api">La API te reconoce como &#xAB;admin&#xBB;.</p>
<div class="user-menu__name">admin</div>
[rc=0]

### 7.6 La API, con la misma cookie
$ curl -s -i --cookie ".Tramos.Sesion=<la del navegador>" http://localhost:5071/api/cuentas/sesion
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
Server: Kestrel
Transfer-Encoding: chunked

{"usuario":"admin"}

[rc=0]

### 7.7 Falla provocada: el panel con otro directorio de claves
$ Sesion__DirectorioDeClaves=/tmp/otras-claves … dotnet run --project src/EJ-N3.9.Tramos.Panel --urls http://localhost:5256 &
$ curl -s -i -b sesion.txt http://localhost:5256/
HTTP/1.1 302 Found
Location: http://localhost:5256/ingreso?ReturnUrl=%2F
[rc=0]
$ Sesion__DirectorioDeClaves=/tmp/claves … dotnet run --project src/EJ-N3.9.Tramos.Panel --urls http://localhost:5256 &   (de vuelta)

### 7.8 La salida, y la cookie copiada antes de salir
$ curl -s -b sesion.txt http://localhost:5256/   (el token del formulario de salida, en el menú de usuario)
token del formulario: 198 caracteres
$ curl -s -i -b sesion.txt -c sesion.txt -d "__RequestVerificationToken=<token>" http://localhost:5256/cuenta/salida
HTTP/1.1 302 Found
Location: /ingreso?estado=salida
Set-Cookie: .Tramos.Sesion=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/; samesite=lax; httponly
[rc=0]
$ curl -s -i -b sesion.txt http://localhost:5256/
HTTP/1.1 302 Found
Location: http://localhost:5256/ingreso?ReturnUrl=%2F
[rc=0]
$ curl -s -i --cookie ".Tramos.Sesion=<la copiada en 7.4>" http://localhost:5071/api/cuentas/sesion
HTTP/1.1 200 OK
{"usuario":"admin"}

[rc=0]
```

La falla del 7.7 no cambia ningún archivo: se deshace deteniendo el panel y arrancándolo otra vez con el directorio de la API. Con las órdenes completas (`SALIDA.md`, paso 10.2), después del ingreso de 7.3 y 7.4:

```text
$ kill $PANEL
(el panel dejó de responder a los 1 s)
$ ASPNETCORE_ENVIRONMENT=Development Sesion__DirectorioDeClaves=/tmp/otras-claves Api__Direccion=http://localhost:5071/ dotnet run --project src/EJ-N3.9.Tramos.Panel --no-launch-profile --urls http://localhost:5256 &
$ PANEL=$!
$ curl -s -i -b sesion.txt http://localhost:5256/ | grep -E '^HTTP|^Location|sesion-en-la-api'
HTTP/1.1 302 Found
Location: http://localhost:5256/ingreso?ReturnUrl=%2F
[rc=0]
$ kill $PANEL
$ ASPNETCORE_ENVIRONMENT=Development Sesion__DirectorioDeClaves=/tmp/claves Api__Direccion=http://localhost:5071/ dotnet run --project src/EJ-N3.9.Tramos.Panel --no-launch-profile --urls http://localhost:5256 &
$ PANEL=$!
$ curl -s -i -b sesion.txt http://localhost:5256/ | grep -E '^HTTP|^Location|sesion-en-la-api'
HTTP/1.1 200 OK
        <p id="sesion-en-la-api">La API te reconoce como &#xAB;admin&#xBB;.</p></div></div>
[rc=0]
```

**El reenvío desde el circuito, medido aparte** (`SALIDA.md`, paso 8). El inicio llama a la API mientras se dibuja en el servidor, dentro del pedido del navegador (paso 7.5). Para ver qué pasa con el circuito ya abierto, una página de prueba con `@rendermode InteractiveServer`, que no queda en el ejemplo, llamó a `GET /api/cuentas/sesion` desde el evento de un botón, en Chromium:

```text
1. circuito por WebSocket, con la sesión
  resultado de la API: 200 admin
  HttpContext: GET /_blazor; WebSockets=True; cookie de sesión presente=True
1b. mismo circuito, después de borrar las cookies del navegador
  resultado de la API: 200 admin
2. circuito sin WebSocket (window.WebSocket = undefined), con la sesión
  resultado de la API: 401
  HttpContext: null
```

Con WebSocket, el manejador ve el pedido que abrió el circuito (`GET /_blazor`) y su cookie, y la API reconoce a la persona. Pero esa cookie es la de aquel momento: con las cookies del navegador ya borradas, la API sigue respondiendo 200. Sin WebSocket, el circuito viaja por otros pedidos, no hay `HttpContext` y la API responde 401. Es lo que advierte Microsoft: «IHttpContextAccessor generally should be avoided with interactive rendering because a valid HttpContext isn't always available» ([Microsoft Learn, *IHttpContextAccessor/HttpContext in ASP.NET Core Blazor apps*](https://learn.microsoft.com/en-us/aspnet/core/blazor/components/httpcontext?view=aspnetcore-10.0), actualizada el 2026-12-02). Por eso, en EJ-N3.9 y en los pasos que lo copian, el panel llama a la API sólo desde páginas sin `@rendermode` y desde endpoints, y el comentario de `ReenvioDeLaSesion` lo dice.

**EJ-N3.8 (E: código existente en el laboratorio público, salida del 2026-12-09; el «malo»).** Demuestra un ingreso por cookie en Blazor Server que funciona de punta a punta con una sola credencial escrita como constante en el código: sirve para ver dónde se configura la cookie de un panel y, a la vez, qué no se hace. Precondiciones: el SDK de .NET 10 y un clon limpio del laboratorio. Resultado esperado: sin cookie, 302 a `/login`; con la credencial que está en el código, 302 a `/` y la cookie `auth_token`; con la cookie, la página de inicio. Dónde: el laboratorio público [Lab-E2E.WebBlazor, en `1f02f40`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/tree/1f02f402054f8b256489e875e10879852dcfc16d): la cookie en [`src/WebBlazor.Login/Program.cs`, L21-L22](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/1f02f402054f8b256489e875e10879852dcfc16d/src/WebBlazor.Login/Program.cs#L21-L22) y la credencial en [`src/WebBlazor.Login/Services/IdentityService.cs`, L18-L19](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/1f02f402054f8b256489e875e10879852dcfc16d/src/WebBlazor.Login/Services/IdentityService.cs#L18-L19); su salida, en `Ejemplos/01-Clean/EJ-N3.8-Credencial-Fija-De-Laboratorio/SALIDA.md`. Aquí no se copia el código: se muestra lo capturado.

```text
### 1. Dónde está la credencial y dónde se configura la cookie
$ grep -n Admitido src/WebBlazor.Login/Services/IdentityService.cs
18:    private const string IdentificadorAdmitido = "admin";
19:    private const string SecretoAdmitido = "admin";
30:        if (!string.Equals(identificador, IdentificadorAdmitido, StringComparison.Ordinal)
31:            || !string.Equals(secreto, SecretoAdmitido, StringComparison.Ordinal))
[rc=0]
$ sed -n 20,35p src/WebBlazor.Login/Program.cs
#region Autentificación - login - esquema basado en cookies
builder.Services.AddAuthentication(CookieAuthenticationDefaults.AuthenticationScheme)
    .AddCookie(options =>
    {
        options.Cookie.Name = "auth_token"; //default Cookie
        options.LoginPath = IdentityEndpoints.SuperficieDeAcceso;
        options.AccessDeniedPath = "/Error";
        options.ReturnUrlParameter = "returnurl";
        //
        options.Cookie.IsEssential = true;//algunos navegadores bloquean las cookies que no son esenciales
        options.Cookie.MaxAge = null;// TimeSpan.FromMinutes(30);
        //                             //options.IdleTimeout = TimeSpan.FromDays(30); //tiempo de inactividad
        options.Cookie.HttpOnly = true; //evita acceso de javascript
        options.Cookie.SameSite = SameSiteMode.Strict;// Lax para casos como OAuth, OpenID Connect, etc.
    });
builder.Services.AddAuthorization();
[rc=0]
```

El paso 2 de la `SALIDA.md`, la compilación, se omite aquí: no muestra nada de la cookie ni de la credencial.

```text

### 3. El ingreso, con lo que dice el código
$ dotnet run --project src/WebBlazor.Login --urls http://localhost:5300 &
$ curl -s -i http://localhost:5300/
HTTP/1.1 302 Found
Location: http://localhost:5300/login?returnurl=%2F
[rc=0]
token del formulario: 155 caracteres
$ curl -s -i -b j.txt -c j.txt -d "__RequestVerificationToken=<token>&identificador=admin&secreto=otra&returnurl=/" http://localhost:5300/identidad/ingreso
HTTP/1.1 302 Found
Location: /login?estado=credenciales-rechazadas
[rc=0]
$ curl -s -i -b j.txt -c j.txt -d "__RequestVerificationToken=<token>&identificador=admin&secreto=admin&returnurl=/" http://localhost:5300/identidad/ingreso
HTTP/1.1 302 Found
Location: /
Set-Cookie: auth_token=<tapado>; path=/; samesite=strict; httponly
[rc=0]
$ curl -s -i -b j.txt http://localhost:5300/
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
<h1>Inicio</h1>
[rc=0]
```

Qué se toma de él y qué no. Se toma lo mismo que hace EJ-N3.9: el ingreso es un endpoint `POST`, el rechazo no dice qué campo falló, la vuelta sólo va a una ruta local, y la cookie es `HttpOnly`. No se toma la credencial: el ingreso funciona, y quien lee el repositorio público ingresa. No hay cuentas ni hash: la comparación es con una constante. Es también el «malo» de [U-N3.5](#u-n3-5). Una diferencia que no es error: aquí `SameSite=Strict`; en EJ-N3.9, `Lax`.

**EJ-N3.6 (AC, de [U-N3.2](#u-n3-2)): el token Bearer, medido.** El token lo firma la prueba (`TokenDePrueba`, [T-N3.2.4](#t-n3-2-4)), con una clave, un emisor y una audiencia inventados, y la API lo valida con `AddJwtBearer`. Lo que contesta la API con un token vencido y con uno firmado con otra clave (`Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/SALIDA.md`, paso 5):

```text
> GET /api/tramos?ruta=RN9999 (token vencido)
< 401 Unauthorized; WWW-Authenticate: Bearer error="invalid_token", error_description="The token expired at '12/09/2026 09:52:36'"
> GET /api/tramos?ruta=RN9999 (token de otra clave)
< 401 Unauthorized; WWW-Authenticate: Bearer error="invalid_token", error_description="The signature key was not found"
```

Dos diferencias con la cookie, medidas: el 401 del token lleva `WWW-Authenticate: Bearer` con el motivo; y el token no viaja solo, lo pone en el encabezado el programa que llama.

**EJ-N3.7 (Ext pendiente; nivel: sin fuente en el Plan; ruta y revisión: A CONSTRUIR, al publicarse).** Todavía no está publicado en el repositorio público del laboratorio, así que nada de lo que sigue se puede comprobar hoy: queda SIN VERIFICAR para el lector hasta que se publique. Tal como se lo describe aquí, es la solución `RestApiJwt` del laboratorio Lab-Documentos: un servicio que comprueba usuario y clave y emite los tokens, una API que los valida y una consola que pide el token, llama y lo renueva cuando vence. Se cita para ver el token por dentro: sus *claims*, su vencimiento y la renovación. Su topología, con el emisor en otro programa, se ubica en [U-N3.7](#u-n3-7). No es un modelo para el panel: emite el token desde un pedido con usuario y clave, lo que Microsoft desaconseja (parte 2).

#### 5. Preguntas guía

- ¿Qué cuatro cosas tienen que compartir el panel y la API para que la cookie que emite una la lea la otra? Para cada una, decí dónde está en EJ-N3.9.
  *Pista:* [T-N3.3.2, parte 2](#t-n3-3-2), «¿Cómo lee el panel una cookie que emitió la API?»; en la parte 4, `Sesion.cs` y los dos `Program.cs`; en la parte 7, «El acuerdo de la cookie compartida».
- ¿Dónde se configura la cookie del panel en EJ-N3.8, y qué le falta para no ser el «malo»?
  *Pista:* la parte 4 de [T-N3.3.2](#t-n3-3-2), «EJ-N3.8», con su punto 1, «Dónde está la credencial y dónde se configura la cookie»; la fila de EJ-N3.8 en la parte 6.
- ¿Qué pasa con un token vencido? Leé la línea del paso 5 de EJ-N3.6 y decí qué parte del encabezado te lo dice.
  *Pista:* la parte 4 de [T-N3.3.2](#t-n3-3-2), «EJ-N3.6 … el token Bearer, medido»; qué dice el encabezado de un 401, en la pregunta del desafío de [T-N3.3.1, parte 2](#t-n3-3-1).
- Leyendo un panel ajeno: ¿su cliente HTTP guarda cookies? Si las guarda, ¿en el pedido de quién puede terminar la cookie de otra persona?
  *Pista:* en la parte 4 de [T-N3.3.2](#t-n3-3-2), el `Program.cs` del panel (cómo se registra su cliente HTTP) y `ReenvioDeLaSesion.cs`; la parte 6 lo pone como par malo y bueno.
- Después de la salida, ¿qué credencial sigue valiendo y hasta cuándo? ¿Qué harías si hubiera que cortar una sesión robada?
  *Pista:* [T-N3.3.2, parte 2](#t-n3-3-2), «¿Qué pasa con una credencial copiada después de que la persona salió?»; lo medido, en la parte 4, paso 7.8.
- ¿Cuándo no aplica? El token Bearer no aplica al panel de los ejemplos: el navegador no debe guardar tokens y el panel ya tiene la cookie. Aplicaría si la API tuviera clientes que no son el panel ni las pruebas (otro sistema, la app de la guía 7), y cuándo no sirve un JWT lo dice su revocación: si hay que cortar una sesión ya, un token sin lista de revocación no se corta (`TAUTH`<!-- etapa 6: TAUTH:L164 -->).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La credencial está escrita en el código y el ingreso compara con una constante (EJ-N3.8) | Las cuentas las guarda el sistema de identidad, con el hash de la clave ([T-N3.3.3](#t-n3-3-3)) |
| El panel llama a la API con una credencial propia | El panel reenvía la cookie de la persona: la API sabe quién es |
| El cliente HTTP del panel guarda cookies | `UseCookies = false`: cada pedido lleva sólo la cookie de quien lo originó |
| El directorio de claves va en el repositorio, o cada aplicación usa el suyo | El mismo directorio, fuera del repositorio, por configuración (`Sesion__DirectorioDeClaves`) |
| El navegador guarda un JWT en el almacenamiento local y lo manda | El navegador sólo tiene una cookie `HttpOnly` |
| «La salida cierra la sesión en todos lados» | La salida borra la cookie del navegador; una copia vale hasta vencer, salvo el sello de seguridad, que Identity comprueba cada 30 minutos por omisión, y sólo en la API (SIN VERIFICAR aquí) |
| La cookie que el panel copia de la API se da por segura detrás de HTTPS | La API la arma en un pedido HTTP y sale sin `Secure`; el panel se lo suma cuando el navegador llegó por HTTPS, y se comprueba corriendo con HTTPS (paso 9; fila E4) |

**Antipatrones.** Copiar todas las cookies del navegador a la API (el reenvío copia sólo la de sesión); escribir la cookie desde el código de un componente interactivo; llamar a la API con el cliente «Api» desde el evento de un componente interactivo (paso 8); cargar la cookie con datos que la política no usa; fabricar un JWT propio para el panel «porque la API ya pide Bearer».

**Puntos clave.**
- La credencial reemplaza a la clave en cada pedido: cookie en el navegador, token en un programa.
- Para que dos aplicaciones lean la misma cookie: nombre, esquema, nombre de aplicación y anillo de claves.
- En los ejemplos, el panel reenvía la cookie de la persona a la API (una decisión de esta guía, con su ADR, [U-N1.7](#u-n1-7)<!-- etapa 6 -->).
- Una credencial copiada vale hasta que vence: la salida no la revoca.

#### 7. Anexo

**El acuerdo de la cookie compartida.** Sin archivo propio: es lo que `Sesion.cs` y los dos `Program.cs` tienen que decir igual. Se comenta aquí.

| Campo | Valor en EJ-N3.9 | Pregunta que lo completa |
| --- | --- | --- |
| Nombre de la cookie | `.Tramos.Sesion` (`Sesion.Cookie`) | ¿Con qué nombre la busca cada aplicación en el pedido? |
| Esquema | `Identity.Application` | ¿Con qué esquema se cifra y se descifra? ¿Es el mismo en las dos? |
| Nombre de aplicación | `Tramos` (`Sesion.Aplicacion`) | ¿Qué nombre separa estas claves de las de otras aplicaciones? |
| Anillo de claves | `Sesion__DirectorioDeClaves`, fuera del repositorio | ¿Dónde están las claves, quién más las tiene y sobreviven a un reinicio? |
| `HttpOnly` | sí | ¿Puede leerla el JavaScript de la página? |
| `SameSite` | `Lax` | ¿En qué pedidos de otro sitio viaja (un enlace seguido con `GET`) y en cuáles no (un `POST`, un `fetch`)? |
| `Secure` | sí con el panel en HTTPS (lo suma el panel); no por HTTP | ¿La cookie que llega al navegador detrás de HTTPS lleva `Secure`? |
| Vencimiento | 8 horas, renovables | ¿Cuánto vale una copia robada? |
| Reenvío | `ReenvioDeLaSesion`, sólo esa cookie | ¿Qué viaja del panel a la API, y en nombre de quién? |

**Lista de verificación.**
- [ ] El nombre y la aplicación son constantes de `Contracts`, no textos repetidos.
- [ ] El esquema es el mismo en el panel y en la API.
- [ ] El directorio de claves sale de la configuración y no está en el repositorio.
- [ ] El cliente del panel no guarda cookies y reenvía sólo la de sesión.
- [ ] El documento OpenAPI declara la cookie como esquema, y el requisito sigue en cada operación.
- [ ] El texto no promete que la salida revoca la cookie.

**Fuentes.** [Microsoft Learn, *Share authentication cookies among ASP.NET apps*](https://learn.microsoft.com/en-us/aspnet/core/security/cookie-sharing?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [Microsoft Learn, *ASP.NET Core Blazor additional server-side security scenarios*](https://learn.microsoft.com/en-us/aspnet/core/blazor/security/additional-scenarios?view=aspnetcore-10.0) (actualizada el 2026-12-02; consultada el 2026-12-09); [Microsoft Learn, *IHttpContextAccessor/HttpContext in ASP.NET Core Blazor apps*](https://learn.microsoft.com/en-us/aspnet/core/blazor/components/httpcontext?view=aspnetcore-10.0) (actualizada el 2026-12-02; consultada el 2026-12-09); [Microsoft Learn, *Configure JWT bearer authentication in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/configure-jwt-bearer-authentication?view=aspnetcore-10.0) (actualizada el 2026-12-04); [Microsoft Learn, *ASP.NET Core Blazor authentication and authorization*](https://learn.microsoft.com/en-us/aspnet/core/blazor/security/?view=aspnetcore-10.0) (actualizada el 2026-12-02; consultada el 2026-12-09); [Microsoft Learn, *Data Protection key management and lifetime in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/data-protection/configuration/default-settings?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [Microsoft Learn, `CookieBuilder.SecurePolicy`](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.http.cookiebuilder.securepolicy?view=aspnetcore-10.0) (consultada el 2026-12-09); [Microsoft Learn, *Prevent Cross-Site Request Forgery (XSRF/CSRF) attacks in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/anti-request-forgery?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [MDN, *Set-Cookie*](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) (consultada el 2026-12-09); `TAUTH`, [Lab-Documentos, en `19fa5b9`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md), L160-L166; [Lab-E2E.WebBlazor, en `1f02f40`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/tree/1f02f402054f8b256489e875e10879852dcfc16d) (EJ-N3.8); `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/SALIDA.md`, `Ejemplos/01-Clean/EJ-N3.8-Credencial-Fija-De-Laboratorio/SALIDA.md` y `Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/SALIDA.md` (2026-12-09).

<a id="t-n3-3-3"></a>
### T-N3.3.3 Sistema de identidad de la plataforma

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.9 (AC, construido; ver la apertura); EJ-N3.8 (E, ver [T-N3.3.2](#t-n3-3-2)), como contraste

#### 1. Resumen ejecutivo

**Qué se aprende.** A dejar que el sistema de identidad de la plataforma guarde las cuentas y verifique las claves, sin escribir ese código; a ubicar sus piezas en las capas; a crear la primera cuenta sin poner una clave en el repositorio; y a escribir un ingreso que no le dice a nadie qué falló.

**Qué se necesita.** La cookie de [T-N3.3.2](#t-n3-3-2), el contexto de EF Core y sus migraciones ([U-N2.3](#u-n2-3)<!-- etapa 6 -->).

Guardar claves es fácil de hacer mal: guardarlas como texto, compararlas a mano, decir «el usuario no existe» o no frenar a quien prueba mil claves. El Plan de Trabajo pide «usuarios del panel con el sistema de identidad de la plataforma»<!-- etapa 6: PC:L232 -->, y en .NET ese sistema, para los ejemplos de esta guía, es ASP.NET Core Identity: guarda la cuenta y el hash de la clave, verifica la clave y emite la cookie. La sección muestra dónde vive cada pieza en Clean, cómo nace la primera cuenta y qué contesta el ingreso. Le sirve a quien construye el esqueleto, sobre todo en el perfil C.

#### 2. Definición

**¿Quién guarda los usuarios del panel y verifica su contraseña, sin que el proyecto escriba ese código?**

**Respuesta: el sistema de identidad de la plataforma; en los ejemplos de esta guía, ASP.NET Core Identity.**

Microsoft lo describe así: ASP.NET Core Identity «Is an API that supports user interface (UI) login functionality» y «Manages users, passwords, profile data, roles, claims, tokens, email confirmation, and more» ([Microsoft Learn, *Introduction to Identity on ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/identity?view=aspnetcore-10.0), actualizada el 2026-12-04). El Plan de Trabajo lo pide sin nombrarlo: «usuarios del panel con el sistema de identidad de la plataforma y autorización en el servidor»<!-- etapa 6: PC:L232 -->, con su referencia [8], «Microsoft Learn, autenticación y autorización en Blazor»<!-- etapa 6: PG:L199 -->; esa página dice de las aplicaciones Blazor del lado del servidor: «Authentication uses the same ASP.NET Core Identity authentication as Razor Pages and MVC apps» ([*ASP.NET Core Blazor authentication and authorization*](https://learn.microsoft.com/en-us/aspnet/core/blazor/security/?view=aspnetcore-10.0)). **Que el sistema que pide el Plan sea ASP.NET Core Identity queda SIN VERIFICAR** como requisito: el Plan no lo nombra. Es criterio de este material, con esa fuente. **Qué no es:** una tabla de usuarios que el proyecto escribe, ni la credencial fija de EJ-N3.8. Tampoco es la base de datos: la base guarda las cuentas, pero qué se guarda, cómo se calcula el hash y cómo se compara la clave lo decide Identity. Tampoco es la plataforma de identidad de Microsoft en la nube: «ASP.NET Core Identity isn't related to the Microsoft identity platform» (*Introduction to Identity on ASP.NET Core*).

**¿Qué guarda la base de una cuenta, si no debe guardar la clave?**

**Respuesta: el nombre de la cuenta y un hash de la clave, un valor del que no se puede volver a la clave, más los datos del bloqueo por intentos; Identity calcula el hash al crear la cuenta y lo compara al ingresar.**

En EJ-N3.9, las tablas son las de Identity, en el esquema `identidad` de la misma base, con su propio historial de migraciones: la tabla `AspNetUsers` tiene la columna `PasswordHash` (`Persistence/Cuentas/Migrations/…_Cuentas.cs`) y ninguna columna con la clave. Resuelve que una copia de la base no entregue las claves. Cómo calcula Identity el hash (el algoritmo y sus iteraciones) no se verificó en una fuente abierta: SIN VERIFICAR. **Qué no es:** cifrar la clave. Lo cifrado se descifra con la clave del cifrado; el hash sólo se compara.

**¿Cómo entra la primera persona, si todavía no hay ninguna cuenta?**

**Respuesta: por el primer arranque: si no hay cuentas y la configuración trae un administrador inicial, la API lo crea con ese usuario y esa clave, y después ya no crea otro.**

Es como entra la administración en el caso: «administración, por el primer arranque que crea el administrador» (`01-Marco-De-Referencia/Marco-De-Referencia.md` §4), y el administrador (nivel 4) «se crea en el primer arranque, por datos iniciales» (`Caso-De-Estudio.md` §6). La clave sale de la configuración (`AdministradorInicial__Clave`), nunca del repositorio, y tiene que cumplir la política de claves de Identity: si no la cumple, la API no arranca con una cuenta débil (lo midió la prueba del paso 5). **Qué no es:** un usuario «admin» con clave «admin» en el código. Eso es EJ-N3.8, y quien lee el repositorio ingresa. Tampoco es el alta de cuentas: las demás las crea quien administra, y esa pantalla no está en el compromiso.

**¿Qué le contesta el ingreso a quien se equivocó?**

**Respuesta: lo mismo siempre: 401 y «Usuario o clave incorrectos.», sin decir si el usuario existe, y sin cookie.**

Resuelve que el ingreso no sirva para averiguar qué cuentas existen. EJ-N3.9 lo prueba con una clave equivocada para `operador` y con un usuario que no existe: los dos dan el mismo 401 y el mismo texto (paso 5). El bloqueo por intentos está pedido (`lockoutOnFailure: true`); por omisión, Identity bloquea tras cinco intentos fallidos durante cinco minutos (`MaxFailedAccessAttempts = 5`, `DefaultLockoutTimeSpan = TimeSpan.FromMinutes(5)`, en el ejemplo de configuración de *Introduction to Identity on ASP.NET Core*, que dice que configura «Identity with default option values»). En EJ-N3.9 no se probó el bloqueo: SIN VERIFICAR. **Qué no es:** un mensaje amable que guía («el usuario no existe; ¿quisiste decir…?»). En el ingreso, guiar es informar a quien ataca.

**¿En qué capa vive cada pieza del sistema de identidad?**

**Respuesta: las cuentas y su almacén en Infrastructure; Identity, la cookie y el ingreso en la WebAPI; en el panel, sólo la lectura de la cookie; el dominio no sabe nada de cuentas.**

Resuelve que la identidad sea un detalle técnico, como la base: `CuentasDbContext` y `AddAlmacenDeCuentas` en Infrastructure; `AddIdentityCore`, `AddSignInManager` y `CuentasController` en la WebAPI, que es quien arranca la aplicación ([U-N1.10](#u-n1-10)<!-- etapa 6 -->); `Contracts` lleva sólo lo que comparten panel y API (el pedido de ingreso, la respuesta de la sesión, el nombre de la cookie). El panel sigue referenciando sólo `Contracts`. **Qué no es:** una entidad `Usuario` del dominio. La persona aparece en el dominio cuando hace falta registrar quién hizo algo, y aparece como un nombre de cuenta ([U-N3.6](#u-n3-6)). Una advertencia de la fuente, para no exagerar el alcance: «ASP.NET Core Identity adds user interface (UI) login functionality to ASP.NET Core web apps. To secure web APIs and SPAs, consider one of the following» (Microsoft Entra ID, OpenIddict, Duende IdentityServer y otras; *Introduction to Identity on ASP.NET Core*). En los ejemplos, la API no tiene otros clientes que el panel y las pruebas, y el ingreso es el del panel; si la API se abriera a otros sistemas, el mapa de [U-N3.7](#u-n3-7) dice qué se suma. Criterio de esta guía.

```mermaid
flowchart TB
  subgraph Panel["Panel (sólo Contracts)"]
    PI["/ingreso y /cuenta/ingreso"]
    PC["la cookie: AddCookie"]
  end
  subgraph WebAPI
    CC["CuentasController<br/>ingreso, sesión, salida"]
    ID["AddIdentityCore + AddSignInManager"]
    PA["PrimerAdministrador"]
  end
  subgraph Infrastructure
    CD["CuentasDbContext<br/>esquema identidad"]
    AL["AddAlmacenDeCuentas"]
  end
  subgraph Contracts
    IR["IngresoRequest · SesionResponse · Sesion"]
  end
  D["Domain: no sabe de cuentas"]
  PI -- "usuario y clave, una vez" --> CC
  CC --> ID --> AL --> CD
  PA --> ID
  Panel --> Contracts
  WebAPI --> Contracts
```

Términos de apoyo: sistema de identidad, cuenta, hash de la clave, política de claves, bloqueo por intentos, primer arranque, administrador inicial.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La persona de carga y la de consulta ingresan con su cuenta; sin cuenta, no hay alta ni consulta | C2: el ingreso es una página del panel web; C1: igual con B y con C |
| E2 | Lo mismo para el bacheo | Igual que en E1 |
| E3 | La cuenta del técnico QGIS no pasa por este sistema: es una cuenta de la base, con su propio permiso (Plan de Trabajo de la PPS, «Cuentas»<!-- etapa 6: PA:L262 -->; la guía 1, N2) | — |
| E4 | Al levantar desde cero, la base no tiene cuentas: la primera la crea el primer arranque con la configuración del entorno, sin pasos a mano | C3: vale en el compromiso |
| E5 | No aplica aquí: la sesión de la app de teléfono es de la guía 7 | C2 (captura MAUI) |
| E6 | No aplica: la extensión no se construye en el compromiso | — |
| E7 | La historia que pide quién ve qué (HC-7) da por hecho que cada persona tiene su cuenta: la cuenta es la condición de los criterios del 403 | C1: con B, sale de la tarea; con C, de la spec |

#### 4. Ejemplos concretos

**EJ-N3.9 (AC, construido; ver la apertura).** Esta sección usa las cuentas, su registro, el ingreso de la API, el primer administrador y la página de ingreso del panel. Precondiciones: las de la apertura, con la base y las dos migraciones. Resultado esperado: el primer arranque crea `admin` y lo registra; una clave que no cumple la política no crea la cuenta; un ingreso equivocado da 401 sin cookie y sin decir qué falló; el ingreso correcto da la cookie. Dónde: `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/`, `SALIDA.md` (pasos 2, 5, 7.3, 7.4 y 7.9), en la revisión `aa7a889`.

**El paquete.** En el proyecto de Infrastructure (la versión, en `Directory.Packages.props`):

```xml
  <!--
    Las cuentas del panel: ASP.NET Core Identity guarda usuarios y claves (su hash) con EF Core, en el mismo proveedor.
  -->
  <ItemGroup>
    <PackageReference Include="Microsoft.AspNetCore.Identity.EntityFrameworkCore" />
  </ItemGroup>
```

**`src/EJ-N3.9.Tramos.Infrastructure/Persistence/Cuentas/CuentasDbContext.cs`**, completo:

```csharp
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

namespace Tramos.Infrastructure.Persistence.Cuentas;

/// <summary>
/// Las cuentas del panel: el usuario, el hash de su clave (nunca la clave) y su bloqueo por intentos fallidos. Las tablas
/// y el código que las usa son los de ASP.NET Core Identity: el proyecto no escribe ni el hash ni la comparación.
/// Van en la misma base que el caso, pero en su propio esquema («identidad») y con su propia tabla de migraciones,
/// para que no se mezclen con las tablas del dominio.
/// </summary>
public sealed class CuentasDbContext(DbContextOptions<CuentasDbContext> opciones) : IdentityDbContext<IdentityUser>(opciones)
{
    public const string Esquema = "identidad";

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        base.OnModelCreating(modelBuilder);   // las tablas de Identity: AspNetUsers, AspNetRoles y las que las unen
        modelBuilder.HasDefaultSchema(Esquema);
    }
}
```

**`src/EJ-N3.9.Tramos.Infrastructure/DependencyInjection.cs`**, completo. Se suman el contexto de cuentas, con su historial de migraciones en su esquema, y `AddAlmacenDeCuentas`:

```csharp
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Application;
using Tramos.Application.Lectura;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence;
using Tramos.Infrastructure.Persistence.Consultas;
using Tramos.Infrastructure.Persistence.Cuentas;
using Tramos.Infrastructure.Persistence.Repositories;

namespace Tramos.Infrastructure;

/// <summary>
/// Lo que Infrastructure le aporta al contenedor de dependencias: el contexto, con su base, y los adaptadores
/// de los puertos. Quien arranca la aplicación (Program.cs) llama a AddInfrastructure y no sabe nada más.
/// </summary>
public static class DependencyInjection
{
    public static IServiceCollection AddInfrastructure(this IServiceCollection services, string? cadenaDeConexion)
    {
        // El proveedor. Es la única línea que nombra el motor: el laboratorio decía UseSqlite; el motor del
        // organismo es PostgreSQL, y la línea pasa a ser UseNpgsql. Domain y Application no cambian.
        // Las opciones se arman la primera vez que alguien pide el contexto: sin cadena, el error sale ahí.
        services.AddDbContext<TramosDbContext>(opciones => opciones.UseNpgsql(Cadena(cadenaDeConexion)));

        // Las cuentas del panel, en la misma base y en su esquema. Su historial de migraciones va aparte, en
        // identidad.__EFMigrationsHistory: las migraciones del caso y las de las cuentas no se pisan.
        services.AddDbContext<CuentasDbContext>(opciones => opciones.UseNpgsql(Cadena(cadenaDeConexion),
            npgsql => npgsql.MigrationsHistoryTable("__EFMigrationsHistory", CuentasDbContext.Esquema)));

        // Un contexto por ámbito (por pedido), y los adaptadores con el mismo ciclo de vida.
        services.AddScoped<ITramoRepository, TramoRepository>();
        services.AddScoped<IConsultaDeRutas, ConsultaDeRutas>();
        services.AddScoped<IUnidadDeTrabajo, UnidadDeTrabajo>();
        services.AddScoped<IConsultaDeTramos, ConsultaDeTramos>();

        return services;
    }

    /// <summary>
    /// Dónde guarda Identity las cuentas: en CuentasDbContext, con EF Core. Quien arranca la aplicación registra
    /// Identity (AddIdentityCore) y le dice, con esta línea, dónde están las cuentas, sin nombrar el contexto.
    /// </summary>
    public static IdentityBuilder AddAlmacenDeCuentas(this IdentityBuilder identidad) =>
        identidad.AddEntityFrameworkStores<CuentasDbContext>();

    private static string Cadena(string? cadenaDeConexion) =>
        cadenaDeConexion ?? throw new InvalidOperationException(
            "Falta la cadena de conexión «Tramos» (variable de entorno ConnectionStrings__Tramos).");
}
```

**La migración de las cuentas** se genera con la herramienta de EF Core ([U-N2.8](#u-n2-8)<!-- etapa 6 -->), nombrando el contexto, porque ahora hay dos (la orden, como la registró `SALIDA.md`, «Qué se corrió»):

```bash
dotnet ef migrations add Cuentas --context CuentasDbContext \
  --project src/EJ-N3.9.Tramos.Infrastructure --startup-project src/EJ-N3.9.Tramos.WebAPI \
  --output-dir Persistence/Cuentas/Migrations
```

El archivo de la migración lo genera la herramienta: no se copia aquí (está en la carpeta). Que no quede nada sin migrar en ninguno de los dos contextos (paso 2):

```text
### 2. Ningún cambio del modelo sin migrar, en los dos contextos
$ dotnet ef migrations has-pending-model-changes --context TramosDbContext --project src/EJ-N3.9.Tramos.Infrastructure --startup-project src/EJ-N3.9.Tramos.WebAPI --no-build
No changes have been made to the model since the last migration.
[rc=0]
$ dotnet ef migrations has-pending-model-changes --context CuentasDbContext --project src/EJ-N3.9.Tramos.Infrastructure --startup-project src/EJ-N3.9.Tramos.WebAPI --no-build
No changes have been made to the model since the last migration.
[rc=0]
```

**`src/EJ-N3.9.Tramos.Contracts/Cuentas/IngresoRequest.cs`** y **`SesionResponse.cs`**, completos:

```csharp
namespace Tramos.Contracts.Cuentas;

/// <summary>
/// Lo que el panel manda para ingresar: el usuario y la clave que escribió la persona. Viaja una sola vez, en el
/// ingreso; después viaja la cookie.
/// </summary>
public record IngresoRequest(string Usuario, string Clave);
```

```csharp
namespace Tramos.Contracts.Cuentas;

/// <summary>Quién es, para la API, el que llama: el nombre de usuario que trae la cookie.</summary>
public record SesionResponse(string Usuario);
```

**`src/EJ-N3.9.Tramos.WebAPI/Controllers/CuentasController.cs`**, completo:

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Tramos.Contracts.Cuentas;

namespace Tramos.WebAPI.Controllers;

/// <summary>
/// El ingreso y la sesión. La API es la única que conoce las cuentas: verifica la clave con Identity y, si es la
/// correcta, emite la cookie de sesión. El panel no ve la base de cuentas: pide el ingreso aquí, por loopback.
/// </summary>
[ApiController]
[Route("api/cuentas")]
public class CuentasController : ControllerBase
{
    private readonly SignInManager<IdentityUser> _ingreso;

    public CuentasController(SignInManager<IdentityUser> ingreso) => _ingreso = ingreso;

    /// <summary>
    /// POST /api/cuentas/ingreso: público a propósito (quien ingresa todavía no tiene sesión). Con la clave correcta,
    /// 204 y la cookie en Set-Cookie. Con cualquier otra cosa, 401 y el mismo mensaje: no se dice si falló el usuario,
    /// la clave o si la cuenta quedó bloqueada por intentos.
    /// </summary>
    [HttpPost("ingreso")]
    [AllowAnonymous]
    public async Task<IActionResult> Ingreso(IngresoRequest pedido)
    {
        var resultado = await _ingreso.PasswordSignInAsync(pedido.Usuario, pedido.Clave,
            isPersistent: false, lockoutOnFailure: true);

        return resultado.Succeeded
            ? NoContent()
            : Problem(statusCode: StatusCodes.Status401Unauthorized, title: "Usuario o clave incorrectos.");
    }

    /// <summary>GET /api/cuentas/sesion: quién es, para la API, el que llama. Sin cookie válida, 401.</summary>
    [HttpGet("sesion")]
    public ActionResult<SesionResponse> Actual() => new SesionResponse(User.Identity!.Name!);

    /// <summary>POST /api/cuentas/salida: la API le pide al navegador que borre la cookie (Set-Cookie vencida).</summary>
    [HttpPost("salida")]
    public async Task<IActionResult> Salida()
    {
        await _ingreso.SignOutAsync();
        return NoContent();
    }
}
```

**`src/EJ-N3.9.Tramos.WebAPI/Cuentas/PrimerAdministrador.cs`**, completo:

```csharp
using Microsoft.AspNetCore.Identity;

namespace Tramos.WebAPI.Cuentas;

/// <summary>
/// El primer arranque: si no hay ninguna cuenta y la configuración trae «AdministradorInicial», crea esa cuenta.
/// El usuario y la clave salen de la configuración (en desarrollo, de las variables de entorno
/// AdministradorInicial__Usuario y AdministradorInicial__Clave), nunca del repositorio. Si ya hay cuentas, no hace
/// nada: la clave inicial deja de servir para crear otra. Las demás cuentas las crea quien administra.
/// </summary>
public static class PrimerAdministrador
{
    /// <summary>Devuelve true si creó la cuenta.</summary>
    public static async Task<bool> CrearSiFaltaAsync(IServiceProvider servicios, IConfiguration configuracion)
    {
        var usuario = configuracion["AdministradorInicial:Usuario"];
        var clave = configuracion["AdministradorInicial:Clave"];
        if (string.IsNullOrEmpty(usuario) || string.IsNullOrEmpty(clave))
            return false;   // nada que crear: no se pidió

        await using var ambito = servicios.CreateAsyncScope();
        var cuentas = ambito.ServiceProvider.GetRequiredService<UserManager<IdentityUser>>();
        var registro = ambito.ServiceProvider.GetRequiredService<ILoggerFactory>().CreateLogger("Tramos.Cuentas");

        if (cuentas.Users.Any())
        {
            registro.LogInformation("Ya hay cuentas: no se crea el administrador inicial.");
            return false;
        }

        // Identity guarda el hash de la clave, no la clave, y rechaza la que no cumple su política (largo, dígito,
        // mayúscula, minúscula y un signo, por omisión).
        var resultado = await cuentas.CreateAsync(new IdentityUser(usuario), clave);
        if (!resultado.Succeeded)
            throw new InvalidOperationException("No se pudo crear el administrador inicial: "
                + string.Join(" ", resultado.Errors.Select(e => e.Description)));

        registro.LogInformation("Se creó la primera cuenta, «{Usuario}».", usuario);
        return true;
    }
}
```

**`tests/EJ-N3.9.Tramos.WebAPI.Tests/Api/PrimerAdministradorTests.cs`**, completo:

```csharp
using System.Net.Http.Json;
using Microsoft.AspNetCore.Identity;
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Contracts.Cuentas;
using Tramos.WebAPI.Cuentas;

namespace Tramos.WebAPI.Tests.Api;

/// <summary>
/// El primer arranque crea la primera cuenta, sólo si no hay ninguna. La clave sale de la configuración; aquí se
/// inventa en cada corrida.
/// </summary>
[Category("Base")]
[TestFixture]
public class PrimerAdministradorTests : ApiConBase
{
    private static readonly string ClaveInicial = $"Inicial-1{Guid.NewGuid():N}";

    private static IConfiguration Configuracion(string? usuario, string? clave) =>
        new ConfigurationBuilder().AddInMemoryCollection(new Dictionary<string, string?>
        {
            ["AdministradorInicial:Usuario"] = usuario,
            ["AdministradorInicial:Clave"] = clave,
        }).Build();

    private async Task<string[]> CuentasAsync()
    {
        await using var ambito = Servicios.CreateAsyncScope();
        return ambito.ServiceProvider.GetRequiredService<UserManager<IdentityUser>>().Users
            .Select(u => u.UserName!).OrderBy(n => n).ToArray();
    }

    private async Task BorrarLasCuentasAsync()
    {
        await using var ambito = Servicios.CreateAsyncScope();
        var cuentas = ambito.ServiceProvider.GetRequiredService<UserManager<IdentityUser>>();
        foreach (var cuenta in cuentas.Users.ToList())
            await cuentas.DeleteAsync(cuenta);
    }

    [Test]
    public async Task Sin_cuentas_crea_la_primera_y_despues_ya_no()
    {
        await BorrarLasCuentasAsync();
        var configuracion = Configuracion("admin", ClaveInicial);

        var primera = await PrimerAdministrador.CrearSiFaltaAsync(Servicios, configuracion);
        var segunda = await PrimerAdministrador.CrearSiFaltaAsync(Servicios, configuracion);

        Assert.That(primera, Is.True);
        Assert.That(segunda, Is.False);
        Assert.That(await CuentasAsync(), Is.EqualTo(new[] { "admin" }));

        using var cliente = ClienteSinSesion();
        var ingreso = await cliente.PostAsJsonAsync("/api/cuentas/ingreso", new IngresoRequest("admin", ClaveInicial));
        Assert.That((int)ingreso.StatusCode, Is.EqualTo(204), "la cuenta creada ingresa");
    }

    [Test]
    public async Task Con_cuentas_no_crea_otra()
    {
        var creada = await PrimerAdministrador.CrearSiFaltaAsync(Servicios, Configuracion("admin", ClaveInicial));

        Assert.That(creada, Is.False);
        Assert.That(await CuentasAsync(), Is.EqualTo(new[] { Operador }));
    }

    [Test]
    public async Task Sin_configuracion_no_hace_nada()
    {
        await BorrarLasCuentasAsync();

        var creada = await PrimerAdministrador.CrearSiFaltaAsync(Servicios, Configuracion(null, null));

        Assert.That(creada, Is.False);
        Assert.That(await CuentasAsync(), Is.Empty);
    }

    [Test]
    public async Task Una_clave_que_no_cumple_la_politica_no_crea_la_cuenta()
    {
        await BorrarLasCuentasAsync();

        var error = Assert.ThrowsAsync<InvalidOperationException>(() =>
            PrimerAdministrador.CrearSiFaltaAsync(Servicios, Configuracion("admin", "admin")));
        TestContext.Out.WriteLine(error!.Message);

        Assert.That(await CuentasAsync(), Is.Empty);
    }
}
```

**La página de ingreso del panel**, `Components/Pages/Ingreso.razor` y su marco `Components/Layout/IngresoLayout.razor`, completos. La página se dibuja en el servidor, sin circuito, y su formulario va por `POST` al endpoint de [T-N3.3.2](#t-n3-3-2), con su token antifalsificación:

```razor
@page "/ingreso"
@using Microsoft.AspNetCore.Authorization
@attribute [AllowAnonymous]
@layout IngresoLayout

@* Sin @rendermode: se dibuja en el servidor y no abre circuito. El formulario viaja por POST a un endpoint, porque la
   cookie se escribe en la respuesta HTTP. Lleva su token antifalsificación, y data-enhance="false" deja que el
   navegador haga el envío completo. *@

<PageTitle>Ingresar · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    <span class="crumb__here" aria-current="page">Ingresar</span>
</nav>

<div class="head">
    <div>
        <h1>Ingresar <em>al panel</em></h1>
        <p>Con el usuario y la clave que te dio quien administra el panel.</p>
    </div>
</div>

@if (Estado == "rechazado")
{
    @* Un solo mensaje para todo rechazo: no dice si falló el usuario o la clave. *@
    <p class="msg-state" role="alert">Usuario o clave incorrectos.</p>
}
else if (Estado == "salida")
{
    <p class="msg-state">Cerraste la sesión.</p>
}

<form method="post" action="cuenta/ingreso" data-enhance="false" class="form-ingreso">
    <AntiforgeryToken />
    <input type="hidden" name="returnUrl" value="@ReturnUrl" />

    <label class="field__label" for="usuario">Usuario</label>
    <input class="form-ingreso__campo" id="usuario" name="usuario" type="text" autocomplete="username" required />

    <label class="field__label" for="clave">Clave</label>
    <input class="form-ingreso__campo" id="clave" name="clave" type="password" autocomplete="current-password" required />

    <button type="submit" class="btn btn--primario">Ingresar</button>
</form>

@code {
    /// <summary>Cómo terminó el intento anterior: «rechazado» o «salida».</summary>
    [SupplyParameterFromQuery(Name = "estado")]
    public string? Estado { get; set; }

    /// <summary>La página que la persona pidió antes de que el panel la mandara a ingresar.</summary>
    [SupplyParameterFromQuery(Name = "ReturnUrl")]
    public string? ReturnUrl { get; set; }
}
```

```razor
@* El marco de la página de ingreso: sin barra ni menú, porque todavía no hay a dónde ir. *@
@inherits LayoutComponentBase

<div class="shell">
    <main class="wrap">
        @Body
    </main>
</div>
```

Dos cambios chicos completan el panel: `Components/_Imports.razor` suma `@using Tramos.Contracts.Cuentas` y `@using Tramos.Panel.Cuentas`, y la hoja `wwwroot/css/panel.css` suma las clases del formulario de ingreso:

```diff
243a244,251
> 
> /* El formulario de ingreso: una columna angosta, con los campos uno debajo del otro. */
> .form-ingreso { display: grid; gap: 8px; max-width: 360px; }
> .form-ingreso__campo {
>     padding: 10px 12px; font: inherit; color: var(--ink);
>     background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius-sm);
> }
> .form-ingreso .btn { margin-top: 12px; justify-self: start; }
```

**Lo medido.** La política de claves de Identity, en el primer arranque con una clave débil (paso 5, con el mensaje de Identity en inglés):

```text
No se pudo crear el administrador inicial: Passwords must be at least 6 characters. Passwords must have at least one non alphanumeric character. Passwords must have at least one digit ('0'-'9'). Passwords must have at least one uppercase ('A'-'Z').
```

El ingreso rechazado y el aceptado, desde el panel (pasos 7.3 y 7.4), y el registro del primer arranque (paso 7.9):

```text
### 7.3 La página de ingreso y un ingreso rechazado
$ curl -s -c sesion.txt http://localhost:5256/ingreso?ReturnUrl=%2F   (se guarda la cookie antifalsificación y se lee el token del formulario)
token del formulario: 155 caracteres
$ curl -s -i -b sesion.txt -c sesion.txt -d "__RequestVerificationToken=<token>&usuario=admin&clave=Otra-clave-1&returnUrl=/" http://localhost:5256/cuenta/ingreso
HTTP/1.1 302 Found
Location: /ingreso?estado=rechazado&ReturnUrl=%2F
[rc=0]

### 7.4 El ingreso aceptado
$ curl -s -i -b sesion.txt -c sesion.txt -d "__RequestVerificationToken=<token>&usuario=admin&clave=<la del primer arranque>&returnUrl=/" http://localhost:5256/cuenta/ingreso
HTTP/1.1 302 Found
Location: /
Set-Cookie: .Tramos.Sesion=<tapado>; path=/; samesite=lax; httponly
[rc=0]
cookie de sesión guardada: 624 caracteres
```

```text
### 7.9 El registro de la API: el primer arranque
info: Tramos.Cuentas[0]
      Se creó la primera cuenta, «admin».
$ ls /tmp/claves
key-cbd29cc1-0d37-4969-9f0b-0dbb30baf63f.xml
2026-12-09T10:49:42+00:00
```

**EJ-N3.8, como contraste** ([T-N3.3.2](#t-n3-3-2)): el mismo ingreso, sin sistema de identidad. Lo que lo hace «malo» es exactamente lo que esta sección resuelve: no hay cuentas, no hay hash y la credencial está en el código.

#### 5. Preguntas guía

- ¿Qué tablas y qué columnas crea la migración `Cuentas`? Buscá dónde estaría la clave y explicá por qué no está.
  *Pista:* [T-N3.3.3, parte 2](#t-n3-3-3), «¿Qué guarda la base de una cuenta…?», y `CuentasDbContext.cs` en la parte 4. Las columnas no están en la guía: se leen en el archivo que genera la orden de la migración de la parte 4, en la carpeta de EJ-N3.9.
- ¿Cómo se crea el primer administrador en EJ-N3.9, y qué pasa si arrancás la API una segunda vez con otra clave inicial?
  *Pista:* [T-N3.3.3, parte 2](#t-n3-3-3), «¿Cómo entra la primera persona…?»; en la parte 4, `PrimerAdministrador.cs` y `PrimerAdministradorTests.cs`.
- ¿Qué diferencia hay entre este sistema y la credencial fija de laboratorio de EJ-N3.8? Respondé con lo que cada uno guarda y con lo que cada uno compara.
  *Pista:* «EJ-N3.8, como contraste», al final de la parte 4 de [T-N3.3.3](#t-n3-3-3), y el ejemplo entero en la parte 4 de [T-N3.3.2](#t-n3-3-2).
- Leyendo un ingreso ajeno: ¿el mensaje de error distingue usuario de clave? ¿Cuenta los intentos fallidos?
  *Pista:* [T-N3.3.3, parte 2](#t-n3-3-3), «¿Qué le contesta el ingreso a quien se equivocó?»; `CuentasController.cs` en la parte 4, y las filas «Bloqueo» y «Mensaje de rechazo» del anexo.
- ¿Cuándo no aplica? Para las cuentas que no ingresan al panel: el técnico QGIS entra a la base con su cuenta de base (Plan de Trabajo de la PPS<!-- etapa 6: PA:L262 -->; guía 1, N2), y la cuenta de la aplicación con que la API habla con la base tampoco es una cuenta de Identity.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una tabla `Usuarios` propia con la clave en texto, o un hash calculado a mano | Las tablas y el código de Identity: el proyecto no escribe ni el hash ni la comparación |
| La primera cuenta está en el código o en una migración con su clave | Sale de la configuración del entorno, sólo si no hay cuentas |
| «El usuario no existe» y «La clave es incorrecta» | Un solo mensaje y el mismo código para todo rechazo |
| Una entidad `Usuario` en Domain para poder ingresar | Las cuentas en Infrastructure; el dominio conoce sólo el nombre de quien hizo algo ([U-N3.6](#u-n3-6)) |
| Las tablas de cuentas mezcladas con las del caso y sus migraciones | Su propio esquema y su propio historial de migraciones |

**Antipatrones.** Desactivar la política de claves «para probar» y olvidarse; mandar la clave en cada pedido en lugar de usar la cookie; que el panel abra la base de cuentas para verificar la clave por su cuenta.

**Puntos clave.**
- Las cuentas y las claves las guarda el sistema de identidad: en los ejemplos, ASP.NET Core Identity (criterio del material; que sea lo que pide el Plan sigue SIN VERIFICAR).
- La base guarda el hash, no la clave.
- La primera cuenta sale de la configuración, en el primer arranque.
- El ingreso no dice qué falló.

#### 7. Anexo

**La ficha del sistema de identidad del proyecto.** Sin archivo propio: se completa aquí y va al ADR del proyecto si cambia alguna respuesta ([U-N1.7](#u-n1-7)<!-- etapa 6 -->).

| Campo | En EJ-N3.9 | Pregunta que lo completa |
| --- | --- | --- |
| Sistema | ASP.NET Core Identity (`AddIdentityCore`) | ¿Qué sistema guarda las cuentas y con qué fuente se justifica? |
| Almacén | `CuentasDbContext`, esquema `identidad`, misma base | ¿Dónde viven las cuentas, y separadas de qué? |
| Qué se guarda | nombre de cuenta, hash de la clave, datos de bloqueo | ¿Hay alguna columna con la clave o con un dato que no hace falta? |
| Primera cuenta | `AdministradorInicial__Usuario` y `__Clave`, sólo si no hay cuentas | ¿Cómo entra la primera persona sin una clave en el repositorio? |
| Política de claves | la de Identity, por omisión | ¿Qué rechaza, y se probó? |
| Bloqueo | `lockoutOnFailure: true`; no probado | ¿Cuántos intentos, cuánto tiempo, y qué prueba lo mide? |
| Mensaje de rechazo | 401, «Usuario o clave incorrectos.» | ¿Distingue algo que no debería? |
| Quién ve la base de cuentas | sólo la API | ¿Algún otro proyecto la referencia? |

**Lista de verificación.**
- [ ] Ningún archivo del repositorio tiene una clave de una cuenta.
- [ ] La migración de cuentas no tiene columna con la clave.
- [ ] El primer arranque no crea una segunda cuenta.
- [ ] Una clave débil no crea la cuenta.
- [ ] Usuario inexistente y clave equivocada dan la misma respuesta.
- [ ] El panel referencia sólo `Contracts`.

**Fuentes.** [Microsoft Learn, *Introduction to Identity on ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/identity?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [Microsoft Learn, *ASP.NET Core Blazor authentication and authorization*](https://learn.microsoft.com/en-us/aspnet/core/blazor/security/?view=aspnetcore-10.0) (actualizada el 2026-12-02); `01-Marco-De-Referencia/Marco-De-Referencia.md` §4 y `01-Marco-De-Referencia/Caso-De-Estudio.md` §6; `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/` y su `SALIDA.md` (2026-12-09).
