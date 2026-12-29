# LG-02 · Guía 2 · Pruebas: ¿qué prueba lleva cada capa?

Una sola hoja que muestra de un vistazo la guía 2. En el centro está el corte de la calzada de la guía 1 (sus capas, sus colores, sus rótulos y sus flechas de dependencia), y lo atraviesan cinco **sondas que bajan**, una por tipo de prueba. Cada sonda entra por la capa por donde entra su prueba, y las capas que atraviesa se encienden. A la izquierda está la escalera del criterio (de la historia a la aceptación), a la derecha la pirámide y la leyenda, y abajo la cinta del pipeline. Arriba, en el cartel verde, va la pregunta que abre el recorrido. Es un **borrador para la revisión de quien pidió** (versión 1.1, 2026-12-08). Cada pregunta lleva un círculo numerado con su lugar en el recorrido (columna «#» del Trazado §6).

- **Archivos:** `LG-02.def.json` (la definición, fuente única), `LG-02.svg` (generado), `LG-02.png` (impresión, 4961 × 3508 px: A3 apaisado a 300 ppp), `LG-02-pantalla.png` (2400 px) y `recortes/` (detalles que se miraron al componer).
- **Fuentes:**
  - `CT/OUTPUTs/Bitacoras-Redaccion/Guias/02-Pruebas/Trazado.md` §6: el concepto, con los 19 elementos y su texto exacto, las 13 preguntas con su artefacto y el boceto;
  - `CT/OUTPUTs/Bitacoras-Redaccion/Guias/01-Arquitectura-NET-Clean/Trazado.md` §6: los textos 12 a 17 de la hermana y sus cuatro flechas;
  - `ART` 2.1 §5.2.1: las preguntas identificadoras de N5, cotejadas una por una, y T-N5.1.4 (qué prueba admite cada capa);
  - `LC/LEEME.md`: el método, la paleta y la tipografía.
- **Método:** el de LC-00. La definición va en JSON, un compositor en Python (sólo con la biblioteca estándar) escribe el SVG, el SVG se renderiza a PNG y un verificador lo comprueba. El SVG nunca se edita a mano.
- **Alcance:** la lámina no nombra infraestructura propia, hosts ni servicios privados.

## Zonas

Lienzo de 4961 × 3508 px, fondo `#FAF7F0`, marco a 60 px, DejaVu Sans. La paleta es la de LC-00. Los rectángulos están en px (x0,y0 – x1,y1).

| Zona | Rectángulo | Qué muestra |
| --- | --- | --- |
| Z0 Título | 120,95 – 4840,345 | Insignia «2», «Guías de estudio · Activos viales» y el título (elemento 1) |
| Apertura | 120,360 – 4840,480 | Cartel verde con la pregunta de T-N5.1.1 (elemento 2) |
| Z1 Escalera | 120,510 – 1180,3040 | La bifurcación B/C (18), el escalón 12 en dos cajas («Historia: dado, cuando, entonces» → «Matriz criterio → caso»; B llega a la historia y C a la matriz) y los escalones 13 a 16, cada uno con su pregunta y su artefacto. Flechas finas verdes |
| Z2 Corte | 1240,510 – 4180,3040 | Los cinco cabezales de las sondas (4 a 8) con sus preguntas. Debajo, la persona, la llave punteada de la E2E («la E2E, todas, desde el panel»), la base, la calzada, las capas externas, el núcleo con Application y Domain, el pie 17, la regla (9) con su pregunta y el semáforo (11) |
| Z3 Pirámide | 4240,510 – 4840,3040 | La pirámide con su frase (10) y la leyenda (19), con las flechas, el círculo del recorrido y la pregunta de T-N5.1.2 |
| Cinta | 120,3060 – 4180,3420 | El pipeline (17), «El pipeline: complemento de Entorno», la condición «la parte de CI, opcional condicionada (U-N6.6)» (`ART:L914`) con el riel punteado, y la pregunta de T-N5.8.1 |
| Rótulo | 4240,3060 – 4840,3420 | «LG-02 · borrador para la revisión de quien pidió · 2026-12-08» |

**Las sondas.** Todas tienen el mismo trazo (rojo `rl1`, 16 px) y terminan en una punta dentro de Domain. La única medida es el largo, que dice cuánto de lo real participa:

| Sonda | Entra por | Capas que enciende | Largo (px) |
| --- | --- | --- | --- |
| Unitaria | Domain | Domain | 150 |
| Unitaria con dobles | Application | Application, Domain | 390 |
| Integración en proceso | WebAPI (sin red: empieza en el borde de la capa) | WebAPI, Application, Domain | 800 |
| PostGIS real | la base, fuera del corte, sobre Infrastructure | Infrastructure, Application, Domain | 880 |
| E2E (punteada, opcional, cabezal punteado) | la persona, sobre el Panel, por encima de la llave | Panel, Application y Domain atravesadas; WebAPI e Infrastructure, bajo la llave | 1085 |

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg02.py                     # LG-02.def.json -> LG-02.svg
python3 Generadores/verificar_lg02.py           # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-02.svg --export-type=png --export-filename=LG-02.png --export-width=4961
timeout 60 taskset -c 23 inkscape LG-02.svg --export-type=png --export-filename=LG-02-pantalla.png --export-width=2400
```

- Toda corrección va en `LG-02.def.json`. Los tipos, las pilas, las filas, los rectángulos fijos y las expresiones (`"DOM.y1-20"`) son los de LC-00.
- `lg02.py` conserva el núcleo de `lc00.py`: la tabla de anchos por carácter, la partición de renglones, la colocación y las conexiones. Le suma:
  - las formas de esta lámina: persona, base, calzada, carril B/C, semáforo, pirámide, cinta y los íconos de la leyenda;
  - **la luz:** cada sonda calcula los tramos que atraviesan las capas encendibles (`capas_encendibles`) y los pinta en amarillo debajo del trazo;
  - una punta de flecha roja para las sondas.
  - 1.1: los párrafos con `"marca": n` (círculo numerado de 35 px de radio y sangría francesa de 82 px), el tipo `llave`, el riel punteado de la cinta (`"riel": "punteado"`), los íconos `dep`, `sigue` y `paso` de LG-01 y la punta `flechaVerde`.
- Los renders de la 1.1 tardaron 1,3 s (impresión) y 0,6 s (pantalla), dentro de la condición de 60 s.

## Verificación

`verificar_lg02.py` usa la misma maquetación que dibuja y comprueba trece cosas:

1. **Inventario:** 31 entradas. Son los 19 elementos del concepto con su texto exacto (los textos 12 a 17 de LG-01, uno por capa) y las 14 preguntas de N5: la de apertura y las 13 de la tabla, cada una con su artefacto y en el elemento de su columna «En».
2. **Texto dentro de su caja.**
3. **Superposiciones:** ninguna hermana pisa a otra, y cada hija queda dentro de su madre.
4. **Conexiones:** van a ids que existen y sus extremos tocan esas cajas. Están las 15 que pide el concepto: 4 flechas de dependencia, 5 sondas, 2 de la bifurcación y 4 de la escalera.
5. **Contraste WCAG ≥ 4,5:1**, con la fórmula y la fuente que cita `LC/LEEME.md`.
6. **Ningún texto bajo 46 px.**
7. **Ninguna línea ni luz sobre un texto:** cada trazo se engrosa a su ancho o a su luz, la mayor, más 4 px.
8. **Decoraciones:** el semáforo, la trama del carril y los rodillos no cruzan el texto de su forma.
9. **Sondas:**
   - las capas que la sonda atraviesa en el dibujo son las que declara `enciende`;
   - todas tienen el mismo ancho;
   - el largo crece en el orden unitaria < con dobles < en proceso < PostGIS < E2E;
   - sólo la E2E es punteada.
10. **Dependencias:** Panel, WebAPI e Infrastructure van a Application, y Application va a Domain, todas con punta. Ninguna sale del núcleo.
11. **Recorrido (1.1):** los círculos 1 a 13, uno por número, cada uno en el elemento y en la pregunta de la columna «#» del Trazado §6.
12. **Capas externas (1.1):** ninguna sonda corre en horizontal dentro de una capa externa ni une dos. Las capas que la E2E no atraviesa tienen que estar enteras bajo su llave, y la llave declara cuáles cubre. El cabezal de la sonda opcional va punteado y el de las esenciales, lleno.
13. **Escalera, flechas y cinta (1.1):** B llega a la historia, C a la matriz y la historia sigue a la matriz; las flechas de la escalera son las finas (`sigue`), las de dependencia las gruesas (`dep`), y la cinta lleva el riel punteado.

Lo privado se busca de tres maneras:
- siempre, direcciones IP, rutas de máquina y URL;
- los términos prohibidos por la carta, comparados por huella SHA-256 contra cada palabra, par y terna del texto dibujado (la lista en claro no se escribe en el archivo);
- los términos que se pasen en `LG02_PRIVADOS`.

**Resultado de la versión 1.0: verde** en los diez controles y en lo privado: 63 formas, 125 renglones y 20 trazos.

**Resultado de la versión 1.1: verde** en los trece controles y en lo privado: 69 formas, 154 renglones, 21 trazos y 35 entradas de inventario. La prueba aislada de los controles nuevos está en `Aplicacion.md`: la definición 1.0 y once alteraciones dan rojo.

**Qué no ve el verificador** (R2):
- si la lámina se entiende en 30 segundos: eso se mira en el PNG;
- si los largos son proporcionales a algo medible: sólo verifica el orden, porque «cuánto de lo real participa» no tiene una escala en `ART`.

## Decisiones y apartamientos

| # | Concepto o hermana | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| A1 | LG-01 dibuja Domain más angosto que Application, centrado | Domain va más ancho que Application, que termina en x 3700 | Así la sonda unitaria entra a Domain sin atravesar Application, y la de dobles entra a Application sin atravesar una capa externa. Si la cruzaran, la encenderían, y la lámina diría lo contrario de T-N5.1.4 |
| A2 | «la E2E, todas, desde el panel» | **1.1:** la E2E baja recta por el carril izquierdo del Panel hasta Domain. Encima de las tres capas externas va una llave punteada con el texto del concepto, «la E2E, todas, desde el panel», y un diente sobre cada capa. La persona está por encima de la llave y la base por debajo, así que la E2E sigue siendo la sonda más larga (1085 contra 880). La franja baja reservada (56 px) se quitó | Las capas externas van lado a lado (G1 §6). En la 1.0 un tramo horizontal las unía por dentro y se leía como un conducto que G1 no tiene (revisión H3) |
| A3 | «el largo de la sonda es cuánto de lo real participa» | Lo real que está fuera del corte se dibuja afuera, arriba, como las capas externas: la persona sobre el Panel y la base (un cilindro) sobre Infrastructure. Son íconos sin texto | Sin eso, en proceso y PostGIS medirían lo mismo. La prueba en proceso empieza en el borde de WebAPI («sin red») |
| A4 | El boceto pone los rótulos junto a cada sonda | Los cinco cabezales van en una fila sobre el corte (785 px de alto desde la 1.1, por la sangría de los círculos), y un cable gris fino de 5 px lleva a cada uno al punto donde empieza su sonda. El cable no es parte de la medida | Los rótulos con sus preguntas literales (46 px como mínimo) no entran entre las capas |
| A5 | «las capas que atraviesa se encienden» | Cada tramo de sonda dentro de una capa lleva debajo una luz amarilla (`amarillo`, 64 px) | Así se ve qué capas enciende cada sonda, y el verificador compara lo dibujado con `enciende` |
| A6 | La pregunta n.º 9 (T-N5.6.3) tiene «En: 12, 13» | Va una sola vez, en el escalón 13, con el artefacto entero: «La matriz criterio → caso y los seis puntos de terminado». El 12 lleva sólo su texto | Repetirla recargaba la escalera. La revisión lo aceptó |
| A7 | LG-01: el nombre de la capa en T2 normal | En T3 condensada, con el subtítulo en T5 condensada | Las columnas miden 640 px y reservan el carril de la sonda: a la derecha en WebAPI e Infrastructure, y a la izquierda en el Panel desde la 1.1 (la E2E). Application y Domain reservan el carril izquierdo con una sangría de 60 px. «Infrastructure ·» no entraba en un renglón |
| A8 | — | Títulos de zona: «La escalera del criterio», «El corte de la guía 1, con las sondas de cada prueba», «La pirámide», «Leyenda» y «núcleo». Además, la insignia «2» y la línea «Guías de estudio · Activos viales» | Vienen del boceto y del encabezado de LG-01 y LC-00. No son temas nuevos |
| A9 | El boceto pone «E2E / int. / un.» en la pirámide | Las bandas se rotulan «E2E», «integración» y «unitaria». La banda de arriba es más alta (1,5) | Así «E2E» entra en el vértice |
| A10 | Título | Nivel nuevo **TT = 140 px** | A T0 (200 px) no entra en A3. Los demás niveles son los de LC-00 |
| A11 | El boceto pone la cinta a todo el ancho | La cinta llega a x 4180, y el rótulo ocupa la esquina derecha | La carta pide el rótulo, y abajo a la derecha es donde lo ponen LC-00 y LG-01 |
| A12 | Semáforo «R/V» | Una caja con las luces roja y verde junto a la regla 9, sin pregunta | El semáforo no tiene fila en la tabla de preguntas. Remite a U-N5.2 («vista fallar una vez») |
| A13 | «toma de la lámina de la 1 sus capas, sus colores y sus rótulos» | Panel en `capa1`, WebAPI en `capa2` e Infrastructure en `capa3`, como LC-00 §3.8. El núcleo en `ciudad`, con Application y Domain en blanco y borde de tinta, y el pie 17 en `capa4`, como el borrador de LG-01 del 2026-12-08 | LG-01 se compone en paralelo. Si cambia, hay que volver a alinear la 2 |
| A15 | LG-01 numera su recorrido con círculos | **1.1:** un círculo de tinta con número blanco y aro blanco junto a cada pregunta, con el número de la columna «#» del Trazado §6, y la sangría francesa en sus renglones. En la escalera el orden es 9, 11, 12 y 10, porque la aceptación va al final (Trazado §6) | Revisión H1. Los números no son contenido nuevo |
| A16 | LG-01: el artefacto en una pastilla oscura | Se mantiene la negrita después de «→» | Revisión H8, rechazada en la 1.1: las preguntas van dentro de cabezales de 440 a 700 px, y la pastilla pide su renglón y su relleno. Unificar es una decisión de las hermanas: **para quien pidió** |
| A17 | «·» al final del nombre de cada capa | Se mantiene | Revisión H7: se sigue al aplicador de LG-01, que lo mantuvo para no romper la serie «Nombre ·» |
| A14 | Lo privado en `LC00_PRIVADOS` | Huellas SHA-256 en el verificador, más la variable `LG02_PRIVADOS` | El control corre siempre, sin depender de una variable de entorno, y la lista no queda en claro |

**Para la revisión de quien pidió (1.1):**
- si la llave de la E2E (A2) se lee como «todas, desde el panel»;
- la convención del artefacto entre las hermanas (A16).

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto de G2 §6 y los textos 12 a 17 de G1 §6. El verificador tiene diez controles y lo privado, y da verde |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Aplicación de `Revision.md`: círculos del recorrido (H1), flechas en la leyenda y escalera con la flecha fina (H2), E2E recta con llave (H3), escalón 12 en dos cajas (H4), riel punteado y condición de la cinta (H5), cabezal punteado (H6) y el corte bajado 185 px con la regla achicada (H9). H7 y H8 rechazados. El verificador suma los controles 11 a 13. Detalle en `Aplicacion.md` |
