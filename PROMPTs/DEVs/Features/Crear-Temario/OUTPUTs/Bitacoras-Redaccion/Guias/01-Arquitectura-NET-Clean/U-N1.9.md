<a id="u-n1-9"></a>
## U-N1.9 Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases

Marca PPS: esencial (la apertura, porque sin ella el cierre no tiene con qué comparar; el cierre ejercita el punto 2 de la definición de terminado del Plan de Trabajo de la PPS, [T-N5.6.3](#t-n5-6-3))

**Qué es.** Antes de aprender Clean conviene mirar cómo se escribe hoy, casi siempre, el alta de un tramo: una página con un formulario, un servicio que guarda y una clase que es la tabla. Esta unidad toma esa alta ya escrita, EJ-N1.17, la lee sin cambiarla y marca dónde duele: qué hay que levantar para comprobar una regla y a quién le llega una columna nueva. No se trata de mostrar un error: con una aplicación y pocas reglas, ese esquema es una arquitectura legítima. Se lee en dos bloques. La apertura, acá, abre la guía con el esquema conocido y sus cuatro problemáticas. El cierre, después de [U-N1.5](#u-n1-5), vuelve al mismo código con lo aprendido y responde en qué capa de Clean va cada clase y qué pregunta la ubicó.

**Para quién.** El practicante (perfiles A, B y C del Plan) que va a construir el alta del tramo (E1) y la del bacheo (E2), con el método tradicional o con SDD (desarrollo guiado por especificaciones: el código se escribe con asistencia a partir de una especificación; C1), para el panel web (C2; los escenarios E1 a E7 y los contextos C1 a C5 están en el [marco de referencia](#mr-escenarios)<!-- etapa 6 -->). También quien llega con la pregunta «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» (CON-2): entra por la guía 3, [U-N7.4](#u-n7-4)<!-- etapa 6 -->, y sigue en el cierre de esta unidad.

**Qué deja.**
- Apertura: en el código de EJ-N1.17, señalar la línea que obliga a levantar la base para comprobar una regla del alta y el cambio de la tabla que llega a la pantalla sin que nadie lo decida. Se comprueba reproduciendo los pasos 5 y 7 de su `SALIDA.md` (las órdenes, en [T-N1.9.2, parte 4](#t-n1-9-2)), o leyéndolos allí, y explicando por qué las mismas siete reglas de EJ-N1.13 pasan con la base apagada (paso 6).
- Cierre: escribir la traducción del alta de un esquema al otro: para cada clase o línea de EJ-N1.17, la pieza de Clean, su capa y la pregunta que la ubicó. Se comprueba con el punto 2 de la definición de terminado del Plan de Trabajo de la PPS (Anexo B; la definición, en [T-N5.6.3](#t-n5-6-3)), «Su regla de negocio está implementada en la capa de aplicación, con pruebas unitarias», leído con el criterio que fija [T-N1.9.4](#t-n1-9-4), y con la pregunta de identificación de la unidad: dada una clase del esquema clásico, como `TramoService.Guardar`, decir a qué pieza de Clean pasa y con qué pregunta la ubicaste<!-- etapa 6: ART §5.1.1, ficha de U-N1.9 -->.

**Qué hay que saber antes.**
- Apertura: [U-N1.0](#u-n1-0) (esta guía, «El C# que el proyecto exige»). La ficha de [T-N1.0.1](#t-n1-0-1) ubica en EJ-N1.17 casi todo el C# que aparece acá: clase y propiedad, herencia, constructor primario, `Task` con `async` y `await`, lambdas y excepciones. Conviene armarla antes de leer.
- Apertura: abrir una terminal y correr una orden se da por sabido, como en [U-N1.1](#u-n1-1). Correr EJ-N1.17 pide Docker, que enseña el complemento de Entorno ([U-N6.2](#u-n6-2)<!-- etapa 6 -->); para la apertura alcanza con leer su salida registrada.
- Cierre: esta apertura, [U-N1.4](#u-n1-4) (la entidad `Tramo` y sus reglas, EJ-N1.12) y [U-N1.5](#u-n1-5) (el caso de uso del alta, sus puertos y sus siete pruebas sin base, EJ-N1.13). Qué prueba lleva cada capa es de la guía 2, [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->, y cómo se escribe una prueba unitaria, de [U-N5.2](#u-n5-2)<!-- etapa 6 -->: el cierre las nombra y no las explica.
- Cierre: cómo se llega de la historia a las tareas técnicas es de la guía 3, [U-N7.4](#u-n7-4)<!-- etapa 6 -->; acá se remite en una línea.
- La historia HC-2 (el alta del tramo) y el diccionario de datos v1 se dan hechos en [`Caso-De-Estudio.md`](../../01-Marco-De-Referencia/Caso-De-Estudio.md) (§3.2 y §4.3). Cómo se escriben se aprende en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Ejemplo base.** Las cuatro secciones usan el mismo ejemplo, EJ-N1.17. La apertura lo lee y lo anota; el cierre lo traduce a la cadena de código de la guía (EJ-N1.11 a EJ-N1.13).

**EJ-N1.17 (AC, con `SALIDA.md`).**
- **Qué demuestra.** El alta de un tramo escrita en el esquema clásico: un solo proyecto web, repartido en las carpetas `Pages/`, `Services/`, `Data/` y `Models/`. La clase `Models/Tramo.cs` es a la vez la tabla, el formulario y la respuesta del listado. Sus pruebas (código que llama al alta y comprueba el resultado, escrito con NUnit 4.3.2) comprueban las mismas siete reglas del alta que EJ-N1.13, pero contra PostgreSQL, porque en este esquema no hay otra forma.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; para las pruebas, una base PostgreSQL, la imagen `postgis/postgis:18-3.7` (el ejemplo usa PostgreSQL y no PostGIS); red para el primer *restore* (la descarga de los paquetes). Los paquetes salen del `Directory.Packages.props` de la raíz del repositorio de guías: `Microsoft.EntityFrameworkCore` y `Microsoft.EntityFrameworkCore.Relational` 10.0.12, y `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3.
- **Resultado esperado.** El de la corrida del 2026-12-09, con el SDK y la base de las precondiciones (la huella de la base, el *digest*, es `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`): el build da 0 avisos y 0 errores; con la base, las 8 pruebas en verde; con la base apagada, las siete del alta en rojo; con la misma conexión apagada, las siete de EJ-N1.13 en verde; una propiedad nueva en `Models/Tramo.cs` aparece sola en el JSON del listado; sin la variable de la conexión, las 8 quedan ignoradas, no fallan.
- **Dónde.** `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/` del repositorio de guías, con `README.md` y `SALIDA.md`. La carpeta entró al repositorio en la revisión `264647b`.
- **Datos.** Los del conjunto de ejemplo del caso (`Caso-De-Estudio.md` §3.1): las rutas `RN9999`, `RN9998` y `RH0001`, y el tramo `RN99990020`, pavimentado, de 0 a 12,5 km. El alta prueba con `RN99990040`, del km 20 al 31,5, y la cuenta `carga.norte`. Son ILUSTRATIVOS, como los nombres de las clases (`TramoService`, `TramosContext`).

Para correrlo, desde la raíz del repositorio de guías (la orden completa, con cada paso, está en `SALIDA.md`; las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# la base, con los datos en memoria: se borran al pararla
docker run -d --rm --name ej-n1-17-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# esperar a que la base acepte conexiones: puede tardar (150 s en una corrida, 2 s en otra)
until docker exec ej-n1-17-pg pg_isready -h localhost -U postgres -q; do sleep 2; done

# el SDK, en la misma red que la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n1-17-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx

docker stop ej-n1-17-pg
```

Si `dotnet test` arranca antes de que la base esté lista, las pruebas no la encuentran, como en el paso 5 (allí, a propósito): por eso la espera. La espera usa `pg_isready`, el programa de PostgreSQL que dice si la base ya acepta conexiones. Esta secuencia se corrió en ese orden, con dos diferencias que `SALIDA.md` explica (la base en primer plano, en otra terminal, y el SDK sin `-it`): la espera respondió a los 2 s, y `dotnet test` terminó así (`SALIDA.md`, «La secuencia de la guía, con la espera de `pg_isready`»):

```text
Passed!  - Failed:     0, Passed:     8, Skipped:     0, Total:     8, Duration: 2 s - AltaDeTramo.Tests.dll (net10.0)
```

En la otra corrida registrada, el contenedor del SDK abrió la red y la base se sumó a ella; allí la base tardó 150 s (`SALIDA.md`, «Espera de la base»).

La variable `ConnectionStrings__TramosPruebas` es sólo de las pruebas: cada clase de pruebas crea su propia base a partir de ese nombre, la borra y la vuelve a crear en cada prueba.

**Temas.** Apertura: [T-N1.9.1 El esquema conocido y su modelo de persistencia](#t-n1-9-1) · [T-N1.9.2 Las cuatro problemáticas](#t-n1-9-2). Cierre, después de [U-N1.5](#u-n1-5): [T-N1.9.3 Las preguntas que ubican cada pieza](#t-n1-9-3) · [T-N1.9.4 Del backlog a las clases: el alta del tramo en los dos esquemas](#t-n1-9-4).

```mermaid
flowchart LR
  A["U-N1.9 apertura"] --> B["U-N1.1 a U-N1.4"]
  B --> C["U-N1.5"]
  C --> D["U-N1.9 cierre"]
```

<a id="t-n1-9-1"></a>
### T-N1.9.1 El esquema conocido y su modelo de persistencia

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.17 (AC; ejemplo base del capítulo, ver [U-N1.9](#u-n1-9))

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer, en un código que ya existe, las tres capas del esquema clásico (la pantalla, la lógica y el acceso a datos), hacia dónde apuntan sus dependencias y qué clase usan todas para hablar de la tabla.

**Qué se necesita.** C# básico ([U-N1.0](#u-n1-0)) y el código de EJ-N1.17, que se lee y no se escribe.

Es el punto de partida de la guía: lo que muchos ya escribieron, o lo que encuentran al abrir un proyecto ajeno. Una página recibe el formulario, se lo pasa a un servicio, y el servicio lo guarda con el acceso a datos, usando en todo el recorrido una misma clase que tiene una propiedad por columna. La sección no lo critica: lo nombra con precisión, para que la sección siguiente pueda señalar dónde duele y el cierre pueda traducirlo pieza por pieza.

#### 2. Definición

Una **capa** es una parte del código que agrupa una responsabilidad, como mostrar, decidir o guardar. Es una separación lógica, no física: «*Layers* represent logical separation within the application» (Microsoft Learn, *Common web application architectures*, `MS`, «What are layers?»).

**¿Quién depende de quién cuando la página guarda un tramo?**

**Respuesta: en el esquema clásico, la página depende del servicio y el servicio depende del acceso a datos; la flecha baja de la pantalla hacia la base.**

Las tres capas tienen siglas en inglés: UI (*user interface*, la pantalla), BLL (*Business Logic Layer*, la lógica del negocio) y DAL (*Data Access Layer*, el acceso a datos). Microsoft las describe así: «users make requests through the UI layer, which interacts only with the BLL. The BLL, in turn, can call the DAL for data access requests» (`MS`, «Traditional "N-Layer" architecture applications»). En EJ-N1.17 la UI es una **página**: en ASP.NET Core con Razor Pages, un archivo `.cshtml` con su clase `.cshtml.cs`, que atiende una dirección del sitio (`/Tramos/Alta`). La BLL es `TramoService` y la DAL es `TramosContext`. Cada una recibe la siguiente en su constructor: así se ve quién depende de quién. **Qué no es:** un *tier*, que es una máquina o un proceso aparte. «It's possible, and quite common, to have an N-Layer application that is deployed to a single tier» (`MS`), y EJ-N1.17 es eso: tres capas en una sola aplicación. Tampoco es la regla de dependencia de Clean, que da vuelta la última flecha para que la lógica no dependa de la base; se enseña en [T-N1.2.1](#t-n1-2-1).

**¿Qué separa la página, el servicio y el acceso a datos cuando todo vive en un mismo proyecto?**

**Respuesta: sólo las carpetas, que ordenan el código pero no le impiden a ninguna clase usar a otra.**

Un proyecto nuevo de ASP.NET Core «starts out as a simple "all-in-one" monolith», y la separación se hace con carpetas: «The default template includes separate folders for MVC pattern responsibilities of Models, Views, and Controllers, as well as additional folders for Data and Services» (`MS`, «All-in-one applications»). La misma página indica dónde va la lógica: «Business logic should reside in services and classes within the Models folder». EJ-N1.17 sigue ese reparto con Razor Pages (`Pages/` en lugar de `Views/` y `Controllers/`), y su archivo de proyecto lo dice en un comentario: «Las carpetas ordenan el código, pero no restringen quién usa a quién: todo ve a todo» (`EJ-N1.17.AltaDeTramo.csproj:L4-L5`). **Qué no es:** el esquema en varios proyectos, uno por capa. Cuando la aplicación crece, «applications often evolve into multi-project solutions, where each project is considered to reside in a particular *layer*» (`MS`); las flechas siguen apuntando hacia la base, pero ahora el compilador las controla. Qué es un proyecto y cómo uno usa a otro se enseña en [T-N1.1.2](#t-n1-1-2).

**¿Qué clase le pasa el servicio al acceso a datos para guardar un tramo, y qué clase devuelve el acceso a datos al leerlo?**

**Respuesta: el modelo de persistencia, una clase con una propiedad por columna de la tabla, que el ORM convierte en fila al guardar y en objeto al leer.**

Un **ORM** (*object-relational mapper*) es el programa que traduce clases a tablas y filas a objetos; el de esta guía es EF Core, y su dueño es [U-N2.1](#u-n2-1)<!-- etapa 6 -->. En EJ-N1.17 el modelo de persistencia es `Models/Tramo.cs`, y `TramosContext` le dice a EF Core que hay una tabla de tramos (`DbSet<Tramo>`). La guía de arquitectura de referencia nombra este objeto por la pregunta que responde, «¿Qué forma tiene la tabla?» (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`, §7.1), y describe a quien viene de este esquema: «Quien viene de organizar una solución con clases planas en `Models/`, un servicio por concepto y DTOs para lo que viaja ya escribió todas las piezas de esta guía» (`ARQ` §7.4)<!-- etapa 6: ARQ L2272 -->; un DTO es un objeto plano que sólo transporta datos, y se trata en la parte de la API ([T-N3.1.5](#t-n3-1-5)). Sin ORM, la costumbre es la misma con otra herramienta: una clase por tabla, una propiedad por columna, y el SQL escrito a mano en la capa de datos. **Qué no es:** un error. «[…] con una sola aplicación y pocas reglas, el esquema página → servicio → EF Core en un único proyecto es una arquitectura legítima» (`ARQ` §2.8)<!-- etapa 6: ARQ L531 -->. Tampoco es todavía la clase que Clean usa para el tramo: la diferencia entre las dos se ve en [U-N1.4](#u-n1-4) y se mide en el cierre ([T-N1.9.3](#t-n1-9-3)).

```mermaid
flowchart LR
  P["Pages/Tramos/Alta.cshtml.cs<br/>página (UI)"] --> S["Services/TramoService<br/>servicio (BLL)"]
  S --> D["Data/TramosContext<br/>acceso a datos (DAL)"]
  D --> B[("PostgreSQL")]
  P -.-> M["Models/Tramo<br/>la tabla"]
  S -.-> M
  D -.-> M
```

Las flechas llenas son «recibe en su constructor»; las punteadas, «usa la clase». Las tres capas usan `Models.Tramo`: ése es el dato que la sección siguiente vuelve problema.

**Si viste Spring.** Es el mismo esquema con otros nombres: «`@Repository`, `@Service`, and `@Controller` are specializations of `@Component` for more specific use cases (in the persistence, service, and presentation layers, respectively)» ([Spring Framework 7.1.0, *Classpath Scanning and Managed Components*](https://docs.spring.io/spring-framework/reference/core/beans/classpath-scanning.html)). La anotación nombra la capa; la flecha del controlador al servicio y del servicio al repositorio es la misma de este diagrama.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo en el esquema que muchos ya conocen: el punto de partida para comparar | C1: con el método tradicional o con SDD, el esquema que se lee es el mismo. C2: en EJ-N1.17 la pantalla vive en el mismo proyecto que la base; el panel Blazor de la guía es otra aplicación (N4) |
| E2 | El alta del bacheo tendría la misma forma: `BacheoService` con el contexto y una clase `Models/Bacheo` | Ninguno: la lectura es la misma |
| E3 | No aplica en la apertura: la geometría se corrige desde QGIS directo contra la base, sin pasar por la página ni por el servicio | — |
| E4 | No aplica: levantar en otra computadora pide lo mismo en los dos esquemas | — |
| E5, E6 | No aplica: la captura sin conexión y la revisión en oficina no tienen un esquema clásico que leer en esta guía | — |
| E7 | Antes de escribir código, reconocer qué esquema tiene el sistema que se recibe | Si el esquema conviene o no se decide con la escalera de [T-N1.7.1](#t-n1-7-1) |

#### 4. Ejemplos concretos

**EJ-N1.17 (AC; ejemplo base, ver [U-N1.9](#u-n1-9)).** Esta sección usa la estructura del proyecto y tres de sus archivos. Las rutas son relativas a `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/`.

```text
EJ-N1.17-Alta-Esquema-Clasico.slnx
src/EJ-N1.17.AltaDeTramo/            un solo proyecto web
  Pages/Tramos/Alta.cshtml(.cs)      la página del alta (UI)
  Pages/Tramos/Index.cshtml(.cs)     el listado, en HTML y en JSON (UI)
  Services/TramoService.cs           el servicio (BLL)
  Data/TramosContext.cs              el acceso a datos (DAL)
  Models/Tramo.cs, Models/Ruta.cs    las clases de las tablas
  Program.cs
tests/EJ-N1.17.AltaDeTramo.Tests/    las pruebas, que piden PostgreSQL
```

La clase de la tabla. Un **atributo** de C# es una etiqueta entre corchetes que se pone sobre una propiedad para que otra pieza la lea: `[Required]` dice «obligatorio», `[StringLength]` fija el largo, `[Range]` el rango y `[Precision(9, 3)]` le dice a EF Core la precisión de la columna.

```csharp
// src/EJ-N1.17.AltaDeTramo/Models/Tramo.cs
using System.ComponentModel.DataAnnotations;
using Microsoft.EntityFrameworkCore;

namespace AltaDeTramo.Models;

/// <summary>
/// La clase de la tabla «Tramos»: una propiedad por columna. Es la misma clase en todo el recorrido:
/// la página la recibe del formulario, el servicio la guarda y la base la devuelve.
/// Algunas reglas viven aquí, como atributos, y sólo las comprueba la página (ModelState).
/// </summary>
public class Tramo
{
    public Guid Id { get; set; }

    [Required(ErrorMessage = "El código de tramo es obligatorio.")]
    [StringLength(10, MinimumLength = 10, ErrorMessage = "El código de tramo tiene diez caracteres.")]
    public string Codigo { get; set; } = "";

    /// <summary>Los seis primeros caracteres del código. La completa el servicio.</summary>
    public string RutaCodigo { get; set; } = "";

    [Required(ErrorMessage = "La superficie es obligatoria.")]
    public string Superficie { get; set; } = "";

    [Precision(9, 3)]
    [Range(0, 999999.999, ErrorMessage = "La progresiva de origen va de 0 a 999999.999 km.")]
    public decimal ProgresivaOrigenKm { get; set; }

    [Precision(9, 3)]
    [Range(0, 999999.999, ErrorMessage = "La progresiva de destino va de 0 a 999999.999 km.")]
    public decimal ProgresivaDestinoKm { get; set; }

    /// <summary>La pone el servicio al guardar.</summary>
    public DateTime FechaDeCarga { get; set; }

    /// <summary>La cuenta que cargó el tramo. La pone el servicio al guardar.</summary>
    public string? CargadoPor { get; set; }
}
```

El acceso a datos:

```csharp
// src/EJ-N1.17.AltaDeTramo/Data/TramosContext.cs
using AltaDeTramo.Models;
using Microsoft.EntityFrameworkCore;

namespace AltaDeTramo.Data;

/// <summary>
/// El acceso a datos (DAL): el contexto de EF Core con las clases de Models, que son las tablas.
/// </summary>
public class TramosContext(DbContextOptions<TramosContext> options) : DbContext(options)
{
    public DbSet<Tramo> Tramos => Set<Tramo>();
    public DbSet<Ruta> Rutas => Set<Ruta>();

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        modelBuilder.Entity<Ruta>().HasKey(r => r.Codigo);
        modelBuilder.Entity<Tramo>().HasIndex(t => t.Codigo).IsUnique();
        modelBuilder.Entity<Tramo>()
            .HasOne<Ruta>().WithMany().HasForeignKey(t => t.RutaCodigo).OnDelete(DeleteBehavior.Restrict);
    }
}
```

El servicio, con el método que el cierre va a partir en piezas:

```csharp
// src/EJ-N1.17.AltaDeTramo/Services/TramoService.cs
using AltaDeTramo.Data;
using AltaDeTramo.Models;
using Microsoft.EntityFrameworkCore;

namespace AltaDeTramo.Services;

/// <summary>
/// La lógica del alta (BLL): recibe la clase de la tabla, comprueba lo suyo y la guarda con el contexto.
/// </summary>
public class TramoService(TramosContext db)
{
    public async Task<Tramo> Guardar(Tramo tramo, string usuario)
    {
        tramo.Codigo = tramo.Codigo.Trim().ToUpperInvariant();

        if (tramo.ProgresivaDestinoKm <= tramo.ProgresivaOrigenKm)
            throw new InvalidOperationException("La progresiva de destino tiene que ser mayor que la de origen.");

        tramo.RutaCodigo = tramo.Codigo[..6];

        // Para saber si la ruta existe, el servicio le pregunta a la base.
        if (!await db.Rutas.AnyAsync(r => r.Codigo == tramo.RutaCodigo))
            throw new InvalidOperationException($"La ruta {tramo.RutaCodigo} no existe.");

        // Para saber si el código está repetido, también.
        if (await db.Tramos.AnyAsync(t => t.Codigo == tramo.Codigo))
            throw new InvalidOperationException($"Ya existe un tramo con el código {tramo.Codigo}.");

        tramo.Id = Guid.NewGuid();
        tramo.FechaDeCarga = DateTime.UtcNow;
        tramo.CargadoPor = usuario;

        db.Tramos.Add(tramo);
        await db.SaveChangesAsync();
        return tramo;
    }

    public Task<List<Tramo>> Listar() => db.Tramos.OrderBy(t => t.Codigo).ToListAsync();
}
```

`Program.cs` registra las dos piezas para que .NET las cree y se las pase a quien las pide en su constructor (`AddDbContext<TramosContext>` y `AddScoped<TramoService>`, L8 y L9); cómo funciona ese registro es de [U-N1.10](#u-n1-10).

**Qué anotar.** Tres marcas en el código, con lápiz o con comentarios en una copia:
1. Arriba de cada archivo, su capa: UI, BLL, DAL o «la tabla».
2. Al lado de cada constructor, la flecha: `TramoService` recibe `TramosContext` (L10); la página del alta recibe `TramoService` (`Pages/Tramos/Alta.cshtml.cs:L11`).
3. Cada lugar donde aparece `Models.Tramo`: la página lo recibe del formulario, el servicio lo guarda, el contexto lo mapea y el listado lo devuelve.

La salida lo confirma desde el lado de los paquetes: el único proyecto trae EF Core y el proveedor de PostgreSQL, así que la pantalla, el servicio y los datos comparten las mismas dependencias (`SALIDA.md`, paso 2):

```text
Project 'EJ-N1.17.AltaDeTramo' has the following package references
   [net10.0]: 
   Top-level Package                               Requested   Resolved
   > Microsoft.EntityFrameworkCore                 10.0.12     10.0.12 
   > Microsoft.EntityFrameworkCore.Relational      10.0.12     10.0.12 
   > Npgsql.EntityFrameworkCore.PostgreSQL         10.0.3      10.0.3  
```

#### 5. Preguntas guía

- En un proyecto que no escribiste, ¿cómo sabés a qué capa pertenece una clase sin mirar en qué carpeta está?
  - *Pista:* mirá qué recibe en su constructor y a quién llama; el primer bloque y el diagrama de [T-N1.9.1, parte 2](#t-n1-9-1).
- Si mañana la columna `Superficie` cambia de nombre, ¿qué archivos de EJ-N1.17 tenés que tocar, y en qué capa está cada uno?
  - *Pista:* «Qué anotar», punto 3, en [T-N1.9.1, parte 4](#t-n1-9-1).
- ¿Qué haría falta para que la página del alta no pudiera usar `TramosContext` directamente?
  - *Pista:* la referencia de proyecto, en [T-N1.1.2, parte 2](#t-n1-1-2), y el segundo bloque de [T-N1.9.1, parte 2](#t-n1-9-1).
- ¿Cuándo no aplica? Cuando el código nace en Clean y no hay un esquema previo que leer: entonces el tema sirve sólo como contraste. Y cuando la aplicación es una sola, con pocas reglas, el esquema no es un problema que haya que resolver ([T-N1.7.1](#t-n1-7-1)).
  - *Pista:* las filas «No aplica» de [T-N1.9.1, parte 3](#t-n1-9-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El servicio es la lógica, así que no depende de la base» | «`TramoService` recibe `TramosContext` en su constructor: la lógica depende del acceso a datos» |
| «Las carpetas separan las capas» | «Las carpetas ordenan; en un proyecto, cualquier clase puede usar a cualquier otra» |
| «Este esquema está mal hecho» | «Es legítimo con una aplicación y pocas reglas; su costo aparece con señales que se pueden medir ([T-N1.9.2](#t-n1-9-2))» |
| «`Models/Tramo.cs` es el modelo» | «`Models/Tramo.cs` es el modelo de persistencia, y además lo usan la página y el listado» |

**Antipatrones.** Caricaturizar el esquema para que Clean quede bien; juzgar la capa de una clase por el nombre de su carpeta; confundir capa con *tier*; describir el esquema sin decir qué clase recorre todas las capas.

**Puntos clave.**
- El esquema clásico tiene tres capas, UI, BLL y DAL, y la flecha baja de la pantalla a la base.
- En un solo proyecto, las capas son carpetas, y una carpeta no le impide nada a nadie.
- El modelo de persistencia es la clase de la tabla, una propiedad por columna; en este esquema la usan las tres capas.
- No es un error: es legítimo con una aplicación y pocas reglas.

#### 7. Anexo

Plantilla comentada de la **ficha de lectura de un esquema**, sin archivo propio: se completa una fila por clase del código que se recibe.

| Clase | Capa | Qué recibe en su constructor | A quién llama | Qué clase de la tabla usa |
| --- | --- | --- | --- | --- |
| `TramoService` | BLL | `TramosContext` | `db.Rutas`, `db.Tramos`, `SaveChangesAsync` | `Models.Tramo` |

| Campo | Pregunta que lo completa |
| --- | --- |
| Clase | ¿Qué clase del proyecto estoy leyendo? |
| Capa | ¿Muestra, decide o guarda? Si hace más de una cosa, se anotan todas |
| Qué recibe en su constructor | ¿De quién depende para existir? |
| A quién llama | ¿Qué otra capa usa al trabajar? |
| Qué clase de la tabla usa | ¿Qué clase de `Models/` (o equivalente) atraviesa esta capa? |

**Lista de verificación.**
- [ ] Cada clase tiene su capa anotada, y no por la carpeta sino por lo que recibe y lo que llama.
- [ ] Las flechas del diagrama son las de los constructores, y ninguna sube de la base a la pantalla.
- [ ] Está marcada la clase que recorre todas las capas.
- [ ] La ficha no juzga: describe.

**Fuentes.** Microsoft Learn, [*Common web application architectures*](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures) (`MS`), apartados «All-in-one applications», «What are layers?» y «Traditional "N-Layer" architecture applications», consultado el 2026-12-09. Spring Framework 7.1.0, [*Classpath Scanning and Managed Components*](https://docs.spring.io/spring-framework/reference/core/beans/classpath-scanning.html), consultado el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público, consultado el 2026-12-09), revisión `19fa5b9`: [`Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md) (`ARQ`), §2.8 (L531), §7.1 y §7.4 (L2272). Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/` y su `SALIDA.md`, 2026-12-09, SDK 10.0.403; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.1.

<a id="t-n1-9-2"></a>
### T-N1.9.2 Las cuatro problemáticas

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.17 (AC; ejemplo base, ver [U-N1.9](#u-n1-9)); EJ-N1.19 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A señalar, en el código del esquema clásico, cuatro problemáticas con su línea y su prueba: la lógica depende de la base (P1), comprobar una regla pide la base (P2), la tabla llega a la pantalla (P3) y las reglas quedan repartidas (P4).

**Qué se necesita.** [T-N1.9.1](#t-n1-9-1), y la salida registrada de EJ-N1.17 (o Docker para reproducirla).

Una problemática no es una opinión sobre el código: es una pregunta con una respuesta que se mide. ¿Qué hay que levantar para comprobar la regla del tramo? ¿A quién le llega una columna nueva? EJ-N1.17 responde las dos con una corrida, y la compara con EJ-N1.13, que prueba las mismas siete reglas sin base. Las cuatro problemáticas no aparecen siempre: aparecen con su señal, y esa señal es la que justifica el resto de la guía.

#### 2. Definición

La pregunta del tema es una sola: **¿qué hay que levantar para comprobar la regla del tramo, y a quién alcanza un cambio de columna?** Se responde con cuatro conceptos, uno por problemática.

**¿Qué necesita tener a mano la lógica del alta para poder ejecutarse?**

**Respuesta (P1): el acceso a datos concreto y, casi siempre, una base funcionando: la lógica depende de la base.**

Microsoft lo dice del esquema en capas: la BLL, «which usually holds the most important logic in the application, is dependent on data access implementation details (and often on the existence of a database)» (`MS`, «Traditional "N-Layer" architecture applications»). En EJ-N1.17 se ve en el constructor, `TramoService(TramosContext db)` (`Services/TramoService.cs:L10`), y en las tres líneas que usan el contexto: `db.Rutas.AnyAsync(...)` (L22), `db.Tramos.AnyAsync(...)` (L26) y `db.SaveChangesAsync()` (L34). **Qué no es:** «usar una base de datos». Toda versión del alta guarda en PostgreSQL; el problema no es la base, sino que la regla no pueda correr sin ella. EJ-N1.19 muestra el mismo problema en su forma más chica: una clase del negocio que escribe SQL compila sin aviso cuando todo está en un proyecto, y deja de compilar cuando se separa (parte 4).

**¿Qué hay que poner en marcha para comprobar que el alta rechaza un tramo con el destino antes del origen?**

**Respuesta (P2): una base PostgreSQL de prueba, aunque esa regla no le pregunte nada a la base.**

«Testing business logic in such an architecture is often difficult, requiring a test database» (`MS`, mismo apartado). En EJ-N1.17 no hay dónde poner otra cosa en lugar del contexto: para llamar a `Guardar` hace falta un `TramosContext`, y el contexto necesita una base. La salida lo mide. Con la conexión apuntada al 5433, un puerto de red (el número en el que un programa espera conexiones; nada que ver con el puerto de Clean que se enseña en [T-N1.5.2](#t-n1-5-2)) donde no escucha nadie, caen las siete pruebas del alta, también la de las progresivas, que no consulta la base: la prueba no llega a llamar al servicio, porque antes tiene que preparar su base (`SALIDA.md`, paso 5). Las siete reglas de EJ-N1.13, con la misma conexión apagada, pasan en 87 ms (paso 6). **Qué no es:** la prueba de integración, que sí necesita la base porque su pregunta es otra: si lo que se guarda queda bien guardado. Qué prueba lleva cada capa lo enseña la guía 2, [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->; cómo se logra probar la regla sin base, [U-N1.5](#u-n1-5).

**¿A quién le llega una columna que se agrega a la tabla?**

**Respuesta (P3): a todo el que recibe la clase de la tabla, la pantalla y quien consume el listado incluidos, sin que nadie lo haya decidido.**

La guía de arquitectura de referencia lo dice así: «si la pantalla recibe la Entity, cualquier campo nuevo de la tabla llega al cliente sin que nadie lo haya decidido» (`ARQ` §7.5)<!-- etapa 6: ARQ L2346 -->; la *Entity* es la clase del negocio que se enseña en [U-N1.4](#u-n1-4), y en EJ-N1.17 lo que recibe la pantalla es todavía más: la clase de la tabla. El listado en JSON, el formato de texto con que la aplicación entrega datos a otro programa (`GET /Tramos?handler=Lista`), devuelve `Models.Tramo` tal cual, con `fechaDeCarga` y `cargadoPor`, el nombre de la cuenta que cargó el tramo (paso 4). Ese dato es personal: el caso de estudio dice que el autor «no va en las capas publicadas y sólo se muestra con sesión» (`Caso-De-Estudio.md` §4.5), y aquí sale en una lista que nadie eligió. Al sumar una propiedad a `Models/Tramo.cs`, y nada más, el JSON la trae (paso 7). **Qué no es:** un descuido de quien escribió el listado. `Pages/Tramos/Index.cshtml.cs:L18` devuelve lo que devuelve el servicio; el problema es que la misma clase sea la tabla y la respuesta. Una respuesta con las columnas elegidas a propósito es un contrato de la API, que enseña la guía 1 en [U-N3.1](#u-n3-1)<!-- etapa 6 -->.

**¿Dónde quedó escrita cada regla del alta?**

**Respuesta (P4): repartida: unas como atributos en la clase de la tabla, que sólo comprueba la página; otras en el servicio; otras sólo en la base; y alguna en ninguna parte.**

En la plantilla de un solo proyecto, «Business logic is scattered between the Models and Services folders, and there's no clear indication of which classes in which folders should depend on which others» (`MS`, «All-in-one applications»). Los atributos de `Models/Tramo.cs` los comprueba la página con `ModelState.IsValid` (`Pages/Tramos/Alta.cshtml.cs:L21`), la propiedad que dice si los campos recibidos del formulario cumplen esos atributos; y sólo la página: quien llame al servicio por otro camino no pasa por ellos. Una guía de pruebas pública describe la consecuencia cuando las reglas viven en la vista: «Solo se alcanzan por la interfaz» (*Panorama de pruebas automatizadas*, de Lab-Documentos, en adelante `PAN`)<!-- etapa 6: PAN:L594 -->. La salida lo mide, regla por regla (paso 3):
- el destino antes del origen, la ruta que no existe y el código repetido los rechaza el servicio;
- el código vacío lo rechazaría la página (`[Required]`), pero por el servicio falla al cortar el código: `ArgumentOutOfRangeException`;
- la progresiva `1000000` la rechazaría la página (`[Range]`), pero por el servicio llega a la base y la rechaza la columna: `22003: numeric field overflow`;
- la progresiva `12.3456` no la revisa nadie: la base guarda `12.346`, sin avisar.

La superficie es un `string`, y sus valores viven sólo en el `<select>` de la página, que ofrece «No pavimentada» (`Pages/Tramos/Alta.cshtml:L11-L14`) cuando el catálogo del caso dice `NoPavimentada` (`Caso-De-Estudio.md` §5.2). Ni el servicio ni la configuración de la tabla la revisan (se lee en `TramoService.cs` y `TramosContext.cs`); un alta con una superficie fuera del catálogo no se corrió, y lo que guardaría queda SIN VERIFICAR. **Qué no es:** falta de validación. Las reglas están escritas; el problema es que están en cuatro lugares y que cada camino de entrada ve sólo algunas.

**Qué no son: problemas de siempre.** Aparecen con su señal. «Con una sola aplicación Blazor que corre en el servidor, sin API aparte y con pocas reglas», el esquema página → servicio → EF Core «es la organización por procedimientos que Fowler llama *Transaction Script*»; «El costo aparece cuando se suma un segundo cliente —ahí nace la API, y con ella los DTOs— o cuando las reglas empiezan a repetirse en varias páginas» (`ARQ` §7.6)<!-- etapa 6: ARQ L2352 -->. Cuándo conviene cada escalón es de [T-N1.7.1](#t-n1-7-1).

| Problemática | Línea en EJ-N1.17 | Señal medida (`SALIDA.md`) |
| --- | --- | --- |
| P1, la lógica depende de la base | `TramoService.cs:L10`, `L22`, `L26`, `L34` | El servicio no se puede crear sin `TramosContext` |
| P2, comprobar la regla pide base | `tests/…/BaseDePrueba.cs:L36-L40` (`Preparar`) | Paso 5: 7 de 7 en rojo con la base apagada; paso 6: las de EJ-N1.13, 7 en verde |
| P3, la tabla llega a la pantalla | `Pages/Tramos/Index.cshtml.cs:L18` | Paso 4: `cargadoPor` en el JSON; paso 7: `"notaInterna":null` |
| P4, la regla repartida | `Models/Tramo.cs:L15-L30`; `Alta.cshtml.cs:L21` | Paso 3: el destino antes del origen, la ruta que no existe y el código repetido, en el servicio; el código vacío y el rango, sólo en la página (por el servicio, `ArgumentOutOfRangeException` y la columna, `22003`); los decimales, en ninguna parte |

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las cuatro problemáticas, medidas en el alta del tramo | C1: con B o con C la medida es la misma. C4: la superficie, el único contexto que cambia el cálculo, es justo la que nadie revisa (P4) |
| E2 | El bacheo repetiría P2 y P4: su regla de catálogo también quedaría en la página o en la base | C5: un dato que falta no lo detecta nadie si la regla vive sólo en la página |
| E3 | Lo que entra por QGIS no pasa por la página: las reglas que viven en los atributos no lo alcanzan (P4). Criterio de esta guía; la edición desde QGIS se trata en la guía 1, [U-N2.5](#u-n2-5)<!-- etapa 6 --> | — |
| E4 | No aplica: en otra computadora, los dos esquemas levantan la base para funcionar; la diferencia está en las pruebas | — |
| E5, E6 | No aplica: fuera del compromiso y sin un esquema clásico que medir | — |
| E7 | Saber qué señal miraría el equipo para decidir si sube de escalón | Se decide con [T-N1.7.1](#t-n1-7-1) y se registra en un ADR ([T-N1.7.2](#t-n1-7-2)) |

#### 4. Ejemplos concretos

**EJ-N1.19 (E).** Demuestra que nada impide que una clase del negocio escriba SQL cuando todo está en un proyecto, y que el compilador lo impide cuando se separa en dos. Precondiciones: ninguna, se lee la salida registrada; reproducirla pide el laboratorio de la guía de arquitectura de referencia y Docker. Resultado esperado: en la captura `L06-todo-junto.txt`, `Build succeeded`; en la `L07-separado.txt`, el mismo código falla con `CS0234` y `CS0246` y código de salida 1. Dónde: [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), [`Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L06-todo-junto.txt`](https://github.com/hdcm-dev/Lab-Documentos/blob/203ebd7/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L06-todo-junto.txt) y [`L07-separado.txt`](https://github.com/hdcm-dev/Lab-Documentos/blob/203ebd7/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L07-separado.txt), revisión `203ebd7`, SDK 10.0.400. Los nombres (`Producto`, `ConexionSql`) son los del laboratorio, no los del caso.

En la captura `L06-todo-junto.txt` la clase `Producto` y la clase de acceso a datos `ConexionSql` están en un mismo proyecto, `TodoJunto` (la captura muestra sólo la compilación; el código lo arma el guion del laboratorio, [`lab.sh`, L136-L154](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/lab.sh#L136-L154), revisión `19fa5b9`), y compila:

```text
  TodoJunto -> /tmp/work/TodoJunto/bin/Debug/net10.0/TodoJunto.dll

Build succeeded.
    0 Warning(s)
    0 Error(s)
```

En la captura `L07-separado.txt` el mismo código se reparte en dos proyectos y el negocio ya no ve la clase de datos:

```text
using MyProject.Infrastructure.Persistence;

namespace MyProject.Domain;

public class Producto
{
    public string Nombre { get; set; } = "";

    public void Guardar(ConexionSql conexion) =>
        conexion.Ejecutar($"INSERT INTO Productos VALUES ('{Nombre}')");
}

/tmp/work/MyProject/src/Backend/MyProject.Domain/Producto.cs(1,17): error CS0234: The type or namespace name 'Infrastructure' does not exist in the namespace 'MyProject' (are you missing an assembly reference?) [/tmp/work/MyProject/src/Backend/MyProject.Domain/MyProject.Domain.csproj]
/tmp/work/MyProject/src/Backend/MyProject.Domain/Producto.cs(9,25): error CS0246: The type or namespace name 'ConexionSql' could not be found (are you missing a using directive or an assembly reference?) [/tmp/work/MyProject/src/Backend/MyProject.Domain/MyProject.Domain.csproj]
```

La guía de referencia lo resume en una frase: «la regla deja de ser una intención y pasa a ser un error de compilación» (`ARQ` §2.3)<!-- etapa 6: ARQ L415 -->. Qué significan `CS0234` y `CS0246`, y qué es la referencia que falta, se enseña en [T-N1.1.2](#t-n1-1-2). Aquí importa P1: en un solo proyecto, como EJ-N1.17, el compilador no avisa.

**EJ-N1.17 (AC; ejemplo base, ver [U-N1.9](#u-n1-9)).** Esta sección usa las dos páginas y los pasos 3 a 7 de su `SALIDA.md`. Las páginas:

```csharp
// src/EJ-N1.17.AltaDeTramo/Pages/Tramos/Alta.cshtml.cs
using AltaDeTramo.Models;
using AltaDeTramo.Services;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

namespace AltaDeTramo.Pages.Tramos;

/// <summary>
/// La página del alta. El formulario llega directo a la clase de la tabla (Models.Tramo).
/// </summary>
public class AltaModel(TramoService service) : PageModel
{
    [BindProperty]
    public Tramo Tramo { get; set; } = new();

    public void OnGet() { }

    public async Task<IActionResult> OnPostAsync()
    {
        // Las reglas de los atributos de Models.Tramo sólo se comprueban aquí.
        if (!ModelState.IsValid)
            return Page();

        try
        {
            await service.Guardar(Tramo, User.Identity?.Name ?? "anonimo");
        }
        catch (InvalidOperationException ex)
        {
            ModelState.AddModelError(string.Empty, ex.Message);
            return Page();
        }

        return RedirectToPage("Index");
    }
}
```

```csharp
// src/EJ-N1.17.AltaDeTramo/Pages/Tramos/Index.cshtml.cs
using AltaDeTramo.Models;
using AltaDeTramo.Services;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

namespace AltaDeTramo.Pages.Tramos;

/// <summary>
/// El listado de tramos, en HTML y en JSON (para el mapa o para otra pantalla).
/// </summary>
public class IndexModel(TramoService service) : PageModel
{
    public List<Tramo> Tramos { get; private set; } = [];

    public async Task OnGetAsync() => Tramos = await service.Listar();

    // GET /Tramos?handler=Lista: la lista, tal como sale de la tabla.
    public async Task<JsonResult> OnGetListaAsync() => new(await service.Listar());
}
```

`[BindProperty]` le pide a Razor Pages que llene la propiedad `Tramo` con los campos del formulario: la página recibe directamente la clase de la tabla. El formulario en un navegador no se corrió; lo que muestra la página con datos inválidos queda SIN VERIFICAR.

Las órdenes de los pasos 3 a 7 son las de `SALIDA.md`. Se escriben dentro del contenedor del SDK, abierto como en la apertura pero con `bash` al final en lugar de `dotnet test …` (`SALIDA.md`, «Cómo se abren los contenedores»), con la base lista y el ejemplo compilado (paso 1, `dotnet build EJ-N1.17-Alta-Esquema-Clasico.slnx`):

```bash
# paso 3: las siete reglas, contra PostgreSQL
dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx --no-build --filter "FullyQualifiedName~ReglasDelAltaConBaseTests" --logger "console;verbosity=detailed"
# paso 4: el listado en JSON
dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx --no-build --filter "FullyQualifiedName~PantallaConBaseTests" --logger "console;verbosity=detailed"
# paso 5: la misma conexión, en el puerto 5433, donde no hay base
ConnectionStrings__TramosPruebas="Host=localhost;Port=5433;Database=tramos_pruebas;Username=postgres;Password=guias" \
  dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx --no-build --filter "FullyQualifiedName~ReglasDelAltaConBaseTests"
# paso 6: las siete de EJ-N1.13, con la misma conexión apagada
ConnectionStrings__TramosPruebas="Host=localhost;Port=5433;Database=tramos_pruebas;Username=postgres;Password=guias" \
  dotnet test ../EJ-N1.13-Alta-De-Tramo/EJ-N1.13-Alta-De-Tramo.slnx --filter "FullyQualifiedName~AltaDeTramoHandlerTests"
# paso 7: con public string? NotaInterna { get; set; } sumada al final de Models/Tramo.cs
dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx --filter "FullyQualifiedName~PantallaConBaseTests" --logger "console;verbosity=detailed"
```

Después del paso 7, la propiedad se quita, como en la salida.

Paso 3, las siete reglas contra PostgreSQL (las líneas que escribe cada prueba):

```text
InvalidOperationException: La progresiva de destino tiene que ser mayor que la de origen.
InvalidOperationException: Ya existe un tramo con el código RN99990020.
InvalidOperationException: La ruta RN1234 no existe.
ArgumentOutOfRangeException: Index and length must refer to a location within the string. (Parameter 'length')
Guardado: RN99990040, ruta RN9999, km 20.000 a 31.500, por carga.norte.
Se pidió 12.3456 y la base guardó 12.346.
DbUpdateException: An error occurred while saving the entity changes. See the inner exception for details. | adentro: PostgresException: 22003: numeric field overflow
```

Paso 5, la falla provocada: la misma conexión, en el puerto de red 5433, donde no hay base. La primera prueba y el resumen:

```text
  Failed El_alta_con_el_destino_antes_del_origen_se_rechaza_y_no_guarda_nada [377 ms]
  Error Message:
   System.InvalidOperationException : An exception has been raised that is likely due to a transient failure.
  ----> Npgsql.NpgsqlException : Failed to connect to 127.0.0.1:5433
  ----> System.Net.Sockets.SocketException : Connection refused

Failed!  - Failed:     7, Passed:     0, Skipped:     0, Total:     7, Duration: 450 ms - AltaDeTramo.Tests.dll (net10.0)
```

Paso 6, las siete reglas de EJ-N1.13 con la misma conexión apagada:

```text
Passed!  - Failed:     0, Passed:     7, Skipped:     0, Total:     7, Duration: 87 ms - Tramos.Application.Tests.dll (net10.0)
```

Paso 4 y paso 7: el listado antes y después de sumar `public string? NotaInterna { get; set; }` a `Models/Tramo.cs`, sin tocar la página ni el servicio:

```text
[{"id":"e93917f4-5790-4015-b373-873a675575bb","codigo":"RN99990020","rutaCodigo":"RN9999","superficie":"Pavimentada","progresivaOrigenKm":0.000,"progresivaDestinoKm":12.500,"fechaDeCarga":"2026-12-09T09:56:15.00657Z","cargadoPor":"carga.norte"}]
[{"id":"b34c0955-204f-4ef2-ba5d-1411491adb7e","codigo":"RN99990020","rutaCodigo":"RN9999","superficie":"Pavimentada","progresivaOrigenKm":0.000,"progresivaDestinoKm":12.500,"fechaDeCarga":"2026-12-09T09:56:33.086115Z","cargadoPor":"carga.norte","notaInterna":null}]
```

El identificador y la fecha cambian en cada corrida.

#### 5. Preguntas guía

- ¿Qué línea del alta clásica dejaría de compilar si la lógica y el acceso a datos fueran proyectos separados y sacaras la referencia a la capa de datos?
  - *Pista:* la fila P1 de la tabla de [T-N1.9.2, parte 2](#t-n1-9-2), y lo que pasa en L07, en la parte 4.
- ¿Qué campo de la tabla aparece hoy en la pantalla sin que nadie lo haya decidido, y cuál de ellos no debería salir sin sesión?
  - *Pista:* el bloque P3 de [T-N1.9.2, parte 2](#t-n1-9-2) y el listado de los pasos 4 y 7, en la parte 4.
- Te piden comprobar sólo la regla de las progresivas. ¿Qué tenés que levantar en EJ-N1.17, y qué en EJ-N1.13?
  - *Pista:* el bloque P2 de [T-N1.9.2, parte 2](#t-n1-9-2) y los pasos 5 y 6, en la parte 4.
- Una regla está como atributo en `Models/Tramo.cs`. ¿Por qué caminos de entrada se cumple y por cuáles no?
  - *Pista:* el bloque P4 de [T-N1.9.2, parte 2](#t-n1-9-2) y su lista.
- ¿Cuándo no aplica? Cuando la aplicación es una sola, sin API aparte ni otro camino de entrada, y las reglas no se repiten: las cuatro problemáticas existen, pero su costo todavía no aparece (`ARQ` §7.6; [T-N1.7.1](#t-n1-7-1)).
  - *Pista:* «Qué no son: problemas de siempre», en [T-N1.9.2, parte 2](#t-n1-9-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Este código es difícil de probar» | «Para comprobar la regla de las progresivas hay que levantar PostgreSQL: con la base apagada caen 7 de 7 (paso 5)» |
| «Se filtran datos» | «El listado publica `cargadoPor`, que el caso pide mostrar sólo con sesión; una columna nueva aparece sola (paso 7)» |
| «Falta validación» | «La validación está en la página: por el servicio, `1000000` llega a la base y `12.3456` se guarda redondeado» |
| «Clean es mejor» | «Con un segundo cliente o reglas repetidas, el costo de este esquema aparece; antes, no» |

**Antipatrones.** Nombrar una problemática sin su línea y sin su prueba; presentar las cuatro como defectos de siempre; tratar la base como el problema (el problema es depender de ella para comprobar una regla); corregir el ejemplo en lugar de leerlo, que en la apertura no se escribe.

**Puntos clave.**
- P1: la lógica recibe el acceso a datos; P2: por eso comprobar una regla pide la base.
- P3: la clase de la tabla es también la respuesta, y una columna nueva llega sola a la pantalla.
- P4: las reglas quedan entre los atributos, el servicio y la base, y cada camino de entrada ve sólo algunas.
- Cada problemática tiene una señal medible; sin señal, no hay problema que resolver.

#### 7. Anexo

Plantilla comentada del **registro de una problemática**, sin archivo propio: una fila por problemática encontrada en un código que se recibe.

| Problemática | Línea | Señal observable | Cómo se comprueba | Cuándo deja de importar |
| --- | --- | --- | --- | --- |
| P2 | `TramoService.cs:L10` | Con la base apagada caen 7 de 7 | Paso 5 de `SALIDA.md` | Una aplicación sola, con pocas reglas |

| Campo | Pregunta que lo completa |
| --- | --- |
| Problemática | ¿Cuál de las cuatro es, P1 a P4? |
| Línea | ¿En qué archivo y en qué línea se ve? |
| Señal observable | ¿Qué pasa, medido, que muestra el problema? |
| Cómo se comprueba | ¿Qué orden lo reproduce, y en qué paso de la salida quedó? |
| Cuándo deja de importar | ¿En qué escenario este costo todavía no aparece? |

**Lista de verificación.**
- [ ] Cada problemática tiene su línea y su señal medida, no una opinión.
- [ ] La señal de P2 se contrastó con una versión que prueba la misma regla sin base.
- [ ] Lo que no se corrió está marcado SIN VERIFICAR.
- [ ] La última columna dice cuándo el esquema sigue siendo legítimo.

**Fuentes.** [`MS`](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures), apartados «All-in-one applications» y «Traditional "N-Layer" architecture applications». [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos): [`ARQ`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md) §2.3 (L415), §7.5 (L2346) y §7.6 (L2352), revisión `19fa5b9`; [`Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md) (`PAN`), §4.3, L594, revisión `19fa5b9`; [`lab.sh`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/lab.sh), L136-L154, revisión `19fa5b9`; capturas [`L06-todo-junto.txt`](https://github.com/hdcm-dev/Lab-Documentos/blob/203ebd7/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L06-todo-junto.txt) y [`L07-separado.txt`](https://github.com/hdcm-dev/Lab-Documentos/blob/203ebd7/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L07-separado.txt), revisión `203ebd7`, SDK 10.0.400. Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/SALIDA.md`, 2026-12-09, SDK 10.0.403 y `postgis/postgis:18-3.7`; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §4.5 y §5.2.

<a id="u-n1-9-cierre"></a>
## U-N1.9 (cierre) Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases

Viene de [U-N1.9](#u-n1-9); se lee después de [U-N1.5](#u-n1-5). Los escenarios E1 a E7 y los contextos C1 a C5 están en el [marco de referencia](#mr-escenarios)<!-- etapa 6 -->.

<a id="t-n1-9-3"></a>
### T-N1.9.3 Las preguntas que ubican cada pieza

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.18 (AC, documento); EJ-N1.17 (AC; ejemplo base, ver [U-N1.9](#u-n1-9)); EJ-N1.12 (cadena, ver [U-N1.4](#u-n1-4)); EJ-N1.13 (cadena, ver [T-N1.5.1](#t-n1-5-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir en qué capa va una clase preguntándole por qué motivo cambiaría, con seis preguntas fijas que dan la pieza y la capa.

**Qué se necesita.** La apertura ([T-N1.9.1](#t-n1-9-1), [T-N1.9.2](#t-n1-9-2)), la entidad `Tramo` de [U-N1.4](#u-n1-4) y el caso de uso del alta de [U-N1.5](#u-n1-5).

En la apertura, una sola clase, `Models/Tramo.cs`, era la tabla, el formulario, la respuesta y el lugar de algunas reglas. En Clean esa misma información se reparte en varias clases que al principio se parecen mucho y por eso parecen duplicadas. Esta sección da el criterio para no separar de más ni de menos: cada clase responde una pregunta y cambia por un motivo. La tabla de las seis preguntas es también la lista de verificación que usa [T-N1.9.4](#t-n1-9-4) para traducir el alta clase por clase.

#### 2. Definición

**¿Por qué motivo cambiaría esta clase: porque cambia el negocio, lo que quiere hacer el usuario, la pantalla, el contrato o la tabla?**

**Respuesta: cada clase responde una sola pregunta y cambia por un solo motivo; la pregunta que responde da su pieza y su capa.**

Resuelve el «¿dónde pongo esto?» sin mirar carpetas ni copiar un ejemplo. La guía de arquitectura de referencia lo dice así: las clases que viajan entre capas «se parecen mucho al principio —tienen los mismos campos— y por eso parecen duplicadas. Se separan porque cada una responde una pregunta distinta y cambia por un motivo distinto. Cuando dos de ellas cambiarían siempre juntas y por el mismo motivo, sobra una» (`ARQ` §7)<!-- etapa 6: ARQ L2111 -->. **Qué no es:** una clase por capa y por concepto siempre. Con una sola aplicación y sin reglas alcanza una clase; con reglas que proteger, dos (la entidad y lo que la pantalla enlaza); las demás aparecen cuando aparece su motivo, como una API que consume otro proceso (`ARQ` §7.6, tabla «Clases por concepto»). La última frase de la cita es el freno: si dos clases cambian siempre juntas, sobra una. La idea de «un solo motivo para cambiar» tiene nombre en la bibliografía: el principio de responsabilidad única, de Robert C. Martin. Acá se usa como criterio de esta guía, y la cita de Martin queda SIN VERIFICAR.

**¿Con qué lista corta se decide la capa de cualquier clase del alta?**

**Respuesta: seis, una por motivo de cambio: lo que quiere hacer el usuario, la regla que vale siempre, con qué se guarda, qué se le promete al consumidor, qué necesita la pantalla y qué forma tiene la tabla.**

| Pregunta | Pieza | Capa | Dónde se enseña |
| --- | --- | --- | --- |
| ¿Qué quiere hacer el usuario? | Caso de uso: command y handler | Application | [T-N1.5.1](#t-n1-5-1); `ARQ` §7.1 |
| ¿Qué regla vale siempre, se guarde como se guarde? | Entidad y su regla | Domain | [U-N1.4](#u-n1-4); `ARQ` §7.1 |
| ¿Con qué se guarda o se consulta? | Implementación del puerto (repositorio, consulta) | Infrastructure | [T-N1.5.2](#t-n1-5-2); el código, EJ-N2.7, en [U-N2.1](#u-n2-1)<!-- etapa 6 --> y [U-N2.3](#u-n2-3)<!-- etapa 6 --> |
| ¿Qué se le promete al consumidor de la API? | Request y response | WebAPI y `Contracts` | [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 --> |
| ¿Qué necesita mostrar o editar esta pantalla? | ViewModel o form model | Cliente (el panel) | N4, la parte del panel de esta guía |
| ¿Qué forma tiene la tabla? | Configuración de EF Core con la Fluent API; un modelo de persistencia aparte sólo si la base es ajena | Infrastructure | [U-N2.1](#u-n2-1)<!-- etapa 6 -->; `ARQ` §7.2, L2238-L2240 |

La primera, la cuarta, la quinta y la sexta están en la tabla «Los objetos y su pregunta» de `ARQ` §7.1, que da también cuándo cambia cada objeto y cuándo existe; la segunda también, con otra redacción («¿Qué es verdad en el negocio?»). La tercera resume lo que Microsoft dice de ese proyecto: «The Infrastructure project typically includes data access implementations» (Microsoft Learn, *Common web application architectures*, `MS`, «Infrastructure»). La última pregunta tiene una respuesta corta: «casi nunca hace falta» un modelo de persistencia aparte, porque «EF Core mapea la Entity desde afuera con la configuración Fluent API»; se justifica cuando la base es heredada y tiene nombres «que no conviene arrastrar al dominio» (`ARQ` §7.2)<!-- etapa 6: ARQ L2238-L2240 -->. Un **ViewModel** es la clase con lo que una pantalla muestra; un **form model**, la clase con lo que un formulario edita. Las dos se ubican aquí y se enseñan en N4. **Qué no es:** una lista de carpetas. La pregunta ubica la pieza aunque el proyecto no tenga todavía la carpeta, y una carpeta con el nombre correcto no garantiza nada si la clase responde dos preguntas.

**Los puertos.** La tercera fila ubica la implementación, no la interfaz. La interfaz del puerto vive con quien pregunta: en `Domain` si la necesita el dominio, como `ITramoRepository`, o en `Application` si la necesita sólo el caso de uso, como `IConsultaDeRutas` e `IUnidadDeTrabajo` (el criterio de esta guía, en [T-N1.5.2](#t-n1-5-2); la regla que lo permite, en [T-N1.2.1](#t-n1-2-1)). Su implementación es la que responde «¿Con qué se guarda o se consulta?» y va en Infrastructure. Por eso un puerto no necesita una séptima pregunta: se ubica con la pregunta de quien lo usa.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Ubicar cada clase del alta del tramo: command, handler, entidad, puertos, configuración, request y response | C1: con B la tabla es la lista de verificación de cada clase; con C entra como restricción de la constitución ([T-N8.2.1](#t-n8-2-1)<!-- etapa 6 -->). C2: la fila de la pantalla vale para el panel; la app móvil tiene sus propios modelos de pantalla |
| E2 | Las mismas seis preguntas ubican el alta del bacheo con catálogo ([T-N1.5.4](#t-n1-5-4)) | C5: que un dato pueda faltar es una regla del dominio, no de la pantalla |
| E3 | La pregunta «¿con qué se guarda?» separa la escritura desde QGIS de la del panel: las dos llegan a la misma tabla por caminos distintos | Criterio de esta guía; se trata en [U-N2.5](#u-n2-5)<!-- etapa 6 --> |
| E4 | No aplica: dónde va cada clase no cambia al levantar en otra computadora | — |
| E5, E6 | No aplica: fuera del compromiso de la guía 1 | — |
| E7 | La tabla sirve para estimar las clases de una historia antes de escribir código | Con B, en la partición de la historia en tareas (guía 3, [U-N7.4](#u-n7-4)<!-- etapa 6 -->) |

#### 4. Ejemplos concretos

**EJ-N1.17 (AC; ejemplo base, ver [U-N1.9](#u-n1-9)).** Esta sección le hace las seis preguntas a `Models/Tramo.cs` (completo en [T-N1.9.1](#t-n1-9-1)). Responde cuatro a la vez, y por eso cambia por cuatro motivos:

| Pregunta | Qué de `Models/Tramo.cs` la responde | Medido |
| --- | --- | --- |
| ¿Qué forma tiene la tabla? | La clase entera, con `[Precision(9, 3)]` (L25, L29) | La base devuelve `12.500` y guarda `12.346` (pasos 3 y 4) |
| ¿Qué regla vale siempre? | `[Required]`, `[StringLength]`, `[Range]` (L15-L30), que sólo comprueba la página | Por el servicio no se cumplen (paso 3) |
| ¿Qué necesita editar esta pantalla? | `[BindProperty] public Tramo Tramo` en la página del alta | El formulario no se corrió: SIN VERIFICAR |
| ¿Qué se le promete al consumidor? | El JSON del listado, que es la clase tal cual | Una propiedad nueva aparece en el JSON (paso 7) |

**EJ-N1.12 y EJ-N1.13 (cadena; ver [U-N1.4](#u-n1-4) y [T-N1.5.1](#t-n1-5-1)), y los pasos siguientes de la cadena.** En Clean cada pregunta tiene su clase. El ejemplo más claro de «se parecen, pero cambian por motivos distintos» son el command del caso de uso y el request de la API, que llevan los mismos cuatro datos:

```csharp
// EJ-N1.13: src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoCommand.cs (sin el using)
/// <summary>Lo que la persona de carga quiere hacer: dar de alta un tramo, con estos datos.</summary>
public record AltaDeTramoCommand(
    string Codigo,
    Superficie Superficie,
    decimal ProgresivaOrigenKm,
    decimal ProgresivaDestinoKm);
```

```csharp
// EJ-N3.3: src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs (sin el using ni el comentario)
public record AltaDeTramoRequest(
    string? Codigo,
    [Required, AllowedValues("Pavimentada", "NoPavimentada")] string? Superficie,
    [Required] decimal? ProgresivaOrigenKm,
    [Required] decimal? ProgresivaDestinoKm);
```

El command responde «¿qué quiere hacer el usuario?» y cambia si cambia el caso de uso; ya trae la superficie como el `enum` del dominio. El request responde «¿qué se le promete al consumidor?» y cambia, con cuidado, si cambia el contrato: trae la superficie como palabra del catálogo y todo puede venir vacío, porque es lo que manda alguien de afuera. Sus atributos controlan la forma del pedido y no las reglas del tramo, como dice el comentario del mismo archivo (`AltaDeTramoRequest.cs:L9-L12`). Del lado de la respuesta, `TramoResponse` (EJ-N3.16) declara qué publica la API de un tramo: «Lo que no está aquí no sale, aunque la entidad lo tenga» (`TramoResponse.cs:L10`). Es la respuesta a P3: en EJ-N1.17, `cargadoPor` salía porque estaba en la tabla.

**EJ-N1.18 (AC, documento).** Demuestra las seis preguntas aplicadas al alta del tramo y la traducción de nombres de EJ-N1.17 a la cadena. Precondiciones: haber leído esta sección y [T-N1.9.4](#t-n1-9-4). Resultado esperado: dos tablas, «historia → clase → capa → pregunta» y «de EJ-N1.17 a EJ-N1.11, 1.12 y 1.13», donde cada clase nombrada existe en el ejemplo que se indica. Por ser un documento, su salida es una comprobación: un `git grep` por cada clase, método o línea que nombran las dos tablas, en el ejemplo que indican. Las 19 búsquedas encuentran lo que buscan (`03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.SALIDA.md`). Dónde: `03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md` del repositorio de guías. Ese documento resume y remite: el comparativo lo enseña esta unidad, que es su dueña. Esta sección usa su §2, que es la tabla de la parte 2.

#### 5. Preguntas guía

- Tenés dos clases con los mismos campos, una en Application y otra en `Contracts`. ¿Qué pregunta harías para decidir si sobra una?
  - *Pista:* el command y el request de [T-N1.9.3, parte 4](#t-n1-9-3), con la tabla de la parte 2.
- ¿Por qué motivos cambiaría hoy `Models/Tramo.cs` de EJ-N1.17? Nombrá uno por fila de la tabla.
  - *Pista:* la tabla de EJ-N1.17 en [T-N1.9.3, parte 4](#t-n1-9-3).
- Un compañero agrega `CargadoPor` a `TramoResponse` «porque está en la tabla». ¿Qué pregunta le hacés, y qué dice el caso de estudio de ese dato?
  - *Pista:* la fila «¿Qué se le promete al consumidor de la API?» de [T-N1.9.3, parte 2](#t-n1-9-3) y el bloque P3 de [T-N1.9.2, parte 2](#t-n1-9-2).
- ¿Dónde va la regla «el código no se repite», si para saberlo hay que preguntarle a la base?
  - *Pista:* [T-N1.5.2](#t-n1-5-2), y «Los puertos», en [T-N1.9.3, parte 2](#t-n1-9-3).
- ¿Cuándo no aplica? Cuando no hay reglas que proteger ni otro cliente: una sola clase responde bien las preguntas que existen, y separar sería ceremonia (`ARQ` §7.6).
  - *Pista:* las filas «No aplica» de [T-N1.9.3, parte 3](#t-n1-9-3) y [T-N1.7.1](#t-n1-7-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «`AltaDeTramoRequest` y `AltaDeTramoCommand` son iguales: borro uno» | «Tienen los mismos campos, pero uno cambia con el contrato y el otro con el caso de uso; y ya difieren en la superficie» |
| «Creé `TramoDbModel` porque Clean pide un modelo de persistencia» | «La tabla se configura con `TramoConfiguration`; un modelo aparte sólo si la base es ajena» |
| «Va en Application porque está en esa carpeta» | «Va en Application porque responde qué quiere hacer el usuario» |
| Una clase por capa para cada concepto, desde el primer día | Una clase más cuando aparece un motivo de cambio distinto |

**Antipatrones.** Separar por simetría (cinco clases por concepto «porque así es Clean»); juntar por parecido (una clase para la tabla, la regla y el contrato «porque tienen los mismos campos»); ubicar por carpeta; inventar una séptima pregunta para justificar una clase.

**Puntos clave.**
- Cada clase responde una pregunta y cambia por un motivo.
- Seis preguntas dan la pieza y la capa de cualquier clase del alta.
- Si dos clases cambiarían siempre juntas y por el mismo motivo, sobra una.
- En el esquema clásico, `Models/Tramo.cs` respondía cuatro preguntas: por eso un cambio en la tabla llegaba a la pantalla.

#### 7. Anexo

La plantilla de la tabla de las preguntas es la §2 de `03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md` (EJ-N1.18). Comentada:

| Columna | Pregunta que la completa |
| --- | --- |
| Pregunta | ¿Por qué motivo cambiaría esta clase? Se elige una de las seis; si caben dos, la clase se parte |
| Pieza | ¿Qué tipo de objeto responde esa pregunta en Clean? |
| Capa | ¿En qué proyecto vive esa pieza, según la regla de dependencia ([T-N1.2.1](#t-n1-2-1))? |

**Lista de verificación.**
- [ ] Cada clase nueva tiene una sola pregunta anotada.
- [ ] Ninguna pareja de clases cambia siempre junta por el mismo motivo.
- [ ] La clase de la tabla no es la respuesta de la API ni el modelo del formulario, salvo que el escenario lo justifique (`ARQ` §7.6).
- [ ] Lo que la API publica está decidido en el response, no heredado de la tabla.

**Fuentes.** [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público, consultado el 2026-12-09), revisión `19fa5b9`: [`ARQ`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md) §7 (L2111), §7.1, §7.2 (L2238-L2240) y §7.6. Microsoft Learn, [*Common web application architectures*](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures) (`MS`), apartado «Infrastructure», consultado el 2026-12-09. Repositorio de guías: `03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md` (EJ-N1.18), §2; `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/SALIDA.md`, 2026-12-09; `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`, `EJ-N3.3-Endpoints-Tramo/` y `EJ-N3.16-DTO-Y-Mapeo/`.

<a id="t-n1-9-4"></a>
### T-N1.9.4 Del backlog a las clases: el alta del tramo en los dos esquemas

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.18 (AC, documento; ver [T-N1.9.3](#t-n1-9-3)); EJ-N1.17 (AC; ejemplo base, ver [U-N1.9](#u-n1-9)); EJ-N1.13 (cadena, ver [T-N1.5.1](#t-n1-5-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A partir de una historia del backlog y llegar a sus clases C#, cada una en su capa, y a hacer lo mismo con código que ya existe en el esquema clásico: partir un método que hace todo en las piezas que responden cada pregunta.

**Qué se necesita.** [T-N1.9.3](#t-n1-9-3) y el código de EJ-N1.13 ([U-N1.5](#u-n1-5)). La historia HC-2 está dada en `Caso-De-Estudio.md` §3.2.

Es la respuesta a una pregunta que trae casi todo el que empieza: «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?». La respuesta tiene dos mitades. Desde la historia: cada intención es un caso de uso en Application, cada regla que vale siempre va a la entidad en Domain, y lo que hay que preguntar afuera va por un puerto. Desde el código clásico: `TramoService.Guardar` se parte por pregunta, y cada parte va a la pieza que la responde. Las dos mitades llegan al mismo lugar, y se comprueba con las mismas siete reglas del alta, que en Clean se prueban sin base.

#### 2. Definición

**«¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?»**

**Respuesta: un caso de uso por cada intención de la historia, en Application; las reglas que valen siempre, en la entidad de Domain; y lo que el caso de uso necesita saber o guardar, detrás de un puerto que Infrastructure implementa.**

La capa de aplicación es donde vive lo que el usuario quiere hacer. En HC-2, «quiero registrar un tramo» es una intención: un command (`AltaDeTramoCommand`) y su handler (`AltaDeTramoHandler`), como enseñó [T-N1.5.1](#t-n1-5-1). Sus criterios de aceptación se reparten con las preguntas de [T-N1.9.3](#t-n1-9-3): «la progresiva de destino tiene que ser mayor» vale para todo tramo y va a `Tramo.Crear`; «el código no se repite» y «la ruta existe» son reglas del alta y van al handler, que pregunta por puertos. **Qué no es:** mover archivos a carpetas con nombres de capa. «Separar en carpetas dentro de un mismo proyecto: una carpeta no restringe nada» (`ARQ` §2.3)<!-- etapa 6: ARQ L423 -->; lo que cambia es qué clase responde qué pregunta y qué referencias permite cada proyecto. Cómo se parte la historia en tareas técnicas es de la guía 3, [U-N7.4](#u-n7-4)<!-- etapa 6 -->.

**¿Cómo se llama la organización en que cada pedido de la pantalla es un procedimiento que valida, consulta y guarda de una vez?**

**Respuesta: *Transaction Script*: un procedimiento por pedido, con la lógica adentro.**

Fowler lo define así: «Organizes business logic by procedures where each procedure handles a single request from the presentation» ([Fowler, *Transaction Script*](https://martinfowler.com/eaaCatalog/transactionScript.html)). `TramoService.Guardar` es uno. La alternativa es el *Domain Model*, «An object model of the domain that incorporates both behavior and data» ([Fowler, *Domain Model*](https://martinfowler.com/eaaCatalog/domainModel.html)): `Tramo` con su método `Crear`, que guarda los datos y además decide qué tramo puede existir. **Qué no es:** un error de principiante. Con una sola aplicación y pocas reglas es la organización legítima, y el costo aparece «cuando se suma un segundo cliente» o «cuando las reglas empiezan a repetirse en varias páginas» (`ARQ` §7.6)<!-- etapa 6: ARQ L2352 -->.

**¿Qué pasa con cada pieza del servicio clásico cuando el alta se escribe en Clean?**

**Respuesta: cada pieza recibe un nombre que dice su papel, y algunas sólo cambian si tienen un motivo.**

La guía de arquitectura de referencia lo traduce en una tabla (`ARQ` §7.4)<!-- etapa 6: ARQ L2277-L2280 -->: el método `Add(...)` del servicio pasa a ser un handler, «El método pasa a ser una clase, con sus dependencias por constructor»; la clase plana de `Models/` que el ORM mapea pasa a ser entidad, pero «Solo cambia si tiene reglas»; y el `DbContext` inyectado en el servicio pasa a repositorio «Solo si hace falta una interfaz propia». **Qué no es:** una traducción uno a uno. `Guardar` no se convierte en una sola clase: se parte en cuatro lugares, como muestra la parte 4.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | HC-2 traducida a clases, desde la historia y desde el código clásico | C1: abajo. C4: la superficie pasa de `string` a un `enum` del dominio |
| E2 | La misma traducción para el bacheo: HC-5 da un caso de uso con dos entidades ([T-N1.5.4](#t-n1-5-4)) | C5: que un dato falte se decide en el dominio |
| E3 | No aplica en este tema: la edición desde QGIS no pasa por el caso de uso del alta | — |
| E4 | No aplica: la traducción no cambia cómo se levanta el sistema | — |
| E5, E6 | No aplica: fuera del compromiso de la guía 1 | — |
| E7 | De la historia a las clases es el último paso antes de escribir código; la tabla estima cuántas clases pide cada historia | Se apoya en las tareas de [U-N7.4](#u-n7-4)<!-- etapa 6 --> |

**En C1, B frente a C.** Con B, la historia se parte en tareas por capa (guía 3, [U-N7.4](#u-n7-4)<!-- etapa 6 -->), y la tabla de [T-N1.9.3](#t-n1-9-3) es la lista de verificación de cada clase. Con C, la misma tabla entra como restricción de la constitución y del plan de la especificación (guía 5, [T-N8.2.1](#t-n8-2-1)<!-- etapa 6 -->), y el código es asistido. La verificación es la misma en los dos: la prueba de la regla corre sin base.

#### 4. Ejemplos concretos

**EJ-N1.17 y EJ-N1.13 (ver [U-N1.9](#u-n1-9) y [T-N1.5.1](#t-n1-5-1)).** El alta del tramo en los dos esquemas. EJ-N1.17 tiene un proyecto; EJ-N1.13, seis proyectos (Domain, Application, Infrastructure, Contracts, WebAPI y Panel) con sus pruebas. Lo que en EJ-N1.17 es un método, `TramoService.Guardar` (completo en [T-N1.9.1](#t-n1-9-1)), en EJ-N1.13 es el handler, que delega las reglas que valen siempre en el dominio y pregunta lo demás por sus puertos. El handler completo está en [T-N1.5.1](#t-n1-5-1); aquí va su método:

```csharp
// EJ-N1.13: src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs, L22-L41
public async Task<Guid> Handle(AltaDeTramoCommand command, CancellationToken ct = default)
{
    // Desde la aplicación el código es obligatorio: un tramo incompleto sólo llega desde QGIS.
    var codigo = CodigoDeTramo.Crear(command.Codigo);

    // Regla del alta: el tramo pertenece a una ruta que ya existe. Se le pregunta al puerto, no a la base.
    if (!await _rutas.ExisteAsync(codigo.Ruta, ct))
        throw new DomainException($"La ruta {codigo.Ruta} no existe.");

    // Regla del alta: dos tramos no comparten código. Se le pregunta al puerto, no a la base.
    if (await _repository.ExistsByCodigoAsync(codigo, ct))
        throw new DomainException($"Ya existe un tramo con el código {codigo}.");

    var tramo = Tramo.Crear(codigo, command.Superficie, command.ProgresivaOrigenKm, command.ProgresivaDestinoKm);
    await _repository.AddAsync(tramo, ct);

    // Todas las reglas pasaron: el caso de uso confirma el alta, una sola vez.
    await _unidadDeTrabajo.ConfirmarAsync(ct);
    return tramo.Id;
}
```

**El ejercicio: partir `Guardar` por pregunta.** Cada línea del método clásico va a la pieza que responde su pregunta. El resultado es la §4 de EJ-N1.18; éstas son sus filas principales:

| En EJ-N1.17 | Pasa a | Capa | Pregunta |
| --- | --- | --- | --- |
| `TramoService.Guardar` (la intención) | `AltaDeTramoHandler.Handle`, con `AltaDeTramoCommand` | Application | ¿Qué quiere hacer el usuario? |
| La comparación de progresivas (L16) | `Tramo.Crear` | Domain | ¿Qué regla vale siempre? |
| `[Required]` y `[StringLength]` del código | `CodigoDeTramo.Crear` (formato) y el handler (obligatorio en el alta) | Domain y Application | ¿Qué regla vale siempre? ¿Qué quiere hacer el usuario? |
| `[Range]` de las progresivas, y los decimales que nadie revisaba | `Tramo.Crear` (rango y tres decimales) | Domain | ¿Qué regla vale siempre? |
| `db.Rutas.AnyAsync(...)` (L22) | `IConsultaDeRutas.ExisteAsync` (el puerto) | Application | ¿Qué quiere hacer el usuario? Puerto de quien pregunta: sólo el alta |
| `db.Tramos.AnyAsync(...)` (L26) | `ITramoRepository.ExistsByCodigoAsync` (el puerto) | Domain | ¿Qué quiere hacer el usuario? (la regla es del alta). Puerto de quien pregunta: el repositorio de la entidad, en Domain |
| `db.Tramos.Add` y `db.SaveChangesAsync()` (L33-L34) | `ITramoRepository.AddAsync` y `IUnidadDeTrabajo.ConfirmarAsync` | Domain y Application | ¿Qué quiere hacer el usuario? Confirmar una vez, al final del alta. Puertos de quien pregunta: el repositorio en Domain, la unidad de trabajo en Application |
| `Data/TramosContext.cs` | `TramosDbContext` y `TramoConfiguration`, detrás de los puertos (EJ-N2.7) | Infrastructure | ¿Con qué se guarda? ¿Qué forma tiene la tabla? |
| `FechaDeCarga` y `CargadoPor` | Los datos de autoría, que el diccionario v1 todavía no fija | — | Se construyen en [U-N2.5](#u-n2-5)<!-- etapa 6 --> |

Las tres filas de los puertos se ubican con la pregunta de quien los usa ([T-N1.9.3](#t-n1-9-3), «Los puertos»); sus implementaciones están en la fila de `TramosContext` y responden «¿Con qué se guarda?». `IConsultaDeRutas` no es un repositorio de rutas: para saber si una ruta existe le alcanza un puerto de consulta. Es el «Solo si hace falta una interfaz propia» de `ARQ` §7.4.

```mermaid
flowchart LR
  W["WebAPI<br/>TramosController.Alta"] --> A["Application<br/>AltaDeTramoHandler<br/>IConsultaDeRutas, IUnidadDeTrabajo"]
  W --> I["Infrastructure<br/>TramoRepository, ConsultaDeRutas,<br/>UnidadDeTrabajo, TramosDbContext"]
  W --> C["Contracts"]
  P["Panel"] --> C
  I --> A
  A --> D["Domain<br/>Tramo.Crear, CodigoDeTramo<br/>ITramoRepository"]
```

Las flechas son las seis referencias entre proyectos que declaran los `.csproj` de la cadena (las mismas en EJ-N1.13 y en EJ-N3.3): ninguna sale de Domain ni de Application hacia afuera. Infrastructure no referencia a Domain: los tipos de Domain le llegan a través de Application. Infrastructure y la WebAPI con sus clases son de los pasos siguientes de la cadena (EJ-N2.7 y EJ-N3.3); en EJ-N1.13 esos proyectos todavía no tienen esas clases.

**La comprobación: las mismas siete reglas en los dos esquemas.** La columna de EJ-N1.17 es su paso 3, contra PostgreSQL; la de EJ-N1.13, las siete pruebas de `AltaDeTramoHandlerTests`, que en el paso 6 de la salida de EJ-N1.17 pasaron con la base apagada en 87 ms.

| Regla del alta (HC-2) | EJ-N1.17: quién la comprueba y qué pasó | EJ-N1.13: quién la comprueba |
| --- | --- | --- |
| El alta válida guarda el tramo | El servicio, con la base: `Guardado: RN99990040, ruta RN9999, km 20.000 a 31.500` | El handler; confirma una vez |
| El código repetido se rechaza | El servicio, preguntándole a la base | El handler, por `ITramoRepository` |
| La ruta que no existe se rechaza | El servicio, preguntándole a la base | El handler, por `IConsultaDeRutas` |
| El código vacío se rechaza | La página; por el servicio, `ArgumentOutOfRangeException` | `CodigoDeTramo.Crear`, desde el handler |
| El destino antes del origen se rechaza | El servicio | `Tramo.Crear` |
| La progresiva fuera de rango se rechaza | La página; por el servicio, la base (`22003`) | `Tramo.Crear` |
| Más de tres decimales se rechaza | Nadie: la base guarda `12.346` | `Tramo.Crear` |

Al pasar a Clean cambian de dueño el destino antes del origen (del servicio a `Tramo.Crear`), el código vacío (de la página a `CodigoDeTramo.Crear`, llamado desde el handler), el rango (de la página y la columna a `Tramo.Crear`) y los decimales (de nadie a `Tramo.Crear`); la ruta que no existe y el código repetido siguen en quien atiende el alta, ahora el handler. Y las siete pueden comprobarse sin base. El punto 2 de la definición de terminado del Plan de Trabajo de la PPS (Anexo B; [T-N5.6.3](#t-n5-6-3)) pide: «Su regla de negocio está implementada en la capa de aplicación, con pruebas unitarias». Criterio de esta guía para leerlo en Clean: las reglas del alta quedan en el handler, en Application, y las que valen siempre en la entidad, en Domain, a la que el handler llama; las dos se prueban sin base, y eso es lo que el punto pide comprobar. La misma porción del caso hecha con B y con C se compara en la integración EJ-N1.16 ([T-N1.5.4](#t-n1-5-4); [`Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md`](../../Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md)).

**EJ-N1.18 (AC, documento; ver [T-N1.9.3](#t-n1-9-3)).** Esta sección usa su §3, «Historia → clase → capa → pregunta», que recorre HC-2 criterio por criterio, y su §5, que da los cuatro pasos para una historia nueva (anexo).

#### 5. Preguntas guía

- Tomá el criterio de HC-2 «Dado un código que no respeta el formato, como `RX12`, […] el sistema lo rechaza». ¿Qué pregunta le hacés, y a qué clase va?
  - *Pista:* la fila del código en la tabla «El ejercicio» de [T-N1.9.4, parte 4](#t-n1-9-4); las preguntas, en [T-N1.9.3, parte 2](#t-n1-9-3).
- En `TramoService.Guardar`, `tramo.RutaCodigo = tramo.Codigo[..6]` saca la ruta del código. ¿Dónde vive eso en EJ-N1.13, y por qué ahí?
  - *Pista:* el handler de [T-N1.9.4, parte 4](#t-n1-9-4) y `CodigoDeTramo` en [T-N1.1.3, parte 4](#t-n1-1-3).
- Te dan una historia nueva: «Como persona de carga, quiero dar de baja un tramo». ¿Cuántos casos de uso salen, y qué regla preguntarías primero si vale siempre o sólo en la baja?
  - *Pista:* el primer bloque de [T-N1.9.4, parte 2](#t-n1-9-4) y los cuatro pasos de EJ-N1.18, en la parte 7.
- Un compañero mueve `TramoService` a una carpeta `Application/` y dice que ya es Clean. ¿Qué le pedís que muestre?
  - *Pista:* el «Qué no es» del primer bloque de [T-N1.9.4, parte 2](#t-n1-9-4) y el diagrama de la parte 4.
- ¿Cuándo no aplica? Cuando la aplicación es una sola, sin API aparte y con pocas reglas: el *Transaction Script* es la organización correcta, y traducirlo sería ceremonia (`ARQ` §7.6; [T-N1.7.1](#t-n1-7-1)).
  - *Pista:* el segundo bloque de [T-N1.9.4, parte 2](#t-n1-9-4).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «`TramoService` pasa a llamarse `AltaDeTramoHandler`» | «`Guardar` se parte: la intención va al handler, la regla de progresivas a `Tramo.Crear`, y las consultas a dos puertos» |
| «Cada tabla tiene su repositorio» | «Para saber si una ruta existe alcanza un puerto de consulta; un repositorio, sólo si hace falta una interfaz propia» |
| «El controlador guarda los cambios al final» | «El caso de uso confirma una sola vez, con `IUnidadDeTrabajo`, cuando pasaron todas sus reglas» |
| «Las siete reglas están probadas» (contra la base) | «Las siete corren sin base; la integración contra PostgreSQL prueba otra cosa: que se guarda bien» |

**Antipatrones.** Renombrar sin partir; crear una clase por capa para cada concepto «por las dudas»; dejar la regla en el atributo del formulario y llamarla dominio; poner la consulta a la base adentro de la entidad; confirmar desde el controlador.

**Puntos clave.**
- Cada intención de la historia es un caso de uso en Application; cada regla que vale siempre, una regla de la entidad en Domain.
- Lo que el caso de uso necesita de afuera lo pide por un puerto, sin nombrar la base.
- Un método clásico que hace todo se parte por pregunta, no se renombra.
- La prueba de que la traducción está bien: las reglas se comprueban sin base.

#### 7. Anexo

La plantilla es la tabla «Historia → clase → capa → pregunta» de `03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md` (EJ-N1.18), §3. Comentada:

| Columna | Pregunta que la completa |
| --- | --- |
| Lo que pide la historia | ¿Qué intención o qué criterio de aceptación de la historia, con sus palabras? |
| Clase | ¿Qué clase (o método) lo responde? Si todavía no existe, su nombre propuesto |
| Capa | ¿En qué proyecto vive esa clase? |
| Pregunta que la ubicó | ¿Cuál de las seis preguntas de [T-N1.9.3](#t-n1-9-3) respondió? Si responde dos, la clase se parte |
| Dónde está | ¿En qué ejemplo o en qué archivo se ve? Si falta, A CONSTRUIR |

Para una historia nueva (EJ-N1.18, §5): se parte la historia en lo que pide (la intención, las reglas de sus criterios y lo que el usuario ve); a cada parte se le hace la pregunta de la tabla; si una clase del esquema clásico hace varias cosas, se parte por pregunta; y se comprueba con la prueba: la regla del negocio se prueba sin base.

**Lista de verificación.**
- [ ] Cada criterio de aceptación de la historia tiene una fila y una clase.
- [ ] Cada intención tiene un solo caso de uso, con su command y su handler.
- [ ] Ninguna regla que vale siempre quedó en el handler, ni una regla del alta en la entidad.
- [ ] Ninguna clase de Application o de Domain nombra la base.
- [ ] Las reglas tienen prueba sin base, y la confirmación la hace el caso de uso.

**Fuentes.** Fowler, M., [*Transaction Script*](https://martinfowler.com/eaaCatalog/transactionScript.html) y [*Domain Model*](https://martinfowler.com/eaaCatalog/domainModel.html), catálogo de *Patterns of Enterprise Application Architecture*, consultados el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`: [`ARQ`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md) §2.3 (L423), §7.4 (L2277-L2280) y §7.6 (L2352). Repositorio de guías: `03-Metodos-Y-Marcos/Historia-Clase-Capa-Pregunta.md` (EJ-N1.18), §3 a §5; `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/SALIDA.md` y `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`, 2026-12-09, SDK 10.0.403; `01-Marco-De-Referencia/Caso-De-Estudio.md`, HC-2.
