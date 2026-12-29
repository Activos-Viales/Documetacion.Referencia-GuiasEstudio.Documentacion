Método: aplicación de la revisión (carta 014, §3.3), fase 1139
Fecha-hora: 2026-12-08
Quién: aplicador de LG-01

# Aplicación de la revisión de LG-01 (1.0 → 1.1)

| # | Nivel | Decisión | Qué se hizo y por qué |
| --- | --- | --- | --- |
| H1 | P2 | Aplicado | Trazo nuevo `sigue` (6 px, verde `preg`, punta `flechaVerde`) para las flechas entre tarjetas (`R0`–`R7`) y dentro de ellas (cadenas); el estilo `eje` se quita. La leyenda distingue «flecha gruesa = depende de» y «flecha fina = lo que sigue en el recorrido», cada una con su ícono. Ningún texto del concepto cambia. |
| H2 | P2 | Aplicado en parte | Las marcas `E12-M`–`E16-M` usan el círculo de las tarjetas: tinta con número blanco, más un aro blanco de 4 px para que se vea sobre Panel (`capa1`). El ícono `paso` de la leyenda pasa a relleno. **Rechazado lo opcional** (el nombre corto del artefacto junto a cada marca): repite texto del recorrido y amontona la capa; el número basta para unirlas. |
| H3 | P3 | Sin cambio, como pide el hallazgo | Se mantienen los estratos (LG-02 los hereda). Queda como **pregunta para quien pidió** en `LEEME.md` A2: si quiere el «alrededor» literal, es un cambio de rectángulos. |
| H4 | P3 | Aplicado en parte | El rótulo de Panel se corta en «Blazor Interactive Server» / «para el panel» con saltos explícitos (mismas letras: el inventario normaliza los blancos). **Rechazado** mover el «·»: las cinco capas usan la forma «Nombre ·» (A3) y LG-02 copia esos textos tal cual; moverlo sólo en una rompe la serie, y al comienzo del renglón, en T3, se lee como viñeta. |
| H5 | P3 | Aplicado con otro medio | El alto de `REC` no se podía bajar «hasta el de la tarjeta 2»: ya era ese (la pastilla de la 2, de siete renglones, fijaba los 820 px). Se ensanchó la tarjeta 2 (`peso` 1,3): su pastilla baja a cinco renglones y el alto que manda pasa a ser 702 px. `REC` queda en 2080–2810 (730 px, −90) y los 28 px que sobran son el margen bajo la pastilla más alta. El alto ganado va al pie: la leyenda, en dos columnas, ya no parte renglones. |
| H6 | P3 | Aplicado | La placa `E20` pasa a Z2, centrada bajo el paso 4, en dos renglones, unida a la tarjeta por el trazo `enlace` (gris, a trazos, sin punta) `H-K4`. El vínculo tiene ancla: la historia es dato de U-N1.5, cuyo artefacto es EJ-N1.13, el del paso 4 (trazado L287 y L328). No se agrega texto. |

## Lo que cambió en los archivos

- `LG-01.def.json`: versión 1.1, trazos, marcas, Panel, `REC`, Z2 y Z3, leyenda en dos columnas (`LEY-G`, `LEY-4`), siglas y rótulo.
- `Generadores/lg01.py`: punta `flechaVerde`, ícono `sigue` e ícono `paso` relleno.
- `Generadores/verificar_lg01.py`: la conexión `H-K4` entra en las obligatorias; el control 12 compara la marca con el círculo de la tarjeta; control 13 nuevo (recorrido sólo con `sigue` y placa unida al paso 4).
- `LEEME.md`: zonas, método, verificación, A6, A10 y la fila 1.1.
- Regenerados `LG-01.svg`, `LG-01.png` (4961 px, 2,2 s) y `LG-01-pantalla.png` (2400 px, 0,6 s), con la regla 5. Recortes nuevos: `recortes/apl-pie-leyenda.png` y `recortes/apl-panel-marcas.png`.

## Verificación

`python3 Generadores/verificar_lg01.py`: **verde** en los trece controles y en lo privado (84 formas, 110 renglones, 22 trazos, 22 elementos de inventario).

**Prueba aislada de lo nuevo (R2 y R4)**, con definiciones alteradas en memoria:

| Caso | Resultado |
| --- | --- |
| Sin cambios | verde |
| Marca de Panel blanca (la de la 1.0) | rojo: contraste y concepto |
| `R0` con trazo de dependencia | rojo: concepto |
| Flecha interna del paso 3 con otro trazo | rojo: concepto |
| Sin el enlace de las historias | rojo: conexiones y concepto |
| Enlace de las historias al paso 5 | rojo: conexiones y concepto |

**Mirado con Read:** la pantalla y los dos recortes: leyenda de un renglón por ítem, marca 8 visible sobre Panel, placa bajo el paso 4.

**Pendiente:** comparar con LG-02 cuando tenga PNG; si copia el corte, que copie también la marca rellena.
