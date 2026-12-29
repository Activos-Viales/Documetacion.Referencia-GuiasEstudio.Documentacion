| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N8 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera (L1-L16); §3.2 «Convenciones que no se rompen» y §3.3 «Filtros de juicio» (L265-L295); el índice completo con `grep -n '^#'`. `Rule-Escalas-De-Juicio` §3.3: las clases E1–E4 y C tal como las transcribe la carta 010, regla 9 (del archivo leí sólo el índice). Base: IA.Knowledge.Base @ 4947314 (`git log -1`, 2026-12-06) |
| Lo que cargué de ellas | Clase de ancla en todo hallazgo; un `C` sólo funda una pregunta; una ausencia sólo con E1; «comportamiento no es restricción». Niveles P0–P3 de `002` §4 |
| Forma aplicada | `N10` §4 «Plantilla del tema» y §5 «Forma de cada tema en el temario», leídas antes de escribir |

# N8 — Desarrollo asistido por IA con Spec-Driven Development

## Índice

0. [Convención de anclas](#0-convención-de-anclas)
1. [Propósito y alcance del núcleo](#1-propósito-y-alcance-del-núcleo)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas)
4. [Plan de unidades](#4-plan-de-unidades)
5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos)
6. [Dependencias](#6-dependencias)
7. [Contradicciones asignadas](#7-contradicciones-asignadas)
8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia)
9. [Fuentes](#9-fuentes)
10. [Lo que revisé y está bien](#10-lo-que-revisé-y-está-bien)
11. [Control de cambios](#11-control-de-cambios)

## 0. Convención de anclas

Raíz: `/vm_ext/workspaces/workspace-dev`. Se usan los prefijos del mapa (`00-Nucleos-Y-Cohesion.md` §0: `CT/`, `IN/`, `LD/`, `P:`, `KB/`, `001`, `002`) y cinco abreviaturas propias:

| Abreviatura | Ruta desde la raíz |
| --- | --- |
| `DOC-SDD` | `LAB/Lab-Documentos/Lab-Documentos/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/Spec-Driven-Development.md` (`vigente`, `ia-assisted`, L1-L12) |
| `TEM07` | `LAB/Lab-Documentos/Lab-Documentos/Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/TEM-07-Marco-SDD.md` (`borrador`) |
| `SDDG` | `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/SDD-Guide/Spec-Driven Development-SDD.md` (importada) |
| `ISDD` | `IN/Temario-SDD-En-Dot.NET.md` |
| `N10` | `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md` |

Lab-Documentos @ `19fa5b9` (`git log -1`). Rutas de ejemplo comprobadas con `ls` el 2026-12-06. Los documentos de otros núcleos (`01-…`, `07-…`) y el mapa (`00-Nucleos-Y-Cohesion.md`) se citan por su nombre de archivo: están en `CT/OUTPUTs/Bitacoras/Nucleos/` y en `CT/OUTPUTs/Bitacoras/`.

## 1. Propósito y alcance del núcleo

### 1.1 Foco y relación con los tres focos

N8 es el foco C del pedido: «Desarrollo de software asistidos por IA, usando Spec-Driven Development (SDD) … y desarrollo del estandar de arquitectura .NET bajo esta metologias» (`001:L34`) [E2]. La última frase fija el sentido del núcleo. SDD no es una arquitectura nueva: es **otro proceso para construir la misma arquitectura Clean** de N1 (foco A). Por eso se contrasta con el proceso tradicional de N7 (foco B). La diferencia entre B y C es el contexto C1 del marco común (`00-Nucleos-Y-Cohesion.md` §1.2).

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

Las coincidencias del `README.md`, de `00` y de `04` describen la ia-db, no el proyecto. N8 no cubre una capacidad exclusiva: **ejercita con otro proceso** capacidades que el Plan exige (R1 §3):
- **Ítem 12:** historias con criterios «dado, cuando, entonces» y ADR (`P:indexes/01_PLAN-CUERPO.md:L338`). Son la entrada y los criterios de aceptación de una spec.
- **Ítem 1:** reglas de negocio «probadas sin base ni pantalla» (`P:indexes/01_PLAN-CUERPO.md:L230`). Son el destino de las tareas.
- **Ítem 3:** «cada caso de uso se expone y se prueba antes de su pantalla» (`P:indexes/01_PLAN-CUERPO.md:L232`). Es el orden de las tareas.
- **Ítems 10 y 11:** pruebas y revisión por un compañero. Son la verificación contra la spec.
- **Definición de terminado:** sus seis puntos (`P:indexes/02_PLAN-ANEXOS.md:L239`) dan el criterio de evaluación de §4.

### 1.3 Escenarios, contextos y actores

- **Escenarios:**
  - **E7** «Del problema a las tareas del equipo» es el escenario propio: la spec y sus tareas son la versión C de ese recorrido.
  - **E1** (alta de un tramo con superficie) y **E2** (alta de un bacheo) son la porción conducida que se especifica, como fija el caso común de `N10` §3.5.
- **Contextos:**
  - **C1** (método B o C) es el contexto que define al núcleo.
  - **C4** (la superficie, único contexto que cambia el cálculo) es el caso que la spec de E1 tiene que volver explícito.
- **Actores:**
  - el **lector** novel, perfiles A, B y C (R1 §2);
  - el **compañero revisor**, que verifica contra la spec (punto 4 de la definición de terminado);
  - el **asistente de IA**, que es ejecutor y no tiene autoridad: «`ACT-10` no tiene autoridad, y SDD no se la otorga» (`DOC-SDD:L56`) [E2].

### 1.4 Qué queda fuera

| Fuera | Motivo y ancla |
| --- | --- |
| La capa de IA dentro de la aplicación (`IChatClient`, RAG, MCP) | No es desarrollo asistido. La idea la deja fuera de versión: «Capacidades futuras, fuera de esta versión: una capa de IA…» (`IDEA/Idea-Inicial-Ejemplo-Integrador.md:L92`) [E2]. Frontera declarada por el segmentador (`00-Nucleos-Y-Cohesion.md` §2, N8) |
| Sistemas multiagente, orquestación y agentes especializados por capa (`ISDD:L305-L391`, `L499-L510`) | K19 (§7.2): el Plan no los necesita y las fuentes desaconsejan el proceso completo en cambios chicos |
| Fundamentos de modelos de lenguaje (`LD/Guides/IA/IA-Model/`) | Son de otro tema (transformers, preentrenamiento, RAG; lo muestran los nombres de archivo con `ls`). Su carpeta `Examples/` está vacía [E1: `ls -la`] |
| El framework propio `IA/SDD/IA.SDD` (@ `bac7e48`) | Existe [E1: `ls`] y ninguna ficha lo relevó; opera por producto, con orquestador y doce categorías (`IA/SDD/IA.SDD/README.md:L5`, `L82`). SIN VERIFICAR para noveles: lectura opcional |
| Spec-as-Source | El curso del pedido advierte que es la que menos evidencia de campo tiene (R6 §1.3) [E2] |

## 2. Voces de la comisión

Voces del mapa para N8 más la ad hoc V-SDD (folio 003 §3).

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-SDD | El contraste de versiones (§7.1), Spec Kit y Böckeler leídos hoy, y las siete propiedades (`DOC-SDD:L109-L123`) | Que el temario adopte el curso del pedido como única fuente: no cita fuentes primarias (R6, H1) |
| V-NET | Plan y tareas sobre las capas de N1, en el orden del Plan: regla, API, pantalla | Que la spec nombre clases o carpetas: es el antipatrón «la especificación que diseña» (`DOC-SDD:L400`) |
| V-AGI | El contraste con N7: SDD «no es cascada disfrazada» (`DOC-SDD:L48`), y la spec se escribe por porción, igual que una historia | Que la spec se presente como reemplazo de la historia. La historia del Plan (T2) es la intención; la spec la vuelve verificable |
| V-ACA | El nivel para noveles y la forma de `N10` | Que se enseñe atado a una herramienta propietaria. El curso del pedido corre «the same discipline run three ways» (R6 §1.5) |
| V-QA | Un caso de prueba por criterio y conformidad del contrato OpenAPI (`DOC-SDD:L350-L362`) | Que «verificar» se reduzca a leer el diff. La guía pide recorrer los criterios (`DOC-SDD:L342`) |

**Desacuerdos y resolución:**

1. **Qué ciclo adoptar** (V-SDD frente a V-ACA). V-SDD proponía Spec Kit como columna, por ser la fuente primaria y versionada. V-ACA sostenía que el pedido nombra panaversity. Se resolvió con una columna y una tabla de equivalencias (§7.1). Lo que manda es el literal de quien pidió (`001:L34`) [E4], y las demás fuentes lo completan sin reemplazarlo.
2. **Spec-First o Spec-Anchored para noveles** (V-QA frente a V-SDD). El equipo es de tres practicantes (`P:indexes/00_MASTER-INDEX.md:L26`) [E2], y `SDDG:L60` recomienda Spec-Anchored para «Equipo de 2+ personas». Esa tabla es de SDDG, que remite a panaversity como única referencia (`SDDG:L79`), página que nadie abrió: SIN VERIFICAR. Böckeler, en cambio, halla que las herramientas son spec-first en la práctica (URL en §9) [E2]. Se resolvió por etapas, con la recomendación de la misma guía, también SIN VERIFICAR por su fuente: «empezar con Spec-First y migrar a Spec-Anchored» (`SDDG:L65`). U-N8.3 practica spec-first por porción, y U-N8.4 sostiene la spec viva.
3. **Dónde va la arquitectura** (V-NET frente a V-SDD). Las capas de Clean van en la constitución y en el plan; la spec sólo describe comportamiento (R6 §1.4).

## 3. Mapa conceptual y cadena de preguntas

### 3.1 Mapa conceptual

```mermaid
flowchart TD
  H["Intención: historia de T2 (N7)<br/>E1 alta de tramo"] --> R[Research]
  K["Constitución<br/>CLAUDE.md / AGENTS.md:<br/>stack, capas, terminado"] -.rige.-> R & S & PL & IM
  R --> S["Specify: spec.md<br/>qué y por qué"]
  S --> CL["Clarify<br/>la IA pregunta"]
  CL -->|respuestas| S
  S --> PL["plan.md<br/>enfoque técnico sobre Clean (N1)"]
  PL --> T["tasks.md<br/>ordenadas, tildables,<br/>cada una con su CA"]
  T --> IM["Implementación con asistente<br/>(primero en un modo que no escribe)"]
  IM --> V["Verificación contra la spec<br/>CA → prueba (N5)"]
  V -->|defecto de implementación| IM
  V -->|la spec estaba mal| S
  PL -->|ambigüedad| S
  V --> D["Terminado del Plan<br/>02_PLAN-ANEXOS:L239"]
  N["Niveles: Spec-First → Spec-Anchored<br/>(Spec-as-Source, fuera)"] -.-> S
```

La columna es el ciclo del curso del pedido: «one foundation (the constitution) and four phases (Research → Specify → Clarify → Build)» (R6 §1) [E2]; Build se abre en plan, tareas, implementación y verificación (R6 §1.3). Los arcos de vuelta son de `DOC-SDD:L70-L88` [E2].

### 3.2 Cadena de preguntas

La cadena va de lo general a lo particular, a la manera del mapa-simple (`N10` §3.1). Cada respuesta produce el artefacto que necesita la pregunta siguiente (`N10` §3.6, punto 1). Cada tema de §4 tiene una sola identificadora, y cada identificadora un solo concepto. La columna «Vecino» es el concepto que el novel confundiría y que el tema descarta en su «qué no es» (`N10` §3.2, condición 2).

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
| P10 | ¿Cómo sé que lo que produjo el asistente hace lo que la spec pide? | Verificación de conformidad (T-N8.4.1) | Juzgar si el código es bueno | Matriz CA → prueba | P11 |
| P11 | ¿Quién responde por lo que entra, y contra qué lo revisa? | Revisión humana y firma (T-N8.4.3) | Leer el diff | Revisión firmada contra la spec | P12 |
| P12 | ¿Qué pasa con la spec cuando el código descubre un caso que nadie previó? | Deriva y arcos de vuelta (T-N8.4.2) | La corrección en el código | Spec actualizada, con su motivo | P13 |
| P13 | ¿Cuánto tiene que vivir esta spec después de la tarea, según quiénes la van a mantener? | Niveles de spec (T-N8.1.2) | La deriva, que dice qué cambia y no cuánto dura | Nivel elegido para la porción, con su motivo | P5 (siguiente porción) |

## 4. Plan de unidades

Las fichas siguen `N10` §5.1 y §5.2: cada unidad declara foco, objetivo, prerrequisitos por ID, evaluación y nivel, y cada tema lleva sus contenidos, su pregunta identificadora (§3.2), al menos dos preguntas guía, su metodología, sus ejemplos y su marca bajo la condición de §4.0. El nivel se razona una sola vez, en §4.0.

### 4.0 Nivel de las unidades de N8

- **Regla de `N10` §5.4:** la tabla de niveles mide contra el Plan, y «un tema que no se puede ubicar en esta tabla va con "nivel: sin fuente" y lo decide la integración» [E2].
- **Hecho 1:** el Plan no nombra desarrollo asistido ni SDD [E1, §1.2].
- **Hecho 2:** F5 es **requisito** del pedido y hace de C uno de los «tres focos principales» (`002` §1, F5; `001:L27`, `L34`) [E4]. Romper los tres focos es P0 (`002` §4).
- **Consecuencia:** C es exactamente el caso que la tabla no ubica: lo exige el pedido y el Plan no lo nombra. Las cuatro unidades van con **nivel: sin fuente**, en el eje de las 60 h de compromiso y las 200 h de techo por practicante (`P:indexes/00_MASTER-INDEX.md:L44-L45`) [E2]. Lo decide la integración (K-N8.1, §7.3).

**Propuesta a K-N8.1: núcleo mínimo de C.** Es la solución más chica que cumple F5: si la integración decide que C es una ruta alternativa de C1 para la porción conducida, entran como esenciales, para quien la tome, sólo dos temas:
- la spec de E1 (T-N8.2.2, en su parte núcleo);
- la verificación contra la spec (T-N8.4.1, en su parte núcleo).

Cada tema de §4 lleva la marca **«Bajo K-N8.1»**: *núcleo* si entra en ese mínimo, *opcional* si no. Lo avanzado queda opcional aun dentro de un tema núcleo (`N10` §5.4: «un tema difícil y esencial se parte en más pasos»): las siete propiedades completas con `RFC 2119`, la conformidad del contrato OpenAPI en el pipeline y la spec viva Spec-Anchored.

```mermaid
flowchart LR
  K[K-N8.1<br/>decide la integración] -->|C es ruta de C1| M[Núcleo mínimo:<br/>T-N8.2.2 spec de E1<br/>T-N8.4.1 verificación]
  K -->|no| O[Las cuatro unidades<br/>nivel: sin fuente]
  M --> R[El resto de N8<br/>opcional]
```

### 4.1 U-N8.1 — Qué es SDD y por qué existe

- **Foco y escenarios:** C; E7; contexto C1.
- **Objetivo:** el novel **explica** con sus palabras en qué se diferencia SDD del pedido suelto a un asistente, de la cascada y de la documentación generada desde el código, y **elige** el nivel de spec para una porción del proyecto, justificándolo.
- **Prerrequisitos:**
  - U-N7.3 «Épicas, descubrimiento e historias con criterios de aceptación» y U-N7.4 «De la historia a la tarea técnica» (`07-Desarrollo-Tradicional-Scrum.md:L163`, `L182`), porque SDD se explica por contraste;
  - U-N7.5, por su tema T-N7.5.3 «Incremento y terminado» (`07-Desarrollo-Tradicional-Scrum.md:L199`, `L209`);
  - U-N1.2 «La regla de dependencia y la arquitectura Clean» (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L121`), al menos su objetivo.
- **Temas:**
  - **T-N8.1.1 SDD y sus vecinos.**
    - *Qué es:* una forma de construir en la que «la especificación es el artefacto primario y versionado», y la implementación «se verifica contra la propia especificación» (`DOC-SDD:L32`) [E2]. El curso del pedido lo dice así: «the spec is the source of truth, and code is a build output» (R6 §1) [E2].
    - *Problema que resuelve:* la generación sin trazabilidad. Con un pedido suelto, el código «funciona y nadie puede auditar» (`DOC-SDD:L42`) [E2].
    - *Qué no es:* cascada (`DOC-SDD:L48`); generación desde un prompt suelto (`L50`); un formato o una herramienta: «No hay estándar de especificación para agentes» (`L54`); el fin de la revisión humana (`L56`) [E2]. Tampoco son las pruebas: cada caso de prueba se deriva de un criterio de la spec (`DOC-SDD:L356`) [E2]. La tabla de confusiones está en `DOC-SDD:L58-L68`.
    - *Identificadora:* P1.
    - *Guías:* «¿Qué le falta a este pedido para que dos ejecuciones no den comportamientos distintos?» (forma de `DOC-SDD:L50`); «¿Cuándo no aplica?» (`N10` §4, sección 5): en cambios triviales, que el curso desaconseja hacer con el proceso completo (R6 §1.5) [E2].
    - *Metodología:* **B:** se parte de la historia de N7 y se discute qué decide el desarrollador al codificar sin spec. **C:** la misma historia, más la tabla de confusiones.
    - *Ejemplos:* EJ-N8.1, existente; EJ-N8.4, existente como contraejemplo (§5).
    - *Bajo K-N8.1:* opcional.
  - **T-N8.1.2 Los tres niveles.**
    - *Qué es:* Spec-First, Spec-Anchored y Spec-as-Source. Los sostienen dos líneas independientes: Böckeler (URL en §9) y el curso del pedido (R6 §1.3) [E2]. `SDDG:L7-L51` los repite, pero su única referencia es panaversity (`SDDG:L79`): no es una tercera fuente.
    - *Cuándo elegir cada uno:* la tabla de decisión `SDDG:L55-L63` es de SDDG, que remite a panaversity; SIN VERIFICAR. Se enseña con ese rótulo.
    - *Lo que dice la evidencia:* según Böckeler, todos los enfoques que encontró son spec-first, y no todos aspiran a más (§9) [E2].
    - *Qué no es:* la deriva (T-N8.4.2), que dice qué cambia en la spec, no cuánto tiene que durar.
    - *Identificadora:* P13.
    - *Guías:* «¿La especificación cambió alguna vez desde que empezó el desarrollo? Si no, ¿alguien la está usando?» (`DOC-SDD:L373`) [E2]; «¿Qué herramienta de las que promete más que spec-first lo muestra en la práctica?» (desde el hallazgo de Böckeler, §9).
    - *Metodología:* **actividad:** clasificar pedidos sobre E1 y E2 como prompting, spec-first o spec-anchored (se escriben en la segunda instancia).
    - *Ejemplos:* ninguno asignado en §5. Hueco declarado para la segunda instancia.
    - *Bajo K-N8.1:* opcional.
  - **T-N8.1.3 El ciclo que adopta el temario.**
    - *Qué es:* la constitución y las fases del curso del pedido, con su tabla de equivalencias con las otras versiones (§7.1) y los arcos de vuelta de `DOC-SDD:L70-L88`.
    - *Por qué hace falta fijarlo:* el término no está fijado: lo dice `TEM07:L49-L52` [E2], y que Thoughtworks lo ubicó en «Assess», su `Referencias.md:L131`.
    - *Qué no es:* cascada; SDD trabaja con una spec «suficiente para la próxima porción de trabajo» (`DOC-SDD:L48`) [E2].
    - *Identificadora:* P2.
    - *Guías:* «¿Qué fase de este ciclo no tiene equivalente en Spec Kit o en Kiro?» (§7.1); «Si el plan descubre una ambigüedad, ¿a qué artefacto vuelve el trabajo?» (`DOC-SDD:L219-L222`).
    - *Metodología:* **B:** el recorrido de N7, de la historia a las tareas (E7). **C:** ubicar cada artefacto de EJ-N8.1 en su fase del ciclo y marcar los arcos de vuelta.
    - *Ejemplos:* EJ-N8.1, existente.
    - *Bajo K-N8.1:* opcional.
- **Evaluación:** la prueba de identificación de `N10` §5.5: dada la pregunta P1, el novel nombra «especificación» y su vecino, «prompt suelto». No ejercita todavía puntos de la definición de terminado.
- **Nivel:** sin fuente (§4.0).

### 4.2 U-N8.2 — Constitución y especificación

- **Foco y escenarios:** C; E7, E1; contextos C1 y C4.
- **Objetivo:** el novel **escribe** la constitución del proyecto vial y **especifica** la porción E1 en un `spec.md` que cumple las siete propiedades de una spec apta, y **corre** una sesión Clarify sobre ella.
- **Prerrequisitos:**
  - U-N8.1;
  - U-N7.3, por la historia «dado, cuando, entonces» de E1 (`07-Desarrollo-Tradicional-Scrum.md:L163`; `P:indexes/01_PLAN-CUERPO.md:L338`);
  - U-N1.2 y U-N1.6, por el stack y las capas (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L121`, `L183`; `P:indexes/01_PLAN-CUERPO.md:L229-L237`).
- **Temas:**
  - **T-N8.2.1 Constitución.**
    - *Qué es:* las reglas persistentes; en los agentes, `CLAUDE.md` o `AGENTS.md` (R6 §1.4) [E2].
    - *Problema que resuelve:* el contexto implícito. «El agente no tiene patrón habitual; tiene el texto que recibió» (`DOC-SDD:L402`) [E2].
    - *Qué no es:* la spec de una funcionalidad. La constitución vale para todas.
    - *Contenido en este proyecto:* el stack fijo, la regla de código abierto del producto (`P:indexes/01_PLAN-CUERPO.md:L221`), las capas y la definición de terminado (`P:indexes/02_PLAN-ANEXOS.md:L239`), todo citado y no reescrito.
    - *Identificadora:* P3.
    - *Guías:* «¿Qué regla de esta constitución está citada del Plan y cuál se redactó sin fuente?»; «¿Qué dice la constitución donde un pedido diría "seguir el patrón habitual del proyecto"?» (forma de `DOC-SDD:L402`).
    - *Metodología:* **C:** escribir la constitución del proyecto vial citando el Plan. **B:** no aplica.
    - *Ejemplos:* EJ-N8.5, A CONSTRUIR.
    - *Bajo K-N8.1:* opcional.
  - **T-N8.2.2 Research y Specify.**
    - *Research:* entender antes de especificar (R6 §1.3) [E2]. *Qué no es:* el relevamiento funcional y técnico del proceso actual, que es la tarea 1 del Plan (`P:indexes/01_PLAN-CUERPO.md:L319`) [E2]; Research junta lo que hace falta saber para escribir la spec de una porción.
    - *Specify:* escribir «el qué y el porqué, nunca el cómo» (R6 §1.3) [E2]. *Qué no es:* el diseño de la implementación, el antipatrón «la especificación que diseña» (`DOC-SDD:L400`) [E2].
    - *Las siete propiedades* (`DOC-SDD:L109-L123`): identificadores estables, criterios verificables, contratos explícitos, ausencia de ambigüedad con `RFC 2119`, contexto autocontenido, restricciones negativas y trazabilidad [E2]. La guía las declara «criterio propio», sin fuente normativa (`DOC-SDD:L522`). El temario las enseña con ese rótulo.
    - *Identificadoras:* P4 (Research) y P5 (Especificación).
    - *Guías* (de `DOC-SDD:L368-L376`): «¿Un agente sin conocimiento previo del proyecto podría implementar esto sin preguntar?»; «¿Está escrito lo que el sistema **no** debe hacer?»; «¿Estoy especificando comportamiento observable o diseñando la implementación de otro?» [E2].
    - *Metodología:* **B:** la historia de E1 con sus criterios, tal como la deja T2 de N7. **C:** las notas de Research con su fuente (el catálogo v1 y las reglas de T2 que llenan los huecos del ejemplo trabajado) y la misma historia convertida en `spec.md` con IDs, `DEBE`/`NO DEBE`, restricciones negativas y criterios. **Actividad:** escribir la versión inservible y la ejecutable, como el contraste de `DOC-SDD:L125-L194`, pero sobre E1.
    - *Ejemplos:* EJ-N8.1 y EJ-N8.2, existentes; EJ-N8.6, A CONSTRUIR.
    - *Bajo K-N8.1:* **núcleo** la spec de E1 con el qué y el porqué, IDs y criterios verificables; opcional las siete propiedades completas con `RFC 2119`.
  - **T-N8.2.3 Clarify.**
    - *Qué es:* una entrevista en la que la IA pregunta.
    - *Por qué importa:* el curso la llama «the highest-value, most-skipped step» (R6 §1) [E2].
    - *Qué no es:* una revisión del código. Ocurre antes del plan.
    - *Identificadora:* P6.
    - *Guías* (de `DOC-SDD:L369`, `L371`): «¿Cada requisito tiene un criterio de aceptación que se pueda convertir en caso de prueba?»; «¿Qué parte de esta especificación es decisión humana firmada y qué parte es inferencia de un agente? ¿Se distingue leyendo?» [E2].
    - *Metodología:* **C:** correr una sesión Clarify sobre la spec de E1 y registrar las preguntas de la IA y las decisiones firmadas. **B:** no aplica.
    - *Ejemplos:* EJ-N8.7, A CONSTRUIR.
    - *Bajo K-N8.1:* opcional.
- **Evaluación:**
  - Ejercita el punto 1 de la definición de terminado (criterios de aceptación demostrados ante un compañero) en su parte escrita: cada criterio tiene que poder volverse una prueba (`DOC-SDD:L384`).
  - Se suma la prueba de las tres exigencias de `DOC-SDD:L384`: completitud, verificabilidad y estabilidad.
- **Nivel:** sin fuente (§4.0).

**Ejemplo trabajado — ILUSTRATIVO.** No sale de ninguna fuente ni de una ejecución. Muestra la forma, no reglas del dominio: los huecos `<…>` se llenan con el catálogo v1 y las reglas de T2, porque inventarlas violaría F19.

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

### 4.3 U-N8.3 — Del plan al código sobre la arquitectura Clean

- **Foco y escenarios:** C sobre A; E1 y después E2; contexto C1.
- **Objetivo:** el novel **deriva** `plan.md` y `tasks.md` de la spec de E1, **ordena** las tareas por capa según el Plan e **implementa** una tarea con un asistente, primero en un modo que no escribe, cerrándola con su criterio de aceptación.
- **Prerrequisitos:**
  - U-N8.2;
  - de N1: U-N1.4 «Domain», U-N1.5 «Application» y U-N1.6, que arma un proyecto por capa (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L152`, `L167`, `L183`);
  - de N5: pruebas unitarias. ID A CONSTRUIR: sale de la WF2b (`00-Nucleos-Y-Cohesion.md` §3);
  - de N6: Git, con ramas cortas. ID A CONSTRUIR: sale de la WF2b.
- **Temas:**
  - **T-N8.3.1 Plan.**
    - *Qué es:* «the technical approach for this spec, given our existing stack» (R6 §1) [E2].
    - *Problema que resuelve:* las decisiones estructurales que tomaría el generador sin registro (`DOC-SDD:L100`).
    - *Qué no es:* una copia de la spec. «El plan no repite la especificación» (`DOC-SDD:L198`) [E2].
    - *Su valor:* detecta ambigüedad. La guía muestra un plan que sube una ambigüedad a la spec antes de implementar (`DOC-SDD:L219-L222`) [E2].
    - *Identificadora:* P7.
    - *Guías:* «¿Qué contexto adicional necesita el agente, y está declarado en `traces`?» (`DOC-SDD:L375`) [E2]; «¿Qué decisión del plan no está firmada por una persona?».
    - *Metodología:* **C:** derivar `plan.md` de la spec de E1 y subir a la spec la ambigüedad que aparezca. **B:** no aplica.
    - *Ejemplos:* EJ-N8.1 (plan de RF-014), existente; EJ-N8.8, A CONSTRUIR.
    - *Bajo K-N8.1:* opcional.
  - **T-N8.3.2 Tareas.**
    - *Qué es:* «an ordered, checkable task list» (R6 §1) [E2]. Cada tarea declara qué criterio la cierra (`DOC-SDD:L224`).
    - *En este proyecto, el orden lo da el Plan:* regla con pruebas, después API, después pantalla (`P:indexes/01_PLAN-CUERPO.md:L232`; terminado, puntos 2 y 3).
    - *Qué no es:* una tarea cuya terminación depende de la opinión: «Una tarea sin criterio asociado» (`DOC-SDD:L224`) [E2].
    - *Identificadora:* P8.
    - *Guías:* «¿Qué criterio de aceptación cierra esta tarea?» (`DOC-SDD:L224`); «¿El orden respeta regla, API y pantalla, como pide el Plan?» (`P:indexes/01_PLAN-CUERPO.md:L232`).
    - *Metodología:* **B:** de la historia a las tareas del sprint (N7, E7). **C:** de la spec y el plan a `tasks.md`. **Actividad de contraste:** las dos listas de tareas, lado a lado, para la misma porción (EJ-N8.10).
    - *Ejemplos:* EJ-N8.8 y EJ-N8.10, A CONSTRUIR.
    - *Bajo K-N8.1:* opcional.
  - **T-N8.3.3 Implementar con un asistente.**
    - *Qué es:* ejecutar una tarea de `tasks.md` con un asistente, primero en un modo que no escribe y después tarea por tarea, cerrándola con su criterio. El curso corre «the same discipline run three ways» (R6 §1.5) [E2]: el objetivo no depende de la herramienta.
    - *Herramientas, como ejemplo y condicionadas a K-N8.2 (§7.3):* las del curso son claude.ai, Claude Code y OpenCode (R6 §1.5) [E2]. En Claude Code, «`Shift+Tab` into plan mode puts Claude in read-only» (R6 §1) [E2].
    - *Qué no es:* delegar la decisión: «la firma delegada» (`DOC-SDD:L398`) [E2].
    - *El costo:* Böckeler halló el flujo completo desproporcionado para un problema chico («a sledgehammer to crack a nut») y mucho markdown para revisar (§9) [E2]. El temario lo enseña como límite.
    - *Identificadora:* P9.
    - *Guías:* «¿Qué parte de lo que generó el asistente es decisión humana firmada y qué parte es inferencia?» (forma de `DOC-SDD:L371`); «¿Este cambio es tan chico que el proceso completo sobra?» (R6 §1.5; Böckeler, §9).
    - *Metodología:* **B:** la misma tarea codificada sin asistente, como la deja N7. **C:** la tarea con el asistente, cerrada con su criterio. **Rutina:** la del Plan, ramas de 8 h o menos (`P:indexes/02_PLAN-ANEXOS.md:L280`).
    - *Ejemplos:* EJ-N8.10, A CONSTRUIR.
    - *Bajo K-N8.1:* opcional.
- **Evaluación:** ejercita los puntos 2 (regla en la capa de aplicación con pruebas unitarias) y 3 (expuesta en la API antes de la pantalla) de la definición de terminado.
- **Nivel:** sin fuente (§4.0).

### 4.4 U-N8.4 — Verificar contra la spec y mantenerla viva

- **Foco y escenarios:** C con N5; E1, E2 y E7; contexto C1.
- **Objetivo:** el novel **verifica** una implementación recorriendo los criterios de la spec, **arma** la matriz criterio → prueba, **distingue** un defecto de implementación de uno de especificación y **actualiza** la spec cuando E2 cambia el comportamiento.
- **Prerrequisitos:**
  - U-N8.3;
  - de N5: prueba de integración contra PostGIS. ID A CONSTRUIR: sale de la WF2b (`00-Nucleos-Y-Cohesion.md` §3);
  - de N3: el contrato OpenAPI. ID A CONSTRUIR: sale de la WF2b.
- **Temas:**
  - **T-N8.4.1 Verificación de conformidad.**
    - Se revisa contra los criterios y no contra el diff (`DOC-SDD:L342`) [E2].
    - Debe haber al menos un caso de prueba por criterio (`DOC-SDD:L356`) [E2].
    - El contrato OpenAPI tiene que coincidir con el declarado, y la guía pide «fallar el pipeline ante diferencias no aprobadas» (`DOC-SDD:L358`) [E2]. Requiere la CI de N6.
    - *Qué no es:* juzgar si el código es bueno. Las comprobaciones son «condición necesaria y no suficiente» (`DOC-SDD:L362`) [E2].
    - *Identificadora:* P10.
    - *Guías:* «¿Cada requisito tiene un criterio de aceptación que se pueda convertir en caso de prueba?» (`DOC-SDD:L369`) [E2]; «¿Qué fila de la matriz criterio → prueba quedó vacía?» (`DOC-SDD:L386`).
    - *Metodología:* **B:** criterio de aceptación demostrado ante un compañero (N7 y N5). **C:** la misma demostración, más la matriz criterio → prueba de E1.
    - *Ejemplos:* EJ-N8.9, A CONSTRUIR.
    - *Bajo K-N8.1:* **núcleo** un caso de prueba por criterio y la matriz sin filas vacías; opcional la conformidad del contrato OpenAPI en el pipeline.
  - **T-N8.4.2 Deriva y arcos de vuelta.**
    - *La regla:* «ningún cambio de comportamiento entra por el código» (`DOC-SDD:L90`) [E2].
    - *Los antipatrones:* la especificación de museo y la corrección en el código (`DOC-SDD:L392-L394`).
    - *Spec-Anchored como meta del equipo:* coincide con el punto 6 de la definición de terminado, «documentación y registro de avance al día».
    - *Qué no es:* el nivel de la spec (T-N8.1.2): la deriva dice qué cambia, no cuánto dura la spec.
    - *Identificadora:* P12.
    - *Guías* (de `DOC-SDD:L372-L373`): «Si la implementación contradice la especificación, ¿cuál se corrige, y quién lo decide?»; «¿La especificación cambió alguna vez desde que empezó el desarrollo?» [E2].
    - *Metodología:* **C:** un cambio que entra por la spec cuando E2 reutiliza el tramo de E1 (`N10` §3.5). **B:** no aplica.
    - *Ejemplos:* EJ-N8.3, existente y opcional; EJ-N8.9, A CONSTRUIR.
    - *Bajo K-N8.1:* opcional, incluida la spec viva Spec-Anchored.
  - **T-N8.4.3 Revisión humana y firma.**
    - El compañero revisa contra la spec (punto 4 de terminado).
    - La falsa completitud: «La forma no acredita cobertura» (`DOC-SDD:L344`) [E2].
    - *Qué no es:* leer el diff. La guía pide recorrer los criterios (`DOC-SDD:L342`) [E2].
    - *Identificadora:* P11.
    - *Guías:* «¿Qué parte del dominio le falta a esta spec aunque se lea completa?» (forma de `DOC-SDD:L344`); «¿Qué parte es decisión humana firmada y qué parte es inferencia de un agente?» (`DOC-SDD:L371`) [E2].
    - *Metodología:* **B:** la revisión del compañero que pide la definición de terminado. **C:** la misma revisión, recorriendo los criterios de la spec.
    - *Ejemplos:* EJ-N8.10, A CONSTRUIR.
    - *Bajo K-N8.1:* opcional.
- **Evaluación:** ejercita los puntos 1, 4 y 6 de la definición de terminado. La matriz no puede tener filas vacías (`DOC-SDD:L386`).
- **Nivel:** sin fuente (§4.0).

## 5. Tabla consolidada de ejemplos

| Id | Tema | Tipo | Estado | Ruta o descripción | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N8.1 | T-N8.1.1, T-N8.1.3, T-N8.2.2, T-N8.3.1 | puntual | existente (texto, sin ejecución que capturar) | `DOC-SDD:L125-L229`: RF-014 en versión inservible y ejecutable, con plan y tareas. Usa PostgreSQL y Blazor, pero el dominio es reserva de salas (K13): se copia el patrón | E7 | Modelo de la spec de E1 |
| EJ-N8.2 | T-N8.2.2 | puntual | existente | `DOC-SDD:L408-L478`: plantilla comentada de spec | E7 | Plantilla de EJ-N8.6 |
| EJ-N8.3 | T-N8.4.2 | puntual | existente, con salida registrada `[Compilado: guion del ensayo del 2026-10-27]` (`TEM07:L189-L205`) | Resolución de trazas contra un SDD en SHA fijo | — | Opcional: trazabilidad en Spec-Anchored |
| EJ-N8.4 | T-N8.1.1 | contraejemplo | existente | `LD/Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/`. Muestra la rama «sin SDD» (`TEM07:L81`) [E2]: documentación trazada al código, no un flujo spec-driven | — | Separa SDD de la documentación generada |
| EJ-N8.5 | T-N8.2.1 | puntual | A CONSTRUIR | Constitución del proyecto vial: stack, capas, código abierto del producto y terminado, todo citado del Plan | E7 | Base de todas las sesiones C |
| EJ-N8.6 | T-N8.2.2 | puntual | A CONSTRUIR | `spec.md` de E1 con IDs, `DEBE`/`NO DEBE`, restricciones negativas y criterios; versiones mala y buena | E1, C4 | Spec de la porción conducida |
| EJ-N8.7 | T-N8.2.3 | puntual | A CONSTRUIR | Registro de una sesión Clarify sobre EJ-N8.6: preguntas de la IA y decisiones firmadas | E1 | Muestra el arco de vuelta antes del plan |
| EJ-N8.8 | T-N8.3.1, T-N8.3.2 | puntual | A CONSTRUIR | `plan.md` y `tasks.md` de E1, por capa y en el orden del Plan, cada tarea con su criterio | E1 | Puente con N1 |
| EJ-N8.9 | T-N8.4.1, T-N8.4.2 | puntual | A CONSTRUIR | Matriz criterio → prueba de E1, y el cambio de E2 que entra por la spec | E1, E2 | Puente con N5 |
| EJ-N8.10 | T-N8.3.2, T-N8.3.3, T-N8.4.3 (U-N8.3, U-N8.4) | integración | A CONSTRUIR | La porción E1 → E2 hecha con B (N7) y con C, y una tabla diferencial de artefactos, tiempos declarados y defectos | E1, E2, E7 | Comparación B/C del caso (NI) |

**Descartado:** `LD/Guides/IA/IA-Model/Examples/`, que el mapa listaba como ejemplo de N8. Está vacía [E1: `ls -la`, 2026-12-06].

## 6. Dependencias

| Toma de | Qué |
| --- | --- |
| N1 | Capas y puertos para constitución y plan |
| N7 | La historia «dado, cuando, entonces» como intención, la definición de terminado y el contraste de proceso |
| N5 | Pruebas unitarias y de integración para la matriz criterio → prueba |
| N3 | **Diferencia declarada con el mapa §3**, que no trae esta flecha: el contrato OpenAPI forma parte de la spec, «no como derivado» (`DOC-SDD:L115`) [E2] |
| N6 | **Diferencia declarada con el mapa §3**, que no trae esta flecha: Git con ramas de 8 h o menos para U-N8.3 (`P:indexes/02_PLAN-ANEXOS.md:L280`) y la CI que exige la conformidad del contrato en el pipeline, opcional en T-N8.4.1 (`DOC-SDD:L358`) |
| N10 | Plantilla, ficha, marcas y nivel |

| Entrega a | Qué |
| --- | --- |
| NI | EJ-N8.10, la comparación B/C sobre el caso conducido |
| N5 | Los criterios de la spec como fuente de casos de prueba |
| N7 | El contraste historia frente a spec (C1) |

## 7. Contradicciones asignadas

### 7.1 K7 — Las versiones del ciclo SDD

| Fuente | Ciclo | Artefactos | Clarify | Ancla |
| --- | --- | --- | --- | --- |
| Curso del pedido (panaversity) | Constitución, luego Research, Specify, Clarify y Build | constitución, `spec.md`, `plan.md`, `tasks.md` | sí | R6 §1.3-§1.4 |
| Spec Kit | `/speckit-constitution`, `-specify`, `-plan`, `-tasks`, `-implement`, `-converge` | ídem | no está en los comandos del núcleo; la página remite la aclaración a un «SDD walkthrough» que no abrí: SIN VERIFICAR | https://github.com/github/spec-kit, consultada 2026-12-06 |
| Kiro | requirements, design, tasks | `requirements.md`, `design.md`, `tasks.md` | — | `TEM07:L273-L277` |
| `DOC-SDD` (LD) | Intención, Especificación, Plan, Tareas, Código y Verificación, con tres arcos de vuelta | spec con IDs | arco desde el plan | `DOC-SDD:L70-L105` |
| `ISDD` | nueve pasos, de Definición a Documentación | tipos de spec | — | `ISDD:L210-L220`; sin fuente citada |

**Resolución:**
- La columna del temario es la del pedido [E4: `001:L34`].
- Los artefactos son los cuatro que comparten el curso y Spec Kit.
- Los arcos de vuelta y las siete propiedades vienen de `DOC-SDD`, rotulados como su «criterio propio» (`L522`).
- Los niveles vienen de Böckeler.
- `ISDD` queda como mapa de contenidos, no como ciclo, porque no cita fuente.

R6 (H1) halló que el curso no cita fuente primaria; esta comisión lo completa con Spec Kit y Böckeler, abiertos hoy.

### 7.2 K19 — Multiagente para noveles con 60 h

`ISDD` sube hasta sistemas multiagente y agentes por capa (`ISDD:L347-L357`, `L499-L510`), y ningún temario declara nivel (R4 §6). Hay tres razones para dejarlos fuera:
- el Plan no lo pide [E1, §1.2];
- el curso desaconseja el proceso completo en cambios triviales (R6 §1.5) [E2];
- Böckeler juzga desproporcionado el flujo para problemas chicos (§9) [E2].

**Resolución:** fuera del temario de N8 (§1.4). Si la integración lo quiere, entra como opcional.

### 7.3 Filas nuevas, elevadas a la integración

| Id | Contradicción | Clase | Motivo para elevar |
| --- | --- | --- | --- |
| K-N8.1 | F5 hace de C un foco principal, pero el Plan no lo necesita; la tabla de `N10` §5.4 no lo ubica, y las cuatro unidades van con «nivel: sin fuente» (§4.0) | E1 + E4 | Lo decide la integración. Propuesta del núcleo: un mínimo de C para la ruta C1 de la porción conducida, la spec de E1 (T-N8.2.2) y la verificación contra la spec (T-N8.4.1), en su parte núcleo; el resto, opcional |
| K-N8.2 | Ninguna fuente dice si la PPS permite usar asistentes de IA, ni con qué datos. «Código abierto, sin excepciones» abarca «lenguaje, marco de trabajo y librería de mapa» (`P:indexes/01_PLAN-CUERPO.md:L221`), no las herramientas de desarrollo | C | Funda una pregunta para quien pidió y para los tutores; no funda una corrección |
| K-N8.3 | El mapa cita como ejemplos de N8 una carpeta vacía y una demo «sin SDD» | E1 + E2 | Ya resuelta en §5. Se eleva sólo para que el mapa se corrija |

## 8. Insumos para la segunda instancia

| Prioridad | Pieza | Depende de |
| --- | --- | --- |
| 1 | Documento temático U-N8.2 con EJ-N8.5 y EJ-N8.6 | historia de E1 (N7), capas (N1), decisión K-N8.2 |
| 2 | U-N8.3 con EJ-N8.8; implementación de una tarea con su salida capturada, que pasa G2 (`N10` §6.2) | código de N1 |
| 3 | U-N8.4 con EJ-N8.9 | pruebas de N5 |
| 4 | EJ-N8.10, la prueba de concepto de integración B/C | NI |
| 5 | U-N8.1, EJ-N8.7 | — |

## 9. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `001:L34`; `002` §1-§5; `00-Nucleos-Y-Cohesion.md` §0-§5; folio 003 §3 | Foco C, restricciones, voces, K7, K19 |
| R6 §1, §2, §7 (H1-H3) | Curso del pedido: ciclo, artefactos, herramientas y citas con fecha |
| `DOC-SDD` en las líneas citadas | Definición, qué no es, ciclo, propiedades, verificación, preguntas y antipatrones |
| `SDDG:L7-L65`, cuya única referencia es panaversity (`SDDG:L79`): la tabla de decisión `L55-L63` va SIN VERIFICAR; `TEM07:L45-L81`, `L189-L205`, `L271-L285`; su `99-Anexos/Referencias.md:L113`, `L131`, `L179`, `L181` | Niveles, marco SDD, Kiro, Spec Kit, Thoughtworks |
| `ISDD:L196-L546` | Contenidos de referencia y K19 |
| `P:indexes/01_PLAN-CUERPO.md:L178`, `L221`, `L229-L237`, `L338`; `P:indexes/02_PLAN-ANEXOS.md:L239`, `L280` | Capacidades, orden, terminado y rutina |
| `N10` §3.5, §4, §5, §6 | Forma, caso conducido y marcas |
| https://github.com/github/spec-kit, consultada 2026-12-06 | Comandos del núcleo y definición: «Define what to build and why, then turn the specification into a plan, tasks, and working code.» |
| https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html (Böckeler, 2025), consultada 2026-12-06 | Niveles: «All SDD approaches and definitions I've found are spec-first»; costo: «like using a sledgehammer to crack a nut» |

**Investigación propia:** dos aperturas web, ninguna búsqueda; citas del extractor, sin cotejo con el HTML (límite de R6, H7).

## 10. Lo que revisé y está bien

1. Las rutas de §5 existen (`ls`, 2026-12-06); `DOC-SDD` está «vigente» y declara su criterio propio (L522).
2. `TEM07` cita a Böckeler (`TEM07:L49-L52`), y Böckeler coincide con los niveles del curso del pedido. Los tres niveles quedan con dos líneas independientes: Böckeler y el curso. `SDDG` no suma una tercera, porque su única referencia es panaversity (`SDDG:L79`).
3. El orden de las tareas (regla, API, pantalla) sale del Plan y no de una fuente de SDD (`P:indexes/01_PLAN-CUERPO.md:L232`).

## 11. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N8 | Documento de la comisión |
| 1.1 | 2026-12-06 | aplicador N8 | Aplicación de la refutación (`08-Desarrollo-Asistido-IA-SDD.refutacion.md`); detalle en `08-Desarrollo-Asistido-IA-SDD.aplicacion.md` |

Hallazgos aplicados en 1.1:
- **H-N8.1:** las cuatro unidades pasan de «opcional» a «nivel: sin fuente» (`N10` §5.4); §4.0 propone a K-N8.1 un núcleo mínimo de C (T-N8.2.2 y T-N8.4.1); K-N8.1 actualizada en §7.3.
- **H-N8.2:** §1.2 declara los dos comandos exactos (siglas con `-w`, raíces sin él) y su salida.
- **H-N8.3:** §1.4 ancla la frontera de la capa de IA en `IDEA/Idea-Inicial-Ejemplo-Integrador.md:L92`.
- **H-N8.4:** §10.2 corrige la dirección de la cita; los niveles quedan con Böckeler y el curso; la tabla de decisión de `SDDG` va SIN VERIFICAR en §2, T-N8.1.2 y §9.
- **H-N8.5:** P1 y la pregunta de Research se reformulan como necesidades; Research tiene su «qué no es»; deriva y niveles se separan. §3.2 suma la columna «Vecino» y se renumera: P1 SDD, P2 ciclo, P3 constitución, P4 Research, P5 especificación, P6 Clarify, P7 plan, P8 tareas, P9 implementación, P10 verificación, P11 revisión, P12 deriva y P13 niveles.
- **H-N8.6:** cada tema de §4 lleva su identificadora, dos guías, su metodología y sus ejemplos; T-N8.1.3, T-N8.3.3 y T-N8.4.3 suman identificadora (P2, P9 y P11); §5 asigna EJ-N8.1 a T-N8.1.3 y EJ-N8.10 a sus temas.
- **H-N8.7:** prerrequisitos por ID (U-N7.3, U-N7.4, U-N7.5, U-N1.2, U-N1.4, U-N1.5, U-N1.6); los de N3, N5 y N6, A CONSTRUIR (WF2b); §6 suma N6 como diferencia declarada.
- **H-N8.8:** marca «Bajo K-N8.1» en cada tema; la conformidad OpenAPI en el pipeline, las siete propiedades completas y la spec viva Spec-Anchored quedan opcionales.
- **H-N8.9:** anclas de los tres practicantes (`P:indexes/00_MASTER-INDEX.md:L26`) y de las 60 y 200 h (`L44-L45`).
- **H-N8.10:** objetivo de U-N8.3 neutral respecto de la herramienta; las herramientas de T-N8.3.3 van como ejemplo condicionado a K-N8.2; el nodo del mapa conceptual se ajusta.

Sigue: integración (WF3) · presidencia
