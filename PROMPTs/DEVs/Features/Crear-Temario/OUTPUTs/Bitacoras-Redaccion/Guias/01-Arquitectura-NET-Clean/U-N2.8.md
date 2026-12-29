<a id="u-n2-8"></a>
## U-N2.8 Herramientas de EF Core: la CLI `dotnet ef`, el *scaffold* y el registro del SQL

Marca PPS: esencial (T-N2.8.1: sin la herramienta no hay migración, y [U-N2.3](#u-n2-3) es esencial; T-N2.8.4: sin saber quién manda no se decide entre migrar y regenerar) · complementario (T-N2.8.5: el Plan no parte de una base existente) · opcional (T-N2.8.2 y T-N2.8.3)

**Qué es.** En [U-N2.3](#u-n2-3) corriste `dotnet ef migrations add` y `dotnet ef database update` casi como una receta. Esta unidad abre esa herramienta: qué programa es, de dónde sale su versión, por qué pide dos proyectos y qué hace cuando le das el equivocado. Después muestra dos usos que no generan esquema: leer una base que no creaste vos (el *scaffold*) y ver el SQL que EF Core manda cuando guardás. Las migraciones siguen siendo de [U-N2.3](#u-n2-3). Al final, la pregunta que las herramientas dejan abierta: ¿quién manda en el esquema, la clase o la base? Son tres estrategias (la clase primero, la de este proyecto; la base primero; y la base leída una vez, desde donde manda la clase), y la última pide una línea base para pasar una base existente a migraciones sin recrearla.

**Para quién.** El practicante que tiene que generar y aplicar la migración del tramo en su computadora y después en otra (escenarios E1 y E4), dentro del compromiso de la PPS (contexto C3). Con el desarrollo tradicional (B) o con SDD (C), contexto C1, el código es el mismo; cambia cómo se pide la evidencia (parte 3 de cada tema). Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia: [escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->.

**Qué deja.** Instalar `dotnet ef` desde el manifiesto del repositorio con la versión fija, generar una migración nombrando el proyecto que la guarda y el que arranca, leer una base existente con el *scaffold* y decir qué se pierde, y mostrar el SQL de un alta con y sin sus valores; decir quién manda en el esquema y seguir el otro lado cuando cambia, con una migración o con el *scaffold* regenerado; en complementario, llevar una base existente a migraciones con una línea base. Se comprueba reproduciendo los pasos 1, 3, 4, 6, 7, 8, 10 y 12 de EJ-N2.16 y los pasos 1 a 3 y 7 de EJ-N2.19 (en complementario, también los 4 a 8) contra su `SALIDA.md`, y con el punto 4 de la definición de terminado del Plan de Trabajo de la PPS: «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->. La parte que toca a esta unidad: la base se crea y se migra desde cero con una orden, sin pasos a mano.

**Qué hay que saber antes.**
- [U-N2.3](#u-n2-3) (esta guía, «Evolución versionada del esquema»): qué es una migración y su instantánea, y por qué el esquema no se crea desde el modelo.
- [U-N2.7](#u-n2-7) (esta guía): el `DbContext` registrado con `AddDbContext` ([T-N2.7.1](#t-n2-7-1)) y el seguimiento de cambios ([T-N2.7.2](#t-n2-7-2)), que decide qué SQL sale.
- [T-N2.2.1](#t-n2-2-1) (esta guía, «Proveedor de PostgreSQL»): `UseNpgsql` y la cadena de conexión `Tramos`.
- [U-N6.2](#u-n6-2)<!-- etapa 6 --> (complemento de Entorno, «Contenedores, imágenes, volúmenes»): levantar la base `postgis/postgis:18-3.7` en un contenedor.
- [T-N1.10.6](#t-n1-10-6)<!-- etapa 6 --> (guía 1, «Configuración y opciones»): una cadena de conexión que sale de una variable de entorno y no del repositorio.
- La clase parcial de C# (`partial`), que usa [T-N2.8.2](#t-n2-8-2): se da por sabida. Si no la conocés, allí se define en una frase.
- Los datos (zonas 1 y 2, rutas `RN9999`, `RN9998` y `RH0001`, el tramo `RN99990030`) se dan hechos en `Caso-De-Estudio.md`, §3.1. Son ILUSTRATIVOS.

**Temas.** [T-N2.8.1 La CLI `dotnet ef`](#t-n2-8-1) · [T-N2.8.2 El *scaffold*](#t-n2-8-2) · [T-N2.8.3 El registro del SQL](#t-n2-8-3) · [T-N2.8.4 Tres estrategias para el esquema](#t-n2-8-4) · [T-N2.8.5 De una base existente a migraciones: la línea base](#t-n2-8-5)

<a id="t-n2-8-1"></a>
### T-N2.8.1 La CLI `dotnet ef`

Marca PPS: esencial · Escenarios: E1, E4 · Ejemplos: EJ-N2.16 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A instalar la herramienta de EF Core con la versión que fija el repositorio, a decirle en qué proyecto están las migraciones y qué programa tiene que arrancar, y a leer sus errores cuando le das el proyecto equivocado.

**Qué se necesita.** La solución del paso de [U-N2.3](#u-n2-3) (la carpeta de EJ-N2.16 es una copia), el SDK de `global.json` (10.0.403) o su imagen, y una base PostgreSQL en un contenedor ([U-N6.2](#u-n6-2)<!-- etapa 6 -->).

`dotnet ef` no es parte del SDK: es una herramienta aparte, con su propia versión, que se instala. Si cada uno la instala a mano, cada computadora genera migraciones con una versión distinta. Por eso aquí se instala **local**, desde un archivo del repositorio que fija la versión: el que clona el repositorio corre una orden y tiene la misma. La herramienta, además, no lee tu código: lo compila y lo arranca para preguntarle al contexto cómo es el modelo y con qué base habla. Por eso pide dos proyectos, y la mayoría de sus errores salen de nombrar mal uno de ellos.

#### 2. Definición

Un término de apoyo: **tiempo de diseño** es cuando trabajás sobre el código (generás una migración, leés una base), a diferencia del **tiempo de ejecución**, cuando la aplicación atiende pedidos.

**¿Qué programa genera la migración, y de dónde sale su versión?**

**Respuesta: `dotnet ef`, la herramienta de línea de órdenes de EF Core, instalada como herramienta local desde el manifiesto del repositorio.**

Resuelve las tareas de tiempo de diseño: las herramientas «perform design-time development tasks. For example, they create migrations, apply migrations, and generate code for a model based on an existing database» ([Microsoft Learn, *EF Core tools reference (.NET CLI)*](https://learn.microsoft.com/en-us/ef/core/cli/dotnet)). Se puede instalar como herramienta global o local, y Microsoft dice que la mayoría elige la global: «Most developers prefer installing `dotnet ef` as a global tool» (misma página). La global queda en la computadora, con la versión que haya ese día. La local sale de un **manifiesto de herramientas**, el archivo `.config/dotnet-tools.json` del repositorio: para usarla, se restauran las dependencias de un proyecto que la declara «using a tool manifest file» (misma página). En EJ-N2.16, `dotnet tool restore` instaló la 10.0.12 del manifiesto aunque avisó que había una 11.0.1, y no la tomó (`SALIDA.md`, paso 1). Instalarla local, con la versión en el repositorio, es **criterio de esta guía**, no de Microsoft: así cada computadora genera las migraciones con la misma versión, y la que se clona en otra computadora (E4) tiene la misma que la tuya. **Qué no es:** lo que aplica las migraciones en producción. Para eso, Microsoft recomienda otra cosa: «For deployment automation, generate a migration bundle; use a reviewed SQL script when SQL approval or modification is required» ([*Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/)); es de [T-N2.3.2](#t-n2-3-2). Tampoco es el paquete `Microsoft.EntityFrameworkCore.Design`: el paquete va dentro de un proyecto; la herramienta es el programa que lo usa.

**¿Con qué proyecto arranca para leer el modelo, y en cuál escribe los archivos nuevos?**

**Respuesta: el proyecto de destino (`--project`), donde están el contexto y las migraciones, y el proyecto de inicio (`--startup-project`), el programa que arranca para leer el contexto configurado.**

Resuelve cómo se entera la herramienta de la cadena de conexión y del proveedor, que en Clean no están en el mismo proyecto que el contexto. Microsoft lo dice así: el proyecto de destino es «where the commands add or remove files»; el de inicio «is the one that the tools build and run. The tools have to execute application code at design time to get information about the project, such as the database connection string and the configuration of the model» ([*EF Core tools reference*](https://learn.microsoft.com/en-us/ef/core/cli/dotnet)). En el caso, el destino es Infrastructure, que tiene `TramosDbContext` y la carpeta `Persistence/Migrations`; el de inicio es la WebAPI, cuyo `Program.cs` llama a `AddInfrastructure` con la cadena `Tramos`, y que lleva el paquete `Design`: «Before you can use the tools on a specific project, you'll need to add the `Microsoft.EntityFrameworkCore.Design` package to it» (misma página). **Qué no es:** la referencia de proyecto ([T-N1.1.2](#t-n1-1-2)<!-- etapa 6 -->). La WebAPI referencia a Infrastructure para compilar; que sea el proyecto de inicio de la herramienta es otra cosa, y se dice en cada orden.

```mermaid
flowchart LR
  T["dotnet ef"] -->|"--startup-project: compila y arranca"| W["Tramos.WebAPI<br/>Program.cs + paquete Design"]
  W -->|"AddInfrastructure: contexto, proveedor y cadena"| I["Tramos.Infrastructure<br/>TramosDbContext"]
  T -->|"--project: escribe o borra"| M["Infrastructure/Persistence/Migrations"]
```

El artefacto que deja este tema, una migración generada desde el proyecto correcto, es el que usan los dos temas siguientes: ¿qué tiene la base después de aplicarla, leída desde afuera ([T-N2.8.2](#t-n2-8-2))?, y ¿qué SQL manda la aplicación sobre ese esquema ([T-N2.8.3](#t-n2-8-3))?

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Genera y aplica la migración del tramo en la computadora de quien desarrolla | C3: hace falta desde [I2](#mr-incrementos), cuando el tramo llega a la base |
| E2 | La misma herramienta genera la migración del bacheo; no cambia nada de lo que aquí se aprende | — |
| E3 · No aplica | QGIS no genera migraciones: escribe en la base que ellas crearon | — |
| E4 | En otra computadora, `dotnet tool restore` instala la misma versión, y `dotnet ef database update` crea la base desde cero (paso 7: `CREATE DATABASE tramos;`) | C3: es el cierre del compromiso; en producción, el script revisado o el *bundle* ([T-N2.3.2](#t-n2-3-2)) |
| E5, E6 · No aplica | La captura sin conexión y la revisión en oficina no generan migraciones | — |
| E7 | Antes de escribir código: anotar en la tarea qué proyecto guarda las migraciones y cuál arranca | C1: ver el párrafo de abajo |

En C1 la herramienta es la misma con B o con C. Con B, el practicante instala la CLI desde el manifiesto y genera la migración. Con C, una tarea de la especificación verifica que la versión del manifiesto sea la de EF Core, con la salida de `dotnet ef --version` como evidencia.

#### 4. Ejemplos concretos

**EJ-N2.16 (AC).** Demuestra la herramienta local con su versión en el repositorio, dos fallas por nombrar mal el proyecto, una migración vacía generada y quitada, y la base creada con la CLI. Precondiciones: el SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; red para el primer restore; una base `postgis/postgis:18-3.7`; dos variables de entorno, nunca en el repositorio: `ConnectionStrings__Tramos` (la de la aplicación, de `dotnet ef` y del *scaffold*) y `ConnectionStrings__TramosPruebas` (la de las pruebas). Resultado esperado: `dotnet ef --version` da 10.0.12; sin base, 62 pruebas en verde (36 en Domain, 8 en Application, 16 en Infrastructure y 2 en WebAPI); con base, 72. **Es una copia que crece:** la carpeta es EJ-N2.7 en el paso de [U-N2.3](#u-n2-3) (zona, ruta y tramo, el proveedor de PostgreSQL y la migración `Inicial`) con el prefijo `EJ-N2.16.` en los proyectos; suma sólo las pruebas del registro de [T-N2.8.3](#t-n2-8-3). Dónde: `Ejemplos/01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro/` del repo de guías, revisión `aa7a889`; la corrida, en su `SALIDA.md`, pasos 1 a 14, capturada el 2026-12-09 con el SDK 10.0.403, EF Core 10.0.12, Npgsql 10.0.3 y PostgreSQL 18.7 de la imagen `postgis/postgis:18-3.7` (su digest, en `SALIDA.md`, «Qué se corrió»).

Los dos contenedores, desde la raíz del repo (la orden de la base deja los datos en memoria: se borran al pararla). El usuario y la clave son los del contenedor de prueba, ILUSTRATIVOS (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n2-16-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n2-16-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# al terminar
docker stop ej-n2-16-pg
```

**El manifiesto,** en la raíz del repositorio. Es el archivo que fija la versión; se escribe a mano o lo escribe `dotnet tool install` (abajo):

```json
{
  "version": 1,
  "isRoot": true,
  "tools": {
    "dotnet-ef": {
      "version": "10.0.12",
      "commands": [
        "dotnet-ef"
      ],
      "rollForward": false
    }
  }
}
```

En un repositorio que todavía no lo tiene, las órdenes habituales son `dotnet new tool-manifest` y `dotnet tool install dotnet-ef --version 10.0.12`; en EJ-N2.16 el manifiesto ya estaba, así que esas dos órdenes no se corrieron y su salida queda SIN VERIFICAR.

**Paso 1: la herramienta, desde el manifiesto** (salida tal cual, `SALIDA.md`):

```text
$ dotnet tool restore
An issue was encountered verifying workloads. For more information, run "dotnet workload update".
Tool 'dotnet-ef' (version '10.0.12') was restored. Available commands: dotnet-ef

A newer version of tool 'dotnet-ef' is available (version '11.0.1'). Consider updating your manifest file.

Restore was successful.
[rc=0]

$ dotnet tool list --local
Package Id      Version      Commands       Manifest                       
---------------------------------------------------------------------------
dotnet-ef       10.0.12      dotnet-ef      /repo/.config/dotnet-tools.json

$ dotnet ef --version
Entity Framework Core .NET Command-line Tools
10.0.12
```

`[rc=…]` es el código de salida de cada orden (0: terminó bien). La primera línea, la de *workloads*, sale de la imagen del SDK y no cambia el resultado. El aviso de la 11.0.1 se lee y se deja: la versión del equipo la cambia un commit al manifiesto, no quien corre la orden. `dotnet tool list --local` dice de qué manifiesto salió.

**Pasos 3 y 4: dos fallas provocadas.** Sin decir el proyecto, desde la carpeta de la solución, que no tiene un `.csproj`:

```text
$ dotnet ef migrations list --no-build
No project was found. Change the current working directory or use the --project option.
[rc=1]
```

Con el proyecto de destino y sin el de inicio, la herramienta tomó como proyecto de inicio el mismo Infrastructure, que no tiene `Design`:

```text
$ dotnet ef migrations list --project src/EJ-N2.16.Tramos.Infrastructure --no-build
Your startup project 'Tramos.Infrastructure' doesn't reference Microsoft.EntityFrameworkCore.Design. This package is required for the Entity Framework Core Tools to work. Ensure your startup project is correct, install the package, and try again.
[rc=1]
```

El mensaje nombra `Tramos.Infrastructure`, el nombre del ensamblado (`AssemblyName` en el `.csproj`), no el de la carpeta. «Install the package» no es la salida: el paquete está bien donde está, en la WebAPI; lo que falta es decir cuál arranca. `--no-build` le dice a la herramienta que no compile, porque el paso 2 ya compiló.

**Paso 5: la orden correcta, con una trampa.** Con los dos proyectos, y con la base `tramos` todavía sin crear:

```text
$ dotnet ef migrations list --project src/EJ-N2.16.Tramos.Infrastructure --startup-project src/EJ-N2.16.Tramos.WebAPI --no-build
fail: Microsoft.EntityFrameworkCore.Database.Connection[20004]
      An error occurred using the connection to database 'tramos' on server 'tcp://localhost:5432'.
An error occurred using the connection to database 'tramos' on server 'tcp://localhost:5432'.
20261209052518_Inicial (Pending)
[rc=0]
```

⚠ **Trampa:** una línea `fail:` y código de salida 0. La herramienta no pudo conectarse a la base, y la lista sale igual, con `Inicial` marcada `(Pending)` (sin aplicar). Aquí es cierto porque la base `tramos` todavía no existe. Pero con la base inalcanzable la lista no prueba nada: la herramienta no pudo comprobar qué está aplicado. Leé el mensaje, no sólo el código.

**Paso 6: una migración sin cambios.** Con el modelo igual que la última migración, `has-pending-model-changes` dice «No changes have been made to the model since the last migration.» y `migrations add SinCambios` genera igual una migración, con `Up` y `Down` vacíos: la migración es la diferencia entre el modelo y la instantánea, y aquí no hay diferencia. `migrations remove` intentó preguntarle a la base si estaba aplicada, no pudo (vuelve la línea `fail:`) y la quitó igual. Aquí no había riesgo, porque la base no existía; pero con la base inalcanzable, `remove` no te protege de quitar una migración que ya está aplicada, y de otras bases, como la de un compañero, no sabe nada:

```text
$ dotnet ef migrations remove --project src/EJ-N2.16.Tramos.Infrastructure --startup-project src/EJ-N2.16.Tramos.WebAPI
Build started...
Build succeeded.
fail: Microsoft.EntityFrameworkCore.Database.Connection[20004]
      An error occurred using the connection to database 'tramos' on server 'tcp://localhost:5432'.
An error occurred using the connection to database 'tramos' on server 'tcp://localhost:5432'.
Removing migration '20261209095727_SinCambios'.
Reverting the model snapshot.
Done.
```

El número de adelante es la fecha y hora en que se generó la migración; por eso `Inicial` y `SinCambios` se ordenan solas. Después de `remove`, la instantánea no quedó idéntica: tres líneas cambiaron de forma, equivalentes (`b.ToTable("Rutas", (string)null);` en lugar de `b.ToTable("Rutas");`, lo mismo con `Zonas`, y `b.ToTable("Tramos", null, t =>` en lugar de `b.ToTable("Tramos", t =>`), medido con `diff` después de la corrida (`SALIDA.md`, «Medido después de la corrida»). Por eso, después de un `remove`, se mira `git diff` de la instantánea antes de confirmar.

**Paso 7: la base, creada y migrada.** `dotnet ef database update` crea la base si no existe y aplica `Inicial`; como la WebAPI registra los mensajes de EF Core, la herramienta muestra cada orden que manda (extracto; la salida entera, con las tres tablas y sus índices, está en el paso 7). Antes del `CREATE DATABASE`, el paso 7 trae `Build started...` y, por tercera vez, la línea `fail:` 20004: la herramienta intentó conectarse a `tramos`, que todavía no existía, y después mandó el `CREATE DATABASE`. Lo que dice si salió bien no es esa línea sino el resto: el `Done.` del final y, después, la lista sin `(Pending)`:

```text
...
info: Microsoft.EntityFrameworkCore.Database.Command[20101]
      Executed DbCommand (30ms) [Parameters=[], CommandType='Text', CommandTimeout='30']
      CREATE DATABASE tramos;
...
info: Microsoft.EntityFrameworkCore.Migrations[20402]
      Applying migration '20261209052518_Inicial'.
...
      INSERT INTO "__EFMigrationsHistory" ("MigrationId", "ProductVersion")
      VALUES ('20261209052518_Inicial', '10.0.12');
Done.
```

`__EFMigrationsHistory` es la tabla del historial ([T-N2.3.2](#t-n2-3-2)); `ProductVersion` guarda la versión de EF Core que aplicó la migración. Después, `migrations list` muestra `20261209052518_Inicial` sin `(Pending)`.

Las órdenes de los pasos 6 y 7, como las escribe el lector:

```bash
dotnet ef migrations add SinCambios --project src/EJ-N2.16.Tramos.Infrastructure \
  --startup-project src/EJ-N2.16.Tramos.WebAPI --output-dir Persistence/Migrations
dotnet ef migrations remove --project src/EJ-N2.16.Tramos.Infrastructure --startup-project src/EJ-N2.16.Tramos.WebAPI
dotnet ef database update --project src/EJ-N2.16.Tramos.Infrastructure --startup-project src/EJ-N2.16.Tramos.WebAPI
```

`--output-dir` es relativo al proyecto de destino; la referencia de Microsoft da `Migrations` como valor por omisión. Sin la opción no se corrió: dónde la habría puesto con esta instantánea queda SIN VERIFICAR, y por eso se escribe siempre.

#### 5. Preguntas guía

- ¿Qué pasa si corrés `dotnet ef` con otro proyecto de inicio, y cómo lo reconocés en el mensaje?
  - *Pista:* el segundo bloque de [T-N2.8.1, parte 2](#t-n2-8-1) y «Pasos 3 y 4: dos fallas provocadas» en la parte 4.
- Te pasan un repositorio en el que `dotnet ef --version` da 10.0.16 en una computadora y 10.0.12 en otra: ¿qué archivo mirás primero, y qué orden corrés?
  - *Pista:* el primer bloque de [T-N2.8.1, parte 2](#t-n2-8-1), «El manifiesto» y «Paso 1» en la parte 4.
- Una orden terminó con código 0 y una línea `fail:`: ¿qué hizo y qué no hizo?
  - *Pista:* «Paso 5: la orden correcta, con una trampa», en [T-N2.8.1, parte 4](#t-n2-8-1).
- ¿Por qué `migrations add` con el modelo sin cambios no da error, y qué te dice la migración vacía?
  - *Pista:* «Paso 6: una migración sin cambios», en [T-N2.8.1, parte 4](#t-n2-8-1).
- ¿Cuándo no aplica? Cuando el proyecto no usa migraciones: un prototipo con base en memoria, o un esquema que manda otro equipo y vos sólo leés ([T-N2.8.2](#t-n2-8-2)). En producción tampoco se corre `dotnet ef`: se aplica el script revisado o el *bundle* ([T-N2.3.2](#t-n2-3-2)).
  - *Pista:* la parte 3 de [T-N2.8.1](#t-n2-8-1) y [T-N2.3.2](#t-n2-3-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Instalá `dotnet-ef` global, la última» (Microsoft dice que es lo que prefiere la mayoría; aquí no alcanza) | «`dotnet tool restore`: la versión es la del manifiesto, 10.0.12» (criterio de esta guía: la misma versión en cada computadora, E4) |
| «Dice que instale `Design`: lo agrego a Infrastructure» | «Falta `--startup-project`: `Design` está en la WebAPI, que es la que arranca» |
| «`migrations list` dio 0, la base está al día» | «Dio 0 con `fail:` y `(Pending)`: la base no existe o no se alcanza» |
| El README dice «corré `dotnet ef migrations add`» sin proyectos | El README trae la orden completa, con `--project`, `--startup-project` y `--output-dir` |

**Antipatrones.** La herramienta global sin versión en un repositorio que comparten varias computadoras (criterio de esta guía); arreglar el error del paso 4 agregando `Design` al proyecto equivocado; confiar en el código de salida sin leer `fail:`; correr `migrations remove` con la base inalcanzable y dar por hecho que la migración no estaba aplicada (la quita igual, paso 6); confirmar la instantánea después de un `remove` sin mirar su `diff`; usar `database update` como forma de aplicar en producción.

**Puntos clave.**
- `dotnet ef` es una herramienta aparte del SDK; su versión vive en `.config/dotnet-tools.json` y se instala con `dotnet tool restore`.
- Pide dos proyectos: el de destino, donde escribe (Infrastructure), y el de inicio, que compila y arranca (la WebAPI, con `Design`).
- La migración es la diferencia contra la instantánea: sin cambios, sale vacía.
- `database update` crea la base desde cero en desarrollo; en producción manda [T-N2.3.2](#t-n2-3-2).

#### 7. Anexo

El manifiesto comentado (el JSON no admite comentarios: las preguntas van en la tabla):

| Campo | Pregunta que lo completa |
| --- | --- |
| Ubicación, `.config/dotnet-tools.json` en la raíz del repositorio | ¿Desde qué carpeta lo va a encontrar cualquier proyecto de la solución? |
| `tools."dotnet-ef".version` | ¿Qué versión de EF Core usa la solución (la de `Directory.Packages.props`), y la herramienta es la misma? |
| `commands` | ¿Con qué orden se llama? (`dotnet-ef`, que se usa como `dotnet ef`) |
| `isRoot`, `rollForward` | Se dejan como los escribe `dotnet tool install`. Qué cambia cada uno no se verificó en esta guía: SIN VERIFICAR |

La orden comentada, para el README de cada proyecto:

| Opción | Pregunta que la completa |
| --- | --- |
| `--project` | ¿Qué proyecto tiene el contexto y la carpeta de migraciones? |
| `--startup-project` | ¿Qué programa registra el contexto con su proveedor y su cadena, y tiene `Design`? |
| `--output-dir` (sólo `migrations add`) | ¿En qué carpeta del proyecto de destino está la instantánea? |
| La cadena de conexión | ¿De qué variable de entorno sale, para que nunca esté en el repositorio? |

**Lista de verificación.**
- [ ] El repositorio tiene `.config/dotnet-tools.json` con `dotnet-ef` en la misma versión que EF Core.
- [ ] `dotnet tool restore` y `dotnet ef --version` dan esa versión en una computadora recién clonada.
- [ ] Cada orden de `dotnet ef` del README lleva `--project` y `--startup-project`.
- [ ] El paquete `Design` está sólo en el proyecto de inicio, con `PrivateAssets="all"`: así el paquete queda en ese proyecto y no pasa a los proyectos que lo referencian (lo usa la herramienta, no la aplicación).
- [ ] Después de `migrations remove`, `git diff` de la instantánea está revisado.
- [ ] Se leyó cada línea `fail:`, aunque el código de salida sea 0.

**Fuentes.**
- Microsoft Learn, [*EF Core tools reference (.NET CLI)*](https://learn.microsoft.com/en-us/ef/core/cli/dotnet), consultada el 2026-12-09.
- Microsoft Learn, [*Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/), consultada el 2026-12-09.
- Microsoft Learn, [*NuGet PackageReference in project files*](https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files), «Controlling dependency assets» (`PrivateAssets`: «These assets will be consumed but won't flow to the parent project»), consultada el 2026-12-09.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro/` (`SALIDA.md`, 2026-12-09; revisión `aa7a889`) y `.config/dotnet-tools.json` de la raíz.

<a id="t-n2-8-2"></a>
### T-N2.8.2 El *scaffold*

Marca PPS: opcional · Escenarios: E3, E4 · Ejemplos: EJ-N2.16 (AC, con `SALIDA.md`; ver [T-N2.8.1](#t-n2-8-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A generar, desde una base que ya existe, un contexto y una clase por tabla, a compararlos con el modelo del proyecto para ver qué tiene la base, y a decir qué no vuelve y qué se pierde si lo regenerás.

**Qué se necesita.** La herramienta de [T-N2.8.1](#t-n2-8-1) y la base `tramos` migrada en el paso 7 de EJ-N2.16.

En el caso, la base no la toca sólo la aplicación: QGIS escribe directo en ella (E3), y otra persona puede agregar una columna o una restricción sin pasar por tus migraciones. Para saber qué tiene, EF Core puede leer el esquema y escribir el código que lo representa. Ese código no reemplaza al tuyo: en este proyecto el esquema lo manda la migración ([U-N2.3](#u-n2-3)). Sirve para comparar, y la comparación enseña también lo que la base no sabe del modelo.

#### 2. Definición

Un término de apoyo: una **clase parcial** (`partial class`) es una clase de C# escrita en más de un archivo; el compilador junta las partes.

**¿Cómo sé qué tiene una base que no creé yo, sin abrir tabla por tabla?**

**Respuesta: con el *scaffold* (ingeniería inversa), `dotnet ef dbcontext scaffold`, que lee el esquema y escribe un contexto y una clase por tabla.**

Resuelve leer una base ajena en el mismo idioma que el modelo: «Reverse engineering is the process of scaffolding entity type classes and a DbContext class based on a database schema» ([Microsoft Learn, *Reverse Engineering*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/scaffolding/)). Según la misma página, lee «information about tables, columns, constraints, and indexes», arma un modelo y lo escribe como código. **Qué no es:** el camino de *este* proyecto. Aquí manda la clase: el esquema sale de la migración, y la clase `Tramo` de Domain no se genera desde la base; en este tema el *scaffold* se escribe fuera del proyecto y se descarta. En otro proyecto puede ser el camino, cuando manda la base o cuando la base se lee una vez para empezar: las tres estrategias están en [T-N2.8.4](#t-n2-8-4). Tampoco es una migración: no cambia la base, sólo la lee. Y no es una copia fiel del modelo: «Not everything about a model can be represented using a database schema» (misma página, «Limitations»).

**¿Qué pasa con lo que escribí a mano en una clase generada si la vuelvo a generar, y dónde va lo propio para que sobreviva?**

**Respuesta: la regeneración pisa lo generado; lo propio va en otra parte de la clase parcial, en un archivo que el *scaffold* no escribe.**

Resuelve mantener código propio junto al generado. Microsoft: regenerar «will *overwrite* any previously scaffolded code, meaning any changes made to entity types or EF configuration in that code will be lost»; por omisión, las órdenes no pisan archivos existentes, y `--force` las obliga; por eso conviene apoyarse en clases parciales: «Both the `DbContext` class and the entity classes are generated as partial. This allows introducing additional members and code in a separate file which will not be overridden when scaffolding is run» ([*Reverse Engineering*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/scaffolding/)). **Qué no es:** la instantánea de la migración ([T-N2.3.1](#t-n2-3-1)), que también es código generado, pero describe el modelo del proyecto, no la base.

El artefacto que deja este tema, la tabla «modelo frente a base», es el que usa [T-N2.8.3](#t-n2-8-3): con el esquema a la vista, ¿qué SQL manda la aplicación cuando da de alta un tramo?

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1, E2 · No aplica | El tramo y el bacheo nacen de migraciones propias: no hay base ajena que leer | — |
| E3 | Después de que un técnico trabajó en QGIS, el *scaffold* muestra si la base tiene algo que el modelo no (una columna, un índice) | C3: Bloques 1 y 2. Que el esquema compartido con QGIS sea «ajeno» es una pregunta abierta de esta guía |
| E4 | En otra computadora, comparar el *scaffold* de la base levantada desde cero con el modelo confirma que la migración dejó lo que dice | C3: cierre del compromiso |
| E5, E6 · No aplica | Son de las extensiones opcionales, sin esquema propio que leer | — |
| E7 | Antes de escribir código, si el organismo entrega una base existente, el *scaffold* es la primera lectura; si desde ahí va a mandar la clase, la línea base de [T-N2.8.5](#t-n2-8-5) | C5: con datos parciales, el esquema se lee igual; las filas no importan |

En C1, con B o con C, el *scaffold* es igual. Con C, si la especificación parte de una base existente, la tabla de comparación entra como evidencia de la tarea (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.16 (ver [T-N2.8.1](#t-n2-8-1)), pasos 8 a 10.** Lo que usa este tema: la base `tramos` del paso 7, leída con el *scaffold* en `/tmp/leida`, fuera del repositorio. Dónde: `Ejemplos/01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro/SALIDA.md`, pasos 8, 9 y 10 (2026-12-09, EF Core 10.0.12, Npgsql 10.0.3; revisión `aa7a889`).

La orden. La cadena no se escribe: `Name=ConnectionStrings:Tramos` le pide a la herramienta que la lea de la configuración del proyecto de inicio, que la toma de la variable `ConnectionStrings__Tramos`. Sin esa forma, el *scaffold* copia la cadena (con la clave) en el código generado, con un aviso (*Reverse Engineering*, «Connection strings in the scaffolded code»); `--no-onconfiguring` además evita generar el método que la contendría:

```bash
dotnet ef dbcontext scaffold "Name=ConnectionStrings:Tramos" Npgsql.EntityFrameworkCore.PostgreSQL \
  --project src/EJ-N2.16.Tramos.Infrastructure --startup-project src/EJ-N2.16.Tramos.WebAPI \
  --output-dir /tmp/leida/Entidades --context-dir /tmp/leida --context TramosLeidoContext \
  --namespace Leida --context-namespace Leida --no-onconfiguring
```

El segundo argumento es el proveedor, por el nombre de su paquete. Con `--project` va Infrastructure, que no tiene el paquete `Design`, y la orden terminó con 0 (paso 8). La página *Reverse Engineering* pide instalar `Design` «in the project you are scaffolding to»; si la abrís, no te confundas: en esta corrida bastó con tenerlo en el proyecto de inicio, y lo medido manda sobre la lectura literal de la página. Salieron cuatro archivos: `TramosLeidoContext.cs` y `Entidades/Ruta.cs`, `Tramo.cs` y `Zona.cs`. La tabla `__EFMigrationsHistory` no salió como clase (medido; la causa, SIN VERIFICAR). La clase del tramo, tal como la escribió (sin los `using` ni `namespace Leida;`):

```csharp
public partial class Tramo
{
    public Guid Id { get; set; }

    public string? Codigo { get; set; }

    public int Superficie { get; set; }

    public decimal ProgresivaOrigenKm { get; set; }

    public decimal ProgresivaDestinoKm { get; set; }

    public string? RutaCodigo { get; set; }

    public virtual Ruta? RutaCodigoNavigation { get; set; }
}
```

Y su configuración en el contexto leído (extracto del paso 8):

```csharp
modelBuilder.Entity<Tramo>(entity =>
{
    entity.HasIndex(e => e.Codigo, "IX_Tramos_Codigo").IsUnique();

    entity.HasIndex(e => e.RutaCodigo, "IX_Tramos_RutaCodigo");

    entity.Property(e => e.Id).ValueGeneratedNever();
    entity.Property(e => e.Codigo).HasMaxLength(10);
    entity.Property(e => e.ProgresivaDestinoKm).HasPrecision(9, 3);
    entity.Property(e => e.ProgresivaOrigenKm).HasPrecision(9, 3);
    entity.Property(e => e.RutaCodigo).HasMaxLength(6);

    entity.HasOne(d => d.RutaCodigoNavigation).WithMany(p => p.Tramos)
        .HasForeignKey(d => d.RutaCodigo)
        .OnDelete(DeleteBehavior.Restrict);
});
```

**La comparación** con el modelo del proyecto (`TramoConfiguration.cs` y `Tramo.cs`, paso 9):

| En el modelo del proyecto | En el *scaffold* de la misma base |
| --- | --- |
| `Codigo` es `CodigoDeTramo?`, un objeto de valor con conversor que valida el formato | `string? Codigo`, con `HasMaxLength(10)`: sin conversor ni validación |
| `Superficie` es el enum `Superficie` | `int Superficie` |
| la restricción `CK_Tramos_Superficie`, que la base tiene (`CREATE TABLE "Tramos"` del paso 7) | no aparece en `TramosLeidoContext` |
| la ruta del tramo es una propiedad en la sombra, sin navegación | `string? RutaCodigo` y `Ruta? RutaCodigoNavigation`; en `Ruta`, `ICollection<Tramo> Tramos` |
| la zona sin navegación a sus rutas | en `Zona`, `ICollection<Ruta> Ruta`: el nombre en singular lo eligió el *scaffold* |
| propiedades con `private set` y `Crear` con las reglas | propiedades `get; set;` públicas; clases `partial` |
| índices por convención | índices con su nombre de la base (`IX_Tramos_Codigo`, …) |

Lo que la base no guarda (el objeto de valor, el enum, las reglas de `Tramo.Crear`) no vuelve: está en el código, no en el esquema. Que la restricción de la tabla no aparezca es lo medido con EF Core 10.0.12 y Npgsql 10.0.3, aunque la página de Microsoft dice que se leen las restricciones; la causa queda SIN VERIFICAR. Lo que sí se lee bien: claves, largos, precisión, índices únicos, claves foráneas y su regla de borrado.

**La falla provocada (paso 10): regenerar sobre lo editado.** Se agregó una línea a mano al final de `Tramo.cs` generado, y una parte propia de la clase en otro archivo, `Tramo.Propio.cs`, escrito a mano:

```csharp
namespace Leida;

// Lo propio va en otra parte de la clase parcial: el scaffold no la toca.
public partial class Tramo
{
    public decimal LargoKm => ProgresivaDestinoKm - ProgresivaOrigenKm;
}
```

Al repetir la misma orden, sin `--force`, la herramienta se niega y nombra los archivos:

```text
The following file(s) already exist in directory '/tmp/leida/Entidades': ../TramosLeidoContext.cs,Ruta.cs,Tramo.cs,Zona.cs. Use the Force flag to overwrite these files.
[rc=1]
```

Con `--force` termina con 0, y `grep -c 'nota a mano'` sobre `Tramo.cs` da 0: la línea a mano desapareció. `Tramo.Propio.cs` quedó igual. `Tramo.Propio.cs` no se compiló, porque el *scaffold* quedó fuera de todo proyecto: que las dos partes compilen juntas queda SIN VERIFICAR en este ejemplo. En EJ-N2.19, paso 3a, el *scaffold* sí va dentro del proyecto, y tras el `--force` `Tramo.Propio.cs` sigue y compila ([T-N2.8.4](#t-n2-8-4)).

#### 5. Preguntas guía

- ¿Qué perdés si editás una clase del *scaffold* y lo regenerás, y dónde tendría que haber ido ese cambio?
  - *Pista:* el segundo bloque de [T-N2.8.2, parte 2](#t-n2-8-2) y «La falla provocada (paso 10)» en la parte 4.
- Comparás el *scaffold* con tu modelo y en la base hay una columna que tu modelo no tiene: ¿quién la agregó, y qué hacés con tu migración siguiente?
  - *Pista:* el primer bloque de [T-N2.8.2, parte 2](#t-n2-8-2) y «La comparación» en la parte 4 (paso 9).
- ¿Qué tres cosas del modelo del tramo no podés recuperar leyendo la base, y por qué?
  - *Pista:* «La comparación» en [T-N2.8.2, parte 4](#t-n2-8-2) (paso 9) y el párrafo que la sigue.
- ¿Cómo escribís la orden para que la clave de la base no quede en el código generado?
  - *Pista:* la orden del *scaffold* en [T-N2.8.2, parte 4](#t-n2-8-2) (paso 8) y el párrafo que explica sus argumentos.
- ¿Cuándo no aplica? Cuando la base la crean sólo tus migraciones y nadie más escribe el esquema: la instantánea ya dice lo que hay. Tampoco sirve para «arreglar» el modelo: si adoptás el código generado como modelo, perdés el objeto de valor, el enum y las reglas.
  - *Pista:* la parte 3 de [T-N2.8.2](#t-n2-8-2) y el párrafo de lo que la base no guarda, en la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El *scaffold* se genera dentro de Infrastructure y reemplaza a `TramoConfiguration` | Se genera fuera del proyecto (`/tmp/leida`), se compara y se descarta |
| La cadena con la clave va escrita en la orden | `"Name=ConnectionStrings:Tramos"` y `--no-onconfiguring` |
| «La base no tiene la restricción de superficie: no aparece en el *scaffold*» | «No aparece en el *scaffold*; el `CREATE TABLE` del paso 7 muestra que la base la tiene» |
| Se edita `Tramo.cs` generado y se regenera con `--force` | Lo propio va en `Tramo.Propio.cs`, la otra parte de la clase |

**Antipatrones.** En este proyecto, donde manda la clase, tomar el *scaffold* como su modelo; concluir que algo falta en la base porque no aparece en el código generado; regenerar con `--force` sin mirar qué se pisa; dejar la cadena de conexión en el código generado.

**Puntos clave.**
- El *scaffold* lee el esquema y escribe un contexto y una clase por tabla; no cambia la base.
- Lo que vive sólo en el código (objeto de valor, enum, reglas) no vuelve; y en la corrida, tampoco volvió la restricción de la tabla.
- Regenerar pisa lo generado; lo propio va en otra parte de la clase parcial.
- En este proyecto el esquema lo manda la migración: el *scaffold* se usa para leer y comparar.

#### 7. Anexo

La comparación «modelo frente a base» es el artefacto del tema; se completa con esta tabla, una fila por propiedad o restricción:

| Columna | Pregunta que la completa |
| --- | --- |
| En el modelo del proyecto | ¿Qué tipo, regla o restricción declara la configuración (`…Configuration.cs`) o la entidad? |
| En el *scaffold* | ¿Qué escribió el *scaffold* para esa misma columna, índice o restricción? |
| ¿Está en la base? | ¿Lo confirma el SQL de la migración (`dotnet ef migrations script`, [T-N2.3.1](#t-n2-3-1)) o una consulta a la base? |
| Qué hago | ¿Es algo que la base no puede guardar (se deja), o algo que otro cambió en la base (va a una migración o a una pregunta al equipo)? |

**Lista de verificación.**
- [ ] La orden lee la cadena con `Name=` y lleva `--no-onconfiguring`.
- [ ] La salida va a una carpeta fuera de los proyectos de la solución.
- [ ] La tabla de comparación tiene una fila por columna de cada tabla, más las restricciones y los índices.
- [ ] Cada «no aparece» del *scaffold* está contrastado con el SQL de la migración o con la base.
- [ ] Si el código generado se conserva, lo propio está en otra parte de la clase parcial y la regeneración usa `--force` a sabiendas.

**Fuentes.**
- Microsoft Learn, [*Reverse Engineering - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/scaffolding/), consultada el 2026-12-09.
- Microsoft Learn, [*EF Core tools reference (.NET CLI)*](https://learn.microsoft.com/en-us/ef/core/cli/dotnet), sección `dotnet ef dbcontext scaffold`.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro/` (`SALIDA.md`, pasos 8 a 10, 2026-12-09; revisión `aa7a889`).

<a id="t-n2-8-3"></a>
### T-N2.8.3 El registro del SQL

Marca PPS: opcional · Escenarios: E1, E2 · Ejemplos: EJ-N2.16 (AC, con `SALIDA.md`; ver [T-N2.8.1](#t-n2-8-1)); EJ-N2.14 (AC, con `SALIDA.md`; ver [T-N2.7.1](#t-n2-7-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A ver el SQL que EF Core manda a la base cuando la aplicación guarda o consulta: con `LogTo` al armar el contexto, o con el registro de la aplicación; y a decidir cuándo ese registro puede mostrar los valores.

**Qué se necesita.** El alta del tramo del caso de uso ([U-N1.5](#u-n1-5)<!-- etapa 6 -->), el contexto registrado con `AddInfrastructure` ([T-N2.7.1](#t-n2-7-1)) y una base migrada ([T-N2.8.1](#t-n2-8-1)).

EF Core arma el SQL por vos: a partir de lo que siguió ([T-N2.7.2](#t-n2-7-2)), decide si manda un `INSERT`, un `UPDATE` o un `DELETE`, y con qué columnas. Para revisar una migración, para entender por qué una consulta tarda o para aprender qué hace el seguimiento, hay que ver ese SQL. EF Core lo publica como mensajes de **registro** (en inglés, *logging*): líneas con un nivel, una categoría y un texto, que alguien tiene que recibir. Por omisión, esos mensajes no traen los valores de los datos, y hay buenas razones para que así sea.

#### 2. Definición

Términos de apoyo: un **mensaje de registro** es una línea que la aplicación emite con un nivel (`Information`, `Warning`…), una **categoría** (un nombre jerárquico, como `Microsoft.EntityFrameworkCore.Database.Command`) y un evento con número.

**¿Qué SQL mandó EF cuando guardé el bacheo, y cómo lo veo sin cambiar el caso de uso?**

**Respuesta: registrando los mensajes de la categoría `Database.Command` de EF Core: con `LogTo` al configurar el contexto, o con el registro de la aplicación (`Microsoft.Extensions.Logging`), que el contexto toma del contenedor.**

Resuelve leer el SQL real, el que salió, no el que uno imagina. `LogTo` es el registro simple: «can be used to easily obtain logs while developing and debugging applications. This form of logging requires minimal configuration and no additional NuGet packages»; y EF Core «also integrates with Microsoft.Extensions.Logging, which requires more configuration, but is often more suitable for logging in production applications» ([Microsoft Learn, *Simple logging*](https://learn.microsoft.com/en-us/ef/core/logging-events-diagnostics/simple-logging)). La categoría `Microsoft.EntityFrameworkCore.Database.Command` reúne los «Uses of a database command» (misma página). En EJ-N2.16, el contexto registrado con `AddDbContext` dentro de `AddInfrastructure`, sin `LogTo`, recibió el registro del contenedor y emitió el mismo SQL, con la categoría y el evento 20101 (`SALIDA.md`, paso 12). **Qué no es:** la auditoría de fecha y autor ([U-N2.5](#u-n2-5)). El registro es para quien desarrolla: va adonde lo mande quien lo configura (la consola, un archivo; *Simple logging* tiene «Logging to a file»), no a la fila del caso; la auditoría es un dato del caso, en la fila. Tampoco es `dotnet ef migrations script` ([T-N2.3.1](#t-n2-3-1)), que muestra el SQL de una migración antes de aplicarla; el registro muestra lo que la aplicación ya mandó.

**¿Qué tengo que activar para ver los valores que viajaron, y por qué no están por omisión?**

**Respuesta: `EnableSensitiveDataLogging()`, que agrega los valores al registro y a los mensajes de error; sólo en desarrollo.**

Resuelve depurar con los datos a la vista: qué código chocó, qué valor tenía el parámetro. Microsoft: «By default, EF Core will not include the values of any data in exception messages. This is because such data may be confidential, and could be revealed in production use if an exception is not handled» ([*Simple logging*](https://learn.microsoft.com/en-us/ef/core/logging-events-diagnostics/simple-logging)). En la corrida, sin la opción los parámetros salen como `'?'`; con ella, con su valor. **Qué no es:** un nivel de detalle del registro. Bajar a `LogLevel.Debug` muestra más mensajes; que tampoco muestre los valores sin esta opción no se midió aquí: SIN VERIFICAR. Lo medido es con `Information`: los valores aparecen sólo con la opción.

El artefacto que deja este tema, el SQL del alta con sus parámetros, es el que se lee antes de aprobar una migración o un cambio del caso de uso: así trabaja esta guía con cada migración; en la unidad siguiente, [U-N2.4](#u-n2-4), sirve también para ver qué inserta la semilla.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo: dos `SELECT EXISTS` (la ruta existe, el código está libre) y un `INSERT INTO "Tramos"` | C4: la superficie viaja como número (`@p5='2'`), no como texto |
| E2 | El alta del bacheo: un `INSERT INTO "Bacheos"` con sus cinco columnas (EJ-N2.14) | — |
| E3 | No aplica: QGIS escribe sin pasar por EF Core, y su SQL no aparece en este registro | — |
| E4 | En otra computadora, `dotnet ef database update` muestra cada orden que aplica (paso 7 de EJ-N2.16) | La configuración del registro va en `appsettings.json`; los valores, nunca fuera de desarrollo |
| E5, E6 · No aplica | Son de las extensiones opcionales; no tienen escritura propia por EF Core en esta guía | — |
| E7 | No aplica: antes de escribir código no hay SQL que registrar | — |

En C1, con B, el practicante lee el SQL generado antes de aprobar la migración; con C, la tarea lo pide como evidencia antes de aprobar.

#### 4. Ejemplos concretos

**EJ-N2.16 (ver [T-N2.8.1](#t-n2-8-1)), paso 12.** Lo que usa este tema: la misma alta, `RN99990030`, no pavimentada, de 12,5 a 20 km sobre la ruta `RN9999` (ILUSTRATIVO, del conjunto de ejemplo del caso), registrada de tres maneras, y un error de EF Core sin y con datos sensibles. Precondiciones: las de [T-N2.8.1](#t-n2-8-1), con la variable `ConnectionStrings__TramosPruebas`; sin ella, las tres pruebas con base quedan ignoradas, no fallan. Dónde: `Ejemplos/01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro/SALIDA.md`, paso 12 (2026-12-09; revisión `aa7a889`); las pruebas, en `tests/EJ-N2.16.Tramos.Infrastructure.Tests/Registro/`.

La orden que muestra la salida de cada prueba (las cinco de `Registro/` aparecen al final):

```bash
dotnet test tests/EJ-N2.16.Tramos.Infrastructure.Tests --logger "console;verbosity=detailed"
```

En la corrida, la orden llevó además `--filter "FullyQualifiedName~Registro"`, y el filtro no achicó la corrida: corrieron las 26 pruebas de Infrastructure, también con la ruta al `.csproj` (`SALIDA.md`, paso 14). Por eso aquí se da la orden sin filtro. Lo que sí deja sólo las cinco de `Registro/` es el filtro con el punto del espacio de nombres, `--filter "FullyQualifiedName~Tests.Registro."` (paso 14, medido sin base). Por qué la palabra suelta las elige a todas queda SIN VERIFICAR: la carpeta del ejemplo, que termina en `-Y-Registro`, está en la ruta del ensamblado, pero no se probó que sea la causa.

**1. `LogTo`, sin los valores.** Extracto de `RegistroDelAltaTests.cs`: las opciones del contexto, con el destino (una lista), la categoría y el nivel:

```csharp
var lineas = new List<string>();
var opciones = new DbContextOptionsBuilder<TramosDbContext>()
    .UseNpgsql(_conexion)
    .LogTo(lineas.Add, [DbLoggerCategory.Database.Command.Name], LogLevel.Information)
    .Options;
```

`DbLoggerCategory.Database.Command.Name` es el nombre de la categoría sin escribirlo a mano. Los corchetes que lo rodean arman una lista de un solo elemento: es una *expresión de colección* de C#, que «contains a sequence of elements between `[` and `]` brackets» ([Microsoft Learn, *Collection expressions*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/collection-expressions)). En *Simple logging*, una lista así, con otra categoría, se escribe como arreglo: `new[] { DbLoggerCategory.Database.Name }`. La salida del `INSERT` (paso 12, prueba `LogTo_muestra_el_SQL_del_alta_sin_los_valores`):

```text
 info: 12/09/2026 09:57:58.262 RelationalEventId.CommandExecuted[20101] (Microsoft.EntityFrameworkCore.Database.Command) 
       Executed DbCommand (1ms) [Parameters=[@p0='?' (DbType = Guid), @p1='?', @p2='?' (DbType = Decimal), @p3='?' (DbType = Decimal), @p4='?', @p5='?' (DbType = Int32)], CommandType='Text', CommandTimeout='30']
       INSERT INTO "Tramos" ("Id", "Codigo", "ProgresivaDestinoKm", "ProgresivaOrigenKm", "RutaCodigo", "Superficie")
       VALUES (@p0, @p1, @p2, @p3, @p4, @p5);
```

Antes del `INSERT` salieron las dos preguntas del caso de uso, cada una un `SELECT EXISTS` (`@codigoDeRuta='?'` sobre `"Rutas"`, `@codigo='?'` sobre `"Tramos"`). El SQL va con parámetros (`@p0`…): los valores viajan aparte, y el registro, por omisión, no los muestra.

**2. `LogTo` con `EnableSensitiveDataLogging`.** Las mismas opciones con una línea más:

```csharp
    .LogTo(lineas.Add, [DbLoggerCategory.Database.Command.Name], LogLevel.Information)
    .EnableSensitiveDataLogging() // sólo en desarrollo: el registro pasa a tener los datos
```

El mismo `INSERT`, ahora con los valores (prueba `LogTo_con_EnableSensitiveDataLogging_muestra_tambien_los_valores`):

```text
       Executed DbCommand (1ms) [Parameters=[@p0='b7d45504-632a-488d-b1e6-e3d9a63ee377', @p1='RN99990030', @p2='20', @p3='12.5', @p4='RN9999', @p5='2'], CommandType='Text', CommandTimeout='30']
       INSERT INTO "Tramos" ("Id", "Codigo", "ProgresivaDestinoKm", "ProgresivaOrigenKm", "RutaCodigo", "Superficie")
       VALUES (@p0, @p1, @p2, @p3, @p4, @p5);
```

**3. El registro de la aplicación, sin `LogTo`.** Como en `Program.cs`: el contenedor de dependencias con el registro y `AddInfrastructure`. El contexto no lleva `LogTo`; toma el registro del contenedor (extracto; `RegistroEnLista` es un proveedor de registro mínimo de la prueba que anota nivel, categoría, evento y mensaje):

```csharp
var servicios = new ServiceCollection()
    .AddLogging(registro => registro
        .SetMinimumLevel(LogLevel.Information)
        .AddProvider(new RegistroEnLista(lineas)))
    .AddInfrastructure(_conexion)
    .BuildServiceProvider();
```

Salida (prueba `El_registro_de_la_aplicacion_recibe_el_mismo_SQL_sin_LogTo`, el `INSERT`):

```text
 Information: Microsoft.EntityFrameworkCore.Database.Command[20101]
       Executed DbCommand (1ms) [Parameters=[@p0='?' (DbType = Guid), @p1='?', @p2='?' (DbType = Decimal), @p3='?' (DbType = Decimal), @p4='?', @p5='?' (DbType = Int32)], CommandType='Text', CommandTimeout='30']
 INSERT INTO "Tramos" ("Id", "Codigo", "ProgresivaDestinoKm", "ProgresivaOrigenKm", "RutaCodigo", "Superficie")
 VALUES (@p0, @p1, @p2, @p3, @p4, @p5);
```

En la WebAPI del caso, `appsettings.json` deja el nivel `Default` en `Information`. Que al correr la API su consola muestre estas mismas líneas es lo esperable por este mecanismo, pero la API no se corrió en EJ-N2.16: SIN VERIFICAR. Lo que sí se vio es la herramienta del paso 7, que arranca la WebAPI y mostró cada orden con la categoría y el evento 20101.

**4. Los datos tampoco van en los errores (sin base).** Dos zonas con el número 1 en el mismo contexto: el choque se detecta al seguir la segunda, antes de hablar con la base. El archivo, completo (`tests/EJ-N2.16.Tramos.Infrastructure.Tests/Registro/MensajeDeErrorSinBaseTests.cs`):

```csharp
using Microsoft.EntityFrameworkCore;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence;

namespace Tramos.Infrastructure.Tests.Registro;

/// <summary>
/// Los datos tampoco van en los mensajes de error: «By default, EF Core will not include the values of any data in
/// exception messages». Dos zonas con el mismo número en el mismo contexto: el error dice qué clave chocó, y el valor
/// sólo con EnableSensitiveDataLogging. No pide base: el choque se detecta al seguir la segunda zona, antes de
/// hablar con la base (la cadena apunta a una base que no existe y nunca se abre).
/// </summary>
public class MensajeDeErrorSinBaseTests
{
    private const string SinBase = "Host=localhost;Database=no_se_abre";

    [Test]
    public void Sin_datos_sensibles_el_error_nombra_la_clave_pero_no_su_valor()
    {
        using var db = new TramosDbContext(
            new DbContextOptionsBuilder<TramosDbContext>().UseNpgsql(SinBase).Options);

        var error = Choque(db);
        TestContext.Out.WriteLine($"{error.GetType().Name}: {error.Message}");

        Assert.That(error.Message, Does.Contain("EnableSensitiveDataLogging"));
        Assert.That(error.Message, Does.Not.Contain("Id: 1"));
    }

    [Test]
    public void Con_datos_sensibles_el_error_muestra_el_valor_que_choco()
    {
        using var db = new TramosDbContext(
            new DbContextOptionsBuilder<TramosDbContext>().UseNpgsql(SinBase).EnableSensitiveDataLogging().Options);

        var error = Choque(db);
        TestContext.Out.WriteLine($"{error.GetType().Name}: {error.Message}");

        Assert.That(error.Message, Does.Contain("Id: 1"));
    }

    private static InvalidOperationException Choque(TramosDbContext db)
    {
        db.Zonas.Add(Zona.Crear(1, "Zona Norte"));
        return Assert.Throws<InvalidOperationException>(() => db.Zonas.Add(Zona.Crear(1, "Zona Norte bis")))!;
    }
}
```

Los dos mensajes (paso 12):

```text
 InvalidOperationException: The instance of entity type 'Zona' cannot be tracked because another instance with the same key value for {'Id'} is already being tracked. When attaching existing entities, ensure that only one entity instance with a given key value is attached. Consider using 'DbContextOptionsBuilder.EnableSensitiveDataLogging' to see the conflicting key values.

 InvalidOperationException: The instance of entity type 'Zona' cannot be tracked because another instance with the key value '{Id: 1}' is already being tracked. When attaching existing entities, ensure that only one entity instance with a given key value is attached.
```

El primero nombra la clave (`{'Id'}`) y sugiere la opción; el segundo, con la opción, muestra el valor (`{Id: 1}`).

**El bacheo.** La pregunta del tema habla del bacheo; EJ-N2.16 es un paso de la solución que todavía no lo tiene, así que el registro se enseña con el alta del tramo. El SQL del alta del bacheo ya está capturado en EJ-N2.14 ([T-N2.7.2](#t-n2-7-2)): `INSERT INTO "Bacheos" ("Id", "AreaM2", "Estado", "ProgresivaKm", "TramoId")`, con `@p3 = 3.25` y el `TramoId` del tramo `RN99990020`. Allí el registrador de la prueba (`Seguimiento/RegistroDeSql.cs`) usa otra forma de `LogTo`: filtra por evento (`RelationalEventId.CommandExecuted`) y recibe el evento entero, con el comando, y lee los valores de sus parámetros. Por eso los muestra sin `EnableSensitiveDataLogging`: es código de prueba, con datos inventados, y no se copia a la aplicación. Dónde: `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/SALIDA.md`, paso 4, revisión `883da15`.

#### 5. Preguntas guía

- ¿Qué SQL mandó EF cuando guardé el bacheo, y cuántas órdenes fueron? Respondelo con la salida de EJ-N2.14, no de memoria.
  - *Pista:* «El bacheo», al final de [T-N2.8.3, parte 4](#t-n2-8-3), que lleva a la salida de EJ-N2.14 en [T-N2.7.2](#t-n2-7-2).
- Antes de aprobar una migración o un cambio del caso de uso, ¿qué buscás en el SQL registrado: qué tabla, qué columnas, cuántas idas a la base?
  - *Pista:* el primer bloque de [T-N2.8.3, parte 2](#t-n2-8-3) y «1. `LogTo`, sin los valores» en la parte 4 (paso 12).
- Un compañero sube `EnableSensitiveDataLogging()` sin condición en `AddInfrastructure`: ¿qué le pedís que cambie, y por qué?
  - *Pista:* el segundo bloque de [T-N2.8.3, parte 2](#t-n2-8-3) y el comentario del código de «2. `LogTo` con `EnableSensitiveDataLogging`», en la parte 4.
- ¿Por qué el mensaje del choque de zonas no trae el número, y qué tendrías que hacer para verlo en tu computadora?
  - *Pista:* «4. Los datos tampoco van en los errores (sin base)», en [T-N2.8.3, parte 4](#t-n2-8-3), y el segundo bloque de la parte 2.
- ¿Cuándo no aplica? Cuando lo que querés saber es quién cambió una fila y cuándo: eso es la auditoría de [U-N2.5](#u-n2-5), no el registro. Y cuando el que escribe es QGIS: su SQL no pasa por EF Core.
  - *Pista:* la parte 3 de [T-N2.8.3](#t-n2-8-3) y [T-N2.5.1](#t-n2-5-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `LogTo(Console.WriteLine)` sin filtro: «By default, EF Core simple logging includes every message at `Debug` level or above» (*Simple logging*) | `LogTo(…, [DbLoggerCategory.Database.Command.Name], LogLevel.Information)`: sólo las órdenes |
| `EnableSensitiveDataLogging()` siempre encendido | Sólo en desarrollo, o en una prueba que lo necesita; nunca en producción |
| «El `INSERT` lleva el código del tramo pegado en el SQL» | «El SQL va con parámetros; el valor aparece sólo con datos sensibles activados» |
| `LogTo` en el contexto de producción para «ver qué pasa» | El registro de la aplicación, configurado por categoría en `appsettings.json` |

**Antipatrones.** Concatenar valores en el SQL para «verlos» en el registro; dejar los datos sensibles activados en un entorno compartido; usar el registro como auditoría; filtrar dentro de la función que recibe las líneas en lugar de pasar la categoría a `LogTo` (Microsoft explica que filtrar con las opciones de `LogTo` es más eficiente, *Simple logging*, «Custom filters»).

**Puntos clave.**
- El SQL de EF Core sale como mensajes de la categoría `Microsoft.EntityFrameworkCore.Database.Command`, evento 20101.
- `LogTo` sirve para desarrollar y depurar; en la aplicación, el registro de `Microsoft.Extensions.Logging` llega solo al contexto registrado con `AddDbContext`.
- Por omisión, ni el registro ni los errores muestran valores; `EnableSensitiveDataLogging()` los muestra, sólo en desarrollo.
- Leer el SQL es parte de aprobar una migración o un cambio del caso de uso.

#### 7. Anexo

La configuración del registro, comentada:

```csharp
var opciones = new DbContextOptionsBuilder<TramosDbContext>()
    .UseNpgsql(cadena)
    // ¿A dónde va cada línea? (una lista en una prueba, la consola mientras depurás)
    // ¿Qué categoría hace falta? Database.Command: sólo las órdenes que van a la base
    // ¿Desde qué nivel? Information: cada orden ejecutada
    .LogTo(lineas.Add, [DbLoggerCategory.Database.Command.Name], LogLevel.Information)
    // ¿Estoy en desarrollo, con datos inventados? Sólo entonces, los valores
    .EnableSensitiveDataLogging()
    .Options;
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Destino | ¿Quién lee las líneas, y se pierden al terminar? |
| Categoría | ¿Necesito sólo el SQL (`Database.Command`) o también conexiones y transacciones (`Database`)? |
| Nivel | ¿Alcanza con `Information`, o necesito `Debug` para ver más mensajes? |
| Datos sensibles | ¿Hay datos de personas (el autor de [U-N2.5](#u-n2-5)) o de producción? Si los hay, no se activa |

**Lista de verificación.**
- [ ] El registro filtra por categoría y nivel en las opciones, no dentro de la función que recibe las líneas.
- [ ] `EnableSensitiveDataLogging()` aparece sólo en código de desarrollo o de prueba.
- [ ] El SQL de la migración o del cambio del caso de uso se leyó antes de aprobarlo.
- [ ] Los datos que se registran con valores son inventados.

**Fuentes.**
- Microsoft Learn, [*Simple logging - EF Core*](https://learn.microsoft.com/en-us/ef/core/logging-events-diagnostics/simple-logging), consultada el 2026-12-09.
- Microsoft Learn, [*Collection expressions*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/collection-expressions), consultada el 2026-12-09.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.16-CLI-Scaffold-Y-Registro/` (`SALIDA.md`, paso 12, 2026-12-09; revisión `aa7a889`); `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/SALIDA.md`, paso 4, revisión `883da15`.

<a id="t-n2-8-4"></a>
### T-N2.8.4 Tres estrategias para el esquema

Marca PPS: esencial (sin saber quién manda no se decide entre migrar y regenerar) · Escenarios: E1, E3, E4, E7 · Ejemplos: EJ-N2.19 (AC: construido y corrido el 2026-12-16, con `SALIDA.md`), pasos 1 a 3 y 7; EJ-N2.8 (ver [T-N2.3.1](#t-n2-3-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A decir quién manda en el esquema, la clase o la base, y a seguir el otro lado cuando cambia: con una migración si manda la clase, y con el *scaffold* regenerado o con la propiedad a mano si manda la base. Y a reconocer la tercera estrategia: la base se lee una vez y desde ahí manda la clase.

**Qué se necesita.** [T-N2.3.1](#t-n2-3-1) (la migración y su instantánea) y [T-N2.8.1](#t-n2-8-1) (la herramienta `dotnet ef`, con su versión fija). [T-N2.8.2](#t-n2-8-2) ayuda y no es requisito: allí está el detalle de qué pierde el *scaffold* al leer la base del caso; aquí la orden se enseña entera. Un término de apoyo, que también define [T-N2.8.2](#t-n2-8-2): una **clase parcial** (`partial class`) es una clase de C# escrita en más de un archivo; el compilador junta las partes.

En [U-N2.3](#u-n2-3) el esquema nació de la clase: cambiaste `Tramo`, generaste la migración y la aplicaste. No es la única manera de trabajar con una base. A veces la base es de otro (un organismo que la administra, un sistema anterior escrito con procedimientos almacenados) y la aplicación la sigue. Otras veces se hereda una base con datos y el equipo pasa a ser su dueño. EF Core tiene una herramienta para cada caso; lo que no tiene es una respuesta sola. Este tema pone las tres estrategias sobre la misma base, la de EJ-N2.19, y deja una tabla para decidir. En el caso de estudio la decisión ya está tomada: manda la clase.

#### 2. Definición

**¿Quién manda en el esquema, la clase o la base?**

**Respuesta: uno de los dos, y hay que decidirlo antes de escribir la primera línea: si manda la clase (el modelo de EF Core), el esquema lo cambian las migraciones; si manda la base, el código se escribe leyéndola con el *scaffold*.**

Resuelve elegir entre dos herramientas que parecen hacer lo mismo. Microsoft lo plantea así: «EF Core provides two primary ways of keeping your EF Core model and database schema in sync. To choose between the two, decide whether your EF Core model or the database schema is the source of truth» ([Microsoft Learn, *Managing Database Schemas*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/)). La **fuente de verdad** es el lado que no se corrige mirando al otro: «If you want your EF Core model to be the source of truth, use Migrations» y «Use Reverse Engineering if you want your database schema to be the source of truth» (misma página). En esta guía se llaman **la clase primero** y **la base primero**.

**Qué no es:** una tercera herramienta para crear tablas. La misma página aparta las de crear y borrar la base desde el modelo: «they are primarily for testing, prototyping, and other scenarios where dropping the database is acceptable». Es `EnsureCreated`, que en un proyecto que versiona el esquema no se usa ([T-N2.3.3](#t-n2-3-3)). Tampoco es una decisión por tabla: dos estrategias sobre las mismas tablas dejan dos fuentes de verdad, y cada lado pisa lo que el otro escribió (abajo, «¿Y si uso las dos?»).

| | La clase primero | La base primero | El camino mixto |
| --- | --- | --- | --- |
| Fuente de verdad | El modelo de EF Core | El esquema de la base | La base, hasta la línea base; después, el modelo |
| Orden | Clase → `migrations add` → leer → `database update` ([U-N2.3](#u-n2-3)) | Cambia la base → `dbcontext scaffold --force` y compilar, o la propiedad a mano | *Scaffold* una vez, dentro del proyecto → primera migración → anotada en la base existente → la clase primero ([T-N2.8.5](#t-n2-8-5)) |
| Qué se pierde | Nada del modelo; lo que EF Core no genera va a mano en la migración | Regenerando: lo que la base no guarda (el objeto de valor, el enum, las reglas: [T-N2.8.2](#t-n2-8-2)) y lo editado en lo generado. A mano: nada avisa del cambio | Lo que el *scaffold* no leyó: falta en la primera migración y una base nueva sale distinta (EJ-N2.19, paso 8) |
| Cuándo conviene | El equipo es dueño del esquema | El esquema es de otro y la aplicación lo sigue | Se hereda una base con datos y el equipo pasa a ser su dueño |
| En el caso | **Sí**: E1 y E4 | Para leer y comparar ([T-N2.8.2](#t-n2-8-2)) | E7, si el organismo entrega una base existente |

**¿Cómo se escribe la orden del *scaffold* para que lo generado se pueda volver a generar sin perder nada?**

**Respuesta: con cuatro piezas: la cadena de conexión fuera del código, `--no-onconfiguring`, `--force` cuando se regenera a sabiendas y lo propio en otra parte de la clase parcial.**

El *scaffold* (ingeniería inversa) «is the process of scaffolding entity type classes and a DbContext class based on a database schema» ([Microsoft Learn, *Reverse Engineering*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/scaffolding/)). En la base primero se escribe **dentro** del proyecto, porque ese código es el modelo; en [T-N2.8.2](#t-n2-8-2) se escribía fuera porque sólo se comparaba. La orden de EJ-N2.19 (paso 2, `SALIDA.md:L191`; las barras invertidas son de esta guía, para leerla):

```bash
dotnet ef dbcontext scaffold "$ConnectionStrings__Tramos" Npgsql.EntityFrameworkCore.PostgreSQL \
  --project src/EJ-N2.19.LineaBase --output-dir Datos/Entidades --context-dir Datos --context TramosContext \
  --namespace LineaBase.Datos --context-namespace LineaBase.Datos --no-onconfiguring
```

Los dos argumentos obligatorios son la cadena y el proveedor: «the connection string to the database, and the EF Core database provider to use» (*Reverse Engineering*). Las cuatro piezas:

1. **La cadena, fuera del código.** La expande el *shell* desde la variable de entorno `ConnectionStrings__Tramos`: la clave no queda escrita en la orden ni en el historial del repositorio. [T-N2.8.2](#t-n2-8-2) usa la forma `"Name=ConnectionStrings:Tramos"`, que lee la configuración de un proyecto con *host*; el proyecto de EJ-N2.19 es de consola, sin *host*, y esa forma no se probó allí: SIN VERIFICAR para consola (`SALIDA.md:L30`).
2. **`--no-onconfiguring`.** Por omisión, «the scaffolder will include the connection string in the scaffolded code, but with a warning», y la opción sirve «to suppress creation of the OnConfiguring method containing the connection string» (*Reverse Engineering*, «Connection strings in the scaffolded code»). Con ella, `grep -c "Password"` sobre `TramosContext.cs` da 0, y `grep -c "#warning"` también (`SALIDA.md:L203`-`L208`). La cadena la pone quien crea el contexto: el programa, y para `dotnet ef`, una fábrica de diseño (`FabricaDeDiseno.cs`, que la lee de la misma variable).
3. **`--force`.** Por omisión, la herramienta no pisa archivos: «The following file(s) already exist… Use the Force flag to overwrite these files», con código de salida 1 (`SALIDA.md:L394`-`L395`). Con `--force` los reescribe enteros.
4. **La clase parcial.** Lo propio va en otro archivo: «Both the DbContext class and the entity classes are generated as partial. This allows introducing additional members and code in a separate file which will not be overridden when scaffolding is run» (*Reverse Engineering*). Para la configuración, el contexto generado llama a `OnModelCreatingPartial(modelBuilder)` al final de `OnModelCreating` y declara ese método parcial (`SALIDA.md:L295`-`L298`): se implementa en otra parte del contexto.

**¿Qué hago cuando cambia la base, si manda la base?**

**Respuesta: una de dos maneras oficiales: regenerar con `--force` todo lo generado, o agregar a mano la propiedad que falta.**

Resuelve que el código siga a la base sin que nadie lo reescriba entero. **Regenerar:** «An alternate approach to scaffolding once is to re-scaffold every time the database changes. This will overwrite any previously scaffolded code, meaning any changes made to entity types or EF configuration in that code will be lost»; por eso, «it is best not to modify it directly, but instead rely on partial classes and methods» (*Reverse Engineering*, «Repeated scaffolding»). **A mano:** «Manually update the entity types and EF configuration when the database changes. For example, if a new column is added to a table, then add a property for the column to the mapped entity type»; su costo es necesitar «a process to make sure that database changes are recorded or detected in some way so that the developer(s) responsible for the code can react» (misma página, «Scaffold once only»). La página nombra además las plantillas T4 para cambiar lo que se genera; esta guía no las usa.

**Qué no es:** una migración. En la base primero nadie corre `migrations add`: la base ya cambió, y lo que se cambia es el código. Si después alguien generara una migración desde ese código, intentaría crear lo que ya existe (el 42P07 de [T-N2.8.5](#t-n2-8-5)).

**¿Y la tercera?**

**Respuesta: depende de a quién se le pregunte. En EF6 había otra, Model First, que EF Core no tiene; en EF Core, la que sirve es el camino mixto: leer la base una vez y pasar a migraciones.**

**Model First** es el antecedente. EF6 ofrecía un diseñador gráfico: «Use Model First to define your model using boxes and lines and then generate a database»; el modelo se guardaba «as XML in a file with the EDMX extension», y con Code First y Database First, para una base nueva o una existente, sumaba «4 different workflows» ([Microsoft Learn, *Creating a Model*](https://learn.microsoft.com/en-us/ef/ef6/modeling/)). EF Core no lo trae ni lo planea: en la tabla de la comparación, *Graphical model editor* y *Model format: EDMX (XML)* figuran con «Yes» para EF6 y «No support planned» para EF Core ([Microsoft Learn, *Compare EF Core & EF6*](https://learn.microsoft.com/en-us/ef/efcore-and-ef6/)). Si en un equipo alguien habla de «la tercera», conviene preguntar si se refiere a ésta.

**El camino mixto** es el que EF Core sí permite. El nombre es de esta guía: Microsoft no se lo pone. Es una de las dos salidas que la página del *scaffold* da después de leer la base una vez: «Switch to using EF Core database migrations, and use the entity types and EF model configuration as the source of truth, using migrations to drive the schema»; desde ahí, «the scaffolded code provides a starting point for code-based mapping going forward» (*Reverse Engineering*, «Scaffold once only»). Su antecedente con nombre es el Code First de EF6 sobre una base existente: «Use Code First to create a code based model that maps to an existing database» (*Creating a Model*). El paso que lo hace posible, la **línea base**, es de [T-N2.8.5](#t-n2-8-5).

**¿Y si uso las dos a la vez?**

**Respuesta: cada lado pisa al otro: regenerar pisa lo que la migración espera del modelo, y una migración pisa lo que la base cambió por su cuenta.**

No hay una cita que lo diga en una línea; se deduce de las dos de arriba. Regenerar con `--force` «will overwrite any previously scaffolded code», incluido lo que una migración había llevado al modelo; y las migraciones son «a way to incrementally update the database schema to keep it in sync with the application's data model» ([Microsoft Learn, *Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/)): parten del modelo, y no saben de la columna que otro agregó en la base. Cambiar de estrategia sí se puede, una vez y a sabiendas: es el camino mixto.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La clase primero: la superficie llega al tramo como una migración (EJ-N2.8, [T-N2.3.1](#t-n2-3-1)). Es la estrategia del caso | C4: la superficie es el dato del contexto C4 |
| E2 · No aplica | El alta del bacheo no cambia el esquema | — |
| E3 | QGIS también escribe en la base. Si un técnico agrega una columna desde ahí, la base cambió sin migración: el tema dice quién manda (la clase) y qué se hace (una migración propia, o una pregunta al equipo), y el *scaffold* sólo lee y compara ([T-N2.8.2](#t-n2-8-2)) | C3: Bloques 1 y 2 |
| E4 | En otra computadora la base se levanta desde cero con las migraciones: sólo es posible si manda la clase | C3: cierre del compromiso |
| E5, E6 · No aplica | Son de las extensiones opcionales, sin esquema propio que decidir | — |
| E7 | Si el organismo entrega una base existente, la primera decisión es quién manda: seguirla (la base primero) o adoptarla (el camino mixto, [T-N2.8.5](#t-n2-8-5)) | C5: con datos parciales la decisión es la misma; las filas no cambian la estrategia |

En C1, con el método tradicional (B) o con SDD (C), las estrategias son las mismas. Con C, la especificación nombra la fuente de verdad como restricción, y una tarea que cambie el esquema por el otro lado no se acepta (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N2.19, pasos 1 a 3 y 7.** Una base que se hereda, la de quien viene de procedimientos almacenados, pasa por las tres estrategias. Dónde: `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` del repositorio de guías (`README.md` y `SALIDA.md`; revisión `aa7a889`). Corrida del 2026-12-16 con el SDK 10.0.403, EF Core 10.0.12, Npgsql 10.0.3, `dotnet-ef` 10.0.12 del manifiesto y `postgis/postgis:18-3.7`, que arrancó con PostgreSQL 18.7 (`SALIDA.md:L7`-`L9`). La base corre sin puertos publicados y con los datos en memoria, y el SDK en su red; las órdenes para abrir los dos contenedores están en `SALIDA.md:L12`-`L26`. Los datos (rutas `RN9999` y `RN9998`, tres tramos) son ILUSTRATIVOS.

**Paso 1: la base heredada.** `sql/base-existente.sql` crea `rutas` y `tramos` con nombres en minúsculas, la restricción `ck_tramos_superficie`, un índice único, la vista `tramos_por_ruta`, la función `km_de_ruta` y el procedimiento `registrar_tramo`, y carga los tres tramos con `CALL registrar_tramo(…)`. Con `psql`, `\df` muestra las dos rutinas (`SALIDA.md:L103`-`L108`; recortada: sin la columna `Type`, que dice `func` y `proc`, y con los argumentos cortados):

```text
 Schema |      Name       | Result data type |  Argument data types
--------+-----------------+------------------+-----------------------------------------------------------
 public | km_de_ruta      | numeric          | p_ruta character varying
 public | registrar_tramo |                  | IN p_codigo character varying, IN p_ruta character varying, …
```

(Columnas recortadas por esta guía.)

**Paso 2: la base primero.** Antes del *scaffold* va un `dotnet build`: el *scaffold* compila el proyecto, y en la primera corrida, sin restaurar, falló con `NETSDK1004` (`SALIDA.md:L33`). La orden de la parte 2 escribió cuatro archivos: `TramosContext.cs`, `Ruta.cs`, `Tramo.cs` y `TramosPorRutum.cs` (`SALIDA.md:L196`-`L200`). La clase del tramo, tal como la escribió (sin los `using`; `SALIDA.md:L321`-`L338`):

```csharp
namespace LineaBase.Datos;

public partial class Tramo
{
    public int Id { get; set; }

    public string Codigo { get; set; } = null!;

    public string RutaCodigo { get; set; } = null!;

    public decimal KmInicio { get; set; }

    public decimal KmFin { get; set; }

    public string Superficie { get; set; } = null!;

    public virtual Ruta RutaCodigoNavigation { get; set; } = null!;
}
```

Los nombres de la base quedan en la configuración: `ToTable("tramos")`, `HasColumnName("km_inicio")`, `HasName("tramos_pkey")`, los índices con su nombre (`ix_tramos_codigo`) y la clave foránea con `HasConstraintName("tramos_ruta_codigo_fkey")` (`SALIDA.md:L247`-`L277`). La vista salió como una entidad sin clave (`SALIDA.md:L280`-`L284`):

```csharp
modelBuilder.Entity<TramosPorRutum>(entity =>
{
    entity
        .HasNoKey()
        .ToView("tramos_por_ruta");
    // … sus tres columnas, con HasColumnName
});
```

El nombre `TramosPorRutum` lo eligió el *scaffold*, al pasar `tramos_por_ruta` a singular. Que lea vistas lo dice la página: «By default, all tables and views in the database schema are scaffolded into entity types» (*Reverse Engineering*); con Npgsql 10.0.3, medido. Lo que no escribió: `grep -rn "km_de_ruta\|registrar_tramo\|ck_tramos_superficie"` sobre `Datos/` termina con 1, sin una línea (`SALIDA.md:L355`-`L356`). La página dice que el *scaffold* «reads information about tables, columns, constraints, and indexes» y no nombra funciones ni procedimientos; que no lea la restricción `CHECK` es lo medido aquí y en EJ-N2.16 ([T-N2.8.2](#t-n2-8-2)), y la causa queda SIN VERIFICAR.

Lo propio, en `Tramo.Propio.cs`, escrito a mano (`SALIDA.md:L359`-`L365`):

```csharp
namespace LineaBase.Datos;

// La parte propia de la clase parcial: el scaffold escribe Tramo.cs y no toca este archivo.
public partial class Tramo
{
    public string Etiqueta => $"{Codigo}  {RutaCodigo}  km {KmInicio} a {KmFin}  {Superficie}";
}
```

Compila con 0 avisos y el programa lista los tres tramos con el contexto generado (`SALIDA.md:L368`-`L381`).

**Paso 3a: la base cambia, y se regenera.** Quien administra la base suma `ancho_m numeric(4,1)` (`sql/cambio-en-la-base-1.sql`). La misma orden, sin `--force`, se niega y nombra los cuatro archivos (rc 1, `SALIDA.md:L394`-`L395`). Con `--force` termina con 0, y el `diff` contra la copia de antes muestra lo que ganó cada archivo (`SALIDA.md:L409` y `L422`-`L424`):

```text
+    public decimal? AnchoM { get; set; }
…
+            entity.Property(e => e.AnchoM)
+                .HasPrecision(4, 1)
+                .HasColumnName("ancho_m");
```

`Tramo.Propio.cs` sigue en su lugar, el proyecto compila con 0 avisos y lista los tres tramos (`SALIDA.md:L430`-`L451`). Esto cierra lo que [T-N2.8.2](#t-n2-8-2) dejó SIN VERIFICAR en su paso 10: allí el *scaffold* estaba fuera de todo proyecto; aquí, dentro, las dos partes de la clase compilan juntas después de regenerar.

**Paso 3b: la base cambia otra vez, y la propiedad va a mano.** Se suma `observaciones varchar(200)` (`sql/cambio-en-la-base-2.sql`), y esta vez no se regenera: se escriben la propiedad y su columna en `Tramo.cs` (`SALIDA.md:L477`-`L479`):

```csharp
    [Column("observaciones")]
    [StringLength(200)]
    public string? Observaciones { get; set; }
```

Compila con 0 avisos y lista los tres tramos (`SALIDA.md:L485`-`L498`). Lo que el paso muestra por omisión: nada avisó que faltaba la propiedad. Si se olvida, el programa sigue andando y la columna no existe para él; el error se vería recién al leerla o escribirla (`SALIDA.md:L60`). Y la propiedad a mano quedó en un archivo que el *scaffold* reescribe: el próximo `--force` la borraría (deducción de la cita de «Repeated scaffolding»; el ejemplo no lo corrió). Las dos maneras no se mezclan sobre el mismo archivo.

**Paso 7: la clase primero, sobre la misma base.** Después de la línea base ([T-N2.8.5](#t-n2-8-5), pasos 4 a 6), manda la clase. Se agrega `FechaRelevamiento` a `Tramo` y la migración sale del modelo (`SALIDA.md:L748`-`L752`):

```csharp
migrationBuilder.AddColumn<DateOnly>(
    name: "fecha_relevamiento",
    table: "tramos",
    type: "date",
    nullable: true);
```

`database update` la aplica sobre la base heredada, `migrations list` muestra las dos migraciones y siguen los tres tramos (`SALIDA.md:L756`-`L773`). Es el mismo ciclo que EJ-N2.8 corre sobre la base del caso ([T-N2.3.1](#t-n2-3-1)).

**Lo que deja el ejemplo, por estrategia:**

| | Qué se cambió | Con qué orden | Qué lo comprueba |
| --- | --- | --- | --- |
| La base primero, regenerando (3a) | La base (`ancho_m`) | `dbcontext scaffold … --force` | El `diff` de lo generado; `Tramo.Propio.cs` compila |
| La base primero, a mano (3b) | La base (`observaciones`) | Ninguna: la propiedad en `Tramo.cs` | Compila y lista; nada avisa si falta |
| El camino mixto (4 a 6) | Nada: se anota la línea base | `migrations add`, `migrations script` | `migrations list` sin pendientes ([T-N2.8.5](#t-n2-8-5)) |
| La clase primero (7) | La clase (`FechaRelevamiento`) | `migrations add`, `database update` | La migración leída antes de aplicarla |

#### 5. Preguntas guía

- Te entregan una base que también escribe otro sistema, y te piden una aplicación que la lea. ¿Quién manda en el esquema, y qué orden corrés cuando el otro sistema agrega una columna?
  - *Pista:* el primer y el tercer bloque de [T-N2.8.4, parte 2](#t-n2-8-4), y los pasos 3a y 3b de la parte 4.
- Regenerás con `--force` y desaparece un método que habías agregado a `Tramo`. ¿Dónde tendría que haber estado, y qué hace el contexto generado para que la configuración propia también sobreviva?
  - *Pista:* la cuarta pieza de la orden, en el segundo bloque de [T-N2.8.4, parte 2](#t-n2-8-4), y `Tramo.Propio.cs` en el paso 2.
- Agregaste a mano la propiedad de una columna nueva. ¿Qué pasa con ella la próxima vez que alguien regenere, y qué te avisa si te olvidás de agregarla?
  - *Pista:* el paso 3b de [T-N2.8.4, parte 4](#t-n2-8-4) y la cita de «Scaffold once only».
- Alguien del equipo dice que EF Core tiene tres estrategias y que la tercera es dibujar el modelo. ¿Qué le contestás, y cuál es la tercera que sí podés usar?
  - *Pista:* el bloque «¿Y la tercera?» de [T-N2.8.4, parte 2](#t-n2-8-4).
- ¿Cuándo no aplica? En el caso de estudio no hay decisión que tomar: el esquema lo manda la migración ([T-N2.8.2](#t-n2-8-2), «Criterios de calidad»), y el *scaffold* sólo lee y compara. Tampoco aplica `EnsureCreated` como estrategia: es para pruebas y prototipos.
  - *Pista:* la fila «En el caso» de la tabla de [T-N2.8.4, parte 2](#t-n2-8-4) y [T-N2.3.3](#t-n2-3-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Uso las dos a la vez»: migraciones para las tablas nuevas y `scaffold --force` para las que cambia el otro sistema | Una fuente de verdad por base, escrita en el repositorio; si cambia, cambia una vez (el camino mixto) |
| La base primero, con la cadena y la clave escritas en la orden | La cadena desde la variable de entorno y `--no-onconfiguring` (0 `Password` en lo generado) |
| Se edita `Tramo.cs` generado y se regenera con `--force` | Lo propio en `Tramo.Propio.cs`, y la configuración propia en `OnModelCreatingPartial` |
| La propiedad a mano en el archivo generado, y después se regenera | O se regenera siempre, o se sigue a mano siempre, y está dicho cuál |
| «EF Core tiene tres estrategias: Code First, Database First y Model First» | Dos en EF Core (la clase primero y la base primero) más el camino mixto; Model First es de EF6 |

**Antipatrones.** Usar las dos estrategias sobre las mismas tablas; correr `migrations add` sobre un modelo que sigue a una base ajena; regenerar con `--force` sin mirar qué se pisa; tomar `EnsureCreated` por una estrategia; adoptar en el proyecto del caso el código del *scaffold* como modelo (el antipatrón de [T-N2.8.2](#t-n2-8-2) sigue en pie).

**Puntos clave.**
- Antes que la herramienta, se decide la fuente de verdad: la clase o la base.
- La clase primero cambia la base con migraciones; la base primero cambia el código, regenerando con `--force` o a mano.
- En la base primero, lo propio va en otra parte de la clase parcial; lo generado no se edita.
- La tercera que sirve en EF Core es el camino mixto: la base se lee una vez y desde ahí manda la clase ([T-N2.8.5](#t-n2-8-5)). Model First es de EF6.
- En el caso de estudio manda la clase.

#### 7. Anexo

La tabla de decisión es el artefacto del tema; se completa una vez por base, antes de escribir código:

| Campo | Pregunta que lo completa |
| --- | --- |
| Base | ¿Qué base es, quién la creó y quién más escribe en su esquema (otra aplicación, QGIS, un administrador)? |
| Fuente de verdad | ¿La clase o la base? ¿Quién lo decidió, y dónde quedó escrito? |
| Estrategia | ¿La clase primero, la base primero (regenerar o a mano) o el camino mixto? |
| Cuando cambia el otro lado | ¿Qué orden se corre, quién la corre y cómo se entera de que hubo un cambio? |
| Lo que se pierde | ¿Qué no viaja con esta estrategia (lo que la base no guarda, lo editado en lo generado, lo que el *scaffold* no lee)? |
| Comprobación | ¿Con qué se ve que el código y la base coinciden: `has-pending-model-changes`, una comparación del *scaffold*, el `diff` de dos esquemas? |

**Lista de verificación.**
- [ ] La fuente de verdad está escrita en el repositorio (el `README.md` o la especificación).
- [ ] Si manda la base: la orden del *scaffold* lleva la cadena desde el entorno y `--no-onconfiguring`, y lo propio está fuera de los archivos generados.
- [ ] Si manda la base y se sigue a mano: hay un aviso acordado de cada cambio en la base.
- [ ] Si manda la clase: ningún cambio del esquema se hace fuera de una migración.
- [ ] Si se pasó de una a otra: hay una línea base ([T-N2.8.5](#t-n2-8-5)), y desde ella no se vuelve a regenerar.

**Fuentes.**
- Microsoft Learn, [*Managing Database Schemas*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/), consultada el 2026-12-16.
- Microsoft Learn, [*Reverse Engineering - EF Core*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/scaffolding/), secciones «Repeated scaffolding» y «Scaffold once only», consultada el 2026-12-16.
- Microsoft Learn, [*Migrations Overview*](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/), consultada el 2026-12-16.
- Microsoft Learn, [*Creating a Model*](https://learn.microsoft.com/en-us/ef/ef6/modeling/) y [*Compare EF Core & EF6*](https://learn.microsoft.com/en-us/ef/efcore-and-ef6/), consultadas el 2026-12-16.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` (`README.md` y `SALIDA.md`, pasos 1 a 3 y 7, 2026-12-16; revisión `aa7a889`); [T-N2.8.2](#t-n2-8-2), paso 10 y «Criterios de calidad».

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

Es el «Test both paths before deployment» de la cita: la base existente, anotada, y la nueva, creada desde cero. `migrations list` sin pendientes y `has-pending-model-changes` sin cambios ([T-N2.3.3](#t-n2-3-3)) miran el modelo contra las migraciones, no contra la base: los dos dieron verde en EJ-N2.19 antes de la reposición (paso 6, `SALIDA.md:L710`-`L716`) y otra vez después (paso 8d, `L936`-`L942`). Lo que falta en la base nueva lo muestra sólo la comparación de los dos esquemas (paso 8b).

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

**EJ-N2.19 (ver [T-N2.8.4](#t-n2-8-4)), pasos 4 a 8.** La base `tramos` llega al paso 4 con el código del *scaffold* dentro del proyecto y dos columnas que sumó la base (`ancho_m` y `observaciones`). Dónde: `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/SALIDA.md`, pasos 4 a 8e (2026-12-16, EF Core 10.0.12, Npgsql 10.0.3, PostgreSQL 18.7; revisión `aa7a889`). Las tres bases viven en el mismo contenedor: `tramos`, la heredada; `tramos_nueva`, creada desde cero sin la reposición, y `tramos_nueva_2`, con ella (`SALIDA.md:L29`).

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
| Se vacían `Up` y `Down` de la primera migración, y otra computadora levanta una base sin tablas (deducción de la parte 2; no se corrió) | `Up` entero, anotado en la base existente; una base nueva lo ejecuta todo |
| Se inserta la fila del historial a mano, con un `MigrationId` copiado de memoria | El `INSERT` sale del `migrations script`, con el nombre y la versión que escribió la herramienta |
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
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.19-Base-Existente-Y-Linea-Base/` (`README.md` y `SALIDA.md`, pasos 4 a 8e, 2026-12-16; revisión `aa7a889`).
