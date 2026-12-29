# U-N4.2 · escritura (fase 1147, cap. 34)

2026-12-09. Mesa de escritura (carta 019 §2.3; despacho 1147). Voces: V-NET con V-WEB y V-UX, V-EDM, V-ACA, V-NOV.

**Caracteres (`wc -m`).** Apertura 4.308 · T-N4.2.1 22.969 · T-N4.2.2 32.203 · T-N4.2.3 20.274 · total 79.754 (prosa 47.914; bloques 31.841). El trazado estimaba 18 k: 4,4×, por M4 (código del panel completo). No se recortó (carta 019 §5).

**Lo que `PL` no resolvió**
1. M4 frente a las pruebas: las de `Panel.Tests/Alta/` (≈21 k, bUnit) no se transcriben; se nombran y se remite a T-N5.5.2. La revisión de U-N4.9 marcó M4 incompleto (P2): decidir si las pruebas cuentan como «escritas a mano» cuando su técnica es de otra guía.
2. `FLU-ALTA-TRAMO.md` va partido: el flujo en T-N4.2.1 y la tabla en T-N4.2.2; entre las dos, completo.
3. Ejemplo base (PL §4) en la apertura para EJ-N4.10; cada sección lo nombra.
4. «Dónde» de EJ-N4.10: revisión pendiente del commit (como U-N4.1).

**V-NOV**
- Mermaid, rama, `HttpClient` tipado, enumeración, microcopy: definidos y al glosario.
- `EditForm`, `ValidationMessageStore`: se usan y se remiten a T-N4.3.1 (declarado en el texto).
- 400/422 y ProblemDetails: remitidos a T-N3.1.3; bUnit, a T-N5.5.2.
- «¿Por qué dos POST con el botón deshabilitado?»: explicado tras la falla 2.

**Decisiones técnicas que se avisan**
1. El 422 con `errors` por campo (decisión del ejecutor): T-N3.1.3 dice que el 422 trae sólo `detail`. El capítulo lo presenta como cambio de la copia. EJ-N4.11 y EJ-N4.20 pueden no tenerlo: conviene unificar (U-N4.3).
2. Contraste AS-IS con el sistema de referencia (N4 §4.2): omitido; su fuente no está en `VIS`.
3. Errata para `ART`: «Ninguna localidad…» está en `Localidades.razor.cs:L167` en `1f02f40`; `ART`/N4 dicen L82 (revisión vieja).
4. Equivalencia con React en T-N4.2.2 (*Reacting to Input with State*); sin Spring: no hay par.
5. Filas E2: el alta del bacheo «pide» el mismo flujo, como criterio de esta guía; no se citó la salida de EJ-N4.11.
6. La rama del circuito cortado en `Enviando` queda A CONSTRUIR (`DOC-UX:L232`).

**Fuentes web (R1, R3), abiertas el 2026-12-09:** react.dev/learn/reacting-to-input-with-state; Microsoft Learn *Blazor forms validation* (10.0, act. 2026-12-02); RFC 9110 §15.5.1 y §15.5.21. R5: «react reacting to input with state visual states», «blazor ValidationMessageStore server errors», «rfc 9110 422 unprocessable content».

**SIN VERIFICAR:** el mermaid sin dibujar; la pantalla en un navegador; el digest de PostGIS.

G1 y G2 aplicadas por tema. Sin BLOQUEO.
