# U-N3.4 · Escritura (fase 1214, cap. 30)

2026-12-09. Mesa de escritura (019 §2.3; despacho 1214). Voces: V-NET, V-EDM, V-ACA, V-NOV (`TR` §1 no nombra).

**Caracteres (`wc -m`):** apertura 5.905; T-N3.4.1 45.802; .2 15.690; .3 30.325; .4 30.610; .5 6.017; total ≈134.400 (`TR` §3: 30.000, SIN MEDIR → 4,5×). Código y salidas (≈69.000) insertados por script desde `RG/`, copia literal; extractos con «(…)». No se recortó (M13).

**Lo que `PL` 0.4 no resolvió:**
- ILUSTRATIVO «sin ruta ni salida» (§7) choca con EJ-N3.12, AC con `SALIDA.md`: se marca ILUSTRATIVA la regla de la zona; código y salida, medidos.
- Archivos que cambian poco frente al paso anterior: `diff -u` (como U-N3.3).

**V-NOV marcó y quedó:** «requisito», «manejador», «rol», «política por defecto» frente a «de respaldo» (definidos en la parte 2); por qué el 403 no mira el cuerpo (dicho, con el paso 5); qué es `Forbid()` (dicho en T-N3.4.4).

**Decisiones técnicas que se avisan:**
1. **Nombre de la red:** U-N3.2 y U-N3.3 llaman «política por omisión» a `FallbackPolicy`; Learn distingue *fallback* de *default*. T-N3.4.2 lo aclara. **Para la presidencia:** corregir el término en U-N3.2 y U-N3.3 (no edito capítulos ajenos).
2. **EJ-N3.10:** `TR` y despacho dicen E, pero `Guides/RestAPI/` no está versionado en `LD/` (`19fa5b9`): va «Ext pendiente; A CONSTRUIR al publicarse», como EJ-N3.7 en U-N3.3. `REST` no se cita; `TAUTH` sí (L46, L194, L196, L200, L204, en `19fa5b9`).
3. **EJ-N1.22, tercer caso:** se cita su `SALIDA.md` (falla 3); el código queda en U-N1.10. Sigue fuera de `Ejemplos.sln` y del catálogo (pendiente de la presidencia, según el ejecutor).
4. **HC-7, criterio 3 (panel):** no medido; remitido a EJ-N4.12 (U-N4.5), sin predecir su salida. «Qué deja» comprueba los criterios 1, 2 y 4.
5. **Paso 10:** el alta de `carga` da 422 (base vacía); el 201 se toma de las pruebas con base, y el texto lo dice.
6. **Plan de Trabajo** citado con ancla (`PA:L207`, `L239`, `L249-L255`; `PC:L277`; `PG:L199`). En `PA:L255` el sistema de referencia va sin su nombre propio (`PL` §7).
7. Sin ids K-/P-: K-I.1 se dice «decisión de los ejemplos, asentada como ADR (U-N1.7)».
8. **Spring:** una equivalencia en T-N3.4.1 (`@PreAuthorize`), Spring Security 7.2.0. React: no se usó.
9. Dos afirmaciones no medidas quedan como criterio, con la tabla de Learn (T-N3.4.2: marca con nombre frente a respaldo).
10. Digest de PostGIS: SIN VERIFICAR, como en la `SALIDA.md`.

**Fuentes abiertas (R3), 2026-12-09:** Learn *Policy-based authorization* (act. 2026-12-08), *Role-based authorization* (act. 2026-12-04), *Resource-based authorization* (act. 2026-12-08); Spring Security 7.2.0 *Method Security*. Búsqueda R5: no hizo falta; las URL salían de N3 §9 y de las notas del ejecutor.
