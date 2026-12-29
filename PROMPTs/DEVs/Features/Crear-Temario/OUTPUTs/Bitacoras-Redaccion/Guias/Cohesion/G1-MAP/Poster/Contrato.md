# LG-01E · Contrato del pedido (pieza `Laminas-Poster-Con-Metafora` §5.1)

Jue 2026-12-17 01:04 (-03). Presidencia de la mesa del póster, decisión D62 (`Cohesion/Decisiones-Presidencia.md`). Parámetros según `K-LAM/Tool-Prompt-Pedir-Lamina-O-Poster.md` §2. Lo publicado se leyó de `origin/main` (commit `02be85b`).

```text
Tema: Mapeos de EF Core. La tabla de consulta rápida del anexo de la guía 1
      (Guias/01-Arquitectura-NET-Clean/Anexo-Mapeos-EF-Core.md, 98 líneas: «Qué es», «Cómo se lee», la tabla
      de 13 filas, 5 notas y el ejemplo), con sus temas dueños y el ejemplo EJ-N2.15. Id: LG-01E, «Mapeos de
      EF Core», lámina de extensión de la guía 1, como la LG-05E y la LG-06E. Para buscar, no para enseñar:
      cada caso remite a su tema dueño, como el anexo.
Pedido literal: «un poster sobre mapeos en EF, que sirva de consulta rapida visual, que la mesa trabaje»
      (quien pidió, mar 15/12/2026 13:12).
Quién lee: el del anexo, «Para quién»: quien ya leyó los temas de la parte 2 y, al configurar una entidad del
      caso (un tramo, un bacheo, un valor de catálogo), quiere la forma corta sin volver a leer el tema; y quien
      revisa la configuración de otro y quiere saber qué tiene que aparecer en la base. Un desarrollador .NET
      del caso vial: conoce de memoria el tramo, la progresiva, el bacheo, los catálogos, PostgreSQL y que QGIS
      lee la base directo. Lo mira de pie en la pared o con zoom en la pantalla, con una necesidad concreta.
Formato: una salida. Póster A2 apaisado, 7016 × 4961 px a 300 ppp; PNG de impresión de 7016 px y de pantalla
      de 2400 px de ancho (2400 × 1697). Sin proyección (D62: es de consulta).
Inventario: Carta.md §1, armado: §1.1 los 13 casos (caso, ejemplo vial, línea de configuración literal, lo
      que queda en la base con su «Lxxx», dueño; 9 temas dueños), §1.2 las 4 búsquedas por necesidad y las 2
      entradas, §1.3 los códigos 23505 y 23503, §1.4 las 5 notas (4 cambian filas), §1.5 lo que no es un mapeo
      (fila 13) y lo que el filtro no deja en la base (fila 12), §1.6 el marco (7 piezas), §1.7 el ejemplo,
      §1.8 lo que queda fuera. Cotejado con los temas dueños (parte 2: T-N2.1.1, T-N2.1.4, T-N2.2.3, T-N2.4.2,
      T-N2.5.2, T-N2.7.3, T-N2.7.4 y T-N2.7.5; parte 3: T-N3.1.5) y con SALIDA.md y src/ de EJ-N2.15. Manda
      el tema dueño y la salida; cada diferencia, anotada (Carta.md §1.9, Δ1 a Δ10).
Referencias de quien pide: ninguna imagen. El tercer ángulo sale de la forma propia del contenido: la tabla
      del anexo con su «Cómo se lee». Familia: la LG-01 (pizarra de la guía 1) y la LG-05E como antecedente
      de extensión (Carta.md §2).
Restricciones: publicación pública; nada privado en lo que se dibuja ni en la definición y el generador que se
      publican; lista de términos privados fuera del archivo (variable LG01E_PRIVADOS, armada en memoria desde
      el bloque V2 del despacho 1163, como verificar_todas.py); nombres de clases, tablas y datos ILUSTRATIVOS;
      SRID 4326 ILUSTRATIVO; ninguna cifra fuera de las del inventario; dibujo por código (definición JSON →
      generador con la biblioteca estándar → verificador → Inkscape 1.4 con tope de 60 s), sin imágenes
      externas ni SVG editado a mano; DejaVu Sans, Condensed y Mono; sin contenedores; nadie escribe en el
      repositorio de las guías (la instalación es de otra fase).
Criterios extra del jurado: «Consulta en 10 segundos». Mide si quien tiene una necesidad concreta («que la base
      rechace un repetido», «guardar un enum como texto», «herencia sin tabla base», «que no se vean los dados
      de baja») encuentra en 10 segundos el caso, la línea de configuración y lo que queda en la base. Vale 5
      si se busca por la necesidad y por el caso vial; vale 2 si sólo se encuentra sabiendo el nombre del
      mapeo. Lo pasa un concepto malo con un índice de necesidades grande que lleva a casos sin su línea literal
      o sin lo que queda en la base, o que inventa una necesidad para las filas 1 y 3: se lee junto con la
      cobertura (criterio 1) y con Δ8. (Carta.md §4, criterio 9.)
Destino: G1-MAP/Poster/ (esta carpeta): Conceptos/, Veredicto.md, LG-01E/, Revision.md, Aplicacion.md.
Aceptación: están §1.1 a §1.7 con sus cuentas; las líneas y lo que queda en la base, literales con su «Lxxx»;
      cada caso con su dueño; las filas 12 y 13 fuera de la base; las cuatro necesidades llegan a sus filas en
      10 s (prueba del compositor y del revisor); pasa el verificador, con rojo plantado y rojo con la lista
      vacía; nada privado; y los criterios de la pieza, §6.
```

## Lo que se comprobó antes de despachar

| Qué | Cómo | Resultado |
| --- | --- | --- |
| Los cuatro parámetros obligatorios (`Tool-Prompt` §2) | Lectura del pedido y de D62 | `tema`, `quien_lee`, `inventario` y `destino` están |
| Las 13 filas contra la salida | Abrí las 38 «Lxxx» que cita el anexo en `SALIDA.md` de `origin/main` | Las 38 dicen lo que el anexo afirma (Carta.md §1.1, última columna) |
| Las líneas de configuración contra lo compilado | `git archive` de `src/` de EJ-N2.15 al scratchpad; `Filas/Fila01` a `Fila13` | 9 coinciden letra por letra (algunas partidas en renglones); 4 están abreviadas en el anexo (filas 4, 5, 11 y 13): Δ2, Δ3, Δ5 y la nota de la fila 13 en Carta.md §1.1 |
| Las filas contra sus temas dueños | Lectura dirigida de `P2` (T-N2.7.3, T-N2.7.4, T-N2.1.1, T-N2.1.4, T-N2.2.3, T-N2.4.2, T-N2.5.2, T-N2.7.5) y del ancla T-N3.1.5 | Ninguna contradicción de hecho; cuatro matices que el póster tiene que respetar: la cascada no es la regla del caso (Δ1), el dueño de la fila 4 no muestra `ComplexProperty` (Δ2), T-N2.1.4 no trae clave compuesta (Δ4), la fila 10 es el contraste del caso (Δ6) |
| Que el lienzo A2 se renderice y se recorte | SVG de prueba de 7016 × 4961 con texto de 46 px; Inkscape 1.4 con `timeout 60 taskset -c 21`; recorte con PIL, mirado | 7016 × 4961 en 1,84 s; 2400 × 1697 en 0,41 s; el recorte se lee |
| El ancho de las líneas de código | Avance de DejaVu Sans Mono leído de `hmtx`: 0,602 em | A 46 px, la fila 2 mide 2382 px y la 1, 2077 (Carta.md §1.1, «Medida para el jurado») |
| La familia | LG-01: `LEEME.md` y recortes del PNG de pantalla (cabecera, estratos, pasos 15 a 18), mirados; LG-05E: `LEEME.md` | Rasgos en Carta.md §2. El PNG de la LG-01 mide 2400 × 24970, no 24.484 como dice su `LEEME` (Δ10) |
| La carpeta de destino | `ls` antes de escribir | No existía: la creé; no hay archivos ajenos que respaldar |

## Lecciones de la LG-06E aplicadas

Fuentes: `G6-EMB/Poster/Revision.md` (H1-H9), `G6-EMB/Poster/Aplicacion.md`, `LG-06E-Embeddings/LEEME.md` (apartamientos A1-A18) y D64.

- **H1 · el encuentro se leía en el texto, no en el dibujo:** la relación central de esta lámina (necesidad → caso → línea → lo que queda en la base) se dibuja con un trazo o una contigüidad visible, no sólo con un rótulo; el criterio 9 lo pide y el verificador lo controla (Carta.md §4 y §7).
- **H2 · una fórmula colgada de una caja que no la hace:** la posición afirma; la fila 13 no cuelga de la base ni de los mapeos, y el filtro de la fila 12 no va dentro de la base (Carta.md §1.5, control del compositor).
- **H2 · una placa a trazos que no estaba en la leyenda:** toda forma, borde o trazo con significado entra en la leyenda; el verificador compara las decoraciones con la leyenda (regla 7).
- **H3 · «en un almacén» sin su condición:** lo condicional conserva su condición: «Con EF Core 10», «Alternativa: el caso guarda el código», «ILUSTRATIVO», «(y la 7, donde no puede)» (Carta.md §1.4, Δ6).
- **H4 · «brazo», palabra que el capítulo no usa:** vocabulario del anexo y del dueño; ninguna palabra técnica nueva ni definida en el póster (M7, regla 2).
- **H6 y A17 · aire mal repartido que ya no se pudo mover:** se mide el texto completo de cada caja antes de fijar los bordes, y la especificación lo trae entero (Carta.md §7, jurado).
- **H7 · una cita sin «»:** lo literal va entre «» o en código, y lo que no es literal dice «adaptado» (regla 2).
- **H8 · un verificador en verde con un control que no corrió:** el verificador dice qué controles no corrieron (regla 7).
- **H9 · una enumeración incompleta:** las enumeraciones se leen de la fuente y van enteras: las 13 filas, las cuatro necesidades con todas sus filas, los dos códigos (Carta.md §1.2 y §1.3).
- **A1 y A3 · rectángulos cortos con la letra mínima:** las medidas de ancho ya están tomadas (0,602 em; 2382 px la línea más larga) y el alto natural lo mide el compositor antes de fijar (§2.5 de la pieza).
- **A10 · un texto de color en 4,33:1:** todo texto de color se mide contra su fondo (≥ 4,5:1), también los de la metáfora (criterio 3).
- **A12 · una placa sin borde que no se distinguía del fondo:** las placas sobre fondos parecidos llevan borde, y la diferencia de gris se mide en el PNG (criterio 3).
- **A16 · anchos de carácter sin medir:** se miden de las fuentes (`hmtx`), como se hizo aquí para la Mono.
- **D64 · el póster costó 2,1 veces lo tasado:** cada rol trae su tope en el despacho e informa parcial al 70 % (regla 10); y aquí hay una sola salida, no tres.
