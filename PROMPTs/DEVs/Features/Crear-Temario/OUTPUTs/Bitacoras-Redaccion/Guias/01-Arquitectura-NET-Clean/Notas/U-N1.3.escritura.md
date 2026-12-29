# U-N1.3 · escritura (fase 1144, cap. 6)

Voces (TR §1): V-NET, V-EDM, V-ACA, V-NOV. Archivo: `U-N1.3.md`.

**Caracteres (`wc -m`):**

| Parte | Caracteres |
| --- | --- |
| Apertura con ejemplo base | 5.139 |
| T-N1.3.1 | 15.930 |
| T-N1.3.2 | 12.876 |
| T-N1.3.3 | 24.255 |
| Total | 58.200 |

TR estimaba 18 mil (3,2×). La mayor parte es código completo (M4) y salida citada. No recorté (carta 019 §5).

**Lo que PL no resolvió:**
- Un ejemplo base que trae piezas de capítulos posteriores (`Tramo`, de U-N1.4, y `AltaDeTramoHandler`, de U-N1.5). Lo resolví como prerrequisito invertido dentro del ejemplo: «se dan hechos; se aprenden en U-N1.4 y U-N1.5».
- Ejemplos de otro capítulo de la misma guía (EJ-N1.2, EJ-N1.3, EJ-N1.7) que se presentan antes (cap. 4) o después (cap. 7). Usé «ver T-N1.10.x» para todos. EJ-N1.7 remite hacia adelante (T-N1.10.4).
- La revisión de EJ-N1.14 en `RG/`: la carpeta todavía no tiene commit. Puse «pendiente del commit que versione la carpeta». Al hacer el commit hay que poner el hash.

**V-NOV marcó y quedó:**
- «Ámbito», «descartar», «unidad de trabajo», «puerto/adaptador», «método de extensión», `sealed` e `Interlocked`: los definí en una frase en su primer uso.
- «¿Por qué la prueba usa `GetRequiredService` si es antipatrón?»: agregué una línea que dice que en la prueba hace de ASP.NET Core.
- «Los números cambian entre corridas»: lo dije explícitamente y señalé que las pruebas comparan, no fijan números.
- «El mensaje nombra `UnidadDeTrabajoEnMemoria` y no la interfaz»: lo expliqué con la observación de `SALIDA.md`.

**Decisiones técnicas (se avisan):**
1. EJ-N1.14 va como ejemplo base del capítulo (PL §4), porque atraviesa los tres temas: la inversión (`ITramoRepository`), el composition root (`Program.cs`) y los ciclos de vida.
2. Todo lo de la falla provocada sale literal de `SALIDA.md`. Quedaron SIN VERIFICAR dos cosas: que la unidad n.º 1 sea la del ámbito raíz, y que la prueba sin entorno fijado corra en Development. El efecto con EF Core real queda con las dos citas de las fuentes, sin corrida. El diagnóstico se remite a T-N1.10.7 y EJ-N1.22.
3. Abrí tres páginas de Microsoft Learn (overview, service-lifetimes y guidelines) para las citas literales, el 2026-12-09. El término «captive dependency» y «Do not resolve a scoped service…» salen de ahí. El ancla de ARQ se re-midió en la revisión `19fa5b9` (L256-L258, L434, L439-L441, L463-L467, L531 y L2424).
4. En la parte 3 de T-N1.3.3, el circuito de Blazor como ámbito en C2 va SIN VERIFICAR, con remisión a U-N4.1.
5. Sin Spring acá: el contraste es de T-N1.10.8.
6. La pregunta del segundo concepto de T-N1.3.1 (la inyección) y la del segundo concepto de T-N1.3.3 (la dependencia cautiva) son redacción propia, porque ART da una sola pregunta por tema. No contienen el término.

**G1 y G2:** aplicadas a los tres temas: siete partes, siete filas, fuentes públicas en la parte 7, ningún AC sin `SALIDA.md`. Para `sdk_validado`: «SDK 10.0.403 (EJ-N1.14, 2026-12-09)».
