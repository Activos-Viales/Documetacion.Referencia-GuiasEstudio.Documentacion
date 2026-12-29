Método: la columna del árbol (carta 032 §2.1, fase 1246)
Fecha-hora: 2026-12-09T10:5x-03:00
Quién: constructor de la lámina

# LG-05E 1.2: el árbol y de dónde sale cada parte

Clon de Spec Kit `v1.4.9` (`37ab63b`). `:n` es la línea del clon.

| Pieza | SK | Origen |
| --- | --- | --- |
| `tramos/` (ILUSTRATIVO) | 0 | `src/specify_cli/command_init.py`:384, 388 |
| `.claude/skills/`, `speckit-<comando>/SKILL.md` | 0 | `src/specify_cli/integrations/claude/__init__.py`:62, 65; `docs/integrations/claude.md`:22; `docs/upgrade.md`:106, 383; los 9 de `templates/commands/` |
| `.specify/`, `templates/` (las 5), `scripts/bash/` (los 6) | 0 | `src/specify_cli/shared_infra.py`:447, 488, 595; listas de `templates/` y `scripts/bash/` |
| `memory/`, `constitution.md` | 0, 1 | `command_init.py`:231; `templates/commands/constitution.md`:127; partes, `templates/constitution-template.md`:4-49 |
| `workflows/speckit/`, `workflow.yml` | 0 | `command_init.py`:878, 883; `workflows/speckit/workflow.yml`:7 |
| `init-options.json` | 0 | `src/specify_cli/_init_options.py`:9; `command_init.py`:913 |
| `specs/`, `001-alta-de-tramo/` (ILUSTRATIVO), `feature.json` | 2 | `templates/commands/specify.md`:68-112 |
| `spec.md` | 2, 3 | `specify.md`:101; partes, `templates/spec-template.md`:5-120; Clarifications, `templates/commands/clarify.md`:185-208 |
| `checklists/`, `requirements.md` | 2, 3, 5 | `specify.md`:150-180; `clarify.md`:210; `templates/commands/checklist.md`:140 |
| `<dominio>.md` | 5 | `checklist.md`:139-142; `templates/checklist-template.md`:27, 37 |
| `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/` | 4 | `templates/plan-template.md`:9-107 y 51-55; `templates/commands/plan.md`:64-153 |
| `tasks.md` | 6, 8, 9 | `plan-template.md`:56; `templates/commands/tasks.md`:83; partes, `templates/tasks-template.md`:18-244; `templates/commands/implement.md`:169; `templates/commands/converge.md`:82, 210 |
| `src/`, `tests/`, `Tramos.slnx` (ILUSTRATIVOS) | 8 | nombres y capas, `EJ-N1.11-Esqueleto.slnx` (guía 1); `implement.md`:149; `plan-template.md`:69; `tasks-template.md`:12 |
| `.gitignore` | 8 | `implement.md`:103 |
| Nota «Lo que no deja un archivo nuevo» | 7, 3, 9 | `templates/commands/analyze.md`:177; `converge.md`:73 |

**Decisiones:** la columna va a la derecha, de arriba abajo (lienzo de 3.400 px; el ciclo no cambió); el agente es Claude Code; la carta decía «Api» y el esqueleto dice `WebAPI`. Verificador: 16 controles en verde (LEEME).
