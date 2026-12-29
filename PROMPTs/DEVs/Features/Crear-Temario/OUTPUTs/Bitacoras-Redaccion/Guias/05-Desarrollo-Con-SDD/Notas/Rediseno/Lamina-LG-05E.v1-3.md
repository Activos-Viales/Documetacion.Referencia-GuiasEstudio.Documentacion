Método: la nota de fuentes del árbol, puesta al día (carta 034 §2.1, fase 1251)
Fecha-hora: 2026-12-09T12:2x-03:00
Quién: ajustador

# LG-05E 1.3: el árbol y de dónde sale cada parte

Reemplaza, para el verificador (control 16f), a `Lamina-LG-05E.v1-2.md`, que queda como estaba. Las filas sin marca son las de la 1.2, sin cambio; las que dicen **1.3** son los siete archivos que `specify init` deja en `.specify/` y que faltaban (`Verificacion-3.md`). Clon de Spec Kit `v1.4.9` (`37ab63b`). `:n` es la línea del clon; abrí cada una el 9/12/2026.

| Pieza | SK | Origen |
| --- | --- | --- |
| `tramos/` (ILUSTRATIVO) | 0 | `src/specify_cli/command_init.py`:384, 388 |
| `.claude/skills/`, `speckit-<comando>/SKILL.md` | 0 | `src/specify_cli/integrations/claude/__init__.py`:62, 65; `docs/integrations/claude.md`:22; `docs/upgrade.md`:106, 383; los 9 de `templates/commands/` |
| `.specify/`, `templates/` (las 5), `scripts/bash/` (los 6 de la carpeta del clon; con `markdown_sections.py`, 7) | 0 | `src/specify_cli/shared_infra.py`:447, 488, 595; listas de `templates/` y `scripts/bash/` |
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
| **1.3** · `.constitution-template.json`, en `memory/` | 0 | `src/specify_cli/presets/_manager.py`:35, 141; `docs/presets/api.md`:292 |
| **1.3** · `markdown_sections.py`, en `scripts/bash/` | 0 | `src/specify_cli/shared_infra.py`:604 (init lo suma: no está en la carpeta del clon); `scripts/bash/common.sh`:642; `src/specify_cli/markdown_sections.py`:1 |
| **1.3** · `workflows/workflow-registry.json` | 0 | `src/specify_cli/workflows/catalog/_domain.py`:80; `command_init.py`:892 |
| **1.3** · `integrations/`, `claude.manifest.json`, `speckit.manifest.json` | 0 | `src/specify_cli/integrations/manifest.py`:148, 182; `tests/integrations/test_integration_claude.py`:229; `shared_infra.py`:124, 717 |
| **1.3** · `integration.json` | 0 | `src/specify_cli/integration_state.py`:13; `src/specify_cli/workflows/engine.py`:1480; `docs/upgrade.md`:132 |
| **1.3** · `.gitignore` de `.specify/` | 0 | `shared_infra.py`:712-721; `docs/overview/core.md`:91 |
| **1.3** · el inventario de init (control 16g) | 0 | `tests/integrations/test_integration_base_skills.py`:467-470 y 472-525 |

**El inventario.** `_expected_files` arma la lista que la prueba `test_complete_file_inventory_sh` compara con lo que deja `specify init --here --integration <key> --script sh` («Every file produced by specify init»): con `claude`, 21 archivos en `.specify/` y 9 skills, 30. El árbol 1.2 traía 14 y las 9; el 1.3, los 21 y las 9. `feature.json` no es de init (SK-2) y la `.gitignore` de la raíz es de SK-8: no entran en la cuenta.

**Límite.** No corrí `specify init`: el inventario es el que afirman las pruebas del proyecto, leídas, no ejecutadas.

**Decisiones de la 1.3:** los siete van uno por uno, sin agrupar, con `integrations/` como carpeta; las glosas nuevas, de un renglón, y los dos manifiestos sin glosa propia (la lleva su carpeta). El lienzo pasa de 7.649 a 7.763 px de alto; el ciclo no cambió.
