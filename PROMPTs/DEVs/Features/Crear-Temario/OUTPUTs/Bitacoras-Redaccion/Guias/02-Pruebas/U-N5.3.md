<a id="u-n5-3"></a>
## U-N5.3 Integración en proceso de la API

Marca PPS: esencial (punto 3 de la [definición de terminado](#t-n5-6-3) del Plan de Trabajo de la PPS: la regla, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»)<!-- etapa 6: PA:L239, punto 3; PC:L232 -->

**De qué va.** En [U-N3.1](#u-n3-1)<!-- etapa 6 --> la API del tramo ya responde 201 al alta válida, 400 al pedido mal formado y 422 a la regla del alta que no se cumple; falta comprobarlo en cada cambio, sin navegador, sin levantar el programa a mano y sin red. Esta unidad enseña a levantar la API entera dentro del proceso de la prueba y a hablarle como un cliente, con pedidos HTTP que viajan por memoria. Se recorre en dos pasos del caso de estudio: el alta, con su 201 y su 400 (incremento I2), y la matriz nivel × operación, con su 200 y su 403, cuando la API ya tiene niveles (incremento I4; los incrementos I0 a I7 están en la [sección 5](#mr-incrementos)<!-- etapa 6 --> del marco de referencia).

**Para quién.** Quien construye o revisa un endpoint de la API: el practicante de cualquiera de los tres perfiles del Plan, porque el punto 3 de la definición de terminado vale para toda historia que se expone en la API. Sirve al alta del tramo (escenario E1) y del bacheo (E2). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->); las cuentas del caso, consulta (nivel 1) y carga (nivel 2), en su [sección 4](#mr-actores)<!-- etapa 6 -->.

**Qué deja.** Escribir una prueba que levanta la API dentro del proceso, le manda el alta y comprueba el código, los encabezados y el cuerpo de la respuesta: 201 con `Location` para el alta válida y 400 para el pedido mal formado, cada una vista en rojo una vez con una falla provocada. Después, leer la matriz nivel × operación como un conjunto de pruebas en proceso, una por celda. Se comprueba con la evaluación que pide el temario para esta unidad, «201 y 400 con falla provocada», y con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS.

**Qué hay que saber antes.**
- [U-N5.2](#u-n5-2) (esta guía): la prueba unitaria, el doble y por qué una prueba que nunca se vio en rojo no demostró nada.
- [T-N5.1.2](#t-n5-1-2) (esta guía): los tres niveles de prueba; esta unidad es el nivel del medio.
- [U-N3.1](#u-n3-1)<!-- etapa 6 --> (guía 1, la API como adaptador de entrada): el controlador del alta, `Program.cs` y qué responde cada pedido. Allí está la tabla de códigos (201, 400, 422, 404, 405) de [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->.
- [U-N3.4](#u-n3-4)<!-- etapa 6 --> (guía 1, la autorización por niveles): las políticas y las pruebas de la matriz, que el segundo paso usa.
- La historia HC-2 (dar de alta un tramo) y la matriz nivel × operación se dan hechas en el [Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 --> y [§6](#cde-matriz)<!-- etapa 6 -->; escribir historias se aprende en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.
- Se da por sabido: levantar un contenedor con `docker run` y abrir una terminal adentro; se enseña en el complemento de Entorno, [U-N6.2](#u-n6-2)<!-- etapa 6 -->.

**Temas.** [T-N5.3.1 `WebApplicationFactory`](#t-n5-3-1)

<a id="t-n5-3-1"></a>
### T-N5.3.1 `WebApplicationFactory`

Marca PPS: esencial (definición de terminado, punto 3) · Escenarios: E1, E2 · Ejemplos: EJ-N5.2 (E, Lab-E2E.WebBlazor, revisión `59399ba`: el mecanismo, sobre SQLite); EJ-N3.3 (AC, guía 1: ver [T-N3.1.2](#t-n3-1-2)<!-- etapa 6 -->); EJ-N3.16 (AC, guía 1: ver [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->); EJ-N3.15 (AC, guía 1: ver [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->); EJ-N3.11 (AC, guía 1: ver [T-N3.4.1](#t-n3-4-1)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A levantar la API del tramo entera dentro de la prueba, con una clase de la plataforma, y a comprobar lo que responde a un pedido HTTP sin abrir un puerto ni un navegador. A elegir con qué base corre esa API y a ver la prueba en rojo una vez.

**Qué se necesita.** La API del tramo de la guía 1 (la carpeta de EJ-N3.3), el SDK de .NET 10 que fija `global.json` (10.0.403), un motor de contenedores para la base y [U-N5.2](#u-n5-2).

Una prueba unitaria llama a un método; una prueba de punta a punta (E2E) abre un navegador y entra por donde entra la persona. Entre las dos está la prueba de integración en proceso: arranca el programa de la API con su `Program.cs` dentro del proceso de la prueba, le da un cliente HTTP que habla por memoria y deja que el pedido recorra todo lo que recorrería en producción, el enlace del JSON, la validación del contrato, el controlador, el caso de uso y la base. Lo que comprueba es lo que ve un cliente de la API: un código, unos encabezados y un cuerpo. En .NET la clase que hace ese trabajo es `WebApplicationFactory`, del paquete `Microsoft.AspNetCore.Mvc.Testing`. El sistema bajo prueba ([T-N5.1.2](#t-n5-1-2)) es aquí la API entera; por eso la prueba es más lenta que una unitaria, y por eso alcanza a ver lo que una unitaria no ve: que las piezas encajan.

#### 2. Definición

**¿Cómo entro como un cliente, pero sin red?**

**Respuesta: con una prueba de integración en proceso: la API entera arranca dentro del proceso de la prueba y recibe los pedidos por memoria.**

Resuelve el punto 3 de la definición de terminado: la regla, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla». Microsoft la describe así: «Integration tests confirm that two or more app components work together to produce an expected result, possibly including every component required to fully process a request» (Microsoft Learn, *Integration tests in ASP.NET Core*, `MS-IT` en adelante). La guía de pruebas del laboratorio Lab-Documentos lo dice en una línea: es la integración que «entra por el código» y no por la red (`PAN` §3.3). **Qué no es:** una prueba E2E. Las dos pueden usar una base real; lo que cambia es el camino de entrada: «la base es real, el camino de entrada no» (`PAN` §3.3). La E2E arranca el programa como un proceso aparte y entra por el navegador ([T-N5.5.1](#t-n5-5-1)). Tampoco es la prueba unitaria del controlador: el controlador solo no sabe si `Program.cs` lo registró, si el JSON se enlaza o si la validación del contrato corre antes de la acción.

**¿Qué pieza arranca el programa de la API dentro de la prueba y le entrega un cliente HTTP que no sale a la red?**

**Respuesta: `WebApplicationFactory<Program>`, del paquete `Microsoft.AspNetCore.Mvc.Testing`: arranca el `Program.cs` de la API sobre un servidor en memoria y su `CreateClient()` devuelve el cliente.**

Resuelve el arranque sin puerto: «`WebApplicationFactory<TEntryPoint>` is used to create a `TestServer` for the integration tests. `TEntryPoint` is the entry point class of the SUT, usually `Program.cs`» (`MS-IT`). `TestServer` es el servidor en memoria: en lugar de Kestrel, el servidor web que escucha un puerto, los pedidos llegan por una llamada de método. El cliente que se obtiene «automatically follows redirects and handles cookies» (`MS-IT`), lo que importa en el segundo paso, cuando la sesión viaja en una cookie. El proyecto de pruebas referencia al de la API y nombra su clase `Program`; en los ejemplos de esta guía, `Program.cs` no declara nada para eso, y la prueba compila (EJ-N3.3, paso 1 de su `SALIDA.md`). Lo resuelve la plataforma: «In .NET 10, a source generator is used to generate the public partial class Program declaration if the programmer didn't declare it explicitly» (Microsoft Learn, *What's new in ASP.NET Core in .NET 10*). Un tutorial anterior a .NET 10 pide sumar `public partial class Program { }` al final de `Program.cs`; aquí no hace falta. **Qué no es:** levantar la API con `dotnet run` y pegarle con `curl`. Eso es una corrida a mano, con un puerto y una persona que mira la respuesta; sirve para explorar, no para repetir en cada cambio. La guía 1 la usa en EJ-N3.2 para leer la API del laboratorio.

**¿Cómo hago que la API de la prueba use otra base, desde la propia prueba, sin tocar su código ni las variables de la aplicación?**

**Respuesta: dándole a la fábrica otra configuración antes de arrancar: `WithWebHostBuilder` con `UseSetting` para una prueba, o una clase propia que hereda de la fábrica y sobrescribe `ConfigureWebHost`.**

Resuelve que la prueba no toque la base de la aplicación y que cada corrida parta del mismo estado. Microsoft: «`WithWebHostBuilder` creates a new `WebApplicationFactory` with an `IWebHostBuilder` that is further customized by configuration» (`MS-IT`). La cadena de conexión es una entrada de configuración como cualquier otra: la prueba pisa la de la aplicación y la API no se entera. **Qué no es:** cambiar de motor para que la prueba sea más fácil. El ejemplo de Microsoft cambia la base por SQLite en memoria («the SQLite provider is the recommended choice for in-memory testing», `MS-IT`), y el laboratorio usa SQLite porque es su motor de producción: no hay reemplazo (`PAN` §5.2). En el caso de estudio el motor es PostgreSQL con PostGIS: SQLite sería un doble, un *fake*, y no respondería lo que sólo la base sabe ([U-N5.4](#u-n5-4)). Por eso, y porque el punto 3 de la definición de terminado pide, si escribe, «integración contra PostGIS», las pruebas de la API del caso corren contra el motor real, en un contenedor.

```mermaid
flowchart LR
  subgraph P[Proceso de la prueba]
    T[Prueba NUnit] -->|HttpClient<br/>por memoria| S[TestServer]
    S --> A[Program.cs: validación,<br/>controlador, caso de uso]
  end
  A -->|cadena de las pruebas| B[(PostgreSQL con PostGIS<br/>en un contenedor)]
  N[Navegador o curl] -.->|red: no se usa aquí| K[Kestrel]
```

Un término de apoyo. **Código de estado:** el número de tres cifras con que la API responde; en el caso, 201 es «creado», 400 «el pedido no tiene la forma del contrato», 422 «el pedido tiene forma, pero rompe una regla del alta», 403 «identificado, sin permiso» y 401 «sin identificar» ([Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 --> y [§6](#cde-matriz)<!-- etapa 6 -->; la tabla completa es de [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->). La **falla provocada** es la de [T-N5.2.1](#t-n5-2-1): un cambio hecho a propósito para ver la prueba en rojo una vez.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo y su consulta, probadas como las ve un cliente: 201 con `Location`, 400 sin llegar a la acción, 422 de las reglas del alta, 200 de la consulta; después, 403 para la cuenta de consulta | C3 (alcance): el 201 y el 400 entran en I2; la matriz, con el 403, en I4, cuando hay niveles. C4 (superficie): la superficie fuera del catálogo es un 400 del contrato |
| E2 | El mismo mecanismo para el alta del bacheo: el pedido que no respeta el diccionario da 400 o 422 según sea forma o regla | Los ejemplos de esta guía todavía no publican el endpoint del bacheo (EJ-N3.15, `SALIDA.md`, «Lo que no se midió aquí»): su prueba en proceso queda para cuando exista |
| E3 | No aplica: el técnico de QGIS entra a la base, no a la API (`Caso-De-Estudio.md` §6, «Lo que la matriz no cubre») | Lo prueba [U-N5.4](#u-n5-4), contra la base |
| E4 | No aplica como demostración: la prueba en proceso no muestra que el sistema levanta desde cero en otra computadora; eso lo hace el sistema con Compose (complemento de Entorno, [U-N6.5](#u-n6-5)<!-- etapa 6 -->) | La base de estas pruebas sí corre en un contenedor, y nada más |
| E5, E6 | No aplica: son la extensión opcional sin conexión (cliente MAUI, contexto C2) y la revisión en oficina | La prueba del cliente móvil es de [T-N5.5.3](#t-n5-5-3) |
| E7 | No aplica: va antes del código | El criterio de HC-2 que esta prueba demuestra sale de [U-N5.6](#u-n5-6) |

En C1 (el método) la prueba es la misma; cambia de dónde sale el caso: de los criterios de la historia en el desarrollo tradicional, o de la matriz criterio → prueba de la spec en SDD ([U-N5.6](#u-n5-6); la guía 5, [U-N8.4](#u-n8-4)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

El paso del caso conducido es el alta del tramo de la historia HC-2. Primero el alta en proceso, con su 201 y su 400; después la matriz, con su 200 y su 403. Entra la API de la guía 1; sale una prueba que la guía 1 ya corrió en cada paso y que la guía 5 vuelve a usar para verificar contra la spec.

**EJ-N5.2 (E).** Demuestra el mecanismo en el laboratorio Lab-E2E.WebBlazor: una fábrica propia, `ApiWebApplicationFactory`, que hereda de `WebApplicationFactory<Program>`, sobrescribe `ConfigureWebHost` y apunta la cadena de conexión a un archivo SQLite nuevo por corrida (líneas 10 a 18), que borra al terminar (líneas 20 a 24); y la clase `LocalidadesTests`, que da de alta una localidad y espera 201 con `Location` (líneas 43 a 57) y manda campos inválidos y espera 400 con un error por campo (líneas 59 a 69). Precondiciones: el repositorio público `hdcm-dev/Lab-E2E.WebBlazor` en la revisión `59399ba`. Resultado esperado, registrado en el laboratorio (esta guía no lo volvió a correr): las pruebas de la API, 13 de 13 en verde (`evidencia/2026-09-12-capas-y-api/api-tests.log`, revisión `3b53d14`), y una falsificación, responder 200 en lugar de 201, que pone un caso en rojo (1 de 11, `api-falsificacion-201.log`, revisión `88e5caa`). Los dos registros son anteriores a la revisión `946d023`, que en las pruebas sólo cambia nombres (la fábrica se llamaba `FabricaDeApi`); de esa revisión el laboratorio deja el total en el mensaje del commit («49+13+18 unitarias/API/VM»), sin la salida de la corrida. Dónde: `tests/MovilidadUrbana.ApiWeb.Tests/ApiWebApplicationFactory.cs` y `LocalidadesTests.cs`, en `59399ba`. SQLite es aquí el motor del laboratorio, no un doble (`PAN` §5.2); para el caso, ver la tercera pregunta de la parte 2.

**EJ-N3.3 (AC, guía 1).** Demuestra la prueba en proceso del alta del tramo contra el motor real: 201 con `Location`, 400 al pedido que no tiene la forma del contrato, 422 a la regla del alta, sin escribir nada, y la falla provocada que la prueba ve aunque el programa compile. Precondiciones: la carpeta de la API del tramo, el SDK de la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403` y una base `postgis/postgis:18-3.7` en un contenedor; el paquete `Microsoft.AspNetCore.Mvc.Testing` 10.0.11 y NUnit 4.3.2, del `Directory.Packages.props` de la raíz. Resultado esperado, medido: las 15 pruebas de la API en verde (paso 6 de su `SALIDA.md`); con la falla provocada, 14 de 15 en rojo (paso 7). Dónde: `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/`, con su `SALIDA.md` (corrida del 2026-12-09), código en la revisión `883da15`. EJ-N3.16, el paso siguiente de la cadena, trae la misma `ApiConBase.cs` y el mismo `AltaYConsultaTests.cs`, salvo un comentario y una prueba de la consulta, y suma la compuerta del contrato de salida, con su propia falla provocada: la enseña [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->.

**El proyecto de pruebas.** `tests/EJ-N3.3.Tramos.WebAPI.Tests/EJ-N3.3.Tramos.WebAPI.Tests.csproj`, completo:

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.WebAPI.Tests</RootNamespace>
    <AssemblyName>Tramos.WebAPI.Tests</AssemblyName>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
    <IsPackable>false</IsPackable>
    <IsTestProject>true</IsTestProject>
  </PropertyGroup>

  <!-- Las versiones salen del Directory.Packages.props de la raíz del repo. -->
  <ItemGroup>
    <!-- Mvc.Testing levanta la API dentro del proceso de la prueba (WebApplicationFactory): la guía 2 la enseña. -->
    <PackageReference Include="Microsoft.AspNetCore.Mvc.Testing" />
    <PackageReference Include="Microsoft.NET.Test.Sdk" />
    <PackageReference Include="NUnit" />
    <PackageReference Include="NUnit3TestAdapter" />
  </ItemGroup>

  <ItemGroup>
    <Using Include="NUnit.Framework" />
  </ItemGroup>

  <ItemGroup>
    <ProjectReference Include="..\..\src\EJ-N3.3.Tramos.WebAPI\EJ-N3.3.Tramos.WebAPI.csproj" />
  </ItemGroup>

</Project>
```

Cuatro cosas que importan aquí. Los `PackageReference` no llevan versión: la fija el `Directory.Packages.props` de la raíz, que reúne las versiones de todo el repositorio (`Microsoft.AspNetCore.Mvc.Testing` 10.0.11 y NUnit 4.3.2). `Microsoft.AspNetCore.Mvc.Testing` es el paquete que trae la fábrica. `RootNamespace` y `AssemblyName` le sacan al proyecto el prefijo del ejemplo: por eso la salida nombra `Tramos.WebAPI.Tests.dll`. Y la `ProjectReference` a la API es la que deja nombrar su `Program`; `<Using Include="NUnit.Framework" />` ahorra ese `using` en cada archivo de pruebas.

**La base de las pruebas de la API.** `tests/EJ-N3.3.Tramos.WebAPI.Tests/Api/ApiConBase.cs`, completo (el de EJ-N3.16 es idéntico). Es el archivo que enseña este tema: cada clase de pruebas de la API hereda de él.

```csharp
using System.Net;
using System.Text;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Npgsql;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence;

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
/// </summary>
public abstract class ApiConBase
{
    public const string Variable = "ConnectionStrings__TramosPruebas";

    private string _conexion = "";
    private WebApplicationFactory<Program> _fabrica = null!;
    protected HttpClient Cliente { get; private set; } = null!;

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

Cómo se lee, de arriba abajo:
- **La fábrica** (`LevantarLaApi`): una sola vez por clase (`[OneTimeSetUp]`), crea la fábrica con `WithWebHostBuilder`, le pasa la cadena de las pruebas como la cadena `Tramos` de la aplicación y pide el cliente. La aplicación lee `Tramos` con `GetConnectionString("Tramos")` y no sabe que está dentro de una prueba (`src/EJ-N3.3.Tramos.WebAPI/Program.cs`, línea 9).
- **Sin variable, ignorada:** `Assert.Ignore` deja la prueba como `Skipped`, no en rojo. Es una decisión del ejemplo, para que las pruebas sin base corran en cualquier computadora; la parte 6 dice qué riesgo trae.
- **La base de cada prueba** (`BaseDelConjuntoDeEjemplo`): antes de cada prueba (`[SetUp]`) comprueba que la API apunta a la base de las pruebas, la borra, le aplica las migraciones y siembra el conjunto de ejemplo del caso (ILUSTRATIVO). La fábrica expone el contenedor de servicios de la API (`_fabrica.Services`): la prueba usa el mismo `TramosDbContext` que usa la API.
- **La lectura aparte** (`TramosConCodigoAsync`): cuenta en la base, sin pasar por la API, lo que quedó escrito. Así una prueba puede comprobar que un rechazo no escribió nada.
- **El pedido** (`PedirAsync`): manda el pedido por el cliente de la fábrica e imprime el pedido y la respuesta entera. Esa impresión es la salida que se ve abajo.

**Las pruebas del paso 1.** `tests/EJ-N3.3.Tramos.WebAPI.Tests/Api/AltaYConsultaTests.cs`, en la carpeta del ejemplo, tiene 15 pruebas; aquí van tres, las que muestra la salida de abajo, y el archivo entero está en esa ruta. Hereda de `ApiConBase`; cada prueba manda un pedido y espera el código que fija la historia HC-2, y las de un rechazo leen la base aparte para comprobar que no se escribió nada:

```csharp
using System.Net;
using System.Text.Json;

namespace Tramos.WebAPI.Tests.Api;

/// <summary>
/// El alta (POST /api/tramos) y la consulta (GET /api/tramos/{id}) con cada código de respuesta: los criterios de
/// HC-2 del caso, los del diccionario de datos y los del contrato. El controlador no tiene reglas: los 422 salen del
/// dominio y del caso de uso, y los 400 del contrato de entrada, antes de llegar a la acción.
/// </summary>
[Category("Base")]
[NonParallelizable]
public class AltaYConsultaTests : ApiConBase
{
    private const string AltaValida =
        """{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}""";

    [Test]
    public async Task Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200()
    {
        var (estado, respuesta, cuerpo) = await PedirAsync(HttpMethod.Post, "/api/tramos", AltaValida);
        Assert.That(estado, Is.EqualTo(HttpStatusCode.Created));
        Assert.That(cuerpo, Is.Empty);

        var (consulta, _, json) = await PedirAsync(HttpMethod.Get, respuesta.Headers.Location!.AbsolutePath);
        Assert.That(consulta, Is.EqualTo(HttpStatusCode.OK));

        // La consulta devuelve la entidad tal cual (a propósito; EJ-N3.16 lo corrige): los campos que salen.
        using var documento = JsonDocument.Parse(json);
        var campos = documento.RootElement.EnumerateObject().Select(p => $"{p.Name} ({p.Value.ValueKind})");
        TestContext.Out.WriteLine($"Campos publicados: {string.Join(", ", campos)}");
    }

    // … (el mismo código otra vez: 422)

    [Test]
    public async Task Una_ruta_que_no_existe_422_lo_rechaza_el_caso_de_uso_sin_escribir()
    {
        var (estado, _, cuerpo) = await PedirAsync(HttpMethod.Post, "/api/tramos",
            """{"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}""");

        Assert.That(estado, Is.EqualTo(HttpStatusCode.UnprocessableEntity));
        Assert.That(cuerpo, Does.Contain("La ruta RN1234 no existe."));
        Assert.That(await TramosConCodigoAsync("RN12340010"), Is.Zero);
    }

    // … (seis pruebas más de 422: el formato del código, el destino, el rango, los decimales y, con dos casos, el código que falta)

    [Test]
    public async Task Falta_un_dato_400_sin_llegar_a_la_accion()
    {
        var (estado, _, cuerpo) = await PedirAsync(HttpMethod.Post, "/api/tramos",
            """{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}""");

        Assert.That(estado, Is.EqualTo(HttpStatusCode.BadRequest));
        Assert.That(cuerpo, Does.Contain("ProgresivaDestinoKm"));
    }

    // … (las de la superficie, el cuerpo que no es JSON, el 404 y el 405)
}
```

`[Category("Base")]` marca las pruebas que piden base, para poder correrlas aparte ([U-N5.8](#u-n5-8) decide qué categoría corre en cada integración). NUnit no corre pruebas en paralelo si nadie se lo pide («By default, tests are not parallel», documentación de NUnit, `[Parallelizable]`); `[NonParallelizable]` deja dicho que éstas no pueden, porque cada una borra la base. Lo que las separa de las pruebas de Infrastructure, que pueden correr a la vez, es la base con `_api` al final del nombre (`LevantarLaApi`, en `ApiConBase`).

**Para reproducirlo.** Desde la raíz del repositorio de guías, se abren dos contenedores: la base, sin puertos publicados y con los datos en memoria, y el SDK, en la red de la base (`SALIDA.md` de EJ-N3.3, «Qué se corrió»). La clave `guias` es la del contenedor de prueba, ILUSTRATIVA:

```bash
docker run -d --rm --name ej-n3-3-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

docker run --rm -it --network container:ej-n3-3-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Adentro del segundo:

```bash
dotnet build EJ-N3.3-Endpoints-Tramo.slnx
dotnet test EJ-N3.3-Endpoints-Tramo.slnx --no-build --filter "Category!=Base"
dotnet test tests/EJ-N3.3.Tramos.WebAPI.Tests/EJ-N3.3.Tramos.WebAPI.Tests.csproj --no-build \
  --filter "Category=Base" --logger "console;verbosity=detailed"
```

Al terminar, `docker stop ej-n3-3-pg` desde otra terminal.

La segunda orden corre sin base: en la API pasan 2 pruebas (paso 3), las de `SuperficieTests.cs`; una de ellas, `Capas_responde_las_cuatro_capas_que_alcanza_la_WebAPI`, ya es una prueba en proceso, con `new WebApplicationFactory<Program>()` y un `GET /capas` que no toca la base. La tercera corre las 15 de `AltaYConsultaTests`. Resultado, medido (`SALIDA.md`, paso 6: tres de las quince, y `[…]` marca lo que se omite; el Id y el `traceId` cambian en cada corrida):

```text
  Passed Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200 [1 s]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
 < 201 Created
 < Location: http://localhost/api/tramos/339a4822-24d6-4f86-b615-bbc4c239e758
 
 > GET /api/tramos/339a4822-24d6-4f86-b615-bbc4c239e758
 < 200 OK
 < Content-Type: application/json; charset=utf-8
 < {"id":"339a4822-24d6-4f86-b615-bbc4c239e758","codigo":{"valor":"RN99990040","ruta":"RN9999"},"superficie":1,"progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500,"longitudKm":11.500,"estaIncompleto":false}
[…]
  Passed Falta_un_dato_400_sin_llegar_a_la_accion [164 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}
 < 400 Bad Request
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"ProgresivaDestinoKm":["The ProgresivaDestinoKm field is required."]},"traceId":"00-1640e4303216d3d0560e8361c4350d0d-34dce35c52fc42bd-00"}
[…]
  Passed Una_ruta_que_no_existe_422_lo_rechaza_el_caso_de_uso_sin_escribir [467 ms]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
 < 422 Unprocessable Entity
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"La ruta RN1234 no existe.","traceId":"00-ede8ea1cbb9e81584b269228446380c9-a850b8f9be26af1d-00"}
[…]
Test Run Successful.
Total tests: 15
     Passed: 15
```

Cuatro cosas que se leen en esa salida. El `Location` dice `http://localhost`: no hay puerto, porque no hay red. El 201 no viene con cuerpo: el alta devuelve sólo la dirección del tramo nuevo, y la consulta de esa dirección da el 200. El 400 llega en `application/problem+json`, el formato de error de HTTP que presenta [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->, con el campo que falta en `errors`, y lo da la validación del contrato antes de la acción; el 422 llega en el mismo formato, con la regla rota en `detail`. Y la consulta devuelve todavía la entidad tal cual (`"superficie":1`, el código como objeto): es el atajo que corrige EJ-N3.16.

**El 400 del alta, frente al 422.** La historia HC-2 lo fija así: «Una regla del alta responde 422, y la forma del pedido, 400» (`Caso-De-Estudio.md` §3.2). En `AltaYConsultaTests` se ve prueba por prueba: 400 por una progresiva que falta, por la superficie `Ripio`, por `pavimentada` en minúscula y por un JSON cortado; 422 por el código repetido, la ruta que no existe, el formato del código, las progresivas al revés, la progresiva fuera de rango, los decimales de más y el código vacío o ausente. Qué responde cada código y quién lo produce lo enseña [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->; aquí importa que la prueba en proceso ve los dos, porque el pedido recorre la validación del contrato y el caso de uso.

**La falla provocada: `Program.cs` sin `app.MapControllers()`** (EJ-N3.3, paso 7). Las órdenes, adentro del contenedor del SDK; la primera guarda una copia, y la última deshace el cambio:

```bash
cp src/EJ-N3.3.Tramos.WebAPI/Program.cs /tmp/Program.cs
sed -i '/app.MapControllers();/d' src/EJ-N3.3.Tramos.WebAPI/Program.cs
diff /tmp/Program.cs src/EJ-N3.3.Tramos.WebAPI/Program.cs
dotnet test tests/EJ-N3.3.Tramos.WebAPI.Tests/EJ-N3.3.Tramos.WebAPI.Tests.csproj --filter "Category=Base"
cp /tmp/Program.cs src/EJ-N3.3.Tramos.WebAPI/Program.cs
```

Resultado, medido (el cambio, dos de las catorce pruebas en rojo y el total; `[…]` marca lo que se omite):

```text
31d30
< app.MapControllers();        // sin esta línea, ningún controlador recibe pedidos

  Failed Alta_valida_201_con_la_ubicacion_y_la_consulta_de_esa_ubicacion_200 [1 s]
  Error Message:
     Assert.That(estado, Is.EqualTo(HttpStatusCode.Created))
  Expected: Created
  But was:  NotFound
[…]
  Failed Falta_un_dato_400_sin_llegar_a_la_accion [409 ms]
  Error Message:
     Assert.That(estado, Is.EqualTo(HttpStatusCode.BadRequest))
  Expected: BadRequest
  But was:  NotFound
[…]
Failed!  - Failed:    14, Passed:     1, Skipped:     0, Total:    15, Duration: 4 s - Tramos.WebAPI.Tests.dll (net10.0)
```

Compila y arranca, y cada pedido da 404: sólo pasa la prueba del Id inexistente, que esperaba 404. El compilador no lo ve; la prueba en proceso sí, porque recorre `Program.cs` entero.

**El límite de esta falla.** Sin `MapControllers` todo da 404, y cualquier prueba que espere otro código se pone roja: muestra que se mira el 201 y el 400, no que el 400 separe la forma de la regla. Esa frontera la pone a prueba otra falla de EJ-N3.3 (paso 12, salida en la revisión `b2428a1`): con `[Required]` en el código del contrato, el código vacío y el que falta dan 400 en lugar de 422, y las dos pruebas `Sin_codigo_422_lo_rechaza_el_caso_de_uso` se ponen rojas con `Expected: UnprocessableEntity` y `But was:  BadRequest`.

**La falla que pone en rojo sólo el 400: la progresiva de destino sin `[Required]`.** Es la falla del otro lado de la frontera: la forma del pedido deja de mirarse. Las órdenes, adentro del contenedor del SDK y en la carpeta de EJ-N3.3, como las de `MapControllers`; la última deshace el cambio:

```bash
cp src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs /tmp/AltaDeTramoRequest.cs
sed -i 's/^    \[Required\] decimal? ProgresivaDestinoKm);/    decimal? ProgresivaDestinoKm);/' src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs
diff /tmp/AltaDeTramoRequest.cs src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs
dotnet test tests/EJ-N3.3.Tramos.WebAPI.Tests/EJ-N3.3.Tramos.WebAPI.Tests.csproj --filter "Category=Base" --logger "console;verbosity=detailed"
cp /tmp/AltaDeTramoRequest.cs src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs
```

Resultado, medido el 2026-12-09 (el cambio, la única prueba en rojo, su pedido y el total; `[…]` marca lo que se omite, y el `traceId` cambia en cada corrida):

```text
18c18
<     [Required] decimal? ProgresivaDestinoKm);
---
>     decimal? ProgresivaDestinoKm);
[…]
  Failed Falta_un_dato_400_sin_llegar_a_la_accion [108 ms]
  Error Message:
     Assert.That(estado, Is.EqualTo(HttpStatusCode.BadRequest))
  Expected: BadRequest
  But was:  InternalServerError
[…]
  Standard Output Messages:
 > POST /api/tramos
 > {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}
 < 500 Internal Server Error
 < Content-Type: application/problem+json; charset=utf-8
 < {"type":"https://tools.ietf.org/html/rfc9110#section-15.6.1","title":"An error occurred while processing your request.","status":500,"traceId":"00-686b74367901518e362c2fc4f01cb8e6-a808bf31f17f8e6a-00"}
[…]
Test Run Failed.
Total tests: 15
     Passed: 14
     Failed: 1
```

Con el contrato repuesto, la misma orden sin `--logger` da `Passed!  - Failed:     0, Passed:    15, Skipped:     0, Total:    15`. Se pone roja una sola prueba, la del 400, y las otras catorce siguen en verde: los 422 de las reglas y los 400 de la superficie no dependen de ese atributo. El rojo, además, no dice 422 sino 500. Según el código del controlador (la salida no muestra la excepción), sin el atributo el pedido entra a la acción, y la acción da por hecho que la validación ya lo había rechazado («Los ! son seguros: [ApiController] ya rechazó el pedido si faltaba la superficie o una progresiva», `TramosController.cs`): lee `request.ProgresivaDestinoKm!.Value` sobre un nulo, y la regla del destino mayor que el origen nunca llega a mirarse. Si el contrato pierde un `[Required]`, ninguna regla del alta ocupa su lugar: la frontera del lado del 400 la cuida esta prueba sola.

**Otra falla de la cadena que sólo ve la prueba en proceso.** Sin quien diga el autor (EJ-N3.15, paso 8, revisión `aa7a889`): con la línea que registra el autor borrada de `Program.cs`, la prueba del alta válida espera `Created` y recibe `InternalServerError`, y no queda ninguna fila escrita (paso 8b).

**EJ-N3.15 y EJ-N3.11 (AC, guía 1): el paso 2, la matriz.** Demuestran la matriz nivel × operación del caso, una prueba en proceso por celda: la cuenta de consulta (nivel 1), la de carga (nivel 2) y quien no se identificó, contra cada operación que la API publica. Precondiciones: las de EJ-N3.3 más la identidad de [U-N3.3](#u-n3-3)<!-- etapa 6 --> y los niveles de [U-N3.4](#u-n3-4)<!-- etapa 6 -->. La base de las pruebas suma a la de arriba el ingreso con la cookie y las cuentas de ejemplo, con las que ingresa antes de pedir: la base con la cookie está completa en [T-N3.3.1](#t-n3-3-1)<!-- etapa 6 -->, lo que suma para las cuentas de la matriz (`ClienteDe`, `ClienteSinSesion`) va como `diff` en [T-N3.4.3](#t-n3-4-3)<!-- etapa 6 -->, y la clase de la matriz, `MatrizNivelPorOperacionTests.cs`, completa y comentada, en [T-N3.4.1](#t-n3-4-1)<!-- etapa 6 -->. La de EJ-N3.15 es la misma clase que la de EJ-N3.11, sin cambios. Resultado esperado, medido en EJ-N3.11 (`SALIDA.md`, paso 5, revisión `aa7a889`), que imprime cada celda con su pedido y su respuesta:

| Operación | Nivel 1 · Consulta | Nivel 2 · Carga | Sin identificar |
| --- | --- | --- | --- |
| Consultar un tramo | 200 | 200 | 401 |
| Consultar los tramos de una ruta | 200 | 200 | 401 |
| Dar de alta un tramo | 403 | 201 (y sólo éste escribe) | 401 |

Para ver cada celda con su pedido y su respuesta, la carpeta es la de EJ-N3.11, y la base y el SDK se abren con el nombre de ese ejemplo (su `SALIDA.md`, «Qué se corrió», trae las dos órdenes `docker run` completas). Adentro:

```bash
dotnet build EJ-N3.11-Politicas-Por-Nivel.slnx -v q -nologo
export ConnectionStrings__TramosPruebas="Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias"
dotnet test tests/EJ-N3.11.Tramos.WebAPI.Tests --no-build \
  --filter "FullyQualifiedName~MatrizNivelPorOperacionTests|FullyQualifiedName~SeguroPorDefectoTests|FullyQualifiedName~PrimerAdministradorTests|FullyQualifiedName~DocumentoDeLaSesionTests" \
  --logger "console;verbosity=normal"
```

Resultado, medido (`SALIDA.md` de EJ-N3.11, paso 5: la celda «nivel 1 · dar de alta»; el `traceId` cambia en cada corrida):

```text
# Dar de alta un tramo · Nivel1
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 403 Forbidden
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.4","title":"Forbidden","status":403,"traceId":"00-82d7b5e473a9714c4333b08a682a8120-b2864c87334de593-00"}
```

El 403 llega como `403 Forbidden` en `application/problem+json`, sin `Location`: la API no manda a una página de «acceso denegado». Con un cuerpo inválido, el nivel 1 recibe 403 sin que se mire el cuerpo, y el nivel 2 recibe el 422 o el 400 de la validación: la autorización va antes. En EJ-N3.15 las mismas pruebas corren dentro de la suite con base: 61 de 61 en la API (paso 5). **Su falla provocada** es la del alta sin su política de nivel (EJ-N3.11, paso 6): 4 de 6 en rojo, y el nivel 1 da de alta (201) y el tramo queda escrito. La suite completa de EJ-N3.15 corre en su carpeta, con la misma variable y `dotnet test EJ-N3.15-Autor-Sin-Suplantacion.slnx`, y da sólo los totales por proyecto.

**Lo que no mide este tema.** Con qué cuenta de la base escribe la API: las pruebas de la API entran como `postgres`, el superusuario del contenedor (EJ-N3.15, `SALIDA.md`, «Lo que sirve a quien escribe»). Qué puede y qué no puede la cuenta de la aplicación, y la fecha y el autor que escribe la base, son de [U-N5.4](#u-n5-4).

#### 5. Preguntas guía

- ¿Qué entra por memoria en esta prueba y qué entraría por la red si el mismo pedido lo hiciera un cliente real?
  *Pista:* el diagrama de la parte 2 y el `Location` de la salida del paso 1, en la parte 4.
- ¿Qué base usa la fábrica, de dónde sale su cadena y qué no puede verificar con ella?
  *Pista:* `LevantarLaApi` en `ApiConBase.cs`, la tercera pregunta de la parte 2 y «Lo que no mide este tema», en la parte 4.
- Si un compañero borra `app.MapControllers()`, ¿por qué el compilador no se queja y qué prueba lo nota?
  *Pista:* «La falla provocada» y «El límite de esta falla», en la parte 4.
- Un pedido de alta sin `progresivaDestinoKm` y otro con un código repetido: ¿qué código espera cada prueba y quién produce cada respuesta?
  *Pista:* «El 400 del alta, frente al 422», en la parte 4, y la historia HC-2 de `Caso-De-Estudio.md` §3.2.
- Corrés las pruebas de la API en una computadora sin la variable `ConnectionStrings__TramosPruebas`. ¿Qué ves, y por qué no es un verde?
  *Pista:* `Assert.Ignore` en `ApiConBase.cs` y el segundo antipatrón de la parte 6.
- Para escribir la celda «nivel 1 · dar de alta», ¿qué tiene que cambiar en la base de las pruebas, y qué sigue igual?
  *Pista:* el paso 2, en la parte 4.
- ¿Cuándo no aplica? Cuando la pregunta es una regla que se responde con entrada y salida (va unitaria, [U-N5.2](#u-n5-2)), cuando sólo la base la sabe ([U-N5.4](#u-n5-4)) o cuando la promesa es de la pantalla ([U-N5.5](#u-n5-5)).
  *Pista:* la regla de [T-N5.1.4](#t-n5-1-4), «la capa más adentro donde puedo responder la pregunta».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La prueba llama al método del controlador y compara lo que devuelve | La prueba manda un pedido HTTP a la API entera, por el cliente de la fábrica, y compara código, encabezados y cuerpo |
| El alta se da por buena si responde 201 | El 201 con su `Location`, y la consulta de esa dirección; un rechazo, además, se comprueba leyendo la base aparte (`TramosConCodigoAsync`) |
| Las pruebas de la API usan la cadena de la aplicación | La fábrica recibe la cadena de las pruebas y la prueba comprueba que la API apunta a esa base |
| Las pruebas comparten la base y dependen del orden | Cada prueba borra, migra y siembra su base; las clases que la borran no corren en paralelo |
| La API de la prueba corre sobre SQLite «porque es más rápido» y el proyecto usa PostgreSQL | La API de la prueba corre sobre el motor del proyecto, en un contenedor |

**Antipatrones.**
- *Llamarla E2E porque usa la base real:* el camino de entrada es el código, no la red (`PAN` §3.3).
- *El verde que no corrió:* sin la variable, las pruebas con base quedan `Skipped`, no en rojo (EJ-N3.3, paso 9: las 15 ignoradas). Quien integra tiene que mirar cuántas se saltearon; [U-N5.8](#u-n5-8) decide dónde corren.
- *Probar todo por la API:* una regla del dominio que se responde con entrada y salida va en una unitaria ([U-N5.2](#u-n5-2)); por la API se prueba que las piezas encajan.
- *Mirar sólo el código:* en EJ-N3.16, la consulta que devuelve la entidad sin traducirla al contrato sigue dando 200, y sólo la prueba que mira el cuerpo lo nota ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->).
- *Una prueba que nunca se vio en rojo.*

**Puntos clave.**
- La prueba en proceso arranca `Program.cs` entero dentro de la prueba y le habla por memoria: ve lo que ve un cliente, sin red.
- `WebApplicationFactory<Program>` arranca la API; `WithWebHostBuilder` le cambia la configuración; `CreateClient` da el cliente.
- La base de la prueba es la del motor del proyecto, propia de las pruebas y sembrada en cada prueba.
- 201 y 400 primero; 200 y 403 cuando hay niveles; cada uno visto en rojo una vez.

#### 7. Anexo

La prueba en proceso de un endpoint es el artefacto de este tema. Comentada, por partes:

| Parte de la prueba | Pregunta que la guía |
| --- | --- |
| La fábrica y su configuración | ¿Qué `Program` arranco, y qué configuración le cambio para que no toque lo de la aplicación? |
| La base de la prueba | ¿Es el motor del proyecto? ¿Cada prueba parte del mismo estado? ¿Compruebo que la API apunta a ella? |
| Quién llama | ¿Con qué cuenta, o sin ninguna? ¿Esa cuenta puede hacer la operación, o lo que pruebo es el rechazo? |
| El pedido | ¿Qué verbo, qué ruta y qué cuerpo, y de qué criterio de la historia sale? |
| El código esperado | ¿Es el que fija el caso (201, 400, 422, 403…), y no el que devolvió la primera corrida? |
| Los encabezados y el cuerpo | ¿Qué otra cosa promete la respuesta: `Location`, `application/problem+json`, los campos decididos? |
| La lectura aparte | Si la prueba es de un rechazo, ¿compruebo en la base que no se escribió nada? |
| La falla provocada | ¿Qué cambio en el código la pone en rojo, y lo deshice después? |

**Lista de verificación.**
- [ ] La prueba arranca la API con `WebApplicationFactory<Program>` y le habla con el cliente de la fábrica.
- [ ] La cadena de conexión de la prueba es propia de las pruebas y la prueba comprueba que la API la usa.
- [ ] La base es el motor del proyecto, en un contenedor, y cada prueba la deja en el mismo estado.
- [ ] Cada código esperado sale del caso de estudio (HC-2 o la matriz), no de una corrida.
- [ ] El alta válida comprueba el 201 y su `Location`; el rechazo, su código y que no se escribió nada.
- [ ] Cada prueba se vio en rojo una vez, con la falla provocada anotada.
- [ ] Las pruebas que piden base llevan su categoría, y la corrida dice cuántas se saltearon.

**Fuentes.**
- Microsoft Learn, [*Integration tests in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests?view=aspnetcore-10.0) (`MS-IT`), actualizada el 2026-12-03, consultada el 2026-12-09.
- Microsoft Learn, [*What's new in ASP.NET Core in .NET 10*](https://learn.microsoft.com/en-us/aspnet/core/release-notes/aspnetcore-10.0), actualizada el 2026-11-03, consultada el 2026-12-09.
- NUnit, [*Parallelizable*](https://docs.nunit.org/articles/nunit/writing-tests/attributes/parallelizable.html), consultada el 2026-12-09.
- NuGet, [`Microsoft.AspNetCore.Mvc.Testing` 10.0.11](https://www.nuget.org/packages/Microsoft.AspNetCore.Mvc.Testing/10.0.11), publicada el 2026-08-11; la vigente es 11.0.1 (2026-12-08), un salto de versión mayor que esta guía no corrió. [`NUnit` 4.3.2](https://www.nuget.org/packages/NUnit/4.3.2), publicada el 2024-12-28. Consultadas el 2026-12-09.
- `PAN`: *Panorama de pruebas automatizadas*, del repositorio público `hdcm-dev/Lab-Documentos`, `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md`, §3.3, §5.2 y §7.6, en la revisión `82b2fe1` (2026-09-28), consultada el 2026-12-09.
- EJ-N5.2: repositorio público `hdcm-dev/Lab-E2E.WebBlazor`, `tests/MovilidadUrbana.ApiWeb.Tests/`, en `59399ba`; sus registros, en `evidencia/2026-09-12-capas-y-api/` (`3b53d14` y `88e5caa`).
- En este repositorio: `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/` y `EJ-N3.16-DTO-Y-Mapeo/` (código en `883da15`; los pasos 11 y 12 de sus `SALIDA.md`, en `b2428a1`), `EJ-N3.15-Autor-Sin-Suplantacion/` y `EJ-N3.11-Politicas-Por-Nivel/` (en `aa7a889`), cada uno con su `SALIDA.md`; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2 y §6.
