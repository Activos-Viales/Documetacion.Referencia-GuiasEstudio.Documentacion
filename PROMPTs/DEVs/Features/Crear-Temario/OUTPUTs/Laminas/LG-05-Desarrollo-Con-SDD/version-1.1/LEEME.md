# LG-05 · Guía 5, Desarrollo con SDD: el mapa en dos niveles

Una sola hoja que responde la pregunta con que abre la guía 5: «Si ya sé bajar de un problema a las tareas, ¿qué cambia cuando una porción se construye con SDD?» (T-N8.0.1). Arriba está el nivel de producto de la guía 3, atenuado. Una historia del Sprint Backlog baja como porción, por una flecha azul a trazos, y entra al ciclo por el paso 1. El ciclo ocupa el centro: constitución, Research, Specify, Clarify y Build (plan, tareas, implementar y verificar), cada paso con su pregunta y, por una flecha corta, su artefacto. El recuadro del ciclo lleva el borde azul a trazos de lo SDD, como la caja 5 de LC-00 y la rama SDD de LG-03. Debajo de cada paso se ve qué firma la persona y qué pieza del asistente actúa. Por encima del ciclo pasan las dos vueltas. Es el mapa en dos niveles dibujado (`ART` §5.5.1, EJ-N8.11). Es un **borrador para la revisión de quien pidió** (versión 1.1, 2026-12-08: la 1.0 del compositor con la revisión aplicada; ver `Aplicacion.md`).

- **Archivos:** `LG-05.def.json` (la definición, fuente única), `LG-05.svg` (generado), `LG-05.png` (impresión, 4961 px de ancho: A3 apaisado a 300 ppp), `LG-05-pantalla.png` (2400 px) y `recortes/` (los detalles `comp-*` del compositor, `rev-*` del revisor y `apl-*` de la aplicación). `Revision.md` y `Aplicacion.md` son la revisión y su aplicación.
- **Fuentes:**
  - el concepto de la lámina, `BR/Guias/05-Desarrollo-Con-SDD/Trazado.md` §6 (elementos 1 a 20, tabla de preguntas y boceto);
  - las pastillas de la banda, literales de `BR/Guias/03-Desarrollo-Tradicional/Trazado.md` §6 (tabla, filas 1 a 6 y 9);
  - la tabla «El mapa en dos niveles» de `ART` 2.1 §5.5.1 (columnas «Persona» y «Asistente (pieza)», y los nombres de las fases: Research (investigar), Specify (especificar), Clarify (aclarar)); el artefacto del paso 1, «Notas de una página, con fuente», es el de `ART` L1089 (1.1, H4);
  - de `ART` T-N8.0.1, la frase del encabezado del ciclo: «la spec pasa a ser el artefacto del que se deriva el código y contra el que se lo verifica»;
  - el método, la paleta y la tipografía, de `LC/LEEME.md` y `LC/LC-00.def.json`.
- **Método:** el de LC-00. La definición en JSON, un compositor que escribe el SVG, el render a PNG con Inkscape y un verificador. El SVG nunca se edita a mano.
- **Alcance:** la lámina no nombra infraestructura propia, hosts ni servicios privados.

## Zonas

Lienzo de 4961 × 3508 px, fondo `#FAF7F0`, marco a 50 px, DejaVu Sans. Rectángulos en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra |
| --- | --- | --- |
| Z0 Título (`Z0`) | 120,105 – 4841,470 | Sobretítulo, título (elemento 1) y la pregunta que abre, en cartel verde (elemento 2) |
| Banda de producto (`BANDA`) | 120,500 – 4841,790 | «Nivel de producto (guía 3)», las preguntas de las filas P y S, y las pastillas 1, 2, 3, 4, 5, 6 y 9 de LG-03 en gris, con sus números (elemento 3) |
| Bajada (`BAJADA` y trazo `BAJ`) | placa 1595,800 – 4345,904 | La flecha azul a trazos que sale de «Período (Sprint)», corre a y = 940, baja por x = 300, pasa sobre la vuelta 2 con un puente en (714, 1290) y entra arriba del paso 1; la placa dice el elemento 4 y «sale del Sprint Backlog» |
| El ciclo (`CICLO`) | 120,990 – 4841,2780 | Encabezado «Nivel de porción (guía 5): constitución y cuatro fases»; las dos vueltas con sus rótulos (`V2-ROT` 1114–1184, `V1-ROT` 1238–1308; elementos 17 y 18); los pasos 0 a 3 (`S0`–`S3`, 1380–2100, con la flecha pregunta → artefacto) y «4 · Build» (`BUILD`) con 4a a 4d (elementos 5 a 12); el carril «Persona» (2136–2446) con las pastillas de los pasos 2, 4a y 4d (elementos 13, 15 y 16) y el carril «Asistente» (2476–2760) con la del paso 1 (elemento 14) |
| Nota (`NOTA`) | 120,2830 – 2300,2990 | «Lo que decide la persona no se delega» (elemento 19) |
| Pie (`PIE`) | 120,3030 – 2300,3230 | Las dos partes de la guía, en dos renglones (elemento 20) |
| Leyenda (`LEYENDA`) | 2360,2805 – 4841,3251 | Diez símbolos en dos columnas: cartel verde, número, pastilla negra, flecha vertical, flecha horizontal, vuelta, pastilla gris, persona, asistente y azul a trazos |
| Rótulo (`ROTULO`) | 3100,3275 – 4841,3433 | «LG-05 · borrador para la revisión de quien pidió · 2026-12-08», formato y fuente |

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg05.py                     # LG-05.def.json -> LG-05.svg
python3 Generadores/verificar_lg05.py           # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-05.svg --export-type=png --export-filename=LG-05.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-05.svg --export-type=png --export-filename=LG-05-pantalla.png --export-width=2400
```

- Toda corrección va en `LG-05.def.json`. Los tipos, las disposiciones (`pila`, `fila`, `grilla`, `rect`) y las expresiones sobre rectángulos (`"S4d.cx+80"`) son los de LC-00.
- `lg05.py` es una copia de `LC/Generadores/lc00.py` con cuatro cambios: (1) rutas de LG-05; (2) las `cadenas` admiten `"dir": "h"`, para el ciclo, que se lee de izquierda a derecha; (3) el rectángulo de una zona admite expresiones, para que la placa de la bajada siga a la pastilla 9; (4) formas nuevas: `persona` (ícono de persona), `asistente` (ícono de asistente), `numprod` (el círculo del número en gris) y el óvalo para los números de dos caracteres (4a a 4d). En la 1.1 suma: (5) la expresión `ID.tb`, el pie del último renglón de un nodo, para que la flecha nazca bajo la pregunta; (6) `cruces` en una conexión: un puente del color del fondo que corta el trazo de abajo; (7) flechas del color de su trazo; (8) los íconos de leyenda `sdd`, `eje_h` y `flecha_v`. La tabla de anchos de DejaVu Sans no cambia.
- Los renders tardaron 1,24 s y 0,59 s en la 1.0, y 1,31 s y 0,61 s en la 1.1 (impresión y pantalla), dentro de la condición de 60 s.

## Verificación

`verificar_lg05.py` usa la misma maquetación que dibuja. Es una copia adaptada de `verificar_lc00.py` y comprueba:

1. **Inventario:** 39 entradas. Son los 20 elementos del concepto, las filas P, S, 0 a 4d y las dos vueltas de su tabla, la leyenda y el rótulo. Cada entrada tiene su id y los fragmentos literales que su texto tiene que contener.
2. **Texto dentro de su caja.**
3. **Superposiciones:** entre hermanas y de cada hija con su madre.
4. **Conexiones:** las 20 que pide el concepto (7 del ciclo, 6 de la banda, la bajada, 2 vueltas y 4 ligas), más las 8 flechas pregunta → artefacto de la 1.1, apuntan a ids que existen y tocan sus cajas. Además, cada vuelta y cada liga va del paso que dice al que dice (V1 de 4d a 2; V2 de 4d a 0; desde la 1.1, la bajada de la pastilla 9 al paso 1).
5. **Contraste WCAG ≥ 4,5:1**, con la fórmula de LC-00.
6. **Ningún texto bajo 46 px.**
7. **Ninguna línea sobre un texto.**
8. **`sobre`**, 9. **puertos** y 10. **decoraciones** (los íconos de persona y asistente no cruzan su texto), como en LC-00.
11. **Orden (nuevo):** los pasos y las pastillas de la banda van de izquierda a derecha en el orden del concepto; la banda queda arriba del ciclo; cada pastilla de persona o asistente queda debajo de su paso.
12. **Cruces (1.1):** dos trazos que se cortan en el interior de ambos tienen que tener el puente marcado en `cruces`.

También busca lo privado: direcciones IP, rutas de máquina, URL y los términos de la variable `LG05_PRIVADOS`, separados por comas. Esa lista no se escribe en el archivo porque irá a un repositorio público. Se corrió con los nombres de los hosts, de la IA propia, del producto privado, de la base de conocimientos, «de la casa» y el nombre del sistema del organismo.

**Prueba del verificador (R2 y R4).** ¿Qué lámina mala pasaría el control? Sin el control 11, una lámina con los pasos desordenados pasaba el inventario. Se probaron cinco definiciones dañadas a propósito, en una copia fuera de esta carpeta, y las cinco dieron rojo:

| Daño | Controles en rojo |
| --- | --- |
| pasos 1 y 2 intercambiados | conexiones 1, línea sobre texto 5, orden 2 |
| pastilla 15 recortada a «Lo aprueba» | inventario 1 |
| vuelta 1 llevada a Clarify | conexiones 2 |
| un nombre de host en la nota | privado 1 |
| pregunta de 4c alargada | inventario 1, texto 2 |

En la 1.1 se probaron cuatro daños más, también en una copia:

| Daño (1.1) | Controles en rojo |
| --- | --- |
| bajada sin el puente sobre la vuelta 2 | cruces 1 |
| bajada de vuelta al borde del ciclo (la 1.0) | conexiones 1 |
| sin la flecha pregunta → artefacto del paso 2 | conexiones 1 |
| paso 1 con «Notas de Research, con fuente» | inventario 1 |

Lo que el verificador no ve: si la lámina se entiende en 30 segundos, y si la banda se lee igual que en LG-03 cuando LG-03 cambie. Eso queda para la revisión.

**Resultado de la versión 1.0: verde** en los once controles y en lo privado. Son 116 formas, 114 renglones y 20 trazos.

**Resultado de la versión 1.1: verde** en los doce controles y en lo privado. Son 128 formas, 119 renglones y 28 trazos.

## Decisiones y apartamientos

| # | Concepto (Trazado G5 §6) | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| D1 | Banda con las pastillas 1, 2, 3, 4, 6 y 9 de LG-03; la coordinación marcó que falta «Funcionalidades descubiertas» (cruce L2; la carta 014 deja la decisión al compositor) | **Se suma la pastilla 5, «Funcionalidades descubiertas»**, literal y con su número | En LG-03 el 5 está entre «Épicas» y «Historia con criterios» (T-N7.3.2: cómo sabemos qué necesita cada rol). Sin él, la banda numerada salta de 4 a 6 y el lector que viene de la guía 3 busca el paso que falta. Con él, la banda repite sin cortes los pasos 1 a 6 de LG-03 y sólo salta del 6 al 9: los pasos 7 y 8 (tareas por capa y Product Backlog) son los que la porción reemplaza o no toca. Cuesta una pastilla y entra en el ancho |
| D2 | Banda «con el mismo dibujo que la lámina de la guía 3, atenuada» | Pastillas y números en gris `#5F5F5F` con texto blanco (contraste 6,4:1) sobre un fondo gris claro con borde a trazos. Los ids son los de LG-03 (`P1-A` … `P9-A`) | Atenuada y legible a la vez: el gris claro de LC-00 (`capa3`, `#A8A39A`) da 2,51:1 con texto blanco y no pasa 4,5:1. Los mismos ids facilitan alinear las dos láminas |
| D3 | Filas P y S de la tabla | Van en el renglón de cabecera de la banda: «Producto: ¿Qué problema…? · Sprint: ¿Qué historias entran…? → Sprint Goal y Sprint Backlog» | No son pasos del ciclo. Las letras P y S solas no se entendían; se escribe «Producto» y «Sprint» |
| D4 | «La 5 suma las columnas Persona y Asistente» | Son dos **carriles horizontales** bajo el ciclo. Cada pastilla queda debajo de su paso, unida con una liga punteada | El ciclo se lee de izquierda a derecha, así que lo que en la tabla de `ART` es columna acá es fila. Sólo llevan pastilla los pasos del concepto (elementos 13 a 16). Los carriles quedan vacíos en los demás pasos, y eso también se lee |
| D5 | Pastilla 14, bajo el paso 1 | Va de la columna del paso 1 a la del paso 2 dentro del carril «Asistente» | Con el ancho de una columna partía en cuatro renglones. El carril no tiene nada más en esa franja, y la liga marca el paso 1 |
| D6 | Pasos 0 a 3 «número · pregunta → artefacto» | Cada caja lleva número, nombre, pregunta y artefacto. Los nombres salen de `ART` §5.5.1: «Constitución», «Research (investigar)», «Specify (especificar)», «Clarify (aclarar)»; en Build, «plan», «tareas», «implementar» y «verificar» | El boceto nombra los pasos. V-NOV marcó los nombres en inglés (Trazado §9.4): por eso va la traducción entre paréntesis |
| D7 | Vueltas (elementos 17 y 18) | Las dos salen de 4d y pasan por encima del ciclo, anidadas: «Volver» entra en el paso 2 y «Mejorar el cómo» en el 0. Cada una lleva la pregunta de su fila | El pie pone «las vueltas» en la parte 2, junto con 4d. Por arriba no cruzan los carriles ni las ligas |
| D8 | Encabezado del nivel de porción (no está en los 20 elementos) | «Nivel de porción (guía 5): constitución y cuatro fases · la spec es el artefacto del que se deriva el código y contra el que se lo verifica» | Hace de par con el «Nivel de producto» de la banda y responde la pregunta de entrada. Las dos frases salen de `ART` §5.5.1 (T-N8.0.2 y T-N8.0.1) |
| D9 | Sin leyenda en el concepto | Leyenda de seis símbolos y rótulo, como en LC-00 (diez símbolos desde la 1.1: H3 y H5) | Es la regla de la familia (carta 014, §3.1) |
| D10 | Números 4a a 4d | Óvalo de 92 × 72 px y nombre de la sub-caja en T4 | En el círculo de 72 px, «4a» tocaba el borde |
| D12 | Bajada (elemento 4) | **1.1 (H1).** Entra arriba del paso 1, no del 0: la constitución vale para todo el proyecto. Rodea el paso 0 por la izquierda y pasa sobre la vuelta 2 con un puente marcado | Entrar por la derecha, sobre 4d, hacía leer que la porción empieza por verificar. Cualquier camino desde arriba hasta el paso 1 corta la vuelta 2, que encierra los pasos 1 a 4d: por eso el puente |
| D13 | Marca SDD de la familia | **1.1 (H3).** Borde azul a trazos (`carrilC`, «22 12») en el recuadro del ciclo y la bajada en azul a trazos, como el trazo `sdd` de LG-03; entrada «azul a trazos = SDD (guía 5)» | LC-00 marca la caja 5 y LG-03 la rama SDD así |
| D14 | Gramática pregunta → artefacto | **1.1 (H6).** Flecha corta desde el pie de la pregunta hasta la pastilla; las cajas bajan 100 px y los carriles ganan 30 y 20 | Une cada pregunta con su artefacto, como en LG-03 |
| D15 | Pie (elemento 20) | **1.1.** Dos renglones: el salto reemplaza el «·» del concepto | La leyenda creció a diez símbolos y ocupa el ancho que tenía el pie |
| D11 | Archivo `Lamina-Workflow.png` en la carpeta de la guía (Trazado §6) | La lámina está en `LAM/LG-05-Desarrollo-Con-SDD/` con el nombre `LG-05` | Lo fija la carta 014, §1. Cuando la guía se escriba, se copia a su carpeta |

**Frente a LC-00.** La lámina del conjunto dibuja la guía 5 con seis pasos (nodos `C1`–`C6`). Esta tiene ocho pasos y dos vueltas. Las preguntas de 0, 2, 4a, 4b y 4d no son las mismas que en LC-00. Las de esta lámina son las literales de `ART` §5.5.1. Quien lo decide es la coordinación (Trazado §9.3, cruce 3).

**Frente a la hermana LG-03.** Las dos usan la misma gramática: número en círculo, pregunta, flecha y pastilla negra para el artefacto. **De dónde sale la porción (1.1, H2):** en LG-03 la rama SDD sale de la pastilla 11, «Planning → Sprint Backlog»; acá sale de la 9, porque el concepto fija las pastillas 1, 2, 3, 4, 6 y 9 y no trae la 11. Para que se lea el mismo punto, la placa de la bajada dice «sale del Sprint Backlog». Queda para la coordinación de trazados como cruce: sumar la 11 a la banda o llevar la rama de LG-03 a la 9. La banda repite el texto y la numeración de las pastillas de LG-03 (borrador del 2026-12-08). Si la revisión de LG-03 cambia una pastilla, hay que cambiarla también acá.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto del Trazado G5 §6, con la pastilla 5 sumada (D1). Verificador de once controles, en verde |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Revisión aplicada (H1 a H6, ver `Aplicacion.md`): bajada al paso 1 con puente (D12), «sale del Sprint Backlog», marca azul SDD (D13), artefacto del paso 1 de `ART`, leyenda de diez símbolos, flecha pregunta → artefacto (D14) y pie en dos renglones (D15). Verificador de doce controles, en verde |
