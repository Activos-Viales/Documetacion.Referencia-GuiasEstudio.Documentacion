# 00-Como-Leer: notas de la mesa de escritura (fase 1151, 2026-12-09)

Voces: V-AGI, V-EDM, V-ACA, UX y V-NOV (TR §0). Sin ejecutor ni contenedores: no se pidió turno.

## Caracteres (`wc -m`)

| Parte | Caracteres |
| --- | ---: |
| Apertura | 3.543 |
| 0.1 La lámina | 5.805 |
| 0.2 El caso, los ejemplos y la plantilla | 2.705 |
| 0.3 Cómo está armado cada capítulo | 1.631 |
| 0.4 La marca PPS y la ruta | 1.445 |
| 0.5 Cuatro palabras y Fuentes | 2.259 |
| **Total** | **17.388** |

Debajo del rango de la carta 026 (línea 13) por diseño (decisión 8 del despacho): no es una unidad ni trae secciones con siete partes. El trazado estimaba unos 6.000 para la apertura y la lámina (TR §7); la diferencia son la tabla capítulo → cajas, la plantilla que crece y la ruta de la PPS.

## Lo que `PL` no resolvió

- `PL` no tiene forma para el capítulo 0. Se usó la apertura de §4 sin marca PPS, con la línea «Sin marca PPS: no es una unidad…», porque inventar una marca sería afirmar qué usa la PPS. Las secciones van como 0.1 a 0.5, con anclas `g3-como-leer-n`, igual que el capítulo 8.
- Las tres preguntas de 0.1 llevan pista (carta 026, línea 10).

## V-NOV

- «Período», «Encuentro», «terminado» y «tarea n del Plan» (los tres sentidos de «T1»), una línea cada uno en 0.5. En la ruta no se usa «T1–T2»: dice «tareas 1 y 2, hasta 16 h».
- El «malo» del Sprint Goal se explica, como pide TR §6.
- «SAER» no hace falta en el capítulo 0: lo da U-N7.2.
- La lámina dice «el inspector» y HC-2 dice «persona de carga». El texto lo aclara en una frase.

## Decisiones técnicas (se avisan)

1. Encuentros, horas y terminado verificados contra el Plan (`FPT:L496-L504`, `L860-L867`, `L1555-L1564`, `L2347`). Las anclas van sólo en comentarios de etapa 6.
2. Las citas de `SG` se verificaron con `curl` (200, 34.943 bytes, 2026-12-09): «fixed length events…» y «The Sprint Backlog is composed of…», literales.
3. Equivalencia con LC-00 2.1 (B1 a B8, leídos del `.def.json`): una línea y un comentario que manda la diferencia de B8 a la errata de LC-00 (decisión 4). El texto explica que el subconjunto es el período (caja 9) y el Sprint Backlog es el plan (caja 11), con la cita de `SG`, sin hablar de la errata.
4. La caja «Con C» se describe como contraste, con remisión a U-N8.1 por id, y sin bajada ni promesa (decisión 5). La guía 3 se declara legible sin la 5.
5. La imagen se enlaza como `Lamina-Workflow.png` (TR §7), con un comentario a la LG-03 2.1.
6. No se nombran `IDEA` ni rutas de la bitácora. Lab-Documentos se nombra como público.

## Para la presidencia o la 1325 (no se tocó la lámina)

- LG-03 E-P3c y MB-P3 escriben «Como inspector…» para el alta de tramo. HC-2 dice «Como persona de carga…» (`Caso-De-Estudio.md` §3.2).
- La caja SDD de LG-03 remite a T-N8.1.1, y los capítulos, a U-N8.1. Lo ve la cohesión.
