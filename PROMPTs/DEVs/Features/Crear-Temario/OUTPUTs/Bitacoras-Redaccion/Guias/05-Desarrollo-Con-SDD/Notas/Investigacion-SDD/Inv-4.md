# Inv-4 · GitHub: el PR y los issues (pregunta 3)

Fase 1250, 9/12/2026. Dos ángulos: la documentación oficial de GitHub (30 páginas y el repositorio de Spec Kit `v1.4.9`) y los estudios sobre tamaño y revisión. Citas literales, leídas ese día; URL, peso y cuánto se leyó de cada una, en `Fuentes.md` (prefijo I4-); las búsquedas, en `Busquedas.md`.

## 1. El PR

- **Tamaño.** GitHub pide PR chicos y de un solo propósito, sin cifra: «Small, focused pull requests are easier to review and safer to merge.» Si crece, partirlo en PR «that each serve one purpose» (G01). «Review quality also degrades as pull request size increases.» (G26). Para lo grande propone PR apilados: «each pull request targets the branch of the pull request below it» (G26, G27).
- **Plantilla.** `.github/pull_request_template.md`, en la rama por defecto (G02, G03). Sugiere pedir «A reference to a related issue», «A description of the changes proposed» y la mención de quien revisa (G02). Los formularios no valen para PR (G11).
- **Vínculo con el issue.** `Closes #10` en la descripción (o `fix`, `resolve`): al fusionar se cierra el issue. **Límite:** «The special keywords in a pull request description are interpreted only when the pull request targets the repository's *default* branch. If the pull request targets *any other branch*, then these keywords are ignored» (G04).
- **Revisión.** Tres decisiones: Comment, Approve («Signals that the changes are ready to merge») y Request changes (G05). «The **Request changes** option is purely informational and will not prevent merging unless a ruleset or classic branch protection rule is configured». «Pull request authors cannot approve their own pull requests.» (G06). Un borrador no se fusiona (G29).
- **Reglas de rama y rulesets.** Se puede exigir: PR obligatorio, N aprobaciones, descartar las aprobaciones viejas ante un push, aprobación de alguien distinto del último que hizo push, conversaciones resueltas y comprobaciones de estado (G07, G09). Rulesets y protección clásica conviven: «the most restrictive version of the rule applies» (G08).
- **CODEOWNERS.** «Code owners are automatically requested for review when someone opens a pull request that modifies code that they own.» (G10). Exigir su aprobación es opcional; alcanza la de «*any* of the code owners» (G09).

## 2. Los issues

- **Plantillas y formularios.** En `.github/ISSUE_TEMPLATE`. La plantilla `.md` guía; el formulario `.yml` da campos (G03) y fija `labels`, `projects`, `assignees` y `type`. «Issue forms are currently in public preview» (G11).
- **Etiquetas.** Por repositorio; diez por defecto (`bug`, `enhancement`…) (G12).
- **Sub-issues.** «break down larger pieces of work into tasks»; «up to 100 sub-issues per parent issue and … up to eight levels» (G13). Dependencias: «blocked by» y «blocking» (G17).
- **Tipos.** «The default types are task, bug, and feature.» (G14).
- **Estados** (vista previa pública): Backlog, Todo, In progress, In review, Done. Cambian solos: asignar una persona pasa a Todo; asignar «an agent, such as Copilot», a In progress; vincular un PR listo para revisar, a In review (G15).
- **Campos de issue.** Por defecto, Priority, Effort y Start date, entre otros (G16).

## 3. Projects

- No impone método: «Rather than enforcing a specific methodology, a project provides flexible features you can customize» (G19).
- Vistas de tabla, tablero y hoja de ruta; hasta 50 campos; el de iteración, «to plan work week-by-week» (G19, G21).
- De fábrica, al cerrar un issue o fusionar un PR, su estado pasa a **Done** (G22).
- **La frase que une issues y PR:** «Breaking a large issue into smaller issues makes the work more manageable and enables team members to work in parallel. It also leads to smaller pull requests, which are easier to review.» (G20).

## 4. La asignación, a una persona o al agente

- **Persona.** «Assignees clarify who is working on specific issues and pull requests.» (G18).
- **Agente.** «If you assign an issue to Copilot, Copilot will work autonomously on the issue, creating a pull request and, when it has finished, requesting that you review the pull request.» (G18). En vista previa pública (G24). Las páginas leídas lo llaman «Copilot cloud agent», no «coding agent».
- **Qué recibe:** «the issue title, description, any comments that currently exist, and any additional instructions you provide. After assigning the issue, Copilot will not be aware of … any further comments that are added to the issue.» Los cambios van como comentario en el PR (G24).
- **Límites:** «Copilot can only work on one branch at a time and can open one pull request per task»; un ruleset puede impedirle crear el PR (G25).
- **Quién aprueba:** «You will also not be able to approve a pull request that was raised by GitHub Copilot if it was you who assigned Copilot to the issue» (G06). Los rulesets suman por defecto una aprobación a los PR de Copilot sin persona atribuida (G09).

## 5. El repositorio de Spec Kit hace lo mismo

Plantilla de PR (Description, Testing, AI Disclosure; S01), CODEOWNERS (S02) y siete formularios de issue (S04). `CONTRIBUTING.md`: «one concern per pull request»; rama `<type>/<issue-number>-<short-slug>`; «Small fixes can use the normal issue, pull request, review, and test process.» (S03).

## 6. Estudios y guías sobre el tamaño y la revisión

| Fuente (peso) | Qué dice |
| --- | --- |
| E01, Google, 9 millones de cambios (2) | «about 90% modify fewer than 10 files»; «the median number of lines modified is 24». |
| E02, experimento, 28 personas (2), sólo el resumen | Partir el cambio da «fewer wrongly reported issues», pero «impacts neither understanding the change rationale nor the number of found defects». |
| E03, 845.316 PR (2), sólo el resumen | «pull request size and composition do not relate to time-to-merge». |
| E04, 330.343 PR, preprint (3), sólo el resumen | No lineal: unos diez archivos, el menor riesgo; «each additional modified file reduces the odds of receiving any review comment by about 8.7%». |
| E05, guía de Google (4) | «the right size for a CL is **one self-contained change**»; «100 lines is usually a reasonable size for a CL, and 1000 lines is usually too large». |
| E06, guía de Google (4) | Para aprobar: «reviewers should favor approving a CL once it is in a state where it definitely improves the overall code health …, even if the CL isn't perfect». |

**Se sostiene:** con el tamaño cae la atención del revisor (E04, G26; E01 apoya «the value of reviewing small changes»). **No se sostiene:** que lo chico se fusione antes (E03) ni que haga encontrar más defectos (E02). Un umbral en líneas sólo lo da una guía de empresa (E05). «200 a 400 líneas» (SmartBear, E07): [SIN VERIFICAR], no se halló el original.

## 7. Ausencias, con su evidencia

- **Cifra de tamaño en GitHub Docs.** En G01, G26 y G27 no aparece un máximo de líneas. Los únicos números son técnicos: 20.000 líneas y 300 archivos por diff (G28). Búsqueda I4-B13.
- **SDD en GitHub Docs.** Su buscador da 0 aciertos para `"spec-driven"` y `"spec kit"` (I4-B09 a B12; sólo inglés; no se buscó en github.blog). El vínculo del PR con la spec no sale de GitHub Docs.
- **Qué mirar para aprobar.** En G05, G06 y G30 está el mecanismo, no los criterios (I4-B14, búsqueda estrecha). El criterio citado es de Google (E06).

## 8. Inferencia, para la síntesis

1. La hipótesis se arma con piezas oficiales: la spec como issue padre, sus historias como sub-issues, un asignado (persona o Copilot) y un PR con `Closes #n`.
2. Tres avisos. `Closes` se ignora mientras el PR apunta a una rama que no es la por defecto (ramas de integración, capas altas de un apilado; no probé qué pasa al reapuntarlas). Quien asigna el issue a Copilot no puede aprobar ese PR: hace falta otra persona. Y Copilot no ve lo que se comenta en el issue después de asignarlo.
3. El tamaño se enseña por propósito («one purpose»), no por líneas.
4. Formularios, estados y asignación a Copilot están en vista previa: la guía los fecha.
