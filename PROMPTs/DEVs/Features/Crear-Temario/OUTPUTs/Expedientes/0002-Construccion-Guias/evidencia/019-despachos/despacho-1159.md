# Borrador del despacho de la fase 1159 (anexo de la carta 019) — 4d, ID-3 y PdC-5

- **Pieza:** la integración ID-3, «el tramo en el mapa» (E1 → E3, I6), y PdC-5, sin `TR` propio. Rigen `ART` §7 (I6, L1479; PdC, L1500), `NI` §3.1 (L143: «`ID-3` es EJ-N9.I con su base. Ambos parten de `ID-1`»), §4.2 (I6) y §6 (PdC-5), `PLAN` §5.6 y `TR-MAP` = `BR/Guias/Complemento-Mapas-Y-GIS/Trazado.md` §3 (EJ-N9.I va en `RG/Integracion/ID-3-Tramo-En-El-Mapa/`), §8 (tanda 4) y §9.
- **Mesa del caso** (`ART` §3.3, etapa 4): V-COO, V-NET, V-QA, V-OPS y V-GIS.
- **`RG/`** está en la rama local `construccion/escritura`. Plantilla: PL 0.4. Notas en `BR/Guias/Complemento-Mapas-Y-GIS/Notas/ID-3.<rol>.md`.
- **La regla del largo:** las 13 líneas de la carta 026 §3, que leés entera.

## Lo que ya está y la fase usa (`ls` al abrir; si falta, BLOQUEO)

- **De la 1156:** ID-1 en `RG/Integracion/ID-1-Compromiso-Desde-Cero/` y la etiqueta del incremento que fije la presidencia (punto 2).
- **De la 1150 (pendiente hoy):** EJ-N9.4 a EJ-N9.7 en `RG/Ejemplos/Complementos/Mapas/`, EJ-N9.I en `RG/Integracion/ID-3-Tramo-En-El-Mapa/`, y U-N9.3 y U-N9.4 escritos.
- **De la guía 1 (existen):** EJ-N2.10, EJ-N2.11, EJ-N2.12, EJ-N4.20 y EJ-N4.21 en `RG/Ejemplos/01-Clean/`; U-N2.2, U-N2.5, U-N2.6, U-N4.4, U-N4.6 y U-N4.10.
- **De la 1148 (en curso):** EJ-N6.10, EJ-N6.11 y EJ-N6.12, y U-N6.5 (la restauración de I6).
- **De la 1221 (G2-b):** EJ-N5.13 en `RG/Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/` y U-N5.4.

El código de la guía 1, EJ-N6.11 y EJ-N9.I se reusan por ruta relativa, sin copiarlos.

## Los roles (propuesta; tarifa de la base: 250 + 80 + 45 + 30, y PdC-5, 100)

1. **Constructor de ID-3** (cómputo; carta 019 §2.6, con la autorización de §2.2). Completa `RG/Integracion/ID-3-Tramo-En-El-Mapa/` sobre EJ-N9.I y la base de ID-1, en el orden de I6 con la errata de `TR-MAP` §9: U-N9.3 → U-N4.6 → U-N4.10 → U-N9.4.
   - `compose.yaml` con `name: guias-id3`: `db` (`postgis/postgis:18-3.7`, volumen en `/var/lib/postgresql`, nunca en `…/data`, healthcheck con `pg_isready`), con la geometría (EJ-N2.10), la baja lógica con autor (EJ-N2.11), las cuentas técnico y consulta (EJ-N9.4) y la capa publicada (EJ-N9.5), por ruta; `api` (la capa en GeoJSON) y `panel` (el mapa de EJ-N9.6 y EJ-N9.7, con la costura de EJ-N4.21).
   - Puertos `127.0.0.1:8090` (API) y `8091` (panel): ID-1 usa 8080 y 8081, y la 1157 puede tenerlo levantado.
   - `pruebas/probar.sh` y `SALIDA.md`, con la corrida desde cero: alta por la API, edición como técnico (QGIS o su plan B), consulta con autor y fecha, baja lógica, la capa y el mapa, y el respaldo y la restauración sobre `guias-id3` (U-N6.5; EJ-N6.12 se remite).
   - El mapa de las corridas automáticas va sin capa de teselas: ninguna corrida pide teselas a `tile.openstreetmap.org` (`TR-MAP` §9). El fondo OSM entra sólo por opción, con la atribución visible.
   - Nota: `Notas/ID-3.construccion.md`, de 3.000 caracteres como máximo.
2. **Constructor de PdC-5** (cómputo; después del 1). En `RG/Integracion/Pruebas-De-Concepto/PdC-5-Tramo-En-El-Mapa/`, con `README.md` y `SALIDA.md`. Valida EJ-N9.I con EJ-N2.10, EJ-N9.4 a 9.7 y EJ-N5.13 (`NI` §6). Levanta ID-3 desde cero con otro proyecto (`-p guias-pdc5`, puertos 8092 y 8093).
   - **Lo que la pasaría sin validar** (`NI` §6): «una capa cargada a mano». La prueba no siembra el tramo: lo da de alta por la API, lo edita como técnico y lo da de baja, y mira el GeoJSON y las líneas de Leaflet en el navegador; que tras la baja no está en la capa ni en el mapa, y que sigue en la base con autor y fecha (SQL).
   - **La falla provocada:** el panel apuntado a un GeoJSON fijo. Da rojo, y el rojo va en `SALIDA.md`.
   - Corre las pruebas de EJ-N5.13 (`[Category("Base")]`, `ConnectionStrings__TramosPruebas`) contra `guias-pdc5`.
   - Nota: `Notas/PdC-5.construccion.md`, de 3.000 caracteres como máximo.
3. **Escritor de la parte del caso** (sin cómputo; empieza con el 1 y termina después del 2).
   - El `README.md` de ID-3: qué demuestra (E1 → E3), cómo se levanta (órdenes de `SALIDA.md`), qué capítulo enseña cada pieza, por id, y la línea de estado.
   - En `CDE` (`BR/01-Marco-De-Referencia/Caso-De-Estudio.md`), sólo la fila I6 de §2 y un bloque nuevo con las historias de I6, «dadas», con criterios: geometría, mapa, edición desde QGIS con autor, baja lógica y cuenta de consulta. Sin fuente del organismo, ILUSTRATIVO.
   - Nota: `Notas/ID-3.caso.md`, de 2.000 caracteres como máximo.
4. **Revisor** (un agente; voces V-GIS, V-QA y V-NOV). Contrasta todo con `ART` §7, `NI`, `TR-MAP`, las `SALIDA.md` y `VIS` (G2 con SDK fijo y G3). Comprueba que una capa cargada a mano hace fallar a PdC-5. G4, lectura crítica con umbral PROPUESTA (PP-2). `Notas/ID-3.revision.md`, de 6.000 caracteres como máximo y hasta 12 hallazgos (P0 a P3).
5. **Aplicador.** Como la carta 019 §2.5: si un hallazgo pide una corrida nueva, la marca «pendiente de corrida». `Notas/ID-3.aplicacion.md`, de 3.000 caracteres como máximo.

## Imágenes y paquetes (todas en i9dev)

- `postgis/postgis:18-3.7` (`sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`), `mcr.microsoft.com/dotnet/sdk:10.0.403` (`sha256:212fe4cb…`) y `mcr.microsoft.com/dotnet/aspnet:10.0.14` (`sha256:1a48394b…`);
- `node@sha256:1314fb30…` (22-alpine, Node 22.23.5), para el paquete de Leaflet 1.9.4 de EJ-N4.21 (`npm ci`);
- `mcr.microsoft.com/playwright:v1.62.1-noble` (`sha256:dcc5531e…`), el navegador de PdC-5, con `playwright-core` 1.62.1, como `EJ-N4.21/navegador/viaje.cjs`.
- Paquetes: los de `RG/Directory.Packages.props`. Ninguna otra imagen; si falta, BLOQUEO.

## El cómputo (~0,5 CPU-h)

- Cada compose va con un solo turno: `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,2,4,now()+interval '45 minutes','1159 ID-3 compose')` (y `'1159 PdC-5'` para el 2), con `Infra/Infra/herramientas/infra-db/infra-db.sh`; después `docker compose -p guias-id3 up -d --build`, las pruebas, `docker compose -p guias-id3 down -v` e `infra.cerrar_turno(<id>)`. (`-v`: ninguna otra fase usa ese volumen).
- Los `docker build` y `docker run` sueltos (el navegador, `npm ci`) van con `Gestion/herramientas/infra-db/correr-con-turno.sh`. El navegador se une con `--network guias-pdc5_default`.
- Nombres con el prefijo `guias-id3` o `guias-pdc5`. Nunca un contenedor ajeno: `guias-id1-*` es de la 1157.
- **Al terminar no queda nada encendido.** Cada ejecutor corre `docker ps --filter name=guias-id3 --filter name=guias-pdc5`, frena sólo lo suyo y lo dice en una línea de su nota.

## Reglas

- En `RG/` no va nada de la bitácora (fases, turnos, ids K-/P-, anclas `PA:`/`PC:`, que van a las notas); la orden, como la correría el lector. Ningún secreto: `.env` fuera del repo y `.env.example`.
- Las fuentes privadas no se nombran (carta 019 §1, regla 5); antes de citar un repo, `VIS`.

## Las decisiones de quien pidió (10:2x)

- **P-2 (QGIS), sin respuesta.** Con OK: `qgis/qgis:3.44.16-noble` por digest, `QT_QPA_PLATFORM=offscreen` y el guion PyQGIS de EJ-N9.4, que edita como técnico contra `guias-id3`. Sin OK (plan B, `TR-MAP` §9.6): la edición que haría QGIS se reproduce en SQL con la cuenta técnico, con el `.qgs` de EJ-N9.4; QGIS va SIN VERIFICAR.
- **P-3:** sin Testcontainers. **P-1, P-4, P-6 y P-7** no tocan la fase. **P-5:** G4 sigue PROPUESTA.

## Cotejo, al final (`ART` §7, `NI` §3.1, §4.2 y §6; `TR-MAP` §3 y §8)

- ID-3: EJ-N9.I (AC; el código, de la 1150; la integración con su base y la captura G2, de esta fase), EJ-N2.10 y EJ-N2.11 (guía 1), EJ-N9.4 a 9.7 (1150), EJ-N4.21 (1147), EJ-N6.12 (1148, remitido) y EJ-N5.13 (1221).
- PdC-5: AC, esta fase.
- Lo que queda para otra: I7 (el tramo incompleto; el KMZ de EJ-N9.3 y EJ-N9.10, en la rama que no se integra) y la «señal horizontal» del terminado de I6 (`PC:L399`), que no tienen ejemplo en ID-3.

## Decisiones de la presidencia (9/12 11:5x), que rigen sobre lo de arriba

1. **1159 ← 1221** ya está en la base.
2. **ID-3 parte de ID-1 en I5** (etiqueta `id1-i5`, de la 1157). La base ya tiene 1159 ← 1157.
3. **`CDE`:** ni la 1156 ni la 1157 lo editan. La baja lógica la hace el nivel 2, ILUSTRATIVO, y va a las notas para `CDE` 0.3, no al archivo.
4. **La referencia de U-N9.4 a ID-3:** la cambia el aplicador, sólo en el bloque marcado (excepción a la regla 2, como en la 1215).
5. **I7 y la señal horizontal quedan fuera de ID-3:** se confirma.
6. **La errata de I6** (`ART` L1479: U-N9.3 → U-N4.6 → U-N9.4; esta fase sigue `ENM-E` E9) va a la errata 2.1.3, y la suma la presidencia.
7. **QGIS:** `qgis/qgis:3.44.16-noble`, `sha256:6d433106ecc274c1adf1269529377036b11e66b58083972f030e3f362edb284c`, en i9dev. **El compose de ID-3 toma sus puertos por variable**, con 8090 a 8093 por defecto. La 1150 usa los suyos (18080 a 18089) por variable, así que no chocan.
8. **Todo turno de esta fase va con `prioritario`** (presidencia, 10/12 00:4x). Vale también para los `docker build` y `docker run` sueltos de `correr-con-turno.sh`, con la forma `correr-con-turno.sh workspace-dev-9d prioritario <cpus> <ram_gb> <horas> "<nota>" -- …`. El repo y las imágenes están sólo en i9dev. Con `liviano` el turno puede caer en otro host y no corre nada: le pasó a la 1350.
9. **La 1390 corre en paralelo con esta fase**, de 01:00 a 02:45. Rehace I5 de ID-1 desde cero (puertos 8080 y 8081, proyecto propio), PdC-1 y PdC-4.
   - No choca con ID-3 (8090 a 8093) ni con PdC-5.
   - La 1390 puede tocar `README.md`, `INSTALACION.md` y `SALIDA-I5.md` de ID-1 en el árbol.
   - La etiqueta `id1-i5` no se mueve hasta que cierre la presidencia, así que ID-3 parte del código de la etiqueta (`git archive id1-i5` o `git show id1-i5:…`), no del árbol.
   - Esta fase no toca nada de ID-1.
