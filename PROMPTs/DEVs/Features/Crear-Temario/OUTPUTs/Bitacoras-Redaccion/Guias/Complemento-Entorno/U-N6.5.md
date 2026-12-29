<a id="u-n6-5"></a>
## U-N6.5 El sistema desde cero con Compose

Marca PPS: esencial ([T-N6.5.1](#t-n6-5-1), [T-N6.5.2](#t-n6-5-2), [T-N6.5.4](#t-n6-5-4) y la ficha [H-2](#h-2)) · complementario ([T-N6.5.3](#t-n6-5-3), el respaldo y la restauración)<!-- etapa 6: ART §5.8.1, fila de U-N6.5; PC:L345; PA:L392; PA:L133; PA:L228 -->

**Qué es.** Hasta aquí, la base corre en un contenedor ([U-N6.2](#u-n6-2)) y la API y el panel tienen cada uno su imagen ([U-N6.4](#u-n6-4)), pero levantarlos es una serie de órdenes `docker run` que alguien tiene que saber, en el orden justo y con las claves a mano. El cierre del compromiso de la PPS pide otra cosa: «Desde otra computadora, sistema levantado con contenedores desde cero: consulta de zona y ruta; alta, modificación y consulta de un tramo con superficie»<!-- etapa 6: PA:L205 -->. Este capítulo escribe en un archivo del repositorio los tres servicios del sistema, hace que la API espere a que la base esté lista, prueba que un respaldo sirve antes de necesitarlo y deja la guía con la que otra persona instala el sistema sin los practicantes al lado.

**Para quién.** El practicante que prepara la demostración en otra computadora (E4, el escenario de este complemento: demostrar el sistema en una computadora que nunca lo tuvo; [escenarios](#mr-escenarios)<!-- etapa 6 -->); en primer lugar, el perfil A del Plan de Trabajo de la PPS, a quien la tarea 9 le asigna «instalación, contenedores, respaldo y avisos de terceros»<!-- etapa 6: PC:L328 -->. Sobre el sistema levantado se demuestran el alta del tramo (E1) y la del bacheo (E2). El alcance es el del compromiso, las 60 horas mínimas de la práctica (contexto C3; [contextos](#mr-contextos)<!-- etapa 6 -->). Con el desarrollo tradicional (línea B) y con SDD (línea C) el capítulo es el mismo: Compose no cambia con el método.

**Qué deja.** Escribir el `compose.yaml` del sistema, con la base, la API y el panel; levantarlo con un solo comando desde un clon y un archivo de claves que no está en el repositorio; mostrar, con una falla provocada, por qué la API espera a la base; probar un respaldo y restaurarlo sobre el servicio de Compose; y escribir la guía de instalación. Se comprueba reproduciendo los pasos 1, 3, 4 y 5 de la salida de EJ-N6.11 y los pasos 1 a 8 de EJ-N6.12, y con dos cláusulas del Plan: la de E4, citada arriba, y el punto 4 de la definición de terminado, «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->. La prueba definitiva, en otra computadora, es la de la etapa I5 del caso ([incrementos](#mr-incrementos)<!-- etapa 6 -->) y la prueba de concepto PdC-1 ([integraciones](#mr-integraciones)<!-- etapa 6 -->).

**Qué hay que saber antes.**
- [U-N6.2](#u-n6-2) (este complemento, «Contenedores, imágenes, volúmenes»): la imagen de PostGIS, el volumen nombrado y por qué va en `/var/lib/postgresql` (EJ-N6.6).
- [U-N6.3](#u-n6-3) (este complemento, «Entorno fijado»): por qué cada imagen lleva una etiqueta con versión.
- [U-N6.4](#u-n6-4) (este complemento, «Imagen de la aplicación»): las imágenes `tramos-api:0.1.0` y `tramos-panel:0.1.0` de EJ-N6.10, y cómo le llega la cadena de conexión a la API por variable.
- [T-N6.1.3](#t-n6-1-3) y [T-N6.1.4](#t-n6-1-4) (este complemento): `.env.example` fuera de las claves reales, y el archivo de avisos de terceros.
- [U-N2.2](#u-n2-2)<!-- etapa 6 --> a [U-N2.4](#u-n2-4)<!-- etapa 6 --> (guía 1, «PostgreSQL con PostGIS desde .NET», «Evolución versionada del esquema», «Catálogo y semilla repetible»): las cuentas de la base por vía ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->), el guion idempotente de las migraciones ([T-N2.3.2](#t-n2-3-2)<!-- etapa 6 -->) y los datos iniciales de la red ([T-N2.4.3](#t-n2-4-3)<!-- etapa 6 -->). Aquí corren solos al crear la base.
- [U-N3.1](#u-n3-1)<!-- etapa 6 --> (guía 1, «La API como adaptador de entrada»): las rutas `POST /api/tramos` y `GET /api/tramos?ruta=…` de la API que se prueba.
- Sólo para [T-N6.5.3](#t-n6-5-3): [U-N2.6](#u-n2-6)<!-- etapa 6 --> (guía 1, «Respaldo y restauración»): el volcado, la restauración y su prueba en un contenedor limpio.
- Leer un guion corto de `bash` (variables, `&&`, redirección con `>` y `<`): se da por sabido; ninguna unidad del temario lo enseña.

**Ejemplo base: EJ-N6.11, el sistema del caso con Compose (la primera parte de la integración ID-1).** Atraviesa el capítulo: [T-N6.5.1](#t-n6-5-1) usa su `compose.yaml`, [T-N6.5.2](#t-n6-5-2) su falla provocada, [T-N6.5.3](#t-n6-5-3) su servicio y su volumen (con EJ-N6.12) y [T-N6.5.4](#t-n6-5-4) su guía de instalación. ID-1 es la integración que junta los ejemplos del caso en una sola aplicación y crece de etapa en etapa ([integraciones](#mr-integraciones)<!-- etapa 6 -->).
- **Estado:** AC, integración. Primera parte construida y corrida el 2026-12-09. Las etapas siguientes se suman a la misma carpeta sin reescribirla: la identidad (etapa I4) ya está construida, con la etiqueta `id1-i4`; «desde cero en otra computadora» (etapa I5) está construida y se corrió desde cero el 2026-12-10, con un clon limpio en el mismo equipo (PdC-1): `probar.sh` da 96 de 96, y en la aceptación las 309 pruebas quedan en verde; el informe no da el compromiso por cumplido por cuatro criterios que la matriz no cubre entera: HC-7.3 no tiene caso, y HC-8.3, HC-9.1 y RNF-M.1 son parciales (`SALIDA-I5.md` de ID-1).
- **Qué demuestra:** que con el repositorio y un archivo de claves, `docker compose up` levanta tres servicios, `db`, `api` y `panel`; que la base nace con sus cuentas, su esquema y las zonas y rutas de ejemplo; que la API no arranca hasta que la base está lista; que las claves no están en el repositorio ni en las imágenes.
- **Precondiciones:** Docker Engine con el complemento Compose; la imagen `postgis/postgis:18-3.7` y las dos imágenes de .NET de EJ-N6.10, que `build` baja la primera vez; salida a internet para los paquetes de NuGet; `curl`; los puertos 8080 y 8081 libres (o los que fije el archivo de variables). El código de la API y del panel es el de EJ-N3.16, el último paso de la cadena de la guía 1, y las zonas y rutas son las de EJ-N2.12: los dos se toman por su ruta en el repositorio, sin copiarlos.
- **Resultado esperado:** `up -d --wait` termina con código 0; la base figura `healthy`; `POST /api/tramos` responde 201 y la consulta de la ruta trae el tramo; el panel responde 200. Con la falla provocada, la API responde 500 hasta que la base acepta conexiones.
- **Dónde:** `Integracion/ID-1-Compromiso-Desde-Cero/` del repositorio de guías, con `README.md`, `compose.yaml`, `.env.example`, `db/`, `pruebas/`, `INSTALACION.md`, `THIRD-PARTY-NOTICES.md` y `SALIDA.md` (corridas del 2026-12-09), en la revisión `95c5fdd`. Después la carpeta siguió creciendo con ID-1: lo que este capítulo transcribe es lo de esa revisión, y el `README.md` de la carpeta explica cómo leerla.
- **Entorno de las salidas de este capítulo:** Docker Engine 29.10.1 y Docker Compose v5.8.1; `postgis/postgis:18-3.7`, digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (el digest es la huella del contenido exacto de la imagen, [T-N6.3.4](#t-n6-3-4)), con PostgreSQL 18.7 y PostGIS 3.7.0; las imágenes de la API y del panel, construidas con `sdk:10.0.403` y `aspnet:10.0.14` (las de EJ-N6.10). Es la misma imagen de PostGIS, con el mismo digest, que midió EJ-N6.6: la etiqueta no cambió de contenido entre las dos corridas. Desde aquí se dice «las de EJ-N6.11».

```mermaid
flowchart LR
  ENV["viales.env<br/>(fuera del repo)"] -->|"--env-file"| C["docker compose up -d --wait"]
  Y["compose.yaml<br/>(en el repo)"] --> C
  C --> DB[("db<br/>postgis:18-3.7<br/>volumen guias-id1_datos")]
  C --> API["api<br/>tramos-api:0.1.0<br/>127.0.0.1:8080"]
  C --> P["panel<br/>tramos-panel:0.1.0<br/>127.0.0.1:8081"]
  DB -->|"healthy: espera<br/>(service_healthy)"| API
  API -->|"Host=db, por la red del proyecto"| DB
```

**Temas.** [T-N6.5.1 `compose.yaml`](#t-n6-5-1) · [T-N6.5.2 Arranque ordenado](#t-n6-5-2) · [T-N6.5.3 Respaldo y restauración](#t-n6-5-3) · [T-N6.5.4 Guía de instalación](#t-n6-5-4) · [H-2 El manual técnico: entregable de la tarea 9](#h-2)

<a id="t-n6-5-1"></a>
### T-N6.5.1 `compose.yaml`

Marca PPS: esencial · Escenarios: E4, E1, E2 · Ejemplos: EJ-N6.11 (AC, integración: primera parte construida; ver la apertura); EJ-N6.9 (E\*, sin salida registrada; ver [T-N6.4.1](#t-n6-4-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir el archivo que declara los tres servicios del sistema (la base, la API y el panel), con sus imágenes, su volumen, sus puertos y sus variables, y a levantarlo con un solo comando. También, a hacer que la base nazca con sus cuentas, su esquema y sus datos iniciales la primera vez que se levanta, sin pasos a mano.

**Qué se necesita.** Las imágenes de [U-N6.4](#u-n6-4) y el volumen de [T-N6.2.3](#t-n6-2-3); las cuentas por vía de [T-N2.2.2](#t-n2-2-2)<!-- etapa 6 --> y el guion idempotente de [T-N2.3.2](#t-n2-3-2)<!-- etapa 6 -->.

Docker Compose es la herramienta que levanta varios contenedores juntos a partir de un archivo; en los ejemplos se usa como `docker compose` ([T-N6.2.4](#t-n6-2-4)). Ese archivo, `compose.yaml`, está en el repositorio y dice todo lo que antes había que recordar: qué imagen, con qué etiqueta, qué volumen, qué puerto, qué variable. Lo que cambia de computadora en computadora, las claves y los puertos, queda afuera, en un archivo de variables. Esta sección arma el de ID-1 con EJ-N6.11, lo levanta y mira qué creó; la espera ordenada entre servicios es de [T-N6.5.2](#t-n6-5-2).

#### 2. Definición

**¿Dónde queda escrito, dentro del repositorio, qué programas forman el sistema, de qué imagen sale cada uno y cómo se conectan, para que otra persona los levante con una sola orden?**

**Respuesta: en un archivo de Compose, `compose.yaml`, que declara cada programa como un servicio, y que `docker compose up` convierte en contenedores, una red y volúmenes.**

La documentación de Docker lo dice así: «Computing components of an application are defined as services», «Services communicate with each other through networks» y «Services store and share persistent data into volumes» (*How Compose works*). En el `compose.yaml` de EJ-N6.11 hay tres servicios: `db`, de la imagen `postgis/postgis:18-3.7`; `api` y `panel`, que se construyen con los Dockerfile de EJ-N6.10 (`build:`) y se etiquetan `tramos-api:0.1.0` y `tramos-panel:0.1.0` (`image:`). Resuelve que levantar el sistema no dependa de la memoria de nadie: medido en EJ-N6.11, `docker compose config --services` lista los tres servicios y `config --volumes`, el volumen `datos`. El nombre del proyecto (`name: guias-id1`) es el prefijo de todo lo que Compose crea: «A project's name, set with the top-level name attribute, is used to group resources together and isolate them» (*How Compose works*); por eso los contenedores se llaman `guias-id1-db-1` y el volumen, `guias-id1_datos`. **Qué no es:** un orquestador como Kubernetes, «a portable, extensible, open source platform for managing containerized workloads and services» que trabaja sobre «a cluster of nodes», un grupo de computadoras (*Overview*, kubernetes.io). Compose levanta los servicios en el motor de una computadora, la del compromiso; repartirlos entre varias excede al proyecto y no tiene unidad en el temario<!-- etapa 6: ART §5.8.1, propósito -->. Tampoco es un guion con varios `docker run`: Compose compara lo que el archivo pide con lo que ya corre, y si la configuración o la imagen de un servicio cambiaron, «picks up the changes by stopping and recreating the containers (preserving mounted volumes)» (*docker compose up*). Si venís de Spring, es el mismo archivo que usa el soporte de Docker Compose de Spring Boot: «A compose.yml file is typically created next to your application which defines and configures service containers», y «By default Spring Boot calls docker compose up when your application starts» (*Development-time Services*, Spring Boot). Aquí no lo levanta la aplicación: lo levantás vos, con `docker compose up`.

**¿Cómo encuentra la API a la base dentro de ese sistema, si la base no publica ningún puerto en la computadora?**

**Respuesta: por el nombre del servicio, `db`, en la red que Compose crea para el proyecto.**

«By default, Compose sets up a single network for your app», y cada contenedor de un servicio queda en esa red, «discoverable by its service name» (*Networking in Compose*). Por eso la cadena de conexión de EJ-N6.10 decía `Host=db` ([T-N6.4.2](#t-n6-4-2)), y aquí, por fin, `db` existe. Resuelve dos cosas: la API no necesita saber la dirección de la base, y la base no queda expuesta. Medido en EJ-N6.11: en `docker compose ps`, la base muestra `5432/tcp` sin flecha, porque no se publica en la computadora; la API y el panel muestran `127.0.0.1:18180->8080/tcp` y `127.0.0.1:18181->8080/tcp`, publicados sólo para la propia computadora (en la corrida, el archivo de variables cambió los puertos 8080 y 8081 de la plantilla por 18180 y 18181). **Qué no es:** `localhost`. Cada contenedor tiene su propia dirección en la red del proyecto, y el nombre del servicio es el que la resuelve. Tampoco es publicar el 5432 «para conectarse más fácil»: con `ports` la base queda abierta en la computadora, y en el compromiso nadie fuera de la red del proyecto la necesita (QGIS, que sí se conecta a la base, es de los Bloques 1 y 2; criterio de esta guía).

**¿Cómo nace la base, la primera vez, con sus cuentas, sus tablas y sus datos iniciales, sin que nadie corra nada a mano?**

**Respuesta: con guiones de inicio que la imagen de PostgreSQL corre una sola vez, cuando el volumen de datos está vacío, desde la carpeta `/docker-entrypoint-initdb.d`.**

La documentación de la imagen oficial de PostgreSQL, de la que deriva la de PostGIS, lo dice: los guiones de `/docker-entrypoint-initdb.d` «are only run if you start the container with a data directory that is empty», y «any pre-existing database will be left untouched on container startup»; se corren «in sorted name order as defined by the current locale, which defaults to `en_US.utf8`» (*postgres*, docker-library/docs). La imagen de PostGIS ya trae uno, `10_postgis.sh`, que crea las extensiones. EJ-N6.11 suma tres, numerados para correr después: `20-cuentas.sh` crea las cuentas `tramos_duenio` (dueña de las tablas) y `tramos_app` (la de la API); `30-esquema.sh` aplica el esquema como la dueña y le da a la API sólo los permisos que usa; `50-datos.sql` carga las zonas y las rutas. Se montan de a uno porque montar la carpeta entera taparía el `10_postgis.sh` de la imagen: «If you bind mount file or directory into a directory in the container in which files or directories exist, the pre-existing files are obscured by the mount» (*Bind mounts*), y el registro de EJ-N6.11 muestra que `10_postgis.sh` está en esa carpeta de la imagen y corre primero (`SALIDA.md` §4). Resuelve el criterio de la historia HC-9 del caso, «la base se crea, se migra y se siembra (…) sin pasos a mano» ([caso de estudio](#cde-historias)<!-- etapa 6 -->). Medido en EJ-N6.11: el registro de la base muestra los cuatro guiones en orden (`10_postgis.sh`, `20-cuentas.sh`, `30-esquema.sh`, `50-datos.sql`) y, la segunda vez que se levanta con el mismo volumen, `Skipping initialization`. **Qué no es:** la API que aplica las migraciones al arrancar. Aquí la API usa la cuenta `tramos_app`, que no puede crear tablas, y el esquema lo aplica la dueña, una sola vez. Tampoco es un paso que corra en cada arranque: si el volumen ya tiene una base, los guiones no corren, y un esquema nuevo no llega solo (eso lo resuelven las migraciones de [U-N2.3](#u-n2-3)<!-- etapa 6 -->).

**¿Cómo recibe el archivo las claves de la base, si el repositorio no puede tenerlas y sin ellas el sistema no tiene que arrancar?**

**Respuesta: por interpolación: el archivo escribe `${NOMBRE:?mensaje}` y Compose pone el valor del archivo de variables que se le pasa con `--env-file`, o se detiene con el mensaje si falta.**

Interpolar es reemplazar, al leer el archivo, cada `${…}` por un valor. La referencia de Compose da dos formas: `${VAR:-default}` es el «value of `VAR` if set and non-empty, otherwise `default`», y `${VAR:?error}`, el «value of `VAR` if set and non-empty, otherwise exit with error» (*Interpolation*). EJ-N6.11 usa la primera para los puertos, que tienen un valor razonable, y la segunda para las tres claves, que no lo tienen. Resuelve que el sistema no arranque a medias: medido en EJ-N6.11, con la plantilla sin completar, `config --quiet` nombra las variables que faltan y termina con código 1. **Qué no es:** la clave en claro en `environment:` de un `compose.yaml` versionado, que es el contraejemplo de EJ-N6.9 (`compose.yaml:L10`; [T-N6.4.2](#t-n6-4-2)). Tampoco es un `.env` dentro de la carpeta del clon: Compose lo leería solo, pero basta un `git add .` para versionarlo; por eso la copia va fuera del clon y se nombra con `--env-file` en cada orden (criterio de esta guía; el `.gitignore` de ID-1 igual excluye `.env` y `*.env`).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El sistema donde se demuestra el alta y la consulta del tramo, con la base ya preparada | C3: en el compromiso, la base, la API y el panel; en los Bloques 1 y 2 se suman servicios al mismo archivo |
| E2 | Igual: el bacheo usa la misma base y la misma API | Igual que E1 |
| E3, E5, E6 | No aplica: QGIS se conecta a la base y es de los Bloques 1 y 2, cuando la base deberá aceptar conexiones de fuera del proyecto (E3); la captura sin conexión y la revisión en oficina son de la extensión opcional, con su propia guía | — |
| E4 | El archivo que viaja con el clon: con él y el archivo de variables, la otra computadora levanta el sistema | C3: en la demostración, claves inventadas; en el organismo, cuyo entorno de destino el Plan deja «a confirmar», las que fije quien administra<!-- etapa 6: PA:L466 --> |
| E7 | No aplica: la rutina de ramas no cambia; el `compose.yaml` se revisa en un PR como cualquier archivo, y un PR no trae claves ([T-N6.1.3](#t-n6-1-3)) | — |

#### 4. Ejemplos concretos

**EJ-N6.11 (AC, integración; ver la apertura).** Aquí, el archivo y lo que crea: los pasos 1, 2, 4 y 7 de su `SALIDA.md`. Todas las órdenes se corren desde la carpeta `Integracion/ID-1-Compromiso-Desde-Cero/`, con la copia del archivo de variables en `../../../viales.env`, al lado de la carpeta del clon.

`compose.yaml`, completo:

```yaml
# ID-1 · El sistema del caso desde cero: la base, la API y el panel con un solo comando.
# Se levanta desde esta carpeta, con las claves en un archivo FUERA del repositorio (copia de .env.example):
#   docker compose --env-file ../../../viales.env build
#   docker compose --env-file ../../../viales.env up -d --wait
# La guía de instalación está en INSTALACION.md.

# El nombre del proyecto: prefijo de los contenedores (guias-id1-db-1…), de la red y del volumen (guias-id1_datos).
name: guias-id1

services:
  db:
    image: postgis/postgis:18-3.7          # etiqueta fija, nunca latest (U-N6.2, U-N6.3)
    environment:
      POSTGRES_DB: tramos
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?falta POSTGRES_PASSWORD en el archivo de variables}
      TRAMOS_DUENIO_CLAVE: ${TRAMOS_DUENIO_CLAVE:?falta TRAMOS_DUENIO_CLAVE en el archivo de variables}
      TRAMOS_APP_CLAVE: ${TRAMOS_APP_CLAVE:?falta TRAMOS_APP_CLAVE en el archivo de variables}
    volumes:
      # Con PostgreSQL 18 el volumen va en /var/lib/postgresql, nunca en /var/lib/postgresql/data (EJ-N6.6).
      - datos:/var/lib/postgresql
      # Lo que la imagen corre una sola vez, cuando el volumen está vacío, en orden alfabético.
      # Se montan de a uno: montar la carpeta entera taparía el 10_postgis.sh que trae la imagen.
      - ./db/20-cuentas.sh:/docker-entrypoint-initdb.d/20-cuentas.sh:ro
      - ./db/30-esquema.sh:/docker-entrypoint-initdb.d/30-esquema.sh:ro
      - ./db/esquema.sql:/esquema/esquema.sql:ro
      # Las zonas y las rutas del conjunto de datos de ejemplo, por su ruta en el repositorio, sin copiarlas.
      - ../../Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/sql/datos.sql:/docker-entrypoint-initdb.d/50-datos.sql:ro
    healthcheck:
      # «Lista», no «corriendo»: por TCP (-h 127.0.0.1) sólo contesta el servidor definitivo. Mientras corren los
      # guiones de inicio, la imagen usa un servidor temporal que escucha sólo por el socket.
      test: ["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "tramos_app", "-d", "tramos"]
      interval: 10s
      timeout: 3s
      retries: 5
      start_period: 60s
      start_interval: 1s
    restart: unless-stopped
    # Sin «ports»: la base no se publica en el equipo; la API la alcanza por la red del proyecto, con el nombre «db».

  api:
    build:
      context: ../..                        # la raíz del repositorio (EJ-N6.10)
      dockerfile: Ejemplos/Complementos/Entorno/EJ-N6.10/api/Dockerfile
    image: tramos-api:0.1.0
    environment:
      # La clave llega por variable al correr; no está en la imagen ni en el repositorio (T-N6.4.2).
      ConnectionStrings__Tramos: Host=db;Port=5432;Database=tramos;Username=tramos_app;Password=${TRAMOS_APP_CLAVE:?falta TRAMOS_APP_CLAVE en el archivo de variables}
    depends_on:
      db:
        condition: service_healthy          # espera a que la base esté lista, no sólo corriendo (T-N6.5.2)
    ports:
      - "127.0.0.1:${API_PUERTO:-8080}:8080"
    restart: unless-stopped

  panel:
    build:
      context: ../..
      dockerfile: Ejemplos/Complementos/Entorno/EJ-N6.10/panel/Dockerfile
    image: tramos-panel:0.1.0
    # Sin depends_on: en este paso de la cadena (EJ-N3.16) el panel todavía no llama a la API ni a la base.
    ports:
      - "127.0.0.1:${PANEL_PUERTO:-8081}:8080"
    restart: unless-stopped

volumes:
  datos:
```

El `healthcheck` y el `depends_on` de la API son de [T-N6.5.2](#t-n6-5-2). `restart: unless-stopped` es la política de reinicio: «restarts the container irrespective of the exit code but stops restarting when the service is stopped or removed» (*Services*, referencia de Compose). Una sola línea de `environment:` de la API lleva una clave, y la lleva interpolada.

`.env.example`, completo. Es la plantilla, en el repositorio y sin valores; la copia con las claves va fuera del clon:

```text
# Plantilla de las variables del sistema. Copiala FUERA del repositorio (por ejemplo, a ../../../viales.env,
# al lado de la carpeta del clon) y completá las claves. La copia con las claves nunca se versiona.
# Compose la lee con --env-file. Si una clave queda vacía, Compose se detiene y dice cuál falta.

# La cuenta de administración de PostgreSQL (postgres). Sólo la usan la imagen y quien administra.
POSTGRES_PASSWORD=
# La dueña de las tablas (tramos_duenio): con ella se aplica el esquema.
TRAMOS_DUENIO_CLAVE=
# La cuenta de la API (tramos_app): lee, da de alta y modifica tramos.
TRAMOS_APP_CLAVE=

# Los puertos del equipo donde se publican la API y el panel (sólo en 127.0.0.1).
API_PUERTO=8080
PANEL_PUERTO=8081
```

`db/20-cuentas.sh`, completo. Las claves llegan del entorno del servicio y se le pasan a `psql` como variables, sin quedar escritas en ningún archivo:

```bash
#!/bin/bash
# 20-cuentas.sh · lo corre la imagen de PostGIS una sola vez: cuando el volumen está vacío y crea la base.
# Las cuentas del sistema: la dueña de las tablas y la de la aplicación. Las claves llegan del entorno del servicio
# (compose.yaml las toma del archivo .env, que no está en el repositorio) y no quedan escritas en ningún archivo.
# Se pasan a psql como variables (-v) y se escriben con :'variable', que las pone entre comillas.
psql -v ON_ERROR_STOP=1 --no-psqlrc --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
  -v clave_duenio="$TRAMOS_DUENIO_CLAVE" -v clave_app="$TRAMOS_APP_CLAVE" <<'SQL'
CREATE ROLE tramos_duenio LOGIN PASSWORD :'clave_duenio';  -- dueña de las tablas: aplica el esquema
CREATE ROLE tramos_app    LOGIN PASSWORD :'clave_app';     -- la API: lee, da de alta y modifica tramos; no borra
-- La base pasa a ser de la dueña; con PostgreSQL 15 o más, el esquema public es de quien es dueño de la base.
ALTER DATABASE tramos OWNER TO tramos_duenio;
SQL
```

`db/30-esquema.sh`, completo:

```bash
#!/bin/bash
# 30-esquema.sh · lo corre la imagen de PostGIS una sola vez, después de 20-cuentas.sh.
# Aplica el esquema como la dueña (SET ROLE) y da a la API sólo los permisos que usa.
# esquema.sql es el script idempotente de las migraciones de EJ-N3.16, generado con dotnet ef (ver README.md).
psql -v ON_ERROR_STOP=1 --no-psqlrc --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<'SQL'
SET ROLE tramos_duenio;
\i /esquema/esquema.sql
GRANT SELECT ON ALL TABLES IN SCHEMA public TO tramos_app;
GRANT INSERT, UPDATE ON "Tramos" TO tramos_app;
SQL
```

**El esquema no se escribe a mano.** `db/esquema.sql` es el guion idempotente de las migraciones `Inicial` y `Bacheos` de EJ-N3.16 ([T-N2.3.2](#t-n2-3-2)<!-- etapa 6 -->), generado con `dotnet ef` sin editarlo, y por eso no se copia aquí (119 líneas). Se vuelve a generar desde la raíz del repositorio, con el SDK del `global.json`:

```bash
docker run --rm -v "$PWD":/repo:ro -v "$PWD/Integracion/ID-1-Compromiso-Desde-Cero/db":/salida \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Database=tramos;Username=tramos_duenio" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash /repo/Integracion/ID-1-Compromiso-Desde-Cero/db/generar-esquema.sh
```

`db/generar-esquema.sh`, completo (la salida de la que depende, `esquema.sql`, se generó dos veces y salió igual, sin diferencias en `diff`):

```bash
#!/bin/bash
# generar-esquema.sh · vuelve a generar db/esquema.sql desde las migraciones de EJ-N3.16.
# Corre dentro del contenedor del SDK, con el repositorio en /repo (sólo lectura) y esta carpeta en /salida
# (la orden está en el README.md de ID-1). Copia lo que necesita a /tmp, sin bin/ ni obj/, y compila ahí:
# el repositorio no se toca.
set -euo pipefail
EJ=Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo
mkdir -p /tmp/repo
cd /repo
cp -r global.json Directory.Packages.props .config /tmp/repo/
tar -cf - --exclude=bin --exclude=obj "$EJ" | tar -C /tmp/repo -xf -
cd "/tmp/repo/$EJ"
echo "\$ dotnet --version"; dotnet --version
echo "\$ dotnet tool restore"; dotnet tool restore
echo "\$ dotnet build src/EJ-N3.16.Tramos.WebAPI"; dotnet build src/EJ-N3.16.Tramos.WebAPI -v q -nologo
echo "\$ dotnet ef migrations script --idempotent ..."
dotnet ef migrations script --idempotent --project src/EJ-N3.16.Tramos.Infrastructure \
  --startup-project src/EJ-N3.16.Tramos.WebAPI --no-build -o /salida/esquema.sql
wc -l /salida/esquema.sql
```

`dotnet ef` escribe el guion sin conectarse a la base; la cadena de conexión va igual, sin clave, porque la API de EJ-N3.16 la exige al armar el contexto. El archivo sale con la marca BOM de UTF-8 al principio (tres bytes que algunos editores agregan para decir «esto es UTF-8»), y `psql` lo aplicó tal cual.

**Paso 1, el archivo de variables.**

```bash
cp .env.example ../../../viales.env      # fuera del clon; completar las tres claves
docker compose --env-file ../../../viales.env config --quiet
```

Con la plantilla todavía sin completar, Compose se detiene y nombra cada clave que falta:

```text
error while interpolating services.api.environment.ConnectionStrings__Tramos: required variable TRAMOS_APP_CLAVE is missing a value: falta TRAMOS_APP_CLAVE en el archivo de variables
error while interpolating services.db.environment.POSTGRES_PASSWORD: required variable POSTGRES_PASSWORD is missing a value: falta POSTGRES_PASSWORD en el archivo de variables
error while interpolating services.db.environment.TRAMOS_APP_CLAVE: required variable TRAMOS_APP_CLAVE is missing a value: falta TRAMOS_APP_CLAVE en el archivo de variables
error while interpolating services.db.environment.TRAMOS_DUENIO_CLAVE: required variable TRAMOS_DUENIO_CLAVE is missing a value: falta TRAMOS_DUENIO_CLAVE en el archivo de variables
[rc=1]
```

Con las claves completas, `config --quiet` no escribe nada y termina con 0. `[rc=n]` es el código de salida.

**Paso 2, las imágenes de la API y del panel.**

```bash
docker compose --env-file ../../../viales.env build
```

```text
 Image tramos-api:0.1.0 Built 
 Image tramos-panel:0.1.0 Built 
```

Son las de [U-N6.4](#u-n6-4): `build:` toma la raíz del repositorio como contexto y los Dockerfile de EJ-N6.10. Pesan 352 MB y 342 MB.

**Paso 4, el sistema desde cero.**

```bash
docker compose --env-file ../../../viales.env up -d --wait
docker compose --env-file ../../../viales.env ps
docker compose --env-file ../../../viales.env logs db | grep -E 'initdb.d|ready to accept|CREATE ROLE|ALTER DATABASE|GRANT|INSERT'
```

`-d` deja los servicios corriendo de fondo y devuelve la terminal; `--wait` es de [T-N6.5.2](#t-n6-5-2). Terminó con código 0 en 18 s. De `ps` y del registro de la base:

```text
SERVICE   IMAGE                    STATUS                   PORTS
api       tramos-api:0.1.0         Up Less than a second    127.0.0.1:18180->8080/tcp
db        postgis/postgis:18-3.7   Up 8 seconds (healthy)   5432/tcp
panel     tramos-panel:0.1.0       Up 8 seconds             127.0.0.1:18181->8080/tcp

2026-12-09 13:36:52.616 UTC [65] LOG:  database system is ready to accept connections
/usr/local/bin/docker-entrypoint.sh: sourcing /docker-entrypoint-initdb.d/10_postgis.sh
/usr/local/bin/docker-entrypoint.sh: sourcing /docker-entrypoint-initdb.d/20-cuentas.sh
CREATE ROLE
CREATE ROLE
ALTER DATABASE
/usr/local/bin/docker-entrypoint.sh: sourcing /docker-entrypoint-initdb.d/30-esquema.sh
GRANT
GRANT
/usr/local/bin/docker-entrypoint.sh: running /docker-entrypoint-initdb.d/50-datos.sql
INSERT 0 2
INSERT 0 3
2026-12-09 13:36:56.306 UTC [1] LOG:  database system is ready to accept connections
```

Las dos cuentas, el esquema, los dos permisos, dos zonas y tres rutas. Hay dos «ready to accept connections»: el primero es de un servidor temporal que la imagen usa para correr los guiones; el segundo, del definitivo ([T-N6.5.2](#t-n6-5-2)). Lo que quedó en la base:

```bash
docker compose --env-file ../../../viales.env exec db psql -U postgres -d tramos -c '\dt' -c '\du tramos_*'
```

```text
  Schema  |         Name          | Type  |     Owner     
----------+-----------------------+-------+---------------
 public   | Bacheos               | table | tramos_duenio
 public   | Rutas                 | table | tramos_duenio
 public   | Tramos                | table | tramos_duenio
 public   | Zonas                 | table | tramos_duenio
 public   | __EFMigrationsHistory | table | tramos_duenio
 public   | spatial_ref_sys       | table | postgres
 topology | layer                 | table | postgres
 topology | topology              | table | postgres
(8 rows)

   Role name   | Attributes 
---------------+------------
 tramos_app    | 
 tramos_duenio | 
```

`exec` corre una orden dentro de un servicio que ya corre. Las tablas del caso son de `tramos_duenio`; `spatial_ref_sys` y el esquema `topology` son de PostGIS, que los creó `10_postgis.sh`. El historial de migraciones trae `20261209052518_Inicial` y `20261209054648_Bacheos`. Las pruebas del sistema levantado (paso 5) son de [T-N6.5.2](#t-n6-5-2).

**Paso 7, las imágenes que se usaron.** `docker image inspect` da la etiqueta y el digest de cada una; la de la base es `postgis/postgis:18-3.7` con el digest de la apertura. Con esa línea se sabe, mañana, si la etiqueta cambió de contenido ([T-N6.3.4](#t-n6-3-4)).

**Lo que entra al repositorio con este archivo: el aviso de la imagen de la base.** El archivo de avisos de terceros de [T-N6.1.4](#t-n6-1-4) suma una fila por cada componente nuevo, en la misma rama que lo agrega. Con `compose.yaml` entran la imagen de PostGIS y lo que trae. `THIRD-PARTY-NOTICES.md` de ID-1, completo:

```markdown
# Avisos de terceros

Los componentes de terceros que el sistema de esta carpeta usa al correr, con su licencia. Es la continuación de la tabla del repositorio del caso (EJ-N6.3): cada componente nuevo entra en la misma rama que lo agrega, y aquí entra con `compose.yaml` la imagen de la base.

| Componente | Versión | Licencia | Dónde se verificó | Se entrega |
| --- | --- | --- | --- | --- |
| .NET (runtimes `Microsoft.NETCore.App` y `Microsoft.AspNetCore.App`) | 10.0.14, de la imagen `mcr.microsoft.com/dotnet/aspnet:10.0.14` | MIT | `/usr/share/dotnet/LICENSE.txt` dentro de la imagen de la API («The MIT License (MIT)») | dentro de las imágenes de la API y del panel, que se construyen en cada instalación |
| Imagen `postgis/postgis` (sus Dockerfile y guiones de inicio) | etiqueta `18-3.7`, digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` | MIT | etiqueta `org.opencontainers.image.source` de la imagen: `https://github.com/postgis/docker-postgis`; su `LICENSE`, con la API de GitHub (`spdx_id: MIT`), el 2026-12-09 | no: cada instalación la baja de Docker Hub |
| PostgreSQL | 18.7 (`PG_VERSION=18.7-1.pgdg13+5`) | PostgreSQL (más BSD-3-Clause y otras para partes) | `/usr/share/doc/postgresql-18/copyright` dentro de la imagen de la base | no, como la imagen |
| PostGIS | 3.7.0 (`POSTGIS_VERSION=3.7.0+dfsg-2.pgdg13+1`) | GPL-2+ (más Apache-2.0, Expat y BSL-1.0 para partes) | `/usr/share/doc/postgresql-18-postgis-3/copyright` dentro de la imagen de la base | no, como la imagen |

La imagen de la base trae además el sistema Debian y sus paquetes, cada uno con su archivo en `/usr/share/doc/<paquete>/copyright`. No se listan uno por uno porque el sistema no los entrega: los baja quien instala, con la imagen.
```

De dónde sale cada fila: las licencias de .NET, PostgreSQL y PostGIS se leyeron dentro de las imágenes, en el paso 5b de la salida (por ejemplo, `License: GPL-2+` en el archivo `copyright` de PostGIS), y la versión de PostgreSQL está en el registro de la base (`18.7-1.pgdg13+5`). La licencia MIT de la imagen `postgis/postgis`, su etiqueta `org.opencontainers.image.source` y la versión del paquete de PostGIS (`3.7.0+dfsg-2.pgdg13+1`) no tienen salida registrada: quedan SIN VERIFICAR hasta que el paso 5b las capture. La tabla tampoco trae los paquetes NuGet que la imagen de la API lleva adentro (Entity Framework Core y `Npgsql.EntityFrameworkCore.PostgreSQL`, con las versiones de `Directory.Packages.props`, y los que ellos traen); sus licencias quedan SIN VERIFICAR, y su fila falta en el archivo. La columna «Se entrega» responde la pregunta que importa para la licencia: si el sistema le pasa ese componente a alguien o si cada instalación lo baja por su cuenta.

**Lo que esta primera parte no muestra.** La historia HC-9 del caso pide más que esto ([caso de estudio](#cde-historias)<!-- etapa 6 -->):
- **La siembra completa.** Se cargan las zonas y las rutas; los tramos `RN99990020` y `RN99990030` del conjunto de ejemplo no, y las pruebas dan de alta `RN99990040`.
- **La consulta de zona y la modificación del tramo** que pide la cláusula de E4. La API de EJ-N3.16 tiene el alta (`POST /api/tramos`), la consulta por id y por ruta y `/capas`, y ninguna ruta de modificación ni de zonas (`TramosController.cs`).
- **La identidad y la otra computadora:** el ensayo corrió en la misma computadora donde se construyeron las imágenes. Las dos son de etapas siguientes de ID-1, I4 e I5 (ver el estado en la apertura).
- **El panel leyendo de la API:** en este paso de la cadena no la llama, y por eso no tiene `depends_on`.

**EJ-N6.9 (E\*, sin salida registrada; ver [T-N6.4.1](#t-n6-4-1)).** El `compose.yaml` del laboratorio de donde sale el molde, Lab-Documentos, `Guides/Media-File/Tus-Service/Demos/compose.yaml` en la revisión `19fa5b9` (líneas 1 a 15; cambió por última vez en `95a96df`, 2026-11-27). Se lee, sin copiarlo, frente al de EJ-N6.11:

| Qué | EJ-N6.9 | EJ-N6.11 |
| --- | --- | --- |
| Servicios | uno, `tus-demo` (`L2`) | tres: `db`, `api`, `panel` |
| Etiqueta de la imagen | `tus-demo:local` (`L4`): no dice versión | `tramos-api:0.1.0`, `postgis/postgis:18-3.7` |
| Puerto | `"8090:8080"` (`L6`): publicado en todas las interfaces de la computadora | `127.0.0.1:…:8080`: sólo para la propia computadora |
| Volumen | nombrado, `tus-datos` (`L8`, con el comentario «sobrevive a borrar el contenedor») | nombrado, `datos` |
| Clave | en claro en `environment:` (`L10`) | interpolada desde un archivo fuera del repositorio |
| Entorno | `ASPNETCORE_ENVIRONMENT: "Development"` (`L13`) | el de la imagen (`Production`, según el registro de la API) |

Para una demo de una sola aplicación en la computadora de quien aprende, el de EJ-N6.9 alcanza, y sus comentarios lo dicen (`L11-L12`). Para un sistema que viaja a otra computadora, cada fila de la derecha cierra una puerta. Como no se corrió en esta guía, lo que hace al levantarse queda SIN VERIFICAR.

#### 5. Preguntas guía

- Un compañero agrega un servicio `geoserver` que lee de la base. ¿Qué escribe en su `environment:` para llegar a la base, y qué no tiene que agregarle a `db`?
  *Pista:* parte 2, el segundo bloque, y la salida de `ps` del paso 4.
- Cambiaste `30-esquema.sh` para dar un permiso más a la API y volviste a correr `up -d --wait` sobre el mismo volumen. El permiso no aparece. ¿Por qué, y qué dos caminos tenés?
  *Pista:* parte 2, el tercer bloque (cuándo corren los guiones) y su «qué no es».
- ¿Por qué `20-cuentas.sh` y `30-esquema.sh` se montan de a uno y no la carpeta `db/` entera en `/docker-entrypoint-initdb.d`?
  *Pista:* parte 2, el tercer bloque, y el comentario del `compose.yaml` sobre `10_postgis.sh`.
- Alguien te pasa el `compose.yaml` y la orden `up`, sin el archivo de variables. ¿Qué ve, y por qué es mejor eso que un sistema que arranca?
  *Pista:* parte 2, el cuarto bloque, y la salida del paso 1.
- Comparás EJ-N6.9 con EJ-N6.11. ¿Qué dos filas de la tabla cambiarías primero si EJ-N6.9 fuera a la otra computadora de la demostración, y por qué?
  *Pista:* parte 4, la tabla de EJ-N6.9, y [T-N6.4.2](#t-n6-4-2), el segundo bloque.
- La cláusula de E4 pide «consulta de zona y ruta; alta, modificación y consulta de un tramo». ¿Qué cumple hoy este `compose.yaml` y qué falta, y de quién es lo que falta: del archivo o de la API?
  *Pista:* parte 4, «Lo que esta primera parte no muestra».
- ¿Cuándo no aplica? Cuando depurás la API en tu computadora con `dotnet run`: ahí alcanza con la base sola, en su contenedor de [U-N6.2](#u-n6-2); el sistema entero en Compose es para lo que corre en otra computadora o en la demostración.
  *Pista:* parte 1, el último párrafo, y [T-N6.4.1](#t-n6-4-1), «Preguntas guía», la de cierre.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `image: postgis/postgis:latest` | `image: postgis/postgis:18-3.7`, etiqueta con versión |
| `POSTGRES_PASSWORD: "postgres"` en el archivo | `${POSTGRES_PASSWORD:?falta …}` y la copia del archivo de variables fuera del clon |
| `ports: ["5432:5432"]` en la base «por las dudas» | La base sin `ports`; la API la alcanza como `db` |
| `ports: ["8080:8080"]` en la API | `"127.0.0.1:${API_PUERTO:-8080}:8080"`: sólo la propia computadora, y el puerto se cambia sin tocar el archivo |
| Un `README` con «crear las cuentas a mano con `psql`» | `20-cuentas.sh` y `30-esquema.sh` en `/docker-entrypoint-initdb.d`, una vez |
| El volumen en `/var/lib/postgresql/data` | En `/var/lib/postgresql`, como pide la imagen 18 (EJ-N6.6) |

**Antipatrones.**
- **El archivo que sólo anda en la computadora del autor:** una ruta absoluta (`/home/ana/…`) en un volumen o en `build:`. Las de EJ-N6.11 son relativas a la carpeta del `compose.yaml`.
- **Copiar el código o los datos a la carpeta de la integración.** EJ-N6.11 los toma por su ruta (`context: ../..`, `../../Ejemplos/…/datos.sql`): cuando cambia el original, cambia el sistema.
- **Confiar en que los guiones de inicio corren siempre.** Corren con el volumen vacío; después, nunca.
- **Un `.env` dentro del clon con las claves reales.** Un `git add .` lo versiona.

**Puntos clave.**
- Un servicio por programa; la red y el volumen los crea Compose con el nombre del proyecto.
- La base no se publica: la API la encuentra por el nombre del servicio.
- La base nace con sus cuentas, su esquema y sus datos por los guiones de inicio, una sola vez.
- Las claves se interpolan desde un archivo fuera del repositorio; sin ellas, Compose no arranca.

#### 7. Anexo

**El `compose.yaml`, comentado.** Cada clave, con la pregunta que la decide:

| Clave | Pregunta que la completa | En EJ-N6.11 |
| --- | --- | --- |
| `name` | ¿Con qué prefijo se reconocen los contenedores, la red y el volumen de este sistema? | `guias-id1` |
| `services.<nombre>` | ¿Qué programas forman el sistema, y con qué nombre se buscan entre sí? | `db`, `api`, `panel` |
| `image` | ¿De qué imagen, con qué etiqueta fija? (con `build`, cómo se llama la que se construye) | `postgis/postgis:18-3.7`; `tramos-api:0.1.0` |
| `build.context` y `build.dockerfile` | ¿Desde qué carpeta se construye, y con qué Dockerfile? | la raíz del repositorio; los de EJ-N6.10 |
| `environment` | ¿Qué valores necesita el programa, y cuáles son claves que se interpolan? | las tres claves con `:?`; la cadena de la API |
| `volumes` (del servicio) | ¿Dónde guarda sus datos, y qué archivos lee al iniciar? | `datos:/var/lib/postgresql`; los guiones de `db/` |
| `healthcheck` y `depends_on` | ¿Cuándo está listo, y quién lo espera? | ver [T-N6.5.2](#t-n6-5-2) |
| `ports` | ¿Quién de fuera de la red del proyecto necesita llegar, y desde dónde? | la API y el panel, en `127.0.0.1` |
| `restart` | ¿Qué hace el motor si el programa termina? | `unless-stopped` |
| `volumes` (de arriba) | ¿Qué volúmenes nombrados son del sistema? | `datos` |

**Lista de verificación.**
- [ ] Toda imagen lleva una etiqueta con versión; ninguna es `latest`.
- [ ] Ninguna clave aparece escrita en el `compose.yaml`; cada una se interpola con `:?`.
- [ ] `docker compose config --quiet` con la plantilla sin completar falla y nombra las claves.
- [ ] La base no tiene `ports`; la API y el panel se publican en `127.0.0.1`.
- [ ] El volumen de PostgreSQL 18 va en `/var/lib/postgresql`.
- [ ] Los guiones de inicio se montan de a uno, numerados después de `10_postgis.sh`.
- [ ] Las rutas son relativas; nada se copia de otros ejemplos.
- [ ] El archivo de avisos de terceros tiene la fila de cada imagen nueva.

**Fuentes.** EJ-N6.11, `Integracion/ID-1-Compromiso-Desde-Cero/` del repositorio de guías (`compose.yaml`, `.env.example`, `db/`, `README.md`, `THIRD-PARTY-NOTICES.md` y `SALIDA.md`, pasos 1, 2, 4, 5b y 7); EJ-N6.10, `Ejemplos/Complementos/Entorno/EJ-N6.10/`; EJ-N3.16, `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/` (`TramosController.cs`); EJ-N2.12, `sql/datos.sql`. Lab-Documentos, repositorio público ([github.com/hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos)), revisión `19fa5b9`: `Guides/Media-File/Tus-Service/Demos/compose.yaml`. Consultadas el 2026-12-09: [Docker, *How Compose works*](https://docs.docker.com/compose/intro/compose-application-model/); [Docker, *Networking in Compose*](https://docs.docker.com/compose/how-tos/networking/); [Docker, *Interpolation*](https://docs.docker.com/reference/compose-file/interpolation/); [Docker, *Services* (referencia de Compose)](https://docs.docker.com/reference/compose-file/services/); [Docker, *docker compose up*](https://docs.docker.com/reference/cli/docker/compose/up/); [docker-library/docs, *postgres*](https://github.com/docker-library/docs/blob/master/postgres/content.md), «Initialization scripts»; [Docker, *Bind mounts*](https://docs.docker.com/engine/storage/bind-mounts/), «Bind-mounting over existing data»; [Spring Boot, *Development-time Services*](https://docs.spring.io/spring-boot/reference/features/dev-services.html), «Docker Compose Support»; [Kubernetes, *Overview*](https://kubernetes.io/docs/concepts/overview/).

<a id="t-n6-5-2"></a>
### T-N6.5.2 Arranque ordenado

Marca PPS: esencial · Escenarios: E4, E1 · Ejemplos: EJ-N6.11 (AC, integración; ver la apertura): su `healthcheck` y su falla provocada

#### 1. Resumen ejecutivo

**Qué se aprende.** A distinguir una base que está corriendo de una que está lista para atender, a escribirle a la base un chequeo que lo diga y a hacer que la API arranque recién cuando el chequeo da bien. También, qué espera `up --wait` y qué no.

**Qué se necesita.** El `compose.yaml` de [T-N6.5.1](#t-n6-5-1); saber leer el registro de un contenedor (`docker compose logs`).

Un contenedor puede estar corriendo y su programa todavía no atender: PostgreSQL, la primera vez, crea la base, corre los guiones de inicio, se apaga y vuelve a arrancar. Si la API llega antes, sus primeros pedidos fallan. Esta sección provoca esa falla con EJ-N6.11, la mide con la hora de cada cosa y la corrige con dos claves del `compose.yaml`. Es la pregunta de la metodología de este complemento: ¿cómo sé que la base está lista y no sólo corriendo?

#### 2. Definición

**¿Cómo se entera Compose de que la base, además de estar corriendo, ya acepta conexiones?**

**Respuesta: con un chequeo de salud (*healthcheck*): una orden que el motor corre dentro del contenedor cada tanto, y cuyo código de salida dice si el servicio está sano (`healthy`) o no.**

El código de salida de la orden decide: «0: success - the container is healthy and ready for use»; «1: unhealthy - the container isn't working correctly» (*Dockerfile reference*, `HEALTHCHECK`). Para PostgreSQL, la orden es `pg_isready`, que «is a utility for checking the connection status of a PostgreSQL database server», y devuelve «`0` to the shell if the server is accepting connections normally, `1` if the server is rejecting connections (for example during startup), `2` if there was no response to the connection attempt» (*pg_isready*, PostgreSQL 18). Resuelve que «corriendo» y «lista» sean dos estados distintos que se pueden ver: en `docker compose ps` la base figura `Up 8 seconds (healthy)`; la API y el panel, que no tienen chequeo, sólo `Up`. Los tiempos se ajustan con cuatro claves: `interval`, cada cuánto se chequea (10 s); `timeout`, cuánto espera cada chequeo (3 s); `retries`, cuántos fallos seguidos lo vuelven `unhealthy` (5: «It takes retries consecutive failures of the health check for the container to be considered unhealthy»); y `start_period` con `start_interval`: el período de arranque «provides initialization time for containers that need time to bootstrap. Probe failure during that period will not be counted towards the maximum number of retries», y el intervalo de arranque «is the time between health checks during the start period» (*Dockerfile reference*). EJ-N6.11 le da 60 s de arranque y chequea cada segundo mientras tanto: en el paso 4, los cuatro chequeos fallidos están separados por un segundo. Los fallos de esos 60 s no cuentan; después, cinco seguidos marcan la base `unhealthy`. Qué hace Compose con la API cuando la base queda `unhealthy` no se provocó: SIN VERIFICAR. **Qué no es:** el estado «corriendo» (`Up`) del contenedor, que sólo dice que el proceso existe. Tampoco es el puerto abierto: la base sin `ports` está sana igual, porque el chequeo corre adentro.

**¿Cómo hago que la API no arranque hasta que ese chequeo dé bien?**

**Respuesta: con `depends_on` en la API y la condición `service_healthy` sobre la base.**

La documentación de Compose es explícita: «On startup, Compose does not wait until a container is "ready", only until it's running» (*Control startup and shutdown order in Compose*). La condición cambia eso: `service_healthy` «Specifies that a dependency is expected to be "healthy"» antes de arrancar el servicio que depende de ella (referencia de Compose, `depends_on`). Resuelve el orden: medido en EJ-N6.11, Compose muestra `db-1 Waiting` y `db-1 Healthy` antes de `api-1 Starting`, y la API arrancó después del último chequeo fallido de la base. **Qué no es:** `depends_on` solo, sin condición. Esa forma corta equivale a `service_started` («An equivalent of the short syntax described previously», referencia de Compose, `depends_on`): espera a que el contenedor de la base arranque, no a que atienda. Es la falla provocada de abajo. Tampoco es la política de reinicio: `restart` vuelve a arrancar un contenedor que terminó, y la API de EJ-N6.11 no termina cuando no encuentra la base: sigue corriendo y responde 500.

**¿Por qué el chequeo no pregunta por el camino que usan `psql` y `pg_isready` por omisión?**

**Respuesta: porque mientras corren los guiones de inicio la imagen levanta un servidor temporal que escucha sólo por el socket; por eso el chequeo pregunta por la red (`-h 127.0.0.1`), donde sólo contesta el servidor definitivo.**

Un socket de Unix es un archivo especial por el que dos programas de la misma computadora se hablan sin pasar por la red; es el camino que usan `psql` y `pg_isready` cuando no se les da `-h`. La documentación de la imagen lo dice: «the temporary daemon started for these initialization scripts listens only on the Unix socket» (*postgres*, docker-library/docs). Medido en EJ-N6.11 (cuarta corrida, abajo): el servidor temporal escribe `listening on Unix socket` y nada más; el definitivo, tres segundos y medio después, `listening on IPv4 address "0.0.0.0", port 5432`. Con `-h 127.0.0.1`, el chequeo da `no response` hasta que arranca el definitivo. **Qué no es:** el ejemplo de la página de Compose, que chequea con `pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}`, sin `-h` (*Control startup and shutdown order*). Por lo que dice la documentación de la imagen, un chequeo por el socket podría contestar durante la inicialización, antes del servidor definitivo; con esta imagen no se probó, y queda SIN VERIFICAR.

**¿Qué garantiza la orden de instalación cuando devuelve la terminal, y qué no?**

**Respuesta: `up --wait` garantiza que la base está sana y que la API y el panel están corriendo; no que la API ya atienda, porque no tiene chequeo propio.**

`--wait` es «Wait for services to be running|healthy» (*docker compose up*): sano el que tiene chequeo, corriendo el que no. Compose igual imprime `Healthy` para la API y el panel, aunque no tienen chequeo (paso 4 de la salida). Resuelve que la orden de instalación termine cuando la base está lista. Medido en EJ-N6.11: en una corrida, un `curl` hecho apenas terminó `up --wait` falló con `curl: (56) Recv failure: Conexión reinicializada por la máquina remota` y `HTTP 000`; por eso `probar.sh` espera hasta 30 s a que `/capas` conteste, y en las corridas siguientes contestó al primer intento. **Qué no es:** una prueba de que el sistema funciona; ésa es `probar.sh`. Un chequeo propio de la API no se escribió aquí: la prueba de humo de la imagen, que arranca y responde, la escribe la guía 2.

```mermaid
sequenceDiagram
  participant C as Compose
  participant DB as db (PostGIS)
  participant API as api
  C->>DB: arranca el contenedor
  Note over DB: servidor temporal, sólo socket<br/>corren 10_, 20-, 30-, 50-
  C->>DB: pg_isready -h 127.0.0.1 (cada 1 s)
  DB-->>C: no response (rc 2)
  Note over DB: servidor definitivo, puerto 5432
  C->>DB: pg_isready -h 127.0.0.1
  DB-->>C: accepting connections (rc 0): healthy
  C->>API: recién ahora arranca (service_healthy)
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El primer alta del tramo en un sistema recién levantado no da 500 | C3: igual en el compromiso y en los Bloques |
| E2 | Igual para el bacheo | Igual que E1 |
| E3, E5, E6 | No aplica: QGIS se conecta cuando el sistema ya está arriba (E3), y la extensión opcional tiene su propia guía | — |
| E4 | En la otra computadora, más lenta o más cargada, el orden no depende de la suerte: la API espera lo que la base tarde | C3: en la demostración se ve en vivo; en el organismo, un reinicio de la computadora repite el arranque |
| E7 | No aplica: no cambia la rutina de ramas | — |

#### 4. Ejemplos concretos

**EJ-N6.11 (AC, integración; ver la apertura).** Aquí, el arranque: la falla provocada (paso 3) y las pruebas del sistema levantado bien (paso 5). Las órdenes, desde la carpeta de ID-1.

**Paso 3, la falla provocada: la API espera sólo a que la base esté corriendo.** No se toca `compose.yaml`: se le suma un segundo archivo que cambia una sola cosa. `pruebas/sin-espera.yaml`, completo:

```yaml
# Falla provocada de T-N6.5.2: la API sólo espera a que el contenedor de la base esté corriendo, no listo.
# Se suma al compose.yaml, que queda igual:
#   docker compose --env-file ../../../viales.env -f compose.yaml -f pruebas/sin-espera.yaml up -d
services:
  api:
    depends_on:
      db:
        condition: service_started
```

Con dos `-f`, Compose lee los dos archivos y el segundo pisa lo que repite del primero. Las órdenes:

```bash
docker compose --env-file ../../../viales.env -f compose.yaml -f pruebas/sin-espera.yaml up -d

# la consulta, cada medio segundo hasta el primer 200; escribe una línea cada vez que cambia el código (usa bc)
export LC_NUMERIC=C   # decimales con punto
ini=$(date +%s.%N); ult=""
for i in $(seq 1 240); do
  c=$(curl -s -o /tmp/r.txt -w '%{http_code}' "http://127.0.0.1:8080/api/tramos?ruta=RN9999")
  t=$(printf '%.1f' "$(echo "$(date +%s.%N) - $ini" | bc)")
  if [ "$c" != "$ult" ]; then echo "t=${t}s ($(date +%T.%3N))  HTTP $c  $(head -c 160 /tmp/r.txt)"; ult=$c; fi
  [ "$c" = 200 ] && break; sleep 0.5
done

# cuándo arrancó cada contenedor, y los últimos chequeos de la base
echo "db  StartedAt: $(docker inspect -f '{{.State.StartedAt}}' guias-id1-db-1)"
echo "api StartedAt: $(docker inspect -f '{{.State.StartedAt}}' guias-id1-api-1)"
docker inspect -f '{{range .State.Health.Log}}{{.Start}} rc={{.ExitCode}} {{.Output}}{{end}}' guias-id1-db-1 | tr -s '\n'

# el registro de la API, y el de la base con la hora de cada línea (la tabla de horas de abajo)
docker compose --env-file ../../../viales.env logs api | grep -m3 -E 'Exception|refused|starting up'
docker compose --env-file ../../../viales.env logs --no-log-prefix --timestamps db \
  | grep -E 'initdb.d|ready to accept|ERROR|FATAL|PANIC|shut|starting PostgreSQL|listening|init process|exited' | head -n 25

docker compose --env-file ../../../viales.env -f compose.yaml -f pruebas/sin-espera.yaml down -v
```

En la corrida, el puerto fue 18180. Lo que dijo la API, y su registro (segunda corrida):

```text
t=2.2s (10:24:50.604)  HTTP 500  {"type":"https://tools.ietf.org/html/rfc9110#section-15.6.1","title":"An error occurred while processing your request.","status":500,"traceId":"00-5751efc9fff20
t=16.6s (10:25:05.009)  HTTP 200  []
api-1  |       System.InvalidOperationException: An exception has been raised that is likely due to a transient failure.
api-1  |        ---> Npgsql.NpgsqlException (0x80004005): Failed to connect to 192.168.32.3:5432
api-1  |        ---> System.Net.Sockets.SocketException (111): Connection refused
```

La API respondió 500 durante 14 s: buscaba la base en el puerto 5432 y nadie atendía (`Connection refused`). Para ver por qué, la cuarta corrida repitió el paso con el registro de la base. Las horas, en UTC (las del registro de la base):

| Hora | Qué pasa |
| --- | --- |
| 13:39:38,33 | arranca el contenedor de la base |
| 13:39:38,87 | arranca la API, medio segundo después |
| 13:39:42 | primera respuesta de la API: `HTTP 500` |
| 13:39:43,43 | el servidor temporal ya acepta conexiones, pero sólo por el socket (`listening on Unix socket`) |
| 13:39:43,65 a 13:39:44,86 | corren `10_postgis.sh`, `20-cuentas.sh`, `30-esquema.sh` y `50-datos.sql` |
| 13:39:46,40 | `PostgreSQL init process complete; ready for start up.` |
| 13:39:46,88 | el servidor definitivo escucha en el puerto 5432 (`listening on IPv4 address "0.0.0.0", port 5432`) |
| 13:39:47 | primera respuesta `HTTP 200` |

En esa vuelta la API dio 500 durante 5 s, y en la siguiente, 3 s: la ventana cambia con lo que tarda la base, y en la segunda corrida fueron 14 s. En otra vuelta, con la computadora muy cargada, la API siguió en 500 los dos minutos de la espera; el registro de la base no se guardó y la causa queda SIN VERIFICAR (`SALIDA.md` §3). La falla no siempre se ve igual, y por eso la espera no puede depender de la suerte.

**Paso 4, con el `compose.yaml` tal cual.** La orden es la de [T-N6.5.1](#t-n6-5-1), `up -d --wait`. Lo que muestra Compose, sin las líneas «Creating» y «Created»:

```text
 Container guias-id1-panel-1 Starting 
 Container guias-id1-db-1 Starting 
 Container guias-id1-panel-1 Started 
 Container guias-id1-db-1 Started 
 Container guias-id1-db-1 Waiting 
 Container guias-id1-db-1 Healthy 
 Container guias-id1-api-1 Starting 
 Container guias-id1-api-1 Started 
 Container guias-id1-db-1 Waiting 
 Container guias-id1-api-1 Waiting 
 Container guias-id1-panel-1 Waiting 
 Container guias-id1-api-1 Healthy 
 Container guias-id1-panel-1 Healthy 
 Container guias-id1-db-1 Healthy 
[rc=0] (18 s)
```

El panel arranca enseguida, porque no depende de nadie; la API, recién después de `db-1 Healthy`. Los chequeos de la base, leídos con el tercer `docker inspect` del paso 3, muestran cuatro `no response` y después `accepting connections`. En el registro de la API, `docker compose --env-file ../../../viales.env logs api | grep -c Exception` dio 0 en esa corrida (`SALIDA.md` §4 junta las repeticiones).

**Paso 5, las pruebas del sistema levantado.**

```bash
bash pruebas/probar.sh 8080 8081
```

Con los puertos de la plantilla; en la corrida, `18180 18181`. `pruebas/probar.sh`, completo (es un ayudante de prueba):

```bash
#!/bin/bash
# probar.sh · las pruebas del sistema levantado: la API contra la base, y el panel.
# Uso (desde esta carpeta, con el sistema arriba):  bash pruebas/probar.sh [puerto-api] [puerto-panel]
# Da de alta el tramo RN99990040 (ILUSTRATIVO). Si ya existe, el alta responde 422, como en EJ-N3.3, y las consultas siguen.
API=http://127.0.0.1:${1:-8080}
PANEL=http://127.0.0.1:${2:-8081}
pedir() { echo; echo "\$ curl $*"; curl -sS -w '\nHTTP %{http_code}\n' "$@"; }

# «up --wait» espera a que la base esté sana y a que la API y el panel corran, pero la API no tiene healthcheck:
# puede tardar unos segundos más en atender. Se la espera hasta 30 s.
echo "\$ curl $API/capas   (hasta que conteste, como máximo 30 s)"
for i in $(seq 1 30); do curl -s -o /dev/null "$API/capas" && break; sleep 1; done
echo "la API contestó al intento $i"

pedir "$API/capas"
pedir "$API/api/tramos?ruta=RN9999"
pedir -i -X POST "$API/api/tramos" -H 'Content-Type: application/json' \
  -d '{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}'
pedir "$API/api/tramos?ruta=RN9999"
pedir "$API/api/tramos?ruta=RN9998"
echo; echo "\$ curl -s $PANEL/ | grep -o '<title>[^<]*</title>'"
curl -sS -o /tmp/panel.html -w 'HTTP %{http_code}\n' "$PANEL/"; grep -o '<title>[^<]*</title>' /tmp/panel.html
```

Salida (tercera corrida; del alta quedan el código y la ubicación):

```text
la API contestó al intento 1

$ curl http://127.0.0.1:18180/capas
["Domain","Application","Infrastructure","Contracts"]
HTTP 200

$ curl http://127.0.0.1:18180/api/tramos?ruta=RN9999
[]
HTTP 200

$ curl -i -X POST http://127.0.0.1:18180/api/tramos ...
HTTP/1.1 201 Created
Location: http://127.0.0.1:18180/api/tramos/e761c764-7d60-4634-9aac-5f9cc82d574a
HTTP 201

$ curl http://127.0.0.1:18180/api/tramos?ruta=RN9999
[{"id":"e761c764-7d60-4634-9aac-5f9cc82d574a","codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500}]
HTTP 200

$ curl http://127.0.0.1:18180/api/tramos?ruta=RN9998
[]
HTTP 200

$ curl -s http://127.0.0.1:18181/ | grep -o '<title>[^<]*</title>'
HTTP 200
<title>Home</title>
```

La API escribió en la base con su cuenta y la volvió a leer: el sistema levantado de cero hace el alta y la consulta del tramo (E1). Después de `probar.sh`, el paso 5 prueba los permisos de la cuenta: intenta borrar en `Tramos` con la cuenta de la aplicación, `tramos_app`. La clave se lee de la variable del servicio dentro del contenedor (las comillas simples evitan que la terminal la reemplace), y nunca se escribe:

```bash
docker compose --env-file ../../../viales.env exec -T db bash -c 'PGPASSWORD=$TRAMOS_APP_CLAVE psql -X -h 127.0.0.1 -U tramos_app -d tramos -c "DELETE FROM \"Tramos\""'
```

```text
ERROR:  permission denied for table Tramos
[rc=1]
```

Da `permission denied`, porque `30-esquema.sh` le dio sólo `SELECT`, `INSERT` y `UPDATE`.

#### 5. Preguntas guía

- Tu compañero dice: «Le puse `depends_on: [db]` a la API y igual a veces da 500 al principio». ¿Qué le falta, y con qué dos líneas de la salida se lo mostrás?
  *Pista:* parte 2, el segundo bloque, y la tabla de horas del paso 3.
- ¿Cómo sabés que la base está lista y no sólo corriendo? Nombrá la orden, el código de salida que esperás y dónde se ve el resultado sin entrar al contenedor.
  *Pista:* parte 2, el primer bloque; en el paso 4, la salida de `ps` de [T-N6.5.1](#t-n6-5-1).
- Copiás el chequeo del ejemplo de la página de Compose, sin `-h`. ¿Qué riesgo corrés con esta imagen, y cómo lo comprobarías antes de confiar en él?
  *Pista:* parte 2, el tercer bloque, su «qué no es», y la tabla de horas del paso 3.
- En la computadora del organismo, la base tarda 90 s en su primer arranque. ¿Qué clave del `healthcheck` mirás primero, y qué pasa con la API si se agota?
  *Pista:* parte 2, el primer bloque (`retries`, `start_period`).
- `up --wait` terminó con código 0 y el primer `curl` falló con `(56)`. ¿Está roto el sistema? ¿Qué hace `probar.sh` para no confundirse?
  *Pista:* parte 2, el cuarto bloque, y las líneas de espera de `probar.sh`.
- La falla provocada dio 500 durante 14 s, 5 s y 3 s en tres vueltas, y en otra no terminó. ¿Qué te dice eso sobre arreglarlo con un `sleep 20` antes de arrancar la API?
  *Pista:* parte 4, el párrafo que sigue a la tabla de horas.
- ¿Cuándo no aplica? Con la base ya inicializada y un servicio que no depende de ella, como el panel de este paso de la cadena: el panel no tiene `depends_on` porque no la usa.
  *Pista:* el comentario del panel en el `compose.yaml` de [T-N6.5.1](#t-n6-5-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `depends_on: [db]` | `depends_on: { db: { condition: service_healthy } }` |
| La base sin `healthcheck` | `pg_isready -h 127.0.0.1 -U tramos_app -d tramos` con `start_period` y `start_interval` |
| `sleep 20` en el arranque de la API | El chequeo decide cuándo; espera lo que tarde la base, ni más ni menos |
| `up -d` y, enseguida, la demostración | `up -d --wait` y una prueba que espera a que la API conteste |
| «Si da 500, reiniciá la API» | Leer el registro: `Connection refused` dice que la base no atendía |

**Antipatrones.**
- **Probar sólo en la propia computadora, ya caliente.** Con el volumen inicializado, la base arranca rápido y la falla no aparece; aparece la primera vez, en la otra computadora.
- **Un chequeo que pregunta por el lugar equivocado.** Un chequeo que contesta antes de que el servidor definitivo atienda da `healthy` demasiado temprano.
- **Confundir `Healthy` de Compose con «la API atiende».** Sin chequeo propio, ese `Healthy` sólo dice que el contenedor corre.

**Puntos clave.**
- Corriendo no es listo: Compose espera lo segundo sólo con `service_healthy`.
- El chequeo de PostgreSQL es `pg_isready`, por la red, porque el servidor temporal escucha sólo por el socket.
- `up --wait` espera la base sana; la API puede tardar unos segundos más.
- La falla provocada se ve en la primera inicialización, con un volumen vacío.

#### 7. Anexo

**El `healthcheck` y el `depends_on`, comentados.**

| Clave | Pregunta que la completa | En EJ-N6.11 |
| --- | --- | --- |
| `healthcheck.test` | ¿Qué orden, corrida adentro, da 0 sólo cuando el servicio atiende como lo va a usar el que depende? | `["CMD", "pg_isready", "-h", "127.0.0.1", "-U", "tramos_app", "-d", "tramos"]` |
| `interval` | ¿Cada cuánto se chequea, una vez arrancado? | 10 s |
| `timeout` | ¿Cuánto se espera cada chequeo antes de darlo por fallido? | 3 s |
| `retries` | ¿Cuántos fallos seguidos lo vuelven `unhealthy`? | 5 |
| `start_period` | ¿Cuánto puede tardar el primer arranque, con la inicialización? | 60 s |
| `start_interval` | ¿Cada cuánto se chequea durante ese arranque? | 1 s |
| `depends_on.<servicio>.condition` | ¿Qué espera el que depende: que arranque, que esté sano o que termine bien? | `service_healthy` |

`CMD` corre la orden sin intérprete de órdenes; `CMD-SHELL` la corre «using the container's default shell» (referencia de Compose, `healthcheck`), y hace falta si la orden usa variables o tuberías.

**Lista de verificación.**
- [ ] Todo servicio del que otro depende tiene `healthcheck`.
- [ ] El chequeo de la base pregunta por la red (`-h 127.0.0.1`).
- [ ] La dependencia usa `condition: service_healthy`, no la forma corta.
- [ ] `start_period` alcanza para la primera inicialización, medida con el volumen vacío.
- [ ] La falla provocada (`service_started`) se corrió y su registro dice `Connection refused`.
- [ ] Las pruebas después de `up --wait` esperan a que la API conteste.

**Fuentes.** EJ-N6.11, `Integracion/ID-1-Compromiso-Desde-Cero/` (`compose.yaml`, `pruebas/sin-espera.yaml`, `pruebas/probar.sh` y `SALIDA.md`, pasos 3 a 5 y §3). Consultadas el 2026-12-09: [Docker, *Control startup and shutdown order in Compose*](https://docs.docker.com/compose/how-tos/startup-order/); [Docker, referencia de Compose, `depends_on` y `healthcheck`](https://docs.docker.com/reference/compose-file/workload-spec/); [Docker, *Dockerfile reference*, `HEALTHCHECK`](https://docs.docker.com/reference/dockerfile/#healthcheck); [Docker, *docker compose up*](https://docs.docker.com/reference/cli/docker/compose/up/); [PostgreSQL 18, *pg_isready*](https://www.postgresql.org/docs/18/app-pg-isready.html); [docker-library/docs, *postgres*](https://github.com/docker-library/docs/blob/master/postgres/content.md).

<a id="t-n6-5-3"></a>
### T-N6.5.3 Respaldo y restauración

Marca PPS: complementario · Escenarios: E4 · Ejemplos: EJ-N6.12 (AC, construido); EJ-N6.11 (ver la apertura): su servicio `db` y su volumen; EJ-N2.12 (AC, guía 1: ver [T-N2.6.2](#t-n2-6-2)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A sacar el volcado de la base desde el servicio de Compose, a comprobar que sirve antes de necesitarlo, a saber qué orden borra los datos y cuál no, y a restaurar sobre el servicio sin pelearse con lo que sus guiones de inicio ya crearon.

**Qué se necesita.** El sistema de [T-N6.5.1](#t-n6-5-1), levantado y con un tramo dado de alta; el volcado y la restauración de [U-N2.6](#u-n2-6)<!-- etapa 6 -->.

Aquí sólo se suma lo que pone Compose: restaurar sobre el servicio y el volumen de EJ-N6.11; el procedimiento y la prueba en contenedor limpio son de [T-N2.6.1](#t-n2-6-1)<!-- etapa 6 -->, [T-N2.6.2](#t-n2-6-2)<!-- etapa 6 --> y EJ-N2.12. Lo que suma es concreto: el archivo sale del servicio, una opción de `down` borra el volumen, y la base que vuelve a nacer ya trae las cuentas, porque las crea el servicio. El Plan de Trabajo de la PPS lo pide en dos lugares: «Respaldo y restauración probados en instalación limpia», en el Bloque 1<!-- etapa 6: PA:L133 -->, y, como cierre de la etapa base, «Restauración en contenedor limpio con permisos intactos»<!-- etapa 6: PA:L228 -->, cuya evidencia es de EJ-N2.12.

#### 2. Definición

**¿Cómo sé que un respaldo de la base sirve antes de necesitarlo?**

**Respuesta: restaurándolo en una base de prueba y buscando en ella un dato que sé que estaba: un respaldo probado.**

Resuelve el peor momento posible para descubrir que el archivo no sirve: el día que hace falta. En el mismo servicio `db` caben dos bases; la de prueba se crea, se restaura, se mira y se borra, y la de verdad no se toca. Medido en EJ-N6.12: el volcado, en el formato personalizado de `pg_dump` (`-Fc`, el que lee `pg_restore`; [T-N2.6.1](#t-n2-6-1)<!-- etapa 6 -->), pesa 12.065 bytes, se restaura en `tramos_prueba` con código 0, y la consulta trae `RN99990040`. **Qué no es:** el código 0 de `pg_dump`, que sólo dice que el archivo se escribió. Tampoco es la prueba en un contenedor limpio, sin las cuentas, que es de EJ-N2.12 y muestra lo que el código 0 esconde: sin las cuentas, la restauración con `psql` termina con 0 y deja la base sin un permiso ([T-N2.6.2](#t-n2-6-2)<!-- etapa 6 -->).

**¿Qué orden de Compose se lleva la base, y cuál la deja?**

**Respuesta: `docker compose down -v` borra el volumen nombrado y con él la base; `down` sin `-v` borra los contenedores y la red, y el volumen queda.**

La referencia lo dice así: por omisión, `down` borra los «Containers for services defined in the Compose file» y las redes del archivo, y `-v` agrega «Remove named volumes declared in the "volumes" section of the Compose file and anonymous volumes attached to containers» (*docker compose down*). Resuelve no perder datos por una letra: medido en EJ-N6.12, `down -v` escribe `Volume guias-id1_datos Removed` y deja 0 volúmenes `guias-id1*`; en EJ-N6.11 (corrida de la guía de instalación), `down` sin `-v` deja `guias-id1_datos`, y el siguiente `up` encuentra el tramo de antes. **Qué no es:** `docker compose stop`, que detiene sin borrar nada. Tampoco es un respaldo: el volumen vive en la misma computadora, y si se borra o se rompe el disco, se va con él.

**Después de un `down -v`, ¿por qué no puedo restaurar el volcado sobre la base que el servicio vuelve a crear, y qué hago en cambio?**

**Respuesta: porque la base nueva no está vacía: la imagen y los guiones de inicio ya crearon las extensiones, las tablas y las zonas; se la recrea vacía, con su dueña, y se restaura en ella.**

Al volver a levantar con el volumen vacío, corren otra vez `10_postgis.sh`, `20-cuentas.sh`, `30-esquema.sh` y `50-datos.sql` ([T-N6.5.1](#t-n6-5-1)). El volcado trae todo eso de nuevo, y `pg_restore --exit-on-error` hace lo que su opción dice: «Exit if an error is encountered while sending SQL commands to the database. The default is to continue and to display a count of errors at the end of the restoration» (*pg_restore*, PostgreSQL 18). Medido en EJ-N6.12: se detiene en el primer objeto repetido, `schema "topology" already exists`, con código 1. La restauración que sirve: se detiene la API, se borra la base (`dropdb`), se crea vacía con su dueña (`createdb -O tramos_duenio`) y se restaura. Aquí está lo que suma Compose a EJ-N2.12: **las cuentas no vienen en el volcado, y no hubo que crearlas a mano**, porque las creó `20-cuentas.sh` al iniciar el servicio; los dueños y los permisos quedaron iguales a los de antes (`diff` sin diferencias). **Qué no es:** restaurar con `--exit-on-error` quitado, que seguiría y contaría errores al final, sin decir si la base quedó entera. `pg_restore` tiene otra vía, `--clean`, que antes de restaurar borra los objetos que va a crear y es «useful for overwriting an existing database» (*pg_restore*); con esta base no se probó, y queda SIN VERIFICAR.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1, E2 | Los tramos y bacheos cargados sobreviven a un error de operación: se vuelven a poner desde el volcado | C3: complementario en el compromiso; en el Bloque 1 el Plan pide el respaldo probado<!-- etapa 6: PA:L133 --> |
| E3, E5, E6 | No aplica: la geometría editada desde QGIS se respalda con la misma base, en los Bloques (E3); la extensión opcional tiene su propia guía | — |
| E4 | En la otra computadora, el procedimiento de la guía de instalación para empezar de cero sin perder lo cargado | C3: en el organismo, cada cuánto y dónde se guarda el volcado es una política que el Plan deja como «procedimiento sin política»<!-- etapa 6: PA:L466 --> |
| E7 | No aplica: no cambia la rutina de ramas | — |

#### 4. Ejemplos concretos

**EJ-N6.12 (AC, construido).**
- **Qué demuestra:** el volcado desde el servicio `db`, con el archivo fuera del contenedor y del repositorio; el respaldo probado en una base de prueba; que `down -v` se lleva la base; la falla de restaurar sobre la base que vuelve a crear el servicio; y la restauración que deja dueños y permisos iguales, con la API consultando y dando de alta con su cuenta.
- **Precondiciones:** el sistema de EJ-N6.11 levantado, con `RN99990040` dado de alta (`bash pruebas/probar.sh 8080 8081`); el archivo de variables de ID-1 y una carpeta para el respaldo, los dos fuera del repositorio.
- **Resultado esperado:** el paso 5 termina con 1 y `schema "topology" already exists`; el paso 7 dice «dueños y permisos: iguales»; el paso 8 trae `RN99990040` y da 201 al alta de `RN99990050`.
- **Dónde:** `Ejemplos/Complementos/Entorno/EJ-N6.12/` del repositorio de guías, con `README.md`, `restaurar.sh` (los pasos, con la orden de cada uno) y `SALIDA.md` (dos corridas del 2026-12-09; se muestra la segunda). Entorno: las de EJ-N6.11.

**Cuidado.** El paso 3 corre `down -v`, que borra la base. Se corre sólo sobre una base de prueba, o después de comprobar el respaldo (paso 2).

La corrida entera, desde la raíz del repositorio, es `bash Ejemplos/Complementos/Entorno/EJ-N6.12/restaurar.sh ../viales.env ../respaldo`. A mano, paso por paso, desde la carpeta de ID-1, con dos nombres cortos para el archivo de variables y la carpeta del respaldo:

```bash
ENVF=../../../viales.env
RESP=../../../respaldo
mkdir -p "$RESP"
```

`pg_dump`, `pg_restore`, `createdb` y `dropdb` son los de la imagen de la base: corren dentro del servicio con `exec -T` (`-T`: sin terminal interactiva, para que el archivo entre y salga por la entrada y la salida estándar).

**Paso 1, el respaldo.** El archivo sale del servicio y queda en la carpeta del respaldo; también se guardan los dueños y los permisos de antes, para compararlos después:

```bash
docker compose --env-file "$ENVF" exec -T db pg_dump -U postgres -Fc tramos > "$RESP/tramos.dump"
ls -l "$RESP/tramos.dump" | awk '{print $5, "bytes"}'
docker compose --env-file "$ENVF" exec -T db psql -X -U postgres -d tramos -c "\dt" -c "\dp" > "$RESP/permisos-antes.txt"
wc -l < "$RESP/permisos-antes.txt"
```

```text
12065 bytes
40
```

(El tamaño del volcado y las líneas de la lista de dueños y permisos; el volcado de esta base, con un tramo, pesa 12 KB.) En esa lista, `tramos_app` tiene `arw` sobre `Tramos` (leer, dar de alta, modificar) y `r` sobre las demás tablas. Dos filas de `permisos-antes.txt`, tal como salieron (el archivo entero está en `SALIDA.md`, §5, paso 1):

```text
 public   | Rutas                 | table    | tramos_duenio=arwdDxtm/tramos_duenio+|                   | 
          |                       |          | tramos_app=r/tramos_duenio           |                   | 
 public   | Tramos                | table    | tramos_duenio=arwdDxtm/tramos_duenio+|                   | 
          |                       |          | tramos_app=arw/tramos_duenio         |                   | 
```

**Paso 2, ¿sirve? Se prueba en una base de prueba del mismo servicio.**

```bash
docker compose --env-file "$ENVF" exec -T db createdb -U postgres -O tramos_duenio tramos_prueba
docker compose --env-file "$ENVF" exec -T db pg_restore -U postgres --exit-on-error -d tramos_prueba < "$RESP/tramos.dump"
docker compose --env-file "$ENVF" exec -T db psql -X -U postgres -d tramos_prueba -c 'SELECT "Codigo", "RutaCodigo" FROM "Tramos" ORDER BY "Codigo"'
docker compose --env-file "$ENVF" exec -T db dropdb -U postgres tramos_prueba
```

```text
   Codigo   | RutaCodigo 
------------+------------
 RN99990040 | RN9999
(1 row)
```

Las cuatro órdenes terminaron con 0. El respaldo sirve; recién ahora se puede arriesgar la base.

**Paso 3, se pierde el volumen.**

```bash
docker compose --env-file "$ENVF" down -v
echo "volúmenes guias-id1*: $(docker volume ls -q --filter name=guias-id1 | wc -l)"
```

```text
 Container guias-id1-panel-1 Removed 
 Container guias-id1-api-1 Removed 
 Container guias-id1-db-1 Removed 
 Volume guias-id1_datos Removed 
 Network guias-id1_default Removed 
volúmenes guias-id1*: 0
```

(Sin las líneas «Stopping» y «Removing» de cada contenedor.)

**Paso 4, el sistema otra vez desde cero.** `up -d --wait`, como en [T-N6.5.1](#t-n6-5-1), y la consulta de la ruta, después de esperar a que la API conteste ([T-N6.5.2](#t-n6-5-2)):

```bash
docker compose --env-file "$ENVF" up -d --wait
for i in $(seq 1 30); do curl -s -o /dev/null http://127.0.0.1:8080/capas && break; sleep 1; done   # esperar a la API, hasta 30 s
curl -s 'http://127.0.0.1:8080/api/tramos?ruta=RN9999'
```

```text
[]
```

La base nueva tiene sus cuentas, su esquema, sus zonas y sus rutas, y no tiene el tramo. Es lo que encuentra quien hace `down -v` sin respaldo. Sin la línea de espera, la consulta puede fallar con `curl: (56)` ([T-N6.5.2](#t-n6-5-2), el cuarto bloque).

**Paso 5, la falla provocada: restaurar encima de la base que crearon los guiones de inicio.**

```bash
docker compose --env-file "$ENVF" exec -T db pg_restore -U postgres --exit-on-error -d tramos < "$RESP/tramos.dump"
```

```text
pg_restore: error: could not execute query: ERROR:  schema "topology" already exists
Command was: CREATE SCHEMA topology;
[rc=1]
```

`[rc=1]` es el código de salida. El esquema `topology` no lo crean los guiones de `db/`: es de PostGIS, del `10_postgis.sh` de la imagen, que corre primero (la lista de tablas de [T-N6.5.1](#t-n6-5-1), paso 4, lo muestra con dueño `postgres`).

**Paso 6, la restauración.**

```bash
docker compose --env-file "$ENVF" stop api
docker compose --env-file "$ENVF" exec -T db dropdb -U postgres tramos
docker compose --env-file "$ENVF" exec -T db createdb -U postgres -O tramos_duenio tramos
docker compose --env-file "$ENVF" exec -T db pg_restore -U postgres --exit-on-error -d tramos < "$RESP/tramos.dump"
docker compose --env-file "$ENVF" start api
```

Las cinco terminaron con 0. La API se detiene antes para que nadie use la base mientras se recrea; qué pasa con `dropdb` y la API encendida no se probó.

**Paso 7, los dueños y los permisos: los de antes.**

```bash
docker compose --env-file "$ENVF" exec -T db psql -X -U postgres -d tramos -c "\dt" -c "\dp" > "$RESP/permisos-despues.txt"
diff "$RESP/permisos-antes.txt" "$RESP/permisos-despues.txt" && echo "dueños y permisos: iguales"
docker compose --env-file "$ENVF" exec -T db psql -X -U postgres -d tramos -c "\du tramos_*"
```

```text
dueños y permisos: iguales
   Role name   | Attributes 
---------------+------------
 tramos_app    | 
 tramos_duenio | 
```

La comparación, no el código de salida, es lo que prueba la restauración (como en EJ-N2.12).

**Paso 8, la API con su cuenta sobre la base restaurada.**

```bash
for i in $(seq 1 30); do curl -s -o /dev/null http://127.0.0.1:8080/capas && break; sleep 1; done   # la API acaba de volver (paso 6)
curl -s 'http://127.0.0.1:8080/api/tramos?ruta=RN9999'
curl -s -o /dev/null -w 'HTTP %{http_code}\n' -X POST http://127.0.0.1:8080/api/tramos -H 'Content-Type: application/json' \
  -d '{"codigo":"RN99990050","superficie":"NoPavimentada","progresivaOrigenKm":31.5,"progresivaDestinoKm":40}'
curl -s 'http://127.0.0.1:8080/api/tramos?ruta=RN9999'
```

```text
[{"id":"e761c764-7d60-4634-9aac-5f9cc82d574a","codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500}]
HTTP 201
[{"id":"e761c764-…","codigo":"RN99990040",…},{"id":"34fe3330-949a-4997-babc-0308dc2196dc","codigo":"RN99990050","superficie":"NoPavimentada","progresivaOrigenKm":31.500,"progresivaDestinoKm":40.000}]
```

(La última respuesta va recortada con «…».) El tramo de antes volvió con su mismo id, y la cuenta de la aplicación sigue pudiendo dar de alta. En la corrida, el puerto fue 18180. Al terminar la prueba, `docker compose --env-file "$ENVF" down -v` desde la carpeta de ID-1.

**Lo que no muestra.** El respaldo programado y cuánto tiempo se guarda; la copia fuera de la computadora; la restauración en otra computadora; las cuentas de técnico y de consulta, que son de EJ-N2.12.

**EJ-N2.12 (AC, guía 1: ver [T-N2.6.2](#t-n2-6-2)<!-- etapa 6 -->).** Lo que esta sección usa de él: su `sql/datos.sql`, que es el `50-datos.sql` del servicio, y su evidencia de la restauración en un contenedor limpio, que no se repite aquí.

#### 5. Preguntas guía

- ¿Cómo sabés que tu respaldo sirve antes de necesitarlo? Escribí las órdenes y decí qué línea de la salida te convence.
  *Pista:* parte 2, el primer bloque, y el paso 2.
- Un compañero quiere «limpiar» el sistema antes de la demostración y escribe `docker compose down -v`. ¿Qué le preguntás antes de que apriete Enter?
  *Pista:* parte 2, el segundo bloque, y el «Cuidado» de la parte 4.
- Restaurás y `pg_restore` dice `schema "topology" already exists`. ¿Qué pasó antes, y cuál de los dos caminos de la parte 2 está probado?
  *Pista:* parte 2, el tercer bloque, y los pasos 4 y 5.
- En EJ-N2.12 había que crear las cuentas antes de restaurar; en EJ-N6.12 no. ¿Por qué? ¿Qué pasaría si `20-cuentas.sh` cambiara la clave de `tramos_app`?
  *Pista:* parte 2, el tercer bloque, la frase en negrita; para la clave, [T-N6.5.1](#t-n6-5-1), el `20-cuentas.sh` y el `.env.example`.
- ¿Por qué el paso 6 detiene la API antes del `dropdb`?
  *Pista:* el párrafo que sigue a las órdenes del paso 6.
- ¿Cuándo no aplica? Cuando la base sólo tiene lo que crean los guiones de inicio, sin nada cargado: ahí `down -v` y `up` la devuelven igual, y no hay nada que respaldar.
  *Pista:* el paso 4 y su párrafo.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `pg_dump` terminó con 0: «el respaldo está» | Restaurado en `tramos_prueba` y el tramo encontrado |
| El volcado dentro del contenedor o en la carpeta del clon | Fuera del contenedor y del repositorio, por la salida estándar |
| `down -v` para «reiniciar» | `down` para apagar; `-v` sólo con el respaldo probado |
| Restaurar encima de la base recién creada y seguir ante los errores | Recrear la base vacía con su dueña y restaurar con `--exit-on-error` |
| «Restauró sin error» | `diff` de dueños y permisos, y la API consultando con su cuenta |

**Antipatrones.**
- **El respaldo en el mismo volumen.** Se va con el `down -v` que se quería prevenir.
- **Probar la restauración en la base de verdad.** Si el volcado no sirve, ya no hay base.
- **Confiar en el código de salida de la restauración.** Lo que la prueba es la comparación.

**Puntos clave.**
- Un respaldo sirve si se restauró y se encontró lo que tenía que estar.
- `down -v` borra la base; `down` la deja.
- La base que vuelve a nacer no está vacía: se recrea vacía y se restaura en ella.
- Con Compose, las cuentas las crea el servicio; el volcado trae dueños y permisos.

#### 7. Anexo

**El procedimiento de respaldo, comentado.** Es una sección de la guía de instalación ([T-N6.5.4](#t-n6-5-4)) y del manual técnico ([H-2](#h-2)); cada paso, con su pregunta:

| Paso | Pregunta que lo completa | En EJ-N6.12 |
| --- | --- | --- |
| Volcar | ¿Desde qué servicio, con qué formato, y a qué carpeta fuera del repositorio? | `exec -T db pg_dump -Fc` a `$RESP/tramos.dump` |
| Guardar lo de antes | ¿Con qué voy a comparar? | `\dt` y `\dp` a `permisos-antes.txt` |
| Probar | ¿En qué base de prueba, y qué dato busco? | `tramos_prueba`, el tramo `RN99990040` |
| Detener lo que usa la base | ¿Quién escribe en la base mientras la recreo? | la API: `stop api` |
| Recrear | ¿Quién es la dueña de la base vacía? | `createdb -O tramos_duenio` |
| Restaurar | ¿Con qué opción se detiene ante el primer error? | `pg_restore --exit-on-error` |
| Comprobar | ¿Qué comparación prueba que quedó igual? | `diff` de dueños y permisos; la API consulta y da de alta |

La política (cada cuánto, cuántas copias, dónde fuera de la computadora) no es parte del ejemplo: es una decisión del organismo.

**Lista de verificación.**
- [ ] El volcado queda fuera del contenedor y del repositorio.
- [ ] El respaldo se restauró en una base de prueba y se encontró un dato conocido.
- [ ] Nadie corre `down -v` sin el respaldo probado.
- [ ] La API se detiene antes de recrear la base.
- [ ] La base se recrea vacía, con su dueña, antes de restaurar.
- [ ] Dueños y permisos se comparan con los de antes.

**Fuentes.** EJ-N6.12, `Ejemplos/Complementos/Entorno/EJ-N6.12/` (`README.md`, `restaurar.sh` y `SALIDA.md`, pasos 0 a 8); EJ-N6.11, `Integracion/ID-1-Compromiso-Desde-Cero/` (`SALIDA.md`, §7); EJ-N2.12, `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/`. Consultadas el 2026-12-09: [Docker, *docker compose down*](https://docs.docker.com/reference/cli/docker/compose/down/); [PostgreSQL 18, *pg_restore*](https://www.postgresql.org/docs/18/app-pgrestore.html).

<a id="t-n6-5-4"></a>
### T-N6.5.4 Guía de instalación

Marca PPS: esencial · Escenarios: E4 · Ejemplos: EJ-N6.11 (AC, integración; ver la apertura): su `INSTALACION.md`

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir el documento con el que una persona que no estuvo en el proyecto instala el sistema desde el repositorio, lo comprueba, lo apaga, lo enciende y lo actualiza, y sabe qué no tocar. También, a probar ese documento con otra persona antes de entregarlo.

**Qué se necesita.** El sistema de [T-N6.5.1](#t-n6-5-1) y [T-N6.5.2](#t-n6-5-2), y el procedimiento de respaldo de [T-N6.5.3](#t-n6-5-3).

Todo lo de este capítulo vive en archivos que los practicantes entienden porque los escribieron. Quien instala en el organismo no los escribió, y los practicantes no van a estar al lado. La tarea 9 del Plan de Trabajo de la PPS le asigna al perfil A «instalación, contenedores, respaldo y avisos de terceros»<!-- etapa 6: PC:L328 -->, y el compromiso incluye la «documentación»<!-- etapa 6: PC:L178 -->. Esta sección muestra la guía de instalación de EJ-N6.11, entera, y cómo se ensaya entre pares, que es la forma de saber que sirve.

#### 2. Definición

**¿Qué necesita leer alguien del organismo para instalar sin los practicantes?**

**Respuesta: una guía de instalación: lo que tiene que haber antes en la computadora, los pasos con su orden exacta, cómo se comprueba que funciona, cómo se apaga, se enciende y se actualiza, qué no hay que hacer y qué hacer si algo falla.**

Resuelve que E4 no dependa de que el autor esté al lado. Cada paso trae la orden tal como se escribe, y cada comprobación, lo que se tiene que ver: en EJ-N6.11, «la base tiene que figurar `healthy`», «el alta del tramo `RN99990040` responde `HTTP 201` la primera vez». La guía le habla a quien instala, no a quien programa: no explica Compose ni el esquema, dice qué escribir y qué mirar. **Qué no es:** la guía de usuario, que en la misma tarea es del perfil B y le habla a quien usa el panel ([H-1](#h-1)<!-- etapa 6 -->). Tampoco es el manual técnico ([H-2](#h-2)), que el Plan describe más amplio: «arquitectura, instalación con contenedores, configuración, preparación y actualización de la base, respaldo y restauración, y conexión de QGIS, en la medida de lo construido»<!-- etapa 6: FPT:L779-L780 -->; la guía de instalación es la parte de ese manual que se lee de pie, frente a la computadora. Ni es el `README.md` de la carpeta, que le explica al desarrollador qué hay y cómo se regenera el esquema.

**¿Cómo sé que esa guía funciona sin mí al lado?**

**Respuesta: con un ensayo entre pares: otra persona la sigue, en otra computadora, desde un clon limpio y sin preguntar; quien la escribió sólo mira y anota dónde se trabó.**

Es la metodología que el temario fija para este capítulo, el «Ensayo de E4 entre pares»<!-- etapa 6: ART §5.8.1, «Metodología» -->: «uno clona en una máquina ajena y el otro observa»<!-- etapa 6: DET §3.5 -->. Resuelve lo que el autor no ve: lo que da por sabido, la orden que corrió una vez y no anotó, la imagen que ya tenía bajada. La prueba de concepto PdC-1 del caso pone la vara: «no se cumple con una imagen o un volumen ya cargados, sino desde un clon limpio» ([integraciones](#mr-integraciones)<!-- etapa 6 -->). **Qué no es:** que el autor siga su propia guía en su propia computadora. Eso es lo que hizo la corrida de EJ-N6.11 (abajo): sirve para comprobar que cada orden existe y hace lo que dice, pero corrió en la computadora donde se construyeron las imágenes, con la imagen de PostGIS ya bajada. El ensayo entre pares, en otra computadora, es el cierre de ID-1 (la etapa I5; ver el estado en la apertura).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1, E2 | Quien instala deja el sistema listo para el alta del tramo y del bacheo, y la sección «Comprobar» prueba el alta del tramo | C3: en el compromiso, la guía cubre la base, la API y el panel; en los Bloques suma QGIS |
| E3, E5, E6 | No aplica: la conexión de QGIS entra en la guía cuando se construya, en los Bloques (E3); la extensión opcional tiene su propia guía | — |
| E4 | Es el documento del escenario: con él, la otra computadora levanta el sistema sin los practicantes | C3: en la demostración, la sigue un compañero; en el organismo, quien administre la computadora, con un entorno de destino que el Plan deja «a confirmar»<!-- etapa 6: PA:L466 --> |
| E7 | No aplica: la guía se revisa en un PR como cualquier archivo; la rutina no cambia | — |

#### 4. Ejemplos concretos

**EJ-N6.11 (AC, integración; ver la apertura).** Aquí, su guía de instalación y la corrida que siguió sus órdenes para instalar, apagar, encender y actualizar (`SALIDA.md` §7).

`Integracion/ID-1-Compromiso-Desde-Cero/INSTALACION.md`, completo:

~~~markdown
# Guía de instalación del sistema de tramos

Para quien instala el sistema desde el repositorio, sin los practicantes al lado. Al terminar quedan corriendo, en un equipo con Linux, tres servicios: la base de datos (PostgreSQL con PostGIS), la API y el panel.

Esta guía no es la guía de usuario (cómo se usa el panel) ni el manual técnico (cómo está hecho el sistema).

## Índice

1. Lo que tiene que haber antes
2. Instalar
3. Comprobar que funciona
4. Apagar, encender y actualizar
5. Lo que no hay que hacer
6. Si algo falla

## 1. Lo que tiene que haber antes

| Qué | Para qué | Cómo se comprueba |
| --- | --- | --- |
| Docker Engine con el complemento Compose. Probado con Engine 29.10.1 y Compose v5.8.1 | correr los tres servicios | `docker version` y `docker compose version` |
| Git | traer el repositorio | `git --version` |
| Salida a internet hacia Docker Hub, `mcr.microsoft.com` y `api.nuget.org` | bajar las imágenes y los paquetes la primera vez | la primera vez, `build` y `up` los bajan; si no hay salida, fallan |
| Los puertos 8080 y 8081 del equipo libres | la API y el panel | `ss -ltn` no los muestra; si están ocupados, se cambian en el archivo de variables (§2, paso 3) |
| Un usuario que pueda usar Docker | correr las órdenes de esta guía | `docker ps` responde sin error |

No hace falta instalar .NET ni PostgreSQL: las imágenes los traen.

## 2. Instalar

Todas las órdenes se escriben en una terminal. Desde el paso 2, en la carpeta `Integracion/ID-1-Compromiso-Desde-Cero` del repositorio, donde deja el paso 1.

**Paso 1. Traer el repositorio.**

```bash
git clone <dirección-del-repositorio> guias
cd guias/Integracion/ID-1-Compromiso-Desde-Cero
```

**Paso 2. Copiar la plantilla de las variables fuera del repositorio.** Las claves no se guardan nunca dentro del clon. La copia va tres carpetas más arriba, al lado de la carpeta `guias`:

```bash
cp .env.example ../../../viales.env
chmod 600 ../../../viales.env
```

**Paso 3. Completar las claves.** El archivo tiene tres claves vacías: `POSTGRES_PASSWORD`, `TRAMOS_DUENIO_CLAVE` y `TRAMOS_APP_CLAVE`. Cada una lleva un valor distinto. Esta orden genera uno al azar:

```bash
head -c 18 /dev/urandom | od -An -tx1 | tr -d ' \n'; echo
```

Se pega cada valor después del `=` de su línea, con un editor de texto. Si los puertos 8080 u 8081 están ocupados, se cambian `API_PUERTO` y `PANEL_PUERTO` en el mismo archivo.

**Paso 4. Comprobar el archivo.** Esta orden no muestra las claves; si falta alguna, dice cuál:

```bash
docker compose --env-file ../../../viales.env config --quiet
```

Si no escribe nada, el archivo está completo.

**Paso 5. Levantar el sistema.**

```bash
docker compose --env-file ../../../viales.env build
docker compose --env-file ../../../viales.env up -d --wait
```

La primera vez, `build` tarda varios minutos: baja las imágenes y compila la API y el panel. Después, `up` crea la base con sus cuentas, sus tablas y las zonas y rutas de ejemplo. `up` termina cuando la base está lista y la API y el panel corren; la API puede tardar unos segundos más en atender. Las siguientes veces la base ya existe y no se vuelve a crear.

## 3. Comprobar que funciona

```bash
docker compose --env-file ../../../viales.env ps
bash pruebas/probar.sh 8080 8081
```

En `ps`, la base tiene que figurar `healthy`, y la API y el panel, `Up`. `probar.sh` consulta la API, da de alta un tramo de ejemplo, lo vuelve a consultar y abre el panel. Lo esperado:

- `/capas` responde `HTTP 200`;
- el alta del tramo `RN99990040` responde `HTTP 201` la primera vez;
- la consulta de la ruta `RN9999` lo trae;
- el panel responde `HTTP 200`.

El panel se abre en un navegador del mismo equipo en `http://127.0.0.1:8081`, y la API, en `http://127.0.0.1:8080`. Los dos se publican sólo en `127.0.0.1`: desde otro equipo no se ven.

## 4. Apagar, encender y actualizar

| Para | Orden | Qué pasa con los datos |
| --- | --- | --- |
| apagar | `docker compose --env-file ../../../viales.env down` | quedan en el volumen `guias-id1_datos`; los contenedores y la red se borran |
| encender | `docker compose --env-file ../../../viales.env up -d --wait` | se usan los del volumen: el registro de la base dice `Skipping initialization` |
| actualizar después de `git pull` | `docker compose --env-file ../../../viales.env build` y después `docker compose --env-file ../../../viales.env up -d --wait` | se usan los del volumen. `build` reconstruye las imágenes de la API y del panel; que `up` recree sus contenedores cuando el código cambió no se probó (SIN VERIFICAR) |

## 5. Lo que no hay que hacer

- **`down -v` borra la base.** La opción `-v` borra el volumen con los datos. Sólo se usa para empezar de cero, y antes se hace un respaldo (el procedimiento está en `Ejemplos/Complementos/Entorno/EJ-N6.12/`).
- **No guardar el archivo de variables dentro del repositorio** ni mandarlo por correo o por chat. Se guarda en un lugar seguro: las cuentas de la base se crean con esas claves la primera vez, y la API usa la suya cada vez que arranca.
- **No cambiar la etiqueta de la imagen de la base** (`postgis/postgis:18-3.7`) sin probar antes la migración de los datos.

## 6. Si algo falla

| Lo que se ve | Qué significa | Qué hacer |
| --- | --- | --- |
| `required variable TRAMOS_APP_CLAVE is missing a value: falta TRAMOS_APP_CLAVE en el archivo de variables` (o el nombre de otra clave) | una clave quedó vacía | completarla en `../../../viales.env` (§2, paso 3) |
| un error que nombra el puerto 8080 u 8081 | el puerto está ocupado por otro programa | cambiar `API_PUERTO` o `PANEL_PUERTO` en el archivo de variables y repetir el paso 5 |
| la base no figura `healthy` en `ps` | la base no llegó a estar lista | ver su registro: `docker compose --env-file ../../../viales.env logs db` |
| la API responde `HTTP 500` | la API no llega a la base | ver su registro: `docker compose --env-file ../../../viales.env logs api` |
~~~

Cinco decisiones de esta guía, cada una con su motivo:
- **La copia de las variables va tres carpetas arriba, al lado del clon** (`../../../viales.env`): fuera del repositorio, para que ningún `git add` la alcance, y en un lugar fijo, para que todas las órdenes digan lo mismo. `chmod 600` la deja legible sólo para su dueño.
- **La orden para generar las claves está en la guía.** Quien instala no tiene por qué saber inventar una clave al azar; `head -c 18 /dev/urandom | od -An -tx1 | tr -d ' \n'` escribe 36 caracteres hexadecimales.
- **El paso 4 comprueba el archivo sin mostrar las claves.** `config --quiet` sólo habla si falta algo ([T-N6.5.1](#t-n6-5-1), paso 1).
- **«Si algo falla» copia el texto que se ve sólo donde salió de una corrida:** el mensaje de la clave que falta (paso 1 de la salida) y el `HTTP 500` de la falla provocada (paso 3). El puerto ocupado no se provocó: la fila describe el error sin inventar su texto. Cada fila trae la orden que muestra el registro o el arreglo.
- **La fila de «actualizar» dice lo que no se probó.** Que `up` recree la API y el panel cuando cambió el código queda SIN VERIFICAR en la propia guía, como corresponde.

**La corrida de la guía.** Se siguieron las órdenes de los §2 a §4, en la computadora donde se construyeron las imágenes, con los puertos 18180 y 18181. Las líneas de Compose que repiten «Creating», «Stopping», «Removing» y «Waiting» se omiten; de `probar.sh` quedan los códigos.

```text
### A. instalar: build y up --wait; las pruebas
$ docker compose --env-file ../../../viales.env build
 Image tramos-api:0.1.0 Built 
 Image tramos-panel:0.1.0 Built 
$ docker compose --env-file ../../../viales.env up -d --wait
[rc=0]
$ docker compose --env-file ../../../viales.env ps
SERVICE   STATUS
api       Up Less than a second
db        Up 5 seconds (healthy)
panel     Up 5 seconds
$ bash pruebas/probar.sh 18180 18181
la API contestó al intento 1
HTTP 200
HTTP 200
HTTP/1.1 201 Created
HTTP 201
HTTP 200
HTTP 200
HTTP 200

### B. apagar: down, sin -v
$ docker compose --env-file ../../../viales.env down
 Container guias-id1-panel-1 Removed 
 Container guias-id1-api-1 Removed 
 Container guias-id1-db-1 Removed 
 Network guias-id1_default Removed 
$ docker volume ls --filter name=guias-id1
guias-id1_datos

### C. encender: up --wait, con el volumen de antes
$ docker compose --env-file ../../../viales.env up -d --wait
[rc=0]
$ docker compose --env-file ../../../viales.env logs db | grep -E 'initdb.d|Skipping initialization'
PostgreSQL Database directory appears to contain a database; Skipping initialization
$ curl -s 'http://127.0.0.1:18180/api/tramos?ruta=RN9999'
[{"id":"2ffe002c-a902-47dc-b380-893dae1286f7","codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500}]

### D. actualizar: build y up --wait otra vez
$ docker compose --env-file ../../../viales.env build
 Image tramos-api:0.1.0 Built 
 Image tramos-panel:0.1.0 Built 
$ docker compose --env-file ../../../viales.env up -d --wait
 Container guias-id1-panel-1 Running 
 Container guias-id1-db-1 Running 
 Container guias-id1-api-1 Running 
[rc=0]
$ curl -s 'http://127.0.0.1:18180/api/tramos?ruta=RN9999'
[{"id":"2ffe002c-a902-47dc-b380-893dae1286f7","codigo":"RN99990040",…}]
```

(La última respuesta, recortada con «…», es igual a la de C.)

Lo que prueba: `down` sin `-v` deja el volumen; al encender, la base no se vuelve a crear (`Skipping initialization`) y el tramo sigue; sin cambios en el código, `up` deja los tres contenedores como estaban (`Running`). Lo que no prueba: la otra computadora, ni que `up` recree los contenedores cuando el código cambió; la referencia de Compose dice que, si la configuración o la imagen de un servicio cambiaron, `up` «picks up the changes by stopping and recreating the containers» (*docker compose up*), pero con este sistema no se corrió.

**El ensayo entre pares, paso por paso** (criterio de esta guía, sobre la metodología del temario):
1. Quien ensaya usa una computadora donde nunca se levantó el sistema, con Docker Engine y Compose, y sin las imágenes `tramos-*` ni `postgis/postgis:18-3.7` bajadas (`docker image ls` no las muestra).
2. Recibe sólo la dirección del repositorio y la guía. Quien la escribió no habla: anota.
3. Cada vez que quien ensaya duda, pregunta o escribe algo que la guía no dice, se anota con el número del paso.
4. Al terminar, la sección «Comprobar que funciona» tiene que dar lo esperado sin ayuda; después, apagar y encender, y el tramo sigue.
5. Cada anotación se vuelve un cambio de la guía, en un PR, y el ensayo se repite si el cambio fue grande.

#### 5. Preguntas guía

- ¿Qué necesita leer alguien del organismo para instalar sin vos al lado? Recorré `INSTALACION.md` y señalá, para cada sección, la pregunta de quien instala que responde.
  *Pista:* parte 2, la respuesta del primer bloque, y la tabla de la parte 7.
- Organizá el ensayo de E4 con un compañero: ¿qué tiene que tener y qué no tiene que tener su computadora, qué hacés vos mientras él sigue la guía, y qué hacés con lo que anotaste?
  *Pista:* parte 2, el segundo bloque, y parte 4, «El ensayo entre pares, paso por paso».
- La corrida de esta guía dio todo bien. ¿Por qué todavía no alcanza para decir que la guía sirve en el organismo?
  *Pista:* parte 2, el «qué no es» del segundo bloque, y lo que no prueba la corrida de la parte 4.
- ¿Qué separa la guía de instalación del manual técnico y de la guía de usuario, y quién de los tres perfiles escribe cada una?
  *Pista:* parte 2, el «qué no es» del primer bloque, y la ficha [H-2](#h-2).
- La persona que instala ve `HTTP 500` en las pruebas. ¿Qué dice la guía que haga, y qué texto del registro le dice si la base no estaba lista?
  *Pista:* `INSTALACION.md` §6, y el registro de la API en el paso 3 de [T-N6.5.2](#t-n6-5-2).
- ¿Por qué la guía dice «Sólo se usa para empezar de cero, y antes se hace un respaldo» junto a `down -v`?
  *Pista:* `INSTALACION.md` §5, y [T-N6.5.3](#t-n6-5-3), el segundo bloque.
- ¿Cuándo no aplica? Para quien desarrolla el sistema en su computadora: a esa persona le sirve el `README.md` de la carpeta, con el esquema y las pruebas.
  *Pista:* parte 2, el «qué no es» del primer bloque.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Levantar los contenedores» | `docker compose --env-file ../../../viales.env up -d --wait`, tal cual |
| «Configurar las claves» | Qué archivo, dónde va, qué tres claves, con qué orden se generan y cómo se comprueba sin mostrarlas |
| «Comprobar que funcione» | Qué orden, qué código se espera y qué tiene que decir `ps` |
| Sin sección de errores | «Lo que se ve», «qué significa» y «qué hacer», con el texto real |
| Probada sólo por su autor, en su computadora | Ensayada por otra persona en otra computadora, desde un clon limpio |

**Antipatrones.**
- **El paso implícito.** «Ya tenés Docker», «ya bajaste la imagen»: lo que el autor tiene y el lector no.
- **Las claves en la guía.** Ni siquiera de ejemplo: la guía dice cómo generarlas.
- **Lo no probado contado como probado.** Si una fila no se corrió, la guía lo dice.
- **Una guía que explica.** Quien instala necesita qué escribir y qué ver; el porqué va en el manual técnico.

**Puntos clave.**
- La guía de instalación le habla a quien instala, con órdenes exactas y resultados esperados.
- Trae qué tiene que haber antes, cómo se comprueba, cómo se apaga, enciende y actualiza, qué no hacer y qué hacer si falla.
- Se prueba con un ensayo entre pares en otra computadora, desde un clon limpio.
- Es una parte del manual técnico, no todo el manual.

#### 7. Anexo

**La guía de instalación, comentada.** No hay plantilla aparte en el repositorio: el archivo de EJ-N6.11 es el modelo. Cada sección, con la pregunta que la completa:

| Sección | Pregunta que la completa | En `INSTALACION.md` |
| --- | --- | --- |
| Para quién y qué queda | ¿Quién la lee, y qué tiene funcionando al terminar? | la introducción: tres servicios en un equipo con Linux |
| Lo que tiene que haber antes | ¿Qué programas, versiones, accesos y puertos, y cómo se comprueba cada uno? | §1: Docker Engine y Compose con versión, Git, salida a internet, puertos, usuario |
| Instalar | ¿Qué órdenes, en qué carpeta y en qué orden, y dónde van las claves? | §2: pasos 1 a 5 |
| Comprobar que funciona | ¿Qué orden prueba E4, y qué tiene que verse? | §3: `ps` y `probar.sh`, con lo esperado |
| Apagar, encender, actualizar | ¿Qué pasa con los datos en cada caso? | §4: la tabla |
| Lo que no hay que hacer | ¿Qué orden destruye datos o expone claves? | §5: `down -v`, el archivo de variables, la etiqueta de la base |
| Si algo falla | ¿Qué se ve, qué significa y qué se hace? | §6: la tabla con los mensajes reales |
| Respaldo | ¿Cómo se guarda y se prueba un respaldo antes de empezar de cero? | §5 remite a EJ-N6.12; en el manual técnico, el procedimiento de [T-N6.5.3](#t-n6-5-3) |
| Avisos de terceros | ¿Qué componentes de terceros se instalan, y con qué licencia? | `THIRD-PARTY-NOTICES.md`, al lado ([T-N6.5.1](#t-n6-5-1)) |

**Lista de verificación.**
- [ ] Cada paso trae su orden exacta y la carpeta donde se escribe.
- [ ] Cada requisito previo dice cómo se comprueba.
- [ ] Ninguna clave está escrita en la guía; la guía dice cómo generarlas.
- [ ] La comprobación dice qué se tiene que ver, no sólo qué correr.
- [ ] Apagar, encender y actualizar dicen qué pasa con los datos.
- [ ] `down -v` está en «lo que no hay que hacer», con el respaldo antes.
- [ ] Los mensajes de «Si algo falla» están copiados de corridas; el error que no se provocó se describe, sin inventar su texto.
- [ ] Lo que no se probó dice SIN VERIFICAR.
- [ ] Otra persona la siguió en otra computadora, desde un clon limpio.

**Fuentes.** EJ-N6.11, `Integracion/ID-1-Compromiso-Desde-Cero/` (`INSTALACION.md`, `README.md` y `SALIDA.md`, §7). Consultada el 2026-12-09: [Docker, *docker compose up*](https://docs.docker.com/reference/cli/docker/compose/up/).

<a id="h-2"></a>
### H-2 El manual técnico: entregable de la tarea 9 (ficha de hueco)

Marca PPS: esencial<!-- etapa 6: PC:L345; PA:L392; ART:L1311 --> · Escenarios: E4 · Incremento: I5

Esta ficha cierra el capítulo. No es un tema ni una unidad, y no se estudia como los demás: marca un entregable que la práctica profesional supervisada pide y que estas guías todavía no enseñan a producir. I5 es la etapa del caso que cierra el compromiso con la demostración en otra computadora ([incrementos](#mr-incrementos)<!-- etapa 6 -->).

**Qué falta.** El manual técnico del sistema del caso. El Plan de Trabajo de la PPS lo pide en la tarea 9, «Documentación técnica y de usuario»: «Redactar el manual técnico: arquitectura, instalación con contenedores, configuración, preparación y actualización de la base, respaldo y restauración, y conexión de QGIS, en la medida de lo construido»<!-- etapa 6: FPT:L779-L780 -->, y lo lista entre los entregables, revisados por los dos tutores<!-- etapa 6: PA:L392; FPT:L796-L801 -->. A CONSTRUIR.

**Qué no es.** No es la guía de instalación ([T-N6.5.4](#t-n6-5-4)), que es una de sus partes, ni la guía de usuario por nivel ([H-1](#h-1)<!-- etapa 6 -->), que le habla a quien usa el panel.

**Qué hay que saber antes.**
- [U-N6.5](#u-n6-5), con [T-N6.5.4](#t-n6-5-4): la guía de instalación, que el manual incorpora.
- [T-N6.5.3](#t-n6-5-3): el procedimiento de respaldo y restauración.
- [T-N6.4.2](#t-n6-4-2) y [T-N6.5.1](#t-n6-5-1): la configuración por variables y el archivo de variables.
- [U-N1.7](#u-n1-7)<!-- etapa 6 --> (guía 1, «Escalera, ADR y dependencias»), sobre todo [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->: los registros de decisión de arquitectura (ADR), de donde sale la sección de arquitectura.

**Qué deja cuando se construya.** Un documento para quien instala y mantiene el sistema: la arquitectura en una página, con remisión a los registros de decisión; la instalación, que es la guía de [T-N6.5.4](#t-n6-5-4); la configuración (cada variable del `.env.example` y qué cambia); la preparación y la actualización de la base (los guiones de inicio y las migraciones); el respaldo y la restauración (el procedimiento de EJ-N6.12); y, cuando entre el Bloque 1, la conexión de QGIS. Por criterio de esta guía, su lugar es `Integracion/ID-1-Compromiso-Desde-Cero/`, junto a `INSTALACION.md`; el nombre del archivo lo fija esa integración. En la PPS, la parte de instalación, contenedores y respaldo es del perfil A ([actores](#mr-actores)<!-- etapa 6 -->), y quien sigue después de las horas del compromiso lo actualiza con lo que sume la ampliación<!-- etapa 6: FPT:L793-L794 -->.
