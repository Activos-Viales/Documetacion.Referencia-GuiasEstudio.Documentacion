<a id="u-n7-7"></a>
## U-N7.7 Hitos, dependencias y riesgos por horas

Marca PPS: esencial<!-- etapa 6: ART:L990 -->

**Qué es.** El compromiso de la práctica no tiene calendario. El Plan de Trabajo de la PPS (la práctica profesional supervisada) fija sus puntos de control en horas trabajadas por cada practicante, y los tres pueden ir a ritmos distintos. Esta unidad enseña tres cosas: ubicar la propia porción en esas horas, separar los puntos de control (los hitos) del trabajo, y escribir qué tiene que pasar antes para avanzar y qué lo puede impedir. El hito no es un concepto de Scrum: viene de la dirección de proyectos ([T-N7.1.1](#t-n7-1-1)), y la parte 2 de [T-N7.7.1](#t-n7-7-1) muestra que la Scrum Guide no lo nombra.

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan (A, B o C; [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->) que arma el plan de su porción en la tarea 4 del Plan, «Plan de desarrollo incremental». El entregable de esa tarea incluye el «plan de tres incrementos con el orden de integración» y la «tabla de riesgos» (Plan de Trabajo, §4, tarea 4)<!-- etapa 6: FPT:L629 -->. También le sirve a quien después lo sigue, sesión por sesión. La unidad trabaja en el escenario E7, del problema a las tareas del equipo, sobre la porción del bacheo (E2), que depende de la del tramo (E1). E1 a E7 son los escenarios del marco, y C1 a C5, sus contextos ([Marco de referencia, §2 y §3](#mr-escenarios)<!-- etapa 6 -->).

**Qué deja.** El plan por horas de una porción, dibujado como un `gantt` (un diagrama de barras sobre un eje de tiempo) en mermaid (un lenguaje que escribe diagramas como texto; los dos se explican en la parte 2 de [T-N7.7.2](#t-n7-7-2)): los cuatro Encuentros y los contrastes como hitos sin duración, las dependencias escritas con `after` y una tabla de riesgos con el hito donde se mira cada uno. Y el mismo plan redibujado al cierre de una sesión, con su registro de avance. Se comprueba con el punto 6 de la definición de terminado del Plan, «Su documentación y el registro de avance están actualizados» (Plan de Trabajo, Anexo B)<!-- etapa 6: FPT:L1564; ART:L990, «DoD 6» -->, y con la pregunta de identificación de [T-N7.7.1](#t-n7-7-1): ¿qué de este plan es un hito y qué es una tarea?

**Qué hay que saber antes.**
- [U-N7.5](#u-n7-5) (esta guía, «Backlog, priorización e incrementos»): el compromiso, el incremento y la definición de terminado ([T-N7.5.3](#t-n7-5-3)).
- «Encuentro», «período», «porción» y «tarea n del Plan», como los define el glosario del caso ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->).
- Abrir un archivo Markdown en un visor que dibuje diagramas mermaid, como la vista de archivos de GitHub: se da por sabido. Lo que hace falta de mermaid se explica aquí.

**Ejemplo base: EJ-N7.10 (AC).** Lo usan las tres secciones, y cada una lo nombra por su id.
- *Qué demuestra:* el plan de la porción B, el alta del bacheo (la historia HC-5 del [Caso de estudio, §3](#cde-historias)<!-- etapa 6 -->), dentro del compromiso de 60 horas. Trae un `gantt` en horas acumuladas, los hitos, las dependencias y los riesgos en tablas, y un seguimiento a las 41 horas con el plan redibujado y el registro de avance. Un contraejemplo repite el plan con tres errores.
- *Precondiciones:* [U-N7.5](#u-n7-5); las porciones y los escenarios E1, E2 y E7 del marco.
- *Resultado esperado:* el documento tiene siete secciones y dos `gantt`. Las órdenes de su `SALIDA.md` encuentran los tres errores del contraejemplo y ninguno en el plan. Es un documento: no se compila ni se corre. Su `SALIDA.md` registra la verificación del documento, con `grep` y un programa de Python que recalcula la hora de inicio y de fin de cada barra, con fecha 2026-12-09. **El dibujo de los dos `gantt` no se capturó en un visor: SIN VERIFICAR.**
- *Datos:* salen del Plan de Trabajo en su corte T-22, cuyas horas valen sólo en ese corte ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->) (§2.5, §7 y su Figura 2, y Anexos B, D.1, D.2, D.4 y F). El reparto de las horas 37 a 49 de la porción B se deduce del orden de integración del Anexo D.2. Son ILUSTRATIVO el seguimiento a las 41 horas y las fechas del contraejemplo.
- *Dónde:* `Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/`, con `README.md`, `Plan-Por-Horas-Porcion-B.md`, `Contraejemplo.md` y `SALIDA.md`.

**Temas.** [T-N7.7.1 Hito](#t-n7-7-1) · [T-N7.7.2 Plan por horas](#t-n7-7-2) · [T-N7.7.3 Dependencias y riesgos](#t-n7-7-3)

<a id="t-n7-7-1"></a>
### T-N7.7.1 Hito

Marca PPS: esencial · Escenarios: E7 · Ejemplos: EJ-N7.10 (AC; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer un hito: el instante del plan en que se comprueba un resultado. A escribirlo sin duración y con lo que se comprueba en él, y a distinguirlo de la tarea que lo produce.

**Qué se necesita.** [U-N7.5](#u-n7-5): el incremento y la definición de terminado.

Un plan mezcla dos cosas que se parecen y no son lo mismo: el trabajo, que lleva horas, y los momentos en que alguien comprueba que ese trabajo dio lo que se esperaba. El compromiso de la PPS tiene seis de esos momentos: los cuatro Encuentros (16, 32, 51 y 60 horas) y dos contrastes más de la estimación (36 y 45 horas); el primer contraste cae en el Encuentro 2. Confundir trabajo y punto de control produce los errores más comunes de un plan: un Encuentro que «dura un día» y un hito en el que no hay nada que comprobar. Esta sección deja la lista de hitos de la porción, con lo que se comprueba en cada uno. La sección siguiente, [T-N7.7.2](#t-n7-7-2), los ubica sobre las horas.

#### 2. Definición

**¿Qué punto de control indica que se alcanzó un objetivo significativo?**

**Respuesta: el hito, un instante del plan en que se comprueba un resultado; no es trabajo y no tiene duración.**

Sirve para saber, sin preguntarle al autor, si el plan va bien: en el hito se mira un resultado que otra persona puede comprobar, como un catálogo validado o el bacheo integrado. El mapa conceptual de esta guía lo define así: «Un hito es un punto de control importante que indica que se alcanzó un objetivo significativo», y agrega: «No es trabajo.», «No tiene duración.», «Es simplemente un evento.» (`02-Mapa-Conceptual/mapa-simple.png`). SEBoK (*Systems Engineering Body of Knowledge*, el cuerpo de conocimiento de la ingeniería de sistemas) da en su glosario dos definiciones de otras fuentes: «A significant point or event in the project.» (PMI, 2008) y «A scheduled event used to measure progress.» (IEEE, 1998) ([SEBoK, *Milestone (glossary)*](https://www.sebokwiki.org/wiki/Milestone_(glossary))). **Qué no es:** una tarea. La tarea es trabajo, dura horas y alguien la ejecuta; el hito sólo comprueba lo que la tarea dejó. Tampoco es la fecha en que se llega: en este proyecto la fecha queda en el registro de avance ([T-N7.7.2](#t-n7-7-2)).

El mismo mapa dice que el hito «no pertenece específicamente a Scrum» y que «Es un concepto de gestión de proyectos PMBOK, PRINCE2, metodologías tradicionales»: la disciplina que [T-N7.1.1](#t-n7-1-1) llama Dirección de Proyectos. En el texto de la Scrum Guide 2020 la palabra «milestone» no aparece (búsqueda de la palabra en su versión HTML). Por eso esta guía lo enseña como una práctica que se suma a Scrum, no como parte de Scrum.

**¿Qué punto de control sirve para enterarse, a tiempo, de que las horas estimadas no alcanzan?**

**Respuesta: el contraste de la estimación, un hito en que se compara lo hecho con lo previsto; el Plan pone tres, a las 32, 36 y 45 horas.**

Sirve para descubrir el atraso cuando todavía se puede hacer algo. El Plan explica por qué los pone: la construcción del incremento «Es la estimación más frágil del plan, y por eso se contrasta tres veces antes de que el compromiso esté en riesgo» (Plan de Trabajo, §2.5)<!-- etapa 6: FPT:L490-L493 -->. Si un contraste no se sostiene, los tutores aplican primero la **reserva** de la porción atrasada, las «Horas de la Fase 3 sin tarea asignada de antemano, dos por practicante en el compromiso» (Plan de Trabajo, Anexo I)<!-- etapa 6: FPT:L2385 --> (la Fase 3 es la de desarrollo y pruebas: [T-N7.1.3](#t-n7-1-3)), y después un orden de traslado pactado de antemano (Anexo D.4)<!-- etapa 6: FPT:L1950-L1952 -->; eso se ve en [T-N7.7.3](#t-n7-7-3). **Qué no es:** un Encuentro. El Encuentro reúne a los tres practicantes con los tutores para cerrar un trabajo común (Plan de Trabajo, §2.5)<!-- etapa 6: FPT:L496-L504 -->. Un contraste puede caer en un Encuentro, como el de las 32 horas, o no, como los de las 36 y las 45, en los que el Plan no fija participantes.

Un término de apoyo: el **registro de avance** es la nota que cada practicante deja al cerrar una sesión de trabajo «con lo hecho, lo pendiente y lo que necesita de otro» (Plan de Trabajo, Anexo I)<!-- etapa 6: FPT:L2383 -->.

Esta sección deja la lista de hitos de la porción, cada uno con lo que se comprueba. La pregunta siguiente es en qué unidad se cuentan las horas que esos hitos marcan ([T-N7.7.2](#t-n7-7-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Separar en el plan de la porción los hitos de las tareas, y escribir en cada hito qué se comprueba | C3: en el compromiso, cuatro Encuentros y tres contrastes; en los Bloques, otros (fila E3). C1: igual con B y con C, porque los hitos son del Plan, no del método |
| E1 | El hito de la porción A, «A integra el tramo en el modelo y en la base, sin pantalla», a sus 39 horas: lo esperan las otras dos porciones | — |
| E2 | El tercer contraste: a las 45 horas la porción B tiene que haber integrado el bacheo (Anexo D.4) | — |
| E3 | Fuera del compromiso: «68 h: geometría de tramos y elementos integrada» y el Encuentro de ampliación 1, a las 92 horas (Plan de Trabajo, §7)<!-- etapa 6: FPT:L877 --> | C3: sólo para quien sigue después de las 60 horas |
| E4 | El sistema levantado con contenedores desde cero es parte de lo que «sostienen el criterio de cierre del compromiso» (Anexo D.4)<!-- etapa 6: FPT:L1956 -->, que se valida en el Encuentro 3, a las 51 horas; la demostración en otra computadora (HC-9) es del Encuentro 4, a las 60 horas ([T-N7.6.1](#t-n7-6-1)) | — |
| E5, E6 | No aplica: son la extensión opcional, fuera del Plan, que no les fija hitos | — |

#### 4. Ejemplos concretos

**EJ-N7.10 (AC; ver la apertura).** Esta sección usa la tabla de hitos (sección 4 del documento) y el error 2 del contraejemplo.

La tabla de hitos de la porción B. Las filas salen de la tabla de Encuentros del Plan (§2.5) y de los contrastes del Anexo D.4:

| Hito | Hora | Qué se comprueba | Participan, además de los practicantes |
| --- | --- | --- | --- |
| Encuentro 1 | 16 | Fase 1 cerrada: historias del compromiso, catálogo y apartado de la geometría validados | Tutor de la entidad y tutor de la facultad |
| Encuentro 2 · primer contraste | 32 | Diseño, diccionario y plan de incrementos aprobados; la estimación del incremento se confirma con el diseño | Ídem |
| Primera integración aprobada · segundo contraste | 36 | El esqueleto completo, integrado: el sistema de punta a punta, sin geometría, de la etapa I1 ([Marco de referencia, §5](#mr-incrementos)<!-- etapa 6 -->) | No es un Encuentro: en §7 y en el Anexo D.4 el Plan no le fija participantes |
| B integra el bacheo · tercer contraste | 45 | El bacheo integrado por la porción B | Ídem |
| Encuentro 3 | 51 | El compromiso demostrado y validado contra el criterio de cierre; cada practicante declara sus horas previstas | Tutor de la entidad y tutor de la facultad |
| Encuentro 4 | 60 | Documentación entregada; demostración, exposición y defensa | Tutor de la entidad, con el organismo, y tutor de la facultad |

La reserva de las horas 50 y 51 no está en la tabla: es trabajo sin tarea asignada, dura dos horas, y por eso en el `gantt` es una barra.

En el `gantt`, cada hito es una línea así (las dos primeras del documento; el `gantt` entero está en [T-N7.7.2](#t-n7-7-2)):

```text
    Encuentro 1 · catálogo validado · 16 h                    :milestone, m1, after f1, 0s
    B integra el bacheo · tercer contraste · 45 h             :milestone, mb, after b1, 0s
```

Se lee de izquierda a derecha: el rótulo, con el resultado y su hora; la marca `milestone`; un nombre corto (`m1`) para que otra línea lo pueda nombrar; dónde empieza (`after f1`: cuando termina la barra `f1`); y la duración, `0s`. La documentación de mermaid lo explica así: «Milestones differ from tasks as they represent a single instant in time and are identified by the keyword `milestone`» ([mermaid, *Gantt diagrams*](https://mermaid.js.org/syntax/gantt.html)).

**La falla provocada.** El contraejemplo (`Contraejemplo.md`) escribe los Encuentros con un día de duración. Desde la carpeta del ejemplo, esta orden lista las líneas `milestone` que no terminan en `0s`:

```bash
grep -n 'milestone' Contraejemplo.md | grep -v ', 0s$'
```

Salida registrada en `SALIDA.md` (verificación 3, 2026-12-09):

```text
11:    Encuentro 1                                   :milestone, m1, after f1, 1d
13:    Encuentro 2                                   :milestone, m2, after f2, 1d
16:    Encuentro 3                                   :milestone, m3, after b1, 1d
```

Sobre el plan bueno, la misma orden imprime sólo la línea 77, la del texto que explica la regla: ningún hito del `gantt` dura algo.

#### 5. Preguntas guía

- La reserva de las horas 50 y 51 termina justo antes del Encuentro 3. ¿Por qué es una barra y no un hito?
  *Pista:* el primer bloque de la parte 2 («No es trabajo») y el párrafo debajo de la tabla de la parte 4.
- Un compañero escribe un hito «Encuentro 2: diseño». ¿Qué le falta para que, a las 32 horas, alguien pueda decir si se alcanzó?
  *Pista:* la columna «Qué se comprueba» de la tabla de la parte 4, fila de las 32 horas.
- ¿Qué contraste es propio de la porción B, y qué pasa si no se sostiene?
  *Pista:* el segundo bloque de la parte 2 y la fila E2 de la parte 3.
- ¿Cuándo no aplica? Cuando en ese punto no hay nada que comprobar. El fin de cada tarea no es un hito: marcarlo así llena el plan de puntos de control que nadie revisa. Tampoco dentro de una sesión: el seguimiento de la sesión es el registro de avance, que [T-N7.6.4](#t-n7-6-4) lee como Daily Scrum.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `Encuentro 1 :milestone, m1, after f1, 1d` | `Encuentro 1 · catálogo validado · 16 h :milestone, m1, after f1, 0s` |
| «Hito: terminar el bacheo» | «45 h: B integra el bacheo (tercer contraste)»: un resultado que alguien comprueba |
| Un hito al final de cada tarea | Sólo los puntos en que alguien comprueba algo: los del Plan y, si hace falta, el hito ajeno del que depende la porción ([T-N7.7.3](#t-n7-7-3)) |

**Antipatrones.** Darle duración a un hito; un hito sin resultado comprobable («revisión», «avance»); usar el hito como sinónimo de Encuentro y perder de vista los contrastes de las 36 y las 45 horas; correr el hito cuando el trabajo se atrasa, que borra justo lo que el contraste existe para mostrar (criterio de esta guía).

**Puntos clave.**
- El hito es un instante: no es trabajo y dura `0s`.
- Cada hito dice qué se comprueba en él y a qué hora acumulada.
- Encuentro y contraste son dos clases de hito: el Encuentro cierra un trabajo común con los tutores; el contraste compara lo hecho con lo estimado.
- El hito viene de la dirección de proyectos, no de la Scrum Guide.

#### 7. Anexo

Plantilla comentada de un hito: una línea del `gantt` y una fila de la tabla de hitos. La línea:

```text
    <resultado · hora> h :milestone, <nombre>, after <barra que lo produce>, 0s
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Rótulo | ¿Qué resultado se comprueba, y a qué hora acumulada? |
| `milestone` | ¿Es un instante en que se mira algo, y no trabajo? Si es trabajo, es una barra ([T-N7.7.2](#t-n7-7-2)) |
| Nombre | ¿Cómo lo nombra la línea que depende de él? |
| Inicio (`after …` o una hora) | ¿Qué trabajo tiene que terminar para que se pueda comprobar? |
| Duración | Siempre `0s` |
| «Qué se comprueba» (tabla) | ¿Qué ve otra persona, sin preguntarle al autor, para decir que se alcanzó? |
| «Participan» (tabla) | ¿Quién comprueba, según el Plan? Si el Plan no lo fija, se dice |

**Lista de verificación.**
- [ ] Cada Encuentro y cada contraste del Plan está como hito, con su hora en el rótulo.
- [ ] `grep -n 'milestone' <plan>.md | grep -v ', 0s$'` no lista ninguna línea del `gantt`.
- [ ] Cada hito tiene en la tabla lo que se comprueba.
- [ ] La reserva y las tareas son barras, no hitos.

**Fuentes.** Mapa conceptual, `02-Mapa-Conceptual/mapa-simple.png`, en este repositorio. [SEBoK, *Milestone (glossary)*](https://www.sebokwiki.org/wiki/Milestone_(glossary)), versión 2.15, consultada el 2026-12-09. [mermaid, *Gantt diagrams*](https://mermaid.js.org/syntax/gantt.html), página de la versión 12.4.1, consultada el 2026-12-09. [The Scrum Guide](https://scrumguides.org/scrum-guide.html), November 2020, CC BY-SA 4.0, consultada el 2026-12-09. `Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/` (`Plan-Por-Horas-Porcion-B.md`, `Contraejemplo.md` y `SALIDA.md`), en este repositorio.

<a id="t-n7-7-2"></a>
### T-N7.7.2 Plan por horas

Marca PPS: esencial · Escenarios: E7 · Ejemplos: EJ-N7.10 (AC; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A ubicar el trabajo de la porción y sus hitos en horas acumuladas, de 0 a 60, y a dibujarlo como un `gantt` en mermaid, que cualquiera lee en el repositorio.

**Qué se necesita.** [T-N7.7.1](#t-n7-7-1): la lista de hitos de la porción.

Con un calendario, «el Encuentro 2 es el martes» sirve para todos. En esta práctica no: cada practicante organiza sus horas, y el martes uno puede llevar 30 y otro 34. Por eso el Plan no cuenta días, sino horas trabajadas por cada persona, y pone sus Encuentros cuando los tres llegan a la misma cuenta. Esta sección enseña a leer esa unidad, a dibujar con ella el plan de una porción y a comprobar que cada hito cae en su hora. Lo que deja, el `gantt` de la porción, es la base donde [T-N7.7.3](#t-n7-7-3) cuelga las dependencias y los riesgos.

#### 2. Definición

**¿En qué unidad fija el proyecto sus puntos de control?**

**Respuesta: en horas acumuladas, las que lleva trabajadas cada practicante desde su inicio, de 0 a 60 en el compromiso.**

Sirve para que tres personas con ritmos distintos compartan un mismo plan. El Plan lo dice así: «El cronograma se expresa en horas acumuladas de cada practicante, contadas desde su inicio [...]. No tiene fechas: cada practicante organiza sus horas y termina al completar las suyas, sesenta como mínimo; las fechas en que alcanza cada hito quedan en su registro de avance.» Y los Encuentros «se hacen cuando los tres alcanzaron las horas indicadas» (Plan de Trabajo, §7)<!-- etapa 6: FPT:L821-L824 -->. **Qué no es:** un calendario por fechas. «La hora 45 de B» es el momento en que B lleva 45 horas trabajadas, caiga el día que caiga. Tampoco es la duración de la práctica en semanas, que depende del ritmo de cada uno.

**¿Qué dibujo muestra, sobre esas horas, qué trabajo va antes de cuál y en qué hora cae cada punto de control?**

**Respuesta: el diagrama de Gantt: una barra por tramo de trabajo y un hito por punto de control, sobre un eje de horas.**

Sirve para ver de un vistazo dónde cae la porción y qué la precede. En este proyecto se escribe como texto, en mermaid, y el visor de Markdown lo dibuja. El Plan dibuja así su propio cronograma: es su Figura 2, en el §7. **Qué no es:** el Product Backlog, que ordena por valor lo que se va a hacer ([T-N7.5.1](#t-n7-5-1)); el `gantt` ubica en el tiempo lo que ya se eligió. Tampoco es una promesa. La Scrum Guide nombra varias formas de pronosticar el avance y advierte: «While proven useful, these do not replace the importance of empiricism.». El `gantt` es un pronóstico, y los hitos ([T-N7.7.1](#t-n7-7-1)) lo comparan con lo que de verdad pasó.

Un término de apoyo: **mermaid** es un lenguaje para escribir diagramas como texto dentro de un archivo Markdown; el visor lee el bloque y lo dibuja. El tramo entre un Encuentro y el siguiente es el **período**, que esta guía lee como Sprint en [U-N7.6](#u-n7-6).

Esta sección deja el `gantt` de la porción, con los hitos en su hora. La pregunta siguiente es qué tiene que pasar antes para que cada barra pueda empezar ([T-N7.7.3](#t-n7-7-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | El plan de la propia porción, que se arma en la tarea 4, dentro de las horas 25 a 32, y se aprueba en el Encuentro 2 | C1: igual con B y con C; el cronograma es del Plan. C3: de 0 a 60 en el compromiso |
| E1 | La porción A sigue el mismo cronograma: «dentro del incremento varía solo el reparto entre las tareas 6 y 7» (Plan de Trabajo, §7, Figura 2)<!-- etapa 6: FPT:L855-L856 --> | — |
| E2 | El ejemplo: la porción B, con lo propio entre las horas 37 y 49 | — |
| E3 | Las horas de 61 a 200, para quien sigue: los Bloques 1 y 2, con sus propios hitos (Plan de Trabajo, §7) | C3: alcance de ampliación |
| E4 | La demostración del compromiso tiene su lugar en las horas: Encuentro 3 (51) y Fase 4 (52 a 60) | — |
| E5, E6 | No aplica: la extensión opcional no está en el cronograma del Plan | — |

#### 4. Ejemplos concretos

**EJ-N7.10 (AC; ver la apertura).** Esta sección usa las secciones 1 a 3 y 7 del documento y el error 1 del contraejemplo.

Las horas del compromiso, tal como las fija el Plan (§7, tabla de la Figura 2), iguales para las tres porciones:

| Horas acumuladas | Horas | Tareas del Plan | Hito al cierre |
| --- | --- | --- | --- |
| 1–16 | 16 | 1 y 2: relevamiento, modelado y catálogo | **Encuentro 1** (16 h) |
| 17–24 | 8 | 5: entorno y armado del esqueleto | — |
| 25–32 | 8 | 3 y 4: arquitectura, informe preliminar y plan | **Encuentro 2** (32 h); primer contraste |
| 33–36 | 4 | 5: presentaciones y primer cambio en pares | 36 h: primera integración aprobada; segundo contraste |
| 37–49 | 13 | 6, 7 y 8: el incremento | 39 h: A integra el tramo; 45 h: B integra el bacheo (tercer contraste); 46–49 h: aceptación y usabilidad breve |
| 50–51 | 2 | Reserva | **Encuentro 3** (51 h) |
| 52–57 | 6 | 9: documentación, estudio e informe de traspaso | — |
| 58–60 | 3 | 10: demostración, exposición y defensa | **Encuentro 4** (60 h) |

El plan de la porción B, entero, como está en `Plan-Por-Horas-Porcion-B.md` (sección 3). Es el archivo que el lector escribe para su propia porción:

```mermaid
gantt
    dateFormat X
    axisFormat %s
    tickInterval 10second
    todayMarker off
    section Fase 1
    Tareas 1 y 2 · relevamiento, modelado y catálogo          :f1, 0, 16s
    Encuentro 1 · catálogo validado · 16 h                    :milestone, m1, after f1, 0s
    section Fase 2
    Tareas 3 y 4 · arquitectura, informe preliminar y plan    :f2, after t5a, 8s
    Encuentro 2 · diseño aprobado · primer contraste · 32 h   :milestone, m2, after f2, 0s
    section Fase 3 · común
    Tarea 5 · entorno y armado del esqueleto                  :t5a, after f1, 8s
    Tarea 5 · presentaciones y primer cambio en pares         :t5b, after f2, 4s
    Primera integración aprobada · segundo contraste · 36 h   :milestone, m25, after t5b, 0s
    section Otra porción
    A integra el tramo · 39 h de A                            :milestone, ma, 39, 0s
    section Fase 3 · porción B
    Patrón común contra la entidad de ejemplo                 :b0, after t5b, 3s
    Bacheo por capas · tareas 6 y 7                           :crit, b1, after ma, 6s
    B integra el bacheo · tercer contraste · 45 h             :milestone, mb, after b1, 0s
    Aceptación y usabilidad breve · tarea 8                   :b2, after b1, 4s
    Reserva                                                   :rs, after b2, 2s
    Encuentro 3 · compromiso demostrado · 51 h                :milestone, m3, after rs, 0s
    section Fase 4
    Tarea 9 · documentación, estudio y traspaso               :t9, after rs, 6s
    Tarea 10 · demostración, exposición y defensa             :t10, after t9, 3s
    Encuentro 4 · cierre del compromiso · 60 h                :milestone, m4, after t10, 0s
```

Las cuatro decisiones de forma, que se copian en el plan propio:
- `dateFormat X` y `axisFormat %s`. mermaid no tiene una unidad «hora acumulada»: cada hora se escribe como un segundo contado desde 0, y el eje muestra ese número. Una duración `8s` se lee «8 horas». Es la misma forma que usa la Figura 2 del Plan.
- Cada hito lleva `milestone` y dura `0s` ([T-N7.7.1](#t-n7-7-1)).
- `after` fija el inicio: la barra empieza donde termina lo que nombra. El bacheo empieza `after ma`, el hito de A; la dependencia se ve por la posición de la barra, no por una flecha, y se escribe en la tabla de dependencias ([T-N7.7.3](#t-n7-7-3)).
- `crit` marca la barra que decide el tercer contraste. La documentación de mermaid enumera las marcas válidas: «Valid tags are `active`, `done`, `crit`, and `milestone`».

La tarea 5 aparece partida en dos barras, y las tareas 3 y 4 van entre las dos: así lo dibuja el Plan, que explica que la preparación del entorno y el armado del esqueleto (la tarea 5) «comienzan antes del diseño y se completan después de él» (Figura 2)<!-- etapa 6: FPT:L852-L853 -->.

**La comprobación de las horas.** `SALIDA.md` trae un programa de Python que lee el primer `gantt`, sigue cada `after` y cada duración y escribe la hora de inicio y de fin de cada línea. No es mermaid: repite la cuenta, no el dibujo. Se copia el programa de `SALIDA.md` a un archivo, `simular.py`, y se corre desde la carpeta del ejemplo:

```bash
python3 -I - Plan-Por-Horas-Porcion-B.md < simular.py
```

El tramo de la porción B y las últimas líneas de la salida registrada (`SALIDA.md`, verificación 5, 2026-12-09, con Python 3.13.5):

```text
 36-39  barra b0   Patrón común contra la entidad de ejemplo
 39-39  hito  ma   A integra el tramo · 39 h de A
 39-45  barra b1   Bacheo por capas · tareas 6 y 7
 45-45  hito  mb   B integra el bacheo · tercer contraste · 45 h
 45-49  barra b2   Aceptación y usabilidad breve · tarea 8
 49-51  barra rs   Reserva
 51-51  hito  m3   Encuentro 3 · compromiso demostrado · 51 h
…
  mb   cae a las 45, el rótulo dice 45: bien
  m3   cae a las 51, el rótulo dice 51: bien
  m4   cae a las 60, el rótulo dice 60: bien
hitos fuera de su hora: 0; m4 a las 60: sí
suma de las barras que no son de otra porción ni se solapan (f1,t5a,f2,t5b,b0,b1,b2,rs,t9,t10): 60
```

Los hitos caen donde el Plan los pone (45 y 51), cada uno en la hora de su rótulo, y las barras suman 60 horas. Con el bacheo mal encadenado (`after t5b`, barras solapadas), la suma sigue dando 60, pero el programa marca tres hitos fuera de su hora (`SALIDA.md`, verificación 5b).

**La falla provocada.** El contraejemplo arma el mismo plan con fechas. Esta orden muestra la unidad de cada archivo:

```bash
grep -n 'dateFormat\|axisFormat' Plan-Por-Horas-Porcion-B.md Contraejemplo.md
```

En la salida registrada (`SALIDA.md`, verificación 2), el plan dice `dateFormat X` y `axisFormat %s` en sus dos `gantt`, y el contraejemplo, en su línea 7, `dateFormat YYYY-MM-DD`: un calendario. Es el error 1 del contraejemplo.

**Cómo se arma el de otra porción** (sección 7 del documento; cada paso dice qué parte del documento se toca):
1. Copiar entero el `gantt` de la sección 3: las fases comunes y los Encuentros son iguales para las tres porciones.
2. Cambiar la sección «Porción B» por la propia, sólo entre las horas 37 y 49 (13 horas), según el orden de integración del Plan (Anexo D.2).
3. En «Otra porción», poner el hito ajeno del que depende la porción, con su hora, y hacer que la barra que lo espera empiece `after` ese hito.
4. Escribir sus dependencias y sus riesgos en las dos tablas de la sección 5 ([T-N7.7.3](#t-n7-7-3)).
5. Al cerrar cada sesión, redibujar con `done` y `active`, sin mover los hitos, y escribir el registro de avance ([T-N7.7.3](#t-n7-7-3)).

Al terminar, en la salida de la comprobación de las horas, cada hito tiene que quedar en la hora de su rótulo («· NN h») y el Encuentro 4, `m4`, en la 60. El programa lo dice en la línea «hitos fuera de su hora». La última línea, la suma, está hecha para los nombres de la porción B (`f1` … `t10`): en el plan de otra porción no sirve de prueba, y con otros nombres el programa no la calcula.

#### 5. Preguntas guía

- B lleva 32 horas y A lleva 28. ¿Ya se puede hacer el Encuentro 2?
  *Pista:* la segunda cita del Plan en el primer bloque de la parte 2.
- ¿Qué se pierde si el plan se pasa a fechas?
  *Pista:* el «qué no es» del primer bloque de la parte 2 y el error 1 del contraejemplo, en la parte 4.
- En el `gantt`, las tareas 3 y 4 aparecen en la Fase 2 pero después del primer tramo de la tarea 5, que es de la Fase 3. ¿Qué línea del bloque lo ordena así, y por qué?
  *Pista:* el inicio de la línea `f2` y el párrafo sobre la tarea 5 debajo de las cuatro decisiones de forma.
- ¿Cuándo no aplica? Cuando el trabajo es de una sola persona y no tiene puntos de control con otras: el plan de una sesión es el registro de avance. Tampoco reemplaza la lista priorizada: si cambia el orden de valor, primero se cambia el backlog ([T-N7.5.1](#t-n7-5-1)) y después se redibuja.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `dateFormat YYYY-MM-DD` y barras de `4d` | `dateFormat X`, barras en `s` que se leen como horas, eje de 0 a 60 |
| Se olvidó la reserva, y el Encuentro 3 queda a las 49 | En la comprobación de la parte 4, cada hito queda en la hora de su rótulo y `m4` en la 60 |
| La porción propia dibujada sola, sin las fases comunes | Las fases comunes y los cuatro Encuentros, más lo propio entre las horas 37 y 49 |

**Antipatrones.** Poner fechas «para que se entienda»; inventar horas que el Plan no da en lugar de deducirlas del orden de integración; dibujar en el `gantt` cosas que no son trabajo ni hitos (un riesgo, una espera: [T-N7.7.3](#t-n7-7-3)); tomar el dibujo como compromiso y no como pronóstico.

**Puntos clave.**
- La unidad del plan es la hora acumulada de cada practicante, no la fecha.
- Los Encuentros se hacen cuando los tres alcanzaron las horas.
- El `gantt` en mermaid: barras con duración en `s`, hitos de `0s`, inicios con `after`.
- Las fases comunes son iguales para las tres porciones; lo propio está entre las horas 37 y 49.

#### 7. Anexo

Plantilla comentada de la cabecera y de una barra del `gantt`:

```text
gantt
    dateFormat X
    axisFormat %s
    tickInterval 10second
    todayMarker off
    section <fase o porción>
    <trabajo · tarea n del Plan> :<nombre>, <hora de inicio o after <nombre>>, <horas>s
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `dateFormat X` | ¿La unidad es la hora acumulada? Cada hora se escribe como un segundo desde 0 |
| `axisFormat %s` | ¿El eje muestra el número de hora, de 0 a 60? |
| `tickInterval 10second` | ¿Cada cuántas horas va una marca del eje? (10) |
| `todayMarker off` | ¿Se apaga la línea de «hoy», que no tiene sentido sin fechas? La documentación de mermaid: «To hide the marker, set `todayMarker` to `off`» |
| `section` | ¿A qué fase del Plan o a qué porción pertenece la barra? |
| Rótulo | ¿Qué trabajo es y de qué tarea del Plan? |
| Nombre | ¿Cómo lo nombra la barra que viene después? |
| Inicio | ¿Empieza en una hora fija o cuando termina otra cosa (`after`)? |
| Duración | ¿Cuántas horas, según el Plan o deducidas de él? |

**Lista de verificación.**
- [ ] `dateFormat X` y `axisFormat %s`; ninguna fecha en el bloque.
- [ ] Los cuatro Encuentros en 16, 32, 51 y 60, con la hora en el rótulo.
- [ ] En la comprobación de las horas de la parte 4, cada hito queda en la hora de su rótulo y el Encuentro 4 en la 60.
- [ ] Lo propio de la porción ocupa las horas 37 a 49.
- [ ] El visor dibuja el eje de 0 a 60. La tabla de formatos del eje de la documentación de mermaid no lista `%s`, aunque uno de sus ejemplos lo usa: si el eje no muestra esos números, se anota la versión de mermaid del visor.

**Fuentes.** mermaid, *Gantt diagrams*: ver las fuentes de [T-N7.7.1](#t-n7-7-1). [The Scrum Guide](https://scrumguides.org/scrum-guide.html), November 2020, CC BY-SA 4.0, consultada el 2026-12-09. `Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/` (`Plan-Por-Horas-Porcion-B.md`, secciones 1 a 3 y 7; `Contraejemplo.md`; `SALIDA.md`, verificaciones 2, 5 y 5b), en este repositorio.

<a id="t-n7-7-3"></a>
### T-N7.7.3 Dependencias y riesgos

Marca PPS: esencial · Escenarios: E7 · Ejemplos: EJ-N7.10 (AC; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir lo que tu porción necesita de otra antes de avanzar (las dependencias) y lo que podría impedirle cumplir (los riesgos), cada riesgo con su mitigación y el hito donde se mira. Y a seguir el plan sesión por sesión, con el registro de avance.

**Qué se necesita.** [T-N7.7.1](#t-n7-7-1) y [T-N7.7.2](#t-n7-7-2): el `gantt` de la porción, con sus hitos.

La pregunta de esta sección, «¿Qué tiene que pasar antes para que mi porción avance, y qué podría impedirlo?», tiene dos respuestas distintas. Lo que tiene que pasar antes es una dependencia: un resultado de otro que una barra espera. Lo que podría impedirlo es un riesgo: algo que puede pasar o no. Ninguna de las dos cosas se ejecuta: se declaran al armar el plan y se vigilan en los hitos. La tarea 4 del Plan las pide por escrito: fijar «el orden de integración entre porciones» e «Identificar los riesgos técnicos y operativos y su mitigación» (Plan de Trabajo, §4)<!-- etapa 6: FPT:L619-L622 -->. Esta sección deja las dos tablas y el plan redibujado con lo que pasó.

#### 2. Definición

**¿Qué tiene que pasar antes, fuera de mi propio trabajo, para que una barra de mi porción pueda empezar?**

**Respuesta: una dependencia, el resultado de otro que una barra espera; en el `gantt`, la barra empieza `after` el hito de quien lo entrega.**

Sirve para que la espera se vea antes de que ocurra. El Plan las resuelve con un orden: «Entre porciones hay dependencias, que el plan resuelve por orden de integración» (Plan de Trabajo, Anexo D.2)<!-- etapa 6: FPT:L1868 -->. En mermaid, una barra con `after` empieza cuando termina lo que nombra: «the start date of the task will be set according to the latest end date of any referenced task» (mermaid, *Gantt diagrams*; ver [T-N7.7.1](#t-n7-7-1)). Si el tramo de A se atrasa, la barra del bacheo se corre sola. **Qué no es:** una barra de espera. Esperar no es trabajo: mientras tanto se hace «trabajo sin dependencia» (Plan de Trabajo, Anexo F)<!-- etapa 6: FPT:L2077 -->, que para la porción B es «el patrón común contra la entidad de ejemplo del esqueleto» (Anexo D.2)<!-- etapa 6: FPT:L1870-L1871 -->. El patrón común es la base de los elementos del inventario, «que permite sumar los demás tipos sin rediseñar» (Plan de Trabajo, §2.3)<!-- etapa 6: FPT:L284-L285 -->, y la entidad de ejemplo es la que usa el esqueleto mientras no existe el tramo ([Marco de referencia, §5](#mr-incrementos)<!-- etapa 6 -->). Tampoco es la regla de dependencia entre capas de la guía 1 ([T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->), que dice qué código puede usar a cuál: aquí se habla de qué resultado espera a cuál.

**¿Qué puede pasar, sin que sea seguro, que deje a la porción sin cumplir su plan?**

**Respuesta: un riesgo, un evento posible con su probabilidad y su consecuencia, que se declara con su mitigación y se vigila en un hito.**

Sirve para decidir de antemano qué se hace si ocurre, en vez de improvisarlo. El glosario de SEBoK, en la definición que toma de la *Risk Management Guide for DoD Acquisition* (DAU, 2003), dice: «Risk is a measure of the potential inability to achieve overall program objectives», y la arma con dos componentes: la probabilidad de no alcanzar un resultado y «The consequences (or impact) of failing to achieve that outcome» ([SEBoK, *Risk (glossary)*](https://www.sebokwiki.org/wiki/Risk_(glossary))). El Plan escribe cada riesgo con tres columnas, «Riesgo», «Efecto» y «Mitigación» (Anexo F). La **mitigación** es lo que se hace antes para que el riesgo sea menos probable o cueste menos si ocurre; es un término de apoyo. **Qué no es:** un problema que ya pasó. Cuando ocurre, el riesgo pasa a ser un atraso: se anota en el registro de avance y se trata en el contraste ([T-N7.7.1](#t-n7-7-1)). Tampoco es una tarea: no se ejecuta, y por eso no tiene barra.

Esta sección deja dos tablas, las dependencias y los riesgos, y el plan redibujado al cierre de una sesión. Las usa el seguimiento de cada sesión, que [T-N7.6.4](#t-n7-6-4) lee como Daily Scrum.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | Declarar las dependencias y los riesgos de la propia porción en la tarea 4, y vigilarlos en los hitos | C1: igual con B y con C; el orden de integración y los riesgos son del Plan |
| E1 | La porción A es de la que dependen las otras dos: el tramo integrado a sus 39 horas. Si A deja la práctica antes de integrarlo, los tutores «asignan a B o a C la entidad tramo con alta y consulta mínimas» (Anexo F)<!-- etapa 6: FPT:L2079 --> | — |
| E2 | La porción B espera el tramo de A, y la C espera el bacheo de B para extender el registro de autor | — |
| E3 | En el Bloque 1, «las porciones A y B integran la geometría del tramo y de los elementos», y después C trabaja con QGIS sobre esa geometría (Anexo D.2)<!-- etapa 6: FPT:L1875-L1878 --> | C3: alcance de ampliación |
| E4 | Aunque un contraste no se sostenga, el levantado del sistema con contenedores desde cero no se traslada al Bloque 1 (Anexo D.4) | — |
| E5, E6 | No aplica: la extensión opcional no tiene orden de integración ni riesgos en el Plan | — |

#### 4. Ejemplos concretos

**EJ-N7.10 (AC; ver la apertura).** Esta sección usa las secciones 5 y 6 del documento y el error 3 del contraejemplo.

**Lo que tiene que pasar antes para que la porción B avance:**

| Id | Qué tiene que pasar antes | De quién | Hora | Qué hace B mientras tanto |
| --- | --- | --- | --- | --- |
| D-1 | El catálogo validado, con los valores de tipo y de estado del bacheo | Los tres, con el tutor de la entidad | Encuentro 1, 16 h | Nada: es el cierre de una fase común |
| D-2 | El diseño y el diccionario aprobados, con los campos del bacheo | Los tres | Encuentro 2, 32 h | Nada: ídem |
| D-3 | El esqueleto integrado, sobre el que se construye todo caso de uso | Los tres, cada uno su parte | 36 h | Nada: ídem |
| D-4 | El tramo integrado en el modelo y en la base: un bacheo se registra sobre un tramo que ya existe (E2 usa la fila que deja E1) | Porción A | 39 h de A | El patrón común contra la entidad de ejemplo del esqueleto (Plan, Anexo D.2) |

**Quién espera a la porción B:** la porción C, que aplica el registro de autor sobre la entidad de ejemplo y el tramo, «y lo extiende al elemento cuando B lo integra» (Plan de Trabajo, Anexo D.2)<!-- etapa 6: FPT:L1872-L1874 -->; y los tres en el Encuentro 3, que demuestra el compromiso entero. Un atraso de B frena a C y puede demorar el Encuentro 3.

**Lo que podría impedirlo.** Los riesgos del Anexo F que tocan a la porción B, cada uno con el hito donde se mira:

| Id | Riesgo (Plan, Anexo F) | Efecto en la porción B | Se mira en | Mitigación (Plan, Anexos F y D.4) |
| --- | --- | --- | --- | --- |
| R-1 | «Ritmos distintos entre practicantes, sin calendario ni fecha de cierre» | El tramo de A llega después de las 39 h de B y el bacheo espera | 39 h (D-4) | Orden de integración anunciado en el canal del equipo; «trabajo sin dependencia para quien llega antes» |
| R-2 | «El avance real es menor que el estimado» | El bacheo no está integrado a las 45 h | 32, 36 y 45 h | Primero la reserva de la porción atrasada; si no alcanza, pasa al Bloque 1, en este orden: la modificación del bacheo (B), la modificación del tramo (A) y la prueba de usabilidad |
| R-3 | «Conflictos al integrar el trabajo de tres personas» | Horas perdidas al integrar el bacheo | 45 h | Ramas cortas, revisión por pares, un integrador por turno para los cambios de estructura de la base |
| R-4 | «El bacheo o daño de pavimento arrastra trabajo de la evaluación del estado» | Horas del compromiso gastadas en lo que es de una etapa posterior | 45 h | El bacheo se registra como elemento de inventario, sin calcular el índice de estado |
| R-5 | «Falta de tiempo para el cierre» | Documentación incompleta en el Encuentro 4 | 51 h | Fase 4 en las horas 52 a 60 para todos; documentación continua, que pide la definición de terminado |

Las ramas cortas de R-3 son las del complemento de entorno ([U-N6.1](#u-n6-1)<!-- etapa 6 -->).

**El seguimiento a las 41 horas (ILUSTRATIVO: inventado para mostrar cómo se vigila el plan).** B lleva 41 horas. El tramo de A no estaba integrado a las 39 horas de B (R-1 ocurrió), y B siguió una hora más con el patrón común; A lo integró y lo anunció en el canal, y B empezó el bacheo a su hora 40. El plan se redibuja con lo hecho (`done`) y lo que está en curso (`active`). Los hitos no se mueven: el tercer contraste sigue a las 45 horas, y ahora la barra del bacheo termina después de él.

```mermaid
gantt
    dateFormat X
    axisFormat %s
    tickInterval 10second
    todayMarker off
    section Hecho
    Tareas 1 a 5 · hasta la primera integración               :done, h1, 0, 36s
    Primera integración aprobada · 36 h                       :milestone, m25, 36, 0s
    Patrón común contra la entidad de ejemplo                 :done, b0, 36, 4s
    section Otra porción
    A integra el tramo · llegó a la hora 40 de B              :milestone, ma, 40, 0s
    section Porción B
    Bacheo por capas · tareas 6 y 7                           :crit, active, b1, 40, 6s
    Tercer contraste · 45 h                                   :milestone, mb, 45, 0s
    Aceptación y usabilidad breve · tarea 8                   :b2, after b1, 4s
    Reserva · queda 1 h                                       :rs, after b2, 1s
    Encuentro 3 · 51 h                                        :milestone, m3, 51, 0s
```

El registro de avance al cierre de la sesión, con la forma que pide el Plan para el cierre de cada sesión, «qué hizo, qué quedó pendiente y qué necesita de otro» (Anexo D.1)<!-- etapa 6: FPT:L1730-L1731 -->:

> **Hora 41 · porción B.** Hecho: el patrón común contra la entidad de ejemplo (horas 37 a 40, una más que lo previsto, porque el tramo de A llegó a mi hora 40); el bacheo en el dominio y en la aplicación, con sus pruebas unitarias en verde. Pendiente: la persistencia y la prueba de integración contra la base; después, la API. Riesgo R-1 ocurrido: 1 hora. Si el contraste de las 45 h no se sostiene, propongo usar 1 hora de la reserva. Necesito de otro: que A confirme el nombre de la clave del tramo que usa el bacheo; a C le aviso que el bacheo se integra a mi hora 46, no a la 45.

El hito de A está en el eje de B. El Plan fija ese hito en las horas de A: «Al empezar el incremento del compromiso (sus horas 37 a 39), la porción A integra el tramo» (Anexo D.2)<!-- etapa 6: FPT:L1870 -->; ponerlo en la hora 39 de B supone que los dos van al mismo ritmo, y R-1 es justo el riesgo de que no. Por eso el seguimiento lo vuelve a ubicar con lo que pasó.

**La falla provocada.** El contraejemplo dibuja el riesgo como una barra de dos días en la que el bacheo espera. Esta orden busca barras cuyo rótulo empiece con «Riesgo» o «Dependencia»:

```bash
grep -nE '^ +(Riesgo|Dependencia)[^:]*:' Plan-Por-Horas-Porcion-B.md
grep -nE '^ +(Riesgo|Dependencia)[^:]*:' Contraejemplo.md
```

Salida registrada (`SALIDA.md`, verificación 4, 2026-12-09): la primera no encuentra nada y sale con código 1; la segunda imprime

```text
14:    Riesgo · el tramo de A llega tarde            :r1, after m2, 2d
```

#### 5. Preguntas guía

- Sos B y llevás 41 horas. ¿Qué hora acumulada fija tu próximo contraste?
  *Pista:* la tabla de hitos de [T-N7.7.1](#t-n7-7-1), parte 4, y el `gantt` del seguimiento.
- ¿A quién frena tu atraso, y dónde se lo decís?
  *Pista:* «Quién espera a la porción B» y la última frase del registro de avance, en la parte 4.
- El tramo de A llegó a tu hora 40. ¿Eso es una dependencia, un riesgo, o las dos cosas? ¿Dónde queda escrito cada una?
  *Pista:* los dos bloques de la parte 2, la fila D-4 y la fila R-1.
- ¿Por qué el contraejemplo está mal si «la espera por el tramo» es real?
  *Pista:* el «qué no es» del primer bloque de la parte 2, y la línea de `b1` en el `gantt` de [T-N7.7.2](#t-n7-7-2).
- ¿Cuándo no aplica? A lo que no espera a nadie ni puede fallar por algo de afuera: una barra que sólo sigue a otra de la misma porción no lleva fila de dependencia. Las filas D-1 a D-3 sí se escriben, porque cierran fases comunes, aunque B no pueda hacer otra cosa mientras tanto.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Una barra «Riesgo · el tramo llega tarde», de `2d` | R-1 en la tabla, con efecto, mitigación y «se mira a las 39 h»; en el `gantt`, sólo el `after ma` |
| «Riesgo: no llegar» | «El avance real es menor que el estimado»: efecto, hito donde se mira y qué se hace |
| «Dependemos de A» | D-4: qué entrega A, a qué hora, y qué hace B mientras tanto |
| Al atrasarse, se corre el contraste de las 45 a las 46 | El contraste queda a las 45; el registro de avance dice el atraso y avisa a C |

**Antipatrones.** Dibujar la espera o el riesgo como trabajo; una tabla de riesgos sin el hito donde se mira cada uno; riesgos genéricos que sirven para cualquier proyecto; declarar una dependencia sin decir qué se hace mientras tanto; no avisarle a quien espera.

**Puntos clave.**
- Dependencia: lo que otro entrega antes; en el `gantt`, la barra que la espera empieza `after` el hito ajeno, y se escribe en una tabla.
- Riesgo: lo que puede pasar; se declara con su efecto y su mitigación, y se mira en un hito.
- Ninguna de las dos tiene barra: no son trabajo.
- Al cerrar cada sesión se redibuja con `done` y `active`, sin mover los hitos, y se escribe el registro de avance.

#### 7. Anexo

Plantilla comentada de las dos tablas.

**Dependencias:** `| Id | Qué tiene que pasar antes | De quién | Hora | Qué hace la porción mientras tanto |`

| Campo | Pregunta que lo completa |
| --- | --- |
| Qué tiene que pasar antes | ¿Qué resultado necesita mi barra, dicho como algo que se comprueba? |
| De quién | ¿Qué porción, o quiénes, lo entregan? |
| Hora | ¿En qué hito, y en las horas de quién? |
| Qué hace la porción mientras tanto | ¿Qué trabajo sin dependencia hago si llega tarde? |

**Riesgos:** `| Id | Riesgo | Efecto en la porción | Se mira en | Mitigación |`

| Campo | Pregunta que lo completa |
| --- | --- |
| Riesgo | ¿Qué puede pasar, que hoy no es seguro? Si ya pasó, no es un riesgo: va al registro |
| Efecto en la porción | ¿Qué le pasa a mi plan si ocurre? |
| Se mira en | ¿En qué hito me entero a tiempo? |
| Mitigación | ¿Qué se hace antes, o qué se hace si ocurre, según el Plan? |

**Lista de verificación.**
- [ ] Cada `after` hacia otra porción tiene su fila en la tabla de dependencias.
- [ ] Cada riesgo tiene efecto, mitigación y un hito donde se mira.
- [ ] `grep -nE '^ +(Riesgo|Dependencia)[^:]*:' <plan>.md` no encuentra nada.
- [ ] Al cerrar la sesión, el plan está redibujado con `done` y `active`, los hitos en su hora, y el registro de avance dice lo hecho, lo pendiente y lo que necesita de otro (punto 6 de la definición de terminado, [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->).

**Fuentes.** mermaid, *Gantt diagrams*: ver las fuentes de [T-N7.7.1](#t-n7-7-1). [SEBoK, *Risk (glossary)*](https://www.sebokwiki.org/wiki/Risk_(glossary)), versión 2.15, consultada el 2026-12-09. `Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/` (`Plan-Por-Horas-Porcion-B.md`, secciones 5 y 6; `Contraejemplo.md`; `SALIDA.md`, verificación 4), en este repositorio.
