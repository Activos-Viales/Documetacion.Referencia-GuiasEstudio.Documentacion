Método: investigación con fuentes primarias (carta 028 §3.1, fase 1237)
Fecha-hora: 2026-12-09T09:33-03:00
Quién: investigador de Spec Kit

# Spec Kit y quién orquesta — investigación

## 0. Fuentes (abiertas el 2026-12-09)

- `SK` = https://github.com/github/spec-kit, clonado en la etiqueta `v1.4.9` (commit `37ab63b`, 2026-12-08). Sus `docs/` se publican en https://github.github.io/spec-kit/.
- `BM` = https://github.com/bmad-code-org/BMAD-METHOD, clonado en `v7.2.1` (commit `5b9138e`, 2026-12-06); publicado en https://docs.bmad-method.org/.
- `KI` = https://kiro.dev/docs/specs/ y `/docs/specs/feature-specs/` («Page updated: November 15, 2026»).
- `BB` = https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html (Birgitta Böckeler, 15/10/2025).
- `CURSO` = el de `ART` §0 («current as of June 2026»).
- `OC` = https://opencode.ai/docs/providers/ · `OS` = https://github.com/Fission-AI/OpenSpec (README; `2.3.0`).

`SK` y `BM`: lectura directa. Las citas de páginas web pasaron por el extractor de la herramienta: releerlas antes de imprimir.

## 1. Versión

Spec Kit **1.4.9**, etiqueta `v1.4.9`, del 2026-12-08 (`CHANGELOG.md`). Sale una cada pocos días: hay que fijarla. Pide Python 3.11+ y `uv`. Se instala con `uv tool install specify-cli` y se inicia con `specify init <proyecto> --integration <clave>` (`README.md`).

## 2. El ciclo (`docs/reference/agentic-sdd.md`, `templates/commands/`)

Orden documentado (`/speckit.x` o `/speckit-x`, según el agente): `constitution -> specify -> clarify -> plan -> checklist -> tasks -> analyze -> implement -> converge`. El mínimo del README son seis: constitution, specify, plan, tasks, implement y converge. «Create a constitution once per project and repeat the remaining steps for each feature.»

| id | Comando | Qué hace | Qué deja |
|---|---|---|---|
| SK-0 | `specify init` (terminal) | Prepara el repo para un agente | `.specify/` y los comandos o skills del agente |
| SK-1 | `/speckit.constitution` | «Establish or update project principles» | `.specify/memory/constitution.md` |
| SK-2 | `/speckit.specify` | La spec desde una descripción: «the **what** and **why** […] not the tech stack» | `specs/NNN-nombre/spec.md`, `checklists/requirements.md`; hasta 3 `[NEEDS CLARIFICATION]` |
| SK-3 | `/speckit.clarify` (opcional) | «Asks up to five targeted questions» y vuelca las respuestas | `spec.md` corregida |
| SK-4 | `/speckit.plan` | Recibe el stack; fase 0 investigación, fase 1 diseño | `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md` |
| SK-5 | `/speckit.checklist` (opcional) | «unit tests for your requirements»: revisa la spec, no el código | `checklists/*.md` |
| SK-6 | `/speckit.tasks` | Tareas por dependencia, con una fase por historia | `tasks.md` |
| SK-7 | `/speckit.analyze` (opcional) | Consistencia entre spec, plan y tasks; «read-only» | Un informe |
| SK-8 | `/speckit.implement` | Ejecuta `tasks.md` por fases | El código |
| SK-9 | `/speckit.converge` | Contrasta el código con spec, plan y tasks; «append-only» | «Converged», o tareas nuevas en `tasks.md` |

- La entrada es una funcionalidad: `/speckit-specify Build a photo organizer with albums grouped by date…` (`README.md`).
- **Clarify existe** («formerly `/quizme`»): cierra el SIN VERIFICAR de `ART` L241.
- **Converge es nuevo para el temario:** implement y converge se repiten hasta «Converged».

## 3. Las plantillas (`templates/`)

- **`spec-template.md`** trae escenarios de aceptación:
  - «User Scenarios & Testing *(mandatory)*»: historias con prioridad (P1, P2…), cada una con «Independent Test» y «Acceptance Scenarios» («**Given** […], **When** […], **Then** […]»); y «Edge Cases»;
  - «Requirements *(mandatory)*»: `FR-001…` («System MUST…») y «Key Entities»;
  - «Success Criteria *(mandatory)*»: `SC-001…`, medibles;
  - «Assumptions». No hay sección «fuera de alcance»: va como supuesto.
- **`plan-template.md`**: Summary, Technical Context (con **Testing**), **Constitution Check** y Project Structure.
- **`tasks-template.md`**: formato `[ID] [P?] [Story] Description`. «Tests are OPTIONAL - only include them if explicitly requested in the feature specification». Trae «Parallel Team Strategy»: un desarrollador por historia.

**Para la parte 2 (pruebas):** la spec da la base (Given/When/Then, «Independent Test», `SC-###`) y converge verifica contra ella. Las tareas de prueba hay que pedirlas en la spec o en la constitución. No hay un paso propio de E2E.

## 4. Agentes y modelo local

- 41 integraciones, más `generic` y `none` (`docs/integrations/index.md`), entre ellas GitHub Copilot, Claude Code, Codex CLI y opencode.
- Spec Kit no elige el modelo (lo pone el agente) ni habla de modelos locales.
- opencode documenta proveedores locales: Ollama, LM Studio y vLLM (`OC`).
- **SIN VERIFICAR** que el ciclo cierre con un modelo local chico. Spec Kit avisa: «Heavy reliance on advanced AI model capabilities» (`docs/how-to/sdd.md`). Hace falta una corrida propia antes de prometerlo en un ejemplo.

## 5. Proyectos existentes y cambios a una spec

- **Proyecto existente** (`docs/how-to/existing-projects.md`): se inicia con `specify init --here --force --integration <clave>`. La primera spec es un cambio acotado: «The new `spec.md` defines the change you intend to make, not a retroactive specification of every existing behavior».
- **Cambio de requisitos** (`docs/how-to/evolving-specs.md`): «Use `/speckit.specify` to create a new feature directory under `specs/`, or revise an existing spec». «Core has no dedicated command that automatically reconciles differences».
- **Después de la entrega** (`docs/how-to/persisting-specs.md`): qué se conserva lo decide el equipo; hay cuatro modelos y «None is the default».

## 6. Quién orquesta

| Herramienta | Quién orquesta | Fuente |
|---|---|---|
| **Spec Kit** | **La persona**: «Run these skills in your agent's chat, not your terminal, one at a time, reviewing each result before continuing». Un solo agente; cada paso es un prompt empaquetado como comando o skill. | `README.md` |
| Spec Kit, variante | **El CLI**: `specify workflow run speckit` corre specify, plan, tasks e implement «with review gates after specification and planning». | `docs/workflows/overview.md` |
| **Kiro** | **El producto**: «All specs follow a three-phase workflow». La persona revisa cada fase; las tareas las corre Kiro. | `KI` |
| **BMAD 7.2.1** | **La persona**, con un agente guía: `bmad` aconseja («ask "What's next?"») y la persona llama a cada especialista. | `BM`: `docs/start/`, `docs/agents/` |

**Corrección a la hipótesis de la carta §1.** En BMAD 7.2.1 no hay un agente orquestador que reparta el trabajo, ni agentes SM y QA:
- son `bmad` y seis especialistas: Mary (analista), John (PM), Sofia (PO), Sally (UX), Winston (arquitecto) y Amelia (dev);
- las pruebas E2E son una skill, `bmad-qa-generate-e2e-tests`;
- el orquestador es externo: `bmad-loop`, «Deterministic orchestrator for unattended epic builds»;
- la spec es el ticket: «the ticket that serves as the spec at each level».

## 7. Böckeler, el curso y el contraste

- **Niveles (`BB`):**
  - spec-first: «A well thought-out spec is written first, and then used in the AI-assisted development workflow for the task at hand»;
  - spec-anchored: «The spec is kept even after the task is complete»;
  - spec-as-source: «only the spec is edited by the human, the human never touches the code».
- `BB` ubica a Spec Kit como «spec-first only». Señala que el relevamiento queda en el desarrollador: «it's presented as a given that a developer would do all this analysis».
- `BB` quedó viejo en dos puntos: da el ciclo como «Constitution → Specify → Plan → Tasks» y dice que crea una rama por spec; hoy la rama es opcional, con la extensión `git` (`docs/how-to/existing-projects.md`).
- **`CURSO`:** constitución, Research, Specify, Clarify y Build. **No nombra a Spec Kit, Kiro ni BMAD.** Research es un paso propio; en Spec Kit es la fase 0 de plan.
- **Kiro (`KI`):** `requirements.md`, `design.md` y `tasks.md`. Requisitos en EARS: «WHEN [condition/event] THE SYSTEM SHALL [expected behavior]».
- **OpenSpec (`OS`):** cada cambio es una carpeta (`proposal.md`, `specs/`, `design.md`, `tasks.md`); al archivarlo actualiza las specs.

## 8. Lo que cambia para el temario

1. **Sostiene la carta §0.1:** el flujo documentado es una persona con su agente, por funcionalidad. La gestión queda fuera: «Creating GitHub issues is provider-specific project management, not part of the provider-neutral Spec-Driven Development lifecycle» (`extensions/github/README.md`).
2. **Para la guía aparte (§0.3):** esa extensión, opcional, pasa a issues las tareas, no las specs: `speckit.github.taskstoissues`.
3. La variante de BMAD del mapa se corrige (§6).
4. «Estándar» es una convención: `BB` dice que el término «isn't very well defined yet».
5. SIN VERIFICAR: la corrida con un modelo local; `steering` de Kiro (sólo por `BB`); el `bmad-orchestrator` de la 4.x (sólo por la búsqueda).
