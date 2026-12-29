<a id="u-n9-2"></a>
## U-N9.2 Geometría, progresiva, SRC, KML/KMZ

Marca PPS: esencial (relevamiento con geometría); [T-N9.2.5](#t-n9-2-5), complementario, y su importación, opcional

**Qué es.** Un tramo del caso se ubica de dos maneras: por sus progresivas, los kilómetros de la ruta donde empieza y termina, y por su dibujo en el mapa, una línea con coordenadas. Esta unidad enseña a describir ese dibujo para que la base lo guarde y lo mida bien: qué forma tiene cada elemento (punto o línea) y en qué capa va, qué hacer cuando el dibujo y las progresivas no coinciden, y en qué sistema de referencia de coordenadas (SRC) están los números, que es lo que decide si el largo sale en metros o en grados. Cierra con la red que llega del sistema vigente del organismo en un archivo KMZ: cómo se abre en QGIS y cuánto costaría que la lea el propio sistema.

**Para quién.** El practicante que trabaja con la ubicación del tramo. Le sirve en tres escenarios del marco de referencia ([§2](#mr-escenarios)): E1, el alta de un tramo y su consulta de sólo lectura; E2, el alta de un bacheo sobre un tramo que ya existe; y E3, la corrección del dibujo de un tramo desde QGIS, que hace el técnico con su propia cuenta. Los contextos que cambian la respuesta, también del marco ([§3](#mr-contextos)), son C3, el alcance (el compromiso no tiene datos espaciales; la geometría llega con los Bloques 1 y 2), y C5, el estado de carga del dato (un tramo puede existir sin dibujo). T-N9.2.5 es para quien hace la prueba exploratoria del estudio de factibilidad, a cargo del perfil B (el practicante del inventario; marco de referencia, [§4](#mr-actores)) en el Bloque 2 según el Plan de Trabajo de la PPS.

**Qué deja.** La ficha de capa del tramo sintético, escrita por el lector: el tipo de geometría, el SRC en que se guarda y en el que se mide, quién lo confirma, la unidad de cada largo y la regla que relaciona progresiva y geometría, redactada para el diccionario de datos. Se comprueba con la lista de verificación de [T-N9.2.3](#t-n9-2-3): una geometría sin SRC declarado o un largo sin unidad no pasan la revisión; las cifras de la ficha tienen que coincidir con la salida de EJ-N9.2, y la ficha se defiende ante un compañero.

**Qué hay que saber antes.**
- [U-N9.1](#u-n9-1), de este complemento: qué pieza del proyecto es GIS y cuál sólo muestra.
- El glosario del caso: tramo, ruta, progresiva, y las entradas «Geometría frente a progresiva», «SRC» y «KML y KMZ» (marco de referencia, [§9](#mr-glosario)).
- La columna de geometría del tramo y el largo medido en grados y en metros: guía 1, [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->, con EJ-N2.10. Este capítulo lo usa y no lo repite.
- Docker y PostGIS en un contenedor, para correr los ejemplos: complemento de Entorno, [T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->.
- Leer SQL simple (`CREATE TABLE`, `INSERT`, `SELECT`): se da por sabido; cada orden del capítulo lleva su comentario.
- Para T-N9.2.5, además: C# básico y las cuentas por vía de la guía 1, [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->.

```mermaid
flowchart LR
  K["KMZ del sistema vigente<br/>(T-N9.2.4)"] -->|el técnico abre y pega en QGIS| G["capa tramo<br/>un tipo: línea (T-N9.2.1)"]
  K -.->|prueba exploratoria, rama aparte| C["lector en C#<br/>(T-N9.2.5)"]
  C -.-> G
  G --> S["SRC declarado<br/>largo en metros (T-N9.2.3)"]
  P["progresivas<br/>dato de negocio"] <-->|regla del diccionario (T-N9.2.2)| G
```

**Temas.** [T-N9.2.1 Geometría y tipo por capa](#t-n9-2-1) · [T-N9.2.2 Progresiva frente a geometría](#t-n9-2-2) · [T-N9.2.3 SRC](#t-n9-2-3) · [T-N9.2.4 KML y KMZ](#t-n9-2-4) · [T-N9.2.5 Leer el KMZ desde código](#t-n9-2-5)

<a id="t-n9-2-1"></a>
### T-N9.2.1 Geometría y tipo por capa

Marca PPS: esencial (relevamiento con geometría) · Escenarios: E1, E2, E3 · Ejemplos: EJ-N9.2 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir qué forma tiene en el mapa cada tipo de elemento del inventario, punto o línea, y a guardar cada tipo en su propia capa, de modo que la base rechace lo que no corresponde y que sumar un tipo nuevo no obligue a tocar los que ya están.

**Qué se necesita.** Docker con la imagen de PostGIS que fija el ejemplo (`postgis/postgis:18-3.7`), y leer SQL simple.

Hasta el compromiso, el tramo del caso es una fila con un código y dos progresivas, y el bacheo, una fila con su progresiva y su área. Con los Bloques 1 y 2 llega el dibujo: el técnico traza en QGIS la línea del tramo y ubica el bacheo como un punto. La primera decisión no es de mapas sino de modelo: cuántas formas distintas hay y dónde va cada una. El Plan de Trabajo de la PPS la toma así: cada tipo de elemento es una capa, con una sola forma. Esta sección muestra qué quiere decir eso en la base, qué rechaza la columna cuando se le manda la forma equivocada, y qué pasa con un tramo que todavía no tiene dibujo.

#### 2. Definición

**¿Qué cambia en la base si se suma un tipo de elemento?**

**Respuesta: se suma una capa, una tabla nueva con su propia columna de geometría y un solo tipo; las capas que ya existen no cambian.**

Una **capa** es un conjunto de elementos del mismo tipo que se muestran y se editan juntos; en la base, una tabla con una columna de geometría, y en QGIS, cada una de las filas de su panel de capas. Una **geometría** es la forma de un elemento en el mapa, escrita como coordenadas. Resuelve que agregar, por ejemplo, las alcantarillas no obligue a rediseñar los tramos ni los bacheos, y que QGIS muestre cada tipo con su símbolo. El Plan de Trabajo de la PPS lo dice en su modelo de datos: «Cada tipo de elemento es una capa propia en QGIS, con un solo tipo de geometría (punto o línea), de modo que sumar un tipo es sumar una capa, sin rediseñar» (Anexo C).<!-- etapa 6: FPT:L1611-L1613 --> En EJ-N9.2, sumar la alcantarilla es un `CREATE TABLE` más, y la tabla del tramo queda igual (parte 4, paso 8). **Qué no es:** una tabla única con todas las geometrías mezcladas, donde una columna diga «esto es un bache» y otra guarde cualquier forma; ahí la base no puede rechazar nada y QGIS no sabe con qué símbolo dibujar cada fila. Tampoco es la progresiva, que ubica el elemento sobre la ruta y no dice su forma ([T-N9.2.2](#t-n9-2-2)).

**¿Cómo sabe la base que en la capa de tramos sólo entran líneas?**

**Respuesta: porque la columna declara su tipo de geometría y su SRC, `geometry(LineString, 4326)`, y rechaza todo lo demás.**

El **tipo de geometría** es la forma: `Point` (un lugar), `LineString` (un recorrido, una sucesión de puntos unidos por segmentos) o `Polygon` (un área). Resuelve que el error se vea al guardar y no después, en el mapa: en EJ-N9.2, un punto en la capa de tramos y una línea en la de bacheos se rechazan con el código `22023` (parte 4, fallas F1 y F2). PostGIS anota cada columna declarada en una vista, `geometry_columns`, con su tipo y su sistema: es la lista de capas de la base (parte 4, paso «capas»). El número `4326` es el SRC, que se trata en [T-N9.2.3](#t-n9-2-3). Cómo se declara esta columna desde C#, con EF Core y NetTopologySuite, es de la guía 1, [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->. **Qué no es:** una validación de la aplicación. La regla vive en la columna, y por eso vale también para QGIS, que escribe directo en la tabla sin pasar por la API (guía 1, [T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->).

**¿Un bacheo es un punto o una línea, y quién lo decide?**

**Respuesta: lo decide el organismo, porque depende de cómo se releva cada tipo de elemento; el ejemplo dibuja el bacheo como un punto, y esa elección es ILUSTRATIVA.**

Resuelve que el modelo siga a la práctica del organismo y no a la intuición de quien programa. El Plan de Trabajo de la PPS no lo da por sabido: entre las preguntas del estudio de factibilidad está «qué tipos de elemento son puntuales y cuáles lineales» para los usuarios de carga (Anexo A.4, punto 4), y el patrón común de los elementos se valida «con el organismo en la tarea 2» (Anexo C).<!-- etapa 6: FPT:L1348-L1349; FPT:L1610 --> Un bache que ocupa 1,80 m² sigue siendo un punto si así se releva: el área es un atributo (`area_m2`), no la forma. **Qué no es:** una cuestión de tamaño ni de cómo se ve mejor en el mapa. Tampoco es una forma fija por tipo de problema: si una capa registra hallazgos, el mismo tipo puede ser un punto o una línea, como una fisura que se extiende 300 m a lo largo del camino (ILUSTRATIVO); entonces el modelo necesita dos capas, o la regla que diga cuál se usa.

**¿Qué pasa con un tramo que todavía no tiene dibujo?**

**Respuesta: sigue en la red, ubicado por sus progresivas, con la columna de geometría vacía (`NULL`) hasta que alguien lo dibuje.**

Resuelve que la red se pueda cargar antes de tener todos los dibujos: el Plan prevé que «un tramo dado de alta en el panel sin geometría también se completa desde QGIS» (Anexo C).<!-- etapa 6: FPT:L1668-L1669 --> En EJ-N9.2, `RN99990030` existe, tiene sus progresivas (12,5 a 20 km) y su largo medido es nulo (paso 4). **Qué no es:** un **tramo incompleto**. En el Plan, incompleto es el tramo al que le falta la ruta o el código, que sólo puede llegar desde QGIS; un tramo sin dibujo pero con código y ruta está completo (Plan, Anexo C, «Alta de tramos desde QGIS»; diccionario de datos del caso, `Caso-De-Estudio.md` §4.3).<!-- etapa 6: FPT:L1663-L1666 -->

Términos de apoyo: **capa**, **geometría**, **tipo de geometría** (`Point`, `LineString`, `Polygon`), **`geometry_columns`**, **SQLSTATE** (el código de cinco caracteres con que PostgreSQL informa el resultado de una orden; `00000` es «sin error» y `22023`, un valor de parámetro inválido).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | El tramo es una línea en su capa; el alta desde el panel no trae dibujo, y el tramo queda con la geometría vacía | C3: en el compromiso no hay columna de geometría; llega con el Bloque 1. C5: un tramo sin dibujo es un dato parcial, no un error |
| E2 | El bacheo es un punto en otra capa; su ubicación de negocio sigue siendo la progresiva | C3: igual que E1. La forma del bacheo (punto) es ILUSTRATIVA hasta que el organismo diga cómo se releva |
| E3 | El técnico dibuja o corrige la línea en QGIS; la columna rechaza una forma o un sistema equivocados, aunque QGIS escriba directo | C5: completar el dibujo de un tramo que no lo tenía es el caso más común de E3 |
| E4 | No aplica: levantar el sistema desde cero no depende de cuántas capas haya | — |
| E5, E6 | No aplica en este tema: lo que la cuadrilla captura en el camino y cómo se agrupa es de [U-N9.5](#u-n9-5) | — |
| E7 | Al planificar, «sumar el tipo alcantarilla» es una tarea acotada: una capa nueva, sin tocar las otras | — |

#### 4. Ejemplos concretos

**EJ-N9.2 (AC).** Demuestra tres cosas sobre la misma base: un tipo de geometría por capa (esta sección), progresiva frente a geometría ([T-N9.2.2](#t-n9-2-2)) y el largo en grados y en metros ([T-N9.2.3](#t-n9-2-3)). Precondiciones: bash, Docker Engine y la imagen `postgis/postgis:18-3.7`; no hace falta .NET. Resultado esperado: las capas declaradas con su tipo y su sistema, las medidas de los pasos 1 a 8, las fallas F1 a F3 rechazadas con `22023`, la F4 y la F5 aceptadas, y las comprobaciones de `tests/comprobar.sql` en verde. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.2-Largo-En-Metros/` del repositorio de guías (`README.md`, `src/`, `tests/`, `SALIDA.md`); corrida del 2026-12-09 con `postgis/postgis:18-3.7`, digest `sha256:d15ce495…1269` (PostgreSQL 18.7, PostGIS 3.7.0, PROJ 9.9.0), en un contenedor sin red, con Docker Engine 29.10.1.

Se corre desde la raíz del repositorio de guías; el guion levanta un solo contenedor de PostGIS, corre los cuatro archivos SQL y lo apaga:

```bash
bash Ejemplos/Complementos/Mapas/EJ-N9.2-Largo-En-Metros/correr.sh
```

Los datos son los del caso (`Caso-De-Estudio.md` §3.1): `RN99990020`, de 0 a 12,5 km; `RN99990030`, de 12,5 a 20 km; el bacheo del km 3,25, de 1,80 m². La línea de `RN99990020` es la del tramo sintético que ya usaron EJ-N6.6 y EJ-N2.10; no es una ruta real. Todo es ILUSTRATIVO. Las tablas son una versión reducida, en SQL, de las del caso: sin la superficie ni el identificador de la guía 1, para mirar la geometría sola.

**`src/capas.sql`**, las dos capas y los datos (el archivo entero):

```sql
-- EJ-N9.2 · Las capas del caso: un tipo de geometría por capa y un solo sistema de referencia.
-- Datos ILUSTRATIVOS: los códigos y progresivas son los del conjunto de ejemplo del caso; la línea es
-- inventada (no es una ruta real). El sistema de referencia del proyecto es «(dato a completar)»: aquí
-- se guarda en EPSG:4326 (WGS 84, grados) y se mide en EPSG:5348 (POSGAR 2007 / Argentina faja 6),
-- los dos como parámetro ILUSTRATIVO.

\echo '== capas.sql: la extensión y dos capas'
CREATE EXTENSION IF NOT EXISTS postgis;

-- Capa 1: el tramo es una línea. La columna dice el tipo (LineString) y el sistema (4326).
CREATE TABLE tramo (
    id              serial PRIMARY KEY,
    codigo          text NOT NULL UNIQUE,
    prog_inicio_km  numeric(8,3) NOT NULL,   -- dato de negocio: dónde empieza, en km de la ruta
    prog_fin_km     numeric(8,3) NOT NULL,
    geometria       geometry(LineString, 4326) -- dato cartográfico: puede faltar
);

-- Capa 2: el bacheo es un punto. Otro tipo de elemento, otra capa, con su propio tipo de geometría.
CREATE TABLE bacheo (
    id              serial PRIMARY KEY,
    tramo_id        int NOT NULL REFERENCES tramo(id),
    progresiva_km   numeric(8,3) NOT NULL,
    area_m2         numeric(6,2) NOT NULL,
    geometria       geometry(Point, 4326)
);

\echo '== los datos del ejemplo'
-- RN99990020: de 0 a 12,5 km según sus progresivas, con una línea dibujada.
INSERT INTO tramo (codigo, prog_inicio_km, prog_fin_km, geometria)
VALUES ('RN99990020', 0, 12.5, ST_GeomFromText('LINESTRING(-58.4 -34.6, -58.35 -34.62)', 4326));

-- RN99990030: de 12,5 a 20 km según sus progresivas, todavía sin dibujo.
INSERT INTO tramo (codigo, prog_inicio_km, prog_fin_km, geometria)
VALUES ('RN99990030', 12.5, 20, NULL);

-- El bacheo del caso: sobre RN99990020, en el km 3,25, de 1,80 m². Su punto se dibujó aparte.
INSERT INTO bacheo (tramo_id, progresiva_km, area_m2, geometria)
SELECT id, 3.25, 1.80, ST_GeomFromText('POINT(-58.387 -34.6052)', 4326)
FROM tramo WHERE codigo = 'RN99990020';

\echo '== qué capas quedaron declaradas (geometry_columns)'
SELECT f_table_name AS capa, f_geometry_column AS columna, type AS tipo, srid
FROM geometry_columns ORDER BY 1;
```

`ST_GeomFromText` arma una geometría a partir de su texto WKT (*Well-Known Text*, la forma escrita estándar: `POINT(x y)`, `LINESTRING(x1 y1, x2 y2)`) y el número de su sistema. La salida del último `SELECT` (`SALIDA.md` §5):

```text
  capa  |  columna  |    tipo    | srid 
--------+-----------+------------+------
 bacheo | geometria | POINT      | 4326
 tramo  | geometria | LINESTRING | 4326
(2 rows)
```

**Paso 4: el tramo sin dibujo**, del archivo `src/medir.sql`. Ese archivo va en fragmentos repartidos entre esta sección, [T-N9.2.2](#t-n9-2-2) y [T-N9.2.3](#t-n9-2-3), cada uno con su número de paso: juntos, del encabezado al paso 8, son el archivo entero. Su encabezado, `\pset null '(sin dato)'`, hace que `psql` muestre «(sin dato)» donde hay un `NULL`:

```sql
\echo '== 4 · el tramo sin dibujo sigue en la red: se ubica por progresivas y no tiene largo medido'
SELECT codigo, prog_inicio_km, prog_fin_km,
       geometria IS NULL                    AS sin_geometria,
       ST_Length(geometria::geography)      AS largo_del_dibujo_m
FROM tramo WHERE codigo = 'RN99990030';
```

```text
   codigo   | prog_inicio_km | prog_fin_km | sin_geometria | largo_del_dibujo_m 
------------+----------------+-------------+---------------+--------------------
 RN99990030 |         12.500 |      20.000 | t             |         (sin dato)
(1 row)
```

**Paso 8: sumar un tipo de elemento** (último fragmento de `src/medir.sql`):

```sql
\echo '== 8 · sumar un tipo de elemento es sumar una capa: la alcantarilla, como punto'
CREATE TABLE alcantarilla (
    id            serial PRIMARY KEY,
    tramo_id      int NOT NULL REFERENCES tramo(id),
    progresiva_km numeric(8,3) NOT NULL,
    geometria     geometry(Point, 4326)
);
SELECT f_table_name AS capa, f_geometry_column AS columna, type AS tipo, srid
FROM geometry_columns ORDER BY 1;
\d tramo
```

La salida muestra tres capas, y la tabla del tramo con las mismas cinco columnas que antes; lo único nuevo en ella es que la alcantarilla la referencia:

```text
     capa     |  columna  |    tipo    | srid 
--------------+-----------+------------+------
 alcantarilla | geometria | POINT      | 4326
 bacheo       | geometria | POINT      | 4326
 tramo        | geometria | LINESTRING | 4326
(3 rows)

                                         Table "public.tramo"
     Column     |           Type            | Collation | Nullable |              Default              
----------------+---------------------------+-----------+----------+-----------------------------------
 id             | integer                   |           | not null | nextval('tramo_id_seq'::regclass)
 codigo         | text                      |           | not null | 
 prog_inicio_km | numeric(8,3)              |           | not null | 
 prog_fin_km    | numeric(8,3)              |           | not null | 
 geometria      | geometry(LineString,4326) |           |          | 
Indexes:
    "tramo_pkey" PRIMARY KEY, btree (id)
    "tramo_codigo_key" UNIQUE CONSTRAINT, btree (codigo)
Referenced by:
    TABLE "alcantarilla" CONSTRAINT "alcantarilla_tramo_id_fkey" FOREIGN KEY (tramo_id) REFERENCES tramo(id)
    TABLE "bacheo" CONSTRAINT "bacheo_tramo_id_fkey" FOREIGN KEY (tramo_id) REFERENCES tramo(id)
```

**Las fallas provocadas: `src/fallas.sql`**, entero. Se corre sin cortar en el primer error, para ver cada rechazo y su código; F3 a F5 son del SRC y se leen en [T-N9.2.3](#t-n9-2-3):

```sql
-- EJ-N9.2 · Fallas provocadas: lo que la columna con tipo y sistema rechaza (y lo que no).
-- Se corre sin ON_ERROR_STOP: cada orden muestra su error y, después, su código (SQLSTATE; 00000 es «sin error»).

\echo '== F1 · un punto en la capa de tramos (que es de líneas)'
INSERT INTO tramo (codigo, prog_inicio_km, prog_fin_km, geometria)
VALUES ('RN99990040', 20, 31.5, ST_GeomFromText('POINT(-58.3 -34.65)', 4326));
\echo 'SQLSTATE:' :SQLSTATE

\echo '== F2 · una línea en la capa de bacheos (que es de puntos)'
INSERT INTO bacheo (tramo_id, progresiva_km, area_m2, geometria)
SELECT id, 4, 1.00, ST_GeomFromText('LINESTRING(-58.39 -34.6, -58.38 -34.61)', 4326)
FROM tramo WHERE codigo = 'RN99990020';
\echo 'SQLSTATE:' :SQLSTATE

\echo '== F3 · una línea en otro sistema (5348, en metros) en la columna de 4326'
INSERT INTO tramo (codigo, prog_inicio_km, prog_fin_km, geometria)
SELECT 'RN99990040', 20, 31.5, ST_Transform(ST_GeomFromText('LINESTRING(-58.35 -34.62, -58.3 -34.65)', 4326), 5348);
\echo 'SQLSTATE:' :SQLSTATE

\echo '== F4 · la misma línea sin sistema declarado (SRID 0)'
INSERT INTO tramo (codigo, prog_inicio_km, prog_fin_km, geometria)
VALUES ('RN99990040', 20, 31.5, ST_GeomFromText('LINESTRING(-58.35 -34.62, -58.3 -34.65)'));
\echo 'SQLSTATE:' :SQLSTATE
SELECT codigo, ST_SRID(geometria) AS srid_guardado FROM tramo WHERE codigo = 'RN99990040';
DELETE FROM tramo WHERE codigo = 'RN99990040';

\echo '== F5 · una línea en metros (como de 5348) sin sistema declarado (SRID 0)'
INSERT INTO tramo (codigo, prog_inicio_km, prog_fin_km, geometria)
VALUES ('RN99990040', 20, 31.5, ST_GeomFromText('LINESTRING(6460000 6170000, 6464500 6166700)'));
\echo 'SQLSTATE:' :SQLSTATE
SELECT codigo, ST_SRID(geometria) AS srid_guardado, ST_AsText(geometria) AS como_quedo
FROM tramo WHERE codigo = 'RN99990040';
DELETE FROM tramo WHERE codigo = 'RN99990040';
```

Las dos primeras, en la salida:

```text
== F1 · un punto en la capa de tramos (que es de líneas)
psql:/ej/src/fallas.sql:6: ERROR:  Geometry type (Point) does not match column type (LineString)
SQLSTATE: 22023
== F2 · una línea en la capa de bacheos (que es de puntos)
psql:/ej/src/fallas.sql:12: ERROR:  Geometry type (LineString) does not match column type (Point)
SQLSTATE: 22023
```

El mensaje dice qué tipo llegó y qué tipo pide la columna. Desde QGIS el mecanismo es el mismo: la edición se acepta en QGIS y el rechazo lo da la base al guardar, como muestra EJ-N9.3 con la altura ([T-N9.2.4](#t-n9-2-4), intento 1). La salida completa, con las comprobaciones finales («todas en verde»), está en `SALIDA.md` §5.

#### 5. Preguntas guía

- Tenés que sumar al inventario las señales verticales, que se relevan como un poste en un lugar. ¿Qué escribís en la base, y qué tabla existente cambia?
  *Pista:* parte 2, la primera pregunta, y el paso 8 de la parte 4: la salida de `\d tramo`.
- Un compañero propone una sola tabla `elemento` con una columna `tipo` y una geometría sin tipo declarado. ¿Qué deja de rechazar la base, y qué pierde QGIS?
  *Pista:* parte 2, el «qué no es» de la primera pregunta y la segunda pregunta; parte 4, F1 y F2.
- ¿Un bacheo es punto o línea en el sistema del organismo, y cómo lo averiguás antes de crear la columna?
  *Pista:* parte 2, la tercera pregunta: quién lo decide y en qué tarea del Plan.
- ¿Qué se puede hacer con un tramo que todavía no tiene dibujo, y en qué se diferencia de un tramo incompleto?
  *Pista:* parte 2, la cuarta pregunta, y el paso 4 de la parte 4.
- ¿Cuándo no aplica? Cuando un dato no tiene forma en el mapa: el tipo de superficie o el estado de un bacheo son atributos de una capa, no capas.
  *Pista:* parte 2, la tercera pregunta: el área del bacheo es un atributo, no la forma.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `geometria geometry` en una tabla `elemento` con todos los tipos | Una tabla por tipo, cada una con `geometry(Point, 4326)` o `geometry(LineString, 4326)` |
| «El bacheo es un polígono porque tiene área» | «El bacheo es un punto, ILUSTRATIVO, hasta que el organismo diga cómo lo releva; el área es un atributo» |
| Borrar o esconder un tramo porque no tiene dibujo | El tramo queda con la geometría vacía, ubicado por sus progresivas, hasta que el técnico lo dibuje |

**Antipatrones.** Validar la forma sólo en la aplicación, cuando QGIS escribe directo en la tabla. Declarar la columna sin tipo «por las dudas». Llamar «incompleto» a un tramo que sólo no tiene dibujo. Decidir punto o línea por lo que se ve mejor en el mapa.

**Puntos clave.**
- Un tipo de elemento, una capa, una forma.
- La columna declara su tipo y su sistema, y la base rechaza lo demás con `22023`.
- Sumar un tipo es sumar una tabla; las otras no cambian.
- Un tramo sin dibujo sigue en la red, por sus progresivas.

#### 7. Anexo

**La ficha de capa.** Es la plantilla del complemento: una ficha por capa, que no tiene archivo propio y se comenta aquí, entera (criterio de este complemento); se completa en cuatro secciones. Esta sección completa los campos de forma y su ejemplo es la capa del tramo sintético; [T-N9.2.2](#t-n9-2-2) completa la regla, [T-N9.2.3](#t-n9-2-3) el SRC y la unidad, y [T-N9.3.3](#t-n9-3-3) las cuentas, las claves de cruce y la publicación. Es el artefacto con que se evalúa este capítulo.

| Campo | Pregunta que lo completa | Capa del tramo sintético (EJ-N9.2) |
| --- | --- | --- |
| Capa | ¿Qué tipo de elemento guarda, y en qué tabla? | Tramo, tabla `tramo` |
| Tipo de geometría (uno solo) | ¿Es un lugar o un recorrido, según cómo lo releva el organismo? | `LineString` |
| ¿Puede faltar? | ¿El elemento existe antes de tener dibujo? | Sí: el tramo sin dibujo queda con `geometria` vacía y sus progresivas |
| SRC declarado y quién lo confirma | Lo completa [T-N9.2.3](#t-n9-2-3) | — |
| Regla progresiva–geometría | Lo completa [T-N9.2.2](#t-n9-2-2) | — |
| Unidad del largo | Lo completa [T-N9.2.3](#t-n9-2-3) | — |
| Claves de cruce; cuentas que escriben y que leen; ¿publicada?; reglas que la base frena | Los completa [U-N9.3](#u-n9-3) | — |

La misma ficha, para la capa del bacheo: tabla `bacheo`, tipo `Point` (ILUSTRATIVO: lo confirma el organismo), y puede faltar el punto, porque la ubicación de negocio es la progresiva.

**Lista de verificación de los campos de forma.**
- [ ] La capa guarda un solo tipo de elemento.
- [ ] La columna declara un solo tipo de geometría, y ese tipo sale de cómo se releva el elemento, con su fuente o con la marca ILUSTRATIVO.
- [ ] La ficha dice si el elemento puede existir sin dibujo.
- [ ] Una geometría del tipo equivocado se rechaza en la base (la falla está corrida, como F1 y F2).

**Fuentes.** Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.2-Largo-En-Metros/` (`src/capas.sql`, `src/medir.sql`, `src/fallas.sql`, `SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, Anexo C, «Modelo de datos», y Anexo A.4, punto 4.

<a id="t-n9-2-2"></a>
### T-N9.2.2 Progresiva frente a geometría

Marca PPS: esencial (relevamiento con geometría) · Escenarios: E1, E2, E3 · Ejemplos: EJ-N9.2 (AC, ver [T-N9.2.1](#t-n9-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A distinguir los dos datos con que se ubica un tramo, la progresiva y el dibujo, a medir cuánto difieren, y a escribir la regla que dice qué se hace cuando no coinciden.

**Qué se necesita.** La base de EJ-N9.2 ([T-N9.2.1](#t-n9-2-1)) y el diccionario de datos del caso (`Caso-De-Estudio.md` §4).

Quien carga un tramo en el panel escribe sus progresivas: el km donde empieza y el km donde termina. Quien lo dibuja en QGIS traza una línea sobre el mapa. Son dos datos que cuentan la misma cosa de dos maneras, y en el mundo real no coinciden nunca del todo: el dibujo puede ser aproximado, la ruta pudo cambiar, las progresivas pueden venir de un relevamiento viejo. Esta sección no decide cuál tiene razón, porque eso lo decide el organismo. Muestra qué se rompe si nadie lo decide (un mismo bache aparece en dos lugares según cómo se calcule) y deja escrita la regla para el diccionario de datos, que es el campo que faltaba en la ficha de capa.

#### 2. Definición

**¿Cuál manda si la progresiva y el dibujo no coinciden?**

**Respuesta: ninguno por sí solo; manda la regla que los relaciona, escrita en el diccionario de datos, donde la progresiva es el dato de negocio y la geometría, el dato cartográfico.**

La **progresiva** es la distancia en kilómetros, medida a lo largo de la ruta desde su inicio, que ubica un elemento sobre la ruta (glosario del caso). La **geometría** es su dibujo en el mapa ([T-N9.2.1](#t-n9-2-1)). El Plan de Trabajo de la PPS reparte los papeles y dice dónde va la regla: «La progresiva es el dato de negocio y la geometría, el dato cartográfico; la regla que las relaciona se escribe en el diccionario de datos» (Anexo C).<!-- etapa 6: FPT:L1614-L1615 --> **Dato de negocio** quiere decir que es el que usa el organismo para hablar del camino: «el bache del km 3,25 de la RN9999». **Dato cartográfico**, que sirve para verlo y medirlo en el mapa. Resuelve que dos personas no tomen decisiones distintas con los mismos datos: sin regla, una ubica el bache por la progresiva y otra por el dibujo, y en EJ-N9.2 los dos lugares quedan a 1,9 km (parte 4, paso 5). **Qué no es:** la geometría como verdad automática. Que el dibujo sea más «preciso» a la vista no lo vuelve el dato que manda; y corregir las progresivas para que coincidan con el dibujo, sin regla, cambia un dato de negocio con un dato cartográfico.

**¿Qué largo tiene un tramo?**

**Respuesta: dos, y cada uno con su nombre: el largo por progresivas (destino menos origen, en km) y el largo del dibujo, calculado de la geometría en metros.**

Resuelve una confusión que el caso trae escrita. El diccionario de datos v1 del caso calcula la «Longitud» como destino menos origen (`Caso-De-Estudio.md` §4.3), porque el compromiso trabaja sin geometría. El Plan, en cambio, dice que el tramo «registra sus progresivas de inicio y fin, y su largo se calcula a partir de la geometría» (Anexo C).<!-- etapa 6: FPT:L1615-L1616 --> No se contradicen si cada largo tiene su nombre y su unidad en la ficha: en EJ-N9.2, `RN99990020` mide 12.500 m por progresivas y 5.094,5 m de dibujo (paso 3). Que la diferencia sea tan grande se debe a que los datos son inventados: la línea es la del tramo sintético de la guía 1, no la de un tramo de 12,5 km. El ejemplo sirve para ver que son dos números distintos, no para estimar cuánto difieren en la red real. Cómo se obtienen los metros es de [T-N9.2.3](#t-n9-2-3). **Qué no es:** un mismo dato calculado de dos maneras. Si la ficha dice sólo «largo», nadie sabe cuál es.

**¿Dónde cae sobre el dibujo el bacheo del km 3,25?**

**Respuesta: depende de la regla de ubicación: interpolando por la fracción de las progresivas o midiendo los metros sobre el dibujo; cuando el dibujo y las progresivas no coinciden, las dos reglas dan puntos distintos.**

**Interpolar** es calcular un punto intermedio en proporción: el km 3,25 de un tramo que va del km 0 al 12,5 está al 26 % del recorrido, y se busca el punto al 26 % de la línea. **Medir sobre el dibujo** es caminar 3.250 m por la línea desde su inicio. Resuelve el caso más común de E2: el bacheo se carga por su progresiva, y para mostrarlo en el mapa hay que convertirla en un punto. Con los datos de EJ-N9.2, la primera regla pone el bache al 26 % de la línea y la segunda, al 63,79 %; los dos puntos quedan a 1.925,5 m (paso 5). **Qué no es:** la posición «real» del bache. Ninguna de las dos reglas sabe dónde está el bache en el camino; las dos traducen la progresiva al dibujo, y la regla que se elija es la que el diccionario tiene que nombrar.

**¿Cuándo alcanza la progresiva sola para ubicar un elemento?**

**Respuesta: cuando lo que se necesita es ubicarlo sobre la ruta (en qué tramo está, qué hay entre dos kilómetros, en qué orden aparecen), sin verlo en el mapa ni medirlo sobre el dibujo.**

Resuelve no exigir un dibujo donde no hace falta: el compromiso entero trabaja así, y un tramo sin dibujo sigue en la red ([T-N9.2.1](#t-n9-2-1)). El Plan lo deja como pregunta del estudio de factibilidad para los usuarios de carga: «si les basta la progresiva para ubicar los elementos que dan de alta» (Anexo A.4, punto 4).<!-- etapa 6: FPT:L1348 --> **Qué no es:** una respuesta que el practicante pueda dar por el organismo: se releva con sus usuarios.

Términos de apoyo: **dato de negocio**, **dato cartográfico**, **interpolar**, **diccionario de datos** (el documento que fija, para cada dato, su tipo, su regla y dónde se valida; el del caso está en `Caso-De-Estudio.md` §4).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | El alta del tramo trae sus progresivas; el largo por progresivas se calcula al guardar. El largo del dibujo llega después, con la línea | C3: en el compromiso sólo existe el largo por progresivas. C5: un tramo sin dibujo tiene un largo, no dos |
| E2 | El bacheo se carga por su progresiva, que tiene que caer dentro del rango del tramo (diccionario del caso). Para mostrarlo en el mapa hace falta la regla de ubicación | C3: en el compromiso el bacheo no tiene punto; la regla entra con el mapa (Bloque 1) |
| E3 | Cuando el técnico dibuja o corrige la línea, la diferencia entre los dos largos cambia; la regla dice si eso se acepta, se señala o se revisa | C5: completar el dibujo de un tramo que no lo tenía es cuando aparece la diferencia por primera vez |
| E4 | No aplica: levantar el sistema desde cero no depende de la regla | — |
| E5, E6 | No aplica en este tema: lo que se captura en el camino y cómo se agrupa es de [U-N9.5](#u-n9-5) | — |
| E7 | «Escribir la regla progresiva–geometría en el diccionario» es una tarea previa al mapa, con el organismo; sin ella, la tarea del mapa no tiene criterio de terminado | — |

#### 4. Ejemplos concretos

**EJ-N9.2 (ver [T-N9.2.1](#t-n9-2-1)).** De ese ejemplo, esta sección usa los pasos 3 y 5 de `src/medir.sql`. La orden para correrlo entero es la de [T-N9.2.1](#t-n9-2-1), parte 4.

**Paso 3: los dos largos.** `::geography` convierte la línea al tipo de PostGIS que mide sobre la superficie curva de la Tierra y da metros (guía 1, [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->):

```sql
\echo '== 3 · progresiva frente a geometría: el largo de negocio y el largo del dibujo'
SELECT codigo,
       (prog_fin_km - prog_inicio_km) * 1000              AS largo_por_progresivas_m,
       round(ST_Length(geometria::geography)::numeric, 1) AS largo_del_dibujo_m,
       round(((prog_fin_km - prog_inicio_km) * 1000 - ST_Length(geometria::geography))::numeric, 1)
                                                          AS diferencia_m
FROM tramo ORDER BY codigo;
```

```text
   codigo   | largo_por_progresivas_m | largo_del_dibujo_m | diferencia_m 
------------+-------------------------+--------------------+--------------
 RN99990020 |               12500.000 |             5094.5 |       7405.5
 RN99990030 |                7500.000 |         (sin dato) |   (sin dato)
(2 rows)
```

`RN99990030`, sin dibujo, tiene sólo el largo por progresivas: no hay diferencia que calcular.

**Paso 5: el km 3,25 sobre el dibujo, con las dos reglas.** `ST_LineInterpolatePoint(línea, fracción)` devuelve el punto de la línea que está en esa fracción de su recorrido (0 es el inicio y 1, el final); `ST_Distance` sobre `geography` da la distancia en metros:

```sql
\echo '== 5 · el km 3,25 del bacheo, ubicado sobre el dibujo de dos maneras'
-- a) como fracción del rango de progresivas: 3,25 / 12,5 del dibujo
-- b) como distancia sobre el dibujo: 3.250 m medidos desde el inicio de la línea
-- La última columna mide lo mismo que la anterior, pero sobre geometry: en el plano de los grados, sin pasar a metros.
WITH t AS (
    SELECT geometria, prog_inicio_km, prog_fin_km, ST_Length(geometria::geography) AS largo_m
    FROM tramo WHERE codigo = 'RN99990020'
), b AS (
    SELECT bacheo.geometria AS punto_dibujado, bacheo.progresiva_km FROM bacheo
)
SELECT round(((b.progresiva_km - t.prog_inicio_km) / (t.prog_fin_km - t.prog_inicio_km))::numeric, 4) AS fraccion_por_progresivas,
       round((b.progresiva_km * 1000 / t.largo_m)::numeric, 4)                                        AS fraccion_por_metros,
       ST_AsText(ST_LineInterpolatePoint(t.geometria, ((b.progresiva_km - t.prog_inicio_km) / (t.prog_fin_km - t.prog_inicio_km))::float8), 5) AS punto_a,
       ST_AsText(ST_LineInterpolatePoint(t.geometria, b.progresiva_km * 1000 / t.largo_m), 5)                                                AS punto_b,
       round(ST_Distance(ST_LineInterpolatePoint(t.geometria, ((b.progresiva_km - t.prog_inicio_km) / (t.prog_fin_km - t.prog_inicio_km))::float8)::geography,
                         ST_LineInterpolatePoint(t.geometria, b.progresiva_km * 1000 / t.largo_m)::geography)::numeric, 1)                  AS distancia_a_b_m,
       round(ST_Distance(b.punto_dibujado::geography, t.geometria::geography)::numeric, 1)                                                 AS punto_dibujado_a_la_linea_m,
       ST_Distance(b.punto_dibujado, t.geometria)                                                                                          AS punto_dibujado_a_la_linea_en_geometry
FROM t, b;
```

```text
 fraccion_por_progresivas | fraccion_por_metros |         punto_a         |          punto_b          | distancia_a_b_m | punto_dibujado_a_la_linea_m | punto_dibujado_a_la_linea_en_geometry 
--------------------------+---------------------+-------------------------+---------------------------+-----------------+-----------------------------+---------------------------------------
                   0.2600 |              0.6379 | POINT(-58.387 -34.6052) | POINT(-58.3681 -34.61276) |          1925.5 |                         0.3 |                3.3249862390241703e-15
(1 row)
```

Cómo se lee:
- La regla a) pone el bache al 26 % de la línea (`punto_a`); la b), al 63,79 % (`punto_b`), porque 3.250 m son el 63,79 % de un dibujo de 5.094,5 m. Entre los dos puntos hay 1.925,5 m.
- El punto que se cargó a mano para el bacheo, `POINT(-58.387 -34.6052)`, tiene, con cinco decimales, las mismas coordenadas que `punto_a`, y está a 0,3 m de la línea: quien armó los datos lo ubicó con la regla a). Si el diccionario dijera b), ese punto estaría mal, sin que ningún dato haya cambiado.
- ¿Por qué 0,3 m y no 0, si el punto está sobre la línea? Porque las dos cuentas usan geometrías distintas: `ST_LineInterpolatePoint` interpola en el plano de los grados, y `geography` mide contra la línea más corta sobre la superficie de la Tierra, que no pasa exactamente por los mismos lugares ([T-N9.2.3](#t-n9-2-3)). La última columna lo muestra: la misma distancia sobre `geometry`, en el plano de los grados, da 3,3·10⁻¹⁵ grados, que es 0 salvo el redondeo de la máquina.

`SALIDA.md` §4 resume el paso así: el ejemplo «no elige cuál manda: muestra la diferencia».

#### 5. Preguntas guía

- El técnico corrige en QGIS la línea de `RN99990020` y el largo del dibujo pasa de 5,1 km a 12,4 km. ¿Qué dato del tramo cambia, cuál no, y qué tiene que decir la regla del diccionario para que nadie toque las progresivas a mano?
  *Pista:* parte 2, el primer y la segunda pregunta, y el paso 3 de la parte 4.
- Un compañero muestra el bache del km 3,25 en el mapa y vos lo ves en otro lugar con los mismos datos. ¿Qué le preguntás antes de discutir quién tiene razón?
  *Pista:* parte 2, la tercera pregunta, y la lectura del paso 5 en la parte 4.
- En la ficha del tramo dice «Largo: 12,5». ¿Qué le falta para pasar la revisión?
  *Pista:* parte 2, la segunda pregunta, y la lista de verificación de la parte 7.
- ¿Quién confirma la regla progresiva–geometría, y en qué documento queda?
  *Pista:* parte 2, la primera pregunta (la cita del Plan), y la parte 7.
- ¿Cuándo no aplica? Cuando el elemento sólo se ubica sobre la ruta y nadie necesita verlo ni medirlo en el mapa: la progresiva alcanza y no hay nada que relacionar.
  *Pista:* parte 2, la cuarta pregunta.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El largo del tramo es 5.094,5 m» | «Largo por progresivas: 12,5 km (destino menos origen). Largo del dibujo: 5.094,5 m, calculado de la geometría con `geography`» |
| «Si no coinciden, se corrige la progresiva con el dibujo» | «Si no coinciden, se aplica la regla del diccionario; la tolerancia y quién revisa los confirma el organismo» |
| Ubicar el bache en el mapa sin decir con qué regla | «El punto del bache se interpola por la fracción de progresivas (regla a)» |

**Antipatrones.** Un solo campo «largo» sin decir de dónde sale. Ajustar un dato de negocio para que coincida con el dibujo. Escribir la regla en el código del mapa y no en el diccionario. Inventar una tolerancia («si difieren menos de un 5 %…») y presentarla como dato del organismo.

**Puntos clave.**
- La progresiva es el dato de negocio; la geometría, el cartográfico.
- Un tramo tiene dos largos, y cada uno lleva su nombre y su unidad.
- Ubicar una progresiva sobre el dibujo depende de una regla, y las reglas dan puntos distintos.
- La regla se escribe en el diccionario y la confirma el organismo.

#### 7. Anexo

**El campo «Regla progresiva–geometría» de la ficha de capa.** Se escribe como texto para el diccionario de datos, en cuatro partes. El ejemplo, para la capa del tramo, es ILUSTRATIVO (criterio de este complemento): muestra la forma de la regla, no la regla del organismo.

| Parte de la regla | Pregunta que la completa | Ejemplo ILUSTRATIVO para la capa del tramo |
| --- | --- | --- |
| Qué manda para ubicar | Si un elemento tiene progresiva y punto, ¿cuál se usa para decir dónde está? | La progresiva. El punto se calcula de ella |
| Cómo se pasa de una a otra | ¿Con qué cálculo se ubica una progresiva sobre el dibujo? | Por la fracción del rango de progresivas (regla a del paso 5) |
| Qué largo es cada uno | ¿Qué nombre y qué unidad lleva cada largo? | «Largo por progresivas», en km, destino menos origen; «largo del dibujo», en m, calculado de la geometría ([T-N9.2.3](#t-n9-2-3)) |
| Qué se hace si difieren | ¿Desde qué diferencia se avisa, y quién revisa? | Se señala para revisión cuando la diferencia supera una tolerancia que fija el organismo (dato a completar) |

Como contraste: en el sistema de referencia del dominio (el sistema web que las guías usan como contraste, marco de referencia, [§1](#mr-caso)), las coordenadas de los activos puntuales se derivan de la progresiva. Es la forma de la regla a): manda la progresiva y el punto se calcula de ella.

**Lista de verificación de la regla.**
- [ ] Dice cuál de los dos datos se usa para ubicar.
- [ ] Nombra el cálculo que pasa de la progresiva al dibujo.
- [ ] Cada largo tiene nombre y unidad.
- [ ] Dice qué pasa cuando difieren, y quién lo confirma.
- [ ] Todo valor que no confirmó el organismo lleva la marca «dato a completar» o ILUSTRATIVO.

**Fuentes.** Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.2-Largo-En-Metros/` (`src/medir.sql`, pasos 3 y 5; `SALIDA.md` §4 y §5), corrida del 2026-12-09; `01-Marco-De-Referencia/Caso-De-Estudio.md` §4.3. Plan de Trabajo de la PPS, Anexo C, «Modelo de datos», y Anexo A.4, punto 4.

<a id="t-n9-2-3"></a>
### T-N9.2.3 SRC

Marca PPS: esencial (relevamiento con geometría) · Escenarios: E1, E3 · Ejemplos: EJ-N9.2 (AC, ver [T-N9.2.1](#t-n9-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A declarar en qué SRC está cada geometría del proyecto, a saber quién lo elige, y a reconocer qué cuentas necesitan metros (largos, distancias, radios) y cuáles dan lo mismo en cualquier sistema.

**Qué se necesita.** La base de EJ-N9.2 y lo que la guía 1 ya mostró en [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->: la línea del tramo guardada en EPSG:4326 mide 0,05 «de largo», y en metros, 5.095 m.

La guía 1 dejó una cifra rara: el tramo mide 0,05. No son kilómetros: son grados, porque los números de la línea son longitudes y latitudes. Allí se aprendió a pedir los metros. Esta sección responde lo que allá quedó para después: por qué pasa, por qué el proyecto usa un solo sistema y quién lo elige, y dónde vuelve a aparecer la misma trampa, que no es sólo el largo. Al final, la ficha de capa tiene su sistema declarado y la unidad de cada largo, y pasa la regla de revisión del complemento: una geometría sin SRC o un largo sin unidad no pasan.

#### 2. Definición

**¿Por qué el largo de mi tramo dio 0,05?**

**Respuesta: porque la base mide en la unidad del SRC en que está guardada la línea, y en EPSG:4326 esa unidad es el grado; el número es correcto, pero no son metros.**

Un **sistema de referencia de coordenadas (SRC)** es el «método que asocia coordenadas numéricas con una posición sobre la Tierra» (Plan de Trabajo de la PPS, Anexo I, Glosario).<!-- etapa 6: FPT:L2389 --> Sin él, `-58.4 -34.6` son dos números; con él, son una longitud y una latitud en grados, o unos metros sobre un plano. Cada sistema tiene un código **EPSG**, el número con que está registrado; en la base, cada geometría guarda ese número como su **SRID**. Qué es un sistema proyectado, qué es una faja y cómo se mide sobre el elipsoide con `geography` lo explica la guía 1 en [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->; aquí basta con esto: EPSG:4326 (WGS 84) da grados, y EPSG:5348 (POSGAR 2007, faja 6) da metros. Resuelve medir. La documentación de PostGIS lo dice sin vueltas: «The units for spatial reference 4326 are degrees», y si se tratan esas coordenadas como si fueran de un plano, «measurements of distance, length and area will be nonsensical» (taller *Geography* de PostGIS). En EJ-N9.2, la misma línea da 0,0539 en 4326, 5.095,457 m en 5348 y 5.094,459 m como `geography` (parte 4, paso 2). **Qué no es:** la unidad de la columna, que se pueda cambiar con una etiqueta. Escribir «metros» al lado del 0,05 no lo convierte: hay que transformar la geometría a otro sistema o medirla de otra manera. Tampoco es un formato de archivo: un mismo archivo KMZ o una misma tabla pueden estar en cualquier sistema ([T-N9.2.4](#t-n9-2-4)).

**¿Cuántos sistemas usa el proyecto, y quién elige cuál?**

**Respuesta: uno solo para todas las geometrías, que no elige el practicante: se acuerda con el que el organismo ya usa en QGIS, y hoy es un dato a completar.**

El Plan de Trabajo de la PPS lo fija así: «Todas las geometrías usan un único sistema de referencia de coordenadas (SRC), acordado con el que el organismo usa hoy en QGIS […] (dato a completar)» (Anexo C), y lo pone entre los insumos que entrega el organismo (Anexo H, fila 8).<!-- etapa 6: FPT:L1616-L1617; FPT:L2287 --> Resuelve que todas las capas se puedan cruzar sin convertir nada, y que el técnico vea en QGIS lo mismo que guarda la base. Mientras el organismo no complete el dato, los ejemplos de las guías usan un sistema ILUSTRATIVO, el mismo en todas: se guarda en EPSG:4326 y se mide en EPSG:5348. Lo fijó la guía 1 con EJ-N2.10, sobre la línea del tramo sintético de EJ-N6.6, y este capítulo no elige otro. Por qué 5348 sirve para medir lo explica la misma página de PostGIS: «If your data is geographically compact (contained within a state, county or city), use the geometry type with a Cartesian projection that makes sense with your data»; la faja 6 cubre la zona de la línea del ejemplo (guía 1, [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->, paso 6). **Qué no es:** un detalle de cada capa. Si la capa de tramos está en un sistema y la de bacheos en otro, cada cruce pide una conversión y cada error de conversión pasa sin aviso (falla F4, en la parte 4).

**¿Qué cuentas necesitan metros, y cuáles dan lo mismo en cualquier sistema?**

**Respuesta: las que miden (largos, distancias, áreas, radios) necesitan un sistema en metros o `geography`; las que sólo preguntan por una relación (si dos geometrías se cruzan o se tocan) dan lo mismo.**

**Reproyectar** es transformar una geometría de un sistema a otro, con `ST_Transform(geometría, código)`. Resuelve no reproyectar por las dudas ni olvidarse cuando hace falta. La trampa no es sólo el largo: una pregunta como «¿hay algo a menos de 20 m?», escrita con `ST_DWithin(a, b, 20)` sobre geometrías en 4326, pregunta «a menos de 20 grados»; en EJ-N9.2, un punto a 799,2 m del tramo «pasa» (paso 6). En cambio, si dos líneas se cruzan da verdadero en 4326 y en 5348 (paso 7). **Qué no es:** una regla de rendimiento ni de estilo; es una regla de corrección: un radio en la unidad equivocada no da un error, da un resultado falso.

Términos de apoyo: **EPSG**, **SRID** (el número del SRC que guarda cada geometría en la base), **reproyectar**, **WGS 84** (el sistema mundial de longitud y latitud, en grados, que usan el GPS y Google Earth). SRC ya está en el glosario del caso.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | Quien consulta ve el largo del dibujo con su unidad; el número sale de la base, medido en metros | C3: en el compromiso no hay geometría ni SRC; el sistema se declara cuando entra la columna (Bloque 1) |
| E2 | No aplica en el compromiso: el bacheo se ubica por progresiva. Con el mapa, su punto va en el mismo sistema que el tramo | C3: igual que E1 |
| E3 | El técnico trabaja en QGIS en el sistema del proyecto; la columna rechaza una línea en otro sistema (F3), pero acepta en silencio una sin sistema (F4) | C5: datos de otras fuentes (un KMZ, [T-N9.2.4](#t-n9-2-4)) pueden venir en otro sistema |
| E4 | No aplica: el sistema viaja con la columna y con `spatial_ref_sys` de la imagen | — |
| E5, E6 | No aplica en este tema; el radio de [T-N9.5.3](#t-n9-5-3) es la misma trampa de la distancia (paso 6) | — |
| E7 | «Pedir al organismo el SRC que usa en QGIS» va en la lista antes de crear la columna; hasta entonces, el ILUSTRATIVO | — |

#### 4. Ejemplos concretos

**EJ-N9.2 (ver [T-N9.2.1](#t-n9-2-1)).** De ese ejemplo, esta sección usa el encabezado y los pasos 1, 2, 6 y 7 de `src/medir.sql`, y las fallas F3 a F5. La orden para correrlo es la de [T-N9.2.1](#t-n9-2-1), parte 4.

**El encabezado y el paso 1: los dos sistemas, como los trae la base.** La tabla `spatial_ref_sys` de PostGIS guarda la definición de cada sistema:

```sql
-- EJ-N9.2 · Medir el tramo: en grados, en metros sobre el plano de la faja y en metros sobre el elipsoide.
\pset null '(sin dato)'

\echo '== 1 · los dos sistemas de referencia, como los trae la base (spatial_ref_sys)'
SELECT auth_name || ':' || auth_srid AS src,
       split_part(srtext, '"', 2)     AS nombre,
       proj4text
FROM spatial_ref_sys WHERE srid IN (4326, 5348) ORDER BY srid;
```

```text
    src    |          nombre           |                                                     proj4text                                                     
-----------+---------------------------+-------------------------------------------------------------------------------------------------------------------
 EPSG:4326 | WGS 84                    | +proj=longlat +datum=WGS84 +no_defs 
 EPSG:5348 | POSGAR 2007 / Argentina 6 | +proj=tmerc +lat_0=-90 +lon_0=-57 +k=1 +x_0=6500000 +y_0=0 +ellps=GRS80 +towgs84=0,0,0,0,0,0,0 +units=m +no_defs 
(2 rows)
```

La columna `proj4text` es la definición técnica del sistema. Dos partes alcanzan para leerla: `+proj=longlat` (4326 es longitud y latitud, en grados) y `+units=m` (5348 está en metros).

**Paso 2: el largo, de tres maneras.** Es la consulta del paso 6 de [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->, con las mismas cifras: 0,0539 grados en 4326, 5.095,457 m en 5348 y 5.094,459 m como `geography`; las dos medidas en metros difieren en menos de un metro sobre unos 5 km (0,0196 %, `SALIDA.md` §4). Para esta línea cualquiera de las dos sirve, y la ficha dice cuál se usó.

**Paso 6: «a menos de 20».** El punto de prueba es ILUSTRATIVO:

```sql
\echo '== 6 · «a menos de 20»: en 4326 el 20 son grados; con geography, metros'
-- Un punto de prueba a unos 800 m del tramo (ILUSTRATIVO).
WITH p AS (SELECT ST_GeomFromText('POINT(-58.38 -34.6)', 4326) AS g)
SELECT round(ST_Distance(t.geometria::geography, p.g::geography)::numeric, 1) AS distancia_m,
       ST_DWithin(t.geometria, p.g, 20)                                        AS a_menos_de_20_en_4326,
       ST_DWithin(t.geometria::geography, p.g::geography, 20)                  AS a_menos_de_20_m
FROM tramo t, p WHERE t.codigo = 'RN99990020';
```

```text
 distancia_m | a_menos_de_20_en_4326 | a_menos_de_20_m 
-------------+-----------------------+-----------------
       799.2 | t                     | f
(1 row)
```

`t` es verdadero y `f`, falso. La misma pregunta, con el mismo 20, da verdadero en grados y falso en metros.

**Paso 7: lo que no pide reproyectar.**

```sql
\echo '== 7 · lo que no pide reproyectar: si dos geometrías se cruzan da lo mismo en 4326 y en 5348'
WITH cruce AS (SELECT ST_GeomFromText('LINESTRING(-58.38 -34.58, -58.37 -34.64)', 4326) AS g)
SELECT ST_Intersects(t.geometria, cruce.g)                                         AS se_cruzan_en_4326,
       ST_Intersects(ST_Transform(t.geometria, 5348), ST_Transform(cruce.g, 5348)) AS se_cruzan_en_5348
FROM tramo t, cruce WHERE t.codigo = 'RN99990020';
```

```text
 se_cruzan_en_4326 | se_cruzan_en_5348 
-------------------+-------------------
 t                 | t
(1 row)
```

**Las fallas F3 a F5** (el archivo `src/fallas.sql` está entero en [T-N9.2.1](#t-n9-2-1)). En la salida capturada, el mensaje de error de F3 aparece debajo del título de F4: `psql` escribe los errores por un canal y el resto por otro, y al juntarlos se desordenan. Se lee así: F3 da el error de sistema y el código `22023`; F4 da `INSERT 0 1`, el código `00000` y la consulta del sistema guardado.

```text
== F3 · una línea en otro sistema (5348, en metros) en la columna de 4326
SQLSTATE: 22023
== F4 · la misma línea sin sistema declarado (SRID 0)
psql:/ej/src/fallas.sql:17: ERROR:  Geometry SRID (5348) does not match column SRID (4326)
INSERT 0 1
SQLSTATE: 00000
   codigo   | srid_guardado 
------------+---------------
 RN99990040 |          4326
(1 row)

DELETE 1
== F5 · una línea en metros (como de 5348) sin sistema declarado (SRID 0)
INSERT 0 1
SQLSTATE: 00000
   codigo   | srid_guardado |                 como_quedo                  
------------+---------------+---------------------------------------------
 RN99990040 |          4326 | LINESTRING(6460000 6170000,6464500 6166700)
(1 row)

DELETE 1
```

F3 es la defensa: una línea que dice estar en 5348 no entra en una columna de 4326. F4 es el agujero: una línea **sin** sistema declarado (SRID 0) entra, y la columna le pone el suyo, 4326, sin avisar. F4 lleva longitud y latitud. F5 lleva coordenadas en metros (`6460000 6170000`, valores ILUSTRATIVOS, como los de 5348) sin sistema declarado: la columna hace lo mismo y las guarda como si fueran grados, con SRID 4326 y los mismos números, porque el control compara el SRID y no los valores. La guía 1 vio lo mismo en EJ-N2.10. Por eso la lista de la parte 7 pide que toda geometría que llega de afuera traiga su sistema declarado.

#### 5. Preguntas guía

- ¿Qué SRC usa el organismo, quién lo confirma y qué escribís en la ficha mientras tanto?
  *Pista:* parte 2, la segunda pregunta, y la fila «SRC» del ejemplo de la parte 7.
- Un compañero escribe una consulta que busca los bacheos «a menos de 50» de un tramo, con las geometrías en 4326. ¿Qué devuelve, y cómo la corregís?
  *Pista:* parte 2, la tercera pregunta, y el paso 6 de la parte 4.
- ¿Cuándo no hace falta reproyectar?
  *Pista:* parte 2, la tercera pregunta, y el paso 7 de la parte 4.
- Llega una línea con coordenadas como `6460000 6170000` (valores ILUSTRATIVOS) y nadie dice en qué sistema están. ¿Qué hace la base si la guardás así, y qué le pedís a quien la mandó?
  *Pista:* parte 4, las fallas F4 y F5 y el párrafo que las explica.
- ¿Cuándo no aplica? Cuando la geometría no se mide ni se cruza con otra de otro origen: para dibujarla sola en el mapa, el sistema sólo tiene que estar declarado.
  *Pista:* parte 2, la tercera pregunta: qué cuentas piden metros.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El tramo mide 0,05» | «El tramo mide 0,05 grados en EPSG:4326; en metros, 5.095 m en EPSG:5348 y 5.094 m como `geography`» |
| `ST_DWithin(t.geometria, b.geometria, 50)` con geometrías en 4326 | `ST_DWithin(t.geometria::geography, b.geometria::geography, 50)`: 50 m |
| Cada capa en el sistema que traía su archivo de origen | Un solo sistema para todas, el que confirma el organismo, declarado en cada columna |
| `ST_GeomFromText('LINESTRING(…)')`, sin sistema | `ST_GeomFromText('LINESTRING(…)', 4326)`, con el sistema declarado |

**Antipatrones.** Ponerle «m» a un número que salió de una geometría en grados. Elegir el sistema del proyecto por comodidad del practicante. Mezclar en una misma consulta geometrías de dos sistemas sin transformar una. Confiar en que la base avisa si falta el sistema (F4 muestra que no).

**Puntos clave.**
- El SRC dice qué significan los números de una geometría, y con eso, en qué unidad mide la base.
- Un solo sistema para todo el proyecto, el que confirma el organismo; hasta entonces, el ILUSTRATIVO de la guía 1.
- Medir pide metros; preguntar si dos geometrías se cruzan, no.
- Una geometría sin sistema declarado entra sin aviso.

#### 7. Anexo

**Los campos de sistema y unidad de la ficha de capa** (la ficha entera, en [T-N9.2.1](#t-n9-2-1), parte 7):

| Campo | Pregunta que lo completa | Capa del tramo sintético (EJ-N9.2) |
| --- | --- | --- |
| SRC en que se guarda | ¿Qué código EPSG declara la columna? | EPSG:4326 (WGS 84, grados). ILUSTRATIVO |
| SRC en que se mide | ¿En qué sistema, o con qué tipo, se calculan los metros? | EPSG:5348 (POSGAR 2007, faja 6) o `geography`. ILUSTRATIVO |
| Quién lo confirma | ¿Quién del organismo da el dato, y cuándo? | El organismo, con el SRC que usa en QGIS (Plan, Anexo H, fila 8). Dato a completar |
| Unidad del largo | ¿En qué unidad está cada largo de la ficha? | Largo por progresivas, en km; largo del dibujo, en m |

**Lista de verificación: geometría aceptable.** Es el criterio del complemento: una geometría sin SRC declarado o un largo sin unidad no pasan la revisión.
- [ ] La columna declara su sistema, con un código EPSG.
- [ ] El sistema es el del proyecto, o lleva la marca ILUSTRATIVO mientras el organismo no lo confirme.
- [ ] Todo largo, distancia o radio dice su unidad, y está calculado en metros (sistema proyectado o `geography`).
- [ ] Toda geometría que llega de afuera trae su sistema declarado (F4).
- [ ] Las consultas que miden no usan un número en grados como si fueran metros (paso 6).

**Fuentes.** PostGIS, taller *Introduction to PostGIS*, capítulo *Geography*, [postgis.net/workshops/postgis-intro/geography.html](https://postgis.net/workshops/postgis-intro/geography.html), consultado el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.2-Largo-En-Metros/` (`src/medir.sql`, `src/fallas.sql`, `SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, Anexo C, Anexo H (fila 8) y Anexo I (Glosario).

<a id="t-n9-2-4"></a>
### T-N9.2.4 KML y KMZ

Marca PPS: esencial (relevamiento con geometría) · Escenarios: E3 · Ejemplos: EJ-N9.3 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer el archivo en que llega la red vial del organismo, a abrirlo en QGIS sin convertirlo, a anotar lo que trae (sistema, tipos, altura, estilo, atributos) y a saber qué de todo eso entra en la capa del tramo y qué no.

**Qué se necesita.** Docker, las imágenes `qgis/qgis:3.44.16-noble` (unos 3,8 GB) y `postgis/postgis:18-3.7`, y la ficha de capa del tramo ([T-N9.2.1](#t-n9-2-1) y [T-N9.2.3](#t-n9-2-3)).

El organismo no empieza de cero: su red ya está dibujada. El Plan de Trabajo de la PPS cuenta cómo trabaja hoy: «las líneas se dibujan en QGIS, por la cantidad de herramientas disponibles, o en Google Earth, y después se exportan a QGIS» (§2.1).<!-- etapa 6: FPT:L152-L153 --> Y la red que hay que cargar llega en archivos KMZ, exportados del sistema vigente del organismo (el SAER, en el Plan: el sistema que el organismo quiere reemplazar; ver [T-N7.2.1](#t-n7-2-1)<!-- etapa 6 -->). Antes de importar nada, el técnico necesita abrir esos archivos y entender qué traen. Esta sección arma un KMZ sintético, lo abre con QGIS 3.44.16 en un contenedor, pega su línea en el tramo que no tenía dibujo con la cuenta del técnico, y muestra la falla que aparece en el camino: la altura. La 3.44.16 es la LTR (*Long Term Release*, la de soporte extendido) vigente según la hoja de ruta de QGIS: «Currently available binaries: LTR 3.44.16 and Latest 4.4.0» (QGIS, *Roadmap*).

#### 2. Definición

**¿En qué archivo llega la red del sistema vigente?**

**Respuesta: en un KMZ, un archivo comprimido (ZIP) que lleva adentro un KML, el texto que describe lugares y líneas en longitud, latitud y altura sobre WGS 84.**

El Plan define el formato en su glosario: «Formato estandarizado por el Open Geospatial Consortium para describir lugares y geometrías en longitud, latitud y altura sobre WGS84; KMZ es su versión comprimida, la que exporta Google Earth» (Anexo I).<!-- etapa 6: FPT:L2366 --> El **Open Geospatial Consortium** (OGC) es la organización que publica estándares de información geográfica. La documentación de KML de Google describe el paquete: un KMZ «consists of a main KML file and zero or more supporting files», «packaged using a Zip utility into one unit, called an archive», y «By default, the main KML file is named doc.kml» (*KMZ Files*). Dentro del KML, cada línea (`<LineString>`) lleva en `<coordinates>` «Two or more coordinate tuples, each consisting of floating point values for longitude, latitude, and altitude», y «The altitude component is optional» (*KML Reference*, ficha de `<LineString>`). La misma referencia, en la ficha del anillo que cierra un polígono (`<LinearRing>`), dice que las coordenadas van «in decimal degrees only». Las dos fuentes coinciden: las coordenadas de un KMZ están en WGS 84, en grados ([T-N9.2.3](#t-n9-2-3)), y al pegarlas en una capa de otro sistema hay que convertirlas. **KML** es la sigla de *Keyhole Markup Language*; **XML**, el formato de texto con etiquetas en que está escrito. Resuelve que la red ya dibujada se pueda llevar a otro programa sin volver a dibujarla. **Qué no es:** GeoJSON, el formato de texto en que la API entrega la capa al mapa del panel ([T-N9.4.7](#t-n9-4-7)). Los dos describen geometrías, pero el KMZ es el archivo de intercambio con Google Earth y el sistema vigente; GeoJSON es el que el sistema produce para su propio mapa.

**¿Qué trae el archivo que la capa de la base no guarda?**

**Respuesta: la altura de cada vértice, el estilo de cada elemento (color, ancho), su nombre y descripción, y elementos de varios tipos mezclados en el mismo archivo.**

Resuelve no perder ni inventar datos al pasar del archivo a la capa. En EJ-N9.3, el KMZ sintético trae una línea con altura (12, 14 y 15) y un punto, en un solo archivo; la capa del tramo guarda un solo tipo, sin altura ([T-N9.2.1](#t-n9-2-1)). Si se pega la línea con su altura, la base la rechaza: «Geometry has Z dimension but column does not» (parte 4, intento 1). La **dimensión Z** es la altura; una geometría con altura se nombra con una Z al final (`LineStringZ`). El Plan agrega que los KMZ reales del organismo traen, además de la línea, «la ruta, la zona, la superficie, el nombre del tramo y las progresivas», y que los armados a mano «traen menos datos» (Anexo H, fila 8).<!-- etapa 6: FPT:L2287 --> El sintético no los trae: sólo nombre y descripción. **Qué no es:** basura que se tira sin mirar. Qué hacer con la altura y con el sistema al pegar entre capas no lo decide este complemento: el Plan dice que eso «se comprueba en la tarea 7 con un archivo real» (Anexo C).<!-- etapa 6: FPT:L1669-L1670 -->

**¿Hace falta convertir el archivo para trabajar con él?**

**Respuesta: para verlo y usarlo en QGIS, no: QGIS lo abre directo y lo separa en una capa por tipo de geometría; para llevar una línea a la capa del tramo, hay que adaptarla a la capa (sin altura y en su sistema).**

QGIS abre el KMZ con **GDAL**, la biblioteca de lectura de formatos geográficos que trae adentro; en EJ-N9.3 lo abre su lector **LIBKML** y ve una capa de tipo mixto que parte en dos subcapas, `PointZ` y `LineStringZ` (parte 4, «abrir»). El Plan lo pide así: QGIS «abre sin programar los archivos KMZ que exporta Google Earth» (§2.4).<!-- etapa 6: FPT:L357 --> Resuelve el flujo de hoy sin escribir código: el técnico abre el archivo, copia la línea y la pega en el tramo. **Qué no es:** importar el archivo al sistema. Que el sistema lea el KMZ por su cuenta es otra cosa, que el organismo dejó como mejora opcional y que se mide en [T-N9.2.5](#t-n9-2-5).

Términos de apoyo: **KML**, **KMZ**, **OGC**, **XML**, **ZIP**, **GDAL**, **dimensión Z**, **subcapa**, **PyQGIS** (la forma de manejar QGIS desde Python, con los mismos objetos que usa el programa de escritorio). WGS 84 y SRC, en [T-N9.2.3](#t-n9-2-3).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E3 | El técnico abre el KMZ en QGIS, copia la línea y la pega en el tramo con su cuenta; la base deja autor y fecha | C5: el tramo que recibe la línea no tenía dibujo; un KMZ armado a mano trae menos atributos que uno exportado del sistema vigente. C3: es del Bloque 2 (I7, «KMZ en QGIS», marco de referencia, [§5](#mr-incrementos)) |
| E1, E2 | No aplica: el alta de tramos y bacheos desde el panel no usa archivos | — |
| E4 | No aplica: levantar el sistema desde cero no lee archivos KMZ | — |
| E5, E6 | No aplica: la captura en el camino no produce KMZ | — |
| E7 | «Abrir un KMZ sintético y anotar su SRC» es la primera actividad del Bloque 2, antes de pensar en importar | — |

En C1, el método tradicional y el de SDD difieren en dónde se escribe el criterio: con el tradicional, como criterio de aceptación de la historia, por ejemplo «dado un KMZ, cuando el técnico lo abre en QGIS, entonces ve las líneas de la ruta» (ILUSTRATIVO); con SDD, la misma necesidad como requisito de la especificación (guía 5).

#### 4. Ejemplos concretos

**EJ-N9.3 (AC).** Demuestra que un KMZ es un ZIP con un KML adentro, en WGS 84; que QGIS lo abre sin convertirlo; qué trae que la capa no guarda; y el pegado de la línea en el tramo que no tiene dibujo, con la cuenta del técnico, comprobado con una consulta que muestra capa, autor y fecha. Falla provocada: la línea con altura no entra en la columna sin altura. Precondiciones: bash, Docker Engine y las imágenes `qgis/qgis:3.44.16-noble` y `postgis/postgis:18-3.7`; no hace falta QGIS instalado. Resultado esperado: la base acepta la línea sin altura, con autor `tecnico`; la captura del mapa no es de un solo color; las comprobaciones, en verde. La versión la fija la hoja de ruta (parte 1) y la confirma la corrida. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/` del repositorio de guías (`README.md`, `src/`, `tests/`, `capturas/red-en-qgis.png`, `SALIDA.md`); corrida del 2026-12-09 con `qgis/qgis:3.44.16-noble`, digest `sha256:6d433106…284c` (QGIS 3.44.16-Solothurn, GDAL 3.8.4, PROJ 9.4.0), y `postgis/postgis:18-3.7` (la de EJ-N9.2), con Docker Engine 29.10.1.

Corre dos contenedores: la base, sin red, y QGIS sin pantalla, en la red de la base, que sólo ve la base y no sale a internet, así que no pide teselas de fondo. Desde la raíz del repositorio de guías:

```bash
bash Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/correr.sh
```

Si se corta antes del final, la base queda corriendo y se para con `docker stop guias-ej-n9-3-pg`. En un QGIS de escritorio, el mismo recorrido es abrir `src/red-sintetica.kmz` como capa vectorial, anotar su SRC y su tipo, conectar la base con la cuenta del técnico, copiar la línea y pegarla en el tramo `RN99990030`; los nombres de los menús no se capturaron (SIN VERIFICAR).

**`src/doc.kml`**, el KML sintético, entero. Es ILUSTRATIVO: no es una ruta real. El color del estilo va en el orden de KML, transparencia, azul, verde y rojo, así que `ff0000ff` es rojo opaco:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!-- EJ-N9.3 · Una red sintética, como la exportaría Google Earth. ILUSTRATIVA: no es una ruta real. -->
<kml xmlns="http://www.opengis.net/kml/2.2">
  <Document>
    <name>Red sintética (ILUSTRATIVA)</name>
    <Style id="linea-roja">
      <LineStyle><color>ff0000ff</color><width>4</width></LineStyle>
    </Style>
    <Placemark>
      <name>RN99990030</name>
      <description>Tramo de 12,5 a 20 km, dibujado en Google Earth</description>
      <styleUrl>#linea-roja</styleUrl>
      <LineString>
        <tessellate>1</tessellate>
        <altitudeMode>clampToGround</altitudeMode>
        <coordinates>-58.35,-34.62,12 -58.33,-34.635,14 -58.31,-34.65,15</coordinates>
      </LineString>
    </Placemark>
    <Placemark>
      <name>Puente (sintético)</name>
      <description>Un punto en el mismo archivo que la línea</description>
      <Point>
        <coordinates>-58.33,-34.635,14</coordinates>
      </Point>
    </Placemark>
  </Document>
</kml>
```

Cada `Placemark` es un elemento; `-58.35,-34.62,12` es longitud, latitud y altura. `src/armar-kmz.py` lo comprime en `src/red-sintetica.kmz`, con la entrada llamada `doc.kml`, como lo deja Google Earth.

**`src/base.sql`**, la base de prueba, entera. El autor y la fecha los pone un disparador (una función que la base corre sola antes de cada alta o cambio), con la cuenta que escribe y el reloj del servidor; ese mecanismo es ILUSTRATIVO, porque en el caso lo decide el registro de decisión (el ADR que nombra el código) de la guía 1 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->). Las cuentas y sus permisos son de [T-N9.3.2](#t-n9-3-2):

```sql
-- EJ-N9.3 · La base de prueba: la capa de tramos y la cuenta con que edita el técnico.
-- Datos ILUSTRATIVOS. Autor y fecha con un disparador: mecanismo ILUSTRATIVO (en el caso lo decide el ADR
-- de la guía 1); aquí sólo sirve para ver quién y cuándo pegó la línea.
\set ON_ERROR_STOP 1
CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE tramo (
    id              serial PRIMARY KEY,
    codigo          text NOT NULL UNIQUE,
    prog_inicio_km  numeric(8,3) NOT NULL,
    prog_fin_km     numeric(8,3) NOT NULL,
    geometria       geometry(LineString, 4326),
    modificado_por  text NOT NULL DEFAULT current_user,
    modificado_el   timestamptz NOT NULL DEFAULT now()
);

CREATE FUNCTION marcar_autor() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    NEW.modificado_por := current_user;
    NEW.modificado_el  := now();
    RETURN NEW;
END $$;
CREATE TRIGGER tramo_autor BEFORE INSERT OR UPDATE ON tramo
    FOR EACH ROW EXECUTE FUNCTION marcar_autor();

INSERT INTO tramo (codigo, prog_inicio_km, prog_fin_km, geometria) VALUES
    ('RN99990020', 0,    12.5, ST_GeomFromText('LINESTRING(-58.4 -34.6, -58.35 -34.62)', 4326)),
    ('RN99990030', 12.5, 20,   NULL);

-- La cuenta del técnico: lee la capa y sólo puede cambiar la geometría.
-- La contraseña llega del entorno (TECNICO_PASSWORD); no queda escrita en ningún archivo.
\getenv tecnico_pw TECNICO_PASSWORD
CREATE ROLE tecnico LOGIN PASSWORD :'tecnico_pw';
GRANT SELECT ON tramo TO tecnico;
GRANT UPDATE (geometria) ON tramo TO tecnico;

SELECT codigo, geometria IS NULL AS sin_geometria, modificado_por FROM tramo ORDER BY codigo;
```

**Abrir el KMZ: lo que ve QGIS** (`src/abrir-kmz.py`; salida de `SALIDA.md` §6, recortada al KMZ):

```text
controlador de GDAL que abre el KMZ: LIBKML
capa del archivo: «Red sintética (ILUSTRATIVA)» · tipo declarado Unknown (any) · 2 elementos · SRC WGS 84 (EPSG:4326)
  campos: ['Name', 'description', 'timestamp', 'begin', 'end', 'altitudeMode', 'tessellate', 'extrude', 'visibility', 'drawOrder', 'icon']

subcapas que ve QGIS, una por tipo de geometría:
  - «Red sintética (ILUSTRATIVA)» · PointZ · 1 elementos · uri /ej/src/red-sintetica.kmz|layername=Red sintética (ILUSTRATIVA)|geometrytype=Point25D
  - «Red sintética (ILUSTRATIVA)» · LineStringZ · 1 elementos · uri /ej/src/red-sintetica.kmz|layername=Red sintética (ILUSTRATIVA)|geometrytype=LineString25D

KMZ: línea · proveedor ogr · válida True · SRC EPSG:4326 · tipo LineStringZ · 1 elementos
  «RN99990030» · LineStringZ · LineString Z (-58.35 -34.62 12, -58.33 -34.635 14, -58.31 -34.65 15)
    altura de cada vértice: [12.0, 14.0, 15.0]
```

Lo que hay que anotar: el sistema (EPSG:4326), que el archivo mezcla dos tipos («Unknown (any)») y QGIS los separa, que la línea trae altura y qué campos trae. Es la ficha del archivo, antes de tocar la base.

**Pegar la línea como técnico: `src/pegar-linea.py`**, entero. Abre el proyecto `src/red.qgs` (que arma antes `src/armar-proyecto.py` con las dos subcapas y la capa `tramo` de PostGIS), pega la línea en `RN99990030` y exporta el mapa a PNG. La cuenta llega por las variables `PGUSER` y `PGPASSWORD`, así que el proyecto no guarda contraseñas. `comun.py`, con el arranque de QGIS sin pantalla, está en la misma carpeta:

```python
"""EJ-N9.3 · Abre red.qgs, pega la línea del KMZ en el tramo que no tiene dibujo (como el técnico,
con su cuenta) y exporta el mapa a PNG. Uso: python3 pegar-linea.py <captura.png>"""
import sys

from qgis.core import (QgsCoordinateReferenceSystem, QgsFeatureRequest, QgsGeometry,
                       QgsMapRendererSequentialJob, QgsMapSettings, QgsProject, QgsWkbTypes)
from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtGui import QColor

import comun

CAPTURA = sys.argv[1]
app = comun.iniciar()
proyecto = QgsProject.instance()
print("proyecto abierto:", proyecto.read(comun.PROYECTO), proyecto.fileName())
for capa in proyecto.mapLayers().values():
    print("  ", comun.describir(capa))

linea = proyecto.mapLayersByName(comun.CAPA_KMZ_LINEA)[0]
tramos = proyecto.mapLayersByName(comun.CAPA_TRAMOS)[0]

origen = next(linea.getFeatures())
g = QgsGeometry(origen.geometry())
print("línea del KMZ:", QgsWkbTypes.displayString(g.wkbType()), g.asWkt(5))

pedido = QgsFeatureRequest().setFilterExpression("\"codigo\" = 'RN99990030'")
destino = next(tramos.getFeatures(pedido))
print("tramo de destino:", destino["codigo"], "· tiene dibujo:", destino.hasGeometry())

# Intento 1: la línea tal como viene del KMZ, con altura.
tramos.startEditing()
print("intento 1 · changeGeometry con altura:", tramos.changeGeometry(destino.id(), g))
ok1 = tramos.commitChanges()
print("intento 1 · commitChanges:", ok1)
for e in tramos.commitErrors():
    print("   ", e)
ok = ok1
if not ok1:
    tramos.rollBack()
    # Intento 2: sin la altura, que la capa de destino no tiene.
    g2 = QgsGeometry(g)
    g2.get().dropZValue()
    print("intento 2 · la línea sin altura:", QgsWkbTypes.displayString(g2.wkbType()), g2.asWkt(5))
    tramos.startEditing()
    print("intento 2 · changeGeometry:", tramos.changeGeometry(destino.id(), g2))
    ok = tramos.commitChanges()
    print("intento 2 · commitChanges:", ok)
    for e in tramos.commitErrors():
        print("   ", e)

tramos.reload()
tramos.updateExtents()
for f in tramos.getFeatures():
    print(f"  {f['codigo']} · {f.geometry().asWkt(5) if f.hasGeometry() else '(sin dibujo)'} · "
          f"autor {f['modificado_por']} · {f['modificado_el'].toString('yyyy-MM-dd HH:mm:ss t')}")

# La captura: el mapa del proyecto, sin fondo de calles (ninguna tesela de internet).
ajustes = QgsMapSettings()
ajustes.setLayers([proyecto.mapLayersByName(comun.CAPA_KMZ_PUNTO)[0], linea, tramos])
ajustes.setDestinationCrs(QgsCoordinateReferenceSystem("EPSG:4326"))
extension = tramos.extent()
extension.combineExtentWith(linea.extent())
extension.grow(0.01)
ajustes.setExtent(extension)
ajustes.setOutputSize(QSize(900, 600))
ajustes.setBackgroundColor(QColor(255, 255, 255))
trabajo = QgsMapRendererSequentialJob(ajustes)
trabajo.start()
trabajo.waitForFinished()
imagen = trabajo.renderedImage()
guardada = imagen.save(CAPTURA, "PNG")
colores = {imagen.pixel(x, y) for x in range(0, imagen.width(), 2) for y in range(0, imagen.height(), 2)}
print(f"captura: {CAPTURA} · guardada {guardada} · {imagen.width()}×{imagen.height()} · "
      f"colores distintos (un píxel de cada 2×2): {len(colores)}")

proyecto.clear()
app.exitQgis()
sys.exit(0 if ok and guardada and len(colores) > 1 else 1)
```

**La falla provocada y el segundo intento** (`SALIDA.md` §3 y §6):

```text
intento 1 · changeGeometry con altura: True
intento 1 · commitChanges: False
    ERROR: 1 geometries not changed.
    
  Provider errors:
        PostGIS error while changing geometry values: ERROR:  Geometry has Z dimension but column does not
    
intento 2 · la línea sin altura: LineString LineString (-58.35 -34.62, -58.33 -34.635, -58.31 -34.65)
intento 2 · changeGeometry: True
intento 2 · commitChanges: True
    SUCCESS: 1 geometries were changed.
```

QGIS acepta el cambio mientras se edita, y la base lo rechaza al guardar. El guion descarta la altura y vuelve a guardar. Qué hace con la altura el botón de pegar del escritorio no se probó: SIN VERIFICAR. Como el KMZ y la capa están los dos en 4326, al pegar no hubo cambio de sistema; con un sistema del proyecto distinto, tampoco se probó.

**La consulta: capa, autor y fecha** (`tests/comprobar.sql`, la consulta; después, sus comprobaciones):

```sql
SELECT 'tramo'                                      AS capa,
       codigo,
       modificado_por                               AS autor,
       to_char(modificado_el AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') || ' UTC' AS fecha,
       ST_AsText(geometria, 5)                      AS geometria,
       ST_NDims(geometria)                          AS dimensiones,
       ST_SRID(geometria)                           AS srid,
       round(ST_Length(geometria::geography)::numeric, 1) AS largo_m
FROM tramo ORDER BY codigo;
```

```text
 capa  |   codigo   |  autor   |          fecha          |                       geometria                        | dimensiones | srid | largo_m
-------+------------+----------+-------------------------+--------------------------------------------------------+-------------+------+---------
 tramo | RN99990020 | postgres | 2026-12-09 15:30:54 UTC | LINESTRING(-58.4 -34.6,-58.35 -34.62)                  |           2 | 4326 |  5094.5
 tramo | RN99990030 | tecnico  | 2026-12-09 15:31:11 UTC | LINESTRING(-58.35 -34.62,-58.33 -34.635,-58.31 -34.65) |           2 | 4326 |  4952.5
```

`RN99990030` tiene ahora la línea del KMZ, en dos dimensiones, con autor `tecnico` y la fecha del servidor; `RN99990020` no cambió. La captura que exportó QGIS muestra los dos tramos de la base en azul y, encima, la línea del KMZ en rojo con su punto, sin fondo de calles:

![Los tramos de PostGIS y la línea del KMZ en QGIS](../../Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/capturas/red-en-qgis.png)

#### 5. Preguntas guía

- Te pasan `red.kmz` y te preguntan en qué sistema está. ¿Qué respondés sin abrirlo, y qué hacés para confirmarlo?
  *Pista:* parte 2, la primera pregunta (las citas de la documentación de KML), y la salida «abrir» de la parte 4.
- ¿Qué trae el KMZ que la capa del tramo no guarda, y qué hacés con cada cosa al pegar la línea?
  *Pista:* parte 2, la segunda pregunta, y la falla provocada de la parte 4.
- El técnico pega la línea y QGIS dice que la edición está bien, pero al guardar falla. ¿Quién rechazó el cambio y por qué?
  *Pista:* parte 4, el intento 1 y el párrafo que lo sigue.
- ¿Cómo comprobás que la línea quedó en el tramo correcto, con quién y cuándo?
  *Pista:* parte 4, la consulta de capa, autor y fecha.
- ¿Cuándo no hace falta convertir el KMZ para trabajar con él? ¿Y cuándo no aplica este tema? No aplica cuando la geometría nace en QGIS o en el sistema: no hay archivo que abrir.
  *Pista:* parte 2, la tercera pregunta, y la cita del flujo actual en la parte 1.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Convertí el KMZ a otro formato para poder verlo» | «Lo abrí directo en QGIS: LIBKML, EPSG:4326, dos subcapas (`PointZ`, `LineStringZ`), altura en cada vértice» |
| Pegar la línea con altura y dar por hecho que entró | Comprobar con la consulta: dos dimensiones, autor `tecnico`, la fecha del servidor |
| «El KMZ trae la red» | «El KMZ trae líneas y puntos, nombre, descripción, estilo y altura; los del organismo, además, ruta, zona, superficie, nombre y progresivas» |

**Antipatrones.** Convertir el archivo antes de mirarlo. Descartar la altura sin anotarlo. Suponer que un KMZ trae un solo tipo de geometría. Guardar la contraseña del técnico en el proyecto `.qgs`.

**Puntos clave.**
- Un KMZ es un ZIP con un `doc.kml`, en WGS 84 y en grados.
- QGIS lo abre directo y lo separa por tipo de geometría.
- La capa del tramo no guarda altura, estilo ni otros tipos: al pegar, se adapta la línea.
- La consulta de capa, autor y fecha es la prueba de que el pegado quedó.

#### 7. Anexo

**Ficha del archivo KMZ.** No tiene archivo propio: se comenta aquí (criterio de este complemento). Se llena al abrir el archivo, antes de pegar nada, y se compara con la ficha de capa de destino ([T-N9.2.1](#t-n9-2-1)).

| Campo | Pregunta que lo completa | En `red-sintetica.kmz` (EJ-N9.3) |
| --- | --- | --- |
| Origen | ¿De dónde salió: exportado del sistema vigente, de Google Earth, armado a mano? | Sintético, armado con `armar-kmz.py`. ILUSTRATIVO |
| SRC | ¿En qué sistema dice estar? | WGS 84 (EPSG:4326) |
| Tipos de geometría | ¿Qué tipos trae, y cuántos elementos de cada uno? | `LineStringZ` (1) y `PointZ` (1) |
| Altura | ¿Trae altura? ¿Qué se hace con ella? | Sí (12, 14, 15). Se descarta: la capa es 2D |
| Atributos | ¿Qué datos trae cada elemento, y cuáles tienen lugar en la capa? | Nombre (= código del tramo) y descripción |
| Destino | ¿A qué capa y a qué elemento va cada geometría? | La línea, al tramo `RN99990030`; el punto, a ninguna |

**Lista de verificación antes de pegar.**
- [ ] El sistema del archivo está anotado y coincide con el de la capa, o se sabe cómo convertirlo.
- [ ] Cada tipo de geometría tiene su capa de destino, o se deja afuera a sabiendas.
- [ ] La altura está anotada, y se sabe si la capa la guarda.
- [ ] Se pega con la cuenta del técnico, no con una cuenta de administración.
- [ ] La consulta de capa, autor y fecha confirma el cambio.

**Fuentes.** Google, documentación de KML: *KMZ Files*, [developers.google.com/kml/documentation/kmzarchives](https://developers.google.com/kml/documentation/kmzarchives), y *KML Reference*, [developers.google.com/kml/documentation/kmlreference](https://developers.google.com/kml/documentation/kmlreference), consultadas el 2026-12-09. QGIS, *Roadmap*, [qgis.org/resources/roadmap](https://qgis.org/resources/roadmap/), consultada el 2026-12-09. Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/` (`src/doc.kml`, `src/base.sql`, `src/pegar-linea.py`, `tests/comprobar.sql`, `capturas/red-en-qgis.png`, `SALIDA.md`), corrida del 2026-12-09. Plan de Trabajo de la PPS, §2.1, §2.4, Anexo C, Anexo H (fila 8) y Anexo I (Glosario).

<a id="t-n9-2-5"></a>
### T-N9.2.5 Leer el KMZ desde código

Marca PPS: complementario (prueba exploratoria) · opcional (importación) · Escenarios: E3 · Ejemplos: EJ-N9.10 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A medir, con una prueba chica y acotada, cuánto costaría que el sistema lea un KMZ y complete la geometría de un tramo, en lugar de que el técnico pegue la línea en QGIS: qué pasos exige, qué cambia en los permisos de la base y qué queda sin medir.

**Qué se necesita.** C# básico, Docker, las imágenes `mcr.microsoft.com/dotnet/sdk:10.0.403` y `postgis/postgis:18-3.7`, y el KMZ de EJ-N9.3 ([T-N9.2.4](#t-n9-2-4)).

El organismo propuso que el sistema importe los KMZ, y lo dejó fuera de lo comprometido: es una mejora opcional. Antes de construirla, el Plan de Trabajo de la PPS pide medirla con una **prueba exploratoria**, un programa pequeño hecho para aprender cuánto cuesta algo, no para quedar en el producto. Esta sección arma esa prueba en C#: lee el KMZ con lo que trae .NET, sin bibliotecas nuevas, carga la línea en un tramo de prueba que no tiene dibujo, y muestra las dos reglas que la base tiene que sostener: nunca reemplazar una geometría existente, y que la cuenta de la aplicación no pueda escribir la geometría. El resultado no es una función nueva: es un informe breve con lo medido.

#### 2. Definición

**¿Cuánto costaría que el sistema lea el KMZ, en lugar de pegar la línea en QGIS?**

**Respuesta: lo dice una prueba exploratoria: un programa chico, en una rama que no se integra, sobre una base de prueba y con un tope de horas, que termina con un informe breve.**

El Plan de Trabajo de la PPS la encarga, en el Bloque 2: «leer un archivo KMZ del organismo y cargar su línea como geometría de un tramo de prueba, en una rama que no se integra, sobre una base de prueba y con un tope de cuatro horas; termina con un informe breve» (Tarea 6).<!-- etapa 6: FPT:L695-L697 --> Una **rama que no se integra** es una rama de git cuyo código no se fusiona con la principal: sirve para probar y se descarta (las ramas, en el complemento de Entorno, [U-N6.1](#u-n6-1)<!-- etapa 6 -->). Resuelve decidir con datos: el Plan da para la importación una «estimación previa, sin medición, […] de catorce a veintiséis horas de un practicante» (Anexo A.4),<!-- etapa 6: FPT:L1345-L1346 --> y la prueba existe para reemplazar esa estimación por una medida. **Qué no es:** abrir el KMZ en QGIS ([T-N9.2.4](#t-n9-2-4)), que es el flujo de hoy y no cuesta código. Tampoco es la importación construida: la importación, si el organismo la pide, es opcional y va en el Bloque 3.

**¿Qué pasos exige la lectura, desde el archivo hasta el autor?**

**Respuesta: abrir el archivo y leer sus líneas, convertir sus coordenadas, validarlas, asociar cada línea a su tramo, y dejar que la base registre el autor.**

El Plan nombra los cinco: «lectura del archivo, conversión de coordenadas, validación, asociación al tramo y autor» (Anexo A.4).<!-- etapa 6: FPT:L1343-L1344 --> En EJ-N9.10, cada paso es una parte del código (parte 4): la lectura abre el ZIP con `System.IO.Compression` y el KML con `System.Xml.Linq`, las dos de .NET; la conversión parte cada «longitud,latitud[,altura]» y descarta la altura, sin cambiar de sistema porque el KMZ y la columna están en 4326; la validación rechaza una línea de un solo punto y una coordenada fuera de los grados; la asociación busca la línea cuyo nombre es el código del tramo; y el autor lo pone la base, con la cuenta que escribe. **Qué no es:** «leer el archivo» a secas. Leerlo es el primer paso de cinco, y el más barato: en el ejemplo, el lector entero es un archivo de 69 líneas.

**¿Qué regla no puede romper la importación?**

**Respuesta: completar sólo la geometría de un tramo que no la tiene, sin reemplazar nunca una existente.**

Es la condición con que el organismo propuso la mejora: el sistema «completa con su línea la geometría de un tramo que no la tiene, sin reemplazar nunca una existente» (Anexo A.4).<!-- etapa 6: FPT:L1341-L1342 --> Resuelve que un archivo viejo no pise el dibujo que el técnico corrigió en QGIS. En el ejemplo la cumple la misma orden de escritura, con `AND geometria IS NULL`: si el tramo ya tiene dibujo, la orden no cambia ninguna fila (parte 4, segunda corrida). **Qué no es:** una comprobación previa («primero leo, después escribo»): entre la lectura y la escritura otra cuenta puede cambiar el dato, y la regla se rompería.

**¿Qué cambia en la base si la aplicación importa?**

**Respuesta: alguna cuenta de la aplicación tiene que poder escribir la geometría, que hoy sólo escribe el técnico desde QGIS.**

El Plan lo pide estudiar porque «la aplicación pasaría a escribir la geometría» (Anexo A.4).<!-- etapa 6: FPT:L1344-L1345 --> Las cuentas por vía son de la guía 1, [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->: la de la aplicación escribe los datos de negocio y no la geometría. En EJ-N9.10, la misma importación con esa cuenta la rechaza la base con `42501: permission denied for table tramo` (parte 4, tercera corrida); la prueba usa otra cuenta, `importador_kmz`, que sólo puede cambiar la geometría. **Qué no es:** un detalle de configuración. Dar ese permiso cambia quién puede tocar el dibujo, y lo decide el diseño de las cuentas ([T-N9.3.2](#t-n9-3-2)), no la prueba.

Términos de apoyo: **prueba exploratoria**, **rama que no se integra**, **ADO.NET** (la forma básica de hablar con una base desde .NET, con órdenes SQL, sin EF Core), **Npgsql** (el proveedor de PostgreSQL para .NET; guía 1, [U-N2.2](#u-n2-2)<!-- etapa 6 -->), **`42501`** (el código de PostgreSQL para «sin permiso»). NetTopologySuite está en la guía 1, [T-N2.2.3](#t-n2-2-3)<!-- etapa 6 -->.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E3 | Mide la alternativa al pegado en QGIS: el sistema completa la línea de un tramo sin dibujo, con autor | C3: la prueba es del Bloque 2; la importación, opcional, del Bloque 3. C5: sólo actúa sobre tramos sin dibujo |
| E1, E2 | No aplica: el alta de tramos y bacheos no lee archivos | — |
| E4 | No aplica: la prueba corre en una base de prueba y no forma parte del sistema que se levanta | — |
| E5, E6 | No aplica: la captura en el camino no produce KMZ | — |
| E7 | La prueba exploratoria es una tarea con tope de horas y un entregable, el informe; su resultado entra a la decisión del organismo | — |

#### 4. Ejemplos concretos

**EJ-N9.10 (AC).** Demuestra la prueba exploratoria entera: leer el KMZ de EJ-N9.3 sin bibliotecas nuevas, cargar su línea en el tramo `RN99990030` de una base de prueba, no reemplazar una geometría existente, y el rechazo de la base cuando escribe la cuenta de la aplicación. Precondiciones: bash, Docker Engine y las imágenes `mcr.microsoft.com/dotnet/sdk:10.0.403` y `postgis/postgis:18-3.7`; el KMZ de EJ-N9.3, que se lee por ruta relativa, sin copiarlo. Resultado esperado: la primera carga da `Cargada`, la segunda `YaTeniaGeometria`, la de la cuenta de la aplicación `42501`, y las 10 pruebas en verde. Dónde: `Ejemplos/Complementos/Mapas/EJ-N9.10-Leer-KMZ/` del repositorio de guías (`README.md`, `src/`, `tests/`, `SALIDA.md`); corrida del 2026-12-09 con el SDK 10.0.403 (el de `global.json`), digest `sha256:212fe4cb…e61e`, y la imagen de PostGIS de EJ-N9.2. Paquetes, del `Directory.Packages.props` del repositorio: `NetTopologySuite` 2.6.0 y `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3, que trae Npgsql; se usa sólo Npgsql, sin EF Core. En las pruebas, `NUnit` 4.3.2. En el proyecto, esta carpeta corresponde a la rama que no se integra: ninguna otra carpeta del repositorio la usa.

Desde la raíz del repositorio de guías, el guion levanta la base de prueba y el SDK en su red, compila, corre las pruebas y las tres importaciones:

```bash
bash Ejemplos/Complementos/Mapas/EJ-N9.10-Leer-KMZ/correr.sh
```

Dentro del contenedor del SDK, desde la carpeta del ejemplo, las órdenes son estas (`paso-dotnet.sh`). El programa se conecta con la cadena de la variable `ConnectionStrings__Tramos`; el guion arma una cadena por cuenta (`ConnectionStrings__Importador` y `ConnectionStrings__App`, sin imprimirlas) y cambia de cuenta en cada importación:

```bash
KMZ=../EJ-N9.3-KMZ-En-QGIS/src/red-sintetica.kmz
dotnet build EJ-N9.10-Leer-KMZ.slnx
dotnet test EJ-N9.10-Leer-KMZ.slnx --no-build --filter "Category!=Base" --logger "console;verbosity=normal"
# 1. la importación, con la cuenta importador_kmz (rc esperado: 0)
ConnectionStrings__Tramos=$ConnectionStrings__Importador dotnet run --no-build --project src/EJ-N9.10.LeerKmz -- $KMZ RN99990030
# 2. otra vez, el mismo tramo: ya tiene geometría y no se reemplaza (rc esperado: 3)
ConnectionStrings__Tramos=$ConnectionStrings__Importador dotnet run --no-build --project src/EJ-N9.10.LeerKmz -- $KMZ RN99990030
# 3. falla provocada: la misma importación con la cuenta de la aplicación (rc esperado: 4)
ConnectionStrings__Tramos=$ConnectionStrings__App dotnet run --no-build --project src/EJ-N9.10.LeerKmz -- $KMZ RN99990030
# todas las pruebas, también las de la base
dotnet test EJ-N9.10-Leer-KMZ.slnx --no-build --logger "console;verbosity=normal"
```

**`src/EJ-N9.10.LeerKmz/LectorKmz.cs`**, entero: la lectura, la conversión y la validación.

```csharp
using System.Globalization;
using System.IO.Compression;
using System.Xml.Linq;
using NetTopologySuite.Geometries;

namespace LeerKmz;

/// <summary>Una línea leída del KMZ: su nombre, la línea en 4326 (sin altura) y si el archivo traía altura.</summary>
public sealed record LineaLeida(string Nombre, LineString Linea, bool TraiaAltura);

/// <summary>
/// Lee las líneas de un KMZ. Un KMZ es un ZIP con un KML adentro; el KML es XML con coordenadas
/// «longitud,latitud[,altura]» en WGS 84 (grados). Aquí se toman sólo las líneas (LineString):
/// los puntos y los demás elementos se ignoran.
/// </summary>
public static class LectorKmz
{
    private static readonly XNamespace Kml = "http://www.opengis.net/kml/2.2";
    private static readonly GeometryFactory Fabrica = new(new PrecisionModel(), 4326);

    public static IReadOnlyList<LineaLeida> LeerLineas(Stream kmz)
    {
        using var zip = new ZipArchive(kmz, ZipArchiveMode.Read, leaveOpen: true);
        var entrada = zip.Entries.FirstOrDefault(e => e.FullName.EndsWith(".kml", StringComparison.OrdinalIgnoreCase))
            ?? throw new FormatException("el KMZ no trae ningún archivo .kml");

        XDocument kml;
        using (var contenido = entrada.Open())
            kml = XDocument.Load(contenido);

        var lineas = new List<LineaLeida>();
        foreach (var marca in kml.Descendants(Kml + "Placemark"))
        {
            var linea = marca.Descendants(Kml + "LineString").FirstOrDefault();
            if (linea is null)
                continue;

            var nombre = ((string?)marca.Element(Kml + "name"))?.Trim() ?? "(sin nombre)";
            var texto = (string?)linea.Element(Kml + "coordinates")
                ?? throw new FormatException($"«{nombre}»: la línea no trae coordenadas");
            var (puntos, traiaAltura) = Coordenadas(texto, nombre);
            if (puntos.Length < 2)
                throw new FormatException($"«{nombre}»: una línea necesita dos puntos o más, y trae {puntos.Length}");

            lineas.Add(new LineaLeida(nombre, Fabrica.CreateLineString(puntos), traiaAltura));
        }
        return lineas;
    }

    private static (Coordinate[] Puntos, bool TraiaAltura) Coordenadas(string texto, string nombre)
    {
        var puntos = new List<Coordinate>();
        var traiaAltura = false;
        foreach (var tupla in texto.Split([' ', '\n', '\r', '\t'], StringSplitOptions.RemoveEmptyEntries))
        {
            var partes = tupla.Split(',');
            if (partes.Length is < 2 or > 3
                || !double.TryParse(partes[0], NumberStyles.Float, CultureInfo.InvariantCulture, out var lon)
                || !double.TryParse(partes[1], NumberStyles.Float, CultureInfo.InvariantCulture, out var lat))
                throw new FormatException($"«{nombre}»: «{tupla}» no es «longitud,latitud[,altura]»");
            if (lon is < -180 or > 180 || lat is < -90 or > 90)
                throw new FormatException($"«{nombre}»: «{tupla}» está fuera de los grados de WGS 84");

            traiaAltura |= partes.Length == 3;   // la altura se descarta: la columna del tramo es 2D
            puntos.Add(new Coordinate(lon, lat));
        }
        return (puntos.ToArray(), traiaAltura);
    }
}
```

Dos detalles que el novato suele pasar por alto. `CultureInfo.InvariantCulture` lee el punto decimal del KML aunque la máquina esté configurada en español, donde el separador es la coma. Y la fábrica de geometrías se crea con el SRID 4326, el del KML: la línea sale con su sistema declarado ([T-N9.2.3](#t-n9-2-3), falla F4).

**`src/EJ-N9.10.LeerKmz/ImportadorDeGeometria.cs`**, entero: la escritura, que respeta la regla de no reemplazar.

```csharp
using NetTopologySuite.Geometries;
using NetTopologySuite.IO;
using Npgsql;

namespace LeerKmz;

public enum ResultadoDeImportacion { Cargada, YaTeniaGeometria, TramoInexistente }

/// <summary>
/// Completa la geometría de un tramo que no la tiene, sin reemplazar nunca una existente.
/// El autor y la fecha no los pone el código: la base los toma de la cuenta que escribe.
/// </summary>
public sealed class ImportadorDeGeometria(NpgsqlDataSource datos)
{
    public async Task<ResultadoDeImportacion> ImportarAsync(string codigo, LineString linea, CancellationToken ct = default)
    {
        var wkt = new WKTWriter(2).Write(linea);   // dos dimensiones: sin altura

        // «AND geometria IS NULL»: la regla «nunca reemplazar» la cumple la misma orden, no una lectura previa.
        await using (var cambiar = datos.CreateCommand(
            "UPDATE tramo SET geometria = ST_GeomFromText(@wkt, 4326) WHERE codigo = @codigo AND geometria IS NULL"))
        {
            cambiar.Parameters.AddWithValue("wkt", wkt);
            cambiar.Parameters.AddWithValue("codigo", codigo);
            if (await cambiar.ExecuteNonQueryAsync(ct) == 1)
                return ResultadoDeImportacion.Cargada;
        }

        await using var buscar = datos.CreateCommand("SELECT 1 FROM tramo WHERE codigo = @codigo");
        buscar.Parameters.AddWithValue("codigo", codigo);
        return await buscar.ExecuteScalarAsync(ct) is null
            ? ResultadoDeImportacion.TramoInexistente
            : ResultadoDeImportacion.YaTeniaGeometria;
    }
}
```

**`src/EJ-N9.10.LeerKmz/Program.cs`**, entero: la asociación al tramo y lo que se imprime en cada paso.

```csharp
// EJ-N9.10 · Prueba exploratoria: leer un KMZ y cargar su línea en un tramo de prueba que no tiene geometría.
// Uso: dotnet run --project src/EJ-N9.10.LeerKmz -- <archivo.kmz> <código del tramo>
// La conexión sale de la variable ConnectionStrings__Tramos (nunca de un archivo del repo).
using LeerKmz;
using Npgsql;

if (args.Length != 2)
{
    Console.Error.WriteLine("uso: LeerKmz <archivo.kmz> <código del tramo>");
    return 1;
}
var (ruta, codigo) = (args[0], args[1]);
var conexion = Environment.GetEnvironmentVariable("ConnectionStrings__Tramos")
    ?? throw new InvalidOperationException("falta la variable ConnectionStrings__Tramos");

IReadOnlyList<LineaLeida> lineas;
await using (var archivo = File.OpenRead(ruta))
    lineas = LectorKmz.LeerLineas(archivo);

Console.WriteLine($"1. lectura: {Path.GetFileName(ruta)} trae {lineas.Count} línea(s)");
foreach (var l in lineas)
    Console.WriteLine($"   «{l.Nombre}»: {l.Linea.NumPoints} puntos, SRID {l.Linea.SRID}, traía altura: {l.TraiaAltura}, " +
                      $"largo en grados (NetTopologySuite): {l.Linea.Length:0.000000}");

var elegida = lineas.FirstOrDefault(l => l.Nombre == codigo);
if (elegida is null)
{
    Console.WriteLine($"2. asociación: ninguna línea se llama «{codigo}»");
    return 2;
}
Console.WriteLine($"2. asociación: la línea «{elegida.Nombre}» va al tramo {codigo}");

await using var datos = NpgsqlDataSource.Create(conexion);
try
{
    var resultado = await new ImportadorDeGeometria(datos).ImportarAsync(codigo, elegida.Linea);
    Console.WriteLine($"3. carga: {resultado}");

    await using var ver = datos.CreateCommand(
        "SELECT current_user, codigo, ST_AsText(geometria), round(ST_Length(geometria::geography)::numeric, 1), " +
        "modificado_por, to_char(modificado_el AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') FROM tramo WHERE codigo = @codigo");
    ver.Parameters.AddWithValue("codigo", codigo);
    await using var fila = await ver.ExecuteReaderAsync();
    if (await fila.ReadAsync())
        Console.WriteLine($"4. en la base (cuenta {fila.GetString(0)}): {fila.GetString(1)} · {fila.GetValue(2)} · " +
                          $"{fila.GetValue(3)} m · autor {fila.GetString(4)} · {fila.GetString(5)} UTC");
    return resultado == ResultadoDeImportacion.Cargada ? 0 : 3;
}
catch (PostgresException e)
{
    Console.WriteLine($"3. carga: rechazada por la base, {e.SqlState}: {e.MessageText}");
    return 4;
}
```

Las referencias del proyecto (de `EJ-N9.10.LeerKmz.csproj`; las versiones salen del `Directory.Packages.props` del repositorio):

```xml
<ItemGroup>
  <PackageReference Include="NetTopologySuite" />
  <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL" />
</ItemGroup>
```

**Las cuentas de la base de prueba** (fragmento de `src/base-de-prueba.sql`; la tabla y el disparador de autor son los de EJ-N9.3, en [T-N9.2.4](#t-n9-2-4)):

```sql
-- La cuenta de la importación: lee los tramos y sólo puede cambiar la geometría.
\getenv importador_pw IMPORTADOR_PASSWORD
CREATE ROLE importador_kmz LOGIN PASSWORD :'importador_pw';
GRANT SELECT ON tramo TO importador_kmz;
GRANT UPDATE (geometria) ON tramo TO importador_kmz;

-- La cuenta de la aplicación, como en la guía 1: escribe los datos de negocio, no la geometría.
\getenv app_pw APP_PASSWORD
CREATE ROLE app_tramos LOGIN PASSWORD :'app_pw';
GRANT SELECT, INSERT (codigo, prog_inicio_km, prog_fin_km) ON tramo TO app_tramos;
GRANT UPDATE (codigo, prog_inicio_km, prog_fin_km) ON tramo TO app_tramos;
GRANT USAGE ON SEQUENCE tramo_id_seq TO app_tramos;
```

**Las tres importaciones** (`SALIDA.md` §5). La primera, con `importador_kmz`:

```text
1. lectura: red-sintetica.kmz trae 1 línea(s)
   «RN99990030»: 3 puntos, SRID 4326, traía altura: True, largo en grados (NetTopologySuite): 0.050000
2. asociación: la línea «RN99990030» va al tramo RN99990030
3. carga: Cargada
4. en la base (cuenta importador_kmz): RN99990030 · LINESTRING(-58.35 -34.62,-58.33 -34.635,-58.31 -34.65) · 4952.5 m · autor importador_kmz · 2026-12-09 15:34:07 UTC
rc: 0 (esperado: 0)
```

La segunda, igual, sobre el mismo tramo: la línea ya está, y no se reemplaza.

```text
3. carga: YaTeniaGeometria
4. en la base (cuenta importador_kmz): RN99990030 · LINESTRING(-58.35 -34.62,-58.33 -34.635,-58.31 -34.65) · 4952.5 m · autor importador_kmz · 2026-12-09 15:34:07 UTC
rc: 3 (esperado: 3)
```

La tercera, con la cuenta de la aplicación (`app_tramos`):

```text
3. carga: rechazada por la base, 42501: permission denied for table tramo
rc: 4 (esperado: 4)
```

El largo que da NetTopologySuite, 0,05, está en grados; los 4.952,5 m los calcula la base con `geography` ([T-N9.2.3](#t-n9-2-3)). Las pruebas: 6 del lector, sin base (entre ellas, un KMZ sin `.kml` adentro, una línea de un solo punto y una coordenada fuera de los grados, rechazados con `FormatException`), y 4 contra la base de prueba (`ImportadorTests.cs`: carga con autor, no reemplaza, no crea un tramo que no existe, y la cuenta de la aplicación recibe `42501`). Las 10, en verde.

**`tests/EJ-N9.10.LeerKmz.Tests/ImportadorTests.cs`**, entero: las cuatro pruebas contra la base de prueba. Cada una parte de los mismos dos tramos, uno con dibujo y otro sin él, que prepara la cuenta de administración; la regla «nunca reemplazar» y el `42501` quedan probados aquí, no sólo vistos en una corrida. Las pruebas del lector, sin base, están en `LectorKmzTests.cs`, en la misma carpeta.

```csharp
using NetTopologySuite.Geometries;
using Npgsql;

namespace LeerKmz.Tests;

/// <summary>
/// Contra la base de prueba (PostGIS). Las conexiones llegan por variables de entorno:
/// ConnectionStrings__Admin (prepara los datos), ConnectionStrings__Importador (la cuenta de la importación)
/// y ConnectionStrings__App (la cuenta de la aplicación, que no toca la geometría).
/// </summary>
[Category("Base")]
public class ImportadorTests
{
    private static readonly GeometryFactory Fabrica = new(new PrecisionModel(), 4326);
    private static readonly LineString Linea =
        Fabrica.CreateLineString([new(-58.35, -34.62), new(-58.33, -34.635), new(-58.31, -34.65)]);

    private static NpgsqlDataSource Fuente(string cuenta) =>
        NpgsqlDataSource.Create(Environment.GetEnvironmentVariable($"ConnectionStrings__{cuenta}")
            ?? throw new InvalidOperationException($"falta ConnectionStrings__{cuenta}"));

    private static async Task<object?> Admin(string sql)
    {
        await using var datos = Fuente("Admin");
        await using var orden = datos.CreateCommand(sql);
        return await orden.ExecuteScalarAsync();
    }

    [SetUp]
    public async Task DatosDelCaso() => await Admin("""
        TRUNCATE tramo RESTART IDENTITY;
        INSERT INTO tramo (codigo, prog_inicio_km, prog_fin_km, geometria) VALUES
            ('RN99990020', 0, 12.5, ST_GeomFromText('LINESTRING(-58.4 -34.6, -58.35 -34.62)', 4326)),
            ('RN99990030', 12.5, 20, NULL);
        """);

    [Test]
    public async Task Carga_la_linea_en_un_tramo_sin_geometria_y_la_base_pone_el_autor()
    {
        await using var datos = Fuente("Importador");
        var resultado = await new ImportadorDeGeometria(datos).ImportarAsync("RN99990030", Linea);

        Assert.That(resultado, Is.EqualTo(ResultadoDeImportacion.Cargada));
        Assert.That(await Admin("SELECT ST_NPoints(geometria) FROM tramo WHERE codigo = 'RN99990030'"), Is.EqualTo(3));
        Assert.That(await Admin("SELECT modificado_por FROM tramo WHERE codigo = 'RN99990030'"), Is.EqualTo("importador_kmz"));
    }

    [Test]
    public async Task No_reemplaza_una_geometria_existente()
    {
        await using var datos = Fuente("Importador");
        var resultado = await new ImportadorDeGeometria(datos).ImportarAsync("RN99990020", Linea);

        Assert.That(resultado, Is.EqualTo(ResultadoDeImportacion.YaTeniaGeometria));
        Assert.That(await Admin("SELECT ST_AsText(geometria) FROM tramo WHERE codigo = 'RN99990020'"),
            Is.EqualTo("LINESTRING(-58.4 -34.6,-58.35 -34.62)"));
    }

    [Test]
    public async Task Un_tramo_que_no_existe_no_se_crea()
    {
        await using var datos = Fuente("Importador");
        var resultado = await new ImportadorDeGeometria(datos).ImportarAsync("RN99990099", Linea);

        Assert.That(resultado, Is.EqualTo(ResultadoDeImportacion.TramoInexistente));
        Assert.That(await Admin("SELECT count(*) FROM tramo"), Is.EqualTo(2L));
    }

    [Test]
    public async Task La_cuenta_de_la_aplicacion_no_puede_escribir_la_geometria()
    {
        await using var datos = Fuente("App");
        var e = Assert.ThrowsAsync<PostgresException>(() => new ImportadorDeGeometria(datos).ImportarAsync("RN99990030", Linea));

        Assert.That(e!.SqlState, Is.EqualTo("42501"));
        TestContext.Out.WriteLine($"{e.SqlState}: {e.MessageText}");
    }
}
```

Las cuatro pasan en la última corrida de `dotnet test`, la que suma las de la base (`SALIDA.md` §5, paso 2).

**Lo que mide la prueba** (`SALIDA.md` §4): un lector de 69 líneas sin paquetes extra, un importador de 35 y un programa de 53, y 10 pruebas; la corrida entera, con la descarga de paquetes, duró 46 s. El tiempo que lleva escribirla no se midió. Con un KMZ real del organismo no se corrió: carpetas dentro del KML, varias líneas por tramo, nombres que no coinciden con los códigos y otro SRC quedan sin medir.

#### 5. Preguntas guía

- ¿Qué pasos exige la importación, desde el archivo hasta el autor, y cuál de ellos no resolvió la prueba con un archivo real?
  *Pista:* parte 2, la segunda pregunta, y el último párrafo de la parte 4.
- ¿Cuándo no se importa una línea, aunque el archivo la traiga?
  *Pista:* parte 2, la tercera pregunta, y la segunda importación de la parte 4.
- Un compañero propone dar a la cuenta de la aplicación permiso sobre la geometría «para que la importación funcione». ¿Qué cambia en la base, y quién lo decide?
  *Pista:* parte 2, la cuarta pregunta, y la tercera importación de la parte 4.
- ¿Qué ponés en el informe de la prueba si no llegaste a cargar la línea dentro del tope de horas?
  *Pista:* parte 2, la primera pregunta (la cita del Plan), y el anexo de la parte 7.
- ¿Cuándo no aplica? Cuando el organismo no pide la importación: la prueba sirve para decidir, y la línea se sigue pegando en QGIS ([T-N9.2.4](#t-n9-2-4)).
  *Pista:* parte 2, el «qué no es» de la primera pregunta.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La prueba se fusiona con la rama principal «porque ya anda» | Queda en su rama, sobre una base de prueba; lo que vuelve es el informe |
| `SELECT` para ver si el tramo tiene dibujo y, después, `UPDATE` | Un solo `UPDATE … WHERE codigo = @codigo AND geometria IS NULL` |
| La importación corre con la cuenta de la aplicación, a la que se le dio permiso sobre la geometría sin discutirlo | Una cuenta propia que sólo cambia la geometría, y el cambio de permisos como hallazgo del informe |
| «La importación cuesta 4 horas» | «La lectura y la carga de un KMZ sintético salen con 157 líneas de C# y 10 pruebas; con un archivo real no se midió» |

**Antipatrones.** Sumar una biblioteca para leer el KMZ sin haber probado lo que trae .NET. Leer los números con la cultura de la máquina. Poner el autor desde el código. Presentar la prueba como la función terminada. Medir con un archivo sintético y no decirlo.

**Puntos clave.**
- La prueba exploratoria mide, con tope de horas y en una rama aparte; su producto es un informe.
- Cinco pasos: lectura, conversión, validación, asociación y autor.
- Nunca reemplazar una geometría existente, y que lo cumpla la misma orden.
- Si la aplicación importa, alguna cuenta suya escribe la geometría: eso cambia el diseño de las cuentas.

#### 7. Anexo

**El informe breve de la prueba exploratoria.** El Plan pide que la prueba «termina con un informe breve» y no fija su forma; esta forma es criterio de este complemento. No tiene archivo propio: se comenta aquí. Si la prueba no llega a funcionar, el informe igual se entrega, con lo que se midió. Además de los cinco pasos, el estudio de la importación tiene que responder tres cosas que el Plan nombra: si conviene aprovechar los otros datos que trae la exportación, «cuánto cuesta construirla y mantenerla», y que la geometría importada «se validaría con las mismas reglas que el resto de la red» (Anexo A.4).<!-- etapa 6: FPT:L1341-L1347 --> Por eso la tabla tiene una fila para cada una.

| Campo | Pregunta que lo completa | En EJ-N9.10 |
| --- | --- | --- |
| Qué se quiso medir | ¿Qué decisión del organismo depende de esta prueba? | El costo de que el sistema importe KMZ, frente a pegar la línea en QGIS |
| Con qué archivo | ¿Real o sintético, y qué trae? | Sintético, el de EJ-N9.3: una línea con altura y un punto |
| Los cinco pasos | ¿Qué se resolvió de cada uno: lectura, conversión, validación, asociación, autor? | Los cinco, con el archivo sintético; la conversión, sin cambio de sistema |
| Qué cambia en la base | ¿Qué permisos y qué reglas habría que tocar? | Una cuenta que escriba la geometría; «nunca reemplazar» en la misma orden |
| Validación con las reglas de la red | ¿La línea importada pasa por las mismas reglas que una dibujada en QGIS? | Escribe en la misma columna, `geometry(LineString, 4326)`, con el mismo control de tipo y sistema ([T-N9.2.1](#t-n9-2-1)) y el mismo registro de autor; otras reglas de la red no se probaron |
| Otros datos del archivo | ¿Qué más trae cada elemento, y conviene aprovecharlo? | El sintético trae sólo nombre y descripción; los datos de la exportación del sistema vigente no se midieron (hace falta el archivo real) |
| Mantenimiento | ¿Qué habría que cuidar después de construirla: cambios de formato, archivos nuevos, pruebas? | No se midió |
| Lo medido | ¿Cuántas líneas, cuántas pruebas, cuánto tiempo? | 157 líneas de C# en tres archivos, 10 pruebas; tiempo de escritura: no se midió |
| Lo que no se midió | ¿Qué podría hacer cambiar la estimación? | Un archivo real: carpetas, varias líneas por tramo, nombres distintos del código, otro sistema |
| Recomendación | ¿Conviene construirla, con qué condiciones? | La decide quien hace la prueba con el archivo real |

**Lista de verificación.**
- [ ] La prueba está en una rama que no se integra y corre contra una base de prueba.
- [ ] El informe dice si el archivo era real o sintético.
- [ ] Cada uno de los cinco pasos tiene su estado.
- [ ] Dice si conviene aprovechar los otros datos del archivo, cuánto costaría mantenerla y si la línea importada pasa las mismas reglas que el resto de la red.
- [ ] La regla «nunca reemplazar» está probada con una corrida.
- [ ] El cambio de permisos está escrito como hallazgo, no aplicado en silencio.
- [ ] Lo que no se midió está dicho.

**Fuentes.** Repositorio de guías: `Ejemplos/Complementos/Mapas/EJ-N9.10-Leer-KMZ/` (`src/`, `tests/`, `SALIDA.md`), corrida del 2026-12-09, y `Ejemplos/Complementos/Mapas/EJ-N9.3-KMZ-En-QGIS/src/red-sintetica.kmz`. Plan de Trabajo de la PPS, Tarea 6 y Anexo A.4, punto 3.
