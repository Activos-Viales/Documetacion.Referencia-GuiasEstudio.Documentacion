Método: ejecutor del capítulo (carta 019 §2.2; despacho 1221, decisión 8, unidad 3)
Fecha-hora: 2026-12-09T15:05-03:00
Quién: ejecutor de EJ-N5.11 en U-N5.5 (fase 1221)

# U-N5.5 · Ejecución de EJ-N5.11 (fase 1221)

La nota de la 1149 (`U-N5.5.ejecucion.md`) no se tocó: ésta la completa.

| Ejemplo | Estado | Dónde | SALIDA |
|---|---|---|---|
| EJ-N5.11 (T-N5.5.1, T-N5.5.4) | AC, **corrido**: verde y falla provocada en rojo | `EJ02/EJ-N5.11-E2E-Alta-Tramo/` | `…/SALIDA.md`: verde (Passed 1); rojo con el código repetido (`ErrorDeEntrada`); **rojo provocado con la API apagada** (`Indisponible`); sin variables, Skipped 1 |

**Cómo es.** Compose `guias-ej-n5-11` con base (`postgis/postgis:18-3.7`), sistema (`dotnet/sdk:10.0.403`: compila la API, el panel y la semilla de EJ-N4.10 por ruta relativa desde el `.slnx`, sin copiar código) y navegador (`playwright:v1.62.1-noble` con `npx playwright@1.62.0 run-server`). Cliente `Microsoft.Playwright` 1.62.0 (por `Microsoft.Playwright.NUnit` del props; el props no cambió). `PageTest` con `ConnectOptionsAsync` al servidor remoto; «Guardar» por `GetByRole`; los campos por etiqueta. Categoría `E2E`.

**Turno:** 1303, prioritario, i9dev, 2 CPU / 4 GB, tarea 189. Pedido a las 14:37:01, en cola por carga (23,6 de 24 hilos), activo a las 14:42:38, cerrado «terminado» a las 15:01:50 (≈ 0,32 h). Sin ryuk ni socket.

**Al terminar:** `down -v`. Ningún contenedor, red ni volumen `guias-ej-n5-11*` quedó. Los `guias-g2b-ci-*` y `guias-g7-*` que siguen son de otras unidades y fases.

**Para la mesa (U-N5.5):**
1. «Verlo fallar» en un E2E ya tiene salida: el paso 4 de la `SALIDA.md` (la API apagada).
2. «Al recargar la consulta» se resolvió consultando la API (`GET api/tramos?ruta=RN9999`): la lista del panel de EJ-N4.10 muestra datos de ejemplo.
3. El código es fijo (`RN99990040`) con base nueva por `up`. El rojo del código repetido sirve a T-N5.5.4 (estado compartido entre corridas).
4. La espera del circuito (`AbrirAsync`: el primer `JS.RenderBatch` del WebSocket `/_blazor`) existe porque el panel no publica un testigo. Que el caso falle sin ella está SIN VERIFICAR: no se corrió así.

**Decisiones técnicas (se avisan):**
1. **La base en memoria** (`tmpfs`) en mi corrida, con un override fuera de `RG/`. El primer `up` con volumen se cortó: «pg_ctl: server does not shut down» a los 60 s, con el equipo cargado. Igual que en EJ-N4.10. El `compose.yaml` del ejemplo sigue con el volumen en `/var/lib/postgresql`.
2. **La corrida con `apagar-api` se repitió desde cero.** En el primer intento, el número de proceso era el de la subshell y la API siguió viva. Se corrigió `sistema.sh`; la `SALIDA.md` lo declara.
3. **Servidor 1.62.0 con la imagen 1.62.1.** La documentación oficial pide que la versión coincida con la de las pruebas. Las dos usan la revisión 1234 de Chromium.

**Para la presidencia:** EJ-N5.11 no entró en `Ejemplos/README.md` ni en `Ejemplos.sln`. Son archivos comunes y las tres unidades corren en paralelo.
