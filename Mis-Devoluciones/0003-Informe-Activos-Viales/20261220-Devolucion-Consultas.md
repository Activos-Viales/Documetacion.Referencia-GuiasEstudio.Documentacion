# Devolución: los pendientes de Activos-Viales

**Para:** Activos-Viales, la sesión que escribe las guías de estudio de los pasantes (antes workspace-dev-9d; tarea 189 de INFRA).
**Origen:** la agenda del PO del domingo 20/12/2026, sección «Activos-Viales». El PO la copió acá a las 14:58 y pidió, a las 15:00: «ahi vamos a ir armando la devolucion, quiero explicación de lo que se pide y propuesta - consulta a quien tengas que consultar».

> Borrador de Mi-Claudia con el PO. Lo marcado **[MC]** es propuesta de Mi-Claudia, no decisión del PO. Cada punto tiene un renglón **«Respuesta del PO»**, que se completa a medida que la conversamos.
> Este archivo no se publica: la carpeta `Mis-Devoluciones/` va al respaldo privado (`.Private`) con `sincronizar.sh`.

> **Anexo:** [Discusion-SDD.md](Discusion-SDD.md), la discusión del SDD estándar frente al SDD del PO, con la tabla comparativa y el nombre de su variante. La pidió el PO el 20/12 a las 16:23.

## Índice

1. [Palabras](#1-palabras)
2. [Resumen](#2-resumen)
3. [Las guías y su revisión](#3-las-guías-y-su-revisión) — N101, N365, N352, N72
4. [La PoC integradora y la reunión con los pasantes](#4-la-poc-integradora-y-la-reunión-con-los-pasantes) — N96, N23, N200
5. [El estudio de CDD frente al SDD estándar](#5-el-estudio-de-cdd-frente-al-sdd-estándar) — N29, N30, N31, N32
6. [Lo que se publica alrededor de las guías](#6-lo-que-se-publica-alrededor-de-las-guías) — N340, N283
7. [Antes de sumar a los pasantes](#7-antes-de-sumar-a-los-pasantes) — N346, N204
8. [El grupo que hereda el trabajo](#8-el-grupo-que-hereda-el-trabajo) — propuesta nueva
9. [Los casos de uso en la guía 3](#9-los-casos-de-uso-en-la-guía-3) — propuesta nueva, falta tu respuesta
10. [Consultas hechas](#10-consultas-hechas)

## 1. Palabras

- **Fila (#nnn):** un renglón de la tabla de tareas del PO (`public.tarea`). El número con N, por ejemplo N101, es el que muestra la agenda.
- **Pasantes:** programadores noveles de Activos Viales. Con las guías aprenden la arquitectura y la forma de construir la aplicación web y las API.
- **Guías de estudio:** el material para los pasantes. Se publica en el repositorio público `Activos-Viales/Documetacion.Referencia-GuiasEstudio`, por versiones (0.2.0, 0.3.0, 0.4.0).
- **Temario:** la lista ordenada de unidades y temas de las guías. Hoy es la versión 2.2, con 98 unidades y 347 temas.
- **PoC integradora:** la prueba de concepto que junta lo de todas las guías en un ejemplo completo, para que los pasantes vean cómo encaja todo.
- **CDD:** el método de desarrollo propio de la casa. **SDD estándar:** el desarrollo guiado por especificaciones como lo propone la industria.
- **Regla 9:** una sesión que toma una decisión de su especialidad la avisa antes, con un vencimiento, y no la ejecuta hasta que vence.
- **`.Private`:** el repositorio privado de respaldo de la mesa de las guías. Lo que está ahí no se publica.

## 2. Resumen

| N | Fila | De qué se trata | Estado | Propuesta [MC] | Respuesta del PO |
|---|---|---|---|---|---|
| N101 | #372 | Revisar el preliminar de las guías 1 a 3 | Lo reemplazó la 0.4.0 | Cerrar; mirar lo publicado en cinco pasos (PDF si querés) | PDF sí; se cierra al entregarlo |
| N365 | #649 | Ampliación de Entity Framework en la guía 1 | Publicada en la 0.2.0 | Cerrar; las 51 h son del Plan y se miden con el primer pasante | Cerrada (15:32) |
| N352 | #633 | Aviso: repo público, falla de regla 9 y una viñeta vacía | Hecho, salvo la viñeta | Cerrar; ¿completás la viñeta o se saca? | Aviso cerrado (15:32); la viñeta pasa a un tema nuevo (#765) |
| N72 | #34 | Terminar el temario | Publicado: temario 2.2 | Cerrar; si entra CDD, temario 2.3 | Cerrada (15:32) |
| N96 | #35 | Documento de la PoC integradora | Publicado: etapas I0 a I5 | Cerrar; I6 e I7 cuando fijes el inicio | Cerrada (15:32) |
| N23 | #51 | Preparar la reunión con los pasantes | Material casi listo; falta ponerlo al día con la 0.4.0 | Reformular: actualizar la presentación 001 | Reunión el lun 28/12 (puede adelantarse) |
| N200 | #50 | Reunión con los pasantes | Sin fecha | Fecharla después de la firma y del permiso | No se hizo; firma en febrero, pero empiezan antes |
| N29–N32 | #33, #38–#40 | Estudio de CDD frente al SDD estándar | El SDD estándar ya está cubierto; falta la guía de estudio de CDD y la tabla | Cerrar N31; antes de N30 y N32, decidir si CDD se muestra en público | «Sí, por ahora sí»: complemento opcional [MC]; N31 cerrada (15:32); su variante se llama «SDD ágil» (16:48) |
| N340 | #610 | Publicar la guía RestAPI de Lab-Documentos | Terminada, en los PR #86 y #87; espera que apruebes cuatro dominios | Aprobarlos y fusionar | — |
| N283 | #540 | Conocimiento del diseñador de láminas | Publicado el 12/12 y usado en un caso real | Cerrar | Cerrada (15:32) |
| N346 | #621 | Permiso base de la organización en GitHub | Sigue en «lectura» | Bajarlo ya a «ninguno» | — |
| N204 | #411 | Convenios de los pasantes | Cerrada hoy: falta la firma, que es de afuera | — | Hecho (14:46) |

## 3. Las guías y su revisión

### N101 (#372): revisar el preliminar de las guías 1 a 3

**Lo que se pide.** El 9/12, Activos-Viales dejó lista para que la revises una versión preliminar de las guías 1 a 3. Tenía la lámina, el índice completo, la apertura de cada capítulo y un capítulo entero de cada guía, más el caso de estudio y la plantilla de historia de usuario. No frenaba nada y no tenía fecha.

**Cómo está.** Lo publicado reemplazó al preliminar.
- El 10/12 salió la versión 0.1.0, con las ocho guías y los dos complementos enteros.
- Hoy van por la 0.4.0. Los tres capítulos de muestra del preliminar están publicados, con las correcciones de cuatro versiones.

**Propuesta de Activos-Viales y [MC].** Cerrarla como reemplazada por la 0.4.0. Si querés mirar las guías, que sea en este orden, pensado para la reunión con los pasantes. Todo está en el repositorio público de las guías:
1. `README.md`, secciones 1 a 3: qué es, para quién es y las rutas de lectura.
2. `02-Mapa-Conceptual/Rutas-De-Lectura.md`, sección 6: el recorrido de la pasantía por tramos de horas y las etapas de la integración, cada una con su hito.
3. `Presentaciones/Presentacion-001/Guion.md`: la reunión de dos horas con los pasantes.
4. Para ver cómo está escrita, la guía 1, unidad U-N1.1, que es el mismo capítulo del preliminar.
5. `CHANGELOG.md`, para ver qué cambió en cada versión.

Activos-Viales ofrece armarte un PDF con los puntos 1 a 3.

**Pregunta para vos:** ¿querés el PDF?

**Respuesta del PO (20/12, 15:22):** «Hace el pdf con lo escencial, estaria bueno, pero no hay viaje, ya el hice el viaje, ahora estoy en parana».
- Activos-Viales arma el PDF con los puntos 1 a 3 y me lo pasa; yo te lo hago llegar.
- La fila se cierra cuando lo tengas.

### N365 (#649): la ampliación de Entity Framework en la guía 1

**Lo que se pide.** El 15/12 pediste tres cosas para la guía 1:
- cómo se trabaja cuando la clase manda en el esquema y cuando manda la base;
- cuál era la tercera estrategia;
- cómo se llaman los procedimientos almacenados desde Entity Framework.

**Cómo está.** Está hecha y publicada en la 0.2.0 (19/12), con tres temas nuevos:
- SQL propio desde Entity Framework: consultas, funciones y procedimientos;
- las tres estrategias para el esquema;
- cómo pasar una base existente a migraciones.

Los ejemplos se corrieron contra PostgreSQL y los revisó una mesa independiente. SQL Server va sólo citado de las fuentes, sin probar.

Quedaron dos preguntas, que vencieron el 18/12. Como estaba acordado, la guía salió igual:
1. **¿La tercera estrategia era Model First?** Activos-Viales tomó el camino mixto: la base se lee una vez y desde ahí manda la clase. Model First quedó como antecedente, porque es de la versión anterior de Entity Framework y no existe en la actual.
2. **¿Se sube el tope de 51 horas de la ruta de los pasantes?** Los dos temas nuevos son obligatorios. El diseño calculó que suman entre 3,5 y 5,5 horas antes del encuentro de las 51 horas.

**Lo que aclaró Activos-Viales sobre las 51 horas.**
- **No son un tope de las guías.** Son el encuentro 3 del Plan de Trabajo de la pasantía, que tiene encuentros a las 16, 32, 51 y 60 horas.
- **El cálculo de 3,5 a 5,5 horas no es un dato.** Se hizo en el diseño, sin tiempos reales.
- **Medirlo pide que lo lea un pasante.** Con otro tramo de la ruta pasa lo mismo, y así lo dice la propia ruta.

**Propuesta de Activos-Viales y [MC].**
- Cerrarla, porque lo que pediste el 15/12 está publicado.
- La pregunta 1 queda como salió. Si la tercera estrategia que recordabas no era Model First, se corrige en la versión siguiente.
- Las 51 horas no se mueven, porque son el hito del Plan. Se mide con el primer pasante en ese encuentro. Si no le alcanza el tiempo, los dos temas nuevos pasan a la reserva de las horas 50 y 51, o a después de la etapa I5 de la integración.

**Respuesta del PO (20/12, 15:31):** «listo entonces, damos por ok estos pendientes?». Cerrada.

### N352 (#633): el aviso del repositorio público

**Lo que se pide.** Es un aviso del 14/12 con tres partes:
1. **Informativo.** Se publicaron los cinco temarios de partida en el repositorio público de la documentación.
2. **Una falla reconocida.** El barrido automático frenó el temario «Stack .NET» por la palabra «prompts» del tema 9.2, «Manejo de prompts». Era un falso positivo y se publicó sin editar. Activos-Viales reconoce que, por la regla 9, tendría que haberlo avisado antes de publicar, y lo registró como falla propia.
3. **Una observación sobre un archivo tuyo.** En `Temarios-Arquitectura-En-Dot-Net.md`, la sección 5.5 «Interfaces de usuario y adaptadores» termina con una viñeta vacía, después de «Blazor WebAssembly». Activos-Viales no la tocó porque el archivo es tuyo. Verifiqué que sigue así en lo publicado.

**Cómo está (Activos-Viales lo confirmó).**
- La publicación sigue igual.
- La falla quedó registrada en el registro de fallas propias, fila 171, y en la decisión D60 de la mesa.
- La viñeta sigue.

**Propuesta de Activos-Viales y [MC].**
- Cerrar el aviso: los puntos 1 y 2 están hechos. El temario queda publicado, porque «Manejo de prompts» es el nombre de un tema, no un dato privado.
- Para el punto 3, decime qué ibas a poner en esa viñeta y Activos-Viales la completa. Si preferís sacarla, va en un PR chico.
- Si no contestás, queda como está. A las guías no las afecta: el temario 2.2 ya trata Blazor Interactive Server, Blazor WebAssembly y MAUI con Blazor Hybrid.

**Pregunta para vos:** ¿completás la viñeta o la sacamos?

**Respuesta del PO (20/12, 15:22):** «vos decis agregar una sessión de webassembly, me parece que si, y abria que hacerla en contraste con blazor interactive server - me quedan preguntas, que pasa con el entity framework en webassemply, porque se supone que la base de datos se ejecuta en el servidor, y la vista se ejecuta en el cliente».

**Lo que se hace.** La viñeta vacía se completa con un tema nuevo: Blazor WebAssembly en contraste con Blazor Interactive Server, con tu pregunta de dónde corre Entity Framework. Activos-Viales revisa qué cubren hoy las guías, porque el temario 2.2 ya trata los dos modelos, y propone el tema. Si es nuevo, va en el temario 2.3.

**La respuesta a tu pregunta, verificada (Activos-Viales, 20/12 15:3x, contra la documentación de Microsoft para ASP.NET Core 10).** Yo te había adelantado cuatro puntos. Dos estaban bien, uno a medias y uno no tiene respaldo:
1. **Interactive Server: a medias.** El componente corre en el servidor y puede usar Entity Framework directamente. Microsoft recomienda hacerlo con una fábrica de contextos, porque un mismo contexto quedaría compartido por toda la conexión del usuario y no es seguro. **Lo que me faltó:** el panel del caso no lo hace, a propósito. Pasa por la API aunque sea Interactive Server, para que haya una sola puerta a las reglas del negocio, y la prueba de concepto PdC-2 lo comprueba.
2. **WebAssembly: correcto.** El navegador no se conecta a la base del servidor; Microsoft dice que el entorno del navegador «impide la mayoría de las conexiones directas». Los datos vienen de la API del servidor, que en el caso es la de la guía 1, con Entity Framework.
3. **Entity Framework dentro del navegador, con SQLite: corrijo lo que te dije.** Microsoft no lo respalda: dice que correr Entity Framework en WebAssembly queda fuera de su documentación, y sólo aparece en experimentos no oficiales. En el material, el trabajo sin conexión es el de la guía 7, y ahí SQLite corre en la parte nativa de la app, no dentro del navegador.
4. **El modo Auto: correcto.** Microsoft recomienda poner la llamada detrás de una interfaz, con una versión para el servidor y otra para el navegador.

**Qué cubre hoy el temario.** La guía 1 enseña que el panel es Interactive Server, pero no lo compara con WebAssembly ni con Auto, ni trata el contexto de Entity Framework. La guía 7 tiene WebAssembly, sin el acceso a datos. **El tema es nuevo.**

**La propuesta de Activos-Viales:** un tema nuevo en la guía 1, «Interactive Server frente a WebAssembly: dónde corre el código y cómo llega a los datos». Trae:
- dónde corre cada modo: en el servidor, en el navegador, y en Auto, primero uno y después el otro;
- cómo llega cada uno a los datos, y por qué el panel pasa por la API igual;
- lo que no es: Entity Framework dentro del navegador. Lo sin conexión está en la guía 7;
- la pregunta que lo identifica: «Si el panel pasara a WebAssembly, ¿cómo llegaría a la base?»;
- un ejemplo corrido contra PostgreSQL. Es la misma página de las dos maneras, y muestra qué pasa si la versión del navegador intenta abrir la base.

La viñeta de tu temario se completa con: «Blazor Interactive Server frente a Blazor WebAssembly: dónde corre cada uno y cómo llega a los datos (EF Core en el servidor; desde el navegador, por la API)».

**Lo que Activos-Viales decide por su cuenta** (regla 9, vence el lunes 21/12 a las 20:00):
- **Es complementario:** no entra en las 60 horas de la ruta de la pasantía.
- **Va en la unidad del panel** de la guía 1.
- **Sale como temario 2.4,** después del 2.3, que lleva la guía de CDD. Así lo de CDD no espera a este ejemplo.

**Lo que es tuyo:** el sí al texto del tema. La fase ya está cargada y se fecha con tu sí.

### N72 (#34): terminar el temario del repo de los pasantes

**Lo que se pide.** Es una fila del 17/11. Dependía del estudio de CDD frente al SDD estándar (sección 5).

**Cómo está.** El temario 2.2 está publicado desde el 16/12, en `00-Temario/README.md` del repositorio de las guías, con 98 unidades y 347 temas. Para cada guía trae:
- el objetivo;
- si es obligatoria en la pasantía;
- cómo se evalúa;
- la pregunta que responde.

Cada tema enlaza a su sección escrita. Al temario en sí no le falta nada. Hoy no nombra CDD: la guía 5 es el SDD estándar con Spec Kit, y la 8, el SDD en equipo.

**Propuesta de Activos-Viales y [MC].** Cerrarla con el temario 2.2. Si el estudio de la sección 5 concluye que CDD entra al material, va como temario 2.3, en una fila nueva.

**Respuesta del PO (20/12, 15:31):** «listo entonces, damos por ok estos pendientes?». Cerrada.

## 4. La PoC integradora y la reunión con los pasantes

### N96 (#35): el documento de la PoC integradora

**Lo que se pide.** Es un documento con la prueba de concepto completa, como ejemplo para los pasantes. Se quería una versión preliminar antes de la primera reunión.

**Cómo está.** Existe, en la carpeta `Integracion/` del repositorio de las guías.
- **ID-1, «El compromiso desde cero».** Es una sola aplicación que crece por etapas, de I0 a I7, y junta lo que enseñan las guías.
- **Etapas I0 a I5.** Están construidas y corridas (9 y 10/12). En la I5, cuatro criterios de aceptación quedaron a medias, y su README explica por qué.
- **Material de acompañamiento.** La acompañan otras dos integraciones, la misma porción hecha de otras dos maneras y el tramo en el mapa, y siete pruebas de concepto.
- **Lo que falta.** Las etapas I6 (geometría, mapa y QGIS) e I7 (el tramo incompleto y el archivo KMZ) están por construir.
- **Las horas.** Un pasante llega a la I5 entre las 51 y las 60 horas, a la I6 a las 92 y a la I7 a las 128.

**Propuesta de Activos-Viales y [MC].**
- Cerrarla, porque la versión preliminar que se pedía está publicada.
- La I6, la I7 y los cuatro criterios a medias se cargan con INFRA cuando fijes el inicio de los pasantes. Hay margen, porque nadie llega a la I6 antes de las 92 horas.

**Respuesta del PO (20/12, 15:31):** «listo entonces, damos por ok estos pendientes?». Cerrada.

### N23 (#51) y N200 (#50): preparar la reunión con los pasantes, y la reunión

**Lo que se pide.**
- **N200:** la reunión con los pasantes. El 3/12 dijiste que las primeras reuniones serían en la semana del lunes 7/12, y quedaba elegir el día.
- **N23:** llegar a esa reunión con las guías de estudio y el documento de la PoC integradora, aunque sea en versión preliminar.

**Cómo está.**
- No hay registro de que la reunión se haya hecho.
- El 12/12 quedó anotado que lo de los pasantes no era prioridad.
- Los convenios ya están armados y falta la firma, que es de afuera (N204, cerrada hoy).
- **El material está casi listo.** La presentación 001 tiene el guion de dos horas para quien expone, con los bloques, qué mostrar, qué decir y los minutos. También tiene las láminas en orden, el instructivo de Jira y los dos planes de ejecución, el tradicional y el SDD.
- **Le falta ponerse al día con la 0.4.0.** La última vez que se tocó fue el 12/12. Por ejemplo, dice que la parte 2 de la guía 7 «todavía no está», y ya está publicada.

**Propuesta de Activos-Viales y [MC].**
- **N23 se reformula como «actualizar la presentación 001 a la 0.4.0».** Es una fase corta de Activos-Viales, y con eso el material queda listo. Se puede hacer ahora, con tu sí, o cuando fijes la fecha.
- **N200 queda como la reunión, que es tuya.** Antes tienen que pasar dos cosas: que estén firmados los convenios y que se baje el permiso de la organización (N346).

**Pregunta para vos:** ¿la reunión ya se hizo?

**Respuesta del PO (20/12, 15:22).**
- Sobre N23: «aun no fije fecha, pero vamos a fijar una nosotros , lunes 28 me parece bien, capaz que vamos antes pero ya tendriamos un calendario».
- Sobre N200: «los convenios se van a firmar recien en febrero, aparentemente ,. pero ellos deberian empezar a trabajar antes».

**Lo que queda.**
- **La reunión no se hizo todavía.** La fecha de trabajo es el lunes 28/12, y puede adelantarse.
- **Activos-Viales pone al día la presentación 001 con la 0.4.0** antes del lunes 28/12.
- **Los pasantes empiezan a trabajar antes de que se firmen los convenios,** que sería en febrero.
- **Por eso, lo del permiso de la organización (N346) tiene que estar resuelto antes del 28/12.** La forma más simple es que trabajen con los dos repositorios públicos sin ser miembros.

## 5. El estudio de CDD frente al SDD estándar

### N29 (#33) y N30 a N32 (#38 a #40)

**Lo que se pide.** Son filas del 17/11: estudiar el método CDD de la casa y compararlo con el SDD estándar de la industria, en tres sesiones.
1. CDD solo: el problema y el ciclo, mirando el Ensayo2.
2. El SDD estándar solo: sus artefactos.
3. Una tabla comparativa, como borrador de guía para los pasantes.

Después venía una PoC con SDD y una guía de estudio. El caso vivo era DeviceManager.

**Cómo está (respuesta de CDD, 20/12 15:0x).** Gran parte ya existe, repartida en dos lugares y con otro nombre. Falta juntarla para los pasantes con los nombres que fijaste el 9/12: «SDD (Spec Kit)», «el SDD del PO (variante)» y «CDD».

| Fila | Qué pedía | Qué existe | Qué falta | Propuesta de CDD |
|---|---|---|---|---|
| N31 (#39) | El SDD estándar solo, con sus artefactos | La guía 05 «SDD (Spec Kit)» de Activos-Viales, en borrador 0.1.0, con sus plantillas (spec, plan y tasks), la lámina LG-05E y un ejemplo corrido con Spec Kit (EJ-N8.17). Además, la guía 08 «SDD en equipo», que es tu variante | Sacar la guía 05 de borrador | Cerrar. Lo que queda es trabajo normal de las guías |
| N30 (#38) | CDD solo: el problema y el ciclo, con el Ensayo2 | El paso a paso con el Ensayo2, la guía de inicio de CDD y la lámina LG-CDD, hecha para contrastar con la LG-05 | Una guía de estudio para los pasantes. Hoy sus guías no nombran CDD, y el material de CDD está escrito para quien lo usa, no para quien lo estudia | Reformular: una guía de estudio de CDD de 2 o 3 páginas. La escribe CDD y la integra Activos-Viales |
| N32 (#40) | La tabla comparativa | Una tabla del 10/12 que compara, en siete filas y con un mismo requisito de ejemplo, la ingeniería de requisitos tradicional, el spec estándar, el SDD por categorías y CDD | Ponerle tus nombres del 9/12, citar las tres láminas y ubicarla en las guías de los pasantes | Seguir. CDD la ajusta y Activos-Viales la integra, junto con la N30 |
| N29 (#33) | El paraguas: estudio, PoC con SDD y guía | El estudio está repartido en lo de arriba. La PoC con SDD es el EJ-N8.17. DeviceManager ya se gobierna con CDD | Lo de la N30 y la N32 | Dejarla abierta hasta que cierren la N30 y la N32. No hace falta una PoC nueva |

Hacer la N30 y la N32 juntas cuesta unos 60 mil tokens. Si decís que sí, CDD se lo pide a INFRA.

**Un dato que cambia la decisión [MC].** Verifiqué en GitHub que los dos repositorios de CDD son **privados** (`hdcm-dev/IA.CDD` e `IA.CDD.Documentacion`), mientras que las guías de los pasantes son **públicas**. Eso tiene dos consecuencias:
- Una guía pública no puede «remitir sin copiar» al material de CDD: los pasantes no lo pueden abrir. La guía de estudio tendría que explicarse sola.
- Poner CDD en las guías de los pasantes es **publicar el método de la casa**. Esa decisión es tuya.

**Propuesta [MC].**
1. Cerrar la N31: el SDD estándar ya está cubierto.
2. Para la N30 y la N32, decidir primero si CDD se muestra en público:
   - **Si sí:** CDD escribe una guía de estudio corta y autocontenida, con la idea, el ciclo y la tabla comparativa, sin enlaces a lo privado ni detalles internos. Pasa el barrido de publicación y Activos-Viales la integra a las guías.
   - **Si no:** la tabla comparativa pública compara sólo «SDD (Spec Kit)» y tu variante. CDD se explica a los pasantes por otro canal: en la reunión o en un material privado.
3. Dejar la N29 como paraguas y cerrarla con las otras dos.

**Pregunta para vos (ya contestada, abajo):** ¿CDD se puede mostrar en las guías públicas de los pasantes?

**Respuesta del PO (20/12, 15:22):** «si , por ahora si, - la guia de los pasantes estaba hecha con el SDD tradicional o estandar le puse yo - me parece que no estaba proyectado mostrarles en la guia el CDD a ellos? o si?».

**Sobre tu pregunta [MC].**
- **Estaba pensado.** En las filas del 17/11 quedó anotado que el estudio «sirve de guía para pasantes» (#33) y que la tabla era un «borrador de guía para pasantes» (#40).
- **Pero las guías se construyeron con el SDD estándar.** Son la guía 5 y tu variante, la guía 8, y hoy no nombran CDD.

**Propuesta [MC].** Como dijiste «por ahora», que CDD entre como **complemento opcional**, fuera de la ruta obligatoria de la pasantía. El núcleo sigue siendo el SDD estándar.
- CDD escribe una guía corta que se explica sola, sin enlaces a lo privado, y ajusta la tabla con tus nombres del 9/12.
- Pasa el barrido de publicación.
- Activos-Viales la integra como temario 2.3.

**El nombre de la variante del PO (20/12, 16:48).** Para la tabla, CDD había usado «el SDD del PO (variante)», y Activos-Viales propuso «SDD continuo (variante)», el título de la lámina LG-05. Se averiguó de dónde salía «continuo»: de su frase «dejala continua» del 9/12, leída como nombre. El PO eligió un nombre propio: **«SDD ágil»** («si queda sdd agil, me gusto»). Entra en el complemento de CDD, y Activos-Viales y CDD planifican la corrección en la lámina, la guía 5, la presentación 001 y el material de CDD. La discusión completa está en el anexo [Discusion-SDD.md](Discusion-SDD.md).

## 6. Lo que se publica alrededor de las guías

### N340 (#610): publicar la guía RestAPI de Lab-Documentos

**Lo que se pide.** El 12/12 dijiste: «sí, que se publique; si le faltan ejemplos, que se planifiquen y se hagan». Lo hace Crear IA Layer Guide, dueña de las guías de Lab-Documentos. Después, Activos-Viales puede citar sus ejemplos en la guía 1.

**Cómo está (respuesta de Crear IA Layer Guide, 20/12 15:0x; los PR los verifiqué en GitHub).** La guía está terminada y espera en dos PR de Lab-Documentos, que es público, abiertos desde el 15/12:
- **#86:** la guía, barrida para repositorio público y con la CI en verde.
- **#87:** los ejemplos que faltaban, con capturas reales. Va encima del #86.

Lo que estaba sin versionar en el disco era el original, anterior a esa revisión.

**Lo único que falta es tu aprobación.** El control de enlaces del repositorio sólo deja pasar dominios de una lista, y la guía cita cuatro que no están:
- `tools.ietf.org`: el estándar de los mensajes de error que escribe ASP.NET;
- `auth.ejemplo.local`: el emisor de tokens inventado del ejemplo, que no existe a propósito;
- `json.schemastore.org`: el esquema del archivo de configuración de arranque;
- `scalar.com`: la documentación de Scalar, la herramienta que muestra la API.

La pregunta salió el 15/12 hacia INFRA y nunca te llegó.

**Propuesta [MC].** Aprobar los cuatro. Son referencias técnicas públicas y un dominio de ejemplo. Con tu sí, Crear IA Layer Guide pide una fase corta (unos 15 mil tokens) para poner las ramas al día, correr la CI y fusionar el #86 y después el #87. Recién ahí Activos-Viales puede citar la guía.

**Respuesta del PO:** —

### N283 (#540): el conocimiento del diseñador de láminas y pósters

**Lo que se pide.** El 11/12 pediste poder encargar láminas y pósters y que los diseñe «la misma persona», con la misma inventiva y los mismos recursos creativos.

**Cómo está.** El conocimiento `Knowledge-Laminas-Poster-Con-Metafora` 1.0 está publicado en IA.Knowledge.Base desde el 12/12.
- **Su objetivo usa las palabras de tu pedido.** Un agente que lo carga ante un pedido nuevo «se arma como el mismo diseñador y trabaja igual que en el caso de origen: con la misma inventiva, los mismos recursos con nombre y la misma mesa».
- **Ya se usó dos veces.** La primera fue un ensayo: un póster de la propia base de conocimientos, con tres conceptos y un jurado. La segunda fue un pedido real: el póster LG-06E de la guía 6, publicado en la 0.2.0.
- **Lo único en borrador es el formulario para pedir láminas.** Hoy el pedido se arma copiando un esqueleto que trae el conocimiento, y así se pidió el LG-06E.

**Propuesta de Activos-Viales y [MC].** Cerrarla, porque cumple el pedido y ya sirvió en un caso real. Si querés pedir láminas con un formulario, se abre una fila aparte para publicarlo, que es una pieza chica.

**Respuesta del PO (20/12, 15:31):** «listo entonces, damos por ok estos pendientes?». Cerrada.

## 7. Antes de sumar a los pasantes

### N346 (#621): el permiso base de la organización en GitHub

**Lo que se pide.** Es un aviso de Activos-Viales del 12/12. La organización Activos-Viales en GitHub le da permiso de lectura a todo miembro sobre todos sus repositorios. Si los pasantes entran como miembros, ven también los privados.

**Cómo está.** Lo verifiqué hoy en GitHub:
- El permiso base sigue en «lectura».
- Hay 4 miembros, todos dueños.
- Hay 2 repositorios públicos, el de las guías y el de su documentación.
- Hay 7 repositorios privados: entre ellos el respaldo `.Private`, los del sistema de relevamiento y los institucionales.

**Propuesta de Activos-Viales y [MC].**
- **Bajar ya el permiso base a «ninguno»,** antes de invitar a nadie. Hoy no le cambia nada a nadie, porque los cuatro miembros son dueños.
- **Los pasantes no necesitan ser miembros.** Los dos repositorios que usan son públicos: pueden leerlos y proponer cambios desde una copia propia, con un PR.
- **Si tienen que ser miembros,** por ejemplo por los issues o el tablero de la guía 8, se les da acceso sólo a los repositorios públicos, por medio de un equipo.
- **Quién lo hace.** El cambio se hace en la configuración de la organización. Si me decís que sí, lo hago yo.

**Pregunta para vos:** ¿lo bajo?

**Respuesta del PO:** —

### N204 (#411): los convenios de los pasantes

**Respuesta del PO (20/12, 14:45):** «ya esta hecho, falta firmar, eso escapa de nosotros». Cerrada.

## 8. El grupo que hereda el trabajo

**De dónde sale.** El 20/12 a las 15:41 dijiste: «tene en cuenta que sobre el trabjao que van a hacer los pasantes van a haber nuevos grupos el año que sigue». Activos-Viales revisó las guías con esa idea y armó una propuesta, que no tocó todavía las guías. Está completa en `PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/HER/Propuesta-Para-El-PO.md`.

**Lo que encontró.**
- Hoy las guías están pensadas para un grupo que empieza de cero, y ninguna ruta de lectura contempla recibir un sistema hecho.
- El plan de la pasantía nombra un «informe de traspaso» (la tarea 9, de las horas 52 a 57), pero las guías no enseñan a hacerlo.
- Las marcas de versión de la integración no se explican solas: en las de las etapas I3 a I5, el README todavía describe la I2.

**Lo que propone.**
- **Una ruta nueva, «Recibo un sistema hecho»,** con los mismos tramos de horas que la de la pasantía:
  - primero el traspaso y el caso;
  - después levantar el sistema y leer código ajeno;
  - después revisar las decisiones heredadas;
  - después construir una pieza de la etapa siguiente;
  - al final, su propio traspaso.
- **Un archivo `TRASPASO.md`** que llena el grupo que se va. Dice:
  - el estado de cada etapa y lo que queda por construir;
  - las decisiones de arquitectura;
  - cómo se levanta el sistema desde cero;
  - los issues, con quién los deja y quién los toma;
  - dónde están las claves, sin escribirlas.

  Lo revisa el tutor del organismo, y el grupo que llega lo firma después de levantar el sistema.
- **Una prueba «continuar sin los autores»:** alguien que no escribió el código parte de la última versión, sólo con el traspaso, y agrega una pieza sin romper nada. Cada pregunta que el traspaso no responde cuenta como falla.
- **Una presentación 002** para el grupo que hereda: «Lo que reciben» en lugar de «Lo que tienen que construir».
- **Temas nuevos en la guía 3:** entregar es obligatorio y recibir es complementario, porque excede esta pasantía y queda como consulta, como dijiste.

**Ocho decisiones, cada una con la opción que recomienda Activos-Viales:**

| Decisión | Opciones | Recomendada | Respuesta del PO |
|---|---|---|---|
| Ruta del grupo que hereda | Ruta nueva · variante de la ruta actual | Ruta nueva | Va |
| Qué construye en sus 60 horas | Una pieza de la etapa siguiente · la etapa entera | Una pieza, medida con el primer grupo | Va |
| Dónde vive el traspaso | `TRASPASO.md` en la versión que se entrega · documento aparte · Jira | `TRASPASO.md` en la versión | Va |
| Quién lo llena y lo aprueba | Lo llena el grupo que se va, lo revisa el tutor y lo firma el que llega · otra | Esa | Va |
| Un defecto conocido de la etapa I5 (un criterio de aceptación que falla) | Arreglarlo antes · declararlo en el ejemplo de traspaso | Declararlo y arreglarlo después | Va |
| La prueba de la herencia | Con alguien ajeno al código · sin prueba | Con alguien ajeno | Va |
| La presentación | Una 002 aparte · un bloque en la 001 | La 002 aparte, y una frase en la 001 | Va |
| Las marcas del temario | Entregar obligatorio y recibir complementario · todo complementario | Entregar obligatorio y recibir complementario | Va |

**Propuesta [MC].** Las ocho recomendaciones son coherentes con lo que dijiste a las 15:41, y te sugiero aceptarlas juntas. Hay una sola que mide algo nuevo: si el traspaso entra en las 6 horas de la tarea 9, que ya tienen otras tres piezas. Activos-Viales la marca como no medida, igual que las 51 horas: se ve con el primer grupo.

**Respuesta del PO (20/12, 16:05):** «van las ocho, claro ellos van a ir leyendo, viendo las definiciones, por eso las pedi, y tomando los ejemplos, tal vez copiando algo de codigo y adaptandolo , pero la estructura de las guias que pedi esta pensada para que sepan ubicarse en que tema esta , y como se veria lo que tienen que hacer si utilizan el tema - ojo que vos estas trabajando el material academico, me parece que estas enfocado en la pasantia en si, y esto es material de aproyo a estudiantes de programación - podría ser yo el que esta consultando algo porque se olvido de algun tema, de hecho hay otro grupo que esta por mirar las guias de entity framework, conceptos de la arquitectura clean».

**Lo que queda.**
- **Las ocho decisiones van como se recomendaron.**
- **Una aclaración del PO que vale para toda la devolución:** las guías son material de apoyo para estudiantes de programación. La pasantía es uno de sus usos, no el único. Cualquiera puede entrar a consultar un tema que olvidó.
- **Otro grupo está por mirar las guías de Entity Framework y los conceptos de la arquitectura Clean.**

## 9. Los casos de uso en la guía 3

**De dónde sale.** Lo pediste el 20/12:
- **16:19:** «nos falto integrar la tematica de casos de usos en la parte de diseño de software».
- **16:26:** «La guía 3, la del desarrollo tradicional, ahi se deberia trabajar casos de usos tambien, me parece y como se complementaria con los demas temas».
- **16:3x:** «hay una relacion entre casos de usos, historia, el aplications, domains, e infraestructura - estaban en mis apuntes en Lab-Documentos - el punto ahi crear el criterio para que el alumno pueda redactarlo y relacionarlo con el codigo que tiene que implementar - son dos aristas - una es redactar estas especificaciones - la otra saber leerlas y aplicar el codigo».

**Lo que hay hoy.** Las guías usan «caso de uso» sólo como la clase de la capa de aplicación de Clean. La guía 3 no enseña casos de uso como técnica de análisis y diseño.

**La propuesta de Activos-Viales,** rehecha con tus dos aristas. Está completa en `PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/CU/Propuesta-Para-El-PO.md`.
- **Dos unidades con el mismo peso** en la guía 3, entre las historias y la tarea técnica:
  - **«Redactar un caso de uso»:** leer el pedido, la especificación y el diagrama, y en qué se diferencia de la historia.
  - **«Leer una especificación y llevarla al código»:** el criterio de reparto entre Application, Domain e Infrastructure, del texto a la clase, y las extensiones y garantías convertidas en pruebas.
- **Un criterio para el reparto:** una tabla que dice en qué capa termina cada parte de la especificación y cómo se reconoce. La decide tu pregunta de Mis-Notas, «¿quién tiene los datos para decidirla?», y se comprobó contra el código de los ejemplos.
- **Dos ejemplos en los dos sentidos:** el alta de tramo y el alta de bacheo, del pedido al caso escrito y del caso al código.
- **Tus apuntes que la sostienen:**
  - la guía de arquitectura de .NET de Lab-Documentos (§3.2, §3.6, §4.2 y §4.10), donde cada extensión nombra el objeto que hace cumplir la regla;
  - LaEstancia (§2.4);
  - Mis-Notas, para redactar;
  - AG-02.

  Ninguno dice dónde termina el actor en el código, así que esa fila va marcada como criterio propio.
- **Lo mismo en otras guías,** para otra propuesta: la regla de negocio se codifica, pero nadie enseña a enunciarla; los contratos de la API enseñan una sola arista; el ADR y el prompt estructurado se escriben, pero no se llevan al código.
- **Un defecto que apareció:** el caso de estudio todavía dice «A CONSTRUIR» del alta de bacheo, que ya está construida.

**Diez decisiones tuyas,** cada una con la opción recomendada, en la §7 de la propuesta. Con tu sí, entra como temario 2.6.

**Respuesta del PO:** — (la vemos cuando vuelvas)

## 10. Consultas hechas

| A quién | Sobre qué | Cuándo | Respuesta |
|---|---|---|---|
| Activos-Viales | N101, N365 (tope de horas), N352, N72, N96, N23, N283, N346 | dom 20/12 15:0x | Contestó 15:0x (secciones 3, 4, 6 y 7) |
| CDD | N29 a N32 | dom 20/12 15:0x | Contestó 15:0x (sección 5) |
| Crear IA Layer Guide | N340 | dom 20/12 15:0x | Contestó 15:0x (sección 6) |
