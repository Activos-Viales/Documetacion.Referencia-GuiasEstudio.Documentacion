| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | relevador de fuentes externas (R6) |
| Corrige | — |

# R6 — Fuentes externas: SDD, Clean Architecture de Microsoft, Scrum Guide 2020 y documentación .NET

## Índice

0. Alcance y método
1. Spec-Driven Development según agentfactory.panaversity.org
2. Fuentes primarias de SDD que cita ese sitio
3. El «estándar de Microsoft» de la arquitectura Clean
4. Scrum Guide 2020 contra los conceptos del mapa-simple
5. URLs raíz de documentación oficial de Microsoft
6. Lo que revisé y está bien
7. Huecos y contradicciones detectadas

## 0. Alcance y método

- **Abreviatura.** `<EXP>` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales`.
- **Mandato.** `<EXP>/evidencia/008-carta-r6-fuentes-externas.md:L34-L62`.
- **Origen de los focos en el pedido:**
  - SDD: `<EXP>/evidencia/001-pedido-tool-prompt.md:L34`;
  - «del estandar de microsoft»: `:L29`;
  - la lectura tomada por la providencia: `<EXP>/actuaciones/002-providencia-contrato-de-entrada.md:L60`.
- **Consultas.** Se hicieron 23 de las 25 permitidas, todas el 2026-12-06: 4 búsquedas y 19 lecturas.
  - Las citas de learn.microsoft.com salen del texto completo devuelto.
  - Las demás son la copia literal que devolvió el extractor de WebFetch, sin cotejo contra el HTML (ver H7).
- **Conceptos del mapa-simple.** Se toman de la carta (`L48-L49`). No se leyeron las teselas.

## 1. Spec-Driven Development según agentfactory.panaversity.org

**Acceso.** La URL pedida respondió `307` hacia `agentfactory1.panaversity.org/docs/getting-started`, en el mismo dominio, y se leyó ese destino. No es un BLOQUEO, porque no se sustituyó la fuente.

**1.1 Ubicación.** El getting-started enlaza un único curso de SDD: «Spec-Driven Development», el Course 19 (`/docs/spec-driven-development-crash-course`). Hay tres cursos vecinos que no son de SDD y no se leyeron: Loop Engineering, From One-Off to Worker y Markdown In, HTML Out.

**1.2 Qué es.** Es un acuerdo previo sobre qué construir. En él la spec es la fuente de verdad y el código, un producto derivado. El curso la presenta como disciplina de pensamiento, también para no programadores.

**1.3 Ciclo.** Tiene una base, la constitución, y cuatro fases:
- **Research.** Entender antes de especificar.
- **Specify.** Escribir el qué y el porqué, nunca el cómo.
- **Clarify.** Entrevista en la que la IA pregunta. El curso la llama la fase de más valor y la más salteada.
- **Build.** Construir desde la spec, con plan y tareas, y verificar el resultado contra la spec.

El concepto 3 distingue además tres niveles: Spec-First, Spec-Anchored y Spec-as-Source. Del último advierte que tiene poca evidencia de campo.

**1.4 Artefactos.**
- **Constitución.** Son las reglas persistentes: `CLAUDE.md` o `AGENTS.md` en los agentes, las instrucciones del Project en claude.ai.
- **`spec.md`.** Sólo describe el comportamiento.
- **`plan.md`.** El enfoque técnico.
- **`tasks.md`.** La lista ordenada de tareas, que se pueden tildar.

**1.5 Herramientas.**
- **claude.ai** es el método principal. La spec va en un Artifact y la constitución en el Project.
- **Claude Code** guarda la spec en archivos del repositorio y usa el modo plan, de sólo lectura (`Shift+Tab`).
- **OpenCode** usa el modo Plan (`Tab`).
- **ChatGPT y Gemini**, por Canvas.
- El curso desaconseja usar el proceso completo para cambios triviales.

| URL | Fecha | Cita (≤25 palabras) | Sostiene |
| --- | --- | --- | --- |
| https://agentfactory1.panaversity.org/docs/getting-started | 2026-12-06 | «A 13-concept primer on agreeing what to build before you generate how it gets built.» | Qué es; enlace al curso |
| ídem | 2026-12-06 | «the same discipline run three ways, in claude.ai, Claude Code, and OpenCode» | Herramientas |
| https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course | 2026-12-06 | «one foundation (the constitution) and four phases (Research → Specify → Clarify → Build)» | Ciclo |
| ídem | 2026-12-06 | «the spec is the source of truth, and code is a build output.» | Principio |
| ídem | 2026-12-06 | «This is the highest-value, most-skipped step.» | Clarify |
| ídem | 2026-12-06 | «the technical approach for this spec, given our existing stack» · «an ordered, checkable task list» | `plan.md`, `tasks.md` |
| ídem | 2026-12-06 | «Spec-as-Source carries the strongest claim in the table and the least field evidence behind it.» | Niveles |
| ídem | 2026-12-06 | «`Shift+Tab` into plan mode puts Claude in read-only» | Aplicación en Claude Code |
| ídem | 2026-12-06 | «If you can write a clear brief for a capable colleague, you can write a spec.» | Audiencia |

## 2. Fuentes primarias de SDD que cita ese sitio

- **El curso no cita GitHub Spec Kit.** Ante la pregunta explícita, el extractor respondió que no nombra Spec Kit, Kiro, Tessl, Böckeler ni Fowler. La búsqueda acotada al sitio tampoco devolvió páginas suyas.
- **Enlaces externos del curso.** Son dos, y ninguno es una especificación primaria del método:
  - un estudio de Anthropic (16-06-2026), sobre pericia y éxito de las sesiones, que no habla de specs;
  - una nota de Thoughtworks de Valentina Servile (23-07-2026), que sí trata las specs.
- **Otra mención.** Dijkstra (1978), sin enlace.

| URL | Fecha | Cita (≤25 palabras) | Sostiene |
| --- | --- | --- | --- |
| https://www.anthropic.com/research/claude-code-expertise | 2026-12-06 | «The greater domain expertise a person brings to a session, the more work Claude does per instruction.» | Fuente citada; no es SDD |
| https://www.thoughtworks.com/insights/blog/programming-languages/should-still-design-code-humans | 2026-12-06 | «treating specs as the new lingua franca of software development» | Fuente citada; postura sobre specs |

## 3. El «estándar de Microsoft» de la arquitectura Clean

**3.1 Fuente.** Es «Common web application architectures», actualizado el 2026-12-04. Se trata del capítulo 5 del e-book «Architect Modern Web Applications with ASP.NET Core and Azure». No es una norma formal: el término es el nombre que usa «this e-book». Remite a Robert C. Martin (2012) y a Jeffrey Palermo (Onion). Los sinónimos que da son Hexagonal y Ports-and-Adapters.

**3.2 Dependencias.**
- Apuntan hacia el centro. Application Core no depende de otras capas.
- UI e Infrastructure dependen del Core, no necesariamente entre sí.
- La UI compila contra interfaces del Core. Las implementaciones se cablean por inyección de dependencias en la *composition root* (`Program.cs` o `Startup`).
- Excepción admitida: la UI puede referenciar a Infrastructure sólo para ese cableado.
- Contrapunto: en la N-Layer clásica (UI → BLL → DAL), probar la lógica exige una base de prueba.

**3.3 Tipos por capa (listas literales).**
- **Application Core:** Entities, Aggregates, Interfaces, Domain Services, Specifications, Custom Exceptions and Guard Clauses, Domain Events and Handlers; además, DTOs.
- **Infrastructure:** EF Core types (`DbContext`, `Migration`), Repositories, servicios como `FileLogger` o `SmtpNotifier`.
- **UI:** Controllers, Custom Filters, Custom Middleware, Views, ViewModels, Startup.

**3.4 Pruebas.** Las unitarias del Core son fáciles porque el Core no depende de Infrastructure. Las de integración ejercitan Infrastructure con sus dependencias externas (figura 5-11).

**3.5 Solución de referencia.**
- **eShopOnWeb.** Archivado el 13-01-2025, en ASP.NET Core 8.0.
  - Remite a `dotnet/eShop`; el soporte comunitario está en `NimblePros/eShopOnWeb`.
  - `src/`: ApplicationCore, BlazorAdmin, BlazorShared, Infrastructure, PublicApi, Web.
  - `tests/`: FunctionalTests, IntegrationTests, PublicApiIntegrationTests, UnitTests.
- **Plantilla de partida citada:** `ardalis/cleanarchitecture`.

| URL | Fecha | Cita (≤25 palabras) | Sostiene |
| --- | --- | --- | --- |
| https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures | 2026-12-06 | «This content is an excerpt from the eBook, Architect Modern Web Applications with ASP.NET Core and Azure» | Fuente oficial |
| ídem | 2026-12-06 | «infrastructure and implementation details depend on the Application Core.» | Dirección de dependencias |
| ídem | 2026-12-06 | «In this diagram, dependencies flow toward the innermost circle.» | Dirección de dependencias |
| ídem | 2026-12-06 | «Infrastructure should have a reference to the Application Core project.» | Capas |
| ídem | 2026-12-06 | «No direct instantiation of or static calls to the Infrastructure layer types should be allowed in the UI layer.» | Capa UI |
| ídem | 2026-12-06 | «Because the Application Core doesn't depend on Infrastructure, it's very easy to write automated unit tests for this layer.» | Pruebas |
| ídem | 2026-12-06 | «The eShopOnWeb reference application uses the Clean Architecture approach in organizing its code into projects.» | Referencia |
| https://github.com/dotnet-architecture/eShopOnWeb | 2026-12-06 | «This repository was archived by the owner on Jan 13, 2025. It is now read-only.» | Estado |
| https://github.com/dotnet-architecture/eShopOnWeb/tree/main/src y …/tests | 2026-12-06 | Listado de carpetas (ver §3.5) | Proyectos |

## 4. Scrum Guide 2020 contra los conceptos del mapa-simple

**4.1 Conceptos definidos por la guía.** La Scrum Guide de noviembre de 2020 define todos los conceptos del mapa:
- Product Goal;
- Product Backlog y su refinamiento;
- Sprint Planning, con tres temas: *Why*, *What* y *How*;
- Sprint Goal;
- Sprint Backlog, que reúne el Sprint Goal (el porqué), los ítems elegidos (el qué) y el plan (el cómo);
- Increment, ligado a la Definition of Done;
- Sprint Review;
- Sprint Retrospective.

**4.2 Conceptos que el mapa usa y la guía no define.** En el texto de la guía no aparecen «epic», «user story», «story» ni «milestone».
- **Épica:** Agile Alliance; el concepto lo introdujo Mike Cohn en 2004.
- **Historia de usuario:** Agile Alliance; nace en XP, con una primera descripción en 1998. La plantilla «As a… I want… so that» no está en esa página.
- **Hito:** SEBoK, con definiciones de PMI 2008 e IEEE 1998.

| URL | Fecha | Cita (≤25 palabras) | Sostiene |
| --- | --- | --- | --- |
| https://scrumguides.org/scrum-guide.html | 2026-12-06 | «The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against.» | Product Goal |
| ídem | 2026-12-06 | «The Product Backlog is an emergent, ordered list of what is needed to improve the product.» | Product Backlog |
| ídem | 2026-12-06 | «Product Backlog refinement is the act of breaking down and further defining Product Backlog items» | Refinamiento |
| ídem | 2026-12-06 | «Why is this Sprint valuable?» · «What can be Done this Sprint?» · «How will the chosen work get done?» | Tres temas |
| ídem | 2026-12-06 | «The Sprint Goal is the single objective for the Sprint.» | Sprint Goal |
| ídem | 2026-12-06 | «The Sprint Backlog is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what)» | Sprint Backlog |
| ídem | 2026-12-06 | «An Increment is a concrete stepping stone toward the Product Goal.» | Increment |
| ídem | 2026-12-06 | «The purpose of the Sprint Review is to inspect the outcome of the Sprint and determine future adaptations.» | Review |
| ídem | 2026-12-06 | «The purpose of the Sprint Retrospective is to plan ways to increase quality and effectiveness.» | Retrospective |
| https://agilealliance.org/glossary/epic/ | 2026-12-06 | «An epic is a large user story that cannot be delivered as defined within a single iteration» | Épica |
| https://agilealliance.org/glossary/user-stories/ | 2026-12-06 | «functional increments called "user stories."» | Historia de usuario |
| https://www.sebokwiki.org/wiki/Milestone_(glossary) | 2026-12-06 | «A significant point or event in the project.» (PMI 2008) · «A scheduled event used to measure progress.» (IEEE 1998) | Hito |

## 5. URLs raíz de documentación oficial de Microsoft

| URL | Fecha | Cita (≤25 palabras) | Sostiene |
| --- | --- | --- | --- |
| https://learn.microsoft.com/en-us/dotnet/core/testing/ | 2026-12-06 | «A *unit test* is a test that exercises individual software components or methods» · «The popular test frameworks are MSTest, NUnit, TUnit, and xUnit.net.» | Pruebas unitarias e integración (actualizada el 2026-11-06) |
| https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests | 2026-12-06 | «Integration tests evaluate an app's components on a broader level than unit tests.» Usa `WebApplicationFactory` y `TestServer` (`Microsoft.AspNetCore.Mvc.Testing`) | Integración en ASP.NET Core (actualizada el 2026-12-03) |
| https://learn.microsoft.com/en-us/aspnet/core/blazor/ | 2026-12-06 | «Blazor is a .NET frontend web framework that supports both server-side rendering and client interactivity in a single programming model» | Blazor (por omisión, aspnetcore-11.0) |
| https://learn.microsoft.com/en-us/dotnet/maui/what-is-maui | 2026-12-06 | «.NET Multi-platform App UI (.NET MAUI) is a cross-platform framework for creating native mobile and desktop apps with C# and XAML.» | MAUI: Android, iOS, macOS y Windows; APIs de GPS |
| https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/ | 2026-12-06 | «provides a way to incrementally update the database schema to keep it in sync with the application's data model» | Comandos `dotnet ef migrations add` y `dotnet ef database update` (actualizada el 2026-08-11) |

## 6. Lo que revisé y está bien

1. La lectura de «del estandar de microsoft» que tomó la providencia (`<EXP>/actuaciones/002-providencia-contrato-de-entrada.md:L60`) tiene fuente oficial con capas, dependencias y solución de referencia (§3).
2. Los diez conceptos Scrum del mapa que lista la carta están definidos en la Scrum Guide 2020 (§4.1).
3. El sitio que cita el pedido responde y tiene un curso propio de SDD, con ciclo, artefactos y herramientas explícitos (§1).

## 7. Huecos y contradicciones detectadas

- **H1. El sitio no cita fuente primaria.** Usa `spec.md`, `plan.md`, `tasks.md` y una constitución sin nombrar ninguna fuente primaria.
  - **Observación** (fuente que el sitio no cita, consultada el 2026-12-06): https://github.com/github/spec-kit define SDD como «Define what to build and why, then turn the specification into a plan, tasks, and working code.»
  - Sus comandos son `/speckit-constitution`, `-specify`, `-plan`, `-tasks`, `-implement` y `-converge`. Según el extractor, no incluye un paso Clarify, que el curso sí tiene.
- **H2. «spec → plan → tasks» no es el ciclo del sitio pedido.** El ciclo de panaversity tiene cuatro fases, y `plan`/`tasks` van dentro de Build. La comisión decide si el temario complementa el sitio con Spec Kit.
- **H3. El sitio redirige (307) a otro host.** Hay que citarlo con fecha.
- **H4. eShopOnWeb está archivado desde 2025, en .NET 8.** El e-book lo sigue citando. Queda SIN VERIFICAR qué arquitectura usa `dotnet/eShop`.
- **H5. El «estándar» es el nombre adoptado por un e-book, no una norma formal.**
- **H6. Épica, historia de usuario e hito vienen de fuentes ajenas a la guía.** Para épica e historia de usuario hay una sola fuente abierta por término.
  - Un resultado de búsqueda (mountaingoatsoftware.com) indica que Jira usa «epic» como agrupador de historias, no como historia grande. No se abrió: SIN VERIFICAR.
  - La fórmula del PMI Lexicon («…in a project, program, or portfolio») sólo se vio en resultados de búsqueda: SIN VERIFICAR.
- **H7. Las citas fuera de learn.microsoft.com no se cotejaron contra el HTML crudo.** Prueba de una variable: volver a leer cada URL pidiendo sólo la oración citada.
- **H8. Versiones dispares.** Blazor se documenta por omisión en aspnetcore-11.0 y eShopOnWeb está en .NET 8. La comisión debe fijar la versión de referencia.

Sigue: segmentación en núcleos · segmentador
