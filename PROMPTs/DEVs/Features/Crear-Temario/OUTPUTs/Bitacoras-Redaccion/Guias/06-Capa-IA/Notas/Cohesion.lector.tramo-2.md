# Cohesión · lector · 06-Capa-IA · tramo 2 de 5 (U-N12.9)

Fase 1163, 10/12. Leído: U-N12.9 entero (203.272 c), `TR` §1-§3, `PLAN` §4.2, `Aplicacion-Cruces.md`, `Pendientes-Presidencia-G6.md`. Sin editar.

| # | Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | VOC | U-N12.9:L103, L107 | «Una **respuesta fija** es un texto armado por el código»; «la validación de la redacción» | U-N12.2:L984-986 dice «se muestra la plantilla» y «**anclaje**». `grep -ci`: plantilla 36 (U-N12.2), 27 (U-N12.6); respuesta fija 0 (U-N12.2), 36 (U-N12.9), 11 (U-N12.8). El crítico fija un nombre; como mínimo, «(la plantilla de T-N12.2.4)» y «(el anclaje de U-N12.2)» |
| 2 | VOC | U-N12.9:L738 | «La **redacción por partes** (*streaming*)… se enseña en T-N12.3.1» | El dueño la llama «respuesta por partes (*streaming*)» (U-N12.3:L84). Usar ese nombre, o decir que es la respuesta por partes aplicada a la redacción |
| 3 | REP | U-N12.9:L744 | «**bUnit** es una biblioteca de pruebas para componentes Blazor… bUnit no mide posiciones» | El dueño es T-N5.5.2, «Componentes con bUnit» (U-N5.5:L39, L800), que enseña qué va con bUnit y qué con navegador (U-N5.5:L10). Una línea y la remisión; U-N5.5 falta en «Qué hay que saber antes» (L14-20) y en `TR` §1 |
| 4 | PAR | U-N12.9:L1313-1430, L1858-1997, L1436-1665 | csproj de pruebas, `Montaje.cs`, `Dobles.cs` (4.588 c) y `consola.css` (7.821) enteros; `EstadosDeLaConsolaTests.cs` (12.010) | Son archivos de apoyo y ya pueden remitir por ruta a `RG/` (carta 026 §3, línea 3). De la hoja, el tramo de capas y las tres `@media`; de las pruebas, 2 o 3 y la ruta. Lo decide el crítico, sin partir ids |
| 5 | PEND | Pendientes-G6 «Para la 1163» | «Secciones de más de 30.000… U-N12.9 .1, .2, .3 y .5» | VIGENTE: `sed`+`wc -m` da .1 40.797, .2 59.758, .3 31.714, .4 28.011, .5 33.608 (`TR` §3: 31.500 para todo el capítulo). Ver fila 4 |
| 6 | PEND | Pendientes-G6 «Decisión 1» | E1 en las cabeceras de U-N12.3 | NO APLICA a este tramo (U-N12.3). En U-N12.9 las cabeceras dicen «E1, E2», igual que `TR` §3 |
| 7 | PEND | Pendientes-G6 «Para la 1328», U-N12.9 | README L12, L22, «Lo que se suma»; título de `SALIDA.md` | HECHO: el README de `RG/` nombra `Consola:Redaccion=modelo` y EJ-N12.25. Las secciones de `SALIDA.md` que cita el capítulo existen |
| 8 | 1397 | U-N12.9:L31, L1436-1665 | «18 pruebas en verde»; copia entera de `EstadosDeLaConsolaTests.cs` | Si la 1397 cambia la prueba de EJ-N12.26 que depende del reloj, cambia esta copia. Se marca y no se corrige |
| 9 | NE | U-N12.9:L732 | «su cuarta ronda dejó la redacción “apagada por omisión”» | No dice de qué es la ronda: «su cuarta ronda de verificación (`verificacion-2026-11-11.md`, §9)» |
| 10 | NE | U-N12.9:L482 | «sin modelo, un cliente guionado» | Se usa antes de explicarlo (L1244; su dueño es T-N12.6.2). Remitir a L1244 o explicarlo en una línea ahí |
| 11 | NE | U-N12.9:L32 | «40 capturas sin modelo y 8 con modelo» | `ls capturas/*.png` da 49: 41 sin `m`. Poner «41» o decir que la de la primera corrida va aparte |
| 12 | NE | U-N12.9:L2242, L2634 | «no se midió: SIN VERIFICAR» | Carta 026 §3.8: «no se midió» va a las notas. Dejar sólo SIN VERIFICAR |

**REM.** Los 32 ids `](#…)` se buscaron con `grep -rn 'id="<id>"'` en `BR/Guias/` y `BR/01-Marco-De-Referencia/`, y todos resuelven (`t-n12-3-5` está en U-N12.3:L1182). No hay ninguna remisión marcada para la etapa 6 que siga pendiente. **V1 y V2**, con `python3` sobre el texto sin los comentarios: 0 coincidencias en todas las clases.

**Los tres más graves**
1. Fila 1: la guía nombra de dos maneras el texto del código y su control («plantilla» y «anclaje» frente a «respuesta fija» y «validación de la redacción»).
2. Filas 4 y 5: el capítulo mide 6,5 veces lo que dice `TR` y tiene cuatro secciones de más de 30.000.
3. Fila 3: bUnit se vuelve a enseñar sin remitir a su dueño (T-N5.5.2), y U-N5.5 falta en los prerrequisitos.
