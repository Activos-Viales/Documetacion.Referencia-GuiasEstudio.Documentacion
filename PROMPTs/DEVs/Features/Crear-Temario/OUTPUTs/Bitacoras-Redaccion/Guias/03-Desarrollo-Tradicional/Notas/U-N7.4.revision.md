# U-N7.4: mesa de revisión (fase 1151, 2026-12-09)

Voces: V-AGI (no escribió), V-EDL y V-NOV. Líneas de `U-N7.4.md` a las 14:46.

**Contraste.**
- `SG` y Bogard: páginas abiertas hoy. Las citas y los títulos coinciden.
- `GJ`: `git show 19fa5b9:…/guia-organizacion-proyecto-jira.md`. L70, L72 y L76 coinciden.
- El Plan: coincide con `FPT` L451-453, 588-589, 650-652, 674-677, 1555-1567 y 1732-1733, con `PA` L239 y L280, y con `PC` L255 y L339-342.
- HC-2 y el diccionario: coinciden con CDE §3.2 y §4.3.
- Mapa-simple, en recortes del PNG de `RG/`: están las cuatro citas, «necesariamente» incluida.
- Los tres bloques de `TAREAS-HC-2.md`: `diff` 0. Los tramos de `SALIDA.md` son iguales al original.
- Las remisiones coinciden con el catálogo.
- Nombres privados y hosts: 0. Anclas de bitácora fuera de comentario: 0. Enlaces a otra guía, con «etapa 6».
- **Sin P0.**
- Largo: 4.123 / 15.317 / 17.177 / 11.620. No hay alarma (carta 026, l. 13).

**G1/G2:** pasan, salvo H3, H5, H7 y H11. La revisión de EJ-N7.9 llega con el commit de la presidencia.

**G4 (V-AGI, lectura crítica, PP-2):**
- Historia y tarea se separan bien (T-N7.4.2, dos «qué no es»).
- Pero «tarea» tiene tres sentidos sin aclarar: la tarea del Plan, la *Sub-task* y la «Tarea técnica» de `GJ` (H1, H5).
- La pregunta de T-N7.4.1 casi no separa lo funcional de lo técnico: un novato puede contestar «el funcional».
- Hito y tarea, Daily y Review: fuera de este capítulo. No aprueba ni rechaza.

## Hallazgos

**H1 · P1 · T-N7.4.1, parte 2 (bloque 2) y parte 6 (cita de `GJ` L76); T-N7.4.2, parte 2, «qué no es».** `GJ:L70` rotula la *Task* «(Tarea técnica)», y L76 clasifica «es una Tarea técnica» lo que esta guía llama trabajo técnico sin historia. En el capítulo, la «tarea técnica» es la *Sub-task*. La cita de L76 llega sin aviso, y la pregunta 4 de T-N7.4.1 lleva ahí. N7 §4 (L233) pide «dos sentidos que no se mezclan». → Después de la cita, una línea: en `GJ`, la «Tarea técnica» es la *Task*, que acá es trabajo técnico sin historia, y la tarea técnica de esta guía es su *Sub-task* ([T-N7.4.2]). Decirlo también en el «qué no es» de T-N7.4.2.

**H2 · P1 · T-N7.4.3: parte 1, segundo «qué no es» de la parte 2 y antipatrón «porción gigante».** El Plan llama «**porciones verticales**» a la parte de cada practicante: «El trabajo se reparte por porciones verticales» (`FPT:L451`), y la porción A, la red, junta varios casos de uso (`FPT:L677`). El capítulo cita la frase sin esas palabras, dice «son exactamente eso» y después que la porción vertical no es la porción A. Quien abra el Plan lee lo contrario, y la porción A también contesta la pregunta identificadora. → Decirlo: el Plan llama así a la parte de cada practicante, y esta guía, como `MR` §9 (L246, L257), llama porción vertical a una funcionalidad. Cambiar «son exactamente eso» y el antipatrón.

**H3 · P1 · Apertura y T-N7.4.2, parte 4: «pasa V1 a V8».** t6 a t8 no tienen «Está hecha cuando», y t8 remite a «—». V5 («Cada tarea dice cuándo está hecha») y V8 («Cada tarea remite, por id») no se cumplen al pie de la letra. `SALIDA.md`, pasos 6 y 9, mira sólo t1 a t5 y los ejemplos, y escribe «5 de 5» sin decir el recorte. → Darles cierre a t6 a t8 y remisión a t8, o limitar V5 y V8 a «cada tarea por capa» y decirlo en `SALIDA.md`. **Pendiente de corrida** (presidencia).

**H4 · P2 · t7 (T-N7.4.2, parte 4, sección 3).** «integrarla en una rama corta» pone HC-2 entera en una rama. Choca con «≤ 8 h» (`FPT:L1732`), con el criterio de la parte 2 (la tarea que no cabe en 8 h se parte), con el «Bueno» de la parte 6 y con `TR` §4 (L109). → Cada tarea, en su rama corta con revisión ([T-N6.1.2]); t7 comprueba el arranque desde cero con todo integrado. Cambian el documento y el bloque citado. **Pendiente de corrida.**

**H5 · P2 · Siglas sin remisión (carta 026, l. 9).**
- C1, C3 y C4: aparecen desde la parte 3 de T-N7.4.1 y no remiten a `#mr-contextos`.
- I2 e I4: no remiten a `#mr-incrementos`.
- «Bloques 1 y 2» (L218): sin explicación.
- «tarea n del Plan» (L6) y «período» (L190): no remiten al glosario de `MR`, que los define (L262-L263).

→ Remitir en el primer uso.

**H6 · P2 · T-N7.4.2, parte 5, pregunta 3.** La pista «V3, V5 y V6» da una respuesta parcial. La lista «Base de datos / Backend / Frontend» tampoco pasa V1 (no nombra la historia), V2 (no están dominio ni aplicación) ni V8. → «la lista de verificación del anexo, V1 a V8».

**H7 · P2 · T-N7.4.2, parte 4 (L258-262): la orden de repetir.**
- `TEMARIO` «el temario de las guías» no está en `RG/`: `VIS` L14 da público sólo `RG/`. El lector no puede correr el paso 10b.
- `CASO` aún no está en `RG/`.

→ Decir qué pasos necesitan cada archivo y marcar el 10b como control de quien construyó el ejemplo, o apuntarlo a un archivo publicado.

**H8 · P3 · T-N7.4.3, parte 3, párrafo C1.** «La porción es la unidad de trabajo en las dos líneas» va sin ancla; `RN8` §5 dice que C no trae «asignación». → Rotularlo «criterio de esta guía», o dejar sólo la remisión a U-N8.1.

**H9 · P3 · T-N7.4.1 (L64) y T-N7.4.2 (L220): la remisión a `#mr-lineas`.** `MR` §7 (L190-192) todavía dice que C «parte del mismo descenso» y que «la misma historia se vuelve una especificación»: el puente que saca la decisión 5. → Remitir sólo a U-N8.1, y avisar a la presidencia para la errata de `MR` §7.

**H10 · P3 · V-NOV, en el documento citado.** «confirma una sola vez» (t2), «matriz criterio → caso» (t6) y «mapeo, migración, clave foránea» (t3) quedan sin explicar. → Una línea cada uno en «Qué muestra» (U-N2.1, T-N5.6.1).

**H11 · P3 · Apertura, «Qué deja».** Empieza con un sustantivo, y `PL` §4 y `TR` §0 (V-ACA) piden un verbo observable. → «Partir una historia del caso en su lista de tareas por capa: …».

**H12 · P3 · T-N7.4.2, parte 4: la salida de V3.** El conteo suma «Los seis» en cada criterio. Basta una tarea que diga «Los seis» para pasar V3 (R2), y V3 no tiene control, como sí lo tiene V6. → Una línea: t4 y t5 cuentan en los seis; decide la lectura del compañero.
