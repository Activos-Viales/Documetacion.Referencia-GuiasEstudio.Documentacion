| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-08, 17:34 |
| Autor | presidencia de la mesa (fase 1134) |
| Corrige | — |

# Constancia — inserción de los bloques de la 2.1 y cuentas

1. **Guion B2,** a las 17:17 y antes del integrador. Agrega a `ART` §5.7, la guía 7, con la marca N13, y renumera los complementos (de 5.7 a 5.8) y N10 (de 5.8 a 5.9), con sus referencias (§4.1, §4.5, §5 y la presentación de §5). No cambia otro texto. Lo probé antes en una copia.
2. **Guion B3,** `scratchpad/b3_insertar_bloques_21.py`, sobre los tres bloques de la carta 006:
   - **N13:** 59 líneas en la marca, con el encabezado «5.7.1 N13 —». En el párrafo de contradicciones, K-N13.1 pasa de «elevada a la integración» a «adoptada en la integración (§4.4)», porque el integrador ya la había aplicado (§4.4, U-N4.8, y los alias T-N4.8.1 y T-N4.8.3).
   - **CATALOGO:** la fila N13 va debajo de la N12 de «Existentes, con su ruta». En la marca entran los párrafos de carpetas, del anexo de mapeos, de los ejemplos que N13 usa sin ser dueño, y de «Las carpetas de los A CONSTRUIR que suma la 2.1».
   - **FUENTES:** 21 siglas en la tabla de §0 y 13 filas en la de §11. Las columnas se verificaron sin contar las barras escapadas.
   - No quedó ninguna marca `INSERTAR`.
3. **Las cuentas,** con `grep` sobre las tablas de §5 y el catálogo:

   | Qué | 2.0 | 2.1 |
   | --- | --- | --- |
   | Unidades | 76 | 91: N1 11, N2 9, N3 7, N4 10 (guía 1: 37), N5 8, N6 6, N7 7, N8 5, N9 5, N11 6, N12 9 y N13 8 |
   | Temas | 243 | 313 |
   | Ejemplos | 168 | 196: 68 E, 25 E\*, 4 Er, 3 Ext y 96 A CONSTRUIR; 93 con ruta local y 7 sin ella |

   Ninguna unidad ni tema de la 2.0 se perdió: el conjunto de ids de la copia de la 2.0 está contenido en la 2.1.
4. **Dudas del redactor, resueltas:**
   - `MS-HOST` queda como sigla de dos significados, igual que `TUS`;
   - EJ-N13.15 (RelevamientoVial) se cuenta como Ext, con la marca «no existe; se cita por commit cuando exista»;
   - la carpeta de los ejemplos de la guía 7 es `Ejemplos/07-Movil/` (`PLAN` §5.4).

`ART` pasa de 236.011 caracteres (2.0) a 341.156 antes de las cuentas.

Sigue: crítico de completitud y aplicador final (fase 1134, parte 2) · presidencia
