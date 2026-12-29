# LG-03 · Guía 3 · Desarrollo tradicional — lámina del recorrido

Una sola hoja que muestra la guía 3 entera como un recorrido de arriba abajo, al estilo del mapa-simple: quince preguntas en orden, cada una con el artefacto que deja su respuesta en una pastilla sobre el eje, desde «¿Qué problema queremos resolver?» hasta el compromiso validado. Lo opcional para la PPS va a trazos (Planning y Sprint Backlog, la Retrospective), el lazo vuelve del paso 15 al backlog, y desde el paso 11 sale la bajada a la guía 5 («Con SDD: cada historia elegida baja a una spec»). Al costado, las seis disciplinas; abajo, el riel de hitos por horas. Es un **borrador para la revisión de quien pidió** (versión 1.1, 2026-12-08: la 1.0 del compositor con la revisión aplicada, ver `Revision.md` y `Aplicacion.md`).

- **Archivos:** `LG-03.def.json` (la definición, fuente única), `LG-03.svg` (generado), `LG-03.png` (impresión, 4961 px de ancho: A3 apaisado a 300 ppp), `LG-03-pantalla.png` (2400 px) y `recortes/` (detalles que se miraron al componer, `cmp-*`, al revisar, `rev-*`, y al aplicar la revisión, `apl-*`).
- **Fuentes:**
  - el concepto, `BR/Guias/03-Desarrollo-Tradicional/Trazado.md` §6, versión 1.2 (la pregunta que abre, qué se ve primero, las hermanas, la tabla de los 15 pasos y los 20 elementos con su texto exacto);
  - `ART` 2.1 §5.3.1 (N7), para dos cosas que el concepto no fija: qué disciplinas son esenciales (U-N7.1: «Negocio, Producto y Proyectos esenciales») y las horas de los Encuentros (T-N7.7.2: «Encuentros a 16, 32, 51 y 60 h»), que además confirman el texto del elemento 18;
  - el método, la paleta, la tipografía y los tipos de caja, de `LC/LEEME.md` y `LC-00.def.json` 1.1 (la columna B del descenso es el modelo de la columna de pasos).
- **Método:** el de LC-00. La definición en JSON, un compositor en Python con la biblioteca estándar que escribe el SVG, el render a PNG con Inkscape y un verificador. El SVG nunca se edita a mano.
- **Alcance:** la lámina no nombra infraestructura propia, hosts, servicios privados ni sistemas del organismo.

## Zonas

Lienzo de 4961 × 3508 px (A3 apaisado a 300 ppp), fondo `#FAF7F0`, marco a 50 px, DejaVu Sans. Rectángulos en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra |
| --- | --- | --- |
| Z0 Título | 110,90 – 3880,330 | Elemento 1: título y subtítulo |
| Z1 El recorrido | 100,350 – 3880,3110 | Elementos 2 a 16 (columna COL, 130–3130), 17 (RETRO y el lazo) y 20 (SDD y la bajada) |
| Z2 Banda lateral | 3960,100 – 4861,660 | Elemento 19: las seis disciplinas, en dos filas de tres |
| Z3 Leyenda | 3960,700 – 4861,3110 | Símbolos y siglas |
| Z4 Riel de hitos | 100,3150 – 3880,3420 | Elemento 18 |
| Z5 Rótulo | 3960,3150 – 4861,3420 | «LG-03 · borrador para la revisión de quien pidió · 2026-12-08» |

Cada paso es una fila de 180 px: el número en un círculo (78 px), la pregunta (1466 px, T3), un espacio de 110 px con la flecha y la pastilla del artefacto (1304 px, T4 en negrita condensada). La cadena del eje une las quince pastillas. El paso 1 es un cartel verde, como los de LC-00. Fuera de la columna, la caja de SDD queda a la altura del paso 11 (3210–3700) y la placa de la Retrospective, entre los pasos 13 y 14 (3210–3780). El lazo sube por x 3780, a la derecha de las dos: pasa por el borde derecho de la placa, que así cuelga del lazo, y ningún trazo cruza a otro.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg03.py                     # LG-03.def.json -> LG-03.svg
python3 Generadores/verificar_lg03.py           # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-03.svg --export-type=png --export-filename=LG-03.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-03.svg --export-type=png --export-filename=LG-03-pantalla.png --export-width=2400
```

- `lg03.py` es una copia de `lc00.py` con la misma maquetación, la misma tabla de anchos y el mismo dibujo. Suma cuatro formas: `riel` (el riel con un rombo por hito y, con `etiquetas`, las horas debajo y la marca de 0 h), `sdd` (una caja a trazos con la franja de puntos del carril C de LC-00), `llave` (la llave de «(esenciales)») y seis muestras de leyenda (`pastilla`, `pastilla_opc`, `flecha`, `eje`, `lazo` y `hito`).
- Toda corrección va en `LG-03.def.json`. Los tipos nuevos de la definición son `pastilla_opc` (blanca y a trazos), `sdd`, `riel`, `disc` (placa gris de esquinas casi rectas, distinta de la pastilla) y `llave`. Los estilos de trazo nuevos son `flecha_opc`, `lazo` y `sdd`, los tres a trazos.
- Los renders de la 1.1 tardaron 1,27 s (impresión) y 0,60 s (pantalla), dentro de la condición de 60 s.
- El verificador necesita la lista de lo privado: `LG03_PRIVADOS=<términos separados por comas> python3 Generadores/verificar_lg03.py`. Sin ella sale ROJO («SIN LISTA»).

## Verificación

`verificar_lg03.py`, adaptado de `verificar_lc00.py`, usa la misma maquetación que dibuja. Comprueba los diez controles de LC-00 (inventario, texto en su caja, superposiciones, conexiones, contraste WCAG de 4,5:1 o más, ningún texto bajo 46 px, ninguna línea sobre un texto, `sobre`, puertos y decoraciones) y suma dos propios, la forma y los círculos:

- **Inventario (53 entradas):** los 20 elementos del concepto con su texto exacto. Los pasos 2 a 16 se comprueban uno por uno: el número, la pregunta y la pastilla. También están la leyenda y el rótulo.
- **Forma (nuevo):**
  - el paso 1 es un cartel;
  - la pastilla 11 es la de trazos;
  - los 15 pasos van de arriba abajo en orden;
  - el lazo va de P15-A a P8-A y la bajada, de P11-A a SDD;
  - H11, el lazo y la bajada van a trazos;
  - (1.1) las seis disciplinas son de la misma forma, `disc`, y «(esenciales)» es una `llave`;
  - (1.1) el borde derecho de la placa de la Retrospective está sobre el tramo vertical del lazo (±4 px);
  - (1.1) el riel lleva los rótulos «0 h» y uno por hito.
- **Círculos (nuevo en la 1.1):** la cifra de cada círculo numerado entra en la cuerda del círculo a la altura de la cifra (0,73 em), con 4 px de margen por lado. El control del texto mide la caja cuadrada y no el círculo.
- **Conexiones:** las 31 del concepto. Son 15 flechas de la pregunta al artefacto, 14 tramos del eje, el lazo y la bajada.
- **Lo privado:** direcciones IP, rutas de máquina y URL siempre, y los términos de la variable `LG03_PRIVADOS`, separados por comas. Esa lista no se escribe en el archivo porque irá a un repositorio público. Desde la 1.1, sin la variable el control sale ROJO («SIN LISTA»): antes daba verde en silencio.

**Resultado de la versión 1.1: verde** en los trece controles, con la lista de términos privados cargada. Son 116 formas, 99 renglones y 31 trazos. (La 1.0 dio verde con 112 formas y 89 renglones.)

**Prueba aislada del verificador (R4).** En la 1.0 se le pasaron seis definiciones con una falla sembrada cada una, y la definición sin cambios. La sin cambios dio verde y las seis dieron rojo. En la 1.1 se repitieron las seis y se sumaron las de los controles nuevos (tabla de abajo, filas con «1.1»); las trece y la definición sin cambios dieron lo esperado:

| Falla sembrada | Control que la marcó |
| --- | --- |
| Pastilla 5 con otro texto | inventario |
| Pastilla 10 a T1 | superposición |
| SDD encima de la columna | superposición y línea sobre texto |
| Bajada a un id que no existe | conexiones y forma |
| Lazo sin trazos | forma |
| URL en el rótulo | privado y texto (1.1: privado e inventario) |
| 1.1 · Círculo del 10 a 64 px (lo que se vio en el PNG de la 1.0, D8) | círculos |
| 1.1 · Círculo del 10 a 56 px | círculos y texto |
| 1.1 · Círculo del 10 a 78 px (el de la lámina) | ninguno: verde |
| 1.1 · Placa de la Retrospective a x1 3700, como en la 1.0 | forma y texto |
| 1.1 · Riel sin `etiquetas`, como en la 1.0 | forma |
| 1.1 · Software como pastilla | forma |
| 1.1 · Sin `LG03_PRIVADOS` / con `LG03_PRIVADOS=Planning` | privado / privado |

Medida del control de los círculos: «10» en T5 condensada negrita mide 59,3 px estimados. La cuerda útil es 62,4 px en el círculo de 78, 46,3 px en el de 64 y 38,1 px en el de 56. El rango que separa el verde del rojo coincide con lo que se vio en el PNG de la 1.0: el de 64 desbordaba y el de 78 no.

El ancho por carácter es el que LC-00 midió contra Inkscape: la relación real/estimado dio entre 0,909 y 0,969, y el estimador nunca se quedó corto. Esta lámina no lo volvió a medir: usa las mismas fuentes y la misma tabla. Lo que sí se miró es el PNG, entero y en recortes.

## Decisiones y apartamientos

| # | Concepto o LC-00 | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| D1 | «Disciplinas y etapas, en banda lateral» | La banda lleva sólo las disciplinas (elemento 19). Las etapas no se dibujan | Ninguno de los 20 elementos da el texto de las etapas, y la regla 3 de la carta prohíbe inventarlo. Si quien pidió las quiere, el trazado tiene que fijar su texto (T-N7.1.4 las nombra «Seis etapas del recorrido», sin listarlas en el concepto). **Pregunta abierta para quien pidió (revisión H6):** al presentar el borrador se le pregunta si la banda tiene que llevar las etapas; no es una decisión cerrada |
| D2 | Elemento 19 en una línea | (1.1, revisión H3) Seis placas iguales, grises y de esquinas casi rectas, distintas de la pastilla del artefacto, en dos filas de tres. Una llave bajo la primera fila marca Negocio, Producto y Proyectos «(esenciales)»; la segunda fila queda neutra | En la 1.0, tres placas en tinta (iguales a las pastillas) y tres en blanco, apiladas: se leían como artefactos, Software parecía opcional y la pila parecía un orden. `ART` U-N7.1 (L981) hace esenciales a Negocio, Producto y Proyectos y opcionales a Sistemas y Procesos, y no dice nada de Software; T-N7.1.1 (L991) dice que las disciplinas «no son un orden de trabajo». El concepto sólo marca lo esencial, y así se dibuja |
| D3 | Riel de hitos (elemento 18) | El texto, con un riel debajo y un rombo por Encuentro, en proporción a sus horas (16, 32, 51 y 60 sobre 60) | (1.1, revisión H4) Bajo cada rombo va su hora («16 h», «32 h», «51 h», «60 h») y al comienzo, un tic «0 h». El rombo es el hito, que «no tiene duración». **Las horas son condicionales** (trazado §9.2): si el marco no cita el Plan de Trabajo, pasan a datos del marco como ILUSTRATIVO, y los rombos y sus rótulos se corren con `hitos` en la definición. Lo condicional no se escribe en la lámina (tope de 20 elementos): queda acá |
| D4 | Boceto: flecha de cada pregunta a su pastilla | Se dibujan las 15. La del paso 11 va a trazos, como en el boceto | El boceto la marca con «┄┄►». El trazo de la flecha sale del espacio entre la pregunta y la pastilla (`Pn-E`), así no toca el texto de la pregunta |
| D5 | Lazo de 15 a 8 con su rótulo | El lazo sube por la derecha (x 3780) y el texto va en una placa a trazos entre los pasos 13 y 14. (1.1, revisión H1) La placa llega hasta x 3780: el lazo pasa por su borde derecho y la placa se lee como su rótulo | Un rótulo vertical sobre el lazo no se lee en 30 segundos. En la 1.0 la placa quedaba a 80 px del lazo y flotaba. El texto de la placa no toca el trazo |
| D6 | Elemento 20 | Caja a trazos con la franja de puntos azules, el carril C de LC-00, que allí identifica la guía 5 | Así se ve de la misma familia que la columna C de LC-00, donde LG-05 cuelga el nivel de porción |
| D7 | LC-00: T0 de 200 px, en A2 | T0 de 94 px. Los niveles T1 a T5 y el mínimo de 46 px no cambian | El título entra en un renglón a 94 px (3708 px estimados de 3770 disponibles). A 100 px se partía en dos |
| D8 | LC-00: número en círculo de 56 px y T5 | Círculo de 78 px con la cifra en T5 condensada | Los números 10 a 15 se salían del círculo de 64 px: se vio en el PNG. Desde la 1.1 lo ve el control de los círculos (revisión H8) |
| D9 | Pastilla 11, «(a trazos: opcionales)» | Se conserva el texto exacto y además la pastilla va blanca y a trazos | El concepto da el texto. El dibujo a trazos repite lo que dice el subtítulo |
| D10 | Hermana LG-05 | Las pastillas 1, 2, 3, 4, 6 y 9 llevan el texto exacto de la tabla, para que la banda de LG-05 las repita literales. La 5, «Funcionalidades descubiertas», queda a la vista para que el compositor de LG-05 decida (carta 014 §1). **Cruce abierto con LG-05 (revisión H5):** LG-03 baja a SDD desde el paso 11 (elemento 20 de su concepto) y LG-05 1.0 dibuja la bajada desde la pastilla 9, «Período (Sprint)». LG-03 no cambia porque sigue su concepto; queda para el aplicador de LG-05 o para la coordinación de trazados | Coordinación L2 |
| D11 | «Malo: Login, API, Base de datos» | No se dibuja | El concepto lo manda a la explicación del capítulo 0 |
| D12 | LC-00 frente a LG-03 (trazado §9.4.6) | LG-03 sigue su tabla: Problema, Visión, Historia con criterios, Tareas por capa; «Período (Sprint)» en el 9 y el Sprint Backlog en el 11 | Lo que difiere de LC-00 1.1 (B1, B2, B5, B6, B8) lo elige V-COO. Esta lámina no toca LC-00 |
| D13 | Leyenda: «flecha = la respuesta lleva a la pregunta siguiente» | (1.1, revisión H2) Dos renglones: «flecha = la pregunta deja su artefacto» y «eje vertical = el artefacto lleva a la pregunta siguiente», con su muestra | Las 15 flechas horizontales van de la pregunta a su artefacto; lo que lleva a la siguiente es el eje vertical entre pastillas. Es la frase de LC-00 partida en sus dos trazos |
| D14 | Espacio libre en la banda y la leyenda (revisión H9) | (1.1) La banda baja a 100–660 y la leyenda sube a 700–3110, con sus renglones en T2, las siglas en T3 y 50 px entre renglones | Con las disciplinas en dos filas sobraban 550 px en la banda y otros tantos en la leyenda. Ahora la leyenda se lee de más lejos y queda un margen parejo |

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto del trazado 1.2, con el método de LC-00. Verificador de once controles, más lo privado, en verde; prueba aislada con seis fallas sembradas |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Revisión aplicada (`Revision.md`, `Aplicacion.md`): H1 placa de la Retrospective sobre el lazo; H2 leyenda de flecha y eje; H3 disciplinas en una forma propia con llave de esenciales; H4 horas bajo los rombos y 0 h; H5 y H6 anotados en D10 y D1; H7 lo privado sin lista sale ROJO; H8 control de los círculos; H9 banda y leyenda equilibradas. Verde en trece controles; prueba aislada con trece fallas sembradas |
