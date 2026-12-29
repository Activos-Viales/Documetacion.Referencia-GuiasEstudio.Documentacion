# Prueba de identificación de los capítulos enteros

PRELIMINAR · Versión de trabajo para la reunión con los pasantes. No está publicada y puede cambiar.

**Para qué sirve.** Comprueba si el capítulo se entendió: cada pregunta nombra una necesidad y oculta el concepto que la resuelve; por eso los grupos llevan el id de su sección, sin el título.

**Cómo se usa.** El pasante lee el capítulo. Después, sin él a la vista y en voz alta, nombra para cada pregunta **el concepto** que la resuelve y **el vecino**, el que se confunde con él y no la resuelve. Quien conduce anota, sin corregir.

**La pregunta crítica** trae datos que el capítulo no tiene: no alcanza con recordar el texto. Las demás son las del capítulo.

Las respuestas no están aquí: se comprueban en la parte 2 de la sección de cada grupo, en `Guia-n-Preliminar.md` (las críticas, en T-N1.1.2, T-N5.1.4, T-N7.3.3 y T-N7.3.4). El umbral se fija con las respuestas de los pasantes.

## Guía 1 · U-N1.1

**Crítica 1.** `Obras.Web` usa una clase de `Obras.Datos`; su `Program.cs` empieza con `using Obras.Datos;`, pero no compila. ¿Qué le falta, y por qué no alcanza con otro `using`?

**T-N1.1.1**
1. ¿Qué versión de la plataforma conviene para un sistema que tiene que seguir recibiendo parches cuando la práctica termine, y hasta cuándo los recibe?
2. ¿Cómo se consigue que cada integrante compile con la misma herramienta, aunque tenga otras instaladas?

**T-N1.1.2**
3. ¿Qué conjunto de archivos compila .NET de una vez, y entrega como un único archivo de código compilado?
4. ¿Qué archivo junta varios proyectos para abrirlos, compilarlos y probarlos juntos?
5. ¿Qué le permite a un proyecto usar los tipos de otro?

**T-N1.1.3**
6. ¿Cómo declara una parte del código lo que necesita que otro haga, sin saber quién lo hace?
7. ¿Qué tipo hace que dos objetos con los mismos datos cuenten como iguales, sin escribir la comparación?
8. ¿Cómo se impide crear un objeto con `new` sin pasar por el método que comprueba sus reglas?
9. ¿Cómo espera un método una respuesta que tarda, como la de la base, sin dejar bloqueado el hilo que lo corre?

## Guía 2 · U-N5.1

**Crítica 2.** Un registro de puentes (no está en el caso) con tres reglas: longitud no negativa; la base rechaza un código repetido; la cuenta de consulta no da de alta por la API. ¿En qué capa vive cada una, y qué prueba la responde levantando lo mínimo?

**T-N5.1.1**
10. ¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio?
11. ¿Qué tiene que decir una prueba cuando se pone en rojo, para que nadie tenga que investigar qué se rompió?

**T-N5.1.2**
12. ¿Cuánto de lo real tiene que participar para responder la pregunta de una prueba?
13. ¿Qué separa a dos pruebas que usan las dos la base real, si sólo una es de punta a punta?

**T-N5.1.3** no tiene pregunta propia.

**T-N5.1.4**
14. ¿Cuál es la capa más adentro donde puedo responder la pregunta de esta prueba?
15. ¿Por qué no subir siempre a la prueba que levanta todo, si ésa ve más?

## Guía 3 · U-N7.3

**Crítica 3.** En un consultorio que da turnos: «Como base de datos, quiero guardar los turnos con fecha y hora, para tener los datos». ¿Qué está mal, y cómo queda con un criterio «dado, cuando, entonces»?

**T-N7.3.1**
16. ¿Qué grandes capacidades necesita el producto?
17. ¿Cómo se llama una necesidad que vale para todas las capacidades del producto, pero que nadie usa por sí sola?

**T-N7.3.2**
18. ¿Cómo sabemos qué necesita cada rol del sistema?
19. ¿Qué es un enunciado suelto del tipo «Quiero ver los tramos dibujados en un mapa», tal como aparece en una primera charla con el organismo?

**T-N7.3.3**
20. ¿Qué puede hacer un usuario concreto?
21. ¿Quién tiene que estar del otro lado de la palabra «Como…» para que la frase cuente una necesidad?

**T-N7.3.4**
22. ¿Cómo sabe un compañero que la historia está cumplida?
23. ¿Qué parte de una historia dice lo que el sistema tiene que negarse a hacer?
