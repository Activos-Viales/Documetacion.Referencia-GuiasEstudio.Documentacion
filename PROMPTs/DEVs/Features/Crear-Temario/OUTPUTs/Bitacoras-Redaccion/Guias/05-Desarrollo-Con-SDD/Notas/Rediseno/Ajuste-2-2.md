Método: ajuste del trazado y de la lámina (carta 034 §2.1, fase 1251)
Fecha-hora: 2026-12-09T12:3x-03:00
Quién: ajustador

# Ajuste 2.2: `TR5` 2.1 → 2.2 y LG-05E 1.2 → 1.3

Apliqué entera la lista de `IS/Sintesis.md` §2. No cambian el título, las unidades, los 19 temas, los ids (25, como antes) ni la línea del equipo.

## `TR5`

| Punto | Dónde quedó |
| --- | --- |
| 1 · «estándar» | §2, apertura: la línea, literal, con I1-F01 e I1-F02. §3, T-N8.1.1: las tres citas que la sostienen; sale el apoyo en `BB` |
| 2 · cascada | §3, T-N8.1.1: I1-F09 e I1-F10; el tamaño de la spec, como inferencia |
| 3 · ¿lleva spec? | §3, T-N8.0.3: I3-F1 y R-F03, rotulado autopublicado, con su límite |
| 4 · niveles | §3, T-N8.1.2: la fecha (15/10/2025) e I1-F07 |
| 5 · revisar | §3, T-N8.4.3: I1-F03 e I1-F05 |
| 6 · issues | §3, T-N8.3.2, y §4, fila de la guía aparte |
| 7 · relecturas | §9.1, punto 7: `BB` y `EQI` F6 y F10, releídas; Asana, 16/9/2026 |
| 8 · siglas y fuentes | Ficha, siglas (`IS`), fuentes de §3 (cuatro filas) y fila 2.2 |

Los puntos 1 a 6 van en una tabla nueva de §3, «Ajustes por tema», que manda sobre `RN8` §2 donde difieran. `RN8` y la errata no se tocaron.

**Fuera de la lista, por consistencia:** §5 daba la licencia por no abierta, y es MIT; §6 nombra la LG-05E 1.3.

## LG-05E

1. **Los siete archivos,** uno por uno, con `integrations/` como carpeta: 57 nodos (eran 49). Lo que el árbol pone con SK-0 es ahora el inventario de las pruebas de Spec Kit: 21 archivos en `.specify/` y 9 skills.
2. **«Lo que se parece y no es»:** sale Böckeler y entra la línea de «estándar», sin su final («ni un consenso de la industria»).
3. **«Spec-first»:** «Böckeler (10/2025)».

El verificador suma el control 16g, que compara el árbol con ese inventario, leído del clon cada vez. Da verde en los dieciséis. Prueba aislada: 13 roturas, todas en rojo; la primera corrida de una estaba mal armada y dio verde, y se repitió. Regeneré el SVG y los dos PNG (3.400 × 7.763 px; eran 7.649) y miré los recortes. La nota de fuentes es `Lamina-LG-05E.v1-3.md`; la `v1-2` queda como estaba. La LG-05 no se tocó.

## Avisos

- **El título y la línea se pisan** en `TR5` §2: «estándar de la industria» y «ni un consenso de la industria». Es la P-9, de la presidencia.
- Las citas de `SK` las cotejé en el clon. Las de páginas web, en los textos que bajó `IS`, no en la página. I1-F10 y R-F03 se leyeron en parte.
- No corrí `specify init`: el inventario es el que afirman sus pruebas.
- El control de términos privados corrió con una lista mía de 14: no tengo la de las vueltas anteriores.
