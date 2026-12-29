# LC-00 · El mapa de las guías — lámina del conjunto

Una sola hoja que muestra de un vistazo todo el conjunto de las guías de estudio: las siete guías y los dos complementos como una red de ciudades unidas por las rutas de lectura, el caso de estudio como un tramo de camino con sus escenarios, incrementos y pruebas de concepto, el método de preguntas en dos descensos (el mapa-simple y la spec), el stack en corte, cómo se construye y las piezas del repo. Quien pidió la aprobó el 2026-12-09 a las 10:55. La **versión 2.1 de la lámina** (2026-12-09, fase 1325, carta `EXP2/evidencia/035` §2.4), sobre el **temario 2.1**, ajusta sólo los nodos de la guía 5 al rediseño: el SDD (Spec Kit) con Spec Kit, un desarrollador con su agente, desde una funcionalidad, con la LG-05E como su lámina (errata 2.1.3, «LC-00, nodos de la guía 5»). La 2.0 entera (definición, SVG, generadores y LEEME) está en `version-2.0/`.

- **Archivos:** `LC-00.def.json` (la definición, fuente única), `LC-00.svg` (generado), `LC-00.png` (impresión, 7016 px de ancho: A2 apaisado a 300 ppp), `LC-00-pantalla.png` (2400 px) y `recortes/` (detalles que se miraron al componer, `rev-*` de la revisión, `apl-*` de la aplicación y `a21-*` de la actualización al temario 2.1); `version-1.1/` guarda la definición, el SVG, el PNG de pantalla, el LEEME y los generadores de la 1.1.
- **Fuentes:** `insumos/inventario-del-conjunto.md` (§1 a §6), `insumos/inventario-unidades.md`, `insumos/mapa-simple-referencia.png` (la forma del descenso: una pregunta por paso, el artefacto al costado y la vuelta que se realimenta) y la especificación del jurado, `conceptos/Veredicto-y-Especificacion.md`. El despacho de la presidencia sumó **AJ-8** y **AJ-9** (guía 1) y **AJ-10** (guía 6); **AJ-5** quedó diferido y no se dibuja. Desde la 2.0, las cifras y la ruta RL-6 salen del temario 2.1 (`CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`: L326, 91 unidades; L357–L365, unidades por guía y complemento; L433, RL-6) y de la carta `EXP2/evidencia/014` §3.4.
- **Método:** el de la lámina LD-01 de la casa. La definición en JSON, un compositor que escribe el SVG, el render a PNG y un verificador. El SVG nunca se edita a mano.
- **Alcance:** la lámina no nombra infraestructura propia, hosts ni servicios privados. La IA local figura como «servidor Ollama local».

## Zonas

Lienzo de 7016 × 4961 px, fondo `#FAF7F0`, DejaVu Sans. Rectángulos en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra |
| --- | --- | --- |
| Z0 Título | 120,120 – 4520,610 | Título, subtítulo, los tres focos (A, B, C) y las cuentas: 7 guías, 2 complementos, 91 unidades, temario 2.1 |
| Z1 Construcción | 4600,120 – 6896,700 | Las siete etapas, sin avance, y las siete piezas del repo como pestañas |
| Z2 La red | 120,650 – 4520,3700 | Rutas de lectura, la entrada «Estoy acá → ¿qué aplico?», RL-5; las ciudades G1 a G7, los paradores N6 y N9, ID-2; el panel V2 con su consola (AJ-6 + AJ-7); las líneas RL-1 a RL-3 y RL-6 |
| Z3 El tramo | 120,3720 – 4520,4841 | El caso: ID-1 sobre los mojones I0–I7, ID-3 (puente), las señales E1–E7, los peajes PdC-1 a PdC-8 y el obrador con el material práctico |
| Z4 El método | 4600,740 – 6896,2960 | Los dos descensos, lado a lado y sin puente (2.1): guía 3 (8 pasos del mapa-simple, vuelta «se realimenta») y guía 5, «SDD con Spec Kit» (6 pasos: constitución, spec, plan, tareas, implement y converge, con las preguntas de la LG-05E; vuelta «deriva: vuelve a la spec»). La placa de abajo dice «Lado a lado, sin puente: la guía 5 parte de una funcionalidad, no de una historia del Sprint» |
| Z5 Corte | 4600,3000 – 6896,3700 | El stack en capas, con banquinas, la señal de IA y la calzada auxiliar del móvil |
| Z6 Leyenda y rótulo | 4600,3720 – 6896,4841 | Símbolos, siglas y rótulo |

Dentro de Z2, cada columna es una pila de alto automático: la columna 1 (170–2090) lleva arriba la franja izquierda (rutas, entrada, RL-5; 370 px de ancho desde la 2.0) y G1, y abajo el panel PAN a todo el ancho; la columna 2 (2170–3340) lleva G2, G4 y G6, con pasillos de 90 px donde pasan RL-2 y RL-3 con sus placas; la columna 3 (3420–4500) lleva G3, N6 y N9, G5, ID-2 y G7, con 60 px entre ciudades.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lc00.py                     # LC-00.def.json -> LC-00.svg
python3 Generadores/verificar_lc00.py           # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LC-00.svg --export-type=png --export-filename=LC-00.png --export-width=7016
timeout 60 taskset -c 23 inkscape LC-00.svg --export-type=png --export-filename=LC-00-pantalla.png --export-width=2400
```

- Toda corrección va en `LC-00.def.json`. Los tipos de caja (`tipos`) fijan relleno, borde, relleno interno y tipografía; cada nodo puede pisarlos. Los nodos se apilan (`pila`), se ponen en fila (`fila`), en grilla (`grilla`) o en un rectángulo fijo (`rect`, que admite expresiones como `"G5.y0+200"`).
- Las conexiones (`conexiones`) llevan puntos con expresiones sobre los rectángulos de los nodos, así que siguen a las cajas si cambian de alto. Las flechas de los descensos salen de `cadenas`.
- El compositor usa sólo la biblioteca estándar de Python. Para partir los renglones usa una tabla de anchos por carácter de DejaVu Sans (Book, Bold, Condensed, Condensed Bold, Mono), leída de los TTF instalados, más un margen del 3 %.
- Los renders tardaron 0,9 s (pantalla) y 2,7 s (impresión), dentro de la condición de 60 s (1.0 y 1.1). En la 2.0, 0,9 s y 3,3 s, con `timeout 60 taskset -c 23`.

## Verificación

`verificar_lc00.py` usa la misma maquetación que dibuja y comprueba diez cosas:

1. **Inventario:** 171 elementos que la especificación ubica (y AJ-8, AJ-9 y AJ-10; 184 desde la 2.0, con RL-6), cada uno con su id y los fragmentos de texto que tiene que contener.
2. **Texto dentro de su caja:** cada renglón, con su ancho estimado, queda dentro del interior de su caja.
3. **Superposiciones:** ninguna hermana pisa a otra y cada hija queda dentro de su madre, salvo las marcadas `sobre` a propósito (insignias N6/N9 sobre el borde de la ciudad y rótulos de las vueltas).
4. **Conexiones:** cada una apunta a ids que existen y sus extremos tocan esas cajas; están las 19 que pide la especificación, más los cuatro tramos de RL-6 desde la 2.0.
5. **Contraste WCAG ≥ 4,5:1** de cada texto contra su fondo.
6. **Ningún texto bajo 46 px** (T5, 11 pt a 300 ppp).
7. **Ninguna línea sobre un texto.**
8. **Lo marcado `sobre` no toca renglones ajenos** (insignias y rótulos de las vueltas). Desde la 1.1.
9. **Puertos:** cada tramo con puertos deja 40 px o más de trazo a la vista y ningún puerto pisa a otro. Desde la 1.1.
10. **Decoraciones:** ninguna decoración interna de una forma (franja del mojón, rombo 2.1, círculo de número, señal, poste) cruza el texto de esa forma. Las anota el dibujo, así que se verifica lo que se dibuja. Desde la 1.1.

Además busca lo privado: direcciones IP, rutas de máquina y URL siempre, y los términos que se le pasen en la variable `LC00_PRIVADOS`, separados por comas. Esa lista no se escribe en el archivo porque irá a un repositorio público.

**Resultado de la versión 1.0: verde** en los siete controles y en lo privado. Son 286 formas, 425 renglones y 31 trazos. Con los tres controles nuevos, la definición 1.0 da rojo: 4 en `sobre`, 18 en puertos y 8 en decoraciones (H3, H1 y H4 de la revisión).

**Resultado de la versión 1.1: verde** en los diez controles y en lo privado. Son 291 formas, 437 renglones, 31 trazos y 180 elementos de inventario.

**Resultado de la versión 2.0: verde** en los diez controles y en lo privado. Son 297 formas, 441 renglones, 35 trazos y 184 elementos de inventario. La medición R4 del ancho estimado no se repitió: la tipografía y la tabla de anchos no cambiaron, y el control de texto sigue usando el mismo estimador.

**Control 11 (lámina 2.1), la guía 5:** los nombres de sus cinco unidades se leen de `TR5` §2 (2.1) y tienen que estar en G5-TEMAS, hasta los dos puntos; ninguna forma dice «dos niveles» ni «une los dos descensos»; y los nodos de la guía 5 (G5, COLC, C1 a C6) no dicen «asistente».

**Resultado de la versión 2.1: verde** en los once controles y en lo privado, con diez términos en `LC00_PRIVADOS`: 297 formas, 438 renglones, 35 trazos y 184 elementos de inventario. El verificador acepta una definición como argumento. **Prueba aislada** (copias fuera de la carpeta): sin cambios, verde; «asistente» en la pregunta del paso 1 de C, rojo (inventario y guía 5); «mapa en dos niveles» de vuelta en PZ2, rojo (guía 5); U-N8.1 nombrada «Qué es SDD», rojo (inventario); la definición 2.0, rojo (22 en inventario y 5 en guía 5). Las cuatro con salida 1.

**Fórmula de contraste.** La fuente es W3C, WCAG 2.1 (https://www.w3.org/TR/WCAG21/), glosario: «L = 0.2126 * R + 0.7152 * G + 0.0722 * B», con «if RsRGB <= 0.04045 then R = RsRGB/12.92 else R = ((RsRGB+0.055)/1.055) ^ 2.4». La razón es «(L1 + 0.05) / (L2 + 0.05)». El umbral de 4,5:1 sale del criterio 1.4.3: «a contrast ratio of at least 4.5:1».

**Medición del ancho estimado (R4).** Se compararon los 425 renglones con la caja que da Inkscape (`--query-all`) para los de 6 caracteres o más. La relación real/estimado fue:

| Tipografía | Renglones | Mínimo | Mediana | Máximo |
| --- | --- | --- | --- | --- |
| Book | 34 | 0,936 | 0,962 | 0,969 |
| Condensed | 311 | 0,909 | 0,955 | 0,969 |
| Mono | 3 | 0,937 | 0,945 | 0,952 |

El estimador nunca se quedó corto. Los factores medios de la especificación (0,60, 0,66 y 0,54 em, marcados [SIN MEDIR]) quedan cerca del máximo medido sobre los textos de la lámina: Book da una media de 0,515 y un máximo de 0,598. Con ellos la lámina perdía un 15 % de ancho útil.

## Decisiones y apartamientos

| # | Especificación | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A1 | Z0 120–700; Z2 740–3460; Z3 desde 3500; Z5 hasta 3980; Z6 desde 4020 | Z0 120–610; Z2 650–3700; Z3 3720–4841; Z5 3000–3700; Z6 3720–4841 | Con T5 = 46 px, las columnas de Z2 necesitaban un 17 % a 27 % más de alto que el que daba la especificación: 3563, 3661 y 3372 px contra 2890. Se comprimieron Z0, Z3 y Z5 y se ganó alto para Z2. El orden de las zonas no cambia |
| A2 | Subzonas fijas de Z2 (G1 780–2180; PAN 780–2180, 2580–3440; RUT, ENT e INF en 140–680) | Columnas con alto automático. G1 queda en 690–2180 (+6 % de ancho); la franja izquierda, en 170–620. **PAN va a todo el ancho de la columna 1 (170–2180)**, debajo de G1 | El panel no entraba en 1400 × 860 (necesitaba 1291 px de alto). A 2010 de ancho entra en 907 |
| A3 | C1: x 640, de 3540 a 2060 | C1 sube por el margen izquierdo (x 136) y entra a ENT por la izquierda | PAN ocupa ahora la franja por donde subía |
| A4 | Barrios de G1 en una grilla de 2 × 2 | Cuatro bandas a todo el ancho. El nombre del barrio va en T3 Bold y los temas siguen en el mismo párrafo, en T5 Condensed | En una grilla de 2 × 2 no entraba: la columna de 630 px partía cada título en dos renglones |
| A5 | Temas de cada ciudad como lista | Temas en un párrafo, separados por « · » | Ahorra entre 100 y 170 px por ciudad |
| A6 | G6: etiqueta «AJ-7 · El asistente conversacional dentro del panel, como diseño de interfaz ← ver el panel» | **No se dibuja (lo que no entró).** AJ-7 sigue en el título del panel («AJ-6 (guía 1) + AJ-7 (guía 6)»), y la doble línea verde C10 une G6 con la consola | G6 se pasaba 186 px de la columna aun con las demás compresiones |
| A7 | Rombo 2.1 de 70 px | Rombo de 130 × 90 px | «2.1» en T5 Bold Condensed mide unos 76 px y no entra en un rombo de 70 |
| A8 | Placa de sigla RL en el primer y el último puerto | Hay cuatro placas verticales: RL-2 y RL-3 bajo el haz C3, y RL-1 y RL-2 bajo C7. El primer puerto de RL-1 lleva el rótulo «RL-1 entra por el caso» | El último puerto de RL-3 (C8, de G4 a G6) no lleva placa: entre las dos ciudades hay 42 px |
| A9 | C11 por x 4480 | Las franjas B y C bajan por el hueco entre Z2 y Z4 (x 4545 y 4575) | Por x 4480 cruzaban N9 y G5 |
| A10 | Vuelta de C de 6 a 2 sin lugar fijado | Va por un carril a la izquierda de las pastillas, con su rótulo vertical | No había lugar a la derecha, que es el borde de la zona |
| A11 | Z5: capas de 110 px y banquinas de 260 px; pie abajo | Capas de 100 px y banquinas de 370 px; el pie va debajo del título | Con 260 px, «OpenStreetMap» y «Contenedores:» no entraban |
| A12 | Siglas con título propio | «Siglas:» abre el párrafo. Se agregan **DTO** (por AJ-8) y **JS** (por «bundle JS»). RL-4 y RL-5 van en una fila propia de la leyenda | Hacía falta lugar, y la regla 7 de la carta pide explicar las siglas |
| A13 | Placas de foco «A · Arquitectura .NET Clean» | La letra va en el círculo y el texto sigue sin «A ·» | Evita repetir la letra |
| A14 | Carteles en T5 (Book implícito) | Carteles en T5 Condensed | Lo permite la especificación §3.1 y ahorra un renglón por cartel |
| A15 | Etapas y pestañas de igual ancho | El ancho de cada una sigue el largo de su texto | Así ninguna pasa de dos renglones, salvo la del mapa conceptual, que ocupa tres |
| A16 | Pasos del descenso sin numerar | Cada pregunta lleva su número en un círculo | Sigue el «Paso N» del mapa-simple |
| A17 | Ancho por carácter promedio | Ancho por carácter de cada glifo, medido (ver la Verificación) | R4: se midió antes de usarlo |
| A18 | Número de la insignia, 40 pt en un círculo de 160 px | Se verifica con la altura de la cifra (0,73 em) y no con el renglón | El renglón de 1,2 em es más alto que el círculo, pero la cifra entra |

**Ubicación de lo que sumó el despacho:**
- **AJ-8**, en N3: «La API con controladores y DTO con su mapeo · Minimal APIs como contraste».
- **AJ-9**, en N1: «El arranque de .NET: `Program.cs` y el registro de servicios».
- **AJ-10**, en G6, debajo de AJ-4: «El ejemplo de cambio de adaptador corre con el servidor Ollama local, Gemini en su nivel gratuito y Claude por API».

**Quedó para la revisión (resuelto en la 1.1):** REST, IA y V2 sin explicar (H10) y el poste de 12 px de los carteles (H14). La cifra de la insignia (40 pt) sigue igual: la revisión no la observó.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 040, §3.3) | Primera composición desde la especificación del jurado, con AJ-8, AJ-9 y AJ-10 del despacho y AJ-5 diferido. Verificador de siete controles, en verde |
| 1.1 | 2026-12-08 | aplicador (carta 040, §3.5) | Se aplicaron los 14 hallazgos de `Revision.md` (detalle en `Aplicacion.md`). Las rutas se ven y se siguen: pasillos de 90 px en la columna 2, puertos de 11 px que no se pisan, punta de sentido en cada tramo, patrones de período corto, placas RL en los pasillos y RL-3 más clara (`#4A8FD6`: gris 133 contra 82 de RL-1). Insignias enteras sobre el techo, mojones con la franja gris debajo del texto, unidades de N6 y N9, núcleo de cada guía, G7 sin E5 ni PdC-8, AJ-6 completo, AJ-7 marcado en G6, siglas nuevas (IA, SDK, REST, V2 y GPS), insignia de la leyenda con su número, rótulo con 20 px de relleno, carteles sin poste y rombo de 140 × 100. El verificador suma tres controles (`sobre`, puertos y decoraciones) y queda en verde |
| 2.0 | 2026-12-08 | actualizador de LC-00 (carta `EXP2/evidencia/014`, §3.4) | La lámina pasa al **temario 2.1**: 91 unidades (antes 76); guía 1 con 37 (antes 31); guía 6 con 9 (antes 8); guía 7 con 8 unidades y su N13 (antes «por definir»), con sus insignias N6 y N9; complementos con 6 y 5, que ahora nombran a la 7 entre sus usuarias. Se traza la **ruta RL-6**, la extensión móvil de la PPS: guías 1 y 2, complemento de Entorno, complemento de Mapas y guía 7 (cuatro tramos `C13-1` a `C13-4`, placa vertical sobre el haz de G1 a G2 y fila en «Rutas de lectura»). El rótulo dice «temario 2.1». El verificador suma RL-6 al inventario y a las conexiones, y queda en verde. Detalle en `Actualizacion-2-1.md`; la 1.1 quedó copiada en `version-1.1/` |
| 2.1 | 2026-12-09 | constructor (carta `EXP2/evidencia/035` §2.4, fase 1325) | Nodos de la guía 5 según el rediseño (A29 a A31): G5, el descenso C, la placa de U-N8.0 y PZ2; rótulo «lámina 2.1, 2026-12-09 · ajuste tras la aprobación de quien pidió». En el verificador, el control 11 y el inventario de esos nodos. Verde en los once. Renders: 3,5 s los dos. Recorte `recortes/a13-guia5.png` (impresión) |

**Apartamientos nuevos de la 1.1** (siguen la tabla de arriba):

| # | Especificación o 1.0 | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A19 | Franja izquierda de 450 px; columna 2 de 1080 | Franja de 360 px y columna 2 de 1170 (G1 no cambia de ancho) | Los pasillos de 90 px y la etiqueta de AJ-7 no entraban: con 90 px más, el título de G6 baja de tres renglones a dos y su pregunta, de dos a uno |
| A20 | Leyenda con título en su propio renglón | «Leyenda» abre la fila de RL-4 y RL-5 | Las siglas nuevas y el rótulo con 20 px de relleno necesitaban un renglón |
| A21 | Parador N6 y N9 de igual ancho | N6 tiene peso 1,5 | Con las unidades sumadas, N6 era el más alto y fijaba la fila |
| A22 | Rombo 150 × 100 (pedido de la revisión, H14) | Rombo 140 × 100 | Con 150 px el texto de todas las etiquetas se corría 20 px y la guía 1 crecía. Con 140 × 100, «2.1» deja 8 px por lado a la altura de la cifra, y lo comprueba el control de texto |
| A23 | Placa RL en cada tramo (H2) | Hay placas en el haz de G1 a G2, en los pasillos de la columna 2 y bajo C7. Los tramos C4 (G2 a G3) y C5 (G3 a G4) no las llevan | Pasan por la calle de 80 px entre columnas, con la línea al medio: una placa encima taparía la línea, y al costado no hay lugar |
| A6 | (1.0) AJ-7 no se dibujaba en G6 | **Revertido:** etiqueta «AJ-7 · el asistente, en el panel ←» entre AJ-4 y AJ-10 | H8 de la revisión |

**Apartamientos de la 2.1** (nodos de la guía 5; nada más cambia):

| # | 2.0 | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A29 | G5: «¿Qué debe hacer el sistema, y por qué, sin decir cómo?» y «U-N8.0 · el mapa en dos niveles · Qué es SDD · … · Parte 1: diseño · parte 2: pruebas» | Cabecera «5 unidades · N8 · foco C · Spec Kit»; cartel «Una funcionalidad: ¿cómo la llevo, con mi agente, a un código que cumple la spec?»; temas: las cinco unidades de `TR5` §2 y «lámina LG-05E» | Carta 035 §2.4. El cartel acorta la pregunta que abre la LG-05E («Quiero que el sistema haga esto: …»), que en 46 px ocupaba tres renglones; el nombre de U-N8.0 va hasta los dos puntos y «Parte 1 · parte 2» sale. Con todo, G5 queda en 599 px, el alto de la 2.0: la columna 3 no tiene holgura, y con los textos enteros G5 medía 765 y G7 se salía de su placa (rojo en el verificador) |
| A30 | Descenso C: «Guía 5 · la spec (SDD)», preguntas con «el asistente», pasos 5 y 6 «Verificación de conformidad» y «Spec actualizada» | «Guía 5 · SDD con Spec Kit»; las preguntas de la LG-05E de SK-1, SK-2, SK-4, SK-6, SK-8 y SK-9, literales; artefactos Constitución, `spec.md`, `plan.md`, `tasks.md`, «Código · implement» y «Converge: «Converged» o tareas nuevas». La vuelta «deriva: vuelve a la spec» queda | Es el descenso de la guía 5: con el rediseño son los pasos de Spec Kit (`TR5` §6). La vuelta es T-N8.4.2, «Deriva: el cambio entra por la spec» |
| A31 | Placa «U-N8.0 une los dos descensos: el mapa en dos niveles», y PZ2 «… · mapa en dos niveles» | «Lado a lado, sin puente: la guía 5 parte de una funcionalidad, no de una historia del Sprint»; PZ2 sin «mapa en dos niveles» | Carta 035: se sacan los «dos niveles» y el puente a Scrum. `Mapa-En-Dos-Niveles.md` sale del repo (despacho de la 1160; errata 2.1.3 §2) y T-N8.0.2 se retiró (`TR5` §2) |

**Apartamientos nuevos de la 2.0:**

| # | 1.1 | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A24 | Franja izquierda de 360 px, separación interna de 40 px | 370 px y 30 px | La fila de RL-6 en «Rutas de lectura» alargaba la franja 245 px y el panel quedaba sin alto (742 px contra 907). Con 370 px, la franja y G1 terminan en 2742 y el panel conserva 908 |
| A25 | RL-5: «quien consulta un tema: por pregunta, a la sección dueña» | «un tema suelto: por pregunta, a su sección dueña» | Mismo sentido (ART L432), dos renglones menos en una caja de nueve caracteres por renglón |
| A26 | Carriles B y C a x 4545 y 4575 | x 4527 y 4553 | RL-6 baja de N9 a G7 por fuera (x 4581): así no cruza las entradas de los carriles a ID-2. Cruza una sola vez el carril B, a la salida de N9 |
| A27 | Guía 7 con «unidades por definir · N13, nuevo», AJ-2 «entra en la versión 2.1» y pie «Fuera de las rutas RL-1 a RL-3» | «8 unidades · N13», «AJ-2 · nueva · espera a UICascaron» y pie «Ruta RL-6: 1, 2, Entorno, Mapas y 7». Los temas suman el puente de capacidades (ART L363) | Las cifras y la ruta de la 2.1; la espera a UICascaron es de ART L363. Para que la placa entrara en la ciudad, los temas se compactaron («Sin red, con outbox», «Integrador: RelevamientoVial») |
| A28 | Tramo de G2 a N6 | Sale del borde inferior de G2 y cruza RL-1 (C5) en la calle de la columna 2 | N6 y G2 no se solapan en alto y la calle la ocupa C5: el cruce no se puede evitar. N6 a N9 pasa por arriba de los paradores, porque entre ellos hay 40 px |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`. **Nota 3 de la 1325:** `verificar_lc00.py` da rojo con `LC00_PRIVADOS` vacía (antes, verde). Decisión 13: este LEEME dice «SDD (Spec Kit)».
