Método: revisión de lámina (carta 014, §3.2), fase 1139
Fecha-hora: 2026-12-08
Quién: revisor de LG-01

# Revisión de LG-01 · Guía 1 · Arquitectura .NET Clean (versión 1.0)

**Qué se miró.** `LG-01-pantalla.png` entero; recortes del de impresión en `recortes/rev-paso2-paso3.png`, `recortes/rev-panel.png` y `recortes/rev-pie-leyenda.png` (magick, regla 5); `LG-01.def.json`; `LEEME.md` (A1 a A10); el concepto, `BR/Guias/01-Arquitectura-NET-Clean/Trazado.md` §6 (L347–L403); `Aplicacion-Cruces.md` L20 (L1); y `LC/LC-00-pantalla.png` para la familia. La hermana LG-02 no tiene todavía PNG (sólo `Generadores/lg02.py`): no se pudo comparar.

**Verificador.** `python3 Generadores/verificar_lg01.py`: 12 controles en verde (inventario, texto, superposición, conexiones, contraste, tamaño, línea sobre texto, sobre sin texto, puertos, decoraciones, concepto, privado).

**Lo que está bien.** Los 20 textos del concepto están, letra por letra; las cuatro flechas obligatorias van hacia el núcleo y ninguna sale (`def` L1640–L1700); Application no queda sobre Infrastructure; nada privado; ninguna afirmación fuera del concepto, de LC-00 o de `ART`; el rótulo es el de la carta. **Familia:** misma paleta, DejaVu Sans, suprarrótulo, insignia numerada y cartel verde de LC-00, y los grises de Panel, WebAPI e Infrastructure son los de «El stack, en corte» de LC-00. **30 segundos:** la pregunta se lee primero y el corte muestra de un golpe que todo depende del núcleo; lo que cuesta es el «dónde va cada pieza» (H2).

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Dirección de la corrección |
| --- | --- | --- | --- | --- |
| H1 | P2 | La leyenda dice «flecha = depende de», pero el recorrido usa flechas (estilo `eje`) entre tarjetas y dentro de cada tarjeta, con la misma tinta y una punta parecida. Leída con la leyenda, «0 → 1» dice «el paso 0 depende del 1», justo en la lámina cuyo tema son las flechas de dependencia. | `def` L1483 («flecha = depende de»), L1706 (`R0`, estilo `eje`); pantalla, fila del recorrido | Distinguir los dos signos: en la leyenda, «flecha gruesa = depende de» y «flecha fina = paso siguiente», con su icono; o dar a las flechas del recorrido el color del eje o un trazo claramente más fino. No cambia ningún texto del concepto. |
| H2 | P2 | La respuesta a «¿dónde va cada pieza?» depende de unir círculos pequeños de las capas (3, 4, 6, 7, 8) con las tarjetas de abajo. En las capas el círculo es blanco con borde; en el recorrido, negro relleno. Los dos signos no se ven como el mismo, y el ojo tiene que bajar y volver para saber qué pieza va en cada capa. | `def` L581 (`marca`: fill blanco) contra L1078 (`K0-N`, `num`); pantalla, capas y tarjetas | Usar el mismo círculo (negro, número blanco) en las capas y en las tarjetas, y alinear el icono de la leyenda (L1508). Opcional: junto a cada marca, el nombre corto del artefacto que ya está en el concepto («la entidad `Tramo`», «la migración»…), sin texto nuevo. |
| H3 | P3 | El concepto pide las capas externas «alrededor, no apiladas encima ni debajo»; el boceto y la coordinación (L1: «núcleo abajo») las ponen en fila sobre el núcleo. La lámina sigue al boceto y lo declara (A2). | Trazado L367; `Aplicacion-Cruces.md` L20; `LEEME.md` A2 | Sin cambio en la definición: se mantiene la de estratos, porque LG-02 la hereda (sondas que bajan). Que la nota de A2 quede visible para quien pidió, como pregunta de la revisión. |
| H4 | P3 | En Panel, el rótulo corta mal: «Blazor Interactive Server para el» / «panel», con una palabra huérfana; y en las tres capas el «·» queda colgado al final del renglón del nombre («Panel ·»). | `recortes/rev-panel.png`; `def` L715–L734 (`E16`) | Cortar el rótulo en «Blazor Interactive Server» / «para el panel» (salto explícito en el texto, sin cambiar letras), o ensanchar Panel a costa de Infrastructure, que entra en un renglón. El «·» puede pasar al comienzo del segundo renglón o quedar; decide el aplicador con el inventario. |
| H5 | P3 | Las tarjetas del recorrido tienen mucho blanco abajo (cerca del 40 % en las tarjetas 0, 1, 3, 4 y 5); sólo la 2 se llena, y su pastilla queda a unos 20 px del borde. | `recortes/rev-paso2-paso3.png`; `def` L1060 (`REC`, 2080–2900) | Bajar el alto del grupo `REC` hasta el de la tarjeta 2 más su margen, y dar el alto ganado al corte o al pie (la leyenda hoy parte «paso del / recorrido» en dos renglones). |
| H6 | P3 | La placa de las historias (texto 20) queda sola en el pie, sin relación visible con el recorrido; un lector nuevo no sabe a qué «historias» se refiere. | `def` L1452; pantalla, pie | Acercarla al paso 4 (el caso de uso), bajo su tarjeta. Sin texto nuevo. |

**Sin hallazgos** en lo privado ni en las afirmaciones frente a `ART`: los rótulos de capa son los de LC-00 §3.8, y los pasos y artefactos son los del concepto.

**Pendiente para después de LG-02:** comparar las dos hermanas lado a lado (textos 12 a 17, flechas `D-PAN`, `D-API`, `D-INF` y `D-APP`) cuando LG-02 tenga PNG.
