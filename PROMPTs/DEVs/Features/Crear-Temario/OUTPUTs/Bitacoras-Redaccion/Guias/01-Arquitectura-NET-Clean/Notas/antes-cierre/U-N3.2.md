<a id="u-n3-2"></a>
## U-N3.2 El contrato: OpenAPI

Marca PPS: esencial<!-- etapa 6: PC:L232 --> · [T-N3.2.4](#t-n3-2-4), sin fuente en el Plan

**Qué es.** Al terminar [U-N3.1](#u-n3-1), la API del tramo ya responde, pero quien la quiere usar (el panel, una prueba, la app de la guía 7 o el compañero que escribe el cliente) tiene que leer el controlador para saber qué direcciones hay, qué mandar y qué le pueden contestar. Esta unidad hace que la API publique esa información en un documento que un programa y una persona pueden leer: el documento OpenAPI. También declara en él qué operaciones piden credencial, lo compara con un contrato escrito antes del código y deja probar la API desde una página, Scalar. Quién emite la credencial se trata en [U-N3.3](#u-n3-3), y qué nivel puede hacer cada operación, en [U-N3.4](#u-n3-4). El panel del caso llama a la API con su cookie ([U-N3.3](#u-n3-3)); el token Bearer de esta unidad es para los clientes de afuera y para las pruebas.

**Para quién.** El practicante que expone la porción del tramo (E1) y después la del bacheo (E2). Con el desarrollo tradicional (B) o con SDD (C), porque el contrato es el mismo y cambia sólo qué nace primero (C1). Lo usan también quien prueba la API ([U-N5.3](#u-n5-3)<!-- etapa 6 -->, guía 2) y quien verifica el código contra la spec ([U-N8.4](#u-n8-4)<!-- etapa 6 -->, guía 5). E1 a E7 son los escenarios del caso; C1 a C5, los contextos que cambian la respuesta, e I0 a I7, los incrementos en que se construye; los define el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 -->, [contextos](#mr-contextos)<!-- etapa 6 --> e [incrementos](#mr-incrementos)<!-- etapa 6 -->).

**Qué deja.** Publicar el documento OpenAPI de la API del tramo, con cada operación, sus códigos y su seguridad; compararlo con el contrato escrito primero; y probar que lo que declara de la seguridad es lo que la API exige. Se comprueba con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»<!-- etapa 6: PA:L239 -->, y con lo que pide la ficha de la unidad: «el documento lista cada operación» (el temario de las guías)<!-- etapa 6: ART §5.1.4 --> con sus códigos, y una prueba verifica que existe; aquí, con las pruebas del contrato de EJ-N3.6 en verde y respondiendo la pregunta identificadora de [T-N3.2.1](#t-n3-2-1) y la de [T-N3.2.3](#t-n3-2-3).

**Qué hay que saber antes.**
- [U-N3.1](#u-n3-1) (guía 1, el controlador del tramo con su Request y su Response): el documento describe esa API, y nada más.
- [U-N1.10](#u-n1-10)<!-- etapa 6 --> (guía 1, `Program.cs` y sus dos mitades): aquí se suman servicios en la primera mitad y direcciones en la segunda.
- [T-N1.6.3](#t-n1-6-3)<!-- etapa 6 --> (guía 1, el proyecto `Contracts`): el Request y el Response que el documento describe viven allí.
- Levantar PostgreSQL en un contenedor ([U-N6.2](#u-n6-2)<!-- etapa 6 -->, complemento de Entorno), sólo para las pruebas con base.
- **Prerrequisito invertido.** El token que esta unidad usa para probar se da hecho: lo firma la prueba con una clave inventada. Se aprende en [U-N3.3](#u-n3-3). La matriz nivel × operación se da hecha en `Caso-De-Estudio.md` §6; se aprende a convertir en políticas en [U-N3.4](#u-n3-4).
- Las historias HC-2, HC-3 y HC-5 se dan hechas en `Caso-De-Estudio.md` §3.2; se aprenden a escribir en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Ejemplo base: EJ-N3.6 (AC, construido).** Atraviesa las cuatro secciones; cada una lo nombra y usa una parte.
- **Qué demuestra:** que quien llama puede saber qué operaciones hay, qué mandar, qué le responden y que cada una pide un token, sin leer el código; que el documento generado se puede comparar con el contrato escrito primero; y que lo que el documento declara de la seguridad es lo que la API exige.
- **Precondiciones:** la carpeta de EJ-N3.16 ([T-N3.1.5](#t-n3-1-5)), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base, `postgis/postgis:18-3.7`. Los datos son los del conjunto de ejemplo del caso, ILUSTRATIVOS.
- **Qué suma a EJ-N3.16:** el contrato escrito primero (`contrato/tramos-v1.openapi.json`); `AddOpenApi` y `MapOpenApi`; Scalar; dos transformers que declaran el esquema Bearer y, en cada operación, el requisito y el 401; la autenticación con token y la política de respaldo; los códigos de cada acción en el controlador; y las pruebas del contrato.
- **Paquetes:** `Microsoft.AspNetCore.OpenApi` 10.0.16, `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.16 y `Scalar.AspNetCore` 3.4.4, las estables vigentes de nuget.org (los dos de Microsoft, en la línea 10.0; Scalar tiene su propia numeración), publicadas el 2026-12-08 (`Directory.Packages.props` de la raíz del repositorio de guías). NuGet resolvió `Microsoft.OpenApi` 2.13.0 (`SALIDA.md`, «Qué se corrió»).
- **Resultado esperado, medido:** 79 pruebas en verde sin base y 119 con base; tres fallas provocadas en rojo (sin `MapOpenApi`, un campo del Response renombrado, sin la política de respaldo).
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `b2428a1`.

**Temas.** [T-N3.2.1 OpenAPI nativo de .NET 10](#t-n3-2-1) · [T-N3.2.2 Seguridad declarada](#t-n3-2-2) · [T-N3.2.3 El contrato en B y en C](#t-n3-2-3) · [T-N3.2.4 Esquema Bearer en Scalar](#t-n3-2-4)

<a id="t-n3-2-1"></a>
### T-N3.2.1 OpenAPI nativo de .NET 10

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.6 (AC, construido: el ejemplo base); EJ-N3.5 (E: código existente en el laboratorio público, salida del 2026-12-09); EJ-N3.4 (Ext pendiente: todavía no está publicado en su fuente; ver la parte 4)

#### 1. Resumen ejecutivo

**Qué se aprende.** A hacer que la API del tramo genere y publique su documento OpenAPI, a leer qué dice de cada operación y a escribir la prueba que se pone en rojo si el documento deja de publicarse.

**Qué se necesita.** El controlador del tramo de [U-N3.1](#u-n3-1) y las dos mitades de `Program.cs` ([U-N1.10](#u-n1-10)<!-- etapa 6 -->).

Una API sin descripción obliga a quien llama a leer el código, o a preguntarle al autor. OpenAPI es un formato estándar para describir una API HTTP en JSON, y .NET 10 lo genera desde el mismo código de los controladores: dos líneas en `Program.cs` y el documento queda en una dirección fija. La sección muestra qué ve el generador solo y qué hay que decirle, y cierra con la prueba que vigila que el documento siga allí. Le sirve a quien construye la API y a quien la consume.

#### 2. Definición

**¿Cómo sabe quien llama qué operaciones hay y qué mandar, sin leer el código?**

**Respuesta: por el documento OpenAPI, una descripción en JSON de cada operación de la API: dirección, verbo, parámetros, cuerpo que pide, códigos que responde con su cuerpo, y los modelos de datos.**

Lo dice la especificación: «The OpenAPI Specification (OAS) defines a standard, programming language-agnostic interface description for HTTP APIs, which allows both humans and computers to discover and understand the capabilities of a service without requiring access to source code, additional documentation, or inspection of network traffic» ([OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html#abstract), «What is the OpenAPI Specification?», al principio de la página). Resuelve que el panel, una prueba y otro equipo sepan cómo llamar sin abrir `TramosController.cs`, y que una herramienta pueda armar un cliente o una página de prueba. **Qué no es:** la página que lo muestra. Scalar o Swagger UI son interfaces sobre el documento; el documento es el JSON que ellas leen. Tampoco es el proyecto `Contracts` de [T-N1.6.3](#t-n1-6-3)<!-- etapa 6 -->: ese comparte tipos de C# con un cliente .NET; el documento OpenAPI lo lee cualquier lenguaje. Ni es un `README.md` que cuenta la API en prosa: el README lo lee una persona; el documento OpenAPI tiene una forma fija que también lee un programa.

**¿Qué tiene que hacer la API para producir ese documento sin que nadie lo escriba a mano?**

**Respuesta: registrar el generador con `AddOpenApi()` en la primera mitad de `Program.cs` y publicar el documento con `MapOpenApi()` en la segunda; queda en `/openapi/v1.json`.**

Microsoft lo describe así: «The Microsoft.AspNetCore.OpenApi package provides built-in support for OpenAPI document generation in ASP.NET Core»; «Adds OpenAPI services using the AddOpenApi extension method on the app builder's service collection»; «Maps an endpoint for viewing the OpenAPI document in JSON format with the MapOpenApi extension method on the app»; y «By default, the OpenAPI endpoint registered via a call to MapOpenApi exposes the document at the /openapi/{documentName}.json endpoint» ([Microsoft Learn, *Generate OpenAPI documents*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/aspnetcore-openapi?view=aspnetcore-10.0), vista 10.0). La versión del formato: «In .NET 10, the default is 3.1» (misma página); EJ-N3.6 lo midió: `openapi: 3.1.1`. **Qué no es:** una interfaz. «Interactive UIs such as Swagger UI or Scalar are not included by default and must be added separately» (misma página): Scalar es otro paquete y otra línea. Tampoco es un archivo del repositorio: el documento generado se arma al pedirlo, desde el código que corre.

**¿Qué sabe el generador de una operación sin que se lo digan, y qué hay que decirle?**

**Respuesta: ve la dirección, el verbo, los parámetros, el tipo del cuerpo y el tipo que devuelve la acción; los demás códigos que la acción puede responder se le declaran con `[ProducesResponseType]`.**

Resuelve que el documento diga todo lo que la acción puede contestar, no sólo el caso feliz. En EJ-N3.6 todos los códigos están declarados con `ProducesResponseType` en el controlador, también los dos 200 de las consultas (`ProducesResponseType<TramoResponse>` y `ProducesResponseType<IReadOnlyList<TramoResponse>>`), además del 201, el 400, el 404 y el 422; el documento medido los lista (parte 4). Sin esos atributos lo midió una falla provocada (paso 11 de `SALIDA.md`): cada operación queda con un 200 y el 401 del transformer, y nada más. En las dos consultas, ese 200 trae el tipo que devuelve la acción (`ActionResult<…>`); en el alta, que devuelve `IActionResult`, es un 200 sin cuerpo, aunque la acción responde 201. El 400, el 404 y el 422 desaparecen, y con ellos los esquemas `ProblemDetails` y `ValidationProblemDetails`. **Qué no es:** una lectura del código de la acción. El generador no entra al `catch` que devuelve el 422: si no se declara, quien llama no se entera de que existe.

**¿Quién avisa si un cambio deja a la API sin publicar su documento?**

**Respuesta: una prueba automática que pide el documento y se pone en rojo si no está.**

Resuelve que el contrato no desaparezca sin que nadie lo note: borrar `MapOpenApi()` compila igual. EJ-N3.5 y EJ-N3.6 lo miden en la parte 4. **Qué no es:** la prueba de la página de Scalar. En los dos ejemplos, sin el documento, la página se sigue sirviendo y su prueba sigue en verde.

Términos de apoyo: documento OpenAPI, especificación OpenAPI, generador, transformer (se define en [T-N3.2.2](#t-n3-2-2)), interfaz de prueba.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El documento del alta y la consulta del tramo: `POST /api/tramos`, `GET /api/tramos`, `GET /api/tramos/{id}` con sus códigos | C3: en I1 se publica para la entidad de ejemplo; en I2, para el tramo ([incrementos](#mr-incrementos))<!-- etapa 6: ART §7 --> |
| E2 | El bacheo entra al documento cuando tenga controlador; mientras tanto, sólo está en el contrato escrito ([T-N3.2.3](#t-n3-2-3)) | Ninguno |
| E3, E6 · No aplica | El técnico corrige la geometría desde QGIS contra la base (E3), y la revisión en oficina (E6) no tiene API propia en esta guía | — |
| E4 | En otra computadora el documento sale igual: es parte del código. Sólo se publica en desarrollo (parte 4) | La dirección del servidor que el documento anuncia depende de dónde corre |
| E5 | La app de la cuadrilla puede leer el mismo documento para conocer la API (U-N13.8, A CONSTRUIR, guía 7) | C2: cliente MAUI |
| E7 | Al partir una historia en tareas, «publicar la operación en el documento» es parte de terminar el endpoint | C1: ver abajo |

En C1, con B el documento se genera del código y se lee después; con C, el contrato se escribe antes en la spec y el generado se compara con él ([T-N3.2.3](#t-n3-2-3)).

#### 4. Ejemplos concretos

**EJ-N3.6 (AC, construido; el ejemplo base, ver la apertura).** Lo que usa este tema: el generador, la dirección del documento y los códigos de cada acción.

El proyecto WebAPI suma tres referencias a paquetes, sin versión, porque las versiones viven en el `Directory.Packages.props` de la raíz:

```xml
<ItemGroup>
  <PackageReference Include="Microsoft.AspNetCore.OpenApi" />
  <PackageReference Include="Microsoft.AspNetCore.Authentication.JwtBearer" />
  <PackageReference Include="Scalar.AspNetCore" />
</ItemGroup>
```

```xml
<PackageVersion Include="Microsoft.AspNetCore.OpenApi" Version="10.0.16" />
<PackageVersion Include="Microsoft.AspNetCore.Authentication.JwtBearer" Version="10.0.16" />
<PackageVersion Include="Scalar.AspNetCore" Version="3.4.4" />
```

`Program.cs` completo. Lo nuevo frente a EJ-N3.16: los números estrictos, `AddOpenApi` con sus dos transformers, la autenticación y la política de respaldo (primera mitad); `UseAuthentication`, `UseAuthorization`, el documento y Scalar (segunda mitad). La seguridad se explica en [T-N3.2.2](#t-n3-2-2) y [T-N3.2.4](#t-n3-2-4); los números, en [T-N3.2.3](#t-n3-2-3).

```csharp
using System.Text;
using System.Text.Json.Serialization;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.Authorization;
using Microsoft.IdentityModel.Tokens;
using Scalar.AspNetCore;
using Tramos.Application.AltaDeTramo;
using Tramos.Application.Lectura;
using Tramos.Infrastructure;
using Tramos.WebAPI.OpenApi;

// Primera mitad: registrar en el contenedor lo que la aplicación usa.
var builder = WebApplication.CreateBuilder(args);

// La base: la cadena de conexión «Tramos» sale de la configuración (en desarrollo, de la variable de entorno
// ConnectionStrings__Tramos; nunca del repositorio). Program.cs no nombra el motor: lo elige AddInfrastructure.
builder.Services.AddInfrastructure(builder.Configuration.GetConnectionString("Tramos"));

// Los números del JSON, sólo como números. Por omisión, ASP.NET Core también acepta "12.5" (texto) donde va un
// número, y el documento generado lo declara («number|string»). El contrato dice «number»: el código se ajusta al
// contrato. Se fija en los dos lugares: el de los controladores (lo que la API acepta) y el que lee el generador
// del documento (lo que la API declara).
builder.Services.AddControllers()                  // los controladores, con su validación
    .AddJsonOptions(o => o.JsonSerializerOptions.NumberHandling = JsonNumberHandling.Strict);
builder.Services.ConfigureHttpJsonOptions(o => o.SerializerOptions.NumberHandling = JsonNumberHandling.Strict);
builder.Services.AddProblemDetails();             // los errores, en formato ProblemDetails
builder.Services.AddScoped<AltaDeTramoHandler>();  // el caso de uso del alta, tal cual
builder.Services.AddScoped<ObtenerTramoPorIdHandler>(); // la consulta por Id, que devuelve el modelo de lectura

// El documento OpenAPI, generado desde el código. Los dos transformers agregan lo que el generador no sabe solo:
// el esquema de seguridad Bearer (documento) y, en cada operación que pide credencial, el requisito y su 401.
builder.Services.AddOpenApi(opciones =>
{
    opciones.AddDocumentTransformer<EsquemaBearer>();
    opciones.AddOperationTransformer<SeguridadDeCadaOperacion>();
});

// Quién llama: un token Bearer firmado. La clave, el emisor y la audiencia salen de la configuración (sección
// «Autenticacion»; en desarrollo, variables de entorno como Autenticacion__ClaveDeFirma), nunca del repositorio.
// Sin clave, ningún token es válido y toda operación protegida responde 401. Quién emite el token es otro tema.
var autenticacion = builder.Configuration.GetSection("Autenticacion");
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(opciones =>
    {
        var clave = autenticacion["ClaveDeFirma"];
        opciones.MapInboundClaims = false;
        opciones.TokenValidationParameters = new TokenValidationParameters
        {
            ValidIssuer = autenticacion["Emisor"],
            ValidAudience = autenticacion["Audiencia"],
            IssuerSigningKey = string.IsNullOrEmpty(clave) ? null : new SymmetricSecurityKey(Encoding.UTF8.GetBytes(clave)),
            ClockSkew = TimeSpan.Zero,
        };
    });

// Toda operación pide credencial salvo la que se marca pública a propósito (AllowAnonymous). Es la fila «Sin
// identificar → 401» de la matriz nivel × operación del caso. Los niveles 1 y 2 (403) todavía no están.
builder.Services.AddAuthorization(opciones =>
    opciones.FallbackPolicy = new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build());

// Segunda mitad: armar el pipeline que recorre cada pedido.
var app = builder.Build();

app.UseExceptionHandler();   // una excepción que nadie capturó sale como 500, en ProblemDetails y sin detalles internos
app.UseStatusCodePages();    // un 404 o un 405 sin cuerpo también sale en ProblemDetails

app.UseAuthentication();     // lee el token, si viene
app.UseAuthorization();      // decide: sin usuario identificado, 401

// El documento y su página, sólo en desarrollo (como la plantilla), y públicos a propósito: quien llama los lee antes
// de tener un token. El documento queda en /openapi/v1.json y la página en /scalar/v1.
if (app.Environment.IsDevelopment())
{
    app.MapOpenApi().AllowAnonymous();
    app.MapScalarApiReference(opciones => opciones
            .WithTitle("Tramos — API")
            .AddPreferredSecuritySchemes([EsquemaBearer.Nombre]))
        .AllowAnonymous();
}

// Las capas que la WebAPI alcanza por sus referencias. No es una operación del caso: no entra en el documento y
// queda pública, como en los pasos anteriores.
app.MapGet("/capas", () => new[]
{
    Tramos.Domain.Capa.Nombre,
    Tramos.Application.Capa.Nombre,
    Tramos.Infrastructure.Capa.Nombre,
    Tramos.Contracts.Capa.Nombre,
}).AllowAnonymous().ExcludeFromDescription();

app.MapControllers();        // sin esta línea, ningún controlador recibe pedidos

app.Run();
```

Cómo se lee lo de este tema: `AddOpenApi(...)` registra el generador; `app.MapOpenApi()` publica el documento en `/openapi/v1.json`, y `.AllowAnonymous()` lo deja leer sin token, porque quien llama lo necesita antes de tener uno. Las dos líneas están dentro de `if (app.Environment.IsDevelopment())`, como en el ejemplo de Microsoft, que también publica el documento sólo en desarrollo (página citada en la parte 2). Fuera de desarrollo la API no publica el documento; publicarlo en producción es una decisión del proyecto, que esta guía no toma. `/capas` lleva `.ExcludeFromDescription()`: no es una operación del caso y no entra al documento.

`TramosController.cs` completo. Frente a EJ-N3.16 cambian sólo los atributos `ProducesResponseType`, uno por cada código que la acción puede responder:

```csharp
using Microsoft.AspNetCore.Mvc;
using Tramos.Application.AltaDeTramo;
using Tramos.Application.Lectura;
using Tramos.Contracts;
using Tramos.Domain;

namespace Tramos.WebAPI.Controllers;

/// <summary>
/// El controlador del tramo con su contrato: entra un AltaDeTramoRequest, sale un TramoResponse, y en el medio
/// nadie ve la entidad. Cada traducción está escrita a mano, en un solo lugar.
/// Los ProducesResponseType declaran en el documento OpenAPI los códigos que cada acción puede responder: el
/// generador sólo ve el tipo que devuelve la acción (200), no los 400, 404 o 422 que salen de su código. El 401 lo
/// agrega el transformer de seguridad.
/// </summary>
[ApiController]
[Route("api/tramos")]
public class TramosController : ControllerBase
{
    private readonly AltaDeTramoHandler _alta;
    private readonly ObtenerTramoPorIdHandler _obtener;
    private readonly IConsultaDeTramos _consulta;

    public TramosController(AltaDeTramoHandler alta, ObtenerTramoPorIdHandler obtener, IConsultaDeTramos consulta)
    {
        _alta = alta;
        _obtener = obtener;
        _consulta = consulta;
    }

    /// <summary>POST /api/tramos: el alta, como en EJ-N3.3. El caso de uso valida, guarda y confirma.</summary>
    [HttpPost]
    [ProducesResponseType(StatusCodes.Status201Created)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest, "application/problem+json")]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status422UnprocessableEntity, "application/problem+json")]
    public async Task<IActionResult> Alta(AltaDeTramoRequest request, CancellationToken ct)
    {
        Guid id;
        try
        {
            id = await _alta.Handle(ACommand(request), ct);
        }
        catch (DomainException ex)
        {
            return Problem(
                title: "El tramo no cumple una regla del alta.",
                detail: ex.Message,
                statusCode: StatusCodes.Status422UnprocessableEntity);
        }

        return CreatedAtAction(nameof(ObtenerPorId), new { id }, null);
    }

    /// <summary>GET /api/tramos/{id}: un tramo. La entidad se convierte en Application (TramoDto.From) y aquí, en Response.</summary>
    [HttpGet("{id:guid}")]
    [ProducesResponseType<TramoResponse>(StatusCodes.Status200OK)]
    [ProducesResponseType<ProblemDetails>(StatusCodes.Status404NotFound, "application/problem+json")]
    public async Task<ActionResult<TramoResponse>> ObtenerPorId(Guid id, CancellationToken ct)
    {
        var tramo = await _obtener.Handle(new ObtenerTramoPorIdQuery(id), ct);
        return tramo is null ? NotFound() : Ok(AResponse(tramo));
    }

    /// <summary>GET /api/tramos?ruta=RN9999: los tramos de una ruta, proyectados en la consulta.</summary>
    [HttpGet]
    [ProducesResponseType<IReadOnlyList<TramoResponse>>(StatusCodes.Status200OK)]
    [ProducesResponseType<ValidationProblemDetails>(StatusCodes.Status400BadRequest, "application/problem+json")]
    public async Task<ActionResult<IReadOnlyList<TramoResponse>>> DeLaRuta([FromQuery] string ruta, CancellationToken ct)
    {
        var tramos = await _consulta.DeLaRutaAsync(ruta, ct);
        return Ok(tramos.Select(AResponse).ToList());
    }

    // Entrada: del contrato al Command. Quien llama decide estos cuatro datos; el Id lo pone el sistema.
    // El código puede faltar: el caso de uso lo exige y responde 422.
    private static AltaDeTramoCommand ACommand(AltaDeTramoRequest request) => new(
        request.Codigo ?? "",
        Enum.Parse<Superficie>(request.Superficie!),
        request.ProgresivaOrigenKm!.Value,
        request.ProgresivaDestinoKm!.Value);

    // Salida: del modelo de lectura al contrato. Aquí se decide, campo por campo, qué se publica.
    private static TramoResponse AResponse(TramoDto tramo) => new(
        tramo.Id,
        tramo.Codigo,
        tramo.Superficie.ToString(),
        tramo.ProgresivaOrigenKm,
        tramo.ProgresivaDestinoKm);
}
```

Una aclaración sobre el comentario de la clase: dice que el generador «sólo ve el tipo que devuelve la acción (200)», pero en este controlador los dos 200 también están declarados con `ProducesResponseType`. Sin esos atributos, el generador pone un 200 en cada operación, también en el alta, que responde 201 (medido; parte 2).

Precondiciones: la carpeta del ejemplo y los dos contenedores. La base y el SDK se levantan así (`SALIDA.md`, «Qué se corrió»), desde la raíz del repositorio de guías (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run -d --rm --name ej-n3-6-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

docker run --rm -it --network container:ej-n3-6-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

docker stop ej-n3-6-pg   # al terminar
```

Y dentro del contenedor del SDK, en la carpeta del ejemplo:

```bash
dotnet test EJ-N3.6-Contrato-OpenAPI.slnx --filter "Category!=Base"   # sin base: el contrato, los 401 y Scalar
dotnet test EJ-N3.6-Contrato-OpenAPI.slnx                             # todo, con base
```

Resultado, tal como lo imprimió la prueba que pide el documento sin token (`SALIDA.md`, paso 3):

```text
> GET /openapi/v1.json (sin token)
< 200 OK; application/json; charset=utf-8
openapi: 3.1.1
POST  /api/tramos          [201, 400, 422, 401]
GET   /api/tramos          [200, 400, 401]
GET   /api/tramos/{id}     [200, 404, 401]
```

Tres operaciones, cada una con sus códigos, y `/capas` no aparece. El 401 lo agrega el transformer de [T-N3.2.2](#t-n3-2-2). El documento completo está en el mismo paso; dos detalles que conviene ver allí: el título que pone el generador es `Tramos.WebAPI | v1`, y la dirección del servidor, `http://localhost/`, la del servidor de pruebas.

La prueba que pide el documento es la primera de `DocumentoOpenApiTests.cs`. El archivo trae las cinco pruebas del contrato; cada sección explica la suya. Completo:

```csharp
using System.Net;
using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;
using Microsoft.AspNetCore.Mvc.Testing;

namespace Tramos.WebAPI.Tests.Contrato;

/// <summary>
/// El contrato de la API, sin base: el documento generado se publica, coincide con el contrato escrito primero
/// (contrato/tramos-v1.openapi.json) salvo lo que todavía no tiene código, y lo que declara de la seguridad es lo que
/// la API exige.
/// </summary>
public class DocumentoOpenApiTests
{
    /// <summary>
    /// Lo que el contrato escrito primero dice y el código todavía no tiene: el bacheo (HC-5) y el 403 de los niveles.
    /// Si el código lo suma, la línea sale de esta lista; si el código cambia otra cosa, la prueba lo marca.
    /// </summary>
    private static readonly string[] PendienteDeCodigo =
    [
        "GET /api/bacheos/{id}",
        "GET /api/bacheos/{id} · 200: BacheoResponse",
        "GET /api/bacheos/{id} · 401: sin cuerpo",
        "GET /api/bacheos/{id} · 404: ProblemDetails",
        "GET /api/bacheos/{id} · parámetro id en path: string",
        "GET /api/bacheos/{id} · seguridad Bearer",
        "POST /api/tramos/{tramoId}/bacheos",
        "POST /api/tramos/{tramoId}/bacheos · 201: sin cuerpo",
        "POST /api/tramos/{tramoId}/bacheos · 400: ValidationProblemDetails",
        "POST /api/tramos/{tramoId}/bacheos · 401: sin cuerpo",
        "POST /api/tramos/{tramoId}/bacheos · 403: sin cuerpo",
        "POST /api/tramos/{tramoId}/bacheos · 404: ProblemDetails",
        "POST /api/tramos/{tramoId}/bacheos · 422: ProblemDetails",
        "POST /api/tramos/{tramoId}/bacheos · parámetro tramoId en path: string",
        "POST /api/tramos/{tramoId}/bacheos · pedido: AltaDeBacheoRequest",
        "POST /api/tramos/{tramoId}/bacheos · seguridad Bearer",
        "POST /api/tramos · 403: sin cuerpo",
        "AltaDeBacheoRequest.areaM2: number",
        "AltaDeBacheoRequest.progresivaKm: number",
        "BacheoResponse.areaM2: number",
        "BacheoResponse.estado: string",
        "BacheoResponse.id: string",
        "BacheoResponse.progresivaKm: number",
        "BacheoResponse.tramoId: string",
    ];

    /// <summary>
    /// Lo que el documento generado dice distinto, sabido: los tres datos obligatorios del alta. El contrato dice
    /// «string» y «number»; el generado, «null|string» y «null|number», porque el pedido usa tipos que admiten null para
    /// que [Required] responda 400 cuando falta el dato. Un null también da 400: el generado describe el tipo de C#,
    /// no lo que la API acepta. Es un caso en que el documento generado no alcanza como contrato.
    /// </summary>
    private static readonly (string Contrato, string Generado)[] DiferenciasSabidas =
    [
        ("AltaDeTramoRequest.superficie: string", "AltaDeTramoRequest.superficie: null|string"),
        ("AltaDeTramoRequest.progresivaOrigenKm: number", "AltaDeTramoRequest.progresivaOrigenKm: null|number"),
        ("AltaDeTramoRequest.progresivaDestinoKm: number", "AltaDeTramoRequest.progresivaDestinoKm: null|number"),
    ];

    private WebApplicationFactory<Program> _fabrica = null!;
    private HttpClient _cliente = null!;

    [OneTimeSetUp]
    public void Levantar()
    {
        _fabrica = ApiSinBase.Crear();
        _cliente = _fabrica.CreateClient();
    }

    [OneTimeTearDown]
    public void Apagar()
    {
        _cliente.Dispose();
        _fabrica.Dispose();
    }

    [Test]
    public async Task El_documento_se_publica_sin_credencial_y_lista_cada_operacion_con_sus_codigos()
    {
        var respuesta = await _cliente.GetAsync("/openapi/v1.json");
        var json = await respuesta.Content.ReadAsStringAsync();
        TestContext.Out.WriteLine($"> GET /openapi/v1.json (sin token)");
        TestContext.Out.WriteLine($"< {(int)respuesta.StatusCode} {respuesta.ReasonPhrase}; {respuesta.Content.Headers.ContentType}");

        Assert.That(respuesta.StatusCode, Is.EqualTo(HttpStatusCode.OK));
        using var documento = JsonDocument.Parse(json);
        TestContext.Out.WriteLine($"openapi: {documento.RootElement.GetProperty("openapi").GetString()}");
        foreach (var ruta in documento.RootElement.GetProperty("paths").EnumerateObject())
        foreach (var verbo in ruta.Value.EnumerateObject())
            TestContext.Out.WriteLine($"{verbo.Name.ToUpperInvariant(),-5} {ruta.Name,-20} " +
                $"[{string.Join(", ", verbo.Value.GetProperty("responses").EnumerateObject().Select(r => r.Name))}]");

        TestContext.Out.WriteLine("");
        TestContext.Out.WriteLine("El documento generado, completo:");
        TestContext.Out.WriteLine(JsonSerializer.Serialize(documento.RootElement, new JsonSerializerOptions { WriteIndented = true,
            Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping }));
    }

    [Test]
    public async Task El_documento_generado_coincide_con_el_contrato_escrito_primero_salvo_lo_que_no_tiene_codigo()
    {
        using var generado = JsonDocument.Parse(await _cliente.GetStringAsync("/openapi/v1.json"));
        using var escrito = JsonDocument.Parse(await File.ReadAllTextAsync(
            Path.Combine(TestContext.CurrentContext.TestDirectory, "contrato", "tramos-v1.openapi.json")));

        var delCodigo = Firma.De(generado.RootElement);
        var delContrato = Firma.De(escrito.RootElement);
        var soloEnElContrato = delContrato.Except(delCodigo).ToList();
        var soloEnElCodigo = delCodigo.Except(delContrato).ToList();

        TestContext.Out.WriteLine($"Firma del contrato escrito: {delContrato.Count} líneas; del documento generado: {delCodigo.Count}; en las dos: {delContrato.Intersect(delCodigo).Count()}.");
        TestContext.Out.WriteLine("");
        TestContext.Out.WriteLine("En las dos:");
        foreach (var l in delContrato.Intersect(delCodigo)) TestContext.Out.WriteLine($"  = {l}");
        TestContext.Out.WriteLine($"Sólo en el contrato escrito ({soloEnElContrato.Count}):");
        foreach (var l in soloEnElContrato) TestContext.Out.WriteLine($"  - {l}");
        TestContext.Out.WriteLine($"Sólo en el documento generado ({soloEnElCodigo.Count}):");
        foreach (var l in soloEnElCodigo) TestContext.Out.WriteLine($"  + {l}");

        Assert.Multiple(() =>
        {
            Assert.That(soloEnElCodigo, Is.EquivalentTo(DiferenciasSabidas.Select(d => d.Generado)),
                "El código publica algo que el contrato no dice.");
            Assert.That(soloEnElContrato, Is.EquivalentTo(PendienteDeCodigo.Concat(DiferenciasSabidas.Select(d => d.Contrato))),
                "El contrato dice algo que el código no cumple.");
        });
    }

    [Test]
    public async Task Cada_operacion_que_declara_seguridad_responde_401_sin_token()
    {
        using var generado = JsonDocument.Parse(await _cliente.GetStringAsync("/openapi/v1.json"));
        var probadas = 0;

        foreach (var ruta in generado.RootElement.GetProperty("paths").EnumerateObject())
        foreach (var verbo in ruta.Value.EnumerateObject())
        {
            var declara = verbo.Value.TryGetProperty("security", out var s) && s.GetArrayLength() > 0;
            var direccion = ruta.Name.Replace("{id}", Guid.NewGuid().ToString()) + (ruta.Name == "/api/tramos" ? "?ruta=RN9999" : "");
            using var pedido = new HttpRequestMessage(new HttpMethod(verbo.Name.ToUpperInvariant()), direccion);
            if (verbo.Name == "post")
                pedido.Content = new StringContent("{}", Encoding.UTF8, "application/json");

            var respuesta = await _cliente.SendAsync(pedido);
            TestContext.Out.WriteLine($"> {pedido.Method} {direccion} (sin token; declara seguridad: {(declara ? "sí" : "no")})");
            TestContext.Out.WriteLine($"< {(int)respuesta.StatusCode} {respuesta.ReasonPhrase}; WWW-Authenticate: {respuesta.Headers.WwwAuthenticate}");

            Assert.That(declara, Is.True, $"{pedido.Method} {ruta.Name} no declara seguridad.");
            Assert.That(respuesta.StatusCode, Is.EqualTo(HttpStatusCode.Unauthorized));
            Assert.That(respuesta.Headers.WwwAuthenticate.ToString(), Does.StartWith("Bearer"));
            probadas++;
        }
        Assert.That(probadas, Is.EqualTo(3));
    }

    [Test]
    public async Task Un_token_vencido_o_firmado_con_otra_clave_tambien_401()
    {
        foreach (var (que, token) in new[]
                 {
                     ("vencido", TokenDePrueba.Crear(vencido: true)),
                     ("de otra clave", TokenDePrueba.Crear(clave: "otra-clave-de-32-caracteres-o-mas-que-la-api-no-conoce")),
                 })
        {
            using var pedido = new HttpRequestMessage(HttpMethod.Get, "/api/tramos?ruta=RN9999");
            pedido.Headers.Authorization = new AuthenticationHeaderValue("Bearer", token);
            var respuesta = await _cliente.SendAsync(pedido);
            TestContext.Out.WriteLine($"> GET /api/tramos?ruta=RN9999 (token {que})");
            TestContext.Out.WriteLine($"< {(int)respuesta.StatusCode} {respuesta.ReasonPhrase}; WWW-Authenticate: {respuesta.Headers.WwwAuthenticate}");
            Assert.That(respuesta.StatusCode, Is.EqualTo(HttpStatusCode.Unauthorized));
        }
    }

    [Test]
    public async Task Scalar_se_sirve_sin_credencial_apunta_al_documento_y_ofrece_el_esquema_Bearer()
    {
        var respuesta = await _cliente.GetAsync("/scalar/v1");
        var html = await respuesta.Content.ReadAsStringAsync();
        TestContext.Out.WriteLine($"> GET /scalar/v1 (sin token)");
        TestContext.Out.WriteLine($"< {(int)respuesta.StatusCode} {respuesta.ReasonPhrase}; {respuesta.Content.Headers.ContentType}");
        foreach (var linea in html.Split('\n').Where(l => l.Contains("openapi/v1.json") || l.Contains("Bearer") || l.Contains("<title>")))
            TestContext.Out.WriteLine($"< {linea.Trim()}");

        Assert.That(respuesta.StatusCode, Is.EqualTo(HttpStatusCode.OK));
        Assert.That(respuesta.Content.Headers.ContentType!.MediaType, Is.EqualTo("text/html"));
        Assert.That(html, Does.Contain("openapi/v1.json").And.Contain("Bearer"));
    }
}
```

El comentario de `DiferenciasSabidas` dice que «Un null también da 400», y lo midió una prueba de comprobación, escrita para esa corrida y borrada después (paso 12 de `SALIDA.md`): con token y sin base, el alta con `"superficie": null` responde 400 con dos errores para el campo, `The Superficie field is required.` y el de `AllowedValues`; con `"progresivaOrigenKm": null`, 400 con `The ProgresivaOrigenKm field is required.`.

`ApiSinBase.cs`, la API dentro del proceso de la prueba, sin abrir la base, con `WebApplicationFactory` (las pruebas de la API se enseñan en la guía 2, [U-N5.3](#u-n5-3)<!-- etapa 6 -->):

```csharp
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;

namespace Tramos.WebAPI.Tests.Contrato;

/// <summary>
/// La API dentro del proceso, sin base: el documento, la página de Scalar y los 401 no la necesitan, porque la
/// autorización corta el pedido antes de llegar al controlador. La cadena de conexión apunta a una base que no se
/// abre nunca. La API acepta los tokens de TokenDePrueba. El entorno es Development, el de la plantilla.
/// </summary>
public static class ApiSinBase
{
    public static WebApplicationFactory<Program> Crear() =>
        new WebApplicationFactory<Program>().WithWebHostBuilder(web =>
        {
            web.UseSetting("ConnectionStrings:Tramos", "Host=localhost;Database=no_se_abre");
            TokenDePrueba.Configurar(web);
        });
}
```

El proyecto de pruebas copia el contrato escrito junto a la prueba (lo usa [T-N3.2.3](#t-n3-2-3)):

```xml
<!-- El contrato escrito primero viaja con las pruebas, que lo comparan con el documento generado. -->
<ItemGroup>
  <None Include="..\..\contrato\tramos-v1.openapi.json" Link="contrato\tramos-v1.openapi.json" CopyToOutputDirectory="PreserveNewest" />
</ItemGroup>
```

**Falla provocada: la API deja de publicar el documento.** Se comenta `MapOpenApi` y se corren las pruebas del contrato (`SALIDA.md`, paso 7):

```text
$ diff /tmp/Program.cs.orig src/EJ-N3.6.Tramos.WebAPI/Program.cs
74c74
<     app.MapOpenApi().AllowAnonymous();
---
>     // app.MapOpenApi().AllowAnonymous();
[…]
  Failed El_documento_se_publica_sin_credencial_y_lista_cada_operacion_con_sus_codigos [72 ms]
  Error Message:
     Assert.That(respuesta.StatusCode, Is.EqualTo(HttpStatusCode.OK))
  Expected: OK
  But was:  Unauthorized
[…]
Failed!  - Failed:     3, Passed:     2, Skipped:     0, Total:     5, Duration: 715 ms - Tramos.WebAPI.Tests.dll (net10.0)
```

Tres de cinco en rojo, y con **401**, no 404: con la política de respaldo de [T-N3.2.2](#t-n3-2-2), una dirección que no existe también pide token. La prueba de Scalar sigue en verde: la página se sirve aunque el documento no esté.

**EJ-N3.5 (E: código existente, salida del 2026-12-09).** Demuestra la misma vigilancia en una API sin identidad. Precondiciones: un clon del laboratorio público `hdcm-dev/Lab-E2E.WebBlazor` en `1f02f402054f8b256489e875e10879852dcfc16d` (2026-11-22) y el SDK 10.0.403; el laboratorio usa sus propios paquetes (`Microsoft.AspNetCore.OpenApi` 10.0.11, `Scalar.AspNetCore` 2.17.3). Resultado esperado: dos pruebas en verde; sin `app.MapOpenApi();`, la del documento en rojo. Dónde: la prueba, [`tests/MovilidadUrbana.ApiWeb.Tests/DocumentationTests.cs`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/1f02f402054f8b256489e875e10879852dcfc16d/tests/MovilidadUrbana.ApiWeb.Tests/DocumentationTests.cs) (último cambio `946d023`); la API, `src/MovilidadUrbana.ApiWeb/Program.cs:L24` (`AddOpenApi`) y `L38` (`MapOpenApi`); la salida, `Ejemplos/01-Clean/EJ-N3.5-Prueba-De-Documentacion/SALIDA.md` (corrida del 2026-12-09, revisión `264647b`). El código no se copia: se lee en el laboratorio.

Las dos pruebas en verde (paso 1) y la falla provocada (paso 2):

```text
  Passed ElContratoOpenApiDeclaraLasRutas [984 ms]
  Passed ScalarSeSirveYApuntaAlContrato [60 ms]

Test Run Successful.
Total tests: 2
     Passed: 2
[…]
$ diff /tmp/Program.cs.orig src/MovilidadUrbana.ApiWeb/Program.cs
38c38
<     app.MapOpenApi();
---
>     // app.MapOpenApi();
[…]
  Failed ElContratoOpenApiDeclaraLasRutas [1 s]
  Error Message:
   System.Net.Http.HttpRequestException : Response status code does not indicate success: 404 (Not Found).
[…]
  Passed ScalarSeSirveYApuntaAlContrato [89 ms]

Test Run Failed.
Total tests: 2
     Passed: 1
     Failed: 1
```

Aquí la dirección que falta da **404**: el laboratorio no tiene política de respaldo. Es la diferencia con EJ-N3.6, medida en los dos.

**EJ-N3.4 (Ext pendiente; ruta y revisión: A CONSTRUIR, al publicarse).** Una captura del documento y de la página de Scalar de una API con token, todavía sin publicar en el repositorio público del laboratorio: el lector no la puede abrir, y queda SIN VERIFICAR hasta que se publique. Este tema no depende de ella: lo que mostraba (el documento, el esquema Bearer y la página de Scalar) lo cubre EJ-N3.6, medido.

#### 5. Preguntas guía

- ¿Lista el documento cada operación del tramo con sus códigos? ¿Falta alguno de los que la acción puede responder?
  *Pista:* el documento que imprimió la prueba, en la [parte 4](#t-n3-2-1), contra los `ProducesResponseType` de `TramosController.cs`; y la tercera pregunta de la parte 2.
- ¿Qué prueba falla si el documento deja de publicarse? ¿Y cuál no lo detecta?
  *Pista:* la falla provocada de EJ-N3.6 y la de EJ-N3.5, al final de la [parte 4](#t-n3-2-1), y el «Qué no es» de la cuarta pregunta de la parte 2.
- Agregaste una acción que devuelve 409 desde un `catch`: ¿qué hay que tocar para que el documento lo diga?
  *Pista:* la tercera pregunta de la [parte 2](#t-n3-2-1) y los atributos de `TramosController.cs`, en la parte 4.
- ¿Cuándo no aplica? Cuando nadie fuera del proceso llama a la API: si el panel usara el caso de uso en el mismo proceso ([T-N1.6.3](#t-n1-6-3)<!-- etapa 6 -->), no habría a quién describirle la API. Y el documento generado no alcanza como contrato cuando lo que importa es lo que la API acepta y no el tipo de C# que lo recibe ([T-N3.2.3](#t-n3-2-3)).
  *Pista:* [T-N1.6.3](#t-n1-6-3)<!-- etapa 6 --> y la tercera pregunta de [T-N3.2.3, parte 2](#t-n3-2-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El documento dice que el alta responde 201 y nada más | El alta declara 201, 400, 422 y 401, cada falla con su cuerpo |
| Sólo hay una prueba de la página de Scalar | Una prueba pide `/openapi/v1.json`, y su falla se provocó y se vio en rojo |
| Una prueba que dice en su descripción «declara las ocho rutas» y busca cuatro, como texto (la de EJ-N3.5) | Una prueba que recorre el documento y cuenta lo que comprueba |
| Una operación interna (`/capas`) aparece en el documento | Lo que no es del caso lleva `ExcludeFromDescription()` |

**Antipatrones.** Escribir el documento a mano y dejar que el código cambie por su lado; publicarlo detrás del token sin un motivo escrito (criterio de esta guía: quien llama lo necesita antes de tener uno; Microsoft documenta la opción contraria, «Limit OpenAPI document access to authorized users», en la página citada en la parte 2, y es válida cuando el documento no debe ser público); creer que Scalar es el contrato; no declarar los códigos de falla porque «se ven en el código».

**Puntos clave.**
- El documento OpenAPI describe la API en JSON para personas y programas; Scalar es una página sobre él.
- `AddOpenApi()` registra el generador y `MapOpenApi()` lo publica en `/openapi/v1.json`; en .NET 10, en formato 3.1.
- El generador ve el tipo que devuelve la acción; los demás códigos se declaran con `ProducesResponseType`.
- Una prueba que pide el documento vigila que siga publicado; la de la página no alcanza.

#### 7. Anexo

Plantilla comentada de la tabla «qué publica la API», la que el practicante arma para revisar el documento generado:

| Campo | Pregunta que lo completa |
| --- | --- |
| Operación | ¿Qué verbo y qué dirección? ¿Qué historia la pide? |
| Parámetros | ¿Qué va en la dirección y qué en la consulta, con qué tipo? |
| Cuerpo que pide | ¿Qué modelo, y qué campos son obligatorios? |
| Respuestas | ¿Qué código sale cuando va bien y cuál por cada forma de fallar, con qué cuerpo? |
| Seguridad | ¿Pide credencial? ([T-N3.2.2](#t-n3-2-2)) |
| En el documento | ¿Aparece tal cual en `/openapi/v1.json`? |

**Lista de verificación.**
- [ ] `AddOpenApi()` y `MapOpenApi()` están en `Program.cs`, y el documento se publica sin credencial.
- [ ] Cada operación del caso aparece con todos sus códigos.
- [ ] Lo que no es del caso no aparece.
- [ ] Una prueba pide el documento, y se la vio en rojo sin `MapOpenApi()`.

**Fuentes.** OpenAPI Initiative, *OpenAPI Specification v3.1.1* (2024-10-24), «What is the OpenAPI Specification?», https://spec.openapis.org/oas/v3.1.1.html#abstract, consultada el 2026-12-09. Microsoft Learn, *Generate OpenAPI documents* (ASP.NET Core 10.0), https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/aspnetcore-openapi?view=aspnetcore-10.0, consultada el 2026-12-09. nuget.org, `Microsoft.AspNetCore.OpenApi` 10.0.16 y `Scalar.AspNetCore` 3.4.4, con su URL en el `Directory.Packages.props` del repositorio de guías, consultadas el 2026-12-09. `hdcm-dev/Lab-E2E.WebBlazor` en `1f02f40`, `tests/MovilidadUrbana.ApiWeb.Tests/DocumentationTests.cs`. EJ-N3.6 y EJ-N3.5, `Ejemplos/01-Clean/`, `SALIDA.md` del 2026-12-09.

<a id="t-n3-2-2"></a>
### T-N3.2.2 Seguridad declarada

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.6 (AC, construido; ver la apertura); EJ-N3.4 (Ext pendiente: todavía no está publicado en su fuente; ver [T-N3.2.1](#t-n3-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A declarar en el documento qué operaciones piden credencial y cuáles son públicas a propósito, y a probar que lo declarado es lo que la API exige.

**Qué se necesita.** El documento de [T-N3.2.1](#t-n3-2-1). Qué es una credencial se ve en [U-N3.3](#u-n3-3); aquí alcanza con saber que la API pide un token y responde 401 si no llega.

Quien llama necesita saber, antes de intentar, si una operación le va a pedir credencial. El documento lo dice operación por operación, pero lo dice porque alguien se lo agregó: el generador no sabe cómo se identifica quien llama. Y lo que el documento dice no protege nada: protege la API. Por eso la sección termina con una prueba que llama a cada operación sin token y comprueba el 401. Le sirve a quien publica la API y a quien la revisa.

#### 2. Definición

**¿Cómo sabe quien llama, sin leer el código, que una operación pide credencial?**

**Respuesta: por el requisito de seguridad de la operación en el documento (`security`), que nombra un esquema declarado en `components.securitySchemes`.**

La especificación define el requisito así: «Lists the required security schemes to execute this operation. The name used for each property MUST correspond to a security scheme declared in the Security Schemes under the Components Object» ([OpenAPI 3.1.1, §4.8.30](https://spec.openapis.org/oas/v3.1.1.html#security-requirement-object)). En EJ-N3.6, cada operación lleva `"security": [ { "Bearer": [] } ]` y una respuesta 401. **Qué no es:** el esquema. El esquema dice *cómo* se presenta la credencial (un token Bearer, [T-N3.2.4](#t-n3-2-4)); el requisito dice *qué* operación la pide. Por eso el requisito no depende del esquema: EJ-N3.6 usa un token Bearer, y si la identidad del panel llega a la API de otra forma, como lo resuelve [U-N3.3](#u-n3-3), cambia el esquema que el requisito nombra, no la regla de qué operación pide credencial.

**¿Qué pieza agrega al documento lo que el generador no sabe solo?**

**Respuesta: un transformer, una clase que recibe el documento, una operación o un esquema mientras se genera y lo modifica.**

«Operation transformers apply to each individual operation»; «Document transformers have access to the entire OpenAPI document» ([Microsoft Learn, *Customize OpenAPI documents*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/customize-openapi?view=aspnetcore-10.0), vista 10.0). EJ-N3.6 usa uno de operación para el requisito y el 401, y uno de documento para el esquema ([T-N3.2.4](#t-n3-2-4)). **Qué no es:** un atributo en el controlador. El transformer aplica una regla a todas las operaciones a la vez; el atributo dice algo de una acción.

**¿Qué queda público a propósito, y cómo se marca?**

**Respuesta: lo que quien llama necesita antes de tener credencial (el documento y la página de Scalar) se marca con `AllowAnonymous`, y el transformer no le pone requisito.**

Resuelve que la regla «todo pide credencial» tenga excepciones explícitas y visibles en el código. **Qué no es:** una operación que alguien se olvidó de proteger. Con la política de respaldo, lo que no se marca queda protegido; lo público es lo que se marcó.

**¿Cómo se sabe que lo que el documento declara es lo que la API exige?**

**Respuesta: con una prueba que recorre las operaciones del documento y llama a cada una sin credencial: toda la que declara seguridad tiene que responder 401.**

Resuelve el punto débil de esta sección: el documento y la API son dos piezas. En EJ-N3.6, la exigencia es la política de respaldo de `Program.cs`, y la declaración es el transformer; los dos siguen la misma regla, pero si se quita una, la otra sigue. La falla provocada lo mide (parte 4). **Qué no es:** leer el documento. Un documento que declara 401 en todas partes pasa cualquier revisión a ojo aunque la API no pida nada.

```mermaid
flowchart LR
  R["Regla: todo pide credencial,<br/>salvo lo marcado AllowAnonymous"]
  R --> P["Política de respaldo<br/>(Program.cs)"]
  R --> T["Transformer de operación<br/>(SeguridadDeCadaOperacion)"]
  P --> X["Lo que la API exige:<br/>401 sin token"]
  T --> D["Lo que el documento declara:<br/>security Bearer y 401"]
  X --> Q{"Prueba: ¿cada operación<br/>que declara, responde 401?"}
  D --> Q
```

Términos de apoyo: requisito de seguridad, esquema de seguridad, transformer, política de respaldo.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las tres operaciones del tramo declaran que piden token, y la prueba lo comprueba: es la columna «Sin identificar → 401» de la matriz del caso (`Caso-De-Estudio.md` §6) | C3: en I2, sobre el tramo |
| E2 | El bacheo, igual: el contrato escrito ya declara su seguridad ([T-N3.2.3](#t-n3-2-3)) | Ninguno |
| E3, E6 · No aplica | QGIS entra a la base con su propia cuenta, no por la API (E3); la revisión en oficina no tiene API propia en esta guía (E6) | — |
| E4 | En otra computadora la regla es la misma; la clave del token llega por configuración, nunca del repositorio ([U-N3.5](#u-n3-5)) | — |
| E5 | La app de la cuadrilla ve en el documento qué operaciones le van a pedir credencial ([T-N13.6.5](#t-n13-6-5)<!-- etapa 6 -->, guía 7) | C2 |
| E7 | La matriz nivel × operación se vuelve una línea por operación en el documento | C1: ver abajo |

En C1, con B la seguridad del documento sale del transformer; con C la escribe primero la spec, y la comparación de [T-N3.2.3](#t-n3-2-3) la controla igual que el resto.

#### 4. Ejemplos concretos

**EJ-N3.6 (ver la apertura).** Lo que usa este tema: el transformer de operación, la política de respaldo de `Program.cs` (mostrado en [T-N3.2.1](#t-n3-2-1)) y la prueba `Cada_operacion_que_declara_seguridad_responde_401_sin_token` (en `DocumentoOpenApiTests.cs`, mostrado en [T-N3.2.1](#t-n3-2-1)).

`OpenApi/SeguridadDeCadaOperacion.cs`, completo:

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.OpenApi;
using Microsoft.OpenApi;

namespace Tramos.WebAPI.OpenApi;

/// <summary>
/// Transformer de operación: en cada operación que pide credencial, agrega el requisito «Bearer» y la respuesta 401.
/// Sigue la misma regla que la API: todo pide credencial (la política de respaldo de Program.cs) salvo lo marcado
/// con AllowAnonymous. Así el documento dice, operación por operación, lo mismo que la API exige.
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
            [new OpenApiSecuritySchemeReference(EsquemaBearer.Nombre, context.Document)] = [],
        });

        operation.Responses ??= new OpenApiResponses();
        operation.Responses.TryAdd("401", new OpenApiResponse { Description = "Sin identificar: falta el token o no es válido." });
        return Task.CompletedTask;
    }
}
```

Se registra en `Program.cs`, dentro de `AddOpenApi`: `opciones.AddOperationTransformer<SeguridadDeCadaOperacion>();`. Lo que deja en el documento generado, para el alta (`SALIDA.md`, paso 3, fragmento):

```json
          "401": {
            "description": "Sin identificar: falta el token o no es válido."
          }
        },
        "security": [
          {
            "Bearer": []
          }
        ]
      },
```

Lo exigido, en la API: tres pedidos sin token, como los imprime la prueba (`SALIDA.md`, paso 5). La prueba arma la dirección igual para las dos operaciones de `/api/tramos`, por eso el `POST` lleva también `?ruta=RN9999`:

```text
> POST /api/tramos?ruta=RN9999 (sin token; declara seguridad: sí)
< 401 Unauthorized; WWW-Authenticate: Bearer
> GET /api/tramos?ruta=RN9999 (sin token; declara seguridad: sí)
< 401 Unauthorized; WWW-Authenticate: Bearer
> GET /api/tramos/46d11540-4fba-4eda-ac5d-e7bacb2982d4 (sin token; declara seguridad: sí)
< 401 Unauthorized; WWW-Authenticate: Bearer
```

Con cuerpo, el 401 del alta llega así (misma corrida):

```text
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 401 Unauthorized
< WWW-Authenticate: Bearer
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-003348b1d68ddbdab9226cb19bf00cbb-21c538e80974647c-00"}
```

El 401 trae un `ProblemDetails` en el cuerpo, y el documento lo declara «sin cuerpo». La comparación de [T-N3.2.3](#t-n3-2-3) no lo ve, porque los dos documentos dicen lo mismo: es una diferencia entre el documento y la API, no entre el documento y el contrato. Queda anotada.

**Falla provocada: el documento declara seguridad y la API no la exige.** Se quita la política de respaldo (`SALIDA.md`, paso 9):

```text
$ diff /tmp/Program.cs.orig src/EJ-N3.6.Tramos.WebAPI/Program.cs
59c59
<     opciones.FallbackPolicy = new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build());
---
>     { });
[…]
> POST /api/tramos?ruta=RN9999 (sin token; declara seguridad: sí)
< 400 Bad Request; WWW-Authenticate: 
[…]
  Expected: Unauthorized
  But was:  BadRequest
```

El documento sigue diciendo `Bearer` y 401, pero el alta sin token responde **400**: el pedido llegó hasta la validación del controlador. Sólo la prueba que llama lo detecta.

#### 5. Preguntas guía

- ¿Qué operaciones del tramo declaran seguridad y cuáles no? ¿Coincide con lo que la API exige?
  *Pista:* lo que el transformer deja en el documento y los tres pedidos sin token, en la [parte 4](#t-n3-2-2); y la fila E1 de la parte 3.
- Si agregás una acción con `[AllowAnonymous]`, ¿qué cambia en el documento y qué en la API? ¿Hace falta tocar el transformer?
  *Pista:* la tercera pregunta de la [parte 2](#t-n3-2-2) y `SeguridadDeCadaOperacion.cs`, en la parte 4.
- ¿Qué prueba se pone en rojo si alguien borra la política de respaldo? ¿Y si borra el transformer?
  *Pista:* la falla provocada de la [parte 4](#t-n3-2-2) y la cuarta pregunta de la parte 2. Quitar el transformer no está corrido: se responde con la corrida de EJ-N3.6 sin `AddOperationTransformer`.
- ¿Cuándo no aplica? Cuando la API no pide credencial a nadie, como la del laboratorio de EJ-N3.5: no hay nada que declarar. ¿Qué queda público a propósito y cómo se marca? Aquí, el documento y Scalar, con `AllowAnonymous`.
  *Pista:* EJ-N3.5, en [T-N3.2.1, parte 4](#t-n3-2-1), y la tercera pregunta de la [parte 2](#t-n3-2-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `[Authorize]` en cada controlador y una lista a mano de operaciones seguras en el documento | Una regla (política de respaldo) y un transformer que la sigue |
| El documento declara 401 y nadie lo probó | Una prueba recorre el documento y llama sin token; su falla se vio en rojo |
| El documento publicado detrás del token sin un motivo escrito | El documento y su página, públicos a propósito y marcados (criterio de esta guía; Microsoft documenta también limitar el documento a usuarios autorizados, [T-N3.2.1](#t-n3-2-1), parte 6) |

**Antipatrones.** Tomar el documento como prueba de seguridad; declarar la seguridad en el documento y no en la API; marcar `AllowAnonymous` para «probar rápido» y dejarlo.

**Puntos clave.**
- El requisito de seguridad dice qué operación pide credencial; el esquema dice cómo se presenta.
- El generador no sabe cómo se identifica quien llama: lo agrega un transformer.
- Lo público se marca con `AllowAnonymous`; lo demás, protegido por omisión.
- Lo declarado y lo exigido son dos piezas: una prueba que llama sin token las ata.

#### 7. Anexo

Plantilla comentada de la tabla «declarado y exigido», una fila por operación:

| Campo | Pregunta que lo completa |
| --- | --- |
| Operación | ¿Qué verbo y qué dirección? |
| Declara seguridad | ¿El documento le pone requisito y 401? |
| Pública a propósito | ¿Lleva `AllowAnonymous`? ¿Por qué la necesita quien llama sin credencial? |
| Exige | ¿Qué responde la API sin token? |
| Fila de la matriz | ¿Qué fila de `Caso-De-Estudio.md` §6 la pide? (los niveles, en [U-N3.4](#u-n3-4)) |

**Lista de verificación.**
- [ ] Toda operación del caso declara seguridad, salvo las marcadas.
- [ ] Lo marcado `AllowAnonymous` tiene un motivo escrito.
- [ ] Una prueba llama sin token a cada operación que declara seguridad y espera 401.
- [ ] Se vio en rojo esa prueba al quitar la política.

**Fuentes.** OpenAPI Initiative, *OpenAPI Specification v3.1.1*, §4.8.30 «Security Requirement Object». Microsoft Learn, *Customize OpenAPI documents* (ASP.NET Core 10.0), https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/customize-openapi?view=aspnetcore-10.0, consultada el 2026-12-09. EJ-N3.6, `Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/SALIDA.md`, pasos 3, 5 y 9.

<a id="t-n3-2-3"></a>
### T-N3.2.3 El contrato en B y en C

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.6 (AC, construido; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir qué nace primero, el código o el contrato; a escribir el contrato antes del código cuando el método es SDD; y a compararlo automáticamente con el documento generado para ver qué falta y qué dice distinto.

**Qué se necesita.** El documento generado de [T-N3.2.1](#t-n3-2-1) y su seguridad ([T-N3.2.2](#t-n3-2-2)). Qué es una spec se ve en la guía 5, [U-N8.2](#u-n8-2)<!-- etapa 6 -->; aquí alcanza con saber que es un documento escrito antes del código.

Con el desarrollo tradicional (B), el contrato es lo que el código publica: se escribe el controlador y se genera el documento. Con SDD (C), el contrato forma parte de la spec y se escribe antes; el código tiene que alcanzarlo. En los dos casos el formato es el mismo, y lo que cambia es quién manda cuando dicen cosas distintas. La sección compara los dos documentos con una prueba que mira lo que quien llama necesita saber, y muestra un caso en que el documento generado no alcanza como contrato.

#### 2. Definición

**¿Qué nace primero, el código o el contrato?**

**Respuesta: depende del método: en B nace el código y el documento se genera de él; en C nace el contrato, escrito en la spec, y el código se construye para cumplirlo.**

Resuelve quién tiene razón cuando difieren. En B, el documento describe el código: si difieren, el documento está desactualizado. En C, el contrato es lo pedido: si difieren, el código está incompleto o la spec está mal, y se decide cuál ([U-N8.4](#u-n8-4)<!-- etapa 6 -->, guía 5). **Qué no es:** una diferencia de herramienta. Los dos son documentos OpenAPI y se leen igual; lo que cambia es el orden y quién manda.

**¿Cómo se ve, sin leer los dos JSON a mano, en qué difieren el contrato y el código?**

**Respuesta: comparando su firma: una línea por cada cosa que quien llama necesita saber (operación, seguridad, parámetro, cuerpo, código con su cuerpo, campo con su tipo JSON y esquema de seguridad) y restando una lista de la otra.**

Resuelve que la comparación no dependa del orden, de las descripciones ni del formato, que cambian sin cambiar lo que quien llama necesita. La firma de EJ-N3.6 compara nombres y tipos JSON. **Qué no es:** comparar el texto de los dos archivos. El título del generado (`Tramos.WebAPI | v1`) y el del contrato (`Tramos — API`) difieren, y a quien llama no le importa. Tampoco es una prueba de la API: compara dos documentos, no llama a nada.

**¿Cuándo el documento generado no alcanza como contrato?**

**Respuesta: cuando describe el tipo de C# que recibe el dato y no lo que la API acepta, o cuando calla algo que la API hace.**

EJ-N3.6 lo midió en tres casos (parte 4): el Request usa `string?` y `decimal?` para que `[Required]` responda 400 si falta el dato, y el generado declara esos campos como «admite null», aunque la API no los acepta vacíos (un null explícito da 400: medido con `superficie` y `progresivaOrigenKm`, paso 12 de `SALIDA.md`); el cuerpo del 401 es un `ProblemDetails` que el generado no declara; y la superficie, que sólo admite valores del catálogo, sale sin la lista de valores (`enum`). **Qué no es:** un error que siempre hay que corregir en el código. A veces se ajusta el código (los números, parte 4) y a veces el contrato escrito queda como la descripción correcta y la diferencia se anota.

```mermaid
flowchart TB
  subgraph B["B · desarrollo tradicional"]
    B1["Historia y tarea"] --> B2["Controlador"] --> B3["Documento generado"]
    B3 --> B4["Se lee y se publica"]
  end
  subgraph C["C · SDD"]
    C1["Spec con el contrato"] --> C2["Controlador"] --> C3["Documento generado"]
    C1 --> C4{"Comparación<br/>de firmas"}
    C3 --> C4
    C4 -->|"falta código"| C2
    C4 -->|"la spec está mal"| C1
  end
```

Términos de apoyo: contrato, spec, firma de un documento.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El contrato del tramo, escrito desde HC-2 y HC-3, y comparado con el generado | C1: el mismo contrato con B y con C; cambia el orden |
| E2 | El contrato del bacheo (HC-5) existe antes que su código: la comparación lo lista como pendiente | Ninguno |
| E3, E5, E6 · No aplica | El técnico (E3) no usa la API; la app de la cuadrilla (E5) y la revisión en oficina (E6) no tienen contrato propio en esta guía | — |
| E4 | El contrato viaja con el repositorio y la comparación corre sin base: sirve en cualquier computadora | — |
| E7 | Al partir las historias en tareas, con C el contrato es una de las primeras: lo que publica la API queda fijado antes de escribirla | C1: ver abajo |

En C1, B: el documento sale del código y no hay contrato previo que comparar; se lee el generado y se revisa contra las historias. C: el contrato es parte de la spec y la comparación es una compuerta; la guía 5 la usa al verificar contra la spec ([T-N8.4.1](#t-n8-4-1)<!-- etapa 6 -->, donde el contrato OpenAPI en el pipeline es opcional).

#### 4. Ejemplos concretos

**EJ-N3.6 (ver la apertura).** Lo que usa este tema: el contrato escrito primero, la firma y la prueba de comparación (`El_documento_generado_coincide_con_el_contrato_escrito_primero_salvo_lo_que_no_tiene_codigo`, en `DocumentoOpenApiTests.cs`, mostrado en [T-N3.2.1](#t-n3-2-1)). Sigue la línea C: el contrato se escribió desde las historias HC-2, HC-3 y HC-5, el diccionario v1 y la matriz nivel × operación del caso.

`contrato/tramos-v1.openapi.json`, completo. Lo escribe el lector a mano, antes del código:

```json
{
  "openapi": "3.1.1",
  "info": {
    "title": "Tramos — API",
    "version": "1.0.0",
    "description": "El contrato del tramo y del bacheo, escrito antes del código (desarrollo con SDD). Sale de las historias HC-2, HC-3 y HC-5 del caso de estudio, del diccionario de datos v1 y de la matriz nivel × operación. Toda operación pide un token Bearer; sin él, 401. El 403 es el nivel sin permiso (nivel 1 en un alta)."
  },
  "paths": {
    "/api/tramos": {
      "get": {
        "summary": "Los tramos de una ruta (HC-3)",
        "parameters": [
          { "name": "ruta", "in": "query", "required": true, "schema": { "type": "string" } }
        ],
        "responses": {
          "200": {
            "description": "Los tramos de la ruta, por progresiva de origen; [] si no tiene.",
            "content": { "application/json": { "schema": { "type": "array", "items": { "$ref": "#/components/schemas/TramoResponse" } } } }
          },
          "400": {
            "description": "Falta la ruta.",
            "content": { "application/problem+json": { "schema": { "$ref": "#/components/schemas/ValidationProblemDetails" } } }
          },
          "401": { "description": "Sin identificar." }
        },
        "security": [ { "Bearer": [] } ]
      },
      "post": {
        "summary": "El alta de un tramo con su superficie (HC-2)",
        "requestBody": {
          "required": true,
          "content": { "application/json": { "schema": { "$ref": "#/components/schemas/AltaDeTramoRequest" } } }
        },
        "responses": {
          "201": { "description": "Registrado; Location apunta a la consulta del tramo." },
          "400": {
            "description": "La forma del pedido: falta un dato o la superficie no es del catálogo.",
            "content": { "application/problem+json": { "schema": { "$ref": "#/components/schemas/ValidationProblemDetails" } } }
          },
          "401": { "description": "Sin identificar." },
          "403": { "description": "Identificado, sin permiso: el nivel 1 no da altas." },
          "422": {
            "description": "Una regla del alta: código repetido o sin formato, ruta que no existe, progresivas fuera del diccionario.",
            "content": { "application/problem+json": { "schema": { "$ref": "#/components/schemas/ProblemDetails" } } }
          }
        },
        "security": [ { "Bearer": [] } ]
      }
    },
    "/api/tramos/{id}": {
      "get": {
        "summary": "Un tramo (HC-3)",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "string", "format": "uuid" } }
        ],
        "responses": {
          "200": {
            "description": "El tramo.",
            "content": { "application/json": { "schema": { "$ref": "#/components/schemas/TramoResponse" } } }
          },
          "401": { "description": "Sin identificar." },
          "404": {
            "description": "No hay un tramo con ese identificador.",
            "content": { "application/problem+json": { "schema": { "$ref": "#/components/schemas/ProblemDetails" } } }
          }
        },
        "security": [ { "Bearer": [] } ]
      }
    },
    "/api/tramos/{tramoId}/bacheos": {
      "post": {
        "summary": "El alta de un bacheo sobre un tramo (HC-5)",
        "parameters": [
          { "name": "tramoId", "in": "path", "required": true, "schema": { "type": "string", "format": "uuid" } }
        ],
        "requestBody": {
          "required": true,
          "content": { "application/json": { "schema": { "$ref": "#/components/schemas/AltaDeBacheoRequest" } } }
        },
        "responses": {
          "201": { "description": "Registrado como detectado; Location apunta a la consulta del bacheo." },
          "400": {
            "description": "La forma del pedido: falta un dato.",
            "content": { "application/problem+json": { "schema": { "$ref": "#/components/schemas/ValidationProblemDetails" } } }
          },
          "401": { "description": "Sin identificar." },
          "403": { "description": "Identificado, sin permiso: el nivel 1 no da altas." },
          "404": {
            "description": "No hay un tramo con ese identificador.",
            "content": { "application/problem+json": { "schema": { "$ref": "#/components/schemas/ProblemDetails" } } }
          },
          "422": {
            "description": "Una regla del alta: la progresiva fuera del tramo o el área de cero o negativa.",
            "content": { "application/problem+json": { "schema": { "$ref": "#/components/schemas/ProblemDetails" } } }
          }
        },
        "security": [ { "Bearer": [] } ]
      }
    },
    "/api/bacheos/{id}": {
      "get": {
        "summary": "Un bacheo (matriz: consultar un bacheo)",
        "parameters": [
          { "name": "id", "in": "path", "required": true, "schema": { "type": "string", "format": "uuid" } }
        ],
        "responses": {
          "200": {
            "description": "El bacheo.",
            "content": { "application/json": { "schema": { "$ref": "#/components/schemas/BacheoResponse" } } }
          },
          "401": { "description": "Sin identificar." },
          "404": {
            "description": "No hay un bacheo con ese identificador.",
            "content": { "application/problem+json": { "schema": { "$ref": "#/components/schemas/ProblemDetails" } } }
          }
        },
        "security": [ { "Bearer": [] } ]
      }
    }
  },
  "components": {
    "schemas": {
      "AltaDeTramoRequest": {
        "type": "object",
        "required": [ "superficie", "progresivaOrigenKm", "progresivaDestinoKm" ],
        "properties": {
          "codigo": { "type": [ "null", "string" ] },
          "superficie": { "type": "string", "enum": [ "Pavimentada", "NoPavimentada" ] },
          "progresivaOrigenKm": { "type": "number" },
          "progresivaDestinoKm": { "type": "number" }
        }
      },
      "TramoResponse": {
        "type": "object",
        "properties": {
          "id": { "type": "string", "format": "uuid" },
          "codigo": { "type": [ "null", "string" ] },
          "superficie": { "type": "string" },
          "progresivaOrigenKm": { "type": "number" },
          "progresivaDestinoKm": { "type": "number" }
        }
      },
      "AltaDeBacheoRequest": {
        "type": "object",
        "required": [ "progresivaKm", "areaM2" ],
        "properties": {
          "progresivaKm": { "type": "number" },
          "areaM2": { "type": "number" }
        }
      },
      "BacheoResponse": {
        "type": "object",
        "properties": {
          "id": { "type": "string", "format": "uuid" },
          "tramoId": { "type": "string", "format": "uuid" },
          "progresivaKm": { "type": "number" },
          "areaM2": { "type": "number" },
          "estado": { "type": "string", "enum": [ "Detectado", "Reparado" ] }
        }
      },
      "ProblemDetails": { "type": "object" },
      "ValidationProblemDetails": { "type": "object" }
    },
    "securitySchemes": {
      "Bearer": {
        "type": "http",
        "scheme": "bearer",
        "bearerFormat": "JWT",
        "description": "El token de acceso, sin la palabra «Bearer» delante."
      }
    }
  }
}
```

Dos decisiones de este ejemplo, que el caso no fija (criterio de este ejemplo): las direcciones del bacheo (`POST /api/tramos/{tramoId}/bacheos` y `GET /api/bacheos/{id}`) y el 404 cuando el tramo no existe; HC-5 sólo dice que el sistema rechaza el alta. El contrato no cubre HC-4 ni HC-6. El 403 del alta es la fila «nivel 1 → 403» de la matriz (`Caso-De-Estudio.md` §6), que llega con [U-N3.4](#u-n3-4).

`Contrato/Firma.cs`, completo:

```csharp
using System.Text.Json;

namespace Tramos.WebAPI.Tests.Contrato;

/// <summary>
/// La firma de un documento OpenAPI: una línea por cada cosa que quien llama necesita saber. Cada operación (verbo y
/// ruta), su seguridad, sus parámetros, el cuerpo que pide, cada código que responde con su cuerpo, cada campo de
/// los modelos del caso con su tipo JSON, y el esquema de seguridad. Dos documentos con la misma firma dicen lo
/// mismo a quien llama, aunque difieran en descripciones, orden o formato.
/// Los cuerpos de error (ProblemDetails) se comparan por nombre, no por campo: son de la plataforma, no del caso.
/// </summary>
public static class Firma
{
    private static readonly HashSet<string> DeLaPlataforma =
        ["ProblemDetails", "ValidationProblemDetails", "HttpValidationProblemDetails"];

    public static SortedSet<string> De(JsonElement documento)
    {
        var lineas = new SortedSet<string>(StringComparer.Ordinal);
        var esquemas = documento.GetProperty("components").GetProperty("schemas");
        var delCaso = new SortedSet<string>(StringComparer.Ordinal);
        var global = documento.TryGetProperty("security", out var s) ? Requisitos(s) : [];

        foreach (var ruta in documento.GetProperty("paths").EnumerateObject())
        foreach (var verbo in ruta.Value.EnumerateObject())
        {
            if (verbo.Name is not ("get" or "post" or "put" or "patch" or "delete")) continue;
            var op = $"{verbo.Name.ToUpperInvariant()} {ruta.Name}";
            var o = verbo.Value;
            lineas.Add(op);

            foreach (var r in o.TryGetProperty("security", out var so) ? Requisitos(so) : global)
                lineas.Add($"{op} · seguridad {r}");

            if (o.TryGetProperty("parameters", out var ps))
                foreach (var p in ps.EnumerateArray())
                    lineas.Add($"{op} · parámetro {p.GetProperty("name").GetString()} en {p.GetProperty("in").GetString()}: {Tipo(p.GetProperty("schema"), delCaso)}");

            if (o.TryGetProperty("requestBody", out var pedido))
                lineas.Add($"{op} · pedido: {Cuerpo(pedido, delCaso)}");

            foreach (var respuesta in o.GetProperty("responses").EnumerateObject())
                lineas.Add($"{op} · {respuesta.Name}: {Cuerpo(respuesta.Value, delCaso)}");
        }

        foreach (var nombre in delCaso)
        foreach (var campo in esquemas.GetProperty(nombre).GetProperty("properties").EnumerateObject())
            lineas.Add($"{nombre}.{campo.Name}: {Tipo(campo.Value, null)}");

        foreach (var esquema in documento.GetProperty("components").GetProperty("securitySchemes").EnumerateObject())
            lineas.Add($"esquema de seguridad {esquema.Name}: {esquema.Value.GetProperty("type").GetString()} {esquema.Value.GetProperty("scheme").GetString()}");

        return lineas;
    }

    private static IEnumerable<string> Requisitos(JsonElement seguridad) =>
        seguridad.EnumerateArray().SelectMany(r => r.EnumerateObject().Select(e => e.Name)).ToList();

    // El cuerpo de un pedido o de una respuesta: el esquema de su JSON, o «sin cuerpo».
    private static string Cuerpo(JsonElement elemento, ISet<string> delCaso)
    {
        if (!elemento.TryGetProperty("content", out var contenido)) return "sin cuerpo";
        foreach (var tipo in new[] { "application/json", "application/problem+json" })
            if (contenido.TryGetProperty(tipo, out var c) && c.TryGetProperty("schema", out var esquema))
                return Tipo(esquema, delCaso);
        return "sin cuerpo JSON";
    }

    // El tipo JSON: el nombre del modelo si es una referencia, array<…>, o el «type» (con null si admite null).
    private static string Tipo(JsonElement esquema, ISet<string>? delCaso)
    {
        if (esquema.TryGetProperty("$ref", out var referencia))
        {
            var nombre = referencia.GetString()!.Split('/')[^1];
            if (!DeLaPlataforma.Contains(nombre)) delCaso?.Add(nombre);
            return nombre;
        }
        if (!esquema.TryGetProperty("type", out var tipo)) return "sin tipo";
        if (tipo.ValueKind == JsonValueKind.Array)
            return string.Join("|", tipo.EnumerateArray().Select(t => t.GetString()).Order(StringComparer.Ordinal));
        return tipo.GetString() == "array" ? $"array<{Tipo(esquema.GetProperty("items"), delCaso)}>" : tipo.GetString()!;
    }
}
```

La prueba toma la firma de los dos documentos y exige que las diferencias sean exactamente las sabidas: lo que todavía no tiene código (`PendienteDeCodigo`) y lo que el generado describe distinto (`DiferenciasSabidas`). Cuando el código sume el bacheo, esas líneas salen de la lista; si cambia otra cosa, la prueba la marca. Resultado (`SALIDA.md`, paso 4):

```text
Firma del contrato escrito: 53 líneas; del documento generado: 29; en las dos: 26.

En las dos:
  = AltaDeTramoRequest.codigo: null|string
  = GET /api/tramos
  = GET /api/tramos · 200: array<TramoResponse>
  = GET /api/tramos · 400: ValidationProblemDetails
  = GET /api/tramos · 401: sin cuerpo
  = GET /api/tramos · parámetro ruta en query: string
  = GET /api/tramos · seguridad Bearer
  = GET /api/tramos/{id}
  = GET /api/tramos/{id} · 200: TramoResponse
  = GET /api/tramos/{id} · 401: sin cuerpo
  = GET /api/tramos/{id} · 404: ProblemDetails
  = GET /api/tramos/{id} · parámetro id en path: string
  = GET /api/tramos/{id} · seguridad Bearer
  = POST /api/tramos
  = POST /api/tramos · 201: sin cuerpo
  = POST /api/tramos · 400: ValidationProblemDetails
  = POST /api/tramos · 401: sin cuerpo
  = POST /api/tramos · 422: ProblemDetails
  = POST /api/tramos · pedido: AltaDeTramoRequest
  = POST /api/tramos · seguridad Bearer
  = TramoResponse.codigo: null|string
  = TramoResponse.id: string
  = TramoResponse.progresivaDestinoKm: number
  = TramoResponse.progresivaOrigenKm: number
  = TramoResponse.superficie: string
  = esquema de seguridad Bearer: http bearer
Sólo en el contrato escrito (27):
  - AltaDeBacheoRequest.areaM2: number
  - AltaDeBacheoRequest.progresivaKm: number
  - AltaDeTramoRequest.progresivaDestinoKm: number
  - AltaDeTramoRequest.progresivaOrigenKm: number
  - AltaDeTramoRequest.superficie: string
  - BacheoResponse.areaM2: number
  - BacheoResponse.estado: string
  - BacheoResponse.id: string
  - BacheoResponse.progresivaKm: number
  - BacheoResponse.tramoId: string
  - GET /api/bacheos/{id}
  - GET /api/bacheos/{id} · 200: BacheoResponse
  - GET /api/bacheos/{id} · 401: sin cuerpo
  - GET /api/bacheos/{id} · 404: ProblemDetails
  - GET /api/bacheos/{id} · parámetro id en path: string
  - GET /api/bacheos/{id} · seguridad Bearer
  - POST /api/tramos · 403: sin cuerpo
  - POST /api/tramos/{tramoId}/bacheos
  - POST /api/tramos/{tramoId}/bacheos · 201: sin cuerpo
  - POST /api/tramos/{tramoId}/bacheos · 400: ValidationProblemDetails
  - POST /api/tramos/{tramoId}/bacheos · 401: sin cuerpo
  - POST /api/tramos/{tramoId}/bacheos · 403: sin cuerpo
  - POST /api/tramos/{tramoId}/bacheos · 404: ProblemDetails
  - POST /api/tramos/{tramoId}/bacheos · 422: ProblemDetails
  - POST /api/tramos/{tramoId}/bacheos · parámetro tramoId en path: string
  - POST /api/tramos/{tramoId}/bacheos · pedido: AltaDeBacheoRequest
  - POST /api/tramos/{tramoId}/bacheos · seguridad Bearer
Sólo en el documento generado (3):
  + AltaDeTramoRequest.progresivaDestinoKm: null|number
  + AltaDeTramoRequest.progresivaOrigenKm: null|number
  + AltaDeTramoRequest.superficie: null|string
```

Cómo se lee: 26 líneas coinciden. Sólo en el contrato, 27: el bacheo entero (23), el 403 del alta y los tres datos obligatorios del alta con su tipo sin null. Sólo en el generado, 3: esos mismos tres datos, con null. El campo `codigo` del alta es `null|string` en los dos, y la firma no ve más: el contrato no lo pone entre los obligatorios y acepta que falte, porque el caso de uso lo exige y responde 422 ([T-N3.1.3](#t-n3-1-3)); el generado sí lo pone (ver «Lo que la firma no ve»).

**Los números: el contrato mandó y cambió el código.** Por omisión, ASP.NET Core también acepta un número escrito como texto (`"12.5"`), y el generador lo declara así. Lo dice Microsoft: «In ASP.NET Core Web API apps, the default value of this property is `JsonNumberHandling.AllowReadingFromString`», y con ese valor un `decimal` sale como `[number,string]`, con un `pattern`; con `JsonNumberHandling.Strict`, como `number` ([Microsoft Learn, *Include OpenAPI metadata*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/include-metadata?view=aspnetcore-10.0), «Numeric types», vista 10.0). El contrato dice `number`, así que el código se ajustó: `JsonNumberHandling.Strict` en `Program.cs` ([T-N3.2.1](#t-n3-2-1)), en los dos lugares, lo que la API acepta y lo que el generador declara. Con eso, el generado dice `number` (paso 3). Que la API ahora rechace `"12.5"` no se probó con un pedido: SIN VERIFICAR.

**Lo que la firma no ve.** El cuerpo del 401 ([T-N3.2.2](#t-n3-2-2)); las descripciones; el `required` y el `enum`. Y en el `required` hay una diferencia real que la comparación esconde: el generado pone `codigo` entre los obligatorios y el contrato no. La causa la da Microsoft: en una clase o un record con un solo constructor público, «any property with the same type and name (case-insensitive match) as a parameter to the constructor is required in the corresponding schema» (*Include OpenAPI metadata*, «required», misma página). Así, dos documentos con la misma firma no siempre dicen lo mismo a quien llama, aunque el comentario de `Firma` lo prometa. Una variante de la firma que suma el `required` de cada modelo lo mide (paso 13 de `SALIDA.md`; la variante no queda en el ejemplo): la comparación queda en rojo, con seis líneas sólo en el generado, `AltaDeTramoRequest.codigo: obligatorio` y los cinco campos de `TramoResponse` (el contrato no marca obligatorio ningún campo de la respuesta), y dos sólo en el contrato, las del bacheo, que todavía no tiene código. Los otros tres obligatorios del alta coinciden. Sumar el `required` al ejemplo obliga a decidir esas seis diferencias: anotarlas como sabidas o cambiar el contrato. Se ve en el documento generado completo (paso 3): el esquema del pedido lista los cuatro campos como obligatorios, pero los tipos admiten null, y la superficie no trae `enum`:

```json
      "AltaDeTramoRequest": {
        "required": [
          "codigo",
          "superficie",
          "progresivaOrigenKm",
          "progresivaDestinoKm"
        ],
        "type": "object",
        "properties": {
          "codigo": {
            "type": [
              "null",
              "string"
            ]
          },
          "superficie": {
            "type": [
              "null",
              "string"
            ]
          },
          "progresivaOrigenKm": {
            "type": [
              "null",
              "number"
            ],
            "format": "double"
          },
          "progresivaDestinoKm": {
            "type": [
              "null",
              "number"
            ],
            "format": "double"
          }
        }
      },
```

**Falla provocada: el código cambia y el contrato no.** Se renombra un campo del Response (`SALIDA.md`, paso 8):

```text
$ diff /tmp/TramoResponse.cs.orig src/EJ-N3.6.Tramos.Contracts/TramoResponse.cs
16c16
<     decimal ProgresivaOrigenKm,
---
>     decimal OrigenKm,
[…]
  - TramoResponse.progresivaOrigenKm: number
Sólo en el documento generado (4):
  + AltaDeTramoRequest.progresivaDestinoKm: null|number
  + AltaDeTramoRequest.progresivaOrigenKm: null|number
  + AltaDeTramoRequest.superficie: null|string
  + TramoResponse.origenKm: number
[…]
  Extra (1): < "TramoResponse.origenKm: number" >
[…]
  Extra (1): < "TramoResponse.progresivaOrigenKm: number" >
```

La comparación nombra el campo de los dos lados: quien consume la API habría recibido `origenKm` donde el contrato prometía `progresivaOrigenKm`. Con B, ese cambio habría pasado sin aviso: el documento se habría generado con el nombre nuevo.

#### 5. Preguntas guía

- En tu proyecto, ¿qué nace primero? ¿Quién decide cuando el código y el contrato difieren?
  *Pista:* la primera pregunta de la [parte 2](#t-n3-2-3) y el párrafo de C1 de la parte 3.
- ¿Qué se rompe si el código cambia y el contrato no? ¿Qué prueba lo dice, y con qué líneas?
  *Pista:* la falla provocada del final de la [parte 4](#t-n3-2-3), con la salida de la comparación.
- En B, ¿de dónde se genera el documento, y contra qué se revisa?
  *Pista:* la primera pregunta de la [parte 2](#t-n3-2-3) y el párrafo de C1 de la parte 3.
- El generado dice «admite null». Si la API rechaza el null con 400 (medido en EJ-N3.6, paso 12 de `SALIDA.md`), ¿qué describís en el contrato, y por qué?
  *Pista:* la tercera pregunta de la [parte 2](#t-n3-2-3) y su «Qué no es»; la medición, en el párrafo sobre `DiferenciasSabidas`, [T-N3.2.1, parte 4](#t-n3-2-1).
- ¿Cuándo no aplica? En B no hay spec previa: comparar spec y generado no aplica, y el control es leer el generado contra las historias. Tampoco aplica comparar descripciones o ejemplos: la firma mira lo que cambia la llamada.
  *Pista:* el párrafo de C1 de la [parte 3](#t-n3-2-3) y la segunda pregunta de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Comparar los dos JSON como texto, y fallar por el título o el orden | Comparar la firma: nombres y tipos JSON de lo que quien llama necesita |
| Una lista de diferencias aceptadas que nadie revisa | Cada diferencia aceptada lleva su motivo, y sale de la lista cuando el código la cumple |
| Copiar el documento generado como «contrato» al final del trabajo | Con C, el contrato escrito antes, desde las historias, y comparado en cada corrida |

**Antipatrones.** Ajustar el contrato al código cada vez que la comparación falla; creer que el generado es la verdad porque «sale del código»; comparar sólo que existan las rutas.

**Puntos clave.**
- En B el contrato sale del código; en C lo escribe la spec antes, y la comparación es la compuerta.
- La firma compara lo que quien llama necesita, no el texto.
- El generado describe tipos de C#; a veces no alcanza como contrato, y la diferencia se anota.
- Cuando el contrato tiene razón, cambia el código: así entraron los números estrictos.

#### 7. Anexo

Plantilla comentada de una diferencia aceptada, como las listas de la prueba:

| Campo | Pregunta que lo completa |
| --- | --- |
| Línea de la firma | ¿Qué dice el contrato y qué dice el generado, tal cual los imprime la prueba? |
| Clase | ¿Falta código (pendiente) o el generado describe distinto (sabida)? |
| Motivo | ¿Por qué no se corrige ahora? ¿Qué historia o qué unidad la cierra? |
| Salida | ¿Cuándo sale de la lista? |

**Lista de verificación.**
- [ ] El contrato nombra la historia de cada operación.
- [ ] La comparación corre sin base y está en verde.
- [ ] Cada diferencia aceptada tiene motivo.
- [ ] Se vio en rojo la comparación con un campo renombrado.

**Fuentes.** OpenAPI Initiative, *OpenAPI Specification v3.1.1*. Microsoft Learn, *Include OpenAPI metadata in an ASP.NET Core app* (ASP.NET Core 10.0), «Numeric types» y «required», https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/include-metadata?view=aspnetcore-10.0, consultada el 2026-12-09. EJ-N3.6, `SALIDA.md`, pasos 3, 4 y 8.

<a id="t-n3-2-4"></a>
### T-N3.2.4 Esquema Bearer en Scalar

Marca PPS: sin fuente en el Plan · Escenarios: E1, E2 · Ejemplos: EJ-N3.6 (AC, construido; ver la apertura); EJ-N3.4 (Ext pendiente: todavía no está publicado en su fuente; ver [T-N3.2.1](#t-n3-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A declarar en el documento que la API se llama con un token Bearer, a servir la página de Scalar que ofrece ese esquema, y a probar la misma operación sin token y con token.

**Qué se necesita.** La seguridad declarada de [T-N3.2.2](#t-n3-2-2). El token se da hecho: lo firma la prueba ([U-N3.3](#u-n3-3) enseña quién lo emite en el sistema).

El Plan de Trabajo pide la API documentada con OpenAPI, pero no dice cómo se identifica quien la llama desde afuera: por eso este tema va «sin fuente en el Plan». En los ejemplos de esta guía, la API pide un token Bearer: una cadena que el cliente manda en el encabezado `Authorization`. El documento declara ese esquema, y Scalar, una página que lee el documento, lo ofrece al probar. Le sirve a quien prueba la API a mano y a quien escribe un cliente.

#### 2. Definición

**¿Cómo prueba alguien desde la interfaz una operación que pide token?**

**Respuesta: con una página de prueba que lee el documento, como Scalar, que ofrece el esquema de seguridad declarado para pegar el token y mandar el pedido con él.**

Resuelve probar la API sin escribir un cliente. En EJ-N3.6, Scalar se sirve en `/scalar/v1`, sin token, y su configuración nombra el esquema preferido, `Bearer` (parte 4). **Qué no es:** el documento. Scalar es una de las interfaces que «must be added separately» ([T-N3.2.1](#t-n3-2-1)); si el documento falta, la página se sigue sirviendo igual (la falla provocada de [T-N3.2.1](#t-n3-2-1)). Tampoco es un cliente aparte, como Postman, que se instala en la computadora de quien prueba y se arma por su cuenta: Scalar lo sirve la misma API y lee el documento que ella publica. En Chromium, la página muestra el esquema Bearer con un campo «Bearer Token», y desde su cliente manda `Authorization: Bearer <el token pegado>` (`SALIDA.md` de EJ-N3.6, «Corrida del 2026-12-10: Scalar en un navegador»).

**¿Qué le dice el documento a quien llama sobre cómo presentar la credencial?**

**Respuesta: el esquema de seguridad: aquí, de tipo `http` con `scheme: bearer` y `bearerFormat: JWT`, declarado una vez en `components.securitySchemes`.**

La especificación trae este mismo ejemplo (`type: http`, `scheme: bearer`, `bearerFormat: JWT`) y aclara: «A hint to the client to identify how the bearer token is formatted. Bearer tokens are usually generated by an authorization server, so this information is primarily for documentation purposes» ([OpenAPI 3.1.1, §4.8.27](https://spec.openapis.org/oas/v3.1.1.html#security-scheme-object)). Lo agrega un transformer de documento; Microsoft remite a uno igual: «For an example of registering the Bearer security scheme, see the BearerSecuritySchemeTransformer» ([*Customize OpenAPI documents*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/customize-openapi?view=aspnetcore-10.0)). **Qué no es:** la validación del token. El esquema describe; quien valida es `AddJwtBearer` en `Program.cs`.

**¿De dónde sale un token para probar, si la identidad del sistema todavía no existe?**

**Respuesta: lo firma la prueba con una clave inventada, y la API recibe esa clave, el emisor y la audiencia por configuración.**

Resuelve probar la seguridad ahora, sin esperar a [U-N3.3](#u-n3-3). La clave, el emisor y la audiencia son ILUSTRATIVOS y viven sólo en las pruebas; la API los lee de la sección `Autenticacion` de la configuración, nunca del repositorio ([U-N3.5](#u-n3-5)). **Qué no es:** la identidad del sistema. Quién emite el token y cómo llega la identidad del panel a la API lo decide [U-N3.3](#u-n3-3); si cambia el esquema, cambian el contrato y su prueba (decisión de este ejemplo).

Términos de apoyo: token Bearer, JWT (*JSON Web Token*, un token firmado que lleva datos), encabezado `Authorization`, clave de firma.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Probar la consulta del tramo sin token (401) y con token (200) desde la página o desde la prueba | C3: el Plan no fija el token: sin fuente |
| E2 | Igual para el bacheo, cuando tenga código | Ninguno |
| E3, E6 · No aplica | QGIS no usa la API (E3); la revisión en oficina no tiene API propia en esta guía (E6) | — |
| E4 | En otra computadora la clave llega por variable de entorno (`Autenticacion__ClaveDeFirma`), nunca del repositorio | [U-N3.5](#u-n3-5) |
| E5 | La app de la cuadrilla se autentica con su propio flujo ([T-N13.6.5](#t-n13-6-5)<!-- etapa 6 -->, guía 7) | C2 |
| E7 | No aplica: la forma del token no cambia las tareas | — |

En C1, el esquema es el mismo con B y con C; con C, la spec lo declara en el contrato ([T-N3.2.3](#t-n3-2-3)).

#### 4. Ejemplos concretos

**EJ-N3.6 (ver la apertura).** Lo que usa este tema: el transformer de documento, Scalar, el token de prueba y la prueba con base sin token y con token.

`OpenApi/EsquemaBearer.cs`, completo:

```csharp
using Microsoft.AspNetCore.OpenApi;
using Microsoft.OpenApi;

namespace Tramos.WebAPI.OpenApi;

/// <summary>
/// Transformer de documento: declara en el documento el esquema de seguridad «Bearer» (HTTP, con un token JWT). El
/// generador describe rutas y modelos, pero no sabe cómo se identifica quien llama: eso lo agrega este transformer.
/// Con el esquema en el documento, Scalar muestra el campo donde se pega el token.
/// Tipos de Microsoft.OpenApi 2.x, los de .NET 10.
/// </summary>
internal sealed class EsquemaBearer : IOpenApiDocumentTransformer
{
    public const string Nombre = "Bearer";

    public Task TransformAsync(OpenApiDocument document, OpenApiDocumentTransformerContext context, CancellationToken cancellationToken)
    {
        document.Components ??= new OpenApiComponents();
        document.Components.SecuritySchemes ??= new Dictionary<string, IOpenApiSecurityScheme>();
        document.Components.SecuritySchemes[Nombre] = new OpenApiSecurityScheme
        {
            Type = SecuritySchemeType.Http,
            Scheme = "bearer",
            BearerFormat = "JWT",
            Description = "El token de acceso, sin la palabra «Bearer» delante.",
        };
        return Task.CompletedTask;
    }
}
```

Se registra en `Program.cs` con `opciones.AddDocumentTransformer<EsquemaBearer>();`, y Scalar lo toma como preferido con `.AddPreferredSecuritySchemes([EsquemaBearer.Nombre])` ([T-N3.2.1](#t-n3-2-1)). Lo que deja en el documento generado (`SALIDA.md`, paso 3):

```json
    "securitySchemes": {
      "Bearer": {
        "type": "http",
        "description": "El token de acceso, sin la palabra «Bearer» delante.",
        "scheme": "bearer",
        "bearerFormat": "JWT"
      }
    }
```

`TokenDePrueba.cs`, completo:

```csharp
using System.Security.Claims;
using System.Text;
using Microsoft.AspNetCore.Hosting;
using Microsoft.IdentityModel.JsonWebTokens;
using Microsoft.IdentityModel.Tokens;

namespace Tramos.WebAPI.Tests;

/// <summary>
/// Un token Bearer firmado por la prueba, con una clave de prueba. En el sistema, el token lo emite la identidad
/// (otro tema); aquí la prueba hace de emisor para poder llamar a la API. La clave, el emisor y la audiencia son
/// inventados (ILUSTRATIVOS) y sólo viven en las pruebas: la API los recibe por configuración, como recibiría los reales.
/// </summary>
public static class TokenDePrueba
{
    public const string Emisor = "https://identidad.ejemplo.invalid";
    public const string Audiencia = "tramos-api";
    public const string Clave = "clave-de-prueba-de-32-caracteres-o-mas-solo-para-las-pruebas";

    /// <summary>La configuración de la API para que acepte los tokens de esta clase.</summary>
    public static void Configurar(IWebHostBuilder web)
    {
        web.UseSetting("Autenticacion:Emisor", Emisor);
        web.UseSetting("Autenticacion:Audiencia", Audiencia);
        web.UseSetting("Autenticacion:ClaveDeFirma", Clave);
    }

    /// <summary>Un token para la cuenta «carga.ejemplo», válido por 5 minutos, o vencido, o firmado con otra clave.</summary>
    public static string Crear(bool vencido = false, string clave = Clave)
    {
        var ahora = DateTime.UtcNow;
        var descriptor = new SecurityTokenDescriptor
        {
            Issuer = Emisor,
            Audience = Audiencia,
            Subject = new ClaimsIdentity([new Claim("sub", "carga.ejemplo")]),
            NotBefore = vencido ? ahora.AddMinutes(-10) : ahora.AddSeconds(-5),
            IssuedAt = vencido ? ahora.AddMinutes(-10) : ahora.AddSeconds(-5),
            Expires = vencido ? ahora.AddMinutes(-5) : ahora.AddMinutes(5),
            SigningCredentials = new SigningCredentials(
                new SymmetricSecurityKey(Encoding.UTF8.GetBytes(clave)), SecurityAlgorithms.HmacSha256),
        };
        return new JsonWebTokenHandler().CreateToken(descriptor);
    }
}
```

Dos opciones de `AddJwtBearer` en `Program.cs` ([T-N3.2.1](#t-n3-2-1)) deciden cómo se lee este token. `MapInboundClaims = false` deja los datos del token (los *claims*) con el nombre corto con que vienen en el JSON; por omisión vale `true` y ASP.NET Core los traduce a nombres largos de otra convención ([Microsoft Learn, `JwtBearerOptions.MapInboundClaims`](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.authentication.jwtbearer.jwtbeareroptions.mapinboundclaims?view=aspnetcore-10.0): «The default value is true»). `ClockSkew = TimeSpan.Zero` quita la tolerancia de reloj al mirar el vencimiento; por omisión es de «300 seconds (5 minutes)» ([`TokenValidationParameters.DefaultClockSkew`](https://learn.microsoft.com/en-us/dotnet/api/microsoft.identitymodel.tokens.tokenvalidationparameters.defaultclockskew)). Importa para la prueba del token vencido: `TokenDePrueba` lo vence hace 5 minutos, justo el margen por omisión. Con la tolerancia por omisión (sin la línea de `ClockSkew`), ese token sigue en 401 `invalid_token` (paso 14 de `SALIDA.md`): el pedido llega apenas después del borde de los 5 minutos. Un token vencido hace menos de 5 minutos no se probó: por la tolerancia citada, ahí cambiaría la respuesta (SIN VERIFICAR).

Las pruebas con base de EJ-N3.16 son las mismas; su clase base suma la configuración del token y lo manda en cada pedido. El cambio, en `Api/ApiConBase.cs`:

```diff
         _fabrica = new WebApplicationFactory<Program>().WithWebHostBuilder(web =>
         {
             web.UseSetting("ConnectionStrings:Tramos", _conexion);
             web.UseSetting("Logging:LogLevel:Microsoft.EntityFrameworkCore", "Warning");
+            TokenDePrueba.Configurar(web);
         });
         Cliente = _fabrica.CreateClient();
+        // Desde EJ-N3.6 la API pide un token en toda operación: el cliente de estas pruebas lo manda siempre.
+        Cliente.DefaultRequestHeaders.Authorization = new("Bearer", TokenDePrueba.Crear());
```

El registro de cada pedido imprime, además, el encabezado `WWW-Authenticate`.

`Api/ConYSinTokenTests.cs`, completo:

```csharp
using System.Net;
using System.Net.Http.Headers;

namespace Tramos.WebAPI.Tests.Api;

/// <summary>
/// La misma consulta, sin token y con token, contra la base del conjunto de ejemplo: lo que vería quien prueba desde
/// Scalar antes y después de pegar el token.
/// </summary>
[Category("Base")]
[NonParallelizable]
public class ConYSinTokenTests : ApiConBase
{
    [Test]
    public async Task Sin_token_401_y_con_token_200_con_los_tramos_de_la_ruta()
    {
        var token = Cliente.DefaultRequestHeaders.Authorization;

        Cliente.DefaultRequestHeaders.Authorization = null;
        var (sin, _, _) = await PedirAsync(HttpMethod.Get, "/api/tramos?ruta=RN9999");

        Cliente.DefaultRequestHeaders.Authorization = token;
        TestContext.Out.WriteLine("(con Authorization: Bearer <token>)");
        var (con, _, cuerpo) = await PedirAsync(HttpMethod.Get, "/api/tramos?ruta=RN9999");

        Assert.That(sin, Is.EqualTo(HttpStatusCode.Unauthorized));
        Assert.That(con, Is.EqualTo(HttpStatusCode.OK));
        Assert.That(cuerpo, Does.Contain("RN99990020").And.Contain("RN99990030"));
    }

    [Test]
    public async Task El_alta_sin_token_401_no_guarda_nada()
    {
        var token = Cliente.DefaultRequestHeaders.Authorization;
        Cliente.DefaultRequestHeaders.Authorization = null;
        try
        {
            var (estado, _, _) = await PedirAsync(HttpMethod.Post, "/api/tramos",
                """{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}""");
            Assert.That(estado, Is.EqualTo(HttpStatusCode.Unauthorized));
            Assert.That(await TramosConCodigoAsync("RN99990040"), Is.Zero);
        }
        finally
        {
            Cliente.DefaultRequestHeaders.Authorization = token;
        }
    }
}
```

Resultado: la misma consulta sin token y con token, contra la base del conjunto de ejemplo (`SALIDA.md`, paso 5, que tomó también estas pruebas):

```text
> GET /api/tramos?ruta=RN9999
< 401 Unauthorized
< WWW-Authenticate: Bearer
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-feda36e13ebe696f87f87a9b653d26c9-da8c597e70e4034b-00"}

(con Authorization: Bearer <token>)
> GET /api/tramos?ruta=RN9999
< 200 OK
< Content-Type: application/json; charset=utf-8
< [{"id":"29421bd9-f333-4c8f-9db0-c2996f05bd9c","codigo":"RN99990020","superficie":"Pavimentada","progresivaOrigenKm":0.000,"progresivaDestinoKm":12.500},{"id":"b3589a15-51bc-44fe-9aae-be89b7d3ee40","codigo":"RN99990030","superficie":"NoPavimentada","progresivaOrigenKm":12.500,"progresivaDestinoKm":20.000}]
```

La página de Scalar, sin token, y dos tokens que la API rechaza (mismo paso):

```text
> GET /scalar/v1 (sin token)
< 200 OK; text/html
< <title>Tramos — API</title>
< {"authentication":{"preferredSecurityScheme":["Bearer"]},"favicon":"favicon.svg","_integration":"dotnet","sources":[{"title":"v1","url":"openapi/v1.json"}]},

> GET /api/tramos?ruta=RN9999 (token vencido)
< 401 Unauthorized; WWW-Authenticate: Bearer error="invalid_token", error_description="The token expired at '12/09/2026 09:52:36'"
> GET /api/tramos?ruta=RN9999 (token de otra clave)
< 401 Unauthorized; WWW-Authenticate: Bearer error="invalid_token", error_description="The signature key was not found"
```

Cómo se lee: la página es HTML, apunta al documento y ofrece `Bearer`; un token vencido y uno firmado con otra clave dan 401, y el encabezado `WWW-Authenticate` dice por qué. Las horas y los identificadores cambian en cada corrida.

Para verlo en un navegador: `dotnet run --project src/EJ-N3.6.Tramos.WebAPI` y abrir `http://localhost:5071/scalar/v1` (`README.md` del ejemplo). Para probar una operación desde allí hace falta un token firmado con la clave que reciba la API (`Autenticacion__ClaveDeFirma`). En Chromium, desde el cliente de la página, `GET /api/tramos?ruta=RN9999` sin token sale con `Authorization: Bearer` (la palabra sola) y la API responde 401; con un token de prueba pegado en «Bearer Token», responde 200 con `RN99990020` y `RN99990030` (`SALIDA.md` de EJ-N3.6, «Corrida del 2026-12-10: Scalar en un navegador», y las capturas `capturas/n3.6-3-sin-token.png` y `capturas/n3.6-4-con-token.png`).

**EJ-N3.4 (Ext pendiente).** Ver [T-N3.2.1](#t-n3-2-1), parte 4: su captura no está en un repositorio público, y lo que mostraba lo cubre EJ-N3.6.

#### 5. Preguntas guía

- ¿Qué responde la API sin token y con token? ¿Y con un token vencido?
  *Pista:* las salidas de `ConYSinTokenTests.cs` y de la página de Scalar, al final de la [parte 4](#t-n3-2-4), con su «Cómo se lee».
- ¿Qué transformer declara el esquema, y qué pasa en el documento si no se registra?
  *Pista:* `EsquemaBearer.cs` y lo que deja en el documento, en la [parte 4](#t-n3-2-4). Sin registrarlo no está corrido: se responde con la corrida de EJ-N3.6 sin `AddDocumentTransformer<EsquemaBearer>()`.
- ¿Dónde vive la clave del token en tu proyecto? ¿Podría alguien leerla en el repositorio?
  *Pista:* la tercera pregunta de la [parte 2](#t-n3-2-4) y la fila E4 de la parte 3; el tema entero, en [U-N3.5](#u-n3-5).
- ¿Cuándo no aplica? Si la API no tiene clientes con token: en la variante de los ejemplos de esta guía, el panel consume la API con su cookie, y el token Bearer queda «sin fuente» (el temario de las guías)<!-- etapa 6: ART §5.1.4 -->. Entonces queda la seguridad declarada de [T-N3.2.2](#t-n3-2-2) con el esquema que corresponda, y este tema sólo sirve para probar a mano.
  *Pista:* la fila E1 de la [parte 3](#t-n3-2-4) y la seguridad declarada de [T-N3.2.2](#t-n3-2-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La clave del token escrita en `appsettings.json` | La clave por configuración, fuera del repositorio; en las pruebas, inventada y marcada |
| Probar sólo con token válido | Sin token, con token, vencido y de otra clave, cada uno con su código |
| El esquema declarado y ninguna operación que lo pida | El esquema en `components` y el requisito en cada operación ([T-N3.2.2](#t-n3-2-2)) |

**Antipatrones.** Desactivar la autenticación «para probar en Scalar»; usar un token real copiado de otro sistema; confundir la página de prueba con el contrato.

**Puntos clave.**
- El esquema Bearer dice cómo se presenta la credencial; el requisito, qué operación la pide.
- Scalar lee el documento y ofrece el esquema preferido; se sirve sin token.
- El token de prueba lo firma la prueba con una clave inventada, recibida por configuración.
- Este tema no tiene fuente en el Plan (el temario de las guías)<!-- etapa 6: ART §5.1.4 -->: si el proyecto usa token, es una decisión propia, que va a su ADR ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->; criterio de esta guía).

#### 7. Anexo

Plantilla comentada de la ficha «cómo se llama a la API», para el `README.md` de quien la publica:

| Campo | Pregunta que lo completa |
| --- | --- |
| Documento | ¿En qué dirección está, y en qué entorno se publica? |
| Página de prueba | ¿En qué dirección, y qué esquema ofrece? |
| Esquema | ¿Qué tipo (`http`, `bearer`) y qué formato de token? |
| Token | ¿Quién lo emite? ¿Cuánto dura? |
| Configuración | ¿Qué claves lee la API (clave, emisor, audiencia), y de dónde? |
| Prueba | ¿Qué prueba comprueba sin token, con token y con uno inválido? |

**Lista de verificación.**
- [ ] El esquema está en `components.securitySchemes` y lo nombran las operaciones.
- [ ] Scalar se sirve sin token y ofrece el esquema.
- [ ] Ninguna clave real está en el repositorio.
- [ ] Hay pruebas sin token, con token, con uno vencido y con uno de otra clave.

**Fuentes.** OpenAPI Initiative, *OpenAPI Specification v3.1.1*, §4.8.27 «Security Scheme Object». Microsoft Learn, *Customize OpenAPI documents*. Microsoft Learn, referencia de la API: `JwtBearerOptions.MapInboundClaims`, https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.authentication.jwtbearer.jwtbeareroptions.mapinboundclaims?view=aspnetcore-10.0, y `TokenValidationParameters.DefaultClockSkew`, https://learn.microsoft.com/en-us/dotnet/api/microsoft.identitymodel.tokens.tokenvalidationparameters.defaultclockskew, consultadas el 2026-12-09. nuget.org, `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.16 y `Scalar.AspNetCore` 3.4.4, con su URL en el `Directory.Packages.props` del repositorio de guías, consultadas el 2026-12-09. EJ-N3.6, `SALIDA.md` y `README.md`.
