Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T10:3x-03:00
Quién: presidencia de la mesa

# Carta — la Presentación 001 (fases 1247, 1248 y 1249)

**Qué es.** El material con el que quien pidió se junta dos horas con los pasantes: «yo con eso me junto con los pibes y con ese material me apoyo para contarles y mostrales todo el material y trabajo que tienen que hacer» (9/12 10:3x, por Mi-Claudia). Es el plan aprobado (`BR/Presentaciones/Presentacion-001/Plan.md`), con el orden que fijó él a las 10:3x:
1. los insumos (1247);
2. el guion y las láminas, presentables y revisados (1248);
3. los dos planes de Jira, al final (1249).

La reunión no tiene fecha: depende del avance.

**Rutas.**
- `PP` = `BR/Presentaciones/Presentacion-001/`, para las notas.
- `RGP` = `RG/Presentaciones/Presentacion-001/`, para los entregables: la carpeta que creó quien pidió, en el repo de guías.
- El Plan de Trabajo de la PPS: `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/01_PLAN-CUERPO.md` y `02_PLAN-ANEXOS.md` (`PC` y `PA`). Quien pidió aclaró que los planes de trabajo pueden quedar a la vista en lo público (9/12 01:59). Aun así, no se nombra el repo ni se enlaza: se cuenta el proyecto con las palabras del plan.
- El material:
  - `ART` 2.1 con `Integracion-2/Errata-2-1-3.md`;
  - `PLAN` (`CT/OUTPUTs/Plan-De-Desarrollo.md`);
  - los trazados `BR/Guias/*/Trazado.md`;
  - las pizarras `CT/OUTPUTs/Laminas/*/`, entre ellas LC-00, la serie SDD (LG-05E 1.2, LG-05 y, cuando exista, la del CDD) y la lámina del ecosistema de IA local;
  - la guía 1 escrita (`BR/Guias/01-…/`);
  - el marco y el caso (`MR`, `Caso-De-Estudio.md`).

**Rigen** la carta 019 §1 (reglas 4 y 5: el lector, sin nombrar infraestructura propia) y §6 (las ausencias con su evidencia). **El público:** programadores noveles, con C# básico y quizás algo de Java Spring y React; sus máquinas son Ryzen 5 con 16 GB y Radeon.

**Lo que quiere quien pidió con Jira** (9/12 10:40, por Mi-Claudia, hora de `date`): «no se mucho de jira, […] pero la idea es que carguen ahi los backlog del sprint, -estoy especulando, se poquito de metodlogias agiles- como tareas en jira y puedan gestionar el flujo del proyecto en jira».

Por eso **todo lo de Jira se explica desde cero**, para él y para los pasantes: qué es un backlog, un sprint, una épica, una historia y un tablero. Pistas de Mi-Claudia, a leer y verificar antes de citar:
- **Jira Cloud Free:** hasta 10 usuarios, sin costo, con tableros Scrum y Kanban (https://www.atlassian.com/software/free; https://support.atlassian.com/jira-cloud-administration/docs/explore-jira-cloud-plans/).
- **El importador CSV:** hasta 250 por archivo para quien no es administrador, con la columna Summary obligatoria (https://support.atlassian.com/jira-software-cloud/docs/create-issues-using-the-csv-importer/).
- **Los sprints quizás no se importan por CSV:** la única fuente que vio es una respuesta vieja de la comunidad. Se verifica en la documentación oficial antes de afirmarlo, con la regla de las ausencias.

## 1. Fase 1247 · los insumos

1. **Lector del proyecto.** Lee `PC` y `PA` enteros, el marco y el caso. Escribe `PP/Resumen-Proyecto.md`, de 8.000 caracteres como máximo, con:
   - qué tienen que construir y para quién;
   - el alcance, en el orden del plan;
   - los incrementos y entregables, con las fechas o semanas si el plan las da;
   - la definición de terminado;
   - las porciones y los escenarios;
   - cómo se evalúa.

   Cada punto lleva su ancla al plan (`PC:L…`), que queda en las notas y no va a los entregables.
2. **Lector del material.** Escribe `PP/Resumen-Material.md`, de 8.000 caracteres como máximo, con:
   - el mapa del conjunto y las rutas de lectura (`ART` §4.3, `PLAN`);
   - una línea por pieza (guías 1 a 7, Entorno y Mapas) con su pregunta y su pizarra;
   - las dos líneas de desarrollo y la serie de contraste;
   - qué lee cada pasante y en qué orden;
   - el estado de cada pieza hoy (escrita, en escritura o trazada).
3. **Investigador de Jira Cloud** (web; la documentación oficial de Atlassian, con fecha). Escribe `PP/Jira.investigacion.md`, de 6.000 caracteres como máximo, con:
   - cómo se importa un CSV (columnas, tipo de issue, padre o épica, sprint, puntos, etiquetas);
   - cómo se arman las épicas, historias, subtareas y sprints;
   - qué cambia entre un proyecto de equipo y uno de empresa;
   - qué no se puede importar;
   - los pasos, desde cero, para crear el proyecto Scrum en Jira Cloud Free, importar el CSV, crear un sprint, mover el tablero (por hacer, en curso, hecho) y ver el avance (burndown o informe del sprint).

## 2. Fase 1248 · guion y láminas

1. **Guionista.** Escribe `RGP/Guion.md` para quien expone. Arriba va la agenda de dos horas; después, un bloque por tema, en el orden del plan, cada uno con **qué mostrar** (la lámina, por nombre de archivo), **qué decir** (frases cortas, para leer en voz alta, en castellano rioplatense y sin jerga de la bitácora) y **cuánto tiempo**. Cierra con «cómo siguen», que nombra los dos planes de Jira de la fase 1249 y explica en pocos pasos, desde cero, cómo se cargan y se usan en Jira: el CSV, los sprints, el tablero y el avance, según `PP/Jira.investigacion.md`.
2. **Constructor de láminas.** En `RGP/Laminas/`:
   - recortes para proyectar de las pizarras existentes, a 1920 × 1080 legibles desde el fondo de una sala;
   - tres láminas nuevas en el estilo de la casa (con `.def.json` y su generador): las rutas de lectura, el proyecto, y la comparación de los dos planes (ésta con lugar para lo que traiga la 1249);
   - un `LEEME.md` con el orden de proyección.

   Los recortes no cambian el contenido de las pizarras.
3. **Revisor.** Contrasta el guion con `PP/Resumen-Proyecto.md` y `PP/Resumen-Material.md`, y comprueba:
   - que cada lámina citada exista y se lea;
   - que la agenda sume dos horas;
   - que no se nombre infraestructura propia;
   - que el guion se pueda decir en voz alta.

   Escribe `PP/Revision-1248.md`, de 3.000 caracteres como máximo. Después un **aplicador** aplica, y el revisor da el veredicto CONFORME u OBSERVADA.

## 3. Fase 1249 · los dos planes para Jira

1. **Planificador tradicional.** Escribe `RGP/Plan-Ejecucion-Tradicional.md` y `.csv`: Scrum según el mapa-simple (`LC-00`, `ART` §3.2), sobre el proyecto de `Resumen-Proyecto.md`, con:
   - épicas, historias con criterios «dado, cuando, entonces», tareas por capa y sprints;
   - el CSV con las columnas que documenta `Jira.investigacion.md`.
2. **Planificador SDD**, en paralelo y sobre el mismo alcance. Escribe `RGP/Plan-Ejecucion-SDD.md` y `.csv`: las funcionalidades como specs de Spec Kit, con su plan y sus tareas (`TR5` 2.1, LG-05E), llevadas a Jira según `Jira.investigacion.md`. Dice cómo se reparte entre pasantes sólo si la investigación de equipo ya tiene fuentes; si no, lo marca A CONSTRUIR (guía de equipo, fase 1239).
3. **Redactor del instructivo**, en paralelo con los planificadores. Lo pidió quien pidió (9/12 10:42: «hace el instrutivo -podria ser una guia para los inespertos y agregale el csv»).
   - Escribe `RGP/Instructivo-Jira.md`, para quien expone y para los pasantes, sin suponer que saben de Jira ni de ágiles.
   - Los pasos, con la documentación oficial de Atlassian de `PP/Jira.investigacion.md`:
     1. crear el sitio de Jira Cloud con el plan gratuito y sumar al equipo;
     2. crear un proyecto Scrum;
     3. importar el CSV: qué columna va a qué campo (Summary, el tipo de trabajo, la épica o el padre, la descripción, los criterios y la estimación) y el límite por archivo;
     4. crear los sprints, a mano si no se importan (verificado, no supuesto);
     5. pasar las historias del backlog al sprint;
     6. mover el tablero (por hacer, en curso, hecho);
     7. mirar el avance.
   - Suma `RGP/Prueba-Jira.csv`, con pocas filas, para probar la importación antes que los planes, y lo explica en el instructivo.
   - Sin capturas de pantalla: los menús se nombran como figuran en la documentación.
4. **Comparador.** Suma al final de los dos documentos la tabla que los compara: qué cambia y qué no. Completa la lámina de comparación.
5. **Revisor y aplicador**, como en 1248. Comprueba que los CSV sigan el formato documentado, que los dos planes cubran el mismo alcance, y que el instructivo se pueda seguir paso a paso sin saber de Jira.

Cada rol termina con un texto de 3 líneas como máximo.
