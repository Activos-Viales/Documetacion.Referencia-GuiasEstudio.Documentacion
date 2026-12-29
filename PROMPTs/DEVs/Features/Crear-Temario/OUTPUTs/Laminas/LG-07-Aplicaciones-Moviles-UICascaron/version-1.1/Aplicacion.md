Método: aplicación de la revisión (carta 014 §3.3)
Fecha: 2026-12-08
Quién: aplicador de LG-07

# Aplicación de la revisión de LG-07 · 1.0 → 1.1

Cambios en `LG-07.def.json` y ninguno en el generador. La copia de la 1.0 quedó fuera de la carpeta.

| # | Nivel | Decisión | Qué se hizo |
| --- | --- | --- | --- |
| H1 | P2 | Aplicado | `NOTA-16` pasa a `[2120, CONTENIDO.y0-14, 3160, CONTENIDO.y0+116]`. La flecha punteada C-16 llega al primer renglón del título, «Contenido (Blazor WebAssembly) ·», y ya no queda junto a `HybridWebView`. El texto no cambia. |
| H2 | P2 | Aplicado | La API sigue diciendo «API de la guía 1» (elemento 14), partida a mano en «API de la / guía 1» para que el «1» no quede solo. Debajo, en T5 condensada, «WebAPI · Web API REST con OpenAPI», como en LG-01 y LG-02. Fuente en `ART`: «ASP.NET Core Web API con OpenAPI» (L132) y «Web API REST» (§5.1.4). Para que entre, la API se ensancha a 2490–3160 y crece hacia arriba (`OUTBOX.cy-250`). La leyenda dice ahora «gris = la WebAPI de la guía 1». Se actualizó A2 del `LEEME`. |
| H3 | P3 | Aplicado | C-TIENDA termina en `NATIVO.y0+60`, a la altura de «Contenedor nativo (MAUI) · se instala por tienda», y no en la base local. |
| H4 | P3 | Aplicado | El teléfono pasa de 700–2000 a 500–1940, 140 px más ancho. El título del contenido mide 1166 px y la caja deja 1188, así que entra en dos renglones: «Contenido (Blazor WebAssembly) ·» / «llega por el canal». Se ensanchó hacia la izquierda porque la flecha de la tienda (x = 400) conserva 100 px a la vista. «Se envía una vez, con su autor» pasa a 1970–2470 y sigue en dos renglones. |
| H5 | P3 | Aplicado | Se suma `LEY-9` «punteado = nota al margen», con la muestra `trazo:aclara`. Con cuatro columnas, la grilla se salía de la leyenda (verificador en rojo: «LEY-G se sale de LEY»). Por eso pasa a cinco columnas y cambian los pesos: leyenda de 2.4 a 3.0 y siglas de 1.5 a 1.2. «Cartel verde = pregunta» se conserva. Se actualizó A12. |
| H6 | P3 | Rechazado | Una línea de la caja 15 al botón verde subiría unos 900 px. Cruzaría el contenedor nativo, el puente y el borde del teléfono, y taparía las capas que la lámina quiere mostrar limpias. Además, el botón es una decoración sin id, y una conexión no lo puede alcanzar sin tocar el generador. El boceto del concepto pone el 15 al pie (L175), y la marca P8 ya lo une con la API y con el paso P8 del recorrido. |

## Verificación

- `python3 Generadores/lg07.py`: 97 formas, 119 renglones y 13 trazos.
- `verificar_lg07.py`, con los términos privados de la regla 4 en `LG07_PRIVADOS`: **verde** en los 13 controles y 59 elementos de inventario. Los 18 elementos siguen con su texto exacto.
- Render con la regla 5: `LG-07.png` (4961 px) y `LG-07-pantalla.png` (2400 px), en 1,6 s cada uno. No hubo bloqueos.
- Miré el PNG de pantalla con Read y dos recortes del de impresión: `recortes/apl-api-envio.png` (la API con su rótulo y el envío) y `recortes/apl-nota16-tienda.png` (el título en dos renglones y la nota 16 a su altura).

## Lo que no cambió

El rótulo de la carta, el texto de los 18 elementos, el recorrido de P1 a P8, la paleta y la tipografía. `version` pasa a «1.1» en la definición. El `LEEME` suma el «Control de cambios», con la 1.0 del compositor y la 1.1 de esta aplicación.
