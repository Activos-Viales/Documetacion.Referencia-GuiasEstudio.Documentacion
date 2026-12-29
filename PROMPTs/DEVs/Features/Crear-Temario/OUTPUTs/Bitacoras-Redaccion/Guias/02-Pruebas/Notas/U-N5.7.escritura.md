Método: mesa de escritura (carta 019 §2.3; despacho 1149; carta 026 §3) · 2026-12-09 · voces V-QA (técnica), V-EDM, V-ACA, UX, V-NOV

# U-N5.7 · Escritura

**Caracteres (`wc -m`).** Apertura 4.632 · T-N5.7.1 19.491 (3.856 en bloques) · T-N5.7.2 57.709 (34.157 en bloques) · T-N5.7.3 23.919 (3.471 en bloques) · archivo 105.751. `Plantillas/Plantilla-Plan-De-Pruebas.md` 4.045.
**Alarma (026 §3, 13):** T-N5.7.2 pasa de 30.000 y suma seis definiciones (3 bloques y 3 términos de apoyo: defecto, severidad, gestor de incidencias): se señalan. Motivo: M4 y 026 §3 (1 y 3) piden enteros el guion, los dos `.psv` y la herramienta de apoyo con sus pruebas, como en T-N5.6.1.

**Lo que `PL` 0.4 no resolvió.**
- T-N5.7.3: «sin pregunta propia; la de la prueba de arquitectura, A CONSTRUIR» (`ART:L938`). La parte 2 abre con «Pregunta: la de T-N5.7.1», y sus tres bloques llevan un rótulo, como U-N5.6.
- El Er (EJ-N5.14): `PL` §7 dice «sin copiarlo» y 026 §3.1 pide entero el archivo del que depende una salida. Describí la prueba y no copié `ArquitecturaTests.cs`: la aserción ya está en la salida pegada.
- Los artefactos ILUSTRATIVOS llenos (el plan de una página, RNF-01 a RNF-04) van en la parte 4 con marca y motivo, sin ruta.

**V-NOV marcó y quedó.** «Plan» frente a «plan de pruebas» (aviso en la apertura); «porción» (frase y remisión al marco); percentil, reflexión, ADR, gestor de incidencias, `.psv` y *facilitator*, en una frase cada uno.

**Decisiones técnicas (se avisan).**
1. Firma de las exclusiones: el tutor de la entidad, por `FPT:L631` (aprueba la tarea 4). Criterio de esta guía, rotulado.
2. La plantilla suma «Métricas» y «Firmas» a los siete campos de `TR` §5 (criterio de esta guía, dicho en T-N5.7.1).
3. RNF-01 usa `GET /api/tramos?ruta=RN9999` de EJ-N3.16 (`TramosController.cs:L55-L57`).
4. La orden de la herramienta es la de `SALIDA.md` (`--version "<revisión>"`), no la del README.
5. `ART:L938` deja «la versión local en .NET 10» A CONSTRUIR (PdC-4), pero EJ-N1.11 ya trae una prueba por capa, corrida (pasos 7 y 9). El texto usa EJ-N1.11 y no repite el A CONSTRUIR: va a la cohesión como posible errata.
6. El Plan, textual, con el ancla en `<!-- etapa 6 -->` y fuera de «Fuentes» (carta 019 §5; como U-N5.6).

**Investigación y ausencias.** 0 búsquedas; 1 página abierta: *Usability Testing 101* (NN/g, actualizada el 2026-11-27), bajada con `curl` el 2026-12-09; las citas son de su texto. Ausencias, en `FPT` @ `fbc6653`, con `grep -c -i`: «pruebas? de carga», «mutaci» y «contrato entre» dan 0; «playwright|e2e|extremo a extremo» da 0, y las 3 de «punta a punta» son de la entidad de ejemplo, no de pruebas. Por eso el plan modelo dice «no las nombra», no «no existen».

**Para la presidencia.**
(a) T-N5.7.2 pasa de 30.000 y tiene seis definiciones.
(b) EJ-N5.10 no tiene commit: «Dónde» va sin revisión.
(c) Queda SIN VERIFICAR que la prueba por texto marque un nombre en una cadena (EJ-N5.14).
(d) No hay corridas pendientes. Hay un mermaid, en T-N5.7.1.
