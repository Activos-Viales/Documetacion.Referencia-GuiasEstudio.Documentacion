# LG-MAP 2.0 · Mapas y GIS: dónde está el tramo y quién lo ve (pizarra)

## Qué es

La lámina del complemento de Mapas y GIS (núcleo N9), rehecha como **pizarra** (carta `EXP2/evidencia/018-carta-laminas-como-pizarra.md`, fase 1187). Reúne **los 5 capítulos y los 23 temas** de la guía, con el lenguaje del mapa-simple, en una sola hoja que se lee de arriba abajo. La 1.1 era un resumen de 10 preguntas sobre el dibujo del tramo; queda entera en `version-1.1/` (definición, generador, verificador, PNG, SVG, `LEEME.md`, `Revision.md`, `Aplicacion.md` y sus recortes).

- **Archivos:** `LG-MAP.def.json` (la definición, fuente única), `LG-MAP.svg` (generado), `LG-MAP-pantalla.png` (2.400 px de ancho), `LG-MAP.png` (impresión, 3.600 px), `Generadores/lgmap.py`, `Generadores/verificar_lgmap.py`, `recortes/` (lo que se miró al componer), `recortes-revision/`, `Revision.md`, `recortes-aplicacion/` y `Aplicacion.md`.
- **Fuentes:** el trazado `CT/OUTPUTs/Bitacoras-Redaccion/Guias/Complemento-Mapas-Y-GIS/Trazado.md` (§1 rutas y escenarios, §2 índice, §4 remisiones, §5 la ficha de capa, §6 el concepto con sus 15 elementos) y `ART` 2.1.1 §2.1 (escenarios) y §5.8.2 (unidades, temas con su «qué es · qué no es», metodología y criterio).
- **Molde:** `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`.
- **Rótulo:** «LG-MAP 2.0 · pizarra · borrador para la revisión de quien pidió · 2026-12-08».

## Molde: qué toma del mapa-simple

| Rasgo del mapa-simple (carta 018 §1) | Dónde está en LG-MAP |
| --- | --- |
| 1. Arriba, la frase del arco | «cómo se pasa de saber dónde está un tramo a guardarlo, corregirlo y mostrarlo: de la progresiva y la geometría a la base, a QGIS, al panel y al camino», debajo del título, y el recuadro con la pregunta que abre el recorrido |
| 2. Descenso vertical por pasos | Paso 1 a Paso 5 = U-N9.1 a U-N9.5, en el orden de la §2 del trazado. Izquierda: «Paso n: nombre» y la pregunta identificadora (con la barra gris de cita). Centro: cajas grises monoespaciadas con la flecha al siguiente. Derecha: el ejemplo del caso, entre comillas |
| 3. Todos los temas del capítulo | En su paso, con el título en negrita, el id en chico y en gris, y la línea «qué es · qué no es» de `ART` §5.8.2 |
| 4. Ramas | 5 horquillas: API de mapas / GIS (paso 1); progresiva / geometría bajo «El mismo tramo, dos datos» (paso 2); cuenta del técnico / cuenta de la app (paso 3); Leaflet 1.9.4 / MapLibre GL JS bajo el componente aislado (paso 4); canal OTA / servidor del producto, de dónde llegan las teselas (paso 5; desde la 2.1.2) |
| 5. Notas al costado con «qué no es» | 11 recuadros de borde fino: dos cosas que se confunden, progresiva no es geometría, el SRC del proyecto, KML y KMZ, integración por datos, la sección C, la costura, Leaflet y el fondo OSM (con la compuerta del fondo, A MEDIR en el piloto), las preguntas para cerrar el paso 4, sin señal, 300 m y 50 m |
| 6. Malo frente a bueno | 4 pares donde `ART` o el trazado dan el criterio: SRC y unidad (`ART` §5.8.2, «Criterio»), un tipo por capa (T-N9.2.1), la capa publicada (T-N9.3.3) y la atribución del fondo (trazado §5, lista de T-N9.4.6) |
| 7. Lo que contiene un artefacto | Listas dentro de la caja: la tabla de piezas (EJ-N9.1), la ficha de capa, plantilla PROPUESTA, en dos tiempos (paso 2, se llena en T-N9.2.1: tipo, SRC, regla, unidad; paso 3, se completa en T-N9.3.3: cuentas, claves de cruce, publicada, reglas), la capa GeoJSON (tipos, `filter`, `style`, fondo y atribución) |
| 8. Ciclos que se realimentan | **No se dibuja ninguno: la guía no los tiene** (ver Decisiones, D1) |
| 9. Remisiones | 17 etiquetas chicas («→ guía 1, T-N2.2.2»), sin explicar, al pie de la columna derecha de cada paso; sólo las dos de U-N1.7 del paso 3 llevan glosa, para distinguirlas. La metodología remite a la guía 3, U-N7.3, y a la guía 5, N8, en la cabecera |

## Zonas

Lienzo de 2.400 × 6.099 px (6.020 hasta la 2.1.2), fondo blanco, DejaVu Sans y DejaVu Sans Mono. Columnas: izquierda 50–1010, eje 1060–1580, derecha 1630–2350.

| Zona | y (px) | Qué muestra |
| --- | --- | --- |
| Cabecera | 50–568 | Título, subtítulo con las cuentas (5 capítulos, 23 temas), la frase del arco, la pregunta que abre el recorrido, quién la lee (RL-1 por la guía 3, RL-4, RL-6, RL-5), los escenarios E1, E2, E3, E5 y E6, cómo se trabaja cada capítulo (las pruebas del Anexo B, `ART` L1378) y los rótulos de las tres columnas |
| Paso 1 · U-N9.1 | 568–1305 | API de mapas frente a GIS; la tabla de piezas |
| Paso 2 · U-N9.2 | 1305–2431 | El mismo tramo, dos datos; el SRC; el KMZ; la ficha de capa. El boceto del tramo `RN99990020` (ILUSTRATIVO) con sus dos datos y dos malo/bueno |
| Paso 3 · U-N9.3 | 2431–3746 | PostGIS; QGIS con cuenta y sus dos cuentas; la sección C; la capa publicada; la ficha completa |
| Paso 4 · U-N9.4 | 3746–4790 | Leaflet + OSM; la capa GeoJSON; el componente aislado con su rama; la sección A; la atribución como malo/bueno; la costura; las preguntas para cerrar el paso |
| Paso 5 · U-N9.5 (opcional) | 4790–5681 | Borde y flechas punteados: el mapa en el teléfono, con Leaflet en el contenido; de dónde llegan las teselas (canal OTA o servidor del producto, abierto); la proximidad y el informe |
| Pie | 5681–6099 | Cómo se lee, marcas (con PROPUESTA y SIN VERIFICAR), siglas (con DoD, estudio de factibilidad, BSD 2-Clause, Etapa 2, bundle JS, costura y EJ-N9.I) y el rótulo |

## Cobertura

- **Unidades y temas:** los 5 ids de unidad y los 23 de tema de la §2 del trazado están en la definición, una vez cada uno y en el orden de la §2 (con T-N9.3.5 antes de T-N9.3.3 y el orden propio de U-N9.4, cuyo motivo va como nota gris en el paso). El verificador lee el trazado vivo y da rojo si falta uno, si sobra uno o si cambia el orden.
- **Concepto del trazado:** los 15 elementos de la §6, con su texto exacto, están dibujados: el 1 es el título; del 2 al 11, la pregunta y el artefacto de cada caja del eje; el 12, la caja madre del paso 2; el 13, el criterio del malo/bueno del paso 4; el 14, la caja del componente aislado; el 15, la nota «La costura».
- **Lo que suma la pizarra:** 8 ejemplos (4 con su fuente de `ART`, 3 ILUSTRATIVOS y el del largo 0,02, con fuente y cifra ILUSTRATIVA), 11 notas, 4 malo/bueno, 17 remisiones, 28 cajas de artefacto (con las ramas), la glosa de cada sigla en su primer uso (V-NOV del trazado) y la marca PPS, los escenarios y lo que se evalúa en cada capítulo (`ART` §5.8.2, columna «Evaluación»).

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lgmap.py                     # LG-MAP.def.json -> LG-MAP.svg
LGMAP_PRIVADOS='…' python3 Generadores/verificar_lgmap.py   # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-MAP.svg --export-type=png --export-filename=LG-MAP-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-MAP.svg --export-type=png --export-filename=LG-MAP.png --export-width=3600
```

- Toda corrección va en `LG-MAP.def.json`. Cada paso trae `temas`, `eje` (cajas con `q` pregunta, `a` artefacto, `detalle`, `lista`, `nota` y `rama`), `ejemplos` (con `ilustrativo` o `fuente`), `boceto`, `malobueno`, `notas` y `remisiones`. Los textos admiten `**negrita**`, `` `mono` `` y `[[id en gris]]`.
- El compositor usa sólo la biblioteca estándar de Python y la tabla de anchos por carácter de DejaVu Sans de LC-00 (copiada sin cambios, con su margen del 3 %). La maquetación es propia de la pizarra: cada paso es una banda con tres columnas de alto automático; la banda mide lo que su columna más larga. Las notas van a la columna más corta (izquierda o derecha), como el recuadro del hito del mapa-simple.
- Render: 1,43 s la de pantalla y 2,36 s la de impresión en la composición; 2,94 s y 4,88 s en la aplicación. Siempre con `timeout 60 taskset -c 23`. No hubo «BLOQUEO: render».

## Verificación

`verificar_lgmap.py` importa el compositor y comprueba once cosas sobre la misma maquetación que se dibuja:

1. **Cobertura** de la §2 del trazado (5 unidades y 23 temas, en orden, dibujados).
2. **Concepto:** los 15 elementos de la §6, pregunta y artefacto por separado.
3. **Texto dentro de su caja** y del margen.
4. **Superposiciones** de cajas y de renglones.
5. **Conexiones:** cada flecha va a ids que existen y toca sus bordes; a cada artefacto y a cada rama le llega una flecha (el descenso no se corta).
6. **Ninguna línea ni decoración sobre un renglón** (incluye las calles y el tramo del boceto).
7. **Contraste WCAG ≥ 4,5:1** (fórmula de LC-00, W3C WCAG 2.1).
8. **Cuerpo de 22 px como mínimo** en la versión de pantalla (carta 018 §1).
9. **Lo privado:** IP, rutas de máquina y URL siempre, y los términos de `LGMAP_PRIVADOS` (la lista no se escribe aquí porque la lámina irá a un repositorio público).
10. **Ejemplos:** cada uno con «ILUSTRATIVO» o su fuente; el código del tramo, marcado.
11. **Rótulo** con el texto exacto de la carta 018 §3.

**Resultado de la 2.0: verde** en los once controles, con 9 términos privados: 99 formas, 368 renglones, 91 trazos y 27 flechas. **Tras la aplicación: verde** en los once, con 9 términos privados: 99 formas, 381 renglones, 90 trazos y 27 flechas.

**Prueba aislada del verificador (R4):** sobre una copia temporal de la definición sin T-N9.3.3 y con el elemento 5 cambiado, dio **rojo con 3 fallas** (falta T-N9.3.3, no se dibuja, falta «Un SRC para todo: metros, no grados») y salió con 1. La copia se borró.

## Decisiones y apartamientos

| # | Qué | Decisión | Motivo |
| --- | --- | --- | --- |
| D1 | Rasgo 8, la realimentación | No hay flecha de vuelta ni «se realimenta» | Ni la §5.8.2 de `ART` ni el trazado describen un ciclo en N9: lo que hay es una cadena (KMZ → QGIS → PostGIS → capa publicada → mapa). Dibujarlo sería inventar. Los únicos «a calibrar» (300 m y 50 m) y «A MEDIR en el piloto» (el fondo, en la nota «Leaflet y el fondo OSM», desde la aplicación) van como notas |
| D2 | Pregunta de cada caja | La pregunta va dentro de la caja, arriba y en gris; el artefacto, debajo y en mono. La primera caja del paso 1 no la repite: es la del recuadro de apertura (H7) | En el mapa-simple la pregunta está a la izquierda, pero acá la izquierda la ocupan los temas. Así la flecha del eje no cruza texto, y la caja sigue siendo «el artefacto» (P5) |
| D3 | Preguntas del eje | Las de la §6 del trazado (elementos 2 a 11); las cajas que no tienen pregunta en la §6 toman la pregunta identificadora del tema de `ART` (T-N9.1.3, T-N9.4.7, T-N9.4.3, T-N9.4.5, T-N9.3.5, T-N9.5.3) o dicen «Lo que se evalúa», con la evaluación de `ART`, o «La ficha de capa, completa» | Nada inventado |
| D4 | Ficha de capa | Se llena en dos tiempos: en el paso 2 (tipo, SRC, regla, unidad) y en el paso 3 (cuentas, claves, publicada, reglas) | Trazado §5: «se llena tipo, SRC y regla» en T-N9.2.1 y «se completan cuentas, claves y publicación» en T-N9.3.3. Se rotula «plantilla PROPUESTA» (la aprueba quien pidió con el trazado, §5) y dice en qué tema se llena; ya no lleva los ids EJ-N9.2 y EJ-N9.5, que son ejemplos y no la plantilla (H5) |
| D5 | Ejemplos | Los que salen de una pregunta de `ART` llevan «fuente: ART, T-…»; los demás, ILUSTRATIVO. El tramo `RN99990020`, los km 12,3 y 18,7, los 6.400 m y el 0,02 son ILUSTRATIVOS | Carta 018 §1.2 y trazado §6 |
| D6 | Escenarios | La línea de escenarios nombra E1, E2, E3, E5 y E6 con su nombre de `ART` §2.1, y no dice que las guías 3 y 5 usen E3 | Errata E1 de la 2.1.1 (H1 de la revisión 1.1) |
| D7 | Hermana y stack | Sin dibujo del stack | P3 rige para las guías 1 y 2; en la pizarra, el lugar de cada pieza en las capas lo dice T-N9.1.3 y la tabla de piezas, y la costura va como nota y remisión («la nombra, no la dibuja», trazado §6) |
| D8 | El mapa en el teléfono (cambiada en la 2.1.2) | UICascaron respondió la U-4: Leaflet en el contenido, por bundle JS. La rama pasa a lo que sigue abierto: canal OTA o servidor del producto, con la nota «De dónde llegan las teselas: falta decidir, lo decide UICascaron» | `ART` 2.1.2 §5.8.2, «El mapa en el teléfono», y §10 |
| D9 | Malo/bueno | Sólo donde hay criterio escrito; la frase va entera y se parte por ancho | Carta 018 §1.6. Las piezas de la lista se juntan para que una línea partida no se lea como dos ítems |
| D10 | Tamaño | 2.400 × 6.020 px en pantalla; impresión a 3.600 × 9.030 | Carta 018 §1: ancho fijo, alto libre. Deja el A3 apaisado de la carta 014 §2.2 |
| D11 | Lo privado | Sin hosts, MyAI, PushDispatch ni enlaces a la base de conocimientos; UICascaron se nombra | Carta 018 §2 y carta 014 §2.4 |

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto del trazado §6. Guardada en `version-1.1/` |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Aplicación de la revisión 1.0 (H1 a H9). Guardada en `version-1.1/` |
| 2.0 | 2026-12-08 | compositor (carta 018, §3) | La lámina pasa a **pizarra** con el molde del mapa-simple: 5 pasos con sus 23 temas, eje de artefactos con 5 ramas, 8 ejemplos, 10 notas, 4 malo/bueno y 18 remisiones. Generador y verificador nuevos (11 controles, con la cobertura de la §2 del trazado), en verde |
| 2.0 | 2026-12-08 | aplicador (carta 018, §3) | Aplicación de la revisión 2.0: H1 a H6 y H8 aplicados, H7 aplicado en parte y la sigla T1–T3 de H6 rechazada (detalle en `Aplicacion.md`). Suma lo que se evalúa en cada paso, la metodología con sus remisiones, la compuerta del fondo y las preguntas de cierre, el SIN VERIFICAR de T-N9.5.1, la ficha como plantilla PROPUESTA y siete siglas; quita las glosas de las remisiones. Verificador en verde |
| 2.0 · 2.1.2 | 2026-12-09 | aplicador de la 2.1.2 (carta `EXP2/evidencia/020`) | El mapa del teléfono pasa a Leaflet en el contenido (respuesta U-4 de UICascaron, K-N13.3 resuelta): T-N9.5.2 y su línea, la glosa, lo que se evalúa, el artefacto A11 con su detalle y la rama, que ahora muestra lo abierto (canal OTA o servidor del producto), y la sigla BSD 2-Clause en lugar de MIT. Regenerada: 2400 × 6099 px, 99 formas, 388 renglones, 90 trazos y 27 flechas; verificador en verde en los once controles, con 9 términos privados; render en 1,52 s y 2,49 s con `timeout 60 taskset -c 23`. El rótulo no cambia (control 11) |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`. La leyenda dice «PROPUESTA = criterio propio de esta guía».

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). D14: las fuentes y criterios dicen «temario, T-N9…» y «(temario, N9)», sin la sigla. D16: rojo «SIN LISTA». SVG y PNG regenerados.
