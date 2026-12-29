<a id="u-n7-8"></a>
## U-N7.8 El traspaso: entregar y recibir un sistema

Marca PPS: esencial (T-N7.8.1); complementario (T-N7.8.2 y T-N7.8.3)

**Qué es.** Un sistema hecho por un grupo lo sigue construyendo otro. El que se va no va a estar para contestar preguntas, y el que llega no puede adivinar qué quedó a medias. Esta unidad enseña las dos puntas de ese momento: **escribir el traspaso**, el documento que deja el sistema en condiciones de seguir sin sus autores, y **leer un traspaso ajeno y llevarlo a la práctica**: levantar el sistema, verificar lo que el documento dice y decidir qué tocar primero. El traspaso no es un tema de Scrum: la Scrum Guide no lo nombra. Viene del Plan de Trabajo, que lo pide como entregable, y de la práctica de cualquier equipo que hereda código.

**Para quién.** Dos lectores, con dos preguntas:
- quien pregunta «¿qué le dejo al grupo que sigue?»: el practicante de cualquiera de los tres perfiles (A, B o C; [Marco de referencia, §4](#mr-actores)) que cierra su trabajo. En la PPS (la práctica profesional supervisada) es la tarea 9 del Plan de Trabajo, «documentación, estudio e informe de traspaso», de las 52 a las 57 horas, y la parte final del objetivo de producto 5, «contenedores, documentación técnica e informe de traspaso» ([T-N7.2.3](#t-n7-2-3));
- quien pregunta «¿cómo empiezo con un sistema que no hice yo?»: el estudiante, o el grupo, que recibe un sistema hecho y tiene que continuarlo. Para ese lector hay una ruta propia, la RL-8, «Recibo un sistema hecho», en las rutas de lectura.

La unidad trabaja en el escenario E7, del problema a las tareas del equipo, y en el E4, «Desde cero en otra computadora» ([Marco de referencia, §2](#mr-escenarios)), sobre el sistema del caso en su etapa I5, el cierre del compromiso ([Marco de referencia, §5](#mr-incrementos)).

**Qué deja.** Un `TRASPASO.md` lleno, en la raíz del repositorio y dentro de la etiqueta que se entrega, con sus siete partes, hecho con `Plantilla-Traspaso.md` (en esta guía, junto a la plantilla de historia). Y, del lado del que recibe, el sistema levantado desde esa etiqueta, cada afirmación del traspaso marcada como verificada o no, y lo pendiente convertido en una lista de trabajo con su orden. Se comprueba con una pregunta: alguien que no construyó el sistema, con el traspaso como única ayuda, ¿lo levanta, corre sus pruebas y sabe qué hacer primero, sin preguntarle nada a los autores? Cada pregunta que el documento no responde es una falla del traspaso.

**Qué hay que saber antes.**
- [U-N7.5](#u-n7-5): el incremento, el compromiso y la definición de terminado ([T-N7.5.3](#t-n7-5-3)).
- [U-N7.7](#u-n7-7): los hitos y el plan por horas. Esta unidad se lee **después de U-N7.7**, en el tramo de la tarea 9 (52 a 57 h): es el último paso del recorrido de la guía.
- De la guía 1, el ADR, el registro de una decisión de arquitectura y su porqué ([T-N1.7.2](#t-n1-7-2)), y cómo se lee uno heredado ([T-N1.7.4](#t-n1-7-4)).
- De la guía 8, el issue con su asignación ([T-N14.2.2](#t-n14-2-2)) y los dueños del repositorio, `CODEOWNERS` ([T-N14.6.4](#t-n14-6-4)).
- Del complemento de Entorno, levantar el sistema con contenedores desde cero ([U-N6.5](#u-n6-5)).
- Qué es una etiqueta de git: la marca que congela el código de un incremento (en el caso, `id1-i1` a `id1-i5`). Se da por sabido; cómo se trabaja con ramas, en el complemento de Entorno.

**Ejemplo base: EJ-N7.14 (AC).** Lo usan las tres secciones, y cada una lo nombra por su id.
- *Qué demuestra:* el traspaso del sistema del caso en la etiqueta `id1-i5`, lleno con la plantilla, como lo dejaría un grupo que cierra el compromiso para otro que entra por I5. Declara sus defectos en lugar de esconderlos: la aceptación de HC-9 falló en la primera corrida de I5, se declaró y se arregló después, y el informe de aceptación todavía sale con 1 porque cuatro criterios están cubiertos sólo en parte; y en las etiquetas `id1-i3` e `id1-i4` el `README.md` de la integración describe I2, y en `id1-i5` quedan dos frases viejas.
- *Precondiciones:* esta unidad y [U-N7.5](#u-n7-5).
- *Resultado esperado:* un `TRASPASO.md` con las siete partes de la plantilla, cada afirmación con la salida o el archivo que la respalda, y su `SALIDA.md` con la verificación del documento contra la plantilla.
- *Datos:* los de la integración ID-1 (`Integracion/ID-1-Compromiso-Desde-Cero/`, su `README.md` y sus salidas `SALIDA-I1.md` a `SALIDA-I5.md`), de la prueba PdC-1 y de ID-3, que ya construyó I6 sobre `id1-i5`. Los nombres de quienes entregan y reciben son ILUSTRATIVO.
- *Dónde:* `Ejemplos/03-Tradicional/EJ-N7.14-Traspaso-Desde-I5/`.

**Temas.** [T-N7.8.1 Qué lleva el informe de traspaso y cómo se llena](#t-n7-8-1) · [T-N7.8.2 Recibir: levantar desde la etiqueta y verificar antes de cambiar](#t-n7-8-2) · [T-N7.8.3 Lo pendiente del caso como lista de trabajo heredada](#t-n7-8-3)

<a id="t-n7-8-1"></a>
### T-N7.8.1 Qué lleva el informe de traspaso y cómo se llena

Marca PPS: esencial · Escenarios: E7, E4 · Ejemplos: EJ-N7.14 (AC; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir el traspaso de un sistema: qué siete cosas tiene que decir, de dónde sale cada una y cómo se dice lo que no funciona sin esconderlo.

**Qué se necesita.** [U-N7.5](#u-n7-5): el incremento y la definición de terminado; haber corrido las pruebas de la última etiqueta.

El último trabajo de un grupo no es la última funcionalidad: es dejar el sistema en condiciones de que otro lo siga. Lo que el grupo sabe y no escribió se va con él: qué etiqueta es la buena, qué prueba falla y por qué, dónde está el archivo de variables, quién revisaba qué carpeta. El traspaso junta eso en un documento con una forma fija, para que el que llega lo encuentre siempre en el mismo lugar. Esta sección deja el `TRASPASO.md` lleno. Las dos que siguen son la otra punta: leerlo y trabajar con él.

#### 2. Definición

**¿Qué le deja un grupo al que sigue para que continúe el sistema sin tener que preguntarle?**

**Respuesta: el informe de traspaso, un documento en la raíz del repositorio, dentro de la etiqueta que se entrega, que dice en qué estado queda cada incremento, qué se decidió, qué falta, cómo se levanta, quién es dueño de qué y dónde están las claves.**

Sirve para que el estado del sistema se pueda comprobar sin los autores. El Plan de Trabajo lo nombra como entregable de la tarea 9, «documentación, estudio e informe de traspaso», y no le da forma: la forma de siete partes es **criterio de esta guía**. Las siete partes, en este orden:

1. **El estado de cada incremento**, con su etiqueta y el resultado de sus pruebas: lo que la última corrida dio, no lo que debería dar.
2. **Las decisiones con su ADR**: cada decisión de arquitectura que el que llega tiene que respetar o reemplazar, con el registro que la explica ([T-N1.7.2](#t-n1-7-2)).
3. **Lo que queda por construir**: los incrementos siguientes, los criterios sin caso y los entregables que faltan.
4. **Cómo se levanta desde cero**: las órdenes, en un equipo que nunca tuvo el sistema, y cómo se sabe que levantó.
5. **Los issues abiertos**, cada uno con su dueño saliente y su dueño entrante ([T-N14.2.2](#t-n14-2-2)).
6. **Quién toma cada perfil** (A, B y C del [Marco de referencia, §4](#mr-actores)) **y los dueños del repositorio**, los que revisan cada carpeta según `CODEOWNERS` ([T-N14.6.4](#t-n14-6-4)).
7. **Dónde están las claves, sin escribirlas**: qué archivo hace falta, quién lo entrega y qué variables lleva, nunca sus valores.

**Quién hace qué.** Lo **llena** el grupo que se va. Lo **revisa** el tutor del organismo, que es quien sigue estando cuando el grupo se fue. Y el que llega lo **firma de recibido después de levantar el sistema**, no antes: la firma dice «lo levanté y lo que dice es verdad», no «lo leí».

**Qué no es:** el manual técnico ni la guía de instalación. El manual describe el sistema entero y la guía de instalación enseña a instalarlo ([T-N6.5.4](#t-n6-5-4)); el traspaso describe un **momento**: en qué estado queda el sistema cuando cambia de manos, y remite a esos documentos en lugar de copiarlos. Tampoco es el informe de aceptación: el traspaso lo cita en la parte 1, pero suma lo que la aceptación no dice (lo que falta, los dueños, las claves).

**¿Cómo se escribe en el traspaso algo que no funciona?**

**Respuesta: como un defecto declarado: qué falla, desde qué corrida, qué se sabe de la causa y en qué estado está, con la salida que lo muestra.**

Un traspaso que dice «todo en verde» cuando no lo está obliga al que llega a descubrir el defecto solo, y desconfiar después de todo lo demás. El ejemplo EJ-N7.14 declara tres: la aceptación de HC-9 en I5, el `README.md` de `id1-i3` e `id1-i4`, que describe I2, y dos frases viejas en el de `id1-i5` (parte 4). **Qué no es:** una disculpa ni una lista de tareas sin dueño; cada defecto declarado pasa a la parte 3 o a un issue de la parte 5.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | El traspaso cierra el recorrido del problema a las tareas: deja la lista de lo que falta para el grupo siguiente | C3: en el compromiso, en la tarea 9; quien sigue hasta los Bloques lo escribe al cerrar el suyo |
| E4 | La parte 4, cómo se levanta desde cero, es la misma prueba que pide HC-9; el traspaso la apunta, no la reemplaza | — |
| E1, E2 | Entran en la parte 1: el estado de las porciones A y B en sus etiquetas (`id1-i2`, `id1-i3`) | — |
| E3 | Entra en la parte 3 si el grupo no llegó a I6; si llegó, en la parte 1 | C3: sólo fuera del compromiso |
| E5, E6 | No aplica como escenario propio: si el grupo hizo la extensión opcional, entra como un incremento más en la parte 1 | — |

**Con C.** Con la línea C, la de SDD, el traspaso suma, en la parte 2, las especificaciones vigentes junto a los ADR, y en la parte 3, las especificaciones sin implementar ([U-N8.1](#u-n8-1)). Las siete partes no cambian.

#### 4. Ejemplos concretos

**EJ-N7.14 (AC; ver la apertura).** Esta sección usa el `TRASPASO.md` entero. Tres renglones muestran cómo se llena cada clase de dato:

| Parte | Renglón del ejemplo | De dónde sale |
| --- | --- | --- |
| 1 · Estado | I5 · `id1-i5` · `probar.sh` 96 de 96; aceptación con todas sus pruebas en verde y el informe en 1: HC-7.3 sin caso; HC-8.3, HC-9.1 y RNF-M.1 parciales | `SALIDA-I5.md` de ID-1, corrida del 2026-12-10 |
| 1 · Defecto declarado | La primera corrida de I5 dejó en rojo la prueba del recorrido de HC-9: leía el id del tramo del cuerpo de la respuesta, y la API lo manda en `Location`. Se declaró y se corrigió después, en la misma etiqueta | `SALIDA-I5.md`, su registro de corridas |
| 4 · Cómo se levanta | Las órdenes están en la rama, no en las etiquetas: en `id1-i3` e `id1-i4` el `README.md` todavía describe I2, y en `id1-i5` quedan dos frases viejas. Se leen en la rama y se corren con la carpeta en la etiqueta | `README.md` de ID-1, «Los estados de la carpeta» |

El ejemplo es de una integración construida para estas guías: la etiqueta existe en este repositorio, y cualquiera puede comprobar cada renglón contra su salida.

#### 5. Preguntas guía

- Tu última corrida dio una prueba en rojo que «no es importante». ¿Va en el traspaso?
  *Pista:* la segunda pregunta de la parte 2 y el renglón «Defecto declarado» de la parte 4.
- ¿Por qué el que llega firma después de levantar el sistema y no al recibir el documento?
  *Pista:* el bloque «Quién hace qué» de la parte 2.
- El archivo de variables tiene la contraseña de la base. ¿Qué escribís en la parte 7?
  *Pista:* la parte 7 de la lista de la parte 2, y la tabla del anexo.
- ¿Qué parte del traspaso no podés llenar sin haber corrido nada?
  *Pista:* las partes 1 y 4: la columna «De dónde sale» de la parte 4.
- ¿Cuándo no aplica? Cuando nadie va a continuar el sistema: un ejercicio que se descarta al terminar no necesita traspaso. Tampoco reemplaza el día a día de un equipo que sigue junto: ahí alcanza el registro de avance ([T-N7.6.4](#t-n7-6-4)).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «I5: terminado.» | «I5 · `id1-i5` · `probar.sh` 96 de 96; informe de aceptación en 1 por cuatro criterios parciales (`SALIDA-I5.md`).» |
| «La base se levanta con Docker.» | Las órdenes, desde un clon limpio, y qué se ve cuando levantó (parte 4) |
| «Clave de la base: `<valor>`.» | «La contraseña de la base va en `viales.env`, fuera del repositorio; la entrega el tutor del organismo; las variables están en `.env.example`.» |
| Un issue «revisar mapa» sin dueño | El issue con su número, su dueño saliente (el que sabe del tema) y su dueño entrante (el que lo toma) |

**Antipatrones.** Escribir el estado que se esperaba en lugar del que dio la corrida; poner el traspaso fuera de la etiqueta que se entrega, donde el que llega no lo encuentra con el código; copiar el manual técnico en lugar de remitir; escribir una clave «sólo por esta vez»; dejar issues abiertos sin dueño entrante, que nadie va a tomar (criterio de esta guía).

**Puntos clave.**
- El traspaso describe un momento: el estado del sistema cuando cambia de manos.
- Siete partes, siempre en el mismo orden, cada afirmación con su salida o su archivo.
- Lo que no funciona se declara, con su corrida, y pasa a lo pendiente.
- Lo llena el que se va, lo revisa el tutor del organismo y lo firma el que llega después de levantar el sistema.
- Las claves se ubican, nunca se escriben.

#### 7. Anexo

La plantilla es `Plantilla-Traspaso.md`, en esta guía. Cada parte, con la pregunta que la completa:

| Parte | Pregunta que la completa |
| --- | --- |
| 1 · Estado de cada incremento | ¿Qué etiqueta tiene, qué pruebas se corrieron, cuándo y qué dieron? ¿Qué defecto se conoce? |
| 2 · Decisiones y ADR | ¿Qué decisión tiene que respetar el que llega, y en qué ADR está su porqué? |
| 3 · Lo que queda por construir | ¿Qué incremento sigue, qué criterio no tiene caso, qué entregable falta? |
| 4 · Cómo se levanta desde cero | ¿Con qué órdenes, en un equipo sin nada previo, y cómo se ve que levantó? |
| 5 · Issues | ¿Qué issue sigue abierto, quién sabía de él y quién lo toma? |
| 6 · Perfiles y dueños | ¿Quién toma el perfil A, el B y el C? ¿Quién revisa cada carpeta? |
| 7 · Claves | ¿Qué archivo de claves hace falta, dónde vive, quién lo entrega y qué variables lleva, sin sus valores? |

**Lista de verificación.**
- [ ] El `TRASPASO.md` está en la raíz y dentro de la etiqueta que se entrega.
- [ ] Cada incremento de la parte 1 tiene su etiqueta y el resultado de una corrida con fecha.
- [ ] Cada defecto conocido está declarado y pasa a la parte 3 o a un issue de la parte 5.
- [ ] Cada issue abierto tiene dueño saliente y dueño entrante.
- [ ] `grep -niE 'password|contraseña|secret|token' TRASPASO.md` sólo muestra nombres de variables, nunca valores.
- [ ] Tiene la revisión del tutor del organismo y, después de levantar el sistema, la firma de recibido.

**Fuentes.** El Plan de Trabajo de la PPS, en su corte T-22: la tarea 9 y su tramo de 52 a 57 horas, como las cita EJ-N7.10 (`Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/Plan-Por-Horas-Porcion-B.md`), y el objetivo de producto 5 ([T-N7.2.3](#t-n7-2-3)). En este repositorio: `Integracion/ID-1-Compromiso-Desde-Cero/README.md` y `SALIDA-I5.md`, en la etiqueta `id1-i5`. La forma de siete partes es criterio de esta guía.

<a id="t-n7-8-2"></a>
### T-N7.8.2 Recibir: levantar desde la etiqueta y verificar antes de cambiar

Marca PPS: complementario · Escenarios: E4, E7 · Ejemplos: EJ-N7.14 (AC; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A recibir un sistema hecho: levantarlo desde la etiqueta que dice el traspaso, comprobar cada afirmación del documento y no cambiar nada hasta saber en qué estado está.

**Qué se necesita.** [T-N7.8.1](#t-n7-8-1): las siete partes del traspaso; [U-N6.5](#u-n6-5): levantar con contenedores desde cero.

Quien recibe un sistema tiene la tentación de empezar por lo que le pidieron: la funcionalidad nueva. Si cambia algo antes de haber levantado lo que recibió, ya no puede saber si una falla venía del sistema o la trajo él. Esta sección pone un orden: primero levantar, después verificar, y recién entonces decidir qué tocar. Recibir excede la PPS, que empieza de cero: por eso el tema es complementario. Para quien recibe, en cambio, es el recorrido: la ruta RL-8 lo pone de las 17 a las 24 horas.

#### 2. Definición

**¿Qué hace primero quien recibe un sistema que no construyó, antes de cambiar una sola línea?**

**Respuesta: lo levanta desde la etiqueta que dice el traspaso, en un equipo que nunca lo tuvo, corre sus pruebas y compara cada resultado con lo que el documento afirma.**

Sirve para tener un punto de partida comprobado: el estado del sistema **como lo recibió**, con sus fallas, separado de lo que vaya a hacer después. Cada afirmación del traspaso queda marcada con uno de tres valores: *verificada* (la corrida dio lo mismo), *distinta* (dio otra cosa, y se anota qué) o *no verificable* (falta algo para comprobarla, y se anota qué). Lo distinto y lo no verificable vuelven al grupo que se fue, o al tutor del organismo si el grupo ya no está, antes de firmar. Leer el código sin tocarlo es parte del mismo paso: el capítulo de la guía 1 que recorre una arquitectura que no es la propia, [U-N1.9](#u-n1-9), enseña qué preguntas hacerle. **Qué no es:** revisar el código para mejorarlo. Verificar es comprobar lo que el traspaso dice; mejorar viene después, con un issue y una rama propia.

**¿Qué hace quien recibe con una decisión del grupo anterior con la que no está de acuerdo?**

**Respuesta: la acepta o la reemplaza con un ADR nuevo que la sustituye; no edita el ADR viejo.**

Sirve para que el porqué de la decisión original no se pierda. Martin Fowler lo resume así: «Once an ADR is accepted, it should never be reopened or changed - instead it should be superseded.», es decir, un ADR aceptado no se reabre ni se cambia: se reemplaza; y el reemplazado queda marcado, «with a link to the superseding ADR», con un vínculo al que lo sustituye ([Architecture Decision Record](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html)). La guía del Servicio Digital del gobierno del Reino Unido pide lo mismo: «If a decision has been superseded by another decision, the old ADR must be clearly marked as “superseded”.» ([GDS Way, *Architecture decisions*](https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html)). Cómo se lee un ADR heredado para decidir, en [T-N1.7.4](#t-n1-7-4). **Qué no es:** reemplazar una decisión porque no se entiende. Primero se lee su contexto y sus consecuencias; si después de leerlo sigue sin convencer, se escribe el ADR nuevo.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E4 | Es el escenario mismo: «desde cero en otra computadora», hecho por alguien que no construyó el sistema | — |
| E7 | El punto de partida comprobado es la primera fila de la lista heredada ([T-N7.8.3](#t-n7-8-3)) | — |
| E1, E2 | Verificar las porciones A y B en la etiqueta recibida: el alta del tramo y la del bacheo, con sus pruebas | — |
| E3 | Si el sistema recibido ya tiene I6, se verifica con su propia prueba (en el caso, ID-3); si no, no aplica | C3: fuera del compromiso |
| E5, E6 | No aplica: la extensión opcional no está en el sistema que se entrega al cerrar el compromiso | — |

**Con C.** Con la línea C se verifica, además, que cada especificación vigente coincida con lo que el sistema hace; la que no coincide se anota como *distinta*, igual que una prueba.

#### 4. Ejemplos concretos

**EJ-N7.14 (AC; ver la apertura).** Esta sección usa la parte 4 del traspaso y su `SALIDA.md`. El traspaso avisa que en `id1-i5` el `README.md` conserva dos frases viejas, y que en `id1-i3` e `id1-i4` describe I2: quien recibe lo sabe antes de abrirlo, lee las órdenes en la rama y las corre con la carpeta en la etiqueta. Sin ese aviso, seguiría las instrucciones de I2 sobre el código de I5.

**PdC-1 (AC).** La prueba de concepto «Desde cero» (`Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/`) es la forma automática de este paso: parte de un clon limpio de `id1-i5`, se detiene si encuentra un volumen o una imagen de antes, y da `DesdeCero` 5 de 5. Su límite está declarado: las imágenes base ya estaban en el equipo. Quien recibe la corre tal cual, y compara su resultado con el de la parte 1 del traspaso.

**ID-3 (AC), como referencia.** ID-3 (`Integracion/ID-3-Tramo-En-El-Mapa/sistema/`) construyó I6 sobre `id1-i5`, con HC-10 a HC-14, y corrió desde cero el 2026-12-10. Lo hicieron los mismos autores: sirve para comparar, no prueba que el traspaso alcance. Esa prueba es otra, «continuar sin los autores», y la hace alguien que no construyó el sistema.

#### 5. Preguntas guía

- Levantaste el sistema y una prueba que el traspaso daba en verde sale en rojo. ¿Qué hacés antes de corregirla?
  *Pista:* los tres valores del primer bloque de la parte 2.
- ¿Por qué no alcanza con levantar el sistema en el equipo del grupo que se fue?
  *Pista:* la tabla «Qué la pasaría sin validar» del `README.md` de PdC-1.
- Un ADR heredado elige una tecnología que no conocés. ¿Lo reemplazás?
  *Pista:* el segundo bloque de la parte 2, y el «qué no es».
- ¿Cuándo firmás de recibido?
  *Pista:* el bloque «Quién hace qué» de [T-N7.8.1](#t-n7-8-1).
- ¿Cuándo no aplica? Cuando el que recibe es el mismo grupo que construyó, y sigue: no hay cambio de manos. Tampoco sobre una rama sin etiqueta: sin etiqueta no hay estado fijo que verificar, y lo primero es pedirla.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Empezar por la funcionalidad nueva y levantar «cuando haga falta» | Levantar desde la etiqueta, correr las pruebas y anotar el resultado antes del primer cambio |
| «Lo levanté en la máquina del grupo anterior.» | Un clon limpio, sin volúmenes ni imágenes previas, como PdC-1 |
| Editar el ADR heredado para que diga otra cosa | Un ADR nuevo que lo reemplaza, y el viejo marcado como reemplazado, con el vínculo |

**Antipatrones.** Firmar de recibido sin levantar; corregir en silencio una diferencia con el traspaso, que borra la evidencia de que el documento estaba mal; leer las instrucciones de la rama sobre el código de otra etiqueta sin saber que difieren (criterio de esta guía).

**Puntos clave.**
- Primero levantar, después verificar, recién entonces cambiar.
- Cada afirmación del traspaso queda verificada, distinta o no verificable.
- Las decisiones heredadas se aceptan o se reemplazan con un ADR nuevo; no se editan.

#### 7. Anexo

La planilla de verificación del que recibe, un renglón por afirmación del traspaso:

```markdown
| Parte | Afirmación del traspaso | Orden o archivo con que se comprobó | Resultado | Valor |
| --- | --- | --- | --- | --- |
| 1 | I5 · `id1-i5` · `probar.sh` 96 de 96 | `bash pruebas/probar.sh …` sobre una base nueva | 96 de 96 | verificada |
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Parte | ¿De qué parte del traspaso sale? |
| Afirmación | ¿Qué dice el documento, copiado sin cambiar? |
| Orden o archivo | ¿Con qué lo comprobé, en mi equipo y desde la etiqueta? |
| Resultado | ¿Qué dio? |
| Valor | ¿Verificada, distinta o no verificable? Si no es verificada, ¿qué faltó o qué cambió? |

**Lista de verificación.**
- [ ] El sistema se levantó desde la etiqueta del traspaso, en un clon limpio.
- [ ] Cada afirmación de las partes 1 y 4 tiene su renglón en la planilla.
- [ ] Lo distinto y lo no verificable se devolvió antes de firmar.
- [ ] Ningún cambio de código es anterior a la planilla.

**Fuentes.** Martin Fowler, [*Architecture Decision Record*](https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html), página del 24 de marzo de 2026, consultada el 2026-12-21. Government Digital Service, [*The GDS Way: Architecture decisions*](https://gds-way.digital.cabinet-office.gov.uk/standards/architecture-decisions.html), consultada el 2026-12-21. En este repositorio: `Integracion/Pruebas-De-Concepto/PdC-1-Desde-Cero/README.md` y `Integracion/ID-3-Tramo-En-El-Mapa/sistema/README.md`.

<a id="t-n7-8-3"></a>
### T-N7.8.3 Lo pendiente del caso como lista de trabajo heredada

Marca PPS: complementario · Escenarios: E7 · Ejemplos: EJ-N7.14 (AC; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A convertir lo que el traspaso deja pendiente en una lista de trabajo ordenada, con lo que se arregla antes de construir y la pieza del incremento siguiente que entra en las horas que hay.

**Qué se necesita.** [T-N7.8.2](#t-n7-8-2): la planilla de verificación; [U-N7.5](#u-n7-5): el Product Backlog y su orden.

La parte 3 del traspaso dice qué falta, pero no en qué orden lo va a hacer el que llega: eso depende de sus horas, de lo que encontró al verificar y de lo que el organismo necesita hoy. Esta sección toma tres fuentes, la parte 3, la parte 5 y la planilla de verificación, y las junta en el Product Backlog del grupo nuevo.

#### 2. Definición

**¿Cómo se convierte lo que dejó otro grupo en el trabajo propio, sin heredar su orden sin pensarlo?**

**Respuesta: en una lista de trabajo heredada: lo pendiente del traspaso y lo que dio distinto al verificar, como ítems del Product Backlog, ordenados primero por lo que impide confiar en el sistema y después por lo que el organismo necesita.**

Sirve para que el primer trabajo del grupo nuevo sea el que más vale. El orden, como **criterio de esta guía**, tiene tres escalones: primero, lo que dio *distinto* al verificar (el sistema no hace lo que el traspaso dice); después, los criterios sin caso o cubiertos en parte (en el caso, HC-7.3, HC-8.3, HC-9.1 y RNF-M.1); y recién entonces el incremento siguiente, del que se toma **una pieza**, no el incremento entero. Cada ítem conserva su origen («parte 3 del traspaso», «issue 12», «planilla, renglón 4») para que se pueda rastrear. El orden de la lista lo enseña [T-N7.5.2](#t-n7-5-2). **Qué no es:** la parte 3 copiada tal cual. El grupo anterior ordenó con sus horas y su contexto; el nuevo vuelve a ordenar con los suyos, y lo dice.

**¿Cuánto del incremento siguiente entra en una práctica de 60 horas que empieza con un sistema hecho?**

**Respuesta: una pieza: una historia o una parte de ella, que se integra sin romper lo anterior; el incremento entero no entra.**

La ruta de la PPS pone I6, el Bloque 1, a las 92 horas acumuladas: es la primera ampliación, por encima del compromiso. Quien recibe gasta las primeras horas en recibir (en la ruta RL-8, el traspaso, levantar y revisar los ADR ocupan de la hora 1 a la 32), y le quedan de la 33 a la 51 para construir. Por eso la ruta pide una pieza. **Qué no es:** un incremento a medias. La pieza se termina con la definición de terminado ([T-N7.5.3](#t-n7-5-3)) y se entrega en una etiqueta propia, con su traspaso.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E7 | La lista heredada es el Product Backlog del grupo nuevo, con su origen en cada ítem | C3: en el compromiso, una pieza; con Bloques, más |
| E3 | La pieza típica de quien entra por I5: una historia de I6, como HC-10 (el tramo nace sin línea y la capa no lo trae) | C3: fuera del compromiso del grupo anterior |
| E4 | Lo distinto al levantar desde cero va primero en la lista | — |
| E1, E2 | Sólo si la verificación encontró algo distinto en sus porciones | — |
| E5, E6 | No aplica: la extensión opcional no está en la lista heredada salvo que el traspaso la nombre | — |

**Con C.** Con la línea C, cada ítem de construcción nace como una especificación nueva o revisada; los defectos y los cambios chicos van sin especificación ([U-N14.4](#u-n14-4)).

#### 4. Ejemplos concretos

**EJ-N7.14 (AC; ver la apertura).** Esta sección usa las partes 3 y 5 del traspaso. La lista heredada de quien recibe `id1-i5`, en sus primeros renglones:

| Orden | Ítem | Origen |
| --- | --- | --- |
| 1 | Las instrucciones de las etiquetas: en `id1-i3` e `id1-i4` el `README.md` describe I2; en `id1-i5` quedan dos frases viejas | Parte 1 del traspaso, defecto declarado |
| 2 | HC-7.3, el panel con el nivel 1, sin caso que lo pruebe | Parte 3; informe de aceptación |
| 3 | HC-9.1 cubierto en parte por la matriz; hoy lo completa PdC-1 | Parte 3; informe de aceptación |
| 4 | Una pieza de I6: HC-10, con ID-3 como referencia de comparación | Parte 3 |
| 5 | La guía de usuario por nivel (H-1) y el manual técnico (H-2), A CONSTRUIR | Parte 3 |

El orden de los renglones 2 a 5 es ILUSTRATIVO: otro grupo, con otras horas, puede ordenarlos distinto, y lo dice.

#### 5. Preguntas guía

- El traspaso pone I7 como lo siguiente, y tu verificación encontró una prueba distinta. ¿Qué va primero?
  *Pista:* los tres escalones del primer bloque de la parte 2.
- ¿Por qué cada ítem conserva su origen?
  *Pista:* el primer bloque de la parte 2, la última oración antes del «qué no es».
- ¿Qué parte de I6 elegirías para 19 horas de construcción, y por qué esa?
  *Pista:* el segundo bloque de la parte 2 y la fila E3 de la parte 3.
- ¿Cuándo no aplica? Cuando el traspaso no deja nada pendiente, cosa rara; o cuando el organismo cambió el objetivo, y lo pendiente se vuelve a relevar desde el problema ([U-N7.2](#u-n7-2)) en lugar de heredarse.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Hacer I6.» | «HC-10 (I6): el tramo nace sin línea y la capa no lo trae; origen: parte 3 del traspaso.» |
| La parte 3 copiada en el mismo orden | La lista reordenada con lo distinto de la verificación primero, y el motivo del orden |
| Ítems sin origen | Cada ítem con la parte, el issue o el renglón de la planilla de donde sale |

**Antipatrones.** Heredar el orden sin preguntarse por qué; empezar por el incremento siguiente con defectos declarados abiertos; comprometer un incremento entero en las horas de una pieza (criterio de esta guía).

**Puntos clave.**
- La lista heredada junta la parte 3, la parte 5 y la planilla de verificación.
- Primero lo distinto, después lo cubierto en parte, después una pieza del incremento siguiente.
- Cada ítem dice de dónde sale.

#### 7. Anexo

Un ítem de la lista heredada:

```markdown
| Orden | Ítem | Origen | Escalón | Motivo del orden |
| --- | --- | --- | --- | --- |
| <n> | <historia, criterio o defecto, por su id> | <parte del traspaso, issue o renglón de la planilla> | <distinto · parcial · siguiente> | <por qué va aquí> |
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Ítem | ¿Qué es, por su id del caso? |
| Origen | ¿De qué parte del traspaso, issue o renglón de la planilla sale? |
| Escalón | ¿Es algo distinto a lo declarado, algo cubierto en parte o del incremento siguiente? |
| Motivo del orden | ¿Por qué va antes que el siguiente? |

**Lista de verificación.**
- [ ] Todo lo *distinto* de la planilla está en la lista, antes de lo nuevo.
- [ ] Cada ítem tiene origen y escalón.
- [ ] Del incremento siguiente entra una pieza que cabe en las horas, con su definición de terminado.

**Fuentes.** En este repositorio: `Integracion/ID-1-Compromiso-Desde-Cero/SALIDA-I5.md` (los cuatro criterios parciales) y `Integracion/ID-3-Tramo-En-El-Mapa/sistema/README.md` (HC-10 a HC-14). La ruta de la PPS y sus hitos, en las rutas de lectura (§6.6). El orden en tres escalones es criterio de esta guía.
