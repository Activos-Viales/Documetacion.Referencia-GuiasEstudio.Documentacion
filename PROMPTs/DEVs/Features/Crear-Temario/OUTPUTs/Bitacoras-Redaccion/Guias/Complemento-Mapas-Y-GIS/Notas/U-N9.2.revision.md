# U-N9.2 · revisión (fase 1150, tanda 1)

Mesa de revisión (carta 019 §2.4; despacho 1150; carta 026 §3). 2026-12-09. Voces: V-GIS (no escribió), V-EDL, V-NOV. Contrastado con: las tres `SALIDA.md` y sus `src/`, la captura, `FPT`, `PC`, `IDEA`, `S:`, `MR`, `Caso-De-Estudio.md`, U-N2.2 (guía 1), `VIS`, el Profile y `PL` §7 y §9. Páginas abiertas hoy: el taller *Geography* de PostGIS, *KMZ Files* y *KML Reference*. Sin P0.

## Hallazgos

1. **P1 · el informe no cubre la sección B del estudio.** Ancla: T-N9.2.5, parte 7 (L1333-L1343). El Plan le pide al estudio, además de los cinco pasos, «si conviene aprovechar» los otros datos que trae el KMZ del SAER, «cuánto cuesta construirla y mantenerla» y que la geometría importada «se validaría con las mismas reglas que el resto de la red» (`FPT` L1341-L1347). A y C van en T-N9.4.5 y T-N9.3.5; B no tiene otra sección. Dirección: sumar tres filas (otros datos del archivo, mantenimiento, validación con las reglas de la red), con «no se midió» donde corresponda.
2. **P2 · la cita de *KML Reference* sale de `LinearRing`.** Ancla: T-N9.2.4, parte 2 (L690). La frase «longitude, latitude, and altitude» es de «Four or more tuples…», es decir, de `LinearRing`, y la nota de escritura lo sabe. El texto la aplica a «cada línea». «The altitude component is optional» y «in decimal degrees only» se leen en la misma ficha. La ficha de `LineString` no se pudo abrir hoy (extracción truncada): [SIN VERIFICAR]. Dirección: citar la ficha de `<LineString>` cuando se abra, o decir «el elemento `coordinates` (ficha de `LinearRing`)».
3. **P2 · las órdenes de EJ-N9.10 no reproducen las tres importaciones** (carta 026, línea 11). Ancla: L1062-L1069. El bloque dice «las órdenes son estas (`paso-dotnet.sh`)» y trae un solo `dotnet run`. Las importaciones 2 y 3 cambian de cuenta con `ConnectionStrings__Tramos=$ConnectionStrings__App`, como se ve en `paso-dotnet.sh` L17-L22. Dirección: los tres `dotnet run`, cada uno con su variable.
4. **P2 · las pruebas de la base no se ven** (carta 026, líneas 1 y 3). Ancla: L1297. `ImportadorTests.cs` (78 líneas) es la evidencia de «nunca reemplazar» y del `42501`, que pide la casilla de L1349, y el lector lo escribe. Dirección: ponerlo entero; `LectorKmzTests.cs` puede quedar remitido.
5. **P2 · F4 con metros no se corrió (M5).** Ancla: L619, «la base las guarda como si fueran grados», y la pregunta de L629 (`6460000 6170000`). F4 se corrió con longitud y latitud, no con metros. Dirección: marcarlo SIN VERIFICAR, o sumar a `fallas.sql` un F5 con coordenadas métricas sin SRID: pendiente de corrida.
6. **P2 · para la presidencia: `SALIDA.md` de EJ-N9.2, §2, paso 5.** Dice «a 0,3 m del primero». La columna `punto_dibujado_a_la_linea_m` mide la distancia a la línea (`medir.sql` L47). El capítulo está bien (L417). Dirección: corregir la fila. No hace falta correr de nuevo.
7. **P3 · el 0,3 m queda sin explicar (V-NOV).** Ancla: L417. Si las coordenadas son iguales a las de `punto_a`, que está sobre la línea, ¿de dónde sale 0,3 m? Probablemente porque `geography` mide contra la geodésica y `ST_LineInterpolatePoint` interpola en el plano de los grados [SIN VERIFICAR]. Dirección: una frase con remisión a T-N9.2.3, y confirmar con `ST_Distance` en `geometry`, que debería dar 0: pendiente de corrida.
8. **P3 · cita con marcas del Plan.** Ancla: L495, «usa hoy en QGIS [15] (dato a completar)». El lector no puede resolver «[15]». Dirección: quitar la llamada, o poner «[…]».
9. **P3 · la cita de L702 es de `PC`, no del Plan.** «abre sin programar los KMZ de Google Earth» es del índice `PC` L235. El Plan dice «abre sin programar los archivos KMZ que exporta Google Earth» (`FPT` L357). Dirección: citar `FPT`, con el comentario `<!-- etapa 6: FPT:L357 -->`.
10. **P3 · fuentes del trazado sin usar.** Ancla: T-N9.2.1, tercer bloque (L58-L62), y T-N9.2.2, parte 7 (L456). `IDEA` L76: una observación «puede ser un punto o un tramo, cuando el problema se extiende a lo largo del camino». Eso sirve de «qué no es» para punto o línea, con un ejemplo propio. `S:` 07 L137 sirve de contraste: allí las coordenadas de los activos puntuales «se derivan de la progresiva», que es la regla a. Va como «el sistema de referencia», sin nombre ni ruta. Dirección: una frase en cada sección.
11. **P3 · la versión de QGIS va sin fuente oficial** (G2; `PL` §7). Ancla: L680 y L720. Dice «QGIS 3.44.16» sin «LTR» y sin `QGIS-RM` con su fecha; sólo se ancla en la corrida. Dirección: «3.44.16 LTR, la vigente según `QGIS-RM` (2026-12-08), confirmada por la corrida».
12. **P3 · para la presidencia: errata 2.1.3.** La pregunta identificadora de T-N9.2.4 cambia «sistema viejo» por «sistema vigente» (L686), y la de T-N9.2.3 pasa de 0,02 a 0,05 (L485). Avisadas y correctas, pero cambian `ART` L1359-L1360. Dirección: sumar las dos a la errata.

## Lo que se comprobó y está bien

- Los ocho archivos que el texto da «entero» (`capas.sql`, `fallas.sql`, `doc.kml`, `base.sql`, `pegar-linea.py` y los tres `.cs`) son iguales, byte a byte, a los de `RG/`. Los fragmentos de `medir.sql` suman el archivo entero.
- Todas las salidas pegadas están en su `SALIDA.md`. La captura muestra lo que dice el texto: azul, rojo, el punto y ningún fondo. 69 + 35 + 53 = 157 líneas.
- Las citas del Plan son literales y en su anexo; las de PostGIS y *KMZ Files* coinciden con las páginas; `ff0000ff` es rojo opaco.
- Sin hosts, sin `IA.Knowledge.Base` ni secretos; todas las preguntas con pista; parte 3 con siete filas; secciones dentro de la alarma.

## G4 (lectura crítica, umbral PROPUESTA)

- Las preguntas de T-N9.2.2 a T-N9.2.5 llevan al concepto sin nombrarlo.
- La de T-N9.2.1 («¿Qué cambia en la base si se suma un tipo de elemento?») es la de `ART`, y discrimina poco: un novato puede contestar «otro valor en la columna `tipo`» y llegar a la tabla única, que es el antipatrón. Lo corrigen el segundo bloque, F1 y F2.
- Riesgo para el novato: el hallazgo 7, un número que la guía muestra y no explica.
