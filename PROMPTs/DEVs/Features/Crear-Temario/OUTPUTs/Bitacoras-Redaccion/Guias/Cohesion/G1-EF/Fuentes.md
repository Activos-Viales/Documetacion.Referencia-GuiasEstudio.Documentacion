# G1-EF · Fuentes (verificador: fuentes)

Consulta: 2026-12-16 (todas las páginas). Prefijos: **ML** = https://learn.microsoft.com/en-us · **NP** = https://www.npgsql.org · **PG** = https://www.postgresql.org/docs/18. Las citas son literales de la página abierta; las de NP, PG y T-SQL, sacadas con `curl` y `grep`. Lo que no está va como **no encontrado**.

## 1. Las estrategias de esquema

- ML/ef/core/managing-schemas/: «EF Core provides two primary ways of keeping your EF Core model and database schema in sync. To choose between the two, decide whether your EF Core model or the database schema is the source of truth.» Para migraciones: «If you want your EF Core model to be the source of truth, use Migrations.» Para el *scaffold*: «Use Reverse Engineering if you want your database schema to be the source of truth.»
- ML/ef/core/managing-schemas/migrations/: «incrementally update the database schema… while preserving existing data»; «EF Core records all applied migrations in a special history table».
- ML/ef/core/managing-schemas/scaffolding/: «scaffolding entity type classes and a DbContext class based on a database schema».
- **Camino mixto**, en la misma página, sección «Scaffold once only»: «Switch to using EF Core database migrations, and use the entity types and EF model configuration as the source of truth».
- **Línea base sobre una base existente.** No encontré una página de EF Core dedicada. Lo oficial:
  - ML/ef/efcore-and-ef6/porting/port-code: «use the `Add-Migration` command… You would then remove all code from the `Up` and `Down` methods of the scaffolded migration. Subsequent migrations will compare to the model when that initial migration was scaffolded.»
  - ML/ef/core/managing-schemas/migrations/managing (*Resetting*): «Insert a single row into the migrations history, to record that the first migration has already been applied, since your tables are already there.»
  - En EF6 (ML/ef/ef6/modeling/code-first/migrations/existing-database): «Option One: Use existing schema as starting point» / «Option Two: Use empty database as starting point». `-IgnoreChanges` es de EF6; en EF Core, **no encontrado**.
- **Los flujos de EF6.**
  - Model First (ML/ef/ef6/modeling/designer/workflows/model-first): «create a new model using the Entity Framework Designer and then generate a database schema from the model. The model is stored in an EDMX file».
  - Database First (…/workflows/database-first): «reverse engineer a model from an existing database… stored in an EDMX file».
- **EF Core no tiene diseñador ni EDMX** (ML/ef/efcore-and-ef6/): «Graphical model editor | Yes | No support planned» y «Model format: EDMX (XML) | Yes | No support planned».

**Veredicto sobre la hipótesis: se confirma.** La tercera estrategia que se recuerda es Model First de EF6 (diseñador y EDMX), que EF Core no tiene ni planea tener. En EF Core, la tercera es el camino mixto: un *scaffold* una vez y después migraciones. La línea base tiene dos citas oficiales: vaciar `Up` y `Down`, o registrar la fila en el historial. Microsoft nombra dos caminos «primary» (crear y borrar quedan aparte, para pruebas).

## 2. SQL propio desde EF Core

- ML/ef/core/querying/sql-queries:
  - Con interpolación, «the supplied value is wrapped in a `DbParameter`… This makes FromSql safe from SQL injection attacks». En cambio, «FromSqlRaw method can be vulnerable to SQL injection attacks, if improperly used».
  - «EF Core will treat your SQL as a subquery and compose over it»; «FromSql can only be used directly on a `DbSet`».
  - SqlQuery «allows you to easily query for scalar, non-entity types»; para componer, «you must name the output column `Value`». Los tipos sin mapear: «introduced in EF Core 8.0».
  - ExecuteSql: «calling a stored procedure which doesn't return any result sets».
  - «The SQL query must return data for all properties of the entity type.»
- **Versiones:** la API de FromSql y SqlQuery lista Relational 7.0.0+ (FromSql también 1.0.6–3.1.0, no 5.0 ni 6.0); frase que lo explique: **no encontrada**.
- **Entidades sin clave** (ML/ef/core/modeling/keyless-entity-types): «never inserted, updated or deleted on the database»; «configured with a `[Keyless]` data annotation or a `.HasNoKey()` method call»; «Serving as the return type for SQL queries».
- **Funciones mapeadas** (ML/ef/core/querying/user-defined-function-mapping): «the functions need to be mapped to a CLR method during model configuration»; para las tabulares, «a user-defined CLR method returning an `IQueryable` of entity types». La tabla de ML/ef/efcore-and-ef6/ da «Database scalar function mapping | Poor | 2.0» y «table valued function mapping | Poor | 5.0». Los ejemplos son de SQL Server. Un `HasDbFunction` con PostgreSQL en la documentación de Npgsql: **no encontrado**; tiene que correr en el ejemplo.
- **Escrituras mapeadas a procedimientos** (ML/ef/core/what-is-new/ef-core-7.0/whatsnew): «EF7 introduces support for mapping of these commands to stored procedures»; «using InsertUsingStoredProcedure, UpdateUsingStoredProcedure, and DeleteUsingStoredProcedure»; «does not imply that stored procedures are recommended».
- **En Npgsql.** NP/efcore/release-notes/7.0.html: «PostgreSQL support has been added for stored procedure mapping… PostgreSQL 14 or above is required to use this feature (for output parameters).» En la API (NP/efcore/api/Npgsql.EntityFrameworkCore.PostgreSQL.Internal.NpgsqlStrings.html): «PostgreSQL stored procedures do not support result columns; use output parameters instead.» y lo mismo para «return values».

## 3. PostgreSQL 18 y Npgsql

- PG/xproc.html:
  - «Procedures do not return a function value… can instead return data to their callers via output parameters.»
  - «While a function is called as part of a query or DML command, a procedure is called in isolation using the CALL command.»
  - «A procedure can commit or roll back transactions during its execution…, so long as the invoking CALL command is not part of an explicit transaction block. A function cannot do that.»
- PG/sql-createprocedure.html: «The mode of an argument: IN, OUT, INOUT, or VARIADIC.»
- PG/sql-call.html: «If the procedure has any output parameters, then a result row will be returned»; a los OUT, «it's customary to just write NULL for them».
- PG/sql-createfunction.html: «RETURNS TABLE also implies RETURNS SETOF».
- NP/doc/basic-usage.html:
  - «PostgreSQL functions… always return a single table - they can all be considered TVFs.»
  - Ejemplos: `SELECT my_func(1, 2)` y `CALL my_proc(1, 2)`.
  - «Starting with Npgsql 7.0, CommandType.StoredProcedure now invokes stored procedures, and not function as before.»
  - Los parámetros de salida: «is discouraged».
- Inferencia (sin cita): con `ExecuteSql` el `CALL` va escrito en el SQL.

## 4. SQL Server (recuadro)

- En *SQL Queries*: ejemplo `EXECUTE dbo.GetMostPopularBlogsForUser @filterByUser={user}`, y «SQL Server doesn't allow composing over stored procedure calls… Use AsEnumerable or AsAsyncEnumerable right after FromSql».
- ML/sql/t-sql/language-elements/execute-transact-sql: «OUTPUT: Specifies that the module or command string returns a parameter. The matching parameter… must also have been created by using the keyword OUTPUT.»
- Un `SqlParameter` con `Direction = Output` en `ExecuteSql`: **no encontrado en la documentación oficial de EF Core**; sólo en Microsoft Q&A, que no es fuente oficial. Queda [SIN VERIFICAR] o se prueba.

## 5. La transacción

- ML/dotnet/api/microsoft.entityframeworkcore.relationaldatabasefacadeextensions.executesql: «Note that this method does not start a transaction. To use this method with a transaction, first call BeginTransaction… or UseTransaction.»
- ML/ef/core/saving/transactions: «two `SaveChanges` operations and a LINQ query being executed in a single transaction». Una regla general sobre el SQL propio y la transacción abierta: **no encontrada** en esta página.
- Un procedimiento que confirma por dentro. PG/sql-call.html: «If CALL is executed in a transaction block, then the called procedure cannot execute transaction control statements.» Dentro de `BeginTransaction`, el `COMMIT` del procedimiento no está permitido. El texto del error queda [SIN VERIFICAR] hasta correrlo.

## Tabla de versiones y páginas

| paquete o página | versión | fuente |
|---|---|---|
| Microsoft.EntityFrameworkCore / .Design / .Relational | 10.0.12 (fijada; la línea llega a 10.0.16) | api.nuget.org flatcontainer, 2026-12-16 |
| Npgsql.EntityFrameworkCore.PostgreSQL | 10.0.3 (fijada; existe 10.0.4) | nuget.org; el .nuspec pide EF y Relational `[10.0.4, 11.0.0)` |
| Npgsql | 10.0.3 | .nuspec del proveedor |
| Mapeo de escrituras a procedimientos | EF 7.0; Npgsql 7.0, PG ≥ 14 | whatsnew EF7; notas de Npgsql EF 7.0 |
| SqlQuery con tipos sin mapear | EF 8.0 | sql-queries |
| Funciones mapeadas, escalar / tabular | 2.0 / 5.0 | efcore-and-ef6 |
| Procedimientos en PostgreSQL | desde la 11 | NP basic-usage |
| PostgreSQL | 18 | PG |
