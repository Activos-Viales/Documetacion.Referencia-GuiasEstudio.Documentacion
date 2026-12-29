# 02-Mapa-Conceptual/Mapa-Simple.md · revisión (unidad 1, fase 1160)

Voces: un revisor de la especialidad (Scrum y la guía 3) que no escribió, V-EDL y V-NOV. Cubre G1 y G3, y G4 como lectura crítica. El umbral es PROPUESTA (PP-2). Sin cómputo: no levanté nada.

**Lo que medí, sin contenedor (`python3 -I` con el PIL del host):**
- `CT/INPUTs/mapa-simple.bmp`: 25.145.382 bytes (`stat`).
- `RG/02-…/mapa-simple.png`: 378.996 bytes. Su sha256 empieza con `576bb461c3c55ca9`.
- Las dos imágenes miden 2732 × 3068, y `ImageChops.difference(...).getbbox()` da `None`: son idénticas píxel a píxel.
- La razón entre los dos tamaños es 66,3, así que «unas 66 veces» es correcto.

**Lo que leí en la imagen.** Miré la imagen completa y cuatro franjas horizontales al 60 %: y 0-800, 700-1500, 1400-2200 y 2100-3068.
- Coinciden con la imagen los pasos 1 a 5 y 7 a 10, sus preguntas, «Paso 4: Descubrir funcionalidades», los recuadros del paralelo, del hito, del paso 5 y de la «Dependencia mutua», y la vuelta «se realimenta».
- **La ausencia del paso 6:** en las cuatro franjas no aparece un rótulo «Paso 6». Coincide con la nota de escritura, y la afirmación del texto se sostiene con dos lecturas independientes.

**Las remisiones, contra la guía 3:**
- T-N7.6.3 (L273) y T-N7.5.2 (L334) existen y corrigen lo que el texto dice.
- T-N7.6.4 (L11) dice que el mapa «no dibuja este evento».
- T-N7.1.3 usa el recuadro del paso 5, y T-N7.4.1, el del paralelo.
- `Ejemplos/03-Tradicional/EJ-N7.6-Descenso-Vial/` existe.

**El resto:**
- 10 ids, todos escritos. `README.md#mc-metodo` existe.
- No se nombran ni la persona ni el repo privado. Las citas de la devolución van en un comentario.
- 8.663 caracteres.

## Hallazgos

**MS-1 · P3 · G3 · §3 (L72).** Falta la corrección principal de U-N7.6: «la pregunta del paso 8 omite el porqué […] y la pregunta del paso 10 deja el objetivo afuera» (U-N7.6 L81). La pregunta guía de L116 la usa: «Te muestran el paso 8 del mapa (EJ-N7.1). ¿Qué le agregarías a su pregunta?». La página da la del objetivo dentro del Sprint Backlog, pero no la del porqué. *Dirección:* sumar «la pregunta del paso 8 no pregunta por qué vale la pena el período ([T-N7.6.1])».

**MS-2 · P3 · G4 · §1, «El original».** El mapa mezcla varias metodologías, y el mismo mapa lo dice en su recuadro del hito: «El hito (Milestone) no pertenece específicamente a Scrum. Es un concepto de gestión de proyectos, PMBOK, PRINCE2, metodologías tradicionales». Eso le explica al novato por qué la guía 3 lo corrige contra la Scrum Guide. Hoy la página dice «resumen del ciclo de desarrollo», y §2 cita el hito sin ese origen. *Dirección:* una oración en §1: «mezcla Scrum con conceptos de la gestión de proyectos, como el hito». La procedencia en la devolución («ahí fusioné varias metodologías», L23) va sólo en el comentario de etapa 6.

**MS-3 · P3 · carta 026 §3, línea 8 · L28.** «que GitHub no muestre el BMP original es SIN VERIFICAR» habla de un archivo que, como la misma página dice, no está en el repositorio. Al lector no le sirve, y es un aviso de construcción. *Dirección:* sacar la cláusula y dejar «La copia se hizo para que el mapa se pueda ver en el navegador». Si se quiere conservar el dato, va a las notas.

**MS-4 · P3 · G3 · §3 (L72), Daily.** «el período tiene una reunión diaria que el mapa no dibuja» vale para Scrum, pero T-N7.6.4 dice que «El Plan de Trabajo no tiene esa reunión diaria» y que la reemplaza una rutina de sesión. El lector de la PPS puede leer que su período la tiene. *Dirección:* «Scrum pide una reunión diaria que el mapa no dibuja; la guía 3 dice qué la reemplaza en la PPS ([T-N7.6.4])».

**MS-5 · P3 · V-NOV · §2 (L37).** La lista de cajas del centro trae once nombres en inglés seguidos: Sprint Planning, Review, Retrospective, Backlog Refinement… Sólo algunos se explican después. *Dirección:* después de la lista, una línea: «los nombres en inglés son los de Scrum; la guía 3 explica cada uno», con remisión a U-N7.6.

## Quedan para la presidencia
Nada: no hay BLOQUEO. El PNG estaba en `RG/` al abrir la fase (commit `7cbcc15`).
