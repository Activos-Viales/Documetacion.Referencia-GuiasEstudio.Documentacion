Método: síntesis (carta 034 §1.6, fase 1250)
Fecha-hora: 2026-12-09T12:1x-03:00
Quién: síntesis

# Síntesis · lo que sobrevivió

Las claves son las de `Fuentes.md` y `Busquedas.md`, con URL, peso y lectura; todo, del 9/12/2026. **Inf.** = inferencia. Volví a cotejar 14 citas en el clon `v1.4.9` (14 de 14) y, en los textos bajados, las cifras de R-F03, el pasaje de Böckeler y la fecha de Asana.

## 1. Las cinco preguntas

**1 · El «estándar».** Se sostiene con fuente oficial: «Spec Kit, our new open sourced toolkit» (blog de GitHub, 2/9/2025, I1-F01); «MIT License / Copyright GitHub, Inc.», «maintained by GitHub staff and the community» (I1-F02). Precisiones: la historia oficial llama al período actual «Community stewardship» (R-F07) y un blog de Microsoft dice «created by Microsoft» (I2-F8). Nadie lo llama «standard» (clon, 13 páginas, R-B05 y R-B16); el boletín del proyecto recoge «reference implementation» (R-F07, promocional). No está en GitHub Docs (R-B01). **Inf.:** «estándar» es convención de la guía; las fuentes alcanzan para «referencia».

**2a · Coordinar.** Spec Kit da artefactos, no gestión: «sprint», «scrum», «product owner» y «per developer», 0 archivos (R-B17). Las fuentes reparten en tres niveles, sin elegir: la spec («One developer owns the spec», I2-F7), la historia («Developer A: User Story 1», I2-F1) y la tarea (extensión `github`: «provider-specific project management», I3-F1). El seguimiento va «in tasks.md or your project management system» (I2-F7). En el propio Spec Kit, «A separate SDD plan is not required for every issue» (I2-F3). Un estudio controlado de equipos no aparece en arXiv ni en Crossref; Scholar, ACM DL e IEEE Xplore no se consultaron directo (R-B13 a R-B15).

**2b · Relevar.** El ciclo parte de una idea ya traída: `specify` admite 3 marcas y `clarify` 5 preguntas, a quien conduce (I2-F2). `assess`, opcional, da «`go`, `needs-clarification`, or `kill`» (I2-F4). En Microsoft, «PMs become the owners of the spec» (I2-F9). Un relevamiento con usuarios hecho con Spec Kit no aparece (R-B11). **Inf.:** relevar es de personas y anterior a `/speckit.specify`; la entrada es el issue con problema, casos de uso y criterios.

**2c · Requerimiento nuevo.** «Distinguish a defect against agreed intent from a proposed change to that intent». La idea dudosa va a `assess`; el defecto, a `bug`, sin pasar por el ciclo; el cambio de intención, a una spec nueva o revisada según «the team's chosen persistence convention» («None is the default»). Lo chico: «A small change can stay in an issue and PR» (todo I3-F1). **Inf.:** issue → clasificar → (assess | bug | spec) → plan y tareas → PR. Quién decide que entra, no lo dice ninguna fuente.

**3 · PR e issues (GitHub Docs).**
- PR: de un propósito, sin cifra («Small, focused pull requests», I4-G01); `Closes #n` vale sólo contra la rama por defecto (I4-G04); rulesets y CODEOWNERS (I4-G08 a G10).
- Aprobar: GitHub pide contexto y seguridad (R-F01, R-F02); diseño, pruebas y legibilidad, sólo Google (I4-E06).
- Tamaño: con él cae la atención del revisor (I4-E04, I4-G26); no se sostiene que lo chico se fusione antes (I4-E03) ni que encuentre más defectos (I4-E02). Las cifras en líneas son de una empresa (I4-E05) y de un proveedor (R-F04).
- Issues y Projects: formularios, tipos, sub-issues, estados, iteraciones. Se asigna a una persona o a Copilot (I4-G18); quien lo asigna a Copilot no puede aprobar ese PR (I4-G06). Formularios, estados y Copilot están en vista previa.

**4 · La hipótesis.** Nadie la prescribe (R-B06): queda como **convención de la guía**.
- A favor: rama y dueño por spec (I3-F6); specs independientes (I3-F1, I3-F7). Una medición autopublicada (R-F03: 50 tickets, una spec por ticket, un ingeniero con su agente, control sin spec): Spec Kit fusionó 40 y el control 36, dentro de su ruido, a USD 3,33 contra 2,43; «A spec paid for itself on feature and data-pipeline tickets and did not pay for itself on bug-fix, refactor, or test-writing tickets». Límite: «One team ran the benchmark».
- Matices: lo oficial es tarea → issue; en una spec trabajan varios (I2-F1); partir en specs es el último recurso (I3-F1).
- En contra: «spec review became a new blocker»; «one agent could carry the same mistaken assumption from the spec into the code» (I3-F7); y Atlassian, parte interesada (I3-F10).
- Con qué: `taskstoissues` (oficial, opcional); spec → issue, sólo extensiones comunitarias (`project`, `linear`, `jira-sync`), que cuelgan tareas o fases y no historias (R-B18; `verified: False`, código sin leer).

**5 · Qué cambia:** §2 a §4.

## 2. Guía 5: lista para aplicar

**`TR5` 2.1 → 2.2**
1. **Apertura (§2) y T-N8.1.1:** en vez de «"estándar" es una convención», la línea: «"Estándar" quiere decir aquí la herramienta abierta (MIT) que GitHub publicó el 2/9/2025 y mantiene con su personal y la comunidad; no es una norma de un organismo ni un consenso de la industria» (I1-F01; I1-F02: `LICENSE`, `SUPPORT.md`). Sale el apoyo en `BB`: su frase, «the term “spec-driven development” isn’t very well defined yet», habla de SDD, no de «estándar» (I1-F03).
2. **T-N8.1.1, «no es cascada»:** citar la crítica («SDD reminds me of the Waterfall model», I1-F09) y la respuesta del autor («It's also not about waterfall planning», I1-F10). Que depende del tamaño de la spec va como inferencia.
3. **T-N8.0.3:** antes de elegir el paso, si el cambio lleva spec: «A small change can stay in an issue and PR» (I3-F1), y el dato de R-F03, rotulado autopublicado.
4. **T-N8.1.2:** fechar «spec-first only» (I1-F03, 10/2025) y el riesgo de conservar todo: «verbose, unmaintained and contradictory specs» (I1-F07).
5. **T-N8.4.3:** el costo de revisar («I'd rather review code than all these markdown files», I1-F03) y su mitigación («Customizing Spec Kit templates and instructions», I1-F05).
6. **T-N8.3.2:** una línea: las tareas pasan a issues con la extensión opcional `github`; remite a la guía de equipo.
7. **§9.1, punto 7:** `BB` ya se releyó entera (I1-F03), y `EQI` F6 y F10 (I2-F7, I2-F10); Asana es del 16/9/2026.
8. **Siglas, fuentes de §3 y control de cambios:** `IS` y la fila 2.2. La línea del equipo no cambia.

**LG-05E 1.2 → 1.3**
1. Los siete archivos de `.specify/` (carta 034 §2.1); «los 6» de `scripts/bash/` pasa a 7.
2. Nota «Lo que se parece y no es»: la línea de Böckeler sale y entra la de «estándar» (punto 1), abreviada.
3. Nota «Spec-first»: con su fecha (10/2025).

## 3. Semilla de la guía de equipo (1239)

Reemplaza los §2, §3, §5 y §7 de `NR/Guia-Equipo.semilla.md`; su §4 sigue valiendo. Las citas, por tema, en `Inv-2` a `Inv-4`.

**Tesis.** Spec Kit deja artefactos y GitHub pone la gestión: lo dicen las fuentes. «Una spec = un issue padre, una rama, un PR y un dueño con su agente» es convención de la guía, armada con piezas oficiales y sin probar con un equipo.

**Capítulos tentativos**
1. **Qué deja Spec Kit al equipo y qué no:** los tres niveles de reparto. «SDD debajo de Scrum», como hipótesis: sólo I2-F23, analista.
2. **Relevar:** el formulario de issue (problema, casos de uso, criterios), `assess`, quién escribe y quién valida la spec.
3. **El requerimiento nuevo:** clasificar; assess, bug o spec; cuándo no hace falta spec; qué specs se conservan.
4. **Repartir:** la convención, sus matices y sus contras; `taskstoissues`; las comunitarias, rotuladas.
5. **Issues y Projects:** formularios, tipos, etiquetas, sub-issues, estados, campos, iteraciones y asignación.
6. **El PR:** un propósito, plantilla, `Closes #n` y su límite, revisión, rulesets, CODEOWNERS y criterios para aprobar.
7. **Lo que cuesta y lo que no se sabe:** las tres críticas, los datos (Asana, sin control; R-F03) y las ausencias.
8. **Anexos:** formulario de issue, plantilla de PR, CODEOWNERS y un ruleset.

**Avisos.** Lo que está en vista previa se fecha. Sin probar: `Closes` al reapuntar un PR apilado y las extensiones comunitarias. Sin leer: R-F10; de R-F08 y R-F09, sólo el resumen.

## 4. Filas para la errata 2.1.3

Para su §1:

| Cambio | Origen |
| --- | --- |
| La guía 5 y la de equipo se referencian en Spec Kit y en GitHub Docs; Kiro y BMAD, contraste; nada de GitLab | Quien pidió, 9/12 10:3x; carta 034 |
| T-N8.1.1 y `ART` §3.2, línea C: «estándar» es la herramienta abierta que creó y mantiene GitHub, no una norma | Ídem; `IS/Sintesis.md` §2 |
| Guía de equipo: suma el PR y la gestión de issues sobre GitHub; la hipótesis entra como convención de la guía | Quien pidió, 9/12; `IS/Sintesis.md` §3 |

Para su §2:

| Dónde | Qué | Origen |
| --- | --- | --- |
| `RN8` §0 y T-N8.1.1; LG-05E | La frase de Böckeler es sobre «spec-driven development», no sobre «estándar» | I1-F03, cotejada |
| `EQI` F10 | Asana es del 16/9/2026 (`publishDateRaw`) | I2-F10, cotejada |

## 5. Para la presidencia

El título «SDD estándar de la industria» (ficha de `TR5`, LG-05E) y la línea de §2 («ni un consenso de la industria») se pisan. La lista no lo toca: es de quien pidió. Con fuente sería «SDD de referencia: Spec Kit».
