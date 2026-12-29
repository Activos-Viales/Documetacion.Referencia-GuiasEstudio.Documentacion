# Falta G11: revisión ligera (fase 1236, carta 031)

**Veredicto: CONFORME.** No corregí nada: no encontré errores de forma.

## Lo que comprobé

- **Los diffs:** revertidos dan los originales (132.574, 83.897 y 29.086) y rehechos coinciden con los guardados.
- **Lo que no se rompe:** los 83 bloques de código (48, 25 y 10) siguen iguales y en el mismo orden, y hay 8 bloques nuevos (1, 5 y 2). No se perdió ningún enlace ni ninguna cita «…» de 20 caracteres o más. Los enlaces nuevos van a `#u-n4-4` y a `#mr-escenarios`, `#mr-contextos` y `#mr-incrementos`, que existen en el marco (líneas 65, 86 y 135). Los enlaces a guías posteriores que no resuelven (`#t-n5-5-2`, `#u-n12-9`, `#t-n13-*` y otros) ya estaban antes.
- **Pistas:** 31, 10 y 5 preguntas, y cada una tiene su pista debajo. Todas remiten a una parte, un bloque o un paso, y ninguna da la respuesta.
- **Órdenes:** cada línea nueva está en la `SALIDA.md` de EJ-N4.6, EJ-N4.12 o EJ-N4.18, con dos adaptaciones: `<tapada>` pasa a `<clave>`, y en EJ-N4.6 sale `-p 5091:5091`, que era de la contraprueba. Cada falla provocada y cada «Cómo se corre» trae su bloque. Confirmé las tres que faltan en EJ-N4.12: la `SALIDA.md` usa `/tmp/*.orig`, `<token>` y los relanzamientos, pero no tiene la copia previa, ni cómo se obtiene el token, ni la orden que para los procesos.
- **Siglas:** E, C e I se explican en «Para quién» o en la marca PPS y remiten a `MR`. Fuera de comentario no queda ningún `PC:`, `PA:` ni `ART`.
- `RG/`: los ejemplos usados no tienen cambios.

## Para la presidencia

1. Las tres órdenes de EJ-N4.12 (nota del ajustador): sin ellas, el lector no puede deshacer las fallas de los pasos 6, 7, 11 y 12.
2. Se adaptó la orden de EJ-N4.6 (se quitó el 5091). Es lo que correría el lector, pero no es copia literal. ¿Se acepta como criterio?
