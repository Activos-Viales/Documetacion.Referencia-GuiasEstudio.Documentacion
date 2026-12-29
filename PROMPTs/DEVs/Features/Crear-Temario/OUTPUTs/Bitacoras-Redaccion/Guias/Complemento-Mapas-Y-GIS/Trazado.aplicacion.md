| Campo | Valor |
| --- | --- |
| Tipo | aplicación de la refutación |
| Fecha | 2026-12-08 |
| Pieza | C-MAP · `Trazado.md` 1.0 → 1.1 |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.3 |

# Aplicación de la refutación del trazado de C-MAP

| # | Verificación | Decisión | Cambio en `Trazado.md` |
| --- | --- | --- | --- |
| 1 | Confirmado: de 17 elementos, sólo el 2 era pregunta. El veredicto de LC-00 injerta «las preguntas literales» (`Veredicto-y-Especificacion.md:L26`) | Aplicado | §6: 15 elementos; del 2 al 11, los diez pares «¿pregunta? → artefacto» de la tabla. Boceto con la pregunta a la izquierda y el artefacto en el eje |
| 2 | Confirmado: U-N9.5 pide U-N9.2 y U-N9.4 (`ART` L1345) y estaba en la tanda 1 | Aplicado | §8: U-N9.5 sale de la tanda 1 y pasa a la tanda 4, en paralelo con EJ-N9.I, después de U-N9.4 |
| 3 | Confirmado: G2 se escribe en 1149 y N9 en 1150, y `PLAN` §6.3 (L468) pide «la parte que una guía usa va antes de esa guía». N9 §6 (L311) trae la fila «Entrega N5» con los criterios | Aplicado | §4: G2 toma los criterios de `ART` §5.8.2 (L1359-L1360) y de N9 §6, no de la sección escrita. §9: cruce para V-COO, con la alternativa de adelantar T-N9.3.3 y T-N9.3.4 a 1149 |
| 4 | Confirmado: P-14 (`ART` L572) da el autor desde QGIS al ADR de U-N1.7, y T-N2.5.1 (L739) dice «mecanismo: lo decide el ADR de T3». P-11 y P-14 están en §4.6 (L537), no en §10 | Aplicado | §3, fila U-N9.3: fuentes T-N2.5.1 y ADR de U-N1.7. §4: «el mecanismo del autor lo decide el ADR; aquí se comprueba». §9: P-14 completa y encabezado con §4.6 |
| 5 | Confirmado: `ART` L1375 declara `T09` anterior a la 2.0, y N9 §4.4 (L225) no trae U-N4.10 | Aplicado | §3, notas: «Fuentes anteriores a la 2.0», con la regla de que rigen `ART` §5.8.2 y `ENM-E` E6 |
| 6 | Confirmado: `sdk_validado` sin versión exacta, y `PL:L80` pide «Cada entorno usado, con versión fija». `PL:L68` ya admite entornos que no son SDK | Aplicado | §7: `sdk_validado` con QGIS 3.44.16 (`QGIS-RM`, 2026-12-08), PostGIS de T-N6.2.2 (SIN VERIFICAR) y Node 22.23.5 (P-NODE.1). §9, ítem 9: regla para la 3.44.17. §10: el ajuste 2 de `PL` queda reducido a un ejemplo |
| 7 | Confirmado: U-N9.2 pide U-N9.1 (L1342), y la construcción de U-N9.4 pide T-N9.3.3 (L1344) | Aplicado | §1, RL-6: U-N9.1 → U-N9.2 y U-N9.4 sólo en lo conceptual, sin T-N9.3.3 (criterio del trazado) |
| 8 | Confirmado: los títulos de `ART` traen siglas sin glosa, y la lámina decía «claves de cruce». N9 §4.3 (L199) las define: código de ruta, código de tramo, progresiva | Aplicado | §0: afirmación corregida. §2: glosa corta por sigla en la línea de cada capítulo. §6, elemento 9: las claves con su contenido. Los títulos de `ART` no cambian |
| 9 | En parte: `ART` (L1343, L1358) y N9 §4.3 (L193) dan como base de T-N9.3.5 sólo T-N9.3.1 y T-N9.3.2. En U-N9.4 el caso es otro, así que el criterio no es desparejo. Sí faltaba decir qué hace la sección C con lo que viene después | Aplicado en parte | §2, U-N9.3: se mantiene el orden y se declara el motivo. La sección C deja abiertas, en una línea cada una, la capa publicada y lo que frena la base, con remisión a T-N9.3.3, T-N9.3.4 y P-ENM-A.1 |
| 10 | Confirmado: EJ-N9.5 trae «rechazo fuera de la provincia; prueba de acceso de consulta» (N9 L293), y T-N5.4.2 cubre «técnico, QGIS, provincia» (`ART` L926) | Aplicado | §3, fila U-N9.3: EJ-N9.5 deja la capa y la regla, comprobadas por consulta; la prueba automatizada remite a EJ-N5.13. §4: lo mismo en la fila de pruebas |
| 11 | Confirmado: el veredicto elige A con injertos (L23) y la tarjeta N9 dice «Lo usan las guías 3 y 5 · ID-3» (L84) | Aplicado | §6: cita el veredicto. §10: ajuste «En LC-00» (sumar la 7). §9: la hermana con la guía 1, como cruce para V-COO |

**Además.** Se agregó «§11. Control de cambios», con la 1.0 y la 1.1, y su entrada en el índice. La última línea sigue siendo `Sigue: refutación · refutador C-MAP`, como en los demás trazados aplicados.

**Cobertura después de aplicar.** `grep -o 'U-N9…\|T-N9…'` sobre `ART` L1335-L1376 y sobre la 1.1, y `comm -3`: sin diferencias (28 ids). El índice sigue con 23 secciones. No hay ids nuevos.

**Desvío declarado: el largo.** La 1.1 mide 35.765 caracteres (`wc -m`), y la carta 012 §3.1 fija 30.000 como máximo. La 1.0 tenía 29.954. Lo suman los hallazgos 1, 3, 4, 8 y 11 y el control de cambios. No se recortó contenido del trazador, para no rediseñar. La tabla de preguntas de §6 y los elementos 2 a 11 repiten el texto: si V-COO pide recortar, ahí está el primer candidato. Pasa como en C-ENT y G6.
