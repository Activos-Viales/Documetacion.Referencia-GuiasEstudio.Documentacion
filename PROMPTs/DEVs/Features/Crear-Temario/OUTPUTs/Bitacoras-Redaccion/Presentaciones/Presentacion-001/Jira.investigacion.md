# Jira Cloud: investigación (fase 1247)

Consultado el 9/12/2026. Atlassian dice «work item» por issue y «space» por proyecto. Menús en inglés, como en la documentación (en castellano pueden cambiar). «s/f»: página sin fecha.

**Fuentes** (`S` = https://support.atlassian.com; `js` = jira-software-cloud/docs; `adm` = jira-cloud-administration/docs)
- [F1] S/js/create-issues-using-the-csv-importer/ (s/f)
- [F2] S/adm/import-data-from-a-csv-file/ (s/f)
- [F3] S/js/prepare-a-csv-file-for-import/ (s/f)
- [F4] S/js/mapping-csv-data-to-jira-fields/ (s/f)
- [F5] S/jira/kb/keep-issue-parent-child-mapping-during-csv-import-to-jira-cloud/ (3/7/2026)
- [F6] S/jira/kb/add-a-jira-work-item-to-a-future-sprint-without-losing-closed-sprints/ (28/10/2025)
- [F7] S/js/what-are-team-managed-and-company-managed-spaces/ (s/f)
- [F8] S/js/enable-sprints/ (s/f)
- [F9] S/js/plan-a-sprint/ (s/f)
- [F10] S/js/view-and-understand-the-burndown-chart/ (s/f)
- [F11] S/jira/kb/view-the-sprint-report-for-team-managed-projects-in-jira-cloud/ (26/9/2025)
- [F12] www.atlassian.com/software/free y S/adm/explore-jira-cloud-plans/

## 1. El plan Free
- Admite «Up to 10 users» y tiene «2 GB of file storage» [F12].
- Trae «Scrum and Kanban boards» y «Backlog» [F12].
- Tiene límites en «Permissions, roles, and work-level security» [F12].
- Que quien crea el sitio quede como administrador: [SIN VERIFICAR].

## 2. Los dos importadores CSV
**A. El simple, sin ser administrador** [F1]
- «Users without administrator permissions can import 250 work items per CSV file».
- Sobre las columnas: «Summary column» es «the only required field».
- Sin la columna de tipo, cada fila toma «the default (i.e. first) WorkType».
- El menú: Filters › Search work items › More actions (•••) › Import work items from CSV.
- **No arma jerarquías:** «can't map work items with a parent-child hierarchy relationship». Para eso remite al importador B.

**B. El de sistema externo, para administradores** [F2]
- Hay que entrar «as a Jira administrator».
- El menú: Settings › System › External System Import › CSV. Si aparece la experiencia nueva, «switch to the old experience».
- Recomienda «1500 work items» por archivo, sin máximo. UTF-8 y coma por defecto (Advanced).

## 3. Las columnas que sirven
| Columna | Contenido | Fuente |
| --- | --- | --- |
| Summary | el título; es obligatoria | F1, F3 |
| Work type | Epic, Story, Task, Sub-task | F2, F4 |
| Work item ID | un número único y secuencial por fila | F2 |
| Parent | el Work item ID del padre: la épica de una historia o la historia de una subtarea | F2, F3, F5 |
| Description | el texto; los criterios «dado/cuando/entonces» van acá (propuesta) | F4 |
| Labels | una columna por etiqueta, con el mismo nombre repetido | F1, F2, F4 |
| Story points | número | F4, F10 |
| Sprint | el ID de un sprint que ya existe, no el nombre | F6 |

- «the parent work items must appear before their subtasks or child work items in the file» [F2]. El orden: épicas, después historias y tareas, y al final las subtareas [F5].
- **Parent** reemplaza a «Epic Link» desde 2024 [F5].
- Los puntos: «Story point estimate» [F4] y «Story Points» [F10, de empresa]; qué nombre toca a cada tipo de espacio: [SIN VERIFICAR].
- Las estimaciones de tiempo van en segundos [F2].

## 4. Lo que no se importa (en las fuentes leídas)
- **Los sprints no se crean con el CSV:** se buscó «sprint» en F1 a F4 y ninguna los crea; F6 pide «the ID of any sprints you want attached». Se crean a mano antes (§6).
- El orden del backlog: «Work item rank will not be retained» [F2].
- Los estados nuevos: «will not be able to create new status values» [F2].
- Los campos de lista en cascada: «can't be imported this way» [F1].
- Los tipos nuevos en espacios de equipo: «removed the ability to create a new work type» [F2].
- Los observadores: sólo los que ya son usuarios [F2].

## 5. Espacio de equipo o de empresa
- **Quién lo mantiene:** el de equipo, «anyone on the team»; el de empresa, «Jira admins» [F7].
- **Configuración:** el de empresa comparte esquemas; el de equipo sirve para «get started quickly» [F7].
- **Jerarquías por CSV:** el procedimiento de F5 vale para espacios de empresa.
- **Informes:** el de equipo trae «Sprint burndown chart» y «Burnup report», pero el informe del sprint exige armar un tablero Scrum desde un filtro [F11].
- **Recomendación (propia):** un espacio Scrum de empresa. La importación con jerarquía está documentada ahí, y el burndown y el informe del sprint salen directos.

## 6. Los pasos, desde cero
1. Crear el sitio con el plan Free y sumar hasta 10 usuarios [F12]. El detalle de los menús: [SIN VERIFICAR].
2. Crear un espacio de software Scrum, de empresa. El nombre exacto del menú: [SIN VERIFICAR].
3. Importar con el importador B [F2]:
   - Settings › System › External System Import › CSV;
   - elegir el archivo y el espacio, y mapear cada columna como en §3;
   - si Parent no aparece al mapear, habilitar las subtareas en System › Work items › Sub-Tasks [F5].
4. Crear los sprints: Backlog › Create sprint (una lista sobre el backlog); arrastrar las historias, varias con Ctrl o Cmd [F8].
5. Empezar el sprint, con al menos una historia [F8]: Backlog › Start sprint, nombre, fechas y «Sprint goal» opcional, y Start [F9].
6. Mover el tablero: las tarjetas pasan de columna; lo que queda en la última cuenta como hecho [F8]. Que las columnas por defecto sean To Do, In Progress y Done: [SIN VERIFICAR].
7. Ver el avance:
   - Reports › Burndown Chart, que «only applies to scrum boards» y sale de la estimación del tablero [F10];
   - Reports › Sprint report, a la izquierda del tablero [F11].
8. Cerrar: Complete sprint. Lo pendiente vuelve al backlog o pasa al sprint siguiente [F8, F9].

**Para los planes CSV**
- Columnas: Work item ID, Work type, Summary, Parent, Description, Labels y Story points.
- El sprint previsto va como etiqueta («sprint-1»). Así se filtra y se mueve a mano, sin depender de IDs.
- Probar primero con pocas filas.
