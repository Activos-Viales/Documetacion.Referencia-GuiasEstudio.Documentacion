| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador ENM-B |
| Corrige | — |
| Secciones leídas | ENM-B entera; cartas 027 y 026 §1-§4; folio 011 entero; folio 002 §4-§5; `DEV` L19-L345, L346-L480 (por grep) y anexo B L520-L666; `ART` §0 y las líneas citadas; N8 §1.4, §2, §5, §7.2; N7 §3.1, U-N7.4, U-N7.5, §5; N10 §3.2 y §5; N11 §1.1, U-N11.2, U-N11.3; R5 §1.2-§1.4; tesela `t10`; `DOC-SDD`, `MET`, `GEN`, `MPS`, `PC`, `PA` en las líneas citadas; ENM-A (grep) |

# Refutación de ENM-B — puente del mapa-simple al SDD y alcance de N8

**Índice:** 1. Hallazgos · 2. Anclas verificadas · 3. Lo que revisé y está bien

## 1. Hallazgos

### H-ENM-B.1 · P1 · La parte 2 de la guía 5 no tiene dueño
- **Ancla [E2]:** ENM-B L180: «Qué temas de N5 entran a la parte 2 lo fija la enmienda de N5 (ENM-A); aquí queda la remisión, A CONSTRUIR». ENM-A L47: «la parte 2 de la guía 5 y la unidad puente, de ENM-B»; ENM-A L196: «La parte 2 de la guía 5 es de ENM-B». La carta 026 §4 asigna `DEV:L152`, `L581` a ENM-B.
- **Impacto:** remisión cruzada; nadie compone la parte 2 que pidió quien pidió («los spec para las pruebas E2E, pruebas unitarias», `DEV:L581`). El autor de la guía tendría que decidir qué unidades y temas entran.
- **Dirección:** fijar en ENM-B la composición de la parte 2 por ID (U-N8.4 y los temas de N5 que ENM-A B5 ya cruza: U-N5.8, U-N5.6/U-N5.7 como contraste), y dejar a ENM-A sólo el contenido de N5.

### H-ENM-B.2 · P1 · Dos dueños de skill, subagente y memoria (N8 y N11)
- **Ancla [E2]:** N11 L64-L65 hace a N11 dueño de «Skill» y de «Memoria y el archivo de memoria del proyecto… como mecanismo». U-N11.3 (L201) define la skill con `CG-MET:L92-L94`, el mismo pasaje que T-N8.5.1 (`MET:L92-L96`); su metodología, «con C, la skill de especificar y la de verificar de N8» (L206). U-N11.2 (L192): «con C, el novel define en `.claude/agents/` el revisor de la porción de N8». `DEV:L416`: las plantillas de `CLAUDE.md`, agente y skill van «en la 4, que es la dueña de esos conceptos»; `DEV:L279`: los demás «remiten… sin volver a explicarlo».
- **Impacto:** U-N8.5 (T-N8.5.1, T-N8.5.2, EJ-N8.13, EJ-N8.14) y el agregado a T-N8.2.1 («Es la memoria del proyecto… se carga en cada sesión») vuelven a definir y a construir lo mismo que U-N11.2 y U-N11.3, sobre la misma porción. Es un P1 del folio 011 §4.
- **Dirección:** un solo dueño por actividad. La solución más chica: U-N8.5 sale como unidad; T-N8.0.4 nombra la pieza por fase y remite por ID a T-N11.2.2 y T-N11.3.1. La remisión «A CONSTRUIR» se reemplaza por esos IDs, que ya existen. Si se conserva U-N8.5, N11 remite a ella y deja de construir el revisor y las skills de N8.

### H-ENM-B.3 · P1 · Herramientas sin versión: OpenCode sin marca; Claude Code y Spec Kit tenían versión oficial
- **Ancla [E1]:** `grep -n -o -i 'opencode' ENM-B` → L174; la fila «Versiones» (L15) no lo nombra. `curl https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md` (2026-12-08) → HTTP 200, `## 2.1.339`. `curl https://raw.githubusercontent.com/github/spec-kit/main/CHANGELOG.md` → `## [1.4.8] - 2026-12-04`.
- **Impacto:** restricción 9 del folio 011. OpenCode no tiene ni versión ni la marca SIN VERIFICAR. Claude Code y Spec Kit quedaron SIN VERIFICAR mirando sólo `CC-EXT`, aunque la carta 026 regla 2 pide el repositorio del fabricante.
- **Dirección:** versión con fuente y fecha para las tres, o SIN VERIFICAR para OpenCode si no se encuentra.

### H-ENM-B.4 · P2 · `GEN:L215-L216` no dice quién escribe la memoria
- **Ancla [E2]:** el encabezado de la tabla (`GEN`, §3) es «Mecanismo | Dónde se escribe | Alcance | **Quién lo garantiza** | Ejemplo». L216 dice de `CLAUDE.md`: «El agente; se carga siempre». No dice que lo escriba una persona.
- **Impacto:** el desacuerdo 1, la objeción de V-AGT y T-N8.2.1 se apoyan en una lectura que la fuente no sostiene. La conclusión sí tiene apoyo en `MET:L30` y en https://code.claude.com/docs/en/memory (2026-12-08): «Who writes it You Claude» [E1, `curl` + `grep`].
- **Dirección:** cambiar el ancla por `MET:L30` y la página oficial de memoria.

### H-ENM-B.5 · P2 · El modo plan está en el paso equivocado
- **Ancla [E2]:** en `CURSO` la frase completa es «Plan mode is your Specify/Clarify gate, enforced… it can study your code and draft the spec, but cannot write a line until you approve». ENM-B L116 la pone en «4 · Build: plan».
- **Impacto:** la cita literal existe, pero la fuente la asigna a Specify y Clarify. El novel aprende mal en qué paso va la pieza.
- **Dirección:** llevar el modo plan a Specify/Clarify, o anclar la fila del plan en el texto de la fase 4 del curso («plan first. Have the agent propose…»).

### H-ENM-B.6 · P2 · La columna «Mapa-simple» cita pasos que el mapa no tiene
- **Ancla [E1]:** sobre R5 L38-L80, `grep -c -i` da 0 para «terminado», «reglas del equipo» y «criterios de aceptación». ENM-B L106 dice: «La columna "Mapa-simple" usa los pasos de R5 §1.2». Sin embargo, las filas 0 (L112), Specify (L114) y verificar (L119) remiten a la definición de terminado, a las reglas del equipo y a los criterios.
- **Impacto:** quien viene del mapa-simple (`DEV:L36`) busca esas equivalencias en el mapa y no las encuentra. Vienen de la guía 3 y del Plan (`PA:L239`).
- **Dirección:** separar «en el mapa-simple» (sólo R5 §1.2-§1.3) de «en la guía 3 o en el Plan», o marcar esas filas como «no está en el mapa: lo suma la guía 3».

### H-ENM-B.7 · P2 · La «porción» se redefine y se le atribuye a N7
- **Ancla [E2]:** N7 L234 define T-N7.4.3 Porción vertical como «una funcionalidad que atraviesa todas las capas» (`PC:L255`). ENM-B L54 y L96 dicen «una historia elegida para el período, que atraviesa todas las capas (T-N7.4.3, `PC:L255`)». ENM-B L131: «Ninguna unidad, tema ni pregunta de N7 cambia».
- **Impacto:** la definición que resuelve la marca de V-NOV se presenta como cita y no lo es. Una funcionalidad puede abarcar varias historias.
- **Dirección:** citar T-N7.4.3 tal como está y declarar aparte, con su ancla o como decisión de la enmienda, la relación historia elegida → porción.

### H-ENM-B.8 · P2 · EJ-N8.10 mezcla porción y método
- **Ancla [E2]:** ENM-B L209: «E1 a mano frente a E2 con las piezas de U-N8.5»; L166: «La comparación entre E1, a mano, y E2, con las piezas».
- **Impacto (R2):** cambian dos variables a la vez, la porción y la herramienta. Una comparación mala, en la que las piezas no aportan nada, también «muestra diferencias», porque E2 es otra porción.
- **Dirección:** comparar la misma porción con las piezas y sin ellas, o declarar que la comparación es sólo ilustrativa y no mide.

### H-ENM-B.9 · P2 · Los temas nuevos no tienen la forma de N10 §5.2 y hay preguntas dobles
- **Ancla [E2]:** N10 §5.2 pide para cada tema la identificadora y «al menos dos guías», la metodología y los ejemplos. En ENM-B, los T-N8.0.x (L93-L98) y los T-N8.5.x (L159-L162) sólo tienen contenido e identificadora; las guías están a nivel de unidad. Las preguntas de T-N8.0.2 («¿Cuáles son los pasos…, y a qué paso del mapa-simple corresponde cada uno?») y de T-N8.0.4 («¿qué decide la persona y qué puede hacer el asistente?») son dos preguntas en una. La de T-N8.0.2 se responde con una lista, no con un concepto (N10 §3.2, condiciones 1 y 2).
- **Impacto:** es un P2 según la carta 027 §7, y es el mismo defecto que V-NOV corrigió en T-N8.0.3.
- **Dirección:** completar las fichas de tema y partir las dos preguntas; que la de T-N8.0.2 identifique «el mapa en dos niveles».

### H-ENM-B.10 · P2 · Lo que marcó V-NOV no llegó al texto para integrar
- **Ancla [E1]:** `grep -n` sobre ENM-B: «diez líneas» aparece una sola vez (L58, la tabla de V-NOV), sin contenido. «valen para todas las porciones» está sólo en L56, no en la fila «0 · Constitución» (L112). «Subagentes» se usa en U-N8.0 (L113) y en T-N8.2.2 (L173), y su definición mínima está en T-N8.5.2 (L162), la última unidad.
- **Impacto:** quien integre sólo el §3 pierde las correcciones del lector novato, y el novel encuentra el término antes que su definición.
- **Dirección:** escribir el resumen del nivel de producto (qué pasos de R5 §1.2) dentro de U-N8.0, llevar la glosa a la fila 0, y definir el subagente, o remitirlo por ID a N11, en su primer uso.

### H-ENM-B.11 · P2 · La guía 5 queda en tres tramos y no en dos
- **Ancla [E2]:** `DEV:L581`: «se puede partir en dos»; `DEV:L618`: «parte 1, el diseño; parte 2, las pruebas». ENM-B L180 dice «Cierre: U-N8.5», y el mermaid de L73 la pone después de la parte 2. En la tabla de L114, Specify (parte 1) usa «una skill de especificar (U-N8.5)», que llega después de las pruebas.
- **Impacto:** el texto reescribe la estructura que dictó quien pidió y deja una referencia hacia adelante. La alternativa que el propio texto declara (L45) cumple el dictado.
- **Dirección:** adoptar la alternativa declarada, U-N8.5 al final de la parte 1, o resolverlo junto con H-ENM-B.2.

### H-ENM-B.12 · P3 · Anclas y vocabulario menores
- **Ancla [E2]:**
  - Mapa-medio: el anexo B nombra «mapa-simple.bmp» en L616, L624 y L639 (23:28 en adelante). La pregunta a quien pidió de ENM-B L31 sobra, y «Rige el anexo B» contradice la lectura que se adopta.
  - L-1: se ancla en `DEV:L474`, que es [MC]; la respuesta de quien pidió está en `DEV:L81-L83` (carta 026, regla 7).
  - Valores «recomendado» y «fuera de la ruta mínima» (L193): no son marcas de la regla 7.
  - EJ-N8.15 se tipifica «contraejemplo parcial», pero el §8 lo usa como apoyo.
- **Dirección:** citar L616 y cerrar la pregunta, anclar L-1 en L81-L83, usar esencial, complementario u opcional, y tipificar EJ-N8.15 como puntual.

## 2. Anclas verificadas

| Ancla | Cómo | Resultado |
| --- | --- | --- |
| `DEV:L21`, `L34`, `L42`, `L63`, `L160`, `L341`, `L474`, `L646` | `awk` por línea | sostienen (L474 es [MC], H-12) |
| `DEV:L560`, `L565` (20:55, 21:03), `L618`, `L622` (23:28) | `awk` | sostienen |
| `ART:L186`, `L190`, `L262`, `L325`, `L330`, `L559`, `L600`, `L608`, `L619`, `L621`, `L624`, `L625`, `L628`, `L632`, `L833`, `L863`, `L949` | `sed -n` | sostienen las 17 |
| N8 L87 (§1.4), L422 (K19), §2 (V-AGI) | `sed -n` | sostienen |
| N7 L110 (Sprint Backlog: Goal, ítems y plan), EJ-N7.1, EJ-N7.6, EJ-N7.9 | `grep -n` | sostienen |
| T-N7.4.3 / `PC:L255` como «historia elegida» | `grep -n` | **no sostiene** (H-7) |
| `DOC-SDD:L32`, `L48`, `L56`; `MET:L30`, `L92-L96`, `L138-L140`; `MPS:L647-L656` | `sed -n` | sostienen |
| `GEN:L215-L216` | `sed -n 205,222p` | **no sostiene** (H-4) |
| `PC:L232`, `PA:L239` | `sed -n` | sostienen |
| Tesela `t10`, PMBOK y PRINCE2 | Read de la imagen | sostiene |
| Columna «Mapa-simple» = R5 §1.2 | `grep -c` | **no sostiene en 3 filas** (H-6) |
| `CURSO`: 10 citas literales; HTTP 200, 178.152 bytes, SHA `11a2cc6d` | `curl` + `grep -F` | las 10 existen; la del modo plan, **fuera de contexto** (H-5); el «hueco» (0 epic/backlog/sprint/scrum/SKILL.md) se reproduce |
| `CC-EXT`: 7 citas | `curl` + `grep -F` | sostienen |
| IDs nuevos (9) con 0 en `ART` y N8; `U-N1.0` con 10 en `ART` | `grep -c -F` | sostiene |
| `find GROUPs LAB IA -iname '*mapa-medio*'` | E1 | vacío; sostiene |
| Lab-Documentos `19fa5b9`; IA.Knowledge.Base `5ff3b68`; KB-MESA L265-L295; Rule §3.3-§3.4 L105-L147 | `git log -1`; `grep -n '^#'` | sostienen |
| Rutas «existentes»: `INPUTs/mapa-simple.bmp`, `MPS`, `MET`, `GEN`, `DOC-SDD`, `SDD-Guide/`, `Claude-Guide/` | `ls -la` | existen las 7 |

## 3. Lo que revisé y está bien

1. La evaluación de la propuesta [MC] del «hueco» (`DEV:L42`) se reproduce con el mismo SHA del curso. La precisión sobre la constitución y los subagentes es correcta.
2. Las tres equivalencias corregidas por V-AGI (Review, Sprint Backlog, historia) tienen apoyo en N7 L110 y en N8 §2, y la verificación como parte de Build está en `CURSO` («4 · Build Plan → Tasks → Implement → Verify»).
3. No hay datos reales en los ejemplos: EJ-N8.13 lleva la marca ILUSTRATIVO (L-2), y ningún ejemplo nuevo usa SigmaVial.

Sigue: aplicación · aplicador ENM-B
