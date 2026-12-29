# Aplicación de la refutación 0a — fase 1136

Fecha: 2026-12-08. Rol: aplicador (carta `evidencia/001-carta-0a-marco-y-plantilla.md`, §2.4). `MR` = marco; `PL` = plantilla. Cada hallazgo se verificó contra su fuente antes de decidir.

| Hallazgo | Decisión | Cambio |
| --- | --- | --- |
| H1 (P1) | Aplicado. G1 verifica «frontmatter» (`N10` §7.3) y `Rule-Dual-Audience:L21` lo pide «en todo documento» | MR: frontmatter YAML con `traces` E1–E7, C1–C5, CTX-EXISTENTE, I0–I7 y `sdk_validado` «no aplica»; la tabla de campos pasa a una línea |
| H2 (P1) | Aplicado. `PLAN` §5.5: «Ningún ejemplo usa una suscripción de consumo como motor»; la fila del gateway de `REV` es «sólo una idea» | PL §8: queda la frase del `PLAN`; se quita la cláusula del gateway |
| H3 (P1) | Aplicado como criterio de la plantilla | PL §5.1: `<a id="t-n1-1-2"></a>` antes del título; anclas en el esqueleto; §10, punto 7 |
| H4 (P2) | Aplicado en parte. Reescribir cada cita a `ART` sin perder la ancla de línea no es posible: `ART` no trae esas citas | MR §10: nota de que las siglas fuera de `ART` son notas de trazado; columna «Ancla (nota de trazado)»; «Papel en el caso» cita `ART` §7; se quita `S:indexes/…` |
| H5 (P2) | Aplicado con lo que hay en las fuentes (`N3` §4; `ART` §2.3) | MR §4: qué decide cada usuario, niveles 1 a 4 y técnico QGIS; lo de los actores de la idea, SIN VERIFICAR |
| H6 (P2) | Aplicado | MR §1: los tres incrementos del Plan frente a I0–I7 (`ART` §7); §9: compromiso, Bloques, porción, corte T-22, `X`, núcleo, unidad, tema y compuerta |
| H7 (P2) | Aplicado | PL §6: la fila E7 queda en blanco; el «No aplica: <motivo>» ya está en §5.2, fuera del bloque |
| H8 (P2) | Aplicado (`N10` §4, parte 4) | PL §5.2: «Cada ejemplo lleva:» |
| H9 (P2) | Aplicado (`ART` §2.2) | PL §5.2 y §6: «C1 a C5 y CTX-EXISTENTE donde aplique» |
| H10 (P2) | Aplicado como criterio de la plantilla | PL §5.2: un bloque por concepto, con la pregunta en negrita; §6 muestra dos; §10, punto 8 |
| H11 (P2) | Aplicado (`ART` §3.3: G2 por tema en la etapa 2; G2 con SDK fijo en la 4) | PL §5.2, parte 4, y §9: la referencia a una integración va A CONSTRUIR y G2 la verifica en la etapa 4 |
| H12 (P2) | Aplicado en parte. La regla se copia de `ART` §3.1; lo de «de la casa» en AJ-4 se refiere al servidor Ollama, no a las versiones, y el texto nuevo ya no usa esa frase | PL §7, fila de versiones |
| H13 (P3) | Aplicado | MR §2: «una persona de la cuadrilla» en E5; las tres condiciones son meta y las comprueba el trazado |
| H14 (P3) | Aplicado en parte. Nombrar SigmaVial no se rechaza: la carta (§1.2) y el `PLAN` (L-2, §5.5) lo nombran y sólo prohíben sus datos reales | MR §2, §3 y §4: se explica qué son ESC-02…08, CTX-02/05 y RD-01…08 |
| H15 (P3) | Aplicado | PL §1: `CONV`, `R2` y `R-Dual-Audience` en las siglas; §2: archivo por capítulo y `00-Frontmatter.md`; §9: índice en G1; §10, punto 9 |

**Largo, fuera de rango.** Medido con `wc -m` después de aplicar: MR 27.865 (rango 15.000–25.000) y PL 19.688 (rango 10.000–18.000). Lo suman H1, H5, H6, H3, H10, H11 y H15, que son P1 y P2, y los dos controles de cambios. No se recortó contenido sin hallazgo, porque la carta no lo permite. Lo resuelve el trazado (1138); en MR candidatas: la columna de anclas de §2 y la de unidades de §5, que repiten `ART` §7.

**Forma.** Tres reemplazos de MR (H13 y la cabecera de la tabla de §2, por H4) se hicieron con un reemplazo exacto por script, no con Edit; el resto, con Edit.

Control de cambios agregado al final de los dos borradores: 0.1 el redactor, 0.2 esta aplicación.
