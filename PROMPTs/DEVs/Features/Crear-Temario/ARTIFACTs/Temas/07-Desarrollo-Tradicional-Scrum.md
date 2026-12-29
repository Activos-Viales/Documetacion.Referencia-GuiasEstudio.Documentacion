# N7 — Desarrollo tradicional: disciplinas, Scrum y del problema a la tarea

Foco B del temario de guías de estudio del proyecto de activos viales.

- **Versión:** 1.0 · **Fecha:** 2026-12-06
- **Origen:** núcleo N7 (versión 1.1), `CT/OUTPUTs/Bitacoras/Nucleos/07-Desarrollo-Tradicional-Scrum.md`; artefacto `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` §5.2.1; expediente `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` (`CT/` en §8.1).

## Índice

1. Propósito, alcance y lugar · 2. Mapa conceptual y cadena de preguntas · 3. Unidades y temas (U-N7.1 a U-N7.7) · 4. Ejemplos · 5. Evaluación y nivel · 6. Relación con otros temas · 7. Insumos para la segunda instancia · 8. Fuentes y diferencias

## 1. Propósito, alcance y lugar en el temario

### 1.1 Foco, propósito y sentido de «tradicional»

N7 es el foco B: «Desarrollo de software tradicional con metologias traccionales» aplicado al «estandar de arquitectura .NET» (`002` §1, F5) [E4]. Enseña a descender de un problema a las tareas del equipo: «cómo se desciende desde una necesidad del negocio hasta las tareas que implementa el equipo» (R5 §1.1). Escenario E7, caso E1 → E2. Es el contraste de C (N8): historia y criterio son el par de la spec y su verificación (`00-Nucleos-Y-Cohesion.md` §2).

`TDS` se titula «Temario Desarrollo Software Tradicional» (`TDS:L2`) [E2] y «combina prácticas de Scrum con disciplinas» (`TDS:L4`) [E2]; el mapa lo opone a Scrum (`t11` 443,234) [E2]. Rige la lectura 2 del folio 002: «Las disciplinas y marcos de `Temario-Desarrollo-Software.md`» (`002` §1) [E4]. El sentido del mapa (definir todo al inicio) es el contraste de T-N7.1.3: el Plan es incremental (`PC:L340`) [E2]. SIN VERIFICAR: la definición de manual de un proceso dirigido por el plan (SEBoK, `Life_Cycle_Models`, dio 404 el 2026-12-06; prueba: abrirlo desde otro cliente).

### 1.2 Capacidades del proyecto que cubre

Capacidad 12 de R1 §3, historias con criterios «dado, cuando, entonces» (`PC:L338`) [E2]; objetivos de formación 2, «modelo, catálogo e historias con criterios verificables», y 6, «revisión entre pares e integración frecuente» (`PC:L153`) [E2]; tarea 4, «Lista priorizada …; tres incrementos …; definición de terminado (Anexo B); riesgos» (`PC:L340`) [E2].

### 1.3 Escenarios, contextos, actores y prerrequisitos

- **Escenario:** E7, «Del problema a las tareas del equipo»; caso único de la guía E1 → E2 (`10-…` §3.5). **Contextos:** C1 (B frente a C) y C3 (60 h, Bloques 1 y 2, Bloque 3; `PC:L178-L179`).
- **Actores:** el lector es el practicante; los tutores aprueban la lista priorizada (`PA:L387`) [E2]; los roles de R1 §5 actúan en las historias.
- **Responsabilidades de Scrum** (`SG`): Developers, los practicantes; Product Owner, «accountable for effective Product Backlog management», con análogo parcial en la aprobación de la lista por el «Tutor de la entidad con el de la facultad» (`PA:L387`) [E2] (criterio de esta aplicación); Scrum Master, sin análogo [E1: `grep -rn -i 'scrum master\|product owner' P:indexes/`, 2026-12-06, sin resultados].
- **Prerrequisitos de otros temas:** ninguno; U-N7.1 abre el orden («N7 (T1–T2) → N1», `00-…` §3).
- **Fuera de alcance:** lo que N7 entrega a otros temas: arquitectura (N1), aceptación demostrada y trazada (N5; automatizarla es opcional), ramas y CI (N6; la CI es opcional condicionada) y SDD (N8). El modelo de dominio es de N1 y N2, y Git, de N6. Herramientas de gestión: el Plan sólo dice «Incidencias + canal» (`PA:L281`); Jira (`GJ`) queda como lectura opcional. Kanban, XP, Lean, PRINCE2, PMBOK, RUP y los demás marcos (`TDS:L104-L116`) y las diez disciplinas relacionadas (`TDS:L87-L98`) se nombran en el panorama, sin unidad propia, porque el Plan no los usa (R1 §7).

## 2. Mapa conceptual y cadena de preguntas

### 2.1 Mapa conceptual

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

El mapa da el **método** (N10 §3) y `SG`, el **contenido** de Scrum (R5 §7). Cambios sobre el mapa (R5 §1.3): el Sprint Goal va dentro del Sprint Backlog, como dice `SG`; el refinamiento es continuo y no un paso posterior a la Retrospective; se suma el Daily Scrum, porque el Plan usa su análogo; y el hito queda fuera de la cadena de trabajo, porque «No es trabajo» (R5 §1.4). El trabajo técnico sin historia y la tarea de una historia van separados (T-N7.4.2).

### 2.2 Cadena de preguntas sobre el caso conducido

Cada paso sigue la secuencia de N10 §3.1. Las preguntas son las del mapa (R5 §1.2), ajustadas a `SG` donde el mapa lo contradice (§2.1), y las respuestas, del Plan.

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

La Retrospective y el refinamiento son de la etapa 6 y no tienen respuesta vial: sus preguntas van en U-N7.6 y U-N7.5.

## 3. Unidades y temas

Campos de N10 §5.1 (unidad) y §5.2 (tema). Nivel por N10 §5.4: esencial lo que necesita el compromiso de 60 h (`PC:L178`), complementario lo de los Bloques 1 y 2 y opcional el resto. Todas las unidades son del foco B, escenario E7, sobre el caso E1 → E2; cada tema lleva su pregunta identificadora con su «qué no es». Las preguntas sin cita son de esta aplicación y las pone a prueba el piloto de N10 §8.2.

### U-N7.1 — Disciplinas, marcos y la idea de «tradicional»

- **Objetivo:** el novel dice qué disciplina estudia cada parte de un problema y distingue disciplina de marco. **Prerrequisitos:** ninguno.
- **Nivel** (por disciplina, con N10 §5.4): esenciales Análisis de Negocio, que sostiene la tarea 1 (`PA:L384`); Gestión de Producto, que sostiene U-N7.2 y U-N7.5 con «Visión del producto», «Product Goal» y «Priorización del Product Backlog» (`TDS:L53-L56`) [E2]; y Dirección de Proyectos, que sostiene U-N7.7 con «Hitos», «Dependencias» y «Riesgos» (`TDS:L65-L68`) [E2]. Ingeniería de Software no se nivela aquí: sus prácticas son de N1, N5 y N6, que fijan su nivel. Opcionales: Ingeniería de Sistemas e Ingeniería de Procesos, que no sostienen ninguna tarea del compromiso, y las disciplinas relacionadas (`TDS:L87-L98`). T-N7.1.2 a T-N7.1.4, complementarios.

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.1.1 Seis disciplinas | Sistemas, Software, Análisis de Negocio, Producto, Proyectos y Procesos; «trabajan sobre distintas dimensiones de un mismo problema» (`TDS:L120`) [E2]. No son un orden de trabajo: lo dan las etapas | `TDS:L14-L81` |
| T-N7.1.2 Disciplina no es marco | Los marcos «no son disciplinas» (`TDS:L100`). Scrum organiza el trabajo, no dice cómo investigar ni demostrar (`TDS:L158`); `SG`: «purposefully incomplete» | `TDS:L100-L116` |
| T-N7.1.3 Tradicional frente a Scrum | Lo tradicional define todo al inicio («todos los requisitos … todas las etapas … el cronograma»); Scrum asume que «el conocimiento aparece progresivamente» (`t11` 443,234-341) [E2]. Contraste, no juicio de valor | `JG:L240-L252`; `MD:L41` [E2] |
| T-N7.1.4 Seis etapas del recorrido | Las seis etapas con las disciplinas que las trabajan (`TDS:L122-L144`) [E2]; «las etapas pueden solaparse y retroalimentarse» (`TDS:L146`). Columna de proceso de B; no es una cascada | `TDS:L118-L146` |

- **Preguntas identificadoras:** T-N7.1.1, «¿Quién estudia cómo convertir las necesidades de una organización en soluciones?» (Análisis de Negocio, `TDS:L39`; no es un marco). T-N7.1.2, «¿Qué dice cómo organizar el trabajo, pero no cómo investigar el problema?» (un marco; no una disciplina). T-N7.1.3, «¿Qué forma de trabajo intenta definir al inicio todos los requisitos, las etapas y el cronograma?» (lo tradicional del mapa; no es Scrum). T-N7.1.4, «¿En qué tramo del recorrido estamos, del problema a la mejora continua?» (una etapa; no una disciplina, que puede trabajar en varias, `TDS:L128`, `L144`).
- **Guías:** ¿qué disciplina produce cada entregable de T1–T4 (`PA:L384-L387`)? ¿Cuándo no aplica el contraste? Con lo decidido de antemano, como el stack (`PC:L229-L237`).
- **Metodología:** con B, clasificar por disciplina los entregables de T1–T4; con C, marcar cuáles reemplaza la spec.
- **Ejemplos:** EJ-N7.1, EJ-N7.4, EJ-N7.11. **Evaluación:** identificación sobre cinco entregables del Plan.

### U-N7.2 — Del problema al Product Goal

- **Objetivo:** el novel redacta problema, visión y Product Goal de la etapa base, anclados en el Plan, y explica qué separa a cada uno de su vecino. **Prerrequisitos:** U-N7.1. **Nivel:** esencial (tarea 1; objetivo de formación 1, `PC:L153`).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.2.1 Problema | La necesidad que justifica el producto. No es la solución | R5 §1.2, paso 1; `PC:L100` |
| T-N7.2.2 Visión | La frase que ancla la priorización: «si la visión se puede aplicar a cualquier producto, es demasiado vaga» (`EG:L64`) [E2] | `EG:L52-L64`; `PC:L151` |
| T-N7.2.3 Product Goal | «The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against.» (R6 §4.1). No es toda la visión: es la etapa | `SG`; `PC:L152` |

- **Preguntas:** las de los pasos «Problema», «Visión» y «Product Goal» (§2.2). Guías: ¿mi visión sirve para otro producto? ¿Qué queda fuera de las 60 h (`PC:L178-L179`)?
- **Metodología:** con B, redactar las tres piezas desde la minuta de la entrevista simulada (U-N7.3; la idea abre con «¿Qué problema queremos resolver?», `IDI:L9-L15` [E2]); con C, son la entrada de la constitución y la spec (N8).
- **Ejemplos:** EJ-N7.2, EJ-N7.5, EJ-N7.6. **Evaluación:** punto 6 de `PA:L239` (documentación al día) e identificación.

### U-N7.3 — Épicas, descubrimiento e historias con criterios de aceptación

- **Objetivo:** el novel descompone una épica en historias con rol, acción y beneficio, escribe sus criterios «dado, cuando, entonces» y corrige una historia mal escrita. **Prerrequisitos:** U-N7.2. **Nivel:** esencial (tarea 2, `PC:L338`).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.3.1 Épica | «a large user story that cannot be delivered as defined within a single iteration» (Agile Alliance, R6 §4.1); para LD, «una capacidad funcional completa del sistema» (`EG:L70`) [E2]. No es una historia que cabe en un período, ni lo es un requisito transversal o un estudio. **No está en la Scrum Guide** | R6 §4.2 |
| T-N7.3.2 Descubrir funcionalidades | Reuniones con usuarios que dan enunciados «Quiero…» por rol (R5 §1.2, paso 4 bis); en el proyecto, la entrevista de T1 | `PA:L384`; `IDI:L220-L283` |
| T-N7.3.3 Historia de usuario | «Requisito desde la perspectiva de quien usa el sistema, con sus criterios de aceptación» (`PG:L67`) [E2]; no nombra tecnología: «quiero usar el queryparam …» (malo) frente a «quiero seleccionar un documento para imprimirlo como ticket» (bueno) (`CE1:L66-L67`) [E2]. **No está en la Scrum Guide** | `EG:L86-L96` |
| T-N7.3.4 Criterio de aceptación | «Condición verificable con la forma «dado, cuando, entonces»» (`PG:L69`) [E2]. Es la entrada de N5 | `PA:L239`, punto 1 |

- **Preguntas identificadoras:** T-N7.3.1 y T-N7.3.3, las de «Épica» e «Historia» (§2.2). T-N7.3.2, «¿Cómo sabemos qué necesita cada rol del sistema?» (no es copiar las historias «Quiero…» de la idea). T-N7.3.4, «¿Cómo sabe un compañero que la historia está cumplida?» (de esta comisión, desde `PA:L239`, punto 1; no es el terminado, común a toda historia, `PG:L43`).
- **Guías:** ¿el actor es un rol o un componente técnico (`CE1:L56`)? ¿Cada criterio se puede demostrar ante un compañero? ¿Cuándo no aplica? Con trabajo técnico sin historia («Análisis Técnico», R5 §1.3; «Task», `GJ:L70`).
- **Metodología:** con B, entrevista simulada con un compañero que actúa un rol de R1 §5, contraste con las historias de la idea (que no reemplazan la entrevista, `PA:L384`) [C: funda una pregunta al piloto de N10 §8.2], corregir `CE1:L39-L41` y escribir las del tramo con superficie; con C, pasan a ser spec y verificación (N8).
- **Ejemplos:** EJ-N7.3, EJ-N7.5, EJ-N7.7. **Evaluación:** punto 1 de `PA:L239`, «criterios de aceptación demostrados ante un compañero».

### U-N7.4 — De la historia a la tarea técnica

- **Objetivo:** el novel descompone una historia del compromiso en tareas por capa que forman una porción vertical, ordenadas por el terminado. **Prerrequisitos:** U-N7.3 y la lista de capas (`PC:L339`), en paralelo con U-N1.2 (el contenido de cada capa es de N1). **Nivel:** esencial (tarea 6, «Cada caso de uso en todas las capas, API probada antes que la pantalla», `PC:L342`).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.4.1 Análisis funcional y técnico | «el análisis funcional y técnico ocurren en paralelo»: no es una fase posterior | R5 §1.4 |
| T-N7.4.2 Tarea técnica | Dos sentidos que no se mezclan. La **tarea de una historia** es su descomposición técnica: en Jira, «Sub-task», «Descomposición técnica de una Story o Task» (`GJ:L72`) [E2]; «una historia no genera una única tarea técnica» (R5 §1.4). El **trabajo técnico sin historia** es la «Task (Tarea técnica)», «Trabajo que no tiene valor directo para el usuario final pero es necesario para el proyecto» (`GJ:L70`) [E2], del «Análisis Técnico» (R5 §1.3). Aquí «tarea» es la de una historia | `GJ:L70-L72` |
| T-N7.4.3 Porción vertical | «una funcionalidad que atraviesa todas las capas» (`PC:L255`) [E2]. No es repartir el trabajo por capa entre personas | `PG:L48` |

- **Preguntas identificadoras:** T-N7.4.1, «¿Qué análisis corre mientras se escriben las historias, y de dónde sale el trabajo técnico?» (el técnico, en paralelo con el funcional; no es una fase posterior). T-N7.4.2, la de «Tarea» (§2.2; no es el trabajo técnico sin historia). T-N7.4.3, «¿Qué unidad de trabajo atraviesa todas las capas y entrega una funcionalidad?» (la porción vertical; no es repartir por capa).
- **Guías:** ¿qué tarea prueba la regla sin base ni pantalla (`PA:L239`, punto 2) y cuál expone la API antes que la pantalla (punto 3)? ¿Cuándo no aplica? En el esqueleto de T5, repartido por referente (`PC:L341`). «Malo: Login, API, Base de datos» (R5 §1.2, paso 9): la tarea cuelga de su historia.
- **Metodología:** con B, la lista de tareas de «tramo con superficie», revisada por un compañero; con C, N8 la compara con `tasks.md`.
- **Ejemplos:** EJ-N7.9. **Evaluación:** puntos 2 y 3 de `PA:L239`.

### U-N7.5 — Product Backlog, priorización e incrementos

- **Objetivo:** el novel ordena el backlog vial (compromiso, Bloques 1 y 2, Bloque 3, horizonte) y dice qué demuestra cada incremento. **Prerrequisitos:** U-N7.3 y U-N7.4. **Nivel:** esencial (tarea 4, `PC:L340`); DoR opcional.

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.5.1 Product Backlog | «an emergent, ordered list of what is needed to improve the product» (R6 §4.1); «no es un plan completo del proyecto» (`t11` 521,145). El cierre del recuadro «vivo» del mapa, «el plan queda definido al inicio del proyecto.» (`t21` 670,742) [E2], es el «malo» | `SG`; R5 §1.2, paso 7 |
| T-N7.5.2 Refinamiento | «the act of breaking down and further defining Product Backlog items» (R6 §4.1); lo que se puede terminar en un Sprint queda «deemed ready for selection» (`SG`). No es un evento ni un paso posterior a la Retrospective: «This is an ongoing activity to add details, such as a description, order, and size.» (`SG`). Es la cita [25] de `PA:L304` («historias de los bloques sólo listadas», tarea 2) [E2] | `PA:L304` |
| T-N7.5.3 Incremento y terminado | «Versión demostrable al cierre de un período de desarrollo» (`PG:L44`) [E2]; «The moment a Product Backlog item meets the Definition of Done, an Increment is born.» (`SG`). La definición del proyecto tiene seis puntos (`PA:L239`) | `PG:L43-L44` |

- **Preguntas identificadoras:** T-N7.5.1 y T-N7.5.3, las de «Product Backlog» e «Incremento» (§2.2). T-N7.5.2, «¿Qué actividad continua agrega detalle, orden y tamaño a los ítems hasta que se pueden elegir?» (el refinamiento; no es un evento al final del período).
- **Guías:** ¿qué entra al compromiso según `PC:L178`? ¿Qué ítem no cumple la definición de terminado? ¿Cuándo no rige el orden por valor? Cuando una dependencia obliga, como la geometría a las 68 h (`PC:L399`).
- **Metodología:** con B, armar la lista priorizada en pares, como en T4; con C, la prioridad elige qué porción pasa primero por SDD (N8). La DoR de LD (`EG:L114`) es opcional: la Scrum Guide no la nombra, según el extractor (SIN VERIFICAR contra el HTML crudo).
- **Ejemplos:** EJ-N7.2, EJ-N7.8. **Evaluación:** la lista de T4 y los seis puntos de `PA:L239` sobre un ítem.

### U-N7.6 — El Sprint: Planning, Goal, Backlog, Daily Scrum, Review y Retrospective

- **Objetivo:** el novel separa el porqué (Goal), el qué (ítems) y el cómo (plan) dentro del Sprint Backlog, reconoce el Daily Scrum y la Review en la rutina y los Encuentros del Plan, y dice para qué sirve la Retrospective. **Prerrequisitos:** U-N7.5.
- **Nivel:** esenciales el Sprint Goal (el Encuentro 3 valida un resultado, `PC:L387`), el Daily Scrum (rutina y seguimiento, «~9 h de 60», `PA:L282`) [E2] y la Review (Encuentro 3). **Opcionales:** Sprint Planning, Sprint Backlog y Retrospective, sin análogo en el Plan [E1 para la Retrospective: `grep -rn -i -c 'retrospec' P:indexes/` da 0 en los seis índices, 2026-12-06]. La unidad no se funde con otra: conserva la secuencia del caso que funciona. El Plan cita la Scrum Guide [25] cuatro veces (`PG:L216`) [E2], por terminado, incremento y refinamiento.

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.6.1 Sprint Planning (opcional) | «Why is this Sprint valuable?» · «What can be Done this Sprint?» · «How will the chosen work get done?» (R6 §4.1). No es sólo seleccionar: empieza por el porqué | `SG` |
| T-N7.6.2 Sprint Goal | «The Sprint Goal is the single objective for the Sprint.» (R6 §4.1). «No es una lista de tareas.» (R5 §1.2) | `SG`; R5 |
| T-N7.6.3 Sprint Backlog (opcional) | «composed of the Sprint Goal (why), the set of Product Backlog items … (what)» (R6 §4.1); «a plan by and for the Developers» (`SG`). No está separado del Goal | `SG` |
| T-N7.6.4 Daily Scrum | «a 15-minute event for the Developers»; su fin es «to inspect progress toward the Sprint Goal and adapt the Sprint Backlog as necessary» (`SG`). En el Plan: apertura y cierre de sesión, «dejar en la incidencia qué hizo, qué falta, qué necesita» (`PA:L279`), y seguimiento de «≤ 30 min cada 8 h trabajadas» (`PA:L282`) [E2]. No es la Review | `SG`; `PA:L279-L282` |
| T-N7.6.5 Sprint Review | «inspect the outcome of the Sprint and determine future adaptations» (R6 §4.1). En el Plan, el Encuentro 3, «compromiso validado» (`PC:L387`) [E2]. No es el Daily Scrum | `SG`; `PC:L382-L389` |
| T-N7.6.6 Sprint Retrospective (opcional) | «plan ways to increase quality and effectiveness» (R6 §4.1). Sin análogo en el Plan. No es la Review: mira la forma de trabajar, no el producto | `SG` |

- **Preguntas identificadoras:** T-N7.6.1 a T-N7.6.5, las de «Sprint Planning», «Sprint Goal», «Sprint Backlog», «Daily Scrum» y «Sprint Review» (§2.2), ajustadas a `SG` (los pasos 8 y 10 del mapa omiten el «Why» y dejan el Goal fuera, `t21` 445,91 [E2]; el mapa separa Goal y Backlog, `t21` 123,157-310 [E2], pero los define «durante la misma reunión», `t21` 133,268-310 [E2]). T-N7.6.6, «¿Cómo trabajamos mejor el próximo período?» (la Retrospective; no es la Review).
- **Guías:** ¿mi Goal es un resultado o una lista («Malo: Login, API, Base de datos»)? ¿Qué dejé en la incidencia al cerrar la sesión, y qué cambió del plan? ¿Cuándo no aplica el Sprint? En un plan por horas (`PG:L46`).
- **Metodología:** con B, reescribir el objetivo del primer incremento como Sprint Goal; con C, N8 muestra qué evento cambia.
- **Ejemplos:** EJ-N7.1, leído con las correcciones al mapa de §2.1, y EJ-N7.11. **Evaluación:** identificación entre Goal, ítems y plan, y entre Daily Scrum y Review; punto 6 de `PA:L239`, «documentación y registro de avance al día».

### U-N7.7 — Hitos, dependencias y riesgos en un plan por horas

- **Objetivo:** el novel ubica su porción en los Encuentros, declara dependencias y riesgos y distingue un hito de una tarea. **Prerrequisitos:** U-N7.5. **Nivel:** esencial (Encuentros, `PC:L382-L389`; T4 pide riesgos, `PC:L340`).

| Tema | Qué es · qué problema resuelve · qué no es | Fuente |
| --- | --- | --- |
| T-N7.7.1 Hito | «A significant point or event in the project.» (PMI 2008) y «A scheduled event used to measure progress.» (IEEE 1998), vía SEBoK (R6 §4.1). «No es trabajo.» (R5 §1.4). **No está en la Scrum Guide** | R6 §4.2; `TDS:L65` |
| T-N7.7.2 Plan por horas | «hitos y encuentros se fijan en horas, no en fechas» (`PG:L46`) [E2] | `PC:L382-L403` |
| T-N7.7.3 Dependencias y riesgos | «Dependencias» y «Riesgos» de Dirección de Proyectos (`TDS:L67-L68`). En el Plan, la primera integración aprobada a las 36 h es previa al incremento (`PC:L385`) | `TDS:L61-L69`; `PC:L385-L386` |

- **Preguntas identificadoras:** T-N7.7.1, la de «Hito» (§2.2). T-N7.7.2, «¿En qué unidad fija el proyecto sus puntos de control?» (horas acumuladas, `PG:L46`; no es un calendario). T-N7.7.3, «¿Qué tiene que pasar antes para que mi porción avance, y qué podría impedirlo?» (dependencias y riesgos; no es una tarea: se declara y se vigila).
- **Guías:** ¿qué hora acumulada fija mi próximo contraste (`PC:L386`)? ¿A quién frena mi atraso?
- **Metodología:** con B, un `gantt` en mermaid de la porción propia; con C no cambia nada.
- **Ejemplos:** EJ-N7.10. **Evaluación:** punto 6 de `PA:L239`, registro de avance al día.

### Tres prácticas fuera de la Scrum Guide

Historia, épica e hito no están en `SG` (R6 §4.2; WebFetch 2026-12-06, extractor y no `grep` del HTML crudo: clase C, `Rule-Escalas-De-Juicio.md` §3.4, regla 2); se enseñan como **prácticas complementarias**. Historia: dos fuentes, Agile Alliance y el glosario del Plan, `PG:L67` [E2], que manda para el proyecto. Épica: una fuente externa, Agile Alliance; `EG:L70` y `GJ:L66` son de LD y no son independientes; la lectura de Jira, SIN VERIFICAR. Hito: SEBoK (PMI 2008 e IEEE 1998, dos definiciones en una página) y el Plan, que lo usa por horas (`PC:L382-L403`); el PMI Lexicon, SIN VERIFICAR. `SG` se declara «purposefully incomplete».

## 4. Ejemplos

Rutas existentes verificadas con `ls` el 2026-12-06. El último commit de LD en `Guides/Metodologia-Agiles/` es `82b2fe1` (2026-09-28), y `git status` no muestra cambios ahí [E1]. Los ejemplos de N7 son documentos, no código.

| Id | Tema | Tipo | Estado | Ruta o descripción | Escenario | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N7.1 | T-N7.1.3, U-N7.6 | puntual | existente | `IN/mapa-simple.bmp` | E7 | Forma del descenso; el dominio de reclamos no se copia |
| EJ-N7.2 | U-N7.2, U-N7.5 | puntual | existente | `EG`: visión, épicas, backlog, DoR y DoD; ejemplos A a C (`EG:L148`, `L257`, `L363`) | E7 | Patrón en cuatro pasos, con dominios ajenos |
| EJ-N7.3 | T-N7.3.3 | puntual | existente | `CE1`: historias malas y corregidas (`L39-L41`, `L85-L92`) | E7 | Malo frente a bueno |
| EJ-N7.4 | T-N7.1.3 | puntual | existente | `JG:L240-L252`: Waterfall frente a Ágil | E7 | Contraste tradicional |
| EJ-N7.5 | T-N7.3.2 | puntual | existente | `IDI:L220-L283` («Quiero…»); `IDI:L285-L305`, que la idea rotula «ilustrativo, no son datos reales» | E5, E6 | Insumo del descubrimiento; trata de relevamiento y no de inventario |
| EJ-N7.6 | U-N7.2 a U-N7.5 | integración | A CONSTRUIR | El descenso vial completo de §2.2 | E7 → E1, E2 | Columna de proceso del caso conducido |
| EJ-N7.7 | T-N7.3.3, T-N7.3.4 | puntual | A CONSTRUIR | Historias del tramo con superficie y del bacheo, con criterios y datos sintéticos | E1, E2 | Entrada de N1, N4 y N5 |
| EJ-N7.8 | U-N7.5 | puntual | A CONSTRUIR | Backlog priorizado según `PC:L178-L179` y `L398-L403` | E7 | Orden de los incrementos |
| EJ-N7.9 | U-N7.4 | puntual | A CONSTRUIR | Tareas por capa de «tramo con superficie», en el orden de `PA:L239` | E1 | Puente con N1 |
| EJ-N7.10 | U-N7.7 | puntual | A CONSTRUIR | `gantt` con los Encuentros y una porción (`PC:L382-L389`) | E7 | Hitos del caso |
| EJ-N7.11 | U-N7.1, U-N7.6 | puntual | existente | `SGD/2020-Scrum-Guide-US.pdf`; que coincida con `SG` queda SIN VERIFICAR (no se abrió) | E7 | Fuente primaria |

**Incremento de los A CONSTRUIR en el caso de estudio** (`ART` §7, hitos del corte T-22). Cada ejemplo va con su unidad. U-N7.1 a U-N7.5, U-N7.7 y lo esencial de U-N7.6 están en **I0**, «Del problema a la lista, sin código (E7)», T1–T4, 16 y 32 h; por eso EJ-N7.6, EJ-N7.7, EJ-N7.8, EJ-N7.9 y EJ-N7.10 se construyen en I0. U-N7.3 vuelve en **I3**, «Porción B: bacheo con catálogo (E2)», a las 45 h: ahí entran las historias del bacheo de EJ-N7.7. En el árbol del caso, EJ-N7.6 es una de las integraciones parciales que alimentan la integración demostrativa ID-1, «Compromiso desde cero».

## 5. Evaluación y nivel

La evaluación se ancla a la definición de terminado del Plan (`PA:L239`) [E2]: «1) criterios de aceptación demostrados ante un compañero; 2) regla en la capa de aplicación con pruebas unitarias; …». Si los tutores evalúan con ella es pregunta abierta (L-4, `ART` §10): mientras no respondan, rige la definición de terminado. Se suma la prueba de identificación de N10 §5.5: dada la pregunta, el novel nombra el concepto y su vecino ([C], funda una pregunta al piloto).

**Nivel** (N10 §5.4; mide lo que el proyecto necesita, no la dificultad): esenciales U-N7.2 a U-N7.5 y U-N7.7; U-N7.1 en Negocio, Producto y Proyectos; U-N7.6 en Goal, Daily Scrum y Review (opcionales Planning, Sprint Backlog y Retrospective). **Orden** (`ART` §4.3, corte T-22; si rige el plan T-24, se rehace): T1–T2, hasta 16 h, U-N7.1 (parte esencial) → U-N7.2 → U-N7.3; T3, hasta 32 h, U-N7.4 en paralelo con U-N1.1 → U-N1.4; T4, U-N7.5 → U-N7.6 esencial (Sprint Goal, Daily Scrum, Review) y U-N7.7 (`PC:L340`). Sprint Planning, Sprint Backlog y Retrospective van con lo opcional, hasta las 200 h. **Incrementos** (`ART` §7): U-N7.1 a U-N7.5, U-N7.7 y lo esencial de U-N7.6, en I0 (T1–T4, 16 y 32 h); U-N7.3, también en I3 (bacheo, 45 h). Si el tramo T3, con U-N7.4 entre otras unidades, cabe en un novel es pregunta abierta para el piloto (`ART` §10.1, PP-1).

## 6. Relación con otros temas

Hermanos en `ARTIFACTs/Temas/` (A PRODUCIR).
- **Toma** de N10 (`10-Metodo-Preguntas-Forma-Y-Produccion.md`) la forma: plantilla, fichas, niveles y marcas; de N1 (`01-Arquitectura-Clean-NET-Y-Dependencias.md`) las capas: U-N7.4 las nombra con `PC:L339` y va en paralelo con U-N1.2.
- **Entrega** a N1 historias y casos de uso (EJ-N7.7, EJ-N7.9), que toman U-N1.4 y U-N1.5 desde U-N7.3; a N2 (`02-Persistencia-Y-Esquema-Versionado.md`) el glosario (T1) y el catálogo (T2), que U-N2.1 y U-N2.4 toman desde U-N7.3 (el diccionario v1 lo enseña N2, en U-N2.1); a N3 (`03-Web-API-Identidad-Y-Autorizacion.md`) historias como criterios y la lista priorizada para la matriz de permisos de U-N3.4 (U-N7.3, U-N7.5; tarea 4); a N4 (`04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md`) historias y recorridos por rol (U-N4.2 pide U-N7.3).
- **Entrega** a N5 (`05-Testing-Variantes-Y-Criterios.md`) criterios y definición de terminado, que U-N5.6 toma de U-N7.3 y U-N7.5 (la aceptación se demuestra y se traza; automatizarla es opcional); a N6 (`06-Entorno-Contenedores-Git-CICD.md`) historias y tareas que se vuelven ramas (U-N6.1 pide U-N7.4); a N8 (`08-Desarrollo-Asistido-IA-SDD.md`) el contraste, historia frente a spec y tareas frente a `tasks.md`: U-N8.1 pide U-N7.3 a U-N7.5 y U-N8.2, U-N7.3, por eso la ruta C va después; al caso de estudio, EJ-N7.6 como esqueleto de proceso.
- **Sin relación declarada:** N9 (`09-Mapas-Y-GIS.md`); ni el núcleo ni la cohesión registran una dependencia con N7.
- **Solapes:** el criterio de aceptación lo escribe N7 (U-N7.3), N5 lo vuelve caso (U-N5.6) y N8 lo usa en la spec (U-N8.2); la definición de terminado la enseña N7 (U-N7.5) y la verifica N5; Git, ramas y revisión tocan U-N7.4, pero su dueño es N6 (U-N6.1).

## 7. Insumos para la segunda instancia

| Prioridad | Insumo | Qué se produce | Depende de |
| --- | --- | --- | --- |
| 1 | EJ-N7.6 | El descenso vial con la plantilla de N10 §4; reproduce el caso que funciona sobre el dominio vial | N10 |
| 1 | EJ-N7.7 | Historias del compromiso con criterios | EJ-N7.6 |
| 2 | U-N7.2 a U-N7.5; la parte esencial de U-N7.6 (Sprint Goal, Daily Scrum y Review); EJ-N7.8 y EJ-N7.9 | Guías esenciales, backlog, tareas y eventos que el Plan usa | EJ-N7.7; N1 revisa las tareas |
| 3 | U-N7.1, U-N7.7 y EJ-N7.10 | Panorama de disciplinas y etapas, y plan por horas | — |
| 4 | El resto de U-N7.6 (Sprint Planning, Sprint Backlog y Retrospective) | Eventos sin análogo en el Plan; opcionales | — |
| — | Prueba de concepto | Ninguna propia: las historias de N7 alimentan la del caso de estudio | Caso de estudio |

**Piloto.** El núcleo proponía EJ-N7.6 como candidato a piloto de N10 §8.2. El piloto elegido es **T-N1.1.2 Solución, proyecto, referencia** (U-N1.1), con EJ-N1.1. Si no hay cómputo para repetir la salida de EJ-N1.1 con el SDK fijado, lo que comprueba el coordinador al empezar, el piloto es **T-N7.3.3 Historia de usuario** (U-N7.3), con EJ-N7.3: va segundo porque no pide C# ni cómputo. Mide G4 y responde la primera pregunta de PP-1 y PP-2. Lo eligió la presidencia y lo conduce el coordinador (`ART` §8, paso 2).

**Para quien mantiene LD,** fuera de esta corrida, que no toca fuentes (`002` §5): el nombre de `JG` empieza con un espacio; `EG` presenta DoR y «velocity» sin aclarar que `SG` no los usa (según el extractor, C).

## 8. Fuentes y diferencias entre el núcleo y el artefacto

### 8.1 Siglas y fuentes

Raíz `/vm_ext/workspaces/workspace-dev`; `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/` e `IN/` = `CT/INPUTs/`. `ART` = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` (versión 1.3). Anclas: [E1] comando con su salida; [E2] cita con línea; [E4] folio 002; [C] conjetura. `LD/`, `P:` y `002`: `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` §0, que el texto cita como `00-…`.

- `TDS` = `IN/Temario-Desarrollo-Software.md`; `tXY` = `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/local/mapa-simple-tile-XY.png` (`t11` y `t21` abiertas, E2; las otras, C, `Rule-Escalas-De-Juicio.md` §3.4).
- `PC`, `PA`, `PG` = `P:indexes/01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md`, `05_GLOSARIO-Y-REFERENCIAS.md`; `IDI` = `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md`.
- `SGD` = `LD/Guides/Metodologia-Agiles/Scrum-Guide/`, con `EG` = `Estudio-Guide.md`, `CE1` = `Caso-De-Estudio-1-Guide.md`, `GJ` = `guia-organizacion-proyecto-jira.md` y `JG` = ` Metodologias-Agiles-Jira-Guide.md` (el nombre empieza con un espacio); `MD` = `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/80-Metodos-Agiles/Manifiesto-y-Documentacion.md`.
- `SG` = https://scrumguides.org/scrum-guide.html (2026-12-06); `R1`…`R6` = `CT/OUTPUTs/Bitacoras/Relevamiento/R1-*.md` a `R6-*.md` (agilealliance.org, sebokwiki.org). SIN VERIFICAR: sebokwiki.org `System_Life_Cycle_Models` (404, 2026-12-06).

### 8.2 Diferencias entre el núcleo y el artefacto

Manda el artefacto, posterior y verificado.

1. **Aceptación:** el núcleo decía «automatizada»; rige «demostrada y trazada» (`PA:L239`, punto 1; `PC:L344`).
2. **Planning, Sprint Backlog y Retrospective:** el núcleo elevaba su nivel a la integración; el artefacto: U-N7.6 no se funde y son opcionales. Se adopta.
3. **Diccionario v1** (lo enseña N2), **U-N7.4 con N1** y **piloto alternativo T-N7.3.3:** se adoptan del artefacto. Donde el artefacto abrevia una pregunta identificadora (T-N7.4.1, T-N7.5.2), se conserva la forma completa del núcleo, con el mismo sentido.
4. **Piloto:** el núcleo proponía EJ-N7.6 como candidato; el artefacto eligió T-N1.1.2 y, como segundo, T-N7.3.3 (§7).
5. **Incrementos:** el núcleo no ubicaba sus unidades en el caso de estudio; se adopta el lugar que les da el artefacto, I0 e I3 (§4, §5).

