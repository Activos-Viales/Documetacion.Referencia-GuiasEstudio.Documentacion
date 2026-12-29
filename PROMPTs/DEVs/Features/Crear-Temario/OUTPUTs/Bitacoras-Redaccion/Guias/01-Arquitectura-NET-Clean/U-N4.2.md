<a id="u-n4-2"></a>
## U-N4.2 Flujo e inventario de estados

Marca PPS: esencial<!-- etapa 6: ART:L844 -->

**Qué es.** El panel ya tiene su cascarón ([U-N4.9](#u-n4-9)) y sabe mostrar tramos ([U-N4.1](#u-n4-1)); ahora la persona de carga tiene que poder dar de alta uno. Antes de escribir la pantalla hay que saber qué le puede pasar a esa persona: que la API diga que sí, que rechace un dato, que no responda, que diga que no tiene permiso. Esta unidad enseña a escribir eso como un **flujo de usuario** en un diagrama, a declarar los **estados** por los que pasa la pantalla y a redactar el **mensaje de error** que lee la persona en cada rama. Cómo se carga y se corrige un dato con un formulario, y dónde vive la regla que lo rechaza, es de [U-N4.3](#u-n4-3); aquí el formulario se usa sin enseñarlo.

**Para quién.** El practicante (perfiles A, B y C) que arma el panel del caso, para el alta del tramo (E1) y, con la misma forma, la del bacheo (E2), cuando un dato llega incompleto o fuera del diccionario (C5). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Escribir en mermaid el flujo `FLU-ALTA-TRAMO` del alta de un tramo, con una rama por cada respuesta de la API, su tabla de estados y el texto de cada error, y una pantalla que los cumple rama por rama. Se comprueba con el punto 1 de la definición de terminado del Plan de Trabajo de la PPS, «criterios de aceptación demostrados ante un compañero»<!-- etapa 6: PA:L239; la fila de la unidad pide «DoD 1», ART:L844 -->: un compañero toma la historia HC-2 de `Caso-De-Estudio.md`, recorre cada criterio en el flujo y encuentra la prueba que lo cubre. Y el flujo tiene al menos una rama de error por cada regla del alta que decide el centro (criterio de evaluación del núcleo N4).

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): una página con ruta, el circuito y qué pasa cuando se corta.
- [U-N4.9](#u-n4-9) (guía 1, el cascarón del panel): el ejemplo de este capítulo es una copia del cascarón con el alta sumada.
- [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 --> (guía 1, «Validación, códigos y ProblemDetails»): qué quieren decir 201, 400 y 422, y el cuerpo de error estándar.
- La historia HC-2 y sus criterios «dado, cuando, entonces»: se dan hechos en `Caso-De-Estudio.md`; se aprenden en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.
- Leer una prueba con bUnit: se da hecho en las pruebas del ejemplo; se aprende en la guía 2, [T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->.
- Correr un contenedor: [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno).

**Ejemplo base: EJ-N4.10 (AC), el flujo del alta de un tramo.** Lo usan las tres secciones; cada una muestra la parte que le toca.
- **Qué demuestra.** El alta de un tramo desde el panel con todas sus ramas: el flujo y la tabla de estados en `FLU-ALTA-TRAMO.md`, la pantalla `/tramos/nuevo` que pasa a un estado según lo que responde la API (201, 400, 422, 401 o 403, 5xx, o nada), y un mensaje por rama que dice qué pasó y qué hacer.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; para las pruebas con base y con la API, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, leído con `docker image inspect` el 2026-12-09). Es la solución completa: una copia de EJ-N4.19, el cascarón, que parte de EJ-N3.16, el último paso de la cadena de la guía 1, con el prefijo cambiado y el alta sumada. Esta cadena va sin identidad: la identidad vive en EJ-N3.9 a EJ-N3.15 ([U-N3.3](#u-n3-3) a [U-N3.6](#u-n3-6)) y llega al panel en [U-N4.5](#u-n4-5). Las pruebas usan NUnit 4.3.2 y bUnit 2.15.2, las versiones que fija `Directory.Packages.props` en la raíz del repositorio de guías (puestas el 2026-12-08, con las pruebas de la guía 2).
- **Resultado esperado.** 180 pruebas en verde con base y con la API (58 del panel); 15 de ellas recorren el flujo sin API, una por rama, y 7 lo recorren contra la API por loopback. Las 15 se corren con el SDK, desde la carpeta del ejemplo, sin base ni API: `dotnet test tests/EJ-N4.10.Tramos.Panel.Tests/EJ-N4.10.Tramos.Panel.Tests.csproj --filter "FullyQualifiedName~FlujoDelAlta" --logger "console;verbosity=detailed"` (`SALIDA.md`, paso 4, sin `--no-build` y sin el filtro de la salida). Dos fallas provocadas fallan como corresponde (partes 4 de [T-N4.2.2](#t-n4-2-2) y [T-N4.2.3](#t-n4-2-3)).
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/` del repositorio de guías, con `README.md`, `FLU-ALTA-TRAMO.md` y `SALIDA.md` (corrida del 2026-12-09); revisión `aa7a889`.
- **Lo que no se comprobó** (SIN VERIFICAR): la pantalla en un navegador (el foco, el anuncio del aviso por un lector de pantalla, el tema oscuro); las pruebas miran el HTML que manda el servidor y el que dibuja bUnit. Tampoco se dibujó el mermaid con un intérprete.
- **Los datos** (el tramo `RN99990040`, la ruta `RN9999`) son los del conjunto de ejemplo del caso: ILUSTRATIVO.

**Temas.** [T-N4.2.1 Flujo de usuario](#t-n4-2-1) · [T-N4.2.2 Inventario de estados](#t-n4-2-2) · [T-N4.2.3 Microcopy de error](#t-n4-2-3)

<a id="t-n4-2-1"></a>
### T-N4.2.1 Flujo de usuario

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2 · C5 · Ejemplos: EJ-N4.9 (E\*: medido el 2026-12-09 en `19fa5b9` de Lab-Documentos); EJ-N4.10 (AC, ver la [apertura](#u-n4-2); aquí, el flujo y las ramas en código)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir, antes de la pantalla, qué pasos, decisiones y errores atraviesa la persona de carga para dar de alta un tramo, como un diagrama de texto que se versiona junto al código; y a llevar cada rama del diagrama a una línea de código y a una prueba.

**Qué se necesita.** La historia HC-2 de `Caso-De-Estudio.md` y los códigos de [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->.

Una pantalla de alta parece simple: un formulario y un botón. Lo que no se ve en un dibujo de la pantalla es lo que pasa después de apretar Guardar: la API puede guardar, rechazar un dato, decir que la persona no tiene permiso o no contestar. Cada una de esas respuestas es una rama, y cada rama es trabajo: un estado de la pantalla, un mensaje, una prueba. El flujo de usuario las escribe todas antes de programar, en un diagrama mermaid, para que la pantalla, las pruebas y quien revisa partan del mismo papel. Esta sección escribe el flujo del alta de un tramo con el patrón de un flujo que ya existe, el `FLU-03` de la guía de UX de Lab-Documentos, y muestra el código del panel que traduce cada respuesta en una rama.

#### 2. Definición

Dos términos de apoyo. **Mermaid** es una forma de escribir diagramas como texto: un bloque `mermaid` dentro de un archivo Markdown, que un visor dibuja como cajas y flechas; como es texto, se compara línea por línea en un pull request. **Rama** es cada camino que sale de una decisión del diagrama (un rombo): «Sí», «No», «422»…

**¿Qué pasos, decisiones y errores atraviesa la persona de carga para dar de alta un tramo?**

**Respuesta: el flujo de usuario, un diagrama con un identificador `FLU-` que va del primer paso al objetivo y trae cada rama de error; se escribe como texto, junto al código, para que otro lo pueda probar.**

La guía de UX de Lab-Documentos (en adelante, `DOC-UX`) lo define así: «la secuencia de pasos, decisiones y estados que atraviesa una persona para alcanzar un objetivo, incluidas las ramas de error, de abandono y de reanudación» (`DOC-UX`<!-- etapa 6: DOC-UX:L38 -->), y pide escribirlo como texto: «Es texto versionable —Mermaid— y por lo tanto diffeable, revisable en pull request y consumible por un agente. Cada flujo recibe un identificador estable con prefijo `FLU-`» (`DOC-UX`<!-- etapa 6: DOC-UX:L87 -->). Resuelve especificar **qué pasa**, no sólo qué pantallas hay: cada rama del diagrama es un caso de prueba. **Qué no es:**
- **El catálogo de pantallas.** La guía de UX lo llama antipatrón: «Responde qué existe y no responde qué pasa, que es la única pregunta que la implementación necesita» (`DOC-UX`<!-- etapa 6: DOC-UX:L403 -->). Una lista de pantallas del panel no dice qué ve la persona cuando la ruta no existe.
- **El camino feliz único.** «El flujo llega de la primera pantalla a la confirmación sin ninguna rama. Es el antipatrón más caro porque no se ve» (`DOC-UX`<!-- etapa 6: DOC-UX:L405 -->). Un flujo del alta que sólo dibuja «carga → guarda → listo» deja sin escribir seis de las siete respuestas que puede dar la API (las enumera la pregunta que sigue).
- **La historia.** HC-2 dice qué quiere la persona y con qué criterios se acepta; el flujo dice por qué pasos y estados la lleva la pantalla para cumplirlos. Una historia sirve a la pantalla y a la API; el flujo es de la pantalla.

**¿De dónde sale cada rama del flujo del alta?**

**Respuesta: de cada respuesta distinta que puede dar la API al pedido del alta, agrupada por lo que la persona puede hacer después.**

El panel no decide las reglas del tramo: las decide el centro, detrás de `POST /api/tramos`, y el panel sólo ve el código de la respuesta ([T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->). Por eso las ramas del flujo se leen de la API, no se inventan: 201 (guardado), 400 (al pedido le falta un dato), 422 (el dato rompe una regla del alta), 401 o 403 (sin permiso), 502, 503 o 504 (el servicio no está), cualquier otro código (un error que el flujo no prevé) y ninguna respuesta. Lo que agrupa dos códigos en una rama es que la persona hace lo mismo después: con un 400 o un 422 corrige un dato y vuelve a guardar. **Qué no es:** una rama por mensaje. Las ocho reglas que dan 422 son una sola rama del flujo, porque llevan al mismo estado; lo que cambia es el texto y el campo, que van en una tabla aparte (parte 4).

El artefacto que deja la sección, el flujo con sus ramas, es el que usa la siguiente: cada caja del flujo dice un estado de la pantalla, y [T-N4.2.2](#t-n4-2-2) los junta en el inventario.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El flujo `FLU-ALTA-TRAMO` del alta del tramo (HC-2), con una rama por respuesta de la API | C4: la superficie que falta es un 400 de la forma del pedido, no una regla. C5: el código vacío, que sólo puede llegar desde QGIS en un tramo incompleto, en el alta desde el panel es una rama de 422 («El código de tramo es obligatorio.») |
| E2 | El alta del bacheo pide el mismo flujo, con el valor de catálogo que no existe como rama de rechazo (criterio de esta guía); su ejemplo, EJ-N4.11, es de [U-N4.3](#u-n4-3) | C5: igual que en E1 |
| E7 | Las ramas del flujo son tareas: cada una pide un estado, un texto y una prueba, y así se estima la historia | — |
| E3 a E6 · No aplica | E3 se trabaja desde QGIS, sin el panel; E4 no cambia el flujo; E5 es la captura sin conexión, de [U-N4.8](#u-n4-8); E6 queda fuera del compromiso | — |

**En C1, B frente a C.** Con B, el practicante parte de cada criterio «dado, cuando, entonces» de HC-2 y dibuja la rama que lo cumple. Con C, el flujo es la entrada del agente: la guía de UX lo dice con su propio ejemplo, «el mismo agente que recibe `FLU-03` con sus nueve estados y sus cuatro ramas de error genera los nueve estados» (`DOC-UX`<!-- etapa 6: DOC-UX:L363 -->). En los dos, la arquitectura y el resultado son los mismos.

#### 4. Ejemplos concretos

**EJ-N4.9 (E\*), el patrón: `FLU-03`, el alta de una reserva.** Demuestra cómo se escribe un flujo con sus ramas de error, en otro dominio (la reserva de salas): se copia el patrón, no el contenido. Precondiciones: ninguna, es un documento. Resultado esperado: el fragmento en la revisión fijada, medido con `sed`, `grep` y `sort`. Dónde: Lab-Documentos (repositorio público), `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md`, líneas 197 a 232, en la revisión `19fa5b9`; la medición, en `Ejemplos/01-Clean/EJ-N4.9-FLU-03-Alta-De-Reserva/SALIDA.md` (2026-12-09).

Lo que midió la corrida: el diagrama tiene 27 transiciones, 6 decisiones (capacidad, permiso, circuito activo, «¿Se creó?», validación del servidor, sala libre) y 12 ramas rotuladas, un «Sí» y un «No» por decisión; la del conflicto dice «No · HTTP 409». Dos cosas del patrón se copian: **cada caja dice el estado en que queda la pantalla** («Pantalla de alta<br/>estado: vacío»), y **cada error vuelve a un paso anterior sin perder lo cargado** («se conservan asistentes cargados»). Y una tercera, el párrafo que sigue al diagrama: «Lo que el diagrama fija y un mockup no puede fijar: (…) Esas cuatro afirmaciones generan cuatro casos de prueba» (`DOC-UX`<!-- etapa 6: DOC-UX:L232 -->).

**EJ-N4.10 (AC, ver la [apertura](#u-n4-2)): el flujo del alta de un tramo.** De él, aquí se usan el flujo y el código que traduce cada respuesta en una rama. El flujo es un archivo Markdown que se escribe a mano, `FLU-ALTA-TRAMO.md`; esta es su primera mitad, completa (la tabla de estados, la segunda, está en la parte 4 de [T-N4.2.2](#t-n4-2-2)):

````markdown
# FLU-ALTA-TRAMO · El alta de un tramo desde el panel, con sus ramas de error

**Historia:** HC-2 del caso de estudio («Dar de alta un tramo con su superficie»). **Quién:** la persona de carga. **Objetivo:** que el tramo quede registrado y se pueda consultar. **Precondición:** el panel y la API de tramos corren; la ruta del tramo existe. **Datos de ejemplo** (ILUSTRATIVOS, los del caso): el tramo `RN99990040`, pavimentado, de 20 a 31,5 km, sobre la ruta `RN9999`.

**Dónde vive cada cosa.** La pantalla es `src/EJ-N4.10.Tramos.Panel/Components/Pages/AltaDeTramo.razor` (`/tramos/nuevo`); la traducción de cada respuesta HTTP a un estado, `Alta/ClienteDeTramos.cs`; los estados, `Alta/EstadoDelAlta.cs`; los textos, `Alta/TextosDelAlta.cs`. Las reglas no están en el panel: las deciden el caso de uso y el dominio, detrás de `POST /api/tramos`. Cada rama de este flujo tiene su prueba en `tests/EJ-N4.10.Tramos.Panel.Tests/Alta/` (sin API, `FlujoDelAltaTests`; contra la API, `AltaContraLaApiTests`), y su salida está en `SALIDA.md`.

## El flujo

```mermaid
flowchart TD
    Inicio(["La persona elige «Nuevo tramo» en Tramos"]) --> Form["Pantalla de alta<br/>estado: Vacio"]
    Form --> Datos["Carga código, superficie<br/>y las dos progresivas"]
    Datos --> Guardar["Elige Guardar<br/>estado: Enviando<br/>Guardar deshabilitado"]
    Guardar --> Resp{"¿Respondió la API?"}
    Resp -->|"No · sin conexión o 10 s"| Indisp["Estado Indisponible:<br/>aviso; lo cargado queda"]
    Indisp --> Guardar
    Resp -->|"Sí"| Codigo{"¿Qué respondió?"}
    Codigo -->|"201"| Leer["Lee el tramo en la<br/>ubicación del 201"]
    Leer --> Exito(["Estado Exito:<br/>«Tramo RN99990040 guardado.»<br/>y los datos que publicó la API"])
    Codigo -->|"400 · falta un dato"| Forma["Estado ErrorDeEntrada:<br/>texto del panel en el campo"]
    Codigo -->|"422 · rompe una regla"| Regla["Estado ErrorDeEntrada:<br/>texto de la regla en su campo"]
    Forma --> Corrige["Corrige el campo marcado<br/>(su mensaje se va)"]
    Regla --> Corrige
    Corrige --> Guardar
    Codigo -->|"401 · 403"| Permiso["Estado SinPermiso:<br/>dice quién lo da"]
    Codigo -->|"502 · 503 · 504"| Indisp
    Codigo -->|"otro, por ejemplo 500"| Inesp["Estado ErrorInesperado:<br/>avisar a quien administra"]
    Exito --> Otro{"¿Carga otro?"}
    Otro -->|"Sí"| Form
    Otro -->|"No"| Lista(["Ver los tramos"])
```

**Las ramas del 422**, una por regla del alta, con el campo que nombra la API (`errors`) y el texto que la persona lee al lado de ese campo (medidos contra la API: los cuerpos, en `SALIDA.md`, paso 7; la pantalla, paso 9):

| Regla (quién la decide) | Campo | Texto |
| --- | --- | --- |
| El código repetido (caso de uso) | Código | «Ya existe un tramo con el código RN99990040.» |
| La ruta que no existe (caso de uso) | Código | «La ruta RN1234 no existe.» |
| El formato del código (dominio) | Código | «El código de tramo «RX12» no tiene el formato esperado: RN, RH o RI, cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).» |
| El código vacío (caso de uso) | Código | «El código de tramo es obligatorio.» |
| El destino igual o menor que el origen (dominio) | Progresiva de destino | «La progresiva de destino tiene que ser mayor que la de origen.» |
| La progresiva negativa (dominio) | Progresiva de origen | «La progresiva de origen no puede ser negativa.» |
| Más de 999999.999 km (dominio) | La progresiva que la pasa | «La progresiva de origen no puede pasar de 999999.999 km.» |
| Más de tres decimales (dominio) | La progresiva que los tiene | «La progresiva de destino admite hasta tres decimales: un metro.» |

El 400 es la forma del pedido: falta la superficie o una progresiva. La API lo dice en inglés («The Superficie field is required.»), y el panel pone su texto en el campo: «Elegí la superficie: pavimentada o no pavimentada.», «Escribí la progresiva de origen, en km.», «Escribí la progresiva de destino, en km.».
````

Cómo se lee contra HC-2: el primer criterio de la historia (el alta válida) es la rama 201; el segundo (el código repetido), el tercero (el formato), el cuarto (las progresivas) y el sexto (la ruta que no existe) son filas de la tabla del 422; el quinto (falta un dato o la superficie no está en el catálogo) es la rama 400, salvo el código que falta, que es una regla del alta y da 422 (la fila «El código vacío»; [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->). La rama sin permiso también tiene su criterio, en la matriz de permisos del caso: dar de alta un tramo responde 403 a quien sólo consulta y 401 a quien no se identificó (`Caso-De-Estudio.md`, la fila «Dar de alta un tramo», de HC-2 y HC-7). Todos los criterios tienen su rama, y sólo dos ramas quedan sin criterio, porque no dependen de los datos ni de quién carga: indisponible e inesperado.

Las ramas pasan al código en un solo lugar, la clase que le habla a la API. Es un `HttpClient` tipado: una clase que recibe un `HttpClient` ya configurado (la dirección de la API, el tiempo de espera) y expone un método por operación. Cada `case` del `switch` es una rama del flujo; la pantalla nunca mira un código HTTP. El archivo, completo (se escribe a mano):

```csharp
// src/EJ-N4.10.Tramos.Panel/Alta/ClienteDeTramos.cs
using System.Net;
using System.Net.Http.Json;
using System.Text.Json;
using Microsoft.AspNetCore.Http;
using Tramos.Contracts;

namespace Tramos.Panel.Alta;

/// <summary>
/// El panel le habla a la API por HTTP y sólo con el contrato (Panel → Contracts): manda un AltaDeTramoRequest y
/// recibe un TramoResponse o un ProblemDetails. Aquí, y sólo aquí, cada respuesta HTTP se traduce a un estado de la
/// pantalla. Las reglas del tramo no están aquí: las decide la API (el caso de uso y el dominio).
/// </summary>
public sealed class ClienteDeTramos(HttpClient http)
{
    public async Task<ResultadoDelAlta> DarDeAltaAsync(AltaDeTramoRequest pedido, CancellationToken ct = default)
    {
        HttpResponseMessage respuesta;
        try
        {
            respuesta = await http.PostAsJsonAsync("api/tramos", pedido, ct);
        }
        catch (HttpRequestException)
        {
            // Nadie escucha en la dirección de la API, o se cortó la conexión: no hubo respuesta.
            return new(EstadoDelAlta.Indisponible);
        }
        catch (TaskCanceledException) when (!ct.IsCancellationRequested)
        {
            // Pasó el tiempo de espera del HttpClient sin respuesta.
            return new(EstadoDelAlta.Indisponible);
        }

        using (respuesta)
        {
            var codigo = (int)respuesta.StatusCode;
            switch (respuesta.StatusCode)
            {
                case HttpStatusCode.Created:
                    // El acuse sale del resultado: la API dijo que sí. El tramo se vuelve a leer de la ubicación que dio.
                    return new(EstadoDelAlta.Exito, await LeerAsync(respuesta.Headers.Location, ct), CodigoHttp: codigo);

                case HttpStatusCode.BadRequest:
                case HttpStatusCode.UnprocessableEntity:
                    var problema = await LeerProblemaAsync(respuesta, ct);
                    return new(EstadoDelAlta.ErrorDeEntrada,
                        Errores: new Dictionary<string, string[]>(problema?.Errors ?? new Dictionary<string, string[]>()),
                        Detalle: problema?.Detail,
                        CodigoHttp: codigo);

                case HttpStatusCode.Unauthorized:
                case HttpStatusCode.Forbidden:
                    return new(EstadoDelAlta.SinPermiso, CodigoHttp: codigo);

                case HttpStatusCode.BadGateway:
                case HttpStatusCode.ServiceUnavailable:
                case HttpStatusCode.GatewayTimeout:
                    return new(EstadoDelAlta.Indisponible, CodigoHttp: codigo);

                default:
                    return new(EstadoDelAlta.ErrorInesperado, CodigoHttp: codigo);
            }
        }
    }

    private async Task<TramoResponse?> LeerAsync(Uri? ubicacion, CancellationToken ct)
    {
        if (ubicacion is null) return null;
        try
        {
            return await http.GetFromJsonAsync<TramoResponse>(ubicacion, ct);
        }
        catch (Exception e) when (e is HttpRequestException or JsonException or TaskCanceledException)
        {
            return null;
        }
    }

    private static async Task<HttpValidationProblemDetails?> LeerProblemaAsync(HttpResponseMessage respuesta, CancellationToken ct)
    {
        try
        {
            return await respuesta.Content.ReadFromJsonAsync<HttpValidationProblemDetails>(ct);
        }
        catch (Exception e) when (e is JsonException or NotSupportedException)
        {
            return null;
        }
    }
}
```

El cliente se registra en el arranque del panel, en la primera mitad de `Program.cs` ([T-N1.10.2](#t-n1-10-2)<!-- etapa 6 -->). Estas son las líneas que se suman a `Program.cs` del cascarón, más el `using Tramos.Panel.Alta;` de arriba:

```csharp
// src/EJ-N4.10.Tramos.Panel/Program.cs, después de AddRazorComponents().AddInteractiveServerComponents()
// El panel le habla a la API de tramos por HTTP, sólo con el contrato (Panel → Contracts). La dirección sale de la
// configuración, «Api:Tramos» (en appsettings.json, la de la API en esta máquina; se cambia con la variable de
// entorno Api__Tramos). Diez segundos sin respuesta cuentan como «el servicio no responde».
builder.Services.AddHttpClient<ClienteDeTramos>(cliente =>
{
    cliente.BaseAddress = new Uri(builder.Configuration["Api:Tramos"]
        ?? throw new InvalidOperationException("Falta la dirección de la API de tramos (Api:Tramos)."));
    cliente.Timeout = TimeSpan.FromSeconds(10);
});
```

Y en `appsettings.json` del panel, la clave nueva (al lado de `AllowedHosts`): `"Api": { "Tramos": "http://127.0.0.1:5071/" }`. En `Components/_Imports.razor` se suma `@using Tramos.Panel.Alta`, y en `ListaDeTramos.razor` el botón deshabilitado «Nuevo tramo» del cascarón pasa a ser un enlace al flujo: `<a class="btn btn--primario" href="tramos/nuevo">Nuevo tramo</a>`. El panel sigue nombrando sólo a `Contracts`: el paso 2 de la salida lo comprueba (`dotnet list … reference` da una sola referencia, `EJ-N4.10.Tramos.Contracts.csproj`).

Lo que midió la corrida (`SALIDA.md`, pasos 4 y 9): las 15 pruebas del flujo sin API pasan, una por rama (vacío, enviando, éxito, cuatro 422, el 400, corregir el campo, 403 y 401, sin respuesta, 503 y 500, cargar otro), y las 7 contra la API también (el alta válida y seis rechazos). Cada prueba imprime lo que ve la persona; por ejemplo, la rama del 503:

```text
después del 503:
  estado: Indisponible
  aviso (alerta alerta--aviso): No se pudo guardar: el servicio de tramos no responde. Lo que cargaste sigue en el formulario; probá guardar de nuevo en unos minutos.
  codigo = «RN99990040»
```

**Lo que este flujo no decide.** El `FLU-03` tiene una rama que este no: si el circuito se corta durante el envío, «ante reconexión se consulta el estado real antes de mostrar cualquier cosa, porque la reserva pudo haberse creado con el circuito ya caído» (`DOC-UX`<!-- etapa 6: DOC-UX:L232 -->). En el alta del tramo esa rama queda A CONSTRUIR: el ejemplo usa el aviso de reconexión de la plantilla, sin cambios, y no lo prueba (SIN VERIFICAR).

#### 5. Preguntas guía

- ¿Cada criterio de la historia tiene una rama en el flujo, y cada rama tiene su prueba? Recorré HC-2 criterio por criterio, como lo haría el compañero del punto 1 del terminado.
  *Pista:* [T-N4.2.1, parte 4](#t-n4-2-1), el párrafo «Cómo se lee contra HC-2», y las pruebas del flujo, una por rama, en [T-N4.2.2, parte 4](#t-n4-2-2).
- «¿Qué pasa si el usuario abandona el flujo a la mitad y vuelve mañana?» (`DOC-UX`<!-- etapa 6: DOC-UX:L382 -->). En el alta del tramo, ¿lo cargado se pierde? ¿Hace falta conservarlo?
  *Pista:* las cajas del flujo de la parte 4 dicen qué pasa con lo cargado mientras la página sigue abierta. Volver otro día no lo trata la guía: se decide con HC-2 en `Caso-De-Estudio.md`.
- «¿Puede `ACT-05` [en Lab-Documentos, la persona de QA, que escribe los casos de prueba] escribir un caso de prueba a partir de este documento sin preguntar nada?» (`DOC-UX`<!-- etapa 6: DOC-UX:L384 -->): ¿quien prueba sabe, sólo con el flujo, qué espera ver en cada rama?
  *Pista:* el párrafo de `FLU-03` sobre los casos de prueba (EJ-N4.9, parte 4) y la columna «Texto exacto» de la tabla de estados, en [T-N4.2.2, parte 4](#t-n4-2-2).
- «En Blazor Server, ¿está definido qué ve el usuario y qué conserva ante una caída del circuito?» (`DOC-UX`<!-- etapa 6: DOC-UX:L389 -->). En `FLU-ALTA-TRAMO`, todavía no: ¿qué rama falta?
  *Pista:* «Lo que este flujo no decide», al final de la parte 4, frente al `FLU-03` de EJ-N4.9.
- ¿Cuándo no aplica? En una pantalla que sólo muestra datos y no tiene ninguna decisión (una ficha de sólo lectura), el flujo tiene una sola rama y no aporta más que la lista de estados de [T-N4.2.2](#t-n4-2-2).
  *Pista:* la segunda pregunta de la parte 2: de dónde sale cada rama.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Carga → Guardar → Tramo guardado», sin rombos | Un rombo por cada pregunta que la pantalla no controla («¿Respondió la API?», «¿Qué respondió?») y una rama rotulada por respuesta |
| Una rama por mensaje de error (ocho cajas para ocho reglas) | Una rama por lo que la persona hace después (corregir, pedir permiso, esperar, avisar) y una tabla con los textos |
| Cajas sin estado («Error») | Cada caja dice en qué estado queda la pantalla («Estado ErrorDeEntrada: texto de la regla en su campo») |
| El flujo en una imagen dentro de un documento | El flujo en un bloque mermaid, en la carpeta del código, revisado en el mismo pull request |
| Las ramas inventadas | Las ramas leídas de la API y de los criterios de la historia, cada una con su prueba |

**Antipatrones.** El catálogo de pantallas y el camino feliz único (`DOC-UX`<!-- etapa 6: DOC-UX:L403 -->, `L405`, parte 2). El código HTTP que se filtra a la pantalla: si la página mira `422` o `500`, cada pantalla vuelve a decidir qué hacer con cada código; en EJ-N4.10 lo decide sólo `ClienteDeTramos`.

**Puntos clave.**
- El flujo escribe qué pasa, no qué pantallas hay.
- Las ramas salen de las respuestas de la API y de los criterios de la historia; se agrupan por lo que la persona hace después.
- Cada caja dice un estado y cada rama tiene una prueba.
- Una sola clase traduce respuestas HTTP en ramas; la pantalla no ve códigos.

#### 7. Anexo

Plantilla comentada del flujo de una pantalla de alta (el archivo `FLU-<NOMBRE>.md`, en la carpeta del ejemplo):

| Campo | Pregunta que lo completa |
| --- | --- |
| Título con `FLU-` | ¿Qué identificador estable tiene el flujo, y qué objetivo nombra? |
| Historia | ¿Qué historia del caso cumple? |
| Quién · Objetivo · Precondición | ¿Quién lo recorre, qué quiere lograr y qué tiene que ser cierto antes? |
| Datos de ejemplo | ¿Con qué datos inventados (ILUSTRATIVO) se recorre? |
| Dónde vive cada cosa | ¿En qué archivo está la pantalla, la traducción de respuestas, los estados, los textos y las pruebas? |
| El diagrama | ¿Qué decisiones no controla la pantalla, y qué rama sale de cada respuesta? ¿Qué estado dice cada caja? |
| Las ramas de error, con su campo y su texto | ¿Qué regla dispara cada rechazo, qué campo nombra y qué lee la persona? |
| Lo que el flujo no decide | ¿Qué rama queda A CONSTRUIR, y por qué? |

**Lista de verificación.**
- [ ] Cada criterio de la historia tiene una rama, y cada rama, una prueba que pasa.
- [ ] Cada rombo tiene todas sus salidas rotuladas.
- [ ] Cada caja que no es un paso de la persona dice un estado de la pantalla.
- [ ] Ningún error deja a la persona sin un paso siguiente (corregir, esperar, pedir, avisar).
- [ ] La pantalla no compara códigos HTTP: lo hace una sola clase.
- [ ] Lo que el flujo no decide está escrito, con su marca.

**Fuentes.**
- Lab-Documentos (repositorio público), https://github.com/hdcm-dev/Lab-Documentos, revisión `19fa5b9` (el archivo, en `82b2fe1`): la guía de UX (`DOC-UX`), `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md`, L38, L87, L197-L232, L363, L382, L384, L389, L403, L405; y el actor `ACT-05`, en `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/00-Marco-de-Referencia/Actores.md`, L32.
- `Caso-De-Estudio.md` del marco de referencia (repositorio de guías): HC-2 y la matriz de permisos (la fila «Dar de alta un tramo»).
- `Ejemplos/01-Clean/EJ-N4.9-FLU-03-Alta-De-Reserva/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/SALIDA.md` del repositorio de guías (corridas del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403` y `postgis/postgis:18-3.7`).

<a id="t-n4-2-2"></a>
### T-N4.2.2 Inventario de estados

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2 · C5 · Ejemplos: EJ-N4.3 (E\*: medido el 2026-12-09 en `1f02f40` de Lab-E2E.WebBlazor); EJ-N4.10 (AC, ver la [apertura](#u-n4-2); aquí, la tabla de estados, la pantalla y la falla provocada 2)

#### 1. Resumen ejecutivo

**Qué se aprende.** A listar, para una pantalla, todos los estados en que puede estar, con lo que se ve, lo que se puede hacer y lo que la saca de cada uno; a contrastar esa lista con los seis estados mínimos que pide la guía de UX; y a escribir la pantalla de modo que esté siempre en uno, y sólo en uno.

**Qué se necesita.** El flujo de [T-N4.2.1](#t-n4-2-1), cuyas cajas ya nombran los estados.

Una pantalla no tiene una sola cara. Mientras espera a la API se ve de una manera, cuando la API rechaza un dato de otra, cuando no hay permiso de otra. Un dibujo de la pantalla muestra una sola de esas caras; el inventario de estados las lista todas, con lo que la persona ve y puede hacer en cada una. Escrito antes de programar, el inventario evita las pantallas que se quedan con el botón deshabilitado para siempre o que muestran el mensaje de éxito junto al de error. Esta sección arma el inventario del alta de un tramo, lo compara con el de un laboratorio público, que no tiene «sin permiso», y lo lleva a un tipo de C# que la pantalla usa como única fuente de su estado.

#### 2. Definición

Un término de apoyo. **Enumeración** (`enum`) es un tipo de C# con una lista cerrada de valores con nombre (`Vacio`, `Enviando`…); una variable de ese tipo vale uno, y sólo uno, de esos valores.

**¿Qué ve la persona mientras espera, si no hay datos o si algo falla, y dónde queda escrito para cada pantalla?**

**Respuesta: el inventario de estados, la lista explícita de los estados de una pantalla con lo que se muestra y lo que se puede hacer en cada uno.**

La guía de UX de Lab-Documentos lo define y fija un mínimo: «la enumeración explícita de sus estados con el contenido y las acciones disponibles en cada uno. El conjunto mínimo que esta guía exige en `CTX-1` [en Lab-Documentos, el contexto «web y cliente interactivo», no el C1 de este marco] es de seis: vacío, cargando, con datos, error recuperable, error no recuperable y sin permiso. En Blazor *interactive server* se agregan dos propios de la tecnología: circuito desconectado y circuito reconectado con estado potencialmente obsoleto» (`DOC-UX`<!-- etapa 6: DOC-UX:L103 -->). Resuelve que ninguna cara de la pantalla quede sin diseñar, y da a quien prueba la lista de lo que tiene que ver. **Qué no es:**
- **El mockup.** «Su límite es que representa un estado por vez, lo que lo vuelve engañoso cuando se lo usa como especificación completa» (`DOC-UX`<!-- etapa 6: DOC-UX:L93 -->). El mockup del alta muestra el formulario vacío; el inventario dice también qué pasa con lo tipeado cuando llega un 422.
- **El flujo.** El flujo ([T-N4.2.1](#t-n4-2-1)) dice el orden de los pasos y las ramas; el inventario dice, para cada estado al que llegan, qué hay en la pantalla. Una rama puede llevar a un estado al que llega también otra (el 400 y el 422 llevan los dos a `ErrorDeEntrada`).

**¿Cómo se asegura el código de que la pantalla esté en un estado, y sólo en uno?**

**Respuesta: con un único dato de estado, una enumeración con un valor por fila del inventario, del que la pantalla deriva todo lo que muestra.**

Resuelve las combinaciones imposibles. Con dos datos sueltos, «está enviando» y «hubo error», la pantalla puede llegar a mostrar las dos cosas a la vez; con uno solo, no. En EJ-N4.10 el tipo es `EstadoDelAlta`, con siete valores (parte 4), y la pantalla expone el valor en el atributo `data-estado` para que las pruebas lo lean. **Qué no es:** el tipo de estados de otra pantalla copiado tal cual. El laboratorio Lab-E2E.WebBlazor tiene un tipo así, `SurfaceState`, con diez valores y ninguno de permiso (EJ-N4.3, parte 4); el alta lo necesita, y por eso tiene su propio tipo.

**Equivalencia con React.** Si venís de React, su documentación hace lo mismo con un formulario: primero, «you need to visualize all the different "states" of the UI the user might see», con cinco (*Empty*, *Typing*, *Submitting*, *Success*, *Error*); después, en vez de dos booleanos que pueden ser verdaderos a la vez, «you can combine these into a `status` that must be one of three values» (react.dev, *Reacting to Input with State*, pasos 1 y 4). `EstadoDelAlta` es ese `status`, en C#.

El artefacto que deja la sección, la tabla de estados con su tipo, es el que usa la siguiente: cada estado de error tiene un texto, y [T-N4.2.3](#t-n4-2-3) dice cómo se escribe.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La tabla de estados del alta del tramo, con siete estados, y el tipo `EstadoDelAlta` | C5: un dato que falta no es «sin datos»: la pantalla está en `ErrorDeEntrada`, con el campo marcado, no en `Vacio` |
| E2 | El alta del bacheo pide la misma tabla, con el valor de catálogo inválido como error de entrada (criterio de esta guía; su ejemplo, EJ-N4.11, es de [U-N4.3](#u-n4-3)) | C5: igual que en E1 |
| E7 | Cada fila del inventario es un criterio que se puede probar; la tabla entra a la definición de la tarea | — |
| E3 a E6 · No aplica | E3 se trabaja desde QGIS; E4 no cambia los estados; en E5, sin señal, el panel no sirve y los estados son los de la app de la guía 7 ([U-N4.8](#u-n4-8)); E6 queda fuera del compromiso | C2: el panel web no tiene estado «sin conexión» propio: lo cubre el aviso de reconexión de [U-N4.1](#u-n4-1) |

**En C1, B frente a C.** Con B, el practicante escribe la tabla después del flujo y antes de la página. Con C, la tabla va a la especificación junto con el flujo, y cada fila es un criterio que el agente tiene que cumplir; la prueba que lee `data-estado` es la compuerta.

#### 4. Ejemplos concretos

**EJ-N4.3 (E\*), un inventario que ya existe: `SurfaceState` del laboratorio Lab-E2E.WebBlazor.** Demuestra un inventario declarado en un solo tipo, con un bloque por estado. Precondiciones: el repositorio en la revisión fijada y el SDK 10.0.403. Resultado esperado: los valores del tipo, cuáles usa el código, la compilación y el estado de la primera respuesta de `/localidades`. Dónde: Lab-E2E.WebBlazor (repositorio público), `src/MovilidadUrbana.Web/Components/Shared/SurfaceState.cs` (L12-L43) en la revisión `1f02f40` (el archivo, en `946d023`); la corrida, en `Ejemplos/01-Clean/EJ-N4.3-Estados-De-Superficie/SALIDA.md` (2026-12-09). Su estilo es el del laboratorio, no el sistema de diseño del panel: se usa por el concepto.

Lo que midió la corrida: `SurfaceState` tiene 10 valores (`Cargando`, `Vacio`, `FiltradoSinResultados`, `ConDatos`, `Indisponible`, `Enviando`, `ErrorDeEntrada`, `ErrorDeOperacion`, `Exito`, `Reconectando`); el código usa 5 (`Cargando`, `Vacio`, `Indisponible`, `ConDatos`, `FiltradoSinResultados`) y los otros cinco quedan declarados. No es un descuido: el comentario del tipo dice que los estados que el producto no alcanza «quedan declarados igual, para que el inventario siga siendo el mismo en todas las superficies» (`SurfaceState.cs:L8-L10`). Compila con 0 avisos y 0 errores, y `/localidades` llega en `ConDatos` («Se muestran 2 localidades de 2.»).

Contra los seis mínimos de la guía de UX:

| Mínimo (`DOC-UX`<!-- etapa 6: DOC-UX:L103 -->) | `SurfaceState` (EJ-N4.3) | `EstadoDelAlta` (EJ-N4.10) |
| --- | --- | --- |
| Vacío | `Vacio` y `FiltradoSinResultados`: dos vacíos que «no son el mismo estado» | `Vacio` |
| Cargando | `Cargando` (y `Enviando`, para una acción) | `Enviando`: el alta no carga nada al abrir |
| Con datos | `ConDatos` (y `Exito`, para una acción) | `Exito` |
| Error recuperable | Partido por causa: `Indisponible`, `ErrorDeEntrada`, `ErrorDeOperacion` | `ErrorDeEntrada` e `Indisponible` |
| Error no recuperable | Ninguno se corresponde uno a uno | `ErrorInesperado` |
| Sin permiso | **No está** | `SinPermiso` |
| Circuito desconectado y reconectado | `Reconectando`, declarado sin uso | El aviso de reconexión de la plantilla, sin cambios (SIN VERIFICAR) |

Lo que el laboratorio enseña: un tipo por pantalla y dos vacíos con textos distintos. Lo que la persona ve es un bloque `EmptyState` por vacío, con título, cuerpo y acción: «Todavía no hay localidades», con «Cargar la primera localidad», y «Ninguna localidad coincide con el filtro», con «Limpiar el filtro» (`Localidades.razor:L194-L195`, `L202-L203`). Lo que oye quien usa un lector de pantalla es otro texto, el anuncio de la región viva: «Todavía no hay localidades.» y «Ninguna localidad coincide con el filtro.» (`Localidades.razor.cs:L166-L167`; la región, `Localidades.razor:L17`; todo en `1f02f40`). Lo que le falta: «sin permiso», que el diagrama de estados de la guía de UX sí tiene (`SinPermiso`, medido en EJ-N4.9).

**EJ-N4.10 (AC, ver la [apertura](#u-n4-2)): la tabla de estados, el tipo y la pantalla.** La segunda mitad de `FLU-ALTA-TRAMO.md`, completa (se escribe a mano):

```markdown
## La tabla de estados

Una fila por estado de `EstadoDelAlta`. La pantalla expone el estado en `data-estado`, en el bloque del contenido.

| Estado | Qué se muestra | Qué puede hacer la persona | Texto exacto | Qué lo abandona |
| --- | --- | --- | --- | --- |
| `Vacio` | El formulario con los cuatro campos vacíos; ningún aviso | Cargar y Guardar; Cancelar vuelve a Tramos | Botón «Guardar» | Guardar → `Enviando` |
| `Enviando` | El formulario con lo cargado; Guardar deshabilitado y con `aria-busy="true"` | Esperar. Un segundo envío no manda otro pedido | Botón «Guardando…» | La respuesta de la API, o su falta |
| `ErrorDeEntrada` | Aviso de error arriba; cada mensaje debajo de su campo, y el campo marcado; lo cargado, intacto | Corregir y volver a guardar | Arriba: «No se guardó el tramo: revisá los datos marcados y volvé a guardar.» Debajo del campo: el texto de la regla (422) o el del panel (400) | Cambiar el campo marcado borra su mensaje; Guardar → `Enviando` |
| `SinPermiso` | Aviso de error; el formulario con lo cargado | Pedir el permiso; Cancelar | «No tenés permiso para dar de alta tramos. Si lo necesitás, pedíselo a quien administra el panel.» | Guardar → `Enviando` |
| `Indisponible` | Aviso de advertencia (no de error); lo cargado, intacto | Volver a guardar más tarde | «No se pudo guardar: el servicio de tramos no responde. Lo que cargaste sigue en el formulario; probá guardar de nuevo en unos minutos.» | Guardar → `Enviando` |
| `ErrorInesperado` | Aviso de error; lo cargado, intacto | Avisar a quien administra; volver a guardar no lo arregla | «No se pudo guardar por un error del servicio de tramos (respuesta 500). Lo que cargaste sigue en el formulario. Si vuelve a pasar, avisale a quien administra el panel.» | Guardar → `Enviando` |
| `Exito` | Aviso de éxito y los datos del tramo como los publicó la API; el formulario se va | «Cargar otro tramo» o «Ver los tramos» | «Tramo RN99990040 guardado.» (el código, como lo guardó la API) | «Cargar otro tramo» → `Vacio` |

**Los seis mínimos de la guía de UX** (vacío, cargando, con datos, error recuperable, error no recuperable, sin permiso) quedan así: vacío es `Vacio`; cargando es `Enviando` (el alta no carga nada al abrir); con datos es `Exito`; error recuperable son `ErrorDeEntrada` e `Indisponible`; error no recuperable es `ErrorInesperado`; sin permiso es `SinPermiso`. Los dos de Blazor Interactive Server, el circuito cortado y el reconectado, los muestra el aviso de reconexión de la plantilla (`Components/Layout/ReconnectModal.razor`), sin cambios: este ejemplo no los prueba (SIN VERIFICAR).

**Lo que este flujo no decide.** Si el alta llegó a guardarse cuando el circuito se cortó durante `Enviando`: el flujo de la guía de UX vuelve a consultar antes de mostrar nada; este no, y queda A CONSTRUIR. La API todavía no pide identidad, así que `SinPermiso` sólo se provoca con la API falsa de las pruebas.
```

El tipo que lleva la tabla al código, completo (se escribe a mano):

```csharp
// src/EJ-N4.10.Tramos.Panel/Alta/EstadoDelAlta.cs
namespace Tramos.Panel.Alta;

/// <summary>
/// El inventario de estados de la pantalla de alta de un tramo: cada valor es una fila de la tabla de estados del
/// flujo (FLU-ALTA-TRAMO.md, en la carpeta del ejemplo). La pantalla está siempre en uno, y sólo en uno.
/// </summary>
public enum EstadoDelAlta
{
    /// <summary>El formulario, sin un intento de guardar todavía. Es el estado «vacío» de la pantalla.</summary>
    Vacio,

    /// <summary>El pedido viaja a la API: Guardar está deshabilitado. Es el estado «cargando».</summary>
    Enviando,

    /// <summary>La API rechazó un dato (400 por la forma del pedido, 422 por una regla del alta). Se corrige y se vuelve a guardar.</summary>
    ErrorDeEntrada,

    /// <summary>La API dice que quien carga no puede dar de alta tramos (401 o 403).</summary>
    SinPermiso,

    /// <summary>La API no respondió o respondió que no está disponible (502, 503, 504). Probar de nuevo puede andar.</summary>
    Indisponible,

    /// <summary>La API respondió algo que el flujo no prevé (por ejemplo, 500). Probar de nuevo no lo arregla.</summary>
    ErrorInesperado,

    /// <summary>La API respondió 201: el tramo está guardado. Es el estado «con datos».</summary>
    Exito,
}
```

Lo que el cliente de [T-N4.2.1](#t-n4-2-1) le devuelve a la pantalla, y lo que la persona va cargando, completos (se escriben a mano):

```csharp
// src/EJ-N4.10.Tramos.Panel/Alta/ResultadoDelAlta.cs
using Tramos.Contracts;

namespace Tramos.Panel.Alta;

/// <summary>
/// Lo que el panel sabe después de pedir el alta: a qué estado pasa la pantalla y con qué. Lo arma ClienteDeTramos a
/// partir de la respuesta HTTP; la pantalla no mira códigos HTTP.
/// </summary>
/// <param name="Estado">El estado al que pasa la pantalla.</param>
/// <param name="Tramo">En el éxito, el tramo como lo publica la API, leído de vuelta desde la ubicación del 201 (puede faltar si esa lectura falló).</param>
/// <param name="Errores">En el error de entrada, los mensajes de la API por campo del pedido («errors» del ProblemDetails).</param>
/// <param name="Detalle">El «detail» del ProblemDetails, si vino.</param>
/// <param name="CodigoHttp">El código de la respuesta, o null si no hubo respuesta.</param>
public sealed record ResultadoDelAlta(
    EstadoDelAlta Estado,
    TramoResponse? Tramo = null,
    IReadOnlyDictionary<string, string[]>? Errores = null,
    string? Detalle = null,
    int? CodigoHttp = null);
```

```csharp
// src/EJ-N4.10.Tramos.Panel/Alta/FormularioDeAlta.cs
namespace Tramos.Panel.Alta;

/// <summary>
/// Lo que la persona va cargando en la pantalla. No tiene atributos de validación: el panel no decide si un dato
/// sirve; lo manda y muestra lo que la API responde. La superficie vacía viaja como null.
/// </summary>
public sealed class FormularioDeAlta
{
    public string? Codigo { get; set; }
    public string? Superficie { get; set; }
    public decimal? ProgresivaOrigenKm { get; set; }
    public decimal? ProgresivaDestinoKm { get; set; }
}
```

La pantalla, completa (se escribe a mano). Usa un formulario de Blazor (`EditForm`, `InputText`, `ValidationMessage`), que se enseña en [T-N4.3.1](#t-n4-3-1); aquí importa que todo lo que se muestra se deriva de `estado`. El bloque de contenido lleva `data-estado`, y un `@if` decide entre el acuse del éxito y el formulario. La página es `@rendermode InteractiveServer` y llama a la API desde el evento del envío; en esta cadena la API no pide identidad. Cómo llega la cookie de la persona a la API desde un evento interactivo ya está medido en EJ-N3.9 (`SALIDA.md`, §8, explicado en [U-N3.3](#u-n3-3)): con WebSocket llega la cookie con que se abrió el circuito; sin WebSocket no hay `HttpContext` y la API responde 401.

```razor
@* src/EJ-N4.10.Tramos.Panel/Components/Pages/AltaDeTramo.razor *@
@page "/tramos/nuevo"
@rendermode InteractiveServer
@inject ClienteDeTramos Cliente

<PageTitle>Nuevo tramo · Panel vial</PageTitle>

<nav class="crumb" aria-label="Miga de pan">
    <a href="">Inicio</a><span class="crumb__sep" aria-hidden="true">/</span>
    <a href="tramos">Tramos</a><span class="crumb__sep" aria-hidden="true">/</span>
    <span class="crumb__here" aria-current="page">Nuevo tramo</span>
</nav>

<div class="head">
    <div>
        <h1>Nuevo <em>tramo</em></h1>
        <p>El tramo queda en la red cuando el servicio de tramos lo acepta.</p>
    </div>
</div>

<div class="section-label">
    <h2>Datos del tramo</h2>
    <span class="section-label__rule" aria-hidden="true"></span>
</div>

@* El contenido. data-estado dice en qué fila de la tabla de estados está la pantalla. *@
<div class="alta" data-estado="@estado">
    @if (estado == EstadoDelAlta.Exito)
    {
        <div class="alerta alerta--exito" role="status">@TextosDelAlta.Exito(tramo?.Codigo ?? enviado?.Codigo)</div>
        @if (tramo is not null)
        {
            <div class="panel">
                <div class="panel__body">
                    <div class="field"><div class="field__label">Código</div><div class="field__value">@tramo.Codigo</div></div>
                    <div class="field"><div class="field__label">Superficie</div><div class="field__value">@tramo.Superficie</div></div>
                    <div class="field"><div class="field__label">Desde</div><div class="field__value">@Formato.Km(tramo.ProgresivaOrigenKm)</div></div>
                    <div class="field"><div class="field__label">Hasta</div><div class="field__value">@Formato.Km(tramo.ProgresivaDestinoKm)</div></div>
                </div>
            </div>
        }
        <div class="form__actions">
            <button type="button" class="btn btn--primario" @onclick="CargarOtro">Cargar otro tramo</button>
            <a class="btn btn--secundario" href="tramos">Ver los tramos</a>
        </div>
    }
    else
    {
        @* La región viva está siempre, vacía cuando no hay aviso: así existe antes de que cambie su contenido. *@
        <div class="@ClaseDelAviso" role="alert" aria-atomic="true">
            @if (Aviso is { } aviso)
            {
                <p>@aviso</p>
                @foreach (var otro in otrosErrores)
                {
                    <p>@otro</p>
                }
            }
        </div>

        <EditForm EditContext="contexto" OnSubmit="GuardarAsync" class="form">
            <div class="form__field">
                <label class="form__label" for="codigo">Código</label>
                <InputText id="codigo" class="form__input" @bind-Value="modelo.Codigo" autocomplete="off" />
                <p class="form__hint">Por ejemplo, RN99990040.</p>
                <ValidationMessage For="() => modelo.Codigo" />
            </div>
            <div class="form__field">
                <label class="form__label" for="superficie">Superficie</label>
                <InputSelect id="superficie" class="form__input" @bind-Value="modelo.Superficie">
                    <option value="">Elegí una</option>
                    <option value="Pavimentada">Pavimentada</option>
                    <option value="NoPavimentada">No pavimentada</option>
                </InputSelect>
                <ValidationMessage For="() => modelo.Superficie" />
            </div>
            <div class="form__field">
                <label class="form__label" for="origen">Progresiva de origen (km)</label>
                <InputNumber id="origen" class="form__input" @bind-Value="modelo.ProgresivaOrigenKm" step="0.001" />
                <ValidationMessage For="() => modelo.ProgresivaOrigenKm" />
            </div>
            <div class="form__field">
                <label class="form__label" for="destino">Progresiva de destino (km)</label>
                <InputNumber id="destino" class="form__input" @bind-Value="modelo.ProgresivaDestinoKm" step="0.001" />
                <ValidationMessage For="() => modelo.ProgresivaDestinoKm" />
            </div>
            <div class="form__actions">
                <button type="submit" class="btn btn--primario" disabled="@(estado == EstadoDelAlta.Enviando)"
                        aria-busy="@(estado == EstadoDelAlta.Enviando ? "true" : "false")">
                    @(estado == EstadoDelAlta.Enviando ? TextosDelAlta.Guardando : TextosDelAlta.Guardar)
                </button>
                <a class="btn btn--secundario" href="tramos">Cancelar</a>
            </div>
        </EditForm>
    }
</div>

@code {
    private FormularioDeAlta modelo = new();
    private EditContext contexto = null!;
    private ValidationMessageStore mensajes = null!;
    private EstadoDelAlta estado = EstadoDelAlta.Vacio;
    private ResultadoDelAlta? resultado;
    private TramoResponse? tramo;
    private AltaDeTramoRequest? enviado;
    private readonly List<string> otrosErrores = [];

    protected override void OnInitialized() => Preparar();

    private void Preparar()
    {
        modelo = new FormularioDeAlta();
        contexto = new EditContext(modelo);
        mensajes = new ValidationMessageStore(contexto);
        // Cuando la persona cambia un campo marcado, el mensaje de ese campo se va: ya no describe lo que hay. Después
        // se avisa del cambio, para que los mensajes se vuelvan a dibujar.
        contexto.OnFieldChanged += (_, e) =>
        {
            mensajes.Clear(e.FieldIdentifier);
            contexto.NotifyValidationStateChanged();
        };
    }

    private async Task GuardarAsync()
    {
        if (estado == EstadoDelAlta.Enviando) return;   // un segundo clic no manda un segundo pedido

        mensajes.Clear();
        otrosErrores.Clear();
        contexto.NotifyValidationStateChanged();
        estado = EstadoDelAlta.Enviando;

        enviado = new AltaDeTramoRequest(
            modelo.Codigo,
            string.IsNullOrEmpty(modelo.Superficie) ? null : modelo.Superficie,
            modelo.ProgresivaOrigenKm,
            modelo.ProgresivaDestinoKm);
        resultado = await Cliente.DarDeAltaAsync(enviado);

        estado = resultado.Estado;
        tramo = resultado.Tramo;
        if (estado == EstadoDelAlta.ErrorDeEntrada)
            MarcarLosCampos(resultado);
        contexto.NotifyValidationStateChanged();
    }

    // Cada mensaje de la API va al lado del campo que nombra. Un 422 trae el texto de la regla, y se muestra tal cual;
    // un 400 dice que falta un dato, y el panel pone su texto. Lo que no nombra un campo va arriba, en el aviso.
    private void MarcarLosCampos(ResultadoDelAlta r)
    {
        foreach (var (clave, textos) in r.Errores ?? new Dictionary<string, string[]>())
        {
            var campo = CampoDelFormulario(clave);
            if (campo is null)
            {
                otrosErrores.Add(r.CodigoHttp == 422 ? string.Join(" ", textos) : TextosDelAlta.PedidoNoEntendido);
                continue;
            }
            if (r.CodigoHttp == 422)
                mensajes.Add(contexto.Field(campo), textos);
            else
                mensajes.Add(contexto.Field(campo), TextosDelAlta.FaltaElDato(campo));
        }
        if (r.Errores is null or { Count: 0 })
            otrosErrores.Add(r.Detalle ?? TextosDelAlta.PedidoNoEntendido);
    }

    private static string? CampoDelFormulario(string clave) => clave.ToLowerInvariant() switch
    {
        "codigo" => nameof(FormularioDeAlta.Codigo),
        "superficie" => nameof(FormularioDeAlta.Superficie),
        "progresivaorigenkm" => nameof(FormularioDeAlta.ProgresivaOrigenKm),
        "progresivadestinokm" => nameof(FormularioDeAlta.ProgresivaDestinoKm),
        _ => null,
    };

    private void CargarOtro()
    {
        Preparar();
        estado = EstadoDelAlta.Vacio;
        resultado = null;
        tramo = null;
        enviado = null;
    }

    // El aviso de arriba del formulario: qué pasó y qué hacer. Indisponible es un aviso (probar de nuevo puede andar);
    // los demás, un error.
    private string? Aviso => estado switch
    {
        EstadoDelAlta.ErrorDeEntrada => TextosDelAlta.ResumenDeEntrada,
        EstadoDelAlta.SinPermiso => TextosDelAlta.SinPermiso,
        EstadoDelAlta.Indisponible => TextosDelAlta.Indisponible,
        EstadoDelAlta.ErrorInesperado => TextosDelAlta.Inesperado(resultado?.CodigoHttp),
        _ => null,
    };

    // Sin aviso, la región no lleva clase: no se ve, pero está.
    private string? ClaseDelAviso => Aviso is null ? null
        : estado == EstadoDelAlta.Indisponible ? "alerta alerta--aviso" : "alerta alerta--error";
}
```

Dos decisiones que pide la documentación. La primera: cuando la persona cambia un campo marcado, el manejador de `OnFieldChanged` borra su mensaje y avisa del cambio. La documentación de Microsoft sobre la validación de los formularios de Blazor (en adelante, `MS-FV`) dice: «Clear or replace the affected messages and call `NotifyValidationStateChanged`» (sección «Add validation through `EditContext`»). La prueba «corregir el campo» pasa con la llamada (`SALIDA.md`, paso 4), y también pasaba sin ella, en la corrida anterior del ejemplo; lo probable es que entonces alcanzara porque el cambio del campo vuelve a dibujar la página, que contiene el formulario, pero es una inferencia, SIN VERIFICAR. Con la llamada, la pantalla no depende de eso. La segunda: el contenedor del aviso, con `role="alert"`, está siempre en la página, vacío y sin clase cuando no hay aviso; lo que entra y sale es su contenido. `MS-FV` lo pide para la región viva: «Keep the wrapper rendered even when there are no errors, so the live region exists before its content changes» (sección «Display validation messages»). El HTML que manda el servidor al abrir la pantalla ya lo trae: `<div role="alert" aria-atomic="true"></div>` (`SALIDA.md`, paso 10).

`Formato.Km` y las clases `crumb`, `head`, `section-label`, `panel` y `field` vienen del cascarón ([U-N4.9](#u-n4-9)). El aspecto de los estados son estas reglas, que se suman a `wwwroot/css/panel.css` después de la regla `.badge` y antes del bloque «Foco visible y movimiento reducido» (en el cascarón, después de la línea 204), sólo con tokens del sistema de diseño ([T-N4.4.4](#t-n4-4-4)):

```css
/* ---------- El formulario y los avisos del alta (EJ-N4.10) ---------- */
.alta { display: flex; flex-direction: column; gap: 16px; max-width: 640px; }
.form {
    display: flex; flex-direction: column; gap: 16px; padding: 20px;
    background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius-sm);
}
.form__field { display: flex; flex-direction: column; gap: 4px; }
.form__label { font-weight: 600; }
.form__input {
    padding: 8px 12px; font: inherit; color: var(--ink);
    background: var(--surface); border: 1px solid var(--muted); border-radius: var(--radius-sm);
}
.form__input.invalid { border-color: var(--danger); }
.form__hint { font-size: .85rem; color: var(--ink-soft); }
.form__actions { display: flex; gap: 8px; }
/* El mensaje de un campo lo escribe ValidationMessage, con esta clase. */
.validation-message { font-size: .9rem; font-weight: 600; color: var(--danger); }
.btn--secundario { background: var(--surface); color: var(--ink); border-color: var(--line); }
.btn--secundario:hover { background: var(--primario-tint-2); }
.alerta { padding: 12px 16px; border-radius: var(--radius-sm); border: 1px solid; color: var(--ink); }
.alerta--error { background: var(--danger-tint); border-color: var(--danger); }
.alerta--aviso { background: var(--warning-tint); border-color: var(--warning); }
.alerta--exito { background: var(--success-tint); border-color: var(--success); }
.form__input:focus-visible {
    outline: 2px solid var(--primario);
    outline-offset: 2px;
}
```

Lo que midió la corrida (`SALIDA.md`, paso 4). Cada prueba del flujo dibuja la pantalla con bUnit, le hace contestar al `HttpClient` un manejador falso y mira `data-estado`. El estado `Enviando`, con la API sin contestar todavía:

```text
mientras la API no contesta:
  estado: Enviando
  codigo = «RN99990040»
  superficie = «Pavimentada»
  origen = «20»
  destino = «31.5»
  botón: «Guardando…» (deshabilitado)
  pedido: POST /api/tramos {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
```

Y el paso 10: con el panel corriendo, `/tramos/nuevo` responde 200 con `data-estado="Vacio"`, los cuatro campos y «Guardar».

**Falla provocada 2: sin la guarda de `Enviando`, un segundo envío manda un segundo pedido** (`SALIDA.md`, paso 12). Se borra la primera línea de `GuardarAsync`, la que vuelve si la pantalla ya está enviando:

```text
$ diff /tmp/AltaDeTramo.razor src/EJ-N4.10.Tramos.Panel/Components/Pages/AltaDeTramo.razor
125d124
<         if (estado == EstadoDelAlta.Enviando) return;   // un segundo clic no manda un segundo pedido
```

La prueba `Enviando_Guardar_deshabilitado_y_un_segundo_envio_no_manda_otro_pedido` envía el formulario dos veces seguidas, antes de que conteste la API, y falla:

```text
mientras la API no contesta:
  estado: Enviando
  codigo = «RN99990040»
  botón: «Guardando…» (deshabilitado)
  pedido: POST /api/tramos {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
  pedido: POST /api/tramos {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
  Failed Enviando_Guardar_deshabilitado_y_un_segundo_envio_no_manda_otro_pedido [373 ms]
  Error Message:
     un solo POST
Assert.That(manejador.Pedidos, Has.Count.EqualTo(1))
  Expected: property Count equal to 1
  But was:  2
```

Lo que enseña: el botón seguía deshabilitado y aun así salieron dos pedidos. Deshabilitar el botón es lo que ve la persona; la guarda en el código es lo que impide el segundo alta. El estado `Enviando` vale por las dos cosas juntas. Cómo se muestra un botón en curso es de [T-N4.4.6](#t-n4-4-6).

Las pruebas de la pantalla están en `tests/EJ-N4.10.Tramos.Panel.Tests/Alta/` (`FlujoDelAltaTests.cs`, `AltaContraLaApiTests.cs`, y dos ayudantes, `ManejadorFalso.cs` y `Pantalla.cs`); no se transcriben aquí porque cómo se escribe una prueba con bUnit es de la guía 2 ([T-N5.5.2](#t-n5-5-2)<!-- etapa 6 -->), y el lector las copia de la carpeta.

#### 5. Preguntas guía

- «¿Cada pantalla relevante tiene documentados sus seis estados mínimos, o solo el camino feliz?» (`DOC-UX`<!-- etapa 6: DOC-UX:L381 -->). Hacé la cuenta con la pantalla del bacheo antes de construirla.
  *Pista:* la cita de `DOC-UX`<!-- etapa 6: DOC-UX:L103 --> en la primera pregunta de la parte 2, la columna «Mínimo» de la parte 4 y la fila E2 de la parte 3.
- ¿A qué valor de `SurfaceState` corresponde cada uno de los seis, y cuál falta? ¿Qué harías si tu pantalla tuviera que usar ese tipo?
  *Pista:* la tabla de la parte 4 que pone lado a lado el mínimo, `SurfaceState` y `EstadoDelAlta`, y lo que midió la corrida de EJ-N4.3.
- ¿Puede la pantalla mostrar dos estados a la vez? Buscá dos variables que digan cosas del estado; si las hay, ¿cuál es la combinación imposible?
  *Pista:* la segunda pregunta de la parte 2 y la primera fila de la parte 6.
- Para cada estado, ¿qué acción saca a la persona de él? Un estado sin salida es una pantalla trabada.
  *Pista:* la columna «Qué lo abandona» de la tabla de estados, en la parte 4, y su campo en la plantilla de la parte 7.
- ¿Cuándo no aplica? En un componente que sólo muestra un dato que ya tiene (una etiqueta, un ícono), no hay espera ni error: el inventario tiene una fila y no hace falta un tipo.
  *Pista:* la primera pregunta de la parte 2: para qué pantallas pide el mínimo sus estados.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `bool enviando; bool huboError; string? mensaje;` | Un solo `EstadoDelAlta estado;` del que se deriva lo demás |
| La tabla con «Qué se muestra» y nada más | La tabla con lo que se muestra, lo que se puede hacer, el texto exacto y qué lo abandona |
| Seis estados copiados de la guía de UX sin pensar en la pantalla | Los estados de la pantalla, y una línea que dice cómo cubren los seis mínimos y cuál no aplica |
| El botón deshabilitado como única defensa contra el doble envío | La guarda en el código, probada con su falla provocada |
| «Sin permiso» olvidado porque la API todavía no pide identidad | El estado declarado y probado con la API falsa; la prueba real llega con la identidad ([U-N4.5](#u-n4-5)) |

**Antipatrones.** El mockup como especificación (`DOC-UX`<!-- etapa 6: DOC-UX:L93 -->). El estado deducido de los datos («si `tramo` no es null, salió bien»): cuando la lectura del 201 falla, el tramo falta y la pantalla no sabría qué mostrar; en el código de EJ-N4.10 el estado es `Exito` aunque el tramo leído falte, y el aviso usa el código enviado (lectura del código: esa rama no se corrió, SIN VERIFICAR). El spinner que tapa el formulario: lo cargado tiene que seguir a la vista en `Enviando`.

**Puntos clave.**
- El inventario lista todas las caras de la pantalla, con lo que se ve, lo que se puede hacer y la salida de cada una.
- Los seis mínimos de la guía de UX son una vara para contrastar, no una lista para copiar.
- Un solo dato de estado, una enumeración, evita las combinaciones imposibles.
- `data-estado` deja que una prueba lea el estado sin adivinarlo por el HTML.
- La pantalla está en `Enviando` por el botón y por la guarda; sin la guarda, salen dos pedidos.

#### 7. Anexo

Plantilla comentada de la tabla de estados (la segunda mitad del archivo `FLU-<NOMBRE>.md`):

| Columna | Pregunta que la completa |
| --- | --- |
| Estado | ¿Con qué nombre lo llama el código? (el valor de la enumeración) |
| Qué se muestra | ¿Qué hay en la pantalla: qué avisos, qué campos, con qué contenido? ¿Lo cargado sigue? |
| Qué puede hacer la persona | ¿Qué acciones tiene a mano, y cuáles no? |
| Texto exacto | ¿Qué lee, palabra por palabra? (las reglas de redacción, en [T-N4.2.3](#t-n4-2-3)) |
| Qué lo abandona | ¿Qué acción o respuesta lo cambia, y a qué estado? |

Debajo de la tabla, dos párrafos: cómo cubren los estados los seis mínimos de la guía de UX (y los dos de Blazor Interactive Server), y lo que el flujo no decide.

**Lista de verificación.**
- [ ] Cada caja de estado del flujo tiene su fila, y cada fila, su valor en la enumeración.
- [ ] Los seis mínimos están cubiertos, o la línea de debajo dice por qué no aplica alguno.
- [ ] Ningún estado de error borra lo cargado.
- [ ] Cada estado tiene una salida.
- [ ] La pantalla deriva todo de un solo dato de estado y lo expone para las pruebas.
- [ ] El doble envío está impedido en el código y probado.

**Fuentes.**
- `DOC-UX` (completa en las «Fuentes» de [T-N4.2.1](#t-n4-2-1)): L93, L103, L381; y el contexto `CTX-1`, en Lab-Documentos, revisión `19fa5b9`, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/00-Marco-de-Referencia/Contextos.md`, L26.
- Lab-E2E.WebBlazor (repositorio público), https://github.com/hdcm-dev/Lab-E2E.WebBlazor, revisión `1f02f40`: `src/MovilidadUrbana.Web/Components/Shared/SurfaceState.cs` (L8-L10, L12-L43), `Components/Pages/Localidades.razor` (L17, L194-L195, L202-L203) y `Components/Pages/Localidades.razor.cs` (L166-L167).
- React, *Reacting to Input with State*, https://react.dev/learn/reacting-to-input-with-state (consultada el 2026-12-09): «Step 1: Identify your component's different visual states», «Step 4: Remove any non-essential state variables».
- Microsoft Learn, *ASP.NET Core Blazor forms validation* (`MS-FV`), https://learn.microsoft.com/en-us/aspnet/core/blazor/forms/validation?view=aspnetcore-10.0 (actualizada el 2026-12-02; consultada el 2026-12-09): «Add validation through `EditContext`» y «Display validation messages».
- `Ejemplos/01-Clean/EJ-N4.3-Estados-De-Superficie/SALIDA.md` y `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/SALIDA.md` del repositorio de guías (corridas del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403`).

<a id="t-n4-2-3"></a>
### T-N4.2.3 Microcopy de error

Marca PPS: esencial (heredada de la unidad) · Escenarios: E1, E2 · C5 · Ejemplos: EJ-N4.10 (AC, ver la [apertura](#u-n4-2); aquí, los textos, el 422 que nombra su campo y la falla provocada 1); EJ-N4.3 (ver [T-N4.2.2](#t-n4-2-2); aquí, sus textos de estado)

#### 1. Resumen ejecutivo

**Qué se aprende.** A redactar lo que lee la persona cuando una operación falla, de modo que sepa qué pasó y qué hacer; a poner el mensaje de una regla al lado del dato que la rompió; y a reconocer el mensaje genérico, el que sólo dice un código, como un error del panel.

**Qué se necesita.** La tabla de estados de [T-N4.2.2](#t-n4-2-2) y el 422 de [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->.

Cuando el alta falla, la persona lee algo. Puede leer «Error 422», o puede leer «La ruta RN1234 no existe.» debajo del código que tipeó, con el resto de lo cargado intacto. Las dos pantallas describen el mismo rechazo de la API, y la primera deja a la persona sin saber qué hacer. El microcopy son las reglas para escribir esos textos. Esta sección las aplica a los siete estados del alta, junta los textos en un solo archivo, y hace que la API diga qué dato rompió cada regla para que el panel pueda poner el mensaje en su lugar sin adivinarlo.

#### 2. Definición

Un término de apoyo. **Microcopy** es el texto corto de una interfaz: rótulos, botones, ayudas y mensajes.

**¿Qué le dice la pantalla a la persona cuando la operación falló, para que sepa qué pasó y qué hacer?**

**Respuesta: el mensaje de error, escrito con las reglas del microcopy: qué pasó, en las palabras de la persona, y qué hacer a continuación.**

La guía de UX de Lab-Documentos pone ahí el límite: «El mensaje de error es el lugar donde el microcopy deja de ser cosmético: «Error 409» y «Esa sala se acaba de ocupar; hay tres horarios cercanos disponibles» describen el mismo evento y producen dos productos distintos» (`DOC-UX`<!-- etapa 6: DOC-UX:L105 -->). Resuelve que la persona pueda seguir sola. En el alta, cada aviso de error tiene las dos mitades: «No se pudo guardar: el servicio de tramos no responde.» (qué pasó) «Lo que cargaste sigue en el formulario; probá guardar de nuevo en unos minutos.» (qué hacer). **Qué no es:**
- **El código del error.** El 422 es para el programa que llama: le dice a `ClienteDeTramos` qué rama tomar ([T-N4.2.1](#t-n4-2-1)). La persona no tiene por qué saber qué es un 422. La norma lo define en términos del servidor: el servidor «was unable to process the contained instructions» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.21), §15.5.21); el mensaje lo traduce a lo que la persona hizo.
- **Un adorno.** Cambiar «Error» por «¡Ups! Algo salió mal» no agrega qué pasó ni qué hacer: es el mismo mensaje genérico con otro tono.
- **La regla.** El texto de una regla del tramo («La progresiva de destino tiene que ser mayor que la de origen.») lo escribe quien decide la regla, el dominio o el caso de uso; el panel lo muestra tal cual. Dónde vive la regla es de [T-N4.3.3](#t-n4-3-3).

**¿Cómo sabe el panel debajo de qué campo va el mensaje de una regla, sin leer el texto?**

**Respuesta: porque la API lo dice: el rechazo publica el mensaje bajo el nombre del campo del pedido, en `errors`, con la misma forma que el 400.**

Resuelve el mensaje en su lugar sin que el panel repita la regla ni busque palabras en el texto. En [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 --> el 422 traía el mensaje sólo en `detail`, sin campo; con eso, el panel sólo podía ponerlo arriba, lejos del dato. Para este capítulo, la excepción del dominio lleva el campo que rompió la regla, y el controlador lo publica en `errors` (parte 4). EJ-N4.11 y EJ-N4.20 usan otra forma del mismo 422, con el campo en `Extensions["dato"]` ([T-N4.3.2](#t-n4-3-2)). El código no da un criterio para elegir: en los tres ejemplos el 422 sale de la misma excepción del dominio, con el campo que rompió la regla, y la validación del modelo es el 400, con `errors`. Las dos formas son una deuda de esta versión de la guía. Unificarlas queda para la siguiente, y arrastra a lo que lee `dato`: EJ-N4.11, EJ-N4.20, EJ-N5.9, EJ-N12.26 y la API y las pruebas de ID-1. Microsoft documenta, para los formularios de Blazor, que un mensaje asociado a un campo va a ese campo: «Validation results that identify a member are associated with that field. Results without a member name are associated with the model and appear in a validation summary rather than a field's `ValidationMessage` component» (`MS-FV`, «When validation runs»). La pantalla hace lo mismo con lo que manda la API. **Qué no es:** validar en el panel. El panel no sabe que la ruta `RN1234` no existe; sólo sabe que la API dijo que el campo `Codigo` rompió una regla, y con qué texto.

**¿Qué pasa con el texto que manda el framework cuando al pedido le falta un dato?**

**Respuesta: el panel no lo muestra; pone el suyo, por campo, porque el del framework está en inglés y habla del pedido, no de la persona.**

El 400 de la API, por la superficie que falta, trae dos textos: «The Superficie field is required.» y «The Superficie field does not equal any of the values specified in AllowedValuesAttribute.» (`SALIDA.md`, paso 7). La persona no tipeó ningún «field» ni sabe qué es `AllowedValuesAttribute`; lo que necesita leer es «Elegí la superficie: pavimentada o no pavimentada.». **Qué no es:** traducir el mensaje del framework palabra por palabra: «El campo Superficie es obligatorio» sigue sin decir qué valores hay.

El artefacto que deja la sección, los textos del alta en un solo archivo y el 422 con su campo, cierra el capítulo: con el flujo, la tabla y los textos, la pantalla del alta está especificada entera. El formulario que la usa se completa en [U-N4.3](#u-n4-3), y la prueba con una persona de carga, en [U-N4.7](#u-n4-7).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Los textos de los siete estados del alta del tramo y el mensaje de cada regla en su campo | C4: la superficie que falta tiene su texto («Elegí la superficie: pavimentada o no pavimentada.»), que nombra los valores del catálogo. C5: el código vacío dice «El código de tramo es obligatorio.» debajo del código |
| E2 | La pregunta guía del núcleo: ¿qué texto muestra el alta del bacheo cuando el centro rechaza un valor de catálogo? Lo responde EJ-N4.11, en [U-N4.3](#u-n4-3) | C5: igual que en E1 |
| E7 | La etiqueta de cada campo es la del diccionario del caso: el texto es parte de lo que la tarea entrega | — |
| E3 a E6 · No aplica | E3 se trabaja desde QGIS; E4 no cambia los textos; E5 es de la app de la guía 7; E6 queda fuera del compromiso | — |

**En C1, B frente a C.** Con B, los textos se escriben en la tabla de estados antes de la pantalla. Con C, la tabla con sus textos va a la especificación, y la prueba que compara el texto exacto es la compuerta: un agente que genera «Ocurrió un error» no la pasa.

#### 4. Ejemplos concretos

**EJ-N4.3 (ver [T-N4.2.2](#t-n4-2-2)).** De él, aquí se usan sus textos de estado, cada uno con su papel. En la pantalla, el vacío de filtrado tiene un título y un cuerpo que dice qué pasó: «Ninguna localidad coincide con el filtro» y «Hay localidades cargadas; ninguna cumple lo que buscaste.», con la acción «Limpiar el filtro» (`Localidades.razor:L202-L203`). Para el lector de pantalla, el anuncio dice lo mismo en una línea: «Ninguna localidad coincide con el filtro.» (`Localidades.razor.cs:L167`). Los dos dicen qué pasó con lo que la persona hizo (filtró), no que «no hay datos»; el de la pantalla, además, dice qué hacer. La región que anuncia está siempre en la página, aunque no tenga texto (`Localidades.razor:L17`; todo en `1f02f40`).

**EJ-N4.10 (AC, ver la [apertura](#u-n4-2)): los textos, el 422 con su campo y la falla provocada 1.** Los textos del alta, en un solo archivo, completo (se escribe a mano):

```csharp
// src/EJ-N4.10.Tramos.Panel/Alta/TextosDelAlta.cs
namespace Tramos.Panel.Alta;

/// <summary>
/// El microcopy de la pantalla de alta, en un solo lugar: lo que la persona lee en cada estado. Cada mensaje de error
/// dice qué pasó y qué hacer, y ninguno muestra un código como única explicación. Los textos de las reglas del alta
/// (los 422) no están aquí: los escribe el dominio o el caso de uso, y la pantalla los muestra tal cual, al lado del
/// campo que nombran.
/// </summary>
public static class TextosDelAlta
{
    public const string Guardar = "Guardar";
    public const string Guardando = "Guardando…";

    /// <summary>Arriba del formulario, cuando la API rechazó uno o más datos (400 o 422).</summary>
    public const string ResumenDeEntrada = "No se guardó el tramo: revisá los datos marcados y volvé a guardar.";

    /// <summary>Un rechazo de la API que no nombra un campo del formulario.</summary>
    public const string PedidoNoEntendido = "El servicio de tramos no entendió el pedido. Revisá los datos y volvé a guardar.";

    public const string SinPermiso =
        "No tenés permiso para dar de alta tramos. Si lo necesitás, pedíselo a quien administra el panel.";

    public const string Indisponible =
        "No se pudo guardar: el servicio de tramos no responde. Lo que cargaste sigue en el formulario; "
        + "probá guardar de nuevo en unos minutos.";

    public static string Inesperado(int? codigoHttp) =>
        $"No se pudo guardar por un error del servicio de tramos (respuesta {codigoHttp}). Lo que cargaste sigue en el "
        + "formulario. Si vuelve a pasar, avisale a quien administra el panel.";

    public static string Exito(string? codigo) => $"Tramo {codigo} guardado.";

    /// <summary>
    /// El 400 dice que al pedido le falta un dato (la forma del contrato). El texto del framework está en inglés y
    /// habla del pedido, no de la persona: el panel pone el suyo, por campo.
    /// </summary>
    public static string FaltaElDato(string campo) => campo switch
    {
        nameof(FormularioDeAlta.Codigo) => "Escribí el código del tramo.",
        nameof(FormularioDeAlta.Superficie) => "Elegí la superficie: pavimentada o no pavimentada.",
        nameof(FormularioDeAlta.ProgresivaOrigenKm) => "Escribí la progresiva de origen, en km.",
        nameof(FormularioDeAlta.ProgresivaDestinoKm) => "Escribí la progresiva de destino, en km.",
        _ => PedidoNoEntendido,
    };
}
```

Un solo mensaje muestra un código, el inesperado, y no como única explicación: «(respuesta 500)» es para quien administra, que es a quien el texto le pide avisar.

**El 422 que nombra su campo.** Del lado de la API cambian tres cosas de la cadena de la guía 1, en la copia que es este ejemplo. La excepción del dominio lleva el campo; el archivo, completo (se escribe a mano):

```csharp
// src/EJ-N4.10.Tramos.Domain/DomainException.cs
namespace Tramos.Domain;

/// <summary>Se lanza cuando una operación violaría una regla del tramo.</summary>
public class DomainException : Exception
{
    public DomainException(string message, string? campo = null) : base(message) => Campo = campo;

    /// <summary>
    /// El dato del tramo que rompió la regla (Codigo, Superficie, ProgresivaOrigenKm o ProgresivaDestinoKm), o null si
    /// la regla no es de un dato. Lo usa quien muestra el rechazo: la API lo publica en «errors», bajo ese nombre, y el
    /// panel pone el mensaje al lado de ese campo. La regla sigue aquí: el campo sólo dice dónde se rompió.
    /// </summary>
    public string? Campo { get; }
}
```

Cada `throw` de una regla suma el campo como segundo argumento, sin cambiar el texto, y `RevisarPrecision` recibe el campo como tercer parámetro. Son doce líneas en tres archivos, todas las que cambian (medidas con `diff` contra el cascarón, EJ-N4.19); cada `-` es la línea de antes y cada `+`, la que la reemplaza:

```diff
// src/EJ-N4.10.Tramos.Domain/CodigoDeTramo.cs (L24 y L34)
-            throw new DomainException("El código de tramo es obligatorio.");
+            throw new DomainException("El código de tramo es obligatorio.", nameof(Tramo.Codigo));
-                + "cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).");
+                + "cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).", nameof(Tramo.Codigo));

// src/EJ-N4.10.Tramos.Domain/Tramo.cs (L53, L55-L57, L59, L75, L78 y L80)
-            throw new DomainException("La superficie del tramo es obligatoria: pavimentada o no pavimentada.");
+            throw new DomainException("La superficie del tramo es obligatoria: pavimentada o no pavimentada.", nameof(Superficie));
-            throw new DomainException("La progresiva de origen no puede ser negativa.");
-        RevisarPrecision(progresivaOrigenKm, "de origen");
-        RevisarPrecision(progresivaDestinoKm, "de destino");
+            throw new DomainException("La progresiva de origen no puede ser negativa.", nameof(ProgresivaOrigenKm));
+        RevisarPrecision(progresivaOrigenKm, "de origen", nameof(ProgresivaOrigenKm));
+        RevisarPrecision(progresivaDestinoKm, "de destino", nameof(ProgresivaDestinoKm));
-            throw new DomainException("La progresiva de destino tiene que ser mayor que la de origen.");
+            throw new DomainException("La progresiva de destino tiene que ser mayor que la de origen.", nameof(ProgresivaDestinoKm));
-    private static void RevisarPrecision(decimal progresivaKm, string cual)
+    private static void RevisarPrecision(decimal progresivaKm, string cual, string campo)
-            throw new DomainException($"La progresiva {cual} no puede pasar de 999999.999 km.");
+            throw new DomainException($"La progresiva {cual} no puede pasar de 999999.999 km.", campo);
-            throw new DomainException($"La progresiva {cual} admite hasta tres decimales: un metro.");
+            throw new DomainException($"La progresiva {cual} admite hasta tres decimales: un metro.", campo);

// src/EJ-N4.10.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs (L29 y L33)
-            throw new DomainException($"La ruta {codigo.Ruta} no existe.");
+            throw new DomainException($"La ruta {codigo.Ruta} no existe.", nameof(Tramo.Codigo));
-            throw new DomainException($"Ya existe un tramo con el código {codigo}.");
+            throw new DomainException($"Ya existe un tramo con el código {codigo}.", nameof(Tramo.Codigo));
```

Y el controlador separa los rechazos con campo de los que no lo tienen. El método del alta, completo (el resto de `TramosController.cs` no cambia; se suma `using Microsoft.AspNetCore.Mvc.ModelBinding;`):

```csharp
// src/EJ-N4.10.Tramos.WebAPI/Controllers/TramosController.cs, el método Alta
/// <summary>POST /api/tramos: el alta, como en EJ-N3.3. El caso de uso valida, guarda y confirma.</summary>
[HttpPost]
public async Task<IActionResult> Alta(AltaDeTramoRequest request, CancellationToken ct)
{
    Guid id;
    try
    {
        id = await _alta.Handle(ACommand(request), ct);
    }
    catch (DomainException ex) when (ex.Campo is null)
    {
        return Problem(
            title: "El tramo no cumple una regla del alta.",
            detail: ex.Message,
            statusCode: StatusCodes.Status422UnprocessableEntity);
    }
    catch (DomainException ex)
    {
        // La regla dice qué dato rompió: el rechazo lo publica en «errors», bajo el nombre del campo del pedido,
        // con la misma forma que el 400 de la validación del contrato. Así quien llama (el panel) pone el mensaje
        // al lado del campo, sin leer el texto para adivinarlo.
        var errores = new ModelStateDictionary();
        errores.AddModelError(ex.Campo!, ex.Message);
        return ValidationProblem(
            title: "El tramo no cumple una regla del alta.",
            detail: ex.Message,
            statusCode: StatusCodes.Status422UnprocessableEntity,
            modelStateDictionary: errores);
    }

    return CreatedAtAction(nameof(ObtenerPorId), new { id }, null);
}
```

La regla no se mueve: sigue en el dominio y en el caso de uso. El campo sólo dice dónde se rompió. Lo que midió la corrida con `curl` contra la API (`SALIDA.md`, paso 8):

```text
HTTP/1.1 422 Unprocessable Entity
Content-Type: application/problem+json; charset=utf-8

{"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La ruta RN1234 no existe.","errors":{"Codigo":["La ruta RN1234 no existe."]},"traceId":"00-af4a1ade295b1eac70ee72c9e8f50633-9628a8a141981e47-00"}
```

Y la pantalla, contra esa API por loopback, con el mensaje debajo del código y lo cargado intacto (`SALIDA.md`, paso 9; sin API, con un manejador falso, el paso 4 da lo mismo):

```text
alta de «RN12340010», «Pavimentada», de «0» a «5»:
  estado: ErrorDeEntrada
  aviso (alerta alerta--error): No se guardó el tramo: revisá los datos marcados y volvé a guardar.
  codigo = «RN12340010» [marcado] -> La ruta RN1234 no existe.
  superficie = «Pavimentada»
  origen = «0»
  destino = «5»
  botón: «Guardar»
```

Y el 400 de la superficie, con el texto del panel en lugar del del framework:

```text
después del 400:
  estado: ErrorDeEntrada
  aviso (alerta alerta--error): No se guardó el tramo: revisá los datos marcados y volvé a guardar.
  codigo = «RN99990040»
  superficie = «» [marcado] -> Elegí la superficie: pavimentada o no pavimentada.
```

Los otros siete textos del 422 están en la tabla de `FLU-ALTA-TRAMO.md` ([T-N4.2.1](#t-n4-2-1), parte 4), cada uno medido contra la API con su campo (`SALIDA.md`, paso 7: las 10 pruebas de `RechazoPorCampoTests`, en verde).

**Falla provocada 1: el panel trata el 422 como cualquier error** (`SALIDA.md`, paso 11). Se borra del cliente la línea `case HttpStatusCode.UnprocessableEntity:`, y el 422 cae en el `default`:

```text
$ diff /tmp/ClienteDeTramos.cs src/EJ-N4.10.Tramos.Panel/Alta/ClienteDeTramos.cs
44d43
<                 case HttpStatusCode.UnprocessableEntity:
```

Contra la API, la misma ruta que no existe se vuelve un error genérico, y la prueba falla:

```text
alta de «RN12340010», «Pavimentada», de «0» a «5»:
  estado: ErrorInesperado
  aviso (alerta alerta--error): No se pudo guardar por un error del servicio de tramos (respuesta 422). Lo que cargaste sigue en el formulario. Si vuelve a pasar, avisale a quien administra el panel.
  codigo = «RN12340010»
  botón: «Guardar»
  Failed Una_ruta_que_no_existe_el_mensaje_va_debajo_del_codigo [358 ms]
  Error Message:
     Assert.That(Estado(cut), Is.EqualTo(esperado))
  Expected string length 14 but was 15. Strings differ at index 5.
  Expected: "ErrorDeEntrada"
  But was:  "ErrorInesperado"
```

Sin API, las cuatro pruebas del 422 fallan igual (4 de 4). Lo que enseña: el texto genérico no lo escribió nadie a propósito; salió de una rama que faltaba. La persona lee «respuesta 422», no sabe qué dato corregir y llama a quien administra por un error que era suyo. El mensaje de error depende de que el flujo tenga la rama.

#### 5. Preguntas guía

- «¿La etiqueta que usa la interfaz coincide con el término del glosario, del SRS y del modelo de datos?» (`DOC-UX`<!-- etapa 6: DOC-UX:L387 -->). ¿«Progresiva de origen» es el nombre del diccionario del caso? ¿Y «Código»?
  *Pista:* la fila E7 de la parte 3 y las etiquetas de la pantalla en la parte 4; se responde contra el diccionario v1 de `Caso-De-Estudio.md`.
- ¿Qué texto muestra el alta del bacheo cuando el centro rechaza un valor de catálogo, y debajo de qué campo va?
  *Pista:* la fila E2 de la parte 3: se responde con EJ-N4.11, en [U-N4.3](#u-n4-3), y con la segunda pregunta de la parte 2.
- Leé cada aviso del alta tapando la segunda mitad: ¿dice qué pasó? Tapá la primera: ¿dice qué hacer?
  *Pista:* la primera pregunta de la parte 2 (las dos mitades de un mensaje) y los textos del alta, en la parte 4.
- ¿Quién escribe el texto de una regla, y qué pasaría si el panel tuviera su propia copia?
  *Pista:* la segunda pregunta de la parte 2 y «El 422 que nombra su campo», en la parte 4.
- ¿Cuándo no aplica? Cuando la pantalla no puede fallar por algo que la persona haga o pueda resolver (una página de ayuda estática): ahí no hay mensaje de error propio, y lo que falle es del servidor ([U-N4.1](#u-n4-1)).
  *Pista:* la primera pregunta de la parte 2: a quién le habla el mensaje y qué puede hacer.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Error 422» | «La ruta RN1234 no existe.» debajo del código, con lo cargado intacto |
| «Ocurrió un error. Intente nuevamente.» para todo | Un texto por estado: indisponible invita a reintentar; inesperado pide avisar, porque reintentar no lo arregla |
| «The Superficie field is required.» | «Elegí la superficie: pavimentada o no pavimentada.» |
| El panel busca «ruta» en el texto para saber qué campo marcar | La API dice el campo en `errors`; el panel no lee el texto |
| Los textos sueltos por la pantalla | Los textos en un archivo; los de las reglas, donde está la regla |
| «Tramo guardado» antes de que la API conteste | «Tramo RN99990040 guardado.» sólo con el 201, con el código que guardó la API ([T-N4.3.5](#t-n4-3-5)) |

**Antipatrones.** El código como mensaje (`DOC-UX`<!-- etapa 6: DOC-UX:L105 -->). El mensaje que culpa («Dato inválido») sin decir cuál ni por qué. El mensaje que borra: un error que vacía el formulario obliga a tipear todo de nuevo. La regla copiada en el panel para «mejorar el mensaje»: el día que la regla cambie en el centro, el panel dirá otra cosa. El aviso que nace junto con su texto: `MS-FV` pide, para el contenedor con `role="alert"`, «Keep the wrapper rendered even when there are no errors, so the live region exists before its content changes» («Display validation messages»); EJ-N4.3 deja su región siempre en la página (`Localidades.razor:L17`), y EJ-N4.10 también (parte 4). Que un lector de pantalla anuncie el aviso pide un navegador: SIN VERIFICAR.

**Puntos clave.**
- Cada mensaje de error dice qué pasó y qué hacer.
- El texto de una regla lo escribe quien la decide; el panel lo muestra en el campo que la API nombra.
- El texto del framework no llega a la persona: el panel pone el suyo.
- Un mensaje genérico suele ser una rama que falta en el flujo.

#### 7. Anexo

Plantilla comentada de un mensaje de error (una fila de la tabla de estados, columna «Texto exacto», o una entrada de `TextosDelAlta`):

| Parte | Pregunta que la completa |
| --- | --- |
| Qué pasó | ¿Qué no ocurrió, dicho con las palabras de la persona y no del servidor? («No se pudo guardar») |
| Por qué, si se sabe | ¿Qué causa puede entender la persona? («el servicio de tramos no responde») |
| Qué pasa con lo cargado | ¿Lo tipeado sigue? («Lo que cargaste sigue en el formulario») |
| Qué hacer | ¿Cuál es el paso siguiente, y quién lo da? («probá guardar de nuevo en unos minutos»; «avisale a quien administra el panel») |
| Dónde va | ¿Arriba, como aviso, o debajo del campo que lo causó? |
| Quién lo escribe | ¿El panel (estado de la pantalla, forma del pedido) o quien decide la regla (422)? |

**Lista de verificación.**
- [ ] Ningún mensaje tiene un código HTTP como única explicación.
- [ ] Cada mensaje de error dice qué pasó y qué hacer.
- [ ] Cada rechazo de una regla va debajo del campo que nombra la API, con lo cargado intacto.
- [ ] Ningún texto del framework en inglés llega a la pantalla.
- [ ] Las etiquetas de los campos son los nombres del diccionario del caso.
- [ ] Los textos del panel están en un solo archivo, y cada uno tiene su prueba con el texto exacto.

**Fuentes.**
- `DOC-UX` (completa en las «Fuentes» de [T-N4.2.1](#t-n4-2-1)): L105, L387.
- Lab-E2E.WebBlazor, revisión `1f02f40` (completa en las «Fuentes» de [T-N4.2.2](#t-n4-2-2)): `src/MovilidadUrbana.Web/Components/Pages/Localidades.razor` (L17, L202-L203) y `Components/Pages/Localidades.razor.cs` (L167).
- RFC 9110, *HTTP Semantics*, https://www.rfc-editor.org/rfc/rfc9110.html (consultada el 2026-12-09): §15.5.21.
- `MS-FV` (completa en las «Fuentes» de [T-N4.2.2](#t-n4-2-2)): «When validation runs», «Add validation through `EditContext`», «Display validation messages».
- `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/SALIDA.md` del repositorio de guías (corrida del 2026-12-09, `mcr.microsoft.com/dotnet/sdk:10.0.403` y `postgis/postgis:18-3.7`).
