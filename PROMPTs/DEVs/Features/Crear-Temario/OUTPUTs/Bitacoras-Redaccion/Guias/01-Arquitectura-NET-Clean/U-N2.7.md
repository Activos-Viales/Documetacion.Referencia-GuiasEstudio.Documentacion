<a id="u-n2-7"></a>
## U-N2.7 EF Core: el `DbContext`, el seguimiento, las relaciones, la herencia y la consulta

Marca PPS: esencial (realiza [U-N2.1](#u-n2-1) y el patrón común de los elementos; T-N2.7.6: quien viene de procedimientos almacenados los sigue llamando, ahora desde el contexto) · opcional (TPT y TPC en detalle)

**Qué es.** En [U-N2.1](#u-n2-1) el tramo quedó mapeado a una tabla, pero todavía no se dijo quién recuerda lo que cambiaste ni cómo decide qué `INSERT`, `UPDATE` o `DELETE` mandar. Esta unidad abre ese mecanismo de EF Core: el objeto que lleva la cuenta, cuánto vive y cómo sigue cada cambio; después, cómo un bacheo sabe de qué tramo es, cómo se guardan varios tipos de elemento que comparten un patrón común y cómo se trae un tramo con sus bacheos; al final, el SQL que no escribe EF Core: consultas escritas a mano, funciones y procedimientos de la base, llamados desde el mismo contexto. Se lee partida: la apertura (dos temas) va dentro de U-N2.1, después de [T-N2.1.2](#t-n2-1-2) y antes de [T-N2.1.3](#t-n2-1-3), para que el contexto y el seguimiento estén definidos antes de confirmar y de leer sin seguimiento; el cierre (cuatro temas), después de [U-N2.2](#u-n2-2), cuando ya hay una base PostgreSQL.

**Para quién.** El practicante que da de alta y edita un bacheo sobre el tramo que dejó E1 (escenario E2), y el que tiene que decidir cómo se guardan los seis tipos de elemento del caso antes de escribirlos. Sirve igual con el desarrollo tradicional o con SDD (contexto C1): cambia cómo se pide la evidencia, no el código. Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Anotar, para el alta, la edición y la baja de un bacheo, el estado de cada entidad antes y después de cada `SaveChangesAsync` y el SQL que sale; mapear la relación tramo–bacheos con su regla de borrado; argumentar si el patrón común se guarda como jerarquía y con qué estrategia, y traer un tramo con sus bacheos sin pasar la entidad a la pantalla; mandar SQL propio sin que un dato de afuera entre como texto, llamar a un procedimiento dentro de la transacción del contexto y leer una función de la base. Se comprueba reproduciendo los pasos 3 y 4 de EJ-N2.14 y las variantes de T-N2.7.6 de EJ-N2.17 contra su `SALIDA.md`, con la pregunta de identificación de la unidad («dado un estado, decir qué SQL sale») y con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS: «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»<!-- etapa 6: PA:L239 -->.

**Qué hay que saber antes.**
- Apertura: [U-N1.10](#u-n1-10)<!-- etapa 6 --> (guía 1, núcleo de «El arranque de una aplicación .NET»): registrar un servicio en el contenedor; [T-N1.3.3](#t-n1-3-3)<!-- etapa 6 --> (guía 1, «Ciclos de vida»): Scoped y Singleton; [T-N2.1.1](#t-n2-1-1) (esta guía, «Mapeo desde afuera»): el contexto `TramosDbContext` y la configuración del tramo.
- Cierre: [U-N2.1](#u-n2-1) entera (con [T-N2.1.3](#t-n2-1-3) y [T-N2.1.5](#t-n2-1-5)) y [U-N2.2](#u-n2-2) (el proveedor de PostgreSQL).
- Para [T-N2.7.6](#t-n2-7-6): SQL de PostgreSQL al nivel de un `SELECT`, una función y un `CALL`, que se da por sabido. El procedimiento del ejemplo se recibe hecho: cómo se escribe está en [T-N2.9.3](#t-n2-9-3), opcional, que no hace falta leer antes.
- La herencia de clases de C#, que usa [T-N2.7.4](#t-n2-7-4): la enseña [T-N1.0.2](#t-n1-0-2)<!-- etapa 6 --> (`DomainException : Exception`), y [T-N2.1.1](#t-n2-1-1) la usa al heredar de `DbContext`. La clase abstracta (`abstract`), base de la jerarquía de T-N2.7.4, no la enseña ninguna sección anterior: se da por sabida.
- Los datos del caso (el tramo `RN99990020`, el bacheo del km 3,25, el catálogo de estado y los seis tipos de elemento) se dan hechos en `Caso-De-Estudio.md`.

**Temas.** Apertura: [T-N2.7.1 El `DbContext` y su vida](#t-n2-7-1) · [T-N2.7.2 Seguimiento de cambios](#t-n2-7-2). Cierre: [T-N2.7.3 Relaciones](#t-n2-7-3) · [T-N2.7.4 Herencia: TPH, TPT y TPC](#t-n2-7-4) · [T-N2.7.5 Consulta con relaciones y proyección](#t-n2-7-5) · [T-N2.7.6 SQL propio desde EF Core: consultas, funciones y procedimientos](#t-n2-7-6)

<a id="t-n2-7-1"></a>
### T-N2.7.1 El `DbContext` y su vida

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N2.14 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`); EJ-N1.3 (E, guía 1: ver [T-N1.10.3](#t-n1-10-3)<!-- etapa 6 -->) · Se reproduce después de [T-N2.2.1](#t-n2-2-1), que pone la base PostgreSQL

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir cuánto vive el objeto de EF Core que recuerda lo que cambiaste, quién lo crea y quién lo descarta, y por qué no hay uno solo para toda la aplicación.

**Qué se necesita.** El `TramosDbContext` de [T-N2.1.1](#t-n2-1-1); registrar un servicio ([U-N1.10](#u-n1-10)<!-- etapa 6 -->) y distinguir Scoped de Singleton ([T-N1.3.3](#t-n1-3-3)<!-- etapa 6 -->).

En [T-N2.1.1](#t-n2-1-1) escribiste una clase que hereda de `DbContext` y dice cómo se guardan la zona, la ruta y el tramo. Esa clase no es sólo configuración: cada instancia lleva la cuenta de lo que leyó y de lo que le pediste guardar. Por eso importa cuánto vive. Si vive poco (un pedido), lo que recuerda es lo de ese pedido; si vive para siempre, mezcla lo de todos. Esta sección define el contexto, muestra la línea que lo registra en el laboratorio y la falla que aparece cuando un servicio que vive para siempre lo pide. El contexto que sale de aquí es el que sigue los cambios en [T-N2.7.2](#t-n2-7-2).

#### 2. Definición

**¿Qué objeto de EF Core entrega las entidades que lee de la base, recuerda qué les pasó y, cuando se lo pedís, manda los cambios?**

**Respuesta: el contexto, una instancia de una clase que hereda de `DbContext` (en el caso, `TramosDbContext`).**

Resuelve tener un solo lugar que sepa qué hay que escribir: «Each DbContext instance tracks changes made to entities. These tracked entities in turn drive the changes to the database when SaveChanges is called» ([Microsoft Learn, *Change Tracking*](https://learn.microsoft.com/en-us/ef/core/change-tracking/)). **Qué no es:** una conexión abierta. En EJ-N2.14, dos pruebas arman el contexto con `UseNpgsql()` sin cadena de conexión, así que no hay adónde conectarse, y pasan en el paso 3 (`SALIDA.md`, paso 3: 14 en verde en Infrastructure). Tampoco es el repositorio: el repositorio ([T-N2.1.2](#t-n2-1-2)) es el adaptador que el dominio conoce; el contexto es lo que el adaptador usa por dentro, y el dominio no lo ve.

**¿Cuánto tiene que vivir ese objeto, y quién decide cuándo nace y cuándo se descarta?**

**Respuesta: lo que dura una unidad de trabajo corta; en una API, un pedido, y lo decide el contenedor de servicios, que lo registra Scoped con `AddDbContext`.**

Microsoft lo dice así: «DbContext is designed to represent a short-lived unit-of-work», y la vida que propone es: crear el contexto, seguir algunas entidades, cambiarlas, llamar a `SaveChanges` y descartarlo (*dispose*, liberar el objeto y lo que tiene tomado); «disposing the DbContext is *the normal way* to stop tracking entities» (*Change Tracking*). Scoped quiere decir una instancia por ámbito, y en ASP.NET Core cada pedido HTTP es un ámbito ([T-N1.3.3](#t-n1-3-3)<!-- etapa 6 -->). **Qué no es:** un objeto para toda la aplicación. Un servicio Singleton que recibe el contexto en su constructor lo retendría para siempre: es la dependencia cautiva de [T-N1.3.3](#t-n1-3-3)<!-- etapa 6 -->. Con la validación del contenedor encendida, armarlo falla: en EJ-N2.14 la prueba comprueba que el mensaje dice `Cannot consume scoped service 'Tramos.Infrastructure.Persistence.TramosDbContext'`, y pasa. Que `AddDbContext` registra el contexto como Scoped sale de esa misma prueba: si lo registrara Singleton, no habría nada que rechazar.

```mermaid
flowchart LR
  P1["Pedido 1"] --> A1["Ámbito 1"] --> C1["TramosDbContext (a)"]
  P2["Pedido 2"] --> A2["Ámbito 2"] --> C2["TramosDbContext (b)"]
  S["Servicio Singleton"] -. "no lo puede recibir" .-> C1
```

Cada pedido tiene su contexto, y los dos no comparten lo que recuerdan. El artefacto que deja esta sección, un contexto por pedido, es el que la pregunta siguiente pone a trabajar: ¿cómo sabe ese contexto qué `UPDATE` escribir si sólo cambiaste una propiedad? ([T-N2.7.2](#t-n2-7-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo usa el contexto del pedido: el repositorio agrega el tramo y la unidad de trabajo lo confirma con el mismo contexto ([T-N2.1.3](#t-n2-1-3)) | C4: no cambia; la superficie es una propiedad más |
| E2 | El alta del bacheo lee el tramo y agrega el bacheo en el mismo contexto: si fueran dos contextos, el segundo no sabría nada del primero | C1: ver el párrafo de abajo |
| E3 | No aplica: QGIS escribe directo en la base ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->), sin ningún contexto de EF Core | — |
| E4, E6, E7 | No aplica: levantar el sistema en otra computadora, revisar en oficina o descender del problema a las tareas no deciden cuánto vive el contexto | — |
| E5 | No aplica: fuera del compromiso; el cliente sin conexión no usa el contexto del servidor | C2: cliente MAUI |

En C1, con el desarrollo tradicional (B) el practicante escribe el registro y lo prueba como en EJ-N2.14; con SDD (C), «un contexto por pedido, nunca dentro de un Singleton» entra en la especificación como restricción y la tarea pide la prueba de validación como evidencia (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.14 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`).** Lo usan también [T-N2.7.2](#t-n2-7-2), [T-N2.7.3](#t-n2-7-3) y [T-N2.7.5](#t-n2-7-5).
- **Demuestra** el alta, la edición y la baja de un bacheo sobre un tramo contra PostgreSQL, con el estado de cada entidad antes y después de cada `SaveChangesAsync` y el SQL que EF Core manda; la relación tramo–bacheos; una consulta con `Include` y otra proyectada, y cuatro fallas provocadas. Aquí se usan las dos pruebas de la vida del contexto.
- **Precondiciones.** El SDK de `global.json` (10.0.403), o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; los paquetes de `Directory.Packages.props` de la raíz del repositorio (EF Core 10.0.12; en las pruebas de Infrastructure, además, `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3). Para las pruebas con base, un PostgreSQL (la corrida usó `postgis/postgis:18-3.7`) y su conexión en la variable `ConnectionStrings__TramosPruebas`, que es sólo de las pruebas. **Esas pruebas borran y vuelven a crear la base que nombra la variable.** Sin la variable, quedan ignoradas.
- **De dónde viene.** Es la cadena de código del tramo en este paso: una copia de la primera parte de EJ-N2.7 (zona, ruta y tramo modelados y configurados desde el diccionario, sin proveedor), a la que se suman el bacheo, su configuración y las pruebas. No trae la segunda parte de EJ-N2.7 ([U-N2.3](#u-n2-3)): Infrastructure sigue sin proveedor, no hay migración y cada prueba crea la base con `EnsureCreated`. El paso siguiente de la cadena, EJ-N3.3, une esta carpeta con la segunda parte de EJ-N2.7 y suma la migración de los bacheos.
- **Resultado esperado.** Sin base, 66 pruebas en verde (42 en Domain, 8 en Application, 14 en Infrastructure y 2 en WebAPI); con base, 74. Sin la variable, las 8 con base quedan `Skipped`, no fallan.
- **Dónde.** `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` del repositorio de guías (`README.md` y `SALIDA.md`), revisión `883da15`; corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7`, digest `sha256:d15ce495…3f21269`.

Cómo se corre, desde la carpeta del ejemplo (cómo levantar la base y el SDK en contenedores está en su `SALIDA.md`):

```bash
dotnet test EJ-N2.14-Seguimiento-Y-Relaciones.slnx --filter "Category!=Base"   # sin base

export ConnectionStrings__TramosPruebas="Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias"
dotnet test tests/EJ-N2.14.Tramos.Infrastructure.Tests/EJ-N2.14.Tramos.Infrastructure.Tests.csproj \
  --filter "Category=Base" --logger "console;verbosity=detailed"            # con base, con la salida de cada prueba
```

La clave `guias` es la de la base de prueba del ejemplo, sin datos reales; una clave de verdad no se escribe en una orden ([T-N6.1.3](#t-n6-1-3)<!-- etapa 6 -->).

Las dos pruebas de la vida del contexto, completas (`tests/EJ-N2.14.Tramos.Infrastructure.Tests/Seguimiento/VidaDelContextoTests.cs`):

```csharp
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Infrastructure.Persistence;

namespace Tramos.Infrastructure.Tests.Seguimiento;

/// <summary>
/// Cuánto vive el contexto: uno por ámbito (un pedido, en la WebAPI), y nunca dentro de un Singleton.
/// No piden base: el contenedor de servicios valida los tiempos de vida al armarse, sin abrir ninguna conexión.
/// </summary>
public class VidaDelContextoTests
{
    private static readonly ServiceProviderOptions ConValidacion = new() { ValidateScopes = true, ValidateOnBuild = true };

    [Test]
    public void Falla_el_contexto_dentro_de_un_Singleton_no_pasa_la_validacion()
    {
        var servicios = new ServiceCollection();
        servicios.AddDbContext<TramosDbContext>(o => o.UseNpgsql());
        servicios.AddSingleton<RegistroDeBacheos>();

        var ex = Assert.Throws<AggregateException>(() => servicios.BuildServiceProvider(ConValidacion));
        TestContext.Out.WriteLine($"{ex!.GetType().Name}: {ex.Message}");

        Assert.That(ex.Message, Does.Contain("Cannot consume scoped service 'Tramos.Infrastructure.Persistence.TramosDbContext'"));
    }

    [Test]
    public void Con_AddScoped_cada_ambito_tiene_su_propio_contexto()
    {
        var servicios = new ServiceCollection();
        servicios.AddDbContext<TramosDbContext>(o => o.UseNpgsql());
        servicios.AddScoped<RegistroDeBacheos>();
        using var proveedor = servicios.BuildServiceProvider(ConValidacion);

        using var pedido1 = proveedor.CreateScope();
        using var pedido2 = proveedor.CreateScope();
        var a = pedido1.ServiceProvider.GetRequiredService<RegistroDeBacheos>().Contexto;
        var a2 = pedido1.ServiceProvider.GetRequiredService<TramosDbContext>();
        var b = pedido2.ServiceProvider.GetRequiredService<RegistroDeBacheos>().Contexto;
        TestContext.Out.WriteLine($"mismo ámbito, el mismo contexto: {ReferenceEquals(a, a2)}; otro ámbito, otro contexto: {!ReferenceEquals(a, b)}");

        Assert.That(a, Is.SameAs(a2));
        Assert.That(a, Is.Not.SameAs(b));
    }

    /// <summary>Un servicio que guarda el contexto que recibe.</summary>
    public class RegistroDeBacheos(TramosDbContext contexto)
    {
        public TramosDbContext Contexto => contexto;
    }
}
```

`ConValidacion` enciende las dos validaciones de tiempos de vida del contenedor, `ValidateScopes` y `ValidateOnBuild`; según el comentario de la prueba, el contenedor revisa así los registros al armarse, sin abrir ninguna conexión. Resultado registrado: el paso 3 de `SALIDA.md` termina con `Passed!  - Failed:     0, Passed:    14, Skipped:     0, Total:    14` en Infrastructure, y estas dos están entre las 14. El paso 3 corre sin salida detallada: el mensaje completo de la excepción no está capturado, y lo único comprobado es que contiene el texto de la aserción.

En las pruebas con base, cada paso usa un contexto nuevo, y el proveedor se elige al armar las opciones, no en el contexto:

```csharp
private TramosDbContext Nuevo() =>
    new(new DbContextOptionsBuilder<TramosDbContext>()
        .UseNpgsql(_conexion)
        .LogTo(_sql.Filtro, _sql.Registrar)
        .Options);
```

Y cada prueba lo descarta al terminar con `await using var db = Nuevo();`: ésa es la vida de cinco pasos que propone Microsoft, escrita a mano porque en una prueba no hay contenedor ni pedido.

**EJ-N1.3 (E).** En el laboratorio de la guía de arquitectura, el contexto se registra en una línea: `services.AddDbContext<AppDbContext>(options => options.UseSqlite(connectionString));` (`MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs:L13`, en Lab-Documentos, repositorio público, revisión `19fa5b9`; el archivo cambió por última vez en el commit `203ebd7`). Usa SQLite; el caso usa PostgreSQL, y en él la misma línea pasa a `UseNpgsql` con la segunda parte de EJ-N2.7 (`src/EJ-N2.7.Tramos.Infrastructure/DependencyInjection.cs:L22`, [U-N2.3](#u-n2-3)). La línea de registro y su lugar en `Program.cs` se enseñan en [T-N1.10.3](#t-n1-10-3)<!-- etapa 6 -->; aquí sólo importa qué registra: un contexto por ámbito.

#### 5. Preguntas guía

- En tu alta de bacheo, ¿en qué línea nace el contexto y en cuál se descarta? Si la respuesta es «nunca», ¿quién lo descarta por vos?
  - *Pista:* el segundo concepto de [T-N2.7.1, parte 2](#t-n2-7-1) y, en la parte 4, el `await using var db = Nuevo();` de las pruebas con base.
- Te pasan un servicio registrado con `AddSingleton` que recibe `TramosDbContext` en su constructor: ¿qué pasa al armar el contenedor con validación, y qué cambiás: el servicio o el contexto?
  - *Pista:* las dos pruebas de la vida del contexto (`ConValidacion`), en [T-N2.7.1, parte 4](#t-n2-7-1), con las órdenes para correrlas.
- Un repositorio crea su propio contexto con `new` en cada método. ¿Qué pasa cuando el caso de uso llama a la unidad de trabajo para confirmar, si la unidad de trabajo tiene otro contexto?
  - *Pista:* la cita del primer concepto de [T-N2.7.1, parte 2](#t-n2-7-1) y el párrafo que sigue a `UnidadDeTrabajo`, en [T-N2.1.3, parte 4](#t-n2-1-3).
- ¿Cuándo no aplica? Cuando la escritura no pasa por EF Core: QGIS contra la base, o el DAO de [U-N2.9](#u-n2-9), que maneja su propia conexión. Y, fuera de una API, en una consola o en una prueba no hay pedido: la vida del contexto la marca tu propio `using`.
  - *Pista:* el `await using` de las pruebas con base, en [T-N2.7.1, parte 4](#t-n2-7-1), y el DAO de [U-N2.9](#u-n2-9).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un contexto en un campo `static` «para no crearlo cada vez» | Un contexto por pedido, que recibe quien lo necesita por constructor |
| Un servicio Singleton que recibe el contexto, y el contenedor sin validación | El servicio que usa el contexto, registrado Scoped; `ValidateOnBuild` encendido en desarrollo |
| «El contexto es la conexión: la cierro al terminar» | «El contexto lleva la cuenta de los cambios; al descartarlo, deja de seguir entidades» |

**Antipatrones.** Compartir un contexto entre pedidos (mezcla lo que cada uno cambió); crear un contexto por método del repositorio (la confirmación de [T-N2.1.3](#t-n2-1-3) no ve lo que preparó otro contexto); apagar la validación del contenedor para que la falla «desaparezca».

**Puntos clave.**
- El contexto es una unidad de trabajo corta: nace, sigue, guarda y se descarta.
- En una API, un contexto por pedido: `AddDbContext` lo registra Scoped.
- Dentro de un Singleton es una dependencia cautiva, y la validación del contenedor lo rechaza.
- El proveedor (SQLite, PostgreSQL) se elige al armar las opciones, no en la clase del contexto.

#### 7. Anexo

Plantilla comentada del registro, en Infrastructure:

```csharp
// ¿Qué contexto se registra? El de esta capa, que conoce la configuración de las entidades.
// ¿Con qué proveedor y qué conexión? Los elige quien arranca la aplicación, no el contexto.
// ¿Cuánto vive? Scoped, uno por pedido: lo pone AddDbContext; no se cambia a Singleton.
services.AddDbContext<TramosDbContext>(opciones => opciones.UseNpgsql(cadenaDeConexion));

// ¿Quién lo usa? Sólo servicios Scoped (o Transient) de esta capa: repositorios y unidad de trabajo.
services.AddScoped<ITramoRepository, TramoRepository>();
services.AddScoped<IUnidadDeTrabajo, UnidadDeTrabajo>();
```

| Campo | Pregunta que lo completa |
| --- | --- |
| El tipo del contexto | ¿Qué clase hereda de `DbContext` y aplica la configuración de esta capa? |
| El proveedor | ¿Contra qué motor corre, y dónde se elige? |
| La cadena de conexión | ¿De dónde sale (configuración o variable de entorno), y qué pasa si falta? |
| Quién lo recibe | ¿Cada servicio que lo pide vive igual o menos que él? |

**Lista de verificación.**
- [ ] El contexto se registra una sola vez, con `AddDbContext`.
- [ ] Ningún servicio Singleton lo recibe por constructor.
- [ ] El contenedor se arma con `ValidateOnBuild` en desarrollo, o una prueba como la de EJ-N2.14 lo comprueba.
- [ ] Fuera del contenedor (pruebas, consola), cada `new` del contexto tiene su `using`.

**Fuentes.**
- Microsoft Learn, [*Change Tracking - EF Core*](https://learn.microsoft.com/en-us/ef/core/change-tracking/), consultada el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs`.
- Repositorio de guías, revisión `883da15`: `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (`SALIDA.md`, 2026-12-09); revisión `aa7a889`: `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`.

<a id="t-n2-7-2"></a>
### T-N2.7.2 Seguimiento de cambios

Marca PPS: esencial · Escenarios: E2, E1 · Ejemplos: EJ-N2.14 (AC, con `SALIDA.md`; ver [T-N2.7.1](#t-n2-7-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A anotar el estado de cada entidad antes y después de guardar, y a decir, con ese estado, qué SQL va a salir.

**Qué se necesita.** El contexto de [T-N2.7.1](#t-n2-7-1) y la clase `Bacheo`, que se escribe aquí.

Seguir (en inglés, *tracking*) es que el contexto registre qué entidades le entregó la base o le diste vos, y qué les pasó desde entonces. Con eso, al guardar, el contexto sabe a cuáles insertar, a cuáles actualizar y a cuáles borrar, y de cada una qué columnas tocar. Esta sección define el seguimiento y los cinco estados de una entidad, y los muestra en el alta, la edición y la baja de un bacheo, medidos contra PostgreSQL. La tabla de estados que sale de aquí es la evidencia que pide la metodología de la unidad, y la que usan la confirmación ([T-N2.1.3](#t-n2-1-3)) y la lectura sin seguimiento ([T-N2.1.5](#t-n2-1-5)), que vienen después.

#### 2. Definición

**¿Cómo sabe EF qué `UPDATE` escribir si sólo cambié una propiedad del tramo?**

**Respuesta: por el seguimiento de cambios: el contexto guarda el valor original de cada propiedad de lo que sigue y, al guardar, manda sólo lo que cambió.**

«EF Core tracks changes at the property level. For example, if only a single property value is modified, then a database update will change only that value» (*Change Tracking*). En EJ-N2.14 el área de un bacheo se cambió dos veces antes de guardar, y salió un solo `UPDATE "Bacheos" SET "AreaM2" = @p0`, con el último valor. **Qué no es:** la confirmación. Seguir es llevar la cuenta; confirmar es mandarla a la base con `SaveChangesAsync`, y eso, junto con la unidad de trabajo, es de [T-N2.1.3](#t-n2-1-3). Tampoco es la consulta sin seguimiento ([T-N2.1.5](#t-n2-1-5)): ésa lee sin llevar la cuenta, a propósito.

**¿Qué marca lleva cada objeto para que, al guardar, el contexto sepa si insertarlo, actualizarlo, borrarlo o dejarlo como está?**

**Respuesta: su estado de entidad (`EntityState`), uno de cinco: Detached, Added, Unchanged, Modified o Deleted.**

| Estado | Qué dice Microsoft (*Change Tracking*) | Al guardar |
| --- | --- | --- |
| `Detached` | «not being tracked by the DbContext» | nada |
| `Added` | «new and have not yet been inserted into the database» | `INSERT` |
| `Unchanged` | «have *not* been changed since they were queried from the database. All entities returned from queries are initially in this state» | nada |
| `Modified` | «have been changed since they were queried from the database» | `UPDATE` |
| `Deleted` | «exist in the database, but are marked to be deleted when SaveChanges is called» | `DELETE` |

Una entidad entra al seguimiento cuando la devuelve una consulta, cuando se la entregás al contexto con `Add`, `Attach` o `Update`, o cuando el contexto la «detecta» nueva y conectada a una entidad que ya sigue (*Change Tracking*, «How to track entities»). **Qué no es:** un dato de la entidad ni de la base. El estado vive en el contexto, y otro contexto puede tener la misma fila en otro estado. Y no hay que confundirlo con el `Estado` del bacheo (`Detectado`, `Reparado`), que es un dato del negocio que sale del catálogo del caso: marcar un bacheo reparado cambia su `Estado` y deja la entidad en `Modified`.

```mermaid
stateDiagram-v2
  [*] --> Detached: Bacheo.Crear
  Detached --> Added: Add
  Added --> Unchanged: SaveChangesAsync, INSERT
  Unchanged --> Modified: CorregirArea o MarcarReparado
  Modified --> Unchanged: SaveChangesAsync, UPDATE (no impreso)
  Unchanged --> Deleted: Remove
  Deleted --> Detached: SaveChangesAsync, DELETE
```

Es el recorrido medido en EJ-N2.14, salvo la vuelta de `Modified` a `Unchanged`: esa flecha es la regla de Microsoft para `Modified` y su `UPDATE`, y el estado posterior no se imprimió (SIN VERIFICAR, ver la tabla de la parte 4). El artefacto que deja esta sección es la tabla de estados del bacheo; la pregunta siguiente ya no es qué le pasó al bacheo sino cómo sabe de qué tramo es ([T-N2.7.3](#t-n2-7-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Corregir un tramo leído es cambiar propiedades de una entidad seguida: sale un `UPDATE` sólo de lo que cambió (regla de Microsoft; en el caso se midió con el bacheo, no con el tramo) | C4: cambiar la superficie es cambiar una propiedad; que salga un `UPDATE` sólo de `"Superficie"`: SIN VERIFICAR, no se corrió |
| E2 | El alta, la edición y la baja de un bacheo, con el estado de cada entidad y su SQL, medidos | C1: ver el párrafo de abajo |
| E3 | No aplica: lo que QGIS escribe no pasa por ningún contexto, y ningún estado lo registra | — |
| E4, E6, E7 | No aplica: no hay entidades en juego | — |
| E5 | No aplica: fuera del compromiso; el cliente sin conexión guarda en el teléfono, en otra base ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->), y no pasa por el contexto del servidor | — |

En C1, con B el practicante anota el estado de cada entidad antes de cada `SaveChangesAsync` y lo compara con el SQL de EJ-N2.14; con C, la tarea pide esa tabla como evidencia (la metodología de esta unidad). La plantilla de la tabla está en la parte 7.

#### 4. Ejemplos concretos

**EJ-N2.14 (ver [T-N2.7.1](#t-n2-7-1)).** Aquí se usan las pruebas de alta, edición y baja y la falla del `Add` olvidado.

La clase que el practicante escribe a mano, en Domain (`src/EJ-N2.14.Tramos.Domain/Bacheo.cs`):

```csharp
namespace Tramos.Domain;

/// <summary>
/// Un bacheo (un daño del pavimento registrado en el inventario) en un punto de un tramo.
/// Es el primero de los elementos que «cuelgan del tramo». Diccionario de datos v1 del caso, fila «Bacheo»:
/// progresiva dentro del tramo, área mayor que cero, y nace detectado.
/// </summary>
public class Bacheo
{
    public Guid Id { get; private set; }

    /// <summary>El tramo al que pertenece: el dato que guarda la base (clave foránea).</summary>
    public Guid TramoId { get; private set; }

    /// <summary>
    /// El mismo tramo, como objeto (navegación). Puede estar en null aunque TramoId tenga valor:
    /// EF Core no lo trae si la consulta no lo pide.
    /// </summary>
    public Tramo? Tramo { get; private set; }

    /// <summary>Dónde está, en kilómetros desde el inicio de la ruta.</summary>
    public decimal ProgresivaKm { get; private set; }

    /// <summary>Superficie del daño, en metros cuadrados.</summary>
    public decimal AreaM2 { get; private set; }

    public EstadoDeBacheo Estado { get; private set; }

    // Constructor privado: un bacheo se crea con Crear, que hace cumplir las reglas.
    private Bacheo() { }

    public static Bacheo Crear(Tramo tramo, decimal progresivaKm, decimal areaM2)
    {
        ArgumentNullException.ThrowIfNull(tramo);
        if (progresivaKm < tramo.ProgresivaOrigenKm || progresivaKm > tramo.ProgresivaDestinoKm)
            throw new DomainException(
                $"El bacheo tiene que estar dentro del tramo: entre {tramo.ProgresivaOrigenKm} y {tramo.ProgresivaDestinoKm} km.");
        ValidarArea(areaM2);

        return new Bacheo
        {
            Id = Guid.NewGuid(),
            TramoId = tramo.Id,
            Tramo = tramo,
            ProgresivaKm = progresivaKm,
            AreaM2 = areaM2,
            Estado = EstadoDeBacheo.Detectado,
        };
    }

    public void CorregirArea(decimal areaM2)
    {
        ValidarArea(areaM2);
        AreaM2 = areaM2;
    }

    public void MarcarReparado()
    {
        if (Estado == EstadoDeBacheo.Reparado)
            throw new DomainException("El bacheo ya está reparado.");
        Estado = EstadoDeBacheo.Reparado;
    }

    private static void ValidarArea(decimal areaM2)
    {
        if (areaM2 <= 0)
            throw new DomainException("El área del bacheo tiene que ser mayor que cero.");
    }
}
```

Y su catálogo de estado (`src/EJ-N2.14.Tramos.Domain/EstadoDeBacheo.cs`), con los valores ILUSTRATIVOS del catálogo del caso:

```csharp
namespace Tramos.Domain;

/// <summary>
/// El estado de un bacheo: el catálogo de estado del caso de estudio. Valores ILUSTRATIVOS: el organismo
/// todavía no dio los suyos.
/// </summary>
public enum EstadoDeBacheo
{
    // Empieza en 1, como Superficie: el 0 quiere decir «nadie lo eligió».
    Detectado = 1,
    Reparado = 2,
}
```

Las reglas de `Crear`, `CorregirArea` y `MarcarReparado` son del dominio ([T-N1.4.1](#t-n1-4-1)<!-- etapa 6 -->) y no saben nada de EF Core: el seguimiento las observa desde afuera.

**El alta.** Extracto de `tests/EJ-N2.14.Tramos.Infrastructure.Tests/Seguimiento/SeguimientoConBaseTests.cs` (el archivo completo, con la preparación de la base y la impresión de los estados, está en la carpeta del ejemplo):

```csharp
await using var db = Nuevo();
var tramo = await db.Tramos.SingleAsync(t => t.Id == _tramoId);
Estados(db, "después de leer el tramo");

var bacheo = Bacheo.Crear(tramo, 3.25m, 1.80m);
Linea($"El bacheo recién creado, antes de Add: {db.Entry(bacheo).State}");

db.Bacheos.Add(bacheo);
Estados(db, "después de Add y antes de SaveChangesAsync");

var filas = await db.SaveChangesAsync();
Linea($"SaveChangesAsync devolvió {filas}");
Estados(db, "después de SaveChangesAsync");
```

`db.Entry(bacheo).State` pregunta el estado de una entidad; `Estados(…)` recorre `db.ChangeTracker.Entries()`, lo que el contexto sigue. Salida registrada (paso 4 de `SALIDA.md`):

```text
SQL> SELECT t."Id", t."Codigo", t."ProgresivaDestinoKm", t."ProgresivaOrigenKm", t."RutaCodigo", t."Superficie"
     FROM "Tramos" AS t
     WHERE t."Id" = @_tramoId
     LIMIT 2
     @_tramoId = 93470201-052b-4cd6-be82-539c897a8585
-- Estados después de leer el tramo:
   tramo RN99990020       Unchanged
   El bacheo recién creado, antes de Add: Detached
-- Estados después de Add y antes de SaveChangesAsync:
   bacheo en km 3.25      Added
   tramo RN99990020       Unchanged
SQL> INSERT INTO "Bacheos" ("Id", "AreaM2", "Estado", "ProgresivaKm", "TramoId")
     VALUES (@p0, @p1, @p2, @p3, @p4);
     @p0 = 4939aa0c-dd46-47dc-a673-076a06260385
     @p1 = 1.80
     @p2 = 1
     @p3 = 3.25
     @p4 = 93470201-052b-4cd6-be82-539c897a8585
   SaveChangesAsync devolvió 1
-- Estados después de SaveChangesAsync:
   tramo RN99990020       Unchanged
   bacheo en km 3.25      Unchanged
```

El estado `Detectado` viaja como `@p2 = 1`, su código del catálogo. Los identificadores cambian en cada corrida.

**La edición: dos cambios de la misma propiedad.** La prueba lee el bacheo con su tramo, corrige el área a 2,10 y después a 2,40, imprime `ChangeTracker.DebugView.LongView` (la vista del contexto que muestra, por entidad, el valor original y el actual de cada propiedad) y guarda:

```text
-- Estados después de cambiar el área dos veces:
   bacheo en km 3.250     Modified  (propiedades modificadas: AreaM2)
   tramo RN99990020       Unchanged
   ChangeTracker.DebugView.LongView (valor original y actual de cada propiedad):
   Bacheo {Id: 686be314-b203-4a7d-92f4-bc4df60bf21c} Modified
    Id: '686be314-b203-4a7d-92f4-bc4df60bf21c' PK
    AreaM2: 2.40 Modified Originally 1.80
    Estado: 'Detectado'
    ProgresivaKm: 3.250
    TramoId: '0fd81824-720b-4eda-9d13-5801138e4ded' FK
  Tramo: {Id: 0fd81824-720b-4eda-9d13-5801138e4ded}
Tramo {Id: 0fd81824-720b-4eda-9d13-5801138e4ded} Unchanged
    Id: '0fd81824-720b-4eda-9d13-5801138e4ded' PK
    Codigo: 'RN99990020'
    ProgresivaDestinoKm: 12.500
    ProgresivaOrigenKm: 0.000
    RutaCodigo: 'RN9999' FK
    Superficie: 'Pavimentada'

SQL> UPDATE "Bacheos" SET "AreaM2" = @p0
     WHERE "Id" = @p1;
     @p1 = 686be314-b203-4a7d-92f4-bc4df60bf21c
     @p0 = 2.40
   SaveChangesAsync devolvió 1
   El mismo bacheo pasa a reparado (mismo contexto):
-- Estados después de MarcarReparado:
   bacheo en km 3.250     Modified  (propiedades modificadas: Estado)
   tramo RN99990020       Unchanged
SQL> UPDATE "Bacheos" SET "Estado" = @p0
     WHERE "Id" = @p1;
     @p1 = 686be314-b203-4a7d-92f4-bc4df60bf21c
     @p0 = 2
   SaveChangesAsync devolvió 1
   Leído con un contexto nuevo: área 2.40 m², Reparado
```

Responde las dos preguntas guía de la unidad: si cambiás dos veces la misma propiedad, sale un solo `UPDATE` con el último valor (`AreaM2: 2.40 Modified Originally 1.80`: el 2,10 intermedio no quedó en ningún lado); y si sólo cambió el bacheo, el tramo sigue `Unchanged` y no sale SQL para él. Un detalle que se ve: el bacheo recién creado dice «km 3.25», y el leído de la base, «km 3.250», porque la columna tiene precisión 9,3 y el valor vuelve con tres decimales.

**La baja:**

```text
-- Estados después de Remove:
   bacheo en km 3.250     Deleted
SQL> DELETE FROM "Bacheos"
     WHERE "Id" = @p0;
     @p0 = 032bcdd7-aa64-42b4-b8d0-4bee35145fb7
   SaveChangesAsync devolvió 1
-- Estados después de SaveChangesAsync:
   (el contexto no sigue ninguna entidad)
   El bacheo borrado, ahora: Detached
```

**La falla provocada: el `Add` olvidado.** La prueba crea el bacheo con `Bacheo.Crear(tramo, 7.00m, 0.50m)` sobre un tramo que el contexto sigue, no llama a `Add` y guarda:

```text
   SaveChangesAsync devolvió 0; el bacheo nuevo está Detached
SQL> SELECT count(*)::int
     FROM "Bacheos" AS b
     WHERE b."TramoId" = @_tramoId
     @_tramoId = c38c1c9b-ecc2-4133-ab40-1f1b394869a5
   Bacheos del tramo en la base: 0
```

Sin error y sin ningún comando: `SaveChangesAsync` devolvió 0. Que el bacheo apunte a un tramo seguido no alcanza, porque el tramo no tiene una lista de bacheos por la que el contexto pueda «detectarlo» (la relación, en [T-N2.7.3](#t-n2-7-3)). La pista es el 0.

**Resumen medido, la tabla de la metodología:**

| Paso | Entidad | Antes de `SaveChangesAsync` | SQL registrado | Después |
| --- | --- | --- | --- | --- |
| Alta | bacheo | `Added` | `INSERT INTO "Bacheos"` (devolvió 1) | `Unchanged` |
| Alta | tramo | `Unchanged` | ninguno | `Unchanged` |
| Edición (área dos veces) | bacheo | `Modified` (`AreaM2`) | un `UPDATE` de `"AreaM2"`, con 2.40 | `Unchanged` (no se imprimió: SIN VERIFICAR) |
| Reparado | bacheo | `Modified` (`Estado`) | un `UPDATE` de `"Estado"`, con 2 | — |
| Baja | bacheo | `Deleted` | `DELETE FROM "Bacheos"` (devolvió 1) | `Detached` |
| `Add` olvidado | bacheo | `Detached` | ninguno (devolvió 0) | `Detached` |

Dónde: `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/SALIDA.md`, paso 4, revisión `883da15`. El SQL lo anota un registrador de la prueba enganchado con `LogTo` al armar las opciones (`Seguimiento/RegistroDeSql.cs`); cómo se registra el SQL en una aplicación es de [T-N2.8.3](#t-n2-8-3).

#### 5. Preguntas guía

- Para tu alta de bacheo, ¿qué estado tiene cada entidad antes de `SaveChangesAsync`, y qué comando esperás por cada una? Escribilo antes de correr y comparalo con el registro.
  - *Pista:* la tabla de estados de [T-N2.7.2, parte 2](#t-n2-7-2), «El alta» en la parte 4 y la plantilla de la parte 7; las órdenes, en [T-N2.7.1, parte 4](#t-n2-7-1).
- ¿Qué estado tiene el tramo si sólo cambié uno de sus bacheos? ¿Y qué SQL sale para él?
  - *Pista:* la salida de «La edición: dos cambios de la misma propiedad», en [T-N2.7.2, parte 4](#t-n2-7-2): mirá la línea del tramo.
- ¿Qué SQL sale si cambio dos veces la misma propiedad antes de guardar?
  - *Pista:* el primer concepto de [T-N2.7.2, parte 2](#t-n2-7-2) y «La edición: dos cambios de la misma propiedad», en la parte 4.
- `SaveChangesAsync` devolvió 0 y no hubo error: ¿qué tres cosas revisás?
  - *Pista:* la tabla de estados de [T-N2.7.2, parte 2](#t-n2-7-2) y «La falla provocada: el `Add` olvidado», en la parte 4; otras dos causas, en la falla provocada de [T-N2.1.5, parte 4](#t-n2-1-5) y en la cita del primer concepto de [T-N2.7.1, parte 2](#t-n2-7-1).
- ¿Cuándo no aplica? Cuando sólo se lee para mostrar: el seguimiento es trabajo de más, y la lectura va sin seguimiento ([T-N2.1.5](#t-n2-1-5)) o proyectada ([T-N2.7.5](#t-n2-7-5)). Y cuando escribe otro, como QGIS, que no pasa por el contexto.
  - *Pista:* [T-N2.1.5, parte 2](#t-n2-1-5) y el segundo concepto de [T-N2.7.5, parte 2](#t-n2-7-5).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Guardé y no pasó nada: EF anda mal» | «`SaveChangesAsync` devolvió 0 y el bacheo está `Detached`: faltó el `Add`» |
| «Cambié el área; EF actualiza el bacheo entero» | «El bacheo está `Modified` sólo en `AreaM2`: el `UPDATE` toca esa columna» |
| La tabla de estados escrita después de correr, copiando el registro | La tabla escrita antes, como predicción, y comparada con el SQL registrado |

**Antipatrones.** Confundir el estado de EF (`Modified`) con el estado del negocio (`Reparado`); leer sin seguimiento, cambiar la entidad y esperar un `UPDATE` (lo que el contexto no sigue está `Detached`, y al guardar no tiene acción); confiar en que `SaveChangesAsync` termine sin excepción, sin mirar cuántas filas devolvió.

**Puntos clave.**
- Seguir es llevar la cuenta, por entidad y por propiedad; guardar es mandarla.
- Cinco estados: `Added` da `INSERT`, `Modified` da `UPDATE`, `Deleted` da `DELETE`; `Unchanged` y `Detached`, nada.
- Lo que no se entregó al contexto, ni se leyó con él, no se guarda.
- El número que devuelve `SaveChangesAsync` es evidencia: 0 es una pista, no un éxito.

#### 7. Anexo

Plantilla comentada de la tabla de estados, la evidencia que pide la metodología (con B, para comparar; con C, para adjuntar a la tarea). No tiene archivo propio en la guía: se completa aquí.

| Paso | Entidad | Estado antes de guardar | Propiedades modificadas | SQL esperado | SQL registrado | Filas que devolvió | Estado después |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ¿Qué operación de la historia (HC-5, HC-6)? | ¿Qué objeto? | ¿Qué dice `db.Entry(x).State`? | ¿Cuáles marcó el contexto? | ¿Qué comando predigo, antes de correr? | ¿Qué anotó el registro? | ¿Qué devolvió `SaveChangesAsync`? | ¿Qué dice después? |

**Lista de verificación.**
- [ ] Cada fila tiene el estado antes y después, leído del contexto, no supuesto.
- [ ] La columna «SQL esperado» se llenó antes de correr.
- [ ] Toda diferencia entre esperado y registrado tiene una explicación.
- [ ] Hay al menos una fila con una entidad que no cambió y no produjo SQL.
- [ ] Si `SaveChangesAsync` devolvió 0, la tabla dice por qué.

**Fuentes.**
- Microsoft Learn, [*Change Tracking - EF Core*](https://learn.microsoft.com/en-us/ef/core/change-tracking/).
- Repositorio de guías, revisión `883da15`: `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (`src/EJ-N2.14.Tramos.Domain/Bacheo.cs`, `tests/…/Seguimiento/SeguimientoConBaseTests.cs` y `SALIDA.md`, 2026-12-09).
- `Caso-De-Estudio.md`, diccionario v1 (bacheo) y catálogo de estado.

<a id="u-n2-7-cierre"></a>
## U-N2.7 (cierre) EF Core: el `DbContext`, el seguimiento, las relaciones, la herencia y la consulta

Viene de [U-N2.7](#u-n2-7); se lee después de [U-N2.2](#u-n2-2).

<a id="t-n2-7-3"></a>
### T-N2.7.3 Relaciones

Marca PPS: esencial · Escenarios: E2, E1, E3 · Ejemplos: EJ-N2.14 (AC, con `SALIDA.md`; ver [T-N2.7.1](#t-n2-7-1)); EJ-N2.15 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`), filas 1 a 3

#### 1. Resumen ejecutivo

**Qué se aprende.** A mapear la relación tramo–bacheos: dónde queda la clave en la base, qué navegación tiene cada objeto y qué pasa cuando se borra un tramo con bacheos.

**Qué se necesita.** La configuración desde afuera de [T-N2.1.1](#t-n2-1-1), el seguimiento de [T-N2.7.2](#t-n2-7-2) y la base PostgreSQL de [U-N2.2](#u-n2-2).

En el caso, los elementos «cuelgan del tramo» (Plan de Trabajo de la PPS)<!-- etapa 6: PA:L260 -->: un bacheo no existe sin el tramo en el que está. En la base, eso es una columna del bacheo que apunta a la clave del tramo; en el código, una propiedad del bacheo que es el tramo. Esta sección une las dos vistas, decide qué pasa al borrar y muestra la relación medida en EJ-N2.14, con la forma alternativa de la fila 1 de EJ-N2.15. La relación que sale de aquí es la que la herencia ([T-N2.7.4](#t-n2-7-4)) repite para todos los tipos de elemento y la que la consulta ([T-N2.7.5](#t-n2-7-5)) recorre.

#### 2. Definición

**¿Cómo sabe un bacheo de qué tramo es, en la base y en el objeto?**

**Respuesta: por una relación: en la base, una clave foránea en la fila del bacheo que apunta a la clave del tramo; en el objeto, una navegación del bacheo a su tramo.**

«EF Core relationship mapping is all about mapping the primary key/foreign key representation used in a relational database to the references between objects used in an object model» ([Microsoft Learn, *Introduction to relationships*](https://learn.microsoft.com/en-us/ef/core/modeling/relationships)). La clave primaria y la clave foránea (FK) se definieron en [U-N2.1](#u-n2-1). Una navegación es la propiedad del objeto que lleva al otro extremo: «In EF Core, the `Blog.Posts` and `Post.Blog` properties are called "navigations"» (misma página). Las dos direcciones son una sola relación: «This is **one** relationship, not two». **Qué no es:** una regla del dominio ([T-N1.4.1](#t-n1-4-1)<!-- etapa 6 -->). Que el bacheo esté entre las progresivas del tramo lo valida `Bacheo.Crear`; que el tramo exista lo garantiza la clave foránea, en la base, y el diccionario del caso lo pone ahí: «La base (clave foránea)» (`Caso-De-Estudio.md`, §4.4).

**¿Qué les pasa a los bacheos cuando se borra el tramo del que cuelgan?**

**Respuesta: lo decide el comportamiento al borrar de la relación (`OnDelete`): con `Restrict`, la base rechaza el borrado; con `Cascade`, borra también los bacheos.**

Lo de `Cascade` es la regla de Microsoft, no una medida del caso: el borrado en cascada es «how related entities can be automatically deleted when SaveChanges or SaveChangesAsync is called» (*Introduction to relationships*, «Find out more»). La fila 1 de EJ-N2.15 no lo prueba (SIN VERIFICAR en el caso).

Resuelve una regla del diccionario: «Un tramo con bacheos no se puede borrar» (`Caso-De-Estudio.md`, §4.4). En EJ-N2.14 la relación es `Restrict`, y borrar un tramo con bacheos lo rechaza la base con el código 23001 (medido, en la parte 4). En la fila 1 de EJ-N2.15, sin decir nada, la relación obligatoria quedó `ON DELETE CASCADE`: la convención no es la regla del caso, y hay que escribirla. **Qué no es:** la baja lógica ([T-N2.5.2](#t-n2-5-2)), que marca un tramo como dado de baja sin borrar ninguna fila.

Hay tres formas de relación (*Introduction to relationships*, «Find out more»): uno a muchos, «in which a single entity is associated with any number of other entities» (un tramo y sus bacheos); uno a uno, «with another single entity» (un tramo y su ficha de superficie); y muchos a muchos, «any number of entities are associated with any number of other entities» (tramos y campañas). Las tres están compiladas en EJ-N2.15, filas 1 a 3, y resumidas en el anexo de mapeos ([`Anexo-Mapeos-EF-Core.md`](#anexo-mapeos)).

```mermaid
erDiagram
  RUTAS ||--o{ TRAMOS : "RutaCodigo (FK)"
  TRAMOS ||--o{ BACHEOS : "TramoId (FK, Restrict)"
```

Una ruta tiene muchos tramos y un tramo, muchos bacheos; cada flecha es una clave foránea en el lado «muchos». El artefacto que deja esta sección es esa configuración; la pregunta siguiente es qué pasa cuando lo que cuelga del tramo no es un solo tipo sino seis ([T-N2.7.4](#t-n2-7-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El tramo cuelga de su ruta por una clave foránea (`RutaCodigo`, medida en EJ-N2.14) | C4: no cambia |
| E2 | El bacheo cuelga del tramo: `TramoId` en la base y `Tramo` en el objeto; un tramo con bacheos no se borra | C1: ver el párrafo de abajo |
| E3 | QGIS escribe directo en la base ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->): la clave foránea es lo único que le impide cargar un bacheo de un tramo que no existe o borrar un tramo con bacheos, porque no pasa por el dominio | C3: Bloques 1 y 2 ([incrementos](#mr-incrementos)) |
| E4, E6 | No aplica: no deciden relaciones | — |
| E5 | No aplica: fuera del compromiso; el cliente sin conexión guarda en otra base, con su propio mapeo ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->) | — |
| E7 | «Relaciones declaradas» es parte del modelo que pide el Plan<!-- etapa 6: PA:L260 -->: se decide en el diseño, antes del código | — |

En C1, con B el practicante escribe la configuración y provoca el borrado rechazado; con C, la especificación lista las relaciones y su regla de borrado como restricciones, y la tarea pide la captura del rechazo (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.14 (ver [T-N2.7.1](#t-n2-7-1)).** El bacheo guarda `TramoId` y navega a su `Tramo` (la clase está en [T-N2.7.2](#t-n2-7-2)). El tramo no tiene lista de bacheos: la relación se mapea desde el bacheo. La configuración, que el practicante escribe a mano en Infrastructure (`src/EJ-N2.14.Tramos.Infrastructure/Persistence/Configurations/BacheoConfiguration.cs`):

```csharp
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence.Configurations;

/// <summary>
/// Diccionario, fila «Bacheo»: clave Id; pertenece a un tramo (obligatorio, y un tramo con bacheos no se
/// borra); progresiva en km con tres decimales; área en m² con dos; estado obligatorio.
/// </summary>
public class BacheoConfiguration : IEntityTypeConfiguration<Bacheo>
{
    public void Configure(EntityTypeBuilder<Bacheo> builder)
    {
        builder.HasKey(b => b.Id);
        builder.Property(b => b.Id).ValueGeneratedNever(); // lo genera Bacheo.Crear

        builder.Property(b => b.ProgresivaKm).HasPrecision(9, 3);
        builder.Property(b => b.AreaM2).HasPrecision(7, 2);
        builder.Property(b => b.Estado).IsRequired();

        // Uno a muchos: un tramo tiene muchos bacheos; el bacheo guarda TramoId y navega a su Tramo.
        // WithMany() va vacío porque Tramo no tiene una lista de bacheos, y este paso no se la agrega.
        // Restrict: un tramo con bacheos no se borra (lo rechaza la base).
        builder.HasOne(b => b.Tramo)
            .WithMany()
            .HasForeignKey(b => b.TramoId)
            .IsRequired()
            .OnDelete(DeleteBehavior.Restrict);
    }
}
```

Y en el contexto, una línea más: `public DbSet<Bacheo> Bacheos => Set<Bacheo>();` en `TramosDbContext`. La configuración la lee `ApplyConfigurationsFromAssembly`, como la del tramo ([T-N2.1.1](#t-n2-1-1)).

**La falla provocada: borrar un tramo con bacheos.** La prueba siembra un bacheo, borra su tramo y guarda. Salida registrada (`SALIDA.md`, paso 4):

```text
-- Estados después de Remove del tramo:
   tramo RN99990020       Deleted
SQL (falló)> DELETE FROM "Tramos"
     WHERE "Id" = @p0;
     @p0 = 8968a192-de08-415a-b295-56da3365376b
   DbUpdateException: An error occurred while saving the entity changes. See the inner exception for details.
   adentro, PostgresException: SqlState 23001, restricción FK_Bacheos_Tramos_TramoId
   update or delete on table "Tramos" violates RESTRICT setting of foreign key constraint "FK_Bacheos_Tramos_TramoId" on table "Bacheos"
```

Lo rechaza la base, no EF Core: el `DELETE` salió, y PostgreSQL devolvió el error que EF envuelve en `DbUpdateException`. El código que hay que leer está adentro, en la excepción interna: 23001, *restrict violation*. La clave foránea de la ruta también se ve, en la vista del contexto de [T-N2.7.2](#t-n2-7-2): `RutaCodigo: 'RN9999' FK`.

**EJ-N2.15 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`).** Lo usa también [T-N2.7.4](#t-n2-7-4).
- **Demuestra** las 13 filas del anexo de mapeos, cada una un contexto de EF Core con su migración: el script, lo que queda en PostgreSQL (leído del catálogo de la base) y una comprobación (datos, el SQL de una consulta o un rechazo de la base). Más la falla provocada de [T-N2.7.4](#t-n2-7-4). No es parte de la cadena del tramo: las clases son mínimas, con propiedades públicas, y los nombres son ILUSTRATIVOS.
- **Precondiciones.** El SDK 10.0.403; `dotnet-ef` 10.0.12, del manifiesto de la raíz del repositorio (`dotnet tool restore`); un PostgreSQL con PostGIS en `localhost:5432` o la conexión en `ANEXO_PG`. **El programa borra y vuelve a crear las bases `anexo_filaNN`.** Las pruebas no piden base.
- **Resultado esperado.** 13 pruebas en verde (cada fila tiene su migración, y su modelo no cambió desde que se generó); las 13 filas migran y corren contra la base; con EF Core 10.0.12 y Npgsql 10.0.3, y también con 10.0.16 y 10.0.4, con el mismo resultado salvo la versión que queda en el historial de migraciones.
- **Dónde.** `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` del repositorio de guías (`README.md` y `SALIDA.md`), revisión `8c59f17`; corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7`, el mismo digest que EJ-N2.14.

```bash
dotnet tool restore                                          # dotnet-ef 10.0.12, del manifiesto de la raíz
dotnet test EJ-N2.15-Anexo-Mapeos.slnx                       # sin base: cada fila con su migración
dotnet run --project src/EJ-N2.15.Anexo.Mapeos -- filas 1 2 3
```

**Fila 1, uno a muchos con la lista en los dos lados.** Es la otra forma de la misma relación: el tramo tiene `List<Bacheo> Bacheos` y la configuración va desde el tramo (`src/EJ-N2.15.Anexo.Mapeos/Filas/Fila01UnoAMuchos.cs`):

```csharp
modelBuilder.Entity<Tramo>()
    .HasMany(t => t.Bacheos)
    .WithOne(b => b.Tramo)
    .HasForeignKey(b => b.TramoId);
```

Lo que dejó la migración (`SALIDA.md`, fila 1):

```text
   CREATE TABLE "Bacheos" (
       "Id" uuid NOT NULL,
       "AreaM2" numeric(7,2) NOT NULL,
       "TramoId" uuid NOT NULL,
       CONSTRAINT "PK_Bacheos" PRIMARY KEY ("Id"),
       CONSTRAINT "FK_Bacheos_Tramos_TramoId" FOREIGN KEY ("TramoId") REFERENCES "Tramos" ("Id") ON DELETE CASCADE
   );
   
   CREATE INDEX "IX_Bacheos_TramoId" ON "Bacheos" ("TramoId");
```

La clave foránea queda en el bacheo en las dos formas, y EF crea un índice sobre ella. La diferencia está en el borrado (`CASCADE` por convención, frente al `Restrict` escrito de EJ-N2.14) y en la lista: con ella, los bacheos entran por la navegación (`tramo.Bacheos.Add(…)` antes de `db.Tramos.Add(tramo)`, y se guardaron los dos). Que con la lista se evite el `Add` olvidado de [T-N2.7.2](#t-n2-7-2) en un tramo ya seguido es lo que dice Microsoft («Detected as new entities connected to existing tracked entities», *Change Tracking*); en el caso no se corrió: SIN VERIFICAR. EJ-N2.14 no agrega la lista a propósito: el tramo es el centro del dominio, y sumarle una colección por cada tipo de elemento lo haría crecer con cada uno (criterio de esta guía).

**Filas 2 y 3, en una línea cada una** (`SALIDA.md`, «Lo que sirve a quien escribe»): uno a uno, la ficha del tramo con índice único `IX_Fichas_TramoId`, y la segunda ficha del mismo tramo la rechaza la base con 23505; muchos a muchos, la tabla de unión `CampaniaTramo` (`CampaniasId`, `TramosId`), que EF crea sin que haya una clase para ella.

#### 5. Preguntas guía

- En una relación uno a muchos, ¿en qué tabla está la clave foránea, y por qué no puede estar en la otra?
  - *Pista:* el primer concepto de [T-N2.7.3, parte 2](#t-n2-7-3) y la configuración del bacheo de EJ-N2.14, en la parte 4.
- ¿Qué pasa si borrás un tramo con bacheos? ¿Quién lo rechaza, con qué código, y dónde lo leés en la excepción?
  - *Pista:* el segundo concepto de [T-N2.7.3, parte 2](#t-n2-7-3) y la salida registrada de «La falla provocada: borrar un tramo con bacheos», en la parte 4.
- ¿Le agregás al tramo una lista de bacheos? ¿Qué ganás al dar de alta y qué le cuesta al dominio?
  - *Pista:* «Fila 1, uno a muchos con la lista en los dos lados», de EJ-N2.15, en [T-N2.7.3, parte 4](#t-n2-7-3).
- QGIS borra un tramo con bacheos desde su tabla de atributos: ¿qué lo frena?
  - *Pista:* el segundo concepto de [T-N2.7.3, parte 2](#t-n2-7-3) y la fila E3 de la parte 3.
- ¿Cuándo no aplica? Cuando el dato no es otra entidad sino un valor: el estado del bacheo es un código del catálogo guardado en una columna, no una relación (su conversión, en [T-N2.4.2](#t-n2-4-2)); y cuando varios tipos comparten datos pero ninguno cuelga del otro: eso es herencia ([T-N2.7.4](#t-n2-7-4)).
  - *Pista:* la conversión del estado, en [T-N2.4.2](#t-n2-4-2), y el primer concepto de [T-N2.7.4, parte 2](#t-n2-7-4).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La relación sin `OnDelete`, «que EF decida» | `OnDelete(DeleteBehavior.Restrict)`, porque el diccionario dice que un tramo con bacheos no se borra |
| «El bacheo valida que su tramo exista» (en el dominio) | La clave foránea lo garantiza en la base, también para QGIS |
| «La navegación está en null: la relación está mal» | «Está en null porque la consulta no la pidió; `TramoId` tiene valor» ([T-N2.7.5](#t-n2-7-5)) |

**Antipatrones.** Guardar el tramo como texto en el bacheo, sin clave foránea; dejar la cascada de la convención en una relación que el diccionario protege; poner listas en los dos lados de todas las relaciones «por las dudas»; leer sólo el mensaje de `DbUpdateException` y no el código de la excepción interna.

**Puntos clave.**
- Una relación es una clave foránea en la base y una navegación en el objeto: una sola relación, vista de dos lados.
- En uno a muchos, la clave foránea vive del lado «muchos».
- El comportamiento al borrar se escribe; la convención para una relación obligatoria es la cascada.
- La clave foránea protege también lo que no pasa por la aplicación.

#### 7. Anexo

Plantilla comentada de una relación uno a muchos, desde el lado «muchos»:

```csharp
builder.HasOne(b => b.Tramo)          // ¿A qué entidad apunta, y por qué propiedad navega?
    .WithMany()                       // ¿El otro lado tiene una lista? Si la tiene, va aquí: WithMany(t => t.Bacheos)
    .HasForeignKey(b => b.TramoId)    // ¿Qué propiedad guarda la clave del otro?
    .IsRequired()                     // ¿Puede existir sin el otro? El diccionario lo dice
    .OnDelete(DeleteBehavior.Restrict); // ¿Qué pasa al borrar el otro? Restrict, Cascade o SetNull
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `HasOne` / `HasMany` | ¿Desde qué lado se configura, y cuál es la navegación de ese lado? |
| `WithMany` / `WithOne` | ¿El otro lado navega de vuelta? |
| `HasForeignKey` | ¿Qué columna queda en la tabla del lado «muchos»? |
| `IsRequired` | ¿El diccionario la marca obligatoria? |
| `OnDelete` | ¿Qué dice el diccionario sobre borrar el lado «uno»? |

Las filas 1 a 3 del anexo de mapeos ([`Anexo-Mapeos-EF-Core.md`](#anexo-mapeos)) resumen las tres formas y remiten aquí.

**Lista de verificación.**
- [ ] La clave foránea está en la tabla correcta y tiene índice.
- [ ] `OnDelete` está escrito y coincide con el diccionario.
- [ ] Hay una prueba que provoca el borrado prohibido y lee el código de la base.
- [ ] La navegación sin `Include` no se usa como si siempre estuviera cargada.

**Fuentes.**
- Microsoft Learn, [*Introduction to relationships*](https://learn.microsoft.com/en-us/ef/core/modeling/relationships), consultada el 2026-12-09, y [*Change Tracking - EF Core*](https://learn.microsoft.com/en-us/ef/core/change-tracking/).
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (revisión `883da15`) y `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` (revisión `8c59f17`), con sus `SALIDA.md` del 2026-12-09.
- `Caso-De-Estudio.md`, diccionario v1, §4.4 (bacheo).

<a id="t-n2-7-4"></a>
### T-N2.7.4 Herencia: TPH, TPT y TPC

Marca PPS: esencial (la decisión de cómo se guarda el patrón común, que fija el ADR de persistencia, [U-N1.7](#u-n1-7)<!-- etapa 6 -->) · opcional (TPT y TPC en detalle) · Escenarios: E2, E3, E7 · Ejemplos: EJ-N2.15 (AC, con `SALIDA.md`; ver [T-N2.7.3](#t-n2-7-3)), filas 5 a 7 y la falla provocada

#### 1. Resumen ejecutivo

**Qué se aprende.** A comparar las tres maneras en que EF Core guarda una jerarquía de clases, con lo que deja cada una en la base, y a decidir con preguntas cuál conviene, o si conviene una jerarquía.

**Qué se necesita.** La relación de [T-N2.7.3](#t-n2-7-3), una clase abstracta de C# con sus derivadas (se da por sabida: ver la apertura) y la base de [U-N2.2](#u-n2-2).

El Plan pide «Seis tipos de elemento sobre un patrón común» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L187 -->, y lista ese patrón: «tramo, progresiva, lado, condición, observaciones, activo, geometría, trazabilidad»<!-- etapa 6: PA:L260 -->. En código, lo natural es una clase base `Elemento` y una derivada por tipo. Pero una base de datos no tiene herencia: EF Core tiene que decidir en qué tablas quedan las filas. Hay tres estrategias, y cada una deja otra cosa en la base. El Plan no dice que el patrón común sea herencia: si se guarda como jerarquía, y con cuál, es una decisión del equipo, que esta sección prepara y que fija el ADR ([U-N1.7](#u-n1-7)<!-- etapa 6 -->).

#### 2. Definición

**¿Cómo guardo seis tipos de elemento que comparten un patrón común?**

**Respuesta: como una jerarquía mapeada con una de las tres estrategias de herencia de EF Core (TPH, TPT o TPC), o sin jerarquía, con una entidad por tipo; la elección es una decisión de diseño.**

Una estrategia de herencia es la regla con que EF reparte una jerarquía de clases en tablas. **Qué no es:** el patrón común. El patrón es la lista de datos que el Plan pide a todo elemento; guardarlo como herencia es una de las maneras de cumplirlo, no la única, y no se da por hecha. En los ejemplos, `Elemento` tiene `Id`, `TramoId` y la progresiva, y tres de los seis tipos (bacheo, señal vertical y alcantarilla), con nombres ILUSTRATIVOS. También es ILUSTRATIVA del anexo la progresiva con inicio y fin: en el caso, el bacheo es puntual y tiene una sola progresiva (`Caso-De-Estudio.md`, §4.4 y §5.1), la de [T-N2.7.2](#t-n2-7-2); el tramo tiene origen y destino (§4.3).

```mermaid
classDiagram
  class Elemento {
    <<abstract>>
    Id
    TramoId
    Progresiva
  }
  Elemento <|-- Bacheo
  Elemento <|-- SenalVertical
  Elemento <|-- Alcantarilla
  Bacheo : AreaM2
  SenalVertical : Leyenda
  Alcantarilla : DiametroM
```

**¿Cómo guardo todos los tipos en una sola tabla y sé de qué tipo es cada fila?**

**Respuesta: con TPH (tabla por jerarquía), la estrategia por omisión, con una columna discriminadora.**

«By default, EF maps the inheritance using the *table-per-hierarchy* (TPH) pattern. TPH uses a single table to store the data for all types in the hierarchy, and a discriminator column is used to identify which type each row represents» ([Microsoft Learn, *Inheritance*](https://learn.microsoft.com/en-us/ef/core/modeling/inheritance)). El discriminador es la columna cuyo valor dice el tipo (en la fila 5, `Tipo`, con `bacheo`, `senal_vertical` o `alcantarilla`); se configura con `HasDiscriminator`. **Qué no es:** una tabla por tipo. Las columnas propias de cada tipo quedan en la misma tabla y admiten null: en la fila 5, el catálogo de la base marca `AreaM2`, `Leyenda` y `DiametroM` como `null`, porque cada fila usa sólo las de su tipo.

**¿Cómo guardo los tipos sin columnas que queden vacías y con una sola tabla de lo común, a la que otras tablas puedan apuntar con su clave foránea?**

**Respuesta: con TPT (tabla por tipo), `UseTptMappingStrategy()`.**

«Tables that map to derived types also store a foreign key that joins the derived table with the base table» (*Inheritance*). **Qué no es:** TPC. En TPT existe la tabla de la base, y leer un elemento junta tablas: en la fila 6 la consulta de todos los tipos salió con tres `LEFT JOIN`. Microsoft advierte: «In many cases, TPT shows inferior performance when compared to TPH» (misma página); en el caso no se midió el rendimiento.

**¿Cómo guardo cada clase que se puede instanciar, con todos sus datos, en su propia tabla y sin tabla común?**

**Respuesta: con TPC (tabla por tipo concreto), `UseTpcMappingStrategy()`.**

«Each table contains columns for all properties on the corresponding entity type» (*Inheritance*). La clase abstracta no tiene tabla. **Qué no es:** TPT: no hay tabla común, y por eso una clave foránea hacia la jerarquía no se puede crear; Microsoft dice que eso «is not a problem as long as the application does not attempt to insert invalid data. For example, if all the data is inserted by EF Core and uses navigations to relate entities» (misma página).

**Lo medido en las tres** (EJ-N2.15, filas 5 a 7, con la misma jerarquía y una tabla `Inspecciones` que apunta al elemento):

| | TPH (fila 5) | TPT (fila 6) | TPC (fila 7) |
| --- | --- | --- | --- |
| Tablas | `Elementos`, con `Tipo` `character varying(20)` | `Elementos` y una por tipo (`Bacheo`, `SenalVertical`, `Alcantarilla`), cada una con FK de `Id` a `Elementos` | una por tipo, cada una con todas sus columnas; sin `Elementos` |
| Consulta de todos los tipos | una tabla, sin `JOIN` | tres `LEFT JOIN` y un `CASE` que arma el discriminador | `UNION ALL` de las tres tablas |
| `OfType<Bacheo>()` | `WHERE e."Tipo" = 'bacheo'` | `LEFT JOIN "Bacheo"` y `WHERE b."Id" IS NOT NULL` | sólo la tabla `Bacheo` |
| Inspección de un elemento que no existe | la base la rechaza, 23503 | la base la rechaza, 23503 | **se guarda** |
| Progresiva como objeto de valor | sí (`Progresiva_InicioKm`, `Progresiva_FinKm`) | en EF Core 10, no: columnas propias | en EF Core 10, no: columnas propias |

**La guía de Microsoft, tal cual** (*Inheritance*, «Summary and guidance»): «TPH is usually fine for most applications, and is a good default for a wide range of scenarios, so don't add the complexity of TPC if you don't need it»; «TPC is also a good mapping strategy to use when your code will mostly query for entities of a single leaf type and your benchmarks show an improvement compared with TPH»; «Use TPT only if constrained to do so by external factors».

**El límite de la versión, medido.** Un objeto de valor ([T-N1.4.1](#t-n1-4-1)) puede estar hecho de varios valores, como la progresiva de inicio y fin vista como un solo tipo. EF Core lo guarda como *tipo complejo*, que se declara con `ComplexProperty` en la configuración: «A *complex type* groups several properties into a single .NET type that is contained within an entity type; it doesn't have an identity of its own and cannot be tracked or queried independently», y en una base relacional no tiene tabla propia: sus propiedades van como columnas de la tabla de la entidad que lo contiene ([Microsoft Learn, *Complex Types*](https://learn.microsoft.com/en-us/ef/core/modeling/complex-types)). En EF Core 10 un tipo complejo no se puede usar con TPT ni con TPC. La página de novedades de EF Core 11, una versión que Microsoft presenta como «currently in development», lo dice así: «EF Core has supported complex types and JSON columns for several versions […]. However, until now these features could not be used on entities with TPT (table-per-type) or TPC (table-per-concrete-type) inheritance» ([*What's New in EF Core 11*](https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-11.0/whatsnew)). Lo que importa es **cómo** falla, y se midió: con EF Core 10.0.12, la jerarquía con TPT o TPC y la progresiva como objeto de valor no se rechaza al configurarla. En los dos casos el modelo se arma y el esquema se crea sin ninguna excepción. `dotnet ef migrations add` responde `Done.` con las dos, y la migración de TPC tampoco trae las columnas de la progresiva. EF Core no deja ninguna advertencia: con el registro encendido con `LogTo`, en el nivel `Warning` no sale nada, y en `Debug` sólo el inicio y el cierre del contexto (`SALIDA.md`, pasos 10 a 12). La falla llega después:
- **TPT:** las columnas `Progresiva_*` quedan en `Elementos` y el alta guarda las 6 filas, pero la consulta falla con `InvalidOperationException: Sequence contains more than one element`.
- **TPC:** el esquema no tiene las columnas de la progresiva en ninguna tabla; el alta guarda 3 filas **y pierde la progresiva sin avisar**, y la consulta falla con `NullReferenceException`.

Con 10.0.16 y Npgsql 10.0.4 la falla es la misma (`SALIDA.md`, paso 7). Por eso, en la versión fijada: con TPT o TPC, la progresiva va en columnas propias (filas 6 y 7), o se elige TPH.

**La pregunta del caso.** QGIS escribe directo en la base ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->) y abre las tablas como capas (Plan)<!-- etapa 6: PC:L233 -->. La condición con que Microsoft acepta TPC, que todo lo inserte EF Core, no se cumple, y la fila 7 muestra lo que eso permite: una fila que apunta a un elemento que no existe. El Plan pide también «una capa por tipo con un solo tipo de geometría»<!-- etapa 6: PA:L260 -->: con TPH todos los tipos comparten tabla, y una capa por tipo pediría filtrar por el discriminador o una vista por tipo (SIN VERIFICAR: no se probó en QGIS); con TPT, cada tabla de tipo no tiene lo común; con TPC, cada tabla es completa. Que esto descarte TPC, o que una capa por tipo pida otra cosa, no lo decide una fuente: es criterio, y lo decide el ADR de persistencia ([U-N1.7](#u-n1-7)<!-- etapa 6 -->, [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->), donde queda abierta también la pregunta del autor de lo que se carga desde QGIS. El artefacto que deja esta sección es la comparación medida y las preguntas del ADR; la pregunta siguiente es cómo se lee un tramo con lo que cuelga de él ([T-N2.7.5](#t-n2-7-5)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | No aplica: el tramo no es parte de la jerarquía; los elementos cuelgan de él | — |
| E2 | El bacheo es el primer tipo; cómo se guarda decide su tabla y su consulta | C3: en el compromiso hay un solo tipo (el bacheo); la jerarquía aparece recién con el segundo, la señal horizontal, en el Bloque 1 ([incrementos](#mr-incrementos); `Caso-De-Estudio.md`, §5.1) |
| E3 | Quien edita desde QGIS ve tablas, no clases: la estrategia decide qué capas hay y qué protege la base | C3: Bloques 1 y 2 ([incrementos](#mr-incrementos)) |
| E4, E6 | No aplica: no deciden el esquema | — |
| E5 | No aplica: fuera del compromiso; el cliente sin conexión guarda en otra base, con su propio mapeo ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->) | — |
| E7 | La decisión va en el ADR antes del código, con las preguntas de la parte 5 | C1: ver el párrafo de abajo |

En C1, con B el practicante corre las filas 5 a 7 de EJ-N2.15, compara lo que queda en la base y escribe el ADR; con C, la estrategia elegida entra en la constitución como restricción, y la tarea pide la comparación como evidencia (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.15 (ver [T-N2.7.3](#t-n2-7-3)), filas 5 a 7 y la falla.** Corrida: `dotnet run --project src/EJ-N2.15.Anexo.Mapeos -- filas 5 6 7` y `dotnet run --project src/EJ-N2.15.Anexo.Mapeos -- falla-tpt`. Dónde: `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/SALIDA.md`, pasos 4 a 7, revisión `8c59f17`.

**Fila 5, TPH** (`src/EJ-N2.15.Anexo.Mapeos/Filas/Fila05HerenciaTph.cs`). La jerarquía:

```csharp
public record Progresiva
{
    public decimal InicioKm { get; init; }
    public decimal FinKm { get; init; }
}

public abstract class Elemento
{
    public Guid Id { get; set; }
    public Guid TramoId { get; set; } // en el caso real, clave foránea al tramo (fila 1)
    public Progresiva Progresiva { get; set; } = new();
    public List<Inspeccion> Inspecciones { get; } = [];
}

public class Bacheo : Elemento { public decimal AreaM2 { get; set; } }

public class SenalVertical : Elemento { public string Leyenda { get; set; } = ""; }

public class Alcantarilla : Elemento { public decimal DiametroM { get; set; } }
```

Y su configuración:

```csharp
// TPH es la estrategia por omisión: no hace falta pedirla. HasDiscriminator elige la columna y sus valores.
modelBuilder.Entity<Elemento>()
    .HasDiscriminator<string>("Tipo")
    .HasValue<Bacheo>("bacheo")
    .HasValue<SenalVertical>("senal_vertical")
    .HasValue<Alcantarilla>("alcantarilla");
modelBuilder.Entity<Elemento>().Property<string>("Tipo").HasMaxLength(20);

// En TPH el objeto de valor se puede usar (en la 10 no se puede con TPT ni TPC: ver Fallas/).
modelBuilder.Entity<Elemento>().ComplexProperty(e => e.Progresiva, p =>
{
    p.Property(x => x.InicioKm).HasPrecision(9, 3);
    p.Property(x => x.FinKm).HasPrecision(9, 3);
});
```

Lo que dejó la migración (`SALIDA.md`, fila 5):

```text
   CREATE TABLE "Elementos" (
       "Id" uuid NOT NULL,
       "TramoId" uuid NOT NULL,
       "Tipo" character varying(20) NOT NULL,
       "Progresiva_FinKm" numeric(9,3) NOT NULL,
       "Progresiva_InicioKm" numeric(9,3) NOT NULL,
       "DiametroM" numeric(4,2),
       "AreaM2" numeric(7,2),
       "Leyenda" character varying(60),
       CONSTRAINT "PK_Elementos" PRIMARY KEY ("Id")
   );
```

**Filas 6 y 7, TPT y TPC.** La misma jerarquía, con la progresiva en dos columnas propias (`ProgresivaInicioKm`, `ProgresivaFinKm`), y una línea distinta: `modelBuilder.Entity<Elemento>().UseTptMappingStrategy();` en la 6 y `UseTpcMappingStrategy()` en la 7. Las consultas registradas:

TPT, fila 6, la consulta de todos los tipos:

```text
   SQL de Elementos (todos los tipos):
     SELECT e."Id", e."ProgresivaFinKm", e."ProgresivaInicioKm", e."TramoId", a."DiametroM", b."AreaM2", s."Leyenda", CASE
         WHEN s."Id" IS NOT NULL THEN 'SenalVertical'
         WHEN b."Id" IS NOT NULL THEN 'Bacheo'
         WHEN a."Id" IS NOT NULL THEN 'Alcantarilla'
     END AS "Discriminator"
     FROM "Elementos" AS e
     LEFT JOIN "Alcantarilla" AS a ON e."Id" = a."Id"
     LEFT JOIN "Bacheo" AS b ON e."Id" = b."Id"
     LEFT JOIN "SenalVertical" AS s ON e."Id" = s."Id"
```

TPC, fila 7, la consulta de un solo tipo y la inspección de un elemento que no existe:

```text
   SQL de Elementos.OfType<Bacheo>():
     SELECT b."Id", b."ProgresivaFinKm", b."ProgresivaInicioKm", b."TramoId", b."AreaM2", 'Bacheo' AS "Discriminator"
     FROM "Bacheo" AS b
   leídos: Bacheo, SenalVertical, Alcantarilla
   ¿La base acepta una inspección de un elemento que no existe?
   guardado: 1 filas
```

En TPT y en TPH, la misma inspección la rechazó la base: `PostgresException 23503, restricción FK_Inspecciones_Elementos_ElementoId`. Las tablas por tipo de TPT y TPC quedaron con el nombre de la clase, en singular (`Bacheo`), porque no tienen un `DbSet` propio.

**La falla provocada: TPT y TPC con un objeto de valor** (`src/EJ-N2.15.Anexo.Mapeos/Fallas/FallaTptConObjetoDeValor.cs`). La jerarquía de la fila 5, con `ComplexProperty(e => e.Progresiva)`, pedida en TPT o en TPC:

```text
### Falla: TPT con un objeto de valor (ComplexProperty) · base anexo_fallatptconobjetodevalor
-- a. armar el modelo
   5 entidades
…
-- d. guardar un elemento de cada tipo
   guardado: 6 filas
-- e. leerlos (contexto nuevo)
   SQL de Elementos:
   FALLA: InvalidOperationException: Sequence contains more than one element

### Falla: TPC con un objeto de valor (ComplexProperty) · base anexo_fallatpcconobjetodevalor
…
-- d. guardar un elemento de cada tipo
   guardado: 3 filas
-- e. leerlos (contexto nuevo)
   SQL de Elementos:
   FALLA: NullReferenceException: Object reference not set to an instance of an object.
```

(Los «…» son líneas omitidas aquí: el script y el catálogo de cada base están enteros en `SALIDA.md`.) En TPC, el catálogo de la base muestra las tablas `Bacheo`, `SenalVertical` y `Alcantarilla` sin ninguna columna de progresiva. Y la herramienta tampoco avisa: `dotnet ef migrations add Falla --context FallaTptConObjetoDeValorContext …` respondió `Done.` con código 0 (`SALIDA.md`, paso 6), y lo mismo con el contexto TPC, cuya migración no tiene ninguna línea con `Progresiva` (paso 10). Con el registro de EF Core encendido, ninguna de las dos deja una advertencia (pasos 11 y 12).

#### 5. Preguntas guía

- ¿Quién más escribe en esas tablas, además de la aplicación? Si es QGIS, ¿qué estrategia deja a la base proteger lo que apunta a un elemento?
  - *Pista:* los conceptos de TPH, TPT y TPC en [T-N2.7.4, parte 2](#t-n2-7-4): mirá cuál deja una tabla común a la que apuntar con una clave foránea; y la fila E3 de la parte 3.
- ¿Qué consulta es la más frecuente: «todos los elementos de un tramo» o «los bacheos de un tramo»? ¿Qué SQL arma cada estrategia para esa consulta?
  - *Pista:* el SQL de las filas 5 a 7 de EJ-N2.15, en [T-N2.7.4, parte 4](#t-n2-7-4).
- ¿Cuántas columnas quedan en null en TPH con seis tipos, y molesta eso a quien abre la tabla en QGIS?
  - *Pista:* «Fila 5, TPH», en [T-N2.7.4, parte 4](#t-n2-7-4), y lo que el Plan pide para las capas de QGIS, al final de la parte 2.
- Con EF Core 10, ¿cómo comprobás que una configuración que migró sin errores también guarda y consulta lo que esperás?
  - *Pista:* «El límite de la versión, medido», en [T-N2.7.4, parte 2](#t-n2-7-4), y «La falla provocada: TPT y TPC con un objeto de valor», en la parte 4.
- ¿Cuándo no conviene la herencia? Cuando los tipos comparten pocos datos y casi no se consultan juntos: seis entidades independientes, cada una con su relación al tramo, son más simples. Y en el compromiso, con un solo tipo, no hay jerarquía que mapear.
  - *Pista:* el primer concepto de [T-N2.7.4, parte 2](#t-n2-7-4) y la fila E2 de la parte 3.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Usamos TPC porque es el más rápido» | «TPH, por omisión; TPC sólo si la consulta frecuente es de un solo tipo y una medición lo muestra; y aquí QGIS escribe en la base» |
| «La migración se generó sin errores: la configuración anda» | «Migró, guardó y consultó, y comparé lo leído con lo guardado» |
| La herencia elegida en el código, sin registro | La estrategia, sus alternativas y la pregunta de QGIS, en el ADR |

**Antipatrones.** Elegir una estrategia sin preguntar quién más escribe en la base; usar TPT o TPC con un objeto de valor en EF Core 10 y confiar en que no hubo errores al migrar; tomar la jerarquía como una obligación del Plan («el Plan pide herencia»: no lo dice); afirmar una ventaja de rendimiento sin medirla.

**Puntos clave.**
- Tres estrategias: TPH (una tabla y un discriminador, por omisión), TPT (base más una tabla por tipo, con FK) y TPC (una tabla completa por tipo concreto, sin FK hacia la jerarquía).
- Microsoft: TPH sirve casi siempre; TPC, con una medición que lo justifique; TPT, sólo si algo externo lo obliga.
- En EF Core 10, TPT y TPC con un objeto de valor se configuran, crean el esquema y generan la migración sin excepción ni advertencia, pero la consulta falla, y TPC pierde la progresiva.
- Si QGIS escribe en las tablas, la condición de TPC no se cumple: la decisión va al ADR.

#### 7. Anexo

La decisión se registra en un ADR, con la plantilla de la guía (`Plantilla-ADR.md`, que completa [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->). Aquí se comentan los campos que esta decisión llena:

| Campo del ADR | Pregunta que lo completa en esta decisión |
| --- | --- |
| Decisión | ¿El patrón común se guarda como jerarquía? Si sí, ¿con TPH, TPT o TPC? |
| Contexto | ¿Quién escribe en esas tablas además de la aplicación (QGIS)? ¿Qué consulta es la más frecuente? ¿Cuántos tipos hay en el alcance (C3)? ¿Qué versión de EF Core está fijada? |
| Alternativas | ¿Qué deja cada estrategia en la base (filas 5 a 7 de EJ-N2.15)? ¿Y seis entidades sin jerarquía? |
| Consecuencias | ¿Qué protege la base y qué no? ¿El objeto de valor de la progresiva se puede usar? ¿Qué capas ve QGIS? |

**Lista de verificación.**
- [ ] La decisión nombra quién más escribe en las tablas.
- [ ] La comparación usa lo que quedó en la base, no lo que se supone.
- [ ] Si la estrategia es TPT o TPC, la progresiva no es un objeto de valor (EF Core 10).
- [ ] Hay una prueba que guarda y consulta cada tipo, no sólo una migración.

Las filas 5 a 7 del anexo de mapeos ([`Anexo-Mapeos-EF-Core.md`](#anexo-mapeos)) resumen las tres estrategias y remiten aquí.

**Fuentes.**
- Microsoft Learn, [*Inheritance - EF Core*](https://learn.microsoft.com/en-us/ef/core/modeling/inheritance), consultada el 2026-12-09.
- Microsoft Learn, [*What's New in EF Core 11*](https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-11.0/whatsnew), consultada el 2026-12-09 (la cita está también en `EJ-N2.15-Anexo-Mapeos/SALIDA.md`).
- Microsoft Learn, [*Complex Types - EF Core*](https://learn.microsoft.com/en-us/ef/core/modeling/complex-types), consultada el 2026-12-09.
- Repositorio de guías, revisión `8c59f17`: `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` (filas 5 a 7, `Fallas/` y `SALIDA.md`, 2026-12-09).
- `Caso-De-Estudio.md`, catálogo v1, §5.1 (tipos de activo).

<a id="t-n2-7-5"></a>
### T-N2.7.5 Consulta con relaciones y proyección

Marca PPS: esencial (consulta de zonas y rutas del compromiso) · Escenarios: E1, E2 · Ejemplos: EJ-N2.14 (AC, con `SALIDA.md`; ver [T-N2.7.1](#t-n2-7-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A traer un tramo con sus bacheos de dos maneras, cargando las entidades relacionadas o armando sólo el resumen que se va a mostrar, y a leer el SQL y el seguimiento que deja cada una.

**Qué se necesita.** La relación de [T-N2.7.3](#t-n2-7-3), el seguimiento de [T-N2.7.2](#t-n2-7-2) y la lectura sin seguimiento de [T-N2.1.5](#t-n2-1-5).

El compromiso pide la «consulta de zonas y rutas iniciales y tramo con superficie» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L178 -->, y una pantalla que muestre un tramo con sus bacheos necesita las dos cosas juntas. Leer el bacheo solo deja su navegación vacía; leer todo con sus entidades trae columnas que la pantalla no usa y deja al contexto siguiendo objetos que nadie va a cambiar. Esta sección define las dos formas de leer lo relacionado y las compara, medidas. La consulta proyectada que sale de aquí es la forma que toma la respuesta de la API en [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->.

#### 2. Definición

**¿Cómo traigo cada bacheo con su tramo ya puesto en la navegación, en una sola consulta?**

**Respuesta: con carga anticipada (*eager loading*): `Include`, que agrega el `JOIN` y completa la navegación.**

Microsoft la nombra entre las tres maneras de traer datos relacionados: «Eagerly as part of a LINQ query, using `Include`» (*Introduction to relationships*, «Using relationships»); su ejemplo es `context.Blogs.Include(e => e.Posts)` (*Change Tracking*). En EJ-N2.14, `Include(b => b.Tramo)` armó un `INNER JOIN "Tramos"` y el contexto quedó siguiendo los bacheos y su tramo, `Unchanged`. **Qué no es:** la navegación que se completa sola. Sin `Include`, la navegación del bacheo quedó en null aunque `TramoId` tenía valor; y cuando el mismo contexto leyó después el tramo, la navegación apareció, porque el contexto une lo que ya sigue. Eso depende de qué se leyó antes, y no reemplaza pedirla. La carga perezosa y la explícita, las otras dos maneras de esa página, no se usan en la guía.

**¿Cómo traigo un tramo con sus bacheos sin traer la base entera ni pasar la entidad a la pantalla?**

**Respuesta: con una proyección: un `Select` que arma, dentro de la consulta, sólo el resumen que se va a mostrar.**

La guía de serialización de Lab-Documentos lo dice así: un `Select` que construye el DTO directamente desde la consulta «evita materializar la entidad», y «**imposibilita el error de devolver la entidad**: nunca existió una instancia de la entidad» (`Serializacion-y-Modelos.md:L200`, repositorio público, revisión `19fa5b9`). Un DTO (*data transfer object*) es el objeto que lleva los datos hacia afuera, sin reglas. En EJ-N2.14 la proyección pidió sólo las columnas del resumen y el contexto no quedó siguiendo ninguna entidad. **Qué no es:** la consulta sin seguimiento ([T-N2.1.5](#t-n2-1-5), dueña de `AsNoTracking`): ésa devuelve entidades, sólo que no las sigue; la proyección no devuelve entidades. Tampoco es el contrato de la API: qué campos publica la API y quién decide cada uno es de [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->; aquí el resumen es un `record` de la prueba.

```mermaid
flowchart LR
  Q["Consulta del tramo"] --> I["Include: entidades + JOIN"] --> S["el contexto las sigue (Unchanged)"]
  Q --> P["Select: resumen"] --> N["el contexto no sigue nada"]
```

El artefacto que deja esta sección es la consulta proyectada del tramo con sus bacheos; la pregunta siguiente, ya en la API, es qué campos publica y quién decidió cada uno ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La consulta de sólo lectura del tramo (quien sólo consulta) se arma proyectada: nada queda preparado para escribirse | C4: la superficie es una columna más del resumen |
| E2 | Mostrar los bacheos de un tramo, proyectados; para editarlos, leerlos con seguimiento ([T-N2.7.2](#t-n2-7-2)) | C1: ver el párrafo de abajo |
| E3 | No aplica: QGIS lee las tablas directo, sin EF Core | — |
| E4, E6, E7 | No aplica: no consultan datos del caso | — |
| E5 | No aplica: fuera del compromiso; el cliente sin conexión consulta su propia base ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->), no la del servidor | — |

En C1, con B el practicante escribe las dos consultas y compara el SQL registrado; con C, la tarea pide que la consulta de la pantalla sea proyectada y adjunta el SQL como evidencia (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.14 (ver [T-N2.7.1](#t-n2-7-1)).** Tres pruebas con base de `Seguimiento/SeguimientoConBaseTests.cs`. Dónde: `SALIDA.md`, paso 4, revisión `883da15`.

**`Include`.** Extracto:

```csharp
var bacheos = await db.Bacheos
    .Include(b => b.Tramo)
    .Where(b => b.TramoId == _tramoId)
    .OrderBy(b => b.ProgresivaKm)
    .ToListAsync();
```

Salida registrada:

```text
SQL> SELECT b."Id", b."AreaM2", b."Estado", b."ProgresivaKm", b."TramoId", t."Id", t."Codigo", t."ProgresivaDestinoKm", t."ProgresivaOrigenKm", t."RutaCodigo", t."Superficie"
     FROM "Bacheos" AS b
     INNER JOIN "Tramos" AS t ON b."TramoId" = t."Id"
     WHERE b."TramoId" = @_tramoId
     ORDER BY b."ProgresivaKm"
     @_tramoId = 09cb3a25-72b1-4459-ac45-66aad93c3a22
   bacheo en km 1.100, área 0.75 m², tramo RN99990020
   bacheo en km 3.250, área 1.80 m², tramo RN99990020
-- Estados después de la consulta con Include:
   bacheo en km 1.100     Unchanged
   tramo RN99990020       Unchanged
   bacheo en km 3.250     Unchanged
```

Un solo comando, con todas las columnas de las dos tablas, y tres entidades seguidas.

**La proyección.** Como el tramo no tiene lista de bacheos ([T-N2.7.3](#t-n2-7-3)), la proyección los pide con una subconsulta sobre `db.Bacheos`. Extracto, con los dos `record` del resumen:

```csharp
var resumen = await db.Tramos
    .Where(t => t.Id == _tramoId)
    .Select(t => new TramoConBacheos(
        t.Codigo,
        t.ProgresivaOrigenKm,
        t.ProgresivaDestinoKm,
        db.Bacheos
            .Where(b => b.TramoId == t.Id)
            .OrderBy(b => b.ProgresivaKm)
            .Select(b => new BacheoResumen(b.ProgresivaKm, b.AreaM2, b.Estado))
            .ToList()))
    .SingleAsync();

public record TramoConBacheos(CodigoDeTramo? Codigo, decimal OrigenKm, decimal DestinoKm, List<BacheoResumen> Bacheos);

public record BacheoResumen(decimal ProgresivaKm, decimal AreaM2, EstadoDeBacheo Estado);
```

Salida registrada:

```text
SQL> SELECT t0."Codigo", t0."ProgresivaOrigenKm", t0."ProgresivaDestinoKm", t0."Id", b."ProgresivaKm", b."AreaM2", b."Estado", b."Id"
     FROM (
         SELECT t."Codigo", t."ProgresivaOrigenKm", t."ProgresivaDestinoKm", t."Id"
         FROM "Tramos" AS t
         WHERE t."Id" = @_tramoId
         LIMIT 2
     ) AS t0
     LEFT JOIN "Bacheos" AS b ON t0."Id" = b."TramoId"
     ORDER BY t0."Id", b."ProgresivaKm"
     @_tramoId = cd18c065-2dab-4323-8f87-5ce451a0f16b
   RN99990020 (km 0.000 a 12.500): 2 bacheos
     km 3.250, área 1.80 m², Detectado
     km 9.400, área 3.20 m², Detectado
-- Estados después de la proyección:
   (el contexto no sigue ninguna entidad)
```

Comparado con `Include`: no trae `"RutaCodigo"` ni `"Superficie"`, porque el resumen no los pide; el `LEFT JOIN` conserva el tramo aunque no tenga bacheos (que dé 0 bacheos no se corrió: SIN VERIFICAR); y el contexto no sigue nada.

**La falla provocada: la navegación sin `Include`.**

```text
SQL> SELECT b."Id", b."AreaM2", b."Estado", b."ProgresivaKm", b."TramoId"
     FROM "Bacheos" AS b
     WHERE b."TramoId" = @_tramoId
     LIMIT 2
     @_tramoId = 9a903c1b-9ccf-4d94-9872-41eaf271c396
   Sin Include: TramoId es el del tramo; Tramo = null
SQL> SELECT t."Id", t."Codigo", t."ProgresivaDestinoKm", t."ProgresivaOrigenKm", t."RutaCodigo", t."Superficie"
     FROM "Tramos" AS t
     WHERE t."Id" = @_tramoId
     LIMIT 2
     @_tramoId = 9a903c1b-9ccf-4d94-9872-41eaf271c396
   Después de leer el tramo con el mismo contexto: Tramo = RN99990020
```

Usar `bacheo.Tramo.Codigo` en el primer momento daría un `NullReferenceException` (deducido de que `Tramo` es `null`; no se corrió: SIN VERIFICAR). El segundo momento muestra por qué a veces «anda»: el mismo contexto ya había leído el tramo.

**Un límite al leer.** Un código mal formado, escrito por SQL como lo haría QGIS, hace fallar toda consulta que lea esa columna: se midió en [U-N2.1](#u-n2-1) (EJ-N2.7, `SALIDA.md`, paso 22, con el código `RX12`).

#### 5. Preguntas guía

- La pantalla muestra el código del tramo y la progresiva y el área de cada bacheo: ¿qué columnas tiene que pedir la consulta, y cuáles sobran si usás `Include`?
  - *Pista:* el SQL de «`Include`» y el de «La proyección», en [T-N2.7.5, parte 4](#t-n2-7-5), y la comparación que sigue a la proyección.
- Después de tu consulta, ¿qué sigue el contexto? ¿Lo vas a modificar? Si no, ¿por qué seguirlo?
  - *Pista:* los «Estados después…» de cada salida de [T-N2.7.5, parte 4](#t-n2-7-5); por qué no seguir lo que no se cambia, en [T-N2.1.5, parte 2](#t-n2-1-5).
- Una navegación funciona en una prueba y está en null en otra: ¿qué leyó antes el contexto en cada caso?
  - *Pista:* «La falla provocada: la navegación sin `Include`», en [T-N2.7.5, parte 4](#t-n2-7-5).
- ¿Qué devuelve tu proyección para un tramo sin bacheos? Escribilo y corrélo.
  - *Pista:* la guía no lo corrió (SIN VERIFICAR, en la parte 4): el `LEFT JOIN` de «La proyección», en [T-N2.7.5, parte 4](#t-n2-7-5), dice qué esperar; se responde con tu corrida de EJ-N2.14, con las órdenes de [T-N2.7.1, parte 4](#t-n2-7-1).
- ¿Cuándo no aplica? Cuando vas a modificar lo que leés: ahí necesitás las entidades seguidas ([T-N2.7.2](#t-n2-7-2)), con `Include` si la regla mira la relación. Y la consulta plana de zonas y rutas, sin relación que recorrer, es de [T-N2.1.5](#t-n2-1-5).
  - *Pista:* los conceptos de [T-N2.7.2, parte 2](#t-n2-7-2) y la consulta de rutas de [T-N2.1.5, parte 4](#t-n2-1-5).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La API devuelve la entidad `Tramo` leída con `Include` | Una proyección a un resumen: sólo lo que la pantalla muestra, y la entidad nunca existe |
| `bacheo.Tramo.Codigo` sin haber pedido el tramo | `Include(b => b.Tramo)` si se va a usar la navegación, o el código en la proyección |
| «Para leer, `Include` de todo, por las dudas» | Cada consulta pide sus columnas, y el SQL registrado lo muestra |

**Antipatrones.** Confiar en que el contexto «ya tiene» la entidad relacionada; leer con seguimiento lo que sólo se muestra; encadenar varios `Include` para una pantalla que usa tres columnas; devolver la entidad para «ahorrar» el DTO (el costo es publicar lo que la entidad tenga: [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->).

**Puntos clave.**
- `Include` trae las entidades relacionadas con un `JOIN` y el contexto las sigue.
- Una proyección trae sólo el resumen; no hay entidades y nada queda seguido.
- Sin `Include`, la navegación puede estar en null aunque la clave tenga valor.
- Para mostrar, proyectar; para modificar, entidades seguidas.

#### 7. Anexo

Plantilla comentada de una consulta proyectada:

```csharp
var resumen = await db.Tramos                                // ¿De qué entidad parte la pantalla?
    .Where(t => t.Id == id)                                  // ¿Qué filtro identifica lo pedido?
    .Select(t => new TramoConBacheos(                        // ¿Qué tipo de resumen, sin reglas ni entidades?
        t.Codigo, t.ProgresivaOrigenKm, t.ProgresivaDestinoKm, // ¿Qué columnas muestra la pantalla, y sólo ésas?
        db.Bacheos.Where(b => b.TramoId == t.Id)             // ¿Cómo llega a lo relacionado: navegación o clave?
            .OrderBy(b => b.ProgresivaKm)                    // ¿En qué orden lo muestra?
            .Select(b => new BacheoResumen(b.ProgresivaKm, b.AreaM2, b.Estado))
            .ToList()))
    .SingleAsync();                                          // ¿Uno, o una lista? ¿Qué pasa si no hay ninguno?
```

| Campo | Pregunta que lo completa |
| --- | --- |
| La entidad de partida | ¿Qué fila pide el usuario? |
| El resumen | ¿Qué ve la pantalla, y nada más? |
| Lo relacionado | ¿Por navegación (si existe) o por la clave foránea? |
| El final | ¿`SingleAsync`, `FirstOrDefaultAsync` o `ToListAsync`, y qué responde si no hay nada? |

**Lista de verificación.**
- [ ] El SQL registrado pide sólo las columnas del resumen.
- [ ] Después de la consulta, el contexto no sigue ninguna entidad.
- [ ] Ninguna navegación se usa sin `Include` o sin estar en la proyección.
- [ ] El caso «sin bacheos» está probado.

**Fuentes.**
- Microsoft Learn, [*Introduction to relationships*](https://learn.microsoft.com/en-us/ef/core/modeling/relationships) y [*Change Tracking - EF Core*](https://learn.microsoft.com/en-us/ef/core/change-tracking/).
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Serializacion-y-Modelos.md`, L200.
- Repositorio de guías, revisión `883da15`: `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (`SALIDA.md`, 2026-12-09).
- `Caso-De-Estudio.md`, §8 (las reglas que no viven en la base).

<a id="t-n2-7-6"></a>
### T-N2.7.6 SQL propio desde EF Core: consultas, funciones y procedimientos

Marca PPS: esencial (quien viene de procedimientos almacenados los sigue llamando, ahora desde el contexto) · Escenarios: E2, E3, E4, E7 · Ejemplos: EJ-N2.17 (AC, con `SALIDA.md`; ver [T-N2.9.1](#t-n2-9-1)): las variantes D-EF, D-EF-1, INY, Q, F-1, F-2 y P-OUT; EJ-N2.15 (AC, con `SALIDA.md`; ver [T-N2.7.3](#t-n2-7-3)), filas 14 y 15; EJ-N2.19 (AC, con `SALIDA.md`; ver [T-N2.8.5](#t-n2-8-5)), paso 8

#### 1. Resumen ejecutivo

**Qué se aprende.** A mandar SQL escrito a mano por el contexto de EF Core sin que un dato de afuera se vuelva parte del SQL, a llamar a un procedimiento de PostgreSQL dentro de la transacción del contexto y a leer una función de la base, con una entidad sin clave o mapeada para LINQ.

**Qué se necesita.** [T-N2.1.3](#t-n2-1-3) (la unidad de trabajo y `SaveChangesAsync`) y [T-N2.7.2](#t-n2-7-2) (qué sigue el contexto). La transacción explícita aparece en [T-N2.1.3](#t-n2-1-3) como un párrafo opcional; aquí se muestra entera, sin darla por sabida. El procedimiento del ejemplo, `registrar_bacheo_y_completar_tramo`, se recibe hecho: cómo se lee y por qué es atómico está en [T-N2.9.3](#t-n2-9-3), que no hace falta leer antes.

Quien viene de procedimientos almacenados no deja de tenerlos el día que adopta EF Core: la base heredada los trae. EF Core no obliga a elegir entre LINQ y SQL: «Entity Framework Core allows you to drop down to SQL queries when working with a relational database» ([Microsoft Learn, *SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries), actualizada el 2026-11-04, consultada el 2026-12-16). Lo que hay que cuidar son dos cosas: que el texto del SQL no se arme con un dato de afuera, y que el procedimiento quede en la misma transacción que lo que guarda el contexto. **No es el camino por omisión:** la regla del dominio vive en el código ([T-N1.4.1](#t-n1-4-1)); puesta en un procedimiento, queda escondida en la base. Tampoco es el DAO de [U-N2.9](#u-n2-9): aquí la conexión y la transacción son las del contexto.

#### 2. Definición

Dos términos de apoyo. Una **función** de la base devuelve un valor o un conjunto de filas y se usa dentro de una consulta; un **procedimiento** se llama solo, con `CALL`: «While a function is called as part of a query or DML command, a procedure is called in isolation using the CALL command» ([PostgreSQL 18, *User-Defined Procedures*](https://www.postgresql.org/docs/18/xproc.html), consultada el 2026-12-16). Y una **entidad sin clave** es una clase del modelo que EF lee y no guarda nunca: «never inserted, updated or deleted on the database» ([Microsoft Learn, *Keyless Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/keyless-entity-types), consultada el 2026-12-16).

**¿Qué método uso para mandar mi propio SQL, según lo que devuelve?**

**Respuesta: `FromSql` si devuelve filas de una entidad del modelo, `SqlQuery<T>` si devuelve un valor o un tipo que no está en el modelo, y `ExecuteSql` si no devuelve filas.**

Las tres, en [*SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries):
- `FromSql` empieza una consulta LINQ desde un `DbSet`: «FromSql can only be used directly on a `DbSet`. It cannot be composed over an arbitrary LINQ query». Sobre lo que devuelve se puede seguir escribiendo LINQ: «EF Core will treat your SQL as a subquery and compose over it in the database». Con una condición: «The SQL query must return data for all properties of the entity type».
- `SqlQuery<T>` está en `context.Database`: «allows you to easily query for scalar, non-entity types». Para componer encima de un valor, la columna se llama `Value`: «you must name the output column `Value`». Con un tipo propio, «introduced in EF Core 8.0»; ese tipo no entra al modelo, y por eso los tipos así «don't have keys defined and cannot have relationships to other types».
- `ExecuteSql` manda una orden que no devuelve filas, «typically for modifying data in the database or calling a stored procedure which doesn't return any result sets», y devuelve la cantidad de filas modificadas.

**Qué no es:** un reemplazo de LINQ: es para cuando «the query you want can't be expressed using LINQ, or if a LINQ query causes EF to generate inefficient SQL» (misma página).

**¿Por qué `$"… {codigo}"` es seguro y `"…" + codigo` no, si los dos se ven iguales?**

**Respuesta: porque el texto interpolado que recibe `FromSql`, `SqlQuery` o `ExecuteSql` no se arma como texto: cada `{…}` viaja como un parámetro de la base. El texto armado con `+` llega a la base con el valor adentro, y el valor puede cambiar la consulta.**

Microsoft: «While this syntax may look like regular C# string interpolation, the supplied value is wrapped in a `DbParameter`… This makes FromSql safe from SQL injection attacks»; en cambio, «the FromSqlRaw method can be vulnerable to SQL injection attacks, if improperly used»; y `ExecuteSql` «protects against SQL injection by using safe parameterization, just like FromSql» ([*SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries)). Las variantes `…Raw` (`FromSqlRaw`, `SqlQueryRaw`, `ExecuteSqlRaw`) reciben un texto ya armado, para cuando una parte no puede ser parámetro, como el nombre de una columna; la responsabilidad pasa a quien escribe: «always make sure values are either from a safe origin, or are properly sanitized» (misma página). Las dos que la guía ya usó están bien, porque no entra nada de afuera: la prueba de QGIS de [T-N2.2.2](#t-n2-2-2) («los valores son constantes de la prueba») y el texto fijo de [T-N2.9.4](#t-n2-9-4).

**Qué no es:** una protección del compilador con la que se pueda contar. El analizador de EF Core avisa (EF1002) cuando el texto de `ExecuteSqlRawAsync` se arma interpolado, como ya mostró [T-N2.2.2](#t-n2-2-2): su prueba lo apaga con `#pragma warning disable EF1002` (`EJ-N2.10/…/ConBase/GeometriaTests.cs` L13-L15). Con `+` no avisa: en la corrida de EJ-N2.17, el `FromSqlRaw` armado con `+` compiló con 0 avisos (`EJ-N2.17/SALIDA.md` L246). Si avisa ante un `FromSqlRaw` con texto interpolado queda SIN VERIFICAR: no se corrió.

**Si guardo con `SaveChangesAsync` y después llamo a un procedimiento, ¿quedan los dos en la misma transacción?**

**Respuesta: sólo si abrís la transacción antes, con `BeginTransactionAsync`, y la confirmás después de las dos. `ExecuteSql` no abre ninguna, y `SaveChangesAsync` abre y confirma la suya.**

La página de la API lo dice para `ExecuteSql`: «Note that this method does not start a transaction. To use this method with a transaction, first call BeginTransaction… or UseTransaction» ([Microsoft Learn, *RelationalDatabaseFacadeExtensions.ExecuteSql*](https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.relationaldatabasefacadeextensions.executesql), consultada el 2026-12-16). Y la de transacciones muestra el patrón con «two `SaveChanges` operations and a LINQ query being executed in a single transaction» ([*Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), consultada el 2026-12-16). La forma, entera:

```csharp
// src/EJ-N2.17.Contraste/Application/SqlPropioConEf.cs (adaptado de D-EF, L46-L69)
await using var contexto = new ContrasteDbContext(cadena);
var transaccion = await contexto.Database.BeginTransactionAsync();   // antes de todo
var tramo = await contexto.Tramos.FindAsync(tramoId) ?? throw new DomainException("El tramo no existe.");
contexto.Bacheos.Add(Bacheo.Crear(tramo, 13.0m, 0.90m));
await contexto.SaveChangesAsync();                                    // escribe, no confirma
await contexto.Database.ExecuteSqlAsync(                              // cada {…} es un parámetro
    $"CALL registrar_bacheo_y_completar_tramo({Guid.NewGuid()}, {tramoId}, {progresivaKm}, {areaM2}, {codigo})");
await transaccion.CommitAsync();                                      // confirma las dos cosas
```

(Resumen del método: en el archivo la transacción es opcional, para correr también el control D-EF-1.)

Una condición del lado de PostgreSQL: el procedimiento no puede confirmar por dentro. «If CALL is executed in a transaction block, then the called procedure cannot execute transaction control statements» ([PostgreSQL 18, *CALL*](https://www.postgresql.org/docs/18/sql-call.html), consultada el 2026-12-16). El de la variante D no lo hace ([T-N2.9.3](#t-n2-9-3)). El texto del error si lo hiciera queda SIN VERIFICAR: no se corrió.

**Qué no es:** un aviso al contexto. El `CALL` no pasa por el seguimiento: lo que el contexto tiene en memoria no cambia hasta `ReloadAsync`; y si la transacción falla, el contexto sigue creyendo guardado lo que guardó `SaveChangesAsync` (parte 4). Criterio de esta guía: después de un fallo, ese contexto se descarta.

**¿Cómo leo una función de la base, y con qué tipo de C# recibo sus filas?**

**Respuesta: en PostgreSQL, lo que devuelve filas es una función, y se lee con `FromSql` sobre una entidad sin clave o con `SqlQuery<T>`; una función escalar se mapea con `HasDbFunction` para usarla dentro de LINQ.**

En PostgreSQL un procedimiento no devuelve un valor: «Procedures do not return a function value… can instead return data to their callers via output parameters» ([PostgreSQL 18, *User-Defined Procedures*](https://www.postgresql.org/docs/18/xproc.html)); lo que devuelve filas es una función, y Npgsql lo dice así: «PostgreSQL functions… always return a single table - they can all be considered TVFs» ([Npgsql, *Basic usage*](https://www.npgsql.org/doc/basic-usage.html), consultada el 2026-12-16).

- **La entidad sin clave** está en el modelo: lleva configuración, se compone con LINQ y no se sigue. Se declara «with a `[Keyless]` data annotation or a `.HasNoKey()` method call», y uno de sus usos es «Serving as the return type for SQL queries» ([*Keyless Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/keyless-entity-types)). A cambio, hay que cuidar la migración: EF «can create tables for your entities via migrations», y la salida que la deja fuera es `ToTable(…, t => t.ExcludeFromMigrations())`, con la que «migrations will not create» esa tabla ([Microsoft Learn, *Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/entity-types), consultada el 2026-12-16). `ToFunction` no sirve para una función con argumentos: «the function must be parameterless» (misma página). Qué genera la migración con sólo `HasNoKey()` no lo dice ninguna página: lo mide la fila 14 de EJ-N2.15 (parte 4).
- **`SqlQuery<T>` con un tipo sin mapear** no toca el modelo ni la migración: para una lectura suelta.
- **`HasDbFunction`** mapea una función escalar a un método de C#: «the functions need to be mapped to a CLR method during model configuration» ([Microsoft Learn, *User-defined function mapping*](https://learn.microsoft.com/en-us/ef/core/querying/user-defined-function-mapping), consultada el 2026-12-16). Los ejemplos de esa página son de SQL Server; con Npgsql lo mide el ejemplo. La función tabular con parámetros mapeada así («a user-defined CLR method returning an `IQueryable` of entity types», misma página) sólo se nombra: no se corrió.

Un procedimiento con parámetros de salida devuelve una fila: «If the procedure has any output parameters, then a result row will be returned», y en su lugar «it's customary to just write NULL» ([*CALL*](https://www.postgresql.org/docs/18/sql-call.html)); Npgsql desaconseja los parámetros de salida de ADO.NET («is discouraged», [*Basic usage*](https://www.npgsql.org/doc/basic-usage.html)).

**Qué no es:** el mapeo de `SaveChanges` a procedimientos, de EF 7, que «does not imply that stored procedures are recommended» ([*What's New in EF Core 7.0*](https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-7.0/whatsnew), consultada el 2026-12-16); sólo se nombra (parte 7).

El artefacto del tema, la tabla «objeto de la base», está en la parte 7.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 · No aplica | El compromiso se consulta con LINQ ([T-N2.7.5](#t-n2-7-5)) | — |
| E2 | Un alta que guarda con el contexto y termina con un procedimiento: la transacción del contexto tiene que alcanzar al `CALL` (variante D-EF) | Sin cambio por contexto |
| E3 | QGIS escribe directo en las tablas y no pasa por el `CALL`: lo que valida el procedimiento no lo alcanza ([T-N2.9.3](#t-n2-9-3)); sí lo alcanzan las restricciones de la tabla | C3: la regla que tiene que valer también para QGIS no va en un procedimiento |
| E4 | En otra computadora, la base nace de las migraciones: si la aplicación llama a una función o a un procedimiento, lo crea una migración con `migrationBuilder.Sql` ([T-N2.3.1](#t-n2-3-1); filas 14 y 15 de EJ-N2.15) | C3: cierre del compromiso |
| E5, E6 · No aplica | Son de las extensiones opcionales | — |
| E7 | La base que entrega el organismo trae funciones y procedimientos; el *scaffold* no los lee y la línea base tiene que reponerlos (EJ-N2.19, paso 8; [T-N2.8.5](#t-n2-8-5)) | C5: con datos parciales, las funciones se leen igual |

En EJ-N2.17 la función y el procedimiento van en `Base/esquema.sql`, porque ese ejemplo no tiene migraciones; en el proyecto del caso irían en una migración.

#### 4. Ejemplos concretos

**EJ-N2.17 (ver [T-N2.9.1](#t-n2-9-1)), sección «SQL propio desde EF».** Siete variantes del mismo programa, sin `tests/`: cada una termina en una o más líneas «Comprobación: bien» o «EN ROJO», y con un rojo el programa sale con 1. Dónde: `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/` (en adelante `EJ-N2.17/`), código en `src/EJ-N2.17.Contraste/Application/SqlPropioConEf.cs` e `Infrastructure/Ef/BacheoDeTramo.cs`, salida en `EJ-N2.17/SALIDA.md` L230-L365 (2026-12-16, EF Core 10.0.12, Npgsql 10.0.3, PostgreSQL 18.7; revisión `aa7a889`). Los contenedores se abren como en `EJ-N2.17/SALIDA.md` L12-L26; adentro del SDK:

```bash
dotnet build EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo.slnx
dotnet run --no-build --project src/EJ-N2.17.Contraste -- D-EF D-EF-1 INY Q F-1 F-2 P-OUT
```

Tres objetos nuevos, chicos e ILUSTRATIVOS (`Base/esquema.sql` L69-L93): la función tabular `bacheos_de_tramo(uuid)`, la escalar `area_bacheada_m2(uuid)` (el área bacheada del tramo) y el procedimiento `contar_bacheos_de_tramo(p_tramo uuid, INOUT cantidad integer)`.

**D-EF y su control D-EF-1: el `CALL` en la transacción del contexto.** El alta guarda con EF un bacheo en el km 13 y llama al procedimiento de D, que guarda otro en el km 15 y completa el tramo. Con el código libre quedan las tres escrituras (`EJ-N2.17/SALIDA.md` L53). Con el código repetido, el `CALL` falla con 23505 y la base no guarda nada, ni siquiera el bacheo que `SaveChangesAsync` ya había escrito (L53, L296-L301):

```text
    [EF Core]  Failed executing DbCommand (2ms) […]CALL registrar_bacheo_y_completar_tramo(@p0, @p1, @p2, @p3, @p4)
    [servicio] El bacheo del km 13.0, para el contexto: Unchanged
    [servicio] Después de ChangeTracker.Clear: Detached
    Resultado: PostgresException, 23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"
    Captura de la base:
      Bacheos: (ninguna fila)
```

El `CALL` llegó con sus cinco valores como `@p0` … `@p4` y entró en la transacción abierta antes (L251). El contexto da por guardado (`Unchanged`) un bacheo que la base deshizo, hasta `ChangeTracker.Clear`. Con el código libre, el tramo seguido queda con `Codigo=NULL` después del `CALL` hasta `ReloadAsync` (L251).

D-EF-1 es lo mismo sin la transacción común, y es el control: sin él la prueba no distingue, porque el `CALL` solo ya es atómico (L252). Con el código repetido queda el bacheo del km 13, a medias (L54; L314-L320: «Bacheos: ProgresivaKm=13.000 AreaM2=0.90 Estado=1»).

**INY, la falla provocada: un valor de afuera.** El código `x' OR '1'='1`, por los dos caminos (L322-L331). Interpolado en `FromSql`, llega como `SELECT * FROM "Tramos" WHERE "Codigo" = @p0` y da 0 filas. Armado con `+` en `FromSqlRaw`, llega como `SELECT * FROM "Tramos" WHERE "Codigo" = 'x' OR '1'='1'` y da «Filas: 2 de 2: el valor entró al SQL como condición».

**Q, F-1 y F-2: las dos funciones.**
- **Q** (L333-L339): `SqlQuery<decimal>($"""SELECT area_bacheada_m2({tramoId}) AS "Value" """).SingleAsync()`; EF compone encima (`SELECT s."Value" FROM (…) AS s LIMIT 2`) y da 2.70 m², lo mismo que la suma con LINQ.
- **F-1** (L341-L348): `FromSql($"SELECT * FROM bacheos_de_tramo({tramoId})")` sobre la entidad sin clave `BacheoDeTramo`, con un `Where` encima. El SQL enviado: `SELECT c."AreaM2", c."Estado", c."ProgresivaKm" FROM (SELECT * FROM bacheos_de_tramo(@p0)) AS c WHERE c."AreaM2" > 1.0 ORDER BY c."ProgresivaKm"`; «Entradas que sigue el contexto: 0».
- **F-2** (L350-L356): con `HasDbFunction`, el `Select` llega como `SELECT t."ProgresivaOrigenKm", area_bacheada_m2(t."Id") AS "Area" FROM "Tramos" AS t …`. La configuración, en `ContrasteDbContext.cs` L56-L62:

```csharp
modelo.Entity<BacheoDeTramo>(e =>
{
    e.HasNoKey();
    e.ToTable("BacheosDeTramo", t => t.ExcludeFromMigrations());   // medido en la fila 14 de EJ-N2.15
});
modelo.HasDbFunction(typeof(ContrasteDbContext).GetMethod(nameof(AreaBacheadaM2), [typeof(Guid)])!)
    .HasName("area_bacheada_m2");
```

El método `AreaBacheadaM2` lanza `NotSupportedException` si se llama fuera de una consulta (`ContrasteDbContext.cs` L20-L22): sólo existe para que EF lo traduzca.

**P-OUT: el parámetro `INOUT`.** El programa tiene dos formas, en orden fijo, y corrió la primera (`EJ-N2.17/SALIDA.md` L257, L358-L365): `SqlQuery<CantidadDeBacheos>($"CALL contar_bacheos_de_tramo({tramoId}, NULL)").ToListAsync()`, con `NULL` en el lugar del `INOUT`, devuelve una fila con la columna `cantidad` («cantidad=2»), que se lee con `[Column("cantidad")]` (`SqlPropioConEf.cs` L234-L238) y sin componer. La segunda forma, un `NpgsqlParameter` con `Direction = InputOutput` en `ExecuteSqlRaw`, no hizo falta: SIN VERIFICAR. Tampoco se corrió un `SqlQuery` compuesto sobre un `CALL` (`SALIDA.md` L259).

**Las comprobaciones fallan cuando deben.** En una copia, con D-EF sin transacción y D-EF-1 con ella, `FromSqlRaw` y `+` en INY y las tres funciones alteradas: «Comprobaciones en rojo: 8», código de salida 1 (`EJ-N2.17/SALIDA.md` L247). El programa emite nueve: la de D-EF con el código libre es de control, da bien con la transacción y sin ella, y no separa D-EF de D-EF-1; los separa el código repetido (misma línea). Lo de antes sigue andando: `-- A B C B-1 B-2 C-1 D` da la «Salida completa» publicada (L246).

**EJ-N2.15 (ver [T-N2.7.3](#t-n2-7-3)), filas 14 y 15, con su migración.** Dónde: `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/SALIDA.md`, «Cuarta corrida» (L1838-L2242; 2026-12-16; EF Core 10.0.12 con Npgsql 10.0.3, y 10.0.16 con 10.0.4). Cada fila tiene su contexto en `src/EJ-N2.15.Anexo.Mapeos/Filas/` y una migración `Inicial` a la que se agregó a mano el `migrationBuilder.Sql` que crea la función en `Up` y la borra en `Down` (`Migraciones/Fila14/20261216163400_Inicial.cs` L52 y L65; `Fila15/20261216163402_Inicial.cs` L51 y L64). La hoja compañera HC-01E muestra las filas 14 y 15 completas: para cada una, la configuración, lo que queda en la base, la consulta que la usa y el SQL que sale ([HC-01E-pantalla.png](HC-01E-pantalla.png), en el [anexo de mapeos](#anexo-mapeos)).

- **La falla provocada (paso 24, L2088-L2114):** con sólo `HasNoKey()`, `dotnet ef migrations add` genera `migrationBuilder.CreateTable(name: "BacheosDeTramo", …)` con sus tres columnas: la clase de lectura gana una tabla que nadie va a llenar. Con `.ToTable("BacheosDeTramo", t => t.ExcludeFromMigrations())` la migración crea `Tramos`, `Bacheos` y la función, y en la base quedan «tablas "BacheosDeTramo" en la base: 0» (L2000).
- **La fila 15:** `HasDbFunction(…).HasName("area_bacheada_m2")` traduce el `Select` a `SELECT t."Codigo", area_bacheada_m2(t."Id") AS "AreaM2" FROM "Tramos" AS t`; un tramo sin bacheos da 0, por el `coalesce` de la función (L1870).
- **Las pruebas:** 17 de 17 (L1852), entre ellas `La_migracion_crea_la_funcion_y_ninguna_tabla_para_una_entidad_sin_clave`, que se pone en rojo si cambia el nombre de la función (L1858-L1859). La prueba de la migración y el modelo **no ve** que se quite `ExcludeFromMigrations` después de generar la migración: siguen 15 de 15 (paso 25, L1857), y el motivo no se midió. Lo ve la de la función, que mira también el modelo de diseño (`IDesignTimeModel`): quitarlo da 1 de 17 en rojo (paso 35, L2324-L2328).

**EJ-N2.19, paso 8** (`SALIDA.md`, pasos 8b a 8e): la función y el procedimiento de la base heredada, que el *scaffold* no lee, se reponen en la línea base con `migrationBuilder.Sql`. El detalle, en [T-N2.8.5](#t-n2-8-5).

#### 5. Preguntas guía

- Guardaste un bacheo con `SaveChangesAsync` y después el `CALL` falló: ¿qué quedó en la base si no abriste una transacción antes, y qué si la abriste?
  - *Pista:* el bloque «¿quedan los dos en la misma transacción?» de [T-N2.7.6, parte 2](#t-n2-7-6) y D-EF frente a D-EF-1 en la parte 4.
- La base deshizo todo, pero seguís usando el mismo contexto: ¿qué cree el contexto del bacheo que guardaste, y qué hacés con él?
  - *Pista:* las líneas `Unchanged` y `Detached` de D-EF en [T-N2.7.6, parte 4](#t-n2-7-6).
- El código de un tramo llega de un formulario: ¿cómo lo ponés en el SQL para que `x' OR '1'='1` no devuelva todas las filas, y por qué no alcanza con que compile sin avisos?
  - *Pista:* el bloque «¿Por qué `$"… {codigo}"` es seguro…?» de [T-N2.7.6, parte 2](#t-n2-7-6) y la variante INY.
- Tenés que leer las filas de una función de la base: ¿entidad sin clave o `SqlQuery<T>`? ¿Qué te pide la primera en la migración?
  - *Pista:* el bloque «¿Cómo leo una función de la base…?» de [T-N2.7.6, parte 2](#t-n2-7-6), F-1 y la fila 14 de EJ-N2.15.
- Pasaste una validación del alta a un procedimiento: ¿qué regla quedó escrita dos veces, y quién la saltea?
  - *Pista:* la fila E3 de [T-N2.7.6, parte 3](#t-n2-7-6) y la tabla de tres lugares de [T-N2.9.3](#t-n2-9-3).
- ¿Cuándo no aplica? Cuando LINQ alcanza: el SQL propio el compilador no lo revisa contra el modelo. Y cuando la regla es del dominio ([T-N1.4.1](#t-n1-4-1)).
  - *Pista:* el resumen de [T-N2.7.6, parte 1](#t-n2-7-6) y el bloque «¿Qué método uso…?» de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `FromSqlRaw("… WHERE \"Codigo\" = '" + codigo + "'")` con un código que llega de afuera | `FromSql($"… WHERE \"Codigo\" = {codigo}")`: el registro muestra `@p0` |
| `SaveChangesAsync` y después `ExecuteSqlAsync($"CALL …")`, sin transacción común | `BeginTransactionAsync` antes de los dos y `CommitAsync` después; captura de la base tras un fallo provocado |
| Después de un fallo, el mismo contexto sigue en uso | El contexto se descarta (o `ChangeTracker.Clear`) y se vuelve a leer |
| Una regla nueva del alta, en un procedimiento | La regla en el dominio ([T-N1.4.1](#t-n1-4-1)) |
| Una entidad sin clave con sólo `HasNoKey()` y la migración sin leer | `ToTable(…, t => t.ExcludeFromMigrations())` y la migración leída: ningún `CreateTable` para la clase de lectura |
| La función que usa la aplicación se crea a mano en la base | La crea una migración con `migrationBuilder.Sql`, con su `DROP` en `Down` |

**No es malo, y se dice:** un `ExecuteSqlRaw` con un texto armado sólo con constantes, como la prueba de QGIS de [T-N2.2.2](#t-n2-2-2): no recibe nada de afuera.

**Antipatrones.** Confiar en que el analizador avise ante SQL armado: con `+` no avisó (`EJ-N2.17/SALIDA.md` L246); un procedimiento que confirma por dentro llamado desde una transacción; esconder en la base una regla del dominio.

**Puntos clave.**
- `FromSql` para entidades, `SqlQuery<T>` para un valor o un tipo suelto, `ExecuteSql` para una orden sin filas.
- El texto interpolado viaja como parámetro; el armado a mano, no.
- `ExecuteSql` no abre transacción: para que el `CALL` y `SaveChangesAsync` vayan juntos, se abre antes.
- En PostgreSQL lo que devuelve filas es una función; un procedimiento devuelve, como mucho, la fila de sus parámetros de salida.
- La función y el procedimiento que usa la aplicación los crea una migración.

#### 7. Anexo

La tabla del tema, una fila por objeto de la base que usa la aplicación:

| Objeto de la base | Cómo se llama desde EF Core | Qué devuelve | Quién lo crea |
| --- | --- | --- | --- |
| Función que devuelve filas (`RETURNS TABLE`) | `FromSql` sobre una entidad sin clave (se compone), o `SqlQuery<T>` | Filas | Una migración con `migrationBuilder.Sql` |
| Función escalar | `SqlQuery<T>` con la columna `Value`, o `HasDbFunction` dentro de LINQ | Un valor | Una migración con `migrationBuilder.Sql` |
| Procedimiento sin parámetros de salida | `ExecuteSql($"CALL …")`, en la transacción del contexto si hace falta | Un entero, que el ejemplo no lee | Una migración con `migrationBuilder.Sql` |
| Procedimiento con `INOUT` u `OUT` | `SqlQuery<T>($"CALL …(…, NULL)")`, sin componer | Una fila con los parámetros de salida | Una migración con `migrationBuilder.Sql` |
| Lo que trae una base heredada | Lo mismo, según su tipo | — | El *scaffold* no lo lee: se repone en la línea base ([T-N2.8.5](#t-n2-8-5)) |

**Recuadro · SQL Server (de la fuente, no corrido).** La diferencia que más pesa para quien viene de ahí: en SQL Server un procedimiento devuelve filas, y se lee con `FromSql` y `EXECUTE`, sin componer encima: «SQL Server doesn't allow composing over stored procedure calls, so any attempt to apply additional query operators to such a call will result in invalid SQL. Use AsEnumerable or AsAsyncEnumerable right after FromSql» ([*SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries)). El ejemplo oficial: `FromSql($"EXECUTE dbo.GetMostPopularBlogsForUser @filterByUser={user}")` (misma página). En PostgreSQL, en cambio, lo que devuelve filas es una función, y sobre ella sí se compone (F-1). Los parámetros de salida de T-SQL llevan `OUTPUT` en la definición y en la llamada; de `OUTPUT`, la página dice: «Specifies that the module or command string returns a parameter. The matching parameter… must also have been created by using the keyword OUTPUT» ([Microsoft Learn, *EXECUTE (Transact-SQL)*](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/execute-transact-sql), consultada el 2026-12-16). Cómo se lee ese parámetro con un `SqlParameter` y `Direction = Output` desde `ExecuteSql`: SIN VERIFICAR (la documentación oficial de EF Core no lo muestra, y no se corrió).

**Sólo se nombran:** `ToSqlQuery`, las vistas ([T-N2.8.5](#t-n2-8-5)) y el mapeo de `SaveChanges` a procedimientos (en Npgsql, PostgreSQL 14 o más «for output parameters», [notas de EF Core 7.0](https://www.npgsql.org/efcore/release-notes/7.0.html)).

**Lista de verificación.**
- [ ] Ningún texto SQL se arma con `+` o con interpolación propia a partir de un dato de afuera; cada `…Raw` tiene un comentario que dice de dónde vienen sus valores.
- [ ] Si un alta usa `SaveChangesAsync` y un `CALL`, los dos están dentro de un `BeginTransactionAsync` … `CommitAsync`, y hay una captura de la base tras un fallo provocado en el `CALL`.
- [ ] El procedimiento llamado dentro de esa transacción no tiene `COMMIT` ni `ROLLBACK`.
- [ ] Después de un fallo, el contexto no se reutiliza.
- [ ] Cada entidad sin clave tiene `ExcludeFromMigrations` (o equivalente) y la migración generada no le crea tabla.
- [ ] Cada función o procedimiento que usa la aplicación tiene su `migrationBuilder.Sql` en `Up` y su `DROP` en `Down`.

**Fuentes.** Todas consultadas el 2026-12-16.
- Microsoft Learn: [*SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries) (actualizada el 2026-11-04); [*ExecuteSql*](https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.relationaldatabasefacadeextensions.executesql); [*Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions); [*Keyless Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/keyless-entity-types); [*Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/entity-types); [*User-defined function mapping*](https://learn.microsoft.com/en-us/ef/core/querying/user-defined-function-mapping); [*What's New in EF Core 7.0*](https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-7.0/whatsnew); [*EXECUTE (Transact-SQL)*](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/execute-transact-sql).
- PostgreSQL 18: [*User-Defined Procedures*](https://www.postgresql.org/docs/18/xproc.html), [*CALL*](https://www.postgresql.org/docs/18/sql-call.html). Npgsql: [*Basic usage*](https://www.npgsql.org/doc/basic-usage.html), [*EF Core 7.0 release notes*](https://www.npgsql.org/efcore/release-notes/7.0.html).
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/` (revisión `aa7a889`; `SALIDA.md`, «SQL propio desde EF», L230-L365, 2026-12-16; `Base/esquema.sql` L69-L93; `Application/SqlPropioConEf.cs`; `Infrastructure/Ef/ContrasteDbContext.cs` L20-L22 y L56-L62); `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` (revisión `aa7a889`; `SALIDA.md`, «Cuarta corrida», L1838-L2242, 2026-12-16, y «Quinta corrida», L2244-L2361, 2026-12-17); `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` (revisión `aa7a889`; `SALIDA.md`, pasos 8b a 8e).
