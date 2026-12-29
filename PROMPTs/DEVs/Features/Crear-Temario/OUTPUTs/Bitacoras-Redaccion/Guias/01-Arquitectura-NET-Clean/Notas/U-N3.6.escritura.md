# U-N3.6 · Escritura (fase 1214, cap. 32)

2026-12-09. Mesa de escritura (019 §2.3; despacho 1214). Voces: V-NET con V-WEB, V-EDM, V-ACA, V-NOV (`TR` §1 no nombra).

**Caracteres (`wc -m`):** apertura 6.335; T-N3.6.1 50.616; T-N3.6.2 12.805; total 69.756 (`TR` §3: 12.000, SIN MEDIR → 5,8×). Código y salidas insertados por script desde `RG/` (copia literal; recortes de `SALIDA.md` marcados «(…)»). **Alarma (carta 026 §3.13):** T-N3.6.1 pasa de 30.000; ≈33.000 son M4 (adaptador, dos pruebas completas, contrato, tres `diff`) y M5 (pasos 6, 7 y 8). Cuatro definiciones, no cinco: «sin autor no se escribe» va dentro de la tercera.

**Lo que `PL` 0.4 no resolvió:**
- T-N3.6.2 sin pregunta propia y con un segundo concepto (cómo sabe la base en quién confiar): primer bloque «Pregunta: la de T-N2.2.2» con respuesta aplicada; el segundo, con pregunta propia, porque no lo dice T-N2.2.2.
- Pistas y órdenes (carta 026, desde la 1215): puestas igual, como U-N3.5. Anclas del Plan sólo en comentario `<!-- etapa 6 -->`.

**V-NOV marcó y quedó:** «suplantar» (definido); qué es `IHttpContextAccessor` (una frase); el patrón `{ IsAuthenticated: true, … }` (explicado tras el código); por qué `postgres` en las pruebas (párrafo propio en T-N3.6.2); «Consulta» de la base frente al nivel 1 (qué no es); asignación masiva (OWASP).

**Decisiones técnicas que se avisan:**
1. Puerto, interceptor, `SinAutor`, columnas y migración se remiten a T-N2.5.1 (idénticos a EJ-N2.11, comprobado con `diff`; la migración sólo suma `Bacheos` al `GRANT`). Se muestran enteros lo nuevo y el `diff` de `DependencyInjection.cs`, `Program.cs` y `ApiConBase.cs`.
2. Falla 1: los archivos «malos» están fuera de `RG/`; el lector la reproduce con los tres `diff` de la `SALIDA.md`.
3. SIN VERIFICAR: el alta con una cuenta del rol `tramos_aplicacion` sin superusuario; el alta desde el panel (no tiene alta en la cadena); el código de `JsonUnmappedMemberHandling.Disallow`.
4. HC-8, criterios 3 y 4: no medidos (sin modificación ni endpoint de bacheo); dicho en «Qué deja» y en E2.
5. Spring: `AuditorAware` de Spring Data JPA 4.2.0. React: no.
6. El 500 de la falla 2 se atribuye a `SinAutor` por el código (la `SALIDA.md` no muestra el mensaje); dicho así.

**Para la presidencia:** `<rev>` de EJ-N3.15 (sin commit en `RG/`); T-N3.6.1 sobre la alarma de largo.

**Fuentes abiertas (R3), 2026-12-09:** Learn *Use HttpContext in ASP.NET Core* (act. 2026-12-03); *ClaimsIdentity.IsAuthenticated* (act. 2026-07-01); *Handle unmapped members during deserialization* (act. 2025-01-31); OWASP *Mass Assignment Cheat Sheet*; Spring Data JPA 4.2.0 *Auditing*; PostgreSQL 19 *System Information Functions*. Búsqueda R5: no hizo falta; las URL salieron de las notas del ejecutor, de U-N2.5 y de la documentación oficial conocida.
