<a id="t-n2-8-5"></a>
### T-N2.8.5 De una base existente a migraciones: la línea base

Marca PPS: complementario (el Plan no parte de una base existente) · Escenarios: E7, E4 · Ejemplos: EJ-N2.19 (AC, con `SALIDA.md`; ver [T-N2.8.4](#t-n2-8-4)), pasos 4 a 8

#### 1. Resumen ejecutivo

**Qué se aprende.** A pasar una base que ya existe, con datos, de la base primero a la clase primero sin recrearla: generar la primera migración desde el código del *scaffold*, anotarla en la base existente sin ejecutarla, comprobar que una base nueva sale igual y reponer en la migración lo que el *scaffold* no leyó.

**Qué se necesita.** [T-N2.8.4](#t-n2-8-4) (las tres estrategias y la orden del *scaffold*), [T-N2.3.1](#t-n2-3-1) (la migración y su instantánea) y [T-N2.3.2](#t-n2-3-2) (el historial y el script). [T-N2.8.2](#t-n2-8-2) ayuda y no es requisito. El choque de [T-N2.3.3](#t-n2-3-3), una base con tablas y sin historial, es el punto de partida.

El camino mixto de [T-N2.8.4](#t-n2-8-4) tiene un paso difícil: el primero. La base ya tiene las tablas, y la primera migración las quiere crear. Si la base no se puede tirar (tiene datos, la usan otros), hay que decirle a EF Core que esa migración ya está aplicada, sin correrla. Ese registro es la **línea base**: el punto desde el que manda la clase. El riesgo no está en anotarla, que es una fila; está en anotar una migración que no describe la base entera, porque una base nueva creada con ella saldría distinta y nada lo avisaría. EJ-N2.19 lo provoca y lo corrige.

#### 2. Definición

**¿Por qué falla `database update` sobre la base que ya existe?**

**Respuesta: porque la base tiene las tablas y no tiene el historial: para EF Core la primera migración está pendiente, y al aplicarla intenta crear lo que ya está.**

Es el mismo choque de [T-N2.3.3](#t-n2-3-3), con otra causa: allí las tablas las creó `EnsureCreated`; aquí, otra persona, antes de EF Core. EF Core sabe qué migraciones corrieron por una tabla: «EF Core records all applied migrations in a special history table» ([Microsoft Learn, *Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/)). En la base heredada esa tabla no existe, `migrations list` marca `LineaBase (Pending)` y `database update` termina en `42P07: relation "rutas" already exists`, en el primer `CREATE TABLE` (EJ-N2.19, paso 5, `SALIDA.md:L606` y `L654`). **Qué no es:** un error de la migración. Describe bien el modelo; lo que falta es decirle a la base que ya la tiene.

**¿Cómo se anota la primera migración sin ejecutarla?**

**Respuesta: con la línea base: se crea la tabla del historial y se inserta la fila de la primera migración, sin correr su esquema.**

Resuelve empezar a migrar sin recrear la base. Microsoft lo describe en «Resetting all migrations»: después de generar la migración nueva y su script, «Insert a single row into the migrations history, to record that the first migration has already been applied, since your tables are already there. The insert SQL is the last operation in the SQL script generated above» ([Microsoft Learn, *Managing Migrations*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/managing)). La misma página fija la condición: «existing databases must have the replacement migration recorded without executing schema operations that have already been applied. Test both paths before deployment». La página habla de reiniciar las migraciones, no del *scaffold*; que sirve igual para una base heredada lo mide EJ-N2.19 (pasos 6 y 7).

Hay otra forma oficial, y esta guía no la enseña: vaciar la primera migración. En la página de portar de EF6: «You would then remove all code from the `Up` and `Down` methods of the scaffolded migration. Subsequent migrations will compare to the model when that initial migration was scaffolded» ([Microsoft Learn, *Porting from EF6 to EF Core - Porting a Code-Based Model*](https://learn.microsoft.com/en-us/ef/efcore-and-ef6/porting/port-code)). Con `Up` vacío, `database update` sobre la base existente no choca; pero una base nueva, la de E4, quedaría sin tablas (deducción: la migración vacía no crea nada; no se corrió). Por eso se anota la migración entera: **la línea base** de esta guía es la forma que deja `Up` completo y la anota.

**Qué no es:** `-IgnoreChanges`, la opción de EF6 para lo mismo; en la documentación de EF Core no aparece (búsqueda del 2026-12-16). Tampoco es volver al *scaffold*: desde la línea base el código ya no se regenera, porque manda la clase.

**¿Cómo sé que una base nueva sale igual que la heredada?**

**Respuesta: creando una base vacía con las migraciones y comparando el esquema de las dos, con `pg_dump -s` y `diff`. Es la compuerta del tema: todo lo demás sale en verde con una línea base incompleta.**

Es el «Test both paths before deployment» de la cita: la base existente, anotada, y la nueva, creada desde cero. `migrations list` sin pendientes y `has-pending-model-changes` sin cambios ([T-N2.3.3](#t-n2-3-3)) miran el modelo contra las migraciones, no contra la base: los dos dieron verde en EJ-N2.19 antes de la reposición (pasos 6 y 8d, `SALIDA.md:L710`-`L716`). Lo que falta en la base nueva lo muestra sólo la comparación de los dos esquemas (paso 8b).

**¿Cómo vuelve lo que el *scaffold* no leyó?**

**Respuesta: escrito a mano en la primera migración, con `migrationBuilder.Sql`, y deshecho en su `Down`.**

La primera migración describe el modelo, y el modelo es lo que el *scaffold* leyó. Lo que no leyó (en EJ-N2.19, la función, el procedimiento y la restricción `CHECK`; [T-N2.8.4](#t-n2-8-4), paso 2) no está en ella. Y hay algo que sí leyó y tampoco entra: la vista, que el *scaffold* escribió como entidad sin clave con `ToView`. Lo dice la página de tipos de entidad, en «View mapping»: «EF will assume that the referenced view already exists in the database, it will not create it automatically in a migration», y «Mapping to a view will remove the default table mapping» ([Microsoft Learn, *Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/entity-types)). Para todo eso, la migración acepta SQL propio: `migrationBuilder.Sql` «can be used to manage any aspect of your database, including: Stored procedures», «Functions», «Triggers» y «Views» (*Managing Migrations*, «Customize migration code»). La pieza que falta en cada base heredada se busca con la compuerta de arriba, no de memoria.

**Qué no es:** una regla para editar migraciones ya aplicadas. En EJ-N2.19 la reposición va en `LineaBase`, que ya está anotada en la base heredada; no la cambia, porque esa base ya tiene los cuatro objetos y la fila, y `migrations list` no se mueve (`SALIDA.md:L63`). Si otra base ya hubiera aplicado `LineaBase` sin la reposición, no la recibiría: en ese caso iría en una migración nueva (deducción; no se corrió).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 a E3 · No aplica | La base del caso nace de migraciones propias: no hay base heredada que anotar | — |
| E4 | La comprobación: con la línea base, otra computadora levanta la base desde cero con `database update`, y el `diff` de los esquemas dice si sale igual | C3: «el sistema levanta desde cero» |
| E5, E6 · No aplica | Son de las extensiones opcionales, sin esquema propio | — |
| E7 | Si el organismo entrega una base existente y el equipo pasa a ser su dueño, la línea base es el paso que permite seguir con migraciones sin recrearla | C5: con datos parciales, la línea base es la misma; los datos no viajan en la migración |

En C1, con B o con C, los pasos son los mismos. Con C, la tarea de la línea base no se da por terminada sin el `diff` vacío entre la base heredada y una nueva (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.19 (ver [T-N2.8.4](#t-n2-8-4)), pasos 4 a 8.** La base `tramos` llega al paso 4 con el código del *scaffold* dentro del proyecto y dos columnas que sumó la base (`ancho_m` y `observaciones`). Dónde: `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/SALIDA.md`, pasos 4 a 8e (2026-12-16, EF Core 10.0.12, Npgsql 10.0.3, PostgreSQL 18.7; revisión [EJ?]). Las tres bases viven en el mismo contenedor: `tramos`, la heredada; `tramos_nueva`, creada desde cero sin la reposición, y `tramos_nueva_2`, con ella (`SALIDA.md:L29`).

**Paso 4: la primera migración.** `dotnet ef migrations add LineaBase --project src/EJ-N2.19.LineaBase --output-dir Migrations` termina con 0 (`SALIDA.md:L501`-`L505`). Su `Up` crea `rutas` y `tramos` con los nombres de la base (`rutas_pkey`, `tramos_ruta_codigo_fkey`, `ix_tramos_codigo`, `ix_tramos_ruta_codigo`) y las dos columnas nuevas (`SALIDA.md:L527`-`L572`). Lo que no tiene: `grep` de `km_de_ruta`, `registrar_tramo`, `tramos_por_ruta`, `ck_tramos_superficie` y `Sql(` termina con 1 (`SALIDA.md:L588`-`L589`). En la instantánea, la vista va con `ToView("tramos_por_ruta")` (`SALIDA.md:L595`).

**Paso 5: la falla provocada.** Contra la base existente (`SALIDA.md:L606`-`L622`, extracto):

```text
20261216164201_LineaBase (Pending)
…
Applying migration '20261216164201_LineaBase'.
Failed executing DbCommand (1ms) [Parameters=[], CommandType='Text', CommandTimeout='30']
CREATE TABLE rutas (
    codigo character varying(6) NOT NULL,
    nombre character varying(80) NOT NULL,
    CONSTRAINT rutas_pkey PRIMARY KEY (codigo)
);
Npgsql.PostgresException (0x80004005): 42P07: relation "rutas" already exists
```

El código de salida es 1 (`SALIDA.md:L655`). Antes, `Failed executing DbCommand … FROM "__EFMigrationsHistory"` es EF Core preguntando por la tabla del historial, que todavía no existe; la orden sigue (`SALIDA.md:L64`).

**Paso 6: la línea base.** `dotnet ef migrations script` escribe el SQL completo: primero la tabla del historial, después, en una transacción, el esquema y, al final, la fila (`SALIDA.md:L659`-`L692`). Como dice la página, el `INSERT` es la última orden. De ese script se dejan sólo la tabla del historial y el `INSERT` (`SALIDA.md:L697`-`L703`):

```sql
CREATE TABLE IF NOT EXISTS "__EFMigrationsHistory" (
    "MigrationId" character varying(150) NOT NULL,
    "ProductVersion" character varying(32) NOT NULL,
    CONSTRAINT "PK___EFMigrationsHistory" PRIMARY KEY ("MigrationId")
);
INSERT INTO "__EFMigrationsHistory" ("MigrationId", "ProductVersion")
VALUES ('20261216164201_LineaBase', '10.0.12');
```

El recorte lo hizo un `awk` (la orden entera, en `SALIDA.md:L696`), y el archivo lo aplicó el programa del ejemplo con `dotnet run -- sql`, porque la imagen del SDK no trae `psql` (`SALIDA.md:L31`). Después, `migrations list` da `20261216164201_LineaBase` sin `(Pending)`, `has-pending-model-changes` responde `No changes have been made to the model since the last migration.` y el programa lista los tres tramos (`SALIDA.md:L710`-`L722`). Desde aquí manda la clase: el paso 7 agrega `FechaRelevamiento` con su migración y la aplica sobre la base heredada ([T-N2.8.4](#t-n2-8-4), parte 4).

**Paso 8a y 8b: la falla provocada 2, los dos caminos.** `database update` sobre una base vacía, `tramos_nueva`, aplica las dos migraciones (`SALIDA.md:L776`-`L783`). `pg_dump -s` de las dos bases da 170 líneas contra 132 (`SALIDA.md:L795`-`L796`), y el `diff` termina con 1. Lo que falta en la nueva, en el orden del `diff` (`SALIDA.md:L807`-`L858`, resumido por esta guía):

| Objeto de la base heredada | Por qué falta en la base nueva |
| --- | --- |
| La función `km_de_ruta` | El *scaffold* no la leyó (paso 2) |
| El procedimiento `registrar_tramo` | El *scaffold* no lo leyó (paso 2) |
| La restricción `ck_tramos_superficie` | El *scaffold* no la leyó (paso 2) |
| La vista `tramos_por_ruta` | El *scaffold* la leyó, pero una entidad con `ToView` no entra en la migración (paso 4) |

Nada más: columnas, tipos, índices, claves e historial coinciden (`SALIDA.md:L51`). `pg_dump` 18.7 escribe una línea `\restrict` y otra `\unrestrict` con una clave al azar distinta en cada volcado; el `grep -v` de la orden las saca para que el `diff` compare sólo el esquema (`SALIDA.md:L32`).

**Paso 8c: la reposición.** Al final del `Up` de `LineaBase`, a mano (`SALIDA.md:L876`-`L898`, extracto):

```csharp
// Lo que el scaffold no leyó (paso 8): sin esto, una base creada desde cero sale distinta de la heredada.
migrationBuilder.Sql("""
    ALTER TABLE tramos ADD CONSTRAINT ck_tramos_superficie CHECK (superficie IN ('asfalto', 'ripio', 'tierra'));
    """);

// … CREATE VIEW tramos_por_ruta AS …, igual que en la base heredada

migrationBuilder.Sql("""
    CREATE FUNCTION km_de_ruta(p_ruta varchar) RETURNS numeric
        LANGUAGE sql STABLE
        AS $$ SELECT coalesce(sum(km_fin - km_inicio), 0) FROM tramos WHERE ruta_codigo = p_ruta $$;
    """);

migrationBuilder.Sql("""
    CREATE PROCEDURE registrar_tramo(p_codigo varchar, p_ruta varchar, p_km_inicio numeric, p_km_fin numeric, p_superficie varchar)
        LANGUAGE sql
        AS $$ INSERT INTO tramos (codigo, ruta_codigo, km_inicio, km_fin, superficie) VALUES (p_codigo, p_ruta, p_km_inicio, p_km_fin, p_superficie) $$;
    """);
```

Y al principio del `Down`, en orden inverso, `DROP PROCEDURE`, `DROP FUNCTION` y `DROP VIEW`; la restricción cae con su tabla (`SALIDA.md:L904`-`L906`). El texto de cada objeto es el de `sql/base-existente.sql`. Compila con 0 avisos (`SALIDA.md:L913`-`L920`). Cómo se llaman desde EF Core la función y el procedimiento es de [T-N2.7.6](#t-n2-7-6).

**Paso 8d y 8e: la compuerta, en verde.** Sobre otra base vacía, `tramos_nueva_2`, `database update` aplica las dos migraciones; `has-pending-model-changes` sigue sin cambios y `migrations list` no cambió (`SALIDA.md:L936`-`L952`). El `diff` entre `tramos` y `tramos_nueva_2` queda vacío, con código 0 (`SALIDA.md:L966`-`L967`). Y la prueba de que el procedimiento y la restricción están, no sólo escritos (`SALIDA.md:L969`-`L972`):

```text
$ docker exec ej-n2-19-pg psql -U postgres -d tramos_nueva_2 -c "CALL registrar_tramo('RN99990010', 'RN9999', 10.000, 20.000, 'pavimento')"
ERROR:  new row for relation "tramos" violates check constraint "ck_tramos_superficie"
DETAIL:  Failing row contains (1, RN99990010, RN9999, 10.000, 20.000, pavimento, null, null, null).
CONTEXT:  SQL function "registrar_tramo" statement 1
```

Los avisos `An error occurred using the connection to database 'tramos_nueva'` de los pasos 8a y 8d son EF Core preguntando por una base que todavía no existe; la orden sigue (`SALIDA.md:L64`).

#### 5. Preguntas guía

- Corrés `database update` contra la base que te entregaron y responde 42P07. ¿Qué le falta a la base, y por qué no se arregla borrando la migración?
  - *Pista:* el primer bloque de [T-N2.8.5, parte 2](#t-n2-8-5) y el paso 5 de la parte 4; el mismo error, con otra causa, en [T-N2.3.3](#t-n2-3-3).
- ¿Qué dos órdenes del script de la primera migración se aplican a la base existente, y por qué no las demás?
  - *Pista:* el segundo bloque de [T-N2.8.5, parte 2](#t-n2-8-5) y el paso 6.
- `migrations list` ya no deja nada pendiente y `has-pending-model-changes` no ve cambios. ¿Alcanza para dar por terminada la línea base? ¿Qué podría faltar, y con qué lo ves?
  - *Pista:* el tercer bloque de [T-N2.8.5, parte 2](#t-n2-8-5) y los pasos 8a y 8b.
- El *scaffold* escribió una clase para la vista. ¿Por qué igual faltó en la base nueva, y dónde se repone?
  - *Pista:* el cuarto bloque de [T-N2.8.5, parte 2](#t-n2-8-5) y el paso 8c.
- ¿Cuándo no aplica? Cuando la base nace de tus migraciones, como en el caso de estudio; y cuando la base es de otro y la seguís sin ser su dueño: ahí manda la base ([T-N2.8.4](#t-n2-8-4)). Tampoco cuando la base se puede tirar: con una base vacía, la primera migración corre entera y no hay nada que anotar.
  - *Pista:* la tabla de [T-N2.8.4, parte 2](#t-n2-8-4) y la parte 3 de este tema.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Se anota la línea base y se da por terminada con `migrations list` sin pendientes | Se anota, se crea una base vacía con `database update` y el `diff` de los dos esquemas queda vacío |
| Se vacían `Up` y `Down` de la primera migración, y otra computadora levanta una base sin tablas | `Up` entero, anotado en la base existente; una base nueva lo ejecuta todo |
| Se insertan las tablas del historial a mano, con un `MigrationId` copiado de memoria | El `INSERT` sale del `migrations script`, con el nombre y la versión que escribió la herramienta |
| La función y el procedimiento de la base heredada se dan por migrados porque la base vieja los tiene | Repuestos en la primera migración con `migrationBuilder.Sql`, con su `DROP` en `Down`, y comprobados en la base nueva |
| Después de la línea base, un cambio de la base se trae con `scaffold --force` | Después de la línea base, todo cambio es una migración: manda la clase |

**Antipatrones.** Anotar la línea base sin comparar los dos esquemas; volver al *scaffold* después de la línea base; dar por migrado lo que sólo existe en la base vieja. En el proyecto del caso sigue en pie el antipatrón de [T-N2.8.2](#t-n2-8-2): aquí lo generado se adopta como modelo una vez, a sabiendas, porque el equipo pasa a ser dueño de la base.

**Puntos clave.**
- La base heredada tiene las tablas y no el historial: la primera migración choca (42P07).
- La línea base anota la primera migración sin ejecutarla: la tabla del historial y una fila, del script de la herramienta.
- La primera migración describe el modelo, no la base: lo que el *scaffold* no leyó, y la vista, faltan.
- La compuerta es el `diff` de los esquemas de la base heredada y de una nueva; lo demás sale en verde con una línea base incompleta.
- Lo que falta vuelve con `migrationBuilder.Sql` en la primera migración, y se deshace en su `Down`.

#### 7. Anexo

**Lista de verificación de la línea base**, en el orden en que se hace:

- [ ] La fuente de verdad pasó a ser la clase, y está escrito ([T-N2.8.4](#t-n2-8-4), parte 7).
- [ ] El *scaffold* está dentro del proyecto, con la cadena desde el entorno y `--no-onconfiguring`, y compila.
- [ ] La primera migración se generó y se leyó: qué tablas, columnas, claves e índices crea, y qué no tiene (funciones, procedimientos, restricciones `CHECK`, vistas, disparadores).
- [ ] Del `migrations script` se aplicaron a la base heredada sólo la tabla del historial y el `INSERT` de la primera migración.
- [ ] `migrations list` no deja nada pendiente y `has-pending-model-changes` no ve cambios.
- [ ] Una base vacía se creó con `database update`, y el `diff` de `pg_dump -s` contra la heredada (sin las líneas `\restrict` y `\unrestrict`) está leído.
- [ ] Lo que faltaba está repuesto en la primera migración con `migrationBuilder.Sql`, con su `DROP` en `Down`, y el `diff` contra otra base vacía da 0.
- [ ] Un caso que use lo repuesto corre en la base nueva (un `CALL`, una consulta a la vista o a la función).

**Fuentes.**
- Microsoft Learn, [*Managing Migrations*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/managing), secciones «Customize migration code» y «Resetting all migrations», consultada el 2026-12-16.
- Microsoft Learn, [*Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/), consultada el 2026-12-16.
- Microsoft Learn, [*Porting from EF6 to EF Core - Porting a Code-Based Model*](https://learn.microsoft.com/en-us/ef/efcore-and-ef6/porting/port-code), consultada el 2026-12-16.
- Microsoft Learn, [*Entity Types*](https://learn.microsoft.com/en-us/ef/core/modeling/entity-types), consultada el 2026-12-16.
- Microsoft Learn, [*Reverse Engineering - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/scaffolding/), sección «Scaffold once only», consultada el 2026-12-16.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` (`README.md` y `SALIDA.md`, pasos 4 a 8e, 2026-12-16; revisión [EJ?]).
