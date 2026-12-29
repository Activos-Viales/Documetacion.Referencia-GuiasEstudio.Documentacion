<a id="g3-como-leer"></a>
## Cómo leer esta guía

Sin marca PPS: este capítulo no es una unidad del temario ni es dueño de ningún tema. Se lee antes del capítulo 1, en cualquier ruta.<!-- etapa 6: TR-G3 §2, punto 0 -->

**Qué es.** La guía 3 enseña la línea B del proyecto, el desarrollo tradicional: cómo se baja de un problema del organismo vial a las tareas que implementa el equipo, antes de escribir código, con las disciplinas del desarrollo y con Scrum, un marco de trabajo para equipos que entregan por períodos cortos. Este capítulo no enseña un tema: dice cómo está armada la guía. Explica cómo se lee su lámina, qué caso sigue de punta a punta, cómo se usan sus ejemplos y sus plantillas, qué marca lleva cada tema para la PPS y qué quieren decir cuatro palabras del Plan de Trabajo que aparecen en todos los capítulos.

**Para quién.** El practicante de la práctica profesional supervisada (PPS) que todavía no escribió código, de cualquiera de los tres perfiles del Plan de Trabajo (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->; esas letras no son la línea B de esta guía: lo aclara «Atención con A, B y C», en la misma sección). Sirve en el escenario E7 del marco, «Del problema a las tareas del equipo»: qué hay que construir, en qué orden y con qué criterio de terminado ([§2](#mr-escenarios)<!-- etapa 6 -->). Los escenarios (E1 a E7) son situaciones típicas del caso y los contextos (C1 a C5), variantes que cambian la respuesta. Los define el marco una sola vez, y la guía los nombra por su id. También le sirve a quien entra sólo a [U-N7.3](#u-n7-3), por la ruta RL-3, la del grupo que integra IA en la aplicación ([0.4](#g3-como-leer-4)), antes de la guía 6. La guía no pide C#.

**Qué deja.** La guía entera deja el descenso de la línea B sobre la porción E1 → E2, que es el alta de un tramo con su superficie (E1) y el alta de un bacheo sobre ese tramo (E2):
- el problema, la visión y el Product Goal, que es el objetivo del producto en esta etapa;
- las épicas, y las historias con sus criterios «dado, cuando, entonces»;
- las tareas por capa que forman una porción vertical, una funcionalidad que atraviesa todas las capas;
- el Product Backlog ordenado en compromiso (el alcance de 60 h de la PPS), Bloques (sus ampliaciones) y horizonte (lo que queda para otros planes);
- el plan por horas de la porción, con sus Encuentros;
- el Sprint Goal del período que termina en el Encuentro 3;
- las pruebas que demuestran que la porción cumple;
- el traspaso del sistema, para el grupo que lo continúa.

Este capítulo deja algo más chico: saber ubicar cada uno de esos artefactos en la lámina y en el capítulo que lo enseña. Se comprueba con las tres preguntas del final de [0.1](#g3-como-leer-1).

**Qué hay que saber antes.**
- Del [Marco de referencia](#mr-resumen)<!-- etapa 6 -->: el caso ([§1](#mr-caso)<!-- etapa 6 -->), los escenarios E1, E2 y E7 ([§2](#mr-escenarios)<!-- etapa 6 -->), el contexto C1 ([§3](#mr-contextos)<!-- etapa 6 -->), los actores ([§4](#mr-actores)<!-- etapa 6 -->) y las tres líneas A, B y C ([§7](#mr-lineas)<!-- etapa 6 -->). Del caso de estudio dado, las historias HC-1 a HC-9 ([§3](#cde-historias)<!-- etapa 6 -->).
- De la guía 1, sólo las capas, [U-N1.2](#u-n1-2)<!-- etapa 6 -->, que usa el capítulo 4. Se puede leer en paralelo.
- De la guía 2, [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->, [U-N5.6](#u-n5-6)<!-- etapa 6 --> y [U-N5.7](#u-n5-7)<!-- etapa 6 -->, que aplica el capítulo 8.
- Del complemento de Mapas, [U-N9.1](#u-n9-1)<!-- etapa 6 --> y [U-N9.2](#u-n9-2)<!-- etapa 6 -->, antes de [T-N7.3.2](#t-n7-3-2), que usa su vocabulario de la geometría.

**Secciones.** [0.1 La lámina](#g3-como-leer-1) · [0.2 El caso, los ejemplos y la plantilla](#g3-como-leer-2) · [0.3 Cómo está armado cada capítulo](#g3-como-leer-3) · [0.4 La marca PPS y la ruta de la PPS](#g3-como-leer-4) · [0.5 Cuatro palabras del Plan de Trabajo](#g3-como-leer-5)

<a id="g3-como-leer-1"></a>
### 0.1 La lámina

![Guía 3 · Desarrollo tradicional: del problema a las tareas del equipo](Lamina-Workflow.png)<!-- etapa 6: LG-03 2.1, OUTPUTs/Laminas/LG-03-Desarrollo-Tradicional/LG-03.png, con su LG-03.def.json -->

La lámina es una pizarra de la guía entera. Abre con la pregunta del primer paso, «¿Qué problema queremos resolver?», y baja de arriba abajo por **ocho pasos, uno por capítulo**. Cada paso tiene tres columnas:
- **Izquierda:** el paso, su pregunta y todos sus temas, cada uno con una línea de «qué es · qué no es».
- **Centro, en caja gris:** el artefacto que deja el paso. Las cajas están numeradas del 1 al 15, y la flecha lleva de cada una a la siguiente.
- **Derecha:** un ejemplo del caso vial. Lleva la marca ILUSTRATIVO cuando no sale de una fuente.

Lo dibujado **a trazos** es opcional para la PPS: el Sprint Planning con el Sprint Backlog (caja 11) y la Retrospective. La Retrospective cierra un lazo, también a trazos, que vuelve al Product Backlog (caja 8): «se realimenta». «→ guía n» quiere decir que eso se explica en esa guía y aquí sólo se nombra.

Las quince cajas son las quince preguntas del descenso. EJ-N7.6 las recorre una por una sobre el caso ([0.2](#g3-como-leer-2)):

| Capítulo | Pregunta del paso | Cajas | Ejemplo propio |
| --- | --- | --- | --- |
| 1 · [U-N7.1](#u-n7-1) | ¿Quién estudia cada parte del problema, y qué es un marco de trabajo? | Disciplinas (sin número) | — |
| 2 · [U-N7.2](#u-n7-2) | ¿Qué problema resolvemos y qué objetivo tiene esta etapa? | 1 Problema · 2 Visión · 3 Product Goal | EJ-N7.5, EJ-N7.6 |
| 3 · [U-N7.3](#u-n7-3) | ¿Qué necesita cada rol, y cómo sabemos que está cumplido? | 4 Épicas · 5 Funcionalidades descubiertas · 6 Historia con criterios | EJ-N7.7 |
| 4 · [U-N7.4](#u-n7-4) | ¿Qué trabajo de implementación pide una historia, capa por capa? | 7 Tareas por capa: una porción vertical | EJ-N7.9 |
| 5 · [U-N7.5](#u-n7-5) | ¿En qué orden se hace, y qué versión demostrable sale? | 8 Product Backlog · refinamiento continuo | EJ-N7.8 |
| 6 · [U-N7.7](#u-n7-7) | ¿Dónde cae mi porción en los Encuentros, y qué la puede frenar? | Plan por horas (sin número) | EJ-N7.10 |
| 7 · [U-N7.6](#u-n7-6) | ¿Qué se entrega en este período, y cómo se sigue y se revisa? | 9 Período (Sprint) · 10 Sprint Goal · 11 Planning → Sprint Backlog · 12 Incidencia al día · 13 Casos y plan de pruebas · 14 Incremento · 15 Compromiso validado | — |
| 8 · [Pruebas](#g3-pruebas) | ¿Cómo se demuestra que la porción cumple? | Plan de pruebas de la línea (sin número) | — |
| 9 · [U-N7.8](#u-n7-8) | ¿Qué le dejo al grupo que sigue, y cómo empiezo con un sistema que no hice? | Fuera del eje de la lámina: el traspaso | EJ-N7.14 |

**Dos cosas que sorprenden al principio.** El capítulo 6, U-N7.7, va antes que el 7, U-N7.6, aunque sus números estén al revés. El Sprint del capítulo 7 usa los Encuentros que fija el capítulo 6: la Review del período que va de las 33 a las 51 h es el Encuentro 3, que lo cierra. La segunda: la caja 13 («Casos y plan de pruebas») está en el paso del Sprint, pero se enseña en el capítulo 8, que aplica la guía 2.

**El «malo» del Sprint Goal.** En el paso 7, la lámina compara dos objetivos de período. El malo es «Login, API, Base de datos.»: una lista de piezas, que no dice qué va a poder hacer nadie cuando el período termine. Se puede cumplir entera, con las tres piezas hechas, sin que ninguna historia funcione. El bueno es «El inspector podrá dar de alta un tramo y consultarlo.»: un resultado que se ve en la Review. La lámina dice «el inspector», un nombre ILUSTRATIVO; en el caso, quien da de alta un tramo es la persona de carga de HC-2. Cómo se escribe un Sprint Goal lo enseña [T-N7.6.2](#t-n7-6-2).

**Un capítulo fuera del eje de la lámina.** El capítulo 9, [U-N7.8](#u-n7-8), «El traspaso: entregar y recibir un sistema», no está en el eje de la lámina (la lámina lo muestra aparte, como paso 9): no baja del problema a las tareas, sino que cierra el recorrido. Enseña qué le deja un grupo al que continúa su sistema, con `Plantilla-Traspaso.md`, y cómo empieza quien recibe un sistema que no hizo. Se lee después de [U-N7.7](#u-n7-7), en el tramo de la tarea 9 del Plan.

**La caja «Con C (guía 5)».** Al lado del paso 7, una caja dice: «Con C (guía 5): otra línea, como contraste». La línea C, el desarrollo guiado por especificaciones (SDD), es otra forma de trabajar: parte de una funcionalidad, con un desarrollador y su agente, y no sigue este recorrido. Por eso cada capítulo trae una línea «Con C» que contrasta las dos líneas. Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->, en su tema [T-N8.1.1](#t-n8-1-1)<!-- etapa 6 -->, el que nombra la lámina. La guía 3 se lee entera sin la 5.

**De dónde sale el recorrido.** La lámina sigue el recorrido del mapa simple del proyecto, que está en `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1), y lo corrige en dos puntos donde el mapa se aparta de la Scrum Guide. El primero: el mapa pone el Sprint Goal en un paso aparte y llama Sprint Backlog sólo al plan de trabajo; la lámina define el **Sprint Backlog** como el objetivo, los ítems y el plan, juntos (caja 11). La Scrum Guide lo dice así: «The Sprint Backlog is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how).» Es decir: el Sprint Backlog reúne el porqué, el qué y el cómo del período (traducción de esta guía). El segundo: el mapa pone el refinamiento como un paso posterior a la Retrospective, y la lámina lo deja continuo, en el Product Backlog (caja 8). Los dos desvíos se ven con el mapa a la vista en [U-N7.6](#u-n7-6) y [T-N7.5.2](#t-n7-5-2).

**La lámina del conjunto.** El mapa de todas las guías, la lámina del conjunto, tiene ocho de estas cajas con las mismas preguntas, y cinco de ellas con otros nombres. Esta guía usa los nombres de su propia lámina. La equivalencia, en una línea: «Problema / Necesidad» es la caja 1; «Visión del negocio», la 2; «Product Goal», la 3; «Épicas», la 4; «Historias de usuario», la 6; «Tareas técnicas», la 7; «Product Backlog», la 8; y su «Sprint Backlog», que allí es el subconjunto elegido, es aquí la caja 9, «Período (Sprint)».<!-- etapa 6: LC-00.def.json 2.1, B1 a B8; la diferencia de B8 va a la errata de LC-00 (cohesión) -->

**Para comprobar la lectura.** Con la lámina a la vista, sin abrir los capítulos:
- ¿En qué caja queda escrito qué va a poder hacer un usuario concreto, y con qué se comprueba que lo hace?
  *Pista:* la columna del centro del paso 3; el capítulo que la enseña está en la tabla de arriba.
- ¿Por qué el Sprint Planning y la Retrospective se dibujan distinto que el Daily Scrum?
  *Pista:* el subtítulo de la lámina, y [0.4](#g3-como-leer-4).
- ¿A qué caja vuelve lo aprendido al cerrar un período?
  *Pista:* el lazo a trazos que sale del paso 7.

<a id="g3-como-leer-2"></a>
### 0.2 El caso, los ejemplos y la plantilla

**El caso.** El problema es el del [Marco de referencia, §1](#mr-caso)<!-- etapa 6 -->: un organismo vial que tiene que conocer el estado de sus caminos para planificar su mantenimiento. La guía no lo redefine. Sigue la columna E1 → E2 y usa las historias que ya da el caso de estudio, HC-1 a HC-9, siempre por su id ([Caso de estudio, §3](#cde-historias)<!-- etapa 6 -->). La que atraviesa todos los capítulos es **HC-2, «Dar de alta un tramo con su superficie»**: el capítulo 3 la escribe con sus criterios, el 4 la parte en tareas, el 5 la ubica en la lista, el 7 la elige para un período y el 8 demuestra que cumple. HC-5, el alta del bacheo, sirve de segunda historia en los ejercicios. Los datos del caso son inventados y van ILUSTRATIVO.

**Los ejemplos son documentos.** Esta guía no tiene código. Sus ejemplos propios están en `Ejemplos/03-Tradicional/`, cada uno en su carpeta, con estos archivos:
- `README.md`, que dice qué demuestra el ejemplo;
- el documento mismo: un descenso, una lista de historias, una lista de tareas, un backlog o un plan por horas, y su contraejemplo, si la sección lo pide;
- `SALIDA.md`, que no es la salida de una corrida, porque no hay nada que correr. Registra la verificación del documento: cada campo contra la lista de su plantilla, las remisiones por id y las órdenes (`grep`, `wc`) que lo muestran, con la fecha y quién la hizo.

El hilo es **EJ-N7.6**, `EJ-N7.6-Descenso-Vial/`: las quince preguntas de la lámina, respondidas sobre el caso, cada una con su respuesta, lo que no es, su artefacto y el paso siguiente. Los demás ejemplos propios amplían un paso cada uno (la tabla de [0.1](#g3-como-leer-1)). Los existentes (E) no son de esta guía: son la guía de estudio de Scrum del repositorio público Lab-Documentos, la Scrum Guide y el mapa simple. Cada sección los cita con su ruta y su revisión. El render del diagrama de EJ-N7.10, un `gantt` en mermaid, queda SIN VERIFICAR hasta que el repositorio se publique.

**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; esta guía la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para esta guía, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan.

**La plantilla que crece.** `Plantilla-Historia-De-Usuario.md` es un archivo de esta guía: el texto de una historia y, debajo, una ficha de doce campos. No se llena de una vez. Cada capítulo completa los campos que enseña, y los demás dicen «se completa en el capítulo n»:

| Campos | Se completan en |
| --- | --- |
| Id y título, épica, escenario, rol, acción, beneficio y criterios | Capítulo 3 |
| Tareas por capa | Capítulo 4 |
| Lugar en el backlog y refinamiento | Capítulo 5 |
| Casos que demuestran cada criterio y estado frente al terminado | Capítulo 8 |

**La plantilla del traspaso.** `Plantilla-Traspaso.md` es la otra plantilla de esta guía. No crece por capítulos: se llena de una vez, al entregar el sistema, con siete partes (el estado de cada incremento, las decisiones con su ADR, lo que queda por construir, cómo se levanta desde cero, los issues con sus dueños, quién toma cada perfil y dónde están las claves, sin escribirlas). La llena el grupo que se va, la revisa el tutor del organismo y la firma de recibido el que llega, después de levantar el sistema. La enseña [T-N7.8.1](#t-n7-8-1), y su modelo lleno es EJ-N7.14.

El plan de pruebas tiene su propia plantilla, `Plantilla-Plan-De-Pruebas.md`, que es de la guía 2: el capítulo 8 la aplica y remite a ella.

<a id="g3-como-leer-3"></a>
### 0.3 Cómo está armado cada capítulo

Cada capítulo del 1 al 7, y el 9, abre con su marca PPS ([0.4](#g3-como-leer-4)) y cinco bloques: **qué es**, **para quién**, **qué deja** (con la forma de comprobarlo), **qué hay que saber antes** y la lista de sus temas. A veces suma un ejemplo base, el que usan todas sus secciones. Cada tema es una sección con siete partes, siempre en el mismo orden:
1. **Resumen ejecutivo:** qué se aprende y qué se necesita.
2. **Definición:** una pregunta que nombra la necesidad sin decir el término, la respuesta en negrita y, siempre, **qué no es**, con el concepto vecino con que se confunde.
3. **Aplicación por escenario:** una tabla de E1 a E7. La fila que no aplica se conserva con su motivo, y debajo va lo que cambia con la línea C, si cambia algo.
4. **Ejemplos concretos:** el paso del caso, con el ejemplo, su estado y dónde está.
5. **Preguntas guía:** para producir el artefacto o para juzgar uno ajeno. Cada una trae su *pista*, que dice dónde está la respuesta sin darla. La última siempre es «¿cuándo no aplica?».
6. **Criterios de calidad:** un par malo frente a bueno, los errores comunes y los puntos clave.
7. **Anexo:** el artefacto comentado campo por campo, su lista de verificación y las fuentes.

El capítulo 8 es distinto: aplica temas de la guía 2, que es su dueña. Cada una de sus secciones trae un resumen, la aplicación a HC-2 y la remisión al tema dueño.

**Las marcas del texto.** ILUSTRATIVO es un dato inventado: no sale de una fuente ni de una corrida. SIN VERIFICAR es algo que no se pudo comprobar, y dice qué faltó. A CONSTRUIR es algo que todavía no existe. «Criterio de esta guía» separa una recomendación propia de lo que dice una fuente.

<a id="g3-como-leer-4"></a>
### 0.4 La marca PPS y la ruta de la PPS

Cada capítulo y cada tema llevan una **marca PPS**, con uno de cuatro valores: esencial, complementario, opcional o sin fuente en el Plan. La marca dice qué usa la PPS, no cuánto se desarrolla el tema: toda la guía va completa ([Marco de referencia, §8](#mr-lectura)<!-- etapa 6 -->). En esta guía, el Sprint Planning, el Sprint Backlog y la Retrospective son opcionales, y por eso van a trazos en la lámina. Algunos temas llevan dos marcas, una por parte: T-N7.1.1, por ejemplo, es esencial en tres disciplinas y opcional en otras dos.

**La ruta de la PPS** (RL-4) lee la guía en el orden de las tareas del Plan de Trabajo, no de corrido:
- con las tareas 1 y 2, hasta el Encuentro 1 (16 h): lo esencial de U-N7.1, U-N7.2 y U-N7.3, con U-N9.1 y U-N9.2 del complemento de Mapas antes de T-N7.3.2;
- con las tareas 3 y 4, de las 25 a las 32 h, hasta el Encuentro 2: U-N7.4, en paralelo con las capas de la guía 1, y después U-N7.5, U-N7.7 y lo esencial de U-N7.6 (Sprint Goal, Daily Scrum y Review);
- con la tarea 9, de las 52 a las 57 h, después de U-N7.7: lo esencial de U-N7.8, el informe de traspaso ([T-N7.8.1](#t-n7-8-1));
- lo opcional, con las horas que cada practicante haga por encima del mínimo.<!-- etapa 6: ART §4.3.3, filas T1–T2, T3 y T4; FPT:L860-L862 -->

La ruta está armada sobre una versión del Plan. Si rige otra, se rehace la ruta, y la guía no cambia ([Marco de referencia, §8](#mr-lectura)<!-- etapa 6 -->). Las otras rutas: **RL-1**, la del novato, lee la guía entera después de las guías 1 y 2. **RL-3** lee sólo U-N7.3, antes de la guía 6. **RL-8**, «Recibo un sistema hecho», es la de quien continúa un sistema que construyó otro grupo: empieza por U-N7.8, con el traspaso que recibe.

<a id="g3-como-leer-5"></a>
### 0.5 Cuatro palabras del Plan de Trabajo

Las cuatro aparecen en casi todos los capítulos. Tres de las cuatro, todas menos el terminado, están también en el glosario del caso ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->).
- **Encuentro:** un punto de control del Plan de Trabajo de la PPS, fijado por horas acumuladas y no por fecha. Son cuatro, a las 16, 32, 51 y 60 horas, y se hacen «cuando los tres practicantes completaron las horas indicadas, sin días fijos» (Plan de Trabajo, §2.5)<!-- etapa 6: FPT:L496-L504 -->. Cada Encuentro es un hito del Plan: no es trabajo ni tiene duración ([T-N7.7.1](#t-n7-7-1)). Los enseña [U-N7.7](#u-n7-7). Después del compromiso, el Plan suma dos Encuentros de ampliación, a las 92 y a las 128 horas, uno por Bloque ([T-N7.5.3](#t-n7-5-3)).
- **Período (Sprint):** el tramo de trabajo hasta el próximo Encuentro. La Scrum Guide (*The Scrum Guide*, de Ken Schwaber y Jeff Sutherland, versión de noviembre de 2020; toda la guía la nombra así) define los Sprints como «fixed length events of one month or less», o sea, eventos de largo fijo, de un mes o menos. El Plan cuenta en horas y sin días fijos, así que el Sprint de la Scrum Guide no aplica tal cual: la guía dice «período (Sprint)» y lo enseña en [U-N7.6](#u-n7-6).
- **Terminado** (la definición de terminado): la lista de condiciones comunes que toda historia cumple para darse por terminada. En este proyecto son los seis puntos del Plan de Trabajo (Anexo B)<!-- etapa 6: FPT:L1555-L1564; FPT:L2347 -->. Los capítulos 2 a 4 los nombran antes de enseñarlos. La tabla con los seis está en [T-N7.5.3](#t-n7-5-3), y quien los enseña es la guía 2, [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->.
- **Tarea n del Plan:** «la tarea 4» es siempre la tarea 4 de las diez del Plan de Trabajo (T1 a T10), no una tarea técnica de una historia. Las tareas técnicas, las que parten una historia por capa, se enseñan en [U-N7.4](#u-n7-4).

Una palabra más, del Anexo I del Plan, se usa desde el capítulo 2: el **registro de avance**, la nota que cada practicante deja al cerrar una sesión de trabajo «con lo hecho, lo pendiente y lo que necesita de otro» (Plan de Trabajo, Anexo I)<!-- etapa 6: FPT:L2383 -->. Lo enseñan [T-N7.6.4](#t-n7-6-4) y [T-N7.7.1](#t-n7-7-1).

**Fuentes.**
- *The Scrum Guide*, Ken Schwaber y Jeff Sutherland, noviembre de 2020, licencia CC BY-SA 4.0: <https://scrumguides.org/scrum-guide.html>, consultada el 2026-12-09 (secciones «The Sprint» y «Sprint Backlog»).
- La guía de estudio de Scrum: repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Metodologia-Agiles/`, en `82b2fe1`, consultado el 2026-12-09.
- El Plan de Trabajo de la PPS: §2.5, «Puntos de encuentro»; §7, la tabla de horas acumuladas; Anexo B, la definición de terminado; y su glosario.
- En este repositorio: `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1); `01-Marco-De-Referencia/Marco-De-Referencia.md` (§1 a §4 y §7 a §9) y `01-Marco-De-Referencia/Caso-De-Estudio.md` (§3); `Ejemplos/03-Tradicional/`; la lámina de esta guía, `Lamina-Workflow.png`, `Plantilla-Historia-De-Usuario.md` y `Plantilla-Traspaso.md`.
