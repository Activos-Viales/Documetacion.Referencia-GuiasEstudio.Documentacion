<a id="u-n2-4"></a>
## U-N2.4 Catálogo y semilla repetible

Marca PPS: esencial (el «catálogo v1» del compromiso y los «datos iniciales» de una de sus tareas, en el Plan de Trabajo de la PPS)<!-- etapa 6: PC:L178; tarea 7, PA:L390 -->

**Qué es.** Hasta [U-N2.3](#u-n2-3), una base nueva nacía con tablas vacías: para cargar un tramo había que cargar antes, a mano, la zona y la ruta, y nada impedía guardar un bacheo con un estado que el catálogo del caso no tiene. Esta unidad resuelve las dos cosas con la misma herramienta: los valores que toda base necesita desde el primer día (el catálogo v1 y una red mínima) viajan **dentro de una migración**, así que cualquier base que reciba las migraciones queda igual, y aplicarlas otra vez no duplica nada. La base, además, rechaza un valor fuera del catálogo aunque llegue por fuera de la aplicación.

**Para quién.** El practicante que construye la porción del bacheo con catálogo (escenario E2) y el que tiene que levantar el sistema desde cero en otra computadora (E4). El contexto que más pesa es C5, el estado de carga del dato: el catálogo del caso está incompleto a propósito (la naturaleza de dos tipos de activo no se conoce) y la red real todavía no llegó, y eso no tiene que frenar la función. Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia: [escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->.

**Qué deja.** Sembrar el catálogo v1 y la red mínima del caso dentro de una migración, leer el SQL que esa migración manda, aplicarla dos veces (con `dotnet ef`, con `MigrateAsync` desde código y con el script) sin que se duplique una fila, y mostrar que la base rechaza un estado del bacheo que no está en el catálogo. Se comprueba con la evaluación de la unidad en el temario, «aplicar dos veces no duplica», reproduciendo los pasos 6, 7, 9 y 13 de EJ-N2.9 contra su `SALIDA.md`, y con el criterio de la porción B del Plan de Trabajo de la PPS: «Bacheo con valores de catálogo, modificación; rechazo de datos inválidos según el diccionario»<!-- etapa 6: PA:L206 -->.

**Qué hay que saber antes.**
- [U-N2.3](#u-n2-3) (esta guía, «Evolución versionada del esquema»): qué es una migración, la instantánea y el historial; el script idempotente de [T-N2.3.2](#t-n2-3-2).
- [T-N2.8.1](#t-n2-8-1) (esta guía, «La CLI `dotnet ef`»): `dotnet tool restore` y las órdenes `migrations add`, `migrations script` y `database update`.
- [T-N2.1.4](#t-n2-1-4) (esta guía, «Del diccionario al esquema»): la clave foránea y la restricción de valores (`CK_Tramos_Superficie`) que deja el diccionario.
- [T-N2.7.3](#t-n2-7-3) (esta guía, «Relaciones»): el bacheo y su tramo (EJ-N2.14).
- [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno, «Contenedores, imágenes, volúmenes»): el ejemplo levanta la base y el SDK en contenedores.
- El catálogo v1 y el conjunto de datos de ejemplo se dan hechos en `Caso-De-Estudio.md` (§5 y §3.1). Ninguna guía enseña a producir el catálogo: es un dato del organismo (`Caso-De-Estudio.md` §7).

**Ejemplo base: EJ-N2.9 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`).** Lo usan las tres secciones; cada una dice qué toma de él.
- **Demuestra** que una base nueva arranca siempre igual: el catálogo v1 (superficie, estado del bacheo y tipos de activo) y una red sintética (dos zonas, tres rutas y dos tramos) entran al modelo con `HasData`, y `dotnet ef` los escribe como `InsertData` dentro de la migración `CatalogoYSemilla`. Aplicar dos veces no duplica nada, por cualquiera de las tres vías. La base rechaza un estado fuera del catálogo con el error 23503 (un código SQLSTATE de PostgreSQL: los de la clase 23 son violaciones de una restricción) y frena el cambio del código de un valor en uso (23001).
- **De dónde viene.** No es un paso de la cadena de código de la guía: es una copia de EJ-N2.7 completo (las dos partes) a la que se suman el bacheo de EJ-N2.14 (`Bacheo`, `EstadoDeBacheo`, `BacheoConfiguration`), las tablas del catálogo, la red de ejemplo y dos migraciones generadas sin editar, `Bacheos` y `CatalogoYSemilla`. La migración `Inicial` es la de EJ-N2.7. Es una rama lateral: su migración `Bacheos` (`20261209095205_Bacheos`) se generó aparte, y no es la de la cadena (EJ-N3.3 trae `20261209054648_Bacheos`). Por eso el ejemplo usa una base propia: una base migrada aquí no sirve para el paso siguiente de la cadena, que sigue creciendo sin el catálogo. Los demás ejemplos de la guía no llevan el catálogo.
- **Precondiciones.** El SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; los paquetes de `Directory.Packages.props` de la raíz (`Microsoft.EntityFrameworkCore` y `Microsoft.EntityFrameworkCore.Relational` 10.0.12, `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3; `Microsoft.EntityFrameworkCore.Design` 10.0.12 en la WebAPI); `dotnet-ef` 10.0.12 del manifiesto `.config/dotnet-tools.json`; una base `postgis/postgis:18-3.7` y su `psql`. Dos variables de entorno, nunca en el repositorio: `ConnectionStrings__Tramos` (la aplicación y `dotnet ef`) y `ConnectionStrings__TramosPruebas` (las pruebas de la categoría `Base`, que **borran y vuelven a crear** la base que nombra).
- **Resultado esperado.** Sin base, 70 pruebas en verde (45 en Domain, 8 en Application, 15 en Infrastructure y 2 en WebAPI); con base, 81, porque se suman las 11 de la categoría `Base`. La segunda actualización responde «No migrations were applied. The database is already up to date.».
- **Dónde.** `Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla/` del repositorio de guías (`README.md` y `SALIDA.md`, pasos 1 a 15); revisión `aa7a889`. Corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7` (PostgreSQL 18 con PostGIS 3.7), digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (`SALIDA.md`, «Qué se corrió»).
- **Cómo se abre.** Los contenedores de la base, del SDK y de `psql`, con sus órdenes completas, están al principio de `SALIDA.md` («Cómo se abren los contenedores»). La base corre sin puertos publicados y con los datos en memoria (`--tmpfs`): al pararla, se borra.

**Temas.** [T-N2.4.1 Semilla dentro de la migración](#t-n2-4-1) · [T-N2.4.2 Catálogo cerrado con código estable](#t-n2-4-2) · [T-N2.4.3 Datos iniciales de la red](#t-n2-4-3)

<a id="t-n2-4-1"></a>
### T-N2.4.1 Semilla dentro de la migración

Marca PPS: esencial · Escenarios: E2, E4 · Ejemplos: EJ-N2.9 (AC, ver el ejemplo base de [U-N2.4](#u-n2-4))

#### 1. Resumen ejecutivo

**Qué se aprende.** A poner en una migración los datos que toda base necesita para arrancar, y a comprobar que aplicarla dos veces no los duplica.

**Qué se necesita.** Las migraciones de [U-N2.3](#u-n2-3) y la CLI de [T-N2.8.1](#t-n2-8-1); una base PostgreSQL en un contenedor.

Una base recién migrada tiene las tablas, pero no las filas con las que el sistema trabaja desde el primer día: los valores del catálogo y la red mínima. Si cada uno las carga a mano, cada base queda distinta. La semilla es ese conjunto de filas iniciales, y esta sección la pone dentro de una migración: EF Core la escribe como operaciones de datos (`InsertData`) al generar la migración, y desde ahí viaja por cualquier vía que aplique migraciones. Este ejemplo mide tres: la actualización local, `MigrateAsync` desde código (aquí lo llama una prueba: [U-N2.3](#u-n2-3) saca la migración del arranque del programa, y `src/` no migra) y el script. El *bundle*, la otra vía de [T-N2.3.2](#t-n2-3-2), no se midió con la semilla. Que no se duplique no depende del SQL de los `INSERT`, sino del historial: la migración que ya se aplicó no se vuelve a aplicar.

#### 2. Definición

**¿Cómo arranco una base nueva con lo mínimo para trabajar, siempre igual?**

**Respuesta: con una semilla dentro de la migración: las filas iniciales se declaran en el modelo con `HasData`, la herramienta las escribe como `InsertData` en la migración y viajan con ella a toda base que la reciba.**

Resuelve que dos bases creadas con las mismas migraciones queden con las mismas filas, sin pasos a mano y aunque se aplique con un script en otra computadora. Microsoft lo dice así: «`HasData` changes are converted to `InsertData`, `UpdateData`, and `DeleteData` operations when a migration is scaffolded», y para quien aplica con script: «Use a SQL script when review or DBA execution is required and seed data is represented by migration operations instead» (*Data Seeding - EF Core*). La misma página llama a esta forma «model managed data», datos administrados por el modelo. **Qué no es:** la migración que sólo crea estructura (deja las tablas vacías); ni un script de `INSERT` que alguien corre a mano en su base (no queda en el historial y no llega a las otras bases); y tampoco `UseSeeding` y `UseAsyncSeeding`, el otro mecanismo de EF Core, que corre código al migrar pero que el script no ejecuta: en la tabla de Microsoft, la fila «SQL script executed by an external SQL tool» dice «None». Tampoco son datos de prueba (las pruebas cargan los suyos: [T-N2.4.3](#t-n2-4-3)) ni datos reales del organismo.

**¿Por qué la segunda aplicación no vuelve a insertar las filas, si los `INSERT` no preguntan si la fila existe?**

**Respuesta: porque quien decide qué se aplica es el historial de migraciones de la base: la migración que ya figura en `__EFMigrationsHistory` no se vuelve a correr, con sus `INSERT` adentro.**

Resuelve el «siempre igual» sin escribir SQL condicional. En EJ-N2.9, los `INSERT` de la semilla no llevan `ON CONFLICT` (`SALIDA.md`, «Lo que sirve a quien escribe»): la repetición la impide el historial, por las tres vías. **Qué no es:** un `INSERT` que se salta las filas repetidas; si alguien copia esos `INSERT` y los corre a mano dos veces, la clave primaria los rechaza (deducido de la clave; no se corrió: SIN VERIFICAR).

Un límite que Microsoft declara y que ordena el resto de la unidad: con datos administrados por el modelo, «The primary key value needs to be specified even if it's usually generated by the database», «Previously inserted data will be removed if the primary key is changed in any way», y por eso es «most useful for static data that's not expected to change outside of migrations» (*Data Seeding - EF Core*, «Limitations of model managed data»). El catálogo es justamente eso ([T-N2.4.2](#t-n2-4-2)).

**Criterio de esta guía, y una diferencia con Microsoft.** La misma página recomienda `UseSeeding` y `UseAsyncSeeding` como la forma general de sembrar («the recommended way of seeding the database with initial data when working with EF Core»). La guía usa los datos administrados por el modelo para el catálogo y la red mínima porque son datos fijos con clave conocida y porque el caso aplica migraciones también con script ([T-N2.3.2](#t-n2-3-2)), que no corre `UseSeeding`. Para datos que no cumplen el límite (grandes, que dependen de la base o con claves que genera la base), Microsoft recomienda `UseSeeding`; la guía no lo construye.

Términos de apoyo: **semilla**, el conjunto de filas con las que nace una base; **operación de datos**, la instrucción de una migración que inserta, cambia o borra filas (`InsertData`, `UpdateData`, `DeleteData`), a diferencia de las que cambian la estructura (`CreateTable`, `AddForeignKey`).

```mermaid
flowchart LR
  M["Modelo: HasData"] -->|dotnet ef migrations add| G["Migración CatalogoYSemilla<br/>CreateTable + InsertData"]
  G --> V1["dotnet ef database update"]
  G --> V2["MigrateAsync, desde código (una prueba)"]
  G --> V3["script idempotente con psql"]
  V1 --> H{"¿Está en el historial?"}
  V2 --> H
  V3 --> H
  H -->|no| A["Aplica: crea y siembra"]
  H -->|sí| N["No aplica nada"]
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta de un tramo encuentra la ruta ya cargada en una base nueva, sin pasos previos ([T-N2.4.3](#t-n2-4-3)) | C4: la superficie del tramo se elige entre las filas sembradas |
| E2 | El bacheo nace con un estado que ya está en la base, porque la migración sembró el catálogo ([T-N2.4.2](#t-n2-4-2)) | C5: el catálogo puede llegar incompleto (la naturaleza de dos tipos de activo no se conoce, SIN VERIFICAR en el caso, y se guarda nula) y la semilla igual sirve |
| E3 | QGIS escribe sobre tablas que ya tienen el catálogo: la base rechaza lo que no está ([T-N2.4.2](#t-n2-4-2)). QGIS no siembra | C3: QGIS entra con los Bloques 1 y 2 |
| E4 | En otra computadora, la base nace vacía y queda igual que la de desarrollo con sólo aplicar las migraciones, también con el script (`SALIDA.md`, paso 13) | C3: en el compromiso, la base de la demostración desde cero; la integración que lo muestra entera es EJ-N2.I ([T-N2.6.2](#t-n2-6-2), parte 4) |
| E5, E6, E7 | No aplica: la captura sin conexión, la revisión en oficina y el paso del problema a las tareas no crean bases | — |

En C1, con el desarrollo tradicional (B), el practicante transcribe el catálogo de la tarea 2 a `HasData` y lo verifica aplicando dos veces; con SDD (C), el catálogo está en la especificación y la tarea pide como evidencia la segunda aplicación sin cambios (metodología de la unidad en el temario).

#### 4. Ejemplos concretos

**EJ-N2.9 (AC; ver el ejemplo base de [U-N2.4](#u-n2-4)).** De él, esta sección usa el contexto, la migración generada y las tres vías de aplicación (pasos 3 a 9 y 13 de `SALIDA.md`).

El contexto, escrito a mano (`src/EJ-N2.9.Tramos.Infrastructure/Persistence/TramosDbContext.cs`). Suma a EJ-N2.7 el bacheo, las tres tablas del catálogo y la llamada a la red de ejemplo:

```csharp
using Microsoft.EntityFrameworkCore;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence.Catalogos;
using Tramos.Infrastructure.Persistence.Semilla;

namespace Tramos.Infrastructure.Persistence;

/// <summary>
/// El contexto de EF Core: las entidades del diccionario (zona, ruta, tramo y bacheo), las tablas del catálogo v1
/// y dónde se lee su configuración.
/// No dice con qué base trabaja: eso lo decide quien lo registra (las opciones que recibe).
/// </summary>
public class TramosDbContext : DbContext
{
    public TramosDbContext(DbContextOptions<TramosDbContext> options) : base(options) { }

    public DbSet<Zona> Zonas => Set<Zona>();

    public DbSet<Ruta> Rutas => Set<Ruta>();

    public DbSet<Tramo> Tramos => Set<Tramo>();

    public DbSet<Bacheo> Bacheos => Set<Bacheo>();

    // El catálogo v1: tablas de sólo lectura para la aplicación. Sus filas las carga la migración.
    public DbSet<ValorDeSuperficie> Superficies => Set<ValorDeSuperficie>();

    public DbSet<ValorDeEstadoDeBacheo> EstadosDeBacheo => Set<ValorDeEstadoDeBacheo>();

    public DbSet<TipoDeActivo> TiposDeActivo => Set<TipoDeActivo>();

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        // Lee todas las clases IEntityTypeConfiguration<T> de este proyecto (carpeta Configurations).
        modelBuilder.ApplyConfigurationsFromAssembly(typeof(TramosDbContext).Assembly);

        // Los datos iniciales de la red (zonas, rutas y tramos sintéticos). El catálogo se siembra en sus
        // propias configuraciones (carpeta Catalogos).
        RedDeEjemplo.Sembrar(modelBuilder);
    }
}
```

Las filas del catálogo y la red, con su `HasData`, están en [T-N2.4.2](#t-n2-4-2) y [T-N2.4.3](#t-n2-4-3). Con todo escrito, la migración se genera como cualquier otra ([T-N2.8.1](#t-n2-8-1)); `dotnet ef` necesita antes un `dotnet build`:

```bash
dotnet ef migrations add CatalogoYSemilla --project src/EJ-N2.9.Tramos.Infrastructure \
  --startup-project src/EJ-N2.9.Tramos.WebAPI --output-dir Persistence/Migrations
dotnet ef migrations has-pending-model-changes --project src/EJ-N2.9.Tramos.Infrastructure \
  --startup-project src/EJ-N2.9.Tramos.WebAPI --no-build
```

Que el modelo no quedó con cambios sin migrar lo comprueba la prueba `El_modelo_no_tiene_cambios_sin_migrar` (Passed, paso 3). La migración generada no se copia aquí: está en `src/EJ-N2.9.Tramos.Infrastructure/Persistence/Migrations/`, sin editar. Una prueba sin base lee sus operaciones (paso 3):

```text
 CreateTable  EstadosDeBacheo
 CreateTable  Superficies
 CreateTable  TiposDeActivo
 InsertData   EstadosDeBacheo: 2 filas
 InsertData   Superficies: 2 filas
 InsertData   TiposDeActivo: 6 filas
 InsertData   Zonas: 2 filas
 InsertData   Rutas: 3 filas
 InsertData   Tramos: 2 filas
 CreateIndexOperation
 CreateIndexOperation
 AddForeignKey FK_Bacheos_EstadosDeBacheo_Estado
 AddForeignKey FK_Tramos_Superficies_Superficie
```

**Leer antes de aplicar** ([T-N2.3.1](#t-n2-3-1)): `dotnet ef migrations script Bacheos CatalogoYSemilla …` muestra el SQL entre las dos migraciones (paso 5). Fragmento; completo en `SALIDA.md`:

```text
START TRANSACTION;
CREATE TABLE "EstadosDeBacheo" (
    "Codigo" integer NOT NULL,
    "Nombre" character varying(40) NOT NULL,
    "Descripcion" character varying(100) NOT NULL,
    CONSTRAINT "PK_EstadosDeBacheo" PRIMARY KEY ("Codigo")
);
…
INSERT INTO "EstadosDeBacheo" ("Codigo", "Descripcion", "Nombre")
VALUES (1, 'Registrado, sin reparar', 'Detectado');
INSERT INTO "EstadosDeBacheo" ("Codigo", "Descripcion", "Nombre")
VALUES (2, 'Registrado como reparado', 'Reparado');
…
INSERT INTO "__EFMigrationsHistory" ("MigrationId", "ProductVersion")
VALUES ('20261209095214_CatalogoYSemilla', '10.0.12');

COMMIT;
```

Las filas van con la clave escrita (`Codigo` 1 y 2) y todo dentro de una transacción, que termina anotando la migración en el historial.

**Aplicar dos veces, por las tres vías.**
- **Actualización local.** La primera `dotnet ef database update` crea la base `tramos` y aplica `Inicial`, `Bacheos` y `CatalogoYSemilla` (paso 6). La segunda lee el historial y responde «No migrations were applied. The database is already up to date.» (paso 7).
- **Desde código** (`MigrateAsync`; aquí lo llama una prueba, no el arranque de la aplicación). La prueba `Aplicar_dos_veces_no_duplica_el_catalogo_ni_la_red` migra una base vacía, cuenta las filas, migra otra vez y vuelve a contar (paso 9). Las dos veces: «Superficies 2, EstadosDeBacheo 2, TiposDeActivo 6, Zonas 2, Rutas 3, Tramos 2, Bacheos 0»; el registro del SQL de la segunda vez muestra sólo órdenes sobre el historial (`CREATE TABLE IF NOT EXISTS "__EFMigrationsHistory"`, `LOCK TABLE …` y `SELECT "MigrationId" …`): ningún `INSERT` ni tabla del caso.
- **Script idempotente** ([T-N2.3.2](#t-n2-3-2)). `dotnet ef migrations script --idempotent --output idempotente.sql` produce 20 `INSERT INTO`: 17 son de la semilla, uno por fila, y 3 son del historial, uno por migración (paso 8). Cada bloque pregunta por su propia migración en el historial; los de la semilla, por `CatalogoYSemilla`: `IF NOT EXISTS(SELECT 1 FROM "__EFMigrationsHistory" WHERE "MigrationId" = '20261209095214_CatalogoYSemilla')`. Aplicado dos veces con `psql` sobre una base nueva, deja los mismos conteos (2, 2, 6, 2, 3, 2 y 3 migraciones); la segunda vez sólo responde `NOTICE:  relation "__EFMigrationsHistory" already exists, skipping` (paso 13).

**Cómo se corre** (los pasos 6, 7, 9 y 13 que pide «Qué deja», con las órdenes de `SALIDA.md`: «Qué se corrió» y la línea `$` de cada paso). Los tres contenedores, desde la raíz del repositorio de guías; la base deja los datos en memoria (se borran al pararla), y el usuario y la clave son ILUSTRATIVOS (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n2-9-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n2-9-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# psql, con la misma imagen de la base, en su red (paso 13)
docker run --rm -it --network container:ej-n2-9-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e PGPASSWORD=guias postgis/postgis:18-3.7 bash

# al terminar
docker stop ej-n2-9-pg
```

En el contenedor del SDK, en la carpeta del ejemplo:

```bash
dotnet tool restore
dotnet build EJ-N2.9-Catalogo-Y-Semilla.slnx
# pasos 6 y 7: la misma orden, dos veces
dotnet ef database update --project src/EJ-N2.9.Tramos.Infrastructure --startup-project src/EJ-N2.9.Tramos.WebAPI --no-build
dotnet ef database update --project src/EJ-N2.9.Tramos.Infrastructure --startup-project src/EJ-N2.9.Tramos.WebAPI --no-build
# paso 8: el script que aplica el paso 13
dotnet ef migrations script --idempotent --output idempotente.sql --project src/EJ-N2.9.Tramos.Infrastructure \
  --startup-project src/EJ-N2.9.Tramos.WebAPI --no-build
# paso 9: las pruebas con base, con su salida
dotnet test tests/EJ-N2.9.Tramos.Infrastructure.Tests/EJ-N2.9.Tramos.Infrastructure.Tests.csproj --no-build \
  --filter "Category=Base" --logger "console;verbosity=detailed"
```

En el contenedor de `psql` (paso 13): una base nueva, el script dos veces y el conteo después de cada una:

```bash
psql -h localhost -U postgres -c "CREATE DATABASE tramos_script"
psql -h localhost -U postgres -d tramos_script -v ON_ERROR_STOP=1 -q -f idempotente.sql
psql -h localhost -U postgres -d tramos_script -c 'SELECT (SELECT count(*) FROM "Superficies") AS superficies, (SELECT count(*) FROM "EstadosDeBacheo") AS estados, (SELECT count(*) FROM "TiposDeActivo") AS tipos, (SELECT count(*) FROM "Zonas") AS zonas, (SELECT count(*) FROM "Rutas") AS rutas, (SELECT count(*) FROM "Tramos") AS tramos, (SELECT count(*) FROM "__EFMigrationsHistory") AS migraciones'
psql -h localhost -U postgres -d tramos_script -v ON_ERROR_STOP=1 -q -f idempotente.sql
psql -h localhost -U postgres -d tramos_script -c 'SELECT (SELECT count(*) FROM "Superficies") AS superficies, (SELECT count(*) FROM "EstadosDeBacheo") AS estados, (SELECT count(*) FROM "TiposDeActivo") AS tipos, (SELECT count(*) FROM "Zonas") AS zonas, (SELECT count(*) FROM "Rutas") AS rutas, (SELECT count(*) FROM "Tramos") AS tramos, (SELECT count(*) FROM "__EFMigrationsHistory") AS migraciones'
```

El ejemplo no usa `UseSeeding` ni `UseAsyncSeeding`, y no midió qué hacen con el script: lo que se afirma de ellos sale de la documentación de Microsoft, no de una corrida.

#### 5. Preguntas guía

- ¿Qué pasa si aplico dos veces las migraciones con la semilla? ¿Y si alguien borra la fila de `CatalogoYSemilla` del historial y vuelve a aplicar? (No se corrió; razoná con el `CREATE TABLE` de la misma migración.)
  - *Pista:* «Aplicar dos veces, por las tres vías», en [T-N2.4.1, parte 4](#t-n2-4-1), y el segundo bloque de la parte 2 (quién decide qué se aplica). Lo de la fila borrada del historial no se corrió: se razona con el SQL de «Leer antes de aplicar».
- ¿Por qué la semilla no va en `UseSeeding` si aplico con script?
  - *Pista:* «Criterio de esta guía, y una diferencia con Microsoft», en [T-N2.4.1, parte 2](#t-n2-4-1), y el script idempotente de la parte 4.
- En una revisión llega una migración con un `InsertData` de 5.000 filas de tramos reales. ¿Qué límite de los datos administrados por el modelo pesa, y dónde quedan esas filas además de la migración?
  - *Pista:* el límite de Microsoft que cierra el segundo bloque de [T-N2.4.1, parte 2](#t-n2-4-1); qué guarda la instantánea, en [T-N2.3.1](#t-n2-3-1).
- Corregiste a mano, en la base, la descripción de un valor sembrado. ¿Qué hace la próxima migración con esa fila?
  - *Pista:* el mismo límite de [T-N2.4.1, parte 2](#t-n2-4-1), y «Contraste: cambiar la descripción» en [T-N2.4.2, parte 4](#t-n2-4-2) (paso 11).
- ¿Cuándo no aplica? Cuando los datos dependen de la base o los genera ella, cambian fuera de las migraciones o son de prueba. Tampoco para usuarios y roles: Microsoft pone «ASP.NET Core Identity roles and users creation» entre los casos de `UseSeeding`. Para salir de los límites de `HasData`, Microsoft da dos caminos: `UseSeeding`, o agregar a mano las operaciones de datos a la migración («Manual migration customization»), que son «appropriate when the values and keys are fixed when the migration is written». El sistema de identidad se trata en [T-N3.3.3](#t-n3-3-3)<!-- etapa 6 -->; cómo se crea el primer administrador no lo resuelve esta unidad.
  - *Pista:* «Criterio de esta guía, y una diferencia con Microsoft», en [T-N2.4.1, parte 2](#t-n2-4-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un `INSERT` a mano en la base de desarrollo, «porque faltaba el catálogo» | Las filas en `HasData`, una migración generada y leída, y la base nueva que queda igual a la de cualquier compañero |
| La semilla en código que corre al arrancar la aplicación (Microsoft: «The seeding code should not be part of the normal app execution») | La semilla en la migración: viaja también con el script, que revisa y aplica otra persona |
| «Es idempotente porque probé una vez» | Aplicada dos veces por cada vía que usa el proyecto, con los conteos antes y después (pasos 9 y 13) |
| Claves generadas al azar en cada compilación | La clave escrita a mano y estable ([T-N2.4.3](#t-n2-4-3), los `Guid` de los tramos) |
| Cambiar `HasData` y esperar que `MigrateAsync` lo note | Cambiar `HasData` y generar una migración nueva: «Calling `Migrate` doesn't independently inspect the current `HasData` configuration» (Microsoft) |

**Antipatrones.** Agregar a mano, en la migración generada, filas del catálogo o de la red que no están en `HasData`: es criterio de esta guía, porque esas filas tienen un lugar en el modelo y la próxima migración no las conoce. Microsoft sí lo admite como salida a los límites de `HasData` («One way of working around some of the limitations of `HasData` is to manually add these calls or custom operations to the migration instead»), con valores y claves fijos; la guía no lo usa. Sembrar datos de prueba en la migración; corregir los valores sembrados directamente en la base.

**Lo que esta sección no detecta.** Que los valores sembrados sean los correctos: eso lo decide el organismo, y los del caso son ILUSTRATIVOS (`Caso-De-Estudio.md` §5.2).

**Puntos clave.**
- La semilla es el conjunto de filas con las que nace toda base; va en la migración para viajar por cualquier vía que aplique migraciones, también el script.
- `HasData` en el modelo → `InsertData` en la migración generada.
- No se duplica por el historial, no por el SQL: los `INSERT` no llevan `ON CONFLICT`.
- Sirve para datos fijos con clave conocida; para lo demás, Microsoft recomienda `UseSeeding`, que el script no corre.

#### 7. Anexo

La semilla no tiene plantilla propia: es código del modelo. Lo que se comenta es la revisión de una migración con datos, campo por campo:

| Qué se revisa | Pregunta que lo completa |
| --- | --- |
| La tabla de cada `InsertData` | ¿Es un dato fijo que toda base necesita, o es un dato de prueba o del organismo que no debería viajar? |
| La clave de cada fila | ¿Está escrita a mano y es estable entre compilaciones? |
| El orden | ¿Se crean las tablas antes de sembrarlas, y las filas de las que dependen otras, antes? |
| El tamaño | ¿Cuántas filas son? ¿Entran en la migración y en la instantánea sin volverlas inmanejables? |
| La vía de aplicación | ¿Alguna base la recibe por script? Entonces nada de la semilla puede depender de código que corre al migrar |
| La prueba | ¿Se aplicó dos veces y los conteos no cambiaron? |

**Lista de verificación.**
- [ ] `dotnet ef migrations has-pending-model-changes` no encuentra cambios después de generar la migración.
- [ ] Leí el SQL de la migración con `dotnet ef migrations script <anterior> <nueva>`.
- [ ] Apliqué dos veces con cada vía del proyecto y los conteos no cambiaron.
- [ ] Ninguna fila sembrada tiene una clave que genere la base.

**Fuentes.**
- Microsoft Learn, [*Data Seeding - EF Core*](https://learn.microsoft.com/en-us/ef/core/modeling/data-seeding) (`updated_at` 2026-08-11), consultada el 2026-12-09.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla/` (`SALIDA.md`, 2026-12-09; revisión `aa7a889`) y `01-Marco-De-Referencia/Caso-De-Estudio.md` (versión 0.2.0).

<a id="t-n2-4-2"></a>
### T-N2.4.2 Catálogo cerrado con código estable

Marca PPS: esencial · Escenarios: E2, E4 · Ejemplos: EJ-N2.9 (AC, ver el ejemplo base de [U-N2.4](#u-n2-4)); EJ-N2.15 (AC, fila 10 del anexo de mapeos, como contraste)

#### 1. Resumen ejecutivo

**Qué se aprende.** A guardar un valor de catálogo por su código, a dejar en la base la lista cerrada de valores con su nombre, y a hacer que la base rechace lo que no está en la lista, venga de donde venga.

**Qué se necesita.** La semilla de [T-N2.4.1](#t-n2-4-1); la clave foránea y la restricción de valores de [T-N2.1.4](#t-n2-1-4); el bacheo de [T-N2.7.3](#t-n2-7-3).

El bacheo del caso nace detectado y puede pasar a reparado; el diccionario no admite otro estado (`Caso-De-Estudio.md` §4.4). Hasta esta unidad, eso lo cuidaba sólo el dominio: un programa que escribe directo en la base, como QGIS, podía guardar un 9. Un catálogo es una lista cerrada de valores, cada uno con un código que no cambia aunque cambie su nombre (`Caso-De-Estudio.md` §5). Esta sección lo lleva a la base: una tabla por catálogo, sembrada con los valores del `enum` del dominio, y una clave foránea desde la columna que lo usa. Muestra también por qué el código es «estable»: cambiarlo no es renombrar el valor, y la base lo frena.

#### 2. Definición

**¿Qué valores puede tomar el estado de un bacheo, y quién impide los demás?**

**Respuesta: los de un catálogo cerrado (`Detectado` = 1 y `Reparado` = 2): una tabla de la base con un código estable por valor, a la que apunta una clave foránea, de modo que la base rechaza cualquier otro, también si llega por fuera de la aplicación.**

Resuelve que E2 tome valores válidos y la base rechace los demás, que es lo que pide la porción B del Plan de Trabajo de la PPS: «Bacheo con valores de catálogo, modificación; rechazo de datos inválidos según el diccionario»<!-- etapa 6: PA:L206 -->. En EJ-N2.9, un estado 9 escrito por SQL, sin pasar por la aplicación, lo rechaza la base con **23503** (`FK_Bacheos_EstadosDeBacheo_Estado`), y el estado 1 entra (`SALIDA.md`, paso 9). 23503 es `foreign_key_violation` en la tabla de códigos de error de PostgreSQL 18. **Qué no es:** la validación de la pantalla o del dominio, que sólo cuida lo que pasa por la aplicación (el `Enum.IsDefined` de [U-N1.0](#u-n1-0)<!-- etapa 6 -->); y tampoco el catálogo definitivo: los valores del caso son ILUSTRATIVOS hasta que el organismo dé los suyos (`Caso-De-Estudio.md` §5.2).

La clave foránea, en palabras de PostgreSQL: «A foreign key constraint specifies that the values in a column (or a group of columns) must match the values appearing in some row of another table» (*Constraints*, «Foreign Keys»). Aquí la otra tabla es el catálogo. En el código, el bacheo **no** navega hacia su fila de catálogo: `HasOne<ValorDeEstadoDeBacheo>().WithMany()` no tiene propiedad en ninguna de las dos clases. La columna sigue guardando un código; la clave foránea sólo le pone la condición. Por eso el estado sigue siendo un valor, no una relación entre entidades como la de [T-N2.7.3](#t-n2-7-3).

**Si el número que identifica un valor es la clave de su fila, ¿qué pasa al cambiarlo?**

**Respuesta: no se renombra: EF Core genera un `DeleteData` del código viejo y un `InsertData` del nuevo, sin tocar las filas que lo usan, y la clave foránea frena la migración si el valor está en uso.**

Resuelve por qué el código tiene que ser estable y el nombre puede cambiar. Medido en EJ-N2.9: cambiar `Detectado = 1` por `Detectado = 3` en el `enum` genera exactamente eso, y aplicada sobre una base con un bacheo en estado 1, la base la rechaza con **23001** («violates RESTRICT setting of foreign key constraint "FK_Bacheos_EstadosDeBacheo_Estado"») y la migración queda pendiente (paso 10). 23001 es `restrict_violation`, no 23503, porque la clave foránea se declaró con `ON DELETE RESTRICT`, que según PostgreSQL «prevents deletion of a referenced row». Cambiar sólo la descripción del valor 2 genera un único `UpdateData` (paso 11). Coincide con lo que Microsoft declara de los datos administrados por el modelo: «Previously inserted data will be removed if the primary key is changed in any way». **Qué no es:** un cambio de la descripción, que sí es un `UpdateData` (paso 11); ni un cambio que la herramienta prohíba: la genera sin error, y sólo avisa «An operation was scaffolded that may result in the loss of data» (el mismo aviso sale con la descripción, paso 11).

En este ejemplo, el nombre tampoco es libre: sale del `enum` (`Nombre = e.ToString()`). Renombrar «Reparado» es renombrar el miembro del `enum`, y eso cambia el dominio y la palabra de la API (`Caso-De-Estudio.md` §5.2, «Palabra en la API»), además de la fila. La migración que sale de renombrarlo (`Reparado` por `Bacheado`) es un solo `UpdateData` sobre la columna `Nombre` de la fila 2, con el mismo aviso «may result in the loss of data», y su `Down` vuelve a `Reparado` (paso 15).

Términos de apoyo: **catálogo cerrado**, lista de valores fuera de la cual el dato se rechaza; **código estable**, la clave del valor, que no cambia aunque cambie su nombre; **SQLSTATE**, el código con que PostgreSQL informa un error: la clase 23 es «Integrity Constraint Violation» (*PostgreSQL Error Codes*), y de ella son 23503, 23514 y 23001.

**Dos maneras de cerrar la lista en la base, y por qué el ejemplo tiene las dos en la superficie.** La superficie del tramo ya estaba cerrada desde [T-N2.1.4](#t-n2-1-4) con una restricción de valores, `CK_Tramos_Superficie: "Superficie" IN (1, 2)`. EJ-N2.9 le suma la clave foránea a la tabla `Superficies` y deja la restricción. Con una superficie 9 escrita por SQL, en esta corrida respondió la restricción, **23514** (`check_violation`), antes que la clave foránea (paso 9). La restricción cierra la lista; la tabla, además, guarda el nombre de cada valor, que puede leer quien mira la base desde afuera (QGIS o una consulta a mano). Dejar las dos es criterio de este ejemplo: la restricción venía de `Inicial` y quitarla habría sido otra migración.

**El contraste: guardar el texto en vez del código.** La fila 10 del [anexo de mapeos](#anexo-mapeos) ([`Anexo-Mapeos-EF-Core.md`](#anexo-mapeos)) guarda el estado del bacheo como texto, con `HasConversion<string>()`: la base tiene `Reparado` y no un número (EJ-N2.15). Se lee mejor desde afuera, pero el texto es el nombre: cambiarlo obliga a cambiar cada fila. El caso guarda el código del catálogo, como dice `Caso-De-Estudio.md` §5.2: «Sus códigos son los que guardan los ejemplos, y cambiarlos cambia la migración».

```mermaid
flowchart LR
  D["Dominio: enum EstadoDeBacheo<br/>Detectado = 1, Reparado = 2"] -->|HasData| T["Tabla EstadosDeBacheo<br/>Codigo · Nombre · Descripcion"]
  B["Tabla Bacheos<br/>columna Estado"] -->|FK, RESTRICT| T
  Q["SQL o QGIS: Estado = 9"] -.->|23503| B
  C["Cambiar el código 1 por 3"] -.->|DeleteData 1: 23001| T
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La superficie del tramo queda cerrada dos veces en la base: restricción (23514) y tabla con nombres | C4: la superficie es el dato del contexto C4 |
| E2 | El estado del bacheo sólo toma valores del catálogo, también por SQL (23503). Es el «rechazo de datos inválidos» de la porción B | C5: en el catálogo de tipos de activo, la naturaleza de dos tipos no se conoce (alcantarilla y defensa: SIN VERIFICAR en el caso), y la tabla la guarda nula (columna opcional) sin inventar un valor |
| E3 | Lo que escribe QGIS cumple el catálogo porque la regla vive en la tabla, no en la aplicación | C3: QGIS entra con los Bloques 1 y 2 |
| E4 | En otra computadora, el catálogo y su clave foránea llegan con las migraciones, sin pasos a mano | — |
| E5, E6, E7 | No aplica: la captura sin conexión, la revisión en oficina y el paso del problema a las tareas no cambian dónde vive el catálogo | — |

En C1 no hay diferencia de arquitectura entre B y C; con C, la especificación nombra el catálogo y la tarea pide como evidencia el rechazo del valor fuera de la lista (metodología de la unidad en el temario).

#### 4. Ejemplos concretos

**EJ-N2.9 (AC; ver el ejemplo base de [U-N2.4](#u-n2-4)).** De él, esta sección usa las tablas del catálogo, las dos claves foráneas y las fallas provocadas (pasos 9, 10, 11 y 14 de `SALIDA.md`).

El catálogo de estado, en Domain (`src/EJ-N2.9.Tramos.Domain/EstadoDeBacheo.cs`), igual al de EJ-N2.14:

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

Las filas del catálogo, en Infrastructure (`src/EJ-N2.9.Tramos.Infrastructure/Persistence/Catalogos/ValoresDeCatalogo.cs`). No son entidades del dominio: el dominio sigue usando sus `enum`.

```csharp
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence.Catalogos;

// Las filas de las tablas de catálogo. No son entidades del dominio: el dominio sigue usando sus enum
// (Superficie, EstadoDeBacheo). Estas clases existen para que la base tenga la lista cerrada de valores,
// con un nombre legible para quien la mire desde afuera (QGIS, una consulta a mano), y para que una clave
// foránea rechace lo que no está en la lista.
//
// El código es la clave y no cambia; el nombre y la descripción sí pueden cambiar.
// Valores del catálogo v1 del caso de estudio: ILUSTRATIVOS, el organismo todavía no dio los suyos.

/// <summary>Una fila del catálogo de superficie del tramo (tabla «Superficies»).</summary>
public class ValorDeSuperficie
{
    public Superficie Codigo { get; init; }

    public string Nombre { get; init; } = "";

    public string Descripcion { get; init; } = "";
}

/// <summary>Una fila del catálogo de estado del bacheo (tabla «EstadosDeBacheo»).</summary>
public class ValorDeEstadoDeBacheo
{
    public EstadoDeBacheo Codigo { get; init; }

    public string Nombre { get; init; } = "";

    public string Descripcion { get; init; } = "";
}

/// <summary>
/// Una fila del catálogo de tipos de activo (tabla «TiposDeActivo»). Ninguna tabla la referencia todavía:
/// el bacheo es el único tipo con tabla propia, y los demás llegan en etapas posteriores.
/// </summary>
public class TipoDeActivo
{
    public int Codigo { get; init; }

    public string Nombre { get; init; } = "";

    /// <summary>«Puntual» o «Lineal». Nulo si el catálogo todavía no la fija (alcantarilla y defensa).</summary>
    public string? Naturaleza { get; init; }
}
```

Las tres tablas y su semilla (`src/EJ-N2.9.Tramos.Infrastructure/Persistence/Catalogos/CatalogoConfiguration.cs`). Las filas de superficie y estado salen del `enum`; las de tipos de activo, de la tabla de `Caso-De-Estudio.md` §5.1:

```csharp
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence.Catalogos;

// Las tres tablas del catálogo v1 y sus filas. HasData pone las filas en el modelo: al generar la migración,
// EF Core las escribe como operaciones de datos (InsertData), y desde ahí viajan con la migración por
// cualquier vía (dotnet ef database update, MigrateAsync o el script SQL).
//
// La clave se fija a mano (ValueGeneratedNever): HasData la exige aunque la base pudiera generarla.

/// <summary>Catálogo de superficie: una fila por cada valor del enum Superficie del dominio.</summary>
public class ValorDeSuperficieConfiguration : IEntityTypeConfiguration<ValorDeSuperficie>
{
    public void Configure(EntityTypeBuilder<ValorDeSuperficie> builder)
    {
        builder.ToTable("Superficies");
        builder.HasKey(v => v.Codigo);
        builder.Property(v => v.Codigo).ValueGeneratedNever();
        builder.Property(v => v.Nombre).IsRequired().HasMaxLength(40);
        builder.Property(v => v.Descripcion).IsRequired().HasMaxLength(100);

        // Las filas salen del enum: si el dominio suma un valor, la próxima migración suma su fila.
        builder.HasData(Enum.GetValues<Superficie>().Select(s => new ValorDeSuperficie
        {
            Codigo = s,
            Nombre = s.ToString(),
            Descripcion = s switch
            {
                Superficie.Pavimentada => "Tramo con calzada pavimentada",
                Superficie.NoPavimentada => "Tramo sin pavimentar",
                _ => throw new InvalidOperationException($"Falta la descripción de la superficie {s}."),
            },
        }));
    }
}

/// <summary>Catálogo de estado del bacheo: una fila por cada valor del enum EstadoDeBacheo del dominio.</summary>
public class ValorDeEstadoDeBacheoConfiguration : IEntityTypeConfiguration<ValorDeEstadoDeBacheo>
{
    public void Configure(EntityTypeBuilder<ValorDeEstadoDeBacheo> builder)
    {
        builder.ToTable("EstadosDeBacheo");
        builder.HasKey(v => v.Codigo);
        builder.Property(v => v.Codigo).ValueGeneratedNever();
        builder.Property(v => v.Nombre).IsRequired().HasMaxLength(40);
        builder.Property(v => v.Descripcion).IsRequired().HasMaxLength(100);

        builder.HasData(Enum.GetValues<EstadoDeBacheo>().Select(e => new ValorDeEstadoDeBacheo
        {
            Codigo = e,
            Nombre = e.ToString(),
            Descripcion = e switch
            {
                EstadoDeBacheo.Detectado => "Registrado, sin reparar",
                EstadoDeBacheo.Reparado => "Registrado como reparado",
                _ => throw new InvalidOperationException($"Falta la descripción del estado {e}."),
            },
        }));
    }
}

/// <summary>Catálogo de tipos de activo: los seis del caso, en su orden. No tiene enum en el dominio.</summary>
public class TipoDeActivoConfiguration : IEntityTypeConfiguration<TipoDeActivo>
{
    public void Configure(EntityTypeBuilder<TipoDeActivo> builder)
    {
        builder.ToTable("TiposDeActivo");
        builder.HasKey(t => t.Codigo);
        builder.Property(t => t.Codigo).ValueGeneratedNever();
        builder.Property(t => t.Nombre).IsRequired().HasMaxLength(60);
        builder.Property(t => t.Naturaleza).HasMaxLength(10);

        builder.HasData(
            new TipoDeActivo { Codigo = 1, Nombre = "Bacheo o daño de pavimento", Naturaleza = "Puntual" },
            new TipoDeActivo { Codigo = 2, Nombre = "Señal horizontal", Naturaleza = "Lineal" },
            new TipoDeActivo { Codigo = 3, Nombre = "Señal vertical", Naturaleza = "Puntual" },
            new TipoDeActivo { Codigo = 4, Nombre = "Banquina", Naturaleza = "Lineal" },
            new TipoDeActivo { Codigo = 5, Nombre = "Alcantarilla", Naturaleza = null },
            new TipoDeActivo { Codigo = 6, Nombre = "Defensa", Naturaleza = null });
    }
}
```

El comentario «si el dominio suma un valor, la próxima migración suma su fila» se deduce del mecanismo y del paso 10 (donde el código 3 nuevo salió como `InsertData`); sumar un valor al `enum` no se corrió: SIN VERIFICAR.

La clave foránea del estado (`src/EJ-N2.9.Tramos.Infrastructure/Persistence/Configurations/BacheoConfiguration.cs`, completo; la de EJ-N2.14 más el bloque del catálogo):

```csharp
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence.Catalogos;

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

        // Catálogo cerrado: el estado es el código de una fila de EstadosDeBacheo. Un valor que no está en la
        // lista lo rechaza la base, también si llega por fuera de la aplicación. Restrict: un estado en uso no
        // se borra del catálogo.
        builder.HasOne<ValorDeEstadoDeBacheo>()
            .WithMany()
            .HasForeignKey(b => b.Estado)
            .OnDelete(DeleteBehavior.Restrict);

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

En `TramoConfiguration.cs`, lo único que cambia respecto de EJ-N2.7 es este bloque, debajo de la restricción `CK_Tramos_Superficie`, más el `using Tramos.Infrastructure.Persistence.Catalogos;`:

```csharp
        // La superficie, además, apunta a su fila del catálogo (tabla Superficies, EJ-N2.9): la base tiene la
        // lista con sus nombres. La restricción de arriba ya estaba desde Inicial y queda.
        builder.HasOne<ValorDeSuperficie>()
            .WithMany()
            .HasForeignKey(t => t.Superficie)
            .OnDelete(DeleteBehavior.Restrict);
```

**Lo que quedó en la base** (paso 9, prueba `El_catalogo_queda_en_la_base_con_su_codigo_y_su_nombre`):

```text
 Superficies:
   1 · Pavimentada · Tramo con calzada pavimentada
   2 · NoPavimentada · Tramo sin pavimentar
 EstadosDeBacheo:
   1 · Detectado · Registrado, sin reparar
   2 · Reparado · Registrado como reparado
 TiposDeActivo:
   1 · Bacheo o daño de pavimento · Puntual
   2 · Señal horizontal · Lineal
   3 · Señal vertical · Puntual
   4 · Banquina · Lineal
   5 · Alcantarilla · (sin naturaleza)
   6 · Defensa · (sin naturaleza)
```

**Falla provocada 1: un estado fuera del catálogo, escrito por SQL** (paso 9, `Falla_un_estado_fuera_del_catalogo_escrito_por_SQL_lo_rechaza_la_base_con_23503`). La prueba inserta un bacheo sobre el tramo sembrado `RN99990020` sin pasar por `Bacheo.Crear`, como lo haría otro programa:

```text
 Estado 9: SqlState 23503, restricción FK_Bacheos_EstadosDeBacheo_Estado: insert or update on table "Bacheos" violates foreign key constraint "FK_Bacheos_EstadosDeBacheo_Estado"
 Detalle: Detail redacted as it may contain sensitive data. Specify 'Include Error Detail' in the connection string to include this information.
 Estado 1: entró (1 fila)
```

El detalle de la fila no aparece porque la cadena de conexión no lleva `Include Error Detail`: Npgsql lo oculta por omisión. La superficie 9, con la prueba hermana, da `Superficie 9: SqlState 23514, restricción CK_Tramos_Superficie` (paso 9).

**Falla provocada 2: cambiar el código de un valor en uso** (paso 10, en una copia de la carpeta, que después se borra). Con un bacheo en estado 1 en la base de pruebas:

```bash
sed -i "s/Detectado = 1,/Detectado = 3,/" src/EJ-N2.9.Tramos.Domain/EstadoDeBacheo.cs
dotnet build EJ-N2.9-Catalogo-Y-Semilla.slnx
dotnet ef migrations add CambioDeCodigo --project src/EJ-N2.9.Tramos.Infrastructure \
  --startup-project src/EJ-N2.9.Tramos.WebAPI --output-dir Persistence/Migrations
dotnet ef database update --project src/EJ-N2.9.Tramos.Infrastructure \
  --startup-project src/EJ-N2.9.Tramos.WebAPI --connection "$ConnectionStrings__TramosPruebas"
```

La migración generada (su `Up`, tal como salió):

```text
            migrationBuilder.DeleteData(
                table: "EstadosDeBacheo",
                keyColumn: "Codigo",
                keyValue: 1);

            migrationBuilder.InsertData(
                table: "EstadosDeBacheo",
                columns: new[] { "Codigo", "Descripcion", "Nombre" },
                values: new object[] { 3, "Registrado, sin reparar", "Detectado" });
```

Y la base:

```text
Npgsql.PostgresException (0x80004005): 23001: update or delete on table "EstadosDeBacheo" violates RESTRICT setting of foreign key constraint "FK_Bacheos_EstadosDeBacheo_Estado" on table "Bacheos"
```

`dotnet ef migrations list` deja `20261209100438_CambioDeCodigo (Pending)`, y el catálogo y el bacheo quedan como estaban: estado 1 con una fila, `EstadosDeBacheo` con 1 y 2, tres migraciones en el historial (paso 14).

**Contraste: cambiar la descripción** (paso 11). `"Registrado como reparado"` por `"Reparado en obra"` genera un solo `UpdateData` sobre la fila de código 2. Es la manera de cambiar el texto de un valor sin tocar los datos que lo usan; el nombre, en este ejemplo, sale del `enum` (parte 2).

**EJ-N2.15 (AC, contraste).** La fila 10 del [anexo de mapeos](#anexo-mapeos) ([`Anexo-Mapeos-EF-Core.md`](#anexo-mapeos)) guarda el estado como texto (`HasConversion<string>().HasMaxLength(20)`, columna `character varying(20)`); su salida está en `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/SALIDA.md`, revisión `8c59f17`. Esta sección no la repite.

#### 5. Preguntas guía

- ¿Qué valor del bacheo rechaza la base, y dónde está escrito?
  - *Pista:* «Falla provocada 1», en [T-N2.4.2, parte 4](#t-n2-4-2) (paso 9), y el primer bloque de la parte 2.
- ¿Qué pasa con los datos si cambio el código de un valor? Si de verdad hay que cambiar un código, ¿qué tendría que hacer la migración antes del `DeleteData`, y quién da la correspondencia entre códigos?
  - *Pista:* el segundo bloque de [T-N2.4.2, parte 2](#t-n2-4-2) y «Falla provocada 2» en la parte 4 (paso 10). La migración que traduce códigos no está en la guía: se razona con esa falla.
- El organismo pide llamar «Bacheado» a «Reparado». ¿Qué archivo cambiás, qué operación sale en la migración y cuántas filas de `Bacheos` se tocan?
  - *Pista:* el párrafo del `enum` en [T-N2.4.2, parte 2](#t-n2-4-2) y los puntos clave de la parte 6 (pasos 11 y 15).
- Un compañero propone guardar el estado como texto para que QGIS lo muestre sin unir tablas. ¿Qué gana, qué pierde y qué fila del anexo lo muestra?
  - *Pista:* «El contraste: guardar el texto en vez del código», en [T-N2.4.2, parte 2](#t-n2-4-2), y EJ-N2.15 en la parte 4.
- ¿Cuándo no aplica? Cuando la lista no es cerrada (un dato libre, como las observaciones) o cuando cambia sin que cambie el programa: un catálogo que el organismo edita en caliente no es un dato fijo, y sembrarlo en la migración lo ataría a una versión del código.
  - *Pista:* el primer bloque de [T-N2.4.2, parte 2](#t-n2-4-2) y el límite de Microsoft en [T-N2.4.1, parte 2](#t-n2-4-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El estado se valida sólo en la pantalla o en el dominio | Además, la base lo cierra con una clave foránea a la tabla del catálogo: lo cumple también QGIS (23503 en el paso 9) |
| El número del estado «a mano» en la tabla del catálogo y otro en el `enum` | Las filas salen del `enum` (`Enum.GetValues<…>()`), con la clave fija |
| Renumerar los códigos «para que queden ordenados» | Los códigos no se tocan; la descripción se cambia con un `UpdateData` (paso 11), y el nombre, con el miembro del `enum` |
| `ON DELETE CASCADE` desde el catálogo | `RESTRICT`: un valor en uso no se borra (23001, paso 10) |
| Inventar la naturaleza que falta para completar la tabla | Columna opcional y nulo, con la marca de lo que el organismo todavía no decidió (C5) |

**Antipatrones.** Editar las filas del catálogo directamente en la base; borrar un valor «que nadie usa» sin mirar si alguna fila lo usa; usar el texto del nombre como clave.

**Lo que esta sección no detecta.** El orden en que la base comprueba una restricción de valores y una clave foránea sobre la misma columna: en esta corrida respondió primero la restricción, y eso no se generaliza. Tampoco cubre lo que `Caso-De-Estudio.md` §4.4 y §8 dicen todavía de la versión 1 («La base no restringe sus valores» para el estado): desde EJ-N2.9, en este ejemplo, sí los restringe; los demás ejemplos de la guía no llevan el catálogo.

**Puntos clave.**
- Un catálogo es una lista cerrada; cada valor tiene un código estable, y su nombre puede cambiar (aquí, renombrando el miembro del `enum`).
- En la base, una tabla por catálogo, sembrada en la migración, y una clave foránea desde la columna que lo usa: la cumple también QGIS.
- Cambiar el código no es renombrar: es `DeleteData` + `InsertData`, y `RESTRICT` lo frena con 23001.
- Cambiar la descripción es un `UpdateData` (paso 11). Cambiar el nombre, aquí, es renombrar el miembro del `enum`, y también sale un solo `UpdateData` (paso 15).

#### 7. Anexo

El catálogo no tiene un archivo de plantilla en la guía; lo que se completa es su tabla en la base. Campo por campo:

| Columna o pieza | Pregunta que la completa |
| --- | --- |
| `Codigo` (clave) | ¿Qué número guarda la columna que usa el catálogo, y quién garantiza que no cambie? |
| `Nombre` | ¿Con qué palabra lo ve quien mira la base desde afuera, y coincide con la del contrato de la API? |
| `Descripcion` | ¿Qué es el valor, en una frase del organismo? |
| Columnas opcionales (`Naturaleza`) | ¿Qué falta decidir todavía, y queda nulo en vez de inventado? |
| La clave foránea | ¿Desde qué columna, y con qué acción al borrar (`RESTRICT`)? |
| El origen de las filas | ¿Salen del `enum` del dominio o de una lista propia, y quién la dio? |

**Lista de verificación.**
- [ ] Cada valor del catálogo tiene un código fijo y escrito a mano.
- [ ] La columna que usa el catálogo tiene una clave foránea con `RESTRICT`.
- [ ] Probé un valor fuera de la lista escrito por SQL y la base lo rechazó.
- [ ] Ningún valor inventado: lo que el organismo no dio queda nulo o ILUSTRATIVO, con la marca.

**Fuentes.**
- Microsoft Learn, [*Data Seeding - EF Core*](https://learn.microsoft.com/en-us/ef/core/modeling/data-seeding), «Limitations of model managed data».
- PostgreSQL 18, [*Constraints*](https://www.postgresql.org/docs/18/ddl-constraints.html) («Foreign Keys») y [*PostgreSQL Error Codes*](https://www.postgresql.org/docs/18/errcodes-appendix.html) (clase 23), consultadas el 2026-12-09.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla/` (`SALIDA.md`, 2026-12-09; revisión `aa7a889`); `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` (revisión `8c59f17`); `01-Marco-De-Referencia/Caso-De-Estudio.md` (versión 0.2.0, §4.4, §5).

<a id="t-n2-4-3"></a>
### T-N2.4.3 Datos iniciales de la red

Marca PPS: esencial · Escenarios: E2, E4 · Ejemplos: EJ-N2.9 (AC, ver el ejemplo base de [U-N2.4](#u-n2-4))

#### 1. Resumen ejecutivo

**Qué se aprende.** A sembrar la red mínima con la que el sistema puede recibir su primer tramo y su primer bacheo, y a separarla de los datos de prueba.

**Qué se necesita.** La semilla de [T-N2.4.1](#t-n2-4-1); las entidades `Zona`, `Ruta` y `Tramo` de [U-N1.4](#u-n1-4)<!-- etapa 6 --> y su configuración de [U-N2.1](#u-n2-1).

El alta de un tramo pide que su ruta exista (HC-2), y el alta de un bacheo pide un tramo (HC-5). En una base recién creada no hay ninguno. El Plan de Trabajo de la PPS pide para la tarea 7 «datos iniciales y red» con al menos una ruta con tramos, tomada de la exportación del sistema que el organismo usa hoy<!-- etapa 6: PC:L343 -->; el formato de esa exportación todavía no se conoce. La guía siembra una red sintética, la del conjunto de ejemplo del caso, con el mismo mecanismo que el catálogo: dos zonas, tres rutas y dos tramos. Con eso, el bacheo del caso se carga sobre una base nueva sin cargar nada antes.

#### 2. Definición

**¿Con qué red mínima arranca el sistema para poder cargar un tramo?**

**Respuesta: con los datos iniciales de la red: las zonas, las rutas y al menos una ruta con tramos, sembrados en la migración para que toda base nueva los tenga.**

Resuelve que E1 y E2 puedan empezar sobre una base vacía, y que en E4 la base de otra computadora tenga la misma red que la de desarrollo. En EJ-N2.9 la red sembrada es la de `Caso-De-Estudio.md` §3.1, ILUSTRATIVA y sintética. **Qué no es:** el catálogo, que no es red: el catálogo dice qué valores puede tomar un dato; la red son las filas sobre las que se cargan los activos ([T-N2.4.2](#t-n2-4-2)). Tampoco son datos de prueba: en EJ-N2.9, las pruebas de la categoría `Base` borran su base, la migran y cargan lo suyo; las pruebas contra la base son de [U-N5.4](#u-n5-4)<!-- etapa 6 -->. Y no es la red real del organismo, que llega por su exportación, con un formato y un tamaño todavía SIN VERIFICAR.

**¿Por qué el tramo sembrado lleva un identificador escrito a mano, si en la aplicación lo genera el dominio?**

**Respuesta: porque los datos administrados por el modelo necesitan una clave fija para comparar una migración con la siguiente: con una clave nueva en cada compilación, la herramienta vería filas distintas.**

Microsoft lo pone como límite: «The primary key value needs to be specified even if it's usually generated by the database. It will be used to detect data changes between migrations.» (*Data Seeding - EF Core*). En el caso, el `Guid` del tramo no lo genera la base sino `Tramo.Crear`, pero el problema es el mismo. Que con un `Guid` nuevo cada migración borraría y volvería a insertar los tramos se deduce de esa regla y del paso 10 de [T-N2.4.2](#t-n2-4-2); no se corrió con tramos: SIN VERIFICAR. **Qué no es:** un identificador «especial» de la semilla; es un `Guid` común, elegido para que se lea (`…-999900200000` para `RN99990020`).

Término de apoyo: **datos iniciales**, la parte de la semilla que no es catálogo: las filas de la red con las que el sistema empieza a trabajar.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La ruta `RN9999` ya existe en una base nueva: el alta de HC-2 no pide pasos previos | C4: los dos tramos sembrados cubren las dos superficies |
| E2 | El bacheo del caso se carga sobre `RN99990020`, que trajo la migración (paso 9) | — |
| E3 | QGIS encuentra la red sembrada; la geometría de esos tramos no viene en la semilla («datos iniciales sin geometría», anexos del Plan, L390) | C3: la geometría y QGIS son de los Bloques 1 y 2 |
| E4 | En otra computadora, la red llega con las migraciones (paso 13: Zonas 2, Rutas 3, Tramos 2) | C5: la red sintética reemplaza a la real mientras su exportación no llegue; que falte la red real no prueba que falte la función |
| E5, E6, E7 | No aplica: la captura sin conexión, la revisión en oficina y el paso del problema a las tareas no dependen de la red inicial | — |

En C1, con B, el practicante transcribe la red del caso a `HasData`; con C, la especificación nombra la red mínima y la tarea pide la carga del primer tramo sobre una base nueva como evidencia (criterio de esta guía, por analogía con la metodología de la unidad).

#### 4. Ejemplos concretos

**EJ-N2.9 (AC; ver el ejemplo base de [U-N2.4](#u-n2-4)).** De él, esta sección usa la red de ejemplo y su choque con los datos de prueba (pasos 9 y 14 de `SALIDA.md`).

La red, escrita a mano (`src/EJ-N2.9.Tramos.Infrastructure/Persistence/Semilla/RedDeEjemplo.cs`); la llama `OnModelCreating` del contexto ([T-N2.4.1](#t-n2-4-1)):

```csharp
using Microsoft.EntityFrameworkCore;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence.Configurations;

namespace Tramos.Infrastructure.Persistence.Semilla;

/// <summary>
/// La red mínima con la que arranca una base nueva: dos zonas, tres rutas y dos tramos, los del conjunto de
/// datos de ejemplo del caso de estudio. Son datos SINTÉTICOS (ILUSTRATIVOS): en el organismo, la primera red
/// sale de su propia exportación, cuyo formato no se conoce todavía.
///
/// Como el catálogo, entra al modelo con HasData y la migración la escribe como InsertData. No son datos de
/// prueba: las pruebas cargan los suyos, y no pueden volver a insertar estas filas.
/// </summary>
public static class RedDeEjemplo
{
    // Los tramos tienen Guid, que en la aplicación genera Tramo.Crear. En la semilla se fija a mano: con un
    // Guid nuevo en cada compilación, cada migración nueva borraría y volvería a insertar los tramos.
    public static readonly Guid TramoRN99990020 = Guid.Parse("00000000-0000-0000-0000-999900200000");
    public static readonly Guid TramoRN99990030 = Guid.Parse("00000000-0000-0000-0000-999900300000");

    public static void Sembrar(ModelBuilder modelBuilder)
    {
        // Zona y ruta se crean con sus métodos Crear: la semilla pasa por las mismas reglas que la aplicación.
        modelBuilder.Entity<Zona>().HasData(
            Zona.Crear(1, "Zona Norte"),
            Zona.Crear(2, "Zona Sur"));

        modelBuilder.Entity<Ruta>().HasData(
            Ruta.Crear("RN9999", "Ruta de ejemplo", 1),
            Ruta.Crear("RN9998", "Ruta del puerto", 1),
            Ruta.Crear("RH0001", "Ruta del sur", 2));

        // El tramo no: Tramo.Crear genera un Guid nuevo, y la ruta del tramo (RutaCodigo) es una propiedad que la
        // clase no tiene. Va un objeto anónimo con los nombres de las propiedades del modelo.
        modelBuilder.Entity<Tramo>().HasData(
            new
            {
                Id = TramoRN99990020,
                Codigo = CodigoDeTramo.Crear("RN99990020"),
                Superficie = Superficie.Pavimentada,
                ProgresivaOrigenKm = 0m,
                ProgresivaDestinoKm = 12.5m,
                RutaCodigo = "RN9999",
            },
            new
            {
                Id = TramoRN99990030,
                Codigo = CodigoDeTramo.Crear("RN99990030"),
                Superficie = Superficie.NoPavimentada,
                ProgresivaOrigenKm = 12.5m,
                ProgresivaDestinoKm = 20m,
                RutaCodigo = "RN9999",
            });
    }
}
```

Dos decisiones del código, con su porqué:
- **Zona y ruta pasan por `Crear`.** La semilla cumple las mismas reglas del dominio que la aplicación: un nombre vacío o un código de ruta mal formado fallaría al construir el modelo (deducido de las reglas de `Zona.Crear` y `Ruta.Crear`; no se provocó: SIN VERIFICAR).
- **El tramo va como objeto anónimo.** `RutaCodigo` es una propiedad «en la sombra»: existe en el modelo y no en la clase `Tramo` ([U-N2.1](#u-n2-1)). Microsoft lo prevé: «If the entity type has any properties in shadow state […], an anonymous class can be used to provide the values» (*Data Seeding - EF Core*).

El SQL que sale (paso 5, fragmento):

```text
INSERT INTO "Tramos" ("Id", "Codigo", "ProgresivaDestinoKm", "ProgresivaOrigenKm", "RutaCodigo", "Superficie")
VALUES ('00000000-0000-0000-0000-999900200000', 'RN99990020', 12.5, 0.0, 'RN9999', 1);
INSERT INTO "Tramos" ("Id", "Codigo", "ProgresivaDestinoKm", "ProgresivaOrigenKm", "RutaCodigo", "Superficie")
VALUES ('00000000-0000-0000-0000-999900300000', 'RN99990030', 20.0, 12.5, 'RN9999', 2);
```

**La red sirve para cargar sin cargar nada antes** (paso 9, `Con_la_red_sembrada_el_bacheo_del_caso_se_carga_sin_cargar_nada_antes`). Sobre una base recién migrada, la prueba lee el tramo que trajo la migración y le carga el bacheo de HC-5:

```text
 Tramo de la semilla: RN99990020, Pavimentada, de 0.000 a 12.500 km
 SQL> INSERT INTO "Bacheos" ("Id", "AreaM2", "Estado", "ProgresivaKm", "TramoId")
```

**La semilla choca con los datos de prueba.** Las pruebas que vienen de EJ-N2.7 cargaban zonas y rutas; con la red sembrada, esas filas ya están y la clave primaria las rechazaría. Por eso, en EJ-N2.9, las pruebas heredadas dejaron de cargarlas, y la prueba del alta usa `RN99980010`, sobre la ruta sembrada `RN9998`, que no tiene tramos, porque `RN99990030` ya lo trae la semilla (`SALIDA.md`, «Lo que sirve a quien escribe»; `BaseMigradaTests.cs`). El paso 9 lo muestra: «Tramo RN99980010, estado después del alta: Unchanged; RutaCodigo = RN9998».

**Lo que quedó** (paso 14, base `tramos`):

```text
   Codigo   | Superficie | ProgresivaOrigenKm | ProgresivaDestinoKm | RutaCodigo 
------------+------------+--------------------+---------------------+------------
 RN99990020 |          1 |              0.000 |              12.500 | RN9999
 RN99990030 |          2 |             12.500 |              20.000 | RN9999
```

#### 5. Preguntas guía

- ¿De dónde sale la primera ruta?
  - *Pista:* el primer bloque de [T-N2.4.3, parte 2](#t-n2-4-3).
- ¿Qué dato sintético reemplaza al real en la guía, y qué tiene que conservar del real para que el código no cambie cuando llegue?
  - *Pista:* el segundo bloque de [T-N2.4.3, parte 2](#t-n2-4-3) y lo que la parte 3 dice de C5.
- Llega la exportación real: 40 rutas y 900 tramos. ¿Sigue siendo `HasData` el lugar? Pensalo con los límites de Microsoft («Data that is large», «seeding data gets captured in migration snapshots») y con la vía de aplicación por script ([T-N2.4.1](#t-n2-4-1)). Es una pregunta abierta del temario, no tiene respuesta medida.
  - *Pista:* no tiene respuesta medida en la guía: se razona con el límite y el «Criterio» de [T-N2.4.1, parte 2](#t-n2-4-1), y con el script de [T-N2.3.2](#t-n2-3-2).
- Una prueba nueva carga la zona 1 y falla con una clave repetida. ¿Qué cambió en la base de pruebas desde que existe la semilla?
  - *Pista:* «La semilla choca con los datos de prueba», en [T-N2.4.3, parte 4](#t-n2-4-3), y la tabla de la parte 6.
- ¿Cuándo no aplica? Cuando la red ya existe: en una base que recibió la exportación real, la red sintética sobra, y sembrarla en la misma migración la mezclaría con la real. Cómo separarlas en ese momento no lo resuelve esta guía.
  - *Pista:* lo que [T-N2.4.3, parte 3](#t-n2-4-3) dice de C5, y el primer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La red se carga con un script de `psql` que tiene cada uno | La red va en la migración y llega a toda base |
| `Guid.NewGuid()` en la semilla | `Guid` fijo y legible, declarado una vez y reutilizado por las pruebas (`RedDeEjemplo.TramoRN99990020`) |
| Filas sembradas con `new Zona { … }` que se saltean las reglas | `Zona.Crear` y `Ruta.Crear`: la semilla pasa por las mismas reglas |
| Las pruebas insertan otra vez las filas sembradas | Las pruebas usan la red sembrada o datos propios que no chocan (`RN99980010`) |
| Una «red de ejemplo» con códigos que parecen reales | Datos sintéticos, marcados ILUSTRATIVOS, del conjunto del caso |

**Antipatrones.** Sembrar datos reales del organismo en el repositorio; sembrar la geometría de los tramos sin el sistema de referencia decidido; usar la red sembrada como dato de prueba que una prueba modifica.

**Lo que esta sección no detecta.** Que la red real quepa en este mecanismo: su formato y su tamaño siguen SIN VERIFICAR. Tampoco comprueba el formato del código del tramo en la base: es un límite de la versión 1 del caso (`Caso-De-Estudio.md` §8).

**Puntos clave.**
- La red mínima (zonas, rutas y al menos una ruta con tramos) es lo que permite la primera alta sobre una base nueva.
- Va en la migración, con el mismo mecanismo que el catálogo, y con claves fijas.
- En la guía es sintética; la real llega por la exportación del organismo.
- La semilla no reemplaza los datos de prueba, y las pruebas tienen que contar con ella.

#### 7. Anexo

La red inicial no tiene plantilla propia; lo que se comenta es la tabla de la red que se siembra. Campo por campo:

| Campo | Pregunta que lo completa |
| --- | --- |
| Zonas (número y nombre) | ¿Qué zonas hacen falta para que exista al menos una ruta, y quién da su número? |
| Rutas (código, nombre, zona) | ¿Hay al menos una ruta con tramos y una sin tramos para las altas? ¿Los códigos respetan el formato del diccionario? |
| Tramos (`Guid`, código, superficie, progresivas, ruta) | ¿El `Guid` está fijo? ¿El código empieza con el de su ruta? ¿Están las dos superficies? |
| Origen | ¿Sintético (ILUSTRATIVO) o de la exportación del organismo, con su fecha? |
| Geometría | ¿Viene o no viene? Los datos iniciales del compromiso van sin geometría |

**Lista de verificación.**
- [ ] Toda ruta sembrada tiene su zona sembrada antes.
- [ ] Todo tramo sembrado tiene un `Guid` fijo y su ruta sembrada.
- [ ] Sobre una base nueva, el alta de un tramo y de un bacheo funciona sin cargar nada antes.
- [ ] Las pruebas no vuelven a insertar filas sembradas.
- [ ] Los datos son sintéticos y llevan la marca ILUSTRATIVO.

**Fuentes.**
- Microsoft Learn, [*Data Seeding - EF Core*](https://learn.microsoft.com/en-us/ef/core/modeling/data-seeding).
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla/` (`SALIDA.md`, 2026-12-09; revisión `aa7a889`) y `01-Marco-De-Referencia/Caso-De-Estudio.md` (versión 0.2.0, §3.1, §8).
