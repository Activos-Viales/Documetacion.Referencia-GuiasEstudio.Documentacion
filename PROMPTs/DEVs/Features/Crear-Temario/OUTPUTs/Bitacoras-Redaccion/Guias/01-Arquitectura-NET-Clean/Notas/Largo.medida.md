# La medida del largo de la guía 1 (presidencia, 9/12 07:3x)

Medido con `wc -m` y un recuento por tipo de línea sobre los 27 capítulos escritos por la 1144, la 1145 y la 1146 (más el anexo), después de la aplicación. Faltan los capítulos de la 1147 (4), la 1214 (6) y la 1215 (U-N4.8 y H-1).

## 1. El total frente a lo previsto

| Medida | Previsto | Medido |
| --- | --- | --- |
| Largo de una sección | 6.000 (rango 4.000 a 8.000), `TR-G1` §3, SIN MEDIR | 19.872 de media (89 secciones) |
| Sección del piloto (T-N1.1.2) | — | 11.649, más 1.228 de la apertura (`BR/Piloto/Medida-Y-Recalculo.md`) |
| N1 entero (U-N1.0 a U-N1.10) | ≈ 440.000 (recálculo del piloto) | 651.377 |
| Guía 1 entera | ≈ 760.000 (`TR` §7; rango 520.000 a 1.010.000); ≈ 1,4 M (recálculo del piloto) | 1.768.667 en 27 de 37 capítulos; ≈ 2,4 M proyectado |
| Guías de la casa más largas (`ENM-C`, D1) | 544.000, 397.000 y 285.000 | — |

## 2. De qué está hecho

| Tipo de línea | Caracteres | % |
| --- | --- | --- |
| Prosa (incluye citas «…» en línea y listas) | 1.075.404 | 60,8 |
| Código (bloques ```) | 414.931 | 23,5 |
| Tablas | 218.273 | 12,3 |
| Comentarios HTML (`<!-- etapa 6 -->` y otros) | 39.241 | 2,2 |
| Encabezados | 20.845 | 1,2 |

Los más largos son U-N1.10 (132.901: prosa 66 %, código 20 %), U-N4.4 (123.315: código 30 %), U-N4.9 (111.613: código 48 %), U-N3.2 (102.905: código 48 %) y U-N3.1 (94.724).

## 3. Lo que crece en la revisión

Los aplicadores informan el antes y el después:
- U-N2.5: de 51.688 a 61.932 (+20 %);
- U-N2.2: de 54.129 a 63.891 (+18 %);
- U-N1.4: de 53.795 a 60.294 (+12 %);
- U-N2.3: de 58.411 a 63.494 (+9 %);
- U-N1.9: de 73.809 a 79.040 (+7 %);
- U-N1.2: de 47.768 a 50.557 (+6 %);
- U-N4.4: de 119.243 a 123.315 (+3 %).

La revisión suma citas literales, salvedades SIN VERIFICAR y pendientes de corrida. Casi nunca quita.

## 4. Las reglas que rigen hoy

- `PL` 0.4, M13: el largo no se fija con una muestra; la regla es «lo necesario».
- M4: el código que el lector escribe a mano va completo.
- M5: no se predice ninguna salida.
- La guía 1 se publica en cuatro documentos, uno por núcleo, por el largo medido en el piloto.

## 5. Corrección (presidencia, 9/12 08:0x, tras la mesa 1235)

- Los 39.241 de «comentarios HTML» incluyen ≈ 27.000 de texto de U-N4.1, abierto por la marca literal `<!--Blazor:` (desde :264 y :119). Los comentarios reales son ≈ 8.300, de los que `<!-- etapa 6 -->` suma 5.344 (`Largo.redundancia.md` §7).
- Las tablas: el rol 3 cuenta 227.434 (toda línea que empieza con `|`, incluidas las sangradas); esta medida, 218.273.
- 51.620 caracteres (2,9 %) son marcado que no se ve al publicar, entre ellos 40.002 de destinos de enlace (`Largo.refutacion.md` §3).
- Las secciones, sin la apertura: mediana 16.554; P10 11.054; P90 25.912; máximo 43.486 (`Largo.mesa.md` §1).
