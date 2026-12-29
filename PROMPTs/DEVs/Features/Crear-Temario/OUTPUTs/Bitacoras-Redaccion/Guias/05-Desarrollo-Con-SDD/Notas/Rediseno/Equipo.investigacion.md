# El SDD en equipo: investigación (fase 1237, rol 2)

Páginas abiertas el 9/12/2026; citas literales. «Inferencia» es lo que deduzco yo.

## Respuesta corta

En buena parte sí: el ciclo de Spec Kit está escrito para una persona que conduce a un agente, una funcionalidad por vez. No trae backlog, orden entre funcionalidades, asignación ni sprints. Al equipo le da un soporte, no una gestión: los artefactos se versionan en el repo y se revisan antes de integrarse, la constitución es del equipo y las tareas salen agrupadas por historia para repartirlas. Relevar, priorizar y planificar queda afuera; las fuentes que hablan de equipos lo dejan en Scrum o en el gestor de tareas. La lectura de Mi-Claudia se sostiene, con tres correcciones (§5).

## 1. Fuentes

- Spec Kit, rama main, v1.4.9 del 8/12/2026, en https://github.com/github/spec-kit: F1 es `spec-driven.md` y F2 es `templates/tasks-template.md`.
- Spec Kit, documentación, en https://github.github.io/spec-kit/how-to/: F3 es `evolving-specs.html` y F4 es `existing-projects.html`.
- F5. GitHub Blog, D. Delimarsky, 2/9/2025: https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/
- F6. Microsoft Learn, curso sobre Spec Kit, unidad 10, actualizada el 3/7/2026: https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/10-scale-spec-driven-development-team-collaboration
- F7. B. Böckeler, 15/10/2025: https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- F8. Thoughtworks Radar, técnica SDD, nov. 2025, anillo Assess: https://www.thoughtworks.com/radar/techniques/spec-driven-development
- F9. Scrum.org, Y. Yeret, 9/6/2026: https://www.scrum.org/resources/blog/spec-driven-development-step-forward-or-back-product-development
- F10. Asana, experiencia de tres meses con un flujo propio: https://asana.com/inside-asana/spec-driven-development
- F11. Atlassian, guía de SDD en Jira, sin fecha, parte interesada: https://www.atlassian.com/software/jira/guides/agentic-engineering/spec-driven-development-jira

## 2. Las cuatro preguntas

**¿Es de una persona con su máquina?**
- A favor. F5: «Your primary role is to steer; the coding agent does the bulk of the writing.» F7: «it's presented as a given that a developer would do all this analysis»; lo grande y poco claro «would require more specialist product and requirements skills». F8: «when they produce PRDs or user stories, it's sometimes unclear who their intended user is».
- En contra. F1: «This is supportive of a team process, where team-reviewed specifications are expressed and versioned, created in branches, and merged.» F6: «its benefits multiply in team environments».
- Comprobación propia: «backlog», «sprint», «scrum» y «assign» no aparecen en `README.md`, F1 ni F2.

**¿Cómo coordina y gestiona las tareas?**
- F2: «Tasks are grouped by user story to enable independent implementation». La marca `[P]` señala lo que puede ir en paralelo. En «Parallel Team Strategy»: «Developer A: User Story 1», «Developer B: User Story 2».
- F6: una rama por spec, con revisión del equipo después de `spec.md` y de `plan.md`, y un PR al final. «Document task assignments explicitly in tasks.md or your project management system.»
- Matiz, F4: «Git initialization and feature branches are optional and are managed by the git extension.» F1 todavía dice que `/speckit.specify` crea la rama.

**¿Cómo releva requerimientos?**
- No los releva: parte de una idea que alguien ya trae. F1: «The workflow begins with an idea—often vague and incomplete.» Quién habla con el usuario no está dicho (F7).
- F9: «A Product Backlog does not need to contain detailed specs.» «Specs are like code. Team members should be responsible for specifying, planning, and building with their AI.»

**¿Cómo entra un requerimiento nuevo?**
- F3 separa el defecto del cambio de intención. Para el cambio: «Use /speckit.specify to create a new feature directory under specs/, or revise an existing spec.» Ningún comando del núcleo reconcilia solo los tres artefactos.
- F6: «If requirements change during development, update spec.md first, then regenerate or update plan.md and tasks.md accordingly.»
- Quién decide que entra y cuándo: no lo dicen las fuentes de Spec Kit que leí (`README.md`, F1 a F4). Inferencia: el PO, en el backlog.

## 3. Experiencias publicadas

- F10: Spec Kit y OpenSpec «neither became part of their regular workflow». A favor: «Specs made handoffs easier.» En contra: «On one infrastructure team, spec review became a new blocker before implementation.» Su regla: «For most small, local changes, a conversation or short plan is enough.»
- F7: «To be honest, I'd rather review code than all these markdown files.» «small work packages almost seem counter to the idea of SDD».
- F9, el riesgo: «mini-waterfall behavior: write a lot, hand it off».
- F12, Thoughtworks Radar, Spec Kit, abr. 2026, Assess: «Several of our teams are experimenting with spec-driven practices», sobre todo en código existente (cita por lector automático): https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit
- No encontré mediciones independientes en las búsquedas que hice, que no dejé registradas (falla: se repite en la 1239 con sus términos); las de F10 son propias.

## 4. Con Scrum

| Scrum | En SDD | Sustento |
|---|---|---|
| Elemento del backlog | Lleva intención y contexto; la spec detallada se escribe al tomarlo | F9 |
| Historia y criterios | `spec.md` trae historias con prioridad; `tasks.md` las agrupa | F2. Que sea la misma historia del backlog: inferencia |
| Tablero y asignación | `tasks.md` o el gestor | F6 |
| Rama y PR | Spec, plan y tareas viajan con el código | F1, F6; opcional según F4 |
| Definición de terminado | Constitución más criterios de la spec | Inferencia. F7 llama «definition of done» a las listas de control de cada paso, no a la constitución |
| Planificación, diaria, revisión, retrospectiva | Sin equivalente | Ausencia comprobada (§2) |

Posición contraria, F11: la spec va en el elemento de trabajo, porque «A repo file […] goes stale the moment the plan changes».

## 5. La hipótesis de Mi-Claudia

Se confirma: es un flujo por funcionalidad de una persona con su agente (F5, F7); la coordinación pasa por el repo (F1, F6); un requerimiento nuevo es una spec nueva o un cambio de la existente (F3). Correcciones:
1. «Scrum decide qué y cuándo; SDD, cómo» es inferencia. Sólo F9 lo trata, y agrega que la spec la escribe el equipo durante el sprint, no el PO antes.
2. La rama por funcionalidad es hoy una extensión opcional (F4).
3. El costo es la revisión, que puede frenar (F10, F7). Para lo chico no va el ciclo entero: Spec Kit separó el arreglo de errores en una extensión (`README.md`).

## 6. Sin verificar

- [SIN VERIFICAR] La fecha de F10 (sept. 2026 según el buscador; la página no la muestra).
- [SIN VERIFICAR] Que F5 no hable de equipos: lo informó el lector automático.
- No investigué Kiro ni BMAD (rol 1). La tabla de §4 no se probó con un equipo.
