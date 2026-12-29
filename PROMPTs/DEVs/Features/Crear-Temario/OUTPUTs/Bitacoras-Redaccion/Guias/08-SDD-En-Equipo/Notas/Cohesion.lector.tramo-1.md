Lector, tramo 1 de 3 de la guía 8 (fase 1163; carta 037 §3.1; despacho §2) · 2026-12-10 · U-N14.1, U-N14.2 y U-N14.3, leídos enteros, sin editar.

| # | Tipo | Archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | NE | U-N14.3:L784, L796, L847 | «no muestra ninguna salida»; «ninguna de estas etapas se corrió»; «lo va a mostrar la corrida» | Ya no son ciertas: L869-L900 muestran la corrida de EJ-N14.4 (`needs-clarification`); L25 la anuncia. Actualizar |
| 2 | PEND | U-N14.3:L167, 262, 617, 634, 835, 1011, 1050 (2), 1066, 1073, 1084, 1138, 1146, 1159, 1167 | «quien pidió», en el sentido del dominio | Cambiar por «quien hizo el pedido» (despacho §3; Pendientes G8, decisión 2). VIGENTE. Con `grep -c` da 0 en U-N14.1 y U-N14.2 |
| 3 | VOC | U-N14.1:L445 (y L15, L477) | «La definición de terminado es…» ([T-N7.5.3]) | Aplicacion-Cruces R9: el dueño es T-N5.6.3 («Definición de terminado», U-N5.6:L568), y T-N7.5.3 es «Incremento y terminado». TR §3 y §4 mandan a T-N7.5.3. Decide el crítico |
| 4 | PAR | U-N14.1:L18-21; U-N14.2:L21-23; U-N14.3:L19-22 | «Dos rótulos…», «Tres rótulos», «Agente» | Los tres «Cómo se lee» repiten los rótulos y la definición de «agente», y no los cuentan igual. Una vez, en la apertura (TR, «Rótulos fijos»), y remitir |
| 5 | VOC | U-N14.1:L19; U-N14.3:L20, L1041, L1045 | «material de formación del proveedor» / «Rótulo: proveedor» | Al mismo curso se lo llama de dos maneras, y U-N14.1 no define «proveedor» (U-N14.3.aplicacion:31). Unificar con los rótulos del TR |
| 6 | PAR | U-N14.1:L110-186; U-N14.3:L430-589 | `cuenta.sh` y `catalogo.py` (unos 4.500 caracteres); `comprobar.py` (6.192): «no es parte de lo que el tema enseña» | Son copias enteras, iguales a `RG/Ejemplos/08-SDD-En-Equipo/` (`diff` vacío). Remitir por ruta. `requerimiento.yml` se queda: es la plantilla (PLAN §5.3) |
| 7 | PEND | T-N14.1.1 (L34-312): 30.310; T-N14.3.2 (L203-772): 36.602 (`wc -m`) | Secciones de más de 30.000 | Con la fila 6 quedan en unos 25.800 y 30.400. VIGENTE |
| 8 | PEND | U-N14.2:L52; L262, L277, L287, L298 | Las identificadoras de T-N14.2.1 y T-N14.2.2 | La de T-N14.2.1 es literal del TR y admite «en el formulario». La de T-N14.2.2 («¿Cómo se ve quién tiene qué, y qué espera a qué?») no aparece: quedó partida en cuatro preguntas. VIGENTE; al crítico |
| 9 | PEND | U-N14.1:L57, L298; U-N14.3:L20, L1023, L1025 | «fila GE-… pendiente» | Citar GE-F103 y GE-L103 (U-N14.1) y GE-F37, GE-F38 y GE-L35 (U-N14.3), que sumó la 1390. VIGENTE |
| 10 | PEND | U-N14.3:L1036 | «si la apertura de la guía 8 lo define, enlazarla acá» | VIGENTE: depende de la fila 4 |
| 11 | PEND | U-N14.2:L4, L40, L623 | «complementario» (propuesta del TR, que confirma la cohesión con RL-4) | VIGENTE: decidirlo junto con el README |
| 12 | NE | U-N14.2:L271 | «deriva el agente y ejecuta implement» | Escribir «`/speckit.implement`» |
| 13 | NE | U-N14.2:L784 | «copiar las doce etiquetas de un proyecto abierto» | El texto nombra seis (L724-733): decir de dónde sale «doce», o escribir «sus etiquetas» |
| 14 | NE | U-N14.1:L240 | «Juntando los dos alcances son 24 líneas» | 22 y 15 no suman 24 a la vista. Decir que los alcances se solapan |
| 15 | PAR | U-N14.2:L245 frente a L124 (comentario) | `bug_report.yml` «líneas 1 a 4» y «líneas 1 a 40» | Cotejar y dejar una sola cifra |

**REM.** Las 61 remisiones distintas (`](#…)`) resuelven: `grep -rl 'id="<id>"' BR/Guias BR/01-Marco-De-Referencia` da al menos un archivo para cada una, con `mr-*` y `cde-historias`.
**V1.** Con `grep -n -i 'estándar\|del PO'` no aparecen «SDD estándar», «estándar de la industria» ni «del PO» en los tres capítulos.
**1397.** Ningún capítulo del tramo cita ID-1 ni su aceptación.

**Los tres más graves**
1. La fila 1: T-N14.3.3 dice tres veces que no hay corrida y, en la parte 4, la muestra.
2. La fila 2: «quien pidió» aparece 15 veces en U-N14.3 y V1 lo va a dar como hallazgo.
3. La fila 3: «terminado» tiene dos dueños posibles, y el TR de la guía 8 choca con el cruce R9.
