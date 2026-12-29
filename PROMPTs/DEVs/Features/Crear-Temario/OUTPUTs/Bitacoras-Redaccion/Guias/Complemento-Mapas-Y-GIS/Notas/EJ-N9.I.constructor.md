Método: constructor de EJ-N9.I (carta 019 §2.2; despacho 1150), fase 1150, tanda 4
Fecha-hora: 2026-12-09T13:50-03:00
Quién: constructor de EJ-N9.I

# EJ-N9.I · construcción

Carpeta: `RG/Integracion/ID-3-Tramo-En-El-Mapa/` (README.md, compose.yaml, api/, mapa/, qgis/, pruebas/, capturas/, .env.example, .gitignore, SALIDA.md). **Corrido, rc 0.** Sin commit.

**Cómputo:** un solo turno, **1286** (prioritario, 2 CPU, 4 GB, i9dev), 13:43–13:47, `-p guias-id3`, puertos 18080 y 18081 por variable. Dos corridas: la 1.ª construyó la imagen (rc 0), pero `playwright-core` ya estaba en el scratchpad compartido, de otro agente; la 2.ª, desde cero (volumen y carpeta de módulos vacíos), es la de `SALIDA.md`. `down -v --rmi local` y `cerrar_turno(1286)` → terminado.

**Qué es:** base (EJ-N5.8 + EJ-N2.12 + EJ-N9.4/db + EJ-N9.5/src/capa-y-reglas.sql, por ruta), `api` (.NET 10, `GET /api/capa` desde `capa_tramos` con la cuenta de consulta; `CapaGeoJson.cs` de EJ-N9.6 por `<Compile Include>`), `mapa` (Node 22.23.5: sirve `dist/main.js` de EJ-N4.21 y `dist/mapa.js` de EJ-N9.6, y pasa `/api/capa`), `qgis` (técnico, `comun.py` de EJ-N9.4 por PYTHONPATH) y `navegador` (Playwright, red `internal`). Nada copiado.

**Para la mesa de U-N9.4 (el bloque de cierre lee SALIDA.md):**
1. Antes del técnico: 0 tramos, `X-Tramos-Sin-Dibujo: RN99990020,RN99990030`.
2. QGIS dibuja las dos líneas; la base firma `tramos_tecnico`. Falla provocada: la línea fuera de la provincia, QGIS la acepta y la base la rechaza al guardar; la línea buena queda.
3. API: 2 tramos, `application/geo+json`. Largo: 5.094,5 m (geography) y 5.095,5 m (5348) contra 12,5 km de progresivas.
4. Mapa: 2 tramos, 0 pedidos afuera; con `?fondo=osm`, 12 a `tile.openstreetmap.org` cortados, 0 llegaron, atribución visible. Acuse de la costura al tocar.
5. Baja por la aplicación: 1 tramo en la capa y en el mapa.

**Decisiones técnicas (se avisan):**
- Imagen final de la API: el SDK 10.0.403, no `aspnet:10.0.14` (no está en la lista del despacho).
- `Dockerfile.dockerignore` propio: el contexto es la raíz del repo (1,5 GB con .git); entran 8 kB.
- Sin bacheos (la base no tiene su geometría); tramo sin dibujo fuera de la capa, avisado por encabezado.
- 8090 (API) y 8091 (mapa) por defecto; 8092 y 8093 quedan para PdC-5.
- Los `dist/` están en `.gitignore`: el README pide construirlos antes; SALIDA.md da su sha256.

**Para la etapa 4:** ID-3 = esta carpeta con la base de ID-1, A CONSTRUIR (README, «Estado»). No se tocó ID-1.

**Lo público:** sin fases, turnos ni hosts en `RG/`; claves inventadas fuera del repo, borradas al terminar.

**Cierre:** `docker ps --filter name=guias-`: 0 contenedores; sin volumen, red ni imagen `guias-id3*`.
