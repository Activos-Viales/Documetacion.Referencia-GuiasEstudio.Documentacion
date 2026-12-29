# Refutación · lo que cae y lo que se sostiene

Refutador (carta 034 §1.5), fase 1250, 9/12/2026. `R-B` y `R-F` son mis filas de `Busquedas.md` y `Fuentes.md`.

## 1. Las citas

Cotejé 58 citas literales de las cuatro notas contra los textos bajados y el clon: aparecen las 58 (R-B20).

## 2. Lo que cae

1. **«Sólo hay testimonios» (Inv-1 §5) y «no hay medición de una spec por persona» (Inv-3 §5).** Hay una, autopublicada por una consultora (Uvik, 2/12/2026, R-F03): 50 tickets Python de producción, una spec por ticket, un ingeniero con su agente, control sin spec y revisor ciego.
   - Spec Kit fusionó 40 de 50 y el control 36: dentro del ruido que declara, ±10 puntos.
   - Costó USD 3,33 por ticket fusionado contra 2,43; 44 minutos de mediana contra 29.
   - En el 12,5 % de los fusionados el código no coincidía con su spec; defectos en revisión, 0,57 contra 0,86.
   - «A spec paid for itself on feature and data-pipeline tickets and did not pay for itself on bug-fix, refactor, or test-writing tickets».
   - Límites que declara: «One team ran the benchmark»; «One ticket at a time».
2. **«Crítica en castellano: sin resultados» (Inv-1 §5).** Aparece, traducida (R-B07): «La crítica del waterfall no es incorrecta. Simplemente apunta al SDD mal hecho, no al SDD en sí» (R-F05). Escrita en castellano no hallé (una búsqueda).
3. **«GitHub Docs da el mecanismo para aprobar, no los criterios» (Inv-4 §7): cae en parte.** Dos páginas que Inv-4 no abrió traen criterio: «Read through the pull request summary and any relevant comments or issues to build context» (R-F01) y «Assess security and dependencies» (R-F02). Su propia G01 pide revisar la seguridad si el PR toca «dependencies, authentication, permissions, workflows, or code that handles sensitive data». De diseño, pruebas o legibilidad no aparece nada: sigue haciendo falta Google (E06).

## 3. Lo que se matiza

1. **«Lo creó y lo mantiene GitHub»: se sostiene** (organización `github`, «Copyright GitHub, Inc.», anuncio en github.blog, `SUPPORT.md`), con tres precisiones:
   - el blog de Microsoft del 10/6/2026 dice «created by Microsoft» (I2-F8);
   - el fundador firma «Principal Product Manager» en el blog de GitHub y «Principal Product Engineer» en el de Microsoft, y ninguna firma dice el empleador;
   - la historia oficial llama al período actual «Community stewardship», y del equipo de Cosmos DB dice: «a Microsoft product team distinct from the Spec Kit maintainers, not independent third-party adoption» (R-F07).

   La línea de Inv-1 §6.3 queda como está.
2. **«Nadie lo llama estándar»: literal, se sostiene** (R-B05 y R-B16, 0 aciertos). Pero sí lo llaman referencia, en el mismo clon: el boletín de junio de 2026 dice «Spec Kit is its reference implementation», y SSOJet, «GitHub Spec Kit is the category anchor» (R-F06). Es prensa promocional que el proyecto recoge de sí mismo: alcanza para «referencia», no para «estándar».
3. **«La spec como issue padre y sus historias como sub-issues» (Inv-4 §8.1, Inv-3 §6): ninguna herramienta lo hace así.** Las tres extensiones comunitarias que crean un issue por spec cuelgan tareas o fases (R-B18):
   - `project`: «a parent feature issue […] one native sub-issue per task»;
   - `linear`: «one issue per spec, a sub-issue per task phase»;
   - `jira-sync`: «Story per spec, Subtask per phase».

   Inv-3 no listó `team-assign`: «Assign tasks.md items to human engineers». Todas, `verified: False`; leí el catálogo, no el código.
4. **«200 a 400 líneas» (Inv-4 §6) ya tiene fuente abierta:** «developers should review no more than 200 to 400 lines of code (LOC) at a time» (R-F04). Es el proveedor contando su estudio; el original de 2006 sigue sin leer. Vale como dato rotulado, no como umbral.

## 4. Lo que se sostiene, revisado

- **Spec Kit y el SDD no están en GitHub Docs:** su buscador da 0 para `"spec kit"` y `"spec-driven"` (R-B01). Tampoco hay cifra de tamaño (R-B02).
- **Spec Kit no trae gestión de equipo:** en todos los `.md` del clon, «sprint», «scrum», «product owner», «per developer» y «cloud agent» dan 0 archivos (R-B17).
- **No hay comando oficial de spec a issue:** `extensions/github` trae sólo `taskstoissues` (R-B18).
- **Ningún estudio controlado de equipos:** ni en arXiv (17, R-B13) ni en Crossref (27 títulos, 5 de ACM y 3 de IEEE, R-B14). OpenAlex y DBLP rechazaron la consulta; Google Scholar, ACM DL e IEEE Xplore no se consultaron de forma directa (R-B15).
- **Nadie prescribe una spec por desarrollador** (R-B06) **ni cuenta un relevamiento con usuarios hecho con Spec Kit** (R-B11).

## 5. Sin verificar

SNCF Connect, «2–4× velocity gains»: sólo por el boletín de junio; la página no abrió (R-F10). De R-F08 y R-F09 leí sólo el resumen.

## 6. Para la síntesis

1. La hipótesis queda como convención propia: «un issue por spec» existe en tres extensiones comunitarias, con tareas o fases como sub-issues.
2. «No todo issue lleva spec» ya tiene un dato: rinde en funcionalidades, no en defectos ni refactorizaciones.
