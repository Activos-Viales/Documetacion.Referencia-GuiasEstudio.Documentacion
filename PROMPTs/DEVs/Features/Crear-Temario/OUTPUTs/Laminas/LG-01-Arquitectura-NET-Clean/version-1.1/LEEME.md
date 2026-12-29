# LG-01 · Guía 1 · Arquitectura .NET Clean — lámina de la guía

Una sola hoja que deja ver de un vistazo toda la guía 1: la pregunta que la abre («¿Dónde va cada pieza del alta de un tramo, y quién puede depender de quién?»), el corte de la calzada con el núcleo (Domain y Application) y las capas externas (Infrastructure, WebAPI y Panel), cada una con su flecha de dependencia hacia el núcleo, y debajo el recorrido de nueve preguntas, cada una con el artefacto que deja. Es un **borrador para la revisión de quien pidió** (versión 1.1, 2026-12-08: la 1.0 con la revisión aplicada; ver `Revision.md` y `Aplicacion.md`). Se aprueba junto con el trazado, antes de que se escriba la guía (carta 014, fase 1139).

- **Archivos:** `LG-01.def.json` (la definición, fuente única), `LG-01.svg` (generado), `LG-01.png` (impresión, 4961 × 3508 px: A3 apaisado a 300 ppp), `LG-01-pantalla.png` (2400 px) y `recortes/` (detalles que se miraron al componer, `cmp-*`; en la revisión, `rev-*`; en la aplicación, `apl-*`).
- **Fuentes:** el concepto de la lámina, `BR/Guias/01-Arquitectura-NET-Clean/Trazado.md` §6 (pregunta, tabla de pasos, qué se ve primero, flechas obligatorias, hermanas, los 20 textos y el boceto); la coordinación de los trazados, `BR/Guias/Coordinacion-Trazados.md` (L1, L4 y L5) y `BR/Guias/Aplicacion-Cruces.md` (L1: «corte de la calzada, núcleo abajo, cuatro flechas hacia adentro»); la lámina del conjunto, `LC/LEEME.md` y su especificación §3.1, §3.2 y §3.8 (paleta, tipografía, tipos de caja y rótulos de capa).
- **Método:** el de LC-00. La definición en JSON, un compositor en Python con la biblioteca estándar que escribe el SVG, el render a PNG con Inkscape y un verificador. El SVG nunca se edita a mano.
- **Alcance:** la lámina no nombra infraestructura propia, hosts ni servicios privados.

## Zonas

Lienzo de 4961 × 3508 px, fondo `#FAF7F0`, marco a 60 px, margen de 120 px, DejaVu Sans. Los niveles de letra son los de LC-00 (T0 200 px … T5 46 px, mínimo absoluto). Rectángulos en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra | Elementos del concepto |
| --- | --- | --- | --- |
| Z0 Título | 120,120 – 4841,610 | Insignia «1», suprarrótulo, título y el cartel verde con la pregunta que abre | 1, 2 |
| Z1 El corte | 120,640 – 4841,1910 | Banquinas (complementos) a los lados; la calzada con su eje; Panel, WebAPI e Infrastructure lado a lado; el núcleo con Application y Domain; las cuatro flechas de dependencia; la franja de base | 12 a 19 |
| Z2 El recorrido | 120,1950 – 4841,3050 | «Las preguntas en orden, con su artefacto»: nueve tarjetas 0 → 8 (la 2, más ancha), cada una con su número, su pregunta, una flecha fina verde y el artefacto en pastilla; debajo del paso 4, unida por un trazo de enlace, la placa de las historias | 3 a 11, 20 |
| Z3 Pie | 120,3070 – 4841,3388 | La leyenda en dos columnas, las siglas y el rótulo | — |

Cada capa del corte lleva, en el mismo círculo de tinta con número blanco de las tarjetas (con un aro blanco para que se vea sobre Panel), el número del paso que la construye (boceto del trazado: Panel 8, WebAPI 7, Infrastructure 6, Application 4, Domain 3). Así el lector une el corte con el recorrido.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg01.py                     # LG-01.def.json -> LG-01.svg
python3 Generadores/verificar_lg01.py           # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-01.svg --export-type=png --export-filename=LG-01.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-01.svg --export-type=png --export-filename=LG-01-pantalla.png --export-width=2400
```

- Toda corrección va en `LG-01.def.json`. Los tipos de caja son los de LC-00 más cuatro propios: `capa_ext` (capa externa con lugar para la marca de paso), `nucleo`, `capa_nuc` (Application y Domain) y `tarjeta` (un paso del recorrido).
- `lg01.py` es copia de `LC/Generadores/lc00.py` con tres cambios: los íconos de leyenda `dep`, `paso` y `banquina`; el círculo `num` con borde opcional; y la punta `flechaPunta` (trazos con `"flecha": "punta"`), que acorta el trazo media punta para que la flecha toque el borde de la capa sin entrar ni dejar asomar el trazo. En la 1.1 se suman la punta `flechaVerde` (trazos con `"flecha": "verde"`), el ícono `sigue` y el ícono `paso` relleno de tinta.
- Trazos: `dep` (dependencia, 14 px, tinta), `sigue` (recorrido, 6 px, verde de la pregunta) y `enlace` (la placa de las historias con el paso 4, 4 px, gris, a trazos, sin punta).
- Los renders tardaron 0,6 s (pantalla) y 2,3 s (impresión), dentro de la condición de 60 s. En la 1.1, 0,6 s y 2,2 s.

## Verificación

`verificar_lg01.py` es copia de `verificar_lc00.py`, usa la misma maquetación que dibuja y comprueba trece cosas: las diez de LC-00 (inventario, texto dentro de su caja, superposiciones, conexiones, contraste WCAG ≥ 4,5:1, ningún texto bajo 46 px, ninguna línea sobre un texto, `sobre`, puertos y decoraciones) y dos del concepto:

11. **Reglas del corte:** las flechas de dependencia son exactamente las cuatro del concepto (Infrastructure → Application, WebAPI → Application, Panel → Application, Application → Domain); ninguna sale del núcleo hacia afuera; cada una llega al borde de su destino; Application no queda encima de Infrastructure; las tres capas externas van lado a lado (mismo alto); Domain y Application quedan dentro del núcleo.
12. **Marcas de paso:** cada capa lleva el número del paso que le toca, con el mismo círculo que la tarjeta de ese paso (1.1, H2).
13. **Recorrido y placa (1.1):** las flechas entre tarjetas y dentro de ellas usan sólo el trazo `sigue` (H1), y la placa de las historias está unida al paso 4 (H6).

El inventario tiene 22 elementos: los 20 del concepto, con su texto exacto, más el rótulo «núcleo» y el rótulo de la lámina. En los pasos 3 a 11 se comprueban el número, la pregunta y el artefacto. Además busca lo privado: direcciones IP, rutas de máquina y URL siempre, y los términos que se le pasen en la variable `LG01_PRIVADOS`, separados por comas (la lista no se escribe en el archivo, como en LC-00).

**Resultado de la versión 1.0: verde** en los doce controles y en lo privado. Son 81 formas, 109 renglones y 21 trazos. **Versión 1.1: verde** en los trece; 84 formas, 110 renglones y 22 trazos. La prueba aislada de lo nuevo está en `Aplicacion.md`.

**Prueba aislada del verificador (R2 y R4).** Se corrió contra siete definiciones alteradas en memoria. La definición sin cambios da verde. Las seis malas dan rojo:

| Caso malo | Controles que lo detectan |
| --- | --- |
| Flecha Application → Infrastructure | concepto (3) |
| Infrastructure dibujada debajo de Application | superposición, línea sobre texto y concepto |
| Texto 19 cambiado | inventario |
| Palabra larga en la banquina | inventario y texto |
| Marca de paso de WebAPI cambiada de 7 a 6 | concepto |
| Nombre de host en la placa | inventario y privado |

**Medición del ancho estimado (R4).** El estimador de LC-00 se volvió a medir sobre esta lámina, sin dar por buena la medición de allá: se compararon los renglones de 6 caracteres o más con la caja que da Inkscape (`--query-all`). La relación real/estimado fue:

| Tipografía | Renglones | Mínimo | Mediana | Máximo |
| --- | --- | --- | --- | --- |
| Condensed | 42 | 0,929 | 0,954 | 0,965 |
| Condensed Bold | 30 | 0,934 | 0,952 | 0,965 |
| Book | 5 | 0,955 | 0,959 | 0,960 |
| Bold | 12 | 0,915 | 0,953 | 0,968 |
| Mezclas (con Mono o Bold) | 5 | 0,955 | — | 0,967 |

El estimador nunca se quedó corto: el máximo es 0,968.

## Decisiones y apartamientos

| # | Concepto (trazado §6) | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A1 | Boceto: «Application ──► Domain» en una fila dentro del núcleo | Application arriba, a todo el ancho del núcleo, y Domain debajo, más angosto, con la flecha hacia abajo | Las tres flechas de las capas externas tienen que llegar a Application sin cruzar Domain. Así el corte queda como lo fijó la coordinación (`Aplicacion-Cruces.md`, L1: «núcleo abajo, cuatro flechas hacia adentro») y Domain es el estrato más hondo. Todas las flechas apuntan hacia abajo, hacia el núcleo |
| A2 | Capas externas «alrededor, no apiladas encima ni debajo» | Las tres van lado a lado sobre el núcleo, a la misma altura, ninguna sobre otra, como en el boceto. Application no queda encima de Infrastructure, y el verificador lo comprueba | El boceto y la coordinación (L1, estratos) las ponen en una fila sobre el núcleo. **Para la revisión:** si quien pidió quiere un «alrededor» literal (Panel a la izquierda, WebAPI arriba, Infrastructure a la derecha), es un cambio de rectángulos en la definición |
| A3 | Textos 12 a 16 en un renglón: «Panel · Blazor Interactive Server para el panel» | El nombre de la capa Clean en T2 Bold, con su «·», y debajo el rótulo de LC-00 en T3 | Con el texto en un solo cuerpo, el nombre de la capa no se distinguía. El texto es el mismo, letra por letra (lo comprueba el inventario) |
| A4 | Textos 3 a 11 «n · pregunta → artefacto» | Número en un círculo, pregunta, flecha hacia abajo y artefacto en pastilla de tinta | Es la forma del mapa-simple y de LC-00 (A16). El inventario comprueba el número, la pregunta y el artefacto de cada paso |
| A5 | Boceto: «0 → 1 → … → 8» al pie de la calzada | Una fila de nueve tarjetas con flechas entre los números, debajo del corte | No entraban en la calzada sin bajar de T5. Las marcas de paso en las capas unen el corte con el recorrido |
| A6 | Texto 20 con la nota «diccionario (U-N2.1, P-7) y matriz (U-N3.4) son de esta guía (L5)» | Se dibuja sólo la frase entre comillas. En la 1.1 va bajo el paso 4, en dos renglones (H6) | La nota explica por qué la frase sólo nombra las historias (L5 de la coordinación); no es texto de la lámina |
| A7 | — | Se suman el suprarrótulo «Guías de estudio · Activos viales» (el de LC-00), la insignia «1», el rótulo «núcleo» (del boceto), el título del recorrido «Las preguntas en orden, con su artefacto» (el encabezado del concepto), la franja de calzada sin texto, la leyenda, las siglas y el rótulo | Hacen falta para leer la lámina y para que sea de la familia de LC-00. No agregan temas ni cifras |
| A8 | Siglas | ADR, API, REST, CI, JS, EJ, N y cap., con las expansiones de LC-00 cuando las tiene. EF Core no se expande | La expansión de EF Core no está en `ART` ni en LC-00 |
| A9 | — | Banquinas en T4 con relleno de 8 px | Con 12 px, «Contenedores,» se salía 1 px de la caja |
| A10 | — | Las flechas del recorrido usan la punta de LC-00 (en la 1.1, verde: `flechaVerde`), que entra unos pocos px en el destino; las de dependencia usan `flechaPunta`, que termina en el borde | En el corte, la punta tiene que tocar la capa de destino y no entrar en ella |

**Hermana LG-02.** Los textos 12 a 17, las capas `E12` a `E17` y las flechas `D-PAN`, `D-API`, `D-INF` y `D-APP` de la definición se pueden copiar tal cual (pedido del trazado a la coordinación, L1).

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto del trazado §6, con el método, la paleta y la tipografía de LC-00. Verificador de doce controles en verde, probado con seis casos malos |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Revisión aplicada (`Aplicacion.md`): recorrido con flecha fina verde y leyenda con los dos signos (H1); marcas de capa con el círculo de las tarjetas (H2); Panel en «Blazor Interactive Server» / «para el panel» (H4); tarjeta 2 más ancha y recorrido 90 px más bajo (H5); placa de las historias bajo el paso 4 (H6); H3 sin cambio, queda como pregunta para quien pidió. Verificador de trece controles en verde |
