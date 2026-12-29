<a id="t-n2-8-4"></a>
### T-N2.8.4 Tres estrategias para el esquema

Marca PPS: esencial (sin saber quién manda no se decide entre migrar y regenerar) · Escenarios: E1, E3, E4, E7 · Ejemplos: EJ-N2.19 (AC: construido y corrido el 2026-12-16, con `SALIDA.md`), pasos 1 a 3 y 7; EJ-N2.8 (ver [T-N2.3.1](#t-n2-3-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir quién manda en el esquema, la clase o la base, y a seguir el otro lado cuando cambia: con una migración si manda la clase, y con el *scaffold* regenerado o con la propiedad a mano si manda la base. Y a reconocer la tercera estrategia: la base se lee una vez y desde ahí manda la clase.

**Qué se necesita.** [T-N2.3.1](#t-n2-3-1) (la migración y su instantánea) y [T-N2.8.1](#t-n2-8-1) (la herramienta `dotnet ef`, con su versión fija). [T-N2.8.2](#t-n2-8-2) ayuda y no es requisito: allí está el detalle de qué pierde el *scaffold* al leer la base del caso; aquí la orden se enseña entera. Un término de apoyo, que también define [T-N2.8.2](#t-n2-8-2): una **clase parcial** (`partial class`) es una clase de C# escrita en más de un archivo; el compilador junta las partes.

En [U-N2.3](#u-n2-3) el esquema nació de la clase: cambiaste `Tramo`, generaste la migración y la aplicaste. No es la única manera de trabajar con una base. A veces la base es de otro (un organismo que la administra, un sistema anterior escrito con procedimientos almacenados) y la aplicación la sigue. Otras veces se hereda una base con datos y el equipo pasa a ser su dueño. EF Core tiene una herramienta para cada caso; lo que no tiene es una respuesta sola. Este tema pone las tres estrategias sobre la misma base, la de EJ-N2.19, y deja una tabla para decidir. En el caso de estudio la decisión ya está tomada: manda la clase.

#### 2. Definición

**¿Quién manda en el esquema, la clase o la base?**

**Respuesta: uno de los dos, y hay que decidirlo antes de escribir la primera línea: si manda la clase (el modelo de EF Core), el esquema lo cambian las migraciones; si manda la base, el código se escribe leyéndola con el *scaffold*.**

Resuelve elegir entre dos herramientas que parecen hacer lo mismo. Microsoft lo plantea así: «EF Core provides two primary ways of keeping your EF Core model and database schema in sync. To choose between the two, decide whether your EF Core model or the database schema is the source of truth» ([Microsoft Learn, *Managing Database Schemas*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/)). La **fuente de verdad** es el lado que no se corrige mirando al otro: «If you want your EF Core model to be the source of truth, use Migrations» y «Use Reverse Engineering if you want your database schema to be the source of truth» (misma página). En esta guía se llaman **la clase primero** y **la base primero**.

**Qué no es:** una tercera herramienta para crear tablas. La misma página aparta las de crear y borrar la base desde el modelo: «they are primarily for testing, prototyping, and other scenarios where dropping the database is acceptable». Es `EnsureCreated`, que en un proyecto que versiona el esquema no se usa ([T-N2.3.3](#t-n2-3-3)). Tampoco es una decisión por tabla: dos estrategias sobre las mismas tablas dejan dos fuentes de verdad, y cada lado pisa lo que el otro escribió (abajo, «¿Y si uso las dos?»).

| | La clase primero | La base primero | El camino mixto |
| --- | --- | --- | --- |
| Fuente de verdad | El modelo de EF Core | El esquema de la base | La base, hasta la línea base; después, el modelo |
| Orden | Clase → `migrations add` → leer → `database update` ([U-N2.3](#u-n2-3)) | Cambia la base → `dbcontext scaffold --force` y compilar, o la propiedad a mano | *Scaffold* una vez, dentro del proyecto → primera migración → anotada en la base existente → la clase primero ([T-N2.8.5](#t-n2-8-5)) |
| Qué se pierde | Nada del modelo; lo que EF Core no genera va a mano en la migración | Regenerando: lo que la base no guarda (el objeto de valor, el enum, las reglas: [T-N2.8.2](#t-n2-8-2)) y lo editado en lo generado. A mano: nada avisa del cambio | Lo que el *scaffold* no leyó: falta en la primera migración y una base nueva sale distinta (EJ-N2.19, paso 8) |
| Cuándo conviene | El equipo es dueño del esquema | El esquema es de otro y la aplicación lo sigue | Se hereda una base con datos y el equipo pasa a ser su dueño |
| En el caso | **Sí**: E1 y E4 | Para leer y comparar ([T-N2.8.2](#t-n2-8-2)) | E7, si el organismo entrega una base existente |

**¿Cómo se escribe la orden del *scaffold* para que lo generado se pueda volver a generar sin perder nada?**

**Respuesta: con cuatro piezas: la cadena de conexión fuera del código, `--no-onconfiguring`, `--force` cuando se regenera a sabiendas y lo propio en otra parte de la clase parcial.**

El *scaffold* (ingeniería inversa) «is the process of scaffolding entity type classes and a DbContext class based on a database schema» ([Microsoft Learn, *Reverse Engineering*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/scaffolding/)). En la base primero se escribe **dentro** del proyecto, porque ese código es el modelo; en [T-N2.8.2](#t-n2-8-2) se escribía fuera porque sólo se comparaba. La orden de EJ-N2.19 (paso 2, `SALIDA.md:L191`; las barras invertidas son de esta guía, para leerla):

```bash
dotnet ef dbcontext scaffold "$ConnectionStrings__Tramos" Npgsql.EntityFrameworkCore.PostgreSQL \
  --project src/EJ-N2.19.LineaBase --output-dir Datos/Entidades --context-dir Datos --context TramosContext \
  --namespace LineaBase.Datos --context-namespace LineaBase.Datos --no-onconfiguring
```

Los dos argumentos obligatorios son la cadena y el proveedor: «the connection string to the database, and the EF Core database provider to use» (*Reverse Engineering*). Las cuatro piezas:

1. **La cadena, fuera del código.** La expande el *shell* desde la variable de entorno `ConnectionStrings__Tramos`: la clave no queda escrita en la orden ni en el historial del repositorio. [T-N2.8.2](#t-n2-8-2) usa la forma `"Name=ConnectionStrings:Tramos"`, que lee la configuración de un proyecto con *host*; el proyecto de EJ-N2.19 es de consola, sin *host*, y esa forma no se probó allí: SIN VERIFICAR para consola (`SALIDA.md:L30`).
2. **`--no-onconfiguring`.** Por omisión, «the scaffolder will include the connection string in the scaffolded code, but with a warning», y la opción sirve «to suppress creation of the OnConfiguring method containing the connection string» (*Reverse Engineering*, «Connection strings in the scaffolded code»). Con ella, `grep -c "Password"` sobre `TramosContext.cs` da 0, y `grep -c "#warning"` también (`SALIDA.md:L203`-`L208`). La cadena la pone quien crea el contexto: el programa, y para `dotnet ef`, una fábrica de diseño (`FabricaDeDiseno.cs`, que la lee de la misma variable).
3. **`--force`.** Por omisión, la herramienta no pisa archivos: «The following file(s) already exist… Use the Force flag to overwrite these files», con código de salida 1 (`SALIDA.md:L394`-`L395`). Con `--force` los reescribe enteros.
4. **La clase parcial.** Lo propio va en otro archivo: «Both the DbContext class and the entity classes are generated as partial. This allows introducing additional members and code in a separate file which will not be overridden when scaffolding is run» (*Reverse Engineering*). Para la configuración, el contexto generado llama a `OnModelCreatingPartial(modelBuilder)` al final de `OnModelCreating` y declara ese método parcial (`SALIDA.md:L295`-`L298`): se implementa en otra parte del contexto.

**¿Qué hago cuando cambia la base, si manda la base?**

**Respuesta: una de dos maneras oficiales: regenerar con `--force` todo lo generado, o agregar a mano la propiedad que falta.**

Resuelve que el código siga a la base sin que nadie lo reescriba entero. **Regenerar:** «An alternate approach to scaffolding once is to re-scaffold every time the database changes. This will overwrite any previously scaffolded code, meaning any changes made to entity types or EF configuration in that code will be lost»; por eso, «it is best not to modify it directly, but instead rely on partial classes and methods» (*Reverse Engineering*, «Repeated scaffolding»). **A mano:** «Manually update the entity types and EF configuration when the database changes. For example, if a new column is added to a table, then add a property for the column to the mapped entity type»; su costo es necesitar «a process to make sure that database changes are recorded or detected in some way so that the developer(s) responsible for the code can react» (misma página, «Scaffold once only»). La página nombra además las plantillas T4 para cambiar lo que se genera; esta guía no las usa.

**Qué no es:** una migración. En la base primero nadie corre `migrations add`: la base ya cambió, y lo que se cambia es el código. Si después alguien generara una migración desde ese código, intentaría crear lo que ya existe (el 42P07 de [T-N2.8.5](#t-n2-8-5)).

**¿Y la tercera?**

**Respuesta: depende de a quién se le pregunte. En EF6 había otra, Model First, que EF Core no tiene; en EF Core, la que sirve es el camino mixto: leer la base una vez y pasar a migraciones.**

**Model First** es el antecedente. EF6 ofrecía un diseñador gráfico: «Use Model First to define your model using boxes and lines and then generate a database»; el modelo se guardaba «as XML in a file with the EDMX extension», y con Code First y Database First, para una base nueva o una existente, sumaba «4 different workflows» ([Microsoft Learn, *Entity Framework 6 - Modeling*](https://learn.microsoft.com/en-us/ef/ef6/modeling/)). EF Core no lo trae ni lo planea: «Graphical model editor | Yes | No support planned» y «Model format: EDMX (XML) | Yes | No support planned» ([Microsoft Learn, *Compare EF Core & EF6*](https://learn.microsoft.com/en-us/ef/efcore-and-ef6/)). Si en un equipo alguien habla de «la tercera», conviene preguntar si se refiere a ésta.

**El camino mixto** es el que EF Core sí permite. El nombre es de esta guía: Microsoft no se lo pone. Es una de las dos salidas que la página del *scaffold* da después de leer la base una vez: «Switch to using EF Core database migrations, and use the entity types and EF model configuration as the source of truth, using migrations to drive the schema»; desde ahí, «the scaffolded code provides a starting point for code-based mapping going forward» (*Reverse Engineering*, «Scaffold once only»). Su antecedente con nombre es el Code First de EF6 sobre una base existente: «Use Code First to create a code based model that maps to an existing database» (*Entity Framework 6 - Modeling*). El paso que lo hace posible, la **línea base**, es de [T-N2.8.5](#t-n2-8-5).

**¿Y si uso las dos a la vez?**

**Respuesta: cada lado pisa al otro: regenerar pisa lo que la migración espera del modelo, y una migración pisa lo que la base cambió por su cuenta.**

No hay una cita que lo diga en una línea; se deduce de las dos de arriba. Regenerar con `--force` «will overwrite any previously scaffolded code», incluido lo que una migración había llevado al modelo; y las migraciones son «a way to incrementally update the database schema to keep it in sync with the application's data model» ([Microsoft Learn, *Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/)): parten del modelo, y no saben de la columna que otro agregó en la base. Cambiar de estrategia sí se puede, una vez y a sabiendas: es el camino mixto.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La clase primero: la superficie llega al tramo como una migración (EJ-N2.8, [T-N2.3.1](#t-n2-3-1)). Es la estrategia del caso | C4: la superficie es el dato del contexto C4 |
| E2 · No aplica | El alta del bacheo no cambia el esquema | — |
| E3 | QGIS también escribe en la base. Si un técnico agrega una columna desde ahí, la base cambió sin migración: el tema dice quién manda (la clase) y qué se hace (una migración propia, o una pregunta al equipo), y el *scaffold* sólo lee y compara ([T-N2.8.2](#t-n2-8-2)) | C3: Bloques 1 y 2 |
| E4 | En otra computadora la base se levanta desde cero con las migraciones: sólo es posible si manda la clase | C3: cierre del compromiso |
| E5, E6 · No aplica | Son de las extensiones opcionales, sin esquema propio que decidir | — |
| E7 | Si el organismo entrega una base existente, la primera decisión es quién manda: seguirla (la base primero) o adoptarla (el camino mixto, [T-N2.8.5](#t-n2-8-5)) | C5: con datos parciales la decisión es la misma; las filas no cambian la estrategia |

En C1, con el método tradicional (B) o con SDD (C), las estrategias son las mismas. Con C, la especificación nombra la fuente de verdad como restricción, y una tarea que cambie el esquema por el otro lado no se acepta (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.19, pasos 1 a 3 y 7.** Una base que se hereda, la de quien viene de procedimientos almacenados, pasa por las tres estrategias. Dónde: `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` del repositorio de guías (`README.md` y `SALIDA.md`; revisión [EJ?]). Corrida del 2026-12-16 con el SDK 10.0.403, EF Core 10.0.12, Npgsql 10.0.3, `dotnet-ef` 10.0.12 del manifiesto y `postgis/postgis:18-3.7`, que arrancó con PostgreSQL 18.7 (`SALIDA.md:L7`-`L9`). La base corre sin puertos publicados y con los datos en memoria, y el SDK en su red; las órdenes para abrir los dos contenedores están en `SALIDA.md:L12`-`L26`. Los datos (rutas `RN9999` y `RN9998`, tres tramos) son ILUSTRATIVOS.

**Paso 1: la base heredada.** `sql/base-existente.sql` crea `rutas` y `tramos` con nombres en minúsculas, la restricción `ck_tramos_superficie`, un índice único, la vista `tramos_por_ruta`, la función `km_de_ruta` y el procedimiento `registrar_tramo`, y carga los tres tramos con `CALL registrar_tramo(…)`. Con `psql`, `\df` muestra las dos rutinas (`SALIDA.md:L103`-`L108`):

```text
 Schema |      Name       | Result data type |  Argument data types
--------+-----------------+------------------+-----------------------------------------------------------
 public | km_de_ruta      | numeric          | p_ruta character varying
 public | registrar_tramo |                  | IN p_codigo character varying, IN p_ruta character varying, …
```

(Columnas recortadas por esta guía.)

**Paso 2: la base primero.** Antes del *scaffold* va un `dotnet build`: el *scaffold* compila el proyecto, y en la primera corrida, sin restaurar, falló con `NETSDK1004` (`SALIDA.md:L33`). La orden de la parte 2 escribió cuatro archivos: `TramosContext.cs`, `Ruta.cs`, `Tramo.cs` y `TramosPorRutum.cs` (`SALIDA.md:L196`-`L200`). La clase del tramo, tal como la escribió (sin los `using`; `SALIDA.md:L321`-`L338`):

```csharp
namespace LineaBase.Datos;

public partial class Tramo
{
    public int Id { get; set; }

    public string Codigo { get; set; } = null!;

    public string RutaCodigo { get; set; } = null!;

    public decimal KmInicio { get; set; }

    public decimal KmFin { get; set; }

    public string Superficie { get; set; } = null!;

    public virtual Ruta RutaCodigoNavigation { get; set; } = null!;
}
```

Los nombres de la base quedan en la configuración: `ToTable("tramos")`, `HasColumnName("km_inicio")`, `HasName("tramos_pkey")`, los índices con su nombre (`ix_tramos_codigo`) y la clave foránea con `HasConstraintName("tramos_ruta_codigo_fkey")` (`SALIDA.md:L247`-`L277`). La vista salió como una entidad sin clave (`SALIDA.md:L280`-`L284`):

```csharp
modelBuilder.Entity<TramosPorRutum>(entity =>
{
    entity
        .HasNoKey()
        .ToView("tramos_por_ruta");
    // … sus tres columnas, con HasColumnName
});
```

El nombre `TramosPorRutum` lo eligió el *scaffold*, al pasar `tramos_por_ruta` a singular. Que lea vistas lo dice la página: «By default, all tables and views in the database schema are scaffolded into entity types» (*Reverse Engineering*); con Npgsql 10.0.3, medido. Lo que no escribió: `grep -rn "km_de_ruta\|registrar_tramo\|ck_tramos_superficie"` sobre `Datos/` termina con 1, sin una línea (`SALIDA.md:L355`-`L356`). La página dice que el *scaffold* «reads information about tables, columns, constraints, and indexes» y no nombra funciones ni procedimientos; que no lea la restricción `CHECK` es lo medido aquí y en EJ-N2.16 ([T-N2.8.2](#t-n2-8-2)), y la causa queda SIN VERIFICAR.

Lo propio, en `Tramo.Propio.cs`, escrito a mano (`SALIDA.md:L359`-`L365`):

```csharp
namespace LineaBase.Datos;

// La parte propia de la clase parcial: el scaffold escribe Tramo.cs y no toca este archivo.
public partial class Tramo
{
    public string Etiqueta => $"{Codigo}  {RutaCodigo}  km {KmInicio} a {KmFin}  {Superficie}";
}
```

Compila con 0 avisos y el programa lista los tres tramos con el contexto generado (`SALIDA.md:L368`-`L381`).

**Paso 3a: la base cambia, y se regenera.** Quien administra la base suma `ancho_m numeric(4,1)` (`sql/cambio-en-la-base-1.sql`). La misma orden, sin `--force`, se niega y nombra los cuatro archivos (rc 1, `SALIDA.md:L394`-`L395`). Con `--force` termina con 0, y el `diff` contra la copia de antes muestra lo que ganó cada archivo (`SALIDA.md:L409` y `L422`-`L424`):

```text
+    public decimal? AnchoM { get; set; }
…
+            entity.Property(e => e.AnchoM)
+                .HasPrecision(4, 1)
+                .HasColumnName("ancho_m");
```

`Tramo.Propio.cs` sigue en su lugar, el proyecto compila con 0 avisos y lista los tres tramos (`SALIDA.md:L430`-`L451`). Esto cierra lo que [T-N2.8.2](#t-n2-8-2) dejó SIN VERIFICAR en su paso 10 (`U-N2.8.md:L412`): allí el *scaffold* estaba fuera de todo proyecto; aquí, dentro, las dos partes de la clase compilan juntas después de regenerar.

**Paso 3b: la base cambia otra vez, y la propiedad va a mano.** Se suma `observaciones varchar(200)` (`sql/cambio-en-la-base-2.sql`), y esta vez no se regenera: se escriben la propiedad y su columna en `Tramo.cs` (`SALIDA.md:L477`-`L479`):

```csharp
    [Column("observaciones")]
    [StringLength(200)]
    public string? Observaciones { get; set; }
```

Compila con 0 avisos y lista los tres tramos (`SALIDA.md:L485`-`L498`). Lo que el paso muestra por omisión: nada avisó que faltaba la propiedad. Si se olvida, el programa sigue andando y la columna no existe para él; el error se vería recién al leerla o escribirla (`SALIDA.md:L60`). Y la propiedad a mano quedó en un archivo que el *scaffold* reescribe: el próximo `--force` la borraría (deducción de la cita de «Repeated scaffolding»; el ejemplo no lo corrió). Las dos maneras no se mezclan sobre el mismo archivo.

**Paso 7: la clase primero, sobre la misma base.** Después de la línea base ([T-N2.8.5](#t-n2-8-5), pasos 4 a 6), manda la clase. Se agrega `FechaRelevamiento` a `Tramo` y la migración sale del modelo (`SALIDA.md:L748`-`L752`):

```csharp
migrationBuilder.AddColumn<DateOnly>(
    name: "fecha_relevamiento",
    table: "tramos",
    type: "date",
    nullable: true);
```

`database update` la aplica sobre la base heredada, `migrations list` muestra las dos migraciones y siguen los tres tramos (`SALIDA.md:L756`-`L773`). Es el mismo ciclo que EJ-N2.8 corre sobre la base del caso ([T-N2.3.1](#t-n2-3-1)).

**Lo que deja el ejemplo, por estrategia:**

| | Qué se cambió | Con qué orden | Qué lo comprueba |
| --- | --- | --- | --- |
| La base primero, regenerando (3a) | La base (`ancho_m`) | `dbcontext scaffold … --force` | El `diff` de lo generado; `Tramo.Propio.cs` compila |
| La base primero, a mano (3b) | La base (`observaciones`) | Ninguna: la propiedad en `Tramo.cs` | Compila y lista; nada avisa si falta |
| El camino mixto (4 a 6) | Nada: se anota la línea base | `migrations add`, `migrations script` | `migrations list` sin pendientes ([T-N2.8.5](#t-n2-8-5)) |
| La clase primero (7) | La clase (`FechaRelevamiento`) | `migrations add`, `database update` | La migración leída antes de aplicarla |

#### 5. Preguntas guía

- Te entregan una base que también escribe otro sistema, y te piden una aplicación que la lea. ¿Quién manda en el esquema, y qué orden corrés cuando el otro sistema agrega una columna?
  - *Pista:* el primer y el tercer bloque de [T-N2.8.4, parte 2](#t-n2-8-4), y los pasos 3a y 3b de la parte 4.
- Regenerás con `--force` y desaparece un método que habías agregado a `Tramo`. ¿Dónde tendría que haber estado, y qué hace el contexto generado para que la configuración propia también sobreviva?
  - *Pista:* la cuarta pieza de la orden, en el segundo bloque de [T-N2.8.4, parte 2](#t-n2-8-4), y `Tramo.Propio.cs` en el paso 2.
- Agregaste a mano la propiedad de una columna nueva. ¿Qué pasa con ella la próxima vez que alguien regenere, y qué te avisa si te olvidás de agregarla?
  - *Pista:* el paso 3b de [T-N2.8.4, parte 4](#t-n2-8-4) y la cita de «Scaffold once only».
- Alguien del equipo dice que EF Core tiene tres estrategias y que la tercera es dibujar el modelo. ¿Qué le contestás, y cuál es la tercera que sí podés usar?
  - *Pista:* el bloque «¿Y la tercera?» de [T-N2.8.4, parte 2](#t-n2-8-4).
- ¿Cuándo no aplica? En el caso de estudio no hay decisión que tomar: el esquema lo manda la migración (`U-N2.8.md:L442`), y el *scaffold* sólo lee y compara. Tampoco aplica `EnsureCreated` como estrategia: es para pruebas y prototipos.
  - *Pista:* la fila «En el caso» de la tabla de [T-N2.8.4, parte 2](#t-n2-8-4) y [T-N2.3.3](#t-n2-3-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Uso las dos a la vez»: migraciones para las tablas nuevas y `scaffold --force` para las que cambia el otro sistema | Una fuente de verdad por base, escrita en el repositorio; si cambia, cambia una vez (el camino mixto) |
| La base primero, con la cadena y la clave escritas en la orden | La cadena desde la variable de entorno y `--no-onconfiguring` (0 `Password` en lo generado) |
| Se edita `Tramo.cs` generado y se regenera con `--force` | Lo propio en `Tramo.Propio.cs`, y la configuración propia en `OnModelCreatingPartial` |
| La propiedad a mano en el archivo generado, y después se regenera | O se regenera siempre, o se sigue a mano siempre, y está dicho cuál |
| «EF Core tiene tres estrategias: Code First, Database First y Model First» | Dos en EF Core (la clase primero y la base primero) más el camino mixto; Model First es de EF6 |

**Antipatrones.** Usar las dos estrategias sobre las mismas tablas; correr `migrations add` sobre un modelo que sigue a una base ajena; regenerar con `--force` sin mirar qué se pisa; tomar `EnsureCreated` por una estrategia; adoptar en el proyecto del caso el código del *scaffold* como modelo (el antipatrón de [T-N2.8.2](#t-n2-8-2) sigue en pie).

**Puntos clave.**
- Antes que la herramienta, se decide la fuente de verdad: la clase o la base.
- La clase primero cambia la base con migraciones; la base primero cambia el código, regenerando con `--force` o a mano.
- En la base primero, lo propio va en otra parte de la clase parcial; lo generado no se edita.
- La tercera que sirve en EF Core es el camino mixto: la base se lee una vez y desde ahí manda la clase ([T-N2.8.5](#t-n2-8-5)). Model First es de EF6.
- En el caso de estudio manda la clase.

#### 7. Anexo

La tabla de decisión es el artefacto del tema; se completa una vez por base, antes de escribir código:

| Campo | Pregunta que lo completa |
| --- | --- |
| Base | ¿Qué base es, quién la creó y quién más escribe en su esquema (otra aplicación, QGIS, un administrador)? |
| Fuente de verdad | ¿La clase o la base? ¿Quién lo decidió, y dónde quedó escrito? |
| Estrategia | ¿La clase primero, la base primero (regenerar o a mano) o el camino mixto? |
| Cuando cambia el otro lado | ¿Qué orden se corre, quién la corre y cómo se entera de que hubo un cambio? |
| Lo que se pierde | ¿Qué no viaja con esta estrategia (lo que la base no guarda, lo editado en lo generado, lo que el *scaffold* no lee)? |
| Comprobación | ¿Con qué se ve que el código y la base coinciden: `has-pending-model-changes`, una comparación del *scaffold*, el `diff` de dos esquemas? |

**Lista de verificación.**
- [ ] La fuente de verdad está escrita en el repositorio (el `README.md` o la especificación).
- [ ] Si manda la base: la orden del *scaffold* lleva la cadena desde el entorno y `--no-onconfiguring`, y lo propio está fuera de los archivos generados.
- [ ] Si manda la base y se sigue a mano: hay un aviso acordado de cada cambio en la base.
- [ ] Si manda la clase: ningún cambio del esquema se hace fuera de una migración.
- [ ] Si se pasó de una a otra: hay una línea base ([T-N2.8.5](#t-n2-8-5)), y desde ella no se vuelve a regenerar.

**Fuentes.**
- Microsoft Learn, [*Managing Database Schemas*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/), consultada el 2026-12-16.
- Microsoft Learn, [*Reverse Engineering - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/scaffolding/), secciones «Repeated scaffolding» y «Scaffold once only», consultada el 2026-12-16.
- Microsoft Learn, [*Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/), consultada el 2026-12-16.
- Microsoft Learn, [*Entity Framework 6 - Modeling*](https://learn.microsoft.com/en-us/ef/ef6/modeling/) y [*Compare EF Core & EF6*](https://learn.microsoft.com/en-us/ef/efcore-and-ef6/), consultadas el 2026-12-16.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` (`README.md` y `SALIDA.md`, pasos 1 a 3 y 7, 2026-12-16; revisión [EJ?]); `U-N2.8.md:L412` y `L442` de las fuentes de redacción.
