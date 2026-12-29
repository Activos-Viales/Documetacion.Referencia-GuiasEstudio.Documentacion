<a id="u-n4-1"></a>
## U-N4.1 Página Interactive Server

Marca PPS: esencial (Plan de Trabajo de la PPS, §2.4, «Panel web»)<!-- etapa 6: PC:L231 -->

**Qué es.** El panel del caso es la pantalla donde la persona de carga da de alta un tramo y la de consulta lo mira, y el Plan de Trabajo de la PPS fija cómo se arma: «Blazor en modo Interactive Server: C# ejecutado en el servidor, conectado al navegador; apto para oficina, no funciona sin conexión» (§2.4)<!-- etapa 6: PC:L231 -->. Esta unidad enseña a declarar ese modo, qué ve la persona cuando se corta la conexión que lo sostiene y cómo se arma una página con piezas reutilizables, los componentes. Qué ve la persona en cada estado de una pantalla (cargando, vacía, con error) es de [U-N4.2](#u-n4-2), y los formularios que llaman al caso de uso, de [U-N4.3](#u-n4-3).

**Para quién.** El practicante (perfiles A, B y C) que arma el panel web del caso, para el alta y la consulta del tramo (E1) y del bacheo (E2), en el cliente web (C2). Los escenarios (E1 a E7) y los contextos (C1 a C5; C1 es el método, tradicional o SDD) son los del [marco de referencia](#mr-escenarios)<!-- etapa 6 --> ([contextos](#mr-contextos)<!-- etapa 6 -->). Es la primera unidad del panel: todas las de N4 la piden.

**Qué deja.** Crear una página con ruta que muestra tramos y los cambia con un botón, en modo Interactive Server, partirla en un componente que recibe el tramo por parámetro y avisa por evento, y explicar qué pasa cuando el circuito se corta. Se comprueba con el punto 4 de la definición de terminado del Plan, «revisada (…), integrada, y el sistema levanta desde cero» (Anexo B)<!-- etapa 6: PA:L239 -->: EJ-N4.1 compila desde la imagen del SDK, pasan sus cuatro pruebas y `/tramos` llega con la marca del circuito (la fila de la unidad en el temario pide «DoD 4»<!-- etapa 6: ART:L842 -->). Criterio de esta guía, sobre la regla general del temario, que suma a cada unidad «una prueba de identificación»<!-- etapa 6: ART:L234 -->: dada la pregunta de [T-N4.1.1](#t-n4-1-1), nombrar el modo y su vecino, WebAssembly.

**Qué hay que saber antes.**
- [U-N1.0](#u-n1-0)<!-- etapa 6 --> (guía 1, «El C# que el proyecto exige»): clase, método, propiedad, `record`, lista.
- [U-N1.3](#u-n1-3)<!-- etapa 6 --> (guía 1, «Inversión e inyección»): registrar un servicio y recibirlo; aquí se recibe en una página con `@inject`.
- [U-N1.10](#u-n1-10)<!-- etapa 6 --> (guía 1, el arranque): las dos mitades de `Program.cs`, servicios y pipeline ([T-N1.10.2](#t-n1-10-2)<!-- etapa 6 -->). El modo se activa con una línea en cada mitad.
- [T-N3.1.1](#t-n3-1-1)<!-- etapa 6 --> (guía 1, HTTP y REST): un pedido, su respuesta y los códigos 200 y 500.
- Correr un contenedor con Docker: [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno). Los ejemplos se corren con la imagen del SDK; no hace falta instalar .NET.
- HTML básico (una tabla, un botón, un enlace): se da por sabido; ninguna unidad del temario lo enseña.

**Temas.** [T-N4.1.1 Modo de render y circuito](#t-n4-1-1) · [T-N4.1.2 Componentes Razor](#t-n4-1-2) · [T-N4.1.3 Interactive Server frente a WebAssembly](#t-n4-1-3) (complementario)

<a id="t-n4-1-1"></a>
### T-N4.1.1 Modo de render y circuito

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2 · C2 · Ejemplos: EJ-N4.1 (E\*: compilación, pruebas, HTML del servidor y dos fallas provocadas, corridas el 2026-12-09; el clic con el circuito abierto, SIN VERIFICAR); EJ-N4.2 (E\*: ídem, con tres fallas provocadas; la navegación en el navegador, SIN VERIFICAR); EJ-N4.4 (E\*: el aviso en el HTML y su módulo, y el aviso al cortarse el circuito en un navegador, corridos el 2026-12-09)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir dónde corre el C# de una página del panel, a declarar el modo Interactive Server en una página o en toda la aplicación, a reconocer en el HTML que el servidor manda si la página va a abrir un circuito, y a decidir qué ve la persona cuando ese circuito se corta.

**Qué se necesita.** Las unidades de «Qué hay que saber antes» y Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, la que fija el `global.json` del repositorio de guías.

Una página del panel es C# y HTML en un mismo archivo `.razor`. Ese C# puede correr en dos lugares: en el servidor, que es lo que pide el Plan, o en el navegador, con WebAssembly. Con el modo Interactive Server, el navegador muestra la página y le manda al servidor cada clic por una conexión que queda abierta, el circuito; el servidor ejecuta el C#, cambia el dato y la página se vuelve a pintar con el cambio. Esa conexión es también la debilidad del modo: sin red, la página no responde, y si el servidor pierde la conexión, puede perder lo que la página tenía en memoria. La sección muestra las dos líneas de `Program.cs` y la línea de la página que encienden el modo, la falla que aparece cuando falta cada una, dónde se declara para toda la aplicación y el aviso que ve la persona cuando el circuito se corta.

#### 2. Definición

Cuatro términos de apoyo. **Componente Razor** es un archivo `.razor` que mezcla HTML y C#; la página es un componente con ruta propia, y se ve en [T-N4.1.2](#t-n4-1-2). **Prerenderizado** es la primera pasada: el servidor arma la página como HTML y la manda en la respuesta, antes de que exista ninguna conexión; Microsoft dice que «Prerendering is enabled by default for interactive components» (*ASP.NET Core Blazor render modes*, de Microsoft Learn, en adelante `MS-RM`, «Render modes»). **SignalR** es la biblioteca de ASP.NET Core con que el servidor y el navegador mantienen una conexión abierta en las dos direcciones; «Blazor works best when using WebSockets as the SignalR transport», y si WebSockets no está disponible usa otra forma, Long Polling (`MS-SR`, introducción). **`blazor.web.js`** es el script de Blazor que la página carga en el navegador: es el que abre la conexión.

**¿Dónde se ejecuta el C# de la pantalla y qué la mantiene conectada al navegador?**

**Respuesta: en el servidor, con el modo de render Interactive Server, que se declara con `@rendermode InteractiveServer`; lo mantiene conectado una conexión en tiempo real, el circuito.**

Resuelve tener una pantalla que reacciona a la persona escribiendo sólo C#, sin JavaScript propio. Microsoft define el modo como «Interactive server-side rendering (interactive SSR) using Blazor Server», con lugar de render «Server» e interactivo (`MS-RM`, tabla de «Render modes»). El modo de render es lo que decide, para cada componente, «the hosting model that it uses, where it's rendered, and whether or not it's interactive» (`MS-RM`). **Qué no es:**
- **WebAssembly** (Interactive WebAssembly): «Client-side rendering (CSR) using Blazor WebAssembly», con lugar de render «Client» (`MS-RM`). Ahí el C# baja al navegador y corre allí; en Interactive Server no baja nunca.
- **El render estático** (Static Server), que es el que toma una página sin modo: «The default render mode is Static» (`MS-RM`, «Render mode propagation»). El servidor la pinta una vez y no hay conexión: «The button isn't interactive and doesn't call the `UpdateMessage` method when selected» (`MS-RM`, «Static server-side rendering»). En EJ-N4.1, la página sin `@rendermode` llega con los mismos tramos y sin la marca que abre el circuito (parte 4, falla 1).
- **Algo que funcione sin conexión:** el Plan lo dice del panel, «no funciona sin conexión» (§2.4)<!-- etapa 6: PC:L231 -->; la carga sin señal es de la guía 7 ([U-N13.1](#u-n13-1)<!-- etapa 6 -->).

**¿Qué lleva el clic de la persona hasta el C# que corre en el servidor, y dónde queda lo que la página tiene en memoria mientras tanto?**

**Respuesta: el circuito, la conexión SignalR que el navegador abre con el servidor para la página interactiva, junto con el estado de esa página en la memoria del servidor.**

Resuelve que una página que corre lejos se comporte como si corriera en la pantalla. Microsoft lo dice así: «Interactive Server components handle web UI events using a real-time connection with the browser called a circuit. A circuit and its associated state are created when a root Interactive Server component is rendered. The circuit is closed when there are no remaining Interactive Server components on the page, which frees up server resources» (`MS-RM`, «Interactive server-side rendering»). El estado vive en un solo lugar: «client state is only held in the memory of the server that first established the client's circuit» (`MS-SR`, «Use session affinity»). **Qué no es:**
- **Un pedido HTTP por clic,** como un formulario clásico o una API: «User interactions are handled over a real-time connection with the browser» (`MS-RM`, «Interactive server-side rendering»). En EJ-N4.1 se ve la puerta por donde se abre: `POST /_blazor/negotiate` responde un `connectionId` y los transportes `WebSockets`, `ServerSentEvents` y `LongPolling` (parte 4, paso 4). Lo que viaja por el circuito después no se capturó: hace falta un navegador.
- **Una sesión que sobrevive a todo:** si la conexión se repone, «user state is often lost» (`MS-SR`, «Reflect the server-side connection state in the UI»).

```mermaid
sequenceDiagram
  participant N as Navegador
  participant S as Servidor (panel)
  N->>S: GET /tramos
  S-->>N: HTML prerenderizado con los tramos y la marca del circuito
  N->>S: POST /_blazor/negotiate (lo pide blazor.web.js)
  S-->>N: connectionId y transportes
  Note over N,S: circuito abierto (WebSockets): el estado de la página queda en la memoria del servidor
  N->>S: clic en «Sumar un tramo de prueba»
  S-->>N: la página vuelve a pintarse con el cambio
```

Las dos primeras flechas de ida y vuelta se capturaron en EJ-N4.1 con `curl`; las de abajo de la nota son las de `MS-RM` y no se capturaron (SIN VERIFICAR en este ejemplo).

**¿Dónde se escribe una sola vez que todas las páginas de la aplicación son interactivas, sin repetirlo en cada página?**

**Respuesta: en `App.razor`, en el componente `Routes` y en `HeadOutlet`: `<Routes @rendermode="InteractiveServer" />` y `<HeadOutlet @rendermode="InteractiveServer" />`.**

Resuelve no olvidar el modo en una página nueva. Microsoft lo indica para las aplicaciones hechas con la plantilla: el modo de toda la aplicación «is typically specified where the `Routes` component is used in the `App` component», porque «The Router component propagates its render mode to the pages it routes», y «You also typically must set the same interactive render mode on the `HeadOutlet` component» (`MS-RM`, «Apply a render mode to the entire app»). `HeadOutlet` es el componente que pinta lo que cada página pone en el `<head>`, como su `<title>`. **Qué no es:** el propio `App`: «Making a root component interactive, such as the `App` component, isn't supported» (`MS-RM`). Tampoco es el `@rendermode` de una página, que vale sólo para ella; EJ-N4.1 usa esa forma y EJ-N4.2, la de toda la aplicación.

**¿Qué ve la persona en la pantalla cuando se corta la conexión con el servidor, y quién decide ese mensaje?**

**Respuesta: el aviso de reconexión, un elemento de la página con el id `components-reconnect-modal` al que Blazor le avisa cada cambio de estado con el evento `components-reconnect-state-changed`; el mensaje lo decide la aplicación.**

Resuelve que la persona sepa que la pantalla perdió la conexión con el servidor y qué puede hacer mientras tanto. En EJ-N4.4, corrido en un navegador, un clic durante el corte no cambió nada, y lo que había en la página siguió sólo cuando la conexión volvió al mismo circuito (parte 4). Microsoft lo documenta así: Blazor pone o saca clases «on an element with an `id` of `components-reconnect-modal`» y publica «A `components-reconnect-state-changed` event (…) that indicates a reconnection status change», con los estados `show`, `paused`, `hide`, `retrying`, `failed` y `rejected`. Con `failed` se llama a `Blazor.reconnect()`; con `rejected`, «the server was reached but refused the connection, and the user's state on the server is lost», y se recarga con `location.reload()` (`MS-SR`, «Reflect the server-side connection state in the UI»). La plantilla de .NET 10 trae uno, `ReconnectModal` (`Components/Layout/ReconnectModal.razor`), que «can be customized as needed» (`MS-SR`). **Qué no es:** el diálogo de confirmación de [T-N4.4.2](#t-n4-4-2), que le pide a la persona una decisión antes de un acto; el aviso no pide nada, informa. Tampoco es un módulo JS que el C# usa ([T-N4.6.1](#t-n4-6-1)): ningún C# lo llama.

El artefacto que deja la sección, una página interactiva con su modo declarado y su aviso de reconexión, es el que usa la pregunta siguiente: ¿qué pieza de esa página se puede sacar para usarla en otra? ([T-N4.1.2](#t-n4-1-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La lista y el alta del tramo en el panel corren en el servidor; en los ejemplos de la guía, el panel consume la API en la misma computadora (por loopback), así que el C# de la página que llama a la API también corre en el servidor | C2: panel web; C4 no cambia el modo |
| E2 | La página del bacheo usa el mismo modo, declarado una vez en `App.razor` (EJ-N4.2) | Ninguno |
| E3 | No aplica: la geometría se corrige desde QGIS, contra la base, sin el panel | — |
| E4 | El panel se levanta desde cero en otra computadora con la imagen del SDK, como en la parte 4. Con un solo servidor, el circuito siempre vuelve al mismo; con más de uno, hace falta afinidad de sesión (`MS-SR`, «Use session affinity»), que el compromiso no usa | C3: compromiso, un solo contenedor del panel |
| E5 | Es el motivo de otro cliente: el panel «no funciona sin conexión» (Plan, §2.4)<!-- etapa 6: PC:L231 -->, y la captura sin señal es de la guía 7 ([U-N13.1](#u-n13-1)<!-- etapa 6 -->) | C2: captura MAUI sin conexión |
| E6, E7 | No aplica: la revisión en oficina y el paso del problema a la lista no deciden dónde corre la pantalla | — |

En C1 la página es la misma con B y con C. Con C, criterio de esta guía: la especificación del flujo ([U-N4.2](#u-n4-2)) responde la pregunta de la guía de UX de Lab-Documentos, «En Blazor Server, ¿está definido qué ve el usuario y qué conserva ante una caída del circuito?»<!-- etapa 6: DOC-UX:L389 -->, y el agente no escribe el aviso sin esa respuesta.

#### 4. Ejemplos concretos

Los tres ejemplos son soluciones completas en el repositorio de guías, construidas sobre el esqueleto de la cadena de la guía 1: copian los proyectos `Panel` y `Contracts` del paso EJ-N3.16 ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->), con el prefijo de cada ejemplo. El panel referencia sólo `Contracts`, el proyecto que comparte con la API, y muestra `TramoResponse`, el contrato que publica la API; todavía no le pide nada a la API: los tramos viven en memoria. El proyecto `Panel` sale de la plantilla vacía de Blazor del esqueleto (EJ-N1.11, [U-N1.2](#u-n1-2)<!-- etapa 6 -->); lo que genera la plantilla no se copia aquí.

Cómo se corrió, desde la raíz del repositorio de guías (`SALIDA.md`, «Qué se corrió» y paso 4): se abre el contenedor y las órdenes se escriben adentro; el panel escucha sólo dentro del contenedor y se lo consulta con `curl`. El puerto cambia por ejemplo: 5081, 5082, 5084.

Las opciones de `docker run` (`--rm`, `-e`, `--tmpfs`, `--network`, `-v`) se explican en [U-N6.2](#u-n6-2), la unidad dueña; aquí van sólo las órdenes de este ejemplo.

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.1-Pagina-Interactive-Server \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
dotnet build EJ-N4.1-Pagina-Interactive-Server.slnx
dotnet test EJ-N4.1-Pagina-Interactive-Server.slnx --no-build
dotnet run --project src/EJ-N4.1.Tramos.Panel --no-build --urls http://127.0.0.1:5081 > /tmp/panel.log 2>&1 &
curl -s http://127.0.0.1:5081/tramos
```

Para mirarlo en un navegador de la propia computadora, el `README.md` del ejemplo suma `-p 5081:5081` a `docker run`, arranca con `--urls http://0.0.0.0:5081` y abre `http://localhost:5081/tramos`. Esa variante no se corrió (SIN VERIFICAR, pendiente de una corrida con navegador).

**EJ-N4.1 (E\*: construido y corrido el 2026-12-09; el clic con el circuito abierto, SIN VERIFICAR).**
- **Qué demuestra.** Una página con ruta, `/tramos`, cuyo C# corre en el servidor: muestra tres tramos y los cambia con dos botones, sin recargar. La página declara `@rendermode InteractiveServer`; la de inicio, `/`, no lo declara y se pinta una sola vez.
- **Precondiciones.** Docker y la imagen del SDK 10.0.403; red sólo para el restore de NuGet. Sin base ni API.
- **Resultado esperado.** `dotnet build` con 0 avisos y 0 errores; 4 pruebas en verde; `/tramos` con HTTP 200, los tres tramos ya pintados y **una** marca `<!--Blazor:{"type":"server"…`; `/` sin marcas.
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.1-Pagina-Interactive-Server/` del repositorio de guías, con `README.md` y `SALIDA.md`; revisión `264647b`.
- **De dónde sale la forma.** Del ejemplo `src/WebBlazor.HolaMundo/` del repositorio público Lab-E2E.WebBlazor, revisión `1f02f40`: `AddInteractiveServerComponents` (`Program.cs:L9`), `AddInteractiveServerRenderMode` (`L32`) y `@rendermode InteractiveServer` en la página (`Components/Pages/HolaMundo.razor:L2`). EJ-N4.1 cambia la frase por los tramos del caso.
- **Datos.** Los tramos `RN99990010`, `RN99990020` y `RN99990030`, con sus progresivas, son ILUSTRATIVOS: tienen el formato del diccionario (`Caso-De-Estudio.md` §4.3), pero no son el conjunto de ejemplo del caso (§3.1), que no tiene `RN99990010` y da otras progresivas.

Lo que se escribe a mano. En `Program.cs`, sobre lo que trae la plantilla, una línea en cada mitad enciende el modo, una tercera registra el almacén y un `using` arriba trae su espacio de nombres:

```csharp
// src/EJ-N4.1.Tramos.Panel/Program.cs (extracto: lo demás es de la plantilla)
using Tramos.Panel.Servicios;

// Primera mitad del modo Interactive Server: los servicios que mantienen el circuito.
builder.Services.AddRazorComponents()
    .AddInteractiveServerComponents();

// Los tramos de la página viven en memoria, sin API ni base (el panel todavía no pide datos).
// Scoped en Blazor Server quiere decir «uno por circuito»: cada pestaña tiene su propia lista.
builder.Services.AddScoped<TramosEnMemoria>();

var app = builder.Build();
// … (la plantilla: manejo de errores, HTTPS, antiforgery, archivos estáticos)

// Segunda mitad: el punto de conexión por donde el navegador abre el circuito.
app.MapRazorComponents<App>()
    .AddInteractiveServerRenderMode();
```

Microsoft describe las dos extensiones: `AddInteractiveServerComponents` «adds services to support rendering Interactive Server components», y `AddInteractiveServerRenderMode` «configures interactive server-side rendering (interactive SSR) for the app» (`MS-RM`, «Enable support for interactive render modes»). Lo que dice el comentario sobre `Scoped` lo dice también Microsoft: «Server-side, scoped services have a lifetime equal to the duration of the circuit», y entre los casos en que se crea un circuito nuevo, y con él servicios nuevos, está «The user closes a tab of the app in a browser window. The user opens a new tab and navigates back to the app» (`MS-DI`, «Utility base component classes to manage a DI scope» y «Service lifetime»). La corrida no lo mide: hace falta un navegador. El ciclo de vida `Scoped` se enseña en [U-N1.3](#u-n1-3)<!-- etapa 6 -->.

Para que las páginas encuentren `TramosEnMemoria`, el contrato `TramoResponse` y el componente `<FilaDeTramo>`, `Components/_Imports.razor` suma tres líneas a las de la plantilla; un `_Imports.razor` en `Components` «injects its references into all of the components in the folder hierarchy» (`MS-DI`, «Service injection via a top-level imports file»):

```razor
@* src/EJ-N4.1.Tramos.Panel/Components/_Imports.razor (las tres líneas que se suman) *@
@using Tramos.Contracts
@using Tramos.Panel.Components.Shared
@using Tramos.Panel.Servicios
```

El almacén de tramos, completo:

```csharp
// src/EJ-N4.1.Tramos.Panel/Servicios/TramosEnMemoria.cs
using Tramos.Contracts;

namespace Tramos.Panel.Servicios;

/// <summary>
/// Los tramos que muestra la página, guardados en memoria. Usa el contrato que la API publica
/// (TramoResponse), así que la página ya tiene la forma que va a tener cuando los pida por HTTP.
/// Los datos de arranque siguen el diccionario del caso: código de ruta y orden, superficie del
/// catálogo y progresivas en kilómetros con tres decimales.
/// </summary>
public sealed class TramosEnMemoria
{
    private readonly List<TramoResponse> _tramos =
    [
        new(Guid.NewGuid(), "RN99990010", "Pavimentada", 0.000m, 12.500m),
        new(Guid.NewGuid(), "RN99990020", "NoPavimentada", 12.500m, 30.250m),
        new(Guid.NewGuid(), "RN99990030", "Pavimentada", 30.250m, 41.000m),
    ];

    private int _siguienteOrden = 40;

    public IReadOnlyList<TramoResponse> Todos => _tramos;

    /// <summary>Suma un tramo de prueba a continuación del último, de 5 km.</summary>
    public TramoResponse SumarDePrueba()
    {
        var desde = _tramos.Count == 0 ? 0.000m : _tramos[^1].ProgresivaDestinoKm;
        var tramo = new TramoResponse(
            Guid.NewGuid(), $"RN9999{_siguienteOrden:0000}", "Pavimentada", desde, desde + 5.000m);
        _siguienteOrden += 10;
        _tramos.Add(tramo);
        return tramo;
    }

    /// <summary>Quita el tramo con ese Id. Devuelve false si no estaba.</summary>
    public bool Quitar(Guid id) => _tramos.RemoveAll(t => t.Id == id) > 0;
}
```

La página, completa. `@page` le da la ruta; `@rendermode` la hace interactiva; `@inject` recibe el almacén registrado en `Program.cs`. `FilaDeTramo` es el componente de [T-N4.1.2](#t-n4-1-2):

```razor
@* src/EJ-N4.1.Tramos.Panel/Components/Pages/ListaDeTramos.razor *@
@page "/tramos"
@rendermode InteractiveServer
@inject TramosEnMemoria Almacen

@* Una página: un componente con @page, es decir, con ruta propia.
   @rendermode InteractiveServer: el C# de esta página corre en el servidor, y el navegador le
   manda los clics por una conexión que queda abierta, el circuito. Sin esta línea, la página
   se pinta una vez en el servidor y no abre circuito. *@

<PageTitle>Tramos</PageTitle>

<h1>Tramos</h1>

<p id="resumen">Hay @Almacen.Todos.Count tramos. @_ultimoCambio</p>

<button type="button" id="sumar" @onclick="SumarUnTramo">Sumar un tramo de prueba</button>

<table>
    <thead>
        <tr>
            <th>Código</th>
            <th>Superficie</th>
            <th>Desde (km)</th>
            <th>Hasta (km)</th>
            <th></th>
        </tr>
    </thead>
    <tbody>
        @foreach (var tramo in Almacen.Todos)
        {
            <FilaDeTramo @key="tramo.Id" Tramo="tramo" AlQuitar="QuitarTramo" />
        }
    </tbody>
</table>

@code {
    private string _ultimoCambio = "Todavía no cambió nada.";

    private void SumarUnTramo()
    {
        var tramo = Almacen.SumarDePrueba();
        _ultimoCambio = $"Se sumó {tramo.Codigo}.";
    }

    private void QuitarTramo(Guid id)
    {
        var codigo = Almacen.Todos.FirstOrDefault(t => t.Id == id)?.Codigo;
        if (Almacen.Quitar(id))
        {
            _ultimoCambio = $"Se quitó {codigo}.";
        }
    }
}
```

`@onclick="SumarUnTramo"` une el botón con un método de C#: en modo interactivo, el clic llega al servidor por el circuito, el método cambia la lista y la página se vuelve a pintar: «The value of `message` changes, and the component is rerendered to update the message in the UI» (`MS-RM`, del ejemplo equivalente). La plantilla trae `using static Microsoft.AspNetCore.Components.Web.RenderMode` en `_Imports.razor`, por eso alcanza con escribir `InteractiveServer` (`MS-RM`, «Apply a render mode to a component instance»). En la página de inicio, que viene de la plantilla, se suma sólo un enlace a `tramos`.

Lo que dio la corrida (`SALIDA.md`, pasos 4 a 6; extractos tal cual):

```text
$ curl -s http://127.0.0.1:5081/tramos | grep -o '<!--Blazor:{"type":"server"' | sort | uniq -c
      1 <!--Blazor:{"type":"server"
$ curl -s http://127.0.0.1:5081/ | grep -c '<!--Blazor:{"type":"server"'
0
$ curl -s -X POST 'http://127.0.0.1:5081/_blazor/negotiate?negotiateVersion=1' | head -c 300; echo
{"negotiateVersion":1,"connectionId":"7D4BEjMpbt71BAbFUVWO_w","connectionToken":"rUtHLXd8L33ehWzA82hC2g","availableTransports":[{"transport":"WebSockets","transferFormats":["Text","Binary"]},{"transport":"ServerSentEvents","transferFormats":["Text"]},{"transport":"LongPolling","transferFormats":["Te
```

El HTML de `/tramos` ya trae los tres tramos (`<td>RN99990010</td>`…): es el prerenderizado. La marca es lo que distingue la página interactiva de la estática: sin ella, `blazor.web.js` no tiene nada que conectar.

**Falla provocada 1: la página sin `@rendermode InteractiveServer`.** Compila; `/tramos` da HTTP 200 con los mismos tres tramos, pero **0** marcas. La página se ve igual y no hay error que avise. Que los botones no respondan en el navegador no se capturó aquí (lo dice `MS-RM` del render estático, citado en la parte 2); lo que sí se capturó es que el servidor no deja la marca.

**Falla provocada 2: `MapRazorComponents<App>()` sin `.AddInteractiveServerRenderMode()`.** Compila y arranca; `/` da 200 y `/tramos`, **500**, con este mensaje en el registro:

```text
System.InvalidOperationException: A component of type 'Tramos.Panel.Components.Pages.ListaDeTramos' has render mode 'InteractiveServerRenderMode', but the required endpoints are not mapped on the server. When calling 'MapRazorComponents', add a call to 'AddInteractiveServerRenderMode'. For example, 'builder.MapRazorComponents<...>.AddInteractiveServerRenderMode()'
```

La falla aparece al pedir la página interactiva, no al compilar ni al arrancar. Los avisos (`warn:`) que trae el registro del paso 4, con el ejemplo sano, no son del ejemplo: dos de Data Protection (las claves se guardan dentro del contenedor y sin cifrar), uno porque `--urls` reemplaza el puerto que trae la imagen (`Overriding HTTP_PORTS`) y `Failed to determine the https port for redirect`, porque se corrió sólo con HTTP.

**EJ-N4.2 (E\*: construido y corrido el 2026-12-09; la navegación en el navegador, SIN VERIFICAR).**
- **Qué demuestra.** El modo declarado una vez, para toda la aplicación: ninguna página lleva `@rendermode` y todas son interactivas. Tres fallas provocadas responden qué pasa si `Routes` no lo lleva, si una página lo repite y si `Program.cs` no registra los servicios.
- **Precondiciones.** Las de EJ-N4.1; puerto 5082.
- **Resultado esperado.** 0 avisos y 0 errores; las 4 pruebas de EJ-N4.1 en verde; `/` y `/tramos` con **2** marcas cada una, la de `HeadOutlet` y la de `Routes`.
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.2-Modo-Para-Toda-La-App/` del repositorio de guías, con `README.md` y `SALIDA.md`; revisión `264647b`.
- **De dónde sale la forma.** De `src/MovilidadUrbana.Web/Components/App.razor` de Lab-E2E.WebBlazor, revisión `1f02f40`: `<HeadOutlet @rendermode="InteractiveServer" />` (L15) y `<Routes @rendermode="InteractiveServer" … />` (L23), la forma que `MS-RM` da para toda la aplicación.

Es EJ-N4.1 con dos cambios: `ListaDeTramos.razor` pierde su línea `@rendermode`, y `App.razor` (de la plantilla) cambia en dos líneas:

```razor
@* src/EJ-N4.2.Tramos.Panel/Components/App.razor (las dos líneas que cambian) *@
    <HeadOutlet @rendermode="InteractiveServer" />
    …
    <Routes @rendermode="InteractiveServer" />
```

Lo que dio la corrida (`SALIDA.md`, pasos 4 a 7):

| Caso | `/` | `/tramos` |
| --- | --- | --- |
| Modo en `Routes` y `HeadOutlet` | 2 marcas | 2 marcas |
| Falla 1: `<Routes />` sin el modo | 1 marca (la de `HeadOutlet`) | 1 marca |
| Falla 2: la página repite `@rendermode InteractiveServer` | — | HTTP 200; sin `fail:` ni excepciones en el registro |
| Falla 3: `AddRazorComponents()` sin `.AddInteractiveServerComponents()` | — | HTTP **500** |

El mensaje de la falla 3:

```text
System.InvalidOperationException: Unable to find a provider for the render mode: Microsoft.AspNetCore.Components.Server.InternalServerRenderMode. This generally means that a call to 'AddInteractiveWebAssemblyComponents' or 'AddInteractiveServerComponents' is missing. For example, change builder.Services.AddRazorComponents() to builder.Services.AddRazorComponents().AddInteractiveServerComponents().
```

Las dos mitades de `Program.cs` fallan distinto: sin los servicios (EJ-N4.2, falla 3), el mensaje habla del proveedor del modo; sin el punto de conexión (EJ-N4.1, falla 2), de los *endpoints*. En los dos casos compila y arranca. Repetir el mismo modo en la página no rompió nada en esta corrida; con un modo distinto no se probó, y Microsoft advierte que no se puede: «You can't switch to a different interactive render mode in a child component» (`MS-RM`, «Render mode propagation»).

**EJ-N4.4 (E\*: el aviso en el HTML y su módulo, y el aviso al cortarse el circuito en un navegador, corridos el 2026-12-09).**
- **Qué demuestra.** Un aviso propio en lugar del modal de la plantilla: una banda abajo, que no tapa la pantalla, marcada como región activa (`role="status"`, `aria-live="polite"`); en el navegador, el árbol de accesibilidad la expone como `status` con su texto, y si un lector de pantalla la anuncia no se midió (SIN VERIFICAR). Blazor lo encuentra por su id y le avisa cada estado; un módulo JS al lado del componente traduce el estado a un atributo, y el CSS muestra el texto que corresponde. Ningún C# llama a ese JS.
- **Precondiciones.** Las de EJ-N4.1; puerto 5084. Para ver el aviso, un navegador con la página abierta y el servidor detenido (Ctrl+C) y vuelto a arrancar.
- **Resultado esperado.** En `/tramos`, **un** elemento `id="components-reconnect-modal"`, con `role="status"`, `aria-live="polite"` y `data-estado="oculto"`, y el `<script type="module">` del aviso; el módulo responde HTTP 200 y ningún `IJSRuntime` ni `IJSObjectReference` aparece en el panel.
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.4-Aviso-De-Reconexion/` del repositorio de guías, con `README.md` y `SALIDA.md`; revisión `aa7a889`.
- **De dónde sale la forma.** De `src/MovilidadUrbana.Web/Components/Shared/ReconnectionNotice.razor` (con su `.razor.js` y su `.razor.css`) de Lab-E2E.WebBlazor, revisión `1f02f40`: el `<script … type="module">` (L5) y el elemento con el id del framework (L7). EJ-N4.4 lo traslada con nombres en castellano, los textos del caso y los colores en su propio CSS, sin el sistema de diseño de ese panel; el sistema de diseño V2 del panel del caso es de [U-N4.9](#u-n4-9).

Es EJ-N4.2 sin `ReconnectModal` (sus tres archivos de `Components/Layout/` se borran) y con `<AvisoDeReconexion />` en `App.razor`, donde estaba `<ReconnectModal />`. Los tres archivos del aviso se escriben a mano:

```razor
@* src/EJ-N4.4.Tramos.Panel/Components/Shared/AvisoDeReconexion.razor *@
@* Aviso de reconexión del circuito. Reemplaza al modal de la plantilla (ReconnectModal).
   No es un modal: no tapa la pantalla mientras el circuito vuelve, y lo dice en una región
   activa (role="status") para que también lo oiga quien usa un lector de pantalla.
   El framework busca este elemento por su id, components-reconnect-modal, y le avisa cada
   cambio de estado con el evento components-reconnect-state-changed. El módulo JS de al lado
   traduce ese estado a un atributo, data-estado, y el CSS de al lado muestra el texto que
   corresponde. Ningún código C# llama a ese JS. *@

<script src="@Assets["Components/Shared/AvisoDeReconexion.razor.js"]" type="module"></script>

<div id="components-reconnect-modal" class="aviso-reconexion" role="status" aria-live="polite"
     data-estado="oculto" data-nosnippet>
    <span data-visible-en="reconectando">
        Se perdió la conexión con el servidor. Estamos reconectando.
    </span>
    <span data-visible-en="reintentando">
        La reconexión falló. Volvemos a intentar en <span id="components-seconds-to-next-attempt"></span> segundos.
    </span>
    <span data-visible-en="fallo">
        No pudimos reconectar con el servidor.
    </span>
    <span data-visible-en="pausada">
        El servidor puso la sesión en pausa.
    </span>
    <span data-visible-en="fallo-al-retomar">
        No pudimos retomar la sesión.
    </span>
    <button id="components-reconnect-button" type="button" data-visible-en="fallo">
        Reintentar la conexión
    </button>
    <button id="components-resume-button" type="button" data-visible-en="pausada fallo-al-retomar">
        Retomar la sesión
    </button>
</div>
```

```javascript
// src/EJ-N4.4.Tramos.Panel/Components/Shared/AvisoDeReconexion.razor.js
// Traduce los estados de reconexión que publica el framework al único atributo que mira el CSS
// del aviso, data-estado. El texto y los colores no se tocan desde acá.
const aviso = document.getElementById("components-reconnect-modal");

const ESTADOS = {
    show: "reconectando",
    retrying: "reintentando",
    failed: "fallo",
    paused: "pausada",
    hide: "oculto"
};

aviso.addEventListener("components-reconnect-state-changed", alCambiarElEstado);
document.getElementById("components-reconnect-button").addEventListener("click", reintentar);
document.getElementById("components-resume-button").addEventListener("click", retomar);

function mostrar(estado) {
    aviso.dataset.estado = estado;
}

function alCambiarElEstado(evento) {
    const estado = evento.detail.state;

    if (estado === "rejected") {
        // El servidor ya no tiene el circuito: recargar la página abre uno nuevo.
        location.reload();
        return;
    }

    mostrar(ESTADOS[estado] ?? "reconectando");

    if (estado === "failed") {
        document.addEventListener("visibilitychange", reintentarAlVolverALaPestania);
    }
}

async function reintentar() {
    document.removeEventListener("visibilitychange", reintentarAlVolverALaPestania);

    try {
        const reconectado = await Blazor.reconnect();
        if (!reconectado) {
            const retomado = await Blazor.resumeCircuit();
            if (!retomado) {
                location.reload();
            } else {
                mostrar("oculto");
            }
        }
    } catch {
        // No se llegó al servidor: se vuelve a intentar cuando la pestaña esté a la vista.
        document.addEventListener("visibilitychange", reintentarAlVolverALaPestania);
    }
}

async function retomar() {
    try {
        const retomado = await Blazor.resumeCircuit();
        if (!retomado) {
            location.reload();
        }
    } catch {
        mostrar("fallo-al-retomar");
    }
}

async function reintentarAlVolverALaPestania() {
    if (document.visibilityState === "visible") {
        await reintentar();
    }
}
```

```css
/* src/EJ-N4.4.Tramos.Panel/Components/Shared/AvisoDeReconexion.razor.css */
/* El aviso no se ve mientras el estado es «oculto»; en cualquier otro estado, aparece abajo,
   sin tapar la pantalla. Dentro del aviso, sólo se ve el texto del estado actual. */

.aviso-reconexion {
    display: none;
    position: fixed;
    left: 1rem;
    right: 1rem;
    bottom: 1rem;
    z-index: 40;
    align-items: center;
    gap: 0.75rem;
    padding: 0.75rem 1rem;
    border: 1px solid #8a6d00;
    background: #fff4c2;
    color: #3d3000;
}

.aviso-reconexion:not([data-estado="oculto"]) {
    display: flex;
}

[data-visible-en] {
    display: none;
}

[data-estado="reconectando"] [data-visible-en~="reconectando"],
[data-estado="reintentando"] [data-visible-en~="reintentando"],
[data-estado="fallo"] [data-visible-en~="fallo"],
[data-estado="pausada"] [data-visible-en~="pausada"],
[data-estado="fallo-al-retomar"] [data-visible-en~="fallo-al-retomar"] {
    display: inline-flex;
}
```

El id `components-reconnect-modal`, el evento, los estados, `Blazor.reconnect()` y la recarga ante `rejected` son los de `MS-SR`; el id `components-seconds-to-next-attempt` también: «displays the number of seconds to the next reconnection attempt» (`MS-SR`). `Blazor.resumeCircuit()` y los dos botones salen del `ReconnectModal.razor.js` que genera la plantilla del SDK (la copia está en EJ-N4.1, `Components/Layout/`); `MS-SR` remite a la pausa de circuitos sin que aquí se haya abierto esa página (SIN VERIFICAR fuera de la plantilla).

Dos avisos sobre este código. El texto del primer estado dice sólo que se perdió la conexión y que se está reconectando: no promete que lo escrito siga ahí, porque eso es de la aplicación, no del framework, y sólo vale si la conexión vuelve al mismo circuito (`MS-SR`: si no, «user state is often lost»). La corrida en el navegador lo muestra, más abajo. Y el comentario del `.razor` dice para qué está la región activa; que un lector de pantalla la anuncie, sobre todo cuando el aviso pasa de oculto (`display: none`) a visible, no se midió y depende del lector (SIN VERIFICAR).

Cuatro términos que aparecen en la corrida. **`@Assets[…]`** le pide al panel la dirección con que se sirve un archivo del proyecto; Microsoft: el `Assets` «resolves the fingerprinted URL for a given asset» (`MS-SF`, «Deliver assets with Map Static Assets routing endpoint conventions»). La **huella** (*fingerprint*, en `MS-SF`) es ese pedazo que el panel agrega al nombre del archivo, `an811hf2px` en la corrida. El **mapa de importación** es un `<script type="importmap">` en la página que traduce el nombre sin huella al nombre con huella para los módulos JS (`MS-SF`, «`ImportMap` component»). El **CSS aislado** es el archivo `.razor.css` al lado del componente: «The styles defined in `Example.razor.css` are only applied to the rendered output of the `Example` component», y para eso Blazor agrega a cada elemento del componente un atributo con la forma `b-{STRING}` (`MS-CSS`, «Enable CSS isolation» y «CSS isolation bundling»); en la corrida es `b-9jpax13lzq`. `data-nosnippet`, que el ejemplo trae del modal de la plantilla, le pide a Google que no muestre ese texto en sus resultados: «You can also prevent certain parts of the page from being shown in a snippet by using the data-nosnippet attribute» (Google Search Central, *Control your snippets in search results*).

Lo que dio la corrida (`SALIDA.md`, pasos 4 a 6): el aviso viaja en el HTML desde el primer pintado, oculto; el módulo responde 200 y figura en el mapa de importación con su nombre con huella (`AvisoDeReconexion.an811hf2px.razor.js`); ningún C# lo usa. El contrato también está en el `blazor.web.js` que sirve el SDK (200.645 bytes, HTTP 200): la búsqueda del paso 5 encuentra `components-reconnect-modal`, `components-reconnect-state-changed` y `components-seconds-to-next-attempt` una vez cada uno, y los seis estados entre comillas, más uno que `MS-SR` no nombra como estado del evento, `"resume-failed"`:

```text
$ grep -oE '"(show|hide|retrying|failed|rejected|paused|resume-failed)"' /tmp/blazor.web.js | sort | uniq -c
      1 "failed"
      1 "hide"
      1 "paused"
      1 "rejected"
      1 "resume-failed"
      1 "retrying"
      1 "show"
```

Que ese texto se publique como estado del evento no se midió, y el módulo pasa todo estado que no conoce a «reconectando» (`ESTADOS[estado] ?? "reconectando"`), así que con `resume-failed` mostraría el texto de reconexión y no el de «No pudimos retomar la sesión» (SIN VERIFICAR).

El aviso al cortar el circuito se corrió en un navegador, Chromium con la imagen `mcr.microsoft.com/playwright:v1.62.1-noble`, sobre el panel publicado (`SALIDA.md`, «En un navegador», con capturas en `capturas/`). Para cortar el circuito, el guion congela el proceso del servidor y lo reanuda, o lo detiene y lo vuelve a arrancar:

```text
[  28.1 s] clic en «Sumar un tramo de prueba»: Hay 4 tramos. Se sumó RN99990040. | filas: 4
[  28.1 s] servidor congelado
[  58.3 s]   evento components-reconnect-state-changed: show
[  58.3 s]   evento components-reconnect-state-changed: retrying
[  58.4 s] aviso: {"data-estado":"reintentando","display":"flex","visible":["La reconexión falló. Volvemos a intentar en 0 segundos."],"resumen":"Hay 4 tramos. Se sumó RN99990040."}
[  61.5 s] servidor reanudado
[  61.6 s]   evento components-reconnect-state-changed: hide
[  62.4 s] aviso: {"data-estado":"oculto","display":"none","visible":[],"resumen":"Hay 4 tramos. Se sumó RN99990040."}
…
[  67.3 s] después de un clic en «Sumar» durante el corte: Hay 4 tramos. Se sumó RN99990040.
[  68.6 s] servidor arrancado otra vez
[  69.2 s]   evento components-reconnect-state-changed: rejected
[  69.2 s]   la página se cargó (load): http://127.0.0.1:5084/tramos
[  70.7 s] resumen después del regreso: Hay 3 tramos. Todavía no cambió nada.
```

Se leen tres cosas. Con el servidor congelado, el aviso tarda unos 30 s en aparecer, y `show` pasa enseguida a `retrying`: lo que más se ve es el texto de «reintentando». Si la conexión vuelve al mismo circuito, llega `hide` y la página sigue con sus 4 tramos. Si el servidor es otro proceso, llega `rejected`, el módulo recarga y la página vuelve a los 3 tramos del principio: lo que había en la memoria del circuito se perdió, y el clic hecho durante el corte no tuvo efecto. Con el servidor detenido, `retrying` se repitió durante cuatro minutos y el estado `failed`, con su botón, no llegó: cuántos intentos hace Blazor antes no se midió (SIN VERIFICAR). Y la captura muestra un defecto de forma: el texto con el contador se pinta «en0segundos», sin los espacios que trae el HTML, probablemente por el `display: inline-flex` del CSS en cada texto (sin probar otra regla).

#### 5. Preguntas guía

- Te pasan una página que se ve bien pero cuyos botones no hacen nada, sin ningún error: ¿qué buscás en el HTML que manda el servidor y qué línea mirás primero en la página y en `App.razor`?
  *Pista:* [T-N4.1.1, parte 4](#t-n4-1-1): la marca que deja el servidor y la falla provocada 1 de EJ-N4.1; para `App.razor`, la falla 1 de EJ-N4.2.
- Una página interactiva da 500 y la de inicio da 200: ¿cómo sabés por el mensaje cuál de las dos mitades de `Program.cs` falta?
  *Pista:* [T-N4.1.1, parte 4](#t-n4-1-1): la falla 2 de EJ-N4.1, la falla 3 de EJ-N4.2 y el párrafo que compara sus dos mensajes.
- ¿Dónde se declara el modo para toda la aplicación, y por qué no en `App`?
  *Pista:* [T-N4.1.1, parte 2](#t-n4-1-1), la tercera pregunta y su «qué no es».
- ¿Qué conserva la pantalla si el circuito se repone, y qué ve la persona si el servidor se reinició mientras tanto?<!-- etapa 6: DOC-UX:L389 -->
  *Pista:* [T-N4.1.1, parte 2](#t-n4-1-1), la cuarta pregunta, y la corrida de EJ-N4.4 en un navegador, al final de la parte 4.
- ¿Cuándo no aplica? Cuando la pantalla tiene que andar sin red, como la captura en el camino (E5, guía 7), o cuando una página sólo muestra datos y no reacciona a nada: entonces alcanza el render estático, sin circuito que mantener.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Los botones no andan: debe ser el navegador» | «`/tramos` llega con 0 marcas `Blazor:{"type":"server"`: falta el modo en la página o en `Routes`» |
| `@rendermode InteractiveServer` copiado en cada página nueva | El modo una vez, en `Routes` y `HeadOutlet` de `App.razor`, si todas las páginas son interactivas; con páginas estáticas, como la del ingreso, va por instancia ([T-N4.9.1](#t-n4-9-1)) |
| Un 500 al pedir la página y «hay que reinstalar .NET» | «El mensaje dice *endpoints are not mapped*: falta `AddInteractiveServerRenderMode()` en la segunda mitad» |
| El modal de la plantilla, en inglés, tal como viene | Criterio de esta guía: un aviso en castellano, con un texto por estado, en una región activa y sin tapar la pantalla |
| «Si se corta, no pasa nada: se reconecta solo» | «Si el servidor ya no tiene el circuito (`rejected`), se pierde el estado y se recarga» |

**Antipatrones.** Creer que la página corre en el navegador porque se ve ahí; guardar en la memoria de la página algo que la persona no puede perder; dar por probado el circuito porque pasan las pruebas de bUnit, que pintan sin circuito; prometer en el aviso que no se pierde nada sin haberlo medido.

**Puntos clave.**
- Con Interactive Server el C# corre en el servidor; WebAssembly es el vecino que corre en el navegador.
- El modo necesita tres cosas: los servicios, el punto de conexión y el `@rendermode` (en la página o en `Routes`).
- La marca `<!--Blazor:{"type":"server"…` en el HTML es la prueba de que la página va a abrir un circuito.
- El estado de la página vive en la memoria del servidor; si el circuito se pierde, el estado puede perderse.
- Lo que ve la persona al cortarse la conexión lo decide la aplicación, en un elemento con el id `components-reconnect-modal`.

#### 7. Anexo

Plantilla comentada del modo en una aplicación, en los tres lugares donde se declara:

```csharp
// Program.cs, primera mitad: ¿la aplicación tiene los servicios del modo?
builder.Services.AddRazorComponents()
    .AddInteractiveServerComponents();

// Program.cs, segunda mitad: ¿tiene el punto de conexión por donde se abre el circuito?
app.MapRazorComponents<App>()
    .AddInteractiveServerRenderMode();
```

```razor
@* App.razor: ¿el modo vale para toda la aplicación? Entonces va acá, en los dos. *@
<HeadOutlet @rendermode="InteractiveServer" />
<Routes @rendermode="InteractiveServer" />

@* Una página: ¿sólo esta página es interactiva? Entonces va en ella, y no en Routes. *@
@page "/tramos"
@rendermode InteractiveServer
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `AddInteractiveServerComponents()` | ¿Algún componente de la aplicación es interactivo en el servidor? |
| `AddInteractiveServerRenderMode()` | ¿Por dónde abre el navegador el circuito? |
| `@rendermode` en `Routes` y `HeadOutlet` | ¿Todas las páginas son interactivas? |
| `@rendermode` en la página | ¿Sólo esta página lo es? |
| El aviso con id `components-reconnect-modal` | ¿Qué ve la persona en cada estado (`show`, `retrying`, `failed`, `paused`, `rejected`, `hide`), y qué puede hacer? |

**Lista de verificación.**
- [ ] `dotnet build` da 0 errores y la página interactiva responde 200.
- [ ] El HTML de cada página interactiva trae la marca `<!--Blazor:{"type":"server"`; el de una página estática, no.
- [ ] El modo está declarado en un solo lugar: o en `Routes` y `HeadOutlet`, o en cada página que lo necesita.
- [ ] La aplicación tiene un aviso de reconexión con un texto por estado, y el texto no promete lo que no se midió.
- [ ] En un navegador, con el servidor detenido y vuelto a arrancar, el aviso aparece y desaparece (en EJ-N4.4, medido en Chromium).

**Fuentes.**
- Microsoft Learn, *ASP.NET Core Blazor render modes* (`MS-RM`), https://learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Render modes», «Enable support for interactive render modes», «Apply a render mode to the entire app», «Interactive server-side rendering», «Render mode propagation».
- Microsoft Learn, *ASP.NET Core Blazor SignalR guidance* (`MS-SR`), https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/signalr?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Reflect the server-side connection state in the UI», «Use session affinity».
- Microsoft Learn, *ASP.NET Core Blazor dependency injection* (`MS-DI`), https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/dependency-injection?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Service lifetime», «Service injection via a top-level imports file», «Utility base component classes to manage a DI scope».
- Microsoft Learn, *ASP.NET Core Blazor static files* (`MS-SF`), https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/static-files?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Deliver assets with Map Static Assets routing endpoint conventions», «`ImportMap` component».
- Microsoft Learn, *ASP.NET Core Blazor CSS isolation* (`MS-CSS`), https://learn.microsoft.com/en-us/aspnet/core/blazor/components/css-isolation?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Enable CSS isolation», «CSS isolation bundling».
- Google Search Central, *Control your snippets in search results*, https://developers.google.com/search/docs/appearance/snippet (consultada el 2026-12-09): «How to prevent snippets or adjust snippet length».
- Lab-E2E.WebBlazor (repositorio público), https://github.com/hdcm-dev/Lab-E2E.WebBlazor, revisión `1f02f40`: `src/WebBlazor.HolaMundo/Program.cs` (L9, L32) y `Components/Pages/HolaMundo.razor` (L2); `src/MovilidadUrbana.Web/Components/App.razor` (L15, L23); `src/MovilidadUrbana.Web/Components/Shared/ReconnectionNotice.razor` (L5, L7).
- Lab-Documentos (repositorio público), https://github.com/hdcm-dev/Lab-Documentos: `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md`, revisión `82b2fe1` (L389).
- `Ejemplos/01-Clean/EJ-N4.1-Pagina-Interactive-Server/SALIDA.md`, `EJ-N4.2-Modo-Para-Toda-La-App/SALIDA.md` y `EJ-N4.4-Aviso-De-Reconexion/SALIDA.md` del repositorio de guías (corridas del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).

<a id="t-n4-1-2"></a>
### T-N4.1.2 Componentes Razor

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2 · C2 · Ejemplos: EJ-N4.1 (ver [T-N4.1.1](#t-n4-1-1); aquí, la fila y sus pruebas)

#### 1. Resumen ejecutivo

**Qué se aprende.** A sacar de una página una pieza que se repite, la fila de un tramo, y convertirla en un componente que recibe el dato por parámetro y avisa por evento lo que pidió la persona, sin decidir nada por su cuenta.

**Qué se necesita.** [T-N4.1.1](#t-n4-1-1) y el ejemplo EJ-N4.1.

En una página del panel hay piezas que se repiten: la fila de un tramo, un botón con su confirmación, un aviso. Escribirlas una vez y usarlas muchas es lo que hace un componente Razor. Un componente no tiene dirección propia en el navegador: vive dentro de otro. Recibe lo que necesita mostrar desde afuera, por parámetros, y cuando la persona hace algo, no lo resuelve: avisa con un evento al componente que lo contiene, que es el que sabe qué hacer. Esta sección muestra esa pieza en el panel del caso, cómo se distingue de la página y qué la prueba sin abrir un navegador.

#### 2. Definición

Dos términos de apoyo. **Layout** es el componente que envuelve a las páginas con lo que se repite en todas (la barra, el menú); en EJ-N4.1, `Routes.razor` lo fija para todas con `DefaultLayout="typeof(Layout.MainLayout)"`, y su contenido es de [U-N4.9](#u-n4-9). **bUnit** es una biblioteca de pruebas que pinta componentes Razor en memoria, sin navegador ni circuito; se enseña en la guía 2 ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->).

**¿Qué pieza reutilizable recibe datos por parámetro y avisa por evento?**

**Respuesta: el componente Razor, un archivo `.razor` con HTML y C# que se usa como una etiqueta dentro de otro, `<FilaDeTramo Tramo="…" AlQuitar="…" />`.**

Resuelve escribir una vez lo que se repite y mantener la decisión en un solo lugar. El dato entra por una propiedad marcada `[Parameter]`, que pone quien usa el componente; el aviso sale por un `EventCallback<T>`, un parámetro que el que contiene al componente llena con su propio método, y que el componente invoca con `InvokeAsync`. En EJ-N4.1, `FilaDeTramo` recibe un `TramoResponse` y, cuando la persona aprieta «Quitar», avisa el `Id` del tramo; la página es la que quita (parte 4). El binding, el tercer elemento que el temario le da al tema<!-- etapa 6: ART:L857 -->, se nombra aquí y se enseña con los formularios: `@bind` ata un campo de entrada a un campo del componente, una variable de C# declarada en su `@code`, y lleva lo que escribe la persona a esa variable (`MS-RM`: «the value bound to the `<input>` element»); se ve en [U-N4.3](#u-n4-3). **Qué no es:**
- **La página.** La página también es un componente, pero con `@page` y una ruta propia; sin `@page` no hay ruta, y el componente sólo existe dentro de otro (lo dice el temario<!-- etapa 6: ART §5.1.5, T-N4.1.2 -->). `FilaDeTramo` no tiene `@page`: no hay ninguna dirección que la abra sola.
- **Un componente que decide.** Si la fila quitara el tramo del almacén, cada lugar que la use quitaría igual, aunque no deba. La fila avisa; decide quien la contiene.

**¿Qué modo toma una pieza que no declara ninguno, puesta dentro de una página?**

**Respuesta: el de quien la contiene: el modo baja por la jerarquía de componentes.**

Resuelve no declarar el modo en cada pieza. Microsoft: «Render modes propagate down the component hierarchy»; una pieza sin modo dentro de una página estática «is also rendered statically and isn't interactive», y dentro de una que define el modo, «it inherits the applied render mode» (`MS-RM`, «Render mode inheritance»). Por eso `FilaDeTramo` no lleva `@rendermode`: hereda el de `ListaDeTramos`. **Qué no es:** una pieza atada a un modo. Microsoft pide que el autor de un componente lo escriba para cualquier modo: «component authors should typically design components to support any render mode or hosting model» (`MS-RM`, «Apply a render mode to a component definition»).

**Equivalencia con React.** Si venís de React, es la misma forma: los datos entran como *props* y el padre le pasa al hijo la función que reacciona, «You can declare an event handler in a parent and pass it as a prop to a child», y «By convention, event handler props should start with `on`, followed by a capital letter» (react.dev, *Responding to Events*). Aquí el parámetro de evento se llama `AlQuitar` por la misma convención, en castellano. La diferencia es dónde corre: en este panel, el método del padre se ejecuta en el servidor.

El artefacto que deja la sección, un componente con sus parámetros y su evento, es el que usan los temas siguientes del panel: el cascarón de [U-N4.9](#u-n4-9) y los diálogos y asistentes compartidos de [U-N4.4](#u-n4-4), que son componentes con la misma forma.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La fila del tramo es un componente: la usa la lista de tramos y la podrá usar la consulta por ruta (HC-3) | C4: la superficie entra como palabra del catálogo, dentro del parámetro `TramoResponse`. C5: el código que falta en un tramo incompleto se muestra «(sin código)», sin que la fila lo invente |
| E2 | La fila del bacheo sigue la misma forma: dato por parámetro, acción por evento | Ninguno |
| E3 | No aplica: la geometría se edita desde QGIS, sin el panel | — |
| E4 | No cambia nada: los componentes viajan en el proyecto y se compilan con él | Con el SDK de `global.json` |
| E5 | Los componentes Razor también corren dentro de la app de la guía 7, con otro modelo de ejecución ([T-N13.3.1](#t-n13-3-1)<!-- etapa 6 -->) | C2: captura MAUI |
| E6, E7 | No aplica: no deciden cómo se parte una pantalla | — |

En C1 no hay diferencia de contenido. Con C, criterio de esta guía: la especificación nombra cada componente con sus parámetros y sus eventos, y la prueba de bUnit de la parte 4 es la compuerta que el agente tiene que dejar en verde.

#### 4. Ejemplos concretos

**EJ-N4.1 (ver [T-N4.1.1](#t-n4-1-1)).** De él, aquí se usa el componente sin ruta `FilaDeTramo` y sus pruebas. La fila, completa (se escribe a mano):

```razor
@* src/EJ-N4.1.Tramos.Panel/Components/Shared/FilaDeTramo.razor *@
@* Un componente: recibe un tramo por parámetro y avisa por evento cuando la persona pide quitarlo.
   No tiene @page, así que no tiene ruta: sólo existe dentro de otro componente. *@

<tr>
    <td>@(Tramo.Codigo ?? "(sin código)")</td>
    <td>@Tramo.Superficie</td>
    <td>@Tramo.ProgresivaOrigenKm</td>
    <td>@Tramo.ProgresivaDestinoKm</td>
    <td><button type="button" class="quitar" @onclick="AvisarQuitar">Quitar</button></td>
</tr>

@code {
    /// <summary>El dato entra por parámetro: lo pone el componente que contiene a la fila.</summary>
    [Parameter, EditorRequired]
    public TramoResponse Tramo { get; set; } = default!;

    /// <summary>El evento sale hacia el que contiene a la fila. La fila no quita nada: avisa.</summary>
    [Parameter]
    public EventCallback<Guid> AlQuitar { get; set; }

    private Task AvisarQuitar() => AlQuitar.InvokeAsync(Tramo.Id);
}
```

Y la línea de la página que la usa (de `ListaDeTramos.razor`, en [T-N4.1.1](#t-n4-1-1)):

```razor
<FilaDeTramo @key="tramo.Id" Tramo="tramo" AlQuitar="QuitarTramo" />
```

`Tramo="tramo"` llena el parámetro; `AlQuitar="QuitarTramo"` le da a la fila el método de la página que se va a llamar con el `Id`. `[EditorRequired]` marca el parámetro como obligatorio para quien escribe la etiqueta; qué avisa el compilador si falta no se provocó (SIN VERIFICAR). `@key="tramo.Id"` le da a cada fila la identidad de su tramo, para que Blazor no confunda una fila con otra al quitar una del medio; su efecto no lo mide este ejemplo (SIN VERIFICAR: la página de Microsoft sobre `@key` no se consultó para esta guía). `TramoResponse` es el contrato que publica la API, con sus cinco campos (`Id`, `Codigo`, `Superficie`, `ProgresivaOrigenKm`, `ProgresivaDestinoKm`), de [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->; la fila no ve la entidad del dominio.

**Las pruebas.** Cuatro pruebas de bUnit 2.15.2 con NUnit 4.3.2, en `tests/EJ-N4.1.Tramos.Panel.Tests/ListaDeTramosTests.cs`: la página muestra 3 tramos; «Sumar» la vuelve a pintar con 4; «Quitar» en la primera fila la deja en 2 («Hay 2 tramos. Se quitó RN99990010.»); y la fila, pintada sola con un tramo y un método de prueba como `AlQuitar`, avisa el `Id` de su tramo. No se transcriben: cómo se escribe una prueba de bUnit es de [T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->. La salida (`SALIDA.md`, paso 3):

```text
$ dotnet test EJ-N4.1-Pagina-Interactive-Server.slnx --no-build
Passed!  - Failed:     0, Passed:     4, Skipped:     0, Total:     4, Duration: 334 ms - Tramos.Panel.Tests.dll (net10.0)
```

Lo que prueban y lo que no: bUnit pinta en memoria, así que prueba que un clic cambia el dato, que la tabla se vuelve a pintar y que la fila avisa por evento; no prueba el viaje del clic por el circuito, que en EJ-N4.1 sigue SIN VERIFICAR.

#### 5. Preguntas guía

- En la fila de un bacheo, ¿qué dato entra por parámetro y qué evento sale? ¿Quién decide qué pasa con ese evento?
  *Pista:* [T-N4.1.2, parte 2](#t-n4-1-2), la primera pregunta y su «qué no es»; la fila del tramo de la parte 4 es el modelo.
- Te pasan un componente que llama al almacén para quitar el tramo: ¿qué problema le ves si lo usan dos páginas distintas, y cómo lo cambiás?
  *Pista:* [T-N4.1.2, parte 2](#t-n4-1-2), «Un componente que decide», y la primera fila de la parte 6.
- ¿Qué layout envuelve a la página de los tramos, y en qué archivo se declara su ruta?
  *Pista:* [T-N4.1.2, parte 2](#t-n4-1-2), el término «Layout»; la ruta, en la página de EJ-N4.1 ([T-N4.1.1, parte 4](#t-n4-1-1)).
- ¿Cuándo no aplica? Cuando la pieza aparece una sola vez y no tiene nada que avisar: separarla en un componente agrega un archivo y un parámetro sin quitar ninguna repetición.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La fila recibe el almacén con `@inject` y quita el tramo ella misma | La fila recibe el tramo y avisa `AlQuitar`; la página quita |
| La fila con `@page "/fila"` «para probarla» | La fila sin ruta, probada sola con bUnit |
| El parámetro es la entidad del dominio, con todos sus campos | El parámetro es `TramoResponse`, el contrato que publica la API |
| La fila declara `@rendermode InteractiveServer` | La fila no declara modo: lo hereda de la página |

**Antipatrones.** Un componente que decide en lugar de avisar; un componente con ruta que sólo se usa adentro de otro; atar un componente a un modo de render; dar por probado el panel porque pasa bUnit.

**Puntos clave.**
- Un componente Razor recibe datos por `[Parameter]` y avisa por `EventCallback<T>`.
- La página es un componente con `@page`; sin `@page` no hay ruta.
- La pieza no decide: decide el componente que la contiene.
- El modo de render baja de la página a sus piezas.

#### 7. Anexo

Plantilla comentada de un componente sin ruta:

```razor
@* ¿Tiene ruta propia? Si se usa sólo dentro de otro, no lleva @page. *@
@* ¿Necesita un modo? No: lo hereda de quien lo contiene. *@

<…marcado que muestra el dato…>

@code {
    // ¿Qué dato necesita para mostrarse, y quién se lo da? Un parámetro por dato.
    [Parameter, EditorRequired]
    public TipoDelDato Dato { get; set; } = default!;

    // ¿Qué puede pedir la persona aquí, y quién decide qué hacer? Un evento por pedido.
    [Parameter]
    public EventCallback<TipoDelAviso> AlPedirAlgo { get; set; }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `@page` | ¿La pieza tiene que abrirse sola, con una dirección? Si no, no va |
| `[Parameter]` | ¿Qué dato necesita y quién se lo da? |
| `[EditorRequired]` | ¿Sin ese dato la pieza no tiene sentido? |
| `EventCallback<T>` | ¿Qué pidió la persona, y qué dato necesita quien decide (el `Id`, por ejemplo)? |
| El nombre del evento | ¿Empieza con «Al» y dice qué pasó, como `AlQuitar`? |

**Lista de verificación.**
- [ ] El componente no tiene `@page`, salvo que sea una página.
- [ ] Cada dato entra por un `[Parameter]`; ningún dato llega por `@inject` si lo puede dar quien lo contiene.
- [ ] Cada acción de la persona sale por un `EventCallback`; el componente no decide.
- [ ] Una prueba de bUnit pinta el componente solo, con su parámetro, y comprueba el aviso.

**Fuentes.**
- `MS-RM` (cita completa en [T-N4.1.1](#t-n4-1-1), «Fuentes»): «Render mode propagation», «Render mode inheritance», «Apply a render mode to a component definition».
- react.dev, *Responding to Events*, https://react.dev/learn/responding-to-events (consultada el 2026-12-09).
- bUnit 2.15.2, https://www.nuget.org/packages/bunit (consultada el 2026-12-08); NUnit 4.3.2, https://www.nuget.org/packages/NUnit/4.3.2 (publicada el 2024-12-28; consultada el 2026-12-09), la versión que fija `Directory.Packages.props` del repositorio de guías.
- `SALIDA.md` de EJ-N4.1 (ver [T-N4.1.1](#t-n4-1-1), «Fuentes»).

<a id="t-n4-1-3"></a>
### T-N4.1.3 Interactive Server frente a WebAssembly: dónde corre el código y cómo llega a los datos

Marca PPS: complementario (los temas que exceden la pasantía quedan como consulta) · Escenarios: E1, E2, E5 · C2 · Ejemplos: EJ-N4.22 (`Ejemplos/01-Clean/EJ-N4.22-Server-Frente-A-WebAssembly/`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir, para cada modo interactivo de Blazor, dónde corre el C# de la página y cómo llega a la base: Interactive Server puede usar EF Core en su mismo proceso, con una fábrica de contextos; Interactive WebAssembly corre en el navegador y le pide los datos a una API; Auto pone la llamada detrás de una interfaz con dos implementaciones. Y por qué el panel del caso, que es Interactive Server, igual pasa por la API.

**Qué se necesita.** [T-N4.1.1](#t-n4-1-1) (el modo y el circuito), [T-N2.1.3](#t-n2-1-3)<!-- etapa 6 --> (el contexto de EF Core como unidad de trabajo) y [T-N3.1.1](#t-n3-1-1)<!-- etapa 6 --> (un pedido HTTP y su respuesta).

**La pregunta:** «Si el panel pasara a WebAssembly, ¿cómo llegaría a la base?». La respuesta corta: por la API, como hoy; cambia desde dónde sale la llamada. El panel del caso ya le pide todo a la API, así que el camino a los datos es el mismo; lo que cambia es que el pedido sale del navegador y no del servidor del panel (la parte 2 dice qué trae eso).

#### 2. Definición

Tres términos de apoyo. **Fábrica de contextos** es el servicio `IDbContextFactory<T>` de EF Core: en lugar de recibir un contexto armado, la página recibe la fábrica y crea un contexto nuevo para cada operación, que descarta al terminar. **Sandbox** (caja de arena) es el encierro en que el navegador corre el código de una página: no la deja abrir archivos del equipo ni conectarse a cualquier servidor. **Auto** (Interactive Auto) es el modo que arranca como Interactive Server y, cuando el navegador ya bajó lo necesario, sigue como WebAssembly en las visitas siguientes.

**¿Dónde corre el C# de una página interactiva, y cómo llega a la base en cada modo?**

**Respuesta: en Interactive Server corre en el servidor y puede usar EF Core ahí mismo, con una fábrica; en WebAssembly corre en el navegador y le pide los datos a una API del servidor, que es la que usa EF Core; en Auto, una interfaz tapa la diferencia.**

Microsoft da la tabla de los modos: Interactive Server es «Interactive server-side rendering (interactive SSR) using Blazor Server», con lugar de render «Server»; Interactive WebAssembly, «Client-side rendering (CSR) using Blazor WebAssembly», en «Client»; Interactive Auto, «Interactive SSR using Blazor Server initially and then CSR on subsequent visits after the Blazor bundle is downloaded», en «Server, then client» (`MS-RM`, «Render modes»). Los tres empiezan con el **prerenderizado**: «Prerendering is enabled by default for interactive components» (`MS-RM`), así que, por defecto, la primera pasada la arma el servidor, también en WebAssembly: «When using the interactive WebAssembly and Auto render modes, components are prerendered by default» (`MS-API`, «Service abstractions for web API calls»). Se puede desactivar: «When using the WebAssembly render mode, you also have the option of disabling prerendering, so the components only render from the client» (`MS-API`, misma sección).

| Modo | Dónde corre el C# | Qué lo mantiene vivo | Cómo llega a los datos | Si se corta la red |
| --- | --- | --- | --- | --- |
| Interactive Server | En el servidor; al navegador sólo llegan los cambios de la página | El circuito, una conexión abierta por persona ([T-N4.1.1](#t-n4-1-1)) | Puede usar EF Core en el mismo proceso, con una fábrica de contextos; o llamar a una API | La página deja de responder: el aviso de reconexión tapa la pantalla |
| Interactive WebAssembly | En el navegador, en el runtime de .NET que bajó con la página | El propio navegador: después de la descarga no necesita conexión para reaccionar | Por HTTP, a una API del servidor; la API usa EF Core. Con el prerenderizado (activo por defecto) la página también corre una vez en el servidor: la interfaz de Auto, o el prerenderizado desactivado | La página sigue reaccionando, pero cada pedido de datos falla |
| Interactive Auto | Primero en el servidor; en las visitas siguientes, en el navegador | El circuito al principio; después, el navegador | Detrás de una interfaz: en el servidor, acceso directo; en el navegador, `HttpClient` a la API | Depende de cuál de los dos esté corriendo esa página |

**Por qué una fábrica en Interactive Server.** EF Core registra el contexto como servicio «scoped», y en Blazor del lado del servidor el «scope» dura lo que dura el circuito: «the instance is shared across components within the user's circuit», y el contexto «isn't thread safe and isn't designed for concurrent use» (`MS-EF`, «Database access»). Dos componentes de la misma pantalla que consultan a la vez comparten un contexto que no admite dos operaciones juntas. Por eso: «The recommended approach to create a new DbContext with dependencies is to use a factory» (`MS-EF`, «New DbContext instances»), con `AddDbContextFactory` en `Program.cs` y `@inject IDbContextFactory<…>` en la página.

**Por qué una API en WebAssembly.** «Blazor WebAssembly apps run in a WebAssembly sandbox that prevents most direct database connections» (`MS-EF`, nota inicial). Además, todo lo que baja al navegador lo puede leer quien lo usa: una cadena de conexión ahí sería pública. La página le pide los datos a una API; la API, en el servidor, es la que tiene la cadena de conexión y usa EF Core.

**Por qué una interfaz en Auto (y en WebAssembly con prerenderizado).** La misma página puede correr en los dos lados, así que no puede depender de uno; Microsoft lo dice de los dos modos: «components using these render modes should be designed so that they run successfully from both the client and the server» (`MS-API`, misma sección). Una página WebAssembly que sólo recibe el cliente tipado falla al prerenderizarse si el servidor no registra ese servicio. La salida: «the recommended approach is to abstract that API call behind a service interface and implement client and server versions of the service» (`MS-API`, «Service abstractions for web API calls»). La versión del cliente llama con `HttpClient`; la del servidor accede directo, y Microsoft desaconseja que el servidor se llame a sí mismo por HTTP: «Injecting an HttpClient on the server that makes calls back to the server isn't recommended, as the network request is typically unnecessary» (`MS-API`, misma sección). El ejemplo de Microsoft es `BlazorWebAppCallWebApi`.

**Qué no es:** EF Core dentro del navegador. Microsoft lo deja afuera: «Running EF Core in Blazor WebAssembly is beyond the scope of this article» (`MS-EF`). Trabajar sin conexión, en este material, es la guía 7: la app móvil guarda en el equipo con EF Core y SQLite, pero dentro del contenedor nativo, no en el sandbox del navegador ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->); los tres modelos de hospedaje (Server, WebAssembly, Hybrid) se comparan en [T-N13.3.1](#t-n13-3-1)<!-- etapa 6 -->.

**El panel del caso pasa por la API, aunque sea Interactive Server.** Podría usar EF Core directo, con fábrica; no lo hace a propósito. El panel no referencia Application, Infrastructure ni Domain: lee y escribe llamando a la API, con el cliente tipado `ClienteDeTramos` de EJ-N4.20, y el «sin permiso» que muestra es la respuesta de la API. Así hay **una sola puerta a las reglas**: la autorización y las reglas del caso se aplican en la API, para el panel y para cualquier otro cliente, y no hay un atajo que las saltee. La prueba de concepto PdC-2, «El panel pasa por la API» (`Integracion/Pruebas-De-Concepto/PdC-2-El-Panel-Pasa-Por-La-API/`), lo comprueba: con la API detenida, el panel no lee ni escribe. La consecuencia es la respuesta a la pregunta del tema: **pasar el panel a WebAssembly o a Auto no cambia cómo llega a los datos**; cambia dónde corre la página. Esto no contradice la advertencia de Microsoft sobre llamarse a sí mismo: en el caso, el panel y la API son dos aplicaciones distintas, y la llamada cruza de una a otra.

**Qué cambia si el panel pasa a WebAssembly.** El camino es el mismo, pero la llamada sale del navegador, y eso trae tres consecuencias. Primera: la API tiene que ser alcanzable desde el navegador de la persona, no sólo desde el servidor del panel. Segunda: si el panel se sirve desde otro origen, la API tiene que admitirlo: «Blazor WebAssembly apps are often prevented from making direct calls across origins to web APIs due to Cross-Origin Request Sharing (CORS) security» (`MS-API`, «Cross-Origin Resource Sharing (CORS)»). Tercera: la credencial con que se llama a la API pasa al navegador, donde todo lo que baja se puede leer; tiene que ser la de la persona que entró al panel, nunca una guardada en el proyecto. En archivos: cambian el modo de render del componente, el registro del `HttpClient` en `Program.cs` (que pasa al proyecto `.Client`, con la dirección de la API que ve el navegador) y, en la API, su política de CORS; el cliente tipado `ClienteDeTramos` y lo que la página hace con él no cambian.

**Cómo se decide el modo leyendo un requisito.** Tres preguntas, en este orden:
1. **¿Tiene que andar sin conexión?** Si la persona trabaja sin señal (E5, el campo), ningún modo del navegador alcanza: va la app de la guía 7. Si se tolera un corte breve sin perder lo que se está mirando, WebAssembly o Auto; si no, Interactive Server sirve (el Plan lo dice del panel: «apto para oficina, no funciona sin conexión»).
2. **¿Cuántas personas a la vez?** Cada persona en Interactive Server ocupa un circuito, con su memoria, en el servidor; con muchas, WebAssembly descarga ese trabajo en cada navegador, a cambio de una primera descarga más pesada.
3. **¿Dónde están los datos y quién guarda las reglas?** Si los datos y sus reglas viven detrás de una API (como en el caso), el modo no cambia el acceso: la página llama a la API. Si la página es una herramienta interna sin API, en el mismo servidor que la base, Interactive Server con una fábrica de contextos es lo más corto.

El artefacto que deja la sección, la tabla de los modos con su acceso a datos, es el que usa quien diseña una pantalla nueva del panel: antes de elegir un modo, ubica dónde están los datos y quién decide sobre ellos.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1, E2 | El panel de carga y consulta es Interactive Server y le pide todo a la API (PdC-2); el tema explica por qué y qué pasaría con otro modo | C2: si el panel cambiara de modo, la parte que llama a la API no cambia |
| E5 | Sin señal no sirve ningún modo del navegador: la captura es la app de la guía 7, con base local ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->) | C2: captura MAUI |
| E3, E4, E6, E7 | No aplica: no deciden dónde corre una pantalla | — |

En C1 no hay diferencia de contenido. Con C, criterio de esta guía: la especificación de una pantalla dice su modo y por dónde llega a los datos, y el agente no agrega una referencia del panel a Application o Infrastructure.

#### 4. Ejemplos concretos

**EJ-N4.22** (`Ejemplos/01-Clean/EJ-N4.22-Server-Frente-A-WebAssembly/`) pone los dos caminos en proyectos que compilan. Aquí, el acceso a datos de cada modo, en su forma mínima (plantillas para adaptar; los nombres son los de EJ-N4.22, salvo `ClienteDeTramos`, que es el del panel de EJ-N4.20).

Interactive Server con fábrica, en el mismo proceso que la base. En `Program.cs`:

```csharp
builder.Services.AddDbContextFactory<TramosContext>(o =>
    o.UseNpgsql(builder.Configuration.GetConnectionString("Tramos")));
```

Y en la página, un contexto por operación:

```razor
@inject IDbContextFactory<TramosContext> Fabrica

@code {
    private List<Tramo> tramos = [];

    protected override async Task OnInitializedAsync()
    {
        await using var contexto = await Fabrica.CreateDbContextAsync();
        tramos = await contexto.Tramos.AsNoTracking().ToListAsync();
    }
}
```

WebAssembly sin prerenderizado (y el panel del caso, en cualquier modo): la página recibe un cliente tipado y la API es la que usa EF Core. Con el prerenderizado activo, use la forma de Auto.

```csharp
public sealed class ClienteDeTramos(HttpClient http)
{
    public Task<List<TramoResponse>?> ListarAsync() =>
        http.GetFromJsonAsync<List<TramoResponse>>("api/tramos");
}
```

Auto (y WebAssembly con prerenderizado): una interfaz y dos implementaciones, registrada una en cada proyecto.

```csharp
public interface IConsultaDeTramos
{
    Task<IReadOnlyList<TramoResumen>> ListarPorRutaAsync(string ruta, CancellationToken ct = default);
}

// En el proyecto .Client: va por la API.
public sealed class ConsultaDeTramosEnCliente(HttpClient http) : IConsultaDeTramos { /* GetFromJsonAsync */ }

// En el proyecto del servidor: acceso directo, sin pedido HTTP a sí mismo.
public sealed class ConsultaDeTramosEnServidor(IDbContextFactory<TramosContext> fabrica) : IConsultaDeTramos { /* fábrica */ }
```

En el caso, el servidor del panel no tiene la base: su «versión del servidor» también llama a la API, porque la API es otra aplicación.

#### 5. Preguntas guía

- Si el panel pasara a WebAssembly, ¿cómo llegaría a la base? ¿Qué archivo del panel cambiaría y cuál no?
  *Pista:* [T-N4.1.3, parte 2](#t-n4-1-3), «El panel del caso pasa por la API».
- Dos componentes de la misma página Interactive Server consultan la base a la vez con un contexto inyectado y uno falla. ¿Por qué, y qué cambiás?
  *Pista:* [T-N4.1.3, parte 2](#t-n4-1-3), «Por qué una fábrica», y la primera plantilla de la parte 4.
- Te piden una pantalla para cargar bacheos en la ruta, donde no hay señal. ¿Qué modo de Blazor elegís?
  *Pista:* [T-N4.1.3, parte 2](#t-n4-1-3), la primera pregunta de «Cómo se decide el modo»; después, [T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->.
- ¿Cuándo no aplica? Cuando la página es estática (sin modo interactivo): no hay circuito ni runtime en el navegador, y los datos se leen en el servidor al armar la respuesta.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una página Interactive Server con `@inject TramosContext` compartido por todo el circuito | `IDbContextFactory<TramosContext>` y un contexto por operación |
| Una cadena de conexión en el proyecto WebAssembly | La cadena de conexión sólo en la API; el navegador llama por HTTP |
| En Auto, la versión del servidor llama por HTTP a su propio servidor | La versión del servidor accede directo; la del cliente, por `HttpClient` |
| El panel del caso referencia Application «porque es Interactive Server y puede» | El panel llama a la API: una sola puerta a las reglas (PdC-2) |

**Antipatrones.** Elegir el modo por moda y no por el requisito; buscar EF Core «dentro del navegador» para trabajar sin conexión; abrir un atajo del panel a las reglas porque el modo lo permite.

**Puntos clave.**
- Interactive Server corre en el servidor: puede usar EF Core directo, con fábrica.
- WebAssembly corre en el sandbox del navegador: llega a los datos por una API; si se prerenderiza (por defecto), también necesita la interfaz de Auto.
- Auto pone el acceso detrás de una interfaz con dos implementaciones.
- En el caso, el panel pasa por la API en cualquier modo: cambiar el modo no cambia el acceso a datos.

#### 7. Anexo

Plantilla de decisión, para una pantalla nueva:

| Pregunta | Si la respuesta es… | Entonces |
| --- | --- | --- |
| ¿Tiene que andar sin conexión? | Sí, sin señal durante horas | App de la guía 7, no una página web |
| ¿Cuántas personas a la vez? | Muchas, con poco servidor | WebAssembly o Auto |
| ¿Dónde están los datos y sus reglas? | Detrás de una API | La página llama a la API, en cualquier modo |
| ¿Dónde están los datos y sus reglas? | En la misma aplicación, sin API | Interactive Server con fábrica de contextos |

**Lista de verificación.**
- [ ] El modo está elegido por las tres preguntas, y la elección queda escrita.
- [ ] Si la página usa EF Core en Interactive Server, recibe la fábrica, no el contexto.
- [ ] Ningún proyecto que baja al navegador tiene una cadena de conexión.
- [ ] En Auto, cada proyecto registra su implementación de la interfaz.

**Fuentes.**
- Microsoft Learn, *ASP.NET Core Blazor render modes* (`MS-RM`), https://learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes?view=aspnetcore-10.0 (consultada el 2026-12-21; cita completa en [T-N4.1.1](#t-n4-1-1), «Fuentes»): «Render modes», «Automatic (Auto) rendering».
- Microsoft Learn, *ASP.NET Core Blazor with Entity Framework Core (EF Core)* (`MS-EF`), https://learn.microsoft.com/en-us/aspnet/core/blazor/blazor-ef-core?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-21): nota inicial, «Database access», «New DbContext instances».
- Microsoft Learn, *Call a web API from an ASP.NET Core Blazor app* (`MS-API`), https://learn.microsoft.com/en-us/aspnet/core/blazor/call-web-api?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-21): «Service abstractions for web API calls», «Cross-Origin Resource Sharing (CORS)».
- PdC-2, «El panel pasa por la API» (`Integracion/Pruebas-De-Concepto/PdC-2-El-Panel-Pasa-Por-La-API/README.md`), y EJ-N4.20 (`Program.cs` del panel, el cliente tipado).
