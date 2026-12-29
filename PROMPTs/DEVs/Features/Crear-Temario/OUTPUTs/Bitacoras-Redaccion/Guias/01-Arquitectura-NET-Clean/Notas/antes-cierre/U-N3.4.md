<a id="u-n3-4"></a>
## U-N3.4 Autorización por niveles

Marca PPS: esencial (los niveles 1 y 2, «comprobados en el servidor»<!-- etapa 6: PC:L277 -->) · complementario (las cuentas de técnico y de consulta en la base, que son de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->) · opcional (la autorización por recurso, [T-N3.4.4](#t-n3-4-4)) · niveles 3 y 4, sin marca PPS

**Qué es.** Al terminar [U-N3.3](#u-n3-3), la API del tramo sabe quién llama: sin cookie responde 401 y con la cookie del ingreso responde 200. Pero a cualquier persona identificada le deja hacer todo, y el caso de estudio pide otra cosa: quien consulta «ve todo y no modifica, ni por panel ni por API» (Plan de Trabajo de la PPS y `Caso-De-Estudio.md`, HC-7)<!-- etapa 6: PA:L207 -->. Esta unidad convierte los niveles del organismo en reglas que el servidor comprueba en cada pedido, con la respuesta 403 («sé quién sos, y tu nivel no alcanza») y con una red para el endpoint que alguien se olvida de marcar. También muestra la pregunta que el nivel no responde, «¿este registro en particular?», y dice qué pasa si el panel no pasa por la API.

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), cuyo compromiso dice «Niveles 1 y 2 comprobados en el servidor»<!-- etapa 6: PC:L277 -->. Toca el alta y la consulta del tramo (E1), que ahora dependen del nivel de la cuenta, y las del bacheo (E2), que usan las mismas políticas cuando se publique su endpoint. Los usuarios del caso son los del marco de referencia (`Marco-De-Referencia.md`, sección 4, «Actores»): consulta (nivel 1), carga (nivel 2) y el administrador del primer arranque (nivel 4). E1 a E7 son los escenarios del caso y C1 a C5 sus contextos, definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 -->, [contextos](#mr-contextos)<!-- etapa 6 -->); C1, por ejemplo, es el método: tradicional o SDD.

**Qué deja.** Escribir la matriz nivel × operación de una API, convertir cada columna en una política del servidor y probar cada celda con su respuesta: 200 (o 201) donde el nivel alcanza, y un 403 en cada fila que escribe. Se comprueba con la evaluación que pide el temario para esta unidad, la matriz con su 200 y su 403, y con el punto 1 de la definición de terminado del Plan de Trabajo de la PPS, «criterios de aceptación demostrados ante un compañero»<!-- etapa 6: PA:L239 -->: aquí, los criterios 1 y 4 de HC-7 y el 2 en la parte del tramo (la del bacheo, cuando se publique su endpoint), con las pruebas de la matriz de EJ-N3.11 en verde y el recorrido del paso 10 de su `SALIDA.md` repetido ante otra persona. El criterio 3 de HC-7 (el nivel 1 recibe en el panel la misma negativa) no se mide en este capítulo: el panel de esta cadena todavía no tiene alta, y lo prueba EJ-N4.12, en [U-N4.5](#u-n4-5)<!-- etapa 6 -->.

**Qué hay que saber antes.**
- [U-N3.3](#u-n3-3) (guía 1, la autenticación): la cookie de sesión, `ClaimsPrincipal`, el 401 y los dos eventos de la cookie que cambian la redirección por un código. Aquí se usa el otro evento, el del 403.
- [U-N3.1](#u-n3-1) (guía 1, la API del tramo): el controlador y el 422 del caso de uso.
- [U-N3.2](#u-n3-2) (guía 1, el contrato): la red que pide sesión en todo lo no marcado y los *transformers* del documento OpenAPI; aquí la red recibe su nombre de .NET y el documento suma el 403.
- [U-N1.10](#u-n1-10)<!-- etapa 6 --> (guía 1, `Program.cs` y el pipeline): las dos mitades de `Program.cs` y el orden de las piezas del pipeline. El tercer caso de EJ-N1.22 se estudia aquí, en [T-N3.4.1](#t-n3-4-1).
- La matriz nivel × operación se da hecha en `Caso-De-Estudio.md` §6: esta unidad enseña a leerla, a escribirla y a convertirla en políticas. Las historias (HC-2, HC-5, HC-7) se dan hechas en `Caso-De-Estudio.md` §3; se aprenden a escribir en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Ejemplo base: EJ-N3.11 (AC, construido).** Atraviesa [T-N3.4.1](#t-n3-4-1) a [T-N3.4.3](#t-n3-4-3); cada una lo nombra y usa una parte.
- **Qué demuestra:** cómo la matriz del caso se vuelve algo que el servidor comprueba. Cada cuenta tiene un nivel, guardado como rol del sistema de identidad, y el rol viaja en la cookie. La API define dos políticas, una por columna de la matriz: `Lectura` (niveles 1, 2 y 4) y `AltaYModificacion` (niveles 2 y 4). Una cuenta de nivel 1 lee (200) y, si intenta un alta, recibe 403; una de nivel 2 da de alta (201); sin cookie, 401. La política de respaldo hace que un endpoint que nadie marcó pida sesión igual.
- **Precondiciones:** la carpeta de EJ-N3.9 ([U-N3.3](#u-n3-3)), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base y el recorrido de punta a punta, `postgis/postgis:18-3.7` (su digest no se midió en esta corrida: SIN VERIFICAR). Las cuentas de las pruebas y sus claves se inventan en cada corrida: ILUSTRATIVAS.
- **Qué suma a EJ-N3.9:** los niveles y las dos políticas (`Niveles.cs`, en `Contracts`); los roles en Identity, la política de respaldo y las dos políticas (`Program.cs`); las marcas en el controlador; la creación de los roles y de una cuenta con su nivel; el nivel 4 en el primer arranque; dos cuentas de ejemplo sólo en desarrollo; el 403 en el documento OpenAPI; las pruebas de la matriz y del seguro por defecto.
- **Paquetes y migraciones:** ninguno nuevo. Los roles, las políticas e `IAuthorizationService` vienen con el framework y con `Microsoft.AspNetCore.Identity.EntityFrameworkCore` 10.0.12, que ya estaba; las tablas de roles (`AspNetRoles`, `AspNetUserRoles`) ya venían en la migración `Cuentas` de EJ-N3.9, y el paso 2 de su `SALIDA.md` comprueba que no hay cambios sin migrar.
- **Resultado esperado, medido:** 126 pruebas en verde sin base (y 65 ignoradas, las de base) y 191 con base; tres fallas provocadas en rojo (el alta sin su política de nivel, sin política de respaldo, y la autorización antes que la autenticación); el recorrido con `curl` con una cuenta de cada nivel.
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `aa7a889`.

**Temas.** [T-N3.4.1 `[Authorize]`, roles y políticas](#t-n3-4-1) · [T-N3.4.2 Seguro por defecto](#t-n3-4-2) · [T-N3.4.3 Niveles como políticas](#t-n3-4-3) · [T-N3.4.4 Autorización por recurso](#t-n3-4-4) · [T-N3.4.5 La misma política en el panel](#t-n3-4-5)

<a id="t-n3-4-1"></a>
### T-N3.4.1 `[Authorize]`, roles y políticas

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.11 (AC, construido; ver la apertura); EJ-N1.22, su tercer caso (AC, con `SALIDA.md`; viene de [T-N1.10.7](#t-n1-10-7)<!-- etapa 6 -->); EJ-N3.10 (Ext pendiente: existe en el laboratorio, todavía sin publicar)

#### 1. Resumen ejecutivo

**Qué se aprende.** A declarar qué tiene que cumplir quien llama para que una operación se ejecute, con una política con nombre y un atributo sobre el controlador o la acción, y a distinguir ese rechazo (403) del rechazo por no estar identificado (401) y del rechazo por un dato inválido (422).

**Qué se necesita.** La API con ingreso de [U-N3.3](#u-n3-3) (EJ-N3.9) y la matriz del caso (`Caso-De-Estudio.md` §6).

Después de [U-N3.3](#u-n3-3), el servidor sabe quién llama. La pregunta siguiente es otra: con esa identidad, ¿se puede hacer esto? ASP.NET Core la responde con políticas: conjuntos de requisitos con nombre que el framework evalúa antes de ejecutar la acción. El controlador no pregunta nada; lleva una marca, `[Authorize(Policy = "…")]`, y el middleware de autorización decide. Esta sección arma esas piezas sobre el tramo, muestra que una acción con dos marcas tiene que cumplir las dos y que la autorización corre antes que la validación, y mide qué pasa si las dos piezas del pipeline se escriben al revés.

#### 2. Definición

**¿Qué decide, después de saber quién llama, si esa persona puede ejecutar esta operación?**

**Respuesta: la autorización, que en ASP.NET Core se escribe como una política: un conjunto de requisitos con nombre que el framework evalúa.**

Resuelve que la regla de quién puede qué viva en un solo lugar y no repartida en `if` dentro de cada acción. Microsoft define la política como «a set of one or more authorization requirements that the framework evaluates to decide whether a user is allowed to access a resource», y «If an authorization policy contains multiple authorization requirements, all of the requirements must pass in order for the policy evaluation to succeed» ([*Policy-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies?view=aspnetcore-10.0), actualizada el 2026-12-08). Un requisito (*requirement*) es una condición; el manejador (*handler*) es el código que la comprueba. **Qué no es:** autenticación. La autenticación arma la identidad ([T-N3.3.1](#t-n3-3-1)); la autorización la usa. Si falta la identidad, la respuesta es 401; si la identidad está y no alcanza, 403. **Tampoco es validación de negocio:** que una ruta no exista o un código no respete el diccionario es una regla del caso y se responde 422, aunque quien llama tenga todos los permisos. El laboratorio de Lab-Documentos lo dice así: «su incumplimiento produce `409` o `422`, no `403`» (Lab-Documentos, *Autenticación y autorización*, L46; en adelante, `TAUTH`).

**¿Cómo le dice el código a una operación qué tiene que cumplir quien la llama, sin escribir la comprobación adentro?**

**Respuesta: con el atributo `[Authorize]`, sin nombre o con el de una política: `[Authorize(Policy = "Lectura")]`.**

Una política con nombre se aplica «with `[Authorize(Policy = "...")]` (Razor components, pages, and controllers) or `RequireAuthorization(...)` (endpoints)» (*Policy-based authorization*). Puesto sobre la clase, vale para todas sus acciones; puesto también sobre una acción, se suma: con varias marcas, «All requirements in the combined policy must succeed» (*Policy-based authorization*, tabla «Default and fallback policies»). **Qué no es:** una comprobación que la acción hace por su cuenta. El atributo se evalúa antes de la acción: «Attribute evaluation occurs before data binding and before execution of any method that loads a resource» ([*Resource-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-10.0), actualizada el 2026-12-08); por eso no puede mirar datos que todavía no se cargaron (eso es [T-N3.4.4](#t-n3-4-4)). **Tampoco es ocultar el botón** en la pantalla, que no protege nada ([T-N3.4.3](#t-n3-4-3)). `[Authorize]` sin nombre usa otra política, la «por defecto» (*default policy*), que de fábrica «requires an authenticated user» (*Policy-based authorization*).

**¿Cómo se agrupan las personas que pueden lo mismo, con una etiqueta que la cuenta lleva en su identidad, para no nombrarlas una por una?**

**Respuesta: con roles: una etiqueta que la cuenta tiene y que viaja en su identidad; una política puede pedir uno de varios roles con `RequireRole`.**

Resuelve escribir «pueden los de carga y los administradores» en lugar de una lista de usuarios. Con el sistema de identidad de la plataforma, los roles se activan con `AddRoles`: «AddRoles must be called to add Role services when setting up the app's identity system» ([*Role-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/roles?view=aspnetcore-10.0), actualizada el 2026-12-04). Varios roles en un mismo `RequireRole` se combinan con «o»: «users are authorized if they belong to the `Admin` *or* `SuperUser` roles» (*Role-based authorization*). **Qué no es:** la política. El rol es un dato de la cuenta; la política es la regla que lo lee. En EJ-N3.11 cada nivel del caso se guarda como un rol, y las operaciones no piden roles: piden políticas (`Lectura`, `AltaYModificacion`), que dicen qué roles las cumplen. Así, si mañana se agrega un nivel, cambia una línea de la política y ningún controlador.

**Si venís de Spring.** En Spring Security, `@PreAuthorize("hasRole('ADMIN')")` sobre un método cumple un papel parecido al de `[Authorize(Policy = …)]`: el método «is only invoked if the `Authentication` has the `ROLE_ADMIN` authority» ([Spring Security 7.2.0, *Method Security*](https://docs.spring.io/spring-security/reference/servlet/authorization/method-security.html)). La diferencia que importa aquí: en ASP.NET Core la política tiene nombre propio y se define una vez en `Program.cs`, y el atributo sólo la nombra.

```mermaid
flowchart LR
  P[Pedido con cookie] --> AN["UseAuthentication<br/>arma User con su rol"]
  AN --> AZ["UseAuthorization<br/>evalúa la política de la acción"]
  AZ -->|sin identidad| R401[401]
  AZ -->|identidad sin el rol| R403[403]
  AZ -->|cumple| A[Acción del controlador]
  A -->|regla del caso| R422[422]
  A -->|bien| R201[201 o 200]
```

El orden de la figura es el del pipeline: si se escribe al revés, la autorización mira una identidad que todavía no existe. No hace falta creerlo: la parte 4 lo mide dos veces, con el tercer caso de EJ-N1.22 (todo lo marcado responde 401) y con el paso 8 de EJ-N3.11 (el nivel 1 deja de recibir 403). La página de roles de Microsoft da el mismo orden para otro tipo de aplicación, y con su condición: «In Blazor Server apps, call UseAuthorization in the `Program` file after the line that calls UseAuthentication (if present)» (*Role-based authorization*); la misma página aclara que en una Blazor Web App de .NET 8 o posterior llamar a `UseAuthorization` no es obligatorio. La API del tramo no es ninguna de las dos: es una API con controladores que llama a las dos piezas, y el orden lo sostienen las dos fallas medidas. El artefacto que deja esta sección, una operación marcada con su política, es el que usa la pregunta siguiente: ¿qué pasa con el endpoint que nadie marcó? ([T-N3.4.2](#t-n3-4-2)).

Términos de apoyo: autorización, política, requisito, manejador, rol, política por defecto.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La consulta del tramo pide `Lectura`; el alta pide además `AltaYModificacion`: el nivel 1 consulta y no da de alta | C3: en el compromiso, sólo los niveles 1 y 2 tienen filas en la matriz |
| E2 | El alta del bacheo pide la misma política que el alta del tramo (fila «Dar de alta un bacheo», `Caso-De-Estudio.md` §6) | Su endpoint no está en esta cadena todavía: la fila se prueba cuando se publique |
| E3 | No aplica: el técnico corrige la geometría desde QGIS, contra la base y no por la API; la matriz no lo cubre (`Caso-De-Estudio.md` §6) | Sus permisos son los de su cuenta de base ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->) |
| E4 | En otra computadora, las políticas viajan en el código: no hay nada que configurar a mano | El primer arranque crea el administrador con su nivel ([T-N3.4.3](#t-n3-4-3)) |
| E5, E6 | No aplica: E5 es de la guía 7 y E6 sólo aparece en el ejemplo opcional de [T-N3.4.4](#t-n3-4-4) | — |
| E7 | La matriz se escribe antes que el código, como documento ([T-N3.4.3](#t-n3-4-3)) | — |

En C1 no cambia el mecanismo. Con B, cada fila de la matriz es un criterio de aceptación de la historia; con C, la matriz entra en la especificación como requisito y la verificación la recorre ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**EJ-N3.11 (AC, construido; ver la apertura).** Esta sección usa los niveles, el `Program.cs` de la API, el controlador y las pruebas de la matriz. Precondiciones: las de la apertura. Resultado esperado: consultar, 200 con nivel 1 y con nivel 2 y 401 sin identificar; dar de alta, 403 con nivel 1, 201 con nivel 2 y 401 sin identificar, y sólo el 201 escribe; con un cuerpo inválido, el nivel 1 recibe 403 y el nivel 2, su 422 o su 400. Dónde: `Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/`, `SALIDA.md` (pasos 5, 6 y 8), en la revisión `aa7a889`.

**`src/EJ-N3.11.Tramos.Contracts/Cuentas/Niveles.cs`**, completo. Los niveles y las políticas van en `Contracts` porque el panel también los lee de la cookie ([T-N1.6.3](#t-n1-6-3)<!-- etapa 6 -->, el proyecto que comparten la API y el panel).

```csharp
namespace Tramos.Contracts.Cuentas;

/// <summary>
/// Los niveles de usuario del organismo, como roles: cada cuenta tiene uno. Los niveles son acumulativos (el 2 puede
/// todo lo del 1), y eso no se resuelve dándole dos roles a una cuenta sino en las políticas: cada política dice qué
/// roles la cumplen (ver <see cref="Politicas"/>). Van en Contracts porque el panel también los lee de la cookie.
/// </summary>
public static class Niveles
{
    /// <summary>Nivel 1 · Consulta: «Solo lectura».</summary>
    public const string Consulta = "Consulta";

    /// <summary>Nivel 2 · Carga de datos: «Alta y modificación».</summary>
    public const string Carga = "Carga";

    /// <summary>
    /// Nivel 4 · Administrador: lo crea el primer arranque. Como los niveles son acumulativos, puede lo mismo que el 2.
    /// El nivel 3 (analista de priorización) está previsto sin funciones propias: no tiene rol en este paso.
    /// </summary>
    public const string Administrador = "Administrador";

    /// <summary>Todos los roles que la aplicación crea si faltan.</summary>
    public static readonly string[] Todos = [Consulta, Carga, Administrador];
}

/// <summary>
/// Las políticas de autorización: una por columna de la matriz nivel × operación del caso. El nombre dice qué
/// permite, no a quién: así una operación pide «Lectura» y no tiene que saber qué niveles leen.
/// </summary>
public static class Politicas
{
    /// <summary>Leer: la cumplen los niveles 1, 2 y 4.</summary>
    public const string Lectura = "Lectura";

    /// <summary>Dar de alta y modificar: la cumplen los niveles 2 y 4. El nivel 1 recibe 403.</summary>
    public const string AltaYModificacion = "AltaYModificacion";

    /// <summary>Los roles que cumplen «Lectura».</summary>
    public static readonly string[] QuienesLeen = [Niveles.Consulta, Niveles.Carga, Niveles.Administrador];

    /// <summary>Los roles que cumplen «AltaYModificacion».</summary>
    public static readonly string[] QuienesCargan = [Niveles.Carga, Niveles.Administrador];
}
```

**`src/EJ-N3.11.Tramos.WebAPI/Program.cs`** (entero, en el repositorio de guías; aquí, las líneas que cambian). Respecto de EJ-N3.9 cambian cuatro cosas: `AddRoles<IdentityRole>()` (línea 38), el bloque de autorización con la política de respaldo y las dos políticas (líneas 65 a 73, que reemplazan el `AddAuthorization` de EJ-N3.9), el comentario de las dos piezas del pipeline (líneas 88 y 89) y las cuentas de ejemplo en desarrollo (líneas 111 a 114). Lo demás se explica en [U-N3.3](#u-n3-3).

```csharp
// …
    .AddRoles<IdentityRole>()      // los niveles, como roles: al ingresar, el rol de la cuenta viaja en la cookie
// …
// Qué puede hacer quien llama. Dos políticas, una por columna de la matriz nivel × operación del caso: «Lectura»
// (niveles 1, 2 y 4) y «AltaYModificacion» (niveles 2 y 4). Cada operación del controlador dice cuál pide; si la
// persona está identificada y su rol no alcanza, 403.
// La política de respaldo (fallback) es la red: un endpoint que nadie marcó, ni con [Authorize] ni con
// [AllowAnonymous], pide sesión igual. Sin esta línea, la política de respaldo es null y ese endpoint queda público.
builder.Services.AddAuthorizationBuilder()
    .SetFallbackPolicy(new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build())
    .AddPolicy(Politicas.Lectura, politica => politica.RequireRole(Politicas.QuienesLeen))
    .AddPolicy(Politicas.AltaYModificacion, politica => politica.RequireRole(Politicas.QuienesCargan));
// …
app.UseAuthentication();     // lee la cookie, si viene: arma quién es, con su rol
app.UseAuthorization();      // decide: sin usuario identificado, 401; identificado y sin el rol que pide la política, 403
// …
// Sólo en desarrollo, y sólo si la configuración trae CuentasDeEjemplo:Clave: una cuenta de cada nivel del
// compromiso, «consulta» (nivel 1) y «carga» (nivel 2), para probar la matriz a mano.
if (app.Environment.IsDevelopment())
    await CuentasDeEjemplo.CrearSiFaltanAsync(app.Services, app.Configuration);
// … (el resto, en el archivo)
```

Cómo se leen las líneas de este tema. `AddAuthorizationBuilder()` registra la autorización y devuelve un constructor donde se encadenan las políticas. `.AddPolicy(Politicas.Lectura, politica => politica.RequireRole(Politicas.QuienesLeen))` define la política `Lectura` con un solo requisito: tener uno de los roles de la lista. Las dos líneas del final del pipeline van en ese orden: primero se arma la identidad, después se decide.

**`src/EJ-N3.11.Tramos.WebAPI/Controllers/TramosController.cs`**, completo. Lo nuevo frente a EJ-N3.9 son las dos marcas: `[Authorize(Policy = Politicas.Lectura)]` sobre la clase y `[Authorize(Policy = Politicas.AltaYModificacion)]` sobre el alta.

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Tramos.Application.AltaDeTramo;
using Tramos.Application.Lectura;
using Tramos.Contracts;
using Tramos.Contracts.Cuentas;
using Tramos.Domain;

namespace Tramos.WebAPI.Controllers;

/// <summary>
/// El controlador del tramo con su contrato: entra un AltaDeTramoRequest, sale un TramoResponse, y en el medio
/// nadie ve la entidad. Cada traducción está escrita a mano, en un solo lugar.
///
/// La autorización, por nivel: todo el controlador pide «Lectura» (niveles 1, 2 y 4), y el alta pide además
/// «AltaYModificacion» (niveles 2 y 4). Una acción con dos [Authorize] tiene que cumplir los dos.
/// </summary>
[ApiController]
[Route("api/tramos")]
[Authorize(Policy = Politicas.Lectura)]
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

    /// <summary>
    /// POST /api/tramos: el alta, como en EJ-N3.3. El caso de uso valida, guarda y confirma. La autorización corre
    /// antes que todo eso: a un nivel 1 se le responde 403 sin leer el cuerpo, aunque el tramo fuera inválido.
    /// </summary>
    [HttpPost]
    [Authorize(Policy = Politicas.AltaYModificacion)]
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
    public async Task<ActionResult<TramoResponse>> ObtenerPorId(Guid id, CancellationToken ct)
    {
        var tramo = await _obtener.Handle(new ObtenerTramoPorIdQuery(id), ct);
        return tramo is null ? NotFound() : Ok(AResponse(tramo));
    }

    /// <summary>GET /api/tramos?ruta=RN9999: los tramos de una ruta, proyectados en la consulta.</summary>
    [HttpGet]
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

**`tests/EJ-N3.11.Tramos.WebAPI.Tests/Api/MatrizNivelPorOperacionTests.cs`**, completo. Una prueba por celda de la matriz que la API publica en este paso. La base de las pruebas (`ApiConBase`) crea las dos cuentas, `operador` (nivel 2) y `consulta` (nivel 1); su cambio se muestra en [T-N3.4.3](#t-n3-4-3).

```csharp
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence;

namespace Tramos.WebAPI.Tests.Api;

/// <summary>
/// La matriz nivel × operación del caso de estudio, celda por celda, contra la API con su base. Cada fila es una
/// operación que la API publica en este paso, y cada columna, quien llama: una cuenta de nivel 1 (Consulta), una de
/// nivel 2 (Carga) o nadie. Las filas de la matriz que piden un endpoint que la API todavía no publica (zonas y rutas,
/// modificar un tramo, el bacheo) no están: no hay política que probar.
/// </summary>
[Category("Base")]
[TestFixture]
public class MatrizNivelPorOperacionTests : ApiConBase
{
    public enum Quien { Nivel1, Nivel2, SinIdentificar }

    private const string AltaValida =
        """{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}""";

    private async Task<HttpClient> ClientePara(Quien quien) => quien switch
    {
        Quien.Nivel1 => await ClienteDe(DeConsulta, ClaveDeConsulta),
        Quien.Nivel2 => await ClienteDe(Operador, ClaveDelOperador),
        _ => ClienteSinSesion(),
    };

    private async Task<Guid> IdDelTramoAsync(string codigo)
    {
        await using var ambito = Servicios.CreateAsyncScope();
        var db = ambito.ServiceProvider.GetRequiredService<TramosDbContext>();
        var valor = CodigoDeTramo.Crear(codigo);
        return await db.Tramos.Where(t => t.Codigo == valor).Select(t => t.Id).SingleAsync();
    }

    [TestCase(Quien.Nivel1, 200)]
    [TestCase(Quien.Nivel2, 200)]
    [TestCase(Quien.SinIdentificar, 401)]
    public async Task Consultar_un_tramo(Quien quien, int esperado)
    {
        var id = await IdDelTramoAsync("RN99990020");
        using var cliente = await ClientePara(quien);
        TestContext.Out.WriteLine($"# Consultar un tramo · {quien}");

        var (estado, _, _) = await PedirAsync(cliente, HttpMethod.Get, $"/api/tramos/{id}");

        Assert.That((int)estado, Is.EqualTo(esperado));
    }

    [TestCase(Quien.Nivel1, 200)]
    [TestCase(Quien.Nivel2, 200)]
    [TestCase(Quien.SinIdentificar, 401)]
    public async Task Consultar_los_tramos_de_una_ruta(Quien quien, int esperado)
    {
        using var cliente = await ClientePara(quien);
        TestContext.Out.WriteLine($"# Consultar los tramos de una ruta · {quien}");

        var (estado, _, _) = await PedirAsync(cliente, HttpMethod.Get, "/api/tramos?ruta=RN9999");

        Assert.That((int)estado, Is.EqualTo(esperado));
    }

    [TestCase(Quien.Nivel1, 403)]
    [TestCase(Quien.Nivel2, 201)]
    [TestCase(Quien.SinIdentificar, 401)]
    public async Task Dar_de_alta_un_tramo(Quien quien, int esperado)
    {
        using var cliente = await ClientePara(quien);
        TestContext.Out.WriteLine($"# Dar de alta un tramo · {quien}");

        var (estado, _, _) = await PedirAsync(cliente, HttpMethod.Post, "/api/tramos", AltaValida);

        Assert.That((int)estado, Is.EqualTo(esperado));
        Assert.That(await TramosConCodigoAsync("RN99990040"), Is.EqualTo(esperado == 201 ? 1 : 0),
            "sólo el alta aceptada escribe");
    }

    [Test]
    public async Task El_403_es_un_ProblemDetails_sin_redireccion()
    {
        using var nivel1 = await ClientePara(Quien.Nivel1);

        var (_, respuesta, _) = await PedirAsync(nivel1, HttpMethod.Post, "/api/tramos", AltaValida);

        Assert.That(respuesta.Headers.Location, Is.Null, "una API no manda a una página de «acceso denegado»");
        Assert.That(respuesta.Content.Headers.ContentType?.MediaType, Is.EqualTo("application/problem+json"));
    }

    // La autorización no es validación de negocio: corre antes. Al nivel 1 se le responde 403 sin mirar el cuerpo;
    // el mismo cuerpo, con el nivel 2, llega a la validación y recibe su 400 o su 422.
    [TestCase("""{"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}""", 422,
        TestName = "La_autorizacion_va_antes_que_la_validacion(ruta que no existe)")]
    [TestCase("""{"codigo":"RX12","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}""", 422,
        TestName = "La_autorizacion_va_antes_que_la_validacion(código fuera del diccionario)")]
    [TestCase("""{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}""", 400,
        TestName = "La_autorizacion_va_antes_que_la_validacion(falta un dato)")]
    public async Task La_autorizacion_va_antes_que_la_validacion(string cuerpo, int delNivel2)
    {
        using var nivel1 = await ClientePara(Quien.Nivel1);
        using var nivel2 = await ClientePara(Quien.Nivel2);

        TestContext.Out.WriteLine("# Nivel1");
        var (estado1, _, _) = await PedirAsync(nivel1, HttpMethod.Post, "/api/tramos", cuerpo);
        TestContext.Out.WriteLine("# Nivel2");
        var (estado2, _, _) = await PedirAsync(nivel2, HttpMethod.Post, "/api/tramos", cuerpo);

        Assert.That((int)estado1, Is.EqualTo(403));
        Assert.That((int)estado2, Is.EqualTo(delNivel2));
    }

    [Test]
    public async Task La_sesion_no_pide_nivel_la_cubre_la_politica_de_respaldo()
    {
        // GET /api/cuentas/sesion no lleva política de nivel: cualquier cuenta identificada recibe 200.
        using var nivel1 = await ClientePara(Quien.Nivel1);

        var (estado, _, cuerpo) = await PedirAsync(nivel1, HttpMethod.Get, "/api/cuentas/sesion");

        Assert.That((int)estado, Is.EqualTo(200));
        Assert.That(cuerpo, Does.Contain(DeConsulta));
    }
}
```

**Cómo se corre** (`SALIDA.md`, «Qué se corrió» y pasos 1, 4 y 5). La base y el SDK, en contenedores, desde la raíz del repositorio de guías; dentro del SDK, la compilación y las pruebas de la matriz (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run -d --rm --name ej-n3-11-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

docker run --rm -it --network container:ej-n3-11-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

dotnet tool restore
dotnet build EJ-N3.11-Politicas-Por-Nivel.slnx -v q -nologo
export ConnectionStrings__TramosPruebas="Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias"
dotnet test tests/EJ-N3.11.Tramos.WebAPI.Tests --no-build --filter "FullyQualifiedName~MatrizNivelPorOperacionTests|FullyQualifiedName~SeguroPorDefectoTests|FullyQualifiedName~PrimerAdministradorTests|FullyQualifiedName~DocumentoDeLaSesionTests" --logger "console;verbosity=normal"

docker stop ej-n3-11-pg  # al terminar
```

**Lo que salió** (paso 5 de `SALIDA.md`, extracto: las líneas del alta y de la autorización antes que la validación, tal cual):

```text
# Dar de alta un tramo · Nivel1
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-82d7b5e473a9714c4333b08a682a8120-b2864c87334de593-00"}


  Passed Consultar_un_tramo(Nivel1,200) [343 ms]
  Passed Consultar_un_tramo(Nivel2,200) [370 ms]
  Passed Consultar_un_tramo(SinIdentificar,401) [251 ms]
  Passed Dar_de_alta_un_tramo(Nivel1,403) [340 ms]
# Dar de alta un tramo · Nivel2
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 201 Created
< Location: http://localhost/api/tramos/cfc0ba10-90d6-4808-82bc-4db94d264e78


# Dar de alta un tramo · SinIdentificar
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 401 Unauthorized
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-6d0b096ebb2d6998d8c2a20dc3a59f4a-0c6027d2000ca20c-00"}


> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-b175eef1a8ce9e0d73d9069d08d38269-a312202f3f894202-00"}


# Nivel1
> POST /api/tramos
> {"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-646f33125b7a96dde54d05e46299c7fa-82bc6c0f15ba33cf-00"}

# Nivel2
> POST /api/tramos
> {"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La ruta RN1234 no existe.","traceId":"00-d07fc85873a531e535788d2a6ee5ad85-818466b4aed60fbc-00"}


# Nivel1
> POST /api/tramos
> {"codigo":"RX12","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-f0d349bc89c9d165c1f33f154fa797f9-947e749a88002664-00"}

# Nivel2
> POST /api/tramos
> {"codigo":"RX12","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo «RX12» no tiene el formato esperado: RN, RH o RI, cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).","traceId":"00-27ab8a487b03385073818d4125f68128-2a52eec305358d16-00"}


  Passed Dar_de_alta_un_tramo(Nivel2,201) [328 ms]
  Passed Dar_de_alta_un_tramo(SinIdentificar,401) [267 ms]
  Passed El_403_es_un_ProblemDetails_sin_redireccion [284 ms]
  Passed La_autorizacion_va_antes_que_la_validacion(ruta que no existe) [411 ms]
  Passed La_autorizacion_va_antes_que_la_validacion(código fuera del diccionario) [375 ms]
# Nivel1
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-91d33e00217ee8979534e00a0d77993d-8ecf5295d1b2d57f-00"}

# Nivel2
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}
< 400 Bad Request
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"ProgresivaDestinoKm":["The ProgresivaDestinoKm field is required."]},"traceId":"00-74f71c4144c208353004977c6b87a01b-aa7a566fce23a34d-00"}


```

El 403 sale en `application/problem+json` y sin `Location`: el evento `OnRedirectToAccessDenied` que EJ-N3.9 dejó configurado sin poder medirlo ([U-N3.3](#u-n3-3), [T-N3.3.1](#t-n3-3-1), «Lo que no se midió todavía») queda medido aquí. Y la autorización corre antes que la validación: con una ruta que no existe (`RN1234`), con un código fuera del diccionario (`RX12`) o con un dato que falta, el nivel 1 recibe 403 y el nivel 2, 422 o 400. Una prueba que mandara un cuerpo inválido para «probar el 403» no distinguiría las dos cosas.

**Falla provocada: el alta sin su política de nivel** (paso 6). Se borra la línea `[Authorize(Policy = Politicas.AltaYModificacion)]`:

```text
$ sed -i /\[Authorize(Policy = Politicas.AltaYModificacion)\]/d src/EJ-N3.11.Tramos.WebAPI/Controllers/TramosController.cs
[rc=0]
$ diff /tmp/TramosController.cs.original src/EJ-N3.11.Tramos.WebAPI/Controllers/TramosController.cs
39d38
<     [Authorize(Policy = Politicas.AltaYModificacion)]
[rc=1]
(…)
# Dar de alta un tramo · Nivel1
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 201 Created
< Location: http://localhost/api/tramos/82c91d03-a38b-4dd1-b896-3676c98e21e1


  Failed Dar_de_alta_un_tramo(Nivel1,403) [2 s]
  Error Message:
     Assert.That((int)estado, Is.EqualTo(esperado))
  Expected: 403
  But was:  201
(…)
# Nivel1
> POST /api/tramos
> {"codigo":"RX12","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"El código de tramo «RX12» no tiene el formato esperado: RN, RH o RI, cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).","traceId":"00-269b2b1422f737fe1cbf1f4fe509e51f-8b87d9b4fc0cf661-00"}
(…)
  Failed La_autorizacion_va_antes_que_la_validacion(ruta que no existe) [374 ms]
  Error Message:
     Assert.That((int)estado1, Is.EqualTo(403))
  Expected: 403
  But was:  422
(…)
Total tests: 6
     Passed: 2
     Failed: 4
```

La orden que la pone en rojo y la que la deshace (`SALIDA.md`, paso 6):

```bash
dotnet test tests/EJ-N3.11.Tramos.WebAPI.Tests --filter "FullyQualifiedName~Dar_de_alta_un_tramo|FullyQualifiedName~La_autorizacion_va_antes_que_la_validacion" --logger "console;verbosity=normal" -v q
cp /tmp/TramosController.cs.original src/EJ-N3.11.Tramos.WebAPI/Controllers/TramosController.cs
```

Compila, arranca y el nivel 1 **escribe**: 201, y el tramo queda en la base. Con un código fuera del diccionario, el nivel 1 llega a la validación y recibe 422 en lugar de 403. Nada avisa: lo detecta sólo la prueba de la celda del 403. Las líneas marcadas `(…)` se omitieron aquí; están completas en `SALIDA.md`.

**EJ-N1.22, tercer caso (AC, con `SALIDA.md`): la autorización antes que la autenticación.** Viene de [T-N1.10.7](#t-n1-10-7)<!-- etapa 6 -->, donde se presentó con una autenticación de juguete: un encabezado `X-Usuario` que manda el nombre (ILUSTRATIVO, no es seguridad), con `ana` y `beto` como usuarios inventados. Demuestra que el pipeline corre en el orden en que se escribió. Precondiciones: las de EJ-N1.22 (el SDK 10.0.403, sin base). Resultado esperado: con `UseAuthorization()` antes de `UseAuthentication()`, compila y arranca, pero `ana` y `beto` reciben 401 aunque mandan su usuario, en Development y en Production. Dónde: `Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md`, «Falla 3» (corrida del 2026-12-09, la segunda con el mismo código: los tres casos dieron lo mismo), en la revisión `aa7a889`. El código de EJ-N1.22 está transcripto en [U-N1.10](#u-n1-10)<!-- etapa 6 -->; aquí va lo que salió:

```text
### Falla 3: autorización antes de autenticación (se invierte el orden de las dos líneas)
$ sed -i s|^app.UseAuthentication(); |app.UseAUTORIZACION(); |; s|^app.UseAuthorization(); |app.UseAuthentication();|; s|^app.UseAUTORIZACION(); |app.UseAuthorization(); | src/EJ-N1.22.Arranque/Program.cs
[rc=0]
$ diff /tmp/Program.cs.original src/EJ-N1.22.Arranque/Program.cs
23,24c23,24
< app.UseAuthentication();                                   // Falla 3: estas dos líneas,
< app.UseAuthorization();                                    //          en el orden inverso
---
> app.UseAuthorization();                                   // Falla 3: estas dos líneas,
> app.UseAuthentication();                                   //          en el orden inverso
[rc=1]
$ dotnet build EJ-N1.22-Errores-De-Arranque.slnx -v q -clp:NoSummary

Build succeeded.
    0 Warning(s)
    0 Error(s)

Time Elapsed 00:00:01.27
[rc=0]

#### Falla 3 en Development
$ cd src/EJ-N1.22.Arranque && ASPNETCORE_ENVIRONMENT=Development dotnet run --no-build --urls http://localhost:5000 > /tmp/app.log 2>&1 &
(la app responde en http://localhost:5000)
$ ./pedidos.sh
ana    POST /tramos ->  [401]
beto   POST /tramos ->  [401]
-      POST /tramos ->  [401]
-      GET /tramos -> [] [200]
[rc=0]
```

La autorización miró al usuario antes de que la autenticación lo armara, lo encontró anónimo y respondió 401. `GET /tramos`, que no pide autorización, siguió respondiendo 200: la falla cierra lo marcado, pero no abre nada.

**Con identidad de verdad, el mismo error borra el 403** (EJ-N3.11, paso 8). Se pasa `app.UseAuthentication();` después de `app.UseAuthorization();`:

```text
$ sed -i /^app.UseAuthentication();/{h;d};/^app.UseAuthorization();/G src/EJ-N3.11.Tramos.WebAPI/Program.cs
[rc=0]
$ diff /tmp/Program.cs.original src/EJ-N3.11.Tramos.WebAPI/Program.cs
87d86
< app.UseAuthentication();     // lee la cookie, si viene: arma quién es, con su rol
88a88
> app.UseAuthentication();     // lee la cookie, si viene: arma quién es, con su rol
[rc=1]
(…)
  Failed Dar_de_alta_un_tramo(Nivel1,403) [408 ms]
  Error Message:
     Assert.That((int)estado, Is.EqualTo(esperado))
  Expected: 403
  But was:  401
(…)
  Failed La_sesion_no_pide_nivel_la_cubre_la_politica_de_respaldo [400 ms]
  Error Message:
     Assert.That((int)estado, Is.EqualTo(200))
  Expected: 200
  But was:  401
(…)
Total tests: 14
     Passed: 4
     Failed: 10
```

La orden que la pone en rojo y la que la deshace (`SALIDA.md`, paso 8):

```bash
dotnet test tests/EJ-N3.11.Tramos.WebAPI.Tests --filter "FullyQualifiedName~MatrizNivelPorOperacionTests" --logger "console;verbosity=normal" -v q
cp /tmp/Program.cs.original src/EJ-N3.11.Tramos.WebAPI/Program.cs
```

Diez de catorce en rojo: todo lo que pide política responde 401, aun a las cuentas con nivel; el nivel 2 no da de alta y el nivel 1 recibe 401 en lugar de 403. Las cuatro en verde son las tres de quien no se identificó, que esperan 401, y la del formato del rechazo (parte 6). Development no avisa: compila con 0 errores.

**EJ-N3.10 (Ext pendiente; ruta y revisión: A CONSTRUIR, al publicarse).** Es el controlador de productos de la solución `RestApiJwt` del laboratorio Lab-Documentos: lectura para cualquier autenticado (`[Authorize] // lectura: cualquier usuario autenticado`) y escritura con una política que exige el rol `Admin` (`[Authorize(Policy = Policies.ProductsWrite)] // escritura: exige rol Admin (si no, 403)`), registrada con `AddAuthorizationBuilder().AddPolicy(Policies.ProductsWrite, policy => policy.RequireRole(Roles.Admin))`, con una captura de `curl` donde un lector recibe 403 al crear. Todavía no está publicado en el repositorio público del laboratorio, así que nada de esto se puede comprobar hoy: queda SIN VERIFICAR para el lector hasta que se publique. Se cita porque tiene la misma forma que EJ-N3.11 (lectura frente a escritura = nivel 1 frente a nivel 2) en otro dominio y con token Bearer en lugar de cookie.

#### 5. Preguntas guía

- ¿Qué requisitos tiene la política de escritura del tramo, y qué pasa si se le agrega otro con `.RequireRole(...)` encadenado en lugar de sumar el rol a la lista?
  *Pista:* [T-N3.4.1, parte 2](#t-n3-4-1), la pregunta de los roles; en la parte 4, las políticas de `Program.cs` y «Cómo se leen las líneas de este tema».
- Una acción tiene `[Authorize(Policy = "Lectura")]` en la clase y `[Authorize(Policy = "AltaYModificacion")]` en el método: ¿qué tiene que cumplir una cuenta para ejecutarla? Comprobalo con la celda del nivel 1 en el paso 5.
  *Pista:* [T-N3.4.1, parte 2](#t-n3-4-1), la pregunta del atributo `[Authorize]`; en la parte 4, `TramosController.cs` y «Lo que salió» (paso 5).
- Te pasan una prueba del 403 que manda un tramo con la ruta `RN1234`, que no existe. ¿Qué afirma de verdad? ¿Qué pasaría con ella si se borra la política del alta (paso 6)?
  *Pista:* en la parte 4 de [T-N3.4.1](#t-n3-4-1), `MatrizNivelPorOperacionTests.cs` (la prueba de la autorización antes que la validación) y la falla del paso 6.
- ¿Cuándo no aplica? Cuando el rechazo no depende de quién llama sino del dato: una ruta que no existe o un código fuera del diccionario son 422, no 403. Y `[Authorize]` sin nombre alcanza cuando la operación sólo pide una persona identificada, sin nivel: la política por defecto pide eso y nada más (*Policy-based authorization*).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La acción pregunta `if (User.IsInRole("Carga"))` adentro, en cada método | La acción lleva `[Authorize(Policy = Politicas.AltaYModificacion)]` y la regla vive en `Program.cs` |
| Las acciones piden roles (`[Authorize(Roles = "Carga,Administrador")]`) y cada una repite la lista | Las acciones piden una política con el nombre de lo que permite; la política dice qué roles la cumplen |
| El 403 se prueba con un cuerpo inválido | El 403 se prueba con un cuerpo válido, y la misma prueba afirma que el 201 escribe y el 403 no |
| Un dato fuera del diccionario responde 403 | Responde 422: la autorización no es validación de negocio (`TAUTH`<!-- etapa 6: TAUTH:L46 -->) |
| `UseAuthorization()` antes de `UseAuthentication()` | Primero se arma la identidad, después se decide |

**Antipatrones.** Resolver los niveles acumulativos dándole dos roles a una cuenta (la de carga, también «Consulta»): funciona hasta que alguien le saca uno. Confiar en una prueba que sólo afirma el formato del rechazo: `El_403_es_un_ProblemDetails_sin_redireccion` siguió en verde con la autorización antes que la autenticación (paso 8), porque un 401 también sale en `application/problem+json` y sin `Location`. Esa prueba controla el formato, no el código; el código lo controla la celda. Buscar los 403 en el registro: con la categoría `Microsoft.AspNetCore` en `Warning`, como en el `appsettings.json` del ejemplo, los rechazos de la autorización no aparecen (`SALIDA.md`, «Lo que sirve a quien escribe»).

**Puntos clave.**
- La autorización decide qué puede hacer una identidad que ya existe: sin identidad, 401; con identidad que no alcanza, 403.
- Una política es un conjunto de requisitos con nombre; todos tienen que cumplirse, y varias marcas sobre una acción se suman.
- Varios roles dentro de un `RequireRole` se combinan con «o».
- La autorización corre antes que la acción y antes que la validación: un 403 no mira el cuerpo, y un 422 sólo lo recibe quien tiene permiso.
- `UseAuthentication()` va antes que `UseAuthorization()`; al revés, desaparece el 403 y nada avisa.

#### 7. Anexo

Plantilla comentada de una política por columna, en `Program.cs`:

```csharp
builder.Services.AddAuthorizationBuilder()
    // ¿Qué permite esta columna de la matriz? El nombre dice qué, no a quién.
    // ¿Qué roles la cumplen? Si los niveles son acumulativos, todos los de arriba también.
    .AddPolicy(Politicas.Lectura, politica => politica.RequireRole(Politicas.QuienesLeen))
    .AddPolicy(Politicas.AltaYModificacion, politica => politica.RequireRole(Politicas.QuienesCargan));
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Nombre de la política | ¿Qué operación permite, dicho como verbo del caso? |
| Requisitos | ¿Qué tiene que cumplir quien llama? ¿Todos a la vez (requisitos encadenados) o uno de varios (roles en la misma lista)? |
| Dónde se aplica | ¿En la clase (todas sus acciones) o en una acción? ¿Qué suma con la de la clase? |
| Prueba | ¿Qué celda de la matriz la pone en rojo si se borra la marca? |

**Lista de verificación.**
- [ ] Cada acción que escribe tiene una política de nivel, además de la de la clase.
- [ ] Ninguna acción compara roles en su código.
- [ ] El 403 tiene prueba con un cuerpo válido, y la prueba afirma que no se escribió nada.
- [ ] Un dato inválido con permiso da 422 o 400, nunca 403.
- [ ] `UseAuthentication()` está antes que `UseAuthorization()`.

**Fuentes.** [Microsoft Learn, *Policy-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies?view=aspnetcore-10.0) (actualizada el 2026-12-08; consultada el 2026-12-09); [Microsoft Learn, *Role-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/roles?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [Microsoft Learn, *Resource-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-10.0) (actualizada el 2026-12-08; consultada el 2026-12-09); [Spring Security 7.2.0, *Method Security*](https://docs.spring.io/spring-security/reference/servlet/authorization/method-security.html) (consultada el 2026-12-09); `TAUTH`, [Lab-Documentos, *Autenticación y autorización*, en `19fa5b9`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md), L46; `Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md` (2026-12-09); `01-Marco-De-Referencia/Caso-De-Estudio.md` §6.

<a id="t-n3-4-2"></a>
### T-N3.4.2 Seguro por defecto

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.11 (AC, construido; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A que un endpoint nuevo, que nadie marcó, pida sesión igual; a marcar a propósito lo que es público; y a comprobar las dos cosas con pruebas que no dependen de acordarse.

**Qué se necesita.** [T-N3.4.1](#t-n3-4-1) y el `Program.cs` de EJ-N3.11.

Las marcas de [T-N3.4.1](#t-n3-4-1) protegen lo que alguien marcó. El problema es lo que nadie marcó: un controlador nuevo, una acción que se agregó apurado. De fábrica, ASP.NET Core lo deja pasar. Esta sección muestra la línea que cambia eso, la política de respaldo, que la API del tramo tiene desde [U-N3.2](#u-n3-2); mide qué pasa sin ella, y deja una prueba que obliga a decir, endpoint por endpoint, qué es público a propósito.

#### 2. Definición

**¿Qué protege a un endpoint que nadie marcó, ni para pedir permiso ni para dejarlo abierto?**

**Respuesta: la política de respaldo (*fallback policy*), que se aplica a todo endpoint sin metadatos de autorización; de fábrica es `null` y no pide nada.**

Microsoft lo escribe como una tabla: sin metadatos, «The AuthorizationOptions.FallbackPolicy is used, if it's configured. By default, the fallback policy is `null`, so authorization isn't required»; y recomienda, para una aplicación donde casi todo pide sesión, una política de respaldo que exija usuario identificado: «This secure-by-default approach protects newly added endpoints that don't specify authorization metadata» (*Policy-based authorization*, «Require global user authentication»). En EJ-N3.11 es la línea `.SetFallbackPolicy(new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build())`. **Qué no es:** la política por defecto. La por defecto (*default policy*) es la que usa `[Authorize]` sin nombre; la de respaldo es la que se usa cuando no hay ninguna marca: «The fallback policy, not the default policy, applies to endpoints that don't specify authorization metadata» (*Policy-based authorization*). En [U-N3.2](#u-n3-2) y [U-N3.3](#u-n3-3) la misma política aparece como «la política por omisión», escrita como `opciones.FallbackPolicy = …` dentro de `AddAuthorization`; aquí es la misma política, escrita con `SetFallbackPolicy`. Su nombre en .NET es `FallbackPolicy`, y en esta guía se llama «de respaldo»; «por defecto» queda para `DefaultPolicy`. **Tampoco es una política de nivel:** sólo pide que la persona esté identificada; no distingue el nivel 1 del 2.

**¿Cómo se deja abierto, a propósito, lo que tiene que funcionar antes de que la persona ingrese?**

**Respuesta: con `[AllowAnonymous]` o `.AllowAnonymous()` sobre ese endpoint, y con nada más.**

Resuelve el ingreso: si `POST /api/cuentas/ingreso` pidiera sesión, nadie podría ingresar. Microsoft: «Apply `[AllowAnonymous]` or call `AllowAnonymous()` for endpoints that are intentionally public» (*Policy-based authorization*). En EJ-N3.11 hay tres: el ingreso, `GET /capas` y, en desarrollo, el documento OpenAPI. **Qué no es:** quitar la política de respaldo para que algo funcione. Eso abre todo lo no marcado, no sólo lo que se quería abrir (parte 4, falla del paso 7).

```mermaid
flowchart TD
  E[Endpoint] --> M{¿Tiene marca?}
  M -->|AllowAnonymous| PUB[Público, a propósito]
  M -->|Authorize con política| POL[Esa política]
  M -->|ninguna| FB{¿Hay política de respaldo?}
  FB -->|sí| SES[Pide sesión: 401 sin cookie]
  FB -->|no: null| AB[Abierto a cualquiera]
```

**Lo que no cubre.** La política de respaldo actúa en el middleware de autorización: «Static files served by static file middleware before the authorization middleware aren't protected by the fallback policy» (*Policy-based authorization*). La API del tramo no sirve archivos estáticos; el panel sí (sus `.css` y `.js` de `wwwroot`), y los que se sirvan antes del middleware de autorización quedan fuera de esta red. El artefacto que deja esta sección, la lista de lo público a propósito, es el que usa la pregunta siguiente: ¿qué nivel pide cada operación que no es pública? ([T-N3.4.3](#t-n3-4-3)).

Términos de apoyo: política de respaldo, endpoint público a propósito, metadatos de autorización.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La consulta y el alta del tramo están marcadas; la sesión y la salida, no, y las cubre la política de respaldo | C3: lo mismo en el compromiso y en los Bloques 1 y 2 |
| E2 | El endpoint del bacheo, cuando se publique, pide sesión aunque alguien se olvide de marcarlo | — |
| E3 | No aplica: QGIS no pasa por la API | — |
| E4 | En otra computadora, la red viaja en el código: no depende de una configuración que alguien tenga que acordarse de copiar | — |
| E5 a E7 | No aplica: ninguno agrega endpoints a esta API | — |

En C1 no hay diferencia: con B o con C, la lista de lo público a propósito es parte del contrato; con C entra en la especificación como requisito.

#### 4. Ejemplos concretos

**EJ-N3.11 (AC, construido; ver la apertura).** Esta sección usa la línea de la política de respaldo (`Program.cs`, línea 71, en [T-N3.4.1](#t-n3-4-1)) y las pruebas del seguro por defecto. Precondiciones: las de la apertura; estas pruebas no piden base. Resultado esperado: la política de respaldo es `DenyAnonymousAuthorizationRequirement`; `GET /api/cuentas/sesion`, que nadie marcó, responde 401 sin cookie; lo público a propósito es exactamente el ingreso, `/capas` y el documento. Dónde: `Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/`, `SALIDA.md` (pasos 5 y 7), en la revisión `aa7a889`.

**`tests/EJ-N3.11.Tramos.WebAPI.Tests/SeguroPorDefectoTests.cs`**, completo. La tercera prueba recorre todos los endpoints de la aplicación y obliga a que la lista de los públicos sea la que está escrita: si mañana alguien marca otro como público, la prueba se pone en rojo hasta que lo agregue aquí, a propósito.

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Authorization.Infrastructure;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.AspNetCore.Routing;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Options;

namespace Tramos.WebAPI.Tests;

/// <summary>
/// Seguro por defecto: un endpoint que nadie marcó pide sesión igual, por la política de respaldo. No piden base: la
/// configuración y la lista de endpoints salen del código, y un pedido sin cookie no llega a la base.
/// </summary>
public class SeguroPorDefectoTests
{
    [Test]
    public async Task La_politica_de_respaldo_pide_usuario_identificado()
    {
        await using var fabrica = new WebApplicationFactory<Program>();
        var opciones = fabrica.Services.GetRequiredService<IOptions<AuthorizationOptions>>().Value;

        TestContext.Out.WriteLine($"FallbackPolicy: {Describir(opciones.FallbackPolicy)}");
        TestContext.Out.WriteLine($"DefaultPolicy:  {Describir(opciones.DefaultPolicy)}");

        Assert.That(opciones.FallbackPolicy, Is.Not.Null, "sin política de respaldo, lo que nadie marcó queda público");
        Assert.That(opciones.FallbackPolicy!.Requirements.OfType<DenyAnonymousAuthorizationRequirement>(), Is.Not.Empty);
    }

    [Test]
    public async Task Un_endpoint_que_nadie_marco_responde_401_sin_cookie()
    {
        // GET /api/cuentas/sesion no tiene [Authorize] ni [AllowAnonymous]: lo cubre sólo la política de respaldo.
        // Su controlador pide la base para construirse, aunque la acción no la usa: se le da una cadena que nunca se
        // abre. Así, si el pedido pasara la autorización, la respuesta sería la de la acción y no un 500 por la base.
        await using var fabrica = new WebApplicationFactory<Program>().WithWebHostBuilder(web =>
            web.UseSetting("ConnectionStrings:Tramos", "Host=localhost;Database=no_se_abre"));
        using var anonimo = fabrica.CreateClient(new WebApplicationFactoryClientOptions { HandleCookies = false, AllowAutoRedirect = false });

        var respuesta = await anonimo.GetAsync("/api/cuentas/sesion");
        TestContext.Out.WriteLine($"GET /api/cuentas/sesion, sin cookie -> {(int)respuesta.StatusCode}");
        TestContext.Out.WriteLine(await respuesta.Content.ReadAsStringAsync());

        Assert.That((int)respuesta.StatusCode, Is.EqualTo(401));
    }

    [Test]
    public async Task Cada_endpoint_publico_lo_es_a_proposito()
    {
        await using var fabrica = new WebApplicationFactory<Program>();
        var endpoints = fabrica.Services.GetRequiredService<EndpointDataSource>().Endpoints.OfType<RouteEndpoint>()
            .Select(e => (
                Ruta: $"{string.Join(",", e.Metadata.GetMetadata<IHttpMethodMetadata>()?.HttpMethods ?? ["*"])} /{e.RoutePattern.RawText!.TrimStart('/')}",
                Publico: e.Metadata.GetMetadata<IAllowAnonymous>() is not null,
                Politicas: e.Metadata.GetOrderedMetadata<IAuthorizeData>().Select(a => a.Policy ?? "(por defecto)").ToList()))
            .OrderBy(e => e.Ruta, StringComparer.Ordinal)
            .ToList();

        foreach (var e in endpoints)
            TestContext.Out.WriteLine($"{e.Ruta,-32} {(e.Publico ? "público, a propósito" : e.Politicas.Count > 0 ? string.Join(" + ", e.Politicas) : "sin marcar: la política de respaldo")}");

        // Si mañana alguien marca otro endpoint como público, esta lista lo obliga a decirlo aquí.
        Assert.That(endpoints.Where(e => e.Publico).Select(e => e.Ruta), Is.EquivalentTo(new[]
        {
            "GET /capas",
            "GET /openapi/{documentName}.json",
            "POST /api/cuentas/ingreso",
        }));
    }

    private static string Describir(AuthorizationPolicy? politica) => politica is null
        ? "null"
        : string.Join(", ", politica.Requirements.Select(r => r.GetType().Name));
}
```

En esta prueba, el rótulo «(por defecto)» marca un `[Authorize]` sin nombre de política: es la política por defecto (`DefaultPolicy`), no la de respaldo. Lo que no lleva ninguna marca sale como «sin marcar: la política de respaldo».

La orden del paso 5 (con los contenedores de «Cómo se corre», en [T-N3.4.1](#t-n3-4-1)):

```bash
dotnet test tests/EJ-N3.11.Tramos.WebAPI.Tests --no-build --filter "FullyQualifiedName~MatrizNivelPorOperacionTests|FullyQualifiedName~SeguroPorDefectoTests|FullyQualifiedName~PrimerAdministradorTests|FullyQualifiedName~DocumentoDeLaSesionTests" --logger "console;verbosity=normal"
```

**Lo que salió** (paso 5, extracto): la lista de endpoints con su marca, y las dos políticas.

```text
GET /api/cuentas/sesion          sin marcar: la política de respaldo
GET /api/tramos                  Lectura
GET /api/tramos/{id:guid}        Lectura
GET /capas                       público, a propósito
GET /openapi/{documentName}.json público, a propósito
POST /api/cuentas/ingreso        público, a propósito
POST /api/cuentas/salida         sin marcar: la política de respaldo
POST /api/tramos                 Lectura + AltaYModificacion
(…)
FallbackPolicy: DenyAnonymousAuthorizationRequirement
DefaultPolicy:  DenyAnonymousAuthorizationRequirement
(…)
GET /api/cuentas/sesion, sin cookie -> 401
```

**Falla provocada: sin política de respaldo** (paso 7). Se borra la línea `.SetFallbackPolicy(…)`:

```text
$ sed -i /\.SetFallbackPolicy(/d src/EJ-N3.11.Tramos.WebAPI/Program.cs
[rc=0]
$ diff /tmp/Program.cs.original src/EJ-N3.11.Tramos.WebAPI/Program.cs
70d69
<     .SetFallbackPolicy(new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build())
[rc=1]
(…)
FallbackPolicy: null
DefaultPolicy:  DenyAnonymousAuthorizationRequirement
(…)
GET /api/cuentas/sesion, sin cookie -> 200
{"usuario":null}
info: Microsoft.Hosting.Lifetime[0]
      Application is shutting down...

NUnit Adapter 5.0.0.0: Test execution complete
  Passed Cada_endpoint_publico_lo_es_a_proposito [402 ms]
  Failed La_politica_de_respaldo_pide_usuario_identificado [105 ms]
  Error Message:
     sin política de respaldo, lo que nadie marcó queda público
Assert.That(opciones.FallbackPolicy, Is.Not.Null)
  Expected: not null
  But was:  null
(…)
  Failed Un_endpoint_que_nadie_marco_responde_401_sin_cookie [235 ms]
  Error Message:
     Assert.That((int)respuesta.StatusCode, Is.EqualTo(401))
  Expected: 401
  But was:  200
(…)
Total tests: 3
     Passed: 1
     Failed: 2
```

La orden que la pone en rojo y la que la deshace (`SALIDA.md`, paso 7):

```bash
dotnet test tests/EJ-N3.11.Tramos.WebAPI.Tests --filter "FullyQualifiedName~SeguroPorDefectoTests" --logger "console;verbosity=normal" -v q
cp /tmp/Program.cs.original src/EJ-N3.11.Tramos.WebAPI/Program.cs
```

Sin la línea, la política de respaldo es `null` y `GET /api/cuentas/sesion`, que nadie marcó, **responde 200** a quien no se identificó, con `{"usuario":null}`. La falla abre: no da un error, deja pasar. La lista de lo público a propósito sigue en verde, porque los metadatos no cambiaron; por eso hacen falta las dos pruebas, la de la configuración y la del pedido. Las operaciones del tramo tienen su marca, y según la tabla de Microsoft una política con nombre se usa «instead of the fallback policy» (*Policy-based authorization*): la red sólo cuenta en lo que nadie marcó. Este paso no corrió las pruebas de la matriz, así que eso no está medido aquí.

#### 5. Preguntas guía

- ¿Qué endpoints de tu API quedarían abiertos si se borra la política de respaldo? Escribí la lista antes de correr la prueba de los endpoints y compará con el paso 5.
  *Pista:* en la parte 4 de [T-N3.4.2](#t-n3-4-2), «Lo que salió» (paso 5): la marca de cada endpoint; y la falla del paso 7.
- ¿Qué endpoints son públicos a propósito, y por qué cada uno? ¿Alguno lo es sólo en desarrollo?
  *Pista:* [T-N3.4.2, parte 2](#t-n3-4-2), «¿Cómo se deja abierto, a propósito…?»; la lista del paso 5 en la parte 4, y el `Program.cs` de [T-N3.4.1, parte 4](#t-n3-4-1).
- Leyendo una prueba ajena del seguro por defecto: ¿mira la configuración, el pedido o los dos? ¿Pasaría con la falla del paso 7?
  *Pista:* `SeguroPorDefectoTests.cs`, en la parte 4 de [T-N3.4.2](#t-n3-4-2): qué mira cada una de sus pruebas; y la falla del paso 7.
- ¿Cuándo no aplica? En una aplicación donde casi todo es público (un sitio de lectura abierta), la política de respaldo que pide sesión obligaría a marcar `AllowAnonymous` casi en todo; Microsoft la recomienda «For a server-side app where most or all endpoints require authentication» (*Policy-based authorization*). Y no cubre lo que se sirve antes del middleware de autorización, como los archivos estáticos.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Sin política de respaldo, y una marca en cada controlador «para no olvidarse» | Política de respaldo con usuario identificado, y marcas sólo donde hace falta un nivel |
| Para que el ingreso funcione, se quita la política de respaldo | El ingreso lleva `[AllowAnonymous]`, y es lo único público junto con lo que se lista |
| Ninguna prueba dice qué es público | Una prueba lista lo público a propósito y se pone en rojo si cambia |

**Antipatrones.** Confundir la política por defecto con la de respaldo y configurar la que no se usa. Marcar un controlador entero `[AllowAnonymous]` para abrir una sola acción. Probar el seguro por defecto sólo con un endpoint marcado: un endpoint con `[Authorize]` usa la política por defecto y no la de respaldo (*Policy-based authorization*), así que esa prueba no puede detectar la falla del paso 7 (criterio de esta guía, por la tabla de Microsoft; no se midió).

**Puntos clave.**
- De fábrica, un endpoint sin marcas no pide nada: la política de respaldo es `null`.
- Con una política de respaldo que pide usuario identificado, lo que nadie marcó pide sesión.
- Lo público se marca a propósito con `AllowAnonymous`, y una prueba lo lista.
- La política de respaldo no ve lo que se sirve antes del middleware de autorización.

#### 7. Anexo

**La lista de lo público a propósito.** Sin archivo propio: se llena aquí, una fila por endpoint público.

| Campo | Pregunta que lo completa |
| --- | --- |
| Endpoint | ¿Qué verbo y qué ruta? |
| Por qué es público | ¿Qué deja de funcionar si pide sesión? (el ingreso: nadie podría ingresar) |
| Desde cuándo y hasta cuándo | ¿Es público siempre o sólo en desarrollo, como el documento OpenAPI? |
| Qué expone | ¿Qué devuelve a quien no se identificó? ¿Algún dato del caso? |
| Prueba | ¿Qué prueba lo lista, y cuál se pone en rojo si alguien agrega otro? |

**Lista de verificación.**
- [ ] La política de respaldo pide usuario identificado (la prueba lee `FallbackPolicy`).
- [ ] Un endpoint sin marcar responde 401 sin cookie (la prueba hace el pedido).
- [ ] Lo público a propósito está listado en una prueba, con su motivo.
- [ ] Ningún controlador entero es `[AllowAnonymous]` para abrir una sola acción.

**Fuentes.** [Microsoft Learn, *Policy-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies?view=aspnetcore-10.0) (actualizada el 2026-12-08); `Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/SALIDA.md` (2026-12-09).

<a id="t-n3-4-3"></a>
### T-N3.4.3 Niveles como políticas

Marca PPS: esencial (niveles 1 y 2); niveles 3 y 4, sin marca PPS · Escenarios: E1, E2 · Ejemplos: EJ-N3.11 (AC, construido; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer y escribir la matriz nivel × operación del caso, a convertir sus columnas en políticas y sus niveles en roles, y a probarla celda por celda: cada celda con su respuesta, y un 403 en cada fila que escribe.

**Qué se necesita.** [T-N3.4.1](#t-n3-4-1), [T-N3.4.2](#t-n3-4-2) y la matriz de `Caso-De-Estudio.md` §6.

El Plan de Trabajo de la PPS define los niveles del organismo: el 1, «Consulta», con «Solo lectura»; el 2, «Carga de datos», con «Alta y modificación»<!-- etapa 6: PA:L249-L250 -->. Y fija la regla de dónde se comprueban: «Autorización siempre en el servidor», con el contraste del sistema de referencia, que «muestra acciones deshabilitadas que igual se ejecutan»<!-- etapa 6: PA:L255 -->. Esta sección baja esas dos líneas a código: la matriz como documento, los niveles como roles, las columnas como políticas, el primer administrador y las cuentas de ejemplo, y el recorrido con `curl` con una cuenta de cada nivel.

#### 2. Definición

**¿Cómo se convierten «Solo lectura» y «Alta y modificación» en algo que el servidor compruebe?**

**Respuesta: con una matriz nivel × operación escrita antes del código, una política por columna que dice qué niveles la cumplen, y una prueba por celda.**

Resuelve que «quién puede qué» sea un documento que se revisa y no una suma de decisiones sueltas en el código. La matriz del caso está dada en `Caso-De-Estudio.md` §6: una fila por operación, una columna por nivel y otra para quien no se identificó; los niveles son acumulativos («el 2 puede todo lo del 1») y la matriz «vale igual para el panel y para la API, porque el panel pasa por la API». En EJ-N3.11 las columnas se vuelven dos políticas: `Lectura`, que cumplen los niveles 1, 2 y 4, y `AltaYModificacion`, que cumplen el 2 y el 4. **Qué no es:** ocultar el botón en la pantalla. El Plan de Trabajo da el malo con nombre: el sistema de referencia «muestra acciones deshabilitadas que igual se ejecutan»<!-- etapa 6: PA:L255 -->. El bueno es que la API rechace con 403 aunque la pantalla muestre el botón; mostrar u ocultar acciones por nivel es de [U-N4.5](#u-n4-5)<!-- etapa 6 -->, y no protege nada.

**¿Dónde se guarda el nivel de una cuenta, para que llegue al servidor en cada pedido sin consultarlo de nuevo?**

**Respuesta: como un rol del sistema de identidad: la cuenta queda unida a un rol, y al ingresar el rol viaja en la cookie como parte de la identidad.**

Resuelve que la política pueda decidir con lo que ya trae el pedido. En EJ-N3.11 los roles son `Consulta`, `Carga` y `Administrador`, uno por nivel que el caso construye; viven en las tablas `AspNetRoles` y `AspNetUserRoles`, que la migración `Cuentas` de EJ-N3.9 ya traía. **Qué no es:** el nivel acumulado en la cuenta. Una cuenta tiene un solo rol; lo acumulativo va en la política, que lista todos los roles que la cumplen. Darle a la cuenta de carga también el rol de consulta «para que lea» repite la regla en dos lugares.

**¿Qué usuarios que el Plan prevé quedan sin filas en la tabla de permisos del compromiso, y por qué?**

**Respuesta: los niveles 3 y 4: el Plan de Trabajo no los ubica en ningún bloque, y la matriz del caso no les da filas.**

El nivel 3, analista de priorización, figura «Previsto, sin funciones propias (Etapa 2)» (Plan de Trabajo de la PPS)<!-- etapa 6: PA:L251 -->; el 4, administrador, «Por datos iniciales y procedimiento; pantalla en ampliación; resto en Etapas 1 y 2»<!-- etapa 6: PA:L252 -->. En EJ-N3.11 el nivel 4 existe porque el primer arranque crea una cuenta con él, y como los niveles son acumulativos cumple las dos políticas; el 3 no tiene rol. **Qué no es:** una omisión del ejemplo. Es el alcance del caso (`Caso-De-Estudio.md` §6, «Lo que la matriz no cubre en esta versión»); qué hacen el 3 y el 4 lo decide la integración del proyecto.

```mermaid
flowchart LR
  subgraph Matriz
    L[Columna: leer] --> PL[Política Lectura]
    A[Columna: alta y modificación] --> PA[Política AltaYModificacion]
  end
  C1[Cuenta nivel 1<br/>rol Consulta] --> PL
  C2[Cuenta nivel 2<br/>rol Carga] --> PL
  C2 --> PA
  C4[Cuenta nivel 4<br/>rol Administrador] --> PL
  C4 --> PA
```

El artefacto que deja esta sección, la matriz probada celda por celda, es el que usa la pregunta siguiente: el nivel alcanza para dar de alta tramos, pero ¿alcanza para dar de alta **este** tramo? ([T-N3.4.4](#t-n3-4-4)).

Términos de apoyo: nivel de usuario, niveles acumulativos, primer arranque. La matriz nivel × operación ya está en el glosario del caso (`Marco-De-Referencia.md`, sección 9).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las tres filas del tramo que la API publica en este paso: consultar uno, consultar los de una ruta, dar de alta | C3: «Modificar un tramo» espera a que su endpoint se publique; su política ya existe (`AltaYModificacion`) |
| E2 | Las filas del bacheo usan las mismas dos políticas | Sus endpoints no están en esta cadena: sus celdas no se dan por medidas |
| E3 | No aplica: el técnico QGIS no tiene columna; sus permisos son los de su cuenta de base ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->) | Bloques 1 y 2 |
| E4 | En una base vacía, el primer arranque crea los roles y el administrador con el nivel 4; las cuentas de ejemplo, sólo en desarrollo | El directorio de claves compartido entre contenedores, en [U-N6.5](#u-n6-5)<!-- etapa 6 --> |
| E5, E6 | No aplica: fuera del compromiso | — |
| E7 | La matriz se escribe como documento en la tarea 4 del Plan, que pide la «matriz de permisos por cuenta»<!-- etapa 6: PC:L340 -->, antes del código; las políticas llegan después | — |

**En C1.** Con B, la matriz es un entregable de la tarea 4 del Plan<!-- etapa 6: PC:L340 --> y cada fila es un criterio de aceptación de su historia. Con C, la matriz va a la especificación como requisito y la verificación la recorre celda por celda ([U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**EJ-N3.11 (AC, construido; ver la apertura).** Esta sección usa los roles de los niveles, el primer administrador, las cuentas de ejemplo, el 403 en el documento y el recorrido de punta a punta. Precondiciones: las de la apertura; el recorrido, con la base de la aplicación migrada en los dos contextos. Resultado esperado: el registro dice el nivel de cada cuenta creada; con `consulta`, la consulta da 200 y el alta 403; con `carga` y con `admin`, el alta pasa la autorización. Dónde: `Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/`, `SALIDA.md` (pasos 5 y 10), en la revisión `aa7a889`.

**La matriz, en este paso.** La API publica tres operaciones del caso; las demás filas no tienen endpoint todavía y no hay política que probar.

| Operación | Nivel 1 · Consulta | Nivel 2 · Carga | Sin identificar | Prueba |
| --- | --- | --- | --- | --- |
| Consultar un tramo (`GET /api/tramos/{id}`) | 200 | 200 | 401 | `Consultar_un_tramo` |
| Consultar los tramos de una ruta (`GET /api/tramos?ruta=…`) | 200 | 200 | 401 | `Consultar_los_tramos_de_una_ruta` |
| Dar de alta un tramo (`POST /api/tramos`) | 403 | 201 | 401 | `Dar_de_alta_un_tramo` |

Las nueve celdas salieron así en el paso 5 de `SALIDA.md` ([T-N3.4.1](#t-n3-4-1), parte 4).

**`src/EJ-N3.11.Tramos.WebAPI/Cuentas/RolesDeLosNiveles.cs`**, completo. Crea los roles que falten y une una cuenta a su rol. Lo usan el primer arranque, las cuentas de ejemplo y las pruebas.

```csharp
using Microsoft.AspNetCore.Identity;
using Tramos.Contracts.Cuentas;

namespace Tramos.WebAPI.Cuentas;

/// <summary>
/// Los niveles viven en la base de cuentas como roles de Identity (la tabla AspNetRoles, que la migración «Cuentas»
/// ya trae), y cada cuenta queda unida a uno (AspNetUserRoles). Estos dos pasos los usan el primer arranque, las
/// cuentas de ejemplo y las pruebas.
/// </summary>
public static class RolesDeLosNiveles
{
    /// <summary>Crea los roles de <see cref="Niveles.Todos"/> que falten. Pide un proveedor con ámbito.</summary>
    public static async Task CrearSiFaltanAsync(IServiceProvider servicios)
    {
        var roles = servicios.GetRequiredService<RoleManager<IdentityRole>>();
        foreach (var rol in Niveles.Todos)
            if (!await roles.RoleExistsAsync(rol))
                Comprobar(await roles.CreateAsync(new IdentityRole(rol)), $"el rol {rol}");
    }

    /// <summary>Crea una cuenta con su clave y la une a un rol. Si Identity rechaza algo, lanza con sus mensajes.</summary>
    public static async Task CrearCuentaAsync(UserManager<IdentityUser> cuentas, string usuario, string clave, string nivel)
    {
        var cuenta = new IdentityUser(usuario);
        Comprobar(await cuentas.CreateAsync(cuenta, clave), $"la cuenta «{usuario}»");
        Comprobar(await cuentas.AddToRoleAsync(cuenta, nivel), $"el nivel de «{usuario}»");
    }

    private static void Comprobar(IdentityResult resultado, string que)
    {
        if (!resultado.Succeeded)
            throw new InvalidOperationException($"No se pudo crear {que}: "
                + string.Join(" ", resultado.Errors.Select(e => e.Description)));
    }
}
```

**`src/EJ-N3.11.Tramos.WebAPI/Cuentas/PrimerAdministrador.cs`**, lo que cambia frente a EJ-N3.9 (el archivo completo está en [U-N3.3](#u-n3-3), [T-N3.3.3](#t-n3-3-3)): la cuenta inicial se crea con el nivel 4, y antes se crean los roles.

```diff
--- EJ-N3.9-Ingreso-Panel/src/EJ-N3.9.Tramos.WebAPI/Cuentas/PrimerAdministrador.cs
+++ EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.WebAPI/Cuentas/PrimerAdministrador.cs
@@ -1,12 +1,13 @@
 using Microsoft.AspNetCore.Identity;
+using Tramos.Contracts.Cuentas;
 
 namespace Tramos.WebAPI.Cuentas;
 
 /// <summary>
-/// El primer arranque: si no hay ninguna cuenta y la configuración trae «AdministradorInicial», crea esa cuenta.
-/// El usuario y la clave salen de la configuración (en desarrollo, de las variables de entorno
-/// AdministradorInicial__Usuario y AdministradorInicial__Clave), nunca del repositorio. Si ya hay cuentas, no hace
-/// nada: la clave inicial deja de servir para crear otra. Las demás cuentas las crea quien administra.
+/// El primer arranque: si no hay ninguna cuenta y la configuración trae «AdministradorInicial», crea esa cuenta con
+/// el nivel 4 (Administrador). El usuario y la clave salen de la configuración (en desarrollo, de las variables de
+/// entorno AdministradorInicial__Usuario y AdministradorInicial__Clave), nunca del repositorio. Si ya hay cuentas, no
+/// hace nada: la clave inicial deja de servir para crear otra. Las demás cuentas las crea quien administra.
 /// </summary>
 public static class PrimerAdministrador
 {
@@ -28,14 +29,13 @@
             return false;
         }
 
+        await RolesDeLosNiveles.CrearSiFaltanAsync(ambito.ServiceProvider);
+
         // Identity guarda el hash de la clave, no la clave, y rechaza la que no cumple su política (largo, dígito,
         // mayúscula, minúscula y un signo, por omisión).
-        var resultado = await cuentas.CreateAsync(new IdentityUser(usuario), clave);
-        if (!resultado.Succeeded)
-            throw new InvalidOperationException("No se pudo crear el administrador inicial: "
-                + string.Join(" ", resultado.Errors.Select(e => e.Description)));
+        await RolesDeLosNiveles.CrearCuentaAsync(cuentas, usuario, clave, Niveles.Administrador);
 
-        registro.LogInformation("Se creó la primera cuenta, «{Usuario}».", usuario);
+        registro.LogInformation("Se creó la primera cuenta, «{Usuario}», con el nivel {Nivel}.", usuario, Niveles.Administrador);
         return true;
     }
 }
```

**`src/EJ-N3.11.Tramos.WebAPI/Cuentas/CuentasDeEjemplo.cs`**, completo. Sólo en desarrollo, y sólo si la configuración trae `CuentasDeEjemplo__Clave` (fuera del repositorio, como enseña [U-N3.5](#u-n3-5)): una cuenta de nivel 1 y una de nivel 2 para recorrer la matriz a mano.

```csharp
using Microsoft.AspNetCore.Identity;
using Tramos.Contracts.Cuentas;

namespace Tramos.WebAPI.Cuentas;

/// <summary>
/// Sólo en desarrollo: una cuenta de cada nivel del compromiso, para recorrer la matriz nivel × operación a mano.
/// «consulta» tiene el nivel 1 y «carga», el 2. La clave de las dos sale de la configuración
/// (CuentasDeEjemplo__Clave, fuera del repositorio); sin clave, no se crea nada. Una cuenta que ya existe no se toca.
/// Program.cs la llama sólo si el entorno es Development: en producción las cuentas las crea quien administra.
/// </summary>
public static class CuentasDeEjemplo
{
    public static readonly (string Usuario, string Nivel)[] Cuentas =
    [
        ("consulta", Niveles.Consulta),
        ("carga", Niveles.Carga),
    ];

    /// <summary>Devuelve cuántas cuentas creó.</summary>
    public static async Task<int> CrearSiFaltanAsync(IServiceProvider servicios, IConfiguration configuracion)
    {
        var clave = configuracion["CuentasDeEjemplo:Clave"];
        if (string.IsNullOrEmpty(clave))
            return 0;

        await using var ambito = servicios.CreateAsyncScope();
        var cuentas = ambito.ServiceProvider.GetRequiredService<UserManager<IdentityUser>>();
        var registro = ambito.ServiceProvider.GetRequiredService<ILoggerFactory>().CreateLogger("Tramos.Cuentas");
        await RolesDeLosNiveles.CrearSiFaltanAsync(ambito.ServiceProvider);

        var creadas = 0;
        foreach (var (usuario, nivel) in Cuentas)
        {
            if (await cuentas.FindByNameAsync(usuario) is not null)
                continue;
            await RolesDeLosNiveles.CrearCuentaAsync(cuentas, usuario, clave, nivel);
            registro.LogInformation("Cuenta de ejemplo «{Usuario}», con el nivel {Nivel}.", usuario, nivel);
            creadas++;
        }
        return creadas;
    }
}
```

**`src/EJ-N3.11.Tramos.WebAPI/OpenApi/SeguridadDeCadaOperacion.cs`**, lo que cambia frente a EJ-N3.9 (el *transformer* completo está en [U-N3.3](#u-n3-3)): en cada operación con política de nivel, el documento declara también la respuesta 403.

```diff
--- EJ-N3.9-Ingreso-Panel/src/EJ-N3.9.Tramos.WebAPI/OpenApi/SeguridadDeCadaOperacion.cs
+++ EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.WebAPI/OpenApi/SeguridadDeCadaOperacion.cs
@@ -5,9 +5,10 @@
 namespace Tramos.WebAPI.OpenApi;
 
 /// <summary>
-/// Transformer de operación: en cada operación que pide sesión, agrega el requisito «Sesion» y la respuesta 401.
-/// Sigue la misma regla que la API: todo pide sesión (la política por omisión de Program.cs) salvo lo marcado con
-/// AllowAnonymous. Así el documento dice, operación por operación, lo mismo que la API exige.
+/// Transformer de operación: en cada operación que pide sesión, agrega el requisito «Sesion» y la respuesta 401; en
+/// la que además pide una política por nivel, la respuesta 403. Sigue la misma regla que la API: todo pide sesión (la
+/// política de respaldo de Program.cs) salvo lo marcado con AllowAnonymous. Así el documento dice, operación por
+/// operación, lo mismo que la API exige.
 /// </summary>
 internal sealed class SeguridadDeCadaOperacion : IOpenApiOperationTransformer
 {
@@ -24,6 +25,14 @@
 
         operation.Responses ??= new OpenApiResponses();
         operation.Responses.TryAdd("401", new OpenApiResponse { Description = "Sin identificar: falta la cookie de sesión o no es válida." });
+
+        var politicas = context.Description.ActionDescriptor.EndpointMetadata.OfType<IAuthorizeData>()
+            .Select(a => a.Policy).Where(p => p is not null).Distinct().ToList();
+        if (politicas.Count > 0)
+            operation.Responses.TryAdd("403", new OpenApiResponse
+            {
+                Description = $"Identificado, sin permiso: el nivel de la cuenta no cumple {string.Join(" y ", politicas)}.",
+            });
         return Task.CompletedTask;
     }
 }
```

**`tests/EJ-N3.11.Tramos.WebAPI.Tests/Api/ApiConBase.cs`**, lo que cambia frente a EJ-N3.9: los roles, la segunda cuenta (`consulta`, de nivel 1) y un cliente que ingresa con otra cuenta (`ClienteDe`).

```diff
--- EJ-N3.9-Ingreso-Panel/tests/EJ-N3.9.Tramos.WebAPI.Tests/Api/ApiConBase.cs
+++ EJ-N3.11-Politicas-Por-Nivel/tests/EJ-N3.11.Tramos.WebAPI.Tests/Api/ApiConBase.cs
@@ -11,6 +11,7 @@
 using Tramos.Domain;
 using Tramos.Infrastructure.Persistence;
 using Tramos.Infrastructure.Persistence.Cuentas;
+using Tramos.WebAPI.Cuentas;
 
 namespace Tramos.WebAPI.Tests.Api;
 
@@ -25,14 +26,17 @@
 /// esté puesta. Sin la variable de las pruebas, quedan ignoradas, no fallan. Cada clase que hereda lleva la
 /// categoría «Base».
 ///
-/// La API pide sesión. Cada prueba parte también con una cuenta, «operador», cuya clave se inventa en cada corrida
-/// (no está escrita en ningún lado), y el cliente de las pruebas ingresa con ella: guarda la cookie y la manda sola.
+/// La API pide sesión y nivel. Cada prueba parte también con dos cuentas, cuya clave se inventa en cada corrida (no
+/// está escrita en ningún lado): «operador», de nivel 2 (Carga), y «consulta», de nivel 1 (Consulta). El cliente de
+/// las pruebas ingresa con «operador»: guarda la cookie y la manda sola. ClienteDe(...) ingresa con otra cuenta.
 /// </summary>
 public abstract class ApiConBase
 {
     public const string Variable = "ConnectionStrings__TramosPruebas";
     protected const string Operador = "operador";
     protected static readonly string ClaveDelOperador = $"Prueba-1{Guid.NewGuid():N}";
+    protected const string DeConsulta = "consulta";
+    protected static readonly string ClaveDeConsulta = $"Prueba-1{Guid.NewGuid():N}";
 
     private string _conexion = "";
     private WebApplicationFactory<Program> _fabrica = null!;
@@ -91,16 +95,26 @@
         await tramos.AddAsync(Tramo.Crear(CodigoDeTramo.Crear("RN99990030"), Superficie.NoPavimentada, 12.5m, 20m));
         await db.SaveChangesAsync();
 
-        // Las cuentas, en su esquema, con su propia migración; y la cuenta de las pruebas.
+        // Las cuentas, en su esquema, con su propia migración; los roles de los niveles y las dos cuentas de las pruebas.
         await ambito.ServiceProvider.GetRequiredService<CuentasDbContext>().Database.MigrateAsync();
+        await RolesDeLosNiveles.CrearSiFaltanAsync(ambito.ServiceProvider);
         var cuentas = ambito.ServiceProvider.GetRequiredService<UserManager<IdentityUser>>();
-        var creada = await cuentas.CreateAsync(new IdentityUser(Operador), ClaveDelOperador);
-        Assert.That(creada.Succeeded, Is.True, string.Join(" ", creada.Errors.Select(e => e.Description)));
+        await RolesDeLosNiveles.CrearCuentaAsync(cuentas, Operador, ClaveDelOperador, Niveles.Carga);
+        await RolesDeLosNiveles.CrearCuentaAsync(cuentas, DeConsulta, ClaveDeConsulta, Niveles.Consulta);
 
         var ingreso = await Cliente.PostAsJsonAsync("/api/cuentas/ingreso", new IngresoRequest(Operador, ClaveDelOperador));
         Assert.That((int)ingreso.StatusCode, Is.EqualTo(204), "el ingreso de la cuenta de las pruebas");
     }
 
+    /// <summary>Un cliente que ya ingresó con esa cuenta: guarda su cookie y no sigue redirecciones.</summary>
+    protected async Task<HttpClient> ClienteDe(string usuario, string clave)
+    {
+        var cliente = _fabrica.CreateClient(new WebApplicationFactoryClientOptions { AllowAutoRedirect = false });
+        var ingreso = await cliente.PostAsJsonAsync("/api/cuentas/ingreso", new IngresoRequest(usuario, clave));
+        Assert.That((int)ingreso.StatusCode, Is.EqualTo(204), $"el ingreso de «{usuario}»");
+        return cliente;
+    }
+
     /// <summary>Cuántos tramos con ese código hay en la base, leído aparte de la API.</summary>
     protected async Task<int> TramosConCodigoAsync(string codigo)
     {
@@ -111,14 +125,18 @@
     }
 
     /// <summary>Un pedido HTTP: lo imprime, con la respuesta entera (estado, encabezados y cuerpo).</summary>
-    protected async Task<(HttpStatusCode Estado, HttpResponseMessage Respuesta, string Cuerpo)> PedirAsync(
-        HttpMethod metodo, string ruta, string? json = null)
+    protected Task<(HttpStatusCode Estado, HttpResponseMessage Respuesta, string Cuerpo)> PedirAsync(
+        HttpMethod metodo, string ruta, string? json = null) => PedirAsync(Cliente, metodo, ruta, json);
+
+    /// <summary>El mismo pedido, con otro cliente (otra cuenta, o ninguna).</summary>
+    protected static async Task<(HttpStatusCode Estado, HttpResponseMessage Respuesta, string Cuerpo)> PedirAsync(
+        HttpClient cliente, HttpMethod metodo, string ruta, string? json = null)
     {
         using var pedido = new HttpRequestMessage(metodo, ruta);
         if (json is not null)
             pedido.Content = new StringContent(json, Encoding.UTF8, "application/json");
 
-        var respuesta = await Cliente.SendAsync(pedido);
+        var respuesta = await cliente.SendAsync(pedido);
         var cuerpo = await respuesta.Content.ReadAsStringAsync();
 
         TestContext.Out.WriteLine($"> {metodo} {ruta}");
```

**Lo que salió en el documento** (paso 5, extracto): el 403 declarado en el alta.

```text
POST /api/tramos, 403: {
            "description": "Identificado, sin permiso: el nivel de la cuenta no cumple Lectura y AltaYModificacion."
          }
```

**De punta a punta, con una cuenta de cada nivel** (paso 10). La base de la aplicación se migró vacía, sin el conjunto de ejemplo: por eso el alta que la autorización acepta termina en el 422 del caso de uso («La ruta RN9999 no existe.»). El 201 está medido en las pruebas con base ([T-N3.4.1](#t-n3-4-1)). Las claves y el valor de cada cookie van tapados.

Antes de levantar la API, la base de la aplicación desde cero (`SALIDA.md`, paso 10; la `SALIDA.md` abrevia las tres órdenes, y aquí van completas, con el proyecto y el de arranque de su paso 2):

```bash
dotnet ef database drop --force --context TramosDbContext --project src/EJ-N3.11.Tramos.Infrastructure --startup-project src/EJ-N3.11.Tramos.WebAPI
dotnet ef database update --context TramosDbContext --project src/EJ-N3.11.Tramos.Infrastructure --startup-project src/EJ-N3.11.Tramos.WebAPI
dotnet ef database update --context CuentasDbContext --project src/EJ-N3.11.Tramos.Infrastructure --startup-project src/EJ-N3.11.Tramos.WebAPI
```

```text
$ ASPNETCORE_ENVIRONMENT=Development Sesion__DirectorioDeClaves=/tmp/claves AdministradorInicial__Usuario=admin AdministradorInicial__Clave=<tapada> CuentasDeEjemplo__Clave=<tapada> dotnet run --project src/EJ-N3.11.Tramos.WebAPI --no-build --no-launch-profile --urls http://localhost:5071 &
(la API responde en http://localhost:5071)

### 10.1 Sin identificar: la consulta y el alta
$ curl -s -i "http://localhost:5071/api/tramos?ruta=RN9999"
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Wed, 09 Dec 2026 11:22:35 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-4ed561692e8957da5b2f28d584326913-fe33c19105ed1ceb-00"}
[rc=0]

$ curl -s -i -X POST -H "Content-Type: application/json" -d '{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}' http://localhost:5071/api/tramos
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Wed, 09 Dec 2026 11:22:36 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-ef2017460d769bf2a543662e126067be-17263f81725a2099-00"}
[rc=0]

### 10.2 «consulta»: el ingreso, la sesión, la consulta y el alta
$ curl -s -i -c consulta.txt -H "Content-Type: application/json" -d '{"usuario":"consulta","clave":"<tapada>"}' http://localhost:5071/api/cuentas/ingreso
HTTP/1.1 204 No Content
Date: Wed, 09 Dec 2026 11:22:36 GMT
Server: Kestrel
Cache-Control: no-cache,no-store
Expires: Thu, 01 Jan 1970 00:00:00 GMT
Pragma: no-cache
Set-Cookie: .Tramos.Sesion=<tapada>; path=/; samesite=lax; httponly


[rc=0]

$ curl -s -b consulta.txt http://localhost:5071/api/cuentas/sesion
{"usuario":"consulta"}
[rc=0]

$ curl -s -o /dev/null -w "%{http_code}" -b consulta.txt "http://localhost:5071/api/tramos?ruta=RN9999"
200
[rc=0]

$ curl -s -i -b consulta.txt -X POST -H "Content-Type: application/json" -d '{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}' http://localhost:5071/api/tramos
HTTP/1.1 403 Forbidden
Content-Type: application/problem+json; charset=utf-8
Date: Wed, 09 Dec 2026 11:22:36 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-1420aaccb70e989d8fd6461bad653a14-8af4f19a9fa892f1-00"}
[rc=0]

### 10.3 «carga»: el ingreso, la sesión, la consulta y el alta
$ curl -s -i -c carga.txt -H "Content-Type: application/json" -d '{"usuario":"carga","clave":"<tapada>"}' http://localhost:5071/api/cuentas/ingreso
HTTP/1.1 204 No Content
Date: Wed, 09 Dec 2026 11:22:36 GMT
Server: Kestrel
Cache-Control: no-cache,no-store
Expires: Thu, 01 Jan 1970 00:00:00 GMT
Pragma: no-cache
Set-Cookie: .Tramos.Sesion=<tapada>; path=/; samesite=lax; httponly


[rc=0]

$ curl -s -b carga.txt http://localhost:5071/api/cuentas/sesion
{"usuario":"carga"}
[rc=0]

$ curl -s -o /dev/null -w "%{http_code}" -b carga.txt "http://localhost:5071/api/tramos?ruta=RN9999"
200
[rc=0]

$ curl -s -i -b carga.txt -X POST -H "Content-Type: application/json" -d '{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}' http://localhost:5071/api/tramos
HTTP/1.1 422 Unprocessable Entity
Content-Type: application/problem+json; charset=utf-8
Date: Wed, 09 Dec 2026 11:22:36 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La ruta RN9999 no existe.","traceId":"00-15b5e0f268dc2e5f71da493eac0ec85a-150e49d368842dab-00"}
[rc=0]

(…)
### 10.5 El registro de la API
$ grep -A1 -E "Tramos.Cuentas|^warn|Microsoft.Hosting.Lifetime" /tmp/api.log   (el registro completo trae además cada orden SQL de EF Core: 339 líneas)
info: Tramos.Cuentas[0]
      Se creó la primera cuenta, «admin», con el nivel Administrador.
info: Tramos.Cuentas[0]
      Cuenta de ejemplo «consulta», con el nivel Consulta.
info: Tramos.Cuentas[0]
      Cuenta de ejemplo «carga», con el nivel Carga.
```

Sin identificar, 401 en la consulta y en el alta. `consulta` (nivel 1): ingreso 204, consulta 200, alta **403**. `carga` (nivel 2): ingreso 204, consulta 200, y el alta pasa la autorización y llega al caso de uso. La cuenta `admin` (nivel 4, paso 10.4 de `SALIDA.md`) da lo mismo que `carga`. Con este recorrido, repetido ante otra persona, quedan mostrados los criterios 1 y 4 de HC-7 y el 2 en la parte del tramo; la del bacheo se muestra cuando se publique su endpoint.

**El panel recibe el rol y todavía no lo usa.** El ingreso lo emite la API, así que la cookie que el panel reenvía ya trae el rol. Mostrar «sin permiso» y la vista por nivel es de EJ-N4.12, en [U-N4.5](#u-n4-5)<!-- etapa 6 -->: allí se mide el criterio 3 de HC-7.

#### 5. Preguntas guía

- ¿Tiene cada celda de tu matriz su respuesta probada, y cada fila que escribe su 403? ¿Por qué una fila de consulta no puede tener 403? ¿Qué filas no pueden probarse todavía, y por qué?
  *Pista:* [T-N3.4.3, parte 2](#t-n3-4-3), la primera pregunta; la matriz, en `Caso-De-Estudio.md` §6; las celdas medidas, en «Lo que salió» (paso 5) de [T-N3.4.1](#t-n3-4-1); lo que falta publicar, en la parte 3.
- Si la pantalla le muestra a un nivel 1 el botón de alta, ¿qué responde la API? ¿Qué prueba lo afirma?
  *Pista:* [T-N3.4.3, parte 2](#t-n3-4-3), el «Qué no es» de la primera pregunta; la prueba, en `MatrizNivelPorOperacionTests.cs` ([T-N3.4.1, parte 4](#t-n3-4-1)).
- Agregá a la matriz la fila «Modificar un tramo» con la política que ya existe: ¿qué cambia en el controlador cuando se publique su endpoint, y qué en `Program.cs`?
  *Pista:* las marcas de `TramosController.cs` y las políticas de `Program.cs`, en [T-N3.4.1, parte 4](#t-n3-4-1); la fila E1 de la parte 3 de [T-N3.4.3](#t-n3-4-3).
- ¿Cuándo no aplica? A los niveles 3 y 4, que no tienen filas en la matriz del compromiso<!-- etapa 6: PA:L251-L252 -->; y a lo que no pasa por la API, como QGIS, cuyos permisos son los de su cuenta de base.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El botón de alta se oculta al nivel 1 y la API acepta su pedido | La API responde 403 al nivel 1 aunque la pantalla muestre el botón (Plan de Trabajo de la PPS)<!-- etapa 6: PA:L255 --> |
| La cuenta de carga tiene los roles `Carga` y `Consulta` | Una cuenta, un rol; la política `Lectura` lista los roles que leen |
| La matriz vive en la cabeza de quien escribió el controlador | La matriz es un documento con una prueba por celda |
| El administrador se crea con una clave escrita en el código | El primer arranque lo crea con usuario y clave de la configuración, fuera del repositorio |

**Antipatrones.** Probar sólo el camino feliz de cada nivel (el 200 del 1 y el 201 del 2) y no el 403. Inventar filas para los niveles 3 y 4 que el caso no tiene. Dejar las cuentas de ejemplo activas fuera de desarrollo.

**Puntos clave.**
- La matriz nivel × operación se escribe antes del código y se prueba celda por celda.
- Una columna de la matriz es una política; un nivel es un rol; una cuenta tiene un rol.
- Lo acumulativo va en la política, no en los roles de la cuenta.
- El 403 del servidor es la protección; ocultar el botón no lo es.
- Los niveles 3 y 4 no tienen filas en el compromiso.

#### 7. Anexo

**La matriz nivel × operación.** Sin archivo propio: se comenta aquí, como la da `Caso-De-Estudio.md` §6.

| Campo | Pregunta que lo completa |
| --- | --- |
| Operación | ¿Qué hace, en palabras de la historia (HC-…)? ¿La API la publica en esta versión? Si no, «No existe» |
| Una columna por nivel | ¿Qué responde a una cuenta de ese nivel? «Sí» (200 al leer, 201 al crear) o 403 |
| Sin identificar | ¿Qué responde sin sesión? (401; o pública a propósito, con su motivo, [T-N3.4.2](#t-n3-4-2)) |
| Historia | ¿Qué historia pide la fila, y qué criterio la comprueba? |
| Política | ¿Qué política protege la fila? ¿Es la misma para todas las filas de la columna? |
| Prueba | ¿Qué prueba afirma cada celda, y cuál se pone en rojo si se borra la política? |

La tabla de decisión 401 / 403 de [U-N3.3](#u-n3-3) ([T-N3.3.1](#t-n3-3-1), parte 7) dejó la columna «Identificado, sin permiso» para esta unidad: se llena con la columna del nivel 1 de esta matriz.

**Lista de verificación.**
- [ ] Cada operación que la API publica tiene su fila, y cada fila su historia.
- [ ] Cada celda tiene su prueba; cada fila que escribe tiene su 403, probado con un cuerpo válido.
- [ ] Una política por columna, con los roles que la cumplen.
- [ ] Ninguna cuenta tiene dos roles.
- [ ] El primer arranque crea los roles y el administrador desde la configuración.
- [ ] El documento OpenAPI declara el 403 en cada operación con política de nivel.

**Fuentes.** [Microsoft Learn, *Role-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/roles?view=aspnetcore-10.0) (actualizada el 2026-12-04); [Microsoft Learn, *Policy-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies?view=aspnetcore-10.0) (actualizada el 2026-12-08); `Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/SALIDA.md` (2026-12-09); `01-Marco-De-Referencia/Caso-De-Estudio.md` §3 (HC-7) y §6.

<a id="t-n3-4-4"></a>
### T-N3.4.4 Autorización por recurso

Marca PPS: opcional (el Plan no la pide) · Escenarios: E1; E6 sólo en el ejemplo · Ejemplos: EJ-N3.12 (AC, construido; opcional; la regla es ILUSTRATIVA)

#### 1. Resumen ejecutivo

**Qué se aprende.** A responder una pregunta que el nivel no responde, «¿puede esta cuenta tocar **este** registro?», con `IAuthorizationService.AuthorizeAsync` y el recurso, dentro de la acción, después de leerlo.

**Qué se necesita.** [T-N3.4.1](#t-n3-4-1) a [T-N3.4.3](#t-n3-4-3) y EJ-N3.11.

Las políticas de [T-N3.4.3](#t-n3-4-3) miran a la persona: su rol. Hay preguntas que necesitan además el dato: «¿esta reserva es tuya?», en el ejemplo del laboratorio, «no se puede responder mirando el token, porque la respuesta depende de un dato que está en la base de datos» (`TAUTH`<!-- etapa 6: TAUTH:L194 -->). El caso de estudio no tiene una regla así: su matriz es por nivel. Para mostrar la técnica, EJ-N3.12 inventa una (ILUSTRATIVA): cada cuenta de carga trabaja en una zona, y sólo da de alta tramos en las rutas de su zona. La aplicación del caso no la usa, y los ejemplos que siguen parten de EJ-N3.11, no de éste.

#### 2. Definición

**¿Este registro está dentro de lo que este usuario puede tocar?**

**Respuesta: eso lo responde la autorización por recurso: la acción carga el dato y le pregunta al servicio de autorización con el dato y una política cuyo manejador compara a la persona con el recurso.**

Resuelve las reglas que dependen de un dato que no viene en la identidad. Microsoft explica por qué el atributo no alcanza: «Attribute evaluation occurs before data binding and before execution of any method that loads a resource. Declarative authorization with an `[Authorize]` attribute doesn't suffice for resource-based authorization. Instead, the app must invoke a custom authorization method—an approach known as *imperative authorization*» ([*Resource-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-10.0), actualizada el 2026-12-08). El método es `AuthorizeAsync(ClaimsPrincipal user, object resource, string policyName)`, que «Checks if a user meets a specific authorization policy for a specified resource» (*Policy-based authorization*). **Qué no es:** una política de nivel con otro nombre. La de nivel se evalúa antes de la acción y no conoce el dato; la de recurso se evalúa en la acción, después de leerlo. Las dos conviven: en EJ-N3.12 el nivel 1 recibe 403 antes de que la acción lea la ruta. **Tampoco es validación:** si la ruta no existe, no hay recurso que autorizar, y responde el caso de uso con su 422.

**¿Quién hace la comparación entre la persona y el dato, y cómo sabe la política que se cumplió?**

**Respuesta: un manejador del requisito, que recibe la identidad y el recurso y llama a `context.Succeed(requirement)` sólo si se cumple; si nadie lo llama, la política falla.**

Resuelve que la regla quede escrita en una clase y no repartida en cada acción. «When AuthorizationHandlerContext.Succeed is called with the IAuthorizationRequirement, the policy is met» (*Policy-based authorization*); un manejador «isn't required to handle failures generally, as other handlers for the same requirement may succeed» (*Policy-based authorization*, «What should a handler return?»). **Qué no es:** la respuesta HTTP. El manejador sólo dice sí o no; el 403 lo devuelve la acción, con `Forbid()`, cuando la respuesta es no. Si la acción pregunta y no hace caso de la respuesta, la regla no existe (parte 4, falla provocada).

```mermaid
sequenceDiagram
  participant C as Cuenta de carga (zona 1)
  participant A as Acción Alta
  participant B as Base
  participant S as IAuthorizationService
  C->>A: POST /api/tramos (RH00010010)
  Note over A: el nivel ya pasó (atributo)
  A->>B: ¿de qué zona es la ruta RH0001?
  B-->>A: zona 2
  A->>S: AuthorizeAsync(User, zona 2, "MismaZona")
  S-->>A: no
  A-->>C: 403 (Forbid)
```

El laboratorio de Lab-Documentos señala por qué este tema se olvida: la comprobación «necesariamente ocurre **después** de cargar el recurso, dentro del código de la operación», y «Un endpoint que carga por identificador y devuelve sin comprobar titularidad pasa cualquier prueba del camino feliz» (`TAUTH`<!-- etapa 6: TAUTH:L196 -->, `L200`). Y deja abierta una decisión que este ejemplo toma: ante el fallo, «responder `403` es informativo y confirma que `r-8842` existe; responder `404` no confirma nada» (`TAUTH`<!-- etapa 6: TAUTH:L204 -->). EJ-N3.12 responde 403, porque la ruta y su zona no son secretas para una cuenta que ya puede leerlas (criterio de este ejemplo). El artefacto que deja esta sección, una regla por recurso con su prueba que usa el dato de otro, es el que usa la pregunta siguiente: si el panel no pasa por la API, ¿quién comprueba todo esto? ([T-N3.4.5](#t-n3-4-5)).

Términos de apoyo: recurso, autorización imperativa, *claim* de la cuenta (en el código del ejemplo, la clase `Reclamos` reúne los nombres de los *claims*: «reclamo» es su traducción).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo con una regla por zona (ILUSTRATIVA: el caso no la tiene) | C3: fuera del compromiso; opcional |
| E2 | La misma técnica serviría para «sólo el bacheo de mis tramos», si el caso la pidiera | — |
| E6 | La revisión en oficina por zona es el escenario donde una regla así tendría sentido; aquí sólo se ilustra | Extensión `X` |
| E3, E4, E5, E7 | No aplica: ninguno pide una regla por registro | — |

En C1 no hay diferencia de mecanismo. Con B o con C, una regla por recurso necesita primero una historia que la pida; sin ella, no se construye en el proyecto.

#### 4. Ejemplos concretos

**EJ-N3.12 (AC, construido; opcional; la regla es ILUSTRATIVA).** Demuestra que una regla que depende del dato se resuelve en la acción, con `AuthorizeAsync` y el recurso, y que convive con la política de nivel. La regla de la zona es inventada (el caso de estudio no fija un dueño por registro); el código y su salida son medidos. Precondiciones: las de EJ-N3.11, de la que es copia; ninguna migración nueva (la zona es un *claim* de la cuenta, en la tabla `AspNetUserClaims`, que ya venía). En el conjunto de ejemplo, `RN9999` es de la zona 1 y `RH0001`, de la zona 2; en las pruebas, `operador` (nivel 2) trabaja en la zona 1. Resultado esperado, medido: 197 pruebas en verde con base (126 sin base); la cuenta de la zona 1 da de alta en `RN9999` (201) y no en `RH0001` (403, sin escribir); una cuenta de carga sin zona, 403; el administrador, sin zona, 201 en cualquiera; el nivel 1, 403 antes de mirar el recurso; una ruta que no existe, 422. Dónde: `Ejemplos/01-Clean/EJ-N3.12-Autorizacion-Por-Recurso/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `aa7a889`.

**`src/EJ-N3.12.Tramos.WebAPI/Autorizacion/MismaZona.cs`**, completo: el recurso, el requisito y su manejador.

```csharp
using Microsoft.AspNetCore.Authorization;
using Tramos.Contracts.Cuentas;

namespace Tramos.WebAPI.Autorizacion;

/// <summary>
/// El recurso que se autoriza: la zona de la ruta a la que va el tramo. La acción la lee de la base y se la pasa a
/// IAuthorizationService.AuthorizeAsync junto con la política «MismaZona».
/// </summary>
public sealed record ZonaDelRecurso(int ZonaId);

/// <summary>El requisito de la política «MismaZona»: no tiene datos; la regla está en su manejador.</summary>
public sealed class MismaZonaRequirement : IAuthorizationRequirement;

/// <summary>
/// La regla, ILUSTRATIVA (el caso de estudio no la tiene): una cuenta da de alta tramos sólo en las rutas de su zona,
/// la que dice su reclamo «zona». El administrador (nivel 4) no tiene zona: puede en todas. Si el manejador no llama
/// a Succeed, la política falla y la acción responde 403.
/// </summary>
public sealed class MismaZonaHandler : AuthorizationHandler<MismaZonaRequirement, ZonaDelRecurso>
{
    protected override Task HandleRequirementAsync(
        AuthorizationHandlerContext context, MismaZonaRequirement requirement, ZonaDelRecurso recurso)
    {
        if (context.User.IsInRole(Niveles.Administrador)
            || context.User.FindFirst(Reclamos.Zona)?.Value == recurso.ZonaId.ToString())
            context.Succeed(requirement);

        return Task.CompletedTask;
    }
}
```

**`src/EJ-N3.12.Tramos.WebAPI/Controllers/TramosController.cs`**, lo que cambia frente a EJ-N3.11: el controlador recibe el puerto de rutas y el servicio de autorización; el alta lee la zona de la ruta y pregunta antes del caso de uso.

```diff
--- EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.WebAPI/Controllers/TramosController.cs
+++ EJ-N3.12-Autorizacion-Por-Recurso/src/EJ-N3.12.Tramos.WebAPI/Controllers/TramosController.cs
@@ -1,10 +1,12 @@
 using Microsoft.AspNetCore.Authorization;
 using Microsoft.AspNetCore.Mvc;
+using Tramos.Application;
 using Tramos.Application.AltaDeTramo;
 using Tramos.Application.Lectura;
 using Tramos.Contracts;
 using Tramos.Contracts.Cuentas;
 using Tramos.Domain;
+using Tramos.WebAPI.Autorizacion;
 
 namespace Tramos.WebAPI.Controllers;
 
@@ -23,12 +25,17 @@
     private readonly AltaDeTramoHandler _alta;
     private readonly ObtenerTramoPorIdHandler _obtener;
     private readonly IConsultaDeTramos _consulta;
+    private readonly IConsultaDeRutas _rutas;
+    private readonly IAuthorizationService _autorizacion;
 
-    public TramosController(AltaDeTramoHandler alta, ObtenerTramoPorIdHandler obtener, IConsultaDeTramos consulta)
+    public TramosController(AltaDeTramoHandler alta, ObtenerTramoPorIdHandler obtener, IConsultaDeTramos consulta,
+        IConsultaDeRutas rutas, IAuthorizationService autorizacion)
     {
         _alta = alta;
         _obtener = obtener;
         _consulta = consulta;
+        _rutas = rutas;
+        _autorizacion = autorizacion;
     }
 
     /// <summary>
@@ -39,6 +46,17 @@
     [Authorize(Policy = Politicas.AltaYModificacion)]
     public async Task<IActionResult> Alta(AltaDeTramoRequest request, CancellationToken ct)
     {
+        // Por recurso (ILUSTRATIVO): ¿la ruta del tramo es de la zona de esta cuenta? Un [Authorize] no lo puede
+        // responder, porque corre antes de la acción y no conoce la ruta. Primero se lee el recurso, después se
+        // pregunta. Si la ruta no existe o el código es inválido, no hay recurso: decide el caso de uso, con su 422.
+        var zona = await ZonaDeLaRutaAsync(request.Codigo, ct);
+        if (zona is not null)
+        {
+            var permiso = await _autorizacion.AuthorizeAsync(User, new ZonaDelRecurso(zona.Value), Politicas.MismaZona);
+            if (!permiso.Succeeded)
+                return Forbid();   // identificado, con el nivel, y sin permiso sobre este recurso: 403
+        }
+
         Guid id;
         try
         {
@@ -71,6 +89,18 @@
         return Ok(tramos.Select(AResponse).ToList());
     }
 
+    private async Task<int?> ZonaDeLaRutaAsync(string? codigo, CancellationToken ct)
+    {
+        try
+        {
+            return await _rutas.ZonaDeAsync(CodigoDeTramo.Crear(codigo).Ruta, ct);
+        }
+        catch (DomainException)
+        {
+            return null;   // un código inválido no tiene ruta: lo rechaza el caso de uso
+        }
+    }
+
     // Entrada: del contrato al Command. Quien llama decide estos cuatro datos; el Id lo pone el sistema.
     // El código puede faltar: el caso de uso lo exige y responde 422.
     private static AltaDeTramoCommand ACommand(AltaDeTramoRequest request) => new(
```

**`Program.cs`, `Niveles.cs` y la zona de la cuenta**, lo que cambia frente a EJ-N3.11: la política `MismaZona` con su requisito, el registro del manejador, el nombre del *claim* `zona` y el paso que lo guarda en la cuenta.

```diff
--- EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.WebAPI/Program.cs
+++ EJ-N3.12-Autorizacion-Por-Recurso/src/EJ-N3.12.Tramos.WebAPI/Program.cs
@@ -5,6 +5,7 @@
 using Tramos.Application.Lectura;
 using Tramos.Contracts.Cuentas;
 using Tramos.Infrastructure;
+using Tramos.WebAPI.Autorizacion;
 using Tramos.WebAPI.Cuentas;
 using Tramos.WebAPI.OpenApi;
 
@@ -69,7 +70,11 @@
 builder.Services.AddAuthorizationBuilder()
     .SetFallbackPolicy(new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build())
     .AddPolicy(Politicas.Lectura, politica => politica.RequireRole(Politicas.QuienesLeen))
-    .AddPolicy(Politicas.AltaYModificacion, politica => politica.RequireRole(Politicas.QuienesCargan));
+    .AddPolicy(Politicas.AltaYModificacion, politica => politica.RequireRole(Politicas.QuienesCargan))
+    // Por recurso: la política no mira sólo a la persona sino también el recurso, que le pasa la acción. La regla está
+    // en su manejador, que se registra en el contenedor.
+    .AddPolicy(Politicas.MismaZona, politica => politica.AddRequirements(new MismaZonaRequirement()));
+builder.Services.AddSingleton<IAuthorizationHandler, MismaZonaHandler>();
 
 // El documento OpenAPI declara el esquema de la cookie y, en cada operación que la pide, el requisito y su 401.
 builder.Services.AddOpenApi(opciones =>
--- EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.Contracts/Cuentas/Niveles.cs
+++ EJ-N3.12-Autorizacion-Por-Recurso/src/EJ-N3.12.Tramos.Contracts/Cuentas/Niveles.cs
@@ -35,9 +35,22 @@
     /// <summary>Dar de alta y modificar: la cumplen los niveles 2 y 4. El nivel 1 recibe 403.</summary>
     public const string AltaYModificacion = "AltaYModificacion";
 
+    /// <summary>
+    /// Por recurso (ILUSTRATIVO: el caso de estudio no tiene esta regla): la ruta del tramo es de la zona de la cuenta.
+    /// No se aplica con [Authorize]: hace falta el recurso, y el recurso se lee en la acción.
+    /// </summary>
+    public const string MismaZona = "MismaZona";
+
     /// <summary>Los roles que cumplen «Lectura».</summary>
     public static readonly string[] QuienesLeen = [Niveles.Consulta, Niveles.Carga, Niveles.Administrador];
 
     /// <summary>Los roles que cumplen «AltaYModificacion».</summary>
     public static readonly string[] QuienesCargan = [Niveles.Carga, Niveles.Administrador];
 }
+
+/// <summary>Los datos de la cuenta que viajan en la cookie, además del nombre y el rol.</summary>
+public static class Reclamos
+{
+    /// <summary>La zona en la que carga una cuenta de nivel 2 (ILUSTRATIVO). Una cuenta sin zona no da de alta.</summary>
+    public const string Zona = "zona";
+}
--- EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.WebAPI/Cuentas/RolesDeLosNiveles.cs
+++ EJ-N3.12-Autorizacion-Por-Recurso/src/EJ-N3.12.Tramos.WebAPI/Cuentas/RolesDeLosNiveles.cs
@@ -1,3 +1,4 @@
+using System.Security.Claims;
 using Microsoft.AspNetCore.Identity;
 using Tramos.Contracts.Cuentas;
 
@@ -20,11 +21,15 @@
     }
 
     /// <summary>Crea una cuenta con su clave y la une a un rol. Si Identity rechaza algo, lanza con sus mensajes.</summary>
-    public static async Task CrearCuentaAsync(UserManager<IdentityUser> cuentas, string usuario, string clave, string nivel)
+    public static async Task CrearCuentaAsync(UserManager<IdentityUser> cuentas, string usuario, string clave, string nivel,
+        int? zona = null)
     {
         var cuenta = new IdentityUser(usuario);
         Comprobar(await cuentas.CreateAsync(cuenta, clave), $"la cuenta «{usuario}»");
         Comprobar(await cuentas.AddToRoleAsync(cuenta, nivel), $"el nivel de «{usuario}»");
+        // La zona, como reclamo de la cuenta (la tabla AspNetUserClaims): al ingresar, viaja en la cookie.
+        if (zona is not null)
+            Comprobar(await cuentas.AddClaimAsync(cuenta, new Claim(Reclamos.Zona, zona.Value.ToString())), $"la zona de «{usuario}»");
     }
 
     private static void Comprobar(IdentityResult resultado, string que)
```

**El puerto que da la zona de una ruta** (`Application`) y su implementación (`Infrastructure`), lo que se suma: la acción no le pregunta a la base directamente, sino a un puerto de Application, como en [U-N1.5](#u-n1-5)<!-- etapa 6 -->.

```diff
--- EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.Application/IConsultaDeRutas.cs
+++ EJ-N3.12-Autorizacion-Por-Recurso/src/EJ-N3.12.Tramos.Application/IConsultaDeRutas.cs
@@ -8,4 +8,7 @@
 {
     /// <summary>¿Existe la ruta con este código (por ejemplo, RN9999)?</summary>
     Task<bool> ExisteAsync(string codigoDeRuta, CancellationToken ct = default);
+
+    /// <summary>¿De qué zona es la ruta con este código? null si la ruta no existe.</summary>
+    Task<int?> ZonaDeAsync(string codigoDeRuta, CancellationToken ct = default);
 }
--- EJ-N3.11-Politicas-Por-Nivel/src/EJ-N3.11.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeRutas.cs
+++ EJ-N3.12-Autorizacion-Por-Recurso/src/EJ-N3.12.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeRutas.cs
@@ -19,6 +19,10 @@
     public Task<bool> ExisteAsync(string codigoDeRuta, CancellationToken ct = default) =>
         _context.Rutas.AnyAsync(r => r.Codigo == codigoDeRuta, ct);
 
+    /// <summary>La zona de una ruta, o null si no existe. La pide la autorización por recurso del alta.</summary>
+    public Task<int?> ZonaDeAsync(string codigoDeRuta, CancellationToken ct = default) =>
+        _context.Rutas.Where(r => r.Codigo == codigoDeRuta).Select(r => (int?)r.ZonaId).SingleOrDefaultAsync(ct);
+
     /// <summary>Las rutas de una zona, ordenadas por código.</summary>
     public async Task<IReadOnlyList<Ruta>> DeLaZonaAsync(int zonaId, CancellationToken ct = default) =>
         await _context.Rutas
```

**`tests/EJ-N3.12.Tramos.WebAPI.Tests/Api/AutorizacionPorRecursoTests.cs`**, completo. La prueba que importa es la segunda: usa la ruta de **otra** zona, que es la que el camino feliz nunca prueba (`TAUTH`<!-- etapa 6: TAUTH:L200 -->).

```csharp
using Microsoft.AspNetCore.Identity;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Contracts.Cuentas;
using Tramos.WebAPI.Cuentas;

namespace Tramos.WebAPI.Tests.Api;

/// <summary>
/// La autorización por recurso (ILUSTRATIVA: el caso de estudio no tiene esta regla). «operador» es de nivel 2 en la
/// zona 1: carga en RN9999 (zona 1) y no en RH0001 (zona 2). El nivel le alcanza en las dos; lo que cambia es el
/// recurso, y eso sólo se sabe después de leer la ruta.
/// </summary>
[Category("Base")]
[TestFixture]
public class AutorizacionPorRecursoTests : ApiConBase
{
    private static readonly string ClaveDeOtras = $"Prueba-1{Guid.NewGuid():N}";

    private static string Alta(string codigo) =>
        $$"""{"codigo":"{{codigo}}","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}""";

    private async Task CrearCuentaAsync(string usuario, string nivel, int? zona)
    {
        await using var ambito = Servicios.CreateAsyncScope();
        var cuentas = ambito.ServiceProvider.GetRequiredService<UserManager<IdentityUser>>();
        await RolesDeLosNiveles.CrearCuentaAsync(cuentas, usuario, ClaveDeOtras, nivel, zona);
    }

    [Test]
    public async Task Alta_en_una_ruta_de_su_zona_201()
    {
        TestContext.Out.WriteLine("# operador (nivel 2, zona 1) · RN9999 es de la zona 1");
        var (estado, _, _) = await PedirAsync(HttpMethod.Post, "/api/tramos", Alta("RN99990040"));

        Assert.That((int)estado, Is.EqualTo(201));
    }

    [Test]
    public async Task Alta_en_una_ruta_de_otra_zona_403_sin_escribir()
    {
        TestContext.Out.WriteLine("# operador (nivel 2, zona 1) · RH0001 es de la zona 2");
        var (estado, respuesta, _) = await PedirAsync(HttpMethod.Post, "/api/tramos", Alta("RH00010010"));

        Assert.That((int)estado, Is.EqualTo(403));
        Assert.That(respuesta.Content.Headers.ContentType?.MediaType, Is.EqualTo("application/problem+json"));
        Assert.That(await TramosConCodigoAsync("RH00010010"), Is.EqualTo(0));
    }

    [Test]
    public async Task Una_cuenta_de_carga_sin_zona_403()
    {
        await CrearCuentaAsync("sin-zona", Niveles.Carga, zona: null);
        using var cliente = await ClienteDe("sin-zona", ClaveDeOtras);
        TestContext.Out.WriteLine("# sin-zona (nivel 2, sin zona) · RN9999");

        var (estado, _, _) = await PedirAsync(cliente, HttpMethod.Post, "/api/tramos", Alta("RN99990040"));

        Assert.That((int)estado, Is.EqualTo(403));
    }

    [Test]
    public async Task El_administrador_no_tiene_zona_y_da_de_alta_en_cualquiera()
    {
        await CrearCuentaAsync("admin", Niveles.Administrador, zona: null);
        using var cliente = await ClienteDe("admin", ClaveDeOtras);
        TestContext.Out.WriteLine("# admin (nivel 4) · RH0001, zona 2");

        var (estado, _, _) = await PedirAsync(cliente, HttpMethod.Post, "/api/tramos", Alta("RH00010010"));

        Assert.That((int)estado, Is.EqualTo(201));
    }

    [Test]
    public async Task El_nivel_1_recibe_403_antes_de_mirar_el_recurso()
    {
        using var cliente = await ClienteDe(DeConsulta, ClaveDeConsulta);
        TestContext.Out.WriteLine("# consulta (nivel 1) · RN9999, zona 1");

        var (estado, _, _) = await PedirAsync(cliente, HttpMethod.Post, "/api/tramos", Alta("RN99990040"));

        Assert.That((int)estado, Is.EqualTo(403));
    }

    [Test]
    public async Task Una_ruta_que_no_existe_no_es_un_recurso_y_responde_el_caso_de_uso_422()
    {
        TestContext.Out.WriteLine("# operador (nivel 2, zona 1) · RN1234 no existe");
        var (estado, _, _) = await PedirAsync(HttpMethod.Post, "/api/tramos", Alta("RN12340010"));

        Assert.That((int)estado, Is.EqualTo(422));
    }
}
```

**Lo que salió** (paso 5 de `SALIDA.md`, tal cual):

```text
### 5. Lo que imprimen las pruebas de la autorización por recurso
$ dotnet test tests/EJ-N3.12.Tramos.WebAPI.Tests --no-build --filter FullyQualifiedName~AutorizacionPorRecursoTests --logger console;verbosity=normal
Test run for /repo/Ejemplos/01-Clean/EJ-N3.12-Autorizacion-Por-Recurso/tests/EJ-N3.12.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll (.NETCoreApp,Version=v10.0)
A total of 1 test files matched the specified pattern.
NUnit Adapter 5.0.0.0: Test execution started
Running selected tests in /repo/Ejemplos/01-Clean/EJ-N3.12-Autorizacion-Por-Recurso/tests/EJ-N3.12.Tramos.WebAPI.Tests/bin/Debug/net10.0/Tramos.WebAPI.Tests.dll
   NUnit3TestExecutor discovered 6 of 6 NUnit test cases using Current Discovery mode, Non-Explicit run
# operador (nivel 2, zona 1) · RH0001 es de la zona 2
> POST /api/tramos
> {"codigo":"RH00010010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-9787953b59fbf956440ca5b7e2b03396-bbc7eebab390bebc-00"}


# operador (nivel 2, zona 1) · RN9999 es de la zona 1
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 201 Created
< Location: http://localhost/api/tramos/607c0aa7-b7f5-4cef-8d48-0a210fd15883


# admin (nivel 4) · RH0001, zona 2
> POST /api/tramos
> {"codigo":"RH00010010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 201 Created
< Location: http://localhost/api/tramos/edb62cf1-d4c1-45fa-954b-b402ee1f7f37


  Passed Alta_en_una_ruta_de_otra_zona_403_sin_escribir [1 s]
  Passed Alta_en_una_ruta_de_su_zona_201 [289 ms]
  Passed El_administrador_no_tiene_zona_y_da_de_alta_en_cualquiera [477 ms]
# consulta (nivel 1) · RN9999, zona 1
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-2a1ce0f14969836d4025cbe568b28fcc-7e8af0daa83c0a86-00"}


# sin-zona (nivel 2, sin zona) · RN9999
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-c31b65b1ec68818c8e992e272a13ae06-f62711cd686f12ac-00"}


# operador (nivel 2, zona 1) · RN1234 no existe
> POST /api/tramos
> {"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La ruta RN1234 no existe.","traceId":"00-6265323d51fcbf3fcb8b005637f8facf-62ad3a46792f79ee-00"}


NUnit Adapter 5.0.0.0: Test execution complete
  Passed El_nivel_1_recibe_403_antes_de_mirar_el_recurso [301 ms]
  Passed Una_cuenta_de_carga_sin_zona_403 [348 ms]
  Passed Una_ruta_que_no_existe_no_es_un_recurso_y_responde_el_caso_de_uso_422 [233 ms]

Test Run Successful.
Total tests: 6
     Passed: 6
 Total time: 4.1344 Seconds
[rc=0]
```

**Falla provocada: la acción pregunta y no hace caso de la respuesta** (paso 6). Se borran las dos líneas que devuelven el 403:

```text
$ sed -i /if (!permiso.Succeeded)/,+1d src/EJ-N3.12.Tramos.WebAPI/Controllers/TramosController.cs
[rc=0]
$ diff /tmp/TramosController.cs.original src/EJ-N3.12.Tramos.WebAPI/Controllers/TramosController.cs
56,57d55
<             if (!permiso.Succeeded)
<                 return Forbid();   // identificado, con el nivel, y sin permiso sobre este recurso: 403
[rc=1]
(…)
# operador (nivel 2, zona 1) · RH0001 es de la zona 2
> POST /api/tramos
> {"codigo":"RH00010010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 201 Created
< Location: http://localhost/api/tramos/b488cd75-c370-4bc5-8e38-c9b49580cdc7
(…)
  Failed Alta_en_una_ruta_de_otra_zona_403_sin_escribir [1 s]
  Error Message:
     Assert.That((int)estado, Is.EqualTo(403))
  Expected: 403
  But was:  201
(…)
  Failed Una_cuenta_de_carga_sin_zona_403 [364 ms]
  Error Message:
     Assert.That((int)estado, Is.EqualTo(403))
  Expected: 403
  But was:  201
(…)
Test Run Failed.
Total tests: 6
     Passed: 4
     Failed: 2
```

La orden que la pone en rojo y la que la deshace (`SALIDA.md`, paso 6):

```bash
dotnet test tests/EJ-N3.12.Tramos.WebAPI.Tests --filter "FullyQualifiedName~AutorizacionPorRecursoTests" --logger "console;verbosity=normal" -v q
cp /tmp/TramosController.cs.original src/EJ-N3.12.Tramos.WebAPI/Controllers/TramosController.cs
```

Compila con 0 errores, la acción sigue preguntando, y la cuenta de la zona 1 **da de alta en la zona 2** (201); la cuenta sin zona, también. Nada avisa: lo detecta la prueba que usa el dato de otro.

#### 5. Preguntas guía

- ¿Qué prueba usa el registro de otra persona (aquí, la ruta de otra zona)? Si no existe, ¿qué detectaría la falla del paso 6?
  *Pista:* `AutorizacionPorRecursoTests.cs`, en la parte 4 de [T-N3.4.4](#t-n3-4-4), y la falla del paso 6.
- ¿Dónde se llama `AuthorizeAsync` con el recurso, y qué hace la acción cuando la respuesta es no?
  *Pista:* [T-N3.4.4, parte 2](#t-n3-4-4), «¿Quién hace la comparación entre la persona y el dato…?»; `TramosController.cs` de EJ-N3.12, en la parte 4.
- Si la ruta no existe, ¿por qué responde 422 y no 403? ¿Qué pasaría si la acción respondiera 403 sin recurso?
  *Pista:* lo que imprime el paso 5 para `RN1234`, en la parte 4 de [T-N3.4.4](#t-n3-4-4); la diferencia entre los dos códigos, en [T-N3.3.1, parte 2](#t-n3-3-1).
- ¿Cuándo no aplica? Mientras el caso no fije un dueño por registro: la matriz del compromiso es por nivel, y esta regla es ILUSTRATIVA. Una regla por recurso sin historia que la pida es código que nadie pidió.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un `[Authorize(Policy = "MismaZona")]` sobre la acción, que no conoce el recurso | `AuthorizeAsync(User, recurso, "MismaZona")` en la acción, después de leer el dato |
| La acción compara `User.FindFirst("zona")` con la zona en un `if` propio | La regla está en el manejador; la acción sólo pregunta y obedece |
| Se pregunta y se sigue igual | Si `Succeeded` es falso, `Forbid()` antes del caso de uso |
| Sólo se prueba la cuenta con su propia zona | Se prueba con la zona de otra cuenta, sin zona, y con el nivel que no alcanza |

**Antipatrones.** Usar la regla por recurso para lo que es nivel (lo que vale para todos los registros va en la política de nivel). Confundir «no existe» con «no es tuyo»: con un recurso que no existe no hay nada que autorizar. Dejar la regla ILUSTRATIVA en la aplicación del caso.

**Puntos clave.**
- El atributo se evalúa antes de leer el dato: no puede responder «¿este registro?».
- La acción lee el recurso, pregunta con `AuthorizeAsync` y devuelve 403 si la respuesta es no.
- Las políticas de nivel y de recurso conviven: primero el nivel, después el recurso.
- La prueba que importa usa el dato de otra persona.
- La regla de la zona de EJ-N3.12 es ILUSTRATIVA: el caso no la tiene.

#### 7. Anexo

Plantilla comentada de una regla por recurso:

```csharp
// ¿Qué dato hace falta para decidir, y cuándo se conoce? (después de leerlo: no va en el atributo)
public sealed record ElRecurso(/* ¿qué campo se compara? */);

// ¿Qué condición tiene que cumplir quien llama respecto de ese dato?
public sealed class LaRegla : IAuthorizationRequirement;

public sealed class LaReglaHandler : AuthorizationHandler<LaRegla, ElRecurso>
{
    protected override Task HandleRequirementAsync(AuthorizationHandlerContext context, LaRegla requirement, ElRecurso recurso)
    {
        // ¿Quién la cumple siempre (por ejemplo, el nivel 4)? ¿Qué dato de la identidad se compara con el recurso?
        // Sólo se llama a Succeed si se cumple; si no, la política falla.
        return Task.CompletedTask;
    }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Recurso | ¿Qué dato decide, y de dónde lo lee la acción? |
| Requisito y manejador | ¿Qué compara el manejador, y quién la cumple siempre? |
| Dónde se pregunta | ¿En qué acción, después de leer qué? ¿Antes del caso de uso? |
| Qué se responde | ¿403 o 404 ante el fallo? (`TAUTH`<!-- etapa 6: TAUTH:L204 -->: es una decisión) |
| Prueba | ¿Qué prueba usa el dato de otra persona? |

**Lista de verificación.**
- [ ] La regla tiene una historia que la pide; si no, va como ILUSTRATIVA y fuera de la aplicación.
- [ ] El manejador está registrado en el contenedor.
- [ ] La acción devuelve `Forbid()` cuando la respuesta es no.
- [ ] Hay una prueba con el dato de otra persona, y otra sin el dato en la identidad.
- [ ] Un recurso que no existe no se responde con 403.

**Fuentes.** [Microsoft Learn, *Resource-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/resourcebased?view=aspnetcore-10.0) (actualizada el 2026-12-08); [Microsoft Learn, *Policy-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies?view=aspnetcore-10.0) (actualizada el 2026-12-08); `TAUTH`, [Lab-Documentos, *Autenticación y autorización*, en `19fa5b9`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md), L194, L196, L200, L204; `Ejemplos/01-Clean/EJ-N3.12-Autorizacion-Por-Recurso/SALIDA.md` (2026-12-09).

<a id="t-n3-4-5"></a>
### T-N3.4.5 La misma política en el panel

Marca PPS: opcional (condicionado: el ADR pone el panel en el mismo proceso que Application) · Escenarios: E1, E2 · Ejemplos: ninguno (en la variante de los ejemplos lo cubre EJ-N3.11; el panel, EJ-N4.12 en [U-N4.5](#u-n4-5)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A saber quién comprueba el nivel según cómo se conecte el panel: si consume la API, las políticas de [T-N3.4.3](#t-n3-4-3) lo cubren; si llama a los casos de uso en el mismo proceso, la misma política tiene que aplicarse en el panel, con su prueba negativa.

**Qué se necesita.** [T-N3.4.3](#t-n3-4-3) y el ADR de [U-N1.7](#u-n1-7)<!-- etapa 6 --> con las dos variantes.

El Plan de Trabajo de la PPS pide «Autorización siempre en el servidor»<!-- etapa 6: PA:L255 -->, y su referencia [8] es «Microsoft Learn, autenticación y autorización en Blazor»<!-- etapa 6: PG:L199 -->. En los ejemplos de esta guía el panel consume la API por *loopback*, con la cookie de la persona ([U-N3.3](#u-n3-3), [T-N3.3.2](#t-n3-3-2)): todo pedido del panel pasa por los endpoints y sus políticas, y este tema no agrega nada. Pero es una decisión de los ejemplos, que se asienta como ADR; el proyecto puede elegir la otra variante, y entonces cambia quién comprueba.

#### 2. Definición

**Si el panel llama al caso de uso sin pasar por la API, ¿quién comprueba el nivel?**

**Respuesta: el panel mismo, con la misma política que protege la API, puesta en el componente o en el caso de uso, y con su prueba negativa.**

Con el panel en el mismo proceso, el pedido no pasa por los endpoints y las políticas del controlador no lo ven. Microsoft aplica las políticas a los componentes con el mismo atributo: «Apply policies to Razor components using the `[Authorize]` attribute with the policy name», con la forma `@attribute [Authorize(Policy = "CustomerServiceMember")]` (*Policy-based authorization*, «Apply policies to Razor components»). Como `Niveles.cs` está en `Contracts`, el panel puede nombrar las mismas políticas, `Politicas.AltaYModificacion`, y los mismos roles que las cumplen, `Politicas.QuienesCargan`, sin repetir la lista de niveles. Pero nombrar no es registrar: en EJ-N3.11 las políticas se registran en el `Program.cs` de la API ([T-N3.4.1](#t-n3-4-1), parte 4), y el panel es otra aplicación, con su propio `Program.cs`, donde esa línea no corre. El `Program.cs` del panel tiene que registrarlas también, con la misma llamada a `AddPolicy` sobre las constantes de `Contracts`, o las dos aplicaciones llaman a una misma extensión que las registra; es un criterio de esta guía, SIN VERIFICAR, porque no hay ejemplo construido de esta variante. Si la comprobación va en el caso de uso, `Application` no puede usar ASP.NET Core (la regla de dependencias de [U-N1.2](#u-n1-2)<!-- etapa 6 -->): el caso de uso pide un puerto, una interfaz propia del tipo «¿quien llama puede dar de alta?», y el panel lo implementa con `IAuthorizationService` y la misma política (criterio de esta guía, SIN VERIFICAR). **Qué no es:** la vista por nivel. Mostrar u ocultar el botón según el nivel es de [U-N4.5](#u-n4-5)<!-- etapa 6 -->, y no protege nada ([T-N3.4.3](#t-n3-4-3), parte 2). Aquí la pregunta es quién rechaza la operación, no quién la muestra.

En la variante de los ejemplos, la respuesta es la API: el criterio 3 de HC-7 dice «recibe la misma negativa, porque el panel pasa por la API» (`Caso-De-Estudio.md` §3). El artefacto que deja esta sección es una decisión anotada en el ADR: quién comprueba el nivel en la variante elegida, y con qué prueba.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Si el panel está en el mismo proceso, la página de alta del tramo lleva la política de alta | En la variante de los ejemplos, la protege la API |
| E2 | Igual para el alta del bacheo | — |
| E3 a E7 | No aplica: ninguno depende de cómo se conecta el panel | — |

En C1 no hay diferencia: con B o con C, la variante la decide el ADR de la tarea 3 del Plan, que pide «justificar la plataforma con fuentes oficiales y ADR»<!-- etapa 6: PC:L339 -->.

#### 4. Ejemplos concretos

**Ejemplos: ninguno propio.** En la variante de los ejemplos, el panel pasa por la API, y el rechazo lo prueba EJ-N3.11 ([T-N3.4.1](#t-n3-4-1)). La negativa vista desde el panel (el nivel 1 intenta un alta y recibe la misma respuesta) es EJ-N4.12, en [U-N4.5](#u-n4-5)<!-- etapa 6 -->, con su `SALIDA.md`. La variante con el panel en el mismo proceso no tiene ejemplo construido en esta guía: si el ADR del proyecto la elige, la política en el componente y su prueba negativa quedan A CONSTRUIR en ese proyecto.

#### 5. Preguntas guía

- ¿Qué variante eligió el ADR de tu proyecto? Con esa variante, ¿qué pieza devuelve la negativa al nivel 1?
  *Pista:* las dos variantes, en [T-N3.4.5, parte 2](#t-n3-4-5), y el ADR de [U-N1.7](#u-n1-7)<!-- etapa 6 -->. Cuál eligió tu proyecto lo dice tu ADR, no esta guía.
- Si el panel está en el mismo proceso: ¿qué componente o qué caso de uso lleva la política, cuál es su prueba negativa, y es la misma política que protege la API?
  *Pista:* [T-N3.4.5, parte 2](#t-n3-4-5), la respuesta de su pregunta, y la lista de verificación de la parte 7. No hay ejemplo propio (parte 4): la prueba negativa sigue el modelo de `MatrizNivelPorOperacionTests.cs` ([T-N3.4.1](#t-n3-4-1)).
- ¿Cuándo no aplica? Cuando el panel consume la API, como en la variante de los ejemplos: lo cubre [T-N3.4.3](#t-n3-4-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Panel en el mismo proceso y la política sólo en el controlador | La misma política, registrada también en el `Program.cs` del panel, en el componente o, por un puerto, en el caso de uso, con su prueba negativa |
| El panel define su propia regla de niveles | El panel nombra las políticas de `Contracts` |
| «El botón no aparece, así que está protegido» | El rechazo lo da el servidor, en cualquier variante |

**Antipatrones.** Cambiar de variante sin revisar quién comprueba el nivel. Escribir la prueba del panel sólo con el nivel que puede.

**Puntos clave.**
- Si el panel consume la API, la API comprueba el nivel y este tema no agrega nada.
- Si el panel llama al caso de uso en el mismo proceso, la misma política va en el panel, con su prueba negativa.
- La vista por nivel no es autorización.

#### 7. Anexo

**La fila del ADR sobre la autorización.** Sin archivo propio: se agrega a la plantilla del ADR de [U-N1.7](#u-n1-7)<!-- etapa 6 -->.

| Campo | Pregunta que lo completa |
| --- | --- |
| Variante | ¿El panel consume la API o llama a Application en el mismo proceso? |
| Quién comprueba | ¿Qué pieza rechaza a quien no tiene el nivel? |
| Qué política | ¿Es la misma que la de la API? ¿Dónde está definida? |
| Prueba negativa | ¿Qué prueba hace la operación con el nivel que no alcanza? |

**Lista de verificación.**
- [ ] El ADR dice qué variante se eligió y quién comprueba el nivel.
- [ ] En la variante del mismo proceso, cada componente o caso de uso que escribe lleva la política y su prueba negativa.
- [ ] Ninguna regla de nivel está escrita dos veces: los dos `Program.cs` registran las políticas con las constantes de `Contracts`.

**Fuentes.** [Microsoft Learn, *Policy-based authorization in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies?view=aspnetcore-10.0), «Apply policies to Razor components» (actualizada el 2026-12-08); `01-Marco-De-Referencia/Caso-De-Estudio.md` §3 (HC-7).
