# Falta: G9, el revisor ligero (fase 1236)

**Veredicto: CONFORME**, con tres correcciones de forma hechas.

## Lo comprobado

- **Diffs.** Aplicados al revés, dan los `wc -m` de antes del ajustador. Contra esa copia previa no se perdió ningún bloque de código (U-N3.5 suma uno), ninguna URL de enlace ni ninguna cita «…». Ninguna ancla `#` apunta a un id inexistente, fuera de las `#mr-*` marcadas `<!-- etapa 6 -->`.
- **Pistas.** Hay 15, 11, 5 y 15 preguntas con pista. Ninguna de las 20 nuevas da la respuesta: remiten a la parte, la tabla o el ejemplo. La pregunta 2 de T-N4.2.1 avisa que la guía no la responde (HC-2).
- **Órdenes.** El bloque nuevo de U-N3.5 es igual, carácter por carácter, a `SALIDA.md` L12-L25 de EJ-N3.14. La orden de las 15 pruebas de U-N4.2 es la del paso 4 sin `--no-build` y sin el `grep`, como la correría el lector. U-N3.6 trae las órdenes de sus dos fallas.
- **Siglas.** E1 a E7 y C1 a C5 remiten al marco en la primera aparición de cada capítulo (L8). No queda `PC:L`, `PA:L`, `ART`, `TR-G1` ni `MR` fuera de un comentario.

## Lo corregido (`Notas/diffs/<capítulo>.1236.revision.diff`)

1. U-N3.5: «las del bloque anterior» quedó apuntando al bloque nuevo de `docker`. Ahora dice «las del bloque del `README.md`, el primero de esta parte».
2. U-N3.5: la frase de la clave del administrador empezaba con un espacio y repetía la presentación. Saqué las dos cosas. `wc -m`: 73.583 → 73.572.
3. U-N4.2, «Fuentes» de T-N4.2.2: «misma revisión» había perdido su referente al pasar `DOC-UX` a sigla. Ahora dice «revisión `19fa5b9`». `wc -m`: 88.629 → 88.633.

## Para la presidencia

- U-N3.5, parte 4 de T-N3.5.2: el texto no dice en qué orden van los dos bloques. Primero hay que levantar los contenedores. Además, dentro del SDK `CLAVE_BASE` ya llega, así que si se repite la primera línea del bloque del `README.md` cambia la clave y deja de coincidir con la de la base. Es de contenido y no lo toqué.
- Hago mías las notas 1 y 2 del ajustador.
