| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-08 |
| Pieza | G4 · Guía 4 · Agentes, orquestación, skills y memoria (N11, `ART` §5.4) |
| Fase | 1138, etapa 0; carta `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.1 |
| Voces | V-AGT (voz técnica), V-EDM, V-ACA, UX (lámina), V-NOV |
| Secciones de `ART` 2.1 leídas | §0; §2.1 a §2.3; §3.1; §3.3; §4.1, §4.1.1, §4.2, §4.3.1 a §4.3.3 (ruta C); §5.4.1 entera; §6 (cabecera, «Un solo id por ejemplo», filas N11 y N12, A CONSTRUIR); §7 (IC, ID-2C, «La IA en el caso»); §8 (CON-7, ajuste 7); §10 (L-1, PN-1, PN-4, P-NODE.1, PP-1 a PP-4) |
| Otras lecturas | `PLAN` §3.4, §4 a §6; `MR` y `PL` 0.2 enteros; `N11` 1.1 entero; `ENM-B` §2, §3.5; `ENM-C` (guía 4); `ENM-F` F-1, F-2, T-N12.3.5; `REV` AJ-4, AJ-10; `LC-00.def.json` (G4) |
| Web (R1) | 0 búsquedas, 2 páginas abiertas el 2026-12-08: https://agentskills.io/specification y https://code.claude.com/docs/en/sub-agents (campos de las plantillas, §5) |

Siglas: las de `ART` §0 y la carta 012 (`BR/`, `MR`, `PL`). `RG/` es el repo de guías. `DEV`, `ISDD`, `N11` y `ART` por línea son **notas de trazado**: no van como cita en la guía, que ancla en Lab-Documentos (`LD/`, público, @ `19fa5b9`) o en una URL oficial con fecha (`PLAN` §5.7).

## Índice

1. [La ficha de la guía](#1-la-ficha-de-la-guía)
2. [El índice de la guía](#2-el-índice-de-la-guía)
3. [La tabla de capítulos](#3-la-tabla-de-capítulos)
4. [Las remisiones](#4-las-remisiones)
5. [Las plantillas y los anexos](#5-las-plantillas-y-los-anexos)
6. [El concepto de la lámina](#6-el-concepto-de-la-lámina)
7. [El documento](#7-el-documento)
8. [El orden de escritura](#8-el-orden-de-escritura)
9. [Lo pendiente](#9-lo-pendiente)
10. [El ajuste de `MR` y de `PL`](#10-el-ajuste-de-mr-y-de-pl)
11. [Control de cambios](#control-de-cambios)

## 1. La ficha de la guía

**Para quién es.** El practicante de la Tecnicatura (perfiles A, B y C, `ART` §2.3) que ya usa un asistente de chat y quiere entender qué pasa adentro antes de construir con agentes: el que va a la guía 5 (SDD con un agente de código) o a la 6 (IA dentro de la aplicación). También el grupo que integra IA (RL-3). Usuarios de sus ejemplos: consulta (nivel 1) para consultar y carga (nivel 2) para registrar (`N11` §1.3).

**Qué deja.** Al terminarla, el lector:
- marca en una corrida qué entró al contexto, qué herramienta pidió el modelo y qué ejecutó el código (U-N11.1);
- decide el escalón (llamada con herramientas, workflow o agente) y si hace falta un segundo agente, con su motivo (U-N11.2);
- escribe un `SKILL.md` válido y un archivo de memoria del proyecto, y elige el mecanismo para fijar un comportamiento (U-N11.3);
- ubica agente, herramientas y memoria en los tres marcos de construir (U-N11.4) y los archivos que deja cada marco de organizar (U-N11.5);
- completa una fila de `Comparacion.md` para un marco que no estudió (U-N11.6).

Los artefactos son los de la cadena P1 a P16 (`N11` §3.2; lámina, §6).

**Qué hay que saber antes.**
- **Por guía:** la guía 1 en lo que pide U-N1.0 (C#) para todo, y U-N1.5 (el caso de uso) sólo para T-N11.4.3. **Para ejecutar, no para leer:** U-N6.2 (contenedores, complemento de Entorno) y T-N12.3.5 (montar el servidor Ollama local); `ART` no los pone como prerrequisito (sin flecha N6 → N11 en §4.2), y quien no ejecuta lee la `SALIDA.md` («Ejecutar o leer», fila U-N11.4). **Python básico** para T-N11.4.1 y T-N11.4.2: prerrequisito externo, sin unidad en el temario (`ART` §5.4.1, fila U-N11.4). Para leer U-N11.5, U-N8.1 recomendada, no exigida.
- **Por unidad:** U-N11.1 ← U-N1.0; U-N11.2 ← U-N11.1; U-N11.3 ← U-N11.2; U-N11.4 ← U-N11.1 a U-N11.3 (+ U-N1.5 para T-N11.4.3, + Python); U-N11.5 ← U-N11.3 (U-N8.1 recomendada); U-N11.6 ← U-N11.4 y U-N11.5 (`ART` §5.4.1).

**Rutas de lectura que la usan** (`ART` §4.3.2): RL-1 (después de 1, 2 y 3, si va a SDD), RL-2 (1, 2, **4**, 5), RL-3 (1, 2, **4**, 6), RL-4 (si la PPS toma la línea C: U-N11.1 a U-N11.3 antes de U-N8.0, horas SIN VERIFICAR, `ART` §4.3.3) y RL-5 (CON-7, «¿Cómo construyo los agentes?», `ART` §8). RL-6 no la usa.

**Escenarios que toca.** E1 y E2 **sin la aplicación**: las dos tareas del ejemplo común en un asistente de consola con datos inventados; E7: la familia de organizar construye el mismo asistente con un agente de código (`ART` §5.4.1; `N11` §1.3). E3 a E6 no aplican. Contextos: C1 (la familia de organizar es C; con B, el mismo análisis concluye que no hace falta agente). C2 no aplica (la web y MAUI son de N12 y N13). CTX-EXISTENTE no aplica: la guía 4 no toca la aplicación.

**Marca PPS:** «sin fuente en el Plan» en las seis unidades y los 17 temas (`ART` §3.1; `PLAN` §4.4). La guía va completa.

## 2. El índice de la guía

Así lo ve el lector. Seis capítulos y dieciocho secciones, en el orden de `ART` §5.4.1, que respeta sus prerrequisitos (cada capítulo pide sólo los anteriores).

**Apertura** (no es capítulo): qué es, para quién, la lámina explicada, el ejemplo común en dos líneas (ILUSTRATIVO) y **herramienta** (la función que el modelo pide y el código ejecuta) frente a **agente de código** (el programa que ejecuta al modelo) (`N11` §2).

1. **U-N11.1 Modelo, contexto y herramienta** — ¿Qué ve el modelo cuando responde, y cómo hace algo más que escribir texto?
   - T-N11.1.1 Modelo y contexto
   - T-N11.1.2 Herramienta
2. **U-N11.2 Agente, subagente y orquestación** — ¿Quién decide el próximo paso, y cuándo conviene que lo haga otro agente?
   - T-N11.2.1 Agente
   - T-N11.2.2 Agente definido y subagente
   - T-N11.2.3 Orquestación
3. **U-N11.3 Skills y memoria** — ¿Cómo se fija una vez lo que el agente tiene que saber hacer y recordar?
   - T-N11.3.1 Skill
   - T-N11.3.2 Memoria
   - T-N11.3.3 Elegir el mecanismo
   - T-N11.3.4 El prompt estructurado
4. **U-N11.4 Frameworks para construir agentes con código** — Si el agente va a vivir dentro de mi aplicación, ¿con qué lo armo? (marcos de construir: LangChain; el Agents SDK, de OpenAI; Semantic Kernel y Microsoft Agent Framework, MAF, de Microsoft)
   - T-N11.4.1 LangChain (con LangGraph)
   - T-N11.4.2 Agents SDK
   - T-N11.4.3 Semantic Kernel y su sucesor, MAF
5. **U-N11.5 Marcos para organizar agentes de desarrollo** — Si el agente va a trabajar sobre mi proyecto, ¿cómo lo organizo? (marcos de organizar: BMAD Method; Agent OS, de Builder Methods; Agent Skills, una especificación abierta, agentskills.io)
   - T-N11.5.1 BMAD Method
   - T-N11.5.2 Agent OS
   - T-N11.5.3 Agent Skills (estándar)
6. **U-N11.6 El ejemplo común y el contraste** — Con el mismo enunciado, ¿dónde pone cada marco cada pieza?
   - T-N11.6.1 El enunciado común
   - T-N11.6.2 La tabla de contraste
   - T-N11.6.3 Herramienta frente a skill en el mismo caso

```mermaid
flowchart LR
  U1[U-N11.1] --> U2[U-N11.2] --> U3[U-N11.3]
  U3 --> U4[U-N11.4 construir]
  U3 --> U5[U-N11.5 organizar]
  U4 & U5 --> U6[U-N11.6 contraste]
  N15[U-N1.5 guía 1] -.T-N11.4.3.-> U4
  N81[U-N8.1 guía 5] -.recomendada.-> U5
```

U-N11.4 y U-N11.5 no dependen entre sí (`ART` §5.4.1). **V-NOV marcó:** «orquestación» suena a servidores (T-N11.2.3 abre con el caso propio antes de los nombres en inglés, `N11` §2); «Agents SDK» y «Agent Skills» se confunden, y «Frameworks» frente a «Marcos» parece otra cosa: los títulos son de `ART` y no cambian; la línea de cada capítulo nombra los fabricantes, expande MAF y dice que las dos familias son marcos.

## 3. La tabla de capítulos

Estados de `ART` §0. Carpeta de ejemplos: `RG/Ejemplos/04-Agentes/` (`ART` §6). Las cinco carpetas de `AIX/` usan el id de N12 y su tema dueño es de esta guía (`ART` §6, «Un solo id por ejemplo»); se citan por ruta y revisión, sin copiar. **Presenta** = la sección donde el ejemplo se describe con sus seis campos (`PL` §5.2, parte 4); en las demás se nombra por id. Largo: unos 6.000 caracteres por sección (4.000 a 8.000), **SIN MEDIR hasta el piloto**, más unos 1.500 por apertura de capítulo.

| Capítulo | Secciones | Marca PPS | Escenarios | Ejemplos (id · estado · carpeta · dónde se presenta) | Fuentes para quien escribe (ruta y sección) | Largo estimado |
| --- | --- | --- | --- | --- | --- | --- |
| **U-N11.1** Modelo, contexto y herramienta | T-N11.1.1, T-N11.1.2 | sin fuente en el Plan | E1, E2 | **EJ-N12.8** · E · `AIX/08-Primera-Herramienta-Solo-Lectura/` · presenta T-N11.1.2. **EJ-N11.12** · AC · sólo su `SALIDA.md`, leída en T-N11.1.1 como corrida marcada, sin código ni nombre de marco y con «se arma en T-N11.4.3»; se presenta en T-N11.4.3 | `ART` §5.4.1 (fila U-N11.1, T-N11.1.1 y T-N11.1.2); `N11` §3.2 (P1, P2), §4.1, §2 (desacuerdo 1); `CG-GEN:L81-L91`, `L88`, `L343` (§4.7); `AIL:L804-L809` (escalera de agencia), `L807`; `AIX/08-…/README.md` | 2 × 6.000 + 1.500 ≈ 13.500 |
| **U-N11.2** Agente, subagente y orquestación | T-N11.2.1, T-N11.2.2, T-N11.2.3 | sin fuente en el Plan | E2, E7 | **EJ-N11.1** · E (texto) · `CG-GEN:L461-L476`, agente definido `verificador-evidencia` · presenta T-N11.2.2. **EJ-N12.11** · E · `AIX/11-Agente-Con-Aprobacion/` · presenta T-N11.2.1 (también lo usa T-N11.3.2). **EJ-N12.12** · E · `AIX/12-Uno-O-Varios-Agentes/` · presenta T-N11.2.3 | `ART` §5.4.1 (fila U-N11.2, T-N11.2.x); `N11` §3.2 (P3 a P5), §4.2; `AIL:L808-L809`, `L2125` («Si alcanza una función, no se usa un agente»), `L4887`; `CG-GEN:L446-L451`; `SDD-PROMPT:L60-L62`; https://code.claude.com/docs/en/sub-agents (2026-12-08: `.claude/agents/`, campos); `ISDD:L307-L331`, `L361-L368` (nota de trazado) | 3 × 6.000 + 1.500 ≈ 19.500 |
| **U-N11.3** Skills y memoria | T-N11.3.1, T-N11.3.2, T-N11.3.3, T-N11.3.4 | sin fuente en el Plan | E7 | **EJ-N11.2** · E (texto) · `CG-MET:L99-L114`, skill `guia-de-estudio` · presenta T-N11.3.1. **EJ-N11.8** · AC · `04-Agentes/07-Skill-Del-Caso/` (propuesta, §9) · presenta T-N11.3.1. **EJ-N12.13** · E · `AIX/13-Servidor-Y-Cliente-MCP/` · presenta T-N11.3.3. **EJ-N11.15** · AC · se presenta en T-N11.5.3; T-N11.3.1 lo nombra en una línea como «la misma idea aplicada al ejemplo común». **EJ-N11.17** · AC · `04-Agentes/09-Prompt-Estructurado/` · presenta T-N11.3.4 | `ART` §5.4.1 (fila U-N11.3, T-N11.3.x, «Metodología», «Guías»); `N11` §3.2 (P6 a P8), §4.3; `CG-MET:L39`, `L92-L94`, `L126`, `L242`; `CG-GEN:L207-L235`, `L216`, `L233`, `L243-L245`; `MEM` y `CC-EXT` (`ART` §0); `ENM-B` §2, desacuerdo 1 (`CLAUDE.md` lo escribe la persona; la memoria automática, el agente); https://agentskills.io/specification; T-N11.3.4: `ART` §5.4.1 (fila T-N11.3.4), https://code.claude.com/docs/en/skills, https://learn.chatgpt.com/docs/custom-prompts y https://code.visualstudio.com/docs/copilot/customization/prompt-files | 3 × 6.000 + 1.500 ≈ 19.500; T-N11.3.4, 26.300 (medido, 1398) |
| **U-N11.4** Frameworks para construir agentes con código | T-N11.4.1, T-N11.4.2, T-N11.4.3 | sin fuente en el Plan | E1, E2 | **EJ-N11.10** · AC · `04-Agentes/01-LangChain/` (Python) · presenta T-N11.4.1. **EJ-N11.11** · AC · `04-Agentes/02-Agents-SDK/` (Python; sin variante del Claude Agent SDK mientras PN-1 siga abierta) · presenta T-N11.4.2. **EJ-N11.12** · AC · `04-Agentes/03-Agent-Framework/` (C#, MAF con SK al lado) · presenta T-N11.4.3. **EJ-N12.14** · E · `AIX/14-Anotaciones-SK-vs-MEAI/` (sólo para quien migra) · presenta T-N11.4.3. **EJ-N11.9** · AC · `04-Agentes/00-Comun/` (datos ILUSTRATIVOS, enunciado y verificación) · presenta la apertura del capítulo, base de los tres (y de U-N11.5, que lo nombra por id) | `ART` §5.4.1 (fila U-N11.4, T-N11.4.x, «Versiones», «Modelo local»); `N11` §3.2 (P9 a P12), §4.4 (tabla de marcos y de herramientas); `AIL:L2115`, `L2125-L2126`, `L2188-L2207`, `L2333`, Anexo F (`L4760`, `L4764`, `L4771-L4777`); PyPI de `langchain`, `langgraph`, `langchain-ollama`, `openai-agents`, `claude-agent-sdk`; https://openai.github.io/openai-agents-python/ (portada y *quickstart*); NuGet de `Microsoft.Agents.AI`, `Microsoft.SemanticKernel`, `Microsoft.Extensions.AI` | 3 × 6.000 + 2.000 (apertura con las dos familias) ≈ 20.000 |
| **U-N11.5** Marcos para organizar agentes de desarrollo | T-N11.5.1, T-N11.5.2, T-N11.5.3 | sin fuente en el Plan | E7 | **EJ-N11.13** · AC · `04-Agentes/04-BMAD/` · presenta T-N11.5.1. **EJ-N11.14** · AC · `04-Agentes/05-Agent-OS/` · presenta T-N11.5.2. **EJ-N11.15** · AC · `04-Agentes/06-Agent-Skills/` (una carpeta por skill: consultar y registrar) · presenta T-N11.5.3. **EJ-N11.8** · usado en T-N11.5.3, contrastado con la especificación | `ART` §5.4.1 (fila U-N11.5, T-N11.5.x); `N11` §3.2 (P13 a P15), §4.5; https://registry.npmjs.org/bmad-method (7.2.1) y su README; https://github.com/bmad-code-org/BMAD-METHOD (etiqueta `v7.2.1`); https://buildermethods.com/agent-os y https://github.com/buildermethods/agent-os (`v3.0.0`); https://agentskills.io/specification; U-N8.1 (guía 5) para el ciclo, por remisión | 3 × 6.000 + 1.500 ≈ 19.500 |
| **U-N11.6** El ejemplo común y el contraste | T-N11.6.1, T-N11.6.2, T-N11.6.3 | sin fuente en el Plan | E1, E2, E7 | **EJ-N11.9** · usado por id en T-N11.6.1 (presentado en la apertura de U-N11.4). **EJ-N11.16** · AC · `04-Agentes/Comparacion.md` · presenta T-N11.6.2. T-N11.6.3 usa EJ-N11.10 a EJ-N11.12 frente a EJ-N11.15 | `ART` §5.4.1 (fila U-N11.6, T-N11.6.x, «Guías»: cierre); `N11` §3.2 (P16), §4.6; `DEV:L210-L221` (nota de trazado: el enunciado y las columnas) | 3 × 6.000 + 1.500 ≈ 19.500 |

**Cobertura** [E1: `grep -o` sobre `ART` 2.1 y este trazado, con `comm`, 2026-12-08]: 6 unidades y 17 temas, una vez cada uno. Ejemplos: EJ-N11.1, 11.2 y 11.8 a 11.16 (2 E, 9 AC); EJ-N11.3 a EJ-N11.7, retirados (`ART` §6); de N12, con tema dueño aquí, EJ-N12.8 y EJ-N12.11 a 12.14 (5 E). **Manda `ART` sobre `N11` 1.1:** EJ-N11.8 es AC, «un skill propio del caso», no la skill privada de `N11` §5.

**Por sección, lo que fija el trazado para quien escribe:**
- **Parte 2 (definición):** la pregunta identificadora es la de `ART` §5.4.1, columna «Pregunta identificadora»; T-N11.6.1 y T-N11.6.3 no tienen pregunta propia (`ART`): su parte 2 lo dice y usa P10 a P16, y P2 con P6.
- **Parte 3:** E3 a E6, «No aplica: la guía 4 trabaja sin la aplicación» (`N11` §1.3). En C1, el B frente a C de la «Metodología» de `ART` §5.4.1.
- **Parte 5 (preguntas guía):** las «Guías» de `ART` §5.4.1 se reparten así: «¿qué pasa si la herramienta devuelve más datos de los necesarios?», T-N11.1.2; «Si alcanza una función, no se usa un agente», T-N11.2.1; «¿cuándo no conviene una skill?», T-N11.3.3; el cierre «¿qué columna de `Comparacion.md` queda vacía…?», T-N11.6.2.
- **Secciones de marcos** (U-N11.4 y U-N11.5): el orden fijo de seis preguntas de `ART` §5.4.1, repartido en las partes 2, 4 y 5 como propone §10 (ajuste 2 de `PL`).
- **Modelo:** servidor Ollama local o clave de API; nunca una suscripción como motor; lo que pide suscripción se estudia por su `SALIDA.md` (`ART` §5.4.1, «Metodología»).

## 4. Las remisiones

**Lo que la guía 4 toma de otras** (una o dos líneas y remisión al ancla del tema):

| Toma | De | Resumen que lleva | Dónde |
| --- | --- | --- | --- |
| C# básico | Guía 1, U-N1.0 | Leer una clase y un método en C# | Ficha; U-N11.1 |
| El caso de uso que envuelve una herramienta | Guía 1, U-N1.5 | La operación de la aplicación que la herramienta llama | T-N11.4.3 |
| Contenedores (para ejecutar) | Entorno, U-N6.2 | Levantar una imagen con etiqueta fija | Apertura de U-N11.4 |
| Montar el servidor Ollama local (para ejecutar) | Guía 6, T-N12.3.5 | Cada pasante monta el suyo; la dirección sale de la configuración. Sin montarlo, se lee la `SALIDA.md` | Apertura de U-N11.4 |
| Tres proveedores por configuración | Guía 6, T-N12.3.4 | Ollama local, Gemini en su nivel gratuito o Claude por API (`PLAN` §5.5) | Apertura de U-N11.4 (modelo por configuración); el cruce con EJ-N11.11, en §9 |
| La herramienta como caso de uso de la aplicación | Guía 6, T-N12.5.2 (U-N12.5) | El modelo pide; la aplicación ejecuta el caso de uso. MCP queda entero en T-N11.3.3 (`ART` L1171, L1208) | T-N11.3.3 |
| La IA dentro de la aplicación | Guía 6, N12 | «La guía 4 no toca la aplicación» | Apertura; T-N11.4.3 |
| El ciclo SDD | Guía 5, U-N8.1 (recomendada) | Constitución, investigación, especificación, aclaración, construcción | Apertura de U-N11.5 |
| La constitución como artefacto | Guía 5, T-N8.2.1 | El contenido es de SDD; el mecanismo, de T-N11.3.2 | T-N11.3.2 |
| La historia de usuario | Guía 3, U-N7.3 | La variante B de la skill redacta una historia | T-N11.3.1 (C1) |
| Los roles de Scrum | Guía 3, N7 | Comparar con los roles de BMAD | T-N11.5.1 (C1) |

**Lo que otras toman de la guía 4** (deben remitir aquí, no explicar):

| Quién | Qué toma | Ancla |
| --- | --- | --- |
| Guía 5, U-N8.0 | Prerrequisito: U-N11.2 y U-N11.3 | `ENM-B` §3.5 |
| Guía 5, T-N8.0.4, T-N8.2.1, T-N8.2.2, T-N8.4.3 | Subagente, skill y memoria: los usa y remite a T-N11.2.2, T-N11.3.1, T-N11.3.2 | `ENM-B` §3.5, tabla de §3.2 |
| Guía 6 | Modelo, contexto, herramienta, agente, orquestación y memoria (T-N11.1.1 a T-N11.3.2); MCP como concepto (T-N11.3.3); la familia de construir y MAF (T-N11.4.3); EJ-N12.8 y EJ-N12.11 a 12.14 los aplica | `ART` §4.1.1, §6 |
| `02-Mapa-Conceptual/Preguntas-De-Consulta.md` | CON-7 → U-N11.2 y U-N11.3; desde la guía 5, T-N8.0.4 remite | `ART` §8 |
| Integración ID-2C (etapa 4) | La memoria, las skills y los subagentes | `ART` §7 |

## 5. Las plantillas y los anexos

Tres plantillas, archivos de la carpeta de la guía (`PLAN` §5.3; `ART` §5.4.1). Cada una se presenta en la parte 7 de su tema, comentada campo por campo con su pregunta (`PL` §5.2). Sin anexo propio: el glosario va a `Anexos/` (`PLAN` §5.3).

| Plantilla | Campos | Fuente de los campos | Se presenta en |
| --- | --- | --- | --- |
| `Plantilla-Agente.md` | YAML: `name` y `description` (obligatorios); `tools`, `model`, `memory` (opcionales). Cuerpo: rol, instrucciones, contexto, herramientas, criterio de finalización. En `.claude/agents/` | «Only `name` and `description` are required» y `.claude/agents/` (https://code.claude.com/docs/en/sub-agents, 2026-12-08); molde `CG-GEN:L461-L476`. El cuerpo es criterio del trazado (T-N11.2.1). Es el formato de **un** agente de código: la plantilla lo dice | T-N11.2.2 |
| `Plantilla-Skill.md` | Carpeta con `SKILL.md`. Encabezado: `name` («Max 64 characters. Lowercase letters, numbers, and hyphens only»; igual al nombre de la carpeta) y `description` («Max 1024 characters. Non-empty. Describes what the skill does and when to use it»); opcionales `license`, `compatibility`, `metadata` y `allowed-tools` («Experimental»). Cuerpo: pasos, ejemplos de entrada y salida, casos borde. Carpetas opcionales `scripts/`, `references/`, `assets/` | https://agentskills.io/specification, 2026-12-08 (tabla «Frontmatter» y «Recommended sections») | T-N11.3.1; T-N11.5.3 la valida contra el estándar |
| `Plantilla-CLAUDE.md` | Qué es el proyecto; cómo se compila y se prueba; convenciones; reglas que valen siempre; qué no hacer; remisión a la constitución (guía 5) | Que se carga en cada sesión (`CG-GEN:L216`) y que la escribe la persona (`MEM`, citado en `ENM-B` §2). La lista de secciones es **criterio del trazado**: quien escribe la contrasta con `MEM` (oficial, `ART` §0). Una línea: `AGENTS.md` es la otra forma (`PLAN` §3.4), remisión a T-N8.2.1 | T-N11.3.2 |

**`Comparacion.md`** (EJ-N11.16) no es plantilla: es un ejemplo. Su fila vacía, con las columnas de T-N11.6.2 (agente, herramienta, orquestación, memoria, skill, archivos que deja, «se apoya en», versión, cuándo conviene), va comentada en la parte 7 de T-N11.6.2, porque la evaluación de U-N11.6 pide completar una fila.

## 6. El concepto de la lámina

**Pregunta que abre el recorrido:** «¿Qué piezas hacen falta para que un asistente consulte un tramo y anote un bache por mí, y dónde pone esas piezas cada marco?»

**Las preguntas en orden, con su artefacto** (de `N11` §3.2):

| # | Pregunta (texto en la lámina) | Artefacto |
| --- | --- | --- |
| 1 | ¿Qué texto tiene delante el modelo? | Lista del contexto |
| 2 | ¿Cómo hace algo más que escribir? | Firma de una herramienta |
| 3 | ¿Quién decide el próximo paso? | Decisión de escalón |
| 4 | ¿Conviene que otro lo haga, con su contexto? | Ficha de agente |
| 5 | ¿Quién reparte y quién decide al final? | Esquema de coordinación |
| 6 | ¿Cómo escribo una vez un procedimiento? | `SKILL.md` |
| 7 | ¿Qué recuerda entre sesiones? | `CLAUDE.md` |
| 8 | ¿Regla, memoria, skill, agente o MCP? | Decisión de mecanismo |
| 9 | ¿Vive en mi aplicación o trabaja sobre mi proyecto? | Familia elegida |
| 10 | Mismo enunciado, ¿dónde pone cada pieza cada marco? | `Comparacion.md` |

**Qué se ve primero:** arriba, el ejemplo común con sus dos tareas; debajo, la fila de las ocho piezas (modelo y contexto, herramienta, agente, subagente, orquestación, skill, memoria, MCP), con la escalera de agencia (0 llamada única → 1 con herramientas → 2 workflow → 3 agente) al costado, tomada de `AIL:L804-L809`; en el centro, la bifurcación de la pregunta 9 en las dos familias; abajo, la grilla de `Comparacion.md`, una fila por marco con las columnas reales de T-N11.6.2 (sin modelo y contexto, subagente ni MCP).

**Hermanas:** ninguna (`PLAN` §5.2 no la empareja). La LD-01 no dibuja agentes [E1: `grep -c -i agent` sobre `LD-01-arquitectura-conversacional.def.json` = 0]. **Debe coincidir** con el bloque G4 de la lámina del conjunto (`LC-00.def.json`, elementos G4-PREG, G4-MARCOS-1, G4-MARCOS-2 y G4-MON): la pregunta 9, los nombres de los marcos y el ejemplo común (elemento 3) se copian textuales.

**Elementos con su texto exacto** (18):
1. Título: «Guía 4 · Agentes, orquestación, skills y memoria»
2. Pregunta de apertura (arriba): el texto de más arriba
3. «Ejemplo común: el asistente de inspección de tramos» (textual de `G4-MON`) · «¿Qué defectos abiertos tiene el tramo T-12?» · «Anotá un bache en el km 3,2 del mismo tramo» (ILUSTRATIVO)
4. «Modelo y contexto: lo que no está en el contexto no existe para el modelo»
5. «Herramienta: el modelo pide, el código ejecuta»
6. «Agente: el modelo dirige el bucle»
7. «Subagente: otro agente, con su propio contexto»
8. «Orquestación: quién reparte, en qué orden y quién decide»
9. «Skill: instrucciones que el agente lee; no se ejecuta»
10. «Memoria: la de la conversación y la del proyecto»
11. «MCP: de dónde vienen las herramientas»
12. Escalera: «0 Llamada única · 1 Con herramientas · 2 Workflow · 3 Agente»
13. Bifurcación: «¿El agente va a vivir dentro de mi aplicación o va a trabajar sobre mi proyecto?»
14. Rama izquierda: «Construir con código: LangChain · OpenAI Agents SDK · Semantic Kernel → Microsoft Agent Framework»
15. Rama derecha: «Organizar agentes de desarrollo: BMAD Method · Agent OS · Agent Skills»
16. Flecha entre ramas: «BMAD 7 se instala como skills»
17. Grilla: «Comparacion.md: una fila por marco · agente · herramienta · orquestación · memoria · skill · archivos que deja · se apoya en · versión · cuándo conviene»
18. Salidas: «→ Guía 5: memoria, skills y subagentes en SDD» · «→ Guía 6: la IA dentro de la aplicación»

**Boceto:**

```text
+-------------------------------------------------------------+
| Guía 4 · ¿Qué piezas hacen falta para que un asistente...?  |
|   [T-12: ¿defectos abiertos?]   [Anotá un bache en km 3,2]  |
+-------------------------------------------------------------+
| [Modelo+contexto][Herram.][Agente][Subagente][Orquestación] |
| [Skill][Memoria][MCP]        Escalera 0 -> 1 -> 2 -> 3      |
+---------------------------+---------------------------------+
| ¿vive en mi aplicación... | ...o trabaja sobre mi proyecto? |
| LangChain · Agents SDK    | BMAD <- se instala como skills  |
| SK -> MAF                 | Agent OS · Agent Skills         |
+---------------------------+---------------------------------+
| Comparacion.md: 6 filas x agente|herram.|orquest.|memoria|...|
|  -> Guía 5 (SDD)                     -> Guía 6 (IA en app)  |
+-------------------------------------------------------------+
```

## 7. El documento

**Dónde:** `RG/Guias/04-Agentes/Agentes.md` (nombres cortos, `PLAN` §5.5), con la lámina (`Lamina-04-Agentes.png` y `Lamina-04-Agentes.def.json`), las tres plantillas e `Images/` (árbol de `DEV:L336-L340`, que ajusta este trazado; `PLAN` §5.4). Archivos de trabajo: `BR/Guias/04-Agentes/00-Frontmatter.md` y `U-N11.k.md` (`PL` §2).

**Frontmatter** (campos de `PL` §3; valores propuestos):

```yaml
---
doc_id: guia-04-agentes            # propuesta del trazado
doc_type: study-guide
title: "Guía 4 · Agentes, orquestación, skills y memoria"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo capturado y lo citado de páginas oficiales; media en el criterio de esta guía y en las vigentes sin corrida"
owner: <responsable del repo de guías>
last_review: <AAAA-MM-DD>
audience: ["practicante que ya usa un asistente de chat y va a construir con agentes"]
prerequisites: ["C# básico (guía 1, U-N1.0)", "caso de uso (guía 1, U-N1.5) para T-N11.4.3", "Python básico (externo)"]
sdk_validado: "<SDK de global.json>; Python 3.13.18; Node 26.14.0; servidor Ollama local 0.40.11 con qwen3.5:4b"
traces: [U-N11.1, U-N11.2, U-N11.3, U-N11.4, U-N11.5, U-N11.6, T-N11.1.1, T-N11.1.2, T-N11.2.1, T-N11.2.2, T-N11.2.3, T-N11.3.1, T-N11.3.2, T-N11.3.3, T-N11.4.1, T-N11.4.2, T-N11.4.3, T-N11.5.1, T-N11.5.2, T-N11.5.3, T-N11.6.1, T-N11.6.2, T-N11.6.3, EJ-N11.1, EJ-N11.2, EJ-N11.8, EJ-N11.9, EJ-N11.10, EJ-N11.11, EJ-N11.12, EJ-N11.13, EJ-N11.14, EJ-N11.15, EJ-N11.16, EJ-N12.8, EJ-N12.11, EJ-N12.12, EJ-N12.13, EJ-N12.14]
related: [Guias/05-Desarrollo-Con-SDD/, Guias/06-Capa-IA/, Ejemplos/04-Agentes/]
guia: 4
nucleos: [N11]
escenarios: [E1, E2, E7]
---
```

**Versiones que fija la guía:** las de `ART` §5.4.1, «Versiones», con la regla K-N11.2 (referencia de `AIL` Anexo F para MAF, SK y M.E.AI; vigente con fecha para los paquetes de Python y Node, que confirma la corrida). Python va en `requirements.txt` fijado por carpeta (`PLAN` §5.5).

**¿Partirlo?** No: la partición es sólo de la guía 1 (`ART` §3.1). Si el piloto da secciones de marco de más de 8.000, la propuesta es llevar U-N11.4 y U-N11.5 a un segundo documento.

**Largo total estimado:** apertura de la guía (≈ 4.000) + seis capítulos (≈ 111.500) ≈ **115.000 caracteres**, SIN MEDIR.

## 8. El orden de escritura

La guía 4 empieza con la 1 terminada, en paralelo con la 2 (`PLAN` §6.3). Antes de escribir tiene que estar:
- **De otras guías, escrito:** U-N1.0 y U-N1.5 (guía 1). U-N6.2 del complemento de Entorno (va antes de la guía 1; sólo para ejecutar). T-N12.3.5 de la guía 6, con el montaje del servidor dentro de EJ-N12.25: se escribe con la mesa de la 4 o antes (tanda 0 de G6 §8, adoptada por la coordinación, O4).
- **Por remisión, sin escribir todavía** (se resuelven por ancla en la etapa 6): T-N12.3.4 y T-N12.5.2 (guía 6, que se escribe después) y U-N8.1, T-N8.2.1 (guía 5, después). El texto de la 4 resume en una línea y pone el ancla `#t-n12-3-5`, etc.
- **Riesgo de orden, cerrado:** los ejemplos de la 4 corren con el servidor Ollama local, cuyo montaje enseña T-N12.3.5. Esa sección se escribe con la mesa de la 4 o antes (O4), así que la apertura de U-N11.4 y `00-Comun/README.md` remiten a la sección escrita (`#t-n12-3-5`) y no la repiten. Las rutas sin la guía 6 (RL-1, RL-2) siguen teniendo la vía de leer la `SALIDA.md`, que la apertura de U-N11.4 ofrece.

**Dentro de la guía:**

```mermaid
flowchart TD
  E9[EJ-N11.9 00-Comun] --> E10[EJ-N11.10] & E11[EJ-N11.11] & E12[EJ-N11.12]
  E9 --> E13[EJ-N11.13] & E14[EJ-N11.14] & E15[EJ-N11.15]
  E12 --> C1[U-N11.1]
  C1 --> C2[U-N11.2] --> C3[U-N11.3]
  E8[EJ-N11.8] --> C3
  C3 --> C4[U-N11.4] & C5[U-N11.5]
  E10 & E11 & E12 --> C4
  E13 & E14 & E15 --> C5
  C4 & C5 --> E16[EJ-N11.16 Comparacion.md] --> C6[U-N11.6]
```

1. **Primero, los ejemplos base:** EJ-N11.9 (`00-Comun/`) y EJ-N11.12, cuya `SALIDA.md` usa U-N11.1.
2. **En paralelo:** los capítulos U-N11.1 a U-N11.3 (son de conceptos y citan ejemplos existentes) y los otros seis ejemplos AC (EJ-N11.10, 11.11, 11.13 a 11.15) y EJ-N11.8.
3. **Después:** U-N11.4 y U-N11.5, en paralelo, cada uno con sus ejemplos capturados.
4. **Al final:** EJ-N11.16 y U-N11.6, que necesitan los seis `SALIDA.md`.

La revisión sigue a cada capítulo (`PLAN` §6.2).

## 9. Lo pendiente

**SIN VERIFICAR:**
- Que el OpenAI Agents SDK corra con el servidor Ollama local. **Cruce para quien pidió:** `ART` admite «una clave de API del proveedor» (fila U-N11.4, «Metodología»), pero `PLAN` §5.5 fija tres proveedores (Ollama local, Gemini, Claude; AJ-4, AJ-10), y la clave de OpenAI sería un cuarto. O excepción declarada para EJ-N11.11, o Gemini por su endpoint compatible con OpenAI: SIN VERIFICAR hasta el piloto. Que LangChain corra con `langchain-ollama` 1.2.0: lo confirma el piloto.
- Que la etiqueta `v7.2.1` de BMAD-METHOD sea la del módulo `skills/method`; la misión, las tareas y la estructura de archivos de Agent OS; el número de versión de la especificación de Agent Skills (`ART` §5.4.1).
- Los recursos mínimos del servidor Ollama local (la única corrida medida por `/v1` en CPU no respondió en 600 s, `ENM-F`, T-N12.3.5).
- Las secciones de `Plantilla-CLAUDE.md` (§5): criterio del trazado, hasta el contraste con `MEM`.
- Que la carpeta `07-Skill-Del-Caso/` (fuera del árbol de `PLAN` §5.4) y el contenido de EJ-N11.8 (propuesta: una skill que redacta una historia de usuario del caso con «dado, cuando, entonces», ILUSTRATIVO, para no repetir las de consultar y registrar de EJ-N11.15) sean los de la construcción.
- **Carpetas de ejemplo:** `PLAN` §5.4 da `00-Comun/` … `06-Agent-Skills/` sin id, y `PLAN` §5.5 pide el id en el nombre del proyecto. Propuesta: carpetas sin id (también EJ-N11.8); el id, en el README y en el proyecto C# (EJ-N11.12).

**Preguntas abiertas de `ART` §10 que tocan la guía:**
- **PN-1:** el «Agents SDK» es el de OpenAI; el Claude Agent SDK queda como mención, sin ejemplo ni fila, hasta que quien pidió lo elija.
- **PN-4:** ¿alcanza MAF con la forma de SK al lado en EJ-N11.12, o SK lleva ejemplo propio?
- **P-NODE.1:** Node 26.14.0 para la guía 4 frente a 22.23.5 de la guía 1: conviven, cada uno en su carpeta.
- **PP-2:** los umbrales de G4 con la prueba de identificación, que usan las evaluaciones de U-N11.1 y U-N11.3.
- **L-1** (respondida): la guía va completa; las marcas sólo valen para la ruta de la PPS.

**Lo que el piloto mide:** el largo de una sección conceptual (T-N11.1.1) frente a una de marco (T-N11.4.1), que con seis preguntas puede pasar los 8.000; el costo de un ejemplo en Python frente a uno en C#; las horas de U-N11.1 a U-N11.3 si la PPS toma la línea C (`ART` §4.3.3); si el novato entiende en T-N11.1.1 la corrida de EJ-N11.12 sin código (la elección es de `ART`, fila U-N11.1).

**Lo privado:** el texto de `N11` 1.1 pasa a la guía con la regla de traducción de `ENM-F` F-1 («los ejemplos de referencia», «servidor Ollama local»). `ISDD` y `DEV` no se citan en la guía: se ancla en `LD/`, en una URL oficial, o va como criterio de esta guía.

## 10. El ajuste de `MR` y de `PL`

**A `MR` (Marco de referencia 0.2):**
1. **§2, escenarios:** que diga que en la guía 4, E1 y E2 se recorren **sin la aplicación**, en un asistente de consola con datos inventados (`ART` §2.1, «N11 (sin la aplicación)»), y que E7 incluye a la guía 4 (la familia de organizar).
2. **§8:** el orden de las guías va de la 1 a la **7** (`ART` §4.3.1); la fila de la guía 4 queda bien.
3. **§9, glosario:** sumar **herramienta** frente a **agente de código** (`N11` §2, desacuerdo 1), y «asistente de inspección» como el ejemplo común de las guías 4 y 6 (ILUSTRATIVO).
4. **§10:** `ART` es la 2.1, no la 2.0.

**A `PL` (Plantilla del capítulo 0.2):**
1. **§3, `sdk_validado`:** en la guía 4, además de Python, Node (BMAD y la CLI `skills`) y el servidor Ollama local con su modelo.
2. **§5.2:** ubicar el orden fijo de seis preguntas de las secciones de marco (`ART` §5.4.1). Propuesta: 1 a 3 (qué es, qué no es, cómo nombra los conceptos) en la parte 2; 4 y 5 (instalación con versión, ejemplo) en la parte 4; 6 (cuándo conviene) en la parte 5.
3. **§5.2, parte 2:** prever la sección sin pregunta propia (T-N11.6.1 y T-N11.6.3, «sin pregunta propia» en `ART`): conservar la parte y decir qué preguntas usa.
4. **§5.2, parte 4:** un campo «se presenta aquí / se usa aquí», porque un ejemplo puede aparecer en varias secciones (EJ-N11.12 en U-N11.1 y U-N11.4) y debe describirse una sola vez.
5. **§4, apertura del capítulo:** un bloque «ejemplo base» que presente con sus seis campos un ejemplo que usan todas las secciones (EJ-N11.9 en U-N11.4).
6. **§1 y §7:** `ART` es la 2.1; y que la regla «Material público» nombre la regla de traducción de `ENM-F` F-1 para los núcleos que dicen «la casa».

## Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | trazador G4 | Trazado inicial (carta 012 §3.1) |
| 1.1 | 2026-12-08 | aplicador G4 | Hallazgos H1 a H10 de `Trazado.refutacion.md`, aplicados; detalle en `Trazado.aplicacion.md` |
| 1.2 | 2026-12-08 | Aplicador de los cruces (carta `EXP2/evidencia/015`) | Aplica los cruces de `Coordinacion-Trazados.md` §2: O4 (§8: T-N12.3.5 se escribe con la mesa de la 4 o antes; el riesgo de orden se cierra y se remite a la sección escrita). Detalle en `../Aplicacion-Cruces.md` |
| 1.3 · 2.1.3 | 2026-12-10 | Aplicador de la errata del cierre de la cohesión (carta `EXP2/evidencia/037` §3.4; `../Cohesion/Decisiones-Presidencia.md` D7 y D22) | T-N11.3.4, escrito, entra en §2 (U-N11.3; dieciocho secciones) y EJ-N11.17 en §3 (fila U-N11.3). Detalle en `../Cohesion/Cierre.errata.md` |

Sigue: refutación · refutador G4
