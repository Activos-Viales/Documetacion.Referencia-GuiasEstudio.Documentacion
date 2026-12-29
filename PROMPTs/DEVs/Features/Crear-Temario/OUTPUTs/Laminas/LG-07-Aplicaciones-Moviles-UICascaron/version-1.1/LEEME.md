# LG-07 · Aplicaciones móviles con UICascaron — lámina de la guía 7

Una hoja que deja entender la guía 7 de un vistazo, como `mapa-simple.bmp`. Muestra el teléfono partido en dos capas: el contenido arriba, el contenedor nativo abajo y el puente entre las dos. Entran dos flechas, «Tienda» al contenedor y «Canal firmado» al contenido, y a la derecha está la API de la guía 1. Al costado va el recorrido de la guía, de P1 a P8: una pregunta por paso, con el artefacto que deja. Es un **borrador para la revisión de quien pidió** (versión 1.0, 2026-12-08).

- **Archivos:** `LG-07.def.json` (la definición, fuente única), `LG-07.svg` (generado), `LG-07.png` (impresión: 4961 px de ancho, A3 apaisado a 300 ppp), `LG-07-pantalla.png` (2400 px) y `recortes/` (los detalles que se miraron al componer, con prefijo `comp-`).
- **Fuentes:**
  - `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Trazado.md`, §6 «El concepto de la lámina»: la pregunta que abre, las 8 preguntas con su artefacto, qué se ve primero, los 18 elementos con su texto exacto y el boceto. De §1 salen los prerrequisitos por guía y la ruta RL-6.
  - `ART` 2.1: §5.7.1, que da las unidades U-N13.1 a U-N13.8, «derivado de A» y la marca PPS opcional; la fila de RL-6 (L433); y la fila de E5, «Relevamiento sin señal: un toque crea el hallazgo».
  - `LC/LEEME.md` y `LC/Generadores/` (LC-00 1.1), de donde salen el método, la paleta, la tipografía y los tipos de caja.
- **Método:** el de LC-00. La definición va en JSON, `Generadores/lg07.py` escribe el SVG, Inkscape hace el PNG y `Generadores/verificar_lg07.py` lo verifica. El SVG nunca se edita a mano.
- **Alcance:** la lámina no nombra infraestructura propia, hosts ni servicios privados. UICascaron sí se nombra.

## Zonas

Lienzo de 4961 × 3508 px, fondo `#FAF7F0`, marco a 40 px, DejaVu Sans. Rectángulos en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra |
| --- | --- | --- |
| Z0 Título | 100,100 – 4861,520 | «Guías de estudio · Activos viales · Guía 7»; el círculo 7 y el título; las cuentas (8 unidades, N13, foco A, E5, marca PPS opcional); RL-6 y lo que hay que leer antes. A la derecha, el cartel verde con la pregunta que abre (elemento 1) |
| Z1 El teléfono | 100,560 – 3200,2960 | Tienda (17) y Canal firmado (18) con sus flechas. El teléfono (500,950 – 1940,2520) con Contenido (3) y `HybridWebView` (4), Puente (5 y 6) y Contenedor nativo (2), con Base local (10) → Outbox (11). La llegada por el canal (7, 8 y 9), la nota Blazor Hybrid (16), la flecha «Se envía una vez, con su autor» (12) a la API de la guía 1 (14). Abajo, la Compuerta (13) y el Toque (15) |
| Z2 El recorrido | 3260,560 – 4861,2960 | P1 a P8: la pregunta en llano, su unidad y el artefacto en una pastilla. Las pastillas se encadenan con flechas, como los pasos del mapa-simple en LC-00 |
| Z3 Leyenda y rótulo | 100,3000 – 4861,3408 | Nueve símbolos, las siglas y el rótulo |

Cada marca **Pn** del teléfono va dentro del elemento que responde la pregunta n, como en el boceto del concepto. P1 está en Tienda y en Canal firmado, P2 en el contenedor, P3 en el contenido, P4 en el puente, P5 en el canal, P6 en la base local, P7 en la compuerta y P8 en la API y en el toque.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg07.py                     # LG-07.def.json -> LG-07.svg
LG07_PRIVADOS="<términos separados por comas>" python3 Generadores/verificar_lg07.py   # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-07.svg --export-type=png --export-filename=LG-07.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-07.svg --export-type=png --export-filename=LG-07-pantalla.png --export-width=2400
```

- Toda corrección va en `LG-07.def.json`. La sintaxis de la definición es la de LC-00: `tipos`, `pila`, `fila`, `grilla`, `rect` con expresiones como `"OUTBOX.cy-190"`, `rel`, `conexiones` y `cadenas`.
- `lg07.py` parte de `lc00.py` 1.1 y no le cambia la maquetación ni la tabla de anchos. Le suma cuatro tipos:
  - `telefono`: el marco, la ranura y la barra de inicio;
  - `capaP`: las dos flechas del puente;
  - `servidor`: el bloque de la API, con dos bandejas;
  - `compuerta`: un semáforo, rojo arriba y verde abajo.
- También suma el tipo `pantalla`: la vista web con una pantalla esquemática, sin texto. Además hay una punta de flecha por color de trazo (en LC-00 había una sola, negra), y las muestras de leyenda `paso`, `capaC`, `capaP`, `capaN`, `api` y `trazo:<estilo>`.
- Los renders tardaron 0,60 s (pantalla) y 1,32 s (impresión), dentro de los 60 s de la regla 5.

## Verificación

`verificar_lg07.py` usa la misma maquetación que dibuja y comprueba doce cosas:

1. **Inventario:** 59 entradas. Son los 18 elementos con su texto exacto, las 8 preguntas con su unidad, los 8 artefactos, los 8 números del recorrido, las 10 marcas Pn del teléfono, el título, las cuentas, RL-6, la segunda mitad de la pregunta que abre, las siglas y el rótulo.
2. **Texto dentro de su caja.**
3. **Superposiciones:** ninguna hermana pisa a otra y cada hija queda dentro de su madre.
4. **Conexiones:** las 6 del teléfono y las 7 flechas del recorrido apuntan a ids que existen y tocan esas cajas.
5. **Contraste WCAG de 4,5:1 o más.**
6. **Ningún texto bajo 46 px.**
7. **Ninguna línea sobre un texto.**
8. **Lo marcado `sobre` no toca renglones ajenos.** En esta lámina no hay nada marcado `sobre`.
9. **Puertos.** Esta lámina no usa puertos.
10. **Decoraciones:** ni la ranura, ni la barra, ni las flechas del puente, ni las bandejas, ni el semáforo, ni la pantalla esquemática cruzan el texto de su forma.
11. **Marcas:** cada Pn del teléfono está dentro del elemento que responde su pregunta.
12. **Recorrido:** cada flecha entre artefactos deja 30 px o más a la vista.

Lo privado se busca como en LC-00: direcciones IP, rutas de máquina y URL siempre, y los términos de la variable `LG07_PRIVADOS`. La lista no se escribe en el archivo, porque va a un repositorio público. Se corrió con los términos de la regla 4 de la carta 014.

**Resultado de la versión 1.0: verde** en los doce controles y en lo privado. Son 95 formas, 115 renglones y 13 trazos.

**Resultado de la versión 1.1: verde** en los trece controles, con los términos privados de la regla 4 en `LG07_PRIVADOS`. Son 97 formas, 119 renglones y 13 trazos.

**Prueba del verificador (R2).** ¿Qué definición mala pasaría? Se probaron cinco, cambiadas en memoria, y las cinco dieron rojo:

| Definición mala | Controles en rojo |
| --- | --- |
| Elemento 9 sin «Sin “Listo”» | inventario |
| P6 corrida fuera de la base local | superposición, línea sobre texto, marcas |
| «Tienda» alargada hasta salirse de la caja | texto, línea sobre texto |
| Una dirección IP en la nota 16 | inventario, privado |
| La flecha del envío que no llega a la API | conexiones, línea sobre texto |

El verificador no juzga si la lámina **se entiende**. Eso se mira en el PNG y es tarea de la revisión.

**Ancho estimado del texto: [SIN MEDIR en LG-07].** El estimador es el de LC-00, medido allí contra Inkscape (`--query-all`). La relación real/estimado fue de 0,909 a 0,969: el estimador nunca se quedó corto. Aquí no se volvió a medir, porque la regla 5 de la carta limita Inkscape al render. En su lugar se miraron recortes del PNG de impresión (`recortes/comp-*.png`): ningún texto toca su borde. Queda para la revisión medirlo si se habilita la consulta.

## Decisiones y apartamientos

| # | Concepto o carta | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A1 | El trazado nombra `Lamina-07-Aplicaciones-Moviles.png` | Los archivos se llaman `LG-07.*` | La carta 014 §3.1 pide `<Id>.png`, y rige la carta |
| A2 | La API con el mismo bloque y rótulo que en las láminas 1 y 2 (PROPUESTA DEL TRAZADO) | Bloque gris oscuro (`capa2`, el gris del corte del stack de LC-00), con el rótulo exacto «API de la guía 1», debajo «WebAPI · Web API REST con OpenAPI» en texto secundario, y dos bandejas. En la leyenda, «gris = la WebAPI de la guía 1» | Cotejado en la 1.1 (Revision H2): LG-01 y LG-02 dibujan `capa2` con «WebAPI · Web API REST con OpenAPI», y manda la hermana. El stack de `ART` dice «ASP.NET Core Web API con OpenAPI» (L132). La leyenda deja de decir «gris oscuro», porque en LC-00 y LG-01 es el Panel (`capa1`) |
| A3 | La pregunta que abre, entera; el elemento 1, corto | El cartel lleva el elemento 1 en grande y, debajo, «… y cómo llega a la oficina sin perderse ni repetirse» | Las dos partes salen del concepto. La corta se lee primero |
| A4 | El boceto pone «(Pn)» al lado de cada elemento | Un círculo Pn dentro del elemento (control 11) y, a la derecha, el recorrido de P1 a P8 con pastillas encadenadas | Se lee de P1 a P8 «como en el mapa-simple», con la misma forma que los descensos de LC-00 |
| A5 | El 16, nota al margen del 3, en su renglón | Caja punteada a la derecha del teléfono, con una flecha punteada al primer renglón del título del contenido, el que dice «Blazor WebAssembly» (1.1, Revision H1) | Dentro del teléfono no entraba sin partir el título del contenido en tres renglones más |
| A6 | Del 7 al 9, al costado de la flecha del canal | En una caja de borde azul a la derecha, unida a «Canal firmado» por una línea punteada azul | La flecha baja al centro del contenido, y al costado no había ancho para tres renglones |
| A7 | En el boceto, la API está debajo del teléfono | La API va a la derecha del contenedor nativo, con el 12 arriba de la flecha | «Qué se ve primero» la pone «a la derecha», y prevalece sobre el boceto |
| A8 | El 13 y el 15 abajo, sin forma fijada | Dos cajas al pie de Z1. La compuerta lleva un semáforo, rojo arriba y verde abajo | El semáforo dice «rojo antes del verde» sin texto nuevo |
| A9 | La tipografía de LC-00 (T0 de 200 px para el título) | Se suma el nivel TT de 116 px para el título. El resto de los niveles es igual al de LC-00 (T5 de 46 px son 11 pt a 300 ppp) | A 200 px, «Aplicaciones móviles con UICascaron» no entra en A3 junto al cartel |
| A10 | `HybridWebView` (4) | La vista web lleva una pantalla esquemática: renglones grises, un campo y un botón verde, todo sin texto | Sin ella, el contenido era una caja vacía que ocupaba la mitad del teléfono. No afirma nada que no esté en `ART` |
| A11 | El marco de LC-00, a 60 px en A2 | El marco va a 40 px en A3 | Proporción con la hoja |
| A12 | La leyenda de LC-00 | Una leyenda propia de nueve símbolos: cartel, paso, las dos flechas, los cuatro colores de capa y el punteado de las notas al margen (1.1, Revision H5). Siglas: API, E, GPS, N, PdC, PPS, RL y U | Son los símbolos y las siglas que aparecen en esta lámina |

## Control de cambios

| Versión | Fecha | Quién | Qué cambió |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor de LG-07 | Primera composición desde el concepto del trazado (§6) |
| 1.1 | 2026-12-08 | aplicador de LG-07 | Aplica H1 a H5 de `Revision.md` y rechaza H6 (motivos en `Aplicacion.md`): la nota 16 sube al título del contenido; la API lleva «WebAPI · Web API REST con OpenAPI», como sus hermanas; la flecha «Tienda» entra por el título del contenedor; el teléfono se ensancha (500–1940) y el título del contenido queda en dos renglones; la leyenda suma «punteado = nota al margen» y pasa a cinco columnas |
