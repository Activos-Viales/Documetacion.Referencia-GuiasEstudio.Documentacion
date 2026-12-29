# LG-01E · Aplicación (paso 7, §2.8) · aplicacion

Jue 17/12/2026 02:24. No revisé. Sin contenedores. La 1.0, entera en `LG-01E/version-1.0/`. Antes de tocarlo, respaldé todo en el scratchpad. Cambios en la definición y en el generador; el SVG sale del generador.

## Hallazgos

- **H1 · aplicado (a).** Las celdas 1 y 3 llevan la marca «por el caso», que es el t1 del panel blanco, en una caja blanca con borde; el panel blanco la repite enmarcando su t1. El poste sigue en el carril D (control 4).
- **H3 · aplicado (b + rayado), A18.** La opción a no entra: «no es un mapeo» (343 px a 46) más «Proyección a DTO» (378) superan los 753 px de la celda. Por eso la celda 13 lleva sólo el rayado, y el marco rayado lleva el rótulo literal de su muestra, «Filas que no son un mapeo (L53)». «banquina» ya no se dibuja.
- **H4 · aplicado (a).** «**No hay tabla `Elementos`**» va en negrita al abrir el corte de la 7.
- **H2 · aplicado (c), A19.** La opción a sumaba un renglón en la 7 y con eso la columna B pasaba la zona S-B por 60 px. Las notas 2 de la 6 y de la 7 llevan la etiqueta «nota 2 · con `ComplexProperty` (ad.)», que el anexo sostiene (L43). En la 6 quité la caja «Al configurar no salta ninguna excepción […]».
- **H7 · aplicado (a + b).** La reserva dice «Lugar para una fila nueva (ad.)», sin «R1». La leyenda de la obra dice «Para sumar una fila. Una fila sin compilar no se publica. (L86)», literal del anexo. El borde naranja se mantiene porque es la figura de la obra.
- **H8 · aplicado (a).** La leyenda del rombo dice «Lo que la base no impide (ad.)». Lo cotejé con los tres rombos: en la 7 se guarda, en la 11 acepta otro tipo y en la 12 QGIS ve 2. No le sumé control, porque es una afirmación semántica y no hay forma mecánica de medirla.
- **H5 · aplicado (b).** La puntuación de unión ya no se pega cuando el renglón anterior es código (generador, `cola`). Se dibuja `UseTptMappingStrategy()`, `UseTpcMappingStrategy()` y `…4326)")` sin «.» ni «;».
- **H6 · aplicado (a).** El dueño lleva la flecha «→», el panel blanco su punta y el mojón su franja roja.
- **H9 · aplicado (a), A17.** La «Alternativa» sale de la placa y va en su propia placa bajo el corte, como la de `CASCADE`. Va a 46 y no a 64: a 64, la columna C empujaba la leyenda 27 px fuera de la zona S. El control 17 ahora exige el mínimo.
- **H10 · aplicado (a).** La columna que empieza más arriba que el título lleva un filete y el título repetido. Ahora es la tercera, y sólo lleva textos.
- **H11 · aplicado.** El espacio entre prosa y código se mide y se dibuja con la familia de la prosa que lo precede (`envolver`).
- **H12 · aplicado.** Ocho controles nuevos (abajo).
- **H13 · sin cambio.** El póster repite el anexo, que es lo pedido. Va a la presidencia (Carta Δ2, Δ3 y Δ5).

Además, S-B no sube sobre su borde (`max(finB + pas, 3939)`).

## Controles nuevos (`verificar_lg01e.py`, del 22 al 29)

22 marcas del tablero por necesidad, panel blanco con su marca, sin «banquina» y marco con rótulo · 23 nota 2 con `ComplexProperty` · 24 renglón de código sólo con código · 25 muestras distintas (forma, color, vértices) y mojón con franja · 26 ningún nombre de la especificación (R1, M1…, S-B, C1…) · 27 el espacio va en la familia de la prosa · 28 placa sólo con la configuración y «Alternativa» bajo el corte · 29 columna de la leyenda con su título.

**Rojo contra la 1.0** (verificador nuevo, generador y definición de `version-1.0/`, en el scratchpad): `ROJO: 8 controles en rojo (22, 23, 24, 25, 26, 27, 28, 29)`. Por ejemplo: «celda 1: marca «D»», «p06-cfg0 lleva «.»», «muestras iguales: panel_blanco y duenio», «R1-t dice «R1»». El 27 no lo vio en el primer intento (miraba un espacio suelto, y `_unir` lo junta con la palabra Mono). Lo corregí y lo vi rojo.

**Verde en la 1.1:** `VERDE: 29 controles · Lxxx 39 · contraste mínimo 5.95 · medido panel (0, 112, 74), corte (230, 223, 207)`. Con la lista vacía: `ROJO: 1 controles en rojo (14)`. Render: pantalla 0,69 s, impresión 2,40 s.

## Mirado

La lámina entera, más los recortes `LG-01E/recortes/apl-01-tablero`, `apl-02-blanco-banquina`, `apl-03-filas-6-7-10`, `apl-04-leyenda` y `apl-05-panel-blanco`: todo se lee y no vi nada tapado.

## Versión final: LG-01E 1.1

- `/vm_ext/workspaces/workspace-dev/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/G1-MAP/Poster/LG-01E/LG-01E-pantalla.png`
- `/vm_ext/workspaces/workspace-dev/GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras-Redaccion/Guias/Cohesion/G1-MAP/Poster/LG-01E/LG-01E.png`

En el `LEEME` hay una fila 1.1 en el control de cambios y los apartamientos A17 a A19.
