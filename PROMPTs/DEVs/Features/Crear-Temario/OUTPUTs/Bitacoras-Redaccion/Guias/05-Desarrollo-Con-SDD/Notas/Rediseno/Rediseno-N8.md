Método: rediseño del temario desde las dos investigaciones (carta 028 §3.3, fase 1237)
Fecha-hora: 2026-12-09T09:42-03:00
Quién: rediseñador; con la refutación aplicada (`Rediseno.aplicacion.md`)

# Rediseño de la guía 5 (N8) sobre el SDD estándar

`SKI` es `SpecKit.investigacion.md` y `EQI` es `Equipo.investigacion.md`, con sus siglas; `REF` n es el hallazgo n de `Rediseno.refutacion.md`, con ruta y línea en Spec Kit `v1.4.9`. Lo que no traen va SIN VERIFICAR.

## 0. Qué cambia y qué no

- **La entrada es una funcionalidad** («quiero que el sistema haga esto»), no una historia que baja de un Sprint. «Porción» pasa a ser «funcionalidad».
- **El ciclo es el de Spec Kit 1.4.9** (`v1.4.9`, 8/12/2026), SK-1 a SK-9 (`SKI` §2). El del curso queda como contraste.
- **Sale el puente:** los dos niveles y la columna «Mapa-simple (B)» van a la semilla de la guía aparte.
- **Sale `DOC-SDD` de la base.** Lo que se conserva de él (la matriz criterio → prueba y la revisión por criterios) queda rotulado «criterio de esta guía».
- **No cambian** las cinco unidades ni las dos partes. **Cambian** la ruta PPS (§2) y la evaluación de U-N8.0 (EJ-N8.18). DoD 1 y 4 («demostrados ante un compañero», «revisada»; `PA` L239) siguen como exigencia del Plan al pasante, fuera del ciclo.
- **Ids.** Ninguno cambia de número. T-N8.0.2 se retira y no se reusa. Nuevos, con `grep -c` igual a 0 en `ART`: T-N8.0.5, T-N8.0.6, T-N8.3.4, T-N8.4.4, EJ-N8.16, EJ-N8.17 y EJ-N8.18. Quedan 19 temas.
- **«Estándar» es una convención:** el término «isn't very well defined yet» (`BB`). Lo dice T-N8.1.1.

## 1. El mapa de la estructura (abre la guía; zona propia de la LG-05E)

| Capa | En Spec Kit 1.4.9 (`SKI` §2, §4 y §6) | La construye la guía 4 |
| --- | --- | --- |
| Quién orquesta | La persona: «one at a time, reviewing each result before continuing» | T-N11.2.3 |
| La persona | Trae la funcionalidad, responde Clarify, y revisa y firma cada artefacto | — |
| El agente | Uno solo; Spec Kit no elige el modelo | T-N11.2.1 |
| Prompts estructurados y skills | Cada paso es un prompt empaquetado como comando o skill, que instala `specify init` (SK-0) | T-N11.3.1, la skill; el prompt estructurado, hueco (§8) |
| Memoria | La constitución, `.specify/memory/constitution.md` (SK-1), una por proyecto | T-N11.3.2 |
| Artefactos en el repo | `specs/NNN-nombre/` con `spec.md`, `plan.md` y `tasks.md`; y el código | — |

**Variantes según quién orquesta** (`SKI` §6):

| Variante | Quién decide el paso siguiente |
| --- | --- |
| Spec Kit | La persona, paso a paso |
| Spec Kit con su CLI | El CLI (`specify workflow run speckit`): «Full SDD delivery cycle with specification and plan review gates»; corre specify, plan, tasks e implement, sin converge (`REF` 12) |
| Kiro | El producto: tres fases fijas; la persona revisa cada una |
| BMAD 7.2.1 | La persona, con un agente guía (`bmad`) que aconseja y seis especialistas a los que llama |

`SKI` §6 corrige la carta §1: BMAD no trae un orquestador que reparte (`bmad-loop` es externo) ni agentes SM y QA. Cierre: un SDD propio, con orquestador y reglas, es otra variante (LG-05, §6).

## 2. Unidades y temas, en orden de lectura

**Parte 1, el diseño:** U-N8.0 a U-N8.3. **Parte 2, las pruebas:** U-N8.4. La guía 4 es la primera parte: allí se escriben a mano una skill y un agente (el prompt estructurado, cuando entre: §8); acá Spec Kit es eso mismo, empaquetado por paso.

| Unidad | Objetivo | Prerrequisitos |
| --- | --- | --- |
| U-N8.0 El mapa de la estructura: de una funcionalidad al código (apertura; antes, puente) | Ubicar cada pieza y cada paso: quién orquesta, qué artefacto falta y qué decide la persona | U-N11.2 y U-N11.3. Sale la guía 3 |
| U-N8.1 Qué es SDD y por qué existe | = , y nombrar los pasos del ciclo | U-N1.2. U-N7.3 a U-N7.5, sólo recomendadas |
| U-N8.2 Constitución y especificación | = , con E1 desde una frase | = , sin U-N7.3: la frase de E1 la da `Caso-De-Estudio.md` |
| U-N8.3 Del plan al código sobre Clean | = , y revisar los artefactos antes de implementar | = |
| U-N8.4 Verificar contra la spec | = , y correr converge y pedir las pruebas desde la spec | = ; suma U-N5.5 para la E2E |

«=» es «sin cambio». **Focos:** U-N8.0 pasa de «C sobre B · E7» a «C · E1»; E7 sale de U-N8.1, 8.2 y 8.4 y queda sólo en EJ-N8.10 y EJ-N8.12. **U-N8.0 se evalúa** ubicando cinco artefactos de E1 sobre EJ-N8.18.

| Tema | Paso | Qué es · qué no es | Pregunta identificadora |
| --- | --- | --- | --- |
| T-N8.0.1 De una funcionalidad a la spec (antes «Qué cambia con el SDD») | — | De una frase sale la spec; de la spec, el código, que se verifica contra ella · no releva ni prioriza: parte de una idea que alguien ya trae (`EQI` §2) | Tengo una funcionalidad en una frase: ¿qué escribo antes del código, y con quién? |
| T-N8.0.5 Las capas de la estructura (nuevo) | SK-0 | La primera tabla de §1, y lo que deja `specify init`; pide Python 3.11+, `uv` y la clave de integración del agente · no es construir las piezas (guía 4) | ¿Qué piezas hay entre lo que pido y el código, y dónde vive cada una? |
| T-N8.0.6 Quién orquesta: las variantes (nuevo) | — | La segunda tabla de §1 · no es elegir herramienta, ni un equipo de agentes que decide solo | ¿Quién decide el paso siguiente: yo, la herramienta o un agente? |
| T-N8.0.4 Quién hace qué en cada paso | SK-1 a SK-9 | La tabla del ciclo en un solo nivel: paso, pregunta, artefacto, persona y agente · no es delegar la decisión | = |
| T-N8.0.3 Ubicarse: qué paso aplico | — | El artefacto que falta decide el paso | ¿Qué artefacto de esta funcionalidad todavía no existe, o no está aprobado? |
| T-N8.1.1 SDD y sus vecinos | — | La spec es el artefacto primario; «estándar» es una convención (§0) · no es cascada, prompt suelto ni el fin de la revisión | = |
| T-N8.1.3 El ciclo estándar (antes «El ciclo adoptado») | SK-1 a SK-9 | Seis pasos mínimos y tres opcionales (clarify, checklist, analyze). La constitución, una vez; el resto, por funcionalidad. Contraste: `CURSO` y Kiro (`SKI` §7) · no es cascada: implement y converge se repiten | = |
| T-N8.1.2 Los tres niveles | — | Los de `BB`, literales; Spec Kit es «spec-first only» (`BB`, 2025); qué se conserva lo decide quien mantiene el proyecto: «None is the default» (`SKI` §5) · no es la deriva | = |
| T-N8.2.1 Constitución | SK-1 | `.specify/memory/constitution.md`; el plan la comprueba («Constitution Check») · no es la spec de una funcionalidad ni el archivo de memoria del agente (T-N11.3.2) | = |
| T-N8.2.2 Specify (antes «Research y Specify») | SK-2 | El qué y el porqué, sin stack. Secciones de la plantilla: historias con prioridad e «Independent Test», escenarios Given/When/Then, casos borde, `FR-###`, `SC-###` y supuestos · no es diseño. «Fuera de alcance» va como supuesto | ¿Qué debe hacer el sistema, y por qué, sin decir cómo? |
| T-N8.2.3 Clarify | SK-3 | Opcional: hasta cinco preguntas, y vuelca las respuestas en la spec · no es revisión del código | = |
| T-N8.3.1 Plan | SK-4 | Recibe el stack. Fase 0, investigación (`research.md`); fase 1, diseño (`data-model.md`, `contracts/`) · no repite la spec | = |
| T-N8.3.2 Tareas | SK-6 | `tasks.md`: `[ID] [P?] [Story]`, una fase por historia. El orden regla → API → pantalla es regla de la constitución · las pruebas no salen solas (§3) | = |
| T-N8.3.4 Checklist y analyze (nuevo) | SK-5, SK-7 | Dos revisiones opcionales: checklist, «unit tests for your requirements», y analyze, la consistencia entre spec, plan y tasks, con la cobertura requisito → tarea · no revisan el código; SK-5 no es `checklists/requirements.md`, que crea specify (`REF` 12) | Antes de implementar, ¿la spec está completa y los tres artefactos dicen lo mismo? |
| T-N8.3.3 Implementar con un agente | SK-8 | Ejecuta `tasks.md` por fases. Un modo que no escribe (`CURSO`): SIN VERIFICAR en Spec Kit. En un cambio chico el ciclo sobra (`EQI` F10) · no es delegar la decisión | = |
| T-N8.4.4 Converge (nuevo) | SK-9 | El agente contrasta el código con spec, plan y tasks; deja «Converged» o tareas nuevas · no ejecuta pruebas (`REF` 2) ni es la revisión de la persona | ¿Quién dice que el ciclo terminó, y contra qué lo mide? |
| T-N8.4.1 Verificación de conformidad | — | Un caso por escenario Given/When/Then y por `SC-###`; matriz sin filas vacías (criterio de esta guía; ancla: la cobertura de analyze) · no es juzgar si el código es bueno | = |
| T-N8.4.3 Revisión humana y firma | — | Recorre los criterios, no el diff (criterio de esta guía); firma la persona; el compañero, por el Plan (§0) | = |
| T-N8.4.2 Deriva: el cambio entra por la spec (antes «Deriva y arcos de vuelta») | — | Un cambio de intención es una spec nueva o revisada; primero la spec, después plan y tareas (`EQI` F3 y F6) · no es un defecto de implementación | = |

Checklist corre entre plan y tasks: se lee después de Tareas, y la apertura lo avisa. **Ruta PPS si toma C:** sale T-N8.0.2 (era esencial); T-N8.0.5, esencial (sin SK-0 no corre T-N8.2.2); T-N8.0.6, T-N8.3.4 y T-N8.4.4, opcionales. Los 19 siguen «sin fuente en el Plan» (`ART` L497).

## 3. Parte 2: los specs para las pruebas, E2E incluidas

1. **La spec trae la base:** escenarios Given/When/Then, un «Independent Test» por historia y `SC-###` medibles (`SKI` §3).
2. **Las pruebas hay que pedirlas:** «Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach» (`REF` 1). Se piden en la descripción de SK-2, o TDD en SK-6; si alcanza con la constitución no tiene fuente: lo mide EJ-N8.9.
3. **No hay un paso propio de E2E** (`SKI` §3). El escenario de la historia P1 se pide como tarea, y el caso se escribe con la guía 2 (U-N5.5): es EJ-N8.17, en el bloque de la guía 2, que sigue sin id.
4. **Verificar es correr las pruebas y llenar la matriz** (T-N8.4.1), que arma la persona. Converge (T-N8.4.4) no las corre. Toda prueba generada con IA se ve fallar antes de aceptarla (T-N5.8.2).
5. **Variante que nombró quien pidió:** una spec cuya funcionalidad es la batería E2E de una pantalla que ya existe. Spec Kit admite el proyecto existente (`SKI` §5), pero no trae ese caso: SIN VERIFICAR hasta la corrida de EJ-N8.17, parte b.

## 4. El equipo

Nada en la guía 5. Una línea en la apertura: «Cómo trabaja un equipo con SDD es otra guía, A CONSTRUIR». `Guia-Equipo.semilla.md` recibe T-N8.0.2, su tabla y EJ-N8.11.

## 5. Tabla B ↔ C, como contraste

Se leen lado a lado; ninguna fila dice que una baja a la otra. Las equivalencias son analogías, criterio de esta guía.

| Eje | B · tradicional (guía 3) | C · SDD estándar (Spec Kit 1.4.9) |
| --- | --- | --- |
| Punto de partida | Un problema: visión, Goal y épicas | Una funcionalidad en una frase |
| Qué fija el comportamiento | Historia «dado, cuando, entonces» | `spec.md`: historias, escenarios, `FR-###` y `SC-###` |
| Reglas de siempre | Definición de terminado (T-N5.6.3) | Constitución (inferencia, `EQI` §4) |
| Dudas | Refinamiento (T-N7.5.2) | Clarify |
| Diseño técnico y tareas | Análisis técnico; tareas por capa (EJ-N7.9) | `plan.md` y `tasks.md` |
| Verificación | Criterios demostrados ante un compañero | Las pruebas corridas y la matriz criterio → prueba; converge sólo contrasta el código |
| Un cambio | Ítem nuevo en el backlog | Spec nueva o spec revisada |
| Lo que C no trae | Backlog, Sprint, asignación y eventos | No los nombran `README.md`, F1 ni F2 (`EQI` §2); `tasks-template.md` esboza una «Parallel Team Strategy» |
| Fijo en los dos | Esqueleto, entorno, contrato, terminado y datos sintéticos | ídem |

## 6. El SDD del PO

Sale de la base, con las siete propiedades, los arcos de vuelta y EJ-N8.1, 8.2, 8.3 y 8.15. Queda como variante en la LG-05, complementaria. La guía lo nombra una vez (T-N8.0.6) y no lo enseña.

## 7. Ejemplos

| Id · estado | Qué es | Tema |
| --- | --- | --- |
| EJ-N8.16 (nuevo) · Ext | Las tres plantillas y la página del ciclo de Spec Kit `v1.4.9`, con URL; se leen | T-N8.1.3, T-N8.2.2, T-N8.3.1, T-N8.3.2 |
| EJ-N8.5 · AC | Spec Kit fijado en `v1.4.9` y `specify init --here --force --integration <clave>` sobre el esqueleto EJ-N1.11 (`REF` 6); y la constitución vial, citada del Plan | T-N8.0.5, T-N8.2.1 |
| EJ-N8.6 · AC | `spec.md` de E1 desde una frase; el pedido suelto como versión mala | T-N8.2.2 |
| EJ-N8.8 · AC | `plan.md`, el checklist (SK-5), `tasks.md` y el informe de analyze | U-N8.3 |
| EJ-N8.9 · AC | Implement con las pruebas pedidas en SK-2, converge, la matriz y el cambio de E2 por la spec | T-N8.3.3, U-N8.4 |
| EJ-N8.17 (nuevo) · AC | a) La E2E de la historia P1 de E1 (alta de un tramo), pedida desde la spec; b) la variante de §3.5 sobre esa pantalla ya hecha | Bloque de la guía 2 |
| EJ-N8.18 (nuevo) · AC | `02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md`: resume U-N8.0 | T-N8.0.3, T-N8.0.5, T-N8.0.6; evaluación de U-N8.0 |
| EJ-N8.10 · AC, ILUSTRATIVO | `Comparacion.md`: E1 con B y con C; y C a mano (guía 4) frente a C con Spec Kit | Etapa 4 |

EJ-N8.7 se corre con SK-3, ya no con la entrevista de `CURSO`. Siguen igual EJ-N8.12 (ahora, la tabla de §5) y EJ-N8.4 (E, contraejemplo).

**Quién los corre.** El ejecutor de la mesa, con Spec Kit 1.4.9 y su agente de código, que es su herramienta de trabajo y nunca el motor de una aplicación (AJ-4). `SALIDA.md` registra herramienta, modelo, versión y fecha. **Con un modelo local: SIN VERIFICAR** (`SKI` §4): ningún ejemplo lo promete antes de una corrida propia de SK-2 y SK-3 sobre E1 que mida si cierra y en cuántas vueltas.

## 8. Qué arrastra

- **`ART` §3.2** (la línea C y su tabla, §5) **y §2.1, §4.1.1, §4.2, §4.3.2, §4.3.3 y §8:** E7 sale de los focos de N8 (§2); la flecha N7 → N8 pasa a recomendación; la ruta C ya no pide U-N7.5; CON-5 va a T-N8.1.3, y CON-7 remite desde T-N8.0.5. `PLAN` §6.3: la 5 espera la 4, no la 3.
- **Guía 4:** suma la remisión a Spec Kit como sus piezas empaquetadas; T-N11.5.1 se coteja con `SKI` §6. **Hueco:** ninguno de sus 17 temas enseña el prompt estructurado (`REF` 5), que quien pidió quiere en la primera parte: tema nuevo (T-N11.3.4, libre en `ART`) o dentro de T-N11.3.1; lo decide la cohesión.
- **Guía 2:** U-N5.5 recibe la remisión de EJ-N8.17. **Guía 3:** su metodología «con C» (`ART` L1021) deja de bajar la historia a una spec.
- **ID-2C (fase 1158):** una carpeta `specs/NNN-…/` por funcionalidad y la constitución una vez; sale «el nivel de producto es el de B». **U-N13.8 con C:** los mismos artefactos, más converge.
- **Láminas:** LC-00 (nodos `C1` a `C6`) se alinea con los seis pasos mínimos; la LG-03 deja de ser hermana.
- **`TR5` §5:** las plantillas son las de Spec Kit.

## 9. Filas para la errata 2.1.3, §1

Están en `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §1, con su origen: las ocho del rediseño y dos de la refutación (focos y ruta PPS; el prompt estructurado en la guía 4).

## 10. Lo que queda abierto

- SIN VERIFICAR: el ciclo con un modelo local; cómo carga cada agente la constitución junto a su archivo de memoria; la variante E2E de §3 (EJ-N8.17 b); si la constitución alcanza para pedir las pruebas (EJ-N8.9); implement sin escribir; la tabla de niveles de `SDDG`.
- Lo decide la cohesión: si T-N8.3.4 se parte en dos temas.
