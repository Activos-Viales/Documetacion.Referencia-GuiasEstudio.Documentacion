# Anexos/Listas-De-Verificacion/ · aplicación (fase 1160, unidad 3)

Fecha: 2026-12-09, 21:02. Sin cómputo. Con Edit sobre `BR/Piezas/Anexos/Listas-De-Verificacion/README.md`. Las copias `Guia-2-Pruebas.md` y `Guia-5-SDD.md` no se tocaron.

**Hallazgos.**
1. **P3, «se copian sin cambiarlas»: aplicado.** Ahora dice: «Las casillas se copian de las guías sin cambiarlas; los encabezados pierden sólo las siglas de fuentes, que fuera del tema no se explican».
2. **P3, las copias envejecen: aplicado** como comentario para la cohesión, al final del README: volver a copiar las listas desde los capítulos finales y compararlas casilla por casilla, sin los comentarios; lo esperado es 0 diferencias. Sin número de fase, porque el archivo va a `RG/`. El método de la comparación es el de la revisión: cortar por `### T-` y tomar el último bloque «**Lista de verificación**» del tema.
3. **P3, V-NOV, casillas con pasos en inglés: sin cambio**, como propone la revisión. Si la cohesión suma enlaces al glosario, van en el README de la carpeta y no casilla por casilla.

**Comprobaciones.** Los 43 ids de las dos listas pasan `grep '^#\{2,3\} <id>' BR/Guias/*/U-*.md`. El README no tiene ids. El barrido sin comentarios no encuentra bitácora, hosts ni `ART` L….

**Caracteres finales** (`wc -m`): `README.md` 1.286 (antes, 1.040); `Guia-2-Pruebas.md` 14.333 y `Guia-5-SDD.md` 10.884, sin cambios.

**Cierre de la fase (despacho, «Al terminar no queda nada encendido»).** A las 20:58, `docker ps --filter name=guias-` muestra `guias-id1-4b-integracion-run-…` (levantado hacía 4 minutos) y `guias-id1-4b-db-1` (7 minutos, *healthy*). Ninguno es de la 1160: esta fase no levantó nada, no tuvo turno ni corrió `docker run` ni compose. No se tocaron, y el volumen `guias-ia-modelos` tampoco.
