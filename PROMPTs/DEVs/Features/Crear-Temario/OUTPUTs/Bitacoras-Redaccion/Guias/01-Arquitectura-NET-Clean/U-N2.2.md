<a id="u-n2-2"></a>
## U-N2.2 PostgreSQL con PostGIS desde .NET

Marca PPS: esencial (el proveedor y la cuenta de la aplicación) · complementario (las cuentas de técnico y de consulta; la geometría)

**Qué es.** En [U-N2.1](#u-n2-1) el tramo quedó mapeado a tablas, y la segunda parte de su ejemplo ya corre contra PostgreSQL. Este capítulo explica qué hubo que cambiar para eso y qué falta para el motor del organismo: PostgreSQL con PostGIS, la extensión que le agrega a PostgreSQL columnas y funciones geográficas. Son tres preguntas. Qué paquete y qué línea eligen el motor sin que Domain ni Application se enteren. Con qué cuenta de la base escribe cada vía (la aplicación, QGIS y quien sólo consulta), y qué no le dejás hacer a cada una. Y qué hace falta para que la base guarde la línea del tramo y la mida. Qué sistema de referencia de coordenadas (SRC) usa el proyecto, y por qué, no se decide aquí: se trata en [T-N9.2.3](#t-n9-2-3)<!-- etapa 6 -->, del complemento de Mapas.

**Para quién.** El practicante que lleva el alta del tramo (E1) a la base real del proyecto, y el que tiene que demostrar que el sistema levanta desde cero en otra computadora (E4), porque ahí la base ya no es la de su máquina. Las cuentas por vía son del perfil C del Plan de Trabajo (acceso y trazabilidad); la geometría, del perfil A (red, mapa y respaldo), y la usa el técnico que corrige la línea desde QGIS (E3). Cubre el alcance del compromiso y prepara el Bloque 1 (contexto C3; [incrementos](#mr-incrementos)). Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Conectar la aplicación a PostgreSQL cambiando un paquete y una línea de Infrastructure; escribir la tabla vía × permiso de las tres cuentas de la base, con la cuenta de la aplicación probada contra la base; y declarar la columna de la línea del tramo con su tipo y su sistema de referencia, y medir su largo en metros. Se comprueba reproduciendo los pasos 3, 4, 6 y 9 de EJ-N2.10 contra su `SALIDA.md`, con la tabla vía × permiso como evidencia (el [temario de las guías](#mr-fuentes)<!-- etapa 6 -->)<!-- etapa 6: ART §5.1.3, ficha de U-N2.2 --> y con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS: «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»<!-- etapa 6: PA:L239 -->.

**Qué hay que saber antes.**
- [U-N2.1](#u-n2-1) (esta guía): el modelo, el contexto `TramosDbContext`, las configuraciones y los adaptadores del tramo, y la apertura de [U-N2.7](#u-n2-7) que se lee dentro de ella.
- [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno, «Contenedores, imágenes, volúmenes»), en especial [T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->, la imagen de PostGIS: cómo se levanta la base en un contenedor. Este capítulo la usa y no lo vuelve a explicar.
- Qué es un usuario de una base de datos y qué es un permiso sobre una tabla: se da por sabido; ninguna unidad del temario lo enseña (deuda anotada para el temario). Lo mínimo se define en [T-N2.2.2](#t-n2-2-2).
- Los datos del caso (zona 1, ruta `RN9999`, tramo `RN99990020`) y la matriz nivel × operación se dan hechos en `Caso-De-Estudio.md` (§3.1 y §6).

**Ejemplo base: EJ-N2.10, la línea del tramo en PostgreSQL con PostGIS.** Atraviesa el capítulo: [T-N2.2.1](#t-n2-2-1) usa lo que hereda de EJ-N2.7, [T-N2.2.2](#t-n2-2-2) su sonda de permisos y [T-N2.2.3](#t-n2-2-3) la geometría.
- **Estado:** AC, construido y corrido el 2026-12-09, con `SALIDA.md`.
- **Qué demuestra:** el paquete y la llamada que suman la geometría al proveedor de PostgreSQL; la migración que pide la extensión PostGIS y agrega la columna; la línea que carga QGIS y la aplicación lee; el largo en grados y en metros; lo que la columna rechaza; y qué puede hacer con la línea una cuenta de la aplicación con permisos por columna.
- **Precondiciones:** la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403` (el SDK de `global.json`) y una base `postgis/postgis:18-3.7` en un contenedor; los paquetes de `Directory.Packages.props` de la raíz del repo; la herramienta local `dotnet-ef` 10.0.12.
- **Resultado esperado:** 62 pruebas en verde sin base (36 en Domain, 8 en Application, 16 en Infrastructure y 2 en WebAPI) y 75 con la base levantada (36, 8, 29 y 2); dos fallas provocadas sin base (el proveedor sin la llamada de la geometría y la prueba de referencias del Domain sin su excepción) y tres contra la base (un punto, una línea de otro sistema y la cuenta de la aplicación sin permiso).
- **Es una copia que crece:** la carpeta es la de EJ-N2.7 completo, el ejemplo base de [U-N2.1](#u-n2-1) (modelo, proveedor y migración `Inicial`), más la geometría. Las pruebas de EJ-N2.7 que contaban una migración ahora cuentan dos.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.10-Geometria-Tramo/` del repositorio de guías, con `README.md` y `SALIDA.md` (pasos 1 a 10), corrida del 2026-12-09 con el SDK 10.0.403 (digest `sha256:212fe4cb…e61e`) y `postgis/postgis:18-3.7` (digest `sha256:d15ce495…3f21269`: PostgreSQL 18.7, PostGIS 3.7.0, PROJ 9.9.0); revisión `aa7a889`.

```mermaid
flowchart LR
  D[Domain<br/>Tramo.Geometria: LineString?] -->|paquete| NTS[NetTopologySuite 2.6.0]
  I[Infrastructure<br/>UseNpgsql + UseNetTopologySuite<br/>HasColumnType] --> A[Application] --> D
  I -->|Npgsql 10.0.3 y su complemento NTS| B[(PostgreSQL 18 con PostGIS 3.7<br/>Tramos.Geometria geometry LineString, 4326)]
  Q[QGIS, cuenta de técnico] -.->|escribe la línea| B
  C[Consulta] -.->|lee| B
```

Las flechas llenas son referencias de proyecto o de paquete: Infrastructure llega a Domain a través de Application; las punteadas, otras vías que llegan a la misma base sin pasar por el código.

Cómo se reproducen los pasos 3, 4, 6 y 9, desde la carpeta del ejemplo, adentro del contenedor del SDK (cómo se abren la base y el SDK está en `SALIDA.md`, «Qué se corrió»; allí las órdenes salen sin las comillas con que se escriben):

```bash
dotnet build EJ-N2.10-Geometria-Tramo.slnx                                   # paso 1
dotnet tool restore                                                         # paso 3
cat src/EJ-N2.10.Tramos.Infrastructure/Persistence/Migrations/*_Geometria.cs
dotnet ef migrations script Inicial Geometria --project src/EJ-N2.10.Tramos.Infrastructure --startup-project src/EJ-N2.10.Tramos.WebAPI --no-build   # paso 4
dotnet test tests/EJ-N2.10.Tramos.Infrastructure.Tests --no-build --filter "FullyQualifiedName~GeometriaSinBaseTests" --logger "console;verbosity=detailed"   # paso 6
dotnet ef database update --project src/EJ-N2.10.Tramos.Infrastructure --startup-project src/EJ-N2.10.Tramos.WebAPI --no-build   # paso 8: la base, con Inicial y Geometria
dotnet test tests/EJ-N2.10.Tramos.Infrastructure.Tests --no-build --filter "Category=Base&FullyQualifiedName~GeometriaTests" --logger "console;verbosity=detailed"   # paso 9, con la sonda
```

**Temas.** [T-N2.2.1 Proveedor de PostgreSQL](#t-n2-2-1) · [T-N2.2.2 Cuentas de base por vía](#t-n2-2-2) · [T-N2.2.3 Geometría persistida](#t-n2-2-3)

<a id="t-n2-2-1"></a>
### T-N2.2.1 Proveedor de PostgreSQL

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N2.7 (AC, segunda parte, con `SALIDA.md`; ver [U-N2.1](#u-n2-1)); EJ-N2.6 (E, fragmento de lectura de una guía pública, no ejecutable; sin salida); EJ-N2.10 (AC, con `SALIDA.md`; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir qué paquete y qué línea eligen el motor de la base, en qué proyecto van, y qué capas no se enteran del cambio.

**Qué se necesita.** El contexto y las configuraciones de [T-N2.1.1](#t-n2-1-1), el método `AddInfrastructure` y el `Program.cs` de [U-N1.3](#u-n1-3)<!-- etapa 6 -->.

EF Core ([U-N2.1](#u-n2-1)) no sabe hablar con ningún motor por sí sola: el motor lo pone un paquete aparte. El laboratorio de la guía de arquitectura usa SQLite, un motor en un archivo (`options.UseSqlite(connectionString)`: EJ-N1.3, en [T-N1.10.3](#t-n1-10-3)); el organismo usa PostgreSQL. Pasar de uno a otro es cambiar un paquete en Infrastructure y la línea que registra el contexto. Domain y Application no se tocan, y el caso de uso del alta corre igual contra PostgreSQL. Esta sección muestra ese cambio y la versión que se fija, que tiene una excepción declarada.

#### 2. Definición

**¿Qué paquete cambio para que el mismo modelo se guarde en el motor del organismo?**

**Respuesta: el proveedor de base de datos; para PostgreSQL, el paquete `Npgsql.EntityFrameworkCore.PostgreSQL` y su llamada `UseNpgsql`.**

Resuelve que el mismo modelo se guarde en otro motor sin cambiar las entidades: el proveedor traduce el modelo a tablas y columnas de PostgreSQL (`uuid`, `numeric(9,3)`, `character varying`) y escribe el SQL con su sintaxis. Se elige al armar las opciones del contexto, en una sola línea de Infrastructure. Debajo usa el controlador ADO.NET `Npgsql` (ADO.NET es la forma básica de .NET de abrir una conexión, mandar SQL y leer filas; un controlador la implementa para un motor), que llega solo, como dependencia (EJ-N2.7, `SALIDA.md`, paso 9). **Qué no es:** no es PostGIS. PostGIS es una extensión que vive en la base y le suma tipos y funciones geográficas; el proveedor la usa si se le agrega su complemento de geometría, que es de [T-N2.2.3](#t-n2-2-3). Tampoco es el controlador `Npgsql` solo: con él se escribe SQL a mano, como el DAO de [U-N2.9](#u-n2-9). Ancla: EJ-N2.7, `SALIDA.md`, «Segunda parte · Lo que sirve a quien escribe».

**¿Dónde le digo al programa a qué servidor, a qué base y con qué usuario conectarse, sin escribirlo en el código?**

**Respuesta: en la cadena de conexión, que se lee de la configuración, por nombre (`ConnectionStrings:Tramos`), y en desarrollo llega por la variable de entorno `ConnectionStrings__Tramos`.**

Resuelve que la misma aplicación corra contra la base de tu máquina, la de una prueba o la de otra computadora (E4) sin recompilar, y que la clave no quede en el repositorio. **Qué no es:** no es el proveedor. El proveedor dice con qué motor se habla; la cadena, con qué servidor, qué base y qué cuenta. Cambiar la cadena no cambia el motor, y la cuenta que va adentro es la pregunta de [T-N2.2.2](#t-n2-2-2). Ancla: `src/EJ-N2.10.Tramos.WebAPI/Program.cs` y `DependencyInjection.cs` de EJ-N2.10.

Términos de apoyo: **proveedor de base de datos** (el paquete que conecta EF Core con un motor) **cadena de conexión** (el texto con servidor, puerto, base, usuario y clave), **ADO.NET** (definido aquí) y **LINQ** ([U-N1.0](#u-n1-0)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta y la consulta del tramo se guardan en PostgreSQL, el motor del organismo, con el mismo caso de uso | C3: el compromiso pide «pruebas contra base real» (Plan de Trabajo de la PPS)<!-- etapa 6: PC:L178 -->: una base en memoria no las cumple |
| E2 | El bacheo se guarda con el mismo proveedor, sin otra línea | No cambia: un solo proveedor para todo el modelo |
| E3 | QGIS no usa el proveedor: habla con PostgreSQL directo. El proveedor es sólo de la aplicación | El esquema que deja la migración es el mismo que QGIS ve |
| E4 | En otra computadora, la cadena llega por variable de entorno y el proveedor ya está en el código: no hay paso a mano | C3: la base va en un contenedor ([U-N6.2](#u-n6-2)<!-- etapa 6 -->) |
| E5 a E7 · No aplica | E5 y E6 son extensiones sin base propia en la guía 1; E7 es anterior al código | — |

En C1 no hay diferencia de código entre el desarrollo tradicional (B) y SDD (C) ([líneas](#mr-lineas)). Con B, la elección del motor sale del ADR que pide el Plan de Trabajo y de su tarea que pide «pruebas contra base real»; con C, la especificación nombra el motor y la tarea verifica que el proveedor sea el único lugar que lo nombra.

#### 4. Ejemplos concretos

**EJ-N2.7, segunda parte (AC, con `SALIDA.md`; ver [U-N2.1](#u-n2-1)).** Es el ejemplo base de U-N2.1; aquí se usa el paso 9, que muestra qué cambió con el proveedor. Dónde: `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, pasos 8 a 19, revisión `aa7a889`, capturado el 2026-12-09 con el SDK 10.0.403.

Cambia un paquete, en un solo proyecto. Así lo muestra `dotnet list … package` (paso 9):

```text
Project 'EJ-N2.7.Tramos.Domain' has the following package references
   [net10.0]: No packages were found for this framework.

Project 'EJ-N2.7.Tramos.Application' has the following package references
   [net10.0]: No packages were found for this framework.

Project 'EJ-N2.7.Tramos.Infrastructure' has the following package references
   [net10.0]:
   Top-level Package                               Requested   Resolved
   > Microsoft.EntityFrameworkCore                 10.0.12     10.0.12
   > Microsoft.EntityFrameworkCore.Relational      10.0.12     10.0.12
   > Npgsql.EntityFrameworkCore.PostgreSQL         10.0.3      10.0.3
```

Y cambia una línea. `grep -rn UseNpgsql src` la encuentra en un solo archivo, `DependencyInjection.cs:22`. `Program.cs` no nombra el motor: llama a `AddInfrastructure` con la cadena `Tramos`. El archivo completo, tal como queda en EJ-N2.10, que le suma la geometría en la misma línea ([T-N2.2.3](#t-n2-2-3)), es `src/EJ-N2.10.Tramos.Infrastructure/DependencyInjection.cs`:

```csharp
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Tramos.Application;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence;
using Tramos.Infrastructure.Persistence.Consultas;
using Tramos.Infrastructure.Persistence.Repositories;

namespace Tramos.Infrastructure;

/// <summary>
/// Lo que Infrastructure le aporta al contenedor de dependencias: el contexto, con su base, y los adaptadores
/// de los puertos. Quien arranca la aplicación (Program.cs) llama a AddInfrastructure y no sabe nada más.
/// </summary>
public static class DependencyInjection
{
    public static IServiceCollection AddInfrastructure(this IServiceCollection services, string? cadenaDeConexion)
    {
        // El proveedor. Es la única línea que nombra el motor: el laboratorio decía UseSqlite; el motor del
        // organismo es PostgreSQL, y la línea pasa a ser UseNpgsql. Domain y Application no cambian.
        // Las opciones se arman la primera vez que alguien pide el contexto: sin cadena, el error sale ahí.
        // La geometría (EJ-N2.10): UseNetTopologySuite le suma al proveedor los tipos de NetTopologySuite,
        // como la LineString del tramo, y su traducción a las columnas y funciones de PostGIS.
        services.AddDbContext<TramosDbContext>(opciones => opciones.UseNpgsql(
            cadenaDeConexion ?? throw new InvalidOperationException(
                "Falta la cadena de conexión «Tramos» (variable de entorno ConnectionStrings__Tramos)."),
            npgsql => npgsql.UseNetTopologySuite()));

        // Un contexto por ámbito (por pedido), y los adaptadores con el mismo ciclo de vida.
        services.AddScoped<ITramoRepository, TramoRepository>();
        services.AddScoped<IConsultaDeRutas, ConsultaDeRutas>();
        services.AddScoped<IUnidadDeTrabajo, UnidadDeTrabajo>();

        return services;
    }
}
```

Y el `Program.cs` de la WebAPI, completo hasta `Build`:

```csharp
using Tramos.Infrastructure;

var builder = WebApplication.CreateBuilder(args);

// La base: la cadena de conexión «Tramos» sale de la configuración (en desarrollo, de la variable de entorno
// ConnectionStrings__Tramos; nunca del repositorio). Program.cs no nombra el motor: lo elige AddInfrastructure.
builder.Services.AddInfrastructure(builder.Configuration.GetConnectionString("Tramos"));

var app = builder.Build();
```

Que el proveedor es el que dice ser lo confirma `dotnet ef dbcontext info`, que arranca la WebAPI y le pide el contexto: `Provider name: Npgsql.EntityFrameworkCore.PostgreSQL` y `Database name: tramos` (EJ-N2.7, paso 11). Y que el caso de uso no cambió lo muestra el alta: con los adaptadores reales, la aplicación pregunta si la ruta existe, si el código ya está, y manda un `INSERT` (paso 17). Si falta la variable, `AddInfrastructure` lanza la excepción del código de arriba al pedir el contexto; esa corrida no se capturó: SIN VERIFICAR.

**La versión que se fija, con su excepción.** Las versiones están en `Directory.Packages.props`, en la raíz del repositorio de guías: EF Core 10.0.12 con `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3. El archivo lo explica así: «Npgsql 10.0.3 es la excepción declarada de §3.1 (la 10.0.4 pide EF Core 10.0.15 o más)». La regla del temario<!-- etapa 6: ART §3.1, «Versiones» --> fija la versión de referencia, la que usan los laboratorios, y deja entrar la vigente sólo con una corrida que la pruebe. EF Core tiene referencia, 10.0.12; el proveedor no la tiene, y sin referencia se fijaría su vigente, 10.0.4. Aquí se fija la anterior porque la vigente pide EF Core 10.0.15 o más, y la referencia de EF Core no sube sin una corrida (el temario de las guías)<!-- etapa 6: ART §5.1.3, tabla «Versiones», fila del proveedor -->. EJ-N2.15 corre el anexo de mapeos con las dos combinaciones (su `SALIDA.md`, pasos 7 y 8; el ejemplo es de [T-N2.7.3](#t-n2-7-3)).

**Una trampa de versiones que se ve en el paso 9.** El proveedor pide `Microsoft.EntityFrameworkCore.Relational` «10.0.4 o más» (comentario de `Directory.Packages.props`, con la fuente en nuget.org), y NuGet, el gestor de paquetes de .NET, toma la mínima que cumple: «The lowest applicable version rule restores the lowest possible version of a package as defined by its dependencies» (Microsoft Learn, *NuGet Package Dependency Resolution*). La sonda lo confirma: sin la referencia directa, `Relational` queda en 10.0.4 en Infrastructure y en sus pruebas, con EF Core en 10.0.12, y en la WebAPI queda en 10.0.12, porque ahí lo trae `Microsoft.EntityFrameworkCore.Design`. La trampa es que no avisa: la solución compila con 0 avisos y las 67 pruebas pasan, con dos versiones de `Relational` en la misma solución (EJ-N2.7, `SALIDA.md`, paso 21). Por eso Infrastructure lo referencia directo, y el paso 9 lo muestra en 10.0.12, igual que EF Core.

**EJ-N2.6 (E, fragmento de lectura, no ejecutable; sin salida).** En la guía de API REST de Lab-Documentos, una prueba de integración levanta la aplicación entera y le cambia la base por una de prueba, también PostgreSQL, en una sola línea: `servicios.AddDbContext<ContextoDeSalas>(o => o.UseNpgsql(CadenaDeConexionDePrueba));` (`Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Pruebas-de-API.md:L263`, repositorio público, revisión `19fa5b9`; el archivo cambió por última vez en `82b2fe1`). Es un fragmento de una fábrica de pruebas sintética, sobre reservas de salas, que no compila sola: no se corre y no tiene salida. Muestra lo mismo desde otro lado: el proveedor y la cadena se eligen donde se arman los servicios, y el modelo no cambia. Cómo se escribe esa prueba es de [U-N5.4](#u-n5-4)<!-- etapa 6 -->, en la guía 2.

#### 5. Preguntas guía

- ¿Qué pieza le enseña a EF Core a hablar con un motor concreto, a traducir sus tipos y a escribir su SQL? ¿Y qué pieza, debajo de ella, abre la conexión y manda ese SQL?
  - *Pista:* el primer concepto de [T-N2.2.1, parte 2](#t-n2-2-1); qué hay debajo del proveedor, en la salida del paso 9, en la parte 4.
- Te piden pasar EJ-N2.7 de PostgreSQL a otro motor. ¿Qué archivos abrís y cuáles no? Comprobalo con `dotnet list … package` en cada proyecto y `grep -rn UseNpgsql src`.
  - *Pista:* la salida del paso 9 de EJ-N2.7, en [T-N2.2.1, parte 4](#t-n2-2-1): paquetes por proyecto y la única línea que nombra el motor.
- ¿Qué capa no se entera del cambio de motor, y cómo lo comprobás sin leer el código? (La salida del paso 9 tiene la respuesta.)
  - *Pista:* la salida del paso 9, proyecto por proyecto, en [T-N2.2.1, parte 4](#t-n2-2-1).
- En una revisión, alguien sube `Npgsql.EntityFrameworkCore.PostgreSQL` a 10.0.4 y deja EF Core en 10.0.12. ¿Qué te dice `Directory.Packages.props` que va a pasar, y qué corrida pedís antes de aceptarlo?
  - *Pista:* «La versión que se fija, con su excepción» y «Una trampa de versiones que se ve en el paso 9», en [T-N2.2.1, parte 4](#t-n2-2-1).
- La cadena de conexión de un compañero tiene la clave escrita en `appsettings.json`, dentro del repositorio. ¿Dónde la mueve y cómo la lee el programa?
  - *Pista:* el segundo concepto de [T-N2.2.1, parte 2](#t-n2-2-1).
- ¿Cuándo no aplica? Cuando quien escribe no es EF Core: QGIS habla con PostgreSQL directo, y el DAO de [U-N2.9](#u-n2-9) usa el controlador `Npgsql` sin proveedor. Tampoco cuando la prueba no necesita base: las de Domain y Application corren sin proveedor.
  - *Pista:* las pruebas que no piden base, paso 10 de EJ-N2.7 (`SALIDA.md`), y el DAO de [U-N2.9](#u-n2-9).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `UseNpgsql` en `Program.cs`, y `Program.cs` referencia el paquete de Npgsql | `UseNpgsql` dentro de `AddInfrastructure`; `Program.cs` sólo pasa la cadena |
| El paquete del proveedor en Domain «para que la entidad sepa guardar» | Domain y Application sin paquetes; el proveedor sólo en Infrastructure (paso 9) |
| La cadena con la clave en un archivo del repositorio | La cadena por variable de entorno; en el repositorio, sólo su nombre |
| Versiones distintas de EF Core y `Relational` en la misma solución | `Relational` referenciado directo, en la misma versión que EF Core |

**Antipatrones.** Llamar a `UseNpgsql` en dos lugares (el de la aplicación y uno «de prueba» en el código de producción); subir el proveedor sin subir EF Core, o al revés, sin una corrida; usar el proveedor en memoria como si fuera la base real, cuando el compromiso pide pruebas contra base real.

**Puntos clave.**
- El motor se elige con un paquete y una línea, los dos en Infrastructure.
- Domain y Application no cambian: el caso de uso del alta corre igual contra PostgreSQL.
- La cadena de conexión viene de la configuración y no vive en el repositorio.
- La versión del proveedor se fija con su excepción declarada: 10.0.3 con EF Core 10.0.12.

#### 7. Anexo

Plantilla comentada del cambio de motor, en el `.csproj` de Infrastructure y en `AddInfrastructure`:

```xml
<!-- ¿Qué motor? El proveedor de ese motor, sin versión: la fija Directory.Packages.props. -->
<PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL" />
<!-- ¿El proveedor arrastra una versión vieja de Relational? Referenciarlo directo. -->
<PackageReference Include="Microsoft.EntityFrameworkCore.Relational" />
```

```csharp
// ¿Dónde se elige el motor? Aquí, y en ningún otro lugar.
// ¿De dónde sale la cadena? Del parámetro, que Program.cs lee de la configuración.
services.AddDbContext<TramosDbContext>(opciones => opciones.UseNpgsql(cadenaDeConexion));
```

| Campo | Pregunta que lo completa |
| --- | --- |
| El paquete del proveedor | ¿Qué motor usa el organismo, y qué paquete lo conecta con EF Core? |
| La versión | ¿Qué versión de EF Core pide el proveedor, y coincide con la que fija el repositorio? |
| La línea `Use…` | ¿En qué proyecto está, y es la única? |
| La cadena de conexión | ¿Cómo se llama, de dónde llega y qué cuenta lleva adentro ([T-N2.2.2](#t-n2-2-2))? |

**Lista de verificación.**
- [ ] `dotnet list … package` muestra el proveedor sólo en Infrastructure.
- [ ] `grep -rn UseNpgsql src` da una sola línea.
- [ ] `Program.cs` no nombra el motor.
- [ ] `dotnet ef dbcontext info` nombra el proveedor y la base esperados.
- [ ] La cadena no está en ningún archivo del repositorio.

**Fuentes.**
- Repositorio de guías, revisión `aa7a889`: `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md` (segunda parte, 2026-12-09); revisión `73a6603`: `Directory.Packages.props`.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.10-Geometria-Tramo/` (`DependencyInjection.cs`, `Program.cs`), revisión `aa7a889`.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Pruebas-de-API.md` y, del laboratorio de la guía de arquitectura, `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs`.
- Microsoft Learn, [*NuGet Package Dependency Resolution*](https://learn.microsoft.com/en-us/nuget/concepts/dependency-resolution), «Lowest applicable version», consultada el 2026-12-09.

<a id="t-n2-2-2"></a>
### T-N2.2.2 Cuentas de base por vía

Marca PPS: esencial (la cuenta de la aplicación) · complementario (las cuentas de técnico y de consulta) · Escenarios: E1, E3, E4 · Ejemplos: EJ-N2.10 (AC, con `SALIDA.md`, sonda de permisos del paso 9; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir, para cada vía que llega a la base, con qué cuenta entra y qué no le dejás hacer, y a comprobarlo contra la base con una cuenta de prueba.

**Qué se necesita.** El proveedor y la cadena de conexión de [T-N2.2.1](#t-n2-2-1); saber que QGIS escribe directo en la base ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->).

A la base del proyecto llegan tres vías: la aplicación (la API y el panel), el técnico desde QGIS y quien sólo consulta. Si las tres entran con el mismo usuario, cualquier error de una puede romper lo de las otras, y la base no puede decir quién hizo qué. El Plan de Trabajo de la PPS lo fija en una tabla de cuentas, y esta sección la convierte en permisos de PostgreSQL. La pregunta es dueña: [T-N3.6.2](#t-n3-6-2)<!-- etapa 6 --> la aplica a la identidad de la aplicación y [T-N9.3.2](#t-n9-3-2)<!-- etapa 6 --> a QGIS, y las dos la citan.

#### 2. Definición

**¿Con qué identidad escribe cada vía y qué no le dejo hacer?**

**Respuesta: una cuenta de la base por vía (aplicación, técnico, consulta), cada una con sólo los permisos que su vía necesita.**

Resuelve dos cosas. Que un error o un abuso de una vía no alcance lo que no le toca: el Plan dice que la cuenta de la aplicación «no toca geometría, no borra físicamente, no cambia estructura». Y que la base sepa qué vía hizo cada cambio, que es la base del autor de [U-N2.5](#u-n2-5). Una **cuenta de la base** (en PostgreSQL, un rol con permiso de ingreso) es el usuario con que un programa se conecta, el que va en la cadena de conexión; un **permiso** es lo que ese usuario puede hacer sobre una tabla: leer, insertar, cambiar o borrar. **Qué no es:** no es la autorización de la aplicación. Los niveles 1 y 2 (consulta y carga) son de las personas que usan el panel y la API, se comprueban en el servidor ([U-N3.4](#u-n3-4)<!-- etapa 6 -->) y no llegan a la base: todas las personas que usan la aplicación escriben con la misma cuenta, la de la aplicación. Tampoco es la cuenta del motor que crea las tablas: en esta guía, la migración la aplica otra cuenta, dueña del esquema (criterio de esta guía, que sale de «no cambia estructura»; el Plan no nombra esa cuenta). Ancla: tabla de cuentas del Plan de Trabajo de la PPS<!-- etapa 6: PA:L262 -->.

La tabla de cuentas del Plan, textual: «App (servicio): lee y escribe según nivel; no toca geometría, no borra físicamente, no cambia estructura. Técnico: alta de tramos, geometría, ruta y código; nada más. Consulta: lee todo; no modifica ni lee cuentas de la app. Contraseñas fuera del repo; matriz detallada en la tarea 4»<!-- etapa 6: PA:L262 -->.

**¿Cómo le niego a una vía una sola columna de una tabla en la que sí puede escribir?**

**Respuesta: con un permiso por columna: `GRANT INSERT (…)` o `GRANT UPDATE (…)` con la lista de columnas permitidas, sin la que se quiere proteger.**

Resuelve el «no toca geometría» sin partir la tabla del tramo: la aplicación escribe el código, la superficie y las progresivas, y la línea queda para QGIS. La documentación de PostgreSQL da la forma por columna, `GRANT { { SELECT | INSERT | UPDATE | REFERENCES } ( column_name [, ...] ) …} ON [ TABLE ] table_name …`, y avisa: «Granting the privilege at the table level and then revoking it for one column will not do what one might wish: the table-level grant is unaffected by a column-level operation» (documentación de PostgreSQL 18, *GRANT*; el ejemplo corre PostgreSQL 18.7). Es decir, se da la lista de columnas, no la tabla entera menos una. **Qué no es:** no es una restricción de la tabla (`CHECK`), que rechaza un valor para todas las vías, como la superficie de [T-N2.1.4](#t-n2-1-4); el permiso rechaza a una vía y deja pasar a otra.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo entra con la cuenta de la aplicación, que tiene que poder insertar la fila aunque no toque la línea | C3: en el compromiso, sólo la cuenta de la aplicación es esencial; su matriz de permisos es un entregable<!-- etapa 6: PC:L277 --> |
| E2 | El bacheo entra con la misma cuenta; su tabla lleva sus propios permisos | No cambia: una cuenta para toda la aplicación |
| E3 | El técnico entra desde QGIS con su cuenta y corrige la línea, la ruta y el código; la aplicación no puede pisarle la línea | C3: las cuentas de técnico y de consulta son de los Bloques<!-- etapa 6: PC:L277 -->; se conectan en [U-N9.3](#u-n9-3)<!-- etapa 6 --> |
| E4 | En otra computadora, las cuentas se crean con un script versionado, y sus claves llegan fuera del repositorio | Las cuentas tienen que existir antes de restaurar un volcado: sin ellas, la restauración termina bien y deja la base sin permisos (medido en EJ-N2.12, [T-N2.6.2](#t-n2-6-2)) |
| E5 a E7 · No aplica | E5 y E6 no tienen base propia en la guía 1; E7 es anterior al código | — |

En C1: con el desarrollo tradicional (B), la tabla vía × permiso sale de la matriz de permisos de la tarea 4 del Plan («Lista priorizada, plan con orden de integración, riesgos, métricas, matriz de permisos»)<!-- etapa 6: PA:L387 -->; con SDD (C), la tabla es parte de la especificación ([U-N8.2](#u-n8-2)<!-- etapa 6 -->, guía 5) y la tarea verifica cada celda con una prueba contra la base.

#### 4. Ejemplos concretos

**EJ-N2.10, la sonda de permisos (AC, con `SALIDA.md`; ver la apertura).** Precondiciones: la base migrada (`Inicial` y `Geometria`) y una cuenta de prueba, `app_tramos`, con usuario y clave ILUSTRATIVOS. Resultado esperado: la prueba `Sonda_de_permisos_la_cuenta_de_la_aplicacion_sin_permiso_sobre_la_linea`, en verde, con dos intentos. Dónde: `tests/EJ-N2.10.Tramos.Infrastructure.Tests/ConBase/GeometriaTests.cs` y `SALIDA.md`, paso 9.

El primer intento da a la cuenta de la aplicación lectura de todas las tablas, y alta y cambio sólo sobre las columnas sin la línea. Es el SQL que corre la prueba:

```sql
CREATE ROLE app_tramos LOGIN PASSWORD 'app_tramos_prueba';
GRANT SELECT ON ALL TABLES IN SCHEMA public TO app_tramos;
GRANT INSERT ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo"),
      UPDATE ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo")
  ON "Tramos" TO app_tramos;
```

Y el alta del tramo, con el caso de uso de siempre, falla (`SALIDA.md`, paso 9):

```text
SQL (falló)> INSERT INTO "Tramos" ("Id", "Codigo", "Geometria", "ProgresivaDestinoKm", "ProgresivaOrigenKm", "RutaCodigo", "Superficie")
     VALUES (@p0, @p1, @p2, @p3, @p4, @p5, @p6);
     ...
     @p2 = NULL
     ...
   DbUpdateException; la base respondió SqlState 42501: permission denied for table Tramos
```

**Por qué falla, aunque la línea va vacía.** El `INSERT` que arma EF Core nombra **todas** las columnas mapeadas, también `Geometria`, con `NULL`. La documentación de PostgreSQL lo dice así: «If a column list is specified, you only need `INSERT` privilege on the listed columns» (*INSERT*, versión 19); la lista que manda EF Core incluye `Geometria`, y la sonda muestra que el valor nulo no cambia nada. 42501 es `insufficient_privilege`, permiso insuficiente (PostgreSQL, apéndice A, *PostgreSQL Error Codes*); en Npgsql, la constante `PostgresErrorCodes.InsufficientPrivilege`, con la que la prueba lo comprueba.

El segundo intento le da el alta sobre todas las columnas y deja el cambio sin la línea (`GRANT INSERT ON "Tramos" TO app_tramos;`). Ahora el alta entra, con la línea en `NULL`, y la misma cuenta, cuando intenta cargar la línea con un `UPDATE`, recibe el mismo rechazo:

```text
   el alta entró, con la línea en NULL
   La misma cuenta intenta cargar la línea, con SQL:
   SqlState 42501: permission denied for table Tramos
```

**La prueba, para escribirla.** Va en la clase `GeometriaTests` de `tests/EJ-N2.10.Tramos.Infrastructure.Tests/ConBase/`, marcada `[Category("Base")]` y `[NonParallelizable]`, que lee la cadena de la variable `ConnectionStrings__TramosPruebas` y arma cada contexto con `Nuevo(conexion)`, el mismo `UseNpgsql` con `UseNetTopologySuite` de [T-N2.2.1](#t-n2-2-1); `BaseMigradaAsync` borra la base, la migra y siembra la zona 1 y la ruta `RN9999`, y `Linea` escribe en la salida de la prueba. Las constantes y los dos ayudantes que usa la sonda, tal como están en el archivo:

```csharp
private const string Codigo = "RN99990020";
private const string LineaWkt = "LINESTRING(-58.4 -34.6, -58.35 -34.62)";

// La cuenta de la aplicación de la sonda de permisos. Usuario y clave ILUSTRATIVOS, de la base de prueba.
private const string CuentaApp = "app_tramos";
private const string ClaveApp = "app_tramos_prueba";

/// <summary>El alta desde la aplicación, con el caso de uso: el tramo queda sin línea.</summary>
private async Task<Guid> AltaDesdeLaAplicacionAsync(string? conexion = null)
{
    await using var db = Nuevo(conexion);
    var handler = new AltaDeTramoHandler(new TramoRepository(db), new ConsultaDeRutas(db), new UnidadDeTrabajo(db));
    return await handler.Handle(new AltaDeTramoCommand(Codigo, Superficie.Pavimentada, 0m, 12.5m));
}

/// <summary>Lo que hace QGIS: escribe la línea directo en la tabla, con SQL, sin pasar por la aplicación.</summary>
private async Task<int> QgisCargaLaLineaAsync(string geometriaSql, string? conexion = null)
{
    // El texto se arma antes: los valores son constantes de la prueba, no datos de un usuario.
    var sql = $"UPDATE \"Tramos\" SET \"Geometria\" = {geometriaSql} WHERE \"Codigo\" = '{Codigo}'";
    await using var db = Nuevo(conexion);
    return await db.Database.ExecuteSqlRawAsync(sql);
}
```

El texto armado con `ExecuteSqlRawAsync` se tolera acá porque no entra nada de afuera: la geometría y el código son constantes de la prueba. Con un dato que llega de un usuario, el mismo armado abre la puerta a la inyección de SQL; las formas con parámetros (`ExecuteSql` con `{…}`) y cuándo hace falta la variante `…Raw` están en [T-N2.7.6](#t-n2-7-6).

Y la sonda completa (`GeometriaTests.cs:L245-L292`):

```csharp
[Test]
public async Task Sonda_de_permisos_la_cuenta_de_la_aplicacion_sin_permiso_sobre_la_linea()
{
    // La cuenta App «no toca geometría». Dos maneras de dárselo con permisos por columna, y qué hace EF Core.
    await BaseMigradaAsync();
    _sql.Mostrar = false;
    var deLaApp = new NpgsqlConnectionStringBuilder(_conexion) { Username = CuentaApp, Password = ClaveApp }.ConnectionString;
    var sinLinea = "\"Id\", \"Codigo\", \"Superficie\", \"ProgresivaOrigenKm\", \"ProgresivaDestinoKm\", \"RutaCodigo\"";

    await using (var db = Nuevo())
    {
        var crearCuenta = $"""
            DROP ROLE IF EXISTS {CuentaApp};
            CREATE ROLE {CuentaApp} LOGIN PASSWORD '{ClaveApp}';
            GRANT SELECT ON ALL TABLES IN SCHEMA public TO {CuentaApp};
            GRANT INSERT ({sinLinea}), UPDATE ({sinLinea}) ON "Tramos" TO {CuentaApp};
            """;
        await db.Database.ExecuteSqlRawAsync(crearCuenta);
    }
    Linea($"1. {CuentaApp}: INSERT y UPDATE en Tramos sólo sobre las columnas sin la línea. Alta con EF Core:");
    _sql.Mostrar = true;
    var sinInsert = Assert.ThrowsAsync<DbUpdateException>(() => AltaDesdeLaAplicacionAsync(deLaApp));
    var causa = sinInsert!.InnerException as PostgresException;
    Linea($"   {sinInsert.GetType().Name}; la base respondió SqlState {causa?.SqlState}: {causa?.MessageText}");

    _sql.Mostrar = false;
    await using (var db = Nuevo())
    {
        var insertarTodo = $"GRANT INSERT ON \"Tramos\" TO {CuentaApp};";
        await db.Database.ExecuteSqlRawAsync(insertarTodo);
    }
    Linea("");
    Linea($"2. {CuentaApp}: INSERT en todas las columnas; UPDATE, sin la línea. Alta con EF Core:");
    _sql.Mostrar = true;
    await AltaDesdeLaAplicacionAsync(deLaApp);
    _sql.Mostrar = false;
    Linea("   el alta entró, con la línea en NULL");
    Linea($"   La misma cuenta intenta cargar la línea, con SQL:");
    var sinUpdate = Assert.ThrowsAsync<PostgresException>(() =>
        QgisCargaLaLineaAsync($"ST_GeomFromText('{LineaWkt}', 4326)", deLaApp));
    Linea($"   SqlState {sinUpdate!.SqlState}: {sinUpdate.MessageText}");

    // Las conexiones de la cuenta quedan abiertas en el pool: se cierran para que otra prueba pueda borrar la base.
    NpgsqlConnection.ClearAllPools();

    Assert.That(causa?.SqlState, Is.EqualTo(PostgresErrorCodes.InsufficientPrivilege)); // 42501
    Assert.That(sinUpdate.SqlState, Is.EqualTo(PostgresErrorCodes.InsufficientPrivilege)); // 42501
}
```

`_sql` es el registro de SQL del ejemplo (`ConBase/RegistroDeSql.cs`, conectado en `Nuevo` con `LogTo`), que decide qué órdenes salen en la captura; no cambia lo que la prueba comprueba. Las órdenes de SQL de la sonda se arman con texto interpolado: el analizador de EF Core avisa (EF1002), y el archivo lo apaga con `#pragma warning disable EF1002` porque los valores son constantes de la prueba, nunca datos que llegan de afuera.

**Lo que la sonda deja abierto.** Con el segundo intento, la aplicación no puede cambiar la línea, pero sí podría escribirla al dar de alta, porque tiene el `INSERT` completo. El código de la aplicación no lo hace (`Tramo` no tiene ningún método que cambie la línea, [T-N2.2.3](#t-n2-2-3)), pero la base no lo impide. Cerrarlo del todo pide que EF Core no nombre la columna en el `INSERT`, o una regla en la base; ninguna de las dos se corrió: SIN VERIFICAR, y la decisión va al ADR de persistencia ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->). Tampoco se probaron el borrado físico ni el cambio de estructura de la cuenta de la aplicación, ni las cuentas de técnico y de consulta: SIN VERIFICAR.

**Una advertencia sobre los ejemplos.** En EJ-N2.7 y EJ-N2.10, la aplicación, `dotnet ef` y las pruebas se conectan con el usuario `postgres` de la imagen, que es el administrador de la base. Sirve para una base de prueba que se borra al terminar; no sirve para el proyecto. La separación de cuentas sólo la muestra la sonda.

**La tabla vía × permiso del caso**, el artefacto de esta sección, armada con la tabla de cuentas del Plan<!-- etapa 6: PA:L262 -->. Las celdas marcadas «medido» salieron de la sonda de EJ-N2.10; las demás son ILUSTRATIVAS: traducen el Plan y no se corrieron.

| Vía (cuenta) | Leer tramos | Alta de tramo | Cambiar código, superficie, progresivas | Cambiar la línea | Borrar filas | Cambiar la estructura |
| --- | --- | --- | --- | --- | --- | --- |
| Aplicación (`app`) | Sí | Sí, con todas las columnas (medido) | Sí (sin medir) | No: 42501 (medido) | No (SIN VERIFICAR) | No (SIN VERIFICAR) |
| Técnico (QGIS) | Sí | Sí | Código y ruta, sí; superficie y progresivas, no | Sí | No | No |
| Consulta | Sí, salvo las cuentas de la aplicación | No | No | No | No | No |
| Migración (dueña del esquema) | — | — | — | — | — | Sí: la usa `dotnet ef` y no la aplicación |

La fila de la migración no está en el Plan: es un criterio de esta guía, que sale de «no cambia estructura», y lo mismo valen las menciones a la dueña del esquema en las partes 5 y 6. Y la fila del técnico dice «superficie y progresivas, no» porque el Plan le da «alta de tramos, geometría, ruta y código; nada más».

#### 5. Preguntas guía

- ¿Qué no puede la cuenta de la aplicación, y por qué? Respondé con la tabla del Plan y con la salida de la sonda.
  - *Pista:* la tabla de cuentas del Plan, en [T-N2.2.2, parte 2](#t-n2-2-2), y la fila «Aplicación» de la tabla vía × permiso, en la parte 4.
- ¿Qué tabla ve QGIS, y con qué cuenta? ¿Qué pasa si el técnico entra con la cuenta de la aplicación?
  - *Pista:* la fila «Técnico (QGIS)» de la tabla vía × permiso, en [T-N2.2.2, parte 4](#t-n2-2-2), y el primer concepto de la parte 2.
- Le das a la cuenta de la aplicación `GRANT UPDATE ON "Tramos"` y después `REVOKE UPDATE ("Geometria")`. ¿Queda sin poder cambiar la línea? (La documentación de *GRANT* responde; probalo con la sonda.)
  - *Pista:* la cita de *GRANT* del segundo concepto de [T-N2.2.2, parte 2](#t-n2-2-2) y el primer intento de la sonda, en la parte 4; la orden de la sonda (paso 9), en la apertura de [U-N2.2](#u-n2-2).
- Una persona de nivel 1 (consulta) usa el panel. ¿Con qué cuenta de la base llega su pedido, y quién le impide dar de alta un tramo?
  - *Pista:* la tabla de cuentas del Plan, en [T-N2.2.2, parte 2](#t-n2-2-2) (la fila «App»); quién es la persona lo enseña [U-N3.3](#u-n3-3)<!-- etapa 6 -->.
- ¿Cuándo no aplica? Cuando hay una sola vía: una base que sólo usa la aplicación no necesita tres cuentas, aunque, con el criterio de esta guía, sigue necesitando una distinta de la dueña del esquema. Y no responde quién es la persona: eso es de la identidad ([U-N3.3](#u-n3-3)<!-- etapa 6 -->) y del autor ([U-N2.5](#u-n2-5)).
  - *Pista:* «Una advertencia sobre los ejemplos» y la fila de la migración de la tabla vía × permiso, en [T-N2.2.2, parte 4](#t-n2-2-2); la identidad, en [U-N3.3](#u-n3-3)<!-- etapa 6 -->.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Las tres vías con el usuario administrador | Una cuenta por vía, y otra, dueña del esquema, sólo para migrar (esta última, criterio de esta guía) |
| `GRANT ALL ON "Tramos"` y después `REVOKE` de una columna | `GRANT` con la lista de columnas permitidas |
| «La aplicación no toca la línea porque el código no tiene el método» | La base lo rechaza (42501), y una prueba con la cuenta de la aplicación lo muestra |
| Las claves de las cuentas en el script del repositorio | El script crea las cuentas; las claves llegan aparte (el Plan: «Contraseñas fuera del repo») |

**Antipatrones.** Confundir la cuenta de la base con el nivel del usuario y crear una cuenta de base por persona del panel; dar permisos por tabla y quitar por columna; probar los permisos sólo con el administrador, que los saltea todos; y, con el criterio de esta guía, dejar que la aplicación aplique sus propias migraciones al arrancar, con permiso de cambiar la estructura, que el Plan le niega («no cambia estructura»).

**Puntos clave.**
- Cada vía entra con su cuenta, y cada cuenta tiene sólo lo que su vía necesita.
- La cuenta de la base no es el nivel del usuario: todas las personas del panel escriben con la cuenta de la aplicación.
- EF Core nombra todas las columnas en el `INSERT`: el permiso por columna del alta tiene que incluirlas.
- Lo que la tabla vía × permiso dice se prueba contra la base, con la cuenta de cada vía. El Plan lo pide así: «integración contra PostgreSQL con PostGIS real, con la cuenta de cada vía, porque parte de las reglas viven en la base».<!-- etapa 6: PC:L237; también en la tarea 8, PC:L344 -->

#### 7. Anexo

Plantilla comentada de la tabla vía × permiso; se completa una fila por vía y una columna por operación que importe al caso.

| Campo | Pregunta que lo completa |
| --- | --- |
| Vía | ¿Quién llega a la base: la aplicación, una herramienta (QGIS), una persona que consulta, la migración? |
| Cuenta | ¿Con qué usuario de la base entra, y dónde está su clave (nunca en el repositorio)? |
| Tablas que lee | ¿Hay alguna tabla que esta vía no deba ver, como las cuentas de la aplicación? |
| Columnas que inserta | ¿El programa de esta vía nombra todas las columnas en el alta, como EF Core? |
| Columnas que cambia | ¿Qué columna le pertenece a otra vía (la línea, al técnico)? |
| Borrar y cambiar estructura | ¿Quién borra físicamente, si alguien lo hace, y quién aplica las migraciones? |
| Prueba | ¿Qué prueba, con esta cuenta, muestra el rechazo de cada «No»? |

Plantilla ILUSTRATIVA del script de cuentas, sin claves. De la cuenta de la aplicación, la sonda otorgó la lectura, el alta con todas las columnas y el cambio sin la línea (con una cuenta de otro nombre, con clave, y con `"Id"` también en la lista del cambio), y midió el alta y el rechazo del cambio de la línea; un cambio permitido no se corrió. El resto traduce la tabla de arriba y está SIN VERIFICAR:

```sql
-- ¿Qué vía? La aplicación. ¿Qué no toca? La línea, el borrado físico y la estructura.
CREATE ROLE app LOGIN;                                      -- la clave, aparte
GRANT SELECT ON ALL TABLES IN SCHEMA public TO app;
GRANT INSERT ON "Tramos" TO app;                            -- todas las columnas: EF Core las nombra
GRANT UPDATE ("Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo")
  ON "Tramos" TO app;                                       -- sin "Geometria"

-- ¿Qué vía? El técnico, desde QGIS. ¿Qué toca? Alta, línea, ruta y código.
CREATE ROLE tecnico LOGIN;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO tecnico;
GRANT INSERT ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo", "Geometria"),
      UPDATE ("Codigo", "RutaCodigo", "Geometria")
  ON "Tramos" TO tecnico;

-- ¿Qué vía? Consulta. ¿Qué toca? Nada: sólo lee.
CREATE ROLE consulta LOGIN;
GRANT SELECT ON "Zonas", "Rutas", "Tramos" TO consulta;
```

**Lista de verificación.**
- [ ] Cada vía tiene su cuenta, y ninguna es la dueña del esquema.
- [ ] Cada «No» de la tabla tiene una prueba con la cuenta de esa vía, como la sonda de EJ-N2.10 (el Plan: «con la cuenta de cada vía»)<!-- etapa 6: PC:L237 -->.
- [ ] Los permisos por columna dan la lista de columnas, no la tabla menos una.
- [ ] El alta de la aplicación funciona con su cuenta (EF Core nombra todas las columnas).
- [ ] Ninguna clave está en el repositorio.

**Fuentes.**
- PostgreSQL, [*GRANT*](https://www.postgresql.org/docs/18/sql-grant.html), [*INSERT*](https://www.postgresql.org/docs/18/sql-insert.html) y [apéndice A, *PostgreSQL Error Codes*](https://www.postgresql.org/docs/18/errcodes-appendix.html), documentación de la versión 19, consultadas el 2026-12-09.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.10-Geometria-Tramo/` (`SALIDA.md`, paso 9; `tests/…Infrastructure.Tests/ConBase/GeometriaTests.cs`), revisión `aa7a889`.
- `Caso-De-Estudio.md`, §6, la matriz nivel × operación.

<a id="t-n2-2-3"></a>
### T-N2.2.3 Geometría persistida

Marca PPS: complementario · Escenarios: E3, E1, E4 · Ejemplos: EJ-N2.10 (AC, con `SALIDA.md`, pasos 1 a 10; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A sumar la línea del tramo al modelo: el paquete, la llamada, la propiedad y la columna con tipo y sistema de referencia; a leer la migración que sale; y a medir el largo en metros, sabiendo qué unidad devuelve cada forma de medir.

**Qué se necesita.** El proveedor de [T-N2.2.1](#t-n2-2-1), las cuentas de [T-N2.2.2](#t-n2-2-2) y cómo se genera una migración ([T-N2.3.1](#t-n2-3-1)), que aquí se usa sin explicarla.

El compromiso del Plan es «sin geometría» y la geometría del tramo es de los Bloques<!-- etapa 6: PC:L275 -->; por eso esta sección es complementaria. Pero la tabla del tramo es la misma, y el modelo del Plan pide un «largo calculado de la geometría» y un «SRC único "(dato a completar)"»<!-- etapa 6: PA:L260 -->. Aquí la línea entra al modelo como un dato que la aplicación lee y no escribe: la dibuja el técnico en QGIS. El resultado más útil es una cifra: medida en el sistema en que se guarda, la línea mide 0,05, y no son kilómetros.

#### 2. Definición

**¿Qué hace falta para que la base guarde y mida la línea del tramo?**

**Respuesta: una columna de PostGIS con su tipo y su sistema de referencia declarados (`geometry(LineString, 4326)`), una propiedad `LineString` en la entidad, y el complemento de NetTopologySuite del proveedor, que traduce esa propiedad a la columna y a las funciones de PostGIS.**

Resuelve que QGIS abra la tabla del tramo como una capa y que la base calcule el largo. NetTopologySuite es la biblioteca de geometría de .NET: da los tipos (`Point`, `LineString`, `Polygon`) y sus operaciones. Npgsql lo dice así: «PostgreSQL supports spatial data and operations via the PostGIS extension»; se suma el paquete `Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite` y la llamada `o => o.UseNetTopologySuite()` (*Spatial Mapping with NetTopologySuite*). Sin tipo declarado, la columna es `geometry` a secas, y la misma página recomienda: «It's good practice to constrain the column to the exact type of data you will be storing», con `HasColumnType()` en la configuración. **Qué no es:** no es el sistema de referencia. Declarar 4326 dice en qué sistema están los números de esta columna; qué sistema usa el proyecto, y por qué, es de [T-N9.2.3](#t-n9-2-3)<!-- etapa 6 -->. Tampoco es la progresiva: la progresiva ubica el tramo sobre la ruta, en kilómetros desde su inicio; la línea es su dibujo en el mapa, y ninguna reemplaza a la otra (glosario del marco, «Geometría frente a progresiva»; se enseña en [T-N9.2.2](#t-n9-2-2)<!-- etapa 6 -->).

**¿En qué unidad devuelve la base el largo de una línea guardada en longitud y latitud?**

**Respuesta: en la unidad del sistema en que está guardada, que para EPSG:4326 son grados; para tener metros, se transforma a un sistema proyectado (en el ejemplo, EPSG:5348) o se mide como `geography`, sobre el elipsoide.**

Resuelve el «largo calculado» del Plan sin un número engañoso. La documentación de PostGIS lo dice para cada caso: para `geometry`, «The units of length is determined by the spatial reference system of the geometry»; para `geography`, «Units of length are in meters» (*ST_Length*). Un **sistema de referencia de coordenadas** (SRC) es lo que da sentido a los números de una geometría: EPSG:4326 (WGS 84) son longitud y latitud en grados; EPSG:5348 (POSGAR 2007 / Argentina faja 6) son metros sobre un plano. El código EPSG es el número con que se registra cada sistema. Un **sistema proyectado** pasa la superficie curva de la Tierra a un plano, donde las distancias salen en metros; como el plano deforma más cuanto más se aleja de su centro, Argentina se parte en **fajas**, franjas de longitud, cada una con su propio plano y su meridiano central (la faja 6 abarca 3°, de 58°30' a 55°30' oeste; ver el paso 6). El **elipsoide** es la figura matemática, una esfera achatada en los polos, con que se aproxima la forma de la Tierra: medir sobre él es medir sobre la superficie curva, sin pasar a un plano. **Qué no es:** no es el largo por progresivas (`LongitudKm` del tramo), que es destino menos origen y no sale del dibujo.

Términos de apoyo: **PostGIS**, **NetTopologySuite**, **SRID** (el número del sistema de referencia guardado con cada geometría) **`geography`** (el tipo de PostGIS que mide sobre el elipsoide), **sistema proyectado**, **faja** y **elipsoide** (definidos arriba). SRC está en el glosario del marco.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta desde la aplicación deja la línea en `NULL`; la consulta la trae como `LineString` | C3: en el compromiso, la línea no se carga; la columna queda lista para el Bloque 1 |
| E2 | No aplica a esta versión: el bacheo se ubica por progresiva, sin línea | — |
| E3 | El técnico dibuja o corrige la línea desde QGIS; la columna rechaza un punto y una línea de otro sistema | C3: Bloques 1 y 2 ([I6](#mr-incrementos)); la cuenta del técnico, [T-N2.2.2](#t-n2-2-2) |
| E4 | En una base nueva, la migración pide la extensión PostGIS y crea la columna: no hay paso a mano | La imagen `postgis/postgis:18-3.7` trae la extensión ([T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->) |
| E5 a E7 · No aplica | E5 y E6 son extensiones con su propia ubicación; E7 es anterior al código | — |

En C1 no hay diferencia de código. Con B, la geometría entra cuando la tarea del Bloque 1 la pide, con el SRC que fije el organismo; con C, la especificación nombra el tipo de geometría y el SRC de la columna, y la tarea verifica la migración antes de aprobarla.

#### 4. Ejemplos concretos

**EJ-N2.10 (AC, con `SALIDA.md`; ver la apertura).** Los sistemas de referencia son ILUSTRATIVOS hasta que el organismo complete el dato: la línea se guarda en EPSG:4326 y se mide en metros en EPSG:5348. La línea, `LINESTRING(-58.4 -34.6, -58.35 -34.62)`, es la del tramo sintético del complemento de Entorno (EJ-N6.6, [T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->), no la de una ruta real. El nombre `Geometria` también es ILUSTRATIVO: el diccionario de datos v1 no trae la geometría.

**Punto 1: un paquete y una llamada en Infrastructure.** En `src/EJ-N2.10.Tramos.Infrastructure/EJ-N2.10.Tramos.Infrastructure.csproj` se suma el complemento:

```xml
<ItemGroup>
  <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite" />
</ItemGroup>
```

Y en `AddInfrastructure` la llamada va dentro de `UseNpgsql`: `npgsql => npgsql.UseNetTopologySuite()` (el archivo completo, en [T-N2.2.1](#t-n2-2-1)). Versiones: el complemento 10.0.3, como el proveedor; trae `NetTopologySuite.IO.PostGis` 2.1.0 (`SALIDA.md`, paso 2).

**Punto 2: la propiedad en la entidad.** En `src/EJ-N2.10.Tramos.Domain/Tramo.cs:36`, con su comentario:

```csharp
using NetTopologySuite.Geometries;

// …dentro de la clase Tramo:

/// <summary>
/// La línea del tramo en el mapa. La dibuja el técnico desde QGIS, que escribe directo en la base: la
/// aplicación la lee y no la escribe, por eso no hay ningún método que la cambie. Puede faltar: un tramo
/// dado de alta desde la aplicación todavía no tiene línea. El diccionario de datos v1 no trae esta columna
/// (la geometría entra con el Bloque 1): el nombre es ILUSTRATIVO.
/// </summary>
public LineString? Geometria { get; private set; }
```

**El Domain ahora tiene un paquete.** `LineString` es de NetTopologySuite, y Domain pasa a referenciar `NetTopologySuite` 2.6.0, la estable vigente en nuget.org, publicada el 2025-03-12 (comentario de `Directory.Packages.props`). El `.csproj` de Domain, completo:

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Domain</RootNamespace>
    <AssemblyName>Tramos.Domain</AssemblyName>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

  <!--
    La línea del tramo es un tipo de NetTopologySuite (LineString). Es una biblioteca de geometría, no de
    persistencia: no sabe de bases ni de EF Core. Es el único paquete del Domain, y la prueba de referencias
    del Domain lo nombra como excepción. La versión sale del Directory.Packages.props de la raíz del repo.
  -->
  <ItemGroup>
    <PackageReference Include="NetTopologySuite" />
  </ItemGroup>

</Project>
```

La prueba de referencias del Domain ([T-N1.6.1](#t-n1-6-1)<!-- etapa 6 -->) se pone en rojo apenas Domain usa el paquete. Falla provocada, con la lista de excepciones vacía (`SALIDA.md`, paso 7):

```text
  Failed El_dominio_solo_usa_la_biblioteca_base_de_NET [14 ms]
  Error Message:
     Assert.That(referencias.Where(nombre => !nombre.StartsWith("System") && !permitidas.Contains(nombre)), Is.Empty)
  Expected: <empty>
  But was:  < "NetTopologySuite" >
```

El ejemplo la resuelve con una excepción declarada en la prueba, `var permitidas = new[] { "NetTopologySuite" };` (`tests/EJ-N2.10.Tramos.Domain.Tests/ReferenciasDelDominioTests.cs:L18`). Es una decisión de diseño, no una regla: NetTopologySuite es una biblioteca de geometría que no sabe de bases, y el tramo tiene una línea. La alternativa es dejar la línea fuera de Domain, como una propiedad que sólo conoce Infrastructure; no se construyó: SIN VERIFICAR. Cuál elegir es un ADR ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->), y evaluar el paquete es de [T-N1.7.3](#t-n1-7-3)<!-- etapa 6 -->.

**Punto 3: la columna con tipo y sistema de referencia.** En `src/EJ-N2.10.Tramos.Infrastructure/Persistence/Configurations/TramoConfiguration.cs`, la constante y las líneas que se suman al `Configure` de [T-N2.1.1](#t-n2-1-1):

```csharp
/// <summary>
/// El sistema de referencia en el que se guarda la línea: EPSG:4326, longitud y latitud en grados, el que
/// usan QGIS y los mapas web. ILUSTRATIVO: el sistema de referencia del organismo es un dato a completar.
/// </summary>
public const int SridDeGuardado = 4326;

// …dentro de Configure:

// La línea del tramo, en una columna de PostGIS con el tipo y el sistema de referencia declarados:
// la base rechaza un punto o una línea de otro sistema. Sin HasColumnType, la columna sería
// «geometry» a secas, que acepta cualquier tipo de geometría.
builder.Property(t => t.Geometria)
    .HasColumnType($"geometry(LineString, {SridDeGuardado})")
    .IsRequired(false);
```

**Falla provocada: sin `UseNetTopologySuite`.** El modelo no se arma, y la excepción sale antes de tocar la base, al pedir el modelo (`SALIDA.md`, paso 6):

```text
InvalidOperationException: The 'LineString' property 'Tramo.Geometria' could not be mapped to the database type 'geometry(LineString, 4326)' because the database provider does not support mapping 'LineString' properties to 'geometry(LineString, 4326)' columns. ...
```

**Punto 4: la migración, para leer antes de aplicar.** `dotnet ef migrations add Geometria` genera la migración (no se copia: la genera la herramienta), y `dotnet ef migrations script Inicial Geometria` muestra su SQL (`SALIDA.md`, paso 4):

```sql
START TRANSACTION;
CREATE EXTENSION IF NOT EXISTS postgis;

ALTER TABLE "Tramos" ADD "Geometria" geometry(LineString, 4326);

INSERT INTO "__EFMigrationsHistory" ("MigrationId", "ProductVersion")
VALUES ('20261209091324_Geometria', '10.0.12');

COMMIT;
```

La primera orden la pide el modelo: la llamada `UseNetTopologySuite` hace que la migración pida la extensión. Npgsql lo dice para EF 6.0, «you also need to make sure that the PostGIS extension is installed in your database», y que las versiones posteriores «do this automatically»; aquí se ve. `dotnet ef database update` aplicó `Inicial` y `Geometria` en una base nueva (paso 8), y la columna quedó «tipo LINESTRING · SRID 4326», con la extensión `postgis` 3.7.0 (paso 9).

**Punto 5: la línea que carga QGIS, leída por la aplicación.** El alta con el caso de uso deja la línea en `NULL`: el `INSERT` la nombra con `@p2 = NULL`. Después, la prueba imita a QGIS con SQL, porque QGIS no corre en el ejemplo:

```text
QGIS carga la línea, con SQL:
SQL> UPDATE "Tramos" SET "Geometria" = ST_GeomFromText('LINESTRING(-58.4 -34.6, -58.35 -34.62)', 4326) WHERE "Codigo" = 'RN99990020'
Filas cambiadas: 1

La aplicación lee el tramo:
...
Geometria: NetTopologySuite.Geometries.LineString, SRID 4326, 2 puntos: LINESTRING (-58.4 -34.6, -58.35 -34.62)
```

**Punto 6: el largo, medido de tres maneras** (`SALIDA.md`, paso 9). En la aplicación, `Geometria.Length` de NetTopologySuite; en la base, una consulta LINQ ([U-N1.0](#u-n1-0)) con `t.Geometria.Length`, que EF Core traduce a `SELECT ST_Length(t."Geometria")`; y en la base, con SQL, en grados, transformada a EPSG:5348 y como `geography`. Son las tres funciones que llama la prueba `El_largo_de_la_linea_en_grados_y_en_metros` (`GeometriaTests.cs:L166`; la consulta, en L190, las une en un solo texto para leerlas desde C#). Para escribirla a mano en `psql`, con el id del tramo (esta forma, con alias, no se corrió: SIN VERIFICAR; lo corrido es la salida de abajo):

```sql
SELECT ST_Length("Geometria")                    AS grados,
       ST_Length(ST_Transform("Geometria", 5348)) AS metros_en_la_faja,
       ST_Length("Geometria"::geography)          AS metros_sobre_el_elipsoide
FROM "Tramos" WHERE "Id" = '<id del tramo>';
```

La salida de la prueba:

```text
   ST_Length(Geometria)                      = 0.05385164807134093   (grados)
   ST_Length(ST_Transform(Geometria, 5348))  = 5095.457234365804   (metros, en el plano de la faja)
   ST_Length(Geometria::geography)           = 5094.458996192575   (metros, sobre el elipsoide)
   Diferencia 5348 - geography: 0.998 m (0.0196 %)
   Largo por progresivas (LongitudKm): 12.500 km
```

La aplicación y la consulta LINQ dan lo mismo, 0,05385164807134093: grados, porque la línea está en 4326. En metros, la base da 5.095,457 m en el plano de la faja y 5.094,459 m sobre el elipsoide; la diferencia es de un metro, el 0,02 %. Los 5.094 m de `geography` coinciden con los que mostró EJ-N6.6 con la misma línea. EPSG:5348 está en la tabla de sistemas de la imagen, `spatial_ref_sys`, con su meridiano central en -57° (`+lon_0=-57`). Su área de uso es «Argentina - between 58°30'W and 55°30'W, onshore» (registro EPSG, en epsg.io y en spatialreference.org): la línea, entre -58,4° y -58,35°, cae dentro de la faja, cerca de su borde oeste. **Quién calcula el largo en metros: la base.** NetTopologySuite, en la aplicación, sólo da la cuenta en la unidad de la línea.

El largo por progresivas, 12,500 km, es otro dato: el ejemplo da de alta `RN99990020` entre los km 0 y 12,5, como el conjunto de datos del caso (`Caso-De-Estudio.md` §3.1), y la línea dibujada mide 5.095 m. Los dos datos no coinciden porque la línea es la del tramo sintético del complemento de Entorno, no la del tramo del caso. Qué hacer cuando el dibujo y la progresiva difieren es una regla del diccionario que se enseña en [T-N9.2.2](#t-n9-2-2)<!-- etapa 6 -->.


**Punto 7: lo que la columna rechaza** (fallas provocadas, como las escribiría QGIS; `SALIDA.md`, paso 9):

```text
Un punto, en 4326:
   SqlState 22023: Geometry type (Point) does not match column type (LineString)
La misma línea, en 5348:
   SqlState 22023: Geometry SRID (5348) does not match column SRID (4326)
La misma línea, sin SRC (SRID 0):
   entró (1 fila); ST_SRID de lo guardado: 4326
```

El tercer caso es el que hay que mirar: una línea sin sistema de referencia **entra** y queda guardada como si estuviera en 4326. Si una herramienta manda coordenadas de otro sistema sin decir cuál, la base las toma como grados sin avisar.

**Lo que esta corrida no muestra:** el índice espacial, la consulta por cercanía o por cruce, QGIS de verdad (aquí se imita con SQL) y el autor de la línea, que es de [U-N2.5](#u-n2-5).

#### 5. Preguntas guía

- ¿Qué paquete y qué llamada suman la geometría al proveedor, y en qué proyecto van? ¿Qué pasa si falta la llamada?
  - *Pista:* «Paso 1» y «Falla provocada: sin `UseNetTopologySuite`», en [T-N2.2.3, parte 4](#t-n2-2-3).
- ¿Quién calcula el largo en metros, la aplicación o la base? ¿Con qué orden?
  - *Pista:* «Punto 6: el largo, medido de tres maneras», en [T-N2.2.3, parte 4](#t-n2-2-3).
- **¿Por qué el largo de mi tramo dio 0,05?** Con la salida del paso 9: ¿en qué unidad está ese número, y qué orden da los metros? Por qué el proyecto usa un solo sistema de referencia, y cuál, lo responde [T-N9.2.3](#t-n9-2-3)<!-- etapa 6 -->.
  - *Pista:* el segundo concepto de [T-N2.2.3, parte 2](#t-n2-2-3) y el «Paso 6» de la parte 4.
- Revisás una migración que agrega `geometry` sin tipo ni SRID. ¿Qué va a aceptar esa columna que la de EJ-N2.10 rechaza?
  - *Pista:* «Punto 3: la columna con tipo y sistema de referencia» y «Punto 7: lo que la columna rechaza», en [T-N2.2.3, parte 4](#t-n2-2-3).
- QGIS manda una línea sin SRID. ¿Qué queda guardado, y cómo lo detectás?
  - *Pista:* «Punto 7: lo que la columna rechaza», en [T-N2.2.3, parte 4](#t-n2-2-3).
- ¿Cuándo no aplica? En el compromiso, que es «sin geometría»: la columna puede esperar al Bloque 1. Y cuando la ubicación por progresiva alcanza, como la del bacheo en esta versión.
  - *Pista:* el compromiso «sin geometría», en [T-N2.2.3, parte 1](#t-n2-2-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Columna `geometry` a secas | `geometry(LineString, 4326)`: tipo y SRID declarados, y la base rechaza lo demás (22023) |
| «El tramo mide 0,05» | «El tramo mide 0,05 grados; en metros, 5.095 m en EPSG:5348 y 5.094 m como `geography`» |
| `Geometria.Length` en la aplicación para mostrar kilómetros | `ST_Length` con `ST_Transform` o `geography`, en la base |
| Un método `CambiarGeometria` en `Tramo` «por si acaso» | La aplicación lee la línea y no la escribe; el técnico la carga desde QGIS |
| Paquete en Domain sin decirlo | Excepción declarada en la prueba de referencias, con su motivo, y un ADR |

**Antipatrones.** Presentar un largo sin unidad; confiar en que QGIS siempre manda el SRID; mezclar sistemas de referencia en una misma columna; leer la diferencia entre la línea y la progresiva como un error del código.

**Puntos clave.**
- Hacen falta un paquete, una llamada, una propiedad y una columna con tipo y SRID.
- La migración pide la extensión PostGIS sola (`CREATE EXTENSION IF NOT EXISTS postgis`).
- En 4326 el largo está en grados: 0,05 para una línea de unos 5 km.
- Los metros los da la base, transformando a un sistema proyectado o con `geography`.
- Una línea sin SRID entra y queda como 4326: la base no lo avisa.

#### 7. Anexo

Plantilla comentada de la columna de geometría, en la configuración de la entidad:

```csharp
// ¿Qué forma tiene el dato? Una línea, un punto o un polígono: el tipo de la columna.
// ¿En qué sistema se guardan sus números? El SRID, uno solo por proyecto (T-N9.2.3).
// ¿Puede faltar? En el tramo sí: el alta desde la aplicación no trae línea.
builder.Property(t => t.Geometria)
    .HasColumnType("geometry(LineString, 4326)")
    .IsRequired(false);
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Tipo de geometría | ¿Qué dibuja QGIS para este elemento: una línea, un punto, un polígono? Una capa por tipo, con un solo tipo de geometría<!-- etapa 6: PA:L260 --> |
| SRID de guardado | ¿Qué sistema fijó el proyecto? Mientras sea «dato a completar», ILUSTRATIVO |
| SRID para medir | ¿En qué sistema proyectado se miden los metros, o se mide como `geography`? |
| Quién escribe | ¿Qué vía carga la línea y cuál sólo la lee ([T-N2.2.2](#t-n2-2-2))? |
| Nulo | ¿Puede existir el elemento sin línea? |

Esta columna es la fila «Geometría» de [`Anexo-Mapeos-EF-Core.md`](#anexo-mapeos), que remite aquí.

**Lista de verificación.**
- [ ] El paquete de NetTopologySuite del proveedor está en Infrastructure, y `UseNetTopologySuite` dentro de `UseNpgsql`.
- [ ] La columna declara tipo y SRID; la migración lo muestra.
- [ ] La migración pide la extensión PostGIS.
- [ ] Hay una prueba que muestra el rechazo de otro tipo y de otro SRID.
- [ ] Todo largo que se muestra dice su unidad.
- [ ] Si Domain usa NetTopologySuite, la prueba de referencias lo declara y un ADR lo justifica.

**Fuentes.**
- Npgsql, [*Spatial Mapping with NetTopologySuite*](https://www.npgsql.org/efcore/mapping/nts.html), consultada el 2026-12-09.
- PostGIS, [*ST_Length*](https://postgis.net/docs/ST_Length.html), consultada el 2026-12-09.
- EPSG:5348, área de uso: [epsg.io](https://epsg.io/5348) y [spatialreference.org](https://spatialreference.org/ref/epsg/5348/), consultados el 2026-12-09.
- NuGet, [`NetTopologySuite` 2.6.0](https://www.nuget.org/packages/NetTopologySuite/2.6.0), consultada el 2026-12-09 (según `Directory.Packages.props`).
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.10-Geometria-Tramo/` (`README.md`, `SALIDA.md`, pasos 1 a 10, 2026-12-09) y `Directory.Packages.props`; revisiones `aa7a889` y `73a6603`.
