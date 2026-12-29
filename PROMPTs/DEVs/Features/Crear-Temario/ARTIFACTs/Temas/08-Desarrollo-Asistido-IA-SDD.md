# Desarrollo asistido por IA con Spec-Driven Development

**Foco del temario:** C, desarrollo de software asistido por IA con Spec-Driven Development (SDD), sobre la misma arquitectura Clean de .NET del foco A.  
**Versión:** 1.0 · **Fecha:** 2026-12-06  
**Origen:** núcleo N8 y expediente `0001-Temario-Activo-Viales` (temario `ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, §5.3.1).  
**Para:** autores de la segunda instancia, docentes y estudiantes avanzados.

## Índice

1. [Propósito, alcance y lugar en el temario](#1-propósito-alcance-y-lugar-en-el-temario)
2. [Mapa conceptual y cadena de preguntas](#2-mapa-conceptual-y-cadena-de-preguntas)
3. [Unidades y temas](#3-unidades-y-temas)
4. [Ejemplos](#4-ejemplos)
5. [Evaluación y nivel](#5-evaluación-y-nivel)
6. [Relación con otros temas](#6-relación-con-otros-temas)
7. [Insumos para la segunda instancia](#7-insumos-para-la-segunda-instancia)
8. [Fuentes y diferencias con el artefacto](#8-fuentes-y-diferencias-con-el-artefacto)

**Marcas.** *Existente*, **A CONSTRUIR**, **ILUSTRATIVO** y **SIN VERIFICAR**. Clases de ancla (temario §0): [E1] comando con su salida; [E2] cita con archivo y línea, o documento de núcleo con su sección; [E4] regla o restricción del folio 002; [C] conjetura, que sólo funda una pregunta.

## 1. Propósito, alcance y lugar en el temario

### 1.1 Foco

Este tema es el foco C del pedido: «Desarrollo de software asistidos por IA, usando Spec-Driven Development (SDD) … y desarrollo del estandar de arquitectura .NET bajo esta metologias» (`001:L34`) [E2]. SDD no es una arquitectura nueva: es **otro proceso para construir la misma arquitectura Clean** del foco A (documento `01-Arquitectura-Clean-NET-Y-Dependencias.md`), y por eso se contrasta con el proceso tradicional del foco B (documento `07-Desarrollo-Tradicional-Scrum.md`). La diferencia entre B y C es el contexto C1 del marco común (`MAPA` §1.2).

```mermaid
flowchart LR
  A[Foco A · N1<br/>arquitectura Clean .NET] --> P[La misma porción vertical<br/>E1 → E2]
  B[Foco B · N7<br/>historia, Scrum, terminado] --> P
  C[Foco C · N8<br/>constitución, spec, plan, tareas,<br/>verificación contra la spec] --> P
  P --> CMP[Comparación B/C<br/>contexto C1]
```

### 1.2 Capacidades del proyecto que cubre

El Plan no nombra el desarrollo asistido por IA [E1, 2026-12-06]. Las siglas se buscan con `-w`, porque sin él `IA` coincide dentro de palabras como «historia» o «referencia»; las raíces, sin `-w`, porque con él no coinciden con la palabra entera:
- `grep -r -i -w -c -E 'IA|SDD|LLM' P:` da `README.md` 9, `00_MASTER-INDEX.md` 1, `04_PROCEDENCIA-Y-VERSIONES.md` 5, y 0 en `01`, `02`, `03` y `05`;
- `grep -r -i -c -E 'spec-driven|asistid|copilot|claude|generativ' P:` da `README.md` 1 (L88, el workflow que armó la ia-db) y 0 en los seis índices.

Esas coincidencias describen la ia-db, no el proyecto. El tema no cubre una capacidad exclusiva: **ejercita con otro proceso** capacidades que el Plan exige (R1 §3):
- **Ítem 12:** historias con criterios «dado, cuando, entonces» y ADR (`P:indexes/01_PLAN-CUERPO.md:L338`): entrada y criterios de una spec. **Ítems 10 y 11:** pruebas y revisión: la verificación contra la spec.
- **Ítems 1 y 3:** reglas «probadas sin base ni pantalla» (`L230`), destino de las tareas, y «cada caso de uso se expone y se prueba antes de su pantalla» (`L232`), su orden.
- **Definición de terminado:** seis puntos (`P:indexes/02_PLAN-ANEXOS.md:L239`) que dan el criterio de evaluación (§5).

### 1.3 Escenarios, contextos y actores

- **Escenarios.** **E7** «Del problema a las tareas del equipo» es el propio: la spec y sus tareas son la versión C de ese recorrido. **E1** (alta de un tramo con superficie) y **E2** (alta de un bacheo) son la porción conducida que se especifica, como fija el caso común del núcleo N10, §3.5.
- **Contextos.** **C1** (método B o C) define al tema; **C4** (la superficie, único contexto que cambia el cálculo) es el caso que la spec de E1 tiene que volver explícito.
- **Actores.** El **lector** novel, perfiles A, B y C (R1 §2); el **compañero revisor**, que verifica contra la spec (punto 4 de la definición de terminado); el **asistente de IA**, ejecutor sin autoridad: «`ACT-10` no tiene autoridad, y SDD no se la otorga» (`DOC-SDD:L56`) [E2].

### 1.4 Qué queda fuera

- **La capa de IA dentro de la aplicación** (`IChatClient`, RAG, MCP): no es desarrollo asistido. La idea la deja fuera de versión: «Capacidades futuras, fuera de esta versión: una capa de IA…» (`IDEA/Idea-Inicial-Ejemplo-Integrador.md:L92`) [E2]. Es la frontera que declaró el segmentador (`00-Nucleos-Y-Cohesion.md` §2, N8).
- **Sistemas multiagente, orquestación y agentes especializados por capa** (`ISDD:L305-L391`, `L499-L510`): `ISDD` sube hasta ellos y ningún temario declara nivel (R4 §6). Quedan fuera por tres razones: el Plan no lo pide [E1, §1.2]; el curso desaconseja el proceso completo en cambios triviales (R6 §1.5) [E2]; Böckeler juzga desproporcionado el flujo para problemas chicos (§8) [E2]. Si la integración los quiere, entran como opcionales.
- **Fundamentos de modelos de lenguaje** (`LD/Guides/IA/IA-Model/`): son de otro tema (transformers, preentrenamiento, RAG; lo muestran los nombres de archivo con `ls`), y su carpeta `Examples/` está vacía [E1: `ls -la`].
- **El framework propio `IA/SDD/IA.SDD`** (@ `bac7e48`): existe [E1: `ls`] y ninguna ficha lo relevó; opera por producto, con orquestador y doce categorías (`IA/SDD/IA.SDD/README.md:L5`, `L82`). SIN VERIFICAR para noveles: lectura opcional.
- **Spec-as-Source:** el curso del pedido advierte que es la que menos evidencia de campo tiene (R6 §1.3) [E2].

### 1.5 Lugar en el orden de estudio y en el caso

- **Orden** (temario §4.3, «Ruta C»): U-N8.1 a U-N8.3 van después de T5, porque piden U-N1.6, U-N5.2, U-N6.1 y U-N7.3 a U-N7.5; U-N8.4 va después de U-N3.2 y U-N5.3, en T6–T7. Se aplica sobre la porción conducida de E1. Si entra en las 60 h es una fila de alcance: L-1 (§7).
- **Caso de estudio** (temario §7): las cuatro unidades forman el incremento **IC**, «Ruta C sobre E1», con hito «según L-1». La comparación de la misma porción con B y con C es la integración demostrativa ID-2 (EJ-N1.16 y EJ-N8.10).

## 2. Mapa conceptual y cadena de preguntas

### 2.1 Mapa conceptual

```mermaid
flowchart TD
  H["Intención: historia con criterios<br/>(documento 07) · E1 alta de tramo"] --> R[Research]
  K["Constitución<br/>CLAUDE.md / AGENTS.md:<br/>stack, capas, terminado"] -.rige.-> R & S & PL & IM
  R --> S["Specify: spec.md<br/>qué y por qué"]
  S --> CL["Clarify<br/>la IA pregunta"]
  CL -->|respuestas| S
  S --> PL["plan.md<br/>enfoque técnico sobre Clean"]
  PL --> T["tasks.md<br/>ordenadas, tildables,<br/>cada una con su criterio"]
  T --> IM["Implementación con asistente<br/>(primero en un modo que no escribe)"]
  IM --> V["Verificación contra la spec<br/>criterio → prueba"]
  V -->|defecto de implementación| IM
  V -->|la spec estaba mal| S
  PL -->|ambigüedad| S
  V --> D["Terminado del Plan<br/>02_PLAN-ANEXOS:L239"]
  N["Niveles: Spec-First → Spec-Anchored<br/>(Spec-as-Source, fuera)"] -.-> S
```

La columna es el ciclo del curso del pedido: «one foundation (the constitution) and four phases (Research → Specify → Clarify → Build)» (R6 §1) [E2]; Build se abre en plan, tareas, implementación y verificación (R6 §1.3). Los arcos de vuelta son de `DOC-SDD:L70-L88` [E2].

### 2.2 Cadena de preguntas

La cadena va de lo general a lo particular, a la manera del mapa-simple (núcleo N10, §3.1). Cada respuesta produce el artefacto que necesita la pregunta siguiente (N10 §3.6, punto 1). Cada tema tiene una sola identificadora, y cada identificadora un solo concepto. La columna «Vecino» es el concepto que el novel confundiría y que el tema descarta en su «qué no es» (N10 §3.2, condición 2).

| # | Pregunta identificadora | Concepto (tema) | Vecino descartado | Artefacto que entrega | Lo usa |
| --- | --- | --- | --- | --- | --- |
| P1 | ¿Qué artefacto, escrito antes de generar el código, fija qué debe hacer el sistema y por qué, de modo que dos ejecuciones del asistente se juzguen contra lo mismo? | Especificación como artefacto primario: SDD (T-N8.1.1) | El prompt suelto; las pruebas, que se derivan de sus criterios | Decisión de trabajar con spec | P2 |
| P2 | ¿En qué orden se producen los artefactos de una porción, y por dónde vuelve el trabajo cuando uno sale mal? | Ciclo SDD (T-N8.1.3) | La cascada: «una especificación completa y congelada antes de construir» (`DOC-SDD:L48`) | El ciclo adoptado, con sus arcos | P3 |
| P3 | ¿Qué reglas del proyecto tiene que respetar el asistente en toda sesión, sin que se las repitan? | Constitución (T-N8.2.1) | La spec de una funcionalidad | `CLAUDE.md` o `AGENTS.md` | P4 a P11 |
| P4 | Antes de escribir la spec de esta porción, ¿qué hay que averiguar y dejar anotado con su fuente para no especificar sobre supuestos? | Research (T-N8.2.2) | El relevamiento de la tarea 1 del Plan | Notas con fuentes | P5 |
| P5 | ¿Qué debe hacer el sistema, y por qué, sin decir cómo? | Especificación (T-N8.2.2) | El diseño de la implementación | `spec.md` | P6, P7 |
| P6 | ¿Qué quedó sin decidir en la spec, y quién lo detecta antes de construir? | Clarify (T-N8.2.3) | La revisión del código | Spec corregida | P7 |
| P7 | ¿Cómo se aborda esta spec con nuestro stack y nuestras capas? | Plan (T-N8.3.1) | Una copia de la spec | `plan.md` | P8 |
| P8 | ¿En qué orden se construye, y qué criterio cierra cada paso? | Tareas (T-N8.3.2) | Las tareas del sprint de N7, sin criterio por tarea | `tasks.md` | P9 |
| P9 | ¿Cómo se ejecuta una tarea de `tasks.md` con un asistente sin que él decida lo que la spec y el plan no dicen? | Implementación asistida (T-N8.3.3) | Delegar la decisión: la firma delegada | Código de una tarea, cerrado con su criterio | P10 |
| P10 | ¿Cómo sé que lo que produjo el asistente hace lo que la spec pide? | Verificación de conformidad (T-N8.4.1) | Juzgar si el código es bueno | Matriz criterio → prueba | P11 |
| P11 | ¿Quién responde por lo que entra, y contra qué lo revisa? | Revisión humana y firma (T-N8.4.3) | Leer el diff | Revisión firmada contra la spec | P12 |
| P12 | ¿Qué pasa con la spec cuando el código descubre un caso que nadie previó? | Deriva y arcos de vuelta (T-N8.4.2) | La corrección en el código | Spec actualizada, con su motivo | P13 |
| P13 | ¿Cuánto tiene que vivir esta spec después de la tarea, según quiénes la van a mantener? | Niveles de spec (T-N8.1.2) | La deriva, que dice qué cambia y no cuánto dura | Nivel elegido para la porción, con su motivo | P5 (siguiente porción) |

## 3. Unidades y temas

Cada unidad declara foco, objetivo, prerrequisitos por ID, evaluación y nivel. Cada tema declara sus contenidos, su pregunta identificadora (§2.2), al menos dos preguntas guía, su metodología, sus ejemplos y su marca «Bajo L-1» (§3.0).

### 3.0 Nivel de las unidades

- **Regla de N10 §5.4:** la tabla de niveles mide contra el Plan, y «un tema que no se puede ubicar en esta tabla va con "nivel: sin fuente" y lo decide la integración» [E2].
- **Hecho 1:** el Plan no nombra desarrollo asistido ni SDD [E1, §1.2].
- **Hecho 2:** F5 es **requisito** del pedido y hace de C uno de los «tres focos principales» (`002` §1, F5; `001:L27`, `L34`) [E4]. Romper los tres focos es P0 (`002` §4).
- **Consecuencia:** C es exactamente el caso que la tabla no ubica: lo exige el pedido y el Plan no lo nombra. Las cuatro unidades van con **nivel: sin fuente**, en el eje de las 60 h de compromiso y las 200 h de techo por practicante (`P:indexes/00_MASTER-INDEX.md:L44-L45`) [E2]. La integración lo elevó a quien pidió como L-1 (§7).

**Propuesta ante L-1: núcleo mínimo de C.** Es la solución más chica que cumple F5: si C es ruta alternativa de C1 para la porción conducida, entran como esenciales, para quien la tome, sólo la spec de E1 (T-N8.2.2) y la verificación contra la spec (T-N8.4.1), en su parte núcleo. Cada tema lleva **«Bajo L-1»**: *núcleo* si entra en ese mínimo, *opcional* si no. Lo avanzado queda opcional aun dentro de un tema núcleo (N10 §5.4: «un tema difícil y esencial se parte en más pasos»): las siete propiedades completas con `RFC 2119`, la conformidad del contrato OpenAPI en el pipeline y la spec viva Spec-Anchored.

```mermaid
flowchart LR
  K[L-1<br/>decide quien pidió] -->|C es ruta de C1| M[Núcleo mínimo:<br/>T-N8.2.2 spec de E1<br/>T-N8.4.1 verificación]
  K -->|no| O[Las cuatro unidades<br/>nivel: sin fuente]
  M --> R[El resto del tema<br/>opcional]
```

### 3.1 U-N8.1 — Qué es SDD y por qué existe

- **Foco y escenarios:** C; E7; contexto C1. **Nivel:** sin fuente (§3.0).
- **Objetivo:** el novel **explica** con sus palabras en qué se diferencia SDD del pedido suelto a un asistente, de la cascada y de la documentación generada desde el código, y **elige** el nivel de spec para una porción del proyecto, justificándolo.
- **Prerrequisitos:**
  - U-N7.3 «Épicas, descubrimiento e historias con criterios de aceptación» y U-N7.4 «De la historia a la tarea técnica» (`07-Desarrollo-Tradicional-Scrum.md:L202`, `L224`), porque SDD se explica por contraste;
  - U-N7.5, por su tema T-N7.5.3 «Incremento y terminado» (`07-Desarrollo-Tradicional-Scrum.md:L245`, `L255`);
  - U-N1.2 «La regla de dependencia y la arquitectura Clean» (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L150`), al menos su objetivo.
- **Evaluación:** la prueba de identificación de N10 §5.5: dada la pregunta P1, el novel nombra «especificación» y su vecino, «prompt suelto». No ejercita todavía puntos de la definición de terminado.

**T-N8.1.1 SDD y sus vecinos** (P1; EJ-N8.1, EJ-N8.4; Bajo L-1: opcional).
- *Qué es:* una forma de construir en la que «la especificación es el artefacto primario y versionado», y la implementación «se verifica contra la propia especificación» (`DOC-SDD:L32`) [E2]; en el curso del pedido, «the spec is the source of truth, and code is a build output» (R6 §1) [E2].
- *Problema que resuelve:* la generación sin trazabilidad: con un pedido suelto el código «funciona y nadie puede auditar» (`DOC-SDD:L42`) [E2].
- *Qué no es:* cascada (`L48`); generación desde un prompt suelto (`L50`); un formato o una herramienta: «No hay estándar de especificación para agentes» (`L54`); el fin de la revisión humana (`L56`) [E2]; tampoco las pruebas: cada caso de prueba se deriva de un criterio de la spec (`L356`) [E2]. La tabla de confusiones está en `DOC-SDD:L58-L68`.
- *Guías:* «¿Qué le falta a este pedido para que dos ejecuciones no den comportamientos distintos?» (forma de `L50`); «¿Cuándo no aplica?» (N10 §4, sección 5): en cambios triviales, que el curso desaconseja hacer con el proceso completo (R6 §1.5) [E2].
- *Metodología:* **B:** desde la historia del documento 07, discutir qué decide el desarrollador al codificar sin spec. **C:** la misma historia, más la tabla de confusiones.

**T-N8.1.2 Los tres niveles** (P13; sin ejemplo: hueco declarado para la segunda instancia; Bajo L-1: opcional).
- *Qué es:* Spec-First, Spec-Anchored y Spec-as-Source, sostenidos por dos líneas independientes: Böckeler (§8) y el curso del pedido (R6 §1.3) [E2]. `SDDG:L7-L51` los repite, pero su única referencia es panaversity (`SDDG:L79`): no es una tercera fuente.
- *Cuándo elegir cada uno:* la tabla de decisión `SDDG:L55-L63` es de SDDG, que remite a panaversity; **SIN VERIFICAR**. Se enseña con ese rótulo.
- *Lo que dice la evidencia:* según Böckeler, todos los enfoques que encontró son spec-first, y no todos aspiran a más (§8) [E2].
- *Qué no es:* la deriva (T-N8.4.2), que dice qué cambia en la spec, no cuánto tiene que durar.
- *Guías:* «¿La especificación cambió alguna vez desde que empezó el desarrollo? Si no, ¿alguien la está usando?» (`DOC-SDD:L373`) [E2]; «¿Qué herramienta de las que promete más que spec-first lo muestra en la práctica?» (desde el hallazgo de Böckeler, §8).
- *Metodología:* **actividad:** clasificar pedidos sobre E1 y E2 como prompting, spec-first o spec-anchored (se escriben en la segunda instancia).

**T-N8.1.3 El ciclo que adopta el temario** (P2; EJ-N8.1; Bajo L-1: opcional).
- *Qué es:* la constitución y las fases del curso del pedido, con sus equivalencias con las otras versiones (§3.5) y los arcos de vuelta de `DOC-SDD:L70-L88`.
- *Por qué hace falta fijarlo:* el término no está fijado: lo dice `TEM07:L49-L52` [E2], y que Thoughtworks lo ubicó en «Assess», su `Referencias.md:L131`.
- *Qué no es:* cascada: SDD trabaja con una spec «suficiente para la próxima porción de trabajo» (`DOC-SDD:L48`) [E2].
- *Guías:* «¿Qué fase de este ciclo no tiene equivalente en Spec Kit o en Kiro?» (§3.5); «Si el plan descubre una ambigüedad, ¿a qué artefacto vuelve el trabajo?» (`DOC-SDD:L219-L222`).
- *Metodología:* **B:** el recorrido del documento 07, de la historia a las tareas (E7). **C:** ubicar cada artefacto de EJ-N8.1 en su fase y marcar los arcos de vuelta.

### 3.2 U-N8.2 — Constitución y especificación

- **Foco y escenarios:** C; E7, E1; contextos C1 y C4. **Nivel:** sin fuente (§3.0).
- **Objetivo:** el novel **escribe** la constitución del proyecto vial, **especifica** la porción E1 en un `spec.md` que cumple las siete propiedades de una spec apta y **corre** una sesión Clarify sobre ella.
- **Prerrequisitos:** U-N8.1; U-N7.3, por la historia «dado, cuando, entonces» de E1 (`07-Desarrollo-Tradicional-Scrum.md:L202`; `P:indexes/01_PLAN-CUERPO.md:L338`); U-N1.2 y U-N1.6, por el stack y las capas (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L150`, `L220`; `P:indexes/01_PLAN-CUERPO.md:L229-L237`).
- **Evaluación:** ejercita el punto 1 de la definición de terminado (criterios de aceptación demostrados ante un compañero) en su parte escrita: cada criterio tiene que poder volverse una prueba (`DOC-SDD:L384`). Se suma la prueba de las tres exigencias de `DOC-SDD:L384`: completitud, verificabilidad y estabilidad.

**T-N8.2.1 Constitución** (P3; EJ-N8.5, A CONSTRUIR; Bajo L-1: opcional).
- *Qué es:* las reglas persistentes; en los agentes, `CLAUDE.md` o `AGENTS.md` (R6 §1.4) [E2]. *Problema que resuelve:* el contexto implícito: «El agente no tiene patrón habitual; tiene el texto que recibió» (`DOC-SDD:L402`) [E2]. *Qué no es:* la spec de una funcionalidad. La constitución vale para todas.
- *Contenido en este proyecto:* el stack fijo, la regla de código abierto del producto (`P:indexes/01_PLAN-CUERPO.md:L221`), las capas y la definición de terminado (`P:indexes/02_PLAN-ANEXOS.md:L239`), todo citado y no reescrito.
- *Guías:* «¿Qué regla de esta constitución está citada del Plan y cuál se redactó sin fuente?»; «¿Qué dice la constitución donde un pedido diría "seguir el patrón habitual del proyecto"?» (forma de `DOC-SDD:L402`).
- *Metodología:* **C:** escribir la constitución del proyecto vial citando el Plan. **B:** no aplica.

**T-N8.2.2 Research y Specify** (P4 y P5; EJ-N8.1 y EJ-N8.2, existentes; EJ-N8.6, A CONSTRUIR; Bajo L-1: **núcleo** la spec de E1 con el qué y el porqué, IDs y criterios verificables; opcional las siete propiedades completas con `RFC 2119`).
- *Research:* entender antes de especificar (R6 §1.3) [E2]. *Qué no es:* el relevamiento funcional y técnico del proceso actual, que es la tarea 1 del Plan (`P:indexes/01_PLAN-CUERPO.md:L319`) [E2]; Research junta lo que hace falta saber para escribir la spec de una porción.
- *Specify:* escribir «el qué y el porqué, nunca el cómo» (R6 §1.3) [E2]. *Qué no es:* el diseño de la implementación, el antipatrón «la especificación que diseña» (`DOC-SDD:L400`) [E2].
- *Las siete propiedades* (`DOC-SDD:L109-L123`): identificadores estables, criterios verificables, contratos explícitos, ausencia de ambigüedad con `RFC 2119`, contexto autocontenido, restricciones negativas y trazabilidad [E2]. La guía las declara «criterio propio», sin fuente normativa (`L522`); el temario las enseña con ese rótulo.
- *Guías* (de `DOC-SDD:L368-L376`): «¿Un agente sin conocimiento previo del proyecto podría implementar esto sin preguntar?»; «¿Está escrito lo que el sistema **no** debe hacer?»; «¿Estoy especificando comportamiento observable o diseñando la implementación de otro?» [E2].
- *Metodología:* **B:** la historia de E1 con sus criterios (tarea 2 del documento 07). **C:** notas de Research con su fuente (el catálogo v1 y las reglas de la tarea 2 que llenan los huecos del ejemplo) y la misma historia convertida en `spec.md` con IDs, `DEBE`/`NO DEBE`, restricciones negativas y criterios. **Actividad:** escribir la versión inservible y la ejecutable, como el contraste de `DOC-SDD:L125-L194`, pero sobre E1.

**T-N8.2.3 Clarify** (P6; EJ-N8.7, A CONSTRUIR; Bajo L-1: opcional).
- *Qué es:* una entrevista en la que la IA pregunta. *Por qué importa:* el curso la llama «the highest-value, most-skipped step» (R6 §1) [E2]. *Qué no es:* una revisión del código: ocurre antes del plan.
- *Guías* (de `DOC-SDD:L369`, `L371`): «¿Cada requisito tiene un criterio de aceptación que se pueda convertir en caso de prueba?»; «¿Qué parte de esta especificación es decisión humana firmada y qué parte es inferencia de un agente? ¿Se distingue leyendo?» [E2].
- *Metodología:* **C:** correr una sesión Clarify sobre la spec de E1 y registrar las preguntas de la IA y las decisiones firmadas. **B:** no aplica.

**Ejemplo trabajado — ILUSTRATIVO.** No sale de ninguna fuente ni de una ejecución. Muestra la forma, no reglas del dominio: los huecos `<…>` se llenan con el catálogo v1 y las reglas de la tarea 2, porque inventarlas violaría F19.

```markdown
# RF-TRA-01 — Alta de un tramo con superficie        <!-- ILUSTRATIVO -->
Origen: historia de T2 (N7) · Escenario E1 · Contexto C4
El sistema DEBE registrar un tramo de una ruta existente con su geometría
y su tipo de superficie, tomado del catálogo <catálogo v1, T2>.
RN-TRA-01: <regla que fija CTX-02 (R1 §5); se copia de su fuente, no se redacta acá>
Restricciones negativas:
- NO DEBE aceptar una escritura sin fecha y autor (terminado, punto 5).
- NO DEBE confiar en la validación del panel: se autoriza en el servidor (R1 §2).
CA-TRA-01-1 Dado <…>, cuando <…>, entonces <…>.
traces: [historia T2-<id>, ADR-<capas>]
```

**Malo:** «Hacé el alta de tramos en Blazor», la forma que `DOC-SDD:L50` rechaza. **Bueno:** el bloque anterior, completo y con fuentes. Los separan los IDs, los criterios y lo prohibido.


### 3.3 U-N8.3 — Del plan al código sobre la arquitectura Clean

- **Foco y escenarios:** C sobre A; E1 y después E2; contexto C1. **Nivel:** sin fuente (§3.0).
- **Objetivo:** el novel **deriva** `plan.md` y `tasks.md` de la spec de E1, **ordena** las tareas por capa según el Plan e **implementa** una tarea con un asistente, primero en un modo que no escribe, cerrándola con su criterio de aceptación.
- **Prerrequisitos:**
  - U-N8.2;
  - de N1: U-N1.4 «Domain», U-N1.5 «Application» y U-N1.6, que arma un proyecto por capa (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L188`, `L204`, `L220`);
  - de N5: pruebas unitarias, U-N5.2; de N6: Git con ramas cortas, U-N6.1. El núcleo los dejó A CONSTRUIR y los fija la cohesión (`COH` §2.1; temario §5.3.1) [E2].
- **Entorno:** el asistente corre en el entorno fijado de U-N6.3 (`COH` §7, P-10: «Versiones fijadas» de la T5, `P:indexes/01_PLAN-CUERPO.md:L341`) [E2].
- **Evaluación:** ejercita los puntos 2 (regla en la capa de aplicación con pruebas unitarias) y 3 (expuesta en la API antes de la pantalla) de la definición de terminado.

**T-N8.3.1 Plan** (P7; EJ-N8.1 con el plan de RF-014, existente; EJ-N8.8, A CONSTRUIR; Bajo L-1: opcional).
- *Qué es:* «the technical approach for this spec, given our existing stack» (R6 §1) [E2]. *Problema que resuelve:* las decisiones estructurales que tomaría el generador sin registro (`DOC-SDD:L100`). *Qué no es:* una copia de la spec: «El plan no repite la especificación» (`L198`) [E2].
- *Su valor:* detecta ambigüedad. La guía muestra un plan que sube una ambigüedad a la spec antes de implementar (`DOC-SDD:L219-L222`) [E2].
- *Guías:* «¿Qué contexto adicional necesita el agente, y está declarado en `traces`?» (`DOC-SDD:L375`) [E2]; «¿Qué decisión del plan no está firmada por una persona?».
- *Metodología:* **C:** derivar `plan.md` de la spec de E1 y subir a la spec la ambigüedad que aparezca. **B:** no aplica.

**T-N8.3.2 Tareas** (P8; EJ-N8.8 y EJ-N8.10, A CONSTRUIR; Bajo L-1: opcional).
- *Qué es:* «an ordered, checkable task list» (R6 §1) [E2]; cada tarea declara qué criterio la cierra (`DOC-SDD:L224`). En este proyecto el orden lo da el Plan: regla con pruebas, después API, después pantalla (`P:indexes/01_PLAN-CUERPO.md:L232`; terminado, puntos 2 y 3). *Qué no es:* una tarea cuya terminación depende de la opinión: «Una tarea sin criterio asociado» (`DOC-SDD:L224`) [E2].
- *Guías:* «¿Qué criterio de aceptación cierra esta tarea?» (`DOC-SDD:L224`); «¿El orden respeta regla, API y pantalla, como pide el Plan?» (`P:indexes/01_PLAN-CUERPO.md:L232`).
- *Metodología:* **B:** de la historia a las tareas del sprint (documento 07, E7). **C:** de la spec y el plan a `tasks.md`. **Contraste:** las dos listas lado a lado para la misma porción (EJ-N8.10).

**T-N8.3.3 Implementar con un asistente** (P9; EJ-N8.10, A CONSTRUIR; Bajo L-1: opcional).
- *Qué es:* ejecutar una tarea de `tasks.md` con un asistente, primero en un modo que no escribe y después tarea por tarea, cerrándola con su criterio. El curso corre «the same discipline run three ways» (R6 §1.5) [E2]: el objetivo no depende de la herramienta.
- *Herramientas, como ejemplo y condicionadas a L-2 (§7):* las del curso son claude.ai, Claude Code y OpenCode (R6 §1.5) [E2]; en Claude Code, «`Shift+Tab` into plan mode puts Claude in read-only» (R6 §1) [E2].
- *Qué no es:* delegar la decisión: «la firma delegada» (`DOC-SDD:L398`) [E2].
- *El costo:* Böckeler halló el flujo completo desproporcionado para un problema chico («a sledgehammer to crack a nut») y mucho markdown para revisar (§8) [E2]. El temario lo enseña como límite.
- *Guías:* «¿Qué parte de lo que generó el asistente es decisión humana firmada y qué parte es inferencia?» (forma de `DOC-SDD:L371`); «¿Este cambio es tan chico que el proceso completo sobra?» (R6 §1.5; Böckeler, §8).
- *Metodología:* **B:** la misma tarea codificada sin asistente, como la deja el documento 07. **C:** la tarea con el asistente, cerrada con su criterio. **Rutina:** ramas de 8 h o menos (`P:indexes/02_PLAN-ANEXOS.md:L280`).

### 3.4 U-N8.4 — Verificar contra la spec y mantenerla viva

- **Foco y escenarios:** C con el documento 05; E1, E2 y E7; contexto C1. **Nivel:** sin fuente (§3.0).
- **Objetivo:** el novel **verifica** una implementación recorriendo los criterios de la spec, **arma** la matriz criterio → prueba, **distingue** un defecto de implementación de uno de especificación y **actualiza** la spec cuando E2 cambia el comportamiento.
- **Prerrequisitos:** U-N8.3; de N5, pruebas unitarias y de integración contra PostGIS, U-N5.2 y U-N5.3; de N3, el contrato OpenAPI, U-N3.2. El núcleo los dejó A CONSTRUIR y los fija la cohesión (`COH` §2.1; temario §5.3.1) [E2].
- **Evaluación:** ejercita los puntos 1, 4 y 6 de la definición de terminado. La matriz no puede tener filas vacías (`DOC-SDD:L386`).

**T-N8.4.1 Verificación de conformidad** (P10; EJ-N8.9, A CONSTRUIR; Bajo L-1: **núcleo** un caso de prueba por criterio y la matriz sin filas vacías; opcional la conformidad del contrato OpenAPI en el pipeline).
- Se revisa contra los criterios y no contra el diff (`DOC-SDD:L342`); al menos un caso de prueba por criterio (`L356`) [E2]. El contrato OpenAPI tiene que coincidir con el declarado y la guía pide «fallar el pipeline ante diferencias no aprobadas» (`L358`) [E2]; requiere la CI del documento 06.
- *Qué no es:* juzgar si el código es bueno: las comprobaciones son «condición necesaria y no suficiente» (`DOC-SDD:L362`) [E2].
- *Guías:* «¿Cada requisito tiene un criterio de aceptación que se pueda convertir en caso de prueba?» (`DOC-SDD:L369`) [E2]; «¿Qué fila de la matriz criterio → prueba quedó vacía?» (`L386`).
- *Metodología:* **B:** criterio de aceptación demostrado ante un compañero (documentos 07 y 05). **C:** la misma demostración, más la matriz criterio → prueba de E1.

**T-N8.4.2 Deriva y arcos de vuelta** (P12; EJ-N8.3, existente y opcional; EJ-N8.9, A CONSTRUIR; Bajo L-1: opcional, incluida la spec viva Spec-Anchored).
- *La regla:* «ningún cambio de comportamiento entra por el código» (`DOC-SDD:L90`) [E2].
- *Los antipatrones:* la especificación de museo y la corrección en el código (`DOC-SDD:L392-L394`).
- *Spec-Anchored como meta del equipo:* coincide con el punto 6 de la definición de terminado, «documentación y registro de avance al día».
- *Qué no es:* el nivel de la spec (T-N8.1.2): la deriva dice qué cambia, no cuánto dura la spec.
- *Guías* (de `DOC-SDD:L372-L373`): «Si la implementación contradice la especificación, ¿cuál se corrige, y quién lo decide?»; «¿La especificación cambió alguna vez desde que empezó el desarrollo?» [E2].
- *Metodología:* **C:** un cambio que entra por la spec cuando E2 reutiliza el tramo de E1 (núcleo N10, §3.5). **B:** no aplica.

**T-N8.4.3 Revisión humana y firma** (P11; EJ-N8.10, A CONSTRUIR; Bajo L-1: opcional).
- El compañero revisa contra la spec (punto 4 de terminado). La falsa completitud: «La forma no acredita cobertura» (`DOC-SDD:L344`) [E2]. *Qué no es:* leer el diff; la guía pide recorrer los criterios (`L342`) [E2].
- *Guías:* «¿Qué parte del dominio le falta a esta spec aunque se lea completa?» (forma de `DOC-SDD:L344`); «¿Qué parte es decisión humana firmada y qué parte es inferencia de un agente?» (`L371`) [E2].
- *Metodología:* **B:** la revisión del compañero que pide la definición de terminado. **C:** la misma revisión, recorriendo los criterios de la spec.

### 3.5 El ciclo adoptado frente a las otras versiones de SDD

El término no está fijado (`TEM07:L49-L52`) [E2]. El temario adopta el del curso del pedido (constitución; luego Research, Specify, Clarify y Build; artefactos `spec.md`, `plan.md`, `tasks.md`; R6 §1.3-§1.4), lo que manda por ser el literal de quien pidió [E4: `001:L34`], y lo completa sin reemplazarlo:
- **Spec Kit:** `/speckit-constitution`, `-specify`, `-plan`, `-tasks`, `-implement`, `-converge`; los mismos artefactos. Clarify no está en esos comandos, y la página remite la aclaración a un «SDD walkthrough» que no se abrió: **SIN VERIFICAR** (https://github.com/github/spec-kit, 2026-12-06).
- **Kiro:** requirements, design, tasks, con `requirements.md`, `design.md`, `tasks.md` (`TEM07:L273-L277`).
- **`DOC-SDD`:** Intención, Especificación, Plan, Tareas, Código y Verificación, con tres arcos de vuelta; su equivalente de Clarify es el arco desde el plan (`DOC-SDD:L70-L105`). Del temario toma los arcos de vuelta y las siete propiedades, rotulados como su «criterio propio» (`L522`).
- **`ISDD`:** nueve pasos, de Definición a Documentación (`ISDD:L210-L220`), sin fuente citada: queda como mapa de contenidos, no como ciclo.
- **Los niveles** vienen de Böckeler.

Los artefactos que adopta el temario son los cuatro que comparten el curso y Spec Kit: constitución, `spec.md`, `plan.md` y `tasks.md`.

**Spec-First o Spec-Anchored para noveles.** El equipo es de tres practicantes (`P:indexes/00_MASTER-INDEX.md:L26`) [E2], y `SDDG:L60` recomienda Spec-Anchored para «Equipo de 2+ personas»; esa tabla remite a panaversity como única referencia (`SDDG:L79`), página que nadie abrió: **SIN VERIFICAR**. Böckeler, en cambio, halla que las herramientas son spec-first en la práctica (§8) [E2]. Se resuelve por etapas, con la recomendación de la misma guía, también **SIN VERIFICAR** por su fuente: «empezar con Spec-First y migrar a Spec-Anchored» (`SDDG:L65`). U-N8.3 practica spec-first por porción y U-N8.4 sostiene la spec viva.

**Dónde va la arquitectura.** Las capas de Clean van en la constitución y en el plan; la spec sólo describe comportamiento (R6 §1.4).

## 4. Ejemplos

### 4.1 Tabla consolidada

| Id | Tema | Tipo · estado | Ruta o descripción | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- |
| EJ-N8.1 | T-N8.1.1, T-N8.1.3, T-N8.2.2, T-N8.3.1 | puntual · existente (texto, sin ejecución que capturar) | `DOC-SDD:L125-L229`: RF-014 en versión inservible y ejecutable, con plan y tareas. Usa PostgreSQL y Blazor, pero el dominio es reserva de salas: se copia el patrón | E7 | Modelo de la spec de E1 |
| EJ-N8.2 | T-N8.2.2 | puntual · existente | `DOC-SDD:L408-L478`: plantilla comentada de spec | E7 | Plantilla de EJ-N8.6 |
| EJ-N8.3 | T-N8.4.2 | puntual · existente, con salida registrada `[Compilado: guion del ensayo del 2026-10-27]` (`TEM07:L189-L205`) | Resolución de trazas contra un SDD en SHA fijo | — | Opcional: trazabilidad en Spec-Anchored |
| EJ-N8.4 | T-N8.1.1 | contraejemplo · existente | `LD/Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/`. Muestra la rama «sin SDD» (`TEM07:L81`) [E2]: documentación trazada al código, no un flujo spec-driven | — | Separa SDD de la documentación generada |
| EJ-N8.5 | T-N8.2.1 | puntual · A CONSTRUIR | Constitución del proyecto vial: stack, capas, código abierto del producto y terminado, todo citado del Plan | E7 | Base de todas las sesiones C |
| EJ-N8.6 | T-N8.2.2 | puntual · A CONSTRUIR | `spec.md` de E1 con IDs, `DEBE`/`NO DEBE`, restricciones negativas y criterios; versiones mala y buena | E1, C4 | Spec de la porción conducida |
| EJ-N8.7 | T-N8.2.3 | puntual · A CONSTRUIR | Registro de una sesión Clarify sobre EJ-N8.6: preguntas de la IA y decisiones firmadas | E1 | Muestra el arco de vuelta antes del plan |
| EJ-N8.8 | T-N8.3.1, T-N8.3.2 | puntual · A CONSTRUIR | `plan.md` y `tasks.md` de E1, por capa y en el orden del Plan, cada tarea con su criterio | E1 | Puente con el documento 01 |
| EJ-N8.9 | T-N8.4.1, T-N8.4.2 | puntual · A CONSTRUIR | Matriz criterio → prueba de E1, y el cambio de E2 que entra por la spec | E1, E2 | Puente con el documento 05 |
| EJ-N8.10 | T-N8.3.2, T-N8.3.3, T-N8.4.3 (U-N8.3, U-N8.4) | integración · A CONSTRUIR | La porción **E1** hecha con B (documento 07) y con C; E2 entra como cambio por la spec (K-NI.1, temario §7). Tabla diferencial de artefactos, tiempos declarados y defectos, que declara el orden de las corridas, porque medir sólo tiempo favorecería a la segunda (temario §7) | E1, E2, E7 | Comparación B/C del caso de estudio (NI; ID-2, con EJ-N1.16) |

Rutas comprobadas con `ls` el 2026-12-06 [E1], con Lab-Documentos @ `19fa5b9`.

**Descartado:** `LD/Guides/IA/IA-Model/Examples/`, que el mapa listaba como ejemplo de este tema. Está vacía [E1: `ls -la`, 2026-12-06].

**Hueco declarado:** T-N8.1.2 no tiene ejemplo asignado; lo resuelve la segunda instancia.

## 5. Evaluación y nivel

**Nivel.** Las cuatro unidades van con «nivel: sin fuente» (§3.0), en espera de L-1. Recomendada (a): el núcleo mínimo de C es esencial como ruta alternativa de la porción conducida y el resto opcional; otras opciones: (b) todo opcional, dentro de las 200 h; (c) todo esencial.

**Evaluación.** Se ancla a la definición de terminado del Plan: «1) criterios de aceptación demostrados ante un compañero; 2) regla en la capa de aplicación con pruebas unitarias; …» (`P:indexes/02_PLAN-ANEXOS.md:L239`) [E2], más la prueba de identificación de N10 §5.5: dada la pregunta identificadora, el novel nombra el concepto y su vecino (criterio de la comisión de N10, sin fuente externa abierta [C]). La línea del Plan no dice que los tutores evalúen con ella; si lo hacen es pregunta abierta (N10 §5.5 y §12). **U-N8.1:** identificación de P1. **U-N8.2:** punto 1 en su parte escrita, con las tres exigencias de `DOC-SDD:L384` (completitud, verificabilidad, estabilidad). **U-N8.3:** puntos 2 y 3. **U-N8.4:** puntos 1, 4 y 6, con la matriz sin filas vacías (`DOC-SDD:L386`).

## 6. Relación con otros temas

**Qué toma.**
- `ARTIFACTs/Temas/01-Arquitectura-Clean-NET-Y-Dependencias.md`: capas y puertos para constitución y plan (U-N1.2 y U-N1.4 a U-N1.6, temario §5.3.1).
- `ARTIFACTs/Temas/03-Web-API-Identidad-Y-Autorizacion.md`: el contrato OpenAPI forma parte de la spec, «no como derivado» (`DOC-SDD:L115`) [E2]; U-N3.2. Flecha N3 → N8, nueva respecto del mapa (`COH` §2.1).
- `ARTIFACTs/Temas/05-Testing-Variantes-Y-Criterios.md`: pruebas unitarias y de integración para la matriz criterio → prueba (U-N5.2, U-N5.3).
- `ARTIFACTs/Temas/06-Entorno-Contenedores-Git-CICD.md`: Git con ramas de 8 h o menos para U-N8.3 (`P:indexes/02_PLAN-ANEXOS.md:L280`; U-N6.1), el entorno fijado de U-N6.3 (P-10) y la CI que exige la conformidad del contrato en el pipeline, opcional en T-N8.4.1 (`DOC-SDD:L358`). Flecha N6 → N8, nueva respecto del mapa (`COH` §2.1).
- `ARTIFACTs/Temas/07-Desarrollo-Tradicional-Scrum.md`: la historia «dado, cuando, entonces» como intención (U-N7.3), la definición de terminado y el contraste de proceso.
- `ARTIFACTs/Temas/10-Metodo-Preguntas-Forma-Y-Produccion.md`: plantilla, ficha, marcas y nivel.

**Qué entrega.**
- Al caso de estudio (NI), EJ-N8.10, la comparación B/C sobre el caso conducido.
- A `ARTIFACTs/Temas/05-Testing-Variantes-Y-Criterios.md`, los criterios de la spec como fuente de casos de prueba; el criterio de aceptación lo escribe N7, N5 lo vuelve caso y este tema lo usa en la spec (`COH` §5, S-14). Además, la parte de verificación de la spec de U-N5.8 sigue el nivel de este tema, sin fuente (K-I.4; temario §4.3).
- A `ARTIFACTs/Temas/06-Entorno-Contenedores-Git-CICD.md`, las tareas de U-N8.3 que se vuelven ramas en U-N6.1 (flecha N8 → N6, `COH` §2.1).
- A `ARTIFACTs/Temas/07-Desarrollo-Tradicional-Scrum.md`, el contraste historia frente a spec (C1).

## 7. Insumos para la segunda instancia

Orden de producción: (1) U-N8.2 con EJ-N8.5 y EJ-N8.6, sobre la historia de E1 (documento 07), las capas (01) y la decisión L-2; (2) U-N8.3 con EJ-N8.8 y una tarea implementada con salida capturada (compuerta G2); (3) U-N8.4 con EJ-N8.9, sobre las pruebas del documento 05; (4) EJ-N8.10, integración B/C, con el caso de estudio (NI); (5) U-N8.1 y EJ-N8.7.

**Decisiones pendientes de quien pidió.**
- **L-1, alcance:** ¿qué nivel tiene el foco C? Recomendada (a). Sin respuesta no se asienta (fila de alcance).
- **L-2, autoridad:** ¿el marco del trabajo (PPS o nota *ad honorem*) permite asistentes de IA, y con qué datos? Ninguna fuente lo dice: el «código abierto, sin excepciones» abarca «lenguaje, marco de trabajo y librería de mapa» (`P:indexes/01_PLAN-CUERPO.md:L221`), no las herramientas. Recomendada: se permiten, sin datos reales de SigmaVial (`S:README.md:L72`, R1 §7) ni del organismo; confirman los tutores. Sin respuesta, C usa sólo datos ILUSTRATIVOS.

## 8. Fuentes y diferencias con el artefacto

### 8.1 Abreviaturas y rutas

Raíz `/vm_ext/workspaces/workspace-dev`; `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`; `LD/` = `LAB/Lab-Documentos/Lab-Documentos/`; `IN/` = `CT/INPUTs/`; `IDEA/` = `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/`.
- `P:` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/` (índices `00_MASTER-INDEX.md`, `01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md`); `S:` = la `ia-db/` de SigmaVial, `GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/`.
- `R1`, `R4`, `R6` = fichas de relevamiento `CT/OUTPUTs/Bitacoras/Relevamiento/R1-*.md` a `R6-*.md`; `001`, `002` = el pedido y su providencia, en `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/`; `COH` = `CT/OUTPUTs/Bitacoras/00-Cohesion-Global.md`; «temario» = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` 1.3.
- Los núcleos (`01-…`, `07-…`, N10 y el mapa `00-Nucleos-Y-Cohesion.md`) están en `CT/OUTPUTs/Bitacoras/Nucleos/` y `CT/OUTPUTs/Bitacoras/`; las líneas de `01-…` y `07-…` son las de su versión 1.1, comprobadas con `grep -n` el 2026-12-06.
- `DOC-SDD` = `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/Spec-Driven-Development.md`.
- `TEM07` = `LD/Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/TEM-07-Marco-SDD.md`.
- `SDDG` = `LD/Guides/IA/SDD-Guide/Spec-Driven Development-SDD.md`. `ISDD` = `IN/Temario-SDD-En-Dot.NET.md`.

### 8.2 Fuentes externas

- https://github.com/github/spec-kit, consultada 2026-12-06: comandos del ciclo y definición «Define what to build and why…».
- https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html (Böckeler, 2025), consultada 2026-12-06: «All SDD approaches and definitions I've found are spec-first»; «like using a sledgehammer to crack a nut».

Investigación propia: dos aperturas web, ninguna búsqueda; citas del extractor, sin cotejo con el HTML.

### 8.3 Diferencias entre el núcleo y el artefacto

El artefacto manda por ser posterior y verificado. (1) El núcleo llama K-N8.1 y K-N8.2 a las decisiones de nivel y de asistentes; el artefacto conserva «K-N8.1» como columna de su tabla de temas (§5.3.1) y las eleva a quien pidió como preguntas L-1 y L-2 (§10), que se usan aquí. (2) Que Spec Kit tenga Clarify: el artefacto lo fija SIN VERIFICAR y así se mantiene. (3) Las flechas Web API → SDD y Entorno → SDD, que el núcleo declaraba como diferencia con el mapa, ya constan (§6). (4) Los prerrequisitos de N5, N6 y N3 que el núcleo dejó A CONSTRUIR los fija la cohesión (§3.3 y §3.4). (5) La comparación B/C se hace sobre E1, y E2 entra como cambio por la spec (K-NI.1; EJ-N8.10). (6) Las líneas que el núcleo daba para `07-…` (L163, L182, L199, L209) y `01-…` (L121, L152, L167, L183) ya no apuntan a esas unidades; se usan las actuales.
