# U-N3.3 · Escritura (fase 1214, cap. 29)

2026-12-09. Mesa de escritura (019 §2.3; despacho 1214). Voces: V-NET con V-WEB, V-EDM, V-ACA, V-NOV.

**Caracteres (`wc -m`):** apertura 4.999; T-N3.3.1 37.603; T-N3.3.2 54.004; T-N3.3.3 32.797; total 129.403 (`TR` §3: 18.000, SIN MEDIR → 7,2×). Sube por M4: todo lo escrito a mano de EJ-N3.9 va completo (dos `Program.cs`, controlador, contexto, `DependencyInjection`, reenvío, endpoints, transformers, página, y las pruebas de API y panel). Código y salidas insertados por script desde `RG/`, copia literal. No se recortó (M13).

**Lo que `PL` 0.4 no resolvió:**
- Archivos de U-N4.9 que sólo cambian (`Navegacion.razor`, `panel.css`, `_Imports.razor`, `Home.razor`): van como `diff` o como el bloque que se suma, no completos. Completos repetirían U-N4.9.
- La migración generada no se copia (M4), sólo su orden y la columna `PasswordHash`.

**V-NOV marcó y quedó:** «anillo de claves», «Data Protection» y *loopback* (definidos en T-N3.3.2); por qué 401 si se llama *Unauthorized* (dicho); «challenge/forbid» (parte 2 de T-N3.3.1); por qué el ingreso es un endpoint (dicho en T-N3.3.2).

**Decisiones técnicas que se avisan:**
1. **Identity como el sistema del Plan:** criterio del material, con `PC:L232`, `PG:L199` y Blazor Learn; P-12 sigue SIN VERIFICAR, y el texto lo dice. Se cita también que Microsoft recomienda otras soluciones para APIs abiertas: con K-I.1 no aplica (criterio de la guía).
2. **401 sin `WWW-Authenticate`** con la cookie (paso 7.1), contra RFC 9110 según la cita de Learn: anotado, sin cambiar el ejemplo. **Pendiente de la presidencia** decidir si EJ-N3.11 lo agrega.
3. **SIN VERIFICAR, sin medir:** el 403 (llega con EJ-N3.11); sello de seguridad; bloqueo por intentos; algoritmo del hash; reenvío desde un evento interactivo (sólo SSR medido); directorio de claves en volumen compartido (E4).
4. **EJ-N3.7:** «ruta y revisión: A CONSTRUIR, al publicarse», como en U-N3.7; no se describe su salida. `REST` no se cita (sin versionar); `TAUTH` sí, en `19fa5b9`.
5. **Plan de Trabajo** citado con su ancla (`PC`, `PA`, `PG`), carta 019 §5. `IDEA:L200` no se cita: el primer arranque se ancla en `MR` §4 y `CDE` §6.
6. Directorio de claves entre contenedores: remite a U-N6.5.
7. Spring y React: no se usaron.

**Fuentes abiertas (R3), 2026-12-09:** Learn *Overview of ASP.NET Core Authentication*; *Share authentication cookies*; *Introduction to Identity*; *Cookie login redirects are disabled…*; *Blazor authentication and authorization*; *Blazor additional scenarios*; *Configure JWT bearer*; RFC 9110 §15.5.2 y §15.5.4.

**R5:** «"Cookie login redirects are disabled for known API endpoints" .NET 10»; «share authentication cookies ASP.NET Core Identity data protection»; «Blazor token handler DelegatingHandler HttpContext».

**G1 y G2, de la mesa:** siete partes en los tres temas; siete filas; tres mermaid; cabeceras con estado. Abierto: `<rev>` de EJ-N3.8 y EJ-N3.9 (sin commit en `RG/`), lo fija la presidencia.
