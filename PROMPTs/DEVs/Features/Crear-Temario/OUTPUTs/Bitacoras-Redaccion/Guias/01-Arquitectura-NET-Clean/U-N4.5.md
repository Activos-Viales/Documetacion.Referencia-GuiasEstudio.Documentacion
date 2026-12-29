<a id="u-n4-5"></a>
## U-N4.5 Ingreso y vista por nivel

Marca PPS: esencial (los niveles 1 y 2 del compromiso)<!-- etapa 6: PC:L178 -->

**Qué es.** Al terminar [U-N3.4](#u-n3-4)<!-- etapa 6 -->, la API del tramo ya decide qué puede hacer cada nivel: el nivel 1 (Consulta) lee y, si intenta un alta, recibe 403. El panel, en cambio, todavía le muestra a todos lo mismo: el mismo botón «Nuevo tramo» y las mismas páginas, aunque después la API diga que no. El caso de estudio pide que quien consulta «ve todo y no modifica, ni por panel ni por API» (`Caso-De-Estudio.md` §3, HC-7)<!-- etapa 6: PA:L207 -->. Esta unidad enseña dos cosas del lado de la pantalla: qué ve quien llega a una página protegida, sin sesión o sin el nivel, y cómo el panel muestra a cada nivel sólo lo que la API le va a permitir. Y mide la pregunta del título: con la pantalla perfecta y la API sin su regla, el nivel 1 da de alta igual. Ocultar un botón no protege nada.

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), que tiene a su cargo los niveles 1 y 2. Toca el alta y la consulta del tramo (E1). Los usuarios son los del marco de referencia (`Marco-De-Referencia.md`, sección 4, «Actores»): consulta (nivel 1), carga (nivel 2) y el administrador del primer arranque (nivel 4). Las siglas del caso son las del marco de referencia (`MR`): los escenarios E1 a E7 ([§2](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-escenarios)), los contextos C1 a C5 ([§3](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-contextos)), donde C1 es el método, tradicional o SDD, y los incrementos I0 a I7 ([§5](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-incrementos)).

**Qué deja.** Un panel que muestra u oculta cada acción según el nivel con las políticas de la API (el mismo nombre y los mismos roles, leídos de `Contracts`), un estado «sin permiso» que dice qué puede hacer la persona y a quién pedir más, y la explicación, medida, de por qué eso no reemplaza la autorización del servidor. Se comprueba con el punto 1 de la definición de terminado del Plan de Trabajo de la PPS, «criterios de aceptación demostrados ante un compañero»<!-- etapa 6: PA:L239 -->, con el criterio de consulta que pide el caso<!-- etapa 6: PA:L207 -->: aquí, el criterio 3 de HC-7 («Dado un usuario de nivel 1 en el panel, cuando intenta la misma operación, entonces recibe la misma negativa, porque el panel pasa por la API»), que [U-N3.4](#u-n3-4)<!-- etapa 6 --> dejó para esta unidad, más el 4 visto desde el panel. Los pasos 10 a 12 de la `SALIDA.md` de EJ-N4.12, repetidos ante otra persona, lo muestran en la parte del tramo. La del bacheo todavía no: el alta del bacheo está en EJ-N4.11 ([U-N4.3](#u-n4-3)), sin niveles, y su vista por nivel llega cuando las dos ramas de la cadena se unan.

**Qué hay que saber antes.**
- [U-N3.3](#u-n3-3)<!-- etapa 6 --> (guía 1, la autenticación): la cookie de sesión que emite la API y el panel reenvía, la página de ingreso del panel, `LoginPath` y la vuelta a una dirección local después de ingresar.
- [U-N3.4](#u-n3-4)<!-- etapa 6 --> (guía 1, la autorización por niveles): los niveles como roles, las políticas `Lectura` y `AltaYModificacion` en `Contracts`, la política de respaldo y el 403. [T-N3.4.5](#t-n3-4-5)<!-- etapa 6 --> explica por qué, en la variante de los ejemplos, quien rechaza es la API.
- [U-N4.3](#u-n4-3) (guía 1, formularios y ABM): `EditForm`, el acuse que sale de la respuesta y el rechazo del Core dentro del formulario.
- [U-N4.2](#u-n4-2), [T-N4.2.2](#t-n4-2-2) (guía 1, el inventario de estados): «sin permiso» es uno de los seis estados mínimos de una pantalla.
- [U-N4.9](#u-n4-9) (guía 1, el cascarón del panel): la barra superior con el menú de usuario, donde ahora aparece el nivel.
- La historia HC-7 y la matriz nivel × operación se dan hechas en `Caso-De-Estudio.md` §3 y §6; las historias se aprenden a escribir en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Ejemplo base: EJ-N4.12 (AC, construido).** Atraviesa [T-N4.5.1](#t-n4-5-1) y [T-N4.5.2](#t-n4-5-2); cada una lo nombra y usa una parte. [U-N4.3](#u-n4-3) lo cita.
- **Qué demuestra:** cómo el panel refleja lo que la API ya permite a cada nivel. Una cuenta de nivel 1 ve la lista de tramos sin el botón «Nuevo tramo», con la marca «sólo consulta»; si escribe la dirección del alta, el servidor del panel la manda a la página «sin permiso». Una de nivel 2 ve el botón, abre el formulario y da de alta: el panel le pasa a la API lo escrito con la cookie de la persona y muestra lo que la API responde. Si la API dice 403, el panel muestra «sin permiso». Y la falla que importa: con el panel intacto y la política del alta borrada en la API, el nivel 1 da de alta llamando a la API.
- **Precondiciones:** la carpeta de EJ-N3.11 ([U-N3.4](#u-n3-4)<!-- etapa 6 -->), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base y el recorrido de punta a punta, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, leído con `docker image inspect` el 2026-12-09). Las cuentas de las pruebas y sus claves se inventan en cada corrida, y los datos son los del conjunto de ejemplo del caso (`sembrar.sql`): ILUSTRATIVOS.
- **Qué suma a EJ-N3.11, sólo en el panel:** las dos políticas de la API y `AccessDeniedPath` en `Program.cs`; `AuthorizeRouteView` en el enrutador; el estado «sin permiso» y su página; el botón del alta dentro de `AuthorizeView`; una página de alta mínima, `/tramos/nuevo`, que pasa por la API; el nivel en el menú de usuario; y las pruebas de todo eso. El dominio, los casos de uso, las migraciones y la API no cambian.
- **Paquetes y migraciones:** ninguno nuevo. `AuthorizeView`, `AuthorizeRouteView` y las políticas del panel vienen con el framework; las pruebas usan bUnit 2.15.2 y `Microsoft.AspNetCore.Mvc.Testing` 10.0.11, las versiones fijadas en `Directory.Packages.props` de la raíz del repositorio de guías. El paso 2 de su `SALIDA.md` comprueba que no hay cambios del modelo sin migrar.
- **Resultado esperado, medido:** 145 pruebas en verde sin base (y 65 ignoradas, las de base) y 210 con base, 19 de ellas nuevas del panel; cuatro fallas provocadas (pasos 6, 7, 11 y 12); el recorrido con `curl` como navegador, con el nivel 1 y el 2 (pasos 10.1 a 10.3; el nivel 4 se prueba en el paso 5).
- **Dónde:** `Ejemplos/01-Clean/EJ-N4.12-Consulta-Sin-Permiso/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09, y los pasos 15 a 17, del ingreso con la API detenida, del 2026-12-10), en la revisión `dbde341`.

Un límite de este paso, para no confundirse al mirar la pantalla: la lista y el detalle de tramos del panel todavía muestran los datos de ejemplo escritos en el panel (`Datos/DatosDeEjemplo.cs`), no los de la API. El tramo que se da de alta se ve en la API, no en la lista.

**Temas.** [T-N4.5.1 Ingreso y ruta protegida](#t-n4-5-1) · [T-N4.5.2 Vista por nivel](#t-n4-5-2)

<a id="t-n4-5-1"></a>
### T-N4.5.1 Ingreso y ruta protegida

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N4.12 (AC, construido; ver la [apertura](#u-n4-5)); EJ-N4.8 (E: código existente en el laboratorio público, salida del 2026-12-09)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir qué ve quien pide una página del panel que no le corresponde: sin sesión, la página de ingreso, con la dirección pedida para volver; con sesión y sin el nivel, el estado «sin permiso». Y a saber qué pieza lo resuelve en cada caso, porque en el panel de los ejemplos no es la que uno espera.

**Qué se necesita.** [U-N3.3](#u-n3-3)<!-- etapa 6 --> (la cookie, `LoginPath` y la página de ingreso) y [U-N3.4](#u-n3-4)<!-- etapa 6 --> (las políticas).

Una página protegida es una página que declara qué pide para abrirse: sesión, o una política. Blazor trae un componente para el enrutador, `AuthorizeRouteView`, que mira esa declaración antes de dibujar la página y, si no se cumple, dibuja otra cosa: el contenido de `NotAuthorized`. Pero el panel de los ejemplos dibuja sus páginas en el servidor, en cada pedido, y ahí el pedido lo atiende primero ASP.NET Core: la redirección a `LoginPath` o a `AccessDeniedPath` sale antes de que el enrutador exista, y por eso en este panel `NotAuthorized` no llega a actuar. Esta sección enseña las dos capas, cuál responde en cada modo y por qué conviene tener las dos bien escritas.

#### 2. Definición

**¿Qué ve quien llega a una página protegida sin haber ingresado?**

**Respuesta: la página de ingreso, a la que lo manda el servidor con la dirección que pidió, para volver a ella después de ingresar; el enrutador tiene su propia respuesta, `NotAuthorized`, pero en las páginas que se dibujan en el servidor no llega a actuar.**

Resuelve que nadie vea una pantalla a medio dibujar, ni datos, antes de saber quién es. En el panel hay dos piezas que pueden responder, y conviene distinguirlas:
- **El servidor (el *pipeline* de ASP.NET Core).** Es la cadena de piezas que atiende cada pedido HTTP ([U-N1.10](#u-n1-10)<!-- etapa 6 -->). Cuando la página pide sesión y el pedido no trae cookie, el esquema de cookie responde con una redirección (un 302, «andá a esta otra dirección») a `LoginPath`, y agrega la dirección pedida en `ReturnUrl`. En EJ-N4.12, sin sesión, `/tramos/nuevo` responde «302 http://localhost/ingreso?ReturnUrl=%2Ftramos%2Fnuevo» (`SALIDA.md`, paso 5). El cuerpo de esa respuesta no se midió en EJ-N4.12; en EJ-N4.8, la misma redirección del esquema de cookie llega con «Content-Length: 0» (parte 4).
- **El enrutador.** Es el componente de Blazor que elige qué página dibujar según la dirección (`Routes.razor`). Con `AuthorizeRouteView` en lugar de `RouteView`, antes de dibujar mira el `[Authorize]` de la página; si no se cumple, dibuja `NotAuthorized`. Microsoft Learn lo describe así: «The user fails an `[Authorize]` condition applied to the component. The markup of the `<NotAuthorized>` element is displayed», y si no se escribe nada, muestra «Not authorized.» (*ASP.NET Core Blazor authentication and authorization*, «Customize unauthorized content with the Router component»).

Cuál de las dos actúa depende del modo en que se dibuja la página. Las páginas del panel no llevan `@rendermode`: se dibujan en el servidor, en cada pedido, y se mandan como HTML; ese modo se llama **SSR estático** (*static server-side rendering*). En ese modo, dice la misma página de Microsoft Learn, «Blazor router features that display `<NotAuthorized>` and `<NotFound>` content aren't operational during static server-side rendering (static SSR) because request processing is entirely handled by ASP.NET Core middleware pipeline request processing and Razor components aren't rendered at all for unauthorized or bad requests», y recomienda las técnicas del servidor, «such as configuring LoginPath». Lo midieron los dos ejemplos: en EJ-N4.12 y en EJ-N4.8 responde siempre el servidor (pasos 5 y 10.1 de EJ-N4.12; paso 3 de EJ-N4.8).

¿Cuándo actúa, entonces, `NotAuthorized`? Con el **ruteo interactivo**: cuando el enrutador corre en un circuito abierto con el navegador y resuelve él mismo cada navegación dentro del panel, sin un pedido nuevo al servidor. Se activa poniendo un modo interactivo en el componente `Routes`, dentro de `App.razor` (`<Routes @rendermode="InteractiveServer" />`), porque «Routable pages use the same render mode as the Router component that rendered the page», y entonces «If the app exhibits root-level interactivity, server-side ASP.NET Core request processing isn't involved after the initial static SSR, which means that the preceding Blazor features work as expected» (Microsoft Learn, *ASP.NET Core Blazor render modes*). La primera carga de cualquier página la sigue atendiendo el servidor. En EJ-N4.12, `App.razor` tiene `<Routes />`, sin modo: en este panel `NotAuthorized` no actúa, por construcción. Está escrito para el día que el panel active el ruteo interactivo, y se probó con bUnit, que dibuja el enrutador sin servidor (paso 5).

**Qué no es:** la autenticación del servidor. Quién es la persona lo decide la cookie que emite la API y verifica el esquema de cookie ([U-N3.3](#u-n3-3)<!-- etapa 6 -->); esta sección sólo decide qué se le muestra a quien no la trae. Tampoco es la regla del alta: una página protegida no impide que alguien llame a la API sin el panel ([T-N4.5.2](#t-n4-5-2)).

**Con sesión, ¿qué ve quien pide una página que su nivel no abre?**

**Respuesta: el estado «sin permiso», en una página propia a la que lo manda el servidor (`AccessDeniedPath`), y no la página de ingreso ni una de error.**

Resuelve que la persona entienda que sí ingresó y que lo que le falta es nivel, no clave. `AccessDeniedPath` es la dirección a la que el esquema de cookie manda cuando la autorización falla con una identidad válida: «The AccessDeniedPath property is used by the handler for the redirection target when handling ForbidAsync» (Microsoft Learn, *CookieAuthenticationOptions.AccessDeniedPath*). En EJ-N4.12 vale `/sin-permiso`, y el nivel 1 que escribe `/tramos/nuevo` recibe «302 http://localhost:5256/sin-permiso?ReturnUrl=%2Ftramos%2Fnuevo», sin cuerpo (`SALIDA.md`, paso 10.1); la página dice el nivel y qué hacer ([T-N4.5.2](#t-n4-5-2)). El enrutador, con ruteo interactivo, haría lo mismo por su lado: su `NotAuthorized` distingue a quien no ingresó (lo manda a ingresar) de quien ingresó sin el nivel (le dibuja «sin permiso»). **Qué no es:** el 403 de la API. El 403 es la respuesta de un servicio a un programa; `AccessDeniedPath` es la pantalla que ve una persona. Tampoco es una página de error: el laboratorio de EJ-N4.8 tiene `AccessDeniedPath = "/Error"` (`Program.cs:L26`, leído en el paso 1 de su `SALIDA.md`), que le diría a quien no tiene permiso que algo se rompió.

**Y después de ingresar, ¿adónde vuelve la persona, sin que un enlace armado por otro la lleve fuera del panel?**

**Respuesta: a la dirección que pidió, si es una ruta local del panel; si no, al inicio.**

Resuelve que el ingreso no corte la tarea: quien abrió un enlace a un tramo vuelve a ese tramo. La dirección viaja en `ReturnUrl` y la página de ingreso la guarda en un campo oculto del formulario. Sólo se acepta una ruta local porque, si no, un enlace armado por otro podría mandar a la persona, ya con sesión, a otro sitio. EJ-N4.8 lo mide: con `returnurl` `/HolaMundo` vuelve a `/HolaMundo`; con `https://otro.sitio/` y con `//otro.sitio/`, a `/` (paso 4). En el panel de los ejemplos la comprobación es `DestinoLocal`, de [U-N3.3](#u-n3-3)<!-- etapa 6 -->, con su prueba. **Qué no es:** la protección de la página. La vuelta es comodidad; si la dirección a la que vuelve pide un nivel que la cuenta no tiene, se repite lo de arriba.

El artefacto que deja la sección es el par de respuestas del panel a una página protegida (a ingresar, a «sin permiso»), configurado en el servidor y en el enrutador. La sección siguiente usa la segunda para decidir qué se dibuja dentro de una página que sí se abre.

```mermaid
flowchart TD
    Pedido["La persona pide /tramos/nuevo"] --> Cookie{"¿Trae la cookie de sesión?"}
    Cookie -->|"No"| Ingreso["302 a LoginPath<br/>/ingreso?ReturnUrl=/tramos/nuevo"]
    Cookie -->|"Sí"| Politica{"¿Cumple la política<br/>que declara la página?"}
    Politica -->|"No"| SinPermiso["302 a AccessDeniedPath<br/>/sin-permiso"]
    Politica -->|"Sí"| Enrutador["El enrutador dibuja la página"]
    Enrutador --> Api["Al enviar, el panel llama a la API,<br/>que vuelve a decidir"]
    Nota["En SSR estático responde el servidor;<br/>NotAuthorized del enrutador actúa sólo<br/>con ruteo interactivo (Routes con @rendermode)"] -.-> Enrutador
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Quien no ingresó va a ingresar y vuelve al tramo que pidió; el nivel 1 que escribe la dirección del alta ve «sin permiso» | C2: en el panel Blazor Server la página la decide el servidor; en un cliente que corre en el dispositivo, como una app MAUI, la decisión de la pantalla se puede saltear, y sólo vale la de la API (ver la parte 2 de [T-N4.5.2](#t-n4-5-2)) |
| E2 | Lo mismo para el alta del bacheo: su endpoint y su página están en EJ-N4.11 ([U-N4.3](#u-n4-3)), sin niveles; la ruta protegida llega cuando las dos ramas de la cadena se unan | — |
| E3 | No aplica: el técnico QGIS trabaja contra la base, no por el panel (`Caso-De-Estudio.md` §6) | — |
| E4 a E7 | No aplica: ninguno depende de qué se muestra a quien no ingresó (E5 es de la guía 7) | — |

En C1 no hay diferencia de resultado: con B, el practicante escribe las dos respuestas a partir del criterio 4 de HC-7 y de la fila «sin permiso» del inventario de estados; con C, esas dos respuestas tienen que estar en la especificación de la pantalla, porque un agente que no las recibe deja la que trae la plantilla, «Not authorized.».

#### 4. Ejemplos concretos

**EJ-N4.12 (AC, construido; ver la [apertura](#u-n4-5)).** Esta sección usa el `Program.cs` del panel, el enrutador, el componente que manda a ingresar y las pruebas del enrutador. Precondiciones: las de la apertura. Resultado esperado: sin sesión, 302 a `/ingreso?ReturnUrl=…`; el nivel 1 en `/tramos/nuevo`, 302 a `/sin-permiso?ReturnUrl=…`; los niveles 2 y 4, el formulario; con bUnit, el enrutador dibuja «sin permiso» al nivel 1 y manda a ingresar a quien no tiene sesión. Dónde: `Ejemplos/01-Clean/EJ-N4.12-Consulta-Sin-Permiso/`, `SALIDA.md` (pasos 5, 6 y 10.1), en la revisión `aa7a889`.

**`src/EJ-N4.12.Tramos.Panel/Program.cs`** (entero, en el repositorio de guías; aquí, las líneas 24 a 36). Respecto de EJ-N3.11 cambian dos cosas: `AccessDeniedPath` (línea 26) y el bloque de autorización, que ahora registra, además de la política de respaldo, las dos políticas de la API con los roles de `Contracts` (líneas 32 a 35). El reenvío de la cookie a la API es el de [U-N3.3](#u-n3-3)<!-- etapa 6 -->.

```csharp
// …
        opciones.Cookie.Name = Sesion.Cookie;
        opciones.LoginPath = "/ingreso";          // sin sesión, el panel manda a la persona a ingresar
        opciones.AccessDeniedPath = "/sin-permiso"; // con sesión y sin el nivel que pide la página: el estado «sin permiso»
    });

// Todo el panel pide sesión, salvo lo que se marca público a propósito: la página de ingreso y las hojas de estilo.
// Las dos políticas son las de la API, con los mismos roles (Contracts): el panel las usa para decidir qué dibuja y
// qué página abre a cada nivel. No protegen los datos: eso lo hace la API, que vuelve a decidir en cada pedido.
builder.Services.AddAuthorizationBuilder()
    .SetFallbackPolicy(new AuthorizationPolicyBuilder().RequireAuthenticatedUser().Build())
    .AddPolicy(Politicas.Lectura, politica => politica.RequireRole(Politicas.QuienesLeen))
    .AddPolicy(Politicas.AltaYModificacion, politica => politica.RequireRole(Politicas.QuienesCargan));
builder.Services.AddCascadingAuthenticationState();   // los componentes saben quién ingresó
// … (el resto, en el archivo)
```

**`src/EJ-N4.12.Tramos.Panel/Components/Routes.razor`**, completo. En EJ-N3.11 el enrutador usaba `RouteView`, que no mira el `[Authorize]` de la página. Su `NotAuthorized` no actúa en este panel, sin ruteo interactivo (parte 2), pero queda escrito y probado.

```razor
<Router AppAssembly="typeof(Program).Assembly" NotFoundPage="typeof(Pages.NotFound)">
    <Found Context="routeData">
        @* AuthorizeRouteView mira el [Authorize] de la página antes de dibujarla. NotAuthorized es lo que dibuja el
           enrutador cuando no se cumple: sin sesión, ir a ingresar; con sesión y sin el nivel, el estado «sin permiso».
           En este panel las páginas se dibujan en el servidor (SSR estático), y ahí responde antes el pipeline de
           ASP.NET Core: LoginPath y AccessDeniedPath, en Program.cs. NotAuthorized actúa en el ruteo interactivo. *@
        <AuthorizeRouteView RouteData="routeData" DefaultLayout="typeof(Layout.MainLayout)">
            <NotAuthorized>
                @if (context.User.Identity?.IsAuthenticated != true)
                {
                    <IrAlIngreso />
                }
                else
                {
                    <SinPermiso />
                }
            </NotAuthorized>
        </AuthorizeRouteView>
        <FocusOnNavigate RouteData="routeData" Selector="h1" />
    </Found>
</Router>
```

**`src/EJ-N4.12.Tramos.Panel/Components/Estados/IrAlIngreso.razor`**, completo. Lleva la dirección pedida, como hace el servidor, para que las dos capas manden al mismo lugar.

```razor
@inject NavigationManager Nav

@* Sin sesión no hay nada que mostrar: se va a ingresar, con la página pedida para volver después. *@

@code {
    protected override void OnInitialized()
    {
        var pedida = "/" + Nav.ToBaseRelativePath(Nav.Uri);
        Nav.NavigateTo($"ingreso?ReturnUrl={Uri.EscapeDataString(pedida)}", forceLoad: true);
    }
}
```

`_Imports.razor` suma tres `@using`: `Microsoft.AspNetCore.Authorization`, `Microsoft.AspNetCore.Components.Authorization` y `Tramos.Panel.Components.Estados`. `SinPermiso.razor` está en [T-N4.5.2](#t-n4-5-2), parte 4.

**`tests/EJ-N4.12.Tramos.Panel.Tests/RutaProtegidaTests.cs`**, completo. bUnit ([T-N5.5.2](#t-n5-5-2), en la guía 2) dibuja componentes de Blazor dentro de una prueba, sin servidor; su autorización es de prueba: la cuenta cumple las políticas que la prueba le dice. Por eso estas pruebas miran lo que decide el enrutador solo.

```csharp
using Bunit;
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Forms;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Contracts.Cuentas;
using Tramos.Panel.Components;

namespace Tramos.Panel.Tests;

/// <summary>
/// Lo que dibuja el enrutador (AuthorizeRouteView) cuando la página pide una política que la cuenta no cumple: el
/// contenido de NotAuthorized. Con bUnit no hay pipeline de ASP.NET Core, así que se ve lo que el enrutador decide
/// solo, como en el ruteo interactivo. Con el servidor de verdad responde antes AccessDeniedPath (VistaPorNivelTests).
/// La autorización de bUnit es de prueba: la cuenta cumple las políticas que se le dicen.
/// </summary>
public class RutaProtegidaTests
{
    private BunitContext ctx = null!;

    [SetUp]
    public void Preparar()
    {
        ctx = new BunitContext();
        ctx.JSInterop.Mode = JSRuntimeMode.Loose;
        ctx.Services.AddSingleton<AntiforgeryStateProvider, TokenDePrueba>();
        ctx.Services.AddHttpClient();
    }

    [TearDown]
    public void Limpiar() => ctx.Dispose();

    private IRenderedComponent<Routes> Ir(string ruta)
    {
        ctx.Services.GetRequiredService<NavigationManager>().NavigateTo(ruta);
        return ctx.Render<Routes>();
    }

    [Test]
    public void Con_sesion_y_sin_la_politica_el_enrutador_dibuja_sin_permiso()
    {
        ctx.AddAuthorization().SetAuthorized("consulta").SetRoles(Niveles.Consulta).SetPolicies(Politicas.Lectura);

        var cut = Ir("tramos/nuevo");

        NUnit.Framework.TestContext.Out.WriteLine($"tramos/nuevo · Consulta -> #sin-permiso: {(cut.FindAll("#sin-permiso").Count == 1 ? "sí" : "no")}; formulario del alta: {(cut.FindAll("#codigo").Count == 1 ? "sí" : "no")}");
        Assert.That(cut.FindAll("#sin-permiso"), Has.Count.EqualTo(1));
        Assert.That(cut.FindAll("#codigo"), Is.Empty, "el formulario del alta no se dibuja");
    }

    [Test]
    public void Con_la_politica_el_enrutador_dibuja_el_formulario()
    {
        ctx.AddAuthorization().SetAuthorized("carga").SetRoles(Niveles.Carga)
            .SetPolicies(Politicas.Lectura, Politicas.AltaYModificacion);

        var cut = Ir("tramos/nuevo");

        NUnit.Framework.TestContext.Out.WriteLine($"tramos/nuevo · Carga -> #sin-permiso: {(cut.FindAll("#sin-permiso").Count == 1 ? "sí" : "no")}; formulario del alta: {(cut.FindAll("#codigo").Count == 1 ? "sí" : "no")}");
        Assert.That(cut.FindAll("#sin-permiso"), Is.Empty);
        Assert.That(cut.FindAll("#codigo"), Has.Count.EqualTo(1));
    }

    [Test]
    public void Sin_sesion_el_enrutador_manda_a_ingresar()
    {
        ctx.AddAuthorization();   // sin SetAuthorized: nadie ingresó

        Ir("tramos/nuevo");

        var destino = ctx.Services.GetRequiredService<NavigationManager>().Uri;
        NUnit.Framework.TestContext.Out.WriteLine($"tramos/nuevo · sin sesión -> {destino}");
        Assert.That(destino, Does.EndWith("/ingreso?ReturnUrl=%2Ftramos%2Fnuevo"));
    }

    private sealed class TokenDePrueba : AntiforgeryStateProvider
    {
        public override AntiforgeryRequestToken? GetAntiforgeryToken() =>
            new("token-de-prueba", "__RequestVerificationToken");
    }
}
```

Lo que imprimieron, junto con las pruebas del servidor de [T-N4.5.2](#t-n4-5-2) (`SALIDA.md`, paso 5, recortado a esta sección):

```text
tramos/nuevo · Consulta -> #sin-permiso: sí; formulario del alta: no
tramos/nuevo · Carga -> #sin-permiso: no; formulario del alta: sí
tramos/nuevo · sin sesión -> http://localhost/ingreso?ReturnUrl=%2Ftramos%2Fnuevo
GET /tramos/nuevo · Consulta -> 302 http://localhost/sin-permiso?ReturnUrl=%2Ftramos%2Fnuevo
GET /tramos/nuevo · sin sesión -> 302 http://localhost/ingreso?ReturnUrl=%2Ftramos%2Fnuevo
```

Las líneas que empiezan con `tramos/nuevo` son de bUnit: el enrutador decide. Las que empiezan con `GET` piden la página al panel de verdad, dentro de la prueba: responde el servidor, con un 302, antes de que el enrutador dibuje nada (para el nivel 1, la prueba comprueba además que el cuerpo llega vacío).

**Falla provocada: la página del alta sin su política** (paso 6). Se borra la línea `@attribute [Authorize(Policy = Politicas.AltaYModificacion)]` de `AltaDeTramo.razor`. Las órdenes, dentro del contenedor del SDK (`SALIDA.md`, paso 6):

```bash
sed -i '/@attribute \[Authorize(Policy = Politicas.AltaYModificacion)\]/d' src/EJ-N4.12.Tramos.Panel/Components/Pages/AltaDeTramo.razor
dotnet build tests/EJ-N4.12.Tramos.Panel.Tests -v q -nologo 2>&1 | grep -E 'Warning\(s\)|Error\(s\)'
dotnet test tests/EJ-N4.12.Tramos.Panel.Tests --no-build --filter 'FullyQualifiedName~VistaPorNivelTests|FullyQualifiedName~RutaProtegidaTests' --logger 'console;verbosity=normal' 2>&1 | grep -E 'GET |tramos/nuevo|Failed |Passed!|Failed!|Expected|But was|Error Message' | grep -v 'https port'
```

Compila sin avisos, y cuatro pruebas se ponen en rojo. Extracto de la salida, con las líneas en el orden de la corrida (la salida completa, en el paso 6 de `SALIDA.md`):

```text
GET /tramos/nuevo · Consulta -> 200 
  Failed Con_sesion_y_sin_la_politica_el_enrutador_dibuja_sin_permiso [32 ms]
  Error Message:
  Expected: property Count equal to 1
  But was:  0
  Failed Sin_sesion_el_enrutador_manda_a_ingresar [2 ms]
  Error Message:
  Expected: String ending with "/ingreso?ReturnUrl=%2Ftramos%2Fnuevo"
  But was:  "http://localhost/tramos/nuevo"
  Failed El_nivel_1_que_escribe_la_direccion_del_alta_va_a_sin_permiso [15 ms]
  Error Message:
  Expected: 302
  But was:  200
GET /tramos/nuevo · sin sesión -> 302 http://localhost/ingreso?ReturnUrl=%2Ftramos%2Fnuevo
sin rol: GET /tramos -> 200; GET /tramos/nuevo -> 200 
  Failed Una_cuenta_sin_rol_lee_pero_no_ve_el_alta [3 ms]
  Error Message:
  Expected: 302
  But was:  200
```

Se lee así: `AuthorizeRouteView` sólo hace cumplir lo que la página declara; sin la marca, el nivel 1 y una cuenta sin rol abren el formulario (200). Sin sesión, el servidor sigue mandando a ingresar («GET /tramos/nuevo · sin sesión -> 302 …/ingreso…», en la misma corrida), porque eso lo cubre la política de respaldo; el enrutador solo, en bUnit, ya no. Y la lista sigue sin el botón para el nivel 1: la vista no se enteró de que la página quedó abierta. Qué pasa si el nivel 1 envía ese formulario está en [T-N4.5.2](#t-n4-5-2).

**El ingreso con la API detenida** (pasos 16 y 17 de `SALIDA.md`, corrida del 2026-12-10). El panel no verifica la clave: la manda a la API. Si la API no contesta, `PostAsJsonAsync` lanza `HttpRequestException`, y sin atraparla el panel respondía 500. **`src/EJ-N4.12.Tramos.Panel/Cuentas/EndpointsDeSesion.cs`**, sólo el punto de ingreso, líneas 19 a 46, que es lo que cambió; la página de ingreso suma el estado `sin-api`, con su aviso.

```csharp
        app.MapPost("/cuenta/ingreso", async (HttpContext http, [FromForm] string? usuario, [FromForm] string? clave,
            [FromForm] string? returnUrl, IHttpClientFactory clientes) =>
        {
            var api = clientes.CreateClient(ApiDeTramos.Nombre);
            try
            {
                using var respuesta = await api.PostAsJsonAsync("api/cuentas/ingreso",
                    new IngresoRequest(usuario ?? "", clave ?? ""));

                if (respuesta.StatusCode != HttpStatusCode.NoContent
                    || !respuesta.Headers.TryGetValues("Set-Cookie", out var cookies))
                    return Results.Redirect($"/ingreso?estado=rechazado&ReturnUrl={Uri.EscapeDataString(DestinoLocal(returnUrl))}");

                // La API la arma en un pedido HTTP (loopback), y por eso sin Secure. Si el navegador llegó por HTTPS,
                // el panel se lo pone: así la cookie no viaja nunca por HTTP.
                foreach (var cookie in cookies)
                    http.Response.Headers.Append("Set-Cookie",
                        http.Request.IsHttps && !cookie.Contains("; secure", StringComparison.OrdinalIgnoreCase)
                            ? cookie + "; secure"
                            : cookie);
                return Results.Redirect(DestinoLocal(returnUrl));
            }
            catch (HttpRequestException)
            {
                // Sin la API, nadie puede verificar la clave: la persona vuelve a la página de ingreso con un aviso,
                // y no a una página de error (sin este catch, el panel respondía 500).
                return Results.Redirect($"/ingreso?estado=sin-api&ReturnUrl={Uri.EscapeDataString(DestinoLocal(returnUrl))}");
            }
```

Con la API detenida, el ingreso de `carga` vuelve a la página de ingreso con el aviso:

```text
$ curl -s -o /dev/null -w "API 5071: %{http_code}\n" http://localhost:5071/capas
API 5071: 000
[rc=7]
$ ingresar
HTTP/1.1 302 Found
Location: /ingreso?estado=sin-api&ReturnUrl=%2Ftramos
[rc=0]
$ curl -s 'http://localhost:5256/ingreso?estado=sin-api&ReturnUrl=%2Ftramos' | grep -oE '<p class="msg-state"[^>]*>[^<]*' | acentos
<p class="msg-state" role="alert">El panel no pudo comunicarse con el sistema. Probá de nuevo en unos minutos.
[rc=0]
```

La falla provocada (paso 17) vuelve al archivo de antes, sin el `try`: el mismo ingreso da `HTTP/1.1 500 Internal Server Error`, y el registro del panel, `System.Net.Http.HttpRequestException: Connection refused`. `ingresar` es una función del guion de la corrida: pide el token del formulario y manda el POST a `/cuenta/ingreso` con `curl`, como en el paso 10.1.

**EJ-N4.8 (E: código existente en el laboratorio público, salida del 2026-12-09).** Demuestra el ingreso y la ruta protegida de una aplicación Blazor con cookie, tal como está en el laboratorio: `[Authorize]` en las páginas, `AuthorizeRouteView` con un `NotAuthorized` que manda a `/login?estado=sesion-requerida`, y la página de ingreso que guarda `returnurl`. Precondiciones: el SDK de .NET 10 y un clon limpio del laboratorio, sin base. Resultado esperado: sin sesión, la página de ingreso por un 302 del servidor; después de ingresar, la vuelta a la dirección pedida si es local. Dónde: el laboratorio público [Lab-E2E.WebBlazor, en `1f02f40`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/tree/1f02f402054f8b256489e875e10879852dcfc16d): el enrutador en [`src/WebBlazor.Login/Components/Routes.razor`, L3-L13](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/1f02f402054f8b256489e875e10879852dcfc16d/src/WebBlazor.Login/Components/Routes.razor#L3-L13) y la página en [`Components/Pages/Account/Login.razor`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/1f02f402054f8b256489e875e10879852dcfc16d/src/WebBlazor.Login/Components/Pages/Account/Login.razor) (los dos, sin cambios desde `946d023`, 2026-09-18); la salida, en `Ejemplos/01-Clean/EJ-N4.8-Ingreso-Y-Ruta-Protegida/SALIDA.md`, en la revisión `73a6603`. No se copia: se cita. Su credencial está escrita en el código: es el «malo» de EJ-N3.8 ([T-N3.3.2](#t-n3-3-2)<!-- etapa 6 -->), y aquí sólo se usa para ingresar.

Lo que mostró la corrida, con `curl` como navegador (pasos 3 y 4):

```text
$ curl -s -i http://localhost:5300/HolaMundo | grep -E '^(HTTP|Location|Content-Length)'
HTTP/1.1 302 Found
Content-Length: 0
Location: http://localhost:5300/login?returnurl=%2FHolaMundo
[rc=0]
```

El 302 lo arma el servidor, con `LoginPath` y `ReturnUrlParameter = "returnurl"`, no el `NotAuthorized` del enrutador, que mandaría a `?estado=sesion-requerida`. El ejemplo deja ver un detalle de diseño: las dos capas mandan a lugares distintos, y la del enrutador no lleva la dirección pedida (`Routes.razor:L8`, leída en el paso 1; no se vio actuar). Si el laboratorio activara el ruteo interactivo, esa capa respondería en las navegaciones dentro de la aplicación ya cargada, y la persona no volvería a la página que pidió. Por eso en EJ-N4.12 `IrAlIngreso` arma la misma dirección que el servidor.

#### 5. Preguntas guía

- En tu panel, ¿qué pieza responde a quien pide una página protegida sin sesión: el servidor o el enrutador? ¿En qué modo se dibuja esa página?
  *Pista:* las dos piezas y los dos modos del primer bloque de [T-N4.5.1, parte 2](#t-n4-5-1).
- ¿Las dos capas mandan al mismo lugar, con la dirección pedida? Si no, ¿qué ve la persona en cada modo?
  *Pista:* el primer bloque de [T-N4.5.1, parte 2](#t-n4-5-1) y `IrAlIngreso.razor` en la parte 4; EJ-N4.8, al final de la parte 4, es un caso en que no coinciden.
- Con sesión y sin el nivel, ¿la persona ve «sin permiso», la página de ingreso o una página de error? ¿Qué prueba lo afirma?
  *Pista:* el segundo bloque de [T-N4.5.1, parte 2](#t-n4-5-1) y lo que imprimieron las pruebas en la parte 4.
- ¿Qué prueba se pone en rojo si alguien borra el `[Authorize]` de una página que escribe?
  *Pista:* la falla provocada del paso 6, en [T-N4.5.1, parte 4](#t-n4-5-1).
- ¿Cuándo no aplica? En una página pública a propósito (la de ingreso, las hojas de estilo), que se marca con `AllowAnonymous` y queda fuera de la política de respaldo.
  *Pista:* los comentarios del `Program.cs` del panel en [T-N4.5.1, parte 4](#t-n4-5-1), y la política de respaldo en [U-N3.4](#u-n3-4)<!-- etapa 6 -->.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `RouteView` sin autorización, y cada página pregunta adentro si hay sesión | `AuthorizeRouteView` y cada página declara su política con `[Authorize]` |
| `NotAuthorized` vacío: la persona lee «Not authorized.» | `NotAuthorized` distingue sin sesión (a ingresar) de sin nivel («sin permiso») |
| `AccessDeniedPath` a una página de error, o sin configurar | `AccessDeniedPath` a la página «sin permiso», que dice el nivel y qué hacer |
| El enrutador manda a ingresar sin la dirección pedida, y el servidor con ella | Las dos capas mandan al mismo lugar, con `ReturnUrl` |
| Probar la ruta protegida sólo con bUnit | Probar también la respuesta del servidor (302, a dónde, sin cuerpo), que es la que ve la persona en SSR estático |

**Antipatrones.** Confiar en `NotAuthorized` en un panel con páginas en SSR estático: no se ve nunca. Volver a cualquier `ReturnUrl` sin comprobar que sea local. Dejar una página que escribe sin `[Authorize]` porque «el botón no aparece».

**Puntos clave.**
- Una página protegida declara qué pide; `AuthorizeRouteView` lo hace cumplir en el enrutador, y el esquema de cookie en el servidor.
- En SSR estático responde el servidor: `LoginPath` sin sesión y `AccessDeniedPath` sin nivel. `NotAuthorized` actúa sólo con ruteo interactivo (`<Routes @rendermode=…>`), después de la primera carga.
- Sin sesión, a ingresar con la dirección pedida; con sesión y sin nivel, «sin permiso». Nunca una página de error.
- Después de ingresar se vuelve a la dirección pedida sólo si es local.
- Proteger la página no protege los datos: la API se puede llamar sin el panel ([T-N4.5.2](#t-n4-5-2)).

#### 7. Anexo

**Plantilla comentada de las dos respuestas.** Sin archivo propio: son dos lugares del panel.

```csharp
// Program.cs del panel
.AddCookie(esquema, opciones =>
{
    opciones.LoginPath = "/ingreso";            // ¿Adónde va quien no ingresó? ¿Esa página es pública?
    opciones.AccessDeniedPath = "/sin-permiso"; // ¿Adónde va quien ingresó y no tiene el nivel? ¿Qué le dice?
});
```

```razor
@* Routes.razor *@
<AuthorizeRouteView RouteData="routeData" DefaultLayout="typeof(Layout.MainLayout)">
    <NotAuthorized>
        @* ¿Distingue sin sesión de sin nivel? ¿Manda al mismo lugar que el servidor, con la dirección pedida? *@
    </NotAuthorized>
</AuthorizeRouteView>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `LoginPath` | ¿Adónde va quien no ingresó, y vuelve después a la página que pidió? |
| `AccessDeniedPath` | ¿Qué ve quien ingresó sin el nivel? ¿Le dice qué puede hacer y a quién pedir más? |
| `[Authorize(Policy = …)]` en la página | ¿Qué política pide esta página? ¿Es la misma que pide la API para la operación? |
| `NotAuthorized` | ¿Qué dibuja el enrutador cuando la página se abre en el ruteo interactivo? |
| Vuelta | ¿Se comprueba que la dirección de vuelta sea local? |

**Lista de verificación.**
- [ ] El enrutador usa `AuthorizeRouteView`.
- [ ] Toda página que escribe declara su política con `[Authorize(Policy = …)]`.
- [ ] `LoginPath` y `AccessDeniedPath` están configurados, y `AccessDeniedPath` lleva a «sin permiso».
- [ ] `NotAuthorized` distingue sin sesión de sin nivel, y manda al mismo lugar que el servidor.
- [ ] Hay una prueba de la respuesta del servidor (302 y destino) para sin sesión y para sin nivel.
- [ ] La vuelta después de ingresar sólo acepta rutas locales.

**Fuentes.** [Microsoft Learn, *ASP.NET Core Blazor authentication and authorization*](https://learn.microsoft.com/en-us/aspnet/core/blazor/security/?view=aspnetcore-10.0), «Customize unauthorized content with the Router component» y «`AuthorizeView` component» (actualizada el 2026-12-02; consultada el 2026-12-09); [Microsoft Learn, *ASP.NET Core Blazor render modes*](https://learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0), «Apply a render mode to a component definition» y «Static server-side rendering (static SSR)» (actualizada el 2026-12-02; consultada el 2026-12-09); [Microsoft Learn, *CookieAuthenticationOptions.AccessDeniedPath*](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.authentication.cookies.cookieauthenticationoptions.accessdeniedpath?view=aspnetcore-10.0) (actualizada el 2026-04-15; consultada el 2026-12-09); [Lab-E2E.WebBlazor en `1f02f40`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/tree/1f02f402054f8b256489e875e10879852dcfc16d) (consultado el 2026-12-09); `Ejemplos/01-Clean/EJ-N4.12-Consulta-Sin-Permiso/` y `Ejemplos/01-Clean/EJ-N4.8-Ingreso-Y-Ruta-Protegida/` (2026-12-09).

<a id="t-n4-5-2"></a>
### T-N4.5.2 Vista por nivel

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N4.12 (ver la [apertura](#u-n4-5))

#### 1. Resumen ejecutivo

**Qué se aprende.** A mostrar a cada nivel sólo las acciones que la API le va a permitir, con las políticas de la API (el mismo nombre y los mismos roles); a mostrar el estado «sin permiso» cuando la persona igual llega a una acción que no le corresponde; y a explicar, con una medida, por qué nada de eso protege los datos.

**Qué se necesita.** [T-N4.5.1](#t-n4-5-1), [T-N4.2.2](#t-n4-2-2) (el inventario de estados) y las políticas de [T-N3.4.3](#t-n3-4-3)<!-- etapa 6 -->.

Una pantalla que muestra un botón que después da 403 confunde a la persona: le ofrece algo que no puede hacer. Una pantalla que lo oculta es más clara, y eso es todo lo que hace: sirve a la persona, no a la seguridad. El Plan de Trabajo de la PPS lo pide con todas las letras, «Autorización siempre en el servidor»<!-- etapa 6: PA:L255 -->, y en la misma línea anota el defecto del sistema de referencia que motiva la regla: muestra acciones deshabilitadas que igual se ejecutan. EJ-N4.12 mide las dos mitades: la pantalla que refleja bien y la API que decide.

#### 2. Definición

**¿Cómo refleja la pantalla lo que el servidor ya permite a cada nivel?**

**Respuesta: dibujando cada acción sólo para quien cumple la política que la API exige para esa operación, con el mismo nombre y los mismos roles, y mostrando a los demás que la pantalla es de sólo consulta.**

Resuelve que nadie vea una acción que va a ser rechazada. En Blazor, el componente `AuthorizeView` «selectively displays UI content depending on whether the user is authorized» (Microsoft Learn, «`AuthorizeView` component»), y acepta una política: `<AuthorizeView Policy="…">`, con un bloque `Authorized` para quien la cumple y otro `NotAuthorized` para quien no. La clave está en **cuál** política: la que la API pide para la operación. En EJ-N4.12 el botón «Nuevo tramo» va dentro de `AuthorizeView Policy="@Politicas.AltaYModificacion"`, el nombre de la política que la API pone en `POST /api/tramos`, con los mismos roles, leídos de `Contracts`. Si el panel tuviera su propia lista de niveles, el día que una cambie y la otra no la vista mentiría; lo que se cumple, igual, es lo de la API. Un límite, declarado: el nombre y los roles vienen de `Contracts`, pero la regla se escribe en las dos aplicaciones, una vez en el `Program.cs` del panel (parte 4 de [T-N4.5.1](#t-n4-5-1)) y otra en el de la API ([U-N3.4](#u-n3-4)<!-- etapa 6 -->). Si la API sumara un requisito a la política, la vista mentiría igual. Juntarlas en una sola extensión compartida, en `Contracts`, lo evitaría; es criterio de esta guía y en EJ-N4.12 no se construyó. El rol llega en la cookie que emitió la API ([U-N3.4](#u-n3-4)<!-- etapa 6 -->), y el panel no lo vuelve a buscar. **Qué no es:** la autorización. El Plan la pone en el servidor: «usuarios del panel con el sistema de identidad de la plataforma y autorización en el servidor»<!-- etapa 6: PC:L232 -->. La vista sólo la refleja.

**Si la pantalla esconde la acción, ¿qué impide que alguien la haga igual?**

**Respuesta: nada de la pantalla; lo impide la política de la API, que vuelve a decidir en cada pedido, venga del panel o no.**

Resuelve el error más caro de esta unidad: creer que lo oculto está protegido. Una persona con sesión de nivel 1 puede escribir la dirección de la página del alta, o llamar a la API con su cookie sin pasar por el panel. Microsoft Learn lo dice para el código que corre en el dispositivo: «authorization code executing on the client can't be trusted to absolutely enforce access rules or control the display of client-side content», y «client-side authentication checks can be bypassed because all client-side code can be modified by users» (*ASP.NET Core Blazor authentication and authorization*, introducción y «Client-side Blazor authentication»). En el panel Blazor Server el `AuthorizeView` corre en el servidor, pero la API sigue siendo una puerta aparte. EJ-N4.12 lo mide con la falla provocada del paso 12: con el panel intacto (el nivel 1 no ve el botón, y la página del alta lo manda a «sin permiso») y la política del alta borrada en la API, el nivel 1 llama a la API con su cookie y da de alta un tramo: «HTTP/1.1 201 Created». **Qué no es:** una regla de negocio en la pantalla. La guía de UX de Lab-Documentos llama antipatrón a «La regla de negocio disfrazada de interacción»: escrita sólo en la pantalla, «El día que aparezca una API, la regla no existirá del lado del servidor» (guía de UX de Lab-Documentos, en adelante `DOC-UX`<!-- etapa 6: DOC-UX:L415 -->). Aquí la API ya existe, y la falla del paso 12 es exactamente eso.

**¿Qué le dice la pantalla a quien ingresó pero su nivel no alcanza para lo que pidió?**

**Respuesta: el estado «sin permiso»: que su cuenta no tiene permiso para esa acción, qué puede hacer con su nivel y a quién pedir más; sin el código del error ni la regla que falló.**

Resuelve que la persona sepa que no se rompió nada y qué hacer. Es el mismo estado al que manda el servidor en [T-N4.5.1](#t-n4-5-1) (segunda pregunta); aquí importa qué dice. Es uno de los seis estados mínimos de una pantalla, «vacío, cargando, con datos, error recuperable, error no recuperable y sin permiso» (`DOC-UX`<!-- etapa 6: DOC-UX:L103 -->; [T-N4.2.2](#t-n4-2-2)), y la misma guía de UX, en su flujo de ejemplo, le pide «explicar quién autoriza y ofrecer solicitud» (`DOC-UX`<!-- etapa 6: DOC-UX:L212 -->). El de EJ-N4.12 cumple la primera mitad, porque dice a quién pedir el nivel, pero no la segunda: no ofrece pedirlo desde la pantalla. Es un límite del ejemplo. En EJ-N4.12 el estado sale de dos lugares: de la página adonde manda el servidor (`AccessDeniedPath`, [T-N4.5.1](#t-n4-5-1)) y de la respuesta de la API, cuando el alta vuelve con 403. En ese caso el panel no vuelve a mostrar el formulario, porque no hay nada que corregir. **Qué no es:** el rechazo de una regla. Un código de tramo repetido da 422, y el panel lo muestra dentro del formulario con lo escrito intacto ([U-N4.3](#u-n4-3)); la autorización no es validación de negocio. Tampoco es el vacío: «no hay tramos» y «no podés ver tramos» son estados distintos.

El artefacto que deja la sección es la vista por nivel de una pantalla: qué acción dibuja a cada nivel, con qué política, y qué dice el estado «sin permiso». Lo usa la guía de usuario por nivel ([H-1](#h-1)), que se construye en I5, y lo prueba celda por celda la guía 2 ([U-N5.3](#u-n5-3)<!-- etapa 6 -->), desde la API.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El nivel 1 ve la lista de tramos «sólo consulta» y sin el botón del alta; el nivel 2 ve el botón y da de alta por la API; si la API dice 403, el panel muestra «sin permiso» | C2: en Blazor Server la vista se decide en el servidor; en un cliente que corre en el dispositivo (la captura MAUI de la extensión opcional `X`; `Marco-De-Referencia.md` §3, C2) la vista se puede alterar, y la regla vale menos todavía si no está en la API. C3: el compromiso construye los niveles 1 y 2; el 3 no tiene rol en este paso |
| E2 | La misma vista para el alta del bacheo, con la misma política. El alta del bacheo está en EJ-N4.11 ([U-N4.3](#u-n4-3)), sin niveles; su vista por nivel llega cuando las dos ramas de la cadena se unan | — |
| E3 | No aplica: el técnico QGIS no usa el panel | — |
| E4 a E7 | No aplica: ninguno depende de qué acciones se muestran por nivel | — |

En C1, B frente a C: con B, la vista sale de leer la matriz nivel × operación columna por columna y poner cada acción dentro de su política; con C, la especificación de la pantalla tiene que nombrar la política de cada acción, y la falla del paso 12 sirve de prueba de aceptación: si la tarea sólo pide «ocultar el botón al nivel 1», el agente puede cumplirla con la API abierta.

#### 4. Ejemplos concretos

**EJ-N4.12 (ver la [apertura](#u-n4-5)).** Esta sección usa la lista con la vista por nivel, el estado «sin permiso» y su página, el nivel en el menú, la página del alta que pasa por la API y las pruebas de todo eso. Resultado esperado: el nivel 1 ve «sólo consulta» y no el botón, y en `/tramos/nuevo` va a «sin permiso»; los niveles 2 y 4 ven el botón y el formulario; con la API falsa, 201 da el acuse, 403 da «sin permiso» y 422 el motivo; de punta a punta, con la API de verdad, el nivel 1 recibe 403 de la API y el nivel 2 da de alta. Dónde: `Ejemplos/01-Clean/EJ-N4.12-Consulta-Sin-Permiso/`, `SALIDA.md` (pasos 5, 7, 10, 11 y 12), en la revisión `aa7a889`.

**`src/EJ-N4.12.Tramos.Panel/Components/Pages/ListaDeTramos.razor`**, lo que cambia frente a EJ-N3.11 (la página completa, en su forma de EJ-N4.19, está en [T-N4.9.3](#t-n4-9-3)): en la cabecera, el botón deshabilitado que esperaba al ABM pasa a ser la acción del alta, dentro de `AuthorizeView`.

```razor
    <div class="head__actions">
        @* La vista por nivel: el botón se dibuja sólo para quien cumple la política del alta (niveles 2 y 4).
           Ocultarlo no protege nada: quien no lo ve puede escribir la dirección o llamar a la API. Lo que protege es
           la política, en la página del alta y, sobre todo, en la API. *@
        <AuthorizeView Policy="@Politicas.AltaYModificacion">
            <Authorized>
                <a class="btn btn--primario" href="tramos/nuevo">Nuevo tramo</a>
            </Authorized>
            <NotAuthorized>
                <span class="badge" id="solo-consulta">sólo consulta</span>
            </NotAuthorized>
        </AuthorizeView>
    </div>
```

**`src/EJ-N4.12.Tramos.Panel/Components/Estados/SinPermiso.razor`**, completo. Usa las clases del sistema de diseño V2 que ya trae el panel ([U-N4.9](#u-n4-9)); no suma CSS.

```razor
@* El estado «sin permiso»: la persona ingresó, pero su nivel no alcanza para lo que pidió. Dice qué puede hacer y a
   quién pedir más; no dice qué regla falló. Lo dibujan la página /sin-permiso (adonde manda el servidor), el
   enrutador (NotAuthorized) y el alta, cuando la API responde 403. *@

<div class="section-label">
    <h2>Sin permiso</h2>
    <span class="section-label__rule" aria-hidden="true"></span>
</div>

<p class="msg-state" id="sin-permiso" role="alert">
    Tu cuenta (@nivel) no tiene permiso para esta acción. Con el nivel de consulta se ve todo lo que muestra el
    panel, pero no se cargan ni se cambian datos. Si lo necesitás, pedile el nivel de carga a quien administra el panel.
</p>

<p><a href="@Volver">Volver a los tramos</a></p>

@code {
    /// <summary>Adónde lleva el enlace de vuelta.</summary>
    [Parameter]
    public string Volver { get; set; } = "tramos";

    [CascadingParameter]
    private Task<AuthenticationState>? EstadoDeSesion { get; set; }

    private string nivel = "";

    protected override async Task OnInitializedAsync()
    {
        if (EstadoDeSesion is not null)
            nivel = NivelDeLaSesion.Rotulo((await EstadoDeSesion).User);
    }
}
```

**`src/EJ-N4.12.Tramos.Panel/Components/Pages/SinPermisoPagina.razor`**, completo. Es la página de `AccessDeniedPath`; como no declara política, sólo pide sesión, por la política de respaldo.

```razor
@page "/sin-permiso"

@* Adonde manda el servidor (AccessDeniedPath) a quien pide una página que su nivel no abre. *@

<PageTitle>Sin permiso · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    <a href="">Inicio</a><span class="crumb__sep" aria-hidden="true">/</span>
    <span class="crumb__here" aria-current="page">Sin permiso</span>
</nav>

<div class="head">
    <div>
        <h1>Sin <em>permiso</em></h1>
        <p>La página que pediste no está abierta para tu nivel.</p>
    </div>
</div>

<SinPermiso />
```

**`src/EJ-N4.12.Tramos.Panel/Cuentas/NivelDeLaSesion.cs`**, completo. Traduce el rol a un rótulo para la persona; no decide nada.

```csharp
using System.Security.Claims;
using Tramos.Contracts.Cuentas;

namespace Tramos.Panel.Cuentas;

/// <summary>
/// El nivel de quien ingresó, para mostrarlo. Sale del rol que trae la cookie que emitió la API. Sirve para la vista,
/// no para decidir: lo que cada nivel puede hacer lo deciden las políticas.
/// </summary>
public static class NivelDeLaSesion
{
    public static string Rotulo(ClaimsPrincipal usuario) =>
        usuario.IsInRole(Niveles.Administrador) ? "nivel 4 · Administrador"
        : usuario.IsInRole(Niveles.Carga) ? "nivel 2 · Carga"
        : usuario.IsInRole(Niveles.Consulta) ? "nivel 1 · Consulta"
        : "sin nivel";
}
```

**`src/EJ-N4.12.Tramos.Panel/Components/Layout/Navegacion.razor`**, lo que cambia frente a EJ-N3.11 (el componente completo está en [T-N4.9.1](#t-n4-9-1), y lo que le sumó la sesión, en [U-N3.3](#u-n3-3)<!-- etapa 6 -->): el menú de usuario muestra el nivel donde decía «Sesión del panel».

```razor
                        <div class="user-menu__name">@usuario</div>
                        @* El nivel, para que la persona sepa qué puede hacer. Sale del rol que trae la cookie. *@
                        <div class="user-menu__email" id="nivel">@nivel</div>
```

```csharp
    private string nivel = "";

    protected override async Task OnInitializedAsync()
    {
        if (EstadoDeSesion is not null)
        {
            var sesion = (await EstadoDeSesion).User;
            usuario = sesion.Identity?.Name ?? "";
            nivel = NivelDeLaSesion.Rotulo(sesion);
        }
    }
```

**`tests/EJ-N4.12.Tramos.Panel.Tests/NavegacionTests.cs`**, lo que cambia frente a EJ-N3.11: una prueba nueva, al final de la clase, que dibuja la barra con bUnit para cada nivel y lee el rótulo. `Dibujar` es el ayudante de la clase que ya estaba ([T-N4.9.1](#t-n4-9-1)).

```csharp
    [TestCase("consulta", "Consulta", "nivel 1 · Consulta")]
    [TestCase("carga", "Carga", "nivel 2 · Carga")]
    [TestCase("admin", "Administrador", "nivel 4 · Administrador")]
    public void El_menu_de_usuario_muestra_el_nivel(string usuario, string rol, string esperado)
    {
        ctx.AddAuthorization().SetAuthorized(usuario).SetRoles(rol);

        var cut = Dibujar();

        NUnit.Framework.TestContext.Out.WriteLine($"{usuario} ({rol}) -> {cut.Find("#nivel").TextContent.Trim()}");
        Assert.That(cut.Find("#nivel").TextContent.Trim(), Is.EqualTo(esperado));
    }
```

**`src/EJ-N4.12.Tramos.Panel/Components/Pages/AltaDeTramo.razor`** (entero, en el repositorio de guías; aquí, el comienzo, con la política que pide la página). Es un alta mínima, sin errores por campo, que existe para medir el criterio 3 de HC-7: el formulario completo del alta, con cada estado, es el de [U-N4.2](#u-n4-2) y [U-N4.3](#u-n4-3) (EJ-N4.10 y EJ-N4.20), en otra rama de la cadena. Lo que importa aquí es el `switch`: el 403 de la API se convierte en el estado «sin permiso».

```razor
@page "/tramos/nuevo"
@attribute [Authorize(Policy = Politicas.AltaYModificacion)]
@using System.Text.Json
@inject IHttpClientFactory Clientes
@inject NavigationManager Nav

@* El alta del tramo desde el panel. La página pide la política del alta: a un nivel 1 el servidor ni se la dibuja
   (lo manda a /sin-permiso). Pero quien decide es la API: el panel le manda lo escrito con la cookie de la persona y
   muestra lo que ella responde. Si la API dice 403, el panel muestra «sin permiso», aunque haya dibujado el
   formulario. Sin @rendermode: el formulario viaja por POST y la respuesta se dibuja en el servidor. *@
@* … (el resto, en el archivo) *@
```

**`tests/EJ-N4.12.Tramos.Panel.Tests/VistaPorNivelTests.cs`** (entero, en el repositorio de guías; aquí, una de sus pruebas). Pide las páginas al panel de verdad, dentro de la prueba (`WebApplicationFactory`, la fábrica que levanta la aplicación en memoria; [U-N3.3](#u-n3-3)<!-- etapa 6 -->), con una cookie que lleva el rol, y mira lo que recibe el navegador: el código y el HTML. `SesionDePrueba`, que arma esa cookie, viene de EJ-N3.9 y cambia en este paso (va después de esta prueba).

```csharp
// …
/// <summary>
/// Qué dibuja el panel a cada nivel y qué páginas le abre, sin la API. Cada pedido lleva la cookie de una cuenta con
/// su rol. Lo que se mira es la respuesta del servidor: el estado y el HTML que recibe el navegador.
/// </summary>
// …

    [Test]
    public async Task El_nivel_1_que_escribe_la_direccion_del_alta_va_a_sin_permiso()
    {
        // Ocultar el botón no basta: la dirección se puede escribir. La página del alta pide su política, y el
        // servidor responde antes de dibujarla: la manda a AccessDeniedPath.
        var respuesta = await Pedir("/tramos/nuevo", "consulta", Niveles.Consulta);

        TestContext.Out.WriteLine($"GET /tramos/nuevo · Consulta -> {(int)respuesta.StatusCode} {respuesta.Headers.Location}");
        Assert.That((int)respuesta.StatusCode, Is.EqualTo(302));
        Assert.That(respuesta.Headers.Location!.PathAndQuery, Is.EqualTo("/sin-permiso?ReturnUrl=%2Ftramos%2Fnuevo"));
        Assert.That(await respuesta.Content.ReadAsStringAsync(), Is.Empty, "el enrutador no llegó a dibujar nada");
    }

// … (el resto, en el archivo)
```

**`tests/EJ-N4.12.Tramos.Panel.Tests/SesionDePrueba.cs`**, completo. Frente a EJ-N3.11 cambian `Cookie` y `Ticket`: reciben los roles (`params string[] roles`) y el ticket lleva un `Claim` de rol por cada uno. Sin ese cambio, `Pedir("/tramos", usuario, rol)` no compila.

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

    /// <summary>La cookie de una cuenta con sus roles: el nivel viaja en la cookie como rol, igual que la emite la API.</summary>
    public static string Cookie(IServiceProvider servicios, string usuario, params string[] roles)
    {
        var opciones = servicios.GetRequiredService<IOptionsMonitor<CookieAuthenticationOptions>>()
            .Get(IdentityConstants.ApplicationScheme);
        return $"{Sesion.Cookie}={opciones.TicketDataFormat.Protect(Ticket(usuario, roles))}";
    }

    public static AuthenticationTicket Ticket(string usuario, params string[] roles) => new(
        new ClaimsPrincipal(new ClaimsIdentity(
            [new Claim(ClaimTypes.Name, usuario), .. roles.Select(rol => new Claim(ClaimTypes.Role, rol))],
            IdentityConstants.ApplicationScheme)),
        IdentityConstants.ApplicationScheme);
}
```

**`tests/EJ-N4.12.Tramos.Panel.Tests/AltaDesdeElPanelTests.cs`** (entero, en el repositorio de guías; aquí, la prueba del 403). La prueba que importa es la del 403. Las otras tres, con la misma API falsa (un doble de prueba, [T-N5.2.2](#t-n5-2-2): un manejador HTTP que responde lo que la prueba le dice y guarda el último pedido), miran la cookie y lo escrito que viajan a la API, el acuse del 201 y el rechazo del 422. `EnviarAlta` hace lo que haría el navegador: pide el formulario, toma la cookie antifalsificación y los campos ocultos, y lo envía. El campo oculto `__RequestVerificationToken` es el token antifalsificación que el servidor pone en cada formulario y comprueba cuando vuelve ([U-N3.3](#u-n3-3)<!-- etapa 6 -->); en los recorridos con `curl` de más abajo aparece como `<token>`, porque cambia en cada corrida.

```csharp
// …
    [Test]
    public async Task Con_403_el_panel_muestra_sin_permiso_aunque_haya_dibujado_el_formulario()
    {
        // La cuenta entró al formulario (el panel la vio de nivel 2), pero quien decide es la API. Si responde 403,
        // el panel no dice «guardado» ni muestra un error técnico: muestra el estado «sin permiso».
        api.Responder(HttpStatusCode.Forbidden,
            """{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403}""");

        var doc = await EnviarAlta("RN99990040");

        TestContext.Out.WriteLine($"API 403 -> #sin-permiso: {(doc.QuerySelector("#sin-permiso") is null ? "no" : "sí")}; formulario: {(doc.QuerySelector("form input[name=_handler]") is null ? "no" : "sí")}; acuse: {(doc.QuerySelector("#acuse") is null ? "no" : "sí")}");
        Assert.That(doc.QuerySelector("#sin-permiso"), Is.Not.Null);
        Assert.That(doc.QuerySelector("form input[name=_handler]"), Is.Null, "el formulario no vuelve: no hay nada que corregir");
        Assert.That(doc.QuerySelector("#acuse"), Is.Null);
    }

// … (el resto, en el archivo)
```

Lo que imprimieron las pruebas nuevas de esta sección (`SALIDA.md`, paso 5, recortado):

```text
API 201 -> Tramo RN99990040 guardado.
API 403 -> #sin-permiso: sí; formulario: no; acuse: no
API 422 -> Ya existe un tramo con el código RN99990040.; código: RN99990040
a la API: POST /api/tramos {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
consulta (Consulta) -> nivel 1 · Consulta
carga (Carga) -> nivel 2 · Carga
admin (Administrador) -> nivel 4 · Administrador
GET /tramos · Consulta -> 200; «Nuevo tramo»: no; «sólo consulta»: sí
GET /tramos · Carga -> 200; «Nuevo tramo»: sí; «sólo consulta»: no
GET /tramos · Administrador -> 200; «Nuevo tramo»: sí; «sólo consulta»: no
sin rol: GET /tramos -> 200; GET /tramos/nuevo -> 302 /sin-permiso
```

**Falla provocada: la lista sin la vista por nivel** (paso 7). Se reemplaza el `AuthorizeView` por el botón solo. Una prueba en rojo: «GET /tramos · Consulta -> 200; «Nuevo tramo»: sí; «sólo consulta»: no». Pero la página del alta lo sigue mandando a «sin permiso» («GET /tramos/nuevo · Consulta -> 302 http://localhost/sin-permiso?ReturnUrl=%2Ftramos%2Fnuevo», en la misma corrida). El botón y la página son dos defensas distintas, y ninguna es la de la API. Las órdenes (`SALIDA.md`, paso 7):

```bash
sed -i -e '/<AuthorizeView Policy="@Politicas.AltaYModificacion">/,/<\/AuthorizeView>/c\        <a class="btn btn--primario" href="tramos/nuevo">Nuevo tramo</a>' src/EJ-N4.12.Tramos.Panel/Components/Pages/ListaDeTramos.razor
dotnet build tests/EJ-N4.12.Tramos.Panel.Tests -v q -nologo 2>&1 | grep -E 'Warning\(s\)|Error\(s\)'
dotnet test tests/EJ-N4.12.Tramos.Panel.Tests --no-build --filter 'FullyQualifiedName~VistaPorNivelTests' --logger 'console;verbosity=normal' 2>&1 | grep -E 'GET |Failed |Passed!|Failed!|Expected|But was|Error Message' | grep -v 'https port'
```

**De punta a punta, con la API de verdad** (pasos 10 a 12). La API en `localhost:5071` y el panel en `localhost:5256`, la base sembrada con `sembrar.sql`, y `curl` como navegador, con un archivo de cookies por cuenta. Cómo se levanta, con las órdenes de la `SALIDA.md` (los contenedores, en «Qué se corrió»; después, los pasos 8, 9, 10 y 10.1); las claves van como `<clave>`, y `<token>` es el token antifalsificación del formulario de ingreso (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# paso 8, dentro del contenedor del SDK: la base de la aplicación, desde cero
dotnet ef database drop --force --context TramosDbContext --project src/EJ-N4.12.Tramos.Infrastructure --startup-project src/EJ-N4.12.Tramos.WebAPI --no-build
dotnet ef database update --context TramosDbContext --project src/EJ-N4.12.Tramos.Infrastructure --startup-project src/EJ-N4.12.Tramos.WebAPI --no-build
dotnet ef database update --context CuentasDbContext --project src/EJ-N4.12.Tramos.Infrastructure --startup-project src/EJ-N4.12.Tramos.WebAPI --no-build
# paso 9, en el equipo, desde la carpeta del ejemplo: el conjunto de ejemplo
docker run --rm --network container:ej-n4-12-pg -e PGPASSWORD=guias -v "$PWD/sembrar.sql":/sembrar.sql:ro postgis/postgis:18-3.7 psql -h localhost -U postgres -d tramos -v ON_ERROR_STOP=1 -f /sembrar.sql
# paso 10, dentro del contenedor del SDK: la API y el panel, desde lo compilado
(cd src/EJ-N4.12.Tramos.WebAPI && AdministradorInicial__Usuario=admin AdministradorInicial__Clave=<clave> CuentasDeEjemplo__Clave=<clave> dotnet bin/Debug/net10.0/Tramos.WebAPI.dll --urls http://localhost:5071) &
(cd src/EJ-N4.12.Tramos.Panel && Api__Direccion=http://localhost:5071/ dotnet bin/Debug/net10.0/Tramos.Panel.dll --urls http://localhost:5256) &
# paso 10.1: el ingreso de «consulta» deja su cookie en consulta.txt (para «carga», carga.txt)
curl -s -i -b consulta.txt -c consulta.txt --data-urlencode __RequestVerificationToken=<token> -d usuario=consulta --data-urlencode clave=<clave> -d returnUrl=/tramos http://localhost:5256/cuenta/ingreso | grep -E '^(HTTP|Location|Set-Cookie)'
```

Lo que dice cada paso:

- **10.1, `consulta` en el panel:** el menú dice «nivel 1 · Consulta»; la lista, «sólo consulta» y sin el botón; `/tramos/nuevo`, 302 a `/sin-permiso`, y la página dice el nivel y qué hacer.
- **10.2, `consulta` con la misma cookie, directo a la API:** lo que el botón oculto no impide intentar.

```text
$ curl -s -i -b consulta.txt -X POST -H 'Content-Type: application/json' -d '{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}' http://localhost:5071/api/tramos | grep -E '^(HTTP|Location)|^\{'
HTTP/1.1 403 Forbidden
{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-88d01c6c46289d05dde666be586f5c62-1951520db9934c33-00"}
[rc=0]
```

  La lectura de la API con esa cookie sigue trayendo los dos tramos de `RN9999`: el nivel 1 ve y no modifica (criterios 1 y 2 de HC-7).
- **10.3, `carga` en el panel:** el menú dice «nivel 2 · Carga»; la lista trae el botón; el alta por el panel da «Tramo RN99990040 guardado.» y la API lo lista; la segunda vez, el rechazo de la regla, dentro del formulario: «Ya existe un tramo con el código RN99990040.».
- **11, falla provocada: la página del alta sin su política, con la API intacta.** El nivel 1 abre el formulario (200) y envía `RN99990050`. El panel muestra «sin permiso», porque la API respondió 403, y `RN99990050` no está en la API. Es el criterio 3 de HC-7 medido: aun con la pantalla rota, la negativa llega, porque el panel pasa por la API. En la orden, `<token>` es el token antifalsificación que trajo el formulario, que cambia en cada corrida. La falla se provoca y el panel se vuelve a levantar con estas órdenes (`SALIDA.md`, paso 11):

```bash
sed -i '/@attribute \[Authorize(Policy = Politicas.AltaYModificacion)\]/d' src/EJ-N4.12.Tramos.Panel/Components/Pages/AltaDeTramo.razor
dotnet build src/EJ-N4.12.Tramos.Panel -v q -nologo 2>&1 | grep -E 'Warning\(s\)|Error\(s\)'
(cd src/EJ-N4.12.Tramos.Panel && Api__Direccion=http://localhost:5071/ dotnet bin/Debug/net10.0/Tramos.Panel.dll --urls http://localhost:5256) &
```

```text
$ curl -s -b consulta.txt -c consulta.txt -d _handler=alta-de-tramo --data-urlencode __RequestVerificationToken=<token> -d Pedido.Codigo=RN99990050 -d Pedido.Superficie=Pavimentada -d Pedido.ProgresivaOrigenKm=20 -d Pedido.ProgresivaDestinoKm=31.5 -w '\nHTTP %{http_code}\n' http://localhost:5256/tramos/nuevo | grep -oE 'id="(acuse|rechazo|sin-permiso)"[^>]*>[^<]*|HTTP [0-9]+' | sed -E 's/ +/ /g'
id="sin-permiso" role="alert">
HTTP 200
[rc=0]
```

- **12, falla provocada: el alta de la API sin su política, con el panel intacto.** Se borra `[Authorize(Policy = Politicas.AltaYModificacion)]` del alta en `TramosController.cs`, se compila y se levantan otra vez la API y el panel (`SALIDA.md`, paso 12):

```bash
sed -i '/\[Authorize(Policy = Politicas.AltaYModificacion)\]/d' src/EJ-N4.12.Tramos.WebAPI/Controllers/TramosController.cs
dotnet build EJ-N4.12-Consulta-Sin-Permiso.slnx -v q -nologo 2>&1 | grep -E 'Warning\(s\)|Error\(s\)'
(cd src/EJ-N4.12.Tramos.WebAPI && AdministradorInicial__Usuario=admin AdministradorInicial__Clave=<clave> CuentasDeEjemplo__Clave=<clave> dotnet bin/Debug/net10.0/Tramos.WebAPI.dll --urls http://localhost:5071) &
(cd src/EJ-N4.12.Tramos.Panel && Api__Direccion=http://localhost:5071/ dotnet bin/Debug/net10.0/Tramos.Panel.dll --urls http://localhost:5256) &
```

  El panel sigue igual para el nivel 1 («sólo consulta», sin botón, `/tramos/nuevo` a `/sin-permiso`), pero con la misma cookie:

```text
$ curl -s -i -b consulta.txt -X POST -H 'Content-Type: application/json' -d '{"codigo":"RN99990060","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}' http://localhost:5071/api/tramos | grep -E '^(HTTP|Location)|^\{'
HTTP/1.1 201 Created
Location: http://localhost:5071/api/tramos/5947af5f-1224-42b8-8ef1-0668425bcbe0
[rc=0]
$ curl -s -b consulta.txt 'http://localhost:5071/api/tramos?ruta=RN9999' | grep -oE '"codigo":"[A-Z0-9]+"'
"codigo":"RN99990020"
"codigo":"RN99990030"
"codigo":"RN99990040"
"codigo":"RN99990060"
[rc=0]
```

La pantalla no protegió nada. Comparados, los pasos 11 y 12 responden la pregunta del título: con la pantalla rota y la API intacta, el nivel 1 no escribe; con la pantalla perfecta y la API abierta, escribe. Cada falla se deshace con `cp`, y `cmp` confirma que el archivo volvió a ser el original (pasos 11 y 12); el paso 13 compila la solución así restaurada.

#### 5. Preguntas guía

- Para cada acción de tu pantalla, ¿qué política la dibuja? ¿Es la misma que la API pide para esa operación, leída del mismo lugar?
  *Pista:* el primer bloque de [T-N4.5.2, parte 2](#t-n4-5-2), `ListaDeTramos.razor` en la parte 4 y la tabla de la parte 7.
- ¿Qué ve un usuario de consulta en la pantalla del tramo? ¿Y qué pasa si llama a la API directamente con su cookie? ¿Qué prueba o qué recorrido lo muestra?
  *Pista:* el segundo bloque de [T-N4.5.2, parte 2](#t-n4-5-2) y los pasos 10.1, 10.2 y 12 de la parte 4.
- Si la API responde 403 a una acción que la pantalla dibujó, ¿qué ve la persona? ¿Lo confunde con un rechazo de regla (422)?
  *Pista:* `AltaDesdeElPanelTests.cs` y el paso 11 en [T-N4.5.2, parte 4](#t-n4-5-2); el rechazo de una regla, en el paso 10.3.
- ¿El estado «sin permiso» dice qué puede hacer la persona y a quién pedir más, sin el código del error?
  *Pista:* el tercer bloque de [T-N4.5.2, parte 2](#t-n4-5-2) y `SinPermiso.razor` en la parte 4.
- ¿Cuándo no aplica? En una pantalla que todos los niveles usan igual, como la consulta de tramos: no hay nada que ocultar, y alcanza con la política de lectura de la API.
  *Pista:* el primer bloque de [T-N4.5.2, parte 2](#t-n4-5-2) y la fila «Ver la lista» de la tabla de la parte 7.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El botón está para todos y la API dice 403 al apretarlo | El botón se dibuja sólo para quien cumple la política del alta; los demás ven «sólo consulta» |
| El panel decide con su propia lista de niveles (`if (rol == "Carga")`) | El panel usa los nombres y los roles de las políticas de `Contracts`, los mismos que la API (la regla se escribe en las dos aplicaciones: límite declarado en la parte 2) |
| «Ocultamos el botón, así que está protegido», y la API sin política | La política está en la API, con su prueba del 403; la vista sólo la refleja |
| Un 403 de la API se muestra como «Error 403» o como rechazo dentro del formulario | El 403 se muestra como «sin permiso», con el nivel y a quién pedir más; el 422, como rechazo dentro del formulario |
| La página de un alta sin `[Authorize]`, porque el botón ya no aparece | La página lleva la misma política que el botón |
| El acuse «guardado» después de enviar, sin mirar la respuesta | El acuse sólo con 201 ([U-N4.3](#u-n4-3)) |

**Antipatrones.** Deshabilitar el botón en lugar de ocultarlo y dejar la acción viva: es el defecto que el Plan anota del sistema de referencia<!-- etapa 6: PA:L255 -->. Probar la vista sólo con el nivel que puede. Escribir la regla del nivel en la pantalla y no en la API. Una página que lee datos de la API protegida sólo por la política de respaldo: en EJ-N4.12 una cuenta sin rol abre la lista (paso 5, «sin rol: GET /tramos -> 200»), que todavía muestra datos de ejemplo; cuando la lista lea la API, conviene que pida `Lectura` como la API (criterio de esta guía).

**Puntos clave.**
- La vista por nivel sirve a la persona: le evita ver una acción que va a ser rechazada.
- Usa el nombre y los roles de la política de la API, leídos de `Contracts`; si se escribe aparte, tarde o temprano miente. En EJ-N4.12 la regla todavía se arma en las dos aplicaciones.
- No protege nada: con la pantalla perfecta y la API sin su política, el nivel 1 escribe (paso 12). Quien protege es la API.
- «Sin permiso» es un estado de la pantalla, distinto del rechazo de una regla (422) y del vacío; dice qué hacer y a quién pedir más.
- El criterio 3 de HC-7 se cumple porque el panel pasa por la API: aun con la página abierta por error, la negativa llega (paso 11).

#### 7. Anexo

**La tabla de la vista por nivel de una pantalla.** Sin archivo propio: se escribe junto al inventario de estados de la pantalla ([T-N4.2.2](#t-n4-2-2), parte 7). Esta es la de la lista de tramos de EJ-N4.12:

| Acción | Política (`Contracts`) | Nivel 1 | Nivel 2 y 4 | Qué protege de verdad |
| --- | --- | --- | --- | --- |
| Ver la lista | respaldo (sesión) | la ve, «sólo consulta» | la ve | la política `Lectura` de la API, cuando la lista la lea |
| Nuevo tramo (botón) | `AltaYModificacion` | no lo ve | lo ve | la política del alta de la API |
| `/tramos/nuevo` (página) | `AltaYModificacion` | «sin permiso» | el formulario | la política del alta de la API |

| Columna | Pregunta que la completa |
| --- | --- |
| Acción | ¿Qué puede hacer la persona en esta pantalla, incluida cada página a la que se llega escribiendo la dirección? |
| Política | ¿Qué política de `Contracts` pide la API para esa operación? |
| Una columna por nivel | ¿Qué ve cada nivel: la acción, nada, o la marca «sólo consulta»? |
| Qué protege de verdad | ¿Qué política de la API rechaza a quien no tiene el nivel, y qué prueba la pone en rojo si se borra? |

**Lista de verificación.**
- [ ] Cada acción que escribe está dentro de `AuthorizeView` con la política de la API para esa operación.
- [ ] La página de esa acción lleva la misma política en `[Authorize]`.
- [ ] El 403 de la API se muestra como «sin permiso», sin el formulario y sin el código crudo; el 422, como rechazo dentro del formulario.
- [ ] «Sin permiso» dice el nivel, qué puede hacer y a quién pedir más.
- [ ] Hay una prueba de la vista con el nivel que no puede, y la API tiene la suya del 403 ([U-N3.4](#u-n3-4)<!-- etapa 6 -->).
- [ ] Ninguna lista de niveles está escrita en el panel: se leen de `Contracts`. Si la política se arma en las dos aplicaciones, está dicho como límite.

**Fuentes.** [Microsoft Learn, *ASP.NET Core Blazor authentication and authorization*](https://learn.microsoft.com/en-us/aspnet/core/blazor/security/?view=aspnetcore-10.0), introducción, «Client-side Blazor authentication» y «`AuthorizeView` component» (cita completa en [T-N4.5.1](#t-n4-5-1)); la guía de UX de Lab-Documentos (`DOC-UX`), [`UX-UI-y-Flujo-de-Usuario.md`](https://github.com/hdcm-dev/Lab-Documentos/blob/82b2fe1fdf1b067ce22261d7643d4b548c912e75/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md), L103, L212 y L415, en `82b2fe1` (consultada el 2026-12-09); `01-Marco-De-Referencia/Caso-De-Estudio.md` §3 (HC-7) y §6 (la matriz); `Ejemplos/01-Clean/EJ-N4.12-Consulta-Sin-Permiso/` (2026-12-09).
