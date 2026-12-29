Método: mesa de escritura (carta 019 §2.3; despacho 1150; carta 026 §3), fase 1150, tanda 4
Fecha: 2026-12-09 · Voces: V-GIS, V-EDM, V-ACA, UX, V-NOV

# U-N9.5 · escritura

**Caracteres (`wc -m`):** apertura 4.374; T-N9.5.1 29.912; T-N9.5.2 19.290; T-N9.5.3 28.647; total 82.223 (trazado: 18.000). **Alarma (026, l. 13):** T-N9.5.1 y T-N9.5.3 sobre 26.000 por M4: `generar.py` y `captura.cjs` enteros en la primera; `paso.sh` y los cuatro SQL en la tercera. Ninguna pasa de 30.000 ni tiene cinco definiciones (máximo 3).

**Lo que `PL` no resolvió:**
1. La pregunta de `ART` para T-N9.5.2 contiene el término («Leaflet en el contenido»): la parte 2 usa dos preguntas sin el término.
2. Lo abierto (OTA o servidor del producto) va en una línea de la parte 2, «Lo que sigue abierto», y no como bloque (despacho: «una línea, sin elegir»).
3. EJ-N9.8 sirve a dos secciones: los seis campos van en T-N9.5.1; los archivos se reparten (5.1: `generar.py`, `captura.cjs`; 5.2: `package.json`, `mapa.js`, `index.html`, `tramo.geojson`, `servir.mjs`). `correr.sh` no va entero: sus tres órdenes, sí.
4. El informe del mapa sin conexión (la evaluación) no tiene archivo en `PLAN` §5.3: su forma se comenta en la parte 7 de T-N9.5.2.
5. 50 m y 300 m vienen de una fuente privada: se dan como supuestos ILUSTRATIVOS, con el ancla de `ART` §5.8.2 en un comentario de etapa 6.

**V-NOV marcó:** ráster, GDAL, XYZ/TMS, 404, contenedor nativo, contenido, `HybridWebView`, OTA, bundle JS, BSD 2-Clause, licencia de producción, mojón, función de ventana, `PARTITION BY`, `ST_DWithin`, DBSCAN y «encadena». Todos glosados en su primer uso.

**Decisiones técnicas (se avisan):**
- Escenarios: 5.1 y 5.2, E5; 5.3, E5 y E6. Marca: opcional en los tres.
- ArcGIS: «comercial» no se afirma; sólo lo que dice su página de licencias. Su calidad sin conexión no se evaluó.
- Licencia y versión de Leaflet: del `LICENSE` y el `package.json` del paquete instalado; `NPM-LF`, por `ART` §0, sin reabrir.
- `-w none`: se describe por la corrida (sin otros archivos). TMS no se corrió: SIN VERIFICAR. Que la regla del caso sea «encadena» o «todas entre sí», SIN VERIFICAR.
- Salidas recortadas, cada recorte declarado. `grupos(35)` va como orden, sin resultado.
- R2: «cargadas > 0» la pasa un fondo liso; lo cubre la captura 1, a ojo, y así se dice.

**Para la presidencia:**
- `RG/…/Mapas/` sin commit (`git status`: `??`): «Dónde» no cita revisión.
- Para `sdk_validado`: GDAL 3.8.4 (QGIS 3.44.16-noble), Node 22.23.5, leaflet 1.9.4, esbuild 0.28.2, Playwright 1.62.1 con Chromium 151.0.7922.34, PostgreSQL 18.7 y PostGIS 3.7.0, Docker Engine 29.10.1.

**Abiertas hoy (R3):** la política de teselas de la OSMF, `ST_ClusterWithinWin` de PostGIS y las licencias de ArcGIS Maps SDK for .NET.
