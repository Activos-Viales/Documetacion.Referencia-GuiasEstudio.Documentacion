| Fila | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | comisión constructora N11 |
| Corrige | — (núcleo nuevo de la versión 2.0) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §3.2 (convenciones que no se rompen: clase de ancla en todo hallazgo, un `C` sólo funda una pregunta, colisión de un término sólo con E1) y §3.3 (filtros de juicio: «comportamiento no es restricción», «origen del hecho») |
| Contrato | Carta `EXP/evidencia/026-carta-constructora-version-2.md` §4, ítem N11; folio 011 (Q8, Q9, restricciones 5 a 9, voz V-AGT) |

# N11 — Agentes, orquestación, skills y memoria, y los marcos para construir y para organizar agentes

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
9. [Propuestas [MC] evaluadas](#9-propuestas-mc-evaluadas)
10. [Fuentes](#10-fuentes)
11. [Lo que revisé y está bien](#11-lo-que-revisé-y-está-bien)
12. [Control de cambios](#12-control-de-cambios)

## 0. Convención de anclas

Raíz: `/vm_ext/workspaces/workspace-dev`. Rigen las siglas de `ART` §0 (`CT/`, `LD/`, `N1`…`N10`, `NI`) y estas propias:

| Sigla | Ruta desde la raíz |
| --- | --- |
| `DEV` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md` (borrador 12, 667 líneas) |
| `ART` | `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, versión 1.5 |
| `011` | `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/actuaciones/011-providencia-devolucion-y-version-2.md` |
| `CG-GEN`, `CG-MET` | `LD/Guides/IA/Claude-Guide/General-Guide.md`; `LD/Guides/IA/Claude-Guide/Metodologias-Guide.md` |
| `SDD-PROMPT` | `LD/Guides/IA/SDD-Guide/Metodologia-Prompting-SDD-Guide.md` |
| `AIL`, `AIX/` | `LD/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Dot-Net-Integration-AI-Layer-Guide.md`; su carpeta `Examples/` (la misma sigla que usa N12) |
| `P:` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/` (Plan de Trabajo) |
| `ISDD` | `CT/INPUTs/Temario-SDD-En-Dot.NET.md` (temario de entrada de quien pidió) |
| `KB-SKILL` | `IA/IA.Knowledge.Base/Adapters/agent-skills/cargar-conocimiento/SKILL.md` |
| `LE-README` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md` |

Revisiones: Lab-Documentos @ `19fa5b9` (2026-11-27); IA.Knowledge.Base @ `5ff3b68` (2026-12-06) [E1: `git log -1`]. Las rutas de ejemplo se comprobaron con `ls` el 2026-12-08. Las URL se consultaron el 2026-12-08. Marcas: existente, A CONSTRUIR, ILUSTRATIVO y SIN VERIFICAR (N10 §6.1). Clases de ancla: E1 a E4 y C (`IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3).

**Investigación externa** (R1): 0 búsquedas y 5 páginas abiertas (las tres de la comisión; en la aplicación, el *quickstart* y la página de LiteLLM del Agents SDK); versiones desde las API de PyPI, NuGet, npm, nodejs.org, python.org y Docker Hub con `curl` [E1]. GitHub: BLOQUEO en §10.

## 1. Propósito y alcance del núcleo

### 1.1 Foco, guía y relación con los tres focos

N11 es el núcleo de la **guía 4, «Agentes, orquestación, skills y memoria»**, que quien pidió pidió anteponer a la de SDD: «tal vez necesitemos hacer una guia que se anteponga a la de SDD con estos temas» (`DEV:L646`; ordenado en `DEV:L158`) [E2]. No es un foco nuevo: es el fundamento que usan el foco C (guía 5, N8) y la guía 6 (N12, capa de IA).
- **Sirve a:** la guía 5 (SDD con Claude usa memoria, skills y subagentes, `DEV:L21`, `DEV:L62-L65`) y la guía 6 (comparte modelo, contexto, herramienta, agente y memoria, `DEV:L164`, [MC] adoptada en §9).
- **La usan:** las rutas 1-2-4-5 y 1-2-4-6 (`DEV:L253-L256`, [MC]; las decide ENM-C).
- **Nombre:** «SDD», no «spec» (`DEV:L646`) [E2]: la spec es el artefacto y SDD el método.

**Temas que son dueños de este núcleo y de ningún otro** (`DEV:L279`, un solo lugar dueño):

| Concepto | Dueño | Quién lo usa y remite |
| --- | --- | --- |
| Modelo y contexto (qué ve el modelo) | N11, T-N11.1.1 | N8 (Research con contexto propio), N12 |
| Herramienta (función que el modelo pide y el código ejecuta) | N11, T-N11.1.2 | N12 (herramienta sobre un caso de uso, `AIFunction`) |
| Agente, agente definido y subagente | N11, T-N11.2.1 y T-N11.2.2 | N8 (subagente de Research y revisor), N12 |
| Orquestación | N11, T-N11.2.3 | N8, N12 (workflows de MAF dentro de la aplicación) |
| Skill | N11, T-N11.3.1 | N8 (una skill por fase) |
| Servidor MCP como concepto: el «de dónde» de las herramientas (`CG-MET:L242`) | N11, T-N11.3.3 | N12 (exponer las herramientas de la aplicación por MCP, T-N12.5.4, `AIL` §9.6–§9.9) |
| Memoria y el archivo de memoria del proyecto (`CLAUDE.md`, `AGENTS.md`) como **mecanismo** | N11, T-N11.3.2 | N8: la **constitución** como artefacto SDD y su contenido sigue siendo de T-N8.2.1 (ver §2, desacuerdo 2) |
| Los seis marcos del dictado de la 01:02 | N11, U-N11.4 y U-N11.5 | N8 (BMAD y Agent OS como formas de SDD), N12 (la familia de construir dentro de .NET) |

### 1.2 Capacidades del proyecto que cubre

El Plan de Trabajo no nombra agentes ni asistentes de IA [E1: `grep -n -i -w 'agente\|agentes\|asistente\|asistentes\|IA\|copilot\|claude'` sobre `PM`, `PC` y `PA` devuelve sólo `PM:L113` y `PM:L148`, sobre el README y la CI del repositorio del Plan, no sobre el practicante]. La capacidad sale de la respuesta a L-2: «es un tema que hay que introducir en las curriculas» (`DEV:L646`) [E2], con la condición de L-2: sin datos reales de SigmaVial ni del organismo (`DEV:L75`; `011` §5, restricción 8) [E4].

### 1.3 Escenarios, contextos y actores

- **E1** y **E2**: las dos tareas del ejemplo común, consulta y registro sobre un tramo (`DEV:L210-L212`) [E2], **sin la aplicación**: asistente de consola con datos inventados.
- **E7**: la familia de organizar construye el asistente con un agente de código (`DEV:L216-L219`) [E2].
- **C1**: la familia de organizar es C. **C2** no aplica (la web y MAUI son de N12). **C3**: «Marca PPS» en §4.
- **Actores:** el practicante y el grupo que integra IA (`DEV:L83`); los usuarios del ejemplo son los de `ART` §2.3: consulta (nivel 1) para la primera tarea y carga (nivel 2) para el registro.

### 1.4 Qué queda fuera

| Fuera | Motivo y ancla |
| --- | --- |
| La capa de IA dentro de la aplicación .NET: `IChatClient`, RAG, diseño conversacional, medición | Es de N12, guía 6 (`DEV:L164`, «en la de capa de IA, la IA está dentro del software») [E2] |
| El ciclo SDD (Research, Specify, Clarify, Build, verificar) y el contenido de la constitución | Es de N8 (N8 §3.2, P1 a P13) [E2]; N11 da las piezas que el ciclo usa |
| Fundamentos de modelos de lenguaje (transformers, preentrenamiento) | N8 §1.4 los dejó fuera por ser otro tema [E2]; N11 sólo enseña qué ve el modelo y qué no |
| Los doce agentes por capa de `ISDD:L333-L345` | Se enseña el agente especializado con dos casos, el que investiga y el que revisa (`DEV:L65`); el catálogo, lectura de referencia |
| LangGraph como ejemplo propio | Va dentro de LangChain (`DEV:L202`); su uso desde .NET por HTTP es de N12 (`AIL:L2188-L2207`) [E2] |

## 2. Voces de la comisión

| Voz | Aportó | Objetó |
| --- | --- | --- |
| V-AGT | Los siete conceptos con fuente; las versiones de §4; el Claude Agent SDK entre las dos familias | «Herramienta» con dos sentidos (desacuerdo 1) |
| V-SDD | N11 enseña el mecanismo y N8 el uso por fase (`DEV:L62-L65`) | La constitución con dos dueños (desacuerdo 2) |
| .NET | MAF como camino de .NET, SK sólo para quien migra (`AIL:L2333`) | Python en `Ejemplos.sln` (desacuerdo 4) |
| Contenidos académicos | Verbos observables; la prueba de identificación de N10 §5.5 | Ejemplos que piden suscripción (desacuerdo 5) |
| Editores | El orden fijo de preguntas (`DEV:L199`) y `Comparacion.md` como cierre | Versiones de la casa desactualizadas (desacuerdo 3) |
| V-NOV (lector novato) | Marcó tres puntos donde se pierde (abajo) | No decide contenido |

**Desacuerdos y cómo se resolvieron:**
1. **«Herramienta».** En `CG-GEN:L89` «la herramienta» es Claude Code, el programa que ejecuta al modelo; en `AIL:L807` la herramienta es lo que «el modelo pide, la aplicación ejecuta» [E2]. Resolución: en la guía 4, **herramienta** es la función que el modelo pide y el código ejecuta; al programa se lo llama **agente de código** (Claude Code, Codex). La guía lo declara en el glosario y en T-N11.1.2 [E4: regla de dueño único, `DEV:L279`].
2. **Constitución.** N8 la tiene como T-N8.2.1 (N8 §3.2, P3) y `DEV:L63` la llama «la memoria». Resolución: N11 es dueño de la memoria y del archivo de memoria del proyecto como mecanismo (qué carga el agente de código, cuándo y con qué costo, `CG-GEN:L215-L216`, §4.7); N8 sigue dueño de qué escribe un proyecto SDD en su constitución. Cada uno remite al otro en una línea.
3. **Versiones de MAF y SK.** La casa fija `Microsoft.Agents.AI` 1.26.0 y `Microsoft.SemanticKernel` 1.81.0, verificadas el 2026-10-27 (`AIL:L4771`, `AIL:L4777`) [E2]; NuGet da hoy 1.29.0 (publicada el 2026-12-07) y 1.83.0 (2026-12-04) [E1, §4]. Resolución: el temario registra las dos y **fija la de la casa** (1.26.0 y 1.81.0, con `Microsoft.Extensions.AI` 10.11.0), porque con ella se resolvieron y corrieron los ejemplos existentes (`AIL:L4760`, `L4771-L4777`, «confirmado el 2026-10-29 en los paquetes resueltos») [E2]. La vigente entra sólo con una corrida que la verifique. Si el trazado adopta el `Directory.Packages.props` único del árbol propuesto (`DEV:L294`, `L301`, [MC], §9, propuesta 8), la versión es la misma de la guía 6; si no lo adopta, rige esta misma regla en cada guía.
4. **Python en una solución .NET.** Se adopta `DEV:L202`, con dependencias fijadas en `requirements.txt` (A CONSTRUIR); ver §9, propuesta 5.
5. **Ejemplos que piden suscripción.** Se adopta `DEV:L222`: artefactos y conversación capturada en `SALIDA.md`, que se estudian sin correrlos.

**Marcas de V-NOV, corregidas o declaradas:**
- «¿Qué es el contexto?» aparecía antes de definirse: T-N11.1.1 abre ahora la cadena (P1), y P1 parte del chat con un asistente, que el novato ya usa, como pide `DEV:L117`.
- «Agents SDK» y «Agent Skills» se confunden por el nombre: la cadena los separa (P11 y P15) y las tablas de §4 dicen el fabricante.
- «Orquestación» suena a servidores: T-N11.2.3 abre con el caso propio (un agente que reparte dos tareas) antes de los patrones, cuyos nombres en inglés van con su traducción (declarado).

## 3. Mapa conceptual y cadena de preguntas

### 3.1 Mapa conceptual

```mermaid
flowchart TB
  M[Modelo] -->|lee| CX[Contexto]
  CX --> AG[Agente: el modelo dirige el bucle]
  H[Herramienta: el modelo pide, el código ejecuta] --> AG
  SK[Skill: instrucciones que el agente lee] --> CX
  MEM[Memoria: conversación y proyecto] --> CX
  AG --> SUB[Subagentes con contexto propio]
  ORQ[Orquestación] -->|coordina| AG & SUB
  subgraph Construir[Familia: construir agentes con código]
    LC[LangChain + LangGraph]
    OA[OpenAI Agents SDK · al lado Claude Agent SDK]
    MAF[Semantic Kernel y su sucesor MAF]
  end
  subgraph Organizar[Familia: organizar agentes de desarrollo]
    BM[BMAD Method]
    AO[Agent OS]
    AS[Agent Skills]
  end
  AG -.se nombra en.-> Construir & Organizar
  Construir & Organizar --> EC[Ejemplo común: asistente de inspección]
  EC --> CMP[Comparacion.md]
  Construir -.retoma.-> G6[Guía 6 · N12]
  Organizar -.retoma.-> G5[Guía 5 · N8]
```

### 3.2 Cadena de preguntas

Va de lo general a lo particular, a la manera del mapa-simple (N10 §3.1). Cada respuesta deja el artefacto que usa la pregunta siguiente.

| # | Pregunta identificadora | Concepto (tema) | Vecino descartado | Artefacto | Lo usa |
| --- | --- | --- | --- | --- | --- |
| P1 | Cuando le escribo a un asistente en un chat, ¿qué texto tiene delante el modelo al responder, y qué queda afuera aunque exista en el disco? | Modelo y contexto (T-N11.1.1) | La memoria, que es de donde sale parte de ese texto | Lista de lo que entra al contexto en una corrida | P2 |
| P2 | ¿Cómo hace el modelo algo que el texto solo no hace, como leer una base o guardar un dato? | Herramienta (T-N11.1.2) | La skill, que son instrucciones y no se ejecuta | Firma de una herramienta | P3 |
| P3 | ¿Quién decide el próximo paso: el código o el modelo? | Agente (T-N11.2.1) | El workflow, donde el camino lo fija el código | Decisión de escalón | P4 |
| P4 | ¿Cuándo conviene que otro agente haga una parte, con su propio contexto? | Agente definido y subagente (T-N11.2.2) | Un prompt más largo para el mismo agente | Ficha de un agente (`Plantilla-Agente.md`) | P5 |
| P5 | Si hay varios agentes o pasos, ¿quién reparte, en qué orden y quién decide al final? | Orquestación (T-N11.2.3) | El agente que hace todo solo | Esquema de coordinación | P6 |
| P6 | ¿Cómo se escribe una vez un procedimiento que el agente sigue cada vez que la tarea lo pide? | Skill (T-N11.3.1) | La herramienta (P2) y la regla del prompt | `SKILL.md` | P7 |
| P7 | ¿Qué tiene que recordar el agente entre un mensaje y otro, y entre una sesión y otra? | Memoria (T-N11.3.2) | El contexto de una sola corrida | Archivo de memoria del proyecto (`Plantilla-CLAUDE.md`) | P8 |
| P8 | Para fijar un comportamiento, ¿regla, memoria, `CLAUDE.md`, hook, skill, agente o servidor MCP? | Elección del mecanismo (T-N11.3.3) | «Ponerlo todo en el prompt» | Decisión con su motivo | P9 |
| P9 | ¿El agente va a vivir dentro de mi aplicación o va a trabajar sobre mi proyecto? | Las dos familias (apertura de U-N11.4) | Elegir por el nombre del framework | Familia elegida | P10 a P15 |
| P10 | ¿Cómo armo el agente combinando piezas intercambiables (modelo, herramientas, memoria) y, si el proceso es largo y con estado, cómo lo orquesto? | LangChain, con LangGraph para la orquestación con estado (T-N11.4.1) | El OpenAI Agents SDK, que se presenta «with very few abstractions» (§4.4) | Ejemplo 01 | P16 |
| P11 | ¿Cómo escribo mi propio bucle de agente con pocas piezas, y hago que un agente le pase el trabajo a otro? | Agents SDK (T-N11.4.2) | El Claude Agent SDK, que no da piezas para escribir el bucle: da el motor ya hecho de un agente de código | Ejemplo 02 | P16 |
| P12 | ¿Cómo armo el agente en .NET? | Semantic Kernel y MAF (T-N11.4.3) | Microsoft.Extensions.AI sin agente (escalón 1) | Ejemplo 03 | P16 |
| P13 | ¿Cómo reparto el desarrollo entre roles de agentes, como un equipo? | BMAD Method (T-N11.5.1) | Un solo agente con un prompt largo | Ejemplo 04 | P16 |
| P14 | ¿Cómo descubro y documento los estándares de código que el proyecto ya sigue, y hago que cada spec nueva salga alineada con ellos? | Agent OS (T-N11.5.2) | `CLAUDE.md`, que se carga en cada sesión (`CG-GEN:L216`) pero no descubre estándares ni da forma a una spec; la constitución de N8, una sola pieza del problema | Ejemplo 05 | P16 |
| P15 | ¿Cómo empaqueto una capacidad para que la usen distintos agentes de código? | Agent Skills (T-N11.5.3) | La skill de un solo producto (P6) | Ejemplo 06 | P16 |
| P16 | Con el mismo enunciado, ¿dónde pone cada marco el agente, la herramienta, la orquestación, la memoria y la skill? | Contraste (U-N11.6) | Elegir por popularidad | `Comparacion.md` | Guías 5 y 6 |

## 4. Plan de unidades

Seis unidades: tres de conceptos, dos de marcos y una de contraste (§9, propuesta 2, adaptada). Cada unidad lleva su marca PPS. Es «sin fuente en el Plan» en las seis, porque el Plan no nombra agentes [E1, §1.2]. Por la respuesta a L-1 y L-5, la guía va completa y la marca es sólo de la ruta de la PPS (`DEV:L81-L87`) [E4]. Si la PPS usa la línea C, U-N11.1 a U-N11.3 son prerrequisito de U-N8.2 y U-N8.3, y la marca la fija la ruta de la PPS (la decide ENM-C). Los objetivos son criterio de esta comisión (N10 §5.1).

**Foco de las seis:** derivado; es el fundamento del foco C (N8) y de la guía 6 (N12) (§1.1). **Evaluación:** cada unidad dice qué punto ejercita de la definición de terminado del Plan, que tiene seis: «1) criterios de aceptación demostrados ante un compañero; … 4) revisada …; 5) fecha y autor en toda escritura; 6) documentación y registro de avance al día» (`P:indexes/02_PLAN-ANEXOS.md:L239`) [E2]. La elección del punto es criterio de esta aplicación (N10 §5.5).

**Orden de preguntas de las seis secciones de marcos** (U-N11.4 y U-N11.5; `DEV:L199`, adoptado con una suma): 1) qué es y quién lo mantiene; 2) qué resuelve y **qué no es**; 3) cómo nombra los siete conceptos de U-N11.1 a U-N11.3; 4) cómo se instala, con versión fija, fuente oficial y fecha de verificación; 5) su ejemplo; 6) cuándo conviene y cuándo no. La suma es el «qué no es» de N10 §4, sección 2.

### 4.1 U-N11.1 — Modelo, contexto y herramienta

- **Escenarios:** E1 y E2 (las dos tareas). **Marca PPS:** sin fuente en el Plan.
- **Objetivo:** dada una corrida de un asistente, el novel lista qué entró al contexto y qué herramienta pidió el modelo, y distingue qué ejecutó el modelo y qué ejecutó el código.
- **Prerrequisitos:** U-N1.0 (C#). Ninguno de IA.
- **Temas:**
  - **T-N11.1.1 Modelo y contexto.** El modelo «interpreta, razona y decide con el texto que tiene en contexto» (`CG-GEN:L88`) [E2]; lo que no está en el contexto no existe para él. Costo: cada archivo cargado ocupa contexto (`CG-GEN` §4.7, L343) [E2]. El tema separa los tres planos, modelo, programa que lo ejecuta y manejo (`CG-GEN:L81-L91`) [E2], para no atribuirle al modelo lo que hace el programa. Qué no es: no es la memoria, que es una de las fuentes del contexto.
  - **T-N11.1.2 Herramienta.** «Llamada con herramientas: el modelo pide, la aplicación ejecuta» (`AIL:L807`) [E2]. Qué no es: no es la skill (T-N11.3.1) ni «la herramienta» en el sentido de `CG-GEN:L89`, que la guía llama agente de código (§2, desacuerdo 1).
- **Preguntas guía:** P1 y P2; ¿qué pasa si la herramienta devuelve más datos de los necesarios?; ¿cuándo no hace falta herramienta? (cuando el dato cabe en el contexto fijo, escalón 0 de `AIL:L806`).
- **Metodología:** leer una corrida capturada (`SALIDA.md` de EJ-N11.12) y marcar contexto, pedido de herramienta y respuesta. Con B y con C es igual: el concepto no depende del método.
- **Ejemplos:** EJ-N12.8 (existente, de N12; §5); EJ-N11.12 (A CONSTRUIR: su herramienta `consultar_defectos`).
- **Evaluación:** prueba de identificación de N10 §5.5 con P1 y P2, y la corrida marcada, explicada ante un compañero (punto 1).

### 4.2 U-N11.2 — Agente, subagente y orquestación

- **Escenarios:** E2 (registro con aprobación) y E7 (el revisor de N8). **Marca PPS:** sin fuente en el Plan.
- **Objetivo:** el novel decide, para una tarea dada, si alcanza con una llamada con herramientas, un workflow o un agente, y si conviene un segundo agente, y lo justifica.
- **Prerrequisitos:** U-N11.1.
- **Temas:**
  - **T-N11.2.1 Agente.** En la escalera de agencia, el agente es el escalón en que «el modelo dirige el bucle», y el workflow aquel en que el «camino [es] fijo en código» (`AIL:L808-L809`) [E2]. `ISDD` §10.1 y §10.2 listan sus componentes: rol, instrucciones, contexto, herramientas, memoria de trabajo y criterios de finalización (`ISDD:L307-L331`) [E2]. Qué no es: un asistente que sólo responde texto (escalón 0).
  - **T-N11.2.2 Agente definido y subagente.** El agente efímero «nace con una carta escrita en ese momento y desaparece al terminar»; el definido es «un archivo markdown con encabezado YAML» con nombre propio (`CG-GEN:L446-L451`) [E2]. Con Claude, el subagente que investiga en Research y el que revisa en la verificación (`DEV:L65`) [E2]. Qué no es: un rol escrito dentro del mismo prompt, que comparte el contexto del agente principal.
  - **T-N11.2.3 Orquestación.** Quién reparte, en qué orden y quién decide: centralizada o descentralizada, secuencial o paralela, jerárquica (`ISDD:L361-L368`) [E2]; en MAF, «sequential, concurrent, handoff, group-chat, and Magentic» (`AIL:L4887`) [E2]; la supervisión humana (`ISDD:L356`). En la casa, la persona como «puente decisional» entre dos agentes (`SDD-PROMPT:L60-L62`) [E2]. Qué no es: más agentes no es mejor; `AIX/12-Uno-O-Varios-Agentes/` mide si hace falta un segundo.
- **Preguntas guía:** P3 a P5; ¿qué controla la persona antes de que una escritura ocurra?; ¿cuándo no aplica un agente? («Si alcanza una función, no se usa un agente», `AIL:L2125`) [E2].
- **Metodología:** con C, el novel define en `.claude/agents/` el revisor de la porción de N8; con B, el mismo análisis decide que no hace falta agente. Actividad: dibujar en mermaid la orquestación de la verificación de N8.
- **Ejemplos:** EJ-N11.1 (existente); EJ-N12.11 y EJ-N12.12 (existentes, de N12; §5).
- **Evaluación:** entrega una decisión de escalón con su motivo, para el registro del bache del ejemplo común, revisada por un compañero (punto 4).

### 4.3 U-N11.3 — Skills y memoria

- **Escenarios:** E7. **Marca PPS:** sin fuente en el Plan.
- **Objetivo:** el novel escribe un `SKILL.md` válido y un archivo de memoria del proyecto, y elige, para un comportamiento dado, el mecanismo que corresponde.
- **Prerrequisitos:** U-N11.2.
- **Temas:**
  - **T-N11.3.1 Skill.** «Una carpeta con un `SKILL.md` (encabezado YAML con `name` y `description`, más instrucciones)»; su descripción está siempre en contexto y el cuerpo entra sólo cuando se usa (`CG-MET:L92-L94`) [E2]. Responde al «cómo» (`CG-MET:L39`). Qué no es: no es una herramienta; no se ejecuta, se lee (`DEV:L220`).
  - **T-N11.3.2 Memoria.** Dos sentidos que la guía separa: la memoria de la conversación, que en MAF es `AgentSession` (`AIL:L2125`) [E2]; y la persistente, «archivos markdown que el agente escribe y lee para conservar entre sesiones lo que no está en el código» (`CG-GEN:L243-L245`) [E2], más `CLAUDE.md`, que se carga en cada sesión del proyecto (`CG-GEN:L216`) [E2]. En el OpenAI Agents SDK, «Sessions: A persistent memory layer for maintaining working context within an agent loop» (§4.4) [E2]. Qué no es: la constitución como artefacto SDD (T-N8.2.1).
  - **T-N11.3.3 Elegir el mecanismo.** Regla en el prompt, memoria, `CLAUDE.md`, hook, skill, agente definido, servidor MCP o plugin (`CG-GEN:L207-L235`) [E2]; «El agente es el *quién*, la skill el *cómo* y el MCP el *de dónde*» (`CG-MET:L242`) [E2]. El servidor MCP como concepto es de este tema: un proceso aparte que ofrece herramientas a los agentes (EJ-N12.13); cómo lo expone una aplicación .NET es de N12 (T-N12.5.4).
- **Preguntas guía:** P6 a P8; ¿qué se rompe si la skill y el conocimiento que resume no se sincronizan? (`CG-MET:L126`); ¿cuándo no conviene una skill? (cuando el comportamiento debe valer siempre: hook, `CG-GEN:L233`).
- **Metodología:** con C, la skill de especificar y la de verificar de N8 (`DEV:L54`, `DEV:L59`); con B, una skill de redactar la historia de usuario de N7. Plantillas de la guía 4: `Plantilla-CLAUDE.md`, `Plantilla-Agente.md`, `Plantilla-Skill.md` (`DEV:L339`, `DEV:L416`; [MC], adoptada en §9, propuesta 9).
- **Ejemplos:** EJ-N11.2 y EJ-N11.8 (existentes); EJ-N12.13 (existente, de N12; §5); EJ-N11.15 (A CONSTRUIR).
- **Evaluación:** un `SKILL.md` que cumple la especificación de Agent Skills (nombre en minúsculas y guiones, igual a la carpeta, descripción de 1 a 1024 caracteres) (§4.5), y el archivo de memoria del proyecto, los dos dentro del repositorio (punto 6).

### 4.4 U-N11.4 — Frameworks para construir agentes con código

- **Escenarios:** E1 y E2. **Marca PPS:** sin fuente en el Plan.
- **Objetivo:** el novel ejecuta o lee el asistente de inspección en los tres marcos, y señala en cada uno dónde se definen el agente, las herramientas y la memoria.
- **Prerrequisitos:** U-N11.1 a U-N11.3; para T-N11.4.3, U-N1.5 (caso de uso). Python básico para T-N11.4.1 y T-N11.4.2: **no hay unidad de Python en el temario**; queda declarado como prerrequisito externo (V-NOV).
- **Apertura: las dos familias** (`DEV:L195-L197`, adoptada). «Para construir agentes, con código: el agente vive dentro de la aplicación»; «para organizar a los agentes que desarrollan: el agente trabaja sobre el proyecto».

| Tema | Marco y versión fija | Fuente oficial y fecha | Qué dice la fuente |
| --- | --- | --- | --- |
| T-N11.4.1 LangChain (con LangGraph) | `langchain` 1.5.2 (PyPI, 2026-11-18), Python ≥ 3.11; `langgraph` 1.2.25 (2026-12-01) | https://docs.langchain.com/ y https://pypi.org/project/langchain/, 2026-12-08 [E1: API JSON de PyPI] | PyPI: «Building applications with LLMs through composability»; LangGraph: «Building stateful, multi-actor applications with LLMs» [E1]. LangGraph es «a low-level orchestration framework and runtime for building, managing, and deploying long-running, stateful agents» (`AIL:L2190`) [E2]. No hay LangGraph oficial para .NET (`AIL:L2192`) [E2]. Licencia MIT [E1] |
| T-N11.4.2 Agents SDK | `openai-agents` 0.26.2 (PyPI, 2026-12-01), Python ≥ 3.10. Al lado: `claude-agent-sdk` 0.2.190 (PyPI, 2026-12-04), Python ≥ 3.10 | https://openai.github.io/openai-agents-python/ y https://pypi.org/project/claude-agent-sdk/, 2026-12-08 | OpenAI: «enables you to build agentic AI apps in a lightweight, easy-to-use package with very few abstractions»; primitivas: «Agents, which are LLMs equipped with instructions and tools», *handoffs* y agentes como herramienta «allow agents to delegate to other agents», *guardrails*, *sessions* (memoria) y *tracing*; admite «non-OpenAI providers» [E2: página abierta]. Claude Agent SDK, según PyPI: «Python SDK for Claude Code» [E1] |
| T-N11.4.3 Semantic Kernel y su sucesor, MAF | Fija: `Microsoft.Agents.AI` 1.26.0 y `Microsoft.SemanticKernel` 1.81.0, las de la casa (`AIL:L4771`, `AIL:L4777`; §2, desacuerdo 3). Vigentes: 1.29.0 (NuGet, 2026-12-07) y 1.83.0 (NuGet, 2026-12-04) | https://api.nuget.org (índice y registro de cada paquete), 2026-12-08 [E1]; anuncio y README citados en `AIL` [REF-117], [REF-136] | «Microsoft presenta a Agent Framework (MAF) como sucesor directo de Semantic Kernel y de AutoGen» (`AIL:L2115`); el README de SK: «Semantic Kernel is now Microsoft Agent Framework!» (`AIL:L2126`) [E2]. Criterio de la casa: «SK sólo si ya está» (`AIL:L2333`) [E2] |

- **Qué no es cada uno:** LangChain no es LangGraph ni un producto de .NET, ni el OpenAI Agents SDK, que se presenta con pocas abstracciones y no como composición de piezas; el OpenAI Agents SDK no es la API de OpenAI a secas, y el Claude Agent SDK no es un marco para escribir el bucle propio sino el motor de un agente de código como biblioteca (`DEV:L200`; PyPI) [E2]; MAF no es Microsoft.Extensions.AI, sobre la que se construye (`AIL:L2125`).
- **Preguntas guía:** P9 a P12, en el orden fijo de las seis secciones; ¿cuándo no aplica? (LangChain y el Agents SDK, en un proyecto .NET nuevo; SK, en un proyecto nuevo).
- **Metodología:** con B y con C igual; el ejemplo se lee contra `00-Comun/`.
- **Ejemplos:** EJ-N12.14 (existente, de N12; §5); EJ-N11.9 a EJ-N11.12 (A CONSTRUIR).
- **Evaluación:** en un marco a elección, el novel corre o lee el asistente y marca en el código dónde están el agente, las herramientas y la memoria, ante un compañero (punto 1); el bache registrado guarda fecha y autor (punto 5).
- **Modelo local.** La casa usa Ollama con `OllamaSharp` 5.5.0, que implementa `IChatClient` (`AIL:L4764`; `LE-README:L49`) [E2]: vale para MAF. Para LangChain existe el paquete oficial `langchain-ollama`, «An integration package connecting Ollama and LangChain», del repositorio `langchain-ai/langchain` [E1: PyPI]; que el ejemplo corra con él se confirma en el piloto. Para el Agents SDK, Ollama es SIN VERIFICAR: la página nombra proveedores no OpenAI y LiteLLM, y ni su *quickstart* ni la página de LiteLLM nombran Ollama [E2: páginas abiertas]. Si no se confirma, hace falta la clave `OPENAI_API_KEY`, que el *quickstart* pide con `export OPENAI_API_KEY=sk-...` [E2] (`DEV:L223`).

**Herramientas y entorno de los ejemplos** (consultados el 2026-12-08):

| Herramienta | Versión fija | Fuente |
| --- | --- | --- |
| Python | 3.13.18 (2026-10-25): la rama más alta que declaran a la vez `langchain`, `langgraph`, `openai-agents` y `claude-agent-sdk` en sus clasificadores | python.org (API de versiones) y PyPI [E1] |
| `langchain-ollama` | 1.2.0 (2026-11-23) | PyPI [E1] |
| `Microsoft.Extensions.AI` | 10.11.0, la de la casa (`AIL:L4760`); vigente 11.0.1 (2026-11-21) | NuGet [E1]; regla del desacuerdo 3 |
| Ollama y modelo local | Ollama 0.40.21 (imagen `ollama/ollama`, 2026-12-04); la casa corrió sus ejemplos con Ollama 0.40.11 y `qwen3.5:4b`, digest `d8b0f5e9760c` (`AIX/11-Agente-Con-Aprobacion/README.md:L85`) | Docker Hub del fabricante [E1]; README [E2] |
| Node | 26.14.0 LTS (2026-11-30); `bmad-method` 7.2.1 pide ≥ 22.0.0 y su CLI `skills` 1.9.1, ≥ 22.20.0 | nodejs.org/dist/index.json y npm [E1] |
| CLI `skills` de Vercel | 1.9.1 (2026-11-27), fijada exacta por `bmad-method` 7.2.1; repositorio `vercel-labs/skills` | npm [E1] |
| Agente de código de E7: Claude Code | `@anthropic-ai/claude-code` 2.1.332, etiqueta `stable` (2026-11-24); Node ≥ 22.0.0 | npm [E1] |

### 4.5 U-N11.5 — Marcos para organizar agentes de desarrollo

- **Escenarios:** E7. **Marca PPS:** sin fuente en el Plan.
- **Objetivo:** el novel reconoce, en un repositorio, los archivos que deja cada marco, y dice qué pieza del ciclo SDD de N8 ocupa cada uno.
- **Prerrequisitos:** U-N11.3; U-N8.1, recomendada para leer BMAD y Agent OS como SDD (`DEV:L197`).

| Tema | Marco y versión | Fuente oficial y fecha | Qué dice la fuente |
| --- | --- | --- | --- |
| T-N11.5.1 BMAD Method | **Instalador:** `bmad-method` 7.2.1 (npm, 2026-12-07), repositorio `bmad-code-org/bmad-installer`. **Módulo del método:** `bmad-code-org/BMAD-METHOD/skills/method`; versión: SIN VERIFICAR (§10, BLOQUEO); el ejemplo la fija con una etiqueta, `-m method#<etiqueta>` | https://registry.npmjs.org/bmad-method y su README publicado, 2026-12-08 [E1] | 7.2.1: «Installs and updates BMad Method modules. A thin wrapper around the skills CLI.»; README: «`bmad-method` installs BMad modules into a project as agent skills»; «Needs Node 22 or newer»; el módulo se instala con `npx skills add bmad-code-org/BMAD-METHOD/skills/method` [E1]. El nombre largo, «Breakthrough Method of Agile AI-driven Development», es la descripción de la 6.12.4 (2026-10-14), cuyo repositorio es `bmad-code-org/BMAD-METHOD` [E1] |
| T-N11.5.2 Agent OS | versión: «v3» como familia; número exacto SIN VERIFICAR | https://buildermethods.com/agent-os, 2026-12-08 | «a lightweight system for defining and managing your coding standards in AI-powered development»; «Use enhanced shaping in plan mode to create specs aligned with your standards»; «Built by Brian Casel» [E2: página abierta]. Misión, tareas y estructura de archivos: SIN VERIFICAR (están en subpáginas no abiertas) |
| T-N11.5.3 Agent Skills (estándar) | la especificación no muestra número de versión: SIN VERIFICAR | https://agentskills.io/specification, 2026-12-08 | «A skill is a directory containing, at minimum, a `SKILL.md` file»; campos obligatorios `name` («Max 64 characters. Lowercase letters, numbers, and hyphens only») y `description` («Max 1024 characters»); carpetas opcionales `scripts/`, `references/`, `assets/`; «progressive disclosure» en tres niveles [E2: página abierta] |

- **Hallazgo para el contraste:** en su versión 7, BMAD **se instala como skills** con el formato de Agent Skills (README de npm) [E1]. Las dos filas de la familia no son independientes: la guía lo dice, y `Comparacion.md` tiene una columna «se apoya en».
- **Qué no es cada uno:** BMAD no es un agente de código, son roles y flujos que un agente de código carga; Agent OS no es la constitución de N8, que es sólo una de sus piezas, ni `CLAUDE.md`, que se carga en cada sesión pero no descubre estándares ni da forma a una spec; Agent Skills no es una función ejecutable.
- **Preguntas guía:** P13 a P15; ¿cuándo no aplica? (`ISDD` y N8 §7.2: el proceso completo es desproporcionado en cambios chicos).
- **Metodología:** con C, el novel compara el ciclo de N8 con lo que deja cada marco; con B, la comparación es con los roles de Scrum de N7 (en BMAD).
- **Ejemplos:** EJ-N11.8 (existente); EJ-N11.13 a EJ-N11.15 (A CONSTRUIR).
- **Evaluación:** para un marco, la lista de los archivos que dejó en el repositorio y la pieza del ciclo de N8 que ocupa cada uno, al día con el repositorio (punto 6).

### 4.6 U-N11.6 — El ejemplo común y el contraste

- **Escenarios:** E1, E2 y E7. **Marca PPS:** sin fuente en el Plan.
- **Objetivo:** el novel completa una fila de `Comparacion.md` para un marco que no estudió, a partir de su ejemplo.
- **Prerrequisitos:** U-N11.4 y U-N11.5.
- **Temas:**
  - **T-N11.6.1 El enunciado común** (`DEV:L210-L214`, adaptado). Datos inventados del caso de estudio, ILUSTRATIVOS; dos tareas: consultar «¿Qué defectos abiertos tiene el tramo T-12?» y registrar «Anotá un bache en el km 3,2 del mismo tramo»; la verificación son las dos respuestas esperadas y el registro guardado. «T-12» y el km son ILUSTRATIVOS. Ningún dato de SigmaVial ni del organismo [E4: `011` §5, restricción 8].
  - **T-N11.6.2 La tabla de contraste.** Una fila por marco y una columna por concepto: agente, herramienta, orquestación, memoria, skill, archivos que deja, «se apoya en», versión y cuándo conviene (`DEV:L221`, más dos columnas de esta comisión).
  - **T-N11.6.3 Herramienta frente a skill en el mismo caso.** En la familia de construir, registrar es una función que el agente llama; en Agent Skills, instrucciones que el agente lee (`DEV:L220`) [E2]. Es la prueba de identificación de U-N11.1 y U-N11.3 sobre un caso.
- **Preguntas guía:** P16; ¿qué columna queda vacía en cada marco y por qué?
- **Metodología:** con B y con C igual: el novel lee el `SALIDA.md` de cada ejemplo contra `00-Comun/` y llena la tabla columna por columna; en la familia de organizar, con C, ubica además la pieza del ciclo de N8.
- **Ejemplos:** EJ-N11.9 y EJ-N11.16.
- **Evaluación:** la fila completada y una frase de cuándo conviene, contrastada con la tabla y presentada ante un compañero (punto 1).

## 5. Tabla consolidada de ejemplos

Estados como en `ART` §0: E existente, E\* sin salida registrada (cuenta como A CONSTRUIR hasta pasar G2), AC A CONSTRUIR. Carpetas A CONSTRUIR según el árbol de `DEV:L370-L378`. Rutas existentes verificadas con `ls` el 2026-12-08 [E1].

| Id | Tema | Tipo | Estado | Ruta o descripción | Escenario | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N11.1 | T-N11.2.2 | puntual | E (ejemplo en texto) | `CG-GEN:L461-L476`: agente definido `verificador-evidencia` | E7 | Molde del revisor de N8 |
| EJ-N11.2 | T-N11.3.1 | puntual | E (ejemplo en texto) | `CG-MET:L99-L114`: skill `guia-de-estudio` | E7 | Molde de `Plantilla-Skill.md` |
| EJ-N11.8 | T-N11.5.3 | puntual | E | `KB-SKILL`, «un skill con el formato de Agent Skills» (`IA/IA.Knowledge.Base/README.md:L178`) [E2] | E7 | Una skill real de la casa |
| EJ-N11.9 | U-N11.6 | puntual | AC | `Ejemplos/04-Agentes/00-Comun/`: datos ILUSTRATIVOS, enunciado y verificación | E1, E2 | La base de los seis |
| EJ-N11.10 | T-N11.4.1 | puntual | AC | `Ejemplos/04-Agentes/01-LangChain/`, Python, `requirements.txt` fijado, `SALIDA.md` | E1, E2 | Asistente con LangChain |
| EJ-N11.11 | T-N11.4.2 | puntual | AC | `Ejemplos/04-Agentes/02-Agents-SDK/`, Python; variante opcional con el Claude Agent SDK | E1, E2 | Asistente con el Agents SDK |
| EJ-N11.12 | T-N11.4.3 | puntual | AC | `Ejemplos/04-Agentes/03-Agent-Framework/`, C#: el asistente con MAF y, al lado, el mismo asistente con SK, con las dos tareas y las mismas herramientas (`consultar_defectos` y la de registrar), para que SK tenga su ejemplo simple (`DEV:L661`) | E1, E2 | Asistente con MAF y con SK; semilla de la guía 6 |
| EJ-N11.13 | T-N11.5.1 | puntual | AC | `Ejemplos/04-Agentes/04-BMAD/`: lo que dejan los roles y la conversación capturada | E7 | Construir el asistente con BMAD |
| EJ-N11.14 | T-N11.5.2 | puntual | AC | `Ejemplos/04-Agentes/05-Agent-OS/`: los estándares descubiertos e inyectados y la spec armada con *shaping*, que son pasos del flujo de la página oficial («Discover standards», «Inject standards», «Product planning», «Shape Spec») [E2]; las tareas: SIN VERIFICAR | E7 | Ídem con Agent OS |
| EJ-N11.15 | T-N11.5.3 | puntual | AC | `Ejemplos/04-Agentes/06-Agent-Skills/`: una carpeta por skill (consultar y registrar) | E7 | Ídem con Agent Skills |
| EJ-N11.16 | T-N11.6.2 | puntual (documento) | AC | `Ejemplos/04-Agentes/Comparacion.md` | — | El repaso de la guía |

**Ejemplos de N12 que N11 usa, sin id propio.** Las cinco carpetas son de `AIX/` y N12 las numera por su carpeta (`EJ-N12.k`, N12 §5); un id por ruta, para que el catálogo de `Ejemplos/README.md` (`DEV:L421`) no las cuente dos veces. Estado E: cada README registra su corrida o su salida [E1: `grep 'Corrida vigente'` en 08, 11, 12 y 13; «Salida sin modelo, 2026-10-27» en `AIX/14-Anotaciones-SK-vs-MEAI/README.md:L136`]. Los ids EJ-N11.3 a EJ-N11.7 quedan sin uso y no se renumera el resto.

| Id (N12) | Tema de N11 | Ruta | Escenario | Aporte al caso |
| --- | --- | --- | --- | --- |
| EJ-N12.8 | T-N11.1.2 | `AIX/08-Primera-Herramienta-Solo-Lectura/` | E1 | Herramienta de sólo lectura, como `consultar_defectos` |
| EJ-N12.11 | T-N11.2.1, T-N11.3.2 | `AIX/11-Agente-Con-Aprobacion/` | E2 | Agente con sesión y aprobación antes de escribir |
| EJ-N12.12 | T-N11.2.3 | `AIX/12-Uno-O-Varios-Agentes/` | E7 | ¿Uno o varios agentes? |
| EJ-N12.13 | T-N11.3.3 | `AIX/13-Servidor-Y-Cliente-MCP/` | E1 | El servidor MCP: herramientas en otro proceso |
| EJ-N12.14 | T-N11.4.3 | `AIX/14-Anotaciones-SK-vs-MEAI/` | E1 | La misma herramienta en SK y en M.E.AI |

Cuenta: 3 existentes propios, 5 existentes de N12 y 8 A CONSTRUIR (los seis de `DEV:L226`, la carpeta común y la tabla, que se cuenta aparte por tener id propio).

## 6. Dependencias

- **Toma de:** N1 (U-N1.5, el caso de uso que envuelve una herramienta en MAF); N8 (el ciclo, para leer BMAD y Agent OS); N10 (forma); `NI` (el tramo del caso, sólo como nombre, con datos inventados).
- **Entrega a:** N8 (agente, subagente, skill, memoria y el mecanismo de `CLAUDE.md`); N12 (modelo, contexto, herramienta, agente, memoria, y la familia de construir); ENM-B (la unidad puente usa los conceptos por su id); ENM-C (la carpeta de la guía 4 y sus plantillas).
- **Diferencia con `ART` §4.2:** flechas nuevas N11 → N8, N11 → N12 y N1 → N11 (sólo T-N11.4.3). Sin ciclo: U-N8.1 antes de U-N11.5 es recomendación de lectura, no prerrequisito duro.
## 7. Contradicciones asignadas

| K | Contradicción | Resolución | Ancla |
| --- | --- | --- | --- |
| K19 (heredada de N8 §7.2) | N8 dejó fuera multiagente y orquestación porque el Plan no los pide | **Resuelta por quien pidió:** entran en la guía 4, completos; en la PPS, «sin fuente en el Plan». N8 §1.4 queda corregido en esa fila (lo aplica ENM-B) | `DEV:L646` [E2]; `DEV:L81-L87` [E4] |
| K-N11.1 | «Herramienta» con dos sentidos en la casa | Desacuerdo 1 de §2 | `CG-GEN:L89`; `AIL:L807` [E2] |
| K-N11.2 | Versiones de MAF y SK de la casa frente a las vigentes | Desacuerdo 3 de §2: se fija la de la casa y la vigente entra con una corrida; elevada a la integración para que la guía 6 aplique la misma regla | `AIL:L4771-L4777` [E2]; NuGet [E1] |
| K-N11.3 | Fabricante del «Agents SDK» | `DEV:L186` lo deja en duda; se adopta la propuesta de `DEV:L200` adaptada (§9, propuesta 3) | `DEV:L654` [E2] |
| K-N11.4 | Modelo local en los ejemplos de Python | LangChain: con `langchain-ollama` 1.2.0, que se confirma en el piloto. Agents SDK: SIN VERIFICAR; la alternativa es la clave `OPENAI_API_KEY` | §4.4; PyPI [E1]; *quickstart* [E2] |
| K-N11.5 | Ejemplos de `AIX/` con un id en N11 y otro en N12 | Un solo id, el de N12, porque N12 numera por carpeta; N11 remite (§5). Elevada a la integración: que la remisión de EJ-N12.14 a N11 apunte a T-N11.4.3 | N12 §5 [E1: `grep`] |

## 8. Insumos para la segunda instancia

1. La lámina de la guía 4, con los siete conceptos y dónde los pone cada marco (`DEV:L338`), en el trazado; y `00-Comun` (EJ-N11.9) antes que los seis ejemplos.
2. Las tres plantillas (`CLAUDE.md`, agente y skill) y EJ-N11.12, con las versiones de la casa (§2, desacuerdo 3), compartidas con la guía 6 si el trazado adopta el `Directory.Packages.props` único.
3. EJ-N11.10, EJ-N11.11, EJ-N11.13 a EJ-N11.16.
- **Siempre:** volver a verificar cada versión al escribir su sección; MAF publicó una versión estable por semana (`AIL` §10.8) [E2].

## 9. Propuestas [MC] evaluadas

| # | Propuesta | Decisión | Motivo | Ancla |
| --- | --- | --- | --- | --- |
| 1 | Dueño único de modelo, contexto, herramienta, agente y memoria, en la guía 4 | **Adoptada**, con la constitución repartida entre mecanismo (N11) y contenido (N8) | Evita dos guías dueñas del mismo tema, que el folio 011 marca P1 | `DEV:L164`; `011` §4 [E4] |
| 2 | Dos familias, tres unidades y el mismo orden de preguntas por sección | **Adaptada:** las dos familias y el orden, adoptados; las unidades son seis, porque antes de los marcos van los conceptos que quien pidió puso primero; se suma «qué no es» al orden | Quien pidió pidió conceptos elementales y después los marcos «como unidades»; N10 exige el «qué no es» | `DEV:L194-L199`, `DEV:L646`, `DEV:L651`; N10 §4 |
| 3 | «Agents SDK» = OpenAI Agents SDK, con el Claude Agent SDK al lado | **Adaptada:** la sección y su ejemplo son del OpenAI Agents SDK; el Claude Agent SDK va al lado como puente entre familias (biblioteca que da el motor de un agente de código) y su variante es opcional. Si quien pidió quería otro, lo dice en la revisión; no frena | El dictado anota que el fabricante no es seguro | `DEV:L654`, `DEV:L200`; PyPI [E1] |
| 4 | «Semantic Kernel y su sucesor, Microsoft Agent Framework»; ejemplo con MAF y la forma de SK al lado | **Adoptada**, con las versiones vueltas a verificar | La casa ya tomó esa posición y así la guía 4 no contradice a la 6 | `DEV:L201`; `AIL:L2115`, `L2333` [E2] |
| 5 | LangChain y el Agents SDK en Python, como archivos de la solución | **Adoptada**; se declara Python como prerrequisito externo | No hay versión .NET oficial de LangGraph | `DEV:L202`; `AIL:L2192` [E2] |
| 6 | Asistente de inspección como ejemplo común, con `Comparacion.md`, `SALIDA.md`, modelo local y versión fija | **Adaptada:** todo adoptado, salvo que el modelo local queda SIN VERIFICAR para los ejemplos de Python y que la tabla suma las columnas «se apoya en» y «versión» | BMAD 7 se instala como skills; la versión cambia rápido | `DEV:L210-L226`; npm [E1] |
| 7 | Lo que ya hay en la casa | **Verificada, con una suma.** Confirmado: `CG-MET` §3 y §6 (L88-L133, L230-L247); `AIL` §10.1 (L2118-L2130), ejemplo 14 y §10.4. SIN VERIFICAR: «en su mesa están los insumos del PO sobre agentes con LangGraph». BMAD y Agent OS: nada en la casa [E1: `grep -ril -e bmad -e agent-os -e 'agent os'` sobre Lab-Documentos e IA.Knowledge.Base, sin archivos]. **Suma:** `KB-SKILL`, skill con formato Agent Skills (EJ-N11.8) | Verificación propia | `DEV:L204-L208` |
| 8 | El árbol del repo de guías, con un solo `Directory.Packages.props` para las versiones fijas | **Adoptada como supuesto, no como hecho:** el desacuerdo 3 se resuelve igual con el archivo único o sin él, con la regla de fijar la versión de la casa | La propuesta es «tentativa» y la ajusta el trazado; la regla no puede depender de ella | `DEV:L294`, `DEV:L301` |
| 9 | Las plantillas de `CLAUDE.md`, agente y skill, en la guía 4 | **Adoptada** | La guía 4 es dueña de esos tres conceptos (§1.1), y un solo dueño evita la doble plantilla | `DEV:L339`, `DEV:L416`; `DEV:L279` [E2] |

## 10. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `DEV` (líneas citadas); `011` §3 a §6 | Decisiones, propuestas [MC], Q8, Q9 y restricciones |
| `CG-GEN` §1.1, §3, §4, §7.1; `CG-MET` §1, §3, §6 | Modelo, mecanismos, memoria, agentes, skill |
| `AIL` §4.2, §10, Anexo F; `AIX/08` a `14` | Escalera de agencia, marcos de .NET, versiones de la casa, ejemplos |
| `SDD-PROMPT:L46-L62`; `ISDD:L305-L391`; N8 §1.4, §3.2, §7.2 | Orquestación, componentes del agente, frontera con SDD y K19 |
| `KB-SKILL` (README L178); `LE-README:L49` | Skill existente; Ollama en la casa |
| PyPI (`https://pypi.org/pypi/<paquete>/json`), NuGet (`https://api.nuget.org/v3-flatcontainer/<paquete>/index.json`), npm (`https://registry.npmjs.org/<paquete>`: `bmad-method`, `skills`, `@anthropic-ai/claude-code`), 2026-12-08 | Versiones y fechas de §4.4 y §4.5 [E1] |
| `https://nodejs.org/dist/index.json`; `https://www.python.org/api/v2/downloads/release/`; `https://hub.docker.com/v2/repositories/ollama/ollama/tags`, 2026-12-08 | Node, Python y Ollama de §4.4 [E1] |
| openai.github.io/openai-agents-python (portada, *quickstart* y página de LiteLLM); buildermethods.com/agent-os; agentskills.io/specification, 2026-12-08 | Citas de §4.4, §4.5 y EJ-N11.14 [E2] |

**BLOQUEO:** versión publicada de BMAD-METHOD (el módulo del método), Agent OS y Agent Skills en GitHub — `{"message":"API rate limit exceeded for …"}`, otra vez en la aplicación del 2026-12-08 — prueba de una variable: la misma consulta a npm dio 7.2.1 para el instalador de BMAD, que no es la versión del módulo; los tres quedan SIN VERIFICAR.

## 11. Lo que revisé y está bien

1. **Los IDs son nuevos:** `grep -c 'N11'` sobre `ART` da 0 [E1].
2. **La guía 6 no se contradice:** la posición de la casa sobre Semantic Kernel y MAF (`AIL:L2331-L2333`) es la misma que adopta T-N11.4.3.
3. **Los dictados de la 01:02 están todos:** los seis marcos tienen sección (U-N11.4 y U-N11.5) y ejemplo común (§5), como pide `DEV:L651-L661`.

## 12. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | comisión constructora N11 | Comisión: el núcleo nuevo de la guía 4 |
| 1.1 | 2026-12-08 | aplicador N11 | Aplicados: H-N11.1, la fila de BMAD separa instalador y módulo (§4.5); H-N11.3, MCP con dueño (§1.1, T-N11.3.3); H-N11.4, escenarios, marca PPS, evaluación con el punto de la definición de terminado y metodología en cada unidad (§4); H-N11.5, P1, P10, P11 y P14 reformuladas (§3.2, §4.4, §4.5); H-N11.6, propuestas 8 y 9 (§9); H-N11.7, regla de versiones de MAF y SK, alcance de SK, EJ-N11.14 y clave de K-N11.4 (§2, §4.4, §5, §7); H-N11.8, tabla de herramientas con versión fija (§4.4); H-N11.9, U-N11.1 apunta a EJ-N11.12 (§4.1); H-N11.10, T-N11.1.3 fundido en T-N11.1.1, EJ de MCP sin «lectura opcional» y actores de `ART` §2.3 (§1.3, §4.1, §5). En parte: H-N11.2, un solo id por ruta (el de N12), estado E y sigla `AIX/`; la corrección de N12 se eleva a la integración (§5, K-N11.5) |

Sigue: integración de la versión 2.0 (WF4b) · presidencia
