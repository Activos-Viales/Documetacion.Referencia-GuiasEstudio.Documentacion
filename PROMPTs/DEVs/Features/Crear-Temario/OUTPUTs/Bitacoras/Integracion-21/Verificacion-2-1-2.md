Tipo: verificación (carta `EXP2/evidencia/020` §2.2) · Fecha: 2026-12-09T00:14-03:00 · Verificador de la 2.1.2, sin editar

## 1. Lo aplicado, contra §1 y la fuente

- **`ART`:** versión 2.1.2 (L4-L6). T-N9.5.2 trata el porqué, la licencia, la versión, el uso sin conexión y ArcGIS, con una pregunta guía nueva (L1375). Están coherentes L1291, L1350, L1378, §10 (L1645, con lo abierto y su dueño), §0, §11 y §12. Hay 0 «Mapsui». Todo sigue a `INS-UIC:L55-L56`.
- **Fuentes, abiertas hoy:** npm da `latest` 1.9.4; `LICENSE` dice «BSD 2-Clause License»; OSM dice «Offline use is not permitted on tile.openstreetmap.org». Las tres coinciden con lo citado.
- **TR-G7:** §4, §9 y la fila 1.4 · 2.1.2, conformes. Los otros siete trazados tienen 0 «Mapsui» y 0 «K-N13.3».
- **TR-C-MAP:** conformes L53, L111, L126, L158, L287, L310, L323 y la fila de cambios. L16 se conserva como medida del 8/12, y así está declarado.
- **LG-MAP:** 0 «Mapsui» y 0 «MIT». El A11 tiene la rama OTA o servidor. El SVG regenerado aparte es idéntico (`cmp`). Los PNG miden 2400 × 6099 y 3600 × 9149 y son posteriores al SVG. `verificar_lgmap.py`, con 9 términos privados, da **VERDE en los 11 controles**.
- **LG-07:** no nombra Mapsui ni un mapa nativo. Que no se tocara es correcto.

## 2. Recuentos de `ART`

Hay 555 ids `(U|T|EJ)-N…` en la copia 2.1 y 555 ahora, con el `diff` vacío. Son 91 U, 313 filas T en §5 (315 en todo el documento) y 146 EJ distintos, iguales antes y después. El «196 ejemplos» de la carta es la cuenta de la constancia de inserción, no la de los ids. **Ningún recuento cambia.**

## 3. Lo que falta

1. **TR-C-MAP L132 (§3, «Versiones»)** sigue diciendo «Mapsui: **5.2.0**, la última estable […] Sólo la usa U-N9.5». Contradice T-N9.5.2 y la propia fila 1.4 · 2.1.2 («Leaflet 1.9.4 en lugar de Mapsui 5.2.0»), y no figura como conservado. Debe pasar a Leaflet 1.9.4 en el contenido (K-I.5, `NPM-LF`), o marcarse como registro, como L16.
2. *Menor, previo a la 2.1.2:* L287 cita `ART` L1345 para U-N9.5, que hoy está en L1350.

**Veredicto: OBSERVADA.** Falta el punto 1.
