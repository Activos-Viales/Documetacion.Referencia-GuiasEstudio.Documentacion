# Guía 3 · Desarrollo tradicional: del problema a las tareas del equipo

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

## Cómo leer esta guía

**Qué trae esta versión.** El índice completo de la guía, la apertura de cada uno de sus ocho capítulos y un capítulo entero: U-N7.3, «Épicas, descubrimiento e historias», el de la historia de usuario. En la guía completa, un capítulo 0 explica la lámina, los ejemplos y la plantilla de la guía; esta entrada lo resume, y la plantilla de historia de usuario que pide U-N7.3 viaja aparte, como `Plantilla-Historia-De-Usuario.md`. Una sección que no está se nombra sin enlace: «T-N7.5.3 (en la guía completa)», o «(en la guía 2)» si es de otra pieza; dentro de un paréntesis, la nota va entre corchetes.

**Para quién es.** Para el practicante de la práctica profesional supervisada (PPS) que tiene que pasar del problema del organismo vial a las tareas del equipo, antes de escribir código. No pide C#. También para quien sólo necesita U-N7.3, antes de la guía 6.

**Qué deja.** El descenso completo de la línea B, el desarrollo tradicional con Scrum, sobre el alta de un tramo y el alta de un bacheo: el problema, la visión y el objetivo del producto en esta etapa (Product Goal); las épicas y las historias, con criterios «dado, cuando, entonces»; las tareas por capa que forman una porción vertical, una funcionalidad que atraviesa todas las capas; el Product Backlog ordenado; el objetivo del primer período (Sprint Goal); un plan por horas con los Encuentros, los puntos de control del Plan de Trabajo de la PPS, y el plan de pruebas de la línea.

**Qué hay que saber antes.** Del caso, las historias HC-1 a HC-9, que están en `Caso-De-Estudio.md`, el anexo de esta versión. De la guía 1, sólo las capas (U-N1.2), que usa el capítulo 4 y se pueden leer en paralelo. De la guía 2, T-N5.1.4, U-N5.6 y U-N5.7, que aplica el capítulo 8. Del complemento de Mapas, U-N9.1 y U-N9.2, antes de T-N7.3.2; ese complemento no viene en esta versión.

**Las siglas.** U-… es un capítulo, T-… una sección y EJ-… un ejemplo. E7 es el escenario «del problema a las tareas del equipo»; él, los demás escenarios, los contextos, el compromiso, los Bloques, la porción, los Encuentros y el terminado están en «Términos del caso», debajo.

**La ruta RL-1.** Es la del novato: empieza por el caso de estudio y sigue con las guías 1, 2 y 3, en ese orden. La guía 3 se lee entera después de la 1 y la 2, con U-N9.1 y U-N9.2 antes de U-N7.3. Ojo con el orden: el capítulo 6, U-N7.7, va antes que el 7, U-N7.6, porque el Sprint usa los Encuentros que fija el capítulo 6.

**La marca PPS.** Cada capítulo y cada tema dicen «Marca PPS» con uno de cuatro valores: esencial, complementario, opcional o sin fuente en el Plan. La marca dice qué usa la PPS según su Plan de Trabajo, no cuánto se desarrolla el tema: la guía va completa. Aquí son opcionales el Sprint Planning, el Sprint Backlog y la Retrospective, y por eso van a trazos en la lámina.

## Términos del caso

El marco de referencia, que define estos términos una sola vez, no viene en esta versión. Cuando un texto dice «(en el marco de referencia)», lo necesario para seguir está aquí.

- **Los escenarios** son situaciones típicas del caso. E1: el alta de un tramo con su superficie y su consulta de sólo lectura. E2: el alta de un bacheo con valores del catálogo. E3: la edición de la geometría desde QGIS con cuenta propia. E4: la demostración en otra computadora, con contenedores desde cero. E5: el relevamiento sin señal. E6: la revisión en oficina y las tareas correctivas. E7: del problema a las tareas del equipo. E5 y E6 son opcionales.
- **Los contextos** son variantes que cambian la respuesta dentro de un escenario. C1, el método: tradicional (línea B) o guiado por especificaciones, SDD (línea C). C2, el cliente: el panel web, que no funciona sin conexión, o la captura en el celular sin conexión. C3, el alcance: el compromiso, los Bloques 1 y 2, o el Bloque 3. C4, la superficie del tramo, el único contexto que cambia el cálculo. C5, el estado de carga del dato: que falte un dato no prueba que falte la función.
- **El compromiso** es el alcance de 60 horas de la PPS, sin datos espaciales: en el caso, los incrementos I2 a I5. **Los Bloques 1, 2 y 3** son sus ampliaciones en el Plan de Trabajo; el 3 es opcional.
- **Los incrementos I0 a I7** son las etapas del caso, cada una con algo que se puede ver funcionando. I0: del problema a la lista, sin código. I1: el esqueleto de punta a punta. I2, I3 e I4: las porciones A (el tramo), B (el bacheo) y C (los niveles y el autor). I5: el cierre desde cero. I6 e I7: los Bloques 1 y 2.
- **A, B y C tienen tres usos.** Los perfiles A, B y C son los practicantes del Plan: A, red, mapa y respaldo; B, inventario; C, acceso y trazabilidad. Las porciones A, B y C son las partes del compromiso, de I2 a I4. Las líneas A, B y C son la arquitectura Clean (guía 1), el desarrollo tradicional (guía 3) y el guiado por especificaciones (guía 5).
- **La porción E1** es la que se hace con los dos métodos, B y C, para compararlos.
- **Un Encuentro** es un punto de control del Plan de Trabajo, fijado por horas acumuladas; **el período** es el tramo hasta el próximo Encuentro. **El corte T-22** es la versión del Plan sobre la que se arma la ruta de la PPS: sus horas valen sólo en ese corte. **La tarea n del Plan** es una de sus tareas, T1 a T10.
- **El terminado** (la definición de terminado), en una línea, como lo da el capítulo 0 de la guía completa: la lista de condiciones comunes que toda historia cumple para darse por terminada. En este proyecto son los seis puntos del Plan de Trabajo (Anexo B). La tabla con los seis está en T-N7.5.3 (en la guía completa), y los enseña la guía 2, en T-N5.6.3, que no viene en esta versión.
- **HC-1 a HC-9** son las historias del caso, en `Caso-De-Estudio.md`. **RL-1 a RL-6** son las rutas de lectura: RL-1 es la del novato, y las demás pasan por guías que no vienen en esta versión.

## La lámina

![Guía 3 · Desarrollo tradicional: del problema a las tareas del equipo](Images/LG-03-pantalla.png)

La lámina es una pizarra de la guía entera en una sola hoja alta: conviene abrirla aparte y recorrerla con zoom. Arriba, el arco de la guía: «Cómo se desciende desde un problema del organismo hasta las tareas que implementa el equipo, y cómo cada período entrega una versión demostrable que realimenta el backlog». Abre con la pregunta del primer paso, «¿Qué problema queremos resolver?», y baja por ocho pasos, uno por capítulo. Cada paso tiene tres columnas:
- a la izquierda, el paso, su pregunta y todos sus temas, cada uno con una línea de «qué es · qué no es»;
- al centro, en una caja gris, el artefacto que deja el paso; las cajas están numeradas del 1 al 15 y la flecha lleva de cada una a la siguiente;
- a la derecha, un ejemplo del caso vial, con la marca ILUSTRATIVO cuando no sale de una fuente.

Lo dibujado a trazos es opcional para la PPS. La Retrospective cierra un lazo, también a trazos, que vuelve al Product Backlog: «se realimenta». «→ guía n» quiere decir que eso se explica en otra guía. Al lado del paso 7, la caja «Con C (guía 5)» recuerda que la línea C es otra forma de trabajar, como contraste; la guía 3 se lee entera sin la 5.

## Índice de la guía

Un capítulo por línea, con la pregunta que responde y su marca PPS. **Entero** quiere decir que el capítulo va completo en esta versión; los demás van con su apertura.

1. U-N7.1 Disciplinas, marcos y «tradicional». ¿Quién estudia cada parte del problema, y qué es un marco de trabajo? · T-N7.1.1, esencial en tres disciplinas y opcional en dos; T-N7.1.2 a T-N7.1.4, complementario
2. U-N7.2 Del problema al Product Goal. ¿Qué problema resolvemos y qué objetivo tiene esta etapa? · esencial
3. U-N7.3 Épicas, descubrimiento e historias. ¿Qué necesita cada rol, y cómo sabemos que está cumplido? · esencial · **Entero**
4. U-N7.4 De la historia a la tarea técnica. ¿Qué trabajo de implementación pide una historia, capa por capa? · esencial
5. U-N7.5 Backlog, priorización e incrementos. ¿En qué orden se hace, y qué versión demostrable sale? · esencial; la definición de listo (cuándo un ítem puede empezar), opcional
6. U-N7.7 Hitos, dependencias y riesgos por horas. ¿Dónde cae mi porción en los Encuentros, y qué la puede frenar? · esencial
7. U-N7.6 El Sprint (el período de trabajo). ¿Qué se entrega en este período, y cómo se sigue y se revisa? Planning es su planificación; Daily Scrum, el seguimiento; Review, la revisión del resultado; Retrospective, la de la forma de trabajar. · esencial el Sprint Goal, el Daily Scrum y la Sprint Review; opcional el Sprint Planning, el Sprint Backlog y la Retrospective
8. Las pruebas en la línea tradicional (aplica la guía 2). ¿Cómo se demuestra que la porción cumple? · esencial; la sección que aplica T-N5.6.2, complementario
