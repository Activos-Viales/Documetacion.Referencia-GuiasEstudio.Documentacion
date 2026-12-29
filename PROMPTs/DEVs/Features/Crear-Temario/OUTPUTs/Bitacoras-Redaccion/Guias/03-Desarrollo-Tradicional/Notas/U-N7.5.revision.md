# U-N7.5 · revisión (fase 1151, carta 019 §2.4)

2026-12-09. Voces: V-AGI (revisor técnico que no escribió), V-EDL, V-NOV. Las líneas son de `U-N7.5.md`.

**Lo que se contrastó.** `SG`: el HTML se bajó otra vez (200, 34.943 B), y las 10 citas aparecen literales, 1 vez cada una; «Definition of Ready», 0. `FPT`: 12 citas, contra L266-L312, L566-L568, L612-L632, L860-L880, L1390, L1555-L1564, L1784 y L2363. EJ-N7.2: 5 citas; MoSCoW 5/2/2/1; HEAD 19fa5b9, carpeta en 82b2fe1. EJ-N7.8: la tabla es igual a la del documento (diff de las 37 filas), y las 4 órdenes, corridas otra vez con GNU awk (`env -i`), dan la salida de L151-L168 con rc 0. EJ-N7.6, paso 14: igual a `FPT:L1557-L1564`. La cita de EJ-N5.9 está en 8c097dc. EJ-N7.1: los textos de L188 se ven en el PNG (paso 5 en el medio a la derecha; el recuadro «vivo» abajo a la derecha) y en R5 L53 y L78. MR §1 y §4, bien. «Con C» sin bajada, como `RN8` §5. No se nombran SAER, SIGMAVIAL, `IDEA` ni hosts. Las anclas de la bitácora van sólo en `<!-- etapa 6 -->`. Largos: 3.585 / 23.302 / 13.791 / 13.872. G1 pasa, salvo H8; el render del mermaid de L22-L31 queda SIN VERIFICAR. G2 pasa, salvo H10.

**G4, lectura crítica (PP-2; no aprueba ni rechaza).** La lectura sale en H2. Los pares de TR §9.5: historia y tarea, bien (L211); Daily y Review no están en el capítulo; hito y tarea, ver H2.

## Hallazgos

**H1 · P1 · Contradicción en lo que necesita un ítem de los Bloques.** Ancla: L127, L213 y L240 (T-N7.5.1) frente a L270, L348 y L376 (T-N7.5.2). T-N7.5.1 cita D.2 y da por bueno que cada ítem de los Bloques tenga «el título». T-N7.5.2 cita la tarea 2 («con su título y su criterio principal», `FPT:L566-L568`) y pide los dos. Las filas 10-25 de EJ-N7.8, que T-N7.5.1 presenta como la lista modelo, no cumplen la lista de T-N7.5.2. Dirección: en T-N7.5.1, cambiar el par bueno y la lista por «título y criterio principal (tarea 2)», y decir en la parte 4 que EJ-N7.8 trae sólo títulos y que el ejercicio de L304 completa el criterio principal. Que EJ-N7.8 sume el criterio principal o cambie la etiqueta de su columna lo decide la presidencia.

**H2 · P2 · G4: faltan vecinos en los «qué no es».** Ancla: L54 y L401. La pregunta de L50 sale del paso 7 del mapa, y el lector puede responderla con «Sprint Backlog» (paso 10 del mapa) o con «hoja de ruta»: la tarea 4 llama así a esta misma lista (`FPT:L615`), y el glosario del Plan la define como otra cosa (`FPT:L2361`, A.2). En L401 falta el hito: a las 68 h hay uno, la geometría integrada, que no es incremento. Dirección: sumar en L54 una frase sobre el Sprint Backlog ([T-N7.6.3](#t-n7-6-3)) y otra sobre la hoja de ruta del Plan; sumar en L401 «tampoco es un hito» ([T-N7.7.1](#t-n7-7-1)).

**H3 · P2 · El 3.º incremento muestra menos de lo que da el Plan.** Ancla: L446 y las filas 18-25. `FPT:L879` demuestra además las «capas publicadas de los elementos», la «capa de cruce y archivo KMZ en QGIS» y el completado y la corrección de código desde QGIS. Ni la fila ni el backlog los traen. Dirección: citar la fila del Plan textual, como la del 1.º, o declarar que es un resumen. Los ítems que faltan en EJ-N7.8 van a la presidencia, que también vuelve a verificar su `SALIDA.md`.

**H4 · P3 · La orden 4 lee números en la prosa.** Ancla: L146. En la fila 33 lee «Bloques 1 a 3» como los ítems 1 y 3, y de «1 a 25» sólo toma los extremos. Una dependencia «Bloque 3» en la fila 20 haría fallar la orden aunque esté bien, y un rango «1 a 40» en la 32 pasaría sin aviso. Dirección: una frase con lo que la orden no detecta (rangos y texto). En el ejemplo, la columna sólo con números, a la presidencia.

**H5 · P3 · Un «por eso» que no sigue.** Ancla: L276, «Por eso, para la PPS, es opcional». La marca no se deduce de que `SG` no nombre la DoR: la fija la ficha (`ART:L988`, «DoR opcional»). Dirección: «La ficha de la unidad la marca opcional», con el ancla en un comentario de etapa 6.

**H6 · P3 · Los wireframes se descartan con un motivo que no alcanza.** Ancla: L372. El punto 3 ordena cuándo se construye la pantalla; no dice nada del diseño previo. Dirección: rotular el motivo como criterio de esta guía con su razón propia, o dejar «wireframe, si el ítem tiene pantalla».

**H7 · P3 · V-NOV: términos sin explicar.** Ancla: OpenStreetMap (L102), KMZ (L112 y L114), PostgreSQL + PostGIS (L433). Dirección: una frase en el primer uso de cada uno o la remisión a MR §9 (que ya trae «KML y KMZ»).

**H8 · P3 · Enlaces a la sección equivocada.** Ancla: L13, «§3.2» enlaza a `#cde-historias`, que es la §3; L496, «8.4» enlaza a `#g3-pruebas`. Dirección: escribir «§3» en L13 y usar `#g3-pruebas-4` en L496.

**H9 · P3 · Carta 026, líneas 5 y 9.** Ancla: L276, la fecha de consulta en el texto (ya está en L245); L70-L74 usan C3 y C4 antes de la explicación de L76. Dirección: quitar la fecha de L276 y mover L76 antes de la tabla.

**H10 · P3 · G2: ejemplos sin revisión.** Ancla: L186-L188, L427 y L82. EJ-N7.1 (`02-Mapa-Conceptual/`), EJ-N7.8 y EJ-N7.6 todavía no tienen commit en `RG/` (git status: sin seguimiento). Dirección: la presidencia fija la revisión al hacer el commit de la fase; el aplicador no hace nada.

Ningún P0: no se nombra ninguna fuente privada, no hay salidas predichas (las de L151-L182 se reprodujeron) y todo AC tiene su `SALIDA.md`. Ningún hallazgo pide una corrida con contenedor; H3 y H4 piden volver a verificar EJ-N7.8 con awk, y eso es de la presidencia.
