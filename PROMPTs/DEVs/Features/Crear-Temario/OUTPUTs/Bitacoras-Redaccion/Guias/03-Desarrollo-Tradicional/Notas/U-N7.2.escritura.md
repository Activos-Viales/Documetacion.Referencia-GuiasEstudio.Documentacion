# U-N7.2 — notas de la mesa de escritura (fase 1151, 2026-12-09)

Voces (TR §0): V-AGI (técnica), V-EDM, V-ACA, UX, V-NOV.

**Caracteres (`wc -m`, con comentarios).** Apertura 4.989 · T-N7.2.1 12.348 · T-N7.2.2 11.619 · T-N7.2.3 12.111 · total 41.067 (más la nota de redacción de las tablas). Las tres secciones caen dentro de 11.000–26.000 (carta 026, l. 13).

**Verificado.** 95 textos «…»: 74 literales en sus fuentes (Plan completo, CDE 0.2.0, MR, `EG` @ `82b2fe1`, `SG` HTML bajado hoy, 200, 34.943 bytes, EJ-N7.5/7.6); los 21 restantes son títulos, ejemplos malos o buenos rotulados «redacción de esta guía» o la visión de EG con las negritas quitadas. Ausencias (carta 019 §6): «visión» como palabra entera en `Final-Plan-Trabajo.md`: 0 (regex con bordes de letra; «supervisión», «previsión» no cuentan); «Product Goal»: 0. `SG` sin scripts ni menú: *vision* 0 (la única coincidencia del HTML es «Revision» del menú). El texto dice «en su texto», no «no existe».

**Lo que `PL` no resolvió.**
- Las preguntas de `ART` de T-N7.2.1 («¿Qué problema…?») y T-N7.2.3 («¿…objetivo del producto…?») contienen el término (G1). Van reformuladas en negrita; la de `ART` queda como pregunta del paso (diagrama de la apertura, EJ-N7.6). La revisión (G4) lo mira.
- EJ-N7.6 atraviesa el capítulo: va como «ejemplo base» (PL §4), y cada parte 4 muestra sólo su paso.
- El Plan no pide un documento «problema/visión/Product Goal»: se ubican en la documentación de la tarea 1, junto a la minuta (criterio, rotulado).

**V-NOV marcó y quedó.** «etapa» con tres sentidos (hoja de ruta, recorrido T-N7.1.4, I0–I7): bloque en la apertura. «objetivos de producto» del Plan frente a Product Goal: tercer «qué no es» de T-N7.2.3. *feature*, ABM, SDD, PPS y QGIS, definidos en su primer uso. «SAER» con la cita corta del Plan (decisión 3).

**Decisiones técnicas (se avisan).**
1. Condiciones de quien pide (propio, abierto, sin proveedor) frente a decisiones del equipo: criterio de esta guía.
2. El compromiso es un corte del mismo Product Goal, no un segundo objetivo: criterio.
3. Fila E4 de T-N7.2.1 («sin proveedor» se comprueba en parte con el arranque desde cero): criterio, rotulado.
4. Línea «Con C»: contraste con la tabla B ↔ C por [U-N8.1] (etapa 6), sin bajada a spec (decisión 5).

**Para la presidencia (no va al texto).**
- **Error en EJ-N7.6, paso 1, y en «Fuentes» del README de EJ-N7.5:** la cita «El organismo necesita reemplazar su sistema vigente, el SAER…» está en el Plan §1, Introducción (`Final-Plan-Trabajo.md:L90-L91`), no en §2.1; §2.1 dice lo mismo con otras palabras (L133-L137). El capítulo cita §1. Corregir el ejemplo cambia su `sha256`: hay que rehacer la verificación de `SALIDA.md`.
- Los diagramas mermaid no se renderizaron (sin contenedores): SIN VERIFICAR hasta publicar (1165), como las anclas.
- La revisión de EJ-N7.5/7.6 en `RG/` se fija con el commit de cierre; el texto usa el `sha256` de cada `SALIDA.md`.
