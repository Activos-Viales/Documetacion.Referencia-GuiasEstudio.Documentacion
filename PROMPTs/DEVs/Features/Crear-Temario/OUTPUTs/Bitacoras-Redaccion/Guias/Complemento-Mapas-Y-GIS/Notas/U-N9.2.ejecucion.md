Método: ejecutor del capítulo (carta 019 §2.2; despacho 1150), fase 1150, tanda 1
Fecha-hora: 2026-12-09T12:40-03:00
Quién: ejecutor de U-N9.2

# U-N9.2 · ejecución

Carpeta: `RG/Ejemplos/Complementos/Mapas/`. Todo AC, corrido con turno (prioritario, 2 CPU, 4 GB).

| Ejemplo | Tema | Estado | Salida | Turnos |
| --- | --- | --- | --- | --- |
| EJ-N9.2 | T-N9.2.1–3 | **corrido, rc 0** | `EJ-N9.2-Largo-En-Metros/SALIDA.md` | 1256 (1.ª), 1257 (final) |
| EJ-N9.3 | T-N9.2.4 | **corrido, rc 0**; es la sonda de QGIS | `EJ-N9.3-KMZ-En-QGIS/SALIDA.md` y `capturas/red-en-qgis.png` | 1258–1263 (intentos), 1264 y 1265 (final) |
| EJ-N9.10 | T-N9.2.5 | **corrido, rc 0** | `EJ-N9.10-Leer-KMZ/SALIDA.md` | 1266, 1267 |

Cómputo: unos 6 min de turno en total. Los intentos de EJ-N9.3 fallaron por el guion (banderas de PyQGIS, estilo embebido y un cierre con falla de segmento), no por la imagen. El volcado de memoria que dejó uno se borró.

**Sonda de QGIS (decisión 2): pasa. Rige la rama con QGIS.** `qgis/qgis:3.44.16-noble`, digest `sha256:6d433106…284c`: `qgis_process --version` da 3.44.16, rc 0. El guion PyQGIS abre `red.qgs`, pega como `tecnico` contra la base `guias-ej-n9-3-pg` y exporta un PNG de 900×600 con 71 colores. La consulta da capa, autor `tecnico` y fecha. Sin pantalla, sin red (sólo el 127.0.0.1 de la base) y sin teselas.

**Para la mesa de escritura:**
1. SRC ILUSTRATIVO, el heredado (4326 → 5348), sobre la línea de EJ-N6.6. `RN99990020` mide 0,05385 grados en 4326, 5.095,457 m en 5348 y 5.094,459 m con geography. Por progresivas, 12,5 km: la diferencia es T-N9.2.2, y el ejemplo no elige la regla.
2. Con 4326, `ST_DWithin(…, 20)` son 20 grados: un punto a 799 m «pasa».
3. Fallas: tipo y SRID equivocados dan 22023. **La línea sin SRID (0) entra** y queda con 4326, como en EJ-N2.10.
4. El KMZ lo abre GDAL **LIBKML**: una capa de tipo mixto, que QGIS parte en `PointZ` y `LineStringZ`. Al pegar con altura, PostGIS rechaza: «Geometry has Z dimension but column does not». Qué hace con la altura el «Pegar» del escritorio queda SIN VERIFICAR.
5. EJ-N9.10 lee el KMZ con `System.IO.Compression` y `System.Xml.Linq`, sin ninguna biblioteca nueva. Npgsql llega con `Npgsql.EntityFrameworkCore.PostgreSQL`, porque el repo no fija Npgsql suelto. Con la cuenta de la aplicación da 42501. Pruebas: 10 en verde.

**Para EJ-N9.4 (tanda 2):** se puede reusar el patrón de EJ-N9.3:
- la base en segundo plano y QGIS con `--network container:`;
- credenciales sólo por `PGUSER` y `PGPASSWORD`;
- en PyQGIS, `Qgis.SublayerQueryFlags(...)` y `proyecto.clear()` antes de `exitQgis()`;
- `--ulimit core=0` y `PYTHONDONTWRITEBYTECODE=1`.

**Lo público:** en las `SALIDA.md` se quitaron las líneas del lanzador (host y carga). El envoltorio de `correr-con-turno.sh` quedó en el scratchpad, fuera de `RG/`. `RG/…/Mapas/` queda sin commit, para la presidencia.

**Cierre:** `docker ps --filter name=guias-`: 0 contenedores. No quedó ningún volumen `guias-ej-n9*`.
