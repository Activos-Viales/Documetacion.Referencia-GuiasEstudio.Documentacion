<a id="u-n1-3"></a>
## U-N1.3 Inversión e inyección

Marca PPS: esencial<!-- etapa 6: PC:L230 -->

**Qué es.** En [U-N1.2](#u-n1-2) quedó una regla: ninguna flecha sale del centro. Pero el alta de un tramo tiene que terminar guardada, y guardar es cosa de afuera. Esta unidad responde cómo guarda el dominio un tramo sin nombrar la base, quién decide qué objeto concreto hace ese trabajo y cuánto vive cada objeto que entrega el contenedor. Termina en el error más común del registro: un objeto que vive toda la aplicación y se queda con otro que tendría que vivir un solo pedido. El cómo de .NET (registrar, resolver, las dos mitades de `Program.cs`) ya lo dio [U-N1.10](#u-n1-10). Acá queda el porqué. El diagnóstico al arrancar es de [T-N1.10.7](#t-n1-10-7), en el cierre de U-N1.10.

**Para quién.** El practicante (perfiles A, B y C) que arma el alta del tramo (E1) sobre el esqueleto del caso. Sirve igual con el método tradicional o con SDD (C1). Con el panel, que pasa por la API (C2), hay un solo lugar donde se juntan las capas, y esta unidad dice cuál. E1 a E7 son los escenarios del caso; C1 a C5, sus contextos; N1, el primer núcleo de esta guía, e I1, un incremento: los define el [marco de referencia](#mr-escenarios)<!-- etapa 6 --> ([contextos](#mr-contextos)<!-- etapa 6 -->, [núcleos](#mr-lectura)<!-- etapa 6 -->, [incrementos](#mr-incrementos)<!-- etapa 6 -->); en C1, el método es el tradicional o SDD ([líneas](#mr-lineas)).

**Qué deja.** Tres cosas. Declarar una interfaz en el centro y su implementación afuera. Señalar en `Program.cs` el único lugar que las une. Elegir el ciclo de vida de cada registro y justificarlo. Se comprueba con la evaluación de la unidad: dado un registro con el ciclo de vida equivocado, el lector lo corrige y explica el síntoma<!-- etapa 6: ART §5.1.2, fila de U-N1.3 -->. Es lo que pide el Plan de Trabajo para la estructura: «reglas de negocio escritas una vez en el centro, probadas sin base ni pantalla, compartidas por panel y API»<!-- etapa 6: PC:L230 -->.

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2) (guía 1, «Regla de dependencia y Clean»): las referencias apuntan hacia adentro.
- [T-N1.10.3](#t-n1-10-3) y [T-N1.10.5](#t-n1-10-5) (guía 1, capítulo 4): registrar y resolver un servicio en el contenedor.
- El tramo (`Tramo`, `CodigoDeTramo`) y el caso de uso del alta (`AltaDeTramoHandler`) se dan hechos en el ejemplo base. Se aprenden después, en [U-N1.4](#u-n1-4) y [U-N1.5](#u-n1-5). Este capítulo los lee sólo por lo que piden en su constructor.
- La interfaz de C# (un tipo que declara métodos sin implementarlos) es de [U-N1.0](#u-n1-0) y [T-N1.1.3](#t-n1-1-3).

**Ejemplo base.** Los tres temas usan el mismo ejemplo, EJ-N1.14, y cada uno mira una parte distinta.

**EJ-N1.14 (AC, con `SALIDA.md`).**
- **Qué demuestra.** Los tres ciclos de vida del contenedor de .NET, elegidos y justificados en el registro de cada capa, y la dependencia cautiva. Un caso de uso registrado como Singleton se queda con la unidad de trabajo que recibió la primera vez y la usa en todos los pedidos. Las pruebas miran el registro real de `Program.cs`, y cada ámbito (`CreateScope`) hace de un pedido. No es un paso de la cadena de código de la guía: es una copia de EJ-N1.13 (la solución completa del alta del tramo, [U-N1.5](#u-n1-5)) a la que se suman `AddApplication`, `AddInfrastructure` con adaptadores en memoria, las dos llamadas en `Program.cs` y cuatro pruebas de los ciclos de vida.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`. Hace falta red para el primer restore. No pide base: la «base» es un objeto en memoria, `AlmacenDeTramos`. La base de verdad llega con EF Core, en la parte 2 de la guía.
- **Resultado esperado.** El de la corrida del 2026-12-09: el build da 0 avisos y 0 errores, y pasan las 36 pruebas (8 de Application, 21 de Domain, 1 de Infrastructure y 6 de WebAPI, de las que 4 son de los ciclos de vida).
- **Dónde.** `Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida/` del repositorio de guías, con `README.md` y `SALIDA.md`. Revisión `264647b`. Corrida del 2026-12-09 con `mcr.microsoft.com/dotnet/sdk:10.0.403`.
- **Datos.** Los de la historia HC-2 de [`Caso-De-Estudio.md`](../../01-Marco-De-Referencia/Caso-De-Estudio.md) (ruta `RN9999`; tramo `RN99990040`, pavimentado, de 20 a 31,5 km). El segundo tramo, `RN99990050`, no pavimentado, de 31,5 a 40 km, lo suma el ejemplo. Son ILUSTRATIVOS.

Para correrlo sin instalar el SDK, desde la raíz del repositorio de guías (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Adentro del contenedor, o en la carpeta del ejemplo si se tiene el SDK:

```bash
dotnet build EJ-N1.14-Ciclos-De-Vida.slnx
dotnet test EJ-N1.14-Ciclos-De-Vida.slnx --no-build
dotnet test tests/EJ-N1.14.Tramos.WebAPI.Tests --no-build --filter FullyQualifiedName~CiclosDeVida --logger 'console;verbosity=detailed'
```

La tercera orden corre sólo las cuatro pruebas de los ciclos de vida y muestra lo que imprime cada una. Las líneas `Now listening on: http://*:8080` y `Hosting environment` que aparecen en la salida las escribe la API que cada prueba levanta dentro de su propio proceso: no se abre ningún puerto.

**Temas.** [T-N1.3.1 Inversión frente a inyección](#t-n1-3-1) · [T-N1.3.2 Composition root](#t-n1-3-2) · [T-N1.3.3 Ciclos de vida](#t-n1-3-3)

<a id="t-n1-3-1"></a>
### T-N1.3.1 Inversión frente a inyección

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.14 (AC, ejemplo base del capítulo); EJ-N1.2 (E\*, ver [T-N1.10.3](#t-n1-10-3))

#### 1. Resumen ejecutivo

**Qué se aprende.** A darle al dominio una forma de guardar un tramo sin que nombre la base, y a distinguir dos ideas que se nombran juntas y no son lo mismo: dónde se declara lo que el centro necesita, y quién se lo entrega.

**Qué se necesita.** [T-N1.2.1](#t-n1-2-1) (ninguna flecha sale de `Domain`) y [T-N1.10.3](#t-n1-10-3) (registrar un servicio).

La regla de dependencia prohíbe que `Domain` referencie `Infrastructure`, y sin embargo el tramo tiene que terminar en la base. La salida es invertir la flecha. El centro declara, con sus propias palabras, lo que necesita («guardá este tramo»), y el de afuera lo implementa. En ejecución la llamada va hacia afuera, pero en el código la flecha sigue apuntando hacia adentro. Falta todavía alguien que le entregue al centro el objeto concreto. Eso es otra idea, la inyección, y se puede tener la primera sin la segunda. Esta sección separa las dos con el ejemplo base del capítulo y con el paso de EJ-N1.2 que compone todo a mano.

#### 2. Definición

**¿Cómo guarda el dominio un tramo si no puede nombrar la base?**

**Respuesta: con la inversión de dependencias. El centro declara una interfaz con lo que necesita, y la implementación vive afuera.**

Resuelve el choque entre la regla de dependencia y la necesidad de guardar. En palabras de la guía de arquitectura de Lab-Documentos: «Cuando el código de adentro necesita algo de afuera (guardar datos), declara una interfaz adentro y la implementación vive afuera. La flecha del código queda apuntando hacia adentro aunque la llamada vaya hacia afuera» (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`<!-- etapa 6: ARQ:L256 -->, que cita a Martin, 2012). En el caso, `ITramoRepository` está en `Domain` y `TramoRepositoryEnMemoria` en `Infrastructure`. Una interfaz que el centro declara para hablar con afuera se llama también puerto, y su implementación, adaptador. El repositorio como puerto es tema de [T-N1.5.2](#t-n1-5-2), que comparte esta pregunta.

**Qué no es:**
- No es la inyección. La inversión decide **dónde se declara** la interfaz, y no dice quién crea el objeto ni cómo llega. EJ-N1.2 lo muestra: en `Paso1`, la interfaz ya está adentro y `Program.cs` arma las piezas a mano, con `new`, sin contenedor (`Paso1/Program.cs:L1`).
- No es «poner una interfaz en cualquier lado». Si `ITramoRepository` se declarara en `Infrastructure`, `Domain` tendría que referenciarlo para usarla y se cerraría el ciclo que el build frena con `MSB4006` (`ARQ`<!-- etapa 6: ARQ:L434 -->; la falla, en [T-N1.2.1](#t-n1-2-1)).

**Si la clase de adentro sólo conoce la interfaz, ¿quién le da el objeto concreto que la cumple, y por dónde se lo da?**

**Respuesta: la inyección de dependencias. Un contenedor crea el objeto concreto y se lo entrega a la clase por su constructor.**

Resuelve que nadie dentro del caso de uso tenga que escribir `new TramoRepositoryEnMemoria(...)`, que es justo lo que la inversión quiere evitar. La guía de arquitectura la define como el «Mecanismo por el cual un **contenedor** entrega a cada clase las implementaciones de las interfaces que pide en su constructor» (`ARQ`<!-- etapa 6: ARQ:L257 -->). Microsoft la describe en tres piezas: una interfaz que abstrae la implementación, el registro de la dependencia en un contenedor de servicios y la «Injection of the service into the constructor of the class where it's used». Y agrega: «The framework takes on the responsibility of creating an instance of the dependency and disposing of it when it's no longer needed» ([Microsoft Learn, *Dependency injection - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview)). El contenedor, el registro y la resolución ya se vieron en [U-N1.10](#u-n1-10).

**Qué no es:**
- No es la inversión: hay inyección por constructor sin contenedor (`Paso1`) y contenedor sin que nada esté invertido.
- No es «salir a buscar» la dependencia. Pedirle el servicio al contenedor desde adentro de la clase es el localizador de servicios, que Microsoft desaconseja: «Avoid using the *service locator pattern*. For example, don't invoke GetService to obtain a service instance when you can use DI instead» ([Microsoft Learn, *Dependency injection guidelines*](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/guidelines)). Esconde lo que la clase necesita: su constructor ya no lo dice. Resolver es de [T-N1.10.5](#t-n1-10-5).

```mermaid
flowchart LR
  subgraph Adentro
    H["AltaDeTramoHandler<br/>(Application)"]
    I["ITramoRepository<br/>(Domain)"]
  end
  subgraph Afuera
    R["TramoRepositoryEnMemoria<br/>(Infrastructure)"]
  end
  H -->|usa| I
  R -->|implementa| I
  H -. "en ejecución, la llamada" .-> R
```

Las flechas continuas son dependencias del código: las dos apuntan a la interfaz, que está adentro. La punteada es el camino de la llamada cuando el programa corre. Ese camino va hacia afuera, pero no es una referencia. El artefacto que deja esta sección, `ITramoRepository` adentro y su implementación afuera, abre la pregunta siguiente: si hay una interfaz y una o más implementaciones, ¿quién decide cuál recibe cada clase? ([T-N1.3.2](#t-n1-3-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta guarda el tramo por `ITramoRepository` y confirma por `IUnidadDeTrabajo`, sin nombrar la base. La regla del alta se prueba con un repositorio falso ([T-N1.5.3](#t-n1-5-3)) | C4: la superficie es un dato del tramo; la interfaz no cambia por ella |
| E2 | El bacheo se guarda con la misma forma: una interfaz adentro, su implementación afuera | Ninguno. Qué interfaz pide el bacheo lo decide su caso de uso, cuando la cadena llegue a E2 |
| E3, E6 · No aplica | En E3 la geometría se corrige desde QGIS directamente contra la base, sin pasar por el caso de uso. En E6 la revisión en oficina no tiene una decisión de interfaces propia | — |
| E4 | No aplica a la inversión: que el sistema levante desde cero depende del arranque ([T-N1.3.2](#t-n1-3-2)), no de dónde se declara la interfaz | — |
| E5 | Fuera del compromiso: un cliente sin conexión podría guardar en el teléfono con otra implementación del mismo puerto. No se construye (criterio de esta guía) | C2: cliente MAUI |
| E7 | Antes de escribir código, decidir qué necesita el centro de afuera (guardar, consultar rutas, confirmar) y nombrarlo con palabras del caso | C1: igual con B y con C |

En C1 no hay diferencia de contenido. Con B, la interfaz sale de partir la historia en tareas por capa. Con C, la especificación nombra el puerto como restricción. La interfaz es la misma<!-- etapa 6: ART §5.1.2, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N1.14 (ejemplo base; ver la apertura).** De él, esta sección usa la inversión: dónde se declara la interfaz del repositorio y quién la implementa. El primero, `src/EJ-N1.14.Tramos.Domain/ITramoRepository.cs`, está en `Domain`, que no referencia ningún proyecto: es la interfaz de tres métodos que se leyó en [T-N1.1.3, parte 4](#t-n1-1-3) (`GetByIdAsync`, `ExistsByCodigoAsync` y `AddAsync`).

El segundo, completo, está en `Infrastructure`, que referencia a `Application`, y por ella a `Domain`:

```csharp
// src/EJ-N1.14.Tramos.Infrastructure/EnMemoria/TramoRepositoryEnMemoria.cs
using Tramos.Domain;

namespace Tramos.Infrastructure.EnMemoria;

/// <summary>
/// El adaptador del puerto ITramoRepository (declarado en Domain). Prepara el alta en la unidad de trabajo del
/// pedido y no confirma: confirma el caso de uso.
/// </summary>
public sealed class TramoRepositoryEnMemoria : ITramoRepository
{
    private readonly AlmacenDeTramos _almacen;
    private readonly UnidadDeTrabajoEnMemoria _unidadDeTrabajo;

    public TramoRepositoryEnMemoria(AlmacenDeTramos almacen, UnidadDeTrabajoEnMemoria unidadDeTrabajo)
    {
        _almacen = almacen;
        _unidadDeTrabajo = unidadDeTrabajo;
    }

    public Task<Tramo?> GetByIdAsync(Guid id, CancellationToken ct = default) =>
        Task.FromResult(_almacen.Buscar(id));

    public Task<bool> ExistsByCodigoAsync(CodigoDeTramo codigo, CancellationToken ct = default) =>
        Task.FromResult(_almacen.ExisteTramo(codigo) || _unidadDeTrabajo.EstaPreparado(codigo));

    public Task AddAsync(Tramo tramo, CancellationToken ct = default)
    {
        _unidadDeTrabajo.Preparar(tramo);
        return Task.CompletedTask;
    }
}
```

`Task<…>` y `async` son de [U-N1.0](#u-n1-0). `sealed` impide que otra clase herede de esta. La unidad de trabajo es el objeto que junta lo que un pedido preparó y lo confirma de una vez. Se presenta en [T-N1.5.2](#t-n1-5-2), y su ciclo de vida es el centro de [T-N1.3.3](#t-n1-3-3).

El caso de uso pide sus tres dependencias en el constructor y no crea ninguna. Las tres son interfaces de adentro: `ITramoRepository` de `Domain`, e `IConsultaDeRutas` e `IUnidadDeTrabajo` de `Application` (`src/EJ-N1.14.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs`, líneas 9 a 20):

```csharp
public class AltaDeTramoHandler
{
    private readonly ITramoRepository _repository;
    private readonly IConsultaDeRutas _rutas;
    private readonly IUnidadDeTrabajo _unidadDeTrabajo;

    public AltaDeTramoHandler(ITramoRepository repository, IConsultaDeRutas rutas, IUnidadDeTrabajo unidadDeTrabajo)
    {
        _repository = repository;
        _rutas = rutas;
        _unidadDeTrabajo = unidadDeTrabajo;
    }
    // …Handle: ver T-N1.5.1
```

Lo que salió (`SALIDA.md`, pasos 1 y 2): la solución compila con 0 errores, y las 8 pruebas de Application pasan con un repositorio, una consulta y una unidad de trabajo falsos. Ninguna de esas pruebas levanta la base ni `Infrastructure`. Eso es lo que la inversión hace posible ([T-N1.5.3](#t-n1-5-3)).

**EJ-N1.2 (E\*; ver [T-N1.10.3](#t-n1-10-3)).** De él, esta sección usa una sola cosa: el `Paso1` tiene inversión sin contenedor. La interfaz `IAlmacenDeProductos` está «adentro», junto a la regla, y `Program.cs` compone a mano:

```csharp
var alta = new AltaDeProducto(new ArchivoDeTexto());   // composition root: el único que conoce las dos piezas
```

La línea 4 del mismo archivo arma otra `AltaDeProducto` con `new AlmacenEnMemoria()`, «en una prueba: sin disco». El `Paso2` hace lo mismo con un `ServiceCollection`, y ahí sí hay contenedor. La salida de los tres pasos está en [T-N1.10.3](#t-n1-10-3). Dónde: Lab-Documentos (repositorio público), `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/Conceptos-DI/Paso1/Program.cs`, líneas 1 y 4, revisión `19fa5b9`; la corrida, en `Ejemplos/01-Clean/EJ-N1.2-Conceptos-DI/SALIDA.md` del repositorio de guías.

#### 5. Preguntas guía

- `Domain` necesita guardar un tramo. ¿Qué escribís en `Domain` y qué escribís en `Infrastructure`? ¿Hacia dónde apunta cada referencia?
  - *Pista:* la primera respuesta de [T-N1.3.1, parte 2](#t-n1-3-1) y los dos archivos de la parte 4.
- Te pasan un caso de uso con `new RepositorioSql(...)` en el medio de `Handle`. ¿Qué regla rompe, y qué cambiarías primero, la interfaz o el registro?
  - *Pista:* la segunda respuesta de [T-N1.3.1, parte 2](#t-n1-3-1) y la regla de [T-N1.2.1, parte 2](#t-n1-2-1).
- En `Paso1` de EJ-N1.2 no hay contenedor. ¿Hay inversión? ¿Hay inyección? ¿Qué cambia en `Paso2`?
  - *Pista:* los dos «Qué no es» de [T-N1.3.1, parte 2](#t-n1-3-1) y EJ-N1.2 en la parte 4.
- ¿Por qué el mismo `AltaDeTramoHandler` funciona con el repositorio en memoria y con uno falso de prueba sin cambiar una línea?
  - *Pista:* las flechas del diagrama de [T-N1.3.1, parte 2](#t-n1-3-1); la prueba con un repositorio falso es de [T-N1.5.3](#t-n1-5-3).
- ¿Cuándo no aplica? Cuando el código de adentro no necesita nada de afuera: una regla que sólo calcula con sus datos (la progresiva de destino mayor que la de origen) no pide interfaz. Tampoco hace falta en un guion o un prototipo con una sola implementación posible y sin reglas que proteger; ahí la interfaz agrega un archivo y no impide nada (`ARQ`<!-- etapa 6: ARQ:L531 -->, para la regla de dependencia en general).
  - *Pista:* el «¿Cuándo no aplica?» de [T-N1.2.1](#t-n1-2-1), para la regla en general.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `ITramoRepository` declarada en `Infrastructure`, «porque ahí está la base» | `ITramoRepository` en `Domain`; `TramoRepositoryEnMemoria` en `Infrastructure` la implementa |
| «Uso inyección, así que mi código está invertido» | «La interfaz está adentro (inversión) y el contenedor la entrega por constructor (inyección): son dos decisiones» |
| El handler hace `new TramoRepositoryEnMemoria(...)` | El handler pide `ITramoRepository` en su constructor |
| La interfaz copia los nombres de la tabla (`InsertRowAsync`) | La interfaz habla con palabras del caso (`AddAsync(Tramo)`, `ExistsByCodigoAsync`) |

**Antipatrones.**
- Declarar la interfaz junto a su implementación.
- Pedir el servicio al contenedor desde adentro de la clase (`GetService` en el medio de un método).
- Una interfaz por clase «por las dudas», sin que el centro la necesite.
- Creer que el contenedor es lo que invierte la dependencia.

**Puntos clave.**
- La inversión decide dónde se declara la interfaz: adentro, con palabras del caso.
- La inyección decide cómo llega el objeto concreto: por el constructor, desde afuera.
- La flecha del código apunta hacia adentro aunque la llamada vaya hacia afuera.
- Se puede invertir sin contenedor (`Paso1`); el contenedor sólo automatiza la composición.

#### 7. Anexo

Plantilla comentada del par interfaz e implementación, el artefacto de esta sección:

```csharp
// En el proyecto de adentro (Domain o Application): ¿quién necesita esto?
namespace Tramos.Domain;

// ¿Qué necesita el centro de afuera, dicho con palabras del caso y sin nombrar la base?
public interface ITramoRepository
{
    // ¿Qué tipos aparecen en la firma? Todos tienen que ser de adentro (Tramo, CodigoDeTramo).
    Task AddAsync(Tramo tramo, CancellationToken ct = default);
}

// En el proyecto de afuera (Infrastructure): ¿quién sabe cómo hacerlo de verdad?
public sealed class TramoRepositoryEnMemoria : ITramoRepository { /* … */ }
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Proyecto de la interfaz | ¿Qué proyecto la usa? La interfaz va en ése o más adentro, nunca afuera |
| Nombre y métodos | ¿Qué diría alguien del caso que hace falta («guardar un tramo», «saber si existe la ruta»)? |
| Tipos de la firma | ¿Algún tipo es de EF Core, de SQL o de HTTP? Si sí, la interfaz no está invertida |
| Proyecto de la implementación | ¿Qué proyecto conoce la tecnología? Ése la implementa |
| Constructor de quien la usa | ¿Pide la interfaz, o crea la implementación con `new`? |

**Lista de verificación.**
- [ ] La interfaz está en el proyecto que la usa, o más adentro.
- [ ] Su firma sólo nombra tipos de adentro.
- [ ] La implementación está en `Infrastructure`, y `Domain` sigue sin referencias (`dotnet list … reference`).
- [ ] Quien la usa la recibe en el constructor y no hace `new` de la implementación.
- [ ] Una prueba con una implementación falsa pasa sin levantar la base.

**Fuentes.**
- `ARQ`, `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` del repositorio público Lab-Documentos, revisión `19fa5b9` (L256, L257, L434, L531).
- Lab-Documentos, `…/Conceptos-DI/Paso1/Program.cs`, revisión `19fa5b9`.
- `Ejemplos/01-Clean/EJ-N1.2-Conceptos-DI/SALIDA.md` (2026-12-09).
- Microsoft Learn, *Dependency injection - .NET*, https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview (actualizada el 2026-04-23; consultada el 2026-12-09).
- Microsoft Learn, *Dependency injection guidelines*, https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/guidelines (actualizada el 2026-12-08; consultada el 2026-12-09).
- Robert C. Martin, *The Clean Architecture*, https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html, vía `ARQ` (referencia de L2900).
- `Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida/SALIDA.md`, pasos 1 y 2 (2026-12-09).

<a id="t-n1-3-2"></a>
### T-N1.3.2 Composition root

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N1.14 (AC, ejemplo base del capítulo); EJ-N1.3 (E, ver [T-N1.10.1](#t-n1-10-1)); EJ-N1.7 (E\*, ver [T-N1.10.4](#t-n1-10-4))

#### 1. Resumen ejecutivo

**Qué se aprende.** A señalar el único lugar de la aplicación que conoce todas las piezas y decide qué implementación recibe cada interfaz. También a explicar por qué la `WebAPI` referencia a `Infrastructure` sin romper la regla de dependencia.

**Qué se necesita.** [T-N1.3.1](#t-n1-3-1) y [T-N1.10.2](#t-n1-10-2) (las dos mitades de `Program.cs`).

Con la inversión, `Domain` y `Application` sólo conocen interfaces. Alguien tiene que decir «cuando pidan `ITramoRepository`, entregá `TramoRepositoryEnMemoria`», y ese alguien no puede estar adentro, porque nombraría algo de afuera. La respuesta es un solo lugar, cerca del arranque, que conoce a todos: el composition root. En el caso es el `Program.cs` de la `WebAPI`. Esta sección dice por qué ahí, qué no habilita y qué pasa cuando la aplicación tiene dos puntos de entrada. El cómo escribe .NET esos registros es de [U-N1.10](#u-n1-10). Acá queda el porqué.

#### 2. Definición

**¿Quién decide qué implementación recibe cada interfaz?**

**Respuesta: el composition root, un único lugar cerca del punto de entrada que conoce todas las piezas y las une. En el caso, el `Program.cs` de la `WebAPI`.**

Resuelve dónde vive el único código que tiene permiso para nombrar a la vez el centro y el borde. El término es de Mark Seemann, que lo define como «a (preferably) unique location in an application where modules are composed together» y lo ubica lo más cerca posible del punto de entrada. La guía de arquitectura lo resume así: «El único lugar del programa que conoce todas las piezas y registra en el contenedor qué implementación corresponde a cada interfaz» (`ARQ`<!-- etapa 6: ARQ:L258 -->, que cita a Seemann, 2011). Es «único» por aplicación, es decir, por proceso que arranca, no por solución.

**Qué no es:**
- No es el contenedor. El contenedor cumple lo que se le registra; decide quien escribe el registro, en un solo lugar.
- No es un permiso para que el panel o un controlador llamen a `Infrastructure`. La `WebAPI` la referencia sólo para registrar. «la conoce solo para registrar en el contenedor qué implementación usar; no la llama» (`ARQ`<!-- etapa 6: ARQ:L439 -->). Y en la tabla de referencias permitidas: «En todos los casos: ningún cliente referencia `Infrastructure`» (`ARQ`<!-- etapa 6: ARQ:L2424 -->).
- No es cualquier clase con un `new`. Si el cableado se reparte (un `new` en un controlador, otro en un servicio), ningún lugar sabe cómo se arma la aplicación, y cambiar una implementación obliga a buscarla en todo el código.
- No es el cómo de .NET. `WebApplication.CreateBuilder`, `builder.Services` y el orden de `Program.cs` son de [T-N1.10.1](#t-n1-10-1) y [T-N1.10.2](#t-n1-10-2).

```mermaid
flowchart TB
  P["WebAPI · Program.cs<br/>(composition root)"]
  P -->|"AddApplication()"| A["Application<br/>DependencyInjection.cs"]
  P -->|"AddInfrastructure()"| I["Infrastructure<br/>DependencyInjection.cs"]
  I -->|implementa| D["Domain · ITramoRepository<br/>Application · IUnidadDeTrabajo, IConsultaDeRutas"]
  PA["Panel"] -->|referencia| C["Contracts"]
```

`Program.cs` llama a un método por capa, y cada capa dice qué aporta y cuánto vive cada cosa ([T-N1.3.3](#t-n1-3-3)). El panel no aparece del lado de `Infrastructure`: en la variante del caso, el panel pasa por la API y referencia sólo `Contracts` ([T-N1.6.3](#t-n1-6-3)). El artefacto de esta sección es `Program.cs` con los registros, y cada registro lleva un ciclo de vida. Eso abre la pregunta siguiente: ¿cuánto dura lo que entrega el contenedor? ([T-N1.3.3](#t-n1-3-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo se arma en un solo lugar: `Program.cs` llama a `AddApplication` y `AddInfrastructure`. Cambiar el repositorio en memoria por uno con EF Core toca `Infrastructure` y nada de `Domain` ni de `Application` | C2: con el panel por la API hay un solo composition root, el de la `WebAPI` |
| E2 | El bacheo suma sus registros en los mismos `Add…` de cada capa; `Program.cs` no cambia | Ninguno |
| E3, E6 · No aplica | QGIS escribe en la base sin pasar por la aplicación; la revisión en oficina no arma piezas propias | — |
| E4 | Que el sistema levante desde cero empieza en el composition root: si falta un registro, la aplicación no arranca o falla en el primer pedido. El caso del servicio sin registrar es de EJ-N1.22 ([T-N1.10.7](#t-n1-10-7)) | C3: en I1, el esqueleto ya arranca con sus registros |
| E5 | Fuera del compromiso: una app MAUI sería otra aplicación, con su propio composition root | C2: cliente MAUI |
| E7 | Decidir, antes del código, cuántos puntos de entrada tendrá el sistema; cada uno es un composition root | C1: igual con B y con C |

En C1 no hay diferencia de contenido. Con C, la constitución puede fijar qué registra cada capa, y se verifica igual, leyendo `Program.cs`<!-- etapa 6: ART §5.1.2, U-N1.10, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N1.14 (ejemplo base; ver la apertura).** De él, esta sección usa el composition root, `Program.cs` de la `WebAPI` (`src/EJ-N1.14.Tramos.WebAPI/Program.cs`), completo:

```csharp
using Tramos.Application;
using Tramos.Infrastructure;

var builder = WebApplication.CreateBuilder(args);

// El composition root: el único lugar que junta las capas. Cada capa dice lo suyo y Program.cs sólo las llama.
// La WebAPI nombra Infrastructure sólo acá; ningún otro cliente (el panel) la referencia.
builder.Services.AddApplication();      // los casos de uso, con su ciclo de vida
builder.Services.AddInfrastructure();   // qué implementación recibe cada puerto, con su ciclo de vida

var app = builder.Build();

// Las capas que la WebAPI alcanza por sus referencias. Domain no está referenciado
// directamente: llega a través de Application, porque las referencias son transitivas.
app.MapGet("/capas", () => new[]
{
    Tramos.Domain.Capa.Nombre,
    Tramos.Application.Capa.Nombre,
    Tramos.Infrastructure.Capa.Nombre,
    Tramos.Contracts.Capa.Nombre,
});

app.Run();
```

Las líneas 8 y 9 del archivo son el cableado (los números son los del archivo, y coinciden con los del bloque). `AddApplication` y `AddInfrastructure` son métodos de extensión: métodos estáticos que se escriben con `this` antes del primer parámetro y se llaman como si fueran de `builder.Services`. Se escriben en [T-N1.0.2](#t-n1-0-2), y por qué cada capa tiene el suyo es de [T-N1.10.4](#t-n1-10-4). La línea 19 del archivo nombra `Infrastructure` sólo para la demostración de `/capas` de [T-N1.2.1](#t-n1-2-1).

Leído en el código (no es una corrida):
- En la `WebAPI`, la palabra `Infrastructure` aparece sólo en `Program.cs` (líneas 2, 7, 9 y 19 del archivo) y en la referencia de su `.csproj`.
- El `.csproj` del panel tiene una sola referencia, a `Contracts`.
- Lo que sí salió de la corrida: con esos registros, la API arranca en cada prueba y las 6 pruebas de `WebAPI` pasan (`SALIDA.md`, paso 2).

**EJ-N1.3 (E; ver [T-N1.10.1](#t-n1-10-1)).** El mismo papel en el laboratorio de la guía de arquitectura, con un comentario que lo nombra. De él, esta sección usa sólo las líneas 14 a 18:

```csharp
// Composition root: cambió la implementación del repositorio; Domain y Application no se tocaron.
builder.Services.AddInfrastructure(builder.Configuration.GetConnectionString("MyProject") ?? "Data Source=myproject.db");
builder.Services.AddScoped<CrearProductoHandler>();
builder.Services.AddScoped<ObtenerProductosHandler>();
builder.Services.AddScoped<ObtenerProductoPorIdHandler>();
```

Acá los handlers se registran sueltos en `Program.cs`. En EJ-N1.14 los registra `AddApplication`. El composition root es el mismo; cambia cuánto detalle ve. La guía de arquitectura dice cómo comprobarlo: un paso del laboratorio busca la palabra `Infrastructure` en el código de la `WebAPI`, y «aparece solo en `Program.cs`» (`ARQ`<!-- etapa 6: ARQ:L441 -->). Dónde: Lab-Documentos (repositorio público), `…/Dot-NET-Arquitectura-Lab/MyProject/src/Backend/MyProject.WebAPI/Program.cs`, líneas 14 a 18, revisión `19fa5b9`.

**EJ-N1.7 (E\*; ver [T-N1.10.4](#t-n1-10-4)).** La otra respuesta a «¿dónde vive el registro si hay dos puntos de entrada?». En Lab-E2E.WebBlazor, `AddApplication` dice de sí mismo: «Registra los casos de uso. Lo invoca cada punto de composición: la web y la API» (`src/MovilidadUrbana.Web/Application/DependencyInjection.cs`, línea 7, revisión `59399ba`). Son dos aplicaciones, cada una con su composition root, que comparten el mismo `Add…`. En el caso de estudio hay uno solo, porque el panel pasa por la API. El código no tiene salida registrada (E\*). Esta sección lo usa por lo que dice, no por lo que imprime.

#### 5. Preguntas guía

- Abrís una solución que no conocés. ¿Cómo encontrás el composition root, y qué buscás para saber qué implementación recibe `ITramoRepository`?
  - *Pista:* la respuesta de [T-N1.3.2, parte 2](#t-n1-3-2) y la búsqueda de la palabra `Infrastructure` en EJ-N1.3, parte 4.
- La `WebAPI` referencia a `Infrastructure`. ¿Rompe la regla de dependencia? ¿Qué uso de esa referencia sí la rompería?
  - *Pista:* el segundo «Qué no es» de [T-N1.3.2, parte 2](#t-n1-3-2).
- Querés cambiar el repositorio en memoria por uno con EF Core. ¿Qué archivos tocás, y cuáles no deberían cambiar?
  - *Pista:* la fila E1 de [T-N1.3.2, parte 3](#t-n1-3-2) y el comentario de EJ-N1.3 en la parte 4.
- ¿Dónde vive el registro si hay dos puntos de entrada, el panel y la API? ¿Y en la variante del caso, donde el panel pasa por la API?
  - *Pista:* el párrafo bajo el diagrama de [T-N1.3.2, parte 2](#t-n1-3-2) y EJ-N1.7 en la parte 4.
- ¿Cuándo no aplica? En un programa sin contenedor y con dos o tres piezas, el composition root existe igual, pero es una línea con `new` (`Paso1/Program.cs:L1` de EJ-N1.2), y separarlo por capa no aporta. Tampoco se agrega un segundo composition root para «ordenar» una sola aplicación: uno por proceso que arranca.
  - *Pista:* la definición de Seemann en [T-N1.3.2, parte 2](#t-n1-3-2) y `Paso1` de EJ-N1.2 en [T-N1.3.1, parte 4](#t-n1-3-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un controlador hace `new TramoRepositoryEnMemoria(...)` | El controlador pide la interfaz; sólo `Program.cs` la une a su implementación |
| El panel referencia `Infrastructure` «para registrar lo mismo que la API» | El panel referencia `Contracts` y pasa por la API; o, con dos aplicaciones, cada una llama al mismo `Add…` (EJ-N1.7) |
| «La `WebAPI` referencia `Infrastructure`: la regla está rota» | «La referencia existe sólo para el arranque; ningún controlador usa un tipo de `Infrastructure`» |
| `Program.cs` con cuarenta `AddScoped` de todas las capas mezclados | Una llamada por capa, y cada capa dice lo suyo |

**Antipatrones.** Repartir el cableado por el código; usar la referencia del arranque para llamar a `Infrastructure` desde un controlador; un cliente que referencia `Infrastructure`; un «composition root» que no está cerca del arranque y se ejecuta tarde, cuando ya hubo pedidos.

**Puntos clave.**
- Un solo lugar por aplicación decide qué implementación recibe cada interfaz, y está junto al arranque.
- En el caso es el `Program.cs` de la `WebAPI`; el panel no compone porque pasa por la API.
- La referencia `WebAPI → Infrastructure` es para registrar, no para llamar.
- Cada capa aporta su `Add…`; `Program.cs` sólo los llama ([T-N1.10.4](#t-n1-10-4)).

#### 7. Anexo

Plantilla comentada del composition root, el artefacto de esta sección:

```csharp
// ¿Qué proyecto arranca esta aplicación? Este archivo va en ése, y sólo en ése.
var builder = WebApplication.CreateBuilder(args);

// ¿Qué aporta cada capa? Una llamada por capa, en la primera mitad de Program.cs (T-N1.10.2).
builder.Services.AddApplication();      // ¿cuánto vive cada caso de uso? (T-N1.3.3)
builder.Services.AddInfrastructure();   // ¿qué implementación recibe cada interfaz, y cuánto vive?

var app = builder.Build();
// … segunda mitad: el pipeline (T-N1.10.2)
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Proyecto | ¿Qué proceso arranca? Si hay dos (web y API), ¿cada uno tiene el suyo? |
| Llamadas `Add…` | ¿Qué capas aportan servicios? ¿Falta alguna cuya interfaz se pide en un constructor? |
| Referencias del proyecto | ¿Las referencias a `Infrastructure` se usan sólo en este archivo? |
| Lo que no va | ¿Hay algún `new` de una implementación fuera de este archivo o de un `Add…`? |

**Lista de verificación.**
- [ ] Hay un solo composition root por aplicación, en el proyecto que arranca.
- [ ] Fuera de `Program.cs`, ningún archivo de la `WebAPI` nombra `Infrastructure`.
- [ ] Ningún cliente (el panel) referencia `Infrastructure`.
- [ ] Cada capa expone su `Add…` y `Program.cs` sólo los llama.
- [ ] Cambiar una implementación toca `Infrastructure` (y su `Add…`), no `Domain` ni `Application`.

**Fuentes.**
- `ARQ` (L258, L437 a L441, L2424).
- Mark Seemann, *Composition Root*, https://blog.ploeh.dk/2011/07/28/CompositionRoot/, vía `ARQ` (referencia de L2938).
- Lab-Documentos, `…/MyProject/src/Backend/MyProject.WebAPI/Program.cs`, revisión `19fa5b9`.
- Lab-E2E.WebBlazor (repositorio público), `src/MovilidadUrbana.Web/Application/DependencyInjection.cs`, revisión `59399ba`.
- `Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida/` (`Program.cs` y `SALIDA.md`, paso 2; 2026-12-09).

<a id="t-n1-3-3"></a>
### T-N1.3.3 Ciclos de vida

Marca PPS: esencial · Escenarios: E1, E2, E4 · Ejemplos: EJ-N1.14 (AC, ejemplo base del capítulo; con la falla provocada)

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir cuánto vive cada objeto que entrega el contenedor (uno para toda la aplicación, uno por pedido o uno cada vez), a justificarlo, y a reconocer y corregir la dependencia cautiva: un objeto que vive mucho y se queda con otro que tendría que vivir poco.

**Qué se necesita.** [T-N1.3.2](#t-n1-3-2), [T-N1.10.3](#t-n1-10-3) y [T-N1.10.5](#t-n1-10-5), y el ejemplo base corriendo.

Cada registro del composition root dice dos cosas: qué implementación recibe una interfaz y cuánto vive. Lo segundo no es un detalle. Un pedido de alta prepara un tramo en su unidad de trabajo, y esa unidad tiene que ser de ese pedido y de ningún otro. Si el caso de uso que la recibe vive toda la aplicación, se queda con la primera que le dieron y la usa para todos. En el ejemplo base eso no rompe nada a la vista: las dos altas se guardan, y el error sólo aparece cuando se mira quién confirmó cada una. Esta sección muestra los tres ciclos de vida en el registro del caso, la falla provocada y su corrección. Cómo se detecta al arrancar es de [T-N1.10.7](#t-n1-10-7).

#### 2. Definición

El ámbito (*scope*) se definió en [T-N1.10.5](#t-n1-10-5): en una API, uno por pedido HTTP; en una prueba se abre a mano con `CreateScope()`. Descartar (*dispose*) un objeto es avisarle que no se va a usar más, para que libere lo que tiene; en .NET, llamar a su `Dispose()`.

**¿Cuánto dura lo que entrega el contenedor?**

**Respuesta: lo que diga su ciclo de vida, elegido en el registro. Singleton, uno para toda la aplicación; Scoped, uno por ámbito (en una API, por pedido); Transient, uno nuevo cada vez que alguien lo pide.**

Resuelve qué objetos comparten estado y cuáles no. La guía de arquitectura lo resume en una tabla (`ARQ`<!-- etapa 6: ARQ:L463-L465 -->):
- `AddSingleton`: «Una para todo el programa».
- `AddScoped`: «Una por *scope*; en ASP.NET Core, por petición HTTP».
- `AddTransient`: «Una por cada vez que alguien la pide».

Microsoft agrega cuándo se descartan. Los Scoped, al terminar el pedido: «scoped services are disposed at the end of the request». Los Singleton, al cerrar la aplicación: «singleton services are disposed when the ServiceProvider is disposed on application shutdown». Y también que «Singleton services must be thread safe» (*Service lifetimes*, ya citada). La regla práctica de la guía de arquitectura: «un handler que recibe un `DbContext` no puede ser Singleton, porque retendría una sesión con la base para siempre; el Repository en memoria de L13 no puede ser Scoped, porque perdería los datos al terminar la petición» (`ARQ`<!-- etapa 6: ARQ:L467 -->).

**Qué no es:**
- No es una preferencia de estilo: cambia qué objetos comparten estado entre pedidos.
- No es el patrón Singleton del diseño clásico, la clase con una instancia estática. Microsoft pide lo contrario: «Don't implement the singleton design pattern and provide code to dispose of the singleton» (*Service lifetimes*); el contenedor maneja la vida.

**¿Qué le pasa a un objeto que tendría que vivir un pedido cuando lo recibe otro que vive toda la aplicación?**

**Respuesta: queda cautivo. Vive lo que vive quien lo retiene, y lo comparten todos los pedidos. Es la dependencia cautiva.**

Resuelve por qué la regla «un servicio no puede vivir más que lo que recibe» no es una formalidad. Microsoft toma el término de Seemann: «The term "captive dependency" […] refers to the misconfiguration of service lifetimes, where a longer-lived service holds a shorter-lived service captive» (*Dependency injection guidelines*, ya citada). Y advierte sobre el efecto: «Do ***not*** resolve a scoped service directly from a singleton using constructor injection or by requesting it from IServiceProvider in the singleton. Doing so causes the scoped service to behave like a singleton, which can lead to incorrect state when processing subsequent requests» (*Service lifetimes*). Lo que sí se puede: «Resolve a singleton service from a scoped or transient service» y «Resolve a scoped service from another scoped or transient service» (misma página).

**Qué no es:**
- No es un error de compilación: el código compila igual.
- Tampoco es siempre un error al arrancar. En EJ-N1.14, con el entorno en Production, la API arrancó con el registro equivocado y el error sólo se vio en el resultado (parte 4).
- Detectarlo al arrancar es de [T-N1.10.7](#t-n1-10-7). Este tema es dueño de la causa.

```mermaid
flowchart LR
  subgraph App["Aplicación (Singleton)"]
    H["AltaDeTramoHandler<br/>registrado Singleton"]
    U1["unidad de trabajo n.º 1"]
  end
  subgraph P1["pedido 1"]
    U2["unidad n.º 2"]
  end
  subgraph P2["pedido 2"]
    U3["unidad n.º 3"]
  end
  H -->|la retiene| U1
  P1 -. "usa el handler" .-> H
  P2 -. "usa el handler" .-> H
```

Es el dibujo de la falla provocada de la parte 4, con los números que salieron de la corrida: los dos pedidos pasan por el mismo handler, y el handler confirma con la n.º 1. El artefacto que deja esta sección es el registro de cada servicio con su ciclo de vida y su porqué. Con él se cierra la cadena de N1 sobre cómo se cablea el caso. Lo que sigue es el cierre del arranque, dónde vive el registro de cada capa ([T-N1.10.4](#t-n1-10-4)); después, el centro: ¿qué es verdad de un tramo en cualquier pantalla y en cualquier vía? ([T-N1.4.1](#t-n1-4-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo: el caso de uso y su unidad de trabajo, Scoped (uno por pedido); el almacén, Singleton; la consulta de rutas, Transient | C2: con Blazor Interactive Server, el ámbito no es un pedido HTTP sino el circuito del usuario; qué cambia es de [U-N4.1](#u-n4-1)<!-- etapa 6 -->, SIN VERIFICAR en esta guía |
| E2 | El bacheo repite la elección: su caso de uso recibe la misma unidad de trabajo y vive lo mismo | Ninguno |
| E3, E5, E6 · No aplica | E3 escribe desde QGIS sin pasar por el contenedor; E5 y E6 están fuera del compromiso | — |
| E4 | En la demostración en otra computadora, el entorno lo fija la configuración. Con Production, el registro equivocado no frenó el arranque en EJ-N1.14: lo encontró una prueba. Criterio de esta guía: una prueba de ciclos de vida en verde antes de E4 | C3: en I1 ya hay registros que probar |
| E7 | No aplica: el ciclo de vida se decide con el código, no al partir el problema en tareas | — |

#### 4. Ejemplos concretos

**EJ-N1.14 (ejemplo base; ver la apertura).** De él, esta sección usa los dos registros, la unidad de trabajo, las cuatro pruebas y la falla provocada.

**Qué vive cuánto.** El registro de cada capa, completo. Primero `Application`:

```csharp
// src/EJ-N1.14.Tramos.Application/DependencyInjection.cs
using Microsoft.Extensions.DependencyInjection;
using Tramos.Application.AltaDeTramo;

namespace Tramos.Application;

/// <summary>
/// Lo que Application le aporta al contenedor: sus casos de uso. Application no elige implementaciones de los
/// puertos (eso es de Infrastructure); sólo dice cuánto vive cada caso de uso.
/// </summary>
public static class DependencyInjection
{
    public static IServiceCollection AddApplication(this IServiceCollection services)
    {
        // Scoped, uno por pedido. El handler recibe IUnidadDeTrabajo, que es Scoped: un servicio no puede vivir
        // más que lo que recibe. Si fuera Singleton, se quedaría con la primera unidad de trabajo que le dieron
        // y la usaría en todos los pedidos (la dependencia cautiva). Transient también serviría; Scoped alcanza.
        services.AddScoped<AltaDeTramoHandler>();

        return services;
    }
}
```

Después `Infrastructure`:

```csharp
// src/EJ-N1.14.Tramos.Infrastructure/DependencyInjection.cs
using Microsoft.Extensions.DependencyInjection;
using Tramos.Application;
using Tramos.Domain;
using Tramos.Infrastructure.EnMemoria;

namespace Tramos.Infrastructure;

/// <summary>
/// Lo que Infrastructure le aporta al contenedor: qué implementación recibe cada puerto, y cuánto vive.
/// Quien arranca la aplicación (Program.cs) llama a AddInfrastructure y no sabe nada más.
/// </summary>
public static class DependencyInjection
{
    public static IServiceCollection AddInfrastructure(this IServiceCollection services)
    {
        // Singleton: uno para toda la aplicación. Es la «base» en memoria: si cada pedido tuviera la suya,
        // lo que se confirma en un pedido no existiría en el siguiente.
        services.AddSingleton<AlmacenDeTramos>();

        // Scoped: una por pedido. Lo que un pedido prepara no lo ve ni lo confirma otro. El repositorio y el
        // caso de uso del mismo pedido reciben la misma (por eso IUnidadDeTrabajo se pide a la clase concreta).
        services.AddScoped<UnidadDeTrabajoEnMemoria>();
        services.AddScoped<IUnidadDeTrabajo>(sp => sp.GetRequiredService<UnidadDeTrabajoEnMemoria>());
        services.AddScoped<ITramoRepository, TramoRepositoryEnMemoria>();

        // Transient: una nueva cada vez que alguien la pide. No guarda nada propio; Scoped también serviría.
        services.AddTransient<IConsultaDeRutas, ConsultaDeRutasEnMemoria>();

        return services;
    }
}
```

`IServiceCollection` viene del paquete `Microsoft.Extensions.DependencyInjection.Abstractions`, en la versión 10.0.12 que fija `Directory.Packages.props` en la raíz del repositorio (nuget.org, https://www.nuget.org/packages/Microsoft.Extensions.DependencyInjection.Abstractions/10.0.12). Es la misma versión que ya arrastra EF Core 10.0.12.

La línea de `IUnidadDeTrabajo` usa una fábrica: `sp => sp.GetRequiredService<UnidadDeTrabajoEnMemoria>()` le pide al contenedor la unidad concreta del mismo ámbito. Así el repositorio, que pide la clase concreta, y el caso de uso, que pide la interfaz, reciben el mismo objeto dentro de un pedido. La prueba de Scoped lo comprueba (abajo). Registrar por fábrica es de [T-N1.10.4](#t-n1-10-4).

| Servicio | Ciclo de vida | Qué recibe | Por qué |
| --- | --- | --- | --- |
| `AlmacenDeTramos` (hace de base) | Singleton | nada | lo confirmado en un pedido tiene que existir en el siguiente; lo comparten pedidos simultáneos, y por eso cada acceso pasa por un candado (`lock`) |
| `UnidadDeTrabajoEnMemoria` (`IUnidadDeTrabajo`) | Scoped | el almacén (Singleton: vive más, se puede) | lo que un pedido prepara no lo ve ni lo confirma otro |
| `TramoRepositoryEnMemoria` (`ITramoRepository`) | Scoped | el almacén y la unidad del pedido | comparte la unidad con el caso de uso del mismo pedido |
| `ConsultaDeRutasEnMemoria` (`IConsultaDeRutas`) | Transient | el almacén | no guarda nada propio |
| `AltaDeTramoHandler` | Scoped | repositorio, consulta y unidad | recibe servicios Scoped: no puede vivir más que ellos |

La unidad de trabajo del ejemplo lleva un número, para ver en las pruebas cuál usó cada pedido, y se marca como descartada cuando el contenedor la descarta. Completa:

```csharp
// src/EJ-N1.14.Tramos.Infrastructure/EnMemoria/UnidadDeTrabajoEnMemoria.cs
using Tramos.Application;
using Tramos.Domain;

namespace Tramos.Infrastructure.EnMemoria;

/// <summary>
/// Guarda lo que un pedido dejó preparado hasta que el caso de uso confirma, como hará el DbContext de EF Core.
/// Es del pedido: cuando el pedido termina, el contenedor la descarta (Dispose) y ya no se puede usar.
/// Cada una lleva un número, para ver en las pruebas cuál usó cada pedido.
/// </summary>
public sealed class UnidadDeTrabajoEnMemoria : IUnidadDeTrabajo, IDisposable
{
    private static int _creadas;
    private readonly AlmacenDeTramos _almacen;
    private readonly List<Tramo> _pendientes = new();

    public UnidadDeTrabajoEnMemoria(AlmacenDeTramos almacen)
    {
        _almacen = almacen;
        Numero = Interlocked.Increment(ref _creadas);
    }

    public int Numero { get; }

    public bool Descartada { get; private set; }

    public void Preparar(Tramo tramo)
    {
        ObjectDisposedException.ThrowIf(Descartada, this);
        _pendientes.Add(tramo);
    }

    public bool EstaPreparado(CodigoDeTramo codigo) => _pendientes.Any(t => t.Codigo == codigo);

    public Task<int> ConfirmarAsync(CancellationToken ct = default)
    {
        ObjectDisposedException.ThrowIf(Descartada, this);
        var filas = _pendientes.Count;
        _almacen.Guardar(_pendientes, Numero);
        _pendientes.Clear();
        return Task.FromResult(filas);
    }

    public void Dispose() => Descartada = true;
}
```

`Interlocked.Increment` suma uno a un contador compartido sin que dos hilos se pisen.

**Las cuatro pruebas** están en `tests/EJ-N1.14.Tramos.WebAPI.Tests/CiclosDeVidaTests.cs`. Levantan la API real con `WebApplicationFactory<Program>`, una clase de pruebas de ASP.NET Core que arranca la aplicación dentro del proceso de la prueba; su uso es de la guía 2, [U-N5.3](#u-n5-3)<!-- etapa 6 -->. Fijan el entorno en Production a propósito: en Development el contenedor revisa los ciclos de vida al arrancar, y en Production no, así que lo que se ve es el síntoma. Lo dice *Service lifetimes*: «By default, in the development environment, resolving a service from another service with a longer lifetime throws an exception». Y lo midió EJ-N1.22 con `WebApplication.CreateBuilder`: el mismo registro equivocado detiene la app en Development y arranca en Production (`Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md`, «Lo que sirve a quien escribe»; ver [T-N1.10.7](#t-n1-10-7)). Cada `CreateScope()` hace de un pedido.
- `Singleton_el_almacen_es_uno_para_toda_la_aplicacion`: dos ámbitos reciben el mismo almacén.
- `Scoped_cada_pedido_tiene_su_unidad_de_trabajo_y_al_terminar_se_descarta`: dentro de un ámbito, la unidad pedida por la clase y por la interfaz es la misma; al cerrarse el ámbito queda descartada; otro ámbito recibe otra.
- `Transient_la_consulta_de_rutas_es_nueva_cada_vez`: dos pedidos de `IConsultaDeRutas` en el mismo ámbito dan dos objetos.
- `Cada_alta_la_confirma_la_unidad_de_trabajo_de_su_pedido`: la que decide. Completa:

```csharp
[Test]
public async Task Cada_alta_la_confirma_la_unidad_de_trabajo_de_su_pedido()
{
    // Dos pedidos de alta, uno después del otro, con los datos de la historia del alta. ILUSTRATIVOS.
    var altas = new[]
    {
        new AltaDeTramoCommand("RN99990040", Superficie.Pavimentada, 20m, 31.5m),
        new AltaDeTramoCommand("RN99990050", Superficie.NoPavimentada, 31.5m, 40m),
    };
    var unidadesDeLosPedidos = new List<int>();

    foreach (var alta in altas)
    {
        using var pedido = _fabrica.Services.CreateScope();
        var handler = pedido.ServiceProvider.GetRequiredService<AltaDeTramoHandler>();
        await handler.Handle(alta);
        unidadesDeLosPedidos.Add(pedido.ServiceProvider.GetRequiredService<UnidadDeTrabajoEnMemoria>().Numero);
    }

    var almacen = _fabrica.Services.GetRequiredService<AlmacenDeTramos>();
    var unidadesQueConfirmaron = almacen.Confirmaciones.Select(c => c.UnidadDeTrabajo).ToList();
    foreach (var c in almacen.Confirmaciones)
        TestContext.Out.WriteLine($"{c.Codigo}: lo confirmó la unidad de trabajo n.º {c.UnidadDeTrabajo}");
    TestContext.Out.WriteLine($"unidades de los pedidos: {string.Join(", ", unidadesDeLosPedidos)}");

    Assert.That(unidadesQueConfirmaron, Is.EqualTo(unidadesDeLosPedidos),
        "cada alta tiene que confirmarla la unidad de trabajo de su propio pedido");
}
```

En la prueba, `GetRequiredService` hace de ASP.NET Core, que resuelve el caso de uso en cada pedido. Dentro de la aplicación no se escribe así ([T-N1.10.5](#t-n1-10-5)).

**Con el registro correcto** (`SALIDA.md`, paso 3), las cuatro pruebas pasan, y la decisiva imprime:

```text
RN99990040: lo confirmó la unidad de trabajo n.º 1
RN99990050: lo confirmó la unidad de trabajo n.º 2
unidades de los pedidos: 1, 2
```

Cada alta la confirmó la unidad de su pedido. La prueba de Scoped imprimió `pedido 1: unidad de trabajo n.º 3; pedido 2: n.º 4`. Los números dependen del orden en que corren las pruebas, porque el contador es uno solo para el proceso. Por eso las pruebas comparan, no fijan números.

**La falla provocada** (`SALIDA.md`, paso 4). Se cambia una línea de `Application/DependencyInjection.cs`:

```bash
sed -i 's/services.AddScoped<AltaDeTramoHandler>();/services.AddSingleton<AltaDeTramoHandler>();/' src/EJ-N1.14.Tramos.Application/DependencyInjection.cs
dotnet test EJ-N1.14-Ciclos-De-Vida.slnx
```

`dotnet test` sale con código 1: en `WebAPI`, 2 pruebas en rojo y 4 en verde. Las de Domain, Application e Infrastructure siguen en verde, porque ninguna mira el registro. La prueba decisiva, en Production, imprimió:

```text
RN99990040: lo confirmó la unidad de trabajo n.º 1
RN99990050: lo confirmó la unidad de trabajo n.º 1
unidades de los pedidos: 2, 3
```

y falló con `Values differ at index [0]`, `Expected: 2`, `But was:  1`. Las dos altas se guardaron, y nada falló a la vista. Pero las confirmó la unidad n.º 1, que no es la de ninguno de los dos pedidos (2 y 3). El handler Singleton se construyó una vez y se quedó con la unidad que recibió entonces: la dependencia cautiva, medida. Esa unidad n.º 1 sería la del ámbito raíz y viviría lo que vive la aplicación, pero la corrida no lo mide: SIN VERIFICAR. Lo que sí dice la fuente (*Dependency injection - .NET*, «Scope validation»): «If a scoped service is created in the root container, the service's lifetime is effectively promoted to singleton because it's only disposed by the root container when the app shuts down». Con el `DbContext` de EF Core en lugar de la unidad en memoria, el efecto es el que describen las dos fuentes: «incorrect state when processing subsequent requests» (*Service lifetimes*) y una «sesión con la base para siempre» (`ARQ`<!-- etapa 6: ARQ:L467 -->). Esta guía no lo corre con EF Core. El `DbContext` y su vida corta son de [T-N2.7.1](#t-n2-7-1)<!-- etapa 6 -->.

La otra prueba en rojo es `Capas_responde_las_cuatro_capas_que_alcanza_la_WebAPI`, que no fija el entorno. Ahí la API no arrancó: `WebApplicationBuilder.Build()` lanzó tres errores, uno dentro del otro (`SALIDA.md`, paso 4, abreviado con […]):

```text
System.AggregateException : Some services are not able to be constructed (Error while validating the service descriptor 'ServiceType: Tramos.Application.AltaDeTramo.AltaDeTramoHandler Lifetime: Singleton […]': Cannot consume scoped service […])
 ----> System.InvalidOperationException : Error while validating the service descriptor 'ServiceType: Tramos.Application.AltaDeTramo.AltaDeTramoHandler Lifetime: Singleton […]': Cannot consume scoped service […]
 ----> System.InvalidOperationException : Cannot consume scoped service 'Tramos.Infrastructure.EnMemoria.UnidadDeTrabajoEnMemoria' from singleton 'Tramos.Application.AltaDeTramo.AltaDeTramoHandler'.
```

Lo primero que se ve es la `AggregateException`, que sólo avisa que algunos servicios no se pudieron construir. La causa está en la última línea, la más adentro.

Dos lecturas de ese mensaje:
- Nombra a `UnidadDeTrabajoEnMemoria`, la clase concreta, y no a `IUnidadDeTrabajo`, la interfaz que pide el handler. Eso es lo observado. Por qué nombra a la unidad y no al repositorio, que también es Scoped y es el primer parámetro del handler, la corrida no lo muestra: SIN VERIFICAR.
- La corrida no imprime en qué entorno corrió esa prueba. Que sea Development, el que pone `WebApplicationFactory` cuando no se fija otro, queda SIN VERIFICAR.

Por qué la validación frena el arranque en un entorno y no en otro es de [T-N1.10.7](#t-n1-10-7), con EJ-N1.22. Acá alcanza con lo medido: el mismo registro equivocado frenó el arranque en una prueba y pasó en silencio en Production.

⚠ **Trampa:** que la aplicación arranque y las altas se guarden no prueba que los ciclos de vida estén bien. En Production el registro equivocado no avisa; sólo lo encontró una prueba que compara qué unidad confirmó cada alta.

**La corrección** (`SALIDA.md`, paso 5): se vuelve a `AddScoped<AltaDeTramoHandler>()` y `dotnet test` da las 36 pruebas en verde.

```bash
sed -i 's/services.AddSingleton<AltaDeTramoHandler>();/services.AddScoped<AltaDeTramoHandler>();/' src/EJ-N1.14.Tramos.Application/DependencyInjection.cs
dotnet test EJ-N1.14-Ciclos-De-Vida.slnx
```

#### 5. Preguntas guía

- ¿Qué pasa con el `DbContext` si el handler es Singleton? ¿Qué parte de la falla de EJ-N1.14 se repetiría?
  - *Pista:* la falla provocada de [T-N1.3.3, parte 4](#t-n1-3-3) y el dibujo de la parte 2.
- Para cada servicio de `AddInfrastructure`, ¿qué pasaría si cambiaras su ciclo de vida por cada uno de los otros dos? ¿Cuál de los cambios lo detecta una prueba de EJ-N1.14, y cuál no?
  - *Pista:* la tabla de «Qué vive cuánto» y las cuatro pruebas, en [T-N1.3.3, parte 4](#t-n1-3-3).
- Te pasan un registro con un servicio Singleton que recibe uno Transient. ¿Es una dependencia cautiva? ¿Qué tendrías que saber del Transient para decidir?
  - *Pista:* la segunda respuesta de [T-N1.3.3, parte 2](#t-n1-3-3) y la columna del porqué en la tabla de la parte 4.
- La aplicación arrancó y las altas se guardan. ¿Qué mirarías para saber si la unidad de trabajo es la de cada pedido?
  - *Pista:* la prueba decisiva y la «Trampa», en [T-N1.3.3, parte 4](#t-n1-3-3).
- ¿Cuándo no aplica? Cuando el servicio no guarda estado y no recibe nada con estado: ahí cualquier ciclo de vida da el mismo resultado, y Microsoft desaconseja el Singleton: «Avoid using singleton lifetime for services that have no state themself» (*Dependency injection guidelines*). En un programa que no atiende pedidos, como la consola de EJ-N1.2, no hay un ámbito natural y Scoped no tiene a qué atarse si nadie abre uno.
  - *Pista:* la tabla de [T-N1.3.3, parte 4](#t-n1-3-3) y la consola de EJ-N1.2 en [T-N1.10.3, parte 4](#t-n1-10-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Todo Singleton, que es más rápido» | Singleton sólo para lo que tiene que compartirse (el almacén), con su porqué y seguro para varios hilos |
| `AddSingleton<AltaDeTramoHandler>()` porque «el handler no tiene estado» | Scoped, porque recibe la unidad de trabajo, que es Scoped: no puede vivir más que ella |
| «Arranca y guarda, así que el registro está bien» | «Una prueba compara qué unidad confirmó cada alta, y está en verde» |
| El registro sin comentarios | Cada registro con una línea que dice por qué vive lo que vive |

**Antipatrones.**
- Elegir el ciclo de vida por rendimiento sin mirar qué recibe el servicio.
- Un Singleton que recibe un Scoped en el constructor.
- Implementar el patrón Singleton a mano, con una instancia estática, en lugar de registrarlo.
- Confiar en que el error aparece al arrancar en todos los entornos.
- Fijar en una prueba los números de las instancias en lugar de compararlos.

**Puntos clave.**
- Singleton: uno para toda la aplicación. Scoped: uno por pedido. Transient: uno cada vez.
- Un servicio no puede vivir más que lo que recibe: si recibe un Scoped, es Scoped o Transient.
- La dependencia cautiva compila, puede arrancar y puede guardar: se ve mirando quién confirmó.
- En Production el registro equivocado pasó en silencio en EJ-N1.14; una prueba de ciclos de vida lo encontró.

#### 7. Anexo

Plantilla comentada del registro con su ciclo de vida, el artefacto de esta sección. Se completa una fila por servicio del `Add…` de cada capa y, en el código, una línea de comentario por registro:

| Servicio (implementación → interfaz) | Ciclo de vida | Qué recibe, con su ciclo de vida | Por qué |
| --- | --- | --- | --- |
| `UnidadDeTrabajoEnMemoria` → `IUnidadDeTrabajo` | Scoped | `AlmacenDeTramos` (Singleton) | lo que prepara un pedido no lo confirma otro |
| … | … | … | … |

| Columna | Pregunta que la completa |
| --- | --- |
| Servicio | ¿Qué clase entrega el contenedor, y por qué interfaz se la piden? |
| Ciclo de vida | ¿Tiene que compartirse entre pedidos (Singleton), ser uno por pedido (Scoped) o puede ser nuevo cada vez (Transient)? |
| Qué recibe | ¿Qué pide en su constructor, y cuánto vive cada cosa? ¿Alguna vive menos que este servicio? Si sí, el ciclo de vida está mal |
| Por qué | ¿Qué se rompería con cada uno de los otros dos ciclos de vida? |

**Lista de verificación.**
- [ ] Cada registro tiene su ciclo de vida elegido y una línea que lo justifica.
- [ ] Ningún servicio recibe en su constructor otro que viva menos.
- [ ] Lo que es Singleton es seguro para varios hilos a la vez.
- [ ] Una prueba sobre el registro real compara qué instancia usa cada ámbito, con el entorno en Production.
- [ ] Al cambiar el caso de uso a Singleton, esa prueba se pone en rojo.

**Fuentes.**
- `ARQ` (L463 a L467).
- Microsoft Learn, *Service lifetimes (dependency injection)*, https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/service-lifetimes (actualizada el 2026-12-08; consultada el 2026-12-09).
- Microsoft Learn, *Dependency injection guidelines*, «Captive dependency» y «Recommendations» ([T-N1.3.1](#t-n1-3-1)).
- Microsoft Learn, *Dependency injection - .NET*, «Scope validation» ([T-N1.3.1](#t-n1-3-1)).
- nuget.org, `Microsoft.Extensions.DependencyInjection.Abstractions` 10.0.12 (consultada el 2026-12-09).
- `Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida/SALIDA.md`, pasos 3 a 5 (2026-12-09, SDK 10.0.403).
- `Ejemplos/01-Clean/EJ-N1.22-Errores-De-Arranque/SALIDA.md`, «Lo que sirve a quien escribe» (Development frente a Production).
