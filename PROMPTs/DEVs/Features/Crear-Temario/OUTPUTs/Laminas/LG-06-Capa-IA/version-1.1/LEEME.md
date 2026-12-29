# LG-06 · La IA dentro de la aplicación vial — lámina de la guía 6

Es una sola hoja que muestra de un vistazo toda la guía 6. A la izquierda va el recorrido: las diez preguntas, de «¿Hace falta un modelo?» a «¿Qué cambió en la aplicación?», cada una con su artefacto y su unidad. A la derecha va el dibujo. Parte de la LD-01 (las ocho zonas de la arquitectura conversacional y su turno) y la monta sobre la aplicación de la guía 1 en capas. En el centro, el **puerto propio en Application** queda entre Domain y los tres adaptadores, y la flecha de dependencia apunta hacia adentro. Alrededor va el turno: inspector → consola → anillos → caso de uso o redacción → respuesta con rótulo de origen. Cada parte del dibujo lleva en un círculo el número de la pregunta que responde. Es un **borrador para la revisión de quien pidió** (versión 1.1, 2026-12-08: la 1.0 con la revisión aplicada, ver `Revision.md` y `Aplicacion.md`).

- **Archivos:**
  - `LG-06.def.json`: la definición, fuente única.
  - `LG-06.svg`: generado.
  - `LG-06.png`: impresión, 4961 px de ancho (A3 apaisado a 300 ppp).
  - `LG-06-pantalla.png`: 2400 px.
  - `recortes/`: los detalles que se miraron al componer (`comp-*`), al revisar (`rev-*`) y al aplicar (`apl-*`).
- **Fuentes:**
  - el concepto de la lámina: `BR/Guias/06-Capa-IA/Trazado.md` §6, con sus 18 elementos de texto exacto y el boceto;
  - la LD-01: `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Laminas/`, `LEEME.md` y `.def.json` (los nombres de las ocho zonas, Z1 a Z8, y el turno);
  - `ART` 2.1 §5.6.1, que da las unidades U-N12.1 a U-N12.9 y los temas citados abajo;
  - LC-00 1.1 (`LC/LEEME.md`): el método, la paleta, la tipografía y los tipos.
- **Método:** el de LC-00. La definición va en JSON, el compositor escribe el SVG con la biblioteca estándar de Python, el SVG se renderiza a PNG con Inkscape y lo revisa un verificador. El SVG nunca se edita a mano.
- **Alcance:** la lámina no nombra infraestructura propia, hosts ni servicios privados. La IA local figura como «servidor Ollama local». Los datos de los ejemplos son inventados (E18).

## Zonas

El lienzo mide 4961 × 3508 px (A3 apaisado a 300 ppp), con fondo `#FAF7F0` y DejaVu Sans. Los rectángulos van en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra |
| --- | --- | --- |
| Z0 Título | 110,100 – 4851,470 | E1, el subtítulo (qué toma de la LD-01 y qué le suma) y «Cómo se lee» |
| ZR El recorrido | 110,500 – 1700,3230 | Las diez preguntas con su artefacto y su unidad (E3, E4, E5, E7, E9, E11, E12, E14, E15 y E17). La 1, en cartel verde, con su salida «No: …» en una caja a trazos |
| ZU · Z1 Usuario | 1840,500 – 2380,880 | E2, el inspector |
| ZI · Z2 Interfaz conversacional | 2470,500 – 3330,880 | ④ la consola del panel V2 (Presentation) y su tabla de estados |
| ZO · Z3 Orquestador del turno | 3420,500 – 4851,880 | ③ los anillos y E6 «El código elige; el modelo redacta» |
| CAP · La aplicación de la guía 1, en capas | 1840,940 – 4851,2190 | Domain; Application con Z4 Mecanismos (⑦ el caso de uso como herramienta, E13 y la redacción) y ② el **puerto**; Infrastructure / AI con Z7 Proveedores de IA (⑤ `IChatClient`, E10 y el rótulo de la llamada en ejecución) |
| ZRES · Z6 Respuesta | 1840,2240 – 2700,2600 | E8, el rótulo de origen, en dos renglones |
| ZDAT · Z5 Datos y conocimiento | 2760,2240 – 4851,2600 | ⑥ lo que sabe el modelo y «Una cifra va por un caso de uso, nunca por parecido» (`ART:L1187`) |
| ZGOB · Z8 Gobierno transversal | 1840,2660 – 4851,2990 | ⑧ la batería, ⑨ la ficha de riesgo y el ADR, E16 la telemetría y ⑩ la tabla de delta |
| PIE · LEY · ROT | 110,3020 – 4851,3420 | E18 en una franja (110,3270 – 1700,3420), la leyenda con las siglas y el rótulo |

**Trazos.** Son diez:
- **El turno**, en línea continua fina con punta: TA1 a TA5, del inspector a la consola, a los anillos, a los mecanismos, a la respuesta y de vuelta al inspector.
- **La redacción por el puerto:** TR, y **la llamada en ejecución**, TL, del puerto a Z7 Proveedores de IA.
- **La dependencia**, en línea gruesa: D1 (Infrastructure / AI → puerto) y D2 (Application → Domain).
- **Lo que sabe el modelo**, a trazos: K1, de Z5 a Z4 Mecanismos (el caso de uso o la redacción), por el canal entre TA4 y el puerto, sin cruzar otro trazo.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg06.py                     # LG-06.def.json -> LG-06.svg
LG06_PRIVADOS='<términos privados, separados por comas>' python3 Generadores/verificar_lg06.py   # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-06.svg --export-type=png --export-filename=LG-06.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-06.svg --export-type=png --export-filename=LG-06-pantalla.png --export-width=2400
```

- Toda corrección va en `LG-06.def.json`. Los tipos, la paleta, la tabla de anchos y la maquetación (`pila`, `fila`, `rect` y expresiones como `"COD.x0+40"`) son los de LC-00.
- `lg06.py` es una copia de `lc00.py` con tres cambios:
  - el tipo `parte` (y `puerto`, su variante oscura): una caja con el número de la pregunta en un círculo, como las partes numeradas de la LD-01;
  - los íconos de leyenda `zonald` y de los trazos `turno`, `dep` y `consulta`;
  - las rutas de entrada y de salida.
- Los renders tardaron 1,7 s (impresión) y 1,3 s (pantalla) en la 1.0, y 1,3 s y 0,7 s en la 1.1, dentro de los 60 s de la regla 5.

## Verificación

`verificar_lg06.py` es una copia adaptada de `verificar_lc00.py` y usa la misma maquetación que dibuja. Comprueba:

1. **El inventario:** 46 elementos, cada uno con su id y los fragmentos de texto que tiene que contener. Son:
   - los 18 elementos del concepto con su **texto exacto**. E8 y E10 van por fragmentos, porque el dibujo los parte en cajas (A3);
   - las ocho zonas de la LD-01;
   - las tres capas y el puerto;
   - la leyenda, las siglas (con «k de M») y el rótulo;
   - el rótulo de la llamada en ejecución (LLAM).
2. **El texto dentro de su caja.**
3. **Las superposiciones:** entre hermanas, y cada hija dentro de su madre.
4. **Las conexiones:** las diez, a ids que existen y con los extremos tocando las cajas.
5. **El contraste** WCAG de 4,5:1 o más.
6. **El tamaño:** ningún texto bajo 46 px (11 pt a 300 ppp).
7. **Ninguna línea sobre un texto.**
8. **Lo marcado `sobre`:** no toca renglones ajenos.
9. **Los puertos:** este control no se usa en esta lámina.
10. **Las decoraciones:** el círculo del número no cruza el texto de su caja.
11. **Los números** (nuevo): cada parte del dibujo lleva el número de su pregunta del recorrido. Son 19 círculos.

Además busca lo privado. Siempre busca direcciones IP, rutas de máquina y URL. Los términos privados le llegan en `LG06_PRIVADOS`: esa lista no se escribe en el archivo, porque la lámina irá a un repositorio público.

**Resultado de la versión 1.0: verde** en los once controles y en lo privado (con la lista de términos privados de la casa en la variable). Son 103 formas, 138 renglones, 9 trazos y 45 elementos de inventario.

**Resultado de la versión 1.1: verde** en los once controles y en lo privado. Son 104 formas, 133 renglones, 10 trazos y 46 elementos de inventario.

**Qué modelo malo pasaría este verificador (R2).** Una lámina con todos los textos y sin el turno no lo pasa, porque exige las nueve conexiones con sus extremos. Una con los números mal puestos tampoco, por el control 11. En cambio, una lámina con todo en su lugar y **mal leída** sí lo pasaría: el verificador no juzga si el puerto «se ve primero» ni si la pregunta 1 se entiende en 30 segundos. Eso queda para la revisión, mirando el PNG. Tampoco juzga hacia dónde va un trazo: la 1.0 pasó en verde con K1 apuntando al puerto, y fue la revisión (H1) la que lo encontró.

## Decisiones y apartamientos

| # | Concepto o boceto | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A1 | Boceto: «(2) Inspector» en la fila del título | El inspector va en Z1 Usuario, primera parada del turno | Así el turno empieza donde empieza la LD-01 y da la vuelta entera |
| A2 | Boceto: cada pregunta en su lugar del dibujo | Las diez preguntas, con su texto exacto, van en una columna (el recorrido). En el dibujo va sólo su número en círculo, sobre la parte que responde | El recorrido se lee de corrido de la 1 a la 10 y el dibujo queda despejado. Es la forma de la LD-01: partes numeradas y preguntas aparte |
| A3 | E8 y E10, un texto cada uno | E8 en dos rótulos («Respuesta fija» y «Redactado con IA: verificá»). E10 en tres adaptadores y «por configuración» | Es el dibujo de lo que dicen. El verificador los busca por fragmentos |
| A4 | E3, «· No: una pantalla o una función sin modelo» | La salida «No:» va en una caja a trazos, debajo del cartel de la pregunta 1, con «Sí: sigue la 2» | Es la rama «no» del concepto. La caja a trazos marca la salida |
| A5 | La pregunta 1 en el dibujo | No tiene parte numerada | Es la decisión previa: si la respuesta es no, no hay capa de IA que dibujar |
| A6 | La LD-01, con sus ocho zonas en bandas | Las zonas conservan su nombre y su número (Z1 a Z8), pero se ubican sobre las capas: Z4 dentro de Application, Z7 dentro de Infrastructure / AI y Z5 y Z6 debajo del marco | El concepto pone el puerto al centro y el turno alrededor. Con bandas, el puerto no quedaba al centro |
| A7 | Capas: Domain, Application e Infrastructure/AI | Las tres del boceto. La consola lleva «(Presentation)» | `ART:L1161` (U-N12.1) ubica cada pieza «en Domain, Application, Infrastructure/AI o Presentation» |
| A8 | — | Textos que no son literales del concepto, con su fuente: «Domain · lo que es verdad del tramo» (`ART:L633`); «la llamada al modelo vive detrás de él» (Trazado §1: «lo ubica detrás de un puerto propio»); «Redacción: el modelo redacta sobre lo que eligió el código» (`ART:L1181`); «rótulo de origen en cada respuesta» (`ART:L1202`); el texto de la dependencia, «Cómo se lee» y las siglas (lectura de la lámina) | Hacen falta para leer el dibujo. No suman temas ni cifras |
| A9 | — | K1 (a trazos): lo que sabe el modelo (Z5) entra a Z4 Mecanismos, no al puerto (1.1, H1) | U-N12.4 elige el escalón (`ART:L1165`), y el primero es «Una cifra va por un caso de uso, nunca por parecido» (`ART:L1187`). En la 1.0 iba al puerto, y la revisión no lo confirmó |
| A10 | Niveles de LC-00 (A2 a 300 ppp) | T0 120, T1 75, T2 62, T3 54, T4 50 y T5 46 px | Es A3: el mínimo de 46 px (11 pt) no cambia; los títulos bajan |
| A11 | Las hermanas | La LD-01 es la base. No se comparte el dibujo de capas de la LG-01 ni el vocabulario de la LG-04 | Trazado §6 y §9, punto 5: es una propuesta para V-COO, no un pedido (Coordinación, L3) |
| A12 | — | En la 1.1 queda aire en Domain, que lleva su sola línea, y en Z5 | Las columnas se fijaron para que el puerto quede centrado. El hueco de Z7 lo ocupa el rótulo de la llamada, y E18 pasó a una franja (H8) |
| A13 | — | La flecha fina TL, del puerto a Z7, con «en ejecución, la llamada sale del puerto por el adaptador». En la leyenda, «el turno, en ejecución» y «dependencia al compilar, hacia adentro» (1.1, H2 y H3) | Separa la llamada de la dependencia, que es lo que enseña U-N12.1 (T-N12.1.2: «el modelo, detrás de un adaptador», `ART:L1176`). La explicación de la flecha gruesa salió de Domain |

**Lo que puede cambiar la lámina** (Trazado §9): si el piloto adopta PP-4 (E8, el escenario conversacional), cambian la cabecera de U-N12.8 y esta lámina.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta `EXP2/evidencia/014`, §3.1) | Primera composición desde el concepto del Trazado de la guía 6, §6, sobre la LD-01 y con el método de LC-00. Verificador de once controles, en verde |
| 1.1 | 2026-12-08 | aplicador (carta `EXP2/evidencia/014`, §3.3) | Aplicación de la revisión (`Revision.md`), con H1 a H8 aplicados (ver `Aplicacion.md`). K1 va a Z4 y se suma TL, la llamada en ejecución. Z5 y Z6 cambian de ancho y el puerto se angosta a 880 px. La leyenda separa el turno de la dependencia y las siglas suman «k de M». E18 queda en una franja. Verificador de once controles, en verde |
