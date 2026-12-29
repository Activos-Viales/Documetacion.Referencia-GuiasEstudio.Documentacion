# U-N9.1 · revisión (fase 1150, tanda 1)

Mesa de revisión (carta 019 §2.4; despacho 1150; carta 026 §3). 2026-12-09. Voces: V-GIS (no escribió), V-EDL, V-NOV. Se contrastó con: `Piezas.md`, `README.md` y `SALIDA.md` de EJ-N9.1 (búsquedas re-corridas hoy con GNU grep y con ugrep), `PC` L221-L235, `PG` L86-L94, `PA` L225 y L239, `FPT`, `S:` L37, `MR`, `ART` L1346-L1356, `VIS`, el Profile y `PL` §7 y §9. Sin P0.

## Hallazgos

1. **P1 · la búsqueda 4 se encuentra a sí misma.** Ancla: T-N9.1.1 parte 4 (L87-L91); `SALIDA.md` §2, §3 y §4. Hoy `grep -rln "tile.openstreetmap.org" Ejemplos …` da `rc=0`: encuentra `EJ-N9.1-Piezas/SALIDA.md`, que trae la orden escrita. Con la carpeta en el commit, el lector no reproduce el `rc=1`, y los guiones de captura de EJ-N9.6 y EJ-N9.8, que cortan ese servidor, también lo van a nombrar. Dirección: buscar sólo en código (`--include=*.ts --include=*.js --include=*.razor --include=*.cs --include=*.html`) o buscar la llamada a `tileLayer(` con esa URL. Es una corrida nueva: pendiente de corrida.
2. **P1 · «el Plan pide un solo análisis».** Ancla: T-N9.1.2 L158 y pregunta 1 (L217); T-N9.1.3 segundo bloque (L293-L295) y antipatrón (L365); `Piezas.md` §3. El Plan dice otra cosa: el organismo podrá «hacer análisis más complejos con otros datos» y «tratamientos más avanzados» desde QGIS (`FPT` L147-L149), y «las cláusulas comprueban que el acceso y el cruce son posibles; el análisis lo hace el organismo» (`FPT` L1533-L1534). Dirección: el sistema no construye análisis: la prueba 9 sólo exige que el cruce sea posible, y el análisis, incluso el avanzado, lo hace el organismo en QGIS. Sacar «análisis territorial avanzado» de «lo que no entra». Las escuelas salen del Plan (`FPT` L149), así que no son ILUSTRATIVO.
3. **P2 · el contraste va mal marcado.** Ancla: L289, L301 y L390. El visor sale de una fuente (`S:` L37), así que no es ILUSTRATIVO (`PL` §7: «no sale de una fuente»). `MR` L63 lo nombra «el sistema de referencia», y `ART` L1346 pide clasificarlo. Dirección: «el visor del sistema de referencia», sin nombre propio, repo ni enlace, con remisión a `MR` y sin la marca. Lo confirma la presidencia, que tiene el aviso de la escritura.
4. **P2 · el control de tipos es del Bloque 2.** Ancla: T-N9.1.1 parte 3, fila E2 (L60). El Plan dice: «Bloque 1, el mapa; Bloque 2, el control de tipos» (`FPT` L291-L292; también L1155 y L1264). Dirección: corregir la fila.
5. **P2 · `tramos_qgis` no es una cuenta.** Ancla: L202-L213, L221, L327 y L379. Es un rol `NOLOGIN` (`esquema.sql` L83), y los técnicos entran «con una cuenta individual» (`FPT` L139). Dirección: «el rol `tramos_qgis`, del que son miembros las cuentas de los técnicos (U-N9.3)». Ajustar también la pista de la pregunta 3.
6. **P2 · la revisión `8c097dc` no trae EJ-N9.1.** Ancla: L16, L137, L256, L392 y L329-L341. Según `SALIDA.md` §1, la carpeta está «sin commitear». Además, la búsqueda 7 da hoy 7 líneas en 6 archivos, porque se sumaron EJ-N9.2 y EJ-N9.3. Dirección: citar el commit de la presidencia al cerrar la fase y volver a correr la 7 (pendiente de corrida). Mientras tanto, decir «búsquedas sobre `8c097dc`».
7. **P3 · «Servicio de mapas» es una cuarta clase.** Ancla: L74 y L322, contra la casilla «una sola clase: API de mapas, GIS o ninguna» (L385). Dirección: «API de mapas (el servicio del fondo)», o decir en T-N9.1.1 que «servicio de mapas» es la misma clase.
8. **P3 · versiones.** Ancla: la tabla de L321-L327 escribe «QGIS 3.44 LTR» (el texto fija 3.44.16, L170), y la fila de NetTopologySuite va sin versión. Las dos contradicen el antipatrón de L113 y la casilla de L384. Leaflet 1.9.4 se ancla sólo en el repo. Dirección: poner las versiones en la tabla y en `Piezas.md` (presidencia), y anclar Leaflet en la fuente oficial con fecha (G2).
9. **P3 · siglas y términos (V-NOV; carta 026, líneas 7 y 9).** Ancla: L65, L182 y L313, «C1: B y C no cambian la clasificación». No hay diferencia, y B y C no se explican. También faltan glosas para NuGet, SQL y ASP.NET Core. Dirección: quitar las tres frases de C1 y glosar los tres términos en su primer uso.
10. **P3 · las órdenes (carta 026, línea 11).** Ancla: L80-L88, L197-L210 y L332-L338. La salida muestra `rc=…`, pero la orden no lo imprime. Dirección: `grep … ; echo "rc=$?"`, como en `SALIDA.md`.
11. **P3 · Google Maps se ancla sólo en el Plan.** Ancla: L299-L301. Es una afirmación sobre las condiciones de un tercero. Dirección: citar las condiciones oficiales de Google Maps Platform con fecha. No pude leer la cláusula: la extracción vino truncada [SIN VERIFICAR].
12. **P3 · para la presidencia: a `VIS` le faltan `S:` y `MAP`.** `TR-C-MAP` §3 los cita, y la ejecución midió hoy `S:` privado y `MAP` público. Además, «dos caminos, criterio de esta guía» (L289) sale de `MAP` §4 (K13). Dirección: sumar los dos a `VIS` y rotular «patrón del esquema general, con las piezas del caso».

## Lo que se comprobó y está bien

- Las citas del Plan coinciden con su texto: `PC` L221 y L233-L235, `PG` L88, L91-L92 y L94, `PA` L225, el punto 1 de terminado (`PA` L239) y Google (`FPT` L2191-L2193).
- Las búsquedas 2, 3, 5, 6, 8 y 9 se reproducen.
- La tabla del capítulo es igual a `Piezas.md` §1.
- Anclas entre guías con `<!-- etapa 6 -->`; sin hosts ni anclas de la bitácora; todas las preguntas con pista.

## G4 (lectura crítica, umbral PROPUESTA)

Las preguntas identifican el concepto sin nombrarlo, salvo la de T-N9.1.3, que es la de `ART`. El riesgo para el novato es el hallazgo 2: aprende que el proyecto «no analiza», cuando lo que no hace es *construir* el análisis.

## Fuentes abiertas hoy (R3)

- postgis.net: las dos frases citadas coinciden.
- docs.qgis.org/3.44, «Introducing GIS»: la definición citada coincide.
- qgis.org/resources/roadmap: «Currently available binaries: LTR 3.44.16 and Latest 4.4.0.»; la 3.44.17 está anunciada para el 2026-12-18.
- leafletjs.com: la frase citada coincide.
- leafletjs.com/install.html: «Leaflet 1.9.4 is the last 1.x release».
