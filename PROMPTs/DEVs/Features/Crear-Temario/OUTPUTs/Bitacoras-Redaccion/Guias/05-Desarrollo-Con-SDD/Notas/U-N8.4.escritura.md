Método: mesa de escritura (carta 019 §2.3; despacho 1153, tramo 3)
Fecha-hora: 2026-12-09T20:3x-03:00

# U-N8.4 · escritura

**Largo (`wc -m`).** Apertura 6.784; T-N8.4.4 16.474; T-N8.4.1 20.358; bloque g5-pruebas 16.115; T-N8.4.3 13.824; T-N8.4.2 17.929; capítulo 91.484. Las cuatro secciones, en 11.000-26.000, con 2 definiciones cada una.

**Partí de** `Cadena-3.ejecucion.md` y las `SALIDA.md` de EJ-N8.9 (§5-§11) y EJ-N8.17; no corrí nada. Citas en bloque cotejadas contra `SALIDA.md`, `spec.md`, `tasks.md`, `plan.md` (002), `mutantes.tsv` y la constitución. `SK` en el clon `v1.4.9` (`37ab63b`), por línea. Böckeler, Radar e I2-F7, en los textos que bajó `IS` (`inv1/bb.txt`, `twsk.txt`, `inv2-dl/mslearn10.txt`), no en la página.

**Lo que `PL` no resolvió.**
- Bloque (§11.3): sin largo ni cabecera. Mide 16.115 (TR: 2.500) porque lleva el caso entero (regla 1), el `diff` de `E2EBase.cs` contra EJ-N5.11 (regla 2) y las órdenes (regla 11).
- EJ-N8.9 va como «ejemplo base» en la apertura (§4) aunque U-N8.3 ya lo presentó: el capítulo se lee solo.
- La matriz del ejemplo no tiene filas de `SC-###` (`RN8` §2 las pide): lo dejé como criterio de esta guía, en el texto y en la plantilla.

**V-NOV.** Glosados: mutante, `.trx`, «igual byte a byte», 139 (falla de segmentación), omitida (`Skipped`), PR, deriva (al glosario), falso verde (remite a T-N5.8.2). Circuito de Blazor: remite a T-N5.5.4.

**Decisiones técnicas (se avisan).**
1. **CO1 a CO4** (U-N8.3 lo dejó SIN VERIFICAR, L464): ninguna vuelta de converge los devolvió. El 403 lo afirmo por lectura: `contracts/openapi.yaml` (los tres `GET`: 200, 401, 404) y `ConsultaTests.cs` (`Un_usuario_sin_rol_conocido_recibe_403`, en el verde de §9). Sin corrida propia.
2. **Identificadoras:** T-N8.4.1, «asistente» → «agente» (MR-5), como U-N8.3. La de T-N8.4.3 (`ART`) contiene «revisa»; no la toqué: para G4.
3. **Criterio de esta guía:** en integración, una batería omitida cuenta como falla, y se corrige en la spec 002.
4. **El registro de revisión** de T-N8.4.3 va ILUSTRATIVO: nadie firmó.
5. **Python** de la matriz: versión no registrada, SIN VERIFICAR. Propongo sumarla a `SALIDA.md` §10.

**Para la presidencia y la cohesión.**
- U-N8.3 (T-N8.3.3) dice todavía «converge, la matriz y el cambio de E2, A CONSTRUIR»: ya están.
- `SALIDA.md` de EJ-N8.9, §10, fila M01: dice «12:» y nombra 11 pruebas. No lo cité.
- Enlaces a otras guías con `<!-- etapa 6 -->`: `t-n5-*`, `u-n5-*`, `u-n3-2`, `u-n6-6`, `t-n11-2-2`.

**No leí** `DET` ni `N`: la fila de `TR5` no nombra secciones.
