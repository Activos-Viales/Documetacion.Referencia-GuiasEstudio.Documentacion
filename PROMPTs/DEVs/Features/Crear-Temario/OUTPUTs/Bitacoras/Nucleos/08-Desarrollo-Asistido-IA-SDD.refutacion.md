| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N8 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice (`grep -n '^#'`); §3.2 y §3.3 (L265-L295). `Rule-Escalas-De-Juicio` §3.3 y §3.4 (L105-L147) |
| Lo que cargué de ellas | Cada hallazgo declara su clase de ancla y un `C` sólo funda una pregunta; una ausencia, sólo con E1 (§3.4, regla 2); lo heredado entra como `C` hasta que se abre; «comportamiento no es restricción». Niveles P0–P3 según `002` §4 |

# Refutación de N8 — Desarrollo asistido por IA con Spec-Driven Development

## Índice

1. [Alcance de la refutación](#1-alcance-de-la-refutación)
2. [Hallazgos](#2-hallazgos)
3. [Anclas verificadas](#3-anclas-verificadas)
4. [Lo que revisé y está bien](#4-lo-que-revisé-y-está-bien)

## 1. Alcance de la refutación

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/08-Desarrollo-Asistido-IA-SDD.md`, de 403 líneas, leído entero. Lo contrasté con el pedido (`001`), con `002` §1–§5, con el mapa (§0–§5, fila N8, K7 y K19), con N10 §3.2, §4 y §5 y con las fuentes. Los prefijos son los del mapa §0. Sin cómputo: usé sólo `ls`, `grep`, `sed`, `git log` y dos aperturas web.

## 2. Hallazgos

**H-N8.1 · P1 · E4 + E2: el foco C entero queda como «opcional».**
- **Qué dice el documento:** «las cuatro unidades van como **opcional**» (L153). Lo funda en `N10` §5.4, que mide el nivel sólo contra el Plan.
- **Qué contradice:** F5 es **requisito** del pedido y hace de C uno de los «tres focos principales» (`002` §1, F5; `001:L27`, `L34`). Un foco principal sin una sola unidad esencial deja la estructura de tres focos en el papel.
- **Lo que el propio N10 prevé:** «Un tema que no se puede ubicar en esta tabla va con "nivel: sin fuente" y lo decide la integración» (`N10` §5.4). C cae exactamente en ese caso: lo exige el pedido y el Plan no lo nombra.
- **Impacto:** la segunda instancia produce C como apéndice. Además, la condición de L156 vuelve esenciales tres unidades enteras de un golpe.
- **Dirección:** usar «nivel: sin fuente» en lugar de «opcional», y proponer a K-N8.1 un núcleo mínimo de C para la ruta C1 de la porción conducida: la spec de E1 y la verificación contra la spec. Es la solución más chica que cumple F5.

**H-N8.2 · P2 · E1: el comando de §1.2 no reproduce la salida que declara.**
- **Qué dice el documento:** `grep -i` de `IA|SDD|…` «sólo coincide» en el README, `00` y `04` (L57).
- **Qué da el comando:** `grep -i -c -E 'IA|SDD|spec-driven|asistid|copilot|claude|LLM|generativ'` coincide en los siete archivos: `01` → 86, `02` → 113, `05` → 101, porque `IA` sin `-w` aparece dentro de «historia» o «referencia».
- **Lo que sí sostiene la conclusión:** con `-w`, los conteos son README 10, `00` 1, `04` 5, y `01`, `02`, `03` y `05` 0. La conclusión es cierta; el E1 tal como está escrito, no.
- **Impacto:** H-N8.1 se apoya en este E1. Quien lo repita obtiene lo contrario.
- **Dirección:** declarar el comando exacto (`-w` para las siglas) y su salida real.

**H-N8.3 · P2 · E1: el ancla de la frontera «IA fuera de versión» apunta a otras líneas.**
- **Qué dice el documento:** «La idea la deja fuera de versión (R3 §4.6, `IDEA:L66-L67`)» (L81).
- **Qué hay en esas líneas:** `IDEA` es una carpeta, no un archivo. En `Idea-Inicial-Ejemplo-Integrador.md`, L66-L67 tratan de la cuadrilla y del relevador automático. La capa de IA está en L92: «Capacidades futuras, fuera de esta versión: una capa de IA…».
- **Origen:** heredado de R3 §4.6 sin abrirlo (Escalas §3.4, regla 4).
- **Dirección:** anclar en `IDEA/Idea-Inicial-Ejemplo-Integrador.md:L92`.

**H-N8.4 · P2 · E2: la independencia de las fuentes de los niveles está mal fundada.**
- **Cita invertida:** §10.2 dice «Böckeler, que cita `TEM07`», pero es al revés: `TEM07:L49-L52` cita a Böckeler («[Böckeler, 2025](99-Anexos/Referencias.md#ref-bockeler-2025)»).
- **SDDG no es independiente del curso:** su única referencia es «Three Levels of SDD — Panaversity Agent Factory» (`SDDG:L79`), así que SDDG y el curso del pedido forman una sola línea.
- **Contenido sin fuente primaria:** la tabla de decisión `SDDG:L55-L63` («Equipo de 2+ personas → Spec-Anchored») funda el desacuerdo 2 de §2 y T-N8.1.2. Su única fuente es esa página de panaversity, que nadie abrió.
- **Impacto:** se enseña como respaldado algo que tiene una sola fuente, no abierta. Choca con F19 y con R3 del protocolo (dos fuentes independientes).
- **Dirección:** corregir §10.2. Los tres niveles quedan con Böckeler más el curso. La tabla de decisión va rotulada «de SDDG, que remite a panaversity; SIN VERIFICAR».

**H-N8.5 · P2 · E3: tres preguntas identificadoras no identifican (F7; `N10` §3.2, condiciones 1 y 2).**
- **P3**, «¿Qué hay que entender del problema antes de decir qué construir?» (L137). En la ruta B del mismo proyecto, su respuesta correcta es «relevamiento»: la tarea 1 del Plan es «Relevamiento funcional y técnico del proceso actual» (`P:indexes/01_PLAN-CUERPO.md:L319`). Además, T-N8.2.2 no trae el «qué no es» de Research, que separaría a ese vecino.
- **P1**, «¿Por qué no alcanza con pedirle el código a un asistente?». Admite «revisión de código» o «pruebas» como respuesta: no discrimina a la especificación.
- **P9** (L143) carga dos conceptos, deriva y niveles. Una sola pregunta no identifica dos conceptos.
- **Dirección:**
  - reformular P3 y P1 como necesidades que sólo «Research» y «especificación» satisfacen, y agregar el «qué no es» de Research (no es el relevamiento de T1);
  - partir P9 en dos preguntas.

**H-N8.6 · P2 · E2: los temas no tienen la ficha de `N10` §5.2.**
- **Lo que pide la regla:** «Cada tema `T-<NÚCLEO>.k.j` … suma cuatro», entre ellos «la identificadora de cada concepto».
- **Lo que tiene el documento:** las preguntas, la metodología y los ejemplos están por unidad. T-N8.1.3 (ciclo), T-N8.3.3 (implementar con asistente) y T-N8.4.3 (revisión humana y firma) no tienen pregunta identificadora; T-N8.1.2 comparte P9 con T-N8.4.2.
- **Impacto:** la segunda instancia no puede convertir cada tema en documento con la plantilla de §4 sin rediseñarlo.
- **Dirección:** completar la ficha por tema, con su identificadora, dos preguntas guía, su metodología y su ejemplo.

**H-N8.7 · P2 · E2: los prerrequisitos no van por ID y §6 omite N6.**
- **Lo que pide la regla:** `N10` §5.1, «Prerrequisitos — Unidades de este núcleo o de otros, por ID».
- **Lo que tiene el documento:** «U-N7 de historias», «U-N1 de capas» (L162-L163), «de N5: pruebas unitarias» y «de N6: Git» (L244).
- **Los IDs existen:** U-N7.3 «Épicas… historias con criterios de aceptación» y U-N7.4 «De la historia a la tarea técnica» (`07-…:L163`, `L182`); U-N1.2 «La regla de dependencia» (`01-…:L121`).
- **§6 no acompaña:** declara como diferencia con el mapa sólo a N3 (L324). No nombra a N6, aunque U-N8.3 lo pide.
- **Dirección:** citar los IDs (los de N5 y N6, cuando salgan de la WF2b) y sumar N6 a §6 como diferencia declarada.

**H-N8.8 · P2 · E2: lo avanzado no está separado dentro de las unidades (F2).**
- **Qué entraría completo:** si K-N8.1 vuelve esenciales U-N8.2 a U-N8.4 (L156), entran enteras. Eso incluye la conformidad de contrato que obliga a «fallar el pipeline ante diferencias no aprobadas» (`DOC-SDD:L358`; requiere la CI de N6), las siete propiedades con RFC 2119 y la spec viva Spec-Anchored.
- **Lo que pide N10:** «un tema difícil y esencial se parte en más pasos» (`N10` §5.4).
- **Dirección:** marcar en cada tema qué es núcleo y qué es opcional bajo la condición. Como mínimo, la comparación OpenAPI en pipeline va como opcional.

**H-N8.9 · P3 · E2: hay cifras sin ancla en el propio documento.**
- **Cuáles:** «El equipo es de tres practicantes» (L102) y «el eje de las 60 y las 200 h» (L153).
- **Las fuentes existen:** R1 §2 (`P:indexes/00_MASTER-INDEX.md:L26-L29`, `L44-L48`), pero el documento no las cita. Como es autocontenido, la cifra tiene que llevar su ancla.
- **Dirección:** citarlas.

**H-N8.10 · P3 · E2: el objetivo de U-N8.3 contradice la objeción que la comisión registra.**
- **La objeción:** V-ACA objeta «que se enseñe atado a una herramienta propietaria» (§2).
- **El objetivo:** pide implementar «con un asistente en modo plan», que es un modo de Claude Code y de OpenCode (R6 §1.5). T-N8.3.3 cita `Shift+Tab`.
- **Lo que sigue abierto:** K-N8.2 deja sin respuesta si la PPS permite asistentes.
- **Dirección:** objetivo neutral respecto de la herramienta («con un asistente, en un modo que no escribe»). La herramienta concreta va como ejemplo, condicionada a K-N8.2.

## 3. Anclas verificadas

Aperturas del 2026-12-06. «OK» significa que la fuente dice lo que el documento afirma.

| # | Ancla del documento | Método | Resultado |
| --- | --- | --- | --- |
| 1 | `DOC-SDD:L32`, `L42`, `L48`, `L50`, `L54`, `L56` (definición y «qué no es») | `sed -n` | OK |
| 2 | `DOC-SDD:L90`, `L198`, `L342`, `L344`, `L356`, `L358`, `L362` | `sed -n` | OK |
| 3 | `DOC-SDD:L386` «la matriz… no tiene filas vacías» | `sed -n` | OK |
| 4 | `DOC-SDD:L368-L376`, `L392-L402` (preguntas y antipatrones) | `sed -n` | OK |
| 5 | `DOC-SDD:L522` «criterio propio» y frontmatter `vigente`/`ia-assisted` | `sed -n` | OK |
| 6 | `SDDG:L60`, `L65` | `sed -n` | OK; pero su fuente es panaversity (`L79`), H-N8.4 |
| 7 | `TEM07:L49-L52`, `L81`, `L273-L277`; `Referencias.md:L113`, `L131`, `L179`, `L181` | `sed -n` | OK; la dirección de la cita está invertida en §10.2 (H-N8.4) |
| 8 | `P:indexes/01_PLAN-CUERPO.md:L221`, `L229-L232`, `L338` | `sed -n` | OK |
| 9 | `P:indexes/02_PLAN-ANEXOS.md:L239` (terminado), `L280` (rama ≤ 8 h) | `sed -n` | OK |
| 10 | E1 de §1.2 (grep sobre `P:`) | `grep -c` con y sin `-w` | FALLA tal como está escrito (H-N8.2) |
| 11 | `IDEA:L66-L67` | `sed -n` sobre los tres archivos | FALLA: la IA está en L92 (H-N8.3) |
| 12 | `IA/SDD/IA.SDD/README.md:L5`, `L82`; @ `bac7e48` | `sed -n`; `git log -1` | OK |
| 13 | `ISDD:L196`, `L210-L220`, `L305`, `L347`, `L499-L510` | `sed -n` | OK |
| 14 | R6 §1.3-§1.5 y H1 (ciclo, artefactos, herramientas, citas) | lectura de R6 | OK |
| 15 | https://github.com/github/spec-kit | WebFetch | OK: comandos `/speckit-constitution`…`-converge`; «For clarification, checklists, and consistency analysis, see the SDD walkthrough.» |
| 16 | https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html | WebFetch | OK: «All SDD approaches and definitions I've found are spec-first, but not all strive to be spec-anchored or spec-as-source.»; «sledgehammer to crack a nut» |
| 17 | Ejemplos «existentes»: `DOC-SDD`, `SDDG`, `TEM07`, `…/Examples/MovilidadUrbana-Mini-Demo/` | `ls` | Existen (la demo tiene `contracts`, `docs`, `README.md`, `source.lock` y `verificar.sh`) |
| 18 | `LD/Guides/IA/IA-Model/Examples/` vacía | `ls -la` | OK: sólo `.` y `..`; el descarte está bien |

## 4. Lo que revisé y está bien

1. **K7.** La tabla de §7.1 coincide con Spec Kit abierto hoy (los comandos y la remisión de Clarify al walkthrough, marcada SIN VERIFICAR) y con Kiro según `TEM07:L273-L277`. La resolución declara su fuente por cada pieza.
2. **K19.** El multiagente queda fuera, con tres razones ancladas (`ISDD:L347`, `L499`; R6 §1.5; Böckeler, verificado). La salida «opcional si la integración lo quiere» está declarada.
3. **Marcas.** El ejemplo trabajado de U-N8.2 está rotulado ILUSTRATIVO, con huecos `<…>` en lugar de reglas inventadas. Los ejemplos A CONSTRUIR dicen qué demuestran. EJ-N8.3 cita la ejecución registrada en `TEM07:L189-L205`, como pide `N10` §6.2.

Sigue: aplicación · aplicador N8
