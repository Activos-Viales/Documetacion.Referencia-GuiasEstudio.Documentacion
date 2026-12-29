Método: ejecutor del capítulo (carta 019 §2.2; despacho 1150), fase 1150, tanda 4
Fecha-hora: 2026-12-09T14:05-03:00
Quién: ejecutor de U-N9.5

# U-N9.5 · ejecución

Carpeta: `RG/Ejemplos/Complementos/Mapas/`. Los dos AC, con turno (prioritario, 2 CPU, 4 GB), menos de 2 min.

| Ejemplo | Temas | Estado | Salida | Turnos |
| --- | --- | --- | --- | --- |
| EJ-N9.8 | T-N9.5.1–2 | **corrido, rc 0** | `EJ-N9.8-Mapa-Sin-Conexion/SALIDA.md`; `capturas/1-teselas-propias.png`, `2-sin-senal-fondo-de-la-oficina.png`, `3-mas-cerca-que-lo-empaquetado.png`, `4-fuera-sin-limites.png` | 1291–1293 (final); 1288–1290 (1.ª: crea el lock y dejaba `.aux.xml`) |
| EJ-N9.9 | T-N9.5.3 | **corrido, rc 0** | `EJ-N9.9-Agrupar-Por-Radio/SALIDA.md` | 1287 |

Imágenes, las del despacho: QGIS 3.44.16 (sólo GDAL 3.8.4 y `gdal2tiles.py`), `node@sha256:1314fb30…` (Node 22.23.5), Playwright v1.62.1 (Chromium 151) y `postgis/postgis:18-3.7` (PostGIS 3.7.0). npm exacto: leaflet 1.9.4 y esbuild 0.28.2.

**Para la mesa de escritura:**
1. **Teselas propias (decisión 7):** el ráster ILUSTRATIVO se dibuja con GDAL y `gdal2tiles.py --xyz -z 12-15 -w none` da 96 teselas (151 kB). En la captura 1, el camino del fondo cae debajo de la línea del tramo.
2. **Compuerta OSM:** 0 pedidos a `tile.openstreetmap.org` salieron. F1 (`?fondo=oficina`) intentó 12, que se cortaron en el navegador, sin red: 0 cargadas, fondo gris, tramo visible, atribución OSM a la vista. El bundle no nombra el servidor; sólo `index.html`, para F1.
3. **Bordes del paquete:** con zoom 17, `maxNativeZoom: 15` estira 1 tesela del 15. Fuera del área con `bounds`, 0 pedidos. F2, sin `bounds`: 12 pedidos con 404. Las tres opciones, citadas del código de Leaflet 1.9.4 (`node_modules/leaflet/dist/leaflet-src.js:L11209-L11230`).
4. **EJ-N9.9:** `grupos(radio_m)` con `ST_ClusterWithinWin` en 5348, `PARTITION BY clasificacion`, más una rama por mojón (ruta, progresiva y clasificación). Con 50 m: {1,2} {3} {4,5,6} {7} y {8,9} {10} {11}; con 20 m, todas solas. **Encadena:** 4 y 6 a 80 m, juntas por la 5. Aviso a 300 m: 299 sí, 301 no; 18 s a 60 km/h. F1, radio en 4326: un solo grupo. F2, sin clasificación: la fisura se suma. F3, mojón sin geometría: grupo nulo. DBSCAN con `minpoints 1` da lo mismo (comprobado).
5. **Canal OTA o servidor del producto:** abierto; `SALIDA.md` lo dice en una línea, sin elegir.

**Decisiones técnicas (se avisan):**
- EJ-N9.8 sin Blazor: una página HTML mínima hace de contenido. En la app, `mapa.js` entra por la costura de U-N4.10. No se probó dentro de un WebAssembly.
- «Observación» y «clasificación» son nombres del ejemplo: el diccionario v1 no los trae.
- R2: «cargadas > 0» la pasaría un fondo liso. Lo cubre la captura 1, mirada a ojo, no una prueba. El orden TMS no se corrió.

**Lo público:** `SALIDA.md` sin las líneas del lanzador; lanzadores y `playwright-core`, fuera de `RG/`. Sin commit.

**Cierre:** `docker ps -a --filter name=guias-ej-n9-8/9`: 0 contenedores; ningún volumen `guias-ej-n9*`.
