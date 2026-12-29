<a id="u-n6-4"></a>
## U-N6.4 Imagen de la aplicación

Marca PPS: esencial, los dos temas<!-- etapa 6: ART §5.8.1, fila de U-N6.4; PC:L178 y PC:L236 -->

**Qué es.** Al terminar la guía 1, la API y el panel del caso compilan y corren en la computadora de quien los escribió, con el SDK de .NET instalado o con la imagen del SDK. El organismo, la demostración y la computadora de un compañero no tienen por qué tener ese SDK. Esta unidad empaqueta cada aplicación en una imagen que trae sólo lo necesario para correr, y deja la cadena de conexión afuera, para que llegue al correr. El Plan de Trabajo de la PPS lo pide así: «base, API y panel en contenedores levantados juntos, igual en cada equipo, en la demostración y en el organismo»<!-- etapa 6: PC:L236 -->. Levantarlos juntos, con la base, es de [U-N6.5](#u-n6-5).

**Para quién.** El practicante que cierra la porción del tramo (E1) y la del bacheo (E2) y prepara la demostración en otra computadora (E4; [escenarios](#mr-escenarios)<!-- etapa 6 -->), en el compromiso de la PPS (C3; [contextos](#mr-contextos)<!-- etapa 6 -->); en primer lugar, el referente de «contenedores y base» del equipo. Es lo mismo con el desarrollo tradicional que con SDD: la imagen no cambia con el método.

**Qué deja.** Escribir el Dockerfile de dos etapas de la API y el del panel, construir las dos imágenes con etiqueta fija y probar, con una orden cada cosa, que la imagen final no tiene SDK, que la cadena de conexión no está en la imagen y que llega al correr. Se comprueba reproduciendo los pasos 1, 5, 6 y 7 de la salida de EJ-N6.10 y explicando cada resultado. Es la parte de la imagen del punto 4 de la definición de terminado del Plan de Trabajo, «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->; el «desde cero» completo se comprueba en [U-N6.5](#u-n6-5). La prueba de humo de la imagen, que la imagen arranca y responde, la escribe la guía 2.

**Qué hay que saber antes.**
- [U-N6.2](#u-n6-2) (este complemento, «Contenedores, imágenes, volúmenes»): imagen, etiqueta, contenedor y `docker run`.
- [U-N6.3](#u-n6-3) (este complemento, «Entorno fijado»): `global.json` y por qué la etiqueta lleva versión de parche.
- [U-N1.6](#u-n1-6)<!-- etapa 6 --> (guía 1, «Estructura física»): un proyecto por capa y quién referencia a quién; la imagen de la API copia los cinco proyectos que alcanza.
- [U-N3.1](#u-n3-1)<!-- etapa 6 --> (guía 1, «La API como adaptador de entrada»): la API que se empaqueta, la de EJ-N3.16 ([T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->).
- [U-N4.1](#u-n4-1)<!-- etapa 6 --> (guía 1, «Página Interactive Server»): qué es el panel Blazor. Lo que se empaqueta aquí es el proyecto Panel de EJ-N3.16, que sólo referencia `Contracts` y todavía es la página de la plantilla, no la página de U-N4.1.
- [T-N3.5.2](#t-n3-5-2)<!-- etapa 6 --> (guía 1, «Variables de entorno y Secret Manager»): cómo lee la API la variable `ConnectionStrings__Tramos`. Aquí sólo se ve cómo le llega al contenedor.

**Ejemplo base.** **EJ-N6.10 (AC, construido).** Las dos secciones usan el mismo ejemplo; cada una muestra su parte.
- **Qué demuestra:** las imágenes `tramos-api:0.1.0` y `tramos-panel:0.1.0`, cada una con un Dockerfile de dos etapas; que en la imagen final no hay SDK; que la cadena de conexión no está en la imagen y llega al correr, con un archivo de variables que vive fuera del repositorio.
- **Precondiciones:** Docker Engine con BuildKit, el constructor que Docker usa por omisión; las imágenes `mcr.microsoft.com/dotnet/sdk:10.0.403` y `mcr.microsoft.com/dotnet/aspnet:10.0.14`; acceso a nuget.org para bajar los paquetes; `curl`. El código que se empaqueta es el de EJ-N3.16, `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/`, el último paso de la cadena de la guía 1. No se copia: el Dockerfile lo toma por su ruta en el repositorio.
- **Resultado esperado:** dos imágenes de unos 350 MB, contra 1,29 GB del SDK; `dotnet build` dentro de la imagen final responde «No .NET SDKs were found»; sin la variable, la API responde 500 en el primer pedido que usa la base; con la variable, la misma imagen la recibe y busca el servidor `db`.
- **Dónde:** `Ejemplos/Complementos/Entorno/EJ-N6.10/`, con su `README.md`, `correr.sh` y `SALIDA.md` (corrida del 2026-12-09). Los dos Dockerfiles y sus `.dockerignore` se transcriben como están en la revisión `95c5fdd`; después ID-1 les sumó el argumento `PREFIJO` y líneas a la lista de permitidos (revisión `73400dc`). Los pasos llevan los números de `SALIDA.md`: 1 a 5 y 8 en T-N6.4.1, 6 y 7 en T-N6.4.2.
- **Entorno de las salidas de este capítulo** (el digest, la huella que identifica el contenido exacto de una imagen, es de [T-N6.3.4](#t-n6-3-4)): Docker Engine 29.10.1 (Compose v5.8.1 está, pero no se usa aquí); `sdk:10.0.403`, digest `sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`, el SDK del `global.json` de la raíz; `aspnet:10.0.14`, digest `sha256:1a48394b6f29d3a32c79d9edecd4abda0ecbe8776d567dbfc4590ed6979c740c`, el runtime que trae ese SDK; los paquetes, con las versiones de `Directory.Packages.props` (EF Core 10.0.12, Npgsql 10.0.3). Desde aquí se dice «las de EJ-N6.10».

**Temas.** [T-N6.4.1 Dockerfile multi-stage](#t-n6-4-1) · [T-N6.4.2 Configuración por variables](#t-n6-4-2)

<a id="t-n6-4-1"></a>
### T-N6.4.1 Dockerfile multi-stage

Marca PPS: esencial · Escenarios: E1, E2, E4 · Ejemplos: EJ-N6.10 (AC, construido; ver la apertura); EJ-N6.9 (E\*, sin salida registrada)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir un Dockerfile en dos etapas: la primera compila y publica con el SDK, y la segunda arma la imagen que corre la API con el runtime y lo publicado, nada más. También, a decidir qué archivos del repositorio ve la construcción y a ordenar las instrucciones para que el caché ahorre tiempo.

**Qué se necesita.** Haber corrido un contenedor desde una imagen con etiqueta fija ([U-N6.2](#u-n6-2), [U-N6.3](#u-n6-3)); saber compilar la API de la guía 1 con la imagen del SDK.

Una imagen es una plantilla de sólo lectura con todo lo que el contenedor necesita ([T-N6.2.1](#t-n6-2-1)). Para la API hay dos maneras de armarla: con el SDK adentro, que compila pero pesa 1,29 GB y trae el compilador a producción, o en dos etapas, donde el SDK sólo compila y la imagen final recibe el resultado. Esta sección arma la segunda con EJ-N6.10, mide qué queda en la imagen final y qué no, y la compara con el Dockerfile del laboratorio que la inspira, EJ-N6.9. El mismo Dockerfile, con otra ruta, sirve para el panel.

#### 2. Definición

**¿Cómo armo, desde el repositorio, una imagen que corre la API ya compilada, sin llevar a la imagen final el compilador ni el código fuente?**

**Respuesta: con un Dockerfile de varias etapas (*multi-stage build*): una etapa con el SDK compila y publica, y la etapa final, sobre una imagen que sólo tiene el runtime, copia lo publicado.**

Un Dockerfile es el archivo de texto con las instrucciones para construir una imagen: de qué imagen parte (`FROM`), qué archivos copia (`COPY`), qué órdenes corre (`RUN`) y qué programa arranca (`ENTRYPOINT`). Resuelve que la imagen que corre en el organismo no tenga nada que no use. La documentación de Docker lo dice así: «With multi-stage builds, you use multiple `FROM` statements in your Dockerfile», y «You can selectively copy artifacts from one stage to another, leaving behind everything you don't want in the final image» (*Multi-stage builds*). Cada `FROM` empieza una etapa; la etapa se nombra con `AS`, y `COPY --from=<nombre>` toma archivos de ella. Lo que no se copia, el SDK y los archivos intermedios, no llega a la imagen final. Medido en EJ-N6.10: en la imagen de la API, `docker history` muestra una sola capa con la aplicación, `COPY /app .`, de 7,53 MB, y ninguna capa del SDK. **Qué no es:** copiar a la imagen la carpeta `bin` o la salida de `dotnet publish` que quedó en la computadora del autor. Esa carpeta depende del SDK, de los paquetes y del sistema de esa computadora; la etapa de compilación, en cambio, compila desde el repositorio con el SDK de la etiqueta, en cualquier computadora. Tampoco es una imagen de una sola etapa sobre el SDK: corre, pero la imagen final lleva el compilador.

**¿Qué necesita tener instalado la computadora que sólo ejecuta la API, si no la compila?**

**Respuesta: el runtime de ASP.NET Core, que ejecuta una aplicación ya compilada; el SDK, que además compila, sólo hace falta en la etapa de compilación.**

El SDK es el kit de desarrollo de .NET: compilador, `dotnet build`, `dotnet publish` y también el runtime. El runtime es sólo la parte que ejecuta lo compilado. Microsoft publica las dos cosas como imágenes separadas: `mcr.microsoft.com/dotnet/sdk` y `mcr.microsoft.com/dotnet/aspnet`, que trae el runtime de .NET y el de ASP.NET Core. Resuelve el tamaño y lo que se expone: medido en EJ-N6.10, `aspnet:10.0.14` pesa 342 MB y `sdk:10.0.403`, 1,29 GB, y la imagen de la API queda en 352 MB. La guía de entorno del laboratorio distingue tres papeles de imagen: la de desarrollo (SDK y herramientas), la de la integración continua (la que compila) y la de ejecución, «runtime sin SDK», y rotula esa partición como criterio propio (`GEN` §8.1, L1359). Esta sección escribe la de ejecución; la de compilación vive dentro de ella, como primera etapa. **Qué no es:** la imagen de desarrollo. Dentro de la imagen final no se puede compilar: `dotnet build` responde «No .NET SDKs were found» (paso 5 de la salida, abajo). Si venís de Spring, es la misma separación que compilar con Maven y el JDK y correr el `.jar` con sólo el JRE; si venís de React, compilar con Node y servir los archivos que salen del *build* (equivalencias ILUSTRATIVAS: no se corrieron).

**¿Qué archivos de tu carpeta puede ver `COPY` mientras se arma la imagen, y cómo se deja afuera lo que no tiene que entrar?**

**Respuesta: los del contexto de construcción, la carpeta que se le pasa a `docker build`; se limitan con un archivo de exclusiones, `.dockerignore`.**

El contexto es la carpeta del último argumento de `docker build` (el `.` de las órdenes de abajo); `COPY` sólo ve lo que está en él. Resuelve dos problemas: que la construcción no mande al motor cientos de megabytes que no usa, y que no entre a la imagen un archivo que no debe, como un `.env` con una clave. «You can use a `.dockerignore` file to exclude files or directories from the build context», y el cliente lo busca «in the root directory of the context» (*Build context*). Con varios Dockerfiles, cada uno puede tener el suyo: se llama como el Dockerfile más `.dockerignore`, y «A Dockerfile-specific ignore-file takes precedence over the `.dockerignore` file at the root of the build context» (*Build context*). Una línea que empieza con `!` hace una excepción, y «the last line of the `.dockerignore` that matches a particular file determines whether it's included or excluded» (*Build context*). Así se arma una lista de permitidos: `*` excluye todo, y cada `!` deja entrar una ruta. Medido en EJ-N6.10: con la lista, la construcción de la API transfirió 100,63 kB; la carpeta del repositorio sin `.git` pesa 299.820.436 bytes, que es lo que entraría sin ella. **Qué no es:** `.gitignore`. El `.gitignore` decide qué no entra al repositorio ([T-N6.1.3](#t-n6-1-3)); el `.dockerignore`, qué no entra al contexto. Un archivo ignorado por git que está en tu carpeta, como el `.env`, entra al contexto si el `.dockerignore` no lo saca.

```mermaid
flowchart LR
  R["Repositorio<br/>(contexto: la raíz)"] -->|"Dockerfile.dockerignore<br/>deja pasar ~100 kB"| B["Etapa build<br/>sdk:10.0.403<br/>restore + publish"]
  B -->|"COPY --from=build /app"| F["Imagen final<br/>aspnet:10.0.14<br/>usuario app, puerto 8080"]
  B -.->|"no pasa"| X["SDK, código fuente,<br/>obj/, caché de NuGet"]
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La imagen de la API que atiende el alta y la consulta del tramo, y la del panel donde se cargan | C3: en el compromiso, una imagen por aplicación; las mismas sirven a los Bloques 1 y 2 |
| E2 | Las mismas dos imágenes: el bacheo es otra ruta de la misma API, no otra imagen | Igual que E1 |
| E3, E5, E6 | No aplica: QGIS se conecta a la base, no a la API ni al panel (E3), y la captura sin conexión y la revisión en oficina son de la extensión opcional, con su propia guía | — |
| E4 | La pieza que viaja a la otra computadora: la imagen se construye desde el clon, sin el SDK instalado en esa computadora | C3: en el compromiso, la demostración; en el organismo, la instalación con la guía de [T-N6.5.4](#t-n6-5-4) |
| E7 | No aplica: la rutina de ramas y revisión no cambia; el Dockerfile se revisa en un PR como cualquier archivo ([T-N6.1.2](#t-n6-1-2)) | — |

#### 4. Ejemplos concretos

**EJ-N6.10 (AC, construido; ver la apertura).** Aquí, la parte de la imagen: los dos Dockerfiles, sus listas de permitidos, la construcción, el tamaño y la falla provocada.

**Por qué el contexto es la raíz del repositorio.** El ejemplo empaqueta el código de EJ-N3.16 sin copiarlo a su carpeta. La compilación necesita, además del código, dos archivos de la raíz: `global.json`, que fija el SDK 10.0.403 ([T-N6.3.2](#t-n6-3-2)), y `Directory.Packages.props`, que fija las versiones de los paquetes ([T-N1.7.3](#t-n1-7-3)<!-- etapa 6 -->). Por eso el contexto es la raíz (el `.` del final de la orden) y el Dockerfile se indica con `-f`. En tu repositorio, donde la API está en su propia carpeta, el contexto puede ser otro; lo que no cambia es que el contexto tiene que contener todo lo que el Dockerfile copia.

`Ejemplos/Complementos/Entorno/EJ-N6.10/api/Dockerfile`, completo:

```dockerfile
# La imagen de la API del tramo (EJ-N3.16), en dos etapas.
# Se construye desde la raíz del repositorio, que es el contexto:
#   docker build -f Ejemplos/Complementos/Entorno/EJ-N6.10/api/Dockerfile -t tramos-api:0.1.0 .
# El código no se copia a esta carpeta: la etapa de compilación lo toma por su ruta en el repositorio.

# Etapa 1, «build»: tiene el SDK, compila y publica. No llega a la imagen final.
# Etiqueta de parche fija: la del global.json de la raíz (10.0.403). Nunca «latest» ni «10.0», que se mueven.
FROM mcr.microsoft.com/dotnet/sdk:10.0.403 AS build
ARG EJ=Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src
WORKDIR /src

# Primero lo que decide las versiones y los proyectos: si sólo cambia el código, esta capa
# y la del restore se reusan del caché y no se vuelven a bajar los paquetes.
COPY global.json Directory.Packages.props ./
COPY ${EJ}/EJ-N3.16.Tramos.Domain/EJ-N3.16.Tramos.Domain.csproj                 ${EJ}/EJ-N3.16.Tramos.Domain/
COPY ${EJ}/EJ-N3.16.Tramos.Application/EJ-N3.16.Tramos.Application.csproj       ${EJ}/EJ-N3.16.Tramos.Application/
COPY ${EJ}/EJ-N3.16.Tramos.Infrastructure/EJ-N3.16.Tramos.Infrastructure.csproj ${EJ}/EJ-N3.16.Tramos.Infrastructure/
COPY ${EJ}/EJ-N3.16.Tramos.Contracts/EJ-N3.16.Tramos.Contracts.csproj           ${EJ}/EJ-N3.16.Tramos.Contracts/
COPY ${EJ}/EJ-N3.16.Tramos.WebAPI/EJ-N3.16.Tramos.WebAPI.csproj                 ${EJ}/EJ-N3.16.Tramos.WebAPI/
RUN dotnet restore ${EJ}/EJ-N3.16.Tramos.WebAPI/EJ-N3.16.Tramos.WebAPI.csproj

# Después, el código.
COPY ${EJ}/ ${EJ}/
RUN dotnet publish ${EJ}/EJ-N3.16.Tramos.WebAPI/EJ-N3.16.Tramos.WebAPI.csproj -c Release -o /app --no-restore

# Etapa 2, la imagen final: sólo el runtime de ASP.NET Core y lo publicado. Sin SDK y sin código fuente.
# aspnet:10.0.14 es el runtime que trae el SDK 10.0.403.
FROM mcr.microsoft.com/dotnet/aspnet:10.0.14
WORKDIR /app
COPY --from=build /app .
# El usuario sin privilegios «app» (uid 1654) que traen las imágenes de .NET.
USER $APP_UID
# La imagen escucha en el 8080 (ASPNETCORE_HTTP_PORTS=8080 viene de la imagen base).
EXPOSE 8080
# Ninguna clave ni cadena de conexión aquí: ConnectionStrings__Tramos llega por variable al correr.
ENTRYPOINT ["dotnet", "Tramos.WebAPI.dll"]
```

`api/Dockerfile.dockerignore`, completo. Está al lado del Dockerfile y se llama como él, así que vale sólo para esta imagen:

```text
# El contexto es la raíz del repositorio. Docker lee este archivo porque se llama como el Dockerfile
# más «.dockerignore» y está a su lado.
# Lista de permitidos: primero se excluye todo, y después se deja entrar sólo lo que la compilación usa.
# Así no entran el .env, las claves, .git ni los otros ejemplos, aunque alguien los agregue al repo.
*
!global.json
!Directory.Packages.props
!Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/
# Lo compilado en la máquina de quien construye no entra: se compila adentro.
**/bin/
**/obj/
```

`panel/Dockerfile`, completo. Es el mismo molde; el panel sólo referencia `Contracts` ([T-N1.6.3](#t-n1-6-3)<!-- etapa 6 -->), así que copia dos proyectos:

```dockerfile
# La imagen del panel del tramo (EJ-N3.16, Blazor), en dos etapas.
# Se construye desde la raíz del repositorio, que es el contexto:
#   docker build -f Ejemplos/Complementos/Entorno/EJ-N6.10/panel/Dockerfile -t tramos-panel:0.1.0 .
# El código no se copia a esta carpeta: la etapa de compilación lo toma por su ruta en el repositorio.

# Etapa 1, «build»: el mismo SDK que la API, con etiqueta de parche fija.
FROM mcr.microsoft.com/dotnet/sdk:10.0.403 AS build
ARG EJ=Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src
WORKDIR /src

# El panel sólo referencia Contracts: son los dos únicos proyectos que necesita.
COPY global.json Directory.Packages.props ./
COPY ${EJ}/EJ-N3.16.Tramos.Contracts/EJ-N3.16.Tramos.Contracts.csproj ${EJ}/EJ-N3.16.Tramos.Contracts/
COPY ${EJ}/EJ-N3.16.Tramos.Panel/EJ-N3.16.Tramos.Panel.csproj         ${EJ}/EJ-N3.16.Tramos.Panel/
RUN dotnet restore ${EJ}/EJ-N3.16.Tramos.Panel/EJ-N3.16.Tramos.Panel.csproj

COPY ${EJ}/EJ-N3.16.Tramos.Contracts/ ${EJ}/EJ-N3.16.Tramos.Contracts/
COPY ${EJ}/EJ-N3.16.Tramos.Panel/     ${EJ}/EJ-N3.16.Tramos.Panel/
RUN dotnet publish ${EJ}/EJ-N3.16.Tramos.Panel/EJ-N3.16.Tramos.Panel.csproj -c Release -o /app --no-restore

# Etapa 2, la imagen final: el runtime de ASP.NET Core y lo publicado (con wwwroot).
FROM mcr.microsoft.com/dotnet/aspnet:10.0.14
WORKDIR /app
COPY --from=build /app .
USER $APP_UID
EXPOSE 8080
ENTRYPOINT ["dotnet", "Tramos.Panel.dll"]
```

`panel/Dockerfile.dockerignore`, completo:

```text
# Igual que el de la API: el contexto es la raíz del repositorio y sólo entra lo que el panel usa.
*
!global.json
!Directory.Packages.props
!Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Contracts/
!Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Panel/
**/bin/
**/obj/
```

**Paso 1 y 2, construir.** Desde la raíz del repositorio:

```bash
docker build -f Ejemplos/Complementos/Entorno/EJ-N6.10/api/Dockerfile   -t tramos-api:0.1.0   .
docker build -f Ejemplos/Complementos/Entorno/EJ-N6.10/panel/Dockerfile -t tramos-panel:0.1.0 .
```

De la primera construcción de la API (de la primera corrida: sólo `WORKDIR /src` salió del caché), el tramo que muestra el contexto, la etapa de compilación y la final (la salida entera, en `SALIDA.md`, §5, paso 1):

```text
#7 [internal] load build context
#7 transferring context: 100.63kB 0.1s done
...
#15 [build  9/11] RUN dotnet restore Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.WebAPI/EJ-N3.16.Tramos.WebAPI.csproj
#15 DONE 19.8s
...
#17 [build 11/11] RUN dotnet publish Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.WebAPI/EJ-N3.16.Tramos.WebAPI.csproj -c Release -o /app --no-restore
#17 9.716   EJ-N3.16.Tramos.WebAPI -> /app/
#17 DONE 11.4s

#18 [stage-1 3/3] COPY --from=build /app .
#18 DONE 2.6s
```

Los pasos `[build …]` son la primera etapa y `[stage-1 …]`, la final: la imagen final tiene tres pasos (`FROM`, `WORKDIR`, `COPY --from=build`). La restauración de paquetes tardó 19,8 s. Docker guarda cada paso como una capa y la reusa mientras no cambie, pero «If a layer changes, all other layers that come after it are also affected» (*Docker build cache*). Por eso el orden: primero `global.json`, `Directory.Packages.props` y los `.csproj`, después `restore`, y recién después el código. Si cambia sólo un `.cs`, cambia la capa del `COPY` del código y las que le siguen; las de antes, hasta el `restore`, no cambian y los paquetes no se vuelven a bajar. Una corrida aparte lo muestra (`SALIDA.md`, §7): la misma construcción repetida sin cambios sale entera del caché, y con una línea agregada a `Program.cs` de la API el `restore` sigue en caché y se rehacen el `COPY` del código y el `publish`:

```text
#14 [build  9/11] RUN dotnet restore Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.WebAPI/EJ-N3.16.Tramos.WebAPI.csproj
#14 CACHED
#15 [build 10/11] COPY Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/ Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/
#15 DONE 18.0s
#16 [build 11/11] RUN dotnet publish Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.WebAPI/EJ-N3.16.Tramos.WebAPI.csproj -c Release -o /app --no-restore
...
#16 DONE 67.5s
```

**Paso 3, el tamaño.**

```bash
docker image ls --format '{{.Repository}}:{{.Tag}}  {{.Size}}' tramos-api:0.1.0
```

```text
tramos-api:0.1.0  352MB
tramos-panel:0.1.0  342MB
mcr.microsoft.com/dotnet/aspnet:10.0.14  342MB
mcr.microsoft.com/dotnet/sdk:10.0.403  1.29GB
```

(Una orden por imagen, cambiando el nombre; arriba, las cuatro respuestas juntas.) La API suma a `aspnet:10.0.14` lo publicado; el SDK no entra.

**Paso 4, qué trae la imagen.** Usuario, puerto y programa que arranca:

```bash
docker image inspect --format 'User={{.Config.User}} Puertos={{json .Config.ExposedPorts}} Entrypoint={{json .Config.Entrypoint}}' tramos-api:0.1.0
docker history --format '{{.Size}}\t{{.CreatedBy}}' --no-trunc tramos-api:0.1.0
```

```text
User=1654 Puertos={"8080/tcp":{}} Entrypoint=["dotnet","Tramos.WebAPI.dll"]
```

De `docker history`, las cinco capas de arriba, las que agrega este Dockerfile (las de abajo son de la imagen `aspnet`):

```text
0B	ENTRYPOINT ["dotnet" "Tramos.WebAPI.dll"]
0B	EXPOSE 8080/tcp
0B	USER 1654
7.53MB	COPY /app . # buildkit
8.19kB	WORKDIR /app
```

El usuario 1654 es `app`, una cuenta sin privilegios que traen las imágenes de .NET y que `$APP_UID` nombra; el proceso no corre como `root`. El puerto es el 8080: desde .NET 8, «The default ASP.NET Core port configured in .NET container images has been updated from port 80 to 8080», porque el 80 es un puerto privilegiado y, en algunos entornos, un usuario que no es `root` necesita uno que no lo sea (*Default ASP.NET Core port changed from 80 to 8080*). La imagen base trae `ASPNETCORE_HTTP_PORTS=8080`, y `EXPOSE` lo declara en la imagen (`Puertos={"8080/tcp":{}}`, arriba). Para llegar a él desde tu computadora, el puerto se publica al correr, con `-p` (paso 8 y [T-N6.4.2](#t-n6-4-2)).

**Paso 5, la falla provocada: en la imagen final no hay SDK.**

```bash
docker run --rm --entrypoint dotnet tramos-api:0.1.0 --list-sdks
docker run --rm --entrypoint dotnet tramos-api:0.1.0 --list-runtimes
docker run --rm --entrypoint dotnet tramos-api:0.1.0 build
```

```text
$ docker run --rm --entrypoint dotnet tramos-api:0.1.0 --list-sdks
[rc 0]
$ docker run --rm --entrypoint dotnet tramos-api:0.1.0 --list-runtimes
Microsoft.AspNetCore.App 10.0.14 [/usr/share/dotnet/shared/Microsoft.AspNetCore.App]
Microsoft.NETCore.App 10.0.14 [/usr/share/dotnet/shared/Microsoft.NETCore.App]
[rc 0]
$ docker run --rm --entrypoint dotnet tramos-api:0.1.0 build
The command could not be loaded, possibly because:
  * You intended to execute a .NET application:
      The application 'build' does not exist or is not a managed .dll or .exe.
  * You intended to execute a .NET SDK command:
      No .NET SDKs were found.
…
[rc 155]
```

`--list-sdks` no lista nada; hay dos runtimes, 10.0.14, y `dotnet build` termina con código de salida 155. `--entrypoint` reemplaza, sólo para esa corrida, el programa que la imagen arranca. `[rc n]` es el código de salida.

**Paso 8, el panel.** El panel corre igual, sin SDK, y responde:

```bash
docker run -d --name guias-ej-n6-10-panel -p 127.0.0.1:18081:8080 tramos-panel:0.1.0
for i in $(seq 60); do docker logs guias-ej-n6-10-panel 2>&1 | grep -q 'Now listening' && break; sleep 1; done
curl -sS -o /tmp/ej-n6-10-panel.html -w 'HTTP %{http_code}\n' http://127.0.0.1:18081/
grep -o '<title>[^<]*</title>\|<h1>[^<]*</h1>' /tmp/ej-n6-10-panel.html
docker rm -f guias-ej-n6-10-panel
```

La segunda línea espera, hasta 60 s, a que el registro diga «Now listening»; si llamás antes, `curl` falla con `(56) Recv failure`. Salida:

```text
HTTP 200
<title>Home</title>
<h1>Hello, world!</h1>
```

El panel de EJ-N3.16 es la página inicial de la plantilla. En su registro aparecen dos advertencias: las claves de protección de datos quedan en una carpeta del contenedor que «may not be persisted outside of the container», y «Failed to determine the https port for redirect», porque el contenedor sólo escucha HTTP en el 8080 (`SALIDA.md`, paso 8). No impiden que responda, y esta sección no las trata.

La corrida entera, con las dos fallas provocadas, es `bash Ejemplos/Complementos/Entorno/EJ-N6.10/correr.sh ../tramos-api.env` (el archivo de variables es de [T-N6.4.2](#t-n6-4-2)).

**EJ-N6.9 (E\*, sin salida registrada).** Demuestra el mismo molde en el laboratorio de donde sale: un servicio .NET 10 de una sola aplicación, con su Dockerfile de dos etapas y su `compose.yaml`. Precondiciones: el clon del repositorio público Lab-Documentos y las imágenes `sdk:10.0.404` y `aspnet:10.0.15`. Resultado esperado: el que declara su `README.md`; en esta guía no se corrió, y su construcción queda SIN VERIFICAR. Dónde: Lab-Documentos, `Guides/Media-File/Tus-Service/Demos/`, en la revisión `19fa5b9`; `Dockerfile` y `compose.yaml` cambiaron por última vez en `95a96df` (2026-11-27). Se lee, sin copiarlo, para ver tres diferencias:
- **Las versiones.** Usa `sdk:10.0.404` y `aspnet:10.0.15` (`Dockerfile:L2` y `L9`); EJ-N6.10, `sdk:10.0.403` y `aspnet:10.0.14`, porque el SDK lo fija el `global.json` del repositorio de guías y el runtime es el que trae ese SDK. Las dos parejas siguen la misma regla: etiqueta de parche fija, y el runtime con el que se compiló y probó (criterio de esta guía).
- **El contexto.** Su contexto es su propia carpeta, con el código adentro (`COPY src/TusDemo.Web/…`, `L4` y `L6`); EJ-N6.10 usa la raíz, porque empaqueta un código que vive en otra carpeta.
- **El `.dockerignore`.** El suyo es una lista de exclusión: `bin/`, `obj/` y `datos/`. Entra todo lo demás de la carpeta. EJ-N6.10 usa una lista de permitidos: no entra nada que no se nombre. Con una carpeta chica las dos andan; con la raíz de un repositorio, sólo la segunda deja afuera lo que alguien agregue mañana.

Su `compose.yaml` es el contraejemplo de [T-N6.4.2](#t-n6-4-2).

#### 5. Preguntas guía

- Tu compañero propone `FROM mcr.microsoft.com/dotnet/sdk:10.0.403` como única etapa, «porque igual anda». ¿Qué tres cosas medibles le mostrás para convencerlo de usar dos etapas?
  *Pista:* parte 4, pasos 3, 4 y 5.
- En el Dockerfile de la API, ¿qué pasa con el tiempo de construcción si movés `COPY ${EJ}/ ${EJ}/` antes del `restore`, y por qué?
  *Pista:* parte 4, el párrafo que sigue a la salida de los pasos 1 y 2.
- Agregás un proyecto `Tramos.Reportes` que la API referencia. ¿Qué tenés que tocar en el Dockerfile y en el `Dockerfile.dockerignore` para que la imagen siga compilando?
  *Pista:* parte 2, el tercer bloque (la última línea que coincide), y los `COPY` de los `.csproj` en la parte 4.
- Un `.env` con la clave real quedó en la raíz de tu carpeta, ignorado por git. ¿Puede terminar dentro de la imagen? ¿Con cuál de los dos `.dockerignore` (el de EJ-N6.9 o el de EJ-N6.10) no?
  *Pista:* parte 2, el «qué no es» del tercer bloque, y parte 4, la tercera diferencia de EJ-N6.9.
- Le pasás la imagen a alguien y corre `docker run -p 8000:80 tramos-api:0.1.0`. No responde. ¿Qué le decís?
  *Pista:* parte 4, paso 4, la cita sobre el puerto.
- Un compañero clona el repositorio en otra computadora, sin el SDK de .NET, para ensayar la demostración (E4). ¿Qué tiene que tener esa computadora, y con qué órdenes comprueba que su imagen se comporta como la tuya?
  *Pista:* la apertura, las precondiciones del ejemplo base; parte 4, pasos 1, 3 y 5.
- ¿Cuándo no aplica? Al depurar en tu computadora: ahí corrés con el SDK, con `dotnet run` o con la imagen del SDK, y la imagen de dos etapas es para lo que corre en otra computadora.
  *Pista:* parte 2, el segundo bloque, los tres papeles de imagen.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `FROM mcr.microsoft.com/dotnet/sdk:latest` y `dotnet run` en la imagen final | Dos etapas: `sdk:10.0.403 AS build` para compilar, `aspnet:10.0.14` para correr, las dos con etiqueta de parche |
| `COPY bin/Release/net10.0/publish/ /app` desde la computadora del autor | `RUN dotnet publish` dentro de la etapa `build` y `COPY --from=build /app .` |
| `COPY . .` y después `dotnet restore` | Los `.csproj` y los archivos de versiones primero, `restore`, y el código después |
| Sin `.dockerignore`, con el contexto en la raíz del repositorio | Lista de permitidos al lado del Dockerfile: `*` y un `!` por ruta que la compilación usa |
| La imagen corre como `root` y escucha en el 80 | `USER $APP_UID` y el 8080 de la imagen base |

**Antipatrones.**
- **Compilar afuera y copiar.** La imagen depende de lo que tenía instalado quien construyó; dos personas pueden sacar dos imágenes distintas del mismo commit.
- **Etiqueta flotante.** `sdk:10.0` o `latest` cambian de contenido sin que cambie el Dockerfile ([T-N6.3.4](#t-n6-3-4)).
- **El contexto entero sin filtro.** Lento, y con riesgo de meter en la imagen un archivo que nadie quería publicar.
- **El SDK en la imagen final.** Pesa casi cuatro veces más y lleva el compilador a producción.

**Puntos clave.**
- La etapa de compilación tiene el SDK; la final, sólo el runtime y lo publicado.
- La imagen final se comprueba: `--list-sdks` vacío y `dotnet build` que falla.
- El contexto es lo que `COPY` puede ver; la lista de permitidos lo acota.
- Primero lo que cambia poco (versiones, proyectos, `restore`), después el código.

#### 7. Anexo

**El Dockerfile de dos etapas, comentado.** Cada instrucción, con la pregunta que la decide:

| Instrucción | Pregunta que la completa | En EJ-N6.10 |
| --- | --- | --- |
| `FROM … AS build` | ¿Con qué SDK, de qué versión exacta, se compila? | `sdk:10.0.403`, el del `global.json` |
| `ARG` | ¿Qué valor se repite y conviene nombrar una vez? | `EJ`, la ruta del código |
| `WORKDIR` | ¿En qué carpeta de la etapa se trabaja? | `/src` |
| `COPY` de versiones y `.csproj` | ¿Qué decide los paquetes, para que el `restore` quede en caché? | `global.json`, `Directory.Packages.props` y un `.csproj` por proyecto que la aplicación alcanza |
| `RUN dotnet restore` | ¿Qué proyecto arranca la aplicación? | el de WebAPI (o el de Panel) |
| `COPY` del código | ¿Qué carpetas de código necesita la compilación, y nada más? | el `src/` de EJ-N3.16 (o Contracts y Panel) |
| `RUN dotnet publish … -o /app --no-restore` | ¿Dónde queda lo que la etapa final va a copiar? | `/app`, en `Release` |
| `FROM` final | ¿Qué runtime ejecuta lo publicado? | `aspnet:10.0.14` |
| `COPY --from=build` | ¿Qué pasa de una etapa a la otra? | sólo `/app` |
| `USER` | ¿Con qué cuenta corre el proceso? | `$APP_UID` (1654, `app`) |
| `EXPOSE` | ¿En qué puerto escucha la aplicación? | 8080 |
| `ENTRYPOINT` | ¿Qué programa arranca el contenedor? | `dotnet Tramos.WebAPI.dll` (o `Tramos.Panel.dll`) |

**Lista de verificación.**
- [ ] Hay dos `FROM`, y la etapa de compilación tiene nombre (`AS build`).
- [ ] Las dos imágenes base llevan etiqueta de parche; ninguna es `latest` ni de versión menor.
- [ ] El SDK coincide con el del `global.json`.
- [ ] La imagen final recibe sólo `COPY --from=build`.
- [ ] El `.dockerignore` del Dockerfile deja pasar sólo lo que se compila, sin `bin/` ni `obj/`.
- [ ] `docker run --rm --entrypoint dotnet <imagen> --list-sdks` no lista nada.
- [ ] El proceso no corre como `root`, y el puerto es el 8080.
- [ ] Ninguna clave ni cadena de conexión en el Dockerfile ([T-N6.4.2](#t-n6-4-2)).

**Fuentes.** EJ-N6.10, `Ejemplos/Complementos/Entorno/EJ-N6.10/` (`README.md` y `SALIDA.md`, corrida del 2026-12-09); EJ-N3.16, `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/`. Lab-Documentos, repositorio público ([github.com/hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos)), revisión `19fa5b9`: `Guides/Media-File/Tus-Service/Demos/` (`Dockerfile`, `.dockerignore`) y la guía de metodología del entorno de desarrollo, `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`), §8.1. Consultadas el 2026-12-09: [Docker, *Multi-stage builds*](https://docs.docker.com/build/building/multi-stage/); [Docker, *Build context*](https://docs.docker.com/build/concepts/context/); [Docker, *Docker build cache*](https://docs.docker.com/build/cache/); [Microsoft, *Default ASP.NET Core port changed from 80 to 8080*](https://learn.microsoft.com/en-us/dotnet/core/compatibility/containers/8.0/aspnet-port).

<a id="t-n6-4-2"></a>
### T-N6.4.2 Configuración por variables

Marca PPS: esencial · Escenarios: E1, E2, E4 · Ejemplos: EJ-N6.10 (AC, construido; ver la apertura); EJ-N6.9 (E\*, contraejemplo; ver [T-N6.4.1](#t-n6-4-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A pasarle a la API, cuando corre en un contenedor, la cadena de conexión a la base sin ponerla en el Dockerfile, en la imagen ni en el repositorio, y a comprobar dónde quedó.

**Qué se necesita.** La imagen de la API de [T-N6.4.1](#t-n6-4-1); qué es un secreto y por qué no entra al repositorio ([T-N6.1.3](#t-n6-1-3)); cómo lee la API la variable `ConnectionStrings__Tramos` ([T-N3.5.2](#t-n3-5-2)<!-- etapa 6 -->).

La misma imagen tiene que servir en tu computadora, en la de tu compañero y en el organismo, y en cada lugar la base tiene otra dirección y otra contraseña. Si la cadena estuviera adentro, habría una imagen por lugar, y la contraseña viajaría con cada copia. Esta sección deja la imagen sin la cadena y se la pasa al contenedor al correr, desde un archivo que no está en el repositorio. Mide qué pasa cuando no llega, cuando llega, y quién puede verla. Esta sección dice cómo le llega el valor al contenedor; dónde vive y cómo lo lee la API está en [T-N3.5.2](#t-n3-5-2)<!-- etapa 6 -->.

#### 2. Definición

**¿Cómo le llega a la API la dirección y la contraseña de la base cuando corre en un contenedor, si la imagen es la misma en todas las computadoras?**

**Respuesta: como una variable de entorno del contenedor, `ConnectionStrings__Tramos`, que se le da al crearlo (con `docker run -e` o `--env-file`, o en el `compose.yaml` de [U-N6.5](#u-n6-5)), no al construir la imagen.**

Una variable de entorno es un par nombre=valor que el sistema le da a un proceso al arrancarlo. Un contenedor es un proceso ([T-N6.2.1](#t-n6-2-1)), y Docker le agrega las variables que se le pasan al crearlo. La API las lee con su configuración: los dos guiones bajos de `ConnectionStrings__Tramos` equivalen a los dos puntos de `ConnectionStrings:Tramos`, y la variable de entorno gana a los `appsettings*.json` ([T-N3.5.2](#t-n3-5-2)<!-- etapa 6 -->). Resuelve que una sola imagen sirva en todos lados: lo que cambia de lugar en lugar entra al correr. Medido en EJ-N6.10: la misma imagen `tramos-api:0.1.0`, sin variable, responde 500 con «Falta la cadena de conexión «Tramos»», y con la variable busca el servidor `db` (pasos 6 y 7, abajo). **Qué no es:** una instrucción `ENV` del Dockerfile con la clave. `ENV` queda grabada en la imagen: cualquiera que tenga la imagen la lee con `docker image inspect`, y la imagen viaja a cada computadora. `ENV` sirve para valores que no son secretos y valen igual en todos lados: EJ-N6.9 fija así las rutas de su carpeta de datos (`Dockerfile:L15-L16`). Tampoco es un `appsettings.json` con la cadena, copiado a la imagen con lo publicado.

**¿Dónde queda escrito el valor para no tipearlo en cada corrida, sin que entre al repositorio ni a la imagen?**

**Respuesta: en un archivo de variables que vive fuera del repositorio, que se pasa con `--env-file`; el repositorio guarda sólo una plantilla sin el valor real, `.env.example`.**

Resuelve dos cosas a la vez: que la orden no lleve la contraseña escrita (queda en el historial de la terminal) y que la contraseña no se versione. La plantilla dice qué variable hace falta y con qué forma; cada persona la copia afuera y pone su valor. Es lo que enseñó [T-N6.1.3](#t-n6-1-3) para el repositorio, ahora aplicado al contenedor. **Qué no es:** la variable escrita en claro en un archivo versionado. Ése es el contraejemplo de EJ-N6.9: su `compose.yaml` pasa `Archivos__ClaveDemo: "clave-de-demo-cambiar"` en `environment:` (`compose.yaml:L10`). Es una demo y la clave dice que hay que cambiarla, pero el archivo está en el repositorio: quien la cambie ahí la publica. El mismo archivo fija `ASPNETCORE_ENVIRONMENT: "Development"` (`L13`) y sus comentarios avisan que muestra «la página de errores con la traza: sólo para aprender, nunca en producción» (`L12`). Los dos valores que cambian de lugar en lugar, la clave y el entorno, están fijos en un archivo versionado.

**Una vez que el contenedor corre, ¿hasta dónde llega la variable: en qué queda guardado el valor y en qué no?**

**Respuesta: el valor queda en el contenedor y no en la imagen: `docker container inspect` lo muestra a quien pueda usar el motor de contenedores en esa computadora, y la imagen no lo tiene.**

Resuelve saber qué protege este mecanismo y qué no. Medido en EJ-N6.10: con el contenedor corriendo, `docker container inspect` encuentra la variable (1) y `docker image inspect` no (0) (paso 7). La variable protege la imagen y el repositorio: se pueden copiar, publicar o revisar en un PR sin la contraseña. No la protege de quien administra el motor en esa computadora. **Qué no es:** un almacén de secretos. `docker container inspect` lista la variable con su valor, tal como llegó; por eso el archivo de variables queda fuera del repositorio y fuera de la imagen, y la cuenta de la aplicación, la de la base con que escribe la API, tiene sólo los permisos que necesita (las cuentas son de [U-N6.5](#u-n6-5)).

```mermaid
flowchart LR
  EX[".env.example<br/>(en el repo, sin valor real)"] -->|"cada uno lo copia<br/>fuera del repo"| EF["tramos-api.env<br/>(fuera del repo)"]
  EF -->|"docker run --env-file"| C["Contenedor<br/>ConnectionStrings__Tramos"]
  I["Imagen tramos-api:0.1.0<br/>(sin la variable)"] --> C
  C --> API["API: GetConnectionString(&quot;Tramos&quot;)"]
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La API del alta y la consulta del tramo encuentra la base sin que la imagen sepa dónde está | C3: la misma variable en el compromiso y en los Bloques 1 y 2 |
| E2 | Igual: el bacheo usa la misma cadena | Igual que E1 |
| E3, E5, E6 | No aplica: QGIS se conecta a la base con su propia cuenta, no por la API (E3), y la captura y la revisión son de la extensión opcional | — |
| E4 | En la otra computadora, la persona que instala sólo pone sus valores en el archivo de variables; la imagen no cambia | C3: en la demostración, una contraseña inventada; en el organismo, la que fije quien administra la base |
| E7 | No aplica: no cambia la rutina de ramas; sí suma una regla de revisión: un PR no trae claves ([T-N6.1.3](#t-n6-1-3)) | — |

#### 4. Ejemplos concretos

**EJ-N6.10 (AC, construido; ver la apertura).** Aquí, la parte de la variable: la plantilla, la falla sin la variable, la corrida con la variable y dónde queda el valor.

`Ejemplos/Complementos/Entorno/EJ-N6.10/.env.example`, completo:

```text
# Plantilla de las variables de la API. Copiala FUERA del repositorio (o a un .env, que .gitignore excluye)
# y cambiá la contraseña. El archivo con la clave real nunca se versiona ni entra en la imagen.
# «db» es el nombre del servicio de la base en Compose (U-N6.5).
ConnectionStrings__Tramos=Host=db;Port=5432;Database=tramos;Username=tramos_app;Password=cambiar-en-tu-env
```

La contraseña de la plantilla no es real y la cuenta es ILUSTRATIVA. El servidor se llama `db` porque así se llama el servicio de la base en el `compose.yaml` de [U-N6.5](#u-n6-5); en este ejemplo no hay base.

**Antes del paso 6, la copia fuera del repositorio.** Desde la raíz del repositorio:

```bash
cp Ejemplos/Complementos/Entorno/EJ-N6.10/.env.example ../tramos-api.env   # fuera del repo; cambiá la contraseña
```

**Paso 6, la falla provocada: la API sin la variable.**

```bash
docker run -d --name guias-ej-n6-10-api -p 127.0.0.1:18080:8080 tramos-api:0.1.0
for i in $(seq 60); do docker logs guias-ej-n6-10-api 2>&1 | grep -q 'Now listening' && break; sleep 1; done
curl -sS -w '\nHTTP %{http_code}\n' http://127.0.0.1:18080/capas
curl -sS -w '\nHTTP %{http_code}\n' 'http://127.0.0.1:18080/api/tramos?ruta=RN9999'
docker logs guias-ej-n6-10-api 2>&1 | grep -m1 -A1 "InvalidOperationException"
docker rm -f guias-ej-n6-10-api
```

`-p 127.0.0.1:18080:8080` publica el 8080 del contenedor en el 18080 de tu computadora, sólo para ella. La línea del `for` espera, hasta 60 s, a que el registro diga «Now listening»; si llamás antes, `curl` falla con `(56) Recv failure`. Salida:

```text
["Domain","Application","Infrastructure","Contracts"]
HTTP 200
{"type":"https://tools.ietf.org/html/rfc9110#section-15.6.1","title":"An error occurred while processing your request.","status":500,"traceId":"00-32eb3344ef7f86676cd7d9c97f4ab4bc-14716f8cad016bb6-00"}
HTTP 500
      System.InvalidOperationException: Falta la cadena de conexión «Tramos» (variable de entorno ConnectionStrings__Tramos).
         at Tramos.Infrastructure.DependencyInjection.<>c__DisplayClass0_0.<AddInfrastructure>b__0(DbContextOptionsBuilder opciones) in /src/Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Infrastructure/DependencyInjection.cs:line 23
```

La API arrancó sin la variable. `/capas` no usa la base y responde 200; la lista de tramos sí, y da 500 con un ProblemDetails ([T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->) que no dice la causa: la causa está en el registro. Es así porque EJ-N3.16 pide la cadena la primera vez que alguien usa el contexto de la base (`DependencyInjection.cs`, línea 23), no al arrancar. Criterio de esta guía: en la otra computadora conviene que la falta de la cadena se vea al arrancar y no en el primer pedido; la API de [T-N3.5.2](#t-n3-5-2)<!-- etapa 6 --> (EJ-N3.14) la valida al arrancar y no arranca sin ella.

**Paso 7, la misma imagen con la variable.**

```bash
docker run -d --name guias-ej-n6-10-api --env-file ../tramos-api.env -p 127.0.0.1:18080:8080 tramos-api:0.1.0
for i in $(seq 60); do docker logs guias-ej-n6-10-api 2>&1 | grep -q 'Now listening' && break; sleep 1; done
curl -sS -w '\nHTTP %{http_code}\n' 'http://127.0.0.1:18080/api/tramos?ruta=RN9999'
docker logs guias-ej-n6-10-api 2>&1 | grep -m1 -E "SocketException|NpgsqlException|Name or service"
docker container inspect --format '{{range .Config.Env}}{{println .}}{{end}}' guias-ej-n6-10-api | grep -c '^ConnectionStrings__Tramos='
docker image inspect tramos-api:0.1.0 | grep -c ConnectionStrings
docker rm -f guias-ej-n6-10-api
```

```text
HTTP 500
       ---> Npgsql.NpgsqlException (0x80004005): Name or service not known
1
0
```

Sigue el 500, pero la causa cambió: la cadena llegó, y la API buscó el servidor `db`, que aquí no existe. Es la falla que se espera sin base, y la arregla [U-N6.5](#u-n6-5), que levanta `db` junto a la API. Las dos últimas órdenes cuentan: la variable está en el contenedor (1) y no en la imagen (0). La orden de `docker container inspect` muestra el valor entero si le sacás el `grep -c`: no lo hagas en una pantalla compartida.

**Por qué el panel no recibe variables.** El panel de EJ-N3.16 todavía no llama a la API ni a la base, así que no necesita ninguna cadena; se corre sin `--env-file` ([T-N6.4.1](#t-n6-4-1), paso 8). Cuando el panel llame a la API, la dirección de la API le llegará igual, por variable.

**EJ-N6.9 (E\*, contraejemplo; ver [T-N6.4.1](#t-n6-4-1)).** Lo que usa esta sección es su `compose.yaml`: la clave en claro en `environment:` (`L10`) y el entorno `Development` fijo (`L13`), en un archivo versionado. La versión correcta del mismo archivo es la de [U-N6.5](#u-n6-5): la clave sale de un archivo de variables fuera del repositorio.

#### 5. Preguntas guía

- Tu compañero agrega `ENV ConnectionStrings__Tramos=…` al Dockerfile «para no olvidarse». ¿Qué orden le mostrás para que vea dónde quedó, y qué le proponés?
  *Pista:* parte 2, el «qué no es» del primer bloque, y parte 4, la última orden del paso 7.
- La API arranca, `/capas` responde 200 y la lista de tramos da 500. ¿Dónde mirás para saber si falta la variable o falta la base, y qué texto distingue un caso del otro?
  *Pista:* parte 4, los registros de los pasos 6 y 7.
- ¿Qué valor del `compose.yaml` de EJ-N6.9 movés a un archivo de variables, y cuál puede quedar en el `compose.yaml` o en el Dockerfile?
  *Pista:* parte 2, el segundo bloque, y en el primero, el uso de `ENV` de EJ-N6.9.
- Una persona del organismo va a instalar el sistema. ¿Qué archivo le das, qué tiene que cambiar ella, y qué no tiene que tocar?
  *Pista:* parte 4, el `.env.example` y la copia de antes del paso 6; la fila E4 de la parte 3.
- ¿Por qué el `.env.example` sí va al repositorio, si trae una contraseña?
  *Pista:* parte 4, el párrafo que sigue al `.env.example`.
- ¿Cuándo no aplica? Al depurar en tu computadora con `dotnet run`: ahí el valor sale de Secret Manager ([T-N3.5.2](#t-n3-5-2)<!-- etapa 6 -->), no de un archivo de variables.
  *Pista:* parte 1, el último párrafo, y la remisión a [T-N3.5.2](#t-n3-5-2)<!-- etapa 6 -->.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `ENV ConnectionStrings__Tramos=Host=db;…;Password=…` en el Dockerfile | Ninguna cadena en el Dockerfile; la variable llega con `--env-file` |
| `docker run -e "ConnectionStrings__Tramos=…Password=miclave"`, tipeado en la terminal | `--env-file ../tramos-api.env`, un archivo fuera del repositorio |
| `environment:` con la clave en claro en un `compose.yaml` versionado | La clave en un archivo de variables fuera del repositorio; en el repositorio, `.env.example` sin valor real |
| Una imagen por computadora, cada una con su cadena | Una sola imagen; lo que cambia de lugar entra al correr |

**Antipatrones.**
- **La clave «de prueba» versionada.** Alguien la cambia por la real en el mismo archivo y queda en la historia de git ([T-N6.1.3](#t-n6-1-3)).
- **Creer que la variable es secreta.** `docker container inspect` la muestra; protege la imagen y el repositorio, no la computadora.
- **`Development` en el contenedor que va a otra computadora.** El laboratorio avisa que muestra «la página de errores con la traza» (EJ-N6.9, `compose.yaml:L12`).
- **Diagnosticar por el 500.** El ProblemDetails no dice la causa; el registro sí.

**Puntos clave.**
- La imagen no lleva la cadena; el contenedor la recibe al crearse.
- `__` en el nombre de la variable equivale a `:` en la configuración.
- El valor vive en un archivo fuera del repositorio; el repositorio guarda la plantilla.
- Se comprueba con dos órdenes: la variable está en el contenedor y no en la imagen.

#### 7. Anexo

**El `.env.example` comentado.** La plantilla tiene una línea por variable que la aplicación necesita:

| Campo | Pregunta que lo completa | En EJ-N6.10 |
| --- | --- | --- |
| El comentario de arriba | ¿Dónde se copia, qué hay que cambiar y qué no se hace nunca con la copia? | «Copiala FUERA del repositorio … y cambiá la contraseña» |
| El nombre de la variable | ¿Con qué clave la lee la aplicación, con `__` en lugar de `:`? | `ConnectionStrings__Tramos` |
| `Host` y `Port` | ¿Con qué nombre ve el contenedor a la base? | `db` y 5432, el servicio de [U-N6.5](#u-n6-5) |
| `Database` y `Username` | ¿Qué base y qué cuenta, con sólo los permisos que la API necesita? | `tramos` y `tramos_app`, ILUSTRATIVOS |
| `Password` | ¿Qué valor deja claro que hay que reemplazarlo? | `cambiar-en-tu-env` |

**Dónde va cada valor.** Cuatro lugares posibles, con la pregunta que los decide:

| Lugar | Para qué valores | Lo ve quien tiene |
| --- | --- | --- |
| `ENV` en el Dockerfile | Valores que no son secretos y son iguales en todos lados (una ruta, un puerto) | la imagen |
| `docker run -e` | Una prueba de una sola vez, sin secretos | la terminal (la orden lleva el valor) y el motor |
| `docker run --env-file` (en Compose, ver [U-N6.5](#u-n6-5)) | Lo que cambia de lugar en lugar, incluidas las claves | el archivo (fuera del repositorio) y el motor |
| `environment:` en un `compose.yaml` versionado | Valores que no son secretos | el repositorio |

**Lista de verificación.**
- [ ] El Dockerfile no tiene ninguna clave ni cadena de conexión.
- [ ] `docker image inspect <imagen> | grep -c ConnectionStrings` da 0.
- [ ] El repositorio tiene `.env.example`, sin valores reales, y `.gitignore` excluye los `.env`.
- [ ] El archivo de variables con el valor real está fuera del repositorio.
- [ ] La orden de arranque usa `--env-file`, no la clave escrita.
- [ ] Sin la variable, el registro dice cuál falta.
- [ ] El contenedor que va a otra computadora no corre en `Development`.

**Fuentes.** EJ-N6.10, `Ejemplos/Complementos/Entorno/EJ-N6.10/` (`.env.example`, `README.md` y `SALIDA.md`, pasos 6 y 7, corrida del 2026-12-09); EJ-N3.16, `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.Infrastructure/DependencyInjection.cs`. Lab-Documentos (ver [T-N6.4.1](#t-n6-4-1)), `19fa5b9`: `Tus-Service/Demos/compose.yaml` y `Dockerfile`. *Build context* (ver [T-N6.4.1](#t-n6-4-1)), por el `.dockerignore` que deja el `.env` afuera de la imagen.
