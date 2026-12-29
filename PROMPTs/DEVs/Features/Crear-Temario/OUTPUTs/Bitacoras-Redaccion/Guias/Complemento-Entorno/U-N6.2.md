<a id="u-n6-2"></a>
## U-N6.2 Contenedores, imágenes, volúmenes

Marca PPS: esencial

**Qué es.** El caso de estudio guarda sus tramos en PostgreSQL con PostGIS. Tres practicantes necesitan esa misma base en tres computadoras, y una cuarta la necesita el día de la demostración. Esta unidad enseña a tenerla en el equipo propio sin instalarla, igual que en los equipos de los compañeros: un contenedor creado desde una imagen con versión, y los datos en un volumen que sobrevive al contenedor. Levantar la base junto con la API y el panel con una sola orden no es de esta unidad: está en [U-N6.5](#u-n6-5).

**Para quién.** El practicante que arma la base del caso antes de la guía 1, y en primer lugar el referente de «contenedores y base» del equipo: el que levanta el sistema en otra computadora (escenario E4, demostrar el sistema en una computadora que nunca lo tuvo; [escenarios](#mr-escenarios)<!-- etapa 6 -->) y da de alta el primer tramo (E1). También quien llega desde otra guía: la guía 1 la pide para conectarse a la base ([U-N2.2](#u-n2-2)<!-- etapa 6 -->); la guía 4, para correr sus ejemplos (apertura de [U-N11.4](#u-n11-4)<!-- etapa 6 -->); la guía 6, para montar el servidor Ollama local ([T-N12.3.5](#t-n12-3-5)<!-- etapa 6 -->); la guía 7, sólo para sus ejercicios ([U-N13.5](#u-n13-5)<!-- etapa 6 -->); y el complemento de Mapas, para conectar QGIS ([U-N9.3](#u-n9-3)<!-- etapa 6 -->).

**Qué deja.** Levantar PostGIS en un contenedor con un volumen nombrado, borrar ese contenedor, crear otro con el mismo volumen y mostrar que el tramo sigue ahí. Y mostrar también que, sin el volumen, el tramo no sigue. Se comprueba reproduciendo EJ-N6.6 contra su `SALIDA.md`, y con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS: la «integración contra PostGIS» necesita una base que exista y que persista.

**Qué hay que saber antes.** [U-N6.1](#u-n6-1) (este complemento, «Git y ramas cortas»): repositorio y clon, para bajar los ejemplos. Además, dos cosas que ninguna unidad del temario enseña y que se dan por sabidas: abrir una terminal y correr una orden, e instalar el motor de contenedores siguiendo su documentación oficial. Cuál motor y con qué licencia lo dice [T-N6.2.4](#t-n6-2-4).

**Temas.** [T-N6.2.1 Contenedor frente a VM](#t-n6-2-1) · [T-N6.2.2 Imagen de PostGIS](#t-n6-2-2) · [T-N6.2.3 Volumen y bind mount](#t-n6-2-3) · [T-N6.2.4 El motor](#t-n6-2-4)

<a id="t-n6-2-1"></a>
### T-N6.2.1 Contenedor frente a VM

Marca PPS: esencial · Escenarios: E4, E1 · Ejemplos: EJ-N6.4 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A distinguir un contenedor de una máquina virtual, y a decir qué deja fijo una imagen y qué no.

**Qué se necesita.** Una terminal y un motor de contenedores instalado ([T-N6.2.4](#t-n6-2-4)).

Si cada practicante instala PostgreSQL con PostGIS en su computadora, quedan tres instalaciones que, con el tiempo, difieren en la versión y en la configuración. El contenedor evita instalar: corre un programa ya empaquetado, con sus bibliotecas, como un proceso aislado del resto de la computadora. Esta sección define el contenedor y la imagen y los separa de la máquina virtual. Después muestra, con una salida capturada, dónde está el límite: la imagen fija el sistema y las herramientas, pero no lo que se le pasa desde afuera. El contenedor que sale de aquí se vuelve durable en [T-N6.2.3](#t-n6-2-3).

#### 2. Definición

Tres términos de apoyo:
- el **kernel** es el núcleo del sistema operativo, la parte que reparte la memoria, los procesos y los archivos entre los programas;
- el **anfitrión** (*host*) es la computadora donde corre el motor de contenedores;
- una **VM** (*virtual machine*, máquina virtual) es una computadora simulada por software.

**¿Cómo hago que la base corra igual en mi equipo y en el de un compañero, sin instalarla en ninguno de los dos?**

**Respuesta: con un contenedor, un proceso que corre aislado y arranca desde un paquete ya armado.**

Resuelve que el programa no dependa de lo que tiene instalado cada computadora. La documentación de Docker lo define así: «A container is an ordinary process on your computer, such as a Node.js server, that runs in isolation». Ese proceso ve «its own processes, its own network interfaces, and its own hostname» ([docs.docker.com, *What is a container?*](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/), consultado el 2026-12-09). **Qué no es:** una máquina virtual. Cada VM «boots its own complete operating system, including its own kernel». El contenedor, en cambio, «It's still a process, so every container on a machine shares that machine's kernel», y no hay sistema operativo que arrancar (misma página).

**¿De dónde sale todo lo que ese proceso aislado necesita para arrancar, y por qué es lo mismo en las dos computadoras?**

**Respuesta: de una imagen, un paquete que no cambia una vez construido.**

«An image is a package of everything a container needs to start», e «Images are immutable. Once built, an image never changes»: diez contenedores creados desde la misma imagen «start from exactly the same files» ([docs.docker.com, *What is an image?*](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/), 2026-12-09). **Qué no es:**
- **El contenedor.** La imagen es el molde y no corre. El contenedor es el proceso que se crea desde ella, y se puede borrar sin tocar la imagen.
- **La etiqueta.** La etiqueta es el nombre que se escribe después de los dos puntos: `18-3.7` en `postgis/postgis:18-3.7`. La guía de entorno de Lab-Documentos la define como «Nombre legible que apunta a una imagen», y avisa que «Es mutable: el publicador la mueve»<!-- etapa 6: GEN:L1353 -->. La imagen no cambia, pero la etiqueta puede pasar a apuntar a otra imagen. Qué se hace con eso está en [T-N6.3.4](#t-n6-3-4).

**¿Qué puede seguir distinto entre dos equipos aunque los dos usen la misma imagen?**

**Respuesta: lo que entra desde afuera del contenedor: los archivos que se le montan y la configuración del anfitrión.**

En el laboratorio, una imagen fijada fijó el sistema operativo, glibc (la biblioteca básica de C del sistema), el SDK y git. **No** fijó «los bytes del fuente montado (un `.cs` en cp1252 falla igual)» ni «la configuración global de git del host» (`N5X/README.md:L11`). Montar es hacer visible una carpeta del anfitrión dentro del contenedor ([T-N6.2.3](#t-n6-2-3)). **Qué no es:** «el entorno entero». El contenedor fija lo que trae la imagen. Lo que llega del repositorio llega tal como está en el disco, y eso se fija en [U-N6.3](#u-n6-3).

```mermaid
flowchart LR
  I["imagen postgis/postgis:18-3.7<br/>(no cambia)"] -->|crea| A["contenedor A<br/>(proceso aislado)"]
  I -->|crea| B["contenedor B<br/>(proceso aislado)"]
  A --> K["kernel del anfitrión<br/>(uno, compartido)"]
  B --> K
  V["máquina virtual"] --> SO["sistema operativo completo,<br/>con su propio kernel"]
```

El artefacto de esta sección es un contenedor que corre la base. Y abre dos preguntas: de qué imagen sale un PostgreSQL con PostGIS ([T-N6.2.2](#t-n6-2-2)), y qué pasa con sus datos cuando el contenedor se borra ([T-N6.2.3](#t-n6-2-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La base donde se registra el tramo corre en un contenedor. La API de la guía 1 se conecta a ella como a cualquier PostgreSQL | C3: en el compromiso, la base se usa sin datos espaciales; en el Bloque 1 del Plan, el de la geometría y el mapa, se suma la geometría, con la misma imagen |
| E2 | Igual que en E1: el bacheo se guarda en la misma base | Ninguno |
| E4 | Es la mitad de la demostración en otra computadora: la base no se instala, se baja la imagen | En cualquier alcance es igual. Si la estación usa Windows, el motor lo trata [T-N6.2.4](#t-n6-2-4) |
| E3, E5, E6 | No aplica. Conectar QGIS a esta base es del complemento de Mapas ([U-N9.3](#u-n9-3)<!-- etapa 6 -->), que remite aquí para levantarla. La captura sin conexión y la revisión en oficina no tocan el entorno | — |
| E7 | No aplica: del problema a las tareas no se corre nada | — |

En C1 no hay diferencia: con el desarrollo tradicional (línea B) o con SDD (línea C), la base es la misma.

#### 4. Ejemplos concretos

**EJ-N6.4 (E).** Demuestra qué fija una imagen y qué no. Usa la imagen del SDK de .NET 8 (el *SDK*, *software development kit*, es el paquete que compila y corre programas .NET), fijada por digest ([T-N6.2.2](#t-n6-2-2)), que trae siempre el mismo sistema, glibc, SDK y git. Aun así, un `.cs` guardado en otra codificación falla igual adentro, y la configuración de git del anfitrión no entra. La **codificación** es la tabla que traduce cada letra a bytes en el disco: con UTF-8, la usual hoy, la «ñ» se guarda con otros bytes que con cp1252, la de Windows en español.

Precondiciones: un anfitrión Linux con Docker, `git`, `iconv` (convierte un archivo de una codificación a otra) y `file` (dice qué codificación cree que tiene un archivo) (`N5X/README.md:L5`), y el repositorio Lab-Documentos clonado. El lector no escribe nada a mano: el guion y el fuente vienen en la carpeta. Se corre desde `N5X/`:

```bash
./e1-que-fija-el-contenedor/experimento.sh
```

Resultado esperado, la salida capturada el 2026-10-07 (`N5X/README.md:L3`):

```text
## 1. Capas que trae la imagen (fijadas por el digest)
PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
ldd (Debian GLIBC 2.36-9+deb12u14) 2.36
SDK 8.0.425
git version 2.39.5

## 2. Capa que NO fija: los bytes del código montado
$W/Program.cs: ISO-8859 text
/w/Program.cs(3,7): error CS1056: Unexpected character '�' [/w/Senal.csproj]
/w/Program.cs(4,28): error CS1056: Unexpected character '�' [/w/Senal.csproj]
/w/Program.cs(4,29): error CS1003: Syntax error, ',' expected [/w/Senal.csproj]

## 3. Capa que NO fija: la configuración de git del host
host       -> core.autocrlf = true  (origen: $W/host.gitconfig)
contenedor -> core.autocrlf = (no definido)

## 4. Mismo contenedor, mismos bytes corregidos en el repo (UTF-8)
$W/Program.cs: Unicode text, UTF-8 text
Build succeeded.
Señal recibida: ñandú, acción, pingüino
```

Cómo se lee, bloque por bloque:
1. Lo que trae la imagen.
2. El mismo `Program.cs`, guardado en cp1252 (`N5X/README.md:L11`), no compila adentro: `CS1056` es «carácter inesperado». En la salida, `file` lo informa como «ISO-8859»: el archivo es cp1252, y `file` le da el nombre de otra codificación de la misma familia.
3. El anfitrión tiene `core.autocrlf = true` y el contenedor no lo ve.
4. Con el archivo en UTF-8, el mismo contenedor compila.

La imagen es la del SDK 8, la que usó el laboratorio. El ejemplo muestra el mecanismo, no fija el SDK de las guías: ése lo fija [T-N6.3.2](#t-n6-3-2).

Dónde: `N5X/e1-que-fija-el-contenedor/` (`experimento.sh` y `fuente/`) y `N5X/salidas/E5-1-que-fija-el-contenedor.txt`, en el repositorio público Lab-Documentos, revisión `19fa5b9`. Las salidas cambiaron por última vez en el commit `68902e4`.

#### 5. Preguntas guía

- Te dicen «usá Docker y queda todo igual»: ¿qué dos cosas pueden seguir distintas entre tu equipo y el de tu compañero, aunque los dos usen la misma imagen?
  *Pista:* parte 2, el tercer bloque; parte 4, los bloques 2 y 3 de la salida de EJ-N6.4.
- ¿Qué nombre exacto de imagen les pasás a tus compañeros para que bajen la misma base? (sigue en [T-N6.2.2](#t-n6-2-2))
  *Pista:* parte 2, el segundo bloque; el nombre con su etiqueta, en la parte 2 de T-N6.2.2.
- Un compañero dice que el contenedor es «una máquina virtual liviana»: ¿qué pregunta le hacés sobre el kernel para mostrarle la diferencia?
  *Pista:* parte 2, el primer bloque y su diagrama del kernel.
- ¿Cuándo no aplica? Cuando lo que hay que correr necesita un kernel distinto del que tiene el anfitrión: el contenedor comparte el del anfitrión, y ahí hace falta una VM (criterio de esta guía, que se deduce de la cita de la parte 2).
  *Pista:* parte 2, el primer bloque, la cita de Docker y el diagrama del kernel.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Instalé PostgreSQL 18 en mi máquina; instálenlo igual» | «La base es `postgis/postgis:18-3.7`; cada uno baja esa imagen» |
| «El contenedor es una VM liviana» | «Es un proceso aislado que comparte el kernel del anfitrión» |
| «Con la misma imagen, todo es igual» | «La imagen fija el sistema y las herramientas; lo que se monta y la configuración del anfitrión, no» |

**Antipatrones.** Instalar la base a mano en cada equipo. Entrar a un contenedor a instalar algo y contar con que quede: «When a container is destroyed, the writable layer is destroyed with it» ([docs.docker.com, *Volumes*](https://docs.docker.com/engine/storage/volumes/), 2026-12-09). Culpar al contenedor por un archivo con otra codificación.

**Puntos clave.**
- El contenedor es un proceso aislado que comparte el kernel del anfitrión; la VM trae su propio sistema operativo.
- La imagen no cambia; la etiqueta que la nombra sí puede moverse.
- La imagen no fija los archivos que se le montan ni la configuración del anfitrión.

#### 7. Anexo

Ficha de «qué fija la imagen», para completar antes de decir que dos equipos tienen el mismo entorno:

| Capa | ¿La fija la imagen? | Pregunta que la completa | Cómo se comprueba (las órdenes de EJ-N6.4) |
| --- | --- | --- | --- |
| Sistema operativo y glibc | Sí | ¿Qué distribución y qué glibc trae? | `grep PRETTY_NAME /etc/os-release`; `ldd --version` |
| Herramientas (SDK, git, `psql`) | Sí | ¿Qué versión corre adentro? | `dotnet --version`; `git --version` |
| Archivos montados | No | ¿Con qué codificación y fin de línea están en el disco? | `file <archivo>` en el anfitrión |
| Configuración del anfitrión | No | ¿Qué lee el contenedor de mi configuración? | `git config --global --get core.autocrlf`, adentro y afuera |

**Lista de verificación.**
- [ ] Puedo decir con qué imagen, y con qué etiqueta, corre cada contenedor.
- [ ] Sé qué capas fija esa imagen y cuáles llegan desde el anfitrión.
- [ ] No instalé nada a mano dentro de un contenedor del que dependa el equipo.

**Fuentes.**
- docs.docker.com: [*What is a container?*](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/), [*What is an image?*](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/) y [*Volumes*](https://docs.docker.com/engine/storage/volumes/), consultadas el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`) y `Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/` (`N5X/`), con `e1-que-fija-el-contenedor/` y su salida en `salidas/`.

<a id="t-n6-2-2"></a>
### T-N6.2.2 Imagen de PostGIS

Marca PPS: esencial · Escenarios: E4, E1 · Ejemplos: EJ-N6.6 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir la imagen que trae PostgreSQL con PostGIS, a nombrarla con una etiqueta con versión y a comprobar qué versiones trae en realidad.

**Qué se necesita.** Contenedor e imagen ([T-N6.2.1](#t-n6-2-1)), y saber qué es una tabla y una consulta `SELECT` (se da por sabido: SQL se trabaja en la guía 1, [U-N2.2](#u-n2-2)<!-- etapa 6 -->).

El Plan de Trabajo de la PPS fija PostgreSQL con PostGIS como base del proyecto. PostGIS es una extensión de PostgreSQL que agrega tipos y funciones geográficas, como la columna `geometry` y la función `ST_Length`, que mide una línea. No hace falta instalarla a mano: hay una imagen que la trae. Esta sección dice cuál es, qué etiqueta usan las guías y por qué, y cómo se comprueba la versión con dos consultas en vez de creerle al nombre. El nombre de imagen que sale de aquí es el que usan [T-N6.2.3](#t-n6-2-3), [U-N6.5](#u-n6-5) y la guía 1.

#### 2. Definición

**¿De dónde saco un PostgreSQL que ya traiga la extensión geográfica, sin instalarla a mano?**

**Respuesta: de la imagen `postgis/postgis`, que parte de la oficial de PostgreSQL y le suma PostGIS.**

La página de la imagen lo dice así: «This image is based on the official `postgres` image». Además, asegura que «the default database created by the parent `postgres` image will have the following extensions installed», y entre ellas está `postgis` ([hub.docker.com/r/postgis/postgis](https://hub.docker.com/r/postgis/postgis), 2026-12-09). En EJ-N6.6 se vio: en una base recién creada, `CREATE EXTENSION IF NOT EXISTS postgis` respondió `extension "postgis" already exists, skipping`. **Qué no es:** la imagen oficial `postgres` a secas. Ésa es la base de la que parte, y PostGIS es lo que le suma (misma página).

**¿Cómo la nombro para que los tres bajemos la misma versión de PostgreSQL y de PostGIS?**

**Respuesta: con una etiqueta con versión: `postgis/postgis:18-3.7`, es decir, PostgreSQL 18 y PostGIS 3.7.**

Lo que trae esa etiqueta no se supone, se mide. En EJ-N6.6, `SELECT version()` dio PostgreSQL 18.7 y `SELECT postgis_lib_version()` dio 3.7.0. **Qué no es:**
- **Una etiqueta sin versión, como `latest`.** La regla de las guías es versión fija, con su fuente y su fecha ([temario](../../00-Temario/)<!-- etapa 6: 00-Temario, desde ART 2.1.3 -->, §3.1, «Versiones»).
- **El digest.** El digest es la huella `sha256:` del manifiesto de la imagen, la descripción de su contenido: «el mismo digest es siempre el mismo manifiesto»<!-- etapa 6: GEN:L1354 -->. EJ-N6.6 corrió con `18-3.7` apuntando a `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, una imagen creada el 2026-12-07. Si la etiqueta se mueve, el digest cambia. Qué hacer con eso es de [T-N6.3.4](#t-n6-3-4), un tema opcional.

¿Por qué la 18 y no la 19? Docker Hub también publica `19-3.7` ([lista de etiquetas de `postgis/postgis`](https://hub.docker.com/r/postgis/postgis/tags): actualizada el 2026-12-07, consultada el 2026-12-09). Pero la guía 1 usa el proveedor de .NET para PostgreSQL `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3 (`Directory.Packages.props:L21` del repositorio de guías), y que ese proveedor soporte PostgreSQL 19 está SIN VERIFICAR. Por eso las guías fijan la 18 (criterio de esta guía).

**¿Dónde guarda esta imagen los datos de la base?**

**Respuesta: dentro de la carpeta `/var/lib/postgresql`, que la imagen declara como volumen.**

En EJ-N6.6, `docker image inspect` mostró que la imagen declara un volumen en `/var/lib/postgresql` y que guarda los datos en `PGDATA=/var/lib/postgresql/18/docker`. `PGDATA` es la variable que le dice a PostgreSQL en qué carpeta están sus datos. **Qué no es:** `/var/lib/postgresql/data`, la carpeta de las versiones anteriores. La página de la imagen oficial lo dice: «The defined `VOLUME` was changed in 18 and above to `/var/lib/postgresql`. Mounts and volumes should be targeted at the updated location», y «(for PostgreSQL 17 and below) Mount the data volume at `/var/lib/postgresql/data`» ([hub.docker.com/_/postgres](https://hub.docker.com/_/postgres), 2026-12-09). La de `postgis/postgis` repite el aviso: «Please adjust your volume mounts for 18+ images» ([hub.docker.com/r/postgis/postgis](https://hub.docker.com/r/postgis/postgis), 2026-12-09). Con la 18, montar el volumen en `…/data` se probó en EJ-N6.6 (`SALIDA.md`, §7.2): la imagen no arranca y sale con 1. Su aviso dice «there appears to be PostgreSQL data in: /var/lib/postgresql/data (unused mount/volume)», y lo da aunque el volumen esté vacío. La carpeta `/var/lib/postgresql` es la que [T-N6.2.3](#t-n6-2-3) conecta a un volumen.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La base del alta del tramo, con la misma versión en todos los equipos | C3: en el compromiso no se usan datos espaciales, pero la imagen ya trae PostGIS; en el Bloque 1 del Plan, el de la geometría y el mapa, se usa la geometría sin cambiar de imagen |
| E2 | La misma base para el bacheo | Ninguno |
| E4 | La otra computadora baja la imagen por su nombre con versión; nadie instala PostgreSQL | En cualquier alcance es igual |
| E3, E5, E6 | No aplica: QGIS contra esta base es del complemento de Mapas ([U-N9.3](#u-n9-3)<!-- etapa 6 -->); E5 y E6 no tocan la base del entorno | — |
| E7 | No aplica: no se elige ninguna imagen | — |

En C1 no hay diferencia entre las líneas B y C.

#### 4. Ejemplos concretos

**EJ-N6.6 (AC, corrido).** Demuestra dos cosas: que la imagen `postgis/postgis:18-3.7` trae PostgreSQL 18.7 con PostGIS 3.7.0 ya instalado, y que un volumen nombrado conserva la base entre dos contenedores. Esta sección usa la parte de la imagen, y [T-N6.2.3](#t-n6-2-3) la del volumen.

Precondiciones: Docker Engine (se corrió con la 29.10.1), acceso a Docker Hub y el repositorio de guías clonado. Se corre así:

```bash
bash Ejemplos/Complementos/Entorno/EJ-N6.6/correr.sh
```

Además de `README.md` y `SALIDA.md`, la carpeta tiene cuatro archivos:
- `correr.sh`: las órdenes que se dan en el anfitrión;
- `paso.sh`: lo que corre dentro de cada contenedor. Arranca PostgreSQL con el arranque de la propia imagen, espera a que acepte conexiones, corre un archivo SQL y lo apaga;
- `crear.sql` y `leer.sql`: el SQL de cada paso.

El lector no los escribe: los corre y los lee.

El guion usa cuatro contenedores, A a D. Cada uno hace su parte y termina, porque se crea con `docker run --rm`, y `--rm` le pide a Docker que lo borre al terminar. `correr.sh` arma la orden en dos partes: una función que antepone `docker run --rm` (L17) y la llamada del contenedor A (L32-L36). Juntas equivalen a esto:

```bash
IMAGEN=postgis/postgis:18-3.7          # etiqueta fija, nunca latest
VOL=guias-ej-n6-6                       # el volumen nombrado del ejemplo
# ...
docker run --rm --name guias-ej-n6-6-a --network none \
  -v "$VOL":/var/lib/postgresql -v "$DIR":/ej:ro \
  -e POSTGRES_PASSWORD -e POSTGRES_DB=viales \
  "$IMAGEN" bash /ej/paso.sh crear
```

Qué hace cada parte:
- `--network none` deja al contenedor sin red;
- `-v` monta algo dentro del contenedor (se explica en [T-N6.2.3](#t-n6-2-3));
- `-e POSTGRES_DB=viales` le pide a la imagen que cree una base con ese nombre;
- `-e POSTGRES_PASSWORD`, sin valor, toma la contraseña del entorno de la terminal. `correr.sh` la genera al azar en cada corrida y la exporta antes (L23), así que no queda escrita en ningún archivo. Sin esa línea, la variable no llegaría al contenedor (lo explica el anexo de [T-N6.2.3](#t-n6-2-3)). Dónde va una contraseña de verdad se ve en [T-N6.1.3](#t-n6-1-3).

El SQL del paso «crear», completo:

```sql
-- EJ-N6.6 · paso «crear»: la extensión, la tabla y un tramo sintético.
-- Los datos son ILUSTRATIVO: el código y la línea no son de ninguna ruta real.
\echo '-- versiones'
SELECT version();
CREATE EXTENSION IF NOT EXISTS postgis;
SELECT postgis_lib_version() AS postgis;

\echo '-- la tabla y el tramo sintético'
CREATE TABLE tramo (
  id         integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  codigo     text NOT NULL UNIQUE,
  superficie text NOT NULL,
  geom       geometry(LineString, 4326) NOT NULL
);

INSERT INTO tramo (codigo, superficie, geom)
VALUES ('RN99990040', 'Pavimentada',
        ST_GeomFromText('LINESTRING(-58.4000 -34.6000, -58.3500 -34.6200)', 4326));

SELECT id, codigo, superficie, ST_AsText(geom) AS geom,
       round(ST_Length(geom::geography)) AS metros
FROM tramo;
```

La tabla `tramo` es la mínima para el ejemplo, no el esquema del caso: ése lo arma la guía 1. El tramo lleva un código y una superficie del caso, `RN99990040` y `Pavimentada`; el tramo y su línea son ILUSTRATIVO, inventados. `4326` es el sistema de referencia de coordenadas (SRC) de latitud y longitud; el SRC es de [T-N9.2.3](#t-n9-2-3)<!-- etapa 6 -->.

Resultado del contenedor A, en extracto (la salida completa está en `SALIDA.md`, §8):

```text
PGDATA=/var/lib/postgresql/18/docker
datos previos en PGDATA: no (carpeta vacía: la imagen va a crear la base)
127.0.0.1:5432 - accepting connections
usuario del proceso postgres: postgres (uid 999)
-- versiones
 PostgreSQL 18.7 (Debian 18.7-1.pgdg13+5) on x86_64-pc-linux-gnu, compiled by gcc (Debian 14.2.0-19) 14.2.0, 64-bit
(1 row)

CREATE EXTENSION
psql:/ej/crear.sql:5: NOTICE:  extension "postgis" already exists, skipping
 postgis 
---------
 3.7.0
(1 row)
```

Y lo que la imagen dice de sí misma, en la etapa 7 del guion (extracto):

```text
RepoDigests: ["postgis/postgis@sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269"]
Creada: 2026-12-07T16:54:38.97088657Z
Volúmenes que declara: {"/var/lib/postgresql":{}}
PG_MAJOR=18
PGDATA=/var/lib/postgresql/18/docker
POSTGIS_VERSION=3.7.0+dfsg-2.pgdg13+1
```

La versión no se toma del nombre de la etiqueta: se lee de `version()` y de `postgis_lib_version()`. La primera vez que se corre en un equipo, el guion también baja la imagen, y Docker imprime la línea `Digest: sha256:…` con la que la bajó.

Dónde: `Ejemplos/Complementos/Entorno/EJ-N6.6/` del repositorio de guías (`correr.sh`, `paso.sh`, `crear.sql`, `leer.sql` y `SALIDA.md`). Se corrió el 2026-12-09 sobre la revisión `79d501f`, y está en la revisión `329bfb0` del repositorio de guías. Se corrió otra vez el 2026-12-10, con el tramo del caso (`SALIDA.md`, §8).

#### 5. Preguntas guía

- ¿Qué etiqueta escribís, y con qué dos consultas comprobás qué PostgreSQL y qué PostGIS trae?
  *Pista:* parte 2, el segundo bloque; parte 4, `version()` y `postgis_lib_version()` del contenedor A.
- Te pasan una configuración con `postgis/postgis:latest`: ¿qué le pedís que cambie, y por qué?
  *Pista:* parte 2, el «qué no es» del segundo bloque, y la primera fila de la parte 6.
- ¿Por qué las guías usan la 18 y no la 19, si las dos están publicadas?
  *Pista:* parte 2, el párrafo «¿Por qué la 18 y no la 19?».
- ¿Cuándo no aplica? Cuando la base ya existe y la administra otro, como el servidor del organismo. Ahí no se elige la imagen: se usa la versión que hay y se comprueba con las mismas dos consultas.
  *Pista:* parte 2, el segundo bloque, y la segunda fila de la parte 6.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `image: postgis/postgis:latest` | `postgis/postgis:18-3.7` |
| «Es la 18, lo dice la etiqueta» | «`SELECT version()` da 18.7 y `postgis_lib_version()` da 3.7.0» |
| Instalar PostGIS con el gestor de paquetes dentro del contenedor | Usar la imagen que ya lo trae |

**Antipatrones.** Usar `latest`. Elegir la versión mayor más nueva sin comprobar que la soporta el proveedor de .NET de la guía 1. Copiar la versión de memoria en vez de leerla de una corrida.

**Puntos clave.**
- `postgis/postgis` es la imagen oficial de `postgres` más PostGIS, ya instalado en la base por defecto.
- Las guías fijan `18-3.7` (criterio de esta guía): PostgreSQL 18.7 y PostGIS 3.7.0, medidos.
- La etiqueta nombra; la versión real se lee con dos consultas.

#### 7. Anexo

Plantilla comentada del nombre de imagen, tal como va en un guion o en un `compose.yaml` ([U-N6.5](#u-n6-5)):

```bash
# ¿Qué PostgreSQL (18) y qué PostGIS (3.7)? Nunca latest.
IMAGEN=postgis/postgis:18-3.7
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `postgis/postgis` | ¿Qué imagen trae PostgreSQL con PostGIS ya instalado? |
| `18` | ¿Qué versión mayor de PostgreSQL soporta el proveedor de .NET de la guía 1? |
| `3.7` | ¿Qué versión de PostGIS se usa, y la misma en todos los equipos? |
| El digest (opcional) | ¿Hace falta que el contenido no se mueva? Ver [T-N6.3.4](#t-n6-3-4) |

**Lista de verificación.**
- [ ] La etiqueta tiene versión de PostgreSQL y de PostGIS; no es `latest`.
- [ ] `SELECT version()` y `SELECT postgis_lib_version()` dan lo que dice la etiqueta.
- [ ] El digest con que se corrió quedó registrado en la salida.

**Fuentes.**
- Docker Hub: [`_/postgres`](https://hub.docker.com/_/postgres), [`postgis/postgis`](https://hub.docker.com/r/postgis/postgis) y su [lista de etiquetas](https://hub.docker.com/r/postgis/postgis/tags), consultadas el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`).
- Repositorio de guías: `Directory.Packages.props` y `Ejemplos/Complementos/Entorno/EJ-N6.6/` (`SALIDA.md`).

<a id="t-n6-2-3"></a>
### T-N6.2.3 Volumen y bind mount

Marca PPS: esencial · Escenarios: E4, E1 · Ejemplos: EJ-N6.6 (ver [T-N6.2.2](#t-n6-2-2)); EJ-N6.5 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A guardar la base en un volumen nombrado, que sobrevive cuando el contenedor se borra; a montar una carpeta del anfitrión con un bind mount; y a evitar que lo que escribe el contenedor quede de otro usuario.

**Qué se necesita.** La imagen de PostGIS y su carpeta de datos ([T-N6.2.2](#t-n6-2-2)).

Un contenedor se borra seguido: para cambiar de versión, para empezar de nuevo o porque se lo creó con `--rm`. Si la base vive dentro del contenedor, se va con él. Esta sección separa los datos del contenedor con un volumen nombrado, lo comprueba con una salida capturada y provoca la falla: sin el volumen, el tramo desaparece. Después muestra el otro tipo de montaje, el bind mount, que sirve para el código, y el problema que trae en Linux. El volumen que sale de aquí es el que declara el `compose.yaml` de [U-N6.5](#u-n6-5).

#### 2. Definición

**¿Qué pasa con los datos cuando borro el contenedor y creo otro?**

**Respuesta: siguen, si están en un volumen nombrado: un almacenamiento que maneja el motor y que vive aparte del contenedor.**

«A volume's contents exist outside the lifecycle of a given container», y con un volumen «the data is persisted even if the container using it is removed» ([docs.docker.com, *Volumes*](https://docs.docker.com/engine/storage/volumes/), 2026-12-09). «Nombrado» quiere decir que tiene un nombre elegido, `guias-ej-n6-6` en EJ-N6.6, para volver a conectarlo a otro contenedor. **Qué no es:**
- **La capa escribible del contenedor,** donde va lo que el contenedor escribe fuera de un volumen: «When a container is destroyed, the writable layer is destroyed with it» (misma página).
- **Un volumen anónimo, sin nombre.** Con esta imagen hay que saberlo. La imagen declara un volumen en `/var/lib/postgresql` ([T-N6.2.2](#t-n6-2-2)), y declararlo «creates a mount point with the specified name and marks it as holding externally mounted volumes» ([docs.docker.com, *Dockerfile reference*, `VOLUME`](https://docs.docker.com/reference/dockerfile/#volume), 2026-12-09). Por eso, sin `-v`, el motor le da al contenedor un volumen anónimo. Ese volumen no se va con el contenedor: «Just like named volumes, anonymous volumes persist even if you remove the container that uses them», salvo que se lo cree con `--rm`: «To automatically remove anonymous volumes, use the `--rm` option» (*Volumes*). Sin `--rm`, entonces, los datos quedan en un volumen huérfano: no tiene un nombre elegido con el que conectarlo al contenedor nuevo (se deduce de las citas; sin `--rm` no se midió). En EJ-N6.6, que usa `--rm`, lo medido es que el tramo no pasa del contenedor C al D.

**¿Cómo veo desde mi computadora, y edito con mi editor, los archivos que usa el contenedor?**

**Respuesta: con un bind mount, que monta una carpeta del anfitrión dentro del contenedor.**

Es el «Montaje de una carpeta del host en el contenedor; ambos ven y escriben los mismos archivos»<!-- etapa 6: GEN:L1355 -->. En EJ-N6.6, `-v "$DIR":/ej:ro` monta la carpeta del ejemplo en `/ej`, sólo para lectura (`:ro`, *read only*): así el contenedor lee el SQL sin poder cambiarlo. **Qué no es:** un volumen. Los bind mounts «are dependent on the directory structure and OS of the host machine», mientras que el volumen «is completely managed by Docker» (docs.docker.com, *Volumes*, 2026-12-09). Por eso la base va en un volumen y el código en un bind mount (criterio de esta guía).

**¿De quién queda, en mi computadora, lo que el contenedor escribe en una carpeta montada?**

**Respuesta: del usuario con que corre el contenedor. Si corre como root, queda de root; con `--user` queda tuyo.**

En un anfitrión Linux, lo que el contenedor escribe como root en el bind mount queda de root, y el usuario no lo puede borrar. Con `--user` queda del usuario (`N5X/README.md:L14`, EJ-N6.5). `root` es el administrador del sistema. `--user "$(id -u):$(id -g)"` corre el contenedor con tu número de usuario y de grupo. **Qué no es:** algo que se arregle con los permisos del repositorio: el dueño de esos archivos es otro usuario. Quedan de root porque, como dice el guion del ejemplo, «En Linux el bind mount conserva UID/GID numéricos» (`N5X/e4-uid-en-bind-mount/experimento.sh:L3`); el UID y el GID son los números de usuario y de grupo. En EJ-N6.6 no aparece, por dos motivos: la carpeta se monta con `:ro`, y la imagen de PostGIS ya corre la base como `postgres` (uid 999), como muestra su salida.

```mermaid
flowchart LR
  subgraph H["anfitrión"]
    D["carpeta del ejemplo"]
    V[("volumen guias-ej-n6-6<br/>(lo maneja el motor)")]
  end
  subgraph A["contenedor A, después B"]
    E["/ej (sólo lectura)"]
    P["/var/lib/postgresql"]
  end
  D -->|bind mount :ro| E
  V -->|volumen nombrado| P
```

El artefacto es una base cuyos datos no dependen del contenedor. Y abre la pregunta siguiente: cómo se declara todo esto en un archivo para que otra persona lo levante con una orden ([U-N6.5](#u-n6-5)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Los tramos dados de alta siguen ahí al día siguiente, aunque el contenedor se haya recreado | C3: igual con o sin geometría (Bloque 1 del Plan) |
| E2 | Los bacheos van al mismo volumen | Ninguno |
| E4 | La demostración en otra computadora arranca con un volumen vacío: el sistema «desde cero» no trae datos copiados, los crea | C3: en el compromiso, la base vacía la llenan la estructura y los datos iniciales de la guía 1 |
| E3, E5, E6 | No aplica: QGIS lee la base por la red, sin montajes ([U-N9.3](#u-n9-3)<!-- etapa 6 -->); E5 y E6 no tocan el entorno | — |
| E7 | No aplica: no hay datos que conservar | — |

En C1 no hay diferencia entre las líneas B y C.

#### 4. Ejemplos concretos

**EJ-N6.6 (ver [T-N6.2.2](#t-n6-2-2)): la parte del volumen.** Demuestra que la base sobrevive a borrar y recrear el contenedor si está en un volumen nombrado, y que sin él no sobrevive. El guion:
1. crea el volumen;
2. el contenedor A guarda el tramo y termina (`--rm` lo borra);
3. el contenedor B, nuevo, se conecta al mismo volumen y busca el tramo;
4. después, C y D repiten lo mismo sin el volumen. Es la falla provocada.

El SQL del paso «leer», completo:

```sql
-- EJ-N6.6 · paso «leer»: en un contenedor nuevo, ¿sigue el tramo?
SELECT extname, extversion FROM pg_extension WHERE extname = 'postgis';

SELECT id, codigo, superficie, ST_AsText(geom) AS geom,
       round(ST_Length(geom::geography)) AS metros
FROM tramo;
```

El contenedor B se crea igual que A, pero sin contraseña ni nombre de base, porque la base ya está en el volumen. Equivale a lo que corre `correr.sh` (L17 y L42-L45):

```bash
docker run --rm --name guias-ej-n6-6-b --network none \
  -v "$VOL":/var/lib/postgresql -v "$DIR":/ej:ro \
  "$IMAGEN" bash /ej/paso.sh leer
```

Resultado de las etapas 3 y 4, en extracto (`SALIDA.md`, §8):

```text
### 3 · el contenedor A ya no existe; el volumen sí
contenedores guias-ej-n6-6-*: 0
DRIVER    VOLUME NAME
local     guias-ej-n6-6

### 4 · contenedor B, nuevo, con el mismo volumen (sin contraseña ni base: ya existen)
PGDATA=/var/lib/postgresql/18/docker
datos previos en PGDATA: sí (PG_VERSION 18)
 id |   codigo   | superficie  |                 geom                  | metros 
----+------------+-------------+---------------------------------------+--------
  1 | RN99990040 | Pavimentada | LINESTRING(-58.4 -34.6,-58.35 -34.62) |   5094
(1 row)

rc de psql: 0
```

**La falla provocada.** C y D se crean sin `-v guias-ej-n6-6:/var/lib/postgresql`. C guarda el tramo y termina. D arranca con la carpeta de datos vacía, la imagen crea una base nueva y la consulta falla (extracto de la etapa 6):

```text
datos previos en PGDATA: no (carpeta vacía: la imagen va a crear la base)
psql:/ej/leer.sql:6: ERROR:  relation "tramo" does not exist
LINE 3: FROM tramo;
             ^
rc de psql: 3
```

`relation "tramo" does not exist` quiere decir que la tabla no existe en esa base. `rc` es el código de salida, el número que devuelve cada orden al terminar: 0 dice que terminó bien. El de `psql` fue 3. El contenedor D, en cambio, salió con 0, porque `paso.sh` informa el error y apaga la base en orden: la falla está en la consulta, no en el contenedor. Hay que leer el mensaje, no sólo el código del contenedor. Al final, el guion borra el volumen con `docker volume rm guias-ej-n6-6`. Esa orden sí borra los datos.

Lo que no muestra: las órdenes para una base que queda corriendo. Están en la parte 7, con su corrida.

Dónde: `Ejemplos/Complementos/Entorno/EJ-N6.6/SALIDA.md` del repositorio de guías, §2 y §3 (corrido el 2026-12-09; revisión `329bfb0`), y §8, la corrida con el tramo del caso (2026-12-10).

**EJ-N6.5 (E).** Demuestra de quién queda lo que el contenedor escribe en un bind mount. Precondiciones: un anfitrión Linux nativo con Docker. En Docker Desktop sobre Windows o macOS no se probó (`N5X/README.md:L55`). El guion monta una carpeta temporal y escribe en ella dos veces: primero como root, que es lo que hace la imagen si no se le dice otra cosa, y después con `--user`. Se corre desde `N5X/`:

```bash
./e4-uid-en-bind-mount/experimento.sh
```

Resultado esperado, la salida capturada:

```text
host: usuario dev uid=1000
## 1. Contenedor como root (default de la imagen) escribe obj/ en el repo montado
0
root(0) $W/obj
root(0) $W/obj/artefacto
rm: no se puede borrar '$W/obj/artefacto': Permiso denegado
## 2. Mismo contenedor con --user = UID/GID del host
1000
dev(1000) $W/obj2
dev(1000) $W/obj2/artefacto
limpieza OK
```

El `0` y el `1000` son el número de usuario dentro del contenedor. Lo que escribió root, el usuario no lo puede borrar desde su computadora. Lo que se escribió con `--user`, sí. Para limpiar lo de root, el guion vuelve a usar un contenedor que corre como root.

Dónde: `N5X/e4-uid-en-bind-mount/experimento.sh` y `N5X/salidas/E5-4-uid-en-bind-mount.txt`, en el repositorio público Lab-Documentos, revisión `19fa5b9`.

#### 5. Preguntas guía

- ¿Qué orden borra los datos de la base de verdad, y cuál borra sólo el contenedor?
  *Pista:* parte 2, el primer bloque; parte 6, la última fila y el primer punto clave.
- Un compañero dice «recreé el contenedor y perdí los datos»: ¿qué buscás primero en su orden `docker run`? (si hay `-v` y adónde apunta)
  *Pista:* parte 4, la falla provocada (C y D sin `-v`), y la primera fila de la parte 6.
- ¿Por qué montás el código con un bind mount y la base con un volumen nombrado?
  *Pista:* parte 2, el primer y el segundo bloque.
- Después de compilar en un contenedor no podés borrar la carpeta `obj/`: ¿qué faltó en la orden?
  *Pista:* parte 2, el tercer bloque, y la salida de EJ-N6.5 en la parte 4.
- ¿Cuándo no aplica? Cuando se quiere, a propósito, una base vacía: la prueba en un contenedor limpio de la guía 1 ([U-N2.6](#u-n2-6)<!-- etapa 6 -->) arranca sin el volumen de trabajo.
  *Pista:* parte 3, la fila E4, y la falla provocada de la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La base sin `-v`: «total, el contenedor no lo borro» | `-v viales-datos:/var/lib/postgresql`: la base no depende del contenedor |
| «El contenedor salió con 0, así que el tramo está» | «`psql` dio `relation "tramo" does not exist`: el contenedor salió bien, la consulta no» |
| Compilar como root sobre la carpeta del repositorio | `--user "$(id -u):$(id -g)"` |
| `docker volume rm` «para limpiar», sin saber qué tenía | Antes de borrar un volumen, saber que con él se van los datos |

**Antipatrones.** Montar el volumen en una carpeta que la imagen no usa para sus datos: con la 18, la imagen oficial pide montar en `/var/lib/postgresql` y deja `/var/lib/postgresql/data` para la 17 y anteriores ([T-N6.2.2](#t-n6-2-2)); montado ahí, la imagen no arranca (EJ-N6.6, `SALIDA.md`, §7.2). Usar un bind mount para la carpeta de datos de la base sin necesidad. Confiar en el código de salida del contenedor sin leer el de la consulta.

**Puntos clave.**
- El volumen nombrado vive aparte del contenedor: se borra sólo con `docker volume rm`.
- Sin volumen nombrado, un contenedor nuevo no ve los datos: quedaron en la capa del contenedor borrado o en un volumen anónimo que nadie vuelve a conectar (y que `--rm` borra).
- El bind mount comparte una carpeta del anfitrión; en Linux, lo que se escribe como root queda de root, y con `--user` queda tuyo.

#### 7. Anexo

Plantilla comentada de una base que queda corriendo con su volumen. Resultado capturado (EJ-N6.6, `SALIDA.md`, §7.1): con el `.env` de [T-N6.1.3](#t-n6-1-3), la base arrancó y publicó el 5432 sólo en `127.0.0.1` (`docker port` dio `5432/tcp -> 127.0.0.1:5432`); por la red aceptó la clave del `.env` y rechazó otra (`password authentication failed`); `docker rm -f` borró el contenedor y el volumen quedó en `docker volume ls`. La corrida fue en primer plano, sin `-d`, y con los nombres `guias-viales-base` y `guias-viales-datos`: lo propio de `-d` (que la orden vuelva enseguida y la base siga en segundo plano) no se corrió y va SIN VERIFICAR.

Por qué `--env-file .env` y no `-e POSTGRES_PASSWORD` a secas, como en EJ-N6.6: `-e` sin valor pasa la variable sólo si existe en la terminal, y si no, «the variable is unset in the container» ([docs.docker.com, *docker container run*](https://docs.docker.com/reference/cli/docker/container/run/), 2026-12-09). La imagen no lo admite: la contraseña «must not be empty or undefined» ([hub.docker.com/_/postgres](https://hub.docker.com/_/postgres), 2026-12-09). Corrido en EJ-N6.6 (`SALIDA.md`, §7.1, contraste): sin la variable en la terminal, la imagen no arranca y dice «Database is uninitialized and superuser password is not specified». EJ-N6.6 anda porque `correr.sh` la exporta antes (L23); copiada sola, aquella línea no daría contraseña. Un **puerto** es el número por el que un programa recibe conexiones en un equipo: PostgreSQL escucha en el 5432.

```bash
# ¿Qué nombre tiene el volumen? Ese nombre es lo que hay que volver a escribir para no perder datos.
docker volume create viales-datos
# -d: queda corriendo en segundo plano.
# -p: el puerto 5432 del anfitrión llega al de la base; 127.0.0.1 deja entrar sólo desde este equipo.
# --env-file: usuario, contraseña y base salen del .env de T-N6.1.3, que git no versiona.
# -v: el volumen, en la carpeta que la imagen declara (/var/lib/postgresql con la 18).
docker run -d --name viales-base -p 127.0.0.1:5432:5432 \
  --env-file .env \
  -v viales-datos:/var/lib/postgresql \
  postgis/postgis:18-3.7
# Borra el contenedor; el volumen y los datos quedan.
docker rm -f viales-base
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Nombre del volumen | ¿Con qué nombre lo vuelvo a conectar al recrear el contenedor? |
| Destino (`:/var/lib/postgresql`) | ¿En qué carpeta guarda sus datos esta imagen? (`docker image inspect`, «Volúmenes que declara») |
| `--env-file .env` | ¿De dónde sale la contraseña sin que quede escrita? ([T-N6.1.3](#t-n6-1-3)) |
| `-p 127.0.0.1:5432:5432` | ¿Por qué puerto se conecta la API de la guía 1, y desde qué equipos? |
| `--user` (en un bind mount donde se escribe) | ¿De quién tienen que quedar los archivos? |

**Lista de verificación.**
- [ ] La carpeta de datos de la base tiene un volumen nombrado, montado donde la imagen la declara.
- [ ] Recreé el contenedor y los datos siguen; sin el volumen, no siguen.
- [ ] Los bind mounts que sólo se leen van con `:ro`; los que se escriben, con `--user`.
- [ ] Sé qué orden borra el volumen, y no la uso para «limpiar».

**Fuentes.**
- docs.docker.com: [*Volumes*](https://docs.docker.com/engine/storage/volumes/), [*docker container run*](https://docs.docker.com/reference/cli/docker/container/run/) y [*Dockerfile reference*, `VOLUME`](https://docs.docker.com/reference/dockerfile/#volume); Docker Hub: [`_/postgres`](https://hub.docker.com/_/postgres). Consultadas el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`) y `Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/` (`N5X/`), con `e4-uid-en-bind-mount/` y su salida en `salidas/`.
- Repositorio de guías: `Ejemplos/Complementos/Entorno/EJ-N6.6/` (`correr.sh`, `paso.sh`, `SALIDA.md`, §2, §3 y §7).

<a id="t-n6-2-4"></a>
### T-N6.2.4 El motor

Marca PPS: esencial · Escenarios: E4 · Ejemplos: ninguno propio (la versión del motor sale de EJ-N6.6, etapa 0)

#### 1. Resumen ejecutivo

**Qué se aprende.** A nombrar el programa que ejecuta los contenedores, a leer qué versión tiene y a saber con qué licencia se puede usar en el organismo.

**Qué se necesita.** Haber corrido un contenedor ([T-N6.2.1](#t-n6-2-1)).

La orden `docker` no crea el contenedor por sí misma: se lo pide a un servicio que corre en el anfitrión, el motor. Hay más de una forma de tener ese motor, y no todas tienen la misma licencia. El organismo tiene reglas sobre eso. Esta sección dice qué motor usan los ejemplos, con qué versión se corrieron y qué propone el Plan para una estación con Windows. La ficha del motor que sale de aquí acompaña la guía de instalación de [U-N6.5](#u-n6-5).

#### 2. Definición

**¿Qué programa recibe la orden `docker run` y crea el contenedor?**

**Respuesta: el motor, Docker Engine: un servicio que corre en el anfitrión y al que la orden `docker` le habla.**

«Docker Engine acts as a client-server application»: tiene «A server with a long-running daemon process», que es `dockerd`, y «A command line interface (CLI) client», que es `docker` ([docs.docker.com, *Docker Engine*](https://docs.docker.com/engine/), 2026-12-09). Un *daemon* es un programa que queda corriendo en segundo plano. Los ejemplos de este complemento se corrieron con Docker Engine 29.10.1 (EJ-N6.6, etapa 0). **Qué no es:**
- **Docker Desktop,** la aplicación de escritorio que trae el motor adentro. La misma página habla de «Docker Engine obtained via Docker Desktop».
- **Compose,** que levanta varios contenedores juntos a partir de un archivo ([U-N6.5](#u-n6-5)). Se usa como `docker compose`, y en los ejemplos es la v5.8.1 (EJ-N6.6, etapa 0).

**¿Con qué licencia puedo usar ese programa en una computadora del organismo?**

**Respuesta: Docker Engine se publica con la licencia Apache 2.0; Docker Desktop pide una suscripción paga a los organismos de gobierno.**

La página del motor nombra la «Apache License, Version 2.0» (docs.docker.com, *Docker Engine*, 2026-12-09). Apache 2.0 es una licencia de código abierto que permite usarlo sin pagar. Compose también la tiene: su repositorio declara la «Apache-2.0 license» ([github.com/docker/compose](https://github.com/docker/compose), 2026-12-09). Docker Desktop no: su página de licencia pone a los «Government entities» entre los que requieren una suscripción paga ([docs.docker.com, *Docker Desktop license agreement*](https://docs.docker.com/subscription/desktop-license/), 2026-12-09). El Plan de Trabajo de la PPS es explícito: Docker Engine y Compose, con licencia Apache 2.0, para «Desarrollo e instalación»; Docker Desktop, «No se usa en el organismo». **Qué no es:** «Docker» como un solo producto. El motor y la aplicación de escritorio tienen licencias distintas.

**¿Qué motor usa una estación con Windows?**

**Respuesta: el Plan propone Docker Engine dentro del subsistema de Linux de Windows. No se probó, y lo confirma el organismo.**

El Plan de Trabajo de la PPS anota que en Windows Docker Engine sólo se ofrece dentro de Docker Desktop, y para el entorno pide un «motor de contenedores de licencia permitida». Para las herramientas propone «Docker Engine en Linux o en el subsistema de Linux de Windows». El **subsistema de Linux de Windows** (WSL) es una función de Windows que corre un Linux dentro del equipo; ahí se instalaría Docker Engine, sin Docker Desktop. Este complemento no lo probó: SIN VERIFICAR. Otro motor, como Podman, tiene su licencia SIN VERIFICAR. **Qué no es:** una decisión del practicante. La guía no elige el motor por el organismo: el organismo confirma la propuesta del Plan.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | La otra computadora necesita un motor con licencia permitida antes de bajar ninguna imagen | Variación de E4: con Linux, Docker Engine; con Windows, Docker Engine en el subsistema de Linux, como propone el Plan, sin probar y a confirmar por el organismo |
| E1, E2 | No aplica como escenario propio: el alta del tramo y la del bacheo corren encima del motor, sin decidir nada sobre él | — |
| E3, E5, E6 | No aplica: no tocan el motor | — |
| E7 | No aplica | — |

En C1 no hay diferencia entre las líneas B y C.

#### 4. Ejemplos concretos

**Ejemplos: ninguno propio.** El tema no tiene un ejemplo que demostrar: es una decisión de licencia. Los ejemplos de este complemento usan sólo las órdenes `docker` y `docker compose` y no dependen de Docker Desktop. Si corren igual con otro motor no se midió: SIN VERIFICAR.

Lo que sí se comprueba es la versión del motor. Son las dos primeras órdenes de `correr.sh` de EJ-N6.6:

```bash
docker version --format 'Docker Engine {{.Server.Version}} (cliente {{.Client.Version}})'
docker compose version
```

Resultado, etapa 0 de EJ-N6.6:

```text
Docker Engine 29.10.1 (cliente 29.10.1)
Docker Compose version v5.8.1
```

`Server` es el motor y `Client` es la orden `docker`. Pueden tener versiones distintas, y conviene anotar las dos.

Dónde: `Ejemplos/Complementos/Entorno/EJ-N6.6/SALIDA.md`, §8, etapa 0, en el repositorio de guías (2026-12-10; la etapa 0 de §5 da lo mismo).

#### 5. Preguntas guía

- En tu equipo, ¿qué motor corre, con qué versión, y con qué orden lo mostrás?
  *Pista:* parte 2, el primer bloque, y las dos órdenes de la parte 4.
- Un compañero con Windows va a instalar «Docker»: ¿qué le preguntás antes de que instale nada?
  *Pista:* parte 2, el tercer bloque, y la fila E4 de la parte 3.
- ¿Por qué no alcanza con decir «uso Docker» para saber si la licencia está permitida?
  *Pista:* parte 2, la lista que sigue al primer bloque y el segundo bloque.
- ¿Cuándo no aplica? Cuando el organismo ya fija el motor de sus equipos. Ahí el practicante usa ése y comprueba la versión con las mismas dos órdenes.
  *Pista:* parte 4, las dos órdenes y su resultado; parte 6, la segunda fila.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Instalé Docker Desktop, es lo más fácil» | «Docker Engine 29.10.1 en Linux, Apache 2.0; Desktop no se usa en el organismo» |
| «Uso Docker» | «Motor: Docker Engine 29.10.1; Compose v5.8.1; leídos con `docker version` el 2026-12-09» |
| Elegir un motor para Windows por cuenta propia | «Windows: Docker Engine en el subsistema de Linux, como propone el Plan; sin probar, lo confirma el organismo» |

**Antipatrones.** Tratar «Docker» como un solo producto. No anotar la versión del motor junto a las salidas. Resolver la pregunta de Windows sin el organismo.

**Puntos clave.**
- La orden `docker` le habla al motor, un servicio del anfitrión.
- Docker Engine y Compose tienen licencia Apache 2.0; Docker Desktop pide una suscripción a los organismos de gobierno y no se usa en el organismo.
- Para una estación con Windows, el Plan propone Docker Engine en el subsistema de Linux; no se probó y lo confirma el organismo.

#### 7. Anexo

Ficha del motor, para la guía de instalación ([T-N6.5.4](#t-n6-5-4)):

| Campo | Pregunta que lo completa | Valor en los ejemplos |
| --- | --- | --- |
| Motor | ¿Qué programa crea los contenedores? | Docker Engine |
| Versión del motor y del cliente | ¿Qué dice `docker version`? | 29.10.1 y 29.10.1 |
| Compose | ¿Qué dice `docker compose version`? | v5.8.1 |
| Licencia | ¿Qué licencia tiene, y dónde está escrita? | Apache 2.0 (docs.docker.com, *Docker Engine*) |
| Sistema del anfitrión | ¿Linux o Windows? Si es Windows, ¿confirmó el organismo Docker Engine en el subsistema de Linux? | Linux |
| Fecha | ¿Cuándo se leyó? | 2026-12-09 |

**Lista de verificación.**
- [ ] La ficha tiene motor, versión, licencia y fecha.
- [ ] No se usa Docker Desktop en equipos del organismo.
- [ ] Si la estación es Windows, el organismo confirmó el motor y está anotado.

**Fuentes.**
- docs.docker.com: [*Docker Engine*](https://docs.docker.com/engine/) y [*Docker Desktop license agreement*](https://docs.docker.com/subscription/desktop-license/); [github.com/docker/compose](https://github.com/docker/compose) (licencia). Consultadas el 2026-12-09.
- Repositorio de guías: `Ejemplos/Complementos/Entorno/EJ-N6.6/SALIDA.md`, §1 (versiones del motor y de Compose).
