# LG-ENT · Entorno, contenedores, Git y CI — lámina del complemento de entorno

Una sola hoja que responde de un vistazo a la pregunta que abre el complemento: «¿Cómo levanta el sistema en una computadora que nunca lo tuvo?». Lo hace como el mapa-simple: cada caja es una pregunta corta con su artefacto al lado, y una flecha lleva a la siguiente. El recorrido va en tres franjas, una por parte de la guía (antes de la guía 1, después de la guía 1 y con la guía 2). Empieza a la izquierda, en el repositorio, y termina a la derecha, en la caja más grande: «Otra computadora: sistema desde cero (E4)». Es un **borrador para la revisión de quien pidió** (versión 1.1, 2026-12-08; ver el control de cambios).

- **Archivos:** `LG-ENT.def.json` (la definición, fuente única), `LG-ENT.svg` (generado), `LG-ENT.png` (impresión, 4961 px de ancho: A3 apaisado a 300 ppp), `LG-ENT-pantalla.png` (2400 px) y `Generadores/` (`lgent.py` y `verificar_lgent.py`).
- **Fuentes:** el concepto de la lámina, `BR/Guias/Complemento-Entorno/Trazado.md` §6: la pregunta que abre, las 11 preguntas con su artefacto, «qué se ve primero», las hermanas y los 16 elementos con su texto exacto. Además, el mismo trazado: §2 (las tres partes y sus unidades, para las franjas y las etiquetas de unidad), §1 (la cláusula E4 del cierre del compromiso) y §3 (el ensayo de E4 entre pares, en U-N6.5). El método, la paleta y la tipografía son los de `LC/LEEME.md` y `LC/Generadores/`.
- **Hermanas:** ninguna (Trazado §6: `PLAN` §5.2 no le asigna). La propuesta de reusar el dibujo del stack de las láminas 1 y 2 es P-CENT.5, para quien pidió, y **no se dibuja** mientras no la decida.
- **Alcance:** la lámina no nombra infraestructura propia, hosts ni servicios privados.

## Zonas

Lienzo de 4961 × 3508 px (A3 apaisado a 300 ppp), fondo `#FAF7F0`, marco a 60 px, DejaVu Sans. Rectángulos en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra |
| --- | --- | --- |
| Z0 Título | 120,110 – 4841,420 | La insignia «N6» en azul parador (la misma que marca el complemento en LC-00), la línea de serie, el título (elemento 1) y la cuenta: 6 unidades, 20 temas, tres tramos |
| APERTURA | 120,440 – 4841,600 | El cartel verde con la pregunta que abre (elemento 2) |
| F1 Antes de la guía 1 | 120,640 – 1980,2900 | Parte 1, en dos columnas: el repositorio (cajas 1·2, 3 y 4) y la base y el entorno (cajas 5, 6 y 7) |
| F2 Después de la guía 1 | 2040,640 – 2980,2900 | Parte 2: la imagen (8), `compose.yaml` (9) y la guía de instalación (10) |
| F3 Con la guía 2 | 3040,640 – 3700,1760 | Parte 3: la CI, punteada (11, elemento 13). La franja termina debajo de la caja 11, así la flecha de la guía de instalación al destino pasa por el fondo y no por la parte 3 |
| D12 Destino | 3780,640 – 4841,2900 | «Otra computadora: sistema desde cero (E4)», el monitor con la marca de «levantado», la cláusula E4 y el ensayo entre pares |
| ZL Pie | 120,2950 – 3700,3398 | La nota al pie (elemento 16), la leyenda de franjas (elemento 15) y de símbolos, y las siglas |
| ROTULO | 3780,2950 – 4841,3398 | Rótulo |

Cada caja de paso lleva arriba a la izquierda su número de pregunta (el de Trazado §6; la primera caja junta las preguntas 1 y 2, por eso «1·2»), la pregunta, la flechita «→» y el artefacto en una pastilla oscura, y abajo la unidad y el tema de la guía donde se aprende. Las cajas tienen alto fijo por fila (590, 470 y 530 px, con calles de 160 px), así las tres columnas quedan alineadas y cada fila mide lo que pide su caja más llena (la 1·2, la 9 y la 7).

Las flechas (elemento 14) siguen el orden de las preguntas: bajan dentro de cada columna (1·2 → 3 → 4, 5 → 6 → 7 y 8 → 9 → 10), cambian de columna por las calles entre cajas (4 → 5 y 7 → 8) y entran a la altura de la «→» de la caja siguiente y la guía de instalación entra al destino. La CI llega al destino con una flecha punteada.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lgent.py                    # LG-ENT.def.json -> LG-ENT.svg
python3 Generadores/verificar_lgent.py          # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-ENT.svg --export-type=png --export-filename=LG-ENT.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-ENT.svg --export-type=png --export-filename=LG-ENT-pantalla.png --export-width=2400
```

- Toda corrección va en `LG-ENT.def.json`, con la misma gramática que LC-00: `tipos`, `pila`, `fila`, `rect` y conexiones con expresiones sobre los rectángulos (`"C5.x1+40"`). Las flechas dentro de una columna salen de `cadenas`.
- `lgent.py` es una copia adaptada de `LC/Generadores/lc00.py`. Suma cuatro cosas: la insignia de número (`badge`), el monitor del destino (`monitor`), los iconos de la leyenda de esta lámina (franjas, paso, siguiente y opcional), y que el alto libre de una pila se reparte entre varios hijos `estirar` (antes cada uno se llevaba todo). Los dibujos de LC-00 que esta lámina no usa quedaron en el archivo, sin uso.
- Sólo la biblioteca estándar de Python (3.13.5). Render con Inkscape 1.4. Los renders tardaron 1,4 s (impresión) y 0,9 s (pantalla), dentro de la condición de 60 s.

## Verificación

`verificar_lgent.py` usa la misma maquetación que dibuja y comprueba doce cosas. Las diez primeras son las de LC-00, y las dos últimas salen del concepto:

1. **Inventario:** los 16 elementos de Trazado §6, con su texto exacto. Cada caja de paso se comprueba por la pregunta y por el artefacto (la «→» del texto es la flechita dibujada). Suma las cabeceras de franja, las siglas y el rótulo: 20 entradas.
2. **Texto dentro de su caja.**
3. **Superposiciones:** ninguna hermana pisa a otra y cada hija queda dentro de su madre.
4. **Conexiones:** cada una apunta a ids que existen y sus extremos tocan esas cajas.
5. **Contraste WCAG ≥ 4,5:1** de cada texto contra su fondo (la fórmula y la fuente, en `LC/LEEME.md`).
6. **Ningún texto bajo 46 px** (11 pt a 300 ppp).
7. **Ninguna línea sobre un texto.**
8. **Lo marcado `sobre` no toca renglones ajenos** (aquí no hay ninguno).
9. **Puertos** (aquí no hay ninguno).
10. **Decoraciones:** la insignia de número y el monitor no cruzan el texto de su forma.
11. **Recorrido:** hay una flecha llena de cada caja a la siguiente, de la 1·2 a la 10, y de la 10 al destino. La CI es una caja punteada y su flecha al destino también. Cada caja está dentro de su franja.
12. **Lo que se ve primero:** el destino es la caja más grande y está a la derecha de todas. El repositorio (1·2) está a la izquierda y arriba de todas.

Además busca lo privado: direcciones IP, rutas de máquina y URL siempre, y los términos que se le pasen en la variable `LGENT_PRIVADOS` (o `LC00_PRIVADOS`), separados por comas. Esa lista no se escribe en el archivo porque irá a un repositorio público. Se corrió con los nombres de los hosts, el asistente privado, el sistema de despacho privado, la base de conocimientos privada y «de la casa».

**Resultado de la versión 1.0: verde** en los doce controles y en lo privado. Son 94 formas, 111 renglones, 10 trazos y 20 elementos de inventario.

**Resultado de la versión 1.1: verde** en los doce controles y en lo privado (corrido con la misma lista por `LGENT_PRIVADOS`). Son 96 formas, 113 renglones, 10 trazos y 20 elementos de inventario. Renders: 1,3 s (impresión) y 0,6 s (pantalla).

**Medición del ancho estimado (R4).** La tabla de anchos y el margen del 3 % vienen de LC-00, así que se volvieron a medir sobre esta lámina. Se compararon los renglones de 6 caracteres o más con la caja que da Inkscape (`--query-all`). La relación real/estimado fue:

| Tipografía | Renglones | Mínimo | Mediana | Máximo |
| --- | --- | --- | --- | --- |
| Book | 5 | 0,956 | 0,967 | 0,967 |
| Condensed | 76 | 0,930 | 0,957 | 0,968 |
| Mono | 2 | 0,936 | 0,936 | 0,936 |
| Mezcla en un renglón | 4 | 0,938 | 0,956 | 0,963 |

El estimador nunca se quedó corto, así que el control 2 no deja pasar un texto que se salga.

## Decisiones y apartamientos

| # | Concepto (Trazado §6) | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| D1 | Boceto: el repositorio se abre en `.gitignore` y licencia, y baja a PostGIS | Las flechas siguen el orden de las preguntas en una sola línea: 1·2 → 3 → 4 → 5 → … → 10 → destino | El elemento 14 manda que vayan «de cada artefacto al siguiente». Con una sola línea, el novato no tiene que elegir rama |
| D2 | Boceto: `compose.yaml` también llega al destino | Sólo la guía de instalación entra al destino | Es lo que fija el elemento 14. La tabla de textos prevalece sobre el boceto («los textos que valen son los de la tabla») |
| D3 | Franjas por parte de la guía | Tres franjas en columnas. La parte 1 lleva dos columnas: el repositorio (U-N6.1) y la base y el entorno (U-N6.2 y U-N6.3) | Son los títulos de la parte 1 en Trazado §2: «el repositorio, la base y el entorno» |
| D4 | Números de las preguntas 1 a 11 | La primera caja lleva «1·2» y las demás, el número de su pregunta | La caja 3 junta las preguntas 1 y 2 (elemento 3). Así los números coinciden con la lista del concepto |
| D5 | — | Cada caja lleva su unidad y su tema (por ejemplo «U-N6.1 · T-N6.1.1 y T-N6.1.2»), en gris | Une la lámina con el índice de la guía (Trazado §2). No es un texto del concepto: se declara |
| D6 | Destino «(E4)» | Debajo del título del destino van la cláusula E4 («Desde otra computadora, sistema levantado con contenedores desde cero») y el ensayo entre pares | El novato no sabe qué es E4. La cláusula sale de Trazado §1 (`PA:L205`) y el ensayo, de Trazado §3 (U-N6.5) |
| D7 | — | El monitor muestra una marca de «levantado» y no muestra capas | Dibujar la base, la API y el panel dentro sería adelantar P-CENT.5, que es de quien pidió |
| D8 | Leyenda de franjas, un texto | La leyenda pone cada franja con su muestra de color. El verificador comprueba los tres tramos uno por uno | Para que la muestra y el texto queden juntos |
| D9 | — | Siglas al pie: PR, CI, SDK, API, E4, N6, U y T | PR y CI ya se expanden en sus cajas (V-NOV). El resto aparece en las cajas y en las etiquetas |
| D10 | Lámina A3 | 4961 × 3508 px; los niveles de texto son los de LC-00 más un nivel de título de 104 px (`TT`) | El título entra en un renglón a todo el ancho |
| D11 | Cabeceras de franja | Alto fijo de 270 px en las tres | Así las cajas de las tres franjas arrancan a la misma altura, aunque la cabecera de la parte 3 ocupa tres renglones |

**Lo que no se dibuja:** nada del concepto quedó afuera.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto de Trazado §6: los 16 elementos, tres franjas y el destino a la derecha. Generador y verificador copiados de LC-00 y adaptados; el verificador tiene doce controles y queda en verde |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Aplicación de `Revision.md` (H1 a H7, todos P3; detalle en `Aplicacion.md`): etiquetas de las cajas 5 y 11 con T-N6.2.1 y T-N6.6.1; cabecera de la parte 3 con el nombre de U-N5.4; franja 3 acortada para que la flecha 10 → destino no la cruce; conectores 4 → 5 y 7 → 8 a la altura de la «→»; leyenda sin «·» colgantes; insignia N6; alto por fila y monitor de 700 px. Verificador en verde |
