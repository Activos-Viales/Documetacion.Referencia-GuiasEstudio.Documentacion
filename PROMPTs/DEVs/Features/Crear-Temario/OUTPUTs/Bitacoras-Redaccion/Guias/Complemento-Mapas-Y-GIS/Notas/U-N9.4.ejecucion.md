Método: ejecutor del capítulo (carta 019 §2.2; despacho 1150), fase 1150, tanda 3
Fecha-hora: 2026-12-09T13:40-03:00
Quién: ejecutor de U-N9.4

# U-N9.4 · ejecución

Carpeta: `RG/Ejemplos/Complementos/Mapas/`. Los dos AC, corridos con turno (prioritario, 2 CPU, 4 GB), unos 8 min en total.

| Ejemplo | Temas | Estado | Salida | Turnos |
| --- | --- | --- | --- | --- |
| EJ-N9.6 | T-N9.4.1–2, 6–7 | **corrido, rc 0** | `EJ-N9.6-Mapa-Tramos/SALIDA.md`, `capturas/1-sin-fondo.png`, `2-fondo-cortado.png`, `3-sin-bacheos.png` | .NET 1283, Node 1284, navegador 1285 (finales); 1277–1282, errores míos de compilación y de la batería |
| EJ-N9.7 | T-N9.4.3 | **corrido, rc 0** | `EJ-N9.7-Mapa-Aislado/SALIDA.md` | 1283 (con la parte .NET de EJ-N9.6) |
| EJ-N9.I | U-N9.2–4 | A CONSTRUIR (tanda 4, constructor propio) | — | — |

Imágenes: SDK 10.0.403, `node@sha256:1314fb30…` (Node 22.23.5) y Playwright v1.62.1 (`sha256:dcc5531e…`, Chromium 151). npm: los de EJ-N4.21 sin bootstrap, con su lock propio.

**Para la mesa de escritura:**
1. **Sobre EJ-N4.21, sin copiar:** `capa.ts` importa su `contrato.ts` por ruta relativa (el acuse), y el anfitrión sirve su `dist/main.js` tal cual; `dist/mapa.js` de EJ-N9.6 exporta las mismas cuatro operaciones. La costura no se reconstruyó (sha256 en `SALIDA.md`).
2. **Compuerta OSM:** sin fondo, 0 pedidos fuera del anfitrión; con `?fondo=osm`, 12 pedidos a `tile.openstreetmap.org` cortados, 0 llegaron (navegador con `--network none`); atribución «Leaflet | © OpenStreetMap contributors» visible. El fondo que no carga deja la capa sobre gris (T-N9.4.1, «¿qué muestra si el fondo no carga?»).
3. **Control de tipos:** dos `geoJSON` con `filter` sobre los mismos datos, en `control.layers`; ocultar «Bacheos» → 0 bacheos y 0 pedidos.
4. **T-N9.4.7:** C# escribe GeoJSON desde NTS (X = longitud); F1 (X e Y al revés) cae en dos pruebas .NET y en la batería. Citas de RFC 7946 abiertas, en `SALIDA.md`.
5. **R2 medida:** la compuerta textual con «openstreetmap» falló por dos comentarios de Leaflet; se busca el servidor. Lo que cierra es el navegador.
6. **EJ-N9.7:** `DynamicComponent` con dos adaptadores (Leaflet por la costura y una tabla); la falla, una página con `IJSRuntime`, la atrapa la prueba de arquitectura, que sólo lee texto.

**Decisiones técnicas (se avisan):**
- El fondo entra por la vista, no por `montar`: el `main.js` de la costura sólo pasa el callback y no se cambia. Se mantiene la intención de la compuerta (ENM-E D3).
- El segundo adaptador es una tabla, no MapLibre (SIN VERIFICAR, no se construyó).
- Bacheos como puntos ILUSTRATIVOS: en la base del caso no tienen geometría.

**Para EJ-N9.I:** el panel integrado tiene que servir `mapa.js` de EJ-N9.6 junto al `main.js` de la costura, y su vista es `{version:1, capa, fondo}`, no la de `Contrato.cs`.

**Cierre:** `docker ps --filter name=guias-`: 0 contenedores míos; ningún volumen mío (`guias-ia-modelos` es ajeno). Sin commit.
