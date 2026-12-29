<a id="t-n2-7-6"></a>
### T-N2.7.6 SQL propio desde EF Core: consultas, funciones y procedimientos

Marca PPS: esencial (quien viene de procedimientos almacenados los sigue llamando, ahora desde el contexto) · Escenarios: E2, E3, E4, E7 · Ejemplos: EJ-N2.17 (AC, con `SALIDA.md`; ver [T-N2.9.1](#t-n2-9-1)): las variantes D-EF, D-EF-1, INY, Q, F-1, F-2 y P-OUT; EJ-N2.15 (AC, con `SALIDA.md`; ver [T-N2.7.3](#t-n2-7-3)), filas 14 y 15; EJ-N2.19 (ver [T-N2.8.5](#t-n2-8-5)), paso 8

#### 1. Resumen ejecutivo

**Qué se aprende.** A mandar SQL escrito a mano por el contexto de EF Core sin que un dato de afuera se vuelva parte del SQL, a llamar a un procedimiento de PostgreSQL dentro de la transacción del contexto y a leer una función de la base, con una entidad sin clave o mapeada para LINQ.

**Qué se necesita.** [T-N2.1.3](#t-n2-1-3) (la unidad de trabajo y `SaveChangesAsync`) y [T-N2.7.2](#t-n2-7-2) (qué sigue el contexto). La transacción explícita aparece en [T-N2.1.3](#t-n2-1-3) como un párrafo opcional; aquí se muestra entera, sin darla por sabida. El procedimiento del ejemplo, `registrar_bacheo_y_completar_tramo`, se recibe hecho: cómo se lee y por qué es atómico está en [T-N2.9.3](#t-n2-9-3), que no hace falta leer antes.

Quien viene de procedimientos almacenados no deja de tenerlos el día que adopta EF Core: la base heredada los trae. EF Core no obliga a elegir entre LINQ y SQL: «Entity Framework Core allows you to drop down to SQL queries when working with a relational database» ([Microsoft Learn, *SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries), actualizada el 2026-11-04, consultada el 2026-12-16). Lo que hay que cuidar son dos cosas: que el texto del SQL no se arme con un dato de afuera, y que el procedimiento quede en la misma transacción que lo que guarda el contexto. **No es el camino por omisión:** la regla del dominio vive en el código ([T-N1.4.1](#t-n1-4-1)); puesta en un procedimiento, queda escondida en la base. Tampoco es el DAO de [U-N2.9](#u-n2-9): aquí la conexión y la transacción son las del contexto.

#### 2. Definición

Dos términos de apoyo. Una **función** de la base devuelve un valor o un conjunto de filas y se usa dentro de una consulta; un **procedimiento** se llama solo, con `CALL`: «While a function is called as part of a query or DML command, a procedure is called in isolation using the CALL command» ([PostgreSQL 18, *User-Defined Procedures*](https://www.postgresql.org/docs/18/xproc.html), consultada el 2026-12-16). Y una **entidad sin clave** es una clase del modelo que EF lee y no guarda nunca: «never inserted, updated or deleted on the database» ([Microsoft Learn, *Keyless Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/keyless-entity-types), consultada el 2026-12-16).

**(a) ¿Qué método uso para mandar mi propio SQL, según lo que devuelve?**

**Respuesta: `FromSql` si devuelve filas de una entidad del modelo, `SqlQuery<T>` si devuelve un valor o un tipo que no está en el modelo, y `ExecuteSql` si no devuelve filas.**

Las tres, en [*SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries):
- `FromSql` empieza una consulta LINQ desde un `DbSet`: «FromSql can only be used directly on a `DbSet`. It cannot be composed over an arbitrary LINQ query». Sobre lo que devuelve se puede seguir escribiendo LINQ: «EF Core will treat your SQL as a subquery and compose over it in the database». Con una condición: «The SQL query must return data for all properties of the entity type».
- `SqlQuery<T>` está en `context.Database`: «allows you to easily query for scalar, non-entity types». Para componer encima de un valor, la columna se llama `Value`: «you must name the output column `Value`». Con un tipo propio, «introduced in EF Core 8.0»; ese tipo no entra al modelo, y por eso los tipos así «don't have keys defined and cannot have relationships to other types».
- `ExecuteSql` manda una orden que no devuelve filas, «typically for modifying data in the database or calling a stored procedure which doesn't return any result sets», y devuelve la cantidad de filas modificadas.

**Qué no es:** un reemplazo de LINQ: es para cuando «the query you want can't be expressed using LINQ, or if a LINQ query causes EF to generate inefficient SQL» (misma página).

**(b) ¿Por qué `$"… {codigo}"` es seguro y `"…" + codigo` no, si los dos se ven iguales?**

**Respuesta: porque el texto interpolado que recibe `FromSql`, `SqlQuery` o `ExecuteSql` no se arma como texto: cada `{…}` viaja como un parámetro de la base. El texto armado con `+` llega a la base con el valor adentro, y el valor puede cambiar la consulta.**

Microsoft: «While this syntax may look like regular C# string interpolation, the supplied value is wrapped in a `DbParameter`… This makes FromSql safe from SQL injection attacks»; en cambio, «the FromSqlRaw method can be vulnerable to SQL injection attacks, if improperly used»; y `ExecuteSql` «protects against SQL injection by using safe parameterization, just like FromSql» ([*SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries)). Las variantes `…Raw` (`FromSqlRaw`, `SqlQueryRaw`, `ExecuteSqlRaw`) reciben un texto ya armado, para cuando una parte no puede ser parámetro, como el nombre de una columna; la responsabilidad pasa a quien escribe: «always make sure values are either from a safe origin, or are properly sanitized» (misma página). Las dos que la guía ya usó están bien, porque no entra nada de afuera: la prueba de QGIS de [T-N2.2.2](#t-n2-2-2) («los valores son constantes de la prueba», `U-N2.2.md` L342) y el texto fijo de [T-N2.9.4](#t-n2-9-4) (`U-N2.9.md` L994).

**Qué no es:** una protección del compilador. En la corrida de EJ-N2.17, el `FromSqlRaw` armado con `+` compiló con 0 avisos (`EJ-N2.17/SALIDA.md` L246). Si el analizador avisa ante un `FromSqlRaw` con texto interpolado queda SIN VERIFICAR: no se corrió.

**(c) Si guardo con `SaveChangesAsync` y después llamo a un procedimiento, ¿quedan los dos en la misma transacción?**

**Respuesta: sólo si abrís la transacción antes, con `BeginTransactionAsync`, y la confirmás después de las dos. `ExecuteSql` no abre ninguna, y `SaveChangesAsync` abre y confirma la suya.**

La página de la API lo dice para `ExecuteSql`: «Note that this method does not start a transaction. To use this method with a transaction, first call BeginTransaction… or UseTransaction» ([Microsoft Learn, *RelationalDatabaseFacadeExtensions.ExecuteSql*](https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.relationaldatabasefacadeextensions.executesql), consultada el 2026-12-16). Y la de transacciones muestra el patrón con «two `SaveChanges` operations and a LINQ query being executed in a single transaction» ([*Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), consultada el 2026-12-16). La forma, entera:

```csharp
// src/EJ-N2.17.Contraste/Application/SqlPropioConEf.cs (fragmento: D-EF, L46-L69)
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

**(d) ¿Cómo leo una función de la base, y cuándo me conviene una entidad sin clave y cuándo `SqlQuery<T>`?**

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
| E3 | QGIS escribe directo en las tablas y no pasa por el `CALL`: lo que valida el procedimiento no lo alcanza (`U-N2.9.md` L573, [T-N2.9.3](#t-n2-9-3)); sí lo alcanzan las restricciones de la tabla | C3: la regla que tiene que valer también para QGIS no va en un procedimiento |
| E4 | En otra computadora, la base nace de las migraciones: si la aplicación llama a una función o a un procedimiento, lo crea una migración con `migrationBuilder.Sql` ([T-N2.3.1](#t-n2-3-1); filas 14 y 15 de EJ-N2.15) | C3: cierre del compromiso |
| E5, E6 · No aplica | Son de las extensiones opcionales | — |
| E7 | La base que entrega el organismo trae funciones y procedimientos; el *scaffold* no los lee y la línea base tiene que reponerlos (EJ-N2.19, paso 8; [T-N2.8.5](#t-n2-8-5)) | C5: con datos parciales, las funciones se leen igual |

En EJ-N2.17 la función y el procedimiento van en `Base/esquema.sql`, porque ese ejemplo no tiene migraciones; en el proyecto del caso irían en una migración.

#### 4. Ejemplos concretos

**EJ-N2.17 (ver [T-N2.9.1](#t-n2-9-1)), sección «SQL propio desde EF».** Siete variantes del mismo programa, sin `tests/`: cada una termina en una o más líneas «Comprobación: bien» o «EN ROJO», y con un rojo el programa sale con 1. Dónde: `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/` (en adelante `EJ-N2.17/`), código en `src/EJ-N2.17.Contraste/Application/SqlPropioConEf.cs` e `Infrastructure/Ef/BacheoDeTramo.cs`, salida en `EJ-N2.17/SALIDA.md` L230-L365 (2026-12-16, EF Core 10.0.12, Npgsql 10.0.3, PostgreSQL 18.7; revisión [EJ?]). Los contenedores se abren como en `EJ-N2.17/SALIDA.md` L12-L26; adentro del SDK:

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

**P-OUT: el parámetro `INOUT`.** Se probaron dos formas, en orden fijo, y corrió la primera (L257, L358-L365): `SqlQuery<CantidadDeBacheos>($"CALL contar_bacheos_de_tramo({tramoId}, NULL)").ToListAsync()`, con `NULL` en el lugar del `INOUT`, devuelve una fila con la columna `cantidad` («cantidad=2»), que se lee con `[Column("cantidad")]` (`SqlPropioConEf.cs` L234-L238) y sin componer. La segunda forma, un `NpgsqlParameter` con `Direction = InputOutput` en `ExecuteSqlRaw`, no hizo falta: SIN VERIFICAR. Tampoco se corrió un `SqlQuery` compuesto sobre un `CALL` (L259).

**Las comprobaciones fallan cuando deben.** En una copia, con los dos `CALL` intercambiados, `FromSqlRaw` y `+` en INY y las tres funciones alteradas: «Comprobaciones en rojo: 8», código de salida 1 (`EJ-N2.17/SALIDA.md` L247). Lo de antes sigue andando: `-- A B C B-1 B-2 C-1 D` da la «Salida completa» publicada (L246).

**EJ-N2.15 (ver [T-N2.7.3](#t-n2-7-3)), filas 14 y 15, con su migración.** Dónde: `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/SALIDA.md`, «Cuarta corrida» (L1838-L2242; 2026-12-16; EF Core 10.0.12 con Npgsql 10.0.3, y 10.0.16 con 10.0.4). Cada fila tiene su contexto en `src/EJ-N2.15.Anexo.Mapeos/Filas/` y una migración `Inicial` a la que se agregó a mano el `migrationBuilder.Sql` que crea la función en `Up` y la borra en `Down` (`Migraciones/Fila14/20261216163400_Inicial.cs` L52 y L65; `Fila15/20261216163402_Inicial.cs` L51 y L64).

- **La falla provocada (paso 24, L2088-L2114):** con sólo `HasNoKey()`, `dotnet ef migrations add` genera `migrationBuilder.CreateTable(name: "BacheosDeTramo", …)` con sus tres columnas: la clase de lectura gana una tabla que nadie va a llenar. Con `.ToTable("BacheosDeTramo", t => t.ExcludeFromMigrations())` la migración crea `Tramos`, `Bacheos` y la función, y en la base quedan «tablas "BacheosDeTramo" en la base: 0» (L1869, y la comprobación de la fila 14).
- **La fila 15:** `HasDbFunction(…).HasName("area_bacheada_m2")` traduce el `Select` a `SELECT t."Codigo", area_bacheada_m2(t."Id") AS "AreaM2" FROM "Tramos" AS t`; un tramo sin bacheos da 0, por el `coalesce` de la función (L1870).
- **Las pruebas:** 17 de 17 (L1852), entre ellas `La_migracion_crea_la_funcion_y_ninguna_tabla_para_una_entidad_sin_clave`, que se pone en rojo si cambia el nombre de la función (L1858-L1859). **No ve** que se quite `ExcludeFromMigrations` después de generar la migración: siguen 15 de 15 (paso 25, L1857), y el motivo no se midió. Hasta que una prueba lo vea, lo mira quien lee la migración (parte 6).

**EJ-N2.19, paso 8** (`SALIDA.md`, pasos 8b a 8e): la función y el procedimiento de la base heredada, que el *scaffold* no lee, se reponen en la línea base con `migrationBuilder.Sql`. El detalle, en [T-N2.8.5](#t-n2-8-5).

#### 5. Preguntas guía

- Guardaste un bacheo con `SaveChangesAsync` y después el `CALL` falló: ¿qué quedó en la base si no abriste una transacción antes, y qué si la abriste?
  - *Pista:* el bloque (c) de [T-N2.7.6, parte 2](#t-n2-7-6) y D-EF frente a D-EF-1 en la parte 4.
- La base deshizo todo, pero seguís usando el mismo contexto: ¿qué cree el contexto del bacheo que guardaste, y qué hacés con él?
  - *Pista:* las líneas `Unchanged` y `Detached` de D-EF en [T-N2.7.6, parte 4](#t-n2-7-6).
- El código de un tramo llega de un formulario: ¿cómo lo ponés en el SQL para que `x' OR '1'='1` no devuelva todas las filas, y por qué no alcanza con que compile sin avisos?
  - *Pista:* el bloque (b) de [T-N2.7.6, parte 2](#t-n2-7-6) y la variante INY.
- Tenés que leer las filas de una función de la base: ¿entidad sin clave o `SqlQuery<T>`? ¿Qué te pide la primera en la migración?
  - *Pista:* el bloque (d) de [T-N2.7.6, parte 2](#t-n2-7-6), F-1 y la fila 14 de EJ-N2.15.
- Pasaste una validación del alta a un procedimiento: ¿qué regla quedó escrita dos veces, y quién la saltea?
  - *Pista:* la fila E3 de [T-N2.7.6, parte 3](#t-n2-7-6) y la tabla de tres lugares de [T-N2.9.3](#t-n2-9-3).
- ¿Cuándo no aplica? Cuando LINQ alcanza: el SQL propio el compilador no lo revisa contra el modelo. Y cuando la regla es del dominio ([T-N1.4.1](#t-n1-4-1)).
  - *Pista:* el resumen de [T-N2.7.6, parte 1](#t-n2-7-6) y el bloque (a) de la parte 2.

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

**Antipatrones.** Confiar en que el compilador avise ante SQL armado; un procedimiento que confirma por dentro llamado desde una transacción; esconder en la base una regla del dominio.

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
| Procedimiento sin parámetros de salida | `ExecuteSql($"CALL …")`, en la transacción del contexto si hace falta | La cantidad de filas, nada más | Una migración con `migrationBuilder.Sql` |
| Procedimiento con `INOUT` u `OUT` | `SqlQuery<T>($"CALL …(…, NULL)")`, sin componer | Una fila con los parámetros de salida | Una migración con `migrationBuilder.Sql` |
| Lo que trae una base heredada | Lo mismo, según su tipo | — | El *scaffold* no lo lee: se repone en la línea base ([T-N2.8.5](#t-n2-8-5)) |

**Recuadro · SQL Server (de la fuente, no corrido).** La diferencia que más pesa para quien viene de ahí: en SQL Server un procedimiento devuelve filas, y se lee con `FromSql` y `EXECUTE`, sin componer encima: «SQL Server doesn't allow composing over stored procedure calls, so any attempt to apply additional query operators to such a call will result in invalid SQL. Use AsEnumerable or AsAsyncEnumerable right after FromSql» ([*SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries)). El ejemplo oficial: `FromSql($"EXECUTE dbo.GetMostPopularBlogsForUser @filterByUser={user}")` (misma página). En PostgreSQL, en cambio, lo que devuelve filas es una función, y sobre ella sí se compone (F-1). Los parámetros de salida de T-SQL llevan `OUTPUT` en la definición y en la llamada: «OUTPUT: Specifies that the module or command string returns a parameter. The matching parameter… must also have been created by using the keyword OUTPUT» ([Microsoft Learn, *EXECUTE (Transact-SQL)*](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/execute-transact-sql), consultada el 2026-12-16). Cómo se lee ese parámetro con un `SqlParameter` y `Direction = Output` desde `ExecuteSql`: SIN VERIFICAR (la documentación oficial de EF Core no lo muestra, y no se corrió).

**Sólo se nombran:** `ToSqlQuery`, las vistas ([T-N2.8.5](#t-n2-8-5)) y el mapeo de `SaveChanges` a procedimientos (en Npgsql, PostgreSQL 14 o más «for output parameters», [notas de EF Core 7.0](https://www.npgsql.org/efcore/release-notes/7.0.html)).

**Lista de verificación.**
- [ ] Ningún texto SQL se arma con `+` o con interpolación propia a partir de un dato de afuera; cada `…Raw` tiene un comentario que dice de dónde vienen sus valores.
- [ ] Si un alta usa `SaveChangesAsync` y un `CALL`, los dos están dentro de un `BeginTransactionAsync` … `CommitAsync`, y hay una captura de la base tras un fallo provocado en el `CALL`.
- [ ] El procedimiento llamado dentro de esa transacción no tiene `COMMIT` ni `ROLLBACK`.
- [ ] Después de un fallo, el contexto no se reutiliza.
- [ ] Cada entidad sin clave tiene `ExcludeFromMigrations` (o equivalente) y la migración generada no le crea tabla.
- [ ] Cada función o procedimiento que usa la aplicación tiene su `migrationBuilder.Sql` en `Up` y su `DROP` en `Down`.

**Fuentes** (todas consultadas el 2026-12-16).
- Microsoft Learn: [*SQL Queries*](https://learn.microsoft.com/en-us/ef/core/querying/sql-queries) (actualizada el 2026-11-04); [*ExecuteSql*](https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.relationaldatabasefacadeextensions.executesql); [*Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions); [*Keyless Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/keyless-entity-types); [*Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/entity-types); [*User-defined function mapping*](https://learn.microsoft.com/en-us/ef/core/querying/user-defined-function-mapping); [*What's New in EF Core 7.0*](https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-7.0/whatsnew); [*EXECUTE (Transact-SQL)*](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/execute-transact-sql).
- PostgreSQL 18: [*User-Defined Procedures*](https://www.postgresql.org/docs/18/xproc.html), [*CALL*](https://www.postgresql.org/docs/18/sql-call.html). Npgsql: [*Basic usage*](https://www.npgsql.org/doc/basic-usage.html), [*EF Core 7.0 release notes*](https://www.npgsql.org/efcore/release-notes/7.0.html).
- Repositorio de guías (revisión [EJ?]): `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/` (`SALIDA.md`, «SQL propio desde EF», L230-L365, 2026-12-16; `Base/esquema.sql` L69-L93; `Application/SqlPropioConEf.cs`; `Infrastructure/Ef/ContrasteDbContext.cs` L20-L22 y L56-L62); `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` (`SALIDA.md`, «Cuarta corrida», L1838-L2242, 2026-12-16); `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` (`SALIDA.md`, pasos 8b a 8e).
