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

<a id="u-n7-1"></a>
## U-N7.1 Disciplinas, marcos y «tradicional»

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (Análisis de Negocio, Gestión de Producto y Dirección de Proyectos, en T-N7.1.1 [en la guía completa]) · opcional (Ingeniería de Sistemas e Ingeniería de Procesos) · complementario (T-N7.1.2 [en la guía completa] a T-N7.1.4 [en la guía completa])

**Qué es.** Antes de escribir la primera historia o la primera tarea, el equipo tiene que saber quién mira cada parte del problema del organismo y qué cosa le ordena el trabajo. Esta unidad da ese mapa: seis disciplinas que estudian dimensiones distintas del mismo problema; los marcos de trabajo, como Scrum, que organizan el trabajo pero no dicen cómo investigar; el contraste entre la forma de trabajo «tradicional» y la de Scrum; y las seis etapas del recorrido que va del problema a la mejora continua. La palabra «tradicional» tiene dos sentidos en esta guía, y T-N7.1.3 (en la guía completa) los separa.

**Para quién.** El practicante que empieza la práctica profesional supervisada (PPS), de cualquiera de los tres perfiles del Plan de Trabajo (A, B y C, los del Marco de referencia, §4), y que todavía no escribió código. Sirve en el escenario E7 del marco, «Del problema a las tareas del equipo» (Marco de referencia, §2): qué hay que construir, en qué orden y con qué criterio, antes de programar. Es la primera unidad de la guía, y la ruta de la PPS la lee, en su parte esencial, al principio de las primeras 16 horas.

**Qué deja.** Clasificar los entregables de las tareas 1 a 4 del Plan de Trabajo por la disciplina que los estudia, y decir de cada pieza del trabajo si la fija el marco o la aporta una disciplina. Se comprueba con la prueba de identificación sobre cinco entregables del Plan: dada la pregunta, nombrar el concepto y su vecino. Esta unidad no ejercita ningún punto de la definición de terminado.

**Qué hay que saber antes.** Ninguna unidad. Del marco de referencia, el caso de estudio (§1), el escenario E7 (§2), el contexto C1, que es el método, tradicional (B) o SDD (C) (§3 [en el marco de referencia]), y las tres líneas A, B y C (§7).

**Temas.** T-N7.1.1 Seis disciplinas (en la guía completa) · T-N7.1.2 Disciplina no es marco (en la guía completa) · T-N7.1.3 Tradicional frente a Scrum (en la guía completa) · T-N7.1.4 Seis etapas del recorrido (en la guía completa)

<a id="u-n7-2"></a>
## U-N7.2 Del problema al Product Goal

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (tarea 1 del Plan de Trabajo)

**Qué es.** Antes de escribir la primera historia de usuario, el equipo tiene que poder decir tres cosas en pocas líneas: qué le pasa al organismo, qué producto imagina para resolverlo y qué parte de ese producto se construye ahora. Son los tres primeros pasos del descenso que recorre esta guía, del problema a las tareas del equipo: el **problema**, la **visión** y el **Product Goal** (el objetivo del producto en esta etapa). En el caso de estudio, el Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías) ya trae las tres piezas, con palabras del organismo y con otros nombres. Este capítulo enseña a reconocerlas en el Plan, a redactarlas para el caso y a separar cada una de la pieza vecina con la que se confunde.

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B y C, los del Marco de referencia, §4), en el escenario E7 del marco, «Del problema a las tareas del equipo» (§2): el que va a la reunión de arranque de la tarea 1 del Plan, que se hace «para conocer el problema», y tiene que dejar por escrito lo que entendió. En la ruta de lectura de la PPS, el capítulo va en el primer tramo de horas, hasta las 16 h.

**Qué deja.** Tres piezas escritas para el caso: el enunciado del problema, en una o dos oraciones; la frase de visión, con la plantilla de cinco huecos; y el Product Goal de la etapa base, con la tabla de lo que entra y lo que no entra en las 60 horas del compromiso. Se comprueba de dos maneras. Con la prueba de identificación: dada una frase del caso, decir si es un problema, una visión, un Product Goal o uno de sus vecinos (una solución, un eslogan, una lista de funcionalidades). Y con el punto 6 de la definición de terminado del Plan, que el Plan pone para cada historia de usuario: «Su documentación y el registro de avance están actualizados» (Anexo B). Por analogía (criterio de esta guía), vale también para las tres piezas, que abren la documentación del proyecto.

**Qué hay que saber antes.**
- [U-N7.1](#u-n7-1) (esta guía, «Disciplinas, marcos y "tradicional"»): sobre todo qué estudian el análisis de negocio y la gestión de producto (T-N7.1.1, en la guía completa), y las dos primeras etapas del recorrido, comprender el problema y formular la solución (T-N7.1.4, en la guía completa).
- El caso de estudio, en el Marco de referencia, §1. No hace falta saber programar.

**Una palabra con tres sentidos.** En este capítulo, «etapa» es una etapa de la hoja de ruta del sistema: el Plan ordena el sistema completo en seis, y la práctica empieza la primera, la **etapa base** (Plan de Trabajo, §2.3). No son las seis etapas del recorrido de T-N7.1.4 (en la guía completa) ni las etapas I0 a I7 del caso (Marco de referencia, §5).

**Ejemplo base: EJ-N7.6 (AC, con `SALIDA.md`).** Las tres secciones usan el mismo ejemplo, cada una un paso. Demuestra el descenso entero de la línea B (el desarrollo tradicional con Scrum, Marco de referencia, §7) sobre la porción conducida del caso, E1 → E2: el alta de un tramo con su superficie y el alta de un bacheo sobre ese tramo, en quince pasos, del problema al compromiso validado en el Encuentro 3. Cada paso trae seis campos: la pregunta, la respuesta en el caso, el «qué no es», el artefacto, el tema que lo enseña y el paso siguiente. Este capítulo usa los pasos 1 a 3. Precondiciones: el marco (§2 y §7) y las historias HC-1 a HC-9 del [caso de estudio dado, §3](Caso-De-Estudio.md#cde-historias); un visor de Markdown. Resultado esperado: en cada uno de los tres pasos, decir qué pregunta responde, qué artefacto deja y qué paso lo usa; distinguir el problema de la solución, la visión del Product Goal, y el Product Goal de una lista de funcionalidades. Dónde: `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/Descenso-Vial.md`, en este repositorio. Es un documento y no tiene ejecución: su `SALIDA.md` registra la verificación del documento contra su lista (la estructura, los seis campos de cada paso, las historias, las remisiones y las citas), con el `sha256` del documento verificado, `9ba8b9d2…`.

**Temas.** T-N7.2.1 Problema (en la guía completa) · T-N7.2.2 Visión (en la guía completa) · T-N7.2.3 Product Goal (en la guía completa)

Los tres pasos del capítulo, con su pregunta y el vecino que no responde la pregunta. El paso 4, las épicas, ya es del capítulo siguiente.

```mermaid
flowchart TD
  P["1 · Problema<br/>¿Qué problema queremos resolver?<br/>no es la solución"] --> V["2 · Visión<br/>¿Qué producto imaginamos para resolverlo?<br/>no es un eslogan ni el objetivo de la etapa"]
  V --> G["3 · Product Goal<br/>¿Cuál es el gran objetivo del producto en esta etapa?<br/>no es toda la visión ni una lista de funcionalidades"]
  G -.-> E["4 · Épicas<br/>(U-N7.3)"]
```

<a id="u-n7-3"></a>
## U-N7.3 Épicas, descubrimiento e historias

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (tarea 2 del Plan de Trabajo)

**Qué es.** El capítulo anterior, [U-N7.2](#u-n7-2), dejó tres frases: el problema del organismo, la visión del producto y el objetivo de la etapa (Product Goal). Con eso todavía no se puede programar, porque nadie dijo qué tiene que poder hacer cada persona que use el sistema ni cómo se comprueba que lo hace. Este capítulo baja del objetivo a las historias de usuario en cuatro pasos: parte el objetivo en capacidades grandes (las épicas), descubre con los usuarios qué necesita cada rol, escribe cada necesidad como una historia y le pone los criterios con que un compañero comprueba que está cumplida. Es la tarea 2 del Plan de Trabajo de la práctica profesional supervisada (PPS), que pide redactar «las historias de usuario de cada porción con criterios de aceptación en la forma «dado, cuando, entonces»».

**Para quién.** El practicante que va a escribir las historias de su porción del compromiso (el compromiso, la porción, los Bloques y los Encuentros están en el glosario del marco, §9), en el escenario E7 del marco, «Del problema a las tareas del equipo», y con las historias de E1 (el alta del tramo con su superficie) y de E2 (el alta del bacheo) (Marco de referencia, §2). E1 a E7 son los escenarios del marco; C1 a C5, sus contextos (§3); I0 a I7, las etapas del caso (§5). Sirve también a quien integra IA en la aplicación: su ruta de lectura (RL-3) lee sólo este capítulo de la guía 3, antes de U-N12.2 (en la guía 6). Quien entra por esa ruta sin leer [U-N7.2](#u-n7-2) encuentra el Product Goal y los siete objetivos de producto del Plan en el paso 3 de EJ-N7.6.

**Qué deja.** Descomponer una épica en historias con rol, acción y beneficio, escribir sus criterios «dado, cuando, entonces» y corregir una historia mal escrita. El artefacto son las historias de la porción, cada una con la ficha de `Plantilla-Historia-De-Usuario.md`. Se comprueba con el punto 1 de la definición de terminado del Plan: «criterios de aceptación demostrados ante un compañero».

**Qué hay que saber antes.**
- [U-N7.2](#u-n7-2) (guía 3, «Del problema al Product Goal»): el problema, la visión y el Product Goal de la etapa.
- U-N9.1 (en el complemento de Mapas) y U-N9.2 (en el complemento de Mapas) (complemento de Mapas): sólo para la parte de la entrevista que releva la geometría ([T-N7.3.2](#t-n7-3-2)). La ruta del novato los lee antes de este capítulo.
- La definición de terminado aparece como vecina del criterio de aceptación. El capítulo 0 de esta guía la da en una línea; la enseña T-N5.6.3 (en la guía 2) (guía 2).

Las historias del caso, HC-1 a HC-9, están dadas en el [Caso de estudio, §3.2](Caso-De-Estudio.md#cde-historias): la guía 1 y la guía 2 ya las usaron como dato. Este capítulo enseña a producirlas, y las del caso son el modelo terminado contra el que el lector compara las suyas.

**Temas.** [T-N7.3.1 Épica](#t-n7-3-1) · [T-N7.3.2 Descubrir funcionalidades](#t-n7-3-2) · [T-N7.3.3 Historia de usuario](#t-n7-3-3) · [T-N7.3.4 Criterio de aceptación](#t-n7-3-4)

<a id="t-n7-3-1"></a>
### T-N7.3.1 Épica

Marca PPS: esencial (tarea 2) · Escenarios: E7 · Ejemplos: EJ-N7.6 (AC, paso 4, «Épicas»)

#### 1. Resumen ejecutivo

**Qué se aprende.** A dividir el objetivo de la etapa en pocas capacidades grandes del producto, y a reconocer lo que no es una de ellas: una regla que vale para todas, un entregable de operación o un estudio.

**Qué se necesita.** El Product Goal de T-N7.2.3 (en la guía completa) y la tabla de los siete objetivos de producto del Plan, que trae EJ-N7.6 en su paso 3.

El Product Goal del caso, el módulo de red vial e inventario de la etapa base, completo, es demasiado grande para escribirlo como una sola historia y demasiado vago para repartirlo entre tres practicantes. El paso intermedio es nombrar las capacidades grandes que el producto tiene que tener: registrar la red y su inventario, corregir la geometría desde QGIS (el programa de mapas de escritorio que usa el organismo), mostrar un mapa de consulta. Cada una es una épica, y de cada épica van a salir varias historias. La sección enseña a armar esa lista desde los objetivos del Plan y a dejar afuera lo que, aunque el Plan lo pida, no es una capacidad que alguien use.

#### 2. Definición

Dos términos de apoyo. Una **capacidad** es algo que el producto le permite hacer a alguien como unidad de valor completa: registrar un tramo es una; guardar la fecha de cada escritura, no. El **período** (Sprint) es el de Cómo leer esta guía, 0.5 (en la guía completa).

**¿Qué grandes capacidades necesita el producto?**

**Respuesta: las épicas: las capacidades del producto tan grandes que no se terminan en un período, y que se parten en varias historias de usuario.**

Resuelve el salto entre un objetivo que abarca la etapa entera y las historias, que caben en un período. El glosario de Agile Alliance, la asociación que mantiene un glosario público de prácticas ágiles (en adelante, `AA`), la define así: «An epic is a large user story that cannot be delivered as defined within a single iteration or is large enough that it can be split into smaller user stories» (una épica es una historia grande que no se puede entregar tal como está en una sola iteración, es decir, en un período, o que es lo bastante grande para partirse en historias más chicas), y agrega: «There is no standard form to represent epics» (no hay una forma estándar de escribirlas). La *Guía de Estudio — Cómo arrancar un proyecto con Scrum*, de Lab-Documentos (en adelante, `EG`), dice lo mismo con el vocabulario del producto: «una capacidad funcional completa del sistema que es demasiado grande para completarse en un solo sprint» (`EG`, «Paso 2 — Identificar las Épicas»). **Qué no es:** una historia, que sí cabe en un período y la usa una persona concreta ([T-N7.3.3](#t-n7-3-3)). Tampoco es el Product Goal: el objetivo describe el estado del producto al final de la etapa; las épicas son las capacidades que lo componen.

La épica no es una pieza de Scrum. *The Scrum Guide*, de Ken Schwaber y Jeff Sutherland, en su versión de noviembre de 2020 (en adelante, la Scrum Guide), es la fuente que define Scrum. En su texto completo, bajado de su página el 2026-12-09, las palabras «epic» y «user story» no aparecen ni una vez (se buscaron sin distinguir mayúsculas, sobre la página entera). La guía se declara «purposefully incomplete» (incompleta a propósito) y dice: «Various processes, techniques and methods can be employed within the framework». La épica es una de esas técnicas: una práctica que se suma a Scrum.

**¿Cómo se llama una necesidad que vale para todas las capacidades del producto, pero que nadie usa por sí sola?**

**Respuesta: un requisito transversal: no se vuelve épica; se escribe como una historia propia o como una condición que cumplen todas.**

Resuelve qué hacer con lo que el Plan pide y no es una capacidad. El Plan de Trabajo describe la etapa base con siete objetivos de producto. Cuatro son capacidades: el 1 (red vial e inventario), el 3 (alta y corrección desde QGIS), el 4 (mapa web de consulta) y el 6 (acceso de sólo lectura desde QGIS). Los otros tres no lo son. El 2, «Fecha y autor automáticos de toda escritura, desde la aplicación o QGIS, sin suplantación», vale para cualquier alta o modificación: en el caso se escribe como la historia HC-8 y, además, como el punto 5 de la definición de terminado, «fecha y autor en toda escritura». El 5, «Contenedores, respaldo y restauración probados, documentación técnica, informe de traspaso con propuesta para la Etapa 1», es un entregable de operación, y su parte de contenedores entra en HC-9. El 7 es un estudio de factibilidad: un informe, no algo que el sistema hace. Llamar «requisito transversal», «entregable de operación» y «estudio» a estos tres es criterio de esta guía. **Qué no es:** una épica sin historias, ni una épica que se reparte entre todas. Si el autor y la fecha fueran una épica, habría que terminarla antes o después de las demás, y en realidad tiene que estar en cada una.

El artefacto de esta sección es la lista de épicas, cada una con su objetivo de producto y la parte que entra en el compromiso. La pregunta siguiente la usa: ¿qué necesita, dentro de cada épica, cada rol del sistema? ([T-N7.3.2](#t-n7-3-2)).

```mermaid
flowchart LR
  PG["Product Goal de la etapa"] --> EP1["ÉP-1 · Red vial e inventario"]
  PG --> EP2["ÉP-2 · Alta y corrección de tramos desde QGIS (Bloques)"]
  PG --> EP3["ÉP-3 · Mapa web de consulta (Bloques)"]
  PG --> EP4["ÉP-4 · Consulta de toda la información desde QGIS (Bloques)"]
  EP1 --> A["HC-1 a HC-4 (E1)"]
  EP1 --> B["HC-5 y HC-6 (E2)"]
  TR["Sin épica: valen para toda escritura"] --> C["HC-7 y HC-8"]
  OP["Sin épica: operación"] --> D["HC-9"]
```

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Partir el Product Goal en épicas antes de escribir historias | C3: ÉP-1 entra en parte en el compromiso; ÉP-2 a ÉP-4 son de los Bloques |
| E1 | Sus historias (HC-1 a HC-4, zonas, rutas y tramo) cuelgan de ÉP-1, red vial e inventario | — |
| E2 | Sus historias (HC-5 y HC-6, el bacheo) cuelgan también de ÉP-1 | — |
| E4 | HC-9 no cuelga de ninguna épica: es un entregable de operación | — |
| E3 | No aplica: la corrección desde QGIS es ÉP-2, fuera del compromiso; esta guía no usa E3 | — |
| E5, E6 | No aplica: son la extensión opcional (`X`), fuera del compromiso | — |

En C1 no hay épicas del mismo modo. La línea C, el desarrollo guiado por especificaciones (SDD), parte de una funcionalidad que alguien ya trae, no de un objetivo que se descompone. Contraste con C: U-N8.1 (en la guía 5).

#### 4. Ejemplos concretos

**EJ-N7.6 (AC), paso 4.** El descenso vial de la línea B, del problema al compromiso validado. Su paso 4 demuestra cómo salen las épicas de los objetivos de producto del Plan. Estado: construido, con `SALIDA.md`; es un documento, sin código ni ejecución. Precondiciones: haber leído los pasos 1 a 3 del mismo documento (problema, visión y Product Goal). Resultado esperado: cuatro épicas, una por objetivo funcional, y los tres objetivos que no son capacidad con su destino. Los nombres cortos son redacción del ejemplo. La tabla, como está en el documento:

| Épica | Objetivo de producto | ¿En el compromiso? |
| --- | --- | --- |
| ÉP-1 · Red vial e inventario | 1 | En parte: zonas y rutas, el tramo con su superficie (E1) y el bacheo (E2) |
| ÉP-2 · Alta y corrección de tramos desde QGIS | 3 | No: Bloques |
| ÉP-3 · Mapa web de consulta | 4 | No: Bloques |
| ÉP-4 · Consulta de toda la información desde QGIS | 6 | No: Bloques |

ÉP-1 no se termina en un período: pide zonas y rutas, el tramo, el bacheo y, después, los otros cinco tipos de elemento que prioriza el organismo. Cuatro épicas para una etapa base está dentro de lo que `EG` llama «Cantidad típica al inicio: entre 4 y 8 épicas para un MVP», es decir, para el producto mínimo viable (MVP), la primera versión que ya resuelve el problema; es una regla práctica de esa guía, no un límite. Dónde: en este repositorio, `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/Descenso-Vial.md`, «Paso 4 · Épicas».

**Cómo se usa.** Antes de mirar la tabla, tomá los siete objetivos del paso 3 de EJ-N7.6 y marcá, para cada uno, si es una capacidad que alguien usa. Después compará tu lista con la del paso 4. Para terminar, abrí la tabla «Las épicas y sus historias» de EJ-N7.7 ([T-N7.3.3](#t-n7-3-3)) y comprobá que dice lo mismo: HC-1 a HC-6 bajo red vial e inventario, y HC-7, HC-8 y HC-9 sin épica.

#### 5. Preguntas guía

- Te dan un objetivo de producto nuevo, «Exportar el inventario a una planilla para la oficina de planeamiento». ¿Es una épica, una historia o un requisito transversal? (ILUSTRATIVO: el objetivo es inventado.)
  *Pista:* las definiciones de capacidad y de período, al comienzo de la parte 2, y el «qué no es» de sus dos bloques.
- ¿Por qué el objetivo 2 del Plan aparece dos veces en el caso, como historia y como punto del terminado?
  *Pista:* el segundo bloque de la parte 2, y el punto 5 de la definición de terminado que cita.
- ÉP-1 está «en parte» en el compromiso. ¿Qué parte queda para después, y en qué historias la vas a escribir?
  *Pista:* la columna «¿En el compromiso?» de la tabla de la parte 4, y el párrafo que la sigue.
- ¿Cuándo no aplica? Cuando la necesidad cabe entera en un período: si una historia ya alcanza, no hace falta una épica que la contenga. Tampoco aplica a lo que vale para todas las historias.
  *Pista:* el «qué no es» de los dos bloques de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Épica: Base de datos» | «ÉP-1 · Red vial e inventario»: una capacidad que alguien usa, con su objetivo del Plan |
| «Épica: Auditoría», con una historia por pantalla para guardar el autor | La fecha y el autor como historia propia (HC-8) y como punto del terminado |
| Diez épicas para cuatro objetivos funcionales | Una épica por objetivo funcional, y los objetivos que no son capacidad con su destino dicho |

**Antipatrones.**
- **La épica por capa.** «Base de datos», «API» y «Pantallas» son partes de la arquitectura, no capacidades: ningún usuario usa una capa.
- **Todo objetivo es una épica.** Copiar la lista de objetivos del Plan sin preguntar cuál es una capacidad.
- **La épica eterna.** Una épica sin historias escritas ni parte comprometida no ordena nada.

**Puntos clave.**
- Una épica es una capacidad grande que no cabe en un período y se parte en historias.
- No es una pieza de Scrum: es una práctica que se le suma.
- Lo que vale para todas las capacidades no es una épica: va como historia propia o como condición de todas.

#### 7. Anexo

El artefacto es la lista de épicas. No tiene archivo propio en la guía: se comenta aquí.

| Columna | Pregunta que la completa |
| --- | --- |
| Épica | ¿Qué capacidad del producto nombra, sin nombrar una tecnología ni una capa? |
| Objetivo de producto | ¿De qué objetivo del Plan sale? |
| ¿En el compromiso? | ¿Qué parte entra en las 60 h del compromiso, y qué parte queda para los Bloques? |
| Historias | ¿Qué historias cuelgan de ella? (se completa en [T-N7.3.3](#t-n7-3-3)) |

**Lista de verificación.**
- [ ] Cada épica nombra una capacidad que alguien usa.
- [ ] Cada objetivo de producto del Plan tiene destino: una épica, una historia, un punto del terminado o un estudio.
- [ ] Ninguna épica es una capa de la arquitectura.

**Fuentes.**
- `AA`: Agile Alliance, *Agile Glossary*, «Epic»: <https://agilealliance.org/glossary/epic/>, consultada el 2026-12-09.
- La Scrum Guide: Ken Schwaber y Jeff Sutherland, *The 2020 Scrum Guide*, versión de noviembre de 2020, licencia CC BY-SA 4.0: <https://scrumguides.org/scrum-guide.html>, consultada el 2026-12-09.
- `EG`: *Guía de Estudio — Cómo arrancar un proyecto con Scrum*, «Paso 2 — Identificar las Épicas», `Guides/Metodologia-Agiles/Scrum-Guide/Estudio-Guide.md`, en el repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `82b2fe1`, consultado el 2026-12-09.
- En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/` (pasos 3 y 4); `01-Marco-De-Referencia/Marco-De-Referencia.md`, §2, §3 y §9.

<a id="t-n7-3-2"></a>
### T-N7.3.2 Descubrir funcionalidades

Marca PPS: esencial (tarea 2) · Escenarios: E7 · Ejemplos: EJ-N7.5 (AC); EJ-N7.6 (AC, pasos 5 y 6; ver [T-N7.3.1](#t-n7-3-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A averiguar con los usuarios qué necesita cada rol, con una entrevista preparada, y a tratar los pedidos sueltos de una idea inicial como preguntas para esa entrevista y no como historias ya escritas.

**Qué se necesita.** Las épicas de [T-N7.3.1](#t-n7-3-1) y un compañero que haga de usuario.

Las épicas dicen qué capacidades grandes tiene el producto; no dicen qué quiere hacer, dentro de cada una, la persona que carga tramos o la que sólo consulta. Eso no se deduce en un escritorio: se pregunta. Una idea inicial suele traer frases como «Quiero ver los tramos de una ruta», y es tentador copiarlas como historias. Pero a esas frases les falta casi todo: qué datos, con qué límites, qué pasa cuando algo sale mal. Esta sección enseña a llevarlas a una entrevista y a salir de ella con funcionalidades descubiertas por rol, que son la materia prima de las historias.

#### 2. Definición

Cuatro términos de apoyo. Una **entrevista** es una conversación preparada con una persona que va a usar el sistema. El **guion** es la lista de preguntas que se lleva a la entrevista. Un **perfil** es un tipo de usuario del sistema: en el caso, quien carga datos, quien sólo consulta y el técnico que usa QGIS. Una **funcionalidad** es algo que el sistema hace para alguien, dicho todavía sin la forma de una historia.

**¿Cómo sabemos qué necesita cada rol del sistema?**

**Respuesta: descubriéndolo con quienes lo van a usar: una entrevista por perfil, con un guion, que deja las funcionalidades descubiertas de cada rol.**

Resuelve que el equipo construya lo que el organismo necesita y no lo que imagina. Es lo que pide la tarea 1 del Plan de Trabajo: «Entrevistar a usuarios clave, al menos uno por perfil (carga de datos, técnico que usa QGIS, consulta), con un guion revisado por el tutor de la facultad, y registrar los casos de uso actuales». La misma tarea pide relevar «el trabajo actual con la geometría», y su entregable es «Minuta, guion y entrevistas, proceso actual con geometría y consulta rápida, glosario». Las palabras de esa parte de la entrevista (geometría, progresiva, sistema de referencia de coordenadas, KMZ) son del complemento de Mapas: qué es un servicio de mapas y qué es un sistema de información geográfica, en U-N9.1 (en el complemento de Mapas); la geometría, la progresiva y los formatos, en U-N9.2 (en el complemento de Mapas). **Qué no es:** copiar los pedidos de la idea inicial (el bloque siguiente). Tampoco es escribir la historia: el descubrimiento deja la materia prima, y la historia la ordena ([T-N7.3.3](#t-n7-3-3)).

Para practicar sin un organismo real, esta guía propone una entrevista simulada: un compañero actúa uno de los perfiles del caso, con los datos de la idea inicial (EJ-N7.5), y el otro lo entrevista con un guion. Después contrastan lo que descubrieron con las historias del caso. Es criterio de esta guía: la simulación entrena el guion y la escucha, y no reemplaza las entrevistas con usuarios reales que pide el Plan.

**¿Qué es un enunciado suelto del tipo «Quiero ver los tramos dibujados en un mapa», tal como aparece en una primera charla con el organismo?**

**Respuesta: un pedido: un insumo del descubrimiento, todavía sin rol preciso, sin límites y sin criterio.**

Resuelve qué hacer con lo que el organismo dice antes de la entrevista. El pedido se escucha y se anota, pero se lleva a la entrevista como pregunta: ¿quién lo necesita?, ¿qué datos?, ¿qué pasa si un dato falta? **Qué no es:** una historia, porque no dice cómo se comprueba. Tampoco es un requisito aceptado: un pedido puede quedar para un bloque posterior o no ser una funcionalidad. En EJ-N7.5, «Quiero ver los tramos dibujados en un mapa» queda para el Bloque 1, y «Quiero que el sistema sea rápido» no es una historia sino una métrica de calidad.

El artefacto de esta sección es la lista de funcionalidades descubiertas, por rol, con lo que se acordó en la entrevista. La pregunta siguiente la usa: ¿qué puede hacer, concretamente, cada uno de esos usuarios? ([T-N7.3.3](#t-n7-3-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | La entrevista por perfil, antes de escribir historias | C3: el Plan pide historias completas para el compromiso y listadas para los Bloques; la entrevista pregunta por los dos |
| E1 | Lo que se descubre con quien carga y quien consulta sobre zonas, rutas y tramos termina en HC-1 a HC-4 | C4: la superficie del tramo aparece en la entrevista como pregunta (¿qué tipos existen?) |
| E2 | Lo que se descubre con quien carga sobre el bacheo termina en HC-5 y HC-6 | — |
| E4 | Lo que pide quien evalúa, ver el sistema en otra computadora, termina en HC-9 | — |
| E3 | No aplica: la entrevista con el técnico de QGIS releva la geometría, pero su escenario es de los Bloques y esta guía no lo usa | — |
| E5, E6 | No aplica: extensión opcional (`X`), fuera del compromiso | — |

En C1 hay diferencia. El ciclo de SDD (Spec Kit) arranca de una funcionalidad que alguien ya trae y no releva requerimientos. Contraste con C: U-N8.1 (en la guía 5).

#### 4. Ejemplos concretos

**EJ-N7.5 (AC).** La idea inicial del caso y su descubrimiento. Demuestra que un «Quiero…» no es todavía una historia: le faltan el rol preciso, los límites y los criterios. Estado: construido, con `SALIDA.md`; es un documento, sin código ni ejecución. Los datos son ILUSTRATIVO: la idea la redacta el ejemplo desde el caso de estudio y no es un documento del organismo. Precondiciones: haber leído el problema del caso (Marco de referencia, §1). Resultado esperado: para cada pedido, saber si llegó a una historia, si quedó para un bloque o si no es una historia, y qué tuvo que agregar el equipo.

El documento trae doce pedidos en su sección 4, agrupados por quién los hace, cinco preguntas para la primera entrevista en la sección 5 y, en la sección 6, adónde llegó cada pedido. Tres filas de esa tabla, textuales:

| Pedido | Adónde llegó | Qué le faltaba al pedido |
| --- | --- | --- |
| Cargar los tramos de cada ruta | HC-2 · Dar de alta un tramo con su superficie | La superficie, las progresivas, el formato del código y los rechazos |
| Que quien consulta no cambie nada | HC-7 · Quien consulta ve todo y no modifica | Que la negativa vale también llamando a la API, no sólo en el panel |
| Ver los tramos en un mapa | Ninguna historia en esta versión | La geometría y el mapa son del Bloque 1 |

**Cómo se usa** (el orden de su `README.md`, con la variante de T-N7.2.1 [en la guía completa]: la sección 1 se lee al final):
1. Leé las secciones 2 y 3 de `Idea-Inicial.md` y escribí el problema en una oración que no nombre pantallas ni tecnología; después comparala con la sección 1.
2. Leé la sección 4 y anotá, para cada pedido, qué le preguntarías al usuario en la entrevista.
3. Compará tus preguntas con las de la sección 5.
4. Recién entonces leé la sección 6 y compará cada pedido con la historia a la que llegó.

Para contar los pedidos, desde la carpeta del ejemplo, la orden de su `SALIDA.md`:

```bash
grep -c '^- Quiero' Idea-Inicial.md
```

Salida registrada: `12`. La tabla de la sección 6 tiene una fila por pedido: doce. Dónde: en este repositorio, `Ejemplos/03-Tradicional/EJ-N7.5-Idea-Y-Descubrimiento/`, con `Idea-Inicial.md` y `SALIDA.md`.

**EJ-N7.6 (AC), pasos 5 y 6** (ver [T-N7.3.1](#t-n7-3-1)). De él se usa una frase: los pedidos de la idea se llevan a la entrevista del relevamiento, y de ahí salen las historias. Su qué no es dice lo mismo que esta sección: el paso 5 no es copiar los «Quiero…» de la idea.

#### 5. Preguntas guía

- Vas a entrevistar a la persona de carga. ¿Qué tres preguntas de tu guion salen directamente de los pedidos de EJ-N7.5?
  *Pista:* las secciones 4 y 5 de `Idea-Inicial.md`, y la columna «Qué le faltaba al pedido» de la sección 6.
- Un compañero trae la lista de historias copiada de los «Quiero…» de la idea. ¿Qué le falta, y cómo lo mostrás?
  *Pista:* el «qué no es» del segundo bloque de la parte 2 y las tres filas citadas en la parte 4.
- ¿Por qué el Plan pide al menos una entrevista por perfil, y no una sola con el organismo?
  *Pista:* la cita de la tarea 1 en el primer bloque de la parte 2.
- ¿Cuándo no aplica? Cuando la necesidad ya está acordada y escrita con sus límites, como las historias del caso dadas: no se vuelve a entrevistar para lo que ya se sabe. Sí aplica cada vez que entra un pedido nuevo.
  *Pista:* el párrafo final de la sección 6 de `Idea-Inicial.md`, sobre las preguntas que ya responde el caso.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Historia 1: Quiero cargar los tramos» | «Pedido: cargar los tramos. Preguntar: qué datos, qué formato de código, qué se rechaza» |
| Una sola entrevista con el jefe del área | Una por perfil: carga, consulta y técnico de QGIS |
| Guion improvisado en la reunión | Guion escrito antes, con las preguntas de la idea y revisado por el tutor |

**Antipatrones.**
- **La idea como requisito.** Tomar los pedidos de la idea inicial como historias listas.
- **La entrevista sin guion.** Volver con anécdotas y sin las respuestas que hacían falta.
- **El pedido que nadie descarta.** Llevar al backlog lo que es una métrica («que sea rápido») o lo que es de otro bloque.

**Puntos clave.**
- Lo que necesita cada rol se pregunta: una entrevista por perfil, con guion.
- Un pedido suelto es una pregunta para la entrevista, no una historia.
- Del descubrimiento sale la lista de funcionalidades por rol, que alimenta las historias.

#### 7. Anexo

Dos artefactos sin archivo propio, que se comentan aquí: el guion de la entrevista y el registro de lo descubierto.

**El guion,** una hoja por perfil:

| Campo | Pregunta que lo completa |
| --- | --- |
| Perfil | ¿Qué tipo de usuario es: carga, consulta o técnico de QGIS? |
| Lo que hace hoy | ¿Cómo hace hoy este trabajo, con qué planillas o sistemas? |
| Los datos | ¿Qué datos usa y cuáles consulta todo el tiempo? |
| Lo que cuesta | ¿Qué le cuesta o le sale mal hoy? |
| Los pedidos de la idea | ¿Qué pedido de la idea es suyo, y qué le falta (quién, qué datos, qué límites)? |
| Lo que no puede faltar | ¿Qué tendría que rechazar el sistema? |
| La geometría (técnico de QGIS) | ¿Quién dibuja, con qué fuente y con qué precisión? (vocabulario: U-N9.2 [en el complemento de Mapas]) |

**El registro de lo descubierto:**

| Columna | Pregunta que la completa |
| --- | --- |
| Rol | ¿Quién lo necesita? |
| Funcionalidad | ¿Qué tiene que poder hacer, en una frase? |
| De qué pedido sale | ¿Qué pedido de la idea lo originó, si alguno? |
| Límite acordado | ¿Qué se acordó en la entrevista que no estaba en el pedido? |
| Pendiente | ¿Qué pregunta quedó sin respuesta, y para quién? |

**Lista de verificación.**
- [ ] Hay al menos una entrevista por perfil.
- [ ] Cada pedido de la idea tiene destino: una funcionalidad, un bloque posterior o «no es una funcionalidad», con el motivo.
- [ ] Cada funcionalidad nombra un rol, no un componente.

**Fuentes.**
- En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.5-Idea-Y-Descubrimiento/` (secciones 4 a 6 de `Idea-Inicial.md`); `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/` (pasos 5 y 6); `01-Marco-De-Referencia/Marco-De-Referencia.md`, §1 y §4.

<a id="t-n7-3-3"></a>
### T-N7.3.3 Historia de usuario

Marca PPS: esencial (tarea 2) · Escenarios: E7, E1, E2 · Ejemplos: EJ-N7.3 (E), EJ-N7.7 (AC)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir una necesidad como historia de usuario, «Como [rol], quiero [acción], para [beneficio]», y a corregir una mal escrita: la que pone un componente como rol o una tecnología como acción.

**Qué se necesita.** La lista de funcionalidades descubiertas de [T-N7.3.2](#t-n7-3-2), la plantilla de historia de usuario de esta guía (anexo) y una terminal con `bash`, `awk`, `sed`, `grep` y `diff` para la verificación de EJ-N7.7. La orden se corrió en Linux con GNU bash 5.2.37, GNU Awk 5.2.1, GNU sed 4.9, GNU grep 3.11 y GNU diffutils 3.10. En Windows se usa Git Bash, como en el complemento de Entorno (U-N6.1, en el complemento de Entorno), o WSL; en Windows queda SIN VERIFICAR.

Una funcionalidad descubierta dice qué necesita alguien; la historia la escribe de modo que cualquiera del equipo la entienda igual: quién la usa, qué quiere hacer y para qué. La forma es corta a propósito: obliga a nombrar a una persona y no a una pieza del sistema, y a decir el beneficio, que es lo que permite discutir si vale la pena. Esta sección muestra historias mal escritas de otro proyecto y su corrección, y después las nueve historias del caso, que son el modelo contra el que el lector compara las suyas. Los criterios que completan cada historia se ven en [T-N7.3.4](#t-n7-3-4).

#### 2. Definición

Dos términos de apoyo. Un **requisito** es una condición que el sistema tiene que cumplir. El **beneficio** es lo que gana quien usa el sistema cuando la historia está hecha: la parte «para…».

**¿Qué puede hacer un usuario concreto?**

**Respuesta: lo que dice una historia de usuario: un requisito escrito desde quien usa el sistema, con la forma «Como [rol], quiero [acción], para [beneficio]» y sus criterios de aceptación.**

Resuelve que el requisito se lea desde la persona y no desde el sistema. El glosario del Plan de Trabajo la define como «Requisito expresado desde la perspectiva de quien usa el sistema, con sus criterios de aceptación». La forma de la frase está en `EG`, «Paso 3 — Construir el Product Backlog»: «Como [rol/actor], quiero [acción concreta], para [beneficio o razón]». En `AA`, el equipo, junto con el cliente o el dueño del producto, «divides up the work to be done into functional increments called “user stories”» (divide el trabajo en incrementos funcionales llamados historias de usuario), y una historia «is not a document; the term encompasses all of the knowledge required to transform version V of the product into version V’ which is more valuable» (no es un documento: abarca todo lo que hace falta saber para pasar de una versión del producto a otra más valiosa). Como la épica, no está en la Scrum Guide: la búsqueda de «user story» sobre su texto completo da cero apariciones ([T-N7.3.1](#t-n7-3-1)).

**Qué no es:** una tarea técnica. La tarea es el trabajo de implementación que pide una historia, capa por capa, y se enseña en T-N7.4.2 (en la guía completa); una historia pide varias. Tampoco es una tecnología: `AA` dice que una historia «does not in general correspond to a technical or user interface component» (en general no corresponde a un componente técnico ni de interfaz). Y no es un caso de uso: `AA` lo dice con esas palabras, «a user story is not a Use Case», y el glosario del Plan lo define aparte, como «Interacción completa entre usuario y sistema para lograr un objetivo». La diferencia está en esas dos definiciones: el caso de uso narra la interacción entera, paso por paso y con sus alternativas; la historia dice la necesidad en una línea, desde quien la tiene, y deja la comprobación a sus criterios (criterio de esta guía). `AA` agrega que las dos ideas «are not equivalent and do not admit a one-to-one mapping» (no son equivalentes y no se traducen una a una). Por eso los casos de uso actuales que registra la entrevista ([T-N7.3.2](#t-n7-3-2)) son insumo, no historias.

**¿Quién tiene que estar del otro lado de la palabra «Como…» para que la frase cuente una necesidad?**

**Respuesta: un rol: una persona, o un grupo de personas, que usa el sistema o que necesita lo que la historia pide; nunca un componente.**

Resuelve el defecto más común de una historia escrita por desarrolladores. El caso de estudio de Lab-Documentos sobre impresión de tickets (en adelante, `CE1`) lo explica así: «El actor debe ser **quien usa la aplicación**: un cajero, un operador, un vendedor, un empleado. La pregunta correcta es: *¿quién está parado frente a la pantalla queriendo imprimir un ticket?*» (`CE1`, §3, «Problema 1»). **Qué no es:** un componente técnico, como «cliente MAUI», «API» o «sistema». Con un componente en el rol, la acción suele volverse técnica y el beneficio desaparece.

En el caso hay un borde. HC-7 y HC-8 empiezan con «Como organismo»: quien escribe no usa el sistema, sino quien pide la regla. Esta guía lo acepta cuando la necesidad es una regla que ningún usuario pide para sí, como los permisos o el autor de cada escritura (criterio de esta guía). Es una decisión que se discute, no una forma más: la parte 5 la pregunta.

El artefacto de esta sección es la historia con su ficha. La pregunta siguiente la usa: ¿cómo sabe un compañero que está cumplida? ([T-N7.3.4](#t-n7-3-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Escribir las historias del compromiso completas y las de los Bloques listadas | C3: completas en el compromiso; en los Bloques, título y criterio principal |
| E1 | HC-1 a HC-4: las consultas de zonas, rutas y tramos, y el alta y la modificación del tramo | C4: HC-2 lleva la superficie, el contexto que cambia el cálculo |
| E2 | HC-5 y HC-6: el alta y la modificación del bacheo sobre un tramo que ya existe | — |
| E4 | HC-9: el tutor quiere ver el sistema levantado en otra computadora | — |
| E3 | No aplica: sus historias son de los Bloques 1 y 2, que el caso no da en esta versión | — |
| E5, E6 | No aplica: extensión opcional (`X`) | — |

En C1 hay diferencia. En la línea B, la historia es el artefacto que fija el comportamiento; en la línea C, ese papel lo cumple la especificación de la funcionalidad, que trae sus propias historias y escenarios. Contraste con C: U-N8.1 (en la guía 5); aquí no se explica.

#### 4. Ejemplos concretos

**EJ-N7.3 (E).** Historias malas y su corrección, en otro proyecto (una aplicación que imprime tickets). Demuestra los dos defectos de esta sección: el componente como rol y la tecnología como acción. Precondiciones: ninguna. Resultado esperado: el lector reconoce los defectos de las tres historias originales antes de leer su análisis. La historia original y su corrección, textuales:

| | Historia |
| --- | --- |
| Original (§2) | «Como cliente MAUI, quiero usar el queryparam Print=UrlEndpoint para conseguir por restapi consultando al urlendpoint el json con el documento para invocar a la impresora» |
| Corregida (§4) | «Como operador, quiero que al navegar con el parámetro de impresión el sistema obtenga el documento a imprimir, para no tener que cargar datos manualmente» |

`CE1` resume el segundo defecto con un par: «❌ "quiero usar el queryparam Print=UrlEndpoint para conseguir por restapi..."» frente a «✅ "quiero seleccionar un documento para imprimirlo como ticket"», y aclara: «Los detalles técnicos (query params, REST API, JSON) van en los **criterios de aceptación** o en notas técnicas de la US, no en el enunciado» (`CE1`, §3, «Problema 2»). MAUI es el marco de .NET para aplicaciones de teléfono y escritorio (Marco de referencia, §3). Dónde: repositorio público Lab-Documentos, `Guides/Metodologia-Agiles/Scrum-Guide/Caso-De-Estudio-1-Guide.md`, §2 a §4, en la revisión `82b2fe1`.

**EJ-N7.7 (AC).** Las historias del tramo y del bacheo: HC-1 a HC-9, copiadas palabra por palabra del caso, cada una con su ficha. Demuestra cómo queda escrito el compromiso de un proyecto chico: nueve historias y 31 criterios. Estado: construido, con `SALIDA.md`; es un documento, sin código ni ejecución. Los datos (zonas, rutas, códigos, progresivas, áreas) son ILUSTRATIVO: son el conjunto de ejemplo del caso. Precondiciones: [U-N7.2](#u-n7-2) leído y `Caso-De-Estudio.md` a mano. Resultado esperado: el `diff` contra el caso vacío, una historia sin «para…» (HC-8) y palabras técnicas en las líneas de HC-7 y HC-9.

Lo que el lector escribe a mano es una historia con su ficha. Una entera, HC-2, como está en el ejemplo:

```markdown
**HC-2 · Dar de alta un tramo con su superficie** (E1, C4; etapa I2). Como persona de carga, quiero registrar un tramo con su código, su superficie y sus progresivas, para que quede en la red y se pueda consultar.
- Dado que la ruta `RN9999` existe y el código `RN99990040` no está usado, cuando doy de alta ese tramo, pavimentado, de 20 a 31,5 km, entonces queda registrado y puedo consultarlo.
- Dado que `RN99990040` ya existe, cuando intento darlo de alta otra vez, entonces el sistema lo rechaza y dice que el código ya existe.
- Dado un código que no respeta el formato, como `RX12`, cuando intento el alta, entonces el sistema lo rechaza y dice cuál es el formato esperado.
- Dada una progresiva de destino igual o menor que la de origen, cuando intento el alta, entonces el sistema la rechaza.
- Dado un pedido al que le falta un dato, o con una superficie que no está en el catálogo, cuando intento el alta, entonces el sistema lo rechaza sin guardar nada.
- Dado un código cuya ruta no existe, como `RN12340010`, cuando intento el alta, entonces el sistema lo rechaza como una regla más del alta, igual que el código repetido.

| Campo de la plantilla | HC-2 |
| --- | --- |
| Id y título | HC-2 · Dar de alta un tramo con su superficie |
| Épica | Red vial e inventario (objetivo de producto 1 del Plan de Trabajo) |
| Escenario, contexto y etapa | E1, C4; etapa I2 |
| Rol | persona de carga |
| Acción («quiero…») | registrar un tramo con su código, su superficie y sus progresivas |
| Beneficio («para…») | que quede en la red y se pueda consultar |
| Criterios «dado, cuando, entonces» | HC-2.1, HC-2.2, HC-2.3, HC-2.4, HC-2.5, HC-2.6, en el orden del texto de arriba (6 criterios) |
| Tareas por capa | se completa en el capítulo 4 |
| Lugar en el backlog | se completa en el capítulo 5 |
| Refinamiento | se completa en el capítulo 5 |
| Casos que demuestran cada criterio | se completa en el capítulo 8 |
| Estado frente al terminado | se completa en el capítulo 8 |
```

**La verificación.** El ejemplo se revisa con un guion de `bash` que no está en el repositorio como archivo: va dentro de su `SALIDA.md`, sección «La orden». Se copia a un archivo `verificar.sh` fuera del repositorio; el guion entero está en `Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/SALIDA.md`, «La orden». Revisa, en este orden: 1, la estructura (secciones y fichas); 2, la copia palabra por palabra del caso; 3, los criterios por historia; 4, la forma «Como…, quiero…, para…»; 5, el rol de cada historia; 6 y 7, la tecnología en la línea de la historia y en los criterios; 8, las remisiones por id.

Se corre desde la raíz del repositorio, con la ruta del caso y la del documento:

```bash
bash verificar.sh 01-Marco-De-Referencia/Caso-De-Estudio.md Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/Historias-Tramo-Bacheo.md
```

El tramo de la salida registrada que usa esta sección, pasos 4 a 6:

```text
== 4. Forma «Como…, quiero…, para…» (las que no tienen «, para»)
HC-8 · Fecha y autor sin suplantación
== 5. Rol de cada historia
HC-1: persona de consulta
HC-2: persona de carga
HC-3: persona de consulta
HC-4: persona de carga
HC-5: persona de carga
HC-6: persona de carga
HC-7: organismo
HC-8: organismo
HC-9: tutor
== 6. Tecnología en la línea de la historia (rol, acción, beneficio)
HC-7: panel,API
HC-9: contenedores
```

Ningún rol es un componente. HC-8 no tiene «para…»: lo que sigue a «quiero…» es una condición, y la ficha lo dice. Las palabras técnicas de HC-7 («ni desde el panel ni llamando a la API») y de HC-9 («sólo con contenedores») se dejan, porque nombran la necesidad: que no haya una puerta trasera, y que el sistema no dependa de una máquina. El texto del caso no se corrige en el ejemplo: el código de las guías 1 y 2 está escrito contra él.

La orden marca, pero no juzga. Busca formas y palabras: una historia vaga, con rol, «quiero» y «para», como «Como usuario, quiero gestionar tramos, para gestionar tramos.», pasa los pasos 4 y 6 sin marca, y el paso 5 muestra su rol sin decir si es un rol del caso (`SALIDA.md`, sección «Una historia vaga»). Con las historias propias del lector, además, el paso 2 no tiene contra qué comparar, porque compara con el caso. Un paso limpio no hace buena la historia: eso lo decide la revisión del compañero ([T-N7.3.4](#t-n7-3-4), parte 4).

**La falla provocada B.** Sobre una copia del documento, fuera del repositorio, la línea de HC-2 se reemplaza por «Como sistema, quiero un endpoint POST que guarde el tramo en PostgreSQL.», con las órdenes de `SALIDA.md`:

```bash
cp Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/Historias-Tramo-Bacheo.md /tmp/historia-mal-escrita.md
sed -i 's/^\*\*HC-2 · Dar de alta un tramo con su superficie\*\* (E1, C4; etapa I2)\. Como persona de carga, .*/**HC-2 · Dar de alta un tramo con su superficie** (E1, C4; etapa I2). Como sistema, quiero un endpoint POST que guarde el tramo en PostgreSQL./' /tmp/historia-mal-escrita.md
bash verificar.sh 01-Marco-De-Referencia/Caso-De-Estudio.md /tmp/historia-mal-escrita.md
```

La salida registrada suma HC-2 a las historias sin «para…», muestra `HC-2: sistema` como rol y `HC-2: endpoint,PostgreSQL` en la línea de la historia, además del `diff` contra el caso. Son los tres defectos de esta sección, marcados por la orden. En una copia fuera del repositorio, el paso 8 da «0 carpeta(s)» para cada id, porque busca las carpetas de los ejemplos junto al documento: no es un defecto de la historia, y pasa igual en la falla provocada A. Dónde: en este repositorio, `Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/`, con `Historias-Tramo-Bacheo.md` y `SALIDA.md` (secciones «La salida» y «Falla provocada B»). En macOS, `grep` y `sed` son los de BSD: la orden se corrió con las herramientas GNU y en macOS queda SIN VERIFICAR.

#### 5. Preguntas guía

- Escribí la historia de la persona de carga que quiere dar de alta un bacheo, sin mirar HC-5. ¿En qué se diferencia la tuya?
  *Pista:* la ficha de HC-5 en EJ-N7.7 y los campos «Rol», «Acción» y «Beneficio» del anexo.
- Te pasan «Como API, quiero una tabla de tramos». ¿Qué tiene mal, y cómo la reescribís?
  *Pista:* el segundo bloque de la parte 2 y el par de EJ-N7.3 en la parte 4.
- HC-8 no tiene «para…». ¿Qué gana el organismo con saber quién cargó qué y cuándo? Escribí tu versión, y dejá la del caso como está.
  *Pista:* la nota de HC-8 en EJ-N7.7 y el paso 4 de la salida de la verificación.
- «Como organismo» en HC-7: ¿es un rol que usa el sistema? ¿Por qué esta guía lo acepta?
  *Pista:* el párrafo sobre el borde del caso, al final de la parte 2.
- ¿Cuándo no aplica? Con el trabajo técnico que no tiene una persona detrás, como configurar el entorno o la integración continua: no se fuerza como historia. Se anota como trabajo técnico sin historia (T-N7.4.2, en la guía completa).
  *Pista:* el «qué no es» del primer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Como sistema, quiero un endpoint POST que guarde el tramo en PostgreSQL» | «Como persona de carga, quiero registrar un tramo con su código, su superficie y sus progresivas, para que quede en la red y se pueda consultar» (HC-2) |
| «Como usuario, quiero gestionar tramos» | Un rol del caso (consulta o carga) y una acción que se puede mostrar: consultar, dar de alta, modificar |
| «Como persona de carga, quiero dar de alta un tramo» | La misma historia con su «para…», que permite decidir si vale la pena |

**Antipatrones.**
- **El componente como rol.** «Como API», «Como sistema», «Como cliente MAUI».
- **La tecnología en la acción.** Endpoints, tablas, parámetros: van en los criterios o en las tareas, no en la frase.
- **El usuario genérico.** «Como usuario» oculta que consulta y carga tienen permisos distintos (HC-7).
- **La historia que es una tarea.** «Crear la tabla de tramos» no es una historia: es una tarea de una (T-N7.4.2, en la guía completa).

**Puntos clave.**
- La historia dice quién usa, qué quiere hacer y para qué, sin nombrar tecnología.
- El rol es una persona o un grupo, nunca un componente.
- La historia no es una tarea ni un caso de uso, y no está en la Scrum Guide: es una práctica que se suma.

#### 7. Anexo

La plantilla es un archivo de esta guía, `Plantilla-Historia-De-Usuario.md`: una ficha de doce campos debajo del texto de la historia. Aquí se comentan los seis campos de este tema; los criterios, en [T-N7.3.4](#t-n7-3-4), y los demás, en el capítulo que los completa.

| Campo | Pregunta que lo completa | Se completa en |
| --- | --- | --- |
| Id y título | ¿Cómo la nombro sin nombrar tecnología? | Este tema |
| Épica | ¿Qué capacidad grande la contiene, o por qué no tiene? | Este tema ([T-N7.3.1](#t-n7-3-1)) |
| Escenario, contexto y etapa | ¿En qué escenario del marco vive, con qué contexto y en qué etapa se cierra? | Este tema |
| Rol | ¿Quién la usa o la necesita: un rol, no un componente? | Este tema |
| Acción («quiero…») | ¿Qué quiere hacer, dicho sin tecnología? | Este tema |
| Beneficio («para…») | ¿Qué gana cuando está hecha? | Este tema |
| Criterios «dado, cuando, entonces» | ¿Cómo sabe un compañero que está cumplida? | [T-N7.3.4](#t-n7-3-4) |
| Tareas por capa · Lugar en el backlog · Refinamiento · Casos · Estado frente al terminado | — | Capítulos 4, 5 y 8 |

**Lista de verificación.**
- [ ] El rol es una persona o un grupo del caso, no un componente.
- [ ] La acción no nombra tecnología, salvo cuando la palabra técnica nombra la necesidad misma, como en HC-7 y HC-9 (parte 4).
- [ ] La historia tiene su «para…», o la ficha dice por qué no.
- [ ] La épica está dicha, o el motivo de que no tenga.

**Fuentes.**
- `AA`: Agile Alliance, *Agile Glossary*, «User Stories»: <https://agilealliance.org/glossary/user-stories/>, consultada el 2026-12-09.
- La Scrum Guide (ver [T-N7.3.1](#t-n7-3-1)).
- `EG`, «Paso 3 — Construir el Product Backlog (User Stories + MoSCoW)», y `CE1`: *Caso de Estudio 1 — Impresión de tickets desde aplicación MAUI híbrida*, `Guides/Metodologia-Agiles/Scrum-Guide/Caso-De-Estudio-1-Guide.md`, §2 a §4 (EJ-N7.3). Repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `82b2fe1`, consultados el 2026-12-09.
- En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/`; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.

<a id="t-n7-3-4"></a>
### T-N7.3.4 Criterio de aceptación

Marca PPS: esencial (tarea 2) · Escenarios: E7, E1, E2 · Ejemplos: EJ-N7.7 (AC; ver [T-N7.3.3](#t-n7-3-3))

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir los criterios de una historia con la forma «dado, cuando, entonces», uno por regla, de modo que un compañero pueda comprobarlos sin preguntarle al autor.

**Qué se necesita.** Una historia escrita con [T-N7.3.3](#t-n7-3-3) y el conjunto de datos de ejemplo del caso ([Caso de estudio, §3.1](Caso-De-Estudio.md#cde-datos-ejemplo)).

Una historia dice qué quiere alguien; no dice cuándo está hecha. «Quiero registrar un tramo» puede darse por cumplida con un formulario que guarda cualquier cosa. Los criterios cierran esa puerta: cada uno parte de una situación concreta, hace una acción y dice qué se tiene que ver. Son también la entrada de la guía 2, que convierte cada criterio en un caso de prueba. Esta sección enseña a escribirlos, a cubrir con ellos lo que el sistema tiene que rechazar y a no confundirlos con la definición de terminado, que vale para todas las historias.

#### 2. Definición

**¿Cómo sabe un compañero que la historia está cumplida?**

**Respuesta: con los criterios de aceptación de la historia: condiciones verificables, escritas como «dado, cuando, entonces», que tienen que cumplirse para aceptarla.**

Resuelve que «hecha» signifique lo mismo para quien la escribió y para quien la revisa. El glosario del Plan de Trabajo lo define como «Condición verificable, redactada como «dado, cuando, entonces», que debe cumplirse para dar por aceptada una historia de usuario». La forma viene de una plantilla conocida; `AA` la describe así: «The Given-When-Then formula is a template intended to guide the writing of acceptance tests for a User Story: (Given) some context, (When) some action is carried out, (Then) a particular set of observable consequences should obtain». Es decir: *dado* un contexto, *cuando* se hace una acción, *entonces* se observa un resultado. La palabra que importa es «observable»: el «entonces» tiene que poder verse. **Qué no es:** la definición de terminado. El criterio es de una historia; el terminado es común a todas. La Scrum Guide lo define como «a formal description of the state of the Increment when it meets the quality measures required for the product» (la descripción formal del estado del incremento cuando cumple las medidas de calidad del producto), y el Plan fija seis puntos, el primero de los cuales usa los criterios: «1. Cumple sus criterios de aceptación, lo que se demuestra ante un compañero» (Plan de Trabajo, Anexo B). Lo enseña T-N5.6.3 (en la guía 2) (guía 2). Tampoco es el caso de prueba: el criterio pertenece a la historia y el caso, a la prueba que lo demuestra (T-N5.6.1, en la guía 2).

El caso tiene una excepción, y la ficha la dice. Cuando un objetivo de producto del Plan pide su propia demostración, el caso lo escribe como historia aunque coincida con un punto del terminado. El objetivo 2, «Fecha y autor automáticos de toda escritura», es HC-8 y es también el punto 5. El objetivo 5, «Contenedores, respaldo y restauración probados», es HC-9: su criterio HC-9.1 pide lo mismo que el punto 4 («el sistema levanta desde cero»), y HC-9.3, lo mismo que el punto 3 («integración contra PostGIS»). En la ficha de las dos, el campo «Épica» nombra el objetivo del que salen. Fuera de esos casos, lo que vale para todas las historias va al terminado y no se repite como criterio (criterio de esta guía).

**¿Qué parte de una historia dice lo que el sistema tiene que negarse a hacer?**

**Respuesta: los criterios de rechazo: uno por cada regla que el dato tiene que respetar, con el dato concreto que la rompe.**

Resuelve que la historia cubra las reglas y no sólo el camino feliz. En HC-2, un criterio dice qué pasa cuando todo está bien (HC-2.1) y cinco dicen qué se rechaza: el código repetido, el formato, las progresivas, el dato que falta o fuera del catálogo, y la ruta que no existe. El Plan pide que las historias, entre todas, cubran el criterio de cierre del compromiso, el que dice cuándo está cumplido: se redactan «de modo que cada cláusula del criterio de cierre quede cubierta (Anexo B)». Que cada regla tenga su rechazo es criterio de esta guía. `EG` y `CE1` dan una regla práctica distinta, «al menos 3 escenarios por US (happy path + edge cases)» (`CE1`, §3, «Problema 3»). Esta guía no fija un número: HC-1 y HC-4 tienen dos criterios, el caso feliz y un rechazo, y HC-2 tiene seis, el caso feliz y cinco rechazos (criterio de esta guía). **Qué no es:** el mensaje de error exacto. El criterio dice que el sistema rechaza y, si hace falta, qué tiene que decir («dice cuál es el formato esperado»); las palabras del mensaje las fija el código, y se capturan al correrlo.

Un término de apoyo: un **caso borde** es una situación en el límite de una regla, como una progresiva de destino igual a la de origen.

El artefacto de esta sección es la historia completa, con sus criterios numerados. La pregunta siguiente la usa: ¿qué trabajo de implementación pide, capa por capa? (T-N7.4.1, en la guía completa). Y la guía 2 la usa para escribir un caso por criterio.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Cada historia del compromiso sale con sus criterios; las de los Bloques, con su criterio principal | C3: completas en el compromiso, uno principal en los Bloques |
| E1 | HC-2.1 a HC-2.6 cubren el alta del tramo: el caso feliz y cinco rechazos | C4: HC-2.5 rechaza una superficie que no está en el catálogo |
| E2 | HC-5.2 a HC-5.4 rechazan la progresiva fuera del tramo, el área no positiva y el tramo inexistente | — |
| E4 | HC-9.1 a HC-9.3: el sistema se levanta desde un clon limpio, sin pasos a mano | — |
| E3 | No aplica: sus historias son de los Bloques, que el caso no da en esta versión | — |
| E5, E6 | No aplica: extensión opcional (`X`) | — |

En C1 hay diferencia. En la línea B, el criterio «dado, cuando, entonces» vive en la historia; en la línea C, la especificación trae sus propios escenarios con la misma forma: en la plantilla de Spec Kit, la herramienta de SDD de la guía 5, los «Acceptance Scenarios» se escriben «**Given** [initial state], **When** [action], **Then** [expected outcome]» (`templates/spec-template.md`). Contraste con C: U-N8.1 (en la guía 5).

#### 4. Ejemplos concretos

**EJ-N7.7 (AC)** (ver [T-N7.3.3](#t-n7-3-3)). De él se usan los criterios. Cada uno se numera por su lugar en la historia: HC-2.3 es el tercer «dado, cuando, entonces» de HC-2, y es el `CA-3` de la plantilla. La guía 2 usa la misma numeración: EJ-N5.9 convierte los criterios de HC-2 y HC-5 en casos de prueba ([U-N5.6](Guia-2-Preliminar.md#u-n5-6)). La ficha cuenta los mismos criterios que el texto, 31 en total; lo muestra el paso 3 de la orden de [T-N7.3.3](#t-n7-3-3).

**La falla provocada A.** Una palabra cambiada en un criterio. En HC-2.4, «igual o menor» pasa a «menor»: la historia sigue pareciendo correcta, pero deja de pedir que se rechace un tramo de largo cero. Con las órdenes de `SALIDA.md`, desde la raíz del repositorio:

```bash
cp Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/Historias-Tramo-Bacheo.md /tmp/criterio-tocado.md
sed -i 's/^- Dada una progresiva de destino igual o menor que la de origen,/- Dada una progresiva de destino menor que la de origen,/' /tmp/criterio-tocado.md
bash verificar.sh 01-Marco-De-Referencia/Caso-De-Estudio.md /tmp/criterio-tocado.md
```

Lo que mostró, en el paso 2 (y no aparece la línea «diff: sin diferencias»):

```text
== 2. Copia palabra por palabra (diff vacío = igual)
8c8
< - Dada una progresiva de destino igual o menor que la de origen, cuando intento el alta, entonces el sistema la rechaza.
---
> - Dada una progresiva de destino menor que la de origen, cuando intento el alta, entonces el sistema la rechaza.
```

Un criterio no se cambia para que algo pase. Si el código no cumple HC-2.4, se corrige el código; si el criterio está mal, se discute con quien lo pidió y se cambia en el caso, no en la copia. Dónde: `Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/SALIDA.md`, «Falla provocada A».

**Cómo se demuestra ante un compañero.** En la etapa I0 todavía no hay sistema que correr: la demostración del punto 1 del terminado llega con el código, y el capítulo 8 la planifica. Lo que se hace ahora es la revisión del criterio. El compañero lee cada criterio y dice qué dato usaría, qué acción haría y qué esperaría ver. Si no puede decirlo sin preguntar, el criterio no es verificable todavía. Es criterio de esta guía.

#### 5. Preguntas guía

- Escribí tres criterios para HC-6, «Modificar un bacheo», antes de mirar los del caso. ¿Cuál de los tuyos no podría comprobar un compañero?
  *Pista:* los criterios de HC-6 en EJ-N7.7 y la palabra «observable» del primer bloque de la parte 2.
- ¿Por qué HC-2.4 dice «igual o menor» y no sólo «menor»? ¿Qué tramo entraría con la segunda versión?
  *Pista:* la falla provocada A de la parte 4.
- Un compañero pone en los criterios de HC-2 «el código tiene pruebas unitarias». ¿Es un criterio de esa historia?
  *Pista:* el «qué no es» del primer bloque de la parte 2: el punto 2 del terminado.
- HC-1 tiene dos criterios. ¿Le falta uno, según la regla de `CE1`?
  *Pista:* el segundo bloque de la parte 2, sobre el número de criterios.
- ¿Cuándo no aplica? A lo que vale para todas las historias: eso va a la definición de terminado y no se repite como criterio en cada una. Tampoco a una historia de los Bloques, que se lista con su criterio principal y se completa al empezar el bloque.
  *Pista:* la fila E7 de la tabla de la parte 3 y el «qué no es» del primer bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El alta funciona correctamente» | «Dado que la ruta `RN9999` existe y el código `RN99990040` no está usado, cuando doy de alta ese tramo, pavimentado, de 20 a 31,5 km, entonces queda registrado y puedo consultarlo» (HC-2.1) |
| «Se validan los datos» | Un criterio por regla, con el dato que la rompe: `RX12` para el formato, `RN12340010` para la ruta inexistente |
| «Entonces devuelve 400 con el mensaje "Código inválido"» | «Entonces el sistema lo rechaza y dice cuál es el formato esperado»: el código y las palabras salen de la corrida |

**Antipatrones.**
- **El criterio sin dato.** «Cuando ingreso un código inválido»: ¿cuál? Sin el dato, cada uno prueba otra cosa.
- **El terminado como criterio.** Repetir en cada historia «tiene pruebas», «está documentada». HC-8 y HC-9 no caen en él: salen de un objetivo del Plan (parte 2).
- **El criterio ajustado al código.** Cambiar el texto del criterio para que pase lo que ya está hecho.
- **Sólo el camino feliz.** Una historia de alta sin un solo rechazo.

**Puntos clave.**
- El criterio es una condición verificable de una historia: dado, cuando, entonces, con un resultado observable.
- Uno por regla, con el dato concreto; el número sale de las reglas, no de una cuota.
- El terminado es común a todas las historias; el criterio, de una. El caso de prueba demuestra el criterio, en la guía 2.

#### 7. Anexo

El campo «Criterios «dado, cuando, entonces»» de `Plantilla-Historia-De-Usuario.md`, comentado:

| Parte del criterio | Pregunta que la completa |
| --- | --- |
| Número (HC-n.k) | ¿En qué lugar de la historia está? Es el `CA-k` de la plantilla |
| Dado | ¿Qué situación de partida, con qué dato del conjunto de ejemplo? |
| Cuando | ¿Qué hace la persona, en una acción? |
| Entonces | ¿Qué se ve, y cómo lo comprueba un compañero sin preguntar? |
| La ficha | ¿Cuántos criterios tiene la historia, en el orden del texto? |

Los casos que demuestran cada criterio se completan en el capítulo 8, y el estado de la historia frente a los seis puntos del terminado, también.

**Lista de verificación.**
- [ ] Cada criterio tiene dato, acción y resultado observable.
- [ ] Hay un criterio por regla que el dato tiene que respetar.
- [ ] Ningún criterio repite un punto del terminado, salvo en una historia que sale de un objetivo del Plan con su propia demostración, y la ficha lo dice (HC-8 y HC-9; parte 2).
- [ ] Ningún criterio fija un mensaje o un código de error que no salió de una corrida.
- [ ] La ficha cuenta los mismos criterios que el texto.

**Fuentes.**
- `AA`: Agile Alliance, *Agile Glossary*, «Given-When-Then»: <https://agilealliance.org/glossary/given-when-then/>, consultada el 2026-12-09.
- La Scrum Guide, sección «Commitment: Definition of Done» (ver [T-N7.3.1](#t-n7-3-1)).
- `CE1`, §3, «Problema 3» (ver [T-N7.3.3](#t-n7-3-3)).
- Spec Kit, `templates/spec-template.md`, «Acceptance Scenarios», en el repositorio público [github/spec-kit](https://github.com/github/spec-kit), versión `v1.4.9`, consultado el 2026-12-09.
- En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/` (`SALIDA.md`, «Falla provocada A»); `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/`; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.1 y §3.2.

<a id="u-n7-4"></a>
## U-N7.4 De la historia a la tarea técnica

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (tarea 6 del Plan de Trabajo de la PPS)

**Qué es.** Una historia dice qué quiere hacer un usuario y cómo se sabe que lo logró, pero no dice qué hay que construir. Este capítulo enseña el paso que falta antes de escribir código: partir una historia del caso en tareas técnicas, una por capa, que una sola persona hace en el orden que pide la definición de terminado, y que juntas forman una porción vertical, una funcionalidad que atraviesa todas las capas y termina en algo que se puede mostrar. Es lo que pide la tarea 6 del Plan de Trabajo de la PPS: «Implementar cada caso de uso en todas las capas», con la operación «expuesta y probada antes de construir la pantalla». Qué va dentro de cada capa no se enseña aquí: es de la guía 1, [U-N1.2](Guia-1-Preliminar.md#u-n1-2).

**Para quién.** El practicante (perfiles A, B y C del Plan, Marco de referencia, §4) que tiene una historia aprobada y tiene que decir qué trabajo pide antes de abrir el editor. Sirve en dos escenarios del marco (§2): E7, del problema a las tareas del equipo, y E1, el alta de un tramo con su superficie, que es la historia del ejemplo. Es también la entrada de una consulta frecuente, «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?»: la primera mitad de la respuesta, qué tareas pide la historia, está aquí; la segunda, qué clases, en la guía 1, T-N1.9.3 (en la guía 1) y T-N1.9.4 (en la guía 1).

**Qué deja.** Partir una historia del caso en su lista de tareas por capa: cada tarea cuelga de la historia, dice qué criterio sirve y cuándo está hecha; la pantalla va después de la API probada, y el trabajo técnico sin historia va aparte. Se comprueba con los puntos 2 y 3 de la definición de terminado del Plan: cada tarea dice qué prueba la cierra, y el orden de la lista es el que esos dos puntos piden. La lista se revisa ante un compañero con la lista de verificación V1 a V8 de EJ-N7.9.

**Qué hay que saber antes.**
- [U-N7.3](#u-n7-3) (esta guía, «Épicas, descubrimiento e historias»): qué es una historia y un criterio «dado, cuando, entonces». Aquí la historia ya está escrita: es HC-2, del caso de estudio.
- Las capas, de la guía 1, [U-N1.2](Guia-1-Preliminar.md#u-n1-2) (T-N1.2.1, en la guía 1). Se puede leer en paralelo: este capítulo sólo usa sus nombres y no pide C#.
- La definición de terminado la enseña la guía 2, T-N5.6.3 (en la guía 2). Quien sigue la ruta de la PPS lee este capítulo antes que la guía 2: le alcanzan los puntos 2 y 3, que aquí van citados textuales, y la línea del capítulo 0, «Cómo leer esta guía».
- Del marco de referencia: los contextos C1 a C5 (§3); las etapas del caso I0 a I7, de las que este capítulo nombra I2 e I4 (§5 [en el marco de referencia]); y «tarea n del Plan», «período», «porción» y los Bloques 1 y 2, como los define el glosario del caso (§9 [en el marco de referencia]).

**Ejemplo base: EJ-N7.9 (AC).** Lo usan las tres secciones, cada una con una parte de su documento.
- *Qué demuestra:* la historia HC-2 bajada a tareas por capa, con el análisis funcional y técnico en paralelo, cinco tareas por capa (dominio, aplicación, infraestructura, API y panel), tres tareas de cierre, el trabajo técnico sin historia aparte y el contraejemplo de repartir las capas entre personas.
- *Precondiciones:* el caso de estudio, `01-Marco-De-Referencia/Caso-De-Estudio.md` (HC-2 en §3.2, el diccionario del tramo en §4.3), y [U-N7.3](#u-n7-3). Los datos son los del conjunto de ejemplo del caso, ILUSTRATIVO.
- *Resultado esperado:* una lista de tareas revisada con V1 a V8: cada criterio de HC-2 servido por una tarea por lo menos, la pantalla después de la API probada y el trabajo técnico sin historia aparte.
- *Dónde:* `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/`, con `README.md`, `TAREAS-HC-2.md` (el documento) y `SALIDA.md`. Es un documento, no código: `SALIDA.md` no registra una ejecución, sino la verificación del documento contra su lista, con órdenes de texto (`grep`, `cut`, `awk`), con fecha y con quién la hizo.

**Temas.** T-N7.4.1 Análisis funcional y técnico (en la guía completa) · T-N7.4.2 Tarea técnica (en la guía completa) · T-N7.4.3 Porción vertical (en la guía completa)

<a id="u-n7-5"></a>
## U-N7.5 Backlog, priorización e incrementos

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (tarea 4 del Plan de Trabajo) · opcional (la definición de listo, dentro de T-N7.5.2 [en la guía completa])

**Qué es.** De los capítulos 3 y 4 salieron las historias con sus criterios ([U-N7.3](#u-n7-3)) y las tareas por capa que pide cada una ([U-N7.4](#u-n7-4)). Falta decidir en qué orden se hacen, qué le falta a cada una para poder empezarla y qué versión del sistema se puede mostrar cuando un grupo de ellas está hecho. El Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías) lo pide en su tarea 4: «una lista priorizada de historias separada en compromiso, Bloques 1 a 3 del alcance de ampliación y etapas del horizonte, y su reparto en tres incrementos». Scrum le da nombre a cada pieza: la lista es el Product Backlog; el trabajo continuo de detallarla, el refinamiento; y la versión que se muestra, el incremento. La priorización no tiene tema propio: es ordenar la lista, y se trata en T-N7.5.1 (en la guía completa).

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B y C, los del Marco de referencia, §4), en el escenario E7 del marco, «Del problema a las tareas del equipo» (§2). La tarea 4 es de los tres, y la aprueban los tutores: el de la entidad, con el de la facultad. También le sirve a quien lee la guía 1 y quiere saber de dónde sale el orden en que el caso cierra sus historias.

**Qué deja.** El Product Backlog del caso ordenado en cinco lugares (compromiso, Bloque 1, Bloque 2, Bloque 3 y horizonte), con lo que le falta a cada ítem, de qué depende y en cuál de los tres incrementos entra; y, para una historia, la lista de los seis puntos del terminado que dice si ya entra al incremento. Se comprueba con la lista de la tarea 4 del Plan y con los seis puntos de la definición de terminado aplicados a un ítem.

**Qué hay que saber antes.**
- [U-N7.3](#u-n7-3) (esta guía, «Épicas, descubrimiento e historias»): qué es una historia con criterios «dado, cuando, entonces». Las nueve del caso, de HC-1 a HC-9, están dadas en el [Caso de estudio, §3](Caso-De-Estudio.md#cde-historias).
- [U-N7.4](#u-n7-4) (esta guía, «De la historia a la tarea técnica»): las tareas por capa, que explican por qué un ítem depende de otro.
- T-N5.6.3 (en la guía 2) (guía 2, «Definición de terminado»): los seis puntos del terminado. Quien sigue la ruta de la PPS puede llegar aquí antes: T-N7.5.3 (en la guía completa) los da en una tabla y remite.
- Del Marco de referencia, §9: compromiso, Bloques 1, 2 y 3, Encuentro y período.

**Temas.** T-N7.5.1 Product Backlog (en la guía completa) · T-N7.5.2 Refinamiento (en la guía completa) · T-N7.5.3 Incremento y terminado (en la guía completa)

La lista del caso, de arriba abajo, con sus tres incrementos (EJ-N7.8). Arriba, el detalle; abajo, la idea:

```mermaid
flowchart TB
  C["Compromiso · HC-1 a HC-9<br/>con criterios completos"] --> B1["Bloque 1 · 8 ítems<br/>sólo listados"]
  B1 --> B2["Bloque 2 · 8 ítems<br/>sólo listados"]
  B2 --> B3["Bloque 3 · 7 objetivos<br/>si quedan horas"]
  B3 --> H["Horizonte · Etapas 1 a 5<br/>propuestas para otros planes"]
  C -.-> I1["1.º incremento<br/>Encuentro 3, 51 h"]
  B1 -.-> I2["2.º incremento<br/>Encuentro de ampliación 1, 92 h"]
  B2 -.-> I3["3.º incremento<br/>Encuentro de ampliación 2, 128 h"]
```

<a id="u-n7-7"></a>
## U-N7.7 Hitos, dependencias y riesgos por horas

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial

**Qué es.** El compromiso de la práctica no tiene calendario. El Plan de Trabajo de la PPS (la práctica profesional supervisada) fija sus puntos de control en horas trabajadas por cada practicante, y los tres pueden ir a ritmos distintos. Esta unidad enseña tres cosas: ubicar la propia porción en esas horas, separar los puntos de control (los hitos) del trabajo, y escribir qué tiene que pasar antes para avanzar y qué lo puede impedir. El hito no es un concepto de Scrum: viene de la dirección de proyectos (T-N7.1.1, en la guía completa), y la parte 2 de T-N7.7.1 (en la guía completa) muestra que la Scrum Guide no lo nombra.

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B o C; Marco de referencia, §4) que arma el plan de su porción en la tarea 4 del Plan, «Plan de desarrollo incremental». El entregable de esa tarea incluye el «plan de tres incrementos con el orden de integración» y la «tabla de riesgos» (Plan de Trabajo, §4, tarea 4). También le sirve a quien después lo sigue, sesión por sesión. La unidad trabaja en el escenario E7, del problema a las tareas del equipo, sobre la porción del bacheo (E2), que depende de la del tramo (E1). E1 a E7 son los escenarios del marco, y C1 a C5, sus contextos (Marco de referencia, §2 y §3).

**Qué deja.** El plan por horas de una porción, dibujado como un `gantt` (un diagrama de barras sobre un eje de tiempo) en mermaid (un lenguaje que escribe diagramas como texto; los dos se explican en la parte 2 de T-N7.7.2 [en la guía completa]): los cuatro Encuentros y los contrastes como hitos sin duración, las dependencias escritas con `after` y una tabla de riesgos con el hito donde se mira cada uno. Y el mismo plan redibujado al cierre de una sesión, con su registro de avance. Se comprueba con el punto 6 de la definición de terminado del Plan, «Su documentación y el registro de avance están actualizados» (Plan de Trabajo, Anexo B), y con la pregunta de identificación de T-N7.7.1 (en la guía completa): ¿qué de este plan es un hito y qué es una tarea?

**Qué hay que saber antes.**
- [U-N7.5](#u-n7-5) (esta guía, «Backlog, priorización e incrementos»): el compromiso, el incremento y la definición de terminado (T-N7.5.3, en la guía completa).
- «Encuentro», «período», «porción» y «tarea n del Plan», como los define el glosario del caso (Marco de referencia, §9).
- Abrir un archivo Markdown en un visor que dibuje diagramas mermaid, como la vista de archivos de GitHub: se da por sabido. Lo que hace falta de mermaid se explica aquí.

**Ejemplo base: EJ-N7.10 (AC).** Lo usan las tres secciones, y cada una lo nombra por su id.
- *Qué demuestra:* el plan de la porción B, el alta del bacheo (la historia HC-5 del [Caso de estudio, §3](Caso-De-Estudio.md#cde-historias)), dentro del compromiso de 60 horas. Trae un `gantt` en horas acumuladas, los hitos, las dependencias y los riesgos en tablas, y un seguimiento a las 41 horas con el plan redibujado y el registro de avance. Un contraejemplo repite el plan con tres errores.
- *Precondiciones:* [U-N7.5](#u-n7-5); las porciones y los escenarios E1, E2 y E7 del marco.
- *Resultado esperado:* el documento tiene siete secciones y dos `gantt`. Las órdenes de su `SALIDA.md` encuentran los tres errores del contraejemplo y ninguno en el plan. Es un documento: no se compila ni se corre. Su `SALIDA.md` registra la verificación del documento, con `grep` y un programa de Python que recalcula la hora de inicio y de fin de cada barra, con fecha 2026-12-09. **El dibujo de los dos `gantt` no se capturó en un visor: SIN VERIFICAR.**
- *Datos:* salen del Plan de Trabajo en su corte T-22, cuyas horas valen sólo en ese corte (Marco de referencia, §9) (§2.5, §7 y su Figura 2, y Anexos B, D.1, D.2, D.4 y F). El reparto de las horas 37 a 49 de la porción B se deduce del orden de integración del Anexo D.2. Son ILUSTRATIVO el seguimiento a las 41 horas y las fechas del contraejemplo.
- *Dónde:* `Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/`, con `README.md`, `Plan-Por-Horas-Porcion-B.md`, `Contraejemplo.md` y `SALIDA.md`.

**Temas.** T-N7.7.1 Hito (en la guía completa) · T-N7.7.2 Plan por horas (en la guía completa) · T-N7.7.3 Dependencias y riesgos (en la guía completa)

<a id="u-n7-6"></a>
## U-N7.6 El Sprint

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (Sprint Goal, Daily Scrum y Sprint Review) · opcional (Sprint Planning, Sprint Backlog y Retrospective)

**Qué es.** El Product Backlog ya está ordenado ([U-N7.5](#u-n7-5)) y los Encuentros ya están ubicados en horas ([U-N7.7](#u-n7-7)). Falta decidir qué se entrega en el tramo de trabajo que termina en el próximo Encuentro, cómo se sigue ese trabajo día a día y cómo se revisa lo que salió. Scrum resuelve eso con un contenedor, el Sprint, y seis piezas dentro de él: cuatro eventos, que planifican, siguen, revisan y mejoran la forma de trabajar, un objetivo y un plan. Este capítulo las presenta en el orden de *The Scrum Guide*, la fuente que define Scrum, y dice, para cada una, si el Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías) tiene algo que cumpla su función. El Sprint mismo, el contenedor, no tiene tema propio en el temario: se define en el primer bloque de T-N7.6.1 (en la guía completa), y en esta guía se llama «período (Sprint)», porque el Plan cuenta en horas y no en semanas.

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B y C, los del Marco de referencia, §4), en el escenario E7 del marco, «Del problema a las tareas del equipo» (§2): el que tiene que decir qué entrega su equipo en el período, dejar su avance al día y llegar al Encuentro con algo que se pueda mostrar.

**Qué deja.** Un Sprint Goal del período que termina en el Encuentro 3, escrito como resultado y no como lista; ese objetivo con sus historias y su plan, que juntos forman el Sprint Backlog; un registro de avance de sesión que dice qué se hizo, qué falta y qué se necesita; y la agenda de una revisión que mira el resultado del período. Se comprueba de dos maneras: con la prueba de identificación (dado un artefacto o una reunión del caso, decir si es el objetivo, los ítems o el plan, y si es seguimiento o revisión), y con el punto 6 de la definición de terminado del Plan, «Su documentación y el registro de avance están actualizados» (Plan de Trabajo, Anexo B).

**Qué hay que saber antes.**
- [U-N7.5](#u-n7-5) (esta guía, «Backlog, priorización e incrementos»): el Product Backlog ordenado, el refinamiento y el incremento con su terminado.
- T-N7.7.2 (en la guía completa) (esta guía, «Plan por horas»): los cuatro Encuentros a las 16, 32, 51 y 60 h, y qué es un período.
- Los roles de Scrum en el caso, en el Marco de referencia, §4: los Developers son los practicantes; el Product Owner tiene un análogo parcial en los tutores que aprueban la lista; el Scrum Master no tiene análogo. Este capítulo los usa sin tema propio.

**Temas.** T-N7.6.1 Sprint Planning (opcional) (en la guía completa) · T-N7.6.2 Sprint Goal (en la guía completa) · T-N7.6.3 Sprint Backlog (opcional) (en la guía completa) · T-N7.6.4 Daily Scrum (en la guía completa) · T-N7.6.5 Sprint Review (en la guía completa) · T-N7.6.6 Retrospective (opcional) (en la guía completa)

El período y lo que pasa dentro de él, con lo que en el Plan cumple cada función. Lo dibujado a trazos es opcional para la PPS: no tiene análogo en el Plan.

```mermaid
flowchart LR
  PB["Product Backlog ordenado<br/>(U-N7.5)"] -.-> SP["Sprint Planning<br/>(opcional)"]
  SP -.-> SB["Sprint Backlog: Goal + ítems + plan<br/>(opcional como artefacto)"]
  SG["Sprint Goal<br/>esencial"] --> SB
  SB --> DS["Daily Scrum, esencial<br/>Plan: apertura y cierre de sesión<br/>y seguimiento cada 8 h"]
  DS --> SR["Sprint Review, esencial<br/>Plan: Encuentro 3,<br/>compromiso validado"]
  SR -.-> RE["Retrospective<br/>(opcional)"]
  RE -.-> PB
  classDef opcional stroke-dasharray: 5 5;
  class SP,SB,RE opcional;
```

<a id="g3-pruebas"></a>
## Las pruebas en la línea tradicional

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (T-N5.6.2, complementario)

**Qué es.** Los capítulos anteriores bajaron el problema del organismo hasta las historias con sus criterios ([U-N7.3](#u-n7-3)), las tareas por capa ([U-N7.4](#u-n7-4)) y el backlog con su terminado ([U-N7.5](#u-n7-5)). Falta demostrar que la porción cumple. Este capítulo no enseña a probar: eso lo enseña la guía 2, que es la dueña de cada tema que aquí se usa. Lo que hace es **aplicar** esos temas a la línea B, el desarrollo tradicional, sobre la misma historia que siguió toda la guía: HC-2, el alta de un tramo con su superficie, del [caso de estudio](Caso-De-Estudio.md#cde-historias). Cada sección resume lo que toma, lo aplica a HC-2 y remite al tema dueño.

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías), en tres escenarios del marco: E7, del problema a las tareas del equipo, que pregunta «con qué criterio de terminado» se construye; E1, el alta de un tramo; y E2, el alta de un bacheo.

**Qué deja.** Los dos campos de la plantilla de historia que quedaron para este capítulo, «Casos que demuestran cada criterio» y «Estado frente al terminado», completos para HC-2; la prueba que lleva cada tarea por capa; y de dónde sale cada campo del plan de pruebas de la porción. Se comprueba completando los mismos dos campos para HC-5, el alta del bacheo, con el informe de aceptación de la guía 2, y con el punto 1 de la definición de terminado: la demostración ante un compañero.

**Qué hay que saber antes.**
- De esta guía: [T-N7.3.4](#t-n7-3-4) (el criterio «dado, cuando, entonces»), [U-N7.4](#u-n7-4) (las tareas por capa) y T-N7.5.3 (en la guía completa) (el incremento y el terminado).
- De la guía 2: [T-N5.1.4](Guia-2-Preliminar.md#t-n5-1-4) («La prueba depende de la capa»), [U-N5.6](Guia-2-Preliminar.md#u-n5-6) («Del criterio al caso; terminado») y [U-N5.7](Guia-2-Preliminar.md#u-n5-7) («Plan, usabilidad y defectos»). No hace falta haber corrido sus ejemplos: este capítulo lee sus salidas.

**Secciones.** 8.1 De la historia al caso (en la guía completa) · 8.2 Qué prueba lleva cada tarea (en la guía completa) · 8.3 El plan de pruebas de la línea (en la guía completa) · 8.4 Ver fallar la prueba antes de aceptarla, y cerrar con el terminado (en la guía completa)

En C1, el método, hay diferencia: en la línea C, el desarrollo guiado por especificaciones (SDD), los casos no salen de la historia sino de la especificación, y toda prueba generada con IA se ve en rojo antes de aceptarla (T-N5.8.2, en la guía 2). Contraste con C: U-N8.1 (en la guía 5); las pruebas de la línea C, en U-N8.4 (en la guía 5): se leen como contraste, no como continuación de esta guía.
