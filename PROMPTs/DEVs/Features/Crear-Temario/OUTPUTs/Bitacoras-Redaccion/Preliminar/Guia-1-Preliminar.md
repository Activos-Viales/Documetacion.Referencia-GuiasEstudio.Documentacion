# Guía 1 · Arquitectura .NET Clean

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

## Cómo leer esta guía

**Qué trae esta versión.** El índice completo de la guía, la apertura de cada capítulo (qué es, para quién, qué deja, qué hay que saber antes y sus temas) y un capítulo entero con todas sus secciones: U-N1.1, «Solución, proyecto, referencia y paquete». U-N1.8 y U-N3.7 no tienen secciones: su apertura es el capítulo entero. Los demás capítulos están escritos, pero aquí sólo va su apertura. Una sección que no está se nombra sin enlace: «T-N2.1.3 (en la guía completa)», o «(en la guía 5)» y «(en el complemento de Entorno)» si es de otra pieza; dentro de un paréntesis, la nota va entre corchetes.

**Para quién es.** Para el practicante de la práctica profesional supervisada (PPS) que todavía no sabe qué preguntas hacerse para decidir dónde va cada pieza del código. Pide C# básico; el que el proyecto exige lo resume U-N1.0. Es la guía de los fundamentos: las demás usan la arquitectura que enseña ésta.

**Qué deja.** Dos funciones del caso construidas con .NET 10 en capas Clean, una arquitectura en la que las dependencias apuntan hacia el núcleo del negocio: el alta de un tramo de camino con su superficie y su consulta, y el alta de un bacheo con valores de un catálogo. En el camino quedan el esqueleto de proyectos, con la regla de dependencia comprobada al compilar; el arranque de la aplicación (`Program.cs`) explicado; el caso de uso con su prueba sin base de datos; el esquema versionado en PostgreSQL con PostGIS, su extensión geográfica; la API, y el panel web. Se comprueba con los puntos 1 a 5 de la definición de terminado del Plan de Trabajo de la PPS, la lista de condiciones para dar algo por hecho, que cita cada capítulo.

**Qué hay que saber antes.** De otras guías, nada. Del complemento de Entorno, U-N6.1 a U-N6.3 (Git y la base de datos en un contenedor), que no viene en esta versión. Del caso, las historias, el diccionario de datos, el catálogo y la matriz de permisos: están en `Caso-De-Estudio.md`, el anexo de esta versión. La guía 3 enseña a producirlos; la 1 los usa como dato.

**Las siglas.** U-… es un capítulo (una unidad del temario), T-… una sección (un tema) y EJ-… un ejemplo. Los escenarios (E1 a E7), los contextos (C1 a C5) y los demás términos del caso están en «Términos del caso», debajo.

**La ruta RL-1.** Es la del novato: empieza por el caso de estudio, sigue con las guías 1, 2 y 3, en ese orden, y después con la 4 y la 5 si va a trabajar con desarrollo guiado por especificaciones (SDD). La guía 1 se lee entera y primero, en el orden del índice. Ese orden no es el de los números: U-N1.9, por ejemplo, se parte en una apertura y un cierre.

**La marca PPS.** Cada capítulo y cada tema dicen «Marca PPS» con uno de cuatro valores: esencial, complementario, opcional o sin fuente en el Plan. La marca dice qué usa la PPS según su Plan de Trabajo, no cuánto se desarrolla el tema: la guía va completa. En esta guía, 33 de los 41 capítulos son esenciales, al menos en parte.

## Términos del caso

El marco de referencia, que define estos términos una sola vez, no viene en esta versión. Cuando un texto dice «(en el marco de referencia)», lo necesario para seguir está aquí.

- **Los escenarios** son situaciones típicas del caso. E1: el alta de un tramo con su superficie y su consulta de sólo lectura. E2: el alta de un bacheo con valores del catálogo. E3: la edición de la geometría desde QGIS con cuenta propia. E4: la demostración en otra computadora, con contenedores desde cero. E5: el relevamiento sin señal. E6: la revisión en oficina y las tareas correctivas. E7: del problema a las tareas del equipo. E5 y E6 son opcionales.
- **Los contextos** son variantes que cambian la respuesta dentro de un escenario. C1, el método: tradicional (línea B) o guiado por especificaciones, SDD (línea C). C2, el cliente: el panel web, que no funciona sin conexión, o la captura en el celular sin conexión. C3, el alcance: el compromiso, los Bloques 1 y 2, o el Bloque 3. C4, la superficie del tramo, el único contexto que cambia el cálculo. C5, el estado de carga del dato: que falte un dato no prueba que falte la función.
- **El compromiso** es el alcance de 60 horas de la PPS, sin datos espaciales: en el caso, los incrementos I2 a I5. **Los Bloques 1, 2 y 3** son sus ampliaciones en el Plan de Trabajo; el 3 es opcional.
- **Los incrementos I0 a I7** son las etapas del caso, cada una con algo que se puede ver funcionando. I0: del problema a la lista, sin código. I1: el esqueleto de punta a punta. I2, I3 e I4: las porciones A (el tramo), B (el bacheo) y C (los niveles y el autor). I5: el cierre desde cero. I6 e I7: los Bloques 1 y 2.
- **A, B y C tienen tres usos.** Los perfiles A, B y C son los practicantes del Plan: A, red, mapa y respaldo; B, inventario; C, acceso y trazabilidad. Las porciones A, B y C son las partes del compromiso, de I2 a I4. Las líneas A, B y C son la arquitectura Clean (guía 1), el desarrollo tradicional (guía 3) y el guiado por especificaciones (guía 5).
- **Los niveles de usuario.** 1, consulta: ve todo y no modifica. 2, carga: alta y modificación. 3, analista, sin funciones propias. 4, administrador, que se crea en el primer arranque. El compromiso construye los niveles 1 y 2.
- **HC-1 a HC-9** son las historias del caso, en `Caso-De-Estudio.md`. **RL-1 a RL-6** son las rutas de lectura: RL-1 es la del novato, y las demás pasan por guías que no vienen en esta versión.

## La lámina

![Guía 1 · Arquitectura .NET Clean: la pizarra de la guía](Images/LG-01-pantalla.png)

La lámina es una pizarra de la guía entera en una sola hoja, muy alta (2.400 × 24.484 píxeles): conviene abrirla aparte y recorrerla con zoom. Arriba está el arco de la guía: «cómo se pasa del alta de un tramo escrita en el esquema que ya conocés (pantalla, servicio y acceso a datos) a una aplicación .NET 10 en capas Clean, con su base, su API y su panel, sabiendo en qué capa va cada pieza y por qué».

Debajo, el stack en estratos: las capas del sistema (Panel, WebAPI, Infrastructure, Contracts, Application y Domain) con flechas que dicen quién depende de quién. Las flechas son las referencias reales del código de los ejemplos, y ninguna sale del núcleo.

Después, la guía baja en 41 pasos, uno por capítulo y en el orden del índice, agrupados en tres partes. Cada paso tiene tres columnas:
- a la izquierda, el paso, su pregunta y todos sus temas, con el id en chico;
- al centro, en una caja gris, el artefacto que deja el paso, con la flecha al siguiente;
- a la derecha, un ejemplo del caso vial, notas de «qué no es», un par malo frente a bueno, las ramas (las alternativas) y las remisiones.

ILUSTRATIVO marca un ejemplo que no sale de una fuente. «→ guía n» quiere decir que eso se estudia en otra guía. «Hilo n» señala las nueve preguntas (0 a 8) del recorrido principal, en el paso de su artefacto.

## Índice de la guía

Un capítulo por línea, con la pregunta que responde y su marca PPS. **Entero** quiere decir que el capítulo va completo en esta versión; los demás van con su apertura.

**Parte 1 · Clean y el arranque**

1. U-N1.0 El C# que el proyecto exige. ¿Qué C# tengo que leer y escribir para seguir la guía? · esencial
2. U-N1.9 Del esquema vista, servicio y DAL a Clean (apertura). ¿Qué duele del esquema que ya conozco (pantalla, servicio y DAL, la capa de acceso a datos) cuando la página guarda un tramo? · esencial
3. U-N1.1 Solución, proyecto, referencia y paquete. ¿Qué le permite a un proyecto usar los tipos de otro, y con qué versión compila el equipo? · esencial · **Entero**
4. U-N1.10 El arranque de una aplicación .NET (núcleo). ¿Quién arma la aplicación antes del primer pedido, y cómo le pido un objeto que nunca construyo? · esencial; los servicios con clave, opcional
5. U-N1.2 Regla de dependencia y Clean. ¿Hacia dónde pueden apuntar las referencias sin que el negocio dependa de la base? · esencial; T-N1.2.3, opcional
6. U-N1.3 Inversión e inyección. ¿Cómo guarda el dominio un tramo si no puede nombrar la base, y cuánto vive lo que entrega el contenedor? · esencial
7. U-N1.10 El arranque de una aplicación .NET (cierre). ¿Dónde registra cada proyecto lo suyo, y cómo me entero antes de producción de un ciclo de vida equivocado? · esencial
8. U-N1.4 Domain: lo que es verdad del tramo. ¿Qué es verdad de un tramo en cualquier pantalla y por cualquier vía? · esencial; la variante que rechaza devolviendo un resultado, opcional
9. U-N1.5 Application: caso de uso y prueba. ¿Qué quiere hacer el usuario de carga, y cómo pruebo la regla sin base? · esencial; una salvedad de T-N1.5.2, opcional
10. U-N1.9 Del esquema vista, servicio y DAL a Clean (cierre). ¿En qué capa va cada clase del alta, y qué pregunta la ubicó? · esencial
11. U-N1.6 Estructura física. ¿Qué impide, al compilar, que alguien agregue una referencia prohibida? · esencial
12. U-N1.7 Escalera, ADR y dependencias (ADR: el registro de una decisión de arquitectura). ¿Cuánta estructura necesita el problema, dónde queda la decisión y puedo sumar este paquete? · esencial; la gestión central de paquetes, opcional
13. U-N1.8 Estilos que no hacen falta todavía. ¿Qué estilos voy a oír nombrar y por qué todavía no los necesito? · opcional · **Entero** (no tiene secciones)

**Parte 2 · Persistencia con EF Core** (EF Core: la herramienta de .NET que guarda objetos en tablas)

14. U-N2.1 Modelo relacional, mapeo, confirmación, repositorio y consulta. ¿Cómo llega el diccionario a tablas, y una entidad que no sabe de tablas a ser una fila? · esencial
15. U-N2.7 EF Core: el `DbContext`, el seguimiento, las relaciones, la herencia y la consulta (apertura). ¿Cuánto vive el objeto que sabe qué cambié, y cómo sabe qué UPDATE escribir? · esencial
16. U-N2.1 (continuación). ¿Cuándo pasa a la base lo que cambié, y cómo leo sin preparar escrituras? · esencial; las transacciones explícitas, opcional
17. U-N2.2 PostgreSQL con PostGIS desde .NET. ¿Qué cambio para que el mismo modelo viva en PostgreSQL con PostGIS, y con qué cuenta escribe cada vía? · esencial; las otras cuentas y la geometría, complementario
18. U-N2.7 (cierre). ¿Cómo mapeo la relación tramo–bacheos, guardo seis tipos con un patrón común y traigo un tramo con sus bacheos? · esencial; dos formas de guardar la herencia en detalle, opcional
19. U-N2.3 Evolución versionada del esquema. ¿Cómo se entera la base de que cambié el modelo, sin crearla desde el modelo? · esencial; T-N2.3.2, complementario; T-N2.3.4, opcional
20. U-N2.8 Herramientas de EF Core. ¿Qué programa genera la migración, cómo leo una base ajena y qué SQL mandó EF? · T-N2.8.1, esencial; T-N2.8.2 y T-N2.8.3, opcional
21. U-N2.4 Catálogo y semilla repetible. ¿Con qué arranca una base nueva, siempre igual, y quién impide un valor fuera del catálogo? · esencial
22. U-N2.5 Trazabilidad y baja lógica. ¿Quién cambió este tramo y cuándo, y cómo retiro un activo sin perder que existió? · esencial desde la aplicación; desde QGIS y la baja lógica, complementario
23. U-N2.6 Respaldo y restauración. ¿Cómo vuelvo a tener la base de ayer, con sus permisos? · complementario
24. U-N2.9 Contraste: un DAO tradicional (objeto de acceso a datos) frente a la unidad de trabajo de EF Core. ¿Dónde vive la garantía de que el alta queda entera: en el contexto, en el servicio o en la base? · opcional

Cierre de la parte 2: Anexo · Mapeos de EF Core, una tabla de consulta rápida que no enseña: cada fila remite a su tema. Su marca es la del tema de cada fila.

**Parte 3 · Las dos puertas: la API y el panel**

25. U-N3.1 La API como adaptador de entrada. ¿Cómo usa otro programa un caso de uso sin pasar por la pantalla, y qué campos publica? · esencial; T-N3.1.4, opcional
26. U-N3.2 El contrato: OpenAPI. ¿Cómo sabe quien llama qué operaciones hay, sin leer el código? · esencial; T-N3.2.4, sin fuente en el Plan
27. U-N4.1 Página Interactive Server. ¿Dónde corre el C# de la pantalla y qué la mantiene conectada? · esencial
28. U-N4.9 El cascarón del panel con el sistema de diseño V2. ¿Qué queda a la vista en todas las pantallas y cómo se llega a cada sección? · esencial; el tema oscuro, sin fuente en el Plan
29. U-N3.3 Autenticación. ¿Cómo sabe el servidor quién llama, y cómo ingresa la persona al panel? · esencial; el token de la API, sin fuente en el Plan
30. U-N3.4 Autorización por niveles. ¿Puede esta identidad hacer esta operación, aunque nadie haya marcado el endpoint? · esencial en los niveles 1 y 2; las cuentas de técnico y de consulta, complementario; T-N3.4.4, opcional
31. U-N3.5 Secretos y configuración. ¿Dónde viven la contraseña de la base y la clave de firma para que no queden en el repositorio? · esencial la cadena de conexión; la clave de firma, sin fuente en el Plan
32. U-N3.6 Identidad en la trazabilidad. ¿Quién escribió este tramo, sin que nadie pueda firmar por otro? · esencial
33. U-N3.7 Lo que no hace falta todavía. ¿Qué mecanismos de seguridad existen que este proyecto no necesita todavía? · opcional · **Entero** (no tiene secciones)
34. U-N4.2 Flujo e inventario de estados. ¿Qué pasos, decisiones, errores y estados atraviesa el usuario en el alta? · esencial
35. U-N4.3 Formularios, validación y ABM (alta, baja y modificación). ¿Cómo se carga, lista y corrige un tramo sin que la pantalla decida la regla? · esencial; T-N4.3.4, sin fuente en el Plan
36. U-N4.4 Asistentes, diálogos, estilos. ¿Cómo se reutilizan pasos, diálogos y estilos sin copiarlos? · complementario
37. U-N4.5 Ingreso y vista por nivel. ¿Qué ve cada nivel, y por qué ocultar un botón no protege nada? · esencial
38. U-N4.6 Interop con JavaScript. ¿Cómo uso desde C# un JavaScript que escribo yo? · complementario
39. U-N4.10 Integrar un proyecto no .NET por bundle JS. ¿Cómo llega a la aplicación un JavaScript que se construye en otro proyecto, y cómo sé dónde se rompió la costura? · complementario
40. U-N4.7 Usabilidad breve y accesibilidad. ¿Completa el usuario el alta sin ayuda, y cómo se escribe un requisito de accesibilidad que pueda fallar? · esencial la prueba con un usuario; heurísticas, tiempo y accesibilidad, complementario; el cuestionario SUS, opcional
41. U-N4.8 Captura sin conexión (C2). ¿Por qué el panel no sirve sin señal, y dónde se enseña la captura en el celular? · opcional

Cierre de la parte 3: H-1 Guía de usuario por nivel, una ficha de lo que falta construir; no cuenta como capítulo · esencial

<a id="u-n1-0"></a>
## U-N1.0 El C# que el proyecto exige

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial

**Marcas de los ejemplos.** E: existe en un repositorio público, citado con ruta y revisión. E\*: existía sin salida; esta guía la capturó en su `SALIDA.md`. Er: sólo en el repositorio remoto, en el commit indicado. AC: construido para esta guía, con carpeta en `Ejemplos/` y `SALIDA.md`. Ext: externo, con su URL. **Marca PPS:** cuánto usa la práctica el tema: esencial, complementario, opcional o sin fuente en el Plan.

**Qué es.** El Plan de Trabajo de la PPS fija el lenguaje del proyecto: «C# sobre .NET 10, versión de soporte extendido (seguridad hasta el 14/11/2028), de código abierto» (Plan de Trabajo de la PPS, cuerpo, fila «Lenguaje y plataforma»). Fija el lenguaje, pero no dice cuánto C# hace falta. Esta unidad lo dice: lista el C# que aparece en los ejemplos de esta parte de la guía, en el orden en que se leen, con su línea en el código del alta del tramo, que la guía construye de [U-N1.1](#u-n1-1) a [U-N1.5](#u-n1-5), y enseña lo que no se enseña en otro lado. De interfaces, `record`, constructores privados y `async`/`await`, aquí va la pregunta y la línea; el desarrollo está en [T-N1.1.3](#t-n1-1-3), donde la arquitectura los usa.

**Para quién.** El practicante de cualquier perfil (A, B o C) que va a leer y escribir el código del alta del tramo (escenario E1, contexto C3; los escenarios E1 a E7 y los contextos C1 a C5 están en el marco de referencia). Conviene leerla desde el inicio, en paralelo con la guía 3, porque el caso la ubica en I0 (incrementos [en el marco de referencia]).

**Qué deja.** Una ficha propia con cada rasgo de C# del inventario marcado como «lo leo», «lo escribo» o «me falta», y dos pruebas escritas a mano sobre una copia del código del tramo. Se comprueba con la prueba de identificación de cada concepto: dada una línea del código del tramo, decir qué rasgo del lenguaje usa y qué problema resuelve (temario de las guías).

**Qué hay que saber antes.** Ninguna unidad del temario. Se da por sabido el C# básico que supone la guía de arquitectura de Lab-Documentos: «qué es una clase, un método y una propiedad, y cómo se ejecuta un comando en una terminal» (en adelante, `ARQ`). Ninguna unidad del temario enseña C# desde cero. Para quien empieza de cero, Microsoft propone empezar por sus tutoriales: «**New to developing software?** Start with the Get started tutorials» ([*Nullable reference types*](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/null-safety/nullable-reference-types), consultado el 2026-12-09; enlace a [*Get started*](https://learn.microsoft.com/en-us/dotnet/csharp/tour-of-csharp/tutorials/)).

**Qué versión del lenguaje.** C# 14. El repositorio de guías no fija `LangVersion`, así que cada proyecto usa la versión que corresponde a su marco, `net10.0`: «the default version aligns with the project's target framework (`TFM`)» ([*Configure language version*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/configure-language-version), consultado el 2026-12-09), y «C# 14 is supported on **.NET 10**» ([*What's new in C# 14*](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-14), consultado el 2026-12-09). Si un tutorial muestra algo que no compila aquí, mirá primero para qué versión está escrito.

**Temas.** T-N1.0.1 Inventario (en la guía completa) · T-N1.0.2 Material (en la guía completa)

<a id="u-n1-9"></a>
## U-N1.9 Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (la apertura, porque sin ella el cierre no tiene con qué comparar; el cierre ejercita el punto 2 de la definición de terminado del Plan de Trabajo de la PPS, T-N5.6.3 [en la guía 2])

**Qué es.** Antes de aprender Clean conviene mirar cómo se escribe hoy, casi siempre, el alta de un tramo: una página con un formulario, un servicio que guarda y una clase que es la tabla. Esta unidad toma esa alta ya escrita, EJ-N1.17, la lee sin cambiarla y marca dónde duele: qué hay que levantar para comprobar una regla y a quién le llega una columna nueva. No se trata de mostrar un error: con una aplicación y pocas reglas, ese esquema es una arquitectura legítima. Se lee en dos bloques. La apertura, acá, abre la guía con el esquema conocido y sus cuatro problemáticas. El cierre, después de [U-N1.5](#u-n1-5), vuelve al mismo código con lo aprendido y responde en qué capa de Clean va cada clase y qué pregunta la ubicó.

**Para quién.** El practicante (perfiles A, B y C del Plan) que va a construir el alta del tramo (E1) y la del bacheo (E2), con el método tradicional o con SDD (desarrollo guiado por especificaciones: el código se escribe con asistencia a partir de una especificación; C1), para el panel web (C2; los escenarios E1 a E7 y los contextos C1 a C5 están en el marco de referencia). También quien llega con la pregunta «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» (CON-2): entra por la guía 3, [U-N7.4](Guia-3-Preliminar.md#u-n7-4), y sigue en el cierre de esta unidad.

**Qué deja.**
- Apertura: en el código de EJ-N1.17, señalar la línea que obliga a levantar la base para comprobar una regla del alta y el cambio de la tabla que llega a la pantalla sin que nadie lo decida. Se comprueba reproduciendo los pasos 5 y 7 de su `SALIDA.md` (las órdenes, en T-N1.9.2, parte 4 [en la guía completa]), o leyéndolos allí, y explicando por qué las mismas siete reglas de EJ-N1.13 pasan con la base apagada (paso 6).
- Cierre: escribir la traducción del alta de un esquema al otro: para cada clase o línea de EJ-N1.17, la pieza de Clean, su capa y la pregunta que la ubicó. Se comprueba con el punto 2 de la definición de terminado del Plan de Trabajo de la PPS (Anexo B; la definición, en T-N5.6.3 [en la guía 2]), «Su regla de negocio está implementada en la capa de aplicación, con pruebas unitarias», leído con el criterio que fija T-N1.9.4 (en la guía completa), y con la pregunta de identificación de la unidad: dada una clase del esquema clásico, como `TramoService.Guardar`, decir a qué pieza de Clean pasa y con qué pregunta la ubicaste.

**Qué hay que saber antes.**
- Apertura: [U-N1.0](#u-n1-0) (esta guía, «El C# que el proyecto exige»). La ficha de T-N1.0.1 (en la guía completa) ubica en EJ-N1.17 casi todo el C# que aparece acá: clase y propiedad, herencia, constructor primario, `Task` con `async` y `await`, lambdas y excepciones. Conviene armarla antes de leer.
- Apertura: abrir una terminal y correr una orden se da por sabido, como en [U-N1.1](#u-n1-1). Correr EJ-N1.17 pide Docker, que enseña el complemento de Entorno (U-N6.2, en el complemento de Entorno); para la apertura alcanza con leer su salida registrada.
- Cierre: esta apertura, [U-N1.4](#u-n1-4) (la entidad `Tramo` y sus reglas, EJ-N1.12) y [U-N1.5](#u-n1-5) (el caso de uso del alta, sus puertos y sus siete pruebas sin base, EJ-N1.13). Qué prueba lleva cada capa es de la guía 2, [T-N5.1.4](Guia-2-Preliminar.md#t-n5-1-4), y cómo se escribe una prueba unitaria, de [U-N5.2](Guia-2-Preliminar.md#u-n5-2): el cierre las nombra y no las explica.
- Cierre: cómo se llega de la historia a las tareas técnicas es de la guía 3, [U-N7.4](Guia-3-Preliminar.md#u-n7-4); acá se remite en una línea.
- La historia HC-2 (el alta del tramo) y el diccionario de datos v1 se dan hechos en [`Caso-De-Estudio.md`](Caso-De-Estudio.md) (§3.2 y §4.3). Cómo se escriben se aprende en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Ejemplo base.** Las cuatro secciones usan el mismo ejemplo, EJ-N1.17. La apertura lo lee y lo anota; el cierre lo traduce a la cadena de código de la guía (EJ-N1.11 a EJ-N1.13).

**EJ-N1.17 (AC, con `SALIDA.md`).**
- **Qué demuestra.** El alta de un tramo escrita en el esquema clásico: un solo proyecto web, repartido en las carpetas `Pages/`, `Services/`, `Data/` y `Models/`. La clase `Models/Tramo.cs` es a la vez la tabla, el formulario y la respuesta del listado. Sus pruebas (código que llama al alta y comprueba el resultado, escrito con NUnit 4.3.2) comprueban las mismas siete reglas del alta que EJ-N1.13, pero contra PostgreSQL, porque en este esquema no hay otra forma.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; para las pruebas, una base PostgreSQL, la imagen `postgis/postgis:18-3.7` (el ejemplo usa PostgreSQL y no PostGIS); red para el primer *restore* (la descarga de los paquetes). Los paquetes salen del `Directory.Packages.props` de la raíz del repositorio de guías: `Microsoft.EntityFrameworkCore` y `Microsoft.EntityFrameworkCore.Relational` 10.0.12, y `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3.
- **Resultado esperado.** El de la corrida del 2026-12-09, con el SDK y la base de las precondiciones (la huella de la base, el *digest*, es `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`): el build da 0 avisos y 0 errores; con la base, las 8 pruebas en verde; con la base apagada, las siete del alta en rojo; con la misma conexión apagada, las siete de EJ-N1.13 en verde; una propiedad nueva en `Models/Tramo.cs` aparece sola en el JSON del listado; sin la variable de la conexión, las 8 quedan ignoradas, no fallan.
- **Dónde.** `Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico/` del repositorio de guías, con `README.md` y `SALIDA.md`. La carpeta entró al repositorio en la revisión `264647b`.
- **Datos.** Los del conjunto de ejemplo del caso (`Caso-De-Estudio.md` §3.1): las rutas `RN9999`, `RN9998` y `RH0001`, y el tramo `RN99990020`, pavimentado, de 0 a 12,5 km. El alta prueba con `RN99990040`, del km 20 al 31,5, y la cuenta `carga.norte`. Son ILUSTRATIVOS, como los nombres de las clases (`TramoService`, `TramosContext`).

Para correrlo, desde la raíz del repositorio de guías (la orden completa, con cada paso, está en `SALIDA.md`; las opciones de `docker run` se explican en U-N6.2 [en el complemento de Entorno], la unidad dueña):

```bash
# la base, con los datos en memoria: se borran al pararla
docker run -d --rm --name ej-n1-17-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# esperar a que la base acepte conexiones: puede tardar (150 s en una corrida, 2 s en otra)
until docker exec ej-n1-17-pg pg_isready -h localhost -U postgres -q; do sleep 2; done

# el SDK, en la misma red que la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n1-17-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N1.17-Alta-Esquema-Clasico \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 dotnet test EJ-N1.17-Alta-Esquema-Clasico.slnx

docker stop ej-n1-17-pg
```

Si `dotnet test` arranca antes de que la base esté lista, las pruebas no la encuentran, como en el paso 5 (allí, a propósito): por eso la espera. La espera usa `pg_isready`, el programa de PostgreSQL que dice si la base ya acepta conexiones. Esta secuencia se corrió en ese orden, con dos diferencias que `SALIDA.md` explica (la base en primer plano, en otra terminal, y el SDK sin `-it`): la espera respondió a los 2 s, y `dotnet test` terminó así (`SALIDA.md`, «La secuencia de la guía, con la espera de `pg_isready`»):

```text
Passed!  - Failed:     0, Passed:     8, Skipped:     0, Total:     8, Duration: 2 s - AltaDeTramo.Tests.dll (net10.0)
```

En la otra corrida registrada, el contenedor del SDK abrió la red y la base se sumó a ella; allí la base tardó 150 s (`SALIDA.md`, «Espera de la base»).

La variable `ConnectionStrings__TramosPruebas` es sólo de las pruebas: cada clase de pruebas crea su propia base a partir de ese nombre, la borra y la vuelve a crear en cada prueba.

**Temas.** Apertura: T-N1.9.1 El esquema conocido y su modelo de persistencia (en la guía completa) · T-N1.9.2 Las cuatro problemáticas (en la guía completa). Cierre, después de [U-N1.5](#u-n1-5): T-N1.9.3 Las preguntas que ubican cada pieza (en la guía completa) · T-N1.9.4 Del backlog a las clases: el alta del tramo en los dos esquemas (en la guía completa).

```mermaid
flowchart LR
  A["U-N1.9 apertura"] --> B["U-N1.1 a U-N1.4"]
  B --> C["U-N1.5"]
  C --> D["U-N1.9 cierre"]
```

<a id="u-n1-1"></a>
## U-N1.1 Solución, proyecto, referencia y paquete

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial

**Qué es.** El caso de estudio va a repartir su código en varios proyectos, y lo van a compilar varias personas en varias computadoras. Esta unidad enseña lo mínimo para que uno de esos proyectos use lo que escribió otro, con qué versión de .NET compila todo el equipo, y qué C# aparece en cuanto el código se reparte. El paquete NuGet se nombra aquí, como vecino de la referencia, y se evalúa en T-N1.7.3 (en la guía completa).

**Para quién.** El practicante que va a armar el esqueleto del caso (escenario E1, contexto C3; los escenarios E1 a E7 y los contextos C1 a C5 están en el marco de referencia), con C# básico y sin experiencia previa en soluciones de varios proyectos.

**Qué deja.** Fijar el SDK del repositorio con `global.json`, crear una solución con dos proyectos, unirlos con una referencia y explicar, con la salida del compilador, por qué el `using` solo no alcanza. Se comprueba reproduciendo EJ-N1.1 (su `SALIDA.md`, con la falla provocada) y respondiendo la pregunta de identificación de [T-N1.1.2](#t-n1-1-2) (temario de las guías).

**Qué hay que saber antes.** [U-N1.0](#u-n1-0) (guía 1, «El C# que el proyecto exige»): clase, método y propiedad. Además, abrir una terminal y correr una orden: se da por sabido, porque ninguna unidad del temario lo enseña. Viene de la apertura de [U-N1.9](#u-n1-9), que mostró por qué conviene separar el código; esta unidad muestra con qué se separa.

**Temas.** [T-N1.1.1 Versión de la plataforma](#t-n1-1-1) · [T-N1.1.2 Solución, proyecto, referencia](#t-n1-1-2) · [T-N1.1.3 El C# de la arquitectura](#t-n1-1-3)

<a id="t-n1-1-1"></a>
### T-N1.1.1 Versión de la plataforma

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.1 (E, ver [T-N1.1.2](#t-n1-1-2): sólo el entorno, pasos 0 y 1.2)

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir la versión de .NET del proyecto por su soporte, y a fijar en un archivo la herramienta con la que compila todo el equipo.

**Qué se necesita.** Una terminal, y el SDK de .NET instalado o la imagen de contenedor del SDK (la orden `docker run` está en [T-N1.1.2, parte 4](#t-n1-1-2)).

El caso lo van a construir varias personas en varias computadoras, y al final alguien lo va a levantar en una que nunca lo tuvo (E4). Si cada uno compila con la versión que tiene instalada, el mismo código puede comportarse distinto y nadie sabe por qué. Dos decisiones lo evitan: qué versión de la plataforma usa el proyecto, elegida por cuánto tiempo recibe parches, y un archivo, `global.json`, que hace que todos compilen con la misma versión del SDK. Esta sección enseña las dos; la siguiente, [T-N1.1.2](#t-n1-1-2), arranca con ese archivo en la carpeta.

#### 2. Definición

El SDK (*software development kit*) es el conjunto de herramientas que crea, compila, prueba y ejecuta código .NET; se usa con una sola orden, `dotnet`, desde la terminal (la guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`, §1.1). El *runtime* es lo que ejecuta el programa ya compilado: «La línea `Version` del SDK es la de la herramienta que compila; la del `Host` es la del runtime que ejecuta» (`ARQ` §0.6). Un número de versión del SDK tiene la forma `x.y.znn`: «`x` is the major version. `y` is the minor version. `z` is the feature band. `nn` is the patch version» ([Microsoft Learn, *global.json overview*](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json)). En `10.0.403`, la versión mayor es 10, la menor 0, la banda de funciones (*feature band*) 4 y el parche 03.

**¿Qué versión de la plataforma conviene para un sistema que tiene que seguir recibiendo parches cuando la práctica termine, y hasta cuándo los recibe?**

**Respuesta: .NET 10, una versión LTS (soporte de largo plazo), con parches hasta el 14 de noviembre de 2028.**

Resuelve elegir por el soporte y no por el número. Microsoft publica dos tipos de versión: «LTS releases get free support and patches for three years. STS releases get free support and patches for two years», y «Even numbered releases are LTS releases». Su tabla dice de .NET 10: «November 11, 2025 | … | LTS | Active | November 14, 2028» ([.NET and .NET Core Support Policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core)). El Plan de Trabajo de la PPS fija lo mismo: «C# sobre .NET 10, versión de soporte extendido (seguridad hasta el 14/11/2028), de código abierto; migrar a la siguiente es mantenimiento» (Plan de Trabajo de la PPS, cuerpo, fila «Lenguaje y plataforma»). **Qué no es:** «la última versión». La última es .NET 11, y la misma tabla la da así: «.NET 11 | November 10, 2026 | 11.0.1 | December 8, 2026 | STS | Active | November 14, 2028». Termina el mismo día que .NET 10, así que la fecha sola no decide entre las dos. Desempatan tres cosas: .NET 10 es LTS y .NET 11 es STS; el Plan fija la 10 y trata el paso a la siguiente como mantenimiento; y todas las salidas de esta guía se capturaron con el SDK 10.0.403. Una versión posterior conviene cuando su soporte llega más lejos, y eso se mira en esa página, con la fecha de consulta (criterio de esta guía). .NET 8 y .NET 9 figuran en la misma página entre las versiones sin soporte, con fin el 10 de noviembre de 2026. Tampoco es el número de parche: la página da como último parche de .NET 10 el «10.0.16 | December 8, 2026», y los parches llegan dentro de la misma versión, sin cambiar de plataforma.

**¿Cómo se consigue que cada integrante compile con la misma herramienta, aunque tenga otras instaladas?**

**Respuesta: con un archivo `global.json` en la raíz del repositorio, que fija la versión del SDK.**

Resuelve que el resultado no dependa de la computadora: «The *global.json* file allows you to define which .NET SDK version is used when you run .NET CLI commands». La orden `dotnet` lo busca empezando por «the current working directory», y «searches up through ancestor directories» (*global.json overview*): vale para todo lo que se corra dentro de la carpeta del repositorio o debajo de ella. **Qué no es:** la versión para la que se compila el programa. Eso lo dice el `.csproj` de cada proyecto, con `<TargetFramework>net10.0</TargetFramework>` (salida de EJ-N1.1, paso 1.10b), y Microsoft separa las dos cosas: «Selecting the .NET SDK version is independent from specifying the runtime version a project targets» (misma página). Tampoco es una instalación: si el SDK pedido no está, `global.json` no lo descarga, y la orden falla (parte 4).

El artefacto que deja esta sección es un `global.json` en la raíz, con una versión de un SDK de .NET 10. Es el primer archivo de la carpeta de EJ-N1.1, y con él empieza la pregunta siguiente: ¿qué conjunto de archivos compila ese SDK de una vez? ([T-N1.1.2](#t-n1-1-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El esqueleto del alta del tramo compila con el SDK de `global.json` desde el primer `dotnet new` | C3: igual en el compromiso y en los Bloques 1 y 2 (incrementos [en el marco de referencia]) |
| E2 | El bacheo se suma a la misma solución, con el mismo `global.json` | Ninguno |
| E4 | Es donde más se nota: en otra computadora, `dotnet` usa el SDK que pide `global.json` o falla si no lo encuentra; con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, el SDK viaja dentro del contenedor | Levantar todo desde cero es del complemento de Entorno, U-N6.5 (en el complemento de Entorno) |
| E7 | La versión se decide antes de escribir código y queda en el ADR de la estructura (T-N1.7.2, en la guía completa) | C3: el Plan ya fija .NET 10 (Plan de Trabajo de la PPS, cuerpo, fila «Lenguaje y plataforma») |
| E3, E5, E6 | No aplica: QGIS (E3) no compila .NET; la aplicación de captura de E5 es de la guía 7, que declara su propio entorno; la revisión en oficina (E6) no decide versiones | — |

En C1 el archivo es el mismo con las dos líneas (en el marco de referencia): B, el método tradicional, y C, SDD. Con B, la versión es una decisión del equipo que queda en el ADR; con C, entra en la constitución como restricción, y el agente que genera código la respeta (criterio de esta guía, por analogía con la tabla de referencias del temario).

#### 4. Ejemplos concretos

**EJ-N1.1 (E, ver [T-N1.1.2](#t-n1-1-2)).** Esta sección usa sólo el entorno de ese ejemplo: el `global.json` del repositorio de guías y lo que responde `dotnet`. Muestra qué SDK usa la orden en la carpeta del archivo; con un solo SDK instalado, no distingue si lo eligió el archivo. Precondiciones: el repositorio de guías clonado, y el SDK 10.0.403 instalado o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`.

El archivo, en la raíz del repositorio de guías (no se escribe a mano: se copia):

```json
{
  "sdk": {
    "version": "10.0.403",
    "rollForward": "latestPatch",
    "allowPrerelease": false
  }
}
```

- `version` lleva el número completo: el campo «Requires the full version number, such as 10.0.100» y «Doesn't support version numbers like 10, 10.0, or 10.0.x».
- `rollForward` dice qué se acepta si esa versión no está. Con `latestPatch`: «Uses the latest installed patch level that matches the requested major, minor, and feature band with a patch level that's greater than or equal to the specified value. If not found, fails». Es decir, 10.0.403 o un parche posterior de la banda 4, y nada más.
- `allowPrerelease` dice si se aceptan versiones preliminares: «Indicates whether the SDK resolver should consider prerelease versions». Si no se escribe, fuera de Visual Studio las acepta: «If you're **not** in Visual Studio, the default value is `true`»; por eso el archivo lo fija en `false` (las cuatro citas, *global.json overview*).

Resultado esperado, tal como salió en el contenedor (EJ-N1.1, corrida 2, pasos 0 y 1.2, 2026-12-09):

```text
$ dotnet --list-sdks
10.0.403 [/usr/share/dotnet/sdk]
$ dotnet --version
10.0.403
```

`--list-sdks` muestra los SDK instalados, y `--version`, el que va a usar la orden en esa carpeta: el que eligió `global.json`. En el contenedor hay uno solo, así que las dos líneas coinciden con el archivo o sin él: esta salida muestra qué SDK se usa, pero no prueba que lo haya elegido `global.json`. En una computadora con varios SDK, la segunda línea es la que importa. Cuando ningún SDK instalado cumple el archivo, `dotnet` no arranca. Con un `global.json` que pide 10.0.404 con `latestPatch`, en la imagen que tiene sólo 10.0.403, `dotnet --version` sale con 155 (`SALIDA.md`, corrida 3):

```text
$ dotnet --version
The command could not be loaded, possibly because:
  * You intended to execute a .NET application:
      The application '--version' does not exist or is not a managed .dll or .exe.
  * You intended to execute a .NET SDK command:
      A compatible .NET SDK was not found.

Requested SDK version: 10.0.404
global.json file: /tmp/ausente/global.json

Installed SDKs:

Install the [10.0.404] .NET SDK or update [/tmp/ausente/global.json] to match an installed SDK.
```

El aviso nombra la versión pedida y el archivo que la pide. `latestPatch` no acepta un parche anterior: 10.0.403 no cumple un pedido de 10.0.404. `dotnet new` falla igual; sin el archivo, la misma imagen da `10.0.403`. La lista de SDK que sigue a «Installed SDKs:» sale por la salida normal, y en la `SALIDA.md` aparece al final del aviso.

Para un repositorio propio se copia este archivo, o se crea con `dotnet new globaljson`. El laboratorio de `ARQ` lo hizo con `dotnet new globaljson --sdk-version "$(dotnet --version)" --roll-forward latestFeature`, que fija el SDK instalado y deja pasar bandas posteriores (`ARQ` §1.2, captura `L01-nueva-solucion.txt`, SDK 10.0.400). El repositorio de guías elige `latestPatch`, más estricto, porque sus salidas se capturaron con 10.0.403 (criterio de esta guía).

Dónde: `global.json` en la raíz del repositorio de guías (revisión `79d501f`); salida, `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md`, corridas 2 y 3 (revisión A CONSTRUIR: se fija al versionar la carpeta).

#### 5. Preguntas guía

- Un compañero dice «a mí me compila» y a vos no: ¿qué dos órdenes le pedís que corra en la raíz del repositorio, y qué tienen que mostrar?
  - *Pista:* el resultado esperado de [T-N1.1.1, parte 4](#t-n1-1-1) y el párrafo que lo sigue.
- Te pasan un repositorio con `"rollForward": "latestMajor"`: ¿qué SDK va a usar cada integrante, y qué queda fijo?
  - *Pista:* el campo `rollForward` en [T-N1.1.1, parte 4](#t-n1-1-1) y los antipatrones de la parte 6.
- ¿Qué página y qué fecha mirás antes de proponer pasar a otra versión de .NET?
  - *Pista:* la primera pregunta de [T-N1.1.1, parte 2](#t-n1-1-1) y su «Qué no es».
- ¿Cuándo no aplica? En un guion de una sola persona, que se corre una vez: «If you always want to use the latest SDK version that is installed on your machine, no *global.json* file is needed». En cuanto hay un segundo integrante o una integración continua, aplica: «In CI (continuous integration) scenarios, however, you typically want to specify an acceptable range for the SDK version» (*global.json overview*).
  - *Pista:* la fila E4 de [T-N1.1.1, parte 3](#t-n1-1-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Usamos .NET, la última» | «.NET 10, LTS, con soporte hasta el 14-11-2028, según la página de soporte consultada el 2026-12-09; .NET 11, STS, termina el mismo día, y el Plan y las salidas capturadas fijan la 10» |
| Sin `global.json`: cada uno compila con lo que tiene instalado | `global.json` en la raíz, con la versión completa y `rollForward` escrito |
| `"version": "10.0"` | `"version": "10.0.403"` |
| Cambiar `<TargetFramework>` para «usar otro SDK» | `TargetFramework` dice para qué runtime se compila; el SDK lo elige `global.json` |

**Antipatrones.** Dejar `global.json` en una subcarpeta y correr las órdenes desde la raíz: la búsqueda va hacia arriba, no hacia abajo. Usar `latestMajor` y creer que fija algo: acepta cualquier SDK igual o posterior. Elegir la versión por el número, sin la fecha de fin de soporte.

**Puntos clave.**
- La versión se elige por su soporte: .NET 10 es LTS, hasta el 14-11-2028. .NET 11 es STS y termina el mismo día; desempatan la línea LTS, el Plan y el SDK con que se capturaron las salidas.
- `global.json` fija el SDK que compila; el `.csproj` fija el runtime para el que se compila.
- `dotnet --version`, corrido en la carpeta del repositorio, dice qué SDK se está usando.
- Si el SDK pedido no está, la orden falla; el archivo no instala nada.

#### 7. Anexo

Plantilla comentada de `global.json` (el archivo admite comentarios: «Comments in *global.json* files are supported using JavaScript or C# style comments», *global.json overview*):

```jsonc
{
  "sdk": {
    // ¿Con qué SDK exacto se capturaron las salidas del repositorio? Número completo: mayor.menor.banda y parche.
    "version": "10.0.403",
    // ¿Qué se acepta si esa versión no está instalada? latestPatch: sólo parches posteriores de la misma banda.
    "rollForward": "latestPatch",
    // ¿Se aceptan versiones preliminares? En un repositorio de equipo, no.
    "allowPrerelease": false
  }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `version` | ¿Con qué SDK se capturaron las salidas que el repositorio promete? |
| `rollForward` | ¿Qué diferencia de versión aguanta el equipo sin volver a capturar? |
| `allowPrerelease` | ¿Alguien necesita probar una versión preliminar en este repositorio? |
| `errorMessage` (optativo, desde el SDK 10) | ¿Qué tiene que leer quien no tiene el SDK pedido? «Specifies a custom error message displayed when the SDK resolver can't find a compatible .NET SDK» (*global.json overview*). El repositorio de guías no lo usa |
| Dónde va el archivo | ¿Desde qué carpeta se corren las órdenes? En ésa o en una de arriba |

**Lista de verificación.**
- [ ] La versión elegida tiene soporte vigente, con la fecha de consulta de la página de Microsoft.
- [ ] `global.json` está en la raíz del repositorio, con la versión completa.
- [ ] `rollForward` está escrito, y el equipo sabe qué acepta.
- [ ] `dotnet --version`, corrido en la raíz, da la versión del archivo.

**Fuentes.** [.NET and .NET Core Support Policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core) (2026-12-09); [Microsoft Learn, *global.json overview*](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json) (2026-12-09); `ARQ` §0.6, §1.1 y §1.2, en [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (versión 2.5.0, revisión `19fa5b9`), con la captura `L01-nueva-solucion.txt` (revisión `203ebd7`); `global.json` y `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` del repositorio de guías.

<a id="t-n1-1-2"></a>
### T-N1.1.2 Solución, proyecto, referencia

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.1 (E)

#### 1. Resumen ejecutivo

**Qué se aprende.** A unir dos proyectos de .NET para que uno use las clases del otro, y a leer el error cuando falta esa unión.

**Qué se necesita.** C# básico (clase, método, propiedad), una terminal y el SDK fijado en `global.json` ([T-N1.1.1](#t-n1-1-1)).

El código del caso no vive en un solo archivo: se reparte en proyectos, y un proyecto no ve las clases de otro por estar en la carpeta de al lado ni por llamarse parecido. Lo que lo deja verlas es una línea en su archivo de proyecto, y esa línea tiene dirección. Esta sección muestra esa línea, la falla que aparece sin ella y por qué escribir `using` no la reemplaza. Todo lo que viene después en la guía, empezando por la regla de dependencia (T-N1.2.1, en la guía completa), se arma decidiendo hacia dónde apuntan esas líneas.

#### 2. Definición

**¿Qué conjunto de archivos compila .NET de una vez, y entrega como un único archivo de código compilado?**

**Respuesta: el proyecto, un archivo `.csproj` con el código de su carpeta.**

Resuelve qué se compila junto: `dotnet build` convierte cada proyecto en un ensamblado, un `.dll` (`ARQ` §1.1). **Qué no es:** una carpeta. Lo que hace un proyecto es su `.csproj`, que abarca «los archivos de código de su carpeta»; una carpeta vecina con su propio `.csproj` es otro proyecto, aunque esté en la misma solución (`ARQ` §1.1).

**¿Qué archivo junta varios proyectos para abrirlos, compilarlos y probarlos juntos?**

**Respuesta: la solución, que con el SDK 10 es un archivo `.slnx`.**

Resuelve trabajar con varios proyectos a la vez. **Qué no es:** un proyecto; «no compila nada por sí mismo» y no hace que un proyecto vea a otro (`ARQ` §1.1). `dotnet new sln` crea `.slnx` con el SDK 10.0.403 (salida de EJ-N1.1, corrida 1, paso 1.3).

**¿Qué le permite a un proyecto usar los tipos de otro?**

**Respuesta: una referencia de proyecto, la línea `<ProjectReference>` de su `.csproj`, que apunta en una sola dirección.**

Resuelve quién puede conocer a quién: el compilador deja usar los tipos públicos (las clases declaradas `public`, por ejemplo) del proyecto referenciado, «y nunca al revés» (`ARQ` §1.3). **Qué no es:** el `using`. El espacio de nombres (`namespace Viales.Dominio;`) es sólo un nombre que agrupa clases y no crea ninguna dependencia (`ARQ` §1.1). Un `using` «enables you to use types defined in a namespace without specifying the fully qualified namespace» ([Microsoft Learn, *The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive)): acorta nombres que el proyecto ya ve, pero no agrega nada que no vea (`ARQ` §1.4). Tampoco es un paquete NuGet (`<PackageReference>`), que trae código de afuera de la solución y se evalúa en T-N1.7.3 (en la guía completa).

```mermaid
flowchart LR
  C["Viales.Consola<br/>(console)"] -->|ProjectReference| D["Viales.Dominio<br/>(classlib)"]
```

La flecha dice que la consola puede usar `Tramo`; el dominio no sabe que la consola existe. Si se agrega también la flecha de vuelta, la orden que la agrega termina bien, pero `dotnet build` falla con `MSB4006`, un error de MSBuild, el motor que ordena la compilación: en la restauración, que corre antes de compilar, no puede decidir qué proyecto va primero (`ARQ` §1.5; captura `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L04-ciclo-compilar.txt` de Lab-Documentos, medido entre dos bibliotecas). El artefacto que deja esta sección, una solución con una flecha, es el que usa la pregunta siguiente: ¿hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base? (T-N1.2.1, en la guía completa).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El esqueleto del alta del tramo es una solución con varios proyectos unidos por referencias | C3: en I0 (en el marco de referencia) se entiende sin código; en I1 se construye (incrementos) |
| E2 | El bacheo usa los mismos proyectos y las mismas flechas que E1 | Ninguno: no se agrega un proyecto |
| E3 | No aplica: la geometría se corrige desde QGIS, contra la base, sin tocar referencias | — |
| E4 | Las referencias viajan en los `.csproj` del repositorio: en otra computadora, `dotnet build` las sigue sin pasos a mano | Con el SDK de `global.json` ([T-N1.1.1](#t-n1-1-1)) |
| E5 | Fuera del compromiso: un cliente sin conexión que comparta tipos con la API se resuelve en T-N1.6.3 (en la guía completa) | C2: cliente MAUI |
| E6 | No aplica: es revisión en oficina, sin una decisión de proyectos propia | — |
| E7 | Decidir si hace falta un segundo proyecto, antes de escribir código | Ver «¿Cuándo no aplica?» en la parte 5 |

En C1 no hay diferencia de contenido: con B o con C las referencias son las mismas. Con C, la tabla de referencias permitidas entra en la especificación como restricción (el temario de las guías).

#### 4. Ejemplos concretos

**EJ-N1.1 (E).** Demuestra que una consola usa una clase de una biblioteca sólo si tiene la referencia, y que sin ella el `using` no compila. Precondiciones: el SDK de `global.json` (10.0.403) y una carpeta vacía con ese `global.json`; sin instalar el SDK, las mismas órdenes corren dentro de la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, con el `docker run` que trae la `SALIDA.md` del ejemplo. Los nombres `Viales.Dominio`, `Viales.Consola` y el tramo `RN-0001-A` de 12,5 km son ILUSTRATIVO: inventados para el ejemplo. El código `RN-0001-A` no sigue el formato del diccionario del caso (`Caso-De-Estudio.md` §4.3, por ejemplo `RN99990020`): este ejemplo es anterior al caso y sólo muestra la referencia; desde EJ-N1.11, el código de la guía usa el formato del diccionario.

Sin el SDK instalado, la corrida entera se reproduce con la orden de la `SALIDA.md`, desde la raíz del repositorio de guías, con el guion de la corrida 2 guardado como `ej-n1-1.sh` (está en la misma `SALIDA.md`, «El guion de la corrida 2»); el repositorio se monta sólo para leer (las opciones de `docker run` se explican en U-N6.2 [en el complemento de Entorno], la unidad dueña):

```bash
docker run --rm -v "$PWD":/src:ro -w /tmp \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  mcr.microsoft.com/dotnet/sdk:10.0.403 \
  bash -c "$(cat ej-n1-1.sh)"
```

Paso a paso, con el SDK instalado:

```bash
dotnet --version                       # 10.0.403
dotnet new sln -n Viales               # crea Viales.slnx
dotnet new classlib -n Viales.Dominio -o src/Viales.Dominio --framework net10.0
dotnet new console  -n Viales.Consola -o src/Viales.Consola --framework net10.0
rm src/Viales.Dominio/Class1.cs        # la clase vacía que trae la plantilla
```

`classlib` y `console` son plantillas de `dotnet new`: una biblioteca de clases, que no se ejecuta sola, y una aplicación de consola, que sí. La biblioteca trae `Class1.cs`, una clase vacía que el ejemplo no usa, y se borra. Antes de seguir se escriben a mano dos archivos: `Tramo.cs` es nuevo, y `Program.cs` reemplaza el que trae la plantilla de consola.

```csharp
// src/Viales.Dominio/Tramo.cs — public: sin él, la consola no la ve aun con la referencia
namespace Viales.Dominio;

public class Tramo
{
    public string Codigo { get; }
    public double LongitudKm { get; }

    public Tramo(string codigo, double longitudKm)
    {
        Codigo = codigo;
        LongitudKm = longitudKm;
    }

    public string Describir() => $"Tramo {Codigo}: {LongitudKm} km";
}
```

```csharp
// src/Viales.Consola/Program.cs
using Viales.Dominio;

var tramo = new Tramo("RN-0001-A", 12.5);
Console.WriteLine(tramo.Describir());
```

`Program.cs` no tiene clase ni método `Main`: las plantillas de consola usan instrucciones de nivel superior, y `Console` se usa sin `using System;` porque el SDK agrega `using` globales implícitos ([*The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive)).

Con los dos archivos escritos, se suman los proyectos a la solución, se agrega la referencia y se compila:

```bash
dotnet sln add src/Viales.Dominio src/Viales.Consola
dotnet add src/Viales.Consola reference src/Viales.Dominio
dotnet build
dotnet run --project src/Viales.Consola --no-build
```

`dotnet add … reference` tiene un alias con el sustantivo primero, `dotnet reference add`, que Microsoft recomienda para guiones y documentación (`ARQ` §1.2).

Resultado esperado: `dotnet add … reference` escribe `<ProjectReference Include="..\Viales.Dominio\Viales.Dominio.csproj" />` en el `.csproj` de la consola; el build da `Build succeeded.` con 0 errores, `Viales.Dominio` se compila antes que `Viales.Consola`, y la corrida escribe `Tramo RN-0001-A: 12.5 km`. El separador decimal depende de la configuración regional: «By default, an interpolated string uses the current culture» ([Microsoft Learn, *String interpolation*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated)), así que en una computadora en español puede verse `12,5`.

**La falla provocada.** Si se quita la referencia y el `using` queda, el build falla con un error `CS` y código de salida 1 (el número que devuelve cada orden al terminar: 0 dice que terminó bien; los códigos `CS` son del compilador de C#). En la captura L03, con dos bibliotecas, salieron `CS0234` (el espacio de nombres «does not exist», porque `MyProject` existía en el proyecto que fallaba) y `CS0246` (el tipo «could not be found»); con el SDK 10.0.403 y los nombres de este ejemplo, el error es uno solo: `Program.cs(1,7): error CS0246: The type or namespace name 'Viales' could not be found (are you missing a using directive or an assembly reference?)` (salida capturada, EJ-N1.1, corrida 2, paso 1.10b). El número entre paréntesis del mensaje es (línea, columna): la línea 1 es el `using`, y lo que el compilador no encuentra es el espacio de nombres entero. La pista está al final: *assembly reference* (`ARQ` §1.4). Para quitarla, la orden lleva la ruta del `.csproj`:

```bash
dotnet remove src/Viales.Consola reference src/Viales.Dominio/Viales.Dominio.csproj
dotnet build src/Viales.Consola
```

⚠ **Trampa:** con la ruta de la carpeta, `dotnet remove … reference src/Viales.Dominio` responde «could not be found», **sale con código 0 y no quita nada**; el build siguiente compila y la falla no aparece. Se midió tres veces: con el SDK 10.0.400 (`L05-quitar-con-carpeta.txt`) y en las dos corridas de EJ-N1.1 con el 10.0.403 (paso 1.10a de la corrida 2). Leé el mensaje, no sólo el código de salida.

Dónde: `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` en el repositorio de guías (pasos, trampa y falla con el SDK 10.0.403, corrida 2 del 2026-12-09; revisión A CONSTRUIR: se fija al versionar la carpeta); captura L03 con dos bibliotecas, ciclo y trampa con la carpeta, `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/` de Lab-Documentos, `L03`, `L04` y `L05` (revisión `203ebd7`, SDK 10.0.400).

#### 5. Preguntas guía

- ¿Qué proyecto se compila primero, y cómo lo ves en la salida de `dotnet build`?
  - *Pista:* el resultado esperado de [T-N1.1.2, parte 4](#t-n1-1-2).
- Te pasan una solución que no compila con `CS0246` en una línea que usa un tipo de otro proyecto: ¿qué archivo abrís primero, y qué buscás en él?
  - *Pista:* «La falla provocada» de [T-N1.1.2, parte 4](#t-n1-1-2) y la tercera pregunta de la parte 2.
- ¿Por qué una orden que terminó con código 0 puede no haber hecho lo que pediste?
  - *Pista:* la «Trampa» de [T-N1.1.2, parte 4](#t-n1-1-2).
- ¿Cuándo no aplica? Cuando nada del código necesita estar protegido de otra parte: un prototipo o un guion con pocas reglas. Un segundo proyecto sólo impide lo que su referencia no permite; si no hay nada que impedir, no aporta (`ARQ` §1.6).
  - *Pista:* la fila E7 de [T-N1.1.2, parte 3](#t-n1-1-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Agregué el `using` y no anda: falta instalar algo» | «Falta la referencia: el `.csproj` de la consola no tiene `<ProjectReference>` al dominio» |
| «`dotnet remove` dio 0, ya la quité» | «Dio 0 pero dijo *could not be found*: `dotnet list … reference` muestra que sigue» |
| Los dos proyectos se referencian entre sí «para que se vean» | Una sola flecha, elegida a propósito |

**Antipatrones.** Creer que la carpeta vecina o el nombre del espacio de nombres alcanzan; confiar en el código de salida sin leer el mensaje; agregar la flecha de vuelta para «arreglar» un error y caer en `MSB4006`.

**Puntos clave.**
- El proyecto es lo que se compila; la solución sólo los junta.
- Un proyecto usa los tipos de otro sólo con una `<ProjectReference>`, y esa flecha tiene dirección.
- `using` acorta nombres; no da acceso.
- Para quitar una referencia, la ruta del `.csproj`; y siempre se lee el mensaje.

#### 7. Anexo

Plantilla comentada de la referencia, en el `.csproj` del proyecto que usa al otro:

```xml
<ItemGroup>
  <!-- ¿Qué proyecto necesita usar los tipos de cuál? Esta línea va en el que usa. -->
  <!-- ¿La flecha va hacia el centro (T-N1.2.1)? Si va al revés, no se agrega. -->
  <ProjectReference Include="..\Viales.Dominio\Viales.Dominio.csproj" />
</ItemGroup>
```

| Campo | Pregunta que lo completa |
| --- | --- |
| `Include` | ¿Cuál es la ruta, relativa a este `.csproj`, del `.csproj` al que se apunta? |
| El archivo donde va | ¿Cuál de los dos proyectos es el que usa? |

**Lista de verificación.**
- [ ] La solución lista los dos proyectos (`dotnet sln list`).
- [ ] `dotnet list <proyecto> reference` muestra la flecha en el sentido elegido, y sólo en ése.
- [ ] `dotnet build` da 0 errores y compila primero el proyecto referenciado.
- [ ] Sin la referencia (quitada con la ruta del `.csproj`), el mismo `using` no compila: el build sale con 1 y un error `CS`.

**Fuentes.** `ARQ` §1.1 a §1.6 ([hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`), con las capturas `L03`, `L04` y `L05` de `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/` (revisión `203ebd7`); [Microsoft Learn, *The using directive*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/using-directive) (2026-12-08); [Microsoft Learn, *String interpolation*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/tokens/interpolated) (2026-12-08); `Ejemplos/01-Clean/EJ-N1.1-Solucion-Dos-Proyectos/SALIDA.md` del repositorio de guías.

<a id="t-n1-1-3"></a>
### T-N1.1.3 El C# de la arquitectura

Marca PPS: esencial · Escenarios: E1 · Ejemplos: EJ-N1.12 (AC, ver [U-N1.4](#u-n1-4): aquí sólo se leen tres archivos y dos resultados de su salida) · EJ-N1.13 (cadena, ver [U-N1.5](#u-n1-5): aquí sólo se lee un método)

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer tres construcciones de C# que el código de la guía usa desde que se reparte en capas: la interfaz, el `record` y el constructor privado; y a leer un método que espera una respuesta con `async`, `await` y `Task<…>`.

**Qué se necesita.** El C# de [U-N1.0](#u-n1-0) (clase, método, propiedad, `new`) y el proyecto con su referencia de [T-N1.1.2](#t-n1-1-2).

La consola de EJ-N1.1 se escribe con una clase común. El dominio del tramo, no: pide decir qué se necesita sin decir cómo (una interfaz), que dos valores con los mismos datos cuenten como iguales (un `record`) y que un objeto sólo se pueda crear pasando por sus reglas (un constructor privado). Y el alta del tramo le pregunta cosas a la base, que tarda en contestar: el método espera con `await`. Esta sección enseña qué hace cada una en el lenguaje, sobre el código real del tramo. Por qué la arquitectura las usa lo dicen otras secciones: la interfaz, T-N1.3.1 (en la guía completa); el `record` y el constructor privado, [U-N1.4](#u-n1-4); el caso de uso que espera, [U-N1.5](#u-n1-5).

#### 2. Definición

Esta sección no tiene una pregunta propia (el temario de las guías). Como en T-N1.0.2 (en la guía completa), el material la construye concepto por concepto: una pregunta para cada uno de los cuatro rasgos que el inventario de T-N1.0.1 (en la guía completa) manda aquí.

**¿Cómo declara una parte del código lo que necesita que otro haga, sin saber quién lo hace?**

**Respuesta: una interfaz declara qué tiene que saber hacer un tipo, sin decir cómo; la clase que la implementa pone el cómo.**

Resuelve que una parte del código pida algo sin depender de quién lo hace: «An interface defines a contract. Any `class`, `record`, or `struct` that implements that contract must provide an implementation of the members defined in the interface» ([Microsoft Learn, *interface keyword*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/interface)). `ARQ` la define como «Tipo de C# que declara métodos sin implementarlos» (`ARQ`, Anexo D, L2782). **Qué no es:** una clase con código. C# permite que una interfaz traiga un cuerpo («An interface can define a default implementation for a member», misma página), pero en esta guía ninguna lo usa. Tampoco es la «interfaz de usuario», la pantalla: comparten la palabra y nada más.

**¿Qué tipo hace que dos objetos con los mismos datos cuenten como iguales, sin escribir la comparación?**

**Respuesta: un `record` es un tipo cuyos objetos son iguales cuando guardan los mismos datos.**

Resuelve comparar valores por lo que dicen y no por dónde están en memoria. Microsoft lo contrapone a la clase: en una clase, «two objects are equal if they refer to the same object in memory»; en un `record`, «two objects are equal if they are of the same type and store the same values» ([Microsoft Learn, *Records*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/record)). **Qué no es:** una entidad, el objeto que tiene identidad propia aunque cambien sus datos (`ARQ` §3.1). Dos tramos con los mismos datos siguen siendo dos tramos, y la misma página lo advierte: «records and record structs aren't appropriate for use as entity types in Entity Framework Core». Tampoco es sinónimo de «no se puede cambiar»: «While records can be mutable, they're primarily intended for supporting immutable data models» (misma página).

**¿Cómo se impide crear un objeto con `new` sin pasar por el método que comprueba sus reglas?**

**Respuesta: un constructor `private` deja crear el objeto sólo desde adentro de su clase; desde afuera hay que pasar por un método `static` que lo crea.**

Resuelve que no haya un `new` que se saltee las reglas: «If a class has one or more private constructors and no public constructors, other classes (except nested classes) cannot create instances of this class», y se usa «when a method is called to obtain an instance of a class» ([Microsoft Learn, *Private Constructors*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/private-constructors)). **Qué no es:** el *setter* privado, `{ get; private set; }`, que deja leer la propiedad desde cualquier lugar y cambiarla sólo desde adentro (`ARQ` §3.1): uno cierra la creación y el otro la modificación. Tampoco es la regla: el constructor privado sólo cierra la puerta; la regla está en el método que crea, y es tema de [U-N1.4](#u-n1-4).

**¿Cómo espera un método una respuesta que tarda, como la de la base, sin dejar bloqueado el hilo que lo corre?**

**Respuesta: con `await` sobre una tarea (`Task`), dentro de un método marcado `async`.**

Resuelve que un servidor no se quede quieto mientras la base contesta. Microsoft lo dice así: cuando escribís programas de servidor, «you don't want to block threads that might be serving other requests». Una `Task` es un objeto «that represents the ongoing work»; `await` «provides a nonblocking way to start a task, then continue execution when the task completes»; y el modificador `async` en la firma «signals to the compiler that the method contains an `await` expression and contains asynchronous operations» ([Microsoft Learn, *Asynchronous programming*](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/)). `ARQ` lo define como «Forma de escribir operaciones que esperan sin bloquear el hilo» (Anexo D, L2739). **Qué no es:** hacer varias cosas a la vez. La misma página separa lo asincrónico de lo paralelo: preparar un desayuno «is a good example of asynchronous work that isn't parallel». En el código de la guía, cada `await` espera a que termine su tarea antes de seguir con la línea siguiente.

Las tres construcciones y la espera con `await` dejan el código del dominio del tramo listo para leer. La interfaz es la que usa la pregunta de T-N1.3.1 (en la guía completa): ¿cómo guarda el dominio un tramo si no puede nombrar la base?

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El dominio del tramo usa las tres: `Tramo`, clase con constructor privado; `CodigoDeTramo`, `record` con constructor privado; `ITramoRepository`, interfaz (EJ-N1.12). El alta suma un `record` más, `AltaDeTramoCommand` (EJ-N1.13) | C3: en I1 sobre una entidad de ejemplo, en I2 sobre el tramo (incrementos [en el marco de referencia]) |
| E2 | El bacheo es una clase con constructor privado y un `Crear`, como el tramo (EJ-N2.14) | Ninguno |
| E5 | Fuera del compromiso: los tipos que un cliente MAUI comparte con la API son del proyecto `Contracts` (T-N1.6.3, en la guía completa) | C2: cliente MAUI |
| E3, E4, E6, E7 | No aplica: son construcciones del lenguaje, que no cambian según quién edite la geometría (E3), dónde se levante el sistema (E4), cómo se revise en oficina (E6) ni cómo se planifique antes del código (E7) | — |

En C1 no hay diferencia de contenido. Con C, el código lo propone un agente, y quien lo revisa tiene que reconocer estas tres construcciones para saber si el agente respetó la regla: un `new Tramo()` desde afuera, por ejemplo, no compila (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N1.12 (AC, ver [U-N1.4](#u-n1-4)).** El ejemplo se construye y se explica en U-N1.4; esta sección sólo lee tres de sus archivos y dos resultados de su salida. Precondiciones: ninguna para leer; para correrlo, las de U-N1.4. Los códigos y las progresivas son ILUSTRATIVO, con el formato del diccionario (`Caso-De-Estudio.md` §4.3).

Los nombres cambian respecto de EJ-N1.1. Desde EJ-N1.11, el código del caso usa el espacio de nombres `Tramos.<Capa>`, con las capas nombradas en inglés (`Domain`, `Application`, `Infrastructure`, `Contracts`, `WebAPI`), como los proyectos del laboratorio de `ARQ` (`MyProject.Domain`). La carpeta de cada proyecto lleva delante el id del ejemplo (`src/EJ-N1.12.Tramos.Domain/`), pero el espacio de nombres no lo lleva: es `Tramos.Domain`. Qué hace cada capa lo enseña [U-N1.6](#u-n1-6).

La interfaz, en el proyecto del dominio:

```csharp
namespace Tramos.Domain;

/// <summary>
/// Lo que el dominio necesita para guardar y buscar tramos, dicho sin nombrar la base: es un
/// puerto. La implementación vive en Infrastructure; en las pruebas, un repositorio falso.
/// Lo usa el caso de uso del alta (EJ-N1.13).
/// </summary>
public interface ITramoRepository
{
    Task<Tramo?> GetByIdAsync(Guid id, CancellationToken ct = default);

    Task<bool> ExistsByCodigoAsync(CodigoDeTramo codigo, CancellationToken ct = default);

    Task AddAsync(Tramo tramo, CancellationToken ct = default);
}
```

Los tres métodos no tienen cuerpo. Devuelven `Task<…>`: una tarea que termina más tarde con un tramo, o con nada (`Tramo?`), o con un sí o un no; quien la llama la espera con `await` (parte 2). El `CancellationToken` permite cancelar la espera, y `= default` lo hace optativo.

El `record`, con su constructor privado:

```csharp
namespace Tramos.Domain;

public sealed record CodigoDeTramo
{
    private static readonly string[] Prefijos = ["RN", "RH", "RI"];

    public string Valor { get; }

    public string Ruta => Valor[..6];

    // Constructor privado: un código sólo se obtiene con Crear, que comprueba el formato.
    private CodigoDeTramo(string valor) => Valor = valor;

    public static CodigoDeTramo Crear(string? valor)
    {
        if (string.IsNullOrWhiteSpace(valor))
            throw new DomainException("El código de tramo es obligatorio.");

        var limpio = valor.Trim().ToUpperInvariant();
        var formatoValido = limpio.Length == 10
            && Prefijos.Contains(limpio[..2])
            && limpio[2..].All(char.IsAsciiDigit);

        if (!formatoValido)
            throw new DomainException(
                $"El código de tramo «{valor}» no tiene el formato esperado: RN, RH o RI, "
                + "cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).");

        return new CodigoDeTramo(limpio);
    }

    public override string ToString() => Valor;
}
```

(Se omiten los comentarios `///` del archivo.) `sealed` impide que otra clase herede de ésta; `Valor[..6]` son los seis primeros caracteres. La prueba de EJ-N1.12 que compara dos códigos creados con `"RN99990020"` y `" rn99990020 "` espera que sean iguales:

```csharp
var uno = CodigoDeTramo.Crear("RN99990020");
var otro = CodigoDeTramo.Crear(" rn99990020 ");

Assert.That(otro, Is.EqualTo(uno));
```

Es una de las 21 pruebas del proyecto de pruebas del dominio que la salida de EJ-N1.12 da en verde (paso 2). Son dos objetos distintos, y son iguales porque guardan el mismo `Valor`.

La entidad, con el constructor privado (extracto de `Tramo.cs`):

```csharp
public class Tramo
{
    public Guid Id { get; private set; }
    // … las demás propiedades, todas con private set

    // Constructor privado: la única forma de crear un tramo es Crear, que hace cumplir las reglas.
    private Tramo() { }

    public static Tramo Crear(
        CodigoDeTramo? codigo,
        Superficie superficie,
        decimal progresivaOrigenKm,
        decimal progresivaDestinoKm)
    {
        // … las reglas; si se rompe una, lanza DomainException
        return new Tramo { Id = Guid.NewGuid(), Codigo = codigo, /* … */ };
    }
}
```

`Tramo` es una clase, no un `record`: lo identifica su `Id`. Su salida registra lo que pasa si otro proyecto intenta `new Tramo()`: `error CS1729: 'Tramo' does not contain a constructor that takes 0 arguments` (EJ-N1.12, paso 4). El mensaje no dice «privado»: desde otro ensamblado, el compilador informa que no hay un constructor sin argumentos que pueda usar.

**EJ-N1.13 (cadena, ver [U-N1.5](#u-n1-5)).** El caso de uso del alta, que se construye y se explica en U-N1.5, usa la interfaz con `await`. Esta sección sólo lee su método (extracto de `AltaDeTramoHandler.cs`, líneas 22 a 41, sin los comentarios):

```csharp
public async Task<Guid> Handle(AltaDeTramoCommand command, CancellationToken ct = default)
{
    var codigo = CodigoDeTramo.Crear(command.Codigo);

    if (!await _rutas.ExisteAsync(codigo.Ruta, ct))
        throw new DomainException($"La ruta {codigo.Ruta} no existe.");

    // … la otra regla del alta, también con await

    var tramo = Tramo.Crear(codigo, command.Superficie, command.ProgresivaOrigenKm, command.ProgresivaDestinoKm);
    await _repository.AddAsync(tramo, ct);

    await _unidadDeTrabajo.ConfirmarAsync(ct);
    return tramo.Id;
}
```

`async` en la firma es lo que permite escribir `await` adentro. En la línea 28, `await` espera la respuesta de `ExisteAsync`, que llega como `Task<bool>`, y el `if` usa el `bool` que trae la tarea. La firma promete `Task<Guid>`, y el `return` entrega `tramo.Id`, un `Guid`: quien llama a `Handle` recibe la tarea y obtiene el `Guid` con su propio `await`. Que este método compila lo registra la salida de EJ-N1.13 (paso 1, `dotnet build`, 0 errores).

Dónde: `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/` en el repositorio de guías, `src/EJ-N1.12.Tramos.Domain/ITramoRepository.cs`, `CodigoDeTramo.cs` y `Tramo.cs`, y `tests/EJ-N1.12.Tramos.Domain.Tests/CodigoDeTramoTests.cs` (revisión `aa7a889`); salida, `SALIDA.md` de esa carpeta, pasos 2 y 4 (2026-12-09). `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs`, líneas 22 a 40, y su `SALIDA.md`, paso 1 (revisión `aa7a889`).

#### 5. Preguntas guía

- En un archivo nuevo del dominio ves `public interface IBacheoRepository` con tres métodos sin cuerpo: ¿dónde buscás el código que de verdad guarda un bacheo?
  - *Pista:* el comentario de `ITramoRepository` en [T-N1.1.3, parte 4](#t-n1-1-3) y la interfaz de la parte 2.
- Dos objetos con el mismo `Valor` dan `true` al compararlos con `==`: ¿qué te dice eso de cómo está declarado su tipo?
  - *Pista:* el segundo bloque de [T-N1.1.3, parte 2](#t-n1-1-3) y la prueba de `CodigoDeTramo` en la parte 4.
- Te piden revisar un cambio que agrega `public Tramo() { }`: ¿qué camino abre, y qué regla deja de estar garantizada?
  - *Pista:* el tercer bloque de [T-N1.1.3, parte 2](#t-n1-1-3); las reglas de `Crear`, en [U-N1.4](#u-n1-4).
- ¿Cuándo no aplica? Cuando no hay nada que proteger ni nada que comparar por valor: una clase que sólo lleva datos de un lado a otro dentro de un mismo método no necesita constructor privado ni interfaz; se escribe como clase o `record` simple (criterio de esta guía).
  - *Pista:* las preguntas de la plantilla de [T-N1.1.3, parte 7](#t-n1-1-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `public record Tramo(...)` para la entidad | `public class Tramo` con `Id`; `record` sólo para valores como `CodigoDeTramo` |
| `public Tramo(...)` que cualquiera llama con `new` sin pasar por las reglas | `private Tramo()` y `public static Tramo Crear(...)` |
| Una interfaz con métodos que nombran la base (`SaveToPostgres`) | Una interfaz que dice qué se necesita (`AddAsync`), sin decir con qué |
| «CS1729: falta un constructor, agrego uno público» | «CS1729 desde otro proyecto: el constructor es privado a propósito; se usa `Crear`» |

**Antipatrones.** Usar `record` para todo «porque es más corto»; abrir el constructor para que compile una prueba; leer una interfaz y buscar en ella el código que ejecuta.

**Puntos clave.**
- Una interfaz dice qué; la clase que la implementa dice cómo.
- Un `record` es igual a otro si guarda los mismos datos; una entidad, no.
- Un constructor privado obliga a crear el objeto por su método `Crear`.
- `Task<…>` en una firma significa que la respuesta llega más tarde y se espera con `await`, que no bloquea el hilo; `await` sólo se escribe dentro de un método `async`.

#### 7. Anexo

Plantilla comentada de las tres construcciones, para reconocerlas en el código de la guía:

```csharp
// ¿Qué necesita esta capa, dicho sin nombrar quién lo hace? Una interfaz, sin cuerpo.
public interface I<Necesidad>
{
    Task<Resultado> <Verbo>Async(<Dato> dato, CancellationToken ct = default);
}

// ¿Dos objetos con los mismos datos son el mismo valor? Entonces, record.
public sealed record <Valor>
{
    // ¿Puede existir un valor que no cumpla su formato? Si no puede, constructor privado y Crear.
    private <Valor>(string valor) => Valor = valor;
    public static <Valor> Crear(string? valor) { /* comprueba y devuelve */ }
    public string Valor { get; }
}

// ¿Tiene identidad propia aunque cambien sus datos? Entonces, class con Id.
public class <Entidad>
{
    public Guid Id { get; private set; }
    private <Entidad>() { }
    public static <Entidad> Crear(/* … */) { /* reglas */ }
}
```

| Lugar | Pregunta que lo completa |
| --- | --- |
| `interface` | ¿Qué necesita esta parte del código, y quién se lo va a dar? |
| `record` o `class` | ¿Lo identifican sus datos o un `Id`? |
| Constructor `private` y `Crear` | ¿Hay alguna combinación de datos que no debería existir? |
| `Task<…>` | ¿La respuesta depende de algo que tarda, como la base? |

**Lista de verificación.**
- [ ] Cada interfaz del dominio declara métodos sin cuerpo y no nombra la base.
- [ ] Las entidades son clases con `Id`; los valores comparables por sus datos son `record`.
- [ ] Toda clase con reglas de creación tiene constructor privado y un `Crear`.
- [ ] Un `new` desde otro proyecto sobre una clase con constructor privado no compila.

**Fuentes.** [Microsoft Learn, *interface keyword*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/interface) (2026-12-09); [Microsoft Learn, *Records*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/record) (2026-12-09); [Microsoft Learn, *Private Constructors*](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/private-constructors) (2026-12-09); [Microsoft Learn, *Asynchronous programming*](https://learn.microsoft.com/en-us/dotnet/csharp/asynchronous-programming/) (2026-12-09); `ARQ` §3.1 y Anexo D ([hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`); `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/` y `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`, con sus `SALIDA.md`, del repositorio de guías (revisión `aa7a889`).

<a id="u-n1-10"></a>
## U-N1.10 El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (ejercita el punto 4 de la definición de terminado del Plan de Trabajo de la PPS, Anexo B: «el sistema completo levanta con contenedores desde cero») · opcional (servicios con clave, en T-N1.10.3 [en la guía completa])

**Qué es.** En [U-N1.1](#u-n1-1) quedó una solución que compila. Pero una aplicación web no es sólo código que compila: alguien tiene que leer la configuración, crear los objetos que el alta del tramo necesita, abrir un puerto y quedarse esperando pedidos. Esta unidad responde quién hace ese trabajo antes del primer pedido, qué hace cada mitad de `Program.cs` y cómo le pide una clase a .NET un objeto que nadie construyó a mano. Se lee en dos bloques: el núcleo, acá, después de U-N1.1; el cierre, que registra por capa y detecta un ciclo de vida equivocado, después de [U-N1.3](#u-n1-3). El porqué de todo esto (la inversión de dependencias y el *composition root*) es de [U-N1.3](#u-n1-3); acá queda el cómo de .NET.

**Para quién.** El practicante (perfiles A, B y C) que arma el alta del tramo (E1) y tiene que demostrar que el sistema levanta en otra computadora (E4). Sirve igual con el método tradicional o con SDD (C1). Vale para la API y para el panel (C2): cada aplicación que arranca tiene su propio `Program.cs`. En el compromiso (C3), el arranque es el mismo desde el esqueleto de I1 hasta el final. E1 a E7 son los escenarios del caso; C1 a C5, sus contextos; I1, un incremento, y N2, el segundo núcleo de esta guía: los define el marco de referencia (contextos, núcleos, incrementos); en C1, el método es el tradicional o SDD (líneas [en el marco de referencia]).

**Qué deja.** Núcleo: en el `Program.cs` de EJ-N1.3, decir en qué mitad va cada línea y si su orden importa, y provocar y leer un error de registro. Cierre: registrar lo de cada capa en su proyecto y detectar un ciclo de vida equivocado antes de producción. Se comprueba con el punto 4 de la definición de terminado del Plan de Trabajo de la PPS (Anexo B): la historia «Fue revisada por un compañero —por los dos, cuando corresponde (Anexo D.3)— e integrada a la rama principal, y el sistema completo levanta con contenedores desde cero». Y con la pregunta de identificación de la unidad que fija el temario: dada una línea de `Program.cs`, decir en qué mitad va y qué pasa si se mueve. El `Program.cs` del alta completa, comentado línea por línea, se escribe en T-N3.1.2 (en la guía completa), parte 4, con EJ-N1.20.

**Qué hay que saber antes.**
- Núcleo: [U-N1.1](#u-n1-1) (guía 1, «Solución, proyecto, referencia y paquete»): qué es un proyecto y cómo se compila con `dotnet build`.
- Núcleo: del C# de [U-N1.0](#u-n1-0), la clase con su constructor, el `record`, el tipo genérico (`List<Tramo>`) y la expresión lambda (`t => t.Codigo == codigo`), que enseña T-N1.0.2 (en la guía completa).
- Cierre: [U-N1.3](#u-n1-3) (guía 1, «Inversión e inyección»): la interfaz en el centro, el *composition root* y los tres ciclos de vida.
- Cierre: el método de extensión (un método `static` con `this` antes del primer parámetro), de T-N1.0.2 (en la guía completa).
- Qué es HTTP, un pedido `GET` o `POST` y un código de respuesta (200, 201, 401, 422, 500) se da por sabido: lo usa todo el capítulo y ninguna unidad anterior lo enseña. El 201 y el 422 del alta se tratan en [U-N3.1](#u-n3-1).
- Las rutas, los tramos y el alta del tramo se dan hechos en la historia HC-2 de [`Caso-De-Estudio.md`](Caso-De-Estudio.md). Las reglas del alta se aprenden en [U-N1.4](#u-n1-4) y [U-N1.5](#u-n1-5); acá se usan sólo por lo que piden para trabajar.

**Ejemplo base.** Las ocho secciones usan el mismo ejemplo, EJ-N1.21. El núcleo mira sus versiones 1 y 2; el cierre, la 3. El cierre suma EJ-N1.22, que es la versión 2 con tres errores provocados.

**EJ-N1.21 (AC, con `SALIDA.md`).**
- **Qué demuestra.** La misma aplicación, el alta y la consulta de tramos en memoria, arrancada de tres maneras y con la misma salida. En la versión 1, `Program.cs` crea cada objeto con `new` y no hay contenedor de servicios. En la 2, `Program.cs` registra cada clase y el contenedor crea los objetos. En la 3, cada proyecto registra lo suyo y `Program.cs` sólo junta las capas. Entre la 1 y la 2 cambia sólo `Program.cs`: `Tramos.cs` es el mismo archivo.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; `curl`; red para el primer restore. No pide base: los tramos viven en una lista mientras la aplicación está levantada.
- **Resultado esperado.** El de la corrida del 2026-12-09: el build da 0 avisos y 0 errores (6 proyectos), y las tres versiones responden lo mismo a los seis pedidos de `pedidos.sh`: 200 con la lista vacía, 201 para `RN99990040`, tres 422 (código repetido, ruta `RN1234` inexistente, progresivas) y 200 con un tramo. `diff` entre las tres salidas: sin diferencias.
- **Dónde.** `Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones/` del repositorio de guías, con `README.md`, `pedidos.sh` y `SALIDA.md`. Revisión `aa7a889`. Corrida con `mcr.microsoft.com/dotnet/sdk:10.0.403` (runtime de ASP.NET Core 10.0.14).
- **Datos.** Los de la historia HC-2 del caso: las rutas `RN9999`, `RN9998` y `RH0001`; el tramo `RN99990040`, pavimentado, del km 20 al 31,5. Son ILUSTRATIVOS. Las reglas del alta son una versión reducida de las de la cadena (EJ-N1.13): acá importa el arranque, no el dominio. Por eso el ejemplo no valida la superficie, como sí lo hace el alta completa de [U-N1.5](#u-n1-5); sus pedidos usan sólo los dos valores del catálogo v1 del caso, `Pavimentada` y `NoPavimentada`.

Para correrlo sin instalar el SDK, desde la raíz del repositorio de guías (las opciones de `docker run` se explican en U-N6.2 [en el complemento de Entorno], la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.21-Arranque-Tres-Versiones \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Adentro del contenedor de Docker, o en la carpeta del ejemplo si se tiene el SDK:

```bash
dotnet build EJ-N1.21-Arranque-Tres-Versiones.slnx
cd src/EJ-N1.21.V1.AMano && dotnet run --no-build --urls http://localhost:5000
# en otra terminal, desde la carpeta del ejemplo:
./pedidos.sh
```

Se baja con Ctrl+C y se repite con `src/EJ-N1.21.V2.RegistrosSueltos` y con `src/EJ-N1.21.V3.Tramos.WebAPI`. Los seis pedidos, en `pedidos.sh`:

```bash
#!/bin/bash
# Los mismos seis pedidos contra cualquiera de las tres versiones. Uso: ./pedidos.sh [url base]
# Cada línea: el método y la ruta, la respuesta y, entre corchetes, el código HTTP.
B=${1:-http://localhost:5000}
p(){ printf '%s %s %s -> ' "$1" "$2" "${3:-}"; curl -s -X "$1" "$B$2" -H 'Content-Type: application/json' ${3:+-d "$3"} -w ' [%{http_code}]\n'; }
p GET /tramos
p POST /tramos '{"codigo":"RN99990040","superficie":"Pavimentada","desde":20,"hasta":31.5}'
p POST /tramos '{"codigo":"RN99990040","superficie":"Pavimentada","desde":20,"hasta":31.5}'
p POST /tramos '{"codigo":"RN12340010","superficie":"NoPavimentada","desde":0,"hasta":5}'
p POST /tramos '{"codigo":"rn99990050","superficie":"NoPavimentada","desde":31.5,"hasta":31.5}'
p GET /tramos
```

**Una palabra con dos sentidos.** En este capítulo aparecen dos «contenedores» que no tienen nada que ver. El **contenedor de Docker** es un proceso aislado que corre una imagen; acá sirve para no instalar el SDK. El **contenedor de servicios** es un objeto de .NET, dentro de la aplicación, que crea los objetos que las clases piden (T-N1.10.3, en la guía completa). Cuando el texto dice «contenedor» a secas, es el de servicios.

**Temas.** Núcleo: T-N1.10.1 El host y `WebApplication.CreateBuilder` (en la guía completa) · T-N1.10.2 Las dos mitades de `Program.cs` (en la guía completa) · T-N1.10.3 Registrar (en la guía completa) · T-N1.10.5 Resolver (en la guía completa) · T-N1.10.6 Configuración y opciones (en la guía completa) · T-N1.10.8 Si ya viste la inyección en Spring (en la guía completa). Cierre: T-N1.10.4 Registrar por interfaz y organizar por capa (en la guía completa) · T-N1.10.7 Diagnóstico (en la guía completa)

<a id="u-n1-2"></a>
## U-N1.2 Regla de dependencia y Clean

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial; T-N1.2.3 (en la guía completa), opcional

**Qué es.** En [U-N1.1](#u-n1-1) la referencia entre dos proyectos resultó ser una flecha con dirección. El caso de estudio reparte el alta de un tramo en varios proyectos: uno con lo que es verdad del tramo, otro con lo que quiere hacer el usuario de carga, otro que lo guarda en la base y otros que lo publican y lo muestran. Esta unidad responde hacia dónde puede apuntar cada flecha para que la regla del tramo no dependa de la base, y le pone nombre a esa respuesta: la regla de dependencia de la arquitectura Clean. Cómo guarda el dominio un tramo sin nombrar la base es la unidad siguiente, [U-N1.3](#u-n1-3); la prueba que vigila las flechas en cada compilación es de [U-N1.6](#u-n1-6).

**Para quién.** El practicante (perfiles A, B y C) que va a armar el esqueleto del alta del tramo (E1) y del bacheo (E2). Sirve igual con el método tradicional o con SDD (C1), y con el panel o con otro cliente (C2). E1 a E7 son los escenarios del caso; C1 a C5, sus contextos, y N1 a N4, los núcleos de esta guía: los define el marco de referencia (contextos, núcleos); en C1, el método es el tradicional o SDD (líneas [en el marco de referencia]).

**Qué deja.** Dibujar las referencias de la solución del tramo, señalar la que viola la regla y decir de qué fuente sale la regla. Se comprueba con la evaluación de la unidad: dado un diagrama con una flecha hacia afuera, el lector la encuentra y explica qué se pierde. Es la condición del punto 2 de la definición de terminado del Plan de Trabajo, «regla en la capa de aplicación con pruebas unitarias»: sin la regla de dependencia, esa prueba necesita la base.

**Qué hay que saber antes.** [U-N1.1](#u-n1-1) (guía 1, «Solución, proyecto, referencia y paquete»): qué es una referencia de proyecto y qué pasa cuando dos proyectos se referencian entre sí ([T-N1.1.2](#t-n1-1-2)). Ayuda, sin ser condición, haber leído la apertura de [U-N1.9](#u-n1-9), que muestra qué duele cuando la lógica depende de la base.

**Temas.** T-N1.2.1 Regla de dependencia (en la guía completa) · T-N1.2.2 El «estándar de Microsoft» (en la guía completa) · T-N1.2.3 Clean, Hexagonal, Onion (en la guía completa) · T-N1.2.4 Qué se gana y qué se paga (en la guía completa)

<a id="u-n1-3"></a>
## U-N1.3 Inversión e inyección

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial

**Qué es.** En [U-N1.2](#u-n1-2) quedó una regla: ninguna flecha sale del centro. Pero el alta de un tramo tiene que terminar guardada, y guardar es cosa de afuera. Esta unidad responde cómo guarda el dominio un tramo sin nombrar la base, quién decide qué objeto concreto hace ese trabajo y cuánto vive cada objeto que entrega el contenedor. Termina en el error más común del registro: un objeto que vive toda la aplicación y se queda con otro que tendría que vivir un solo pedido. El cómo de .NET (registrar, resolver, las dos mitades de `Program.cs`) ya lo dio [U-N1.10](#u-n1-10). Acá queda el porqué. El diagnóstico al arrancar es de T-N1.10.7 (en la guía completa), en el cierre de U-N1.10.

**Para quién.** El practicante (perfiles A, B y C) que arma el alta del tramo (E1) sobre el esqueleto del caso. Sirve igual con el método tradicional o con SDD (C1). Con el panel, que pasa por la API (C2), hay un solo lugar donde se juntan las capas, y esta unidad dice cuál. E1 a E7 son los escenarios del caso; C1 a C5, sus contextos; N1, el primer núcleo de esta guía, e I1, un incremento: los define el marco de referencia (contextos, núcleos, incrementos); en C1, el método es el tradicional o SDD (líneas [en el marco de referencia]).

**Qué deja.** Tres cosas. Declarar una interfaz en el centro y su implementación afuera. Señalar en `Program.cs` el único lugar que las une. Elegir el ciclo de vida de cada registro y justificarlo. Se comprueba con la evaluación de la unidad: dado un registro con el ciclo de vida equivocado, el lector lo corrige y explica el síntoma. Es lo que pide el Plan de Trabajo para la estructura: «reglas de negocio escritas una vez en el centro, probadas sin base ni pantalla, compartidas por panel y API».

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2) (guía 1, «Regla de dependencia y Clean»): las referencias apuntan hacia adentro.
- T-N1.10.3 (en la guía completa) y T-N1.10.5 (en la guía completa) (guía 1, capítulo 4): registrar y resolver un servicio en el contenedor.
- El tramo (`Tramo`, `CodigoDeTramo`) y el caso de uso del alta (`AltaDeTramoHandler`) se dan hechos en el ejemplo base. Se aprenden después, en [U-N1.4](#u-n1-4) y [U-N1.5](#u-n1-5). Este capítulo los lee sólo por lo que piden en su constructor.
- La interfaz de C# (un tipo que declara métodos sin implementarlos) es de [U-N1.0](#u-n1-0) y [T-N1.1.3](#t-n1-1-3).

**Ejemplo base.** Los tres temas usan el mismo ejemplo, EJ-N1.14, y cada uno mira una parte distinta.

**EJ-N1.14 (AC, con `SALIDA.md`).**
- **Qué demuestra.** Los tres ciclos de vida del contenedor de .NET, elegidos y justificados en el registro de cada capa, y la dependencia cautiva. Un caso de uso registrado como Singleton se queda con la unidad de trabajo que recibió la primera vez y la usa en todos los pedidos. Las pruebas miran el registro real de `Program.cs`, y cada ámbito (`CreateScope`) hace de un pedido. No es un paso de la cadena de código de la guía: es una copia de EJ-N1.13 (la solución completa del alta del tramo, [U-N1.5](#u-n1-5)) a la que se suman `AddApplication`, `AddInfrastructure` con adaptadores en memoria, las dos llamadas en `Program.cs` y cuatro pruebas de los ciclos de vida.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`. Hace falta red para el primer restore. No pide base: la «base» es un objeto en memoria, `AlmacenDeTramos`. La base de verdad llega con EF Core, en la parte 2 de la guía.
- **Resultado esperado.** El de la corrida del 2026-12-09: el build da 0 avisos y 0 errores, y pasan las 36 pruebas (8 de Application, 21 de Domain, 1 de Infrastructure y 6 de WebAPI, de las que 4 son de los ciclos de vida).
- **Dónde.** `Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida/` del repositorio de guías, con `README.md` y `SALIDA.md`. Revisión `264647b`. Corrida del 2026-12-09 con `mcr.microsoft.com/dotnet/sdk:10.0.403`.
- **Datos.** Los de la historia HC-2 de [`Caso-De-Estudio.md`](Caso-De-Estudio.md) (ruta `RN9999`; tramo `RN99990040`, pavimentado, de 20 a 31,5 km). El segundo tramo, `RN99990050`, no pavimentado, de 31,5 a 40 km, lo suma el ejemplo. Son ILUSTRATIVOS.

Para correrlo sin instalar el SDK, desde la raíz del repositorio de guías (las opciones de `docker run` se explican en U-N6.2 [en el complemento de Entorno], la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.14-Ciclos-De-Vida \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Adentro del contenedor, o en la carpeta del ejemplo si se tiene el SDK:

```bash
dotnet build EJ-N1.14-Ciclos-De-Vida.slnx
dotnet test EJ-N1.14-Ciclos-De-Vida.slnx --no-build
dotnet test tests/EJ-N1.14.Tramos.WebAPI.Tests --no-build --filter FullyQualifiedName~CiclosDeVida --logger 'console;verbosity=detailed'
```

La tercera orden corre sólo las cuatro pruebas de los ciclos de vida y muestra lo que imprime cada una. Las líneas `Now listening on: http://*:8080` y `Hosting environment` que aparecen en la salida las escribe la API que cada prueba levanta dentro de su propio proceso: no se abre ningún puerto.

**Temas.** T-N1.3.1 Inversión frente a inyección (en la guía completa) · T-N1.3.2 Composition root (en la guía completa) · T-N1.3.3 Ciclos de vida (en la guía completa)

<a id="u-n1-10-cierre"></a>
## U-N1.10 (cierre) El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Viene de [U-N1.10](#u-n1-10); se lee después de [U-N1.3](#u-n1-3).

<a id="u-n1-4"></a>
## U-N1.4 Domain: lo que es verdad del tramo

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (Plan de Trabajo de la PPS, cuerpo: el compromiso incluye el «tramo con superficie»); la variante que rechaza devolviendo un resultado, opcional

**Qué es.** Un tramo del caso de estudio puede llegar por el panel, por la API o, en los Bloques 1 y 2, escrito directo en la base desde QGIS. Esta unidad decide qué tiene que ser cierto de un tramo llegue por donde llegue, lo escribe una sola vez en el proyecto `Domain`, la clase `Tramo`, con las reglas del diccionario de datos v1, y separa lo que esa clase puede garantizar de lo que sólo puede garantizar la base.

**Para quién.** El practicante que escribe el centro del alta del tramo (E1) y deja la fila que usa el alta del bacheo (E2). Los contextos que cambian algo aquí son dos: C4, la superficie, porque el tramo no existe sin ella, y C5, el estado de carga del dato (por ejemplo, el tramo incompleto, que existe sin código) (T-N1.4.3, en la guía completa).

**Qué deja.** Escribir la entidad `Tramo` y el código de tramo con las reglas del diccionario v1, ver en verde sus pruebas sin base y ver fallar al compilar el atajo que las saltearía; y decir, para cada regla del tramo, si es invariante, si es del caso de uso o si la sostiene la base. Se comprueba con el punto 2 de la definición de terminado del Plan de Trabajo de la PPS, «regla en la capa de aplicación con pruebas unitarias» (anexos): aquí se cumple para las reglas del dominio, porque `Domain` es la parte de esa capa que no depende de nada, y [U-N1.5](#u-n1-5) lo completa con la del caso de uso. Y con la pregunta de identificación: dada una regla del diccionario, decir dónde vive y por qué.

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2) (guía 1, «Regla de dependencia y Clean»): `Domain` está en el centro y no referencia a nadie.
- [T-N1.1.3](#t-n1-1-3) (guía 1, «El C# de la arquitectura»): `record`, constructor privado, propiedades con `private set`.
- El diccionario de datos v1 y las historias del caso: se dan hechos en `Caso-De-Estudio.md` (§3 y §4); a traducir el diccionario a tablas se aprende en T-N2.1.4 (en la guía completa), y a escribir historias, en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).
- Qué es una excepción de C# y un bloque `try`/`catch`: lo enseña T-N1.0.2 (en la guía completa) (guía 1, «El C# que el proyecto exige»); lo usa T-N1.4.4 (en la guía completa).
- Correr `dotnet test` y leer su resumen: se da por sabido. Escribir una prueba unitaria no se pide aquí: las pruebas vienen en la carpeta del ejemplo, y se enseñan en T-N1.5.3 (en la guía completa) y en la guía 2, [U-N5.2](Guia-2-Preliminar.md#u-n5-2).

**Ejemplo base.** **EJ-N1.12 (AC, con `SALIDA.md`).** Demuestra una entidad con sus reglas adentro: `Tramo` sólo se crea con `Tramo.Crear`, que rechaza lo que no puede existir, nadie de afuera puede cambiar sus datos, y el código de tramo es un objeto de valor que valida su formato. Precondiciones: la carpeta de EJ-N1.11, el esqueleto de [U-N1.2](#u-n1-2), y el SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`. Resultado esperado: 25 pruebas en verde (21 de `Domain`) y la falla provocada que no compila, con `CS0200` y `CS1729`. Dónde: `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/` del repositorio de guías, con `README.md` y `SALIDA.md` (corrido el 2026-12-09 con el SDK 10.0.403; revisión `aa7a889`). Las cuatro secciones lo usan: el código completo está en la parte 4 de T-N1.4.1 (en la guía completa).

**Temas.** T-N1.4.1 Entity, Value Object, regla, invariante (en la guía completa) · T-N1.4.2 Una regla del dominio vial (en la guía completa) · T-N1.4.3 Qué regla vive en la base (en la guía completa) · T-N1.4.4 Excepción o resultado (en la guía completa)

<a id="u-n1-5"></a>
## U-N1.5 Application: caso de uso y prueba

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (la salvedad de Martin 2017, en T-N1.5.2, opcional)

**Qué es.** La persona de carga quiere dar de alta un tramo (historia HC-2 del caso de estudio). [U-N1.4](#u-n1-4) dejó el `Tramo` con las reglas que valen siempre. Falta el lugar donde vive la intención, «dar de alta», con las reglas que necesitan preguntar afuera del tramo: si la ruta existe y si el código está libre. Falta también una manera de comprobar esas reglas sin levantar la base ni la pantalla. Esta unidad enseña las dos cosas, y después repite la intención con dos entidades, el bacheo sobre un tramo (HC-5). La prueba aparece aquí sólo para mostrar **que** la regla se prueba sin base. **Cómo** se escribe una prueba unitaria y cómo se elige un doble, lo enseña la guía 2, en [U-N5.2](Guia-2-Preliminar.md#u-n5-2).

**Para quién.** El practicante que construye la porción A del compromiso, el tramo con superficie (escenario E1, etapa I2), y después la porción del bacheo con catálogo (E2, etapa I3). Lo hace como persona de carga, con el método tradicional (B) o con SDD (C): el resultado es el mismo (contexto C1). También quien llega con la pregunta «¿Cómo diseño la capa de aplicación?» (CON-1), que entra por aquí.

**Qué deja.** Escribir el caso de uso `AltaDeTramo`, con su command, su handler y sus puertos, y siete pruebas que lo ejercitan sin base; ver una de ellas en rojo al quitar una regla y en verde al reponerla. Se comprueba de dos maneras. Una es reproducir los pasos 2 a 4 de la salida de EJ-N1.13. La otra es el punto 2 de la definición de terminado del Plan de Trabajo de la PPS: «regla en la capa de aplicación con pruebas unitarias». Ver la prueba en rojo antes que en verde no lo pide esa definición: es criterio de esta guía.

**Qué hay que saber antes.**
- [U-N1.3](#u-n1-3) (esta guía, «Inversión e inyección de dependencias»): la interfaz se declara adentro, la implementación vive afuera y la clase recibe lo que necesita por su constructor.
- [U-N1.4](#u-n1-4) (esta guía, «Domain»): `Tramo`, `CodigoDeTramo`, `Superficie` y `DomainException`, de EJ-N1.12.
- [U-N1.0](#u-n1-0) (esta guía): `record`, `async`/`await` y `Task`.
- Las historias HC-2 y HC-5, con sus criterios: se dan hechas en `Caso-De-Estudio.md` §3.2. Cómo se escriben se aprende en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).
- Correr una orden en una terminal y abrir un contenedor con el SDK: [T-N1.1.2](#t-n1-1-2) y el complemento de Entorno, U-N6.2 (en el complemento de Entorno).

**Temas.** T-N1.5.1 Caso de uso, command, query, handler (en la guía completa) · T-N1.5.2 Repositorio como puerto (en la guía completa) · T-N1.5.3 Probar la regla sin base (en la guía completa) · T-N1.5.4 Caso de uso con dos entidades (en la guía completa)

<a id="u-n1-9-cierre"></a>
## U-N1.9 (cierre) Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Viene de [U-N1.9](#u-n1-9); se lee después de [U-N1.5](#u-n1-5). Los escenarios E1 a E7 y los contextos C1 a C5 están en el marco de referencia.

<a id="u-n1-6"></a>
## U-N1.6 Estructura física

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial; la prueba de arquitectura, esencial (decisión del temario de las guías); T-N1.6.3 (en la guía completa), esencial en la variante de los ejemplos (el panel consume la API)

**Qué es.** El caso de estudio ya tiene sus capas en el papel ([U-N1.2](#u-n1-2)) y sus primeras clases ([U-N1.4](#u-n1-4), [U-N1.5](#u-n1-5)). Esta unidad las lleva al disco: un proyecto por capa, las referencias que cada uno puede tener y lo que pasa cuando alguien agrega una que no debe. El ejemplo vivo es el esqueleto de la guía, EJ-N1.11, el primer paso de la cadena de código que crece de capítulo en capítulo. Que el esqueleto «levanta desde cero» en otra computadora (punto 4 de la definición de terminado) no se evalúa aquí: llega con U-N6.5 (en el complemento de Entorno), en el complemento de Entorno, después de esta guía.

**Para quién.** El practicante que arma el esqueleto del caso en el incremento I1 (E1, el alta del tramo; C2, el cliente web), y quien revisa un cambio ajeno y tiene que decidir si una referencia nueva se acepta.

**Qué deja.** Leer el árbol de una solución y su tabla de referencias permitidas, decir qué proyecto alcanza a cuál (también por transitividad) y provocar y reconocer una referencia prohibida: la que el compilador frena y la que sólo frena una prueba. Se comprueba reproduciendo los pasos 2, 5, 6 y 7 de la salida de EJ-N1.11 y explicando cada código de salida; es la parte de la arquitectura del punto 4 de la definición de terminado: «revisada (…), integrada, y el sistema levanta desde cero» (Plan de Trabajo de la PPS).

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2) (guía 1, «Regla de dependencia y Clean»): hacia dónde apuntan las referencias.
- [U-N1.3](#u-n1-3) (guía 1, «Inversión e inyección»): por qué la WebAPI referencia a Infrastructure sólo para registrar servicios.
- [U-N1.4](#u-n1-4) y [U-N1.5](#u-n1-5) (guía 1): qué clases van en `Domain` y en `Application`.
- [T-N1.1.2](#t-n1-1-2) (guía 1): proyecto, solución y referencia de proyecto.

**Temas.** T-N1.6.1 Árbol y referencias permitidas (en la guía completa) · T-N1.6.2 Carpetas frente a proyectos (en la guía completa) · T-N1.6.3 `Contracts` y cliente remoto (en la guía completa)

<a id="u-n1-7"></a>
## U-N1.7 Escalera, ADR y dependencias

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (el ADR, en la tarea 3 del Plan de Trabajo de la PPS; las versiones fijadas, en la tarea 5); Central Package Management, opcional

**Qué es.** El esqueleto del caso de estudio ya tiene cinco proyectos y un panel aparte ([U-N1.6](#u-n1-6)). Alguien va a preguntar por qué tantos, y el Plan de Trabajo de la PPS pide la respuesta por escrito: en la tarea 3, «justificar la plataforma con fuentes oficiales y ADR». Esta unidad enseña a decidir cuánta estructura necesita el problema, a dejar esa decisión en un documento que otro pueda revisar, y a decidir si un paquete de terceros puede entrar al proyecto.

**Para quién.** El practicante de cualquier perfil, en dos momentos. En E7 (del problema a las tareas, antes de escribir código), cuando el equipo escribe el ADR de la tarea 3; en E1, cuando el esqueleto del alta del tramo necesita un paquete. En la ruta de la PPS, T-N1.7.1 (en la guía completa) y T-N1.7.2 (en la guía completa) se leen en I0, después de [U-N1.2](#u-n1-2), y T-N1.7.3 (en la guía completa) en I1, después de [U-N1.6](#u-n1-6) (el temario de las guías).

**Qué deja.** Un ADR de la estructura del caso, con su decisión, su contexto, sus alternativas y sus consecuencias, revisado por un compañero; y la ficha de un paquete con su versión, su licencia y sus vulnerabilidades conocidas. Se comprueba con el punto 4 de la definición de terminado, «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero» (Plan de Trabajo de la PPS), en su parte de revisión: un compañero lee el ADR y lo acepta o lo devuelve. Para practicar antes, se reproducen los pasos 3 a 5 de la salida de EJ-N1.15, con los tres archivos que transcribe T-N1.7.2 (en la guía completa), y se explica qué demuestra cada uno.

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2) (guía 1, «Regla de dependencia y Clean»): hacia dónde apuntan las referencias. Alcanza para el ADR.
- [U-N1.6](#u-n1-6) (guía 1, «Estructura física»), sobre todo T-N1.6.2 (en la guía completa): carpetas frente a proyectos. Lo usan EJ-N1.15 y la ficha de paquete.
- [T-N1.1.2](#t-n1-1-2) (guía 1): la diferencia entre una referencia de proyecto y un paquete NuGet.

**Temas.** T-N1.7.1 Escalera de opciones (en la guía completa) · T-N1.7.2 ADR (en la guía completa) · T-N1.7.3 Evaluar un paquete NuGet (en la guía completa)

<a id="u-n1-8"></a>
## U-N1.8 Estilos que no hacen falta todavía

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: opcional · Escenarios: sin escenario propio · Ejemplos: ninguno

**Qué es.** Mientras se construyen el alta del tramo (E1) y la del bacheo (E2), van a aparecer nombres de otros estilos de arquitectura: Vertical Slice, monolito modular, CQRS, microservicios, arquitectura dirigida por eventos y DDD estratégico. Esta unidad no enseña a construir ninguno. Es una tabla para reconocerlos: qué problema resuelve cada uno, con qué concepto de esta guía se confunde y qué señal tendría que aparecer en el caso de estudio para que hiciera falta.

**Para quién.** El practicante de cualquier perfil que ya leyó [U-N1.7](#u-n1-7) y quiere ubicar esos nombres cuando los oye en una charla, en una oferta de trabajo o en otro proyecto. Es de lectura opcional: el Plan de Trabajo de la PPS no la pide (el temario de las guías) y ninguna unidad de la guía la tiene como prerrequisito.

**Qué deja.** Reconocer los seis estilos de la tabla y, para cada uno, decir qué señal del caso lo justificaría y qué parte de la solución actual sólo reenviaría si se adoptara hoy. No tiene evaluación en el compromiso de la PPS (el temario de las guías): el lector se comprueba solo con las dos primeras preguntas guía del final.

**Qué hay que saber antes.**
- [U-N1.7](#u-n1-7) (guía 1, «Escalera, ADR y dependencias»), sobre todo T-N1.7.1 (en la guía completa): la escalera de opciones.
- [U-N1.2](#u-n1-2): la regla de dependencia.
- T-N1.4.1 (en la guía completa): Entity y Value Object.
- T-N1.5.1 (en la guía completa): los mensajes command y query.
- T-N1.6.3 (en la guía completa): el panel como cliente de la API.

**Temas.** Ninguno: la unidad es una sola tabla de reconocimiento, sin secciones (el temario no le asigna temas).

**El criterio que ordena la tabla**

La escalera de T-N1.7.1 (en la guía completa) dice cuándo agregar una pieza: «se sube cuando el escalón actual obliga a repetir una regla o a romper un contrato; es sobreingeniería cuando una capa solo reenvía» (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`, §9.3), y «se sube un escalón cuando aparece la señal, y no antes» (`ARQ` §9.2). Criterio de esta guía: la misma regla vale para un estilo entero. Cada estilo de la tabla resuelve un problema real y tiene un costo; si el problema no está en el caso, sólo queda el costo.

Las palabras que usa la tabla, en una frase cada una:
- **Monolito:** un sistema que se construye y se pone en marcha como una sola pieza, aunque por dentro tenga capas o proyectos.
- **Desplegar:** poner en marcha una versión del sistema en el lugar donde corre. Un sistema de «un solo despliegue» se pone en marcha entero, de una vez.
- **Escalar:** darle a una parte del sistema más recursos (más máquinas, más memoria) para que atienda más pedidos.
- **Sincrónico:** quien hace un pedido espera la respuesta antes de seguir, como el panel cuando da de alta un tramo.
- **Asincrónico:** quien manda un mensaje sigue con lo suyo sin esperar la respuesta.
- **Consistencia eventual:** durante un rato, dos partes del sistema pueden ver datos distintos, y se ponen de acuerdo después.
- **Contexto delimitado** (*bounded context*): el borde dentro del cual un modelo del negocio y sus palabras significan una sola cosa.

Y tres siglas: **DDD** (*Domain-Driven Design*, diseño guiado por el dominio); **CQRS** (*Command Query Responsibility Segregation*, separar la responsabilidad de las órdenes que cambian datos de la de las consultas que los leen); **MVP** (*Minimum Viable Product*, producto mínimo viable: la primera versión que ya sirve para algo).

**La tabla de reconocimiento**

| Estilo | Qué resuelve | Qué no es (el vecino de esta guía) | Señal que lo justificaría | Por qué en el caso todavía no |
| --- | --- | --- | --- | --- |
| **Vertical Slice** (rebanada vertical) | Ordena el código por pedido y no por capa técnica: cada funcionalidad junta lo suyo, de la pantalla a la base. Su regla: poco acoplamiento entre rebanadas y mucho dentro de cada una («Minimize coupling between slices, and maximize coupling in a slice», Bogard, 2018) | No es «no tener capas»: cada rebanada decide por sí misma cómo resolver su pedido, con capas o sin ellas («can decide for itself how to best fulfill the request», Bogard, 2018). Tampoco es el caso de uso de T-N1.5.1 (en la guía completa), que vive dentro de la capa `Application` | Criterio de esta guía: cambiar una funcionalidad obliga a tocar todas las capas, y en varias la clase sólo reenvía, como el handler que «solo llama al Repository y devuelve» (`ARQ` §9.3) | La señal no aparece hoy: el `AltaDeTramoHandler` de la cadena (EJ-N1.13, [U-N1.5](#u-n1-5)) no sólo reenvía, porque comprueba que la ruta exista y que el código no se repita, y confirma con `IUnidadDeTrabajo`. Las reglas del diccionario de E1 y E2 viven en el dominio ([U-N1.4](#u-n1-4)) y las comparten el panel y la API (Plan de Trabajo de la PPS). Criterio de esta guía, además: su objeto de estudio es la regla de dependencia comprobada al compilar, con un proyecto por capa ([U-N1.2](#u-n1-2), [U-N1.6](#u-n1-6)) |
| **Monolito modular** | Un solo despliegue, partido por dentro en módulos con límites entre ellos. La guía de microservicios de Lab-Documentos (en adelante, `LD`) lo pone como el punto medio de su tabla de backend, entre el monolito y los microservicios (§10.1, L521-L531). Su frase más clara está en la parte de frontend, donde cada módulo es una biblioteca de Razor: «Desde afuera parece un monolito, por dentro cada módulo es independiente» (§6.4, L373) | No son las capas de Clean. Criterio de esta guía: la capa parte el sistema por responsabilidad técnica (dominio, aplicación, infraestructura); el módulo lo parte por área del negocio, y cada módulo puede tener sus propias capas | Varias áreas del negocio con fronteras claras. Esa misma guía ubica el monolito modular entre 2 y 5 «dominios de negocio» (§10.1, L526): es un criterio suyo, no una medida | Hoy hay un área conducida, E1 → E2: el bacheo usa la fila que dejó el alta del tramo (marco de referencia, §1, «El hilo conducido»). El Plan de Trabajo de la PPS prevé que «las etapas se suman como módulos»: la señal que hay que vigilar es una etapa nueva con sus propias reglas y sus propios datos. La guía de `LD` no es pareja en esto: su matriz de madurez pone el «Monolito modular (un solo deploy, separación por carpetas)» ya en la etapa MVP, de 1 a 3 desarrolladores (§10.4, L563), mientras que §6.4 pide un proyecto por módulo |
| **CQRS** (*Command Query Responsibility Segregation*) | Usa un modelo para escribir y otro distinto para leer («a different model to update information than the model you use to read information», Fowler, 2011). Fowler advierte que agrega complejidad y que conviene sólo en partes de un sistema y no en todo («CQRS should only be used on specific portions of a system», Fowler, 2011; `ARQ` §4.8, L1359) | No son los mensajes command y query de T-N1.5.1 (en la guía completa) sobre un mismo modelo: «Llamar CQRS a eso induce a creer que se adoptó un patrón que no se adoptó» (`ARQ` §4.8). Tampoco es la consulta que devuelve un DTO armado en la misma consulta, como la de los tramos de una ruta en EJ-N3.16 (T-N2.7.5 [en la guía completa], T-N3.1.5 [en la guía completa]): lee de la misma base y del mismo esquema. Criterio de esta guía: hay CQRS cuando la lectura tiene un modelo propio que se diseña y se mantiene aparte del de escritura | Criterio de esta guía: la consulta necesita una forma de los datos que la entidad de escritura no puede dar sin deformarse | En E1, el alta y la consulta de sólo lectura trabajan sobre el mismo tramo (marco de referencia, §2, E1) |
| **Microservicios** | Parte la aplicación en servicios chicos y autónomos («a collection of small, autonomous services»), cada uno con una sola capacidad del negocio dentro de un contexto delimitado («a single business capability within a bounded context»), que se despliegan por separado y guardan sus propios datos (Microsoft, *Microservices architecture style*) | No es tener un panel que llama a una API: el panel es un cliente (T-N1.6.3, en la guía completa), y el dominio, las reglas y la base siguen siendo uno solo | Equipos que necesitan desplegar cada uno por su lado, o partes con necesidades de escala distintas (`LD`, §2.1). Microsoft pide además evaluar si el equipo tiene la formación y la experiencia para llevarlo adelante («whether the team has the skills and experience to be successful») | La misma guía de `LD` desaconseja el estilo para un «Producto pequeño con un solo equipo de 1-3 personas», para un «MVP o prototipo» y para un «Dominio de negocio cohesivo sin fronteras claras» (§2.1, L122-L124), que es lo que muestra el caso. Microsoft advierte que tiene más piezas en movimiento que el monolito equivalente («more moving parts than the equivalent monolithic application»). El caso es el compromiso de una PPS (marco de referencia, §3, C3) |
| **Arquitectura dirigida por eventos** (*event-driven*) | Unos componentes publican eventos (los productores, «event producers») y otros los escuchan (los consumidores, «event consumers»); el que publica no sabe quién lo escucha («doesn't know which consumers are listening», Microsoft, *Event-driven architecture style*) | No es el evento de la interfaz, como el clic de un botón en el panel, ni la llamada a un caso de uso: el alta del tramo es un pedido que espera su respuesta. Tampoco son los eventos de dominio, que avisan dentro de un mismo sistema que algo pasó en el negocio («se dio de alta un tramo») y pueden vivir dentro de un monolito: oír «eventos» no quiere decir este estilo (criterio de esta guía) | Varios subsistemas tienen que procesar los mismos eventos («Multiple subsystems must process the same events», Microsoft, *Event-driven architecture style*, «When to use») | Microsoft la desaconseja cuando el trabajo tiene «simple request-response workflows» que las llamadas sincrónicas resuelven, y cuando el equipo no tiene experiencia operando sistemas distribuidos asincrónicos. E1 y E2 son altas de pedido y respuesta |
| **DDD estratégico** | Divide el negocio en contextos delimitados: divisiones naturales del negocio, cada una con un borde explícito dentro del cual vive un modelo del dominio («A bounded context is a natural division within a business and provides an explicit boundary within which a domain model exists», Microsoft, *Microservices architecture style*) | No es lo que usa T-N1.4.1 (en la guía completa): Entity, Value Object e invariante son piezas tácticas, que modelan dentro de un contexto; el estratégico decide dónde termina cada modelo. Para diseñar microservicios, Microsoft lista tres pasos: el análisis del dominio, el «tactical DDD» y la identificación de los límites de cada servicio; «estratégico» es el nombre que esta guía le da al primero, la página no lo usa. Tampoco es el monolito modular: el contexto delimitado es un borde del modelo y de sus palabras, no del código ni del despliegue, y puede terminar en un módulo, en un servicio o en ninguno de los dos (criterio de esta guía) | Criterio de esta guía: una misma palabra empieza a significar cosas distintas para dos áreas del organismo, y un solo modelo no conforma a las dos | El caso usa un solo diccionario de datos v1 para todo (`Caso-De-Estudio.md`; marco de referencia, §1, «Los datos del caso») |

Dos estilos se tocan entre sí, y conviene saberlo para no contarlos dos veces: los microservicios suelen comunicarse con eventos, y Microsoft nombra a los microservicios entre las combinaciones típicas de la arquitectura dirigida por eventos (*Event-driven architecture style*, «Other considerations»). Bogard, por su lado, cuenta que pasar a rebanadas verticales le da CQRS «out of the gate» (Bogard, 2018): los dos estilos se pueden combinar.

**Preguntas guía**

- ¿Qué señal tendría que aparecer en el caso para subir a uno de estos estilos? Para cada fila, la respuesta es una situación que se puede observar, no una fecha ni un deseo.
  - *Pista:* la columna «Señal que lo justificaría» de [la tabla de reconocimiento](#u-n1-8), y la escalera de T-N1.7.1 (en la guía completa).
- ¿Qué capa o qué pieza de ese estilo sólo reenviaría hoy? Si la respuesta es «casi todas», el estilo es sobreingeniería en este caso (`ARQ` §9.3).
  - *Pista:* la columna «Por qué en el caso todavía no» de [la tabla](#u-n1-8), y la señal «Una capa sólo reenvía» de T-N1.7.1, parte 4 (en la guía completa).
- ¿Cuándo no aplica esta tabla? Cuando hay que decidir. Reconocer un estilo no alcanza para adoptarlo: la decisión va en un ADR (T-N1.7.2, en la guía completa), con la señal observada y la alternativa descartada.
  - *Pista:* la plantilla del ADR, en T-N1.7.2, parte 7 (en la guía completa).

**Cómo se nota un estilo adoptado antes de tiempo**

| Malo | Bueno |
| --- | --- |
| «Usamos CQRS» porque hay clases que se llaman `…Command` y `…Query` (`ARQ` §4.8) | «Casos de uso con mensajes command y query» para describir lo que hace esta guía (`ARQ` §4.8) |
| Separar en dos bases de datos una aplicación simple para «hacer CQRS» (`ARQ` §4.8) | Un ADR que nombra la señal observada, el estilo elegido y la alternativa que se descartó (T-N1.7.2, en la guía completa) |
| Partir el alta del tramo en servicios «porque escala mejor», sin decir qué parte necesita escalar distinto (ILUSTRATIVO) | Nombrar la parte que necesita escalar o desplegarse por su lado, y medirla antes de partir (criterio de esta guía) |

**Antipatrones.** Adoptar el estilo por el nombre y no por el problema; agregar un estilo y dejar la regla de negocio fuera del dominio (criterio de esta guía); elegir un estilo distribuido sin el equipo que lo opere (Microsoft, *Microservices architecture style*, «Skill set»).

**Puntos clave.**
- Cada estilo resuelve un problema; si el problema no está en el caso, sólo queda su costo.
- La señal se observa en el caso (una regla repetida, un contrato roto, una capa que sólo reenvía); no es una fecha ni una moda.
- Command y query sobre un mismo modelo no es CQRS; un panel que llama a una API no es microservicios; Entity y Value Object no son DDD estratégico.
- La decisión de subir va en un ADR, con su señal.

**Fuentes.**
- `ARQ`, guía de arquitectura .NET de Lab-Documentos (público), revisión `19fa5b9`: §4.8 (L1355-L1365), §9.2 (L2482) y §9.3 (L2486-L2498). https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md, consultada el 2026-12-09.
- `LD`, guía de microservicios de Lab-Documentos (público), revisión `19fa5b9`: §2.1 (L107-L124), §6.4 (L369-L383), §10.1 (L521-L531) y §10.4 (L557-L566). https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Microservicios-Guide.md, consultada el 2026-12-09. Es una guía de criterio: sus cifras de equipo y de dominios son recomendaciones, no medidas.
- Bogard, J. (2018, 19 de abril). *Vertical Slice Architecture*. https://www.jimmybogard.com/vertical-slice-architecture/, consultada el 2026-12-09.
- Microsoft. *Microservices architecture style*. Azure Architecture Center, actualizada el 2026-08-06. https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices, consultada el 2026-12-09.
- Microsoft. *Event-driven architecture style*. Azure Architecture Center, actualizada el 2026-11-17. https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven, consultada el 2026-12-09.
- Fowler, M. (2011, 14 de julio). *CQRS*. https://martinfowler.com/bliki/CQRS.html, consultada el 2026-12-09 (también la cita `ARQ` §4.8).

<a id="u-n2-1"></a>
## U-N2.1 Modelo relacional, mapeo, confirmación, repositorio y consulta

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial

**Qué es.** Hasta acá el tramo vive en memoria: `Tramo.Crear` hace cumplir sus reglas, pero cuando el programa termina, el tramo desaparece. Esta unidad lleva el diccionario de datos del caso a tablas de una base, guarda el tramo como una fila sin que la clase `Tramo` se entere, y separa tres trabajos que se suelen mezclar: preparar una escritura, confirmarla y leer sin preparar nada. Qué es el contexto de EF Core y cómo sigue los cambios se enseña en la apertura de [U-N2.7](#u-n2-7), que se lee entre las dos partes de este capítulo.

**Para quién.** El practicante que construye la porción del tramo (E1) y después la del bacheo (E2), con el método tradicional o con SDD (C1), y que tiene que respetar la superficie del catálogo (C4). Es el perfil A del Plan de Trabajo (red, mapa y respaldo), pero lo necesitan los tres: el bacheo cuelga de la fila del tramo. Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia (escenarios y contextos).

**Qué deja.** Traducir el diccionario v1 a tablas, claves, relaciones y restricciones; escribir el repositorio del tramo y la consulta de sólo lectura de las rutas de una zona; y demostrar, con la huella del ensamblado, que Domain no se recompila al sumar EF Core. Se comprueba con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla», en la parte que toca a la base, con el «rechazo de datos inválidos según el diccionario», y con dos preguntas de identificación: repositorio frente a unidad de trabajo, y consulta sin seguimiento frente a consulta con seguimiento (el temario de las guías [en el marco de referencia]).

**Qué hay que saber antes.**
- [U-N1.3](#u-n1-3) (guía 1, el contenedor de dependencias y `Program.cs`): quién arma los objetos.
- [U-N1.4](#u-n1-4) (guía 1, el dominio): `Tramo`, `CodigoDeTramo`, `Superficie` y el puerto `ITramoRepository`; en especial T-N1.4.3 (en la guía completa), qué regla vive en la base.
- [U-N1.5](#u-n1-5) (guía 1, el caso de uso del alta, `AltaDeTramoHandler`).
- El diccionario de datos v1 y el conjunto de datos de ejemplo: se dan hechos en `Caso-De-Estudio.md` (§4 y §3.1). Esta unidad enseña a leer el diccionario y a traducirlo a esquema; escribir uno desde cero no lo enseña ningún tema (`Caso-De-Estudio.md` §7).
- Qué es una tabla, una fila y una columna de una base relacional: se da por sabido; ninguna unidad del temario lo enseña (deuda anotada para el temario).

**Ejemplo base: EJ-N2.7, zona, ruta y tramo desde el diccionario.** Atraviesa las cinco secciones; cada una lo nombra por id y usa una parte.
- **Estado:** AC, construido y con salida capturada en las dos partes.
- **Qué demuestra:** las tres entidades del diccionario modeladas en Domain y configuradas con EF Core en Infrastructure sin que Domain se entere; el repositorio que prepara, la unidad de trabajo que confirma y la consulta de sólo lectura; y, en la segunda parte, el esquema que resulta en PostgreSQL y lo que la base rechaza sola.
- **Precondiciones:** el SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; los paquetes de `Directory.Packages.props` de la raíz del repo (EF Core 10.0.12). Para la segunda parte, una base `postgis/postgis:18-3.7` y la herramienta `dotnet-ef` 10.0.12; cómo se instala el proveedor es de T-N2.2.1 (en la guía completa) y cómo se genera y aplica la migración, de T-N2.3.1 (en la guía completa).
- **Resultado esperado:** primera parte, sin base, 54 pruebas en verde (33 en Domain, 8 en Application, 11 en Infrastructure y 2 en WebAPI) y una falla provocada que no compila; segunda parte, con la base levantada, 67 en verde (36, 8, 21 y 2), de las cuales 7 van contra PostgreSQL.
- **Es una copia que crece:** la carpeta es la de EJ-N1.13 (el alta del tramo, [U-N1.5](#u-n1-5)) más el modelo y los adaptadores; la siguen EJ-N2.14 ([U-N2.7](#u-n2-7)) y EJ-N3.3 (guía 1, N3).
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/` del repo de guías; salida en su `SALIDA.md`, primera parte (pasos 1 a 7, sin base) segunda parte (pasos 8 a 19, con PostgreSQL) y tercera parte (pasos 20 a 22, las sondas), revisión `aa7a889`, capturada el 2026-12-09 con el SDK 10.0.403.

```mermaid
flowchart LR
  D[Domain<br/>Zona, Ruta, Tramo<br/>ITramoRepository]
  A[Application<br/>AltaDeTramoHandler<br/>IConsultaDeRutas, IUnidadDeTrabajo] --> D
  I[Infrastructure<br/>TramosDbContext y configuraciones<br/>TramoRepository, ConsultaDeRutas, UnidadDeTrabajo] --> A
  I -.->|EF Core 10.0.12| B[(base)]
```

Las flechas son referencias de proyecto ([T-N1.1.2](#t-n1-1-2)): Infrastructure conoce a Application y a Domain; ninguno de los dos conoce a EF Core.

**Temas.** Primera parte: T-N2.1.4 Del diccionario al esquema (en la guía completa) · T-N2.1.1 Mapeo desde afuera (en la guía completa) · T-N2.1.2 Repositorio como adaptador (en la guía completa). Se lee la apertura de [U-N2.7](#u-n2-7) (T-N2.7.1 [en la guía completa] y T-N2.7.2 [en la guía completa]). Continuación: T-N2.1.3 Confirmación y unidad de trabajo (en la guía completa) · T-N2.1.5 Consulta de sólo lectura (en la guía completa).

<a id="u-n2-7"></a>
## U-N2.7 EF Core: el `DbContext`, el seguimiento, las relaciones, la herencia y la consulta

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (realiza [U-N2.1](#u-n2-1) y el patrón común de los elementos; T-N2.7.6: quien viene de procedimientos almacenados los sigue llamando, ahora desde el contexto) · opcional (TPT y TPC en detalle)

**Qué es.** En [U-N2.1](#u-n2-1) el tramo quedó mapeado a una tabla, pero todavía no se dijo quién recuerda lo que cambiaste ni cómo decide qué `INSERT`, `UPDATE` o `DELETE` mandar. Esta unidad abre ese mecanismo de EF Core: el objeto que lleva la cuenta, cuánto vive y cómo sigue cada cambio; después, cómo un bacheo sabe de qué tramo es, cómo se guardan varios tipos de elemento que comparten un patrón común y cómo se trae un tramo con sus bacheos; al final, el SQL que no escribe EF Core: consultas escritas a mano, funciones y procedimientos de la base, llamados desde el mismo contexto. Se lee partida: la apertura (dos temas) va dentro de U-N2.1, después de T-N2.1.2 (en la guía completa) y antes de T-N2.1.3 (en la guía completa), para que el contexto y el seguimiento estén definidos antes de confirmar y de leer sin seguimiento; el cierre (cuatro temas), después de [U-N2.2](#u-n2-2), cuando ya hay una base PostgreSQL.

**Para quién.** El practicante que da de alta y edita un bacheo sobre el tramo que dejó E1 (escenario E2), y el que tiene que decidir cómo se guardan los seis tipos de elemento del caso antes de escribirlos. Sirve igual con el desarrollo tradicional o con SDD (contexto C1): cambia cómo se pide la evidencia, no el código. Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia (escenarios y contextos).

**Qué deja.** Anotar, para el alta, la edición y la baja de un bacheo, el estado de cada entidad antes y después de cada `SaveChangesAsync` y el SQL que sale; mapear la relación tramo–bacheos con su regla de borrado; argumentar si el patrón común se guarda como jerarquía y con qué estrategia, y traer un tramo con sus bacheos sin pasar la entidad a la pantalla; mandar SQL propio sin que un dato de afuera entre como texto, llamar a un procedimiento dentro de la transacción del contexto y leer una función de la base. Se comprueba reproduciendo los pasos 3 y 4 de EJ-N2.14 y las variantes de T-N2.7.6 de EJ-N2.17 contra su `SALIDA.md`, con la pregunta de identificación de la unidad («dado un estado, decir qué SQL sale») y con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS: «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla».

**Qué hay que saber antes.**
- Apertura: [U-N1.10](#u-n1-10) (guía 1, núcleo de «El arranque de una aplicación .NET»): registrar un servicio en el contenedor; T-N1.3.3 (en la guía completa) (guía 1, «Ciclos de vida»): Scoped y Singleton; T-N2.1.1 (en la guía completa) (esta guía, «Mapeo desde afuera»): el contexto `TramosDbContext` y la configuración del tramo.
- Cierre: [U-N2.1](#u-n2-1) entera (con T-N2.1.3 [en la guía completa] y T-N2.1.5 [en la guía completa]) y [U-N2.2](#u-n2-2) (el proveedor de PostgreSQL).
- Para T-N2.7.6 (en la guía completa): SQL de PostgreSQL al nivel de un `SELECT`, una función y un `CALL`, que se da por sabido. El procedimiento del ejemplo se recibe hecho: cómo se escribe está en T-N2.9.3 (en la guía completa), opcional, que no hace falta leer antes.
- La herencia de clases de C#, que usa T-N2.7.4 (en la guía completa): la enseña T-N1.0.2 (en la guía completa) (`DomainException : Exception`), y T-N2.1.1 (en la guía completa) la usa al heredar de `DbContext`. La clase abstracta (`abstract`), base de la jerarquía de T-N2.7.4, no la enseña ninguna sección anterior: se da por sabida.
- Los datos del caso (el tramo `RN99990020`, el bacheo del km 3,25, el catálogo de estado y los seis tipos de elemento) se dan hechos en `Caso-De-Estudio.md`.

**Temas.** Apertura: T-N2.7.1 El `DbContext` y su vida (en la guía completa) · T-N2.7.2 Seguimiento de cambios (en la guía completa). Cierre: T-N2.7.3 Relaciones (en la guía completa) · T-N2.7.4 Herencia: TPH, TPT y TPC (en la guía completa) · T-N2.7.5 Consulta con relaciones y proyección (en la guía completa) · T-N2.7.6 SQL propio desde EF Core: consultas, funciones y procedimientos (en la guía completa)

<a id="u-n2-1-continuacion"></a>
## U-N2.1 (continuación) Modelo relacional, mapeo, confirmación, repositorio y consulta

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Viene de [U-N2.1](#u-n2-1); se lee después de la apertura de [U-N2.7](#u-n2-7) (T-N2.7.1 [en la guía completa], el contexto y su vida, y T-N2.7.2 [en la guía completa], el seguimiento de cambios). Las dos secciones que siguen usan lo que esa apertura enseña: que el contexto anota cada entidad que entrega y su estado (`Added`, `Unchanged`, `Modified`, `Deleted` o `Detached`), y que ese registro decide qué SQL sale.

<a id="u-n2-2"></a>
## U-N2.2 PostgreSQL con PostGIS desde .NET

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (el proveedor y la cuenta de la aplicación) · complementario (las cuentas de técnico y de consulta; la geometría)

**Qué es.** En [U-N2.1](#u-n2-1) el tramo quedó mapeado a tablas, y la segunda parte de su ejemplo ya corre contra PostgreSQL. Este capítulo explica qué hubo que cambiar para eso y qué falta para el motor del organismo: PostgreSQL con PostGIS, la extensión que le agrega a PostgreSQL columnas y funciones geográficas. Son tres preguntas. Qué paquete y qué línea eligen el motor sin que Domain ni Application se enteren. Con qué cuenta de la base escribe cada vía (la aplicación, QGIS y quien sólo consulta), y qué no le dejás hacer a cada una. Y qué hace falta para que la base guarde la línea del tramo y la mida. Qué sistema de referencia de coordenadas (SRC) usa el proyecto, y por qué, no se decide aquí: se trata en T-N9.2.3 (en el complemento de Mapas), del complemento de Mapas.

**Para quién.** El practicante que lleva el alta del tramo (E1) a la base real del proyecto, y el que tiene que demostrar que el sistema levanta desde cero en otra computadora (E4), porque ahí la base ya no es la de su máquina. Las cuentas por vía son del perfil C del Plan de Trabajo (acceso y trazabilidad); la geometría, del perfil A (red, mapa y respaldo), y la usa el técnico que corrige la línea desde QGIS (E3). Cubre el alcance del compromiso y prepara el Bloque 1 (contexto C3; incrementos [en el marco de referencia]). Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia (escenarios y contextos).

**Qué deja.** Conectar la aplicación a PostgreSQL cambiando un paquete y una línea de Infrastructure; escribir la tabla vía × permiso de las tres cuentas de la base, con la cuenta de la aplicación probada contra la base; y declarar la columna de la línea del tramo con su tipo y su sistema de referencia, y medir su largo en metros. Se comprueba reproduciendo los pasos 3, 4, 6 y 9 de EJ-N2.10 contra su `SALIDA.md`, con la tabla vía × permiso como evidencia (el temario de las guías [en el marco de referencia]) y con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS: «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla».

**Qué hay que saber antes.**
- [U-N2.1](#u-n2-1) (esta guía): el modelo, el contexto `TramosDbContext`, las configuraciones y los adaptadores del tramo, y la apertura de [U-N2.7](#u-n2-7) que se lee dentro de ella.
- U-N6.2 (en el complemento de Entorno) (complemento de Entorno, «Contenedores, imágenes, volúmenes»), en especial T-N6.2.2 (en el complemento de Entorno), la imagen de PostGIS: cómo se levanta la base en un contenedor. Este capítulo la usa y no lo vuelve a explicar.
- Qué es un usuario de una base de datos y qué es un permiso sobre una tabla: se da por sabido; ninguna unidad del temario lo enseña (deuda anotada para el temario). Lo mínimo se define en T-N2.2.2 (en la guía completa).
- Los datos del caso (zona 1, ruta `RN9999`, tramo `RN99990020`) y la matriz nivel × operación se dan hechos en `Caso-De-Estudio.md` (§3.1 y §6).

**Ejemplo base: EJ-N2.10, la línea del tramo en PostgreSQL con PostGIS.** Atraviesa el capítulo: T-N2.2.1 (en la guía completa) usa lo que hereda de EJ-N2.7, T-N2.2.2 (en la guía completa) su sonda de permisos y T-N2.2.3 (en la guía completa) la geometría.
- **Estado:** AC, construido y corrido el 2026-12-09, con `SALIDA.md`.
- **Qué demuestra:** el paquete y la llamada que suman la geometría al proveedor de PostgreSQL; la migración que pide la extensión PostGIS y agrega la columna; la línea que carga QGIS y la aplicación lee; el largo en grados y en metros; lo que la columna rechaza; y qué puede hacer con la línea una cuenta de la aplicación con permisos por columna.
- **Precondiciones:** la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403` (el SDK de `global.json`) y una base `postgis/postgis:18-3.7` en un contenedor; los paquetes de `Directory.Packages.props` de la raíz del repo; la herramienta local `dotnet-ef` 10.0.12.
- **Resultado esperado:** 62 pruebas en verde sin base (36 en Domain, 8 en Application, 16 en Infrastructure y 2 en WebAPI) y 75 con la base levantada (36, 8, 29 y 2); dos fallas provocadas sin base (el proveedor sin la llamada de la geometría y la prueba de referencias del Domain sin su excepción) y tres contra la base (un punto, una línea de otro sistema y la cuenta de la aplicación sin permiso).
- **Es una copia que crece:** la carpeta es la de EJ-N2.7 completo, el ejemplo base de [U-N2.1](#u-n2-1) (modelo, proveedor y migración `Inicial`), más la geometría. Las pruebas de EJ-N2.7 que contaban una migración ahora cuentan dos.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.10-Geometria-Tramo/` del repositorio de guías, con `README.md` y `SALIDA.md` (pasos 1 a 10), corrida del 2026-12-09 con el SDK 10.0.403 (digest `sha256:212fe4cb…e61e`) y `postgis/postgis:18-3.7` (digest `sha256:d15ce495…3f21269`: PostgreSQL 18.7, PostGIS 3.7.0, PROJ 9.9.0); revisión `aa7a889`.

```mermaid
flowchart LR
  D[Domain<br/>Tramo.Geometria: LineString?] -->|paquete| NTS[NetTopologySuite 2.6.0]
  I[Infrastructure<br/>UseNpgsql + UseNetTopologySuite<br/>HasColumnType] --> A[Application] --> D
  I -->|Npgsql 10.0.3 y su complemento NTS| B[(PostgreSQL 18 con PostGIS 3.7<br/>Tramos.Geometria geometry LineString, 4326)]
  Q[QGIS, cuenta de técnico] -.->|escribe la línea| B
  C[Consulta] -.->|lee| B
```

Las flechas llenas son referencias de proyecto o de paquete: Infrastructure llega a Domain a través de Application; las punteadas, otras vías que llegan a la misma base sin pasar por el código.

Cómo se reproducen los pasos 3, 4, 6 y 9, desde la carpeta del ejemplo, adentro del contenedor del SDK (cómo se abren la base y el SDK está en `SALIDA.md`, «Qué se corrió»; allí las órdenes salen sin las comillas con que se escriben):

```bash
dotnet build EJ-N2.10-Geometria-Tramo.slnx                                   # paso 1
dotnet tool restore                                                         # paso 3
cat src/EJ-N2.10.Tramos.Infrastructure/Persistence/Migrations/*_Geometria.cs
dotnet ef migrations script Inicial Geometria --project src/EJ-N2.10.Tramos.Infrastructure --startup-project src/EJ-N2.10.Tramos.WebAPI --no-build   # paso 4
dotnet test tests/EJ-N2.10.Tramos.Infrastructure.Tests --no-build --filter "FullyQualifiedName~GeometriaSinBaseTests" --logger "console;verbosity=detailed"   # paso 6
dotnet ef database update --project src/EJ-N2.10.Tramos.Infrastructure --startup-project src/EJ-N2.10.Tramos.WebAPI --no-build   # paso 8: la base, con Inicial y Geometria
dotnet test tests/EJ-N2.10.Tramos.Infrastructure.Tests --no-build --filter "Category=Base&FullyQualifiedName~GeometriaTests" --logger "console;verbosity=detailed"   # paso 9, con la sonda
```

**Temas.** T-N2.2.1 Proveedor de PostgreSQL (en la guía completa) · T-N2.2.2 Cuentas de base por vía (en la guía completa) · T-N2.2.3 Geometría persistida (en la guía completa)

<a id="u-n2-7-cierre"></a>
## U-N2.7 (cierre) EF Core: el `DbContext`, el seguimiento, las relaciones, la herencia y la consulta

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Viene de [U-N2.7](#u-n2-7); se lee después de [U-N2.2](#u-n2-2).

<a id="u-n2-3"></a>
## U-N2.3 Evolución versionada del esquema

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (tarea 7 del Plan de Trabajo de la PPS, «Estructura versionada según el diccionario») · complementario (T-N2.3.2) · opcional (T-N2.3.4)

**Qué es.** Hasta [U-N2.2](#u-n2-2) la base del caso nació una sola vez, vacía, con la primera migración; en un proyecto vivo el modelo sigue cambiando cuando la base ya tiene tramos cargados, y la base no se entera sola. Esta unidad enseña a llevar cada cambio del modelo a la base sin perder lo que ya está, a aplicarlo en otra computadora, y qué no se hace. Todo eso supone que manda la clase: el modelo es la fuente de verdad y la base lo sigue por migraciones. Es una de tres estrategias para el esquema, la de este proyecto; las otras dos están en T-N2.8.4 (en la guía completa).

**Para quién.** El practicante que cambia el modelo del tramo cuando ya hay tramos en la base (escenario E1; la superficie es el contexto C4) y el que tiene que levantar el sistema en una computadora que nunca lo tuvo (E4). Sirve igual con el desarrollo tradicional o con SDD (contexto C1), y en el compromiso y en los Bloques (contexto C3): cambia quién aplica las migraciones y cómo se pide la evidencia, no la migración. Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia (escenarios y contextos).

**Qué deja.** Cambiar el modelo, generar la migración, leer su código y su SQL antes de aplicarla, corregirla cuando choca con los datos que ya están, aplicarla con la actualización local a una base vacía y a una que tiene la migración anterior, y explicar por qué el esquema no se crea desde el modelo; en complementario, producir el script idempotente y aplicarlo dos veces sin cambiar nada. Se comprueba reproduciendo los pasos 4 a 15 de EJ-N2.8 contra su `SALIDA.md`, desde el estado de partida que esa salida describe (la carpeta guarda el estado final: ver T-N2.3.1 [en la guía completa]), distinguiendo la migración de la instantánea (la pregunta de identificación de la unidad) y con el punto 4 de la definición de terminado del Plan de Trabajo de la PPS: «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero».

**Qué hay que saber antes.**
- [U-N2.2](#u-n2-2) (esta guía, «PostgreSQL con PostGIS desde .NET»): el proveedor de PostgreSQL y la cadena de conexión que llega por una variable de entorno.
- T-N2.1.4 (en la guía completa) (esta guía, «Del diccionario al esquema»): qué tablas, claves y restricciones salen del diccionario.
- U-N6.1 (en el complemento de Entorno) (complemento de Entorno, «Git y ramas cortas»): qué es un commit, porque la migración y la instantánea entran juntas en el mismo.
- U-N6.2 (en el complemento de Entorno) (complemento de Entorno, «Contenedores, imágenes, volúmenes»): los ejemplos levantan la base y el SDK en contenedores.
- La herramienta `dotnet ef` se usa aquí antes de que la guía la explique: se da hecha en el manifiesto `.config/dotnet-tools.json` del repositorio de guías (`dotnet-ef` 10.0.12, que trae `dotnet tool restore`); se aprende en T-N2.8.1 (en la guía completa), el capítulo siguiente.
- Los datos del caso (zonas, rutas, los tramos `RN99990020` y `RN99990030` y el catálogo de superficie) se dan hechos en `Caso-De-Estudio.md` (§3.1 y §5.2).

**Temas.** T-N2.3.1 Migración, instantánea, actualización local (en la guía completa) · T-N2.3.2 Historial, script idempotente y *bundle* (en la guía completa) · T-N2.3.3 Lo que no se hace (en la guía completa) · T-N2.3.4 La base que dice su versión (en la guía completa)

<a id="u-n2-8"></a>
## U-N2.8 Herramientas de EF Core: la CLI `dotnet ef`, el *scaffold* y el registro del SQL

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (T-N2.8.1: sin la herramienta no hay migración, y [U-N2.3](#u-n2-3) es esencial; T-N2.8.4: sin saber quién manda no se decide entre migrar y regenerar) · complementario (T-N2.8.5: el Plan no parte de una base existente) · opcional (T-N2.8.2 y T-N2.8.3)

**Qué es.** En [U-N2.3](#u-n2-3) corriste `dotnet ef migrations add` y `dotnet ef database update` casi como una receta. Esta unidad abre esa herramienta: qué programa es, de dónde sale su versión, por qué pide dos proyectos y qué hace cuando le das el equivocado. Después muestra dos usos que no generan esquema: leer una base que no creaste vos (el *scaffold*) y ver el SQL que EF Core manda cuando guardás. Las migraciones siguen siendo de [U-N2.3](#u-n2-3). Al final, la pregunta que las herramientas dejan abierta: ¿quién manda en el esquema, la clase o la base? Son tres estrategias (la clase primero, la de este proyecto; la base primero; y la base leída una vez, desde donde manda la clase), y la última pide una línea base para pasar una base existente a migraciones sin recrearla.

**Para quién.** El practicante que tiene que generar y aplicar la migración del tramo en su computadora y después en otra (escenarios E1 y E4), dentro del compromiso de la PPS (contexto C3). Con el desarrollo tradicional (B) o con SDD (C), contexto C1, el código es el mismo; cambia cómo se pide la evidencia (parte 3 de cada tema). Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia: escenarios y contextos.

**Qué deja.** Instalar `dotnet ef` desde el manifiesto del repositorio con la versión fija, generar una migración nombrando el proyecto que la guarda y el que arranca, leer una base existente con el *scaffold* y decir qué se pierde, y mostrar el SQL de un alta con y sin sus valores; decir quién manda en el esquema y seguir el otro lado cuando cambia, con una migración o con el *scaffold* regenerado; en complementario, llevar una base existente a migraciones con una línea base. Se comprueba reproduciendo los pasos 1, 3, 4, 6, 7, 8, 10 y 12 de EJ-N2.16 y los pasos 1 a 3 y 7 de EJ-N2.19 (en complementario, también los 4 a 8) contra su `SALIDA.md`, y con el punto 4 de la definición de terminado del Plan de Trabajo de la PPS: «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero». La parte que toca a esta unidad: la base se crea y se migra desde cero con una orden, sin pasos a mano.

**Qué hay que saber antes.**
- [U-N2.3](#u-n2-3) (esta guía, «Evolución versionada del esquema»): qué es una migración y su instantánea, y por qué el esquema no se crea desde el modelo.
- [U-N2.7](#u-n2-7) (esta guía): el `DbContext` registrado con `AddDbContext` (T-N2.7.1, en la guía completa) y el seguimiento de cambios (T-N2.7.2, en la guía completa), que decide qué SQL sale.
- T-N2.2.1 (en la guía completa) (esta guía, «Proveedor de PostgreSQL»): `UseNpgsql` y la cadena de conexión `Tramos`.
- U-N6.2 (en el complemento de Entorno) (complemento de Entorno, «Contenedores, imágenes, volúmenes»): levantar la base `postgis/postgis:18-3.7` en un contenedor.
- T-N1.10.6 (en la guía completa) (guía 1, «Configuración y opciones»): una cadena de conexión que sale de una variable de entorno y no del repositorio.
- La clase parcial de C# (`partial`), que usa T-N2.8.2 (en la guía completa): se da por sabida. Si no la conocés, allí se define en una frase.
- Los datos (zonas 1 y 2, rutas `RN9999`, `RN9998` y `RH0001`, el tramo `RN99990030`) se dan hechos en `Caso-De-Estudio.md`, §3.1. Son ILUSTRATIVOS.

**Temas.** T-N2.8.1 La CLI `dotnet ef` (en la guía completa) · T-N2.8.2 El *scaffold* (en la guía completa) · T-N2.8.3 El registro del SQL (en la guía completa) · T-N2.8.4 Tres estrategias para el esquema (en la guía completa) · T-N2.8.5 De una base existente a migraciones: la línea base (en la guía completa)

<a id="u-n2-4"></a>
## U-N2.4 Catálogo y semilla repetible

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (el «catálogo v1» del compromiso y los «datos iniciales» de una de sus tareas, en el Plan de Trabajo de la PPS)

**Qué es.** Hasta [U-N2.3](#u-n2-3), una base nueva nacía con tablas vacías: para cargar un tramo había que cargar antes, a mano, la zona y la ruta, y nada impedía guardar un bacheo con un estado que el catálogo del caso no tiene. Esta unidad resuelve las dos cosas con la misma herramienta: los valores que toda base necesita desde el primer día (el catálogo v1 y una red mínima) viajan **dentro de una migración**, así que cualquier base que reciba las migraciones queda igual, y aplicarlas otra vez no duplica nada. La base, además, rechaza un valor fuera del catálogo aunque llegue por fuera de la aplicación.

**Para quién.** El practicante que construye la porción del bacheo con catálogo (escenario E2) y el que tiene que levantar el sistema desde cero en otra computadora (E4). El contexto que más pesa es C5, el estado de carga del dato: el catálogo del caso está incompleto a propósito (la naturaleza de dos tipos de activo no se conoce) y la red real todavía no llegó, y eso no tiene que frenar la función. Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia: escenarios y contextos.

**Qué deja.** Sembrar el catálogo v1 y la red mínima del caso dentro de una migración, leer el SQL que esa migración manda, aplicarla dos veces (con `dotnet ef`, con `MigrateAsync` desde código y con el script) sin que se duplique una fila, y mostrar que la base rechaza un estado del bacheo que no está en el catálogo. Se comprueba con la evaluación de la unidad en el temario, «aplicar dos veces no duplica», reproduciendo los pasos 6, 7, 9 y 13 de EJ-N2.9 contra su `SALIDA.md`, y con el criterio de la porción B del Plan de Trabajo de la PPS: «Bacheo con valores de catálogo, modificación; rechazo de datos inválidos según el diccionario».

**Qué hay que saber antes.**
- [U-N2.3](#u-n2-3) (esta guía, «Evolución versionada del esquema»): qué es una migración, la instantánea y el historial; el script idempotente de T-N2.3.2 (en la guía completa).
- T-N2.8.1 (en la guía completa) (esta guía, «La CLI `dotnet ef`»): `dotnet tool restore` y las órdenes `migrations add`, `migrations script` y `database update`.
- T-N2.1.4 (en la guía completa) (esta guía, «Del diccionario al esquema»): la clave foránea y la restricción de valores (`CK_Tramos_Superficie`) que deja el diccionario.
- T-N2.7.3 (en la guía completa) (esta guía, «Relaciones»): el bacheo y su tramo (EJ-N2.14).
- U-N6.2 (en el complemento de Entorno) (complemento de Entorno, «Contenedores, imágenes, volúmenes»): el ejemplo levanta la base y el SDK en contenedores.
- El catálogo v1 y el conjunto de datos de ejemplo se dan hechos en `Caso-De-Estudio.md` (§5 y §3.1). Ninguna guía enseña a producir el catálogo: es un dato del organismo (`Caso-De-Estudio.md` §7).

**Ejemplo base: EJ-N2.9 (AC: construido y corrido el 2026-12-09, con `SALIDA.md`).** Lo usan las tres secciones; cada una dice qué toma de él.
- **Demuestra** que una base nueva arranca siempre igual: el catálogo v1 (superficie, estado del bacheo y tipos de activo) y una red sintética (dos zonas, tres rutas y dos tramos) entran al modelo con `HasData`, y `dotnet ef` los escribe como `InsertData` dentro de la migración `CatalogoYSemilla`. Aplicar dos veces no duplica nada, por cualquiera de las tres vías. La base rechaza un estado fuera del catálogo con el error 23503 (un código SQLSTATE de PostgreSQL: los de la clase 23 son violaciones de una restricción) y frena el cambio del código de un valor en uso (23001).
- **De dónde viene.** No es un paso de la cadena de código de la guía: es una copia de EJ-N2.7 completo (las dos partes) a la que se suman el bacheo de EJ-N2.14 (`Bacheo`, `EstadoDeBacheo`, `BacheoConfiguration`), las tablas del catálogo, la red de ejemplo y dos migraciones generadas sin editar, `Bacheos` y `CatalogoYSemilla`. La migración `Inicial` es la de EJ-N2.7. Es una rama lateral: su migración `Bacheos` (`20261209095205_Bacheos`) se generó aparte, y no es la de la cadena (EJ-N3.3 trae `20261209054648_Bacheos`). Por eso el ejemplo usa una base propia: una base migrada aquí no sirve para el paso siguiente de la cadena, que sigue creciendo sin el catálogo. Los demás ejemplos de la guía no llevan el catálogo.
- **Precondiciones.** El SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; los paquetes de `Directory.Packages.props` de la raíz (`Microsoft.EntityFrameworkCore` y `Microsoft.EntityFrameworkCore.Relational` 10.0.12, `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3; `Microsoft.EntityFrameworkCore.Design` 10.0.12 en la WebAPI); `dotnet-ef` 10.0.12 del manifiesto `.config/dotnet-tools.json`; una base `postgis/postgis:18-3.7` y su `psql`. Dos variables de entorno, nunca en el repositorio: `ConnectionStrings__Tramos` (la aplicación y `dotnet ef`) y `ConnectionStrings__TramosPruebas` (las pruebas de la categoría `Base`, que **borran y vuelven a crear** la base que nombra).
- **Resultado esperado.** Sin base, 70 pruebas en verde (45 en Domain, 8 en Application, 15 en Infrastructure y 2 en WebAPI); con base, 81, porque se suman las 11 de la categoría `Base`. La segunda actualización responde «No migrations were applied. The database is already up to date.».
- **Dónde.** `Ejemplos/01-Clean/EJ-N2.9-Catalogo-Y-Semilla/` del repositorio de guías (`README.md` y `SALIDA.md`, pasos 1 a 15); revisión `aa7a889`. Corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7` (PostgreSQL 18 con PostGIS 3.7), digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (`SALIDA.md`, «Qué se corrió»).
- **Cómo se abre.** Los contenedores de la base, del SDK y de `psql`, con sus órdenes completas, están al principio de `SALIDA.md` («Cómo se abren los contenedores»). La base corre sin puertos publicados y con los datos en memoria (`--tmpfs`): al pararla, se borra.

**Temas.** T-N2.4.1 Semilla dentro de la migración (en la guía completa) · T-N2.4.2 Catálogo cerrado con código estable (en la guía completa) · T-N2.4.3 Datos iniciales de la red (en la guía completa)

<a id="u-n2-5"></a>
## U-N2.5 Trazabilidad y baja lógica

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (fecha y autor desde la aplicación: el compromiso del Plan de Trabajo de la PPS pide «fecha y autor por la vía de la aplicación en tramo y bacheo, con la prueba contra la suplantación por esa vía», Anexo A.3, porción C) · complementario (fecha y autor desde QGIS, que el Plan pone en el Bloque 1: «fecha y autor por la vía de QGIS», Anexo A.3; y la baja lógica, también del Bloque 1: «Bajas lógicas del tramo y de los elementos», Anexo A.3)

**Qué es.** El organismo quiere saber quién dio de alta cada tramo, quién lo cambió por última vez y cuándo, sin que nadie pueda firmar a nombre de otro; y quiere retirar un tramo sin perder que existió. Las dos cosas tienen un problema en común: al tramo no sólo le escribe la aplicación, también le escribe QGIS, directo en la base. Este capítulo enseña dónde tiene que vivir cada regla para que la cumplan las dos vías, y cómo se prueba una vía por vez. La identidad de la persona que usa la aplicación, de donde sale el autor, no se trata aquí: es de [U-N3.6](#u-n3-6), en la parte 3 de esta guía.

**Para quién.** El practicante del perfil C del Plan (acceso y trazabilidad), que escribe la fecha y el autor de toda escritura (escenarios E1 y E2: el alta del tramo y la del bacheo), y el del perfil A (red, mapa y respaldo), que retira tramos y deja que el técnico los corrija desde QGIS con su propia cuenta (E3). Sirve en el compromiso para la vía de la aplicación y en los Bloques para QGIS (contexto C3), y vale también para filas cargadas a medias (contexto C5). Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia: escenarios y contextos.

**Qué deja.** Diseñar las columnas de fecha y autor y la marca de baja de una tabla, escribir la regla que las protege donde la cumplan las dos vías, y mostrar con una prueba por vía, contra una base PostgreSQL real, que se cumplen. Se comprueba reproduciendo los pasos 3, 7 y 8 de EJ-N2.11 contra su `SALIDA.md`, y con el punto 5 de la definición de terminado del Plan (Anexo B): «Toda escritura que produce queda con fecha y autor».

**Qué hay que saber antes.**
- [U-N2.2](#u-n2-2) (esta guía, «PostgreSQL con PostGIS desde .NET»), sobre todo T-N2.2.2 (en la guía completa): qué es una cuenta de la base y un permiso, y por qué cada vía entra con la suya.
- [U-N2.3](#u-n2-3) (esta guía, «Evolución versionada del esquema»): generar una migración, leer su SQL antes de aplicarla y editarla a mano con un comentario.
- T-N2.1.1 (en la guía completa) (esta guía): la propiedad en la sombra y el conversor de valor del código; T-N2.1.5 (en la guía completa): la consulta de sólo lectura.
- T-N2.8.3 (en la guía completa) (esta guía): leer el SQL que manda EF Core; las pruebas de este capítulo lo imprimen.
- [U-N3.6](#u-n3-6) (guía 1, parte 3, «Identidad en la trazabilidad»), sólo para la prueba de que un autor que llega en el cuerpo del pedido no cuenta: este capítulo deja el lugar donde entra la identidad, y esa prueba se escribe cuando la identidad exista. Es el corte del ciclo entre las dos unidades: primero las columnas de fecha y autor (aquí), después la identidad (U-N3.6), y al final la prueba de autor por vía (aquí).
- La historia HC-8 («Fecha y autor sin suplantación»), HC-4 (modificar un tramo) y los datos del caso se dan hechos en `Caso-De-Estudio.md` (§3.2, §3.1 y §4.5).

**Ejemplo base: EJ-N2.11, fecha, autor y baja lógica del tramo.** Atraviesa el capítulo: T-N2.5.1 (en la guía completa) usa su trazabilidad y T-N2.5.2 (en la guía completa) su baja.
- **Estado:** AC, construido y corrido el 2026-12-09, con `SALIDA.md`. La prueba de autor con identidad (un autor en el cuerpo del pedido que no cuenta) está en EJ-N3.15 ([U-N3.6](#u-n3-6)); la cita T-N2.5.1 (en la guía completa), parte 4.
- **Qué demuestra:** que la fecha la pone la base, venga de donde venga la escritura; que el autor de la aplicación sale de la identidad y que una cuenta que no es la de la aplicación firma con su nombre aunque la fila traiga otro; que el alta no se reescribe; que un tramo dado de baja desaparece de las consultas de EF Core y sigue en la base, donde QGIS lo ve; y que ninguna vía puede borrar.
- **Precondiciones:** las de EJ-N2.7: la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403` (el SDK de `global.json`), la herramienta local `dotnet-ef` 10.0.12 y una base `postgis/postgis:18-3.7` en un contenedor; dos variables de entorno, nunca en el repositorio: `ConnectionStrings__Tramos` (la aplicación y `dotnet ef`) y `ConnectionStrings__TramosPruebas` (las pruebas, con una cuenta que pueda crear bases y roles).
- **Resultado esperado:** sin base, 65 pruebas en verde (40 en Domain, 8 en Application, 15 en Infrastructure y 2 en WebAPI); con base, 85, porque se suman las 20 de la categoría `Base` (7 heredadas de EJ-N2.7 y 13 de la trazabilidad); sin la variable de las pruebas, esas 20 quedan ignoradas, no fallan.
- **Es una copia que crece:** la carpeta es la de EJ-N2.7 completo, el ejemplo base de [U-N2.1](#u-n2-1) (modelo, proveedor y migración `Inicial`), más la migración `Trazabilidad`. No trae la línea del tramo de EJ-N2.10.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja/` del repositorio de guías, con `README.md` y `SALIDA.md` (pasos 0 a 14), corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7` (PostgreSQL 18 con PostGIS 3.7; digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, en `SALIDA.md`, «Qué se corrió»); revisión `aa7a889`.

```mermaid
flowchart LR
  P[Persona en el panel o la API] -->|identidad| A[Aplicación<br/>IAutorActual + AutorInterceptor<br/>filtro de la baja]
  A -->|cuenta app_tramos<br/>rol tramos_aplicacion| B[(Tabla Tramos<br/>disparador de la trazabilidad<br/>sin DELETE para nadie)]
  Q[Técnico en QGIS] -->|su cuenta, carla_qgis<br/>rol tramos_qgis| B
```

Las dos flechas llegan a la misma tabla, y sólo una pasa por el código de la aplicación. Por eso lo que tiene que valer para las dos (la fecha, el autor de quien no es la aplicación, el alta que no se reescribe, que nadie borre) está en la base, y lo que es de la aplicación (de qué persona es el autor, qué consultas no ven lo retirado) está en Infrastructure.

**Temas.** T-N2.5.1 Fecha y autor (en la guía completa) · T-N2.5.2 Baja lógica (en la guía completa)

<a id="u-n2-6"></a>
## U-N2.6 Respaldo y restauración

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: complementario

**Qué es.** La base del caso ya tiene sus tablas por migraciones ([U-N2.3](#u-n2-3)) y una cuenta por vía, con sus permisos (T-N2.2.2, en la guía completa). Si mañana esa base se rompe, las migraciones vuelven a crear las tablas y la semilla del catálogo (T-N2.4.1, en la guía completa), pero no los tramos cargados ni los permisos de cada cuenta: ésos se pierden. Este capítulo responde dos preguntas: cómo se guarda una copia de la base que la devuelva como estaba, y qué tiene que haber en un servidor nuevo, que no tiene nada, para que esa copia vuelva con sus dueños y sus permisos. El respaldo programado, cada cuánto y dónde se guarda fuera del servidor, no se trata en la guía.

**Para quién.** El practicante del perfil A del Plan de Trabajo de la PPS (red, mapa y respaldo), que tiene que demostrar el sistema en otra computadora (E4). Para el compromiso alcanza con levantar la base desde cero; el respaldo es de los Bloques de la tarea 7 (contexto C3): «Bloques: capas, cuentas, QGIS, guía, respaldo», con la evidencia «restauración». Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia: escenarios y contextos.

**Qué deja.** Volcar la base del caso en dos formatos, guardar aparte las cuentas, y restaurarla en un contenedor limpio con los mismos dueños y los mismos permisos, comprobado con una comparación y no con el código de salida. Se comprueba reproduciendo el paso 0 (el esquema) y los guiones 1 a 3 de EJ-N2.12 contra su `SALIDA.md`, y con la cláusula del Plan que evalúa esta unidad: «Restauración en contenedor limpio con permisos intactos».

**Qué hay que saber antes.**
- [U-N2.2](#u-n2-2) (esta guía), en especial T-N2.2.2 (en la guía completa): qué es una cuenta de la base y un permiso, y la tabla vía × permiso del caso.
- [U-N2.3](#u-n2-3) (esta guía): la migración y el script idempotente (T-N2.3.2, en la guía completa), que aquí crea el esquema de la base de ayer.
- U-N6.2 (en el complemento de Entorno) (complemento de Entorno, «Contenedores, imágenes, volúmenes»): la imagen de PostGIS (T-N6.2.2, en el complemento de Entorno) y el volumen nombrado (T-N6.2.3, en el complemento de Entorno). Este capítulo los usa y no los vuelve a explicar.
- Leer un guion corto de `bash` (variables, `&&`, redirección con `>`): se da por sabido; ninguna unidad del temario lo enseña (deuda anotada para el temario).
- El conjunto de datos de ejemplo (zonas 1 y 2, rutas `RN9999`, `RN9998` y `RH0001`, tramos `RN99990020` y `RN99990030`) se da hecho en `Caso-De-Estudio.md` §3.1.

**Ejemplo base: EJ-N2.12, la base de ayer en un contenedor limpio.** Atraviesa el capítulo: T-N2.6.1 (en la guía completa) usa su guion 1 (la base de ayer y su volcado) y T-N2.6.2 (en la guía completa) sus guiones 2 y 3 (restaurar sin las cuentas y con ellas).
- **Estado:** AC, construido y corrido el 2026-12-09, con `SALIDA.md`.
- **Qué demuestra:** que el volcado trae tablas, datos, historial de migraciones, dueños y permisos, y no trae las cuentas; que sin las cuentas, y sin `ON_ERROR_STOP`, la restauración con `psql` termina con código 0 y deja la base sin un solo permiso (con `ON_ERROR_STOP` termina con 3); y que con las cuentas creadas antes los dueños y los permisos quedan iguales a los de la base de ayer, con los dos formatos.
- **Precondiciones:** las imágenes `mcr.microsoft.com/dotnet/sdk:10.0.403` (el SDK de `global.json`, con la herramienta local `dotnet-ef` 10.0.12) y `postgis/postgis:18-3.7`; la carpeta de EJ-N2.7, de la que sale el esquema sin copiarla. Las cuentas, sus claves y los datos son ILUSTRATIVOS.
- **Resultado esperado:** en el guion 2, 18 errores `role … does not exist` y código 0; en el guion 3, «dueños y permisos: iguales» dos veces, una con `psql` y otra con `pg_restore`.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.12-Volcado-Y-Restauracion/` del repositorio de guías, con `README.md` (las órdenes) y `SALIDA.md` (pasos 0 a 3.5), corrida del 2026-12-09 con PostgreSQL 18.7 (la versión sale de la cabecera del volcado), imagen `postgis/postgis:18-3.7` con digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (`SALIDA.md`, «Qué se corrió»); revisión `aa7a889`.

```mermaid
flowchart LR
  subgraph A["Contenedor de ayer"]
    O[("base tramos<br/>volumen guias-ej-n2-12-origen")]
  end
  subgraph R["Volumen guias-ej-n2-12-respaldo"]
    S["tramos.sql<br/>texto"]
    D["tramos.dump<br/>personalizado"]
    P["permisos-origen.txt"]
  end
  O -->|pg_dump| S
  O -->|pg_dump --format=custom| D
  O -->|"\dt y \dp"| P
  C["sql/cuentas.sql<br/>en el repositorio"] -->|primero| L[("contenedor limpio")]
  S -->|psql| L
  D -->|pg_restore| L
  L -->|diff con| P
```

El volumen de la base de ayer se borra entre el guion 1 y los otros dos: así se simula que la base se rompió. El respaldo queda en otro volumen, y las cuentas, en un script del repositorio.

**Temas.** T-N2.6.1 Volcado lógico (en la guía completa) · T-N2.6.2 Restauración (en la guía completa)

<a id="u-n2-9"></a>
## U-N2.9 Contraste: un DAO tradicional que propaga la transacción, frente a la unidad de trabajo de EF Core

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: opcional (el Plan de Trabajo de la PPS no lo necesita, como las transacciones explícitas de T-N2.1.3 [en la guía completa]; el temario de las guías)

**Qué es.** El alta de un bacheo puede escribir en dos tablas: el bacheo nuevo y un cambio en su tramo. Si la segunda escritura falla, la base puede quedar a medias: el bacheo registrado y el tramo sin cambiar. Con EF Core, una sola llamada a `SaveChangesAsync` evita eso sin que se vea cómo (T-N2.1.3, en la guía completa). Este capítulo escribe la misma alta sin ORM, con el SQL a mano, para que se vea quién abre la transacción, quién la pasa y quién la confirma, y compara tres lugares donde puede vivir esa garantía: el contexto de EF, el servicio y la base. Cierra con dos transacciones al mismo tiempo: qué ve una de lo que escribe y confirma la otra, según el nivel de aislamiento que pidió.

**Para quién.** Quien ya escribió la porción del bacheo (E2) con EF Core y va a encontrarse con código de acceso a datos escrito a mano: un sistema anterior, un ejemplo de internet, o QGIS escribiendo en la misma base. Sirve con el método tradicional y con SDD (C1). Es opcional para la PPS: la guía enseña EF Core, y este capítulo es el contraste que explica qué hace EF por vos. E1 a E7 son los escenarios del caso y C1 a C5, los contextos que cambian la respuesta; los define el marco de referencia (escenarios, contextos).

**Qué deja.** Escribir la misma alta de dos tablas con un DAO sobre Npgsql que recibe la transacción y con EF Core, provocar un fallo en la segunda escritura y explicar, con la captura de la base, qué quedó y quién lo decidió. Se comprueba con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla», en la parte que toca a la base: la integración contra PostgreSQL con PostGIS que muestra qué queda tras cada variante. Y con una pregunta de identificación: dada una firma con la transacción como parámetro, decir quién la abre y quién la confirma (el temario de las guías). Del último tema, T-N2.9.4 (en la guía completa), deja explicar con una corrida de dos sesiones qué ve cada una según el nivel que pidió, y atrapar el 40001 de SERIALIZABLE para correr la transacción entera de nuevo.

**Qué hay que saber antes.**
- [U-N2.7](#u-n2-7) (guía 1, EF Core): el contexto y su vida (T-N2.7.1, en la guía completa) y el seguimiento de cambios (T-N2.7.2, en la guía completa).
- T-N2.1.3 (en la guía completa) (guía 1, confirmación y unidad de trabajo): `SaveChangesAsync` y quién confirma.
- [U-N1.5](#u-n1-5) (guía 1, el caso de uso): el repositorio como puerto (T-N1.5.2, en la guía completa) y el caso de uso con dos entidades, el alta del bacheo (T-N1.5.4, en la guía completa).
- Para correr el ejemplo: la base en un contenedor (U-N6.2 [en el complemento de Entorno], complemento de Entorno) y el proveedor de PostgreSQL para .NET (T-N2.2.1, en la guía completa).
- Leer un `INSERT` y un `UPDATE` de SQL: se da por sabido; ninguna unidad del temario enseña SQL desde cero (deuda anotada para el temario).
- La historia HC-5 (alta de un bacheo) y el diccionario de datos v1, filas del tramo y del bacheo: se dan hechos en `Caso-De-Estudio.md` (§3.2, §4.3 y §4.4).

**Ejemplo base: EJ-N2.17, la misma alta en siete variantes.** Atraviesa las tres primeras secciones; cada una lo nombra por id y usa sus variantes. La cuarta, T-N2.9.4 (en la guía completa), usa su propio ejemplo, EJ-N2.18, con dos sesiones contra la misma base.
- **Estado:** AC, construido y con salida capturada.
- **Qué demuestra:** la misma alta de dos tablas, escrita con un DAO y con EF Core, con un fallo provocado en la segunda escritura, y lo que queda en la base después de cada variante. El alta registra un bacheo en un tramo **incompleto** (sin código) y, en el mismo acto, lo completa: le pone su código y, con él, su ruta. Son dos escrituras: el `INSERT` del bacheo y el `UPDATE` del tramo.
- **Precondiciones:** el SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; los paquetes de `Directory.Packages.props` de la raíz del repo (`Microsoft.EntityFrameworkCore` y `Microsoft.EntityFrameworkCore.Relational` 10.0.12, `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.3; `Npgsql` 10.0.3 llega con el proveedor); una base PostgreSQL vacía (la corrida usó `postgis/postgis:18-3.7`, PostgreSQL 18.7). El programa borra y vuelve a crear sus cuatro tablas: no se corre contra una base con datos.
- **Resultado esperado** (medido en su `SALIDA.md`): con un código libre, las siete variantes escriben las dos tablas; con un código repetido, la base rechaza el `UPDATE` del tramo con `23505 duplicate key value violates unique constraint "IX_Tramos_Codigo"`, y quedan a medias A, B-2 y C-1, mientras que en B, C, B-1 y D no queda nada.
- **No es una copia de la cadena:** es un solo proyecto de consola, con una carpeta por capa y un tramo y un bacheo reducidos a lo que el contraste necesita. Las cuatro tablas son las que dejan las migraciones `Inicial` y `Bacheos` de la cadena (EJ-N3.3), escritas a mano en `Base/esquema.sql`, porque en el mundo del DAO el SQL lo escribe uno.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.17-DAO-Frente-A-Unidad-De-Trabajo/` del repo de guías, con su `README.md` y su `SALIDA.md`, capturada el 2026-12-09 con el SDK 10.0.403; revisión `264647b` del repo de guías.

| Letra | Variante | Sección que la usa |
| --- | --- | --- |
| A | DAO sin transacción | T-N2.9.1 (en la guía completa) |
| B | DAO con la transacción propagada | T-N2.9.2 (en la guía completa) |
| B-1 | El servicio abre la transacción y no se la pasa a los DAO | T-N2.9.2 (en la guía completa) |
| B-2 | El servicio abre la transacción y un DAO abre su propia conexión | T-N2.9.2 (en la guía completa) |
| C | EF Core, un `SaveChangesAsync` | T-N2.9.3 (en la guía completa) |
| C-1 | EF Core, dos `SaveChangesAsync` | T-N2.9.3 (en la guía completa) |
| D | Un procedimiento en la base, con un solo `CALL` (forma propia del ejemplo) | T-N2.9.3 (en la guía completa) |

A, B y C son las tres del temario. B-1, B-2, C-1 y D se sumaron para responder las preguntas guía del capítulo y la tercera fila de T-N2.9.3 (en la guía completa). El mismo proyecto trae, además, las variantes de T-N2.7.6 (en la guía completa) (D-EF y su control D-EF-1, INY, Q, F-1, F-2 y P-OUT): SQL propio llamado desde el contexto de EF Core. Esta unidad no las usa, y la tabla sigue con las siete.

```mermaid
flowchart LR
  subgraph App[Programa .NET]
    S[Servicio del alta<br/>Application]
    DT[TramoDao]
    DB[BacheoDao]
    CX[ContrasteDbContext<br/>EF Core 10.0.12]
  end
  S -->|B: conexión y transacción| DT
  S -->|B: conexión y transacción| DB
  S -->|C: Add, Completar, SaveChangesAsync| CX
  DT --> PG[(PostgreSQL 18.7)]
  DB --> PG
  CX --> PG
  S -->|D: un CALL| PG
```

Las flechas dicen quién le habla a quién en cada variante; el ejemplo es un solo proyecto, así que no son referencias de proyecto como las de [T-N1.1.2](#t-n1-1-2).

**El cambio de estado del tramo.** La ficha del temario pide «alta de un bacheo y cambio de estado de su tramo» (el temario de las guías). El diccionario de datos v1 no le da al tramo un campo de estado; el único estado que nombra es «incompleto», un tramo sin código, que sólo puede llegar desde QGIS (`Caso-De-Estudio.md` §4.3, fila «Código»). El ejemplo usa ese: el cambio de estado es completar el tramo. La historia que completa tramos es de los Bloques 1 y 2 y todavía no está escrita (`Caso-De-Estudio.md` §8): aquí se usa sólo como segunda escritura, y sus datos son ILUSTRATIVOS. El fallo, en cambio, lo da una regla del diccionario: el código del tramo no se repite, y la base lo hace cumplir con su índice único.

**Temas.** T-N2.9.1 El DAO tradicional (en la guía completa) · T-N2.9.2 La transacción propagada (en la guía completa) · T-N2.9.3 Tres lugares para la atomicidad (en la guía completa) · T-N2.9.4 Niveles de aislamiento (en la guía completa)

<a id="anexo-mapeos"></a>
## Anexo · Mapeos de EF Core: tabla de consulta rápida

**Qué es.** Una tabla para buscar, cuando ya se aprendió, cómo se escribe en EF Core un caso de mapeo y qué deja en PostgreSQL. No enseña: cada fila enlaza el tema que la explica, su dueño, y ahí están el porqué, el paso del caso y las preguntas. Cierra la parte 2 de la guía, «Persistencia con EF Core».

<a id="u-n3-1"></a>
## U-N3.1 La API como adaptador de entrada

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (DoD 3) · T-N3.1.4 (en la guía completa), opcional

**Qué es.** Hasta aquí, el alta de un tramo sólo la puede pedir un programa que tenga el caso de uso en su propio código: la prueba unitaria de [U-N1.5](#u-n1-5). El panel, una prueba de integración o la app de la cuadrilla no comparten ese código: llegan por la red. Esta unidad pone una puerta HTTP delante del caso de uso, la API, que traduce lo que llega al Command, llama al caso de uso y traduce el resultado a una respuesta, sin decidir ninguna regla. También decide qué campos del tramo salen por esa puerta. El contrato publicado de la API (OpenAPI) se trata en [U-N3.2](#u-n3-2), y quién puede llamar, en [U-N3.3](#u-n3-3) y [U-N3.4](#u-n3-4).

**Para quién.** El practicante que construye la porción del tramo (E1) y después la del bacheo (E2), en el compromiso de la PPS (C3); con el desarrollo tradicional o con SDD (C1), porque la API es la misma. Lo necesita también quien escribe el panel ([U-N4.3](#u-n4-3)) y quien prueba la API ([U-N5.3](Guia-2-Preliminar.md#u-n5-3), guía 2). E1 a E7 son los escenarios del caso; C1 a C5, los contextos que cambian la respuesta, e I0 a I7, los incrementos en que se construye; los define el marco de referencia (escenarios, contextos e incrementos).

**Qué deja.** Exponer el alta y la consulta del tramo con un controlador que responde 201, 200, 400, 404 y 422 según el caso, sin la regla adentro, y publicar un contrato de salida propio, distinto de la entidad. Se comprueba con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla», con las pruebas de la API de EJ-N3.3 y EJ-N3.16 en verde, y respondiendo la pregunta identificadora de T-N3.1.2 (en la guía completa) y la de T-N3.1.3 (en la guía completa).

**Qué hay que saber antes.**
- [U-N1.5](#u-n1-5) (guía 1, el caso de uso con su Command y su prueba sin base): el controlador lo llama tal cual.
- [U-N1.3](#u-n1-3) (guía 1, la inyección de dependencias): el controlador recibe el caso de uso por su constructor.
- [U-N1.10](#u-n1-10) (guía 1, `Program.cs` y el contenedor de servicios): las dos mitades del arranque, donde se registran los controladores.
- [U-N2.7](#u-n2-7) y [U-N2.3](#u-n2-3) (guía 1, el modelo y las migraciones): el ejemplo trae la base del tramo ya migrada; aquí sólo se usa.
- Levantar PostgreSQL en un contenedor (U-N6.2 [en el complemento de Entorno], complemento de Entorno), para las pruebas con base.
- Las historias HC-2 y HC-3 y el diccionario del tramo: se dan hechos en `Caso-De-Estudio.md` (§3.2 y §4.3); las historias se aprenden a escribir en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Temas.** T-N3.1.1 HTTP y REST (en la guía completa) · T-N3.1.2 Endpoint con controladores (en la guía completa) · T-N3.1.3 Validación, códigos y ProblemDetails (en la guía completa) · T-N3.1.4 Minimal APIs: lo que Microsoft recomienda para proyectos nuevos (en la guía completa) · T-N3.1.5 DTO y su mapeo (en la guía completa)

<a id="u-n3-2"></a>
## U-N3.2 El contrato: OpenAPI

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial · T-N3.2.4 (en la guía completa), sin fuente en el Plan

**Qué es.** Al terminar [U-N3.1](#u-n3-1), la API del tramo ya responde, pero quien la quiere usar (el panel, una prueba, la app de la guía 7 o el compañero que escribe el cliente) tiene que leer el controlador para saber qué direcciones hay, qué mandar y qué le pueden contestar. Esta unidad hace que la API publique esa información en un documento que un programa y una persona pueden leer: el documento OpenAPI. También declara en él qué operaciones piden credencial, lo compara con un contrato escrito antes del código y deja probar la API desde una página, Scalar. Quién emite la credencial se trata en [U-N3.3](#u-n3-3), y qué nivel puede hacer cada operación, en [U-N3.4](#u-n3-4). El panel del caso llama a la API con su cookie ([U-N3.3](#u-n3-3)); el token Bearer de esta unidad es para los clientes de afuera y para las pruebas.

**Para quién.** El practicante que expone la porción del tramo (E1) y después la del bacheo (E2). Con el desarrollo tradicional (B) o con SDD (C), porque el contrato es el mismo y cambia sólo qué nace primero (C1). Lo usan también quien prueba la API ([U-N5.3](Guia-2-Preliminar.md#u-n5-3), guía 2) y quien verifica el código contra la spec (U-N8.4 [en la guía 5], guía 5). E1 a E7 son los escenarios del caso; C1 a C5, los contextos que cambian la respuesta, e I0 a I7, los incrementos en que se construye; los define el marco de referencia (escenarios, contextos e incrementos).

**Qué deja.** Publicar el documento OpenAPI de la API del tramo, con cada operación, sus códigos y su seguridad; compararlo con el contrato escrito primero; y probar que lo que declara de la seguridad es lo que la API exige. Se comprueba con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla», y con lo que pide la ficha de la unidad: «el documento lista cada operación» (el temario de las guías) con sus códigos, y una prueba verifica que existe; aquí, con las pruebas del contrato de EJ-N3.6 en verde y respondiendo la pregunta identificadora de T-N3.2.1 (en la guía completa) y la de T-N3.2.3 (en la guía completa).

**Qué hay que saber antes.**
- [U-N3.1](#u-n3-1) (guía 1, el controlador del tramo con su Request y su Response): el documento describe esa API, y nada más.
- [U-N1.10](#u-n1-10) (guía 1, `Program.cs` y sus dos mitades): aquí se suman servicios en la primera mitad y direcciones en la segunda.
- T-N1.6.3 (en la guía completa) (guía 1, el proyecto `Contracts`): el Request y el Response que el documento describe viven allí.
- Levantar PostgreSQL en un contenedor (U-N6.2 [en el complemento de Entorno], complemento de Entorno), sólo para las pruebas con base.
- **Prerrequisito invertido.** El token que esta unidad usa para probar se da hecho: lo firma la prueba con una clave inventada. Se aprende en [U-N3.3](#u-n3-3). La matriz nivel × operación se da hecha en `Caso-De-Estudio.md` §6; se aprende a convertir en políticas en [U-N3.4](#u-n3-4).
- Las historias HC-2, HC-3 y HC-5 se dan hechas en `Caso-De-Estudio.md` §3.2; se aprenden a escribir en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Ejemplo base: EJ-N3.6 (AC, construido).** Atraviesa las cuatro secciones; cada una lo nombra y usa una parte.
- **Qué demuestra:** que quien llama puede saber qué operaciones hay, qué mandar, qué le responden y que cada una pide un token, sin leer el código; que el documento generado se puede comparar con el contrato escrito primero; y que lo que el documento declara de la seguridad es lo que la API exige.
- **Precondiciones:** la carpeta de EJ-N3.16 (T-N3.1.5, en la guía completa), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base, `postgis/postgis:18-3.7`. Los datos son los del conjunto de ejemplo del caso, ILUSTRATIVOS.
- **Qué suma a EJ-N3.16:** el contrato escrito primero (`contrato/tramos-v1.openapi.json`); `AddOpenApi` y `MapOpenApi`; Scalar; dos transformers que declaran el esquema Bearer y, en cada operación, el requisito y el 401; la autenticación con token y la política de respaldo; los códigos de cada acción en el controlador; y las pruebas del contrato.
- **Paquetes:** `Microsoft.AspNetCore.OpenApi` 10.0.16, `Microsoft.AspNetCore.Authentication.JwtBearer` 10.0.16 y `Scalar.AspNetCore` 3.4.4, las estables vigentes de nuget.org (los dos de Microsoft, en la línea 10.0; Scalar tiene su propia numeración), publicadas el 2026-12-08 (`Directory.Packages.props` de la raíz del repositorio de guías). NuGet resolvió `Microsoft.OpenApi` 2.13.0 (`SALIDA.md`, «Qué se corrió»).
- **Resultado esperado, medido:** 79 pruebas en verde sin base y 119 con base; tres fallas provocadas en rojo (sin `MapOpenApi`, un campo del Response renombrado, sin la política de respaldo).
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `b2428a1`.

**Temas.** T-N3.2.1 OpenAPI nativo de .NET 10 (en la guía completa) · T-N3.2.2 Seguridad declarada (en la guía completa) · T-N3.2.3 El contrato en B y en C (en la guía completa) · T-N3.2.4 Esquema Bearer en Scalar (en la guía completa)

<a id="u-n4-1"></a>
## U-N4.1 Página Interactive Server

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (Plan de Trabajo de la PPS, §2.4, «Panel web»)

**Qué es.** El panel del caso es la pantalla donde la persona de carga da de alta un tramo y la de consulta lo mira, y el Plan de Trabajo de la PPS fija cómo se arma: «Blazor en modo Interactive Server: C# ejecutado en el servidor, conectado al navegador; apto para oficina, no funciona sin conexión» (§2.4). Esta unidad enseña a declarar ese modo, qué ve la persona cuando se corta la conexión que lo sostiene y cómo se arma una página con piezas reutilizables, los componentes. Qué ve la persona en cada estado de una pantalla (cargando, vacía, con error) es de [U-N4.2](#u-n4-2), y los formularios que llaman al caso de uso, de [U-N4.3](#u-n4-3).

**Para quién.** El practicante (perfiles A, B y C) que arma el panel web del caso, para el alta y la consulta del tramo (E1) y del bacheo (E2), en el cliente web (C2). Los escenarios (E1 a E7) y los contextos (C1 a C5; C1 es el método, tradicional o SDD) son los del marco de referencia (contextos). Es la primera unidad del panel: todas las de N4 la piden.

**Qué deja.** Crear una página con ruta que muestra tramos y los cambia con un botón, en modo Interactive Server, partirla en un componente que recibe el tramo por parámetro y avisa por evento, y explicar qué pasa cuando el circuito se corta. Se comprueba con el punto 4 de la definición de terminado del Plan, «revisada (…), integrada, y el sistema levanta desde cero» (Anexo B): EJ-N4.1 compila desde la imagen del SDK, pasan sus cuatro pruebas y `/tramos` llega con la marca del circuito (la fila de la unidad en el temario pide «DoD 4»). Criterio de esta guía, sobre la regla general del temario, que suma a cada unidad «una prueba de identificación»: dada la pregunta de T-N4.1.1 (en la guía completa), nombrar el modo y su vecino, WebAssembly.

**Qué hay que saber antes.**
- [U-N1.0](#u-n1-0) (guía 1, «El C# que el proyecto exige»): clase, método, propiedad, `record`, lista.
- [U-N1.3](#u-n1-3) (guía 1, «Inversión e inyección»): registrar un servicio y recibirlo; aquí se recibe en una página con `@inject`.
- [U-N1.10](#u-n1-10) (guía 1, el arranque): las dos mitades de `Program.cs`, servicios y pipeline (T-N1.10.2, en la guía completa). El modo se activa con una línea en cada mitad.
- T-N3.1.1 (en la guía completa) (guía 1, HTTP y REST): un pedido, su respuesta y los códigos 200 y 500.
- Correr un contenedor con Docker: U-N6.2 (en el complemento de Entorno) (complemento de Entorno). Los ejemplos se corren con la imagen del SDK; no hace falta instalar .NET.
- HTML básico (una tabla, un botón, un enlace): se da por sabido; ninguna unidad del temario lo enseña.

**Temas.** T-N4.1.1 Modo de render y circuito (en la guía completa) · T-N4.1.2 Componentes Razor (en la guía completa)

<a id="u-n4-9"></a>
## U-N4.9 El cascarón del panel con el sistema de diseño V2: barra superior, menú lateral y patrón de página

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (Plan de Trabajo de la PPS, §2.3, «Compromiso», y §2.4, «Panel web») · el tema oscuro de T-N4.9.1 (en la guía completa): sin fuente en el Plan

**Qué es.** Quien entra al panel a consultar un tramo o a cargar un bacheo tiene que saber, antes de buscar el dato, en qué sección está y cómo se llega a las demás. Esta unidad arma lo que queda a la vista en todas las pantallas: la barra superior, el menú lateral y la forma común de toda página. A ese conjunto se lo llama el **cascarón** del panel. Se arma componiendo las clases de una hoja de estilos propia, con la forma del sistema de diseño del panel (V2), y ninguna pantalla escribe CSS. El Plan de Trabajo de la PPS pone el panel dentro del compromiso («API y panel en contenedores con pruebas contra base real», §2.3) y lo define como «Blazor en modo Interactive Server: C# ejecutado en el servidor, conectado al navegador» (§2.4): sin navegación no se llega a zonas, rutas, tramos y bacheos. El título nombra el sistema de diseño: qué es uno, y cómo se escriben sus tokens, su tema y sus nombres de clase, se enseña en T-N4.4.3 (en la guía completa) y T-N4.4.4 (en la guía completa). Esta unidad usa lo mínimo de él y remite allá.

**Para quién.** El practicante, perfiles A, B y C, que va a construir el panel web Blazor Interactive Server (C2) y necesita un lugar donde poner cada pantalla nueva antes de escribirla. Los escenarios (E1 a E7) y los contextos (C1 a C5; C1 es el método, tradicional o SDD) son los del marco de referencia (contextos). Sirve a la columna conducida: en E1 la persona de consulta (nivel 1) llega a «Tramos», y en E2 la de carga (nivel 2) llega a «Bacheos». En esta unidad la persona es todavía un usuario de ejemplo, ILUSTRATIVO: el ingreso real llega con [U-N3.3](#u-n3-3), que se lee después.

**Qué deja.** El cascarón del panel vial: una barra superior con la marca, un menú horizontal y un menú de usuario con el tema; un menú lateral de dos niveles, con el ítem activo calculado por la ruta y un cajón en pantallas angostas; y la página en cuatro zonas. Todo compuesto con clases de la hoja, sin CSS en ninguna pantalla, y probado sin navegador. Se comprueba con el punto 4 de la definición de terminado del Plan: «revisada (por los dos cuando corresponde, D.3), integrada, y el sistema levanta desde cero» (Anexo B). EJ-N4.19 ejercita la parte «integrada»: compila sin avisos, pasan sus 35 pruebas del panel, cada sección responde 200 y las seis fallas provocadas fallan donde deben. Lo corre un `dotnet run` dentro de la imagen del SDK, que no es el arranque desde cero: ese llega con U-N6.5 (en el complemento de Entorno), cuando el panel entra a los contenedores del caso. Se comprueba también con la prueba de identificación: frente a una pantalla del panel, el lector señala la barra, el menú, la miga, la cabecera y el rótulo, y dice qué pregunta responde cada uno (criterio de esta guía para esta unidad).

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): dónde corre el C# de la pantalla y qué es el circuito (T-N4.1.1, en la guía completa); los componentes Razor, con sus parámetros y eventos (T-N4.1.2, en la guía completa).
- HTML y CSS básicos: una etiqueta con sus atributos, una clase y una regla de CSS con su selector. Se dan por sabidos: ninguna unidad del temario los enseña.
- Para leer las pruebas: bUnit dibuja un componente sin navegador y le hace clic. Se aprende en T-N5.5.2 (en la guía 2) (guía 2); aquí alcanza con esa frase.

**Ejemplo base: EJ-N4.19 (AC, con `SALIDA.md`: compilación, pruebas, el panel corriendo, seis fallas provocadas y un recorrido en un navegador, corridos el 2026-12-09).** Atraviesa las tres secciones del capítulo. Cada una lo nombra por su id y muestra en su parte 4 los archivos que enseña.
- **Qué demuestra.** Lo que queda a la vista en todas las pantallas del panel y cómo se llega a cada sección, sin que ninguna pantalla escriba CSS: la barra superior con la marca, el menú horizontal y el menú de usuario, con el tema; el menú lateral de dos niveles, con el ítem activo calculado por la ruta y el cajón; la página en cuatro zonas; y una hoja mínima propia en tres archivos.
- **Precondiciones.** El SDK 10.0.403 (o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`), con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías; red para el primer restore. No pide base ni navegador. Es una copia del último paso de la cadena de código de la guía 1, EJ-N3.16 (cierre de [U-N3.1](#u-n3-1)), con el prefijo cambiado: las seis capas y sus pruebas vienen iguales, y sólo crecen el panel (`src/EJ-N4.19.Tramos.Panel`) y su proyecto de pruebas (`tests/EJ-N4.19.Tramos.Panel.Tests`). El panel sigue referenciando sólo `Contracts`, como en el esqueleto de punta a punta del incremento I1 (incrementos [en el marco de referencia]).
- **Resultado esperado.** El de la corrida del 2026-12-09: la solución compila con 0 avisos y 0 errores (en la del 2026-12-10, con 2 avisos `NU1903` de `Microsoft.Extensions.Validation` 10.0.13 en el proyecto de pruebas del panel: una vulnerabilidad publicada del paquete fijado en `Directory.Packages.props`, no un cambio de este ejemplo, y esta guía no cambia la versión fijada); pasan 109 pruebas sin base (45 del dominio, 10 de aplicación, 17 de infraestructura, 2 de la API y 35 del panel); el panel responde 200 en sus siete rutas y 404 en `/no-existe`; las seis fallas provocadas dan código de salida 1, cada una con la prueba que la ataja.
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.19-Cascaron-Panel/` del repositorio de guías, con `README.md` y `SALIDA.md`; revisión `aa7a889`.
- **Datos.** Los del conjunto de ejemplo de [`Caso-De-Estudio.md`](Caso-De-Estudio.md) §3.1, escritos a mano en `Datos/DatosDeEjemplo.cs`: dos zonas, tres rutas, los tramos `RN99990020` y `RN99990030` y un bacheo. Son ILUSTRATIVOS. El cascarón todavía no llama a la API, pero los tramos ya tienen la forma de `TramoResponse`, el contrato que publica (T-N3.1.5, en la guía completa).
- **En un navegador.** La imagen del SDK no trae navegador; el recorrido se hizo aparte, con Chromium (imagen `mcr.microsoft.com/playwright:v1.62.1-noble`), sobre el panel publicado (`SALIDA.md`, «En un navegador», con capturas en `capturas/`). Se comprobó el menú anclado a 992 px y el cajón a 991 px, el menú horizontal oculto desde 1024 px, el tema elegido después de una recarga y de la navegación mejorada, el foco visible al recorrer con Tab y el menú horizontal con el teclado. También se comprobó lo que pasa al seguir un enlace con la navegación mejorada: la barra cierra sus menús y el menú lateral mueve el ítem activo. La fuente oficial no lo garantiza: los manejadores de `LocationChanged` «are typically invoked», y pide que la lógica de la aplicación «not rely on invoking a location changing handler, as there's no guarantee of the handler executing» ([Microsoft Learn, *ASP.NET Core Blazor navigation*](https://learn.microsoft.com/en-us/aspnet/core/blazor/fundamentals/navigation?view=aspnetcore-10.0), «Enhanced navigation and form handling»); en la corrida, corrieron. La misma corrida mostró un defecto: el botón del cajón se veía también con el menú anclado, a 1280 y a 992 px, porque en `panel.css` la regla `.icon-btn` anulaba a `.topbar__menu { display: none; }`. En la corrida del 2026-12-10, con esa regla después de `.icon-btn`, el botón se oculta a 1280 y a 992 px y aparece a 991 px (T-N4.9.2, en la guía completa); esa corrida también cambió el modal de reconexión de la plantilla por el aviso de EJ-N4.4 y lo vio aparecer con el servidor congelado (`SALIDA.md`, «Corrida del 2026-12-10», bloque 9). Quedan SIN VERIFICAR el parpadeo del tema, que no se filmó, y lo que anuncia un lector de pantalla.

Así se reparte el trabajo entre los archivos del panel:

```mermaid
flowchart TB
  App["App.razor<br/>el documento: tema.js y las hojas en el head"] --> R["Routes.razor<br/>(de la plantilla)"]
  R --> L["MainLayout.razor<br/>estático"]
  L --> N["Navegacion.razor<br/>@rendermode InteractiveServer<br/>barra superior y menú lateral"]
  L --> W["main class=wrap<br/>@Body: la página"]
  W --> P["cada página, estática<br/>miga · cabecera · rótulo · contenido"]
  M["MapaDeNavegacion.cs<br/>grupos, secciones y rótulos"] --> N
  M --> H["Home.razor"]
  T["tokens.css · marca.css · panel.css"] -.-> N
  T -.-> P
```

**Temas.** T-N4.9.1 Barra superior, menú horizontal, menú de usuario y tema (en la guía completa) · T-N4.9.2 Menú lateral: niveles, ítem activo y cajón (en la guía completa) · T-N4.9.3 Patrón de página (en la guía completa)

<a id="u-n3-3"></a>
## U-N3.3 Autenticación

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial · el token Bearer (JWT) de la API, sin fuente en el Plan

**Qué es.** Al terminar [U-N3.2](#u-n3-2), la API del tramo pide una credencial en cada operación, pero el token con que se la prueba lo firma la propia prueba; y el panel de [U-N4.9](#u-n4-9) muestra un «Usuario de ejemplo» que nadie eligió. Nadie ingresa de verdad. Esta unidad resuelve las dos cosas con una sola pieza: la persona escribe su usuario y su clave en el panel, el sistema de identidad de la plataforma la reconoce y, desde ahí, cada pedido lleva una credencial con la que la API sabe quién llama. Distingue además las dos respuestas de rechazo, 401 («no sé quién sos») y 403 («sé quién sos, y no podés»). Qué puede hacer cada nivel, la otra mitad del 403, es de [U-N3.4](#u-n3-4).

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), que construye el ingreso del esqueleto. Toca las porciones del tramo (E1) y del bacheo (E2), porque las dos operaciones piden ahora una persona identificada, en el panel web Blazor Interactive Server (C2). E1 a E7 son los escenarios del caso y C1 a C5 sus contextos, definidos en el marco de referencia (escenarios, contextos); C1, por ejemplo, es el método: tradicional o SDD.

**Qué deja.** Configurar el ingreso del panel con la cuenta guardada por el sistema de identidad, y demostrar, con la API y con el panel corriendo, que una consulta sin credencial responde 401 y la misma consulta con la cookie del ingreso responde 200. Se comprueba como pide esta unidad, con el 401 y el 200 mostrados ante un compañero, que es el punto 1 de la definición de terminado del Plan de Trabajo de la PPS: «criterios de aceptación demostrados ante un compañero»; aquí, con las pruebas del ingreso de EJ-N3.9 en verde y el recorrido de punta a punta del paso 7 de su `SALIDA.md` repetido ante otra persona.

**Qué hay que saber antes.**
- [U-N3.1](#u-n3-1) (guía 1, la API del tramo): la API que aquí se protege.
- [U-N3.2](#u-n3-2) (guía 1, el contrato): la política de respaldo, el requisito de seguridad en el documento y el token de prueba; aquí el documento cambia el esquema que declara.
- [U-N4.1](#u-n4-1) y [U-N4.9](#u-n4-9) (guía 1, la página Interactive Server y el cascarón del panel): el panel al que se ingresa.
- [U-N1.10](#u-n1-10) (guía 1, `Program.cs` y el pipeline): aquí se suman servicios y dos piezas del pipeline, `UseAuthentication` y `UseAuthorization`.
- [U-N2.3](#u-n2-3) (guía 1, las migraciones): las cuentas llegan a la base con una migración propia.
- **Prerrequisito invertido.** La matriz nivel × operación se da hecha en `Caso-De-Estudio.md` §6; esta unidad usa sólo su columna «Sin identificar» (401). Se aprende a convertir en políticas en [U-N3.4](#u-n3-4).

**Ejemplo base: EJ-N3.9 (AC, construido).** Atraviesa las tres secciones; cada una lo nombra y usa una parte.
- **Qué demuestra:** cómo sabe la API quién llama y cómo ingresa la persona al panel. Sin cookie, la API responde 401 y el panel manda a la página de ingreso; la API verifica la clave con ASP.NET Core Identity y emite una cookie de sesión; el panel la lee con las mismas claves y se la reenvía a la API en cada pedido; con la cookie, la misma consulta da 200.
- **Precondiciones:** la carpeta de EJ-N3.16 (T-N3.1.5, en la guía completa) con el panel de EJ-N4.19 ([U-N4.9](#u-n4-9)), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base y el recorrido de punta a punta, `postgis/postgis:18-3.7`. Las cuentas y sus claves se inventan en cada corrida: ILUSTRATIVAS.
- **Qué suma:** las cuentas (`CuentasDbContext`, en el esquema `identidad`, con su migración `Cuentas`); Identity, la cookie de sesión y el anillo de claves compartido en la API; el ingreso, la sesión y la salida como endpoints de la API; el primer administrador; la cookie como esquema de seguridad del documento OpenAPI; en el panel, la misma cookie, la página de ingreso, el reenvío de la cookie y el usuario de la sesión en el menú.
- **Paquetes:** `Microsoft.AspNetCore.Identity.EntityFrameworkCore` 10.0.12, la versión de EF Core del repositorio (la [10.0.16](https://www.nuget.org/packages/Microsoft.AspNetCore.Identity.EntityFrameworkCore/10.0.16), vigente en nuget.org el 2026-12-09, pide EF Core Relational 10.0.16 entre sus dependencias, y el repositorio fija 10.0.12); `Microsoft.AspNetCore.OpenApi` 10.0.16, como en EJ-N3.6. La cookie, Data Protection y `SignInManager` vienen con el framework (`Directory.Packages.props` de la raíz del repositorio de guías).
- **Resultado esperado, medido:** 122 pruebas en verde sin base (y 49 ignoradas, las de base) y 171 con base; dos fallas provocadas (la API sin el evento del 401, y el panel con otro directorio de claves).
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.9-Ingreso-Panel/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `aa7a889`.

**Temas.** T-N3.3.1 Autenticación frente a autorización (en la guía completa) · T-N3.3.2 Cookie y token Bearer (en la guía completa) · T-N3.3.3 Sistema de identidad de la plataforma (en la guía completa)

<a id="u-n3-4"></a>
## U-N3.4 Autorización por niveles

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (los niveles 1 y 2, «comprobados en el servidor») · complementario (las cuentas de técnico y de consulta en la base, que son de T-N2.2.2 [en la guía completa]) · opcional (la autorización por recurso, T-N3.4.4 [en la guía completa]) · niveles 3 y 4, sin marca PPS

**Qué es.** Al terminar [U-N3.3](#u-n3-3), la API del tramo sabe quién llama: sin cookie responde 401 y con la cookie del ingreso responde 200. Pero a cualquier persona identificada le deja hacer todo, y el caso de estudio pide otra cosa: quien consulta «ve todo y no modifica, ni por panel ni por API» (Plan de Trabajo de la PPS y `Caso-De-Estudio.md`, HC-7). Esta unidad convierte los niveles del organismo en reglas que el servidor comprueba en cada pedido, con la respuesta 403 («sé quién sos, y tu nivel no alcanza») y con una red para el endpoint que alguien se olvida de marcar. También muestra la pregunta que el nivel no responde, «¿este registro en particular?», y dice qué pasa si el panel no pasa por la API.

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), cuyo compromiso dice «Niveles 1 y 2 comprobados en el servidor». Toca el alta y la consulta del tramo (E1), que ahora dependen del nivel de la cuenta, y las del bacheo (E2), que usan las mismas políticas cuando se publique su endpoint. Los usuarios del caso son los del marco de referencia (`Marco-De-Referencia.md`, sección 4, «Actores»): consulta (nivel 1), carga (nivel 2) y el administrador del primer arranque (nivel 4). E1 a E7 son los escenarios del caso y C1 a C5 sus contextos, definidos en el marco de referencia (escenarios, contextos); C1, por ejemplo, es el método: tradicional o SDD.

**Qué deja.** Escribir la matriz nivel × operación de una API, convertir cada columna en una política del servidor y probar cada celda con su respuesta: 200 (o 201) donde el nivel alcanza, y un 403 en cada fila que escribe. Se comprueba con la evaluación que pide el temario para esta unidad, la matriz con su 200 y su 403, y con el punto 1 de la definición de terminado del Plan de Trabajo de la PPS, «criterios de aceptación demostrados ante un compañero»: aquí, los criterios 1 y 4 de HC-7 y el 2 en la parte del tramo (la del bacheo, cuando se publique su endpoint), con las pruebas de la matriz de EJ-N3.11 en verde y el recorrido del paso 10 de su `SALIDA.md` repetido ante otra persona. El criterio 3 de HC-7 (el nivel 1 recibe en el panel la misma negativa) no se mide en este capítulo: el panel de esta cadena todavía no tiene alta, y lo prueba EJ-N4.12, en [U-N4.5](#u-n4-5).

**Qué hay que saber antes.**
- [U-N3.3](#u-n3-3) (guía 1, la autenticación): la cookie de sesión, `ClaimsPrincipal`, el 401 y los dos eventos de la cookie que cambian la redirección por un código. Aquí se usa el otro evento, el del 403.
- [U-N3.1](#u-n3-1) (guía 1, la API del tramo): el controlador y el 422 del caso de uso.
- [U-N3.2](#u-n3-2) (guía 1, el contrato): la red que pide sesión en todo lo no marcado y los *transformers* del documento OpenAPI; aquí la red recibe su nombre de .NET y el documento suma el 403.
- [U-N1.10](#u-n1-10) (guía 1, `Program.cs` y el pipeline): las dos mitades de `Program.cs` y el orden de las piezas del pipeline. El tercer caso de EJ-N1.22 se estudia aquí, en T-N3.4.1 (en la guía completa).
- La matriz nivel × operación se da hecha en `Caso-De-Estudio.md` §6: esta unidad enseña a leerla, a escribirla y a convertirla en políticas. Las historias (HC-2, HC-5, HC-7) se dan hechas en `Caso-De-Estudio.md` §3; se aprenden a escribir en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Ejemplo base: EJ-N3.11 (AC, construido).** Atraviesa T-N3.4.1 (en la guía completa) a T-N3.4.3 (en la guía completa); cada una lo nombra y usa una parte.
- **Qué demuestra:** cómo la matriz del caso se vuelve algo que el servidor comprueba. Cada cuenta tiene un nivel, guardado como rol del sistema de identidad, y el rol viaja en la cookie. La API define dos políticas, una por columna de la matriz: `Lectura` (niveles 1, 2 y 4) y `AltaYModificacion` (niveles 2 y 4). Una cuenta de nivel 1 lee (200) y, si intenta un alta, recibe 403; una de nivel 2 da de alta (201); sin cookie, 401. La política de respaldo hace que un endpoint que nadie marcó pida sesión igual.
- **Precondiciones:** la carpeta de EJ-N3.9 ([U-N3.3](#u-n3-3)), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base y el recorrido de punta a punta, `postgis/postgis:18-3.7` (su digest no se midió en esta corrida: SIN VERIFICAR). Las cuentas de las pruebas y sus claves se inventan en cada corrida: ILUSTRATIVAS.
- **Qué suma a EJ-N3.9:** los niveles y las dos políticas (`Niveles.cs`, en `Contracts`); los roles en Identity, la política de respaldo y las dos políticas (`Program.cs`); las marcas en el controlador; la creación de los roles y de una cuenta con su nivel; el nivel 4 en el primer arranque; dos cuentas de ejemplo sólo en desarrollo; el 403 en el documento OpenAPI; las pruebas de la matriz y del seguro por defecto.
- **Paquetes y migraciones:** ninguno nuevo. Los roles, las políticas e `IAuthorizationService` vienen con el framework y con `Microsoft.AspNetCore.Identity.EntityFrameworkCore` 10.0.12, que ya estaba; las tablas de roles (`AspNetRoles`, `AspNetUserRoles`) ya venían en la migración `Cuentas` de EJ-N3.9, y el paso 2 de su `SALIDA.md` comprueba que no hay cambios sin migrar.
- **Resultado esperado, medido:** 126 pruebas en verde sin base (y 65 ignoradas, las de base) y 191 con base; tres fallas provocadas en rojo (el alta sin su política de nivel, sin política de respaldo, y la autorización antes que la autenticación); el recorrido con `curl` con una cuenta de cada nivel.
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.11-Politicas-Por-Nivel/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `aa7a889`.

**Temas.** T-N3.4.1 `[Authorize]`, roles y políticas (en la guía completa) · T-N3.4.2 Seguro por defecto (en la guía completa) · T-N3.4.3 Niveles como políticas (en la guía completa) · T-N3.4.4 Autorización por recurso (en la guía completa) · T-N3.4.5 La misma política en el panel (en la guía completa)

<a id="u-n3-5"></a>
## U-N3.5 Secretos y configuración

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (la cadena de conexión: «Contraseñas fuera del repo») · la clave de firma del token Bearer y su clase de opciones, sin fuente en el Plan

**Qué es.** Desde [U-N3.3](#u-n3-3), la API del caso necesita para arrancar valores que no pueden estar en el repositorio: la contraseña de la base, que viaja dentro de la cadena de conexión; la clave del primer administrador; y las claves con que se cifra la cookie de la sesión. Hasta ahora llegaban como variables de entorno que alguien escribía a mano en cada corrida. Esta unidad decide cuáles de esos valores son secretos, dónde viven en la computadora de desarrollo y dónde fuera de ella, cómo los lee el código sin saber de dónde vienen y cómo se comprueba que un clon del repositorio no trae ninguno. La clave de firma de un token, la otra forma de la credencial (T-N3.3.2, en la guía completa), entra como contraste, sin fuente en el Plan.

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), que configura la API del esqueleto. Sirve a las porciones del tramo (E1) y del bacheo (E2), que corren sobre la misma API; a la cuenta propia del técnico (E3), cuya contraseña es otro secreto; y a la demostración en otra computadora (E4), donde el clon llega sin secretos. Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia (escenarios y contextos).

**Qué deja.** Sacar del repositorio los secretos de la API del caso, guardarlos en Secret Manager en desarrollo y pasarlos por variables de entorno fuera de él, leer la cadena de conexión con una clase de opciones validada al arrancar, y demostrar con la API corriendo que en «otra computadora» no arranca hasta que le llega la cadena, y entonces sí. Se comprueba con un clon limpio sin secretos que arranca con los valores del entorno, que es el punto 4 de la definición de terminado del Plan de Trabajo de la PPS: «revisada (…), integrada, y el sistema levanta desde cero». Aquí, con las dos pruebas de los secretos de EJ-N3.14 en verde y los pasos 7.4 y 7.5 de su `SALIDA.md` repetidos ante un compañero (sus órdenes, en T-N3.5.2, parte 4 [en la guía completa]).

**Qué hay que saber antes.**
- T-N1.10.6 (en la guía completa) (guía 1, configuración y opciones): de dónde saca el arranque sus valores, en qué orden de prioridad y qué es el entorno (`Development`, `Production`). Esta unidad parte de ahí.
- [U-N1.3](#u-n1-3) (guía 1, ciclos de vida): las opciones se registran en el contenedor como cualquier servicio.
- [U-N3.3](#u-n3-3) (guía 1, autenticación): la API, las cuentas y la cookie de EJ-N3.9, de la que este ejemplo es copia; y el anillo de claves de la sesión.
- T-N3.2.4 (en la guía completa) (guía 1, el token de prueba): la clave de firma que usa el token de EJ-N3.6.
- T-N6.1.3 (en el complemento de Entorno) (complemento de Entorno, secretos y `.gitignore`): qué no entra al repositorio, qué es una variable de entorno y por qué una clave que entró queda en la historia. Esta unidad no lo repite.

**Ejemplo base: EJ-N3.14 (AC, construido).** Atraviesa las tres secciones; cada una lo nombra y usa una parte.
- **Qué demuestra:** dónde viven la contraseña de la base y la clave del primer administrador para que no queden en el repositorio. En desarrollo, en Secret Manager, fuera de la carpeta del proyecto; en un contenedor o en otra computadora, en variables de entorno. El código no sabe de dónde vienen. Si la cadena de conexión no llegó por ningún lado, la API no arranca y el mensaje dice dónde va (medido sin la clave del primer administrador en la configuración; con ella y sin la cadena, ver T-N3.5.3 [en la guía completa], parte 4). Una prueba revisa que ningún archivo de configuración versionado tenga un secreto.
- **Precondiciones:** la carpeta de EJ-N3.9 ([U-N3.3](#u-n3-3)), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base y los pasos 7.2 a 7.5, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, leído con `docker image inspect` el 2026-12-09). Las claves de la corrida se inventaron antes de empezar (la de la base, con `openssl rand`) y se guardaron fuera del repositorio: no aparecen en ninguna captura.
- **Qué suma:** el `UserSecretsId` de la API; la cadena de conexión como clase de opciones (`OpcionesDeLaBase`), validada al arrancar; dos pruebas, una que comprueba que sin la cadena la API no arranca y otra que revisa los `appsettings*.json` de `src/`; y una fábrica de la API para las pruebas que no abren la base. El panel no cambia.
- **Paquetes:** ninguno nuevo. Microsoft Learn ubica la validación en un paquete propio: «The `ValidateDataAnnotations` extension method is defined in the Microsoft.Extensions.Options.DataAnnotations NuGet package» ([Microsoft Learn, *Options pattern - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/options), actualizada el 2026-12-02; en adelante, *Options pattern*). En la API de EJ-N3.14 no hubo que agregarlo: la compilación no pidió ningún paquete (`SALIDA.md`, «Qué se corrió»). Que ese paquete, Secret Manager y las opciones lleguen con el marco de ASP.NET Core que ya usa la API es la lectura de esa medida, no una cita: SIN VERIFICAR.
- **Resultado esperado, medido:** 124 pruebas en verde sin base y 173 con base; tres fallas provocadas: una cadena de conexión en `appsettings.Development.json` (la prueba se pone en rojo y nombra la clave), la misma API fuera de desarrollo y la misma API en «otra computadora» (en las dos, no arranca y dice dónde va la cadena; en ninguna de las dos llegó la clave del primer administrador). Repetidas en la misma máquina después de guardar los secretos (paso 7.1), 3 de las 5 pruebas sin base de la API quedan en rojo (T-N3.5.3 [en la guía completa], parte 4).
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `aa7a889`.

**Temas.** T-N3.5.1 Qué es un secreto (en la guía completa) · T-N3.5.2 Variables de entorno y Secret Manager (en la guía completa) · T-N3.5.3 Opciones tipadas (en la guía completa)

<a id="u-n3-6"></a>
## U-N3.6 Identidad en la trazabilidad

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (el compromiso del Plan de Trabajo de la PPS pide, para el perfil C, «fecha y autor por la aplicación en tramo y bacheo, con prueba contra la suplantación», y su definición de terminado, «fecha y autor en toda escritura»)

**Qué es.** Al terminar [U-N2.5](#u-n2-5), cada tramo guarda quién lo dio de alta y quién lo cambió por última vez, y cuándo; y al terminar [U-N3.4](#u-n3-4), la API sabe quién llama y qué puede hacer. Falta unir las dos cosas: que el nombre que queda en la fila sea el de la persona que inició la sesión y no uno que alguien escribió en el pedido. El caso de estudio lo pide en su historia HC-8: «sin que nadie pueda registrar a nombre de otro» (`Caso-De-Estudio.md` §3.2). Esta unidad enseña de dónde sale el autor en la API, cómo se prueba que un autor falso en el cuerpo no cuenta y por qué la cuenta con que la aplicación entra a la base no es ese autor.

**Para quién.** El practicante del perfil C del Plan (acceso y trazabilidad), cuyo compromiso incluye esta prueba, y cualquiera que escriba un endpoint que guarde datos. Toca el alta del tramo (escenario E1) y la del bacheo (E2), y en ampliación la edición desde QGIS (E3). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia (escenarios y contextos); los usuarios del caso, consulta (nivel 1) y carga (nivel 2), en sus actores (en el marco de referencia).

**Qué deja.** Tomar el autor de una escritura de la identidad autenticada del pedido, sin que el contrato ni el caso de uso tengan un campo para él, y demostrarlo con una prueba que manda un autor falso en el cuerpo y lee la fila en la base. Se comprueba con la evaluación que pide el temario para esta unidad, «autor falso en el cuerpo», que es la prueba `El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo` de EJ-N3.15 en verde y su falla provocada en rojo, y con el punto 5 de la definición de terminado del Plan de Trabajo de la PPS: «fecha y autor en toda escritura». De HC-8 se comprueban aquí los dos primeros criterios (el autor del alta y el autor del cuerpo que no cuenta); el tercero (ver con sesión la última modificación) y el cuarto (el bacheo) piden una modificación y un alta del bacheo con identidad, que la subcadena de identidad de esta guía (EJ-N3.9 → EJ-N3.15) todavía no tiene. El alta del bacheo existe en la guía, sin identidad: EJ-N4.11, en [U-N4.3](#u-n4-3). Esos dos criterios quedan sin medir.

**Qué hay que saber antes.**
- [U-N3.3](#u-n3-3) (guía 1, la autenticación): la cookie de sesión, que la API cifra y que lleva la identidad adentro, y los *claims*. Aquí se lee el nombre de esa identidad.
- [U-N3.4](#u-n3-4) (guía 1, la autorización por niveles): las políticas `Lectura` y `AltaYModificacion` y las cuentas `operador` (nivel 2) y `consulta` (nivel 1) de las pruebas. EJ-N3.15 es una copia de su ejemplo, EJ-N3.11.
- [U-N2.5](#u-n2-5) (guía 1, la trazabilidad): las cuatro columnas de fecha y autor, el disparador de la base, el puerto `IAutorActual`, el interceptor `AutorInterceptor` y `SinAutor`. Aquí se usan sin cambios; sus archivos completos están en T-N2.5.1 (en la guía completa).
- T-N2.2.2 (en la guía completa) (guía 1, las cuentas de base por vía): es la dueña de la pregunta de T-N3.6.2 (en la guía completa).
- La historia HC-8 y la matriz nivel × operación se dan hechas en `Caso-De-Estudio.md` (§3.2 y §6); escribir historias se aprende en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Ejemplo base: EJ-N3.15 (AC, construido), el autor sin suplantación.** Atraviesa el capítulo: T-N3.6.1 (en la guía completa) usa su API y sus pruebas, y T-N3.6.2 (en la guía completa) su migración y la cuenta con que la aplicación entra a la base.
- **Qué demuestra:** que el autor de cada alta es el nombre de cuenta de la persona de la sesión, aunque el cuerpo del pedido traiga otro; que dos cuentas de carga firman cada una con su nombre; que sin una persona autenticada no hay autor y no se escribe; y que la cuenta con que la aplicación se conecta a la base es otra identidad, que no es el autor.
- **Precondiciones:** la carpeta de EJ-N3.11 ([U-N3.4](#u-n3-4)), de la que es copia (no de EJ-N3.14: por eso la cadena de conexión llega por variable de entorno y no por Secret Manager, [U-N3.5](#u-n3-5)), y las columnas de fecha y autor de EJ-N2.11 ([U-N2.5](#u-n2-5)), sin la baja lógica. El SDK de .NET 10 (la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, que es el SDK de `global.json`), la herramienta local `dotnet-ef` del manifiesto de la raíz y una base `postgis/postgis:18-3.7` (PostgreSQL 18.7). Los nombres de las cuentas de las pruebas y el autor de la siembra son fijos e ILUSTRATIVOS; las claves se generan en cada corrida.
- **Qué suma a EJ-N3.11:** el puerto, el interceptor, `SinAutor`, las columnas y la migración `Trazabilidad` de EJ-N2.11; el adaptador `AutorDeLaSesion` en la WebAPI y su registro en `Program.cs`; las pruebas del autor; y una siembra de prueba que firma con su propio autor. Ningún paquete nuevo: `IHttpContextAccessor` y `ClaimsPrincipal` vienen con el framework.
- **Resultado esperado, medido:** 130 pruebas en verde sin base (y 67 ignoradas, las de base) y 197 con base; dos fallas provocadas en rojo (la API que acepta el autor del cuerpo, y la API que no registra de dónde sale el autor).
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09, con el SDK 10.0.403 y `postgis/postgis:18-3.7`, digests en la `SALIDA.md`), en la revisión `aa7a889`.

```mermaid
flowchart LR
  I[Ingreso<br/>usuario y clave] -->|la API emite la cookie<br/>con el nombre adentro| C[Cookie cifrada<br/>en el navegador]
  C -->|cada pedido| U[HttpContext.User<br/>ClaimsPrincipal autenticado]
  B[Cuerpo del alta<br/>con un autor falso] -->|el contrato no tiene<br/>campo de autor| X[Se ignora]
  U --> A[AutorDeLaSesion<br/>adaptador de IAutorActual]
  A --> N[AutorInterceptor<br/>antes de SaveChanges]
  N -->|cuenta de la base<br/>rol tramos_aplicacion| T[(Tramos<br/>el disparador deja el autor<br/>y pone la fecha)]
```

El nombre del autor sólo entra por la flecha de arriba, la de la cookie, que quien llama no puede escribir; la flecha del cuerpo no llega a ninguna parte. La última flecha muestra la otra identidad del capítulo: la cuenta con que la aplicación entra a la base, que es una sola para todas las personas (T-N3.6.2, en la guía completa).

**Temas.** T-N3.6.1 Autor desde `ClaimsPrincipal` (en la guía completa) · T-N3.6.2 Cuentas separadas (en la guía completa)

<a id="u-n3-7"></a>
## U-N3.7 Lo que no hace falta todavía

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: opcional · Escenarios: sin escenario propio · Ejemplos: ninguno

**Qué es.** Al terminar [U-N3.3](#u-n3-3) y [U-N3.4](#u-n3-4), la persona ingresa al panel, la API sabe quién llama y cada nivel hace sólo lo que le toca. Mientras se construye eso van a aparecer otros nombres: OAuth 2.0, OpenID Connect, API key, servidor de autenticación, servicio a servicio, mTLS, BFF y la autenticación en una app de teléfono. Esta unidad no enseña a construir ninguno. Es una tabla para reconocerlos: qué problema resuelve cada uno, con qué pieza de esta guía se confunde y qué tendría que pedir el Plan para que hiciera falta.

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), que ya leyó [U-N3.3](#u-n3-3) y [U-N3.4](#u-n3-4) y quiere ubicar esos nombres cuando los encuentra en la documentación de ASP.NET Core, en un tutorial o en otro proyecto. Es de lectura opcional: el compromiso de 60 h del Plan de Trabajo de la PPS no nombra ninguno de estos mecanismos y ninguna unidad de la guía la tiene como prerrequisito. No tiene escenario propio: ninguno de los escenarios E1 a E7 del marco de referencia (escenarios) usa estos mecanismos, y E5, la carga sin señal, entra por la guía 7 (la fila de MAUI).

**Qué deja.** Completar, para los ocho mecanismos, la tabla «qué problema resuelve / por qué aquí no», con la frase del Plan que haría falta para pedir cada uno, y ubicar en ella un emisor de tokens que corre en otro programa que la API. No tiene evaluación en el compromiso de la PPS: el lector se comprueba solo con las preguntas guía del final.

**Qué hay que saber antes.**
- [U-N3.3](#u-n3-3) (guía 1, «Autenticación»), sobre todo T-N3.3.1 (en la guía completa), autenticación frente a autorización, y T-N3.3.2 (en la guía completa), cookie y token Bearer.
- [U-N3.4](#u-n3-4) (guía 1, «Autorización por niveles»): los niveles 1 y 2 como políticas que decide el servidor.
- [U-N3.6](#u-n3-6) (guía 1, «Identidad en la trazabilidad»): el autor sale de la identidad, no del cuerpo del pedido.
- T-N3.2.4 (en la guía completa) (guía 1, «Esquema Bearer en Scalar»): el token de prueba de la API.

**Temas.** Ninguno: la unidad es una sola tabla de reconocimiento, sin secciones (el temario no le asigna temas).

**El criterio que ordena la tabla**

El Plan de Trabajo de la PPS pide, para la seguridad, dos cosas: que los usuarios del panel ingresen «con el sistema de identidad de la plataforma» y que la autorización se haga «en el servidor»; y el compromiso de 60 h entrega «niveles 1 y 2 y fecha y autor desde la aplicación». Con eso alcanza para el caso: una aplicación (el panel y su API), dos niveles, y un autor que sale de la identidad de quien ingresó (`Caso-De-Estudio.md` §3.2, HC-7 y HC-8). Criterio de esta guía: un mecanismo de seguridad entra cuando el Plan plantea el problema que ese mecanismo resuelve. Por eso cada fila de la tabla termina con la frase que el Plan tendría que decir para pedirlo; si esa frase no está, el mecanismo sólo agrega piezas que hay que configurar, desplegar y probar.

Las palabras que usa la tabla, en una frase cada una:
- **Credencial:** lo que quien llama presenta para probar quién es: una contraseña, una cookie, un token, una clave o un certificado.
- **Token de acceso:** una credencial con vencimiento que un emisor entrega y que una API acepta sin volver a pedir la contraseña.
- **Emisor de tokens** (en OAuth, *authorization server*, servidor de autorización): el programa que comprueba quién es la persona o la aplicación y entrega los tokens.
- **Servidor de recursos** (*resource server*): la API que guarda los datos protegidos y acepta tokens; en el caso, la API del tramo.
- **Cliente:** el programa que llama a la API; en el caso, el panel.
- **Proveedor de identidad:** un servicio, propio o de otra organización, que guarda las cuentas y hace el ingreso por todas las aplicaciones que confían en él.
- **Ingreso único** (*single sign-on*, SSO): ingresar una vez y entrar a varias aplicaciones con la misma cuenta.
- **Certificado:** un archivo firmado que asocia una clave con un nombre; TLS, la capa que cifra HTTPS, lo usa para que una parte pruebe quién es.
- **Delegar:** dejar que un programa actúe en nombre de una persona sin darle la contraseña de esa persona.
- **MAUI** (.NET MAUI): el marco de .NET para escribir una app que se instala en el teléfono; lo enseña la guía 7.
- **ADR** (registro de decisión de arquitectura): un documento corto con una decisión, el problema que la pidió y la alternativa descartada (T-N1.7.2, en la guía completa).

**El caso hoy, y dónde entraría cada mecanismo**

Las flechas llenas son lo que el caso construye; las punteadas, dónde aparecería cada mecanismo si el Plan lo pidiera.

```mermaid
flowchart LR
    N[Navegador] -- "cookie del ingreso" --> P["Panel<br/>Blazor Interactive Server"]
    P -- "la identidad de quien ingresó (U-N3.3)" --> A[API del tramo]
    A --> B[("PostgreSQL con PostGIS")]
    Q[QGIS] -- "cuenta propia de la base" --> B
    C["Celular, etapa 5<br/>(app en MAUI)"] -. "pide el token (OAuth 2.0)" .-> E["Emisor de tokens"]
    C -. "token de acceso" .-> A
    S["Otro sistema"] -. "API key, Client Credentials o mTLS" .-> A
    I["Proveedor de identidad externo"] -. "OpenID Connect" .-> P
    W["Panel que corre en el navegador"] -. "cookie de sesión" .-> F["BFF"]
    F -. "token de acceso" .-> A
```

En el caso, el panel pasa por la API: la misma negativa que recibe un usuario de nivel 1 llamando a la API la recibe en el panel (`Caso-De-Estudio.md` §3.2, HC-7). El técnico QGIS no usa la API: trabaja contra la base con su cuenta (`Caso-De-Estudio.md` §6, «Lo que la matriz no cubre»).

**La tabla de reconocimiento**

| Mecanismo | Qué problema resuelve | Qué no es (el vecino de esta guía) | Frase del Plan que haría falta | Por qué en el caso todavía no |
| --- | --- | --- | --- | --- |
| **OAuth 2.0** | Que una aplicación de terceros obtenga un acceso limitado a un servicio HTTP en nombre de una persona, sin recibir su contraseña: «enables a third-party application to obtain limited access to an HTTP service» (RFC 6749, «Abstract»). La guía de organización y estilo de API REST de Lab-Documentos, en su tema «Autenticación y autorización» (`TAUTH` en las fuentes), lo resume así: no es «un mecanismo de autenticación sino un marco de delegación de autorización» (`TAUTH`) | No es el ingreso del panel con usuario y contraseña ([U-N3.3](#u-n3-3)) ni los niveles de [U-N3.4](#u-n3-4): allí el servidor decide qué puede hacer una identidad propia; OAuth reparte el permiso de actuar en nombre de otro. Tampoco es «usar un token Bearer»: Bearer es la forma de mandar un token en la cabecera (RFC 6750, según `TAUTH`, L70), y el token de prueba de T-N3.2.4 (en la guía completa) no sale de ningún flujo OAuth | Criterio de esta guía: «una aplicación de otra organización consulta o carga tramos en nombre de un usuario del organismo» | El Plan sólo nombra al panel y a la API, con usuarios del sistema de identidad de la plataforma. No hay una aplicación de terceros que necesite actuar en nombre de nadie |
| **OpenID Connect** (OIDC) | Que una aplicación acepte un ingreso que hizo otro servicio, a menudo de otra organización, y sepa así quién es la persona: es «a simple identity layer on top of the OAuth 2.0 protocol» que permite a los clientes «verify the identity of the End-User based on the authentication performed by an Authorization Server» (OpenID Connect Core 1.0, «Abstract») | No es OAuth 2.0 a secas: OAuth entrega un permiso para la API; OIDC agrega quién es la persona. No es el sistema de identidad de T-N3.3.3 (en la guía completa): en esta guía las cuentas se guardan dentro de la propia aplicación (criterio de esta guía; qué sistema concreto usa está SIN VERIFICAR y lo trata T-N3.3.3 [en la guía completa]) | Criterio de esta guía: «los usuarios ingresan con la cuenta que ya tienen en el organismo, la misma de sus otros sistemas» (ingreso único) | El Plan no lo pide: los usuarios del panel ingresan «con el sistema de identidad de la plataforma», sin una cuenta de otra organización, y hay una sola aplicación. El nivel 4 se crea en el primer arranque, por datos iniciales (`Caso-De-Estudio.md` §6) |
| **API key** | Que una aplicación se identifique con una cadena que el servidor le entregó: «Identifica a la **aplicación** llamante, no al usuario final» (`TAUTH`). Esa guía la recomienda «solo para acceso de servicio a servicio con permisos gruesos, con rotación prevista desde el diseño» (`TAUTH`) | No es la contraseña de una persona ni reemplaza el nivel: con una clave por aplicación, todas las altas llevarían el mismo autor, y HC-8 pide el nombre de cuenta de quien cargó ([U-N3.6](#u-n3-6)) | Criterio de esta guía: «otro sistema del organismo lee los tramos por la API», con permisos de lectura y sin persona detrás | En el compromiso no hay integraciones. QGIS, que es el otro programa que toca los datos, va contra la base con su cuenta y no por la API (`Caso-De-Estudio.md` §6) |
| **Servidor de autenticación independiente** | Sacar la emisión de tokens a un servicio propio, aparte de la aplicación, para que varias aplicaciones de la misma organización confíen en las mismas cuentas: es una decisión de despliegue propia, no un ingreso que hace otro. OAuth lo prevé: «The authorization server may be the same server as the resource server or a separate entity» (RFC 6749, §1.1) | No es separar el código en proyectos: en esta guía el ingreso vive dentro de la aplicación (criterio de esta guía; ver T-N3.3.3 [en la guía completa]). Tampoco es OpenID Connect: aquí las cuentas siguen siendo del organismo, y el servicio lo levanta y lo opera el mismo equipo. Y no basta con poner el emisor en otro programa para tener un proveedor de identidad: ver «Un emisor de tokens en otro programa», más abajo | Criterio de esta guía: «el organismo levanta su propio servicio de cuentas, aparte del panel, para el panel y otras aplicaciones suyas» | Hay una sola aplicación. Un servicio más es una pieza más que levantar desde cero en otra computadora (E4, HC-9) y que tiene que estar en pie para que alguien pueda ingresar (criterio de esta guía) |
| **Servicio a servicio** (Client Credentials) | Que un programa sin persona detrás pida un token con sus propias credenciales, para recursos que le pertenecen: «using only its client credentials […] when the client is requesting access to the protected resources under its control» (RFC 6749, §4.4). «Client Credentials elimina al usuario del cuadro» (`TAUTH`) | No es el panel llamando a la API: el panel llama en nombre de la persona que ingresó. Si el panel usara una credencial propia de servicio, la API vería siempre al panel, y el nivel y el autor de cada pedido se perderían (HC-7 y HC-8) | Criterio de esta guía: «un proceso automático importa o exporta tramos todas las noches» | En el compromiso, toda escritura tiene una persona detrás, con su nivel y su nombre como autor (HC-7, HC-8); el Plan no prevé procesos sin persona |
| **mTLS** (TLS mutuo) | Que el servidor también compruebe el certificado del cliente, y así la identidad quede probada antes de que exista el pedido HTTP: «además de que el cliente verifique el certificado del servidor, el servidor verifica el del cliente» (`TAUTH`) | No es el HTTPS común, en el que sólo el servidor muestra su certificado. Tampoco identifica a una persona: identifica a un programa o a una máquina | Criterio de esta guía: «la contraparte exige certificados», o pocos servicios conocidos que se hablan entre sí. `TAUTH` (L115) lo ubica allí: «con un número acotado de servicios» y «cuando la contraparte lo exige» | No hay contraparte externa. El costo es operativo y «no es menor: emisión, distribución, rotación y revocación de certificados para cada cliente» (`TAUTH`) |
| **BFF** (*Backend for Frontend*) | Que una aplicación que corre en el navegador no guarde tokens: un componente del servidor se encarga de OAuth y de las llamadas a la API, y el navegador sólo lleva una cookie de sesión. La aplicación «relies on a backend component to handle all OAuth responsibilities and API interactions» (RFC 10017, §6.1) | No es, sin más, el «BFF» de diseño de APIs, que la guía de API REST de Lab-Documentos define como «una API diseñada para un cliente concreto» (`TEM-ARQ`, L140): mismo nombre, otro foco. El BFF de OAuth es una forma de ese patrón, centrada en dónde se guardan los tokens. Tampoco es un servidor más delante del panel | Criterio de esta guía: «el panel se escribe como aplicación que corre en el navegador», por ejemplo con Blazor WebAssembly o con React, y llama a una API que pide tokens | El panel es Blazor Interactive Server: su C# corre en el servidor y el navegador sólo mantiene la conexión. En el caso, el panel llama a la API desde el servidor con la cookie de quien ingresó ([U-N3.3](#u-n3-3)): la cookie queda en el navegador, la llamada sale del servidor y no hay token que esconder. La misma guía de API REST, en su tema «Consumo desde Blazor y MAUI» (`TEM-CONSUMO`), lo dice para ese modo cuando sí hay token: «El token de acceso nunca llega al navegador» (L123). Criterio de esta guía: el panel ya tiene la forma que el BFF busca |
| **Autenticación en MAUI** (app de teléfono) | Que una app instalada en el teléfono ingrese, guarde la sesión sin exponer tokens y siga cargando sin señal. La enseña la guía 7, en T-N13.6.5 (en la guía 7) | No es el ingreso del panel ([U-N3.3](#u-n3-3)): la app es otro cliente, con su propio ciclo de entrega: el contenedor por la tienda y el contenido por el canal (ver U-N13.1 [en la guía 7]) | El Plan ya la anuncia: el panel «no funciona sin conexión → la carga desde el celular (Etapa 5) necesitará otro cliente» | La carga desde el celular queda al final de la hoja de ruta del Plan, fuera de las 60 h. Es la primera fila que dejaría de ser opcional |

Cinco filas son de la misma familia, y conviene saberlo para no contarlas dos veces: OpenID Connect se apoya en OAuth 2.0; Client Credentials es uno de los flujos de OAuth 2.0 (RFC 6749, §4.4); el BFF es una forma de guardar del lado del servidor los tokens de OAuth; y la app de teléfono, en producción, ingresa con OAuth 2.0 (la guía 7 lo trata en T-N13.6.5 [en la guía 7]). Si alguna vez entra una de ellas, lo más probable es que entre la familia.

**Un emisor de tokens en otro programa**

Por su forma, un programa que sólo comprueba usuario y contraseña y emite los tokens, aparte de la API que los valida, cae en la fila del servidor de autenticación independiente: OAuth prevé que el servidor de autorización sea «a separate entity» (RFC 6749, §1.1). Por su protocolo, no: si el emisor expone sus propias direcciones, no las de OAuth 2.0 ni las de OpenID Connect, y la API valida los tokens con la misma clave de firma que tiene el emisor en su configuración, es un emisor aparte y no un proveedor de identidad. Criterio de esta guía: un proveedor de verdad publica sus claves y sus direcciones para que cualquier API confíe en él sin compartir un secreto. La guía no tiene un ejemplo publicado con esta forma: hasta que lo tenga, la distinción no se ve en código y queda SIN VERIFICAR para el lector.

**Preguntas guía**

- (Identificación) Elegí una fila y escribí el problema que resuelve sin nombrar el mecanismo; después, decí si el Plan plantea ese problema.
  *Pista:* la columna «Qué problema resuelve» de «La tabla de reconocimiento», más arriba, y para el Plan, «El criterio que ordena la tabla».
- ¿Qué problema resuelve cada uno, y qué frase del Plan haría falta para pedirlo? Si no podés escribir la frase, el mecanismo es sobreingeniería en este caso.
  *Pista:* las columnas «Frase del Plan que haría falta» y «Por qué en el caso todavía no» de la tabla, con el criterio del párrafo que la ordena.
- Un programa aparte emite los tokens y la API los valida con la misma clave de firma: ¿en qué fila cae por su forma, y por qué no es un proveedor de identidad?
  *Pista:* «Un emisor de tokens en otro programa», separando su forma de su protocolo, y la fila del servidor de autenticación independiente.
- ¿Qué pasa con el autor del alta (HC-8) si el panel llama a la API con una API key o con Client Credentials?
  *Pista:* la columna «Qué no es» de las filas API key y Servicio a servicio, y de dónde sale el autor en [U-N3.6](#u-n3-6).
- ¿Cuándo no aplica esta tabla? Cuando la frase aparece. Con la carga desde el celular (etapa 5 del Plan) o con un cliente que necesite tokens propios, el mecanismo deja de ser opcional, y la decisión va en un ADR, el registro de decisión de arquitectura (T-N1.7.2, en la guía completa), con el problema observado y la alternativa descartada.
  *Pista:* la fila «Autenticación en MAUI» y el párrafo que sigue a la tabla, sobre las filas de la misma familia.

**Cómo se nota un mecanismo adoptado antes de tiempo**

| Malo | Bueno |
| --- | --- |
| El panel llama a la API con una API key o con una credencial propia de servicio «porque es más simple»: todas las altas quedan con el panel como autor (ILUSTRATIVO) | El panel llama con la identidad de la persona que ingresó ([U-N3.3](#u-n3-3)), y la API toma el autor de esa identidad ([U-N3.6](#u-n3-6)) |
| «Usamos OAuth» porque la API recibe un token Bearer | «La API acepta un token Bearer» y, si alguna vez lo emite un servidor OAuth, se dice cuál y con qué flujo |
| Levantar un proveedor de identidad propio para una aplicación con dos niveles (ILUSTRATIVO) | El sistema de identidad de la plataforma y los niveles como políticas ([U-N3.4](#u-n3-4)); un ADR cuando aparezca la frase del Plan |

**Antipatrones.** Elegir el mecanismo por el nombre y no por el problema; reemplazar la identidad de la persona por la de un programa; sumar un servicio de identidad que hay que levantar desde cero en E4 sin que el Plan lo pida (criterio de esta guía).

**Puntos clave.**
- Cada mecanismo resuelve un problema; si el Plan no lo plantea, sólo queda su costo.
- OAuth 2.0 delega permisos; OpenID Connect dice quién es la persona; Bearer es sólo la forma de mandar el token.
- Una API key o una credencial de servicio identifican a un programa, no a una persona: no sirven para el autor de HC-8.
- El panel en Interactive Server ya guarda la credencial del lado del servidor; el BFF hace falta cuando el cliente corre en el navegador.
- La autenticación en el teléfono es la primera que dejaría de ser opcional, y la enseña la guía 7.

**Fuentes.**
- IETF. (2012, octubre). *The OAuth 2.0 Authorization Framework* (RFC 6749). IETF. «Abstract», §1.1 y §4.4. https://www.rfc-editor.org/rfc/rfc6749.html, consultada el 2026-12-09.
- OpenID Foundation. (2023, 15 de diciembre). *OpenID Connect Core 1.0 incorporating errata set 2*. «Abstract». https://openid.net/specs/openid-connect-core-1_0.html, consultada el 2026-12-09.
- IETF. (2026, agosto). *OAuth 2.0 for Browser-Based Applications* (RFC 10017, BCP 212). §6.1, «Backend for Frontend (BFF)». https://www.rfc-editor.org/rfc/rfc10017.html, consultada el 2026-12-09.
- `TAUTH`, tema «Autenticación y autorización» de la guía de organización y estilo de API REST de Lab-Documentos (público), revisión `19fa5b9`: L56-L60, L70, L84, L105, L113-L115. https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md, consultada el 2026-12-09.
- `TEM-CONSUMO`, tema «Consumo desde Blazor y MAUI» de la misma guía (público), revisión `19fa5b9`: L112-L123. https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Consumo-desde-Blazor-y-MAUI.md, consultada el 2026-12-09.
- `TEM-ARQ`, tema «Arquitectura y REST» de la misma guía (público), revisión `19fa5b9`: L140. https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/95-Transversales/Arquitectura-y-REST.md, consultada el 2026-12-09.
- `Caso-De-Estudio.md`, en `01-Marco-De-Referencia/` del repositorio de guías: §3.2 (HC-7, HC-8, HC-9) y §6.
- Plan de Trabajo de la PPS: el cuerpo (la hoja de ruta, el compromiso de 60 h y la seguridad), citado textual arriba.

<a id="u-n4-2"></a>
## U-N4.2 Flujo e inventario de estados

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial

**Qué es.** El panel ya tiene su cascarón ([U-N4.9](#u-n4-9)) y sabe mostrar tramos ([U-N4.1](#u-n4-1)); ahora la persona de carga tiene que poder dar de alta uno. Antes de escribir la pantalla hay que saber qué le puede pasar a esa persona: que la API diga que sí, que rechace un dato, que no responda, que diga que no tiene permiso. Esta unidad enseña a escribir eso como un **flujo de usuario** en un diagrama, a declarar los **estados** por los que pasa la pantalla y a redactar el **mensaje de error** que lee la persona en cada rama. Cómo se carga y se corrige un dato con un formulario, y dónde vive la regla que lo rechaza, es de [U-N4.3](#u-n4-3); aquí el formulario se usa sin enseñarlo.

**Para quién.** El practicante (perfiles A, B y C) que arma el panel del caso, para el alta del tramo (E1) y, con la misma forma, la del bacheo (E2), cuando un dato llega incompleto o fuera del diccionario (C5). Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia (escenarios y contextos).

**Qué deja.** Escribir en mermaid el flujo `FLU-ALTA-TRAMO` del alta de un tramo, con una rama por cada respuesta de la API, su tabla de estados y el texto de cada error, y una pantalla que los cumple rama por rama. Se comprueba con el punto 1 de la definición de terminado del Plan de Trabajo de la PPS, «criterios de aceptación demostrados ante un compañero»: un compañero toma la historia HC-2 de `Caso-De-Estudio.md`, recorre cada criterio en el flujo y encuentra la prueba que lo cubre. Y el flujo tiene al menos una rama de error por cada regla del alta que decide el centro (criterio de evaluación del núcleo N4).

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): una página con ruta, el circuito y qué pasa cuando se corta.
- [U-N4.9](#u-n4-9) (guía 1, el cascarón del panel): el ejemplo de este capítulo es una copia del cascarón con el alta sumada.
- T-N3.1.3 (en la guía completa) (guía 1, «Validación, códigos y ProblemDetails»): qué quieren decir 201, 400 y 422, y el cuerpo de error estándar.
- La historia HC-2 y sus criterios «dado, cuando, entonces»: se dan hechos en `Caso-De-Estudio.md`; se aprenden en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).
- Leer una prueba con bUnit: se da hecho en las pruebas del ejemplo; se aprende en la guía 2, T-N5.5.2 (en la guía 2).
- Correr un contenedor: U-N6.2 (en el complemento de Entorno) (complemento de Entorno).

**Ejemplo base: EJ-N4.10 (AC), el flujo del alta de un tramo.** Lo usan las tres secciones; cada una muestra la parte que le toca.
- **Qué demuestra.** El alta de un tramo desde el panel con todas sus ramas: el flujo y la tabla de estados en `FLU-ALTA-TRAMO.md`, la pantalla `/tramos/nuevo` que pasa a un estado según lo que responde la API (201, 400, 422, 401 o 403, 5xx, o nada), y un mensaje por rama que dice qué pasó y qué hacer.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; para las pruebas con base y con la API, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, leído con `docker image inspect` el 2026-12-09). Es la solución completa: una copia de EJ-N4.19, el cascarón, que parte de EJ-N3.16, el último paso de la cadena de la guía 1, con el prefijo cambiado y el alta sumada. Esta cadena va sin identidad: la identidad vive en EJ-N3.9 a EJ-N3.15 ([U-N3.3](#u-n3-3) a [U-N3.6](#u-n3-6)) y llega al panel en [U-N4.5](#u-n4-5). Las pruebas usan NUnit 4.3.2 y bUnit 2.15.2, las versiones que fija `Directory.Packages.props` en la raíz del repositorio de guías (puestas el 2026-12-08, con las pruebas de la guía 2).
- **Resultado esperado.** 180 pruebas en verde con base y con la API (58 del panel); 15 de ellas recorren el flujo sin API, una por rama, y 7 lo recorren contra la API por loopback. Las 15 se corren con el SDK, desde la carpeta del ejemplo, sin base ni API: `dotnet test tests/EJ-N4.10.Tramos.Panel.Tests/EJ-N4.10.Tramos.Panel.Tests.csproj --filter "FullyQualifiedName~FlujoDelAlta" --logger "console;verbosity=detailed"` (`SALIDA.md`, paso 4, sin `--no-build` y sin el filtro de la salida). Dos fallas provocadas fallan como corresponde (partes 4 de T-N4.2.2 [en la guía completa] y T-N4.2.3 [en la guía completa]).
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.10-Flujo-Alta-Tramo/` del repositorio de guías, con `README.md`, `FLU-ALTA-TRAMO.md` y `SALIDA.md` (corrida del 2026-12-09); revisión `aa7a889`.
- **Lo que no se comprobó** (SIN VERIFICAR): la pantalla en un navegador (el foco, el anuncio del aviso por un lector de pantalla, el tema oscuro); las pruebas miran el HTML que manda el servidor y el que dibuja bUnit. Tampoco se dibujó el mermaid con un intérprete.
- **Los datos** (el tramo `RN99990040`, la ruta `RN9999`) son los del conjunto de ejemplo del caso: ILUSTRATIVO.

**Temas.** T-N4.2.1 Flujo de usuario (en la guía completa) · T-N4.2.2 Inventario de estados (en la guía completa) · T-N4.2.3 Microcopy de error (en la guía completa)

<a id="u-n4-3"></a>
## U-N4.3 Formularios, validación y ABM

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial. El compromiso de la PPS pide la «alta, modificación y consulta de un tramo con superficie» y el «Bacheo con valores de catálogo, modificación; rechazo de datos inválidos según el diccionario». T-N4.3.4 (en la guía completa), el orden y el paginado, va «sin fuente en el Plan»: el compromiso pide la consulta, no su orden ni su paginado.

**Qué es.** La persona de carga necesita dar de alta un tramo, encontrarlo entre muchos, corregirlo y, si se cargó por error, darlo de baja; y registrar un bacheo sobre un tramo que ya existe. A ese conjunto de pantallas se lo llama **ABM**: alta, baja y modificación. Esta unidad enseña a construirlo de modo que **la pantalla no decida ninguna regla**: el formulario manda lo escrito a la API, la API llega al caso de uso y al dominio, y el rechazo vuelve y queda escrito debajo del campo que lo causó. También enseña a mostrar muchos tramos a la vez, a dejar el orden y la página en la dirección, y a avisar que algo se guardó sólo cuando el servidor lo confirmó.

Dos límites, para no buscar lo que no está. **La modificación del bacheo** (HC-6: corregir el área y marcarlo reparado) no tiene pantalla en esta unidad: la API de los ejemplos de esta guía no la publica todavía (el contrato de T-N3.2.3 [en la guía completa] no cubre HC-6), y cuando la publique, su formulario es el de la modificación del tramo (T-N4.3.1, en la guía completa) con los campos del bacheo. **La baja física del tramo** es del ejemplo: el temario pide una «baja con guarda que nombra el tramo», pero la matriz del caso (`Caso-De-Estudio.md` §6) no tiene una fila de baja ni dice quién puede hacerla.

**Para quién.** El practicante (perfiles A, B y C) que arma el panel del caso, en el alta y la modificación del tramo (E1) y en el alta del bacheo con valores del catálogo (E2), cuando un dato llega fuera del diccionario o la superficie no es una del catálogo (C4). El panel es web, Blazor Interactive Server (C2). E1 a E7 son los escenarios y C1 a C5 los contextos del marco de referencia: además de los de arriba, E3 es la edición de la geometría desde QGIS; E4, la demostración en otra computadora; E5, el relevamiento sin señal; E6, la revisión en oficina, y E7, el paso del problema a las tareas del equipo. C1 es el método, tradicional o SDD, y C3, el alcance (contextos [en el marco de referencia]).

**Qué deja.** El ABM de tramos y el alta de un bacheo en el panel, que llaman a la API por HTTP y muestran el rechazo del centro debajo del campo, con la lista paginada en la dirección y el acuse sólo con el sí del servidor. Se comprueba con los puntos 2 y 3 de la definición de terminado del Plan de Trabajo de la PPS, «regla en la capa de aplicación con pruebas unitarias» y «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»: en EJ-N4.20 y EJ-N4.11, las reglas se prueban en el dominio y en el caso de uso sin base, la API se prueba contra PostgreSQL con PostGIS, y el panel se prueba aparte, primero con una API falsa y después contra la API de verdad. Y el lector explica, sin mirar la salida, por qué falla cada una de las cinco fallas provocadas de los dos ejemplos.

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): una página con ruta, un componente con parámetros y eventos, y el circuito.
- [U-N4.2](#u-n4-2) (guía 1, «Flujo e inventario de estados»): el flujo del alta, sus estados y el texto de cada error. Esta unidad construye las pantallas que ese flujo especifica.
- [U-N4.9](#u-n4-9) (guía 1, el cascarón del panel): los dos ejemplos de este capítulo son copias del cascarón con el ABM sumado; las clases de la hoja (`btn`, `dtable`, `msg-state`…) vienen de ahí.
- [U-N1.5](#u-n1-5) (guía 1, «Application»): el caso de uso, su command y su handler, y la prueba sin base.
- [U-N2.1](#u-n2-1) (guía 1, «Modelo relacional»): el repositorio, la confirmación con la unidad de trabajo y la consulta de sólo lectura.
- [U-N3.1](#u-n3-1) (guía 1, la API): el controlador, el contrato (`…Request`, `…Response`) y qué quieren decir 201, 204, 400, 404 y 422, con el cuerpo de error estándar, en T-N3.1.3 (en la guía completa).
- El asistente de pasos (`Wizard`) y el diálogo de confirmación (`Dialog`): EJ-N4.20 los usa hechos, desde la biblioteca de componentes; se aprenden en el capítulo siguiente, [U-N4.4](#u-n4-4) (T-N4.4.1 [en la guía completa] y T-N4.4.2 [en la guía completa]). Aquí basta saber que `Wizard` muestra un paso por vez y que `Dialog` pregunta antes de actuar.
- Las historias HC-2 a HC-5, el diccionario v1 y el catálogo v1: se dan hechos en `Caso-De-Estudio.md`; las historias se aprenden en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).
- Leer una prueba con bUnit: se da hecho en las pruebas de los ejemplos; se aprende en la guía 2, T-N5.5.2 (en la guía 2).
- Correr un contenedor: U-N6.2 (en el complemento de Entorno) (complemento de Entorno).

**Ejemplo base: EJ-N4.20 (AC), el ABM de tramos.** Lo usan las cinco secciones; cada una muestra los archivos que le tocan.
- **Qué demuestra.** La lista, el alta, la modificación y la baja de tramos en el panel, sobre la API por loopback (la dirección `127.0.0.1`, que apunta al mismo equipo): el orden, el filtro, la página y su tamaño viven en la dirección y la base corta la página; los dos vacíos («todavía no hay tramos» y «ningún tramo coincide con el filtro») son estados distintos; el alta va en dos pasos con el `Wizard`; el rechazo del servidor queda en el modal, debajo de su campo, con lo escrito intacto; el acuse sale del resultado y la lista se vuelve a leer; la baja pasa por la guarda del `Dialog`, que nombra el tramo. Tres fallas provocadas: el acuse puesto antes de llamar a la API, cambiar el orden sin volver a la página 1 y el filtro escrito en LINQ sobre el código.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, y PostgreSQL con PostGIS en la imagen `postgis/postgis:18-3.7`, con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías. Es la solución completa en este paso: una copia del último eslabón de la cadena de código de la guía 1 (EJ-N3.16, T-N3.1.5 [en la guía completa]) con el panel de EJ-N4.19 ([U-N4.9](#u-n4-9)) y la biblioteca de EJ-N4.13 (T-N4.4.5, en la guía completa), con el prefijo `EJ-N4.20.` en cada proyecto. El panel referencia sólo `Contracts` y la biblioteca: no ve Application ni Domain. Las pruebas usan NUnit 4.3.2 y bUnit 2.15.2, las versiones de `Directory.Packages.props`.
- **Resultado esperado.** El de la corrida del 2026-12-10 (`SALIDA.md`, tercera corrida): build con 0 errores y 2 avisos `NU1903` de `Microsoft.Extensions.Validation` 10.0.13, que llega a los proyectos de pruebas por bUnit: una vulnerabilidad publicada del paquete fijado, no del ejemplo, y esta guía no cambia la versión fijada (en la corrida del 2026-12-09, 0 avisos); 191 pruebas en verde sin la API en marcha (50 del dominio, 15 de Application, 39 de Infrastructure, 33 de la API y 54 del panel); las 5 del panel contra la API de verdad, en verde en la tanda, dos veces, cada una sobre la base vaciada y sembrada otra vez (paso 8, más abajo; `SALIDA.md`, cuarta corrida); cada falla provocada deja en rojo las pruebas que la miran (partes 4 de T-N4.3.2 [en la guía completa], T-N4.3.4 [en la guía completa] y T-N4.3.5 [en la guía completa]).
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/` del repositorio de guías, con `README.md`, `sembrar.sql` y `SALIDA.md` (corrida del 2026-12-09, PostgreSQL 18.7 y PostGIS 3.7.0); revisión `aa7a889`.
- **Lo que no se comprobó** (SIN VERIFICAR): la pantalla en un navegador (el foco al abrir el modal, el anuncio del acuse por un lector de pantalla, F5 apretado por una persona); las pruebas miran el HTML que manda el servidor (`curl`) y el que dibuja bUnit.
- **La imagen de PostGIS, por su digest:** `postgis/postgis:18-3.7` es `postgis/postgis@sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269` (creada el 2026-12-07), leído con `docker image inspect` el 2026-12-09 sobre la imagen local con esa etiqueta, la que usó la segunda corrida de EJ-N4.11 y EJ-N4.20 (sus `SALIDA.md`, pasos 14 y 15).
- **Los datos.** Los del conjunto de ejemplo del caso (las rutas `RN9999` y `RN9998`, los tramos `RN99990020` y `RN99990030`, el bacheo del km 3,25), más 21 tramos de `RN9998` (`RN99980010` a `RN99980210`, de 5 en 5 km) para tener tres páginas: ILUSTRATIVO.
- **Cómo se corre** (`SALIDA.md` de EJ-N4.20, «Qué se corrió»). Desde la raíz del repositorio de guías se abren dos contenedores, la base y el SDK; las órdenes del capítulo se escriben dentro del SDK, desde la carpeta del ejemplo. Para EJ-N4.11, la carpeta de `-w` es `/repo/Ejemplos/01-Clean/EJ-N4.11-Alta-Bacheo` (su `SALIDA.md`).

Las opciones de `docker run` (`--rm`, `-e`, `--tmpfs`, `--network`, `-v`) se explican en U-N6.2 (en el complemento de Entorno), la unidad dueña; aquí van sólo las órdenes de este ejemplo.

```bash
docker run -d --name ej-pg -e POSTGRES_PASSWORD=guias -v ej-pg:/var/lib/postgresql postgis/postgis:18-3.7
docker run --rm -it --network container:ej-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
# la semilla, desde otra terminal, en la raíz del ejemplo:
docker exec -i ej-pg psql -U postgres -d tramos < sembrar.sql
```

Dentro del SDK, la compilación y las 191 pruebas sin la API en marcha (pasos 1 y 14):

```bash
dotnet build EJ-N4.20-ABM-Tramos.slnx
dotnet test EJ-N4.20-ABM-Tramos.slnx --filter Category\!=Api
```

Las 5 pruebas de la categoría `Api` (paso 8) piden la base migrada y sembrada, y la API en marcha; las páginas del paso 10, el panel. Dentro del SDK (`SALIDA.md`, pasos 16 y 17):

```bash
dotnet ef database update --project src/EJ-N4.20.Tramos.Infrastructure --startup-project src/EJ-N4.20.Tramos.WebAPI
# la semilla (arriba), y después:
dotnet run --project src/EJ-N4.20.Tramos.WebAPI --urls http://127.0.0.1:5080 &
Api__BaseUrl=http://127.0.0.1:5080/ dotnet test tests/EJ-N4.20.Tramos.Panel.Tests/EJ-N4.20.Tramos.Panel.Tests.csproj --no-build --filter Category=Api --logger "console;verbosity=detailed"
dotnet run --project src/EJ-N4.20.Tramos.Panel --urls http://127.0.0.1:5081 &
curl -s -o /tmp/p.html -w '%{http_code} /tramos?page=3&size=10&orden=codigo\n' 'http://127.0.0.1:5081/tramos?page=3&size=10&orden=codigo'
```

Las otras cuatro direcciones del paso 10 se piden igual: `/tramos?page=1&size=10&orden=-codigo&q=rn9999`, `/tramos?q=zz`, `/tramos?page=abc&size=7&orden=nombre` y `/tramos/8f1c2a3e-0000-4000-8000-000000000020`. Las pruebas escriben en la base: para repetirlas, la base se vacía y se siembra otra vez. En la corrida del 2026-12-10, con la base vaciada y sembrada antes de cada tanda, pasaron las 5, dos veces (`SALIDA.md`, paso 21). En la corrida anterior pasaban 3: `El_alta_valida_da_acuse_con_el_codigo_guardado_y_el_total_sube` no encontraba `#alta-codigo` en la tanda y sola pasaba. La espera de `Lista()` termina adentro del dibujo de la lista, mientras el renderer todavía cierra esa vuelta; el clic en «Nuevo tramo» quedaba en cola, y `Click()` de bUnit no espera a que se atienda. Ahora `Lista()` espera a que el renderer quede libre (`cut.InvokeAsync(() => { })`), y las afirmaciones son las mismas (`SALIDA.md`, cuarta corrida).

El segundo ejemplo del capítulo, **EJ-N4.11 (AC), el alta de un bacheo**, se presenta en T-N4.3.1 (en la guía completa) y lo usan también T-N4.3.3 (en la guía completa) y T-N4.3.5 (en la guía completa). **EJ-N4.12 (AC)**, la vista de consulta de sólo lectura del tramo con el estado «sin permiso», es de este capítulo en el temario, pero pide el ingreso: se construye con [U-N4.5](#u-n4-5) y se presenta allí.

**Temas.** T-N4.3.1 Formularios y validaciones (en la guía completa) · T-N4.3.2 Grilla y filtro (en la guía completa) · T-N4.3.3 Dónde vive la regla (en la guía completa) · T-N4.3.4 Orden y paginado con el estado en la URL (en la guía completa) · T-N4.3.5 El acuse: el resultado, no la intención (en la guía completa)

<a id="u-n4-4"></a>
## U-N4.4 Asistentes, diálogos, estilos

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: complementario. El Plan de Trabajo de la PPS no nombra asistentes ni diálogos en lo que se entrega con 60 h; esta unidad entra en el Bloque 1 (I6) y la biblioteca de componentes, en los opcionales (`X`), como dice el marco de referencia (`MR` §5).

**Qué es.** Cuando el panel crece, la misma pieza aparece en muchas pantallas: el alta de un tramo y la de un bacheo se cargan en pasos, y la baja de un tramo y el descarte de una carga piden la misma pregunta antes de actuar. Si cada pantalla escribe su propio asistente y su propio diálogo, cada una termina con un aspecto y un comportamiento distintos. Esta unidad enseña a escribir esas piezas una sola vez, con las decisiones de aspecto y de uso escritas aparte (el sistema de diseño del panel, V2), con estilos que no se filtran ni repiten valores, y a compartirlas entre dos aplicaciones sin copiarlas.

**Para quién.** El practicante (perfiles A, B y C) que ya armó una página Interactive Server y va a sumar al panel cargas en pasos y confirmaciones; en el caso, el alta de un bacheo (E2) y la baja de un tramo, en el panel web Blazor Interactive Server (C2). Quien construya la consola conversacional de la guía 6 usa de aquí los diálogos y la escala de capas (U-N12.9, en la guía 6). Las siglas del caso son las del marco: los escenarios E1 a E7 (§2) y los contextos C1 a C5 (§3); C1 es el método, tradicional o SDD.

**Qué deja.** Una biblioteca de clases Razor con un diálogo de confirmación y un asistente de pasos, su hoja de tokens con tema oscuro y su catálogo de uso, que dos aplicaciones usan sin copiarla. Se comprueba con el punto 4 de la definición de terminado del Plan, «revisada (…), integrada, y el sistema levanta desde cero»: la solución de EJ-N4.13 compila, pasan sus 9 pruebas y las dos aplicaciones sirven el mismo asistente; y el lector explica cada una de sus cuatro fallas provocadas.

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): el circuito (T-N4.1.1, en la guía completa) y los componentes Razor con parámetros y eventos (T-N4.1.2, en la guía completa).
- C#: `async`, `await` y `Task`, en [U-N1.0](#u-n1-0).
- CSS básico: selector, propiedad y valor. Se da por sabido: ninguna unidad del temario lo enseña.

**Ejemplo base.** EJ-N4.13 atraviesa el capítulo: cinco de sus seis temas lo usan. Se presenta aquí una vez, y cada sección muestra sólo los archivos que usa.

**EJ-N4.13 (AC, construido y corrido; `SALIDA.md` del 2026-12-09).**
- **Qué demuestra.** Dos aplicaciones Blazor Interactive Server, el panel de tramos y la captura de bacheos, usan el mismo `Dialog` y el mismo `Wizard` desde una biblioteca de clases Razor, `Componentes`, que trae también su hoja de tokens con tema oscuro y su página de catálogo. Cuatro fallas provocadas: la captura sin `@using`, la captura sin la referencia, la biblioteca con una referencia de más y el panel sin una de las dos líneas que publican las páginas de la biblioteca.
- **Precondiciones.** El SDK que fija `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías; red para el primer restore. Sin base y sin API: los datos son ILUSTRATIVOS. El panel y su contrato son una copia del esqueleto de la cadena de código (EJ-N1.11, [U-N1.2](#u-n1-2)): `Tramos.Panel` referencia `Tramos.Contracts`.
- **Resultado esperado.** El de la corrida: build con 0 avisos y 0 errores; 9 pruebas en verde (4 del diálogo, 3 del asistente y 2 del criterio de admisión); las dos aplicaciones responden 200 con el mismo marcado del asistente; `/componentes` da 200 en el panel y 404 en la captura.
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor/` del repositorio de guías, con `README.md` y `SALIDA.md`; la revisión es la del commit que versione la carpeta, todavía pendiente.
- **Los proyectos.**

| Proyecto | Qué es | Referencia a |
| --- | --- | --- |
| `Componentes` | La biblioteca: `Dialog`, `ConfirmationRequest`, `Wizard`, `WizardStep`, la página `/componentes` y `wwwroot/componentes.css` | nada |
| `Tramos.Contracts` | El contrato de la cadena (copia de EJ-N1.11) | nada |
| `Tramos.Panel` | El panel: `/tramos/nuevo` (alta en pasos) y `/tramos` (baja confirmada) | `Contracts`, `Componentes` |
| `Tramos.Captura` | Otra aplicación: la captura de un bacheo en pasos, con «Descartar» confirmado, en tema oscuro | `Componentes` |
| `Componentes.Tests` | Las pruebas de la biblioteca, con bUnit y NUnit, sin navegador | `Componentes` |

La orden con que se corrió, desde la raíz del repositorio de guías (las demás, dentro del contenedor, en `SALIDA.md`; las opciones de `docker run` se explican en U-N6.2 [en el complemento de Entorno], la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.13-Biblioteca-Razor \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Lo que no muestra: los clics (siguiente, anterior, confirmar, cancelar) corren en el circuito y los prueba bUnit; en las aplicaciones no se recorrieron con un navegador, porque la imagen del SDK no trae ninguno (`SALIDA.md`, «Lo que sirve a quien escribe»).

**Temas.** T-N4.4.1 Asistente de pasos (en la guía completa) · T-N4.4.2 Diálogo de confirmación (en la guía completa) · T-N4.4.3 Sistema de diseño (en la guía completa) · T-N4.4.4 CSS aislado, variables, adaptable (en la guía completa) · T-N4.4.5 Biblioteca de clases Razor (en la guía completa) · T-N4.4.6 Botones y acciones: jerarquía, orden y estado en curso (en la guía completa)

<a id="u-n4-5"></a>
## U-N4.5 Ingreso y vista por nivel

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (los niveles 1 y 2 del compromiso)

**Qué es.** Al terminar [U-N3.4](#u-n3-4), la API del tramo ya decide qué puede hacer cada nivel: el nivel 1 (Consulta) lee y, si intenta un alta, recibe 403. El panel, en cambio, todavía le muestra a todos lo mismo: el mismo botón «Nuevo tramo» y las mismas páginas, aunque después la API diga que no. El caso de estudio pide que quien consulta «ve todo y no modifica, ni por panel ni por API» (`Caso-De-Estudio.md` §3, HC-7). Esta unidad enseña dos cosas del lado de la pantalla: qué ve quien llega a una página protegida, sin sesión o sin el nivel, y cómo el panel muestra a cada nivel sólo lo que la API le va a permitir. Y mide la pregunta del título: con la pantalla perfecta y la API sin su regla, el nivel 1 da de alta igual. Ocultar un botón no protege nada.

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), que tiene a su cargo los niveles 1 y 2. Toca el alta y la consulta del tramo (E1). Los usuarios son los del marco de referencia (`Marco-De-Referencia.md`, sección 4, «Actores»): consulta (nivel 1), carga (nivel 2) y el administrador del primer arranque (nivel 4). Las siglas del caso son las del marco de referencia (`MR`): los escenarios E1 a E7 (§2), los contextos C1 a C5 (§3), donde C1 es el método, tradicional o SDD, y los incrementos I0 a I7 (§5 [en el marco de referencia]).

**Qué deja.** Un panel que muestra u oculta cada acción según el nivel con las políticas de la API (el mismo nombre y los mismos roles, leídos de `Contracts`), un estado «sin permiso» que dice qué puede hacer la persona y a quién pedir más, y la explicación, medida, de por qué eso no reemplaza la autorización del servidor. Se comprueba con el punto 1 de la definición de terminado del Plan de Trabajo de la PPS, «criterios de aceptación demostrados ante un compañero», con el criterio de consulta que pide el caso: aquí, el criterio 3 de HC-7 («Dado un usuario de nivel 1 en el panel, cuando intenta la misma operación, entonces recibe la misma negativa, porque el panel pasa por la API»), que [U-N3.4](#u-n3-4) dejó para esta unidad, más el 4 visto desde el panel. Los pasos 10 a 12 de la `SALIDA.md` de EJ-N4.12, repetidos ante otra persona, lo muestran en la parte del tramo. La del bacheo todavía no: el alta del bacheo está en EJ-N4.11 ([U-N4.3](#u-n4-3)), sin niveles, y su vista por nivel llega cuando las dos ramas de la cadena se unan.

**Qué hay que saber antes.**
- [U-N3.3](#u-n3-3) (guía 1, la autenticación): la cookie de sesión que emite la API y el panel reenvía, la página de ingreso del panel, `LoginPath` y la vuelta a una dirección local después de ingresar.
- [U-N3.4](#u-n3-4) (guía 1, la autorización por niveles): los niveles como roles, las políticas `Lectura` y `AltaYModificacion` en `Contracts`, la política de respaldo y el 403. T-N3.4.5 (en la guía completa) explica por qué, en la variante de los ejemplos, quien rechaza es la API.
- [U-N4.3](#u-n4-3) (guía 1, formularios y ABM): `EditForm`, el acuse que sale de la respuesta y el rechazo del Core dentro del formulario.
- [U-N4.2](#u-n4-2), T-N4.2.2 (en la guía completa) (guía 1, el inventario de estados): «sin permiso» es uno de los seis estados mínimos de una pantalla.
- [U-N4.9](#u-n4-9) (guía 1, el cascarón del panel): la barra superior con el menú de usuario, donde ahora aparece el nivel.
- La historia HC-7 y la matriz nivel × operación se dan hechas en `Caso-De-Estudio.md` §3 y §6; las historias se aprenden a escribir en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).

**Ejemplo base: EJ-N4.12 (AC, construido).** Atraviesa T-N4.5.1 (en la guía completa) y T-N4.5.2 (en la guía completa); cada una lo nombra y usa una parte. [U-N4.3](#u-n4-3) lo cita.
- **Qué demuestra:** cómo el panel refleja lo que la API ya permite a cada nivel. Una cuenta de nivel 1 ve la lista de tramos sin el botón «Nuevo tramo», con la marca «sólo consulta»; si escribe la dirección del alta, el servidor del panel la manda a la página «sin permiso». Una de nivel 2 ve el botón, abre el formulario y da de alta: el panel le pasa a la API lo escrito con la cookie de la persona y muestra lo que la API responde. Si la API dice 403, el panel muestra «sin permiso». Y la falla que importa: con el panel intacto y la política del alta borrada en la API, el nivel 1 da de alta llamando a la API.
- **Precondiciones:** la carpeta de EJ-N3.11 ([U-N3.4](#u-n3-4)), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base y el recorrido de punta a punta, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, leído con `docker image inspect` el 2026-12-09). Las cuentas de las pruebas y sus claves se inventan en cada corrida, y los datos son los del conjunto de ejemplo del caso (`sembrar.sql`): ILUSTRATIVOS.
- **Qué suma a EJ-N3.11, sólo en el panel:** las dos políticas de la API y `AccessDeniedPath` en `Program.cs`; `AuthorizeRouteView` en el enrutador; el estado «sin permiso» y su página; el botón del alta dentro de `AuthorizeView`; una página de alta mínima, `/tramos/nuevo`, que pasa por la API; el nivel en el menú de usuario; y las pruebas de todo eso. El dominio, los casos de uso, las migraciones y la API no cambian.
- **Paquetes y migraciones:** ninguno nuevo. `AuthorizeView`, `AuthorizeRouteView` y las políticas del panel vienen con el framework; las pruebas usan bUnit 2.15.2 y `Microsoft.AspNetCore.Mvc.Testing` 10.0.11, las versiones fijadas en `Directory.Packages.props` de la raíz del repositorio de guías. El paso 2 de su `SALIDA.md` comprueba que no hay cambios del modelo sin migrar.
- **Resultado esperado, medido:** 145 pruebas en verde sin base (y 65 ignoradas, las de base) y 210 con base, 19 de ellas nuevas del panel; cuatro fallas provocadas (pasos 6, 7, 11 y 12); el recorrido con `curl` como navegador, con el nivel 1 y el 2 (pasos 10.1 a 10.3; el nivel 4 se prueba en el paso 5).
- **Dónde:** `Ejemplos/01-Clean/EJ-N4.12-Consulta-Sin-Permiso/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09, y los pasos 15 a 17, del ingreso con la API detenida, del 2026-12-10), en la revisión `dbde341`.

Un límite de este paso, para no confundirse al mirar la pantalla: la lista y el detalle de tramos del panel todavía muestran los datos de ejemplo escritos en el panel (`Datos/DatosDeEjemplo.cs`), no los de la API. El tramo que se da de alta se ve en la API, no en la lista.

**Temas.** T-N4.5.1 Ingreso y ruta protegida (en la guía completa) · T-N4.5.2 Vista por nivel (en la guía completa)

<a id="u-n4-6"></a>
## U-N4.6 Interop con JavaScript

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: complementario

**Qué es.** Casi todo el panel se escribe en C#: Blazor arma la página y la actualiza sin que haga falta JavaScript. Pero hay cosas que sólo el navegador sabe hacer, como guardar un dato en la computadora de la persona o dibujar un mapa, y para eso hace falta un JavaScript. Esta unidad enseña a escribir ese JavaScript dentro del propio proyecto, a usarlo desde una página en C# sin colgar sus funciones del espacio global de la página y a soltarlo cuando la página se cierra. El Plan de Trabajo de la PPS lo pide para el mapa, que entra en el Bloque 1 (I6): «tres incrementos (1.º sin datos espaciales = compromiso; 2.º y 3.º = Bloques 1 y 2)», con el mapa «aislado en un componente». El JavaScript que llega de otro proyecto, con su propia construcción, es de [U-N4.10](#u-n4-10), que continúa esta unidad.

**Para quién.** El practicante (perfiles A, B y C) que va a sumar al panel algo que C# no alcanza solo; en el caso, el camino al mapa del tramo del Bloque 1 (I6, E3), en el panel web Blazor Interactive Server (C2). Si viene de React, la idea le va a resultar conocida, y la parte 2 marca dónde se parece. Las siglas del caso son las del marco de referencia (`MR`): los escenarios E1 a E7 (§2), los contextos C1 a C5 (§3), donde C1 es el método, tradicional o SDD, y los incrementos I0 a I7 (§5 [en el marco de referencia]).

**Qué deja.** Escribir un módulo de JavaScript propio, usarlo desde una página en C# después del primer render y liberarlo al salir, con una prueba que lo muestre. Se comprueba con el punto 4 de la definición de terminado del Plan, «revisada (…), integrada, y el sistema levanta desde cero»: el ejemplo EJ-N4.18 compila, pasan sus cuatro pruebas y la página prerenderizada responde 200; y el lector explica por qué el mismo import, movido a `OnInitializedAsync`, rompe la página con un 500.

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): dónde corre el C# de la pantalla y qué es el circuito (T-N4.1.1, en la guía completa); componentes Razor, parámetros y eventos (T-N4.1.2, en la guía completa).
- JavaScript básico: una función, `export` y el objeto `localStorage` del navegador. Se da por sabido: ninguna unidad del temario lo enseña.

**Temas.** T-N4.6.1 Módulo JS aislado (en la guía completa)

<a id="u-n4-10"></a>
## U-N4.10 Integrar un proyecto no .NET por bundle JS: la costura con el mapa del tramo

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: complementario

**Qué es.** En [U-N4.6](#u-n4-6) el JavaScript lo escribía uno, dentro del panel, en un archivo de `wwwroot`. El mapa del tramo no se puede escribir así: usa Leaflet, una biblioteca de mapas de JavaScript, y conviene escribirlo en TypeScript, con sus propias dependencias y su propia construcción. Esta unidad enseña a traer ese JavaScript desde otro proyecto: cómo lo produce su construcción, qué tiene que coincidir entre los dos lenguajes, cómo se arma todo con la construcción de .NET y cómo se averigua de qué lado se rompió la unión cuando el clic deja de llegar. A esa unión entre el proyecto de JavaScript y el de .NET la llamamos **costura**. El Plan de Trabajo de la PPS pone el mapa en el 2.º incremento, «2.º y 3.º = Bloques 1 y 2», con Leaflet «aislado en un componente para poder cambiar a, por ejemplo, MapLibre GL JS». Qué capa geográfica cruza (GeoJSON, fondo y atribución) es del complemento de Mapas, U-N9.4 (en el complemento de Mapas): acá cruza un dato mínimo, un tramo como una línea, sin fondo.

**Para quién.** El practicante (perfiles A, B y C) que va a sumar al panel web Blazor Interactive Server (C2) una pieza que viene de otro ecosistema; en el caso, el mapa del tramo, que llega con el Bloque 1 (I6, E3) sobre las porciones E1 y E2. Si viene de React, la mitad de TypeScript le va a resultar conocida; lo nuevo es la frontera con C#. Las siglas son ids del marco de referencia: E1 a E7, los escenarios; C1 a C5, los contextos que cambian la respuesta (C1, el método, tradicional o SDD; C5, el estado de carga del dato); I6, el incremento (en el marco de referencia) del Bloque 1.

**Qué deja.** Un proyecto TypeScript que emite el mapa y su capa de interop, una biblioteca Razor que los construye y los sirve, y la capacidad de ubicar una falla de la costura con tres instrumentos. Se comprueba con el punto 4 de la definición de terminado del Plan, «revisada (…), integrada, y el sistema levanta desde cero»: EJ-N4.21 construye desde limpio, pasan su batería (7 pruebas) y sus pruebas .NET (6), y el lector ubica en la matriz de T-N4.10.4 (en la guía completa) las cuatro fallas provocadas. El temario pide además el viaje capturado en un navegador (clic en el tramo → acuse en C#): en EJ-N4.21 se midió en dos mitades y después entero, en Chromium, con el panel y con el anfitrión HTML, con dos capturas (`SALIDA.md` §11). La matriz para leer una falla de T-N4.10.4 (en la guía completa) sigue siendo criterio de esta guía: ninguna falla provocada pasó por el navegador.

**Qué hay que saber antes.**
- [U-N4.6](#u-n4-6) (guía 1, «Interop con JavaScript»): el módulo aislado, el import después del primer render y la liberación en `DisposeAsync` (T-N4.6.1, en la guía completa).
- T-N4.4.5 (en la guía completa) (guía 1, «Biblioteca de clases Razor»), sólo el concepto: un proyecto con el SDK `Microsoft.NET.Sdk.Razor` que las aplicaciones referencian y cuyos archivos de `wwwroot` se sirven bajo `_content/<nombre>/`.
- JavaScript básico (funciones, `import` y `export`, promesas) y la idea de un tipo en TypeScript. Se dan por sabidos: ninguna unidad del temario los enseña.

**Ejemplo base.** Todas las secciones usan **EJ-N4.21, la costura del mapa** (AC, con `SALIDA.md`).
- **Qué demuestra.** Un proyecto TypeScript (`mapa-tramo/`) que emite dos archivos, el mapa con Leaflet adentro (`dist/mapa.js`) y la capa de interop (`dist/main.js`); una biblioteca Razor (`Tramos.Mapa`) que los construye en su `dotnet build`, los sirve en `_content/Tramos.Mapa/` y los usa desde el componente `MapaTramo`; un panel mínimo con la página `/mapa`; y los instrumentos que ubican una falla: una batería sin navegador, un anfitrión HTML sin .NET y pruebas .NET que despachan la llamada que hizo `main.js`. Con cuatro fallas provocadas, F1 a F4, cada una con su salida.
- **Precondiciones.** Node.js 22 (la versión la pide `package.json`) y el SDK 10.0.403, con el `global.json` y el `Directory.Packages.props` de la raíz del repositorio de guías; o Docker con dos imágenes, `node:22-alpine` fijada por digest y `mcr.microsoft.com/dotnet/sdk:10.0.403`, porque ninguna trae las dos herramientas juntas. Red para `npm ci` y el restore de NuGet. Ni base ni API: el ejemplo no consulta datos.
- **Resultado esperado.** El de la corrida del 2026-12-09: el bundle construido y comprobado; la batería, 7 de 7; el anfitrión HTML servido; sin Node, el build se corta con un mensaje que dice qué falta; el build desde limpio registra el bundle como estático en la primera pasada; las pruebas .NET, 6 de 6; la página `/mapa` prerenderizada con 200; y las fallas F1 a F4 con su salida. **Prerenderizar** es la primera pasada de la página: el servidor la arma como HTML y la manda antes de que exista ninguna conexión con el navegador, así que en esa pasada no hay JavaScript (T-N4.1.1, en la guía completa).
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/` del repositorio de guías, con `README.md` y `SALIDA.md`; revisión `aa7a889`.
- **Datos.** El tramo `RN99990040` es el de la historia HC-2 de [`Caso-De-Estudio.md`](Caso-De-Estudio.md); su id y sus tres puntos son ILUSTRATIVOS: el caso no da geometría en esta versión (la geometría es del Bloque 1, I6).
- **Lo que no se corrió.** El comando único con Node y el SDK en la misma máquina, y las fallas provocadas en un navegador: SIN VERIFICAR (`SALIDA.md` §10). El clic en un navegador sí corrió (Leaflet dibujando las líneas, el acuse llegando por el circuito a la página; §11). El **circuito** es la conexión que queda abierta entre el navegador y el servidor en el modo Interactive Server: por ella viajan el clic hacia el C# y el cambio de vuelta a la página. La sostiene **SignalR**, la biblioteca de ASP.NET Core para conexiones abiertas en las dos direcciones (T-N4.1.1, en la guía completa).

**Cómo se corre.** Desde la raíz del repositorio de guías se abren dos contenedores, porque ninguna imagen trae Node y el SDK juntos; las órdenes de cada sección se escriben adentro. El orden importa: primero el de Node (deja `dist/` y `build/llamada-hacia-dotnet.json`), después el del SDK (`SALIDA.md`, «Qué se corrió»; las opciones de `docker run` se explican en U-N6.2 [en el complemento de Entorno], la unidad dueña):

```bash
# Node: los apartados 1 a 3 y las fallas F1 (primera mitad) y F4
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa/mapa-tramo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp \
  node@sha256:1314fb30ec37592d5845e5a160d522c0e680972aa534549940b8d73bde88481a sh

# .NET: los apartados 4 a 7 y las fallas F1 (segunda mitad), F2 y F3
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N4.21-Costura-Mapa \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

**Temas.** T-N4.10.1 Bundle y capa de interop (en la guía completa) · T-N4.10.2 El contrato entre los dos lenguajes (en la guía completa) · T-N4.10.3 La cadena de construcción (en la guía completa) · T-N4.10.4 Verificar la costura (en la guía completa)

<a id="u-n4-7"></a>
## U-N4.7 Usabilidad breve y accesibilidad

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: esencial (la prueba con un usuario y su tasa de éxito) · complementario (heurísticas, tiempo en tarea y accesibilidad) · opcional (SUS)

**Qué es.** La pantalla del alta de un tramo ya está especificada ([U-N4.2](#u-n4-2)) y construida ([U-N4.3](#u-n4-3)), y sus pruebas automáticas dicen que hace lo que el flujo pide. Ninguna de esas pruebas dice si una persona de carga, sentada frente a la pantalla por primera vez, la puede usar. Esta unidad enseña a averiguarlo con cuatro instrumentos que miden cosas distintas: la revisión de un especialista contra una lista, sin participantes (T-N4.7.1, en la guía completa); la prueba de una tarea con una persona real, que da la tasa de éxito (T-N4.7.2, en la guía completa); el tiempo en tarea y el cuestionario SUS, que sirven para comparar dos versiones (T-N4.7.3, en la guía completa); y los requisitos de accesibilidad escritos de modo que una prueba los pueda hacer fallar (T-N4.7.4, en la guía completa). Es la «usabilidad breve» que pide el Plan de Trabajo de la PPS: «Usabilidad de una sola tarea (alta de tramo y bacheo) con un usuario de carga» (tarea T8).

**Para quién.** El practicante (perfiles A, B y C) que cierra el panel del caso: el alta del tramo (E1, el escenario conducido del marco de referencia) y, con el mismo guion, la del bacheo (E2). Las tablas de la parte 3 nombran también los otros escenarios (en el marco de referencia) (E3 a E7) y los contextos C1 a C5, que cambian la respuesta dentro de un escenario. El actor que se observa es un usuario de carga, el nivel 2 del caso. La unidad entra en el incremento I5, el cierre, antes de [U-N5.7](Guia-2-Preliminar.md#u-n5-7) de la guía 2. Allí, T-N5.7.2 (en la guía 2), «Usabilidad breve», hace la misma pregunta que esta unidad, con las dos tareas: «¿Puede una persona dar de alta un tramo y un bacheo sin ayuda?». Esta unidad enseña a conducir y medir la prueba; U-N5.7 la pone en el plan de pruebas y registra los defectos que deja.

**Qué deja.** Un guion y una planilla para la prueba de una tarea, una sesión conducida por un practicante y observada por otro, con su registro (tarea, resultado y hallazgos), y dos requisitos de accesibilidad con su identificador, su criterio de WCAG 2.2 y una prueba que falla cuando el requisito no se cumple. Se comprueba con el registro de la sesión (la evaluación que fija la unidad) y con el punto 1 de la definición de terminado del Plan de Trabajo, «criterios de aceptación demostrados ante un compañero»: el compañero que observa es quien da fe del resultado.

**Qué hay que saber antes.**
- [U-N4.2](#u-n4-2) (guía 1, «Flujo e inventario de estados»): el flujo `FLU-ALTA-TRAMO`, la tabla de estados y el texto de cada error. La pantalla que se evalúa aquí es esa.
- [U-N4.3](#u-n4-3) (guía 1, «Formularios, validación y ABM»): el formulario del alta y el rechazo de la API mostrado en su campo.
- T-N3.1.3 (en la guía completa) (guía 1): qué quieren decir 400 y 422.
- La historia HC-2 del caso, con sus criterios «dado, cuando, entonces»: se da hecha en `Caso-De-Estudio.md`; se aprende en la guía 3, [U-N7.3](Guia-3-Preliminar.md#u-n7-3).
- Leer una prueba con bUnit: se da hecho en las pruebas del ejemplo; se aprende en la guía 2, T-N5.5.2 (en la guía 2).
- Correr un contenedor: U-N6.2 (en el complemento de Entorno) (complemento de Entorno).

**Ejemplo base: EJ-N4.14 (AC), la evaluación del alta de un tramo.** Lo usan las cuatro secciones; cada una muestra la parte que le toca.
- **Qué demuestra.** Cómo se evalúa la pantalla `/tramos/nuevo` después de construirla: el guion y la planilla de la prueba con un usuario de carga (`USABILIDAD/Guion.md` y `USABILIDAD/Registro.md`), la revisión heurística con su evidencia (`USABILIDAD/Revision-Heuristica.md`) y dos requisitos de accesibilidad de nivel A (`ACCESIBILIDAD.md`), cada uno con sus pruebas y una falla provocada que la prueba detecta.
- **Precondiciones.** Es una copia de EJ-N4.10, el ejemplo de [U-N4.2](#u-n4-2), con el prefijo cambiado: la misma solución, un proyecto por capa, el panel que nombra sólo `Contracts`. Lo que crece: cada campo del formulario dice, con `aria-describedby`, dónde están su ayuda y su mensaje de error, y se suman las pruebas de `tests/EJ-N4.14.Tramos.Panel.Tests/Accesibilidad/`. Pide el SDK que fija `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; para las pruebas con base y con la API, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, leído con `docker image inspect` el 2026-12-09). Las pruebas usan NUnit 4.3.2 y bUnit 2.15.2, las versiones de `Directory.Packages.props` en la raíz del repositorio de guías. Para la prueba con un usuario: el panel y la API corriendo, un navegador, una persona de carga que no vio la pantalla y dos practicantes.
- **Resultado esperado.** 194 pruebas en verde con base y con la API (72 del panel); 14 de ellas comprueban los dos requisitos de accesibilidad, 10 sin API y 4 contra la API por loopback. Dos fallas provocadas fallan como corresponde, y en las dos la pantalla se ve igual y las pruebas del flujo siguen en verde (T-N4.7.4 [en la guía completa], parte 4).
- **Dónde.** `Ejemplos/01-Clean/EJ-N4.14-Usabilidad-Alta/` del repositorio de guías, con `README.md`, `FLU-ALTA-TRAMO.md`, `ACCESIBILIDAD.md`, `USABILIDAD/` y `SALIDA.md` (corrida del 2026-12-09); revisión `aa7a889`.
- **Lo que no se comprobó** (SIN VERIFICAR): **la prueba con un usuario no se condujo**, y `Registro.md` es la planilla vacía: ninguna tasa de éxito ni tiempo en tarea de este capítulo sale de una sesión. Tampoco se miró la pantalla en un navegador (el recorrido con Tab, el foco visible, lo que anuncia un lector de pantalla): las pruebas leen el HTML que dibuja bUnit y el que manda el servidor. El alta del bacheo, la otra tarea de T8, no está en esta copia: su pantalla es la de EJ-N4.11 ([U-N4.3](#u-n4-3)), y su consigna está en la parte 4 de T-N4.7.2 (en la guía completa).
- **Los datos** (el tramo `RN99990040`, la ruta `RN9999`) son los del conjunto de ejemplo del caso: ILUSTRATIVO.

**Temas.** T-N4.7.1 Heurísticas de Nielsen (en la guía completa) · T-N4.7.2 Tasa de éxito de tarea (en la guía completa) · T-N4.7.3 Tiempo en tarea y SUS (en la guía completa) · T-N4.7.4 Accesibilidad verificable (en la guía completa)

<a id="u-n4-8"></a>
## U-N4.8 Captura sin conexión (C2)

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

Marca PPS: opcional (la carga desde el celular es la etapa 5 del Plan de Trabajo de la PPS, «última, por decisión del organismo») 

**Qué es.** El panel del caso no sirve sin señal, y la razón está en cómo corre. Con Interactive Server, el modo de render del panel (T-N4.1.1, en la guía completa), el C# de cada página corre en el servidor y el navegador sólo muestra lo que el servidor le manda por una conexión abierta, el circuito. Microsoft lo dice entre las limitaciones de ese modelo: «There's no offline support. If the client connection fails, interactivity fails» (Microsoft Learn, *ASP.NET Core Blazor hosting models*, `MS-HOST`). En la tabla de esa página que compara los tres modelos, la fila «Run apps offline once downloaded» marca *Not supported* para Blazor Server y *Supported* para Blazor WebAssembly y Blazor Hybrid, y la página concluye: «If an app must run offline, standalone Blazor WebAssembly and Blazor Hybrid are the best choices» (`MS-HOST`). El Plan de Trabajo de la PPS saca la misma consecuencia: el panel «no funciona sin conexión → la carga desde el celular (Etapa 5) necesitará otro cliente» . Ese otro cliente, la app que registra un hallazgo en el camino con un toque y sin señal, se enseña en la guía 7, U-N13.1 (en la guía 7) a U-N13.8, A CONSTRUIR. Esta unidad deja dos de sus temas como remisiones a esa guía y enseña uno solo, como contraste con el panel: cómo organiza una pantalla una app nativa con .NET MAUI y el patrón MVVM (T-N4.8.2, en la guía completa).

E5 y C2 son ids del marco de referencia: E5 es el escenario «Relevamiento sin señal: un toque crea el hallazgo», fuera del compromiso de la PPS; C2 es el contexto del cliente, el panel web o la captura en el teléfono (contextos [en el marco de referencia]).

**Para quién.** El practicante que va a pasar a la extensión móvil de la PPS (la ruta de lectura RL-6 del marco, que sigue con la guía 7) y el que quiere saber, antes de prometer una carga «desde el celular», por qué el panel no la resuelve. La persona que usaría la app es la de la cuadrilla, que en el caso sólo aparece en E5.

**Qué deja.** Explicar, con la tabla de modelos de hospedaje de Microsoft, por qué el panel no corre sin conexión y qué modelos sí (WebAssembly autónomo y Hybrid); y señalar, en una pantalla MAUI existente, dónde vive su estado, qué línea lo une con la vista y por dónde llega un toque a una acción. Se comprueba con la pregunta identificadora de T-N4.8.2 (en la guía completa) y con sus preguntas guía: la unidad es de identificación y no ejercita ningún punto de la definición de terminado del Plan de Trabajo.

**Qué hay que saber antes.**
- [U-N4.1](#u-n4-1) (guía 1, «Página Interactive Server»): Interactive Server, el circuito y el componente Razor, que aquí es el término de comparación.
- [U-N4.2](#u-n4-2) (guía 1, «Flujo e inventario de estados»): el inventario de estados de una pantalla (vacío, cargando, con datos…) y la enumeración con un valor por estado (T-N4.2.2, en la guía completa). El ejemplo de esta unidad hace lo mismo con su lista.
- El contenedor de servicios y el registro con su vida ([U-N1.10](#u-n1-10) y T-N1.3.3 [en la guía completa]): la app del ejemplo arma sus pantallas con él.
- Leer XML: se da por sabido; ninguna unidad del temario lo enseña. Lo que hace falta de XAML se dice en la parte 2 de T-N4.8.2 (en la guía completa).

**Temas.** T-N4.8.1 Blazor Hybrid (en la guía completa) · T-N4.8.2 MVVM en MAUI (en la guía completa) · T-N4.8.3 Captura de un toque (en la guía completa)

<a id="h-1"></a>
## H-1 Guía de usuario por nivel (ficha de hueco)

**Qué falta.** La guía de usuario del panel del caso, con una sección por nivel: qué ve y qué puede hacer quien consulta (nivel 1) y quien carga datos (nivel 2), los dos niveles que construye el compromiso ([matriz nivel × operación](Caso-De-Estudio.md#cde-matriz)). Los niveles 3 y 4 no tienen filas en esa matriz: el 3 (analista de priorización) está previsto sin funciones propias, y el 4 (administrador) se crea en el primer arranque. Si la guía les dedica una sección o no, es criterio de quien la construya. La pide el Plan de Trabajo de la PPS en su tarea 9, «Documentación técnica y de usuario»: «Redactar la guía de usuario del módulo, con una sección por nivel de usuario». A CONSTRUIR.
