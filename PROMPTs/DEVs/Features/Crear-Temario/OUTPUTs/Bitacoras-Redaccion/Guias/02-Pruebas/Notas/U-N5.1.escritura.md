Método: mesa de escritura (carta 019 §2.3; despacho 1149; carta 026 §3) · 2026-12-09 · voces V-QA, V-EDM, V-ACA, V-NOV

# U-N5.1 · Escritura

**Caracteres (`wc -m`):** apertura 3.137 · T-N5.1.1 16.280 · T-N5.1.2 12.984 · T-N5.1.3 8.754 · T-N5.1.4 18.736 · total 59.891. Alarma (11.000–26.000): T-N5.1.3 queda debajo; es sección sin pregunta propia y sin artefacto con plantilla, y no se rellena (M13). Ninguna pasa de 30.000 ni tiene cinco definiciones.

**Lo que `PL` 0.4 no resolvió:**
- Sección sin pregunta propia (T-N5.1.3) con tres conceptos: abre con «Pregunta: la de T-N5.1.1 y la de T-N5.1.2» y cada concepto lleva un rótulo en negrita en lugar de pregunta (pirámide, trofeo, en qué coinciden). `PL` §5.2 no dice qué va en lugar de la pregunta en el segundo bloque.
- Parte 7 de un tema sin plantilla propia: T-N5.1.1, T-N5.1.2 y T-N5.1.4 completan campos de `Plantilla-Caso-De-Prueba.md` (título, nivel, capa; `TR` §5) y remiten a T-N5.6.1, que la comenta.
- «De qué va» como rótulo (`TR-G2` §10, PL 1, ya en 0.4).

**V-NOV marcó y quedó:** «E2E» glosado en su primer uso (T-N5.1.2); SUT, infraestructura, aserción, caso, suite, en verde/rojo, DAL y bUnit definidos en una frase; `PAN` explicado al primer uso; «Expected / But was» leído línea por línea; el código 0 con todo `Skipped` (EJ-N1.17, paso 8) como trampa. Queda declarado: «puerto» y «doble» se usan con la remisión a U-N1.5 y T-N5.2.2, sin redefinirlos.

**Decisiones técnicas (se avisan):**
1. EJ-N1.13 se describe entero en T-N5.1.1 (paso 3, falla provocada: muestra «una pregunta por prueba» con salida real) y T-N5.1.2 a T-N5.1.4 lo usan por id. `TR` §3 lo daba sólo a T-N5.1.4.
2. T-N5.1.3 lleva EJ-N1.13 (la cuenta por nivel de sus 32 pruebas: 20 + 7 + 1 + 4 de referencias), no «ninguno»: ningún recuento de Lab-E2E entra como hecho (`TR` §9, K17).
3. El ejercicio de evaluación (cinco afirmaciones de HC-2, HC-7 y HC-8) va en la parte 5 de T-N5.1.4, con pistas y sin respuesta; dos más van resueltas en T-N5.1.2.
4. Citas web abiertas hoy (R3): Microsoft *Testing in .NET* y *Best practices*; Fowler *TestPyramid*; Dodds; Martin. Las de `PAN` [B:1], [B:4] y [B:8] se reabrieron y coinciden.
5. El Plan se cita en comentario `<!-- etapa 6 -->` (PC:L237, PC:L326, PA:L239) y no va a «Fuentes» (carta 019 §5: sólo públicas).
6. Mermaid sin validar con herramienta (no hay CLI instalada); el de T-N5.1.2 se rehízo sin subgrafos anidados.
7. No se nombra fuente privada, host ni `KB-MESA`; `DEV` no se cita.
