# Cohesión · lector · guía 6, tramo 5 de 5 (U-N12.7, U-N12.8)

1163, 2026-12-10. Sin editar. «RG» = repositorio de guías, rama `construccion/escritura`.

| Tipo | Dónde | Cita | Propuesta |
| --- | --- | --- | --- |
| PAR | U-N12.7:L798-962 | `verificar.sh` entero (8.078 car.); igual al de RG (diff vacío) | Remitir por ruta a `EJ-N12.24-Riesgo-Y-ADR/verificar.sh` y listar los 8 controles |
| PAR | U-N12.8:L709-858 | «`navegador.mjs` es largo (148 líneas)» (7.825); igual al de RG | Remitir por ruta y mostrar sólo los pasos 2 y 4 |
| PAR | U-N12.8:L349-399 | `integracion.sh` (2.967); igual al de RG | Remitir y dejar los pasos 4 y 5 |
| REP | U-N12.8:L76, L260 | «`--wait` espera "for services to be running\|healthy"»; «"guarantees dependency services are started"» | Es de T-N6.5.2 (U-N6.5:L295, L477-479): una línea y remitir |
| PAR | U-N12.7:L461-467, L614-618 | la salida de `ollama pull` y la tabla «14.812.096.000» | Ya están en U-N12.3:L1453 y L1479: dar el dato y remitir a T-N12.3.5 |
| PAR | U-N12.7:L1030-1039, L1064-1065 | «"Deja de valer si" y "Pruebas que la sostienen" están completos»; «el estado es "abierta"…» | Es literal de U-N1.7:L521-522: remitir a la plantilla de T-N1.7.2 y dejar las dos preguntas de la IA |
| VOC | U-N12.7:L42 / L452, L791 | «*Integración de una capa de IA en aplicaciones .NET*» / «*Guía de integración de la capa de IA en .NET*» | Un solo título, el de U-N12.1, .4, .5 y .6. L452 y L791 copian los ADR de RG: A LA PRESIDENCIA |
| VOC | U-N12.7:L541, L643 / L545, L638 | «estado *Development*» (convención) y ambiente `Development` | «estado de estabilidad *Development* (experimental)» |
| VOC | U-N12.8:L8, L554, L567 | «vivía en una consola con un archivo de datos» y «la consola» del panel | Para la guía 4, «aplicación de terminal» |
| VOC | U-N12.8:L29, L679, L919; U-N12.7:L139 | «guion» por script bash, `blazor.web.js`, cliente guionado y respuestas fijas | «el script de Blazor (`blazor.web.js`)»; «respuestas fijas» |
| VOC | U-N12.7:L8 | «E1 (la consulta de un tramo…)»; el marco, L74: «Alta de un tramo… y consulta» | Alinear con el marco, como U-N12.8:L10 |
| NE | U-N12.8:L562 | «`ART` lo enuncia así» | Sigla de la bitácora visible (V1): «el temario» y `00-Temario/` |
| NE | U-N12.7:L86, L390, L717 | «va a la constitución del proyecto», «`plan.md`» | Sin enlace: remitir a T-N8.2.1, su dueño (`PLAN` §4.2) |

## PEND («Para la 1163» de `Pendientes-Presidencia-G6.md`)

- **Las secciones de más de 30.000** (por ancla, hoy): T-N12.8.1 tiene 38.304 y T-N12.8.2, 32.825; **vigente**, lo atienden las filas PAR y REP de U-N12.8. T-N12.7.1 (29.555) y T-N12.7.4 (28.928) están en alarma; **vigente**, filas 1 y 5.
- **La decisión 1** (E1 en U-N12.3): **no aplica** a este tramo.
- **La revisión en «Dónde»** (U-N12.8:L32, en comentario: «va el commit de cierre de la 1328»): **vigente**. `git -C RG log -1 -- …/EJ-N12.I-…` da `fa24733`, y lo mismo EJ-N12.24 (U-N12.7:L94). Ningún «Dónde» trae revisión: el armador la pone (V5).
- **Lo de la 1328 para U-N12.8** (la tabla de 10 filas y el comentario del Dockerfile): **hecho**. `navegador.mjs`, `integracion.sh`, `verificar.sh`, la ficha y los dos ADR son iguales a los de RG (`diff` vacío). El H11 de U-N12.7 (`SALIDA.md`:L18, «Quién: verificación con asistencia de IA») sigue en RG; no es de la cohesión.
- **La 1397:** `grep 'I5\|[Aa]ceptación'` no encuentra la aceptación de ID-1. Nada que marcar.

## Ausencias

- **REM:** los 52 ids de `](#…)` se buscaron con `grep -rl 'id="<id>"' BR/Guias BR/01-Marco-De-Referencia`. Todos tienen destino; los repetidos están en `Notas/` o en `Capitulos/`.
- **V1 y V2** sobre el texto visible, sin comentarios: sólo `ART` (U-N12.8:L562).

## Los tres más graves

1. T-N12.8.1 y T-N12.8.2 pasan de 30.000 porque copian enteros archivos de apoyo que ya están iguales en RG.
2. `ART` en el texto de U-N12.8:L562: rompe V1.
3. Los «Dónde» de EJ-N12.I y EJ-N12.24 no traen revisión (`fa24733`): V5.
