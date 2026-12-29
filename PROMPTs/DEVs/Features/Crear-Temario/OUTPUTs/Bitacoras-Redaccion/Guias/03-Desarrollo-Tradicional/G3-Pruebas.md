<a id="g3-pruebas"></a>
## Las pruebas en la línea tradicional

Marca PPS: esencial (T-N5.6.2, complementario)<!-- etapa 6: ART §5.2.1, «Las pruebas por línea»; TR-G3 §3, fila 8 -->

**Qué es.** Los capítulos anteriores bajaron el problema del organismo hasta las historias con sus criterios ([U-N7.3](#u-n7-3)), las tareas por capa ([U-N7.4](#u-n7-4)) y el backlog con su terminado ([U-N7.5](#u-n7-5)). Falta demostrar que la porción cumple. Este capítulo no enseña a probar: eso lo enseña la guía 2, que es la dueña de cada tema que aquí se usa. Lo que hace es **aplicar** esos temas a la línea B, el desarrollo tradicional, sobre la misma historia que siguió toda la guía: HC-2, el alta de un tramo con su superficie, del [caso de estudio](#cde-historias)<!-- etapa 6 -->. Cada sección resume lo que toma, lo aplica a HC-2 y remite al tema dueño.

**Para quién.** El practicante de cualquiera de los tres perfiles del Plan de Trabajo de la PPS (la práctica profesional supervisada para la que se escriben estas guías), en tres escenarios del [marco](#mr-escenarios)<!-- etapa 6 -->: E7, del problema a las tareas del equipo, que pregunta «con qué criterio de terminado» se construye; E1, el alta de un tramo; y E2, el alta de un bacheo.

**Qué deja.** Los dos campos de la plantilla de historia que quedaron para este capítulo, «Casos que demuestran cada criterio» y «Estado frente al terminado», completos para HC-2; la prueba que lleva cada tarea por capa; y de dónde sale cada campo del plan de pruebas de la porción. Se comprueba completando los mismos dos campos para HC-5, el alta del bacheo, con el informe de aceptación de la guía 2, y con el punto 1 de la definición de terminado: la demostración ante un compañero.

**Qué hay que saber antes.**
- De esta guía: [T-N7.3.4](#t-n7-3-4) (el criterio «dado, cuando, entonces»), [U-N7.4](#u-n7-4) (las tareas por capa) y [T-N7.5.3](#t-n7-5-3) (el incremento y el terminado).
- De la guía 2: [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 --> («La prueba depende de la capa»), [U-N5.6](#u-n5-6)<!-- etapa 6 --> («Del criterio al caso; terminado») y [U-N5.7](#u-n5-7)<!-- etapa 6 --> («Plan, usabilidad y defectos»). No hace falta haber corrido sus ejemplos: este capítulo lee sus salidas.

**Secciones.** [8.1 De la historia al caso](#g3-pruebas-1) · [8.2 Qué prueba lleva cada tarea](#g3-pruebas-2) · [8.3 El plan de pruebas de la línea](#g3-pruebas-3) · [8.4 Ver fallar la prueba antes de aceptarla, y cerrar con el terminado](#g3-pruebas-4)

En C1, el método, hay diferencia: en la línea C, el desarrollo guiado por especificaciones (SDD), los casos no salen de la historia sino de la especificación, y toda prueba generada con IA se ve en rojo antes de aceptarla ([T-N5.8.2](#t-n5-8-2)<!-- etapa 6 -->). Contraste con C: [U-N8.1](#u-n8-1)<!-- etapa 6 -->; las pruebas de la línea C, en [U-N8.4](#u-n8-4)<!-- etapa 6 -->: se leen como contraste, no como continuación de esta guía.

<a id="g3-pruebas-1"></a>
### 8.1 De la historia al caso

Marca PPS: esencial (la de T-N5.6.1) · complementario (la de T-N5.6.2) · Escenarios: E7, E1, E2 · Ejemplos: EJ-N7.7 (AC, ver [T-N7.3.4](#t-n7-3-4)) · EJ-N5.9 (AC, guía 2: ver [T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->) · EJ-N5.6 (E, guía 2: ver [T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->)

**Resumen.** En la línea B, el caso de prueba sale de dos lugares: de los criterios de la historia y de la tarea 8 del Plan de Trabajo, que pide «Ejecutar las pruebas de aceptación del criterio de cierre del compromiso, con cada prueba vinculada a su historia»<!-- etapa 6: FPT:L757 -->. La regla que separa los dos papeles es de la guía 2: el criterio pertenece a la historia; el caso, a la prueba. Un **caso de prueba** es la verificación instrumentada de un criterio: con qué datos, desde qué estado y qué resultado observable decide si pasó; se nombra `TC-` y un número que no cambia. La **matriz criterio → caso** es la tabla que va de cada criterio a las pruebas que lo verifican, y dice si cada una mira todo su «entonces» o sólo una parte. Las dos se definen en [T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->.

**Aplicación a la porción.** EJ-N7.7 dejó HC-2 con sus seis criterios numerados HC-2.1 a HC-2.6 y su campo «Casos que demuestran cada criterio» en blanco, «se completa en el capítulo 8». La guía 2 ya armó la matriz de HC-2 y la corrió contra la base (EJ-N5.9). El campo se llena leyendo su informe de aceptación, no adivinando. Los niveles nombran las capas de la guía 1 (Domain, Application, la API) y PostGIS, la extensión geográfica de PostgreSQL, la base del caso:

| Criterio | Caso que cubre todo el «entonces» | Nivel | Resultado en el informe | Vista en rojo |
| --- | --- | --- | --- | --- |
| HC-2.1 | TC-201, con una prueba nueva de EJ-N5.9 | integración: API y PostGIS | pasó | no; la de la guía 1 (EJ-N3.3) sí, pero cubre una parte |
| HC-2.2 | TC-202 | integración: API y PostGIS; unitaria de Application | pasó | sí, en la guía 1 (EJ-N1.13 y EJ-N3.3) |
| HC-2.3 | TC-203, con una prueba nueva de EJ-N5.9 | integración: API y PostGIS | pasó | sí, en la guía 2 (EJ-N5.9, falla D1) |
| HC-2.4 | TC-205, el destino igual al origen | unitaria: Domain | pasó | sí, en la guía 2 (EJ-N5.9, falla D2) |
| HC-2.5 | TC-206 y TC-207, con pruebas nuevas de EJ-N5.9 | integración: API y PostGIS | pasó | sí, en la guía 2 (EJ-N5.9, fallas D3 y D4) |
| HC-2.6 | TC-208 | integración: API y PostGIS; unitaria de Application | pasó | sí, en la guía 1 (EJ-N1.17 y EJ-N3.3) |

La última columna dice si la prueba que cubre todo se vio fallar alguna vez en las `SALIDA.md` de los ejemplos; por qué importa está en [8.4](#g3-pruebas-4).

La fila de HC-2.4 muestra por qué el criterio no se toca. Las pruebas de TC-204 rechazan un destino *menor* que el origen y no prueban el *igual*; lo cubre TC-205. La falla provocada A de EJ-N7.7 cambia «igual o menor» por «menor» en una copia del criterio: la historia sigue pareciendo correcta, pero «deja de pedir que se rechace el tramo de largo cero», y TC-205 se queda sin criterio que demostrar. La verificación de EJ-N7.7 lo detecta porque compara el texto con el del caso palabra por palabra.

Cuando el pedido llega sin historia escrita, los criterios hay que deducirlos antes de escribir casos: es la lectura complementaria [T-N5.6.2](#t-n5-6-2)<!-- etapa 6 -->. En el caso no hace falta, porque las nueve historias llegan dadas.

**Dónde se aprende.** [T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->: el caso, la matriz y la prueba que cubre todo el criterio. [T-N5.6.2](#t-n5-6-2)<!-- etapa 6 -->: del pedido contado en desorden a los criterios.

**Para comprobarlo.** Completá el campo «Casos que demuestran cada criterio» de HC-5 (cuatro criterios). *Pista:* `Informe-De-Aceptacion.md` de EJ-N5.9, sección 3, los bloques HC-5.1 a HC-5.4; tomá sólo las filas que dicen «todo».

**Fuentes.** En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.7-Historias-Tramo-Bacheo/` (`Historias-Tramo-Bacheo.md`; `SALIDA.md`, «Falla provocada A»)<!-- etapa 6: revisión al confirmar -->; `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/` (`Informe-De-Aceptacion.md`, corrida del 2026-12-10, en `00047e9`). *Test Cases* de Lab-Documentos, en el repositorio público `hdcm-dev/Lab-Documentos`, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Cases.md`, en `82b2fe1`, consultado el 2026-12-09, por [T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->.

<a id="g3-pruebas-2"></a>
### 8.2 Qué prueba lleva cada tarea

Marca PPS: esencial (la de T-N5.1.4) · Escenarios: E7, E1 · Ejemplos: EJ-N7.9 (AC, ver [T-N7.4.2](#t-n7-4-2))

**Resumen.** En [U-N7.4](#u-n7-4), cada tarea de una historia dice «está hecha cuando» pasa una prueba. Qué clase de prueba es la decide la capa donde vive lo que la tarea construye: la guía 2 lo vuelve regla en [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->, «la pregunta de cada prueba se contesta en la capa más adentro donde vive lo que pregunta». Una **unitaria** prueba una pieza sola, sin base ni red; una prueba de **integración** junta piezas reales, en el mismo proceso o contra la base. En la línea B, la prueba se escribe junto con el código de la tarea, y no al final de la historia.

**Aplicación a la porción.** Las cinco tareas por capa de HC-2 que dejó EJ-N7.9 (la tabla entera, en [T-N7.4.2](#t-n7-4-2)), con la prueba que les da la tabla de [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->:

| Tarea de EJ-N7.9 | Capa | Prueba que lleva | Dónde se aprende |
| --- | --- | --- | --- |
| HC-2-t1, las reglas del tramo | Dominio | Unitaria pura: entrada y salida, sin dobles | [U-N5.2](#u-n5-2)<!-- etapa 6 --> (EJ-N5.7) |
| HC-2-t2, el caso de uso del alta | Aplicación | Unitaria con dobles de los puertos: objetos de prueba que ocupan el lugar de lo que el caso de uso pregunta afuera, como la base | [T-N5.2.2](#t-n5-2-2)<!-- etapa 6 --> |
| HC-2-t3, guardar y preguntar por la ruta | Infraestructura y base | Integración contra PostgreSQL con PostGIS real | [U-N5.4](#u-n5-4)<!-- etapa 6 --> (EJ-N5.8) |
| HC-2-t4, publicar el alta | API | Integración en proceso, contra la base en contenedor: la aplicación arrancada dentro de la prueba | [U-N5.3](#u-n5-3)<!-- etapa 6 --> |
| HC-2-t5, la pantalla del alta | Panel | bUnit, que prueba el componente sin navegador, o de punta a punta (E2E) | [U-N5.5](#u-n5-5)<!-- etapa 6 --> |

El orden de la tabla es el del terminado del Plan, puntos 2 y 3, que cita [T-N7.4.2](#t-n7-4-2): la regla con sus unitarias, después la API con su prueba de integración, y por último la pantalla<!-- etapa 6: FPT:L1555-L1567 -->. Las tareas de cierre (t6 a t8) no llevan una prueba de capa: t6 es la aceptación ([8.4](#g3-pruebas-4)).

La tabla de 8.1 lo confirma desde el otro lado: los seis criterios de HC-2 quedaron demostrados con pruebas de Domain, de Application y de la API contra la base, y el informe de EJ-N5.9 no leyó ninguna suite del panel. Las pruebas de t5 miran los mismos criterios desde la pantalla (EJ-N7.9: «Los seis, vistos por la persona de carga»), pero la aceptación no las necesitó: ningún criterio pidió la pantalla. La prueba que cubre todo quedó en Domain (HC-2.4), en Application (HC-2.2 y HC-2.6) o en la API con la base (HC-2.1, HC-2.3 y HC-2.5).

**Dónde se aprende.** [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->: la tabla capa → prueba, y por qué en el esquema clásico la misma regla sólo se prueba con base.

**Para comprobarlo.** ¿Qué prueba lleva la tarea de HC-5 que comprueba que el bacheo cae dentro del tramo, y en qué capa vive esa regla? *Pista:* la fila E2 de la parte 3 de [T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->.

**Fuentes.** En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/TAREAS-HC-2.md`, secciones 3 y 4<!-- etapa 6: revisión al confirmar -->; `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/Informe-De-Aceptacion.md`, «Suites leídas», en `00047e9`.

<a id="g3-pruebas-3"></a>
### 8.3 El plan de pruebas de la línea

Marca PPS: esencial (la de T-N5.7.1 y T-N5.7.2) · Escenarios: E7, E1, E2 · Ejemplos: EJ-N7.8 (AC, ver [T-N7.5.1](#t-n7-5-1)) · EJ-N7.10 (AC, ver [T-N7.7.2](#t-n7-7-2)) · EJ-N5.6 (E, guía 2: ver [T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->; aquí, *Test Plan*) · el plan modelo de [T-N5.7.1](#t-n5-7-1)<!-- etapa 6 --> (ILUSTRATIVO)

**Resumen.** El plan de pruebas contesta, antes de probar, qué se prueba en cada nivel, qué se decidió no probar y quién lo aceptó, y cuándo se puede decir que la prueba terminó. Se escribe en una página con `Plantilla-Plan-De-Pruebas.md`, que es de la guía 2 y se comenta en [T-N5.7.1](#t-n5-7-1)<!-- etapa 6 -->. En la línea B, el plan se escribe con las historias del compromiso y se ejecuta al cierre del compromiso. La tarea 8 del Plan de Trabajo reparte el trabajo entre «los tres, cada uno sobre su porción; B, como referente de pruebas»<!-- etapa 6: FPT:L765 -->: esa B es el perfil B del practicante, no la línea B ([marco, §4](#mr-actores)<!-- etapa 6 -->).

**Aplicación a la porción.** Cada campo de la plantilla sale de algún lugar. Cuatro, y la usabilidad que cruza dos, salen de lo que ya dejó esta guía:

| Campo del plan | De dónde sale en la línea B |
| --- | --- |
| 1. Alcance y porción | Las historias que el Product Backlog pone en el compromiso (EJ-N7.8, ver [T-N7.5.1](#t-n7-5-1)), por id y sin copiar sus criterios |
| 2. Niveles | La tabla de [8.2](#g3-pruebas-2), más la aceptación y la usabilidad |
| 4. Entrada y salida | La salida es el informe de aceptación con todas las historias «aceptada»; el terminado se mira aparte ([8.4](#g3-pruebas-4)) |
| 5. Casos por criterio | La matriz de [8.1](#g3-pruebas-1): el plan remite a ella y no lista casos |
| Usabilidad, en 2 y 4 | La que pide la tarea 8: «una prueba de usabilidad guiada breve —una tarea: dar de alta un tramo y un bacheo— con un usuario de carga del organismo»<!-- etapa 6: FPT:L757-L759 -->, conducida como en [T-N5.7.2](#t-n5-7-2)<!-- etapa 6 --> |

Otros tres salen del Plan y de la guía 2. El entorno (campo 6) es el del informe de EJ-N5.9: el SDK que fija `global.json` (10.0.403 en esa corrida) y la imagen `postgis/postgis:18-3.7`. Los defectos (campo 7) van donde los pide la tarea 8: «registrar en el gestor de incidencias los defectos encontrados y su solución»<!-- etapa 6: FPT:L761-L762 -->, con el registro de EJ-N5.10 ([T-N5.7.2](#t-n5-7-2)<!-- etapa 6 -->). Las métricas (campo 8) son las que define la tarea 4 del Plan, verificadas como en [T-N5.7.3](#t-n5-7-3)<!-- etapa 6 -->.

Las exclusiones (campo 3) y las firmas (campo 9) no salen de esta guía: las decide el equipo y las acepta el tutor de la entidad, por criterio de la guía 2. La usabilidad no es una exclusión del equipo. Si un contraste no se sostiene, los dos tutores pueden trasladar al Bloque 1 «la prueba de usabilidad, que se reemplaza por una revisión guiada de las pantallas con el tutor de la entidad»<!-- etapa 6: FPT:L1950-L1953 -->: es un traslado que pacta el Plan, y es el riesgo R-2 de EJ-N7.10. El plan lleno de las porciones del tramo y del bacheo está en la parte 4 de [T-N5.7.1](#t-n5-7-1)<!-- etapa 6 -->. Es ILUSTRATIVO, y no se copia aquí.

El plan tiene fecha. En el plan por horas de la porción B (EJ-N7.10, ver [T-N7.7.2](#t-n7-7-2)), la aceptación y la usabilidad breve caen entre las 46 y las 49 h, antes del Encuentro 3, a las 51 h, donde se valida el compromiso. El plan se firma antes de la primera corrida de la porción, así que llega mucho antes de las 46 h.

**Dónde se aprende.** [T-N5.7.1](#t-n5-7-1)<!-- etapa 6 -->: el plan de una página y sus campos. [T-N5.7.2](#t-n5-7-2)<!-- etapa 6 -->: la usabilidad breve y el registro de defectos (EJ-N5.10, AC, guía 2).

**Para comprobarlo.** En el plan de tu porción, ¿qué fila de la sección 4 deja de cumplirse si queda abierto un defecto mayor, y quién puede firmar la excepción? *Pista:* «Leído contra los informes que ya corrieron», en la parte 4 de [T-N5.7.1](#t-n5-7-1)<!-- etapa 6 -->.

**Fuentes.** `Plantilla-Plan-De-Pruebas.md`, de la guía 2 ([T-N5.7.1](#t-n5-7-1)<!-- etapa 6 -->). *Test Plan* de Lab-Documentos, en el repositorio público `hdcm-dev/Lab-Documentos`, `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Plan.md`, en `82b2fe1`, consultado el 2026-12-09. En este repositorio: `Ejemplos/03-Tradicional/EJ-N7.8-Backlog-Priorizado/` y `Ejemplos/03-Tradicional/EJ-N7.10-Gantt-Encuentros/Plan-Por-Horas-Porcion-B.md`, sección 2<!-- etapa 6: revisión al confirmar -->.

<a id="g3-pruebas-4"></a>
### 8.4 Ver fallar la prueba antes de aceptarla, y cerrar con el terminado

Marca PPS: esencial (la de T-N5.2.1, T-N5.6.3 y T-N5.6.4) · Escenarios: E7, E1, E2 · Ejemplos: EJ-N5.9 (AC, guía 2: ver [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->) · EJ-N7.9 (AC, ver [T-N7.4.2](#t-n7-4-2))

**Resumen.** Dos controles cierran la historia. El primero: una prueba en verde no demuestra nada hasta que se la vio fallar, rompiendo a propósito lo que verifica; la plantilla del caso de prueba ([T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->, anexo) lo pide en su campo «Vista en rojo», que enseña [U-N5.2](#u-n5-2)<!-- etapa 6 -->. El segundo: una historia **aceptada** cumple sus criterios; una historia **terminada** cumple, además, los seis puntos de la definición de terminado del Plan, que [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 --> cita enteros. Sólo el punto 1 habla de los criterios.

**Aplicación a la porción.** *Ver fallar.* En la corrida de EJ-N5.9, la prueba que se vio fallar es la de HC-5: sin la regla del rango del bacheo, la API acepta el km 13 y fallan los casos de TC-502 (falla provocada C). En HC-2, las pruebas que cubren HC-2.2 y HC-2.6 se vieron fallar en la guía 1 (la última columna de [8.1](#g3-pruebas-1)); la prueba nueva de TC-201, la que cubre todo HC-2.1, todavía no. Las de HC-2.3, HC-2.4 y HC-2.5 (TC-203, TC-205, TC-206 y TC-207) se vieron fallar en la falla provocada D de EJ-N5.9, un cambio de una línea por caso en una copia (`SALIDA.md`, corrida del 2026-12-10). Sin «RN, RH o RI» en el mensaje, TC-203 falla y las dos pruebas de la cadena que cubren una parte siguen en verde, porque no miran el mensaje; con `<` en lugar de `<=`, falla TC-205 y TC-204 sigue en verde; sin `[Required]` en la progresiva de destino, o sin el catálogo de superficies, TC-206 y TC-207 fallan con un 500 en lugar del 400. Así se cumple, para cinco de los seis criterios, el de la guía 2: «Cada prueba que cubre todo se vio fallar alguna vez» ([T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->, lista de control). La parte «sin guardar nada» de TC-206 y TC-207 no se vio fallar sola: el 500 corta el caso antes. TC-203 es el ejercicio de abajo: la falla D1 es una respuesta.

*Cerrar.* El campo «Estado frente al terminado» de HC-2, leído de `Definicion-De-Terminado.md` de EJ-N5.9 y cruzado con las tareas de cierre de EJ-N7.9:

| Punto | Estado de HC-2 | Tarea que lo cierra (EJ-N7.9) |
| --- | --- | --- |
| 1. Criterios, demostrados ante un compañero | Los seis cumplen; la demostración, pendiente | HC-2-t6 |
| 2. Regla en aplicación, con unitarias | Cumple | HC-2-t1, HC-2-t2 |
| 3. API con prueba de integración; después, la pantalla | Cumple | HC-2-t3 a HC-2-t5 |
| 4. Revisada, integrada y levantada desde cero | No se puede mostrar desde el repositorio | HC-2-t7 (el arranque es HC-9) |
| 5. Fecha y autor en toda escritura | No cumple en este paso | Ninguna: lo pide HC-8, en la etapa I4 del caso ([marco, §5](#mr-incrementos)<!-- etapa 6 -->) |
| 6. Documentación y registro de avance | Parcial | HC-2-t8 |

HC-2 queda **aceptada y no terminada**. Lo que falta coincide con las tareas de cierre de EJ-N7.9 y con otra historia, HC-8: la tabla de tareas ya lo anticipaba. «No se puede mostrar desde el repositorio» no quiere decir que no se haya hecho: quiere decir que la lista no lo demuestra.

La demostración del punto 1 no es la del Encuentro 3. La del punto 1 es de una historia, ante un compañero (HC-2-t6). La del Encuentro 3, a las 51 h, muestra el compromiso entero a los dos tutores, que lo validan contra el criterio de cierre (EJ-N7.10; [T-N7.6.5](#t-n7-6-5)).

**Dónde se aprende.** [T-N5.2.1](#t-n5-2-1)<!-- etapa 6 -->: ver una unitaria en rojo y volverla a verde (EJ-N5.7). [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->: los seis puntos con su evidencia. [T-N5.6.4](#t-n5-6-4)<!-- etapa 6 -->: el informe de aceptación. En esta guía, [T-N7.5.3](#t-n7-5-3) usa el mismo terminado para el incremento.

**Para comprobarlo.** ¿Qué cambio de una línea pondría en rojo TC-203, y qué tendría que decir la prueba al fallar? *Pista:* el campo «Vista en rojo» de `Plantilla-Caso-De-Prueba.md` ([T-N5.6.1](#t-n5-6-1)<!-- etapa 6 -->), y la falla C de [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 --> como modelo. ¿Cuándo no aplica la lista de terminado? *Pista:* a qué se aplica, según la primera línea de la definición en [T-N5.6.3](#t-n5-6-3)<!-- etapa 6 -->, y qué es TT-1, el esqueleto ([T-N7.4.1](#t-n7-4-1)).

**Fuentes.** En este repositorio: `Ejemplos/02-Pruebas/EJ-N5.9-Matriz-Y-Aceptacion/` (`Definicion-De-Terminado.md`; `SALIDA.md`, paso 5), en `00047e9`; `Ejemplos/03-Tradicional/EJ-N7.9-Tareas-Por-Capa/TAREAS-HC-2.md`, sección 3<!-- etapa 6: revisión al confirmar -->.
