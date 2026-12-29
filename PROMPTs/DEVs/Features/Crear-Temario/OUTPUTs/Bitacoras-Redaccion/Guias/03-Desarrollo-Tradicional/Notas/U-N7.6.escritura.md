# U-N7.6 — notas de la mesa de escritura (fase 1151, 2026-12-09)

Voces (TR §0, §8): V-AGI (técnica), V-EDM, V-ACA, UX, V-NOV.

**Caracteres (`wc -m`, con comentarios).** Apertura 3.687 · T-N7.6.1 13.461 · T-N7.6.2 8.721 · T-N7.6.3 8.732 · T-N7.6.4 9.039 · T-N7.6.5 8.712 · T-N7.6.6 7.306 · total 59.658. Cinco secciones quedan debajo del rango 11.000–26.000 (carta 026, l. 13): guía de documentos sin código, por diseño (decisión 8 del despacho). T-N7.6.1 es más larga porque define el Sprint, que no tiene tema propio, y describe EJ-N7.1 y EJ-N7.11 enteros.

**Verificado.**
- `SG`: HTML bajado el 2026-12-09 (200, 34.943 bytes). Veinte frases citadas cotejadas contra el PDF de EJ-N7.11 (`pdftotext`, `LD/` @ `19fa5b9`, archivo @ `82b2fe1`): 20/20 iguales en los dos. Cierra el SIN VERIFICAR de TR §9.1 «EJ-N7.11 contra `SG`» para estas frases (no para el PDF entero). Páginas: Sprint 8, Planning 9, Daily y Review 10, Retro 11, Sprint Backlog y Goal 12.
- Plan (`PA:L279-L284`, `L387`, `L391`; `PC:L340`, `L382-L389`; `PG:L46`): releídas hoy; los números de línea coinciden con N7. Citas textuales, anclas sólo en `<!-- etapa 6 -->`.
- EJ-N7.1: teselas t10, t11, t20, t21 abiertas; paso 8 «¿Qué trabajo vamos a realizar en este Sprint y cómo vamos a hacerlo?» y «Aquí ocurre la selección.» (t10) confirmados. El dominio de reclamos no se copia.
- Ausencia (carta 019 §6): `grep -ric` de retrospec, sprint, daily, planning, scrum master|product owner en los seis `ia-db/indexes/`: 0. El texto dice «en los índices», no «en el Plan».

**Lo que `PL` no resolvió.**
- Dónde se define el Sprint, que no tiene tema: primer bloque de T-N7.6.1 (M11), avisado en «Qué es».
- La parte 3 con sólo E7 propio: filas juntas (M8) y E1/E2 como ítems del período.
- «Con C»: una línea por sección que remite a la tabla B ↔ C por [U-N8.1] (despacho; TR5 la pone en T-N8.1.1).

**V-NOV marcó y quedó.** «período» frente a fecha (bloque propio); *timebox*, evento, incidencia y resultado definidos como términos de apoyo; «Developers»/«Product Owner» remitidos al marco §4; SDD y PPS explicados en su primer uso.

**Decisiones técnicas (se avisan).**
1. Período de ejemplo: 33–51 h (cierra en el Encuentro 3), porque es el único que valida un incremento.
2. HC-9 fuera de ese período: el Encuentro 3 no lo nombra (`PC:L387`).
3. Asignar historias a perfiles A/B/C en el Sprint Backlog: criterio de esta guía.
4. Retro de 1 h para 19 h: criterio, proporcional; `SG` sólo da el máximo para un mes.
5. Encuentro 1, 2 y 4 no se leen como Review: analogía parcial declarada.

**Revisión pendiente (no va al texto).** `02-Mapa-Conceptual/mapa-simple.png` y `Ejemplos/03-Tradicional/` están sin commit en `RG/` (`git status`: `??`): la revisión de EJ-N7.1 se fija al cerrar la fase.
