| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador 2.0 (carta `EXP/evidencia/035`) |
| Corrige | — |
| Secciones leídas | `ART` 2.0: §0, §4.1.1–§4.3.3, §5.1.1, §5.4, §5.5.1 (y prerrequisitos de N8), §5.6, §5.2 «Versiones», §6, §8 (inicio); `diff` contra `scratchpad/ART-1.5.md` (1161 líneas, por hunks); folios 002 §5, 011 §1–§7, 012 §3–§6; carta 026 §1–§3; `Insercion.constancia.md` §2–§3; `DEV` en las líneas citadas; R5 §1.2–§1.4; N11 §4.1, §4.4, §5; N12 §4.2 |

# Refutación de la versión 2.0 del temario

## Índice

1. Hallazgos (H-RF2.1 a H-RF2.9)
2. Tabla de anclas verificadas
3. Lo que revisé y está bien

Siglas: las de `ART` §0. Todas las consultas web y los comandos son del 2026-12-08.

## 1. Hallazgos

### H-RF2.1 · P2 · La ruta RL-3 salta la guía 3, que N12 pide
- **Ancla [E2]:** `ART:L1026`, U-N12.2, prerrequisitos «U-N12.1; U-N4.2; U-N7.3». `ART:L393`: «RL-3 | El grupo que integra IA en la aplicación | 1, 2, 4 y 6». `ART:L337`: la guía 6 «usa la 1, la 2 y la 4». En cambio, el grafo de `ART` §4.2 trae `N7 → N12`, y N12 §4.2:L162 confirma U-N7.3.
- **Impacto:** quien sigue RL-3 llega al diseño conversacional sin las historias y los criterios de U-N7.3, que además usa la batería con B (U-N5.6). La inversión declarada en §4.3.1 («artefactos dados») cubre sólo la guía 1.
- **Corrección:** una de dos. (a) RL-3 = 1, 2, 3 (U-N7.3), 4 y 6. (b) Declarar en §4.3.1 que, para la guía 6, las historias del caso también están dadas en `Caso-De-Estudio.md`, y corregir la fila de L337.

### H-RF2.2 · P2 · Ollama: dos versiones incompatibles bajo la misma regla
- **Ancla [E2]:**
  - `ART:L925` (N11) fija «Ollama 0.40.21». Esa es la vigente: el último release es v0.40.21, publicado el 2026-12-04 (API de releases de GitHub) [E1]. La misma línea dice que «la casa corrió sus ejemplos con 0.40.11».
  - `ART:L1068` (N12): «Servidor Ollama: versión SIN VERIFICAR».
  - La regla de las dos guías (`ART:L205`, K-N11.2) es otra: «se fija la versión de la casa; la vigente entra sólo con una corrida».
  - La versión de la casa sí tiene fuente. `AIX/11-Agente-Con-Aprobacion/README.md:L85` dice «Ollama 0.40.11», y los 15 `ejemplo.json` de `AIX/` con corrida la nombran.
- **Impacto:**
  - una contradicción interna del temario;
  - N11 viola su propia regla;
  - N12 marca SIN VERIFICAR algo que ya está verificado.
  - Lo mismo pasa con `langchain`, `openai-agents`, `claude-agent-sdk`, Python y Node: la casa no los usa, se fija la vigente y no hay corrida. La regla no dice qué hacer en ese caso.
- **Corrección:**
  - en las dos guías, Ollama 0.40.11, con su ancla en `AIX/11`, y 0.40.21 como vigente, pendiente de corrida;
  - agregar a la regla de L205: «sin versión de la casa, se fija la vigente con su fecha, y la corrida del piloto la confirma».

### H-RF2.3 · P2 · N11 → N8: tres prerrequisitos distintos y ninguno en la ruta de la PPS
- **Ancla [E2]:** son tres versiones distintas.
  - `ART:L890`: «U-N11.1 a U-N11.3 son prerrequisito de U-N8.2 y U-N8.3».
  - `ART:L375` y `L937`: U-N11.2 y U-N11.3 son prerrequisito de U-N8.0.
  - `ART:L992-L993`: las columnas de prerrequisitos de U-N8.2 y U-N8.3 no nombran ninguna U-N11.
  - Además, `ART:L438` (ruta C) exige «U-N11.2 y U-N11.3» antes de U-N8.0, pero ningún tramo de §4.3.3 (L409-L420) ubica U-N11.1 a U-N11.3. Son «sin fuente en el Plan».
- **Impacto:**
  - si la PPS toma C, U-N8.0 queda con prerrequisitos sin horas ni lugar.
- **Corrección:**
  - una sola versión: U-N11.2 y U-N11.3 (con U-N11.1) antes de U-N8.0;
  - corregir L890;
  - en la ruta C, ubicar U-N11.1 a U-N11.3, o declarar que su costo en horas queda SIN VERIFICAR, como P-ENM-A.4.

### H-RF2.4 · P2 · «E0–E7» del flujo conversacional choca con los escenarios E1–E7
- **Ancla [E2]:**
  - `ART:L1041`: «T-N12.2.1 Flujo E0–E7 | Ocho etapas… E7 vuelve a E2»;
  - en la misma sección, «E1, E2» y «E4» son escenarios de §2.1 (`ART:L135-L145`; U-N12.7, `ART:L1031`);
  - y E, E\* y Er son estados de ejemplo (§0).
  - `CDF:L1596-L1640` usa E0 a E7 en su propio contexto.
- **Impacto (V-NOV):** el novato lee «E2» en la misma tabla con dos significados: alta de bacheo y etapa del flujo.
- **Corrección:** renombrar las etapas como «etapas 0 a 7 del CDF» (o `CDF-E0`…`CDF-E7`) en `ART` y en la guía 6, con una nota de equivalencia.

### H-RF2.5 · P3 · `skills` 1.9.1 aparece como versión del entorno y no es la vigente
- **Ancla [E1]:**
  - `ART:L925`: «CLI `skills` 1.9.1 … [E1: … npm]».
  - `npm view`, vía registry.npmjs.org: `latest` = **1.10.1** (2026-12-04); 1.10.0 es del 2026-12-02; 1.9.1, del 2026-11-27.
  - `bmad-method@7.2.1` declara `"skills": "1.9.1"`.
- **Impacto:** el número es correcto como dependencia fijada de BMAD, pero `ART` lo da como versión del entorno, sin decirlo. Pierde el motivo que N11 §4.4:L245 sí tiene.
- **Corrección:** «`skills` 1.9.1, la que fija `bmad-method` 7.2.1; vigente 1.10.1 (npm, 2026-12-08)».

### H-RF2.6 · P3 · Dos SIN VERIFICAR que hoy se pueden cerrar
- **Ancla [E1]:**
  - `ART:L917`, Agent OS: «“v3” como familia, número SIN VERIFICAR». `git ls-remote --tags https://github.com/buildermethods/agent-os.git` da como última la `v3.0.0`, y la API de releases la fecha el 2026-01-20.
  - `ART:L916`, el módulo de BMAD tiene «versión SIN VERIFICAR». La API de releases de `bmad-code-org/BMAD-METHOD` da `v7.2.1`, publicada el 2026-12-07.
- **Impacto:** quedan dos marcas SIN VERIFICAR evitables en la guía 4. El BLOQUEO de N11 era el límite de la API, que hoy no se dio.
- **Corrección:** fijarlas con su URL y la fecha 2026-12-08. Para BMAD, confirmar que la etiqueta del repositorio es la del módulo `skills/method`.

### H-RF2.7 · P3 · Anclas y citas mal atribuidas
- **Ancla [E1]:**
  - `ART:L559` cita `KB-DTN:L176`, «Una propiedad por columna, mismo nombre SQL». Con `grep -n`, la frase está en L94 y L162; la L176 habla de `AddScoped<XDataManager>()`.
  - `ART:L1053` pone entre comillas «salió bien 27 de 30 veces», con ancla en P-10 (`AIL:L216`). `AIL:L216` dice «k de M». `grep -F "27 de 30"` da 0 en `AIL`, y en `KAI-Spec:L191` aparece otra frase («llegó a 27 de 30 en tres corridas»).
- **Impacto:** una cita literal que no existe es lo ILUSTRATIVO presentado como fuente (restricción 1 del folio 002).
- **Corrección:** `KB-DTN:L94`. Para la otra, «se informa como k de M (por ejemplo, 27 de 30, ILUSTRATIVO)», o la cita literal de `AIL:L216`.

### H-RF2.8 · P3 · Las preguntas identificadoras de dos temas nuevos no nombran su concepto
- **Ancla [E2]:**
  - `ART:L1042`, T-N12.2.2 «Anillos de competencia»: «¿Qué logra el usuario con esta respuesta?». La pregunta sirve igual para T-N12.1.1 y no lleva a la frontera de competencia.
  - `ART:L1053`, T-N12.6.1: «¿… sólo en estas M entradas?». La notación M no se define antes para el lector.
- **Impacto (V-NOV):** el novato no reconoce el concepto por su pregunta (N10 §5, definición por pregunta identificadora).
- **Corrección:**
  - T-N12.2.2: «¿Qué preguntas contesta el asistente, cuáles deriva y cuáles rechaza?»;
  - T-N12.6.1: «¿… o sólo en las entradas que probé?».

### H-RF2.9 · P3 · Lo agregado sin pedido: un séptimo marco
- **Ancla [E2]:**
  - `DEV:L184-L191` y `L650-L654` nombran seis marcos;
  - `ART:L914` (T-N11.4.2) suma «al lado, el Claude Agent SDK», con versión propia (0.2.190);
  - N11 §5:L293 le da una variante opcional en EJ-N11.11;
  - `ART:L920` (T-N11.6.2) suma dos columnas a `Comparacion.md` (`DEV:L221`, «más dos columnas»).
- **Impacto:** un séptimo marco que hay que verificar, versionar y correr en la construcción, sin pedido.
- **Corrección:** dejar el Claude Agent SDK como una mención de una línea, sin variante de ejemplo, o declararlo como [C] para el piloto.

## 2. Tabla de anclas verificadas

| # | Ancla en `ART` | Verificación | Resultado |
| --- | --- | --- | --- |
| 1 | `langchain` 1.5.2, `langgraph` 1.2.25 | pypi.org/pypi/<p>/json | coincide |
| 2 | `openai-agents` 0.26.2, `claude-agent-sdk` 0.2.190, `langchain-ollama` 1.2.0 | PyPI JSON | coincide |
| 3 | `Microsoft.Agents.AI` 1.26.0 → 1.29.0; SK 1.81.0 → 1.83.0 | api.nuget.org flatcontainer | coincide |
| 4 | M.E.AI 10.11.0 → 11.0.1; MCP 2.3.0 → 2.4.1; OllamaSharp 5.5.0 → 5.5.2; OTel 1.20.1 → 1.21.0; Evaluation → 11.0.1 | NuGet | coincide |
| 5 | Playwright.NUnit 1.62.0/1.65.2; NUnit 4.3.2/5.0.0; Mvc.Testing 10.0.11/11.0.0 (10.0.15); bunit 2.15.2; Testcontainers 4.17.0 | NuGet y `grep` en `LE/tests` | coincide |
| 6 | `bmad-method` 7.2.1, «A thin wrapper around the skills CLI» | registry.npmjs.org | coincide |
| 7 | CLI `skills` 1.9.1 | npm | ver H-RF2.5 |
| 8 | Claude Code 2.1.332 `stable` | npm dist-tags | coincide |
| 9 | Node 26.14.0 LTS; Python 3.13.18; Ollama 0.40.21 | nodejs.org/dist/index.json; python.org/ftp; GitHub releases | coincide |
| 10 | Agents SDK «very few abstractions» | openai.github.io/openai-agents-python | literal |
| 11 | Agent Skills: directory/`SKILL.md`, 64 y 1024 caracteres | agentskills.io/specification | literal |
| 12 | Agent OS «a lightweight system…» y «v3» | buildermethods.com/agent-os | literal; ver H-RF2.6 |
| 13 | OWASP LLM01 y LLM06 2025 | genai.owasp.org/llm-top-10 | coincide |
| 14 | `MS`: cinco citas de T-N1.9.1 y T-N1.9.2 | learn.microsoft.com | literales |
| 15 | `CURSO`: seis citas de U-N8.0 | panaversity | literales |
| 16 | `CC-EXT`: subagente con contexto propio y resumen | code.claude.com | coincide |
| 17 | `AIL:L807-L809`, L2115, L2125, L2190, L2192, L2333, L4760, L4764, L4771-L4777, L4887 | `sed -n` | coincide |
| 18 | `AIL` §3.2 a A.11 (24 anclas de sección y línea de N12) | `sed -n` sobre los encabezados | coincide |
| 19 | `CG-GEN:L88-L89`, L216, L233, L243-L245, L446-L451; `CG-MET:L39`, L92-L94, L242 | `sed -n` | coincide |
| 20 | `CDF:L794`, §4, §5, §6, §8.4, §11, §12, §13.1; `KAI-Verif:L181`, L220, L224 | `sed -n` y `grep` | coincide |
| 21 | `LE14:L16`, §2.1 L35; `LE15` §4 L205 | `sed -n` | coincide |
| 22 | `ARQ:L76`, L415, L423, L531, L2111, L2238-L2240, L2272, L2277-L2280, L2346, L2352 | `sed -n` | coincide |
| 23 | `KB-CADM:L5-L7`, L249; `PAN:L594` | `sed -n` | coincide |
| 24 | `KB-DTN:L176` | `grep -n` | **no**: H-RF2.7 |
| 25 | `DOC-SDD:L32`, L48, L56; `PC:L230`, L255; `PA:L239` | `sed -n` | coincide |
| 26 | `ISDD:L307-L331`, L361-L368; `SDD-PROMPT:L60-L62`; `MPS:L647-L656` | `sed -n` | coincide |
| 27 | `IDEA:L92-L93`; `FPT` sin «agente», «IA» ni «SDD» | `sed -n`; `grep -c` = 0 | coincide |
| 28 | `DEV`: L7, L21, L34, L36, L75, L83, L107, L109, L117, L125, L131-L133, L156-L164, L184-L224, L253-L256, L279, L646-L651 | `sed -n` | coincide (L279 y L253-L256 son [MC], citadas como adoptadas en §4.1.1 y §4.3.2) |
| 29 | Rutas nuevas: `LAB/capturas/L06*`, `L07*`; `CT/INPUTs/mapa-simple.bmp`; `AIX/01`…`17`; `DEMO`; `LD01`; `KB-SKILL`; `E2G/` | `ls` | existen |
| 30 | EJ-N12.19 Er en `LE@1f02f40` | `git ls-tree 1f02f40`: `Application/Asistente/` y `tests/MovilidadUrbana.Asistente.Bateria` | existe en el commit, no en el clon |
| 31 | IDs | `comm` de los IDs 1.5 contra los de 2.0: 0 perdidos; los duplicados de `^\| U-` son las tablas de §4.3.3 (los mismos 8 que en la 1.5); refs sin definir: T-N12.5.1 y 5.4 (declarados en L1064) | correcto |

## 3. Lo que revisé y está bien

1. **Versiones con fuente oficial:** de 33 números de versión de la 2.0 (casa y vigente), 32 coinciden con la fuente oficial del día. La excepción es H-RF2.5.
2. **La unidad puente arranca desde el mapa-simple.** La columna «Mapa-simple (B)» (`ART:L948-L961`) usa sólo pasos y recuadros de R5 §1.2–§1.4 (Retrospective, Backlog Refinement, análisis técnico). Las seis citas del curso son literales. Para quien no conoce el mapa (`DEV:L117`), RL-1 entra por el caso y la guía 3, y U-N8.0 trae su resumen de rescate.
3. **Los datos de los ejemplos con IA:** en §5.4 y §5.6 no hay datos de SigmaVial ni del organismo. El tramo T-12 y el km 3,2 van ILUSTRATIVOS, y los ejemplos de `AIX/` se declaran sobre Movilidad Urbana (K-N12.2).

Sigue: aplicación final · aplicador 2.0
