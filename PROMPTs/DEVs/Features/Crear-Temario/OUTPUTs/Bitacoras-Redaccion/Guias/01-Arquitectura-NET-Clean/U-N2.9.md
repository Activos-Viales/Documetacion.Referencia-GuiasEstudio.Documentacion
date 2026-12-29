**Sección 3 · Contraste**

<a id="u-n2-9"></a>
## U-N2.9 Contraste: un DAO tradicional que propaga la transacción, frente a la unidad de trabajo de EF Core

Marca PPS: opcional (el Plan de Trabajo de la PPS no lo necesita, como las transacciones explícitas de [T-N2.1.3](#t-n2-1-3); el temario de las guías)<!-- etapa 6: ART §5.1.3, ficha de U-N2.9 -->

**Qué es.** El alta de un bacheo puede escribir en dos tablas: el bacheo nuevo y un cambio en su tramo. Si la segunda escritura falla, la base puede quedar a medias: el bacheo registrado y el tramo sin cambiar. Con EF Core, una sola llamada a `SaveChangesAsync` evita eso sin que se vea cómo ([T-N2.1.3](#t-n2-1-3)). Este capítulo escribe la misma alta sin ORM, con el SQL a mano, para que se vea quién abre la transacción, quién la pasa y quién la confirma, y compara tres lugares donde puede vivir esa garantía: el contexto de EF, el servicio y la base. Cierra con dos transacciones al mismo tiempo: qué ve una de lo que escribe y confirma la otra, según el nivel de aislamiento que pidió.

**Para quién.** Quien ya escribió la porción del bacheo (E2) con EF Core y va a encontrarse con código de acceso a datos escrito a mano: un sistema anterior, un ejemplo de internet, o QGIS escribiendo en la misma base. Sirve con el método tradicional y con SDD (C1). Es opcional para la PPS: la guía enseña EF Core, y este capítulo es el contraste que explica qué hace EF por vos. E1 a E7 son los escenarios del caso y C1 a C5, los contextos que cambian la respuesta; los define el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 -->, [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Escribir la misma alta de dos tablas con un DAO sobre Npgsql que recibe la transacción y con EF Core, provocar un fallo en la segunda escritura y explicar, con la captura de la base, qué quedó y quién lo decidió. Se comprueba con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»<!-- etapa 6: PA:L239 -->, en la parte que toca a la base: la integración contra PostgreSQL con PostGIS que muestra qué queda tras cada variante. Y con una pregunta de identificación: dada una firma con la transacción como parámetro, decir quién la abre y quién la confirma (el temario de las guías)<!-- etapa 6: ART §5.1.3, ficha de U-N2.9 -->. Del último tema, [T-N2.9.4](#t-n2-9-4), deja explicar con una corrida de dos sesiones qué ve cada una según el nivel que pidió, y atrapar el 40001 de SERIALIZABLE para correr la transacción entera de nuevo.

**Qué hay que saber antes.**
- [U-N2.7](#u-n2-7) (guía 1, EF Core): el contexto y su vida ([T-N2.7.1](#t-n2-7-1)) y el seguimiento de cambios ([T-N2.7.2](#t-n2-7-2)).
- [T-N2.1.3](#t-n2-1-3) (guía 1, confirmación y unidad de trabajo): `SaveChangesAsync` y quién confirma.
- [U-N1.5](#u-n1-5)<!-- etapa 6 --> (guía 1, el caso de uso): el repositorio como puerto ([T-N1.5.2](#t-n1-5-2)<!-- etapa 6 -->) y el caso de uso con dos entidades, el alta del bacheo ([T-N1.5.4](#t-n1-5-4)<!-- etapa 6 -->).
- Para correr el ejemplo: la base en un contenedor ([U-N6.2](#u-n6-2)<!-- etapa 6 -->, complemento de Entorno) y el proveedor de PostgreSQL para .NET ([T-N2.2.1](#t-n2-2-1)).
- Leer un `INSERT` y un `UPDATE` de SQL: se da por sabido; ninguna unidad del temario enseña SQL desde cero (deuda anotada para el temario).
- La historia HC-5 (alta de un bacheo) y el diccionario de datos v1, filas del tramo y del bacheo: se dan hechos en `Caso-De-Estudio.md` (§3.2, §4.3 y §4.4).

**Ejemplo base: EJ-N2.17, la misma alta en siete variantes.** Atraviesa las tres primeras secciones; cada una lo nombra por id y usa sus variantes. La cuarta, [T-N2.9.4](#t-n2-9-4), usa su propio ejemplo, EJ-N2.18, con dos sesiones contra la misma base.
- **Estado:** AC, construido y con salida capturada.
- **Qué demuestra:** la misma alta de dos tablas, escrita con un DAO y con EF Core, con un fallo provocado en la segunda escritura, y lo que queda en la base después de cada variante. El alta registra un bacheo en un tramo **incompleto** (sin código) y, en el mismo acto, lo completa: le pone su código y, con él, su ruta. Son dos escrituras: el `INSERT` del bacheo y el `UPDATE` del tramo.
- **Precondiciones:** el SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; los paquetes de `Directory.Packages.props` de la raíz del repo (`Microsoft.EntityFrameworkCore` y `Microsoft.EntityFrameworkCore.Relational` 10.0.12, `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3; `Npgsql` 10.0.3 llega con el proveedor); una base PostgreSQL vacía (la corrida usó `postgis/postgis:18-3.7`, PostgreSQL 18.7). El programa borra y vuelve a crear sus cuatro tablas: no se corre contra una base con datos.
- **Resultado esperado** (medido en su `SALIDA.md`): con un código libre, las siete variantes escriben las dos tablas; con un código repetido, la base rechaza el `UPDATE` del tramo con `23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"`, y quedan a medias A, B-2 y C-1, mientras que en B, C, B-1 y D no queda nada.
- **No es una copia de la cadena:** es un solo proyecto de consola, con una carpeta por capa y un tramo y un bacheo reducidos a lo que el contraste necesita. Las cuatro tablas son las que dejan las migraciones `Inicial` y `Bacheos` de la cadena (EJ-N3.3), escritas a mano en `Base/esquema.sql`, porque en el mundo del DAO el SQL lo escribe uno.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/` del repo de guías, con su `README.md` y su `SALIDA.md`, capturada el 2026-12-09 con el SDK 10.0.403; revisión `264647b` del repo de guías.

| Letra | Variante | Sección que la usa |
| --- | --- | --- |
| A | DAO sin transacción | [T-N2.9.1](#t-n2-9-1) |
| B | DAO con la transacción propagada | [T-N2.9.2](#t-n2-9-2) |
| B-1 | El servicio abre la transacción y no se la pasa a los DAO | [T-N2.9.2](#t-n2-9-2) |
| B-2 | El servicio abre la transacción y un DAO abre su propia conexión | [T-N2.9.2](#t-n2-9-2) |
| C | EF Core, un `SaveChangesAsync` | [T-N2.9.3](#t-n2-9-3) |
| C-1 | EF Core, dos `SaveChangesAsync` | [T-N2.9.3](#t-n2-9-3) |
| D | Un procedimiento en la base, con un solo `CALL` (forma propia del ejemplo) | [T-N2.9.3](#t-n2-9-3) |

A, B y C son las tres del temario<!-- etapa 6: ART §5.1.3, EJ-N2.17 -->. B-1, B-2, C-1 y D se sumaron para responder las preguntas guía del capítulo y la tercera fila de [T-N2.9.3](#t-n2-9-3). El mismo proyecto trae, además, las variantes de [T-N2.7.6](#t-n2-7-6) (D-EF y su control D-EF-1, INY, Q, F-1, F-2 y P-OUT): SQL propio llamado desde el contexto de EF Core. Esta unidad no las usa, y la tabla sigue con las siete.

```mermaid
flowchart LR
  subgraph App[Programa .NET]
    S[Servicio del alta<br/>Application]
    DT[TramoDao]
    DB[BacheoDao]
    CX[ContrasteDbContext<br/>EF Core 10.0.12]
  end
  S -->|B: conexión y transacción| DT
  S -->|B: conexión y transacción| DB
  S -->|C: Add, Completar, SaveChangesAsync| CX
  DT --> PG[(PostgreSQL 18.7)]
  DB --> PG
  CX --> PG
  S -->|D: un CALL| PG
```

Las flechas dicen quién le habla a quién en cada variante; el ejemplo es un solo proyecto, así que no son referencias de proyecto como las de [T-N1.1.2](#t-n1-1-2)<!-- etapa 6 -->.

**El cambio de estado del tramo.** La ficha del temario pide «alta de un bacheo y cambio de estado de su tramo» (el temario de las guías)<!-- etapa 6: ART §5.1.3, EJ-N2.17 -->. El diccionario de datos v1 no le da al tramo un campo de estado; el único estado que nombra es «incompleto», un tramo sin código, que sólo puede llegar desde QGIS (`Caso-De-Estudio.md` §4.3, fila «Código»). El ejemplo usa ese: el cambio de estado es completar el tramo. La historia que completa tramos es de los Bloques 1 y 2 y todavía no está escrita (`Caso-De-Estudio.md` §8): aquí se usa sólo como segunda escritura, y sus datos son ILUSTRATIVOS. El fallo, en cambio, lo da una regla del diccionario: el código del tramo no se repite, y la base lo hace cumplir con su índice único.

**Temas.** [T-N2.9.1 El DAO tradicional](#t-n2-9-1) · [T-N2.9.2 La transacción propagada](#t-n2-9-2) · [T-N2.9.3 Tres lugares para la atomicidad](#t-n2-9-3) · [T-N2.9.4 Niveles de aislamiento](#t-n2-9-4)

<a id="t-n2-9-1"></a>
### T-N2.9.1 El DAO tradicional

Marca PPS: opcional · Escenarios: E2 · Ejemplos: EJ-N2.17 (AC, ejemplo base: los dos DAO y la variante A)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir el acceso a datos de una tabla sin ORM: el SQL a mano, los parámetros, la lectura de la fila y la construcción del objeto. Y a ver qué deja de hacer por vos EF Core cuando no está.

**Qué se necesita.** El repositorio de [T-N1.5.2](#t-n1-5-2)<!-- etapa 6 --> y el seguimiento de cambios de [T-N2.7.2](#t-n2-7-2). Para correr el ejemplo, una base PostgreSQL vacía.

Hasta acá, EF Core armó cada `INSERT` y cada `UPDATE`, siguió los cambios y confirmó. Un objeto de acceso a datos tradicional no hace nada de eso: ejecuta el SQL que le escribiste y te devuelve lo que leyó. Esta sección escribe dos, uno para el tramo y otro para el bacheo, y hace el alta con ellos sin abrir ninguna transacción. Con un código repetido, el resultado es el que este capítulo quiere evitar: el bacheo queda y el tramo no cambia.

#### 2. Definición

**¿Qué escribo yo cuando no hay un ORM que arme el SQL ni siga los cambios?**

**Respuesta: una clase por tabla, con el SQL de cada operación escrito a mano, que lo ejecuta con los parámetros que recibe y arma los objetos con las filas que lee: un objeto de acceso a datos, o DAO (*Data Access Object*).**

Resuelve dónde va el SQL cuando nadie lo genera: en un solo lugar por tabla, fuera del servicio y fuera de la pantalla. El DAO no sabe de casos de uso: ejecuta lo que se le pide. Un **ORM** (*object-relational mapper*) «traduce objetos a filas y al revés, y además sigue los cambios de los objetos que entregó para confirmarlos juntos»; su vecino, el **micro-ORM**, «hace sólo la mitad: recibe el SQL escrito a mano, ejecuta y materializa los objetos del resultado; no arma la consulta, no sigue nada y no confirma nada» (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`<!-- etapa 6: ARQ:L1613 -->). El DAO de esta sección hace todavía menos que un micro-ORM: también materializa a mano. **Materializar** es armar un objeto con los valores de una fila; aquí lo hace `Tramo.DesdeLaBase`. **Qué no es:** el repositorio de Clean ([T-N1.5.2](#t-n1-5-2)<!-- etapa 6 -->). El repositorio es un puerto del dominio, uno por raíz de agregado, con la forma que pide el caso de uso; el DAO es un detalle de Infrastructure, uno por tabla, con la forma de las órdenes SQL. Un repositorio puede implementarse con DAO por dentro, pero el caso de uso no se entera. El ejemplo de este capítulo omite el repositorio a propósito, para que se vea la transacción: su servicio usa los DAO directo, y eso tiene un precio ([T-N2.9.2](#t-n2-9-2)).

**Si mando una orden a la base sin haber abierto nada, ¿cuándo queda escrita?**

**Respuesta: apenas termina bien: la base envuelve cada orden suelta en su propia transacción y la confirma sola.**

Resuelve por qué el alta de la variante A queda a medias. «PostgreSQL actually treats every SQL statement as being executed within a transaction. If you do not issue a `BEGIN` command, then each individual statement has an implicit `BEGIN` and (if successful) `COMMIT` wrapped around it» ([PostgreSQL 18, *Transactions*](https://www.postgresql.org/docs/18/tutorial-transactions.html)). Cuando cada DAO abre su conexión y manda su orden, cada orden es una transacción: el `INSERT` del bacheo ya está confirmado cuando el `UPDATE` del tramo falla, y nadie lo deshace. Este modo, en que cada orden se confirma sola, se llama *autocommit*; así lo nombra, por ejemplo, la consola de PostgreSQL, `psql`, en su variable `AUTOCOMMIT`: «When `on` (the default), each SQL command is automatically committed upon successful completion» ([PostgreSQL 18, *psql*](https://www.postgresql.org/docs/18/app-psql.html)). **Qué no es:** «no hay transacción». Hay una por orden; lo que falta es una que agrupe las dos.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Un alta de una sola escritura con un DAO no queda a medias: cada orden es su transacción. La guía la hace con EF Core ([T-N2.1.3](#t-n2-1-3)) | — |
| E2 | El alta del bacheo con su segunda escritura escrita a mano: dónde va el SQL y por qué, sin transacción, queda a medias | C1: ver el párrafo de abajo. C5: el tramo incompleto es un estado de carga del dato; aquí sólo se usa como segunda escritura |
| E3 | QGIS escribe en las mismas tablas con su propia conexión, como un DAO más: lo que la aplicación agrupe en su transacción no alcanza a QGIS | La edición desde QGIS es de [U-N2.5](#u-n2-5) y del complemento de Mapas |
| E4 | El esquema de `Base/esquema.sql` se crea a mano en cada corrida; en el caso de estudio, el esquema lo crean las migraciones ([U-N2.3](#u-n2-3)) | C3 |
| E5 a E7 · No aplica | E5 guarda en el teléfono con su propia base local; E6 es de la extensión `X`; E7 decide qué construir antes del código | — |

En C1: con el método tradicional (B), el practicante escribe los dos DAO y provoca el fallo; con SDD (C), la tarea pide la captura de la base después de la variante A como evidencia (el temario de las guías)<!-- etapa 6: ART §5.1.3, metodología de U-N2.9 -->.

#### 4. Ejemplos concretos

**EJ-N2.17 (ejemplo base), los DAO y la variante A.** Lo que se escribe a mano en esta sección son los dos DAO, en `src/EJ-N2.17.Contraste/Infrastructure/Dao/`. Cada operación tiene dos firmas: sin transacción, que abre su propia conexión, y con la conexión y la transacción de quien llama, que usa la sección siguiente. `NpgsqlDataSource` es el objeto de Npgsql que reparte conexiones a la base a partir de la cadena de conexión.

```csharp
// src/EJ-N2.17.Contraste/Infrastructure/Dao/TramoDao.cs
using Contraste.Domain;
using Npgsql;

namespace Contraste.Infrastructure.Dao;

/// <summary>
/// El DAO del tramo: una clase por tabla, con el SQL escrito a mano sobre Npgsql. No arma la consulta,
/// no sigue los cambios y no confirma nada: ejecuta lo que se le pide y materializa lo que lee.
/// Cada operación tiene dos firmas: sin transacción (abre su propia conexión y la base confirma sola cada orden)
/// y con la conexión y la transacción de quien la llama (la transacción propagada).
/// </summary>
public class TramoDao(NpgsqlDataSource fuente)
{
    private const string Leer =
        """SELECT "Id", "Codigo", "RutaCodigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm" FROM "Tramos" WHERE "Id" = $1""";

    private const string Completar =
        """UPDATE "Tramos" SET "Codigo" = $1, "RutaCodigo" = $2 WHERE "Id" = $3""";

    // ---- Sin transacción: cada método abre y cierra su conexión.

    public async Task<Tramo?> ObtenerAsync(Guid id)
    {
        await using var conexion = await fuente.OpenConnectionAsync();
        return await ObtenerAsync(id, conexion, null);
    }

    public async Task CompletarAsync(Tramo tramo)
    {
        await using var conexion = await fuente.OpenConnectionAsync();
        Bitacora.Dao("UPDATE \"Tramos\" SET \"Codigo\" …   (conexión propia, sin transacción)");
        await EjecutarCompletarAsync(tramo, conexion, null);
    }

    // ---- Con la transacción propagada: la conexión y la transacción son de quien llama.

    public async Task<Tramo?> ObtenerAsync(Guid id, NpgsqlConnection conexion, NpgsqlTransaction? transaccion)
    {
        await using var orden = new NpgsqlCommand(Leer, conexion, transaccion);
        orden.Parameters.AddWithValue(id);
        await using var fila = await orden.ExecuteReaderAsync();
        if (!await fila.ReadAsync())
            return null;
        return Tramo.DesdeLaBase(
            fila.GetGuid(0),
            fila.IsDBNull(1) ? null : fila.GetString(1),
            fila.IsDBNull(2) ? null : fila.GetString(2),
            (Superficie)fila.GetInt32(3),
            fila.GetDecimal(4),
            fila.GetDecimal(5));
    }

    public async Task CompletarAsync(Tramo tramo, NpgsqlConnection conexion, NpgsqlTransaction? transaccion)
    {
        Bitacora.Dao("UPDATE \"Tramos\" SET \"Codigo\" …   (conexión del servicio, "
                     + (transaccion is null ? "sin pasarle la transacción)" : "con su transacción)"));
        await EjecutarCompletarAsync(tramo, conexion, transaccion);
    }

    private static async Task EjecutarCompletarAsync(Tramo tramo, NpgsqlConnection conexion, NpgsqlTransaction? transaccion)
    {
        await using var orden = new NpgsqlCommand(Completar, conexion, transaccion);
        orden.Parameters.AddWithValue(tramo.Codigo!);
        orden.Parameters.AddWithValue(tramo.RutaCodigo!);
        orden.Parameters.AddWithValue(tramo.Id);
        await orden.ExecuteNonQueryAsync();
    }
}
```

```csharp
// src/EJ-N2.17.Contraste/Infrastructure/Dao/BacheoDao.cs
using Contraste.Domain;
using Npgsql;

namespace Contraste.Infrastructure.Dao;

/// <summary>
/// El DAO del bacheo. Las mismas dos firmas que el del tramo: sin transacción, o con la de quien llama.
/// </summary>
public class BacheoDao(NpgsqlDataSource fuente)
{
    private const string Insertar =
        """INSERT INTO "Bacheos" ("Id", "TramoId", "ProgresivaKm", "AreaM2", "Estado") VALUES ($1, $2, $3, $4, $5)""";

    // ---- Sin transacción: abre su conexión, y la base confirma el INSERT apenas termina.
    public async Task InsertarAsync(Bacheo bacheo)
    {
        await using var conexion = await fuente.OpenConnectionAsync();
        Bitacora.Dao("INSERT INTO \"Bacheos\" …   (conexión propia, sin transacción)");
        await EjecutarAsync(bacheo, conexion, null);
    }

    // ---- Con la transacción propagada: la firma cambia, y cada llamada lleva la conexión y la transacción.
    public async Task InsertarAsync(Bacheo bacheo, NpgsqlConnection conexion, NpgsqlTransaction? transaccion)
    {
        Bitacora.Dao("INSERT INTO \"Bacheos\" …   (conexión del servicio, "
                     + (transaccion is null ? "sin pasarle la transacción)" : "con su transacción)"));
        await EjecutarAsync(bacheo, conexion, transaccion);
    }

    private static async Task EjecutarAsync(Bacheo bacheo, NpgsqlConnection conexion, NpgsqlTransaction? transaccion)
    {
        await using var orden = new NpgsqlCommand(Insertar, conexion, transaccion);
        orden.Parameters.AddWithValue(bacheo.Id);
        orden.Parameters.AddWithValue(bacheo.TramoId);
        orden.Parameters.AddWithValue(bacheo.ProgresivaKm);
        orden.Parameters.AddWithValue(bacheo.AreaM2);
        orden.Parameters.AddWithValue((int)bacheo.Estado);
        await orden.ExecuteNonQueryAsync();
    }
}
```

Tres cosas que EF hacía y aquí escribís vos: los nombres de tabla y de columna en cada orden (entre comillas dobles, escritos igual que en `Base/esquema.sql`, que los crea así); los parámetros posicionales `$1`, `$2`, en el orden en que se agregan, que separan los valores del texto SQL; y la lectura columna por columna, con `IsDBNull` para el código y la ruta, que faltan en un tramo incompleto. `Bitacora.Dao` sólo escribe en la consola lo que pasa, para que la salida lo muestre.

El tramo y el bacheo son los de la cadena reducidos ([T-N1.5.4](#t-n1-5-4)<!-- etapa 6 -->): `Bacheo.Crear` recibe el tramo y comprueba que la progresiva esté dentro; `Tramo.Completar` le pone el código y la ruta, y rechaza un tramo que ya tiene código o un código mal formado. Están completos en `src/EJ-N2.17.Contraste/Domain/`.

El servicio de la variante A, en `src/EJ-N2.17.Contraste/Application/AltasConDao.cs`, llama a las firmas sin transacción:

```csharp
// src/EJ-N2.17.Contraste/Application/AltasConDao.cs (fragmento: variante A)
/// <summary>A · Sin transacción: cada DAO abre su conexión y la base confirma cada orden apenas termina.</summary>
public async Task SinTransaccionAsync(Guid tramoId, decimal progresivaKm, decimal areaM2, string codigo)
{
    var tramo = await tramos.ObtenerAsync(tramoId) ?? throw new DomainException("El tramo no existe.");
    var bacheo = Bacheo.Crear(tramo, progresivaKm, areaM2);
    tramo.Completar(codigo);

    await bacheos.InsertarAsync(bacheo);   // primera escritura: queda confirmada
    await tramos.CompletarAsync(tramo);    // segunda escritura: si falla, la primera ya no se deshace
}
```

El alta no pregunta si el código ya existe, a propósito, para que el fallo llegue a la base. En la cadena, esa pregunta la hace el caso de uso antes de escribir ([T-N2.1.3](#t-n2-1-3)).

Resultado de la variante A (`SALIDA.md`, «Salida completa»). Con el código libre `RN99990030`, las dos escrituras quedan. Con `RN99990020`, que ya tiene otro tramo:

```text
--- A, código repetido: bacheo en 15 km, 1.80 m², y el tramo pasa a RN99990020
    [DAO]      INSERT INTO "Bacheos" …   (conexión propia, sin transacción)
    [DAO]      UPDATE "Tramos" SET "Codigo" …   (conexión propia, sin transacción)
    Resultado: PostgresException, 23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"
    Captura de la base:
      Bacheos: ProgresivaKm=15.000  AreaM2=1.80  Estado=1
      Tramo de 12,5 a 20 km: Codigo=NULL  RutaCodigo=NULL  (incompleto)
```

El bacheo quedó y el tramo sigue incompleto: la base está a medias. 23505 es el código de PostgreSQL para una clave única repetida, y `IX_Tramos_Codigo` es el índice único del código del tramo.

Dónde: EJ-N2.17, `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/`, `SALIDA.md`, variante A; SDK 10.0.403, PostgreSQL 18.7, 2026-12-09; revisión `264647b`.

Para correrlo (`SALIDA.md`, «Qué se corrió»), desde la raíz del repo de guías se abren dos contenedores, la base y el SDK; las órdenes que siguen al primer bloque se escriben adentro del segundo. El programa corre las siete variantes, cada una con el código libre y con el repetido (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n2-17-pg -e POSTGRES_PASSWORD=guias -e POSTGRES_DB=contraste \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n2-17-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Contraste=Host=localhost;Port=5432;Database=contraste;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# al terminar
docker stop ej-n2-17-pg
```

Adentro del SDK, desde la carpeta del ejemplo:

```bash
dotnet build EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo.slnx
dotnet run --no-build --project src/EJ-N2.17.Contraste
```

#### 5. Preguntas guía

- ¿Qué tres trabajos hace EF Core en el alta que el DAO te deja a vos? Señalalos en `TramoDao.cs`.
  *Pista:* [T-N2.9.1, parte 4](#t-n2-9-1), el párrafo que sigue a los dos DAO; y, en la parte 2, qué hace un ORM y qué deja de hacer el DAO.
- ¿Por qué la variante A deja el bacheo en la base si la segunda orden falló? Respondé con lo que hace la base con una orden suelta.
  *Pista:* la segunda pregunta de la [parte 2](#t-n2-9-1), con su cita de PostgreSQL, y el resultado de la variante A al final de la parte 4.
- Si cambiás el orden de las dos escrituras (primero el tramo, después el bacheo), ¿qué queda con el código repetido? No está corrido: razonalo y, si querés, correlo con el ejemplo.
  *Pista:* no está corrido en la guía: se razona con la segunda pregunta de la [parte 2](#t-n2-9-1) y el servicio de la variante A de la parte 4, y se responde con la corrida de EJ-N2.17 con las dos llamadas de `AltasConDao.cs` invertidas.
- ¿Qué diferencia hay entre `TramoDao` e `ITramoRepository`? ¿Quién conoce a cada uno?
  *Pista:* el «Qué no es» de la primera pregunta de la [parte 2](#t-n2-9-1) y la primera fila de la tabla de la parte 6.
- ¿Cuándo no aplica? Cuando el proyecto usa EF Core, como el caso de estudio: el DAO es el contraste, no la forma de la guía. Y una sola escritura no necesita agruparse: con un DAO, ya es su propia transacción.
  *Pista:* la fila E1 de la [parte 3](#t-n2-9-1) y la segunda pregunta de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El SQL armado sumando textos con los valores del usuario | El SQL fijo, con parámetros `$1`, `$2` |
| El servicio arma el SQL y abre las conexiones | El SQL vive en el DAO de su tabla; el servicio llama métodos |
| «El DAO es mi repositorio» | El DAO es por tabla, en Infrastructure; el repositorio es un puerto por agregado y puede usar el DAO por dentro |
| Dos escrituras que van juntas, cada una con su conexión | Las dos en una transacción ([T-N2.9.2](#t-n2-9-2)) |

**Antipatrones.** Leer una columna que admite nulos sin preguntar `IsDBNull`; repetir el mismo SQL en varios DAO; creer que, sin `BEGIN`, no hubo transacción.

**Puntos clave.**
- El DAO ejecuta y materializa; no arma, no sigue y no confirma.
- Sin una transacción que las agrupe, cada orden se confirma sola.
- La variante A deja la base a medias: es el problema del capítulo.

#### 7. Anexo

Plantilla comentada de un DAO, una por tabla:

| Campo | Pregunta que lo completa |
| --- | --- |
| Tabla | ¿Qué tabla atiende, con qué nombre exacto en la base? |
| Órdenes | ¿Qué SQL manda cada método, con qué parámetros y en qué orden? |
| Firmas | ¿Tiene firma sin transacción, con la conexión y la transacción de quien llama, o las dos? |
| Materialización | ¿Qué columnas lee, cuáles pueden venir nulas y qué método del dominio arma el objeto? |
| Qué no hace | ¿Quién decide confirmar? Nunca el DAO |

**Lista de verificación.**
- [ ] Ninguna orden mezcla valores del usuario con el texto SQL.
- [ ] Cada columna que admite nulos se lee con `IsDBNull`.
- [ ] El DAO no abre ni confirma una transacción por su cuenta.
- [ ] Las escrituras que van juntas no usan la firma sin transacción.

**Fuentes.** `ARQ`<!-- etapa 6: ARQ:L1613 -->, en [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (versión 2.5.0, revisión `19fa5b9`, consultado el 2026-12-09); [PostgreSQL 18, *Transactions*](https://www.postgresql.org/docs/18/tutorial-transactions.html), consultado el 2026-12-09; [PostgreSQL 18, *psql*](https://www.postgresql.org/docs/18/app-psql.html), variable `AUTOCOMMIT`, consultado el 2026-12-09; `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/SALIDA.md`, variante A, revisión `264647b`; `Caso-De-Estudio.md`, §4.3 y §4.4.

<a id="t-n2-9-2"></a>
### T-N2.9.2 La transacción propagada

Marca PPS: opcional · Escenarios: E2 · Ejemplos: EJ-N2.17 (ver [T-N2.9.1](#t-n2-9-1)): las variantes B, B-1 y B-2

#### 1. Resumen ejecutivo

**Qué se aprende.** A agrupar las dos escrituras del alta en una transacción que abre el servicio y les pasa a los DAO, a leer en una firma quién abre y quién confirma, y a reconocer los dos olvidos posibles y lo que dejan en la base.

**Qué se necesita.** Los DAO de [T-N2.9.1](#t-n2-9-1), con su firma que recibe la conexión y la transacción.

La variante A dejó la base a medias porque cada orden se confirmó sola. La salida es una transacción que agrupe las dos, y alguien tiene que abrirla: el servicio del alta, que es quien sabe que el bacheo y el tramo van juntos. Para que los DAO escriban dentro de ella, el servicio se la pasa en cada llamada. Esta sección lo hace, provoca el fallo y prueba dos olvidos: no pasar la transacción, y llamar a un DAO que abre su propia conexión. Sólo uno de los dos deja la base a medias, y por qué depende del proveedor.

#### 2. Definición

**Si guardo el bacheo y falla el cambio de estado del tramo, ¿qué queda en la base, y quién lo decidió?**

**Respuesta: no queda nada si quien abrió la transacción, el servicio, les pasó la misma conexión y la misma transacción a los dos DAO y la deshizo al fallar; eso es propagar la transacción.**

Propagar es pasarle a cada método que escribe la misma conexión y la misma transacción (el temario de las guías)<!-- etapa 6: ART §5.1.3, T-N2.9.2 -->. Resuelve el alta a medias de [T-N2.9.1](#t-n2-9-1): las dos órdenes van en una transacción, que el servicio confirma una vez al final (`CommitAsync`) o deshace entera si algo falla (`RollbackAsync`). Una **transacción** es un grupo de órdenes que la base aplica entero o no aplica: «it bundles multiple steps into a single, all-or-nothing operation» ([PostgreSQL 18, *Transactions*](https://www.postgresql.org/docs/18/tutorial-transactions.html)). **Qué no es:** la unidad de trabajo de [T-N2.1.3](#t-n2-1-3). La unidad de trabajo junta los cambios en memoria y confirma una vez, sin que ningún método reciba la transacción; la transacción propagada viaja como parámetro por cada llamada, y cada DAO tiene que usarla.

**¿Qué precio paga el servicio por abrir la transacción?**

**Respuesta: tiene que conocer la conexión a la base, que es un detalle de Infrastructure, y por eso la capa de aplicación queda atada al proveedor de datos.**

Para abrir una transacción hace falta una conexión abierta, y la conexión es de Infrastructure: el servicio, que es de Application, no debería conocerla ([T-N1.1.2](#t-n1-1-2)<!-- etapa 6 --> fija la regla de dependencia). En el ejemplo se ve en las directivas `using` de `AltasConDao.cs`, y la dependencia es doble: `using Npgsql;`, el proveedor, y `using Contraste.Infrastructure.Dao;`, porque el servicio recibe los DAO concretos, `TramoDao` y `BacheoDao`. La segunda la pone el ejemplo, que omite a propósito el puerto del repositorio ([T-N1.5.2](#t-n1-5-2)<!-- etapa 6 -->) para que se vea la transacción; con el puerto, esa desaparece, y la primera queda, porque la conexión y la transacción siguen siendo de Npgsql. Hay salidas, como un puerto propio que abra y entregue la transacción, pero ninguna sin un costo, y este capítulo no elige una: deja la tensión declarada, como criterio de esta guía. **Qué no es:** la unidad de trabajo, cuyo puerto `IUnidadDeTrabajo` no expone ni conexión ni transacción, y por eso no ata la capa de aplicación al proveedor ([T-N2.1.3](#t-n2-1-3)). Tampoco es un error del ejemplo: es la forma de la transacción propagada.

**Si el servicio abre la transacción pero no se la pasa a los DAO, ¿quién confirma?**

**Respuesta: con Npgsql, la misma transacción del servicio, siempre que los DAO usen su misma conexión: en PostgreSQL la transacción es de la conexión, no de cada orden.**

Es lo que midió la variante B-1, y lo dice la documentación del proveedor: «it isn't necessary to pass the `NpgsqlTransaction` object returned from `BeginTransaction()` to commands you execute», aunque «for maximum portability it's recommended to set the transaction on your commands» ([Npgsql, *Basic Usage*](https://www.npgsql.org/doc/basic-usage.html)). Con otro proveedor de datos el resultado puede ser otro: no se midió y queda SIN VERIFICAR. **Qué no es:** el olvido de la variante B-2, que sí deja la base a medias: un DAO que abre **otra** conexión escribe en otra transacción, que la base confirma sola, y el `RollbackAsync` del servicio no la alcanza. Tampoco es un permiso para no pasar la transacción: pasarla es lo que hace que el código no dependa de una particularidad del proveedor.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo es una sola escritura: no necesita propagar nada | — |
| E2 | El alta del bacheo y el cambio de su tramo quedan juntos o no quedan, con la transacción en manos del servicio | C1: ver el párrafo de abajo |
| E3 | La transacción del servicio no agrupa lo que escribe QGIS, que usa su propia conexión. Si QGIS cambia otra fila, no espera al `COMMIT` del servicio; si cambia la misma fila del tramo, espera a que el servicio confirme o deshaga: «the would-be updater will wait for the first updating transaction to commit or roll back» ([PostgreSQL 18, *Transaction Isolation*](https://www.postgresql.org/docs/18/transaction-iso.html), §13.2.1). El ejemplo no lo corre | La edición desde QGIS es de [U-N2.5](#u-n2-5) |
| E4 | Sin cambios: la transacción es la misma en cualquier base PostgreSQL | — |
| E5 a E7 · No aplica | E5 guarda en el teléfono con su propia transacción local ([T-N13.6.2](#t-n13-6-2)<!-- etapa 6 -->); E6 es de la extensión `X`; E7 decide qué escrituras van juntas en la historia, antes del código | — |

En C1: con el método tradicional (B), el practicante escribe el servicio de la variante B y provoca el fallo; con SDD (C), la tarea pide la captura de la base tras cada variante (el temario de las guías)<!-- etapa 6: ART §5.1.3, metodología de U-N2.9 -->. Con los dos métodos, la pregunta de identificación es la misma: dada una firma con la transacción como parámetro, quién la abre y quién la confirma.

#### 4. Ejemplos concretos

**EJ-N2.17 (ver [T-N2.9.1](#t-n2-9-1)), variantes B, B-1 y B-2.** Se usan los DAO de la sección anterior, con su firma que recibe la conexión y la transacción. Lo que se escribe a mano aquí es el servicio, en `src/EJ-N2.17.Contraste/Application/AltasConDao.cs`. Su encabezado y la variante B:

```csharp
// src/EJ-N2.17.Contraste/Application/AltasConDao.cs (encabezado y variante B)
using Contraste.Domain;
using Contraste.Infrastructure.Dao;
using Npgsql;

namespace Contraste.Application;

/// <summary>
/// El alta de un bacheo que, en el mismo acto, completa su tramo (le pone el código): dos escrituras en dos
/// tablas, primero el INSERT del bacheo y después el UPDATE del tramo. Cuatro formas de hacerla con el DAO.
///
/// La tensión de la transacción propagada se ve en las directivas using de este archivo: el servicio, que es de la capa de
/// aplicación, abre la transacción, y para abrirla necesita una NpgsqlConnection, que es de Infrastructure.
/// </summary>
public class AltasConDao(NpgsqlDataSource fuente, TramoDao tramos, BacheoDao bacheos)
{
    /// <summary>
    /// B · Con la transacción propagada: el servicio abre la conexión y la transacción, se las pasa a cada DAO,
    /// y confirma una vez al final. Si algo falla antes del Commit, la deshace entera.
    /// </summary>
    public async Task ConTransaccionPropagadaAsync(Guid tramoId, decimal progresivaKm, decimal areaM2, string codigo)
    {
        await using var conexion = await fuente.OpenConnectionAsync();
        await using var transaccion = await conexion.BeginTransactionAsync();
        Bitacora.Servicio("BEGIN: abre la conexión y la transacción");
        try
        {
            var tramo = await tramos.ObtenerAsync(tramoId, conexion, transaccion)
                        ?? throw new DomainException("El tramo no existe.");
            var bacheo = Bacheo.Crear(tramo, progresivaKm, areaM2);
            tramo.Completar(codigo);

            await bacheos.InsertarAsync(bacheo, conexion, transaccion);
            await tramos.CompletarAsync(tramo, conexion, transaccion);

            await transaccion.CommitAsync();
            Bitacora.Servicio("COMMIT");
        }
        catch
        {
            await transaccion.RollbackAsync();
            Bitacora.Servicio("ROLLBACK");
            throw;
        }
    }

    // … las variantes A (T-N2.9.1), B-1, B-2 y D (T-N2.9.3), en el mismo archivo
}
```

Leé la firma de `InsertarAsync(Bacheo, NpgsqlConnection, NpgsqlTransaction?)`: la transacción entra como parámetro, así que el DAO no la abre ni la confirma. La abre quien la crea, `BeginTransactionAsync`, y la confirma quien llama a `CommitAsync`: los dos, el servicio. El `throw;` del `catch` vuelve a lanzar el error después de deshacer, para que quien llamó al servicio se entere.

Las variantes B-1 y B-2 son el mismo método con un olvido cada una. B-1 abre la transacción igual que B, pero les pasa `null` a los DAO:

```csharp
// variante B-1, las tres líneas que cambian respecto de B
var tramo = await tramos.ObtenerAsync(tramoId, conexion, null)
            ?? throw new DomainException("El tramo no existe.");
// …
await bacheos.InsertarAsync(bacheo, conexion, null);   // olvido: no le pasa la transacción
await tramos.CompletarAsync(tramo, conexion, null);    // olvido: tampoco aquí
```

B-2 llama a la firma sin transacción del DAO del bacheo, que abre su propia conexión; el tramo sí va con la transacción. Cambia sólo la primera de estas dos líneas; la segunda es igual que en B y queda para comparar:

```csharp
// variante B-2, la línea que cambia respecto de B, y la que sigue igual
await bacheos.InsertarAsync(bacheo);                       // olvido: otra conexión, otra transacción
await tramos.CompletarAsync(tramo, conexion, transaccion);
```

Resultado con el código repetido `RN99990020` (`SALIDA.md`, «Salida completa»; con el código libre, las tres escriben las dos tablas):

```text
--- B, código repetido: bacheo en 15 km, 1.80 m², y el tramo pasa a RN99990020
    [servicio] BEGIN: abre la conexión y la transacción
    [DAO]      INSERT INTO "Bacheos" …   (conexión del servicio, con su transacción)
    [DAO]      UPDATE "Tramos" SET "Codigo" …   (conexión del servicio, con su transacción)
    [servicio] ROLLBACK
    Resultado: PostgresException, 23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"
    Captura de la base:
      Bacheos: (ninguna fila)
      Tramo de 12,5 a 20 km: Codigo=NULL  RutaCodigo=NULL  (incompleto)

--- B-1, código repetido: bacheo en 15 km, 1.80 m², y el tramo pasa a RN99990020
    [servicio] BEGIN: abre la conexión y la transacción
    [DAO]      INSERT INTO "Bacheos" …   (conexión del servicio, sin pasarle la transacción)
    [DAO]      UPDATE "Tramos" SET "Codigo" …   (conexión del servicio, sin pasarle la transacción)
    [servicio] ROLLBACK
    Resultado: PostgresException, 23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"
    Captura de la base:
      Bacheos: (ninguna fila)
      Tramo de 12,5 a 20 km: Codigo=NULL  RutaCodigo=NULL  (incompleto)

--- B-2, código repetido: bacheo en 15 km, 1.80 m², y el tramo pasa a RN99990020
    [servicio] BEGIN: abre la conexión y la transacción
    [DAO]      INSERT INTO "Bacheos" …   (conexión propia, sin transacción)
    [DAO]      UPDATE "Tramos" SET "Codigo" …   (conexión del servicio, con su transacción)
    [servicio] ROLLBACK
    Resultado: PostgresException, 23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"
    Captura de la base:
      Bacheos: ProgresivaKm=15.000  AreaM2=1.80  Estado=1
      Tramo de 12,5 a 20 km: Codigo=NULL  RutaCodigo=NULL  (incompleto)
```

B no deja nada: el servicio deshizo la transacción. B-1 tampoco, medido con Npgsql 10.0.3 y PostgreSQL 18.7: las órdenes fueron por la conexión del servicio y corrieron dentro de su transacción aunque no se la pasaran. B-2 deja el bacheo: su `INSERT` fue por otra conexión, la base lo confirmó solo, y el `ROLLBACK` del servicio deshizo sólo el `UPDATE`.

Dónde: EJ-N2.17, `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/`, `SALIDA.md`, variantes B, B-1 y B-2; SDK 10.0.403, PostgreSQL 18.7, 2026-12-09; revisión `264647b`.

#### 5. Preguntas guía

- ¿Quién confirma si el servicio olvida pasar la transacción? Respondé para B-1 y para B-2, y decí qué cambia entre las dos.
  *Pista:* el resultado con el código repetido y el párrafo que lo sigue, en la [parte 4](#t-n2-9-2); y la tercera pregunta de la parte 2.
- ¿Qué cambia en la firma de cada método cuando la transacción se propaga? Compará las dos firmas de `InsertarAsync`.
  *Pista:* las dos firmas están en `BacheoDao`, en [T-N2.9.1, parte 4](#t-n2-9-1); qué significa recibir la transacción, en el párrafo que lee la firma, en la [parte 4](#t-n2-9-2).
- Dada la firma `Task CompletarAsync(Tramo tramo, NpgsqlConnection conexion, NpgsqlTransaction? transaccion)`, ¿quién abre la transacción y quién la confirma?
  *Pista:* el párrafo que lee la firma de `InsertarAsync`, en la [parte 4](#t-n2-9-2): se aplica igual a esta.
- ¿Por qué el servicio, y no un DAO, es quien abre la transacción del alta? ¿Qué sabe él que el DAO no sabe?
  *Pista:* la primera pregunta de la [parte 2](#t-n2-9-2), y lo que la parte 2 de [T-N2.9.1](#t-n2-9-1) dice que el DAO no sabe.
- ¿Qué tiene que conocer la capa de aplicación para abrir la transacción, y qué regla de dependencia toca eso?
  *Pista:* la segunda pregunta de la [parte 2](#t-n2-9-2), con los `using` de `AltasConDao.cs`, y la regla de dependencia de [T-N1.1.2](#t-n1-1-2)<!-- etapa 6 -->.
- ¿Cuándo no aplica? Cuando el alta escribe una sola vez, y cuando el acceso a datos es EF Core: ahí la unidad de trabajo confirma una vez sin pasar nada ([T-N2.1.3](#t-n2-1-3)).
  *Pista:* la fila E1 de la [parte 3](#t-n2-9-2) y la primera de las tres filas de [T-N2.9.3, parte 2](#t-n2-9-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El servicio abre la transacción y llama a la firma sin transacción de un DAO (B-2) | Todas las escrituras del alta reciben la conexión y la transacción del servicio |
| «B-1 anduvo, así que no hace falta pasar la transacción» | B-1 anduvo con Npgsql; se pasa igual, para no depender del proveedor |
| Un DAO que hace `CommitAsync` | Confirma sólo quien abrió la transacción |
| `catch` que deshace y no vuelve a lanzar | Deshace y relanza, para que quien llamó sepa que falló |

**Antipatrones.** Abrir una transacción por DAO; confirmar antes de la última escritura; mezclar, en un mismo alta, la firma con transacción y la firma sin ella.

**Puntos clave.**
- Propagar es pasar la misma conexión y la misma transacción a cada escritura.
- Abre y confirma el servicio; el DAO sólo la usa.
- Una conexión distinta es una transacción distinta: B-2 queda a medias.
- El precio: la capa de aplicación conoce la conexión.

#### 7. Anexo

Plantilla comentada de la tabla de identificación, una fila por método que escribe:

| Campo | Pregunta que lo completa |
| --- | --- |
| Método | ¿Qué firma tiene? Copiala entera |
| ¿Recibe la transacción? | ¿Hay un parámetro de conexión y de transacción? |
| Quién la abre | ¿Qué método llama a `BeginTransactionAsync` antes de llamar a este? |
| Quién la confirma | ¿Qué método llama a `CommitAsync`, y dónde se llama a `RollbackAsync`? |
| Qué pasa si se olvida | ¿Usa la misma conexión (B-1) u otra (B-2)? ¿Qué queda en la base? |

**Lista de verificación.**
- [ ] Toda escritura del alta recibe la conexión y la transacción del servicio.
- [ ] Ningún DAO abre, confirma ni deshace una transacción que recibió.
- [ ] El `catch` del servicio deshace y vuelve a lanzar.
- [ ] La captura de la base después del fallo muestra cero filas nuevas.

**Para seguir: compartir la transacción con EF Core.** En una base relacional, EF puede escribir dentro de una transacción abierta por otro código: los contextos tienen que «share both a `DbConnection` and a `DbTransaction`», y el contexto se suma a una transacción abierta con `UseTransaction` ([Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), «Cross-context transaction» y «Using external DbTransactions»). Ningún ejemplo de esta guía lo corre; la explícita de EF es de [T-N2.1.3](#t-n2-1-3).

**Fuentes.** [PostgreSQL 18, *Transactions*](https://www.postgresql.org/docs/18/tutorial-transactions.html); [PostgreSQL 18, *Transaction Isolation*](https://www.postgresql.org/docs/18/transaction-iso.html), §13.2.1, consultado el 2026-12-09; [Npgsql, *Basic Usage*](https://www.npgsql.org/doc/basic-usage.html), consultado el 2026-12-09; [Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), consultado el 2026-12-09; EJ-N2.17, `SALIDA.md`, variantes B, B-1 y B-2.

<a id="t-n2-9-3"></a>
### T-N2.9.3 Tres lugares para la atomicidad

Marca PPS: opcional · Escenarios: E2 · Ejemplos: EJ-N2.17 (ver [T-N2.9.1](#t-n2-9-1)): las variantes C, C-1 y D, y la tabla de las siete

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir, frente a un alta de varias escrituras, en qué lugar vive la garantía de que queda entera o no queda, y a reconocer el error que la rompe en cada lugar.

**Qué se necesita.** [T-N2.9.1](#t-n2-9-1) y [T-N2.9.2](#t-n2-9-2), y [T-N2.1.3](#t-n2-1-3) para la unidad de trabajo.

La sección anterior puso la garantía en el servicio. No es el único lugar. EF Core la pone en el contexto: lo que juntaste se escribe en una sola llamada. Y la base puede tenerla sola, en un procedimiento que hace todo el alta en una orden. Esta sección corre la misma alta en esos dos lugares, más un error de EF que se parece a la variante A, y deja una tabla de tres filas para decidir. No es una recomendación: la guía enseña EF Core.

#### 2. Definición

**¿Dónde vive la garantía de que el alta queda entera o no queda: en el contexto, en el servicio o en la base?**

**Respuesta: en uno de tres lugares, según quién agrupe las escrituras: el contexto de EF, con una sola confirmación; el servicio, con la transacción propagada; o la base, con un procedimiento que hace el alta en una sola orden.**

La propiedad de que un grupo de órdenes quede entero o no quede se llama **atomicidad**: «A transaction is said to be *atomic*: from the point of view of other transactions, it either happens completely or not at all» ([PostgreSQL 18, *Transactions*](https://www.postgresql.org/docs/18/tutorial-transactions.html)). Las tres filas:
1. **El contexto, la unidad de trabajo de EF.** Los cambios se juntan en memoria y se escriben con un solo `SaveChangesAsync`: «By default, if the database provider supports transactions, all changes in a single call to `SaveChanges` are applied in a transaction» ([Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions)). Es la forma del caso de estudio, con `IUnidadDeTrabajo` ([T-N2.1.3](#t-n2-1-3)).
2. **El servicio, la transacción propagada** ([T-N2.9.2](#t-n2-9-2)).
3. **La base: un procedimiento** que valida, bloquea la fila, escribe y confirma en la transacción de su propia orden, con cero transacciones en .NET. Un **procedimiento almacenado** es un programa guardado en la base que se ejecuta con una orden (`CALL`). Como el `CALL` es una sola orden, la base lo hace entero o lo deshace entero, siempre que el procedimiento no confirme ni deshaga por dentro, como éste: en un procedimiento llamado con `CALL` «it is possible to end transactions using the commands `COMMIT` and `ROLLBACK`» ([PostgreSQL 18, *Transaction Management*](https://www.postgresql.org/docs/18/plpgsql-transactions.html)). La forma que corre el ejemplo, en PostgreSQL, es propia del ejemplo (parte 4).

**Qué no es:** una decisión de arquitectura, un ADR ([U-N1.7](#u-n1-7)<!-- etapa 6 -->), ni un orden de preferencia: la del caso ya está tomada, EF Core y la primera fila (criterio de esta guía: «EF Core en los ejemplos»<!-- etapa 6: PLAN, decisión 4 -->). Tampoco es «usar EF basta». Y la tercera fila no protege a todos los que escriben en la base: un procedimiento sólo cubre a quien lo llama. QGIS edita las tablas directo, sin `CALL`, y a él lo alcanzan las restricciones de la tabla: el índice único `IX_Tramos_Codigo` rechaza el código repetido con el mismo 23505 venga de donde venga. Llevar más reglas a restricciones o disparadores de la tabla es otra decisión, y la toma el capítulo que integra QGIS (`Caso-De-Estudio.md` §8).

**Si el alta usa EF Core, ¿la garantía queda puesta sola?**

**Respuesta: no; la pone confirmar una vez: con dos `SaveChangesAsync`, cada uno es su propia transacción y el alta queda a medias, como en la variante A.**

Es lo que midió la variante C-1. La unidad de trabajo no es la biblioteca, es la decisión de confirmar una sola vez cuando todas las reglas pasaron ([T-N2.1.3](#t-n2-1-3)). La documentación lo advierte para quien apaga la transacción automática: «If `SaveChanges` needs to execute multiple commands and a failure occurs, earlier commands may have already been committed, leaving partial changes in the database» (misma página, «Controlling automatic transactions»). **Qué no es:** una falla de EF, ni la transacción explícita de [T-N2.1.3](#t-n2-1-3), que sí agrupa varios `SaveChangesAsync` cuando se abre antes con `BeginTransactionAsync`. C-1 no la abre: EF hizo lo que se le pidió dos veces.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Una sola escritura: las tres filas dan lo mismo | — |
| E2 | Elegir y justificar el lugar de la garantía del alta del bacheo; en el caso de estudio, el contexto, con una confirmación | C1: ver el párrafo de abajo |
| E3 | Si QGIS también completa tramos, ninguna de las tres filas lo alcanza: escribe directo en las tablas, sin `CALL` ni transacción de la aplicación. Lo alcanzan las restricciones de la tabla, como el índice único del código. Llevar más reglas a restricciones o disparadores lo decide el capítulo que integra QGIS (`Caso-De-Estudio.md` §8) | C5: el tramo incompleto es el dato que llega por QGIS |
| E4 | El procedimiento es parte del esquema: si existiera en el caso, lo crearía una migración ([U-N2.3](#u-n2-3)), con `migrationBuilder.Sql` ([T-N2.7.6](#t-n2-7-6); en EJ-N2.19, paso 8, la migración `LineaBase` repone una función, un procedimiento, un `CHECK` y una vista: [T-N2.8.5](#t-n2-8-5)) | C3 |
| E5 a E7 · No aplica | E5 tiene su propia base local en el teléfono; E6 es de la extensión `X`; E7 decide qué escrituras van juntas, no dónde vive la garantía | — |

En C1: con el método tradicional (B), el practicante corre las siete variantes y completa la tabla de la parte 7; con SDD (C), la tarea pide la captura de la base tras cada variante (el temario de las guías)<!-- etapa 6: ART §5.1.3, metodología de U-N2.9 -->, y la especificación fija la fila elegida como restricción.

#### 4. Ejemplos concretos

**EJ-N2.17 (ver [T-N2.9.1](#t-n2-9-1)), variantes C, C-1 y D.** Lo que se escribe a mano en esta sección es el servicio con EF Core, `src/EJ-N2.17.Contraste/Application/AltasConEf.cs`. El procedimiento de la variante D, en `Base/esquema.sql`, se lee con la guía que va debajo de él. El contexto, `ContrasteDbContext`, mapea las mismas dos tablas con la API fluida de [T-N2.1.1](#t-n2-1-1) y registra en la consola cada orden SQL y cada transacción que abre, confirma o deshace EF; está completo en `src/EJ-N2.17.Contraste/Infrastructure/Ef/`. El servicio usa el contexto directo, sin `IUnidadDeTrabajo`, para que se vea qué hace `SaveChangesAsync`.

```csharp
// src/EJ-N2.17.Contraste/Application/AltasConEf.cs
using Contraste.Domain;
using Contraste.Infrastructure.Ef;

namespace Contraste.Application;

/// <summary>
/// La misma alta con EF Core. El contexto sigue los cambios (el bacheo agregado, el tramo modificado) y los escribe
/// cuando se le pide. En la cadena, la confirmación pasa por IUnidadDeTrabajo; aquí se llama al contexto directo,
/// para que se vea qué hace SaveChangesAsync.
/// </summary>
public class AltasConEf(string cadena)
{
    /// <summary>C · Un solo SaveChangesAsync: EF abre la transacción, escribe las dos tablas y confirma.</summary>
    public async Task UnaVezAsync(Guid tramoId, decimal progresivaKm, decimal areaM2, string codigo)
    {
        await using var contexto = new ContrasteDbContext(cadena);
        var tramo = await contexto.Tramos.FindAsync(tramoId) ?? throw new DomainException("El tramo no existe.");
        contexto.Bacheos.Add(Bacheo.Crear(tramo, progresivaKm, areaM2));
        tramo.Completar(codigo);

        Bitacora.Servicio("SaveChangesAsync, una vez");
        await contexto.SaveChangesAsync();
    }

    /// <summary>
    /// C-1 · Dos SaveChangesAsync, uno por escritura: cada uno es su propia transacción, como el DAO sin
    /// transacción. La unidad de trabajo es confirmar una vez, no usar EF.
    /// </summary>
    public async Task DosVecesAsync(Guid tramoId, decimal progresivaKm, decimal areaM2, string codigo)
    {
        await using var contexto = new ContrasteDbContext(cadena);
        var tramo = await contexto.Tramos.FindAsync(tramoId) ?? throw new DomainException("El tramo no existe.");

        contexto.Bacheos.Add(Bacheo.Crear(tramo, progresivaKm, areaM2));
        Bitacora.Servicio("SaveChangesAsync 1, el bacheo");
        await contexto.SaveChangesAsync();

        tramo.Completar(codigo);
        Bitacora.Servicio("SaveChangesAsync 2, el tramo");
        await contexto.SaveChangesAsync();
    }
}
```

Compará `UnaVezAsync` con la variante B: no hay conexión, ni transacción, ni `Commit`, ni `Rollback`. `Completar` sólo cambia la entidad en memoria; el contexto lo anota como `Modified` ([T-N2.7.2](#t-n2-7-2)) y lo escribe al confirmar.

Resultado de C con el código libre (`SALIDA.md`, «Salida completa»; se omite la consulta inicial del tramo). EF mandó el `INSERT` y el `UPDATE` en un solo lote (las dos órdenes en un mismo envío a la base), dentro de una transacción que abrió él mismo, y la confirmó una vez:

```text
    [servicio] SaveChangesAsync, una vez
    [EF Core]  Began transaction with isolation level 'ReadCommitted'.
    [EF Core]  Executed DbCommand (1ms) [Parameters=[@p0='?' (DbType = Guid), @p1='?' (DbType = Decimal), @p2='?' (DbType = Int32), @p3='?' (DbType = Decimal), @p4='?' (DbType = Guid), @p7='?' (DbType = Guid), @p5='?', @p6='?'], CommandType='Text', CommandTimeout='30']INSERT INTO "Bacheos" ("Id", "AreaM2", "Estado", "ProgresivaKm", "TramoId")VALUES (@p0, @p1, @p2, @p3, @p4);UPDATE "Tramos" SET "Codigo" = @p5, "RutaCodigo" = @p6WHERE "Id" = @p7;
    [EF Core]  Committed transaction.
```

El registro va en una línea por evento, y esa opción pega el SQL sin espacio en los saltos de línea (`")VALUES`, `@p6WHERE`): es el efecto del registro, no el SQL que se mandó (`SALIDA.md`, «Lo que se lee en la salida»). `isolation level 'ReadCommitted'` es el nivel de aislamiento con que EF abrió la transacción: cuánto ve de lo que otras transacciones cambian al mismo tiempo. «Read Committed is the default isolation level in PostgreSQL» ([PostgreSQL 18, *Transaction Isolation*](https://www.postgresql.org/docs/18/transaction-iso.html), §13.2.1). Este capítulo no lo cambia; los niveles los enseña [T-N2.9.4](#t-n2-9-4).

Resultado con el código repetido `RN99990020`, para C y para C-1:

```text
--- C, código repetido: bacheo en 15 km, 1.80 m², y el tramo pasa a RN99990020
    [servicio] SaveChangesAsync, una vez
    [EF Core]  Began transaction with isolation level 'ReadCommitted'.
    [EF Core]  Failed executing DbCommand (1ms) […]INSERT INTO "Bacheos" (…)VALUES (…);UPDATE "Tramos" SET "Codigo" = @p5, "RutaCodigo" = @p6WHERE "Id" = @p7;
    Resultado: DbUpdateException, 23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"
    Captura de la base:
      Bacheos: (ninguna fila)
      Tramo de 12,5 a 20 km: Codigo=NULL  RutaCodigo=NULL  (incompleto)

--- C-1, código repetido: bacheo en 15 km, 1.80 m², y el tramo pasa a RN99990020
    [servicio] SaveChangesAsync 1, el bacheo
    [EF Core]  Executed DbCommand (0ms) […]INSERT INTO "Bacheos" ("Id", "AreaM2", "Estado", "ProgresivaKm", "TramoId")VALUES (@p0, @p1, @p2, @p3, @p4);
    [servicio] SaveChangesAsync 2, el tramo
    [EF Core]  Failed executing DbCommand (0ms) […]UPDATE "Tramos" SET "Codigo" = @p0, "RutaCodigo" = @p1WHERE "Id" = @p2;
    Resultado: DbUpdateException, 23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"
    Captura de la base:
      Bacheos: ProgresivaKm=15.000  AreaM2=1.80  Estado=1
      Tramo de 12,5 a 20 km: Codigo=NULL  RutaCodigo=NULL  (incompleto)
```

Los `[…]` y `(…)` acortan los parámetros y las columnas, que son los mismos que en la corrida con el código libre; como arriba, también se omite la consulta inicial del tramo en C y en C-1. La salida entera está en `SALIDA.md`. En C no quedó nada. El registro no muestra un evento de reversión: lo que se ve es la captura de la base vacía. En C-1, el primer `SaveChangesAsync` escribió el bacheo sin abrir una transacción explícita y quedó confirmado; el segundo falló solo. La documentación lo explica para el comportamiento por defecto, *WhenNeeded*: «most single SQL statements execute in a transaction implicitly, so EF doesn't create an explicit transaction» ([Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), «Controlling automatic transactions»); una sola orden ya es su transacción ([T-N2.9.1](#t-n2-9-1)). El resultado es el de la variante A.

**La variante D, el acto en la base (forma propia del ejemplo).** El procedimiento valida, bloquea la fila del tramo hasta el final (`FOR UPDATE`), escribe las dos tablas y termina; la base confirma la orden `CALL` entera. Desde .NET es una sola orden, sin ninguna transacción abierta por el programa:

```sql
-- src/EJ-N2.17.Contraste/Base/esquema.sql (el procedimiento de la variante D)
CREATE OR REPLACE PROCEDURE registrar_bacheo_y_completar_tramo(
    p_bacheo uuid, p_tramo uuid, p_progresiva numeric, p_area numeric, p_codigo varchar)
LANGUAGE plpgsql AS $$
DECLARE
    t "Tramos"%ROWTYPE;
BEGIN
    SELECT * INTO t FROM "Tramos" WHERE "Id" = p_tramo FOR UPDATE;   -- bloquea la fila hasta el final
    IF NOT FOUND THEN
        RAISE EXCEPTION 'El tramo % no existe', p_tramo;
    END IF;
    IF t."Codigo" IS NOT NULL THEN
        RAISE EXCEPTION 'El tramo ya tiene código';
    END IF;
    IF p_progresiva < t."ProgresivaOrigenKm" OR p_progresiva > t."ProgresivaDestinoKm" THEN
        RAISE EXCEPTION 'El bacheo tiene que estar dentro del tramo';
    END IF;
    INSERT INTO "Bacheos" ("Id", "TramoId", "ProgresivaKm", "AreaM2", "Estado")
    VALUES (p_bacheo, p_tramo, p_progresiva, p_area, 1);
    UPDATE "Tramos" SET "Codigo" = p_codigo, "RutaCodigo" = left(p_codigo, 6) WHERE "Id" = p_tramo;
END
$$;
```

Cómo se lee, si nunca viste PL/pgSQL, el lenguaje de procedimientos de PostgreSQL («a loadable procedural language for the PostgreSQL database system», [PostgreSQL 18, *Overview*](https://www.postgresql.org/docs/18/plpgsql-overview.html)):
- `LANGUAGE plpgsql AS $$ … $$`: el cuerpo va entre `$$`, que lo encierran como texto sin tener que duplicar las comillas simples de adentro ([*Structure of PL/pgSQL*](https://www.postgresql.org/docs/18/plpgsql-structure.html), §41.2).
- `DECLARE … BEGIN … END`: primero las variables, después las órdenes; «PL/pgSQL is a block-structured language» (misma página).
- `t "Tramos"%ROWTYPE`: una variable con la forma de una fila de `Tramos`: «A row variable can be declared to have the same type as the rows of an existing table or view» ([*Declarations*](https://www.postgresql.org/docs/18/plpgsql-declarations.html), §41.3.4).
- `SELECT … INTO t` e `IF NOT FOUND`: la fila leída va a `t`: «A `SELECT INTO` statement sets `FOUND` true if a row is assigned, false if no row is returned» ([*Basic Statements*](https://www.postgresql.org/docs/18/plpgsql-statements.html), §41.5.5).
- `RAISE EXCEPTION`: corta con un error, y «`EXCEPTION` raises an error (which normally aborts the current transaction)» ([*Errors and Messages*](https://www.postgresql.org/docs/18/plpgsql-errors-and-messages.html), §41.9.1).

Las cinco páginas son de PostgreSQL 18. El procedimiento es código que se lee para entender la variante D; escribirlo desde cero no es parte de lo que deja el capítulo.

```csharp
// src/EJ-N2.17.Contraste/Application/AltasConDao.cs (fragmento: variante D)
public async Task EnLaBaseAsync(Guid tramoId, decimal progresivaKm, decimal areaM2, string codigo)
{
    await using var conexion = await fuente.OpenConnectionAsync();
    await using var orden = new NpgsqlCommand(
        "CALL registrar_bacheo_y_completar_tramo($1, $2, $3, $4, $5)", conexion);
    orden.Parameters.AddWithValue(Guid.NewGuid());
    orden.Parameters.AddWithValue(tramoId);
    orden.Parameters.AddWithValue(progresivaKm);
    orden.Parameters.AddWithValue(areaM2);
    orden.Parameters.AddWithValue(codigo);
    Bitacora.Dao("CALL registrar_bacheo_y_completar_tramo(…)   (conexión propia, sin transacción del programa)");
    await orden.ExecuteNonQueryAsync();
}
```

Resultado de D con el código repetido:

```text
--- D, código repetido: bacheo en 15 km, 1.80 m², y el tramo pasa a RN99990020
    [DAO]      CALL registrar_bacheo_y_completar_tramo(…)   (conexión propia, sin transacción del programa)
    Resultado: PostgresException, 23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"
    Captura de la base:
      Bacheos: (ninguna fila)
      Tramo de 12,5 a 20 km: Codigo=NULL  RutaCodigo=NULL  (incompleto)
```

El `CALL` es una sola orden y el procedimiento no confirma por dentro, así que la base la deshizo entera. El procedimiento repite en SQL reglas que el dominio ya tiene (la progresiva dentro del tramo, el tramo sin código): ese es su costo, dos lugares para una regla. La forma vino de un acceso a datos sobre SQL Server; esta, en PostgreSQL, es propia del ejemplo, y que sea la mejor forma en PostgreSQL queda SIN VERIFICAR. La misma llamada hecha desde EF Core, con el `CALL` dentro de la transacción del contexto, es la variante D-EF de [T-N2.7.6](#t-n2-7-6).

**Las siete variantes, con el código repetido** (`SALIDA.md`, «Resultado»; con el código libre, las siete escriben las dos tablas):

| Variante | Dónde vive la garantía | Qué quedó en la base |
| --- | --- | --- |
| A · DAO sin transacción | En ningún lado | **a medias:** el bacheo quedó; el tramo sigue incompleto |
| B · DAO con la transacción propagada | El servicio | nada: el servicio hizo `ROLLBACK` |
| B-1 · el servicio no pasa la transacción | El servicio, por la conexión (Npgsql) | nada |
| B-2 · un DAO abre su conexión | Partida en dos conexiones | **a medias** |
| C · EF Core, un `SaveChangesAsync` | El contexto | nada: EF abrió la transacción y no la confirmó |
| C-1 · EF Core, dos `SaveChangesAsync` | En ningún lado: dos confirmaciones | **a medias**, como A |
| D · el procedimiento en la base | La base | nada: la base deshizo el `CALL` entero |

Dónde: EJ-N2.17, `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/`, `SALIDA.md`, variantes C, C-1 y D y tabla «Resultado»; SDK 10.0.403, EF Core 10.0.12, Npgsql 10.0.3, PostgreSQL 18.7, 2026-12-09; revisión `264647b`.

#### 5. Preguntas guía

- Para el alta del bacheo del caso de estudio, ¿en qué fila de la tabla vive la garantía, y qué línea del caso de uso la pone?
  *Pista:* los «Puntos clave» de la [parte 6](#t-n2-9-3); la línea del caso de uso, en [T-N2.1.3](#t-n2-1-3).
- ¿Qué tienen en común A, B-2 y C-1, las tres que quedan a medias?
  *Pista:* la tabla de las siete variantes, al final de la [parte 4](#t-n2-9-3), columna «Dónde vive la garantía».
- Si QGIS también completara tramos, ¿lo protegería alguna de las tres filas? ¿Qué lo alcanza, y qué costaría llevar ahí más reglas?
  *Pista:* la fila E3 de la [parte 3](#t-n2-9-3) y el «Qué no es» de la parte 2; el costo, en el párrafo que sigue al resultado de D, en la parte 4.
- ¿Qué regla queda escrita dos veces en la variante D, y qué pasa si cambia una sola?
  *Pista:* el párrafo que sigue al resultado de D, en la [parte 4](#t-n2-9-3), y `Bacheo.Crear` y `Tramo.Completar`, en [T-N2.9.1, parte 4](#t-n2-9-1).
- Mirando sólo el registro de C con el código repetido, ¿podés saber qué quedó en la base? ¿Qué te falta?
  *Pista:* el párrafo que sigue al resultado de C y C-1 con el código repetido, en la [parte 4](#t-n2-9-3), y la última fila de la tabla de la parte 6.
- ¿Cuándo no aplica? Cuando el alta escribe una sola vez: cualquier lugar da lo mismo. Y cuando ya elegiste EF Core, como el caso de estudio: la tabla sirve para leer código ajeno, no para cambiar de forma.
  *Pista:* la fila E1 de la [parte 3](#t-n2-9-3) y el «Qué no es» de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Uso EF Core, así que el alta es atómica» | «Confirmo una vez, al final, con `IUnidadDeTrabajo`» |
| `SaveChangesAsync` después de cada `Add` en un alta de dos escrituras (C-1) | Un solo `SaveChangesAsync` cuando pasaron todas las reglas |
| «El procedimiento es mejor porque es más rápido» | La fila de la base cubre sólo a quien escribe por el `CALL`; se elige si todos lo hacen, y con su costo: la regla en dos lugares |
| Juzgar el resultado por el registro | Juzgarlo por la captura de la base después del fallo |

**Antipatrones.** Mezclar lugares en un mismo alta (parte en un procedimiento, parte con EF, sin una transacción común: cómo se comparte la transacción está en la variante D-EF de [T-N2.7.6](#t-n2-7-6)); confirmar en cada repositorio; elegir el procedimiento sin anotar qué reglas quedan repetidas.

**Puntos clave.**
- La garantía vive en el contexto, en el servicio o en la base.
- En el caso de estudio vive en el contexto: un `SaveChangesAsync`, por `IUnidadDeTrabajo`.
- Usar EF no alcanza: confirmar dos veces queda a medias.
- Lo que se mira es la base, no el registro.

#### 7. Anexo

Plantilla comentada de la tabla de tres lugares, para un alta de varias escrituras:

| Campo | Pregunta que lo completa |
| --- | --- |
| Alta | ¿Qué caso de uso es, y qué escrituras hace, en qué tablas? |
| Contexto (EF) | ¿Todas las escrituras pasan por el mismo contexto y se confirman con un solo `SaveChangesAsync`? |
| Servicio (transacción propagada) | ¿Quién abre la transacción, quién la pasa y quién la confirma? ¿Alguna escritura usa otra conexión? |
| Base (procedimiento) | ¿Quién más escribe en esas tablas, y lo hace por el `CALL` o directo? ¿Qué reglas quedarían escritas dos veces? |
| Lugar elegido | ¿Cuál, con qué motivo, y con qué captura de la base después del fallo se comprueba? |

**Lista de verificación.**
- [ ] La tabla nombra un solo lugar para la garantía del alta.
- [ ] Hay una captura de la base después de un fallo provocado en la última escritura.
- [ ] Si el lugar es el contexto, hay un solo `SaveChangesAsync` en el alta.
- [ ] Si el lugar es la base, están anotadas las reglas repetidas en el dominio.

**Fuentes.** [PostgreSQL 18, *Transactions*](https://www.postgresql.org/docs/18/tutorial-transactions.html); [PostgreSQL 18, *Transaction Isolation*](https://www.postgresql.org/docs/18/transaction-iso.html), §13.2.1; PostgreSQL 18, PL/pgSQL: [*Overview*](https://www.postgresql.org/docs/18/plpgsql-overview.html), [*Structure*](https://www.postgresql.org/docs/18/plpgsql-structure.html), [*Declarations*](https://www.postgresql.org/docs/18/plpgsql-declarations.html), [*Basic Statements*](https://www.postgresql.org/docs/18/plpgsql-statements.html), [*Errors and Messages*](https://www.postgresql.org/docs/18/plpgsql-errors-and-messages.html) y [*Transaction Management*](https://www.postgresql.org/docs/18/plpgsql-transactions.html); [Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions); todas consultadas el 2026-12-09; EJ-N2.17, `SALIDA.md` y `src/EJ-N2.17.Contraste/Base/esquema.sql`; `Caso-De-Estudio.md` §8.

<a id="t-n2-9-4"></a>
### T-N2.9.4 Niveles de aislamiento

Marca PPS: opcional · Escenarios: E2 · Ejemplos: EJ-N2.18 (AC, con salida capturada)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir qué ve una transacción de lo que otra escribe y confirma mientras ella sigue abierta, a pedir con EF Core el nivel que hace falta y a reconocer, en una corrida con dos sesiones, la lectura no repetible y el fallo de serialización.

**Qué se necesita.** [T-N2.9.3](#t-n2-9-3), donde el registro de EF ya mostró `isolation level 'ReadCommitted'`, y la transacción explícita de [T-N2.1.3](#t-n2-1-3). Para correr el ejemplo, una base PostgreSQL vacía.

Las tres secciones anteriores miraron una sola alta: si queda entera o no queda. Esta mira dos al mismo tiempo. Mientras tu transacción está abierta, otra puede confirmar cambios en las mismas tablas, y la pregunta es cuánto de eso ves. La base lo decide según el nivel que pidió tu transacción. El ejemplo lo muestra con dos sesiones que alternan sus pasos en un orden fijo: con el nivel por defecto, una segunda lectura ve lo que la otra confirmó; con uno más estricto, no; y sólo el más estricto impide que dos altas, correctas cada una por su lado, juntas rompan una regla.

#### 2. Definición

**Mientras mi transacción está abierta, otra confirma un cambio en una fila que ya leí. Si la vuelvo a leer, ¿veo el cambio?**

**Respuesta: depende del nivel de aislamiento que pidió mi transacción: con READ COMMITTED, sí; con REPEATABLE READ, no.**

Un **nivel de aislamiento** es la regla con que la base decide qué ve una transacción de lo que escriben las demás al mismo tiempo. El estándar SQL define cuatro, y PostgreSQL implementa tres distintos: «In PostgreSQL, you can request any of the four standard transaction isolation levels, but internally only three distinct isolation levels are implemented» ([PostgreSQL 18, *Transaction Isolation*](https://www.postgresql.org/docs/18/transaction-iso.html), §13.2). Los dos de esta pregunta:
- **READ COMMITTED**, el nivel por defecto («Read Committed is the default isolation level in PostgreSQL», §13.2.1): cada consulta «sees only data committed before the query began». Dos consultas de la misma transacción pueden ver cosas distintas, y eso es una **lectura no repetible**: «A transaction re-reads data it has previously read and finds that data has been modified by another transaction (that committed since the initial read)» (§13.2).
- **REPEATABLE READ**: la transacción entera «only sees data committed before the transaction began» (§13.2.2). Todas sus consultas leen la misma foto de la base, y la foto se toma con la primera orden que no abre ni cierra la transacción: «sees a snapshot as of the start of the first non-transaction-control statement in the transaction» (§13.2.2). En el ejemplo esa orden es la consulta a `current_setting('transaction_isolation')`, que A corre antes de que B cambie nada.

Resuelve una pregunta que la atomicidad no responde: con qué datos se tomó una decisión. Si un caso de uso lee el estado del tramo, decide con él y lo vuelve a leer, con READ COMMITTED puede encontrar otro valor en el medio. **Qué no es:** la atomicidad de [T-N2.9.3](#t-n2-9-3). La atomicidad dice que lo que escribe mi transacción queda entero o no queda; el aislamiento dice qué veo de lo que escriben las otras. Tampoco es la espera de [T-N2.9.2](#t-n2-9-2) (fila E3), cuando dos transacciones quieren cambiar la misma fila y la segunda espera a la primera. Leer no hizo esperar a nadie en el ejemplo: en `lectura-rr`, B cambió la fila que A había leído, con la transacción de A abierta, y siguió; el programa corre las dos sesiones en un solo hilo, y si B hubiera esperado a A no habría terminado.

**Dos altas leen lo mismo, cada una decide con eso que lo suyo cumple una regla, y cada una escribe una fila distinta. ¿Quién evita que, juntas, rompan la regla?**

**Respuesta: sólo el nivel SERIALIZABLE: la base deja confirmar a una y a la otra le rechaza la confirmación con un fallo de serialización, SQLSTATE 40001, y hay que volver a correrla entera.**

Lo que se rompe así se llama **anomalía de serialización**: «The result of successfully committing a group of transactions is inconsistent with all possible orderings of running those transactions one at a time» (§13.2). Con SERIALIZABLE, la base sigue qué leyó cada transacción y qué escribieron las otras, y si el resultado no coincide con ningún orden de una después de la otra, cancela una. El código que recibe el programa es siempre el mismo: «serialization failures (which always return with an SQLSTATE value of '40001')» (§13.2.3). El SQLSTATE es el código de cinco caracteres con que PostgreSQL informa un error, el `SqlState` de [T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->; el 23505 de la clave repetida de [T-N2.9.1](#t-n2-9-1) es otro. La salida es reintentar: «However, like the Repeatable Read level, applications using this level must be prepared to retry transactions due to serialization failures» (§13.2.3). Para REPEATABLE READ, la misma página pide abortar y correr «the whole transaction from the beginning» (§13.2.2); el ejemplo reintenta así también con SERIALIZABLE. **Qué no es:** REPEATABLE READ. En PostgreSQL ese nivel ya evita la lectura no repetible y la fantasma, pero no esta anomalía: «prevents all of the phenomena described in Table 13.1 except for serialization anomalies» (§13.2.2), y la misma sección advierte: «Attempts to enforce business rules by transactions running at this isolation level are not likely to work correctly without careful use of explicit locks to block conflicting transactions». Tampoco es un 23505: una restricción de la tabla rechaza un valor en cualquier orden; aquí cada fila es válida sola, y lo que se rompe es la suma.

La tabla 13.1 de la página, traducida:

| Nivel | Lectura sucia | Lectura no repetible | Lectura fantasma | Anomalía de serialización |
| --- | --- | --- | --- | --- |
| Read uncommitted | permitida, pero no en PostgreSQL | posible | posible | posible |
| Read committed | no | posible | posible | posible |
| Repeatable read | no | no | permitida, pero no en PostgreSQL | posible |
| Serializable | no | no | no | no |

Una **lectura sucia** es ver lo que otra transacción escribió y todavía no confirmó; una **lectura fantasma**, que una consulta con condición devuelva otro conjunto de filas porque otra transacción confirmó filas que la cumplen (§13.2). El ejemplo corre la columna de la lectura no repetible y la de la anomalía; las otras dos no se corrieron.

**Cómo lo pide EF Core.** Con la sobrecarga de `BeginTransactionAsync` que recibe un `System.Data.IsolationLevel`: «Asynchronously starts a new transaction with a given IsolationLevel» ([Microsoft Learn, `BeginTransactionAsync`](https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.relationaldatabasefacadeextensions.begintransactionasync?view=efcore-10.0)), del paquete `Microsoft.EntityFrameworkCore.Relational`. La página de transacciones de EF Core ([Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), «Controlling transactions») muestra la llamada sin argumentos, la de [T-N2.1.3](#t-n2-1-3); el único nivel que aparece en esa página es `IsolationLevel.ReadCommitted` dentro de `TransactionOptions`, en «Using System.Transactions», la transacción de ambiente, que este ejemplo no usa. En la base, el nivel también se fija con una orden: «To set the transaction isolation level of a transaction, use the command SET TRANSACTION» (§13.2); el ejemplo no la usa.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta de un tramo no lee nada para decidir lo que escribe, y el código repetido lo rechaza el índice único en cualquier orden: el nivel por defecto alcanza (criterio de esta guía; no se corrió) | — |
| E2 | Un alta de bacheo que lee antes de decidir (un cupo, el estado del tramo) mientras otra alta escribe en el mismo tramo: es el caso del ejemplo. El cupo de 10 m² es una regla ILUSTRATIVA, propia del ejemplo; el caso de estudio no la tiene | C1: ver el párrafo de abajo |
| E3 | QGIS escribe con su propia conexión: para la aplicación es otra transacción, y lo que la aplicación ve de esas escrituras lo decide el nivel de su propia transacción. El ejemplo no lo corre con QGIS: las dos sesiones son del mismo programa | C5: el tramo incompleto es el dato que llega por QGIS |
| E4 | El nivel por defecto es de la base, no del programa: la corrida lo leyó con `SHOW default_transaction_isolation` y dio `read committed` en `postgis/postgis:18-3.7`. Es el valor por defecto del parámetro `default_transaction_isolation`: «The default is "read committed"» ([PostgreSQL 18, *Client Connection Defaults*](https://www.postgresql.org/docs/18/runtime-config-client.html)). Vale salvo que la configuración de la base lo cambie, y por eso el programa lo lee | C3 |
| E5 a E7 · No aplica | E5 tiene su propia base local en el teléfono; E6 es de la extensión `X`; E7 decide qué construir antes del código | — |

En C1: con el método tradicional (B), el practicante corre los cinco casos y anota, para cada uno, qué leyó cada sesión y qué quedó en la base; con SDD (C), la especificación de un alta que lee antes de decidir nombra el nivel que pide, y la tarea pide la corrida con dos sesiones como evidencia (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.18 (AC, con salida capturada).**
- **Qué demuestra:** dos sesiones, A y B, contra el mismo PostgreSQL, en cinco casos: la lectura repetida con READ COMMITTED y con REPEATABLE READ (`lectura-rc`, `lectura-rr`), y un cupo de bacheo con los tres niveles (`cupo-rc`, `cupo-rr`, `cupo-ser`). Cada sesión es un `DbContext` con su propia conexión; cada transacción se abre con `BeginTransactionAsync(IsolationLevel)`, y dentro de ella el programa le pregunta a la base con qué nivel quedó (`current_setting('transaction_isolation')`): lo que se muestra es lo que dice la base, no sólo lo que pidió el programa.
- **Precondiciones:** las versiones de EJ-N2.17 ([apertura](#u-n2-9)): el SDK 10.0.403, EF Core 10.0.12 y `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3, con `Npgsql` 10.0.3; sin paquetes nuevos. Una base PostgreSQL vacía: la corrida usó `postgis/postgis:18-3.7`, PostgreSQL 18.7, sin usar PostGIS. El programa crea sus dos tablas si no existen y en cada caso las vacía y las vuelve a sembrar: no se corre contra una base con datos.
- **Resultado esperado** (medido en su `SALIDA.md`): la tabla de los cinco casos, al final de esta parte.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.18-Niveles-De-Aislamiento/` del repo de guías, con su `README.md` y su `SALIDA.md`, capturada el 2026-12-10 con el SDK 10.0.403 y PostgreSQL 18.7.

No es una porción de la cadena: es una consola con un tramo (código y estado) y un bacheo (tramo y área), y sus datos son ILUSTRATIVOS. Los pasos de A y B se alternan en un orden fijo, escrito en el código, sin hilos ni esperas, así que la corrida se repite igual. Los tres archivos de `src/EJ-N2.18.Aislamiento/` se escriben a mano; el `.csproj` sólo referencia `Microsoft.EntityFrameworkCore`, `Microsoft.EntityFrameworkCore.Relational` y `Npgsql.EntityFrameworkCore.PostgreSQL`, con las versiones de la raíz del repo.

El modelo y el contexto. Cada instancia del contexto abre su propia conexión, así que dos instancias son dos sesiones de la base. `LogTo` filtra el registro de EF a los eventos de transacción y a las órdenes que fallan, con el nombre de la sesión adelante:

```csharp
// src/EJ-N2.18.Aislamiento/Modelo.cs
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Diagnostics;

namespace Aislamiento;

/// <summary>
/// El tramo, reducido a lo que el ejemplo necesita: su código y el estado del último relevamiento.
/// </summary>
public class Tramo
{
    public Guid Id { get; set; }
    public string Codigo { get; set; } = "";
    public string Estado { get; set; } = "";
}

/// <summary>
/// Un bacheo de la jornada en un tramo, reducido a su área.
/// </summary>
public class Bacheo
{
    public Guid Id { get; set; }
    public Guid TramoId { get; set; }
    public decimal AreaM2 { get; set; }
}

/// <summary>
/// El contexto de una sesión. Cada instancia abre su propia conexión: dos instancias son dos sesiones de la base.
/// Registra en la consola, con el nombre de la sesión, sólo los eventos de transacción de EF y las órdenes que fallan.
/// </summary>
public class AislamientoDbContext(string cadena, string sesion) : DbContext
{
    public DbSet<Tramo> Tramos => Set<Tramo>();
    public DbSet<Bacheo> Bacheos => Set<Bacheo>();

    protected override void OnConfiguring(DbContextOptionsBuilder opciones) => opciones
        .UseNpgsql(cadena)
        .LogTo(mensaje => Console.WriteLine($"    [{sesion} · EF] {mensaje.Trim()}"),
            (evento, _) => evento.Id == RelationalEventId.TransactionStarted.Id
                        || evento.Id == RelationalEventId.TransactionCommitted.Id
                        || evento.Id == RelationalEventId.TransactionRolledBack.Id
                        || evento.Id == RelationalEventId.CommandError.Id,
            DbContextLoggerOptions.SingleLine);

    protected override void OnModelCreating(ModelBuilder modelo)
    {
        modelo.Entity<Tramo>(e =>
        {
            e.ToTable("Tramos");
            e.Property(t => t.Codigo).HasMaxLength(10);
            e.Property(t => t.Estado).HasMaxLength(10);
            e.HasIndex(t => t.Codigo).IsUnique();
        });
        modelo.Entity<Bacheo>(e =>
        {
            e.ToTable("Bacheos");
            e.Property(b => b.AreaM2).HasPrecision(7, 2);
            e.HasOne<Tramo>().WithMany().HasForeignKey(b => b.TramoId);
        });
    }
}
```

Los casos. `LecturaAsync` hace la lectura repetida; `CupoAsync` corre el cupo y, si B recibe un 40001, lo vuelve a correr entero; `IntentoAsync` fija el orden de los pasos: A lee, B lee, A escribe, B escribe, A confirma, B confirma.

```csharp
// src/EJ-N2.18.Aislamiento/Casos.cs
using System.Data;
using Microsoft.EntityFrameworkCore;
using Npgsql;

namespace Aislamiento;

/// <summary>
/// Los casos del ejemplo. Cada uno siembra los mismos datos, abre dos sesiones (A y B) y alterna sus pasos en un
/// orden fijo, escrito en el código: no hay hilos ni esperas, así que la corrida se repite igual cada vez.
/// </summary>
public class Casos(string cadena)
{
    const string Codigo = "RN99990020";
    const decimal CupoM2 = 10m;      // el cupo de bacheo del tramo en la jornada (regla ILUSTRATIVA del ejemplo)
    const decimal PedidoM2 = 4m;     // lo que pide registrar cada sesión

    AislamientoDbContext Sesion(string nombre) => new(cadena, nombre);

    /// <summary>
    /// Crea las tablas si la base está vacía (EnsureCreated: el ejemplo no usa migraciones). Si ya existen, no hace
    /// nada: cada caso vacía las tablas y siembra de nuevo.
    /// </summary>
    public async Task CrearEsquemaAsync()
    {
        await using var ctx = Sesion("esquema");
        await ctx.Database.EnsureCreatedAsync();
    }

    /// <summary>Vacía las tablas y siembra un tramo «Regular» con un bacheo de 4 m² ya registrado.</summary>
    async Task<Guid> SembrarAsync()
    {
        await using var ctx = Sesion("siembra");
        await ctx.Bacheos.ExecuteDeleteAsync();
        await ctx.Tramos.ExecuteDeleteAsync();
        var tramo = new Tramo { Id = Guid.NewGuid(), Codigo = Codigo, Estado = "Regular" };
        ctx.Tramos.Add(tramo);
        ctx.Bacheos.Add(new Bacheo { Id = Guid.NewGuid(), TramoId = tramo.Id, AreaM2 = 4m });
        await ctx.SaveChangesAsync();
        Console.WriteLine($"  Datos: el tramo {Codigo} en estado «Regular», con 4 m² de bacheo ya registrados; cupo {CupoM2} m².");
        return tramo.Id;
    }

    /// <summary>El nivel que la base dice tener dentro de la transacción abierta (no el que pidió EF).</summary>
    static async Task<string> NivelEnLaBaseAsync(AislamientoDbContext ctx) =>
        (await ctx.Database
            .SqlQueryRaw<string>("SELECT current_setting('transaction_isolation') AS \"Value\"")
            .ToListAsync())[0];

    // ------------------------------------------------------------------------------------------------------------
    // Lectura: A lee el estado del tramo dos veces; entre las dos lecturas, B lo cambia y confirma.
    // ------------------------------------------------------------------------------------------------------------
    public async Task LecturaAsync(IsolationLevel nivel)
    {
        await SembrarAsync();
        await using var a = Sesion("A");
        await using var b = Sesion("B");

        await using var tx = await a.Database.BeginTransactionAsync(nivel);
        Console.WriteLine($"  A abre su transacción; la base dice: transaction_isolation = {await NivelEnLaBaseAsync(a)}");

        // AsNoTracking: con esta proyección a string no cambia nada, porque una proyección sin entidades no se sigue.
        // Leer el Tramo entero con seguimiento sí devolvería el objeto que el contexto ya sigue, con los valores
        // de la primera lectura, y escondería lo que hace la base.
        var primera = await a.Tramos.AsNoTracking().Where(t => t.Codigo == Codigo).Select(t => t.Estado).SingleAsync();
        Console.WriteLine($"  A lee el estado: {primera}");

        var tramo = await b.Tramos.SingleAsync(t => t.Codigo == Codigo);
        tramo.Estado = "Malo";
        await b.SaveChangesAsync();
        Console.WriteLine("  B cambia el estado a «Malo» con un SaveChangesAsync, sin transacción propia: la base lo confirma al terminar la orden");

        var segunda = await a.Tramos.AsNoTracking().Where(t => t.Codigo == Codigo).Select(t => t.Estado).SingleAsync();
        Console.WriteLine($"  A vuelve a leer, en la misma transacción: {segunda}");
        Console.WriteLine(primera == segunda
            ? "  => A leyó lo mismo las dos veces: no ve lo que B confirmó después de que A empezó"
            : "  => lectura no repetible: la misma consulta, en la misma transacción, dio otro resultado");

        await tx.CommitAsync();
        var despues = await a.Tramos.AsNoTracking().Where(t => t.Codigo == Codigo).Select(t => t.Estado).SingleAsync();
        Console.WriteLine($"  A confirma; una lectura nueva, fuera de la transacción, ve: {despues}");
    }

    // ------------------------------------------------------------------------------------------------------------
    // Cupo: A y B leen cuánto bacheo tiene el tramo, ven que entran 4 m² más, y cada una registra los suyos.
    // Ninguna escribe la fila que lee la otra: no hay bloqueo de filas que las separe.
    // ------------------------------------------------------------------------------------------------------------
    public async Task CupoAsync(IsolationLevel nivel)
    {
        var tramoId = await SembrarAsync();
        var fallo = await IntentoAsync(tramoId, nivel, "B");
        if (fallo is not null)
        {
            Console.WriteLine($"  B atrapa el {fallo} y vuelve a empezar: contexto nuevo, transacción nueva, lectura nueva");
            await using var b2 = Sesion("B, 2.º intento");
            await using var tx = await b2.Database.BeginTransactionAsync(nivel);
            var suma = await b2.Bacheos.Where(x => x.TramoId == tramoId).SumAsync(x => x.AreaM2);
            Console.WriteLine($"  B (2.º intento) lee: {suma} m² registrados; {suma} + {PedidoM2} = {suma + PedidoM2}");
            if (suma + PedidoM2 > CupoM2)
            {
                Console.WriteLine($"  B (2.º intento) no registra: se pasaría del cupo de {CupoM2} m²");
                await tx.RollbackAsync();
            }
            else
            {
                b2.Bacheos.Add(new Bacheo { Id = Guid.NewGuid(), TramoId = tramoId, AreaM2 = PedidoM2 });
                await b2.SaveChangesAsync();
                await tx.CommitAsync();
            }
        }

        await using var control = Sesion("control");
        var total = await control.Bacheos.Where(x => x.TramoId == tramoId).SumAsync(x => x.AreaM2);
        var filas = await control.Bacheos.CountAsync(x => x.TramoId == tramoId);
        Console.WriteLine($"  Quedó en la base: {filas} bacheos, {total} m² (cupo {CupoM2} m²)"
                          + (total > CupoM2 ? " => SE PASÓ DEL CUPO" : " => dentro del cupo"));
    }

    /// <summary>
    /// Los pasos de A y B, en este orden: A lee, B lee, A escribe, B escribe, A confirma, B confirma.
    /// Devuelve la descripción del fallo de serialización de B, o null si B confirmó.
    /// </summary>
    async Task<string?> IntentoAsync(Guid tramoId, IsolationLevel nivel, string nombreB)
    {
        await using var a = Sesion("A");
        await using var b = Sesion(nombreB);
        await using var txA = await a.Database.BeginTransactionAsync(nivel);
        await using var txB = await b.Database.BeginTransactionAsync(nivel);
        Console.WriteLine($"  A y B abren sus transacciones; la base dice: A = {await NivelEnLaBaseAsync(a)}, B = {await NivelEnLaBaseAsync(b)}");

        var sumaA = await a.Bacheos.Where(x => x.TramoId == tramoId).SumAsync(x => x.AreaM2);
        Console.WriteLine($"  A lee: {sumaA} m² registrados; {sumaA} + {PedidoM2} = {sumaA + PedidoM2}: {Entra(sumaA)}");
        var sumaB = await b.Bacheos.Where(x => x.TramoId == tramoId).SumAsync(x => x.AreaM2);
        Console.WriteLine($"  B lee: {sumaB} m² registrados; {sumaB} + {PedidoM2} = {sumaB + PedidoM2}: {Entra(sumaB)}");

        a.Bacheos.Add(new Bacheo { Id = Guid.NewGuid(), TramoId = tramoId, AreaM2 = PedidoM2 });
        await a.SaveChangesAsync();
        Console.WriteLine($"  A registra {PedidoM2} m² (SaveChangesAsync)");

        string? fallo = await PasoAsync("B registra 4 m² (SaveChangesAsync)", async () =>
        {
            b.Bacheos.Add(new Bacheo { Id = Guid.NewGuid(), TramoId = tramoId, AreaM2 = PedidoM2 });
            await b.SaveChangesAsync();
        });

        await txA.CommitAsync();
        Console.WriteLine("  A confirma");

        fallo ??= await PasoAsync("B confirma", () => txB.CommitAsync());
        return fallo;
    }

    static string Entra(decimal suma) => suma + PedidoM2 <= CupoM2 ? $"entra en el cupo de {CupoM2} m²" : "no entra";

    /// <summary>Corre un paso de B; si la base lo rechaza con 40001, lo muestra y devuelve el fallo.</summary>
    static async Task<string?> PasoAsync(string descripcion, Func<Task> paso)
    {
        try
        {
            await paso();
            Console.WriteLine($"  {descripcion}");
            return null;
        }
        catch (Exception ex) when (FalloDeSerializacion(ex) is { } pg)
        {
            Console.WriteLine($"  {descripcion}: FALLA ({ex.GetType().Name})");
            Console.WriteLine($"    SQLSTATE {pg.SqlState}: {pg.MessageText}");
            if (pg.Detail is not null) Console.WriteLine($"    Detalle: {pg.Detail}");
            if (pg.Hint is not null) Console.WriteLine($"    Sugerencia: {pg.Hint}");
            return $"SQLSTATE {pg.SqlState}";
        }
    }

    /// <summary>El PostgresException con SQLSTATE 40001 (serialization_failure), suelto o envuelto por EF.</summary>
    static PostgresException? FalloDeSerializacion(Exception? ex)
    {
        for (; ex is not null; ex = ex.InnerException)
            if (ex is PostgresException { SqlState: PostgresErrorCodes.SerializationFailure } pg)
                return pg;
        return null;
    }
}
```

El programa: lee la cadena de conexión, muestra las versiones y el nivel por defecto de la base, y corre los casos pedidos.

```csharp
// src/EJ-N2.18.Aislamiento/Program.cs
using System.Data;
using Aislamiento;
using Microsoft.EntityFrameworkCore;
using Npgsql;

// EJ-N2.18 · Niveles de aislamiento: qué ve una transacción de lo que escribe otra.
// Dos sesiones, A y B (dos DbContext, cada uno con su conexión), contra el mismo PostgreSQL. Cada transacción se abre
// con BeginTransactionAsync(IsolationLevel), y la base dice con qué nivel quedó.
//   - lectura-rc, lectura-rr: A lee el estado de un tramo, B lo cambia y confirma, A vuelve a leer.
//   - cupo-rc, cupo-rr, cupo-ser: A y B leen cuánto bacheo hay, ven que entra el suyo y cada una lo registra.
// Uso: dotnet run -- [casos]    (sin casos, corren todos, en este orden)

var cadena = Environment.GetEnvironmentVariable("ConnectionStrings__Aislamiento")
             ?? throw new InvalidOperationException("Falta la variable ConnectionStrings__Aislamiento.");
// El detalle de los errores de la base (el «Detail» de PostgreSQL): Npgsql lo oculta si no se lo pide.
cadena = new NpgsqlConnectionStringBuilder(cadena) { IncludeErrorDetail = true }.ConnectionString;

var casos = new Casos(cadena);
var lista = new (string Nombre, string Titulo, Func<Task> Correr)[]
{
    ("lectura-rc", "Lectura con READ COMMITTED",  () => casos.LecturaAsync(IsolationLevel.ReadCommitted)),
    ("lectura-rr", "Lectura con REPEATABLE READ", () => casos.LecturaAsync(IsolationLevel.RepeatableRead)),
    ("cupo-rc",    "Cupo con READ COMMITTED",     () => casos.CupoAsync(IsolationLevel.ReadCommitted)),
    ("cupo-rr",    "Cupo con REPEATABLE READ",    () => casos.CupoAsync(IsolationLevel.RepeatableRead)),
    ("cupo-ser",   "Cupo con SERIALIZABLE",       () => casos.CupoAsync(IsolationLevel.Serializable)),
};
var pedidos = args.Select(a => a.ToLowerInvariant()).ToHashSet();

Console.WriteLine($"Npgsql {typeof(NpgsqlConnection).Assembly.GetName().Version}, " +
                  $"EF Core {typeof(DbContext).Assembly.GetName().Version}");
await using (var fuente = NpgsqlDataSource.Create(cadena))
{
    await using var version = fuente.CreateCommand("SELECT version()");
    Console.WriteLine($"Base: {await version.ExecuteScalarAsync()}");
    await using var porDefecto = fuente.CreateCommand("SHOW default_transaction_isolation");
    Console.WriteLine($"Nivel por defecto de la base: {await porDefecto.ExecuteScalarAsync()}");
}
await casos.CrearEsquemaAsync();
Console.WriteLine("Esquema creado: Tramos y Bacheos.");

foreach (var (nombre, titulo, correr) in lista)
{
    if (pedidos.Count > 0 && !pedidos.Contains(nombre)) continue;
    Console.WriteLine();
    Console.WriteLine($"== {nombre} · {titulo} ==");
    await correr();
}
```

Las lecturas de A van con `AsNoTracking()`, la consulta sin seguimiento de [T-N2.1.5](#t-n2-1-5); el seguimiento es de [T-N2.7.2](#t-n2-7-2). En este código, según la documentación, no cambia nada: las dos lecturas son proyecciones a `string` (`.Select(t => t.Estado)`), y una proyección sin entidades no se sigue: «If the result set doesn't contain any entity types, then no tracking is done» ([Microsoft Learn, *Tracking vs. No-Tracking Queries*](https://learn.microsoft.com/en-us/ef/core/querying/tracking), «Tracking and custom projections»). El comentario de `LecturaAsync` vale para otra lectura: la del `Tramo` entero. Con seguimiento, la segunda consulta devolvería el objeto que el contexto ya sigue, y «EF Core doesn't overwrite current and original values of the entity's properties in the entry with the database values» (misma página): A vería «Regular» también con READ COMMITTED, y eso escondería lo que hace la base. El ejemplo no corrió ni la lectura sin `AsNoTracking()` ni la del `Tramo` entero: las dos quedan SIN VERIFICAR en esta guía.

Para correrlo (`SALIDA.md`, «Qué se corrió»), desde la raíz del repo de guías se abren dos contenedores, la base y el SDK, como en [T-N2.9.1](#t-n2-9-1); las órdenes que siguen al primer bloque se escriben adentro del segundo:

```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n2-18-pg -e POSTGRES_PASSWORD=guias -e POSTGRES_DB=aislamiento \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7
docker exec ej-n2-18-pg pg_isready -h 127.0.0.1 -U postgres -d aislamiento   # hasta que diga «accepting connections»

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n2-18-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N2.18-Niveles-De-Aislamiento \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Aislamiento=Host=localhost;Port=5432;Database=aislamiento;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# al terminar
docker stop ej-n2-18-pg
```

Adentro del SDK, desde la carpeta del ejemplo:

```bash
dotnet build EJ-N2.18-Niveles-De-Aislamiento.slnx
dotnet run --no-build --project src/EJ-N2.18.Aislamiento              # los cinco casos
dotnet run --no-build --project src/EJ-N2.18.Aislamiento -- cupo-ser  # sólo los casos que se nombran
```

El usuario y la clave son los del contenedor de prueba, ILUSTRATIVOS. Al arrancar, el programa muestra las versiones y `Nivel por defecto de la base: read committed` (`SALIDA.md`, «Salida completa»).

Las dos lecturas. Las líneas `[A · EF]` son el registro de EF; las demás, las escribe el programa:

```text
== lectura-rc · Lectura con READ COMMITTED ==
    [siembra · EF] Began transaction with isolation level 'ReadCommitted'.
    [siembra · EF] Committed transaction.
  Datos: el tramo RN99990020 en estado «Regular», con 4 m² de bacheo ya registrados; cupo 10 m².
    [A · EF] Began transaction with isolation level 'ReadCommitted'.
  A abre su transacción; la base dice: transaction_isolation = read committed
  A lee el estado: Regular
  B cambia el estado a «Malo» con un SaveChangesAsync, sin transacción propia: la base lo confirma al terminar la orden
  A vuelve a leer, en la misma transacción: Malo
  => lectura no repetible: la misma consulta, en la misma transacción, dio otro resultado
    [A · EF] Committed transaction.
  A confirma; una lectura nueva, fuera de la transacción, ve: Malo

== lectura-rr · Lectura con REPEATABLE READ ==
    [siembra · EF] Began transaction with isolation level 'ReadCommitted'.
    [siembra · EF] Committed transaction.
  Datos: el tramo RN99990020 en estado «Regular», con 4 m² de bacheo ya registrados; cupo 10 m².
    [A · EF] Began transaction with isolation level 'RepeatableRead'.
  A abre su transacción; la base dice: transaction_isolation = repeatable read
  A lee el estado: Regular
  B cambia el estado a «Malo» con un SaveChangesAsync, sin transacción propia: la base lo confirma al terminar la orden
  A vuelve a leer, en la misma transacción: Regular
  => A leyó lo mismo las dos veces: no ve lo que B confirmó después de que A empezó
    [A · EF] Committed transaction.
  A confirma; una lectura nueva, fuera de la transacción, ve: Malo
```

Con READ COMMITTED, la segunda consulta de A vio lo que B confirmó entre las dos. Con REPEATABLE READ, A siguió viendo la foto del comienzo de su transacción, y sólo una lectura nueva, después de confirmar, vio «Malo». El `SaveChangesAsync` de B es una sola orden, y EF no abrió transacción para ella: no hay ningún «Began transaction» de B. Es el comportamiento por defecto que [T-N2.9.3](#t-n2-9-3) cita para la variante C-1.

El orden de los pasos de `cupo-ser`, el que fija `IntentoAsync`, con lo que respondió la base en la corrida:

```mermaid
sequenceDiagram
  participant A as Sesión A
  participant PG as PostgreSQL 18.7
  participant B as Sesión B
  A->>PG: BeginTransactionAsync(Serializable)
  B->>PG: BeginTransactionAsync(Serializable)
  A->>PG: SUM(AreaM2) del tramo
  PG-->>A: 4.00 m²
  B->>PG: SUM(AreaM2) del tramo
  PG-->>B: 4.00 m²
  A->>PG: INSERT de 4 m² (SaveChangesAsync)
  B->>PG: INSERT de 4 m² (SaveChangesAsync)
  A->>PG: COMMIT
  PG-->>A: confirmada
  B->>PG: COMMIT
  PG-->>B: SQLSTATE 40001
  Note over B: 2.º intento, con contexto, transacción y lectura nuevos
  B->>PG: SUM(AreaM2) del tramo
  PG-->>B: 8.00 m²
  B->>PG: ROLLBACK (8 + 4 no entra en el cupo)
```

El cupo con SERIALIZABLE. `cupo-rc` y `cupo-rr` siguen los mismos pasos hasta «B registra 4 m²», y ahí las dos sesiones confirman y la última línea dice «3 bacheos, 12.00 m² (cupo 10 m²) => SE PASÓ DEL CUPO»; están enteros en `SALIDA.md`:

```text
== cupo-ser · Cupo con SERIALIZABLE ==
    [siembra · EF] Began transaction with isolation level 'ReadCommitted'.
    [siembra · EF] Committed transaction.
  Datos: el tramo RN99990020 en estado «Regular», con 4 m² de bacheo ya registrados; cupo 10 m².
    [A · EF] Began transaction with isolation level 'Serializable'.
    [B · EF] Began transaction with isolation level 'Serializable'.
  A y B abren sus transacciones; la base dice: A = serializable, B = serializable
  A lee: 4.00 m² registrados; 4.00 + 4 = 8.00: entra en el cupo de 10 m²
  B lee: 4.00 m² registrados; 4.00 + 4 = 8.00: entra en el cupo de 10 m²
  A registra 4 m² (SaveChangesAsync)
  B registra 4 m² (SaveChangesAsync)
    [A · EF] Committed transaction.
  A confirma
  B confirma: FALLA (PostgresException)
    SQLSTATE 40001: could not serialize access due to read/write dependencies among transactions
    Detalle: Reason code: Canceled on identification as a pivot, during commit attempt.
    Sugerencia: The transaction might succeed if retried.
  B atrapa el SQLSTATE 40001 y vuelve a empezar: contexto nuevo, transacción nueva, lectura nueva
    [B, 2.º intento · EF] Began transaction with isolation level 'Serializable'.
  B (2.º intento) lee: 8.00 m² registrados; 8.00 + 4 = 12.00
  B (2.º intento) no registra: se pasaría del cupo de 10 m²
    [B, 2.º intento · EF] Rolled back transaction.
  Quedó en la base: 2 bacheos, 8.00 m² (cupo 10 m²) => dentro del cupo
```

| Caso | Nivel que pidió EF y que dijo la base | Qué pasó |
| --- | --- | --- |
| `lectura-rc` | `ReadCommitted` / `read committed` | A leyó «Regular» y, en la misma transacción, «Malo»: **lectura no repetible** |
| `lectura-rr` | `RepeatableRead` / `repeatable read` | A leyó «Regular» las dos veces; después de confirmar, una lectura nueva vio «Malo» |
| `cupo-rc` | `ReadCommitted` / `read committed` | A y B confirmaron: 3 bacheos, 12 m², **más que el cupo de 10** |
| `cupo-rr` | `RepeatableRead` / `repeatable read` | lo mismo: 12 m² |
| `cupo-ser` | `Serializable` / `serializable` | A confirmó; **B falló al confirmar con SQLSTATE 40001**. En el reintento leyó 8 m² y no registró: 2 bacheos, 8 m² |

Lo que se lee en la salida (cada punto dice de dónde sale):
- **En `cupo-rr` cada sesión leyó una sola vez, con su foto,** y aun así se pasó del cupo. Ninguna escribe la fila que lee la otra: cada una agrega un bacheo y suma los que había, y decidió con una suma que la otra estaba por cambiar (`README.md`, «En los casos de cupo…», y la salida de `cupo-rr` en `SALIDA.md`, «Salida completa»).
- **Dónde falla B:** con SERIALIZABLE, el `INSERT` de B (su `SaveChangesAsync`) pasó, y la base lo rechazó en el `COMMIT`, con el detalle «Canceled on identification as a pivot, during commit attempt» y la sugerencia «The transaction might succeed if retried» (`SALIDA.md`, «Lo que se lee en la salida»).
- **El tipo de la excepción:** el 40001 llegó como `PostgresException`, la excepción de Npgsql, desde `CommitAsync`, sin envolver en `DbUpdateException` (`SALIDA.md`, «Lo que se lee en la salida»). Un `catch` que espere sólo `DbUpdateException`, como el 23505 de [T-N2.9.3](#t-n2-9-3), que salió de `SaveChangesAsync`, no lo atrapa. Por eso `FalloDeSerializacion`, en `Casos.cs`, recorre la excepción y sus internas: así sirve en los dos lugares. Que el 40001 aparezca alguna vez en `SaveChangesAsync`, envuelto, no se corrió: SIN VERIFICAR.
- **El reintento es del programa, no de EF:** B empieza de nuevo, con otro contexto, otra transacción y otra lectura (`SALIDA.md`, «Lo que se lee en la salida»). EF no lo hace solo con una transacción abierta a mano: «Manually controlling transactions in this way is incompatible with implicitly invoked retrying execution strategies» ([Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), «Controlling transactions»). La otra vía es una estrategia de reintento que envuelve la transacción entera: con una transacción abierta a mano, la página de EF pide usar «the execution strategy returned by 'DbContext.Database.CreateExecutionStrategy()' to execute all the operations in the transaction as a retriable unit» ([Microsoft Learn, *Connection Resiliency*](https://learn.microsoft.com/en-us/ef/core/miscellaneous/connection-resiliency), «Execution strategies and transactions»), y Npgsql 10.0.3 cuenta el 40001 entre los errores transitorios (`PostgresException.IsTransient`, caso `SerializationFailure`, [fuente v10.0.3](https://github.com/npgsql/npgsql/blob/v10.0.3/src/Npgsql/PostgresException.cs)). Que esa estrategia reintente el 40001 de `cupo-ser` no se corrió: SIN VERIFICAR.
- **La segunda corrida** de `cupo-ser`, sobre la misma base, dio lo mismo (`SALIDA.md`, «Salida completa», la corrida con `-- cupo-ser`).

Lo que el ejemplo no corre, y queda SIN VERIFICAR en esta guía: la lectura sucia y la fantasma; dos transacciones REPEATABLE READ que cambian la misma fila, donde la página también anuncia fallos de serialización («Applications using this level must be prepared to retry transactions due to serialization failures», §13.2.2); y la salida que la página nombra para hacer cumplir reglas con REPEATABLE READ, los bloqueos explícitos.

Dónde: EJ-N2.18, `Ejemplos/01-Clean/EJ-N2.18-Niveles-De-Aislamiento/`, `SALIDA.md`, los cinco casos, la tabla «Resultado» y la segunda corrida de `cupo-ser`; SDK 10.0.403, EF Core 10.0.12, Npgsql 10.0.3, PostgreSQL 18.7, 2026-12-10.

#### 5. Preguntas guía

- En `lectura-rc`, ¿qué consulta de A vio el cambio de B, y por qué la misma consulta en `lectura-rr` no lo vio?
  *Pista:* las dos citas de la primera pregunta de la [parte 2](#t-n2-9-4), y las salidas de las dos lecturas en la parte 4.
- En `cupo-rr` cada sesión leyó una sola vez y aun así quedaron 12 m². ¿Qué no evita REPEATABLE READ, y qué nivel lo evita?
  *Pista:* el «Qué no es» de la segunda pregunta de la [parte 2](#t-n2-9-4) y la tabla 13.1; el primer punto de «Lo que se lee en la salida», en la parte 4.
- Si el servicio del alta atrapa sólo `DbUpdateException`, ¿atrapa el 40001 de `cupo-ser`? ¿De qué llamada sale, y qué hay que repetir?
  *Pista:* el tercer y el cuarto punto de «Lo que se lee en la salida», en la [parte 4](#t-n2-9-4), y `CupoAsync` en `Casos.cs`.
- Si quitás `AsNoTracking()` de las lecturas de A, ¿cambia la corrida? ¿Y si A leyera el `Tramo` entero, con seguimiento, en vez de su estado?
  *Pista:* el párrafo que sigue al código, en la [parte 4](#t-n2-9-4); la consulta sin seguimiento, en [T-N2.1.5](#t-n2-1-5). La segunda pregunta no está corrida: se responde cambiando la proyección por `SingleAsync(t => t.Codigo == Codigo)` sin `AsNoTracking()` y corriendo `lectura-rc`.
- Mirando sólo el registro de EF, ¿sabés con qué nivel quedó la transacción en la base? ¿Qué agrega la línea «la base dice»?
  *Pista:* «Qué demuestra», en la [parte 4](#t-n2-9-4), y `NivelEnLaBaseAsync` en `Casos.cs`.
- ¿Cuándo no aplica? Cuando el alta no lee nada para decidir lo que escribe, cuando la regla la hace cumplir una restricción de la tabla, que rechaza en cualquier orden, y cuando nadie más escribe esas tablas al mismo tiempo.
  *Pista:* la fila E1 de la [parte 3](#t-n2-9-4) y el último «Qué no es» de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Está en una transacción, así que no le afecta lo que hagan los demás» | La transacción da la atomicidad; qué ve de los demás lo dice su nivel, y se nombra |
| Controlar un cupo leyendo una suma con READ COMMITTED o REPEATABLE READ (`cupo-rc`, `cupo-rr`) | SERIALIZABLE con el reintento ante el 40001 (`cupo-ser`) |
| Pasar a SERIALIZABLE sin escribir el reintento | Atrapar el 40001 y correr la transacción entera de nuevo: contexto, transacción y lectura nuevos |
| Probar el nivel con una sola sesión, o leyendo entidades con seguimiento | Dos sesiones, lecturas que no devuelven una entidad ya seguida (una proyección o `AsNoTracking()`) y el nivel leído en la base |

**Antipatrones.** Reintentar sólo el `CommitAsync` que falló, con el mismo contexto y lo que ya se leyó; dar por aplicado el nivel pedido sin preguntárselo a la base; subir todo a SERIALIZABLE por las dudas, cuando seguir las dependencias tiene su costo: «The monitoring of read/write dependencies has a cost, as does the restart of transactions which are terminated with a serialization failure» (§13.2.3).

**Puntos clave.**
- La atomicidad es lo mío entero o nada; el aislamiento, cuánto veo de lo de otros.
- READ COMMITTED, el de PostgreSQL por defecto: cada consulta ve lo confirmado hasta que empieza.
- REPEATABLE READ: una sola foto por transacción, tomada con su primera consulta, pero dos altas pueden romper juntas una regla.
- SERIALIZABLE lo impide con un 40001 que el programa atrapa y reintenta entero.

#### 7. Anexo

Plantilla comentada de la ficha de nivel, una por caso de uso que lee antes de escribir:

| Campo | Pregunta que lo completa |
| --- | --- |
| Caso de uso | ¿Qué lee para decidir, y qué escribe con eso? |
| Quién más escribe | ¿Qué otra transacción puede cambiar lo que leí mientras la mía está abierta: otra alta, QGIS? |
| Riesgo | ¿Es una lectura no repetible (vuelvo a leer lo mismo) o una regla que cumplen dos altas por separado y no juntas? |
| Nivel pedido | ¿Qué `IsolationLevel` pasa a `BeginTransactionAsync`, y con qué motivo? |
| Comprobación | ¿Qué dice `current_setting('transaction_isolation')` dentro de la transacción? ¿Qué corrida con dos sesiones lo muestra? |
| Ante el 40001 | ¿Dónde se atrapa (`SaveChangesAsync` o `CommitAsync`), cuántas veces se reintenta y qué se hace al agotar los intentos? |

**Lista de verificación.**
- [ ] El caso de uso que lee antes de escribir nombra su nivel.
- [ ] El nivel se leyó en la base, no sólo en el registro de EF.
- [ ] Con SERIALIZABLE, el reintento corre la transacción entera, con un contexto nuevo.
- [ ] La corrida con dos sesiones no lee entidades ya seguidas: proyecta o usa `AsNoTracking()`.

**Fuentes.** [PostgreSQL 18, *Transaction Isolation*](https://www.postgresql.org/docs/18/transaction-iso.html), §13.2 (tabla 13.1), §13.2.1, §13.2.2 y §13.2.3; [PostgreSQL 18, *Client Connection Defaults*](https://www.postgresql.org/docs/18/runtime-config-client.html), `default_transaction_isolation`; [Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), «Controlling transactions» y «Using System.Transactions»; [Microsoft Learn, `RelationalDatabaseFacadeExtensions.BeginTransactionAsync`](https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.relationaldatabasefacadeextensions.begintransactionasync?view=efcore-10.0), la sobrecarga con `IsolationLevel`; [Microsoft Learn, *Tracking vs. No-Tracking Queries*](https://learn.microsoft.com/en-us/ef/core/querying/tracking), «Tracking and custom projections»; [Microsoft Learn, *Connection Resiliency*](https://learn.microsoft.com/en-us/ef/core/miscellaneous/connection-resiliency), «Execution strategies and transactions»; [Npgsql v10.0.3, `PostgresException.cs`](https://github.com/npgsql/npgsql/blob/v10.0.3/src/Npgsql/PostgresException.cs), `IsTransient`; todas consultadas el 2026-12-10; EJ-N2.18, `README.md` y `SALIDA.md`.
