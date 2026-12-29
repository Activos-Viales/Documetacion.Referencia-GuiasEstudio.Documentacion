# Falta G12: revisión ligera (fase 1236, carta 031)

**Veredicto: CONFORME, después de corregir la forma.** Corregí con `Notas/diffs/G12.1236.revision.py` y rehice los diffs de U-N4.10, U-N4.7 y U-N4.8 contra el original.

## Lo que comprobé
- **Diffs:** los cinco guardados coincidían con el original. No se pierde ningún bloque de código: 41, 16, 4 y 1 siguen iguales y en orden. Hay dos bloques nuevos, uno con las órdenes de U-N4.10 y otro con las del Anexo. No falta ningún enlace ni ninguna cita «…». `#mr-escenarios`, `#mr-contextos` y `#mr-incrementos` existen en el marco.
- **Pistas:** hay 48 preguntas, y cada una tiene su pista.
- **Órdenes:** las sumadas son las de las `SALIDA.md` de EJ-N4.21 y EJ-N2.15. Las dos que faltan, que el ajustador anotó, siguen faltando.
- **`RG/`:** sin cambios en EJ-N2.15, EJ-N4.15, EJ-N4.16 ni EJ-N4.21.

## Lo que corregí (forma)
1. **Anclas a la vista:** 10 `PA:L…` (1 en U-N4.10 y 9 en U-N4.7) y 3 `FPT:L…` (U-N4.7) pasan a `<!-- etapa 6: … -->`, como hicieron G6 a G10. El texto ya nombraba el Plan. Fuera de comentario sólo queda `DOC-UX:L…`, una fuente pública con URL en «Fuentes».
2. **Pistas que daban la respuesta (T-N4.7.1):** «la fila 9» y «la fila 6» coincidían con el número de la heurística que se pregunta. Ahora dicen «la tabla de la parte 4».
3. **Pistas de U-N4.7 y U-N4.8 (29):** iban en la misma línea y sin enlace. Ahora van debajo, como pide la carta, y empiezan con el ancla del tema (`[T-N4.7.1](#t-n4-7-1): …`). El texto de la pista es el mismo.

## Caracteres (`wc -m`)
G12 queda en 261.081 (antes 254.822: +6.259, +2,5 %). Los cambios están en U-N4.10 (109.123), U-N4.7 (107.754) y U-N4.8 (25.335). H-1 y el Anexo no cambian.

## Para la presidencia
Faltan dos órdenes de U-N4.10:
- **Paso 4:** la que devuelve `dist/`.
- **Paso 5:** el `rm` sólo de la biblioteca. La única que hay está en F2 y borra también el panel.
