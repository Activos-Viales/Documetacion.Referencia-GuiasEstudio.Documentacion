Método: aplicación de la revisión (carta 014, §3.3), fase 1139
Fecha-hora: 2026-12-08
Quién: aplicador de LG-02

# Aplicación de la revisión de LG-02 (1.0 → 1.1)

| # | Nivel | Decisión | Qué se hizo y por qué |
| --- | --- | --- | --- |
| H1 | P1 | Aplicado | Círculo de tinta con número blanco y aro blanco (el de LG-01) junto a cada pregunta, del 1 al 13, según la columna «#» del Trazado §6. Los renglones de la pregunta llevan sangría francesa. En la leyenda, «círculo = paso del recorrido». |
| H2 | P2 | Aplicado y extendido | Leyenda: «flecha gruesa = depende de» (texto de LG-01). Las flechas de la escalera pasan a la fina verde de LG-01, con «flecha fina = lo que sigue en la escalera». Si no, las flechas negras de la escalera se leerían como dependencias. |
| H3 | P2 | Aplicado | La E2E baja recta por el carril izquierdo del Panel hasta Domain. Una llave punteada sobre las tres capas externas lleva el texto literal del concepto, «la E2E, todas, desde el panel». La persona queda arriba de la llave y la base abajo, así que la E2E sigue siendo la más larga: 1085 contra 880. Su punta queda a 1195 px de la más cercana (PROC). |
| H4 | P2 | Aplicado | El escalón 12 se divide en «Historia: dado, cuando, entonces» → «Matriz criterio → caso». B llega a la historia y C a la matriz (`ART:L943`). El texto del elemento 12 no cambia. |
| H5 | P2 | Aplicado (las dos opciones) | Riel punteado y, en chico, «la parte de CI, opcional condicionada (U-N6.6)», literal de `ART:L914`. El texto 17 queda literal. |
| H6 | P3 | Aplicado | `S-E2E` con borde punteado. |
| H7 | P3 | Rechazado | Se sigue a LG-01, que mantuvo el «·» para no romper la serie «Nombre ·» (su `Aplicacion.md`, H4). |
| H8 | P3 | Rechazado, para quien pidió | La pastilla pide renglón y relleno propios en cabezales de 440 a 700 px, que con H1 ya llegan a 729 px de alto. Unificar las hermanas queda en `LEEME.md` A16. |
| H9 | P3 | Aplicado | La regla baja de 425 a 240 px (necesita 239); los 185 px van a los cabezales (+105) y a la llave. La escalera usa su aire (escalón 12 doble, huecos de 90 px) y quedan 112 px al pie. |

## Archivos

- `LG-02.def.json`: versión 1.1. Cambian las marcas, el escalón 12, la llave, la geometría del corte, la leyenda y la cinta.
- `Generadores/lg02.py`: párrafos con marca, el tipo `llave`, el riel punteado, los íconos `dep`, `sigue` y `paso`, y la punta `flechaVerde`.
- `Generadores/verificar_lg02.py`: el inventario crece y hay tres controles nuevos: 11, el recorrido; 12, las capas externas y el cabezal; 13, la escalera, las flechas y la cinta.
- `LEEME.md`: zonas, sondas, controles, A2, A4, A6, A7, A15 a A17 y la fila 1.1.
- Regenerados `LG-02.svg`, `LG-02.png` (4961 × 3508, 1,3 s) y `LG-02-pantalla.png` (2400 px, 0,6 s), con la regla 5. Recortes nuevos: `recortes/apl-e2e-llave.png` y `recortes/apl-escalera-marcas.png`.

## Verificación

`python3 Generadores/verificar_lg02.py`: **verde** en los trece controles y en lo privado (69 formas, 154 renglones, 21 trazos, 35 entradas). Largos: UNI 150 < DOB 390 < PROC 800 < PG 880 < E2E 1085.

**Prueba aislada (R2 y R4)**, con definiciones alteradas en memoria:

| Caso | Resultado |
| --- | --- |
| Sin cambios | verde |
| La definición 1.0 | rojo en seis controles |
| Sin el círculo 9 / con el 10 y el 11 cambiados | rojo: recorrido |
| E2E con el tramo horizontal de la 1.0 | rojo: capas externas y línea sobre texto |
| Llave que no cubre Infrastructure | rojo: sondas |
| Cabezal de la E2E lleno / cabezal de PostGIS punteado | rojo: sondas |
| C llega a la historia | rojo: conexiones y escalera |
| Escalera con la flecha negra | rojo: escalera |
| Cinta con el riel lleno | rojo: escalera |
| Persona a la altura de la base (E2E = PostGIS) | rojo: sondas |

**Mirado con Read:** la pantalla y los dos recortes. Se leen los círculos (también el 13 sobre el verde), la llave y la flecha de la historia a la matriz.

**No lo ve el verificador:** si la llave se entiende en 30 s; queda para quien pidió.
