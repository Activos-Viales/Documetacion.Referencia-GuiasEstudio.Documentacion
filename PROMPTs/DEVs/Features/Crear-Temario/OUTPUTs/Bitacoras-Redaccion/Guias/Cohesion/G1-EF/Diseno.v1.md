# G1-EF · Diseño de la ampliación de EF Core en la guía 1 (fase 1826)

Diseñador, mié 16/12/2026 07:55 (D62, D63). `P2` = `Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md` en `origin/main` (`02be85b`). Abrí hoy tres páginas de Microsoft Learn (las tres URL de §2); `FU` es `Fuentes.md`, del verificador: sus citas no las reabrí. No corrí nada: «medido» es de las `SALIDA.md` publicadas.

## 1. La brecha

| Punto | Qué enseña hoy | Qué falta |
| --- | --- | --- |
| La clase primero | U-N2.3 entera (`P2:L3205`; T-N2.3.1 `L3226`, .2 `L3511`, .3 `L3655`, .4 `L3792`) | Nombrarla como una estrategia y decir qué es la fuente de verdad. «Code First», «Database First», «Model First» y «línea base» dan 0 líneas en `P2` |
| La base primero | T-N2.8.2 (`L4197`-`L4382`, opcional): el *scaffold* fuera del proyecto, comparado y descartado. «**Qué no es:** el camino del proyecto» (`L4217`); antipatrón `L4351`; punto clave `L4357` | El ciclo: la base cambia y las clases se regeneran. El paso 10 regenera sin que la base cambie, y la clase parcial no se compiló (SIN VERIFICAR, `L4327`) |
| La tercera | Nada. La base que llega de afuera, sólo en la fila E7 de T-N2.8.2 (`L4235`); T-N2.3.3 muestra el choque con tablas que ya están (`L3665`), sin la salida | Model First como antecedente; el camino mixto y la línea base |
| Procedimientos desde EF | Sólo por el DAO sobre Npgsql (variante D, T-N2.9.3, `L7441`, `L7462`; opcional). `ExecuteSqlRawAsync` (`L2099`, `L2123`, `L2135`) y `SqlQueryRaw` (`L7885`) se usan sin explicarlos. `migrationBuilder.Sql` sí se enseña (`L3427`, `L3836`) | `FromSql`, `SqlQuery`, `ExecuteSql`, la parametrización, el `CALL` en la transacción del contexto, funciones, entidades sin clave, `HasDbFunction` y parámetros de salida: 0 líneas |

Se respeta lo ya dicho: el esquema del caso lo manda la migración (`L4357`); el procedimiento «lo crearía una migración» (`L7479`); el antipatrón de mezclar lugares sin transacción común (`L7676`); la regla en dos lugares (`L7636`).

## 2. Las tres estrategias

**La hipótesis se confirma** (como en `FU` §1), con precisiones.

- **EF Core declara dos:** «EF Core provides two primary ways of keeping your EF Core model and database schema in sync. To choose between the two, decide whether your EF Core model or the database schema is the source of truth» (https://learn.microsoft.com/en-us/ef/core/managing-schemas/, actualizada 2024-09-26). La misma página aparta un tercer mecanismo, que no es estrategia: las «create and drop APIs», «primarily for testing, prototyping, and other scenarios where dropping the database is acceptable» (T-N2.3.3).
- **La que quien pidió recuerda es Model First, de EF6:** «Use **Model First** to define your model using boxes and lines and then generate a database», junto a «**Database First**» y a Code First con base nueva o existente: «4 different workflows»; el diseñador guarda el modelo «as XML in a file with the EDMX extension» (https://learn.microsoft.com/en-us/ef/ef6/modeling/, actualizada 2025-02-03). EF Core no lo tiene: «Graphical model editor | Yes | No support planned» (`FU` §1).
- **La tercera que sirve en EF Core es el camino mixto.** Microsoft no le pone nombre («camino mixto» es de esta guía, y se dice); lo describe en la página del *scaffold*, «Scaffold once only»: «Switch to using EF Core database migrations, and use the entity types and EF model configuration as the source of truth» (`FU` §1). Su antecedente con nombre es Code First a una base existente, de EF6.
- **La línea base tiene dos formas oficiales.** (A) Vaciar la primera migración: «remove all code from the `Up` and `Down` methods of the scaffolded migration» (`FU` §1, página de portar desde EF6). (B) Dejarla entera y anotarla: «Insert a single row into the migrations history, to record that the first migration has already been applied, since your tables are already there», con «existing databases must have the replacement migration recorded without executing schema operations that have already been applied. Test both paths before deployment» (https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/managing, «Resetting all migrations», actualizada 2026-12-14). **Se enseña la B:** E4 pide levantar desde cero, y con la A una base nueva queda sin tablas (deducción, no medida). La B viene del reinicio de migraciones, no del *scaffold*: que sirve igual lo mide el ejemplo.

| | La clase primero | La base primero | El camino mixto |
| --- | --- | --- | --- |
| Fuente de verdad | El modelo | El esquema de la base | La base hasta la línea base; después, el modelo |
| Orden | Clase → `migrations add` → leer → `database update` | Cambia la base → `scaffold --force` → compilar | *Scaffold* una vez, en el proyecto → primera migración → anotada en la base existente → clase primero |
| Qué se pierde | Nada del modelo; lo que EF no genera va a mano en la migración | Lo que la base no guarda (tabla de T-N2.8.2), lo editado en lo generado y el historial | Lo que el *scaffold* no leyó: falta en la primera migración y una base nueva sale distinta (en EJ-N2.16 no leyó `CK_Tramos_Superficie`, `L4306`) |
| Cuándo conviene | El equipo es dueño del esquema: el caso | El esquema es de otro y la aplicación lo sigue | Se hereda una base con datos y el equipo pasa a ser su dueño |
| Escenario | E1 (C4) y E4 | E3 (qué cambió en la base que también escribe QGIS) y E7 | **E7**, donde T-N2.8.2 ya la cuelga (`L4235`: «si el organismo entrega una base existente», C5); E4 como comprobación. Sin escenario nuevo |

Model First va en un párrafo de T-N2.8.4, sin ejemplo.

## 3. Las filas del temario

**Tres temas nuevos, ninguna unidad nueva.** `T-N2.7.6`, `T-N2.8.4`, `T-N2.8.5` y `EJ-N2.19` dan 0 con `grep -c` en el temario, en las fuentes de redacción y en `origin/main`.

- **T-N2.7.6,** en el cierre de U-N2.7, después de T-N2.7.5 (aprobado).
- **T-N2.8.4 y T-N2.8.5,** en U-N2.8, después de T-N2.8.3. No en U-N2.3: comparar pide el *scaffold* y la CLI, que se leen después (temario L711); la ficha de U-N2.8 ya dice «reconstruir el modelo de una base existente»; y «U-N2.3 sigue dueña de las migraciones» (L776). El título de U-N2.8 no cambia.

```
| T-N2.7.6 SQL propio desde EF Core: consultas, funciones y procedimientos | `FromSql` sobre un `DbSet`, `SqlQuery` para un tipo sin mapear y `ExecuteSql` para una orden sin filas; el texto interpolado viaja como parámetro y el armado a mano no (`MS-SQLQ`). `CALL` a un procedimiento de PostgreSQL dentro de la transacción del contexto; una función que devuelve filas, leída con una entidad sin clave (`MS-KEYLESS`); una función mapeada con `HasDbFunction` para LINQ (`MS-UDF`); los parámetros de salida. SQL Server (`EXEC`, `OUTPUT`), en un recuadro, sólo de fuente · no es el camino por omisión: la regla del dominio vive en el código (T-N1.4.1), y en la base queda escondida; tampoco es el DAO de U-N2.9: la conexión y la transacción son las del contexto | ¿Cómo llamo desde EF Core a un procedimiento o a una función de la base, sin que un dato de afuera se vuelva SQL y sin partir la transacción? | esencial (pedido de quien pidió, D63) |
| T-N2.8.4 Tres estrategias para el esquema | Quién es la fuente de verdad: «decide whether your EF Core model or the database schema is the source of truth» (`MS-SCH`). La clase primero: migraciones (U-N2.3). La base primero: el *scaffold* regenera las clases cuando la base cambia (T-N2.8.2). El camino mixto: la base se lee una vez y desde ahí manda el modelo (T-N2.8.5). Model First, el diseñador de EF6, es el antecedente que EF Core no tiene (`MS-EF6`) · no se mezclan dos sobre las mismas tablas; `EnsureCreated` no es una cuarta (T-N2.3.3). En el caso manda la clase | ¿Quién manda en el esquema, la clase o la base, y qué hago cuando cambia el otro lado? | esencial (pedido de quien pidió, D63) |
| T-N2.8.5 De una base existente a migraciones: la línea base | «Switch to using EF Core database migrations» (`MS-SCAF`): el *scaffold* dentro del proyecto, la primera migración y su anotación en la base que ya tiene las tablas, «to record that the first migration has already been applied»; una base nueva la ejecuta entera: «Test both paths before deployment» (`MS-MIGM`) · no es volver al *scaffold* después de la línea base; vaciar `Up` y `Down` también es oficial (`MS-PORT`), y deja sin tablas a una base nueva | ¿Cómo empiezo a migrar una base que ya existe y tiene datos, sin recrearla? | complementario (el Plan no parte de una base existente) |
```

**Filas de unidad.** U-N2.7: el objetivo suma «llamar a un procedimiento y a una función de la base desde el contexto»; ejemplos, EJ-N2.17. U-N2.8: escenarios `E1, E4, E7`; el objetivo suma «decir quién manda en el esquema y llevar una base existente a migraciones»; marca «T-N2.8.1 y T-N2.8.4 esencial; T-N2.8.5 complementario; T-N2.8.2 y .3, opcional»; ejemplos, EJ-N2.19 (AC). U-N2.3 y U-N2.9: sin cambio. **Además:** L776 (guías y ejemplos; aún dice «tres variantes» de EJ-N2.17), L1520 (ejemplos, 202 → 203), el anexo (L1544 y L782-L788: 13 → 15 filas), L390 y el control de cambios.

**Cuentas.** Hoy, por ids únicos: 98 unidades y 344 temas; guía 1, 124 (N2, 31). **Quedan 98 y 347; guía 1, 127 (N2, 34).** Las horas de T6–T7 (L472) no se vuelven a medir: SIN VERIFICAR, como L476.

## 4. Cada tema

Siete partes, como los vecinos: 1 resumen ejecutivo; 2 definición; 3 escenarios; 4 ejemplos; 5 preguntas guía; 6 criterios; 7 anexo y fuentes.

**T-N2.7.6.**
- **1.** Pide T-N2.1.3 y T-N2.7.2. El procedimiento se da hecho, con remisión hacia adelante a T-N2.9.3 (precedente: `dotnet ef` en U-N2.3, `L3220`).
- **2.** Cuatro bloques: (a) qué método para qué (`FromSql`, `SqlQuery`, `ExecuteSql`; `FU` §2); (b) por qué `$"…{codigo}"` se parametriza y `"…" + codigo` no, y aquí se explican las `…Raw` que la guía ya usa; (c) el `CALL` entra en la transacción si se abre antes: «this method does not start a transaction. To use this method with a transaction, first call BeginTransaction» (`FU` §5), y si el procedimiento no confirma por dentro (`L7462`); (d) leer una función: la entidad sin clave, que no se sigue ni se guarda, y `HasDbFunction`.
- **3.** E2, el alta por el procedimiento; E3, QGIS no pasa por el `CALL` (`L7478`); E4, el procedimiento y la función los crea una migración con `migrationBuilder.Sql` («Stored procedures», «Functions», en `MS-MIGM`; en EJ-N2.17 van en `esquema.sql`, que no tiene migraciones); E7, la base heredada los trae.
- **4.** EJ-N2.17 (§5). **5.** Entre otras: ¿qué queda si el `CALL` falla después de un `SaveChangesAsync` sin transacción?; ¿qué regla quedó dos veces?
- **6.** Malo: SQL armado con `+`; `CALL` y `SaveChangesAsync` sin transacción común; una regla nueva en un procedimiento.
- **7.** La tabla «objeto de la base → cómo se llama → qué devuelve → quién lo crea», y **el recuadro de SQL Server** (`EXEC`, `OUTPUT`; `FU` §4), rotulado «de la fuente, no corrido». **Sólo se nombra:** `ToSqlQuery`, las vistas, el mapeo de `SaveChanges` a procedimientos.

**T-N2.8.4.** 1: pide T-N2.3.1; T-N2.8.2 ayuda y no es requisito (la base primero se define aquí, con su cita). 2: ¿quién manda? (la tabla de §2); ¿y la tercera? (Model First y el camino mixto). 3: la fila «Escenario» de §2. 4: EJ-N2.8 es la clase primero; EJ-N2.19, pasos 1 a 3, la base primero, y 4 a 8, el mixto. 6: malo, «uso las dos a la vez». 7: la tabla de decisión en blanco. **Se mantiene:** «en el caso manda la clase» es punto clave.

**T-N2.8.5.** 1: pide T-N2.8.2, T-N2.3.1 y T-N2.3.2. 2: ¿por qué falla `database update` sobre la base que ya existe? (el choque de T-N2.3.3); ¿cómo se anota la primera migración sin ejecutarla?; ¿cómo sé que una base nueva sale igual? 3: E7 y E4. 4: EJ-N2.19, pasos 4 a 8. 6: malo, anotar la línea base sin comparar. 7: la lista de verificación. **Se mantiene:** el antipatrón de T-N2.8.2 sigue para el proyecto del caso; aquí lo generado se adopta una vez, a sabiendas.

**SIN VERIFICAR hasta que corra el ejemplo:** el parámetro `INOUT` desde EF con Npgsql [F?]; `HasDbFunction` con una función tabular en Npgsql (por eso se pide escalar); que la entidad sin clave no genere tabla en una migración [F?]; que el *scaffold* de Npgsql lea la vista [F?] y que la migración reproduzca los nombres de la base; el parámetro de salida en SQL Server (`FU` §4: sin fuente oficial).

## 5. Los ejemplos

**Paquetes e imágenes: los que ya están.** EF Core, `Relational` y `Design` 10.0.12; `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3; `dotnet-ef` 10.0.12 del manifiesto; `mcr.microsoft.com/dotnet/sdk:10.0.403`; `postgis/postgis:18-3.7`. No se suma ninguno.

**EJ-N2.17: pasos del programa, sin `tests/`.** Prueba con la captura de la base tras cada variante; un `tests/` diría lo mismo.
- **Cambian:** `Base/esquema.sql` (suma `bacheos_de_tramo(uuid) RETURNS TABLE`, la escalar `area_bacheada_m2(uuid)` y un procedimiento chico con `INOUT`; el de D no se toca), `Infrastructure/Ef/ContrasteDbContext.cs`, `Program.cs`, `README.md`, `SALIDA.md`. **Nuevos:** `Application/SqlPropioConEf.cs`, `Infrastructure/Ef/BacheoDeTramo.cs`. **Intactos:** `AltasConDao.cs`, `AltasConEf.cs`, `Dao/`, `Domain/`.
- **D-EF:** `BeginTransactionAsync`; un bacheo en el km 13 con `Add` y `SaveChangesAsync`; `ExecuteSqlAsync($"CALL registrar_bacheo_y_completar_tramo({…})")`; `CommitAsync`. Código libre: quedan las tres escrituras, y el tramo seguido sigue sin código hasta `ReloadAsync`. Código repetido: 23505 y «Bacheos: (ninguna fila)».
- **D-EF-1, el control:** lo mismo sin la transacción; queda el bacheo del km 13, a medias. Sin él la prueba no distingue: el `CALL` solo ya es atómico (variante D).
- **INY:** el valor `x' OR '1'='1` por `FromSql` interpolado (0 filas; el registro muestra el parámetro) y por `FromSqlRaw` armado (todas las filas): la falla provocada.
- **F-1:** `FromSql($"SELECT * FROM bacheos_de_tramo({id})")` sobre la entidad sin clave, con un `Where` encima y el SQL compuesto. **F-2:** `area_bacheada_m2` con `HasDbFunction`, en un `Select`. **P-OUT:** la forma que corra (un `NpgsqlParameter` `InputOutput` o la fila que devuelve el `CALL`, `FU` §3); la otra, SIN VERIFICAR.
- **`SALIDA.md`** se captura entera: las variantes nuevas en «Resultado» y una sección «SQL propio desde EF». **«Lo viejo sigue andando»:** `dotnet run --no-build --project src/EJ-N2.17.Contraste -- A B C B-1 B-2 C-1 D` da la «Salida completa» publicada, sin más diferencia que los milisegundos (`diff` tras normalizar `(Nms)`).

**EJ-N2.19, nuevo: `EJ-N2.19-Base-Existente-Y-Linea-Base`.** No alcanza con EJ-N2.16: su base nace de migraciones propias y T-N2.8.2 cita sus 14 pasos por número. Último id: EJ-N2.18. Un proyecto de consola, `sql/base-existente.sql` (`rutas` y `tramos` en minúsculas, un `CHECK`, un índice único, una vista, tres filas ILUSTRATIVAS) y `sql/cambio-en-la-base.sql`. Pasos de `SALIDA.md`:
1. La base existente, con `psql`.
2. **La base primero:** *scaffold* dentro del proyecto; compila y lista los tres tramos.
3. **La base cambia:** una columna nueva; `scaffold --force`; la clase la gana y `Tramo.Propio.cs` sobrevive y compila (cierra `L4327`).
4. **El cambio de estrategia:** `migrations add LineaBase`; se lee qué crea y qué le falta.
5. **Falla provocada:** `database update` contra la base existente (se espera 42P07).
6. **La línea base (forma B):** del `migrations script`, sólo la tabla del historial y el `INSERT` final; `migrations list` no deja nada pendiente.
7. **La clase primero:** una propiedad, `migrations add`, `database update`; siguen los tres tramos.
8. **Los dos caminos:** una base vacía con `database update`; `pg_dump -s` de las dos y `diff`. Muestra lo que falta (**falla provocada 2**); se agrega a mano en `LineaBase` y el `diff` queda vacío. Es la compuerta: una línea base incompleta pasa los pasos 1 a 7.

Si hay que recortar, sale el arreglo del paso 8 (queda descrito, SIN VERIFICAR); los pasos 1 a 7, no.

**Cómo corren.** Forma pública: la de `EJ-N2.17/SALIDA.md` L12-L26, con `ej-n2-19-pg`; `psql` y `pg_dump`, con `docker exec`. **Servicio encendido:** la base, una por ejemplo, sin puertos y con `--tmpfs`; se para al cerrar. **Turno (estimado, no medido):** de servicio, 1 CPU y 2 GB para las dos bases, 4 h en la construcción y 1 h en la revisión; de cómputo, dos SDK de 2 CPU y 4 GB. Referencia: EJ-N2.17 corrió en 7 min 24 s con restore; EJ-N2.19, de 30 a 45 min.

## 6. La cohesión

- **U-N2.3:** una frase en «Qué es» (la clase primero, una de tres → T-N2.8.4) y, en T-N2.3.3, la remisión a T-N2.8.5.
- **U-N2.7** (`L838`) y **U-N2.8** (`L3917`): marca, «Qué es» (U-N2.8 dice hoy «dos usos que no generan esquema»), «Qué deja», «Temas»; en U-N2.7, además, «Qué hay que saber antes».
- **T-N2.8.2:** «Qué no es» pasa a «el camino de *este* proyecto», con remisión a T-N2.8.4; `L4351` y `L4357` se conservan con «en este proyecto»; la fila E7 remite a T-N2.8.5, y `L4327`, a EJ-N2.19.
- **U-N2.9:** la ficha del ejemplo base nombra las variantes nuevas; en T-N2.9.3, D y el antipatrón de `L7676` remiten a T-N2.7.6. La tabla de las siete no cambia.
- **Glosario,** once entradas: Base primero, Camino mixto, Clase primero, Entidad sin clave, Fuente de verdad, Función mapeada, Ingeniería inversa, Línea base, Model First, Parámetro de salida, SQL interpolado. Se amplían Procedimiento almacenado e Inyección de SQL.
- **Preguntas de consulta:** CON-9 y CON-10 (libres), con las dos preguntas literales del pedido.
- **Anexo de mapeos: suma las filas 14, «Entidad sin clave», y 15, «Función mapeada»** (dueño, T-N2.7.6). Corren en EJ-N2.17, no en EJ-N2.15, y el anexo lo dice. Cambia también el trazado §5 (L344).
- **LG-01: cambia, con agente propio.** El paso 18 suma T-N2.7.6; el 20, T-N2.8.4, T-N2.8.5 y EJ-N2.19; 127 temas; versión siguiente a la 2.2.1.
- **Trazado §2: cambia.** L142 suma T-N2.7.6; L155, los otros dos; la pregunta del capítulo 20 (L152) suma «¿y quién manda en el esquema?». En §3, L297, L299 y L303.
- **CHANGELOG, 2.2:** «**Guía 1:** tres temas nuevos, T-N2.7.6 (SQL propio desde EF Core), T-N2.8.4 (tres estrategias para el esquema) y T-N2.8.5 (la línea base), con las variantes nuevas de EJ-N2.17 y con EJ-N2.19. El anexo suma dos filas; la LG-01, tres temas; el glosario, once términos. El temario pasa a 347 temas.»
- **Visibilidad:** fuentes públicas (Microsoft Learn, PostgreSQL, Npgsql). `MSV:L7` se dice «quien viene de procedimientos almacenados», sin proyecto.

## 7. El póster LG-01E 1.1

| Fila | Qué se dibuja | Condición |
| --- | --- | --- |
| 14 · Entidad sin clave | La función que devuelve filas → la clase de lectura | Firme |
| 15 · Función mapeada | El método de C# → la función dentro del SQL de LINQ | Firme |
| 16 · Vista como entidad sin clave | Lo que el *scaffold* escribe para una vista | Sólo si EJ-N2.19 lo mide y el anexo suma la fila |

Fuera: las estrategias, los parámetros y SQL Server.

## 8. Riesgos y decisiones para la presidencia

| # | Qué se decide | Por qué | ¿Se deshace fácil? |
| --- | --- | --- | --- |
| 1 | Model First, antecedente; se enseña el camino mixto, como nombre de esta guía | §2 | Sí |
| 2 | La línea base, forma B; la A sólo se nombra | E4 pide crear desde cero | Sí |
| 3 | Dos temas en U-N2.8, sin unidad nueva ni título nuevo | Orden de lectura | Sí, antes de armar la LG-01 |
| 4 | T-N2.8.4 esencial, T-N2.8.5 complementario, T-N2.8.2 sigue opcional | Alternativa: T-N2.8.2 a complementario (toca L513 y la LG-01) | Sí |
| 5 | EJ-N2.19 nuevo; EJ-N2.17 sin `tests/`, con D-EF-1 | §5 | Sí, antes de publicar |
| 6 | T-N2.7.6, esencial, usa un procedimiento de U-N2.9, opcional y posterior | El ejemplo lo fijó D62 | Costoso después |
| 7 | Las filas 14 y 15 corren en EJ-N2.17 | Extender EJ-N2.15 no agrega prueba | Sí |

**Riesgos.** (a) Microsoft ya describe EF Core 11; la guía fija 10.0.12 y cita sólo lo que corre. (b) Si el *scaffold* lee el `CHECK` o no lee la vista, el paso 8 cambia de contenido, no de sentido. (c) Si el pase de la 1827 no alcanza, el recorte es el de §5.
