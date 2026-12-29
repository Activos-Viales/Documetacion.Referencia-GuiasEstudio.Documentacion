<a id="u-n2-6"></a>
## U-N2.6 Respaldo y restauración

Marca PPS: complementario

**Qué es.** La base del caso ya tiene sus tablas por migraciones ([U-N2.3](#u-n2-3)) y una cuenta por vía, con sus permisos ([T-N2.2.2](#t-n2-2-2)). Si mañana esa base se rompe, las migraciones vuelven a crear las tablas y la semilla del catálogo ([T-N2.4.1](#t-n2-4-1)), pero no los tramos cargados ni los permisos de cada cuenta: ésos se pierden. Este capítulo responde dos preguntas: cómo se guarda una copia de la base que la devuelva como estaba, y qué tiene que haber en un servidor nuevo, que no tiene nada, para que esa copia vuelva con sus dueños y sus permisos. El respaldo programado, cada cuánto y dónde se guarda fuera del servidor, no se trata en la guía.

**Para quién.** El practicante del perfil A del Plan de Trabajo de la PPS (red, mapa y respaldo), que tiene que demostrar el sistema en otra computadora (E4). Para el compromiso alcanza con levantar la base desde cero; el respaldo es de los Bloques de la tarea 7 (contexto C3): «Bloques: capas, cuentas, QGIS, guía, respaldo», con la evidencia «restauración»<!-- etapa 6: PA:L390 -->. Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia: [escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->.

**Qué deja.** Volcar la base del caso en dos formatos, guardar aparte las cuentas, y restaurarla en un contenedor limpio con los mismos dueños y los mismos permisos, comprobado con una comparación y no con el código de salida. Se comprueba reproduciendo el paso 0 (el esquema) y los guiones 1 a 3 de EJ-N2.12 contra su `SALIDA.md`, y con la cláusula del Plan que evalúa esta unidad: «Restauración en contenedor limpio con permisos intactos»<!-- etapa 6: PA:L228; temario, ficha de U-N2.6, ART §5.1.3 -->.

**Qué hay que saber antes.**
- [U-N2.2](#u-n2-2) (esta guía), en especial [T-N2.2.2](#t-n2-2-2): qué es una cuenta de la base y un permiso, y la tabla vía × permiso del caso.
- [U-N2.3](#u-n2-3) (esta guía): la migración y el script idempotente ([T-N2.3.2](#t-n2-3-2)), que aquí crea el esquema de la base de ayer.
- [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno, «Contenedores, imágenes, volúmenes»): la imagen de PostGIS ([T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->) y el volumen nombrado ([T-N6.2.3](#t-n6-2-3)<!-- etapa 6 -->). Este capítulo los usa y no los vuelve a explicar.
- Leer un guion corto de `bash` (variables, `&&`, redirección con `>`): se da por sabido; ninguna unidad del temario lo enseña (deuda anotada para el temario).
- El conjunto de datos de ejemplo (zonas 1 y 2, rutas `RN9999`, `RN9998` y `RH0001`, tramos `RN99990020` y `RN99990030`) se da hecho en `Caso-De-Estudio.md` §3.1.

**Ejemplo base: EJ-N2.12, la base de ayer en un contenedor limpio.** Atraviesa el capítulo: [T-N2.6.1](#t-n2-6-1) usa su guion 1 (la base de ayer y su volcado) y [T-N2.6.2](#t-n2-6-2) sus guiones 2 y 3 (restaurar sin las cuentas y con ellas).
- **Estado:** AC, construido y corrido el 2026-12-09, con `SALIDA.md`.
- **Qué demuestra:** que el volcado trae tablas, datos, historial de migraciones, dueños y permisos, y no trae las cuentas; que sin las cuentas, y sin `ON_ERROR_STOP`, la restauración con `psql` termina con código 0 y deja la base sin un solo permiso (con `ON_ERROR_STOP` termina con 3); y que con las cuentas creadas antes los dueños y los permisos quedan iguales a los de la base de ayer, con los dos formatos.
- **Precondiciones:** las imágenes `mcr.microsoft.com/dotnet/sdk:10.0.403` (el SDK de `global.json`, con la herramienta local `dotnet-ef` 10.0.12) y `postgis/postgis:18-3.7`; la carpeta de EJ-N2.7, de la que sale el esquema sin copiarla. Las cuentas, sus claves y los datos son ILUSTRATIVOS.
- **Resultado esperado:** en el guion 2, 18 errores `role … does not exist` y código 0; en el guion 3, «dueños y permisos: iguales» dos veces, una con `psql` y otra con `pg_restore`.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/` del repositorio de guías, con `README.md` (las órdenes) y `SALIDA.md` (pasos 0 a 3.5), corrida del 2026-12-09 con PostgreSQL 18.7 (la versión sale de la cabecera del volcado), imagen `postgis/postgis:18-3.7` con digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (`SALIDA.md`, «Qué se corrió»); revisión `aa7a889`.

```mermaid
flowchart LR
  subgraph A["Contenedor de ayer"]
    O[("base tramos<br/>volumen guias-ej-n2-12-origen")]
  end
  subgraph R["Volumen guias-ej-n2-12-respaldo"]
    S["tramos.sql<br/>texto"]
    D["tramos.dump<br/>personalizado"]
    P["permisos-origen.txt"]
  end
  O -->|pg_dump| S
  O -->|pg_dump --format=custom| D
  O -->|"\dt y \dp"| P
  C["sql/cuentas.sql<br/>en el repositorio"] -->|primero| L[("contenedor limpio")]
  S -->|psql| L
  D -->|pg_restore| L
  L -->|diff con| P
```

El volumen de la base de ayer se borra entre el guion 1 y los otros dos: así se simula que la base se rompió. El respaldo queda en otro volumen, y las cuentas, en un script del repositorio.

**Temas.** [T-N2.6.1 Volcado lógico](#t-n2-6-1) · [T-N2.6.2 Restauración](#t-n2-6-2)

<a id="t-n2-6-1"></a>
### T-N2.6.1 Volcado lógico

Marca PPS: complementario · Escenarios: E4 · Ejemplos: EJ-N2.12 (AC, con `SALIDA.md`, guion 1; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A guardar la base del caso en un archivo que la vuelve a crear como estaba, a elegir entre los dos formatos de ese archivo y a saber qué queda afuera de él.

**Qué se necesita.** Una base con tablas, datos y cuentas con permisos, como la de [T-N2.2.2](#t-n2-2-2), en un contenedor con su volumen ([T-N6.2.3](#t-n6-2-3)<!-- etapa 6 -->).

Una base se pierde de muchas formas: se borra el volumen, una migración mal leída tira una columna, alguien corre un `DELETE` sin `WHERE`. Las migraciones vuelven a crear las tablas y la semilla del catálogo ([T-N2.4.1](#t-n2-4-1)), pero no los datos cargados después, ni lo que entró desde QGIS, ni los permisos. En EJ-N2.7, la migración `Inicial` deja las tablas vacías (`SALIDA.md` de EJ-N2.12, paso 0). El volcado lógico guarda la base entera en un archivo: estructura, datos, dueños y permisos. Esta sección muestra qué trae ese archivo, línea por línea, en la base del caso, y qué no trae: las cuentas. Lo que no trae es justo lo que la restauración tiene que preparar antes ([T-N2.6.2](#t-n2-6-2)).

#### 2. Definición

**¿Cómo vuelvo a tener la base de ayer si hoy se rompe?**

**Respuesta: con un volcado lógico, un archivo que escribe `pg_dump` con las órdenes que vuelven a crear la base como estaba en el momento de volcarla.**

Resuelve recuperar la base entera, no sólo su forma: la documentación de PostgreSQL lo describe como «a file with SQL commands that, when fed back to the server, will recreate the database in the same state as it was at the time of the dump» (PostgreSQL 18, *SQL Dump*). `pg_dump` es el programa de PostgreSQL que escribe ese archivo; se corre mientras la base está en uso: «It makes consistent exports even if the database is being used concurrently» (PostgreSQL 18, *pg_dump*). **Qué no es:** no es una migración. El script de la migración `Inicial` de EJ-N2.7 sólo crea las tablas vacías y anota la migración en el historial (`SALIDA.md`, paso 0); el volcado de la misma base trae, además, las filas de cada tabla (`COPY`), los dueños (`OWNER TO`) y los permisos (`GRANT`) (paso 1.7). Tampoco es copiar la carpeta de datos del servidor o su volumen: esas copias son «extremely server-version-specific», mientras que la salida de `pg_dump` «can generally be re-loaded into newer versions of PostgreSQL» (*SQL Dump*). El ejemplo no restauró en otra versión: lo segundo queda como cita, sin medir.

**¿En qué forma queda la copia, y qué programa la devuelve a la base?**

**Respuesta: en texto, un script SQL que corre `psql`, o en formato personalizado, un archivo comprimido que sólo lee `pg_restore`.**

`psql` es el cliente de terminal de PostgreSQL: lee órdenes SQL y las manda al servidor. El formato de texto se abre con cualquier editor y se restaura con `psql`. El personalizado (`pg_dump --format=custom`) «is not a script for psql, but instead must be restored with pg_restore» (*SQL Dump*); va «compressed by default» y permite elegir y reordenar lo que se restaura (*pg_dump*). Además, `pg_restore --list` lee su índice sin restaurarlo. **Qué no es:** el formato no cambia lo que se guarda. EJ-N2.12 restauró los dos volcados de la misma base y los dos dieron los mismos dueños, permisos y filas (pasos 3.3 y 3.5). En la base del caso, chica, el personalizado ocupa 8.614 bytes y el de texto 6.416 (paso 1.6): comprimir no lo achicó. Con una base grande puede ser al revés: SIN VERIFICAR.

**¿Qué parte de lo que la base usa todo el tiempo no viaja en la copia?**

**Respuesta: las cuentas (en PostgreSQL, los roles): son del servidor, no de la base, y `pg_dump` no las vuelca.**

Un **rol** es la cuenta de PostgreSQL con que se entra al servidor y que puede ser dueña de tablas o recibir permisos ([T-N2.2.2](#t-n2-2-2)). La documentación lo dice así: `pg_dump` «does not dump information about roles or tablespaces (because those are cluster-wide rather than per-database)», y para eso está `pg_dumpall`, que «preserves cluster-wide data such as role and tablespace definitions» (*SQL Dump*). En EJ-N2.12, el volcado nombra las cuatro cuentas en sus `OWNER TO` y sus `GRANT`, pero `grep -c "CREATE ROLE"` da 0 (paso 1.7). **Qué no es:** los permisos sí viajan. Los `GRANT` de cada tabla, también los de una sola columna, son de la base y van en el volcado; lo que no va es la cuenta que los recibe. El artefacto de esta sección es, entonces, un par: el volcado y el script de las cuentas. Qué tiene que existir en el servidor nuevo antes de usar ese par es la pregunta de [T-N2.6.2](#t-n2-6-2).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Los tramos dados de alta y su consulta viajan en el volcado: las filas de `Tramos`, `Rutas` y `Zonas` | — |
| E2 | Los bacheos viajarían igual, como otra tabla; EJ-N2.12 no tiene la tabla del bacheo: SIN VERIFICAR en el caso | — |
| E3 | Los permisos por columna del técnico (código y ruta) viajan en el volcado (paso 1.7, dos `GRANT UPDATE(…)`); la geometría no está en el esquema de EJ-N2.7, y su volcado no se probó | C3: la cuenta del técnico es de los Bloques |
| E4 | El volcado es lo que se lleva a la otra computadora cuando la base tiene que volver con sus datos, no vacía | C3: en el compromiso se levanta desde cero, con migraciones y semilla; el respaldo es de los Bloques<!-- etapa 6: PA:L390 --> |
| E5 a E7 · No aplica | E5 y E6 no tienen base propia en la guía 1; E7 es anterior al código | — |

En C1 no hay diferencia: con el desarrollo tradicional o con SDD, el volcado se hace igual (temario, detalle del núcleo, «Metodología»: «B y C no difieren»<!-- etapa 6: `DET` §3.6 -->). Con C, la especificación puede pedir la restauración como criterio de aceptación de E4.

#### 4. Ejemplos concretos

**EJ-N2.12, guion 1: la base de ayer y su volcado (AC, con `SALIDA.md`; ver la apertura).** Precondiciones: el esquema generado con el SDK (paso 0) y el contenedor de PostGIS con dos volúmenes, uno para la base y otro para el respaldo. Resultado esperado: dos archivos de volcado, el texto con 4 `OWNER TO`, 4 `COPY` y 14 `GRANT`, y ninguna cuenta adentro. Dónde: `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/`, `1-origen.sh` y `SALIDA.md`, pasos 1.1 a 1.9.

**La base de ayer.** Cuatro cuentas, una por vía y la dueña del esquema. Los dos scripts que se escriben a mano, completos:

```sql
-- sql/cuentas.sql: las cuentas de la base del caso. Las claves son ILUSTRATIVAS.
CREATE ROLE tramos_duenio   LOGIN PASSWORD 'guias-duenio';   -- dueña de las tablas: aplica las migraciones
CREATE ROLE tramos_app      LOGIN PASSWORD 'guias-app';      -- la aplicación: lee, da de alta y modifica tramos; no borra
CREATE ROLE tramos_tecnico  LOGIN PASSWORD 'guias-tecnico';  -- el técnico QGIS: da de alta tramos y corrige su código y su ruta
CREATE ROLE tramos_consulta LOGIN PASSWORD 'guias-consulta'; -- consulta: sólo lee
```

```sql
-- sql/permisos.sql: lo que puede cada cuenta sobre las tablas que creó la migración. Lo corre la dueña.
GRANT SELECT ON ALL TABLES IN SCHEMA public TO tramos_app, tramos_tecnico, tramos_consulta;
GRANT INSERT, UPDATE ON "Tramos" TO tramos_app;
GRANT INSERT ON "Tramos" TO tramos_tecnico;
GRANT UPDATE ("Codigo", "RutaCodigo") ON "Tramos" TO tramos_tecnico;
```

Los permisos traducen la tabla de cuentas del Plan («App (servicio): lee y escribe según nivel; no toca geometría, no borra físicamente, no cambia estructura. Técnico: alta de tramos, geometría, ruta y código; nada más. Consulta: lee todo; no modifica ni lee cuentas de la app»)<!-- etapa 6: PA:L262 --> sobre el esquema de EJ-N2.7, que no tiene geometría. Los nombres de las cuentas son de este ejemplo; la sonda de EJ-N2.10 usa otro nombre para la de la aplicación, `app_tramos` ([T-N2.2.2](#t-n2-2-2)). Los datos son los del conjunto de ejemplo del caso:

```sql
-- sql/datos.sql: zonas y rutas, que carga la dueña (ILUSTRATIVO).
INSERT INTO "Zonas" ("Id", "Nombre") VALUES (1, 'Zona Norte'), (2, 'Zona Sur');
INSERT INTO "Rutas" ("Codigo", "Nombre", "ZonaId") VALUES
    ('RN9999', 'Ruta de ejemplo', 1),
    ('RN9998', 'Ruta del puerto', 1),
    ('RH0001', 'Ruta del sur', 2);
```

```sql
-- sql/tramos.sql: los dos tramos, dados de alta con la cuenta de la aplicación.
-- Superficie: 1 = pavimentada, 2 = no pavimentada (el enum de Domain).
INSERT INTO "Tramos" ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo") VALUES
    ('3f1c2a10-0000-4000-8000-000000000020', 'RN99990020', 1, 0, 12.5, 'RN9999'),
    ('3f1c2a10-0000-4000-8000-000000000030', 'RN99990030', 2, 12.5, 20, 'RN9999');
```

El esquema no se escribe a mano: sale de la migración `Inicial` de EJ-N2.7 con `dotnet ef migrations script --idempotent` ([T-N2.3.2](#t-n2-3-2)), sin copiar ni cambiar esa carpeta. Las órdenes, desde la raíz del repositorio, son las del `README.md` del ejemplo. Primero el paso 0, el esquema, con el SDK; deja `generado/esquema.sql`, que el guion 1 aplica. La carpeta `generado/` no se versiona: sin este paso, el guion 1 no tiene esquema.

Las opciones de `docker run` (`--rm`, `-e`, `--tmpfs`, `--network`, `-v`) se explican en [U-N6.2](#u-n6-2), la unidad dueña; aquí van sólo las órdenes de este ejemplo.

```bash
# 0. el esquema: el script de las migraciones de EJ-N2.7 (la cadena de conexión tiene que estar puesta; nadie la abre)
docker run --rm -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash -c 'dotnet tool restore \
    && dotnet build ../EJ-N2.7-Esquema-Desde-Diccionario/src/EJ-N2.7.Tramos.WebAPI \
    && dotnet ef migrations script --idempotent \
    --project ../EJ-N2.7-Esquema-Desde-Diccionario/src/EJ-N2.7.Tramos.Infrastructure \
    --startup-project ../EJ-N2.7-Esquema-Desde-Diccionario/src/EJ-N2.7.Tramos.WebAPI --no-build -o generado/esquema.sql'
```

Después, el guion 1:

```bash
# la base de ayer guarda sus datos en un volumen, y el respaldo en otro
cd Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion
docker run --rm --network none -e POSTGRES_PASSWORD=guias \
  -v guias-ej-n2-12-origen:/var/lib/postgresql -v guias-ej-n2-12-respaldo:/respaldo \
  -v "$PWD":/ej:ro -w /ej postgis/postgis:18-3.7 bash 1-origen.sh
```

Tres opciones, en breve: `--network none` deja el contenedor sin red ([T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->); `-v "$PWD":/ej:ro` monta la carpeta del ejemplo en `/ej`, de sólo lectura (`:ro`; el montaje lo explica [T-N6.2.3](#t-n6-2-3)<!-- etapa 6 -->), y `-w /ej` hace de `/ej` la carpeta de trabajo, donde el guion encuentra `sql/` y `generado/`.

Dentro del contenedor, el guion arranca el servidor de la imagen y administra como `postgres` por el socket local, sin clave; cada cuenta del caso entra, en cambio, por TCP (`-h 127.0.0.1`) con su clave, como entraría la aplicación (`comun.sh`). Por eso las órdenes de abajo no llevan cuenta: fuera del guion, hay que arrancar el servidor y entrar como `postgres`. El guion crea las cuentas, crea la base con su dueña (`createdb --owner=tramos_duenio tramos`), aplica el esquema, los permisos y los datos, y guarda los dueños y los permisos de la base de ayer para compararlos después (`\dt` lista las tablas con su dueño; `\dp`, sus permisos). El volcado, en los dos formatos, son dos órdenes:

```bash
pg_dump -d tramos -f /respaldo/tramos.sql                    # texto
pg_dump -d tramos --format=custom -f /respaldo/tramos.dump   # personalizado
```

**Qué trae el volcado de texto** (`SALIDA.md`, paso 1.7, recortado: se omiten las líneas de `Rutas` y `Zonas`, y las de `__EFMigrationsHistory` salvo su `COPY`; repiten la forma de las de `Tramos`):

```text
$ grep -nE "^(CREATE TABLE|ALTER TABLE .* OWNER TO|GRANT|COPY)" /respaldo/tramos.sql
43:CREATE TABLE public."Tramos" (
54:ALTER TABLE public."Tramos" OWNER TO tramos_duenio;
...
95:COPY public."Tramos" ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo") FROM stdin;
...
115:COPY public."__EFMigrationsHistory" ("MigrationId", "ProductVersion") FROM stdin;
...
209:GRANT SELECT,INSERT,UPDATE ON TABLE public."Tramos" TO tramos_app;
210:GRANT SELECT,INSERT ON TABLE public."Tramos" TO tramos_tecnico;
211:GRANT SELECT ON TABLE public."Tramos" TO tramos_consulta;
218:GRANT UPDATE("Codigo") ON TABLE public."Tramos" TO tramos_tecnico;
225:GRANT UPDATE("RutaCodigo") ON TABLE public."Tramos" TO tramos_tecnico;
...
$ grep -c "CREATE ROLE" /respaldo/tramos.sql
0
```

En total, 4 `CREATE TABLE`, 4 `OWNER TO`, 4 `COPY` y 14 `GRANT`, 2 de ellos por columna. El `COPY` de `__EFMigrationsHistory` lleva el historial: la base restaurada sabe qué migraciones tiene. Y ninguna cuenta.

**Leer el volcado personalizado sin restaurarlo** (paso 1.8, recortado):

```text
$ pg_restore --list /respaldo/tramos.dump
; Archive created at 2026-12-09 09:59:06 UTC
;     dbname: tramos
;     TOC Entries: 28
;     Compression: gzip
;     Dump Version: 1.16-0
;     Format: CUSTOM
;     Integer: 4 bytes
;     Offset: 8 bytes
;     Dumped from database version: 18.7 (Debian 18.7-1.pgdg13+5)
;     Dumped by pg_dump version: 18.7 (Debian 18.7-1.pgdg13+5)
...
222; 1259 19041 TABLE public Tramos tramos_duenio
3473; 0 0 ACL public TABLE "Tramos" tramos_duenio
3474; 0 0 ACL public COLUMN "Tramos"."Codigo" tramos_duenio
...
3465; 0 19041 TABLE DATA public Tramos tramos_duenio
```

Cada línea es una entrada del índice (TOC, *table of contents*): la tabla, sus permisos (`ACL`, la lista de acceso), sus datos (`TABLE DATA`), sus restricciones e índices. Prueba que el archivo se lee y qué trae; no prueba que se pueda restaurar: eso lo prueba [T-N2.6.2](#t-n2-6-2).

**Las cuentas, aparte** (paso 1.9, recortado):

```text
$ pg_dumpall --roles-only --no-role-passwords
...
CREATE ROLE tramos_app;
ALTER ROLE tramos_app WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
...
CREATE ROLE tramos_tecnico;
ALTER ROLE tramos_tecnico WITH NOSUPERUSER INHERIT NOCREATEROLE NOCREATEDB LOGIN NOREPLICATION NOBYPASSRLS;
```

Con `--no-role-passwords` sale sin claves. Trae también `postgres`, la cuenta de administración de la imagen, y dos líneas `\restrict` y `\unrestrict` con una clave. Que es al azar lo dice la documentación: «If no restrict key is specified, pg_dumpall will generate a random one as needed» (PostgreSQL 18, *pg_dumpall*, opción `--restrict-key`); EJ-N2.12 la vio una sola vez, y que cambie de una corrida a otra no se midió. En EJ-N2.12 las cuentas no se restauran desde esta salida: viven en `sql/cuentas.sql`, versionado, y se corre el mismo script en los dos lados. Es un criterio de esta guía, y deja abierta la cuestión de las claves (parte 6).

**Lo que este ejemplo no muestra:** la geometría (el esquema de EJ-N2.7 no tiene columnas de PostGIS), el respaldo programado y su retención, y la copia del volcado fuera de la computadora.

#### 5. Preguntas guía

- ¿Qué trae el volcado que la migración no trae? Respondé con dos salidas: el script de `Inicial` (paso 0) y el `grep` del volcado (paso 1.7).
  - *Pista:* el paso 0 y «Qué trae el volcado de texto» (paso 1.7), en [T-N2.6.1, parte 4](#t-n2-6-1), leídos con el tercer bloque de la parte 2.
- ¿Cómo sé que el respaldo sirve sin restaurarlo?
  - *Pista:* «Leer el volcado personalizado sin restaurarlo», en [T-N2.6.1, parte 4](#t-n2-6-1) (paso 1.8), y el segundo bloque de [T-N2.6.2, parte 2](#t-n2-6-2).
- Un compañero te pasa `tramos.dump` y te dice «es el respaldo de ayer». ¿Qué te falta para restaurarlo con sus permisos, y dónde lo buscás?
  - *Pista:* el tercer bloque de [T-N2.6.1, parte 2](#t-n2-6-1) y «Las cuentas, aparte» en la parte 4 (paso 1.9).
- ¿Cuándo no aplica? Cuando la base no tiene nada que no se pueda volver a crear: una base de prueba que nace de las migraciones y la semilla ([T-N2.4.1](#t-n2-4-1)) y se borra al terminar. Ahí alcanza con migrar.
  - *Pista:* la parte 3 de [T-N2.6.1](#t-n2-6-1) y el primer bloque de [T-N2.4.1, parte 2](#t-n2-4-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Tengo las migraciones en el repositorio: ése es mi respaldo» | «Las migraciones me dan las tablas y la semilla del catálogo; el volcado me da, además, los tramos cargados, los dueños y los permisos» |
| El volcado queda en el mismo volumen que la base | El volcado queda en otro lugar: en el ejemplo, otro volumen; en el proyecto, fuera de la computadora (sin probar en la guía) |
| Un solo archivo, `tramos.dump`, y nada más | El volcado y el script de las cuentas, juntos |
| «Hice el volcado, terminó con 0, está todo» | «Lo restauré en un contenedor limpio y comparé los dueños y los permisos» ([T-N2.6.2](#t-n2-6-2)); el Plan pide un «respaldo probado una vez con cuentas y permisos»<!-- etapa 6: PA:L269 --> |

**Antipatrones.** Confundir la migración con el respaldo; guardar la copia en el mismo lugar que puede romperse; volcar sin saber qué cuentas nombra el volcado; dar por bueno un respaldo que nunca se restauró.

**Puntos clave.**
- `pg_dump` guarda la base entera: estructura, datos, historial de migraciones, dueños y permisos.
- Dos formatos: texto, que restaura `psql`; personalizado, que restaura `pg_restore` y deja leer su índice.
- Las cuentas no viajan en el volcado: van aparte, en un script o con `pg_dumpall --roles-only`.

#### 7. Anexo

Plantilla comentada de la ficha de respaldo, un artefacto sin archivo propio en la guía (criterio de esta guía):

| Campo | Pregunta que lo completa | En EJ-N2.12 |
| --- | --- | --- |
| Base | ¿Qué base se vuelca, y en qué servidor y versión? | `tramos`, PostgreSQL 18.7 |
| Formato | ¿Texto, para leerlo y correrlo con `psql`, o personalizado, para elegir qué restaurar con `pg_restore`? | Los dos |
| Quién vuelca | ¿Con qué cuenta se corre `pg_dump`, y puede leer todas las tablas? | `postgres`, dentro del contenedor |
| Dónde queda | ¿Sobrevive la copia si se pierde el volumen de la base? | Otro volumen; fuera de la computadora, sin probar |
| Las cuentas | ¿Qué cuentas nombra el volcado, y dónde está el script que las crea? ¿Sin claves? | `sql/cuentas.sql`, versionado; las claves, ILUSTRATIVAS |
| Cada cuánto | ¿Cuántos datos se pueden perder como mucho? | No lo trata el ejemplo |
| Cómo se prueba | ¿Cuándo se restauró por última vez, y dónde está la comparación? | Guion 3: «dueños y permisos: iguales» |

**Lista de verificación.**
- [ ] El volcado de texto tiene un `COPY` por tabla, también `__EFMigrationsHistory`.
- [ ] Cada cuenta que aparece en un `OWNER TO` o en un `GRANT` está en el script de las cuentas.
- [ ] `pg_restore --list` lee el volcado personalizado.
- [ ] La copia no está en el mismo volumen que la base.
- [ ] El respaldo se restauró al menos una vez en un contenedor limpio ([T-N2.6.2](#t-n2-6-2)).

**Fuentes.**
- PostgreSQL 18, *SQL Dump*: https://www.postgresql.org/docs/18/backup-dump.html, consultada el 2026-12-09 (documentación 18.7).
- PostgreSQL 18, *pg_dump*: https://www.postgresql.org/docs/18/app-pgdump.html, consultada el 2026-12-09.
- PostgreSQL 18, *pg_dumpall*: https://www.postgresql.org/docs/18/app-pg-dumpall.html, consultada el 2026-12-09 (documentación 18.7).
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/` (`README.md`, `sql/`, `comun.sh`, `1-origen.sh`, `SALIDA.md`, pasos 0 a 1.9, 2026-12-09), revisión `aa7a889`.

<a id="t-n2-6-2"></a>
### T-N2.6.2 Restauración

Marca PPS: complementario · Escenarios: E4 · Ejemplos: EJ-N2.12 (AC, con `SALIDA.md`, guiones 2 y 3; ver la apertura); EJ-N2.I (AC, integración parcial, con `SALIDA.md`; su alcance, en la parte 4)

#### 1. Resumen ejecutivo

**Qué se aprende.** A preparar un servidor nuevo para recibir el volcado, a restaurar cada formato con su herramienta y a comprobar que los dueños y los permisos volvieron, sin fiarse del código de salida.

**Qué se necesita.** El volcado y el script de las cuentas de [T-N2.6.1](#t-n2-6-1); un contenedor de PostGIS nuevo, sin datos ([T-N6.2.2](#t-n6-2-2)<!-- etapa 6 -->).

Restaurar parece la mitad fácil: se le da el archivo a `psql` y listo. EJ-N2.12 muestra que no. Si las cuentas no existen en el servidor nuevo, `psql`, corrido sin más opciones (sin `ON_ERROR_STOP`), muestra 18 errores y termina con código 0; los datos llegan completos, pero las tablas quedan de la cuenta de administración y nadie más tiene permisos. La aplicación ni siquiera puede entrar. Esta sección provoca esa falla, la corrige creando las cuentas primero y deja la comparación que dice si la base volvió como estaba. Es lo que pide la evaluación del Plan: «Restauración en contenedor limpio con permisos intactos»<!-- etapa 6: PA:L228 -->.

#### 2. Definición

**¿Qué tiene que existir en el contenedor limpio antes de cargar el volcado?**

**Respuesta: las cuentas que son dueñas de algo o reciben permisos en el volcado, y una base vacía creada para recibirlo.**

Un **contenedor limpio** es un contenedor nuevo de la misma imagen, con la carpeta de datos vacía: en EJ-N2.12, sin volumen, con los datos en memoria (`--tmpfs`). Al arrancar sólo tiene la cuenta de administración de la imagen, `postgres`, que es superusuario: la cuenta que puede todo en el servidor (paso 2.1). La documentación pone la condición: «Before restoring an SQL dump, all the users who own objects or were granted permissions on objects in the dumped database must already exist. If they do not, the restore will fail to recreate the objects with the original ownership and/or permissions» (PostgreSQL 18, *SQL Dump*). Y la base tampoco la crea el volcado de texto: «The database dbname will not be created by this command, so you must create it yourself from template0 before executing psql» (*SQL Dump*). **Qué no es:** no es el volcado. El volcado nombra las cuentas, pero no las crea ([T-N2.6.1](#t-n2-6-1): ningún `CREATE ROLE`); lo que tiene que existir antes es justo lo que el volcado no trae.

**¿Cómo sé que la base volvió con los mismos dueños y permisos, si la orden terminó bien?**

**Respuesta: comparando los dueños y los permisos guardados de la base de ayer con los de la restaurada, y pidiéndole a la herramienta que se detenga en el primer error.**

Resuelve la falla silenciosa. La documentación lo avisa: «By default, the psql script will continue to execute after an SQL error is encountered. You might wish to run psql with the ON_ERROR_STOP variable set to alter that behavior and have psql exit with an exit status of 3 if an SQL error occurs» (*SQL Dump*). `pg_restore` hace lo mismo por omisión: «The default is to continue and to display a count of errors at the end of the restoration», salvo con `--exit-on-error` (PostgreSQL 18, *pg_restore*). **Qué no es:** el código de salida. El código de salida es el número que devuelve una orden al terminar (0 dice que terminó bien); en EJ-N2.12, `psql` sin `ON_ERROR_STOP` mostró 18 errores y devolvió 0 (paso 2.3). Detenerse en el primer error tampoco basta solo: evita seguir con una base a medias, pero no dice si lo que quedó es igual a lo de ayer. Eso lo dice la comparación.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Después de restaurar, la cuenta de consulta lee los tramos y no los modifica, como antes (paso 3.4) | — |
| E2 | No cambia el procedimiento: la tabla del bacheo sería una más; no está en el ejemplo | — |
| E3 | El técnico vuelve a poder corregir la ruta, y no la superficie, porque su permiso por columna volvió (paso 3.4) | C3: la cuenta del técnico es de los Bloques |
| E4 | La restauración en un contenedor limpio es la evidencia de la cláusula 12 del Plan<!-- etapa 6: PA:L228 -->. Con Compose, sobre el servicio y el volumen del sistema entero, la aplica [T-N6.5.3](#t-n6-5-3)<!-- etapa 6 -->, que no repite el procedimiento | C3: en los Bloques; el compromiso levanta desde cero con migraciones ([U-N2.3](#u-n2-3)) |
| E5 a E7 · No aplica | E5 y E6 no tienen base propia en la guía 1; E7 es anterior al código | — |

En C1 no hay diferencia entre B y C (temario, detalle del núcleo, «Metodología»: «B y C no difieren»<!-- etapa 6: `DET` §3.6 -->). Con C, la comparación de dueños y permisos es un buen criterio de aceptación de la especificación, porque se puede correr.

#### 4. Ejemplos concretos

**EJ-N2.12, guiones 2 y 3: el contenedor limpio, sin las cuentas y con ellas (AC, con `SALIDA.md`; ver la apertura).** Precondiciones: el respaldo del guion 1 en su volumen; la base de ayer, borrada. Resultado esperado: la falla del guion 2 con código 0 y la base sin permisos; en el guion 3, «dueños y permisos: iguales» con los dos formatos. Dónde: `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/`, `2-restaurar-sin-cuentas.sh`, `3-restaurar-con-cuentas.sh`, `probar-permisos.sh` y `SALIDA.md`, pasos 2.1 a 3.5. Los dos guiones cambian una sola cosa: las cuentas.

Las órdenes, desde la carpeta del ejemplo:

```bash
# la base se rompe: se borra su volumen; el respaldo queda en el otro
docker volume rm guias-ej-n2-12-origen

# 2. falla provocada y 3. restauración, cada una en un contenedor limpio (datos en memoria)
docker run --rm --network none -e POSTGRES_PASSWORD=guias --tmpfs /var/lib/postgresql \
  -v guias-ej-n2-12-respaldo:/respaldo:ro -v "$PWD":/ej:ro -w /ej postgis/postgis:18-3.7 bash 2-restaurar-sin-cuentas.sh
docker run --rm --network none -e POSTGRES_PASSWORD=guias --tmpfs /var/lib/postgresql \
  -v guias-ej-n2-12-respaldo:/respaldo:ro -v "$PWD":/ej:ro -w /ej postgis/postgis:18-3.7 bash 3-restaurar-con-cuentas.sh

# al terminar
docker volume rm guias-ej-n2-12-respaldo
```

Los contenedores de PostGIS corren con el usuario de la imagen, sin `--user`: el servidor tiene que ser dueño de su carpeta de datos (`README.md` del ejemplo).

**La falla provocada: sin las cuentas.** Con `ON_ERROR_STOP`, `psql` se detiene en el primer error y deja la base a medias, con una tabla de `postgres` (paso 2.2):

```text
$ psql -X -q -v ON_ERROR_STOP=1 -d tramos -f /respaldo/tramos.sql
psql:/respaldo/tramos.sql:37: ERROR:  role "tramos_duenio" does not exist
[rc=3]
```

Sin `ON_ERROR_STOP`, sobre una base nueva, sigue hasta el final (paso 2.3, recortado):

```text
$ psql -X -q -d tramos -f /respaldo/tramos.sql
psql:/respaldo/tramos.sql:37: ERROR:  role "tramos_duenio" does not exist
psql:/respaldo/tramos.sql:54: ERROR:  role "tramos_duenio" does not exist
...
psql:/respaldo/tramos.sql:243: ERROR:  role "tramos_consulta" does not exist
[rc=0]
```

Son 18 errores: los 4 `OWNER TO` y los 14 `GRANT`. Y el código es 0. Lo que quedó (paso 2.4): las filas, completas (2 zonas, 3 rutas, 2 tramos y 1 migración); las 4 tablas, de `postgres`; la columna de permisos de `\dp`, vacía en las 4; y la aplicación, afuera:

```text
$ PGPASSWORD=guias-app psql -h 127.0.0.1 -U tramos_app -d tramos <<SQL
SELECT count(*) FROM "Tramos";
SQL
psql: error: connection to server at "127.0.0.1", port 5432 failed: FATAL:  role "tramos_app" does not exist
```

Quien mire sólo las filas ve la base de ayer. Quien mire `\dp`, no.

**Con las cuentas creadas antes.** El guion 3 corre primero el mismo `sql/cuentas.sql` de la base de ayer, crea la base vacía con la misma dueña y restaura el volcado de texto con la dueña, sin superusuario (pasos 3.1 a 3.3). Como en el guion 1, las órdenes sin `-U` van como `postgres` por el socket, y la dueña entra por TCP con su clave ([T-N2.6.1](#t-n2-6-1), parte 4):

```bash
psql -X -v ON_ERROR_STOP=1 -f sql/cuentas.sql
createdb -T template0 --owner=tramos_duenio tramos
PGPASSWORD=guias-duenio psql -X -q -v ON_ERROR_STOP=1 -h 127.0.0.1 -U tramos_duenio -d tramos -f /respaldo/tramos.sql
psql -X -d tramos -c "\dt" -c "\dp" > /tmp/permisos-destino.txt
diff /respaldo/permisos-origen.txt /tmp/permisos-destino.txt && echo "dueños y permisos: iguales"
```

```text
dueños y permisos: iguales
[rc=0]
```

`diff` compara los dos archivos línea por línea y no imprime nada si son iguales. El archivo de la base de ayer, guardado en el guion 1, dice, para `Tramos` (paso 1.4, recortado):

```text
 Schema |         Name          | Type  |          Access privileges           |        Column privileges         | Policies 
--------+-----------------------+-------+--------------------------------------+----------------------------------+----------
 public | Tramos                | table | tramos_duenio=arwdDxtm/tramos_duenio+| Codigo:                         +| 
        |                       |       | tramos_app=arw/tramos_duenio        +|   tramos_tecnico=w/tramos_duenio+| 
        |                       |       | tramos_tecnico=ar/tramos_duenio     +| RutaCodigo:                     +| 
        |                       |       | tramos_consulta=r/tramos_duenio      |   tramos_tecnico=w/tramos_duenio | 
```

Cada línea es «cuenta=permisos/quién los dio»; la documentación escribe esa forma `grantee=privilege-abbreviation[*].../grantor` (PostgreSQL 18, *Privileges*). Las letras se leen contra los `GRANT` del volcado (paso 1.7): la consulta tiene `SELECT` y aparece `r`; el técnico, `SELECT,INSERT` y aparece `ar`; la aplicación, `SELECT,INSERT,UPDATE` y aparece `arw`; los dos permisos por columna del técnico aparecen como `w` en la columna de la derecha. La fila de la dueña lleva todas las letras de una tabla. Las otras cinco salen de la tabla «ACL Privilege Abbreviations» de esa página: `d` es `DELETE`, `D` es `TRUNCATE`, `x` es `REFERENCES`, `t` es `TRIGGER` y `m` es `MAINTAIN`; las de arriba, `r` («read») `SELECT`, `a` («append») `INSERT` y `w` («write») `UPDATE`, coinciden con lo medido.

Además, la restaurada tiene las mismas filas y la migración `20261209052518_Inicial` en su historial, y las siete pruebas, repartidas entre las tres cuentas, dan lo mismo que en la base de ayer, orden por orden (paso 3.4):

| Cuenta | Prueba | Base de ayer y restaurada |
| --- | --- | --- |
| Consulta | Leer los tramos | Las 2 filas |
| Consulta | Cambiar la superficie | `permission denied for table Tramos` |
| Aplicación | Cambiar la superficie | `UPDATE 1` |
| Aplicación | Borrar un tramo | `permission denied for table Tramos` |
| Aplicación | Agregar una columna | `must be owner of table Tramos` |
| Técnico | Cambiar la ruta | `UPDATE 1` |
| Técnico | Cambiar la superficie | `permission denied for table Tramos` |

Cada `UPDATE` permitido vuelve a escribir el mismo valor: las pruebas no cambian los datos. De paso, esta tabla mide, sobre el esquema de EJ-N2.7 y con los nombres de cuenta de este ejemplo, celdas que la tabla vía × permiso de [T-N2.2.2](#t-n2-2-2) no había corrido: tres de la aplicación que allí van sin medir o SIN VERIFICAR (cambia la superficie, no borra, no cambia la estructura), y cuatro que allí son ILUSTRATIVAS (la consulta lee y no cambia la superficie; el técnico cambia la ruta y no la superficie).

**¿Por qué pudo restaurar la dueña, sin ser superusuario?** Los `OWNER TO` del volcado «will fail when the script is run unless it is started by a superuser (or the same user that owns all of the objects in the script)» (PostgreSQL 18, *pg_dump*, opción `-O`). En la base del caso, todas las tablas son de `tramos_duenio`, así que la dueña puede. Restaurar con una cuenta que no sea ni la dueña ni superusuario no se probó: SIN VERIFICAR.

**El otro formato.** El volcado personalizado, con `pg_restore`, en una base nueva de la misma dueña, da el mismo resultado (paso 3.5; aquí restauró `postgres`):

```text
$ dropdb tramos && createdb -T template0 --owner=tramos_duenio tramos
[rc=0]
$ pg_restore --exit-on-error -d tramos /respaldo/tramos.dump
[rc=0]
$ psql -X -d tramos -c "\dt" -c "\dp" > /tmp/permisos-destino.txt; diff /respaldo/permisos-origen.txt /tmp/permisos-destino.txt && echo "dueños y permisos: iguales"
dueños y permisos: iguales
[rc=0]
```

Qué hace `pg_restore` sin las cuentas no se corrió: el guion 2 sólo usa el texto. La documentación dice que sigue y cuenta los errores al final; con qué código termina en ese caso: SIN VERIFICAR.

**Lo que EJ-N2.12 no muestra:** restaurar sobre una base que ya tiene datos; restaurar en otra versión de PostgreSQL; la geometría. La base se crea desde `template0` (`createdb -T template0`), como pide la documentación (parte 2); una corrida anterior del guion, sin `-T`, dio en un contenedor limpio el mismo resultado, y con una plantilla `template1` modificada no se probó: SIN VERIFICAR. La documentación también aconseja correr `ANALYZE` después de restaurar, para que el planificador de consultas tenga estadísticas (*SQL Dump*); el ejemplo no lo corre.

**EJ-N2.I, la aplicación levantada desde cero en otra computadora (AC, integración parcial, con `SALIDA.md`).** Junta en una sola aplicación, y la levanta en una computadora nueva:
- el proveedor de PostgreSQL ([T-N2.2.1](#t-n2-2-1));
- las migraciones ([U-N2.3](#u-n2-3));
- la semilla dentro de la migración ([U-N2.4](#u-n2-4)).

Eso, los pasos 1 y 2, es el cierre desde cero del compromiso, el que pide E4: el incremento I5 del marco ([incrementos](#mr-incrementos)<!-- etapa 6 -->). Sobre esa misma aplicación, el ejemplo restaura después el volcado de la computadora de ayer (los pasos de «Host» y el 3): eso es lo de este capítulo, el respaldo de los Bloques (incremento [I6](#mr-incrementos)).

No integra la fecha, el autor y la baja lógica ([U-N2.5](#u-n2-5)), la geometría ([T-N2.2.3](#t-n2-2-3)) ni las cuentas por vía ([T-N2.2.2](#t-n2-2-2)). Las dos primeras viven en su ejemplo, con su migración (EJ-N2.11 y EJ-N2.10); las cuentas, con su script (`sql/cuentas.sql` de EJ-N2.12).
- **Qué demuestra:** que con sólo el repositorio una computadora nueva levanta la aplicación: la base vacía recibe el esquema por las migraciones, y el catálogo y la red de ejemplo por la semilla, y la API responde con esos datos. Y que lo que se cargó trabajando en otra computadora no viaja con el repositorio: vuelve sólo con el volcado, que trae también el historial de migraciones.
- **Precondiciones:**
  - las imágenes de EJ-N2.12 (ver la apertura); sus *digests* (la huella que identifica la imagen exacta, aunque la etiqueta se mueva), en `SALIDA.md`, «Qué se corrió»;
  - los paquetes de `Directory.Packages.props` (EF Core 10.0.12 y `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3) y `dotnet-ef` 10.0.12 del manifiesto, con red para el primer *restore* (la descarga de los paquetes que pide la compilación);
  - el código: una copia de EJ-N3.16, el último paso de la cadena de código ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->), sin sus pruebas, más el catálogo y la semilla de EJ-N2.9 ([U-N2.4](#u-n2-4)) y la migración `CatalogoYSemilla`, generada con `dotnet ef` sin editarla;
  - la cadena de conexión, en la variable `ConnectionStrings__Tramos`. Las claves y la cuenta `postgres` son ILUSTRATIVAS.
- **Resultado esperado:** en la computadora nueva, sin migrar, `/capas` da 200 y la consulta de tramos da 500, con `3D000: database "tramos" does not exist` en el registro. Después de `dotnet ef database update`, la ruta `RN9999` da los dos tramos de la semilla, y no `RN99990040`, cargado ayer. Sobre la base restaurada, da los tres, y `dotnet ef database update` responde «No migrations were applied».
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.I-Migrar-Sembrar-Levantar/` del repositorio de guías: `README.md` (las órdenes), los guiones `1-la-de-ayer.sh`, `2-maquina-nueva.sh`, `3-datos-de-ayer.sh` y `comun.sh`, y `SALIDA.md` (pasos 1.1 a 3.2), corrida del 2026-12-09; revisión `aa7a889`.

La «otra computadora» es otro contenedor con otro volumen, en el mismo equipo. Lo que tiene de nueva: la base vacía, ningún paquete ni herramienta descargados, y el repositorio sin `bin/` ni `obj/`, como llegaría con un clon. Los guiones corren dentro del contenedor del SDK, en la red del contenedor de su base, con el repositorio montado en sólo lectura. Las órdenes, desde la raíz del repositorio de guías, están en el `README.md` del ejemplo, con los tres guiones. El guion 2 corre las que se escriben a mano en cualquier computadora nueva, desde la carpeta del ejemplo y con la cadena de conexión en su variable: `dotnet tool restore`, `dotnet build`, `dotnet ef migrations list`, `dotnet ef database update` y la API con `dotnet run`.

**Lo que la computadora nueva no trae.** El SDK viene en la imagen, pero la herramienta `dotnet ef` no (paso 2.1, recortado):

```text
$ dotnet ef --version
Run "dotnet tool restore" to make the "dotnet-ef" command available.
[rc=1]
```

Con `dotnet tool restore` queda `dotnet-ef` 10.0.12 y la solución compila. La restauración avisa que hay una versión más nueva de la herramienta (11.0.1, paso 2.1): no se actualiza, porque el manifiesto la fija en 10.0.12, la misma versión de EF Core que traen los paquetes.

La base `tramos` no existe todavía, y `dotnet ef migrations list` da las tres migraciones pendientes (paso 2.2, recortado). Antes de la lista sale una línea `fail:`: la herramienta intentó conectarse a la base `tramos`, que todavía no existe. No es un error de las migraciones, y la orden termina con 0:

```text
fail: Microsoft.EntityFrameworkCore.Database.Connection[20004]
      An error occurred using the connection to database 'tramos' on server 'tcp://localhost:5432'.
20261209052518_Inicial (Pending)
20261209054648_Bacheos (Pending)
20261209123002_CatalogoYSemilla (Pending)
```

**La falla provocada: levantar sin migrar.** La API arranca igual, porque al arrancar no se conecta a la base. El error sale en el primer pedido que la lee (paso 2.3):

```text
$ curl http://127.0.0.1:5080/capas
["Domain","Application","Infrastructure","Contracts"]
(HTTP 200)
$ curl 'http://127.0.0.1:5080/api/tramos?ruta=RN9999'
{"type":"https://tools.ietf.org/html/rfc9110#section-15.6.1","title":"An error occurred while processing your request.","status":500,"traceId":"00-476e8c92400222dbad1ec6c9aad225d8-eefea10e7487b031-00"}
(HTTP 500)
(API parada)
(el registro de la API: la excepción de la base)
Npgsql.PostgresException (0x80004005): 3D000: database "tramos" does not exist
```

`/capas` devuelve los nombres de las capas, escritos en el código, y no toca la base (`src/EJ-N2.I.Tramos.WebAPI/Program.cs`). Por eso da 200 aunque la base no exista: quien pruebe sólo esa ruta cree que la aplicación levantó. El cliente de la consulta ve un 500 en ProblemDetails, sin el motivo ([T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->), y el motivo queda en el registro de la API.

**Migrar, sembrar y levantar** (pasos 2.4 a 2.6). `dotnet ef database update` crea la base (`CREATE DATABASE tramos`) y aplica `Inicial`, `Bacheos` y `CatalogoYSemilla`, con los `INSERT` de la semilla, y termina con 0. Al principio sale la misma línea `fail:` del paso 2.2, por el mismo motivo: es de antes de crear la base. La segunda vez no aplica nada:

```text
No migrations were applied. The database is already up to date.
```

La API, levantada otra vez, lee la semilla:

```text
$ curl 'http://127.0.0.1:5080/api/tramos?ruta=RN9999'
[{"id":"00000000-0000-0000-0000-999900200000","codigo":"RN99990020","superficie":"Pavimentada","progresivaOrigenKm":0.000,"progresivaDestinoKm":12.500},{"id":"00000000-0000-0000-0000-999900300000","codigo":"RN99990030","superficie":"NoPavimentada","progresivaOrigenKm":12.500,"progresivaDestinoKm":20.000}]
(HTTP 200)
```

En la base nueva quedaron 2 superficies, 2 estados de bacheo, 6 tipos de activo, 2 zonas, 3 rutas, 2 tramos y 3 filas en el historial de migraciones (`SALIDA.md`, «Host: lo que quedó en la base nueva»). Falta `RN99990040`, que se dio de alta por la API en la computadora de ayer (paso 1.3): es un dato del trabajo, no del repositorio.

**Los datos de ayer, con el volcado.** El volcado personalizado de la computadora de ayer se restauró en otra base de la nueva, `tramos_de_ayer`, con `pg_restore --exit-on-error`, y terminó con 0. El historial de migraciones viajó con él: `dotnet ef migrations list` da las tres sin `(Pending)`, y `dotnet ef database update` responde «No migrations were applied. The database is already up to date.» (paso 3.1). La API, apuntada a esa base, da los tres tramos (paso 3.2, recortado):

```text
$ curl 'http://127.0.0.1:5080/api/tramos?ruta=RN9999'
[{…"codigo":"RN99990020"…},{…"codigo":"RN99990030"…},{"id":"e71bec01-46a9-4d1b-98fa-3587d4253809","codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20.000,"progresivaDestinoKm":25.000}]
(HTTP 200)
```

El `Guid` de `RN99990040` es el mismo que devolvió el alta en la computadora de ayer. Así quedan, una al lado de la otra, las dos maneras de llevar la base a otra computadora. El repositorio reconstruye el esquema, el catálogo y la red de ejemplo: es lo que hace el compromiso para E4 (parte 3, fila E4). El volcado trae además lo que se cargó trabajando, con su historial.

**Lo que EJ-N2.I no muestra:**
- las cuentas por vía: todo entra como `postgres`, el superusuario de la imagen, y la restauración no tuvo que crear ninguna cuenta antes. Con las cuentas de [T-N2.2.2](#t-n2-2-2) vale el procedimiento de EJ-N2.12, más arriba;
- restaurar el volcado sobre la base ya migrada y sembrada: SIN VERIFICAR;
- migrar sin el SDK, con el script idempotente o el *bundle* ([T-N2.3.2](#t-n2-3-2));
- una computadora de verdad distinta: el repositorio llega copiado, no clonado de un remoto.

El sistema entero levantado con contenedores, sin pasos a mano, como pide E4, es de [U-N6.5](#u-n6-5)<!-- etapa 6 -->.

#### 5. Preguntas guía

- ¿Qué cuenta necesito para restaurar? Respondé con lo que corrió: la dueña restauró el texto; `postgres`, el personalizado.
  - *Pista:* «Con las cuentas creadas antes» y «¿Por qué pudo restaurar la dueña, sin ser superusuario?», en [T-N2.6.2, parte 4](#t-n2-6-2).
- ¿Con qué herramienta restauro cada formato, y qué opción la hace detenerse en el primer error?
  - *Pista:* el segundo bloque de [T-N2.6.2, parte 2](#t-n2-6-2) y «El otro formato» en la parte 4 (paso 3.5).
- Una restauración terminó con 0. ¿Qué dos salidas mirás antes de decir que la base quedó como la de ayer?
  - *Pista:* el segundo bloque de [T-N2.6.2, parte 2](#t-n2-6-2) y la comparación de «Con las cuentas creadas antes», en la parte 4.
- Un compañero restauró sin crear las cuentas y dice «los datos están todos». ¿Qué le contestás, y qué prueba le pedís correr?
  - *Pista:* «La falla provocada: sin las cuentas», en [T-N2.6.2, parte 4](#t-n2-6-2) (pasos 2.3 y 2.4), y la comparación del guion 3.
- ¿Cuándo no aplica? Cuando la base se puede volver a crear entera desde las migraciones y la semilla, sin perder nada: la demostración desde cero del compromiso (E4) migra y siembra; no restaura.
  - *Pista:* la parte 3 de [T-N2.6.2](#t-n2-6-2) y «Migrar, sembrar y levantar» de EJ-N2.I, en la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `psql -f tramos.sql` y «terminó bien» | `psql -v ON_ERROR_STOP=1 -f tramos.sql`, y después `diff` de `\dt` y `\dp` contra los de ayer |
| Restaurar como `postgres` y, si falla algo, darle a la aplicación los permisos a mano | Crear primero las cuentas con el mismo script de siempre; los permisos los trae el volcado |
| «Los datos están, así que funciona» | «Los datos están, los dueños y los permisos son los de ayer, y la cuenta de la aplicación entra y puede lo mismo que ayer» |
| Las claves de las cuentas escritas en el script del repositorio del proyecto | Las claves fuera del repositorio, como pide el Plan («Contraseñas fuera del repo»)<!-- etapa 6: PA:L262 -->. En EJ-N2.12 van en el script porque son ILUSTRATIVAS y la base se borra; cómo se ponen en el proyecto lo decide el ADR (criterio de esta guía) |

**Antipatrones.** Fiarse del código de salida; restaurar sobre la base equivocada o sobre una que ya tiene datos; crear las cuentas después de restaurar, cuando los `GRANT` ya fallaron; dar permisos de más «para que ande» en lugar de crear las cuentas que faltaban.

**Puntos clave.**
- Antes del volcado, las cuentas y la base vacía.
- Texto con `psql`, personalizado con `pg_restore`; los dos con la opción que detiene en el primer error.
- Sin las cuentas y sin `ON_ERROR_STOP`, `psql` termina con 0 y deja la base sin permisos; con `ON_ERROR_STOP`, se detiene con 3. Con `pg_restore`, SIN VERIFICAR.
- La prueba es comparar dueños y permisos con los de ayer, y probar cada cuenta.

#### 7. Anexo

Plantilla del guion de restauración (sin archivo propio en la guía). Las órdenes que corrió EJ-N2.12 están en la parte 4 de [T-N2.6.2](#t-n2-6-2), «Con las cuentas creadas antes»; cada una responde una fila de esta tabla:

| Campo | Pregunta que lo completa |
| --- | --- |
| Las cuentas | ¿Están todas las que el volcado nombra? ¿Las claves llegan fuera del repositorio? |
| La base | ¿Está vacía, y es de la misma dueña? |
| La herramienta | ¿Qué formato es, y la orden se detiene en el primer error? |
| La cuenta que restaura | ¿Es dueña de todas las tablas del volcado, o superusuario? |
| La comparación | ¿Dónde está la salida de `\dt` y `\dp` de la base de ayer? |
| Las pruebas por cuenta | ¿Cada cuenta puede y no puede lo mismo que ayer? |

**Lista de verificación.**
- [ ] El contenedor es nuevo: `\du` muestra sólo la cuenta de la imagen antes de empezar.
- [ ] Las cuentas existen antes de restaurar.
- [ ] La restauración corrió con `ON_ERROR_STOP=1` o `--exit-on-error`, y terminó con 0.
- [ ] `diff` de `\dt` y `\dp` contra la base de ayer no muestra diferencias.
- [ ] Las filas y el historial de migraciones son los de ayer.
- [ ] La cuenta de la aplicación entra y puede lo mismo que ayer.

**Fuentes.**
- PostgreSQL 18, *SQL Dump*: cita completa en [T-N2.6.1](#t-n2-6-1), parte 7.
- PostgreSQL 18, *pg_dump*: cita completa en [T-N2.6.1](#t-n2-6-1), parte 7.
- PostgreSQL 18, *pg_restore*: https://www.postgresql.org/docs/18/app-pgrestore.html, consultada el 2026-12-09.
- PostgreSQL 18, *Privileges* (tabla «ACL Privilege Abbreviations»): https://www.postgresql.org/docs/18/ddl-priv.html, consultada el 2026-12-09 (documentación 18.7).
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/` (`README.md`, `2-restaurar-sin-cuentas.sh`, `3-restaurar-con-cuentas.sh`, `probar-permisos.sh`, `SALIDA.md`, pasos 2.1 a 3.5, 2026-12-09), revisión `aa7a889`.
