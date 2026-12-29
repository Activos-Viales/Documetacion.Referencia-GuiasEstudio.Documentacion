| Campo | Valor |
| --- | --- |
| Tipo | aplicación de la refutación |
| Fecha | 2026-12-08 |
| Pieza | C-ENT (N6, `ART` §5.8.1) |
| Carta | `EXP2/evidencia/012` §3.3 |
| Resultado | `Trazado.md` 1.1: 11 aplicados, 1 aplicado como precondición (R6), 0 rechazados |

| Hallazgo | Verificación | Decisión | Cambio en `Trazado.md` |
| --- | --- | --- | --- |
| R1 P1 ciclo U-N5.8 ↔ U-N6.6 | `ART:L914` pide «N6 (CI)»; `ART:L1305` pide «N5»: confirmado | Aplicado | §8: parte 3 después de U-N5.4 y antes de la parte de CI de U-N5.8; mermaid con la flecha hacia adelante; §1 (prerrequisitos y RL-1), índice y lámina: «Con la guía 2»; §4, fila de la guía 2; §9, errata E-CENT.1 |
| R2 P2 «N6» de U-N2.6 | `ART:L717`: «U-N2.2, U-N2.3; N6», sin unidad: confirmado | Aplicado | §1: «N6» leído como U-N6.2, orden U-N6.2 → U-N2.6 → T-N6.5.3; §4; §9, E-CENT.2 |
| R3 P2 EJ-N6.12 duplica EJ-N2.12 | `ART:L717` (EJ-N2.12, `PA:L228`) y `N6:L292` (EJ-N6.12, la misma cláusula): confirmado | Aplicado | §3: EJ-N6.12 acotado a lo que suma Compose, y EJ-N2.12 queda como dueño de la evidencia; §4, nueva línea de remisión; §9, E-CENT.3 |
| R4 P2 la metodología no está trazada | `grep -c` = 0 para las cinco expresiones; `ART:L1331`, `L1296`: confirmado | Aplicado | §3: tabla «Metodología por capítulo» con las preguntas guía, el cierre, el ensayo E4 entre pares y B frente a C; §1: «Lo que no tiene unidad» (CD, SBOM, Kubernetes, GitFlow). El cierre va en U-N6.1, como criterio declarado |
| R5 P2 las preguntas no están en la lámina | En la 1.0, las cajas sólo traían artefactos: confirmado | Aplicado | §6: cada caja lleva «pregunta → artefacto» (16 elementos; las preguntas 1 y 2 en una sola caja), con «PR (pedido de integración)» y «CI (integración continua)» fijados; el boceto, con las preguntas abreviadas |
| R6 P2 sin medir si `PV/` y `LE/` son públicos | §9 de la 1.0 lo dejaba «No se midió»; `PLAN` §5.7 pide el dato medido. La carta 012 prohíbe el cómputo y la dirección se la asigna a la presidencia | Aplicado como precondición de 1140 | §9: la presidencia lo mide con la API anónima antes de 1140; queda escrito el reemplazo fila por fila. Se corrige la equivalencia EJ-N6.8 → EJ-N6.15: un workflow de CI no puede reemplazar a un devcontainer |
| R7 P3 el texto y el mermaid no coinciden; acote sin ancla | Las líneas T:L271 a L281 de la 1.0 no coincidían; `ART:L454` pone U-N6.4 en T6–T7, y U-N1.6, U-N3.1 y U-N4.1 están en T5: confirmado | Aplicado | El nodo G1 del mermaid lista las unidades de la guía 1 que se esperan; §1: el acote, anclado en `ART:L1303` y `L454` |
| R8 P3 jerga en el índice | T:L92 de la 1.0: confirmado | Aplicado | §2: «H-2 El manual técnico: entregable de la tarea 9»; la marca «ficha de hueco», en §3 |
| R9 P3 escenarios que `ART` no da | `ART` §5.8.1, U-N6.5: sólo E4: confirmado | Aplicado | §3, U-N6.5: E4, con la nota sobre E1 y E2 |
| R10 P3 anclas | `PL` §10 punto 4 es la parte 3 con siete filas; `ART:L65` no usa la sigla `TUS` sola: confirmado | Aplicado | §3: la cita va al ajuste 4 a `PL` del §10 del trazado; la sigla propia `TSD/` se define en la cabecera, y los 7 usos de `TUS/` pasan a `TSD/` (`grep -c 'TUS/'` = 0) |
| R11 P3 `traces` con «…» y piso mal sumado | Confirmado: 80.000 + 9.000 + 1.000 + 5.000 = 95.000 | Aplicado | §7: `traces` con los 44 ids escritos (6 unidades, 20 temas, 17 ejemplos y H-2); rango de 95.000 a 175.000, con la cuenta |
| R12 P3 la hermana es unilateral | `PLAN` §5.2 no le asigna hermana: confirmado | Aplicado | §6: «Ninguna»; la propuesta de UX pasa a §9 como P-CENT.5, para quien pidió |

**Comprobaciones finales** [E1]:
- `grep -o` de ids U-N6, T-N6 y EJ-N6 sobre el trazado: siguen los 43 ids de `ART`, sin ninguno nuevo.
- `grep -c 'TUS/'` = 0.
- La última línea sigue siendo la del trazador.

**Desvío declarado:** la 1.1 mide 36.063 caracteres (`wc -m`), y la carta 012 §3.1 fija 30.000 como máximo para esta pieza. La 1.0 ya estaba en el límite (30.952 bytes). Lo que se sumó son las tablas que pidieron R1, R4, R5 y R6. No se recortó, porque recortar sería rediseñar (carta 012 §3.3). Lo decide el coordinador o la presidencia.

Sigue: coordinación · V-COO
