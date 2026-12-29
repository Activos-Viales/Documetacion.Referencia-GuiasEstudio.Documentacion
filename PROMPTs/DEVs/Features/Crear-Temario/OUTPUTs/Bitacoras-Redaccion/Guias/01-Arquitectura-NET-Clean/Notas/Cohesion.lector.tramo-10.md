# Cohesión · lector, tramo 10 de 12 (guía 1): U-N4.3

Fase 1163 · 2026-12-10. Leído entero U-N4.3 (180.691 car.), más TR §1, `Aplicacion-Cruces.md`, `Pendientes-Presidencia-G1.md`, marco §3 y `Caso-De-Estudio.md` §3 y §6. Sin editar. `F` = `U-N4.3.md`.

| # | Tipo | `archivo:L` | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | REM | F:L107, L2550 | `[T-N13.8.1](#t-n13-8-1)` | `grep -rn 'id="t-n13-8-1"'` en `Guias/` y en el marco: 0. Es de la parte 2 de la guía 7, que no está escrita. Dejar «guía 7, A CONSTRUIR» sin enlace y U-N4.8. |
| 2 | VOC | F:L10, L103-104, L1372-1373, L2546-2547 | «un dato llega fuera del diccionario (C5)» | En el marco (L97), C5 es el «Estado de carga del dato». Manda el marco (pend. 1236). Ahí es una regla del diccionario; C5, sólo el tramo sin código (L588). |
| 3 | PEND vigente | F:L54; fallas L438, L1239, L1682, L2421, L2730 | «no trae la orden que las levanta» | 1236: faltan las órdenes de los pasos 8 y 10 y cómo se deshace cada falla. `grep 'deshac\|git restore\|git checkout'` da sólo L1033, el texto del diálogo. Va a `Corridas-Pendientes.md`. |
| 4 | PEND vigente | F:L8, L1350, L2546 | «la matriz… no tiene una fila de baja» | El caso sigue en `version: 0.2.1` y §6 no tiene la baja. HC-6 está en ERR L60. |
| 5 | PEND vigente | F (largo) | T-N4.3.3: 48.316; T-N4.3.2: 43.729; T-N4.3.1: 34.138 | 1147 propuso subdividir U-N4.3. `grep '4\.3'` en ERR: sólo L59 y L91, no hay fila. Sumarla a ERR §3. |
| 6 | PEND parcial | F:L32, L514, L263, L114 | | 1147: el digest y la región viva, hechos. Vigentes: `NotifyValidationStateChanged` («no se midió») y el envío de EJ-N4.5. |
| 7 | VOC · presid. | F:L1677-1678 | 422 con `dato` / `errors` (EJ-N4.10) | El campo del 422 tiene dos formas. El dueño es T-N4.2.3: unificar o decirlo una vez. |
| 8 | PAR | F:L969-1000 = L2656-2687 | `DarDeAltaAsync` | `diff` vacío: 1.347 car. repetidos. En T-N4.3.5, remitir a T-N4.3.2, parte 4. Ídem el modal L474-486 (de L814-848). |
| 9 | NE | F:L1272; L2405 frente a L2416 | «su página 3, la del paso 10» | Las filas del paso 10 (…0040) no son las de `sembrar.sql` del paso 5 (…80210): en medio, el alta y la baja del paso 8. Decirlo en una línea. |
| 10 | NE | F:L2242, L2246 | «ordenado por nombre» | «El tramo… no tiene nombre»: preguntar «por código». |
| 11 | NE · presid. | F:L502, L1277, L2179, L2465, L2865 | «¿Cuándo no aplica? Cuando…» | La pregunta trae la respuesta, y la carta 026 (L10; 1236) lo prohíbe. Es una forma común: la decide el crítico. |
| 12 | NE | F:L4, L63, L550 | «E\*», «AC», «Marca PPS» | Ninguna se explica (pend. 1236, para toda la guía): se resuelve con la línea de la apertura. |
| 13 | NE | F:L10 | «perfiles A, B y C» y «tradicional (B) o SDD (C)» | Las mismas letras con dos sentidos: remitir a «Atención con A, B y C» del marco (L133). |
| 14 | REP | F:L580 | «un **objeto de valor** es…» | El dueño es U-N1.4 (L48): dejar sólo la remisión a T-N1.4.1. |
| 15 | VOC | F:L2516; U-N4.2:L398 | «acuse» / `Exito`, «Aviso de éxito» | Un nombre en el glosario; el otro, como sinónimo. |
| 16 | NE (entre docs.) | `Caso-De-Estudio.md`:L122; F:L1786-1798 | HC-4: «A CONSTRUIR; … todavía no tiene una operación de cambio» | EJ-N4.20 ya tiene la modificación: actualizar el estado del código de HC-4. |
| 17 | PEND hecho | F:L492-495; L8, L54, L1678 | | 1236: no se repusieron las respuestas de las preguntas 1 y 2, hecho. Los tres comentarios «para la presidencia» están fuera de código: la limpieza los quita. V1 a la vista: 0. V2 (la lista del despacho, con `python3`): 0. |

## Los tres más graves

1. **#3.** El pasante no puede reproducir los pasos 8 y 10 ni deshacer ninguna de las cinco fallas: le falta la orden.
2. **#1.** Hay un enlace roto en dos lugares hacia una sección que no existe.
3. **#2.** C5 con un sentido distinto del del marco, en cuatro tablas del capítulo.
