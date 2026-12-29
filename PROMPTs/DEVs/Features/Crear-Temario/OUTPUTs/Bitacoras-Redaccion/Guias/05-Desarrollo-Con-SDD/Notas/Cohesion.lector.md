Método: lector de la pieza (carta 037 §3.1; despacho 1163), sin cómputo · 2026-12-10 · guía 5, U-N8.0 a U-N8.4 (338.919 car.), 1 de 1

# Cohesión · lector de la guía 5

Remisiones: los 73 ids de `](#…)` tienen un solo `id="…"` en `BR/Guias/` y el marco, sin contar `Notas/diffs/`. Ninguna sección pasa de 30.000.

## Los tres más graves

1. **VOC contra el marco.** U-N8.1:L8 enlaza `#mr-lineas`, y `Marco-De-Referencia.md`:L190 define C como «Parte del mismo descenso de producto que B y lo sigue con el ciclo de especificación del curso: constitución, Research…, Build». La guía dice lo contrario (U-N8.0:L17; U-N8.1:L64 y L245).
2. **Falta la apertura de la guía, y la guía 8 no aparece.** U-N8.0:L1 empieza en «**Parte 1 · El diseño**». `grep -n -i 'guía 8\|SDD en equipo' U-N8.*.md`: 0. U-N8.3:L224 dice «otra guía, que todavía no está escrita», pero la guía 8 cerró.
3. **EJ-N8.10 sigue «A CONSTRUIR»** (U-N8.1:L64 y L149), y `RG/Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md` ya existe. El enlace es de esta fase (decisión 10).

## Hallazgos

| Tipo | Archivo:L | Cita | Propuesta |
| --- | --- | --- | --- |
| VOC | U-N8.1:L8; marco L190 | ver el punto 1 | Errata del marco §7, según `TR5` §1. A LA PRESIDENCIA si el marco no es de la 1163 |
| PEND·vigente | U-N8.0:L1 | sin apertura | La arma el aplicador desde `TR5` §2: la línea de Spec Kit y «Cómo trabaja un equipo con SDD está en la guía 8», con enlace (despacho §3) |
| REM | U-N8.3:L224 | «tema de otra guía, que todavía no está escrita» | «…es de la guía 8, [T-N14.5.3]». `id="t-n14-5-3"` está en U-N14.5.md |
| REM·PEND | U-N8.1:L64, L149 | «EJ-N8.10, A CONSTRUIR» | Enlace a `Comparacion.md`, sin «A CONSTRUIR» |
| V1 | U-N8.2:L235 | «porque quien pidió la funcionalidad lo exige» | Es cita literal del agente: parafrasear («porque la frase lo exige…») o pasar la cita a «quien hizo el pedido» con […] |
| NE | U-N8.0:L131; U-N8.1:L22, L127 | «(AC)», «(E, contraejemplo)», «(Ext)» | Sin explicar en la pieza. Va en la línea de la apertura que explica E, E\*, Er, AC y Ext (carta §3.2) |
| NE | U-N8.0:L6, L24 (y cada sección) | «Marca PPS: sin fuente en el Plan (ruta C: esencial)» | «Marca PPS» y «ruta C» no se explican. Apertura, o remisión a `PLAN` §4.4 en `RG/` |
| NE | U-N8.0:L36, L561; U-N8.1:L34, L238; U-N8.2:L219; U-N8.4:L859 | «que van al glosario común» | Nota de redacción: quitarla, o remitir al glosario de `Anexos/` |
| NE | U-N8.2:L75, L415; U-N8.3:L86, L409 | «El temario da B «no aplica»» | Dejar sólo el motivo, sin nombrar el temario |
| NE | U-N8.1:L159 | «¿por qué la ficha 1.1 no decide…?» | En L147: «la primera ficha… la segunda». Usar el mismo nombre |
| NE | U-N8.2:L243, L292 → U-N8.3:L289 | «veinte criterios» → «los 24 criterios» | En U-N8.3:L96, una línea con lo que sumó clarify |
| NE | U-N8.4:L654 frente a L741 | «La primera vez…» / «la segunda vez que se levantó la API» | Un solo relato del 139 |
| NE | U-N8.4:L928 | «Los ocho hallazgos…» | L921 no da el total |
| VOC | U-N8.0:L451; U-N8.1:L238; U-N8.2:L44; U-N8.4:L15 | «Esta guía los escribe con punto» | U-N8.0 usa el guion y dice que el punto «no es un comando». Una convención, en T-N8.0.4, y remisiones |
| VOC | U-N8.0:L351, L397 | «Un SDD propio… la LG-05» | El rótulo en `RG/` es «Variante: SDD continuo» (decisión 6). Usar el mismo nombre |
| VOC·PEND | U-N8.1:L17, L224 | «T-N8.1.3 El ciclo estándar» | Decisión 3 de la 1153 («El ciclo de Spec Kit»). `TR5` §2 dice todavía «estándar». Decide el crítico |
| VOC | `PLAN` §4.2 | «El mapa en dos niveles · Guía 5, U-N8.0» | Los dos niveles salieron a la guía 8 (carta 028). Va a `ERR` |
| REP | U-N8.1:L8 | «Le sirve también a quien ya trabaja con Scrum» | Una línea. Mirar la carta §1 (el puente a Scrum es de la guía 8) |
| PAR | U-N8.0:L36 y U-N8.1:L34 | artefacto, agente de código, funcionalidad | Las mismas definiciones dos veces: U-N8.1 remite a T-N8.0.1 |
| PAR | U-N8.1:L46; U-N8.2:L233; U-N8.3:L231; U-N8.4:L232 | «Only generate test tasks if explicitly requested…» | Cuatro veces. Dueña T-N8.2.2; las demás, una línea y la remisión |
| PAR | U-N8.0:L451; U-N8.1:L244; U-N8.2:L50 | «Create a constitution once per project…» | Dueña T-N8.1.3; las otras remiten |
| PAR | U-N8.0:L561; U-N8.2:L323 | definición de PR | La segunda remite a T-N8.0.3 |
| PAR | U-N8.3:L464 | «se comprueba en T-N8.4.4… SIN VERIFICAR» | Ya se comprobó en U-N8.4:L143 («converge no lo devolvió»): remitir al resultado |
| REM | U-N8.2:L368; U-N8.3:L199, L352 | `Guias/05-Desarrollo-Con-SDD/Plantilla-*.md` | En `BR` están en `Plantillas/`. El armador iguala la ruta con el texto. El aviso MIT está al pie de las tres |
| V3 | U-N8.3:L590; U-N8.4:L268 | `Password=tramos` | Valores de desarrollo, rotulados ILUSTRATIVOS: falso positivo esperado de V3 |
| PEND·vigente | `VIS` | sólo las filas `SK` y `LAB` | Faltan BMAD (pendiente), Kiro, Uvik, Panaversity, MoureDev, Asana y Microsoft Learn |
| PEND·vigente | U-N8.0:L156 | fila «Prompts estructurados y skills» → T-N11.3.1 | Falta el aviso del hueco de la guía 4 (`TR5` §4, cruce 5). Depende de `ERR` §1, última fila |
| PEND·vigente | U-N8.2:L46 | «sin que se las repitan» | Identificadora de `ART`: también la responde `CLAUDE.md` (L52). A `ERR` |
| PEND·ya no aplica | U-N8.2:L72 | «se enmienda y sube la versión» | U-N8.4 no trata la enmienda: `grep -n -i enmiend U-N8.4.md` da 0. La regla queda en T-N8.2.1 (L157 y L163), sin remisión |
| PEND·hecho | U-N8.2:L485 | «lo que no cumple la forma del contrato es 400…» | La regla de 400 y 422 está (decisión 1) |
| PEND·vigente | `00-Frontmatter.md`:L8, L22 | «EJ-N8.4 tiene pendiente su SALIDA»; «ID-2… (A CONSTRUIR, EJ-N8.10)» | Las dos frases quedaron viejas. `related` no nombra la guía 8 |

Sin hallazgo: V1 «SDD estándar», «estándar de la industria» y «del PO» (`grep -n -i` sobre U-N8.0 a U-N8.4 y `00-Frontmatter.md`: 0). Tampoco hay ningún capítulo que dé por verde ID-1 en I5 (`grep -n 'ID-1' U-N8.*.md`: 0).
