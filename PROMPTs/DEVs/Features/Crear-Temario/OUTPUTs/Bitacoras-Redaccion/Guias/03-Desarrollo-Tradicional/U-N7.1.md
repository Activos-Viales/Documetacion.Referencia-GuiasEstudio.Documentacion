<a id="u-n7-1"></a>
## U-N7.1 Disciplinas, marcos y «tradicional»

Marca PPS: esencial (Análisis de Negocio, Gestión de Producto y Dirección de Proyectos, en [T-N7.1.1](#t-n7-1-1)) · opcional (Ingeniería de Sistemas e Ingeniería de Procesos) · complementario ([T-N7.1.2](#t-n7-1-2) a [T-N7.1.4](#t-n7-1-4))<!-- etapa 6: ART §5.3.1, fila U-N7.1 (L984) -->

**Qué es.** Antes de escribir la primera historia o la primera tarea, el equipo tiene que saber quién mira cada parte del problema del organismo y qué cosa le ordena el trabajo. Esta unidad da ese mapa: seis disciplinas que estudian dimensiones distintas del mismo problema; los marcos de trabajo, como Scrum, que organizan el trabajo pero no dicen cómo investigar; el contraste entre la forma de trabajo «tradicional» y la de Scrum; y las seis etapas del recorrido que va del problema a la mejora continua. La palabra «tradicional» tiene dos sentidos en esta guía, y [T-N7.1.3](#t-n7-1-3) los separa.

**Para quién.** El practicante que empieza la práctica profesional supervisada (PPS), de cualquiera de los tres perfiles del Plan de Trabajo (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->), y que todavía no escribió código. Sirve en el escenario E7 del marco, «Del problema a las tareas del equipo» ([Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->): qué hay que construir, en qué orden y con qué criterio, antes de programar. Es la primera unidad de la guía, y la ruta de la PPS la lee, en su parte esencial, al principio de las primeras 16 horas<!-- etapa 6: ART:L451 -->.

**Qué deja.** Clasificar los entregables de las tareas 1 a 4 del Plan de Trabajo por la disciplina que los estudia, y decir de cada pieza del trabajo si la fija el marco o la aporta una disciplina. Se comprueba con la prueba de identificación sobre cinco entregables del Plan: dada la pregunta, nombrar el concepto y su vecino<!-- etapa 6: ART U-N7.1, «Evaluación: identificación»; N7 §4 U-N7.1 -->. Esta unidad no ejercita ningún punto de la definición de terminado.

**Qué hay que saber antes.** Ninguna unidad. Del marco de referencia, el caso de estudio ([§1](#mr-caso)<!-- etapa 6 -->), el escenario E7 ([§2](#mr-escenarios)<!-- etapa 6 -->), el contexto C1, que es el método, tradicional (B) o SDD (C) ([§3](#mr-contextos)<!-- etapa 6 -->), y las tres líneas A, B y C ([§7](#mr-lineas)<!-- etapa 6 -->).

**Temas.** [T-N7.1.1 Seis disciplinas](#t-n7-1-1) · [T-N7.1.2 Disciplina no es marco](#t-n7-1-2) · [T-N7.1.3 Tradicional frente a Scrum](#t-n7-1-3) · [T-N7.1.4 Seis etapas del recorrido](#t-n7-1-4)

<a id="t-n7-1-1"></a>
### T-N7.1.1 Seis disciplinas

Marca PPS: esencial (Análisis de Negocio, Gestión de Producto, Dirección de Proyectos) · opcional (Ingeniería de Sistemas, Ingeniería de Procesos); Ingeniería de Software se marca en las guías que enseñan sus prácticas · Escenarios: E7 · Ejemplos: ninguno

#### 1. Resumen ejecutivo

**Qué se aprende.** A nombrar las seis disciplinas que estudian un problema de desarrollo de software, y a decir cuál de ellas produce cada entregable del caso.

**Qué se necesita.** El caso de estudio del marco y la lista de entregables de las tareas 1 a 4 del Plan de Trabajo, que se cita en la parte 4.

El problema del caso —registrar la red vial y lo que cuelga de cada tramo, sabiendo quién cargó qué y cuándo— no se resuelve con una sola mirada. Hay que entender qué necesita la oficina que carga y la que consulta, decidir qué producto lo resuelve y en qué orden crece, repartir horas y vigilar riesgos, partir el sistema en piezas, construirlo y probarlo. Cada una de esas miradas es una disciplina, con sus preguntas y sus técnicas. Las seis trabajan sobre el mismo problema y al mismo tiempo; no son pasos. Esta sección da la lista, un criterio para reconocer qué disciplina habla en cada entregable, y la marca: tres sostienen el compromiso de la PPS y dos son opcionales.

#### 2. Definición

Un término de apoyo: un **entregable** es lo que una tarea del Plan de Trabajo tiene que producir y alguien verifica (una minuta, un catálogo, una lista priorizada). Las tareas del Plan se numeran del 1 al 10 y se llaman «tarea n del Plan» ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->).

**¿Quién estudia cómo convertir las necesidades de una organización en soluciones?**

**Respuesta: el análisis de negocio, la disciplina que define las necesidades de la organización y recomienda soluciones que le den valor.**

Resuelve que el equipo no empiece por la pantalla. El IIBA, la asociación internacional de analistas de negocio, la define en su guía de conocimiento (*BABOK Guide*) como «The practice of enabling change in the context of an enterprise by defining needs and recommending solutions that deliver value to stakeholders»: la práctica de habilitar un cambio en una organización definiendo sus necesidades y recomendando soluciones que den valor a los interesados. En el caso, lo hace la tarea 1 del Plan, cuyo entregable es «Minuta, guion y entrevistas, proceso actual con geometría y consulta rápida, glosario»<!-- etapa 6: PA:L384 -->. **Qué no es:** un marco de trabajo; el análisis de negocio dice cómo averiguar la necesidad, no en qué reuniones ni en qué períodos se trabaja ([T-N7.1.2](#t-n7-1-2)). Tampoco es la gestión de producto: el análisis define la necesidad y recomienda soluciones; la gestión de producto decide qué producto se hace con eso y en qué orden crece.

**¿Cómo se llama cada campo de estudio que mira una sola dimensión de un problema, con sus propias preguntas y técnicas?**

**Respuesta: una disciplina; esta guía trabaja con seis.**

Resuelve que todo lo que no es código no quede metido en una sola bolsa («lo de análisis»). Cada disciplina responde una pregunta distinta sobre el mismo problema. **Qué no es:** un orden de trabajo. Las disciplinas no se suceden: el orden lo dan las etapas del recorrido, que se ven en [T-N7.1.4](#t-n7-1-4) (es un tema vecino, no un prerrequisito). Tampoco es un marco de trabajo, como Scrum, que organiza el trabajo sin decir cómo estudiar cada parte ([T-N7.1.2](#t-n7-1-2)).

La lista de las seis y lo que estudia cada una es criterio de esta guía: sale de un temario de estudio que no está publicado, y entre las fuentes públicas abiertas para esta guía, la única con una definición oficial es la del análisis de negocio, citada arriba.

| Disciplina | Qué estudia | En el caso | Marca PPS |
| --- | --- | --- | --- |
| Ingeniería de Sistemas | Cómo descomponer un problema complejo en subsistemas, requisitos, componentes e interfaces, con trazabilidad y verificación | Ninguna tarea del compromiso la pide como entregable propio | opcional |
| Ingeniería de Software | Los procesos, técnicas y modelos para construir software de manera sistemática: requisitos, diseño, implementación, pruebas y gestión de la configuración | La arquitectura y el código (guía 1), las pruebas (guía 2), el entorno y el control de versiones (complemento de Entorno) | se marca en esas guías |
| Análisis de Negocio | Las necesidades de una organización y cómo convertirlas en soluciones: el problema, los interesados, el relevamiento, las historias de usuario y las reglas de negocio | Las entrevistas y el proceso actual de la tarea 1; las historias de la tarea 2 ([U-N7.3](#u-n7-3)) | esencial |
| Gestión de Producto | Cómo definir, orientar y hacer evolucionar un producto: la visión, el objetivo del producto, la priorización y el valor entregado | La visión y el objetivo de la etapa ([U-N7.2](#u-n7-2)); la lista priorizada de la tarea 4 ([U-N7.5](#u-n7-5)) | esencial |
| Dirección de Proyectos | Cómo organizar y controlar un proyecto para alcanzar sus objetivos: hitos, planificación, dependencias, riesgos, recursos y cronogramas | Los Encuentros, que son los puntos de control del Plan fijados por horas, y los riesgos de la tarea 4 ([U-N7.7](#u-n7-7)) | esencial |
| Ingeniería de Procesos | Cómo modelar, analizar, mejorar y automatizar procesos | El compromiso releva el proceso actual (tarea 1), pero no lo rediseña | opcional |

Otras disciplinas cercanas —la ingeniería de requisitos, el diseño de la experiencia del usuario, la ingeniería de calidad, la gestión de riesgos— no tienen unidad propia en esta guía, porque el Plan no las nombra como disciplinas: algunas de sus prácticas aparecen como entregables de la tarea 4 (los riesgos; las métricas de rendimiento, usabilidad y mantenibilidad). Se buscaron esos cuatro nombres en el cuerpo y los anexos del Plan, sin distinguir mayúsculas, y ninguno aparece; como control, *riesgo* aparece 14 veces y *usabilidad*, 9. La búsqueda dice qué no nombra el Plan, no qué no se practica<!-- etapa 6: N7 §1.4 (R1 §7); grep -oi sobre PC y PA, 2026-12-09; PC:L340 -->.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Leer el problema del organismo por disciplina antes de escribir la primera historia: quién pregunta qué, y qué entregable sale de cada pregunta | C3, el alcance: el compromiso descansa en tres disciplinas esenciales; Sistemas y Procesos no sostienen ninguna tarea del compromiso |
| E1, E2 | El alta del tramo y la del bacheo son el producto de varias miradas a la vez: la historia (análisis de negocio), su lugar en la lista (producto), su hora en el plan (proyectos) y su código (software). La sección no agrega una práctica propia en estos escenarios | — |
| E3 a E6 | No aplica: la edición de la geometría desde QGIS, la demostración en otra computadora y la extensión opcional usan las mismas disciplinas, y esta sección no tiene una práctica propia en ellos | — |

E1 a E7 son los escenarios del marco y C1 a C5, sus contextos ([Marco de referencia, §2 y §3](#mr-escenarios)<!-- etapa 6 -->).

En C1, las disciplinas son las mismas con el método tradicional (línea B) y con SDD (línea C). Cambia dónde arranca cada línea: la B parte de un problema y lo releva y prioriza; el ciclo de SDD (Spec Kit) parte de una funcionalidad que alguien ya trae, y no releva ni prioriza<!-- etapa 6: Rediseno-N8 §2, T-N8.0.1; §5, fila «Punto de partida» -->. Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->; aquí no se explica.

#### 4. Ejemplos concretos

**Ejemplos: ninguno.** El temario no le asigna un ejemplo a esta sección. Su material son los entregables del Plan de Trabajo de la PPS, que se citan textuales<!-- etapa 6: PA:L384-L387 -->:

| Tarea del Plan | Entregable |
| --- | --- |
| 1 | «Minuta, guion y entrevistas, proceso actual con geometría y consulta rápida, glosario» |
| 2 | «Dominio, fuentes de datos, catálogo v1, historias» |
| 3 | «Arquitectura y ADR, diccionario v1, convenciones; informe preliminar del estudio» |
| 4 | «Lista priorizada, plan con orden de integración, riesgos, métricas, matriz de permisos» |

(ADR es el registro de una decisión de arquitectura; lo enseña la guía 1.)

**Dos filas resueltas**, como modelo; las demás se clasifican en las preguntas guía. La clasificación es criterio de esta guía.

| Entregable | Disciplina que lo estudia | Pregunta que responde | Quién lo usa después |
| --- | --- | --- | --- |
| Entrevistas (tarea 1) | Análisis de Negocio | ¿Qué necesita quien carga, quien consulta y quien corrige la geometría? | Las historias de la tarea 2 ([U-N7.3](#u-n7-3)) |
| Riesgos (tarea 4) | Dirección de Proyectos | ¿Qué puede impedir que la porción llegue al Encuentro? | El plan por horas ([U-N7.7](#u-n7-7)) |

Un entregable puede tener más de una disciplina: la lista priorizada la ordena la gestión de producto, pero el «plan con orden de integración» que la acompaña es de la dirección de proyectos. Si una fila admite dos, se anotan las dos con la parte que mira cada una.

#### 5. Preguntas guía

- ¿Qué disciplina produce el «catálogo v1» de la tarea 2, y cuál lo usa después para escribir código?
  *Pista:* la columna «Qué estudia» de Análisis de Negocio («el relevamiento») y la de Ingeniería de Software («implementación»), en la tabla de la parte 2.
- La tarea 4 junta cinco entregables. ¿Qué disciplina estudia cada uno? Alguno no es de producto ni de proyectos.
  *Pista:* toda la columna «Qué estudia» de la tabla de la parte 2, y el párrafo que sigue a las filas resueltas de la parte 4.
- Un compañero propone: «primero hacemos análisis de negocio, después producto y al final proyectos». ¿Qué le contestás?
  *Pista:* el «qué no es» del segundo bloque de la parte 2.
- ¿Por qué Ingeniería de Procesos es opcional si la tarea 1 releva el «proceso actual»?
  *Pista:* la fila de Ingeniería de Procesos en la tabla de la parte 2: compará «Qué estudia» con «En el caso».
- ¿Cuándo no aplica? Cuando el trabajo es tan chico que una sola persona lo entiende, lo decide y lo construye en una tarde, como un guion que renombra archivos: las miradas siguen ahí, pero nombrarlas no cambia ninguna decisión (criterio de esta guía).
  *Pista:* el problema que resuelve el segundo bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Las entrevistas son de análisis, y lo demás también» | «Entrevistas: análisis de negocio. Lista priorizada: gestión de producto. Riesgos: dirección de proyectos» |
| «Las disciplinas son las fases del proyecto» | «Las disciplinas son miradas simultáneas sobre el mismo problema; el orden lo dan las etapas» |
| «Scrum es nuestra disciplina» | «Scrum es el marco con que nos organizamos; las disciplinas son otra cosa» ([T-N7.1.2](#t-n7-1-2)) |

**Antipatrones.**
- **Todo es programación.** Tratar las entrevistas, la lista priorizada o los riesgos como trámites previos al código, y no como trabajo con su propio método.
- **Una disciplina, una persona.** Repartir las disciplinas como cargos. En la PPS, las tareas 1 a 4 tienen como responsables a «Los tres»<!-- etapa 6: PA:L384-L387, columna «Resp.» -->: cada practicante trabaja con varias disciplinas.
- **Confundir la disciplina con su técnica.** La historia de usuario es una técnica que usa el análisis de negocio; no es la disciplina (criterio de esta guía).

**Puntos clave.**
- Seis disciplinas miran el mismo problema desde seis lados, al mismo tiempo.
- El análisis de negocio define la necesidad y recomienda soluciones; la gestión de producto decide qué producto y en qué orden; la dirección de proyectos organiza y vigila el camino.
- Tres son esenciales para el compromiso de la PPS: Análisis de Negocio, Gestión de Producto y Dirección de Proyectos.

#### 7. Anexo

El artefacto de esta sección es la tabla de clasificación de entregables. No tiene archivo propio; se comenta aquí.

| Columna | Pregunta que la completa |
| --- | --- |
| Entregable | ¿Qué produce la tarea, con las palabras del Plan, sin resumirlas? |
| Disciplina que lo estudia | ¿Qué disciplina tiene la pregunta a la que este entregable responde? Si son dos, ¿qué parte mira cada una? |
| Pregunta que responde | ¿Qué no se sabría sin este entregable? |
| Quién lo usa después | ¿Qué unidad o qué tarea toma este entregable como entrada? |

**Lista de verificación.**
- [ ] Cada entregable está copiado del Plan sin cambiar las palabras.
- [ ] Cada fila nombra al menos una disciplina, y la pregunta que responde no nombra una tecnología.
- [ ] Ninguna fila pone a Scrum como disciplina.
- [ ] Cada fila dice quién usa el entregable después.

**Fuentes.**
- IIBA, *Business Analysis Global Standards of Practice*, cita del *BABOK Guide*: <https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/>, consultada el 2026-12-09.
- En este repositorio: `01-Marco-De-Referencia/Marco-De-Referencia.md`, §1 a §4, §7 y §9.

<a id="t-n7-1-2"></a>
### T-N7.1.2 Disciplina no es marco

Marca PPS: complementario · Escenarios: E7 · Ejemplos: EJ-N7.11 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A distinguir un marco de trabajo, que ordena quién responde por qué, cuándo se revisa y qué se mira, de una disciplina, que dice cómo se estudia una parte del problema; y a reconocer lo que Scrum deja sin decir a propósito.

**Qué se necesita.** Las seis disciplinas de [T-N7.1.1](#t-n7-1-1). Leer inglés técnico básico, o un traductor, para la fuente.

Un error común al empezar es creer que adoptar Scrum alcanza: que con Sprints, reuniones diarias y una lista ordenada el problema queda estudiado. Scrum no promete eso. Sus autores lo describen como un marco liviano e incompleto a propósito: fija responsabilidades, eventos y artefactos, y deja afuera las técnicas con que se entrevista, se escribe un requisito, se diseña o se prueba. Ese hueco lo llenan las disciplinas. Esta sección muestra la frontera con el texto de la fuente, para que el lector sepa, frente a cada pieza del trabajo, si viene del marco o de una disciplina.

#### 2. Definición

**¿Qué dice cómo organizar el trabajo, pero no cómo investigar el problema?**

**Respuesta: un marco de trabajo, como Scrum, que fija responsabilidades, eventos y artefactos, y deja afuera las técnicas.**

Resuelve cómo se coordina un equipo que trabaja sobre un problema que no se conoce entero. La Scrum Guide, la guía oficial de Scrum de Ken Schwaber y Jeff Sutherland en su versión de noviembre de 2020, lo define así: «Scrum is a lightweight framework that helps people, teams and organizations generate value through adaptive solutions for complex problems» (un marco liviano que ayuda a generar valor con soluciones adaptativas para problemas complejos), y agrega: «The Scrum framework is purposefully incomplete, only defining the parts required to implement Scrum theory» (es incompleto a propósito: define sólo las partes que hacen falta para aplicar su teoría). Las dos frases están en la sección «Scrum Definition». **Qué no es:** una disciplina. En el texto completo de la Scrum Guide no aparecen las palabras *requirement*, *user story*, *discipline*, *business analysis*, *interview* ni *test*: se comprobó con una búsqueda de esas cadenas en la página web entera (la evidencia de esta búsqueda está en la parte 4). Scrum no trae cómo entrevistar, cómo escribir un requisito ni cómo probar.

**¿Qué ocupa el lugar que el marco deja vacío a propósito?**

**Respuesta: las prácticas y técnicas de las disciplinas —la entrevista, la historia de usuario, el hito, el diagrama de Gantt—, que se usan dentro del marco sin ser parte de él.**

Resuelve de dónde salen las técnicas que el marco no da. La Scrum Guide lo prevé en la misma sección: «Various processes, techniques and methods can be employed within the framework» (dentro del marco se pueden usar distintos procesos, técnicas y métodos). **Qué no es:** parte de Scrum. El mapa del recorrido de esta guía (EJ-N7.1, ver [T-N7.1.3](#t-n7-1-3)) lo dice del hito: «El hito (Milestone) no pertenece específicamente a Scrum. Es un concepto de gestión de proyectos». La épica, la historia de usuario y el hito se enseñan en esta guía como prácticas de las disciplinas, en [U-N7.3](#u-n7-3) y [U-N7.7](#u-n7-7), y se usan dentro de Scrum.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Al leer el Plan de Trabajo y las guías, separar lo que viene del marco (período, revisión del resultado, lista ordenada) de lo que viene de una disciplina (entrevistas, catálogo, riesgos, diagrama de Gantt) | C3: el compromiso usa los análogos de Scrum que el Plan tiene; lo demás de Scrum es opcional ([U-N7.6](#u-n7-6)) |
| E1 a E6 | No aplica: la frontera entre marco y disciplina se decide una vez, al organizar el trabajo (E7); los demás escenarios la heredan | — |

#### 4. Ejemplos concretos

**EJ-N7.11 (E).** La Scrum Guide de noviembre de 2020, en PDF. Demuestra qué fija Scrum y qué deja afuera, con el texto de sus autores. Precondiciones: ninguna. Resultado esperado: el lector encuentra las tres frases citadas en la parte 2 en la sección «Scrum Definition», y arma la lista de lo que el marco fija, que la guía da por sus títulos de sección:

| Lo que fija la Scrum Guide | Títulos de sección |
| --- | --- |
| Responsabilidades dentro del equipo | «Developers», «Product Owner», «Scrum Master» |
| Eventos | «The Sprint», «Sprint Planning», «Daily Scrum», «Sprint Review», «Sprint Retrospective» |
| Artefactos | «Product Backlog», «Sprint Backlog», «Increment» |

El PDF y la página web tienen el mismo texto: se cotejaron palabra por palabra y difieren sólo en el índice, la nota de licencia, los números de página y «one-month», que el PDF corta en el guion al pasar de línea y la extracción de texto lee «onemonth». Dónde: repositorio público Lab-Documentos, `Guides/Metodologia-Agiles/Scrum-Guide/2020-Scrum-Guide-US.pdf`, en la revisión `82b2fe1`; la misma versión, en la página de la Scrum Guide.

**La búsqueda de las palabras que faltan.** Se buscaron, sin distinguir mayúsculas, las cadenas *waterfall*, *traditional*, *discipline*, *business analy*, *requirement*, *user stor*, *milestone*, *interview* y *test* en el texto completo de la página web de la Scrum Guide: ninguna aparece. Como control, *Product Owner* aparece 23 veces y *Sprint Review*, 10. La búsqueda se limita a ese texto: dice qué no nombra la Scrum Guide, no qué no existe en la práctica de Scrum.

#### 5. Preguntas guía

- Esta guía enseña historias de usuario en [U-N7.3](#u-n7-3). ¿Son parte de Scrum? ¿Cómo lo comprobás sin preguntarle a nadie?
  *Pista:* el «qué no es» del segundo bloque de la parte 2, y la búsqueda del final de la parte 4.
- ¿Qué disciplina de [T-N7.1.1](#t-n7-1-1) responde «cómo investigar el problema», que Scrum deja afuera?
  *Pista:* el primer bloque de la parte 2 de [T-N7.1.1](#t-n7-1-1).
- Un compañero dice: «Scrum no sirve, porque no dice cómo hacer las entrevistas». ¿Qué está pidiendo del marco que el marco no promete?
  *Pista:* la segunda frase de la Scrum Guide citada en el primer bloque de la parte 2.
- En el Plan de Trabajo, la tarea 2 se verifica con el «acta de Fase 1», en el Encuentro 1. ¿Esa acta viene del marco o de una disciplina?
  *Pista:* la tabla de lo que fija la Scrum Guide, en la parte 4: ¿está entre sus eventos o sus artefactos?
- ¿Cuándo no aplica? Cuando la pregunta es técnica y la responde una sola disciplina sin coordinar a nadie, como escribir una consulta a la base: el marco no tiene nada que decir sobre eso (criterio de esta guía).
  *Pista:* qué fija la Scrum Guide, en la tabla de la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Usamos Scrum, así que el problema ya está analizado» | «Usamos Scrum para organizarnos; el problema lo estudian las entrevistas y el relevamiento de la tarea 1» |
| «La historia de usuario es un artefacto de Scrum» | «La historia de usuario se usa dentro de Scrum, pero la Scrum Guide no la nombra: viene de una disciplina» |
| «Scrum es incompleto: le falta cómo probar» | «Scrum es incompleto a propósito; cómo probar lo dice la guía 2» |

**Antipatrones.**
- **El marco como receta.** Esperar que Scrum diga cómo hacer cada cosa, y concluir que «no sirve» cuando no lo dice.
- **Atribuir a Scrum lo que no dice.** Presentar la épica, la historia o el hito como piezas de Scrum. Se usan dentro del marco, pero vienen de otras disciplinas.
- **Una cita sin su fuente primaria.** Citar «lo que dice Scrum» desde un resumen o un mapa, sin abrir la Scrum Guide.

**Puntos clave.**
- Un marco organiza; una disciplina estudia.
- La Scrum Guide es incompleta a propósito y deja lugar para procesos, técnicas y métodos de afuera.
- Antes de decir «esto es de Scrum», se busca en la Scrum Guide.

#### 7. Anexo

El artefacto de esta sección es una tabla que separa, para cada pieza del trabajo, el marco de la disciplina. Se comenta aquí; no tiene archivo propio.

| Columna | Pregunta que la completa |
| --- | --- |
| Pieza del trabajo | ¿Qué nombre le da el Plan o la guía (período, entrevista, lista priorizada, Encuentro)? |
| ¿La fija la Scrum Guide? | ¿Aparece entre las responsabilidades, los eventos o los artefactos de la Scrum Guide, por su título de sección? |
| Si no, ¿de qué disciplina viene? | ¿Qué disciplina de [T-N7.1.1](#t-n7-1-1) tiene la técnica? |
| Dónde se enseña | ¿Qué unidad de esta guía, o de otra, la trata? |

**Lista de verificación.**
- [ ] Cada pieza marcada «la fija la Scrum Guide» tiene su título de sección.
- [ ] Ninguna pieza queda como «de Scrum» sin haber buscado su nombre en la Scrum Guide.
- [ ] Las piezas que no fija la Scrum Guide tienen su disciplina.

**Fuentes.**
- La Scrum Guide: Ken Schwaber y Jeff Sutherland, *The 2020 Scrum Guide*, versión de noviembre de 2020, licencia CC BY-SA 4.0: <https://scrumguides.org/scrum-guide.html>, consultada el 2026-12-09.
- EJ-N7.11: repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Metodologia-Agiles/Scrum-Guide/2020-Scrum-Guide-US.pdf`, en `82b2fe1`, consultado el 2026-12-09.
- En este repositorio: `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1), revisión `7cbcc15`.

<a id="t-n7-1-3"></a>
### T-N7.1.3 Tradicional frente a Scrum

Marca PPS: complementario · Escenarios: E7 · Ejemplos: EJ-N7.1 (E), EJ-N7.4 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer la forma de trabajo que intenta definir todo al inicio, a contrastarla con la de Scrum, y a no confundir ese sentido de «tradicional» con la línea B de esta guía.

**Qué se necesita.** [T-N7.1.2](#t-n7-1-2): qué es un marco y qué es la Scrum Guide.

Hay proyectos en los que, antes de empezar, se escribe todo: los requisitos completos, las etapas y el cronograma. Hay otros en los que se sabe hacia dónde se va, pero el camino se ajusta período a período con lo que se aprende. El mapa del recorrido que acompaña esta guía pone las dos formas lado a lado, y una guía de Lab-Documentos las compara en una tabla. Esta sección las presenta como contraste, no como juicio: cada una sirve según cuánto se sabe al empezar. Y aclara un cruce de nombres: en esta guía, «tradicional» es también el nombre de la línea B, que usa Scrum.

#### 2. Definición

Dos términos de apoyo. Un **requisito** es una condición que el sistema tiene que cumplir. Un **cronograma** es el calendario de las tareas de un proyecto.

**¿Qué forma de trabajo intenta definir al inicio todos los requisitos, las etapas y el cronograma?**

**Respuesta: la que el mapa del recorrido llama «metodologías tradicionales», y una guía de Lab-Documentos, cascada (*waterfall*): planifica completo y en detalle antes de construir, y avanza por fases que no se superponen.**

Resuelve la previsibilidad cuando lo que hay que construir se conoce de antemano y no va a cambiar. El mapa (EJ-N7.1) la resume con una frase: «En metodologías tradicionales se intentaba definir al inicio: "Estos son todos los requisitos, estas son todas las etapas, este es el cronograma."». La guía *Metodologías Ágiles y Gestión de Tareas con Jira*, de Lab-Documentos (en adelante, `JG`), la ubica en su historia, «Antes del manifiesto ágil, el modelo dominante era Waterfall (cascada)», y la describe así: «Cada fase debe completarse antes de iniciar la siguiente» (`JG` §2.3), y en su tabla comparativa (EJ-N7.4) le asigna una planificación «Completa y detallada al inicio (Big Design Up Front)» (`JG` §2.4): todo el diseño, por adelantado. **Qué no es:** Scrum, que se ve en el bloque siguiente. Y no es la **línea B** de esta guía: en el marco, «tradicional» es el nombre de la línea B: «Las disciplinas del desarrollo y Scrum, con el descenso del problema a la tarea»; la otra manera de construir es la línea C, con SDD ([Marco de referencia, §7](#mr-lineas)<!-- etapa 6 -->). La guía 3 es «tradicional» en ese segundo sentido, y usa Scrum.

**¿Qué forma de trabajo da por sentado que el conocimiento aparece mientras se trabaja, y por eso revisa el plan en cada período?**

**Respuesta: el enfoque empírico de Scrum: se decide con lo que ya se observó, y el trabajo de cada período se planifica al empezarlo, hacia un objetivo de largo plazo.**

Resuelve trabajar sobre un problema que no se conoce entero al empezar. La Scrum Guide, en su sección «Scrum Theory», dice: «Scrum is founded on empiricism and lean thinking. Empiricism asserts that knowledge comes from experience and making decisions based on what is observed»: Scrum se funda en el empirismo y en el pensamiento *lean*, que busca reducir el desperdicio, y el empirismo sostiene que el conocimiento viene de la experiencia y de decidir con lo observado. El mapa lo dice con otras palabras: «En Scrum se asume que el conocimiento aparece progresivamente: "Sabemos hacia dónde vamos, pero vamos refinando el camino mientras aprendemos."». **Qué no es:** trabajar sin plan. Se sabe hacia dónde se va: «The Product Goal is the long-term objective for the Scrum Team» (el objetivo del producto es el objetivo de largo plazo del equipo; [U-N7.2](#u-n7-2)). Y cada período arranca con un plan: «Sprint Planning initiates the Sprint by laying out the work to be performed for the Sprint» (la planificación abre el período y presenta el trabajo que se va a hacer en él). Que el detalle se planifique «solo para el sprint actual» lo dice `JG` en su tabla (EJ-N7.4, parte 4), no la Scrum Guide. La Scrum Guide busca también la previsibilidad: «Scrum employs an iterative, incremental approach to optimize predictability and to control risk» (un enfoque iterativo e incremental para mejorar la previsibilidad y controlar el riesgo).

Es un contraste, no un juicio de valor. La guía *El Manifiesto Ágil y la documentación*, de Lab-Documentos (en adelante, `MD`), lo dice sobre la documentación: el Manifiesto ágil respondía al «ciclo en cascada con fases documentales estancas», y «La crítica es al momento y al volumen, no al acto de escribir» (`MD`, «Qué problema resuelve»).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Leer el Plan de Trabajo con las dos miradas: qué fija de antemano y qué deja crecer (parte 4) | C3: el compromiso es fijo; los Bloques 1 y 2 son los incrementos que vienen después, y se entregan si se alcanzan |
| E1 a E6 | No aplica: la forma de trabajo se elige una vez, para todo el proyecto (E7); los demás escenarios la heredan | — |

#### 4. Ejemplos concretos

**EJ-N7.1 (E).** El mapa del recorrido «cómo se desciende desde una necesidad del negocio hasta las tareas que implementa el equipo». Demuestra las dos formas de trabajo lado a lado, en el recuadro del paso 5. Precondiciones: ninguna. Resultado esperado: el lector encuentra, debajo de «Paso 5: Se convierten funcionalidades en elementos del backlog», las dos columnas citadas en la parte 2, y las nombra con los términos de esta sección. El mapa usa como dominio los reclamos de un municipio; esta guía toma de él sólo la forma del recorrido, no su dominio. Sus defectos frente a la Scrum Guide se corrigen en [U-N7.6](#u-n7-6) y [T-N7.5.2](#t-n7-5-2). Dónde: en este repositorio, `02-Mapa-Conceptual/mapa-simple.png`<!-- etapa 6: revisión del commit que agrega el PNG -->.

**EJ-N7.4 (E).** La tabla «Waterfall vs. Ágil» de `JG`. Demuestra el contraste aspecto por aspecto. Precondiciones: ninguna. Resultado esperado: el lector ubica cada aspecto del caso en una de las dos columnas. Cuatro de sus nueve filas, textuales:

| Aspecto | Waterfall | Ágil |
| --- | --- | --- |
| **Planificación** | Completa y detallada al inicio (Big Design Up Front) | Progresiva: planificación detallada solo para el sprint actual |
| **Entrega** | Una sola entrega al final del proyecto | Entregas incrementales cada 1-4 semanas |
| **Gestión de cambios** | Resistidos; requieren proceso formal de change request | Bienvenidos; el backlog se reprioriza continuamente |
| **Éxito se mide por** | Cumplimiento del plan original | Valor entregado al cliente |

En la tabla, *change request* es un pedido formal de cambio; *sprint*, el período de trabajo de Scrum ([U-N7.6](#u-n7-6)), y *backlog*, la lista ordenada del trabajo ([U-N7.5](#u-n7-5)). La tabla está en una guía de métodos ágiles y describe la cascada desde ese lado: en la fila de los roles, la llama «Rígidos y jerárquicos». Se lee como contraste, no como veredicto (criterio de esta guía). Dónde: repositorio público Lab-Documentos, `Guides/Metodologia-Agiles/Scrum-Guide/ Metodologias-Agiles-Jira-Guide.md` (el nombre del archivo empieza con un espacio), §2.4, en la revisión `82b2fe1`.

**El caso con las dos miradas.** El Plan de Trabajo de la PPS no es una cascada ni un Scrum puro. Esta lectura es criterio de esta guía; las citas son del Plan:

| Lo que el Plan fija de antemano | Lo que el Plan deja crecer |
| --- | --- |
| La plataforma: «La que propone el organismo: .NET con Blazor Interactive Server, PostgreSQL con PostGIS, Leaflet con OpenStreetMap, QGIS y Docker»<!-- etapa 6: PC:L102 --> | El producto, en «tres incrementos (1.º sin datos espaciales = compromiso; 2.º y 3.º = Bloques 1 y 2)»<!-- etapa 6: PC:L340 --> |
| Los puntos de control, por horas acumuladas: los Encuentros a las 16, 32, 51 y 60 horas<!-- etapa 6: PC:L382-L389 --> | Una «Lista priorizada (compromiso, Bloques 1–3, horizonte)»<!-- etapa 6: PC:L340 --> |
| Las «Fases del ciclo de vida (análisis y relevamiento, diseño y planificación, desarrollo y pruebas, entrega y cierre) en diez tareas»<!-- etapa 6: PC:L99 -->; en ese orden, son las Fases 1 a 4 del Plan | Los Bloques, ampliaciones del compromiso: «lo de ampliación se entrega al alcanzarlo»<!-- etapa 6: PA:L380 --> |

Un Encuentro es un punto de control del Plan, fijado por horas acumuladas ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->). Las horas y los Encuentros se ven en [U-N7.7](#u-n7-7); la lista priorizada, en [U-N7.5](#u-n7-5).

#### 5. Preguntas guía

- En el Plan, ¿qué está decidido de antemano y qué se va a decidir con lo que deje el primer incremento?
  *Pista:* la tabla «El caso con las dos miradas», al final de la parte 4.
- Alguien dice: «la guía 3 es la de desarrollo tradicional, así que enseña cascada». ¿Qué confunde?
  *Pista:* el «qué no es» del primer bloque de la parte 2: los dos sentidos de «tradicional».
- ¿Por qué trabajar con Scrum no es trabajar sin plan?
  *Pista:* el «qué no es» del segundo bloque de la parte 2, con la frase de la Scrum Guide sobre la previsibilidad.
- En la tabla de EJ-N7.4, ¿qué fila describe mejor lo que pasa en el Plan con los Bloques 1 y 2?
  *Pista:* las filas «Entrega» y «Gestión de cambios», frente a la columna derecha de «El caso con las dos miradas».
- ¿Cuándo no aplica? Cuando lo decidido de antemano es fijo de verdad, como la plataforma que propone el organismo: no hay nada que descubrir período a período, y se decide una vez.
  *Pista:* la primera fila de «El caso con las dos miradas».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Lo tradicional es malo y lo ágil es bueno» | «Definir todo al inicio sirve cuando se sabe todo al inicio; si no, conviene ajustar período a período» |
| «La guía 3 es tradicional, entonces es cascada» | «La guía 3 es la línea B: disciplinas y Scrum; cascada es el otro sentido de "tradicional"» |
| «En Scrum no se planifica» | «En Scrum cada período empieza planificando su trabajo, hacia un objetivo de largo plazo conocido» |

**Antipatrones.**
- **El contraste como veredicto.** Leer la tabla de EJ-N7.4 como prueba de que una forma gana, sin mirar cuánto se sabía al empezar.
- **Un solo sentido de «tradicional».** Usar la palabra sin decir si se habla de la línea B o de la cascada.
- **El Plan como cascada.** Leer las cuatro fases del Plan como etapas que no se superponen, sin ver los tres incrementos.

**Puntos clave.**
- La forma tradicional del mapa define al inicio requisitos, etapas y cronograma; Scrum asume que el conocimiento aparece mientras se trabaja.
- «Tradicional» tiene dos sentidos: cascada, y la línea B de esta guía, que usa Scrum.
- El Plan de la PPS fija la plataforma y los puntos de control, y deja crecer el producto.

#### 7. Anexo

El artefacto de esta sección es la tabla de contraste de un proyecto real. Se comenta aquí; no tiene archivo propio.

| Columna | Pregunta que la completa |
| --- | --- |
| Aspecto | ¿Qué decisión del proyecto se mira (plataforma, alcance, puntos de control, orden del trabajo)? |
| Fijado de antemano | ¿Qué quedó decidido antes de empezar, y con qué palabras lo dice la fuente? |
| Ajustado en el camino | ¿Qué se decide con lo que deja cada período o incremento? |
| Por qué | ¿Cuánto se sabía de este aspecto al empezar? |

**Lista de verificación.**
- [ ] Cada fila cita la fuente con sus palabras.
- [ ] Ninguna fila juzga: dice qué se fijó y por qué.
- [ ] El texto dice en qué sentido usa «tradicional».

**Fuentes.**
- La Scrum Guide, secciones «Scrum Theory», «Sprint Planning» y «Commitment: Product Goal» (ver [T-N7.1.2](#t-n7-1-2)).
- EJ-N7.4: `JG`, *Metodologías Ágiles y Gestión de Tareas con Jira*, §2.3 y §2.4; `MD`, *El Manifiesto Ágil y la documentación*, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/80-Metodos-Agiles/Manifiesto-y-Documentacion.md`, «Qué problema resuelve». Repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), en `82b2fe1` (ver [T-N7.1.2](#t-n7-1-2)).
- En este repositorio: `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1), paso 5; `01-Marco-De-Referencia/Marco-De-Referencia.md`, §7 y §9.

<a id="t-n7-1-4"></a>
### T-N7.1.4 Seis etapas del recorrido

Marca PPS: complementario · Escenarios: E7 · Ejemplos: ninguno

#### 1. Resumen ejecutivo

**Qué se aprende.** A ubicar cualquier paso del descenso de esta guía —problema, visión, historia, tarea, lista, período, incremento— en una de seis etapas, y a saber que las etapas se superponen y se devuelven trabajo.

**Qué se necesita.** [T-N7.1.1](#t-n7-1-1), para ver qué disciplinas trabajan en cada etapa.

Las disciplinas dicen quién mira cada parte del problema; no dicen en qué momento del recorrido está el equipo. Para eso sirven las etapas: comprender el problema, formular la solución, planificar, construir, verificar y evolucionar. Saber en qué etapa se está dice qué pregunta toca y qué artefacto falta. Esta sección da las seis, muestra que no forman una cascada y ubica en ellas los pasos que enseña el resto de la guía. Es la columna de proceso de la línea B.

#### 2. Definición

**¿En qué tramo del recorrido estamos, del problema a la mejora continua?**

Aquí «tramo» es un trecho del recorrido, no el tramo de ruta del caso.

**Respuesta: en una de las seis etapas del recorrido: comprender el problema, formular la solución, planificar y organizar, construir e implementar, verificar y evaluar, y evolucionar y mejorar.**

Resuelve saber qué pregunta toca ahora, y qué artefacto falta antes de pasar a la siguiente. **Qué no es:** una disciplina. Una disciplina trabaja en varias etapas: la gestión de producto formula la solución (etapa 2) y decide cómo evoluciona el producto (etapa 6). Las seis etapas y las disciplinas de cada una son criterio de esta guía, que sale del mismo temario no publicado que la lista de [T-N7.1.1](#t-n7-1-1). El Plan de Trabajo usa un corte más grueso del mismo recorrido: «Fases del ciclo de vida (análisis y relevamiento, diseño y planificación, desarrollo y pruebas, entrega y cierre)»<!-- etapa 6: PC:L99 -->.

| Etapa | Pregunta que la identifica (criterio de esta guía) | Disciplinas que la trabajan |
| --- | --- | --- |
| 1 · Comprender el problema | ¿Qué pasa hoy, y a quién le pasa? | Análisis de negocio, con ingeniería de requisitos y pensamiento sistémico (mirar el problema como un todo cuyas partes se influyen) |
| 2 · Formular la solución | ¿Qué producto lo resuelve? | Gestión de producto, ingeniería de sistemas, diseño de la experiencia del usuario |
| 3 · Planificar y organizar | ¿En qué orden, con qué horas y con quién? | Dirección de proyectos, investigación operativa (métodos cuantitativos para repartir tiempo y recursos), Lean (el pensamiento que busca reducir el desperdicio); Scrum, como marco |
| 4 · Construir e implementar | ¿Cómo se hace? | Ingeniería de software, arquitectura, DevOps (la práctica que une el desarrollo con la operación) |
| 5 · Verificar y evaluar | ¿Cumple lo pedido? | Ingeniería de calidad, pruebas, validación de sistemas (comprobar que el sistema sirve para el uso real, además de cumplir lo especificado) |
| 6 · Evolucionar y mejorar | ¿Qué cambiamos para el período que viene? | Gestión de producto, Lean, gestión del conocimiento (guardar y compartir lo que el equipo aprendió) |

**¿Qué relación tienen las etapas entre sí en el tiempo?**

**Respuesta: se superponen y se retroalimentan; el recorrido es un mapa para ubicarse, no una secuencia obligatoria.**

Resuelve que el equipo no espere a «terminar el análisis» para empezar a planificar, ni dé por cerrada una etapa que la verificación vuelve a abrir. El mapa del recorrido (EJ-N7.1, ver [T-N7.1.3](#t-n7-1-3)) lo muestra en dos lugares: dice que «el análisis funcional y técnico ocurren en paralelo», y cierra el ciclo con una línea de vuelta, desde el último paso hasta arriba, rotulada «se realimenta». **Qué no es:** una cascada, en la que «Cada fase debe completarse antes de iniciar la siguiente» (`JG` §2.3, citada en [T-N7.1.3](#t-n7-1-3)).

```mermaid
flowchart LR
  S1["1 · Comprender<br/>el problema"] --> S2["2 · Formular<br/>la solución"]
  S2 --> S3["3 · Planificar<br/>y organizar"]
  S3 --> S4["4 · Construir<br/>e implementar"]
  S4 --> S5["5 · Verificar<br/>y evaluar"]
  S5 --> S6["6 · Evolucionar<br/>y mejorar"]
  S5 -.->|lo que falla| S1
  S6 -.->|el período que viene| S2
```

Las flechas llenas dan el sentido general; las de trazos, la vuelta.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Ubicar cada paso del descenso en su etapa, y saber qué artefacto falta antes de bajar al código (parte 4) | C3: el compromiso es el primero de tres incrementos<!-- etapa 6: PC:L340 -->; cada incremento que se alcance vuelve a pasar por las etapas (criterio de esta guía) |
| E1, E2 | El alta del tramo y la del bacheo pasan por las etapas 4 y 5, que enseñan las guías 1 y 2; esta guía llega hasta la tarea | — |
| E4 | La demostración en otra computadora es la verificación (etapa 5) del compromiso entero | — |
| E3, E5, E6 | No aplica: la edición desde QGIS y la extensión opcional recorren las mismas etapas, y esta sección no agrega nada propio en ellos | — |

#### 4. Ejemplos concretos

**Ejemplos: ninguno.** El temario no le asigna un ejemplo propio: la sección ubica los pasos que construyen las demás unidades, y el descenso completo de la línea B lo arma EJ-N7.6, en [U-N7.2](#u-n7-2). Lo que sigue es esa ubicación, paso por paso. Asignar cada paso a una etapa es criterio de esta guía, por las disciplinas que trabajan en cada una<!-- etapa 6: N7 §3.2, columna «Etapa» -->.

| Paso del descenso | Etapa | Dónde se enseña |
| --- | --- | --- |
| Problema | 1 | [T-N7.2.1](#t-n7-2-1) |
| Visión y objetivo del producto | 2 | [T-N7.2.2](#t-n7-2-2), [T-N7.2.3](#t-n7-2-3) |
| Épica | 2 | [T-N7.3.1](#t-n7-3-1) |
| Historia de usuario | 1 | [T-N7.3.3](#t-n7-3-3) |
| Tarea técnica | 3 | [T-N7.4.2](#t-n7-4-2) |
| Lista ordenada (Product Backlog) | 3 | [T-N7.5.1](#t-n7-5-1) |
| Período, su objetivo y su seguimiento | 3 | [U-N7.6](#u-n7-6) |
| Hito | 3 | [T-N7.7.1](#t-n7-7-1) |
| Incremento | 4 y 5 | [T-N7.5.3](#t-n7-5-3) |
| Revisión del resultado del período | 5 | [T-N7.6.5](#t-n7-6-5) |
| Retrospectiva y refinamiento | 6 | [T-N7.6.6](#t-n7-6-6), [T-N7.5.2](#t-n7-5-2) |

La historia queda en la etapa 1 aunque se escriba después de la visión: describe una necesidad de quien usa el sistema, que es lo que estudia la primera etapa. Es un ejemplo de por qué las etapas no son un orden.

#### 5. Preguntas guía

- El equipo está escribiendo los criterios «dado, cuando, entonces» de una historia. ¿En qué etapa está, y qué disciplina habla?
  *Pista:* la fila «Historia de usuario» de la tabla de la parte 4, y el párrafo que la sigue.
- Durante la verificación de un incremento aparece una necesidad que nadie había relevado. ¿A qué etapa vuelve el trabajo?
  *Pista:* las flechas de trazos del diagrama de la parte 2.
- ¿Por qué la gestión de producto aparece en dos etapas?
  *Pista:* el «qué no es» del primer bloque de la parte 2.
- ¿Cuál de las cuatro fases del Plan corresponde a las etapas 2 y 3?
  *Pista:* la cita del Plan al final del primer bloque de la parte 2, frente a la tabla de las seis etapas.
- ¿Cuándo no aplica? Cuando se usa para frenar el trabajo («no se diseña hasta terminar el análisis»): las etapas sirven para ubicarse, no para ordenar (criterio de esta guía).
  *Pista:* la respuesta del segundo bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Estamos en análisis, todavía no se puede planificar» | «Estamos sobre todo en la etapa 1; la planificación del primer período ya puede empezar» |
| «La etapa 4 es la de Ingeniería de Software» | «En la etapa 4 trabaja sobre todo la ingeniería de software; las disciplinas y las etapas son ejes distintos» |
| «Verificamos, falló, y lo anotamos para el final» | «Falló la verificación: el trabajo vuelve a la etapa que corresponde» |

**Antipatrones.**
- **Las etapas como cascada.** Exigir que una etapa termine para empezar la siguiente.
- **Etapa y disciplina, la misma cosa.** Llamar «etapa de análisis» a todo lo que hace el analista.
- **Saltar la etapa 6.** Cerrar el período sin preguntar qué se cambia para el siguiente.

**Puntos clave.**
- Seis etapas, del problema a la mejora continua.
- Se superponen y se devuelven trabajo: ubican, no ordenan.
- Cada paso del descenso de esta guía tiene su etapa, y una disciplina puede trabajar en varias.

#### 7. Anexo

El artefacto de esta sección es la tabla que ubica un paso en su etapa. Se comenta aquí; no tiene archivo propio.

| Columna | Pregunta que la completa |
| --- | --- |
| Paso | ¿Qué artefacto se está produciendo? |
| Etapa | ¿Qué pregunta de la tabla de las seis etapas responde ese artefacto? |
| Disciplina | ¿Quién tiene el método para producirlo ([T-N7.1.1](#t-n7-1-1))? |
| Vuelta posible | Si falla más adelante, ¿a qué etapa vuelve? |

**Lista de verificación.**
- [ ] Cada paso tiene una etapa, y la etapa se justifica por la pregunta que responde, no por el orden en que se hizo.
- [ ] Ningún paso queda bloqueado porque otra etapa «no terminó».
- [ ] La etapa 6 aparece al cerrar cada período.

**Fuentes.**
- `JG` §2.3 y el mapa del recorrido (EJ-N7.1): ver [T-N7.1.3](#t-n7-1-3).
- En este repositorio: `02-Mapa-Conceptual/mapa-simple.png`.
