# U-N3.2 · Escritura (fase 1146, cap. 26)

Fecha: 2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1146). Voces: V-NET con V-WEB, V-EDM, V-ACA, V-NOV.

**Caracteres (`wc -m`):** apertura 4.764; T-N3.2.1 37.574; T-N3.2.2 12.461; T-N3.2.3 26.553; T-N3.2.4 16.970; total 98.322 (`TR` §3: 24.000, SIN MEDIR → 4,1×). Lo que sube: el código escrito a mano, completo (M4): `Program.cs`, el controlador, la prueba del contrato con su fábrica, el contrato JSON, `Firma.cs`, los dos transformers, el token y la prueba con token. No se recortó (M13). El código y las salidas se insertaron por script desde `RG/`: son copia literal de los archivos y de `SALIDA.md`, con sus líneas.

**Lo que `PL` 0.4 no resolvió:**
- Un ejemplo que atraviesa el capítulo (EJ-N3.6): se usó el «Ejemplo base» de §4, pensado para la guía 4.
- Un archivo de prueba que sirve a cuatro temas: completo en T-N3.2.1 y nombrado por prueba en los demás.
- Las remisiones a N1, N2 y N4 van `<!-- etapa 6 -->`, como en U-N3.1.

**V-NOV marcó y quedó:** «transformer» antes de definirlo (remisión a T-N3.2.2); «política por omisión» en la falla de T-N3.2.1 (remisión); «Bearer» y JWT (definidos en T-N3.2.4); por qué el 401 y no el 404 sin `MapOpenApi` (explicado con EJ-N3.5 al lado); `?ruta=` en el `POST` de la prueba (dicho).

**Decisiones técnicas que se avisan:**
1. **EJ-N3.4, re-rotulado A CONSTRUIR** (compuerta `DET:L167`; aviso del ejecutor: `Guides/RestAPI/` sin versionar en LD). Lo cubre EJ-N3.6. Choca con G2: **pendiente de la presidencia**, construir o retirar (como EJ-N3.1 en U-N3.1).
2. **`REST` no se cita** (sin versionar). Las partes 2 se apoyan en OpenAPI 3.1.1 y dos páginas de Microsoft Learn (vista 10.0), abiertas el 2026-12-09, con cita literal.
3. **Sin medir, marcado SIN VERIFICAR:** que sin `ProducesResponseType` el generador no vea los códigos; que un null explícito dé 400; que la API rechace `"12.5"`; Scalar en un navegador (campo del token y `Authorization`). El `number|string` por omisión se cita como nota de `SALIDA.md`, sin captura.
4. **Diseño del bacheo en el contrato** (direcciones y 404): criterio del ejemplo, dicho en el texto; HC-4 y HC-6, fuera.
5. **T-N3.2.4 «cuándo no aplica»:** con K-I.1 el panel va con cookie y la API de EJ-N3.6 pide Bearer en todo (`FallbackPolicy`). Lo resuelve U-N3.3 (1214); el texto lo dice sin predecirlo.
6. **Spring y React:** no se usaron; ninguna equivalencia verificada hacía falta.
7. EJ-N3.5 y EJ-N3.6 sin commit en `RG/`: «Dónde» lo dice; la revisión la fija la presidencia.

**R5, consultas que encuentran las fuentes:** «ASP.NET Core 10 generate OpenAPI documents MapOpenApi»; «ASP.NET Core customize OpenAPI document transformer Bearer»; «OpenAPI 3.1.1 security requirement object».

**G1 y G2, de la mesa:** siete partes en los cuatro temas; siete filas (juntadas con M8); dos mermaid; cabeceras con estado. Queda abierto EJ-N3.4 (decisión 1).
