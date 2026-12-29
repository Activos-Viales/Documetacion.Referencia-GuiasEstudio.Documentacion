Método: revisor de costura, sin cómputo (carta 027 §2.2; despacho 1234), grupo G11 · 2026-12-09

# Costura G11 · revisión (U-N4.4, U-N4.5, U-N4.6)

**Veredicto: OBSERVADA** por una marca de otra fase en U-N4.4 L359 (abajo). Lo demás está conforme.

**Remisiones (lista):** no hubo nada que editar. U-N4.4 L1843 (hoy L1935), baja frente a borrado con U-N2.5: el ejecutor ya la resolvió y es correcta. Cotejada con `DarDeBajaTramo.cs` L11 y `Caso-De-Estudio.md` L209. El digest de U-N4.5 L22 es el de G5. `<rev>` (U-N4.5 L26) y el hash (U-N4.6 L92, U-N4.4 L23) se ponen al hacer el commit. Las 9 remisiones por id que no existen en la guía 1 apuntan a otras guías y llevan `<!-- etapa 6 -->`.

**Pendientes:** las 10 filas de la nota se cotejan con la lista (1146, 1214 y 1215). Son 8 hechas y 2 no hechas con motivo válido. U-N4.5 L57 ya no da salida de `NotAuthorized` sin corrida. El texto final del ejecutor dice «9 hechos y 4 sin hacer»; la nota tiene 8, 2 y 3 avisos: error de conteo, no de contenido.

**Cotejo de código y salida:**
- U-N4.6: `ultimo-tramo.js` y `UltimoTramo.razor` del capítulo son iguales a `RG/` (`diff`, sin contar la línea de ruta). Los bloques de las L200, L226, L257 y L271 están en `SALIDA.md`. La huella `vqetzeaf1n` aparece 3 veces en el capítulo y 3 en `SALIDA.md`, y `zn5iyrx0gt` ya no aparece. `RN99990020` está en L94 y en `UltimoTramoTests.cs` L38 y L48.
- U-N4.4: cada línea de los bloques `text` está en los `SALIDA.md` de EJ-N4.13, EJ-N4.6, EJ-N4.20 o EJ-N4.7. Incluye los pasos 15 y 16 y el paso 6 de EJ-N4.6. En EJ-N4.13 y EJ-N4.6 el ejecutor sólo tocó `SALIDA.md`: el código copiado no cambió.
- `RG/` de EJ-N4.18, EJ-N4.13 y EJ-N4.6: el `grep` de bitácora da 0.

**Marcas de otra fase que quedan:**
1. **U-N4.4 L359:** «La corrección del ejemplo está pendiente de corrida, y esta sección se actualiza con ella» («Ripio» y «Tierra» en `AltaDeTramo.razor` de EJ-N4.13; viene de `U-N4.4.escritura.md` §2). Ni la lista ni la corrida la cubren, y corregirla pide cambiar el código y volver a correr el paso 5, o que la presidencia decida dejar el ejemplo como está con el aviso, borrando la frase. No es de forma: no la toqué. **A la presidencia.**
2. **U-N4.5 L456:** «que se construye en la ola 3». El despacho se la asigna a G12: no la toqué. Al cerrar esta revisión seguía en el texto. Reemplazo sugerido (`H-1.aplicacion.md` §1): «([H-1](#h-1)), que se construye en I5».
3. Para el barrido, sin cambio: U-N4.4 L702, «Foco y Escape: A CONSTRUIR en este ejemplo», coherente con L512. El Escape de EJ-N4.20 sigue SIN VERIFICAR, como manda la lista 1215.

**Avisos del ejecutor que comparto:** el comentario de `DarDeBajaTramo.cs` e `ITramoRepository.cs` («no se da de baja») frente a «no se puede borrar» del caso es de G10 y de la cohesión.

**Al cerrar:** `docker ps --filter name=guias-` no muestra nada de G11 (corren `guias-n421-panel`, `guias-n215-pg` y `guias-n414-sdk`, de otros grupos). La red `guias-g11-red` ya no existe.
