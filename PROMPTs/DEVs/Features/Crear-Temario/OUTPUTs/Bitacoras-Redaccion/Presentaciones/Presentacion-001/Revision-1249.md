# Revisión 1249 (revisor, carta 033 §3.5)

9/12. Contrasté los planes, los CSV y el instructivo con los resúmenes y `Jira.investigacion.md`. Validé los CSV con un script y corrí `verificar.py --final --prohibidos`.

**Veredicto previo: OBSERVADA.** Después del aplicador, vuelvo a mirar R1 a R5.

## A corregir
- **R1. El horizonte no coincide.** El SDD tiene el Bloque 3 (épica 20) y el tradicional no, aunque dice «el mismo alcance». Hay que sumar la épica `bloque-3`/`horizonte`, regenerar con `Plan-Tradicional.genera_csv.py` y ajustar conteos y la fila «El horizonte».
- **R2. Al CSV SDD le falta parte del compromiso** que el tradicional sí tiene: la carga inicial (27), la base con datos y usuarios (33), la aceptación con defectos (35) y los finales del diccionario, los ADR y el estudio (37 y 39), que se evalúan. Se suman o se dice en qué fila quedan.
- **R3. En el §2 del instructivo,** «las mismas columnas» y «Labels (dos veces)» no valen para el SDD, que tiene cinco. Además, falta explicar `compromiso`, `porcion-*`, `equipo`, `horizonte`, `bloque-*`, `sdd`, `spec-*` y `sin-sprint`.
- **R4. Los sprints 1, 2 y 4 no tienen historias**, sólo tareas. Hay que decir «historias y tareas» en los pasos 5.3, 6.1 y 7.1 y en el paso 5 del bloque 7 del guion.
- **R5. El paso 5.4 está mal.** La subtarea toma el sprint del padre: «it automatically inherits its value from the parent issue» (https://support.atlassian.com/jira/kb/subtask-is-not-permitted-message-seen-when-trying-to-create-a-subtask-under-a-standard-issue/, 26/9/2025). Entra con su padre y no se mueve sola.

## Menores
- En la tabla comparativa van **dos** épicas de base (la 1 y la 2), no una.
- La HC-9 es `equipo` en el tradicional y `porcion-a` en el SDD. Se unifica o se dice en «Quién lleva qué».
- En el §11 del SDD, las épicas del compromiso no llevan sprint ni `sin-sprint`.
- En el instructivo, el «paso cero» es el 3: va «Paso 3. Probar».
- En el §4 del instructivo falta el campo de puntos en Task, del que dependen los sprints 1, 2 y 4.
- El CSV SDD tiene fin de línea CRLF y los otros LF. Para Jira da igual.

## Bien
- CSV: ancho parejo, IDs 1…n, padre antes que hijo y jerarquía Epic › Story/Task › Sub-task. Ninguna subtarea tiene un sprint distinto del de su padre, y las historias traen «dado, cuando, entonces».
- Los puntos coinciden con las tablas: 19, 20, 50 y 12 (A 16, B 11, C 13 y equipo 10), y 10, 28, 40 y 8.
- Las columnas, el sprint como etiqueta, el importador de administrador y los límites de 1500 y 250 siguen la investigación.
- Las HC-1 a HC-9 son las mismas. La tabla comparativa es idéntica en los dos (diff vacío). La 32 está completa; el verificador da ok, con 0 celdas pendientes.
- Los entregables nuevos no tienen infraestructura propia ni jerga. El instructivo no lleva capturas, cita la fuente de cada paso y deja lo no confirmado en el §4.

## Segunda vuelta
R1–R5 y menores, aplicados. CSV validados; tablas iguales; verificador ok.

**Veredicto: CONFORME.**
