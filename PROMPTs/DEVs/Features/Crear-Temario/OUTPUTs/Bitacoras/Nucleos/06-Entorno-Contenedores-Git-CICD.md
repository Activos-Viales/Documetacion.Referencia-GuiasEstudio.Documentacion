| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N6 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | Cabecera y §0, «Mapa de carga» (L1-L111); fila «Sos una comisión»: la carta (evidencia 010), §2.2, §3.2, §3.3 y §4. Además, `Cadena-De-Consecuencias` §2 (L61-L83). `Rule-Escalas-De-Juicio` §3.3 (L105-L126). Base: IA.Knowledge.Base @ 4947314 (`git log -1`, 2026-12-06) |
| Lo que cargué de ellas | Clase «diseño de una norma o decisión»: fuentes externas con autor o URL, sin cláusulas inventadas (§2.2). Un `C` sólo funda una pregunta (§3.2; Escalas §3.3). «Comportamiento no es restricción» (§3.3): lo que hacen los laboratorios no fija lo que el temario enseña; lo fija el Plan. Entre opciones, se elige por lo que produce donde cae y gana lo reversible (Cadena §2). P0–P3 de `002` §4 |
| Forma aplicada | `10-Metodo-Preguntas-Forma-Y-Produccion.md` §4 (plantilla del tema) y §5 (fichas de unidad y de tema, nivel y evaluación), leídas el 2026-12-06 |

# N6 — Entorno reproducible, contenedores, Git y CI/CD

**Siglas de anclas.** La raíz es `/vm_ext/workspaces/workspace-dev`. Se usan las de `00-Nucleos-Y-Cohesion.md` §0 (`CT/`, `IN/`, `LD/`, `LE/`, `P:`, R1 a R6, `001`, `002`) y estas:
- `C:` = `P:indexes/01_PLAN-CUERPO.md`; `A:` = `P:indexes/02_PLAN-ANEXOS.md`; `G:` = `P:indexes/05_GLOSARIO-Y-REFERENCIAS.md`;
- `PV/` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/`;
- `GEN` = `LD/Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md`; `N5X/` = `LD/Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/`;
- `GHF` = `LD/Guides/GitFlow/Git-Flow-Guides/GitHubFlow-Practice-Guide/Guia-Practica-GitHubFlow.md`; `GFE` = `LD/Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Estandares-Modelo-Ramas.md`;
- `GHA` = `LD/Guides/Despliegue/GitHub-Action-Guide/GitHub-Action-Guide.md`; `TUS/` = `LD/Guides/Media-File/Tus-Service/Demos/`;
- `CONT` = `IN/Temario-Desarrollo-Contenedores.md`; `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`.

Cada ancla que funda una decisión declara su clase: [E1] comando con salida, [E2] cita con archivo y línea, [E3] contraejemplo, [E4] regla o restricción del folio 002, [C] conjetura. Las URL se consultaron el 2026-12-06.

## Índice

1. [Propósito y alcance del núcleo](#1-propósito-y-alcance-del-núcleo)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas)
4. [Plan de unidades](#4-plan-de-unidades)
5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos)
6. [Dependencias](#6-dependencias)
7. [Contradicciones asignadas (K#)](#7-contradicciones-asignadas-k)
8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia)
9. [Fuentes](#9-fuentes)
10. [Lo que revisé y está bien](#10-lo-que-revisé-y-está-bien)
11. [Preguntas abiertas](#11-preguntas-abiertas)
12. [Control de cambios](#12-control-de-cambios)

## 1. Propósito y alcance del núcleo

### 1.1 Foco y relación con los tres focos

N6 es un derivado: concreta el «etc.» de F6 (`002` §1, F6) [E4]. No es un cuarto foco. Le da a los tres focos de F5 el piso común sobre el que se trabaja:
- **A (N1 a N3):** el esqueleto «levanta desde cero», punto 4 de la definición de terminado (`A:L239`) [E2].
- **B (N7):** la rutina del Plan (ramas cortas, revisión, integración frecuente) es Git en práctica (`A:L279-L282`, `L342`) [E2].
- **C (N8):** especificación, plan y tareas se versionan con el código; N8 toma de N6 las ramas cortas y, como opcional, la CI del contrato OpenAPI (`08-Desarrollo-Asistido-IA-SDD.md:L285`, `L385`) [E2].

Tesis para un novel: **el mismo repositorio, en otra computadora, da el mismo sistema**: «igual en cada equipo, en la demostración y en el organismo» (`C:L236`) [E2]. «El mismo sistema» quiere decir las mismas versiones declaradas en el repositorio: el mismo SDK y las mismas etiquetas de imagen. No quiere decir la misma imagen byte a byte. Una etiqueta con versión «se rehace ante cambios de la base», y alcanza para «"mismo SDK"», no para «"misma imagen"» (`GEN:L1537`) [E2]. La misma imagen exige digest (T-N6.3.4, opcional).

### 1.2 Capacidades del proyecto que cubre

De R1 §3: la 9, Docker (`C:L236`); la 11, Git con ramas cortas, revisión y secretos fuera (`C:L341`; `A:L280`, `L342`, `L414`); la base real de la 10 (`C:L237`); la 14, respaldo y restauración (`A:L133`, `L228`); la 15, «licencia, autores y atribución desde el primer aporte» (`C:L341`), con los componentes «Registrados en el archivo de avisos de terceros» (`A:L421`) y la documentación de la instalación que la tarea 9 asigna a A (`C:L328`); y las «versiones fijadas» del SDK de la 1 (`C:L229`, `C:L341`) [E2].

### 1.3 Escenarios, contextos y actores

- **Escenarios.** E4 es el propio: «Desde otra computadora, sistema levantado con contenedores desde cero» (`A:L205`), cláusula del cierre del compromiso a cargo del practicante A [E2]. E1 y E2 son lo que se demuestra sobre ese sistema. E7 entra por la rutina de ramas y revisión.
- **Contextos.** C1 cambia qué se versiona, no cómo se integra; C3 decide el nivel (§4); C2: MAUI queda fuera.
- **Actores.** El practicante A, referente de «contenedores y base» en la tarea 5 (`A:L352`); revisión entre los tres (`A:L342`); primera integración a las 36 h (`A:L388`) [E2]; tutores, con la DoD (`A:L239`).

### 1.4 Qué queda fuera

- Producción, Kubernetes, Helm, registros y firma de imágenes: el Plan no los nombra; `grep -ci 'kubernetes\|helm'` da 0 en sus seis índices [E1]. No tienen unidad. Van como **lectura opcional**, sin evaluación (K19):
  - CD y registros de imágenes (`CONT:L229-L249`);
  - SBOM y procedencia (`CONT:L250-L258`; `GEN` §9, `L1581`);
  - Kubernetes y Helm (`CONT:L271-L279`);
  - GitFlow con ramas de versión `release/x.y` (`GFE:L152`; K-N6.a).

  El digest frente a la etiqueta sí queda en el temario, como tema opcional T-N6.3.4.
- El esquema y sus migraciones (N2); las pruebas (N5); la infraestructura del organismo (`A:L269`) [E2].

## 2. Voces de la comisión

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-OPS (devops) | El orden imagen → Compose → arranque desde cero; el healthcheck como condición de arranque; la CI como verificación de la integración | Que «integrada» en la definición de terminado se cumpla sin CI. Pidió CI esencial |
| V-NET (referente .NET) | Imagen multi-stage del SDK al runtime; `global.json` para fijar el SDK; el devcontainer de LE como ejemplo vivo | Que el temario use SQL Server porque `CONT` lo usa en sus laboratorios |
| V-QA (QA) | Que «levanta desde cero» sea una verificación con salida, no una afirmación; la base real para las pruebas de integración (`C:L237`) | Que un ejemplo «existente» sin salida registrada se cuente como probado |
| V-ACA (contenidos académicos) | El nivel por el Plan (`N10` §5.4); separar lo que pide el compromiso de las 60 h de lo que trae `CONT` | Que el núcleo arrastre Kubernetes, digests y SBOM para noveles (K19) |

**Desacuerdos y su resolución:**

1. **CI esencial o no (V-OPS frente a V-ACA).** «CI si se provee» (`A:L352`); CI pendiente del organismo, con «pruebas locales» (`A:L466`) [E2]. La DoD pide «revisada…, integrada, y el sistema levanta desde cero» (`A:L239`), sin CI. Resolución: integración frecuente y revisada, esencial (U-N6.1); CI **opcional condicionada** (U-N6.6). Reversible; condición comprobable: la fila 13–17 de `A:L466`.
2. **Etiqueta o digest (V-OPS frente a V-ACA).** Una etiqueta «fija» cambia de contenido; el digest no (`N5X/README.md:L12`) [E2]. Una etiqueta con versión sirve para «"mismo SDK"», no para «"misma imagen"» (`GEN:L1537`). Para desarrollar alcanza «mismo SDK»: etiqueta fija más `global.json` (`GEN:L1549`) [E2]. GEN pide «Digest en toda imagen que el repo nombra para construir lo publicado» (`GEN:L1534`) [E2]. Resolución: en lo esencial, etiqueta con versión y `global.json`, con la promesa acotada a «mismo SDK»; el digest, opcional (T-N6.3.4). Si la instalación en el organismo es «lo publicado» depende del entorno de destino, que está «a confirmar» (`A:L466`): se eleva a la integración junto con K-N6.c (§7).
3. **Devcontainer estándar (V-NET frente a V-ACA).** El Plan nombra VS Code, Git y «motor de contenedores de licencia permitida», no devcontainer (`C:L341`) [E2]. El de LE es de MAUI Android, `--privileged` y USB (`LE/.devcontainer/devcontainer.json:L2-L6`) [E2]. Opcional; el de LE, contraejemplo de alcance.
4. **SQL Server (V-NET).** Retirada. PostgreSQL con PostGIS es decisión fija del organismo (R1 §2; `C:L233`) [E2]. Ver §7, K-N6.b.
5. **Ejemplo sin salida (V-QA).** Se aplica `N10` §6.2: un ejemplo existente sin salida registrada cuenta como A CONSTRUIR para la compuerta G2.

## 3. Mapa conceptual y cadena de preguntas

### 3.1 Mapa conceptual

Una flecha X → Y quiere decir que Y usa lo que X produce. Las cajas punteadas son opcionales (§4).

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

### 3.2 Cadena de preguntas

De lo general a lo particular, como el mapa-simple (`N10` §3.1), con las tres condiciones de `N10` §3.2. Las preguntas son **propuesta de esta comisión**; las respuestas llevan ancla.

| # | Pregunta identificadora | Concepto | Qué no es (vecino) | Artefacto → siguiente | Ancla de la respuesta |
| --- | --- | --- | --- | --- | --- |
| 1 | ¿Cómo trabajan tres personas sobre el mismo código, sabiendo quién cambió qué y pudiendo volver atrás? | Repositorio Git y commit | No es una carpeta compartida ni un respaldo | El repositorio, que la 2 usa | Objetivo de formación 6: «equipo con control de versiones» (`C:L153`) [E2] |
| 2 | ¿Cómo entra mi cambio a la línea común sin romperla y con otro que lo mire antes? | Rama corta y pull request revisado (GitHub flow) | No es GitFlow con ramas de versión: el Plan no las pide | La rama principal integrada, que la 10 verifica | `GHF:L73-L80`; `A:L414` con [23] (`G:L214`) [E2] |
| 3 | ¿Dónde va la contraseña de la base si el repositorio no puede tenerla? | Secretos fuera del repositorio | No es un archivo de configuración versionado con la clave «de prueba» | Variables de entorno, que la 8 inyecta | Secretos fuera aun con repositorio privado (`A:L414`); «Variables de entorno y archivos .env» (`CONT:L77`); contraejemplo, una clave en claro en `environment:` (`TUS/compose.yaml:L9-L10`) [E2] |
| 4 | ¿Cómo hago que la base corra igual en mi equipo y en el de mi compañero sin instalarla en ninguno? | Contenedor creado desde una imagen | No es una máquina virtual: comparte el kernel | Un contenedor de PostGIS, que la 5 hace durable | «A container is an ordinary process on your computer… that runs in isolation» ([docs.docker.com, what-is-a-container](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)) [E2] |
| 5 | ¿Qué pasa con los datos cuando borro ese proceso aislado y lo vuelvo a crear? | Volumen nombrado | No es la capa escribible del contenedor, que se pierde con él | Datos que sobreviven, que la 8 declara | `TUS/compose.yaml:L8`: «volumen nombrado: sobrevive a borrar el contenedor» [E2] |
| 6 | ¿Cómo sé que los tres compilamos con el mismo SDK? | Versión del SDK fijada en el repositorio | No es «instalar la última», ni es «misma imagen»: una etiqueta con versión «se rehace ante cambios de la base» (`GEN:L1537`); la misma imagen exige digest (T-N6.3.4, opcional) | `global.json` y etiquetas con versión, que la 7 usa | «Versiones fijadas» en la tarea 5 (`C:L341`); «Para desarrollar alcanza "mismo SDK"» (`GEN:L1549`); «un `global.json` en el repo rechaza la imagen de desarrollo desalineada» (`N5X/README.md:L16`, E5-6) [E2] |
| 7 | ¿Cómo empaqueto la API para que corra donde no hay SDK? | Imagen multi-stage | No es copiar la carpeta `bin` a otra máquina | Imágenes de API y panel, que la 8 compone | Imagen de desarrollo, de CI y de ejecución (`GEN:L1359`) [E2]; multi-stage en `CONT:L51` [E2] |
| 8 | ¿Cómo levanto base, API y panel juntos con un solo comando en una computadora que nunca los tuvo? | Docker Compose | No es un orquestador de producción como Kubernetes | `compose.yaml`, que la 9 ordena | «base, API y panel en contenedores levantados juntos» (`C:L236`); E4 (`A:L205`) [E2] |
| 9 | ¿Cómo evito que la API arranque antes de que la base acepte conexiones? | Healthcheck y `depends_on` con condición | No es `depends_on` solo: «Compose does not wait until a container is "ready", only until it's running» | Arranque ordenado, que E4 necesita | [docs.docker.com, startup-order](https://docs.docker.com/compose/how-tos/startup-order/) [E2]; `CONT:L107-L115` |
| 10 | ¿Quién comprueba cada cambio sin depender de que alguien se acuerde de correr las pruebas? | Integración continua | No es entrega ni despliegue continuo | Un PR con verificación, que vuelve a la 2 | Definición de CI de Fowler, en `GHA:L105-L109` [E2]; en el Plan, «CI si se provee» (`A:L352`) |

**Caso conducido.** Las diez preguntas recorren un solo paso del caso común de `N10` §3.5: la cláusula E4 del compromiso, **en otra computadora** y sobre un sistema levantado desde cero, con «consulta de zona y ruta; alta, modificación y consulta de un tramo con superficie» (`A:L205`) [E2]. El dato del tramo es sintético, nunca de SigmaVial (K22).

### 3.3 Pregunta identificadora por tema

La cadena de §3.2 va de lo general a lo particular y no cubre todos los temas. `N10` §5.2 pide «la identificadora de cada concepto» en cada tema [E4]. Esta tabla da la de cada tema: la fila de §3.2 cuando existe, o una pregunta propia. Las preguntas nuevas son **propuesta**; sus respuestas llevan ancla. Las preguntas guía y la metodología siguen por unidad (§4).

| Tema | Pregunta identificadora | Ancla de la respuesta |
| --- | --- | --- |
| T-N6.1.1 | §3.2, fila 1 | `C:L153` |
| T-N6.1.2 | §3.2, fila 2 | `GHF:L73-L80`; `A:L414` |
| T-N6.1.3 | §3.2, fila 3 | `A:L414`; `CONT:L77` |
| T-N6.1.4 | ¿Cómo sabe quien recibe el sistema de quién es cada parte y bajo qué licencia la puede usar? | «licencia, autores y atribución desde el primer aporte» (`C:L341`); licencia aprobada por la OSI (`A:L414`); avisos de terceros (`A:L421`) [E2] |
| T-N6.2.1 | §3.2, fila 4 | docs.docker.com, what-is-a-container |
| T-N6.2.2 | ¿De dónde saco una base PostgreSQL que ya trae PostGIS, sin instalar la extensión a mano? | «This image is based on the official postgres image» (hub.docker.com/r/postgis/postgis) [E2] |
| T-N6.2.3 | §3.2, fila 5 | `TUS/compose.yaml:L8` |
| T-N6.2.4 | ¿Qué programa ejecuta los contenedores en mi equipo y con qué licencia se puede usar en el organismo? | Docker Engine y Compose, Apache 2.0 (`A:L422`); Docker Desktop «No se usa en el organismo» (`A:L423`) [E2] |
| T-N6.3.1 | ¿Qué partes del entorno tienen que coincidir para que el mismo código dé lo mismo en dos equipos? | Las seis capas (`GEN:L288-L300`) [E2] |
| T-N6.3.2 | §3.2, fila 6 | `C:L341`; `GEN:L1549` |
| T-N6.3.3 | ¿Puedo tener las herramientas de desarrollo dentro de un contenedor que el repositorio define? | «Contenedor de desarrollo definido por un `devcontainer.json`» (`GEN:L1356`) [E2] |
| T-N6.3.4 | ¿Una etiqueta con versión garantiza que la imagen no cambió? | No: «"mismo SDK"» sí, «"misma imagen"» no (`GEN:L1537`); el digest no se mueve (`N5X/README.md:L12`) [E2] |
| T-N6.4.1 | §3.2, fila 7 | `GEN:L1359`; `CONT:L51` |
| T-N6.4.2 | ¿Cómo le llega a la API la cadena de conexión cuando corre en un contenedor? | «Variables de entorno y archivos .env» (`CONT:L77`); contraejemplo en `TUS/compose.yaml:L10` [E2] |
| T-N6.5.1 | §3.2, fila 8 | `C:L236`; `A:L205` |
| T-N6.5.2 | §3.2, fila 9 | docs.docker.com, startup-order |
| T-N6.5.3 | ¿Cómo sé que un respaldo de la base sirve antes de necesitarlo? | Restauración «en contenedor limpio con permisos intactos» (`A:L228`); respaldo probado (`A:L133`) [E2] |
| T-N6.5.4 | ¿Qué necesita leer alguien del organismo para instalar el sistema sin los practicantes al lado? | Tarea 9: «A instalación, contenedores, respaldo y avisos de terceros» (`C:L328`) [E2] |
| T-N6.6.1 | §3.2, fila 10 | `GHA:L105-L109` |
| T-N6.6.2 | ¿Dónde está escrito qué corre la CI y cuándo? | `GHA` §5, desde `L463`; `LE/.github/workflows/ci.yml` [E2] |

## 4. Plan de unidades

Cada unidad sigue la ficha de `N10` §5.1, y sus temas, la de §5.2. **Nivel**, por `N10` §5.4: el compromiso de 60 h incluye «API y panel en contenedores con pruebas contra base real» (`C:L178`) [E2], y Git es base exigida (`C:L341`). **Horas:** la tarea 5 ocupa las horas 17–24 y 33–36 (`C:L383`, `C:L385`), con 12 h por referente (`A:L352`) [E2]. El Plan no reparte esas horas entre temas: el reparto por unidad queda **sin fuente** y lo mide el piloto (`N10` §8.2). **Evaluación:** cada unidad dice qué punto de la definición de terminado ejercita (`A:L239`), más la prueba de identificación de `N10` §5.5.

### U-N6.1 Git y trabajo en equipo con ramas cortas

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E7, E4. C1: B y C |
| Objetivo | Integrar un cambio propio a la rama principal mediante una rama de 8 h o menos y un pull request aprobado por un compañero, sin versionar secretos, en un repositorio que declara su licencia, sus autores y sus avisos de terceros |
| Prerrequisitos | Ninguno de N6. Terminal y editor: es el piso que GEN pide a su lector, «uso de una terminal» (`GEN:L12`) |
| Nivel | **Esencial** (`C:L341`; `A:L280`; objetivo de formación 6, `C:L153`) |
| Evaluación | DoD punto 4, «revisada…, integrada» (`A:L239`); rutina de apertura y cierre (`A:L279`) |

- **T-N6.1.1 Repositorio, commit e historia.** Qué es: el registro de cambios con autor. Resuelve: quién cambió qué y cómo volver. No es: un respaldo de la base. Fuente: `C:L153`; Git con licencia GPL v2 (`A:L424`).
- **T-N6.1.2 GitHub flow.** Qué es: una rama principal y ramas cortas que entran por pull request (`GHF:L73-L80`; [docs.github.com, github-flow](https://docs.github.com/en/get-started/using-github/github-flow): «GitHub flow is a lightweight, branch-based workflow»). Resuelve: integrar seguido sin romper. No es: GitFlow (§7, K-N6.a). Reglas del Plan: rama ≤ 8 h de trabajo y ≤ 7 días corridos (`A:L280`); un revisor, dos si toca esquema, seguridad o capas (`A:L342`) [E2].
- **T-N6.1.3 Secretos y `.gitignore`.** Qué es: lo que no entra al repositorio (claves, `.env`, `bin/`, `obj/`, datos reales). Resuelve: que la clave no viaje con el clon. No es: «repo privado, entonces da igual»: el Plan pide secretos fuera aun con repositorio privado (`A:L414`). Datos reales fuera del repositorio o conjunto ficticio (`A:L269`) [E2]. Plantilla: `GEN` Anexo A.18 (`GEN:L3096`).
- **T-N6.1.4 Licencia, autoría y avisos de terceros.** Qué es: lo que el repositorio declara desde el primer aporte, «licencia, autores y atribución» (`C:L341`) [E2]. Resuelve: que quien recibe el sistema sepa de quién es cada parte y con qué permiso la usa. Todo lo que se entrega lleva una licencia aprobada por la OSI (`A:L414`), y los componentes que fijen los practicantes quedan «Registrados en el archivo de avisos de terceros» (`A:L421`) [E2]. Las imágenes que el sistema entrega también llevan avisos: PostgreSQL y PostGIS se entregan como «imagen de la base», con «Conservar los avisos / ver GPL» (`A:L418`), y .NET, con «Conservar los avisos» (`A:L417`) [E2]. No es: la licencia de las herramientas de desarrollo, como Git (`A:L424`), que no se entregan.
- **Preguntas guía:** ¿Qué tamaño máximo tiene mi rama, en horas y en días? ¿Qué archivo de este cambio no debería estar en el repositorio? ¿Qué componente nuevo de este cambio va al archivo de avisos de terceros? ¿Cuándo no aplica? Cuando el cambio es una prueba exploratoria, que vive en «rama sin integrar» (`A:L134`) [E2].
- **Metodología.** B: la historia de N7 se vuelve una rama y un PR; el revisor usa los criterios de aceptación. C: la especificación, el plan y las tareas de N8 se versionan con el código, y cada tarea es una rama corta (`08-Desarrollo-Asistido-IA-SDD.md:L313`) [E2]. Actividad esencial: los seis pasos del modelo (`GHF:L73-L80`) sobre el escenario 01 de GHF, «Funcionalidad nueva» (`GHF:L188`), con los tres integrantes rotando (`GHF:L130-L140`), que calzan con los tres practicantes. La precondición del escenario 01 es el 00 terminado y `main` protegida (GHF §3, «Precondición»), y el 00 incluye «pipeline» (`GHF:L187`) [E2]: en lo esencial, del 00 se toman sólo el repositorio y la rama protegida. Los demás escenarios no son esenciales (`GHF:L187-L194`) [E2]:
  - el pipeline del 00 y el 03, cuya CI es «el control que sostiene todo el modelo», se condicionan a U-N6.6;
  - el 02 (defecto de producción), el 04 (feature flag), el 05 (reversión), el 06 (vista previa) y el 07 (cierre y auditoría) van como opcionales.
- **Ejemplos:** EJ-N6.1, EJ-N6.2, EJ-N6.3 (§5).

### U-N6.2 Contenedores, imágenes y volúmenes: la base en un contenedor

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E4, E1. C3 |
| Objetivo | Levantar PostgreSQL con PostGIS en un contenedor con volumen nombrado, borrarlo y recrearlo sin perder los datos |
| Prerrequisitos | U-N6.1 |
| Nivel | **Esencial**: es la «base real» del compromiso (`C:L178`, `C:L237`) |
| Evaluación | DoD punto 3, integración contra PostGIS (`A:L239`): la base que N2 y N5 usan existe y persiste |

- **T-N6.2.1 Contenedor frente a máquina virtual.** Definición en §3.2, fila 4. «Images are immutable» ([docs.docker.com, what-is-an-image](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-an-image/)) [E2]; en LD, `GEN:L1352-L1355`.
- **T-N6.2.2 La imagen de PostGIS.** «This image is based on the official postgres image» ([hub.docker.com/r/postgis/postgis](https://hub.docker.com/r/postgis/postgis)) [E2]. Qué versión fijar: **SIN VERIFICAR**; la decide la segunda instancia con la versión que N2 y N9 necesiten.
- **T-N6.2.3 Volumen y bind mount.** Qué es cada uno y qué problema trae el bind mount en Linux: lo que el contenedor escribe como root queda de root (`N5X/README.md:L14`, E5-4) [E2].
- **T-N6.2.4 El motor.** Docker Engine y Compose, Apache 2.0 (`A:L422`) [E2]; Windows, en §7, K-N6.c.
- **Preguntas guía:** ¿Dónde quedan los datos si borro el contenedor? ¿Qué no fija la imagen? Los bytes del código montado ni la configuración de git del anfitrión (`N5X/README.md:L11`) [E2]. ¿Cuándo no aplica? En producción (`A:L269`).
- **Metodología.** B y C no difieren; guía el referente A (`A:L352`).
- **Ejemplos:** EJ-N6.4, EJ-N6.5, EJ-N6.6.

### U-N6.3 El entorno fijado: versiones, bytes y devcontainer

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E4, con el sistema operativo de la estación (Windows o Linux) como variación dentro de E4, no como contexto: C2 es el cliente (`00-Nucleos-Y-Cohesion.md:L72`) |
| Objetivo | Declarar en el repositorio la versión del SDK, la etiqueta con versión de cada imagen y la política de fin de línea, y comprobar que un clon en otra máquina compila con el mismo SDK |
| Prerrequisitos | U-N6.1, U-N6.2 |
| Nivel | **Esencial** lo que pide la tarea 5, «versiones fijadas» (`C:L341`): `global.json`, etiquetas con versión y `.gitattributes`. **Opcional**: `.editorconfig`, devcontainer y digest (§2, desacuerdos 2 y 3) |
| Evaluación | DoD punto 4, «el sistema levanta desde cero» (`A:L239`), en una máquina distinta de la del autor |

- **T-N6.3.1 Las capas del entorno.** Seis capas, de los bytes del fuente a la procedencia; «la falla de una capa inferior no se arregla en una superior» (`GEN:L288-L300`) [E2]. Para el novel bastan las capas 1 a 4.
- **T-N6.3.2 `global.json` y `.gitattributes`; `.editorconfig`, opcional.** Plantillas: `GEN` A.1 a A.3 (`GEN:L2530`, `L2578`, `L2605`). El `global.json` hace cumplir «mismo SDK»: con dos imágenes «de .NET 10» que traen SDK distintos, «un `global.json` en el repo rechaza la imagen de desarrollo desalineada» (`N5X/README.md:L16`, E5-6) [E2]. El riesgo de los bytes: un clon con `core.autocrlf=true` montado en Linux da `bash\r` y archivos «modificados» sin cambios (`N5X/README.md:L13`, E5-3) [E2]. `.editorconfig` es opcional: el Plan no lo nombra (`grep -ci editorconfig` da 0 en sus seis índices) [E1].
- **T-N6.3.3 Devcontainer (opcional).** Qué es: «Contenedor de desarrollo definido por un `devcontainer.json`» (`GEN:L1356`) [E2]. No es: la solución a todo; un `.cs` en otra codificación «falla igual adentro» (`GEN:L1530-L1531`) [E2].
- **T-N6.3.4 Etiqueta con versión y digest (opcional).** Qué es: el digest identifica el contenido de una imagen; la etiqueta, aunque sea «fija», puede apuntar a otro contenido (`N5X/README.md:L12`, E5-2) [E2]. Resuelve: «"misma imagen"», que la etiqueta no da (`GEN:L1537`) [E2]. No es: lo que el novel necesita para desarrollar, donde «alcanza "mismo SDK"» (`GEN:L1549`) [E2]. GEN lo pide en «toda imagen que el repo nombra para construir lo publicado» (`GEN:L1534`) [E2]; si ese es el caso del proyecto queda elevado (§2, desacuerdo 2).
- **Preguntas guía:** ¿Qué archivo del repositorio dice con qué SDK se compila? ¿Qué cambia si mi compañero usa Windows? ¿Cuándo no aplica el devcontainer? Cuando aparece lo que GEN llama «La señal de alarma»: «una regla que sólo se cumple “si usás el devcontainer”» (`GEN:L1540`) [E2].
- **Metodología.** B y C: el asistente de C corre en el mismo entorno fijado y no instala versiones por su cuenta [C: criterio de esta comisión, funda una pregunta a N8].
- **Ejemplos:** EJ-N6.7, EJ-N6.17, EJ-N6.8, EJ-N6.16.

### U-N6.4 La imagen de la aplicación: API y panel

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E1, E2, E4 |
| Objetivo | Escribir un Dockerfile multi-stage que compile la API (o el panel) con la imagen del SDK y la ejecute en la del runtime |
| Prerrequisitos | U-N6.3; U-N1 (esqueleto), U-N3 (API) y U-N4 (panel) por ID, cuando esos núcleos los fijen |
| Nivel | **Esencial** (`C:L178`, `C:L236`) |
| Evaluación | DoD punto 4; la imagen arranca y responde [A CONSTRUIR: la prueba de humo la define N5] |

- **T-N6.4.1 Dockerfile y multi-stage.** Contenidos de `CONT:L32-L58`. Tres roles de imagen: desarrollo, CI y ejecución (`GEN:L1359`) [E2]. No es: copiar la salida de `dotnet publish` del equipo del autor.
- **T-N6.4.2 Configuración por variables.** La cadena de conexión y las claves llegan por el entorno. Contraejemplo: `TUS/compose.yaml:L10` pasa «clave-de-demo-cambiar» en claro [E2].
- **Preguntas guía:** ¿Qué etapa tiene el SDK y cuál no? ¿Por dónde entra la contraseña de la base? ¿Cuándo no aplica? Al depurar en el equipo propio.
- **Metodología.** B y C iguales.
- **Ejemplos:** EJ-N6.9, EJ-N6.10.

### U-N6.5 El sistema desde cero con Compose

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; **E4** (cierre del compromiso, `A:L205`); E1 y E2 encima |
| Objetivo | Clonar el repositorio en otra computadora, siguiendo su guía de instalación, y con un solo comando levantar PostGIS, API y panel en orden; luego cumplir la cláusula completa: «consulta de zona y ruta; alta, modificación y consulta de un tramo con superficie» (`A:L205`) |
| Prerrequisitos | U-N6.2, U-N6.4; N2 (esquema y semilla) |
| Nivel | **Esencial** el arranque desde cero (`A:L205`) y su guía de instalación (`C:L178`, `C:L328`). **Complementario** la restauración en contenedor limpio (`A:L228`, cierre de la etapa base) y el respaldo probado (`A:L133`, Bloque 1) |
| Evaluación | Cláusula A del cierre del compromiso (`A:L205`); DoD punto 4 |

- **T-N6.5.1 `compose.yaml`.** Servicios, redes, volúmenes, variables y `.env` (`CONT:L70-L79`). Ejemplo de un servicio: `TUS/compose.yaml:L1-L15` [E2].
- **T-N6.5.2 Arranque ordenado.** «On startup, Compose does not wait until a container is "ready", only until it's running»; con `condition: service_healthy`, la dependencia tiene que estar «healthy» ([docs.docker.com, startup-order](https://docs.docker.com/compose/how-tos/startup-order/)) [E2]. Es la diferencia entre «dependencia de arranque y disponibilidad real» (`CONT:L114`).
- **T-N6.5.3 Respaldo y restauración (complementario).** Restauración «en contenedor limpio con permisos intactos» (`A:L228`) [E2]. El procedimiento con PostgreSQL es de N2 (EJ-N2.12, `02-Persistencia-Y-Esquema-Versionado.md:L360`).
- **T-N6.5.4 La guía de instalación.** Qué es: el documento con el que otra persona instala el sistema desde el repositorio. La tarea 9 se la asigna a A: «instalación, contenedores, respaldo y avisos de terceros» (`C:L328`), y el compromiso incluye la «documentación» (`C:L178`) [E2]. Resuelve: que E4 no dependa de que el autor esté al lado. No es: la «guía de usuario», que es de B en la misma tarea (`C:L328`).
- **Preguntas guía:** ¿Qué tiene que existir en la otra computadora antes del primer comando? ¿Cómo sé que la base está lista y no sólo corriendo? ¿Cuándo no aplica? En el organismo, cuyo entorno de destino está «a confirmar» (`A:L466`).
- **Metodología.** Ensayo de E4 entre pares: uno clona en una máquina ajena y el otro observa. B y C iguales.
- **Ejemplos:** EJ-N6.11 (integración), EJ-N6.12.

### U-N6.6 Integración continua

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E7. C1: en C verifica el contrato OpenAPI (N8) |
| Objetivo | Leer y modificar un workflow que compila, corre las unitarias y las de integración contra PostGIS en cada pull request |
| Prerrequisitos | U-N6.1, U-N6.5; N5 (las pruebas) |
| Nivel | **Opcional condicionado**: «CI si se provee» (`A:L352`); entorno de CI «a confirmar», con «pruebas locales» (`A:L466`) [E2]. Sube a complementario si el organismo provee CI |
| Evaluación | Un PR que rompe una prueba queda en rojo antes del merge (escenario 03 de GHF, `GHF:L183-L197`) |

- **T-N6.6.1 Qué es CI.** Integración frecuente a la línea principal, verificada por una construcción automatizada con pruebas (`GHA:L105-L109`, cita a Fowler) [E2]. No es CD.
- **T-N6.6.2 Anatomía de un workflow.** `on`, `jobs`, `runs-on`, `steps` (`GHA` §5, desde `L463`). La plataforma, GitHub Actions, es **supuesto de esta comisión**: el Plan no nombra plataforma de CI (`grep -n -i 'actions'` sobre `C:`, `A:` y `G:` no da filas) [E1], y el entorno de CI está «a confirmar» (`A:L466`) [E2]. Ejemplo real: `LE/.github/workflows/ci.yml` corre en `ubuntu-latest` con .NET `10.0.x` (`L41`, `L51`) y compila con avisos como error (`L58-L59`) [E2].
- **Preguntas guía:** ¿Qué pasa con un PR cuyas pruebas fallan? ¿Qué verifica la CI que el revisor humano no ve? ¿Cuándo no aplica? Mientras el organismo no la provea: rige la verificación local (`A:L466`).
- **Ejemplos:** EJ-N6.2, EJ-N6.13, EJ-N6.14, EJ-N6.15.

Lo que excede al proyecto (CD, registros, SBOM, Kubernetes, Helm y GitFlow con ramas de versión) no tiene unidad: ningún escenario E1–E7 lo necesita, y va como lectura opcional en §1.4. El digest es el tema opcional T-N6.3.4.

## 5. Tabla consolidada de ejemplos

Rutas verificadas con `ls` el 2026-12-06 [E1]. «Con salida» quiere decir que la guía de origen registra su salida; sin ella, cuenta como A CONSTRUIR para G2 (`N10` §6.2). Caso de estudio: Relevamiento-Tramos-Viales-V1. Cada ejemplo existente que usa .NET declara su SDK, leído de su archivo [E2]. El Plan fija .NET 10 (`C:L229`): los ejemplos con SDK 8.0 muestran el mecanismo con otra versión que la del Plan.

| Id | Tema | Tipo | Estado | Ruta o descripción | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N6.1 | T-N6.1.2 | puntual | existente | `GHF`: esencial, el escenario 01 con los tres integrantes rotando; los demás, condicionados u opcionales (U-N6.1) | E7 | Ensayo de la rutina de ramas del equipo |
| EJ-N6.2 | T-N6.1.3, U-N6.6 | puntual | existente | `PV/.github/workflows/verificar.yml` (secretos versionados, tokens y `.md` vacíos, `L18-L45`) | E7 | Control de secretos en un repositorio documental, el del Plan. No es la CI del sistema |
| EJ-N6.3 | U-N6.1 | puntual | A CONSTRUIR | Repositorio del caso con licencia, autores, archivo de avisos de terceros, `.gitignore`, `.env.example` y un PR revisado | E7 | Punto de partida del caso |
| EJ-N6.4 | T-N6.2.1 | puntual | existente, con salida | `N5X/e1-que-fija-el-contenedor/`; `N5X/salidas/E5-1-que-fija-el-contenedor.txt`. SDK 8.0 por digest (`experimento.sh:L7`) | E4 | Qué fija y qué no fija un contenedor |
| EJ-N6.5 | T-N6.2.3 | puntual | existente, con salida | `N5X/e4-uid-en-bind-mount/`; `N5X/salidas/E5-4-uid-en-bind-mount.txt`. SDK 8.0 por digest (`experimento.sh:L7`) | E4 | Permisos en el bind mount |
| EJ-N6.6 | U-N6.2 | puntual | A CONSTRUIR | PostGIS en contenedor con volumen; se borra, se recrea y el tramo sintético sigue | E4, E1 | Base que usan N2 y N5 |
| EJ-N6.7 | T-N6.3.2 | puntual | existente, con salida | `N5X/e3-clon-windows-en-linux/`; plantillas `GEN` A.1–A.3. SDK 8.0 por digest (`experimento.sh:L5`) | E4 | Clon Windows/Linux sin falsos cambios |
| EJ-N6.8 | T-N6.3.3 | contraejemplo | existente | `LE/.devcontainer/` (MAUI Android, `--privileged`, USB). SDK 10.0 (`Dockerfile:L9`) | — | Devcontainer fuera del alcance de las 60 h |
| EJ-N6.9 | U-N6.4, U-N6.5 | puntual | existente, sin salida registrada | `TUS/Dockerfile`, `TUS/compose.yaml`, `TUS/scripts/probar.sh`. `sdk:10.0.404` y `aspnet:10.0.15` (`Dockerfile:L2`, `L9`) | — | Imagen y Compose de un servicio .NET 10 |
| EJ-N6.10 | U-N6.4 | puntual | A CONSTRUIR | Dockerfile multi-stage de la API y del panel del caso | E1, E2 | Imágenes del sistema |
| EJ-N6.11 | U-N6.5 (con T-N6.5.4) | integración | A CONSTRUIR | `compose.yaml` con PostGIS, API y panel, healthcheck, `.env` fuera del repositorio, y la guía de instalación; clon en otra computadora, consulta de zona y ruta, y alta, modificación y consulta de un tramo con superficie | **E4**, E1 | Cláusula A del cierre del compromiso, completa (`A:L205`) |
| EJ-N6.12 | T-N6.5.3 | puntual | A CONSTRUIR | Restauración en contenedor limpio con permisos intactos, con N2 | E4 | Cláusula 12 de la etapa base (`A:L228`) |
| EJ-N6.13 | U-N6.6 | puntual | existente | `LE/.github/workflows/ci.yml` (clon local 18 commits detrás de `origin/main`, K17). .NET `10.0.x` (`L51`) | E7 | Workflow .NET 10 real |
| EJ-N6.14 | U-N6.6 | puntual | existente | `LD/Guides/GitFlow/Estandares-Modelo-Ramas-Guide/Anexos/workflows/ci.yml`; `GEN` A.12 (`L2872`). «el SDK de .NET 10» (`ci.yml:L42`) | E7 | Plantillas de CI comentadas |
| EJ-N6.15 | U-N6.6 | integración | A CONSTRUIR | Workflow del caso: compilar, unitarias e integración contra PostGIS en cada PR | E7, E4 | CI si el organismo la provee |
| EJ-N6.16 | T-N6.3.4 (opcional) | puntual | existente, con salida | `N5X/e2-etiqueta-vs-digest/`; `N5X/salidas/E5-2-etiqueta-vs-digest.txt`. SDK 8.0 (`N5X/README.md:L12`) | — | Por qué una etiqueta no congela la imagen |
| EJ-N6.17 | T-N6.3.2 | puntual | existente, con salida | `N5X/e6-imagen-dev-vs-ci/`; `N5X/salidas/E5-6-imagen-dev-vs-ci.txt`. SDK 10.0 por digest (`experimento.sh:L6`) | E4 | `global.json` rechaza la imagen de desarrollo desalineada |

LE, con `git status -sb`: «main...origin/main [detrás 18]» [E1]; EJ-N6.13 se cita desde `origin/main`.

## 6. Dependencias

| Dirección | Núcleo | Qué | Coherencia con el mapa §3 |
| --- | --- | --- | --- |
| Toma | N2, N3, N4 | Esquema y semilla; API; panel | Coincide (N2, N3, N4 → N6) |
| Toma | N7, N8 | Historias y tareas que se vuelven ramas | **Diferencia declarada**: el mapa no traza N7 → N6 ni N8 → N6; sólo afecta la metodología de U-N6.1 |
| Toma | N10 | Plantilla, fichas, nivel y marcas | Coincide |
| Entrega | N5 | Base real en contenedor y, si existe, la CI | El sentido coincide (N6 → N5). **Diferencia elevada a la integración** (K-N6.e, §7): el nivel de la CI y la vía de la base de las pruebas |
| Entrega | N2, N1 | Git y la base en contenedor **antes** de N2; el arranque desde cero para la DoD punto 4 de N1 | **Diferencia declarada**, la misma que declaran `02-Persistencia-Y-Esquema-Versionado.md:L325` y `01-Arquitectura-Clean-NET-Y-Dependencias.md:L327`. Se resuelve partiendo N6: U-N6.1 a U-N6.3 van en la tarea 5, antes de N2; U-N6.4 y U-N6.5 van después de N3 y N4 |
| Entrega | N8 | Ramas cortas (U-N6.1) y CI opcional para el contrato OpenAPI (U-N6.6) | Coincide con la diferencia que declara N8 (`08-Desarrollo-Asistido-IA-SDD.md:L385`) |
| Entrega | NI | EJ-N6.11, la integración de E4 | Coincide |

## 7. Contradicciones asignadas (K#)

- **K19, nivel (asignada).** Kubernetes, Helm, registros y SBOM van como **lectura opcional** sin unidad (§1.4); el digest, como tema opcional (T-N6.3.4). Anclas: el Plan no los nombra (`grep -ci`, 0 en los seis índices) [E1], y fija Compose como herramienta de desarrollo e instalación (`A:L422`) [E2]. Regla de `N10` §5.4: lo que el Plan no necesita ni como prerrequisito es opcional. Resuelta.
- **K-N6.a, GitFlow frente a GitHub flow (hallada).** GFE trabaja GitFlow, con ramas `release/x.y` (su fila de chequeo C-1: «¿Existe hoy una `release/x.y` viva?», `GFE:L152`), y el Plan cita GitHub flow [23] (`A:L414`; `G:L214`) [E2]. Gana el Plan, y la decisión se ancla sólo en él. GFE resume la nota de 2020 del autor de GitFlow (`GFE:L618-L620`): para un equipo «que hace entrega continua» ese autor «sugiere adoptar un flujo mucho más simple, como GitHub Flow», y piensa en aplicaciones que «se entregan de forma continua» (`GFE:L626-L630`) [E2]. Esa condición no está verificada para el proyecto, así que la nota no funda la decisión. GitFlow va como lectura opcional (§1.4). Resuelta.
- **K-N6.b, SQL Server frente a PostGIS (hallada).** Los laboratorios de `CONT` usan SQL Server (`CONT:L297`, proyecto integrador desde `L322`) y el Plan fija PostgreSQL con PostGIS (`C:L233`) [E2]. Gana el Plan; es la misma decisión que K4 en N2. Resuelta.
- **K-N6.c, motor en Windows (hallada).** `CONT:L17` enseña Docker Desktop; el Plan lo excluye en el organismo (`A:L423`) y anota que en Windows Docker Engine sólo viene dentro de Docker Desktop (`A:L422`) [E2]. Qué motor «de licencia permitida» (`C:L341`) usa una estación Windows no tiene fuente abierta. Podman figura en `CONT:L21`, pero su licencia queda **SIN VERIFICAR**. **Elevada a la integración**: es una decisión de entorno del organismo (`A:L466`). Va con ella la pregunta de si la instalación en el organismo es «lo publicado», que según GEN pide digest (§2, desacuerdo 2).
- **K17, clon de LE atrasado (de N3 y N5; me toca por EJ-N6.13).** Medido [E1] (§5). No cambia el estado del ejemplo; cambia desde dónde se cita.
- **K-N6.d, licencia y avisos de terceros sin núcleo (hallada por la refutación).** La tarea 5 pide «licencia, autores y atribución desde el primer aporte» (`C:L341`) y la tarea 9 le asigna a A los «avisos de terceros» (`C:L328`) [E2]. El mapa no lo asigna (`grep -n -i 'licencia\|terceros' 00-Nucleos-Y-Cohesion.md`, sin filas) y ningún documento de núcleo lo cubría [E1]. N6 lo toma en T-N6.1.4 y T-N6.5.4. **Elevada a la integración** para confirmar la asignación.
- **K-N6.e, CI y base de las pruebas frente a N5 (hallada por la refutación).** N5 hace complementaria su unidad de pipeline y deja que N6 fije si es esencial; N6 la hace opcional condicionada (U-N6.6). N5 levanta la base de sus pruebas con `Testcontainers.PostgreSql`, y N6 se la entrega con Compose (`05-Testing-Variantes-Y-Criterios.md`, fila «Nivel» de su unidad de pipeline y lista de aislamiento; `L248` y `L78` medidos a las 13:37 del 2026-12-06, con N5 en aplicación) [E2]. **Elevada a la integración:** alinear el nivel con el de su consumidor y decidir qué vía da la base de las pruebas.

## 8. Insumos para la segunda instancia

| Prioridad | Insumo | Tipo | Con |
| --- | --- | --- | --- |
| 1 | EJ-N6.11, el sistema desde cero (E4), con salida capturada de un clon en otra máquina | prueba de concepto de integración | N2, N3, N4, NI |
| 2 | Guía U-N6.2 + U-N6.5 «La base y el sistema en contenedores», con EJ-N6.6 y EJ-N6.10 | guía + ejemplos | N2, N5 |
| 3 | Guía U-N6.1 «Git en equipo con GitHub flow», que adapta GHF a tres practicantes con las reglas de `A:L280` y `A:L342` | guía | N7, N8 |
| 4 | Guía U-N6.3 «El entorno fijado», recorte de GEN a las capas 1–4 para noveles | guía derivada | — |
| 5 | EJ-N6.12 restauración y EJ-N6.15 CI, si el organismo la provee | ejemplos | N2, N5 |

Para el piloto (`N10` §8.2): cuántas de las 12 h de la tarea 5 consume cada unidad.

## 9. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| Plan: `C:` y `A:` (líneas citadas en cada sección); `G:L214` | Alcance, horas, cierres, DoD, rutina, CI condicional, licencias y avisos de terceros, GitHub flow [23] |
| `PV/.github/workflows/verificar.yml` | Control de secretos del repositorio documental del Plan (no es la CI del sistema) |
| LD: `GEN`, `N5X/` con `salidas/`, `GHF`, `GFE`, `GHA`, `TUS/` | Capas, contenedores, devcontainer, plantillas, ramas, CI |
| LE: `.devcontainer/`, `.github/workflows/ci.yml` | Devcontainer MAUI; CI .NET 10 |
| `CONT` | Temario de referencia |
| Docker Docs: what-is-a-container, what-is-an-image, compose startup-order (URL en §3 y §4; 2026-12-06) | Contenedor, imagen inmutable, arranque ordenado |
| GitHub Docs, github-flow; Docker Hub, postgis/postgis (2026-12-06) | GitHub flow; imagen de PostGIS |
| Documentos de N1, N2 y N8 (líneas en §6) | Lo que esos núcleos esperan de N6 |

## 10. Lo que revisé y está bien

1. El Plan separa lo de las 60 h (arranque desde cero, `A:L205`) de lo de la etapa base (restauración, `A:L228`): el nivel de U-N6.5 sale de ahí.
2. Los experimentos de `N5X/` tienen su salida versionada en `N5X/salidas/` (nueve archivos, `ls`) [E1]: son existentes con salida en el sentido de `N10` §6.2.
3. GHF trabaja con tres integrantes que rotan (`GHF:L130-L140`), como el equipo del Plan.

## 11. Preguntas abiertas

La refutación no trajo hallazgos de clase C. Quedan las preguntas que el documento ya funda o eleva:

1. **A N8.** ¿El asistente de C corre en el mismo entorno fijado, sin instalar versiones por su cuenta? Es criterio de esta comisión [C] (U-N6.3, metodología).
2. **A la integración.** ¿La instalación en el organismo es «lo publicado» y pide digest (`GEN:L1534`)? Depende del entorno de destino, «a confirmar» (`A:L466`) (§2, desacuerdo 2; K-N6.c).
3. **A la integración.** ¿Qué motor de licencia permitida usa una estación Windows? (K-N6.c).
4. **A la integración.** ¿Qué nivel tiene la CI y qué vía da la base de las pruebas, Compose o Testcontainers? (K-N6.e).
5. **A la integración.** ¿Se confirma en N6 la licencia, la autoría y los avisos de terceros? (K-N6.d).

## 12. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N6 | Comisión: documento original |
| 1.1 | 2026-12-06 | aplicador N6 | Aplicación de la refutación (`06-Entorno-Contenedores-Git-CICD.refutacion.md`); detalle en `06-Entorno-Contenedores-Git-CICD.aplicacion.md` |

Hallazgos aplicados en 1.1:
- **H-N6.1** (P1): la promesa de la etiqueta se acota a «mismo SDK»; «misma imagen» exige digest. Cambian la tesis (§1.1), el desacuerdo 2 (§2), la pregunta 6 (§3.2) y el mapa (§3.1); el digest pasa a ser el tema opcional T-N6.3.4; la imagen publicada se eleva con K-N6.c.
- **H-N6.2** (P1): nuevos T-N6.1.4 (licencia, autoría y avisos de terceros) y T-N6.5.4 (guía de instalación); cambian §1.2, el objetivo de U-N6.1, el nivel y el objetivo de U-N6.5, EJ-N6.3, EJ-N6.11 y el mapa; K-N6.d en §7.
- **H-N6.3** (P1): la actividad esencial de U-N6.1 se recorta al escenario 01 de GHF; el pipeline del 00 y el 03 se condicionan a U-N6.6 y los demás quedan opcionales; cambia EJ-N6.1.
- **H-N6.4** (P1): EJ-N6.2 se rotula como control de secretos del repositorio documental del Plan; la fila 3 de §3.2 cambia de ancla (`CONT:L77`, `TUS/compose.yaml:L9-L10`); §9 los separa.
- **H-N6.5** (P2): U-N6.3 trata el sistema operativo de la estación como variación dentro de E4, no como C2.
- **H-N6.6** (P2, en parte): nueva §3.3 con la pregunta identificadora de cada tema; la pregunta 6 identifica un solo concepto. Las preguntas guía y la metodología siguen por unidad.
- **H-N6.7** (P2): EJ-N6.17 (E5-6, .NET 10) en T-N6.3.2; cada ejemplo existente declara su SDK (§5).
- **H-N6.8** (P2): la diferencia de nivel de la CI y de la vía de la base de las pruebas con N5 se eleva (§6; K-N6.e).
- **H-N6.9** (P2): GitHub Actions se marca como supuesto de la comisión (T-N6.6.2); `.editorconfig` pasa a opcional (U-N6.3).
- **H-N6.10** (P2): el objetivo de U-N6.5, EJ-N6.11 y el caso conducido llevan la cláusula E4 completa (`A:L205`).
- **H-N6.11** (P3): se retira U-N6.7; lo que excede al proyecto queda como lectura opcional en §1.4, y EJ-N6.16 pasa a T-N6.3.4.
- **H-N6.12** (P3): K-N6.a cita al autor de GitFlow y su condición, y ancla la decisión sólo en el Plan.

Sigue: integración (WF3) · presidencia
