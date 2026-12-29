# G1-EF · Diseño de la ampliación de EF Core en la guía 1 (fase 1826)

**Versión 2, de la síntesis, mié 16/12/2026 08:11** (D62, D63). La versión 1, del diseñador (07:55), queda en `Diseno.v1.md`. Aplica la refutación (0 P0, 8 P1, 10 P2): los 8 P1 y los 10 P2, ninguno rechazado; el detalle, al final. `P2` = `Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md` en `origin/main` (`02be85b`); `TEM` = el temario; `FU` = `Fuentes.md`; `ML` = https://learn.microsoft.com/en-us. La síntesis abrió hoy cuatro páginas de ML (`ef/core/modeling/entity-types`, `…/keyless-entity-types`, `ef/core/querying/user-defined-function-mapping` y `ef/core/managing-schemas/scaffolding/`) y comprobó en `TEM` las líneas 472, 476, 513, 737 y 1544 y la forma de EJ-N2.15; las líneas de `P2` que cita la refutación no las reabrió. Nadie corrió nada: «medido» es de las `SALIDA.md` publicadas.

## 1. La brecha

| Punto | Qué enseña hoy | Qué falta |
| --- | --- | --- |
| La clase primero | U-N2.3 entera (`P2:L3205`; T-N2.3.1 `L3226`, .2 `L3511`, .3 `L3655`, .4 `L3792`) | Nombrarla como una estrategia y decir qué es la fuente de verdad. «Code First», «Database First», «Model First» y «línea base» dan 0 líneas en `P2` |
| La base primero | T-N2.8.2 (`L4197`-`L4382`, opcional): el *scaffold* fuera del proyecto, comparado y descartado. «**Qué no es:** el camino del proyecto» (`L4217`); antipatrón `L4351`; punto clave `L4357` | El ciclo: la base cambia y las clases la siguen, regeneradas o a mano. El paso 10 regenera sin que la base cambie, y la clase parcial no se compiló (SIN VERIFICAR, `L4327`) |
| La tercera | Nada. La base que llega de afuera, sólo en la fila E7 de T-N2.8.2 (`L4235`); T-N2.3.3 muestra el choque con tablas que ya están (`L3665`), sin la salida | Model First como antecedente; el camino mixto y la línea base |
| Procedimientos desde EF | Sólo por el DAO sobre Npgsql (variante D, T-N2.9.3, `L7441`, `L7462`; opcional). `ExecuteSqlRawAsync` (`L2099`, `L2123`, `L2135`) y `SqlQueryRaw` (`L7885`) se usan sin explicarlos. `migrationBuilder.Sql` sí se enseña (`L3427`, `L3836`) | `FromSql`, `SqlQuery`, `ExecuteSql`, la parametrización, el `CALL` en la transacción del contexto, funciones, entidades sin clave, `HasDbFunction` y parámetros de salida: 0 líneas. Y ningún ejemplo crea un procedimiento o una función desde una migración (`L7479` dice que «lo crearía») |

Se respeta lo ya dicho: el esquema del caso lo manda la migración (`L4357`); el antipatrón de mezclar lugares sin transacción común (`L7676`); la regla en dos lugares (`L7636`).

## 2. Las tres estrategias

**Lo que las fuentes confirman** (como en `FU` §1): Model First existió en EF6, EF Core no lo tiene y la tercera que sirve en EF Core es el *scaffold* una vez y después migraciones. **Lo que es inferencia:** que Model First sea la que quien pidió recuerda. Va como pregunta en la entrega (§8).

- **EF Core declara dos:** «EF Core provides two primary ways of keeping your EF Core model and database schema in sync. To choose between the two, decide whether your EF Core model or the database schema is the source of truth» (ML/ef/core/managing-schemas/, actualizada 2024-09-26). La misma página aparta un tercer mecanismo, que no es estrategia: las «create and drop APIs», «primarily for testing, prototyping, and other scenarios where dropping the database is acceptable» (T-N2.3.3).
- **Model First, de EF6:** «Use **Model First** to define your model using boxes and lines and then generate a database», junto a «**Database First**» y a Code First con base nueva o existente: «4 different workflows»; el diseñador guarda el modelo «as XML in a file with the EDMX extension» (ML/ef/ef6/modeling/, actualizada 2025-02-03). EF Core no lo tiene: «Graphical model editor | Yes | No support planned» (`FU` §1).
- **La base primero se sostiene de dos maneras oficiales** (ML/ef/core/managing-schemas/scaffolding/, abierta hoy). **Regenerar:** «An alternate approach to scaffolding once is to re-scaffold every time the database changes. This will overwrite any previously scaffolded code», con `--force`; por eso «it is best not to modify it directly, but instead rely on partial classes and methods», y nombra `OnModelCreatingPartial`. **A mano:** «Manually update the entity types and EF configuration when the database changes. For example, if a new column is added to a table, then add a property for the column to the mapped entity type»; su dificultad, «a process to make sure that database changes are recorded or detected». Las plantillas T4 sólo se nombran.
- **El camino mixto.** Microsoft no le pone nombre («camino mixto» es de esta guía, y se dice); es la otra salida de «Scaffold once only»: «Switch to using EF Core database migrations, and use the entity types and EF model configuration as the source of truth, using migrations to drive the schema». Su antecedente con nombre es Code First a una base existente, de EF6.
- **La línea base tiene dos formas oficiales.** (A) Vaciar la primera migración: «remove all code from the `Up` and `Down` methods of the scaffolded migration» (`FU` §1, página de portar desde EF6). (B) Dejarla entera y anotarla: «Insert a single row into the migrations history, to record that the first migration has already been applied, since your tables are already there», con «existing databases must have the replacement migration recorded without executing schema operations that have already been applied. Test both paths before deployment» (ML/ef/core/managing-schemas/migrations/managing, «Resetting all migrations», actualizada 2026-12-14). **Se enseña la B:** E4 pide levantar desde cero, y con la A una base nueva queda sin tablas (deducción, no medida). La B viene del reinicio de migraciones, no del *scaffold*: que sirve igual lo mide el ejemplo.
- **Qué lee el *scaffold*.** «By default, all tables and views in the database schema are scaffolded into entity types» y «It reads information about tables, columns, constraints, and indexes» (misma página). No nombra funciones ni procedimientos: que no los lea es una lectura por omisión, y lo mide EJ-N2.19.

| | La clase primero | La base primero | El camino mixto |
| --- | --- | --- | --- |
| Fuente de verdad | El modelo | El esquema de la base | La base hasta la línea base; después, el modelo |
| Orden | Clase → `migrations add` → leer → `database update` | Cambia la base → `scaffold --force` y compilar, o la propiedad a mano | *Scaffold* una vez, en el proyecto → primera migración → anotada en la base existente → clase primero |
| Qué se pierde | Nada del modelo; lo que EF no genera va a mano en la migración | Regenerando: lo que la base no guarda (tabla de T-N2.8.2), lo editado en lo generado y el historial. A mano: nada avisa del cambio | Lo que el *scaffold* no leyó: falta en la primera migración y una base nueva sale distinta (en EJ-N2.16 no leyó `CK_Tramos_Superficie`, `L4306`; las funciones y los procedimientos, a medir) |
| Cuándo conviene | El equipo es dueño del esquema: el caso | El esquema es de otro y la aplicación lo sigue | Se hereda una base con datos y el equipo pasa a ser su dueño |
| Escenario | E1 (C4) y E4 | E3 (qué cambió en la base que también escribe QGIS) y E7 | **E7**, donde T-N2.8.2 ya la cuelga (`L4235`: «si el organismo entrega una base existente», C5); E4 como comprobación. Sin escenario nuevo |

Model First va en un párrafo de T-N2.8.4, sin ejemplo.

## 3. Las filas del temario

**Tres temas nuevos, ninguna unidad nueva.** `T-N2.7.6`, `T-N2.8.4`, `T-N2.8.5` y `EJ-N2.19` dan 0 con `grep -c` en el temario, en las fuentes de redacción y en `origin/main`.

- **T-N2.7.6,** en el cierre de U-N2.7, después de T-N2.7.5 (aprobado).
- **T-N2.8.4 y T-N2.8.5,** en U-N2.8, después de T-N2.8.3. No en U-N2.3: comparar pide el *scaffold* y la CLI, que se leen después (temario L711); la ficha de U-N2.8 ya dice «reconstruir el modelo de una base existente»; y «U-N2.3 sigue dueña de las migraciones» (L776). El título de U-N2.8 no cambia.

La marca lleva un motivo didáctico, porque `00-Temario/README.md` copia su paréntesis (L96); D63 queda en el control de cambios y no en la fila.

```
| T-N2.7.6 SQL propio desde EF Core: consultas, funciones y procedimientos | `FromSql` sobre un `DbSet`, `SqlQuery` para un tipo sin mapear y `ExecuteSql` para una orden sin filas; el texto interpolado viaja como parámetro y el armado a mano no (`MS-SQLQ`). `CALL` a un procedimiento de PostgreSQL dentro de la transacción del contexto; una función que devuelve filas, leída con una entidad sin clave (`MS-KEYLESS`); una función mapeada con `HasDbFunction` para LINQ (`MS-UDF`); los parámetros de salida. SQL Server (`EXEC`, `OUTPUT`), en un recuadro, sólo de fuente · no es el camino por omisión: la regla del dominio vive en el código (T-N1.4.1), y en la base queda escondida; tampoco es el DAO de U-N2.9: la conexión y la transacción son las del contexto | ¿Cómo llamo desde EF Core a un procedimiento o a una función de la base, sin que un dato de afuera se vuelva SQL y sin partir la transacción? | esencial (quien viene de procedimientos almacenados los sigue llamando, ahora desde el contexto) |
| T-N2.8.4 Tres estrategias para el esquema | Quién es la fuente de verdad: «decide whether your EF Core model or the database schema is the source of truth» (`MS-SCH`). La clase primero: migraciones (U-N2.3). La base primero: la orden del *scaffold* y sus dos maneras de seguir a la base, regenerar con `--force` o agregar la propiedad a mano (`MS-SCAF`). El camino mixto: la base se lee una vez y desde ahí manda el modelo (T-N2.8.5). Model First, el diseñador de EF6, es el antecedente que EF Core no tiene (`MS-EF6`) · no se mezclan dos sobre las mismas tablas; `EnsureCreated` no es una cuarta (T-N2.3.3). En el caso manda la clase | ¿Quién manda en el esquema, la clase o la base, y qué hago cuando cambia el otro lado? | esencial (sin saber quién manda no se decide entre migrar y regenerar) |
| T-N2.8.5 De una base existente a migraciones: la línea base | «Switch to using EF Core database migrations» (`MS-SCAF`): el *scaffold* dentro del proyecto, la primera migración y su anotación en la base que ya tiene las tablas, «to record that the first migration has already been applied»; una base nueva la ejecuta entera: «Test both paths before deployment» (`MS-MIGM`). Lo que el *scaffold* no leyó (una función, un procedimiento) vuelve con `migrationBuilder.Sql` · no es volver al *scaffold* después de la línea base; vaciar `Up` y `Down` también es oficial (`MS-PORT`), y deja sin tablas a una base nueva | ¿Cómo empiezo a migrar una base que ya existe y tiene datos, sin recrearla? | complementario (el Plan no parte de una base existente) |
```

**Filas de unidad.** U-N2.7: el objetivo suma «llamar a un procedimiento y a una función de la base desde el contexto»; ejemplos, EJ-N2.17. U-N2.8 (`TEM:L737`): la segunda celda pasa de `A · E1, E4 · C1, C3` a `A · E1, E3, E4, E7 · C1, C3, C5`; el objetivo suma «decir quién manda en el esquema y llevar una base existente a migraciones»; marca «T-N2.8.1 y T-N2.8.4 esencial; T-N2.8.5 complementario; T-N2.8.2 y .3, opcional»; ejemplos, EJ-N2.16 y EJ-N2.19 (AC). U-N2.3 y U-N2.9: sin cambio. `TEM:L513` no cambia: T-N2.8.2 sigue opcional, porque T-N2.8.4 lleva el ciclo entero (§4).

**La ruta de los pasantes (`TEM:L472` y `L476`).**
- L472, el tramo que cambia: «U-N2.2 → cierre de U-N2.7 (sin TPT ni TPC; con T-N2.7.6) → U-N2.3 con T-N2.8.1 y, al cerrarla, T-N2.8.4 → U-N2.4»; el resto de la celda, igual.
- L476, la última oración pasa a: «U-N2.9 (opcional) no entra en la ruta (`ENM-D` D15); T-N2.7.6 corre el procedimiento de la variante D de EJ-N2.17, que recibe hecho, sin leer T-N2.9.3. Con T-N2.7.6 y T-N2.8.4 esenciales (2.2), T6–T7 suma de 3,5 a 5,5 h estimadas, y su tope de 51 h no se volvió a medir: SIN VERIFICAR.»
- **Las horas, estimadas y no medidas:** T-N2.7.6, de 2 a 3 h; T-N2.8.4, de 1,5 a 2,5 h (lectura, más correr las variantes nuevas de EJ-N2.17 y los pasos 1 a 3 de EJ-N2.19). Nadie las midió con un lector. Si el tope de 51 h se mueve, lo decide quien pidió (§8).

**Además:** L776 (guías y ejemplos; aún dice «tres variantes» de EJ-N2.17), L1520 (ejemplos, 202 → 203), el anexo (L1544 y L782-L788: 13 → 15 filas, las dos compiladas en EJ-N2.15), L390 y el control de cambios (con D63).

**Cuentas.** Hoy, por ids únicos: 98 unidades y 344 temas; guía 1, 124 (N2, 31). **Quedan 98 y 347; guía 1, 127 (N2, 34).**

## 4. Cada tema

Siete partes, como los vecinos: 1 resumen ejecutivo; 2 definición; 3 escenarios; 4 ejemplos; 5 preguntas guía; 6 criterios; 7 anexo y fuentes.

**T-N2.7.6.**
- **1.** Pide T-N2.1.3 y T-N2.7.2. La transacción explícita está en T-N2.1.3 como párrafo opcional (`U-N2.1.md` L902 de las fuentes de redacción): el bloque (c) la muestra entera y no la da por sabida. El procedimiento se da hecho, con remisión hacia adelante a T-N2.9.3 (precedente: `dotnet ef` en U-N2.3, `L3220`).
- **2.** Cuatro bloques: (a) qué método para qué (`FromSql`, `SqlQuery`, `ExecuteSql`; `FU` §2); (b) por qué `$"…{codigo}"` se parametriza y `"…" + codigo` no, y aquí se explican las `…Raw` que la guía ya usa; (c) el `CALL` entra en la transacción si se abre antes: «this method does not start a transaction. To use this method with a transaction, first call BeginTransaction» (`FU` §5), y si el procedimiento no confirma por dentro (`L7462`; `FU` §5: «the called procedure cannot execute transaction control statements»); (d) leer una función: la entidad sin clave, que no se sigue ni se guarda, y `HasDbFunction`.
- **El criterio entre `SqlQuery<T>` y la entidad sin clave** (bloque d). El tipo sin mapear no está en el modelo: sirve para una lectura suelta, y sus tipos «don't have keys defined and cannot have relationships» (ML/ef/core/querying/sql-queries, cita de la refutación). La entidad sin clave sí está en el modelo: lleva configuración y se compone con LINQ, y a cambio hay que cuidar la migración (abajo).
- **3.** E2, el alta por el procedimiento; E3, QGIS no pasa por el `CALL` (`L7478`); E4, el procedimiento y la función los crea una migración con `migrationBuilder.Sql` («Stored procedures», «Functions», en `MS-MIGM`): corre en EJ-N2.19, paso 8, y en las filas 14 y 15 de EJ-N2.15 (en EJ-N2.17 van en `esquema.sql`, que no tiene migraciones); E7, la base heredada los trae y el *scaffold* no los lee (EJ-N2.19).
- **4.** EJ-N2.17 (§5). **5.** Entre otras: ¿qué queda si el `CALL` falla después de un `SaveChangesAsync` sin transacción?; ¿qué cree el contexto después de un fallo que la base deshizo?; ¿qué regla quedó dos veces?
- **6.** Malo: SQL armado con `+` y un dato de afuera; `CALL` y `SaveChangesAsync` sin transacción común; una regla nueva en un procedimiento. **No es malo, y se dice:** el texto con constantes de la prueba de `P2:L2097`, que no recibe nada de afuera; allí va una remisión a este tema.
- **7.** La tabla «objeto de la base → cómo se llama → qué devuelve → quién lo crea», y **el recuadro de SQL Server**, rotulado «de la fuente, no corrido». Su primera línea es la diferencia que más pesa para quien viene de ahí: en SQL Server un procedimiento devuelve filas y se lee con `FromSql` y `EXECUTE`, sin componer («SQL Server doesn't allow composing over stored procedure calls… Use AsEnumerable or AsAsyncEnumerable right after FromSql», `FU` §4); en PostgreSQL «Procedures do not return a function value» (`FU` §3): lo que devuelve filas es una función, y se compone. Después, `EXEC` y `OUTPUT` (`FU` §4). **Sólo se nombra:** `ToSqlQuery`, las vistas, el mapeo de `SaveChanges` a procedimientos.

**T-N2.8.4.** Es esencial y se lee sin T-N2.8.2 (opcional): **lleva el ciclo entero de la base primero.**
- 1: pide T-N2.3.1 y T-N2.8.1 (la CLI). T-N2.8.2 queda como el detalle: qué pierde el *scaffold*, con los 14 pasos de EJ-N2.16.
- 2: ¿quién manda? (la tabla de §2); **la orden del *scaffold* y sus cuatro piezas** (la cadena fuera del código, `--no-onconfiguring`, `--force` y la clase parcial, que hoy sólo enseña T-N2.8.2); las dos maneras de seguir a la base, regenerar o a mano; ¿y la tercera? (Model First y el camino mixto).
- 3: la fila «Escenario» de §2. 4: EJ-N2.8 es la clase primero; EJ-N2.19, pasos 1 a 3, la base primero, y 4 a 8, el mixto. 6: malo, «uso las dos a la vez». 7: la tabla de decisión en blanco. **Se mantiene:** «en el caso manda la clase» es punto clave.

**T-N2.8.5.** 1: pide T-N2.8.4, T-N2.3.1 y T-N2.3.2; T-N2.8.2 ayuda y no es requisito. 2: ¿por qué falla `database update` sobre la base que ya existe? (el choque de T-N2.3.3); ¿cómo se anota la primera migración sin ejecutarla?; ¿cómo sé que una base nueva sale igual?; ¿cómo vuelve lo que el *scaffold* no leyó? 3: E7 y E4. 4: EJ-N2.19, pasos 4 a 8. 6: malo, anotar la línea base sin comparar. 7: la lista de verificación. **Se mantiene:** el antipatrón de T-N2.8.2 sigue para el proyecto del caso; aquí lo generado se adopta una vez, a sabiendas.

**Los tres «[F?]» de la versión 1, resueltos.**
- **El parámetro `INOUT` desde EF con Npgsql: SIN VERIFICAR.** Motivo: ninguna página dice cómo llega a `ExecuteSql` o a `SqlQuery`. ML/ef/core/querying/sql-queries sólo dice «construct a `DbParameter` and supply it as a parameter value» (cita de la refutación); Npgsql desaconseja los parámetros de salida («is discouraged», `FU` §3); lo oficial es de PostgreSQL: «If the procedure has any output parameters, then a result row will be returned» (`FU` §3). Lo mide P-OUT, en el orden de §5.
- **La entidad sin clave ante una migración: con fuente, y la espera de la versión 1 se invierte.** ML/ef/core/modeling/entity-types (abierta hoy; `ms.date` 2026-08-19): «EF Core can create tables for your entities via migrations»; «Mapping to a view will remove the default table mapping», y de la vista, «it will not create it automatically in a migration»; con `ToTable("AspNetUsers", t => t.ExcludeFromMigrations())`, «migrations will not create the AspNetUsers table». `ToFunction` no sirve aquí: «the function must be parameterless». La página de entidades sin clave no habla de migraciones. **Queda SIN VERIFICAR** qué genera la migración con sólo `HasNoKey()` (se espera un `CreateTable`; ninguna página lo dice letra por letra) y cuál de las salidas oficiales corre con Npgsql: lo mide la fila 14 de EJ-N2.15.
- **Que el *scaffold* lea la vista: con fuente para EF Core** («all tables and views… are scaffolded into entity types», §2), **SIN VERIFICAR para el proveedor de Npgsql** (`FU` no trae una página suya). Lo mide el paso 2 de EJ-N2.19.

**Sigue SIN VERIFICAR hasta que corra el ejemplo:** `HasDbFunction` con Npgsql (`FU` §2: los ejemplos oficiales son de SQL Server; por eso se pide la escalar, y la tabular con parámetros por `HasDbFunction` sólo se nombra); que la migración reproduzca los nombres de la base; el aviso del analizador ante `FromSqlRaw` con texto armado (EF1002, de memoria); el texto del error cuando un procedimiento confirma dentro de una transacción (`FU` §5); el parámetro de salida en SQL Server (`FU` §4: sin fuente oficial de EF Core).

## 5. Los ejemplos

**Paquetes e imágenes: los que ya están.** EF Core, `Relational` y `Design` 10.0.12; `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3; `dotnet-ef` 10.0.12 del manifiesto; `mcr.microsoft.com/dotnet/sdk:10.0.403`; `postgis/postgis:18-3.7`. No se suma ninguno.

**EJ-N2.17: pasos del programa, sin `tests/`.** Prueba con la captura de la base tras cada variante; un `tests/` diría lo mismo.
- **Cambian:** `Base/esquema.sql` (suma `bacheos_de_tramo(uuid) RETURNS TABLE`, la escalar `area_bacheada_m2(uuid)` y un procedimiento chico con `INOUT`; el de D no se toca), `Infrastructure/Ef/ContrasteDbContext.cs`, `Program.cs`, `README.md`, `SALIDA.md`. **Nuevos:** `Application/SqlPropioConEf.cs`, `Infrastructure/Ef/BacheoDeTramo.cs`. **Intactos:** `AltasConDao.cs`, `AltasConEf.cs`, `Dao/`, `Domain/`.
- **D-EF:** `BeginTransactionAsync`; un bacheo en el km 13 con `Add` y `SaveChangesAsync`; `ExecuteSqlAsync($"CALL registrar_bacheo_y_completar_tramo({…})")`; `CommitAsync`. Código libre: quedan las tres escrituras, y el tramo seguido sigue sin código hasta `ReloadAsync`. Código repetido: 23505 y «Bacheos: (ninguna fila)»; **y el contexto sigue dando por guardado el bacheo del km 13 que la base deshizo:** se imprime su estado antes y después de limpiar el seguimiento.
- **D-EF-1, el control:** lo mismo sin la transacción; queda el bacheo del km 13, a medias. Sin él la prueba no distingue: el `CALL` solo ya es atómico (variante D).
- **INY:** el valor `x' OR '1'='1` por `FromSql` interpolado (0 filas; el registro muestra el parámetro) y por `FromSqlRaw` armado (todas las filas): la falla provocada. Si el analizador avisa, el aviso es evidencia: se cita en el tema, y el método lo apaga con un `#pragma` y su comentario, para que `SALIDA.md` conserve «0 Warning(s)» (L70).
- **Q:** `SqlQuery<decimal>` con la columna `Value` (`FU` §2), sobre `area_bacheada_m2`: la variante propia del tercer método.
- **F-1:** `FromSql($"SELECT * FROM bacheos_de_tramo({id})")` sobre la entidad sin clave, con un `Where` encima y el SQL compuesto. **F-2:** `area_bacheada_m2` con `HasDbFunction`, en un `Select`.
- **P-OUT, en orden fijo:** (1) la fila que devuelve el `CALL`, leída con `SqlQuery`; (2) si no corre, un `NpgsqlParameter` con `Direction = InputOutput` en `ExecuteSqlRaw`; (3) si ninguna corre, el tema lo dice SIN VERIFICAR y remite al DAO de T-N2.9.3. La forma que no se use queda nombrada, SIN VERIFICAR.
- **`SALIDA.md`** se captura entera: las variantes nuevas en «Resultado» y una sección «SQL propio desde EF». **«Lo viejo sigue andando»:** `dotnet run --no-build --project src/EJ-N2.17.Contraste -- A B C B-1 B-2 C-1 D` da la «Salida completa» publicada, sin más diferencia que los milisegundos (`diff` tras normalizar `(Nms)`).

**EJ-N2.15: las filas 14 y 15, cada una con su contexto, su migración y su prueba** (`TEM:L1544`: «Cada fila está compilada en EJ-N2.15, y una fila sin compilar no se publica»; hoy, 13 filas y 13 pruebas).
- **Nuevos:** `Filas/` y `Migraciones/Fila14/` y `Fila15/`; dos pruebas en `FilasYMigracionesTests.cs` (15 en verde). **Cambian:** `README.md` y `SALIDA.md`, con sus dos combinaciones (10.0.12 con 10.0.3, y 10.0.16 con 10.0.4).
- **Fila 14, la entidad sin clave:** la migración crea la función con `migrationBuilder.Sql` y **no** crea una tabla para la entidad. Falla provocada: con sólo `HasNoKey()` se lee qué genera `migrations add`; después, la configuración que la deja fuera (§4). Se publica la que corra.
- **Fila 15, la función mapeada:** la función escalar creada con `migrationBuilder.Sql`, `HasDbFunction` y el SQL de un `Select` que la usa.
- **«Lo viejo sigue andando»:** `-- filas 1 … 13` da lo publicado.

**EJ-N2.19, nuevo: `EJ-N2.19-Base-Existente-Y-Linea-Base`.** No alcanza con EJ-N2.16: su base nace de migraciones propias y T-N2.8.2 cita sus 14 pasos por número. Último id: EJ-N2.18. Un proyecto de consola, `sql/base-existente.sql` (`rutas` y `tramos` en minúsculas, un `CHECK`, un índice único, una vista, **una función y un procedimiento chicos**, tres filas ILUSTRATIVAS: la base de quien viene de procedimientos) y `sql/cambio-en-la-base.sql`. Pasos de `SALIDA.md`:
1. La base existente, con `psql`: tablas, vista, función y procedimiento.
2. **La base primero:** *scaffold* dentro del proyecto, con `--no-onconfiguring` y la cadena fuera del código, como en `P2:L4347`; `grep -c '#warning'` da 0. Compila y lista los tres tramos. Se lee qué escribió para la vista y que no escribió nada para la función ni para el procedimiento.
3. **La base cambia, dos veces.** (a) Una columna nueva; `scaffold --force`; la clase la gana y `Tramo.Propio.cs` sobrevive y compila (cierra `L4327`). (b) Otra columna; la propiedad se agrega a mano; compila y lista.
4. **El cambio de estrategia:** `migrations add LineaBase`; se lee qué crea y qué le falta.
5. **Falla provocada:** `database update` contra la base existente (se espera 42P07).
6. **La línea base (forma B):** del `migrations script`, sólo la tabla del historial y el `INSERT` final; `migrations list` no deja nada pendiente.
7. **La clase primero:** una propiedad, `migrations add`, `database update`; siguen los tres tramos.
8. **Los dos caminos:** una base vacía con `database update`; `pg_dump -s` de las dos y `diff`. Muestra lo que falta, y entre ello la función y el procedimiento (**falla provocada 2**); se reponen en `LineaBase` con `migrationBuilder.Sql` y el `diff` queda vacío. Es la compuerta: una línea base incompleta pasa los pasos 1 a 7. Y es donde se juntan los dos pedidos.

Si hay que recortar: primero sale 3(b), que queda de fuente; después, del arreglo del paso 8, lo que no sea la función y el procedimiento (queda descrito, SIN VERIFICAR). Los pasos 1 a 7 y la reposición de la función, no.

**Cómo corren.** Forma pública: la de `EJ-N2.17/SALIDA.md` L12-L26, con `ej-n2-19-pg`; `psql` y `pg_dump`, con `docker exec`. **Servicio encendido:** la base, una por ejemplo (tres), sin puertos y con `--tmpfs`; se para al cerrar. **Turno (estimado, no medido):** de servicio, 1,5 CPU y 3 GB para las tres bases, 5 h en la construcción y 1 h en la revisión; de cómputo, dos SDK de 2 CPU y 4 GB. Referencia: EJ-N2.17 corrió en 7 min 24 s con restore; EJ-N2.19, de 30 a 45 min.

## 6. La cohesión

- **U-N2.3:** una frase en «Qué es» (la clase primero, una de tres → T-N2.8.4) y, en T-N2.3.3, la remisión a T-N2.8.5.
- **U-N2.1:** en `P2:L2097`, una remisión a T-N2.7.6 que dice por qué allí el texto armado se tolera (constantes de la prueba).
- **U-N2.7** (`L838`) y **U-N2.8** (`L3917`): marca, «Qué es» (U-N2.8 dice hoy «dos usos que no generan esquema»), «Qué deja», «Temas»; en U-N2.7, además, «Qué hay que saber antes».
- **T-N2.8.2:** «Qué no es» pasa a «el camino de *este* proyecto», con remisión a T-N2.8.4; `L4351` y `L4357` se conservan con «en este proyecto»; la fila E7 remite a T-N2.8.5, y `L4327`, a EJ-N2.19.
- **U-N2.9:** la ficha del ejemplo base nombra las variantes nuevas; en T-N2.9.3, D, el antipatrón de `L7676` y «lo crearía una migración» (`L7479`) remiten a T-N2.7.6 y a EJ-N2.19. La tabla de las siete no cambia.
- **Glosario,** once entradas: Base primero, Camino mixto, Clase primero, Entidad sin clave, Fuente de verdad, Función mapeada, Ingeniería inversa, Línea base, Model First, Parámetro de salida, SQL interpolado. Se amplían Procedimiento almacenado e Inyección de SQL.
- **Preguntas de consulta:** CON-9 y CON-10 (libres), con las dos preguntas literales del pedido.
- **Anexo de mapeos: suma las filas 14, «Entidad sin clave», y 15, «Función mapeada»** (dueño, T-N2.7.6), compiladas en EJ-N2.15 como las otras trece. Cambia también el trazado §5 (L344).
- **LG-01: cambia, con agente propio** (`args.lg01`). El paso 18 suma T-N2.7.6; el 20, T-N2.8.4, T-N2.8.5 y EJ-N2.19; 127 temas; versión siguiente a la 2.2.1.
- **Trazado §2: cambia.** L142 suma T-N2.7.6; L155, los otros dos; la pregunta del capítulo 20 (L152) suma «¿y quién manda en el esquema?». En §3, L297, L299 y L303.
- **`Visibilidad-Fuentes.md`: suma las filas de las fuentes nuevas** (las siglas `MS-SQLQ`, `MS-KEYLESS`, `MS-UDF`, `MS-SCH`, `MS-EF6`, `MS-SCAF`, `MS-MIGM`, `MS-PORT` y `MS-ENT`, la de `entity-types`; PostgreSQL y Npgsql), todas públicas, como hizo la ampliación de la guía 6 (L65).
- **CHANGELOG, 2.2:** «**Guía 1:** tres temas nuevos, T-N2.7.6 (SQL propio desde EF Core), T-N2.8.4 (tres estrategias para el esquema) y T-N2.8.5 (la línea base), con las variantes nuevas de EJ-N2.17, las filas 14 y 15 de EJ-N2.15 y EJ-N2.19. El anexo suma dos filas; la LG-01, tres temas; el glosario, once términos. El temario pasa a 347 temas.»
- **Visibilidad:** fuentes públicas (Microsoft Learn, PostgreSQL, Npgsql). `MSV:L7` se dice «quien viene de procedimientos almacenados», sin proyecto. Ninguna marca ni texto público nombra D63.

## 7. El póster LG-01E 1.1

| Fila | Qué se dibuja | Condición |
| --- | --- | --- |
| 14 · Entidad sin clave | La función que devuelve filas → la clase de lectura, que la migración no vuelve tabla | Firme, con lo que mida la fila 14 de EJ-N2.15 |
| 15 · Función mapeada | El método de C# → la función dentro del SQL de LINQ | Firme, con la fila 15 de EJ-N2.15 |
| 16 · Vista como entidad sin clave | Lo que el *scaffold* escribe para una vista | Por omisión, fuera: sólo entra si la 1827 la compila en EJ-N2.15 como fila 16 del anexo, y eso no está en el estimado |

Fuera: las estrategias, los parámetros y SQL Server.

## 8. Riesgos y decisiones para la presidencia

| # | Qué se decide | Por qué | ¿Se deshace fácil? |
| --- | --- | --- | --- |
| 1 | Model First, antecedente; se enseña el camino mixto, como nombre de esta guía. A quien pidió se le pregunta en la entrega si era Model First la que recordaba | §2: las fuentes confirman los hechos, no el recuerdo | Sí |
| 2 | La línea base, forma B; la A sólo se nombra | E4 pide crear desde cero | Sí |
| 3 | Dos temas en U-N2.8, sin unidad nueva ni título nuevo | Orden de lectura | Sí, antes de armar la LG-01 |
| 4 | T-N2.8.4 esencial y completo en sí mismo (lleva la orden del *scaffold*); T-N2.8.5 complementario, pide T-N2.8.4; T-N2.8.2 sigue opcional | Un esencial no puede descansar en un opcional (R1). Alternativa: subir T-N2.8.2, que toca L513 y la LG-01 y no arregla la dependencia | Sí |
| 5 | EJ-N2.19 nuevo, con una función y un procedimiento en la base heredada; EJ-N2.17 sin `tests/`, con D-EF-1 | §5; une los dos pedidos (F5) | Sí, antes de publicar |
| 6 | T-N2.7.6, esencial, usa un procedimiento de U-N2.9, opcional y posterior; L476 lo dice | El ejemplo lo fijó D62 | Costoso después |
| 7 | Las filas 14 y 15 se compilan en EJ-N2.15; EJ-N2.17 las usa | Regla literal de `TEM:L1544` (I1); ahí se mide la migración de la entidad sin clave | Sí; cuesta un constructor más |
| 8 | La ruta: L472 y L476 con el texto de §3; el tope de 51 h no se toca y queda SIN VERIFICAR, con +3,5 a 5,5 h estimadas | R2; mover el tope es de quien pidió | Sí |
| 9 | Las marcas llevan motivo didáctico; D63, sólo en el control de cambios | La tabla pública copia el paréntesis (V1) | Sí |

**Riesgos.** (a) Microsoft ya describe EF Core 11; la guía fija 10.0.12 y cita sólo lo que corre. (b) Si el *scaffold* lee el `CHECK` o no lee la vista, el paso 8 cambia de contenido, no de sentido. (c) Si la fila 14 no encuentra una configuración que deje la entidad fuera de la migración, se publica con la falla a la vista y la fila queda SIN VERIFICAR en el anexo: no entra al póster. (d) Si el pase de la 1827 no alcanza, el recorte es el de §5. (e) La 1830 pide el póster 1.0 de la 1825, y hoy `Cohesion/G1-MAP/Poster/` no existe.

## Aplicación de la refutación

| Hallazgo | Qué se hizo | Dónde |
| --- | --- | --- |
| F1 · P1 | Aplicado: la base primero, regenerada o a mano, con sus citas | §2, T-N2.8.4, paso 3(b) |
| F2 · P1 | Aplicado: fuente oficial abierta, espera invertida, y la mide la fila 14 de EJ-N2.15 | §4, §5 |
| F3 · P1 | Aplicado: orden fijo de P-OUT y salida si ninguna corre | §5 |
| R1 · P1 | Aplicado: T-N2.8.4 lleva el ciclo; T-N2.8.5 pide T-N2.8.4 | §3, §4, §8.4 |
| R2 · P1 | Aplicado: texto de L472 y L476 y horas con rango | §3, §8.8 |
| I1 · P1 | Aplicado: filas 14 y 15 en EJ-N2.15 (comprobado: 13 contextos con migración y prueba) | §5, §6, §7, §8.7 |
| V1 · P1 | Aplicado: marcas con motivo didáctico | §3, §6 |
| F5 · P1 | Aplicado: función y procedimiento en la base heredada, repuestos con `migrationBuilder.Sql` | §5 paso 8, T-N2.8.5 |
| F4, C1, C2, C3, I2, E1, E2, V2, F6, F7 · P2 | Aplicados los diez | §2; §4.6 y §6; D-EF; INY; fila de U-N2.8; variante Q; paso 2; §6; §4; recuadro |
