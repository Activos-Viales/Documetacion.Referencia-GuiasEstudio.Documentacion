# Falta G10: revisión ligera (fase 1236, carta 031)

**Veredicto: CONFORME.** No corregí nada: no encontré errores de forma.

## Lo que comprobé

- **El diff:** revertido da el original (174.044) y rehecho coincide con el guardado.
- **Lo que no se rompe:** los 51 bloques de código siguen iguales y en el mismo orden, y hay 7 bloques nuevos. No falta ninguno de los 119 enlaces de antes ni ninguna cita «…» de 20 caracteres o más. Los 39 enlaces nuevos van a `#t-n4-3-*` y `#u-n4-3`, que existen, y a `#mr-escenarios` y `#mr-contextos`, que existen en el marco (líneas 65 y 86).
- **Pistas:** hay 26 preguntas y 26 pistas. Todas remiten a una parte, un bloque o un paso, y ninguna da la respuesta.
- **Órdenes:** el bloque de la apertura y `dotnet test … Category\!=Api` son los de la `SALIDA.md` de EJ-N4.20. Las 5 órdenes de las fallas son las de las `SALIDA.md`, salvo `--no-build`. Faltan, y la nota del ajustador las anota: el arranque de la API y del panel (paso 8), los `curl` al panel (paso 10) y cómo deshacer cada falla. El «Probalo con 23 tramos» de T-N4.3.2 tampoco tiene corrida, y su pista lo dice.
- **Siglas:** E1 a E7 y C1 a C5 se explican en «Para quién» y remiten al marco. Fuera de comentario no queda ningún `ART`, `PC:` ni `PA:` (antes había 13).
- `RG/`: EJ-N4.11 y EJ-N4.20 no tienen cambios.

## Para la presidencia

1. **Se quitaron las respuestas entre paréntesis** de las preguntas 1 y 2 de T-N4.3.1. La carta prohíbe la respuesta en la pista, no en la pregunta, y la 026 pide sumar, no podar. ¿Se revierte? (el diff lo permite).
2. **`--no-build`:** está bien sacarlo. Las `SALIDA.md` no muestran un `dotnet build` entre el cambio y la prueba, y el lector que copia la orden tal cual correría el binario viejo.
3. **C5 (ya estaba antes):** «Para quién» llama C5 a «un dato fuera del diccionario», pero el marco define C5 como «Estado de carga del dato: datos parciales o desiguales». Con la remisión al marco, la diferencia queda a la vista.
