Método: revisión (carta 040, §3.4) · 2026-12-08 · revisor
Insumos: `LC-00-pantalla.png`, `LC-00.png` (recortes `recortes/rev-01` a `rev-12`), `LC-00.def.json`, `Generadores/`, `insumos/` (inv.), la especificación y el despacho (AJ-8, AJ-9, AJ-10; AJ-5 diferido).

# Revisión de LC-00 (versión 1.0)

## 1. Verificador

`verificar_lc00.py`: **verde** en los ocho controles: 286 formas, 425 renglones, 31 trazos y 171 elementos. Pero pasa en verde con H1, H3 y H4 (ver H13). R2: un verde así no alcanza para dar la lámina por buena.

## 2. Qué se entiende en 30 segundos

Primero se ve el título y las siete ciudades numeradas: son las guías. Después, a la derecha, el método: una pregunta y su artefacto, en dos columnas. Abajo está el caso, como un camino con señales y peajes, y en el centro, el panel con su consola. **No se entiende** que hay rutas de lectura que recorren las ciudades. La caja «Rutas de lectura» se lee como una leyenda y los trazos entre ciudades son tramos cortos o no se ven (H1, H2). El resto se entiende: la lámina cumple el criterio salvo por las rutas.

## 3. Conformidad con el inventario (§2 a §6)

- **§2:** las siete guías están con su nombre, sus unidades y su foco; también los seis marcos en dos familias, el ejemplo común, la U-N8.0 y la N10. Faltan las unidades de los complementos (H5) y los núcleos de las guías 2 a 7 (H9).
- **§3:** AJ-1, AJ-2, AJ-3 y AJ-4 están completos. A AJ-6 le faltan dos piezas (H7). AJ-7 está en el panel, pero no tiene marca en la guía 6 (H8). AJ-5 no se dibuja: correcto.
- **§4:** E1 a E7, I0 a I7, ID-1 a ID-3, PdC-1 a PdC-8 y el material práctico están completos y con los nombres literales. G7 se atribuye E5 y PdC-8 (H6).
- **§5:** el stack está completo.
- **§6:** RL-1 a RL-5, las etapas 0 a 6 y las siete piezas del repo están completas.
- **Despacho:** AJ-9 está en N1 (def. L1108), AJ-8 en N3 (L1167) y AJ-10 en G6, debajo de AJ-4 (L1541). Los tres tienen el texto pedido y su rombo 2.1, y ninguno rehace la composición. Conforme.
- **Lo privado:** se buscaron hosts, organizaciones, productos y servicios de la casa, IP y rutas de máquina en la definición, el SVG y el `LEEME.md`, y no se encontró nada. La IA local figura como «servidor Ollama local». Gemini y Claude son productos públicos y los pidió el despacho.

## 4. Hallazgos

**H1 · P1 · Los tramos RL-2 y RL-3 de G2 a G4, y RL-3 de G4 a G6, no se ven.**
- Evidencia: `recortes/rev-09-g2g4-g4g6.png` y `rev-03`. Definición: C6-2 y C6-3 (L≈3843-3860, x 2700 y 2728) y C8 (L3906).
- El problema: entre las ciudades quedan 42 px (A8 del LEEME), y los puertos de 36 px, a 28 px entre sí, se superponen y tapan el trazo. Queda un «∞» de círculos sin color. La RL-3 («1, 2, 4 y 6») no se puede seguir en la lámina.
- Corrección: abrir los dos pasillos verticales a 120 px o más, tomando alto de las placas de G4 o del párrafo de G2. Otra opción, sin mover las ciudades: puertos de 24 px sin solaparse, colocados en el borde de cada ciudad y no en el hueco, para que el trazo de color quede visible entre ellos.

**H2 · P2 · Las rutas no se leen como recorridos, y en gris RL-1 y RL-3 son iguales.**
- Evidencia: `rev-10-gris-rutas.png` y `rev-03`. Los tramos entre ciudades miden de 30 a 80 px. En tramos tan cortos no se llega a ver el patrón a trazos ni el de trazo y punto. #B03A2E y #2F6DB5 dan casi el mismo gris (luminancia relativa de alrededor de 0,12 y 0,15).
- Corrección: el período del patrón tiene que caber en 40 px (por ejemplo, RL-3 en 14 6 3 6). Agregar una punta de flecha de sentido en cada tramo y la placa RL en los tramos que no la tienen. Aclarar RL-3 lo suficiente para que se distinga en gris, sin bajar de 3:1 contra el fondo.

**H3 · P2 · Las insignias N6 y N9 pisan el título de G3 y de G5.**
- Evidencia: `rev-01-g3-insignias.png`, donde la «l» de «tradicional» toca N6, y `rev-02-g5-insignias.png`, donde la «D» final toca N6. Definición: insignias en G3 (L1572-1587) y en G5 (L1680-1695).
- Corrección: limitar el ancho del título a x1 − 260 px en las ciudades con insignias, o subir las insignias para que queden enteras por encima del borde superior.

**H4 · P2 · La franja roja de los mojones tapa la base de «I0» a «I7».**
- Evidencia: `rev-11-mojones-peajes.png`. En `lc00.py` L530, el rectángulo (y1 − 26 a y1 − 14) se dibuja sobre el texto. Además, el rojo es el de RL-1 y sugiere que la ruta pasa por ahí.
- Corrección: alinear el texto por encima de la franja, o bajar la franja bajo el texto, y usar el gris secundario en vez del rojo.

**H5 · P2 · A los complementos les faltan las unidades.**
- Evidencia: N6 (L1643) y N9 (L1656). El inventario (§2) da 6 y 5. Las guías suman 65 y el título dice «76 unidades»: el lector no puede cerrar la cuenta.
- Corrección: agregar la línea T5 «6 unidades» en N6 y «5 unidades» en N9.

**H6 · P2 · G7 afirma algo que el inventario no dice.**
- Evidencia: el pie (L1816) dice «Escenario E5 · PdC-8 · fuera de las rutas RL-1 a RL-3», y el cartel (L1794) sale de U-N4.8. En el inventario, la captura sin conexión es la U-N4.8 de la guía 1 (inventario-unidades, 5.1.5), y la lámina también la muestra en N4. El inventario no asigna E5 ni PdC-8 a la guía 7. Lo pidió la especificación §3.5, pero la carta manda contra el inventario.
- Corrección: cambiar el pie por «Se relaciona con E5 y PdC-8 (hoy en la U-N4.8 de la guía 1)», o quitar E5 y PdC-8. El cartel puede quedar.

**H7 · P3 · A AJ-6 le faltan «botones» y «asistentes».**
- Evidencia: PAN (L1206 y L1266) y `rev-06-panel.png`. El inventario (§3) lista «menú lateral, barra superior, botones, grillas, ABM, asistentes, filtros, orden y paginado».
- Corrección: cambiar el texto a «Barra superior · filtros · orden · botones» y a «Grilla de tramos · ABM · paginado · asistentes». No mueve nada.

**H8 · P3 · AJ-7 no tiene marca en la guía 6.**
- Evidencia: G6 (L1490). A6 quitó la etiqueta, y ahora AJ-10 ocupa cuatro renglones. AJ-7 es el foco del pedido.
- Corrección: una etiqueta 2.1 de un renglón, «AJ-7 · el asistente, en el panel ←», ganando el lugar con AJ-10 en tres renglones («Cambio de adaptador: servidor Ollama local, Gemini gratuito y Claude por API»).

**H9 · P3 · Las guías 2 a 7 no muestran su núcleo.**
- Evidencia: N5, N7, N11, N12 y N13 no aparecen, aunque la leyenda define «N núcleo» y la lámina usa N1–N4, N6, N8, N9 y N10.
- Corrección: agregar « · N5» (y los demás) a la línea T5 de cada guía.

**H10 · P3 · Hay siglas sin explicar (regla 7).**
- Evidencia: Siglas (L3525). Faltan SDK (G4), REST (Z5), IA (en toda la lámina) y V2 (el panel).
- Corrección: agregar «SDK kit de desarrollo», «REST estilo de API sobre HTTP» e «IA inteligencia artificial», y escribir «versión 2» en lugar de «V2», o explicarla.

**H11 · P3 · En la leyenda, «parador» e «insignia N6/N9» tienen el mismo símbolo.**
- Evidencia: `rev-05-leyenda.png`. Los dos son un rectángulo azul liso.
- Corrección: dibujar la insignia como la placa chica con «N6» adentro, como en la red.

**H12 · P3 · El rótulo tiene 10 px de relleno, y la especificación §3.1 pide 20.**
- Evidencia: ROTULO (L3696), `"pad": 10`. En el SVG, el texto empieza en x 4610 (L846), pegado al borde, como se ve en `rev-05`.
- Corrección: usar `pad` 20. Si no entra en dos renglones, que sean tres.

**H13 · P3 · El verificador es ciego a tres defectos (R2).**
- Evidencia: pasa en verde con H1, H3 y H4. Exime de la superposición a todo lo marcado `sobre` (L255), no mide el tramo visible de una conexión entre puertos y no ve las decoraciones internas (la franja del mojón) sobre el texto.
- Corrección: sumar tres controles:
  - cada elemento `sobre` no toca ningún renglón;
  - cada conexión deja visibles 40 px o más fuera de los puertos;
  - ninguna decoración de una forma cruza la caja de su texto.

**H14 · P3 · Hay dos detalles menores.**
- El poste de los carteles mide 12 px y se lee como un tope. Lo dejó anotado el compositor y se ve en `rev-07`.
- El «2.1» toca los vértices del rombo (`rev-12`).
- Corrección: poste de 30 px o ninguno, y rombo de 150 × 100 px.

## 5. Para el aplicador

El orden sugerido es H1 y H2 primero, porque deciden el criterio de los 30 segundos, y después H3, H4, H5 y H6. De H7 a H12 son cambios de texto o de parámetros. H13 conviene hacerlo antes de volver a verificar, para que el verde valga.
