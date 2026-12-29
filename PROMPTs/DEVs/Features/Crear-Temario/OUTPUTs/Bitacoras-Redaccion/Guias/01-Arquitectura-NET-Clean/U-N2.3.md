<a id="u-n2-3"></a>
## U-N2.3 Evolución versionada del esquema

Marca PPS: esencial (tarea 7 del Plan de Trabajo de la PPS, «Estructura versionada según el diccionario»)<!-- etapa 6: PC:L343 --> · complementario (T-N2.3.2) · opcional (T-N2.3.4)

**Qué es.** Hasta [U-N2.2](#u-n2-2) la base del caso nació una sola vez, vacía, con la primera migración; en un proyecto vivo el modelo sigue cambiando cuando la base ya tiene tramos cargados, y la base no se entera sola. Esta unidad enseña a llevar cada cambio del modelo a la base sin perder lo que ya está, a aplicarlo en otra computadora, y qué no se hace. Todo eso supone que manda la clase: el modelo es la fuente de verdad y la base lo sigue por migraciones. Es una de tres estrategias para el esquema, la de este proyecto; las otras dos están en [T-N2.8.4](#t-n2-8-4).

**Para quién.** El practicante que cambia el modelo del tramo cuando ya hay tramos en la base (escenario E1; la superficie es el contexto C4) y el que tiene que levantar el sistema en una computadora que nunca lo tuvo (E4). Sirve igual con el desarrollo tradicional o con SDD (contexto C1), y en el compromiso y en los Bloques (contexto C3): cambia quién aplica las migraciones y cómo se pide la evidencia, no la migración. Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Cambiar el modelo, generar la migración, leer su código y su SQL antes de aplicarla, corregirla cuando choca con los datos que ya están, aplicarla con la actualización local a una base vacía y a una que tiene la migración anterior, y explicar por qué el esquema no se crea desde el modelo; en complementario, producir el script idempotente y aplicarlo dos veces sin cambiar nada. Se comprueba reproduciendo los pasos 4 a 15 de EJ-N2.8 contra su `SALIDA.md`, desde el estado de partida que esa salida describe (la carpeta guarda el estado final: ver [T-N2.3.1](#t-n2-3-1)), distinguiendo la migración de la instantánea (la pregunta de identificación de la unidad) y con el punto 4 de la definición de terminado del Plan de Trabajo de la PPS: «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->.

**Qué hay que saber antes.**
- [U-N2.2](#u-n2-2) (esta guía, «PostgreSQL con PostGIS desde .NET»): el proveedor de PostgreSQL y la cadena de conexión que llega por una variable de entorno.
- [T-N2.1.4](#t-n2-1-4) (esta guía, «Del diccionario al esquema»): qué tablas, claves y restricciones salen del diccionario.
- [U-N6.1](#u-n6-1)<!-- etapa 6 --> (complemento de Entorno, «Git y ramas cortas»): qué es un commit, porque la migración y la instantánea entran juntas en el mismo.
- [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno, «Contenedores, imágenes, volúmenes»): los ejemplos levantan la base y el SDK en contenedores.
- La herramienta `dotnet ef` se usa aquí antes de que la guía la explique: se da hecha en el manifiesto `.config/dotnet-tools.json` del repositorio de guías (`dotnet-ef` 10.0.12, que trae `dotnet tool restore`); se aprende en [T-N2.8.1](#t-n2-8-1), el capítulo siguiente.
- Los datos del caso (zonas, rutas, los tramos `RN99990020` y `RN99990030` y el catálogo de superficie) se dan hechos en `Caso-De-Estudio.md` (§3.1 y §5.2).

**Temas.** [T-N2.3.1 Migración, instantánea, actualización local](#t-n2-3-1) · [T-N2.3.2 Historial, script idempotente y *bundle*](#t-n2-3-2) · [T-N2.3.3 Lo que no se hace](#t-n2-3-3) · [T-N2.3.4 La base que dice su versión](#t-n2-3-4)

<a id="t-n2-3-1"></a>
### T-N2.3.1 Migración, instantánea, actualización local

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N2.8 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`); EJ-N2.7 (AC, segunda parte: corrida el 2026-12-09, con `SALIDA.md`); EJ-N2.5 (E, texto)

#### 1. Resumen ejecutivo

**Qué se aprende.** A llevar un cambio del modelo a una base que ya tiene datos: generar la migración, leerla antes de aplicarla, corregirla si choca con lo que hay, y aplicarla en tu computadora.

**Qué se necesita.** El modelo del tramo de [U-N2.1](#u-n2-1) con el proveedor de [U-N2.2](#u-n2-2); una base PostgreSQL en un contenedor; `dotnet ef` restaurado desde el manifiesto del repositorio.

Agregaste la superficie a la clase `Tramo` y a su configuración. El código compila, pero la tabla `Tramos` de la base no tiene esa columna: nadie se la agregó. La migración es el archivo que describe ese paso, del esquema de ayer al de hoy; la herramienta la genera comparando tu modelo con una foto del modelo anterior, la instantánea, y la base la recibe cuando la aplicás. Esta sección hace el recorrido completo con la superficie, sobre una base con dos tramos cargados, y muestra que la migración tal como sale de la herramienta la base la rechaza: por eso se lee antes de aplicarla. La migración aplicada deja una fila en el historial, que usa [T-N2.3.2](#t-n2-3-2).

#### 2. Definición

**¿Cómo se entera la base de que agregué la superficie al tramo?**

**Respuesta: no se entera sola; se entera por una migración, un archivo de código que describe el paso del esquema anterior al nuevo y que vos aplicás.**

Resuelve cambiar el esquema sin tirar la base: «The migrations feature in EF Core provides a way to incrementally update the database schema to keep it in sync with the application's data model while preserving existing data in the database» ([Microsoft Learn, *Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/)). Cada migración tiene dos métodos: `Up`, que hace el paso, y `Down`, que lo deshace. En EJ-N2.8, cambiar el modelo no toca la base (paso 3); la herramienta avisa que falta una migración (paso 4) y `dotnet ef migrations add SuperficieDelTramo` la escribe (paso 5). **Qué no es:** crear el esquema desde el modelo. Eso arma las tablas de hoy, de una vez, sin anotar ningún paso, y deja una base que ya no se puede migrar ([T-N2.3.3](#t-n2-3-3)). Tampoco es un `ALTER TABLE` escrito a mano en tu base: cambia esa base y ninguna otra, no queda en el historial, y la próxima migración que genere la herramienta no lo sabe. Ni es la instantánea, que se define abajo.

**¿Contra qué compara la herramienta mi modelo para saber qué cambió desde la última migración?**

**Respuesta: contra la instantánea del modelo, un archivo de código (`TramosDbContextModelSnapshot.cs`) que la herramienta reescribe cada vez que agrega una migración.**

Resuelve calcular la diferencia sin mirar la base: «EF Core compares the current model against a snapshot of the old model to determine the differences, and generates migration source files»; «the model snapshot is one of the files generated by EF Core when you add a migration, and is checked into source control» (*Migrations Overview*, la misma página). **Qué no es:** la migración. La instantánea no se aplica a la base ni tiene `Up` ni `Down`; describe el modelo entero, no un paso. Criterio de esta guía: la instantánea entra en el mismo commit que su migración y no se edita a mano. En EJ-N2.8 se editó la migración y no la instantánea, y la herramienta siguió diciendo que no había cambios sin migrar (paso 15).

**¿Cómo veo, sin tocar la base, el SQL que va a mandar el cambio?**

**Respuesta: con `dotnet ef migrations script <desde> <hasta>`, que imprime el SQL de esas migraciones sin aplicarlo.**

Resuelve leer antes de aplicar: «always inspect the generated migrations and test them before applying to a production database. A migration may drop a column when the intent was to rename it, or may fail for various reasons when applied to a database» ([Microsoft Learn, *Applying Migrations*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying)). En EJ-N2.8 el SQL mostró la columna obligatoria con `DEFAULT 0` antes de una restricción que sólo admite 1 y 2 (paso 7); aplicada sobre dos tramos, falló (paso 11). **Qué no es:** el script idempotente de [T-N2.3.2](#t-n2-3-2), que se arma para aplicar en otra base; este es para leer.

**¿Con qué orden llevo la base de mi computadora hasta la última migración mientras desarrollo?**

**Respuesta: con la actualización local, `dotnet ef database update`.**

Resuelve el día a día: «For local development, `dotnet ef database update` or `Update-Database` is usually the simplest option» (*Applying Migrations*). Si la base no existe, la crea; después aplica las migraciones que no figuran en el historial (EJ-N2.7, paso 14), y la segunda vez no aplica nada (paso 15). Con un nombre, `dotnet ef database update Inicial`, lleva la base hasta esa migración (EJ-N2.8, paso 8). **Qué no es:** el camino a producción. La misma página advierte: «The SQL commands are applied directly by the tool, without giving the developer a chance to inspect or modify them», y la herramienta necesita el SDK y el código fuente en la máquina donde corre; para otra base están el script y el *bundle* ([T-N2.3.2](#t-n2-3-2)).

En el diagrama y en las salidas, «rc» es el código de salida de la orden, el número que devuelve al terminar (en `SALIDA.md`, `[rc=1]`): 0 cuando terminó bien; en la compuerta, 1 quiere decir «falta una migración».

```mermaid
flowchart LR
  M[Cambio del modelo] --> C{has-pending-model-changes}
  C -- rc 1 --> A[migrations add]
  A --> I[Migración + instantánea]
  I --> L[migrations script: leer el SQL]
  L --> D{¿choca con los datos?}
  D -- sí --> E[Editar la migración]
  E --> L
  D -- no --> U[database update]
  U --> H[Fila en __EFMigrationsHistory]
  C -- rc 0 --> N[Nada que migrar]
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La superficie llega al tramo como una segunda migración sobre una base que ya tiene tramos (EJ-N2.8) | C4: la superficie es el dato del contexto C4; la migración tiene que darle un valor del catálogo a cada tramo que ya estaba. C1: ver el párrafo de abajo |
| E2 | El bacheo llega a la base de la misma forma, como otra migración de la cadena (en EJ-N3.3, la migración de los bacheos) | — |
| E3 | La migración deja la restricción de catálogo en la tabla, y la cumple también una fila que llega desde QGIS. La migración no se escribe desde QGIS: QGIS escribe en las tablas que ella dejó ([T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->) | C3: QGIS entra con los Bloques 1 y 2 |
| E4 | En otra computadora, la base nace vacía y recibe todas las migraciones en orden (EJ-N2.7, paso 14) | C3: en el compromiso, la base de la demostración |
| E5, E6, E7 | No aplica: la captura sin conexión, la revisión en oficina y el paso del problema a las tareas no cambian el esquema | — |

En C1, con el desarrollo tradicional (B), cada migración cita en su nombre o en su comentario la fila del diccionario que la pide; con SDD (C), la tarea verifica «migraciones aplicadas sobre base vacía», y el agente que genera la migración no la aprueba: la lee el practicante antes de aceptarla (criterio de esta guía, tomado de la metodología del temario para esta unidad).

#### 4. Ejemplos concretos

**EJ-N2.8 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`).** Lo usan también [T-N2.3.2](#t-n2-3-2) y [T-N2.3.3](#t-n2-3-3).
- **Demuestra** un cambio del modelo que llega a una base con datos: la superficie se suma al tramo con una segunda migración, `SuperficieDelTramo`, sobre una base que tiene la primera, `Inicial`, y dos tramos. La herramienta avisa que el modelo cambió sin migración; la migración se lee; tal como sale, la base la rechaza (**23514**), y se corrige editándola. Después, el script idempotente y el *bundle* ([T-N2.3.2](#t-n2-3-2)).
- **Precondiciones.** El SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; los paquetes de `Directory.Packages.props` de la raíz (EF Core y `Relational` 10.0.12, `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3; `Microsoft.EntityFrameworkCore.Design` 10.0.12 en la WebAPI); `dotnet-ef` 10.0.12 del manifiesto; una base `postgis/postgis:18-3.7` y su `psql`. Dos variables, nunca en el repositorio: `ConnectionStrings__Tramos` (la aplicación y `dotnet ef`) y `ConnectionStrings__TramosPruebas` (las pruebas de la categoría `Base`, que **borran y vuelven a crear** la base que nombra).
- **De dónde viene.** Es una copia de EJ-N2.7 completo que vuelve un paso atrás: su `Inicial` se generó sin la superficie, para que la superficie llegue como segunda migración. El modelo final y la instantánea son los de EJ-N2.7 (la instantánea es idéntica, comparada en la misma copia del repositorio); la tabla no del todo: aquí `Superficie` queda última y con `Default 0`.
- **Resultado esperado.** La compuerta en rojo (rc 1) y después en verde; la migración generada falla con 23514 y la base queda como estaba; corregida, los dos tramos quedan con superficie 1 y 2 y el historial con dos filas. Con base, 68 pruebas en verde (36 en Domain, 8 en Application, 22 en Infrastructure y 2 en WebAPI).
- **Dónde.** `Ejemplos/01-Clean/EJ-N2.8-Migracion-Aditiva/` del repositorio de guías (`README.md` y `SALIDA.md`); revisión `264647b`. Corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7`, digest `sha256:d15ce495…3f21269` (PostgreSQL 18.7 con PostGIS 3.7).

El cambio del modelo, escrito a mano. El catálogo, en Domain (`src/EJ-N2.8.Tramos.Domain/Superficie.cs`):

```csharp
namespace Tramos.Domain;

/// <summary>
/// El tipo de superficie del tramo. Es el dato del tramo que cambia el cálculo (contexto C4).
/// Son los valores del catálogo v1 del caso de estudio (ILUSTRATIVOS: el organismo todavía no dio los suyos).
/// </summary>
public enum Superficie
{
    // Empieza en 1 a propósito: el 0 es el valor por omisión de un enum, y aquí quiere decir
    // «nadie eligió la superficie».
    Pavimentada = 1,
    NoPavimentada = 2,
}
```

En `Tramo.cs`, la propiedad y el método `Crear` con el parámetro y la regla nuevos (las líneas con `superficie` son las que suma el `diff` del paso 3; `RevisarPrecision` y el resto de la clase no cambian):

```csharp
    public Superficie Superficie { get; private set; }

    public static Tramo Crear(
        CodigoDeTramo? codigo,
        Superficie superficie,
        decimal progresivaOrigenKm,
        decimal progresivaDestinoKm)
    {
        if (!Enum.IsDefined(superficie))
            throw new DomainException("La superficie del tramo es obligatoria: pavimentada o no pavimentada.");
        if (progresivaOrigenKm < 0)
            throw new DomainException("La progresiva de origen no puede ser negativa.");
        RevisarPrecision(progresivaOrigenKm, "de origen");
        RevisarPrecision(progresivaDestinoKm, "de destino");
        if (progresivaDestinoKm <= progresivaOrigenKm)
            throw new DomainException("La progresiva de destino tiene que ser mayor que la de origen.");

        return new Tramo
        {
            Id = Guid.NewGuid(),
            Codigo = codigo,
            Superficie = superficie,
            ProgresivaOrigenKm = progresivaOrigenKm,
            ProgresivaDestinoKm = progresivaDestinoKm,
        };
    }
```

El comando suma `Superficie Superficie` entre `Codigo` y las progresivas, y el caso de uso la pasa a `Tramo.Crear`. En `TramoConfiguration.cs`, en Infrastructure, la columna obligatoria y la restricción de catálogo:

```csharp
        // Obligatoria, y sólo con los valores del catálogo. La restricción vive en la tabla: también la
        // cumple una fila que llega por fuera de la aplicación (QGIS). El texto entre comillas es el
        // nombre de la columna en PostgreSQL.
        builder.Property(t => t.Superficie).IsRequired();
        var superficies = string.Join(", ", Enum.GetValues<Superficie>().Select(s => (int)s));
        builder.ToTable(tabla => tabla.HasCheckConstraint(
            "CK_Tramos_Superficie", $"\"Superficie\" IN ({superficies})"));
```

**De dónde se parte.** La carpeta guarda el estado final: las dos migraciones, con `SuperficieDelTramo` ya corregida. Sobre ella, la compuerta ya da 0 (paso 15) y la base no muestra el 23514. Para hacer el recorrido se parte del estado de partida que da `SALIDA.md` («Qué se corrió»): la carpeta sin lo que muestra el `diff` del paso 3 (sin `Superficie.cs` ni las líneas de la superficie) y sin `Persistence/Migrations/`. Desde ahí se genera `Inicial` (paso 2), se escribe el cambio del modelo de arriba (paso 3) y se siguen las órdenes de abajo; la `SuperficieDelTramo` que genere la herramienta es la que todavía no tiene la corrección.

Las órdenes, desde la carpeta del ejemplo, adentro del contenedor del SDK (cómo se abren la base y el SDK está en `SALIDA.md`, «Qué se corrió»):

```bash
dotnet tool restore
P="--project src/EJ-N2.8.Tramos.Infrastructure --startup-project src/EJ-N2.8.Tramos.WebAPI"
dotnet ef migrations has-pending-model-changes $P            # ¿cambió el modelo sin migración?
dotnet ef migrations add SuperficieDelTramo $P --output-dir Persistence/Migrations
dotnet ef migrations script Inicial SuperficieDelTramo $P    # leer antes de aplicar
dotnet ef database update Inicial $P                         # la base con la primera
# cargar zonas, rutas y los dos tramos con psql (SALIDA.md, paso 9)
dotnet ef migrations list $P                                 # SuperficieDelTramo (Pending)
dotnet ef database update $P                                 # la segunda, sobre los datos
```

Las órdenes de `psql` de los pasos 9, 12 y 14 corren en otra terminal, en el host, desde la raíz del repositorio; después de corregir la migración (paso 13), los pasos 14 y 15 vuelven al contenedor del SDK (las órdenes, de `SALIDA.md`):

```bash
# en el host: paso 9, los datos que ya estaban
docker exec -i tramos-pg psql -U postgres -d tramos -c "INSERT INTO \"Zonas\" VALUES (1, 'Zona Norte'), (2, 'Zona Sur'); INSERT INTO \"Rutas\" (\"Codigo\", \"Nombre\", \"ZonaId\") VALUES ('RN9999', 'Ruta de ejemplo', 1), ('RN9998', 'Ruta del puerto', 1), ('RH0001', 'Ruta del sur', 2); INSERT INTO \"Tramos\" (\"Id\", \"Codigo\", \"ProgresivaOrigenKm\", \"ProgresivaDestinoKm\", \"RutaCodigo\") VALUES (gen_random_uuid(), 'RN99990020', 0, 12.5, 'RN9999'), (gen_random_uuid(), 'RN99990030', 12.5, 20, 'RN9999');"
# en el host: pasos 12 y 14, el historial y los tramos
docker exec -i tramos-pg psql -U postgres -d tramos -c 'SELECT "MigrationId", "ProductVersion" FROM "__EFMigrationsHistory"'
docker exec -i tramos-pg psql -U postgres -d tramos -c 'SELECT "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm" FROM "Tramos" ORDER BY 1'
# en el contenedor del SDK: paso 14, la migración corregida; paso 15, otra vez y la compuerta
dotnet ef database update $P
dotnet ef database update $P
dotnet ef migrations has-pending-model-changes $P
```

Lo que salió (`SALIDA.md`, pasos 4, 7, 11 y 12):

```text
Changes have been made to the model since the last migration. Add a new migration.
[rc=1]

ALTER TABLE "Tramos" ADD "Superficie" integer NOT NULL DEFAULT 0;
ALTER TABLE "Tramos" ADD CONSTRAINT "CK_Tramos_Superficie" CHECK ("Superficie" IN (1, 2));

23514: check constraint "CK_Tramos_Superficie" of relation "Tramos" is violated by some row
[rc=1]

      MigrationId       | ProductVersion
------------------------+----------------
 20261209095231_Inicial | 10.0.12
(1 row)
```

La herramienta le dio a la columna nueva, obligatoria, el valor por omisión 0, y la restricción rechazó el 0 de los dos tramos. La migración corre dentro de una transacción: la base quedó sin la columna y con una sola fila en el historial (paso 12). La corrección se escribe a mano en la migración (no en la instantánea): dos `UPDATE` entre la columna y la restricción, con la superficie que da el dueño del dato, aquí el conjunto de ejemplo del caso (ILUSTRATIVO). El `Up` corregido (paso 13):

```csharp
        protected override void Up(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.AddColumn<int>(
                name: "Superficie",
                table: "Tramos",
                type: "integer",
                nullable: false,
                defaultValue: 0);

            // Editado a mano, después de generarla. La columna nueva es obligatoria y la tabla ya tiene tramos:
            // la herramienta les pone 0 (defaultValue), y la restricción de catálogo, que sólo admite 1 y 2,
            // rechaza la migración entera. La superficie de cada tramo que ya estaba la da el dueño del dato;
            // aquí, el conjunto de ejemplo del caso de estudio (ILUSTRATIVO). Un tramo que no esté en la lista
            // sigue en 0, y la migración falla: la base no acepta un tramo sin superficie.
            migrationBuilder.Sql("""
                UPDATE "Tramos" SET "Superficie" = 1 WHERE "Codigo" = 'RN99990020';
                UPDATE "Tramos" SET "Superficie" = 2 WHERE "Codigo" = 'RN99990030';
                """);

            migrationBuilder.AddCheckConstraint(
                name: "CK_Tramos_Superficie",
                table: "Tramos",
                sql: "\"Superficie\" IN (1, 2)");
        }
```

Aplicada otra vez (paso 14), los dos tramos siguen con sus progresivas y tienen superficie (`RN99990020` con 1 y `RN99990030` con 2), y el historial tiene dos filas, `20261209095231_Inicial` y `20261209095239_SuperficieDelTramo`, las dos con `10.0.12`. Una tercera actualización da `No migrations were applied. The database is already up to date.` (paso 15). La prueba `Sobre_la_base_con_Inicial_y_dos_tramos_SuperficieDelTramo_suma_la_columna_sin_perder_filas` repite el recorrido contra la base de pruebas (paso 20).

**EJ-N2.7, segunda parte (AC: corrida el 2026-12-09, con `SALIDA.md`).** Es el paso de la cadena de código que deja la primera migración; la primera parte se ve en [U-N2.1](#u-n2-1).
- **Demuestra** la primera migración, `Inicial`, sobre una base que no existe: el SQL leído antes (paso 12: el historial, las tres tablas, la restricción de catálogo y los cuatro índices, dentro de `START TRANSACTION; … COMMIT;`), la migración pendiente (paso 13), `dotnet ef database update` que crea la base y la aplica (paso 14) y una segunda actualización que no aplica nada (paso 15). Sin migrar, el primer `INSERT` falla y la base responde **42P01**, `relation "Zonas" does not exist` (paso 17, falla provocada).
- **Precondiciones.** Las de EJ-N2.8, con la carpeta de EJ-N2.7.
- **Resultado esperado.** Con base, 67 pruebas en verde (36, 8, 21 y 2).
- **Dónde.** `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/` del repositorio de guías (`SALIDA.md`, «Segunda parte», pasos 8 a 19), revisión `aa7a889`; corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7`, el mismo digest.

**EJ-N2.5 (E, texto).** La guía de patrones de código de Lab-Documentos (repositorio público) dice lo mismo que EJ-N2.8 muestra: «Que la herramienta las genere no significa que no haya que leerlas: una migración puede proponer eliminar y recrear una columna donde bastaba renombrarla, con pérdida de datos que solo se ve leyendo el archivo. Las migraciones se revisan en el *pull request* como cualquier otro código.» Dónde: `Guides/Arquitectura/Organizacion-Estilo-Patrones-Codigo/60-Patrones-de-Codigo/Patrones-de-Acceso-a-Datos.md:L162`, revisión `19fa5b9`. Sus párrafos sobre cuándo se aplican (L164 y L166) los usan [T-N2.3.2](#t-n2-3-2) y [T-N2.3.3](#t-n2-3-3).

#### 5. Preguntas guía

- ¿Qué busco en la migración antes de aceptarla?
  - *Pista:* la falla del paso 11 y su corrección, en [T-N2.3.1, parte 4](#t-n2-3-1), y la lista de verificación de la parte 7.
- Agregás al tramo una columna obligatoria `FechaDeRelevamiento`. ¿Qué valor les va a poner la herramienta a los tramos que ya están, y quién decide el valor correcto?
  - *Pista:* lo que la herramienta le puso a la superficie en EJ-N2.8 (pasos 7 y 11) y quién da el valor en la corrección, en [T-N2.3.1, parte 4](#t-n2-3-1).
- En un pedido de revisión viene una migración nueva y la instantánea no cambió. ¿Qué va a pasar con la próxima migración que genere otra persona?
  - *Pista:* el segundo concepto de [T-N2.3.1, parte 2](#t-n2-3-1).
- Te piden «arreglar la migración que falló en la base de un compañero» y ya está aplicada en la tuya. ¿Editás esa migración o escribís otra?
  - *Pista:* el párrafo de la corrección (paso 13), en [T-N2.3.1, parte 4](#t-n2-3-1): mirá dónde estaba aplicada la migración cuando se editó; y el primer concepto de [T-N2.3.2, parte 2](#t-n2-3-2).
- ¿Cuándo no hacen falta migraciones? Cuando la base se tira y se vuelve a crear cada vez, como un laboratorio que no versiona el esquema (EJ-N2.4, en [T-N2.3.3](#t-n2-3-3)). En el caso no se cumple: la base guarda lo relevado.
  - *Pista:* EJ-N2.4, en [T-N2.3.3, parte 4](#t-n2-3-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `migrations add` y `database update` seguidos, sin mirar el SQL | `migrations script` antes de aplicar, y la migración probada sobre una base con datos como la real |
| Una columna obligatoria nueva con el 0 que puso la herramienta, y un catálogo que no admite el 0 | El valor de cada fila que ya estaba, dado por el dueño del dato y escrito en la migración, con un comentario que lo dice |
| La corrección hecha con un `UPDATE` a mano en la base de uno | La corrección dentro de la migración: viaja a toda base que la reciba (también en el script de [T-N2.3.2](#t-n2-3-2)) |
| La migración en un commit y la instantánea en otro | Las dos en el mismo commit |
| Una migración llamada `Cambios2` | `SuperficieDelTramo`: el nombre dice el paso |

**Antipatrones.** Editar la instantánea para «arreglar» una diferencia; borrar las migraciones y generar una sola nueva cuando la base de alguien ya tiene las viejas; confiar en que «compila» quiere decir que la base acepta el cambio.

**Lo que esta sección no detecta.** La restricción de catálogo vale también para lo que escribe QGIS, pero el formato del código del tramo no está en la base: el caso lo declara como un límite de la v1 (`Caso-De-Estudio.md` §8, «Las reglas que no viven en la base»). Una fila con un código mal formado que entre por QGIS hace fallar toda lectura que traiga el código de esa fila, no sólo la de ese tramo, porque la configuración vuelve a validar el código al leerlo. Se midió escribiendo la fila con SQL (EJ-N2.7, `SALIDA.md`, paso 22).

**Puntos clave.**
- La base no se entera sola de un cambio del modelo: se lo dice una migración, que vos aplicás.
- La migración es el paso; la instantánea es el modelo entero contra el que se calcula el paso siguiente.
- Una migración se lee antes de aplicarla: la que genera la herramienta puede chocar con los datos (23514 en EJ-N2.8).
- La migración se corrige; la instantánea no se toca.
- `dotnet ef database update` es para tu computadora; para otra base, [T-N2.3.2](#t-n2-3-2).

#### 7. Anexo

La migración no tiene plantilla propia en la guía: la genera la herramienta. Lo que se comenta es la revisión antes de aceptarla, campo por campo:

| Qué se revisa | Pregunta que lo completa |
| --- | --- |
| El nombre | ¿Dice el paso (qué entra o qué cambia), y cita la fila del diccionario que lo pide? |
| `Up`: columnas nuevas | ¿Es obligatoria? ¿La tabla ya tiene filas? ¿Qué valor les queda, y está en el catálogo? |
| `Up`: lo que se borra | ¿Hay un `DropColumn` o un `DropTable`? ¿Era eso, o era renombrar? Si es un borrado, ¿va en su propia migración y en una entrega posterior a la que dejó de usar la columna ([T-N2.3.3](#t-n2-3-3))? |
| `Up`: restricciones e índices | ¿Lo que ya está en la tabla las cumple? |
| SQL a mano (`migrationBuilder.Sql`) | ¿Por qué hace falta, quién dio los valores y qué pasa con una fila que no está en la lista? |
| `Down` | ¿Qué deshace, y qué no recupera (los datos)? Ver [T-N2.3.4](#t-n2-3-4) |
| La instantánea | ¿Cambió en el mismo commit, y nadie la editó a mano? |
| La prueba | ¿Se aplicó sobre una base vacía y sobre una con la migración anterior y datos? |

**Lista de verificación.**
- [ ] `dotnet ef migrations has-pending-model-changes` da 1 antes de generar y 0 después.
- [ ] Leí el SQL con `dotnet ef migrations script <anterior> <nueva>`.
- [ ] La apliqué sobre una base con la migración anterior y datos, y no perdí filas.
- [ ] La migración y la instantánea están en el mismo commit.
- [ ] Toda edición a mano tiene un comentario que dice por qué y de dónde salen los valores.

**Fuentes.**
- Microsoft Learn, [*Migrations Overview - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/) y [*Applying Migrations - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying) (las dos con `updated_at` 2026-08-11), consultadas el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Arquitectura/Organizacion-Estilo-Patrones-Codigo/60-Patrones-de-Codigo/Patrones-de-Acceso-a-Datos.md`.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.8-Migracion-Aditiva/` (`SALIDA.md`, 2026-12-09; revisión `264647b`) y `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/` (`SALIDA.md`, segunda parte; revisión `aa7a889`).

<a id="t-n2-3-2"></a>
### T-N2.3.2 Historial, script idempotente y *bundle*

Marca PPS: complementario (la etapa del producto en que se vuelve obligatorio: SIN VERIFICAR) · Escenarios: E4 · Ejemplos: EJ-N2.8 (ver [T-N2.3.1](#t-n2-3-1)); EJ-N2.5 (ver [T-N2.3.1](#t-n2-3-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A saber qué migraciones tiene una base, y a llevarle las que le faltan sin la herramienta de desarrollo: con un script SQL que se puede leer y aplicar dos veces sin daño, o con un ejecutable que las aplica solo.

**Qué se necesita.** [T-N2.3.1](#t-n2-3-1): las dos migraciones de EJ-N2.8 aplicadas en tu base.

En tu computadora, `dotnet ef database update` sabe qué aplicar porque mira el historial de la base. En la computadora de la demostración, o en la del organismo, no vas a tener el SDK ni el código, y quizá no sepas en qué migración quedó la base. Esta sección muestra el historial, el script idempotente que lo consulta antes de cada paso, y el *bundle*, y dice qué deja cada vía: el script se lee y se archiva; el *bundle* no se lee. Cuál se usa en cada ambiente es una decisión que se escribe en la plantilla del anexo.

#### 2. Definición

**¿Dónde anota la base qué cambios de esquema ya recibió?**

**Respuesta: en el historial de migraciones, la tabla `__EFMigrationsHistory`, con una fila por migración aplicada: su identificador y la versión de EF Core.**

Resuelve que la herramienta sepa qué falta: «EF Core records all applied migrations in a special history table, allowing it to know which migrations have been applied and which haven't» (*Migrations Overview*). En EJ-N2.8, después de la falla queda una fila (paso 12) y después de la corrección, dos (paso 14); `dotnet ef migrations list` marca `(Pending)` la que falta (paso 10). **Qué no es:** la versión de la base. Dice qué migraciones corrieron, con un identificador que empieza con la fecha y la hora en que se generó cada una (`20261209095239_SuperficieDelTramo`), no un número que un operador pueda leer y reportar; eso es [T-N2.3.4](#t-n2-3-4).

**¿Qué le falta a esta base, si no sé cuál fue su última migración?**

**Respuesta: lo decide el script idempotente: un script SQL con todas las migraciones, cada paso envuelto en una condición que consulta el historial, así que aplica sólo lo que falta.**

Resuelve aplicar sin saber el estado: los scripts idempotentes «internally check which migrations have already been applied (via the migrations history table), and only apply missing ones. This is useful if you don't exactly know what the last migration applied to the database was, or if you are deploying to multiple databases that may each be at a different migration» (*Applying Migrations*). Se genera con `dotnet ef migrations script --idempotent`. Sobre una base con sólo `Inicial`, aplicó lo de `SuperficieDelTramo`; una segunda vez no cambió nada (EJ-N2.8, pasos 17 y 18). **Qué no es:** `dotnet ef migrations list`, que dice qué le falta a la base (paso 10) y no lo aplica; el script lo aplica. Tampoco es la actualización directa, que aplica sin dejar nada para leer y pide el SDK y el código, ni el script común, que va de una migración a otra y sólo sirve «to databases in the correct migration state» (la misma página). Depende del motor: «SQLite doesn't currently support generating idempotent migration scripts» (la misma página); PostgreSQL sí.

**¿Qué le entrego a un despliegue automático para que aplique las migraciones sin el SDK ni el código fuente?**

**Respuesta: un *bundle* de migraciones, un ejecutable (`efbundle`) que aplica las que falten y recibe la cadena de conexión.**

Resuelve automatizar: «A bundle is a deployment artifact that can be generated in CI and executed later without the .NET SDK, the EF Core tools, or the application's source code» (*Applying Migrations*). Pide tres cosas más que la cadena. El runtime de .NET, salvo que se arme autocontenido (`--self-contained`): «Bundles can be executed without installing the .NET SDK or EF Tool (or even the .NET Runtime, when self-contained)». Un sistema operativo: «The output is an executable suitable for your target operating system». Y, si la configuración del contexto la lee, el `appsettings.json` al lado: «If context configuration reads `appsettings.json`, copy the required settings files alongside the bundle» (la misma página), lo mismo que avisó la herramienta al generarlo (paso 19). El de EJ-N2.8 se armó sin `--self-contained`, para el Linux del contenedor. En EJ-N2.8, la primera corrida creó la base y aplicó las dos migraciones, y la segunda dio `No migrations were applied` (paso 19). **Qué no es:** el script. «Unlike a SQL script, a bundle does not currently provide a way to inspect the SQL it will execute or list the migrations it contains» (la misma página); su `--help` lo confirma: recibe la migración destino y la cadena, y ninguna opción muestra el SQL (paso 19). Que corra sin el SDK no se probó: corrió dentro del contenedor del SDK (SIN VERIFICAR).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | La base de la otra computadora recibe todas las migraciones por una vía que no pide el código y, como pide el escenario, «sin pasos a mano» (marco de referencia, E4): un paso automático que aplica el *bundle* o el script ya leído. Microsoft da la forma para contenedores: «Generate the bundle during the build and run it as a one-shot deployment job after the database is healthy» (*Applying Migrations*, «Containers and deployment jobs») | C3: en el compromiso alcanza con una vía; con los Bloques, el respaldo de [U-N2.6](#u-n2-6) va antes de aplicar |
| E1, E2 | No aplica: en desarrollo alcanza con la actualización local de [T-N2.3.1](#t-n2-3-1); el historial sí se mira, con `migrations list` | — |
| E3 | No aplica: QGIS no aplica migraciones; escribe en las tablas | — |
| E5, E6, E7 | No aplica: no cambian ni despliegan el esquema | — |

En C1 no hay diferencia de vía: con B o con C se elige igual. Con C, la tarea de despliegue pide como evidencia el script archivado o el registro del *bundle* (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.8 (ver [T-N2.3.1](#t-n2-3-1)).** Aquí se usan los pasos 16 a 19. Precondición propia: una segunda base, `tramos_script`, con sólo `Inicial` y los mismos dos tramos (paso 17), y una tercera, `tramos_bundle`, que no existe.

Cómo se prepara `tramos_script` (paso 17), con `$P` como en [T-N2.3.1](#t-n2-3-1):

```bash
# en el contenedor del SDK: la base, sólo con Inicial
dotnet ef database update Inicial $P --connection "Host=localhost;Port=5432;Database=tramos_script;Username=postgres;Password=guias"
# en el host, desde la raíz del repositorio: los mismos dos tramos
docker exec -i tramos-pg psql -U postgres -d tramos_script -c "INSERT INTO \"Zonas\" VALUES (1, 'Zona Norte'); INSERT INTO \"Rutas\" (\"Codigo\", \"Nombre\", \"ZonaId\") VALUES ('RN9999', 'Ruta de ejemplo', 1); INSERT INTO \"Tramos\" (\"Id\", \"Codigo\", \"ProgresivaOrigenKm\", \"ProgresivaDestinoKm\", \"RutaCodigo\") VALUES (gen_random_uuid(), 'RN99990020', 0, 12.5, 'RN9999'), (gen_random_uuid(), 'RN99990030', 12.5, 20, 'RN9999');"
```

```bash
# en el contenedor del SDK, desde la carpeta del ejemplo:
dotnet ef migrations script --idempotent $P -o idempotente.sql
# en otra terminal, en el host, desde la raíz del repositorio:
docker exec -i tramos-pg psql -U postgres -d tramos_script -v ON_ERROR_STOP=1 \
  < Ejemplos/01-Clean/EJ-N2.8-Migracion-Aditiva/idempotente.sql   # dos veces
# otra vez en el contenedor del SDK:
dotnet ef migrations bundle $P -o efbundle --force
./efbundle --connection "Host=localhost;Port=5432;Database=tramos_bundle;Username=postgres;Password=guias"   # dos veces
```

El usuario y la clave son los del contenedor de prueba, ILUSTRATIVOS; fuera de una prueba, la cadena sale de la configuración o de una variable, nunca del repositorio. Cada paso del script va dentro de su condición (paso 16; el de la corrección de [T-N2.3.1](#t-n2-3-1) viaja igual):

```sql
DO $EF$
BEGIN
    IF NOT EXISTS(SELECT 1 FROM "__EFMigrationsHistory" WHERE "MigrationId" = '20261209095239_SuperficieDelTramo') THEN
    UPDATE "Tramos" SET "Superficie" = 1 WHERE "Codigo" = 'RN99990020';
    UPDATE "Tramos" SET "Superficie" = 2 WHERE "Codigo" = 'RN99990030';
    END IF;
END $EF$;
```

El script empieza con `CREATE TABLE IF NOT EXISTS "__EFMigrationsHistory"`, y cada migración va en su propia transacción. La segunda vez, `psql` respondió `NOTICE:  relation "__EFMigrationsHistory" already exists, skipping` y ejecutó los bloques sin cambiar nada: la base siguió con 2 migraciones y los tramos con superficie 1 y 2 (paso 18). El *bundle* avisó, al generarse, `Don't forget to copy appsettings.json alongside your bundle if you need it to apply migrations.` (paso 19). `idempotente.sql` y `efbundle` se borraron al terminar: no están en la carpeta.

**EJ-N2.5 (ver [T-N2.3.1](#t-n2-3-1)).** La misma guía de Lab-Documentos pone las dos vías frente a frente: aplicar «como paso separado del despliegue, con un script SQL idempotente generado por `dotnet ef migrations script`, es más trabajo y da control sobre el momento, sobre los permisos y sobre el orden respecto de la puesta en línea de las instancias nuevas» (`Patrones-de-Acceso-a-Datos.md:L164`, revisión `19fa5b9`). Su guía de despliegue recomienda la migración «como **paso explícito del pipeline**, antes de desplegar el código» (`Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/50-Operativa/Deployment-Guide.md:L198`, misma revisión).

#### 5. Preguntas guía

- ¿Qué dejo archivado para que otro aplique lo mismo?
  - *Pista:* el script idempotente de EJ-N2.8, pasos 16 a 18, en [T-N2.3.2, parte 4](#t-n2-3-2).
- ¿Qué pierdo si uso el *bundle* en vez del script?
  - *Pista:* el tercer concepto de [T-N2.3.2, parte 2](#t-n2-3-2) y EJ-N2.5, en la parte 4.
- Te dan una base y no sabés en qué migración quedó. ¿Qué orden te lo dice sin cambiarla, y qué script le aplicás?
  - *Pista:* los dos primeros conceptos de [T-N2.3.2, parte 2](#t-n2-3-2); la orden que lista las migraciones, en las órdenes de [T-N2.3.1, parte 4](#t-n2-3-1).
- ¿Qué cuenta de la base aplica el script, y es la misma con la que se conecta la aplicación?
  - *Pista:* la fila de la migración en la tabla vía × permiso de [T-N2.2.2, parte 4](#t-n2-2-2).
- ¿Cuándo no aplica? En tu computadora, mientras desarrollás: ahí basta `dotnet ef database update`. Y con SQLite no hay script idempotente.
  - *Pista:* la tabla de vías de [T-N2.3.2, parte 7](#t-n2-3-2), fila «Desarrollo».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «En el servidor corrí `dotnet ef database update` desde mi clon» | El script idempotente de la entrega, archivado, leído y aplicado por quien administra la base |
| Un script de `Inicial` a `SuperficieDelTramo` para una base de la que no se sabe el estado | El script `--idempotent`, que se puede aplicar a cualquier base de la cadena |
| El *bundle* en un pipeline que exige revisar el SQL | El script donde hay revisión; el *bundle* donde no la hay, y se declara |
| Leer la versión de la base en el último identificador del historial | El historial para saber qué corrió; la versión, en [T-N2.3.4](#t-n2-3-4) |

**Antipatrones.** Editar el script generado a mano en vez de la migración (la próxima generación lo pisa); aplicar el script sin `ON_ERROR_STOP` y no mirar si falló; archivar el *bundle* como si fuera documentación del cambio.

**Puntos clave.**
- El historial dice qué migraciones recibió la base, una fila por migración; no es su versión.
- El script idempotente aplica sólo lo que falta y se puede correr dos veces: es el artefacto que se lee y se archiva.
- El *bundle* aplica sin SDK ni código (y sin runtime sólo si es autocontenido), pero no deja ver el SQL antes.
- Lo que se corrige en la migración viaja en el script y en el *bundle*.

#### 7. Anexo

La vía de aplicación por ambiente no tiene archivo propio: es una tabla que va en el README del proyecto o en su ADR ([U-N1.7](#u-n1-7)<!-- etapa 6 -->). Plantilla comentada, con una fila de ejemplo ILUSTRATIVA:

| Ambiente | Vía | Quién la aplica | Qué se archiva | Cómo se revisa |
| --- | --- | --- | --- | --- |
| Desarrollo | `dotnet ef database update` | cada practicante | nada | `migrations script` antes de aplicar |
| Demostración (E4) | *a decidir: script o bundle, aplicado por un paso automático, sin pasos a mano* | *a decidir: el paso de despliegue, no una persona* | *el script o el registro del bundle* | *a decidir* |

| Columna | Pregunta que la completa |
| --- | --- |
| Ambiente | ¿Dónde vive esta base, y quién la puede romper? |
| Vía | ¿Hace falta leer el SQL antes (script) o lo aplica un paso automático (*bundle*)? |
| Quién la aplica | ¿Con qué cuenta de la base, y tiene permiso para cambiar el esquema? |
| Qué se archiva | ¿Qué queda para saber, dentro de un año, qué SQL corrió? |
| Cómo se revisa | ¿Quién lee el cambio antes, y dónde queda su aprobación? |

Qué vía corresponde a la PPS depende de la etapa del producto, que el temario deja abierta: SIN VERIFICAR.

**Lista de verificación.**
- [ ] El script se generó con `--idempotent` y se probó dos veces sobre la misma base.
- [ ] La cuenta que aplica no es la de la aplicación.
- [ ] El script o el registro del *bundle* quedó archivado con la entrega.
- [ ] Antes de aplicar en una base con datos, hay respaldo ([U-N2.6](#u-n2-6)).

**Fuentes.**
- Microsoft Learn, [*Applying Migrations - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying) y [*Migrations Overview - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/).
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `…/60-Patrones-de-Codigo/Patrones-de-Acceso-a-Datos.md` y `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/50-Operativa/Deployment-Guide.md`.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.8-Migracion-Aditiva/SALIDA.md`, pasos 16 a 19 (2026-12-09; revisión `264647b`).

<a id="t-n2-3-3"></a>
### T-N2.3.3 Lo que no se hace

Marca PPS: esencial · complementario (la compuerta de cambios pendientes) · Escenarios: E1, E4 · Ejemplos: EJ-N2.13 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`); EJ-N2.4 (E, contraste); EJ-N2.8 (ver [T-N2.3.1](#t-n2-3-1)); EJ-N2.5 (ver [T-N2.3.1](#t-n2-3-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer tres errores con las migraciones: crear la base desde el modelo y después querer migrarla, dejar que la aplicación se migre sola al arrancar, y cambiar el modelo sin generar la migración; y la compuerta que avisa este último.

**Qué se necesita.** [T-N2.3.1](#t-n2-3-1) y [T-N2.3.2](#t-n2-3-2).

EF Core ofrece un atajo: `EnsureCreated` arma todas las tablas desde el modelo, de una vez. Muchos ejemplos lo usan, y está bien donde la base se tira y se vuelve a crear. En un proyecto que versiona el esquema es una trampa: la base queda sin historial y la primera migración choca con las tablas que ya están. Esta sección lo muestra con la falla capturada, dice por qué no se migra al arrancar la aplicación y muestra el comando que avisa, en rojo, que el modelo cambió sin migración.

#### 2. Definición

**¿Por qué una base creada desde el modelo ya no se puede migrar?**

**Respuesta: porque crear desde el modelo (`EnsureCreated`) arma las tablas sin el historial; para EF Core ninguna migración corrió, y la primera intenta crear lo que ya está.**

Lo advierte Microsoft: «Don't call `EnsureCreatedAsync()` before `MigrateAsync()`. `EnsureCreatedAsync()` bypasses Migrations to create the schema, which causes `MigrateAsync()` to fail» (*Applying Migrations*). En EJ-N2.13, `EnsureCreatedAsync` creó `Zonas`, `Rutas` y `Tramos` y ningún historial; EF Core vio `Inicial` pendiente, y `MigrateAsync` intentó `CREATE TABLE "Zonas"`: **42P07**, `relation "Zonas" already exists` (paso 2). Lo mismo con `dotnet ef database update` (paso 4). La migración no se anotó, así que cada intento falla igual. El mismo 42P07 aparece cuando las tablas las creó otra persona, antes de EF Core; cómo se pasa esa base a migraciones sin recrearla está en [T-N2.8.5](#t-n2-8-5). **Qué no es:** la migración inicial. `Inicial` crea las mismas tablas, pero anota su fila en el historial; desde ahí, la base se puede seguir migrando. Spring Boot da la misma recomendación para `spring.jpa.hibernate.ddl-auto` frente a Flyway o Liquibase: «It is recommended to use a single mechanism for schema generation» ([Spring Boot 4.2.0, *Database Initialization*](https://docs.spring.io/spring-boot/how-to/data-initialization.html)).

**¿Por qué no dejo que la aplicación se aplique sus migraciones cada vez que arranca?**

**Respuesta: porque así el cambio de esquema corre sin que nadie lea el SQL, con la cuenta de la aplicación y en el momento en que arranca cada instancia; en esta guía las migraciones se aplican como un paso aparte (criterio de esta guía).**

Microsoft lo admite con condiciones: es posible, y desde EF Core 9 un bloqueo protege la ejecución, pero «A separate migration deployment step is still preferred when review, least-privilege credentials, coordinated rollout, or high availability is important», y en ese camino «The SQL commands are applied directly by the program, without giving the developer a chance to inspect or modify them» (*Applying Migrations*, «Apply migrations at runtime»). La guía de Lab-Documentos (EJ-N2.5) lo matiza: la aplicación necesita permisos para modificar el esquema, y «Para un despliegue de instancia única es una elección correcta y esta guía no la desaconseja» (`Patrones-de-Acceso-a-Datos.md:L166`, revisión `19fa5b9`). Su otro aviso, que con más de una instancia «compiten por aplicar la misma migración» (la misma línea), Microsoft lo limita a las versiones viejas: «For versions of EF prior to 9, if multiple instances of your application are running, both applications could attempt to apply the migration concurrently and fail». Con EF Core 10 el bloqueo evita esa carrera (el *bundle* de EJ-N2.8 lo anunció: `Acquiring an exclusive lock for migration application.`, paso 19); quedan los permisos y la lectura del SQL. Para contenedores, la misma página es directa: «don't make every application replica run migrations from its entrypoint» («Containers and deployment jobs»). La guía elige el paso aparte porque la demostración pide leer lo que se aplica ([T-N2.3.2](#t-n2-3-2)). **Qué no es:** migrar en una prueba. Las pruebas con base de la cadena llaman a `MigrateAsync` sobre su propia base de pruebas, que borran al empezar; eso no es arrancar la aplicación.

**¿Qué me avisa que cambié el modelo y no generé la migración?**

**Respuesta: la compuerta de cambios pendientes, `dotnet ef migrations has-pending-model-changes`, que sale con 1 si el modelo difiere de la instantánea y con 0 si no.**

Resuelve el olvido que no se ve al compilar: en EJ-N2.8 salió con 1 y `Changes have been made to the model since the last migration. Add a new migration.` antes de generar la migración (paso 4), y con 0 y `No changes have been made to the model since the last migration.` después (pasos 6 y 15). La misma comprobación, como prueba, es `El_modelo_no_tiene_cambios_sin_migrar`, que llama a `HasPendingModelChanges()` (paso 20). Microsoft la pide antes de desplegar: desde EF Core 9, `Migrate()` lanza una excepción cuando el modelo tiene cambios sin migrar, y «To detect this condition before deployment, use the `dotnet ef migrations has-pending-model-changes` command in your CI/CD pipeline» (*Applying Migrations*). **Qué no es:** mirar la base. Compara el modelo con la instantánea, no con la base; qué le falta a la base lo dice `migrations list` ([T-N2.3.2](#t-n2-3-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La base del tramo nace por migraciones, nunca por `EnsureCreated`; la compuerta avisa si la superficie entró al modelo sin migración | C4: el cambio de EJ-N2.8 es el que la compuerta detecta |
| E4 | En la otra computadora, la base se crea migrando, por un paso aparte; nunca la crea la aplicación al arrancar | C3: igual en el compromiso y en los Bloques |
| E3 | No aplica directamente: QGIS no crea tablas; trabaja sobre las que dejaron las migraciones | — |
| E2, E5, E6, E7 | No aplica: no deciden cómo nace la base | — |

En C1, con B, la compuerta se corre a mano antes de cada pedido de revisión; con C, la tarea la pide «sin cambios pendientes» como verificación (criterio de esta guía, tomado de la metodología del temario).

#### 4. Ejemplos concretos

**EJ-N2.13 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`).**
- **Demuestra** el contraejemplo: una base creada desde el modelo con `EnsureCreatedAsync` tiene las tablas y no el historial; `MigrateAsync` y `dotnet ef database update` responden **42P07**. Al revés, con la base migrada, `EnsureCreatedAsync` devuelve `False` y no crea nada.
- **Precondiciones.** Las de EJ-N2.7, segunda parte ([T-N2.3.1](#t-n2-3-1)); la variable `ConnectionStrings__TramosPruebas`, porque las dos pruebas son de la categoría `Base` y **borran la base que nombra**.
- **De dónde viene.** Es una copia de EJ-N2.7 completo, con la misma migración `Inicial`, más una clase de pruebas: `tests/EJ-N2.13.Tramos.Infrastructure.Tests/ConBase/EnsureCreatedYMigrarTests.cs`.
- **Resultado esperado.** Las dos pruebas en verde (la falla es lo que comprueban); `dotnet ef database update` sobre la base que deja la primera sale con 1; con base, 69 pruebas en verde (36, 8, 23 y 2).
- **Dónde.** `Ejemplos/01-Clean/EJ-N2.13-EnsureCreated-Y-Migrar/` del repositorio de guías (`README.md` y `SALIDA.md`); revisión `264647b`. Corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7`, el mismo digest.

El error, en las dos líneas que lo producen (de la prueba; cada `db` es un contexto nuevo):

```csharp
await db.Database.EnsureCreatedAsync();   // crea Zonas, Rutas y Tramos; ningún historial
await db.Database.MigrateAsync();         // ve Inicial pendiente e intenta crear Zonas otra vez
```

Lo que salió (paso 2):

```text
2. Lo que quedó en la base, y lo que EF Core cree que le falta:
Tablas: Rutas, Tramos, Zonas
Migraciones aplicadas: 0; pendientes: 20261209052518_Inicial

3. MigrateAsync sobre esa base:
…
Npgsql.PostgresException: 42P07: relation "Zonas" already exists
La base respondió SqlState 42P07: relation "Zonas" already exists

4. Después de la falla:
Tablas: Rutas, Tramos, Zonas, __EFMigrationsHistory
Migraciones aplicadas: 0
```

Donde va «…» se cortaron las líneas `SQL (falló)>` con lo que EF Core mandó: la lectura del historial y el `CREATE TABLE "Zonas"` que la base rechazó (están completas en `SALIDA.md`, paso 2). El intento dejó creada la tabla del historial, vacía. Sobre esa base, `dotnet ef migrations list` dice `20261209052518_Inicial (Pending)` y `dotnet ef database update` termina con `42P07: relation "Zonas" already exists` y rc 1 (pasos 3 y 4). Al revés, con la base migrada, `EnsureCreatedAsync` sólo pregunta si hay tablas y devuelve `False`, sin ningún `CREATE` (paso 2): no rompe nada, y tampoco avisa si el modelo cambió. Cómo se sale de una base así (borrarla y migrar, o anotar la migración a mano en el historial) no se corrió.

**EJ-N2.4 (E, contraste).** Cuándo vale no migrar. En el laboratorio público Lab-E2E.WebBlazor, el inicializador de la base dice: «Se usa `EnsureCreated` y no migraciones a propósito: el laboratorio no versiona el esquema, y así el binario publicado arranca en cualquier máquina sin pasos previos.» Dónde: `src/MovilidadUrbana.Web/Infrastructure/Persistence/DatabaseInitializer.cs:L10-L11`, revisión `59399ba` (el archivo cambió por última vez en el commit `946d023`). Usa SQLite, que se crea de nuevo en cada máquina; el caso guarda lo relevado en PostgreSQL y lo tiene que conservar, así que la razón del laboratorio no se cumple. El `Program.cs` del laboratorio de la guía de arquitectura que se leyó en [U-N1.10](#u-n1-10) (EJ-N1.3, `app.Services.EnsureDatabaseCreated();`) es este mismo caso, y ese laboratorio lo avisa en el código: «Crea la base si no existe. En un proyecto real se usan migraciones.» (Lab-Documentos, `…/MyProject.Infrastructure/DependencyInjection.cs:L18`, revisión `19fa5b9`).

**EJ-N2.8 (ver [T-N2.3.1](#t-n2-3-1)).** La compuerta en rojo y en verde, pasos 4, 6 y 15, con las salidas citadas arriba.

#### 5. Preguntas guía

- ¿Por qué el laboratorio usa `EnsureCreated` y el proyecto no?
  - *Pista:* EJ-N2.4, en [T-N2.3.3, parte 4](#t-n2-3-3), y el primer concepto de la parte 2.
- Encontrás `Database.EnsureCreated()` en el `Program.cs` de un proyecto que tiene carpeta `Migrations/`. ¿Qué le pasa a la próxima persona que corre `dotnet ef database update` sobre esa base?
  - *Pista:* el primer concepto de [T-N2.3.3, parte 2](#t-n2-3-3) y EJ-N2.13, en la parte 4.
- ¿Qué avisa que cambié el modelo y no generé la migración, antes de que lo descubra la primera consulta?
  - *Pista:* el tercer concepto de [T-N2.3.3, parte 2](#t-n2-3-3).
- El equipo despliega dos instancias de la API. ¿Qué cuenta de la base necesitaría cada una para migrarse al arrancar, y quién leyó ese SQL?
  - *Pista:* el segundo concepto de [T-N2.3.3, parte 2](#t-n2-3-3) y la fila de la migración en la tabla vía × permiso de [T-N2.2.2, parte 4](#t-n2-2-2).
- ¿Cuándo no aplica? Cuando la base se recrea siempre y no guarda nada que haya que conservar: un laboratorio, una prueba con su propia base desechable.
  - *Pista:* EJ-N2.4 y EJ-N2.13, en [T-N2.3.3, parte 4](#t-n2-3-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `EnsureCreated` en el arranque «para que levante en cualquier máquina» | La base nace con `database update`, el script o el *bundle* ([T-N2.3.2](#t-n2-3-2)) |
| `EnsureCreated` en desarrollo y migraciones en la demostración | Un solo mecanismo para el esquema en todos los ambientes |
| `MigrateAsync()` en `Program.cs`, con la cuenta de la aplicación | Un paso aparte, con la cuenta de despliegue, sobre el SQL leído |
| La compuerta sólo «cuando me acuerdo» | La compuerta antes de cada pedido de revisión, o la prueba `HasPendingModelChanges()` en la suite |

**Antipatrones.** Resolver el 42P07 borrando tablas en la base de otro; apagar el aviso de cambios pendientes para que `Migrate()` no falle; editar una migración que ya recibió alguna base (las bases que la aplicaron quedan distintas de las que la apliquen después: se corrige con otra migración); borrar una columna en la misma entrega que deja de usarla (criterio de esta guía: el paso que borra va en su propia migración y en una entrega posterior, porque mientras dura el despliegue, o si se vuelve a la versión anterior del código, sigue corriendo un programa que la lee y se encuentra sin ella; además, el borrado se lleva los datos y el `Down` no los devuelve, [T-N2.3.4](#t-n2-3-4)).

**Puntos clave.**
- Un solo mecanismo crea el esquema: las migraciones.
- `EnsureCreated` antes de migrar da 42P07 y deja una base sin historial.
- Las migraciones se aplican en un paso aparte, no al arrancar la aplicación (criterio de esta guía).
- `has-pending-model-changes` compara el modelo con la instantánea: 1 es «falta una migración».

#### 7. Anexo

Lo que no se hace no tiene plantilla; se comenta como la lista que se revisa en cada pedido de revisión que toca la persistencia:

| Qué se busca | Pregunta que lo encuentra | Si aparece |
| --- | --- | --- |
| `EnsureCreated` | ¿Alguna línea fuera de las pruebas crea el esquema desde el modelo? | Sale; la base nace migrando |
| `Migrate`/`MigrateAsync` en el arranque | ¿La aplicación cambia el esquema al arrancar? | Sale; el paso va aparte ([T-N2.3.2](#t-n2-3-2)) |
| Cambios del modelo sin migración | ¿`has-pending-model-changes` da 0? | Se genera la migración que falta |
| Una migración ya aplicada, editada | ¿El `diff` toca una migración que ya recibió alguna base? | Se revierte la edición y va una migración nueva |

**Lista de verificación.**
- [ ] Ninguna línea fuera de las pruebas llama a `EnsureCreated`.
- [ ] La aplicación no migra al arrancar.
- [ ] `dotnet ef migrations has-pending-model-changes` da 0 en el pedido de revisión.
- [ ] Ninguna migración ya aplicada cambió.

**Fuentes.**
- Microsoft Learn, [*Applying Migrations - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying).
- Spring Boot 4.2.0, [*Database Initialization*](https://docs.spring.io/spring-boot/how-to/data-initialization.html), consultada el 2026-12-09.
- Lab-E2E.WebBlazor (repositorio público), revisión `59399ba`: `src/MovilidadUrbana.Web/Infrastructure/Persistence/DatabaseInitializer.cs`.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `…/60-Patrones-de-Codigo/Patrones-de-Acceso-a-Datos.md` y `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs`.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.13-EnsureCreated-Y-Migrar/` y `Ejemplos/01-Clean/EJ-N2.8-Migracion-Aditiva/` (`SALIDA.md`, 2026-12-09; revisión `264647b`).

<a id="t-n2-3-4"></a>
### T-N2.3.4 La base que dice su versión

Marca PPS: opcional · Escenarios: E4 · Ejemplos: ninguno

#### 1. Resumen ejecutivo

**Qué se aprende.** A darle a la base un número de versión que el programa compara al arrancar, y a marcar en cada migración si se puede volver atrás sin perder datos.

**Qué se necesita.** [T-N2.3.1](#t-n2-3-1) a [T-N2.3.3](#t-n2-3-3).

El historial de [T-N2.3.2](#t-n2-3-2) dice qué migraciones corrieron, pero nadie lo lee a ojo, y el programa, si no se migra al arrancar ([T-N2.3.3](#t-n2-3-3)), no comprueba nada: puede arrancar contra una base atrasada y fallar recién cuando la usa. El caso extremo está corrido: contra una base sin migrar, el primer `INSERT` de EJ-N2.7 respondió **42P01**, `relation "Zonas" does not exist` (paso 17). Esta sección, opcional, agrega dos piezas que las páginas de EF Core citadas en esta unidad no mencionan: un número de esquema que la base expone y el programa exige, y la clase de reversión de cada migración. No tiene ejemplo corrido: lo que muestra va ILUSTRATIVO.

#### 2. Definición

**¿Cómo sabe el programa, al arrancar, que la base está en la versión que espera?**

**Respuesta: porque la base expone un número de esquema, en una tabla de una sola fila que escribe la última migración de cada entrega, y el programa lo compara con una constante propia y no arranca si no coinciden (criterio de esta guía).**

Resuelve el síntoma tardío: con la base atrasada, el error aparece cuando el programa toca lo que falta, lejos de su causa (en EJ-N2.7, paso 17, la tabla entera: 42P01 al primer `INSERT`; con una columna que falta no se corrió); con la comprobación, aparece al arrancar y dice las dos versiones. **Qué no es:** el historial de migraciones, que guarda identificadores con fecha y hora y no un número que un operador pueda reportar ([T-N2.3.2](#t-n2-3-2)); tampoco migrar al arrancar, que no comprueba: cambia la base en silencio ([T-N2.3.3](#t-n2-3-3)). Que EF Core 10 no traiga esta pieza se apoya en lo que describen las páginas de Microsoft citadas en esta unidad, que no la mencionan; una búsqueda más amplia no se hizo: SIN VERIFICAR.

**¿Qué dice una migración que no se puede volver atrás sin perder datos?**

**Respuesta: lo dice su clase de reversión, declarada por quien la escribe en la cabecera: sin pérdida, con pérdida o irreversible (criterio de esta guía).**

Resuelve saber, antes de una vuelta atrás, qué se recupera. El `Down` que genera EF Core es código, y deshacer no devuelve los datos: «A rollback executes the `Down` operations of every migration newer than the target and may result in data loss» (*Applying Migrations*). El `Down` de `SuperficieDelTramo` borra la restricción y la columna (EJ-N2.8, paso 7): volver a `Inicial` perdería la superficie de cada tramo. Esa reversión no se corrió: SIN VERIFICAR. **Qué no es:** el método `Down`. `Down` dice cómo deshacer la estructura; la clase dice qué se pierde al hacerlo, algo que EF Core no expresa. En otros ecosistemas, donde las migraciones se escriben en SQL a mano, la clase se declara como un comentario de la cabecera (ver el anexo).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | En la otra computadora, el sistema se niega a arrancar si la base no recibió todas las migraciones de la entrega, y lo dice con las dos versiones | C3: en el compromiso es opcional; si la etapa del producto lo vuelve obligatorio no está decidido (SIN VERIFICAR) |
| E1, E2, E3 | No aplica: dar de alta un tramo o un bacheo, o editar en QGIS, no cambia la versión del esquema | — |
| E5, E6, E7 | No aplica | — |

En C1 no hay diferencia: con B o con C, el número lo escribe la última migración de la entrega y la tarea lo pide como evidencia.

#### 4. Ejemplos concretos

Ejemplos: ninguno. El temario no asigna ejemplo a este tema opcional, y ningún ejemplo de la cadena tiene número de esquema. El boceto que sigue es ILUSTRATIVO: no se compiló ni se corrió, y no hay salida que mostrar. Muestra las dos piezas en el caso:

```csharp
// En una migración nueva, VersionDeEsquema, la última de la entrega (ILUSTRATIVO, no corrido).
// "Migracion" guarda el identificador de esta misma migración, el que le dio la herramienta al
// generarla; el que va abajo es ILUSTRATIVO.
migrationBuilder.Sql("""
    CREATE TABLE IF NOT EXISTS "VersionDeEsquema" (
        "Id" integer PRIMARY KEY CHECK ("Id" = 1),   -- una sola fila, la garantiza la base
        "Version" integer NOT NULL,
        "Migracion" varchar(150) NOT NULL);
    INSERT INTO "VersionDeEsquema" VALUES (1, 2, '20261210090000_VersionDeEsquema')
    ON CONFLICT ("Id") DO UPDATE SET "Version" = EXCLUDED."Version", "Migracion" = EXCLUDED."Migracion";
    """);

// Al arrancar, antes de servir (ILUSTRATIVO, no corrido):
const int VersionRequerida = 2;
// leer "Version" de "VersionDeEsquema"; si no es VersionRequerida, terminar con un mensaje
// que diga las dos versiones y qué hay que aplicar.
```

#### 5. Preguntas guía

- ¿Qué dice una migración que no se puede volver? ¿Dónde lo escribís para que lo lea quien la aplica?
  - *Pista:* el segundo concepto de [T-N2.3.4, parte 2](#t-n2-3-4) y el boceto de la parte 4.
- ¿Qué recupera la reversión y qué no? Con `SuperficieDelTramo`, ¿qué tendrías que tener guardado antes de volver a `Inicial`?
  - *Pista:* la cita de *Applying Migrations* del segundo concepto de [T-N2.3.4, parte 2](#t-n2-3-4).
- ¿Quién escribe el número de esquema: la migración o la aplicación? ¿Qué pasa si una entrega trae dos migraciones?
  - *Pista:* el primer concepto de [T-N2.3.4, parte 2](#t-n2-3-4) y el boceto de la parte 4.
- ¿Cuándo no aplica? Mientras la base se recrea en cada prueba o demostración y no se aplica sobre una base vieja; y en el compromiso, donde el tema es opcional.
  - *Pista:* el boceto de [T-N2.3.4, parte 4](#t-n2-3-4) y la marca del tema, en su cabecera.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La versión de la base leída en el último identificador del historial | Un número entero en una tabla de una fila, que escribe la última migración |
| El programa arranca y falla en la primera consulta | El programa no arranca, y el mensaje dice la versión de la base, la que espera y qué aplicar |
| «Si sale mal, `database update Inicial`» | La clase de reversión en la cabecera, y el respaldo antes de una migración con pérdida |

**Antipatrones.** Escribir el número desde la aplicación en vez de desde la migración (quedan separados el cambio y su número); tratar el `Down` generado como red de seguridad para los datos.

**Puntos clave.**
- El historial dice qué corrió; el número de esquema dice en qué versión está la base, y lo puede reportar una persona.
- El programa compara ese número al arrancar y se niega a seguir si no coincide.
- La clase de reversión dice qué se pierde al volver; el `Down` no lo dice.
- Las dos piezas se agregan a mano (criterio de esta guía); que EF Core no traiga ninguna sale de las páginas de Microsoft citadas, que no las mencionan (SIN VERIFICAR, como en la definición).

#### 7. Anexo

La cabecera de una migración con su clase de reversión. Los campos son los mismos en las dos formas; cambia el comentario. En una migración escrita en SQL a mano, como las de otros ecosistemas, va con `--` (plantilla ILUSTRATIVA):

```sql
-- <Qué cambia> (<fila del diccionario o historia que lo pide>)
-- Por qué existe: <el motivo, en una frase>
-- Reversion: <sin-perdida | con-perdida | irreversible>
-- Respaldo previo: <sí, cuál | no hace falta>
```

En EF Core, la migración es una clase de C#, y la cabecera va con `//` arriba de `Up` (ILUSTRATIVA):

```csharp
        // <Qué cambia> (<fila del diccionario o historia que lo pide>)
        // Por qué existe: <el motivo, en una frase>
        // Reversion: <sin-perdida | con-perdida | irreversible>
        // Respaldo previo: <sí, cuál | no hace falta>
        protected override void Up(MigrationBuilder migrationBuilder)
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Qué cambia | ¿Qué tabla o columna entra, cambia o sale, y qué fila del diccionario lo pide? |
| Por qué existe | ¿Qué historia o qué regla deja de cumplirse sin este cambio? |
| Reversion | Si se vuelve atrás, ¿se pierde algún dato? ¿Se puede volver? |
| Respaldo previo | ¿Qué hay que guardar antes, si la clase no es «sin-perdida»? |

**Lista de verificación.**
- [ ] Toda migración de la entrega declara su clase de reversión.
- [ ] Las «con-perdida» e «irreversible» piden respaldo antes de aplicarse.
- [ ] La última migración de la entrega escribe el número de esquema.
- [ ] El programa compara el número al arrancar, y la constante cambió en el mismo commit.

**Fuentes.**
- Microsoft Learn, [*Applying Migrations - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying).
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.8-Migracion-Aditiva/SALIDA.md`, paso 7 (2026-12-09; revisión `264647b`), y `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, paso 17 (revisión `aa7a889`).
