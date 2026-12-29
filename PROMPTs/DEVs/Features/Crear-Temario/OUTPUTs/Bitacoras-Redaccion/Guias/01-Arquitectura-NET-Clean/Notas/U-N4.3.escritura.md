# U-N4.3 · escritura (fase 1147, cap. 35)

2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1147). Voces: V-NET con V-WEB y V-UX, V-EDM, V-ACA, V-NOV.

**Caracteres (`wc -m`).** Apertura 7.598 · T-N4.3.1 31.041 · T-N4.3.2 42.060 · T-N4.3.3 47.143 · T-N4.3.4 19.167 · T-N4.3.5 21.748 · total 168.757 (bloques de código y salida 88.779). TR estimaba 30 k: 5,6×, por M4 (AbmDeTramos.razor de 22 k y el centro completo). No se recortó (carta 019 §5).

**Lo que `PL` no resolvió**
1. M4 con dos soluciones completas: van completos los archivos que cada sección enseña (AbmDeTramos.razor una vez, en T-N4.3.2; fragmentos en .3.1 y .3.5). Repositorios, consulta de bacheos, DI y pruebas: nombrados y remitidos (T-N2.1.2, T-N5.5.2), como U-N4.2.
2. Ejemplo base: EJ-N4.20 en la apertura; EJ-N4.11 descrito entero en T-N4.3.1 y citado en .3.3 y .3.5 (PL §5.1).
3. EJ-N4.12 (AC, de la 1214): nombrado por id en la apertura y en .3.3, remitido a U-N4.5, sin salida.
4. «Dónde»: revisión pendiente del commit que versione las carpetas.

**V-NOV**
- Definidos y al glosario: ABM, anotación de datos, inyección de SQL, objeto de valor, cadena de consulta, paginar, acuse, loopback, 2xx, LIKE, toast.
- `Wizard` y `Dialog` se usan antes de U-N4.4 (cap. 36): declarado como prerrequisito «se usa hecho».
- La PI de T-N4.3.4 dice «ordenado por nombre»; el tramo no tiene nombre: aclarado en la parte 2 (errata menor para `ART:L867`).

**Decisiones técnicas que se avisan**
1. 422 con `dato` (EJ-N4.11, EJ-N4.20) frente a `errors` (EJ-N4.10): se describe lo medido, se remite a T-N4.2.3 como dueña y queda un comentario «pendiente de la presidencia» en T-N4.3.3.
2. «Nunca toasts», «Nada en localStorage», «el acuse sobre el resultado»: trasladados sin nombrar su origen; lo no demostrado por EJ-N4.20 va como criterio del material, SIN VERIFICAR (toast; F5 en navegador; lector de pantalla).
3. `[SupplyParameterFromQuery]` con `int?` ante `page=abc`: SIN VERIFICAR (la página de MS no lo dice; no se midió).
4. Contraste nuevo en T-N4.3.3: `LocalidadPolicy` copiada en Web, ApiWeb y MAUI de LE (`git diff --stat` en `1f02f40`: 2 líneas, sólo el namespace).
5. Falla 1 de EJ-N4.11: el valor guardado con 1.234 no está en la salida: SIN VERIFICAR.
6. Sin equivalencias Spring/React: el tope de 3 páginas (R1) se usó en MS Learn.
7. EJ-N4.5 citado en `1f02f40` (remoto), no en el clon `59399ba`.

**Fuentes web (R1, R3), abiertas el 2026-12-09:** MS Learn *Blazor forms validation* (10.0, act. 2026-12-02); *Blazor navigation*, «Query strings» (10.0, act. 2026-12-02); *SQL Queries - EF Core* (act. 2026-11-04). R5: «blazor ValidationMessageStore server errors», «blazor SupplyParameterFromQuery supported types», «ef core FromSql interpolated parameter compose».

**SIN VERIFICAR:** el mermaid sin dibujar; la pantalla en un navegador; el digest de PostGIS.
