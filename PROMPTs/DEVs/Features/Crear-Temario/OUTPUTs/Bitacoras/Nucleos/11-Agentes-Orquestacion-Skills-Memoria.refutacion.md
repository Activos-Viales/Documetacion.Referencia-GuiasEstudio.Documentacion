| Fila | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador N11 |
| Corrige | — |
| Secciones leídas | N11 entero (§0 a §11); cartas 027 y 026 (§1 a §4); folio 011 entero; folio 002 §3 a §6; `DEV` L1–L667; N10 §3.2, §4 y §5; carta 010 «Si tu núcleo es temático»; `ART` §0 y §2; N8 §1.4 (L87–L88); N12 por `grep` (dueños, ejemplos, MCP) |

# Refutación del N11 — Agentes, orquestación, skills y memoria

## Índice

1. [Hallazgos](#1-hallazgos)
2. [Anclas verificadas](#2-anclas-verificadas)
3. [Lo que revisé y está bien](#3-lo-que-revisé-y-está-bien)

Siglas: las del N11 §0. Las URL se consultaron el 2026-12-08.

## 1. Hallazgos

**H-N11.1 · P1 · La fila de BMAD mezcla versiones: la descripción y el repositorio no son los de la 7.2.1**
- **Ancla E1.** Consulté `curl https://registry.npmjs.org/bmad-method`:
  - la 7.2.1 (2026-12-07) dice «Installs and updates BMad Method modules. A thin wrapper around the skills CLI.»;
  - su repositorio es `git+https://github.com/bmad-code-org/bmad-installer.git`;
  - la descripción «Breakthrough Method of Agile AI-driven Development» es de la 6.12.3 y la 6.12.4, cuyo repositorio es `bmad-code-org/BMAD-METHOD`;
  - `bmadcode/BMAD-METHOD`, que cita el N11 §4.5, figura en versiones viejas y no en la 7.x.
- **Impacto:** la «versión fija» 7.2.1 es la del instalador, no la del método. La guía fijaría un paquete distinto del que describe, y la sección sobre quién mantiene BMAD (orden de preguntas, punto 1) sale con el repositorio equivocado.
- **Dirección:** separar la versión del instalador de la de los módulos del método, citar la descripción y el repositorio de la versión que se fija, y marcar SIN VERIFICAR lo que no tenga fuente oficial.

**H-N11.2 · P2 · Cinco ejemplos existentes con dos ids y dos estados distintos (N11 y N12)**
- **Ancla E1.** `grep` en `12-Capa-IA-Y-Aplicaciones-Conversacionales.md`: `AIX/08`, `11`, `12`, `13` y `14` son EJ-N12.8 y EJ-N12.11 a EJ-N12.14, todos con estado «E».
- En el N11 §5, las mismas cinco carpetas son EJ-N11.3 a EJ-N11.7, con estado «E\*». Además, el N11 las abrevia `AILX/` y el N12, `AIX/`.
- **Impacto:**
  - el catálogo de `Ejemplos/README.md` (`DEV:L421`) contaría cada ejemplo dos veces;
  - el mismo código figuraría con salida y sin salida;
  - dos autores lo leerían de forma distinta.
- **Dirección:**
  - dejar un solo id por ruta, en el núcleo dueño del concepto que demuestra; el otro núcleo remite;
  - fijar un solo estado según `ART` §0;
  - elevarlo a la integración.

**H-N11.3 · P2 · MCP queda sin dueño**
- **Ancla E1.** El N12, en L207 (T-N12.5.4), dice sobre el servidor MCP: «el concepto es de N11».
- La tabla de dueños del N11 §1.1 no nombra MCP. El N11 sólo lo menciona como opción en T-N11.3.3 y en EJ-N11.7, que marca como «lectura opcional».
- **Impacto:** cada guía remite a la otra y ninguna define el concepto. Al escribir la guía habría que decidir de nuevo dónde va.
- **Dirección:** declarar el dueño del servidor MCP como concepto en la tabla de §1.1, con su tema, o devolverlo al N12 de forma explícita.

**H-N11.4 · P2 · Fichas de unidad incompletas frente a N10 §5 y la carta 010 §4**
- **Ancla E2.** N10 §5.1 pide Foco y escenarios E#, Objetivo, Prerrequisitos, Nivel y Evaluación. La carta 010 §4 pide además «los criterios de evaluación».
- Lo que falta en el N11 §4:
  - U-N11.4 y U-N11.5 no tienen «Evaluación»;
  - U-N11.6 no tiene «Metodología»;
  - ninguna unidad declara su foco ni sus escenarios (sólo están, en conjunto, en §1.3 y en §5);
  - la marca PPS va una sola vez para todas («Marca PPS de todas…»), y la carta 026 §2.7 pide «Cada unidad lleva "Marca PPS: …"»;
  - la evaluación no dice qué punto de la definición de terminado ejercita, como pide N10 §5.5.
- **Impacto:** la segunda instancia no puede convertir esas fichas en documentos sin volver a decidir.
- **Dirección:** completar los campos que faltan en cada unidad, con su ancla.

**H-N11.5 · P2 · Preguntas que no discriminan (F7)**
- **Ancla E3, contraejemplos** contra la condición 2 de N10 §3.2:
  - **P11**, «¿Cómo armo el agente con el SDK de un fabricante de modelos?». El vecino que descarta, el Claude Agent SDK, también es el SDK de un fabricante de modelos y responde la pregunta.
  - **P14**, «¿Dónde escribo los estándares del proyecto para que el agente los siga…?». `CLAUDE.md` también la responde («Convenciones del repositorio», `CG-GEN:L216`), y la pregunta no lo descarta.
  - **P10** nombra el lenguaje y no una necesidad (condición 1). Además, «el ecosistema más difundido» no tiene ancla.
- **V-NOV:** P1 arranca en «el modelo», sin partir de lo que el novato ya usa (un chat con un asistente). Eso es lo que pide `DEV:L117`.
- **Dirección:** reformular P10, P11 y P14 por la necesidad que cada uno resuelve y no el otro, y abrir la cadena desde la experiencia del novato.

**H-N11.6 · P2 · Propuestas [MC] del árbol usadas como hechos, sin evaluarlas**
- **Ancla E2.** Desacuerdo 3: «el repo de guías tiene un solo `Directory.Packages.props` (`DEV:L301`)». Esa línea es parte del árbol que `DEV:L294` llama «propuesta tentativa» [MC], y con ella se resuelve el desacuerdo.
- Lo mismo pasa con las plantillas de la guía 4 (`DEV:L339`, `L416`) en U-N11.3.
- Ninguna de las dos está en §9. No se presentan como decisión del PO, pero falta el motivo.
- **Impacto:** si el trazado cambia el árbol, el desacuerdo 3 queda sin resolver.
- **Dirección:** sumarlas a §9, con su decisión, su motivo y su ancla.

**H-N11.7 · P2 · Decisiones postergadas que obligan a volver a decidir al escribir**
- **Ancla E2:**
  - La versión de MAF: «Lo decide el trazado» (desacuerdo 3).
  - «La forma de SK al lado» (EJ-N11.12) no dice si Semantic Kernel resuelve las dos tareas. Quien pidió quiere «un ejemplo simple por cada uno» (`DEV:L661`), y el único código de SK, EJ-N11.6, tiene una sola herramienta y no es el ejemplo común.
  - Los ejemplos de Python con modelo local quedan SIN VERIFICAR (K-N11.4).
  - EJ-N11.14 describe «estándares, spec y tareas», y el propio §4.5 deja las tareas de Agent OS SIN VERIFICAR. La página oficial no las nombra [E1, buildermethods.com/agent-os].
- **Impacto:** el autor de la guía decide lo que el temario debía cerrar (carta 027, punto 4).
- **Dirección:**
  - fijar una versión de MAF o una regla de desempate;
  - definir el alcance del ejemplo de SK;
  - dejar EJ-N11.14 con lo verificado y lo demás marcado;
  - declarar la clave necesaria como alternativa de K-N11.4.

**H-N11.8 · P2 · Herramientas sin versión fija**
- **Ancla E4.** La carta 026 §2.2 pide versión fija para cada «framework, biblioteca o herramienta», y el folio 011 §5.9 lo repite.
- Sin versión ni fecha quedan:
  - Python, para el que sólo se da el mínimo de PyPI;
  - Node, con «Needs Node 22 or newer» [E1, README de npm];
  - el CLI `skills` de Vercel, que usa BMAD;
  - Ollama y el modelo local;
  - el agente de código que piden los ejemplos E7 (Claude Code);
  - `Microsoft.Extensions.AI`, que se nombra en T-N11.4.3 y en P12.
- **Impacto:** los ejemplos A CONSTRUIR no son reproducibles con versión fija.
- **Dirección:** fijar cada versión con su fuente y su fecha, o marcarla «versión: SIN VERIFICAR».

**H-N11.9 · P3 · EJ-N11.9 tiene dos contenidos**
- **Ancla E2.** En U-N11.1, EJ-N11.9 es «la herramienta `consultar_defectos` del ejemplo común». En §5 es `00-Comun/`: los datos, el enunciado y la verificación, sin herramienta.
- **Dirección:** apuntar U-N11.1 al ejemplo de un marco concreto, o describir `00-Comun` sin herramientas.

**H-N11.10 · P3 · Agregados sin pedido**
- **Ancla E2:**
  - T-N11.1.3, «Los tres planos», repite T-N11.1.1 y el desacuerdo 1;
  - EJ-N11.7 (MCP) entra como «lectura opcional»;
  - el actor «inspector» (§1.3) no está en `ART` §2.3. El Profile pide definir los actores una sola vez.
- **Dirección:**
  - una solución más chica: fundir T-N11.1.3 en T-N11.1.1;
  - resolver EJ-N11.7 junto con H-N11.3;
  - usar un actor de `ART` §2.3, por ejemplo el usuario de carga, o proponer el inspector en ENM-C.

## 2. Anclas verificadas

Abrí 40 anclas y sostienen 38. Las dos que fallan están en H-N11.1.

| Ancla del N11 | Clase | Cómo la verifiqué | Resultado |
| --- | --- | --- | --- |
| `CG-GEN:L88`, `L89`, `L81-L91` | E2 | `sed -n` | sostiene |
| `CG-GEN:L215-L216`, `L243-L245`, §4.7 (L343) | E2 | `sed -n` | sostiene |
| `CG-GEN:L446-L451`, `L461-L476`, `L207-L235`, `L233` | E2 | `sed -n` | sostiene |
| `CG-MET:L39`, `L92-L94`, `L99-L114`, `L126`, `L242` | E2 | `sed -n` | sostiene |
| `AIL:L806-L809`, `L2115`, `L2125`, `L2126` | E2 | `sed -n` | sostiene |
| `AIL:L2190`, `L2192`, `L2333`, `L4887`; §10.8 (L2322) | E2 | `sed -n` y `grep` | sostiene |
| `AIL:L4764`, `L4771`, `L4777` | E2 | `sed -n` | sostiene |
| `ISDD:L307-L331`, `L333-L345`, `L361-L368` | E2 | `sed -n` | sostiene |
| `SDD-PROMPT:L60-L62`; `IA README:L178`; `LE-README:L49` | E2 | `sed -n` | sostiene |
| N8 §1.4 (L87–L88) y K19 | E2 | `grep` | sostiene |
| `grep -w` del Plan en `PM`, `PC` y `PA` | E1 | lo repetí | sólo `PM:L113` y `L148`: sostiene |
| `grep -c 'N11'` en `ART` | E1 | lo repetí | 0: sostiene |
| Revisiones `19fa5b9` y `5ff3b68` | E1 | `git log -1` | sostiene |
| `ls` de las 6 rutas existentes (`AILX/08`, `11`, `12`, `13` y `14`, y `KB-SKILL`) | E1 | `ls -d` | las 6 existen |
| PyPI: `langchain` 1.5.2, `langgraph` 1.2.25, `openai-agents` 0.26.2, `claude-agent-sdk` 0.2.190 (fechas, Python, MIT y resumen) | E1 | API JSON | sostiene |
| NuGet: `Microsoft.Agents.AI` 1.29.0 y `Microsoft.SemanticKernel` 1.83.0 | E1 | flatcontainer | sostiene |
| npm `bmad-method`: 7.2.1, 2026-12-07, «agent skills», Node 22 | E1 | registry | sostiene |
| npm `bmad-method`: la descripción «Breakthrough…» | E1 | registry | **falla** (es de la 6.x) |
| npm `bmad-method`: el repositorio `bmadcode/BMAD-METHOD` | E1 | registry | **falla** (es `bmad-installer`) |
| openai.github.io/openai-agents-python: las cinco citas y «non-OpenAI providers» | E2 | página abierta | sostiene; Ollama no figura, y el SIN VERIFICAR es correcto |
| buildermethods.com/agent-os: las tres citas y «v3» | E2 | página abierta | sostiene; no nombra las tareas |
| agentskills.io/specification: `name`, `description`, carpetas, tres niveles; «Must match the parent directory name» | E2 | página abierta | sostiene; no tiene número de versión |
| «T-12» y el km 3,2 ILUSTRATIVOS | E1 | `grep -rw 'T-12'` en `S:` y en la idea | sin coincidencias: sostiene |

## 3. Lo que revisé y está bien

1. **Lo que decidió quien pidió está aplicado:**
   - los conceptos elementales, en una guía anterior a la de SDD (`DEV:L158`, L646);
   - los seis marcos, con una sección cada uno y un ejemplo común de dos tareas (`DEV:L184-L192`, L651–L661);
   - «SDD» y no «spec» (`DEV:L160`).
2. **Ninguna propuesta [MC] se presenta como decisión del PO.** Las siete de la carta 026 §4 tienen decisión, motivo y ancla en §9.
3. **Las citas de Lab-Documentos son fieles:** las 29 líneas que abrí dicen lo que el N11 afirma.

Sigue: aplicación · aplicador N11
