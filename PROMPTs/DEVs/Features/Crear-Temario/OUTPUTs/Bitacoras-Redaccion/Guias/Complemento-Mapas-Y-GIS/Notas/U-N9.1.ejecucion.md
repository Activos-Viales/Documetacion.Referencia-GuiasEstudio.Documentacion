# U-N9.1 · ejecución (fase 1150, tanda 1)

Ejecutor de la carta 019 §2.2, con el despacho 1150. 2026-12-09, 12:20 a 12:25.

## Ejemplos

| Id | Estado | Carpeta (`RG/Ejemplos/Complementos/Mapas/`) | SALIDA.md | Turno |
| --- | --- | --- | --- | --- |
| EJ-N9.1 | AC, construido | `EJ-N9.1-Piezas/`: `README.md`, `Piezas.md` (la tabla), `SALIDA.md`. Sin `src/` ni `tests/`: es sin código | sí: el commit y 8 búsquedas `grep` que comprueban la columna «Dónde está» (8/8 como dice la tabla) | **ninguno: no corrí ningún contenedor**. Las búsquedas son lectura en el host, sin docker |

No hay E ni ID-n en este capítulo. `docker ps --filter name=guias-ej-n9-1`: 0; no queda nada encendido.

## Para la escritura

- **Forma de un ejemplo sin código** (`TR-C-MAP` §10, ajuste 4 de `PL`): el archivo (`Piezas.md`) más la salida que lo comprueba (`SALIDA.md`, búsquedas con `rc`). Las búsquedas 3 y 4 sólo muestran que EJ-N4.21 no tiene fondo todavía: el fondo lo prueba EJ-N9.6.
- **La tabla** sigue la de `MAP` L56-L66 con el dominio reemplazado (K13): 7 piezas (Leaflet 1.9.4, teselas OSM, componente `MapaTramo`, API .NET, NetTopologySuite + Npgsql NTS, PostGIS `18-3.7`, QGIS 3.44 LTR), clase API de mapas / GIS / ninguna, necesidad, capa del esquema, ruta en `RG/` y «qué no es». Esquema mermaid instanciado, con QGIS colgado de la base («por los datos»). Lo que no entra: geocodificación, *routing*, análisis avanzado, otra base espacial (N9 §1.4).
- **Decisión técnica (aviso):** el contraste del visor actual del organismo (`S:` L37) va **genérico e ILUSTRATIVO**, sin nombrar el sistema: «visor de otro sistema, Leaflet + `esri-leaflet` contra un servidor ArcGIS». Medí `S:` con `ls-remote` (2026-12-09 12:1x): `Activos-Viales/Documentacion-Relevamiento.SigmaVial.Documentacion` **no responde = privado**, y no está en `VIS` (no lo sumé: `VIS` no es archivo de mi rol). La escritura decide si nombra el sistema; el repo no se cita. `MAP` (`IN/`) está en `Activos-Viales/Documetacion.Referencia-GuiasEstudio.Documentacion`, que **responde = público**, pero el ejemplo no lo cita (K13: el patrón).
- **El Plan** se cita textual, sin ancla (carta 019 §5): «sin excepciones: lenguaje, marco de trabajo y librería de mapa»; QGIS «integrado por los datos, no por código»; visualizador «sin análisis ni edición»; QGIS: técnicos «crean y corrigen la geometría», el organismo «consulta y analiza la base» (`PC` L221 y L235; `PG` L88 y L94).
- **Fuentes web abiertas hoy** (extracción automática; la mesa las reabre si las cita): leafletjs.com, «Leaflet is the leading open-source JavaScript library for building powerful interactive maps.»; postgis.net, «PostGIS is the open-source spatial extension for PostgreSQL.». qgis.org no trae una definición en la portada (sólo «QGIS is a public project hosted on QGIS.org, licensed under GNU GPLv2+…»): para QGIS usé la del glosario del Plan, «SIG libre (GPL)».
- Caracteres (`wc -m`): `Piezas.md` 7.046, `README.md` 1.671, `SALIDA.md` 4.715.
