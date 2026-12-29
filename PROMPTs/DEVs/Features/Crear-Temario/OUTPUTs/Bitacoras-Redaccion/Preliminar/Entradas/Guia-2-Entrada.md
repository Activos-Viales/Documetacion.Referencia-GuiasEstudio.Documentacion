# Guía 2 · Pruebas: unitarias, de integración y E2E

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

## Cómo leer esta guía

**Qué trae esta versión.** El índice completo de la guía, la apertura de cada uno de sus ocho capítulos y un capítulo entero: U-N5.1, «Qué es una prueba y sus tipos». Es el que enseña «la prueba depende de la capa» (T-N5.1.4), la idea que aplican después las guías 3, 5, 6 y 7. Una sección que no está se nombra sin enlace: «T-N5.4.2 (en la guía completa)», o «(en la guía 1)» si es de otra pieza; dentro de un paréntesis, la nota va entre corchetes.

**Para quién es.** Para el practicante de la práctica profesional supervisada (PPS) que ya construyó las capas de la guía 1 y tiene que demostrar que lo construido cumple. En el Plan de Trabajo de la PPS, uno de los tres perfiles de practicante, el B, es el referente de pruebas. También sirve a quien lee las guías 3, 5, 6 y 7, cuyos capítulos de pruebas aplican temas de ésta.

**Qué deja.** Saber decidir qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo. En artefactos: una prueba unitaria por regla del tramo, vista fallar antes de pasar («en rojo»); una prueba de la API dentro del mismo proceso, sin red; una prueba contra la base real, PostgreSQL con PostGIS, con la cuenta de la aplicación; la matriz que une cada criterio de aceptación con su caso; un plan de pruebas de una página; el registro de defectos de una sesión de usabilidad; el informe de aceptación, y las pruebas separadas en la integración continua (CI). La prueba de punta a punta (E2E), que recorre la aplicación como un usuario, va completa y es opcional.

**Qué hay que saber antes.** La guía 1: las capas, la regla de dependencia, la API, la identidad y el panel. Para U-N5.1 alcanza con U-N1.2 y, en T-N5.1.4, con U-N1.3, U-N1.5 y T-N1.9.2. Del complemento de Entorno, U-N6.1 a U-N6.5, que no viene en esta versión. Las historias de usuario con sus criterios se enseñan en la guía 3 (U-N7.3); aquí se usan como dato, tal como están en `Caso-De-Estudio.md`, el anexo de esta versión.

**Las siglas.** U-… es un capítulo, T-… una sección y EJ-… un ejemplo. Los escenarios que usa esta guía son E1, E2, E4 y E7; ellos, los contextos (C1 a C5) y los demás términos del caso están en «Términos del caso», debajo.

**La ruta RL-1.** Es la del novato: empieza por el caso de estudio y sigue con las guías 1, 2 y 3, en ese orden. La guía 2 se lee entera, después de la 1 y antes de la 3, en el orden del índice.

**La marca PPS.** Cada capítulo y cada tema dicen «Marca PPS» con uno de cuatro valores: esencial, complementario, opcional o sin fuente en el Plan. La marca dice qué usa la PPS según su Plan de Trabajo, no cuánto se desarrolla el tema: la guía va completa. Aquí, la prueba de punta a punta es opcional, y U-N5.8 tiene dos marcas, una por parte.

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

![Guía 2 · Pruebas: ¿qué prueba lleva cada capa?](Images/LG-02-pantalla.png)

La lámina es una pizarra de la guía entera en una sola hoja alta (2.400 × 8.444 píxeles): conviene abrirla aparte y recorrerla con zoom. Arriba, el arco de la guía: «cómo se decide qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo: desde la pregunta de una prueba hasta las suites en verde en cada integración», y la pregunta que la abre: «¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio?».

Debajo, la guía baja en ocho pasos, uno por capítulo. Cada paso tiene tres columnas:
- a la izquierda, el paso, su pregunta y sus temas; en el paso 1, las capas de la guía 1 en estratos, con la prueba que admite cada una;
- al centro, en una caja gris, el artefacto que deja el paso, con la flecha al siguiente;
- a la derecha, un ejemplo del caso vial, un par malo frente a bueno, notas de «qué no es» y remisiones.

Dos ciclos se ven dibujados: escribir la prueba, verla en rojo y corregir (paso 2), y la vuelta del paso 8 al paso 2 cuando la integración continua da rojo. Al pie, «Las pruebas por línea» compara la línea B, el desarrollo tradicional de la guía 3, con la línea C, el desarrollo guiado por especificaciones de la guía 5. «→ guía n» quiere decir que eso se estudia en otra guía.

## Índice de la guía

Un capítulo por línea, con la pregunta que responde y su marca PPS. **Entero** quiere decir que el capítulo va completo en esta versión; los demás van con su apertura.

1. U-N5.1 Qué es una prueba y sus tipos. ¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto, y cuánto de lo real tiene que participar? · esencial · **Entero**
2. U-N5.2 Unitarias y dobles. ¿Cómo verifico una regla del tramo sin base ni pantalla? · esencial
3. U-N5.3 Integración en proceso de la API. ¿Cómo entro como un cliente, pero sin red? · esencial
4. U-N5.4 Integración contra PostGIS real. ¿Cómo verifico lo que sólo la base sabe? · esencial con la cuenta de la aplicación; las demás cuentas, complementario; Testcontainers (una biblioteca que levanta la base en un contenedor durante la prueba), opcional
5. U-N5.5 E2E y componentes. ¿Cómo compruebo en cada cambio, sin una persona, que la pantalla cumple? · opcional
6. U-N5.6 Del criterio al caso; terminado. ¿Cuándo puedo decir que una historia está hecha? · esencial; T-N5.6.2, complementario
7. U-N5.7 Plan, usabilidad y defectos. ¿Qué decidimos no probar, y quién lo firmó? · esencial
8. U-N5.8 Prueba en CI y como verificación de la spec. ¿Cómo sé que cada integración deja las pruebas en verde sin correrlas a mano? · la parte de CI, opcional; la de la spec (la especificación de la guía 5), sin fuente en el Plan
