# Entorno reproducible, contenedores, Git y CI/CD

**Foco del temario:** derivado; concreta el «etc.» de F6 y es el piso común de los focos A, B y C.

- **Versión:** 1.0 · **Fecha:** 2026-12-06
- **Origen:** núcleo N6 (`OUTPUTs/Bitacoras/Nucleos/06-Entorno-Contenedores-Git-CICD.md`, v1.1) y su entrada en `ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` §5.4.3; expediente `0001-Temario-Activo-Viales`.
- **Lectores:** autores de la segunda instancia, docentes y estudiantes avanzados.
- **Marcas:** [E1] comando con salida; [E2] cita con archivo y línea; [E4] restricción del contrato; [C] conjetura; SIN VERIFICAR y A CONSTRUIR, como en el núcleo. Las URL se consultaron el 2026-12-06.

## Índice

1. [Propósito, alcance y lugar en el temario](#1-propósito-alcance-y-lugar-en-el-temario)
2. [Mapa conceptual y cadena de preguntas](#2-mapa-conceptual-y-cadena-de-preguntas)
3. [Unidades y temas](#3-unidades-y-temas)
4. [Ejemplos](#4-ejemplos)
5. [Evaluación y nivel](#5-evaluación-y-nivel)
6. [Relación con otros temas](#6-relación-con-otros-temas)
7. [Insumos para la segunda instancia](#7-insumos-para-la-segunda-instancia)
8. [Fuentes y diferencias entre el núcleo y el artefacto](#8-fuentes-y-diferencias-entre-el-núcleo-y-el-artefacto)

**Siglas de anclas.** Raíz: `/vm_ext/workspaces/workspace-dev`.
- `C:`, `A:` y `G:` = `indexes/01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md` y `05_GLOSARIO-Y-REFERENCIAS.md` del Plan de trabajo (`GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/`); `PV/` = esa carpeta del Plan.
- `GEN` = `LD/Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md`; `GHA` = `LD/Guides/Despliegue/GitHub-Action-Guide/GitHub-Action-Guide.md`; `TUS/` = `LD/Guides/Media-File/Tus-Service/Demos/` (carpeta); `CONT` = `IN/Temario-Desarrollo-Contenedores.md`; `N5X/` = `LD/Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/`.
- `GHF` = `LD/Guides/GitFlow/Git-Flow-Guides/GitHubFlow-Practice-Guide/Guia-Practica-GitHubFlow.md`; `GFE` = `LD/Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Estandares-Modelo-Ramas.md`.
- DoD = definición de terminado del Plan (`A:L239`).
- `LD/` = `LAB/Lab-Documentos/Lab-Documentos/`; `LE/` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/`; `IN/` = `INPUTs/` de la carpeta Crear-Temario; `002` = la providencia del contrato de entrada del expediente; `R1` = la ficha de relevamiento `OUTPUTs/Bitacoras/Relevamiento/R1-Proyecto-SigmaVial-Y-Plan.md`; `COH` = `OUTPUTs/Bitacoras/00-Cohesion-Global.md`; `FPT` = el Plan de trabajo completo, fuente de `C:` y `A:` (sigla del temario, §0).
- Las anclas con línea a `00-Nucleos-Y-Cohesion.md` (en `OUTPUTs/Bitacoras/`), a `02-…md` y a `08-…md` son de los documentos de la mesa; las dos últimas, de los núcleos, en `OUTPUTs/Bitacoras/Nucleos/`.

## 1. Propósito, alcance y lugar en el temario

### 1.1 Foco y tesis

N6 es un derivado: concreta el «etc.» de F6 (`002` §1, F6) [E4]. No es un cuarto foco. Le da a los tres focos de F5 el piso común:
- **A (N1 a N3):** el esqueleto «levanta desde cero», punto 4 de la DoD (`A:L239`) [E2].
- **B (N7):** la rutina del Plan (ramas cortas, revisión, integración frecuente) es Git en práctica (`A:L279-L282`, `L342`) [E2].
- **C (N8):** especificación, plan y tareas se versionan con el código; N8 toma las ramas cortas y, opcional, la CI del contrato OpenAPI (`08-Desarrollo-Asistido-IA-SDD.md:L285`, `L385`) [E2].

**Tesis: el mismo repositorio, en otra computadora, da el mismo sistema**, «igual en cada equipo, en la demostración y en el organismo» (`C:L236`) [E2]: las mismas versiones declaradas (mismo SDK, mismas etiquetas de imagen), no la misma imagen byte a byte. Una etiqueta con versión «se rehace ante cambios de la base» y alcanza para «"mismo SDK"», no para «"misma imagen"» (`GEN:L1537`) [E2]. La misma imagen exige digest (T-N6.3.4, opcional).

### 1.2 Capacidades del proyecto que cubre

De R1 §3: la 9, Docker (`C:L236`); la 11, Git con ramas cortas, revisión y secretos fuera (`C:L341`; `A:L280`, `L342`, `L414`); la base real de la 10 (`C:L237`); la 14, respaldo y restauración (`A:L133`, `L228`); la 15, «licencia, autores y atribución desde el primer aporte» (`C:L341`), con los componentes «Registrados en el archivo de avisos de terceros» (`A:L421`) y la documentación de la instalación que la tarea 9 asigna a A (`C:L328`); y las «versiones fijadas» del SDK de la 1 (`C:L229`, `C:L341`) [E2]. La 15 queda cubierta en parte: el manual técnico (H-2, sección 3.5) y la guía de usuario (H-1, de N4) son fichas de hueco (temario, §4.5).

### 1.3 Escenarios, contextos y actores

- **Escenarios.** E4 es el propio: «Desde otra computadora, sistema levantado con contenedores desde cero» (`A:L205`), cláusula del cierre del compromiso a cargo del practicante A [E2]. E1 y E2 (altas de tramo y de activo) son lo que se demuestra sobre ese sistema; E7 entra por la rutina de ramas y revisión.
- **Contextos.** C1 (método) cambia qué se versiona, no cómo se integra; C3 (alcance) decide el nivel (sección 3); C2: MAUI queda fuera.
- **Actores.** El practicante A, referente de «contenedores y base» en la tarea 5 (`A:L352`); revisión entre los tres (`A:L342`); primera integración a las 36 h (`A:L388`) [E2]; los tutores, con la DoD (`A:L239`).

### 1.4 Lugar en el plan y prerrequisitos de otros temas

N6 va en dos tramos. U-N6.1 a U-N6.3 van antes de N2 (Git y la base en contenedor son prerrequisito de N2 y del arranque desde cero de N1): U-N6.1, en paralelo desde el inicio; U-N6.2 → U-N6.3, en la tarea 5. U-N6.4 → U-N6.5 → U-N5.4 van después de N3 y N4 (T6–T7), porque empaquetan la API y el panel; T-N6.5.4 y H-2, en T9–T10. Incrementos del caso: U-N6.1 en I0; U-N6.2 y U-N6.3 en I1; U-N6.4 y U-N6.5 en I4; U-N6.5 desde cero y H-2 en I5; la restauración en I6; digest y CI condicionada en X. Prerrequisitos de otros temas: esqueleto de N1, API de N3 y panel de N4 (U-N6.4); esquema y semilla de N2 (U-N6.5); pruebas de N5 (U-N6.6).

### 1.5 Qué queda fuera

- Producción, Kubernetes, Helm, registros y firma de imágenes: el Plan no los nombra (`grep -ci 'kubernetes\|helm'` da 0 en sus seis índices) [E1], y fija Compose como herramienta de desarrollo e instalación (`A:L422`) [E2]. Ningún escenario E1–E7 los necesita: no tienen unidad. Van como **lectura opcional, sin evaluación**:
  - CD y registros de imágenes (`CONT:L229-L249`);
  - SBOM y procedencia (`CONT:L250-L258`; `GEN` §9, `L1581`);
  - Kubernetes y Helm (`CONT:L271-L279`);
  - GitFlow con ramas de versión `release/x.y` (`GFE:L152`).
- El digest frente a la etiqueta sí queda en el temario, como tema opcional (T-N6.3.4).
- SQL Server: los laboratorios de `CONT` lo usan (`CONT:L297`, proyecto integrador desde `L322`) y el Plan fija PostgreSQL con PostGIS (`C:L233`) [E2]. Gana el Plan, como en N2.
- El esquema y sus migraciones (N2); las pruebas (N5); la infraestructura del organismo (`A:L269`) [E2].

## 2. Mapa conceptual y cadena de preguntas

### 2.1 Mapa conceptual

Una flecha X → Y quiere decir que Y usa lo que X produce. Las cajas punteadas son opcionales.

```mermaid
flowchart TB
  REPO[Repositorio Git<br/>U-N6.1] -->|commit en rama corta| PR[Pull request revisado<br/>GitHub flow]
  PR -->|merge a la rama principal| MAIN[Rama principal integrada]
  REPO -->|.gitignore, .env fuera| SEC[Secretos fuera del repositorio]
  REPO -->|desde el primer aporte| LIC[Licencia, autores y<br/>avisos de terceros]
  IMG[Imagen con versión<br/>U-N6.2] -->|se ejecuta como| CONT[Contenedor]
  CONT -->|datos en| VOL[Volumen nombrado]
  FIJ[Versiones fijadas: mismo SDK<br/>global.json, etiqueta, .gitattributes<br/>U-N6.3] --> IMG
  FIJ --> REPO
  DF[Dockerfile multi-stage<br/>API y panel · U-N6.4] -->|construye| IMG
  COMP[compose.yaml<br/>U-N6.5] -->|declara| CONT
  COMP -->|healthcheck + depends_on| ORD[Arranque ordenado]
  SEC -->|variables de entorno| COMP
  MAIN -->|clon en otra computadora| E4[E4: sistema desde cero]
  COMP --> E4
  COMP -->|se documenta| INST[Guía de instalación]
  LIC --> INST
  E4 -->|base real| N5[Pruebas de N5]
  CI[CI · U-N6.6]:::opc -->|verifica cada PR| PR
  DIG[Digest: misma imagen · T-N6.3.4]:::opc -.-> IMG
  DEV[Devcontainer]:::opc -.-> FIJ
  classDef opc stroke-dasharray: 5 5
```

### 2.2 Cadena de preguntas

De lo general a lo particular, como el mapa-simple (N10 §3.1), con las tres condiciones de N10 §3.2. Las preguntas son propuesta de la comisión del núcleo, con la redacción del temario; las respuestas llevan ancla. La cadena no cubre todos los temas: la identificadora de cada tema está en la sección 3 (N10 §5.2).

| # | Pregunta identificadora | Concepto | Qué no es (vecino) | Artefacto → siguiente | Ancla de la respuesta |
| --- | --- | --- | --- | --- | --- |
| 1 | ¿Cómo trabajan tres personas sobre el mismo código, sabiendo quién cambió qué? (T-N6.1.1) | Repositorio Git y commit | No es una carpeta compartida ni un respaldo | El repositorio, que la 2 usa | Objetivo de formación 6: «equipo con control de versiones» (`C:L153`) [E2] |
| 2 | ¿Cómo entra mi cambio a la línea común sin romperla y con otro que lo mire? (T-N6.1.2) | Rama corta y pull request revisado (GitHub flow) | No es GitFlow con ramas de versión: el Plan no las pide | La rama principal integrada, que la 10 verifica | `GHF:L73-L80`; `A:L414` con [23] (`G:L214`) [E2] |
| 3 | ¿Dónde va la contraseña de la base si el repositorio no puede tenerla? (T-N6.1.3) | Secretos fuera del repositorio | No es un archivo de configuración versionado con la clave «de prueba» | Variables de entorno, que la 8 inyecta | Secretos fuera aun con repositorio privado (`A:L414`); «Variables de entorno y archivos .env» (`CONT:L77`); contraejemplo, una clave en claro en `environment:` (`TUS/compose.yaml:L9-L10`) [E2] |
| 4 | ¿Cómo hago que la base corra igual en dos equipos sin instalarla? (T-N6.2.1) | Contenedor creado desde una imagen | No es una máquina virtual: comparte el kernel | Un contenedor de PostGIS, que la 5 hace durable | «A container is an ordinary process on your computer… that runs in isolation» ([docs.docker.com, what-is-a-container](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)) [E2] |
| 5 | ¿Qué pasa con los datos cuando borro el contenedor y lo recreo? (T-N6.2.3) | Volumen nombrado | No es la capa escribible del contenedor, que se pierde con él | Datos que sobreviven, que la 8 declara | `TUS/compose.yaml:L8`: «volumen nombrado: sobrevive a borrar el contenedor» [E2] |
| 6 | ¿Cómo sé que los tres compilamos con el mismo SDK? (T-N6.3.2) | Versión del SDK fijada en el repositorio | No es «instalar la última», ni es «misma imagen»: una etiqueta con versión «se rehace ante cambios de la base» (`GEN:L1537`); la misma imagen exige digest (T-N6.3.4, opcional) | `global.json` y etiquetas con versión, que la 7 usa | «Versiones fijadas» en la tarea 5 (`C:L341`); «Para desarrollar alcanza "mismo SDK"» (`GEN:L1549`); «un `global.json` en el repo rechaza la imagen de desarrollo desalineada» (`N5X/README.md:L16`, E5-6) [E2] |
| 7 | ¿Cómo empaqueto la API para que corra donde no hay SDK? (T-N6.4.1) | Imagen multi-stage | No es copiar la carpeta `bin` a otra máquina | Imágenes de API y panel, que la 8 compone | Imagen de desarrollo, de CI y de ejecución (`GEN:L1359`); multi-stage en `CONT:L51` [E2] |
| 8 | ¿Cómo levanto base, API y panel juntos con un solo comando en otra computadora? (T-N6.5.1) | Docker Compose | No es un orquestador de producción como Kubernetes | `compose.yaml`, que la 9 ordena | «base, API y panel en contenedores levantados juntos» (`C:L236`); E4 (`A:L205`) [E2] |
| 9 | ¿Cómo evito que la API arranque antes de que la base acepte conexiones? (T-N6.5.2) | Healthcheck y `depends_on` con condición | No es `depends_on` solo: «Compose does not wait until a container is "ready", only until it's running» | Arranque ordenado, que E4 necesita | [docs.docker.com, startup-order](https://docs.docker.com/compose/how-tos/startup-order/) [E2]; `CONT:L107-L115` |
| 10 | ¿Quién comprueba cada cambio sin depender de que alguien se acuerde de correr las pruebas? (T-N6.6.1) | Integración continua | No es entrega ni despliegue continuo | Un PR con verificación, que vuelve a la 2 | Definición de CI de Fowler, en `GHA:L105-L109` [E2]; en el Plan, «CI si se provee» (`A:L352`) |

**Caso conducido.** Las diez preguntas recorren un solo paso del caso común (N10 §3.5): la cláusula E4 del compromiso, **en otra computadora** y sobre un sistema levantado desde cero, con «consulta de zona y ruta; alta, modificación y consulta de un tramo con superficie» (`A:L205`) [E2]. Caso de estudio: Relevamiento-Tramos-Viales-V1. El dato del tramo es sintético, nunca de SigmaVial.

## 3. Unidades y temas

Cada unidad lleva la ficha de unidad de N10 §5.1 y cada tema, la de §5.2 (pregunta identificadora, contenido, guías, metodología, ejemplos).

**Nivel**, por N10 §5.4: el compromiso de 60 h incluye «API y panel en contenedores con pruebas contra base real» (`C:L178`) [E2], y Git es base exigida (`C:L341`).

**Horas.** La tarea 5 ocupa las horas 17–24 y 33–36 (`C:L383`, `C:L385`), con 12 h por referente (`A:L352`) [E2]. El Plan no reparte esas horas entre temas: el reparto por unidad queda **sin fuente** y lo mide el piloto (N10 §8.2).

**Evaluación.** Cada unidad dice qué punto de la DoD ejercita (`A:L239`), más la prueba de identificación de N10 §5.5: con el concepto oculto, el estudiante nombra el concepto y su vecino [C: la sirve como evaluación el piloto, PP-2 del temario].

### 3.1 U-N6.1 Git y trabajo en equipo con ramas cortas

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E7, E4. C1: B y C |
| Objetivo | Integrar un cambio propio a la rama principal mediante una rama de 8 h o menos y un PR aprobado por un compañero, sin versionar secretos, en un repositorio que declara su licencia, sus autores y sus avisos de terceros |
| Prerrequisitos | Ninguno de N6; terminal y editor (`GEN:L12`) |
| Nivel | **Esencial** (`C:L341`; `A:L280`; objetivo de formación 6, `C:L153`) |
| Evaluación | DoD punto 4, «revisada…, integrada» (`A:L239`); rutina de apertura y cierre (`A:L279`) |

**T-N6.1.1 Repositorio, commit e historia.** Identificadora: ¿cómo trabajan tres personas sobre el mismo código, sabiendo quién cambió qué? Es el registro de cambios con autor; resuelve quién cambió qué y cómo volver; no es un respaldo de la base. Fuente: `C:L153`; Git con licencia GPL v2 (`A:L424`).

**T-N6.1.2 GitHub flow.** Identificadora: ¿cómo entra mi cambio a la línea común sin romperla y con otro que lo mire?
- Una rama principal y ramas cortas que entran por pull request (`GHF:L73-L80`; [docs.github.com, github-flow](https://docs.github.com/en/get-started/using-github/github-flow): «GitHub flow is a lightweight, branch-based workflow») [E2]. Resuelve integrar seguido sin romper. No es GitFlow.
- Reglas del Plan: rama de 8 h de trabajo y 7 días corridos como máximo (`A:L280`); un revisor, dos si toca esquema, seguridad o capas (`A:L342`) [E2].
- Gana el Plan, que cita GitHub flow [23] (`A:L414`; `G:L214`), sobre GFE, que trabaja GitFlow (`GFE:L152`) [E2]. La nota del autor de GitFlow que GFE resume (`GFE:L618-L630`) vale sólo para equipos con entrega continua, condición no verificada aquí: no funda la decisión.

**T-N6.1.3 Secretos y `.gitignore`.** Identificadora: ¿dónde va la contraseña de la base si el repositorio no puede tenerla? Es lo que no entra al repositorio (claves, `.env`, `bin/`, `obj/`, datos reales); resuelve que la clave no viaje con el clon. No es un archivo de configuración versionado con la clave «de prueba», ni «repo privado, entonces da igual»: el Plan pide secretos fuera aun con repositorio privado (`A:L414`); datos reales fuera del repositorio o conjunto ficticio (`A:L269`) [E2]. La clave llega por variables de entorno y `.env` (`CONT:L77`); contraejemplo: una clave en claro en `environment:` (`TUS/compose.yaml:L9-L10`) [E2]. Plantilla: `GEN` Anexo A.18 (`GEN:L3096`).

**T-N6.1.4 Licencia, autoría y avisos de terceros.** Identificadora: ¿cómo sabe quien recibe el sistema de quién es cada parte y bajo qué licencia la puede usar?
- Es lo que el repositorio declara desde el primer aporte, «licencia, autores y atribución» (`C:L341`) [E2]. Resuelve que quien recibe el sistema sepa de quién es cada parte y con qué permiso la usa. Todo lo que se entrega lleva una licencia aprobada por la OSI (`A:L414`), y los componentes que fijen los practicantes quedan «Registrados en el archivo de avisos de terceros» (`A:L421`) [E2].
- Las imágenes que el sistema entrega también llevan avisos: PostgreSQL y PostGIS se entregan como «imagen de la base», con «Conservar los avisos / ver GPL» (`A:L419`), y .NET, con «Conservar los avisos» (`A:L418`) [E2].
- No es la de las herramientas de desarrollo, como Git (`A:L424`), que no se entregan.

**Preguntas guía.** ¿Qué tamaño máximo tiene mi rama, en horas y en días? ¿Qué archivo de este cambio no debería estar en el repositorio? ¿Qué componente nuevo de este cambio va al archivo de avisos de terceros? ¿Cuándo no aplica? Cuando el cambio es una prueba exploratoria, que vive en «rama sin integrar» (`A:L134`) [E2].

**Metodología.**
- B: la historia de N7 se vuelve una rama y un PR; el revisor usa los criterios de aceptación. C: especificación, plan y tareas de N8 se versionan con el código y cada tarea es una rama corta (`08-Desarrollo-Asistido-IA-SDD.md:L313`) [E2].
- Actividad esencial: los seis pasos del modelo (`GHF:L73-L80`) sobre el escenario 01 de GHF, «Funcionalidad nueva» (`GHF:L188`), con los tres integrantes rotando (`GHF:L130-L140`), que calzan con los tres practicantes. La precondición del escenario 01 es el 00 terminado y `main` protegida (GHF §3, «Precondición»), y el 00 incluye «pipeline» (`GHF:L187`) [E2]: en lo esencial, del 00 se toman sólo el repositorio y la rama protegida. Los demás escenarios no son esenciales (`GHF:L187-L194`) [E2]:
  - el pipeline del 00 y el 03, cuya CI es «el control que sostiene todo el modelo», se condicionan a U-N6.6;
  - el 02 (defecto de producción), el 04 (feature flag), el 05 (reversión), el 06 (vista previa) y el 07 (cierre y auditoría) van como opcionales.

**Ejemplos:** EJ-N6.1, EJ-N6.2, EJ-N6.3 (sección 4).

### 3.2 U-N6.2 Contenedores, imágenes y volúmenes: la base en un contenedor

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E4, E1. C3 |
| Objetivo | Levantar PostgreSQL con PostGIS en un contenedor con volumen nombrado, borrarlo y recrearlo sin perder los datos |
| Prerrequisitos | U-N6.1 |
| Nivel | **Esencial**: es la «base real» del compromiso (`C:L178`, `C:L237`) |
| Evaluación | DoD punto 3, integración contra PostGIS (`A:L239`): la base que N2 y N5 usan existe y persiste |

**T-N6.2.1 Contenedor frente a máquina virtual.** Identificadora: ¿cómo hago que la base corra igual en dos equipos sin instalarla? Es un proceso aislado creado desde una imagen; no es una máquina virtual: comparte el kernel. Definición en la cadena, fila 4 ([docs.docker.com, what-is-a-container](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)). «Images are immutable» ([docs.docker.com, what-is-an-image](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/)) [E2]; en LD, `GEN:L1352-L1355`.

**T-N6.2.2 La imagen de PostGIS.** Identificadora: ¿de dónde saco un PostgreSQL que ya trae PostGIS, sin instalar la extensión a mano? «This image is based on the official postgres image» ([hub.docker.com/r/postgis/postgis](https://hub.docker.com/r/postgis/postgis)) [E2]. Qué versión fijar: **SIN VERIFICAR**; la decide la segunda instancia con la versión que N2 y N9 necesiten.

**T-N6.2.3 Volumen y bind mount.** Identificadora: ¿qué pasa con los datos cuando borro el contenedor y lo recreo? El volumen nombrado sobrevive al contenedor (`TUS/compose.yaml:L8`); no es la capa escribible, que se pierde con él. Problema del bind mount en Linux: lo que el contenedor escribe como root queda de root (`N5X/README.md:L14`, E5-4) [E2].

**T-N6.2.4 El motor.** Identificadora: ¿qué programa ejecuta los contenedores y con qué licencia se puede usar en el organismo? Docker Engine y Compose, Apache 2.0 (`A:L422`); Docker Desktop «No se usa en el organismo» (`A:L423`) [E2], aunque `CONT:L17` lo enseña. En Windows, Engine sólo viene dentro de Docker Desktop (`A:L422`): qué motor «de licencia permitida» (`C:L341`) usa una estación Windows no tiene fuente abierta, y la licencia de Podman (`CONT:L21`) es **SIN VERIFICAR**. Es la pregunta abierta L-3 del temario: ejemplos neutrales al motor; el organismo fija el motor.

**Preguntas guía.** ¿Dónde quedan los datos si borro el contenedor? ¿Qué no fija la imagen? Los bytes del código montado ni la configuración de git del anfitrión (`N5X/README.md:L11`) [E2]. ¿Cuándo no aplica? En producción (`A:L269`).

**Metodología.** B y C no difieren; guía el referente A (`A:L352`).

**Ejemplos:** EJ-N6.4, EJ-N6.5, EJ-N6.6.

### 3.3 U-N6.3 El entorno fijado: versiones, bytes y devcontainer

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E4, con el sistema operativo de la estación (Windows o Linux) como variación dentro de E4, no como contexto: C2 es el cliente (`00-Nucleos-Y-Cohesion.md:L72`) |
| Objetivo | Declarar en el repositorio la versión del SDK, la etiqueta con versión de cada imagen y la política de fin de línea, y comprobar que un clon en otra máquina compila con el mismo SDK |
| Prerrequisitos | U-N6.1, U-N6.2 |
| Nivel | **Esencial** lo que pide la tarea 5, «versiones fijadas» (`C:L341`): `global.json`, etiquetas con versión y `.gitattributes`. **Opcional**: `.editorconfig`, devcontainer y digest |
| Evaluación | DoD punto 4, «el sistema levanta desde cero» (`A:L239`), en una máquina distinta de la del autor |

**T-N6.3.1 Las capas del entorno.** Identificadora: ¿qué partes del entorno tienen que coincidir para que el mismo código dé lo mismo en dos equipos? Seis capas, de los bytes del fuente a la procedencia; «la falla de una capa inferior no se arregla en una superior» (`GEN:L288-L300`) [E2]. Al novel le bastan las capas 1 a 4.

**T-N6.3.2 `global.json` y `.gitattributes`; `.editorconfig`, opcional.** Identificadora: ¿cómo sé que los tres compilamos con el mismo SDK?
- Plantillas: `GEN` A.1 a A.3 (`GEN:L2530`, `L2578`, `L2605`).
- «Para desarrollar alcanza "mismo SDK"» (`GEN:L1549`). El `global.json` hace cumplir «mismo SDK»: con dos imágenes «de .NET 10» que traen SDK distintos, «un `global.json` en el repo rechaza la imagen de desarrollo desalineada» (`N5X/README.md:L16`, E5-6) [E2].
- Riesgo de los bytes: un clon con `core.autocrlf=true` montado en Linux da `bash\r` y archivos «modificados» sin cambios (`N5X/README.md:L13`, E5-3) [E2].
- `.editorconfig` es opcional: el Plan no lo nombra (`grep -ci editorconfig` da 0 en sus seis índices) [E1].

**T-N6.3.3 Devcontainer (opcional).** Identificadora: ¿puedo tener las herramientas de desarrollo dentro de un contenedor que el repositorio define? «Contenedor de desarrollo definido por un `devcontainer.json`» (`GEN:L1356`) [E2]; no lo resuelve todo: un `.cs` en otra codificación «falla igual adentro» (`GEN:L1530-L1531`). El Plan nombra VS Code, Git y «motor de contenedores de licencia permitida», no devcontainer (`C:L341`) [E2]; el de `LE/.devcontainer/` es de MAUI Android, con `--privileged` y USB (`devcontainer.json:L2-L6`): contraejemplo de alcance (EJ-N6.8) [E2].

**T-N6.3.4 Etiqueta con versión y digest (opcional).** Identificadora: ¿una etiqueta con versión garantiza que la imagen no cambió? No: el digest identifica el contenido de una imagen; la etiqueta, aunque sea «fija», puede apuntar a otro contenido (`N5X/README.md:L12`, E5-2) [E2]. Resuelve «"misma imagen"», que la etiqueta no da (`GEN:L1537`) [E2]. No es lo que el novel necesita para desarrollar, donde «alcanza "mismo SDK"» (`GEN:L1549`) [E2]. GEN lo pide en «toda imagen que el repo nombra para construir lo publicado» (`GEN:L1534`) [E2]; si la instalación en el organismo es «lo publicado» depende del entorno de destino, «a confirmar» (`A:L466`). Hasta que se confirme, opcional (P-13 de la integración).

**Preguntas guía.** ¿Qué archivo del repositorio dice con qué SDK se compila? ¿Qué cambia si mi compañero usa Windows? ¿Cuándo no aplica el devcontainer? Cuando aparece lo que GEN llama «La señal de alarma»: «una regla que sólo se cumple “si usás el devcontainer”» (`GEN:L1540`) [E2].

**Metodología.** B y C: el asistente de C corre en el mismo entorno fijado, sin instalar versiones por su cuenta [C de la comisión, adoptado por la integración: P-10, «versiones fijadas», `C:L341`].

**Ejemplos:** EJ-N6.7, EJ-N6.17, EJ-N6.8, EJ-N6.16.

### 3.4 U-N6.4 La imagen de la aplicación: API y panel

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E1, E2, E4 |
| Objetivo | Escribir un Dockerfile multi-stage que compile la API (o el panel) con la imagen del SDK y la ejecute en la del runtime |
| Prerrequisitos | U-N6.3; U-N1 (esqueleto), U-N3 (API) y U-N4 (panel) por ID |
| Nivel | **Esencial** (`C:L178`, `C:L236`) |
| Evaluación | DoD punto 4; la imagen arranca y responde [A CONSTRUIR: la prueba de humo la define N5] |

**T-N6.4.1 Dockerfile y multi-stage.** Identificadora: ¿cómo empaqueto la API para que corra donde no hay SDK? SDK para compilar, runtime para correr (`CONT:L32-L58`); tres roles de imagen: desarrollo, CI y ejecución (`GEN:L1359`) [E2]. No es copiar la salida de `dotnet publish` del equipo del autor.

**T-N6.4.2 Configuración por variables.** Identificadora: ¿cómo le llega a la API la cadena de conexión cuando corre en un contenedor? Por el entorno («Variables de entorno y archivos .env», `CONT:L77`). Contraejemplo: `TUS/compose.yaml:L10` pasa «clave-de-demo-cambiar» en claro [E2].

**Preguntas guía.** ¿Qué etapa tiene el SDK y cuál no? ¿Por dónde entra la contraseña de la base? ¿Cuándo no aplica? Al depurar en el equipo propio.

**Metodología.** Igual en B y C. **Ejemplos:** EJ-N6.9, EJ-N6.10.

### 3.5 U-N6.5 El sistema desde cero con Compose

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; **E4** (cierre del compromiso, `A:L205`); E1 y E2 encima |
| Objetivo | Clonar el repositorio en otra computadora, siguiendo su guía de instalación, y con un solo comando levantar PostGIS, API y panel en orden; luego cumplir la cláusula completa: «consulta de zona y ruta; alta, modificación y consulta de un tramo con superficie» (`A:L205`) |
| Prerrequisitos | U-N6.2, U-N6.4; N2 (esquema y semilla) |
| Nivel | **Esencial** el arranque desde cero (`A:L205`) y su guía de instalación (`C:L178`, `C:L328`). **Complementario** la restauración en contenedor limpio (`A:L228`, cierre de la etapa base) y el respaldo probado (`A:L133`, Bloque 1) |
| Evaluación | Cláusula A del cierre del compromiso (`A:L205`); DoD punto 4 |

**T-N6.5.1 `compose.yaml`.** Identificadora: ¿cómo levanto base, API y panel juntos con un solo comando en otra computadora? «base, API y panel en contenedores levantados juntos» (`C:L236`) [E2]. Servicios, redes, volúmenes, variables y `.env` (`CONT:L70-L79`). Ejemplo de un servicio: `TUS/compose.yaml:L1-L15` [E2]. No es un orquestador de producción como Kubernetes.

**T-N6.5.2 Arranque ordenado.** Identificadora: ¿cómo evito que la API arranque antes de que la base acepte conexiones? «On startup, Compose does not wait until a container is "ready", only until it's running»; con `condition: service_healthy` la dependencia tiene que estar «healthy» ([docs.docker.com, startup-order](https://docs.docker.com/compose/how-tos/startup-order/)) [E2]. Es la diferencia entre «dependencia de arranque y disponibilidad real» (`CONT:L114`; la sección, `CONT:L107-L115`). Concepto: healthcheck y `depends_on` con condición. No es `depends_on` solo.

**T-N6.5.3 Respaldo y restauración (complementario).** Identificadora: ¿cómo sé que un respaldo de la base sirve antes de necesitarlo? Restauración «en contenedor limpio con permisos intactos» (`A:L228`); respaldo probado (`A:L133`) [E2]. El procedimiento con PostgreSQL es de N2 (EJ-N2.12, `02-Persistencia-Y-Esquema-Versionado.md:L360`); N6 sólo la prueba en contenedor limpio.

**T-N6.5.4 La guía de instalación.** Identificadora: ¿qué necesita leer alguien del organismo para instalar el sistema sin los practicantes al lado? Es el documento con el que otra persona instala el sistema desde el repositorio; la tarea 9 se la asigna al practicante A: «instalación, contenedores, respaldo y avisos de terceros» (`C:L328`), y el compromiso incluye la «documentación» (`C:L178`) [E2]. Resuelve que E4 no dependa de que el autor esté al lado. No es la «guía de usuario», que es del practicante B en la misma tarea (`C:L328`).

**Ficha de hueco H-2, manual técnico** (no es unidad). Entregable de la tarea 9 (`C:L345`; `A:L392`), esencial, con dueño en N6 junto a la guía de instalación; A CONSTRUIR, sin contenido nuevo aquí. Escenario E4; prerrequisito U-N6.5. U-N6.5 cubre sólo la guía de instalación (T-N6.5.4) [E1: `grep -c -i manual` coincide sólo en N7, con otro sentido].

**Preguntas guía.** ¿Qué tiene que existir en la otra computadora antes del primer comando? ¿Cómo sé que la base está lista y no sólo corriendo? ¿Cuándo no aplica? En el organismo, cuyo entorno de destino está «a confirmar» (`A:L466`).

**Metodología.** Ensayo de E4 entre pares: uno clona en una máquina ajena y el otro observa. B y C iguales.

**Ejemplos:** EJ-N6.11 (integración), EJ-N6.12.

### 3.6 U-N6.6 Integración continua

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E7. C1: en C verifica el contrato OpenAPI (N8) |
| Objetivo | Leer y modificar un workflow que compila y corre las pruebas unitarias y de integración contra PostGIS en cada PR |
| Prerrequisitos | U-N6.1, U-N6.5; N5 (las pruebas) |
| Nivel | **Opcional condicionado**: «CI si se provee» (`A:L352`); entorno de CI «a confirmar», con «pruebas locales» (`A:L466`) [E2]. Sube a complementario si el organismo provee CI |
| Evaluación | Un PR que rompe una prueba queda en rojo antes del merge (escenario 03 de GHF, `GHF:L183-L197`) |

**T-N6.6.1 Qué es CI.** Identificadora: ¿quién comprueba cada cambio sin depender de que alguien se acuerde de correr las pruebas? Integración frecuente a la línea principal, verificada por una construcción automatizada con pruebas (`GHA:L105-L109`, cita a Fowler) [E2]. No es entrega ni despliegue continuo.

**T-N6.6.2 Anatomía de un workflow.** Identificadora: ¿dónde está escrito qué corre la CI y cuándo? `on`, `jobs`, `runs-on`, `steps` (`GHA` §5, desde `L463`). La plataforma, GitHub Actions, es **supuesto de la comisión**: el Plan no nombra plataforma de CI (`grep -n -i 'actions'` sobre `C:`, `A:` y `G:` no da filas) [E1], y el entorno de CI está «a confirmar» (`A:L466`) [E2]. Ejemplo real (EJ-N6.13): `LE/.github/workflows/ci.yml` corre en `ubuntu-latest` con .NET `10.0.x` (`L41`, `L51`) y compila con avisos como error (`L58-L59`) [E2].

**Preguntas guía.** ¿Qué pasa con un PR cuyas pruebas fallan? ¿Qué verifica la CI que el revisor humano no ve? ¿Cuándo no aplica? Mientras el organismo no la provea: rige la verificación local (`A:L466`).

**Metodología.** Leer y modificar un workflow; B y C iguales. **Ejemplos:** EJ-N6.2, EJ-N6.13, EJ-N6.14, EJ-N6.15.

## 4. Ejemplos

Rutas verificadas con `ls` el 2026-12-06 [E1]. «Con salida» quiere decir que la guía de origen registra su salida; sin ella, el ejemplo cuenta como A CONSTRUIR para G2 (N10 §6.2). Caso de estudio: Relevamiento-Tramos-Viales-V1. Cada ejemplo existente que usa .NET declara su SDK, leído de su archivo [E2]. El Plan fija .NET 10 (`C:L229`): los de SDK 8.0 muestran el mecanismo con otra versión que la del Plan.

### 4.1 Existentes

Formato: Id (tema; tipo; escenario): ruta; anclas. Aporte al caso. Las salidas de `N5X/` están versionadas en `N5X/salidas/` (nueve archivos, `ls`) [E1].
- **EJ-N6.1** (T-N6.1.2; puntual; E7): `GHF`; esencial, el escenario 01 con los tres integrantes rotando; los demás, condicionados u opcionales (U-N6.1). Ensayo de la rutina de ramas del equipo.
- **EJ-N6.2** (T-N6.1.3, U-N6.6; puntual; E7): `PV/.github/workflows/verificar.yml` (secretos versionados, tokens y `.md` vacíos, `L18-L45`). Control de secretos en un repositorio documental, el del Plan. No es la CI del sistema.
- **EJ-N6.4** (T-N6.2.1; puntual, con salida; E4): `N5X/e1-que-fija-el-contenedor/`; `N5X/salidas/E5-1-que-fija-el-contenedor.txt`. SDK 8.0 por digest (`experimento.sh:L7`). Qué fija y qué no fija un contenedor.
- **EJ-N6.5** (T-N6.2.3; puntual, con salida; E4): `N5X/e4-uid-en-bind-mount/`; `N5X/salidas/E5-4-uid-en-bind-mount.txt`. SDK 8.0 por digest (`experimento.sh:L7`). Permisos en el bind mount.
- **EJ-N6.7** (T-N6.3.2; puntual, con salida; E4): `N5X/e3-clon-windows-en-linux/`; plantillas `GEN` A.1–A.3. SDK 8.0 por digest (`experimento.sh:L5`). Clon Windows/Linux sin falsos cambios.
- **EJ-N6.8** (T-N6.3.3; contraejemplo; —): `LE/.devcontainer/` (MAUI Android, `--privileged`, USB). SDK 10.0 (`Dockerfile:L9`). Devcontainer fuera del alcance de las 60 h.
- **EJ-N6.9** (U-N6.4, U-N6.5; puntual, existente sin salida registrada; —): `TUS/Dockerfile`, `TUS/compose.yaml`, `TUS/scripts/probar.sh`. `sdk:10.0.404` y `aspnet:10.0.15` (`Dockerfile:L2`, `L9`). Imagen y Compose de un servicio .NET 10.
- **EJ-N6.13** (U-N6.6; puntual; E7): `LE/.github/workflows/ci.yml`, citado desde `origin/main`: el clon local da «main...origin/main [detrás 18]» con `git status -sb` [E1]. .NET `10.0.x` (`L51`). Workflow .NET 10 real.
- **EJ-N6.14** (U-N6.6; puntual; E7): `LD/Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Anexos/workflows/ci.yml`; `GEN` A.12 (`L2872`). «el SDK de .NET 10» (`ci.yml:L42`). Plantillas de CI comentadas.
- **EJ-N6.16** (T-N6.3.4, opcional; puntual, con salida; —): `N5X/e2-etiqueta-vs-digest/`; `N5X/salidas/E5-2-etiqueta-vs-digest.txt`. SDK 8.0 (`N5X/README.md:L12`). Por qué una etiqueta no congela la imagen.
- **EJ-N6.17** (T-N6.3.2; puntual, con salida; E4): `N5X/e6-imagen-dev-vs-ci/`; `N5X/salidas/E5-6-imagen-dev-vs-ci.txt`. SDK 10.0 por digest (`experimento.sh:L6`). `global.json` rechaza la imagen de desarrollo desalineada.

### 4.2 A CONSTRUIR

| Id | Tema | Qué demuestra | Incremento en el caso de estudio |
| --- | --- | --- | --- |
| EJ-N6.3 | U-N6.1 | Repositorio del caso con licencia, autores, archivo de avisos de terceros, `.gitignore`, `.env.example` y un PR revisado (E7) | Punto de partida del caso |
| EJ-N6.6 | U-N6.2 | PostGIS en contenedor con volumen; se borra, se recrea y el tramo sintético sigue (E4, E1) | Base que usan N2 y N5 |
| EJ-N6.10 | U-N6.4 | Dockerfile multi-stage de la API y del panel (E1, E2) | Imágenes del sistema |
| EJ-N6.11 | U-N6.5, T-N6.5.4 | `compose.yaml` con PostGIS, API y panel, healthcheck, `.env` fuera del repositorio y guía de instalación; clon en otra computadora y la cláusula completa de `A:L205` (**E4**, E1) | Cláusula A del cierre del compromiso, completa (`A:L205`) |
| EJ-N6.12 | T-N6.5.3 | Restauración en contenedor limpio con permisos intactos, con N2 (E4) | Cláusula 12 de la etapa base (`A:L228`) |
| EJ-N6.15 | U-N6.6 | Workflow del caso: compilar, unitarias e integración contra PostGIS en cada PR (E7, E4) | CI si el organismo la provee |

## 5. Evaluación y nivel

**Nivel.** Se aplica N10 §5.4 (esencial: lo que necesita el compromiso de 60 h o el Plan exige como base; complementario: Bloques 1 y 2; opcional: Bloque 3 o lo que el Plan no necesita). Resumen: U-N6.1 a U-N6.4, esenciales; U-N6.5, esencial con restauración y respaldo complementarios; U-N6.6, opcional condicionada; H-2, esencial y A CONSTRUIR.

Integración: integración frecuente y revisada esencial (U-N6.1) y CI opcional condicionada, porque el Plan dice «CI si se provee» (`A:L352`) y la DoD no la pide (`A:L239`); «pruebas en verde en cada integración» (`FPT:L625`) se cumple con pruebas locales antes de integrar. Base de las pruebas con Compose (`C:L236`), Testcontainers opcional; digest opcional. La parte de CI de U-N5.8 sigue el nivel de U-N6.6.

**Evaluación.** Se ancla a la DoD: «1) criterios de aceptación demostrados ante un compañero; 2) regla en la capa de aplicación con pruebas unitarias; …» (`A:L239`) [E2]. Si los tutores evalúan con ella es pregunta abierta del temario (L-4). Lo que demuestra el estudiante está en la ficha de cada unidad (sección 3), más la prueba de identificación.

## 6. Relación con otros temas

Los documentos hermanos están en `ARTIFACTs/Temas/`.

**Qué toma N6.** De `02-Persistencia-Y-Esquema-Versionado.md` (N2), el esquema, la semilla y el procedimiento de respaldo; de `03-Web-API-Identidad-Y-Autorizacion.md` (N3) y `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` (N4), la API y el panel que se empaquetan (U-N2.3, U-N2.4, U-N3.1 y U-N4.1 → U-N6.4 y U-N6.5, `COH` §2.1); de `01-Arquitectura-Clean-NET-Y-Dependencias.md` (N1), el esqueleto, por ID; de `07-Desarrollo-Tradicional-Scrum.md` (N7) y `08-Desarrollo-Asistido-IA-SDD.md` (N8), las historias, especificaciones y tareas que se vuelven ramas (U-N7.4 y U-N8.3 → U-N6.1; sólo afecta su metodología); de `05-Testing-Variantes-Y-Criterios.md` (N5), las pruebas que la CI corre; de `10-Metodo-Preguntas-Forma-Y-Produccion.md` (N10), la forma.

**Qué entrega N6.** A N2 y N1, Git y la base en contenedor antes de N2 (U-N6.1 a U-N6.3) y el arranque desde cero para el punto 4 de la DoD (U-N6.5); a N5, la base real con Compose y, si existe, la CI (N6 es dueño del pipeline; N5 decide qué pruebas corren); a N8, las ramas cortas y, opcional, la CI del contrato OpenAPI; a `09-Mapas-Y-GIS.md` (N9), PostGIS en contenedor (U-N9.3); a la integración del caso, EJ-N6.11.

**Asignaciones.** Licencias: N6 la del repositorio y los avisos; N1 la de un paquete; N9 la del fondo de mapa. Secretos fuera del repositorio: dueño N3 (U-N3.5); N6 los trata en U-N6.1. Respaldo: N2 el procedimiento, N6 la prueba en contenedor limpio. Git, ramas y revisión: N6 (U-N6.1). Base de las pruebas en contenedor: N6. Versiones fijadas y `global.json`: N6 (U-N6.3) (`COH` §5).

## 7. Insumos para la segunda instancia

| Prioridad | Insumo | Tipo | Con |
| --- | --- | --- | --- |
| 1 | EJ-N6.11, el sistema desde cero (E4), con salida capturada de un clon en otra máquina | prueba de concepto de integración | N2, N3, N4, NI |
| 2 | Guía U-N6.2 + U-N6.5 «La base y el sistema en contenedores», con EJ-N6.6 y EJ-N6.10 | guía + ejemplos | N2, N5 |
| 3 | Guía U-N6.1 «Git en equipo con GitHub flow», que adapta GHF a tres practicantes con las reglas de `A:L280` y `A:L342` | guía | N7, N8 |
| 4 | Guía U-N6.3 «El entorno fijado», recorte de GEN a las capas 1–4 para noveles | guía derivada | — |
| 5 | EJ-N6.12 restauración y EJ-N6.15 CI, si el organismo la provee | ejemplos | N2, N5 |

Para el piloto (N10 §8.2): cuántas de las 12 h de la tarea 5 consume cada unidad. Quedan también: el manual técnico (H-2) junto a la guía de instalación, en I5 (A CONSTRUIR); capturar la salida de EJ-N6.9; fijar la versión de PostGIS (SIN VERIFICAR). Preguntas abiertas: el motor de una estación Windows (L-3) y, hasta que se confirme el destino, el digest. Revisor técnico de N6: V-OPS.

## 8. Fuentes y diferencias entre el núcleo y el artefacto

### 8.1 Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| Plan: `C:` y `A:` (líneas citadas en cada sección); `G:L214` | Alcance, horas, cierres, DoD, rutina, CI condicional, licencias y avisos de terceros, GitHub flow [23] |
| `PV/.github/workflows/verificar.yml` | Control de secretos del repositorio documental del Plan (no es la CI del sistema) |
| LD: `GEN`, `N5X/` con `salidas/`, `GHF`, `GFE`, `GHA`, `TUS/` | Capas, contenedores, devcontainer, plantillas, ramas, CI |
| LE: `.devcontainer/`, `.github/workflows/ci.yml` | Devcontainer MAUI; CI .NET 10 |
| `CONT` | Temario de referencia |
| Docker Docs: what-is-a-container, what-is-an-image, compose startup-order (URL en las secciones 2 y 3; 2026-12-06) | Contenedor, imagen inmutable, arranque ordenado |
| GitHub Docs, github-flow; Docker Hub, postgis/postgis (2026-12-06) | GitHub flow; imagen de PostGIS |
| Núcleos N1, N2 y N8 (líneas en las secciones 1, 3 y 6) | Lo que esos núcleos esperan de N6 |
| El temario (§4.3, §4.4, §5.4.3, §7) y `COH` | Orden, incrementos, decisiones de la integración |

### 8.2 Diferencias entre el núcleo y el artefacto

Manda el artefacto:
1. **CI, base de las pruebas, motor en Windows y digest.** El núcleo los elevaba a la integración; el artefacto los resuelve (CI opcional condicionada; base del Compose; motor como pregunta abierta L-3; digest opcional).
2. **Licencia y avisos de terceros.** El núcleo pedía confirmar la asignación; el artefacto la confirma en N6.
3. **Manual técnico.** El núcleo no lo traía; se incorporó la ficha de hueco H-2 con dueño en N6.
4. **Orden de N6 y flechas N7 → N6 y N8 → N6.** Se incorporaron en 1.4 y 6, con los incrementos de su caso.
5. **Preguntas identificadoras.** En la sección 3 se usa la redacción condensada del artefacto; el sentido no cambia.

Dos anclas del núcleo se corrigieron contra el Plan: PostgreSQL y PostGIS están en `A:L419` y .NET en `A:L418`; el núcleo dice `L418` y `L417` [E1: `sed -n 414,424p`].
