Método: revisión de lámina (carta 014 §3.2)
Fecha: 2026-12-08
Quién: revisor de LG-07

# Revisión de LG-07 · versión 1.0

**Qué miré.** `LG-07-pantalla.png` entero; recortes del de impresión en `recortes/rev-*.png` (hechos con `magick -crop`, regla 5); `LG-07.def.json`; el concepto (`BR/Guias/07-Aplicaciones-Moviles-UICascaron/Trazado.md` §6, L138-L177); `ART` 2.1 §5.7.1 (L1232-L1290), la fila RL-6 (L433) y la marca PPS (L495); la hermana propuesta (`LAM/LG-01-…/LG-01.def.json` y `LAM/LG-02-Pruebas/LG-02.def.json`) y `LC/LC-00-pantalla.png`.

**Verificador.** `verificar_lg07.py`, con los términos privados de la regla 4 en `LG07_PRIVADOS`: **verde** en los 13 controles (95 formas, 115 renglones, 13 trazos, 59 entradas de inventario).

**Prueba de los 30 segundos: pasa.** El cartel verde abre la pregunta, y la respuesta se lee de corrido en el teléfono: Base local → Outbox: espera la señal → «Se envía una vez, con su autor» → API de la guía 1. «Sin perderse» lo dice el outbox y «ni repetirse», el «una vez».

## Hallazgos

| # | Nivel | Qué | Evidencia | Dirección |
| --- | --- | --- | --- | --- |
| H1 | P2 | **La nota 16 apunta a la ventana `HybridWebView`, no al título del contenido.** El concepto la pone «al margen del 3». Como el renglón vecino dice `HybridWebView`, el novato lee «HybridWebView: no es esto», y es al revés: el `HybridWebView` sí se usa y lo que no es, es Blazor Hybrid (`ART:L1616`, P-N13.1; T-N13.3.2). | `recortes/rev-nota16.png`; `LG-07.def.json:L125` (`NOTA-16` centrada en `CONTENIDO.cy`) y `:L214-L215` (C-16) | Subir la nota y su flecha a la altura del título «Contenido (Blazor WebAssembly)…» (p. ej., `CONTENIDO.y0+90`), de modo que la flecha llegue al renglón que dice «Blazor WebAssembly». El texto no cambia. |
| H2 | P2 | **La API no lleva el rótulo de sus hermanas** (A2 del `LEEME`, «lo coteja la revisión»). LG-01 y LG-02 ya existen: las dos dibujan el bloque `capa2` (#5F5F5F, el mismo color que acá) con «WebAPI ·» y «Web API REST con OpenAPI». La LG-07 dice sólo «API de la guía 1» y, en la leyenda, la llama «gris oscuro», que en LC-00 y en LG-01 es el Panel (`capa1`). | `recortes/rev-api.png`; `LG-07.def.json:L127-L128` y `:L196`; `LG-01.def.json:L773-L784`; `LG-02.def.json:L738-L749` | Mantener «API de la guía 1» (elemento 14, texto exacto) y sumar debajo, en el nivel de texto secundario, «WebAPI · Web API REST con OpenAPI», que sale de las hermanas y del stack de `ART`. En la leyenda: «gris = la WebAPI de la guía 1, como en LG-01 y LG-02». Actualizar A2 del `LEEME`. |
| H3 | P3 | **La flecha «Tienda» entra a la altura de la base local.** Termina en `NATIVO.y1-70`, que es el renglón de «Base local (SQLite)»: se puede leer «la tienda instala la base local», cuando lo que se instala por tienda es el contenedor entero. | `recortes/rev-tienda-outbox.png`; `LG-07.def.json:L208-L209` | Que la flecha llegue a la altura del título del contenedor (`NATIVO.y0+70` o similar), sobre el renglón «Contenedor nativo (MAUI) · se instala por tienda». |
| H4 | P3 | **El título del contenido va en tres renglones, con «canal» solo en el último.** Es el texto más grande del teléfono y se corta mal. Mientras tanto, a la derecha del teléfono hay unos 500 px de impresión libres (entre el teléfono y las cajas 7-9 y 16). | Pantalla, zona Z1, caja P3; `LG-07.def.json:L86-L87` | Ensanchar el teléfono (o achicar el margen interno) para que entre en dos renglones: «Contenido (Blazor WebAssembly) ·» / «llega por el canal». También ganan «Contenedor nativo (MAUI) · se instala por tienda» y la caja del outbox. |
| H5 | P3 | **Los trazos punteados no están en la leyenda.** Hay dos estilos: el azul punteado, de «Canal firmado» a las cajas 7-9 (`junto`), y el gris punteado de la nota 16 (`aclara`). La leyenda explica las flechas llenas, no las punteadas. | Pantalla, Z1 y Z3; `LG-07.def.json:L212-L215` | Sumar un ítem: «punteado = nota al margen» (con la muestra `trazo:aclara`). Si no entra, reemplazar «cartel verde = pregunta», que es el mismo de LC-00. |
| H6 | P3 | **«Un toque crea el hallazgo» (15) queda suelto al pie.** La pregunta empieza por «anota», y en el teléfono no se ve dónde se anota. El boceto del concepto lo pone abajo, así que no es un error, pero la historia se lee mejor si el toque se ve en la pantalla. | Pantalla, Z1, caja P8 de abajo; boceto del concepto, L175 | Opcional, lo decide el aplicador: una línea punteada de la caja 15 al botón verde de la pantalla esquemática de `HybridWebView` (A10), sin texto nuevo. Si se rechaza, dejar el motivo en `Aplicacion.md`. |

## Lo que revisé y está bien

1. **Contenido:** están los 18 elementos con su texto exacto. Las 8 preguntas llevan su unidad y su artefacto. Las cuentas de la cabecera coinciden con `ART` 2.1: 8 unidades, N13, «derivado de A», E5, marca PPS «opcional» (L495, «N13 entero») y RL-6 con 1, 2, Entorno, Mapas y 7 (L433). No afirma nada que no esté en `ART` o en el concepto.
2. **Lo privado:** no hay hosts, ni MyAI, ni PushDispatch, ni enlaces a la base de conocimientos. El verificador da verde con esos términos, y UICascaron se nombra.
3. **La familia:** cabecera con el círculo y el número como LC-00, el cartel verde de la pregunta, las pastillas negras encadenadas como los descensos del mapa-simple, la misma paleta (`capa2` #5F5F5F igual en LG-01 y LG-02) y DejaVu Sans. El rótulo es el que pide la carta.

Sigue: aplicación · aplicador LG-07
