<a id="g5-como-leer"></a>
## Cómo leer esta guía

Sin marca PPS: este apartado no enseña un tema; dice cómo está armada la guía. Se lee antes de U-N8.0.<!-- etapa 6: TR5 §2, «Apertura de la guía»; despacho de la 1163 §3 -->

**Qué es.** La guía 5 enseña a construir una funcionalidad del caso con un agente de código y con Spec Kit, siguiendo el desarrollo guiado por especificaciones (SDD, *spec-driven development*): primero se escribe qué tiene que hacer la funcionalidad, la spec, y de ella salen el plan, las tareas y el código, que al final se contrasta con lo escrito. Spec Kit es la herramienta abierta (MIT) que GitHub publicó el 2/9/2025 y mantiene con su personal y la comunidad; no es una norma de un organismo ni un consenso de la industria ([T-N8.1.1](#t-n8-1-1)). Cómo trabaja un equipo con SDD está en la guía 8, [«SDD en equipo»](#u-n14-1).

**Para quién.** El practicante de la PPS, de cualquiera de los tres perfiles (perfil A, B o C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->), que ya sabe la arquitectura de la guía 1, ya escribió a mano una skill y un agente con la guía 4 y va a construir una funcionalidad del caso con un agente de código. La guía 3 no hace falta: esta guía arranca de una funcionalidad en una frase («quiero que el sistema haga esto»), no de una historia.

**Qué deja.** Al terminar, el lector ubica cada pieza y cada paso, y dice quién orquesta, qué artefacto falta y qué decide la persona ([U-N8.0](#u-n8-0)); explica en qué difiere SDD del pedido suelto, de la cascada y de la documentación generada, nombra los pasos del ciclo y elige el nivel de spec ([U-N8.1](#u-n8-1)); escribe la constitución del proyecto vial, especifica E1 en `spec.md` desde una frase y corre clarify ([U-N8.2](#u-n8-2)); deriva `plan.md` y `tasks.md`, ordena por capa, revisa los artefactos antes de implementar e implementa con un agente ([U-N8.3](#u-n8-3)); pide las pruebas desde la spec, corre converge, arma la matriz criterio → prueba sin filas vacías, distingue un defecto de implementación de un cambio de intención y actualiza la spec cuando E2 cambia el comportamiento ([U-N8.4](#u-n8-4)). Los artefactos que quedan son los de EJ-N8.5 a EJ-N8.9, EJ-N8.17 y EJ-N8.18, sobre la funcionalidad E1.

**Qué hay que saber antes.** De la guía 1, [U-N1.2](#u-n1-2)<!-- etapa 6 -->, de [U-N1.4](#u-n1-4)<!-- etapa 6 --> a [U-N1.6](#u-n1-6)<!-- etapa 6 --> y [U-N3.2](#u-n3-2)<!-- etapa 6 -->; de la guía 2, [U-N5.2](#u-n5-2)<!-- etapa 6 --> y [U-N5.3](#u-n5-3)<!-- etapa 6 -->, y [U-N5.5](#u-n5-5)<!-- etapa 6 --> para la prueba de punta a punta; de la guía 4, de [U-N11.1](#u-n11-1)<!-- etapa 6 --> a [U-N11.3](#u-n11-3)<!-- etapa 6 -->; del complemento de Entorno, [U-N6.1](#u-n6-1)<!-- etapa 6 -->. Cada capítulo dice los suyos.

**Cómo se lee.** La guía tiene dos partes. La parte 1, el diseño, va de U-N8.0 a U-N8.3 y cubre los pasos SK-0 a SK-8; la parte 2, las pruebas, es U-N8.4 y empieza en SK-9, converge. Las secciones van en orden de lectura, no por número, y la apertura de cada capítulo lo avisa. En esta guía, B y C son las líneas del método: la línea B es el desarrollo tradicional de la guía 3 y la línea C es SDD, esta guía ([Marco de referencia, §7](#mr-lineas)<!-- etapa 6 -->); los practicantes se nombran «perfil A, B o C».

**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; esta guía la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para esta guía, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan. Entre paréntesis, «ruta C» dice cuánto lo usa la ruta de la PPS (RL-4) cuando toma la línea C ([Marco de referencia, §8](#mr-lectura)<!-- etapa 6 -->).

**La lámina y las plantillas.** La lámina de la guía, «C · SDD (Spec Kit)», dibuja el ciclo de SK-0 a SK-9 y corta las dos partes en el mismo lugar que la guía. La lámina complementaria, «Variante: SDD ágil», dibuja otra variante, que la guía no enseña. Las tres plantillas (spec, plan y tareas) son las de Spec Kit `v1.4.9`, comentadas en español, con el aviso de su licencia MIT al pie.

**Parte 1 · El diseño**

<a id="u-n8-0"></a>
## U-N8.0 El mapa de la estructura: de una funcionalidad al código

Marca PPS: sin fuente en el Plan<!-- etapa 6: ART:L497; TR5 §3 -->

**Qué es.** Vas a construir una funcionalidad del caso con un agente de código y con Spec Kit, la herramienta abierta de GitHub para el desarrollo guiado por especificaciones (SDD, *spec-driven development*). Antes del primer comando, este capítulo te da el mapa: qué se escribe antes del código, qué piezas hay entre lo que pedís y el código, quién decide el paso siguiente, qué hace la persona y qué hace el agente en cada paso, y cómo saber en qué paso estás. Qué es SDD y por qué existe se trata en [U-N8.1](#u-n8-1); cada paso del ciclo se enseña en su capítulo, de [U-N8.2](#u-n8-2) a [U-N8.4](#u-n8-4).

**Para quién.** El practicante de cualquiera de los tres perfiles (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->) que ya leyó la guía 4 y va a construir una funcionalidad con su agente. El escenario es E1, el alta de un tramo de la red vial con su superficie ([Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->), y el contexto es C1, el método: la misma arquitectura construida con el desarrollo tradicional (línea B, guía 3) o con SDD (línea C, esta guía) ([§3](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Frente a una funcionalidad, ubicás cada pieza y cada paso: decís quién orquesta, qué artefacto falta y qué decide la persona. Se comprueba con el ejercicio de EJ-N8.18: ubicar cinco artefactos de E1 en el mapa (en qué capa están, qué paso los dejó, qué paso sigue y qué decide la persona), y con las preguntas de identificación de las cinco secciones. Este capítulo todavía no ejercita puntos de la definición de terminado.<!-- etapa 6: RN8 §2, «U-N8.0 se evalúa ubicando cinco artefactos de E1 sobre EJ-N8.18»; TR5 §1 -->

**Qué hay que saber antes.**
- [U-N11.2](#u-n11-2)<!-- etapa 6 --> (guía 4, «Agente, subagente y orquestación») y [U-N11.3](#u-n11-3)<!-- etapa 6 --> («Skills y memoria»), con su prerrequisito [U-N11.1](#u-n11-1)<!-- etapa 6 --> («Modelo, contexto y herramienta»). Allí escribiste a mano una skill y un agente; acá Spec Kit trae esas piezas hechas, una por paso.
- Para el paso 0 ([T-N8.0.5](#t-n8-0-5)): Python 3.11 o más, `uv`, tu agente de código instalado y un repositorio git con el esqueleto EJ-N1.11 (AC, guía 1; [T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->). Git y las ramas se aprenden en [U-N6.1](#u-n6-1)<!-- etapa 6 --> (complemento de Entorno).
- La guía 3 no hace falta: esta guía arranca de una funcionalidad en una frase, no de una historia que baja de un plan de equipo.

**Temas.** Van en orden de lectura, no por número: primero lo que se escribe antes del código; después las piezas, que se leen antes que el ciclo; luego quién hace qué en cada paso, y cierra cómo ubicarse. La cabecera de cada sección dice qué paso del ciclo enseña: SK-0 a SK-9 son los pasos 0 a 9 de Spec Kit, como los numera la lámina de la guía. [T-N8.0.1 De una funcionalidad a la spec](#t-n8-0-1) · [T-N8.0.5 Las capas de la estructura](#t-n8-0-5) · [T-N8.0.6 Quién orquesta: las variantes](#t-n8-0-6) · [T-N8.0.4 Quién hace qué en cada paso](#t-n8-0-4) · [T-N8.0.3 Ubicarse: qué paso aplico](#t-n8-0-3)

<a id="t-n8-0-1"></a>
### T-N8.0.1 De una funcionalidad a la spec

Marca PPS: sin fuente en el Plan (ruta C: esencial) · Escenarios: E1 · Ejemplos: ninguno

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué se escribe antes del código cuando una funcionalidad se construye con SDD, en qué orden, y quién lo escribe.

**Qué se necesita.** Saber qué es un agente de código ([T-N11.2.1](#t-n11-2-1)<!-- etapa 6 -->). Nada más: esta sección no corre ningún comando.

Con un agente de código, una frase alcanza para recibir cientos de líneas de código. Lo que no queda es lo que esas líneas tenían que hacer: estaba en tu cabeza y en la frase, y la frase no alcanza para decir si el código cumple. En SDD la frase no va al código: va primero a un documento que dice qué tiene que hacer la funcionalidad y por qué, la especificación. De la especificación sale un plan, del plan las tareas, de las tareas el código, y el código se contrasta con la especificación. Esta sección muestra ese recorrido en grande; cada paso se enseña en su capítulo. La frase que se usa en toda la guía es la de E1, el alta de un tramo.

#### 2. Definición

Cuatro términos de apoyo. Una **funcionalidad** (*feature*, en Spec Kit) es lo que se pide en una frase, «quiero que el sistema haga esto», y recibe su propia carpeta de trabajo. Un **artefacto** es un archivo que deja un paso del trabajo y que usa el paso siguiente: una especificación, un plan, una lista de tareas, el código. Un **agente de código** es un programa que, guiado por un modelo de lenguaje, lee el repositorio, escribe archivos y corre órdenes (Claude Code, GitHub Copilot y otros; [T-N11.2.1](#t-n11-2-1)<!-- etapa 6 -->). La **spec** es la forma corta de especificación, y así la llama esta guía.

**Tengo una funcionalidad en una frase: ¿qué escribo antes del código, y con quién?**

**Respuesta: la especificación de la funcionalidad, la spec (`spec.md`), que el agente redacta desde tu frase y que vos revisás antes de seguir.**

Resuelve que lo que la funcionalidad tiene que hacer quede escrito antes de construirla, y que haya algo contra qué contrastar el código. Spec Kit lo resume en una línea: «Define what to build and why, then turn the specification into a plan, tasks, and working code» (definí qué construir y por qué, y después convertí la especificación en un plan, en tareas y en código que funciona; `README.md`, líneas 102 y 103). La spec dice el qué y el porqué, no el cómo: el paso que la escribe pide «Focus on the **what** and **why** — the user-facing behavior and goals — not the tech stack, which belongs in `/speckit.plan`» (el comportamiento que ve quien usa el sistema y sus objetivos, no las tecnologías, que van en el plan; `docs/reference/agentic-sdd.md`, línea 53). La respuesta tiene una segunda mitad, «con quién»: la persona trae la frase, el agente redacta, y la persona revisa cada resultado antes de seguir, «one at a time, reviewing each result before continuing» (`README.md`, línea 107). Qué revisa la persona en cada paso es [T-N8.0.4](#t-n8-0-4).

En un proyecto que ya tiene código, como el esqueleto de la guía 1 sobre el que corre esta guía, la spec es la del cambio, no la de todo el sistema: «The new `spec.md` defines the change you intend to make, not a retroactive specification of every existing behavior» (`docs/how-to/existing-projects.md`, líneas 75 a 77).

**Qué no es:** elegir qué funcionalidad construir ni priorizar entre funcionalidades. SDD parte de una idea que alguien ya trae: «The workflow begins with an idea—often vague and incomplete» (el trabajo empieza con una idea, muchas veces vaga e incompleta; `spec-driven.md`, línea 21). Qué funcionalidad conviene construir, y en qué orden, se decide antes y con otras herramientas; en la línea tradicional, con las de la guía 3. Dentro de la funcionalidad, en cambio, la spec y el paso de aclarar sí precisan requisitos: «The AI asks clarifying questions, identifies edge cases, and helps define precise acceptance criteria» (el agente hace preguntas, encuentra casos borde y ayuda a definir criterios de aceptación precisos; la misma línea). Tampoco es escribir la spec después del código para documentarlo: se escribe antes, y el código se construye desde ella.

El recorrido entero, con el nombre de cada artefacto:

```mermaid
flowchart LR
  F["La frase<br/>«quiero que el sistema haga esto»"] --> S["spec.md<br/>qué y por qué"]
  S --> P["plan.md<br/>con qué y cómo"]
  P --> T["tasks.md<br/>en qué orden"]
  T --> C["El código"]
  C -.->|se contrasta con| S
  K["constitution.md<br/>una vez por proyecto"] -.-> S
  K -.-> P
```

La constitución, abajo, son los principios que valen para todas las funcionalidades del proyecto: se escribe una sola vez y la usan los pasos de cada funcionalidad ([T-N8.2.1](#t-n8-2-1)). El artefacto que deja esta sección es la frase de la funcionalidad, y es lo que usa la pregunta siguiente: ¿qué piezas hay entre esa frase y el código, y dónde vive cada una? ([T-N8.0.5](#t-n8-0-5)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La frase de E1 es la entrada de toda la guía: «Como persona de carga, quiero registrar un tramo con su código, su superficie y sus progresivas, para que quede en la red y se pueda consultar» (historia HC-2 del [caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->) | C1: con C, la frase va a la spec; C4 (la superficie) entra en la spec de E1, no en esta sección |
| E2 | No aplica en este capítulo: el bacheo entra como un cambio que pasa por la spec, en [U-N8.3](#u-n8-3) y [U-N8.4](#u-n8-4) | — |
| E3 a E7 | No aplica: la guía 5 conduce E1 y E2. E7, del problema a las tareas del equipo, es anterior a la frase: es el descenso que enseña la guía 3 | — |

En C1, con la línea tradicional (B), lo que se escribe antes del código es la historia «dado, cuando, entonces» y sus tareas por capa (guía 3). Las dos líneas se leen lado a lado en la tabla de [T-N8.1.1](#t-n8-1-1).

#### 4. Ejemplos concretos

Esta sección no tiene ejemplo propio: es la vista de conjunto, y cada artefacto del recorrido tiene su ejemplo en el tema que lo enseña. La spec de E1 escrita desde la frase es EJ-N8.6, en [T-N8.2.2](#t-n8-2-2); la constitución, EJ-N8.5, en [T-N8.2.1](#t-n8-2-1); el plan y las tareas, EJ-N8.8, en [U-N8.3](#u-n8-3). La frase de E1 no es un ejemplo construido: es un dato del caso de estudio, y sus datos son ILUSTRATIVOS (inventados para las guías).

#### 5. Preguntas guía

- Escribí la frase de otra funcionalidad del caso: consultar los tramos de una ruta.
  *Pista:* la forma de HC-2 en el caso de estudio y la plantilla de la parte 7.
- Te pasan esta frase: «Hacé un endpoint POST /tramos que guarde en la tabla `tramos` de PostgreSQL». ¿Qué parte no va en la frase, y en qué artefacto va?
  *Pista:* la cita de `agentic-sdd.md` en la parte 2 y la caja `plan.md` del diagrama.
- ¿Qué pasa si el agente sigue al paso siguiente y nadie leyó la spec que escribió?
  *Pista:* la segunda mitad de la respuesta, en la parte 2, y [T-N8.0.4](#t-n8-0-4).
- ¿Cuándo no aplica? Cuando el cambio es chico: un error de tipeo, un texto de la pantalla, una corrección acotada. Spec Kit no pide el ciclo para todo cambio; cuándo conviene y cuándo no se discute en [T-N8.0.3](#t-n8-0-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Hacé el alta de tramos con un endpoint POST y Entity Framework» | «Como persona de carga, quiero registrar un tramo con su código, su superficie y sus progresivas, para que quede en la red y se pueda consultar» |
| La frase va directo al agente para que escriba el código | La frase va al paso que escribe la spec, y la spec se revisa antes del plan |
| La spec se escribe al final, mirando el código | La spec se escribe antes, y el código se contrasta con ella |
| Una spec que describe todo el sistema existente | Una spec que describe el cambio que se quiere hacer |

**Antipatrones.** Poner el cómo en la frase (tablas, endpoints, bibliotecas): eso decide el plan. Seguir de un paso a otro sin leer lo que dejó el agente. Tratar la spec como un trámite que se completa para poder programar.

**Puntos clave.**
- Antes del código se escribe la spec: qué hace la funcionalidad y por qué.
- La spec la redacta el agente desde tu frase; la revisás vos antes de seguir.
- De la spec salen el plan, las tareas y el código, y el código se contrasta con ella.
- La frase no dice cómo: eso es del plan.

#### 7. Anexo

Plantilla comentada de la frase de una funcionalidad, la que se le pasa al paso que escribe la spec ([T-N8.2.2](#t-n8-2-2)):

```text
Como <quién usa el sistema>, quiero <lo que el sistema tiene que hacer>, para <por qué le sirve>.
<Opcional: lo que la spec tiene que pedir, por ejemplo las pruebas de cada criterio.>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Como … | ¿Quién usa la funcionalidad? Un actor del caso, no un componente |
| quiero … | ¿Qué tiene que poder hacer, dicho sin tecnologías? |
| para … | ¿Para qué le sirve? Es el porqué que la spec conserva |
| Lo que la spec tiene que pedir | ¿Hay algo que la spec tiene que exigir sí o sí? Las pruebas, por ejemplo, salen de la spec sólo si se piden ([T-N8.2.2](#t-n8-2-2)) |

**Lista de verificación.**
- [ ] La frase nombra a quién la usa, qué hace y para qué.
- [ ] No nombra tablas, endpoints, bibliotecas ni capas.
- [ ] Describe un cambio, no todo el sistema.
- [ ] Hay una persona que va a revisar la spec antes del plan.

**Fuentes.** Spec Kit, etiqueta `v1.4.9` (commit `37ab63b`, 8/12/2026), https://github.com/github/spec-kit/tree/v1.4.9, consultado el 9/12/2026: `README.md` (líneas 102 a 121), `docs/reference/agentic-sdd.md` (línea 53), `docs/how-to/existing-projects.md` (líneas 75 a 77) y `spec-driven.md` (línea 21). Licencia MIT, «Copyright GitHub, Inc.». El caso de estudio de las guías, historia HC-2 (`01-Marco-De-Referencia/Caso-De-Estudio.md`).

<a id="t-n8-0-5"></a>
### T-N8.0.5 Las capas de la estructura

Paso: SK-0 · Marca PPS: sin fuente en el Plan (ruta C: esencial) · Escenarios: E1 · Ejemplos: EJ-N8.5 (AC, el paso 0; la constitución, en [T-N8.2.1](#t-n8-2-1)) · EJ-N8.18 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué seis piezas hay entre lo que pedís y el código, dónde vive cada una en el repositorio y qué hace el paso 0, `specify init`, para dejarlas listas.

**Qué se necesita.** Python 3.11 o más, `uv`, git, tu agente de código instalado y un repositorio git con el esqueleto EJ-N1.11. De la guía 4, qué son un agente, una skill y la memoria ([U-N11.2](#u-n11-2)<!-- etapa 6 --> y [U-N11.3](#u-n11-3)<!-- etapa 6 -->).

Entre «quiero que el sistema haga esto» y el código no hay sólo un agente: hay alguien que decide el orden de los pasos, una persona que trae la funcionalidad y revisa, el agente que escribe, las instrucciones que el agente sigue en cada paso, los principios del proyecto y los archivos que quedan en el repositorio. Son seis capas, y están todas a la vez: no son pasos. En la guía 4 construiste algunas a mano; con Spec Kit vienen hechas, y las deja en el repositorio un solo comando, que se corre una vez por proyecto. Esta sección presenta las seis y ese comando, con la corrida de EJ-N8.5.

#### 2. Definición

Cuatro términos de apoyo. Una **skill** es un paquete de instrucciones que el agente carga cuando se la pide por su nombre ([T-N11.3.1](#t-n11-3-1)<!-- etapa 6 -->). **Orquestar** es decidir qué paso va, en qué orden y cuándo se pasa al siguiente ([T-N11.2.3](#t-n11-2-3)<!-- etapa 6 -->). Una **integración** es la adaptación de Spec Kit a un agente de código, y su **clave** es el nombre con que se la elige: `claude` para Claude Code, `copilot` para GitHub Copilot; no es una contraseña. **`uv`** es un instalador de herramientas de Python; con él se instala `specify`, el programa de Spec Kit.

**¿Qué piezas hay entre lo que pido y el código, y dónde vive cada una?**

**Respuesta: las seis capas de la estructura: quién orquesta, la persona, el agente, los prompts estructurados y las skills, la memoria y los artefactos en el repositorio.**

Resuelve saber, frente a cualquier archivo o cualquier decisión, a qué pieza pertenece. Las seis capas son el modelo de esta guía y de su lámina (criterio de esta guía), no rótulos de Spec Kit; la columna «En Spec Kit 1.4.9» dice qué pone la herramienta en cada una. La capa de arriba decide el orden de las demás:

| Capa | En Spec Kit 1.4.9 | Dónde vive | La construye a mano la guía 4 |
| --- | --- | --- | --- |
| **Quién orquesta** | La persona: corre los pasos en el chat del agente, de a uno, «reviewing each result before continuing» (`README.md`, línea 107). Las otras variantes, en [T-N8.0.6](#t-n8-0-6) | En la persona; o en `.specify/workflows/speckit/workflow.yml`, si se usa el flujo automático | [T-N11.2.3](#t-n11-2-3)<!-- etapa 6 -->, orquestación |
| La persona | Trae la funcionalidad, responde las preguntas y revisa cada artefacto antes de seguir | — | — |
| El agente | Uno solo, el que elegiste al preparar el repositorio | Tu editor o tu terminal | [T-N11.2.1](#t-n11-2-1)<!-- etapa 6 -->, agente |
| Prompts estructurados y skills | Cada paso del ciclo es un prompt empaquetado como comando o skill del agente | Con Claude Code, `.claude/skills/speckit-<comando>/SKILL.md` (`docs/integrations/claude.md`, línea 22); con otro agente, su carpeta | [T-N11.3.1](#t-n11-3-1)<!-- etapa 6 -->, skill; [T-N11.3.4](#t-n11-3-4)<!-- etapa 6 -->, prompt estructurado |
| Memoria | La constitución: los principios del proyecto, una por proyecto | `.specify/memory/constitution.md` | [T-N11.3.2](#t-n11-3-2)<!-- etapa 6 -->, memoria |
| Artefactos en el repositorio | Una carpeta por funcionalidad, con la spec, el plan y las tareas; y el código | `specs/NNN-nombre/`; para E1, `specs/001-alta-tramo/` | — |

La memoria no es un adorno: los nueve comandos del ciclo nombran la constitución, y el que planifica la lee antes de diseñar: «Read FEATURE_SPEC and `/memory/constitution.md`» (`templates/commands/plan.md`, línea 64).

**Qué no es:** construir las piezas. Cómo se escribe una skill o un agente es de la guía 4; acá vienen hechos, y lo que se aprende es dónde está cada uno. Tampoco son pasos: las seis capas están presentes en cada paso del ciclo ([T-N8.0.4](#t-n8-0-4)).

```mermaid
flowchart TB
  subgraph E["La estructura: seis capas, todas a la vez"]
    direction TB
    O["Quién orquesta<br/>(con Spec Kit, la persona)"]
    PE["La persona"]
    AG["El agente de código"]
    SK["Prompts estructurados y skills<br/>.claude/skills/speckit-…"]
    ME["Memoria<br/>.specify/memory/constitution.md"]
    AR["Artefactos en el repo<br/>specs/NNN-nombre/ y el código"]
    O ~~~ PE ~~~ AG ~~~ SK ~~~ ME ~~~ AR
  end
```

**¿Qué comando deja un repositorio listo para que el agente reciba cada paso del ciclo como un comando?**

**Respuesta: `specify init`, el paso 0: copia a `.specify/` las plantillas, los guiones y una constitución con marcadores para completar, y le instala al agente un comando o skill por paso.**

Resuelve que el agente sepa hacer cada paso del ciclo sin que se lo expliques: después de `specify init`, `/speckit.specify` ya es una instrucción que tu agente conoce. Se corre una vez por repositorio, desde su raíz. En un proyecto que ya tiene código lleva `--here` (en la carpeta actual) y `--force` (aunque no esté vacía): «`--force` allows initialization in a non-empty directory and may replace files at conflicting managed paths, so use it only after creating a reviewable baseline» (puede reemplazar archivos en las rutas que administra; usalo sólo después de confirmar el estado del repositorio; `docs/how-to/existing-projects.md`, líneas 19 y 20). En la corrida de EJ-N8.5 dejó 21 archivos en `.specify/` y 9 skills, una por paso; la constitución quedó copiada de la plantilla, con marcadores para completar en el paso 1, y no se creó ninguna rama (parte 4).

**Qué no es:** instalar Spec Kit. La instalación pone el programa `specify` en tu computadora, una vez; `specify init` prepara cada repositorio. Y la orden corta de instalación, `uv tool install specify-cli`, no fija la versión: trae la última. La que la fija es la de `docs/installation.md`, línea 31, con la etiqueta de la versión (parte 4).

El artefacto que deja esta sección es la tabla de capas, y de ella sale la pregunta siguiente, sobre la capa de arriba: ¿quién decide el paso siguiente? ([T-N8.0.6](#t-n8-0-6)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El paso 0 prepara el repositorio con el esqueleto de la guía 1, donde se construye el alta del tramo | C1: sólo con C |
| E2 | No aplica en este capítulo: el bacheo usa el mismo repositorio, y el paso 0 no se repite para una funcionalidad nueva | — |
| E3 a E7 | No aplica: la guía 5 conduce E1 y E2, y el paso 0 se corre una vez por proyecto | — |

En C1, la línea tradicional (B) no tiene paso 0 ni capa de prompts: no aplica. La tabla de [T-N8.1.1](#t-n8-1-1) pone las dos lado a lado.

#### 4. Ejemplos concretos

**EJ-N8.5 (AC).** Demuestra el paso 0: Spec Kit, instalado con la versión fijada, prepara un repositorio que ya tiene código y deja en él las capas de prompts y de memoria. La parte del paso 1, la constitución del caso, se ve en [T-N8.2.1](#t-n8-2-1). Precondiciones: Python 3.11 o más, `uv`, git, Claude Code y un repositorio git con el esqueleto EJ-N1.11, con sus cambios confirmados. Resultado esperado: `specify version` informa la 1.4.9; `.specify/` y `.claude/skills/` aparecen en el repositorio; la rama no cambia. Dónde: `Ejemplos/05-SDD/EJ-N8.5-Constitucion/`, con su `README.md` y su `SALIDA.md` (§1). Entorno de la corrida, el mismo para todos los ejemplos de la guía: Python 3.13.18 (imagen `python:3.13.18-slim`), git 2.47.3, `uv` 0.13.13, Spec Kit 1.4.9 (commit `37ab63b`) y Claude Code 2.1.310 con el modelo `claude-opus-5-5`, sin interfaz interactiva; 9/12/2026.

Las órdenes, como las corrés vos, desde la raíz del repositorio:

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v1.4.9
specify version
specify init --here --force --integration claude --script sh
find .specify -type f | sort
find .claude -type f | sort
git status --short
git branch
```

`--integration claude` elige Claude Code; con otro agente va su clave. `--script sh` elige los guiones de bash en lugar de los de PowerShell. En la corrida, Spec Kit estaba en un contenedor sin Claude Code, y por eso `specify init` llevó además `--ignore-agent-tools`, que saltea el control de que el agente esté instalado; si tenés el agente, no lo necesitás.

El tramo de la salida que usa esta sección (la salida completa, en `SALIDA.md`):

```text
│     CLI Version    1.4.9                                                     │
...
├── ● Install integration (Claude Code)
├── ● Install shared infrastructure (scripts (sh) + templates)
├── ● Constitution setup (copied from template)
├── ● Install bundled workflow (speckit installed)
└── ● Finalize (project ready)
...
### $ find .specify -type f | sort
.specify/.gitignore
.specify/init-options.json
.specify/integration.json
.specify/integrations/claude.manifest.json
.specify/integrations/speckit.manifest.json
.specify/memory/.constitution-template.json
.specify/memory/constitution.md
.specify/scripts/bash/check-prerequisites.sh
.specify/scripts/bash/common.sh
.specify/scripts/bash/create-new-feature.sh
.specify/scripts/bash/markdown_sections.py
.specify/scripts/bash/resolve-template.sh
.specify/scripts/bash/setup-plan.sh
.specify/scripts/bash/setup-tasks.sh
.specify/templates/checklist-template.md
.specify/templates/constitution-template.md
.specify/templates/plan-template.md
.specify/templates/spec-template.md
.specify/templates/tasks-template.md
.specify/workflows/speckit/workflow.yml
.specify/workflows/workflow-registry.json
### $ find .claude -type f | sort
.claude/skills/speckit-analyze/SKILL.md
.claude/skills/speckit-checklist/SKILL.md
.claude/skills/speckit-clarify/SKILL.md
.claude/skills/speckit-constitution/SKILL.md
.claude/skills/speckit-converge/SKILL.md
.claude/skills/speckit-implement/SKILL.md
.claude/skills/speckit-plan/SKILL.md
.claude/skills/speckit-specify/SKILL.md
.claude/skills/speckit-tasks/SKILL.md
### $ git status --short
?? .claude/
?? .specify/
### $ git branch
* main
```

Cómo se lee, capa por capa: las nueve skills son la capa de prompts, una por paso del ciclo, que el agente expone como comandos (`/speckit.specify`; la forma exacta en cada agente, en [T-N8.0.4](#t-n8-0-4)); `constitution.md` es la memoria, todavía con marcadores; `workflow.yml` es el flujo automático de [T-N8.0.6](#t-n8-0-6); `specs/` todavía no existe, porque ninguna funcionalidad pasó por el ciclo. Que no haya rama nueva tiene una explicación en la skill de especificar: «Branch creation is handled by the `before_specify` hook (git extension)» (la rama la crea la extensión `git`, que esta corrida no instaló; `.claude/skills/speckit-specify/SKILL.md`, línea 282). El paso 0 no llama al modelo: copia e instala archivos.

**EJ-N8.18 (AC).** Demuestra el mapa del capítulo en un solo documento, para tenerlo a mano frente a una funcionalidad: la tabla de capas, la de variantes, el ciclo con lo que hace la persona y lo que hace el agente, la tabla para ubicarse y un ejercicio con cinco artefactos de E1, con sus respuestas. No compila ni corre: su `SALIDA.md` es la comprobación de lo que cita. Precondiciones: ninguna para leerlo; para repetir la comprobación, git, `curl` y los clones de Spec Kit `v1.4.9` y BMAD `v7.2.1`. Resultado esperado: las 46 citas, rutas y órdenes que el documento da están, literales, en el archivo y la línea que nombra (46 de 46 el 9/12/2026). Dónde: `02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md` y, al lado, `Mapa-De-La-Estructura-SDD.SALIDA.md`, con el guion de la comprobación. Lo usan también [T-N8.0.6](#t-n8-0-6) y [T-N8.0.3](#t-n8-0-3).

#### 5. Preguntas guía

- Corriste `specify init --here --force` sobre tu repositorio: ¿cómo sabés qué agregó y si pisó algo tuyo?
  *Pista:* la cita de `existing-projects.md` en la parte 2 y las dos últimas órdenes de EJ-N8.5.
- ¿Dónde está la constitución de tu proyecto, y qué paso la lee antes de diseñar?
  *Pista:* la fila «Memoria» de la tabla y el párrafo que la sigue.
- Un compañero dice «instalé Spec Kit con `uv tool install specify-cli`». ¿Qué versión tiene, y cómo lo averiguás?
  *Pista:* el «qué no es» del segundo bloque de la parte 2 y la segunda orden de EJ-N8.5.
- Cambiás Claude Code por otro agente: ¿qué capa cambia, y cuál queda igual?
  *Pista:* las filas «El agente» y «Prompts estructurados y skills»; la clave de integración, en los términos de apoyo.
- ¿Cuándo no aplica? En un repositorio que ya tiene `.specify/`, el paso 0 no se vuelve a correr: para sumar otro agente, Spec Kit da otra orden, `specify integration install <clave>` (`docs/integrations/claude.md`, línea 17). Y sin agente de código no hay capa de prompts que instalar.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `uv tool install specify-cli`, sin versión | `uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v1.4.9`, y `specify version` para confirmarla |
| `specify init --force` sobre cambios sin confirmar | Primero un commit; después `specify init` y la revisión de lo que agregó: «Review the resulting diff before continuing» (`docs/how-to/existing-projects.md`, línea 24) |
| «Spec Kit es mi agente» | Spec Kit instala comandos y plantillas; el agente es otro programa, el que elegiste con la clave |
| `.claude/` confirmado sin mirarlo | Revisado antes del commit: el propio `specify init` avisa «Some agents may store credentials, auth tokens, or other identifying and private artifacts in the agent folder within your project» |

**Antipatrones.** Volver a instalar sin versión «para actualizar»: si `specify` ya está instalado, esas órdenes «keep the installed version, even when a newer release exists» (conservan la versión instalada aunque haya una nueva; `docs/installation.md`, línea 55). Tomar las capas como una secuencia. Buscar la constitución en el archivo de memoria del agente: la de Spec Kit está en `.specify/memory/`.

**Puntos clave.**
- Seis capas, todas a la vez: quién orquesta, la persona, el agente, prompts y skills, memoria y artefactos.
- Con Spec Kit, la persona orquesta y el agente es uno solo.
- `specify init` es el paso 0: una vez por repositorio, deja `.specify/` y una skill por paso.
- La versión se fija al instalar, con la etiqueta, y se confirma con `specify version`.

#### 7. Anexo

La tabla de capas de la parte 2 es el artefacto de esta sección; EJ-N8.18 la trae resumida (§1). Comentada, columna por columna:

| Columna | Pregunta que la completa |
| --- | --- |
| Capa | ¿Qué pieza es? Una de las seis, siempre las mismas |
| En Spec Kit 1.4.9 | ¿Qué hace esa pieza con esta herramienta y esta versión? |
| Dónde vive | ¿En qué archivo o en qué persona la encuentro? |
| La construye a mano la guía 4 | ¿Dónde aprendo a hacerla yo, sin la herramienta? |

**Lista de verificación** después del paso 0.
- [ ] `specify version` informa la versión que fijaste.
- [ ] `.specify/` tiene `memory/constitution.md`, las plantillas y los guiones.
- [ ] El agente tiene un comando o skill por paso del ciclo.
- [ ] Revisaste lo que agregó `specify init` antes de confirmarlo, también la carpeta del agente.
- [ ] La constitución todavía tiene marcadores: la completa el paso 1 ([T-N8.2.1](#t-n8-2-1)).

**Fuentes.** Spec Kit `v1.4.9` (la de [T-N8.0.1](#t-n8-0-1)): `docs/installation.md` (líneas 9 a 11, 31 y 55), `docs/how-to/existing-projects.md` (líneas 16 a 24), `docs/integrations/claude.md` (líneas 17 y 22), `templates/commands/plan.md` (línea 64); la skill que instala, `.claude/skills/speckit-specify/SKILL.md` (línea 282), en la carpeta de EJ-N8.5. EJ-N8.5: `Ejemplos/05-SDD/EJ-N8.5-Constitucion/SALIDA.md`. EJ-N8.18: `02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md`.

<a id="t-n8-0-6"></a>
### T-N8.0.6 Quién orquesta: las variantes

Marca PPS: sin fuente en el Plan (ruta C: opcional) · Escenarios: E1 · Ejemplos: EJ-N8.18 (ver [T-N8.0.5](#t-n8-0-5))

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer, en una herramienta de SDD, quién decide el paso siguiente, y a comparar cuatro variantes con esa sola pregunta.

**Qué se necesita.** La tabla de capas de [T-N8.0.5](#t-n8-0-5) y qué es orquestar ([T-N11.2.3](#t-n11-2-3)<!-- etapa 6 -->).

De las seis capas, la de arriba es la que más cambia de una herramienta a otra. Con Spec Kit, como lo usa esta guía, la persona corre cada paso y decide cuándo pasar al siguiente. El mismo Spec Kit trae un flujo automático que encadena los pasos y se detiene a pedir aprobación. Otras herramientas de SDD ponen esa decisión en el producto o en un agente que aconseja. La guía no enseña a elegir herramienta: enseña a reconocer, en cualquiera, quién orquesta, porque eso dice qué le toca a la persona.

#### 2. Definición

**¿Quién decide el paso siguiente: yo, la herramienta o un agente?**

**Respuesta: quien orquesta, la capa de arriba de la estructura; con Spec Kit, como lo usa esta guía, sos vos.**

Resuelve saber qué parte del trabajo es tuya. Si orquestás vos, nada avanza sin que corras el paso siguiente; si orquesta la herramienta, avanza sola hasta donde ella se detiene, y lo tuyo es lo que pasa en esas paradas. Las cuatro variantes, con una sola pregunta:

| Variante | Quién decide el paso siguiente | Cómo | Fuente |
| --- | --- | --- | --- |
| Spec Kit | La persona, paso a paso | Corre cada paso en el chat del agente, de a uno, y revisa el resultado antes de seguir | `README.md`, línea 107 |
| Spec Kit, con su flujo automático | El programa `specify` | `specify workflow run speckit`: «Full SDD delivery cycle with specification and plan review gates». Corre specify, plan, tasks e implement, y se detiene dos veces a pedir un veredicto, después de la spec y después del plan; converge no está entre sus pasos | `docs/workflows/overview.md`, líneas 27 a 29 y 77; `workflows/speckit/workflow.yml` |
| Kiro | El producto | «All specs follow a three-phase workflow»: requisitos, diseño y tareas. Las tareas las corre Kiro: «Run tasks individually or all at once». En cada fase la persona puede revisar los documentos con el botón «Review» | Kiro, «Specs» |
| BMAD Method 7.2.1 | La persona, con un agente guía | El agente `bmad` aconseja el paso siguiente («ask "What's next?"») y la persona llama a cada especialista: analista, PM, PO, UX, arquitecto y desarrollador | `docs/start/how-bmad-works.md`, línea 45; `docs/agents/` |

Las paradas del flujo automático son compuertas: en el archivo del flujo, la primera dice «Review the generated spec before planning» (revisá la spec antes de planificar), con dos opciones, aprobar o rechazar, y si se rechaza el flujo se corta (`workflow.yml`, líneas 50 a 55). «On an interactive terminal a gate asks for a verdict; otherwise it pauses» (en una terminal interactiva la compuerta pide el veredicto; si no, se pausa; `docs/workflows/overview.md`, líneas 28 y 29). Aun cuando orquesta la herramienta, la aprobación de la spec y la del plan siguen siendo de la persona.

Kiro también tiene un modo sin paradas, «Quick Spec»: «Generate requirements, design, and tasks in one pass without approval gates» (genera requisitos, diseño y tareas de una vez, sin compuertas de aprobación). BMAD no ordena sus actividades en una fila: «The activities are not a sequence» (`docs/start/how-bmad-works.md`, línea 39); BMAD se enseña en la guía 4, [T-N11.5.1](#t-n11-5-1)<!-- etapa 6 -->.

Un SDD ágil, con su orquestador y sus reglas, es otra variante más: lo dibuja la lámina complementaria de esta guía, «Variante: SDD ágil», y la guía no lo enseña. Se llama así porque los agentes que intervienen trabajan con métodos ágiles (Scrum, backlog y sprints), aunque el flujo arma la especificación entera antes de codificar; no quiere decir que Spec Kit no sea ágil.

**Qué no es:** elegir herramienta. La tabla no dice cuál es mejor: dice quién decide en cada una. Tampoco es un equipo de agentes que decide solo: en los modos de la tabla hay un lugar donde la persona revisa, aunque no siempre aprueba (en Kiro puede revisar cada fase con el botón «Review»), y hay modos sin compuertas, como Quick Spec. Y no es la orquestación que construiste en la guía 4: allí la escribiste vos en código; acá la trae la herramienta, o la hacés vos a mano, paso a paso.

El artefacto que deja esta sección es la tabla de variantes. Con quién orquesta ya ubicado, la pregunta siguiente baja a cada paso: ¿qué decisión no puede delegar la persona? ([T-N8.0.4](#t-n8-0-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La cadena de ejemplos de E1 corre con Spec Kit y la persona orquesta: cada paso se corrió a mano y se revisó antes del siguiente | C1: sólo con C |
| E2 | No aplica en este capítulo: el bacheo se conduce igual, en [U-N8.3](#u-n8-3) y [U-N8.4](#u-n8-4) | — |
| E3 a E7 | No aplica: la guía 5 conduce E1 y E2 | — |

En C1, la línea tradicional (B) no tiene esta capa: no aplica. La tabla de [T-N8.1.1](#t-n8-1-1) pone las dos lado a lado.

#### 4. Ejemplos concretos

**EJ-N8.18 (ver [T-N8.0.5](#t-n8-0-5)).** Su §2 trae resumida la tabla de variantes, con las citas comprobadas contra Spec Kit `v1.4.9`, BMAD `v7.2.1` y la página de Kiro.

El flujo automático no se corre en esta guía: la cadena de E1 se orquesta a mano, porque así se ve lo que decide la persona en cada paso. El archivo del flujo sí está en EJ-N8.5: `specify init` lo copió al repositorio («Install bundled workflow (speckit installed)»), y se puede leer en `Ejemplos/05-SDD/EJ-N8.5-Constitucion/.specify/workflows/speckit/workflow.yml`. Sus pasos, en orden, son `speckit.specify`, la compuerta `review-spec`, `speckit.plan`, la compuerta `review-plan`, `speckit.tasks` y `speckit.implement`; la palabra «converge» no aparece en el archivo (búsqueda sin distinguir mayúsculas: 0, en la comprobación de EJ-N8.18).

#### 5. Preguntas guía

- Corrés `specify workflow run speckit` con la frase de E1: ¿en qué dos momentos se detiene, y qué tenés que decidir en cada uno?
  *Pista:* el párrafo de las compuertas en la parte 2 y los pasos del archivo, en la parte 4.
- Después de que el flujo automático termina, ¿qué paso del ciclo falta todavía?
  *Pista:* la fila del flujo automático en la tabla, y el ciclo completo en [T-N8.0.4](#t-n8-0-4).
- En BMAD, ¿quién llama al arquitecto, y quién le dice a la persona que es el momento?
  *Pista:* la fila de BMAD y la cita de «What's next?».
- ¿Cuándo no aplica? Cuando no hay herramienta de por medio: si construís con un agente a mano, como en la guía 4, la orquestación es tu código o sos vos, y la pregunta ya está respondida.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Kiro es mejor que Spec Kit porque hace todo solo» | «En Kiro orquesta el producto; en Spec Kit, como lo uso, orquesto yo» |
| «Con el flujo automático no reviso nada» | «El flujo se detiene en dos compuertas; ahí apruebo o rechazo la spec y el plan» |
| «BMAD tiene un agente que reparte el trabajo» | «En BMAD el agente `bmad` aconseja; los especialistas los llamo yo» |

**Antipatrones.** Comparar herramientas por cuántos pasos hacen solas. Aprobar una compuerta sin leer el artefacto. Dar por terminado el ciclo cuando termina el flujo automático, que no incluye converge.

**Puntos clave.**
- La pregunta que separa las variantes es una: ¿quién decide el paso siguiente?
- Con Spec Kit a mano, orquesta la persona; con su flujo automático, el programa, con dos compuertas que aprueba la persona.
- Kiro orquesta como producto; BMAD aconseja con un agente guía.
- Un SDD ágil, el de la lámina «Variante: SDD ágil», es otra variante; esta guía no lo enseña.

#### 7. Anexo

La tabla de variantes de la parte 2 es el artefacto de esta sección, y sirve para cualquier herramienta nueva. Comentada:

| Columna | Pregunta que la completa |
| --- | --- |
| Variante | ¿Qué herramienta, y en qué modo? El mismo producto puede tener dos modos (Spec Kit a mano o con su flujo; Kiro con o sin compuertas) |
| Quién decide el paso siguiente | ¿La persona, el programa, el producto o un agente? |
| Cómo | ¿Dónde se detiene para que la persona apruebe, y qué pasos corre solo? |
| Fuente | ¿Qué documento oficial, en qué versión, lo dice? |

**Lista de verificación** frente a una herramienta de SDD nueva.
- [ ] Sé quién decide el paso siguiente.
- [ ] Sé en qué puntos se detiene para que yo apruebe.
- [ ] Sé qué pasos del ciclo no corre.
- [ ] Lo saqué de su documentación, con la versión.

**Fuentes.** Spec Kit `v1.4.9` (la de [T-N8.0.1](#t-n8-0-1)): `docs/workflows/overview.md` (líneas 27 a 29 y 77) y `workflows/speckit/workflow.yml` (líneas 44 a 80). BMAD Method, etiqueta `v7.2.1` (commit `5b9138e`, 6/12/2026), https://github.com/bmad-code-org/BMAD-METHOD/tree/v7.2.1, consultado el 9/12/2026: `docs/start/how-bmad-works.md` (líneas 39 y 45) y `docs/agents/`. Kiro, «Specs», https://kiro.dev/docs/specs/ («Page updated: November 15, 2026»), consultada el 9/12/2026: «Three-Phase Workflow», «Task Execution» y «Quick Spec». EJ-N8.18: `02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md`, §2.

<a id="t-n8-0-4"></a>
### T-N8.0.4 Quién hace qué en cada paso

Paso: SK-1 a SK-9 · Marca PPS: sin fuente en el Plan (ruta C: esencial) · Escenarios: E1 · Ejemplos: ninguno

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué hace el agente y qué decide la persona en cada paso del ciclo de Spec Kit, y por qué esa decisión no se delega.

**Qué se necesita.** Las capas de [T-N8.0.5](#t-n8-0-5) y quién orquesta ([T-N8.0.6](#t-n8-0-6)).

El ciclo de Spec Kit tiene diez pasos, del 0 al 9. Del 1 al 9 trabaja el mismo agente, con la skill del paso (el 0 no usa el modelo), y en todos hay algo que decide la persona. Lo que decide cambia de un paso a otro: los principios del proyecto, qué hace la funcionalidad, el stack, el orden de las tareas, si el ciclo sigue. Esta sección pone los pasos en una sola tabla, con las dos columnas, y muestra con la corrida de E1 qué pasa cuando la persona no decide: el agente decide por ella, y lo dice.

#### 2. Definición

**En este paso, ¿qué decisión no puede delegar la persona?**

**Respuesta: la que cierra el paso: aprobar o corregir el artefacto que dejó el agente antes de pasar al siguiente, porque sólo la persona sabe si dice lo que ella quiere.**

Resuelve dónde está el control del ciclo. Spec Kit lo pone en cada paso: los pasos se corren «one at a time, reviewing each result before continuing» (`README.md`, línea 107); y el flujo automático de [T-N8.0.6](#t-n8-0-6), que encadena los pasos solo, se detiene igual a pedir aprobación de la spec y del plan. Qué decide la persona en cada paso, y qué hace el agente (las columnas «La persona» y «El agente» son criterio de esta guía y de su lámina; los comandos y lo que dejan son de Spec Kit). En clarify, el agente «Asks up to five targeted questions» y se puede correr «as many times as needed» (`docs/reference/agentic-sdd.md`, línea 63):

| Paso | Comando | Lo que deja | La persona | El agente | Tema |
| --- | --- | --- | --- | --- | --- |
| 1 | constitution (constitución) | `.specify/memory/constitution.md` | Fija los principios y los revisa | La redacta desde la plantilla | [T-N8.2.1](#t-n8-2-1) |
| 2 | specify (especificar) | `specs/NNN-nombre/spec.md` | Describe la funcionalidad y revisa la spec | La redacta desde la plantilla | [T-N8.2.2](#t-n8-2-2) |
| 3 | clarify (aclarar), opcional | `spec.md` corregida | Responde y decide | Hace hasta cinco preguntas por vuelta; se puede volver a correr | [T-N8.2.3](#t-n8-2-3) |
| 4 | plan (planificar) | `plan.md` y lo que lo acompaña | Da el stack y revisa el plan | Investiga y diseña | [T-N8.3.1](#t-n8-3-1) |
| 5 | checklist (revisar los requisitos), opcional | `checklists/*.md` | Pide la lista y corrige la spec | Genera la lista | [T-N8.3.4](#t-n8-3-4) |
| 6 | tasks (tareas) | `tasks.md` | Revisa el orden | Las deriva del plan | [T-N8.3.2](#t-n8-3-2) |
| 7 | analyze (analizar), opcional | Un informe; no cambia archivos | Aprueba qué se corrige | Lee los tres artefactos y señala | [T-N8.3.4](#t-n8-3-4) |
| 8 | implement (implementar) | El código, y `tasks.md` marcado | Revisa el resultado | Escribe el código y corre lo que pide cada tarea | [T-N8.3.3](#t-n8-3-3) |
| 9 | converge (contrastar y completar) | «Converged», o tareas nuevas al final de `tasks.md` | Decide si sigue | Compara el código con la spec, el plan y las tareas, y agrega tareas | [T-N8.4.4](#t-n8-4-4) |

El paso 0, preparar el repositorio, es de [T-N8.0.5](#t-n8-0-5): ahí la persona elige el agente. Los pasos 0 y 1 se hacen una vez por proyecto; del 2 al 9, por funcionalidad ([T-N8.1.3](#t-n8-1-3)). Esta guía escribe los comandos con punto, `/speckit.plan`, la notación de la documentación de referencia de Spec Kit: «Dotted slash-command notation used in the references». En el chat se escribe la forma que expone cada agente, «Use the form exposed by your agent» (usá la forma que expone tu agente; `docs/integrations/cli.md`, líneas 21 a 31): en Claude Code y en GitHub Copilot, `/speckit-plan`, con guion; en Codex, `$speckit-plan`. El guion aparece en esta guía sólo en la carpeta de la skill (`.claude/skills/speckit-plan/`) y en las órdenes y salidas copiadas tal cual de los ejemplos. En cada paso actúa la misma pieza de la guía 4, la skill del comando ([T-N11.3.1](#t-n11-3-1)<!-- etapa 6 -->), y la memoria, la constitución ([T-N11.3.2](#t-n11-3-2)<!-- etapa 6 -->), está presente en todos. Implement y converge se repiten: «Repeat implement and converge until convergence reports `Converged`» (`README.md`, línea 121). Converge no corre pruebas: contrasta el código con lo escrito y agrega lo que falta como tareas; las pruebas son de la parte 2 de la guía ([U-N8.4](#u-n8-4)).

Cómo es un paso, de punta a punta, con el 2 como modelo:

```mermaid
sequenceDiagram
  actor P as Persona
  participant A as Agente (skill speckit-specify)
  participant R as Repositorio
  P->>A: /speckit-specify y la frase de la funcionalidad
  A->>R: escribe specs/NNN-nombre/spec.md
  A-->>P: informe, con lo que decidió por su cuenta
  P->>R: lee spec.md contra lo que quiere
  alt dice lo que quiere
    P->>A: sigue con /speckit-plan (o /speckit-clarify)
  else no lo dice
    P->>A: corrige, o aclara en el paso 3
  end
```

**Qué no es:** delegar la decisión. El agente también revisa su trabajo, y eso no reemplaza a la persona: en la corrida de E1, la spec salió con su lista de control aprobada entera, y con cuatro reglas que el agente decidió por su cuenta y que no coinciden con el caso (parte 4). Tampoco es la firma de la funcionalidad terminada, que es otra decisión y se trata en [T-N8.4.3](#t-n8-4-3). Ni es que la persona escriba los artefactos: los escribe el agente; la persona decide si quedan.

El artefacto que deja esta sección es la tabla del ciclo, con lo que deja cada paso, y es lo que usa la pregunta siguiente: frente a un repositorio, ¿qué artefacto todavía no existe, o no está aprobado? ([T-N8.0.3](#t-n8-0-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La tabla se recorre entera con el alta de un tramo: la persona describe E1, responde las preguntas, da el stack del caso y revisa cada artefacto | C4: la superficie del tramo es una de las decisiones que la persona controla en la spec (parte 4) |
| E2 | No aplica en este capítulo: el bacheo pasa por los mismos pasos, en [U-N8.3](#u-n8-3) y [U-N8.4](#u-n8-4) | — |
| E3 a E7 | No aplica: la guía 5 conduce E1 y E2 | — |

En C1, la línea tradicional (B) no tiene esta tabla: no aplica, porque no hay un agente que escriba cada artefacto. La tabla de [T-N8.1.1](#t-n8-1-1) pone las dos líneas lado a lado.

#### 4. Ejemplos concretos

Esta sección no tiene ejemplo propio: la tabla no se construye, se recorre, y cada paso tiene su ejemplo en el tema que lo enseña (columna «Tema»). Una versión resumida de la tabla está en EJ-N8.18, §3 (ver [T-N8.0.5](#t-n8-0-5)). Para ver qué pasa cuando la persona no decide, sirve la sesión de EJ-N8.6, el paso 2 sobre E1 (ver [T-N8.2.2](#t-n8-2-2)): con las versiones de EJ-N8.5 (Claude Code 2.1.310, modelo `claude-opus-5-5`, 9/12/2026). Una corrida con un agente no es determinista: otra corrida puede decidir otras cosas.

El agente cerró su informe así: «Escribí la especificación del alta de tramo. El checklist de calidad pasa completo en la primera revisión y no quedaron preguntas sin resolver». En el mismo informe, bajo «Decisiones que tomé por mi cuenta», listó, entre otras: el código del tramo «tiene hasta 20 caracteres»; la ruta «se escribe junto con el tramo (por ejemplo, `RN 3`)»; cinco superficies, «asfalto, hormigón, adoquín, ripio y tierra»; y que «dos tramos de la misma ruta no pueden superponerse» (`Ejemplos/05-SDD/EJ-N8.6-Spec-E1/SALIDA.md`, §1). Tres de esas cuatro contradicen la hoja de requisitos del caso, y la cuarta no está en ella: en el [caso de estudio, §4.3](#cde-tramo)<!-- etapa 6 -->, el código tiene exactamente 10 caracteres; la ruta son sus seis primeros caracteres, no un texto aparte; y la superficie es un valor del catálogo del caso, que trae dos: `Pavimentada` y `NoPavimentada` ([§5.2](#cde-cat-superficie)<!-- etapa 6 -->). Que dos tramos no se superpongan no figura en el caso: esa regla la inventó el agente. Las decide la persona en el paso 3, y EJ-N8.7 las corrige ([T-N8.2.3](#t-n8-2-3)).

#### 5. Preguntas guía

- En el paso 4, el agente propone usar una base de datos que no es la del caso: ¿quién lo decide, y en qué artefacto queda la decisión?
  *Pista:* la fila del paso 4 en la tabla y la capa «Memoria» de [T-N8.0.5](#t-n8-0-5).
- El agente dice que su lista de control de la spec pasó completa. ¿Alcanza para seguir al plan?
  *Pista:* el «qué no es» de la parte 2 y el informe de la parte 4.
- Converge agregó dos tareas a `tasks.md`. ¿Qué decidís vos, y cuál es el paso siguiente?
  *Pista:* la fila del paso 9 y la cita de `README.md`, línea 121.
- ¿Cuándo no aplica? En los pasos opcionales que decidís no correr (3, 5 y 7) no hay decisión que tomar dentro del paso: la decisión fue no correrlo. Y si orquesta una herramienta, la decisión se mueve a sus compuertas ([T-N8.0.6](#t-n8-0-6)).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El agente dijo que la lista de control pasó; sigo» | «Leí la spec contra la hoja de requisitos; corregí la superficie y la ruta antes del plan» |
| «Que el agente elija el stack» | «El stack lo doy yo en el paso 4, y respeta la constitución» |
| «Converge agregó tareas; corro implement sin mirarlas» | «Leí las tareas nuevas, decidí que van, y corrí implement» |
| La persona reescribe a mano cada artefacto | El agente escribe; la persona aprueba o pide la corrección |

**Antipatrones.** Pasar de paso porque el agente terminó, no porque el artefacto está bien. Leer sólo el resumen del agente y no el archivo. Usar la lista de control del agente como si fuera la revisión de la persona.

**Puntos clave.**
- En cada paso escribe el agente y decide la persona.
- La decisión de cada paso es aprobar o corregir lo que dejó el agente.
- Lo que el agente decide por su cuenta lo dice; la persona lo lee y lo corrige.
- Converge no corre pruebas; la persona decide si el ciclo sigue.

#### 7. Anexo

Plantilla comentada de la revisión de un paso, la que la persona se hace antes de pasar al siguiente:

```text
Paso: <número y comando>
Artefacto que dejó el agente: <ruta>
¿Dice lo que quiero?            <sí / no: qué corrijo>
¿Qué decidió el agente por su cuenta? <lista, del informe del agente>
¿Lo acepto?                     <sí / no: en qué paso lo corrijo>
Paso siguiente:                 <número y comando>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Artefacto que dejó el agente | ¿Qué archivo nuevo o cambiado hay? Se busca en el repositorio, no en el informe |
| ¿Dice lo que quiero? | ¿Coincide con la frase, con la constitución y con la hoja de requisitos del caso? |
| ¿Qué decidió el agente por su cuenta? | ¿Qué completó sin preguntar? Suele estar en su informe, bajo supuestos o decisiones |
| Paso siguiente | ¿Qué paso sigue, según la tabla de [T-N8.0.3](#t-n8-0-3)? |

**Lista de verificación** antes de pasar de paso.
- [ ] Leí el artefacto, no sólo el informe del agente.
- [ ] Revisé cada decisión que el agente tomó por su cuenta.
- [ ] Lo que no acepto tiene un paso donde se corrige.
- [ ] Sé cuál es el paso siguiente y si es opcional.

**Fuentes.** Spec Kit `v1.4.9` (la de [T-N8.0.1](#t-n8-0-1)): `README.md` (líneas 105 a 121), `docs/integrations/cli.md` (líneas 21 a 31) y `docs/reference/agentic-sdd.md` (línea 63). EJ-N8.6: `Ejemplos/05-SDD/EJ-N8.6-Spec-E1/SALIDA.md`. EJ-N8.18: `02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md`, §3.

<a id="t-n8-0-3"></a>
### T-N8.0.3 Ubicarse: qué paso aplico

Marca PPS: sin fuente en el Plan (ruta C: esencial) · Escenarios: E1 · Ejemplos: EJ-N8.18 (ver [T-N8.0.5](#t-n8-0-5); su ejercicio evalúa el capítulo)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir, frente a un cambio, si pasa por el ciclo, y si pasa, en qué paso estás, mirando sólo los artefactos que hay en el repositorio.

**Qué se necesita.** La tabla del ciclo de [T-N8.0.4](#t-n8-0-4), con lo que deja cada paso.

Llegás a un repositorio con Spec Kit, tuyo o de otro, y hay que seguir. No hace falta recordar qué comando se corrió la última vez: los artefactos lo dicen. Antes de eso hay una pregunta previa, porque no todo cambio necesita el ciclo entero: la guía de Spec Kit admite que un cambio chico quede fuera. Esta sección da las dos preguntas, en orden, y una tabla para responder la segunda. Con ella se resuelve el ejercicio que evalúa el capítulo.

#### 2. Definición

Dos términos de apoyo. Un **issue** es un pedido registrado en el repositorio de GitHub: un error, una mejora, una pregunta. Un **PR** (*pull request*) es una propuesta de cambio que otro revisa antes de integrarla a la rama principal ([U-N6.1](#u-n6-1)<!-- etapa 6 -->).

**Antes de elegir un paso: ¿este cambio necesita pasar por el ciclo entero, o alcanza con un issue y un PR?**

**Respuesta: depende del tamaño del cambio; el trabajo de construcción grande se especifica, y el cambio chico puede quedarse en un issue y un PR.**

Resuelve no gastar el ciclo donde no rinde. La guía de Spec Kit sobre cómo trabaja su propio proyecto lo dice así: «substantial implementation work can use SDD to specify and plan it […] A small change can stay in an issue and PR» (el trabajo de implementación sustancial puede usar SDD para especificarlo y planificarlo; un cambio chico puede quedarse en un issue y un PR; `docs/guides/agentic-sdlc.md`, líneas 282 a 284). Hay una medición publicada, con un rótulo que importa: es **autopublicada**, una consultora que mide su propio trabajo, sin revisión externa. Sobre 50 pedidos reales de proyectos en Python, una spec por pedido: «A spec paid for itself on feature and data-pipeline tickets and did not pay for itself on bug-fix, refactor, or test-writing tickets» (la spec rindió en funcionalidades nuevas y en flujos de datos, y no rindió en correcciones de errores, refactorizaciones ni en escribir pruebas; Uvik Software, 2/12/2026). La misma fuente declara su límite: «One team ran the benchmark» (lo corrió un solo equipo). Es un dato, no una regla.

**Qué no es:** una regla de tamaño. Ninguna de las dos fuentes da un número de líneas o de horas; la decisión la toma la persona, con el cambio delante. En un equipo, cómo se clasifica el pedido (defecto, cambio chico, idea o cambio de intención) es de la guía 8, [T-N14.4.1](#t-n14-4-1).

**¿Qué artefacto de esta funcionalidad todavía no existe, o no está aprobado?**

**Respuesta: el primero que falta en la cadena, buscado de arriba abajo, decide el paso: el paso que aplicás es el que lo produce.**

Resuelve ubicarse sin depender de la memoria de nadie: el estado del ciclo está en el repositorio. Se recorre esta tabla de arriba abajo, y la primera fila que coincide da el paso:

| Lo que hay | Lo que falta, o no está aprobado | Paso |
| --- | --- | --- |
| Nada: el repositorio sin `.specify/` | La preparación | 0, `specify init` |
| `.specify/`, con la constitución todavía con marcadores | La constitución completa | 1, constitution |
| La constitución | La spec de la funcionalidad | 2, specify |
| `spec.md` con decisiones abiertas | Las respuestas a esas decisiones | 3, clarify |
| `spec.md` aprobada | El plan | 4, plan |
| `plan.md` aprobado | Las tareas | 6, tasks (antes, el 5, si se quieren revisar los requisitos) |
| `tasks.md` aprobado | El código | 8, implement (antes, el 7, si se quiere ver que los tres artefactos digan lo mismo) |
| El código | El contraste con la spec | 9, converge |
| `tasks.md` con tareas nuevas de converge | El código de esas tareas | 8, implement, y otra vez el 9 |
| «Converged» | Las pruebas corridas y su matriz | La parte 2 de la guía ([U-N8.4](#u-n8-4)) |

Dos filas piden cuidado. «Aprobado» no es «existe»: lo aprueba la persona ([T-N8.0.4](#t-n8-0-4)), y un archivo que el agente dejó y nadie leyó cuenta como no aprobado. Y «decisiones abiertas» no son sólo las marcas `[NEEDS CLARIFICATION]` que la plantilla de la spec admite: en la corrida de E1, la spec salió sin ninguna marca y con cuatro decisiones que el agente tomó solo ([T-N8.0.4](#t-n8-0-4), parte 4). Si cambia un requisito, la búsqueda vuelve a empezar desde la spec: primero la spec, después lo que sigue ([T-N8.4.2](#t-n8-4-2)).

```mermaid
flowchart TD
  A{"¿El cambio es chico?"} -->|sí| I["Issue y PR, sin el ciclo"]
  A -->|no| B{"¿Hay .specify/?"}
  B -->|no| P0["Paso 0 · specify init"]
  B -->|sí| C{"¿Constitución completa?"}
  C -->|no| P1["Paso 1 · constitution"]
  C -->|sí| D{"¿Spec aprobada?"}
  D -->|no existe o no aprobada| P2["Paso 2 · specify"]
  D -->|con decisiones abiertas| P3["Paso 3 · clarify"]
  D -->|sí| E{"¿Plan aprobado?"}
  E -->|no| P4["Paso 4 · plan"]
  E -->|sí| F{"¿Tareas aprobadas?"}
  F -->|no| P6["Paso 6 · tasks (antes, el 5)"]
  F -->|sí| H{"¿Cada tarea tiene su código?"}
  H -->|no| P8["Paso 8 · implement (antes, el 7)"]
  H -->|sí| G{"¿Converge corrió sobre ese código?"}
  G -->|no| P9["Paso 9 · converge"]
  G -->|sí| N{"¿Dejó tareas nuevas?"}
  N -->|sí| P8b["Paso 8 · implement, y otra vez el 9"]
  N -->|"no: dijo «Converged»"| U4["Parte 2: las pruebas (U-N8.4)"]
```

**Qué no es:** la pregunta identificadora de cada paso. Esa pregunta, por ejemplo «¿qué debe hacer la funcionalidad, y por qué, sin decir con qué?» del paso 2, sirve dentro del paso y la enseña su tema; ésta sirve para elegir el paso. Tampoco es seguir el orden de los comandos de memoria: si un artefacto falta o no está aprobado, el paso es el que lo produce, aunque «ya se haya corrido».

El artefacto que deja esta sección es la tabla para ubicarse, y con ella el mapa queda completo. La pregunta siguiente es la del método: ¿qué artefacto, escrito antes del código, fija qué debe hacer el sistema y por qué? ([U-N8.1](#u-n8-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Ubicar el alta del tramo en el ciclo, mirando `specs/001-alta-tramo/`; es el ejercicio que evalúa el capítulo | C1: sólo con C |
| E2 | No aplica en este capítulo: cuando el bacheo cambia el comportamiento, la búsqueda vuelve a empezar desde la spec, en [U-N8.4](#u-n8-4) | — |
| E3 a E7 | No aplica: la guía 5 conduce E1 y E2 | — |

En C1, la línea tradicional (B) se ubica con otra pregunta, la del mapa de la guía 3: no aplica. La tabla de [T-N8.1.1](#t-n8-1-1) pone las dos líneas lado a lado.

#### 4. Ejemplos concretos

**EJ-N8.18 (ver [T-N8.0.5](#t-n8-0-5)).** Su §4 trae resumida la tabla de esta sección, y su §5, el ejercicio con que se evalúa el capítulo: cinco artefactos de E1 en un repositorio con Spec Kit y Claude Code (una skill, la constitución completa con `specs/` vacía, una spec con dos marcas `[NEEDS CLARIFICATION]`, un plan aprobado sin tareas, y unas tareas marcadas con una sección nueva al final). De cada uno se pregunta en qué capa está, qué paso lo dejó, qué paso sigue y qué decide la persona. Cada pregunta trae su pista, y las respuestas están en su §7. La carpeta del ejercicio es la de la cadena, `specs/001-alta-tramo/`, y el estado de cada artefacto es ILUSTRATIVO.

Un caso real para practicar, de la cadena de E1: después del paso 3, la spec de EJ-N8.7 quedó con decisiones sin resolver, según el informe del agente: el código de respuesta de un código mal formado (400 o 422), qué hacer con un pedido que tiene problemas de las dos clases, y si la consulta por ruta entra en esta funcionalidad (`Ejemplos/05-SDD/EJ-N8.7-Clarify-E1/SALIDA.md`, §2). Es la primera pregunta guía.

#### 5. Preguntas guía

- Con la spec de EJ-N8.7 y sus tres decisiones abiertas, ¿qué paso aplicás: el 3 otra vez o el 4?
  *Pista:* la fila de `spec.md` con decisiones abiertas en la tabla, y el párrafo sobre «aprobado».
- Hay que corregir la palabra «Progresiva» en una etiqueta de la pantalla. ¿Pasa por el ciclo?
  *Pista:* la primera pregunta de la parte 2 y su cita de `agentic-sdlc.md`.
- Encontrás `plan.md` y `tasks.md`, pero nadie revisó el plan. ¿En qué paso estás?
  *Pista:* el primer párrafo después de la tabla.
- Converge dijo «Converged». ¿Terminó la funcionalidad?
  *Pista:* la última fila de la tabla y el diagrama.
- ¿Cuándo no aplica? Cuando el cambio no pasa por el ciclo (la primera pregunta respondió «issue y PR»), y en un repositorio sin Spec Kit, que se ubica con la pregunta de su propio método.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Ya corrí specify, así que estoy en el plan» | «La spec existe pero no la aprobé: estoy en el paso 2, o en el 3 si quedaron decisiones abiertas» |
| «La spec no tiene `[NEEDS CLARIFICATION]`: está aprobada» | «La leí, revisé lo que el agente decidió solo, y la aprobé» |
| «Todo cambio pasa por specify» | «Este cambio es chico: va en un issue y un PR» |
| «Converge dijo Converged: terminé» | «Converge dijo Converged: siguen las pruebas y la matriz (parte 2)» |

**Antipatrones.** Ubicarse por el historial de comandos y no por los artefactos. Tomar «existe» por «aprobado». Correr el ciclo entero para un cambio de una línea, o saltarlo para una funcionalidad nueva.

**Puntos clave.**
- Primero, si el cambio pasa por el ciclo; un cambio chico puede quedarse en un issue y un PR.
- Después, el primer artefacto que falta o no está aprobado decide el paso.
- «Aprobado» lo dice la persona, no el agente ni la falta de marcas.
- «Converged» no termina la funcionalidad: siguen las pruebas.

#### 7. Anexo

La tabla de la parte 2 es el artefacto de esta sección; EJ-N8.18 la trae resumida en su §4. Comentada:

| Columna | Pregunta que la completa |
| --- | --- |
| Lo que hay | ¿Qué artefactos de esta funcionalidad están en el repositorio? Se mira `specs/NNN-nombre/` y `.specify/` |
| Lo que falta, o no está aprobado | ¿Cuál es el primero, de arriba abajo, que no está o que nadie aprobó? |
| Paso | ¿Qué paso produce ese artefacto? Si hay uno opcional antes, ¿lo quiero correr? |

**Lista de verificación** para ubicarse.
- [ ] Decidí si el cambio pasa por el ciclo.
- [ ] Miré los artefactos en el repositorio, no el historial de comandos.
- [ ] Para cada artefacto, sé si alguien lo aprobó.
- [ ] El paso elegido es el que produce el primer artefacto que falta.

**Fuentes.** Spec Kit `v1.4.9` (la de [T-N8.0.1](#t-n8-0-1)): `docs/guides/agentic-sdlc.md` (líneas 282 a 284). Uvik Software, «Spec-Driven Development Benchmark 2026: Spec Kit vs Kiro vs BMAD vs OpenSpec vs No Spec on 50 Production Python Tickets» («Last updated: December 2, 2026»), https://uvik.net/blog/spec-driven-development-benchmark/, consultada el 9/12/2026: el resumen y «Limitations»; autopublicada. EJ-N8.7: `Ejemplos/05-SDD/EJ-N8.7-Clarify-E1/SALIDA.md`. EJ-N8.18: `02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md`, §4, §5 y §7.
