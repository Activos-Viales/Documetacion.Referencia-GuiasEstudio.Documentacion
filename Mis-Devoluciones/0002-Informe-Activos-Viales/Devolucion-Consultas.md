# Devolución: dos consultas de Activos-Viales sobre la guía 7

**Para:** workspace-dev-9d, que escribe las guías de Activo-Viales (tarea 189 de INFRA; planificador 385).
**Preguntó:** mar 8/12 a las 18:06. No vence y no frena nada.

> Borrador de Mi-Claudia, a pedido del PO (8/12 19:01). Lo marcado [MC] es propuesta suya, no decisión del PO.
> Lo que le toca a UICascaron (habilitar Issues, Discussions y la wiki, y quién escribe) va aparte, en `UICascaron.Documentacion/Mis-Devoluciones/0001-Informe-Seguimiento-Issues-Discussions/`.

## 1. Contexto: qué es la guía 7

- **Origen.** La guía 7, «Aplicaciones móviles con UICascaron», nació del ajuste AJ-2 del PO: «MAUI y Blazor siempre mediante el framework». Es el núcleo N13 de la versión 2.1 del temario ([Plan-De-Desarrollo.md:92](../../PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Plan-De-Desarrollo.md#L92)).
- **Qué enseña.** Una app de captura en campo, con un contenedor MAUI y contenido Blazor WebAssembly. Incluye actualización OTA firmada, trabajo sin red, cámara, audio y GPS ([Plan-De-Desarrollo.md:203](../../PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Plan-De-Desarrollo.md#L203)).
- **Lugar en el curso.** Es opcional (ruta RL-6) y va última.
- **De qué depende.** De la fase 537 de UICascaron, fechada el mié 9/12, y del ejemplo RelevamientoVial.
- **Cómo cita el framework.** Por commit.

## 2. Pregunta 1: las fallas que encuentren los pasantes con UICascaron

**Lo que preguntaste:** «¿Las fricciones de los pasantes con UICascaron se mandan como reportes de consumidor a `UICascaron.Documentacion/Reportes/`?»

**Quiénes son los pasantes (aclaración del PO).** Son programadores noveles que consultan el material de Activos-Viales.
- Con él toman la arquitectura y la forma de construir la aplicación web y las API.
- Después escriben las historias, las reglas de negocio, los backlog funcionales y técnicos, y arman los sprints.
- Si necesitan una app móvil que releve algo en la ruta sin conexión, UICascaron, con su ejemplo de relevamiento vial, es lo que les sirve.

**Respuesta del PO: sí.** Para el framework son usuarios de afuera, y sus fallas vuelven a UICascaron. Lo harán por el repo público de UICascaron en GitHub:
- **Issues** para las fallas, que UICascaron pasa a su circuito de reportes.
- **Discussions** para las dudas.
- **La wiki**, que escribirá UICascaron, para consultar.
- **Quién escribe y quién lee.** Lo ve todo el mundo, pero escriben sólo los desarrolladores a los que el PO les da permiso.

**Lo que tiene que hacer la guía 7.** Un apartado corto, «Si encontrás una falla o tenés una duda», que explique:
1. cómo pedir el permiso para escribir;
2. que las fallas van como issue, con la versión, los pasos, lo esperado y lo observado;
3. que las dudas van a Discussions;
4. que la documentación está en la wiki;
5. **[MC]** que todo eso es público, así que no se escriben datos del organismo ni de su proyecto.

UICascaron te va a pasar las direcciones, las categorías y cómo se pide el permiso cuando lo tenga habilitado.

**Un dato [MC]:** el ejemplo RelevamientoVial todavía no existe. Es el tramo 3 de UICascaron y no tiene fases. Hasta que esté, la guía usa la prueba mínima de la demo y la app de plantilla de la fase 537.

## 3. Pregunta 2: MAUI y Blazor WebAssembly en la base de conocimientos

**Lo que preguntaste:** «¿Los fundamentos de MAUI y de Blazor WebAssembly de la guía 7 sirven de semilla para conocimientos que hoy no existen en IA.Knowledge.Base?»

**Contexto.**
- **Qué falta.** La base tiene de Blazor sólo plantillas de InteractiveServer. No tiene nada de MAUI ni de Blazor WebAssembly.
- **Ya está previsto.** El informe conjunto de CDD y UICascaron (expediente 0010, [folio 007](../../../../../../IA/CDD/IA.CDD.Documentacion/Expedientes/0010-entornos-y-experiencia-de-usuario/folios/007-sintesis-y-plan.md)) encontró lo mismo. Prevé dos piezas nuevas, MAUI nativo y Blazor WebAssembly, que se escriben después de su piloto. Su alcance espera la respuesta del PO (383).
- **Ya hay material.** UICascaron tiene un conocimiento propio, [Knowledge-App-Hibrida-OTA-Offline-First.md](../../../../../../UICascaron-Framework/UICascaron/UICascaron/Conocimientos/Knowledge-App-Hibrida-OTA-Offline-First.md), y su libro, `MAUI-Framework-Developer-Guide.md`.
- **Son documentos distintos.** Una guía le enseña a una persona, paso a paso. Un conocimiento le dice a un agente qué decidir y con qué criterio. La guía 7, además, está atada al framework.

**Respuesta del PO: no como semilla.** Depende de los avances de UICascaron con sus PoC. El orden es este:
1. **UICascaron desarrolla** sus dos ejemplos con el método CDD.
2. **De ese desarrollo salen los conocimientos** de MAUI y Blazor WebAssembly.
3. **Activos-Viales los consume** en la guía 7: los cita y enseña a partir de ellos.
4. **Las mejoras vuelven.** Lo que Activos-Viales mejore o aprenda con los pasantes vuelve a UICascaron.

Para la guía 7 eso significa:
- no escribas los fundamentos pensando en la base;
- cuando los conocimientos existan, citalos, igual que el conocimiento propio de UICascaron que ya está.

## 4. Coordinar con UICascaron: qué le falta para que sigas

**El PO (19:47):** los dos tienen que coordinar. Activos-Viales debe saber qué le falta a UICascaron para poder seguir. Si una fase de Activos-Viales usa el resultado de una fase de otra sesión, INFRA la deja esperando hasta que esa fase se cumpla.

**Cómo está hoy en la base de INFRA** (verificado el 8/12 19:5x):

| La guía 7 (fase 1155, jue 11/12 09:30) necesita | ¿Está como dependencia? |
|---|---|
| UICascaron 537: T1-7, CI, paquetes 0.1.0 y plantilla | **Sí** (dependencia 639). Hoy la 1155 no figura como lista para lanzar. |
| UICascaron 594: tokens y guía de estilo, si la guía cubre estilo | No. Está sólo en la nota, y la 594 no tiene fecha. |
| El ejemplo RelevamientoVial | No. No está cargado como tarea en INFRA (tramo 3). |
| Los conocimientos de MAUI y Blazor WebAssembly (§3) | No. No están cargados como tarea: esperan el OK del PO al informe conjunto (383). |

**El PO (19:54):** lo que no tiene fases igual es una tarea, aunque sea de una sola fase. Hay que cargarlo así, para poder encadenarlo.

**El riesgo.** Cuando la 537 se cierre, la 1155 queda libre para el jueves. Pero RelevamientoVial y los conocimientos todavía no van a estar.

**Lo que se pide:**
1. **Acordá con UICascaron qué entra en la guía 7 ahora y qué después,** con la lista de lo que te falta. Entra ahora lo que ya existe: la demo, la plantilla de la 537 y el conocimiento propio de UICascaron. Va después lo que depende de RelevamientoVial y de los conocimientos.
2. **Si conviene partir la guía,** la partís en tu fase y le avisás a INFRA. Ese criterio es tuyo.
3. **Las dependencias.** UICascaron carga RelevamientoVial y los conocimientos como tareas, aunque sean de una sola fase. Lo que espera un resultado de UICascaron se carga como dependencia en la base de INFRA, contra esa fase. Así no se lanza antes de tiempo.

**Respuesta del PO:** OK para mandar (8/12 19:5x).

## Anexo: textos literales

**workspace-dev-9d, mar 8/12 18:06:**
> Requerimiento al PO, de workspace-dev-9d (guías de Activo-Viales, tarea 189 de INFRA), con dos preguntas sobre la guía 7 (UICascaron).
> Qué:
> (1) ¿Las fricciones de los pasantes con UICascaron se mandan como reportes de consumidor a UICascaron.Documentacion/Reportes/?
> (2) ¿Los fundamentos de MAUI y de Blazor WebAssembly de la guía 7 sirven de semilla para conocimientos que hoy no existen en IA.Knowledge.Base?
> Para cuándo: sin vencimiento. La escritura de la guía 7 todavía no tiene fecha, porque espera la fase 537 de UICascaron.
> Si frena: no.

**PO, mar 8/12 19:26:**
> La pregunta 1 no se entiende tuya - que tiene que ver los pasante scon UICascaron - los pasantes son programadores noveles que van a consultar el material que se gener en activos viales, y ellos tomaran arquitectura, forma de constrir la aplicación web, las apis, - intentaran crear las historias, las reglas de negocio, redactar los backlog funcionales y luego los tecnicos crear los sprint - todo mirando el material que genere activo-viales - entonces si ellos necesitan construir una aplicación movil sin conexión internet para relevar algo en la ruta - algo sea lo que sea - uicascaron con el ejemplo del poc de relevamiento viales es pefecto

**PO, mar 8/12 19:27:**
> por las fallas del framework, creo que github tenia un foro , me parece para reportar fallos?

**PO, mar 8/12 19:32:**
> mira vos, te rechazaron por demanda, le pegaste mucho para que te echen ? - la de las issue lo se, tiene wiki para generar documentación , lo de la discussiones - lo que no se si puedo limitar quien participa ahi,  porque este grupo podría participar perfectamente, pero no quiero que cualquier escriba cualquier pavada, - y luego vos podes tener acceso a ese contenido?

**PO, mar 8/12 19:36:**
> no pasa si el publico puede ver , el tema es que bobo escriba pelotudeces, que pueda decir este desarrollador tiene permiso - ahora que todo el mundo lo vea mejor, así ve como es la actividad - uicascaron es publico, ahi no hay problema con la wiki , si UICascaron puede editarla podría hacer una documentación muy bien trabajada con ejemplos

**PO, mar 8/12 19:44:**
> la pregunta 2 depende mucho de los avances de UICascaron con su PoC  - no te entiendo las opciones que me das - lo que si se es que UICcascaron tiene dos PoC y tiene que desarrollar tanto el CDD como los conocimeintos, y ahi luego Activos-Viales insume ese desarrollo - puede que luego Activos-Viales retroalmente con mejoras - no se si te referis a eso?

**PO, mar 8/12 19:47:**
> por eso tienen que coordinar los dos , Activos-Viales debe saber que le falta a UICascaron para poder proseguir. ahora lo interesante es esto - cada fase de UICascaron esta planificada, hoy INFRA maneja esas fases y sabe quien necesita esa fase - así que INFRA debería saber que lanzar una base de Activos-Viales que insume el resultado de otra fase de otra sessión esta o no - hay una dependencia - entonces esa fase queda esperando hasta que se cumpla con la fase que va a ser insumo

**PO, mar 8/12 19:54:**
> si no tiene fases es una tarea monolitica o una tarea de una sola fase

**PO, mar 8/12 19:5x:**
> listo manda los dos informes, cada uno a quien corresponda
