# U-N4.2 · Aplicación (fase 1147, cap. 34)

2026-12-09 · aplicador (carta 019 §2.5). Sólo Edit sobre `U-N4.2.md`. Sin corridas.

| H | P | Qué se hizo |
| --- | --- | --- |
| 1 | P1 | **Pendiente de la presidencia**: unificar el 422 con campo (`errors` en EJ-N4.10/14, `Extensions["dato"]` en EJ-N4.11/20) y fijar el dueño. Marca HTML en T-N4.2.3, pregunta 2. |
| 2 | P2 | Aplicado: «seis de las siete respuestas» (L60 enumera 7). |
| 3 | P2 | Aplicado: el 5.º criterio da 400 salvo el código (422); `SinPermiso` anclado a la matriz (fila «Dar de alta un tramo»); quedan sin criterio sólo indisponible e inesperado. |
| 4 | P2 | Aplicado: la captura es la del paso 9 (`SALIDA.md` L573-L580, de 0 a 5), rotulada como contra la API; el paso 4 queda nombrado como «sin API». |
| 5 | P2 | Aplicado en texto: antipatrón en la parte 6 de T-N4.2.3 con la cita de MS-FV (verificada hoy, «Display validation messages»). Cambiar el `@if` del aviso: **pendiente de corrida**. |
| 6 | P2 | Aplicado: pregunta de `ART:L861`, con «la persona de carga» (vocabulario de la guía) en lugar de «el usuario de carga»; el «dónde» pasó a la respuesta. |
| 7 | P3 | Aplicado en T-N4.2.2 y T-N4.2.3: `EmptyState` (L194-L195, L202-L203) como lo visible y `_announcement` (L166-L167) como el anuncio; región viva L17. Líneas verificadas con `git show 1f02f40`. |
| 8 | P3 | Aplicado: bloque `diff` con las líneas antes y después. Son **12**, no 10 (2 + 8 + 2, `diff` contra EJ-N4.19). CSS: «después de `.badge` (L204 del cascarón)», no «al final». |
| 9 | P3 | Explicado como inferencia, SIN VERIFICAR, con la cita de MS-FV (verificada hoy, «Add validation through `EditContext`»). Sumar `NotifyValidationStateChanged`: **pendiente de corrida**. |
| 10 | P3 | Aplicado: `ACT-05` = QA (`Actores.md` L32) y `CTX-1` = web y cliente interactivo (`Contextos.md` L26), entre corchetes y en las fuentes. |
| 11 | P3 | Aplicado: `DOC-UX` presentado en su primer uso y en cada parte 7; §15.5.1 quitada (no se cita, y L129 está dentro de `FLU-ALTA-TRAMO.md`, que no se edita sin `RG/`); NUnit 4.3.2 y bUnit 2.15.2 en la apertura, de `Directory.Packages.props` (2026-12-08). |
| 12 | P3 | Sin cambio en el capítulo (no cita ese bloque). **Pendiente de corrida**: alinear `RN12340010` / `RN99990040` en la prueba sin API (`SALIDA.md` L279, L334). |

Ningún rechazo.

**G4 (PROPUESTA), para la presidencia, sin tocar `ART`:** la clave de la pregunta 2 de T-N4.2.2 («una sola variable, sin combinaciones imposibles») y la redacción propuesta para la pregunta de T-N4.2.3.

**Decisión que se avisa:** MS-FV pasa a presentarse en T-N4.2.2 (su primer uso ahora) y entra en sus fuentes.

**Caracteres finales (`wc -m`):** apertura 4.494 · T-N4.2.1 23.698 · T-N4.2.2 33.964 · T-N4.2.3 23.855 · total 86.011 (antes 79.754).
