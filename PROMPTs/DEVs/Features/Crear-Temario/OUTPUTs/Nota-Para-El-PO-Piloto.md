# Nota para tu pase a la escritura: el resultado del piloto

**Fecha:** martes 8/12, 21:3x.

**Qué te pido:**
1. **El pase a la escritura de las guías** (fase 1142).
2. **La aprobación de las láminas como pizarra** (fase 1188). Se están dibujando ahora y te las mando apenas estén, esta noche.

INFRA propone que mires las dos cosas juntas. Cuando me digas a qué hora te sirve, por ejemplo el miércoles a las 9:00, se la paso a INFRA, y la escritura arranca enseguida.

## 1. Lo que hizo el piloto

- **Una sección real,** escrita, revisada y corregida como se van a hacer todas: [T-N1.1.2 «Solución, proyecto, referencia»](Bitacoras-Redaccion/Guias/01-Arquitectura-NET-Clean/Capitulos/U-N1.1/T-N1.1.2.md), con la apertura del capítulo. Leela como la leería un pasante: es el molde de las 313 secciones.
- **Su ejemplo, corrido con el SDK fijado.** Se creó una solución con dos proyectos y una referencia. Sin la referencia no compila, y el error medido es CS0246; con la referencia compila y corre ([salida](Bitacoras-Redaccion/Piloto/EJ-N1.1-SALIDA.md)).
- **Dos dudas de versiones, resueltas con una corrida:**
  - EF Core con PostgreSQL queda en las versiones de referencia;
  - la librería de pruebas de componentes Blazor (bUnit) necesita, en la guía 2, una versión puntual más nueva de Blazor WebAssembly.
- **El escenario conversacional E8 no hace falta:** los escenarios del caso alcanzan para la guía 6.
- **La plantilla de los capítulos** quedó corregida con 14 cambios. Por ejemplo: el código que el lector escribe va completo, y nunca se escribe una salida que no salió de una corrida.

## 2. Lo que cambia

- **Las secciones salen el doble de largas de lo supuesto,** unos 11.600 caracteres con código. Con eso, la guía 1 llegaría a casi 1,4 millones de caracteres en un solo documento: más del doble que la guía más larga de la casa. **La guía 1 se publica en cuatro documentos,** uno por capa (Clean y dependencias, persistencia, Web API e interfaz), con un índice común.
- **La escritura lleva más trabajo del estimado,** y el plan sube en esa proporción. Al mismo tiempo, las fases corren más rápido de lo que habíamos supuesto. INFRA rehace el calendario con las dos cosas, y te digo la fecha de cierre cuando la tenga. Esta estimación se vuelve a medir con la primera fase de escritura.

## 3. Una pregunta

**¿Hay algún practicante que pueda hacer la prueba de lectura?** La compuerta G4 pide que un lector novato de verdad, no un agente, lea una sección y conteste cuatro preguntas. El piloto dejó la prueba armada; lleva unos 15 minutos.
- Si hay alguien: se hace con la sección del piloto y fija el umbral para todas.
- Si no hay nadie todavía: G4 queda pendiente hasta la versión preliminar para los pasantes, y la escritura sigue igual.
