| Campo | Valor |
| --- | --- |
| Tipo | aplicación de la refutación |
| Fecha | 2026-12-08 |
| Pieza | G6 · `BR/Guias/06-Capa-IA/Trazado.md` (`TZ`), 1.0 → 1.1; carta `EXP2/evidencia/012`, §3.3 |
| Verificado contra | `ART` 2.1 L1048, L1161-L1169, L1171, L1182, L1190, L1194, L1202-L1204, L1224, L1399, L1422, L1445, L1461; `PLAN` L215, L227-L229, L295, L300, L355, L366, L378; `PL` §4; `N12` L214, L229, L273, L286-L287 |

| Hallazgo | Verificación | Decisión | Cambio en `TZ` |
| --- | --- | --- | --- |
| H-1 P1 lámina | Cierto: de las diez preguntas sólo 1, 6 y 7 estaban como texto; faltaban cinco artefactos y la pregunta 10 | Aplicado | §6: 18 elementos, uno por pregunta con su artefacto y su número (los anteriores 2+3, 7+8 y 17+18, fundidos o repartidos); boceto nuevo que baja de 1 a 10 y cierra con la tabla de delta (U-N12.8) |
| H-2 P2 orden | Cierto: T-N12.7.1 (tanda 1) usa EJ-N12.24 (tanda 3); T-N12.7.2 cita el aviso de EJ-N12.25 (tanda 2) | Aplicado | §8: T-N12.7.1 y T-N12.7.2 a la tanda 3; EJ-N12.23 sin modelo en la 2 y con modelo en la 3, detrás de EJ-N12.25 |
| H-3 P2 guía 1 | Cierto: U-N1.10 existe (`ART:L630`) y `PLAN:L227` la da a toda guía con código; `PLAN:L228-L229` nombra a la 6 en N2 y AJ-8 | Aplicado | §1 y §8: U-N1.10. §4: fila nueva: U-N3.1 de lectura (el alta que abre la consola es el ABM del panel); U-N2.7 descartada con motivo (la 6 llega a los datos por el repositorio, U-N2.1), y el cruce, a V-COO |
| H-4 P2 ancla pública | Cierto: EJ-N12.26 captura a 1280 y 390 px (`ART:L1224`); la franja 561-991 de T-N12.9.3 queda sin ancla; el 90 % sólo cita `KAI-Verif` | Aplicado | §3: párrafo «Ancla pública». Hoja inferior: criterio del material, SIN VERIFICAR, o errata con un tercer ancho (§9, punto 4). Umbral: criterio del material, aplicado en EJ-N12.23 |
| H-5 P2 MCP | Cierto: `ART:L1048` da a N12 «cómo lo expone una aplicación .NET», `ART:L1171` deja MCP en N11 y T-N12.5.2 no lo tiene (`ART:L1190`) | Aplicado | §9, punto 2: errata al expediente 0002 para elegir el dueño; T-N12.5.2 queda como en `ART`. Se retira la línea propuesta |
| H-6 P2 EJ-N12.I | Cierto: `ART:L1422` lo pone en `Ejemplos/06-Capa-IA/`; `ART:L1399` y `PLAN:L355`, la integración en `Integracion/`; `PLAN:L378`, «sin copias». La IA está fuera de I0–I7 (`ART:L1445`) | Aplicado | §3: párrafo «EJ-N12.I»: parte de la etiqueta de ID-1 que tenga EJ-N4.19 y EJ-N4.20, sin copiar; en su carpeta sólo el delta. La carpeta y la etiqueta, a V-COO (§9, punto 5) |
| H-7 P3 EJ-N12.10 | Cierto: `PL` §4 no tiene bloque de ficha en la apertura; workflow frente a agente es de U-N11.2 (`ART:L1171`) | Aplicado | §3: la ficha pasa a la parte 4 de T-N12.5.2, con remisión a U-N11.2 |
| H-8 P3 remisión | Cierto para el streaming: «redactando (sólo con streaming)» (`ART:L1203`) va antes de T-N12.3.1 (`ART:L1182`). El rótulo «Redactado con IA» no: se apoya en T-N12.2.4, «El código elige, el modelo redacta», que va antes | En parte | §2: se declara la tercera remisión (streaming), con una línea que dice qué es y remite |
| H-9 P3 novato | Cierto. Los títulos con `IChatClient` son de `ART` y no se cambian | Aplicado | §2: la apertura lleva una línea de lectura sobre la numeración, y cada sección su pregunta identificadora de `ART`. §9: V-NOV suma los tres títulos y la numeración |
| H-10 P3 hermanas | Cierto: `PLAN:L300` sólo pide «la 6 parte de la LD-01» | Aplicado | §6: la LD-01 queda como base; la LG-01 y la LG-04 pasan a propuesta para V-COO (§9, punto 5); el boceto ya no nombra la LG-01 |

**Además.** Índice y §11, «Control de cambios» (1.0 trazador; 1.1 esta aplicación). La última línea pasa a `Sigue: coordinación · V-COO`. Cobertura sin cambios: 9 unidades, 32 temas, 27 ejemplos.

**Largo.** `TZ` 1.1 tiene 33.395 caracteres (`wc -m`); la 1.0 tenía 29.804. Supera el tope de 30.000 de la carta 012 §3.1 por lo que agregan H-1, H-3, H-4, H-6 y §11. No se recortó contenido del trazador, para no rediseñar; queda para V-COO.
