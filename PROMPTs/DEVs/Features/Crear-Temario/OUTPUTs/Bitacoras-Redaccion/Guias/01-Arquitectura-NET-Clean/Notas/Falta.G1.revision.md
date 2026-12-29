# Falta: G1, revisión ligera (fase 1236)

Capítulos U-N1.0, U-N1.9 y U-N1.1. Cada diff se revirtió sobre el capítulo actual y dio el «antes» del ajustador: 46.797, 79.282 y 48.187 caracteres.

**Veredicto: CONFORME**, con una corrección de forma.

## Lo comprobado

- **Código:** los bloques anteriores (5, 21 y 17) siguen iguales y en el mismo orden. Hay un bloque nuevo por capítulo, el de las órdenes.
- **URLs y citas:** no se perdió ninguna URL. Las citas literales entre «» siguen iguales.
- **Enlaces:** los nuevos apuntan a anclas `<a id>` que existen. `#mr-escenarios` está en `Marco-De-Referencia.md` y lleva `<!-- etapa 6 -->`.
- **Pistas:** 39 de 39 (8, 19 y 12), cada una debajo de su pregunta. Lo que nombran está en la parte que citan, y ninguna da la respuesta. Las dos respuestas que estaban entre paréntesis en T-N1.9.2 y T-N1.9.3 salieron, y siguen en la tabla P1 y en T-N1.9.4.
- **Órdenes:** se compararon con su `SALIDA.md` en `RG/`. U-N1.0 con `SALIDA-Ejercicios-CSharp.md`, pasos 0, 3 y 4. U-N1.1 con el `docker run` de EJ-N1.1. U-N1.9 con los pasos 3 a 7 de EJ-N1.17. Todas coinciden.
- **Siglas:** E1 a E7 y C1 a C5 se explican en la primera mención: L8 de cada capítulo y L615 del cierre de U-N1.9. `ART` se explica como «temario de las guías». No hay `PC:` ni `ART` L… fuera de un comentario. La cita completa de `ARQ` sigue en la primera «Fuentes» de U-N1.0 y de U-N1.1.

## Corrección de forma

- U-N1.9, T-N1.9.3, parte 5, pista 3: el rótulo era «¿Qué se le promete al consumidor?» y en la tabla dice «¿Qué se le promete al consumidor de la API?». Se corrigió, y el capítulo pasa a 82.661 caracteres. Se regeneró `diffs/U-N1.9.1236.diff`, y revertido sigue dando el «antes».

## Para la presidencia

- U-N1.0, T-N1.0.2, parte 4: el párrafo nuevo con las órdenes quedó entre «El criterio para darlas por buenas es tuyo:» y el Ejercicio 1. Se lee bien, pero los dos puntos ya no presentan los ejercicios.
