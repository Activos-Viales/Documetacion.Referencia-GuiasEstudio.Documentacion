<a id="u-n7-6"></a>
## U-N7.6 El Sprint

Marca PPS: esencial (Sprint Goal, Daily Scrum y Sprint Review) · opcional (Sprint Planning, Sprint Backlog y Retrospective)<!-- etapa 6: ART:L989; ART:L496 -->

**Qué es.** El Product Backlog ya está ordenado ([U-N7.5](#u-n7-5)) y los Encuentros ya están ubicados en horas ([U-N7.7](#u-n7-7)). Falta decidir qué se entrega en el tramo de trabajo que termina en el próximo Encuentro, cómo se sigue ese trabajo día a día y cómo se revisa lo que salió. Scrum resuelve eso con un contenedor, el Sprint, y seis piezas dentro de él: cuatro eventos, que planifican, siguen, revisan y mejoran la forma de trabajar, un objetivo y un plan. Este capítulo las presenta en el orden de *The Scrum Guide*, la fuente que define Scrum, y dice, para cada una, si el Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías) tiene algo que cumpla su función. El Sprint mismo, el contenedor, no tiene tema propio en el temario: se define en el primer bloque de [T-N7.6.1](#t-n7-6-1), y en esta guía se llama «período (Sprint)», porque el Plan cuenta en horas y no en semanas.

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B y C, los del [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->), en el escenario E7 del marco, «Del problema a las tareas del equipo» ([§2](#mr-escenarios)<!-- etapa 6 -->): el que tiene que decir qué entrega su equipo en el período, dejar su avance al día y llegar al Encuentro con algo que se pueda mostrar.

**Qué deja.** Un Sprint Goal del período que termina en el Encuentro 3, escrito como resultado y no como lista; ese objetivo con sus historias y su plan, que juntos forman el Sprint Backlog; un registro de avance de sesión que dice qué se hizo, qué falta y qué se necesita; y la agenda de una revisión que mira el resultado del período. Se comprueba de dos maneras: con la prueba de identificación (dado un artefacto o una reunión del caso, decir si es el objetivo, los ítems o el plan, y si es seguimiento o revisión), y con el punto 6 de la definición de terminado del Plan, «Su documentación y el registro de avance están actualizados» (Plan de Trabajo, Anexo B)<!-- etapa 6: FPT:L1564; ART:L989, «identificación; DoD 6» -->.

**Qué hay que saber antes.**
- [U-N7.5](#u-n7-5) (esta guía, «Backlog, priorización e incrementos»): el Product Backlog ordenado, el refinamiento y el incremento con su terminado.
- [T-N7.7.2](#t-n7-7-2) (esta guía, «Plan por horas»): los cuatro Encuentros a las 16, 32, 51 y 60 h, y qué es un período.
- Los roles de Scrum en el caso, en el [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->: los Developers son los practicantes; el Product Owner tiene un análogo parcial en los tutores que aprueban la lista; el Scrum Master no tiene análogo. Este capítulo los usa sin tema propio.

**Temas.** [T-N7.6.1 Sprint Planning (opcional)](#t-n7-6-1) · [T-N7.6.2 Sprint Goal](#t-n7-6-2) · [T-N7.6.3 Sprint Backlog (opcional)](#t-n7-6-3) · [T-N7.6.4 Daily Scrum](#t-n7-6-4) · [T-N7.6.5 Sprint Review](#t-n7-6-5) · [T-N7.6.6 Retrospective (opcional)](#t-n7-6-6)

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

<a id="t-n7-6-1"></a>
### T-N7.6.1 Sprint Planning (opcional)

Marca PPS: opcional · Escenarios: E7 · Ejemplos: EJ-N7.1 (E), EJ-N7.11 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué es un Sprint, qué tres preguntas responde la reunión que lo abre y en qué orden, y por qué elegir trabajo sin decir para qué no alcanza.

**Qué se necesita.** El Product Backlog ordenado de [T-N7.5.1](#t-n7-5-1) y los Encuentros de [T-N7.7.2](#t-n7-7-2).

*The Scrum Guide*, de Ken Schwaber y Jeff Sutherland, en su versión de noviembre de 2020 (en adelante, la Scrum Guide), define el Sprint como un período de largo fijo que contiene todo el trabajo, y el Sprint Planning como el evento que lo abre. El Sprint Planning responde tres preguntas: por qué este período vale la pena, qué se puede terminar y cómo se va a hacer. La primera es la que más se olvida, y el mapa del recorrido que usa esta guía (EJ-N7.1) la pone, pero en la pregunta de su paso la deja afuera. El Plan de Trabajo de la PPS no nombra este evento: por eso es opcional para la PPS. Igual conviene conocerlo, porque es donde nacen el Sprint Goal ([T-N7.6.2](#t-n7-6-2)) y el Sprint Backlog ([T-N7.6.3](#t-n7-6-3)), y porque un equipo que sigue el Plan puede hacerlo al empezar cada período.

#### 2. Definición

Dos términos de apoyo. Un **evento**, en Scrum, es una reunión con propósito y duración máxima fijados por la Scrum Guide; la duración máxima se llama *timebox*. Un **período**, en esta guía, es el tramo de trabajo que termina en el próximo Encuentro del Plan ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->).

**¿Qué tramo de trabajo, de largo fijo y de un mes o menos, contiene todo lo que el equipo hace para acercarse al objetivo del producto, reuniones incluidas?**

**Respuesta: el Sprint, que en esta guía se llama «período (Sprint)».**

Resuelve el ritmo: cada tantas semanas el equipo para, mira lo que salió y ajusta. La Scrum Guide lo dice así: «Sprints are the heartbeat of Scrum, where ideas are turned into value. They are fixed length events of one month or less to create consistency.» Y agrega que todo pasa adentro: «All the work necessary to achieve the Product Goal, including Sprint Planning, Daily Scrums, Sprint Review, and Sprint Retrospective, happen within Sprints.» **Qué no es:** una fecha en el calendario. El Plan de Trabajo no fija semanas ni fechas: «hitos y encuentros se fijan en horas, no en fechas»<!-- etapa 6: PG:L46 -->, y los Encuentros son «Sin días fijos»<!-- etapa 6: PA:L283 -->. Por eso, en este proyecto, el período va de un Encuentro al siguiente, y sus largos no son iguales: 16, 16, 19 y 9 h para los cuatro Encuentros del compromiso, a las 16, 32, 51 y 60 h ([T-N7.7.2](#t-n7-7-2))<!-- etapa 6: PC:L382-L389 -->. Leer ese tramo como un Sprint es criterio de esta guía, y es una analogía parcial: la Scrum Guide pide largo fijo, y el Plan no lo tiene.

**¿Por qué es valioso este Sprint, qué se hará y cómo?**

**Respuesta: el Sprint Planning, el evento que abre el período respondiendo esas tres preguntas, en ese orden.**

Resuelve arrancar el período con un acuerdo y no con una lista de pendientes. La Scrum Guide lo llama así: «Sprint Planning initiates the Sprint by laying out the work to be performed for the Sprint.» Sus tres temas son, literales, «Topic One: Why is this Sprint valuable?», «Topic Two: What can be Done this Sprint?» y «Topic Three: How will the chosen work get done?». Del primero sale el Sprint Goal, que tiene que quedar fijado antes de terminar la reunión; del segundo, los ítems elegidos del Product Backlog; del tercero, el plan para convertirlos en un incremento que cumpla el terminado. Las tres cosas juntas son el Sprint Backlog. El *timebox* es de ocho horas como máximo para un Sprint de un mes, y menos para uno más corto. **Qué no es:** sólo seleccionar trabajo. La pregunta del paso 8 del mapa, «¿Qué trabajo vamos a realizar en este Sprint y cómo vamos a hacerlo?», seguida de «Aquí ocurre la selección.», cubre el qué y el cómo y omite el porqué, que la Scrum Guide pone primero (EJ-N7.1, parte 4). Tampoco es refinar el backlog: el refinamiento es continuo ([T-N7.5.2](#t-n7-5-2)), y en la reunión se puede refinar algo, pero no es su propósito.

El artefacto que deja esta sección, la agenda con las tres preguntas respondidas, es lo que usa la pregunta siguiente: ¿qué valor concreto queremos entregar al final del período? ([T-N7.6.2](#t-n7-6-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Abre cada período del compromiso con su porqué, sus historias y su plan | C3: en el compromiso, cuatro períodos de 16, 16, 19 y 9 h; en los Bloques 1 y 2, los tramos hasta los Encuentros de ampliación 1 y 2 |
| E1, E2 | Las historias del tramo y del bacheo (HC-1 a HC-6) son los ítems que se eligen para el período que termina en el Encuentro 3 | Ninguno: el evento es el mismo para las dos |
| E3 | Fuera del compromiso: la edición desde QGIS entra en un período del Bloque 1 | C3: Bloque 1 |
| E4 | El período que termina en el Encuentro 4 elige HC-9, levantar el sistema desde cero en otra computadora | — |
| E5, E6 · No aplica | Son la extensión opcional `X`, que no tiene períodos en el Plan | — |

E1 a E7 son los escenarios del [Marco de referencia, §2](#mr-escenarios)<!-- etapa 6 -->, y C1 a C5 sus contextos ([§3](#mr-contextos)<!-- etapa 6 -->); HC-1 a HC-9 son las historias del caso ([Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->).

En C1 hay diferencia. La línea B (este método) planifica por períodos; la línea C, el desarrollo guiado por especificaciones (SDD), parte de una funcionalidad y no trae eventos de equipo. Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->. Con SDD, cómo se reparte el trabajo está en la guía 8 ([T-N14.1.2](#t-n14-1-2)<!-- etapa 6 -->); su relación con Scrum es allí una hipótesis ([T-N14.1.3](#t-n14-1-3)<!-- etapa 6 -->).

#### 4. Ejemplos concretos

**EJ-N7.1 (E).** El mapa del recorrido del problema a la tarea, en una imagen. Demuestra la secuencia de preguntas que sigue esta guía y, en sus pasos 8 («Sprint Planning»), 9 («Sprint Goal») y 10 («Sprint Backlog»), decisiones que la Scrum Guide no comparte y que esta guía corrige: la pregunta del paso 8 omite el porqué, el Sprint Goal va separado del Sprint Backlog y la pregunta del paso 10 deja el objetivo afuera. Precondiciones: ninguna; se lee con un visor de imágenes. Resultado esperado: ubicar el paso 8, en el tercio medio del mapa, con su pregunta y su frase «Aquí ocurre la selección.»; y, en el tercio inferior, el recuadro que lista las tres preguntas del Sprint Planning («¿Por qué es valioso este Sprint?», «¿Qué se hará?», «¿Cómo se hará?»), los pasos 9 y 10, y el recorrido «Desarrollo del Sprint → Incremento del Producto → Sprint Review → Sprint Retrospective → Backlog Refinement». Los ejemplos del mapa usan un dominio ajeno al caso, que esta guía no copia. Dónde: `02-Mapa-Conceptual/mapa-simple.png`, en este repositorio (la copia en PNG del original, de 2732 × 3068 píxeles).

Lo que el mapa hace bien: el recuadro pone las tres preguntas en el orden de la Scrum Guide, con el porqué primero, y dice que el objetivo y el plan «se definen durante la misma reunión»; el bloque «Dependencia mutua entre Sprint Goals y Sprint Backlog» dice que los dos se ajustan juntos; y el ejemplo del paso 10 ya pone un Sprint Goal a la cabeza del Sprint Backlog. Lo que esta guía corrige, porque contradice a la Scrum Guide: la pregunta del paso 8, «¿Qué trabajo vamos a realizar en este Sprint y cómo vamos a hacerlo?», pide el qué y el cómo sin el porqué, aunque el recuadro del mismo mapa lo pone primero; el objetivo aparece como un paso separado del Sprint Backlog (que en la Scrum Guide lo contiene, [T-N7.6.3](#t-n7-6-3)), y el defecto más claro está en el recuadro mismo, que llama Sprint Backlog sólo al cómo: «¿Cómo se hará? → Plan de trabajo (Sprint Backlog)»; y el refinamiento aparece como un paso posterior a la Retrospective, cuando es continuo ([T-N7.5.2](#t-n7-5-2)). El mapa tampoco dibuja el Daily Scrum ([T-N7.6.4](#t-n7-6-4)).

**EJ-N7.11 (E).** La Scrum Guide de noviembre de 2020, en PDF. Demuestra el texto fuente de cada evento de este capítulo. Precondiciones: un lector de PDF. Resultado esperado: encontrar el Sprint en la página 8, el Sprint Planning en la 9, el Daily Scrum y la Sprint Review en la 10, la Retrospective en la 11, y el Sprint Backlog y el Sprint Goal en la 12. Las citas de este capítulo están en el PDF y en la versión web con el mismo texto. Dónde: repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Metodologia-Agiles/Scrum-Guide/2020-Scrum-Guide-US.pdf`, en `82b2fe1`. El mismo PDF se usa en [T-N7.1.2](#t-n7-1-2).

**El paso del caso: la agenda del Planning que abre el período del Encuentro 3** (ILUSTRATIVO: la agenda es redacción de esta guía; las historias y las horas salen de las fuentes citadas). El período va de las 33 a las 51 h, y el Plan pone en él el incremento: «39 h: A integra el tramo en modelo y base, sin pantalla; 45 h: B integra el bacheo (tercer contraste); C aplica el autor en la entidad de ejemplo y el tramo y lo extiende al bacheo; 46–49 h: aceptación y usabilidad breve»<!-- etapa 6: PC:L386 -->. Una agenda de Planning para ese período, en el orden de la Scrum Guide:

```markdown
# Sprint Planning · período 33–51 h (cierra en el Encuentro 3)

1. ¿Por qué vale la pena este período?
   Porque en el Encuentro 3 los tutores validan el compromiso: si llegamos
   con el tramo, el bacheo, la consulta y el autor andando, el compromiso
   queda validado.
   → Sprint Goal (T-N7.6.2).
2. ¿Qué se puede terminar?
   Del Product Backlog, el compromiso: HC-1 a HC-8 (HC-9, levantar el sistema en otra
   computadora, va al período del Encuentro 4).
   → ítems elegidos.
3. ¿Cómo se va a hacer?
   Cada historia, en sus tareas por capa (U-N7.4), con los puntos del
   cronograma: 39 h tramo, 45 h bacheo, autor de C, 46–49 h aceptación.
   → plan.
Las tres respuestas juntas: el Sprint Backlog (T-N7.6.3).
```

Que HC-9 quede para el período siguiente sale del Plan, y conviene no confundir dos cosas. Que el sistema levante desde cero lo pide el terminado en cada historia, también en las de este período: «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239, punto 4 -->. Lo que pasa al Encuentro 4 es la demostración ante el organismo «desde otra computadora y con el sistema levantado con contenedores», que es la tarea 10 del Plan y la historia HC-9<!-- etapa 6: PTF:L806-L807 (Final-Plan-Trabajo.md @ c775119); PC:L387 -->.

#### 5. Preguntas guía

- Tu equipo abre el período con «¿qué historias entran?» y pasa directo a repartirlas. ¿Qué pregunta se salteó, y qué artefacto queda sin hacer?
  *Pista:* el orden de los tres temas en el segundo bloque de la parte 2, y de cuál de ellos sale el Sprint Goal.
- El período del Encuentro 3 dura 19 h y el del Encuentro 4, 9 h. ¿Es un Sprint en el sentido de la Scrum Guide? ¿Qué le falta?
  *Pista:* la cita «fixed length» del primer bloque de la parte 2 y su «qué no es».
- Te muestran el paso 8 del mapa (EJ-N7.1). ¿Qué le agregarías a su pregunta, y por qué?
  *Pista:* el «qué no es» del segundo bloque de la parte 2 y el segundo párrafo de EJ-N7.1 en la parte 4.
- ¿Cuándo no aplica? Cuando no hay períodos: si el equipo no tiene un punto fijo donde mostrar lo hecho, no hay qué abrir. En el Plan sí los hay, los Encuentros; lo que no hay es largo fijo, y por eso el evento es opcional y la analogía, parcial.
  *Pista:* el primer bloque de la parte 2 y la fila E5, E6 de la parte 3.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Planning: entran HC-1 a HC-8, A hace el tramo, B el bacheo, C el autor» | La misma lista, después de una frase que dice por qué vale la pena el período: lo que los tutores validan en el Encuentro 3 |
| «El período termina el viernes 12» | «El período termina en el Encuentro 3, a las 51 h de cada practicante» |
| Se eligen más historias de las que caben «para ver si llegamos» | Se eligen las que el cronograma del período sostiene; lo demás queda ordenado en el Product Backlog |

**Antipatrones.** Abrir el período sin objetivo; confundir la reunión con el refinamiento y pasarla ordenando todo el backlog; fijar el período en fechas cuando el Plan lo fija en horas; elegir trabajo sin mirar el terminado, que es lo que dice qué cuenta como hecho ([T-N7.5.3](#t-n7-5-3)).

**Puntos clave.**
- El Sprint, en esta guía «período», va de un Encuentro al siguiente; en el Plan no tiene largo fijo.
- El Sprint Planning responde tres preguntas, y la primera es el porqué.
- De esa reunión salen el Sprint Goal y el Sprint Backlog.
- Para la PPS es opcional: el Plan no lo nombra.

#### 7. Anexo

El artefacto no tiene archivo propio en la guía: se comenta aquí la agenda de la parte 4.

| Campo | Pregunta que lo completa |
| --- | --- |
| Período | ¿Entre qué Encuentros va, y a cuántas horas cierra? |
| 1. Porqué | ¿Qué cambia para quien recibe el trabajo si el período sale bien? Se escribe en una frase y se vuelve el Sprint Goal |
| 2. Qué | ¿Qué ítems del Product Backlog, en su orden, se pueden terminar en el período? |
| 3. Cómo | ¿Qué tareas por capa pide cada ítem, y en qué hora del cronograma se integra? |
| Lo que queda afuera | ¿Qué ítem se dejó para el período siguiente, y por qué? |

**Lista de verificación.**
- [ ] El porqué está escrito antes que la lista de ítems.
- [ ] Cada ítem elegido es una historia del Product Backlog, con su id.
- [ ] El plan nombra tareas por capa y no sólo personas.
- [ ] El período se nombra por su Encuentro y sus horas, no por una fecha.

**Fuentes.**
- *The Scrum Guide*, Ken Schwaber y Jeff Sutherland, noviembre de 2020, licencia CC BY-SA 4.0: <https://scrumguides.org/scrum-guide.html>, consultada el 2026-12-09; y su PDF en el repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Metodologia-Agiles/Scrum-Guide/2020-Scrum-Guide-US.pdf`, en `82b2fe1` (EJ-N7.11).
- En este repositorio: `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1); `01-Marco-De-Referencia/Marco-De-Referencia.md`, §2, §3, §4 y §9; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2.

<a id="t-n7-6-2"></a>
### T-N7.6.2 Sprint Goal

Marca PPS: esencial · Escenarios: E7 · Ejemplos: EJ-N7.1 (E, ver [T-N7.6.1](#t-n7-6-1)), EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir el objetivo de un período como un resultado que alguien puede comprobar, y a distinguirlo de una lista de tareas.

**Qué se necesita.** El Product Goal de [T-N7.2.3](#t-n7-2-3), las historias del Product Backlog ([T-N7.5.1](#t-n7-5-1)) y los Encuentros de [T-N7.7.2](#t-n7-7-2).

El Sprint Goal es una frase, y es la pieza que más sostiene a las demás: el Daily Scrum mide el avance contra ella, el Sprint Backlog la contiene y la Sprint Review pregunta si se cumplió. El error común es escribir en su lugar lo que hay que hacer («Login, API, Base de datos»), que no dice qué va a poder hacer nadie al final. En el Plan de Trabajo, el Encuentro 3 valida un resultado, el compromiso, y no una lista de tareas: por eso esta pieza es esencial para la PPS. La sección reescribe el objetivo del primer incremento del Plan como el Sprint Goal del período que termina en ese Encuentro.

#### 2. Definición

**¿Qué valor concreto queremos entregar al finalizar este Sprint?**

**Respuesta: el Sprint Goal, el único objetivo del período, escrito como un resultado.**

Resuelve que el equipo tire para el mismo lado aunque el trabajo cambie. La Scrum Guide: «The Sprint Goal is the single objective for the Sprint. Although the Sprint Goal is a commitment by the Developers, it provides flexibility in terms of the exact work needed to achieve it.» Nace en el Sprint Planning y se suma al Sprint Backlog: «The Sprint Goal is created during the Sprint Planning event and then added to the Sprint Backlog.» Si el trabajo resulta distinto de lo previsto, se renegocia el alcance del Sprint Backlog «without affecting the Sprint Goal». **Qué no es:** una lista de tareas. El mapa del recorrido (EJ-N7.1) lo dice con tres frases que esta guía adopta: «Ese objetivo guía todo el Sprint. No es una lista de tareas. Es un resultado.», y da el par malo: «Login, API, Base de datos». Tampoco es el Product Goal ([T-N7.2.3](#t-n7-2-3)): el Product Goal es el objetivo de largo plazo del producto en esta etapa («Iniciar el módulo de red vial e inventario»<!-- etapa 6: PC:L152 -->); el Sprint Goal es un paso de ese camino, el de un solo período.

Un término de apoyo. Un **resultado**, en esta guía, es algo que una persona que no hizo el trabajo puede comprobar mirando el sistema o el documento: «el tutor da de alta un tramo y lo consulta». Una **tarea** es trabajo que hace el equipo para llegar ahí: «crear la tabla de tramos» ([T-N7.4.2](#t-n7-4-2)).

El artefacto que deja esta sección, el Sprint Goal del período, es lo que usa la pregunta siguiente: ¿qué plan reúne ese objetivo con los ítems y el cómo? ([T-N7.6.3](#t-n7-6-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | El objetivo de cada período del compromiso, en una frase comprobable | C3: en el compromiso, lo que valida el Encuentro 3; en los Bloques 1 y 2, lo que confirma cada Encuentro de ampliación |
| E1, E2 | El Goal del período del Encuentro 3 nombra el tramo y el bacheo como algo que el tutor hace, no como tablas o pantallas | C4: la superficie del tramo entra en el Goal sólo si el tutor tiene que verla |
| E3 | Fuera del compromiso: el Goal de un período del Bloque 1 («la geometría corregida desde QGIS queda con su autor») | C3: Bloque 1 |
| E4 | El Goal del período del Encuentro 4: el sistema levanta en una computadora que nunca lo tuvo | — |
| E5, E6 · No aplica | Son la extensión opcional `X`, sin períodos en el Plan | — |

En C1 hay diferencia: en la línea C no hay período ni objetivo de período; contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.1 (E, ver [T-N7.6.1](#t-n7-6-1)).** De este ejemplo se usa el paso 9, «Sprint Goal»: su pregunta, «¿Qué valor concreto queremos entregar al finalizar este Sprint?», que el temario toma tal cual, y su par malo, «Login, API, Base de datos». Su par bueno es de un dominio ajeno y no se copia: el de esta guía está abajo.

**EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1)).** El Sprint Goal está en la página 12 del PDF, bajo «Commitment: Sprint Goal».

**El paso del caso: el objetivo del primer incremento, reescrito como Sprint Goal** (ILUSTRATIVO: la redacción del Goal es de esta guía; lo que valida el Encuentro 3 sale del Plan). El Plan de Trabajo dice qué valida el Encuentro 3: «compromiso validado (consulta de zonas y rutas; tramo y bacheo sin geometría; consulta no modifica; fecha y autor desde la aplicación)»<!-- etapa 6: PC:L387 -->, y que el primer incremento es el compromiso, «sin datos espaciales»<!-- etapa 6: PC:L340 -->. Tres versiones del Goal del período 33–51 h:

```markdown
Malo:    Login, API, base de datos, pantalla del tramo, pantalla del bacheo.
Regular: Terminar HC-1 a HC-8.
Bueno:   En el Encuentro 3, un tutor consulta zonas y rutas, da de alta y
         modifica un tramo y un bacheo sin geometría, comprueba que la cuenta
         de consulta no puede cambiar nada y ve la fecha y el autor de cada
         escritura.
```

El malo es una lista de tareas. El regular nombra historias pero no dice qué se va a poder comprobar, y si a mitad del período una historia cambia, el Goal deja de servir. El bueno es un resultado que el tutor puede comprobar en el Encuentro, y sostiene un cambio de alcance: si la pantalla de modificación del bacheo se atrasa, el equipo puede renegociar cómo se muestra sin tocar el objetivo. Cada parte del bueno remite a una historia del caso ([Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 -->): consulta, HC-1 y HC-3; tramo, HC-2 y HC-4; bacheo, HC-5 y HC-6; consulta que no modifica, HC-7; fecha y autor, HC-8.

#### 5. Preguntas guía

- Tu compañero propone como Goal «Terminar las tareas de las tres porciones». ¿Qué le falta para ser un Sprint Goal, y cómo lo reescribirías para el período del Encuentro 3?
  *Pista:* el «qué no es» del primer bloque de la parte 2, y la versión «Bueno» de la parte 4.
- A las 45 h, la modificación del bacheo (HC-6) se complica. ¿Hay que cambiar el Sprint Goal? ¿Qué se puede cambiar sin tocarlo?
  *Pista:* la cita «without affecting the Sprint Goal» del primer bloque de la parte 2 y el párrafo que sigue al ejemplo de la parte 4.
- ¿Qué diferencia hay entre el Product Goal de la etapa y el Sprint Goal de un período?
  *Pista:* el último «qué no es» del primer bloque de la parte 2.
- ¿Cuándo no aplica? Cuando no hay un período con un punto donde se comprueba lo hecho. En el Plan sí lo hay en cada Encuentro, y el Goal es esencial; no aplica a la extensión opcional `X`, que no tiene Encuentros.
  *Pista:* la fila E5, E6 de la parte 3.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Login, API, Base de datos» | «En el Encuentro 3, un tutor da de alta un tramo y lo consulta» |
| Tres objetivos para un período, uno por perfil | Un solo objetivo, al que aportan los tres perfiles |
| «Avanzar con el bacheo» | «El tutor da de alta un bacheo sobre un tramo que ya existe» |

**Antipatrones.** Escribir el Goal después de repartir las tareas, como resumen de ellas; un Goal por persona; un Goal que nadie fuera del equipo puede comprobar; cambiar el Goal cada vez que una tarea se atrasa.

**Puntos clave.**
- El Sprint Goal es uno solo por período, y es un resultado.
- Se comprueba mirando el sistema, no la lista de tareas.
- El trabajo puede cambiar sin que cambie el Goal.
- En el Plan, el Goal del período del Encuentro 3 es el compromiso validado.

#### 7. Anexo

El artefacto no tiene archivo propio: se comenta aquí la frase del Goal.

| Campo | Pregunta que lo completa |
| --- | --- |
| Quién lo comprueba | ¿Quién, fuera del equipo, va a mirar el resultado? (en el Plan, el tutor en el Encuentro) |
| Qué puede hacer | ¿Qué acción va a poder hacer esa persona que hoy no puede? Un verbo observable |
| Sobre qué | ¿Sobre qué datos del caso? (tramo, bacheo, zonas y rutas) |
| Límite | ¿Qué queda explícitamente afuera? («sin geometría») |
| Historias | ¿Qué historias del período sostienen cada parte del Goal? |

**Lista de verificación.**
- [ ] Es una sola frase y un solo objetivo.
- [ ] Nombra a quien lo comprueba y lo que va a poder hacer.
- [ ] No nombra tecnologías ni capas.
- [ ] Cada parte remite a una historia del período.

**Fuentes.** La Scrum Guide (ver [T-N7.6.1](#t-n7-6-1)), «Commitment: Sprint Goal»; en este repositorio, `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1) y `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2.

<a id="t-n7-6-3"></a>
### T-N7.6.3 Sprint Backlog (opcional)

Marca PPS: opcional · Escenarios: E7 · Ejemplos: EJ-N7.1 (E, ver [T-N7.6.1](#t-n7-6-1)), EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué tres cosas forman el plan del período, por qué el objetivo va adentro y no al lado, y quién es dueño de ese plan.

**Qué se necesita.** El Sprint Goal de [T-N7.6.2](#t-n7-6-2), las historias elegidas ([T-N7.6.1](#t-n7-6-1)) y las tareas por capa de [U-N7.4](#u-n7-4).

El Sprint Backlog no es «la lista de cosas del Sprint»: es el objetivo, los ítems y el plan, juntos. El mapa del recorrido los dibuja en dos pasos separados, y su pregunta del paso 10 deja el objetivo afuera; la Scrum Guide los pone en un mismo artefacto, y esta guía sigue a la Scrum Guide. El Plan de Trabajo no nombra el Sprint Backlog, así que es opcional para la PPS; pero el cronograma del Plan ya trae, en horas, el cómo de cada período, y juntarlo con el Goal y las historias da un Sprint Backlog sin inventar nada.

#### 2. Definición

**¿Qué plan reúne el porqué, el qué y el cómo de este Sprint?**

**Respuesta: el Sprint Backlog, que reúne el Sprint Goal, los ítems elegidos y el plan para entregarlos.**

Resuelve tener a la vista, en un solo lugar, para qué se trabaja, qué se trabaja y cómo, de modo que el avance se pueda mirar cada día. La Scrum Guide: «The Sprint Backlog is composed of the Sprint Goal (why), the set of Product Backlog items selected for the Sprint (what), as well as an actionable plan for delivering the Increment (how).» Y de quién es: «The Sprint Backlog is a plan by and for the Developers.» Se actualiza durante todo el período y tiene que tener el detalle suficiente para inspeccionar el avance en el Daily Scrum ([T-N7.6.4](#t-n7-6-4)). **Qué no es:** una lista de trabajo separada del objetivo. El paso 10 del mapa (EJ-N7.1) pregunta «¿Cuál es el trabajo comprometido para cumplir el Sprint Goal?», y así el Goal queda afuera del artefacto; en la Scrum Guide es su primera parte. Tampoco es el Product Backlog ([T-N7.5.1](#t-n7-5-1)): el Product Backlog es todo el trabajo conocido del producto y lo ordena quien responde por él; el Sprint Backlog es la porción de un período, y es de los Developers.

En este proyecto, los Developers son los practicantes, y el análogo más cercano del Product Owner son los tutores que aprueban la lista priorizada ([Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->). El Plan dice quién aprueba esa lista: «Tutor de la entidad con el de la facultad»<!-- etapa 6: PA:L387 -->.

El artefacto que deja esta sección, el Sprint Backlog del período, es lo que usa la pregunta siguiente: ¿cómo vamos hacia el objetivo, y qué hay que ajustar? ([T-N7.6.4](#t-n7-6-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | El plan visible del período: objetivo, historias y tareas por capa, con las horas del cronograma | C3: compromiso o Bloque; el cronograma de cada uno trae sus horas |
| E1, E2 | Las tareas por capa del tramo y del bacheo son el «cómo» del período del Encuentro 3 ([U-N7.4](#u-n7-4)) | C4: la superficie agrega tareas al alta del tramo |
| E3 | Fuera del compromiso: el plan de un período del Bloque 1 | C3: Bloque 1 |
| E4 | El plan del período del Encuentro 4 tiene a HC-9 y a la documentación | — |
| E5, E6 · No aplica | Extensión opcional `X`, sin períodos | — |

En C1 hay diferencia: la línea C tiene su propio plan y sus tareas por funcionalidad, que no son un Sprint Backlog; contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.1 (E, ver [T-N7.6.1](#t-n7-6-1)).** De este ejemplo se usa el paso 10, «Sprint Backlog», y el recuadro que lo une con el paso 9. El recuadro dice que el objetivo y el trabajo «se definen durante la misma reunión», y eso esta guía lo conserva; lo que corrige es la separación en dos pasos y la pregunta del paso 10, que deja el Goal afuera. La pregunta que lo reemplaza es la del temario, en la parte 2.

**EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1)).** El Sprint Backlog está en la página 12 del PDF.

**El paso del caso: el Sprint Backlog del período 33–51 h** (ILUSTRATIVO: la tabla es de esta guía; las historias son las del caso, y las horas, las del cronograma del Plan<!-- etapa 6: PC:L386-L387 -->). Las tareas se nombran por capa, como las enseña [U-N7.4](#u-n7-4); su detalle es de EJ-N7.9.

```markdown
# Sprint Backlog · período 33–51 h (cierra en el Encuentro 3)

## Porqué: Sprint Goal
En el Encuentro 3, un tutor consulta zonas y rutas, da de alta y modifica un
tramo y un bacheo sin geometría, comprueba que la cuenta de consulta no puede
cambiar nada y ve la fecha y el autor de cada escritura.

## Qué: ítems elegidos del Product Backlog
| Historia | Perfil que la conduce |
| --- | --- |
| HC-1 Consultar zonas y rutas | A |
| HC-2 Dar de alta un tramo con su superficie | A |
| HC-3 Consultar un tramo y los tramos de una ruta | A |
| HC-4 Modificar un tramo | A |
| HC-5 Dar de alta un bacheo sobre un tramo | B |
| HC-6 Modificar un bacheo | B |
| HC-7 Quien consulta ve todo y no modifica | C |
| HC-8 Fecha y autor sin suplantación | C |

## Cómo: plan
| Hora | Qué se integra | Historias |
| --- | --- | --- |
| 39 h | Tramo en modelo y base, sin pantalla | HC-2 |
| 45 h | Bacheo integrado | HC-5 |
| 37–49 h | Autor en la entidad de ejemplo, el tramo y el bacheo | HC-8 |
| 46–49 h | Aceptación y usabilidad breve | HC-1 a HC-8 |
Cada historia, partida en tareas por capa (dominio, aplicación,
infraestructura, API y panel), en el orden del terminado.
```

Los perfiles son los del Plan (A, red, mapa y respaldo; B, inventario; C, acceso y trazabilidad); asignar cada historia a un perfil es criterio de esta guía. El cronograma del Plan no asigna una hora propia a HC-1, HC-3, HC-4, HC-6 ni HC-7: entran dentro de las horas 37–49 del cronograma, y el plan lo deja así, sin inventar una hora.

#### 5. Preguntas guía

- Te muestran un tablero con las tareas del período y ningún objetivo escrito. ¿Es un Sprint Backlog? ¿Qué le falta, y qué evento lo va a notar primero?
  *Pista:* la cita «(why) … (what) … (how)» del bloque de la parte 2 y su relación con el Daily Scrum.
- ¿Quién puede cambiar el plan del período a mitad de camino, y quién no?
  *Pista:* la cita «a plan by and for the Developers» y el párrafo de los roles, en la parte 2.
- El cronograma del Plan no dice a qué hora se integra HC-6. ¿Lo inventás para completar la tabla?
  *Pista:* el último párrafo de la parte 4.
- ¿Cuándo no aplica? Como artefacto con ese nombre, para la PPS es opcional: el Plan no lo pide. Su contenido sí se usa: el Goal es esencial y el cronograma del Plan ya trae el cómo. No aplica a la extensión `X`.
  *Pista:* el resumen ejecutivo, parte 1, y la fila E5, E6 de la parte 3.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una lista de tareas sin objetivo arriba | El Goal arriba, las historias en el medio y el plan abajo |
| «Crear tabla SQL, crear API, crear pantalla», sin historia | Cada tarea colgada de su historia ([T-N7.4.2](#t-n7-4-2)) |
| El plan lo escribe el tutor y el equipo lo ejecuta | El plan lo escriben los practicantes, que son los Developers |

**Antipatrones.** Separar el objetivo del plan y perderlo de vista; cargar en el Sprint Backlog todo el Product Backlog; escribir el plan una vez y no actualizarlo; inventar horas que el cronograma no da.

**Puntos clave.**
- El Sprint Backlog son tres cosas: el Goal (porqué), los ítems (qué) y el plan (cómo).
- Es de los Developers, y cambia durante el período.
- En el Plan no tiene nombre, pero el cronograma ya da el cómo en horas.

#### 7. Anexo

El artefacto no tiene archivo propio: se comenta aquí la tabla de la parte 4.

| Campo | Pregunta que lo completa |
| --- | --- |
| Porqué | ¿Cuál es el Sprint Goal del período? (se copia de [T-N7.6.2](#t-n7-6-2)) |
| Qué | ¿Qué historias del Product Backlog se eligieron, en su orden? |
| Perfil | ¿Quién conduce cada historia? |
| Cómo · hora | ¿A qué hora del cronograma se integra cada parte? Sólo las horas que da el Plan |
| Cómo · tareas | ¿Qué tareas por capa pide cada historia? (remite a [U-N7.4](#u-n7-4)) |

**Lista de verificación.**
- [ ] El Goal está dentro del artefacto, en su primera parte.
- [ ] Cada ítem es una historia con su id.
- [ ] Cada tarea cuelga de una historia.
- [ ] Ninguna hora es inventada.
- [ ] Tiene detalle suficiente para mirar el avance cada día.

**Fuentes.** La Scrum Guide (ver [T-N7.6.1](#t-n7-6-1)), «Sprint Backlog»; en este repositorio, `02-Mapa-Conceptual/mapa-simple.png` (EJ-N7.1) y `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2.

<a id="t-n7-6-4"></a>
### T-N7.6.4 Daily Scrum

Marca PPS: esencial · Escenarios: E7 · Ejemplos: EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué mira el Daily Scrum, qué produce, y qué hace la misma función en el Plan de Trabajo: la apertura y el cierre de cada sesión y la reunión de seguimiento.

**Qué se necesita.** El Sprint Goal ([T-N7.6.2](#t-n7-6-2)) y el plan del período ([T-N7.6.3](#t-n7-6-3)).

La Scrum Guide pide una reunión de quince minutos por día de trabajo para mirar cómo se avanza hacia el objetivo y ajustar el plan. El Plan de Trabajo no tiene esa reunión diaria, porque el equipo trabaja por sesiones y de forma asincrónica; tiene, en cambio, una rutina que cumple la misma función: al abrir y al cerrar cada sesión, cada practicante lee lo que dejaron los otros y deja en la incidencia qué hizo, qué falta y qué necesita, y cada 8 h trabajadas hay una reunión de seguimiento corta. Esa rutina es parte del compromiso, y por eso el tema es esencial para la PPS. El mapa del recorrido (EJ-N7.1) no dibuja este evento: esta guía lo suma porque el Plan usa su análogo.

#### 2. Definición

**¿Cómo vamos hacia el objetivo del período y qué hay que ajustar?**

**Respuesta: el Daily Scrum, el evento corto en que los Developers miran el avance hacia el Sprint Goal y ajustan el plan.**

Resuelve que un problema aparezca el día en que nace y no en el Encuentro. La Scrum Guide: «The purpose of the Daily Scrum is to inspect progress toward the Sprint Goal and adapt the Sprint Backlog as necessary, adjusting the upcoming planned work.» Y su forma: «The Daily Scrum is a 15-minute event for the Developers of the Scrum Team.» La estructura la eligen los Developers, siempre que se centre en el avance hacia el Goal y deje un plan para el día siguiente; y no es el único momento para ajustar: «The Daily Scrum is not the only time Developers are allowed to adjust their plan.» **Qué no es:** la Sprint Review ([T-N7.6.5](#t-n7-6-5)). El Daily Scrum mira el avance, entre los Developers, todos los días; la Review mira el resultado del período entero, con quienes lo reciben, una vez al final. Tampoco es un informe al tutor: es de los Developers y para ellos.

**¿Qué hace, en el Plan de Trabajo, lo que el Daily Scrum hace en Scrum?**

**Respuesta: la apertura y el cierre de cada sesión, con la incidencia al día, y la reunión de seguimiento cada 8 h trabajadas.**

El Plan de Trabajo fija esta rutina en una tabla. La apertura y el cierre de sesión: «≤ 10 min cada una: leer el registro propio y de los otros; dejar en la incidencia qué hizo, qué falta, qué necesita»<!-- etapa 6: PA:L279 -->. La reunión de seguimiento: «≤ 30 min cada 8 h trabajadas; costo de continuidad ~15 %: ~9 h de 60, ~29 de 200»<!-- etapa 6: PA:L282 -->; el **costo de continuidad** es el tiempo que se va en abrir y cerrar sesiones y en el seguimiento, y no en construir. El Plan agrega cómo puede ser esa reunión: «presencial, por videollamada o por escrito en el repositorio, con el tutor de la facultad cuando la facultad lo disponga»<!-- etapa 6: PTF:L1738-L1739 (Final-Plan-Trabajo.md @ c775119) -->. Y dónde queda registrado: «Incidencias + canal», con la herramienta todavía «a completar»<!-- etapa 6: PA:L281 -->. Una **incidencia** es la ficha de un trabajo en la herramienta de seguimiento que elija el equipo (término de apoyo). Que esta rutina cumpla la función del Daily Scrum es criterio de esta guía, y la analogía es parcial: el Plan no la hace diaria ni le fija una modalidad; puede sumar al tutor de la facultad, cuando en la Scrum Guide el evento es sólo de los Developers; y reparte en dos lo que la Scrum Guide junta en uno, la nota de cada sesión y la reunión cada 8 h. **Qué no es:** un registro de horas. Una nota que sólo dice cuánto se trabajó («4 h en HC-5») no deja nada para ajustar: si no dice qué falta ni qué se necesita, el siguiente que abre sesión no puede seguir.

El artefacto que deja esta sección, la incidencia al día, es lo que usa la pregunta siguiente: ¿qué resultado dio el período, y qué se adapta? ([T-N7.6.5](#t-n7-6-5)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | La rutina que mantiene el avance a la vista durante todo el período | C3: en el compromiso, unas 9 h de 60 se van en continuidad (abrir, cerrar y seguimiento); en las 200 h, unas 29 |
| E1, E2 | El registro de avance dice en qué capa quedó el tramo o el bacheo y qué falta para integrarlo | — |
| E3 | Fuera del compromiso: la misma rutina en el Bloque 1 | C3: Bloque 1 |
| E4 | El registro de avance de la última sesión antes del Encuentro 4 dice si el sistema levantó desde cero en otra computadora | — |
| E5, E6 · No aplica | Extensión opcional `X`, fuera del cronograma del Plan | — |

En C1 hay diferencia: la línea C no trae eventos de equipo; contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1)).** El Daily Scrum está en la página 10 del PDF. Se usa el párrafo de su propósito y el que dice que la estructura la eligen los Developers.

**El paso del caso: el registro de avance de una sesión y el seguimiento de las 40 h** (ILUSTRATIVO: el registro y la reunión son de esta guía; la forma «qué hizo, qué falta, qué necesita» y las horas salen del Plan). El practicante del perfil B, a las 41 h de su cuenta, cierra una sesión de trabajo sobre el bacheo. Escribe en la incidencia de HC-5:

```markdown
Cierre de sesión · perfil B · 41 h acumuladas · HC-5 Dar de alta un bacheo

Qué hice: el bacheo en el dominio y en la aplicación, con la regla «el tramo tiene que existir»
y sus pruebas unitarias en verde.
Qué falta: la persistencia y la prueba de integración contra la base; después,
la API. A las 45 h tiene que estar integrado (plan del período).
Qué necesito: que A confirme el nombre de la clave del tramo que usa el
bacheo; sin eso no cierro la persistencia.
Contra el Goal: «el tutor da de alta un bacheo» sigue en camino; la
modificación (HC-6) todavía no empezó.
```

La sesión siguiente del perfil A abre leyendo esa nota, y es ahí donde el plan se ajusta: A contesta la clave en la incidencia y B puede seguir. Si el atraso de HC-6 se sostiene, se trata en la reunión de seguimiento. Con unas 40 h acumuladas, los tres practicantes llegan a una de esas reuniones (una cada 8 h trabajadas); un orden posible, en no más de 30 minutos:

```markdown
Seguimiento · ~40 h · ≤ 30 min
1. ¿Cómo vamos hacia el Goal del Encuentro 3? Una línea por perfil.
2. ¿Qué bloquea? (la clave del tramo, ya resuelta en la incidencia)
3. ¿Qué cambia del plan? HC-6 pasa detrás de HC-8; el Goal no cambia.
```

El registro de avance es de los practicantes y para ellos. Al seguimiento puede sumarse el tutor de la facultad, cuando la facultad lo disponga, y eso también es parte de la analogía parcial: en la Scrum Guide, el Daily Scrum es de los Developers. Aun así, ninguna de las dos piezas es un informe de avance al tutor: sirven para ajustar el plan, y el resultado el tutor lo mira en el Encuentro ([T-N7.6.5](#t-n7-6-5)).

#### 5. Preguntas guía

- ¿Qué dejaste en la incidencia al cerrar tu última sesión? ¿Alguien que abre sesión después de vos puede ajustar su trabajo con eso?
  *Pista:* el segundo bloque de la parte 2, la cita del Plan y su «qué no es»; la nota de la parte 4.
- ¿Por qué la reunión de seguimiento no es la Sprint Review, aunque las dos miren cómo va el trabajo?
  *Pista:* el «qué no es» del primer bloque de la parte 2.
- Al seguimiento de las 40 h llega la noticia de que HC-6 se atrasa. ¿Qué cambia: el Goal o el plan?
  *Pista:* la cita del propósito en el primer bloque de la parte 2 y el punto 3 del seguimiento en la parte 4.
- ¿Cuándo no aplica? El evento de quince minutos diarios no aplica tal cual a un equipo que trabaja por sesiones sin días fijos; su función sí, y el Plan la cumple con la rutina de sesión y el seguimiento.
  *Pista:* la analogía parcial, al final del segundo bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Trabajé en el bacheo» | «Qué hice, qué falta, qué necesito», con la historia y las horas |
| El seguimiento repasa todo lo hecho, persona por persona, durante una hora | En 30 minutos como máximo: avance contra el Goal, bloqueos y cambios al plan |
| La nota se escribe para el tutor | La nota se escribe para quien abre la próxima sesión |

**Antipatrones.** Saltearse el registro de avance «porque mañana sigo yo»; usar el seguimiento para resolver el problema técnico en lugar de decidir quién lo resuelve; convertir la rutina en un informe de horas; esperar al Encuentro para decir que algo se atrasó.

**Puntos clave.**
- El Daily Scrum mira el avance hacia el Goal y ajusta el plan.
- En el Plan cumplen esa función el registro de avance de cada sesión, con qué hizo, qué falta y qué necesita, y el seguimiento cada 8 h.
- No es la Review: el avance no es el resultado.
- La incidencia al día es el punto 6 del terminado del Plan.

#### 7. Anexo

El artefacto no tiene archivo propio: se comenta aquí el registro de avance de una sesión.

| Campo | Pregunta que lo completa |
| --- | --- |
| Encabezado | ¿Qué perfil, cuántas horas acumuladas y qué historia? |
| Qué hice | ¿Qué quedó hecho en esta sesión, y en qué capa? |
| Qué falta | ¿Qué falta para integrar la historia, y para qué hora del plan? |
| Qué necesito | ¿Qué me bloquea, y de quién depende? |
| Contra el Goal | ¿Esto acerca o aleja el Sprint Goal? |

**Lista de verificación.**
- [ ] La nota tiene los tres campos del Plan: qué hizo, qué falta, qué necesita.
- [ ] Nombra la historia por su id.
- [ ] Lo que necesita dice de quién depende.
- [ ] El seguimiento no pasa de 30 minutos y termina con los cambios al plan.

**Fuentes.** La Scrum Guide (ver [T-N7.6.1](#t-n7-6-1)), «Daily Scrum».

<a id="t-n7-6-5"></a>
### T-N7.6.5 Sprint Review

Marca PPS: esencial · Escenarios: E7 · Ejemplos: EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué inspecciona la Sprint Review, con quién, qué decide, y por qué en el Plan de Trabajo su función la cumple el Encuentro 3.

**Qué se necesita.** El Sprint Goal ([T-N7.6.2](#t-n7-6-2)), el incremento con su terminado ([T-N7.5.3](#t-n7-5-3)) y el hito del Encuentro ([T-N7.7.1](#t-n7-7-1)).

Al final del período, el equipo muestra lo que salió a quienes lo reciben y, juntos, deciden qué sigue. Eso es la Sprint Review. No es una presentación ni una aprobación formal: es una sesión de trabajo donde lo que se mostró puede cambiar el Product Backlog. En el Plan de Trabajo, el Encuentro 3 cumple esa función: los tutores validan el compromiso y los practicantes declaran las horas previstas para lo que sigue. Por eso el tema es esencial para la PPS. El hito y la revisión van juntos, pero no son lo mismo: el hito es el punto en las horas; la revisión, lo que se hace en él.

#### 2. Definición

**¿Qué resultado dio el período y qué se adapta?**

**Respuesta: la Sprint Review, el evento en que el equipo y quienes reciben el trabajo inspeccionan el resultado del período y deciden qué cambia.**

Resuelve que lo que se aprendió al construir llegue al Product Backlog. La Scrum Guide: «The purpose of the Sprint Review is to inspect the outcome of the Sprint and determine future adaptations.» El equipo presenta los resultados, se habla del avance hacia el Product Goal, y el Product Backlog puede ajustarse. Y advierte: «The Sprint Review is a working session and the Scrum Team should avoid limiting it to a presentation.» Es el penúltimo evento del período, con un *timebox* de cuatro horas para un Sprint de un mes. Sólo se presenta lo que cumple el terminado: lo que no lo cumple vuelve al Product Backlog ([T-N7.5.3](#t-n7-5-3)). **Qué no es:** el Daily Scrum ([T-N7.6.4](#t-n7-6-4)), que mira el avance durante el período y entre los Developers; ni la Retrospective ([T-N7.6.6](#t-n7-6-6)), que mira la forma de trabajar y no el producto. Tampoco es una compuerta para entregar: la Scrum Guide dice que la Review «should never be considered a gate to releasing value».

**¿Qué hace, en el Plan de Trabajo, lo que la Sprint Review hace en Scrum?**

**Respuesta: el Encuentro 3, a las 51 h, donde se valida el compromiso.**

El cronograma del Plan dice qué pasa en él: «Encuentro 3: compromiso validado (consulta de zonas y rutas; tramo y bacheo sin geometría; consulta no modifica; fecha y autor desde la aplicación); declaración de horas previstas»<!-- etapa 6: PC:L387 -->. Y la tarea 8, la de pruebas y aceptación, se aprueba con el «Criterio del compromiso validado en el encuentro 3»<!-- etapa 6: PA:L391 -->. Las dos partes de la Review están: se inspecciona el resultado (el compromiso, contra lo que valida el Encuentro) y se adapta lo que sigue (las horas previstas para la ampliación). Que el Encuentro 3 cumpla la función de la Review es criterio de esta guía; la analogía es parcial, porque los otros tres Encuentros tienen otro propósito: el 1 deja el acta de la Fase 1 con el catálogo validado, el 2 confirma la estimación con el diseño y el 4 es la demostración final y la defensa<!-- etapa 6: PC:L382, L384, L389 -->. **Qué no es:** el hito. El Encuentro, como hito, no es trabajo ni tiene duración ([T-N7.7.1](#t-n7-7-1)); la revisión es la reunión que ocurre en ese hito.

El artefacto que deja esta sección, el compromiso validado con sus ajustes, es lo que usa la pregunta siguiente: ¿cómo trabajamos mejor el próximo período? ([T-N7.6.6](#t-n7-6-6)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | La revisión que cierra el período del compromiso y decide qué sigue | C3: en el compromiso, el Encuentro 3; en los Bloques 1 y 2, los Encuentros de ampliación 1 y 2 |
| E1, E2 | El tutor da de alta y modifica un tramo y un bacheo sin geometría, en vivo | C4: el tramo se muestra con su superficie |
| E3 | Fuera del compromiso: el Encuentro de ampliación 1 revisa la edición desde QGIS con autor | C3: Bloque 1 |
| E4 | No es este Encuentro: levantar el sistema en otra computadora se demuestra en el período siguiente | — |
| E5, E6 · No aplica | Extensión opcional `X`, sin Encuentro propio | — |

En C1 hay diferencia: la línea C no trae este evento; contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1)).** La Sprint Review está en la página 10 del PDF. El incremento está en las 12 y 13: el párrafo que dice qué se presenta en la Review, y la frase «gate», están en la 13.

**El paso del caso: la agenda del Encuentro 3 como Sprint Review** (ILUSTRATIVO: la agenda es de esta guía; lo que se valida y la declaración de horas salen del Plan<!-- etapa 6: PC:L387 -->).

```markdown
# Encuentro 3 · 51 h · revisión del período 33–51 h

1. El Goal del período, leído en voz alta (T-N7.6.2).
2. Lo que cumple el terminado, en vivo, con el tutor a cargo de las manos:
   - consulta de zonas y rutas, y de un tramo y los tramos de una ruta
     (HC-1, HC-3);
   - alta y modificación de un tramo, sin geometría (HC-2, HC-4);
   - alta y modificación de un bacheo (HC-5, HC-6);
   - la cuenta de consulta intenta cambiar algo y no puede (HC-7);
   - fecha y autor de cada escritura (HC-8).
3. Lo que no cumple el terminado: no se muestra; vuelve al Product Backlog,
   con el motivo.
4. ¿Qué cambió alrededor? Lo que el tutor aprendió al usarlo.
5. ¿Qué se adapta? Orden del Product Backlog para los Bloques; declaración
   de horas previstas.
```

El punto 3 es el que más cuesta: si HC-6 quedó sin la prueba de integración, no se muestra «casi terminada». Vuelve al Product Backlog y el compromiso se valida con lo que sí cumple, o no se valida. El punto 4 es lo que hace de la reunión una sesión de trabajo y no una presentación.

#### 5. Preguntas guía

- En el Encuentro 3, el equipo muestra diapositivas con lo que hizo y el tutor dice «muy bien». ¿Hubo Sprint Review? ¿Qué faltó?
  *Pista:* la cita «working session» del primer bloque de la parte 2 y los puntos 2 y 4 de la agenda de la parte 4.
- HC-6 anda pero no tiene su prueba de integración. ¿Se muestra en la revisión?
  *Pista:* la frase sobre el terminado del primer bloque de la parte 2 y el párrafo que sigue a la agenda.
- ¿Por qué el Encuentro 2 no es la Review del período 17–32 h, si también es un Encuentro?
  *Pista:* la analogía parcial del segundo bloque de la parte 2.
- ¿Cuándo no aplica? Cuando no hay quien reciba el trabajo ni un resultado del período que mirar. En el Plan, el Encuentro 3 sí lo tiene; el período del Encuentro 1, que termina con el acta de la Fase 1 y el catálogo validado, no entrega un incremento de software.
  *Pista:* lo que hace cada Encuentro, en el segundo bloque de la parte 2.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una presentación con capturas y un «muy bien» | El tutor usa el sistema y lo que aprende cambia el Product Backlog |
| Se muestra HC-6 «casi lista» | HC-6 vuelve al Product Backlog con su motivo |
| La reunión termina sin decisiones | Termina con el orden de lo que sigue y las horas previstas |

**Antipatrones.** Confundir la Review con el seguimiento y llegar al Encuentro con el detalle de cada tarea; mostrar lo que no cumple el terminado; tratarla como un examen que se aprueba o se desaprueba, sin adaptar nada; confundir el hito (el Encuentro) con la reunión.

**Puntos clave.**
- La Review inspecciona el resultado del período y decide qué se adapta.
- Es una sesión de trabajo con quien recibe el producto, no una presentación.
- En el Plan, la cumple el Encuentro 3: compromiso validado y horas previstas.
- Sólo se muestra lo que cumple el terminado.

#### 7. Anexo

El artefacto no tiene archivo propio: se comenta aquí la agenda de la parte 4.

| Campo | Pregunta que lo completa |
| --- | --- |
| Goal | ¿Qué resultado prometió el período? |
| Lo que cumple | ¿Qué historias cumplen el terminado, y cómo las usa quien las recibe? |
| Lo que no cumple | ¿Qué historias vuelven al Product Backlog, y por qué? |
| Lo que cambió | ¿Qué aprendió quien recibe el trabajo, o qué cambió en su entorno? |
| Adaptación | ¿Qué cambia en el orden del Product Backlog y en las horas previstas? |

**Lista de verificación.**
- [ ] Cada historia mostrada cumple el terminado ([T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->, en la guía 2).
- [ ] Quien recibe el trabajo lo usa, no sólo lo mira.
- [ ] Lo que no cumple quedó anotado con su motivo.
- [ ] La reunión deja al menos una decisión sobre el Product Backlog.

**Fuentes.** La Scrum Guide (ver [T-N7.6.1](#t-n7-6-1)), «Sprint Review» e «Increment».

<a id="t-n7-6-6"></a>
### T-N7.6.6 Retrospective (opcional)

Marca PPS: opcional · Escenarios: E7 · Ejemplos: EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** Qué mira la Retrospective, qué deja, y por qué no es la Review.

**Qué se necesita.** La Review del período ([T-N7.6.5](#t-n7-6-5)).

La Review pregunta por el producto; la Retrospective, por la forma de trabajar. Cierra el período: el equipo mira cómo trabajó, qué salió bien, qué problemas tuvo y cómo los resolvió, y elige una o dos mejoras que puede llevar al período siguiente. En el texto del Plan de Trabajo no aparece la palabra, y su tabla de rutinas no trae una reunión con ese propósito<!-- etapa 6: PA:L279-L284 -->; lo más cercano, las lecciones aprendidas que se exponen al final del trabajo, no cumple esa función (parte 2). Por eso es opcional para la PPS. Un equipo que la hace al cerrar un Encuentro puede mejorar justo lo que el Plan le pide sostener: la rama corta y el registro de avance al día.

#### 2. Definición

**¿Cómo trabajamos mejor el próximo período?**

**Respuesta: la Sprint Retrospective, el evento que cierra el período y planifica cómo mejorar la calidad y la efectividad del trabajo.**

Resuelve que el equipo no repita los mismos tropiezos en cada período. La Scrum Guide: «The purpose of the Sprint Retrospective is to plan ways to increase quality and effectiveness.» El equipo revisa cómo fue el período en personas, interacciones, procesos, herramientas y definición de terminado, y elige las mejoras más útiles; las de más impacto se atacan cuanto antes y pueden sumarse al Sprint Backlog del período siguiente. «The Sprint Retrospective concludes the Sprint.» Su *timebox* es de tres horas para un Sprint de un mes. **Qué no es:** la Review ([T-N7.6.5](#t-n7-6-5)). La Review inspecciona el resultado, el producto; la Retrospective inspecciona la forma de trabajar. Tampoco es el refinamiento del backlog ([T-N7.5.2](#t-n7-5-2)), que el mapa del recorrido (EJ-N7.1) pone como un paso después de ella: el refinamiento es continuo y trata de los ítems, no del equipo.

**Sin análogo en el Plan.** Se buscó en el texto completo del Plan de Trabajo, sin distinguir mayúsculas, «retrospec», «sprint», «daily», «planning», «scrum master», «product owner» y «mejora continua»: ninguno aparece (2026-12-09)<!-- etapa 6: PTF = Final-Plan-Trabajo.md @ c775119; 0 apariciones de cada término -->. Lo más cercano es la tarea 10, que pide exponer ante el equipo técnico del organismo y la facultad «los logros, las dificultades y las lecciones aprendidas»<!-- etapa 6: PTF:L809 -->. No es un análogo: es una exposición final ante terceros, cuando el trabajo ya terminó, y no una mejora que el equipo se lleva al período siguiente. Lo que se puede afirmar es eso: en el texto del Plan no aparece una reunión con este propósito.

El artefacto que deja esta sección, una o dos mejoras con su dueño, entra al plan del período siguiente: el recorrido vuelve al Product Backlog y al Sprint Planning ([T-N7.6.1](#t-n7-6-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Una mejora concreta al cerrar cada período | C3: en el compromiso, al cerrar los Encuentros 1 a 3; en los Bloques, al cerrar cada Encuentro de ampliación |
| E1, E2 | Si el tramo o el bacheo se integraron tarde, se mira por qué (por ejemplo, ramas que pasaron de 8 h) | — |
| E3 | Fuera del compromiso: lo mismo en el Bloque 1 | C3: Bloque 1 |
| E4 | Después del Encuentro 4 no hay otro período en el compromiso: la Retrospective sólo sirve si sigue la ampliación | C3: sólo con los Bloques 1 y 2 de la ampliación |
| E5, E6 · No aplica | Extensión opcional `X` | — |

En C1 hay diferencia: la línea C no trae este evento; contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.11 (E, ver [T-N7.6.1](#t-n7-6-1)).** La Retrospective está en la página 11 del PDF.

**El paso del caso: una Retrospective al cerrar el Encuentro 3** (ILUSTRATIVO: la Retrospective y sus hallazgos son de esta guía; la regla de la rama corta sale del Plan). En el período 33–51 h, el bacheo se integró a las 47 h y no a las 45; el registro de avance de dos sesiones quedó sin el «qué necesito».

```markdown
# Retrospective · período 33–51 h · ≤ 1 h

¿Qué salió bien?
- El tramo se integró a las 39 h, como decía el plan.
¿Qué problemas tuvimos?
- La rama del bacheo duró 11 h de trabajo: pasó el tope del Plan
  («Rama ≤ 8 h de trabajo del autor y ≤ 7 días corridos»).
- Dos notas de cierre sin «qué necesito»: la clave del tramo se pidió tarde.
¿Qué cambiamos en el próximo período? (una o dos mejoras, con dueño)
1. Partir cada historia en ramas de ≤ 8 h antes de empezar. Dueño: B.
2. La apertura de sesión empieza por leer los «qué necesito» de los otros.
   Dueño: cada uno.
→ Las dos van al Sprint Backlog del período 52–60 h.
```

La regla de la rama corta es del Plan: «Rama ≤ 8 h de trabajo del autor y ≤ 7 días corridos»<!-- etapa 6: PA:L280 -->; se enseña en el complemento de Entorno ([U-N6.1](#u-n6-1)<!-- etapa 6 -->). Que la reunión dure una hora es criterio de esta guía, no una cuenta: la Scrum Guide da tres horas como máximo para un Sprint de un mes y dice que en períodos más cortos el evento suele ser más corto. Lo que cuesta: una hora es cerca del 5 % de un período de 19 h, y se suma al ~15 % que ya se va en continuidad ([T-N7.6.4](#t-n7-6-4)).

#### 5. Preguntas guía

- Al cerrar el Encuentro 3, alguien propone «hacer una Retrospective» y empieza a repasar qué historias faltaron. ¿Es una Retrospective? ¿De qué reunión es ese repaso?
  *Pista:* el «qué no es» del primer bloque de la parte 2.
- ¿Por qué la Retrospective termina con una o dos mejoras con dueño y no con una lista larga de problemas?
  *Pista:* la frase sobre las mejoras de más impacto, en el primer bloque de la parte 2, y el último punto del ejemplo de la parte 4.
- ¿Podés afirmar que el Plan de Trabajo nunca menciona una Retrospective?
  *Pista:* el párrafo «Sin análogo en el Plan», al final de la parte 2.
- ¿Cuándo no aplica? Cuando no hay un período siguiente donde aplicar la mejora: después del Encuentro 4, si no sigue la ampliación. Para la PPS es opcional en todos los casos.
  *Pista:* la fila E4 de la parte 3.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Nos fue bien, hay que comunicarse más» | «La rama del bacheo duró 11 h: partir cada historia en ramas de ≤ 8 h. Dueño: B» |
| Diez problemas y ninguna decisión | Una o dos mejoras, con dueño, que entran al plan siguiente |
| Se repasa qué historias faltaron | Se repasa cómo se trabajó: ramas, notas, herramientas, terminado |

**Antipatrones.** Convertirla en una segunda Review; buscar culpables en lugar de cambios; anotar mejoras sin dueño; no llevar la mejora al plan del período siguiente.

**Puntos clave.**
- La Retrospective mira la forma de trabajar, no el producto.
- Cierra el período y deja una o dos mejoras con dueño.
- Para la PPS es opcional: en el texto del Plan no tiene análogo.

#### 7. Anexo

El artefacto no tiene archivo propio: se comenta aquí el acta de la parte 4.

| Campo | Pregunta que lo completa |
| --- | --- |
| Período | ¿Qué período se mira, entre qué Encuentros? |
| Qué salió bien | ¿Qué conviene repetir? |
| Problemas | ¿Qué costó, con un dato (horas, ramas, notas) y no con una impresión? |
| Mejoras | ¿Qué una o dos cosas cambiamos, y quién se hace cargo? |
| Destino | ¿En qué plan entran? (el Sprint Backlog del período siguiente) |

**Lista de verificación.**
- [ ] Habla de la forma de trabajar, no de las historias.
- [ ] Cada problema tiene un dato.
- [ ] Cada mejora tiene dueño.
- [ ] Las mejoras entran al plan del período siguiente.

**Fuentes.** La Scrum Guide (ver [T-N7.6.1](#t-n7-6-1)), «Sprint Retrospective».
