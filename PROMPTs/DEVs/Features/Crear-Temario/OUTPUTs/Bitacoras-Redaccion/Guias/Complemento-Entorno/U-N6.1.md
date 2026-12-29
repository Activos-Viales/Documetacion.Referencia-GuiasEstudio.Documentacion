<a id="u-n6-1"></a>
## U-N6.1 Git y ramas cortas

Marca PPS: esencial

**Qué es.** El caso de estudio lo construyen tres personas sobre el mismo código. Esta unidad responde cómo trabajan sin pisarse y sabiendo quién cambió qué: un repositorio con historia, ramas cortas que entran revisadas, la clave de la base fuera del repositorio y, desde el primer día, la licencia, los autores y los avisos de terceros.

**Para quién.** Los tres practicantes del caso, desde el inicio (E7, antes de escribir código; es el incremento I0 del caso, el que va del problema a la lista de tareas; [escenarios](#mr-escenarios)<!-- etapa 6 -->), y en particular quien arma el repositorio que después se clona en otra computadora (E4, demostrar el sistema en una computadora que nunca lo tuvo). Sirve con los dos métodos, el desarrollo tradicional (línea B) y SDD (línea C) (contexto C1; [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Integrar un cambio propio a la rama principal con una rama corta y una revisión, sin versionar secretos, en un repositorio que declara su licencia, sus autores y sus avisos de terceros. Se comprueba reproduciendo EJ-N6.3 y con el punto 4 de la definición de terminado del Plan de Trabajo de la PPS: la funcionalidad «revisada», «integrada», «y el sistema levanta desde cero».

**Qué hay que saber antes.** Nada de otra guía: esta unidad va antes de la guía 1. Abrir una terminal, usar un editor e instalar git se dan por sabidos: ninguna unidad del temario los enseña. Crear una cuenta de GitHub, que hace falta para el pull request, tampoco tiene unidad: se da por sabido.

**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; esta guía la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para esta guía, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan.

**Temas.** [T-N6.1.1 Repositorio, commit, historia](#t-n6-1-1) · [T-N6.1.2 GitHub flow](#t-n6-1-2) · [T-N6.1.3 Secretos y `.gitignore`](#t-n6-1-3) · [T-N6.1.4 Licencia, autoría, avisos](#t-n6-1-4)

<a id="t-n6-1-1"></a>
### T-N6.1.1 Repositorio, commit, historia

Marca PPS: esencial · Escenarios: E7, E4 · Ejemplos: EJ-N6.3 (AC, con `SALIDA.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A crear el repositorio del caso, a guardar un cambio con autor y a leer en la historia quién cambió cada línea.

**Qué se necesita.** Una terminal, git y el SDK de .NET que fija el repositorio de guías (10.0.403); o, después de [U-N6.2](#u-n6-2), un contenedor de esa imagen, que trae los dos.

Tres personas que se pasan archivos por correo o por una carpeta compartida pierden pronto la pista de cuál es la versión buena y de quién cambió qué. Git resuelve eso con un registro: cada cambio guardado lleva autor, fecha y mensaje, y se puede volver a cualquiera. Esta sección arma ese registro para el caso y muestra cómo se lee. Las tres secciones siguientes trabajan sobre el mismo repositorio.

#### 2. Definición

**¿Cómo trabajan tres personas sobre el mismo código, sabiendo quién cambió qué?**

**Respuesta: con un repositorio de git, la carpeta `.git` que acompaña al código y guarda cada cambio con su autor.**

Resuelve tener una sola historia del proyecto, que cada integrante copia entera a su computadora. A esa copia se le dice **clon**. La carpeta con los archivos que editás es el **árbol de trabajo**: «The tree of actual checked out files» ([git-scm.com, *gitglossary*](https://git-scm.com/docs/gitglossary), consultado el 2026-12-09). **Qué no es:** una carpeta compartida. En la carpeta compartida hay una sola versión de cada archivo, la última que alguien guardó; en el repositorio está cada versión, con su autor.

**¿Qué paso deja asentado un cambio, con nombre y fecha, para poder volver a él?**

**Respuesta: el commit, una foto de los archivos con autor, fecha y mensaje.**

Git lo define como «A single point in the Git history; the entire history of a project is represented as a set of interrelated commits» (*gitglossary*, 2026-12-09). El autor sale de la configuración de cada computadora: «every Git commit uses this information, and it's immutably baked into the commits you start creating» ([git-scm.com, *First-Time Git Setup*](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup), 2026-12-09). Antes de guardar, `git add` elige qué cambios entran al próximo commit: esa selección se llama **índice**. **Qué no es:** un respaldo de la base de datos. El repositorio guarda código y documentos, no los datos que el sistema carga; el respaldo de la base es otro procedimiento, de [U-N2.6](#u-n2-6)<!-- etapa 6 -->. Tampoco es el autor de un dato del sistema: quién dio de alta un tramo lo registra la aplicación ([T-N2.5.1](#t-n2-5-1)<!-- etapa 6 -->), no git.

**¿Cómo sé quién escribió esta línea y en qué cambio?**

**Respuesta: leyendo la historia, con `git log` (los commits en orden) y `git blame` (el último commit que tocó cada línea).**

Resuelve la pregunta del equipo, «¿quién cambió qué?», sin preguntarle a nadie. **Qué no es:** el comentario que alguien deja en el código («lo cambió Bruno»), que nadie mantiene; la historia la escribe git en cada commit.

```mermaid
flowchart LR
  T["Árbol de trabajo<br/>(lo que editás)"] -->|git add| I["Índice<br/>(lo que va a entrar)"]
  I -->|git commit| H["Historia<br/>(commits con autor)"]
  H -->|git log, git blame| L["Quién cambió qué"]
```

El artefacto que deja esta sección, un repositorio con historia, es el que usa la pregunta siguiente: ¿cómo entra a esa historia el cambio de otra persona sin romper lo que ya anda? ([T-N6.1.2](#t-n6-1-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | El repositorio existe desde el primer día, antes del código: ahí se guardan también los documentos del problema y la lista de tareas | C1: en la línea C, además, la especificación, el plan y las tareas ([T-N6.1.2](#t-n6-1-2), metodología) |
| E4 | La otra computadora empieza clonando el repositorio: lo que no está en la historia no llega | C3: en el compromiso, el repositorio y su historia; nada fuera de él |
| E1, E2 | No aplica como escenario propio: el código del alta del tramo y del bacheo entra a la misma historia, con el mismo mecanismo | — |
| E3, E5, E6 | No aplica: la edición desde QGIS, la captura sin conexión y la revisión en oficina trabajan sobre los datos, no sobre el repositorio | — |

#### 4. Ejemplos concretos

**EJ-N6.3 (AC, con `SALIDA.md`).** Es el repositorio del caso con su primera historia, y sirve a las cuatro secciones de este capítulo: aquí se describe entero, y cada sección muestra su tramo. Demuestra un commit inicial que ya declara licencia, autores, avisos de terceros, `.gitignore` y `.env.example`; un `.env` que git se niega a versionar ([T-N6.1.3](#t-n6-1-3)); una rama corta que agrega una dependencia con su aviso ([T-N6.1.2](#t-n6-1-2), [T-N6.1.4](#t-n6-1-4)); y su integración. Precondiciones: git y el SDK 10.0.403, o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, que trae `git version 2.43.0`; conexión a nuget.org. Las tres personas, Ana Gómez, Bruno Díaz y Carla Ruiz, y sus correos de `example.com` son ILUSTRATIVO: inventados para el ejemplo.

Cómo se corre, desde la raíz del repositorio de guías, con bash (en Windows, Git Bash):

```bash
bash Ejemplos/Complementos/Entorno/EJ-N6.3/demostrar.sh /tmp/caso-ej-n6-3
```

El guion copia `repo/` a la carpeta destino y hace los pasos con git. Para que cada commit quede a nombre de una persona distinta, usa `git -c user.name=… -c user.email=…`. En tu computadora, el nombre se configura una sola vez: `git config --global user.name "…"` y `git config --global user.email …` (*First-Time Git Setup*, 2026-12-09).

Paso 1, el commit inicial de Ana. `git init -b main` crea el repositorio con la rama principal llamada `main`; `git add .` pone todo en el índice, y `git status --short` lo confirma: diez archivos con `A` (agregado), de `.env.example` a `src/Viales.Consola/Viales.Consola.csproj`. Después, el commit:

```bash
git init -b main
git add .
git status --short
git commit -m "Repositorio del caso: licencia, autores, avisos de terceros, .gitignore y .env.example"
```

De esos diez, cinco declaran el repositorio y se ven en las secciones siguientes: `LICENSE`, `AUTHORS.md` y `THIRD-PARTY-NOTICES.md` ([T-N6.1.4](#t-n6-1-4)), y `.gitignore` y `.env.example` ([T-N6.1.3](#t-n6-1-3)). Dos son la consola, `Program.cs` y su `.csproj` ([T-N6.1.3](#t-n6-1-3)). Los otros tres no se muestran en la guía, pero el repositorio los necesita:
- `README.md` presenta el repositorio: qué es y cómo se corre.
- `global.json` fija la versión del SDK, 10.0.403. Cómo y por qué se fija se ve en [T-N6.3.2](#t-n6-3-2).
- `Directory.Packages.props` fija en un solo archivo la versión de cada paquete NuGet, la biblioteca que el proyecto descarga. Por eso el `.csproj` nombra el paquete sin versión ([T-N6.1.4](#t-n6-1-4)): sin este archivo, ese `.csproj` no compila.

El guion copia `global.json` y `Directory.Packages.props` desde la raíz del repositorio de guías. Ese `Directory.Packages.props` fija también los paquetes de otras guías. Al caso, en esta unidad, le alcanza con esto:

```xml
<Project>
  <PropertyGroup>
    <!-- Las versiones de los paquetes se fijan aquí, no en cada .csproj. -->
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Npgsql.EntityFrameworkCore.PostgreSQL" Version="10.0.3" />
  </ItemGroup>
</Project>
```

Las dos líneas que importan son las mismas del archivo que usó la corrida: `ManagePackageVersionsCentrally` y la `PackageVersion` de Npgsql 10.0.3. Este archivo reducido no se corrió aparte: SIN VERIFICAR.

Resultado capturado, del paso 5 de la corrida: la historia con tres commits, de tres autores. El formato va entre comillas, como en el guion (`demostrar.sh`); sin ellas, git toma `%an` como otro argumento.

```text
$ git log --graph --format='%h %an  %s'
*   b1c99d7 Carla Ruiz  Integra feature/2-acceso-postgresql (revisó Carla Ruiz)
|\  
| * f33031e Bruno Díaz  Agrega el proveedor de PostgreSQL y su aviso de terceros
|/  
* 5f0bf7c Ana Gómez  Repositorio del caso: licencia, autores, avisos de terceros, .gitignore y .env.example
```

Cada línea es un commit: su identificador corto, el autor y el mensaje. Los identificadores cambian en cada corrida, porque incluyen la hora: los tuyos van a ser otros. Y quién escribió cada línea de un archivo:

```text
$ git blame --date=short THIRD-PARTY-NOTICES.md
^5f0bf7c (Ana Gómez  2026-12-09  1) # Avisos de terceros
...
^5f0bf7c (Ana Gómez  2026-12-09  7) | .NET (runtime `Microsoft.NETCore.App`) | 10.0.14, ...
f33031e1 (Bruno Díaz 2026-12-09  8) | Npgsql.EntityFrameworkCore.PostgreSQL | 10.0.3 | ...
```

Las líneas 1 a 7 son de Ana y las 8 a 10, de Bruno; los `...` son recortes de esta guía, y la salida entera está en `SALIDA.md`, §4.

Dónde: `Ejemplos/Complementos/Entorno/EJ-N6.3/` del repositorio de guías (`README.md`, `repo/`, `cambios/`, `demostrar.sh` y `SALIDA.md`). Corrida del 2026-12-09, imagen `mcr.microsoft.com/dotnet/sdk:10.0.403` (digest `sha256:212fe4cb…e61e`), SDK 10.0.403. La corrida partió del repositorio de guías en la revisión `79d501f`, que todavía no contiene el ejemplo; la revisión que lo contiene es `329bfb0`.

#### 5. Preguntas guía

- Abrís el repositorio y un archivo tiene una línea que no entendés: ¿con qué orden sabés quién la escribió y en qué commit, y qué leés después?
  *Pista:* parte 2, el tercer bloque; parte 4, la salida de `git blame` del paso 5.
- Te pasan un repositorio con un solo commit que dice «cambios» y 40 archivos: ¿qué no vas a poder responder dentro de un mes?
  *Pista:* parte 2, el segundo y el tercer bloque, y la primera fila de la parte 6.
- ¿Qué tendría que estar en la historia para que una persona que clona el repositorio en otra computadora no necesite preguntarte nada?
  *Pista:* parte 4, el paso 1, los diez archivos del commit inicial; parte 3, la fila E4.
- ¿Cuándo no aplica? Para guardar los datos de la base: eso es un respaldo ([U-N2.6](#u-n2-6)<!-- etapa 6 -->), no un commit.
  *Pista:* parte 2, el «qué no es» del segundo bloque, y la última fila de la parte 6.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Un commit por día, «avances», con todo lo que cambió | Un commit por cambio que se explica solo: «Agrega el proveedor de PostgreSQL y su aviso de terceros» |
| Los tres commitean como «usuario», el nombre por omisión de la computadora | Cada uno configuró su nombre y su correo antes del primer commit; `git log` distingue a las personas |
| El repositorio guarda el volcado de la base «por las dudas» | La base se respalda con su procedimiento; el repositorio guarda cómo crearla |

**Antipatrones.** Tratar el repositorio como un depósito de copias («versión final 2»); commitear sin leer `git status`; creer que la historia se puede corregir después sin costo.

**Puntos clave.**
- El repositorio es la historia completa; el clon es una copia entera de ella.
- Un commit guarda un cambio con autor, fecha y mensaje; el autor sale de la configuración de cada computadora.
- `git log` y `git blame` responden «quién cambió qué».
- No es un respaldo de la base.

#### 7. Anexo

Plantilla comentada del mensaje de un commit:

```text
<verbo y qué cambia, en una línea>           ¿Qué hace este cambio, dicho para quien lee la historia?

<por qué, si no es obvio; en otra línea>     ¿Qué no se entiende mirando sólo el cambio?
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Primera línea | ¿Qué hace este cambio, en una frase que empiece con un verbo? |
| Cuerpo (opcional) | ¿Por qué se hizo, y qué alternativa se descartó? |
| Autor (lo pone git) | ¿Está configurado mi nombre real en esta computadora? |

**Lista de verificación.**
- [ ] `git config user.name` y `git config user.email` devuelven tus datos antes del primer commit.
- [ ] `git status --short` muestra sólo lo que querés guardar.
- [ ] El mensaje dice qué hace el cambio, no «cambios».
- [ ] `git log` muestra a cada integrante con su nombre.

**Fuentes.**
- git-scm.com: [*gitglossary*](https://git-scm.com/docs/gitglossary) y [*First-Time Git Setup*](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup), consultadas el 2026-12-09.
- Repositorio de guías: `Ejemplos/Complementos/Entorno/EJ-N6.3/` (`demostrar.sh`, `SALIDA.md`).

<a id="t-n6-1-2"></a>
### T-N6.1.2 GitHub flow

Marca PPS: esencial · Escenarios: E7, E4 · Ejemplos: EJ-N6.1 (E: guía práctica, sin salida propia); EJ-N6.3 (AC: rama e integración capturadas; el pull request, con la publicación)

#### 1. Resumen ejecutivo

**Qué se aprende.** A llevar un cambio a la rama principal por una rama corta, con otra persona que lo revisa antes de integrarlo, y a borrar la rama al terminar.

**Qué se necesita.** El repositorio de [T-N6.1.1](#t-n6-1-1). Para el pull request, el repositorio publicado en GitHub y una cuenta por integrante.

Si los tres escriben directo sobre la rama principal, cualquier error de uno rompe el trabajo de los otros dos, y nadie mira el cambio antes de que entre. GitHub flow ordena eso con una regla simple: la rama principal siempre anda, y todo cambio llega por una rama corta que otra persona revisa. El Plan de Trabajo de la PPS pone el límite de tamaño: rama de «≤ 8 h de trabajo del autor y ≤ 7 días corridos», y la revisión de «un compañero». Pide «los dos (uno el referente)» si el cambio toca el esquema, la seguridad o las capas, y también en «todas las del 1.er incremento»: las revisiones del primer tramo del caso. El referente es el integrante a cargo de ese tema, porque en el Plan cada practicante es referente de uno.

#### 2. Definición

**¿Dónde hago mi cambio para que, mientras lo escribo, no afecte lo que ya anda en la línea común?**

**Respuesta: en una rama, una línea de desarrollo que sale de la principal y avanza aparte.**

Git la define así: «A "branch" is a line of development» (*gitglossary*, 2026-12-09). La rama principal del caso se llama `main`. Juntar una rama con otra es **integrar**, *merge* en git: «To bring the contents of another branch (possibly from an external repository) into the current branch» (*gitglossary*, 2026-12-09). **Qué no es:** una copia de la carpeta. La rama comparte la historia hasta el punto en que salió y sólo guarda lo nuevo.

**¿Cómo entra mi cambio a la línea común sin romperla y con otro que lo mire?**

**Respuesta: con GitHub flow, una rama corta por cambio que entra a `main` por un pull request revisado.**

«GitHub flow is a lightweight, branch-based workflow» ([docs.github.com, *GitHub flow*](https://docs.github.com/en/get-started/using-github/github-flow), consultado el 2026-12-09). Un **pull request** (PR) es un pedido de integración que otros revisan en GitHub: «Pull requests are proposals to merge code changes into a project» ([docs.github.com, *About pull requests*](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests), 2026-12-09). Los seis pasos de la documentación son «Create a branch», «Make changes», «Create a pull request», «Address review comments», «Merge your pull request» y «Delete your branch» (*GitHub flow*, 2026-12-09); la guía práctica de GitHub flow de Lab-Documentos los resume en castellano (`Guides/GitFlow/Git-Flow-Guides/GitHubFlow-Practice-Guide/Guia-Practica-GitHubFlow.md:L76-L80`, revisión `19fa5b9`). La rama `main` se puede proteger para que no entre nada sin aprobación: GitHub permite exigir «a specific number of approving reviews» antes del merge ([docs.github.com, *About protected branches*](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), 2026-12-09). La plantilla del PR como archivo del repositorio, `CODEOWNERS` y el ruleset de la rama principal están en [U-N14.6](#u-n14-6)<!-- etapa 6 --> (guía 8).

**Qué no es:** GitFlow, el modelo con ramas de larga vida, como `develop` y `release/x.y`, para software que mantiene varias versiones a la vez. La guía de estándares de modelos de ramas de Lab-Documentos lo trabaja, y resume la nota de 2020 de su autor: para un equipo «que hace entrega continua» sugiere «un flujo mucho más simple, como GitHub Flow» (`Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Estandares-Modelo-Ramas.md:L628-L629`, revisión `19fa5b9`). Esa nota no es el motivo de esta guía: el motivo es que el Plan de Trabajo pide «ramas cortas y revisión». GitFlow queda como lectura opcional.

```mermaid
gitGraph
   commit id: "Ana: commit inicial"
   branch feature-2
   checkout feature-2
   commit id: "Bruno: proveedor y aviso"
   checkout main
   merge feature-2 id: "Carla: revisa e integra"
```

La rama nace de `main`, recibe el cambio de Bruno y vuelve a `main` cuando Carla lo aprueba; después se borra. En el ejemplo la rama se llama `feature/2-acceso-postgresql`; el diagrama la acorta. El artefacto de esta sección, una rama corta integrada, es el que usa la pregunta siguiente: si la rama viaja a GitHub para el PR, ¿qué no puede viajar con ella? ([T-N6.1.3](#t-n6-1-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Cada tarea de la lista se vuelve una rama y un PR; el tamaño de la tarea respeta las 8 h | C1: en la línea B, la historia y sus criterios ([U-N7.3](#u-n7-3)<!-- etapa 6 -->, [U-N7.4](#u-n7-4)<!-- etapa 6 -->); en la línea C, también la especificación, el plan y las tareas ([U-N8.3](#u-n8-3)<!-- etapa 6 -->) |
| E4 | Lo que se demuestra en otra computadora es `main`: sólo lo integrado y revisado | C3: en el compromiso, ramas y PR sin integración continua (CI: GitHub compila y prueba solo cada PR); la CI que marca un PR en rojo cuando falla es opcional ([U-N6.6](#u-n6-6)) |
| E1, E2 | No aplica como escenario propio: el alta del tramo y la del bacheo llegan a `main` por este mismo camino | — |
| E3, E5, E6 | No aplica: no agregan una regla de ramas propia | — |

En C1, las líneas B y C difieren en qué viaja en la rama. En la línea B, la historia se vuelve una rama y un PR, y el revisor usa sus criterios de aceptación. En la línea C, la especificación, el plan y las tareas se versionan con el código, y cada tarea es una rama corta. Esta guía no enseña historias ni especificaciones: remite a la guía 3 y a la guía 5.

#### 4. Ejemplos concretos

**EJ-N6.1 (E: guía práctica, sin salida propia).** Demuestra los seis pasos con tres personas que rotan los roles de autor, revisor y verificador. Es el escenario 01, «Funcionalidad nueva», de la guía práctica de GitHub flow de Lab-Documentos (`Guia-Practica-GitHubFlow.md:L338-L418`; la rotación, `L130-L145`). Usa la aplicación de práctica de ese laboratorio, no el caso de estudio. Precondiciones: su escenario 00 terminado, con `main` protegida (`L347-L350`). De ese escenario 00, el caso toma el repositorio y la rama protegida; el pipeline, la secuencia automática de compilar y probar que ese escenario configura, queda para [U-N6.6](#u-n6-6). Resultado esperado: un PR aprobado e integrado y la rama borrada; la guía da los pasos y no trae una salida capturada. Dónde: `Guides/GitFlow/Git-Flow-Guides/GitHubFlow-Practice-Guide/Guia-Practica-GitHubFlow.md`, en el repositorio público Lab-Documentos, revisión `19fa5b9`.

**EJ-N6.3, la rama corta (ver [T-N6.1.1](#t-n6-1-1)).** Bruno agrega el proveedor de PostgreSQL en una rama, y Carla la integra. El nombre sigue la convención `feature/` con el número de la tarea adelante, que usa la guía práctica (`L376-L379`); la documentación de GitHub sólo pide un nombre corto y descriptivo.

```bash
git switch -c feature/2-acceso-postgresql      # crea la rama y se pasa a ella
# ... Bruno hace el cambio (en el ejemplo, aplica cambios/0001-acceso-postgresql.patch)
git add -A
git commit -m "Agrega el proveedor de PostgreSQL y su aviso de terceros"
git log --oneline main..feature/2-acceso-postgresql   # lo que la rama tiene y main no
git switch main
git merge --no-ff feature/2-acceso-postgresql -m "Integra feature/2-acceso-postgresql (revisó Carla Ruiz)"
git branch -d feature/2-acceso-postgresql
```

`--no-ff` deja un commit de integración aunque no haga falta: «create a merge commit in all cases, even when the merge could instead be resolved as a fast-forward» ([git-scm.com, *git-merge*](https://git-scm.com/docs/git-merge), 2026-12-09). El *fast-forward* es el caso en que `main` no avanzó desde que salió la rama: git sólo corre `main` hasta el último commit de la rama, sin commit nuevo, y en la historia no queda rastro de la rama. Con `--no-ff`, la historia muestra que hubo una rama y quién la integró. Resultado capturado: `main..feature/2-acceso-postgresql` lista un solo commit; el merge responde «Merge made by the 'ort' strategy.» con `2 files changed, 8 insertions(+)`; y `git branch -d` responde «Deleted branch feature/2-acceso-postgresql (was f33031e).». La historia en forma de grafo está en [T-N6.1.1](#t-n6-1-1).

**Lo que este ejemplo no muestra.** La integración se hizo en local. En GitHub, el paso 4 del ejemplo, la integración, se hace desde el PR, con la revisión de Carla registrada y el merge desde el PR: se captura cuando se publique el repositorio de guías, y hasta entonces esta guía no describe su salida. Dónde: `Ejemplos/Complementos/Entorno/EJ-N6.3/SALIDA.md`, §2 a §4.

#### 5. Preguntas guía

- Tu tarea va a llevar unas 20 horas: ¿cómo la partís para que cada rama respete las 8 h del Plan, y qué integra cada parte?
  *Pista:* parte 1, el límite de tamaño del Plan; parte 3, la fila E7, y la última fila de la parte 6.
- Te piden revisar un PR que toca el esquema de la base: ¿cuántos revisores necesita según el Plan, y qué mirás antes de aprobar?
  *Pista:* parte 1, la revisión que pide el Plan, y el campo «Revisores» de la plantilla del anexo.
- Una rama lleva diez días abierta: ¿qué riesgo corre, y qué hacés con ella?
  *Pista:* parte 1, los 7 días corridos; parte 2, el «qué no es» del segundo bloque, y la primera fila de la parte 6.
- ¿Cuándo no aplica? En la prueba exploratoria: el Plan de Trabajo la acota a «≤ 4 h en rama sin integrar». Esa rama no entra a `main`: lo que se aprende de ella entra después, como un cambio nuevo, con su propia rama corta.
  *Pista:* parte 6, los antipatrones: integrar la prueba exploratoria.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una rama `ana` que vive todo el cuatrimestre | Una rama por tarea, `feature/2-acceso-postgresql`, borrada al integrarse |
| El autor aprueba e integra su propio PR | Otra persona revisa; `main` protegida exige la aprobación si el plan lo hace cumplir ([T-N14.6.4](#t-n14-6-4)<!-- etapa 6 -->) |
| Un PR con 40 archivos «para no abrir tantos» | Un PR que se revisa en el día; si no, se parte |

**Antipatrones.** Escribir directo en `main`; dejar ramas integradas sin borrar; usar ramas de versión (`release/…`) sin necesitarlas; integrar la prueba exploratoria «porque ya anda».

**Puntos clave.**
- `main` siempre anda; todo cambio llega por una rama corta y un PR revisado.
- Rama de 8 h de trabajo y 7 días corridos como máximo; un revisor. Son dos, uno de ellos el referente, si el cambio toca esquema, seguridad o capas, o si es del primer incremento.
- Integrada la rama, se borra.
- No es GitFlow: el proyecto no mantiene varias versiones a la vez.

#### 7. Anexo

Plantilla comentada de la descripción de un PR:

```markdown
## Qué cambia            <!-- ¿Qué tarea cierra, en una frase? -->
## Cómo se prueba        <!-- ¿Qué tiene que hacer el revisor para verlo andar? -->
## Avisos de terceros    <!-- ¿Agrega un componente? ¿Está su fila en THIRD-PARTY-NOTICES.md? -->
## Revisores             <!-- ¿Toca esquema, seguridad o capas, o es del primer incremento? Entonces, dos (uno, el referente). -->
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Nombre de la rama | ¿Qué tarea es, y se entiende sin abrir el tablero? |
| Qué cambia | ¿Qué criterio de aceptación cumple? |
| Cómo se prueba | ¿Qué orden corre el revisor, y qué tiene que ver? |
| Revisores | ¿El cambio pide uno o dos? Si son dos, ¿está el referente? |

**Lista de verificación.**
- [ ] La rama salió de `main` actualizada y no supera las 8 h de trabajo ni los 7 días.
- [ ] `git log --oneline main..<rama>` muestra sólo los commits de esta tarea.
- [ ] Revisó otra persona; dos, uno de ellos el referente, si toca esquema, seguridad o capas, o si es del primer incremento.
- [ ] Integrada, la rama se borró.

**Fuentes.**
- docs.github.com: [*GitHub flow*](https://docs.github.com/en/get-started/using-github/github-flow), [*About pull requests*](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) y [*About protected branches*](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches); git-scm.com: [*git-merge*](https://git-scm.com/docs/git-merge) y [*gitglossary*](https://git-scm.com/docs/gitglossary). Consultadas el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/GitFlow/Git-Flow-Guides/GitHubFlow-Practice-Guide/Guia-Practica-GitHubFlow.md` y `Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Estandares-Modelo-Ramas.md`.
- Repositorio de guías: `Ejemplos/Complementos/Entorno/EJ-N6.3/` (`SALIDA.md`, pasos 3 a 5).

<a id="t-n6-1-3"></a>
### T-N6.1.3 Secretos y `.gitignore`

Marca PPS: esencial · Escenarios: E4, E7 · Ejemplos: EJ-N6.3 (AC, con `SALIDA.md`; ver [T-N6.1.1](#t-n6-1-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A dejar fuera del repositorio la contraseña de la base y lo que genera la compilación, y a ver cómo git se niega a versionarlos.

**Qué se necesita.** El repositorio de [T-N6.1.1](#t-n6-1-1).

Cuando la rama viaja a GitHub, viaja todo lo que está en sus commits. Si entre ellos hay un archivo con la contraseña de la base, la tiene cualquiera que clone, y queda en la historia aunque después se borre. El Plan de Trabajo de la PPS pide «secretos fuera del repositorio» y, aparte, propone que el repositorio sea privado: una cosa no reemplaza a la otra. Esta sección muestra dónde va la contraseña y cómo `.gitignore` impide subirla por error.

#### 2. Definición

**¿Dónde va la contraseña de la base si el repositorio no puede tenerla?**

**Respuesta: en un archivo `.env` local, que cada integrante crea en su computadora y que git ignora; el programa la lee como variable de entorno.**

Una **variable de entorno** es un valor con nombre que el sistema operativo le pasa al programa cuando lo arranca, por ejemplo `POSTGRES_PASSWORD`. Resuelve que la clave esté donde se usa y no viaje con el clon. Lo que sí viaja es `.env.example`: los mismos nombres, sin secretos, para que quien clona sepa qué completar. La clave va vacía; el usuario y el nombre de la base, que no son secretos, pueden llevar un valor de ejemplo. **Qué no es:** un archivo de configuración versionado con la clave «de prueba». Esa clave termina siendo la de todos, y queda en la historia. Tampoco alcanza con un repositorio privado: el Plan pide las dos cosas. Dónde vive el secreto cuando corre la API y cómo lo lee el código es de [T-N3.5.2](#t-n3-5-2)<!-- etapa 6 -->; esta sección dice qué no entra al repositorio.

**¿Cómo le digo a git qué archivos no tiene que guardar nunca, aunque estén en la carpeta?**

**Respuesta: con `.gitignore`, un archivo versionado que lista patrones de archivos y carpetas que git no agrega.**

«A `gitignore` file specifies intentionally untracked files that Git should ignore» ([git-scm.com, *gitignore*](https://git-scm.com/docs/gitignore), consultado el 2026-12-09). En el caso, ignora `.env` y lo que genera la compilación, `bin/` y `obj/`, que cada computadora vuelve a generar. **Qué no es:** un borrado. Si un archivo ya estaba en un commit, `.gitignore` no lo saca: «Files already tracked by Git are not affected» (*gitignore*, 2026-12-09). Para dejar de seguirlo hay que sacarlo del índice con `git rm --cached` (misma página). Y si era una clave, ya se filtró: GitHub indica «first revoke or rotate the secret», es decir, darla de baja o cambiarla ([docs.github.com, *Removing sensitive data from a repository*](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), 2026-12-09).

Lo mismo vale para los datos: el Plan de Trabajo pide «datos reales fuera del repo o conjunto ficticio». El artefacto de esta sección, un `.gitignore` y un `.env.example`, lo usa la pregunta siguiente: con lo que sí entra, ¿cómo sabe quien lo recibe de quién es cada parte? ([T-N6.1.4](#t-n6-1-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | En la otra computadora, el primer paso después de clonar es copiar `.env.example` a `.env` y completar la clave: el clon no la trae | C3: en el compromiso, la contraseña de la base; la clave de firma de tokens es de la guía 1 ([U-N3.5](#u-n3-5)<!-- etapa 6 -->) |
| E7 | La regla se fija antes del primer commit: el `.gitignore` entra en el commit inicial | C1: igual en las líneas B y C; en la línea C, la especificación tampoco lleva claves ni datos reales |
| E1, E2 | No aplica como escenario propio: la API que da de alta tramos y bacheos lee la misma variable ([T-N3.5.2](#t-n3-5-2)<!-- etapa 6 -->) | — |
| E3, E5, E6 | No aplica: no agregan secretos al repositorio | — |

#### 4. Ejemplos concretos

**EJ-N6.3, secretos fuera (ver [T-N6.1.1](#t-n6-1-1)).** Demuestra que `.env` queda fuera y que git rechaza agregarlo. La clave `clave-local-de-prueba` es ILUSTRATIVO. Los tres archivos que se escriben a mano:

```gitignore
# Lo que no entra al repositorio.

# Secretos locales: .env tiene las claves de tu equipo. La plantilla .env.example sí entra.
.env

# Lo que genera la compilación de .NET: se vuelve a generar en cada equipo.
bin/
obj/

# Configuración personal de los editores.
.vs/
.vscode/
*.user
```

```bash
# .env.example — Plantilla de las variables de entorno del caso. Copiala a .env y completá los valores.
# .env no se versiona (ver .gitignore); esta plantilla sí, y nunca lleva claves.
POSTGRES_USER=viales
POSTGRES_PASSWORD=
POSTGRES_DB=viales
```

```csharp
// src/Viales.Consola/Program.cs
// La clave de la base llega por una variable de entorno, nunca desde el repositorio.
var clave = Environment.GetEnvironmentVariable("POSTGRES_PASSWORD");

Console.WriteLine(string.IsNullOrEmpty(clave)
    ? "Falta POSTGRES_PASSWORD: copiá .env.example a .env y completalo."
    : "POSTGRES_PASSWORD está definida (el valor no se muestra).");
```

En `.env.example`, la primera línea del archivo real es el comentario, sin el nombre del archivo; aquí se agregó para ubicarlo. Los nombres de las variables son los mismos que lee la imagen de PostGIS de [U-N6.2](#u-n6-2). La consola se crea con `dotnet new console`; su `.csproj` lo genera la plantilla y no se copia aquí.

Pasos y resultado capturado:

```bash
cp .env.example .env          # y se completa POSTGRES_PASSWORD
dotnet build src/Viales.Consola -nologo -v q                                         # compila una vez
dotnet run --project src/Viales.Consola --no-build                                   # sin cargar .env
(set -a; . ./.env; set +a; dotnet run --project src/Viales.Consola --no-build)     # con .env cargado
git status --short --ignored
git check-ignore -v .env src/Viales.Consola/bin src/Viales.Consola/obj
```

`--no-build` hace que `dotnet run` use lo que ya compiló `dotnet build`, sin volver a compilar. Sin cargar `.env`, la consola escribe «Falta POSTGRES_PASSWORD: copiá .env.example a .env y completalo.»; con el archivo cargado, «POSTGRES_PASSWORD está definida (el valor no se muestra).». En bash, `set -a` hace que las variables que se leen de `.env` pasen al programa. `git status --short --ignored` marca con `!!` lo ignorado: `.env`, `src/Viales.Consola/bin/` y `src/Viales.Consola/obj/`. Y `git check-ignore -v` dice qué línea del `.gitignore` ignora cada uno:

```text
.gitignore:4:.env	.env
.gitignore:7:bin/	src/Viales.Consola/bin
.gitignore:8:obj/	src/Viales.Consola/obj
```

**La falla provocada.** Si alguien intenta versionar el `.env`, git lo rechaza y sale con código 1, el número que devuelve una orden al terminar: 0 dice que salió bien.

```text
$ git add .env
The following paths are ignored by one of your .gitignore files:
.env
hint: Use -f if you really want to add them.
hint: Turn this message off by running
hint: "git config advice.addIgnoredFile false"
[rc=1]
```

`git status --short`, después, no muestra nada: no queda nada preparado para el próximo commit. ⚠ **Trampa:** la pista ofrece `-f`, que fuerza el agregado. Con un `.env`, la respuesta correcta es no usarla. Cómo se carga el `.env` en PowerShell no se corrió en esta guía: SIN VERIFICAR. Dónde: `Ejemplos/Complementos/Entorno/EJ-N6.3/SALIDA.md`, §4, paso 2.

#### 5. Preguntas guía

- ¿Qué archivo de este cambio no debería estar en el repositorio? Mirá `git status --short` antes de cada commit y respondé por cada línea.
  *Pista:* parte 4, la salida de `git status --short --ignored` y de `git check-ignore`; el anexo, la pregunta de cada patrón.
- Encontrás `Password=…` en un `appsettings.json` que ya está en `main`: ¿qué hacés primero, y por qué agregar el archivo a `.gitignore` no alcanza?
  *Pista:* parte 2, el «qué no es» del segundo bloque, y la última fila de la parte 6.
- Un compañero nuevo clona y la aplicación dice que falta una variable: ¿dónde tendría que encontrar qué variables hacen falta?
  *Pista:* parte 2, el primer bloque, `.env.example`; parte 3, la fila E4.
- ¿Cuándo no aplica? A los valores que no son secretos ni dependen de cada computadora, como el nombre de la base del ejemplo: pueden ir en el repositorio. La regla es para lo que, filtrado, deja entrar a alguien.
  *Pista:* parte 2, el primer bloque: qué lleva `.env.example` además de la clave vacía.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `appsettings.json` versionado con la contraseña «de prueba» | `.env.example` versionado sin secretos, con la clave vacía; `.env` ignorado |
| «El repo es privado, no pasa nada» | Secretos fuera aun con repositorio privado, como pide el Plan |
| Se agregó `.env` al `.gitignore` después de commitearlo, y listo | Se cambió la clave, se sacó el archivo del índice con `git rm --cached` y recién entonces se ignoró |

**Antipatrones.** Usar `git add -f` para «arreglar» el rechazo; imprimir la clave en la consola para ver si llegó; versionar `bin/` y `obj/`; copiar datos reales del organismo «para probar».

**Puntos clave.**
- La clave vive en `.env`, local; el repositorio lleva `.env.example`, sin secretos.
- `.gitignore` evita que entre, pero no saca lo que ya entró.
- Una clave que llegó a un commit se da por filtrada: se cambia.
- Repositorio privado y secretos fuera son dos reglas distintas.

#### 7. Anexo

Plantilla comentada (la de `.gitignore` toma las preguntas del anexo A.18 de la guía de metodología de entorno de Lab-Documentos, `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md:L3096-L3108`, revisión `19fa5b9`):

```gitignore
# ¿Qué archivo tiene claves de esta computadora?        -> .env
.env
# ¿Qué genera la compilación dentro del árbol?          -> bin/, obj/
bin/
obj/
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Cada patrón de `.gitignore` | ¿Qué se genera, o qué es personal de esta computadora? |
| Cada variable de `.env.example` | ¿Qué nombre lee el programa, y qué valor tiene que poner cada uno? |
| El valor en `.env.example` | ¿Es un secreto? Entonces, vacío: no hay nada después del `=`. Si no lo es, ¿sirve de ejemplo? |

**Lista de verificación.**
- [ ] `.gitignore` entra en el commit inicial, con `.env`, `bin/` y `obj/`.
- [ ] `.env.example` lista todas las variables, y las claves van vacías.
- [ ] `git status --short --ignored` marca `!!` en `.env`.
- [ ] `git add .env` es rechazado.

**Fuentes.**
- git-scm.com: [*gitignore*](https://git-scm.com/docs/gitignore); docs.github.com: [*Removing sensitive data from a repository*](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository). Consultadas el 2026-12-09.
- Lab-Documentos (repositorio público), revisión `19fa5b9`: `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` (`GEN`), anexo A.18.
- Repositorio de guías: `Ejemplos/Complementos/Entorno/EJ-N6.3/` (`repo/.gitignore`, `repo/.env.example`, `SALIDA.md`, paso 2).

<a id="t-n6-1-4"></a>
### T-N6.1.4 Licencia, autoría, avisos

Marca PPS: esencial · Escenarios: E4, E7 · Ejemplos: EJ-N6.3 (AC, con `SALIDA.md`; ver [T-N6.1.1](#t-n6-1-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A declarar en el repositorio, desde el primer commit, bajo qué licencia se usa el código, quiénes lo escribieron y qué componentes de terceros trae, y a sumar el aviso en la misma rama que agrega un componente.

**Qué se necesita.** El repositorio de [T-N6.1.1](#t-n6-1-1) y la rama corta de [T-N6.1.2](#t-n6-1-2).

El sistema lo va a recibir el organismo, y va a seguir usándolo cuando los practicantes ya no estén. Para usarlo, modificarlo o instalarlo en otra computadora necesita saber dos cosas: con qué permiso puede usar el código propio y qué condiciones traen las piezas ajenas. El Plan de Trabajo de la PPS lo pide desde el inicio: «licencia, autores y atribución desde el primer aporte». Esta sección arma los tres archivos y muestra cómo crece el de avisos cuando entra una dependencia.

#### 2. Definición

**¿Cómo sabe quien recibe el sistema de quién es cada parte y bajo qué licencia?**

**Respuesta: por tres archivos en la raíz del repositorio, uno por cada parte de la pregunta: la licencia del código propio, los autores y los avisos de terceros.**

Los tres se leen sin git y sin preguntarle a nadie. Las tres preguntas que siguen arman uno cada una.

**¿Cómo sabe quien recibe el sistema con qué permiso puede usar, cambiar y redistribuir el código que escribimos?**

**Respuesta: por la licencia, el archivo `LICENSE` en la raíz del repositorio.**

Resuelve que el permiso esté escrito y no dependa de preguntarle a nadie. El Plan pide que todo lo que se entrega tenga una licencia aprobada por la OSI (Open Source Initiative, la organización que mantiene la lista de licencias de código abierto). El ejemplo usa MIT, que la OSI muestra como «Open Source Initiative Approved License» ([opensource.org, *The MIT License*](https://opensource.org/license/mit), consultado el 2026-12-09); el Plan no fija cuál, así que la elección es criterio de esta guía. **Qué no es:** la licencia de las herramientas de desarrollo, como git, que se usan para construir pero no se entregan.

**¿Cómo queda escrito quiénes hicieron el sistema, más allá de la historia de git?**

**Respuesta: en un archivo de autores, `AUTHORS.md`, con nombre, correo y rol de cada uno.**

Resuelve el «autores» del Plan en un lugar que se lee sin git. **Qué no es:** el autor de cada commit, que registra quién cambió cada línea ([T-N6.1.1](#t-n6-1-1)). El archivo dice quién es parte del equipo; la historia, quién hizo qué. El nombre `AUTHORS.md` es criterio de esta guía: el Plan pide los autores, no el nombre del archivo.

**¿Cómo sabe quien recibe el sistema qué piezas ajenas trae, y qué condiciones tiene cada una?**

**Respuesta: por el archivo de avisos de terceros, `THIRD-PARTY-NOTICES.md`: una fila por componente, con su versión y su licencia, verificada en su fuente.**

Resuelve la «atribución». El Plan lo dice con estas palabras: los componentes que fijen los practicantes quedan «Registrados en el archivo de avisos de terceros», con licencia «verificada en su fuente oficial». También pide conservar los avisos de lo que se entrega: .NET (MIT) y la imagen de la base, PostgreSQL y PostGIS («Conservar los avisos / ver GPL»). **Qué no es:** la lista de paquetes del `.csproj`. Esa lista trae sólo lo que pediste; un paquete trae otros, y esos también se entregan.

El artefacto de esta sección, un repositorio que declara licencia, autores y avisos, es el que se clona en [U-N6.2](#u-n6-2) y [U-N6.3](#u-n6-3) y el que recibe el organismo.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | Quien instala en otra computadora sabe qué está instalando y con qué condiciones; la imagen de la base, PostgreSQL con PostGIS, suma su fila cuando entra al repositorio del caso, con la misma regla | C3: en el compromiso, .NET, el proveedor de PostgreSQL y la imagen de la base; lo que sumen los Bloques 1 y 2, el alcance que sigue al compromiso de 60 h, en la rama que lo agrega |
| E7 | Los tres archivos van en el commit inicial, antes del primer código | C1: igual en las líneas B y C. En la línea C, si un asistente propone un paquete, el aviso lo verifica una persona |
| E1, E2 | No aplica como escenario propio: cada paquete que agreguen sus ramas suma su fila, con este mismo mecanismo | — |
| E3, E5, E6 | No aplica: QGIS es una herramienta del técnico y no se entrega con el sistema | — |

#### 4. Ejemplos concretos

**EJ-N6.3, licencia, autores y avisos (ver [T-N6.1.1](#t-n6-1-1)).** Demuestra los tres archivos en el commit inicial y el aviso que entra con la dependencia, en la misma rama. `LICENSE` es el texto MIT: el de la licencia de .NET, que la corrida leyó (`SALIDA.md`, §5), con la línea de copyright cambiada según el formato de opensource.org, «Copyright <YEAR> <COPYRIGHT HOLDER>». La línea del ejemplo:

```text
Copyright (c) 2026 Los autores del repositorio del caso (ver AUTHORS.md)
```

El resto del texto se copia sin cambios: está completo en `repo/LICENSE`. Los dos archivos que se escriben a mano, en su estado del commit inicial:

```markdown
# Autores

Quienes aportaron a este repositorio. Los nombres y los correos son ILUSTRATIVO: los del ejemplo son inventados.

| Nombre | Correo | Rol en el equipo |
| --- | --- | --- |
| Ana Gómez | ana.gomez@example.com | practicante |
| Bruno Díaz | bruno.diaz@example.com | practicante |
| Carla Ruiz | carla.ruiz@example.com | practicante |
```

```markdown
# Avisos de terceros

Los componentes de terceros que este repositorio usa y entrega, con su licencia. Cada componente nuevo entra en la misma rama que lo agrega.

| Componente | Versión | Licencia | Dónde se verificó | Se entrega |
| --- | --- | --- | --- | --- |
| .NET (runtime `Microsoft.NETCore.App`) | 10.0.14, el que trae el SDK 10.0.403 | MIT | `LICENSE.txt` de la instalación de .NET | sí, con la aplicación |
```

El *runtime* es la parte de .NET que ejecuta la aplicación y viaja con ella; el SDK, además, compila, y queda en la computadora de desarrollo. La versión 10.0.14 salió de `dotnet --list-runtimes` en la misma imagen (`SALIDA.md`, §5).

**La rama que agrega un componente.** Bruno suma el proveedor de PostgreSQL para Entity Framework Core en el `.csproj` de la consola. Entity Framework Core (EF Core) es la biblioteca de .NET que guarda y lee objetos en tablas de una base, y se ve en la guía 1; el proveedor es el paquete que le permite hablar con PostgreSQL en particular. Aquí sólo importa como dependencia nueva:

```xml
  <ItemGroup>
    <!-- Sin versión: la fija Directory.Packages.props, en la raíz. -->
    <PackageReference Include="Npgsql.EntityFrameworkCore.PostgreSQL" />
  </ItemGroup>
```

La versión, 10.0.3, la fija `Directory.Packages.props`, en la raíz ([T-N6.1.1](#t-n6-1-1)). Qué versión elegir y cuándo cambiarla lo trabaja la guía 1 ([T-N1.7.3](#t-n1-7-3)<!-- etapa 6 -->); no hace falta para esta unidad. Para saber qué entra de verdad, se listan también los paquetes que trae ese paquete, los transitivos:

```bash
dotnet list src/Viales.Consola package --include-transitive
```

Resultado capturado: un paquete pedido, `Npgsql.EntityFrameworkCore.PostgreSQL 10.0.3`, y catorce transitivos: `Npgsql 10.0.3` y trece `Microsoft.*` en la versión 10.0.4. La licencia de cada uno se leyó en el `.nuspec`, el archivo de descripción que trae cada paquete en la caché de NuGet, la carpeta donde NuGet guarda lo que descarga: `PostgreSQL` para los dos de Npgsql y `MIT` para los trece de Microsoft. Con eso, Bruno suma tres filas al archivo de avisos, en el mismo commit que la dependencia:

```markdown
| Npgsql.EntityFrameworkCore.PostgreSQL | 10.0.3 | PostgreSQL | `<license>` del paquete NuGet | sí, con la aplicación |
| Npgsql (dependencia del anterior) | 10.0.3 | PostgreSQL | `<license>` del paquete NuGet | sí, con la aplicación |
| Microsoft.EntityFrameworkCore y Microsoft.Extensions.* (13 paquetes, dependencias del proveedor) | 10.0.4 | MIT | `<license>` de cada paquete NuGet | sí, con la aplicación |
```

Resultado capturado: `git diff --stat` muestra 3 líneas en `THIRD-PARTY-NOTICES.md` y 5 en el `.csproj`, en el mismo cambio; el build da 0 errores, y `git blame` atribuye las líneas 8 a 10 del archivo de avisos a Bruno ([T-N6.1.1](#t-n6-1-1)). Las versiones de la tabla son las que mostró `dotnet list`, no las que uno supone: por eso se listan. Dónde: `Ejemplos/Complementos/Entorno/EJ-N6.3/`: `repo/LICENSE`, `repo/AUTHORS.md`, `repo/THIRD-PARTY-NOTICES.md`, `cambios/0001-acceso-postgresql.patch` y `SALIDA.md`, §4 (paso 3) y §5.

#### 5. Preguntas guía

- ¿Qué componente nuevo de este cambio va al archivo de avisos de terceros? Respondé con la salida de `dotnet list … --include-transitive`, no de memoria.
  *Pista:* parte 4, la rama que agrega un componente y su lista con `--include-transitive`; la última fila de la parte 6.
- Te pasan un repositorio sin `LICENSE`: ¿qué puede hacer el organismo con ese código, y qué le falta saber?
  *Pista:* parte 2, el primer y el segundo bloque.
- Un compañero agrega una biblioteca de JavaScript al panel: ¿dónde verificás su licencia, y en qué rama entra su fila?
  *Pista:* parte 2, el cuarto bloque, y la primera fila de la parte 6.
- ¿Cuándo no aplica? A las herramientas que no se entregan, como git, el editor o QGIS: se usan para construir y no van en el archivo de avisos.
  *Pista:* parte 2, el «qué no es» del segundo bloque; parte 3, la fila E3, E5, E6.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Los avisos se juntan al final, «antes de entregar» | Cada componente entra con su fila, en la rama que lo agrega |
| La fila dice «Npgsql, licencia libre» | Versión exacta, licencia por su identificador (`PostgreSQL`, `MIT`) y dónde se verificó |
| Sólo los paquetes del `.csproj` | También los transitivos que trae cada uno |

**Antipatrones.** Copiar una licencia sin cambiar la línea de copyright; poner en el archivo de avisos herramientas que no se entregan; anotar la versión «que debería ser» en lugar de la que resolvió el build.

**Puntos clave.**
- Licencia, autores y avisos van desde el primer commit.
- La licencia de lo que se entrega es una aprobada por la OSI; cuál, no la fija el Plan.
- El aviso entra en la misma rama que el componente, con versión, licencia y fuente.
- Un paquete trae otros: se listan con `--include-transitive`.

#### 7. Anexo

Plantilla comentada de una fila del archivo de avisos:

```markdown
| Componente | Versión | Licencia | Dónde se verificó | Se entrega |
| --- | --- | --- | --- | --- |
| <nombre exacto> | <la que resolvió el build> | <identificador: MIT, PostgreSQL…> | <archivo o página de la fuente oficial> | <sí, con la aplicación / sí, imagen de la base> |
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Componente | ¿Cómo se llama el paquete o la imagen, tal como lo nombra su fuente? |
| Versión | ¿Qué versión resolvió el build (`dotnet list … --include-transitive`)? |
| Licencia | ¿Qué identificador declara la fuente oficial (el `<license>` del `.nuspec`, el `LICENSE` de la imagen)? ¿Qué condición pone al entregarlo: conservar el aviso, o algo más, como la GPL de PostGIS? |
| Dónde se verificó | ¿En qué archivo o página la leíste? Si es una página, ¿cuál es su URL? |
| Se entrega | ¿Viaja con lo que recibe el organismo, o es sólo de desarrollo? |

**Lista de verificación.**
- [ ] `LICENSE`, `AUTHORS.md` y `THIRD-PARTY-NOTICES.md` están en el commit inicial.
- [ ] La licencia es una aprobada por la OSI, con la línea de copyright propia.
- [ ] Cada componente que se entrega tiene su fila, transitivos incluidos.
- [ ] La fila entró en la misma rama que el componente (`git blame` lo muestra).

**Fuentes.**
- opensource.org: [*The MIT License*](https://opensource.org/license/mit), consultada el 2026-12-09.
- Repositorio de guías: `Ejemplos/Complementos/Entorno/EJ-N6.3/` (`repo/LICENSE`, `repo/AUTHORS.md`, `repo/THIRD-PARTY-NOTICES.md`, `cambios/0001-acceso-postgresql.patch`, `SALIDA.md`, §4 y §5).
