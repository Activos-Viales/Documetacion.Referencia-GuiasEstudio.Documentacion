# Restos · LC-00 y marco (lc00) · 2026-12-12 17:30 · HECHO

**Al empezar:** HEAD `5b1cb19`, status vacío (al final, igual).

**Insignias** (columna «Prerreq.» de 00-Temario/README.md):

| Guía | U-N6 en Prerreq. | U-N9 | Insignias 2.2 → 2.2.1 |
| --- | --- | --- | --- |
| 1 | U-N2.2, 2.3, 2.6 (L90, 91, 94) | — | N6 |
| 2 | U-N5.4 (L232), «N6 (CI)» U-N5.8 (L236) | — | N6 |
| 3 | — | — (T-N7.3.2, L290, no nombra U-N9) | N6 N9: se conservan por la guía, Desarrollo-Tradicional.md L12 (U-N6.1, «por remisión») y L94 (U-N9.1 y 9.2 antes de T-N7.3.2) |
| 4 | — | — | — |
| 5 | U-N8.3 (L367) | — | N6 |
| 6 | U-N12.3 (L397) | — | — → **N6** |
| 7 | U-N13.5, 13.7 (L451, 453) | U-N13.8 (L454) | N6 N9 |
| 8 | U-N14.2, 14.6 (L573, 577) | — | N6 |

Medido con maquetar(): la de G6 va en 3220,2447–3300,2503, en el pasillo de 90 px sobre G6; ningún trazo ni nodo a 40 px. Entró sin mover nada.

**Cambios** (respaldo en `restos-respaldo/lc00/`):
- def: G6-N6; N6 «…3, 5, 7 y 8» → «…3, 5, 6, 7 y 8»; obrador «200 ejemplos; 117 con su / salida» → «200 ejemplos; / 117 con su salida» (corte, mismas cifras); `insignias_documentadas` (G3-N6 L12, G3-N9 L94); versión y rótulo 2.2 → 2.2.1.
- verificar_lc00.py: control 14 (columna leída al correr + excepciones con `archivo:L` cuyo renglón se comprueba; paradores = insignias).
- LEEME: 2.2.1 vigente, control 14, resultado, fila 2.2.1, recortes a221.
- README del mapa: N6 «1, 2, 3, 5, 6, 7 y 8» con fuentes (U-N12.3; guía 3 L12); N9 con L94; regla de la insignia; «temario 2.1.2» → «2.1.3» (CHANGELOG L6, temario L3); LC-00 «versión 2.2» → «2.2.1».
- Marco (0,24 %; 89 comentarios «etapa 6», igual): fila N6 suma la 6; «4, 5 y 6» → «4, 5, 6 y 8 … salvo T-N14.2.1, T-N14.2.4 y T-N14.6.1 a T-N14.6.3» (temario L573, L577); `TR-G1` a `TR-G8` (el trazado de la 8 existe, con §10, como los otros siete; ninguno va a RG).

**Verificadores:** verificar_todas LC-00-Conjunto «salida 0 · verde» (14 controles); `--vacia` «ROJO (1)». Copia prueba-restos, rc 1 y nombrada: G4-N6 «G4 lleva N6 y ni la columna «Prerreq.» ni una excepción documentada la piden»; sin G6-N6 «G6 no lleva N6 y la pide U-N12.3 (temario L397)»; excepción a L95 «excepción G3-N9: … no dice …»; def 2.2, 7 fallas. Copia borrada.

**Zonas que cambiaron:** ninguna de lugar ni de alto (300 rect. iguales, diff de maquetar). Nuevo: G6-N6 [3220,2447–3300,2503]. Cambian textos sin cambiar alto: N6 [3420,1274–4044,1784], OBRADOR [3800,4185–4500,4821], ROTULO [4600,4682–6896,4841]. Recortes de 16 y 22 no se tocan.

**Mirado:** PNG de pantalla entero y `recortes/a221-*` (insignia-g6, parador-n6, obrador, rotulo): se leen.

**Para la presidencia:** (1) el marco, en sus siglas, dice «`ART` · El temario 2.1.2» (L279): fuera de D45. (2) El marco sigue en 0.3.1 sin fila para esto ni para la 2.2. (3) La excepción por renglón se pone roja si el armado corre las líneas de la guía 3: es a propósito.
