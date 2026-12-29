# LG-06E 1.1 · Guía 6: embeddings y búsqueda vectorial en .NET (póster)

> **La vigente es la instalada** en `OUTPUTs/Laminas/LG-06E-Embeddings/` (copia de la 1.1 del 2026-12-15); esta carpeta queda como bitácora y no se edita.

## Índice

1. [Qué es](#qué-es)
2. [Archivos](#archivos)
3. [Fuentes del contenido](#fuentes-del-contenido)
4. [Zonas](#zonas)
5. [Cómo se genera](#cómo-se-genera)
6. [Verificación](#verificación)
7. [Apartamientos](#apartamientos)
8. [Control de cambios](#control-de-cambios)

## Qué es

Es el póster del panorama de la unidad U-N12.4 de la guía 6 (Capa de IA), temas T-N12.4.3 a T-N12.4.5: dos
modelos (el de embeddings da los vectores, el de chat redacta), dos caminos que salen del mismo modelo de
embeddings y se encuentran en la tabla donde viven los vectores (Indexar en azul continuo, de izquierda a
derecha; Preguntar en ocre a rayas, que llega por el borde derecho, con el permiso en medio), las cuatro maneras
de guardar los vectores con sus cinco criterios, la fusión por puesto, las siete reglas que fija el código, lo que
se mide y lo que queda SIN VERIFICAR. La metáfora es la del concepto elegido: **cada fragmento es una fila** de una
tabla, y la búsqueda es un plan de consulta sobre ella (`Veredicto.md` §2, C1 con cuatro injertos).

Es la segunda lámina de la guía 6, al lado de la LG-06 (la pizarra), como la LG-05E lo es de la guía 5. Viene del
paso 5 de la LG-06 («RAG con citas (fragmentos)»), que la 2.3 extiende sin mover lo aprobado.

Formato: A2 apaisado, 7016 × 4961 px a 300 ppp, margen 80, fondo `#FAF8F3`. Letra mínima 46 px (11 pt × 300 / 72
= 45,8). DejaVu Sans, Condensed y Mono.

## Archivos

| Archivo | Qué es |
| --- | --- |
| `LG-06E.def.json` | La definición, fuente única: lienzo, niveles, paleta, estilos, figuras, formas, trazos, zonas, nodos, reservas y conexiones. La procedencia va sólo en la clave `fuentes` |
| `Generadores/lg06e.py` | El generador: lee la definición y escribe el SVG con la biblioteca estándar. Se publica en `tools/laminas/LG-06E/` |
| `Generadores/verificar_lg06e.py` | El verificador (22 controles); importa el generador. No se publica |
| `LG-06E.svg` | El dibujo. Nunca se edita a mano |
| `LG-06E.png` · `LG-06E-pantalla.png` | Impresión, 7016 × 4961; pantalla, 2400 × 1697 |
| `recortes/comp-*.png` | Nueve recortes de 2400 × 1700 del PNG de impresión (grilla de 3 × 3), para mirar (de la 1.0) |
| `recortes/apl-*.png` | Recortes de la 1.1: el encuentro, la nota del conector, la leyenda, los brazos y la pestaña |
| `version-1.0/` | La 1.0 entera (definición, generadores, SVG, PNG, recortes y este `LEEME`), guardada antes de la 1.1 |

## Fuentes del contenido

- **Inventario:** `G6-EMB/Diseno.md` §6, armado en `Poster/Carta.md` §1 (6.1 a 6.9, con elemento, tipo, nombre
  literal y cuenta) y cotejado con el capítulo `06-Capa-IA/U-N12.4.md`. Manda el capítulo; sus diferencias con el
  diseño son las Δ1 a Δ10 de `Carta.md` §1.10, y todas van como dice el capítulo.
- **Cotejo propio con el capítulo** (2026-12-15): los 14 nombres de .NET, las frases de los lugares, la de Origen,
  la fórmula, el «qué no es», los ejemplos y la cita están en el capítulo con esas letras. Cuatro textos son del
  inventario y no literales del capítulo: «fragmentos con id, por título con tope» y «vector de cada fragmento»
  (pasos de Indexar), «los k primeros con su fuente» (el capítulo, L342: «los k fragmentos más parecidos… que
  empieza con su fuente») y «un motor dedicado» (Δ4). Van como el inventario, que los nombra pasos.
- **Anclaje** (`G6-EMB/1571/Anclaje.md`): P0, ninguno; el único P1 (las citas a EJ-N12.27 con su revisión) no toca
  nada de lo que se dibuja: ningún nombre ni número cambió por el anclaje.
- **Las diez preguntas:** la línea en negrita del capítulo, entera (L334, L352, L530, L538, L546, L733, L739, L749,
  L755, L767); el verificador las vuelve a leer del capítulo.
- **La cita:** «Anthropic does not offer its own embedding model.», de
  https://platform.claude.com/docs/en/build-with-claude/embeddings, consultada el 2026-12-14 (Δ3; el capítulo, L534).
  El póster dice que la página **nombra** a Voyage AI, con el sello SIN VERIFICAR (pide clave).
- **La fórmula:** L741 y L943 («1/(constante de RRF + puesto), con la constante en 60 y el puesto desde 1»); el
  cálculo de A y B es el ILUSTRATIVO de L745, sin decimales.
- **Referencia de contenido:** la figura 8.1 de la guía de la capa de IA para .NET 1.3.0 («Ingesta y consulta de un
  RAG, con el filtro antes de comparar»): de ella salen el sentido de izquierda a derecha, «al arrancar o por lote»
  y «por pedido».

## Zonas

| Zona | Rectángulo (x · y) | Qué tiene |
| --- | --- | --- |
| A | 80-6936 · 80-440 | Título (T0), unidad y temas (T4), píldora «viene de la LG-06» |
| B1 | 80-2040 · 470-1010 | El cartel de la cita, colgado del modelo de embeddings por un hilo |
| B2 | 2140-3740 · 470-1010 | Modelo de embeddings (servicio con enchufe): R1, `IA__Embeddings__Modelo`, `IEmbeddingGenerator<…>`, el ejemplo con sello «corre» |
| B3 | 3840-5580 · 470-1010 | La pregunta L530, «un modelo por función», «pueden ser de dos proveedores», el «No es» |
| B4 | 5700-6936 · 470-1010 | Modelo de chat, «redacta», R7 |
| P1 | 80-6936 · 1010-1140 | «el mismo modelo indexa y consulta» (la R1) y los dos brazos (y 1112) |
| C1 | 80-1760 · 1140-3760 | Indexar · al arrancar o por lote; L334; tres pasos en escalera hasta la altura del encuentro |
| P2 | 1760-1960 | La flecha azul al borde izquierdo del registro, con el eco `INSERT` |
| C2 | 1960-4180 · 1140-3760 | Dónde viven los vectores: cabecera, L538, el aviso de Δ5, el registro (pestaña, atributos, cabecera con R2 y R3, tres filas con el glifo azul, la primera con «aquí se encuentran» y el arranque del trazo del encuentro desde la 1.1, pie), los cuatro lugares (lista) y los cinco criterios (casillas, Origen tildada), y `R-LUGAR` |
| Barra | 4180-4300 · 1868-3353 | El permiso, con R4; el tronco ocre la toca por el borde derecho |
| C3 | 4320-6936 · 1140-3760 | Preguntar · por pedido; L733; carril aparte (`SELECT`); pregunta con `IBuscadorDeFragmentos`; rótulo de la barra (`WHERE`, L767); las dos listas (coseno con el glifo ocre, términos con R6), `R-PLAN`; evidencia (R5, L749); fusión por puesto, con la nota de `HybridSearchAsync` debajo (1.1); los k primeros (`TOP k`); el panel de la fórmula (L739); el contexto, que sube al modelo de chat |
| D1 · D2 · D3 · D4 | 80-2480 · 2540-3940 · 4000-5280 · 5340-6936, y 3800-4700 | Lo que fija el código (R1 a R7) · Lo que se mide (borde punteado, L352) · corre y SIN VERIFICAR · Leyenda y siglas |
| E | 80-6936 · 4740-4881 | Rótulo: «LG-06E 1.1 · póster · A2 apaisado · 2026-12-15 · datos ILUSTRATIVOS, sin cifras de calidad» |

**Reservas** (vacías, controladas): `R-PLAN`, la tercera rama, 800 × 357 debajo de la lista por términos (otra
lista); `R-LUGAR`, la quinta fila, 1340 × 170 debajo de «un motor dedicado» (otro lugar). Los otros previstos del
veredicto (reordenador entre fusión y k, otro proveedor como otro servicio, lo «a medio hacer» como operador a
trazos) usan las figuras existentes.

## Cómo se genera

```bash
cd G6-EMB/Poster/LG-06E
python3 Generadores/lg06e.py                       # escribe LG-06E.svg
timeout 180 taskset -c 23 inkscape LG-06E.svg --export-type=png --export-filename=LG-06E-pantalla.png --export-width=2400
timeout 180 taskset -c 23 inkscape LG-06E.svg --export-type=png --export-filename=LG-06E.png --export-width=7016
LG06E_PRIVADOS=<lista en memoria> python3 Generadores/verificar_lg06e.py
```

El método es el de `armado/laminas/render.sh` (un núcleo, tope de tiempo), con su propia orden porque la tabla de
`render.sh` no tiene la LG-06E. Tiempos medidos: pantalla 0,6 s, impresión 2,2 s. La lista privada se arma en
memoria desde el bloque V2 del despacho, como `verificar_todas.py` lo hace para `LG05E_PRIVADOS`, y nunca se escribe.

Anchos de carácter: leídos de la tabla `hmtx` de los TTF de DejaVu instalados (2026-12-15), con las variantes
negrita, oblicua y negrita oblicua, y un margen del 3 %. Medida contra Inkscape (`--query-all`, 213 renglones): la
caja de tinta mide entre 0,32 y 0,97 del ancho estimado; ninguno se pasa, y ninguno sale de su alto.

## Verificación

**Desde la 1.1:** **VERDE · 22 controles** (gris 47 calculado, 48 medido). Los tres nuevos ven lo que la 1.0 no
veía, y los tres dan rojo contra `version-1.0/LG-06E.def.json` (8 fallas en 20, 21 y 22) antes de dar verde sobre la
1.1: **20** el encuentro dibujado (un trazo ocre encima de las cajas, de la fila del glifo azul al glifo ocre, a su
altura, cruzando la barra; «aquí se encuentran» en esa fila y en ninguna caja de Preguntar; la barra en la leyenda);
**21** `HybridSearchAsync` fuera de las cajas de paso y del panel de la fórmula, en una nota unida a «fusión por
puesto», y ninguna placa a trazos sin leyenda; **22** vocabulario (ni «brazo»; el rótulo de los brazos es la R1
literal; la pestaña no da el almacén por hecho). El 5 admite anclas (una marca dentro del nodo) y el 11 toma la
versión de la definición. Con la lista vacía, rojo en el 14.

En la 1.0: `verificar_lg06e.py`: **VERDE · 19 controles** (gris azul-ocre 47 calculado, 48 medido en el PNG). Los controles,
en su docstring: inventario 6.1 a 6.9 con sus cuentas y los 14 nombres una vez cada uno; preguntas y cita literales
contra el capítulo; caja, zona y margen; superposiciones; conexiones; contraste (texto ≥ 4,5:1, líneas ≥ 3:1);
letra ≥ 46; ninguna línea sobre texto; los dos caminos; Δ5; sin cifras de calidad; reservas; el 60 sin «k», los
cuatro ecos y las siglas; privado (con la lista vacía da rojo); lo publicable (generador y definición sin palabras
de trabajo interno, rutas ni máquinas); rótulo; tabla de anchos; marcas ILUSTRATIVO, SIN VERIFICAR y corre; gris.

**Rojo plantado:** una falla por control en una copia de la definición, en el scratchpad: los 19 se vieron en rojo
y la lista vacía da rojo en el control 14. La parte del control 19 que mide el PNG se vio en verde (48 niveles); su
rojo se vio con la paleta (azul contra un ocre cambiado a `#2D4F7E`).

**Lo publicable,** probado con las funciones de `armado/laminas_rg.py` en una copia: sin claves sospechosas, sin
palabras de la bitácora (V1 y V2) en la definición ni en el generador público, y el generador público, con la
definición sin `fuentes`, escribe un SVG idéntico byte a byte.

## Apartamientos

La especificación (`Veredicto.md` §4) es una hipótesis de medidas; se midió con el maquetado.

| # | Especificado | Hecho | Motivo |
| --- | --- | --- | --- |
| A1 | B: y 480-1120; B1 80-2250, B2 2370-3770, B3 3890-5580 | B: 470-1010; B1 80-2040, B2 2140-3740 (1600), B3 3840-5580 | El servicio en 1400 px pedía 592 de alto y empujaba P1; en 1600 entra `IA__Embeddings__Modelo` junto a «da los vectores» y mide 510. La cita pide 1916 (la URL en placa, 1852) |
| A2 | La pregunta L530, en B2 | En B3, encima de «un modelo por función» | No entraba en el alto de B2; la pregunta es la de la separación de los dos modelos |
| A3 | P1 y 1120-1180; C 1180-3660; D 3720-4660; E desde 4700 | P1 1010-1140 (brazos en y 1112); C 1140-3760; D 3800-4700; E desde 4740 | C pedía 2620 de alto con letra ≥ 46; A y D se comprimieron sin cambiar el orden de zonas |
| A4 | C2: lugares y criterios arriba, registro abajo, aviso debajo del registro | Cabecera, aviso, registro, y debajo lugares y criterios | K4 pide los dos glifos a igual altura; la columna de C3 (carril, pregunta, rótulo) termina en y 2172, y con los lugares arriba (894 px más la cabecera, 372) el primer renglón del registro caía en y ≈ 3180 y las ramas no entraban. El orden de las zonas no cambió |
| A5 | C3: carril, pregunta y rótulo en 4320-4940; ramas 4360-5160 · 360 de alto; nombre 5140-6440; panel 5100-6440; fusión 5720-6240; brazo en x ≈ 5010 | Columna izquierda 4380-5040, ramas 4380-5180 · 560; nombre y panel 5200-6420; evidencia 5240-5680; fusión 5740-6300; k 6360-6936; brazo en x 5100 | `IBuscadorDeFragmentos` en placa mide 614 y `HybridSearchAsync` 513; el alto natural de cada rama es 552 (dos ejemplos, la pregunta L755 y R6). La lista por términos mide lo que la de coseno |
| A6 | K2 baja de la base de 29 | Sale del borde izquierdo de 29 y baja en x 4307, pegado al borde derecho de la barra | Desde la base pisaba el rótulo de la barra; así el tronco toca la barra en toda su altura |
| A7 | Barra 4180-4300 · 2500-3620 | 4180-4300 · 1868-3353 | Empieza a la altura de su rótulo y termina al pie de la lista por términos |
| A8 | Nombre de cada camino arriba, «al arrancar o por lote» / «por pedido» debajo | En el mismo renglón: T1 · T4 | 86 px de alto ganados para la columna de C3 |
| A9 | Escalera de Indexar hasta (1800, 3100) | 15c en 700-1760 · 2290-2430, a la altura del encuentro; 15b y 15a encima | K1 entra horizontal al registro a la altura del glifo azul. Queda aire en el pie de C1 |
| A10 | Texto de Preguntar en ocre `#B5560A` | Título en `#8E4308` | El ocre da 4,33:1 sobre el fondo de C3; el oscuro, 6,3. Las líneas siguen en `#B5560A` |
| A11 | (sin fondo de zona) | C1 en `#EEF2F7` y C3 en `#F8F0E8` | Para que los dos caminos se lean como dos lados de la tabla; todo texto sobre ellos pasa 4,5:1 |
| A12 | Placa gris `#E4E6EA` | Con borde `#8A909C` de 2 px | Sobre la tabla (`#EDEBE6`) la placa sin borde no se distinguía |
| A13 | Registro sin medidas | Columnas 500 · 370 · 260 · 1090; pestaña 1700 × 96; filas de 80 | La placa `[VectorStoreVector(Dimensiones, …)]` mide 1026; `[VectorStoreKey]`, 475 |
| A14 | Leyenda en D4 de 1496, T5 | D4 de 1596 (D2 1400, D3 1280), dos columnas en Condensed T5 | En Sans no entraba en el alto de D; «sello rayado = SIN VERIFICAR» parte en dos renglones |
| A15 | `R-PLAN` 800 × 360 | 800 × 357 | El pie de C |
| A16 | Anchos de carácter sin medir | Medidos (`hmtx`) y comparados con Inkscape | §2.5 de la pieza |
| A17 | (1.1, H6) Angostar C1 y darle el ancho a C3 | Sin cambio: el pie de C1 sigue con aire (de y 2430 a 3760) | Mover el borde C1-C2 corre la tabla, la barra, el tronco, los brazos y las dos reservas, que los controles 9, 12 y 20 miden. C3 se alivió por otro lado: salieron de sus cajas «aquí se encuentran…» (a la tabla) y `HybridSearchAsync` (a una nota) |
| A18 | (1.1) Leyenda con una fila más | La barra va en la fila de «✕ = no es», con una muestra de 40 px | Con una fila más, la leyenda salía de D4 (y 4831 > 4700) |

## Control de cambios

| Versión | Fecha | Qué |
| --- | --- | --- |
| 1.0 | 2026-12-15 | Primera versión, desde la especificación del veredicto (C1 con injertos de C2 y C3); 19 controles con su rojo plantado; estado «en revisión» |
| 1.1 | 2026-12-15 | Revisión aplicada (`Poster/Aplicacion.md`): H1 el encuentro se dibuja (K4, ocre fino encima de la tabla y de la barra, de «aquí se encuentran» en la fila del glifo azul al glifo ocre; la barra entra en la leyenda como «el permiso, un paso»); H2 `HybridSearchAsync` sale de «fusión por puesto» a una nota con placa común («o `HybridSearchAsync`: el conector arma las dos listas y su fusión, sólo si el conector la trae»), unida por un hilo; H3 la pestaña dice «si es un almacén»; H4 el rótulo de los brazos es la R1 («el mismo modelo indexa y consulta»); H6 rechazado (A9 y A17). Generador: conexiones «encima» y con ancla, muestra de la barra. Verificador: controles 20 a 22. La 1.0 entera, en `version-1.0/`. La proyección pasa a 1.1 (H4, H5, H7, H8) |
| 1.1 | 2026-12-15 | Sin estado: la definición pierde «estado» y el rótulo, «en revisión», porque la lámina va publicada con la guía y allí no se lleva el estado de trabajo (como la LG-06 al publicarse). El título de C2 dice «Dónde viven los vectores», con tilde, como la pregunta del capítulo y la hoja 3 de la proyección. El SVG cambia en esos dos renglones (mismas medidas). Verificador: el 16 sin estado, el 1 con la tilde y el **23** nuevo (ni «estado» en la definición ni «en revisión», «borrador» o «aprobada» en lo dibujado ni en el SVG), en rojo contra la definición anterior (5 fallas en 1, 16 y 23) y en verde ahora: **VERDE · 23 controles**; con la lista vacía, rojo en el 14. Recortes `recortes/apl-1846-*` |
