| Campo | Valor |
| --- | --- |
| Tipo | aplicación de la refutación del trazado |
| Fecha | 2026-12-08 |
| Pieza | G5 · Guía 5 · Desarrollo con SDD |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.3 |
| Resultado | `Trazado.md` 1.1: 9 hallazgos aplicados y 1 en parte; ninguno rechazado. 29.994 caracteres (tope 30.000) |

`TR` = `Trazado.md`; `ART:L<n>` = línea de `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`.

| # | Verificación | Decisión | Cambio |
| --- | --- | --- | --- |
| 1 · P1 | Confirmado. `ART:L370` (§4.1.1): «tradicional frente a SDD, U-N8.1, con `Comparacion.md` (EJ-N8.10)»; `PLAN:L224` igual; CON-4 tiene dueña a U-N8.1 (`ART:L1547`). La contradicción medido/ILUSTRATIVO está en L370 frente a §5.5.1 y §5.5.2 | Aplicado | Fila U-N8.1: T-N8.1.1, dueña del contraste, con EJ-N8.10 · AC · ILUSTRATIVO; §4: EJ-N8.12 remite a T-N8.1.1; §9.3, cruce 5 nuevo (errata de `ART`: dueño y rótulo) |
| 2 · P2 | Confirmado: §5.5.1, «EJ-N8.10 suma T-N8.0.2 y T-N8.0.4» | Aplicado | EJ-N8.10 en T-N8.0.2; rótulo «AC · ILUSTRATIVO» una vez por fila (U-N8.0, U-N8.1, U-N8.3, U-N8.4) |
| 3 · P2 | Confirmado: `N8` §3.2 pone P13 al final y su vecino es la deriva; el motivo «sigue la cadena» era falso para T-N8.1.2 | En parte | Se mantiene el orden (decisión de diseño del trazado, que la carta no deja rediseñar), con otro argumento: P13 cierra la cadena y cierra U-N8.1. El «qué no es» descarta el ciclo, ya leído, y la deriva queda como remisión; la apertura del capítulo avisa que el orden no sigue el id (V-NOV). §2 y §9.4 |
| 4 · P2 | Confirmado: §5.5.1 tiene «4 · Build: plan / tareas / implementar / verificar», y la lámina numeraba de 4 a 7 | Aplicado | Pasos 4a a 4d, sub-cajas de «4 · Build», en la tabla, en los elementos, en el pie («pasos 0 a 4c · paso 4d») y en el boceto |
| 5 · P2 | Confirmado: había 16 pastillas y sólo 2 con texto | Aplicado | Pastillas sólo en 1, 2, 4a y 4d, con el texto literal de §5.5.1 («La firma», «Lo aprueba antes del código», «Revisa y firma»); 20 elementos; 5 a 12, con el texto de su fila |
| 6 · P2 | Confirmado: `ART:L914` pide U-N8.4 «sólo para la parte de spec»; T-N5.8.2 (L939) sólo fija ver fallar la prueba generada con IA | Aplicado | §8: T-N5.8.2 se pide antes de la tanda 3, no de toda la guía; en el mermaid, G2 → U-N8.4; cruce 1: sin ciclo, y el «criterio de la spec por prueba» va en el bloque de U-N8.4 |
| 7 · P3 | Confirmado: §5.5.1, las pruebas van «aplicadas a esa matriz» (T-N8.4.1) | Aplicado | El bloque va después de T-N8.4.1 en el índice y en la tabla |
| 8 · P3 | Confirmado: `PL` §3 pide los ids, y había rangos | Aplicado | `traces` con los 21 ids de U y T y los 14 de EJ, explícitos |
| 9 · P3 | Confirmado: el objetivo de U-N8.0 termina «y decir qué paso del mapa-simple le corresponde» | Aplicado | «Qué deja», primera viñeta |
| 10 · P3 | Confirmado: `grep -c CON-` daba 0. Además, CON-2 (`ART:L1539`) remite «con SDD» a U-N8.3 | Aplicado | §2, línea «Consultas»: CON-4, 5, 6, 7 y 2, cada una con su sección |

**Recortes para no pasar el tope** (carta §3.1, hasta 30.000): el boceto, sin margen derecho; la nota sobre LC-00; §9.1, puntos 3 y 4, y la referencia hacia adelante de §9.4, que ya está en §2. No cambió ninguna decisión.

**Comprobación:** `grep -o 'U-N8…\|T-N8…'` sobre `ART:L1065-L1152` y sobre `TR`, con `comm`: 5 unidades y 16 temas, sin faltantes ni sobrantes después de la aplicación.

Sigue: coordinación de los trazados · V-COO
