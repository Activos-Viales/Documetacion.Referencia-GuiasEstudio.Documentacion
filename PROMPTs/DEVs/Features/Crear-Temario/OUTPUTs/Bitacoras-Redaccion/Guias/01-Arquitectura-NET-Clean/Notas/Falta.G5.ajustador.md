# Falta: ajustador del grupo G5 (fase 1236)

Capítulos: U-N2.8, U-N2.4, U-N2.5 y U-N2.6. Script: `Notas/diffs/G5.1236.ajuste.py`; diffs: `Notas/diffs/<capítulo>.1236.diff`. Sólo cambió texto fuera de los bloques de código: los 98 bloques de antes siguen iguales y en orden, y no se perdió ningún enlace ni ninguna cita «…» (comprobado con un script).

| Capítulo | Preguntas con pista | Sin pista | Órdenes sumadas | `wc -m` antes → después |
| --- | --- | --- | --- | --- |
| U-N2.4 | 15 de 15 | 0 | pasos 6, 7, 9 y 13 de EJ-N2.9 (y el 8, que da el script del 13) | 64.690 → 70.191 |
| U-N2.5 | 10 de 10 | 0 | pasos 3, 7 y 8 de EJ-N2.11 | 65.833 → 69.401 |
| U-N2.6 | 9 de 9 | 0 | ninguna: el paso 0 y los guiones 1 a 3 ya traían su orden | 54.761 → 55.963 |
| U-N2.8 | 15 de 15 | 0 | ninguna: los pasos 1, 3, 4, 6, 7, 8, 10 y 12 ya la traían | 57.553 → 59.180 |
| **Total** | **49 de 49** | **0** | **2 bloques «Cómo se corre»** | **242.837 → 254.735 (+11.898)** |

Cada pista va como subviñeta («*Pista:*»), con el ancla del tema y la parte. No da la respuesta.

**Pistas cuya respuesta no está en la guía** (la pista lo dice; para la presidencia):
- U-N2.4, T-N2.4.1: borrar la fila del historial y volver a aplicar (no se corrió).
- U-N2.4, T-N2.4.2: qué hace la migración antes del `DeleteData` para traducir códigos.
- U-N2.4, T-N2.4.3: la exportación real de 900 tramos (pregunta abierta del temario).
- U-N2.5, T-N2.5.2: volver atrás una baja por error.

**Las órdenes.** Se copiaron de `SALIDA.md` («Qué se corrió» y la línea `$` de cada paso), con los contenedores, como las escribe el lector. Para la presidencia:
- EJ-N2.9 y EJ-N2.11, paso 1: `SALIDA.md` nombra `dotnet build` sin argumentos en la tabla (EJ-N2.11) o con `| tail` (EJ-N2.9); va la orden sin el recorte.
- EJ-N2.11: `SALIDA.md` imprime el filtro y `--logger console;verbosity=detailed` sin comillas (lo avisa); se escriben con comillas, porque sin ellas `bash` corta en el `;`.
- EJ-N2.11, paso 5 (la base de las precondiciones): la orden sale del `README.md`, porque `SALIDA.md` no trae su línea `$`.
- No faltó ninguna orden en `SALIDA.md` para un paso que se manda reproducir.

**El ajuste mecánico.**
- Fuentes: 32 cambios. 23 fechas de consulta y 4 `updated_at` salen de las citas en línea (U-N2.5 12, U-N2.6 7, U-N2.8 8; «Fuentes» de la misma sección ya los trae). Además pasan a forma corta 5 entradas de «Fuentes» repetidas en el capítulo: U-N2.4 ×2 y U-N2.8 ×1, sin fecha y con el enlace intacto; U-N2.6 ×2, con la URL visible cambiada por «cita completa en [T-N2.6.1](#t-n2-6-1), parte 7». Ningún destino de enlace cambió.
- Versión y entorno: 0. Todas las menciones están en «Precondiciones», «Dónde» o «Qué se necesita», o acompañan una medida (M5).
- «En C1 no hay diferencia»: 0. Los 10 párrafos con «En C1» dicen qué cambia con C.

**Siglas.** Los cuatro «Para quién» remiten E1 a E7 y C1 a C5 a `#mr-escenarios` y `#mr-contextos` (con `<!-- etapa 6 -->`), y U-N2.5 explica E1 y E2. En U-N2.6, `ART` §5.1.3 y `DET` §3.6 (×2) pasan a comentario `<!-- etapa 6: … -->` y en el texto queda «temario». No hay `PC:` en el grupo.

**Fuera de esta fase:** U-N2.5, «sin los `using`» (pendiente M4 de la presidencia), no se tocó.
