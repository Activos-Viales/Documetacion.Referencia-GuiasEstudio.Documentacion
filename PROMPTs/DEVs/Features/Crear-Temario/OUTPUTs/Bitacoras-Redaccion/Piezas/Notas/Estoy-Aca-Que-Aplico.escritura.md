# 02-Mapa-Conceptual/Estoy-Aca-Que-Aplico.md · escritura (unidad 1, escritor A)

Voces: V-EDM, V-ACA, UX, V-NOV. Sin cómputo.

**Largo** (`wc -m`): 22.488, con 105 ids enlazados. Bajo 30.000; no se compara con el rango de la regla 13.

**Método.** Las tres tablas que pide `ART` L1527 (A PRODUCIR, etapa 5):
- **Por escenario:** núcleos de `ART` §2.1, y las unidades por la columna «Foco · esc.» / «Escenario» de cada tabla de §5 (extraída con `grep '^| U-N'` sobre L597-L1350). «Por dónde entro» sale de los incrementos del marco (§5): I2 → E1, I3 → E2, I6 → E3, I5 → E4, I0 → E7. Es criterio de la pieza y lo dice el texto.
- **Por contexto:** las mismas tablas, la marca C1 a C5 o CTX-EXISTENTE de cada unidad; «Qué cambia», del marco §3.
- **Por artefacto:** `Caso-De-Estudio.md` §7 para historias, diccionario, catálogo y matriz; las demás filas, por los objetivos y temas de `ART` §5 y las plantillas que existen en `BR/Guias/*/Plantillas/` (guías 2, 3 y 5).

**Decisiones técnicas (se avisan).**
- **Guía 5:** sigue a `TR-G5` y a sus capítulos escritos (el rediseño manda sobre `ART`; 1240 con OK). Sus temas dicen «Escenarios: E1» (U-N8.0 a U-N8.2) y «E1, E2» (U-N8.3, U-N8.4); `ART` le daba E7 a U-N8.0, U-N8.1, U-N8.2 y U-N8.4. La guía 5 sale de E7 y queda en E1 (entera) y E2 (U-N8.3, U-N8.4). Para la errata 2.1.3: `ART` §2.1, fila E7, «N8 (U-N8.0, con la porción E1)». C4 en U-N8.2 queda como dice `ART`, sin verificar contra el rediseño.
- **U-N7.3 en E2:** entra por el incremento I3 del marco, no por la columna de escenario (la guía 3 es toda E7).
- **E6:** la frase de ausencia es estrecha: «en las tablas de unidades del temario, es la única que lo nombra». Búsqueda: `grep -n 'E6'` sobre `ART` (20 líneas; sólo L168 y L1350 son de escenario).
- Saqué «guía 2 (U-N5.3)» de los usuarios del contrato OpenAPI: no lo verifiqué.

**Remisiones.** Enlaces armados con un script que comprueba cada id con `grep '^##\+ <id> '` en `BR/Guias/*/U-*.md`. Todos existen salvo **U-N13.8**, que va con `<!-- etapa 6: sin escribir -->` (la parte 2 de la guía 7, que entra por la cohesión).

**V-NOV marcó:** «escenario», «contexto», «unidad» y «tema» al abrir; quedaron definidos en una línea o remitidos al marco. «Product Goal», «Sprint Goal» y «Sprint Backlog» llevan su nombre en castellano en la tabla de artefactos.

**Lo que `PL` no resolvió:** la forma de una pieza que no es capítulo. Usé la de los documentos del marco: índice, anclas propias (`ea-*`, `ms-*`, `mc-*`) y fuentes al final, sin las siete partes.
