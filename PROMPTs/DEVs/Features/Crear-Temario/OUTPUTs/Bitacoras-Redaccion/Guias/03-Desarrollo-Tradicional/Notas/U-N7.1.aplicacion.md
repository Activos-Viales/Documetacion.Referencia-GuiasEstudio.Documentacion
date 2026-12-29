# U-N7.1: notas del aplicador (fase 1151, 2026-12-09)

Sólo `U-N7.1.md`, con Edit: 27 líneas cambiadas, ninguna agregada. No se corrió nada; ningún hallazgo pide corrida.

**Verificado antes de aplicar (E1, 2026-12-09):**
- `SG` (`curl` 200, 34.943 B): las dos citas nuevas están textuales; *test* e *interview* dan 0.
- `JG:L229`, «el modelo dominante era Waterfall»; `MR` §7, línea B, textual.
- `PC:L102` es la fila de la plataforma.
- `grep -oi` sobre `PC` y `PA`: *riesgo* 14 (la revisión dijo 12; va mi medida), *usabilidad* 9, y 0 en los cuatro nombres de disciplina.
- `pdftotext -layout` 25.03.0 sobre el PDF de EJ-N7.11.

| # | Decisión | Qué se hizo |
| --- | --- | --- |
| 1 | aplicado | La pregunta y su pista, según la dirección. La pista del catálogo va a «Qué estudia» de Análisis de Negocio y de Software. |
| 2 | aplicado | «define… y recomienda soluciones», en la respuesta, el «qué no es» y los puntos clave. |
| 3 | aplicado | La respuesta deja «sólo»; se citan de `SG` «Sprint Planning initiates…» y «The Product Goal is the long-term objective…»; «solo para el sprint actual» se atribuye a `JG`. Se corrigió la fila «Bueno» de la parte 6. «Cascada», con su cita de `JG` §2.3. «Fuentes» suma las secciones de `SG`. |
| 4 | aplicado | La ausencia lleva qué se buscó, dónde, el control y su límite. |
| 5 | no cambia el capítulo | A la presidencia: errata de `MR` §7 (la línea C «Parte del mismo descenso de producto que B»), para la cohesión (1163). |
| 6 | aplicado | *interview* y *test*, en la parte 2 y en la búsqueda de la parte 4. |
| 7 | en parte | Se rechaza «dos palabras pegadas»: el PDF corta «one-month» en el guion al final de la línea 406, y la extracción lee «onemonth»; la web dice «one-month». La frase lo dice así. |
| 8 | aplicado | «se comprobó», «se cotejaron». Las demás primeras personas son citas o la voz del equipo. |
| 9 | aplicado | La línea B, con la cita de `MR` §7. |
| 10 | aplicado | El ancla pasa a `PC:L102`; la fecha de `LD/` va sólo en T-N7.1.2. |
| 11 | aplicado | Glosas de una línea en la tabla, que ya es criterio. L116 lleva «(criterio de esta guía)», y la fila de L210 sale sin la afirmación sin ancla. |
| 12 | aplicado | La pregunta, según la dirección. C3: «el compromiso es el primero de tres incrementos» (`PC:L340`), y que se repase cada incremento queda como criterio. |

**Caracteres finales** (`wc -m`; entre paréntesis, antes): apertura 2.581 (2.581) · T-N7.1.1 13.044 (12.515) · T-N7.1.2 9.168 (9.081) · T-N7.1.3 12.272 (11.579) · T-N7.1.4 9.283 (9.006). Total 46.348 (44.762), un 3,5 % más. Sólo se quitó una fecha repetida.

**Largo:** T-N7.1.2 y T-N7.1.4 quedan por debajo de 11.000 (carta 026, línea 13). Es por diseño: la guía es de documentos y no trae código (decisión 8). Ninguna sección pasa de 30.000.

**Pendiente:** la revisión del PNG del mapa (presidencia). No hay nada pendiente de corrida ni ningún BLOQUEO.
