<a id="u-n7-4"></a>
## U-N7.4 De la historia a la tarea técnica

Marca PPS: esencial (tarea 6 del Plan de Trabajo de la PPS)<!-- etapa 6: ART:L987; PC:L342; FPT:L674-L677 -->

**Qué es.** Una historia dice qué quiere hacer un usuario y cómo se sabe que lo logró, pero no dice qué hay que construir. Este capítulo enseña el paso que falta antes de escribir código: partir una historia del caso en tareas técnicas, una por capa, que una sola persona hace en el orden que pide la definición de terminado, y que juntas forman una porción vertical, una funcionalidad que atraviesa todas las capas y termina en algo que se puede mostrar. Es lo que pide la tarea 6 del Plan de Trabajo de la PPS: «Implementar cada caso de uso en todas las capas», con la operación «expuesta y probada antes de construir la pantalla». Qué va dentro de cada capa no se enseña aquí: es de la guía 1, [U-N1.2](#u-n1-2)<!-- etapa 6 -->.

**Para quién.** El practicante (perfiles A, B y C del Plan, [Marco de referencia, §4](#mr-actores)<!-- etapa 6 -->) que tiene una historia aprobada y tiene que decir qué trabajo pide antes de abrir el editor. Sirve en dos escenarios del marco ([§2](#mr-escenarios)<!-- etapa 6 -->): E7, del problema a las tareas del equipo, y E1, el alta de un tramo con su superficie, que es la historia del ejemplo. Es también la entrada de una consulta frecuente, «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?»: la primera mitad de la respuesta, qué tareas pide la historia, está aquí; la segunda, qué clases, en la guía 1, [T-N1.9.3](#t-n1-9-3)<!-- etapa 6 --> y [T-N1.9.4](#t-n1-9-4)<!-- etapa 6 -->.

**Qué deja.** Partir una historia del caso en su lista de tareas por capa: cada tarea cuelga de la historia, dice qué criterio sirve y cuándo está hecha; la pantalla va después de la API probada, y el trabajo técnico sin historia va aparte. Se comprueba con los puntos 2 y 3 de la definición de terminado del Plan: cada tarea dice qué prueba la cierra, y el orden de la lista es el que esos dos puntos piden<!-- etapa 6: ART:L987, «DoD 2 y 3»; PA:L239 -->. La lista se revisa ante un compañero con la lista de verificación V1 a V8 de EJ-N7.9.

**Qué hay que saber antes.**
- [U-N7.3](#u-n7-3) (esta guía, «Épicas, descubrimiento e historias»): qué es una historia y un criterio «dado, cuando, entonces». Aquí la historia ya está escrita: es HC-2, del caso de estudio.
- Las capas, de la guía 1, [U-N1.2](#u-n1-2)<!-- etapa 6 --> ([T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->). Se puede leer en paralelo: este capítulo sólo usa sus nombres y no pide C#.
- La definición de terminado la enseña la guía 2, [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->. Quien sigue la ruta de la PPS lee este capítulo antes que la guía 2: le alcanzan los puntos 2 y 3, que aquí van citados textuales, y la línea del capítulo 0, «Cómo leer esta guía».
- Del marco de referencia: los contextos C1 a C5 ([§3](#mr-contextos)<!-- etapa 6 -->); las etapas del caso I0 a I7, de las que este capítulo nombra I2 e I4 ([§5](#mr-incrementos)<!-- etapa 6 -->); y «tarea n del Plan», «período», «porción» y los Bloques 1 y 2, como los define el glosario del caso ([§9](#mr-glosario)<!-- etapa 6 -->).

**Ejemplo base: EJ-N7.9 (AC).** Lo usan las tres secciones, cada una con una parte de su documento.
- *Qué demuestra:* la historia HC-2 bajada a tareas por capa, con el análisis funcional y técnico en paralelo, cinco tareas por capa (dominio, aplicación, infraestructura, API y panel), tres tareas de cierre, el trabajo técnico sin historia aparte y el contraejemplo de repartir las capas entre personas.
- *Precondiciones:* el caso de estudio, `01-Marco-De-Referencia/Caso-De-Estudio.md` (HC-2 en §3.2, el diccionario del tramo en §4.3), y [U-N7.3](#u-n7-3). Los datos son los del conjunto de ejemplo del caso, ILUSTRATIVO.
- *Resultado esperado:* una lista de tareas revisada con V1 a V8: cada criterio de HC-2 servido por una tarea por lo menos, la pantalla después de la API probada y el trabajo técnico sin historia aparte.
- *Dónde:* `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/`, con `README.md`, `TAREAS-HC-2.md` (el documento) y `SALIDA.md`. Es un documento, no código: `SALIDA.md` no registra una ejecución, sino la verificación del documento contra su lista, con órdenes de texto (`grep`, `cut`, `awk`), con fecha y con quién la hizo.

**Temas.** [T-N7.4.1 Análisis funcional y técnico](#t-n7-4-1) · [T-N7.4.2 Tarea técnica](#t-n7-4-2) · [T-N7.4.3 Porción vertical](#t-n7-4-3)

<a id="t-n7-4-1"></a>
### T-N7.4.1 Análisis funcional y técnico

Marca PPS: esencial · Escenarios: E7, E1 · Ejemplos: EJ-N7.9 (AC, ver la apertura: secciones 1 y 2 de `TAREAS-HC-2.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer una historia con dos preguntas a la vez: qué tiene que pasar y qué hace falta para que pase. Y a separar el trabajo que ninguna historia pide pero todas necesitan.

**Qué se necesita.** Una historia con sus criterios (HC-2) y el diccionario de datos del caso.

Mientras alguien escribe una historia con el usuario, otra mirada ya pregunta cómo se va a construir. El mapa-simple de esta guía (EJ-N7.1) lo dice en un recuadro: «Porque el análisis funcional y técnico ocurren **en paralelo**», y pone al arquitecto pensando, mientras el analista habla con el usuario: «¿Necesitamos autenticación? ¿Necesitamos una API? ¿Hace falta una cola? ¿Hace falta cache? ¿Hay requisitos de seguridad?». Las dos miradas producen trabajo. La funcional produce historias y criterios; la técnica, respuestas que cambian las tareas de cada historia y trabajo que no es de ninguna historia. Esta sección enseña a dejar escritas las dos, para que la siguiente, [T-N7.4.2](#t-n7-4-2), parta la historia en tareas sin descubrir a mitad de camino que faltaba algo.

#### 2. Definición

Dos términos de apoyo. El **análisis funcional** mira lo que el usuario ve y pide: los criterios de la historia, los datos y sus reglas, y qué responde el sistema ante un error. El **análisis técnico** mira lo que hace falta para que eso pase: dónde se comprueba cada dato, qué hay que preguntar afuera y qué tiene que existir antes.

**¿Qué análisis corre mientras se escriben las historias?**

**Respuesta: el análisis técnico, que corre en paralelo con el funcional y pregunta qué hace falta construir para que la historia se cumpla.**

Resuelve dos problemas: escribir historias que después no se pueden construir como están, y descubrir en la pantalla una pregunta que había que responder en la base. Una respuesta técnica puede volver a la historia: si la ruta de un tramo tiene que existir, alguien tiene que decir qué pasa cuando no existe, y eso es un criterio más (HC-2.6 en el ejemplo). El mapa-simple pone las dos miradas lado a lado, unidas por la frase «ocurren en paralelo» (EJ-N7.1). **Qué no es:** una fase posterior. No se espera a tener todas las historias aprobadas para empezar a pensar cómo construirlas: ese orden, todo el análisis primero y todo el diseño después, es el de la forma de trabajo que intenta definir todo al inicio, la que contrasta [T-N7.1.3](#t-n7-1-3). Tampoco es elegir tecnologías: «usar .NET y PostgreSQL» no responde ninguna pregunta de la historia; la plataforma la fija el Plan, y la guía 1 la justifica.

**¿De dónde sale el trabajo que el sistema necesita y que ningún usuario pide?**

**Respuesta: del análisis técnico, como trabajo técnico sin historia: trabajo sin valor directo para el usuario, pero necesario para el proyecto.**

Resuelve dónde anotar lo que todas las historias necesitan y ninguna nombra: el esqueleto con sus capas, la base en contenedor. Va al backlog por su cuenta, y las historias que lo necesitan declaran que dependen de él. El mapa-simple lo dibuja como «Trabajo Técnico» que sale del «Análisis Técnico», y cierra el recuadro con «Los dos generan trabajo que termina en el Product Backlog» (EJ-N7.1). Jira, una herramienta para seguir el trabajo de un equipo, lo llama *Task*: «Trabajo que no tiene valor directo para el usuario final pero es necesario para el proyecto — infraestructura, configuración, spikes técnicos» (guía de organización de proyecto en Jira de Lab-Documentos, en adelante `OJ`, línea 70). `OJ` la rotula «Task (Tarea técnica)»; en esta guía, «tarea técnica» es otra cosa: la parte de una historia, la *Sub-task* de `OJ` ([T-N7.4.2](#t-n7-4-2)). **Qué no es:** una tarea de una historia. Si el esqueleto entra como primera tarea de HC-2, HC-2 carga con trabajo que también necesitan las demás historias, y su tamaño miente. La diferencia entre las dos clases de tarea es el centro de [T-N7.4.2](#t-n7-4-2).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las preguntas técnicas de HC-2: dónde se valida cada dato del tramo y cómo sabe el alta que la ruta existe | C4: la superficie es un valor del catálogo; el análisis técnico dice dónde se comprueba: en el contrato de la API, en el dominio y en la base |
| E2 | El mismo análisis para HC-5, el alta de un bacheo: el paso 4 del `README.md` de EJ-N7.9 lo propone como ejercicio | El bacheo necesita un tramo que exista: es una dependencia, no una tarea ([T-N7.7.3](#t-n7-7-3)) |
| E3, E5, E6 | No aplica: la guía 3 no usa E3 ([Marco de referencia, §8](#mr-lectura)<!-- etapa 6 -->), y E5 y E6 son de la extensión opcional, fuera del compromiso | — |
| E4 | Levantar el sistema desde cero aparece dos veces: como trabajo técnico sin historia (la base en contenedor, TT-2) y como tarea de cierre de cada historia ([T-N7.4.2](#t-n7-4-2)) | — |
| E7 | Es el escenario propio: del problema a las tareas, antes de escribir código | C3: en el compromiso, el Plan reparte el esqueleto por referente en su tarea 5; es trabajo técnico sin historia |

En C1 hay diferencia. En la línea B (este método), el análisis técnico queda escrito en la lista de tareas de cada historia y en los ítems de trabajo técnico sin historia; en la línea C, sus preguntas se responden dentro del ciclo de especificación. Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.9 (AC, ver la apertura): la historia y el análisis.** Usa las secciones 1 y 2 de `TAREAS-HC-2.md`. Precondiciones: HC-2 y el diccionario del tramo, en el caso de estudio. Resultado esperado: los seis criterios numerados, las preguntas técnicas con su respuesta y el trabajo técnico sin historia en su propia tabla. El paso a reproducir es el 1 del `README.md` del ejemplo: «Leé HC-2 y sus seis criterios en `TAREAS-HC-2.md`, sección 1». Antes de leer la sección 2, escribí vos las preguntas técnicas que te hace HC-2 y comparalas después.

Las dos secciones, como están en `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/TAREAS-HC-2.md`, sin el texto de HC-2, que es el del [Caso de estudio, §3.2](#cde-historias)<!-- etapa 6 --> sin cambios:

~~~markdown
## 1. La historia

[…]

Sus seis criterios, numerados en el orden del caso (la numeración es de este ejemplo):

| Id | Criterio (resumido; el texto completo está en el caso) |
| --- | --- |
| HC-2.1 | La ruta `RN9999` existe y `RN99990040` no está usado: el alta, pavimentado, de 20 a 31,5 km, queda registrada y se puede consultar |
| HC-2.2 | `RN99990040` ya existe: el alta se rechaza y dice que el código ya existe |
| HC-2.3 | Un código que no respeta el formato, como `RX12`: se rechaza y dice cuál es el formato esperado |
| HC-2.4 | Una progresiva de destino igual o menor que la de origen: se rechaza |
| HC-2.5 | Un pedido al que le falta un dato, o con una superficie fuera del catálogo: se rechaza sin guardar nada |
| HC-2.6 | Un código cuya ruta no existe, como `RN12340010`: se rechaza como una regla más del alta, igual que el código repetido |

Los datos son los del conjunto de ejemplo del caso (ILUSTRATIVO).

## 2. El análisis que corre en paralelo

Mientras se escribe la historia, dos análisis la miran a la vez (T-N7.4.1). Ninguno espera al otro.

**Análisis funcional: qué tiene que pasar.** Sale de la historia y de las piezas del caso:
- los seis criterios de arriba;
- el diccionario del tramo (código de 10 caracteres, cuya ruta son los 6 primeros; superficie del catálogo; progresivas con precisión 9,3; destino mayor que origen) y su columna «Dónde se valida»;
- la regla del caso para las respuestas: una regla del alta responde 422, y la forma del pedido, 400.

**Análisis técnico: qué hace falta para que pase.** Preguntas que responde el equipo, con lo que ya fija el caso:

| Pregunta técnica | Respuesta (del caso o de la guía 1) |
| --- | --- |
| ¿Dónde se comprueba cada dato? | En la columna «Dónde se valida» del diccionario: el formato del código, en el dominio; que no se repita y que la ruta exista, en el caso de uso; la base repite las dos como segunda defensa |
| ¿Cómo sabe el caso de uso que la ruta existe sin nombrar la base? | Pregunta por un puerto de la capa de aplicación (U-N1.5, T-N1.5.1; EJ-N1.13) |
| ¿Hay algo que construir antes y que no pide ninguna historia? | Sí: el esqueleto con sus capas y sus proyectos de prueba, y la base en contenedor. Es **trabajo técnico sin historia** (abajo) |

**Trabajo técnico sin historia** (en Jira, una «Task»: trabajo sin valor directo para el usuario, pero necesario para el proyecto). No son tareas de HC-2: van al backlog por su cuenta, y HC-2 depende de ellas.

| Id | Trabajo | Por qué no es de HC-2 | Dónde lo enseña la guía |
| --- | --- | --- | --- |
| TT-1 | El esqueleto: un proyecto por capa, sus proyectos de prueba y la regla de dependencia | Lo usan todas las historias. El Plan lo reparte por referente en la tarea 5 | Guía 1, T-N1.2.1 (EJ-N1.11) |
| TT-2 | La base PostgreSQL con PostGIS en contenedor, con su preparación versionada | Igual: es de todo el sistema | Complemento de entorno, U-N6.2; la primera migración del caso, guía 1, U-N2.1 (EJ-N2.7, segunda parte) |

HC-2 también depende de que las zonas y las rutas estén cargadas como datos iniciales: es lo que lee HC-1. Cómo se declara una dependencia es de U-N7.7.
~~~

Qué muestra. Las tres preguntas técnicas tienen una respuesta que cambia una tarea: la primera reparte las reglas entre el dominio, el caso de uso y la base; la segunda pide un puerto (una interfaz que el caso de uso usa para preguntar afuera sin conocer la base, [T-N1.5.1](#t-n1-5-1)<!-- etapa 6 -->); la tercera saca dos ítems del backlog que no son de HC-2. Las respuestas 400 y 422 son códigos de respuesta HTTP (pedido mal formado y regla del alta rechazada); PostGIS es la extensión geográfica de PostgreSQL. Las dos piezas de TT-1 y TT-2 las enseñan la guía 1 ([T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->) y el complemento de entorno ([U-N6.2](#u-n6-2)<!-- etapa 6 -->).

#### 5. Preguntas guía

- Para HC-2, ¿qué respuesta técnica cambia la tarea de la base, y qué cambiaría si fuera otra?
  *Pista:* la primera fila de la tabla «Análisis técnico» y la columna «Dónde se valida» del diccionario del tramo, en la parte 4.
- HC-2 no se puede construir sin el esqueleto. ¿Por qué el esqueleto no es una tarea de HC-2?
  *Pista:* el segundo bloque de la parte 2 y la columna «Por qué no es de HC-2», en la parte 4.
- Un compañero escribió las nueve historias del caso y recién ahora pregunta cómo se sabe que una ruta existe. ¿Qué se perdió por esperar?
  *Pista:* el problema que resuelve el primer bloque de la parte 2, y el criterio HC-2.6.
- Un ítem del backlog dice «Configurar la base en contenedor». ¿Es una historia, una tarea de una historia o trabajo técnico sin historia?
  *Pista:* la regla práctica de `OJ`, en la parte 6.
- ¿Cuándo no aplica? Cuando una historia no abre ninguna pregunta técnica nueva porque usa piezas que ya se construyeron: el análisis se reduce a confirmar que nada cambió (criterio de esta guía). Tampoco se le aplica al trabajo técnico sin historia, que ya es un resultado del análisis.
  *Pista:* compará las preguntas de la parte 4 con los criterios de HC-4, la modificación de un tramo, en el caso (§3.2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Análisis técnico: .NET 10 y PostgreSQL» | Preguntas con una respuesta que cambia una tarea: «¿Cómo sabe el caso de uso que la ruta existe? Por un puerto; la base, como segunda defensa» |
| El esqueleto como primera tarea de HC-2 | TT-1 aparte, en el backlog, y HC-2 declara que depende de él |
| Las preguntas técnicas empiezan cuando todas las historias están aprobadas | Se escriben junto con la historia, y vuelven a quien la escribe cuando cambian un criterio |
| «Como sistema, quiero una base de datos» | Trabajo técnico sin historia, con su motivo: «lo usan todas las historias» |

`OJ` da una regla práctica para separar: «si se puede demostrar al Product Owner en la Sprint Review y cabe en un sprint, es una Story. Si se puede demostrar pero no cabe en un sprint, es una Épica. Si no se puede demostrar porque no tiene valor visible, es una Tarea técnica» (`OJ`, línea 76). El Product Owner y la Sprint Review son de Scrum ([U-N7.6](#u-n7-6)); la pregunta que sirve aquí es la última: ¿se puede demostrar a un usuario? Ojo con el nombre: la «Tarea técnica» de `OJ` es su *Task*, que en esta guía es trabajo técnico sin historia; la tarea técnica de esta guía es la *Sub-task* de `OJ` ([T-N7.4.2](#t-n7-4-2)).

**Antipatrones.**
- **La tecnología como análisis.** Nombrar herramientas no responde qué hace falta para que se cumpla un criterio.
- **El análisis como fase.** Esperar a tener todas las historias y descubrir después que una no se puede construir como está escrita.
- **La historia disfrazada.** Escribir como historia lo que no tiene usuario («Como desarrollador, quiero…»), para que el trabajo técnico entre en la lista con forma de historia.

**Puntos clave.**
- El análisis funcional y el técnico ocurren a la vez, sobre la misma historia.
- Una buena pregunta técnica tiene una respuesta que cambia una tarea o un criterio.
- Lo que todas las historias necesitan y ningún usuario pide es trabajo técnico sin historia: va aparte, y las historias dependen de él.

#### 7. Anexo

La sección 2 del documento de tareas es la plantilla. Sus partes, con la pregunta que completa cada una:

| Parte | Campo | Pregunta que lo completa |
| --- | --- | --- |
| Análisis funcional | Criterios, datos y respuestas | ¿Qué tiene que pasar, con qué datos, y qué responde el sistema cuando algo está mal? |
| Análisis técnico | Pregunta técnica | ¿Qué hay que decidir para que un criterio se pueda cumplir? |
| Análisis técnico | Respuesta | ¿Qué fija ya el caso o la guía 1, y qué decide el equipo? |
| Trabajo técnico sin historia | Id y trabajo | ¿Qué hay que construir que ningún usuario pide? |
| Trabajo técnico sin historia | Por qué no es de la historia | ¿Cuántas historias lo necesitan? |
| Trabajo técnico sin historia | Dónde lo enseña la guía | ¿Qué tema y qué ejemplo muestran cómo se hace? |

**Lista de verificación.**
- [ ] Cada criterio de la historia está en el análisis funcional, con su número.
- [ ] Cada pregunta técnica tiene respuesta, y la respuesta dice de dónde sale.
- [ ] Lo que necesitan todas las historias está en la tabla de trabajo técnico sin historia, no entre las tareas de una.
- [ ] Las dependencias de la historia (datos iniciales, otro ítem) quedan nombradas.

**Fuentes.**
- El mapa-simple de esta guía (EJ-N7.1): `02-Mapa-Conceptual/mapa-simple.png`, en este repositorio, recuadros «Porque el análisis funcional y técnico ocurren en paralelo», «El arquitecto ya está pensando» y «Los dos generan trabajo que termina en el Product Backlog».
- `OJ`: Lab-Documentos, `Guides/Metodologia-Agiles/Scrum-Guide/guia-organizacion-proyecto-jira.md`, líneas 70 y 76, en la revisión `82b2fe1` de <https://github.com/hdcm-dev/Lab-Documentos>. Consultada el 2026-12-09.
- En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/TAREAS-HC-2.md`, secciones 1 y 2; `01-Marco-De-Referencia/Caso-De-Estudio.md`, §3.2 y §4.3.

<a id="t-n7-4-2"></a>
### T-N7.4.2 Tarea técnica

Marca PPS: esencial · Escenarios: E7, E1 · Ejemplos: EJ-N7.9 (AC, ver la apertura: sección 3 de `TAREAS-HC-2.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A partir una historia en tareas técnicas, una por capa, cada una con el criterio que sirve, la prueba que la cierra y el punto de terminado que cumple, en el orden que pide la definición de terminado.

**Qué se necesita.** HC-2 con su análisis ([T-N7.4.1](#t-n7-4-1)) y los nombres de las capas, de la guía 1 ([U-N1.2](#u-n1-2)<!-- etapa 6 -->).

El mapa-simple hace la pregunta y advierte: «¿Qué trabajo de implementación hace falta? una historia no necesariamente genera una única tarea técnica» (EJ-N7.1). La Scrum Guide dice cuándo se hace: en la planificación del período ([Cómo leer esta guía, 0.5](#g3-como-leer-5)), para cada ítem elegido, las personas que construyen (los *Developers*) «plan the work necessary to create an Increment that meets the Definition of Done. This is often done by decomposing Product Backlog items into smaller work items of one day or less» (la Scrum Guide, «Topic Three: How will the chosen work get done?»). La Scrum Guide no dice cómo partir: «How this is done is at the sole discretion of the Developers». El Plan de Trabajo de la PPS sí lo dice para este proyecto: por capas y en el orden de su definición de terminado. Esta sección enseña esa partición con HC-2.

#### 2. Definición

Un término de apoyo: una **capa** es una parte del sistema con una responsabilidad propia y una regla sobre a qué otras partes puede conocer. El Plan nombra cinco: «dominio, aplicación, infraestructura de datos, interfaz de programación y panel web»<!-- etapa 6: FPT:L588-L589; PC:L339 -->. La interfaz de programación es la API, por donde el panel y otros programas le piden cosas al sistema. Qué contiene cada capa y quién puede conocer a quién lo enseña la guía 1 ([T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->).

**¿Qué trabajo de implementación hace falta?**

**Respuesta: las tareas técnicas de la historia: partes de ella, cada una en una capa, que una persona termina y comprueba con una prueba que pasa o con una demostración.**

Resuelve el salto entre «registrar un tramo» y lo que hay que escribir: cada tarea es lo bastante chica para hacerla y cerrarla sin perder de vista para qué sirve. Jira la llama *Sub-task*: «Descomposición técnica de una Story o Task. Representa trabajo implementable asignable a una sola persona» (`OJ`, línea 72). Cada tarea nombra la historia de la que cuelga, el criterio que sirve y cuándo está hecha. **Qué no es:** el trabajo técnico sin historia, la *Task* de `OJ` ([T-N7.4.1](#t-n7-4-1)), aunque `OJ` la rotule «Tarea técnica»: el mismo nombre, otro sentido. La tarea de una historia existe porque la historia existe, y sirve a uno de sus criterios. Tampoco es la historia: «Crear la API» no es algo que un usuario pueda hacer ([T-N7.3.3](#t-n7-3-3)). Ni una tarea del Plan, como la tarea 6, que es un bloque del trabajo de toda la práctica.

**¿Qué decide en qué orden se hacen las partes de una historia?**

**Respuesta: la definición de terminado del Plan: primero la regla con sus pruebas unitarias, después la API con su prueba de integración contra la base, y recién entonces la pantalla.**

Son los puntos 2 y 3 de la definición de terminado del Plan de Trabajo de la PPS: «2. Su regla de negocio está implementada en la capa de aplicación, con pruebas unitarias» y «3. Está expuesta en la interfaz de programación y, si es una escritura, tiene una prueba de integración contra PostgreSQL + PostGIS que pasa; recién entonces se construye su pantalla»<!-- etapa 6: FPT:L1555-L1560; PA:L239 -->. Una prueba unitaria comprueba una pieza sola, sin base; una prueba de integración, la pieza con la base real (guía 2, [T-N5.1.2](#t-n5-1-2)<!-- etapa 6 -->). El orden resuelve un problema concreto: una pantalla hecha primero esconde reglas que nadie probó, y cuando la regla cambia, hay que rehacerla. El punto 2 habla de la capa de aplicación, y la tarea 6 del Plan reparte «la regla de negocio y sus validaciones en el dominio y la aplicación»<!-- etapa 6: FPT:L674-L675 -->: por eso, en el ejemplo, la tarea del dominio y la de la aplicación cumplen las dos el punto 2. **Qué no es:** el orden en que el usuario ve la aplicación, ni la regla de dependencia entre capas de la guía 1. La regla de dependencia dice qué capa puede conocer a cuál cuando se compila ([T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->); el orden de terminado dice qué se hace y se prueba primero.

**El tamaño.** La Scrum Guide habla de partes «of one day or less». El Plan limita la rama, la copia de trabajo en que se hace un cambio antes de integrarlo, a «≤ 8 h de trabajo del autor y ≤ 7 días corridos»<!-- etapa 6: PA:L280; FPT:L1732-L1733 -->, y la enseña el complemento de entorno ([T-N6.1.2](#t-n6-1-2)<!-- etapa 6 -->). Criterio de esta guía: una tarea que no cabe en una rama de 8 horas se parte.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | HC-2 en cinco tareas por capa y tres de cierre | C4: la superficie aparece en tres tareas: en el contrato de la API (400), en el dominio y en la restricción de la base |
| E2 | HC-5, el alta del bacheo, da una lista con la misma forma; su tarea de aplicación lee un tramo que ya existe | — |
| E3, E5, E6 | No aplica: la guía 3 no usa E3, y E5 y E6 son de la extensión opcional | — |
| E4 | La tarea de cierre HC-2-t7 comprueba que el sistema levanta desde cero con la historia adentro (punto 4 de terminado) | — |
| E7 | La lista de tareas es el último artefacto antes del código: con ella se ordena el backlog ([T-N7.5.1](#t-n7-5-1)) y se arma el plan del período ([T-N7.6.3](#t-n7-6-3)) | C3: en el compromiso, las historias HC-1 a HC-9; las de los Bloques 1 y 2, las ampliaciones del compromiso, no se dan en esta versión del caso |

En C1 hay diferencia. En la línea B, la lista de tareas de cada historia la escribe el practicante, con esta forma. En la línea C, la lista de tareas es un artefacto del ciclo de especificación (`tasks.md`). Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.9 (AC, ver la apertura): las tareas por capa de HC-2.** Usa la sección 3 de `TAREAS-HC-2.md`. Precondiciones: las secciones 1 y 2 ([T-N7.4.1](#t-n7-4-1), parte 4). Resultado esperado: cinco tareas por capa y tres de cierre, revisadas con V1 a V8.

Los pasos a reproducir son el 2 y el 3 del `README.md` del ejemplo: «Antes de mirar la sección 3, escribí vos las tareas de HC-2, una por capa, cada una con el criterio que sirve y cómo se sabe que está hecha», y «Revisá tu lista con la de la sección 5 (V1 a V8) y después comparala con la sección 3». La sección 3, como está en el documento:

~~~markdown
## 3. Las tareas por capa

Las capas son las cinco del Plan de Trabajo de la PPS: dominio, aplicación, infraestructura, interfaz de programación (API) y panel. La guía 1 parte la API en dos proyectos, `WebAPI` y `Contracts` (T-N1.2.1, T-N1.6.3); aquí cuentan como una capa.

[…]

| Id | Capa | Tarea | Criterios que sirve | Está hecha cuando | Punto de terminado | Dónde lo enseña la guía |
| --- | --- | --- | --- | --- | --- | --- |
| HC-2-t1 | Dominio | Escribir las reglas del tramo: el formato del código, la superficie del catálogo, las progresivas no negativas y el destino mayor que el origen | HC-2.3, HC-2.4, HC-2.5 (superficie) | Las pruebas unitarias del dominio pasan sin base, y una regla quitada pone en rojo su prueba | 2 | Guía 1, T-N1.4.1 a T-N1.4.4 (EJ-N1.12); guía 2, T-N5.2.1 (EJ-N5.7) |
| HC-2-t2 | Aplicación | Escribir el caso de uso del alta: rechaza el código repetido y la ruta que no existe antes de guardar, y confirma una sola vez | HC-2.1, HC-2.2, HC-2.6 | Las pruebas unitarias del caso de uso pasan con dobles de los puertos, sin base | 2 | Guía 1, T-N1.5.1 a T-N1.5.3 (EJ-N1.13) |
| HC-2-t3 | Infraestructura | Guardar el tramo y responder si la ruta existe en PostgreSQL con PostGIS: el mapeo, la migración, el código único, la superficie dentro del catálogo y la clave foránea de la ruta | HC-2.1, HC-2.2, HC-2.5, HC-2.6 (segunda defensa) | La prueba de integración contra la base real pasa | 3 | Guía 1, T-N2.1.1 a T-N2.1.5 (EJ-N2.7); guía 2, T-N5.4.1 a T-N5.4.3 (EJ-N5.8) |
| HC-2-t4 | API | Publicar el alta y la consulta por id: el contrato de entrada, 201 al alta válida, 400 a la forma del pedido y 422 a una regla | Los seis | Las pruebas de la API contra la base pasan, una por criterio por lo menos | 3 | Guía 1, T-N3.1.2, T-N3.1.3 (EJ-N3.3) y T-N3.1.5 (EJ-N3.16) |
| HC-2-t5 | Panel | Construir la pantalla del alta: llama a la API sólo con el contrato, muestra cada rechazo debajo de su campo y no pierde lo cargado. Empieza cuando t4 está hecha | Los seis, vistos por la persona de carga | Las pruebas del panel pasan, y el recorrido del alta funciona contra la API | 3 (el «recién entonces») | Guía 1, T-N4.2.1 a T-N4.2.3 (EJ-N4.10) |

**El cierre de la porción** no es de una capa, pero sin él la historia no está terminada:

| Id | Tarea | Está hecha cuando | Punto de terminado | Dónde lo enseña la guía |
| --- | --- | --- | --- | --- |
| HC-2-t6 | Demostrar los seis criterios ante un compañero, con la matriz criterio → caso | El compañero vio la demostración de los seis criterios, y cada uno tiene en la matriz un caso que pasa | 1 | Guía 2, T-N5.6.1 y T-N5.6.3 (EJ-N5.9) |
| HC-2-t7 | Comprobar que el sistema levanta desde cero con el alta integrada. Cada tarea de t1 a t5 entró por su propia rama corta, con su revisión | Las cinco tareas están en la rama principal con su revisión aprobada, y el sistema levanta desde cero con el alta adentro | 4 | Complemento de entorno, U-N6.1 (T-N6.1.2: la rama corta y su revisión) y U-N6.5 (desde cero); en el caso, el arranque desde cero es HC-9 |
| HC-2-t8 | Dejar al día el `README.md`, la documentación del alta y el registro de avance | El `README.md` y la documentación dicen cómo se da de alta un tramo, y el registro de avance anota HC-2 | 6 | Guía 3, T-N7.7.2 (EJ-N7.10: el registro de avance) |

El punto 5, «Toda escritura que produce queda con fecha y autor», no tiene tarea aquí: lo pide otra historia del caso, HC-8 (etapa I4). Por eso, en la etapa I2, HC-2 puede quedar aceptada y todavía no terminada (guía 2, EJ-N5.9).
~~~

Qué muestra. Cada tarea dice qué hace para la historia, no sólo en qué tecnología: t3 no es «crear la tabla», sino guardar el tramo y responder si la ruta existe. Los criterios se reparten: HC-2.6, la ruta que no existe, pasa por t2 (el caso de uso la rechaza), t3 (la base la rechaza como segunda defensa) y t4 (la API responde 422). Los dobles de t2 son piezas falsas que reemplazan a los puertos en una prueba para no necesitar la base ([T-N1.5.1](#t-n1-5-1)<!-- etapa 6 -->). «Confirma una sola vez», en t2, quiere decir que el caso de uso guarda el alta de una vez, al final y después de todas las reglas, para que un alta rechazada no deje nada a medias ([T-N1.5.2](#t-n1-5-2)<!-- etapa 6 -->). En t3, el mapeo es la configuración que dice en qué tabla y en qué columnas se guarda la clase ([T-N2.1.1](#t-n2-1-1)<!-- etapa 6 -->); la migración, el archivo que lleva el esquema de la base de una versión a la siguiente ([T-N2.3.1](#t-n2-3-1)<!-- etapa 6 -->); y la clave foránea, la columna que guarda la clave de otra tabla, que la base no deja apuntar a una fila que no existe ([T-N2.1.4](#t-n2-1-4)<!-- etapa 6 -->). En t6, la matriz criterio → caso es la tabla que va de cada criterio a las pruebas que lo verifican ([T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->). La columna «Dónde lo enseña la guía» lleva cada tarea al tema que la construye: ese es el camino de la consulta «¿En qué capa van?» hacia [T-N1.9.4](#t-n1-9-4)<!-- etapa 6 -->.

**La verificación.** `SALIDA.md` aplica V1 a V8 con órdenes de texto. Para repetirla, desde la raíz del repositorio, se guarda su guion como `verificar.sh` fuera del repositorio (`SALIDA.md`, «Cómo se repite») y se corre, con `CASO` y `TEMARIO` apuntando al caso de estudio y al temario de las guías:

```bash
bash verificar.sh "$PWD" "$CASO" "$TEMARIO"
```

Casi todos los pasos leen sólo la carpeta del ejemplo; el 9 busca además, en `Ejemplos/`, las carpetas de los ejemplos citados y su fila del catálogo, `Ejemplos/README.md`. Dos pasos usan los otros archivos: el 10 compara HC-2 con el caso de estudio (`CASO`, `01-Marco-De-Referencia/Caso-De-Estudio.md`), y el 10b busca las unidades remitidas en el temario de las guías (`TEMARIO`), que no está en este repositorio. El 10b es un control de quien construyó el ejemplo: el lector no puede repetirlo, y su resultado no cuenta en una repetición sin el temario.

El tramo que toca a esta sección, el de V3 (cada criterio servido por una tarea) y V4 (el orden), tal como salió el 2026-12-09:

```text
### 4. Cada criterio servido por al menos una tarea (V3)
$ for k in 1 2 3 4 5 6; do printf 'HC-2.%s: ' $k; grep '^| HC-2-t[1-5] ' TAREAS-HC-2.md | cut -d'|' -f5 | grep -c -e "HC-2.$k\b" -e 'Los seis'; done
HC-2.1: 4
HC-2.2: 4
HC-2.3: 3
HC-2.4: 3
HC-2.5: 4
HC-2.6: 4
[rc=0]
### 5. Orden y punto de terminado (V4)
$ grep '^| HC-2-t[1-8] ' TAREAS-HC-2.md | awk -F'|' '{n=(NF>8)?7:5; gsub(/^ +| +$/,"",$2); gsub(/^ +| +$/,"",$n); print $2" -> punto "$n}'
HC-2-t1 -> punto 2
HC-2-t2 -> punto 2
HC-2-t3 -> punto 3
HC-2-t4 -> punto 3
HC-2-t5 -> punto 3 (el «recién entonces»)
HC-2-t6 -> punto 1
HC-2-t7 -> punto 4
HC-2-t8 -> punto 6
[rc=0]
```

Las comprobaciones son de texto: dicen que cada tarea nombra su capa, su criterio y su prueba, no que la partición sea la mejor. Eso lo juzga el compañero que revisa la lista. Un ejemplo en el tramo de V3: t4 y t5 cuentan en los seis criterios porque dicen «Los seis», y al conteo le alcanza esa palabra. Si cada una sirve de verdad a cada criterio lo decide la lectura del compañero.

#### 5. Preguntas guía

- Si alguien borra la regla «destino mayor que origen», ¿qué tarea se pone en rojo, y por qué antes que ninguna otra?
  *Pista:* la columna «Está hecha cuando» de HC-2-t1, en la parte 4.
- La pantalla del alta se puede dibujar sin la API. ¿Por qué HC-2-t5 no empieza antes de que HC-2-t4 esté hecha?
  *Pista:* el punto 3, citado en el segundo bloque de la parte 2.
- Un compañero te pasa su lista: «t1 Base de datos, t2 Backend, t3 Frontend». ¿Qué comprobaciones de la lista no pasa?
  *Pista:* la lista de verificación del anexo, V1 a V8.
- HC-2.6 aparece en tres tareas. ¿Qué parte del criterio cubre cada una?
  *Pista:* la columna «Criterios que sirve» y el párrafo «Qué muestra», en la parte 4.
- ¿Por qué el punto 5 de terminado no tiene tarea en HC-2, y qué consecuencia tiene?
  *Pista:* el último párrafo del documento, en la parte 4, y [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->.
- ¿Cuándo no aplica? Al trabajo técnico sin historia: no tiene criterios que servir, y el esqueleto toca todas las capas sin entregar ninguna funcionalidad. Se escribe como un ítem propio del backlog, con su propio cierre.
  *Pista:* el segundo bloque de la parte 2 de [T-N7.4.1](#t-n7-4-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Hacer la API» | «Publicar el alta y la consulta por id: 201 al alta válida, 400 a la forma del pedido y 422 a una regla» |
| «Programar el caso de uso», sin cierre | «… está hecha cuando las pruebas unitarias del caso de uso pasan con dobles de los puertos, sin base» |
| La pantalla primero, «para que el tutor vea algo» | La pantalla después de la API probada, como pide el punto 3 |
| Una sola tarea, «Implementar HC-2», de 30 horas | Cinco tareas por capa y tres de cierre, cada una en una rama corta |

**Antipatrones.**
- **La tarea tecnología.** «Crear tabla SQL», «Crear endpoint»: el mapa-simple las dibuja así debajo de una historia, como esquema (EJ-N7.1); en la lista de un equipo, cada una dice qué hace para la historia y qué criterio sirve.
- **La tarea suelta.** Una tarea que no nombra su historia, y entonces nadie sabe cuándo deja de hacer falta.
- **La tarea sin cierre.** Si no dice qué prueba la termina, «casi terminada» dura para siempre.
- **El orden por comodidad.** Empezar por la pantalla porque se ve, y descubrir las reglas cuando el panel ya está hecho.

**Puntos clave.**
- Una historia pide varias tareas: una por capa, por lo menos, y las de cierre.
- Cada tarea cuelga de su historia, sirve a un criterio y dice qué prueba la termina.
- El orden lo pone la definición de terminado: la regla probada, la API probada, y recién entonces la pantalla.

#### 7. Anexo

La plantilla de historia de usuario de esta guía, `Plantilla-Historia-De-Usuario.md`, se presenta en [T-N7.3.3](#t-n7-3-3); su campo «Tareas por capa» se completa en este capítulo, y responde a la pregunta «¿Qué trabajo de implementación pide, capa por capa?». El campo es la tabla de la sección 3 del documento. Sus columnas, con la pregunta que completa cada una:

| Columna | Pregunta que la completa |
| --- | --- |
| Id | ¿De qué historia cuelga? (`HC-2-t1`: historia y número de tarea) |
| Capa | ¿En cuál de las cinco capas se hace? |
| Tarea | ¿Qué hace para la historia, dicho sin nombrar sólo una tecnología? |
| Criterios que sirve | ¿Qué criterios de la historia se cumplen, total o en parte, gracias a ella? |
| Está hecha cuando | ¿Qué prueba que pasa, o qué demostración, la cierra? |
| Punto de terminado | ¿Qué punto de la definición de terminado ayuda a cumplir? |
| Dónde lo enseña la guía | ¿Qué tema y qué ejemplo muestran cómo se hace? |

**Lista de verificación** (la sección 5 del documento, que usa quien revisa la lista de tareas de una historia):

| # | Qué se comprueba |
| --- | --- |
| V1 | Cada tarea nombra la historia de la que cuelga, o va aparte como trabajo técnico sin historia |
| V2 | Cada una de las cinco capas tiene al menos una tarea |
| V3 | Cada criterio de la historia lo sirve al menos una tarea |
| V4 | El orden: la regla con sus pruebas unitarias antes que la API; la API con su prueba de integración antes que la pantalla |
| V5 | Cada tarea dice cuándo está hecha: una prueba que pasa o una demostración |
| V6 | Ninguna tarea es sólo una tecnología («hacer la API»): dice qué hace para la historia |
| V7 | Una sola persona es responsable de toda la porción |
| V8 | Cada tarea remite, por id, al tema o al ejemplo que enseña cómo se hace |

**Fuentes.**
- La Scrum Guide: Ken Schwaber y Jeff Sutherland, *The Scrum Guide*, noviembre de 2020, <https://scrumguides.org/scrum-guide.html>, «Sprint Planning», «Topic Three: How will the chosen work get done?». Consultada el 2026-12-09.
- `OJ`, línea 72 (ver [T-N7.4.1](#t-n7-4-1)).
- En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/TAREAS-HC-2.md` (secciones 3 y 5) y `SALIDA.md` (pasos 4 y 5); el mapa-simple, `02-Mapa-Conceptual/mapa-simple.png`.

<a id="t-n7-4-3"></a>
### T-N7.4.3 Porción vertical

Marca PPS: esencial · Escenarios: E7, E1 · Ejemplos: EJ-N7.9 (AC, ver la apertura: sección 4 de `TAREAS-HC-2.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer la unidad de trabajo que una persona lleva de punta a punta, a decir qué se muestra cuando termina, y a distinguirla del reparto del trabajo por capas.

**Qué se necesita.** La lista de tareas de una historia ([T-N7.4.2](#t-n7-4-2)).

El Plan de Trabajo de la PPS reparte el trabajo del equipo así: «El trabajo se reparte por porciones verticales: cada practicante es responsable de una funcionalidad que atraviesa todas las capas del sistema, recorre así el ciclo completo del desarrollo y tiene un producto propio que mostrar»<!-- etapa 6: FPT:L451-L453; PC:L255 -->. El Plan llama «porción vertical» a la parte de cada practicante, y la porción A, la red, junta varios casos de uso (tarea 6 del Plan)<!-- etapa 6: FPT:L677 -->. Esta guía, como el glosario del caso ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->), llama porción vertical a una sola funcionalidad de punta a punta, y porción A, B o C a la parte de cada practicante, que junta varias. Las tareas por capa de una historia, a cargo de una sola persona, forman una porción vertical en ese sentido. Esta sección dice por qué ese reparto y no el otro, el que parece más eficiente: que cada uno haga la capa que mejor conoce.

#### 2. Definición

**¿Qué unidad de trabajo atraviesa todas las capas y entrega una funcionalidad?**

**Respuesta: la porción vertical: una funcionalidad, con todas sus tareas por capa, a cargo de una sola persona, que termina en algo que se puede mostrar.**

Resuelve dos problemas del reparto por capas: nadie responde por un criterio entero, y nada se puede demostrar hasta que terminan todos. Con la porción vertical, cada criterio tiene un responsable y se demuestra apenas la porción termina. En HC-2, eso es un tramo dado de alta desde el panel, con sus seis criterios demostrados ante un compañero. **Qué no es:**
- **Repartir las capas entre personas.** «Uno hace las tablas, otro la API, otro las pantallas» corta el trabajo en horizontal: cada persona toca todas las historias y ninguna la termina.
- **La porción A, B o C del compromiso.** En el caso, la porción es la parte del compromiso que demuestra un incremento, y junta varias funcionalidades de un mismo practicante ([Marco de referencia, §9](#mr-glosario)<!-- etapa 6 -->). HC-2 es una porción vertical dentro de la porción A, la red. El Plan llama también «porción vertical» a la porción A, y es cierto que atraviesa las capas; esta guía reserva el nombre para cada funcionalidad, que es lo que una lista de tareas parte y lo que se demuestra apenas termina.
- **«Vertical Slice Architecture».** Quien busque *vertical slice* va a encontrar un estilo de arquitectura que organiza el código por pedido: «my architecture is built around distinct requests, encapsulating and grouping all concerns from front-end to back» (Jimmy Bogard, *Vertical Slice Architecture*, 2018). Es una forma de ordenar el código. La porción vertical de esta guía es una forma de repartir el trabajo sobre las capas de Clean, que la guía 1 mantiene ([U-N1.2](#u-n1-2)<!-- etapa 6 -->).

```mermaid
flowchart LR
  subgraph V["Porción vertical: una persona, HC-2"]
    direction TB
    v1["t1 · Dominio"] --> v2["t2 · Aplicación"] --> v3["t3 · Infraestructura"] --> v4["t4 · API"] --> v5["t5 · Panel"]
  end
  subgraph H["Reparto por capas: tres personas (ILUSTRATIVO)"]
    direction TB
    h1["Persona 1: las tablas de todo"]
    h2["Persona 2: la API de todo"]
    h3["Persona 3: las pantallas de todo"]
  end
  v5 --> R1["HC-2 se puede mostrar"]
  h1 & h2 & h3 --> R2["ningún criterio se demuestra<br/>hasta que terminan los tres"]
```

A la izquierda, una columna: la de una historia, de arriba abajo, en manos de una persona. A la derecha, tres filas: cada persona tiene una capa de todas las historias.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | HC-2 es una porción vertical dentro de la porción A, la red | C3: en el compromiso, la etapa I2 demuestra la porción A |
| E2 | HC-5, el alta del bacheo, es otra porción vertical, de la porción B (el inventario), y usa el tramo que dejó E1 | Una porción que depende de otra lo declara ([T-N7.7.3](#t-n7-7-3)) |
| E3, E5, E6 | No aplica: la guía 3 no usa E3, y E5 y E6 son de la extensión opcional | — |
| E4 | La porción no termina hasta que el sistema levanta desde cero con ella adentro (HC-2-t7, punto 4 de terminado) | — |
| E7 | El reparto del equipo se decide antes de escribir código: una porción por persona | El esqueleto de la tarea 5 del Plan se reparte de otro modo: ver «¿Cuándo no aplica?» en la parte 5 |

En C1 hay diferencia en cómo se arma la lista de tareas de cada funcionalidad. Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->.

#### 4. Ejemplos concretos

**EJ-N7.9 (AC, ver la apertura): la porción de HC-2 y su contraejemplo.** Usa la sección 4 de `TAREAS-HC-2.md`. Precondiciones: la sección 3 ([T-N7.4.2](#t-n7-4-2), parte 4). Resultado esperado: las ocho tareas en manos de una persona, el orden dibujado, el contraejemplo ILUSTRATIVO y el caso en que no aplica.

La sección 4, como está en `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/TAREAS-HC-2.md`:

~~~markdown
## 4. La porción vertical

Las ocho tareas son de **una sola persona**, la responsable de la porción A del caso (la red). Atraviesan todas las capas y terminan en algo que se puede mostrar: un tramo dado de alta desde el panel (T-N7.4.3).

```mermaid
flowchart LR
  H["HC-2<br/>alta del tramo"] --> t1["t1 · Dominio<br/>reglas + unitarias"]
  t1 --> t2["t2 · Aplicación<br/>caso de uso + unitarias"]
  t2 --> t3["t3 · Infraestructura<br/>integración con PostGIS"]
  t3 --> t4["t4 · API<br/>pruebas contra la base"]
  t4 --> t5["t5 · Panel<br/>la pantalla, recién ahora"]
  t5 --> C["t6 a t8 · cierre<br/>demostrar, revisar, documentar"]
  TT1["TT-1 esqueleto"] -.antes.-> t1
  TT2["TT-2 base en contenedor"] -.antes.-> t3
```

Las flechas llenas son el orden de terminado; las punteadas, trabajo técnico sin historia que tiene que estar antes.

**Lo que no es: repartir las capas entre personas** (ILUSTRATIVO):

| Persona | Tareas, repartidas por capa |
| --- | --- |
| 1 | «Crear las tablas» de tramos, bacheos y rutas |
| 2 | «Hacer la API» de todo |
| 3 | «Hacer las pantallas» de todo |

Con este reparto, ningún criterio de HC-2 se puede demostrar hasta que terminan las tres personas; nadie responde por un criterio entero (HC-2.6 pasa por el caso de uso, la base y la API), y las tareas nombran una tecnología, no lo que la historia necesita. El Plan pide lo contrario: «cada practicante es responsable de una funcionalidad que atraviesa todas las capas del sistema».

**Cuándo no aplica.** El esqueleto de la tarea 5 del Plan sí se reparte por referente (los contenedores y la base; las capas y la entidad de ejemplo; el ingreso). Es trabajo técnico sin historia (TT-1, TT-2), no una porción.
~~~

El paso a reproducir es el 4 del `README.md` del ejemplo: «Repetí con otra historia del caso, por ejemplo HC-5 (el alta de un bacheo, escenario E2)». Escribí su porción: qué persona, qué tareas, qué se muestra al final y de qué trabajo técnico sin historia depende.

La verificación (`SALIDA.md`, pasos 7b y 8) prueba V7 y también que el contraejemplo no pasa la prueba de V6: sus tres tareas no nombran ninguna operación ni regla de la historia.

```text
### 7b. Control: las tareas del contraejemplo (repartir capas entre personas) no pasan la misma prueba
$ grep -E '^\| [123] \|' TAREAS-HC-2.md | cut -d'|' -f3
 «Crear las tablas» de tramos, bacheos y rutas 
 «Hacer la API» de todo 
 «Hacer las pantallas» de todo 
[rc=0]
$ grep -E '^\| [123] \|' TAREAS-HC-2.md | cut -d'|' -f3 | grep -c -i -E 'regla|alta|código|progresiva|rechaz|criterio|ruta existe'
0
[rc=1]
### 8. Una persona por porción (V7)
$ grep -o 'una sola persona' TAREAS-HC-2.md
una sola persona
[rc=0]
```

`grep -c` termina con código 1 cuando cuenta 0: en el paso 7b es lo esperado. Que el documento diga «una sola persona» no prueba que el equipo trabaje así: eso se ve en quién hace cada tarea.

#### 5. Preguntas guía

- En la porción de HC-2, ¿quién responde si la API acepta un tramo cuya ruta no existe?
  *Pista:* el primer párrafo de la sección 4 del documento, en la parte 4.
- Con el reparto por capas del contraejemplo, ¿cuándo se puede demostrar el primer criterio de HC-2, y quién lo demuestra?
  *Pista:* el párrafo debajo de la tabla del contraejemplo, en la parte 4.
- ¿En qué se diferencia la porción A del compromiso de la porción vertical de HC-2?
  *Pista:* el segundo «qué no es» de la parte 2.
- Buscaste *vertical slice* y encontraste un artículo que propone organizar el código por pedido y no por capas. ¿Contradice lo que enseña la guía 1?
  *Pista:* el tercer «qué no es» de la parte 2.
- ¿Cuándo no aplica? Al esqueleto de la tarea 5 del Plan, que se reparte por referente: «A, los contenedores y la preparación versionada de la base; B, las capas con sus proyectos de prueba y la entidad de ejemplo de punta a punta; C, el ingreso con los niveles 1 y 2, la separación de cuentas y el primer registro de fecha y autor»<!-- etapa 6: FPT:L650-L652; PC:L341 -->. Es trabajo técnico sin historia: no entrega una funcionalidad de un usuario.
  *Pista:* «Cuándo no aplica», en la sección 4 del documento (parte 4), y el segundo bloque de la parte 2 de [T-N7.4.1](#t-n7-4-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Juan hace la base; Ana, la API; Pedro, las pantallas» (ILUSTRATIVO) | «Ana tiene HC-2 de punta a punta: t1 a t8» (ILUSTRATIVO) |
| La porción «termina» cuando la API responde | Termina en algo que se muestra: un tramo dado de alta desde el panel, con sus seis criterios demostrados (t6) |
| Dos personas en la misma porción, sin decir quién responde | Una responsable; los demás revisan (t7) |

**Antipatrones.**
- **El especialista por capa.** Parece eficiente, pero deja los criterios sin dueño y la demostración para el final.
- **La porción sin cierre.** Termina en la API o en la pantalla, sin demostración, revisión ni arranque desde cero.
- **La porción gigante.** Tratar como una sola porción vertical la parte entera de un practicante, que el Plan también llama así: su lista de tareas no cabe en ramas cortas y nada se demuestra hasta el final. Se parte en funcionalidades, una lista de tareas por historia; varias forman la porción de un practicante.

**Puntos clave.**
- Una porción vertical es una funcionalidad de punta a punta, en manos de una persona.
- Termina en algo que se puede mostrar, con sus criterios demostrados.
- Repartir capas entre personas es lo que no es: nadie responde por un criterio entero.
- El esqueleto se reparte por referente, porque es trabajo técnico sin historia, no una porción.

#### 7. Anexo

La porción no tiene un archivo propio: queda escrita en la sección 4 del documento de tareas de cada historia. Sus campos, con la pregunta que completa cada uno:

| Campo | Pregunta que lo completa |
| --- | --- |
| Responsable | ¿Qué persona lleva la historia de punta a punta? |
| Tareas, en orden | ¿Qué tareas por capa y de cierre la forman, y en qué orden de terminado? |
| Qué se muestra al final | ¿Qué puede ver funcionando un compañero cuando la porción termina? |
| Trabajo técnico sin historia del que depende | ¿Qué tiene que existir antes, y en qué ítem del backlog está? |
| Lo que no es | ¿Cómo quedaría el mismo trabajo repartido por capas, y qué criterio quedaría sin dueño? |
| Cuándo no aplica | ¿Hay en esta lista trabajo que se reparte por referente y no por funcionalidad? |

**Lista de verificación.**
- [ ] Una sola persona es responsable de toda la porción (V7).
- [ ] La porción atraviesa las cinco capas y termina en algo que se muestra.
- [ ] El trabajo técnico sin historia del que depende está nombrado y va antes.
- [ ] Ningún criterio de la historia depende de que termine otra persona.

**Fuentes.**
- Jimmy Bogard, *Vertical Slice Architecture*, 19 de abril de 2018, <https://www.jimmybogard.com/vertical-slice-architecture/>. Consultada el 2026-12-09.
- En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/TAREAS-HC-2.md` (sección 4), su `README.md` (paso 4) y `SALIDA.md` (pasos 7b y 8).
