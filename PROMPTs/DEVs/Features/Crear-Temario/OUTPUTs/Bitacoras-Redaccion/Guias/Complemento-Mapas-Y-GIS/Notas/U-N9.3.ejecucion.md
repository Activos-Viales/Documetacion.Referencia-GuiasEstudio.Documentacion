Método: ejecutor del capítulo (carta 019 §2.2; despacho 1150), fase 1150, tanda 2
Fecha-hora: 2026-12-09T13:10-03:00
Quién: ejecutor de U-N9.3

# U-N9.3 · ejecución

Carpeta: `RG/Ejemplos/Complementos/Mapas/`. Los dos AC, corridos con turno (prioritario, 2 CPU, 4 GB), rama con QGIS.

| Ejemplo | Tema | Estado | Salida | Turnos |
| --- | --- | --- | --- | --- |
| EJ-N9.4 | T-N9.3.1–2 | **corrido, rc 0** | `EJ-N9.4-QGIS-Dos-Cuentas/SALIDA.md`, `capturas/tramos-en-qgis.png` | 1268–1270 (1.ª, error del guion), 1271–1273 (final) |
| EJ-N9.5 | T-N9.3.3–4 | **corrido, rc 0** | `EJ-N9.5-Capa-Publicada/SALIDA.md`, `capturas/capa-publicada.png` | 1274–1276 |

Cómputo: unos 6 min de turno. Digests: PostGIS `sha256:d15ce495…1269`, QGIS `sha256:6d433106…284c` (3.44.16).

**Decisión técnica (se avisa):** los dos corren sobre el esquema del caso (`"Tramos"`, EF Core), no sobre la tabla `tramo` de EJ-N9.2 y EJ-N9.3, porque EJ-N5.13 (1221) e ID-3 (1159) aplican su SQL sobre ese esquema. La base se arma por ruta, sin copiar: cuentas y esquema de EJ-N5.8 (con el disparador de fecha y autor), zonas y rutas de EJ-N2.12; se suman la geometría (como EJ-N2.10) y la baja (como EJ-N2.11). La ficha de capa de U-N9.2 dice «tabla `tramo`»: la mesa lo explica en una línea.

**Para la mesa de escritura:**
1. Cuentas: `tramos_tecnico` (rol `tramos_qgis`: alta; línea, código y ruta; no borra) y `tramos_consulta` (sólo lee). La tabla «qué puede cada una» sale de la base (paso 2).
2. **QGIS le pregunta a la base:** con el técnico no ofrece borrar; con consulta, `layer not editable`. Progresiva y firma ajena: QGIS las acepta y la base las rechaza al guardar (`permission denied`).
3. Autor: `tramos_tecnico` con la hora del servidor; el alta no cambia. Mecanismo «la base los pone», ILUSTRATIVO (P-14 abierta).
4. La app no mueve la línea (42501), pero su alta sigue con INSERT sobre la tabla entera (límite de EJ-N2.10).
5. La regla: `ST_CoveredBy` en un disparador, 23514 para técnico, app y administración; apagada (con ROLLBACK), la línea entra. Cita abierta de la referencia en `SALIDA.md`; la versión del manual, SIN VERIFICAR.
6. Capa publicada = vista `capa_tramos`: 3 frente a 4 de la tabla; no se edita (55000). Incompleto y largo en m.
7. Edición simultánea en QGIS: guardan los dos, queda la última.
8. Para la 1221: `EJ-N9.5-Capa-Publicada/src/capa-y-reglas.sql`, reaplicable; pide `"Geometria"` y las cuentas de `EJ-N9.4…/db/`.
9. Sin hacer: la geometría de un elemento (el bacheo no la tiene) y el cruce con una capa externa.

**Lo público:** en las `SALIDA.md` no están las líneas del lanzador; el envoltorio quedó en el scratchpad. Claves inventadas por corrida, fuera de `RG/`; `.env.example` sin valores. `RG/…/Mapas/` sin commit.

**Cierre:** `docker ps --filter name=guias-`: 0 contenedores míos; ningún volumen `guias-ej-n9*`.
