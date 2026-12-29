| Campo | Valor |
| --- | --- |
| Tipo | trazado |
| Fecha | 2026-12-09 |
| Pieza | G8 · Guía 8 · SDD en equipo (núcleo N14), «la adaptación» |
| Fase | 1239 (G8-a); carta `EXP2/evidencia/038-carta-guia-sdd-en-equipo.md` §3.1, con sus «Decisiones de la presidencia» («decisión n», en lo que sigue) |
| Temario que traza | Ninguno de `ART`: es alcance nuevo (carta 028 §0.2). Traza `IS/Sintesis.md` §3 y los pedidos de la carta 038 §0. Los ids N14 son propuesta, hasta el OK de quien pidió |
| Fuentes leídas | La carta 038 y lo que cita de las 012, 019, 026, 028 y 034. Enteras: `IS/Sintesis.md`, `Inv-2.md` a `Inv-4.md`, `Refutacion.md` y la semilla de `NR`. De `IS/Fuentes.md` e `IS/Busquedas.md`, las filas citadas. `TR5` 2.2. De los trazados de las guías 3 y 4 y del Entorno, las unidades de §4. `ART` §0, §2, §4.3 y la tabla de T-N8.0.2; `PL` §3; `PLAN` §5; el «Molde» de la LG-05E |
| Investigación propia | La del dominio es la de `IS` (fase 1250): no se rehízo. Para §5 abrí el 9/12/2026 cinco páginas de GitHub Docs (GE-F01 a GE-F05, sumadas a `IS/Fuentes.md` e `IS/Busquedas.md`) y releí I4-G02. No abrí el clon de Spec Kit: sus citas son de segunda mano, por las notas de `IS`, que su refutador cotejó (R-B20) |

# Trazado de la guía 8 · SDD en equipo

Raíz y siglas: las de las cartas 019, 028 §2 y 034. `GE` = `BR/Guias/08-SDD-En-Equipo/`; `LGE` = `LAM/LG-08-SDD-En-Equipo/`; `ERR` = `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`; `FPT` es el Plan de Trabajo completo (carta 019) y `SK`, el clon de Spec Kit en `v1.4.9`. Las claves (`I2-F…`, `I4-G…`, `R-B…`, `GE-…`) son las de `IS/Fuentes.md` e `IS/Busquedas.md`, que dan la URL, el peso y cuánto se leyó; todo, del 9/12/2026. La cita literal de cada clave está en las notas de `IS`: quien escribe la toma de ahí y la relee en su fuente.

**Rótulos fijos:** «Inf.» (inferencia), «convención de la guía», «vista previa (fecha)», «autopublicado», «proveedor», «parte interesada», «sólo el resumen» y SIN VERIFICAR.

## Índice

1. Ficha de la guía · 2. Índice de la guía, como lo ve el lector · 3. Tabla de capítulos · 4. Remisiones · 5. Plantillas y anexos · 6. Concepto de la lámina · 7. El documento · 8. Orden de escritura · 9. Lo pendiente · 10. Ajuste de MR y de PL

**Las voces.** V-NOV pidió las piezas de GitHub antes de usarlas (§2) y marcó las palabras de §9.4. V-EDM sacó «Anexos» como capítulo (§5). V-ACA y la voz técnica discutieron la tabla de T-N8.0.2: entra reducida y rotulada (§3). UX sumó la línea «GitHub:» de la lámina (§6).

## 1. Ficha de la guía

**Para quién.** El practicante que ya llevó una funcionalidad con la guía 5, solo con su agente, y ahora trabaja con otros sobre el mismo repositorio; y quien coordina a ese grupo.

**Qué deja.** Al terminar, el lector:
- **dice** qué pone Spec Kit, qué pone GitHub y qué decide el equipo (U-N14.1);
- **arma** un issue, lo parte, lo asigna y lo sigue en un tablero, y **lleva** la lista de issues, del *triage* al cierre (U-N14.2);
- **escribe** un pedido como issue de entrada y **decide** si se evalúa antes (U-N14.3);
- **clasifica** un requerimiento nuevo y **elige** su camino (U-N14.4);
- **reparte** dos specs con la convención de la guía y **dice** sus contras (U-N14.5);
- **abre** un PR de un propósito, lo **vincula** con su issue, lo **revisa** y **configura** quién aprueba (U-N14.6);
- **distingue** un dato medido de un testimonio, y una ausencia de un «no existe» (U-N14.7).

Se comprueba con la prueba de identificación (PP-2, abierta en `ART` §10).

**Cada pedido de quien pidió, en su capítulo** (carta 038 §0):

| Pedido | Capítulo dueño |
| --- | --- |
| «coordinar tareas y getionarlas» | U-N14.5; sus piezas, en U-N14.2 |
| «relevar requerimientos» | U-N14.3 |
| «introducir nuevos requerimientos» | U-N14.4 |
| «como conformar los PR» | U-N14.6 |
| «metodologias de gestin de las issues» | U-N14.2: las piezas (T-N14.2.1 a T-N14.2.3) y cómo se llevan (T-N14.2.4). Un método con nombre no aparece en las fuentes leídas: GitHub Docs da las piezas y no las ordena (búsquedas GE-B03 a GE-B08; §9.1, 10) |
| «referencias del standar de la industria»; sólo GitHub | Todos, con sus claves (§3); U-N14.7 dice cuánto pesa cada una |
| La hipótesis: una spec, un issue, un desarrollador con su agente | U-N14.5, como convención de la guía |
| Spec Kit, la referencia; Kiro y BMAD, contraste | U-N14.1; el contraste, una línea en T-N14.1.2 |
| La guía 5, sin el puente a Scrum | No se toca. Lo que salió de ella va a T-N14.1.3, como hipótesis (§3) |

**Qué hay que saber antes.**
- **Por guía:** la 5 (U-N8.0 a U-N8.3; U-N8.4, para U-N14.6); el complemento de Entorno (U-N6.1; U-N6.6, para T-N14.6.4); la 4 (U-N11.2, por la guía 5). La 3 es recomendada y no requisito: U-N7.3 para U-N14.3, y U-N7.5 y U-N7.6 para T-N14.1.3. **T-N14.1.3 es el único tema que usa backlog, Sprint y «terminado»:** los glosa en una línea, remite, y dice que quien no leyó la guía 3 (RL-2 es «1, 2, 4 y 5», `ART:L430`) lo puede saltear sin perder el hilo.
- **Por unidad:** U-N14.1 ← U-N8.1; U-N14.2 ← U-N6.1; U-N14.3 ← U-N14.2 y T-N8.2.2; U-N14.4 ← U-N14.3; U-N14.5 ← U-N14.2, U-N14.4 y U-N8.3; U-N14.6 ← U-N14.5; U-N14.7 ← las seis.

**Rutas de lectura** (propuesta). Va después de la guía 5 (decisión 1): RL-1 y RL-2 la suman al final, «si se trabaja en equipo con SDD». RL-4: la decide la cohesión. El Plan no nombra SDD, pero sí pide la solicitud de integración revisada y el gestor de incidencias (GE-L03; «Marca PPS», §3). RL-5, por pregunta.

**Escenarios.** E7 (del problema a las tareas del equipo) en todas; E1 y E2 son las dos funcionalidades que se reparten. Contexto C1, línea C. E3 a E6, «No aplica».

## 2. Índice de la guía, como lo ve el lector

**SDD en equipo**

*Apertura de la guía:* como la de `TR5` §2, con la lámina. Dice la tesis (`IS/Sintesis.md` §3): Spec Kit deja artefactos y GitHub pone la gestión, según las fuentes; cómo se reparten las specs entre personas es una convención de esta guía, armada con piezas oficiales y sin probar con un equipo. De Spec Kit dice «el estándar de referencia» (decisión 6).

1. **U-N14.1 Qué deja Spec Kit al equipo y qué no** — Somos varios con Spec Kit: ¿qué nos deja, y qué tenemos que poner nosotros?
   T-N14.1.1 Artefactos, no gestión · T-N14.1.2 Los tres niveles de reparto · T-N14.1.3 SDD y Scrum: una hipótesis a contrastar
2. **U-N14.2 Issues y Projects: con qué se gestiona** — ¿Con qué piezas de GitHub se anota, se reparte y se sigue el trabajo?
   T-N14.2.1 El issue: formulario, tipo y etiquetas · T-N14.2.2 Sub-issues, dependencias y asignación · T-N14.2.3 Estados y tablero · T-N14.2.4 Cómo se llevan: del *triage* al cierre
3. **U-N14.3 Relevar: del pedido al issue** — ¿Cómo llega un pedido a poder especificarse, y quién lo escribe y lo valida?
   T-N14.3.1 Relevar es de personas · T-N14.3.2 El issue de entrada · T-N14.3.3 Evaluar antes de especificar: assess · T-N14.3.4 Quién escribe y quién valida la spec
4. **U-N14.4 El requerimiento nuevo** — Llega un pedido con el trabajo en marcha: ¿qué es, y qué camino sigue?
   T-N14.4.1 Clasificar: defecto, cambio chico, idea o cambio de intención · T-N14.4.2 El defecto y el cambio chico: sin spec · T-N14.4.3 Spec nueva o spec revisada
5. **U-N14.5 Repartir: una spec, un issue, un dueño con su agente** — ¿Quién toma qué, y cómo queda a la vista?
   T-N14.5.1 La convención de la guía · T-N14.5.2 Matices y contras · T-N14.5.3 De las tareas a los issues, y cómo se sigue
6. **U-N14.6 El PR: de la rama de la spec a la fusión** — ¿Qué lleva un PR para que otro lo revise, y qué impide fusionar sin revisión?
   T-N14.6.1 Un PR, un propósito · T-N14.6.2 La plantilla y el vínculo con el issue · T-N14.6.3 Revisar y aprobar · T-N14.6.4 Reglas de rama: ruleset y CODEOWNERS
7. **U-N14.7 Lo que cuesta y lo que no se sabe** — ¿Qué se paga por trabajar así, qué datos hay y qué sigue sin medirse?
   T-N14.7.1 Costos y datos, con su peso · T-N14.7.2 Lo que no se sabe

**Cuenta:** 7 unidades y 23 temas (la 1.1 suma T-N14.2.4). Ningún id repite uno de `ART`: `grep -c 'N14'`, 0 (GE-L01).

**Lo que cambia de los ocho capítulos de la síntesis, con su motivo:**
- **«Issues y Projects» pasa del quinto lugar al segundo:** Relevar usa el formulario, y Repartir, el issue padre y la asignación. Así ningún capítulo pide uno posterior.
- **«Anexos» deja de ser capítulo:** cada plantilla se presenta en la parte 7 de su tema (`PL` §5.2) y vive en `Plantillas/` (§5).
- **«Qué specs se conservan» no se enseña acá:** su dueño es T-N8.1.2.

## 3. Tabla de capítulos

**Los temas.** «Claves» dice qué lee quien escribe. Una «ausencia» se escribe «en las fuentes leídas (…) no aparece», con su búsqueda (regla 2). Lo que es de otra guía (el ciclo, la rama y el PR básico, la CI, las historias, el backlog, el Sprint y los agentes) no se vuelve a explicar: se remite por id (§4; regla 6).

| Tema | Qué es · qué no es | Pregunta identificadora | Claves |
| --- | --- | --- | --- |
| T-N14.1.1 | Spec Kit deja archivos versionados que el equipo revisa; el backlog, el Sprint y la asignación no están en él · no es un gestor | ¿Qué parte del trabajo en equipo resuelve Spec Kit, y cuál queda afuera? | I3-F1, I2-F7. Ausencia: I2-B10, R-B17 |
| T-N14.1.2 | Una persona puede recibir la spec entera, una historia o una tarea: las fuentes muestran los tres niveles y no eligen (Inf.) · no es una regla de la herramienta. Kiro, una línea | ¿Qué unidad de trabajo recibe cada persona? | I2-F7, I2-F1, I3-F1; I2-F21 (contraste, proveedor) |
| T-N14.1.3 | Dos cosas, separadas. (1) Lo que dice el único analista leído: el backlog «should carry intent and context», la spec la escribe quien toma el elemento, y avisa de «mini-waterfall behavior» (I2-F23). (2) La lectura «Scrum decide qué y cuándo; SDD, cómo se construye», que es **Inf. de la mesa** (`EQI:L66`) y no del analista, con la tabla reducida de abajo · no está probada | ¿Qué dice la única fuente leída sobre SDD dentro de Scrum, y qué falta para darlo por cierto? | I2-F23 (parcial); I2-F22; `EQI:L46` y `L66`; `NR` semilla §4 |
| T-N14.2.1 | La unidad de trabajo de GitHub: título, cuerpo, tipo, etiquetas y campos; el formulario le da campos fijos · no es la spec; el formulario no vale para un PR | ¿Dónde se anota un pedido, y con qué datos mínimos? | I4-G03, I4-G12, I4-G14, I4-G16; GE-F01, GE-F02 |
| T-N14.2.2 | Partir un issue en hijos, decir cuál bloquea a cuál y quién lo tiene; se asigna a personas o, en vista previa, a Copilot, el agente en la nube de GitHub, que no es el agente local de la guía 4 · el uno a uno no es un límite | ¿Cómo se ve quién tiene qué, y qué espera a qué? | I4-G13, I4-G17, I4-G18, I3-F2; I4-G24, I4-G25 |
| T-N14.2.3 | Los estados del issue (vista previa) y Projects: vistas, campos, iteración y automatizaciones · no impone un método | ¿Dónde se ve el avance sin preguntarle a cada uno? | I4-G15, I4-G19 a I4-G22 |
| T-N14.2.4 | Cómo se lleva la lista: el pedido nace sin clasificar (`needs-triage`, en el proyecto Spec Kit) y alguien lo mira (*triage*: ver si se puede actuar o si falta información, GE-F10), lo clasifica, lo etiqueta, lo asigna y lo cierra con su motivo, que deja el estado en «Done», «Not planned» o «Duplicate» (GE-F09); partir un issue grande en sub-issues deja PR más chicos (GE-F07, I4-G20). Quién puede hacerlo lo fija el rol: en un repositorio de organización, Triage etiqueta, asigna, cierra y marca duplicados sin escribir ni fusionar (GE-F08) · no es un método con nombre: en las fuentes leídas (GitHub Docs, GE-B03 a GE-B08) no aparece uno; GitHub da las piezas y no las ordena | ¿Quién mira los issues nuevos, y qué les pasa hasta que se cierran? | I2-F3 (`SK`, `docs/guides/agentic-sdlc.md:63` y `:202`); I4-G20; I4-G12, I4-G14; GE-F07 a GE-F10. Ausencia: GE-B03 a GE-B08 |
| T-N14.3.1 | El ciclo parte de una idea que alguien ya trae; relevar es anterior a `/speckit.specify` (Inf.) · no es una entrevista del agente al usuario | ¿Quién habla con quien necesita el sistema, y cuándo? | I2-F2; I2-F13 (sólo el resumen). Ausencia: R-B11 |
| T-N14.3.2 | El pedido como problema, casos de uso y criterios de aceptación, que nace sin clasificar · no es la spec ni tiene que volverse una | ¿Qué tiene que decir un pedido para decidir qué se hace con él? | I2-F3; I4-S04 (sólo el listado) |
| T-N14.3.3 | La extensión `assess`, incluida y opcional: investiga una idea en cinco etapas (`intake`, `research`, `define`, `shape` y `decide`) y da `go`, `needs-clarification` (se completan los datos y se repite la etapa) o `kill` (se cierra, con su motivo) · no es implementar | ¿Vale la pena escribir la spec de esta idea? | I2-F4 (40 líneas); I3-F1; `SK`, `extensions/assess/README.md:26-29` |
| T-N14.3.4 | Lo que cuentan las fuentes: producto como dueño de la spec, un desarrollador dueño, la escritura entre varios · Spec Kit no dice quién | ¿Quién firma que la spec dice lo que se pidió? | I2-F9 (parcial); I2-F7; I2-F24 (sólo el resumen) |
| T-N14.4.1 | Antes de especificar se decide si el pedido es un defecto contra lo acordado, un cambio chico, una idea a evaluar o un cambio de intención · no todo pasa por el ciclo. Quién decide que entra: en el proyecto Spec Kit, los mantenedores («maintainers decide whether to initiate assessment and how to act on its verdict»); en un equipo con Scrum, el Product Owner («Those wanting to change the Product Backlog can do so by trying to convince the Product Owner», GE-F11; el backlog se remite a la guía 3); para un equipo de producto sin Scrum, en las fuentes leídas no aparece una regla (GE-L04, GE-B09, GE-B10) | ¿Qué clase de pedido es, y qué camino le toca? | I3-F1; I2-F3 (`agentic-sdlc.md:74-75`); GE-F11; GE-F12 (autopublicado); GE-L04; GE-B09; GE-B10 |
| T-N14.4.2 | El camino de lo que no lleva spec: el defecto va a la extensión `bug`, sin el ciclo; el cambio chico, de su issue a su PR · no es saltearse la revisión. **Si un cambio lleva spec no se enseña acá:** es de T-N8.0.3, con su cita y su dato; se remite | ¿Por dónde va un defecto, y por dónde un cambio chico? | I3-F1, I2-F3, I4-S03 |
| T-N14.4.3 | El cambio de intención va a una spec nueva o a la que existe, según la convención que el equipo elige · no hay valor por defecto | ¿El cambio abre una carpeta nueva o corrige la spec que ya está? | I3-F1, I3-F6, I3-F3 |
| T-N14.5.1 | «Una spec = un issue padre, una rama, un PR y un dueño con su agente» · no la prescriben Spec Kit ni GitHub, ni está probada con un equipo. **Los issues de la convención:** el de entrada (EQ-1) pasa a ser el issue padre de la spec cuando se le asigna el dueño (si un pedido da dos specs, un issue por spec, enlazado al de entrada); los de tarea existen sólo si se reparten: `taskstoissues` los crea sueltos, y colgarlos del padre es manual (GE-L05; `IS/Refutacion.md` §3.3). `Closes #n` del PR de la spec cierra el padre; los de tarea se cierran con su línea en ese PR o a mano (§9.1, 12) | ¿Cómo se reparten dos funcionalidades entre dos personas sin pisarse? | A favor: I3-F6, I3-F1. Ausencia: R-B06 (con resultados sin abrir), I3-L3, GE-L05 |
| T-N14.5.2 | Matices: lo oficial es tarea → issue; en una spec pueden trabajar varios; partir en specs es el último recurso; las specs independientes de Asana son adopción, no asignación (I3-F7; `Inv-2` §7.4); la medición de «una spec por ticket» no dice nada del reparto entre personas (va una sola vez, en T-N14.7.1). En contra: «it does not make sense for a single developer to go through the entire process alone» (I2-F22); Copilot «can open one pull request per task» (I4-G25), que choca con un PR por spec si las tareas van a Copilot; la revisión que frena, el error que uno solo arrastra y la numeración que choca · no es un motivo para descartarla | ¿Qué puede salir mal con esta convención? | I2-F1, I3-F6, I3-F1, I3-F5; I3-F7; I2-F22; I4-G25; I3-F10 (parte interesada); I3-F11; I3-F12 |
| T-N14.5.3 | `taskstoissues`, oficial y opcional, pasa las tareas a issues, y pide el servidor MCP de GitHub (`SK`, `extensions/github/README.md:61`); el avance se sigue en `tasks.md` o en el tablero · en `v1.4.9` no aparece un comando de spec a issue (I3-L5). Las extensiones comunitarias van rotuladas (`verified: False`, código sin leer), y las de otros gestores no se nombran (regla 4) | ¿Cuándo conviene pasar las tareas a issues, y dónde se mira el avance? | I3-F1, I2-F6, I2-F7; I3-L5, R-B18; R-F07 |
| T-N14.6.1 | Un solo cambio que otro puede revisar, medido por propósito y no por líneas · GitHub Docs no da una cifra (ausencia); no se sostiene que lo chico se fusione antes | ¿Qué entra en este PR y qué va en otro? | I4-G01, I4-G26; I4-E01 a I4-E06; R-F04 (proveedor). Ausencia: I4-B13, R-B02 |
| T-N14.6.2 | El archivo que rellena la descripción del PR, y `Closes #n`, que cierra el issue al fusionar · la palabra clave se ignora si el PR no apunta a la rama por defecto | ¿Cómo sabe quien revisa qué cambia, por qué y qué pedido cierra? | I4-G02 a I4-G04; I4-S01 |
| T-N14.6.3 | Las tres decisiones de una revisión y qué mirar: contexto y seguridad, según GitHub; diseño, pruebas y legibilidad, según la guía de una empresa · el autor no aprueba su PR | ¿Qué miro antes de aprobar, y quién puede aprobar? | I4-G05, I4-G06; R-F01, R-F02; I4-E06 |
| T-N14.6.4 | Lo que GitHub exige antes de fusionar, y `CODEOWNERS`, que pide la revisión a quien corresponde · sin una regla, «Request changes» no impide fusionar. **Dependen del plan de la cuenta:** en un repositorio privado, `CODEOWNERS` y los rulesets piden un plan pago (§5) | ¿Qué impide fusionar lo que nadie revisó? | I4-G07 a I4-G10; GE-F03 a GE-F06 |
| T-N14.7.1 | Lo que cuesta en un equipo y los datos publicados, cada uno con su peso y su límite · un testimonio no es una medición; no repite las críticas de la guía 5 | ¿Qué está medido, y qué es sólo un relato? | I2-F10 (sin control); I2-F11 (preprint); I2-F12; I2-F8 (proveedor); R-F03 (autopublicado) |
| T-N14.7.2 | Las ausencias, con su búsqueda: un estudio controlado de equipos, un relevamiento con usuarios hecho con Spec Kit, quién decide que un pedido entra en un equipo de producto sin Scrum (con Scrum, el Product Owner: T-N14.4.1) · «no aparece» no es «no existe» | ¿Qué sigue sin respuesta, y dónde se buscó? | R-B13 a R-B15; R-B11; R-B06; R-B01; GE-L04; GE-B09; GE-B10 |

**La tabla de T-N8.0.2 y EJ-N8.11** (carta 038 §3.1; `NR` semilla §4).
- **La tabla entra, reducida, en T-N14.1.3, como «Inf. de la mesa» a contrastar,** con dos columnas: «Lectura (Inf.)» y «Qué dice I2-F23», con la cita o «no lo trata». Lleva sólo lo que salió de la guía 5: las filas Producto y Sprint, con su columna «Mapa-simple (B)», y las tres equivalencias de `ART` §5.5.1 (verificar y la definición de terminado; `tasks.md` y las tareas de la historia; la spec, que vuelve verificable a la historia). Su encabezado dice de dónde viene: una lectura que se retiró de la guía 5 por no tener fuente (carta 028 §0.4). «Terminado» remite a T-N7.5.3 (§4).
- **Las filas de los pasos no entran:** eran del ciclo de `CURSO`, y hoy el ciclo es el de la guía 5.
- **EJ-N8.11 no se retoma:** una pieza suelta en `02-Mapa-Conceptual/` le daría a la hipótesis el peso de un mapa establecido. Si quien pidió la quiere, lleva un id nuevo de la guía 8 (decisión 7).

**Marca PPS** (propuesta).
- **«Sin fuente en el Plan»:** U-N14.1, U-N14.3 a U-N14.5 y U-N14.7, y T-N14.2.2, T-N14.2.3 y T-N14.6.4. El Plan no nombra SDD (como N8, `ART:L497`), los sub-issues, el tablero, el ruleset ni `CODEOWNERS`.
- **Con fuente en el Plan:** T-N14.6.1 a T-N14.6.3, y T-N14.2.1 y T-N14.2.4. El Plan dice «ramas de vida corta que se integran mediante solicitudes revisadas por un compañero [23]» (`FPT:L2122-L2123`), «la revisión por pares» (`FPT:L1273`) y que la coordinación «se hace por el gestor de incidencias del repositorio» (`FPT:L1734`; GE-L03). Valor propuesto: **complementario**, porque lo esencial del PR revisado ya lo ancla U-N6.1 (`ART:L1305`). Lo confirma la cohesión al armar RL-4 (§9.3).
- GE-L02 dio 0 porque buscó en inglés, y en `PC` y `PA`: el Plan dice «solicitud de integración» e «incidencia».

**Los capítulos.** Todos, E7 · C1; suman E2 las unidades U-N14.3 a U-N14.5, y E1, U-N14.5 y U-N14.6. Largo, SIN MEDIR: con la mediana de la carta 026 §4 (16.554 por tema y 4.900 por apertura, medida en la guía 1 y no acá), de 38.000 (U-N14.7) a 71.000 (U-N14.2, U-N14.3 y U-N14.6); la alarma por tema es de 11.000 a 26.000 (carta 026 §3.13). **Sin ejemplo corrido en esta mesa** (la parte 4 lo dice): T-N14.1.2, T-N14.1.3, T-N14.3.1, T-N14.3.4, U-N14.7 y, hasta la publicación (1165), los ocho temas de U-N14.2 y U-N14.6, que sólo tienen EJ-N14.7, en espera, y EJ-N14.2, externo.

**Los ejemplos,** en `RG/Ejemplos/08-SDD-En-Equipo/` (propuesta; `ART` §6). Datos del caso, ILUSTRATIVOS. Ninguna salida se escribe sin su corrida (M5).

| Id · estado · tema | Qué es | Quién lo construye |
| --- | --- | --- |
| EJ-N14.1 · AC · `EJ-N14.1-Lo-Que-Spec-Kit-No-Trae/` · T-N14.1.1 | La cuenta de R-B17 e I3-L3, repetida sobre el clon `v1.4.9`, con todos los términos y no sólo los que dan 0: «sprint», «scrum» y «product owner» (0 archivos), «backlog» (2) y «assign» (9), y qué es cada aparición | El ejecutor del capítulo |
| EJ-N14.2 · Ext · U-N14.2, T-N14.3.2, U-N14.6 | El repositorio de Spec Kit en `v1.4.9`: sus formularios de issue, su plantilla de PR, su `CODEOWNERS` y «How Spec Kit Develops Spec Kit» (I4-S01 a I4-S04; I2-F3). Se cita con URL y etiqueta | Nadie |
| EJ-N14.3 · AC, texto · `EJ-N14.3-Issue-De-Entrada/` · T-N14.3.2 | El bacheo (HC-5) como issue de entrada, con los campos de `requerimiento.yml`, y su versión mala: el pedido en una línea | Quien escribe U-N14.3 |
| EJ-N14.4 · AC · `EJ-N14.4-Assess/` · T-N14.3.3; lo cita U-N14.4 | `assess` sobre una idea dudosa del caso, con su veredicto. Corrida local con agente, en el repo de EJ-N8.5: las cinco etapas, una por una. `research` junta evidencia de afuera: la `SALIDA.md` dice qué etapas corrió y con qué acceso a la web | El ejecutor |
| EJ-N14.5 · AC, texto · `EJ-N14.5-Clasificacion/` · U-N14.4 | Tres pedidos del caso, clasificados y con su camino: un defecto de HC-2, una idea a evaluar y un cambio de intención (HC-6) | Quien escribe U-N14.4 |
| EJ-N14.6 · AC · `EJ-N14.6-Reparto-E1-E2/` · U-N14.5 | (a) La tabla de reparto: dos specs, E1 y E2, cada una con su dueño, su rama, su issue padre y su PR. (b) Corrida local: dos clones de un remoto local (`git init --bare`), sin `push` entre ellos, abren cada uno su spec, para medir si la numeración choca (I3-F12; hoy es Inf.); se repite con `branch_numbering: timestamp`. No sirven dos *worktrees*: comparten las ramas locales, y el número sale de `git branch -a` y de `specs/` (`SK`, `extensions/git/scripts/bash/create-new-feature-branch.sh:133-136` y `:182-206`; GE-L06) | (a) Quien escribe U-N14.5. (b) El ejecutor |
| EJ-N14.7 · AC · `EJ-N14.7-Recorrido-En-GitHub/` · U-N14.2, U-N14.5, U-N14.6 | Lo que pide un repositorio en GitHub: el issue hecho con el formulario, el issue padre, los issues de tarea que crea `taskstoissues` (con el servidor MCP de GitHub y su credencial) colgados a mano como sub-issues, el PR con `Closes #n` y el ruleset que frena una fusión. **Se captura con la publicación (1165),** como EJ-N6.3 (decisión 3) | La fase de la publicación |

## 4. Remisiones

**Lo que la guía 8 toma de otras:**

| De | Qué toma, y dónde lo usa |
| --- | --- |
| Guía 5 | El ciclo (U-N8.1 a U-N8.4), en todas. Si un cambio lleva spec (T-N8.0.3), en T-N14.4.2. Qué specs se conservan (T-N8.1.2) y el cambio que entra por la spec (T-N8.4.2), en T-N14.4.3. Las tareas (T-N8.3.2), en T-N14.5.3. La revisión humana (T-N8.4.3), en T-N14.6.3. Las críticas: cascada, costo de revisar y specs que envejecen (T-N8.1.1, T-N8.4.3 y T-N8.1.2), en T-N14.7.1 |
| Complemento de Entorno | La rama corta y el PR revisado (T-N6.1.2), en U-N14.5 y U-N14.6. La CI en cada PR (U-N6.6), en T-N14.6.4 |
| Guía 3 | La historia y sus criterios (T-N7.3.3, T-N7.3.4), en T-N14.3.1 y T-N14.3.2. El backlog, el refinamiento, el incremento y «terminado» (T-N7.5.1 a T-N7.5.3) y el Sprint (U-N7.6), en T-N14.1.3, para la hipótesis |
| Guía 4 | El agente (T-N11.2.1), en T-N14.5.1. BMAD y sus roles (T-N11.5.1), como contraste, en T-N14.1.2 |

**Lo que otras toman de la guía 8** (filas para `ERR` §2, las de las guías 3, 4 y 5: decisión 9; la del Entorno, que la decisión no nombra, a `ERR` §3):

| Quién | Qué |
| --- | --- |
| Guía 5 | La línea de la apertura y la de T-N8.3.2 dejan «A CONSTRUIR» y nombran la guía 8 (U-N14.5, por las tareas que pasan a issues). T-N8.0.3 remite a T-N14.4.1 |
| Complemento de Entorno | T-N6.1.2: la plantilla del PR, `CODEOWNERS` y el ruleset están en U-N14.6. U-N6.6: la comprobación que exige un ruleset, en T-N14.6.4 |
| Guía 3 | U-N7.5 y U-N7.6: una línea, «con SDD, cómo se reparte está en la guía 8; su relación con Scrum es allí una hipótesis» |
| Guía 4 | T-N11.5.1: los roles de BMAD frente al dueño por spec (T-N14.5.1) |

## 5. Plantillas y anexos

Cuatro, en `RG/Guias/08-SDD-En-Equipo/Plantillas/`; la mesa las escribe en `GE/Plantillas/`. Van como archivos y no se prueban contra GitHub en esta mesa (decisión 3).

| Archivo · dónde va en el repo | Campos, con su página | Se presenta en |
| --- | --- | --- |
| `requerimiento.yml` · `.github/ISSUE_TEMPLATE/` | Obligatorios: `name`, `description` y `body`; opcionales: `title`, `labels`, `type`, `assignees` y `projects` (GE-F01). En `body`, elementos con `type`, `id`, `attributes` y `validations`, de tipo `markdown`, `textarea`, `input`, `dropdown`, `checkboxes` o `upload` (GE-F02). El contenido (problema, casos de uso y criterios) sale de I2-F3; el desplegable «clase de pedido» es convención de la guía. Dos avisos: vista previa (GE-F01, 9/12/2026), y `validations.required` vale «Only for public repositories» (GE-F02), cuando el Plan propone un repositorio privado (`PA:L414`). GE-F02 se leyó sólo para `textarea`, y el campo clave es un `dropdown` (§9.1, 11) | T-N14.3.2, parte 7 |
| `pull_request_template.md` · `.github/` | La página sugiere pedir la referencia a un issue, la descripción de los cambios y la mención de quien revisa; la plantilla vale desde que está en la rama por defecto (I4-G02, releída entera). `Closes #n` (I4-G04). Convención de la guía: el enlace a la spec, «cómo se probó» y «uso de IA», con la plantilla de Spec Kit como modelo (I4-S01, 40 líneas) | T-N14.6.2, parte 7 |
| `CODEOWNERS` · `.github/` | Una línea por patrón, con uno o más dueños (`@usuario` o `@organización/equipo`) que tengan permiso de escritura; manda el último patrón que coincide; se lee de la rama base del PR (GE-F03, entera). Convención de la guía: una línea por carpeta de spec, con su dueño y, por lo menos, otra persona o el equipo, porque el dueño es el autor del PR de su spec y no lo aprueba (I4-G06), y alcanza con uno: «an approval from *any* of the owners is sufficient» (GE-F03). **Según el plan:** «You can define code owners in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server» (GE-F03, recuadro «Who can use this feature?») | T-N14.6.4, parte 7 |
| `ruleset-rama-principal.json` · se importa por la interfaz | Las reglas: PR obligatorio, aprobaciones requeridas, descarte de las viejas, revisión de los dueños del código, conversaciones resueltas y comprobaciones de estado (I4-G09, parcial). Se importa desde un archivo JSON (GE-F04). **Los nombres de las claves del JSON no están en las páginas leídas:** quien escribe los toma de una página oficial, que abre y suma con `GE-`, o el archivo se exporta en la 1165 (§9.1). **Según el plan:** «Rulesets are available in public repositories with GitHub Free and GitHub Free for organizations, and in public and private repositories with GitHub Pro, GitHub Team, and GitHub Enterprise Cloud» (GE-F06, el mismo recuadro) | T-N14.6.4, parte 7 |

**El aviso de plan** va en T-N14.6.4 y en la lámina (EQ-8). El Plan propone que el repositorio «sea privado durante la práctica» (`FPT:L2125-L2126`): con GitHub Free, ahí no valen `CODEOWNERS` ni el ruleset, y queda la revisión por acuerdo del equipo. Qué plan tiene la cuenta, en §9.2.

**Sin archivo propio:** las etiquetas y los tipos (T-N14.2.1) y la convención de persistencia (un párrafo modelo, en T-N14.4.3). No hay anexo.

## 6. Concepto de la lámina

**La LG-08,** «C en equipo: el recorrido de un requerimiento», en `LGE`. Es una pizarra (carta 018), **en el molde de la serie SDD:** las columnas, la paleta y los estilos de la LG-05E (su `LEEME.md`, «Molde»). Cada paso lleva a la izquierda su nombre y su pregunta; en el centro, la caja gris de lo que deja; a la derecha, el caso. Bajo la caja, «Persona:» y «Agente:», y una línea nueva, «GitHub:». **Hermanas:** la LG-05E y la LG-05, que no se editan.

**La pregunta que abre:** «Llega un pedido y somos varios: ¿cómo lo llevamos, cada uno con su agente, hasta un cambio revisado y fusionado?».

**La frase del arco** (propuesta; el molde la pide): «Cómo un pedido que llega a un equipo se vuelve un issue, el issue una spec con su dueño, y la spec un cambio revisado y fusionado: varias personas, cada una con su agente, sobre el mismo repositorio.» **Cómo se lee:** «De arriba abajo, un paso por fila: a la izquierda, el paso y su pregunta; en el centro, lo que deja; a la derecha, el caso. ★ marca lo que es convención de esta guía.»

**Qué se ve primero.** Arriba, donde la LG-05E tiene el mapa de la estructura, la zona **«Quién pone qué»,** con tres estratos: «Spec Kit: los artefactos», «GitHub: la gestión» y «El equipo: las decisiones» (T-N14.1.1). A su derecha, «Los tres niveles de reparto: la spec, la historia, la tarea» (T-N14.1.2).

**Los pasos** (las claves de cada texto son las de su tema, §3):

| Paso | Pregunta (texto exacto) | Lo que deja | Quién | Tema |
| --- | --- | --- | --- | --- |
| EQ-1 · El pedido entra como issue | ¿Qué problema hay, para quién, y cómo sabremos que está resuelto? | El issue: problema, casos de uso y criterios | La persona; GitHub pone tipo y etiqueta | T-N14.3.2 |
| EQ-2 · Clasificar | ¿Es un defecto, un cambio chico, una idea a evaluar o un cambio de intención? | La clase del pedido y su camino | La persona | T-N14.4.1 |
| EQ-3 · Evaluar · `assess` (opcional) | ¿Vale la pena especificarlo? | `go`, `needs-clarification` o `kill` | El agente da el veredicto. En el proyecto Spec Kit, los mantenedores deciden si se evalúa y qué se hace con el veredicto (I2-F3); en un equipo, quién lo decide no aparece en lo leído | T-N14.3.3, T-N14.4.1 |
| EQ-4 · La spec, con su dueño y su rama ★ | ¿Quién responde por esta spec, y en qué rama vive? | El issue padre asignado, la rama y `spec.md` | La persona dueña, con su agente | T-N14.5.1 |
| EQ-5 · Plan y tareas | ¿Qué tareas hay, y cuáles se reparten? | `plan.md` y `tasks.md`; issues de tarea, sólo si se reparten (colgarlos del padre es manual) | El agente; la persona revisa | T-N14.5.3 |
| EQ-6 · El PR | ¿Qué cambia, por qué, y qué issue cierra? | El PR, con su plantilla y `Closes #n` | Lo abre la persona o el agente; GitHub pide la revisión | T-N14.6.1, T-N14.6.2 |
| EQ-7 · La revisión | ¿Otra persona entiende el cambio y lo aprueba? | Comment, Approve o Request changes | Otra persona, nunca el autor | T-N14.6.3 |
| EQ-8 · La fusión | ¿Se cumplen las reglas de la rama? | El cambio en la rama por defecto y el issue cerrado | GitHub aplica el ruleset, si el plan de la cuenta lo permite; la persona fusiona | T-N14.6.4 |

**El caso de cada paso** (a la derecha; ILUSTRATIVO, con personas inventadas): EQ-1, el bacheo como pedido (HC-5, E2), con los campos del formulario; EQ-2, «cambio de intención: a la spec»; EQ-3, la idea dudosa de EJ-N14.4 y su veredicto, cuando esté corrida; EQ-4, E1 y E2, cada una con su dueño, su issue y su rama (EJ-N14.6 a); EQ-5, las tareas de E2; EQ-6 a EQ-8, el PR de E2: su `Closes #n`, quien lo revisa y la regla que lo deja fusionar.

**Los demás elementos, con su texto:**
- **Rama de EQ-2,** «¿Qué clase de pedido es?»: «Defecto: a `bug`, sin el ciclo» · «Idea a evaluar: al paso 3» · «Cambio chico: issue y PR, al paso 6» · «Cambio de intención: al paso 4» (T-N14.4.1, T-N14.4.2).
- **Rama de EQ-3,** «¿Qué dio la evaluación?»: «`go`: al paso 4» · «`needs-clarification`: se completan los datos y se repite la etapa» · «`kill`: se cierra, con su motivo» (T-N14.3.3).
- **Vuelta ↺:** «si cambia un requisito con el trabajo en curso, primero la spec» (T-N14.4.3).
- **Zona «Convención de esta guía»** (★): «Una spec = un issue padre, una rama, un PR y un dueño con su agente. No la prescriben Spec Kit ni GitHub. No está probada con un equipo.» (T-N14.5.1).
- **Zona «Lo que no se sabe»:** «Un estudio controlado de equipos: en lo buscado no aparece.» · «Quién decide que un pedido entra, en un equipo de producto: en lo leído no aparece. En el proyecto Spec Kit, los mantenedores.» · «SDD dentro de Scrum: una lectura de esta guía, sin probar; se leyó un solo analista, y en parte.» (T-N14.7.2, T-N14.1.3).
- **Notas:** «Vista previa al 9/12/2026: formularios, estados y asignación a Copilot.» · «`Closes #n` sólo vale contra la rama por defecto.» · «En un repositorio privado, `CODEOWNERS` y el ruleset piden un plan pago de GitHub.» · «Agente: el local de cada persona. Copilot, asignado a un issue, es otra cosa.» (U-N14.2; T-N14.6.2; T-N14.6.4; T-N14.2.2).
- **Remisiones:** → guía 5 y LG-05E (el ciclo, en EQ-4 y EQ-5) · → Entorno · → guía 3 · → guía 4.
- **Rótulo:** «LG-08 1.0 · pizarra · borrador para la revisión de quien pidió · 2026-12-09».

**Boceto:**

```text
┌─ Guía 8 · C en equipo: el recorrido de un requerimiento ─
│ [Quién pone qué] Spec Kit: artefactos / GitHub: gestión / El equipo: decisiones
│ 1 issue ─ 2 clasificar ─┬─ defecto → bug        ┬─ idea → 3 assess
│                         └─ cambio chico → 6     └─ cambio de intención → 4
│ 3 assess ─┬─ go → 4   ├─ needs-clarification → se completa y se repite   └─ kill → se cierra
│ 4 spec, dueño y rama ★ ─ 5 plan y tareas ─ 6 PR ─ 7 revisión ─ 8 fusión
│ en cada caja: Persona · Agente · GitHub     ↺ cambia un requisito → spec
└─ [★ Convención de esta guía] · [Lo que no se sabe] · → guía 5 y LG-05E · → Entorno
```

## 7. El documento

**Ruta:** `RG/Guias/08-SDD-En-Equipo/SDD-En-Equipo.md`. Las mesas escriben en `GE/`: `U-N14.k.md`, `00-Frontmatter.md`, `Notas/` y `Plantillas/`. **Frontmatter:** los campos de `PL` §3; los que no figuran abajo (`doc_type`, `version`, `status`, `origin`, `owner` y `last_review`) van como en `TR5` §7.

```yaml
doc_id: guia-08-sdd-en-equipo
title: SDD en equipo
confidence: alta en lo citado de fuentes oficiales; media en «Inf.» y «convención de la guía»; SIN VERIFICAR, lo de §9.1
audience: [practicante que ya usó la guía 5 y ahora trabaja con otros sobre el mismo repositorio]
prerequisites: ["Guía 5: U-N8.0 a U-N8.4", "Complemento de Entorno: U-N6.1 y U-N6.6", "Guía 4: U-N11.2"]
sdk_validado: "Spec Kit v1.4.9; Git y el agente de código, con la versión de cada corrida; GitHub, a la fecha de cada captura"
traces: [U-N14.1 a U-N14.7, los 23 temas de §2 y EJ-N14.1 a EJ-N14.7, uno por uno]
related: [Guias/05-Desarrollo-Con-SDD/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Ejemplos/08-SDD-En-Equipo/]
guia: 8
nucleos: [N14]
escenarios: [E7, E1, E2]
```

**Partición:** no se propone; si el largo se confirma, la decide la presidencia. **Largo total:** unos 415.000 caracteres con la mediana de la carta 026 §4 (23 × 16.554 + 7 × 4.900), SIN MEDIR: esa mediana es de la guía 1. La 1.0 preveía 190.000, con 8.000 por tema, bajo la alarma de la carta 026 §3.13. **Toca la previsión de la 1350:** va a la presidencia.

## 8. Orden de escritura

**Antes** (decisión 4): las guías 3 y 5 escritas (fases 1151 y 1153), el repo de EJ-N8.5 con su `SALIDA.md` y el OK de quien pidió a este trazado (fase 1349).

- **Tanda 1, en paralelo:** U-N14.1, U-N14.2 y U-N14.3, que de U-N14.2 sólo usa el formulario que fija §5.
- **Tanda 2, en paralelo:** U-N14.4, que cita EJ-N14.4, y U-N14.5, que usa las piezas de U-N14.2.
- **Tanda 3:** U-N14.6, que depende de U-N14.5 (§1).
- **Tanda 4:** U-N14.7, que junta los datos y las ausencias de las otras seis.
- **Lo que pide GitHub en vivo** (EJ-N14.7, con `taskstoissues` y su servidor MCP): quién lo corre y con qué cuenta lo fija la 1165, no esta mesa (decisión 3).
- **Las tres corridas locales** (EJ-N14.1, EJ-N14.4 y EJ-N14.6 b): conviene un solo ejecutor.
- **U-N6.6 no está escrita en `BR/`:** T-N14.6.4 remite por id y no cita su texto.

## 9. Lo pendiente

### 9.1 SIN VERIFICAR y lo que falta leer

1. **R-F10** (SNCF Connect): no leída; no se cita. **R-F08** (un curso universitario) y **R-F09:** sólo el resumen, como I2-F13, I2-F24 e I4-E02 a I4-E04; llevan su rótulo.
2. **I2-F23,** la única fuente de T-N14.1.3: leída en parte (líneas 16 a 62 de 92). Quien escribe la lee entera antes de citarla.
3. **Las extensiones comunitarias:** `verified: False`; se leyó el catálogo, no el código.
4. **`Closes #n` al reapuntar un PR apilado:** sin probar (`Inv-4` §8).
5. **`assess`:** se leyeron 40 líneas de su guía (I2-F4). Qué archivos deja lo dice la corrida de EJ-N14.4.
6. **Las claves del JSON de un ruleset** (§5): I4-G09 se leyó en parte.
7. **Qué archivos lleva el PR de una spec:** la semilla lo trae de un resumen (su §7). Se relee en I2-F7.
8. **R-B06** dejó resultados sin abrir, y Google Scholar, ACM DL e IEEE Xplore no se consultaron directo (R-B15): las ausencias lo dicen.
9. **La vista previa** (formularios, estados y asignación a Copilot) puede cambiar: cada mención lleva su fecha.

10. **Cómo se llevan los issues** (T-N14.2.4): **resuelto** (9/12, retrabajo de la 1239). Seis consultas en GitHub Docs (GE-B03 a GE-B08) y cuatro páginas enteras (GE-F07 a GE-F10): están las piezas (plantillas, etiquetas, sub-issues, cierre con motivo y el rol Triage); un método con nombre no aparece, y así queda la ausencia. SIN VERIFICAR: la acción «AI assessment comment labeler» que describe GE-F10, y los roles en un repositorio de cuenta personal (GE-F08 es de organización).
11. **GE-F02:** falta leer `dropdown`, el tipo del campo «clase de pedido», antes de escribir `requerimiento.yml`.
12. **Varias palabras clave de cierre en un mismo PR** (T-N14.5.1): SIN VERIFICAR; se relee en I4-G04.
13. **Quién decide que un pedido entra, en un equipo de producto:** **resuelto para un equipo con Scrum** (9/12, retrabajo de la 1239): el Product Owner, que responde por el Product Backlog aunque delegue el trabajo; «Those wanting to change the Product Backlog can do so by trying to convince the Product Owner» (GE-F11, oficial). Lo acompaña GE-F12 (autopublicado, opinión): cualquiera suma un ítem y el dueño de producto decide qué pasa con él. Búsquedas: GE-L04 (clon), GE-B09 y GE-B10 (web). Para un equipo de producto sin Scrum, en las fuentes leídas no aparece una regla. El backlog es de la guía 3: se remite. T-N14.4.1 y T-N14.7.2 ya lo dicen (1.3).

### 9.2 Preguntas abiertas que tocan la guía

- **P-9:** «estándar» o «de referencia». Si cambia, cambia la apertura (decisión 6).
- **PN-3:** `TR5` §9.2 pasó a esta guía la lectura del «mapa-medio»: queda en T-N14.1.3, como Inf. de la mesa.
- **El plan de la cuenta de GitHub** donde va a estar el repositorio privado del Plan (`FPT:L2125-L2126`): **resuelto** (quien pidió, 9/12 13:50: «el plan que tenga la cuenta y como foco GitHub»). La guía no supone un plan: enseña `CODEOWNERS` y el ruleset, dice qué se hace cumplir en cada plan (gratuito en privado, de pago o educativo), con su página de GitHub Docs, y deja la revisión por convención cuando el plan no la impone (§5).
- **La convención de los issues** (T-N14.5.1: el issue de entrada pasa a ser el padre): **aprobada** con el trazado (quien pidió, 9/12 13:50), igual que los cinco temas complementarios.

### 9.3 Cruces para la coordinación (a `ERR` §3, hasta el OK)

1. El id: guía 8, N14, sus 7 unidades, 23 temas y 7 ejemplos.
2. `ART` §2.1: E7 suma N14. §4.3: la guía 8 después de la 5, en RL-1 y RL-2.
3. `PLAN` §5.3 y §5.4: las cuatro plantillas, `Guias/08-SDD-En-Equipo/` y `Ejemplos/08-SDD-En-Equipo/`.
4. La LC-00 no nombra la guía 8 (`grep -c -i 'guía 8'` en su `.def.json`: 0).
5. La marca PPS propuesta («complementario» en cinco temas, §3) y RL-4.
6. El Plan trabaja con el gestor de incidencias (`FPT:L1730-L1734`) y `ART` no tiene un tema que enseñe el issue (`grep -c -i -w 'issue'`: 0): T-N14.2.1 sería el primero.

### 9.4 Marcas para el novato

Con glosa la primera vez: issue, issue padre, PR, sub-issue, *triage*, assess, ruleset, `CODEOWNERS`, Projects, Copilot, MCP, vista previa, clon, remoto, *worktree*, «rama por defecto» y «convención de persistencia». **«Agente» es siempre el local de la guía 4;** a Copilot, el agente en la nube al que se le asigna un issue, se lo nombra entero. «Dueño de la spec» y «convención de la guía» se definen en la apertura.

## 10. Ajuste de MR y de PL

- **MR-1.** En el glosario: «issue», «dueño de la spec» y «convención de la guía».
- **PL-1.** `guia` admite 8: hoy dice «de 1 a 7» (`PL` §3).
- **PL-2.** La línea de cabecera de una sección admite «Paso: EQ-n», como PL-7 de `TR5`.
- **PL-3.** Los rótulos fijos de arriba valen como marcas, junto a ILUSTRATIVO.
- **PL-4.** El ejemplo que espera a la publicación lleva «A CONSTRUIR: se captura con la publicación».

## Control de cambios

| Versión | Quién | Qué |
| --- | --- | --- |
| 1.0 | trazador (carta `EXP2/evidencia/038` §3.1, punto 1; fase 1239), 2026-12-09 | El trazado: 7 unidades, 22 temas y 7 ejemplos, con las cuatro plantillas y el concepto de la LG-08 |
| 1.1 | aplicador (carta 038 §3.1, punto 3; fase 1239), 2026-12-09 | Aplica los 12 hallazgos de `Trazado.refutacion.md`; ninguno rechazado, tres con ajuste (H4, H5 y H12). Suma T-N14.2.4 (23 temas). Marca PPS con fuente en cinco temas. Aviso del plan de la cuenta en §5, T-N14.6.4 y la lámina. T-N14.1.3 separa al analista de la inferencia de la mesa. T-N14.5.1 dice qué issues hay y qué los cierra. EJ-N14.6 (b) pasa a dos clones. §6 suma la frase del arco, «Cómo se lee», el caso de cada paso y la rama de EQ-3. Largo con la mediana (415.000) y cuatro tandas. Fuentes nuevas: GE-F06 y GE-L03 a GE-L06. Detalle en `Trazado.aplicacion.md` |
| 1.2 | buscador del retrabajo (verificación de la 1239, punto 2; fase 1239), 2026-12-09 | Las dos búsquedas pendientes. §9.1, 10: seis consultas en GitHub Docs (GE-B03 a GE-B08) y cuatro páginas (GE-F07 a GE-F10); la ausencia de un método con nombre queda con su búsqueda. §9.1, 13: dos búsquedas web (GE-B09, GE-B10), la guía de Scrum (GE-F11) y un blog autopublicado (GE-F12). §3: la base de T-N14.2.4. No toca T-N14.4.1 ni T-N14.7.2, que se ajustan con el OK |
| 1.3 | presidencia, 2026-12-09 13:4x | Alinea con la 1.2 lo que había quedado viejo: §1 (el pedido de las metodologías de issues, con sus búsquedas), T-N14.4.1 (quién decide que un pedido entra: el Product Owner con Scrum; sin Scrum no aparece una regla) y T-N14.7.2 (la ausencia, acotada a un equipo sin Scrum), y la nota del §9.1, 13. Nada más cambia |
| 1.4 | presidencia, 2026-12-09 13:5x | El OK de quien pidió (P-10, 13:50): §9.2 marca resueltos el plan de GitHub (el que tenga la cuenta, foco GitHub) y la convención de issues. Nada más cambia |

Sigue: el OK de quien pidió (fase 1349) · la lámina en borrador (carta 038 §3.4)
