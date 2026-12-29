Lector, tramo 3 de 3 de la guía 8 (fase 1163) · 10/12/2026 · leído: U-N14.7, entero. U7 = `GE/U-N14.7.md`, `PP` = `Notas/Pendientes-Presidencia-G8.md`

| # | Tipo | Dónde y cita | Propuesta |
| --- | --- | --- | --- |
| 1 | PEND vigente | U7:L245 y L396 (zenodo.24963569), y L246 y L397 (arXiv 2611.21501): «sólo el resumen». En `IS` ya son GE-F705 y GE-F706, «Entera» (`Retrabajo-Motor.fuentes.md`:L19-20). U7:L238 y L245-L247: «Sin fila en IS: a la presidencia». `grep -c 'GE-F70[5-7]\|GE-B70[34]'` U7 = 0 | Citar GE-F705 a GE-F707 y GE-B703 y GE-B704 (`PP`:L58). Pasar a «entera» sólo después de cotejar lo que se afirma; GE-F707 sigue «sólo la ficha» |
| 2 | PEND vigente | U7:L274: «A la cohesión: T-N14.1.3 no lo nombra» (GE-F701). `grep -c 'From Scrum\|zenodo.24848184'` U-N14.1 = 0 | Una línea en T-N14.1.3 que remita a T-N14.7.2, sin cambiar la hipótesis. La LG-08 («un solo analista», `U-N14.7.revision.md`:L33), al crítico |
| 3 | VOC | U7:L55: «Esta es la lista completa» de las clases. U-N14.6:L21 usa «Guía de una empresa» (Google), que no está, y llama al *preprint* «borrador previo» | Sumar la clase a la tabla de U7:L57-L65, o que U-N14.6 diga «Experiencia de una empresa». Un solo nombre |
| 4 | VOC | U7:L148, pista: «la clase "autopublicado"». U7:L67: «Dos marcas cruzan la lista» | Decir «la marca» |
| 5 | NE | U7:L77: «Tres meses con un flujo propio… 524 PR fusionados en cuatro meses»; L187: «cuatro meses»; L204: «after three months» | Aclarar las dos ventanas, después de cotejar I2-F10 |
| 6 | NE | U7:L142, Carla: «le fue bien en trabajos largos». Ninguna parte anterior dice «largos» | «con un flujo propio, sin control» |
| 7 | NE | U7:L312: «Un recuadro que pida un plan pago». «Recuadro» no está definido | «el aviso de GitHub Docs que dice qué plan hace falta» |
| 8 | NE | U7:L233: «se buscaron por programa»; L376: «revisados por programa» | «con un script», o glosarlo una vez |
| 9 | PAR / largo | T-N14.7.2, de U7:L208 a L400: 30.617 caracteres (`awk 'NR>=208' \| wc -m`), más de 30.000 (`PP`:L30). La tabla de U7:L297-L315 resume las ausencias de las otras secciones. Cotejé cuatro filas (L305 con U-N14.2:L661; L313 y L314 con U-N14.6:L93 y L526; L303 con U-N14.1:L486): coinciden | Es así por diseño («juntas»); no se recorta (carta §1). NO APLICA, salvo que el crítico decida otra cosa |
| 10 | PEND al crítico | U7:L4: «Marca PPS: sin fuente en el Plan», con el comentario «(propuesta: la confirma la cohesión)». Coincide con `Trazado.md`:L124 | Confirmarla |

**REM.** Busqué las 31 remisiones distintas de U7 (`grep -o '](#…)'`) con `grep -rln 'id="<id>"' BR/Guias/`: las 28 `t-`/`u-` resuelven. Las tres `#mr-` (`escenarios`, `contextos` y `lineas`) resuelven en `BR/01-Marco-De-Referencia/`. Las de la guía 5 y las del Marco llevan `<!-- etapa 6 -->`: el armador las reescribe. No falta ninguna.

**REP.** No hay. Las críticas de la guía 5 se remiten (U7:L104), y las clases de fuente son de U7 (L19).

**PEND de `PP` (lo que toca a U7).**
- «quien pidió»: `grep -ci` U7 = 0. Hecho. V1 completo, también 0.
- EJ-N14.7, a la 1165: U7:L291 lo dice. Vigente.
- arXiv 2608.19838: `grep -c` = 0, no se nombra. La ausencia de U7:L229-L238 se sostiene. Ya no aplica.
- Sección de más de 30.000 (T-N14.7.2): ver fila 9.
- Claves de la 1390: ver fila 1.
- 1397: U7 no habla de ID-1. No aplica.

**Los tres más graves.**
1. Fila 1: el capítulo enseña «si leíste el resumen, citás el resumen» (L119), pero rotula «sólo el resumen» dos fuentes que `IS` ya da por leídas enteras, y no cita las claves nuevas.
2. Fila 2: T-N14.7.2 refuta el «un solo analista» de T-N14.1.3, y T-N14.1.3 no se entera.
3. Fila 3: la lista de clases se presenta como completa, y otro capítulo de la misma guía usa una clase que no está en ella.
