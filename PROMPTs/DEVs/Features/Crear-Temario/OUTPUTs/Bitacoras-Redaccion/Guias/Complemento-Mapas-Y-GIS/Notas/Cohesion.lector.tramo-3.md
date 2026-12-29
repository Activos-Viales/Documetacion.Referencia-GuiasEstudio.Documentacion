Lector, tramo 3 de 3 (carta 037 §3.1; despacho 1163 §2) · 2026-12-10 · sin editar. Antes: TR §1, §2, §4; PLAN §4.2; Aplicacion-Cruces; Pendientes-Presidencia-MAP; Costura.barrido.

# Cohesión · Mapas y GIS · U-N9.4, U-N9.5

| # | Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | V1 | U-N9.4:L2145 | «no es una decisión del organismo ni de quien pidió» | «no es una decisión del organismo» (despacho §4) |
| 2 | REM | U-N9.5:L8, L777 `#u-n13-8`; L403 `#t-n13-8-1` | `grep -rn 'id="u-n13-8"\|id="t-n13-8-1"' BR/Guias/ --exclude-dir=Notas`: 0 (guía 7, parte 2) | Sin enlace, «A CONSTRUIR», hasta la pasada de la parte 2 (decisión 4) |
| 3 | REM | U-N9.5:L57, L67 | `![…](Ejemplos/Complementos/Mapas/EJ-N9.8-…/capturas/…png)` | Ruta relativa desde el documento en `RG/Guias/`; si no, V4 rojo |
| 4 | REM | U-N9.4:L2263 (comentario), L2328 | «Etapa 6: enlace a ID-3 por id»; L2328 da `Integracion/ID-3-…/sistema/` sin enlace | Enlace al `README.md` de ID-3 y «ID-3 (marco §6)» |
| 5 | NE | U-N9.4:L27, L87 → L723 | GeoJSON se usa desde la apertura y se define en T-N9.4.7; RL-4 (T-N9.4.1, .3, .5) no llega | Una línea en «Qué es» (la de TR §2: «el formato de texto en que viaja la capa») y remisión |
| 6 | NE | U-N9.4:L46, L110 → L471 | Playwright se define en T-N9.4.6: «una herramienta que maneja un navegador desde un programa» | Definirlo en el primer uso |
| 7 | NE | U-N9.5:L13 vs TR §1 (RL-6) | pide T-N9.4.1, .3 y .6; RL-6 da .1, .3 y .5; L563 remite a T-N9.4.7 | Alinear L13 con RL-6, o sumar T-N9.4.6 a RL-6 (ERR) |
| 8 | PAR | U-N9.4:L519 (5.999) · U-N9.5:L225 (6.659) | dos `captura.cjs` enteros: «el lector no lo escribe» | Remitir a `RG/` por ruta (carta 026 §3, l. 3) con 2 líneas sobre `pagina.route`; igual `servir.mjs` (U-N9.4:L310, U-N9.5:L625) y `generar.py` (U-N9.5:L127) |
| 9 | PAR | U-N9.5:L49 ← U-N9.4:L459; U-N9.5:L445 ← U-N9.4:L702 | las mismas citas «Offline use is not permitted…», «Bulk download…»; «desde aquí, la política de teselas», dos veces | U-N9.5 deja una cita y remite a T-N9.4.6; el segundo «desde aquí» sale |
| 10 | VOC | U-N9.5:L798, L763 | «"Observación" y "clasificación" son nombres de este ejemplo» | El marco §9 define «Hallazgo» (E5); decir «observación = hallazgo» o usarlo. También «bache» (U-N9.5) frente a «bacheo» (U-N9.4) |
| 11 | VOC | U-N9.5:L88, L565 vs U-N9.4:L87, L106 | «el fondo de la oficina», `?fondo=oficina` (F1 de EJ-N9.8) / «el fondo de OSM», `?fondo=osm` (F2 de EJ-N9.6) | En la prosa, «el fondo de OSM»; el parámetro de `RG/` no se toca |
| 12 | NE | U-N9.4:L723, L1159 | «Lab-Documentos, la guía de estilo de API REST» | Decir que es un repositorio público (`VIS`) |

## PEND

- **T-N9.5.1 de más de 30.000** (31.141, de `###` a `###`, fuera del código): vigente. Con la fila 8 baja a unos 24.500. U-N9.4 no tiene ninguna sección de más de 30.000: la mayor es T-N9.4.7, con 28.788.
- **La cláusula de Google, SIN VERIFICAR:** vigente también en U-N9.4:L465 («Las condiciones de Google no se abrieron para esta sección»).
- **Apertura de U-N9.4, L15 (1328):** hecho («tras la baja, la API trae 1 tramo y el mapa dibuja 1»).
- **`VIS` y `related`:** no están en este tramo.
- **V2:** 0 coincidencias en los dos capítulos, fuera de los comentarios. «SDD estándar»: 0.

**Los tres más graves:**
1. La fila 1: vocabulario de la bitácora que llegaría a `RG/`.
2. Las filas 3 y 2: V4 en rojo si no se tocan.
3. La fila 5: la ruta de la PPS no recibe la definición de GeoJSON.
