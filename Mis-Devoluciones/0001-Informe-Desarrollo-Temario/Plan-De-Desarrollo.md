# Devolución al informe del temario de Activo-Viales: las tres preguntas

**Borrador 12, el que se envía** · Mar 8/12/2026, 01:12. Del PO a la sesión Activos-Viales (workspace-dev-9d). Mi-Claudia ordenó el texto del PO a su pedido (20:44 y 21:04) y sumó sus dictados de las 20:55, las 21:03, las 21:06, las 21:13, las 23:01, las 23:09, las 23:11, las 23:16, las 23:28 y las 23:40, y los de la 01:02 y la 01:09 del 8/12. El borrador original del PO va literal en el anexo A; los dictados, en el anexo B.

**Responde a** el informe de cierre del temario, versión 1.4, y a sus tres preguntas (L-1, L-2 y L-5) y su aviso de seis decisiones técnicas. En el planificador son las tareas 301 a 304.

> **Cómo está armado.** El texto es del PO, ordenado. Lo marcado **[MC]** es de Mi-Claudia: datos que verificó en el temario y propuestas para evaluar, que no son método del PO.
>
> **Índice:** 1. Sin vencimiento · 2. Pregunta 1, el foco C: del mapa al SDD · 3. Pregunta 2 · 4. Pregunta 3 · 5. Las decisiones técnicas · 6. Mejoras al temario, las guías, cómo se escriben y el árbol del repo · 7. Lo que sigue · 8. Para mañana: el temario completo y el prompt de construcción

## 1. Antes de las preguntas: sin vencimiento

Tus preguntas no deberían tener vencimiento. Hasta que no te responda, no podrías continuar.

> **[MC]** Esto cambia lo que decía el informe, «no frena el temario»: las tres preguntas quedan sin fecha y frenan lo que dependa de ellas. Las seis decisiones técnicas del aviso también quedan sin fecha (§5).

## 2. Pregunta 1: el nivel del foco C (SDD)

*La pregunta: «El Plan no lo nombra. Entendí que querés las tres miradas, así que recomiendo que lo mínimo sea esencial (la spec del alta de tramo y la verificación contra la spec) y el resto opcional. ¿Va así?».*

Yo te pasé una referencia, pero quería basarme en el **SDD estándar**, con el uso de specs. Van las nociones de **agentes, skills y memoria**, es decir, mediante Claude.

Pero tengo dudas de cómo es, metodológicamente, la **ejecución del ciclo de diseño del software**. Algo como lo que armé en el [mapa-simple](GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/INPUTs/mapa-simple.bmp): ahí fusioné varias metodologías, usando preguntas y respuestas simples para ubicarme en la fase de diseño. ¿Qué opinás?

> **[MC] Lo que dice hoy el temario:**
> - **Agentes y orquestación están afuera.** El N8, §1.4, deja fuera «sistemas multiagente, orquestación y agentes especializados por capa», porque el Plan no los pide. Con esta respuesta vuelven a entrar: agentes, skills y memoria, mediante Claude. La memoria ya aparece como constitución (`CLAUDE.md` o `AGENTS.md`, P3 del N8).
> - **El mapa-simple se usa a medias.** El N7, de Scrum, lo usa como ejemplo de «la forma del descenso» (EJ-N7.1). El N8 tiene su propia cadena de preguntas, P1 a P13, «a la manera del mapa-simple», pero separada del descenso: arranca en la spec de una porción.
> - **El mapa** baja de la necesidad del negocio a las tareas del equipo en diez pasos, cada uno con su pregunta: problema, visión, Product Goal, épicas con análisis funcional y técnico en paralelo, descubrimiento con usuarios, elementos del backlog, Product Backlog, Sprint Planning, Sprint Goal y Sprint Backlog. Suma los hitos de PMBOK y PRINCE2 y el ciclo que realimenta el backlog.

### 2.1 La idea: un mapa como el mapa-simple, pero para diseñar con SDD

Mi idea era hacer un mapa similar para el diseño mediante SDD estándar, con spec. Uso como referencia el mapa-simple, y me baso en estos apuntes: [Spec-Driven Development Crash Course](https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course).

En el mapa-simple está claro el ciclo de desarrollo del software. Ahora, ¿qué cambia con el uso de spec? ¿Cómo son los pasos? ¿Qué preguntas me hago para identificar qué paso debo aplicar? ¿Cómo construyo los agentes?

Imaginá a alguien que viene del mapa-simple y de pronto tiene que empezar a diseñar mediante SDD. De ahí quería construir el temario, para luego crear una guía para ese tipo de desarrollador que empieza a desarrollar.

> **[MC] Lo que trae el curso** (leído el 7/12):
> - **Una constitución y cuatro fases:** Research, Specify, Clarify y Build. Build incluye `plan.md`, aprobado antes de escribir código, `tasks.md`, la implementación y la verificación contra los criterios de aceptación.
> - **La vuelta atrás:** si aparece un hueco al construir, se corrige primero la spec y después el código.
> - **Los niveles:** empezar con la spec como punto de partida (*Spec-First*) y crecer hasta mantenerla siempre al día (*Spec-Anchored*).
> - **El hueco:** el curso **arranca en la spec de una funcionalidad**. No habla de problema, visión, épicas, historias, backlog ni sprints, y no cubre las skills. Por eso el N8, que sale del mismo curso, quedó desconectado del descenso del mapa-simple.

### 2.2 Propuesta: el mapa en dos niveles [MC]

**Nivel de producto: igual que el mapa-simple.** Problema, visión, Product Goal, épicas con análisis funcional y técnico, historias, Product Backlog y Sprint Planning. El sprint elige qué historias entran. Cada historia elegida baja al nivel de porción.

**Nivel de porción: el ciclo SDD del curso, con sus preguntas para ubicarse.**

| Paso | Pregunta para ubicarme | Artefacto | Con Claude | Equivale en el mapa-simple |
| --- | --- | --- | --- | --- |
| 0 · Constitución | ¿Qué es siempre cierto acá? | `CLAUDE.md` o `AGENTS.md`: stack, capas, definición de terminado | La memoria del proyecto; se escribe una vez para todas las porciones | Las reglas del equipo y la definición de terminado |
| 1 · Research | ¿Qué existe, qué opciones hay y qué no sé? | Notas de una página, con su fuente | Subagentes en paralelo, cada uno con su contexto | El análisis funcional y el técnico (paso 4) |
| 2 · Specify | ¿Qué debe hacer y por qué, sin decir cómo? | `spec.md`: objetivo, escenarios, requisitos, casos borde, fuera de alcance y criterios de aceptación | Una skill de especificar | La historia de usuario con sus criterios |
| 3 · Clarify | ¿Qué quedó ambiguo o sin decir? | La spec corregida | La IA entrevista; la persona decide | El refinamiento |
| 4 · Build: plan | ¿Cómo se hace con nuestro stack y nuestras capas? | `plan.md`, aprobado antes de escribir código | Modo plan, de sólo lectura | El análisis técnico y las tareas técnicas |
| 4 · Build: tareas | ¿En qué orden, y qué criterio cierra cada paso? | `tasks.md` | Un agente o subagente por tarea | El Sprint Backlog |
| 4 · Build: implementar | ¿Cómo hago esta tarea sin decidir lo que la spec no dice? | El código de la tarea | El agente, que se detiene para que la persona confirme | El desarrollo del sprint |
| 5 · Verificar | ¿Hace lo que la spec pide? | Matriz criterio → prueba; una persona revisa el cambio contra la spec | Un agente revisor o una skill de verificación | El Sprint Review |
| ↺ · Volver | ¿El código descubrió un caso que nadie previó? | Primero la spec actualizada, después el código | La memoria actualizada | El backlog vivo y la retrospectiva |

**Cómo se construyen los agentes** [MC]. Son tres piezas, de la más estable a la más puntual:
1. **La memoria:** la constitución en `CLAUDE.md`. Rige en toda sesión sin que haya que repetirla.
2. **Las skills:** un procedimiento repetible por fase. Por ejemplo, escribir una spec con su plantilla, hacer la entrevista de Clarify o verificar contra los criterios. El curso no las cubre: esta parte es nuestra.
3. **Los agentes y subagentes:** roles con su propio contexto. Por ejemplo, el que investiga en Research y el que revisa en la verificación.

Así el practicante se ubica con las preguntas del mapa-simple, y en cada paso sabe qué artefacto produce y qué parte hace el asistente. Las dos líneas, la tradicional y la de SDD, quedan comparables paso a paso: el descenso es el mismo, y lo que cambia es cómo se ejecuta cada porción.

## 3. Pregunta 2: los asistentes de IA

*La pregunta: «¿El marco del trabajo, sea la PPS o la nota* ad honorem*, permite usarlos? Recomiendo que sí, sin datos reales de SigmaVial ni del organismo».*

¡Sí! Es un tema que hay que introducir en las currículas, y me pareció súper importante aprovechar este trabajo. Aunque la facultad, en mentalidad, está muy atrasada, mis alumnos no se pueden quedar atrás.

> **[MC]** La recomendación de la sesión venía con una condición: sin datos reales de SigmaVial ni del organismo. Queda así. Además, la IA pasa a tener dos guías propias: la de agentes, orquestación, skills y memoria, y la de capa de IA (§6.6). Ver también la §4.

## 4. Pregunta 3: el plan que ordena el temario

*La pregunta: «Las opciones son T-22, T-24 o lo que siga a la nota. Recomiendo T-22, que es como está escrito hoy».*

Creo que esta pregunta y la primera se resuelven con esto. Los chicos de la PPS tienen un plan de trabajo acotado, en tiempos acotados. Pero la idea de estas guías es que sirvan de referencia: ante un tema que traten, pueden consultarlas y trabajar como con una guía tutora, porque se basan en estándares de la industria.

Eso no quita que terminen sin consultar todos los puntos tratados; tal vez sólo usen el 20 %. Pero tal vez se sume un segundo grupo que necesite desarrollar integración con IA. Como las guías pretenden ser totalmente armónicas, con continuidad y complementación de temas, pueden basarse perfectamente en estas guías y ejemplos. O tal vez necesiten un tema puntual, por ejemplo: «¿Cómo diseño la capa de aplicación? ¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?».

> **[MC] Lo que resuelve esta respuesta:**
> - **El orden.** Las guías se ordenan por tema, no por el plan de la PPS. El plan sólo da la ruta de lectura de la PPS: qué parte usa y en qué orden. Si cambia el plan, cambia esa ruta y no las guías. Los incrementos con horas, de I0 a I7, pasan a esa ruta. Si rige T-22 o T-24 se decide al armarla, y ya no frena las guías.
> - **El nivel.** Cada guía va completa. «Esencial», «complementario» y «opcional» quedan como marcas de la ruta de la PPS. Así se responde también el nivel del foco C (pregunta 1, §2): completo en la guía, y en la PPS lo que pida su plan. Lo mismo vale para la E2E (§6.6).
> - **La consulta puntual.** La pregunta del ejemplo cruza dos guías: de la historia a la tarea técnica, en la guía 3 (U-N7.4), y el caso de uso en la capa de aplicación, en la guía 1 (U-N1.5). Una entrada por pregunta, en el mapa conceptual, lleva a las dos secciones (§6.8).
> - **Una suma:** juntar preguntas de consulta reales como esa, del PO, de los tutores y de los pasantes, y usarlas como criterios de aceptación del conjunto. La mesa de integración comprueba que cada una tenga su recorrido (§6.7).

## 5. Las seis decisiones técnicas del aviso

*Eran seis: ejemplos neutrales al motor de contenedores; evaluación con la definición de terminado del Plan; T-22 como referencia de orden y nivel; EF Core en los ejemplos, con el Knowledge de esqueletos SQL como contraste; el panel; y el tema piloto T-N1.1.2. Vencían el mar 8/12 a las 12:00.*

Tampoco deberían tener vencimiento: INFRA todavía no tiene en su plan la ejecución de la creación del material teórico y los ejercicios.

> **[MC]** Se lo avisé a la sesión el lun 7/12 a las 23:11, para que no las tome como aceptadas. Quedan abiertas, como las preguntas.

> **[MC]** Al mar 8/12, a la 01:09, el PO no objetó ninguna. Las ve de nuevo en la revisión de la mañana, con el temario completo (§8).

## 6. Mejoras al temario, las guías, cómo se escriben y el árbol del repo

*El texto de cada punto es del PO: de las 21:03 y, en la 6.6 a la 6.8, de las 21:06, las 21:13, las 23:01, las 23:09, las 23:16, las 23:28, las 23:40 y la 01:02. El detalle marcado [MC] lo verificó Mi-Claudia en el temario 1.4, en Lab-E2E y en Lab-Documentos.*

### 6.1 Una guía para el que pasa del mapa-simple al SDD

Es lo de la §2: alguien que viene del mapa-simple y de pronto tiene que diseñar mediante SDD. Para él quería construir el temario y después la guía.

> **[MC]** Hoy no hay una unidad que haga ese paso. El N8 arranca en la spec. Propuesta: una unidad puente entre el N7 y el N8, con el mapa en dos niveles de la §2.2. En las guías, es la apertura de la guía 5 (§6.6).

### 6.2 Agentes, skills y memoria dentro del foco C

> **[MC]** El N8, §1.4, dejó fuera «sistemas multiagente, orquestación y agentes especializados por capa», porque el Plan no los pide. Con la respuesta de la §2 entran, en forma práctica: qué va en la memoria, qué skill corresponde a cada fase y qué subagente investiga o revisa.

### 6.3 El novato que tampoco conoce el mapa-simple

Me imagino que el grupo de programadores nuevos parte de una base que tampoco conoce, metodológicamente, el mapa-simple. Tiene que empezar a identificar qué preguntas hacerse para saber qué hacer, y encontrar criterio suficiente para aplicar.

Por eso también dejé una PoC de relevamiento vial, `Relevamiento-Tramos-Viales-V1` (en `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales.Documentacion/ia-db/README.md`). Sirve de vehículo para ir armando toda la cadena de razonamiento que el desarrollador novato tiene que ir formando, para poder aplicar esos marcos metodológicos.

> **[MC]** El temario ya usa la PoC como caso de estudio (el organismo vial) y la cita en casi todos los núcleos. Cada núcleo tiene su cadena de preguntas. Lo que falta es recorrer la PoC entera, de punta a punta: ver §6.5.

### 6.4 Clean contra el modelo vista, servicio y DAL

Por otro lado está el temario de .NET con dependencias Clean: cómo se identifica la capa de aplicación, cómo se identifican las clases. Creo que se puede hacer un comparativo con el modelo vista/servicio/DAL, con sus modelos de persistencia, para recalcar las problemáticas y cómo estructurar el código en la arquitectura Clean.

> **[MC] Lo que encontré y una forma de armarlo:**
> - **El N1 no tiene esa comparación.** Busqué el esquema clásico en capas, DAL y MVC, y no aparecen.
> - **Primero, los problemas del esquema conocido.** Por ejemplo: todo depende de la base; el modelo de persistencia llega hasta la pantalla; la regla de negocio queda repartida entre servicios; y para probar hace falta la base.
> - **Después, cómo Clean los ordena, con preguntas para identificar cada pieza:**
>   - «¿Qué quiere hacer el usuario?» lleva al caso de uso, en la capa de aplicación. El N1 ya tiene esta pregunta, la n.º 7.
>   - «¿Qué regla vale siempre, se guarde como se guarde?» lleva al dominio.
>   - «¿Con qué se guarda o se consulta?» lleva a la infraestructura, que implementa el puerto.
> - **Para el mismo caso:** el alta de un tramo, escrita primero en el esquema clásico y después en Clean.

### 6.5 La integración general en las dos líneas

> **[MC]** La PoC conviene recorrerla completa dos veces, del problema al código Clean: una con el mapa-simple, la línea tradicional, y otra con SDD y agentes. Así el novato arma la cadena de razonamiento y compara. Hoy el temario conduce E1 → E2 por las dos vías, pero no como un recorrido completo y comparable.

### 6.6 Las guías de estudio: dónde van y cómo se estructuran

Todos estos temarios serían la base para construir las guías de estudio y los ejemplos en el repo `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio`, agregando el temario final. Lo interesante sería encontrar una propuesta que estructure estas guías de estudio, y que a esas guías se les aplique el Profile `Study-Guide-Documentation.md`.

> **[MC] Lo que hay hoy:**
> - **El repo de guías está vacío:** sólo un README («Guias-Y-Ejemplos»), del commit inicial del 18/10.
> - **El Profile** está en `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`. El pedido original lo cita como `/IA/IA.Prompts/…`, una ruta que ya no existe.
> - **El Profile pide seis piezas:** marco de referencia (escenarios, contextos y actores, definidos una sola vez), mapa conceptual («estoy acá → qué aplico»), un documento por tema, métodos y marcos, anexos y README con la ruta de lectura.
> - **Cada documento temático tiene seis partes:** definición (qué es, qué problema resuelve, qué no es), aplicación por escenario, ejemplos concretos, preguntas guía, criterios de calidad y un anexo con una plantilla comentada.
>
**Cuatro guías principales.** Yo pensaba en guías principales: una de arquitectura .NET y las consecuentes, donde se explican las dos metodologías mediante el desarrollo de la arquitectura .NET. La primera serían los fundamentos; las demás usan como medio de ejemplo la arquitectura .NET Clean.

La segunda sería la guía de pruebas unitarias, de integración y E2E, con el mismo estilo de relato. Es un tema que estuve trabajando en Lab-E2E (`LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md`). Después va la guía de desarrollo tradicional, y la última es la de desarrollo con SDD usando spec. Esta última se puede partir en dos: una parte donde se desarrolla, con spec, el diseño del software bajo la arquitectura .NET Clean de la guía 1, y una segunda parte con las specs para las pruebas E2E y unitarias.

> **[MC] Por qué cierra.** El temario ya lo dice: «N1 es la arquitectura que B y C construyen de dos maneras», y «SDD es otro proceso para construir la misma arquitectura Clean» (temario 1.4). Con las pruebas en segundo lugar, las dos metodologías llegan a su paso de verificación con las pruebas ya aprendidas.

**Dos guías más.** Ya que mencionás la asistencia de IA: hace falta otra guía, complementaria a la de arquitectura .NET, que trate la capa de IA (*IA Layer*), que va combinada con aplicaciones conversacionales. Sería una guía más.

¿Incluiste conceptos elementales de agentes, orquestación, skills y memoria? Tal vez necesitemos una guía que se anteponga a la de SDD con estos temas.

Y una cosa más: no es tanto spec, es más bien SDD. La spec es la unidad que caracteriza al SDD tradicional.

> **[MC] Sobre los conceptos elementales:** hasta ahora estaban sólo como piezas prácticas del ciclo: qué hace la memoria, la skill o el agente en cada paso (§2.2 y §6.2). Los conceptos en sí, y la orquestación, no, porque el N8 los dejó fuera (§1.4). Por eso hace falta la guía nueva.

> **[MC] Cómo quedan las guías.** La de agentes y la de capa de IA comparten los conceptos de modelo, contexto, herramienta, agente y memoria. Para que tengan un solo lugar dueño (§6.7), la de agentes va antes que las dos. En la de SDD, la IA ayuda a construir el software; en la de capa de IA, la IA está dentro del software. Los nombres dicen SDD y no spec: la spec queda como el artefacto.
>
> | Guía | Núcleos del temario | Qué hace |
> | --- | --- | --- |
> | 1 · Arquitectura .NET Clean | N1, con N2 (persistencia), N3 (Web API) y N4 (interfaz) como sus capas | Los fundamentos. Abre con la comparación contra vista, servicio y DAL (§6.4) |
> | 2 · Pruebas: unitarias, de integración y E2E | N5 | Qué prueba lleva cada capa de la guía 1, y cómo se escribe |
> | 3 · Desarrollo tradicional | N7 | Construye la arquitectura de la guía 1, con las pruebas de la guía 2, siguiendo el mapa-simple |
> | 4 · Agentes, orquestación, skills y memoria | Nuevo | Los conceptos elementales: modelo, contexto, herramientas, agente, orquestación, skill y memoria. Cierra con seis frameworks y un ejemplo común que los contrasta. Sirve a la 5 y a la 6 |
> | 5 · Desarrollo con SDD, parte 1: el diseño | N8 | La arquitectura de la guía 1, construida con SDD y con lo de la guía 4. Abre con el puente desde la guía 3: el mapa en dos niveles (§2.2) |
> | 5 · Desarrollo con SDD, parte 2: las pruebas | N8 con N5 | De los criterios de la spec a las pruebas unitarias y E2E |
> | 6 · Capa de IA y aplicaciones conversacionales | Nuevo | Complementa la guía 1: la IA dentro de la aplicación .NET, con su diseño conversacional y su forma de medirla. Usa la 1, la 2 y la 4 |
>
> Las guías 1, 3 y 5 son los focos A, B y C del pedido original. La 2 sube a guía principal el N5, que era un tema derivado. **La 4 y la 6 no tienen núcleo en el temario:** la nueva versión tiene que sumárselos.

> **[MC] Lo que ya hay para las guías 4 y 6** (verificado el 7/12):
> - **Para la 6, dos guías autocontenidas de Lab-Documentos,** en `Guides/IA/Dot-Net-Integration-AI-Layer-Guide/`: la de integración de una capa de IA en .NET y la de diseño conversacional. Traen ejemplos, demos y conocimientos, que hoy están en la base IA.Knowledge.Base. Son generales y académicas; la guía 6 las aplica al caso vial.
> - **El asistente de Lab-E2E es un ejemplo funcionando:** una capa de IA en una web Blazor, con su medición por batería, pares a ciegas y juez (índices 14 y 15 de su base). La guía 6 tiene así su propia forma de probar, distinta de la de la guía 2.
> - **Para la 4,** `Guides/IA/Claude-Guide/` de Lab-Documentos: la guía general de Claude Code, con reglas, memoria, conocimiento y organización del trabajo, y la de metodologías. `Guides/IA/SDD-Guide/` sirve a la 5.
> - **Ya hay una lámina hecha como las que propone el PO:** la LD-01 de la guía de capa de IA, la arquitectura conversacional. Tiene su definición, su SVG, su generador y una tabla de preguntas. Es un método para todas las láminas (§6.8).

**Los frameworks, en la guía 4.** Sumar a la guía 4, como unidades, el uso de frameworks, y mencionar:
- **LangChain:** framework para desarrollar aplicaciones basadas en modelos de lenguaje, herramientas, memoria y agentes.
- **Agents SDK:** probablemente se refiere a OpenAI Agents SDK, aunque la anotación no permite identificar al fabricante con certeza.
- **Semantic Kernel:** framework de Microsoft para integrar modelos de IA, agentes, herramientas y procesos de orquestación en aplicaciones.
- **BMAD Method:** organización de agentes especializados, roles, tareas y workflows.
- **Agent OS:** estructura de especificaciones, documentación, estándares y tareas.
- **Agent Skills Standard:** organización de habilidades reutilizables mediante carpetas y archivos `SKILL.md`.

Una sección por cada uno y, después, un ejemplo simple por cada uno, con una o dos tareas. Que el ejemplo sea común, para contrastar cada uno con los demás.

> **[MC] Me parece muy bien, y entra al final de la guía 4:** primero los conceptos, después los frameworks, que se leen con esos conceptos. Cómo los ordenaría:
> - **Los seis son de dos familias, y la guía lo dice al abrir:**
>   - **Para construir agentes, con código:** LangChain, Agents SDK y Semantic Kernel. El agente vive dentro de la aplicación. Esta familia la retoma la guía 6.
>   - **Para organizar a los agentes que desarrollan:** BMAD Method, Agent OS y Agent Skills. Son carpetas, archivos y reglas que lee un agente de código, como Claude Code. El agente trabaja sobre el proyecto. Esta familia la retoma la guía 5: BMAD y Agent OS son, cada uno a su modo, formas de SDD.
> - **Tres unidades:** los frameworks para construir agentes, con una sección por cada uno; los marcos para organizar agentes de desarrollo, también con una sección por cada uno; y el ejemplo común con el contraste.
> - **Las seis secciones responden lo mismo y en el mismo orden:** qué es y quién lo mantiene, qué resuelve, cómo nombra los conceptos de la primera parte, cómo se instala con versión fija, su ejemplo, y cuándo conviene y cuándo no. Así se comparan sección contra sección.
> - **El «Agents SDK».** El texto no deja seguro el fabricante. Propuesta: la sección trata el OpenAI Agents SDK, que es el que circula con ese nombre, y presenta al lado el Claude Agent SDK, que es el motor de Claude Code ofrecido como biblioteca. Si el PO prefiere uno solo, se elige al escribir la sección.
> - **Semantic Kernel ya tiene sucesor, y la casa ya tomó posición.** La guía de capa de IA de Lab-Documentos registra que Microsoft presenta a Microsoft Agent Framework (MAF) como sucesor directo de Semantic Kernel y de AutoGen, con su versión 1.0 del 3/4/2026. Esa guía enseña Microsoft.Extensions.AI y MAF, y deja Semantic Kernel sólo para quien migra (§10.7 y su ejemplo 14). Propuesta: la sección se llama «Semantic Kernel y su sucesor, Microsoft Agent Framework», y el ejemplo se hace con MAF, con la forma de Semantic Kernel al lado, como en el ejemplo 14. Así la guía 4 no contradice a la 6.
> - **LangChain y el OpenAI Agents SDK no son de .NET:** son de Python y de JavaScript. Para agentes, LangChain se apoya en LangGraph, y la guía de capa de IA ya explica por qué LangGraph no es una opción .NET (su capítulo 10). Esos dos ejemplos van en Python, en su carpeta, y entran a `Ejemplos.sln` como archivos de la solución; se corren desde la terminal, con su README. Es parte del contraste: el concepto es el mismo y cambia el lenguaje.

> **[MC] Lo que ya hay en la casa para esta parte** (verificado el 8/12, en Lab-Documentos):
> - **Agent Skills:** la guía de metodologías de Claude Code explica la skill y su `SKILL.md` (§3), y la compara con el agente definido y el servidor MCP (§6). Esa comparación es la de herramienta, skill y agente de la primera parte de la guía 4.
> - **Semantic Kernel y MAF:** la guía de capa de IA, con su cuadro comparativo de marcos (§10.1) y el ejemplo 14, que escribe la misma herramienta en Semantic Kernel y en Microsoft.Extensions.AI.
> - **LangGraph:** la misma guía explica cuándo se lo llama desde .NET, por HTTP. En su mesa están los insumos del PO sobre agentes con LangGraph.
> - **BMAD Method y Agent OS:** no hay nada en la casa. La mesa los estudia desde su documentación.

> **[MC] El ejemplo común: un asistente de inspección de tramos,** con datos inventados del caso de estudio, como pide la condición de la §3. Dos tareas:
> - **Consultar:** «¿Qué defectos abiertos tiene el tramo T-12?». El agente usa una herramienta que lee los datos.
> - **Registrar:** «Anotá un bache en el km 3,2 del mismo tramo». El agente usa otra herramienta para guardar, y la memoria de la conversación para saber cuál es «el mismo tramo».
>
> Los seis ejemplos tienen **los mismos datos, el mismo enunciado y la misma verificación:** las dos respuestas esperadas y el registro guardado. Sólo cambia el framework. Cómo se ve en cada familia:
> - **En la de construir,** el ejemplo es el asistente funcionando: dos herramientas, un agente y su memoria, hecho con LangChain, con el Agents SDK y con MAF.
> - **En la de organizar,** el ejemplo es construir ese mismo asistente con un agente de código:
>   - con BMAD, los roles dejan las dos historias, la arquitectura y el código;
>   - con Agent OS, la misión del producto, los estándares, la spec de la función y sus tareas;
>   - con Agent Skills, una skill por tarea, cada una en su carpeta con su `SKILL.md`.
> - **La diferencia más fina se ve en la tarea de registrar.** En la familia de construir, registrar es una herramienta: una función que el agente llama. En Agent Skills es una skill: instrucciones que el agente lee y sigue. Es la diferencia entre herramienta y skill de la primera parte, vista en el mismo caso.
> - **El contraste va en una tabla,** `Comparacion.md`: una fila por framework y una columna por concepto de la primera parte. Dice dónde se definen el agente, la herramienta, la orquestación, la memoria y la skill, qué archivos deja cada uno y cuándo conviene. La tabla repasa la guía entera.
> - **Cada ejemplo deja su salida capturada** (`SALIDA.md`). Los de la familia de organizar necesitan un agente de código, en general con suscripción. Con lo que dejan, las historias, la spec o el `SKILL.md`, y con la conversación capturada, se estudian aunque no se corran.
> - **El modelo, local donde se pueda.** Lab-E2E usa Ollama: sin claves ni costo para el estudiante. Donde el framework no lo admita, la sección dice qué clave hace falta.
> - **Versión fija y fecha de verificación en cada sección.** Estos frameworks cambian rápido; el paso de Semantic Kernel a MAF lo muestra.
> - **El asistente es la semilla de la guía 6.** Allí crece dentro de la aplicación .NET, con su diseño conversacional y su medición. El estudiante reconoce el caso y ve qué se suma.
> - **Suma seis ejemplos a construir,** más la carpeta común, a los 62 que ya tenía el temario.

> **[MC] Lo que ya hay para la guía 2** (verificado el 7/12):
> - **El N5 del temario ya se apoya en Lab-E2E.** Cita su base de conocimiento y sus guías en Lab-Documentos, en `Guides/Testing/Lab-E2E.WebBlazor-Guides/`. Son el panorama de pruebas automatizadas, las pruebas unitarias según la capa y la serie E2E, desde la guía del principiante hasta «Del requerimiento al caso».
> - **El estilo de relato ya existe.** Cada documento de la serie E2E abre con «De qué va», «Para quién» y «Qué deja». Además, la serie tiene un mapa del conjunto que dice qué documento es dueño de cada tema. Puede ser el molde de todas las guías.
> - **Hay que evitar la copia vieja.** En Lab-Documentos hay dos copias de la serie E2E. La vigente es `Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/`. La de `Guides/Testing/E2E-Guide/` es la vieja: usa los nombres anteriores al renombre del 18/9 (índice 07, §6, de la base de Lab-E2E).
> - **Un hilo une las guías 1 y 2: la prueba depende de la capa.** Es el mapa del N5:
>   - las reglas llevan pruebas unitarias, sin base ni pantalla y con dobles;
>   - el caso de uso expuesto en la API, integración en proceso;
>   - la regla que vive en la base, integración contra PostGIS real;
>   - la promesa de la pantalla, bUnit o E2E.

> **[MC] Dos cosas que cambian en el temario:**
> - **La E2E sube de nivel.** El N5 la marca opcional porque el Plan de Trabajo no la nombra (U-N5.5). Propuesta: completa en la guía, y opcional para los practicantes mientras el Plan no la pida.
> - **La integración contra PostGIS hay que construirla.** El Plan la pide, «contra PostgreSQL con PostGIS real». Lab-E2E no la tiene, porque usa SQLite. El N5 la deja como ejemplo a construir (EJ-N5.8).

> **[MC] Una mejora: que la guía 3 también cierre con sus pruebas.** La guía 5 tiene una parte de pruebas. Si la 3 cierra con la suya, las dos se comparan paso a paso. La diferencia queda a la vista:
> - en la línea tradicional, los casos salen de la tarea 8 del Plan y de los criterios de aceptación de la historia (U-N5.6 y U-N5.7);
> - en la de SDD, salen de la matriz criterio → prueba, y cada prueba generada se ve en rojo antes de aceptarse (U-N5.8 y U-N8.4).

> **[MC] Lo que queda por ubicar, con una propuesta:**
> - **N6** (contenedores, Git y CI) y **N9** (mapas y GIS) no son capas ni metodologías. Sus temas van en dos guías complementarias, cada tema en su sección dueña (§6.7 y §6.8), y las guías los usan en el paso donde hacen falta:
>   - el CI, en la guía 2, donde las pruebas corren en cada integración (U-N5.8), y en las guías 3 y 5, en la construcción;
>   - los contenedores, donde se levanta la base;
>   - los mapas, en el escenario del tramo de las guías 3 y 5.
> - **N10** no es una guía. Es el método con que se escriben todas: fija la forma común y sus lectores son los autores (§6.7).

> **[MC] Rutas de lectura:**
> - **El novato:** 1, 2 y 3; después, 4 y 5 si va a trabajar con SDD.
> - **El que ya conoce el ciclo tradicional y pasa a SDD:** 1, 2, 4 y 5.
> - **El grupo que integra IA en la aplicación:** 1, 2, 4 y 6.
> - **La PPS:** la que fija su plan, con las marcas de nivel (§4).
> - **Para consultar un tema suelto:** el mapa conceptual lo lleva, por pregunta, a la sección dueña del tema (§6.7).
>
> La PoC de tramos viales es el hilo de las guías 3 y 5: el mismo caso, por dos caminos (§6.5).

> **[MC] La estructura del repo,** carpeta por carpeta, está en la §6.8. **Por qué encaja con el Profile:** la parte «preguntas guía» de cada documento es el método de preguntas y respuestas del PO, y la pieza «métodos y marcos» es justo donde van sus dos comparaciones.

### 6.7 Cómo se escriben: mesas por capítulo, revisión e integración

Se podrían trazar todas las guías en base a los temarios. Luego, con mesas especializadas, se redacta cada capítulo y se le aplica una mesa de revisión. Finalmente, una mesa revisa todas las guías y les da coherencia, cohesión e integración de todas las temáticas, pero sin que los temas pierdan su identidad, de modo que sirvan para consulta o referencia de cada tema.

> **[MC] Me parece el camino, y tiene un antecedente en la casa.** La base de conocimiento de Lab-E2E se hizo así: escritura por índice, verificación adversarial de cada uno, integración y una crítica final (su manifiesto de generación). Una propuesta de etapas:
>
> | Etapa | Qué hace | Qué deja |
> | --- | --- | --- |
> | 0 · Trazado | Lleva los temarios a las guías: los capítulos, qué unidades del temario cubre cada uno, sus ejemplos y sus fuentes. Cada núcleo ya trae su sección «Insumos para la segunda instancia» | El índice de las guías, con la tabla capítulo → unidades, y el borrador de la lámina de cada una. Lo aprueba el PO antes de escribir |
> | 1 · Piloto | Un capítulo pasa por todas las mesas. Puede ser el tema piloto ya elegido, T-N1.1.2 | El molde de capítulo y una medida real de lo que cuesta cada uno |
> | 2 · Escritura | Una mesa especializada por guía: arquitectura .NET, pruebas, Scrum, agentes, SDD y capa de IA | Los capítulos, con las seis partes del Profile |
> | 3 · Revisión por capítulo | Una mesa contrasta cada capítulo con sus fuentes y con el código, y comprueba que cumpla el Profile | Cada capítulo corregido |
> | 4 · Integración | Una mesa lee todas las guías juntas y revisa el vocabulario común, las remisiones entre guías, el hilo de la PoC y el glosario | Las guías integradas y el mapa del conjunto |
>
> **Cómo conservan su identidad los temas,** que es lo que cuida la etapa 4:
> - **Cada tema tiene un solo lugar dueño:** su sección en la guía que le toca. Los demás lo nombran en una línea y remiten a él, sin volver a explicarlo. La serie E2E de Lab-Documentos lo resuelve así, con su tabla de dueños por tema.
> - **Cada capítulo se lee solo.** Abre con qué es, para quién es, qué deja y qué hay que saber antes.
> - **El marco de referencia se define una sola vez,** como pide el Profile: los escenarios, los actores y los contextos.
>
> **Tres sumas:**
> - **Un lector novato en las mesas:** alguien que lea como el destinatario y marque dónde se pierde. Una mesa de especialistas tiende a escribir para otros especialistas.
> - **Las guías se escriben con el método que enseñan.** El trazado es la spec, los capítulos son las tareas y la revisión es la verificación contra los criterios. Así la guía 5 tiene su propio ejemplo vivo.
> - **Las preguntas de consulta son los criterios de aceptación del conjunto.** La mesa de integración comprueba que cada pregunta real tenga su recorrido (§4).
>
> **El costo:** son varias mesas por guía. La sesión estima cada etapa y la carga a INFRA antes de lanzarla.

### 6.8 El árbol del repo de guías: la teoría y los ejemplos

¿Cómo quedaría el árbol de archivos tentativo en `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio`, donde van a estar las guías con el material teórico, y cómo se estructuran ahí los ejemplos?

> **[MC] Una propuesta tentativa.** Sale del Profile, de la forma que fija el N10 y del caso de estudio del temario (temario, §6 y §7). La ajusta el trazado (§6.7, etapa 0).

```text
Documetacion.Referencia-GuiasEstudio/
├── README.md                        ← el contenido y las tres rutas de lectura
├── CHANGELOG.md
├── global.json                      ← un solo SDK para todos los ejemplos
├── Directory.Packages.props         ← las versiones fijas de los paquetes
│
├── 00-Temario/                      ← el temario final
├── 01-Marco-De-Referencia/
│   ├── Escenarios.md                ← E1 a E7, definidos una sola vez
│   ├── Contextos.md                 ← C1 a C5
│   ├── Actores.md
│   └── Caso-De-Estudio.md           ← el organismo vial y los incrementos I0 a I7
├── 02-Mapa-Conceptual/
│   ├── Mapa-Del-Conjunto.md         ← qué documento es dueño de cada tema
│   ├── Estoy-Aca-Que-Aplico.md      ← entradas por escenario, contexto, artefacto y pregunta
│   ├── Preguntas-De-Consulta.md     ← «¿cómo diseño la capa de aplicación?» → las secciones que la responden
│   ├── Mapa-Simple.md               ← con mapa-simple.png
│   ├── Mapa-En-Dos-Niveles.md       ← producto y porción (§2.2)
│   └── Lamina-Del-Conjunto.png      ← las guías, los complementos y las rutas de lectura
├── 03-Metodos-Y-Marcos/
│   ├── Clean-Frente-A-Vista-Servicio-DAL.md
│   └── Tradicional-Frente-A-SDD.md
│
├── Guias/                           ← LA TEORÍA: una carpeta por guía
│   ├── 01-Arquitectura-NET-Clean/
│   │   ├── Arquitectura-NET-Clean.md    ← el documento autocontenido, con su índice
│   │   ├── Lamina-Stack.png             ← el stack, con sus explicaciones
│   │   ├── Plantilla-ADR.md
│   │   └── Images/                      ← las imágenes que usa el documento
│   ├── 02-Pruebas/
│   │   ├── Pruebas.md
│   │   ├── Lamina-Stack.png             ← el mismo stack, con la prueba que lleva cada capa
│   │   ├── Plantilla-Caso-De-Prueba.md
│   │   └── Images/
│   ├── 03-Desarrollo-Tradicional/
│   │   ├── Desarrollo-Tradicional.md
│   │   ├── Lamina-Workflow.png          ← el workflow al estilo del mapa-simple
│   │   ├── Plantilla-Historia-De-Usuario.md, Plantilla-Plan-De-Pruebas.md
│   │   └── Images/
│   ├── 04-Agentes-Orquestacion-Skills-Memoria/   ← primero los conceptos; al final, los seis frameworks
│   │   ├── Agentes-Orquestacion-Skills-Memoria.md
│   │   ├── Lamina.png                   ← modelo, contexto, herramientas, agente, orquestación, skill y memoria, y dónde los pone cada framework
│   │   ├── Plantilla-CLAUDE.md, Plantilla-Agente.md, Plantilla-Skill.md
│   │   └── Images/
│   ├── 05-Desarrollo-Con-SDD/           ← parte 1, el diseño; parte 2, las pruebas
│   │   ├── Desarrollo-Con-SDD.md
│   │   ├── Lamina-Workflow.png          ← como el mapa-simple, pero para SDD: el mapa en dos niveles (§2.2)
│   │   ├── Plantilla-Spec.md, Plantilla-Plan.md, Plantilla-Tasks.md
│   │   └── Images/
│   ├── 06-Capa-IA-Conversacional/
│   │   ├── Capa-IA-Conversacional.md
│   │   ├── Lamina-Arquitectura-Conversacional.png   ← como la LD-01 de Lab-Documentos
│   │   └── Images/
│   ├── Complemento-Entorno-Contenedores-Git-CI/
│   │   ├── Complemento-Entorno-Contenedores-Git-CI.md
│   │   ├── Lamina.png                   ← la lámina conceptual
│   │   └── Images/
│   └── Complemento-Mapas-Y-GIS/
│       ├── Complemento-Mapas-Y-GIS.md
│       ├── Lamina.png
│       └── Images/
│
├── Ejemplos/                        ← LOS EJEMPLOS PUNTUALES, uno por carpeta
│   ├── Ejemplos.sln                 ← abre todos de un tirón en Visual Studio
│   ├── README.md                    ← el catálogo: id, qué demuestra, estado, dónde está y qué tema lo usa
│   ├── 01-Clean/                    ← los de la guía 1 (N1 a N4); en la solución, la misma carpeta
│   │   └── EJ-N1.11-…/
│   │       ├── README.md            ← qué demuestra, precondiciones, cómo se corre y resultado esperado
│   │       ├── src/
│   │       ├── tests/
│   │       └── SALIDA.md            ← la salida capturada y el SDK con que se obtuvo
│   ├── 02-Pruebas/                  ← N5
│   ├── 03-Tradicional/              ← N7
│   ├── 04-Agentes/                  ← el id de cada ejemplo lo da el núcleo nuevo
│   │   ├── 00-Comun/                ← los datos inventados, el enunciado de las dos tareas y la verificación
│   │   ├── 01-LangChain/            ← Python
│   │   ├── 02-Agents-SDK/           ← Python
│   │   ├── 03-Agent-Framework/      ← C#, con la forma de Semantic Kernel al lado
│   │   ├── 04-BMAD/                 ← lo que dejan los roles, y la conversación capturada
│   │   ├── 05-Agent-OS/             ← misión, estándares, spec y tareas
│   │   ├── 06-Agent-Skills/         ← una carpeta por skill, con su SKILL.md
│   │   └── Comparacion.md           ← la tabla de contraste
│   ├── 05-SDD/                      ← N8
│   ├── 06-Capa-IA/
│   └── Complementos/                ← N6 y N9
│
├── Integracion/                     ← EL CASO DE ESTUDIO, de punta a punta
│   ├── ID-1-Compromiso-Desde-Cero/  ← E1 → E2 → E4, con una etiqueta de git por incremento, de I1 a I5
│   ├── ID-2-Misma-Porcion-B-Y-C/
│   │   ├── B-Tradicional/           ← el hilo de la guía 3: historias, backlog, plan de pruebas y código
│   │   ├── C-Con-SDD/               ← el hilo de la guía 5: CLAUDE.md, skills, agentes, specs, código y pruebas
│   │   └── Comparacion.md           ← la tabla diferencial (EJ-N8.10)
│   ├── ID-3-Tramo-En-El-Mapa/       ← Bloque 1: E1 → E3
│   └── Pruebas-De-Concepto/         ← PdC-1 a PdC-8, cada una con su estado
│
└── Anexos/
    ├── Listas-De-Verificacion/
    └── Glosario.md                  ← las plantillas van con su guía
```

**Un documento por guía.** ¿No es mejor un documento autocontenido, con índice, tal como los venía redactando?

> **[MC] Sí, y así queda. Cómo se organiza la teoría:**
> - **Una carpeta por guía,** con su documento autocontenido y su índice, su lámina, sus plantillas y sus imágenes. El documento sigue el estilo de las guías que viene escribiendo el PO, por ejemplo las de pruebas de Lab-E2E, y se lee de punta a punta sin saltar a otro archivo.
> - **Adentro, el capítulo es la unidad y la sección es el tema.** El id del temario va en el título de cada sección, por ejemplo «T-N1.1.2 Solución, proyecto y referencia», y así los enlaces apuntan a un ancla estable. Cada tema conserva las siete partes de la plantilla del N10. Sus datos, que son el nivel, los escenarios y los ejemplos, van en una línea al empezar la sección.
> - **Autocontenido sin duplicar.** Cuando una guía usa algo de otra, como el marco o un tema de pruebas, lo resume en una o dos líneas y remite a su sección dueña.
> - **Los capítulos de pruebas de las guías 3 y 5 aplican los temas de la guía 2,** cada uno a su línea.
> - **La guía 1 es la más larga:** tiene 30 de las 60 unidades. Si en un solo documento queda inmanejable, se parte en cuatro, uno por capa, cada uno autocontenido. Lo decide el piloto, que mide el largo real de un capítulo.
> - **Las mesas no editan el mismo archivo a la vez.** Cada una escribe su capítulo en un archivo de trabajo del repo `.Documentacion`, y la mesa de integración lo arma en el documento de la guía.
> - **Cambia una regla del N10.** Decía «cada tema es un documento con frontmatter». Ahora el frontmatter es uno por guía. Va en la nueva versión del temario.

**Una lámina por guía.** Te propongo esa estructura, agregando láminas conceptuales y, en cada módulo, su carpeta propia de imágenes. La lámina permite entender todo el conjunto de temas, como lo hace el mapa-simple.

> **[MC] Me parece muy bien.** La lámina es el mapa conceptual de cada guía, que es una de las piezas del Profile, y el Profile pide «diseñar el mapa antes de escribir las piezas». Algunas sumas:
> - **La lámina se hace primero.** Su borrador entra en el trazado (§6.7, etapa 0) y el PO la aprueba antes de que se escriba la guía. Es el índice visual del documento.
> - **Las láminas hermanas comparten el dibujo.** La de pruebas usa el mismo stack de la guía 1 y marca qué prueba lleva cada capa. La de SDD sigue el mismo recorrido que la tradicional, con el mapa en dos niveles (§2.2). Así se comparan de un vistazo.
> - **Una lámina del conjunto,** en `02-Mapa-Conceptual/`: las guías, los complementos y las rutas de lectura, para el que llega por primera vez.
> - **Cada lámina va con su fuente editable al lado,** como la LD-01 de Lab-Documentos (§6.6), y con su explicación en texto dentro del documento. La fuente permite corregirla sin rehacerla. El texto sirve al que lee sin la imagen, como pide la regla de doble audiencia del Profile.
> - **En PNG, no en BMP:** GitHub muestra el PNG, y el BMP de 25 MB del mapa-simple no.
> - **Las plantillas van con su guía,** como propuso el PO para la de SDD. La del ADR va en la 1; la del caso de prueba, en la 2; la de la historia y la del plan de pruebas, en la 3; las de `CLAUDE.md`, agente y skill, en la 4, que es la dueña de esos conceptos; y las de spec, plan y tasks, en la 5. En `Anexos/` quedan el glosario y las listas de verificación.
> - **Cambia otra regla del N10.** Decía «mermaid en lugar de imágenes, salvo que no haya alternativa». Las láminas son esa excepción; los diagramas chicos dentro del documento pueden seguir en mermaid.

> **[MC] Cómo se organizan los ejemplos:**
> - **Hay tres clases, como en el temario** (§7): los puntuales van en `Ejemplos/`; las integraciones parciales y demostrativas, en `Integracion/`; y las pruebas de concepto, junto a ellas.
> - **La teoría y el ejemplo se enlazan por id.** El frontmatter de cada tema lista sus ejemplos, y el catálogo de `Ejemplos/README.md` dice qué tema usa cada uno. Un ejemplo no explica teoría: remite al tema.
> - **Lo existente se cita, no se copia.** El catálogo nombra los 64 ejemplos existentes con su ruta y su revisión, como ya hace el temario; así manda el código de origen.
>   - **Una excepción:** lo que sólo está en el workspace, como `LAB/capturas/` o `LAB/Conceptos-DI/`, no lo ve un pasante desde GitHub. Eso se trae al repo, con su procedencia.
> - **Lo que hay que construir se construye acá.** Son 62 ejemplos, uno por carpeta, y cada uno con su salida capturada. Todos usan el SDK de `global.json`, que es el que declara el frontmatter.
> - **La integración crece por incrementos.** Es una solución que avanza de I1 a I5, con una etiqueta de git en cada incremento. Cada capítulo enlaza el estado del código en su punto, sin copias por incremento.

> **[MC] Para verlos en Windows con Visual Studio:**
> - **Una solución para todos los ejemplos: `Ejemplos/Ejemplos.sln`.** Los abre de un tirón, con carpetas de solución iguales a las del disco: una por guía y, dentro, un ejemplo por carpeta.
> - **Los nombres de proyecto llevan el id del ejemplo.** Visual Studio no acepta dos proyectos con el mismo nombre en una solución, y muchos ejemplos tendrían un «Domain» o un «Tests».
> - **Los ejemplos sin código entran como archivos de la solución,** para verlos igual desde el explorador. Por ejemplo, una historia de usuario del N7 o un proyecto de QGIS del N9.
> - **Las pruebas que piden una base o un navegador llevan una categoría.** Así se pueden correr de un tirón todas las demás. Es una lección de Lab-E2E: no correr la solución entera cuando hay suites que necesitan algo levantado.
> - **Nombres de carpeta cortos,** porque Windows limita el largo de las rutas, y un `.gitattributes` para los finales de línea.
> - **La integración lleva una solución por aplicación:** la del ID-1, y la B y la C del ID-2. Son aplicaciones completas que repiten los mismos proyectos, y no conviven en una sola solución.

> **[MC] Lo que no va en este repo, y lo que hay que ver antes:**
> - **El trabajo de las mesas queda en el repo `.Documentacion`,** como hoy: las bitácoras, los expedientes y las versiones del temario. Al repo de guías va sólo el material terminado.
> - **Antes de la primera publicación,** hay que ver si el repo de guías es público o privado. Si es público, no puede llevar nada privado de los repos que cita.

## 7. Lo que sigue

Te pido que vayas redactando en `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Plan-De-Desarrollo.md`, para ejecutar luego el plan completo, y de paso le damos forma (§2).

> **[MC] Un orden posible, para que la sesión lo evalúe y lo ajuste:**
> 1. **Esta devolución:** las respuestas, el mapa en dos niveles y las mejoras de la §6.
> 2. **El Plan de Desarrollo** en `OUTPUTs/`, que la sesión redacta con esto.
> 3. **Una nueva versión del temario.** Suma la unidad puente (6.1), el comparativo (6.4), la integración en las dos líneas (6.5), las seis guías con dos núcleos nuevos, para la 4, con sus unidades de frameworks, y para la 6 (6.6), la E2E en la guía 2, un documento y una lámina por guía (6.8), y la ruta de la PPS con sus marcas de nivel (§4).
> 4. **El trazado de las guías y el borrador de sus láminas,** que aprueba el PO (6.7, etapa 0).
> 5. **El piloto:** un capítulo por todas las mesas, con T-N1.1.2.
> 6. **La escritura y la revisión por capítulo,** en el repo de guías, con la estructura de la §6.6. Van en el orden de las guías, porque cada una se apoya en las anteriores.
> 7. **La integración de todas las guías** (6.7, etapa 4).
> 8. **Para los pasantes:** este material, en versión preliminar, sirve para la reunión que tiene pendiente el PO (planificador 50 y 51).
>
> **Un detalle práctico:** el mapa-simple es un BMP de 25 MB y GitHub no lo muestra. Una copia en PNG, junto al original, lo haría visible en el repo.
>
> **Lo que sigue esperando al PO:** la revisión de la mañana del mar 8/12, con el temario completo y el prompt de construcción; ahí ajusta o da el OK (§8). Las tres preguntas están respondidas (§2 a §4), y las seis decisiones, sin objeción por ahora (§5).

## 8. Para mañana: el temario completo y el prompt de construcción

La idea es completar el temario y, con ese temario, construir las guías con sus ejemplos y el ejemplo integrador.

Te dejo el prompt `PROMPTs/DEVs/Features/Crear-Temario/Redaccion-Guias-Y-Ejemplos.md` como base para lanzar la construcción del material teórico, o guías de estudio, junto con sus ejemplos y el ejemplo integrador. Tomá este plan y ese prompt base: editá el prompt a partir del prompt inicial (`Establecer-Planificacion-Y-Temario.md`) y terminá de ajustar la guía en base a esta devolución.

Quiero leer mañana temprano el temario completo y el prompt que va a construir el material teórico, sus ejemplos y el ejemplo integrador. Mañana reviso todo: ajusto o mando el OK para que empiece.

> **[MC] Qué queda para leer mañana temprano, mar 8/12:**
> 1. **Una nota corta, para leer primero:** qué cambió, qué quedó abierto y qué decide el PO, con enlaces a lo demás.
> 2. **El temario completo,** en una versión nueva, con todo lo de esta devolución (§7, paso 3): las preguntas respondidas; las seis guías, con sus dos núcleos nuevos, el de la guía 4 con sus frameworks y el de la 6; la unidad puente, el comparativo y la integración en las dos líneas; la E2E en la guía 2; un documento y una lámina por guía; y la ruta de la PPS con sus marcas de nivel.
> 3. **El Plan de Desarrollo,** en `OUTPUTs/Plan-De-Desarrollo.md` (§7, paso 2).
> 4. **El prompt de construcción editado,** `Redaccion-Guias-Y-Ejemplos.md`. El PO autoriza a la sesión a editarlo.
>
> **Nada de la construcción arranca antes del OK del PO:** ni el trazado, ni el piloto, ni las mesas de escritura.

> **[MC] Las preguntas, una por una:**
> - **L-1, el nivel del foco C:** respondida (§2 y §4). Va completo en la guía; las marcas de nivel van sólo en la ruta de la PPS.
> - **L-2, los asistentes de IA:** respondida (§3). Sí, sin datos reales de SigmaVial ni del organismo.
> - **L-5, el plan que ordena el temario:** respondida (§4). Las guías se ordenan por tema; el plan de la PPS sólo da su ruta de lectura.
> - **Las seis decisiones técnicas:** el PO no objetó ninguna (§5). Las ve de nuevo en la revisión.
> - **L-3 y L-4 están en el temario (§10), pero no en el informe:** el motor de contenedores de las estaciones Windows del organismo, y si los tutores evalúan con la definición de terminado. Las responden el organismo y los tutores, no el PO. No frenan: coinciden con dos de las seis decisiones, los ejemplos neutrales al motor y la evaluación con la definición de terminado, y siguen así como propuesta. Si el PO ya sabe alguna, la responde en la revisión.

> **[MC] Lo que vi en el prompt base, para ajustarlo al editarlo:**
> - **El contexto quedó en una línea,** que apunta a esta devolución. Del prompt inicial faltan los insumos: el relevamiento de SigmaVial, el Plan de Trabajo, Lab-Documentos, Lab-E2E y Lab-Ideas.Iniciales, con `Relevamiento-Tramos-Viales-V1`. Hay que sumar el temario nuevo y su expediente, el 0001.
> - **Las solicitudes todavía piden crear el temario,** que ya está hecho. Ahora tienen que pedir la construcción: las seis guías y los dos complementos (§6.6), los ejemplos puntuales con su `Ejemplos.sln` (§6.8) y la integración, del ID-1 al ID-3 con las pruebas de concepto (§6.5 y §6.8). Con las etapas de la §6.7: trazado, que aprueba el PO; piloto; escritura; revisión; e integración.
> - **La ruta del mapa-simple no existe:** apunta a `Guias-Y-Ejemplos/…/Crear-Temario-Guias-Ejemplos/INPUTs/`. La vigente es `Crear-Temario/INPUTs/mapa-simple.bmp`.
> - **Dos reglas cambian con esta devolución.** «Un documento por tema específico» pasa a ser un documento autocontenido por guía, con su índice (§6.8). Y los gráficos en mermaid admiten la excepción de las láminas.
> - **La mesa suma especialistas:** en agentes y frameworks de IA, para la guía 4; en capa de IA y diseño conversacional, para la 6; y un lector novato que lea como el estudiante (§6.7).
> - **Falta el destino:** el repo `Documetacion.Referencia-GuiasEstudio`, con el árbol de la §6.8. Los borradores de las mesas van en el `.Documentacion`, en `OUTPUTs/Bitacoras-Redaccion/`, que ya existe. Antes de publicar, hay que ver si el repo es público o privado.
> - **«No inventar» alcanza a los frameworks:** versión fija y fecha de verificación en cada sección (§6.6).
> - **El prompt inicial se invocaba con ultracode, y este no.** Cómo se lanza lo decide el PO con el OK.

> **[MC] El costo.** La construcción es grande y todavía no está en el plan de INFRA (§1 y §5). Junto con el prompt, la sesión deja su estimación por etapa, para que INFRA la ubique cuando el PO dé el OK. Completar el temario y editar el prompt esta noche va con el pase de la sesión, como siempre.

---

## Anexo A: borrador del PO, literal (lun 7/12, hasta las 20:18)

Incluye el informe de la sesión, que el PO pegó al principio, y sus comentarios debajo de cada pregunta.

`````markdown

## Respuesta a preguntas


El temario está terminado y verificado, y quedan tres preguntas para vos. Los anexos del Profile (glosario, listas de verificación, README con ruta de lectura y mapa «estoy acá → qué aplico») se hacen el lunes 7/12 a la mañana.

**Lo que se entrega**
- **El temario:** [Tematrio-Descripcion-Contenido-Metologias.md](GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md), versión 1.4.
  - Tiene 60 unidades y 191 temas en los tres focos: Clean en .NET, desarrollo tradicional y SDD.
  - Los derivados son UI y flujo de usuario, testing, contenedores con Git y CI, y mapas y GIS.
  - Trae 126 ejemplos (64 existentes y 62 a construir), el método de preguntas y respuestas, un caso de estudio y el plan de la segunda instancia, que es donde se escribe el material.
- **Diez documentos de detalle**, uno por núcleo, en [ARTIFACTs/Temas/](GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/ARTIFACTs/Temas/).
  - Un revisor los comparó contra sus fuentes: de 761 citas abiertas, 743 sostenían, y las otras se corrigieron.
  - Yo comprobé con comandos que no falta ninguna unidad, tema ni ejemplo.
- **El registro de la mesa:** el [expediente](GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/), con 9 folios, y las [bitácoras](GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/README.md), que se pueden retomar desde donde quedaron.

**Veredicto:** aprobado con deuda.
- No hay errores graves ni se rompió ninguna de tus restricciones.
- Dos preguntas quedan respondidas en parte: faltan el «qué no es» de 57 temas y la pregunta propia de 23. Eso se escribe en la segunda instancia, que es cuando se produce el material.

**Algo que conviene que sepas.** El índice del Plan avisa que el corte T-22 ya no es el último estado: después vino un plan T-24, y la vía de la PPS se cayó en favor de la nota *ad honorem*. El temario usa T-22 sólo como referencia de orden y de nivel, y lo aclara.

**Preguntas para vos.** Vencen el miércoles 9/12 a las 12:00 y ya le llegaron a Mi-Claudia.

- Sobre 
```
1. **Nivel del foco C (SDD).** El Plan no lo nombra. Entendí que querés las tres miradas, así que recomiendo que lo mínimo sea esencial (la spec del alta de tramo y la verificación contra la spec) y el resto opcional. ¿Va así?
```

ayudame con tus preguntas, no deberias tener vencimietnos, hasta que no te responda no podrias continuar .

la pregunta 1. del Nivel del foco C (SDD) , yo te pase una referencia, pero quería basarme en el SDD standar con el uso de spect , van las nociones de agentes, skill, memory - es decir mediante claude - pero tengo dudas de como es metodlogicamente la ejecución del ciclo de diseño del software  , algo como lo que arme con  GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/INPUTs/mapa-simple.bmp , ahi fusiones varias metodologias  usando preguntas y respuestas simples para ubicarme en la fase de diseño , que opinas. 

queres ir redando en `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Plan-De-Desarrollo.md` para ejecutar luego el plan completo , y de paso le damos forma 


- Sobre 
```
2. **Asistentes de IA.** ¿El marco del trabajo, sea la PPS o la nota *ad honorem*, permite usarlos? Recomiendo que sí, sin datos reales de SigmaVial ni del organismo.
```

- Sobre
```
3. **Plan que ordena el temario.** Las opciones son T-22, T-24 o lo que siga a la nota. Recomiendo T-22, que es como está escrito hoy.
```

**Decisiones técnicas tomadas.** Quedan en el monitor de Mi-Claudia y vencen el martes 8/12 a las 12:00; si no intervenís, siguen como están:
- los ejemplos no dependen de un motor de contenedores en particular;
- la evaluación usa la definición de terminado del Plan;
- los ejemplos usan EF Core. El Knowledge de esqueletos SQL que nombraste quedó como contraste, porque es para SQL Server y el Plan fija PostgreSQL;
- el tema piloto es T-N1.1.2 (solución, proyecto y referencia).

No hice commit de nada.
`````

## Anexo B: pedido del PO a Mi-Claudia

Lun 7/12/2026, 20:44.
> bien, ahora sigamos con esto , es de la sesión Activos-Viales, dijo que ten envio a vos las preguntas, yo ya arme algo `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md` , me ayudas a darle forma a esas respuestas para devolver

Lun 7/12/2026, 20:55.
> esta analizando mapa-medio.png, es interesante mi idea era hacer un similar para el diseño mediante sdd estandar con spec , yo estoy usando este material como referencia `mapa-medio.png`  estoy basandome en estos apuntes  `https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course` podes consultarlo 
> 
> que te parece?

Lun 7/12/2026, 21:03.
> bueno si te fijas el mapa-medio.png, esta claro el ciclo de desarrollo del software, ahora que cambia respecto al uso de spec? , como  son los pasos, que preguntas me hago para identificar que paso debo aplicar, como construyo los agentes?, imagina que es alquien que viene de mapa-medio.png y de pronto tiene que empezar a diseñar mediante spec - y de ahi queria contruir el temario para luego crear una guía para ese tipo de desarrollador que empieza a desarrollar - 
> 
> me imagino que el grupo de programadores, nuevos parte de base que no conoce tampoco metodologicamente mapa-medio.png - que tiene que empezar a identificar que preguntas hacerse para saber que hacer y encontrar criterior suficiente para aplciar, por eso tambien deje una PoC de relevamiento vial  (`/LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales.Documentacion/ia-db/README.md`)para que sirva de vehiculo o medio para ir armando toda la cadena de razonamiento que el desarrollador novato tiene que ir formando para poder aplicar esos marcos metologicos - por otro lado esta el temario de .net con dependencias clean - como dientifica la capa de aplicación , como identifica las la clases - comparativametne creo que se peude hacer un coparativo al modelo vista/servicio/dal con sus models de persistencia , para recalcar las problematicas y como estructurar el codigo en la arquitectura clean
> 
> que opinas, como quedo todo el conjunto de tareas de cara a plantear el material bibliografico a construir mas sus ejemplos y ejemplo de itnegración general para las dos lineas siguiendo metodologias tradicionales y metodlogias mediante spect?

Lun 7/12/2026, 21:04.
> si suma , anda sumando y dandole forma al documento, no solo responder las preguntas sino tambien aportar mejoras y planificar lo que sigue

Lun 7/12/2026, ~21:06.
> mira, todos estos temarios serian la base para construir las guias de estudios y ejemplos en `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio` agregando el temario final - lo interesante sería encontrar una propuesta que estrcture estas guias de estudio , donde a esas guias se les aplique esta regla `/IA/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md``

Lun 7/12/2026, 21:13.
> y yo pensaba en tres guias  principales - una de arquitectura .net y dos consecuentes , donde se explcian ambas metdologias mediante el desarrollo de la arquitectura .net -- la primera serían fudnamentos, la segunda los fundamentos usan como medio de ejemplo la arquitectura .net clean . que te parece

Lun 7/12/2026, 23:01.
> bueno ahi esta el probleam un tema que estuve trabajando en `/LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md` fue el tema de E2E , se podria crear la segunda guia con lo relativo a prueba unitaria, e2e e integración, con el mismo estilo de relato-  y leugo sumar la guia de desarrollo traudicional  , y la ultima la guia de desarrollo con sdd usando spec, - en esta ultima se puede partir en dos la guia donde se desarrolla el diseño de software bajo la arquitectura .net bajo la arquitectura clean(tratado en la guia 1) con spec y la segunda parte los spec para las pruebas E2E , pruebas unitarias.
>
>
> se podría trazar todas las guias en base a los temarios y luego con mesas especializadas y redactando cada capitulo y luego aplicar una mesa de revisión - y finalmente una mesa que revise todas las guias, le de coherencia y cohección e integración de todas las tematicas, pero que no pierdan la identidad los temas tal que sirva para consulta o referencia de cada tema
>
>
> que te parece?

Lun 7/12/2026, 23:09.
> ok , me gusta tu esquema , como quedaria el arbol de archivos tentativo en `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio` donde van a estar las guias con el material teorico y como vas a estructurar los ejemplos ahí tambien?

Lun 7/12/2026, ~23:11.
> no deberia tener vencimiento?, porque INFRA no tiene todavia en su plan la ejecución de la creación el material teorico y los ejercicios

Lun 7/12/2026, 23:16.
> no es mejor un documento autocontenido, no delta con indice tal como los venia redactando?, la carpeta de ejempos y la de integración parece bien - porque despues en windows con visualtudio podria ir viendo los ejemplos  y anliazandolos - pregunto podrias poner un sln a nivel Ejemplos para abrir todo de un tiron y los ejemplos diversos agrupos por carpetas como lo mostras ahi

Lun 7/12/2026, 23:28.
> podes hacer algo como
>
> ```
> Guias/
> ├── 01-Arquitectura-NET-Clean.md
>  |        ├──  Images   > imagenes png incluidos en los documentos.
>  |        ├──  Arquitectura-NET-Clean.md
>  |        └──  Lamina-Stack.png          lamina stack con explicaciones
>  |
> ├── 02-Pruebas
>  |        ├──  Images   > imagenes png incluidos en los documentos md
>  |        ├──  Pruebas.md
>  |        └──  Lamina-Stack.png          lamina stack con explicaciones
>  |  
> ├── 03-Desarrollo-Tradicional
>  |        ├──  Images   > imagenes png incluidos en los documentos md
>  |        ├──  Desarrollo-Tradicional.md
>  |        └──  Lamina-Workflow.png        >  workflow al estilo mapa-simple.bmp
>  |
> ├── 04-Desarrollo-Con-SDD-Spec             ← parte 1, el diseño; parte 2, las pruebas
>  
>
> |        ├──  Images   > imagenes png incluidos en los documentos md
>  |        ├──  Desarrollo-Con-Spec.md
>  |        ├──  Plantilla-Spec.md , Plantilla-Agente, etc.
>  |        └──  Lamina-Workflow.png        > tipo con mapa-simple.bmp pero para sdd
>
>  |
> ├── Complemento-Entorno-Contenedores-Git-CI
>  |        ├──  Images   > imagenes png incluidos en los documentos md
>  |        ├──  Complemento-Entorno-Contenedores-Git-CI.md
>  |        └──  Lamina.png        > Lamina conceptual
>  |
> ├── Complemento-Mapas-Y-GIS
>  |        ├──  Images   > imagenes png incluidos en los documentos md
>  |        ├──  Complemento-Mapas-Y-GIS.md
>  |        └──  Lamina.png        > Lamina conceptual
>
> ```
>
> te propongo esa estructura agregando laminas conceptuales y cada modulo su carpeta propia de imagenes, -- esta lamina permite entender todo el conjunto de temas como lo hace mapa-simple.bmp
>
> que opinas? , vas retroalimentando el documento? decime en que quedaron las dos preguntas faltantes

Lun 7/12/2026, 23:40.
> sabes una cosa que ya mencionas la idea de asistencia IA, - es neceario hacer una segunda guia complementaria a la de arquitectura .net  y tratar lA Layer que va combinado aplicaciones conversacionales -  seria una guia mas 
>
> sobre los asistentes de IA - si bola!, es un tema que hay que introducirlo en las curriculas, y me parecio super importante aprovechar este trabajo,  - aunque la facultad en mentalidad esta super atrasada, mis alumnos no se pueden quedar atras,  por eso te iba apreguntar si incluiste conceptos elementales en  agentes, orquestación, skill, mamory - tal vez necesitemos hacer una guia que se anteponga a la de SDD con estos temas. - y una cosa mas no es tanto spec, es mas bien SDD, el spec es la unidad que caracteriza al SDD tradicional. -
>
> calculo que la segunda, y la primera pregunta se resuelven con esto: los pibes que la pps tienen un plan de trabajo acotado en tiempos acotados - pero la idea de estas guias que sirvan de referencia tal que ante un tema que traten ellos pueden consultar y trabajar como si fuera una guia tutora , ya que se basa en estandares de la industria, - eso no quita que ellos terminen no consultando todos los puntos tratados, tal vez solo usen ellos el 20%, pero tal vez un segundo grupo se sumen y necesite desarrollar integración con IA, - como las guias pretenden ser totalmente armonica y donde hay una continuidad y complementación de tema pueden perfectamente basarse en estas guias y ejemplos, - o tal vez necesiten un tema puntual tal como decir ¿Como diseño la capa de aplicación como traduzco los backlog funcionales en clases c# en que layer van?

Mar 8/12/2026, 01:02.
> podrias sumar en esa guia 4 , como unidades uso de framework y mencionar 
> ```
> - LangChain: framework para desarrollar aplicaciones basadas en modelos de lenguaje, herramientas, memoria y agentes.
> - Agents SDK: probablemente se refiere a OpenAI Agents SDK, aunque la anotación no permite identificar al fabricante con certeza.
> - Semantic Kernel: framework de Microsoft para integrar modelos de IA, agentes, herramientas y procesos de orquestación en aplicaciones.
> - BMAD Method	Organización de agentes especializados, roles, tareas y workflows.
> - Agent OS	Estructura de especificaciones, documentación, estándares y tareas.
> - Agent Skills Standard	Organización de habilidades reutilizables mediante carpetas y archivos SKILL.md.
> ```
>
> podes hacer una sesión por cada uno y luego incluir un ejemplo simple por cada uno con una o dos tareas , que el ejemplo sea comun para poner contraste entre cada uno respecto al otro

Mar 8/12/2026, 01:09.
> bueno fijate si tenes todo lo necesario - si las preguntas quedaron resueltas, - la idea es completar el temario y luego con ese temario construir esas guias con sus ejemplos y ejemplo integrador, - te dejo el prompt `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/Redaccion-Guias-Y-Ejemplos.md`  para que lo use como base para lanzar la construcción del material teorico o guias de estudio  juntos con sus ejemplos y guias - pasale todo esto a Activos-Viales para que tome ese el plan y el prompt base, edite este prompt a partir del prompt inicial - y termine de ajustar la guia en base  a `/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md`
>
> ordena todas estas ideas antes de enviarselas a Activos-Viales y luego se las envia de tal maneara que mañana temprano pueda leer el temario completo y el prompt que va a construir el material teorico o guias de estudios , sus ejemplos y ejemplo integrador - mañana reviso todo , ajusto o mando el ok para que empiece
