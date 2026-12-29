# Inv-2 · El equipo: coordinar y relevar (preguntas 2a y 2b)

Fase 1250, 9/12/2026. Ángulos: la herramienta (clon `v1.4.9`), el equipo, las empresas y lo académico. Las fuentes son `I2-Fn` (`Fuentes.md`) y las búsquedas `I2-Bn` (`Busquedas.md`); todo se leyó hoy, y `Fuentes.md` dice qué se leyó entero (I2-F7, F8 y F10) y qué en parte (de I2-F12 a F17, sólo el resumen). «Inferencia» es mía.

## 1. Respuesta corta

- **2a.** Spec Kit da al equipo artefactos para repartir, no una gestión: dentro de una spec la unidad que se reparte es la **historia de usuario**; entre specs, la rama y el PR. Quién toma qué, en qué orden y cuándo queda en el gestor del equipo. El propio equipo de Spec Kit lo lleva con Issues, y no hace una spec por cada issue.
- **2b.** El ciclo parte de una idea que alguien ya trae. El relevamiento con los interesados queda fuera del núcleo: las preguntas del agente van a quien lo conduce. Las empresas que lo cuentan ponen a producto a escribir o a validar la spec junto con desarrollo.

## 2. 2a · Repartir y seguir el trabajo

**Lo que dicen las fuentes**
- Plantilla de tareas (I2-F1): «Tasks are grouped by user story to enable independent implementation and testing of each story.» En «Parallel Team Strategy»: «Developer A: User Story 1», «Developer B: User Story 2».
- Microsoft Learn (I2-F7): «Create a dedicated feature branch for each specification.» «Document task assignments explicitly in tasks.md or your project management system.» «One developer owns the spec and is responsible for keeping it accurate. Multiple developers might implement different aspects».
- Cómo se desarrolla Spec Kit (I2-F3): el pedido entra por un formulario de issue, que nace con `needs-triage`; «maintainers decide whether to initiate assessment». «A separate SDD plan is not required for every issue.» «Generated `specs/` artifacts are normally gitignored».
- Tareas a issues (I2-F6): «feat!: remove taskstoissues from core (#5053)»; hoy es la extensión incluida `github`: «create GitHub issues from a feature's task list».
- Partir en varias specs (I2-F5): «Use it **only when the lighter options there are insufficient**». El motivo es el contexto del modelo, no el reparto entre personas. Microsoft Digital (I2-F9): «breaking large requirements into multiple specs becomes a key practice».
- InfoQ (I2-F22): «it does not make sense for a single developer to go through the entire process alone»; sobre Jira y Azure DevOps, «current SDD tools don't integrate with these systems».
- Scrum.org (I2-F23): «The Product Backlog should carry intent and context.» Quien toma el elemento «specifies, plans, and builds in collaboration with AI»; «It may involve one person and one agent.» En contra, Atlassian (I2-F25, parte interesada): un archivo del repo «goes stale the moment the plan changes».
- Dynata, con Kiro (I2-F21): «each developer took responsibility for specific tasks».
- Repos públicos (I2-F11): los dueños y los tres que más aportan «account for 90% of the 13,640 spec commits».

**Inferencia.** Hay tres niveles de reparto, y las fuentes no eligen uno: la spec entera (un dueño), la historia dentro de la spec (plantilla) y la tarea (Microsoft Learn, Dynata). El seguimiento no está en Spec Kit: va en `tasks.md` o en Issues.

## 3. 2b · Relevar antes de la spec

**Lo que dicen las fuentes**
- Spec Kit (I2-F2): `specify` admite «Maximum 3 [NEEDS CLARIFICATION] markers total» y pide una spec «Written for business stakeholders, not developers.» `clarify` hace «up to 5 highly targeted clarification questions».
- La extensión `assess`, incluida y opcional (I2-F4): «intake → research → define → shape → decide», con un veredicto «`go`, `needs-clarification`, or `kill`»; admite «a URL, ticket, or codebase pointer».
- En el propio Spec Kit (I2-F3): «Contributors can record early requirements in the same feature issue through its problem statement, use cases, and acceptance criteria»; «it does not have to become an SDD `spec.md`».
- Microsoft Digital (I2-F9): «our developers and PMs begin by creating specifications»; «PMs become the owners of the spec».
- Dynata (I2-F21), día 1 de un taller de tres: la IA leyó «Jira epics, Confluence pages, design documents, and the existing code base»; «All stakeholders reviewed and validated the output together.»
- Kiro, contraste (I2-F18): importa requerimientos de «JIRA, Confluence, or Word documents».
- IEEE RE 2025, 18 entrevistas (I2-F13): «requirements, as typically documented, are too abstract for direct input into LLMs»; «fundamental RE work is still necessary».
- I2-F11: «Drafting a spec with an agent helped some practitioners clarify their intent»; «no participant described tooling that presents design alternatives or records rejected designs».
- Manning, cap. 4 (I2-F24), cuatro patrones: «engineer as scribe, passing the baton from one role to the next, mob authoring the specification» y el contexto permanente de cada rol.
**Inferencia.** Relevar sigue siendo trabajo de personas, anterior a `/speckit.specify`. El issue con problema, casos de uso y criterios es el punto de entrada que usa el mantenedor de la herramienta.

## 4. Experiencias con datos

| Quién | Dato | Límite |
|---|---|---|
| Asana, flujo propio, 16/9/2026 (I2-F10) | 7 ingenieros y 524 PR: «Pull requests per week rose 38%»; reversiones 1,2 % contra 1,66 %; ~150 migraciones, una por ticket, «91% of the migrations needed no revision» | «These comparisons weren't controlled». Spec Kit y OpenSpec: «neither became part of their regular workflow». «spec review became a new blocker» |
| Microsoft, Spec Kit (I2-F8) | «reduced onboarding time from 2–3 weeks to a few days» | Proveedor, sin método |
| AWS Bedrock, Kiro (I2-F20) | 6 ingenieros sénior, 76 días, contra «30 engineers, 12 to 18 months» | Proveedor. «No sprint ceremonies» |
| Dynata, Kiro (I2-F21) | de «3–4 sprints» a «approximately one sprint's worth of time» | Blog del proveedor |
| Un caso (I2-F15) | 1 ingeniero y 4 agentes: lo de 4 personas «in half the planned time» | Preprint; sólo el resumen |

## 5. Lo académico

- **Con pares**, ESEM 2026 (I2-F12): 88.052 PR de 119 repos; «None of the five hypotheses are supported.» Pero mide referencias a issues, no specs: «SDD tool adoption itself remains untested».
- **Preprint**, arXiv 2608.25202 (I2-F11), 21 entrevistas y 266 repos: «team benefits may depend on SDD becoming a shared process»; «you need the whole team to switch» (P21); «In developer-only teams, the benefit was modest».
- **Preprint conceptual**, arXiv 2609.00252 (I2-F14): «peer-reviewed evidence […] not yet established».

## 6. Ausencias, con su evidencia

1. En el núcleo de `v1.4.9` (`README.md`, `spec-driven.md`, `templates/`, `docs/quickstart.md`, `docs/overview/`), «backlog», «sprint», «scrum», «interview», «elicit» y «product owner» dan 0 apariciones (I2-B10). «assign» aparece 4 veces, ninguna para personas.
2. Una medición controlada de equipos con la salida de una herramienta SDD: en las fuentes leídas no aparece (I2-B3, I2-B6). I2-F11: «A team that measured SDD could not show that SDD improved the code».
3. Una fuente que prescriba una spec por desarrollador: no aparece en I2-B1, I2-B7 ni I2-B8. Lo más cercano es el dueño por spec con varios que implementan (I2-F7).
4. Un relevamiento con usuarios finales hecho con Spec Kit: no aparece en I2-B2, I2-B4 ni I2-B8.
5. No busqué en Google Scholar, ACM DL ni IEEE Xplore de forma directa, y no abrí lo de pago. Queda para el refutador.

## 7. Correcciones a los insumos de `NR`

1. Partir en specs chicas está en Inside Track (I2-F9), no en el blog del 10/6 (I2-F8).
2. arXiv 2602.00180 es una guía de practicante de D. B. Piskala; el estudio de equipos es el 2608.25202.
3. La fecha de Asana es el 16/9/2026, por los metadatos de la página.
4. Asana escribió specs independientes «so one person could use the workflow without asking the whole team to adopt it»: es adopción, no asignación.
5. Para Inv-1: I2-F8 dice de Spec Kit «created by Microsoft».
