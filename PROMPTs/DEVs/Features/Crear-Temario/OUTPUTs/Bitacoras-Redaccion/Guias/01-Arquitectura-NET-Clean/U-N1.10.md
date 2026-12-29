<a id="u-n1-10"></a>
## U-N1.10 El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios

Marca PPS: esencial (ejercita el punto 4 de la definición de terminado del Plan de Trabajo de la PPS, Anexo B: «el sistema completo levanta con contenedores desde cero») · opcional (servicios con clave, en [T-N1.10.3](#t-n1-10-3))

**Qué es.** En [U-N1.1](#u-n1-1) quedó una solución que compila. Pero una aplicación web no es sólo código que compila: alguien tiene que leer la configuración, crear los objetos que el alta del tramo necesita, abrir un puerto y quedarse esperando pedidos. Esta unidad responde quién hace ese trabajo antes del primer pedido, qué hace cada mitad de `Program.cs` y cómo le pide una clase a .NET un objeto que nadie construyó a mano. Se lee en dos bloques: el núcleo, acá, después de U-N1.1; el cierre, que registra por capa y detecta un ciclo de vida equivocado, después de [U-N1.3](#u-n1-3). El porqué de todo esto (la inversión de dependencias y el *composition root*) es de [U-N1.3](#u-n1-3); acá queda el cómo de .NET.

**Para quién.** El practicante (perfiles A, B y C) que arma el alta del tramo (E1) y tiene que demostrar que el sistema levanta en otra computadora (E4). Sirve igual con el método tradicional o con SDD (C1). Vale para la API y para el panel (C2): cada aplicación que arranca tiene su propio `Program.cs`. En el compromiso (C3), el arranque es el mismo desde el esqueleto de I1 hasta el final. E1 a E7 son los escenarios del caso; C1 a C5, sus contextos; I1, un incremento, y N2, el segundo núcleo de esta guía: los define el [marco de referencia](#mr-escenarios)<!-- etapa 6 --> ([contextos](#mr-contextos)<!-- etapa 6 -->, [núcleos](#mr-lectura)<!-- etapa 6 -->, [incrementos](#mr-incrementos)<!-- etapa 6 -->); en C1, el método es el tradicional o SDD ([líneas](#mr-lineas)).

**Qué deja.** Núcleo: en el `Program.cs` de EJ-N1.3, decir en qué mitad va cada línea y si su orden importa, y provocar y leer un error de registro. Cierre: registrar lo de cada capa en su proyecto y detectar un ciclo de vida equivocado antes de producción. Se comprueba con el punto 4 de la definición de terminado del Plan de Trabajo de la PPS (Anexo B): la historia «Fue revisada por un compañero —por los dos, cuando corresponde (Anexo D.3)— e integrada a la rama principal, y el sistema completo levanta con contenedores desde cero». Y con la pregunta de identificación de la unidad que fija el temario: dada una línea de `Program.cs`, decir en qué mitad va y qué pasa si se mueve<!-- etapa 6: ART §5.1.2, ficha de U-N1.10 -->. El `Program.cs` del alta completa, comentado línea por línea, se escribe en [T-N3.1.2](#t-n3-1-2)<!-- etapa 6 -->, parte 4, con EJ-N1.20.

**Qué hay que saber antes.**
- Núcleo: [U-N1.1](#u-n1-1) (guía 1, «Solución, proyecto, referencia y paquete»): qué es un proyecto y cómo se compila con `dotnet build`.
- Núcleo: del C# de [U-N1.0](#u-n1-0), la clase con su constructor, el `record`, el tipo genérico (`List<Tramo>`) y la expresión lambda (`t => t.Codigo == codigo`), que enseña [T-N1.0.2](#t-n1-0-2).
- Cierre: [U-N1.3](#u-n1-3) (guía 1, «Inversión e inyección»): la interfaz en el centro, el *composition root* y los tres ciclos de vida.
- Cierre: el método de extensión (un método `static` con `this` antes del primer parámetro), de [T-N1.0.2](#t-n1-0-2).
- Qué es HTTP, un pedido `GET` o `POST` y un código de respuesta (200, 201, 401, 422, 500) se da por sabido: lo usa todo el capítulo y ninguna unidad anterior lo enseña. El 201 y el 422 del alta se tratan en [U-N3.1](#u-n3-1)<!-- etapa 6 -->.
- Las rutas, los tramos y el alta del tramo se dan hechos en la historia HC-2 de [`Caso-De-Estudio.md`](../../01-Marco-De-Referencia/Caso-De-Estudio.md). Las reglas del alta se aprenden en [U-N1.4](#u-n1-4) y [U-N1.5](#u-n1-5); acá se usan sólo por lo que piden para trabajar.

**Ejemplo base.** Las ocho secciones usan el mismo ejemplo, EJ-N1.21. El núcleo mira sus versiones 1 y 2; el cierre, la 3. El cierre suma EJ-N1.22, que es la versión 2 con tres errores provocados.

**EJ-N1.21 (AC, con `SALIDA.md`).**
- **Qué demuestra.** La misma aplicación, el alta y la consulta de tramos en memoria, arrancada de tres maneras y con la misma salida. En la versión 1, `Program.cs` crea cada objeto con `new` y no hay contenedor de servicios. En la 2, `Program.cs` registra cada clase y el contenedor crea los objetos. En la 3, cada proyecto registra lo suyo y `Program.cs` sólo junta las capas. Entre la 1 y la 2 cambia sólo `Program.cs`: `Tramos.cs` es el mismo archivo.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; `curl`; red para el primer restore. No pide base: los tramos viven en una lista mientras la aplicación está levantada.
- **Resultado esperado.** El de la corrida del 2026-12-09: el build da 0 avisos y 0 errores (6 proyectos), y las tres versiones responden lo mismo a los seis pedidos de `pedidos.sh`: 200 con la lista vacía, 201 para `RN99990040`, tres 422 (código repetido, ruta `RN1234` inexistente, progresivas) y 200 con un tramo. `diff` entre las tres salidas: sin diferencias.
- **Dónde.** `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/` del repositorio de guías, con `README.md`, `pedidos.sh` y `SALIDA.md`. Revisión `aa7a889`. Corrida con `mcr.microsoft.com/dotnet/sdk:10.0.403` (runtime de ASP.NET Core 10.0.14).
- **Datos.** Los de la historia HC-2 del caso: las rutas `RN9999`, `RN9998` y `RH0001`; el tramo `RN99990040`, pavimentado, del km 20 al 31,5. Son ILUSTRATIVOS. Las reglas del alta son una versión reducida de las de la cadena (EJ-N1.13): acá importa el arranque, no el dominio. Por eso el ejemplo no valida la superficie, como sí lo hace el alta completa de [U-N1.5](#u-n1-5); sus pedidos usan sólo los dos valores del catálogo v1 del caso, `Pavimentada` y `NoPavimentada`.

Para correrlo sin instalar el SDK, desde la raíz del repositorio de guías (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Adentro del contenedor de Docker, o en la carpeta del ejemplo si se tiene el SDK:

```bash
dotnet build EJ-N1.21-Arranque-Tres-Versiones.slnx
cd src/EJ-N1.21.V1.AMano && dotnet run --no-build --urls http://localhost:5000
# en otra terminal, desde la carpeta del ejemplo:
./pedidos.sh
```

Se baja con Ctrl+C y se repite con `src/EJ-N1.21.V2.RegistrosSueltos` y con `src/EJ-N1.21.V3.Tramos.WebAPI`. Los seis pedidos, en `pedidos.sh`:

```bash
#!/bin/bash
# Los mismos seis pedidos contra cualquiera de las tres versiones. Uso: ./pedidos.sh [url base]
# Cada línea: el método y la ruta, la respuesta y, entre corchetes, el código HTTP.
B=${1:-http://localhost:5000}
p(){ printf '%s %s %s -> ' "$1" "$2" "${3:-}"; curl -s -X "$1" "$B$2" -H 'Content-Type: application/json' ${3:+-d "$3"} -w ' [%{http_code}]\n'; }
p GET /tramos
p POST /tramos '{"codigo":"RN99990040","superficie":"Pavimentada","desde":20,"hasta":31.5}'
p POST /tramos '{"codigo":"RN99990040","superficie":"Pavimentada","desde":20,"hasta":31.5}'
p POST /tramos '{"codigo":"RN12340010","superficie":"NoPavimentada","desde":0,"hasta":5}'
p POST /tramos '{"codigo":"rn99990050","superficie":"NoPavimentada","desde":31.5,"hasta":31.5}'
p GET /tramos
```

**Una palabra con dos sentidos.** En este capítulo aparecen dos «contenedores» que no tienen nada que ver. El **contenedor de Docker** es un proceso aislado que corre una imagen; acá sirve para no instalar el SDK. El **contenedor de servicios** es un objeto de .NET, dentro de la aplicación, que crea los objetos que las clases piden ([T-N1.10.3](#t-n1-10-3)). Cuando el texto dice «contenedor» a secas, es el de servicios.

**Temas.** Núcleo: [T-N1.10.1 El host y `WebApplication.CreateBuilder`](#t-n1-10-1) · [T-N1.10.2 Las dos mitades de `Program.cs`](#t-n1-10-2) · [T-N1.10.3 Registrar](#t-n1-10-3) · [T-N1.10.5 Resolver](#t-n1-10-5) · [T-N1.10.6 Configuración y opciones](#t-n1-10-6) · [T-N1.10.8 Si ya viste la inyección en Spring](#t-n1-10-8). Cierre: [T-N1.10.4 Registrar por interfaz y organizar por capa](#t-n1-10-4) · [T-N1.10.7 Diagnóstico](#t-n1-10-7)

<a id="t-n1-10-1"></a>
### T-N1.10.1 El host y `WebApplication.CreateBuilder`

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N1.21 (AC, ejemplo base del capítulo: versión 1); EJ-N1.3 (E: código existente; el arranque capturado es el de la versión en memoria del mismo laboratorio, con el SDK 10.0.400)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer el objeto que arma la aplicación antes del primer pedido, a crearlo con `WebApplication.CreateBuilder` y a leer lo que escribe al arrancar y al bajar.

**Qué se necesita.** [U-N1.1](#u-n1-1) (proyecto y `dotnet build`) y el C# de [U-N1.0](#u-n1-0): clase, constructor, `record` y lambda.

En un programa de consola, `Program.cs` hace su trabajo y termina. Una aplicación web no termina: tiene que cargar la configuración, preparar los objetos, abrir un puerto y quedarse atendiendo pedidos hasta que alguien la baje. Todo eso lo junta un solo objeto, el *host*, y `Program.cs` lo crea en su primera línea. Esta sección muestra esa línea, lo que el host escribe cuando arranca y por qué no es lo mismo que el servidor web. Lo que se hace entre `CreateBuilder` y `Run` es de [T-N1.10.2](#t-n1-10-2).

#### 2. Definición

**¿Qué objeto junta, antes del primer pedido, la configuración, el registro de mensajes, los objetos que la aplicación va a entregar y el servidor, y los arranca y los baja juntos?**

**Respuesta: el host, que en una aplicación web de .NET 10 se arma con `WebApplication.CreateBuilder(args)` y se construye con `builder.Build()`.**

Resuelve que todas esas piezas, que dependen unas de otras, arranquen y se detengan en orden. Microsoft lo define así: «A *host* is an object that encapsulates an application's resources», y nombra cuatro: la inyección de dependencias, el registro de mensajes (*logging*), la configuración y las implementaciones de `IHostedService`, que son tareas que arrancan con la aplicación. Y agrega: «By including all of the app's interdependent resources in a single object, the host enables control of application startup and graceful shutdown» ([Microsoft Learn, *.NET Generic Host in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/host/generic-host?view=aspnetcore-10.0)). **Qué no es:** el servidor web. El servidor que abre el puerto y recibe los pedidos HTTP es Kestrel, y el host lo arranca como una de sus tareas: «In a web app, one of the `IHostedService` implementations is a web service that starts an HTTP server implementation» (misma página). Tampoco es `Program.cs`: `Program.cs` es el archivo que crea el host; el host es el objeto que queda vivo mientras la aplicación corre.

**¿Qué línea crea ese objeto con todo lo de siempre ya cargado, sin que tenga que escribir una clase de arranque?**

**Respuesta: `var builder = WebApplication.CreateBuilder(args);`, que devuelve un `WebApplicationBuilder`; `builder.Build()` devuelve la `WebApplication`.**

Resuelve no escribir a mano lo que toda aplicación web necesita. Microsoft: `WebApplicationBuilder` y `WebApplication` «provide a streamlined way to configure and run web applications without a `Startup` class» (misma página). El *builder* trae tres cosas que el resto del capítulo usa: `builder.Configuration`, los valores de configuración ([T-N1.10.6](#t-n1-10-6)); `builder.Services`, la lista de lo que la aplicación va a poder entregar ([T-N1.10.3](#t-n1-10-3)); y `builder.Environment`, el entorno en que corre. `args` son los argumentos de la línea de órdenes, como `--urls http://localhost:5000`, que el host también lee. **Qué no es:** la clase `Startup` de las versiones viejas de ASP.NET Core, que la misma página da como lo que `WebApplicationBuilder` evita. Tampoco `Host.CreateDefaultBuilder`, el arranque anterior a `WebApplication`, que la misma página documenta y que, con `ConfigureWebHostDefaults`, también arma una web: «For an HTTP workload, call the `ConfigureWebHostDefaults` method after the `CreateDefaultBuilder` method». Hace un trabajo parecido, pero `Program.cs` de las plantillas web de .NET 10 usa `WebApplication.CreateBuilder` (`Program.cs:L7` de EJ-N1.3).

```mermaid
flowchart LR
  P["Program.cs<br/>WebApplication.CreateBuilder(args)"] --> B["builder<br/>Configuration · Services · Environment"]
  B -->|"builder.Build()"| A["app (el host construido)"]
  A -->|"app.Run()"| K["Kestrel escucha<br/>y atiende pedidos"]
```

El artefacto que deja esta sección es un `Program.cs` que arranca y se baja, y del que se sabe qué línea crea el host. La pregunta siguiente es qué se escribe entre esa línea y `app.Run()`, y en qué orden ([T-N1.10.2](#t-n1-10-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo se atiende porque el host dejó a Kestrel escuchando; sin `app.Run()` no hay pedido que llegue | C2: la API y el panel son dos aplicaciones, y cada una crea su host |
| E2 | No aplica por separado: el bacheo se atiende en el mismo host que el tramo | — |
| E3 | No aplica: la geometría se corrige desde QGIS, contra la base, sin pasar por el host de la API | — |
| E4 | En otra computadora, lo primero que se mira es lo que el host escribe al arrancar: «Now listening on», «Hosting environment» y «Content root path» dicen si levantó, en qué entorno y desde qué carpeta | C3: igual en todo el compromiso |
| E5, E6 · No aplica | La captura sin conexión y la revisión en oficina no agregan un host propio a esta guía; la app móvil tiene su propio arranque, que es de la guía 7 ([T-N13.2.1](#t-n13-2-1)<!-- etapa 6 -->) | C2: cliente MAUI |
| E7 | Antes de escribir código: la tarea «el sistema levanta» empieza por una aplicación vacía que arranca y se baja | C1: igual con B y con C |

#### 4. Ejemplos concretos

**EJ-N1.21, versión 1 (AC; ejemplo base del capítulo).** Demuestra un host que arranca, atiende el alta y la consulta, y se baja con Ctrl+C. Precondiciones y dónde: los del ejemplo base. El proyecto es una aplicación web vacía (`dotnet new web`); su `.csproj` usa el SDK `Microsoft.NET.Sdk.Web`, que trae ASP.NET Core sin otro paquete. Los tres archivos que se escriben a mano son `Program.cs`, `Tramos.cs` y `appsettings.json`.

`src/EJ-N1.21.V1.AMano/Program.cs`:

```csharp
// EJ-N1.21, versión 1: a mano y sin contenedor. Cada objeto propio lo crea este archivo con new.
var builder = WebApplication.CreateBuilder(args);

// Primera mitad: preparar. No se registra nada propio; las piezas se arman a mano.
string[] rutas = builder.Configuration.GetSection("Rutas:Conocidas").Get<string[]>() ?? [];
var tramos = new TramosEnMemoria();             // una sola, para toda la aplicación
var rutasConocidas = new RutasConocidas(rutas);

var app = builder.Build();

// Segunda mitad: lo que recorre cada pedido.
app.MapPost("/tramos", (AltaDeTramoRequest pedido) =>
{
    var alta = new AltaDeTramo(tramos, rutasConocidas);   // a mano, en cada pedido
    return Respuestas.DelAlta(alta.Ejecutar(pedido));
});

app.MapGet("/tramos", () =>
{
    var consulta = new ConsultaDeTramos(tramos);          // a mano, en cada pedido
    return consulta.Todos();
});

app.Run();
```

`MapPost` y `MapGet` publican una ruta HTTP: cuando llega un `POST` o un `GET` a `/tramos`, se ejecuta la lambda. El cuerpo JSON del `POST` llega como `AltaDeTramoRequest`. `[]` es una colección vacía: si la configuración no trae rutas, la lista queda vacía.

`src/EJ-N1.21.V1.AMano/Tramos.cs`, el mismo archivo en las versiones 1 y 2:

```csharp
// Las piezas del alta de un tramo. Este archivo es el mismo en las versiones 1 y 2:
// lo único que cambia entre ellas es Program.cs, es decir, quién crea estos objetos.
// Los datos y las reglas son los de la historia HC-2 del caso de estudio, simplificados (ILUSTRATIVO).

public record Tramo(string Codigo, string Superficie, decimal Desde, decimal Hasta);

public record AltaDeTramoRequest(string Codigo, string Superficie, decimal Desde, decimal Hasta);

public record ResultadoDelAlta(Tramo? Tramo, string? Error);

// Guarda los tramos mientras la aplicación está levantada (no hay base todavía).
public class TramosEnMemoria
{
    private readonly List<Tramo> _tramos = new();

    public bool Existe(string codigo) => _tramos.Any(t => t.Codigo == codigo);
    public void Agregar(Tramo tramo) => _tramos.Add(tramo);
    public IReadOnlyList<Tramo> Todos() => _tramos.ToList();
}

// Las rutas que existen. Las recibe ya leídas de la configuración.
public class RutasConocidas
{
    private readonly HashSet<string> _rutas;

    public RutasConocidas(IEnumerable<string> rutas) => _rutas = rutas.ToHashSet();

    public bool Existe(string ruta) => _rutas.Contains(ruta);
}

// El caso de uso: las reglas del alta. Necesita las dos piezas de arriba y no sabe quién las crea.
public class AltaDeTramo
{
    private readonly TramosEnMemoria _tramos;
    private readonly RutasConocidas _rutas;

    public AltaDeTramo(TramosEnMemoria tramos, RutasConocidas rutas)
    {
        _tramos = tramos;
        _rutas = rutas;
    }

    public ResultadoDelAlta Ejecutar(AltaDeTramoRequest pedido)
    {
        var codigo = pedido.Codigo.Trim().ToUpperInvariant();
        var ruta = codigo.Length >= 6 ? codigo[..6] : codigo;

        if (!_rutas.Existe(ruta))
            return new ResultadoDelAlta(null, $"La ruta {ruta} no existe.");
        if (_tramos.Existe(codigo))
            return new ResultadoDelAlta(null, $"El código {codigo} ya existe.");
        if (pedido.Hasta <= pedido.Desde)
            return new ResultadoDelAlta(null, "La progresiva de destino tiene que ser mayor que la de origen.");

        var tramo = new Tramo(codigo, pedido.Superficie, pedido.Desde, pedido.Hasta);
        _tramos.Agregar(tramo);
        return new ResultadoDelAlta(tramo, null);
    }
}

// La consulta: devuelve los tramos registrados.
public class ConsultaDeTramos
{
    private readonly TramosEnMemoria _tramos;

    public ConsultaDeTramos(TramosEnMemoria tramos) => _tramos = tramos;

    public IReadOnlyList<Tramo> Todos() => _tramos.Todos();
}

// Traduce el resultado del alta a una respuesta HTTP: 201 si se registró, 422 si una regla la rechazó.
public static class Respuestas
{
    public static IResult DelAlta(ResultadoDelAlta resultado) =>
        resultado.Tramo is not null
            ? Results.Created($"/tramos/{resultado.Tramo.Codigo}", resultado.Tramo)
            : Results.UnprocessableEntity(new { error = resultado.Error });
}
```

`src/EJ-N1.21.V1.AMano/appsettings.json`:

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  },
  "AllowedHosts": "*",
  "Rutas": {
    "Conocidas": [ "RN9999", "RN9998", "RH0001" ]
  }
}
```

Resultado esperado, de la corrida del 2026-12-09 (`SALIDA.md`, paso 2): los seis pedidos responden 200, 201, 422, 422, 422 y 200, y el host escribe al arrancar y al bajar:

```text
info: Microsoft.Hosting.Lifetime[14]
      Now listening on: http://localhost:5000
info: Microsoft.Hosting.Lifetime[0]
      Application started. Press Ctrl+C to shut down.
info: Microsoft.Hosting.Lifetime[0]
      Hosting environment: Production
info: Microsoft.Hosting.Lifetime[0]
      Content root path: /repo/Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/src/EJ-N1.21.V1.AMano
info: Microsoft.Hosting.Lifetime[0]
      Application is shutting down...
```

La última línea sale al apretar Ctrl+C: el host baja ordenado. Antes de esas líneas aparece un aviso, `Overriding HTTP_PORTS '8080' and HTTPS_PORTS ''. Binding to values defined by URLS instead 'http://localhost:5000'.`: la imagen de Docker fija el puerto 8080 y `--urls` lo reemplaza. Fuera de Docker no se corrió: si el aviso aparece ahí queda SIN VERIFICAR. El entorno es Production porque nadie fijó `ASPNETCORE_ENVIRONMENT` y la carpeta no trae `launchSettings.json` ([T-N1.10.6](#t-n1-10-6)).

**EJ-N1.3 (E).** El `Program.cs` de la API del laboratorio de la guía de arquitectura. De él, esta sección usa la línea 7, `var builder = WebApplication.CreateBuilder(args);`, la línea 20, `var app = builder.Build();`, y la 32, `app.Run();`. Lo que hay entre ellas es de [T-N1.10.2](#t-n1-10-2). El laboratorio no versiona una captura del arranque de esta versión, la que usa SQLite. Sí versiona la del arranque de la versión en memoria del mismo laboratorio (`capturas/L13-arranque.txt`, SDK 10.0.400, en Development), que tiene otro `Program.cs`, sin SQLite ni `EnsureDatabaseCreated`: muestra las mismas líneas de `Microsoft.Hosting.Lifetime`, con «Hosting environment: Development» y la API en `http://127.0.0.1:5180`. Dónde: [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público), `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/MyProject/src/Backend/MyProject.WebAPI/Program.cs`, revisión `19fa5b9`; la captura, en `…/Dot-NET-Arquitectura-Lab/capturas/L13-arranque.txt`, de la misma revisión (el archivo cambió por última vez en `203ebd7`).

#### 5. Preguntas guía

- Corrés la API en otra computadora y no responde. ¿Qué tres líneas del registro del host mirás primero, y qué te dice cada una?
  - *Pista:* lo que el host escribe al arrancar, en [T-N1.10.1, parte 4](#t-n1-10-1), y la primera fila de la parte 6.
- En `Program.cs` de la versión 1, ¿qué líneas corren una sola vez al arrancar, y cuáles corren en cada pedido?
  - *Pista:* los comentarios del `Program.cs` de la versión 1, en [T-N1.10.1, parte 4](#t-n1-10-1), y el «Qué no es» de [T-N1.10.2, parte 2](#t-n1-10-2).
- Te muestran un `Program.cs` con una clase `Startup` y un método `ConfigureServices`. ¿Es otra forma de crear el host o otra cosa? ¿Dónde lo comprobás?
  - *Pista:* el «Qué no es» de la segunda respuesta de [T-N1.10.1, parte 2](#t-n1-10-1) y la página que cita, en «Fuentes».
- ¿Cuándo no aplica? En un programa de consola que hace su trabajo y termina no hace falta un host web: alcanza con instrucciones de nivel superior, como el `Program.cs` de EJ-N1.1 ([T-N1.1.2](#t-n1-1-2)). Si el programa no atiende pedidos ni corre tareas de fondo, el host sólo agrega piezas.
  - *Pista:* la definición del host en [T-N1.10.1, parte 2](#t-n1-10-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «La API no anda» | «El host escribió "Now listening on: http://localhost:5000" y "Hosting environment: Production"; el pedido no llega a ese puerto» |
| «El host es Kestrel» | «El host arranca a Kestrel como una de sus tareas; también tiene la configuración, el registro y los servicios» |
| Bajar la API matando el proceso y concluir que «se cortó» | Ctrl+C y leer «Application is shutting down...»: el host bajó ordenado |

**Antipatrones.** Confundir `Program.cs` (el archivo) con el host (el objeto que queda vivo). Leer sólo el código de salida y no lo que el host escribe. Copiar un `Program.cs` con clase `Startup` de una guía vieja sin saber que .NET 10 ya no la pide.

**Puntos clave.**
- El host junta configuración, registro, servicios y servidor, y los arranca y baja juntos.
- `WebApplication.CreateBuilder(args)` crea el *builder*; `Build()` crea la aplicación; `Run()` la deja atendiendo.
- Lo que el host escribe al arrancar dice si levantó, en qué entorno y desde qué carpeta.

#### 7. Anexo

Plantilla comentada del esqueleto mínimo de `Program.cs`:

```csharp
// ¿Qué configuración, servicios y entorno necesita esta aplicación? Todo eso cuelga del builder.
var builder = WebApplication.CreateBuilder(args);

// … primera mitad (T-N1.10.2): registrar

// ¿Está todo registrado? Desde acá, la lista de servicios queda cerrada.
var app = builder.Build();

// … segunda mitad (T-N1.10.2): el camino de cada pedido

// ¿Qué pasa al bajar? El host espera Ctrl+C y baja ordenado.
app.Run();
```

| Línea | Pregunta que la completa |
| --- | --- |
| `CreateBuilder(args)` | ¿Qué argumentos de la línea de órdenes tiene que poder leer el arranque? |
| `Build()` | ¿Terminé de decir qué entrega la aplicación? |
| `Run()` | ¿Qué tiene que quedar atendiendo hasta que alguien la baje? |

**Lista de verificación.**
- [ ] `Program.cs` tiene una sola llamada a `CreateBuilder`, una a `Build` y una a `Run`, en ese orden.
- [ ] Al arrancar, el registro muestra «Now listening on», «Hosting environment» y «Content root path».
- [ ] Con Ctrl+C, el registro muestra «Application is shutting down...».

**Fuentes.** Microsoft Learn, *.NET Generic Host in ASP.NET Core*, https://learn.microsoft.com/en-us/aspnet/core/fundamentals/host/generic-host?view=aspnetcore-10.0 (consultada el 2026-12-09; actualizada el 2026-12-03). Lab-Documentos, repositorio público, revisión `19fa5b9`: https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/MyProject/src/Backend/MyProject.WebAPI/Program.cs y https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L13-arranque.txt. `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/SALIDA.md` del repositorio de guías (revisión `aa7a889`). Plan de Trabajo de la PPS, Anexo B, «Definición de terminado», punto 4.

<a id="t-n1-10-2"></a>
### T-N1.10.2 Las dos mitades de `Program.cs`

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N1.21 (AC, versión 1: ver [T-N1.10.1](#t-n1-10-1)); EJ-N1.3 (E, ver [T-N1.10.1](#t-n1-10-1)); EJ-N1.22 (AC, su tercer caso: se presenta acá y se estudia entero en [U-N3.4](#u-n3-4))

#### 1. Resumen ejecutivo

**Qué se aprende.** A partir cualquier `Program.cs` en dos mitades con una sola línea de referencia, `builder.Build()`, y a decir de cada línea si prepara algo o arma el camino de los pedidos, y si su orden importa.

**Qué se necesita.** [T-N1.10.1](#t-n1-10-1): qué crea `CreateBuilder` y qué hace `Run`.

`Program.cs` parece un guion que se lee de arriba abajo, y lo es, pero corre una sola vez: al arrancar. Lo que corre en cada pedido es otra cosa, una cadena de piezas que `Program.cs` arma y deja lista. La línea `var app = builder.Build();` separa las dos tareas: antes se dice qué objetos va a poder entregar la aplicación; después, por qué piezas pasa cada pedido. En la primera mitad el orden casi nunca cambia el resultado; en la segunda, el orden es el resultado. Esta sección da la regla, la aplica al `Program.cs` de EJ-N1.3 y muestra un caso medido en que mover dos líneas cambia la respuesta.

#### 2. Definición

**¿Qué parte de `Program.cs` dice qué objetos va a poder entregar la aplicación, y cuál dice por dónde pasa cada pedido?**

**Respuesta: lo que va antes de `builder.Build()` registra servicios en `builder.Services`; lo que va después arma el *pipeline*, la cadena de piezas que recorre cada pedido.**

Resuelve dónde poner cada línea nueva. En la versión 1 de EJ-N1.21, la primera mitad (líneas 4 a 7) prepara las piezas y la segunda (líneas 11 a 22) publica las rutas. En EJ-N1.3, la primera mitad son las líneas 9 a 18, y la segunda, de la 24 a la 31<!-- etapa 6: ART §5.1.2, T-N1.10.2 -->. **Qué no es:** un guion que corre en cada pedido. Todas las líneas de `Program.cs` corren una vez, al arrancar; lo que corre en cada pedido es lo que esas líneas dejaron armado. En la versión 1 se ve: `new TramosEnMemoria()` (línea 6) corre una sola vez, y por eso el segundo alta de `RN99990040` choca con el primero y recibe 422, «El código RN99990040 ya existe.» (`SALIDA.md`, paso 2). En cambio, el `new AltaDeTramo(...)` de la línea 14 está dentro de la lambda: corre en cada `POST`.

**¿Cómo se llama cada pieza de esa cadena, y quién decide en qué orden actúan?**

**Respuesta: cada pieza es un *middleware*, y actúan en el orden en que `Program.cs` las agrega.**

Microsoft lo define: «Middleware is software that's assembled into an app pipeline to handle requests and responses», y cada middleware «Chooses whether to pass the request to the next middleware in the pipeline» y «Can perform work before and after the next middleware». Sobre el orden: «The order that middleware appears in the app's `Program` file defines the order in which middleware are invoked on a request with the reverse order for the response», y ese orden «can be critical for security, performance, and functionality» ([Microsoft Learn, *ASP.NET Core middleware*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/middleware/?view=aspnetcore-10.0)). Los `Map…` (`MapPost`, `MapGet`, `MapControllers`) publican los *endpoints*: el final del camino, el código que responde una ruta. **Qué no es:** el registro de servicios. `AddAuthentication()` (primera mitad) deja disponible la autenticación; `UseAuthentication()` (segunda mitad) la pone en el camino de los pedidos. Las dos se escriben y no se reemplazan. En la primera mitad, el orden de dos registros de tipos distintos no cambia lo que se entrega, porque nada se crea hasta que alguien lo pide (criterio de esta guía: las versiones 2 y 3 de EJ-N1.21 registran el alta antes y después de lo que el alta pide, y responden lo mismo). Lo que sí está documentado es el caso en que dos líneas registran lo mismo: gana la segunda ([T-N1.10.3](#t-n1-10-3)).

```mermaid
flowchart TB
  subgraph Arranque["Program.cs: corre una vez, al arrancar"]
    direction TB
    C["CreateBuilder(args)"] --> R["Primera mitad: builder.Services.Add…<br/>qué objetos se pueden entregar"]
    R --> B["builder.Build()"]
    B --> U["Segunda mitad: app.Use… y app.Map…<br/>el camino de cada pedido, en orden"]
    U --> RUN["app.Run()"]
  end
  P(["Cada pedido"]) --> M1["middleware 1"] --> M2["middleware 2"] --> E["endpoint"]
```

El artefacto de esta sección es un `Program.cs` con cada línea asignada a su mitad. La pregunta siguiente es qué se escribe exactamente en la primera: cómo se le dice a .NET qué objeto entregar ([T-N1.10.3](#t-n1-10-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo pasa por el camino de la segunda mitad; si el `MapPost` del alta pide autorización, la autenticación tiene que estar antes en ese camino | C2: el panel tiene su propio `Program.cs` y su propia segunda mitad |
| E2 | Mismo camino que E1: el bacheo agrega un endpoint en la segunda mitad y sus servicios en la primera | — |
| E3 | No aplica: QGIS escribe en la base sin pasar por el pipeline de la API | — |
| E4 | Si una línea de la segunda mitad depende del entorno (`if (app.Environment.IsDevelopment())`, EJ-N1.3, líneas 26 a 29), la misma aplicación arma un camino distinto en otra computadora con otro entorno | C3: igual en todo el compromiso |
| E5, E6 · No aplica | No agregan un `Program.cs` propio a esta guía | — |
| E7 | Al partir la tarea «el sistema levanta», cada servicio nuevo es una línea en la primera mitad, y cada ruta o filtro, una en la segunda | C1: igual con B y con C |

En C1, B frente a C: con SDD, la constitución puede fijar qué va en cada mitad y en qué orden, y se verifica igual, leyendo `Program.cs`<!-- etapa 6: ART §5.1.2, U-N1.10, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N1.21, versión 1 (AC; ver [T-N1.10.1](#t-n1-10-1)).** De él, esta sección usa la partición: líneas 4 a 7, primera mitad; línea 9, `Build()`; líneas 11 a 22, segunda mitad; línea 24, `Run()`. Y el 422 del segundo alta, que prueba que `TramosEnMemoria` se creó una sola vez, al arrancar (`SALIDA.md`, paso 2).

**EJ-N1.3 (E; ver [T-N1.10.1](#t-n1-10-1)).** Demuestra las dos mitades en una API con controladores y base. No se copia: se lee línea por línea, en [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público), `…/MyProject/src/Backend/MyProject.WebAPI/Program.cs`, revisión `19fa5b9`.

| Líneas | Qué dice | Mitad | ¿Importa el orden? |
| --- | --- | --- | --- |
| 7 | `var builder = WebApplication.CreateBuilder(args);` | crea el host ([T-N1.10.1](#t-n1-10-1)) | Va primero |
| 9 a 12 | `AddControllers()`, `AddOpenApi()`, `AddProblemDetails()`, `AddExceptionHandler<DomainExceptionHandler>()` | primera: registros del framework | No entre ellas |
| 14 | comentario: «Composition root: cambió la implementación del repositorio; Domain y Application no se tocaron.» | — | — |
| 15 a 18 | `AddInfrastructure(...)` y tres `AddScoped<…Handler>()` | primera: registros propios | No entre ellas |
| 20 | `var app = builder.Build();` | la línea que separa | Después de todo registro |
| 22 | `app.Services.EnsureDatabaseCreated();` | ninguna de las dos: corre una vez, al arrancar, y crea la base | Después de `Build()`, porque pide un servicio ya construido |
| 24 | `app.UseExceptionHandler();` | segunda: middleware | Sí: va primero para atrapar los errores de lo que sigue |
| 26 a 29 | `if (app.Environment.IsDevelopment()) { app.MapOpenApi(); }` | segunda: un endpoint que sólo existe en Development | — |
| 31 | `app.MapControllers();` | segunda: los endpoints de los controladores | Al final del camino |
| 32 | `app.Run();` | arranca | Última |

La línea 24 sigue la regla de Microsoft: «Exception-handling delegates should be called early in the pipeline, so they can catch exceptions that occur in later stages of the pipeline» ([*ASP.NET Core middleware*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/middleware/?view=aspnetcore-10.0)). La línea 22 es una salvedad: crear la base al arrancar con `EnsureCreated` es lo que [T-N2.3.3](#t-n2-3-3)<!-- etapa 6 --> desaconseja, y el propio laboratorio lo avisa: «En un proyecto real se usan migraciones» (`…/MyProject.Infrastructure/DependencyInjection.cs:L18`).

**Mover dos líneas de la segunda mitad cambia la respuesta: lo midió EJ-N1.22 (AC, con `SALIDA.md`).** EJ-N1.22 es la versión 2 de EJ-N1.21 con un dato más, quién hizo el alta, y con tres errores que se provocan cambiando una línea; se estudia entero en el cierre ([T-N1.10.7](#t-n1-10-7)). Para saber quién pide, el ejemplo lee un encabezado del pedido, `X-Usuario`: es una autenticación de juguete (ILUSTRATIVA, no es seguridad). `ana` y `beto` son dos usuarios inventados que mandan ese encabezado; un pedido sin él no tiene usuario, y el alta le responde 401, «no autenticado». Su tercer caso invierte `app.UseAuthentication()` y `app.UseAuthorization()`. Compila con 0 errores y la aplicación arranca, pero `ana` y `beto`, que mandan su usuario, reciben 401, en Development y en Production (`Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md`, paso 5). La autorización mira al usuario antes de que la autenticación lo arme. Microsoft fija ese orden para la autorización: «Immediately after the authentication middleware» (*ASP.NET Core middleware*, tabla «Built-in middleware»). El caso se estudia entero en [U-N3.4](#u-n3-4)<!-- etapa 6 -->, cuando hay identidad de verdad. Acá alcanza con lo que muestra: el orden de la segunda mitad no es estética.

#### 5. Preguntas guía

- En el `Program.cs` de EJ-N1.3, ¿qué línea moverías de lugar sin cambiar nada, y cuál no? Decí por qué en cada caso.
  - *Pista:* la columna «¿Importa el orden?» de la tabla de EJ-N1.3, en [T-N1.10.2, parte 4](#t-n1-10-2).
- Agregás un registro nuevo después de `builder.Build()`. ¿En qué mitad quedó, y por qué está mal?
  - *Pista:* la primera respuesta de [T-N1.10.2, parte 2](#t-n1-10-2). Qué hace .NET con ese registro al correr no se midió en la guía.
- Un compañero dice que `Program.cs` «corre en cada pedido». ¿Qué salida de EJ-N1.21 le mostrás para discutirlo?
  - *Pista:* el 422 del segundo alta, en [T-N1.10.2, parte 4](#t-n1-10-2).
- ¿Cuándo no aplica? En un programa de consola sin host, como el `Paso2` de EJ-N1.2, no hay pipeline: hay registros y llamadas directas, y la segunda mitad no existe ([T-N1.10.3](#t-n1-10-3)).
  - *Pista:* `Paso2` de EJ-N1.2, en [T-N1.10.3, parte 4](#t-n1-10-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Puse `UseAuthorization()` donde había lugar» | «`UseAuthorization()` va inmediatamente después de `UseAuthentication()`: la autorización necesita al usuario ya armado» |
| Registros y `Use…` mezclados alrededor de `Build()` | Todo `builder.Services.Add…` antes de `Build()`; todo `app.Use…` y `app.Map…` después |
| «`AddAuthentication` ya pone la autenticación» | «`AddAuthentication` la registra; `UseAuthentication` la pone en el camino» |

**Antipatrones.** Leer `Program.cs` como si corriera en cada pedido. Poner lógica del alta dentro de `Program.cs` en vez de en su clase. Reordenar la segunda mitad «para que quede prolijo».

**Puntos clave.**
- `builder.Build()` parte `Program.cs` en dos: antes se registra, después se arma el camino de cada pedido.
- Todo `Program.cs` corre una vez; lo que corre por pedido es el middleware y el endpoint.
- En la segunda mitad, el orden es el comportamiento.

#### 7. Anexo

Plantilla comentada de `Program.cs` con sus dos mitades:

```csharp
var builder = WebApplication.CreateBuilder(args);

// PRIMERA MITAD · ¿Qué objetos tiene que poder entregar la aplicación? (T-N1.10.3)
// builder.Services.Add…();   ¿del framework o propio? ¿qué vida tiene? (T-N1.3.3)

var app = builder.Build();

// SEGUNDA MITAD · ¿Por qué piezas pasa cada pedido, y en qué orden?
// app.UseExceptionHandler();   ¿atrapa los errores de todo lo que sigue? Entonces va primero.
// app.UseAuthentication();     ¿quién sos?
// app.UseAuthorization();      ¿qué podés? Inmediatamente después de la anterior.
// app.Map…();                  ¿qué ruta responde qué código?

app.Run();
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Cada `Add…` | ¿Qué clase o grupo de clases tiene que poder entregar la aplicación? |
| Cada `Use…` | ¿Qué tiene que pasarle a todo pedido antes de llegar a su endpoint, y antes o después de qué? |
| Cada `Map…` | ¿Qué ruta y qué método HTTP atiende, y qué servicio pide? |

**Lista de verificación.**
- [ ] Ningún `builder.Services.Add…` aparece después de `builder.Build()`.
- [ ] El manejador de excepciones es el primer `Use…`.
- [ ] `UseAuthorization()` va inmediatamente después de `UseAuthentication()`.
- [ ] Cada línea de la segunda mitad que depende del entorno está a la vista, en un `if`.

**Fuentes.** Microsoft Learn, *ASP.NET Core middleware*, https://learn.microsoft.com/en-us/aspnet/core/fundamentals/middleware/?view=aspnetcore-10.0 (consultada el 2026-12-09; actualizada el 2026-12-03). Lab-Documentos, repositorio público, revisión `19fa5b9`: `…/MyProject.WebAPI/Program.cs` ([T-N1.10.1](#t-n1-10-1)) y https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs. `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md` del repositorio de guías (revisión `aa7a889`).

<a id="t-n1-10-3"></a>
### T-N1.10.3 Registrar

Marca PPS: esencial (registrar) · opcional (servicios con clave) · Escenarios: E1, E4 · Ejemplos: EJ-N1.21 (AC, versión 2; ejemplo base del capítulo); EJ-N1.2 (E\*: código existente, salida capturada el 2026-12-09)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decirle a .NET, en la primera mitad de `Program.cs`, qué objetos tiene que poder entregar, de qué clase y por cuánto tiempo, sin escribir el `new` de ninguno.

**Qué se necesita.** [T-N1.10.2](#t-n1-10-2) (la primera mitad) y la clase con constructor de [U-N1.0](#u-n1-0).

En la versión 1, `Program.cs` crea cada pieza con `new` y se la pasa a la siguiente: sabe qué necesita cada clase y en qué orden crearlas. Con dos clases alcanza; con veinte, `Program.cs` se vuelve una lista de `new` que hay que tocar cada vez que un constructor cambia. La versión 2 hace otra cosa: anota en una lista qué clases se pueden pedir y deja que .NET las cree. Esa anotación es registrar. Esta sección muestra las tres formas de registrar un tipo concreto (por tipo, por instancia y con clave), qué pasa si se registra dos veces lo mismo y qué pasa si falta un registro. Por interfaz y por capa se registra en el cierre ([T-N1.10.4](#t-n1-10-4)), después de [U-N1.3](#u-n1-3).

#### 2. Definición

**¿Qué le digo de antemano a .NET para que, cuando una clase pida un objeto, se lo entregue sin que yo escriba el `new`?**

**Respuesta: lo registro como servicio en `builder.Services`, con un método `Add…` que dice la clase y cuánto vive: `builder.Services.AddScoped<AltaDeTramo>();`.**

Resuelve que `Program.cs` deje de saber cómo se arma cada objeto. Un **servicio**, en esta jerga, es cualquier objeto que el contenedor entrega; no tiene que ver con un servicio web. `builder.Services` es la lista de servicios (un `IServiceCollection`), y `builder.Build()` la convierte en el **contenedor de servicios**: «ASP.NET Core provides a built-in service container, `IServiceProvider`» ([Microsoft Learn, *Dependency injection in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/dependency-injection?view=aspnetcore-10.0)). El nombre del método dice la vida del objeto: `AddSingleton`, uno para toda la aplicación; `AddScoped`, uno por pedido; `AddTransient`, uno nuevo cada vez que se pide. Cuál elegir y por qué es de [T-N1.3.3](#t-n1-3-3). **Qué no es:** crear el objeto. Registrar no ejecuta ningún constructor; el contenedor crea el objeto cuando alguien lo pide, y también lo descarta (*dispose*): «The dependency is created and disposed by the service container» (misma página). Tampoco es el contenedor de Docker (ver la apertura del capítulo).

**¿Y si el objeto ya lo tengo creado, porque necesita un dato que el contenedor no conoce?**

**Respuesta: lo registro por instancia: `builder.Services.AddSingleton(new RutasConocidas(rutas));`.**

Resuelve el caso de una clase cuyo constructor pide algo que no es un servicio: acá, la lista de rutas leída de la configuración. Registrar por tipo (`AddSingleton<TramosEnMemoria>()`) le deja la creación al contenedor; registrar por instancia le entrega un objeto ya creado. **Qué no es:** lo mismo con otra sintaxis. Con la instancia, «The service instances aren't created by the service container» y «The framework doesn't dispose of the services automatically»: descartarla queda a cargo de quien la creó (misma página, «Services not created by the service container»). Por eso la instancia va siempre con `AddSingleton`: hay una sola.

**¿Qué pasa si dos líneas registran lo mismo?**

**Respuesta: al pedirlo, gana el último registro; `TryAdd…` registra sólo si no había otro.**

Microsoft: la segunda llamada a `AddSingleton` con el mismo tipo «overrides the previous one when resolved as `IMyDependency` and adds to the previous one when multiple services are resolved via `IEnumerable<IMyDependency>`» (*Dependency injection in ASP.NET Core*, «Service registration methods»). La variante `TryAdd{LIFETIME}` registra «only if there isn't already an implementation registered» ([Microsoft Learn, *Service registration*](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/service-registration)<!-- etapa 6: citada en ART §5.1.2 -->). Este capítulo no corrió un registro doble: el comportamiento es el documentado. **Qué no es:** un error. Registrar dos veces no falla al compilar ni al arrancar; el resultado depende de cómo se pida.

**¿Cómo registra el framework sus propias piezas sin que yo tenga que saber cuáles son?**

**Respuesta: con un método `Add{GRUPO}` por función: `AddControllers()`, `AddAuthentication()`, `AddOpenApi()`.**

Microsoft lo da como convención: «use a single `Add{GROUP NAME}` extension method to register all of the services required by a framework feature» (*Dependency injection in ASP.NET Core*, «Register groups of services with extension methods»). Las líneas 9 a 12 de EJ-N1.3 son cuatro de esos. **Qué no es:** magia del framework: cada `Add…` es un método de extensión ([T-N1.0.2](#t-n1-0-2)) que hace los mismos `AddScoped` y `AddSingleton` que vos. El cierre escribe uno propio por capa ([T-N1.10.4](#t-n1-10-4)).

**(Opcional) ¿Cómo pido una de dos implementaciones registradas para lo mismo?**

**Respuesta: con servicios con clave: `AddKeyedSingleton<T, Impl>("clave")` al registrar y `[FromKeyedServices("clave")]` al pedir.**

Microsoft: «*Keyed services* registers and retrieves services using keys» (*Dependency injection in ASP.NET Core*, «Keyed services»). Sirve cuando hay dos implementaciones vivas a la vez y cada consumidor elige una. **Qué no es:** la forma de cambiar de implementación entre desarrollo y producción; para eso alcanza con registrar otra ([T-N1.10.4](#t-n1-10-4)). El caso de estudio no tiene dos implementaciones a la vez: el tema queda sin ejemplo propio.

El artefacto de esta sección es la primera mitad de `Program.cs` con un registro por clase. La pregunta siguiente es cómo llega cada objeto registrado a la clase que lo necesita ([T-N1.10.5](#t-n1-10-5)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo funciona porque `AltaDeTramo`, `TramosEnMemoria` y `RutasConocidas` están registrados; si falta uno, el alta no se puede crear | C2: el panel registra lo suyo en su propio `Program.cs` |
| E2 | El bacheo suma sus registros en la misma primera mitad | — |
| E3 | No aplica: QGIS no usa el contenedor de la API | — |
| E4 | En otra computadora, un registro que falta aparece al arrancar o en el primer pedido, según el entorno ([T-N1.10.7](#t-n1-10-7)) | C3: igual en todo el compromiso |
| E5, E6 · No aplica | No registran servicios en esta guía; la app móvil registra en su `MauiProgram` (guía 7) | C2: cliente MAUI |
| E7 | Al partir una tarea, cada clase nueva que otra pide en su constructor es un registro más | C1: igual con B y con C |

En C1 no hay diferencia de contenido. Con C, la constitución puede fijar qué vida tiene cada tipo de clase, y se verifica leyendo la primera mitad.

#### 4. Ejemplos concretos

**EJ-N1.21, versión 2 (AC; ejemplo base del capítulo).** Demuestra el mismo arranque de la versión 1, pero con el contenedor creando los objetos. Precondiciones y dónde: los del ejemplo base. `Tramos.cs` y `appsettings.json` son los de la versión 1 ([T-N1.10.1](#t-n1-10-1)); el único archivo nuevo es `Program.cs`.

`src/EJ-N1.21.V2.RegistrosSueltos/Program.cs`:

```csharp
// EJ-N1.21, versión 2: con registros sueltos. Program.cs ya no llama a new para las piezas
// del alta: le dice al contenedor qué entregar, y el contenedor las crea cuando alguien las pide.
var builder = WebApplication.CreateBuilder(args);

// Primera mitad: registrar.
string[] rutas = builder.Configuration.GetSection("Rutas:Conocidas").Get<string[]>() ?? [];
builder.Services.AddSingleton(new RutasConocidas(rutas));   // por instancia: ya viene creada
builder.Services.AddSingleton<TramosEnMemoria>();            // por tipo: una sola, para toda la aplicación
builder.Services.AddScoped<AltaDeTramo>();                   // por tipo: una por pedido
builder.Services.AddScoped<ConsultaDeTramos>();

var app = builder.Build();

// Segunda mitad: lo que recorre cada pedido. Los parámetros que son servicios registrados
// los entrega el contenedor; el pedido (el JSON) llega del cuerpo.
app.MapPost("/tramos", (AltaDeTramoRequest pedido, AltaDeTramo alta) =>
    Respuestas.DelAlta(alta.Ejecutar(pedido)));

app.MapGet("/tramos", (ConsultaDeTramos consulta) => consulta.Todos());

app.Run();
```

Resultado esperado, de la corrida del 2026-12-09: los mismos seis códigos que la versión 1, y `diff` entre las dos salidas sin diferencias (`SALIDA.md`, pasos 3 y 5). `TramosEnMemoria` es Singleton: por eso el segundo alta de `RN99990040` choca con el primero, igual que en la versión 1. `AltaDeTramo` es Scoped: se crea una por pedido, como el `new` de la línea 14 de la versión 1.

**EJ-N1.2 (E\*: código existente, salida capturada).** Demuestra lo mismo en un programa de consola, sin host: `Paso0` crea el detalle con `new` dentro de la regla; `Paso1` lo arma a mano en `Program.cs`; `Paso2` registra en un `ServiceCollection` y deja que el contenedor haga los `new`. De `Paso2/Program.cs`, esta sección usa las líneas 3 a 8:

```csharp
var services = new ServiceCollection();
services.AddSingleton<IAlmacenDeProductos, ArchivoDeTexto>();   // «cuando pidan la interfaz, entregá esto»
services.AddTransient<AltaDeProducto>();

using var provider = services.BuildServiceProvider();
var alta = provider.GetRequiredService<AltaDeProducto>();       // el contenedor hace los new
```

La línea 5 registra por tipo, como la versión 2 del alta del tramo. La línea 4 registra por interfaz, que es del cierre ([T-N1.10.4](#t-n1-10-4)). Fuera de ASP.NET Core, la consola necesita el paquete `Microsoft.Extensions.DependencyInjection` (10.0.12, fijado en el `.csproj` del paso; publicada en nuget.org el 2026-09-08, https://www.nuget.org/packages/Microsoft.Extensions.DependencyInjection/10.0.12). En una aplicación web no hace falta sumarlo: el SDK `Microsoft.NET.Sdk.Web` ya trae ASP.NET Core (la versión 2 de EJ-N1.21 no pide ningún paquete), y `builder.Services` es la lista de registros, una `IServiceCollection`, que la aplicación recibe ya cargada: «Initially, the `IServiceCollection` has services defined by the framework depending on how the host was configured» (*Dependency injection in ASP.NET Core*, «Framework-provided services»). Resultado de la corrida del 2026-12-09: los tres pasos escriben `Mate;3500`.

**La falla provocada.** Sin la línea 4, `Paso2` compila, pero al correr sale con código 134 (distinto de 0: el proceso terminó por una excepción que nadie atrapó) y escribe:

```text
Unhandled exception. System.InvalidOperationException: Unable to resolve service for type 'IAlmacenDeProductos' while attempting to activate 'AltaDeProducto'.
```

Se lee de atrás para adelante: para crear `AltaDeProducto` hacía falta un `IAlmacenDeProductos`, y nadie lo registró. Acá el error aparece al pedir el servicio, en `GetRequiredService`, porque `BuildServiceProvider()` sin opciones no revisa nada al construir. Con el host web en Development, el mismo error aparece antes, en `builder.Build()` ([T-N1.10.7](#t-n1-10-7)). Dónde: [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público), `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/Conceptos-DI/`, revisión `19fa5b9`; la salida, en `Ejemplos/01-Clean/EJ-N1.2-Conceptos-DI/SALIDA.md` del repositorio de guías (revisión `264647b`), con el SDK 10.0.403.

#### 5. Preguntas guía

- Tu clase nueva pide en su constructor un `string` con una ruta de archivo. ¿La registrás por tipo o por instancia? ¿Por qué?
  - *Pista:* la segunda respuesta de [T-N1.10.3, parte 2](#t-n1-10-3) y su «Qué no es».
- En la versión 2, ¿qué cambiaría en las respuestas si `TramosEnMemoria` fuera Scoped? Respondelo sin correrlo, y después leé [T-N1.3.3](#t-n1-3-3).
  - *Pista:* el resultado de la versión 2, en [T-N1.10.3, parte 4](#t-n1-10-3).
- Leés `Unable to resolve service for type 'X' while attempting to activate 'Y'`. ¿Qué clase falta registrar, y en qué archivo la buscás?
  - *Pista:* la falla provocada de EJ-N1.2, en [T-N1.10.3, parte 4](#t-n1-10-3), y «Cómo leer el error», en [T-N1.10.7, parte 4](#t-n1-10-7).
- ¿Qué pasa si dos `Add…` registran la misma clase? ¿Cómo lo averiguás sin correrlo?
  - *Pista:* la tercera respuesta de [T-N1.10.3, parte 2](#t-n1-10-3) y la cita que la sigue.
- ¿Cuándo no aplica? Cuando las piezas son dos o tres y no cambian: el `new` a mano de la versión 1 (o de `Paso1` en EJ-N1.2) es más corto y se lee mejor. El contenedor paga cuando los constructores crecen o cuando una pieza tiene que cambiar sin tocar a las demás.
  - *Pista:* la tabla de [T-N1.10.8, parte 2](#t-n1-10-8).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `AddSingleton<AltaDeTramo>()` «porque así se crea una sola vez y es más rápido» | `AddScoped<AltaDeTramo>()`, una por pedido, y la vida elegida con [T-N1.3.3](#t-n1-3-3) |
| `new AltaDeTramo(...)` dentro de un endpoint de la versión 2 | El endpoint pide `AltaDeTramo` como parámetro y el contenedor lo crea |
| «Agregué el registro y no cambió nada»: había otro antes que ya registraba la misma clase | Buscar todos los registros de esa clase antes de agregar uno; si el segundo tiene que ser condicional, `TryAdd…` |

**Antipatrones.** Registrar por instancia lo que el contenedor podría crear por tipo. Registrar todo como Singleton. Leer el error de registro como un error de compilación.

**Puntos clave.**
- Registrar es anotar en `builder.Services` qué clase se puede pedir y cuánto vive; no crea nada.
- Por tipo, el contenedor crea y descarta; por instancia, lo creaste vos.
- Dos registros de lo mismo: gana el último al pedir uno.
- Sin el registro, el error dice qué tipo faltaba y para quién.

#### 7. Anexo

Plantilla comentada de un registro:

```csharp
// ¿Qué clase tiene que poder pedirse? ¿Cuánto vive cada objeto (T-N1.3.3)?
builder.Services.AddScoped<AltaDeTramo>();

// ¿Su constructor pide algo que no es un servicio? Entonces se crea antes y se registra la instancia.
builder.Services.AddSingleton(new RutasConocidas(rutas));
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `Add…` (Singleton, Scoped, Transient) | ¿Uno para toda la aplicación, uno por pedido o uno cada vez? |
| `<Clase>` | ¿Qué clase pide alguien en su constructor o en un endpoint? |
| `(new …)` | ¿El constructor necesita un dato que el contenedor no tiene? |
| `TryAdd…` | ¿Puede haber otro registro de lo mismo que tiene que ganar? |

**Lista de verificación.**
- [ ] Cada clase que otra pide en su constructor tiene su registro.
- [ ] Ninguna clase está registrada dos veces sin querer.
- [ ] Cada vida está elegida con un motivo, no por costumbre.
- [ ] Las instancias registradas son sólo las que necesitan un dato de afuera.

**Fuentes.** Microsoft Learn, *Dependency injection in ASP.NET Core*, https://learn.microsoft.com/en-us/aspnet/core/fundamentals/dependency-injection?view=aspnetcore-10.0 (consultada el 2026-12-09; actualizada el 2026-12-03). Microsoft Learn, *Service registration*, https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/service-registration (consultada el 2026-12-08). nuget.org, *Microsoft.Extensions.DependencyInjection* 10.0.12, https://www.nuget.org/packages/Microsoft.Extensions.DependencyInjection/10.0.12 (publicada el 2026-09-08; consultada el 2026-12-09). Lab-Documentos, repositorio público, revisión `19fa5b9`: https://github.com/hdcm-dev/Lab-Documentos/tree/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/Conceptos-DI. `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.2-Conceptos-DI/SALIDA.md` del repositorio de guías (revisiones `aa7a889` y `264647b`).

<a id="t-n1-10-5"></a>
### T-N1.10.5 Resolver

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N1.21 (AC, versión 2: ver [T-N1.10.3](#t-n1-10-3)); EJ-N1.3 (E, ver [T-N1.10.1](#t-n1-10-1)); EJ-N1.7 (E\*: se presenta acá y se estudia entero en [T-N1.10.4](#t-n1-10-4))

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir una clase o un endpoint que recibe lo que necesita sin crearlo ni salir a buscarlo, y a reconocer las cuatro formas en que .NET se lo entrega.

**Qué se necesita.** [T-N1.10.3](#t-n1-10-3): los servicios ya registrados.

Registrar dice qué se puede pedir; falta decir cómo se pide. La respuesta corta es: no se pide, se declara. La clase pone en su constructor lo que necesita, el endpoint lo pone entre sus parámetros, y el contenedor, cuando tiene que crear una u otro, busca en su lista y lo entrega. Esa búsqueda es **resolver**. Esta sección muestra la cadena que resuelve el contenedor en el alta del tramo, las otras tres formas de declarar (Razor, acción de controlador, tarea de fondo) y el atajo que hay que evitar: llamar al contenedor desde adentro de la clase.

#### 2. Definición

**¿Cómo recibe una clase lo que necesita para trabajar, si no lo crea ni lo sale a buscar?**

**Respuesta: lo declara como parámetro de su constructor, y el contenedor, al crearla, resuelve cada parámetro con lo registrado y se lo pasa.**

Resuelve que la clase no sepa de dónde vienen sus piezas. En la versión 2, `AltaDeTramo` pide `TramosEnMemoria` y `RutasConocidas` en su constructor (`Tramos.cs`, líneas 37 a 41); cuando llega un `POST`, el contenedor crea un `AltaDeTramo` y, para eso, resuelve antes esas dos. La resolución es en cadena: «Each requested dependency in turn requests its own dependencies. The container resolves the dependencies in the graph and returns the fully resolved service» ([Microsoft Learn, *Dependency injection in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/dependency-injection?view=aspnetcore-10.0)). Para el contenedor, el constructor tiene que ser público: «constructor injection requires a *public* constructor» ([Microsoft Learn, *Dependency injection - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview)). **Qué no es:** salir a buscar la dependencia. Pedirle el objeto al contenedor desde adentro de la clase (`GetService`, `GetRequiredService`) es el localizador de servicios, que Microsoft desaconseja; la cita y por qué esconde lo que la clase necesita están en [T-N1.3.1](#t-n1-3-1).

**¿Y si quien necesita el objeto no es una clase que crea el contenedor, sino un endpoint, una página o una tarea de fondo?**

**Respuesta: cada uno lo declara a su modo: el endpoint, como parámetro de su función; la página Razor, con `@inject` o `[Inject]`; la acción de un controlador, en su constructor o con `[FromServices]`; la tarea de fondo, creando un ámbito.**

- **Endpoint.** En la versión 2, `(AltaDeTramoRequest pedido, AltaDeTramo alta)`: el contenedor entrega `alta`, y `pedido` llega del cuerpo JSON. Que ASP.NET Core distinga los dos por si el tipo está registrado lo dice el comentario del ejemplo y lo confirma la corrida (201 y 422 como en la versión 1); la regla completa de dónde sale cada parámetro queda SIN VERIFICAR en este capítulo y es de [U-N3.1](#u-n3-1)<!-- etapa 6 -->.
- **Página Razor.** `@inject IMyDependency Dependency` en la página, o una propiedad con `[Inject]` (*Dependency injection in ASP.NET Core*). EJ-N1.7 tiene una: la página `/localidades` pide `LocalidadService` con `[Inject]`. El panel lo usa en [U-N4.1](#u-n4-1)<!-- etapa 6 -->.
- **Acción de un controlador.** Por constructor, o en un solo método: «Action injection with `FromServices`», con `About([FromServices] IDateTime dateTime)` ([Microsoft Learn, *Dependency injection into controllers*](https://learn.microsoft.com/en-us/aspnet/core/mvc/controllers/dependency-injection?view=aspnetcore-10.0)<!-- etapa 6: citada en ART §5.1.2 -->). Los controladores son de [U-N3.1](#u-n3-1)<!-- etapa 6 -->.
- **Tarea de fondo.** Una tarea que vive toda la aplicación no puede recibir por constructor un servicio de un pedido. Microsoft: «inject `IServiceScopeFactory`, create a scope, then resolve dependencies from the scope to use the appropriate service lifetime» (*Dependency injection - .NET*, «Scope scenarios»). Un **ámbito** (*scope*) es lo que en una aplicación web hace cada pedido: el período en que vive un servicio Scoped.

**Qué no es:** una excepción a la regla anterior. En los cuatro casos el código declara qué necesita; el único lugar donde está bien pedirle algo al contenedor a mano es el arranque, fuera de un pedido. EJ-N1.3 lo hace: `EnsureDatabaseCreated` crea un ámbito y pide el contexto de la base (`…/MyProject.Infrastructure/DependencyInjection.cs:L21-L22`), que es la forma que Microsoft da para «Resolve a service at app startup» (*Dependency injection in ASP.NET Core*).

```mermaid
flowchart LR
  P(["POST /tramos"]) --> E["endpoint<br/>(pedido, AltaDeTramo alta)"]
  E -->|"el contenedor resuelve"| A["AltaDeTramo<br/>Scoped: uno por pedido"]
  A -->|"pide en su constructor"| T["TramosEnMemoria<br/>Singleton"]
  A -->|"pide en su constructor"| R["RutasConocidas<br/>instancia registrada"]
```

El artefacto de esta sección es una clase cuyo constructor dice todo lo que necesita, y un endpoint que la pide como parámetro. La pregunta siguiente es de dónde salen los valores que no son objetos sino datos, como la lista de rutas ([T-N1.10.6](#t-n1-10-6)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El endpoint del alta recibe el caso de uso, y el caso de uso recibe el repositorio, sin un solo `new` en el camino | C2: en el panel, la página pide con `[Inject]` o `@inject` |
| E2 | El alta del bacheo pide sus servicios de la misma forma | — |
| E3 | No aplica: QGIS no pasa por el contenedor | — |
| E4 | Lo que falta resolver aparece al arrancar o en el primer pedido; la frase del error es la misma en las dos ([T-N1.10.7](#t-n1-10-7)) | C3: igual en todo el compromiso |
| E5, E6 · No aplica | No agregan una forma de resolver propia en esta guía; la app móvil resuelve en su `MauiProgram` y sus páginas (guía 7) | C2: cliente MAUI |
| E7 | Al escribir la tarea de una clase nueva, su constructor ya es la lista de lo que necesita: sirve para estimar | C1: igual con B y con C |

#### 4. Ejemplos concretos

**EJ-N1.21, versión 2 (AC; ver [T-N1.10.3](#t-n1-10-3)).** De él, esta sección usa el endpoint del alta, `app.MapPost("/tramos", (AltaDeTramoRequest pedido, AltaDeTramo alta) => …)` (línea 16), el de la consulta, `(ConsultaDeTramos consulta) => consulta.Todos()` (línea 19), y el constructor de `AltaDeTramo` en `Tramos.cs` (líneas 37 a 41). Resultado medido: las seis respuestas son las de la versión 1 (`SALIDA.md`, paso 5). Lo que antes hacía el `new` de la línea 14 de la versión 1 ahora lo hace el contenedor, en cada pedido.

**EJ-N1.3 (E; ver [T-N1.10.1](#t-n1-10-1)).** Resolver en el arranque, fuera de un pedido. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público), `…/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs`, líneas 19 a 23, revisión `19fa5b9`:

```csharp
public static void EnsureDatabaseCreated(this IServiceProvider services)
{
    using var scope = services.CreateScope();
    scope.ServiceProvider.GetRequiredService<AppDbContext>().Database.EnsureCreated();
}
```

El contexto de la base es Scoped; sin un ámbito no hay pedido que lo contenga, y por eso se crea uno a mano. Es el único `GetRequiredService` legítimo del ejemplo, y está en el arranque.

**EJ-N1.7 (E\*: código existente, salida capturada el 2026-12-09).** Una aplicación web Blazor del laboratorio público [Lab-E2E.WebBlazor](https://github.com/hdcm-dev/Lab-E2E.WebBlazor), revisión `59399ba`, que lista localidades para un caso de movilidad urbana; su registro por capa se estudia en el cierre ([T-N1.10.4](#t-n1-10-4)). Acá importa una página Razor que resuelve con `[Inject]`: `/localidades` pide `LocalidadService`, y la página responde 200 con la lista (`Ejemplos/01-Clean/EJ-N1.7-AddApplication/SALIDA.md`, paso 3). Sin el registro, el error dice «Cannot provide a value for property 'Servicio' on type '…Localidades'. There is no registered service of type '…LocalidadService'» (paso 4). La propiedad se llama `Servicio`; el atributo `[Inject]` le dice a Blazor que la complete desde el contenedor.

#### 5. Preguntas guía

- Leés una clase con un constructor vacío y, adentro de un método, `provider.GetRequiredService<ITramoRepository>()`. ¿Qué le falta a esa clase para que se pueda probar sin el contenedor?
  - *Pista:* el «Qué no es» de la primera respuesta de [T-N1.10.5, parte 2](#t-n1-10-5).
- En la versión 2, ¿cuántos objetos `AltaDeTramo` se crean en los seis pedidos de `pedidos.sh`? ¿Y `TramosEnMemoria`?
  - *Pista:* el ciclo de vida de cada registro, en [T-N1.10.3, parte 4](#t-n1-10-3), y los seis pedidos de `pedidos.sh` en la apertura. La corrida no cuenta objetos: se razona.
- Necesitás una tarea que cada hora limpie algo de la base. ¿Por qué no puede recibir el contexto de la base en su constructor?
  - *Pista:* «Tarea de fondo», en [T-N1.10.5, parte 2](#t-n1-10-5).
- ¿Cuándo no aplica? En el arranque, para algo que corre una vez antes del primer pedido (crear la base de un laboratorio, sembrar datos), se resuelve a mano con un ámbito, como `EnsureDatabaseCreated`. Fuera del arranque, no.
  - *Pista:* el último «Qué no es» de [T-N1.10.5, parte 2](#t-n1-10-5) y EJ-N1.3 en la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `var repo = app.Services.GetRequiredService<TramosEnMemoria>();` dentro de un endpoint | El endpoint pide lo que necesita como parámetro |
| Una clase que recibe `IServiceProvider` en su constructor y saca de ahí lo que usa | Una clase que recibe en su constructor cada pieza que usa |
| Una tarea de fondo que pide un servicio Scoped en su constructor | La tarea pide `IServiceScopeFactory`, crea un ámbito por vuelta y resuelve adentro |

**Antipatrones.** El localizador de servicios: `GetService` dentro de la lógica. Constructores con diez parámetros que nadie cuestiona: Microsoft lo da como señal de que la clase hace demasiado (*Dependency injection in ASP.NET Core*, «Design services for dependency injection»). Resolver en el arranque algo que es de cada pedido.

**Puntos clave.**
- Se declara, no se busca: constructor, parámetro del endpoint, `[Inject]`, `[FromServices]`.
- El contenedor resuelve en cadena, desde el objeto pedido hasta la última pieza.
- `GetRequiredService` a mano, sólo en el arranque y dentro de un ámbito.

#### 7. Anexo

Plantilla comentada de una clase que recibe sus piezas:

```csharp
public class AltaDeTramo
{
    // ¿Qué necesita para trabajar? Un campo por pieza, de sólo lectura.
    private readonly TramosEnMemoria _tramos;
    private readonly RutasConocidas _rutas;

    // ¿Qué tiene que estar registrado para que el contenedor pueda crearla? Lo que dice este constructor.
    public AltaDeTramo(TramosEnMemoria tramos, RutasConocidas rutas)
    {
        _tramos = tramos;
        _rutas = rutas;
    }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Cada parámetro del constructor | ¿Qué pieza usa la clase, y está registrada? |
| `public` en el constructor | ¿Lo puede llamar el contenedor? |
| El parámetro del endpoint | ¿Es un servicio registrado o un dato del pedido? |

**Lista de verificación.**
- [ ] Ninguna clase de la aplicación recibe `IServiceProvider` para sacar de ahí sus piezas.
- [ ] Cada parámetro de constructor corresponde a un registro.
- [ ] Todo `GetRequiredService` escrito a mano está en el arranque y dentro de un `CreateScope()`.

**Fuentes.** Microsoft Learn, *Dependency injection in ASP.NET Core* ([T-N1.10.3](#t-n1-10-3)). Microsoft Learn, *Dependency injection - .NET*, https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview (consultada el 2026-12-09; actualizada el 2026-04-23). Microsoft Learn, *Dependency injection into controllers in ASP.NET Core*, https://learn.microsoft.com/en-us/aspnet/core/mvc/controllers/dependency-injection?view=aspnetcore-10.0 (consultada el 2026-12-08). Lab-Documentos, repositorio público, revisión `19fa5b9`: `…/MyProject.Infrastructure/DependencyInjection.cs` ([T-N1.10.2](#t-n1-10-2)). Lab-E2E.WebBlazor, repositorio público, revisión `59399ba`: https://github.com/hdcm-dev/Lab-E2E.WebBlazor/tree/59399ba/src/MovilidadUrbana.Web. `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.7-AddApplication/SALIDA.md` del repositorio de guías (revisiones `aa7a889` y `264647b`).

<a id="t-n1-10-6"></a>
### T-N1.10.6 Configuración y opciones

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N1.21 (AC, versiones 1 y 2: ver [T-N1.10.1](#t-n1-10-1)); EJ-N1.22 (AC, el entorno: presentado en [T-N1.10.2](#t-n1-10-2), entero en [T-N1.10.7](#t-n1-10-7))

#### 1. Resumen ejecutivo

**Qué se aprende.** A sacar del código los valores que cambian entre una computadora y otra, a leerlos en el arranque y a cambiarlos sin recompilar; y a saber en qué entorno corre la aplicación.

**Qué se necesita.** [T-N1.10.1](#t-n1-10-1) (`builder.Configuration`) y [T-N1.10.3](#t-n1-10-3) (registrar por instancia).

La lista de rutas que existen no es código: en la máquina del practicante son tres de ejemplo y en el servidor serán otras. Si está escrita en `Program.cs`, cada cambio pide recompilar. El arranque la lee de la configuración, un conjunto de pares clave y valor que .NET arma juntando varias fuentes en orden: el archivo `appsettings.json`, el de cada entorno, las variables de entorno y los argumentos de la línea de órdenes. Esta sección muestra cómo se lee una sección, cómo una variable de entorno completa lo que dice el archivo (medido) y cómo se fija el entorno. Las opciones tipadas y los secretos son de [U-N3.5](#u-n3-5)<!-- etapa 6 -->.

#### 2. Definición

**¿De dónde saca el arranque los valores que cambian entre mi máquina y el servidor, sin que tenga que recompilar?**

**Respuesta: de la configuración, `builder.Configuration`, que junta varias fuentes; si dos dicen algo distinto para la misma clave, gana la de más prioridad.**

Resuelve tener un solo código para todas las computadoras. Microsoft da el orden, de mayor a menor prioridad: los argumentos de la línea de órdenes; las variables de entorno sin prefijo `ASPNETCORE_` ni `DOTNET_`; los secretos de usuario en Development; `appsettings.{ENVIRONMENT}.json`; y `appsettings.json` ([Microsoft Learn, *Configuration in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/configuration/?view=aspnetcore-10.0), «Default app configuration sources»). Por eso, «key values read from the environment override values read from `appsettings.json`, `appsettings.{ENVIRONMENT}.json`, and user secrets» (misma página). Las claves son jerárquicas y se escriben con dos puntos: `Rutas:Conocidas`. En una variable de entorno se usan dos guiones bajos, porque el `:` no anda en todas las plataformas: «A double underscore (`__`) is supported by all platforms and is automatically converted into a colon (`:`) when the configuration is read by the app» (misma página). **Qué no es:** el lugar de los secretos. «Never store passwords or other sensitive data in configuration provider code or in plain text configuration files» (misma página, «Security and user secrets»). La clave de la base y la del token van fuera del repositorio: [T-N3.5.2](#t-n3-5-2)<!-- etapa 6 --> y [T-N3.5.3](#t-n3-5-3)<!-- etapa 6 -->.

**¿Cómo sabe la aplicación si corre en la máquina de desarrollo o en el servidor?**

**Respuesta: por su entorno, que se fija con la variable `ASPNETCORE_ENVIRONMENT` y que, si nadie la fija, vale `Production`.**

Resuelve que una misma aplicación cambie de comportamiento según dónde corre sin cambiar el código. El nombre del entorno es una clave más de la configuración del host: «Default: `Production`», y los valores que define el framework son «`Development`, `Staging`, and `Production`» ([Microsoft Learn, *.NET Generic Host in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/host/generic-host?view=aspnetcore-10.0), «Environment name»). El entorno elige qué `appsettings.{ENVIRONMENT}.json` se carga y qué ramas de `Program.cs` se ejecutan (`if (app.Environment.IsDevelopment())`, EJ-N1.3, línea 26). **Qué no es:** un detalle cosmético. En Development, el contenedor revisa los registros al arrancar; en Production, no ([T-N1.10.7](#t-n1-10-7)). Correr siempre en Production «porque es lo que va al servidor» esconde errores que Development encuentra.

**¿Cómo llega un valor de la configuración a la clase que lo usa?**

**Respuesta: en el núcleo, leyéndolo en el arranque y pasándolo al registro: `GetSection("Rutas:Conocidas").Get<string[]>()` y `AddSingleton(new RutasConocidas(rutas))`. Con opciones tipadas, `builder.Services.Configure<T>(…)` lo hace por vos.**

Lo primero es lo que hace EJ-N1.21: lee la sección como un arreglo y la entrega a la instancia registrada. Lo segundo es el patrón de opciones: una clase con las propiedades de la sección, que se registra con `builder.Services.Configure<PositionOptions>(builder.Configuration.GetSection(PositionOptions.Position));` (*Dependency injection in ASP.NET Core*, «Register groups of services with extension methods») y que la clase recibe ya completa. Cómo se escribe y se valida es de [U-N3.5](#u-n3-5)<!-- etapa 6 -->. **Qué no es:** leer la configuración desde adentro de la regla del alta. `AltaDeTramo` recibe `RutasConocidas` y no sabe que existe un `appsettings.json`.

El artefacto de esta sección es un `appsettings.json` con los valores que cambian, y un arranque que los lee. La pregunta siguiente compara lo que hizo todo el núcleo con lo que el lector tal vez vio en Spring ([T-N1.10.8](#t-n1-10-8)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La lista de rutas que el alta acepta sale de la configuración; cambiarla no pide recompilar | C2: el panel tiene su propio `appsettings.json` (por ejemplo, la dirección de la API) |
| E2 | Los valores que cambian del bacheo, si los hay, van igual a la configuración; el catálogo, no: está en la base ([U-N2.4](#u-n2-4)<!-- etapa 6 -->) | — |
| E3 | No aplica: QGIS tiene su propia conexión, fuera de esta configuración | — |
| E4 | En otra computadora se cambia la configuración, no el código: una variable de entorno o un argumento pisan lo del archivo, y `ASPNETCORE_ENVIRONMENT` dice el entorno | C3: igual en todo el compromiso; los secretos, con [U-N3.5](#u-n3-5)<!-- etapa 6 --> |
| E5, E6 · No aplica | No agregan configuración propia en esta guía | — |
| E7 | Al escribir la tarea «el sistema levanta», la lista de valores que cambian entre computadoras es parte del criterio de terminado | C1: igual con B y con C |

#### 4. Ejemplos concretos

**EJ-N1.21 (AC; ver [T-N1.10.1](#t-n1-10-1)).** Demuestra la lectura de una sección y una variable de entorno que la completa. El `appsettings.json` de las tres versiones trae las rutas en `Rutas:Conocidas` (ver [T-N1.10.1](#t-n1-10-1)), y la línea que las lee es la misma en las tres:

```csharp
string[] rutas = builder.Configuration.GetSection("Rutas:Conocidas").Get<string[]>() ?? [];
```

**Cambiar la configuración sin tocar el código** (`SALIDA.md`, paso 6). La versión 2 se levanta con una variable de entorno más:

```bash
cd src/EJ-N1.21.V2.RegistrosSueltos && Rutas__Conocidas__3=RN1234 dotnet run --no-build --urls http://localhost:5000
```

Resultado de la corrida del 2026-12-09: el alta de `RN12340010`, que sin la variable recibía 422 «La ruta RN1234 no existe.», ahora recibe 201, y la consulta final trae dos tramos:

```text
POST /tramos {"codigo":"RN12340010","superficie":"NoPavimentada","desde":0,"hasta":5} -> {"codigo":"RN12340010","superficie":"NoPavimentada","desde":0,"hasta":5} [201]
```

`Rutas__Conocidas__3` es la clave `Rutas:Conocidas:3`: el cuarto elemento del arreglo, porque las posiciones empiezan en 0 y el archivo trae tres. La variable no reemplazó la lista: la completó (medido). `appsettings.json` no cambió, ni el código.

**El entorno, medido.** Las cuatro corridas de EJ-N1.21, sin `ASPNETCORE_ENVIRONMENT` y sin `launchSettings.json`, escriben «Hosting environment: Production». EJ-N1.22, el alta con usuario de [T-N1.10.2](#t-n1-10-2), se corre con `ASPNETCORE_ENVIRONMENT=Development` y escribe «Hosting environment: Development» (`Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md`, paso 2). Ninguno de los dos ejemplos trae un `appsettings.Development.json`: que se cargue después de `appsettings.json` y lo pise es lo documentado, no lo medido acá.

#### 5. Preguntas guía

- La API levanta en el servidor pero rechaza todas las rutas. ¿Qué tres lugares mirás para saber qué lista de rutas leyó, y en qué orden?
  - *Pista:* el orden de las fuentes, en la primera respuesta de [T-N1.10.6, parte 2](#t-n1-10-6), y el paso 6 de la parte 4.
- ¿Qué valor de tu `appsettings.json` no tendría que estar en el repositorio? ¿Dónde va?
  - *Pista:* la fila de la cadena de conexión en [T-N1.10.6, parte 6](#t-n1-10-6) y [U-N3.5](#u-n3-5)<!-- etapa 6 -->.
- Corriste la API desde Visual Studio Code y dice «Hosting environment: Development»; en Docker dice «Production». ¿Qué fijó el entorno en cada caso?
  - *Pista:* la segunda respuesta de [T-N1.10.6, parte 2](#t-n1-10-6) y «El entorno, medido», en la parte 4.
- ¿Cuándo no aplica? Un valor que no cambia nunca entre computadoras (el formato del código de tramo, la regla de las progresivas) no es configuración: es una regla del dominio y vive en el código ([U-N1.4](#u-n1-4)).
  - *Pista:* la primera respuesta de [T-N1.10.6, parte 2](#t-n1-10-6).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `var rutas = new[] { "RN9999", "RN9998" };` en `Program.cs` | Las rutas en `appsettings.json`, leídas en el arranque |
| La cadena de conexión con la contraseña en `appsettings.json` del repositorio | La cadena sin secreto en el archivo y la contraseña afuera ([U-N3.5](#u-n3-5)<!-- etapa 6 -->) |
| `AltaDeTramo` lee `IConfiguration` para buscar las rutas | `AltaDeTramo` recibe `RutasConocidas`; la configuración se lee en el arranque |
| Probar siempre en Production | Probar en Development, donde el contenedor revisa los registros al arrancar ([T-N1.10.7](#t-n1-10-7)) |

**Antipatrones.** Escribir en el código valores que cambian por computadora. Guardar secretos en `appsettings.json`. Usar `:` en el nombre de una variable de entorno en Linux. Leer la configuración desde el dominio.

**Puntos clave.**
- La configuración junta archivo, entorno y línea de órdenes; la fuente de más prioridad gana.
- En las variables de entorno, `__` hace de `:`.
- Sin `ASPNETCORE_ENVIRONMENT`, el entorno es Production.
- La configuración se lee en el arranque y llega a las clases como objeto, no como `IConfiguration`.

#### 7. Anexo

Plantilla comentada de `appsettings.json`:

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  },
  "AllowedHosts": "*",
  "Rutas": {
    "Conocidas": [ "RN9999", "RN9998", "RH0001" ]
  }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `Logging:LogLevel` | ¿Qué cantidad de mensajes del host y del framework quiero ver? |
| `AllowedHosts` | ¿Desde qué nombres de servidor acepta pedidos? (lo deja la plantilla `dotnet new web`) |
| `Rutas:Conocidas` | ¿Qué valor cambia entre esta computadora y otra, y quién lo usa? |
| (ausente) contraseñas, claves, tokens | ¿Es un secreto? Entonces no va acá |

**Lista de verificación.**
- [ ] Ningún valor que cambia entre computadoras está escrito en el código.
- [ ] Ningún secreto está en `appsettings.json` ni en otro archivo del repositorio.
- [ ] Se sabe qué entorno usa cada forma de correr la aplicación (terminal, Docker, servidor).
- [ ] Las clases del dominio y de la aplicación no reciben `IConfiguration`.

**Fuentes.** Microsoft Learn, *Configuration in ASP.NET Core*, https://learn.microsoft.com/en-us/aspnet/core/fundamentals/configuration/?view=aspnetcore-10.0 (consultada el 2026-12-09; actualizada el 2026-12-08). Microsoft Learn, *.NET Generic Host in ASP.NET Core* ([T-N1.10.1](#t-n1-10-1)). Microsoft Learn, *Dependency injection in ASP.NET Core* ([T-N1.10.3](#t-n1-10-3)). `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md` del repositorio de guías (revisión `aa7a889`).

<a id="t-n1-10-8"></a>
### T-N1.10.8 Si ya viste la inyección en Spring

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.21 (AC, versiones 1 y 2: ver [T-N1.10.1](#t-n1-10-1) y [T-N1.10.3](#t-n1-10-3)); EJ-N1.2 (E\*, ver [T-N1.10.3](#t-n1-10-3))

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir qué trabajo dejó de hacer `Program.cs` cuando pasó del `new` a mano al contenedor, y a ubicar lo que se sabe de Spring sin trasladarlo de más.

**Qué se necesita.** C# básico y [T-N1.10.3](#t-n1-10-3). No hace falta haber visto Spring: la sección empieza por el `new`.

Si nunca usaste inyección de dependencias, ya la hiciste a mano: en la versión 1 de EJ-N1.21, `Program.cs` crea `TramosEnMemoria` y `RutasConocidas`, y en cada pedido crea un `AltaDeTramo` y le pasa esas dos. Eso es inyectar: pasarle a una clase lo que necesita en vez de que lo cree ella. Lo que el contenedor agrega no es la idea, sino quién hace el trabajo. Esta sección compara las dos versiones línea por línea y, para quien vio algo de Java, pone al lado lo que dice Spring de su propio contenedor. Con React, a lo sumo una nota.

#### 2. Definición

**¿Qué hacía yo a mano con `new` que ahora hace el contenedor de `Program.cs`?**

**Respuesta: crear cada objeto en el orden correcto, pasarle a cada uno lo que pide su constructor y decidir cuántos hay de cada uno; con el contenedor, eso se declara una vez y lo hace .NET.**

Resuelve que `Program.cs` deje de cambiar cada vez que cambia un constructor. Comparando las dos versiones de EJ-N1.21, que dan la misma salida (`SALIDA.md`, paso 5):

| Trabajo | Versión 1, a mano | Versión 2, con el contenedor |
| --- | --- | --- |
| Crear `TramosEnMemoria` una sola vez | `var tramos = new TramosEnMemoria();` antes de `Build()` | `AddSingleton<TramosEnMemoria>()` |
| Crear `RutasConocidas` con las rutas | `new RutasConocidas(rutas)` | `AddSingleton(new RutasConocidas(rutas))`: la crea `Program.cs`, como antes |
| Crear un `AltaDeTramo` por pedido y pasarle sus piezas | `new AltaDeTramo(tramos, rutasConocidas)` dentro del endpoint | `AddScoped<AltaDeTramo>()` y el endpoint lo pide como parámetro |
| Saber qué pide cada constructor | `Program.cs` | el contenedor, que lee el constructor |

Microsoft lo dice en una línea: «ASP.NET Core provides a built-in service container, `IServiceProvider`», y «The framework creates instances of dependencies and disposes of them when they're no longer required» ([Microsoft Learn, *Dependency injection in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/dependency-injection?view=aspnetcore-10.0)). **Qué no es:** otra arquitectura. `Tramos.cs` es el mismo archivo en las dos versiones; las clases no se enteraron del cambio. Tampoco es obligatorio: la versión 1 funciona, y en un programa chico es la mejor opción ([T-N1.10.3](#t-n1-10-3), «¿Cuándo no aplica?»).

**Si vi Spring, ¿qué pieza de Spring hace lo que hace el contenedor de `Program.cs`, y qué no conviene trasladar?**

**Respuesta: el contenedor de Spring, que crea los *beans* y les inyecta sus dependencias; en los dos, la dependencia puede entrar por el constructor, que es la forma que usa esta guía.**

Spring lo define así: «Dependency injection (DI) is a process whereby objects define their dependencies (that is, the other objects with which they work) only through constructor arguments, arguments to a factory method, or properties that are set on the object instance after it is constructed or returned from a factory method. The container then injects those dependencies when it creates the bean» ([Spring Framework, *Dependency Injection*](https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-collaborators.html), Spring Framework 7.1.0). El *bean* de Spring es lo que acá se llama servicio registrado, y el contenedor de Spring es lo que acá es `IServiceProvider`. Lo mismo en los dos: el objeto declara qué necesita en su constructor y el contenedor se lo pasa al crearlo; `AltaDeTramo` sería igual en Java. **Qué no es:** «lo mismo con otro nombre». En este capítulo, cada servicio se registra con una línea explícita en `Program.cs` o en un `Add…` de su capa ([T-N1.10.4](#t-n1-10-4)), y su vida se elige en esa línea ([T-N1.3.3](#t-n1-3-3)). Cómo descubre Spring sus *beans* y cómo nombra sus vidas no se trata en esta guía: trasladar esas reglas a .NET sin la documentación de .NET a la vista queda SIN VERIFICAR.

**Nota para quien vio algo de React.** El *context* de React «lets the parent component make some information available to any component in the tree below it» ([React, *Passing Data Deeply with Context*](https://react.dev/learn/passing-data-deeply-with-context)). Se parece en que el componente recibe algo sin que se lo pasen a mano en cada nivel, pero no es un contenedor de servicios: no crea objetos a partir de su constructor ni les da una vida de pedido o de aplicación (criterio de esta guía).

El artefacto de esta sección es la tabla de arriba, completada para cualquier objeto nuevo. Con ella se cierra el núcleo; el cierre del capítulo, después de [U-N1.3](#u-n1-3), registra por interfaz y por capa ([T-N1.10.4](#t-n1-10-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo se arma igual con `new` o con el contenedor; la tabla dice qué cambió | C2: el panel hace lo mismo con sus páginas |
| E2, E3, E5, E6 · No aplica | La comparación es la misma para cualquier escenario: no agrega nada propio | — |
| E4 | No aplica por separado: el arranque en otra computadora es el de [T-N1.10.1](#t-n1-10-1) | — |
| E7 | Quien viene de Spring estima el arranque por lo que conoce; la tabla le marca qué no trasladar | C1: igual con B y con C |

#### 4. Ejemplos concretos

**EJ-N1.21, versiones 1 y 2 (AC; ver [T-N1.10.1](#t-n1-10-1) y [T-N1.10.3](#t-n1-10-3)).** De él, esta sección usa la comparación: `Tramos.cs` es idéntico en las dos (el `diff` entre los dos archivos no da diferencias), y la salida de las dos también (`SALIDA.md`, paso 5: `diff /tmp/v1.txt /tmp/v2.txt`, código 0). Lo único distinto es `Program.cs`: cuatro `new` en la versión 1 (dos antes de `Build()` y dos dentro de los endpoints) frente a cuatro registros en la 2.

**EJ-N1.2 (E\*; ver [T-N1.10.3](#t-n1-10-3)).** Los mismos tres pasos en consola: `Paso0`, la regla crea su detalle con `new`; `Paso1`, `Program.cs` arma las piezas a mano («composition root: el único que conoce las dos piezas», `Paso1/Program.cs:L1`); `Paso2`, el contenedor. Los tres escriben `Mate;3500` (`Ejemplos/01-Clean/EJ-N1.2-Conceptos-DI/SALIDA.md`).

No hay ejemplo en Java ni en React: la guía no los corre, y las citas de Spring y React son de su documentación oficial.

#### 5. Preguntas guía

- Completá la tabla de la parte 2 para `ConsultaDeTramos`. ¿Qué fila cambia?
  - *Pista:* la tabla de [T-N1.10.8, parte 2](#t-n1-10-8) y el registro de `ConsultaDeTramos` en la versión 2 ([T-N1.10.3, parte 4](#t-n1-10-3)).
- Un compañero que viene de Spring busca «dónde se escanean los componentes». ¿Qué le mostrás en `Program.cs`?
  - *Pista:* el «Qué no es» de la segunda respuesta de [T-N1.10.8, parte 2](#t-n1-10-8).
- ¿Qué tendrías que cambiar en la versión 1 si `AltaDeTramo` pidiera una tercera pieza? ¿Y en la versión 2?
  - *Pista:* la última fila de la tabla de [T-N1.10.8, parte 2](#t-n1-10-8) y el resumen de [T-N1.10.3](#t-n1-10-3).
- ¿Cuándo no aplica? Si nunca usaste Spring, la segunda pregunta de la parte 2 no te hace falta: la primera alcanza. Y si el programa tiene dos o tres piezas que no cambian, el `new` a mano sigue siendo la opción más clara.
  - *Pista:* el «¿Cuándo no aplica?» de [T-N1.10.3](#t-n1-10-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El contenedor es magia: crea lo que haga falta» | «El contenedor crea lo que está registrado, leyendo el constructor de cada clase» |
| «Es igual que Spring» | «Como en Spring, la dependencia entra por el constructor; el registro y la vida se escriben como dice la documentación de .NET» |
| «Con el contenedor cambié la arquitectura» | «Cambié quién crea los objetos; las clases son las mismas» |

**Antipatrones.** Aprender el contenedor sin haber hecho una vez el `new` a mano. Trasladar reglas de otro entorno sin la documentación de .NET. Usar el contenedor en un programa de tres clases porque «es lo profesional».

**Puntos clave.**
- Inyectar es pasarle a una clase lo que necesita; el `new` a mano ya lo hacía.
- El contenedor hace ese trabajo a partir de los registros y de los constructores.
- Con Spring comparte la idea y la inyección por constructor; el registro y las vidas se leen en la documentación de .NET.

#### 7. Anexo

Plantilla comentada de la comparación, para cualquier objeto nuevo:

| Campo | Pregunta que lo completa |
| --- | --- |
| Trabajo | ¿Qué objeto hay que crear y qué pide su constructor? |
| A mano | ¿Dónde estaría el `new`, y cuántas veces correría? |
| Con el contenedor | ¿Qué registro lo reemplaza, con qué vida, y quién lo pide? |

**Lista de verificación.**
- [ ] Cada fila tiene la línea de la versión a mano y la línea del registro.
- [ ] La vida del registro coincide con cuántas veces corría el `new`.
- [ ] Ninguna afirmación sobre Spring o React va sin su documentación.

**Fuentes.** Microsoft Learn, *Dependency injection in ASP.NET Core* ([T-N1.10.3](#t-n1-10-3)). Spring Framework 7.1.0, *Dependency Injection*, https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-collaborators.html (consultada el 2026-12-08). React, *Passing Data Deeply with Context*, https://react.dev/learn/passing-data-deeply-with-context (consultada el 2026-12-08). Lab-Documentos, repositorio público, revisión `19fa5b9`: `…/Dot-NET-Arquitectura-Lab/Conceptos-DI/`. `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.2-Conceptos-DI/SALIDA.md` del repositorio de guías (revisiones `aa7a889` y `264647b`).

<a id="u-n1-10-cierre"></a>
## U-N1.10 (cierre) El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios

Viene de [U-N1.10](#u-n1-10); se lee después de [U-N1.3](#u-n1-3).

<a id="t-n1-10-4"></a>
### T-N1.10.4 Registrar por interfaz y organizar por capa (cierre)

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N1.21 (AC, versión 3; ejemplo base del capítulo); EJ-N1.3 (E, ver [T-N1.10.1](#t-n1-10-1)); EJ-N1.7 (E\*: código existente, salida capturada el 2026-12-09)

#### 1. Resumen ejecutivo

**Qué se aprende.** A registrar qué clase entrega el contenedor cuando alguien pide una interfaz, y a dejar ese registro en el proyecto que conoce la clase, con un método `Add…` por capa que `Program.cs` sólo llama.

**Qué se necesita.** [U-N1.3](#u-n1-3) (la interfaz en el centro y el *composition root*), [T-N1.10.3](#t-n1-10-3) (registrar) y el método de extensión de [T-N1.0.2](#t-n1-0-2).

En [U-N1.3](#u-n1-3), el alta pasó a pedir interfaces en lugar de clases: allá, `AltaDeTramoHandler` pide `ITramoRepository`, asíncrona y en `Domain`, y la implementa `TramoRepositoryEnMemoria`. La versión 3 de EJ-N1.21 es una versión reducida: su `ITramoRepository` es síncrona y está en `Application`, el proyecto que la usa, uno de los dos lugares que admite U-N1.3 («en el proyecto que la usa, o más adentro»). El contenedor necesita saber qué clase entregar cuando alguien pide esa interfaz, y eso se registra en una línea. Pero si todas esas líneas viven en `Program.cs`, `Program.cs` termina conociendo cada clase de cada proyecto. La salida es que cada proyecto registre lo suyo en un método propio, `AddApplication` o `AddInfrastructure`, y que `Program.cs` llame a uno por capa. Esta sección muestra la versión 3 de EJ-N1.21, que hace eso con la misma salida que las otras dos, el registro por capa del laboratorio y lo que pasa cuando `Program.cs` se olvida de llamar a uno.

#### 2. Definición

**¿Cómo le digo al contenedor qué clase concreta entregar cuando una clase pide una interfaz?**

**Respuesta: registrando el par interfaz e implementación, `AddSingleton<ITramoRepository, TramosEnMemoria>()`, o una fábrica que la crea, `AddSingleton<IConsultaDeRutas>(sp => new RutasConocidas(rutas))`.**

Resuelve que la clase que pide (el alta, en Application) no nombre la que recibe (el repositorio en memoria, en Infrastructure). Microsoft da las dos formas: por interfaz, `builder.Services.AddScoped<IMyDependency, MyDependency>();`, y por fábrica, `builder.Services.AddSingleton<IService3>(sp => new Service3(key));` ([Microsoft Learn, *Dependency injection in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/dependency-injection?view=aspnetcore-10.0)). La fábrica es una lambda que el contenedor llama cuando hace falta el objeto; `sp` es el propio contenedor, por si la fábrica necesita pedirle otra pieza. **Qué no es:** registrar la clase sola. Con `AddSingleton<TramosEnMemoria>()`, quien pida `ITramoRepository` no recibe nada: el contenedor busca por el tipo pedido, no por las interfaces que la clase implementa. Microsoft: «Registering a service with only an implementation type is equivalent to registering the service with the same implementation and service type» (misma página); el servicio registrado es `TramosEnMemoria`, no la interfaz. A diferencia del registro por instancia de [T-N1.10.3](#t-n1-10-3), en la fábrica el objeto lo crea el contenedor, cuando alguien lo pide.

**¿Dónde vive el registro de lo que aporta cada proyecto, para que `Program.cs` no sepa sus detalles?**

**Respuesta: en un método de extensión de cada proyecto, `AddApplication()` o `AddInfrastructure(...)`, que registra sus clases; `Program.cs` llama a uno por capa.**

Resuelve que agregar una clase a Infrastructure no obligue a tocar `Program.cs`. Es la convención que Microsoft usa para sus propias piezas, «a single `Add{GROUP NAME}` extension method» ([T-N1.10.3](#t-n1-10-3)), aplicada a cada capa, y la página recomienda poner esos métodos en el espacio de nombres `Microsoft.Extensions.DependencyInjection` (*Dependency injection in ASP.NET Core*); el caso de estudio y el laboratorio los dejan en el de su proyecto, y se importan con un `using`. **Qué no es:** esconder Infrastructure. `Program.cs` sigue siendo el único lugar que la nombra (`using Tramos.Infrastructure;` y `AddInfrastructure`), porque es el *composition root* ([T-N1.3.2](#t-n1-3-2)). El `Add…` ordena dónde se escriben los registros; no cambia quién decide qué implementación recibe cada interfaz.

```mermaid
flowchart LR
  W["WebAPI · Program.cs<br/>AddApplication()<br/>AddInfrastructure(rutas)"] --> A["Application<br/>AltaDeTramo, ConsultaDeTramos<br/>ITramoRepository, IConsultaDeRutas"]
  W --> I["Infrastructure<br/>TramosEnMemoria : ITramoRepository<br/>RutasConocidas : IConsultaDeRutas"]
  I --> A
  A --> D["Domain<br/>Tramo"]
```

Las flechas son las referencias de proyecto ([T-N1.1.2](#t-n1-1-2)). Infrastructure referencia a Application porque implementa las interfaces que Application declara. El artefacto de esta sección es una solución por capas en la que cada proyecto registra lo suyo. La pregunta siguiente es cómo se entera uno, antes de producción, de que un registro falta o tiene la vida equivocada ([T-N1.10.7](#t-n1-10-7)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo pide `ITramoRepository`; Infrastructure dice qué clase la cumple, y `Program.cs` sólo llama a `AddInfrastructure` | C2: en la variante del caso, el panel pasa por la API y no llama a `AddInfrastructure`; si dos aplicaciones compartieran el proyecto Application, las dos llamarían al mismo `AddApplication` |
| E2 | El bacheo suma sus casos de uso a `AddApplication` y su repositorio a `AddInfrastructure`; `Program.cs` no cambia | — |
| E3 | No aplica: QGIS escribe en la base sin pasar por las capas | — |
| E4 | Cambiar el repositorio en memoria por el de la base es cambiar `AddInfrastructure`; en otra computadora, el arranque es el mismo | C3: en I1 se registra en memoria; desde N2, con EF Core ([T-N2.7.1](#t-n2-7-1)<!-- etapa 6 -->) |
| E5, E6 · No aplica | No agregan capas propias a esta guía | — |
| E7 | La tarea de una clase nueva incluye su línea en el `Add…` de su capa | C1: con C, la constitución puede fijar qué registra cada capa |

En C1, B frente a C: con SDD, qué registra cada capa puede quedar en la constitución como restricción, y se verifica igual: arrancando la aplicación en Development ([T-N1.10.7](#t-n1-10-7)).

#### 4. Ejemplos concretos

**EJ-N1.21, versión 3 (AC; ejemplo base del capítulo).** Demuestra el mismo alta, repartido en cuatro proyectos (Domain, Application, Infrastructure y WebAPI), con un `Add…` por capa y la misma salida que las versiones 1 y 2. Precondiciones y dónde: los del ejemplo base. Las reglas del alta son las de las versiones 1 y 2; ahora piden interfaces. Los proyectos se crean con `dotnet new classlib` y `dotnet new web`; lo que se escribe a mano son los archivos de abajo y las referencias de cada `.csproj`.

`src/EJ-N1.21.V3.Tramos.Domain/Tramo.cs`:

```csharp
namespace Tramos.Domain;

// El tramo, tal como lo guarda el alta. Los datos son los de la historia HC-2 del caso (ILUSTRATIVO).
public record Tramo(string Codigo, string Superficie, decimal Desde, decimal Hasta);
```

`src/EJ-N1.21.V3.Tramos.Application/Puertos.cs`:

```csharp
using Tramos.Domain;

namespace Tramos.Application;

// Lo que el alta necesita de afuera, dicho como interfaz. Lo implementa Infrastructure.
public interface ITramoRepository
{
    bool Existe(string codigo);
    void Agregar(Tramo tramo);
    IReadOnlyList<Tramo> Todos();
}

public interface IConsultaDeRutas
{
    bool Existe(string ruta);
}
```

`src/EJ-N1.21.V3.Tramos.Application/AltaDeTramo.cs`:

```csharp
using Tramos.Domain;

namespace Tramos.Application;

public record AltaDeTramoRequest(string Codigo, string Superficie, decimal Desde, decimal Hasta);

public record ResultadoDelAlta(Tramo? Tramo, string? Error);

// Las mismas reglas que en las versiones 1 y 2; ahora pide interfaces, no clases concretas.
public class AltaDeTramo
{
    private readonly ITramoRepository _tramos;
    private readonly IConsultaDeRutas _rutas;

    public AltaDeTramo(ITramoRepository tramos, IConsultaDeRutas rutas)
    {
        _tramos = tramos;
        _rutas = rutas;
    }

    public ResultadoDelAlta Ejecutar(AltaDeTramoRequest pedido)
    {
        var codigo = pedido.Codigo.Trim().ToUpperInvariant();
        var ruta = codigo.Length >= 6 ? codigo[..6] : codigo;

        if (!_rutas.Existe(ruta))
            return new ResultadoDelAlta(null, $"La ruta {ruta} no existe.");
        if (_tramos.Existe(codigo))
            return new ResultadoDelAlta(null, $"El código {codigo} ya existe.");
        if (pedido.Hasta <= pedido.Desde)
            return new ResultadoDelAlta(null, "La progresiva de destino tiene que ser mayor que la de origen.");

        var tramo = new Tramo(codigo, pedido.Superficie, pedido.Desde, pedido.Hasta);
        _tramos.Agregar(tramo);
        return new ResultadoDelAlta(tramo, null);
    }
}

public class ConsultaDeTramos
{
    private readonly ITramoRepository _tramos;

    public ConsultaDeTramos(ITramoRepository tramos) => _tramos = tramos;

    public IReadOnlyList<Tramo> Todos() => _tramos.Todos();
}
```

`src/EJ-N1.21.V3.Tramos.Application/DependencyInjection.cs`:

```csharp
using Microsoft.Extensions.DependencyInjection;

namespace Tramos.Application;

// Application registra lo suyo: los casos de uso. Program.cs llama a AddApplication y no sabe cuáles son.
public static class DependencyInjection
{
    public static IServiceCollection AddApplication(this IServiceCollection services)
    {
        services.AddScoped<AltaDeTramo>();
        services.AddScoped<ConsultaDeTramos>();
        return services;
    }
}
```

`src/EJ-N1.21.V3.Tramos.Infrastructure/TramosEnMemoria.cs`:

```csharp
using Tramos.Application;
using Tramos.Domain;

namespace Tramos.Infrastructure;

// Guarda los tramos mientras la aplicación está levantada (no hay base todavía).
public class TramosEnMemoria : ITramoRepository
{
    private readonly List<Tramo> _tramos = new();

    public bool Existe(string codigo) => _tramos.Any(t => t.Codigo == codigo);
    public void Agregar(Tramo tramo) => _tramos.Add(tramo);
    public IReadOnlyList<Tramo> Todos() => _tramos.ToList();
}

public class RutasConocidas : IConsultaDeRutas
{
    private readonly HashSet<string> _rutas;

    public RutasConocidas(IEnumerable<string> rutas) => _rutas = rutas.ToHashSet();

    public bool Existe(string ruta) => _rutas.Contains(ruta);
}
```

`src/EJ-N1.21.V3.Tramos.Infrastructure/DependencyInjection.cs`:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Tramos.Application;

namespace Tramos.Infrastructure;

// Infrastructure registra lo suyo: qué clase entrega el contenedor cuando alguien pide cada interfaz.
public static class DependencyInjection
{
    public static IServiceCollection AddInfrastructure(this IServiceCollection services, IEnumerable<string> rutas)
    {
        services.AddSingleton<ITramoRepository, TramosEnMemoria>();          // por interfaz
        services.AddSingleton<IConsultaDeRutas>(sp => new RutasConocidas(rutas)); // por fábrica
        return services;
    }
}
```

`src/EJ-N1.21.V3.Tramos.WebAPI/Program.cs`:

```csharp
// EJ-N1.21, versión 3: por capa. Cada proyecto registra lo suyo con su Add…;
// Program.cs sólo los compone y sigue siendo el único que nombra Infrastructure.
using Tramos.Application;
using Tramos.Infrastructure;

var builder = WebApplication.CreateBuilder(args);

// Primera mitad: registrar, una línea por capa.
string[] rutas = builder.Configuration.GetSection("Rutas:Conocidas").Get<string[]>() ?? [];
builder.Services.AddApplication();
builder.Services.AddInfrastructure(rutas);

var app = builder.Build();

// Segunda mitad: lo que recorre cada pedido.
app.MapPost("/tramos", (AltaDeTramoRequest pedido, AltaDeTramo alta) =>
{
    var resultado = alta.Ejecutar(pedido);
    return resultado.Tramo is not null
        ? Results.Created($"/tramos/{resultado.Tramo.Codigo}", resultado.Tramo)
        : Results.UnprocessableEntity(new { error = resultado.Error });
});

app.MapGet("/tramos", (ConsultaDeTramos consulta) => consulta.Todos());

app.Run();
```

`appsettings.json` es el de las otras versiones ([T-N1.10.1](#t-n1-10-1)). Las referencias, en cada `.csproj`:

```xml
<!-- EJ-N1.21.V3.Tramos.Application.csproj: ve al dominio y trae los métodos Add… del contenedor -->
<ItemGroup>
  <ProjectReference Include="..\EJ-N1.21.V3.Tramos.Domain\EJ-N1.21.V3.Tramos.Domain.csproj" />
  <PackageReference Include="Microsoft.Extensions.DependencyInjection.Abstractions" />
</ItemGroup>

<!-- EJ-N1.21.V3.Tramos.Infrastructure.csproj: implementa las interfaces de Application -->
<ItemGroup>
  <ProjectReference Include="..\EJ-N1.21.V3.Tramos.Application\EJ-N1.21.V3.Tramos.Application.csproj" />
</ItemGroup>

<!-- EJ-N1.21.V3.Tramos.WebAPI.csproj: el composition root, el único que ve a Infrastructure -->
<ItemGroup>
  <ProjectReference Include="..\EJ-N1.21.V3.Tramos.Application\EJ-N1.21.V3.Tramos.Application.csproj" />
  <ProjectReference Include="..\EJ-N1.21.V3.Tramos.Infrastructure\EJ-N1.21.V3.Tramos.Infrastructure.csproj" />
</ItemGroup>
```

Una biblioteca de clases no trae ASP.NET Core: para escribir `IServiceCollection` y `AddScoped`, Application suma el paquete `Microsoft.Extensions.DependencyInjection.Abstractions`. Su versión no va en el `.csproj` sino en el `Directory.Packages.props` de la raíz del repositorio de guías, que la fija en 10.0.12 ([T-N1.7.3](#t-n1-7-3)): publicada en nuget.org el 2026-09-08, https://www.nuget.org/packages/Microsoft.Extensions.DependencyInjection.Abstractions/10.0.12. Infrastructure lo recibe a través de Application, porque las referencias son transitivas.

Resultado esperado, de la corrida del 2026-12-09: los seis pedidos responden lo mismo que en las versiones 1 y 2, y `diff /tmp/v1.txt /tmp/v3.txt` sale con código 0 (`SALIDA.md`, pasos 4 y 5). Lo que cambió es dónde se escribe cada registro, no lo que la aplicación hace.

**EJ-N1.3 (E; ver [T-N1.10.1](#t-n1-10-1)).** `AddInfrastructure` del laboratorio, en [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público), `…/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs`, líneas 11 a 15, revisión `19fa5b9`:

```csharp
public static IServiceCollection AddInfrastructure(this IServiceCollection services, string connectionString)
{
    services.AddDbContext<AppDbContext>(options => options.UseSqlite(connectionString));
    services.AddScoped<IProductoRepository, ProductoRepository>();
    return services;
}
```

Registra por interfaz (línea 14) y suma el contexto de la base con su propio `Add…` (línea 13, que es de [T-N2.7.1](#t-n2-7-1)<!-- etapa 6 -->). En su `Program.cs`, los casos de uso todavía se registran sueltos (líneas 16 a 18): el laboratorio no tiene `AddApplication`.

**EJ-N1.7 (E\*: código existente, salida capturada).** Demuestra el `Add…` de Application en la aplicación web del laboratorio, y qué pasa si `Program.cs` no lo llama. En [Lab-E2E.WebBlazor](https://github.com/hdcm-dev/Lab-E2E.WebBlazor) (repositorio público), `src/MovilidadUrbana.Web/Application/DependencyInjection.cs`, revisión `59399ba`, `AddApplication` registra `LocalidadService` y `EncuestaService` con `AddScoped` (líneas 12 y 13). Su comentario dice: «Registra los casos de uso. Lo invoca cada punto de composición: la web y la API» (línea 7). Es la intención del autor, no lo que hace el código: la API del laboratorio trae su propia copia de las capas y llama a su propio `AddApplication` (`src/MovilidadUrbana.ApiWeb/Program.cs`, línea 19), y el README lo dice: los proyectos «no comparten código». `Program.cs` lo llama en la línea 25, después de `AddInfrastructure` (línea 24) y antes de `builder.Build()` (línea 37). Corrido en Development el 2026-12-09, `/localidades` responde 200 con la lista.

**La falla provocada.** Sin la línea 25, la aplicación compila con 0 avisos y **arranca** en Development. `/` responde 200, pero `/localidades` responde 500, y el registro dice: «Cannot provide a value for property 'Servicio' on type 'MovilidadUrbana.Web.Components.Pages.Localidades'. There is no registered service of type 'MovilidadUrbana.Web.Application.Localidades.LocalidadService'.» (`Ejemplos/01-Clean/EJ-N1.7-AddApplication/SALIDA.md`, paso 4). Olvidar un `Add…` de capa no siempre frena el arranque: depende de quién pedía lo que falta, y eso es de [T-N1.10.7](#t-n1-10-7).

#### 5. Preguntas guía

- Sumás un `RepositorioDeBacheos : IBacheoRepository` en Infrastructure. ¿Qué archivos tocás, y por qué `Program.cs` no es uno de ellos?
  - *Pista:* la segunda respuesta de [T-N1.10.4, parte 2](#t-n1-10-4) y `AddInfrastructure` en la versión 3 (parte 4).
- ¿Qué pasa si dos `Add…` de capas distintas registran la misma interfaz? ¿Cuál gana, y cómo lo averiguás sin correrlo ([T-N1.10.3](#t-n1-10-3))?
  - *Pista:* el orden de las llamadas en el `Program.cs` de la versión 3, en [T-N1.10.4, parte 4](#t-n1-10-4).
- La WebAPI referencia a Infrastructure. ¿Rompe la regla de dependencia? ¿Qué uso de esa referencia sí la rompería ([T-N1.3.2](#t-n1-3-2))?
  - *Pista:* el segundo «Qué no es» de [T-N1.3.2, parte 2](#t-n1-3-2).
- ¿Cuándo no hace falta un `Add…` por proyecto? Cuando la solución tiene un solo proyecto o dos clases por capa, el `Add…` agrega un archivo sin ordenar nada; la decisión de cuántos proyectos tener es de [T-N1.7.1](#t-n1-7-1).
  - *Pista:* la escalera de [T-N1.7.1](#t-n1-7-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `Program.cs` con cuarenta `AddScoped` de clases de Infrastructure | `Program.cs` con `AddApplication()` y `AddInfrastructure(...)`; cada capa registra lo suyo |
| `AddSingleton<TramosEnMemoria>()` y el alta pide `ITramoRepository` | `AddSingleton<ITramoRepository, TramosEnMemoria>()` |
| «Con `AddInfrastructure` la WebAPI ya no depende de Infrastructure» | «La WebAPI sigue nombrando Infrastructure, sólo en `Program.cs`: es el composition root» |
| `AddApplication` que también registra repositorios | Cada `Add…` registra sólo las clases de su proyecto |

**Antipatrones.** Llamar a `AddInfrastructure` desde Application para «no ensuciar» `Program.cs`: la flecha saldría del centro. Un `Add…` que registra clases de otro proyecto. Registrar la clase y pedir la interfaz.

**Puntos clave.**
- Por interfaz: `Add…<IInterfaz, Clase>()`; por fábrica, una lambda que la crea.
- Cada proyecto expone su `Add…`; `Program.cs` llama a uno por capa.
- `Program.cs` sigue siendo el único que nombra Infrastructure.
- Olvidar un `Add…` compila; cuándo se nota depende del entorno y de quién pedía lo que falta.

#### 7. Anexo

Plantilla comentada del `Add…` de una capa:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Tramos.Application; // ¿Dónde están declaradas las interfaces que esta capa cumple?

namespace Tramos.Infrastructure;

public static class DependencyInjection
{
    // ¿Qué necesita esta capa que sólo Program.cs puede darle (la cadena de conexión, las rutas)?
    public static IServiceCollection AddInfrastructure(this IServiceCollection services, IEnumerable<string> rutas)
    {
        // ¿Qué interfaz declarada en Application cumple cada clase de esta capa? ¿Con qué vida (T-N1.3.3)?
        services.AddSingleton<ITramoRepository, TramosEnMemoria>();
        // ¿La clase necesita un dato al crearse? Entonces, una fábrica.
        services.AddSingleton<IConsultaDeRutas>(sp => new RutasConocidas(rutas));
        return services; // para poder encadenar: builder.Services.AddApplication().AddInfrastructure(...)
    }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Nombre `Add<Capa>` | ¿De qué proyecto son las clases que registra? |
| Parámetros | ¿Qué dato de la configuración necesita la capa, y quién se lo pasa? |
| Cada registro | ¿Qué interfaz, qué clase, qué vida? |
| `return services` | ¿Se puede encadenar con el `Add…` de otra capa? |

**Lista de verificación.**
- [ ] Cada proyecto con clases registrables tiene su `Add…`, y ese `Add…` sólo registra clases suyas.
- [ ] `Program.cs` llama a un `Add…` por capa y no registra clases de Infrastructure una por una.
- [ ] Cada interfaz que alguien pide tiene un registro por interfaz o por fábrica.
- [ ] Ningún proyecto de adentro llama al `Add…` de uno de afuera.

**Fuentes.** Microsoft Learn, *Dependency injection in ASP.NET Core* ([T-N1.10.3](#t-n1-10-3)). nuget.org, *Microsoft.Extensions.DependencyInjection.Abstractions* 10.0.12, https://www.nuget.org/packages/Microsoft.Extensions.DependencyInjection.Abstractions/10.0.12 (publicada el 2026-09-08; consultada el 2026-12-09, según `Directory.Packages.props`). Lab-Documentos, repositorio público, revisión `19fa5b9`: `…/MyProject.Infrastructure/DependencyInjection.cs` ([T-N1.10.2](#t-n1-10-2)) y `…/MyProject.WebAPI/Program.cs` ([T-N1.10.1](#t-n1-10-1)). Lab-E2E.WebBlazor, repositorio público, revisión `59399ba`: https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/59399ba/src/MovilidadUrbana.Web/Application/DependencyInjection.cs, https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/59399ba/src/MovilidadUrbana.Web/Program.cs, https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/59399ba/src/MovilidadUrbana.ApiWeb/Program.cs y https://github.com/hdcm-dev/Lab-E2E.WebBlazor/blob/59399ba/README.md. `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.7-AddApplication/SALIDA.md` del repositorio de guías (revisiones `aa7a889` y `264647b`). `Directory.Packages.props` de la raíz del repositorio de guías, revisión `73a6603`.

<a id="t-n1-10-7"></a>
### T-N1.10.7 Diagnóstico (cierre)

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N1.22 (AC, con `SALIDA.md`: sus dos primeros casos; el tercero se estudia en [U-N3.4](#u-n3-4)<!-- etapa 6 -->); EJ-N1.7 (E\*, ver [T-N1.10.4](#t-n1-10-4)); EJ-N1.2 (E\*, ver [T-N1.10.3](#t-n1-10-3))

#### 1. Resumen ejecutivo

**Qué se aprende.** A provocar y leer los dos errores de registro más comunes (un servicio sin registrar y un servicio de un pedido guardado dentro de uno de toda la aplicación), a saber en qué entorno los detecta .NET al arrancar y qué pasa si llegan a producción sin detectar.

**Qué se necesita.** [T-N1.10.3](#t-n1-10-3) y [T-N1.10.4](#t-n1-10-4) (registrar), [T-N1.10.6](#t-n1-10-6) (el entorno) y los ciclos de vida de [T-N1.3.3](#t-n1-3-3).

Un registro equivocado compila: el compilador no sabe qué va a pedir cada constructor en tiempo de ejecución. La pregunta es cuándo aparece el error: al arrancar, en el primer pedido, o nunca, con un dato mal guardado. Esta sección lo midió con EJ-N1.22, la versión 2 del alta del tramo más quién hizo el alta, con cada error provocado cambiando una línea y corrido en Development y en Production. El resultado responde lo que la documentación de `WebApplication.CreateBuilder` no decía: en Development, el arranque se detiene en `builder.Build()`; en Production, la aplicación arranca y el error queda adentro.

#### 2. Definición

**¿Cómo me entero, antes de que llegue el primer pedido, de que a un servicio le falta algo o quedó con una vida que no le corresponde?**

**Respuesta: arrancando en Development, donde el contenedor revisa todos los registros al construirse y detiene `builder.Build()` si encuentra uno que no puede crear o un servicio de pedido dentro de uno de aplicación.**

Resuelve encontrar el error en la máquina del practicante y no en el servidor. Microsoft describe dos revisiones. Para la validación de ámbitos: «When an app runs in the development environment and calls `CreateApplicationBuilder` to build the host, the default service provider performs checks to verify that: Scoped services aren't resolved from the root service provider. Scoped services aren't injected into singletons» ([Microsoft Learn, *Dependency injection - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview), «Scope validation»). Y para el arranque genérico, `CreateDefaultBuilder` «Enables scope validation and dependency validation when the environment is `Development`», donde la validación de dependencias es `ValidateOnBuild` ([Microsoft Learn, *.NET Generic Host in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/host/generic-host?view=aspnetcore-10.0)). Ninguna de las dos páginas lo dice para `WebApplication.CreateBuilder`, que es lo que usa la guía. **Lo midió EJ-N1.22** con el SDK 10.0.403: en Development, los dos errores detienen la aplicación en `builder.Build()`, antes de atender un pedido; en Production, la aplicación arranca (`Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md`, pasos 3 y 4). **Qué no es:** un error de compilación. Las cinco compilaciones de EJ-N1.22 (la del arranque correcto, una por cada falla y la final, con `Program.cs` repuesto) dieron 0 avisos y 0 errores. Tampoco es la causa: que un servicio de pedido guardado en uno de aplicación se quede con el primer pedido (la dependencia cautiva) es de [T-N1.3.3](#t-n1-3-3). Este tema detecta; aquel explica.

**¿Qué no ve esa revisión?**

**Respuesta: un servicio que falta y que no pide ningún servicio registrado (como el que pide una página con `[Inject]`), lo que se pide a mano sin host, y el orden del middleware.**

Resuelve no confiar de más en «arrancó en Development». Medido en tres ejemplos:
- **Una página que pide un servicio sin registrar** (EJ-N1.7, [T-N1.10.4](#t-n1-10-4)): la aplicación arranca en Development y el error sale al pedir `/localidades`, con 500. Los componentes de Blazor no son servicios registrados: la revisión no tiene qué mirar.
- **Un contenedor sin host** (EJ-N1.2, [T-N1.10.3](#t-n1-10-3)): `BuildServiceProvider()` sin opciones no revisa nada, y el error sale en `GetRequiredService`.
- **El orden del middleware** (EJ-N1.22, tercer caso, [T-N1.10.2](#t-n1-10-2)): no es un error del contenedor, y Development no lo detecta.

**Qué no es:** una garantía. Que la aplicación arranque en Development dice que los servicios registrados se pueden crear y que ninguno de aplicación guarda uno de pedido; no dice que cada página o cada ruta funcione. Eso lo dicen las pruebas ([T-N1.3.3](#t-n1-3-3) muestra una que construye la aplicación con su registro real) y el recorrido de la definición de terminado.

```mermaid
flowchart TB
  F["Registro equivocado<br/>(compila: 0 errores)"] --> DEV{"¿Entorno?"}
  DEV -->|Development| B["builder.Build() se detiene<br/>el error dice qué falta o qué vida choca"]
  DEV -->|Production| P["la app arranca"]
  P --> F1["Falla 1, sin registrar:<br/>500 en cada pedido que lo necesita"]
  P --> F2["Falla 2, Scoped en Singleton:<br/>201, pero el dato queda mal guardado"]
```

El artefacto de esta sección es la costumbre de arrancar en Development antes de entregar y de leer el error de atrás para adelante. Con él se cierra el capítulo; el `Program.cs` del alta completa se escribe en [T-N3.1.2](#t-n3-1-2)<!-- etapa 6 -->, parte 4, con EJ-N1.20.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Un alta que guarda el tramo con el autor de otro pedido es el peor error posible: responde 201 y nadie se entera. Arrancar en Development lo detiene antes | C2: el panel tiene su propio arranque y su propia revisión; sus páginas con `[Inject]` no las revisa |
| E2 | El bacheo suma servicios; cada uno puede faltar o tener la vida equivocada | — |
| E3 | No aplica en esta guía: QGIS no pasa por el contenedor. Que la autoría quede bien desde QGIS es de [U-N3.6](#u-n3-6)<!-- etapa 6 --> | — |
| E4 | «El sistema completo levanta con contenedores desde cero» (Plan de Trabajo de la PPS, Anexo B, definición de terminado, punto 4) se comprueba primero en Development: si `builder.Build()` se detiene, no levanta. En el servidor, en Production, ese mismo error no detiene nada | C3: igual en todo el compromiso |
| E5, E6 · No aplica | No agregan un arranque propio a esta guía | — |
| E7 | La tarea «el sistema levanta» incluye arrancar en Development y leer el registro antes de darla por terminada | C1: igual con B y con C |

En C1, B frente a C: con SDD, la constitución puede fijar qué registra cada capa, y se verifica igual, con EJ-N1.22 como modelo<!-- etapa 6: ART §5.1.2, U-N1.10, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N1.22 (AC, con `SALIDA.md`).** Demuestra qué pasa, y cuándo se nota, si el arranque del alta tiene uno de tres errores. Es la versión 2 de EJ-N1.21 más quién hizo el alta: `UsuarioActual`, que es Scoped, toma el nombre del usuario del pedido. Precondiciones: las del ejemplo base, más `ASPNETCORE_ENVIRONMENT` para elegir el entorno. Dónde: `Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/` del repositorio de guías, con `README.md`, `pedidos.sh` y `SALIDA.md`; revisión `aa7a889`; corrida del 2026-12-09 con `mcr.microsoft.com/dotnet/sdk:10.0.403`. Datos: `ana` da de alta `RN99990040`, `beto` da de alta `RN99990050`, y un pedido sin usuario intenta `RN99990060` (historia HC-2; ILUSTRATIVOS).

**La autenticación del ejemplo es de juguete** (ILUSTRATIVO, no es seguridad): el usuario es lo que diga el encabezado `X-Usuario`. Sirve para que cada pedido tenga un autor sin tokens. La identidad de verdad es de [U-N3.3](#u-n3-3)<!-- etapa 6 -->.

`src/EJ-N1.22.Arranque/Program.cs`, el arranque correcto; cada falla se provoca cambiando la línea que marca su comentario:

```csharp
// EJ-N1.22: el arranque correcto. Las tres fallas del ejemplo se provocan cambiando una sola línea
// de este archivo (ver README.md): las marcan los comentarios «Falla 1», «Falla 2» y «Falla 3».
using Microsoft.AspNetCore.Authentication;

var builder = WebApplication.CreateBuilder(args);

// Primera mitad: registrar.
string[] rutas = builder.Configuration.GetSection("Rutas:Conocidas").Get<string[]>() ?? [];
builder.Services.AddSingleton(new RutasConocidas(rutas));
builder.Services.AddSingleton<TramosEnMemoria>();          // Falla 1: sin esta línea
builder.Services.AddHttpContextAccessor();
builder.Services.AddScoped<UsuarioActual>();               // una por pedido: quién lo hizo
builder.Services.AddScoped<AltaDeTramo>();                 // Falla 2: AddSingleton en vez de AddScoped
builder.Services.AddScoped<ConsultaDeTramos>();

builder.Services.AddAuthentication(EncabezadoDeUsuario.Esquema)
    .AddScheme<AuthenticationSchemeOptions, EncabezadoDeUsuario>(EncabezadoDeUsuario.Esquema, null);
builder.Services.AddAuthorization();

var app = builder.Build();

// Segunda mitad: el pipeline. El orden importa: primero quién sos, después qué podés.
app.UseAuthentication();                                   // Falla 3: estas dos líneas,
app.UseAuthorization();                                    //          en el orden inverso

app.MapPost("/tramos", (AltaDeTramoRequest pedido, AltaDeTramo alta) => alta.Ejecutar(pedido) switch
{
    { Tramo: { } tramo } => Results.Created($"/tramos/{tramo.Codigo}", tramo),
    var rechazo => Results.UnprocessableEntity(new { error = rechazo.Error }),
}).RequireAuthorization();

app.MapGet("/tramos", (ConsultaDeTramos consulta) => consulta.Todos());

app.Run();
```

`AddHttpContextAccessor()` registra un servicio que da acceso al pedido en curso; `UsuarioActual` lo usa para leer el nombre. `RequireAuthorization()` pide que el alta tenga un usuario autenticado. El `switch` de la lambda es un *switch expression* de C#: devuelve 201 si el resultado trae un tramo y 422 si no.

`src/EJ-N1.22.Arranque/Tramos.cs`:

```csharp
using System.Security.Claims;
using System.Text.Encodings.Web;
using Microsoft.AspNetCore.Authentication;
using Microsoft.Extensions.Options;

// El alta de EJ-N1.21 (versión 2), más quién la hizo. Datos de la historia HC-2 del caso (ILUSTRATIVO).

public record Tramo(string Codigo, string Superficie, decimal Desde, decimal Hasta, string RegistradoPor);

public record AltaDeTramoRequest(string Codigo, string Superficie, decimal Desde, decimal Hasta);

public record ResultadoDelAlta(Tramo? Tramo, string? Error);

public class TramosEnMemoria
{
    private readonly List<Tramo> _tramos = new();

    public bool Existe(string codigo) => _tramos.Any(t => t.Codigo == codigo);
    public void Agregar(Tramo tramo) => _tramos.Add(tramo);
    public IReadOnlyList<Tramo> Todos() => _tramos.ToList();
}

public class RutasConocidas
{
    private readonly HashSet<string> _rutas;

    public RutasConocidas(IEnumerable<string> rutas) => _rutas = rutas.ToHashSet();

    public bool Existe(string ruta) => _rutas.Contains(ruta);
}

// Quién hace el pedido. Se arma una vez por pedido (Scoped), con el usuario de ese pedido.
public class UsuarioActual
{
    public UsuarioActual(IHttpContextAccessor accesor) =>
        Nombre = accesor.HttpContext?.User.Identity?.Name ?? "anónimo";

    public string Nombre { get; }
}

public class AltaDeTramo
{
    private readonly TramosEnMemoria _tramos;
    private readonly RutasConocidas _rutas;
    private readonly UsuarioActual _usuario;

    public AltaDeTramo(TramosEnMemoria tramos, RutasConocidas rutas, UsuarioActual usuario)
    {
        _tramos = tramos;
        _rutas = rutas;
        _usuario = usuario;
    }

    public ResultadoDelAlta Ejecutar(AltaDeTramoRequest pedido)
    {
        var codigo = pedido.Codigo.Trim().ToUpperInvariant();
        var ruta = codigo.Length >= 6 ? codigo[..6] : codigo;

        if (!_rutas.Existe(ruta))
            return new ResultadoDelAlta(null, $"La ruta {ruta} no existe.");
        if (_tramos.Existe(codigo))
            return new ResultadoDelAlta(null, $"El código {codigo} ya existe.");
        if (pedido.Hasta <= pedido.Desde)
            return new ResultadoDelAlta(null, "La progresiva de destino tiene que ser mayor que la de origen.");

        var tramo = new Tramo(codigo, pedido.Superficie, pedido.Desde, pedido.Hasta, _usuario.Nombre);
        _tramos.Agregar(tramo);
        return new ResultadoDelAlta(tramo, null);
    }
}

public class ConsultaDeTramos
{
    private readonly TramosEnMemoria _tramos;

    public ConsultaDeTramos(TramosEnMemoria tramos) => _tramos = tramos;

    public IReadOnlyList<Tramo> Todos() => _tramos.Todos();
}

// Autenticación de juguete (ILUSTRATIVO, no es seguridad): el usuario es lo que diga el encabezado
// X-Usuario. Sirve para ver el orden del pipeline sin tokens; la identidad real es de U-N3.3.
public class EncabezadoDeUsuario : AuthenticationHandler<AuthenticationSchemeOptions>
{
    public const string Esquema = "Encabezado";

    public EncabezadoDeUsuario(IOptionsMonitor<AuthenticationSchemeOptions> opciones,
        ILoggerFactory registro, UrlEncoder codificador)
        : base(opciones, registro, codificador) { }

    protected override Task<AuthenticateResult> HandleAuthenticateAsync()
    {
        var nombre = Request.Headers["X-Usuario"].ToString();
        if (string.IsNullOrWhiteSpace(nombre))
            return Task.FromResult(AuthenticateResult.NoResult());

        var identidad = new ClaimsIdentity([new Claim(ClaimTypes.Name, nombre)], Esquema);
        var ticket = new AuthenticationTicket(new ClaimsPrincipal(identidad), Esquema);
        return Task.FromResult(AuthenticateResult.Success(ticket));
    }
}
```

`appsettings.json` es el de EJ-N1.21 ([T-N1.10.1](#t-n1-10-1)). Los cuatro pedidos, en `pedidos.sh`:

```bash
#!/bin/bash
# Los pedidos de EJ-N1.22. Uso: ./pedidos.sh [url base]
# Cada línea: quién pide, el método y la ruta, la respuesta y, entre corchetes, el código HTTP.
B=${1:-http://localhost:5000}
p(){ printf '%-6s %s %s -> ' "${1:--}" "$2" "$3"; curl -s -X "$2" "$B$3" -H 'Content-Type: application/json' ${1:+-H "X-Usuario: $1"} ${4:+-d "$4"} -w ' [%{http_code}]\n'; }
p ana  POST /tramos '{"codigo":"RN99990040","superficie":"Pavimentada","desde":20,"hasta":31.5}'
p beto POST /tramos '{"codigo":"RN99990050","superficie":"NoPavimentada","desde":31.5,"hasta":40}'
p ""   POST /tramos '{"codigo":"RN99990060","superficie":"NoPavimentada","desde":40,"hasta":45}'
p ""   GET  /tramos
```

Cómo se corre, desde la carpeta del ejemplo (con el SDK o dentro del contenedor de Docker del ejemplo base, montando esta carpeta):

```bash
dotnet build EJ-N1.22-Errores-De-Arranque.slnx
cd src/EJ-N1.22.Arranque && ASPNETCORE_ENVIRONMENT=Development dotnet run --no-build --urls http://localhost:5000
# en otra terminal, desde la carpeta del ejemplo:
./pedidos.sh
```

**El arranque correcto**, en Development (`SALIDA.md`, paso 2): `ana` recibe 201 con `"registradoPor":"ana"`, `beto` recibe 201 con `"registradoPor":"beto"`, el pedido sin usuario recibe 401 y la consulta, 200 con los dos tramos.

**Falla 1: servicio sin registrar.** Se comenta la línea de `AddSingleton<TramosEnMemoria>()`, que `AltaDeTramo` y `ConsultaDeTramos` piden, se compila y se corre como arriba, una vez con `Development` y otra con `Production` (`SALIDA.md`, paso 3):

```bash
# desde la carpeta del ejemplo; la corrida, una vez con Development y otra con Production
sed -i 's|^builder.Services.AddSingleton<TramosEnMemoria>();|// builder.Services.AddSingleton<TramosEnMemoria>();|' src/EJ-N1.22.Arranque/Program.cs
dotnet build EJ-N1.22-Errores-De-Arranque.slnx -v q -clp:NoSummary
cd src/EJ-N1.22.Arranque && ASPNETCORE_ENVIRONMENT=Production dotnet run --no-build --urls http://localhost:5000
```

Compila con 0 errores.
- **En Development, no arranca.** `dotnet run` termina con código 134, sin atender un pedido, y el registro empieza así (`SALIDA.md`, paso 3; «…» marca una línea que se saltea acá, y la traza completa está ahí):

```text
Unhandled exception. System.AggregateException: Some services are not able to be constructed (Error while validating the service descriptor 'ServiceType: AltaDeTramo Lifetime: Scoped ImplementationType: AltaDeTramo': Unable to resolve service for type 'TramosEnMemoria' while attempting to activate 'AltaDeTramo'.) (Error while validating the service descriptor 'ServiceType: ConsultaDeTramos Lifetime: Scoped ImplementationType: ConsultaDeTramos': Unable to resolve service for type 'TramosEnMemoria' while attempting to activate 'ConsultaDeTramos'.)
…
 ---> System.InvalidOperationException: Unable to resolve service for type 'TramosEnMemoria' while attempting to activate 'AltaDeTramo'.
```

  La misma frase aparece en el segundo paréntesis para `ConsultaDeTramos`: la revisión junta todos los registros que no puede crear en un solo `AggregateException`.
- **En Production, arranca.** El host escribe «Now listening on» como siempre. Los pedidos de `ana` y `beto` y la consulta reciben 500; el pedido sin usuario sigue recibiendo 401, porque la autorización lo corta antes de que haga falta el alta. El registro de cada 500 nombra el servicio que no pudo crear: en los dos altas, «Unable to resolve service for type 'TramosEnMemoria' while attempting to activate 'AltaDeTramo'.»; en la consulta, «Unable to resolve service for type 'TramosEnMemoria' while attempting to activate 'ConsultaDeTramos'.»

**Falla 2: Scoped dentro de Singleton.** `AltaDeTramo` pasa de `AddScoped` a `AddSingleton`, y sigue pidiendo `UsuarioActual`, que es Scoped. Se compila y se corre como en la falla 1 (`SALIDA.md`, paso 4):

```bash
sed -i 's|^builder.Services.AddScoped<AltaDeTramo>();|builder.Services.AddSingleton<AltaDeTramo>();|' src/EJ-N1.22.Arranque/Program.cs
```

Compila con 0 errores.
- **En Development, no arranca.** Código 134 y:

```text
 ---> System.InvalidOperationException: Cannot consume scoped service 'UsuarioActual' from singleton 'AltaDeTramo'.
```

- **En Production, arranca y miente.** `ana` recibe 201 con `"registradoPor":"ana"`. `beto` recibe 201 con su tramo, `RN99990050`, pero con `"registradoPor":"ana"`. No hay excepción ni aviso en el registro (`SALIDA.md`, paso 4):

```text
ana    POST /tramos -> {"codigo":"RN99990040","superficie":"Pavimentada","desde":20,"hasta":31.5,"registradoPor":"ana"} [201]
beto   POST /tramos -> {"codigo":"RN99990050","superficie":"NoPavimentada","desde":31.5,"hasta":40,"registradoPor":"ana"} [201]
```

  El contenedor creó un solo `AltaDeTramo`, en el pedido de `ana`, con el `UsuarioActual` de ese pedido, y lo reusó para `beto`. Por qué pasa esto es de [T-N1.3.3](#t-n1-3-3). En el caso de estudio, la fecha y el autor de cada escritura son un punto de la definición de terminado (Plan de Trabajo de la PPS, Anexo B, punto 5: «Toda escritura que produce queda con fecha y autor»): este error lo rompe sin que nadie lo note.

**Falla 3: autorización antes de autenticación.** Development no la detecta: `ana` y `beto` reciben 401 en los dos entornos (`SALIDA.md`, paso 5). Se estudia con la identidad, en [U-N3.4](#u-n3-4)<!-- etapa 6 -->; acá sirve de contraste: no todo error de arranque es del contenedor ([T-N1.10.2](#t-n1-10-2)).

Al final de la corrida, `Program.cs` queda igual al original (`cmp`, código 0), y compila.

**Cómo leer el error.** De atrás para adelante. En «Unable to resolve service for type 'TramosEnMemoria' while attempting to activate 'AltaDeTramo'», lo que falta es el primer tipo y quien lo pedía es el segundo: se busca el registro del primero. En «Cannot consume scoped service 'UsuarioActual' from singleton 'AltaDeTramo'», el segundo vive más que el primero: se revisa la vida del segundo con [T-N1.3.3](#t-n1-3-3). El código 134 sólo dice que el proceso terminó por una excepción; el motivo está en el texto.

#### 5. Preguntas guía

- Sin correr nada: si se borra `builder.Services.AddSingleton(new RutasConocidas(rutas));` en EJ-N1.22, ¿quién se queja, cuándo y de qué, en Development y en Production? ¿Qué pedidos siguen respondiendo como antes?
  - *Pista:* «Falla 1» y «Cómo leer el error», en [T-N1.10.7, parte 4](#t-n1-10-7); quién pide `RutasConocidas`, en [T-N1.10.5, parte 2](#t-n1-10-5).
- La API arranca en el servidor y un usuario reporta que sus altas aparecen con el nombre de otra persona. ¿Qué registros revisás primero, y cómo lo reproducís sin escribir pruebas, sólo arrancando la aplicación?
  - *Pista:* «Falla 2», en [T-N1.10.7, parte 4](#t-n1-10-7), y la primera respuesta de la parte 2.
- ¿Por qué EJ-N1.7 arranca en Development sin `AddApplication`, si EJ-N1.22 no arranca sin `TramosEnMemoria`?
  - *Pista:* la segunda respuesta de [T-N1.10.7, parte 2](#t-n1-10-7) y la falla provocada de EJ-N1.7, en [T-N1.10.4, parte 4](#t-n1-10-4).
- ¿Qué parte de la definición de terminado deja sin comprobar «arrancó en Development»?
  - *Pista:* el «Qué no es» de [T-N1.10.7, parte 2](#t-n1-10-7) y la fila E4 de la parte 3.
- ¿Cuándo no aplica? En un programa sin host ni contenedor, como la versión 1 de EJ-N1.21, no hay registros que revisar: un `new` que falta es un error de compilación. Y en un contenedor armado a mano con `BuildServiceProvider()` sin opciones, la revisión no corre (EJ-N1.2).
  - *Pista:* la falla provocada de EJ-N1.2, en [T-N1.10.3, parte 4](#t-n1-10-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «En el servidor anda, así que el registro está bien» | «Arrancó en Development sin detenerse en `builder.Build()`: los servicios registrados se pueden crear y ninguno de aplicación guarda uno de pedido» |
| «Responde 201, el alta funciona» | «Responde 201 y el tramo de `beto` dice `registradoPor: ana`: hay una dependencia cautiva» |
| «Dio 134, se colgó» | «Dio 134 y el texto dice qué servicio faltaba y quién lo pedía» |
| «Arrancó en Development: está todo bien» | «Arrancó en Development; las páginas con `[Inject]` y el orden del middleware se prueban aparte» |

**Antipatrones.** Probar sólo en Production. Leer el primer renglón del error y no la frase de adentro. Cambiar a Singleton algo que «tarda en crearse» sin mirar qué pide. Confiar en el código 201 sin mirar el dato guardado.

**Puntos clave.**
- Un registro equivocado compila siempre.
- Con `WebApplication.CreateBuilder`, en Development, el arranque se detiene en `builder.Build()` si falta un servicio o si uno de aplicación guarda uno de pedido (medido con el SDK 10.0.403).
- En Production, la aplicación arranca: el primero da 500 y el segundo guarda datos equivocados sin avisar.
- La revisión no ve lo que piden las páginas, lo que se pide sin host ni el orden del middleware.

#### 7. Anexo

Plantilla comentada del registro de una corrida de diagnóstico:

| Campo | Pregunta que lo completa |
| --- | --- |
| Entorno | ¿`ASPNETCORE_ENVIRONMENT` vale Development? ¿Qué escribió «Hosting environment»? |
| ¿Arrancó? | ¿Apareció «Now listening on», o el proceso terminó con un código distinto de 0? |
| Frase del error | ¿«Unable to resolve service…» o «Cannot consume scoped service…»? |
| Tipo que falta o que choca | ¿Qué tipo nombra primero, y quién lo pedía? |
| Registro a revisar | ¿En qué `Add…` o línea de `Program.cs` está, o debería estar? |
| Lo que la revisión no ve | ¿Hay páginas con `[Inject]`, contenedores sin host o un cambio en la segunda mitad? |

**Lista de verificación.**
- [ ] La aplicación arranca en Development sin detenerse en `builder.Build()`.
- [ ] Después de arrancar, se recorre cada página y cada ruta al menos una vez.
- [ ] Ningún servicio Singleton pide en su constructor uno Scoped.
- [ ] Cada escritura guarda el autor del pedido que la hizo, comprobado con dos usuarios distintos.

**Fuentes.** Microsoft Learn, *Dependency injection - .NET* ([T-N1.10.5](#t-n1-10-5)). Microsoft Learn, *.NET Generic Host in ASP.NET Core* ([T-N1.10.1](#t-n1-10-1)). `Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md`, `Ejemplos/01-Clean/EJ-N1.7-AddApplication/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.2-Conceptos-DI/SALIDA.md` del repositorio de guías (revisión `aa7a889` la primera y `264647b` las otras dos). Plan de Trabajo de la PPS, Anexo B, «Definición de terminado», puntos 4 y 5.
