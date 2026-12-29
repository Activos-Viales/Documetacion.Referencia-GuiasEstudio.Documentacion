## Qué se publica

La versión 0.7.3 de las guías de estudio, sobre el temario 2.5 (detalle en la entrada 0.7.3 del `CHANGELOG.md`). Las guías y el temario no cambian: se suma un resumen de consulta.

- **[La primera entrevista](Resumenes/Primera-Entrevista.md), cómo prepararla y conducirla.** Un resumen nuevo, en la carpeta `Resumenes/`. Explica el método (escuchar a los interesados, la hoja de entrevista en diez partes y los formularios F0 a F7 del análisis de arquitectura .NET de Lab-Documentos, con el pedido de la reunión para copiar) y lo aplica a la PPS del caso según su Plan de Trabajo: las decisiones ya tomadas, la reunión de arranque de la tarea 1, el guion y sus preguntas, los insumos del anexo H para confirmar y las hojas que quedan el mismo día. Lo que el Plan no dice va como propuesta. El resumen nombra roles, no personas.
- **README.** La versión vigente pasa a 0.7.3, el árbol suma `Resumenes/` y la presentación enlaza el resumen y nombra el temario 2.5.

Incluye el PR #12 (commit `446fd0e`, el resumen) y un commit de integración (`6a7f4a9`) con las correcciones del cotejo, el README y el CHANGELOG. Al fusionarse este PR, el #12 queda fusionado.

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`6a7f4a9`):

- los nueve verificadores del material, en verde;
- los 2 mensajes de commit nuevos, contra la lista de términos que no se publican: ninguno;
- ninguna imagen agregada o cambiada; 3 archivos, el mayor de 35.790 B;
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.7.3 (temario 2.5);
- las 197 líneas nuevas leídas enteras: sin nombres de personas ni del organismo, y los enlaces a GitHub van sólo a un repositorio público (Lab-Documentos).

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
