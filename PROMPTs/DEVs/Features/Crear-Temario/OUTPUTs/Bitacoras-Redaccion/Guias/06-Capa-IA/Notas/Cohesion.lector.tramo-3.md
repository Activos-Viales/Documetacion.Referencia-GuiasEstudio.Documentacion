Lector 1163 · 06-Capa-IA, tramo 3/5 (U-N12.3, U-N12.4) · 2026-12-10 · sin editar

| # | Tipo | archivo:L | Cita | Propuesta |
|---|---|---|---|---|
| 1 | VOC | U-N12.3:L1274 | «Anotá un bache en el km 3,2 del tramo T-12» | En la guía 4, T-12 es el tramo que no existe (U-N11.6:L448, «El tramo T-12 no está en el inventario»). Usar RN99990020 |
| 2 | VOC | U-N12.3:L80, L1220 | «El **contexto** es cuánto texto entra en un pedido» | El dueño (U-N11.1:L33) llama contexto al texto que recibe el modelo. Decir «ventana de contexto», como U-N12.4:L187 |
| 3 | PEND | U-N12.3:L8, L58, L629, L1185, L1629 | «Los escenarios son E1 … y E2» | Decisión 1 (H6), vigente: Trazado.md:L126 y ART:L1167 dan sólo E2. Alinear las cabeceras; las filas E1 de la parte 3, el crítico |
| 4 | PEND/PAR | U-N12.3:L861-L1038 | `HttpEspia.cs` y `QueViajaTests.cs` enteros (~10.200 car.) | T-N12.3.4 mide ~40.960 (más de 30.000). Son archivos de apoyo (carta 026 §3, línea 3): remitir a `RG/` por ruta y dejar los `Assert` de cada proveedor |
| 5 | PEND | U-N12.3, T-N12.3.5 | ~34.920 car. | Más de 30.000, ya avisado. Lo escrito a mano va entero (M4): llevar «subdividir» a la errata, sin partir acá |
| 6 | NE | U-N12.3:L1267 | «es el que usa la pregunta siguiente: … ([T-N12.3.4])» | En el orden de lectura, T-N12.3.4 ya pasó. Decir «el que usaste en T-N12.3.3 y T-N12.3.4» |
| 7 | NE | U-N12.3:L155, L285, L564 | «oráculo campos-pedidos: pasa» | Sin definir hasta T-N12.6.3. Una línea en la primera aparición (como U-N12.4:L350) y la remisión |
| 8 | NE | U-N12.3:L264, L411 | «con SDD (C) … con B» | B no se explica en el capítulo; U-N12.4:L82 sí. Copiar esa línea o remitir al marco |
| 9 | NE | U-N12.4:L98 (y L55) | «Si el manual entra en la ventana efectiva» | Se define recién en L187. Remitir a T-N12.4.2 |
| 10 | NE | U-N12.4:L8 | «El escenario es E1, …; E1, los contextos C1 y C2» | E1 repetido: «E1 y los contextos…» |
| 11 | NE | U-N12.4:L438 | «el código … corre uno de 17» | Decir «un conjunto de oro de 17 preguntas» |
| 12 | NE | U-N12.4:L452 | «L20, PD-2» | Sigla de `AIL` sin explicar: quitarla o explicarla |
| 13 | VOC | U-N12.4:L181 | «queda NO VERIFICADO» | La marca es «SIN VERIFICAR» (M5). También en U-N11.1, U-N12.2 y U-N13.1 (grep -c) |
| 14 | REP | U-N12.3:L1374 (y L1371) | «`${VARIABLE:-valor}` toma el valor de `.env`…» | Lo enseña Entorno, U-N6.5:L80 (el `127.0.0.1`, en L409). Dejar una línea y remitir |
| 15 | REP | U-N12.4:L82 | «Con SDD (C), … de la guía 5 ([T-N8.2.1])» | La 5 es dueña de tradicional frente a SDD en U-N8.1 (`PLAN` §4.2): remitir ahí |
| 16 | PAR | U-N12.3:L86, L1199; U-N12.4:L187 | «Un **token** es el trozo de texto…» | Hay tres definiciones. La de L1199 se queda: RL-1 y RL-2 entran directo a T-N12.3.5 (TR §1). Las otras, una vez por capítulo |
| 17 | VOC | U-N12.3:L1280 | «son ILUSTRATIVO» | Cambiar a «ILUSTRATIVOS» |

**REM: no hay ninguna rota.** Probé las 33 anclas de U-N12.3 y las 29 de U-N12.4, incluidas las `<!-- etapa 6 -->`, con `grep -rl 'id="<id>"'` sobre `BR/Guias/` y `BR/01-Marco-De-Referencia/`, sin contar `Notas/`. Cada ancla aparece en un solo archivo. Un id inventado, `t-n99-9-9`, dio 0.
**Lo que mandan a la 1328 (en estos capítulos):** la ruta del H2 de U-N12.4 ya existe en `RG/` (`Ejemplos/06-Capa-IA/EJ-N12.5-a-7-SALIDA.md`). No miré el resto.
**1397, V1 y V2:** ninguno de los dos capítulos nombra EJ-N12.26, I5 ni ID-1. «quien pidió» aparece sólo dentro de comentarios (L1187 y L1631), que el armador quita. No hay términos de V2.

**Los tres más graves:**
1. **El #1, T-12:** contradice el caso compartido con la guía 4, donde ese tramo no existe.
2. **El #2, «contexto»:** un concepto de la guía 4 aparece con otro significado.
3. **El #4, T-N12.3.4:** de 41.000 caracteres a unos 31.000 con sólo remitir los archivos de prueba.
