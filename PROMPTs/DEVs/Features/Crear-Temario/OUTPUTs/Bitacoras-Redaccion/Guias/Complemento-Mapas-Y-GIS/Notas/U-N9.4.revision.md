# U-N9.4 · revisión (fase 1150, tanda 3)

Mesa de revisión (carta 019 §2.4; despacho 1150; carta 026 §3). 2026-12-09. Voces: V-GIS (no escribió), V-EDL, V-NOV. Cotejo: los 23 archivos que se pegan son iguales a los de `RG/` y las 14 salidas salen de las dos `SALIDA.md`. Las citas del Plan coinciden con `FPT` y `PC`. También coinciden, abiertas hoy, las 8 de la política de teselas, las 5 de RFC 7946 y las 2 de MapLibre. Las 11 de la referencia de Leaflet coinciden con la fuente de la 1.9.4 (`leaflet-src.js`). Coinciden además `LD@82b2fe1`:L125, la captura 2, la licencia BSD-2 y los datos de EJ-N9.5. Las anclas existen; falta `u-n9-5`, que es de la tanda 4. El bloque EJ-N9.I queda pendiente (decisión 4). No hay P0.

## Hallazgos

1. **P1 · RFC 7946 dice más de lo que se le atribuye.** Ancla: T-N9.4.7, parte 2, bloque 3 (L710, L712). «GeoJSON ya no lo permite» es falso: §4 admite otro SRC «where all involved parties have a prior arrangement». Lo que se quitó fue «the use of alternative coordinate reference systems», no «el miembro `crs`». Dirección: «GeoJSON fija WGS 84 y ya no prevé declarar otro SRC; otro sólo por acuerdo previo, que el caso no usa», con las citas exactas. Ajustar también L1073 y L1085.
2. **P2 · Falta la orden del paso 3 de F1 (026, l. 11).** Ancla: T-N9.4.7, parte 4, paso 3 (L1036). El texto no dice cómo se obtiene la capa invertida ni cómo reemplaza al fixture. `SALIDA.md` no registra el `dotnet run` con el cambio ni la copia. Además, L32 dice `.capa-invertida.geojson`, pero la corrida pisó `fixture/capa.geojson` y lo restauró con `cmp` (L384, L518). L128 pega `"tipo":rc: 0`. Dirección: pendiente de corrida, para la presidencia: capturar las dos órdenes y corregir L32. Mientras tanto, el texto da las órdenes tal como se corrieron.
3. **P2 · Una corrida sin captura, y la historia del ejemplo en el texto (026, l. 8).** Ancla: T-N9.4.6, parte 2, bloque 4 (L448), «falló con 2». Esa primera versión de la prueba no está en la «Salida completa». Dirección: sostenerlo con el bundle, que trae los dos comentarios (`dist/mapa.js`, L3817 y L4417), y pasar a las notas la historia de la prueba.
4. **P2 · La sección A no sigue la plantilla ADR.** Ancla: T-N9.4.5, parte 4 (L2102-L2148) y parte 7 (L2197). `U-N1.7` (L468-L510) ya trae «Deja de valer si» y «Pruebas que la sostienen», y su `estado` toma tres valores. Dirección: usar «Deja de valer si» en lugar de «Cuándo cambiar (propio de esta sección)». Sumar «Pruebas que la sostienen», con lo que hoy dice L2150. Dejar `estado: aceptada` y marcar ILUSTRATIVO fuera del campo.
5. **P2 · `tsconfig.pruebas.json` no es «el de la costura».** Ancla: T-N9.4.1, parte 4 (L335). El `diff` con EJ-N4.21 quita `noEmit: false`, `rootDir` y `outDir`, porque las pruebas las arma esbuild. Dirección: ponerlo como `diff`, con su ruta (026, l. 2).
6. **P2 · C1 a C5 no se explican (026, l. 9).** Ancla: primer uso, L74. CTX-EXISTENTE no se usa nunca. Dirección: una línea en «Para quién» con los cinco contextos, o una remisión por id al marco, §3.
7. **P3 · Párrafos «En C1» que dicen que no hay diferencia (026, l. 7).** Ancla: L1477, que sólo dice eso: sale. L464, L727 y L2096 dicen «no hay diferencia» y después la describen. Dirección: «En C1 la diferencia está en…», o quitar el párrafo.
8. **P3 · Términos sin glosar en su primer uso (V-NOV).** Ancla: «anfitrión» (L54), «bundle» (L77), «acuse» y «capa de interop» (L93-L94), «digest» (L44, L85) y «callback» (L448). Dirección: una frase en cada primer uso, o la remisión por id a U-N4.10, y llevarlos al glosario.
9. **P3 · La prohibición de Google se da como un hecho.** Ancla: T-N9.4.6, parte 2, la respuesta en negrita del bloque 3 (L440). Las condiciones de Google no se abrieron (R3). Dirección: «según el Plan, con Google no se permite», o abrir las condiciones oficiales y citarlas con su fecha.
10. **P3 · Una ausencia dicha de más (carta 019 §6).** Ancla: T-N9.4.4, L1457, «el único "estado" que aparece es el catálogo del bacheo». El caso también usa «Estado del código» (L79, L99…). Dirección: «el único dato llamado estado es el del bacheo (L212, L259)».
11. **P3 · «Funciona con los dos» sin la salvedad.** Ancla: L1598 y L2044, y el diagrama de la apertura (L23-L29). Con Leaflet, la prueba sólo registra las llamadas: bUnit hace de JavaScript y no se dibuja nada. El diagrama muestra un cableado que ningún ejemplo arma. Dirección: decir en L1598 «bUnit registra las llamadas; el dibujo es EJ-N9.6 y EJ-N9.I», como ya hace L1993, y rotular el diagrama: «lo que arma EJ-N9.I».
12. **P3 · «Dónde» no da la revisión (G2).** Ancla: L85 y L1637. `RG/…/Mapas/` está sin commit. Dirección: la presidencia hace el commit y el aplicador agrega la revisión.

## G4 (lectura crítica, umbral PROPUESTA; no aprueba ni rechaza)

Probé las 19 preguntas identificadoras sin sus títulos. Dieciséis llevan al concepto. Quedan débiles tres:
- T-N9.4.5, bloque 2: «¿Qué licencia tiene cada una…?» contiene el término, «licencia».
- T-N9.4.4, bloque 1: mezcla el mecanismo, que es el estilo, con el alcance, que es la Etapa 2.
- T-N9.4.6, bloque 3: «copiándolos de un mapa ajeno» anticipa la respuesta.

## Largo y V-NOV

Medí con `wc -m`: 5.092 · 26.262 · 22.351 · 26.714 · 20.142 · 9.836 · 25.410 · 14.584 · 679. Son las cifras de la escritura. La alarma de la línea 13 está justificada en sus notas. Los hallazgos suman menos del 2 %. V-NOV además: el «Cómo se corre» local de L105 necesita un Chromium que `playwright-core` no instala. Hay que decirlo, o remitir a los contenedores.

No verifiqué: la página *Install* de Leaflet, la LICENSE de MapLibre ni la página de derechos de OSM.
