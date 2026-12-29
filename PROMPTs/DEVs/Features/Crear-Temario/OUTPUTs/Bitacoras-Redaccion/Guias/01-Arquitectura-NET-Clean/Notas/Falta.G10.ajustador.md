# Falta G10: ajustador (fase 1236, carta 031)

Capítulo: U-N4.3. Script con reemplazos que tienen que aparecer una sola vez (si no, aborta sin escribir). Diff: `Notas/diffs/U-N4.3.1236.diff`.

## Caracteres (`wc -m`)

| Tramo | Antes | Después |
| --- | --- | --- |
| Apertura | 8.707 | 10.709 |
| T-N4.3.1 | 33.234 | 34.138 |
| T-N4.3.2 | 42.741 | 43.729 |
| T-N4.3.3 | 47.313 | 48.316 |
| T-N4.3.4 | 19.167 | 20.204 |
| T-N4.3.5 | 22.882 | 23.595 |
| **Capítulo** | **174.044** | **180.691** (+6.647; +3,8 %) |

## §1.1 Ajuste mecánico

- **Fuentes:** la segunda cita completa de `MS-FV` («Fuentes» de T-N4.3.5) pasa a sigla, con remisión a T-N4.3.1. La URL y la fecha de consulta quedan una sola vez. `EF-SQL` y `MS-NAV` aparecen una vez cada una. No hay URL como destino de enlace.
- **Versión y entorno:** completos sólo en «Precondiciones» y «Dónde» de la apertura. EJ-N4.11 ya decía «las de EJ-N4.20». Sin cambios.
- **«En C1 no hay diferencia»:** 4 párrafos con la fórmula, y los 4 dicen qué cambia con C. Quedan.

## §1.2 Pistas

26 de 26 preguntas guía tienen su pista, en un subítem con ancla. Ninguna queda sin pista.

| Sección | Con pista |
| --- | --- |
| T-N4.3.1 | 6 |
| T-N4.3.2 | 5 |
| T-N4.3.3 | 5 |
| T-N4.3.4 | 5 |
| T-N4.3.5 | 5 |

- **Para la presidencia:** las preguntas 1 y 2 de T-N4.3.1 traían la respuesta entre paréntesis. La quité, porque la pista no debe darla; se ve en el diff y se puede revertir. La pregunta 2 de T-N4.3.3 traía `PA:L239`, que pasó a la pista como comentario.
- **Para la presidencia:** la pregunta 2 de T-N4.3.2 pide «Probalo con 23 tramos…». Ningún ejemplo corre el filtro en memoria sobre una página, y la `SALIDA.md` no trae una orden para hacerlo. La pista remite a los pasos 4 y 10 y dice que no hay corrida.

## §1.3 Órdenes

**Sumadas,** copiadas de las `SALIDA.md`:
- En la apertura, el bloque «Cómo se corre»: los `docker run` de la base y del SDK, la semilla y la carpeta `-w` de EJ-N4.11. Después, `dotnet build` y `dotnet test … --filter Category\!=Api` (pasos 1 y 14).
- Las 5 fallas provocadas tienen ahora su `dotnet test`: EJ-N4.11 pasos 11 y 12, y EJ-N4.20 pasos 11, 12 y 13.
- **Un cambio respecto de la salida:** quité `--no-build`. Con el archivo cambiado, `--no-build` corre el binario viejo y la falla no aparece. El resto de la orden está igual.

**Faltan.** No las inventé. Las dos primeras quedan además en un comentario `<!-- para la presidencia -->` en la apertura:
- la orden que levanta la API en 5080 y el panel en 5081 (paso 8, las 5 pruebas `Api`);
- los `curl` al panel del paso 10, que piden la lista de verificación de T-N4.3.4 y la pista de su pregunta 4;
- cómo se deshace cada falla: la salida usa `cp` desde un montaje de sólo lectura.

## §1.4 Siglas

- **E1 a E7 y C1 a C5:** se explican una vez, al final de «Para quién», y remiten al marco (`#mr-escenarios`, `#mr-contextos`, con `<!-- etapa 6 -->`). «Para quién» ya explicaba E1, E2, C2, C4 y C5.
- **Anclas de la bitácora:** las 13 visibles pasan a `<!-- etapa 6: … -->` (7 `ART`, 3 `PC` y, del mismo tipo, 3 `PA`). Fuera de comentario no queda ninguna.

## Control propio

- Los 51 bloques de código y salidas de antes siguen iguales y en el mismo orden; se suman 7 bloques nuevos.
- No se perdió ningún enlace ni ninguna cita «…» de 20 caracteres o más.
- Todas las anclas locales `#t-n4-3-*` tienen destino.
- No se tocó `RG/`.
