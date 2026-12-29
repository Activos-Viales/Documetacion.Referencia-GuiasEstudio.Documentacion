<a id="u-n1-1"></a>
## U-N1.1 Solución, proyecto, referencia y paquete

Marca PPS: esencial

**Qué es.** El caso de estudio va a repartir su código en varios proyectos, y lo van a compilar varias personas en varias computadoras. Esta unidad enseña lo mínimo para que uno de esos proyectos use lo que escribió otro, con qué versión de .NET compila todo el equipo, y qué C# aparece en cuanto el código se reparte. El paquete NuGet se nombra aquí, como vecino de la referencia, y se evalúa en [T-N1.7.3](#t-n1-7-3).

**Para quién.** El practicante que va a armar el esqueleto del caso (escenario E1, contexto C3; los escenarios E1 a E7 y los contextos C1 a C5 están en el [marco de referencia](#mr-escenarios)<!-- etapa 6 -->), con C# básico y sin experiencia previa en soluciones de varios proyectos.

**Qué deja.** Fijar el SDK del repositorio con `global.json`, crear una solución con dos proyectos, unirlos con una referencia y explicar, con la salida del compilador, por qué el `using` solo no alcanza. Se comprueba reproduciendo EJ-N1.1 (su `SALIDA.md`, con la falla provocada) y respondiendo la pregunta de identificación de [T-N1.1.2](#t-n1-1-2) (temario de las guías)<!-- etapa 6: ART §5.1.2 -->.

**Qué hay que saber antes.** [U-N1.0](#u-n1-0) (guía 1, «El C# que el proyecto exige»): clase, método y propiedad. Además, abrir una terminal y correr una orden: se da por sabido, porque ninguna unidad del temario lo enseña. Viene de la apertura de [U-N1.9](#u-n1-9), que mostró por qué conviene separar el código; esta unidad muestra con qué se separa.

**Temas.** [T-N1.1.1 Versión de la plataforma](#t-n1-1-1) · [T-N1.1.2 Solución, proyecto, referencia](#t-n1-1-2) · [T-N1.1.3 El C# de la arquitectura](#t-n1-1-3)

<a id="t-n1-1-1"></a>
### T-N1.1.1 Versión de la plataforma

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.1 (E, ver [T-N1.1.2](#t-n1-1-2): sólo el entorno, pasos 0 y 1.2)

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir la versión de .NET del proyecto por su soporte, y a fijar en un archivo la herramienta con la que compila todo el equipo.

**Qué se necesita.** Una terminal, y el SDK de .NET instalado o la imagen de contenedor del SDK (la orden `docker run` está en [T-N1.1.2, parte 4](#t-n1-1-2)).

El caso lo van a construir varias personas en varias computadoras, y al final alguien lo va a levantar en una que nunca lo tuvo (E4). Si cada uno compila con la versión que tiene instalada, el mismo código puede comportarse distinto y nadie sabe por qué. Dos decisiones lo evitan: qué versión de la plataforma usa el proyecto, elegida por cuánto tiempo recibe parches, y un archivo, `global.json`, que hace que todos compilen con la misma versión del SDK. Esta sección enseña las dos; la siguiente, [T-N1.1.2](#t-n1-1-2), arranca con ese archivo en la carpeta.

#### 2. Definición

El SDK (*software development kit*) es el conjunto de herramientas que crea, compila, prueba y ejecuta código .NET; se usa con una sola orden, `dotnet`, desde la terminal (la guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`, §1.1). El *runtime* es lo que ejecuta el programa ya compilado: «La línea `Version` del SDK es la de la herramienta que compila; la del `Host` es la del runtime que ejecuta» (`ARQ` §0.6). Un número de versión del SDK tiene la forma `x.y.znn`: «`x` is the major version. `y` is the minor version. `z` is the feature band. `nn` is the patch version» ([Microsoft Learn, *global.json overview*](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json)). En `10.0.403`, la versión mayor es 10, la menor 0, la banda de funciones (*feature band*) 4 y el parche 03.

**¿Qué versión de la plataforma conviene para un sistema que tiene que seguir recibiendo parches cuando la práctica termine, y hasta cuándo los recibe?**

**Respuesta: .NET 10, una versión LTS (soporte de largo plazo), con parches hasta el 14 de noviembre de 2028.**

Resuelve elegir por el soporte y no por el número. Microsoft publica dos tipos de versión: «LTS releases get free support and patches for three years. STS releases get free support and patches for two years», y «Even numbered releases are LTS releases». Su tabla dice de .NET 10: «November 11, 2025 | … | LTS | Active | November 14, 2028» ([.NET and .NET Core Support Policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core)). El Plan de Trabajo de la PPS fija lo mismo: «C# sobre .NET 10, versión de soporte extendido (seguridad hasta el 14/11/2028), de código abierto; migrar a la siguiente es mantenimiento» (Plan de Trabajo de la PPS, cuerpo, fila «Lenguaje y plataforma»). **Qué no es:** «la última versión». La última es .NET 11, y la misma tabla la da así: «.NET 11 | November 10, 2026 | 11.0.1 | December 8, 2026 | STS | Active | November 14, 2028». Termina el mismo día que .NET 10, así que la fecha sola no decide entre las dos. Desempatan tres cosas: .NET 10 es LTS y .NET 11 es STS; el Plan fija la 10 y trata el paso a la siguiente como mantenimiento; y todas las salidas de esta guía se capturaron con el SDK 10.0.403. Una versión posterior conviene cuando su soporte llega más lejos, y eso se mira en esa página, con la fecha de consulta (criterio de esta guía). .NET 8 y .NET 9 figuran en la misma página entre las versiones sin soporte, con fin el 10 de noviembre de 2026. Tampoco es el número de parche: la página da como último parche de .NET 10 el «10.0.16 | December 8, 2026», y los parches llegan dentro de la misma versión, sin cambiar de plataforma.

**¿Cómo se consigue que cada integrante compile con la misma herramienta, aunque tenga otras instaladas?**

**Respuesta: con un archivo `global.json` en la raíz del repositorio, que fija la versión del SDK.**

Resuelve que el resultado no dependa de la computadora: «The *global.json* file allows you to define which .NET SDK version is used when you run .NET CLI commands». La orden `dotnet` lo busca empezando por «the current working directory», y «searches up through ancestor directories» (*global.json overview*): vale para todo lo que se corra dentro de la carpeta del repositorio o debajo de ella. **Qué no es:** la versión para la que se compila el programa. Eso lo dice el `.csproj` de cada proyecto, con `<TargetFramework>net10.0</TargetFramework>` (salida de EJ-N1.1, paso 1.10b), y Microsoft separa las dos cosas: «Selecting the .NET SDK version is independent from specifying the runtime version a project targets» (misma página). Tampoco es una instalación: si el SDK pedido no está, `global.json` no lo descarga, y la orden falla (parte 4).

El artefacto que deja esta sección es un `global.json` en la raíz, con una versión de un SDK de .NET 10. Es el primer archivo de la carpeta de EJ-N1.1, y con él empieza la pregunta siguiente: ¿qué conjunto de archivos compila ese SDK de una vez? ([T-N1.1.2](#t-n1-1-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El esqueleto del alta del tramo compila con el SDK de `global.json` desde el primer `dotnet new` | C3: igual en el compromiso y en los Bloques 1 y 2 ([incrementos](#mr-incrementos)) |
| E2 | El bacheo se suma a la misma solución, con el mismo `global.json` | Ninguno |
| E4 | Es donde más se nota: en otra computadora, `dotnet` usa el SDK que pide `global.json` o falla si no lo encuentra; con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, el SDK viaja dentro del contenedor | Levantar todo desde cero es del complemento de Entorno, [U-N6.5](#u-n6-5)<!-- etapa 6 --> |
| E7 | La versión se decide antes de escribir código y queda en el ADR de la estructura ([T-N1.7.2](#t-n1-7-2)) | C3: el Plan ya fija .NET 10 (Plan de Trabajo de la PPS, cuerpo, fila «Lenguaje y plataforma») |
| E3, E5, E6 | No aplica: QGIS (E3) no compila .NET; la aplicación de captura de E5 es de la guía 7, que declara su propio entorno; la revisión en oficina (E6) no decide versiones | — |

En C1 el archivo es el mismo con las dos [líneas](#mr-lineas): B, el método tradicional, y C, SDD. Con B, la versión es una decisión del equipo que queda en el ADR; con C, entra en la constitución como restricción, y el agente que genera código la respeta (criterio de esta guía, por analogía con la tabla de referencias del temario)<!-- etapa 6: ART §5.1.2, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N1.1 (E, ver [T-N1.1.2](#t-n1-1-2)).** Esta sección usa sólo el entorno de ese ejemplo: el `global.json` del repositorio de guías y lo que responde `dotnet`. Muestra qué SDK usa la orden en la carpeta del archivo; con un solo SDK instalado, no distingue si lo eligió el archivo. Precondiciones: el repositorio de guías clonado, y el SDK 10.0.403 instalado o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`.

El archivo, en la raíz del repositorio de guías (no se escribe a mano: se copia):

```json
{
  "sdk": {
    "version": "10.0.403",
    "rollForward": "latestPatch",
    "allowPrerelease": false
  }
}
```

- `version` lleva el número completo: el campo «Requires the full version number, such as 10.0.100» y «Doesn't support version numbers like 10, 10.0, or 10.0.x».
- `rollForward` dice qué se acepta si esa versión no está. Con `latestPatch`: «Uses the latest installed patch level that matches the requested major, minor, and feature band with a patch level that's greater than or equal to the specified value. If not found, fails». Es decir, 10.0.403 o un parche posterior de la banda 4, y nada más.
- `allowPrerelease` dice si se aceptan versiones preliminares: «Indicates whether the SDK resolver should consider prerelease versions». Si no se escribe, fuera de Visual Studio las acepta: «If you're **not** in Visual Studio, the default value is `true`»; por eso el archivo lo fija en `false` (las cuatro citas, *global.json overview*).

Resultado esperado, tal como salió en el contenedor (EJ-N1.1, corrida 2, pasos 0 y 1.2, 2026-12-09):

```text
$ dotnet --list-sdks
10.0.403 [/usr/share/dotnet/sdk]
$ dotnet --version
10.0.403
```

`--list-sdks` muestra los SDK instalados, y `--version`, el que va a usar la orden en esa carpeta: el que eligió `global.json`. En el contenedor hay uno solo, así que las dos líneas coinciden con el archivo o sin él: esta salida muestra qué SDK se usa, pero no prueba que lo haya elegido `global.json`. En una computadora con varios SDK, la segunda línea es la que importa. Cuando ningún SDK instalado cumple el archivo, `dotnet` no arranca. Con un `global.json` que pide 10.0.404 con `latestPatch`, en la imagen que tiene sólo 10.0.403, `dotnet --version` sale con 155 (`SALIDA.md`, corrida 3):

```text
$ dotnet --version
The command could not be loaded, possibly because:
  * You intended to execute a .NET application:
      The application '--version' does not exist or is not a managed .dll or .exe.
  * You intended to execute a .NET SDK command:
      A compatible .NET SDK was not found.

Requested SDK version: 10.0.404
global.json file: /tmp/ausente/global.json

Installed SDKs:

Install the [10.0.404] .NET SDK or update [/tmp/ausente/global.json] to match an installed SDK.
```

El aviso nombra la versión pedida y el archivo que la pide. `latestPatch` no acepta un parche anterior: 10.0.403 no cumple un pedido de 10.0.404. `dotnet new` falla igual; sin el archivo, la misma imagen da `10.0.403`. La lista de SDK que sigue a «Installed SDKs:» sale por la salida normal, y en la `SALIDA.md` aparece al final del aviso.

Para un repositorio propio se copia este archivo, o se crea con `dotnet new globaljson`. El laboratorio de `ARQ` lo hizo con `dotnet new globaljson --sdk-version "$(dotnet --version)" --roll-forward latestFeature`, que fija el SDK instalado y deja pasar bandas posteriores (`ARQ` §1.2, captura `L01-nueva-solucion.txt`, SDK 10.0.400). El repositorio de guías elige `latestPatch`, más estricto, porque sus salidas se capturaron con 10.0.403 (criterio de esta guía).

Dónde: `global.json` en la raíz del repositorio de guías (revisión `79d501f`); salida, `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md`, corridas 2 y 3 (revisión A CONSTRUIR: se fija al versionar la carpeta).

#### 5. Preguntas guía

- Un compañero dice «a mí me compila» y a vos no: ¿qué dos órdenes le pedís que corra en la raíz del repositorio, y qué tienen que mostrar?
  - *Pista:* el resultado esperado de [T-N1.1.1, parte 4](#t-n1-1-1) y el párrafo que lo sigue.
- Te pasan un repositorio con `"rollForward": "latestMajor"`: ¿qué SDK va a usar cada integrante, y qué queda fijo?
  - *Pista:* el campo `rollForward` en [T-N1.1.1, parte 4](#t-n1-1-1) y los antipatrones de la parte 6.
- ¿Qué página y qué fecha mirás antes de proponer pasar a otra versión de .NET?
  - *Pista:* la primera pregunta de [T-N1.1.1, parte 2](#t-n1-1-1) y su «Qué no es».
- ¿Cuándo no aplica? En un guion de una sola persona, que se corre una vez: «If you always want to use the latest SDK version that is installed on your machine, no *global.json* file is needed». En cuanto hay un segundo integrante o una integración continua, aplica: «In CI (continuous integration) scenarios, however, you typically want to specify an acceptable range for the SDK version» (*global.json overview*).
  - *Pista:* la fila E4 de [T-N1.1.1, parte 3](#t-n1-1-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Usamos .NET, la última» | «.NET 10, LTS, con soporte hasta el 14-11-2028, según la página de soporte consultada el 2026-12-09; .NET 11, STS, termina el mismo día, y el Plan y las salidas capturadas fijan la 10» |
| Sin `global.json`: cada uno compila con lo que tiene instalado | `global.json` en la raíz, con la versión completa y `rollForward` escrito |
| `"version": "10.0"` | `"version": "10.0.403"` |
| Cambiar `<TargetFramework>` para «usar otro SDK» | `TargetFramework` dice para qué runtime se compila; el SDK lo elige `global.json` |

**Antipatrones.** Dejar `global.json` en una subcarpeta y correr las órdenes desde la raíz: la búsqueda va hacia arriba, no hacia abajo. Usar `latestMajor` y creer que fija algo: acepta cualquier SDK igual o posterior. Elegir la versión por el número, sin la fecha de fin de soporte.

**Puntos clave.**
- La versión se elige por su soporte: .NET 10 es LTS, hasta el 14-11-2028. .NET 11 es STS y termina el mismo día; desempatan la línea LTS, el Plan y el SDK con que se capturaron las salidas.
- `global.json` fija el SDK que compila; el `.csproj` fija el runtime para el que se compila.
- `dotnet --version`, corrido en la carpeta del repositorio, dice qué SDK se está usando.
- Si el SDK pedido no está, la orden falla; el archivo no instala nada.

#### 7. Anexo

Plantilla comentada de `global.json` (el archivo admite comentarios: «Comments in *global.json* files are supported using JavaScript or C# style comments», *global.json overview*):

```jsonc
{
  "sdk": {
    // ¿Con qué SDK exacto se capturaron las salidas del repositorio? Número completo: mayor.menor.banda y parche.
    "version": "10.0.403",
    // ¿Qué se acepta si esa versión no está instalada? latestPatch: sólo parches posteriores de la misma banda.
    "rollForward": "latestPatch",
    // ¿Se aceptan versiones preliminares? En un repositorio de equipo, no.
    "allowPrerelease": false
  }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `version` | ¿Con qué SDK se capturaron las salidas que el repositorio promete? |
| `rollForward` | ¿Qué diferencia de versión aguanta el equipo sin volver a capturar? |
| `allowPrerelease` | ¿Alguien necesita probar una versión preliminar en este repositorio? |
| `errorMessage` (optativo, desde el SDK 10) | ¿Qué tiene que leer quien no tiene el SDK pedido? «Specifies a custom error message displayed when the SDK resolver can't find a compatible .NET SDK» (*global.json overview*). El repositorio de guías no lo usa |
| Dónde va el archivo | ¿Desde qué carpeta se corren las órdenes? En ésa o en una de arriba |

**Lista de verificación.**
- [ ] La versión elegida tiene soporte vigente, con la fecha de consulta de la página de Microsoft.
- [ ] `global.json` está en la raíz del repositorio, con la versión completa.
- [ ] `rollForward` está escrito, y el equipo sabe qué acepta.
- [ ] `dotnet --version`, corrido en la raíz, da la versión del archivo.

**Fuentes.** [.NET and .NET Core Support Policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core) (2026-12-09); [Microsoft Learn, *global.json overview*](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json) (2026-12-09); `ARQ` §0.6, §1.1 y §1.2, en [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (versión 2.5.0, revisión `19fa5b9`), con la captura `L01-nueva-solucion.txt` (revisión `203ebd7`); `global.json` y `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` del repositorio de guías.

<a id="t-n1-1-2"></a>
### T-N1.1.2 Solución, proyecto, referencia

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.1 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A unir dos proyectos de .NET para que uno use las clases del otro, y a leer el error cuando falta esa unión.

**Qué se necesita.** C# básico (clase, método, propiedad), una terminal y el SDK fijado en `global.json` ([T-N1.1.1](#t-n1-1-1)).

El código del caso no vive en un solo archivo: se reparte en proyectos, y un proyecto no ve las clases de otro por estar en la carpeta de al lado ni por llamarse parecido. Lo que lo deja verlas es una línea en su archivo de proyecto, y esa línea tiene dirección. Esta sección muestra esa línea, la falla que aparece sin ella y por qué escribir `using` no la reemplaza. Todo lo que viene después en la guía, empezando por la regla de dependencia ([T-N1.2.1](#t-n1-2-1)), se arma decidiendo hacia dónde apuntan esas líneas.

#### 2. Definición

**¿Qué conjunto de archivos compila .NET de una vez, y entrega como un único archivo de código compilado?**

**Respuesta: el proyecto, un archivo `.csproj` con el código de su carpeta.**

Resuelve qué se compila junto: `dotnet build` convierte cada proyecto en un ensamblado, un `.dll` (`ARQ` §1.1). **Qué no es:** una carpeta. Lo que hace un proyecto es su `.csproj`, que abarca «los archivos de código de su carpeta»; una carpeta vecina con su propio `.csproj` es otro proyecto, aunque esté en la misma solución (`ARQ` §1.1).

**¿Qué archivo junta varios proyectos para abrirlos, compilarlos y probarlos juntos?**

**Respuesta: la solución, que con el SDK 10 es un archivo `.slnx`.**

Resuelve trabajar con varios proyectos a la vez. **Qué no es:** un proyecto; «no compila nada por sí mismo» y no hace que un proyecto vea a otro (`ARQ` §1.1). `dotnet new sln` crea `.slnx` con el SDK 10.0.403 (salida de EJ-N1.1, corrida 1, paso 1.3).

**¿Qué le permite a un proyecto usar los tipos de otro?**

**Respuesta: una referencia de proyecto, la línea `<ProjectReference>` de su `.csproj`, que apunta en una sola dirección.**

Resuelve quién puede conocer a quién: el compilador deja usar los tipos públicos (las clases declaradas `public`, por ejemplo) del proyecto referenciado, «y nunca al revés» (`ARQ` §1.3)<!-- etapa 6: ARQ L166-L168 -->. **Qué no es:** el `using`. El espacio de nombres (`namespace Viales.Dominio;`) es sólo un nombre que agrupa clases y no crea ninguna dependencia (`ARQ` §1.1). Un `using` «enables you to use types defined in a namespace without specifying the fully qualified namespace» ([Microsoft Learn, *The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive)): acorta nombres que el proyecto ya ve, pero no agrega nada que no vea (`ARQ` §1.4). Tampoco es un paquete NuGet (`<PackageReference>`), que trae código de afuera de la solución y se evalúa en [T-N1.7.3](#t-n1-7-3).

```mermaid
flowchart LR
  C["Viales.Consola<br/>(console)"] -->|ProjectReference| D["Viales.Dominio<br/>(classlib)"]
```

La flecha dice que la consola puede usar `Tramo`; el dominio no sabe que la consola existe. Si se agrega también la flecha de vuelta, la orden que la agrega termina bien, pero `dotnet build` falla con `MSB4006`, un error de MSBuild, el motor que ordena la compilación: en la restauración, que corre antes de compilar, no puede decidir qué proyecto va primero (`ARQ` §1.5; captura `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L04-ciclo-compilar.txt` de Lab-Documentos, medido entre dos bibliotecas). El artefacto que deja esta sección, una solución con una flecha, es el que usa la pregunta siguiente: ¿hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base? ([T-N1.2.1](#t-n1-2-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El esqueleto del alta del tramo es una solución con varios proyectos unidos por referencias | C3: en [I0](#mr-incrementos) se entiende sin código; en I1 se construye ([incrementos](#mr-incrementos))<!-- etapa 6: ART §7 --> |
| E2 | El bacheo usa los mismos proyectos y las mismas flechas que E1 | Ninguno: no se agrega un proyecto |
| E3 | No aplica: la geometría se corrige desde QGIS, contra la base, sin tocar referencias | — |
| E4 | Las referencias viajan en los `.csproj` del repositorio: en otra computadora, `dotnet build` las sigue sin pasos a mano | Con el SDK de `global.json` ([T-N1.1.1](#t-n1-1-1)) |
| E5 | Fuera del compromiso: un cliente sin conexión que comparta tipos con la API se resuelve en [T-N1.6.3](#t-n1-6-3) | C2: cliente MAUI |
| E6 | No aplica: es revisión en oficina, sin una decisión de proyectos propia | — |
| E7 | Decidir si hace falta un segundo proyecto, antes de escribir código | Ver «¿Cuándo no aplica?» en la parte 5 |

En C1 no hay diferencia de contenido: con B o con C las referencias son las mismas. Con C, la tabla de referencias permitidas entra en la especificación como restricción (el temario de las guías)<!-- etapa 6: ART §5.1.2, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N1.1 (E).** Demuestra que una consola usa una clase de una biblioteca sólo si tiene la referencia, y que sin ella el `using` no compila. Precondiciones: el SDK de `global.json` (10.0.403) y una carpeta vacía con ese `global.json`; sin instalar el SDK, las mismas órdenes corren dentro de la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, con el `docker run` que trae la `SALIDA.md` del ejemplo. Los nombres `Viales.Dominio`, `Viales.Consola` y el tramo `RN-0001-A` de 12,5 km son ILUSTRATIVO: inventados para el ejemplo. El código `RN-0001-A` no sigue el formato del diccionario del caso (`Caso-De-Estudio.md` §4.3, por ejemplo `RN99990020`): este ejemplo es anterior al caso y sólo muestra la referencia; desde EJ-N1.11, el código de la guía usa el formato del diccionario.

Sin el SDK instalado, la corrida entera se reproduce con la orden de la `SALIDA.md`, desde la raíz del repositorio de guías, con el guion de la corrida 2 guardado como `ej-n1-1.sh` (está en la misma `SALIDA.md`, «El guion de la corrida 2»); el repositorio se monta sólo para leer (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -v "$PWD":/src:ro -w /tmp \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  mcr.microsoft.com/dotnet/sdk:10.0.403 \
  bash -c "$(cat ej-n1-1.sh)"
```

Paso a paso, con el SDK instalado:

```bash
dotnet --version                       # 10.0.403
dotnet new sln -n Viales               # crea Viales.slnx
dotnet new classlib -n Viales.Dominio -o src/Viales.Dominio --framework net10.0
dotnet new console  -n Viales.Consola -o src/Viales.Consola --framework net10.0
rm src/Viales.Dominio/Class1.cs        # la clase vacía que trae la plantilla
```

`classlib` y `console` son plantillas de `dotnet new`: una biblioteca de clases, que no se ejecuta sola, y una aplicación de consola, que sí. La biblioteca trae `Class1.cs`, una clase vacía que el ejemplo no usa, y se borra. Antes de seguir se escriben a mano dos archivos: `Tramo.cs` es nuevo, y `Program.cs` reemplaza el que trae la plantilla de consola.

```csharp
// src/Viales.Dominio/Tramo.cs — public: sin él, la consola no la ve aun con la referencia
namespace Viales.Dominio;

public class Tramo
{
    public string Codigo { get; }
    public double LongitudKm { get; }

    public Tramo(string codigo, double longitudKm)
    {
        Codigo = codigo;
        LongitudKm = longitudKm;
    }

    public string Describir() => $"Tramo {Codigo}: {LongitudKm} km";
}
```

```csharp
// src/Viales.Consola/Program.cs
using Viales.Dominio;

var tramo = new Tramo("RN-0001-A", 12.5);
Console.WriteLine(tramo.Describir());
```

`Program.cs` no tiene clase ni método `Main`: las plantillas de consola usan instrucciones de nivel superior, y `Console` se usa sin `using System;` porque el SDK agrega `using` globales implícitos ([*The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive)).

Con los dos archivos escritos, se suman los proyectos a la solución, se agrega la referencia y se compila:

```bash
dotnet sln add src/Viales.Dominio src/Viales.Consola
dotnet add src/Viales.Consola reference src/Viales.Dominio
dotnet build
dotnet run --project src/Viales.Consola --no-build
```

`dotnet add … reference` tiene un alias con el sustantivo primero, `dotnet reference add`, que Microsoft recomienda para guiones y documentación (`ARQ` §1.2)<!-- etapa 6: ARQ L164 -->.

Resultado esperado: `dotnet add … reference` escribe `<ProjectReference Include="..\Viales.Dominio\Viales.Dominio.csproj" />` en el `.csproj` de la consola; el build da `Build succeeded.` con 0 errores, `Viales.Dominio` se compila antes que `Viales.Consola`, y la corrida escribe `Tramo RN-0001-A: 12.5 km`. El separador decimal depende de la configuración regional: «By default, an interpolated string uses the current culture» ([Microsoft Learn, *String interpolation*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated)), así que en una computadora en español puede verse `12,5`.

**La falla provocada.** Si se quita la referencia y el `using` queda, el build falla con un error `CS` y código de salida 1 (el número que devuelve cada orden al terminar: 0 dice que terminó bien; los códigos `CS` son del compilador de C#). En la captura L03, con dos bibliotecas, salieron `CS0234` (el espacio de nombres «does not exist», porque `MyProject` existía en el proyecto que fallaba) y `CS0246` (el tipo «could not be found»); con el SDK 10.0.403 y los nombres de este ejemplo, el error es uno solo: `Program.cs(1,7): error CS0246: The type or namespace name 'Viales' could not be found (are you missing a using directive or an assembly reference?)` (salida capturada, EJ-N1.1, corrida 2, paso 1.10b). El número entre paréntesis del mensaje es (línea, columna): la línea 1 es el `using`, y lo que el compilador no encuentra es el espacio de nombres entero. La pista está al final: *assembly reference* (`ARQ` §1.4). Para quitarla, la orden lleva la ruta del `.csproj`:

```bash
dotnet remove src/Viales.Consola reference src/Viales.Dominio/Viales.Dominio.csproj
dotnet build src/Viales.Consola
```

⚠ **Trampa:** con la ruta de la carpeta, `dotnet remove … reference src/Viales.Dominio` responde «could not be found», **sale con código 0 y no quita nada**; el build siguiente compila y la falla no aparece. Se midió tres veces: con el SDK 10.0.400 (`L05-quitar-con-carpeta.txt`) y en las dos corridas de EJ-N1.1 con el 10.0.403 (paso 1.10a de la corrida 2). Leé el mensaje, no sólo el código de salida.

Dónde: `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` en el repositorio de guías (pasos, trampa y falla con el SDK 10.0.403, corrida 2 del 2026-12-09; revisión A CONSTRUIR: se fija al versionar la carpeta); captura L03 con dos bibliotecas, ciclo y trampa con la carpeta, `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/` de Lab-Documentos, `L03`, `L04` y `L05` (revisión `203ebd7`, SDK 10.0.400).

#### 5. Preguntas guía

- ¿Qué proyecto se compila primero, y cómo lo ves en la salida de `dotnet build`?
  - *Pista:* el resultado esperado de [T-N1.1.2, parte 4](#t-n1-1-2).
- Te pasan una solución que no compila con `CS0246` en una línea que usa un tipo de otro proyecto: ¿qué archivo abrís primero, y qué buscás en él?
  - *Pista:* «La falla provocada» de [T-N1.1.2, parte 4](#t-n1-1-2) y la tercera pregunta de la parte 2.
- ¿Por qué una orden que terminó con código 0 puede no haber hecho lo que pediste?
  - *Pista:* la «Trampa» de [T-N1.1.2, parte 4](#t-n1-1-2).
- ¿Cuándo no aplica? Cuando nada del código necesita estar protegido de otra parte: un prototipo o un guion con pocas reglas. Un segundo proyecto sólo impide lo que su referencia no permite; si no hay nada que impedir, no aporta (`ARQ` §1.6).
  - *Pista:* la fila E7 de [T-N1.1.2, parte 3](#t-n1-1-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Agregué el `using` y no anda: falta instalar algo» | «Falta la referencia: el `.csproj` de la consola no tiene `<ProjectReference>` al dominio» |
| «`dotnet remove` dio 0, ya la quité» | «Dio 0 pero dijo *could not be found*: `dotnet list … reference` muestra que sigue» |
| Los dos proyectos se referencian entre sí «para que se vean» | Una sola flecha, elegida a propósito |

**Antipatrones.** Creer que la carpeta vecina o el nombre del espacio de nombres alcanzan; confiar en el código de salida sin leer el mensaje; agregar la flecha de vuelta para «arreglar» un error y caer en `MSB4006`.

**Puntos clave.**
- El proyecto es lo que se compila; la solución sólo los junta.
- Un proyecto usa los tipos de otro sólo con una `<ProjectReference>`, y esa flecha tiene dirección.
- `using` acorta nombres; no da acceso.
- Para quitar una referencia, la ruta del `.csproj`; y siempre se lee el mensaje.

#### 7. Anexo

Plantilla comentada de la referencia, en el `.csproj` del proyecto que usa al otro:

```xml
<ItemGroup>
  <!-- ¿Qué proyecto necesita usar los tipos de cuál? Esta línea va en el que usa. -->
  <!-- ¿La flecha va hacia el centro (T-N1.2.1)? Si va al revés, no se agrega. -->
  <ProjectReference Include="..\Viales.Dominio\Viales.Dominio.csproj" />
</ItemGroup>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `Include` | ¿Cuál es la ruta, relativa a este `.csproj`, del `.csproj` al que se apunta? |
| El archivo donde va | ¿Cuál de los dos proyectos es el que usa? |

**Lista de verificación.**
- [ ] La solución lista los dos proyectos (`dotnet sln list`).
- [ ] `dotnet list <proyecto> reference` muestra la flecha en el sentido elegido, y sólo en ése.
- [ ] `dotnet build` da 0 errores y compila primero el proyecto referenciado.
- [ ] Sin la referencia (quitada con la ruta del `.csproj`), el mismo `using` no compila: el build sale con 1 y un error `CS`.

**Fuentes.** `ARQ` §1.1 a §1.6 ([hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`), con las capturas `L03`, `L04` y `L05` de `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/` (revisión `203ebd7`); [Microsoft Learn, *The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive) (2026-12-08); [Microsoft Learn, *String interpolation*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated) (2026-12-08); `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` del repositorio de guías.

<a id="t-n1-1-3"></a>
### T-N1.1.3 El C# de la arquitectura

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.12 (AC, ver [U-N1.4](#u-n1-4): aquí sólo se leen tres archivos y dos resultados de su salida) · EJ-N1.13 (cadena, ver [U-N1.5](#u-n1-5): aquí sólo se lee un método)

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer tres construcciones de C# que el código de la guía usa desde que se reparte en capas: la interfaz, el `record` y el constructor privado; y a leer un método que espera una respuesta con `async`, `await` y `Task<…>`.

**Qué se necesita.** El C# de [U-N1.0](#u-n1-0) (clase, método, propiedad, `new`) y el proyecto con su referencia de [T-N1.1.2](#t-n1-1-2).

La consola de EJ-N1.1 se escribe con una clase común. El dominio del tramo, no: pide decir qué se necesita sin decir cómo (una interfaz), que dos valores con los mismos datos cuenten como iguales (un `record`) y que un objeto sólo se pueda crear pasando por sus reglas (un constructor privado). Y el alta del tramo le pregunta cosas a la base, que tarda en contestar: el método espera con `await`. Esta sección enseña qué hace cada una en el lenguaje, sobre el código real del tramo. Por qué la arquitectura las usa lo dicen otras secciones: la interfaz, [T-N1.3.1](#t-n1-3-1); el `record` y el constructor privado, [U-N1.4](#u-n1-4); el caso de uso que espera, [U-N1.5](#u-n1-5).

#### 2. Definición

Esta sección no tiene una pregunta propia (el temario de las guías)<!-- etapa 6: ART §5.1.2 -->. Como en [T-N1.0.2](#t-n1-0-2), el material la construye concepto por concepto: una pregunta para cada uno de los cuatro rasgos que el inventario de [T-N1.0.1](#t-n1-0-1) manda aquí.

**¿Cómo declara una parte del código lo que necesita que otro haga, sin saber quién lo hace?**

**Respuesta: una interfaz declara qué tiene que saber hacer un tipo, sin decir cómo; la clase que la implementa pone el cómo.**

Resuelve que una parte del código pida algo sin depender de quién lo hace: «An interface defines a contract. Any `class`, `record`, or `struct` that implements that contract must provide an implementation of the members defined in the interface» ([Microsoft Learn, *interface keyword*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/interface)). `ARQ` la define como «Tipo de C# que declara métodos sin implementarlos» (`ARQ`, Anexo D, L2782). **Qué no es:** una clase con código. C# permite que una interfaz traiga un cuerpo («An interface can define a default implementation for a member», misma página), pero en esta guía ninguna lo usa. Tampoco es la «interfaz de usuario», la pantalla: comparten la palabra y nada más.

**¿Qué tipo hace que dos objetos con los mismos datos cuenten como iguales, sin escribir la comparación?**

**Respuesta: un `record` es un tipo cuyos objetos son iguales cuando guardan los mismos datos.**

Resuelve comparar valores por lo que dicen y no por dónde están en memoria. Microsoft lo contrapone a la clase: en una clase, «two objects are equal if they refer to the same object in memory»; en un `record`, «two objects are equal if they are of the same type and store the same values» ([Microsoft Learn, *Records*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/record)). **Qué no es:** una entidad, el objeto que tiene identidad propia aunque cambien sus datos (`ARQ` §3.1). Dos tramos con los mismos datos siguen siendo dos tramos, y la misma página lo advierte: «records and record structs aren't appropriate for use as entity types in Entity Framework Core». Tampoco es sinónimo de «no se puede cambiar»: «While records can be mutable, they're primarily intended for supporting immutable data models» (misma página).

**¿Cómo se impide crear un objeto con `new` sin pasar por el método que comprueba sus reglas?**

**Respuesta: un constructor `private` deja crear el objeto sólo desde adentro de su clase; desde afuera hay que pasar por un método `static` que lo crea.**

Resuelve que no haya un `new` que se saltee las reglas: «If a class has one or more private constructors and no public constructors, other classes (except nested classes) cannot create instances of this class», y se usa «when a method is called to obtain an instance of a class» ([Microsoft Learn, *Private Constructors*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/private-constructors)). **Qué no es:** el *setter* privado, `{ get; private set; }`, que deja leer la propiedad desde cualquier lugar y cambiarla sólo desde adentro (`ARQ` §3.1)<!-- etapa 6: ARQ L550 -->: uno cierra la creación y el otro la modificación. Tampoco es la regla: el constructor privado sólo cierra la puerta; la regla está en el método que crea, y es tema de [U-N1.4](#u-n1-4).

**¿Cómo espera un método una respuesta que tarda, como la de la base, sin dejar bloqueado el hilo que lo corre?**

**Respuesta: con `await` sobre una tarea (`Task`), dentro de un método marcado `async`.**

Resuelve que un servidor no se quede quieto mientras la base contesta. Microsoft lo dice así: cuando escribís programas de servidor, «you don't want to block threads that might be serving other requests». Una `Task` es un objeto «that represents the ongoing work»; `await` «provides a nonblocking way to start a task, then continue execution when the task completes»; y el modificador `async` en la firma «signals to the compiler that the method contains an `await` expression and contains asynchronous operations» ([Microsoft Learn, *Asynchronous programming*](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/)). `ARQ` lo define como «Forma de escribir operaciones que esperan sin bloquear el hilo» (Anexo D, L2739). **Qué no es:** hacer varias cosas a la vez. La misma página separa lo asincrónico de lo paralelo: preparar un desayuno «is a good example of asynchronous work that isn't parallel». En el código de la guía, cada `await` espera a que termine su tarea antes de seguir con la línea siguiente.

Las tres construcciones y la espera con `await` dejan el código del dominio del tramo listo para leer. La interfaz es la que usa la pregunta de [T-N1.3.1](#t-n1-3-1): ¿cómo guarda el dominio un tramo si no puede nombrar la base?

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El dominio del tramo usa las tres: `Tramo`, clase con constructor privado; `CodigoDeTramo`, `record` con constructor privado; `ITramoRepository`, interfaz (EJ-N1.12). El alta suma un `record` más, `AltaDeTramoCommand` (EJ-N1.13) | C3: en I1 sobre una entidad de ejemplo, en I2 sobre el tramo ([incrementos](#mr-incrementos)) |
| E2 | El bacheo es una clase con constructor privado y un `Crear`, como el tramo (EJ-N2.14) | Ninguno |
| E5 | Fuera del compromiso: los tipos que un cliente MAUI comparte con la API son del proyecto `Contracts` ([T-N1.6.3](#t-n1-6-3)) | C2: cliente MAUI |
| E3, E4, E6, E7 | No aplica: son construcciones del lenguaje, que no cambian según quién edite la geometría (E3), dónde se levante el sistema (E4), cómo se revise en oficina (E6) ni cómo se planifique antes del código (E7) | — |

En C1 no hay diferencia de contenido. Con C, el código lo propone un agente, y quien lo revisa tiene que reconocer estas tres construcciones para saber si el agente respetó la regla: un `new Tramo()` desde afuera, por ejemplo, no compila (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N1.12 (AC, ver [U-N1.4](#u-n1-4)).** El ejemplo se construye y se explica en U-N1.4; esta sección sólo lee tres de sus archivos y dos resultados de su salida. Precondiciones: ninguna para leer; para correrlo, las de U-N1.4. Los códigos y las progresivas son ILUSTRATIVO, con el formato del diccionario (`Caso-De-Estudio.md` §4.3).

Los nombres cambian respecto de EJ-N1.1. Desde EJ-N1.11, el código del caso usa el espacio de nombres `Tramos.<Capa>`, con las capas nombradas en inglés (`Domain`, `Application`, `Infrastructure`, `Contracts`, `WebAPI`), como los proyectos del laboratorio de `ARQ` (`MyProject.Domain`). La carpeta de cada proyecto lleva delante el id del ejemplo (`src/EJ-N1.12.Tramos.Domain/`), pero el espacio de nombres no lo lleva: es `Tramos.Domain`. Qué hace cada capa lo enseña [U-N1.6](#u-n1-6).

La interfaz, en el proyecto del dominio:

```csharp
namespace Tramos.Domain;

/// <summary>
/// Lo que el dominio necesita para guardar y buscar tramos, dicho sin nombrar la base: es un
/// puerto. La implementación vive en Infrastructure; en las pruebas, un repositorio falso.
/// Lo usa el caso de uso del alta (EJ-N1.13).
/// </summary>
public interface ITramoRepository
{
    Task<Tramo?> GetByIdAsync(Guid id, CancellationToken ct = default);

    Task<bool> ExistsByCodigoAsync(CodigoDeTramo codigo, CancellationToken ct = default);

    Task AddAsync(Tramo tramo, CancellationToken ct = default);
}
```

Los tres métodos no tienen cuerpo. Devuelven `Task<…>`: una tarea que termina más tarde con un tramo, o con nada (`Tramo?`), o con un sí o un no; quien la llama la espera con `await` (parte 2). El `CancellationToken` permite cancelar la espera, y `= default` lo hace optativo.

El `record`, con su constructor privado:

```csharp
namespace Tramos.Domain;

public sealed record CodigoDeTramo
{
    private static readonly string[] Prefijos = ["RN", "RH", "RI"];

    public string Valor { get; }

    public string Ruta => Valor[..6];

    // Constructor privado: un código sólo se obtiene con Crear, que comprueba el formato.
    private CodigoDeTramo(string valor) => Valor = valor;

    public static CodigoDeTramo Crear(string? valor)
    {
        if (string.IsNullOrWhiteSpace(valor))
            throw new DomainException("El código de tramo es obligatorio.");

        var limpio = valor.Trim().ToUpperInvariant();
        var formatoValido = limpio.Length == 10
            && Prefijos.Contains(limpio[..2])
            && limpio[2..].All(char.IsAsciiDigit);

        if (!formatoValido)
            throw new DomainException(
                $"El código de tramo «{valor}» no tiene el formato esperado: RN, RH o RI, "
                + "cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).");

        return new CodigoDeTramo(limpio);
    }

    public override string ToString() => Valor;
}
```

(Se omiten los comentarios `///` del archivo.) `sealed` impide que otra clase herede de ésta; `Valor[..6]` son los seis primeros caracteres. La prueba de EJ-N1.12 que compara dos códigos creados con `"RN99990020"` y `" rn99990020 "` espera que sean iguales:

```csharp
var uno = CodigoDeTramo.Crear("RN99990020");
var otro = CodigoDeTramo.Crear(" rn99990020 ");

Assert.That(otro, Is.EqualTo(uno));
```

Es una de las 21 pruebas del proyecto de pruebas del dominio que la salida de EJ-N1.12 da en verde (paso 2). Son dos objetos distintos, y son iguales porque guardan el mismo `Valor`.

La entidad, con el constructor privado (extracto de `Tramo.cs`):

```csharp
public class Tramo
{
    public Guid Id { get; private set; }
    // … las demás propiedades, todas con private set

    // Constructor privado: la única forma de crear un tramo es Crear, que hace cumplir las reglas.
    private Tramo() { }

    public static Tramo Crear(
        CodigoDeTramo? codigo,
        Superficie superficie,
        decimal progresivaOrigenKm,
        decimal progresivaDestinoKm)
    {
        // … las reglas; si se rompe una, lanza DomainException
        return new Tramo { Id = Guid.NewGuid(), Codigo = codigo, /* … */ };
    }
}
```

`Tramo` es una clase, no un `record`: lo identifica su `Id`. Su salida registra lo que pasa si otro proyecto intenta `new Tramo()`: `error CS1729: 'Tramo' does not contain a constructor that takes 0 arguments` (EJ-N1.12, paso 4). El mensaje no dice «privado»: desde otro ensamblado, el compilador informa que no hay un constructor sin argumentos que pueda usar.

**EJ-N1.13 (cadena, ver [U-N1.5](#u-n1-5)).** El caso de uso del alta, que se construye y se explica en U-N1.5, usa la interfaz con `await`. Esta sección sólo lee su método (extracto de `AltaDeTramoHandler.cs`, líneas 22 a 41, sin los comentarios):

```csharp
public async Task<Guid> Handle(AltaDeTramoCommand command, CancellationToken ct = default)
{
    var codigo = CodigoDeTramo.Crear(command.Codigo);

    if (!await _rutas.ExisteAsync(codigo.Ruta, ct))
        throw new DomainException($"La ruta {codigo.Ruta} no existe.");

    // … la otra regla del alta, también con await

    var tramo = Tramo.Crear(codigo, command.Superficie, command.ProgresivaOrigenKm, command.ProgresivaDestinoKm);
    await _repository.AddAsync(tramo, ct);

    await _unidadDeTrabajo.ConfirmarAsync(ct);
    return tramo.Id;
}
```

`async` en la firma es lo que permite escribir `await` adentro. En la línea 28, `await` espera la respuesta de `ExisteAsync`, que llega como `Task<bool>`, y el `if` usa el `bool` que trae la tarea. La firma promete `Task<Guid>`, y el `return` entrega `tramo.Id`, un `Guid`: quien llama a `Handle` recibe la tarea y obtiene el `Guid` con su propio `await`. Que este método compila lo registra la salida de EJ-N1.13 (paso 1, `dotnet build`, 0 errores).

Dónde: `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/` en el repositorio de guías, `src/EJ-N1.12.Tramos.Domain/ITramoRepository.cs`, `CodigoDeTramo.cs` y `Tramo.cs`, y `tests/EJ-N1.12.Tramos.Domain.Tests/CodigoDeTramoTests.cs` (revisión `aa7a889`); salida, `SALIDA.md` de esa carpeta, pasos 2 y 4 (2026-12-09). `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs`, líneas 22 a 40, y su `SALIDA.md`, paso 1 (revisión `aa7a889`).

#### 5. Preguntas guía

- En un archivo nuevo del dominio ves `public interface IBacheoRepository` con tres métodos sin cuerpo: ¿dónde buscás el código que de verdad guarda un bacheo?
  - *Pista:* el comentario de `ITramoRepository` en [T-N1.1.3, parte 4](#t-n1-1-3) y la interfaz de la parte 2.
- Dos objetos con el mismo `Valor` dan `true` al compararlos con `==`: ¿qué te dice eso de cómo está declarado su tipo?
  - *Pista:* el segundo bloque de [T-N1.1.3, parte 2](#t-n1-1-3) y la prueba de `CodigoDeTramo` en la parte 4.
- Te piden revisar un cambio que agrega `public Tramo() { }`: ¿qué camino abre, y qué regla deja de estar garantizada?
  - *Pista:* el tercer bloque de [T-N1.1.3, parte 2](#t-n1-1-3); las reglas de `Crear`, en [U-N1.4](#u-n1-4).
- ¿Cuándo no aplica? Cuando no hay nada que proteger ni nada que comparar por valor: una clase que sólo lleva datos de un lado a otro dentro de un mismo método no necesita constructor privado ni interfaz; se escribe como clase o `record` simple (criterio de esta guía).
  - *Pista:* las preguntas de la plantilla de [T-N1.1.3, parte 7](#t-n1-1-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `public record Tramo(...)` para la entidad | `public class Tramo` con `Id`; `record` sólo para valores como `CodigoDeTramo` |
| `public Tramo(...)` que cualquiera llama con `new` sin pasar por las reglas | `private Tramo()` y `public static Tramo Crear(...)` |
| Una interfaz con métodos que nombran la base (`SaveToPostgres`) | Una interfaz que dice qué se necesita (`AddAsync`), sin decir con qué |
| «CS1729: falta un constructor, agrego uno público» | «CS1729 desde otro proyecto: el constructor es privado a propósito; se usa `Crear`» |

**Antipatrones.** Usar `record` para todo «porque es más corto»; abrir el constructor para que compile una prueba; leer una interfaz y buscar en ella el código que ejecuta.

**Puntos clave.**
- Una interfaz dice qué; la clase que la implementa dice cómo.
- Un `record` es igual a otro si guarda los mismos datos; una entidad, no.
- Un constructor privado obliga a crear el objeto por su método `Crear`.
- `Task<…>` en una firma significa que la respuesta llega más tarde y se espera con `await`, que no bloquea el hilo; `await` sólo se escribe dentro de un método `async`.

#### 7. Anexo

Plantilla comentada de las tres construcciones, para reconocerlas en el código de la guía:

```csharp
// ¿Qué necesita esta capa, dicho sin nombrar quién lo hace? Una interfaz, sin cuerpo.
public interface I<Necesidad>
{
    Task<Resultado> <Verbo>Async(<Dato> dato, CancellationToken ct = default);
}

// ¿Dos objetos con los mismos datos son el mismo valor? Entonces, record.
public sealed record <Valor>
{
    // ¿Puede existir un valor que no cumpla su formato? Si no puede, constructor privado y Crear.
    private <Valor>(string valor) => Valor = valor;
    public static <Valor> Crear(string? valor) { /* comprueba y devuelve */ }
    public string Valor { get; }
}

// ¿Tiene identidad propia aunque cambien sus datos? Entonces, class con Id.
public class <Entidad>
{
    public Guid Id { get; private set; }
    private <Entidad>() { }
    public static <Entidad> Crear(/* … */) { /* reglas */ }
}
```

| Lugar | Pregunta que lo completa |
| --- | --- |
| `interface` | ¿Qué necesita esta parte del código, y quién se lo va a dar? |
| `record` o `class` | ¿Lo identifican sus datos o un `Id`? |
| Constructor `private` y `Crear` | ¿Hay alguna combinación de datos que no debería existir? |
| `Task<…>` | ¿La respuesta depende de algo que tarda, como la base? |

**Lista de verificación.**
- [ ] Cada interfaz del dominio declara métodos sin cuerpo y no nombra la base.
- [ ] Las entidades son clases con `Id`; los valores comparables por sus datos son `record`.
- [ ] Toda clase con reglas de creación tiene constructor privado y un `Crear`.
- [ ] Un `new` desde otro proyecto sobre una clase con constructor privado no compila.

**Fuentes.** [Microsoft Learn, *interface keyword*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/interface) (2026-12-09); [Microsoft Learn, *Records*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/record) (2026-12-09); [Microsoft Learn, *Private Constructors*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/private-constructors) (2026-12-09); [Microsoft Learn, *Asynchronous programming*](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/) (2026-12-09); `ARQ` §3.1 y Anexo D ([hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`); `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/` y `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`, con sus `SALIDA.md`, del repositorio de guías (revisión `aa7a889`).
