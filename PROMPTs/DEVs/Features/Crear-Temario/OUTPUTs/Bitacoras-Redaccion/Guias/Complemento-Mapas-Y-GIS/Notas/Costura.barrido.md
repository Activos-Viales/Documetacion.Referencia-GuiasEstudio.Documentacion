Método: barrido, sin cómputo (carta 039 §3; despacho 1328) · 2026-12-09 21:4x · scripts en Python sobre los 5 capítulos, sin editar

# Costura · barrido de Mapas y GIS

**Estado: OBSERVADA.** Remisiones y frontmatter bien; quedan 2 BLOQUEO de corrida (MAP-b, MAP-c) y 5 corridas más fuera de la lista, todas en `Cohesion/Corridas-Pendientes.md` (MAP-1 a MAP-7).

## 1. Remisiones por id

- 29 anclas, ninguna repetida; cercos de código cerrados en los 5.
- 476 enlaces `](#…)` fuera de código: 380 internos, todos existen. 93 a otras guías (01: 71, Entorno: 9, 02: 7, 07: 5, 03: 1), todos con `<!-- etapa 6 -->`.
- **3 a una pieza no escrita:** U-N9.5 L8 y L777 (`#u-n13-8`) y L403 (`#t-n13-8-1`), la guía 7 parte 2. Los ids están en `ART` (L434, L510, L888) y llevan etapa 6: se resuelven cuando se escriba.
- 75 ids distintos en prosa (`U-`, `T-`, `EJ-`): todos en `BR/Guias`, `ART` o `RG/`. Las 11 carpetas EJ-N9.x existen; EJ-N9.I es `RG/Integracion/ID-3-Tramo-En-El-Mapa/`.

## 2. `00-Frontmatter.md`

Existe. `traces` = lo escrito: 5 U, 23 T (3·5·5·7·3) y 11 EJ, sin sobrantes ni faltantes. El pendiente de la 1163 sobre `related` («Entorno con otro nombre»): `Guias/Complemento-Entorno-Contenedores-Git-CI/` es el nombre de `PLAN` §5.4 (L347) y el `doc_id` de Entorno; sólo la carpeta de `BR/` se llama `Complemento-Entorno`. En `RG/` es correcto: propongo cerrarlo. `sdk_validado` deja QGIS de escritorio SIN VERIFICAR (MAP-7).

## 3. Alarma de largo (carta 026, línea 13)

Caracteres por sección, de `###` al siguiente `##`/`###` fuera de código (igual que `wc -m`). 23 temas: mediana 23.327, P10 12.873, P90 31.141.
- **Más de 30.000 (4), para la cohesión:** T-N9.3.3 35.218, T-N9.3.2 33.521, T-N9.5.1 31.141, T-N9.3.1 30.606. Son las que ya lista `Pendientes-Presidencia-MAP.md`; T-N9.5.1 subió 20 sobre 31.121.
- **26.000 a 30.000 (5):** T-N9.2.5 29.690, T-N9.5.3 29.081, T-N9.4.7 28.765, T-N9.3.4 28.455, T-N9.4.1 28.135.
- **Menos de 11.000 (1):** T-N9.4.4 9.967.
- **Cinco definiciones o más:** ninguna (máximo 4 `**Respuesta`).

## 4. Lo que queda en el texto y en `RG/`

- Sin «pendiente de corrida» ni comentarios a la presidencia. 24 SIN VERIFICAR con su motivo; 5 de U-N9.4 (L2126 a L2253) son la lección sobre la marca. De los demás, 7 corridas van a `Corridas-Pendientes.md`. Los demás no son corrida: MapLibre no construido (U-N9.4 L1651, L2179), la medida que la sección enseña a hacer (L2114, L2192), elegir el ráster (U-N9.5 L59) y la regla «con datos de la primera prueba» (L771).
- U-N9.4 L2263: el comentario `etapa 4 (1159) … A CONSTRUIR` sigue, y MAP-c lo dio por correcto. El armador no debe llevarlo a `RG/`.
- U-N9.4 L2145, en el texto: «ni de quien pidió». Es vocabulario de la bitácora (carta 037, regla 1), para la cohesión.
- `RG/`: sin bitácora (`grep` de presidencia, turno, fase, anclas y hosts en Mapas e ID-3). Hay 9 archivos modificados y `EJ-N9.5/tests/reglas-del-codigo.sql` sin seguimiento (`??`), sin correr y sin cita: en el commit se deja o se saca (MAP-1).
- **V5:** U-N9.1 a U-N9.5 citan `372f648`. Esta fase cambió EJ-N9.1, 9.2, 9.4, 9.5 y 9.6: después del commit de cierre, esos «Dónde» quedan una revisión atrás.

## 5. A la cohesión

- **Paráfrasis entre capítulos:**
  - la cita del Plan sobre QGIS y Google Earth, U-N9.2 L704 ← U-N9.3 L958;
  - código abierto, Google y la licencia de OSM, U-N9.1 L304 ← U-N9.4 L465;
  - la capa publicada sin bajas, U-N9.3 L1108 ← U-N9.4 L1192;
  - dos `captura.cjs` casi iguales, enteros como apoyo: U-N9.4 L519 (EJ-N9.6) y U-N9.5 L225 (EJ-N9.8). Pueden remitir a `RG/` por ruta;
  - las «Fuentes» de OSM repetidas en U-N9.4 L702 y U-N9.5 L445.
- **Un solo nombre:** «cálculo de rutas» (`Piezas.md` §3) frente a «cálculo de recorridos» (T-N9.1.3 L332). La búsqueda 9 restringida a dependencias (MAP-a).
- **Erratas a la 2.1.3:**
  - T-N9.2.4, «sistema viejo» → «sistema vigente»;
  - T-N9.2.3, 0,02 → 0,05 (la cifra corrida);
  - la pregunta de `ART` de T-N9.5.2 trae el término «Leaflet»;
  - el visor de U-N9.1 va marcado ILUSTRATIVO y tiene fuente (revisión de U-N9.1, hallazgo 3).
- **Propuestas de G4, sin aplicar:**
  - T-N9.2.1: la pregunta de `ART` discrimina poco;
  - T-N9.3.3, bloques 2 y 3, y T-N9.3.5, bloque 3;
  - T-N9.4.5, bloque 2 (trae «licencia»), T-N9.4.4, bloque 1, y T-N9.4.6, bloque 3;
  - T-N9.5.2, bloque 2, con la redacción que propone la revisión;
  - U-N9.1: el riesgo «no analiza» frente a «no construye el análisis».
- **Pendientes ya en la lista de la 1163:** `VIS` (`S:` y `MAP`) y la cláusula de Google de U-N9.1, SIN VERIFICAR.
