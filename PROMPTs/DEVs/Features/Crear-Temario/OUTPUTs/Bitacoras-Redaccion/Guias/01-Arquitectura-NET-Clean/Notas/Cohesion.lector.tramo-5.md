Lector, tramo 5 de 12 (1163) · 2026-12-10 · U-N2.3, U-N2.8, U-N2.4, U-N2.5 (266.380 car.), sin editar

| Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- |
| PAR | U-N2.5:L496-L520 | «# RN99990040 en la base: … FechaDeAlta = 2026-12-09T11:34:39» | Copia la corrida de EJ-N3.15, que ya está en U-N3.6:L492-L514. La hora no está en `RG/Ejemplos/01-Clean/EJ-N3.15-…/SALIDA.md`, que dice 13:33:03 (L277). Resumir en 2 líneas y remitir a T-N3.6.1. T-N2.5.1 mide 48.406 car. (>30.000) |
| PEND vigente | U-N2.3:L248, L254, L256, L393, L395, L399, L401, L536, L652 | «¿Qué busco…? Columnas obligatorias que…» | La decisión de las 11:47 manda quitarlas: siguen. Son 9, no 6 |
| NE | U-N2.4:L248, L250, L252, L254, L643, L645, L647, L837, L839 | «¿Qué pasa si aplico dos veces…? Nada la segunda vez» | Mismo defecto: el crítico extiende la regla. Los «¿Cuándo no aplica? <respuesta>» se repiten en cada tema: que decida si entran |
| PEND vigente | U-N2.3:L4, L10 · U-N2.8:L10 · U-N2.4:L4, L10, L321, L709, L733, L837 | «(cuerpo, L343)», «(anexos, L239)» | El ancla del Plan, a la vista. Pasarla a comentario (pendiente 1236). U-N2.5 cita por «Anexo A.3», «Anexo C»: dos formas para la misma fuente |
| NE | U-N2.8:L38, L296, L482 · U-N2.4:L61, L333, L725 | «Va al glosario común.» | Nota de obra, a la vista del pasante. Quitar la frase y mandar los términos al glosario (1160) |
| NE | U-N2.8:L65 | «C3: hace falta desde I2» | I2 sin enlace. Poner `[I2](#mr-incrementos)` |
| VOC | U-N2.5:L64, L70, L76, L608 | «PostgreSQL 19» (`/docs/current/`) | El ejemplo corre la 18, y U-N2.4:L695 cita `/docs/18/`. Unificar en la 18 |
| PAR | U-N2.8:L80-L95 · U-N2.4:L196-L216 · U-N2.5:L105-L120 | `docker run -d --rm --name ej-n2-…-pg … --tmpfs` | El mismo bloque está en 11 capítulos, y también las precondiciones (U-N2.3:L93, U-N2.4:L23, U-N2.5:L23, U-N2.8:L76). Que el crítico decida si va uno solo, en `RG/Ejemplos/01-Clean/`, remitido por ruta |
| Contradicción | U-N2.4:L666 | «`Caso-De-Estudio.md` §4.4 y §8 dicen… «La base no restringe sus valores»» | EJ-N2.9 sí los restringe. El capítulo lo declara. ¿El caso anota la excepción? (crítico) |
| PEND vigente | U-N2.5:L329 | «(sin los `using`)» | Sigue el hueco de M4 (pendiente 1235) |
| PEND vigente | U-N2.3:L25 y en los 4 | «EJ-N2.8 (AC: …)», «EJ-N2.5 (E, texto)» | Las marcas E y AC no se explican: va la línea de la apertura (pendiente 1236, para toda la guía) |
| PEND hecho | U-N2.4:L331, L25 | «se midió en el paso 15»; el digest | Corridas de la 1145 (el cambio de nombre y el digest) |
| PEND hecho | U-N2.4:L22, L25 | «Los demás ejemplos de la guía no llevan el catálogo»; `aa7a889` | La revisión de EJ-N2.9 y por qué la cadena no lleva el catálogo |
| PEND hecho | U-N2.5:L522-L540, L323, L124-L136 | `Limite_ExecuteUpdate…` (paso 13); script `Trazabilidad Inicial` (paso 12); órdenes de los pasos 3, 7 y 8 | 1145 y 1235 |
| PEND hecho | U-N2.8:L521 | «también con la ruta al `.csproj` (paso 14)» | H8 de la 1145 |

**REM.** No falta ninguna. `grep -o '](#…)'` en los cuatro y `grep -rln 'id="<id>"'` en `BR/Guias/` y `BR/01-Marco-De-Referencia/`: 0 faltantes. `mr-escenarios` y `mr-contextos` están en `Marco-De-Referencia.md`; `anexo-mapeos` está en `Anexo-Mapeos.md`.

**V1 y la 1397.** Se buscó con `grep -c` «SDD estándar», «estándar de la industria», «del PO», «quien pidió», «I5» e «ID-1»: 0 en los cuatro.

**Letras A, B y C.** Cumplen la regla del marco (`Marco-De-Referencia.md:L133`): cada vez dicen si son perfil, porción o método.

**Los tres más graves**
1. U-N2.5:L496-L520: copia una corrida de EJ-N3.15 que ya no coincide con su `SALIDA.md` y es de otro dueño (T-N3.6.1), en la única sección del tramo que pasa los 30.000 caracteres.
2. Las preguntas guía traen la respuesta en la pregunta: 9 en U-N2.3, donde la decisión de las 11:47 sigue sin aplicarse, y 9 más en U-N2.4.
3. Los números de línea del Plan quedan a la vista del pasante, en 9 lugares, y hay dos formas de citarlo.
