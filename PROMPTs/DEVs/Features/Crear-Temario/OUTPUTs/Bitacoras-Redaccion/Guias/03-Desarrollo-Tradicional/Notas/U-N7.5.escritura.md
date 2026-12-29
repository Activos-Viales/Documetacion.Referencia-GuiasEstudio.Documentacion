# U-N7.5 — notas de la mesa de escritura (fase 1151, 2026-12-09)

Voces (TR §0, §8): V-AGI (técnica), V-EDM, V-ACA, UX, V-NOV.

**Caracteres (`wc -m`, con comentarios).** Apertura 3.585 · T-N7.5.1 23.302 · T-N7.5.2 13.791 · T-N7.5.3 13.872 · total 54.550. Las tres secciones caen en 11.000–26.000 (carta 026, l. 13). T-N7.5.1 es la más larga porque trae entera la lista de EJ-N7.8 (M4) y las cuatro órdenes con su salida (l. 11).

**Verificado.**
- `SG`: HTML bajado hoy (200, 34.943 bytes). Ausencia con GNU grep sobre el HTML: «Definition of Ready» 0, «priorit» 0, «ready for selection» 1; eventos: Sprint, Planning, Daily, Review, Retrospective. El texto dice «en la versión web», no «no existe».
- Plan: citas releídas en `FPT` (tareas 2 y 4, §2.3, §7, A.5, D.2, Anexo B, glosario). Anclas sólo en `<!-- etapa 6 -->`.
- EJ-N7.1: teselas t11 y t21 abiertas: paso 5 y recuadro «vivo» textuales.
- Cotejo de las 119 «…»: 101 literales en sus fuentes; las 18 restantes son rótulos, pares malo/bueno propios o el salto de línea de la «Diferencia clave» de `EG`.
- Tablas de EJ-N7.8 y EJ-N7.6 copiadas por programa, línea por línea.

**Lo que `PL` no resolvió.**
- Dónde vive la DoD: se nombra en un párrafo y se remite a T-N5.6.3 (TR §9.4.1); T-N7.5.3 queda dueña del incremento.
- La «priorización» del título no tiene tema: una frase en «Qué es» (M11).
- Las columnas de la lista como «plantilla comentada»: los campos de `Plantilla-Historia-De-Usuario.md` se remiten a T-N7.3.3; la plantilla no existía al escribir (la hace la mesa de U-N7.3).

**V-NOV marcó y quedó.** «emergente» glosado; «ítem», «dependencia» y «tamaño» como términos de apoyo; US, MoSCoW, DoR, QGIS, PPS y SDD explicados en su primer uso; «porción C» de EJ-N7.8 aclarado como el practicante del perfil C, no la línea C; los tres incrementos del Plan separados de I0–I7 (MR §1).

**Decisiones técnicas (se avisan).**
1. EJ-N7.1 entra en T-N7.5.1 como «E, ver T-N7.1.3»: la resolución de K9 (N7 §7) pone su línea «vivo» como el malo de este tema.
2. EJ-N5.9 (guía 2) da la evaluación «seis puntos sobre un ítem» con evidencia real, sin predecir el estado de HC-2 ni de HC-5.
3. El ítem 15 refinado (historia y criterio principal) es ILUSTRATIVO: el caso no da las historias de los Bloques.
4. La DoR del caso del anexo de T-N7.5.2 es criterio de esta guía: sin Story Points ni wireframes.
5. «Con C»: T-N7.5.1 y T-N7.5.2 remiten a la tabla B ↔ C por U-N8.1 (`RN8` §5: «Dudas» y «Lo que C no trae»); T-N7.5.3 se apoya en MR §7 (terminado fijo en las dos líneas). La guía 5 no está escrita: la etapa 6 confirma el ancla.
6. Tamaño en horas y no en puntos: criterio de esta guía, rotulado.

**Para la revisión.** EJ-N7.8 y EJ-N7.6 están sin commit en `RG/`: su revisión se fija al cerrar la fase. Nit de EJ-N7.8 para su dueño: «porción C» en la tabla de incrementos significa el practicante C. El render del `mermaid` de la apertura: SIN VERIFICAR.
