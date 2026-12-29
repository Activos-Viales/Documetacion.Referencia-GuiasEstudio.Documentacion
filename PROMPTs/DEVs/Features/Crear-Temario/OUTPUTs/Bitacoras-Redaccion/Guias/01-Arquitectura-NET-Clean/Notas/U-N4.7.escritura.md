# U-N4.7 · escritura (fase 1147, cap. 40)

2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1147). Voces: V-NET con V-WEB y V-UX, V-EDM, V-ACA, V-NOV.

**Caracteres (`wc -m`).** Apertura 5.815 · T-N4.7.1 14.804 · T-N4.7.2 20.055 · T-N4.7.3 10.498 · T-N4.7.4 48.550 (bloques 27.941) · total 99.722. Trazado: 24 k. **T-N4.7.4 pasa de 30.000** (alarma de la carta 026): es M4, con `ACCESIBILIDAD.md`, `Requisitos.cs` y las dos clases de prueba enteras, más las dos fallas con su orden. Se señala; no se recortó.

**Lo que `PL` no resolvió**
1. M4 y las pruebas de bUnit: aquí sí van enteras, porque la prueba es el requisito que el tema enseña. `Pantalla.cs` y `ManejadorFalso` (de EJ-N4.10) se nombran, no se copian.
2. Sesión no conducida: el AC tiene `SALIDA.md` de lo automático, pero la tasa no existe. Se dijo en la apertura y en T-N4.7.2; el estado sigue «AC». ¿Hace falta estado por tramo (M2) para «sin conducir»?
3. Pistas en las preguntas guía (carta 026 §3.10): las puse, aunque rige desde la 1215.

**V-NOV**
- Heurística, hallazgo, participante, pensar en voz alta, mediana, WCAG, criterio de éxito, nivel, lector de pantalla, ARIA, foco: definidos y al glosario.
- «¿Por qué el flujo sigue verde si falla el requisito?»: explicado tras cada falla.
- Mediana con un cálculo ILUSTRATIVO (tiempos inventados, marcados).

**Decisiones técnicas que se avisan**
1. 3.3.1: lo que cumple es el texto (G85). `aria-invalid` no figura entre las técnicas suficientes de la página Understanding (abierta hoy); la asociación con `aria-describedby` va como criterio de esta guía.
2. `tabindex="-1"` como falla de 2.1.1: criterio de esta guía; la página no da un número de falla para eso.
3. Tasa sin crédito parcial (NN/g lo admite): se sigue `DOC-UX:L125`.
4. Texto de los 10 ítems del SUS no transcripto (SIN VERIFICAR); la cifra de 68 de NN/g no se usó (una sola fuente).
5. Sin equivalencia Spring/React: no hay par útil.
6. Revisión heurística hecha por quien construyó el ejemplo: declarada como debilidad.

**Fuentes web (R1, R3), abiertas el 2026-12-09:** nngroup.com ten-usability-heuristics; success-rate-the-simplest-usability-metric; measuring-perceived-usability; w3.org/TR/WCAG22; Understanding keyboard y error-identification. R5: «nielsen success rate simplest usability metric», «SUS score not a percentage nngroup», «WCAG 2.2 understanding error identification sufficient techniques».

**SIN VERIFICAR:** navegador (Tab, foco visible, lector de pantalla, aviso dentro de `@if`); digest de PostGIS; alta del bacheo (EJ-N4.11) con los mismos requisitos.

G1 y G2 aplicadas por tema. Sin BLOQUEO.
