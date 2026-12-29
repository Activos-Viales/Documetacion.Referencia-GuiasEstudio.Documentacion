| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N7 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §0 (Mapa de carga, fila «Sos una comisión»), §2.2 (clase «Diseño de una norma o decisión»: fuentes externas, sin cláusulas inventadas), §3.2, §3.3 («Caso que funciona antes que diseño», «Comportamiento no es restricción»), §4 y §5.2. De `Rule-Escalas-De-Juicio.md`: §3.3 y §3.4 |
| Forma aplicada | `10-Metodo-Preguntas-Forma-Y-Produccion.md` §4, §5 y §6 |

# N7 — Desarrollo tradicional: disciplinas, Scrum y del problema a la tarea

## Índice

0. [Convención de anclas](#0-convención-de-anclas)
1. [Propósito y alcance del núcleo](#1-propósito-y-alcance-del-núcleo)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas)
4. [Plan de unidades](#4-plan-de-unidades)
5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos)
6. [Dependencias](#6-dependencias)
7. [Contradicciones asignadas (K8, K9, K10)](#7-contradicciones-asignadas-k8-k9-k10)
8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia)
9. [Fuentes](#9-fuentes)
10. [Lo que revisé y está bien](#10-lo-que-revisé-y-está-bien)
11. [Preguntas abiertas](#11-preguntas-abiertas)
12. [Control de cambios](#12-control-de-cambios)

## 0. Convención de anclas

Raíz `/vm_ext/workspaces/workspace-dev`. Rigen los prefijos de `00-Nucleos-Y-Cohesion.md` §0 (`CT/`, `IN/`, `LD/`, `P:`, `KB/`), más estos:

| Sigla | Ruta |
| --- | --- |
| `TDS` | `IN/Temario-Desarrollo-Software.md` |
| `tXY` | tesela `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/local/mapa-simple-tile-XY.png`, «tXY x,y» como en R5 §0 |
| `PC`, `PA`, `PG` | `P:indexes/01_PLAN-CUERPO.md`, `P:indexes/02_PLAN-ANEXOS.md`, `P:indexes/05_GLOSARIO-Y-REFERENCIAS.md` |
| `IDI` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md` |
| `SGD` | `LD/Guides/Metodologia-Agiles/Scrum-Guide/` |
| `EG`, `CE1`, `GJ` | `SGD/Estudio-Guide.md`, `SGD/Caso-De-Estudio-1-Guide.md`, `SGD/guia-organizacion-proyecto-jira.md` |
| `JG` | `SGD/ Metodologias-Agiles-Jira-Guide.md` (el nombre empieza con un espacio; `ls` 2026-12-06) |
| `MD` | `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/80-Metodos-Agiles/Manifiesto-y-Documentacion.md` |
| `SG` | https://scrumguides.org/scrum-guide.html (2026-12-06). Las citas que no vienen de R6 §4 las extraje con WebFetch ese día |

Las teselas existen [E1: `find … -name 'mapa-simple-tile*'` lista 00, 01, 10, 11, 20 y 21]. Abrí `t11` y `t21`: sus citas son E2. Las de las demás teselas vienen de R5 §1 y valen como C hasta que se abran (`Rule-Escalas-De-Juicio.md` §3.4, regla 4).

## 1. Propósito y alcance del núcleo

### 1.1 Foco y relación con los tres focos

N7 es el foco B: «Desarrollo de software tradicional con metologias traccionales» aplicado al «estandar de arquitectura .NET» (`002` §1, F5) [E4]. Enseña a descender de un problema a las tareas del equipo, que es el recorrido del mapa: «cómo se desciende desde una necesidad del negocio hasta las tareas que implementa el equipo» (R5 §1.1).

- **Con A (N1):** N7 le entrega historias y tareas por capa (`00-Nucleos-Y-Cohesion.md` §3, «historias, dominio»).
- **Con C (N8):** N7 es el contraste. La historia con su criterio de aceptación es el par de la spec y su verificación (`00-…` §2, N8, «Por qué»).

### 1.2 Capacidades del proyecto que cubre

- **Capacidad 12 de R1 §3:** las historias con criterios «dado, cuando, entonces» (`PC:L338`) [E2]. El modelo de dominio es de N1 y N2.
- **Objetivos de formación** 2, «modelo, catálogo e historias con criterios verificables», y 6, «equipo con control de versiones, revisión entre pares e integración frecuente», en la parte de organización del equipo (`PC:L153`) [E2]. Git es de N6.
- **Tarea 4:** «Lista priorizada (compromiso, Bloques 1–3, horizonte); tres incrementos …; definición de terminado (Anexo B); riesgos» (`PC:L340`) [E2].

### 1.3 Escenarios, contextos y actores

- **Escenario propio:** E7, «Del problema a las tareas del equipo».
- **Caso conducido:** E1 → E2, el tramo con superficie y el bacheo. Es el caso único que N10 fija para toda la guía (`10-…` §3.5), y N7 lo recorre desde el problema.
- **Contextos:** C1 (B frente a C) y C3 (60 h, Bloques 1 y 2, Bloque 3; `PC:L178-L179`).
- **Actores:** el lector es el practicante. Los tutores aprueban la lista priorizada (`PA:L387`) [E2]. Los roles de los ejemplos (R1 §5) son los actores de las historias.
- **Responsabilidades de Scrum:** «Scrum defines three specific accountabilities within the Scrum Team: the Developers, the Product Owner, and the Scrum Master.» (`SG`). Se mapean a los actores de `00-…` §1.3 así:
  - **Developers:** los practicantes, que construyen cada incremento.
  - **Product Owner:** `SG` lo hace «accountable for effective Product Backlog management». El análogo más cercano es la aprobación de la lista priorizada por el «Tutor de la entidad con el de la facultad» (`PA:L387`) [E2]. Es un análogo parcial y la equiparación es criterio de esta aplicación.
  - **Scrum Master:** sin análogo. El Plan no nombra ninguna de las tres responsabilidades [E1: `grep -rn -i 'scrum master\|product owner' P:indexes/`, sin resultados, 2026-12-06]. Se nombra como vocabulario de `SG`, sin rol en el proyecto.

### 1.4 Qué queda fuera

- Lo que N7 entrega a otros núcleos: arquitectura (N1), aceptación automatizada (N5), ramas y CI (N6) y SDD (N8).
- **Herramientas de gestión:** el Plan sólo dice «Incidencias + canal» (`PA:L281`). Jira (`GJ`) queda como lectura opcional.
- **Kanban, XP, Lean, PRINCE2, PMBOK, RUP y los demás marcos** (`TDS:L104-L116`) y las diez disciplinas relacionadas (`TDS:L87-L98`). Se nombran en el panorama y no tienen unidad propia, porque el Plan no los usa (R1 §7).

## 2. Voces de la comisión

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-AGI | El contenido de Scrum, anclado en `SG` y no en el mapa (K9). Épica, historia e hito como prácticas complementarias (K10) | Que el mapa sea fuente del contenido de Scrum |
| V-ACA | Los niveles por la tabla de N10 §5.4 y el orden por dependencia del mapa (R5 §1.3) | Que los eventos del Sprint vayan como esenciales: el Plan no los pide |
| V-NET | Tareas por capa con las capas del Plan, «dominio, aplicación, infraestructura, API, panel» (`PC:L339`) | Leer «Crear tabla SQL, Crear API, Crear pantalla» (`t21` 588,328-361) como tareas sueltas, sin su historia |
| V-UX | «Descubrir funcionalidades» (R5 §1.2, paso 4 bis), anclado en «Minuta, guion y entrevistas» (`PA:L384`) | Que las historias «Quiero…» de la idea (`IDI:L220-L283`) reemplacen a la entrevista |
| V-COO | Los hitos por horas (`PC:L382-L403`) y la rutina asincrónica (`PA:L279-L282`) | Enseñar el Sprint con duración fija como si fuera la organización del proyecto: «hitos y encuentros se fijan en horas, no en fechas» (`PG:L46`) |

**Desacuerdos y su resolución:**

1. **V-AGI y V-ACA, sobre el nivel del Sprint.**
   - El Plan cita la Scrum Guide [25] cuatro veces: «An. B L1566 · D.2 L1785 · An. I L2347, L2363» (`PG:L216`) [E2]. Son la definición de terminado y el incremento del glosario (`PG:L43-L44`) y las «historias de los bloques sólo listadas [25]» de la tarea 2 (`PA:L304`) [E2], que es refinamiento (T-N7.5.2). R1 §7 (L158) dice «sólo» y arrastra el mismo error; la ficha no se toca.
   - El Plan tiene además análogos de dos eventos. La rutina de sesión, «dejar en la incidencia qué hizo, qué falta, qué necesita» (`PA:L279`), con la reunión de seguimiento de «≤ 30 min cada 8 h trabajadas» (`PA:L282`), cumple la función del Daily Scrum. El Encuentro 3, «compromiso validado» (`PC:L387`), cumple la de la Review [E2].
   - Por la tabla de N10 §5.4 son esenciales el incremento, la definición de terminado, el objetivo del período, el Daily Scrum y la Review, porque el compromiso usa sus análogos. Sprint Planning, Sprint Backlog y Retrospective no tienen análogo en el Plan: son opcionales, y la tensión con F5-B se eleva (§7, K8).
2. **V-NET y V-AGI, sobre las tareas.** El Plan pide porciones verticales, «cada practicante, una funcionalidad que atraviesa todas las capas» (`PC:L255`) [E2]. La tarea se enseña colgada de su historia y ordenada por la definición de terminado: regla con pruebas, API y después pantalla (`PA:L239`, puntos 2 y 3) [E2]. El mapa ya lo sostiene en su par malo/bueno, «Malo: Login, API, Base de datos» (R5 §1.2, paso 9).
3. **V-UX y V-AGI, sobre el descubrimiento.** El novel hace una entrevista simulada con un compañero que actúa un rol de R1 §5, y después contrasta lo que descubrió con las historias de la idea. Es criterio de esta comisión [C: funda una pregunta al piloto de N10 §8.2].

## 3. Mapa conceptual y cadena de preguntas

### 3.1 Mapa conceptual

```mermaid
flowchart TD
  D[U-N7.1 Disciplinas y marcos] -.ubica.-> P
  P[Problema] --> V[Visión] --> PG[Product Goal] --> E[Épicas]
  E --> DF[Descubrir funcionalidades] --> H[Historias con criterios]
  E --> AT[Análisis técnico] --> TT[Trabajo técnico<br/>sin historia]
  H --> T[Tareas por capa<br/>de la historia]
  H & TT --> PB[Product Backlog]
  RF[Refinamiento:<br/>actividad continua] -.-> PB
  PB --> SP[Sprint Planning] --> SB[Sprint Backlog:<br/>Goal + ítems + plan]
  T -.plan.-> SB
  SB --> DS[Daily Scrum:<br/>rutina de sesión] --> I[Incremento con<br/>definición de terminado]
  I --> RV[Review: Encuentro] --> RT[Retrospective]
  RV & RT -.se realimenta.-> PB
  I --> M[Hito: Encuentro por horas]
```

Las flechas siguen el diagrama del mapa (R5 §1.3), con cuatro cambios:
- el Sprint Goal va dentro del Sprint Backlog, como dice `SG` (§7, K9);
- el refinamiento es una actividad continua y no un paso después de la Retrospective (§7, K9);
- el Daily Scrum, que el mapa no tiene, se suma porque el Plan usa su análogo (§2, desacuerdo 1);
- el hito queda fuera de la cadena de trabajo, porque «No es trabajo» (R5 §1.4).

El trabajo técnico sin historia y la tarea de una historia van separados (T-N7.4.2).

### 3.2 Cadena de preguntas sobre el caso conducido

Cada paso sigue la secuencia de N10 §3.1. Las preguntas son las del mapa (R5 §1.2), ajustadas a `SG` donde el mapa lo contradice (§7, K9), y las respuestas, del Plan.

La columna «Etapa» ubica cada paso en las seis etapas de `TDS` §4 (`TDS:L122-L142`) [E2]: 1, identificación y comprensión del problema; 2, formulación de la solución; 3, planificación y organización; 4, construcción e implementación; 5, verificación y evaluación; 6, evolución y mejora continua. La fuente aclara: «las etapas pueden solaparse y retroalimentarse» (`TDS:L146`) [E2]. Asignar cada paso a una etapa es criterio de esta aplicación, por las disciplinas que `TDS` pone en cada una (`TDS:L124-L144`).

| Paso | Etapa | Pregunta que identifica | Respuesta vial | Qué no es | Artefacto |
| --- | --- | --- | --- | --- | --- |
| Problema | 1 | ¿Qué problema queremos resolver? | «Reemplazar el SAER por un sistema web propio, abierto y documentado, mantenible sin proveedor» (`PC:L100`) [E2] | La solución: todavía no nombra pantallas (criterio de esta comisión) | Enunciado |
| Visión | 2 | ¿Qué producto imaginamos para resolverlo? | «sistema web propio … que releve la red, evalúe su estado, la priorice … y arme un plan anual básico» (`PC:L151`) [E2] | El objetivo de esta etapa: la visión abarca seis | Frase de visión |
| Product Goal | 2 | ¿Cuál es el gran objetivo del producto en esta etapa? | «Iniciar el módulo de red vial e inventario (etapa base)» (`PC:L152`) [E2] | Una lista de funcionalidades | Objetivo de etapa |
| Épica | 2 | ¿Qué grandes capacidades necesita el producto? | Los objetivos de producto funcionales: 1, 3, 4 y 6 (`PC:L158`, `L160`, `L161`, `L163`) [E2]. Los otros tres no son una «capacidad funcional» (`EG:L70`): el 2, «Fecha y autor automáticos de toda escritura» (`PC:L159`), es un requisito transversal; el 5, «Contenedores, respaldo y restauración probados…» (`PC:L162`), un entregable de operación y traspaso; el 7, «Estudio de factibilidad» (`PC:L164`), un estudio. Los rótulos son criterio de esta aplicación | Una historia que cabe en un período: la épica es «a large user story that cannot be delivered as defined within a single iteration» (R6 §4.1) | Capacidades |
| Historia | 1 | ¿Qué puede hacer un usuario concreto? (R5 §1.4) | A CONSTRUIR (EJ-N7.7), «completas para el compromiso» (`PC:L338`) | Una tarea ni una tecnología (`CE1:L66-L67`) | Historia con criterios |
| Tarea | 3 | ¿Qué trabajo de implementación hace falta? | A CONSTRUIR (EJ-N7.9), en el orden de `PA:L239` | Algo único: «una historia no genera una única tarea técnica» (R5 §1.4). Tampoco el trabajo técnico sin historia (`GJ:L70`) | Tareas por capa |
| Product Backlog | 3 | ¿Qué trabajo conocido existe para hacer evolucionar el producto? | «Lista priorizada (compromiso, Bloques 1–3, horizonte)» (`PC:L340`) [E2] | «el Product Backlog no es un plan completo del proyecto» (`t11` 521,145) [E2] | Lista ordenada |
| Sprint | 3 | ¿Qué subconjunto de ese trabajo vamos a completar ahora? (R5 §1.2) | El tramo hasta el próximo Encuentro (`PC:L382-L389`) [E2]. Leerlo como Sprint es criterio de esta aplicación, coherente con el «objetivo del período» de U-N7.6 | Una fecha: «hitos y encuentros se fijan en horas, no en fechas» (`PG:L46`) [E2] | Período |
| Sprint Planning | 3 | ¿Por qué es valioso este Sprint, qué se hará y cómo se hará? (recuadro del mapa, `t20` 787,55-144, vía R5 §1.4; `SG`) | A CONSTRUIR (EJ-N7.6) | La selección sin el porqué: la pregunta del paso 8 del mapa, «¿Qué trabajo vamos a realizar en este Sprint y cómo vamos a hacerlo?» (R5 §1.2), omite el «Why» de `SG` | Sprint Backlog |
| Sprint Goal | 3 | ¿Qué valor concreto queremos entregar al finalizar este Sprint? (`t20` 729,207, vía R5 §1.2) | Para el primer período, el compromiso «sin datos espaciales» (`PC:L340`) [E2] | «No es una lista de tareas.» «Es un resultado.» (R5 §1.2) | Objetivo del período |
| Sprint Backlog | 3 | ¿Qué plan reúne el porqué, el qué y el cómo de este Sprint? (de esta aplicación, ajustada a `SG`: «composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how)», R5 §7) | A CONSTRUIR (EJ-N7.6) | Sólo el trabajo: la pregunta del paso 10 del mapa, «¿Cuál es el trabajo comprometido para cumplir el Sprint Goal?» (`t21` 445,91) [E2], deja el Goal fuera | Goal + ítems + plan |
| Daily Scrum | 3 | ¿Cómo vamos hacia el objetivo del período y qué hay que ajustar? (de esta aplicación, desde `SG`: «inspect progress toward the Sprint Goal and adapt the Sprint Backlog as necessary») | La apertura y el cierre de sesión, «dejar en la incidencia qué hizo, qué falta, qué necesita» (`PA:L279`), y la reunión de seguimiento de «≤ 30 min cada 8 h trabajadas» (`PA:L282`) [E2] | La Review: mira el avance, no el resultado del período | Incidencia al día |
| Incremento | 4–5 | ¿Qué versión demostrable sale de este período? (de esta comisión) | El primero es el compromiso «sin datos espaciales» (`PC:L340`), validado en el Encuentro 3 (`PC:L387`) [E2] | Tareas hechas: cuenta sólo lo que cumple `PA:L239` | Versión demostrable |
| Sprint Review | 5 | ¿Qué resultado dio el período y qué se adapta? (de esta aplicación, desde `SG`: «inspect the outcome of the Sprint and determine future adaptations», R6 §4.1) | El Encuentro 3, «compromiso validado» (`PC:L387`) [E2] | El Daily Scrum, que mira el avance; la Retrospective, que mira la forma de trabajar | Compromiso validado |
| Hito | 3 | ¿Qué punto de control indica que se alcanzó un objetivo significativo? (de esta comisión, desde la definición del mapa) | Encuentros a las 16, 32, 51 y 60 h (`PC:L382-L389`) [E2] | «No es trabajo.» «No tiene duración.» (R5 §1.4) | Registro de lo logrado |

La Retrospective y el refinamiento son de la etapa 6. No tienen respuesta vial en esta cadena: sus preguntas van en U-N7.6 y U-N7.5.

## 4. Plan de unidades

Fichas de N10 §5.1 y §5.2. Nivel por N10 §5.4: es esencial lo que necesita el compromiso de 60 h (`PC:L178`), complementario lo de los Bloques 1 y 2 y opcional el resto. La evaluación combina la definición de terminado (`PA:L239`) con la prueba de identificación de N10 §5.5. Todas las unidades son del foco B, escenario E7, sobre el caso E1 → E2.

Cada tema lleva su pregunta identificadora con su «qué no es», como pide N10 §5.2. Las que remiten a un paso de §3.2 se toman de allí. Las que no traen cita son de esta aplicación y las pone a prueba el piloto de N10 §8.2.

### U-N7.1 — Disciplinas, marcos y la idea de «tradicional»

- **Objetivo:** el novel dice qué disciplina estudia cada parte de un problema del proyecto y distingue una disciplina de un marco de trabajo.
- **Prerrequisitos:** ninguno. Es la primera unidad del orden de estudio («N7 (T1–T2) → N1», `00-…` §3).
- **Nivel:** por disciplina, con N10 §5.4.
  - **Esenciales:** Análisis de Negocio, que sostiene la tarea 1 (`PA:L384`); Gestión de Producto, que sostiene U-N7.2 y U-N7.5 con «Visión del producto», «Product Goal» y «Priorización del Product Backlog» (`TDS:L53-L56`) [E2]; y Dirección de Proyectos, que sostiene U-N7.7 con «Hitos», «Dependencias» y «Riesgos» (`TDS:L65-L68`) [E2].
  - **Ingeniería de Software** no se nivela aquí: sus prácticas son de N1, N5 y N6, que fijan su nivel.
  - **Opcionales:** Ingeniería de Sistemas e Ingeniería de Procesos, que no sostienen ninguna tarea del compromiso, y las disciplinas relacionadas (`TDS:L87-L98`).
  - T-N7.1.2, T-N7.1.3 y T-N7.1.4, complementarios.

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.1.1 Seis disciplinas | Sistemas, Software, Análisis de Negocio, Producto, Proyectos y Procesos. Las disciplinas «trabajan sobre distintas dimensiones de un mismo problema» (`TDS:L120`) [E2]. No son un orden de trabajo: el orden lo dan las etapas (T-N7.1.4) | `TDS:L14-L81`, `L120` [E2] |
| T-N7.1.2 Disciplina no es marco | Los marcos «no son disciplinas» (`TDS:L100`). Scrum organiza el trabajo, pero no dice cómo investigar ni cómo demostrar (`TDS:L158`). `SG` lo confirma: «The Scrum framework is purposefully incomplete, only defining the parts required to implement Scrum theory.» | `TDS:L100-L116`, `L158`; `SG` |
| T-N7.1.3 Tradicional frente a Scrum | Lo tradicional define todo al inicio: «"Estos son todos los requisitos, estas son todas las etapas, este es el cronograma."». Scrum asume que «el conocimiento aparece progresivamente» (`t11` 443,234-341) [E2]. Es un contraste, no un juicio de valor | `t11`; `JG:L240-L252`; `MD:L41` [E2] |
| T-N7.1.4 Seis etapas del recorrido | Identificación y comprensión del problema, formulación de la solución, planificación y organización, construcción e implementación, verificación y evaluación, y evolución y mejora continua, cada una con las disciplinas que la trabajan (`TDS:L122-L144`) [E2]. «Esquema conceptual: las etapas pueden solaparse y retroalimentarse.» (`TDS:L146`) [E2]. Es la columna de proceso de B: el descenso de §3.2 se ubica sobre ella. No es una cascada: la fuente dice que se solapan | `TDS:L118-L146` [E2] |

- **Preguntas identificadoras, una por tema:**
  - T-N7.1.1: «¿Quién estudia cómo convertir las necesidades de una organización en soluciones?» Responde Análisis de Negocio (`TDS:L39`), y el novel la generaliza a las otras cinco. Qué no es: un marco de trabajo.
  - T-N7.1.2: «¿Qué dice cómo organizar el trabajo, pero no cómo investigar el problema?» Responde un marco (`TDS:L158`). Qué no es: una disciplina.
  - T-N7.1.3: «¿Qué forma de trabajo intenta definir al inicio todos los requisitos, las etapas y el cronograma?» Responde lo tradicional en el sentido del mapa (`t11` 443,234). Qué no es: Scrum, que asume conocimiento progresivo.
  - T-N7.1.4: «¿En qué tramo del recorrido estamos, del problema a la mejora continua?» Responde una de las seis etapas. Qué no es: una disciplina, que puede trabajar en varias etapas, como Gestión de producto en la 2 y la 6 (`TDS:L128`, `L144`) [E2].
- **Preguntas guía:** ¿Qué disciplina produce cada entregable de T1–T4 (`PA:L384-L387`)? ¿Cuándo no aplica el contraste? Cuando lo decidido de antemano es fijo, como el stack del organismo (`PC:L229-L237`).
- **Metodología:** con B, clasificar por disciplina los entregables de T1–T4. Con C, marcar cuáles reemplaza la spec (insumo de N8).
- **Ejemplos:** EJ-N7.1, EJ-N7.4 y EJ-N7.11.
- **Evaluación:** la prueba de identificación sobre cinco entregables del Plan.

### U-N7.2 — Del problema al Product Goal

- **Objetivo:** el novel redacta el problema, la visión y el Product Goal de la etapa base, anclados en el Plan, y explica qué separa a cada uno de su vecino.
- **Prerrequisitos:** U-N7.1.
- **Nivel:** esencial (tarea 1; objetivo de formación 1, «relevamiento y glosario», `PC:L153`).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.2.1 Problema | La necesidad que justifica el producto. No es la solución | R5 §1.2, paso 1; `PC:L100` |
| T-N7.2.2 Visión | La frase que ancla la priorización: «si la visión se puede aplicar a cualquier producto, es demasiado vaga» (`EG:L64`) [E2] | `EG:L52-L64`; `PC:L151` |
| T-N7.2.3 Product Goal | «The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against.» (R6 §4.1). No es toda la visión: es la etapa | `SG`; `PC:L152` |

- **Preguntas:** las identificadoras son las de los pasos «Problema», «Visión» y «Product Goal» (§3.2), una por tema, con su «qué no es». Guías: ¿mi visión sirve también para otro producto? ¿Qué del Product Goal queda fuera de las 60 h (`PC:L178-L179`)?
- **Metodología:** con B, redactar las tres piezas desde la minuta de la entrevista simulada (§2, desacuerdo 3). Con C, son la entrada de la constitución y la spec (N8). La idea ya abre con «¿Qué problema queremos resolver?» (`IDI:L9-L15`) [E2].
- **Ejemplos:** EJ-N7.2, EJ-N7.5 y EJ-N7.6.
- **Evaluación:** el punto 6 de `PA:L239`, la documentación al día, y la prueba de identificación.

### U-N7.3 — Épicas, descubrimiento e historias con criterios de aceptación

- **Objetivo:** el novel descompone una épica en historias con rol, acción y beneficio, escribe sus criterios «dado, cuando, entonces» y corrige una historia mal escrita.
- **Prerrequisitos:** U-N7.2.
- **Nivel:** esencial (tarea 2, `PC:L338`).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.3.1 Épica | «An epic is a large user story that cannot be delivered as defined within a single iteration» (Agile Alliance, R6 §4.1). Para LD es «una capacidad funcional completa del sistema» (`EG:L70`) [E2]. No es una historia que cabe en un período. Tampoco todo objetivo de producto es una épica: un requisito transversal o un estudio no lo son (§3.2, paso «Épica»). **No está en la Scrum Guide** (K10) | R6 §4.2; `EG:L70` |
| T-N7.3.2 Descubrir funcionalidades | Reuniones con usuarios que dan enunciados «Quiero…» por rol (R5 §1.2, paso 4 bis). En el proyecto es la entrevista de T1 | `PA:L384`; `IDI:L220-L283` |
| T-N7.3.3 Historia de usuario | «Requisito desde la perspectiva de quien usa el sistema, con sus criterios de aceptación» (`PG:L67`) [E2]. No nombra tecnología: «❌ "quiero usar el queryparam …"» frente a «✅ "quiero seleccionar un documento para imprimirlo como ticket"» (`CE1:L66-L67`) [E2]. **No está en la Scrum Guide** | `PG:L67`; `EG:L86-L96` |
| T-N7.3.4 Criterio de aceptación | «Condición verificable con la forma «dado, cuando, entonces»» (`PG:L69`) [E2]. Es la entrada de N5 | `PG:L69`; `PA:L239`, punto 1 |

- **Preguntas identificadoras, una por tema:**
  - T-N7.3.1 y T-N7.3.3: las de los pasos «Épica» e «Historia» (§3.2), con su «qué no es».
  - T-N7.3.2: «¿Cómo sabemos qué necesita cada rol del sistema?» Responde descubrir funcionalidades con los usuarios. Qué no es: copiar las historias «Quiero…» de la idea (§2, desacuerdo 3).
  - T-N7.3.4: «¿Cómo sabe un compañero que la historia está cumplida?» (de esta comisión, desde `PA:L239`, punto 1). Qué no es: la definición de terminado, que es común a toda historia (`PG:L43`).
- **Preguntas guía:** ¿El actor es un rol o un componente técnico (`CE1:L56`)? ¿Cada criterio se puede demostrar ante un compañero? ¿Cuándo no aplica? Con trabajo técnico sin historia, que el mapa separa como «Análisis Técnico» (R5 §1.3) y Jira llama «Task» (`GJ:L70`; T-N7.4.2).
- **Metodología:** con B, corregir `CE1:L39-L41` y después escribir las historias del tramo con superficie. Con C, la historia y su criterio pasan a ser la spec y su verificación (N8).
- **Ejemplos:** EJ-N7.3, EJ-N7.5 y EJ-N7.7.
- **Evaluación:** el punto 1 de `PA:L239`, «criterios de aceptación demostrados ante un compañero».

### U-N7.4 — De la historia a la tarea técnica

- **Objetivo:** el novel descompone una historia del compromiso en tareas por capa que forman una porción vertical, ordenadas por la definición de terminado.
- **Prerrequisitos:** U-N7.3 y la lista de capas del Plan (`PC:L339`). El contenido de cada capa es de N1 (§6).
- **Nivel:** esencial (tarea 6, «Cada caso de uso en todas las capas, API probada antes que la pantalla», `PC:L342`).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.4.1 Análisis funcional y técnico | «el análisis funcional y técnico ocurren en paralelo»: no es una fase posterior | R5 §1.4 |
| T-N7.4.2 Tarea técnica | Dos sentidos que no se mezclan. La **tarea de una historia** es su descomposición técnica: en Jira, la «Sub-task», «Descomposición técnica de una Story o Task» (`GJ:L72`) [E2]; «una historia no genera una única tarea técnica» (R5 §1.4). El **trabajo técnico sin historia** es la «Task (Tarea técnica)»: «Trabajo que no tiene valor directo para el usuario final pero es necesario para el proyecto» (`GJ:L70`) [E2], el «Trabajo Técnico» que sale del «Análisis Técnico» del mapa (R5 §1.3). En N7, «tarea» sin más es la de una historia | R5 §1.3, §1.4; `GJ:L70-L72` |
| T-N7.4.3 Porción vertical | «una funcionalidad que atraviesa todas las capas» (`PC:L255`) [E2]. No es repartir el trabajo por capa entre personas | `PC:L255`; `PG:L48` |

- **Preguntas identificadoras, una por tema:**
  - T-N7.4.1: «¿Qué análisis corre mientras se escriben las historias, y de dónde sale el trabajo técnico?» Responde el análisis técnico, en paralelo con el funcional (R5 §1.4). Qué no es: una fase posterior.
  - T-N7.4.2: la del paso «Tarea» (§3.2). Qué no es: el trabajo técnico sin historia.
  - T-N7.4.3: «¿Qué unidad de trabajo atraviesa todas las capas y entrega una funcionalidad?» Responde la porción vertical (`PC:L255`). Qué no es: repartir el trabajo por capa entre personas.
- **Preguntas guía:** ¿Qué tarea prueba la regla sin base ni pantalla (`PA:L239`, punto 2)? ¿Cuál expone la API antes que la pantalla (punto 3)? ¿Cuándo no aplica? En el esqueleto de T5, que se reparte por referente (`PC:L341`).
- **Metodología:** con B, la lista de tareas de «tramo con superficie», revisada por un compañero. Con C, la compara N8 con el `tasks.md`.
- **Ejemplos:** EJ-N7.9.
- **Evaluación:** los puntos 2 y 3 de `PA:L239`.

### U-N7.5 — Product Backlog, priorización e incrementos

- **Objetivo:** el novel ordena el backlog vial en compromiso, Bloques 1 y 2, Bloque 3 y horizonte, y dice qué demuestra cada incremento.
- **Prerrequisitos:** U-N7.3 y U-N7.4.
- **Nivel:** esencial (tarea 4, `PC:L340`). DoR es opcional (ver abajo).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.5.1 Product Backlog | «an emergent, ordered list of what is needed to improve the product» (R6 §4.1). «no es un plan completo del proyecto» (`t11` 521,145) | `SG`; R5 §1.2, paso 7 |
| T-N7.5.2 Refinamiento | «the act of breaking down and further defining Product Backlog items» (R6 §4.1). Lo que se puede terminar en un Sprint queda «deemed ready for selection» (`SG`). No es un evento ni un paso después de la Retrospective: «This is an ongoing activity to add details, such as a description, order, and size.» (`SG`; K9). En el Plan, la tarea 2 deja las «historias de los bloques sólo listadas [25]» (`PA:L304`) [E2]: es la cita de la Scrum Guide que corresponde a este tema | `SG`; `PA:L304` |
| T-N7.5.3 Incremento y terminado | «Versión demostrable al cierre de un período de desarrollo» (`PG:L44`) [E2]. «The moment a Product Backlog item meets the Definition of Done, an Increment is born.» (`SG`). La definición del proyecto tiene seis puntos (`PA:L239`) | `PG:L43-L44`; `PA:L239`; `SG` |

- **Preguntas identificadoras, una por tema:**
  - T-N7.5.1 y T-N7.5.3: las de los pasos «Product Backlog» e «Incremento» (§3.2), con su «qué no es».
  - T-N7.5.2: «¿Qué actividad continua agrega detalle, orden y tamaño a los ítems hasta que se pueden elegir?» Responde el refinamiento (desde `SG`). Qué no es: un evento al final del período (K9).
- **Preguntas guía:** ¿Qué entra al compromiso según `PC:L178`? ¿Qué ítem no cumple la definición de terminado? ¿Cuándo no rige el orden por valor? Cuando una dependencia obliga, como la geometría a las 68 h (`PC:L399`).
- **Metodología:** con B, armar la lista priorizada en pares, como en T4. Con C, la prioridad elige qué porción pasa primero por SDD (N8). La DoR de LD (`EG:L114`) va como opcional: la Scrum Guide no la nombra, según el extractor (SIN VERIFICAR contra el HTML crudo).
- **Ejemplos:** EJ-N7.2 y EJ-N7.8.
- **Evaluación:** la lista de T4 y los seis puntos de `PA:L239` aplicados a un ítem.

### U-N7.6 — El Sprint: Planning, Goal, Backlog, Daily Scrum, Review y Retrospective

- **Objetivo:** el novel separa el porqué (Goal), el qué (ítems) y el cómo (plan) dentro del Sprint Backlog, reconoce el Daily Scrum y la Review en la rutina y los Encuentros del Plan, y dice para qué sirve la Retrospective.
- **Prerrequisitos:** U-N7.5.
- **Nivel:** por N10 §5.4, es esencial lo que el compromiso usa.
  - **Esenciales:** el Sprint Goal, porque el Encuentro 3 valida un resultado (`PC:L387`); el Daily Scrum, porque la rutina de sesión y seguimiento es del compromiso, con un costo de «~9 h de 60» (`PA:L282`) [E2]; y la Review, por el mismo Encuentro 3.
  - **Opcionales**, y se elevan (§7, K8): Sprint Planning, Sprint Backlog y Retrospective, que no tienen análogo en el Plan [E1 para la Retrospective: `grep -rn -i -c 'retrospec' P:indexes/` da 0 en los seis índices, 2026-12-06].

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.6.1 Sprint Planning | «Why is this Sprint valuable?» · «What can be Done this Sprint?» · «How will the chosen work get done?» (R6 §4.1). No es sólo seleccionar trabajo: empieza por el porqué | `SG` |
| T-N7.6.2 Sprint Goal | «The Sprint Goal is the single objective for the Sprint.» (R6 §4.1). «No es una lista de tareas.» (R5 §1.2) | `SG`; R5 |
| T-N7.6.3 Sprint Backlog | «composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what)» (R6 §4.1). «a plan by and for the Developers» (`SG`). No está separado del Goal (K9) | `SG` |
| T-N7.6.4 Daily Scrum | «The Daily Scrum is a 15-minute event for the Developers of the Scrum Team.» «The purpose of the Daily Scrum is to inspect progress toward the Sprint Goal and adapt the Sprint Backlog as necessary» (`SG`). En el Plan cumplen esa función la apertura y el cierre de sesión, «dejar en la incidencia qué hizo, qué falta, qué necesita» (`PA:L279`), y la reunión de seguimiento de «≤ 30 min cada 8 h trabajadas» (`PA:L282`) [E2]. No es la Review | `SG`; `PA:L279-L282` |
| T-N7.6.5 Sprint Review | «inspect the outcome of the Sprint and determine future adaptations» (R6 §4.1). En el Plan cumple esa función el Encuentro 3, «compromiso validado» (`PC:L387`) [E2]. No es el Daily Scrum | `SG`; `PC:L382-L389` |
| T-N7.6.6 Sprint Retrospective | «plan ways to increase quality and effectiveness» (R6 §4.1). El Plan no tiene un análogo. No es la Review: mira la forma de trabajar, no el producto | `SG` |

- **Preguntas identificadoras, una por tema:**
  - T-N7.6.1 a T-N7.6.5: las de los pasos «Sprint Planning», «Sprint Goal», «Sprint Backlog», «Daily Scrum» y «Sprint Review» (§3.2). Las de los pasos 8 y 10 del mapa no se toman tal cual: se ajustan a `SG` (§7, K9).
  - T-N7.6.6: «¿Cómo trabajamos mejor el próximo período?» Responde la Retrospective (desde `SG`, «plan ways to increase quality and effectiveness»). Qué no es: la Review, que inspecciona el resultado.
- **Preguntas guía:** ¿Mi Goal es un resultado o una lista («Malo: Login, API, Base de datos»)? ¿Qué dejé en la incidencia al cerrar la sesión, y qué cambió del plan? ¿Cuándo no aplica el Sprint? En un plan por horas (`PG:L46`).
- **Metodología:** con B, reescribir el objetivo del primer incremento como Sprint Goal. Con C, N8 muestra qué evento cambia.
- **Ejemplos:** EJ-N7.1, con la corrección de K9, y EJ-N7.11.
- **Evaluación:** la prueba de identificación entre Goal, ítems y plan, y entre Daily Scrum y Review; el punto 6 de `PA:L239`, «documentación y registro de avance al día».

### U-N7.7 — Hitos, dependencias y riesgos en un plan por horas

- **Objetivo:** el novel ubica su porción en los Encuentros, declara dependencias y riesgos y distingue un hito de una tarea.
- **Prerrequisitos:** U-N7.5.
- **Nivel:** esencial. Los Encuentros son del compromiso (`PC:L382-L389`) y T4 pide riesgos (`PC:L340`).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.7.1 Hito | «A significant point or event in the project.» (PMI 2008) y «A scheduled event used to measure progress.» (IEEE 1998), vía SEBoK (R6 §4.1). «No es trabajo.» (R5 §1.4). **No está en la Scrum Guide** | R6 §4.2; `TDS:L65` |
| T-N7.7.2 Plan por horas | «hitos y encuentros se fijan en horas, no en fechas» (`PG:L46`) [E2] | `PC:L382-L403` |
| T-N7.7.3 Dependencias y riesgos | «Dependencias» y «Riesgos» de Dirección de Proyectos (`TDS:L67-L68`). En el Plan, la primera integración aprobada a las 36 h es previa al incremento (`PC:L385`) | `TDS:L61-L69`; `PC:L385-L386` |

- **Preguntas identificadoras, una por tema:**
  - T-N7.7.1: la del paso «Hito» (§3.2), con su «qué no es».
  - T-N7.7.2: «¿En qué unidad fija el proyecto sus puntos de control?» Responde las horas acumuladas (`PG:L46`). Qué no es: un calendario por fechas.
  - T-N7.7.3: «¿Qué tiene que pasar antes para que mi porción avance, y qué podría impedirlo?» Responde las dependencias y los riesgos. Qué no es: una tarea, porque no se ejecuta sino que se declara y se vigila.
- **Preguntas guía:** ¿Qué hora acumulada fija mi próximo contraste (`PC:L386`)? ¿A quién frena mi atraso?
- **Metodología:** con B, un `gantt` en mermaid de la porción propia. Con C no cambia nada, y se dice.
- **Ejemplos:** EJ-N7.10.
- **Evaluación:** el punto 6 de `PA:L239`, el registro de avance al día.

## 5. Tabla consolidada de ejemplos

Rutas existentes verificadas con `ls` el 2026-12-06. El último commit de LD en `Guides/Metodologia-Agiles/` es `82b2fe1` (2026-09-28), y `git status` no muestra cambios ahí [E1].

| Id | Tema | Tipo | Estado | Ruta o descripción | Escenario | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N7.1 | T-N7.1.3, U-N7.6 | puntual | existente | `IN/mapa-simple.bmp` | E7 | Forma del descenso; el dominio de reclamos no se copia (K13) |
| EJ-N7.2 | U-N7.2, U-N7.5 | puntual | existente | `EG`: visión, épicas, backlog, DoR y DoD; ejemplos A a C (`EG:L148`, `L257`, `L363`) | E7 | Patrón en cuatro pasos, con dominios ajenos |
| EJ-N7.3 | T-N7.3.3 | puntual | existente | `CE1`: historias malas y corregidas (`L39-L41`, `L85-L92`) | E7 | Malo frente a bueno |
| EJ-N7.4 | T-N7.1.3 | puntual | existente | `JG:L240-L252`: Waterfall frente a Ágil | E7 | Contraste tradicional |
| EJ-N7.5 | T-N7.3.2 | puntual | existente | `IDI:L220-L283` («Quiero…»); `IDI:L285-L305`, que la idea rotula «ilustrativo, no son datos reales» | E5, E6 | Insumo del descubrimiento; trata de relevamiento y no de inventario (K14) |
| EJ-N7.6 | U-N7.2 a U-N7.5 | integración | A CONSTRUIR | El descenso vial completo de §3.2 | E7 → E1, E2 | Columna de proceso del caso conducido |
| EJ-N7.7 | T-N7.3.3, T-N7.3.4 | puntual | A CONSTRUIR | Historias del tramo con superficie y del bacheo, con criterios y datos sintéticos (K22) | E1, E2 | Entrada de N1, N4 y N5 |
| EJ-N7.8 | U-N7.5 | puntual | A CONSTRUIR | Backlog priorizado según `PC:L178-L179` y `L398-L403` | E7 | Orden de los incrementos |
| EJ-N7.9 | U-N7.4 | puntual | A CONSTRUIR | Tareas por capa de «tramo con superficie», en el orden de `PA:L239` | E1 | Puente con N1 |
| EJ-N7.10 | U-N7.7 | puntual | A CONSTRUIR | `gantt` con los Encuentros y una porción (`PC:L382-L389`) | E7 | Hitos del caso |
| EJ-N7.11 | U-N7.1, U-N7.6 | puntual | existente | `SGD/2020-Scrum-Guide-US.pdf`; que coincida con `SG` queda SIN VERIFICAR (no lo abrí) | E7 | Fuente primaria |

Los ejemplos de N7 son documentos, no código: K12 no los alcanza.

## 6. Dependencias

| Dirección | Con | Qué | Coherencia con el mapa §3 |
| --- | --- | --- | --- |
| Toma | N10 | Plantilla, fichas, niveles y marcas | Igual: «N7 · Sólo la forma» |
| Toma | N1 | U-N7.4 nombra las capas con `PC:L339`, no con el contenido de N1 | **Diferencia declarada:** U-N7.4 se aprovecha mejor junto con N1. Se propone estudiarla en paralelo con N1, sin cambiar el orden |
| Entrega | N1 | Historias y casos de uso (EJ-N7.7, EJ-N7.9) | Igual |
| Entrega | N4 | Historias y recorridos por rol | Igual |
| Entrega | N5 | Criterios de aceptación y definición de terminado | Igual |
| Entrega | N8 | El contraste: historia frente a spec, tareas frente a `tasks.md` | Igual |
| Entrega | NI | EJ-N7.6 como esqueleto de proceso del caso | Implícita en «NI · Todos» |

## 7. Contradicciones asignadas (K8, K9, K10)

### K8 — Qué es «tradicional»

**Hechos.**
- `TDS` se titula «Temario Desarrollo Software Tradicional» (`TDS:L2`) [E2] y dice que su esquema «combina prácticas de Scrum con disciplinas» (`TDS:L4`) [E2].
- El mapa usa «tradicionales» como lo opuesto de Scrum (`t11` 443,234) [E2].
- LD no tiene una guía tradicional (R2 §3) y el Plan no nombra un marco (R1 §7).

**Resolución.**
1. Rige la lectura 2 del folio 002: tradicional son «Las disciplinas y marcos de `Temario-Desarrollo-Software.md`» (`002` §1, «Frases con dos lecturas») [E4]. B es el proceso que conducen personas; su opuesto es C (F5).
2. El sentido del mapa, definir todo al inicio, entra como contraste en T-N7.1.3 y no como proceso a seguir: el Plan es incremental, con «tres incrementos» (`PC:L340`) [E2].
3. SIN VERIFICAR: la definición de manual de un proceso dirigido por el plan. La búsqueda dio SEBoK, «System Life Cycle Models», pero sus páginas respondieron 404 a WebFetch el 2026-12-06. Prueba de una variable: abrir `https://www.sebokwiki.org/wiki/Life_Cycle_Models` desde otro cliente.
4. **Elevada a la integración:** el nivel de Sprint Planning, Sprint Backlog y Retrospective (U-N7.6). La tabla de N10 los da como opcionales, porque el Plan no tiene sus análogos, pero F5-B y F7 ponen el mapa Scrum en el centro. La decisión toca la regla de N10, así que no la toma esta comisión. El Sprint Goal, el Daily Scrum y la Review no se elevan: el compromiso usa sus análogos (`PA:L279-L282`, `PC:L387`) y son esenciales por la misma tabla (§2, desacuerdo 1).

### K9 — Defectos del mapa

**Hechos** (R5 §7):
- Falta el paso 6 y el 4 está duplicado.
- El recuadro «vivo» cierra con «el plan queda definido al inicio del proyecto.» (`t21` 670,742) [E2], que es la postura tradicional de `t11` 443,234.
- El mapa separa el Sprint Goal del Sprint Backlog (`t21` 123,157-310) [E2], mientras que `SG` dice que el Sprint Backlog «is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what)».
- La pregunta del paso 10, «¿Cuál es el trabajo comprometido para cumplir el Sprint Goal?» (`t21` 445,91) [E2], deja el Goal fuera del Sprint Backlog. La del paso 8, «¿Qué trabajo vamos a realizar en este Sprint y cómo vamos a hacerlo?» (R5 §1.2), omite el «Why» que `SG` pone primero en el Sprint Planning.
- El mapa pone «Backlog Refinement» como un paso más, después de «Sprint Retrospective» (`t21` 150,488-743) [E2]. `SG` dice que el refinamiento «is an ongoing activity».

**Resolución.** El mapa es fuente del **método**, es decir de la secuencia de preguntas (N10 §3). El **contenido** de Scrum sale de `SG`. Se iguala la secuencia del caso que funciona y se corrige sólo lo que contradice a la fuente primaria (Knowledge §3.3, «Caso que funciona antes que diseño»).
- La numeración del temario es propia (§3.2).
- La última línea del recuadro «vivo» pasa a ser el «malo» de T-N7.5.1, frente al «bueno» de `SG`, «emergent, ordered list».
- El par «¿Qué queremos lograr? / ¿Qué trabajo haremos?» se conserva como pregunta que separa el Goal de los ítems dentro del mismo Sprint Backlog. El mapa ya dice que los dos «se definen durante la misma reunión» (`t21` 133,268-310) [E2].
- Las preguntas que se toman del mapa se ajustan a `SG`, igual que el contenido: las de los pasos 8 y 10 cambian en §3.2.
- El refinamiento se enseña como actividad continua (T-N7.5.2), no como paso de la cadena (§3.1).

### K10 — Épica, historia e hito fuera de la Scrum Guide

**Hecho.** `SG` no los contiene, según R6 §4.2 y mi consulta con WebFetch del 2026-12-06 («no» para «user story», «epic» y «milestone»). Es un extractor y no un `grep` del HTML crudo, así que la ausencia es de clase C (`Rule-Escalas-De-Juicio.md` §3.4, regla 2). `SG` se declara «purposefully incomplete».

**Resolución.** Los tres se enseñan como **prácticas complementarias a Scrum**, marcadas como tales:

| Término | Fuente externa | Segunda fuente | Estado |
| --- | --- | --- | --- |
| Historia de usuario | Agile Alliance (R6 §4.1) | Glosario del Plan, `PG:L67` [E2], que manda para el proyecto | Dos fuentes |
| Épica | Agile Alliance (R6 §4.1) | `EG:L70` y `GJ:L66`, de LD, que no son independientes | Una fuente externa; la lectura de Jira queda SIN VERIFICAR (R6, H6) |
| Hito | SEBoK: PMI 2008 e IEEE 1998 (R6 §4.1) | El Plan lo usa por horas (`PC:L382-L403`) | Dos definiciones en una página; el PMI Lexicon queda SIN VERIFICAR (R6, H6) |

## 8. Insumos para la segunda instancia

| Prioridad | Insumo | Qué se produce | Depende de |
| --- | --- | --- | --- |
| 1 | EJ-N7.6 | El descenso vial con la plantilla de N10 §4. Es el candidato a piloto de N10 §8.2, porque reproduce el caso que funciona sobre el dominio vial | N10 |
| 1 | EJ-N7.7 | Historias del compromiso con criterios | EJ-N7.6 |
| 2 | U-N7.2 a U-N7.5; la parte esencial de U-N7.6 (Sprint Goal, Daily Scrum y Review); EJ-N7.8 y EJ-N7.9 | Guías esenciales, backlog, tareas y eventos que el Plan usa | EJ-N7.7; N1 revisa las tareas |
| 3 | U-N7.1, U-N7.7 y EJ-N7.10 | Panorama de disciplinas y etapas, y plan por horas | — |
| 4 | El resto de U-N7.6 (Sprint Planning, Sprint Backlog y Retrospective) | Eventos sin análogo en el Plan | Integración (K8, punto 4) |
| — | Prueba de concepto | Ninguna propia: las historias de N7 alimentan la de NI | NI |

**Para quien mantiene LD,** fuera de esta corrida, que no toca fuentes (`002` §5):
- el nombre de `JG` empieza con un espacio;
- `EG` presenta DoR y «velocity» sin aclarar que `SG` no los usa (según el extractor, C).

## 9. Fuentes

| Ruta o URL | Qué sostiene |
| --- | --- |
| `TDS:L2-L160` | Disciplinas, marcos, las seis etapas (`L118-L146`) y el título «Tradicional» |
| `IN/mapa-simple.bmp`; `t11` y `t21` (abiertas); R5 §1-§2 | Descenso, preguntas, contraste y K9 |
| `PC:L100`, `L151-L164`, `L178-L179`, `L255`, `L338-L345`, `L382-L403` | Problema, visión, objetivos, alcance, porciones, tareas y horas |
| `PA:L239`, `L279-L282`, `L304`, `L384-L393`; `PG:L43-L48`, `L67-L69`, `L216` | Definición de terminado, rutina (Daily Scrum), historias listadas, entregables, glosario y las cuatro citas de la Scrum Guide |
| `IDI:L9-L15`, `L220-L305` | Preguntas del equipo, historias y ejemplo ilustrativo |
| `EG`, `CE1`, `JG`, `GJ` y `MD`, en las líneas citadas | Ejemplos existentes de LD |
| https://scrumguides.org/scrum-guide.html (2026-12-06) | Conceptos de Scrum, «purposefully incomplete», Daily Scrum, responsabilidades y refinamiento continuo |
| https://agilealliance.org/glossary/epic/ y https://agilealliance.org/glossary/user-stories/ (vía R6) | Épica e historia |
| https://www.sebokwiki.org/wiki/Milestone_(glossary) (vía R6) | Hito |
| https://sebokwiki.org/wiki/System_Life_Cycle_Models (404, 2026-12-06) | SIN VERIFICAR: modelo dirigido por el plan |

## 10. Lo que revisé y está bien

1. La pregunta del paso 1 del mapa está, palabra por palabra, en la idea: «¿Qué problema queremos resolver?» (`IDI:L11`) [E2]. El caso conducido de N10 admite el descenso de N7 sin forzarlo.
2. El orden de U-N7.1 a U-N7.5 sigue el de las tareas 1 a 4 del Plan (`PA:L384-L387`) y el del mapa de cohesión, «N7 (T1–T2) → N1».
3. Las citas de `SG` que R6 no traía salen de consultas propias con WebFetch (2026-12-06) y no lo contradicen. La aplicación sumó las del Daily Scrum, las responsabilidades y el refinamiento continuo, del mismo día.

## 11. Preguntas abiertas

| Id | Pregunta | Origen | Ancla |
| --- | --- | --- | --- |
| PA-N7.1 | ¿Hay una solución más chica? Son siete unidades y 26 temas para un foco que el Plan no organiza con un marco (R1 §7), y la mitad de U-N7.6 queda opcional. ¿Cabe U-N7.6 en U-N7.5 y U-N7.7 sin perder lo esencial? | H-N7.11 de la refutación | C: es una conjetura y no funda corrección. La decide la integración junto con K8, punto 4 |

## 12. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N7 | Comisión: documento del núcleo |
| 1.1 | 2026-12-06 | aplicador N7 | Aplicación de la refutación. H-N7.1: Daily Scrum mapeado a `PA:L279-L282`, Review al Encuentro 3, U-N7.6 renivelada (§2, §3, U-N7.6, §7 K8, §8). H-N7.2: identificadora con «qué no es» por tema y §3.2 completada con los pasos del Sprint. H-N7.3: preguntas de los pasos 8 y 10 ajustadas a `SG` (§3.2, §7 K9). H-N7.4: las cuatro citas de [25] y `PA:L304` (§2, T-N7.5.2). H-N7.5: tarea de una historia frente a trabajo técnico sin historia, ancla `GJ:L70-L72` (§3.1, T-N7.4.2, U-N7.3). H-N7.6: «qué no es» de la épica y sólo los objetivos funcionales como épicas (§3.2, T-N7.3.1). H-N7.7: nivel por disciplina en U-N7.1. H-N7.8: cita literal de `TDS:L146`, T-N7.1.4 y columna «Etapa» en §3.2. H-N7.9: responsabilidades de Scrum mapeadas (§1.3). H-N7.10: refinamiento como actividad continua (§3.1, T-N7.5.2, §7 K9). H-N7.11 (C): a §11 |

Sigue: integración (WF3) · presidencia
