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
