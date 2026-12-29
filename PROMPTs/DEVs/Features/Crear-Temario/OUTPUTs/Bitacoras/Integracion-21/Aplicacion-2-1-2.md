Método: aplicación de la carta `EXP2/evidencia/020` (2.1.2)
Fecha-hora: 2026-12-09T00:12-03:00
Quién: aplicador de la 2.1.2

# Aplicación 2.1.2: el mapa de la app pasa a Leaflet

**Fuente del cambio:** `INS-UIC:L55-L56` (respuesta U-4). **Leaflet**, consultado el 2026-12-09: licencia «BSD 2-Clause License» (github.com/Leaflet/Leaflet/blob/main/LICENSE); `latest` 1.9.4 y `beta` 2.0.0-beta.6 (registry.npmjs.org/leaflet); leafletjs.com/reference.html: «1.9.4 stable». **OSM:** «Offline use is not permitted on tile.openstreetmap.org» (operations.osmfoundation.org/policies/tiles/).

**grep previo** (Mapsui, K-N13.3): `ART` L1291, L1350, L1375, L1378; TR-C-MAP L16, 53, 111, 126, 158, 287, 310, 323; TR-G7 L256; LG-MAP def (7). LG-07: no nombra Mapsui ni un mapa nativo, así que no se toca.

| Archivo | Ancla antes → después |
| --- | --- |
| `ART` L4-L6 | 2.1.1 → **2.1.2**; fecha 12-09; Estado suma la 2.1.2 |
| `ART` L105 (§0) | suma `INS-UIC`, `LF-LIC`, `NPM-LF`, `OSM-TILES`, con cita y URL |
| `ART` L1291 | K-N13.3 [C] → **resuelta**, con la cita de U-4 |
| `ART` L1350 | evaluación «informe Leaflet frente a Mapsui» → «informe del mapa sin conexión: Leaflet en el contenido, teselas, descarte de ArcGIS» |
| `ART` L1375 | T-N9.5.2 «Mapsui y el descarte de ArcGIS» → «Leaflet en el contenido y el descarte de ArcGIS»: por qué, licencia, versión, sin conexión y ArcGIS; pregunta guía nueva |
| `ART` L1378 | «El mapa en el teléfono»: resuelta; teselas, abierto |
| `ART` L1645 (§10) | U-4 respondida; abierto, con dueño UICascaron, si las teselas viajan por OTA o por el servidor del producto |
| `ART` L1714 (§11), L1746 (§12) | fuentes 2.1.2; fila 2.1.2 |
| TR-C-MAP §1, §2, §3, §4, §8, §9 | Mapsui → Leaflet en el contenido; fuentes sin `NUGET` `mapsui`; fila 1.4 · 2.1.2 |
| TR-G7 §4 (Guía 1, C-MAP), §9 | U-4 respondida, abierto el origen de las teselas; fila 1.4 · 2.1.2 |
| LG-MAP def | T-N9.5.2, glosa, meta, A11 (detalle; rama OTA / servidor), informe, sigla BSD 2-Clause; LEEME (zonas, D8, fila) |

**Medidas.** Las filas de `ART` no se mueven: las siglas van en filas que ya estaban, para no correr las anclas `ART:L<n>`. Sólo se suma la fila de §12. Ids sin cambio (`grep -oE … | sort -u`): 91 U, 315 T y 146 EJ, antes y después. LG-MAP: `lgmap.py` regenera 2400 × 6099 px y `verificar_lgmap.py` da **VERDE en los once controles** (9 privados). Los PNG se rindieron con `timeout 60 taskset -c 23 inkscape`, en 1,52 s y 2,49 s. En la definición y en el SVG, 0 «Mapsui».

**No tocado:** TR-C-MAP L16 conserva «`NUGET` de `mapsui`», porque es el registro de lo medido el 2026-12-08. U-1 a U-3 quedan abiertas en `ART`: la errata no las toca.
