# ENM-B — Enmienda de N7 y N8: la unidad puente del mapa-simple al SDD, y el alcance de N8

## 0. Cabecera, título e índice

| Campo | Valor |
| --- | --- |
| Tipo | enmienda (comisión constructora, WF4a, fase 1104) |
| Fecha | 2026-12-08 |
| Autor | comisión constructora ENM-B |
| Carta | `EXP/evidencia/026-carta-constructora-version-2.md`, §4, ítem ENM-B |
| Enmienda a | `ART` 1.5 §3.2, §4.1, §4.3, §5.2.1, §5.3.1, §7.3 y §10; núcleos N7 1.1 y N8 1.1 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice (`grep -n '^#'`), §3.2 y §3.3 de `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md` (L265-L295); `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3 y §3.4 (L105-L147). IA.Knowledge.Base @ `5ff3b68` |
| Insumos leídos | Los de la carta 026, §1 y §4 (folio 011 y `DEV` enteros; folio 002 §3-§6; N10 §3-§5; `ART` §0, §2-§4 y §5.2.1-§5.3.1), más R5 §1, R6 §1, la tesela `t10`, `LD/Guides/IA/SDD-Guide/` y `LD/Guides/IA/Claude-Guide/`, por sección (§7) |
| Abreviaturas | Las de la carta 026 y de `ART` §0. Propias: `CURSO` = https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course (la URL de `DEV:L32`), `CC-EXT` = https://code.claude.com/docs/en/features-overview, y `MEM` = https://code.claude.com/docs/en/memory, consultadas el 2026-12-08; `MET` = `LD/Guides/IA/Claude-Guide/Metodologias-Guide.md`; `GEN` = `LD/Guides/IA/Claude-Guide/General-Guide.md`; `MPS` = `LD/Guides/IA/SDD-Guide/Metodologia-Prompting-SDD-Guide.md`. Lab-Documentos @ `19fa5b9` |
| Versiones (verificadas el 2026-12-08 en el repositorio del fabricante) | Claude Code 2.1.339: primera entrada de https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md. Spec Kit 1.4.8, «[1.4.8] - 2026-12-04»: https://raw.githubusercontent.com/github/spec-kit/main/CHANGELOG.md. OpenCode v2.4.5, publicada el 2026-12-04: https://github.com/anomalyco/opencode/releases/tag/v2.4.5 (`sst/opencode` redirige ahí); el paquete npm `opencode-ai` marca 1.19.6 como `latest`, discrepancia declarada. `CURSO`: sin versión; declara «current as of June 2026» |

**Índice:** 1. Alcance · 2. Voces y desacuerdos · 3. Lo que cambia (3.1 a 3.10) · 4. Propuestas [MC] evaluadas · 5. Lo que no cambia y por qué · 6. Efecto sobre los documentos de detalle · 7. Fuentes · 8. Lo que revisé y está bien · Control de cambios

## 1. Alcance

| Punto de `DEV` | Qué dice | Dónde se aplica |
| --- | --- | --- |
| `DEV:L21` | SDD estándar con specs; agentes, skills y memoria, «mediante Claude» | §3.4, §3.5 y §3.6 |
| `DEV:L23`, `L32`, `L34` | Un mapa como el mapa-simple para diseñar con SDD, que responda cuatro preguntas | §3.2 (U-N8.0) |
| `DEV:L36`, `L107`, `L117` | Una guía para quien viene del mapa-simple, y para el novato que tampoco lo conoce | §3.2 y §2 (V-NOV) |
| `DEV:L152`, `L581` | Guía 5 en dos partes: el diseño sobre la Clean de la guía 1, y las specs de las pruebas | §3.7 |
| `DEV:L160` | «SDD», no «spec»: la spec es la unidad que caracteriza al SDD | §3.8 |
| `DEV:L38-L42`, `L44-L67`, `L109`, `L113`, `L162`, `L67`, `L318` | Propuestas [MC] | §4 |
| `DEV:L81-L83` | L-1 respondida: completo en la guía; marcas sólo en la ruta de la PPS | §3.9 |

**«Mapa-medio» y «mapa-simple».** Los dictados de las 20:55 y las 21:03 dicen «mapa-medio.png» (`DEV:L560`, `L565`), y `find GROUPs LAB IA -iname '*mapa-medio*'` no devuelve nada [E1, 2026-12-08]. El dictado posterior del anexo B, de las 23:28, nombra «mapa-simple.bmp» (`DEV:L616`, `L624`, `L639`) [E2], igual que el texto ordenado (`DEV:L23`, `L34`). Se lee como el mapa-simple; el descenso que se usa es el de R5 §1.

## 2. Voces y desacuerdos

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-SDD | El contraste de la tabla [MC] con `CURSO`, abierto hoy (§4, fila 1) | Que «5 · Verificar» sea una fase propia: en el curso es parte de Build (R6 §1.3) |
| V-AGT | La frontera con N11: los conceptos de agente, skill, memoria y orquestación son de la guía 4; N8 los usa en forma práctica. La tabla oficial skill frente a subagente (`CC-EXT`) | Que «la memoria» sea `CLAUDE.md` sin más: la documentación oficial separa `CLAUDE.md`, «Who writes it: You», de la memoria automática, que escribe «Claude» (`MEM`) |
| Metodologías ágiles (V-AGI) | Las equivalencias con el mapa-simple, corregidas con la Scrum Guide como lo hizo N7 (K9) | Tres equivalencias de la tabla [MC]: «Verificar ↔ Sprint Review», «`tasks.md` ↔ Sprint Backlog» y «Specify ↔ la historia» |
| Contenidos académicos (V-ACA) | El orden: primero el ciclo a mano, después capturarlo en skills y subagentes. Es el disparador oficial: «You paste the same playbook … for the third time → Capture it as a skill» (`CC-EXT`) | Que las skills y los subagentes se enseñen antes de haber hecho el ciclo una vez |
| V-NOV | Las marcas de §2.1, abajo | No decide contenido |

**Desacuerdos y resolución:**
1. **¿Qué es «la memoria»? (V-AGT frente a `DEV:L63`).** La documentación oficial llama «memory» a la página de `CLAUDE.md`, «Persistent context loaded every conversation» (`CC-EXT`); la página oficial de memoria dice de `CLAUDE.md` «Who writes it: You» y de la memoria automática, «Claude» (`MEM`) [E1, `curl` + `grep`], y `MET` dice del conocimiento que «No es memoria (lo que el agente aprende solo): lo escribe y lo cura una persona» (`MET:L30`) [E2]. **Resolución:** en N8, «memoria del proyecto» es la constitución, escrita por la persona; el mecanismo y la memoria que escribe el agente son de la guía 4 (T-N11.3.2).
2. **¿Dónde van las skills y los subagentes? (V-AGT frente a V-ACA).** **Resolución:** un solo dueño (`DEV:L279`). Los conceptos y la construcción de las piezas son de la guía 4, «la dueña de esos conceptos» (`DEV:L416`): subagente en T-N11.2.2, skill en T-N11.3.1 y memoria en T-N11.3.2, que ya construyen el revisor y las skills de especificar y verificar sobre la porción de N8 (metodología de U-N11.2 y U-N11.3). N8 sólo dice qué pieza actúa en cada paso y la usa (T-N8.0.4, §3.5). La objeción de V-ACA, capturar la skill después de hacer la fase a mano, queda declarada para la integración: es del orden de N11.
3. **Las equivalencias (V-AGI).** Verificar equivale a la definición de terminado y a la revisión del compañero, no a la Review; `tasks.md`, a las tareas de la historia (U-N7.4), no al Sprint Backlog, que es Goal, ítems y plan (N7 §3.2); la spec no reemplaza a la historia, la vuelve verificable (N8 §2).

### 2.1 Marcas de V-NOV

V-NOV leyó las preguntas y los objetivos de §3.2 y §3.5:

| Dónde se pierde | Qué se hizo |
| --- | --- |
| «Porción»: no sabe qué tamaño tiene | T-N8.0.2 cita T-N7.4.3 en su primer uso y declara aparte de qué historia sale |
| Research, Specify, Clarify, Build | Nombres del curso, con su glosa en la primera aparición |
| «Constitución» | Glosa en la fila 0 de la tabla de §3.2: «las reglas que valen para todas las porciones» |
| «Subagente» y «contexto aislado» | Definición mínima en su primer uso (fila Research de §3.2), con remisión a T-N11.2.2 |
| No conoce el mapa-simple (`DEV:L117`) | U-N8.0 pide la guía 3 o, para quien no la leyó, abre con el resumen del nivel de producto (ficha de §3.2) y remite. Queda declarado: sin la guía 3, el nivel de producto se lee pero no se practica |
| La pregunta de T-N8.0.3 tenía dos preguntas en una | Se partió: el artefacto que falta decide el paso; la señal de vuelta, aparte |

## 3. Lo que cambia

IDs nuevos verificados contra `ART` y N8 con `grep -c -F` [E1, 2026-12-08]: `U-N8.0`, `T-N8.0`, `EJ-N8.11`, `EJ-N8.12` y `EJ-N8.15` dan 0 en los dos. El puente es `U-N8.0`, como `U-N1.0` abre N1 (`ART`, 10 ocurrencias), porque abre la guía 5 antes de U-N8.1.

### 3.1 El lugar del puente y la nueva forma de N8

- **Hoy:** el primer tema de N8 es T-N8.1.1 (`ART:L621`); N7 usa el mapa como «forma del descenso» (EJ-N7.1).
- **Decide quien pidió:** una guía para quien viene del mapa-simple (`DEV:L36`, `L107`), con un mapa que responda cuatro preguntas (`DEV:L34`).
- **Texto para integrar:** N8 pasa de cuatro a cinco unidades, en este orden: U-N8.0 (puente) → U-N8.1 → U-N8.2 → U-N8.3 → U-N8.4. Las piezas del asistente no son una unidad de N8: se construyen en la guía 4 y N8 las usa (§3.5).

```mermaid
flowchart LR
  G3[Guía 3 · N7] --> P0[U-N8.0 Puente] --> U1[U-N8.1] --> U2[U-N8.2] --> U3[U-N8.3] --> U4[U-N8.4 · parte 2]
  G4[Guía 4 · N11: conceptos y piezas] -.-> P0
```

### 3.2 U-N8.0 — Del mapa-simple al SDD: el mapa en dos niveles (nueva)

**Ficha de unidad** (N10 §5.1):

| Campo | Valor |
| --- | --- |
| Id y título | U-N8.0 Del mapa-simple al SDD: el mapa en dos niveles |
| Foco y escenarios | C sobre B · E7, con la porción E1 · contexto C1 |
| Objetivo | Ubicar una porción del caso vial en el mapa en dos niveles: nombrar el paso en que está, el artefacto que le falta y qué pieza del asistente actúa, y decir qué paso del mapa-simple le corresponde |
| Prerrequisitos | U-N7.3, U-N7.4, U-N7.5 y, en lo esencial, U-N7.6 (guía 3); U-N11.2 y U-N11.3 (guía 4), que definen y construyen subagente, skill y memoria. Para quien no leyó la guía 3, la unidad abre con un resumen del nivel de producto, una línea por paso de R5 §1.2 (problema, visión, Product Goal, épicas, Product Backlog, Sprint Planning, Sprint Goal y Sprint Backlog), y remite a U-N7.3 a U-N7.6 |
| Marca PPS | sin fuente en el Plan (el Plan no nombra SDD: N8 §1.2, E1) |
| Evaluación | Identificación: dado un artefacto del caso (una historia, una spec, un `tasks.md`), nombrar el paso y el vecino que no es; DoD 6 sobre el mapa de la porción (EJ-N8.11) |
| Ejemplos | EJ-N7.1 (existente), EJ-N8.10, EJ-N8.11, EJ-N8.12 y EJ-N8.15 |

**Temas** (N10 §5.2):

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N8.0.1 Qué cambia con el SDD | El descenso de producto no cambia; cambia cómo se ejecuta cada porción. La spec pasa a ser el artefacto del que se deriva el código y contra el que se lo verifica (`DOC-SDD:L32`; `CURSO`: «the spec is the source of truth, and code is a build output», R6 §1) · no es abandonar Scrum ni la historia, y no es cascada: es una spec «suficiente para la próxima porción de trabajo» (`DOC-SDD:L48`) | Si ya sé bajar de un problema a las tareas, ¿qué cambia cuando una porción se construye con SDD? |
| T-N8.0.2 El mapa en dos niveles | **Producto:** igual que el mapa-simple, del problema al Sprint (N7 §3.2). **Porción:** el ciclo del curso, constitución y cuatro fases (`CURSO`), con sus artefactos. La porción es la de T-N7.4.3, «una funcionalidad que atraviesa todas las capas» (`PC:L255`); por decisión de esta enmienda, en la línea C cada porción sale de una historia elegida para el período (§3.9, fila «Entrada»). Lleva la tabla de equivalencias paso a paso (abajo) · no son dos procesos que se eligen; no es bajar de producto a código de una vez | ¿Qué mapa me deja ubicar una porción a la vez en el descenso del producto y en el ciclo de su spec? |
| T-N8.0.3 Ubicarse: qué paso aplico | El artefacto que falta decide el paso (columna «Artefacto» de la tabla de abajo) · no es la identificadora de cada paso, que es de su tema | ¿Qué artefacto de esta porción todavía no existe, o no está aprobado? |
| T-N8.0.4 Quién hace qué en cada paso | Qué decide la persona y qué pieza del asistente actúa en cada paso (tabla de abajo). Los conceptos y la construcción de las piezas son de la guía 4: subagente (T-N11.2.2), skill (T-N11.3.1) y memoria (T-N11.3.2) · no es delegar la decisión (`DOC-SDD:L56`) | En este paso, ¿qué decisión no puede delegar la persona? |

| Tema | Preguntas guía | Metodología | Ejemplos |
| --- | --- | --- | --- |
| T-N8.0.1 | ¿Qué artefacto nuevo aparece entre la historia y el código?; ¿cuándo no aplica? En un cambio que se dice en una frase, «just ask for it. Skip the plan» (`CURSO`) [E2] | Con B, la porción E1 de la guía 3 (EJ-N7.6); con C, la misma porción desde su spec | EJ-N7.1, EJ-N8.12 |
| T-N8.0.2 | ¿Cuáles son los pasos, desde la necesidad del negocio hasta la porción verificada?; ¿a qué paso del mapa-simple corresponde cada uno?; ¿qué historia del backlog es la porción, y qué criterio suyo pasa a la spec? | Con B, el descenso de EJ-N7.6 y EJ-N7.9; con C, el mismo descenso y la porción E1 por el ciclo SDD | EJ-N8.11, EJ-N8.12, EJ-N8.15 |
| T-N8.0.3 | ¿El código descubrió un caso que la spec no prevé? Entonces se vuelve a Specify (`CURSO`); su dueño sigue siendo T-N8.4.2; ¿qué artefacto aprobó una persona y cuál produjo el asistente sin aprobación? | Con C, ubicar cinco artefactos del caso en el mapa; con B no aplica: el mapa-simple ubica por su pregunta (R5 §1.2) | EJ-N8.11 |
| T-N8.0.4 | ¿Qué pieza del asistente actúa en este paso: memoria, skill o subagente?; ¿qué decidió el asistente que la spec no le daba? | Con C, recorrer la tabla sobre E1 y marcar en cada fila quién firma; con B no aplica | EJ-N8.10 |

**Metodología de la unidad:** con B, la porción E1 de la guía 3 (EJ-N7.6, EJ-N7.9); con C, el mismo descenso y la porción por el ciclo SDD; actividad: ubicar cinco artefactos del caso en el mapa (EJ-N8.11).

**El mapa en dos niveles.** Tabla para integrar en T-N8.0.2 y T-N8.0.4. La columna «Mapa-simple» usa sólo lo que el mapa tiene (R5 §1.2-§1.4); donde dice «no está en el mapa», lo suma la guía 3 o el Plan. Las correcciones a la tabla [MC] están en §4, fila 1.

| Paso | Pregunta para ubicarse | Artefacto | Persona | Asistente (pieza) | Mapa-simple (B) |
| --- | --- | --- | --- | --- | --- |
| Producto | ¿Qué problema, visión, Goal, épicas e historias? | Los de N7 §3.2 | Todo | — (nivel de la guía 3) | Pasos 1 a 7 |
| Sprint | ¿Qué historias entran en este período? | Sprint Goal y Sprint Backlog | Todo | — | Pasos 8 a 10 |
| 0 · Constitución: las reglas que valen para todas las porciones | ¿Qué es siempre cierto en este proyecto? | `CLAUDE.md` o `AGENTS.md` | La escribe y la cura | La lee al empezar cada sesión: memoria del proyecto (T-N11.3.2) | No está en el mapa; lo más cercano es la definición de terminado, que suma la guía 3 (T-N7.5.3) |
| 1 · Research (investigar) | ¿Qué existe, qué opciones hay y qué no sé? | Notas de una página, con fuente | Decide qué se investiga | Subagentes, ayudantes con su propio contexto que devuelven un resumen (`CC-EXT`; concepto en T-N11.2.2): «each research one area in their own context window» (`CURSO`) | Análisis funcional y técnico (recuadro de `t00`, R5 §1.4) |
| 2 · Specify (especificar) | ¿Qué debe hacer y por qué, sin decir cómo? | `spec.md`: objetivo, escenarios, requisitos, casos borde, fuera de alcance y criterios (`CURSO`) | La firma | Redacta con una skill de especificar (T-N11.3.1) | Historias de usuario (R5 §1.3); los criterios no están en el mapa: los suma la guía 3 (T-N7.3.4) |
| 3 · Clarify (aclarar) | ¿Qué quedó ambiguo o sin decir? | La spec corregida | Responde y decide | Entrevista: «have it interview you» (`CURSO`) | Refinamiento del ítem (T-N7.5.2) |
| 4 · Build: plan | ¿Cómo se hace con nuestro stack y nuestras capas? | `plan.md` | Lo aprueba antes del código | Propone el enfoque: «plan first. Have the agent propose the approach, and review it before any code» (`CURSO`, fase 4) | Análisis técnico de la historia |
| 4 · Build: tareas | ¿En qué orden, y qué criterio cierra cada paso? | La lista de tareas | Revisa el orden y el criterio de cada una | La genera: «The agent maintains its own task list; you supervise it» (`CURSO`) | Tareas de la historia (U-N7.4) |
| 4 · Build: implementar | ¿Cómo hago esta tarea sin decidir lo que la spec no dice? | El código de la tarea | Confirma cada paso | Ejecuta | Desarrollo del Sprint |
| 4 · Build: verificar | ¿Hace lo que la spec pide? | Matriz criterio → prueba; revisión contra la spec | Revisa y firma | Corre las pruebas; un subagente revisor puede preparar la matriz (T-N11.2.2) | No está en el mapa: la definición de terminado y la revisión del compañero las suman la guía 3 y el Plan (`PA:L239`) |
| ↺ · Volver | ¿El código descubrió un caso que nadie previó? | Primero la spec, después el código | Decide | Actualiza lo que se le pide | Backlog vivo: un caso nuevo es spec corregida o ítem nuevo |
| ↺ · Mejorar el cómo | ¿Qué regla o procedimiento repetimos mal? | Constitución o skill corregida | Decide | — | Retrospective |

### 3.3 Cambios en N7 (guía 3)

| Dónde | Hoy | Texto para integrar |
| --- | --- | --- |
| `ART:L559`, propósito de N7 | «Entrega a N1 historias y tareas por capa; es el contraste de N8» | «… es el contraste de N8 y le entrega el nivel de producto del mapa en dos niveles: el descenso de EJ-N7.6 es la primera mitad de U-N8.0» |
| `ART:L600`, metodología de N7 | «con C, historia y criterio pasan a ser spec y verificación» | «con C, la historia sigue en el nivel de producto; cada historia elegida baja a una spec de porción, y sus criterios, a la matriz criterio → prueba (U-N8.0)». Ancla: la historia es la intención y la spec la vuelve verificable (N8 §2, objeción de V-AGI) [E2] |
| EJ-N7.1 (N7 §5; `ART:L833`) | Temas: T-N7.1.3, U-N7.6 | Se suma «lo cita U-N8.0 (T-N8.0.2)». El dueño sigue siendo N7 |

Ninguna unidad, tema ni pregunta de N7 cambia (`DEV:L67`).

### 3.4 Alcance de N8: qué entra y qué sigue afuera

- **Hoy:** N8 §1.4 (L87) deja fuera «Sistemas multiagente, orquestación y agentes especializados por capa», por K19 (N8 §7.2).
- **Decide quien pidió:** «Van las nociones de agentes, skills y memoria, es decir, mediante Claude» (`DEV:L21`), y una guía de conceptos que se anteponga a la de SDD (`DEV:L646`).
- **Texto para integrar en N8 §1.4:**

| Fuera de N8 | Motivo y ancla |
| --- | --- |
| Los conceptos de modelo, contexto, herramienta, agente, orquestación, skill y memoria | Son de la guía 4 (N11), dueña única (`DEV:L164`; `DEV:L279`), también la construcción de las piezas (`DEV:L416`). N8 los usa en forma práctica (T-N8.0.4, T-N8.2.2, T-N8.4.3) y remite |
| Agentes especializados por capa y sistemas multiagente como proceso de construcción (`ISDD:L305-L391`, `L499-L510`) | K19 sigue, con sus razones (N8 §7.2). La orquestación como concepto va a N11 |
| La capa de IA dentro de la aplicación | Sigue fuera: es la guía 6 (`DEV:L174`) |

- **K19, resolución nueva (N8 §7.2, L422):** «Los conceptos y la construcción de las piezas, a N11. En N8, sólo el uso de las tres piezas prácticas del ciclo: la memoria del proyecto, una skill por fase repetible y dos subagentes, el que investiga y el que revisa. Los agentes por capa siguen fuera».

### 3.5 Las piezas del asistente: se usan en N8 y se construyen en N11

- **Decide quien pidió:** cada tema tiene un solo dueño y los demás remiten «sin volver a explicarlo» (`DEV:L279`); las plantillas de `CLAUDE.md`, agente y skill van en la guía 4, «la dueña de esos conceptos» (`DEV:L416`).
- **Hoy, en N11:** la guía 4 es dueña de la skill (T-N11.3.1) y de la memoria como mecanismo (T-N11.3.2), y deja a N8 la constitución como artefacto SDD (N11 §1, L64-L65); su metodología construye, con C, el revisor de la porción de N8 en `.claude/agents/` (U-N11.2) y las skills de especificar y de verificar de N8 (U-N11.3) [E2].
- **Texto para integrar:** N8 no tiene una unidad de piezas. En cada paso nombra qué pieza actúa (T-N8.0.4 y la tabla de §3.2), la usa en su tema (T-N8.2.1, T-N8.2.2, T-N8.4.3) y remite por ID a T-N11.2.2, T-N11.3.1 y T-N11.3.2. Los IDs son los de N11 1.0 y los confirma la integración.

### 3.6 Temas de N8 que cambian

| Tema | Hoy (N8 §4) | Texto para integrar |
| --- | --- | --- |
| T-N8.2.1 Constitución (`ART:L624`) | «`CLAUDE.md` o `AGENTS.md`, citando el Plan · no es la spec de una funcionalidad» | Se suma: «Como mecanismo es el archivo de memoria del proyecto, que escribe la persona (`MEM`) y es de la guía 4 (T-N11.3.2); aquí se trata su contenido como artefacto SDD. Lo que se necesita a veces va a una skill (T-N11.3.1)». Guía nueva: «¿Esta regla vale para todas las porciones, o sólo para una fase?» |
| T-N8.2.2 Research y Specify (`ART:L625`) | Metodología C: «las notas de Research con su fuente» | Se suma: «con subagentes que investigan un área cada uno; en claude.ai, sin subagentes, un documento de hallazgos (`CURSO`)». Las secciones de `spec.md` se anclan a `CURSO` |
| T-N8.3.2 Tareas (`ART:L628`) | «Lista ordenada, cada una con su criterio» | Se suma: «En Claude Code y OpenCode la lista la genera el agente: "The agent maintains its own task list; you supervise it" (`CURSO`). El novel la revisa contra el plan y contra el orden regla → API → pantalla; EJ-N8.8 la deja escrita para estudiarla» |
| T-N8.4.3 Revisión humana y firma (`ART:L632`) | «Recorrer los criterios · no es leer el diff» | Se suma: «Un subagente revisor puede preparar la matriz y marcar criterios sin prueba (T-N11.2.2); la firma sigue siendo de la persona» |

### 3.7 La guía 5 en dos partes

- **Decide quien pidió:** una parte con el diseño bajo la Clean de la guía 1 y otra con las specs de las pruebas E2E y unitarias (`DEV:L152`, `L581`); «parte 1, el diseño; parte 2, las pruebas» (`DEV:L618`).
- **Texto para integrar en N8 §1 y en `ART` §5.3.1:** «**Parte 1, el diseño:** U-N8.0 a U-N8.3, sobre la arquitectura de N1. **Parte 2, las pruebas:** U-N8.4, dueña de la matriz criterio → prueba; U-N5.8, en su parte de verificación de la spec; y, aplicadas a esa matriz y remitidas a su sección de la guía 2, U-N5.2 (unitarias), U-N5.3 y U-N5.4 (integración) y U-N5.5 (E2E). U-N5.6 y U-N5.7, del criterio de la historia al caso, entran como contraste con la línea B». La composición de la parte 2 es de esta enmienda; ENM-A pone sólo el contenido de N5 y ya cruza U-N5.6, U-N5.7 y U-N5.8 con U-N8.4 (ENM-A, B5).

### 3.8 «SDD», no «spec»

- **Decide quien pidió:** «no es tanto spec, es más bien SDD. La spec es la unidad que caracteriza al SDD tradicional» (`DEV:L160`; `DEV:L646`).
- **Hoy:** `ART` no usa «spec» como nombre del método: `grep -o -i -E '.{30}(con spec|mediante spec|desarrollo con spec|guía de spec|ruta spec|método spec).{20}'` sobre `ART`, N7 y N8 no da ninguna coincidencia en ese sentido [E1, 2026-12-08]. El dictado de las 23:28 nombra la carpeta «04-Desarrollo-Con-SDD-Spec» y el documento «Desarrollo-Con-Spec.md» (`DEV:L618`, `L622`).
- **Texto para integrar (regla de nombres de N8):** «El método es SDD; la spec es su artefacto. Los títulos, las carpetas y los documentos dicen SDD: `Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md` (`DEV:L341-L342`). "Spec" se usa sólo para el artefacto (`spec.md`) y en los nombres propios de los niveles (Spec-First, Spec-Anchored)».

### 3.9 Marcas PPS y filas del temario que cambian

| Dónde | Hoy | Texto para integrar |
| --- | --- | --- |
| `ART:L608`, propósito de N8 | «las cuatro unidades van con nivel: sin fuente … hasta que quien pidió responda L-1» y la propuesta del núcleo mínimo | «Las cinco unidades van completas (`DEV:L81-L83`). Marca PPS: sin fuente en el Plan. Si la ruta de la PPS toma C, se recomienda U-N8.0 y el núcleo de K-N8.1 (T-N8.2.2 y T-N8.4.1)» |
| `ART:L619`, columna «K-N8.1» de la tabla de temas | «núcleo» u «opcional» | La columna pasa a llamarse «Ruta PPS si toma C», con las marcas de la regla 7: «núcleo» pasa a «esencial» y «opcional» sigue; los cuatro temas nuevos, T-N8.0.1 a T-N8.0.4, van «esencial» |
| `ART:L262`, grafo de §4.1 | «N8 SDD · 4 u.» | «N8 SDD · 5 u.». El total de unidades sube en 1 por esta enmienda; el total final lo suma la integración, con N11, N12 y ENM-A |
| `ART:L325`, «Ruta C» de §4.3 | «U-N8.1 a U-N8.3 van después de T5 … Si entra en las 60 h es una fila de alcance: pregunta L-1» | «U-N8.0 va después de U-N7.5 y de U-N11.2 y U-N11.3; U-N8.1 a U-N8.3, después de T5; U-N8.4, en T6–T7. L-1 está respondida (`DEV:L81-L83`)». En `ART:L330`, «sin fuente: N8 fuera del núcleo mínimo» pasa a «sin fuente en el Plan: N8 entero» |
| `ART:L863`, fila IC de §7 | «según L-1 · U-N8.1 a U-N8.4» | «según la ruta de la PPS · U-N8.0 a U-N8.4» |
| `ART:L949`, L-1 en §10 | «No se asienta (alcance): N8 queda "sin fuente" y pendiente» | «Respondida (`DEV:L81-L83`): completo en la guía; las marcas, sólo en la ruta de la PPS» |
| `ART:L186` y `L190`, §3.2 | «C · SDD. El ciclo del curso…»; fila «Entrada»: «Constitución y `spec.md`» | Se suma al punto C: «sobre el mismo descenso de producto que B (U-N8.0)». Fila «Entrada», columna C: «la misma historia de T2, elegida para el período; después, la constitución y `spec.md`» |

### 3.10 Ejemplos nuevos y cambiados

| Id | Tema | Tipo | Estado | Ruta o descripción | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N8.11 | T-N8.0.2, T-N8.0.3 | puntual | A CONSTRUIR | `02-Mapa-Conceptual/Mapa-En-Dos-Niveles.md` (`DEV:L314`), con la lámina de la guía 5 (`DEV:L343`, `L412`): el descenso vial de EJ-N7.6 en el nivel de producto y la porción E1 en el de porción | E7, E1 | El mapa del caso; la lámina se aprueba en el trazado |
| EJ-N8.12 | T-N8.0.2 | puntual | A CONSTRUIR | `03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md` (`DEV:L318`): la tabla de §3.2, con ancla por fila | E7 | Comparación de método; la de resultados es EJ-N8.10 |
| EJ-N8.15 | T-N8.0.2 | puntual | existente (texto) | `MPS:L647-L656`: cadena SDD de la casa, de la visión a las historias, el backlog y el plan de sprint; otro proyecto: se cita el patrón | E7 | Muestra que el nivel de producto ya convive con SDD en la casa |
| EJ-N8.10 (cambia) | suma T-N8.0.2 y T-N8.0.4 | integración | A CONSTRUIR | La porción con B y con C, como hoy, y además la misma porción E1 con C, a mano y con las piezas de la guía 4, para que lo único que cambie sea el uso de las piezas. Es ilustrativa: muestra el recorrido, no mide el aporte. Datos inventados del caso, ILUSTRATIVOS (L-2, `DEV:L75`) | E1, E7 | Comparación de resultados |

Las skills y los subagentes de ejemplo son de N11 (metodología de U-N11.2 y U-N11.3, sobre la porción de N8): EJ-N8.10 los usa y no los vuelve a construir (`DEV:L279`).

## 4. Propuestas [MC] evaluadas

| # | Propuesta | Decisión | Motivo y ancla |
| --- | --- | --- | --- |
| 1 | El mapa en dos niveles con su tabla (`DEV:L44-L67`) | **Adaptada** | Contrastada con `CURSO` el 2026-12-08. Coinciden la constitución, Research con subagentes, las secciones de `spec.md`, Clarify por entrevista, el plan aprobado antes del código y la vuelta a la spec [E2, citas en §3.2]. Se corrigen cinco filas: la verificación es parte de Build; las tareas las genera el agente y la persona las revisa; y las equivalencias de Verificar, `tasks.md` y Specify (§2, desacuerdo 3). La retrospectiva se separa como «mejorar el cómo» (§3.2) |
| 2 | La unidad puente como apertura de la guía 5 (`DEV:L109`) | **Adoptada** | U-N8.0 (§3.2). Responde las cuatro preguntas de `DEV:L34`: qué cambia (T-N8.0.1), cómo son los pasos (T-N8.0.2), qué preguntas me hago (T-N8.0.3) y cómo construyo los agentes (T-N8.0.4, que remite a la guía 4) |
| 3 | Agentes, skills y memoria en N8, en forma práctica, con los conceptos en la guía 4 (`DEV:L113`, `L162`) | **Adaptada** | Entran como uso: qué pieza actúa en cada paso y en qué tema (§3.4, §3.5). La construcción es de la guía 4, dueña única (`DEV:L279`, `L416`; §2, desacuerdo 2). «Memoria» se acota a la memoria del proyecto (§2, desacuerdo 1) |
| 4 | El «hueco» del curso (`DEV:L42`) | **Adoptada, con una precisión** | E1: `curl` de `CURSO` (HTTP 200, 178.152 bytes, SHA-256 `11a2cc6d…`) y `grep -o -i` sobre el texto: 0 para «epic», «user stor», «backlog», «sprint», «scrum» y «SKILL.md»; «vision», sólo dentro de «division»; «skill», sólo en el menú y como habilidad. **Precisión:** el curso no arranca en la spec sino en la constitución, «Before any one feature» (`CURSO`), y sí cubre los subagentes (6 ocurrencias). La conclusión [MC] se sostiene: no hay nada por encima de la funcionalidad, y por eso hace falta el nivel de producto |
| 5 | La comparación paso a paso y `Tradicional-Frente-A-SDD.md` (`DEV:L67`, `L318`) | **Adoptada** | La tabla de equivalencias es de T-N8.0.2, su dueño; el documento la arma en `03-Metodos-Y-Marcos/` (EJ-N8.12). No reemplaza la tabla de `ART` §3.2 ni la de resultados de EJ-N8.10 |

Además, la [MC] de `DEV:L28` dice que el mapa «suma los hitos de PMBOK y PRINCE2». Se verificó en la tesela `t10` (x≈120, y≈705-785), abierta hoy: «Es un concepto de gestión de proyectos PMBOK, PRINCE2, metodologías tradicionales» [E2]. R5 §1.4 no lo transcribía.

## 5. Lo que no cambia y por qué

- **Las unidades, los temas y las preguntas de N7.** El descenso es el mismo en las dos líneas (`DEV:L67`).
- **El ciclo de N8 (K7) y sus trece preguntas.** T-N8.0.3 ubica por artefacto y no repite ninguna identificadora.
- **El núcleo de K-N8.1.** Deja de ser un nivel y queda como recomendación para la ruta de la PPS (§3.9).
- **Los agentes por capa** siguen fuera (K19).
- **Que la guía 3 cierre con sus pruebas** (`DEV:L242-L244`) es de ENM-A, y **las láminas y el árbol**, de ENM-C. Aquí sólo se nombran sus piezas: EJ-N8.11 y EJ-N8.12.

## 6. Efecto sobre los documentos de detalle

- **`CT/ARTIFACTs/Temas/08-Desarrollo-Asistido-IA-SDD.md`:** quedan desactualizadas §1.4 (fuera), §1.5 (orden), §2 (el mapa y la cadena no tienen el puente), §3.0 (nivel), §3.2 (T-N8.2.1 y T-N8.2.2), §3.3 (T-N8.3.2), §3.4 (T-N8.4.3) y §4.1 (ejemplos). Falta una sección nueva, U-N8.0.
- **`CT/ARTIFACTs/Temas/07-Desarrollo-Tradicional-Scrum.md`:** §1.1 (el nivel de producto de U-N8.0), §4 (EJ-N7.1) y §6 (relación con N8).

## 7. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `DEV`, folio 011, N7, N8 y `ART`, en las líneas citadas | Decisiones, propuestas y lo que dice hoy |
| R5 §1.2-§1.4; tesela `t10` | Los pasos del mapa-simple y PMBOK y PRINCE2 |
| `DOC-SDD:L32`, `L48`, `L56` | Qué es SDD, que no es cascada y la autoridad del asistente |
| `MET:L28-L30`, `L92-L96`, `L138-L140`; `MPS:L647-L656`; N11 L60-L66 y §4.2-§4.3 | Skill, agente, memoria, sus dueños y la cadena de la casa |
| `MEM` (2026-12-08): «Who writes it \| You \| Claude» | Quién escribe `CLAUDE.md` y quién la memoria automática |
| Repositorios del fabricante (fila «Versiones» de §0) | Las versiones de Claude Code, Spec Kit y OpenCode |
| `CURSO` (2026-12-08): «Before any one feature, you write a short document of persistent rules»; «Find a gap while building? Go back, fix the spec, then continue»; «The agent maintains its own task list; you supervise it»; «just ask for it. Skip the plan» | El ciclo del nivel de porción |
| `CC-EXT` (2026-12-08): CLAUDE.md, «Persistent context loaded every conversation»; Subagent, «Isolated execution context that returns summarized results»; Skills, «Descriptions at start, full content when used» | Las piezas, con fuente oficial |

**Investigación propia:** una búsqueda y dos páginas abiertas, más la descarga de `CURSO`. Banco de consultas (R5): «Claude Code docs skills SKILL.md subagents memory CLAUDE.md» encontró `CC-EXT`.

## 8. Lo que revisé y está bien

1. Los dos niveles tienen apoyo en la casa: `DOC-SDD:L48` (spec por porción) y `MPS:L647-L656` (de la visión al sprint).
2. El orden regla → API → pantalla de N8 (`PC:L232`) vale igual para las tareas que genera el agente.
3. Las secciones de `spec.md` del [MC] coinciden una a una con las de `CURSO`.

## Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | comisión constructora ENM-B | Primera versión |
| 1.1 | 2026-12-08 | aplicador ENM-B (carta 028) | Aplicación de la refutación, H-ENM-B.1 a H-ENM-B.12, todos aplicados. H1: composición de la parte 2 por ID (§3.7). H2 y H11: U-N8.5 sale; las piezas se usan en N8 y se construyen en N11 (§2, §3.1, §3.2, §3.4, §3.5, §3.6, §4); EJ-N8.13 y EJ-N8.14 se retiran y sus IDs no se usan. H3: versiones de Claude Code, Spec Kit y OpenCode (§0). H4: ancla de quién escribe la memoria, `MEM` y `MET:L30` (§2, §3.6, §7). H5: la fila del plan, anclada en la fase 4 del curso (§3.2). H6: la columna «Mapa-simple» separa lo que no está en el mapa (§3.2). H7: T-N7.4.3 citada tal cual, y la historia elegida como decisión de la enmienda (§2.1, §3.2). H8: EJ-N8.10 compara la misma porción y se declara ilustrativa (§3.10). H9: fichas de tema completas y preguntas partidas (§3.2). H10: resumen del nivel de producto, glosa de la constitución y definición del subagente en su primer uso (§2.1, §3.2). H12: el anexo B cierra «mapa-medio», L-1 en `DEV:L81-L83`, marcas de la regla 7, EJ-N8.15 puntual (§1, §3.9, §3.10) |

Sigue: integración de la versión 2.0 (WF4b) · presidencia
