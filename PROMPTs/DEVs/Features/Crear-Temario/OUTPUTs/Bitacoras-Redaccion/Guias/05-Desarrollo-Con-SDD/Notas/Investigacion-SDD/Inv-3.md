# Inv-3 · El requerimiento nuevo (2c) y la hipótesis (4)

Fase 1250, 9/12/2026. Ángulos: (A) Spec Kit, clon `v1.4.9` leído directo; (B) GitHub Docs; (C) equipos y contraste (Microsoft Learn, Asana, Kiro); (D) críticas. Páginas bajadas y leídas como texto, sin resumidor. Claves en `Fuentes.md` (dice cuáles leí enteras); búsquedas en `Busquedas.md`.

## 1. Respuesta corta

- **2c.** Un requerimiento nuevo se clasifica primero: idea a evaluar, defecto o cambio de intención. Sólo el cambio de intención pasa por la spec; que sea nueva o modificada lo fija una convención que elige el equipo, sin valor por defecto. Lo chico queda en el issue y el PR.
- **4.** La hipótesis se sostiene como «una spec, una rama, un PR, un dueño». No tal cual en «un issue» ni en «un desarrollador»: Spec Kit pasa a issues las tareas, no la spec, y en una spec pueden trabajar varios. Ninguna fuente leída la enuncia así.

## 2. Pregunta 2c: cómo entra un requerimiento nuevo

**Dicen las fuentes**
- Clasificar primero (I3-F1, `evolving-specs.md`): «Distinguish a defect against agreed intent from a proposed change to that intent.»
- La idea dudosa va a la extensión opcional `assess`, que da «an evidence-backed `go`, `needs-clarification`, or `kill` decision, not an implementation» (I3-F1, `assessment.md`).
- El defecto va a la extensión opcional `bug`: «You do not need to run the SDD feature workflow first» (I3-F1, `bugfix.md`).
- El cambio de intención va a la spec: «Use `/speckit.specify` to create a new feature directory under `specs/`, or revise an existing spec», y después plan, tareas y `/speckit.analyze`. «Core has no dedicated command that automatically reconciles differences».
- Nueva o modificada: «Follow the team's chosen persistence convention when deciding whether to create a new feature directory or revise retained artifacts.» En *flow-forward*, «the team creates a new feature directory instead of mutating the existing `spec.md`»; en *flow-back* se edita. «None is the default» (I3-F1, `persisting-specs.md`).
- No todo cambio merece spec. Spec Kit sobre sí mismo: «A small change can stay in an issue and PR» (I3-F1, `agentic-sdlc.md`). Asana coincide (I3-F7).
- En el proyecto Spec Kit el requerimiento nace como issue con formulario: «The resulting issue starts with `needs-triage`», y «maintainers decide whether to initiate assessment» (I3-F1).
- Cambio con el trabajo en curso: «update spec.md first, then regenerate or update plan.md and tasks.md accordingly» (I3-F6). Si el issue ya está asignado al agente: «Copilot will not be aware of […] any further comments that are added to the issue […] add this as a comment in the pull request» (I3-F3).

**Inferencia.** Que en un equipo decida el PO. El orden: issue → clasificar → (assess | bug | spec) → plan y tareas → PR.

## 3. Pregunta 4: una spec, un issue, un desarrollador con su agente

**A favor**
- Rama y PR por spec: «Create a dedicated feature branch for each specification»; «One developer owns the spec» (I3-F6).
- Specs independientes en paralelo. Spec Kit: «Each slice is a complete, independent Spec Kit feature»; en paralelo, «use separate worktrees» (I3-F1, `spec-of-specs.md`). Kiro: «Collaborate with team members on different features simultaneously» (I3-F8).
- Asana: «Engineers also wrote independent specs for parts of a larger effort, so one person could use the workflow without asking the whole team to adopt it» (I3-F7).
- El issue se asigna a una persona o al agente: «Assignees clarify who is working on specific issues» (I3-F2); «Copilot will start working on the task, raise a pull request, then request a review from you» (I3-F3).

**Matices**
- La granularidad oficial es tarea → issue, no spec → issue. La extensión `github`, incluida y opcional, «turns a feature's `tasks.md` into dependency-ordered GitHub issues», y avisa: «Creating GitHub issues is provider-specific project management, not part of the provider-neutral Spec-Driven Development lifecycle» (I3-F1).
- Una spec, varios desarrolladores: «Developer A: User Story 1 / Developer B: User Story 2» (I3-F1, `tasks-template.md`); «Multiple developers might implement different aspects, but ownership prevents diffusion of responsibility» (I3-F6). Lo que hay es un dueño por spec, no un único desarrollador.
- Spec Kit parte en specs por el contexto del modelo, no por personas, y como último recurso: «It adds the most overhead» (I3-F1, `complex-features.md`).
- Al agente, tareas acotadas. GitHub aconseja quedarse con «Complex and broadly scoped tasks» y «Ambiguous tasks», y «think of the issue you assign to Copilot as a prompt» (I3-F5). En Asana la unidad del agente fue la tarea: «Each migration became an Asana ticket for a cloud agent» (≈150 migraciones; «91% […] needed no revision after review», dato propio) (I3-F7).
- Un issue admite «up to 10 assignees» (I3-F2): el uno a uno es convención, no límite.

**En contra**
- La spec en el elemento de trabajo, no en el repo: «A repo file […] goes stale the moment the plan changes» (I3-F10; Atlassian, parte interesada).
- «small work packages almost seem counter to the idea of SDD»; «I'd rather review code than all these markdown files» (I3-F11).
- La revisión frena: «On one infrastructure team, spec review became a new blocker before implementation» (I3-F7).
- Uno solo con su agente arrastra su error: «one agent could carry the same mistaken assumption from the spec into the code» (I3-F7).
- Las specs en paralelo chocan en la numeración: «when you are working in a team […] their number will naturally conflict» (I3-F12, 23/9/2025). Hoy la extensión `git` numera «sequential […] or timestamp» (I3-F1); que eso lo resuelva es inferencia.

## 4. Con qué se hace

| Paso | Herramienta | Estado |
|---|---|---|
| Tareas → issues | `speckit.github.taskstoissues`; pide el servidor MCP de GitHub | Oficial, opcional (I3-F1) |
| Spec → issue padre | Sólo comunitarias: `project` («create a parent feature issue […] one native sub-issue per task», en Projects v2); `linear` («one issue per spec, a sub-issue per task phase») | [SIN VERIFICAR]: leí el catálogo, no el código. GitHub no las respalda: «do **not review, audit, endorse, or support**» |
| Issue → spec | Comunitarias `github-issues`, `issue`, `ghp` | Ídem |
| Asignar a una persona | Assignees | Oficial (I3-F2) |
| Asignar al agente | Copilot en Assignees («Copilot cloud agent») | Oficial; «This feature is in public preview and subject to change» (I3-F3) |
| Kiro (contraste) | Una carpeta por spec; al cambiar requisitos, «Sync Files» crea las tareas | I3-F8. Partir una spec entre personas: sólo un blog personal (I3-F9) |

## 5. Ausencias, con su evidencia

- **«Una spec, un issue, un desarrollador», con esas palabras: en las fuentes leídas no aparece.** Busqué con I3-B2, I3-B4 e I3-B6, y con `grep` en el clon («one spec», «per developer», «spec per»): nada pertinente (I3-L3).
- **Asignar una spec o un issue a una persona o al agente, en la documentación de Spec Kit: no aparece.** «assign» sale en 9 archivos, ninguno con ese sentido; «cloud agent» y «sprint», en 0 (I3-L3).
- **Un comando oficial spec → issue: no aparece** en el núcleo ni en `extensions/` (I3-L5).
- **Una medición independiente de «una spec por persona»: no la encontré.**

## 6. Para la síntesis (inferencia, sin probar con un equipo)

**Una spec = una rama, un PR y un issue padre con un dueño**; las tareas pasan a issues sólo si se reparten; **no todo issue lleva spec**; el agente recibe tareas acotadas; y la spec y el PR los revisa otra persona.

## 7. Sin verificar y avisos

- [SIN VERIFICAR] La fecha de I3-F7; las extensiones comunitarias; el resto de la discusión 497 (leí la pregunta y la primera respuesta).
- En el blog de Microsoft del 10/6/2026 (I3-F14), leído por secciones, no encontré «partir en varias specs chicas» (grep de «small», «large», «break», «multiple spec»).
- Para Inv-1 y el refutador: ese blog dice de Spec Kit «An open-source tools, created by Microsoft», distinto de «lo creó GitHub».
