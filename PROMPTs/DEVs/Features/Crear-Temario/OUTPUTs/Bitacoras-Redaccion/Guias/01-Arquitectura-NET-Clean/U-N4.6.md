<a id="u-n4-6"></a>
## U-N4.6 Interop con JavaScript

Marca PPS: complementario<!-- etapa 6: PC:L340 -->

**Qué es.** Casi todo el panel se escribe en C#: Blazor arma la página y la actualiza sin que haga falta JavaScript. Pero hay cosas que sólo el navegador sabe hacer, como guardar un dato en la computadora de la persona o dibujar un mapa, y para eso hace falta un JavaScript. Esta unidad enseña a escribir ese JavaScript dentro del propio proyecto, a usarlo desde una página en C# sin colgar sus funciones del espacio global de la página y a soltarlo cuando la página se cierra. El Plan de Trabajo de la PPS lo pide para el mapa, que entra en el Bloque 1 (I6): «tres incrementos (1.º sin datos espaciales = compromiso; 2.º y 3.º = Bloques 1 y 2)»<!-- etapa 6: PC:L340 -->, con el mapa «aislado en un componente»<!-- etapa 6: PC:L234 -->. El JavaScript que llega de otro proyecto, con su propia construcción, es de [U-N4.10](#u-n4-10), que continúa esta unidad.

**Para quién.** El practicante (perfiles A, B y C) que va a sumar al panel algo que C# no alcanza solo; en el caso, el camino al mapa del tramo del Bloque 1 (I6, E3), en el panel web Blazor Interactive Server (C2). Si viene de React, la idea le va a resultar conocida, y la parte 2 marca dónde se parece. Las siglas del caso son las del marco de referencia (`MR`): los escenarios E1 a E7 ([§2](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-escenarios)), los contextos C1 a C5 ([§3](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-contextos)), donde C1 es el método, tradicional o SDD, y los incrementos I0 a I7 ([§5](../../01-Marco-De-Referencia/Marco-De-Referencia.md#mr-incrementos)).

**Qué deja.** Escribir un módulo de JavaScript propio, usarlo desde una página en C# después del primer render y liberarlo al salir, con una prueba que lo muestre. Se comprueba con el punto 4 de la definición de terminado del Plan, «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->: el ejemplo EJ-N4.18 compila, pasan sus cuatro pruebas y la página prerenderizada responde 200; y el lector explica por qué el mismo import, movido a `OnInitializedAsync`, rompe la página con un 500.

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): dónde corre el C# de la pantalla y qué es el circuito ([T-N4.1.1](#t-n4-1-1)); componentes Razor, parámetros y eventos ([T-N4.1.2](#t-n4-1-2)).
- JavaScript básico: una función, `export` y el objeto `localStorage` del navegador. Se da por sabido: ninguna unidad del temario lo enseña.

**Temas.** [T-N4.6.1 Módulo JS aislado](#t-n4-6-1)

<a id="t-n4-6-1"></a>
### T-N4.6.1 Módulo JS aislado

Marca PPS: complementario (heredada de la unidad) · Escenarios: E3 (puente a N9, I6), E1 (ILUSTRATIVO), E4, E5 (guía 7) · Ejemplos: EJ-N4.18 (E: la demo de Lab-Documentos en `19fa5b9`, sin corrida; traslado al panel, con `SALIDA.md`: compilación, pruebas, página prerenderizada, falla provocada y el recorrido en un navegador, corridas el 2026-12-09)

#### 1. Resumen ejecutivo

**Qué se aprende.** A llamar desde una página Blazor a un JavaScript escrito por uno mismo, sin funciones globales: importarlo cuando ya hay navegador, guardar la referencia que devuelve el import, usarla y liberarla cuando la página se descarta, aunque el navegador ya no esté.

**Qué se necesita.** [U-N4.1](#u-n4-1), JavaScript básico y el SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`.

Una página Interactive Server corre en el servidor; el navegador sólo muestra lo que el circuito le manda. Cuando la página necesita algo que vive en el navegador, como `localStorage`, tiene que pedírselo a un JavaScript. La forma que recomienda Microsoft es un módulo: un archivo `.js` que exporta funciones y que la página importa, en lugar de colgar funciones de `window`. Esta sección muestra los tres momentos de ese módulo en la vida de la página (cuándo se importa, cómo se usa y quién lo suelta) con un ejemplo corrido sobre el esqueleto del panel. Es la base de [U-N4.10](#u-n4-10), donde el JavaScript ya no lo escribe uno, y del mapa de [U-N9.4](#u-n9-4)<!-- etapa 6 -->.

#### 2. Definición

Tres términos de apoyo. **Interop** (de *interoperability*) es la llamada entre los dos lenguajes, de C# a JavaScript o al revés. **Prerenderizado** es la primera pasada de la página: el servidor la arma como HTML y la manda, antes de que exista el circuito; en ese momento no hay navegador del otro lado que pueda ejecutar JavaScript. **`localStorage`** es un almacén de pares clave y valor que el navegador guarda para cada sitio y que no viaja al servidor.

**¿Cómo uso desde una página en C# un JavaScript que escribo yo, dentro del proyecto, sin colgar sus funciones de `window`?**

**Respuesta: con un módulo JS aislado: un archivo `.js` que exporta sus funciones y que la página importa con `IJSRuntime`, que le devuelve una referencia (`IJSObjectReference`) por la que llama a esas funciones.**

Resuelve el choque de nombres y la dependencia oculta: las funciones del módulo no quedan en `window`, y sólo las usa quien importa el módulo, así que la dependencia queda a la vista en la página que lo importa. MDN lo explica del lado de JavaScript: «modules are executed in their own scope, not in the global scope» ([MDN, *JavaScript modules*](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)). No es un control de acceso: el archivo se sirve como cualquier archivo estático (en EJ-N4.18, `/js/ultimo-tramo.js` responde 200) y otra página podría importarlo. La fuente oficial lo dice así: «JS isolation provides the following benefits: Imported JS no longer pollutes the global namespace. Consumers of a library and components aren't required to import the related JS» (`MS-JS`, «JavaScript isolation in JavaScript modules»). La palabra `import` en `JS.InvokeAsync<IJSObjectReference>("import", "./js/ultimo-tramo.js")` no es una función del proyecto: «By convention, the `import` identifier is a special identifier used specifically for importing a JS module» (`MS-JS`), y la ruta, con el `./` obligatorio, es la del archivo bajo `wwwroot`. **Qué no es:**
- Una función global, colgada de `window` y llamada con `JS.InvokeVoidAsync("guardarTramo", …)` (nombre ILUSTRATIVO): el identificador de esa llamada «is relative to the global scope (`window`)», y la misma página de Microsoft advierte de su ejemplo con función global: «The preceding example pollutes the client with a global function» (`MS-JS`).
- Un `<script type="module">` que C# no invoca, como `Components/Layout/ReconnectModal.razor.js`, que trae la plantilla y que el panel carga sin que ninguna página en C# lo llame.
- Manipular el DOM que Blazor administra: el módulo de este tema guarda un dato en el navegador y no toca los elementos que la página dibuja.
- Un proyecto de JavaScript con su propia construcción (TypeScript, `npm`, un bundle): eso es [U-N4.10](#u-n4-10).

**¿En qué momento de la vida de la página hay, por primera vez, un navegador del otro lado que pueda recibir la llamada?**

**Respuesta: después del primer render interactivo, en `OnAfterRenderAsync(firstRender)` con `firstRender` en `true`; ahí va el import.**

Resuelve la falla del prerenderizado: «During prerendering, calling into JavaScript (JS) isn't possible» (`MS-JS`, «Prerendering»), y en una app del servidor el prerenderizado está activo por omisión (`MS-JS`, «Invoke JS functions»). `firstRender` es el nombre que usa Microsoft para el parámetro; el nombre lo elige quien escribe la página, y en EJ-N4.18 se llama `primeraVez`. El `if (!primeraVez) return;` hace que el import ocurra una sola vez, aunque la página se vuelva a pintar. **Qué no es:** `OnInitializedAsync`, que corre también durante el prerenderizado. Medido en EJ-N4.18: con el import en `OnInitializedAsync`, el pedido de la página da 500 y el registro dice «JavaScript interop calls cannot be issued at this time. This is because the component is being statically rendered» (salida en la parte 4). Quien viene de React lo reconoce: un efecto «only run on the client. They don't run during server rendering» ([react.dev, *useEffect*](https://react.dev/reference/react/useEffect)); `OnAfterRenderAsync` cumple ese papel en Blazor.

**¿Quién le avisa al navegador que la página ya no va a usar lo que importó, y qué pasa si para entonces el navegador ya se fue?**

**Respuesta: la propia página, al implementar `IAsyncDisposable`: en `DisposeAsync` libera la referencia con `modulo.DisposeAsync()` y atrapa `JSDisconnectedException`, que llega cuando el circuito ya se cerró.**

Resuelve dos cosas. La referencia apunta a un objeto que vive en el navegador, y la fuente pide liberarlo en `IAsyncDisposable.DisposeAsync` «for garbage collection» (`MS-JS`). Y en el servidor, si la persona cerró la pestaña, la liberación misma falla. El circuito viaja sobre SignalR, la biblioteca de ASP.NET Core que mantiene abierta la conexión entre el servidor y el navegador; la fuente dice: «JS interop calls can't be issued after Blazor's SignalR circuit is disconnected», y entre las llamadas que «fail and log a message» están las «Dispose/DisposeAsync calls on any IJSObjectReference». El motivo del `try-catch` es el registro: «In order to avoid logging JSDisconnectedException or to log custom information in server-side Blazor, catch the exception in a try-catch statement» (`MS-JS`, «JavaScript isolation in JavaScript modules»). Con el `catch`, la excepción no sale de `DisposeAsync` y no deja un error en el registro. Lo que pasa sin el `catch` en un circuito real no se midió: SIN VERIFICAR. **Qué no es:** dejarlo al recolector de basura de .NET, que no ve el objeto del navegador; tampoco es atrapar cualquier excepción: se atrapa sólo `JSDisconnectedException`, la del circuito cerrado. En React es la función de limpieza del efecto, que corre «after your component is removed from the DOM» ([react.dev, *useEffect*](https://react.dev/reference/react/useEffect)).

```mermaid
sequenceDiagram
  participant S as Servidor (la página en C#)
  participant N as Navegador
  S->>N: prerenderizado: HTML con «Cargando…», sin JavaScript de la página
  N->>S: se abre el circuito
  S->>S: OnAfterRenderAsync(primeraVez = true)
  S->>N: import("./js/ultimo-tramo.js")
  N-->>S: IJSObjectReference (la referencia al módulo)
  S->>N: modulo.leer / guardar / olvidar
  S->>N: al descartar la página: modulo.DisposeAsync()
  Note over S,N: si el circuito ya se cerró, llega JSDisconnectedException y la página la atrapa
```

El artefacto que deja esta sección es una página que importa, usa y libera su propio módulo. La pregunta siguiente es qué cambia cuando ese JavaScript no lo escribe uno sino que sale de otro proyecto, con su propia construcción: [T-N4.10.1](#t-n4-10-1).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El panel del tramo puede usar lo que sólo tiene el navegador. En EJ-N4.18, recordar en el navegador el último tramo consultado: un uso ILUSTRATIVO, que ninguna historia del caso pide | C2: sólo el panel web Blazor Interactive Server, que tiene circuito; sin conexión no hay interop |
| E2 | La misma forma sirve a la página del bacheo; no se agrega nada propio | Ninguno |
| E3 | Es el paso previo del mapa del Bloque 1: en I6 el orden es U-N9.3 → U-N4.6 → U-N9.4 (`MR` §5). El mapa del tramo llega por [U-N4.10](#u-n4-10) y [U-N9.4](#u-n9-4)<!-- etapa 6 --> | C3: Bloques 1 y 2, fuera del compromiso |
| E4 | El módulo es un archivo de `wwwroot` del proyecto: viaja con el repositorio y el panel lo sirve como archivo estático, sin un paso a mano ni Node.js (en EJ-N4.18, `/js/ultimo-tramo.js` responde 200) | Con el SDK de `global.json` |
| E5 | Fuera del panel. La guía 7 toma la demo citada en la parte 4 como cliente de subida reanudable de evidencias ([T-N13.8.4](#t-n13-8-4)<!-- etapa 6 -->; la cola reanudable en la app sigue A CONSTRUIR) | C2: captura MAUI sin conexión |
| E6, E7 | No aplica: la revisión en oficina y el paso del problema a la lista no deciden cómo llama una página a JavaScript | — |

En C1 no hay diferencia de contenido: con B o con C la página es la misma. Con C, criterio de esta guía: la especificación nombra el módulo, sus funciones exportadas y los dos momentos (import tras el primer render, liberación al salir), y el agente no da la tarea por cumplida sin las pruebas de la parte 4.

#### 4. Ejemplos concretos

**EJ-N4.18 (E: la demo de Lab-Documentos en `19fa5b9`, sin corrida; traslado al panel, con `SALIDA.md`).**
- **Qué demuestra.** Una página Interactive Server que importa un módulo propio en el primer render, lo usa para leer, guardar y borrar un dato en `localStorage` y lo libera en `DisposeAsync`, aun con el circuito cerrado. Y la falla provocada: el import en `OnInitializedAsync` rompe el prerenderizado.
- **Precondiciones.** El SDK 10.0.403 (o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`), con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías; red para el primer restore. Ni base ni navegador. Se construye sobre el esqueleto del panel de la cadena de código (EJ-N1.11, [U-N1.2](#u-n1-2)<!-- etapa 6 -->): `Tramos.Panel`, que referencia sólo `Tramos.Contracts`.
- **Resultado esperado.** El de la corrida del 2026-12-09: build con 0 avisos y 0 errores; 4 pruebas en verde; la página `/ultimo-tramo` responde 200 con «Cargando…»; el módulo se sirve con sus tres `export`; con la falla provocada, 500.
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.18-Modulo-JS-Aislado/` del repositorio de guías, con `README.md` y `SALIDA.md`; revisión `aa7a889`.
- **De dónde sale la forma.** De una página existente del repositorio público Lab-Documentos, revisión `19fa5b9`: `Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor`, la demo de subida reanudable de archivos. Tiene `@rendermode InteractiveServer` (L2), el campo `IJSObjectReference? modulo` (L59), el import de `./js/tus-cliente.js` en el primer render (L76) y la liberación en `DisposeAsync`, que atrapa `JSDisconnectedException` (L199-L208). No se volvió a correr: se cita por su revisión, y EJ-N4.18 la traslada al panel del caso.
- **Datos.** Los códigos `RN99990040` (el tramo de la historia HC-2 de [`Caso-De-Estudio.md`](../../01-Marco-De-Referencia/Caso-De-Estudio.md)) y `RN99990020` (sólo en las pruebas; el tramo de ejemplo del bacheo, §4.4) son ILUSTRATIVOS.

Los dos archivos que se escriben a mano. El módulo:

```javascript
// src/EJ-N4.18.Tramos.Panel/wwwroot/js/ultimo-tramo.js
// Módulo JavaScript aislado: lo importa la página UltimoTramo.razor.
// Sus funciones no quedan en window: las usa quien importa el módulo, con la referencia que devuelve el import.
// Guarda en el navegador (localStorage) el último tramo que la persona consultó; el dato no viaja al servidor.

export function leer(clave) {
  return localStorage.getItem(clave); // null si todavía no se guardó nada
}

export function guardar(clave, codigo) {
  localStorage.setItem(clave, codigo);
}

export function olvidar(clave) {
  localStorage.removeItem(clave);
}
```

La página:

```razor
@* src/EJ-N4.18.Tramos.Panel/Components/Pages/UltimoTramo.razor *@
@page "/ultimo-tramo"
@rendermode InteractiveServer
@implements IAsyncDisposable
@inject IJSRuntime JS

<PageTitle>Último tramo consultado</PageTitle>

<h1>Último tramo consultado</h1>
<p>El panel recuerda, en este navegador, el último tramo que consultaste. El dato no viaja al servidor.</p>

<p id="recordado">@Recordado</p>

<label>Código del tramo <input id="codigo" @bind="codigo" /></label>
<button id="recordar" @onclick="RecordarAsync" disabled="@(modulo is null)">Recordar</button>
<button id="olvidar" @onclick="OlvidarAsync" disabled="@(modulo is null)">Olvidar</button>

@code {
    private const string Clave = "tramos.ultimo";

    // La referencia al módulo JS. La da el import y la libera DisposeAsync.
    private IJSObjectReference? modulo;
    private string? ultimo;
    private string codigo = "";

    private string Recordado =>
        modulo is null ? "Cargando…"
        : ultimo is null ? "Todavía no recordás ningún tramo."
        : $"El último que consultaste: {ultimo}.";

    protected override async Task OnAfterRenderAsync(bool primeraVez)
    {
        if (!primeraVez) return;
        // Recién acá hay navegador: en el prerender, la página se arma en el servidor y no hay JavaScript.
        modulo = await JS.InvokeAsync<IJSObjectReference>("import", "./js/ultimo-tramo.js");
        ultimo = await modulo.InvokeAsync<string?>("leer", Clave);
        StateHasChanged();
    }

    private async Task RecordarAsync()
    {
        if (modulo is null || string.IsNullOrWhiteSpace(codigo)) return;
        var limpio = codigo.Trim();
        await modulo.InvokeVoidAsync("guardar", Clave, limpio);
        ultimo = limpio;
        codigo = "";
    }

    private async Task OlvidarAsync()
    {
        if (modulo is null) return;
        await modulo.InvokeVoidAsync("olvidar", Clave);
        ultimo = null;
    }

    // Blazor la llama cuando la página se descarta: al navegar a otra o al cerrarse el circuito.
    public async ValueTask DisposeAsync()
    {
        if (modulo is null) return;
        try
        {
            await modulo.DisposeAsync();
        }
        catch (JSDisconnectedException)
        {
            // El circuito ya se cerró (por ejemplo, se cerró la pestaña): del otro lado no queda
            // navegador, así que no hay nada que liberar allá.
        }
    }
}
```

Tres detalles que el novato suele pasar por alto. Los botones arrancan deshabilitados (`disabled="@(modulo is null)"`), porque hasta el import no hay con qué guardar. `StateHasChanged()` vuelve a pintar la página cuando llega el dato, porque `OnAfterRenderAsync` corre después de pintar. Y la página no usa el sistema de diseño V2: el ejemplo aísla la interop, y la hoja del panel llega con el cascarón de [U-N4.9](#u-n4-9). La página se enlaza desde `Home.razor` con una línea:

```razor
<p><a href="ultimo-tramo">Último tramo consultado</a>: la página que usa un módulo JavaScript aislado.</p>
```

**Cómo se corre.** Desde la raíz del repositorio de guías se abre el contenedor del SDK y, adentro, se compila; las pruebas y el panel corren después con `--no-build` (`SALIDA.md`, «Qué se corrió» y paso 1; las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.18-Modulo-JS-Aislado \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
# dentro del contenedor:
dotnet build EJ-N4.18-Modulo-JS-Aislado.slnx
```

**Las pruebas.** Cuatro pruebas de bUnit (2.15.2), una biblioteca que pinta componentes Razor en memoria, sin navegador ni circuito; se enseña en la guía 2 ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->). En lugar del `IJSRuntime` real va un doble de prueba ([T-N5.2.2](#t-n5-2-2)), `NavegadorDePrueba`, que guarda cada llamada en orden y usa un diccionario como `localStorage`. Están en `tests/EJ-N4.18.Tramos.Panel.Tests/` de la carpeta del ejemplo. Prueban el lado C# de la interop: no ejecutan el archivo `.js`. Las líneas `JS ←` son las anotaciones del doble:

```text
$ dotnet test EJ-N4.18-Modulo-JS-Aislado.slnx --no-build --logger "console;verbosity=detailed"
  Passed Al_descartar_la_pagina_libera_el_modulo [207 ms]
   JS ← import(./js/ultimo-tramo.js)
   JS ← modulo.leer(tramos.ultimo)
   JS ← modulo.dispose
  Passed Con_el_circuito_cerrado_liberar_no_rompe_la_pagina [8 ms]
   JS ← import(./js/ultimo-tramo.js)
   JS ← modulo.leer(tramos.ultimo)
   JS ← modulo.dispose → JSDisconnectedException
  Passed Importa_el_modulo_despues_del_primer_render_una_sola_vez [44 ms]
   JS ← import(./js/ultimo-tramo.js)
   JS ← modulo.leer(tramos.ultimo)
  Passed Recordar_le_pide_al_modulo_que_guarde_el_codigo [9 ms]
   JS ← import(./js/ultimo-tramo.js)
   JS ← modulo.leer(tramos.ultimo)
   JS ← modulo.guardar(tramos.ultimo, RN99990040)
Test Run Successful.
Total tests: 4
     Passed: 4
```

(Extracto de `SALIDA.md`, paso 2, sin las líneas en blanco ni los encabezados de cada prueba.) `Importa_el_modulo_despues_del_primer_render_una_sola_vez` vuelve a pintar la página y el import no se repite; `Con_el_circuito_cerrado_liberar_no_rompe_la_pagina` simula el circuito cerrado: el doble lanza `JSDisconnectedException` al liberar y la excepción no sale de `DisposeAsync`.

**La página prerenderizada.** Con el panel levantado (`dotnet run --project src/EJ-N4.18.Tramos.Panel --launch-profile http`), `curl`, que no ejecuta JavaScript, ve la página tal como sale del prerenderizado (extracto de `SALIDA.md`, paso 3):

```text
$ curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5256/ultimo-tramo
200
$ curl -s http://localhost:5256/ultimo-tramo
…
    "./js/ultimo-tramo.js": "./js/ultimo-tramo.vqetzeaf1n.js"
…
<p id="recordado">Cargando&#x2026;</p>
…
<button id="recordar" disabled>Recordar</button>
<button id="olvidar" disabled>Olvidar</button>
…
$ curl -s http://localhost:5256/js/ultimo-tramo.js | grep "^export"
export function leer(clave) {
export function guardar(clave, codigo) {
export function olvidar(clave) {
```

El import todavía no ocurrió: «Cargando…» y los botones deshabilitados lo muestran. El nombre del módulo sí aparece una vez en el HTML, en el mapa de importación (`<script type="importmap">`). Lo escribe el componente `<ImportMap />` de `Components/App.razor`, con los archivos que publica `app.MapStaticAssets()` en `Program.cs`, y traduce el nombre `./js/ultimo-tramo.js` al archivo con huella, `./js/ultimo-tramo.vqetzeaf1n.js`: el mismo nombre con una marca agregada antes de la extensión. Ningún `<script>` lo carga.

**La falla provocada.** Se agrega el import en `OnInitializedAsync`:

```csharp
protected override async Task OnInitializedAsync()
{
    modulo = await JS.InvokeAsync<IJSObjectReference>("import", "./js/ultimo-tramo.js");
}
```

Las órdenes, dentro del contenedor (`SALIDA.md`, paso 4): se guarda una copia antes de editar, se compila, se levanta el panel y, al terminar, se lo para y se deshace el cambio:

```bash
cp src/EJ-N4.18.Tramos.Panel/Components/Pages/UltimoTramo.razor /tmp/UltimoTramo.razor.orig   # y se edita el archivo
dotnet build src/EJ-N4.18.Tramos.Panel -v q -nologo
dotnet run --project src/EJ-N4.18.Tramos.Panel --no-build --launch-profile http &
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5256/ultimo-tramo
kill %1
cp /tmp/UltimoTramo.razor.orig src/EJ-N4.18.Tramos.Panel/Components/Pages/UltimoTramo.razor
dotnet build src/EJ-N4.18.Tramos.Panel -v q -nologo
```

Compila sin errores, y el pedido de la página da 500 (extracto de `SALIDA.md`, paso 4):

```text
$ curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5256/ultimo-tramo
500
fail: Microsoft.AspNetCore.Diagnostics.DeveloperExceptionPageMiddleware[1]
      An unhandled exception has occurred while executing the request.
      System.InvalidOperationException: JavaScript interop calls cannot be issued at this time. This is because the component is being statically rendered. When prerendering is enabled, JavaScript interop calls can only be performed during the OnAfterRenderAsync lifecycle method.
         …
         at Tramos.Panel.Components.Pages.UltimoTramo.OnInitializedAsync() in …/UltimoTramo.razor:line 32
```

El mensaje dice qué pasó (la página se está armando sin navegador) y dónde se arregla (`OnAfterRenderAsync`); la línea 32 es la del import. La salida completa, con las órdenes y el `docker run`, está en `SALIDA.md`, pasos 1 a 4.

**En un navegador.** El recorrido del `README.md` corrió en Chromium 151, manejado con Playwright 1.62.1 (imagen `mcr.microsoft.com/playwright:v1.62.1-noble`): abrir `/ultimo-tramo`, escribir `RN99990040`, tocar «Recordar» y recargar. Los pedidos son los que muestra la pestaña «Red» de las herramientas del navegador (F12), y `localStorage` es lo que muestra «Almacenamiento» (extracto de `SALIDA.md`, paso 5):

```text
Pedidos de la primera carga, en orden (ms desde el goto):
      2 ms  GET /ultimo-tramo
     …
     81 ms  POST /_blazor/negotiate
     90 ms  WebSocket /_blazor
    187 ms  GET /js/ultimo-tramo.vqetzeaf1n.js
#recordado antes: «Todavía no recordás ningún tramo.»
localStorage['tramos.ultimo'] = "RN99990040"
#recordado después de «Recordar»: «El último que consultaste: RN99990040.»
Después de recargar: #recordado = «El último que consultaste: RN99990040.»; localStorage = "RN99990040"
```

El módulo se pide después de abrirse el circuito (`WebSocket /_blazor`), con la huella del mapa de importación; la clave queda en el navegador y sobrevive a la recarga.

#### 5. Preguntas guía

- ¿Qué funciones exporta tu módulo, y cuál de ellas tendría que poder llamar otra página? Si la respuesta es «ninguna», ¿por qué el módulo es de esa página y no de la aplicación?
  *Pista:* el primer bloque de [T-N4.6.1, parte 2](#t-n4-6-1), donde dice qué no es el aislamiento, y el módulo de EJ-N4.18 en la parte 4.
- Te pasan una página que llama `JS.InvokeVoidAsync("guardarTramo", codigo)` (ILUSTRATIVO) y un `<script>` en `App.razor` que define `window.guardarTramo`: ¿qué cambiás, y qué prueba muestra que el cambio funciona?
  *Pista:* el «Qué no es» del primer bloque de [T-N4.6.1, parte 2](#t-n4-6-1), el par malo y bueno de la parte 6 y las pruebas de la parte 4.
- ¿Por qué la misma línea de import anda en `OnAfterRenderAsync` y da 500 en `OnInitializedAsync`, y qué te dice la página cuando todavía no importó nada?
  *Pista:* el segundo bloque de [T-N4.6.1, parte 2](#t-n4-6-1) y, en la parte 4, «La página prerenderizada» y «La falla provocada».
- ¿Quién libera la referencia al módulo cuando la persona navega a otra página, y qué pasa si en vez de navegar cerró la pestaña?
  *Pista:* el tercer bloque de [T-N4.6.1, parte 2](#t-n4-6-1) y la prueba del circuito cerrado en la parte 4.
- ¿Cuándo no aplica? Cuando C# alcanza: mostrar datos, reaccionar a un clic o validar un formulario no necesitan JavaScript, porque Blazor ya lo hace. Tampoco cuando el JavaScript viene de otro proyecto, con dependencias y su propia construcción, como el mapa: eso es [U-N4.10](#u-n4-10). Y en una app sin circuito (Blazor WebAssembly) la liberación no puede encontrar el circuito cerrado: allí la fuente no atrapa `JSDisconnectedException` (`MS-JS`).
  *Pista:* el «Qué no es» del primer bloque y el tercer bloque de [T-N4.6.1, parte 2](#t-n4-6-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `window.guardarTramo = …` en un `<script>` de `App.razor`, y `JS.InvokeVoidAsync("guardarTramo", …)` | `export function guardar(…)` en un módulo, y `modulo.InvokeVoidAsync("guardar", …)` sobre la referencia del import |
| El import en `OnInitializedAsync` «porque es donde se cargan los datos» | El import en `OnAfterRenderAsync`, sólo con `primeraVez` en `true` |
| La página no implementa `IAsyncDisposable`, o libera con un `catch (Exception)` que se traga todo | `DisposeAsync` libera la referencia y atrapa sólo `JSDisconnectedException` |
| «Anda en mi navegador» | Las pruebas muestran el import una sola vez, la liberación y el circuito cerrado, y la falla provocada da 500 |

**Antipatrones.** Funciones globales en `window` para cada cosa que la página necesita; importar el módulo en cada render; habilitar los botones antes de tener la referencia; tocar desde JavaScript los elementos que dibuja Blazor; esconder con un `catch` general cualquier error de JavaScript; agregar un `<script>` para el módulo, cuando el `import` ya lo carga: «Don't place a `<script>` tag for the script after the Blazor script because the module is loaded and cached automatically when the dynamic `import()` is invoked» (`MS-JS`).

**Puntos clave.**
- El módulo exporta funciones y la página las alcanza sólo por su referencia: nada queda en `window`.
- Se importa después del primer render: en el prerenderizado no hay navegador.
- La página que importa libera la referencia en `DisposeAsync` y atrapa `JSDisconnectedException`, para que no salga de `DisposeAsync` ni deje un error en el registro.
- Las pruebas del lado C# no corren el `.js`: el navegador real es otra verificación.

#### 7. Anexo

Plantilla comentada de una página que usa un módulo propio:

```razor
@page "/<ruta>"
@rendermode InteractiveServer
@implements IAsyncDisposable            @* ¿Quién libera la referencia? La misma página. *@
@inject IJSRuntime JS

@code {
    private IJSObjectReference? modulo;  // ¿Qué hace la página mientras esto es null?

    protected override async Task OnAfterRenderAsync(bool primeraVez)
    {
        if (!primeraVez) return;         // ¿Se importa una sola vez?
        modulo = await JS.InvokeAsync<IJSObjectReference>("import", "./js/<archivo>.js");
    }

    public async ValueTask DisposeAsync()
    {
        if (modulo is null) return;
        try { await modulo.DisposeAsync(); }
        catch (JSDisconnectedException) { }  // ¿Qué pasa si el circuito ya se cerró?
    }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Ruta del import | ¿Dónde está el archivo bajo `wwwroot`, con el `./` adelante? Si viene de una biblioteca Razor, `./_content/{PACKAGE ID}/…` (`MS-JS`) |
| Funciones exportadas | ¿Qué necesita la página del navegador, y nada más? |
| Momento del import | ¿Hay navegador en ese momento? |
| Estado mientras no hay referencia | ¿Qué ve la persona y qué no puede tocar todavía? |
| Liberación | ¿Quién la llama y qué excepción se espera? |

**Lista de verificación.**
- [ ] Ninguna función del módulo queda en `window`; la página no llama a ninguna función global.
- [ ] El import está en `OnAfterRenderAsync`, guardado con `primeraVez`, y una prueba muestra que no se repite.
- [ ] La página implementa `IAsyncDisposable`, libera la referencia y atrapa sólo `JSDisconnectedException`; hay una prueba con el circuito cerrado.
- [ ] Con el import movido a `OnInitializedAsync`, la página da 500 en el prerenderizado (la falla provocada).
- [ ] El recorrido en el navegador (Red, Almacenamiento, recarga) está capturado o declarado SIN VERIFICAR.

**Fuentes.**
- Microsoft Learn, *Call JavaScript functions from .NET methods in ASP.NET Core Blazor* (`MS-JS`), https://learn.microsoft.com/en-us/aspnet/core/blazor/javascript-interoperability/call-javascript-from-dotnet?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): secciones «Invoke JS functions», «Prerendering» y «JavaScript isolation in JavaScript modules».
- react.dev, *useEffect*, https://react.dev/reference/react/useEffect (consultada el 2026-12-09).
- MDN Web Docs, *JavaScript modules*, https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules (consultada el 2026-12-09).
- Lab-Documentos (repositorio público), https://github.com/hdcm-dev/Lab-Documentos (consultado el 2026-12-09), `Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor`, revisión `19fa5b9` (L2, L59, L76, L199-L208).
- `Ejemplos/01-Clean/EJ-N4.18-Modulo-JS-Aislado/SALIDA.md` del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).
- bUnit 2.15.2, https://www.nuget.org/packages/bunit (consultada el 2026-12-08).
