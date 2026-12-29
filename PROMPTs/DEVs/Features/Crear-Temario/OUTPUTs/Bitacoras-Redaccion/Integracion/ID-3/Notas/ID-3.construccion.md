Método: constructor de ID-3 (despacho 1159, rol 1; carta 019 §2.6 con §2.2), fase 1159
Fecha-hora: 2026-12-10T01:55-03:00
Quién: constructor de ID-3

# ID-3 · construcción

**Estado: construido y corrido desde cero, `rc final: 0`.** Carpeta `RG/Integracion/ID-3-Tramo-En-El-Mapa/sistema/` (compose, db/80, src/ con 3 proyectos, imagenes/, qgis/, pruebas/, capturas/, SALIDA.md). Sin commit.

**Carpeta propia (decisión, se avisa).** EJ-N9.I ocupa `compose.yaml`, `pruebas/probar.sh` y `SALIDA.md` de la raíz, y U-N9.4 los cita (rev. `372f648`) con «sin reescribirla»: ID-3 va en `sistema/`, sin tocar EJ-N9.I. El README de ID-3 (rol 3) cabe en `sistema/README.md`.

**Base: `id1-i5`.** Corrí sobre `git archive id1-i5` con `sistema/` encima (el árbol de EJ-N4.12 tiene cambios sin commit de la 1390). El código de ID-1 en HEAD es igual al de la etiqueta.

**Cómputo (prioritario, 2/4):** 1502 bundles; 1506 y 1507 compilar (1 error de usings en el adaptador, corregido); 1509 compose: build y up (01:27–01:35), 1.ª corrida verde salvo capturas (carpeta creada como root: `mkdir -p` en probar.sh), `down -v`, 2.ª corrida desde cero (01:45–01:47) = SALIDA.md, `down -v --rmi local`, cerrado. Colas cortas.

**Qué es:** db = ID-1 (20/30/50) + EJ-N9.4 (40) + EJ-N9.5 (70) + `80-id3.sh` (quita a `tramos_app` el UPDATE de tabla: no dibuja). api = WebAPI de ID-1 por ruta + `AddBajaLogica()` + `GET /api/capa` (política Lectura, cuenta de consulta, `CapaGeoJson.cs` de EJ-N9.6). panel = panel de ID-1 por ruta + `/mapa` con `MapaDeTramos` de EJ-N9.7 y el adaptador `MapaConCapa` (main.js de EJ-N4.21 + mapa.js de EJ-N9.6). QGIS plan A (decisión 7), por digest. Sin teselas; fondo sólo por variable con atribución.

**Decisiones técnicas (se avisan):**
1. Baja lógica sin tocar ID-1: interceptor que convierte el borrado del tramo en `DadoDeBaja = true` con el autor de la sesión, más propiedad en la sombra y filtro global (`ConfigureDbContext` + `RelationalModelCustomizer`). Difiere de EJ-N2.11, que la pone en el dominio.
2. Los Program.cs de API y panel repiten los de ID-1 con líneas «ID-3» (no se pueden extender por ruta).
3. El puerto de EJ-N9.7 no trae superficie: el mapa pinta el color «sin dato».

**Límites:** la lista «sin dibujo» (23 códigos) desborda la página; `/mapa` no tiene enlace en el menú (el de EJ-N4.20 no se toca); alta con el código de un tramo dado de baja, SIN VERIFICAR (el filtro lo oculta y el índice único lo cuenta).

**Para PdC-5:** `COMPOSE_PROJECT_NAME=guias-pdc5` y `ID3_PUERTO_API/PANEL=8092/8093` en su archivo; `pruebas/navegador.cjs` sirve (PANEL, USUARIO, CLAVE); la red es `<proyecto>_default`.

**Para CDE 0.3 (decisión 3):** la baja la da el nivel 2 (403 para el 1), ILUSTRATIVO.

**Apagado:** `docker ps --filter name=guias-id3 --filter name=guias-pdc5`: 0; sin volúmenes ni imágenes `guias-id3*`. No toqué `guias-id1-*` ni `guias-1390-*`.
