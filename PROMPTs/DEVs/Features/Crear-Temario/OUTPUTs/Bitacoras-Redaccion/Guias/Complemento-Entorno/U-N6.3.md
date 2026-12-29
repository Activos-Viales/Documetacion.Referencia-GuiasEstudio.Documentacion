<a id="u-n6-3"></a>
## U-N6.3 Entorno fijado

Marca PPS: esencial ([T-N6.3.1](#t-n6-3-1) y [T-N6.3.2](#t-n6-3-2)); opcional ([T-N6.3.3](#t-n6-3-3), [T-N6.3.4](#t-n6-3-4) y `.editorconfig`)

**Qué es.** El caso de estudio lo construyen tres personas en tres computadoras, y al final otra persona lo levanta en una cuarta. Esta unidad responde qué tiene que declarar el repositorio para que un clon ajeno compile igual: la versión del SDK, la etiqueta con versión de cada imagen y el fin de línea de los archivos. La promesa es «mismo SDK», no «misma imagen byte a byte».

**Para quién.** El practicante que va a armar el repositorio del caso antes de la guía 1, y en primer lugar el referente de «contenedores y base» del equipo (E4, demostrar el sistema en una computadora que nunca lo tuvo; [escenarios](#mr-escenarios)<!-- etapa 6 -->; alcance C3, el del compromiso; [contextos](#mr-contextos)<!-- etapa 6 -->). Sirve igual si su computadora tiene Windows o Linux: el sistema operativo es una variación dentro de E4, no un contexto aparte.

**Qué deja.** Un repositorio con `global.json` y `.gitattributes` en la raíz, y las imágenes nombradas con etiqueta con versión; y la capacidad de explicar, con una salida registrada, qué falla cuando falta cada uno. Se comprueba con el punto 4 de la definición de terminado del Plan de Trabajo de la PPS, «el sistema levanta desde cero», hecho en una máquina distinta de la del autor.

**Qué hay que saber antes.** [U-N6.1](#u-n6-1) (este complemento, «Git y ramas cortas»): repositorio, commit y clon. [U-N6.2](#u-n6-2) (este complemento, «Contenedores, imágenes, volúmenes»): imagen, etiqueta, contenedor y bind mount. Abrir una terminal y correr una orden se da por sabido: ninguna unidad del temario lo enseña.

**Temas.** [T-N6.3.1 Capas del entorno](#t-n6-3-1) · [T-N6.3.2 `global.json`, `.gitattributes`](#t-n6-3-2) · [T-N6.3.3 Devcontainer (opcional)](#t-n6-3-3) · [T-N6.3.4 Etiqueta y digest (opcional)](#t-n6-3-4)

<a id="t-n6-3-1"></a>
### T-N6.3.1 Capas del entorno

Marca PPS: esencial · Escenarios: E4 · Ejemplos: ninguno (remite a EJ-N6.4, de [T-N6.2.1](#t-n6-2-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A separar «el entorno» en capas, y a decir cuál de ellas tiene que coincidir entre dos computadoras para que el mismo código dé lo mismo.

**Qué se necesita.** Haber corrido un contenedor ([U-N6.2](#u-n6-2)) y saber qué es un clon ([U-N6.1](#u-n6-1)).

«En mi máquina anda» casi nunca es un misterio: es una capa del entorno que en tu máquina tiene un valor y en la de tu compañero otro. Esta sección da el mapa de esas capas y dice qué archivo del repositorio declara cada una. Para el caso de estudio alcanzan las cuatro primeras. Las secciones siguientes fijan cada una con su archivo.

#### 2. Definición

**¿Qué partes de una computadora, además del código, deciden lo que sale al compilar y correr?**

**Respuesta: las capas del entorno, seis, apiladas desde los bytes del archivo fuente hasta el registro de cómo se construyó.**

Resuelve dónde buscar cuando el mismo commit da resultados distintos. La guía de entorno del laboratorio las ordena así: 1, bytes del fuente (codificación y fin de línea); 2, herramientas de compilación, el *toolchain* (el SDK, el compilador y el runtime, el programa que ejecuta la aplicación ya compilada); 3, el grafo de dependencias (los paquetes, con sus versiones exactas); 4, el sistema operativo y la imagen base; 5, el proceso de build (órdenes, opciones, rutas, fecha); 6, metadatos y procedencia (qué se registró de las otras cinco) (`GEN` §3.2, L288-L300). **Qué no es:** una lista de programas instalados. Cada capa «consume a la anterior, y la falla de una capa inferior no se arregla en una superior»<!-- etapa 6: GEN:L290 -->: un SDK nuevo no arregla un archivo guardado en una codificación que el compilador no lee.

**¿Qué capa deja de valer cuando todo corre dentro de un contenedor?**

**Respuesta: ninguna por completo; el contenedor fija la 4 y, si la imagen lo trae, el SDK de la 2, pero no los bytes del código que se le monta.**

Resuelve la creencia de que «con Docker ya está». En el laboratorio, una imagen fijada fijó sistema operativo, glibc (la biblioteca básica de C de Linux), SDK y git, y **no** fijó los bytes del fuente montado: un `.cs` en cp1252 «falla igual» adentro (`N5X/README.md:L11`, E5-1; es EJ-N6.4, que se estudia en [T-N6.2.1](#t-n6-2-1)). **Qué no es:** una máquina virtual con todo adentro; lo que el contenedor ve del repositorio llega tal como está en el disco.

```mermaid
flowchart BT
  C1["1 · Bytes del fuente<br/>.gitattributes (.editorconfig, opcional)"]
  C2["2 · SDK y compilador<br/>global.json"]
  C3["3 · Paquetes<br/>Directory.Packages.props (guía 1, T-N1.7.3)"]
  C4["4 · Sistema operativo e imagen<br/>etiqueta con versión (digest, opcional)"]
  C1 --> C2 --> C3 --> C4
```

El diagrama muestra sólo las capas 1 a 4, que son las que este complemento fija, con el archivo que las declara en el repositorio. Las capas 5 y 6 importan para que dos builds den archivos idénticos bit a bit, y eso no es lo que el caso promete. Un dato del laboratorio lo ubica: con el mismo SDK, tres bases Linux distintas dieron la misma DLL (el archivo que deja la compilación de un proyecto .NET), y con otro SDK salió otra (`N5X/README.md:L18`, E5-8): en el código .NET, la capa 2 pesa más que la 4. El artefacto que deja esta sección, el mapa de capas con su archivo, es el que usa la siguiente: ¿cómo se escribe cada archivo? ([T-N6.3.2](#t-n6-3-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | Explica por qué el sistema levanta en otra computadora: las capas 1 a 4 están declaradas en el repositorio | C3: en el compromiso, las capas 1 a 4; las 5 y 6 quedan fuera. Variación de E4: con Windows en la estación, la capa 1 (fin de línea) es la primera que se rompe |
| E1, E2 | No aplica como escenario propio: el alta del tramo y la del bacheo se demuestran encima del entorno fijado, sin agregarle nada | — |
| E3, E5, E6 | No aplica: QGIS, la captura sin conexión y la revisión en oficina no tocan el entorno de compilación del repositorio | — |
| E7 | No aplica: del problema a las tareas no se compila nada | — |

En C1 no hay diferencia de contenido entre el desarrollo tradicional (línea B) y SDD (línea C): las capas son las mismas. La diferencia de la línea C está en [T-N6.3.2](#t-n6-3-2).

#### 4. Ejemplos concretos

**Ejemplos: ninguno propio.** El ejemplo que muestra qué fija un contenedor y qué no es EJ-N6.4 (E, `N5X/e1-que-fija-el-contenedor/`, con su salida en `N5X/salidas/E5-1-que-fija-el-contenedor.txt`, en Lab-Documentos, revisión `19fa5b9`), y su dueño es [T-N6.2.1](#t-n6-2-1). Aquí se usa su conclusión, no se repite. Cada capa tiene después su ejemplo: la 1 y la 2 en [T-N6.3.2](#t-n6-3-2) (EJ-N6.7 y EJ-N6.17), la 4 en [T-N6.3.4](#t-n6-3-4) (EJ-N6.16).

#### 5. Preguntas guía

- Tu compañero clona el repositorio y el build le falla; a vos no. ¿Qué capa revisás primero, y qué archivo del repositorio la declara?
  *Pista:* parte 2, el primer bloque y su diagrama, con el archivo de cada capa; parte 3, la fila E4.
- Alguien propone «pasemos todo a contenedores y listo». ¿Qué capa sigue abierta aunque lo hagan?
  *Pista:* parte 2, el segundo bloque.
- ¿Cuándo no aplica? Cuando una sola persona trabaja en una sola computadora y nadie más va a compilar el código: no hay un segundo entorno con el cual coincidir. En el caso de estudio eso nunca pasa, porque E4 exige otra computadora.
  *Pista:* parte 1, el «en mi máquina anda»; parte 3, la fila E4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «En mi máquina anda; será algo de Windows» | «Falla en la capa 1: el script llegó con CRLF, el fin de línea de Windows (se ve en [T-N6.3.2](#t-n6-3-2)); falta la regla en `.gitattributes`» |
| «Lo metemos en un contenedor y queda igual para todos» | «El contenedor fija la capa 4; el SDK lo fija `global.json`, y los bytes, `.gitattributes`» |

**Antipatrones.** Arreglar una capa baja desde una alta (actualizar el SDK para «arreglar» un archivo mal codificado); dar por fijada una capa que ningún archivo del repositorio declara; perseguir binarios idénticos (capas 5 y 6) cuando la promesa del caso es «mismo SDK».

**Puntos clave.**
- El entorno son capas; cada una se declara en un archivo del repositorio, o la decide cada computadora.
- La falla de una capa baja no se arregla en una alta.
- Un contenedor fija la capa 4, no los bytes del código montado.
- Para el caso de estudio alcanzan las capas 1 a 4.

#### 7. Anexo

Tabla para revisar un repositorio, capa por capa:

| Capa | Pregunta que la completa | Archivo en el repositorio del caso |
| --- | --- | --- |
| 1 · Bytes | ¿Con qué fin de línea y qué codificación llega cada archivo a cada computadora? | `.gitattributes`; `.editorconfig`, opcional |
| 2 · SDK | ¿Qué SDK exacto compila, y qué pasa si no está? | `global.json` |
| 3 · Paquetes | ¿Qué versión de cada paquete se usa? | `Directory.Packages.props`: lo enseña la guía 1, [T-N1.7.3](#t-n1-7-3)<!-- etapa 6 --> |
| 4 · Sistema e imagen | ¿Qué imagen, con qué etiqueta, corre cada servicio? | La etiqueta con versión en `compose.yaml` o `Dockerfile` ([U-N6.4](#u-n6-4), [U-N6.5](#u-n6-5)) |

**Lista de verificación.**
- [ ] Cada una de las capas 1 a 4 tiene su archivo en el repositorio.
- [ ] Ninguna capa depende de «lo que tenga instalado» cada uno.
- [ ] Quien revisa sabe decir qué capa no cubre el contenedor.

**Fuentes.**
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`) y `Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/` (`N5X/`), con `e1-que-fija-el-contenedor/` y su salida en `salidas/`.

<a id="t-n6-3-2"></a>
### T-N6.3.2 `global.json`, `.gitattributes`

Marca PPS: esencial (`global.json`, etiquetas con versión, `.gitattributes`); `.editorconfig`, opcional · Escenarios: E4 · Ejemplos: EJ-N6.17 (E), EJ-N6.7 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir los dos archivos que fijan las capas 1 y 2 del entorno, y a leer las dos fallas que aparecen cuando faltan.

**Qué se necesita.** El mapa de capas de [T-N6.3.1](#t-n6-3-1) y un repositorio clonado ([U-N6.1](#u-n6-1)).

El Plan de Trabajo de la PPS pide, en la tarea 5 del entorno, «versiones fijadas». En el repositorio eso son tres decisiones escritas: qué SDK compila (`global.json`), con qué etiqueta se baja cada imagen y con qué fin de línea llega cada archivo (`.gitattributes`). Las tres viajan con el clon, así que la computadora nueva las cumple sin que nadie se acuerde. Aquí se fijan el SDK, las imágenes y el fin de línea; los paquetes, en la guía 1, [T-N1.7.3](#t-n1-7-3)<!-- etapa 6 -->.

#### 2. Definición

**¿Cómo sabe la orden `dotnet` de cada computadora con qué versión de las herramientas tiene que compilar este repositorio?**

**Respuesta: por el `global.json`, un archivo en la raíz que fija la versión del SDK y qué hacer si no está.**

Resuelve que tres personas compilen con el mismo SDK. Microsoft: «The *global.json* file allows you to define which .NET SDK version is used when you run .NET CLI commands» ([Microsoft Learn, *global.json overview*](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json), consultado el 2026-12-09). El campo `rollForward` dice cuánto se tolera: con `latestPatch`, usa «the latest installed patch level that matches the requested major, minor, and feature band with a patch level that's greater than or equal to the specified value. If not found, fails»; con `disable`, «an exact match is required» (misma página). **Qué no es:** la versión del runtime con que corre la aplicación; eso lo dice `TargetFramework` en cada proyecto, y «Selecting the .NET SDK version is independent from specifying the runtime version a project targets» (misma página). Tampoco es «misma imagen»: con `global.json` el repositorio promete «mismo SDK», que para desarrollar alcanza<!-- etapa 6: GEN:L1549 -->.

**¿Qué nombre de imagen tiene que escribir el repositorio para que todos bajen la misma versión del programa?**

**Respuesta: la etiqueta con la versión más específica que el publicador ofrece, elegida a propósito, como `mcr.microsoft.com/dotnet/sdk:10.0.403` o `postgis/postgis:18-3.7`; nunca `latest`.**

Resuelve la capa 4 en lo que el caso promete. El grano lo pone el publicador: el SDK de .NET publica una etiqueta por parche, y PostGIS no publica nada más fino que `18-3.7` (en Docker Hub, consultado el 2026-12-09, sólo `18-3.7`, `18-3.7-alpine` y candidatas `3.7.0rcN`); esa etiqueta trajo PostgreSQL 18.7 y PostGIS 3.7.0 (`EJ-N6.6/SALIDA.md:L20`). La etiqueta es un nombre legible que apunta a una imagen, y «es mutable: el publicador la mueve»<!-- etapa 6: GEN:L1353 -->. **Qué no es:** el digest. Una etiqueta «fija» como `8.0.425` «garantiza la versión de .NET, pero se rehace ante cambios de la base»<!-- etapa 6: GEN:L1537 -->; para «misma imagen» hace falta el digest, que es opcional y se ve en [T-N6.3.4](#t-n6-3-4).

**¿Qué archivo decide con qué fin de línea llega cada archivo de texto a cada computadora, sin depender de cómo esté configurado git en ella?**

**Respuesta: el `.gitattributes`, con una regla por extensión.**

Resuelve la capa 1. En Windows el fin de línea habitual es CRLF (dos caracteres, `\r\n`); en Linux, LF (`\n`). Si el archivo no lo dice, git usa la configuración de cada máquina: «If the `eol` attribute is unspecified for a file, its line endings in the working directory are determined by the `core.autocrlf` or `core.eol` configuration variable» ([git-scm.com, *gitattributes*](https://git-scm.com/docs/gitattributes), consultado el 2026-12-09). Con la regla escrita, el repositorio decide en dos niveles. A los archivos con `eol` les fija el fin de línea en todas las computadoras. A los que sólo cubre `* text=auto` les garantiza que se guardan con LF, pero la copia de trabajo sigue a cada máquina: «If `text` is set but neither of those variables is, the default is `eol=crlf` on Windows and `eol=lf` on all other platforms» (misma página). Por eso los archivos que tienen que llegar iguales a todas partes, como los guiones de Linux, llevan su `eol`. **Qué no es:** el `.editorconfig`, que leen los editores al guardar y que git no lee (`GEN` A.1, L2536-L2537); es opcional, porque el Plan no lo nombra.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | La computadora nueva compila con el SDK que dice el repositorio, o falla con un mensaje claro; los guiones llegan con LF | C3: en el compromiso, `global.json`, etiquetas y `.gitattributes`; `.editorconfig`, opcional. Variación de E4: con Windows en la estación, sin `.gitattributes` el guion llega con CRLF (EJ-N6.7) |
| E1, E2 | No aplica como escenario propio: su código compila con el SDK que fija este tema | — |
| E3, E5, E6 | No aplica: no compilan ni corren guiones del repositorio | — |
| E7 | No aplica: un cambio de SDK entra como cualquier cambio, por rama y PR ([U-N6.1](#u-n6-1)) | — |

En C1 hay diferencia: con la línea B, quien programa usa el SDK de `global.json`; con la línea C, además, el asistente de código corre dentro del entorno fijado y no instala versiones por su cuenta (criterio de esta guía). La versión no se cambia «porque el asistente la tenía».

#### 4. Ejemplos concretos

**El repositorio de guías como modelo.** Su raíz trae los dos archivos, y valen para todos sus ejemplos. El `global.json`, completo:

```json
{
  "sdk": {
    "version": "10.0.403",
    "rollForward": "latestPatch",
    "allowPrerelease": false
  }
}
```

Con `latestPatch`, según la fila citada de Microsoft Learn, acepta 10.0.403 o un parche más alto de la misma banda (10.0.4xx) y, si no encuentra ninguno, falla: un SDK 10.0.400 o 10.0.500 no le sirve. Esto lo dice la documentación; aquí no se corrió. `disable` es la opción para repositorios con archivos de bloqueo de paquetes (*lock files*: «set `rollForward` to `disable` so the SDK version and dependency graph stay in lockstep», Microsoft Learn, misma página); el repositorio de guías no los usa. Que `dotnet --version` da 10.0.403 con este archivo está capturado en EJ-N6.3, que corre con él (`EJ-N6.3/SALIDA.md`, §4, «Herramientas»); el SDK se usa en la guía 1, [T-N1.1.2](#t-n1-1-2)<!-- etapa 6 -->.

Un `.gitattributes` corto para el repositorio del caso, con las líneas de la raíz del repositorio de guías que lo componen (L4, L7, L25 a L28, L31, L34 y L35):

```gitattributes
# Regla general: git decide si es texto, lo guarda con LF y lo entrega
# con el fin de línea nativo de cada sistema (CRLF en Windows, LF en Linux).
* text=auto

# Visual Studio: la solución va con CRLF.
*.sln       text eol=crlf

# Guiones de Windows con CRLF; guiones de Linux con LF, aunque se clonen en Windows.
*.cmd       text eol=crlf
*.bat       text eol=crlf
*.ps1       text eol=crlf
*.sh        text eol=lf

# Lo que se copia a un contenedor Linux: LF siempre.
Dockerfile  text eol=lf

*.png       binary
*.jpg       binary
```

La línea de `*.sln` vale para los archivos de solución clásicos, como `Ejemplos/Ejemplos.sln` del repositorio de guías. Con el SDK 10, `dotnet new sln` crea un `.slnx` (salida de EJ-N1.1, paso 1.3), que este `.gitattributes` deja en `* text=auto`; el repositorio de guías no le suma una regla propia.

Una regla por extensión: git no expande llaves, y `*.{cmd,bat} text eol=crlf` deja esos archivos en LF sin avisar (`N5X/README.md:L17`, E5-7).

**EJ-N6.17 (E).** Demuestra que dos imágenes «de .NET 10» traen SDK distintos y compilan DLL distintas, y que un `global.json` versionado rechaza la que no corresponde. Precondiciones: Docker y la carpeta `N5X/e6-imagen-dev-vs-ci/` (`experimento.sh`, `fuente/` con `Hola.csproj` y `Program.cs`, `global.json.ci`). Resultado registrado (`N5X/salidas/E5-6-imagen-dev-vs-ci.txt`, completo):

```text
## 1. Sin global.json: cada imagen usa el SDK que trae
ci-1 → SDK 10.0.400 | sha256 7d4068f0767ac59e… | Hola desde .NET 10.0.11
ci-2 → SDK 10.0.400 | sha256 7d4068f0767ac59e… | Hola desde .NET 10.0.11
dev-1 → SDK 10.0.100-rc.2.25502.107 | sha256 facbe3a469f83790… | Hola desde .NET 10.0.0

## 2. Con global.json versionado en el repo (10.0.400, latestPatch, sin prerelease)
ci-3 → SDK 10.0.400 | sha256 7d4068f0767ac59e… | Hola desde .NET 10.0.11
dev-2 → SDK The command could not be loaded, possibly because: | FALLA: Requested SDK version: 10.0.400
```

Cómo se lee: sin `global.json`, la imagen de desarrollo compiló con una versión preliminar (`rc.2`) y salió otra DLL (otro `sha256`: el *hash*, una huella de 64 caracteres hexadecimales que cambia si cambia un solo byte del archivo); con el archivo, esa imagen no compila y el error nombra la versión pedida. La falla es lo bueno: avisa antes de que dos personas compilen distinto. Las versiones (10.0.400, `rc.2`) son las de aquella corrida, no las del repositorio de guías (10.0.403).

**EJ-N6.7 (E).** Demuestra qué le pasa a un repositorio sin `.gitattributes` clonado con la configuración típica de Windows (`core.autocrlf=true`) y montado en un contenedor Linux, y que la regla en el repositorio lo arregla. Precondiciones: Docker, `git` y `N5X/e3-clon-windows-en-linux/experimento.sh`; el guion simula la estación Windows con opciones de git de una sola orden (`experimento.sh:L2-L3`). Resultado registrado (`N5X/salidas/E5-3-clon-windows-en-linux.txt`, completo):

```text
## A. Sin .gitattributes: clon en 'Windows' (autocrlf=true), montado en Linux
$W/clon-a/build.sh: Bourne-Again shell script, ASCII text executable, with CRLF line terminators
-- git como root sobre archivos de otro UID:
fatal: detected dubious ownership in repository at '/w'
To add an exception for this directory, call:

-- con safe.directory declarado para /w:
 M build.sh
 M notas.txt
-- ejecutar el script:
bash: line 1: ./build.sh: Permission denied
exit=126
build.sh: line 2: set: pipefail^M: invalid option name
exit=2
/usr/bin/env: 'bash\r': No such file or directory
/usr/bin/env: use -[v]S to pass options in shebang lines
exit=127

## B. Con política en el repo: .gitattributes (eol=lf) + bit de ejecución registrado en git
100755 869db7b7bed87a278624fc00bddaa7c6f077ec77 0	build.sh
$W/clon-b/build.sh:  Bourne-Again shell script, ASCII text executable
$W/clon-b/notas.txt: ASCII text
status: []
build OK en Linux
```

Cómo se lee la parte A: el guion llegó con CRLF; git ve dos archivos «modificados» que nadie tocó (` M`); el guion no corre por falta de permiso de ejecución (código 126), y cuando se lo fuerza, el `\r` final rompe cada línea (`pipefail^M`, `'bash\r'`). El «dubious ownership» es otra falla: git, corriendo como root en el contenedor, no acepta un repositorio de otro usuario; se evita con `--user`, como en [T-N6.2.3](#t-n6-2-3). Parte B: con `.gitattributes` (`* text=auto eol=lf` y `*.sh text eol=lf`, `experimento.sh:L27-L33`) y el bit de ejecución registrado (`git update-index --chmod=+x build.sh`, L35), el mismo clon queda limpio. El `.gitattributes` de arriba usa `* text=auto` sin `eol=lf` general; lo que E5-3 prueba de él es la regla de `*.sh`. La combinación completa no se corrió: SIN VERIFICAR.

Dónde: `N5X/` = `Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/` del repositorio público Lab-Documentos, revisión `19fa5b9`; las dos salidas están en `N5X/salidas/`. El `global.json` y el `.gitattributes` de la raíz del repositorio de guías, en su revisión de la etapa 0 (`79d501f`).

#### 5. Preguntas guía

- ¿Qué archivo del repositorio dice con qué SDK se compila, y qué tiene que ver tu compañero si no tiene ese SDK?
  *Pista:* parte 2, el primer bloque; parte 4, el `global.json` con `latestPatch` y el error de EJ-N6.17.
- ¿Qué cambia si tu compañero usa Windows? ¿Qué archivo lo resuelve sin que él toque su configuración?
  *Pista:* parte 2, el tercer bloque, y la parte A de EJ-N6.7 en la parte 4.
- Te pasan un `global.json` con `"rollForward": "latestMajor"`. ¿Fija el SDK? ¿Qué le preguntarías al autor?
  *Pista:* parte 4, el párrafo que sigue al `global.json`, y el campo `rollForward` del anexo.
- ¿Cuándo no aplica? Un `global.json` no hace falta en un experimento suelto que sólo vos vas a compilar; en el repositorio del caso, que compilan otros, siempre aplica.
  *Pista:* parte 1, las tres decisiones que viajan con el clon, y la primera fila de la parte 6.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Sin `global.json`: «cada uno con el SDK que tenga» | `global.json` con versión completa, `rollForward` elegido a propósito y `allowPrerelease: false` |
| `image: postgis/postgis:latest` | `image: postgis/postgis:18-3.7` |
| «Configurá `core.autocrlf` en tu máquina» | La regla está en `.gitattributes` y viaja con el clon; lo que tiene que llegar igual a todas partes lleva su `eol` |
| `*.{cmd,bat} text eol=crlf` | Una línea por extensión |

**Antipatrones.** Pedirle a cada persona que configure git a mano; desactivar el error del SDK borrando el `global.json`; escribir `10.0` en `version` («Doesn't support version numbers like 10, 10.0, or 10.0.x», Microsoft Learn); creer que `global.json` fija la imagen o el runtime.

**Puntos clave.**
- `global.json` fija el SDK; si falta, falla en vez de compilar distinto.
- La etiqueta con versión fija qué programa trae la imagen; `latest`, no.
- `.gitattributes` fija el fin de línea de los archivos con `eol` en todas las computadoras; al resto lo guarda con LF y lo entrega según cada máquina.
- La promesa es «mismo SDK», no «misma imagen».

#### 7. Anexo

Preguntas para completar el `global.json` de la parte 4 (son de `GEN` A.3, L2607):

| Campo | Pregunta que lo completa |
| --- | --- |
| `version` | ¿Qué SDK exacto usa el equipo y trae la imagen de compilación? |
| `rollForward` | ¿Hay archivos de bloqueo de paquetes? Si hay, `disable`; si no, ¿qué parches se aceptan? |
| `allowPrerelease` | ¿Alguien puede compilar con una versión preliminar? En el caso, no |

Plantilla comentada de `.gitattributes` (preguntas de `GEN` A.2, L2580):

| Campo | Pregunta que lo completa |
| --- | --- |
| `* text=auto` | ¿Git decide solo qué es texto? |
| `*.sh text eol=lf` | ¿Qué archivos corre Linux, aunque se clonen en Windows? |
| `*.cmd text eol=crlf` | ¿Qué archivos exige Windows con CRLF? |
| `*.png binary` | ¿Qué binarios podría confundir git con texto? |

**Lista de verificación.**
- [ ] `global.json` en la raíz, con versión completa y `rollForward` elegido.
- [ ] Toda imagen nombrada con la etiqueta con versión más específica que publica su publicador; ninguna `latest`.
- [ ] `.gitattributes` en la raíz, una regla por extensión, con `*.sh` en LF.
- [ ] Al agregar `.gitattributes` a un repositorio que ya existe, un commit aparte con `git add --renormalize .` (`GEN` A.2, L2603).

**Fuentes.**
- Microsoft Learn: [*global.json overview*](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json); git-scm.com: [*gitattributes*](https://git-scm.com/docs/gitattributes). Consultadas el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`) y `Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/` (`N5X/`), con `e3-clon-windows-en-linux/`, `e6-imagen-dev-vs-ci/` y sus salidas en `salidas/`.
- Repositorio de guías: `global.json` y `.gitattributes` de la raíz, revisión `79d501f`.

<a id="t-n6-3-3"></a>
### T-N6.3.3 Devcontainer (opcional)

Marca PPS: opcional · Escenarios: E4 · Ejemplos: EJ-N6.8 (E, contraejemplo; configuración sin corrida)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué es un contenedor de desarrollo, qué capas fija y cuáles no, y cómo reconocer uno que no conviene copiar.

**Qué se necesita.** [T-N6.3.1](#t-n6-3-1) y [T-N6.3.2](#t-n6-3-2).

Un editor puede trabajar «dentro» de un contenedor: el código se edita en la computadora, pero se compila y depura con las herramientas de la imagen. Suena a solución total, y no lo es. El Plan de Trabajo de la PPS nombra para el entorno Visual Studio Code, Git y un «motor de contenedores de licencia permitida», no un contenedor de desarrollo; por eso el tema es opcional. Sirve para saber evaluarlo cuando alguien lo propone.

#### 2. Definición

**¿Cómo uso el SDK y el depurador de una imagen sin instalarlos en mi computadora, con la receta guardada en el repositorio?**

**Respuesta: con un devcontainer, un contenedor de desarrollo definido por un archivo `devcontainer.json` del repositorio.**

Resuelve no instalar el SDK en la computadora: el editor o una CLI se conectan al contenedor «para editar, compilar y depurar»<!-- etapa 6: GEN:L1356 -->. La especificación es abierta: «An open specification for enriching containers with development specific content and settings» ([containers.dev](https://containers.dev/), consultado el 2026-12-09). **Qué no es:** la imagen de la aplicación ([U-N6.4](#u-n6-4)), que corre el sistema sin SDK; el devcontainer es para quien programa.

**¿Qué sigue sin fijar aunque todo el equipo trabaje dentro del mismo contenedor de desarrollo?**

**Respuesta: los bytes del código, los paquetes, el proceso de build de quien no lo usa y la procedencia. Lo que fija depende de cómo nombra la imagen: con digest, la capa 4 y el SDK que trae; con etiqueta con versión, el SDK; con etiqueta flotante (`sdk:10.0`), nada estable.**

Lo dice la guía de entorno: «La 4 y la parte de la 2 que trae la imagen, **sólo** por digest […]. Quedan abiertas la 1, la 3, la 5 para las estaciones que no lo usan, y la 6»; un `.cs` en cp1252 «falla igual adentro»<!-- etapa 6: GEN:L1531 -->. **Qué no es:** la solución a todo. La señal de alarma es «una regla que sólo se cumple "si usás el devcontainer"»<!-- etapa 6: GEN:L1540 -->: lo que tiene que ser idéntico lo declara el repositorio (`global.json`, `.gitattributes`), con o sin contenedor.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | Una forma opcional de compilar en la computadora nueva sin instalar el SDK; la demostración de E4 no lo necesita | C3: fuera del compromiso. Variación de E4: en una estación Windows, el devcontainer no reemplaza a `.gitattributes` |
| E1, E2 | No aplica como escenario propio: el código de E1 y E2 compila igual con o sin devcontainer | — |
| E3, E5, E6, E7 | No aplica: no compilan el repositorio | — |

En C1, con la línea C, el asistente de código corre dentro del entorno fijado (criterio de esta guía): si el equipo usa devcontainer, el asistente trabaja en él y no instala versiones por su cuenta.

#### 4. Ejemplos concretos

**EJ-N6.8 (E, contraejemplo de alcance).** Demuestra cómo un devcontainer real puede fijar menos de lo que parece y pedir más de lo que el caso necesita. Es configuración: se lee, no se corre, y nada de esta sección se presenta como su salida. Precondiciones para leerlo: la carpeta `.devcontainer/` del repositorio público Lab-E2E.WebBlazor (`devcontainer.json`, `Dockerfile`, `dev.sh`), revisión `1f02f40`. Lo que se observa, línea por línea:

- **Otro alcance.** Es un entorno para compilar una aplicación MAUI de Android e instalarla en un teléfono conectado por USB (`devcontainer.json:L2`, `dev.sh:L3`). El caso de estudio no usa MAUI en este complemento.
- **Más privilegios.** Corre con `--privileged` (`devcontainer.json:L6`) y monta los dispositivos USB del anfitrión (`L11`): el contenedor ve el hardware de la computadora.
- **Etiqueta flotante.** La imagen base es `mcr.microsoft.com/dotnet/sdk:10.0` (`Dockerfile:L9`): cualquier SDK 10.0.x que esa etiqueta tenga el día de la construcción.
- **Paquetes sin versión.** El JDK y las herramientas se instalan con `apt-get install` sin número (`Dockerfile:L17-L22`).
- **Sin archivos de capa 1 y 2.** El repositorio no tiene `global.json` ni `.gitattributes` en la raíz (`git ls-tree origin/main`, 2026-12-09): ninguna regla de [T-N6.3.2](#t-n6-3-2) se cumple fuera del contenedor, y adentro el SDK lo decide la etiqueta.

Resultado esperado de la lectura: poder decir que, con una etiqueta flotante y sin digest, no fija nada estable (la capa 4 y el SDK los decide el día de la construcción), y que tampoco cubre las capas 1 y 3. No se corre: pide modo privilegiado, un teléfono por USB y una imagen fuera de las fijadas por estas guías.

#### 5. Preguntas guía

- Te proponen un devcontainer para el caso. ¿Qué capas fija, y qué archivo tiene que seguir en el repositorio aunque lo adopten?
  *Pista:* parte 2, el segundo bloque, y la primera fila de la parte 6.
- Leé un `devcontainer.json`: ¿con qué etiqueta baja la imagen, y la acompaña un `global.json`?
  *Pista:* parte 4, la etiqueta flotante y los archivos de capa 1 y 2 de EJ-N6.8.
- ¿Cuándo no aplica? Cuando la regla del equipo sólo se cumpliría «si usás el devcontainer»<!-- etapa 6: GEN:L1540 -->, o cuando pide privilegios o hardware que el caso no necesita.
  *Pista:* parte 2, el «qué no es» del segundo bloque, y los privilegios de EJ-N6.8 en la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `"image": "mcr.microsoft.com/dotnet/sdk:10.0"` y nada más | Etiqueta con versión completa (`sdk:10.0.403`) y `global.json` en el repositorio |
| `--privileged` «por si acaso» | Sin privilegios, salvo una necesidad escrita (criterio de esta guía) |
| «Si no usás el devcontainer, no compila» | Compila igual con o sin él: lo idéntico lo declara el repositorio |

**Antipatrones.** Usar el devcontainer como única fuente de verdad del SDK; copiar uno pensado para otro proyecto; correrlo como root sobre el repositorio montado (git lo rechaza: «dubious ownership», EJ-N6.7 en [T-N6.3.2](#t-n6-3-2)).

**Puntos clave.**
- Un devcontainer es un contenedor de desarrollo definido por `devcontainer.json`.
- Con digest fija la capa 4 y el SDK que trae la imagen; con etiqueta con versión, el SDK; con etiqueta flotante, nada estable. Nunca los bytes ni los paquetes.
- En el caso es opcional: el Plan no lo pide.
- Lo que tiene que ser idéntico vive en el repositorio, no en el contenedor.

#### 7. Anexo

Plantilla comentada de un `devcontainer.json` mínimo para el caso. Es ILUSTRATIVO: no se corrió en estas guías y no hay salida que la respalde.

```jsonc
{
  // ¿Qué nombre ve el editor?
  "name": "caso-de-estudio",
  // ¿Qué imagen, con etiqueta con versión? Coincide con global.json.
  "image": "mcr.microsoft.com/dotnet/sdk:10.0.403",
  // ¿Qué se corre una vez creado? Comprueba el SDK que manda global.json.
  "postCreateCommand": "dotnet --version"
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `image` | ¿Qué etiqueta con versión, y coincide con la de `global.json`? |
| `postCreateCommand` | ¿Qué orden muestra que el entorno es el declarado? |
| `runArgs` | ¿Hace falta algún privilegio? En el caso, no |

**Lista de verificación.**
- [ ] La imagen va con etiqueta con versión (o digest, [T-N6.3.4](#t-n6-3-4)).
- [ ] `global.json` y `.gitattributes` siguen en el repositorio.
- [ ] Sin `--privileged` ni dispositivos del anfitrión.
- [ ] El repositorio compila también sin el devcontainer.

**Fuentes.**
- [containers.dev](https://containers.dev/), consultada el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`).
- Lab-E2E.WebBlazor (repositorio público), revisión `1f02f40`: `.devcontainer/` (`devcontainer.json`, `Dockerfile`, `dev.sh`).

<a id="t-n6-3-4"></a>
### T-N6.3.4 Etiqueta y digest (opcional)

Marca PPS: opcional · Escenarios: E4 · Ejemplos: EJ-N6.16 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** Por qué una etiqueta con versión no garantiza que la imagen no cambió, cómo se nombra una imagen por su contenido y cuándo vale la pena hacerlo.

**Qué se necesita.** La etiqueta con versión de [T-N6.3.2](#t-n6-3-2) e imagen y contenedor de [U-N6.2](#u-n6-2).

Una etiqueta es un nombre, y el publicador puede hacer que ese nombre apunte a otra imagen. Casi siempre lo hace para aplicar parches de seguridad al sistema operativo de la imagen, sin cambiar el SDK. Para desarrollar eso alcanza; para afirmar «es exactamente la misma imagen» no. Esta sección muestra la diferencia con una salida real y deja la decisión para cuando el sistema se publique.

#### 2. Definición

**¿Qué identificador de una imagen no cambia nunca, aunque el publicador vuelva a usar el mismo nombre?**

**Respuesta: el digest, el resumen criptográfico (`sha256:…`) del contenido de la imagen.**

Resuelve «misma imagen». Docker: «A Docker image digest is a unique, cryptographic identifier (SHA-256 hash) representing the content of a Docker image», y «Unlike tags, which can be reused or changed, a digest is immutable» ([docs.docker.com, *Image digests*](https://docs.docker.com/dhi/core-concepts/digests/), consultado el 2026-12-09). **Qué no es:** una etiqueta con versión: `sdk:8.0.425` «garantiza la versión de .NET, pero se rehace ante cambios de la base»<!-- etapa 6: GEN:L1537 -->.

**¿Qué se pierde al nombrar la imagen por su contenido?**

**Respuesta: los parches automáticos: el digest no se mueve, y por eso tampoco recibe las correcciones que el publicador suma a la etiqueta.**

Resuelve cuándo usarlo. El laboratorio lo resume: «El digest no se mueve y por eso tampoco recibe esos parches» (`N5X/README.md:L12`). La guía de entorno lo pide en «toda imagen que el repo nombra para construir lo publicado», con un bot que proponga el digest nuevo<!-- etapa 6: GEN:L1534 -->, y para desarrollar dice que «alcanza "mismo SDK"»<!-- etapa 6: GEN:L1549 -->. **Qué no es:** lo que el practicante necesita para desarrollar el caso. Si la instalación en el organismo cuenta como «lo publicado» depende del entorno de destino, que el Plan de Trabajo de la PPS deja «a confirmar»: hasta entonces, opcional.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | Si el organismo pide «la misma imagen» que se probó, el digest la identifica | C3: el compromiso usa etiqueta con versión; el digest va en lo opcional (`X`). Sin diferencia por sistema operativo |
| E1, E2 | No aplica: su código no cambia con la forma de nombrar la imagen | — |
| E3, E5, E6, E7 | No aplica: no nombran imágenes | — |

En C1 no hay diferencia entre las líneas B y C.

#### 4. Ejemplos concretos

**EJ-N6.16 (E).** Demuestra que una etiqueta, aun la «fija», apunta hoy a otro contenido que la copia bajada antes: mismo SDK, otro sistema operativo. Precondiciones: Docker con `buildx` (el complemento de construcción de Docker; aquí se usa su orden `imagetools inspect`, que lee el registro sin bajar la imagen) y `N5X/e2-etiqueta-vs-digest/experimento.sh`. Las dos órdenes que leen el digest (`experimento.sh:L8-L9`):

```bash
# El digest de la imagen que bajaste
docker image inspect "$REPO:$TAG" --format '{{index .RepoDigests 0}}' | cut -d@ -f2
# El digest al que apunta hoy la etiqueta en el registro
docker buildx imagetools inspect "$REPO:$TAG" --format '{{.Manifest.Digest}}'
```

Resultado registrado (`N5X/salidas/E5-2-etiqueta-vs-digest.txt`, secciones 1, 2 y 4 completas; de la 3, las dos líneas de OpenSSL):

```text
## 1. ¿A qué contenido apunta la etiqueta?
mcr.microsoft.com/dotnet/sdk:8.0 en esta máquina (bajada antes) -> sha256:78235e09001f52b6592c458ac010775ebac6725422e80cd0c1650590f67b2743
mcr.microsoft.com/dotnet/sdk:8.0 hoy en el registro            -> sha256:ec9c0a0dc5f60adc2065762050638dd5ed5facfc53716d4580a42d86027c8e80
mcr.microsoft.com/dotnet/sdk:8.0.425 (etiqueta 'fija') hoy       -> sha256:ec9c0a0dc5f60adc2065762050638dd5ed5facfc53716d4580a42d86027c8e80
=> la etiqueta se MOVIÓ: mismo nombre, otro contenido

## 2. ¿Qué cambió? Versión de .NET declarada en la configuración de cada imagen
local : creada 2026-09-19T00:59:02.8596403Z DOTNET_RUNNING_IN_CONTAINER=true DOTNET_VERSION=8.0.31 ASPNET_VERSION=8.0.31 DOTNET_GENERATE_ASPNET_CERTIFICATE=false DOTNET_NOLOGO=true DOTNET_SDK_VERSION=8.0.425 DOTNET_USE_POLLING_FILE_WATCHER=true 
remota: creada 2026-10-06T05:00:22.051560164Z DOTNET_VERSION=8.0.31 ASPNET_VERSION=8.0.31 DOTNET_SDK_VERSION=8.0.425
...
local : openssl 3.0.20-1~deb12u2
remota: openssl 3.0.22-1~deb12u1
...
## 4. Uso en Dockerfile / devcontainer.json (la etiqueta queda como comentario legible; manda el digest)
FROM mcr.microsoft.com/dotnet/sdk:8.0@sha256:78235e09001f52b6592c458ac010775ebac6725422e80cd0c1650590f67b2743
```

Cómo se lee: la etiqueta `8.0` y la «fija» `8.0.425` apuntan hoy al mismo digest, distinto del que se había bajado; el SDK es el mismo (8.0.425), pero cambiaron OpenSSL, Perl, PCRE2, expat y tzdata (la sección 3 entera lista nueve paquetes). La forma `repo:etiqueta@sha256:…` deja la etiqueta como «referencia humana» y «manda el digest»<!-- etapa 6: GEN:L1407 -->. Las versiones (`sdk:8.0`, 8.0.425) son las de aquella corrida, de octubre de 2026; .NET 8 ya salió de soporte y el repositorio del caso usa el SDK 10.0.403 (`GEN` A.3, L2619).

Para el caso, la prueba propia la deja EJ-N6.6 ([T-N6.2.2](#t-n6-2-2)): su `SALIDA.md` registra que `postgis/postgis:18-3.7` se corrió con el digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, de una imagen creada el 2026-12-07T16:54:38Z (`EJ-N6.6/SALIDA.md:L20`, `L131` y `L251`). Docker Hub da para esa etiqueta una última actualización el 2026-12-07T16:55:41Z (consultado el 2026-12-09), un minuto después de creada la imagen que bajó el ejemplo. Lo que sigue SIN VERIFICAR es si antes apuntaba a otro digest; eso lo dirá una corrida posterior que compare con este.

Dónde: `N5X/e2-etiqueta-vs-digest/` y `N5X/salidas/E5-2-etiqueta-vs-digest.txt`, en el repositorio público Lab-Documentos, revisión `19fa5b9`.

#### 5. Preguntas guía

- Tu compose dice `postgis/postgis:18-3.7` y el de tu compañero también. ¿Están usando la misma imagen? ¿Cómo lo comprobás?
  *Pista:* parte 2, el primer bloque; parte 4, la sección 1 de EJ-N6.16 y el digest que registra EJ-N6.6.
- Alguien fija todas las imágenes por digest y no las toca en cinco meses. ¿Qué gana y qué pierde?
  *Pista:* parte 2, el segundo bloque, y la última fila de la parte 6.
- ¿Cuándo no aplica? Para desarrollar el caso: con etiqueta con versión y `global.json` alcanza «mismo SDK»<!-- etapa 6: GEN:L1549 -->. Aplica cuando hay que entregar exactamente la imagen que se probó.
  *Pista:* parte 1, para qué alcanza la etiqueta con versión; parte 3, la fila E4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Usamos `8.0.425`, así que es la misma imagen» | «Es el mismo SDK; para la misma imagen, el digest» |
| Digest pegado sin etiqueta: `sdk@sha256:…` | `sdk:10.0.403@sha256:…`: se lee la versión y manda el digest |
| Digest fijado y olvidado | Digest con alguien o un bot que lo actualiza |

**Antipatrones.** Llamar «fija» a una etiqueta con versión; fijar por digest sin plan de actualización; exigir digest en el desarrollo, donde alcanza «mismo SDK».

**Puntos clave.**
- La etiqueta es un nombre que se mueve; el digest es el contenido y no se mueve.
- Una etiqueta con versión da «mismo SDK»; el digest, «misma imagen».
- El digest no recibe parches solo.
- En el caso es opcional hasta que el organismo confirme qué es «lo publicado».

#### 7. Anexo

Plantilla comentada de una línea de imagen por digest:

```dockerfile
# ¿Qué versión lee una persona? La etiqueta. ¿Qué contenido baja Docker? El digest.
FROM mcr.microsoft.com/dotnet/sdk:10.0.403@sha256:<digest leído con docker image inspect>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| La etiqueta | ¿Qué versión tiene que reconocer quien lee? |
| `@sha256:…` | ¿De qué corrida registrada sale este digest? |
| Quién lo actualiza | ¿Qué persona o qué bot propone el digest nuevo cuando hay parches? |

**Lista de verificación.**
- [ ] Cada digest sale de una corrida registrada, no de memoria.
- [ ] La etiqueta queda escrita junto al digest.
- [ ] Hay un responsable de actualizarlo.
- [ ] Está decidido, por escrito, si la imagen es «lo publicado».

**Fuentes.**
- docs.docker.com: [*Image digests*](https://docs.docker.com/dhi/core-concepts/digests/), consultada el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`) y `Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/` (`N5X/`), con `e2-etiqueta-vs-digest/` y su salida en `salidas/`.
- Repositorio de guías: `Ejemplos/Complementos/Entorno/EJ-N6.6/SALIDA.md`, §1 (el digest de `postgis/postgis:18-3.7`).
