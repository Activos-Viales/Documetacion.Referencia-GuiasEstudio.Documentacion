# LG-MAP · Mapas y GIS: dónde está el tramo y quién lo ve — lámina del complemento

Una sola hoja que muestra de un vistazo el complemento de Mapas y GIS (núcleo N9): a la izquierda, el recorrido de las diez preguntas, cada una con el artefacto que deja, agrupadas por unidad (U-N9.1 a U-N9.5). A la derecha, primero, el tramo dibujado como una línea sobre un fondo de calles, con dos etiquetas que apuntan al mismo tramo: «progresiva» y «geometría». Debajo, dónde vive cada pieza en el stack de la guía 1, con el dibujo de LG-01. Es un **borrador para la revisión de quien pidió** (versión 1.1, 2026-12-08; ver el control de cambios). Se aprueba junto con el trazado, antes de escribir la guía (`PLAN` §5.2).

- **Archivos:**
  - `LG-MAP.def.json`: la definición, fuente única;
  - `LG-MAP.svg`: generado;
  - `LG-MAP.png`: impresión, 4961 px de ancho (A3 apaisado a 300 ppp);
  - `LG-MAP-pantalla.png`: 2400 px;
  - `recortes/`: los detalles que se miraron al componer (`cmp-*`), `recortes-revision/` los de la revisión y `recortes-aplicacion/` los de la 1.1 (`apl-*`);
  - `Revision.md` y `Aplicacion.md`: la revisión de la 1.0 y su aplicación.
- **Fuentes:**
  - el concepto de la lámina: `CT/OUTPUTs/Bitacoras-Redaccion/Guias/Complemento-Mapas-Y-GIS/Trazado.md` §6, con los 15 elementos y su texto exacto;
  - de ese trazado, la ficha (§1): las rutas que usan el complemento;
  - `ART` 2.1: §5.8.2 (nombres de las unidades, T-N9.1.3 «Piezas en el esquema de capas», T-N9.3.1 «Conexión directa a PostGIS», T-N9.3.5 «Google Earth → KMZ → QGIS», T-N9.4.7), §3.1 («Ejemplo trabajado: el tramo», `RN99990020`, ILUSTRATIVO, «con progresivas de origen y de destino») y la fila del complemento en §4.1.1 (L365);
  - `BR/Guias/Coordinacion-Trazados.md` L4: «G7 y C-MAP piden el bloque de la API o del stack de LG-01: se adopta como reuso de los textos 14 y 15 de LG-01, sin cambiar LG-01»;
  - el método, la paleta, la tipografía y los tipos de LC-00 1.1 (`LC/LEEME.md`).
- **Alcance:** no nombra infraestructura propia, hosts ni servicios privados. Ningún dato es del organismo: el código del tramo es ILUSTRATIVO.

## Zonas

Lienzo de 4961 × 3508 px, fondo `#FAF7F0`, marco a 50 px, DejaVu Sans. Rectángulos en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra |
| --- | --- | --- |
| Z0 Título | 120,110 – 3720,450 | Sobretítulo, título (elemento 1) y la cuenta: 5 unidades; la guía 3 toma U-N9.1 y U-N9.2, y la 7, U-N9.5 (Trazado L157) |
| Z0R Rutas | 3760,140 – 4841,440 | Las rutas que lo leen: RL-1 y RL-2, RL-4 (PPS), RL-5 y RL-6. Sin «E3», que es errata (Trazado L157) |
| Z1 El recorrido | 120,480 – 2990,3210 | Cinco bandas, una por unidad. Cada fila lleva el número, la pregunta, la flecha y el artefacto. El eje une los artefactos de arriba abajo. La pregunta 1 es el cartel verde que abre (elemento 2). U-N9.5, opcional, va con banda, artefacto y eje punteados (elementos 2 a 11). Debajo de la fila 9, el elemento 14 |
| Z2 El tramo | 3070,480 – 4841,1690 | Borde lleno, como las otras zonas. La cabecera es el elemento 12. Adentro, el mapa: fondo de calles dibujado, el tramo con sus vértices, los dos carteles «km» (progresiva de origen y de destino), las etiquetas «2 progresiva» y «3 geometría» (esta, a la mitad de un segmento), la placa del código ILUSTRATIVO y la atribución abajo a la derecha (elemento 13) |
| Z3 El stack | 3070,1720 – 4841,2490 | El dibujo de LG-01: Panel, WebAPI e Infrastructure en tres columnas, con sus tonos (`capa1`, `capa2`, `capa3`), sobre la franja del núcleo; los números de las preguntas que viven en cada una. A la derecha, la banquina de QGIS: ⑤ junto al KMZ y ⑦ junto a QGIS |
| Z4 Leyenda y rótulo | 3070,2520 – 4841,3388 | Seis muestras, las flechas (→ y ↓), la marca ILUSTRATIVO, las siglas y el rótulo |
| Z5 Pie | 120,3240 – 2990,3388 | Elemento 15: cómo cruza (guía 1, U-N4.10) y qué capa cruza (este complemento) |

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lgmap.py                     # LG-MAP.def.json -> LG-MAP.svg
python3 Generadores/verificar_lgmap.py           # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-MAP.svg --export-type=png --export-filename=LG-MAP.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-MAP.svg --export-type=png --export-filename=LG-MAP-pantalla.png --export-width=2400
```

- Toda corrección va en `LG-MAP.def.json`. El método es el de LC-00: tipos de caja (`tipos`), pilas, filas y grillas, rectángulos fijos (`rect`) o relativos a la madre (`rel`), conexiones con expresiones sobre los rectángulos y `cadenas` para el eje.
- `lgmap.py` es `lc00.py` 1.1 con cuatro sumas: el dibujo del tipo `mapa` (calles y avenida en fracciones del rectángulo: `calles_x`, `calles_y`, `avenidas`), el del tipo `numb` (número en claro), los vértices del trazo del tramo (`vertices` en el estilo `tramo`) y la muestra `tramo` de la leyenda. Usa sólo la biblioteca estándar de Python.
- El tramo es una conexión: sus puntos son los centros de las anclas `V1` a `V5`. Mover un vértice es cambiar el `rel` de su ancla.
- Los renders tardaron 0,6 s (pantalla) y 2,6 s (impresión) en la 1.0, y 0,67 s y 1,39 s en la 1.1, dentro de los 60 s de la regla 5.

## Verificación

`verificar_lgmap.py` es `verificar_lc00.py` 1.1 adaptado. Usa la misma maquetación que dibuja y comprueba:

1. **Inventario:** 38 entradas en la 1.1 (35 en la 1.0). Son los 15 elementos del concepto, con su texto exacto: el 1, los pares pregunta–artefacto F1 a F10 (elementos 2 a 11), el 12, el 13, el 14 y el pie, Z5 (elemento 15). Se suman las etiquetas del tramo, los carteles km, el mapa, el ancla `VG`, las cinco unidades, las tres capas, el núcleo, QGIS con ⑤ y ⑦, las rutas, el subtítulo de Z1, la leyenda (flechas y siglas RL, PPS, KML y KMZ) y el rótulo. Desde la 1.1, dos controles más: ningún texto dice «E3» (revisión H1) y la guía de «geometría» no termina en un vértice (H6). Los dos se probaron contra la 1.0, que los dispara.
2. **Texto dentro de su caja.**
3. **Superposiciones:** ninguna hermana pisa a otra y cada hija queda dentro de su madre.
4. **Conexiones:** existen sus dos extremos y los tocan. Están las 23: diez flechas pregunta → artefacto, nueve tramos del eje, el tramo y las tres guías de las etiquetas.
5. **Contraste** WCAG ≥ 4,5:1.
6. **Ningún texto bajo 46 px.**
7. **Ninguna línea sobre un texto.**
8. a 10. **Los de LC-00 1.1** (`sobre`, puertos y decoraciones). Quedan por herencia: LG-MAP no usa `sobre` ni puertos.
11. **Nuevo: ninguna línea cruza una caja opaca ajena** (pastillas, placas, etiquetas, mojones, números, capas). Así, el tramo no pasa por debajo de una etiqueta ni por un mojón, y el eje no atraviesa pastillas.

Lo privado se busca como en LC-00: direcciones IP, rutas de máquina y URL siempre, y los términos de la variable `LGMAP_PRIVADOS`, separados por comas. La lista no se escribe en el archivo porque irá a un repositorio público. Se corrió con los nombres de los hosts, los servicios privados y la base de conocimientos.

**Resultado de la versión 1.0: verde** en los once controles y en lo privado. Son 144 formas, 103 renglones y 23 trazos.

**Resultado de la versión 1.1: verde** en los once controles, los dos nuevos y lo privado (con `LGMAP_PRIVADOS` cargada con los nombres de los hosts, los servicios privados y la base de conocimientos). Son 154 formas, 126 renglones y 23 trazos.

**Ancho estimado, medido otra vez en esta lámina (R4).** La tabla de anchos y el margen del 3 % vienen de LC-00, así que se midieron de nuevo aquí. Se usaron 15 renglones de una línea, sobre fondo parejo y de 6 caracteres o más. En cada uno se tomó el ancho de tinta del PNG de impresión (`magick … -crop … -trim`) y se lo comparó con el estimado. La relación real/estimado dio un mínimo de 0,944, una mediana de 0,963 y un máximo de 0,973. Las fuentes medidas fueron Bold, Condensed y Condensed Bold. Book y Mono quedaron sin medir aquí: no hay renglones de una sola de esas fuentes con fondo parejo y largo suficiente. El estimador nunca se quedó corto. La medida es de tinta y no de avance, así que queda un poco por debajo de la de LC-00, que usó `--query-all`. Esa consulta no se corrió aquí porque la regla 5 sólo autoriza el render.

## Decisiones y apartamientos

| # | Concepto (Trazado §6) | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A1 | Boceto: la pregunta a la izquierda y el artefacto en el eje, con el tramo entre las filas 4 y 5 | El recorrido ocupa la columna izquierda. El tramo va en un mapa propio a la derecha, del mismo alto que las primeras dos unidades | «Qué se ve primero» pide el tramo sobre un fondo de calles con dos etiquetas. Entre dos filas no hay lugar para un fondo de calles legible en A3 |
| A2 | Elementos 13 y 14 junto a la fila 10 (Leaflet + OSM) | Desde la 1.1, el 14 va debajo de la fila 9 (Leaflet + OpenStreetMap), en su banda, como pide el boceto. El 13 es la atribución abajo a la derecha del mapa | En la 1.0, el 14 era el título de un recuadro punteado, y se leía «opcional» (revisión H2). La atribución va donde la política de OSM la pide, «typically bottom-right» (Trazado §9, punto 4) |
| A3 | Números del boceto: (2) a (11) | Las preguntas llevan los números 1 a 10 de la tabla «Las preguntas en orden». El elemento n del concepto es la fila n − 1 | El lector cuenta preguntas, no elementos |
| A4 | Dos etiquetas, «progresiva» y «geometría» | Cada etiqueta lleva el número de su pregunta (2 y 3). «Progresiva» apunta a los dos carteles «km», el de origen y el de destino (`ART` §3.1). «Geometría» apunta a la mitad de un segmento (1.1) | Así la etiqueta del mapa remite a su fila sin una línea larga que cruce la hoja. El mojón queda para los incrementos de LC-00 (H5), y la geometría es la línea entera, no un punto (H6) |
| A5 | Hermana: el dibujo del stack de la lámina de la guía 1 | Desde la 1.1, el dibujo de LG-01: Panel, WebAPI e Infrastructure en tres columnas, en ese orden y con sus tonos, sobre una franja «núcleo · Application y Domain». Textos de LG-01 tal cual (L4). Los números 9, 6 y 8 marcan dónde vive cada pieza; QGIS (5 y 7) va en la banquina derecha. Sin las flechas «depende de» | En la 1.0 se dijo que LG-01 no tenía dibujo: ya lo tiene (revisión H3). Las flechas de dependencia pedirían su muestra en la leyenda y no son tema de este complemento |
| A6 | Unidades: no las pide el concepto | Cinco bandas con el nombre de la unidad de `ART` §5.8.2. U-N9.4 sustituye «OSM» por «OpenStreetMap» | La tabla del concepto da la unidad de cada pregunta. «OSM» no se explicaría en las siglas |
| A7 | Fondo de calles | Calles y avenida dibujadas, no teselas | La lámina no reproduce cartografía de OpenStreetMap. Tampoco pide teselas (Trazado §9: la política prohíbe la descarga masiva) |
| A8 | Leyenda: no la pide el concepto | Seis muestras, la marca ILUSTRATIVO y las siglas API, GIS, SRC, KML/KMZ, JS, REST, U y N. Desde la 1.1, KML y KMZ son «formato estándar para intercambiar geometrías; Google Earth exporta KMZ», y se suman RL y PPS con el texto de LC-00 | Lo pide la familia de LC-00. KML y KMZ salen de `ART` T-N9.2.4 («Estándar OGC sobre WGS84») y §5.8.2, propósito («se intercambia en KML o KMZ»), y T-N9.3.5 («Google Earth → KMZ → QGIS») (H7, H8) |
| A9 | Elemento 6, «El KMZ que exporta Google Earth» | Se usa tal cual | Lo respalda `ART` §5.8.2, T-N9.3.5 («Google Earth → KMZ → QGIS»). T-N9.2.4 dice además que «el SAER exporta KMZ», y el formato del SAER sigue SIN VERIFICAR (Trazado §9, punto 3) |
| A10 | Tipografía | T0 = 130 px (LC-00: 200) y TN = 120 px. El resto de los niveles no cambia y el mínimo sigue en 46 px | En A3 el título de 200 px no entra en una línea: mide 3562 px a 130 |

**Para la revisión y la coordinación:**
- la hermana con LG-01 (A5) se tomó en la 1.1;
- el Trazado L66 («RL-1 y RL-2, en el paso de las guías 3 y 5, por E3») contradice su L157 («Ni la 3 ni la 5 usan el escenario E3 […]: la fila de `ART` §4.1.1 (L365) que lo dice es errata»). La lámina sigue a L157. Además, RL-2 no pasa por la guía 3 (`ART` L429: «1, 2, 4 y 5»): el paso de RL-1 y RL-2 por el complemento lo tiene que fijar la coordinación;
- la tarjeta N9 de LC-00 se ajusta en el Trazado §10, no en esta lámina.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto del Trazado §6, con L4 de la coordinación. Verificador de once controles, en verde |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Aplicación de `Revision.md` (H1 a H9, ver `Aplicacion.md`): sin la errata de E3; Z2 con borde lleno y el 12 como cabecera, y el 14 junto a la fila 9; el stack con el dibujo de LG-01; las flechas → y ↓ en la leyenda; carteles «km» en lugar de mojones; «geometría» a la mitad de un segmento; siglas RL, PPS, KML y KMZ; ⑤ y ⑦ junto a su frase. Dos controles nuevos. Verde |
