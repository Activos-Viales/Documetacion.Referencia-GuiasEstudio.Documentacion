# 1827 · anclaje · mié 16/12/2026 · HECHO

**Veredicto: P0 0 · P1 2 · P2 8 · 1 ancla arreglada.**

**Medido.** 26 páginas abiertas (las 19 de los temas y 7 más de Fuentes.md); 110 «» cotejadas: las citas en inglés están letra por letra en su página, salvo las dos de forma de abajo. Versiones: «introduced in EF Core 8.0», EF 7, Npgsql «PostgreSQL 14 or above… (for output parameters)», `updated_at` 2026-11-04 de *SQL Queries*: están. 157 anclas de los temas, 9 del anexo (filas 14 y 15) y 4 citas de las filas del temario: resueltas contra `SALIDA.md` y el código. 17 bloques de código cotejados. Model First y el camino mixto dicen lo de `ef/ef6/modeling/`, `ef/efcore-and-ef6/` y «Scaffold once only»; las 10 marcas SIN VERIFICAR o «deducción» coinciden con lo que `SALIDA.md` declara no corrido. La revisión `aa7a889` no se marcó.

**V1 y V2** (`--raiz` sobre una copia: los 3 temas y los 39 archivos de ejemplos cambiados; `--salida` en `scratchpad/g1ef-tmp/anclaje/`; `verificar/salida/` sin tocar): V2 VERDE, 0. V1: 0 en los temas y en los ejemplos; sus 5 avisos caen en mis recortes del temario y del anexo (`<!-- etapa 6 -->`, que llevan también las filas vecinas, y anclas propias del temario).

**Ancla arreglada (1).** `U-N2.7.md:L1377`: «tablas "BacheosDeTramo" en la base: 0» citaba L1869 (el resumen, con otras palabras); el literal está en `EJ-N2.15/SALIDA.md` L2000. `L1869` → `L2000`. Copia: `scratchpad/g1ef-respaldo/anclaje/U-N2.7.md.antes`.

**P1**
1. `U-N2.7.md:L1269` (`U-N2.2.md` L342 y `U-N2.9.md` L994) y `L1319` (`U-N2.9.md` L573): archivos de la redacción, que no existen en lo publicado (V1 no los ve). Quitar archivo y renglón, y dejar la remisión al tema, como se hizo en T-N2.8.4.
2. `U-N2.7.md:L1371`: «(L257, L358-L365)» y «(L259)» sin archivo; el último nombrado es `SqlPropioConEf.cs`, de 239 renglones. Son de `EJ-N2.17/SALIDA.md`: nombrarlo.

**P2**
3. `U-N2.7.md:L1432`: «OUTPUT: Specifies…»: en la página `OUTPUT` es un título, sin dos puntos. Empezar la cita en «Specifies».
4. `U-N2.8.md:L771`: las dos filas de tabla van entre «» con ` | ` y sin el «(1)» de la página. Darlas sin comillas.
5. `U-N2.8.md:L771`, `L773`, `L959`: la página `ef/ef6/modeling/` se llama «Creating a Model», no «Entity Framework 6 - Modeling».
6. `U-N2.7.md:L1280`: «fragmento: D-EF, L46-L69» es código adaptado (sin `if (conTransaccion)`, con 13.0m y 0.90m en lugar de las constantes): «adaptado de».
7. `U-N2.8.md:L800-L805`: la salida de `\df` va sin la columna `Type` (func, proc) de `SALIDA.md:L104-L107`: decir «recortada» o reponerla.
8. `U-N2.8.md:L997`: «pasos 6 y 8d» con `L710`-`L716`, que es sólo el 6; sumar `L936`-`L942`.
9. `U-N2.7.md:L1428` (tabla del anexo): «La cantidad de filas» para un `CALL` sale de la API; el valor no está en `SALIDA.md`: decirlo o quitarlo.
10. `U-N2.7.md:L1377`: con L2000, «y la comprobación de la fila 14» repite el ancla.

**Sin hallazgos:** las filas del temario (`L767`, `L771`-`L772`, siglas `L104`) y `Anexo-Mapeos.md:L38-L39`.
