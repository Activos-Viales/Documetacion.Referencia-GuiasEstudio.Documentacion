Método: nota de retoma (pausa por la regla 12)
Fecha-hora: 2026-12-09T17:2x-03:00
Quién: presidencia de la mesa

# Retoma: la pausa de las 17:19 (cuenta B al 95 %)

INFRA pausó todo a las 17:19. La cuenta B llegó al 95 % y el PO todavía no había hecho el `/login` a la A. Se detuvieron los tres workflows en curso, se bajó lo que quedaba encendido y se cerraron sus turnos. **Se retoma cuando INFRA avisa que cambió la cuenta.** Las fechas las rehace INFRA.

## Las fases estacionadas (`en_pausa` en la base, con su `retoma`)

| Fase | Run | Agentes en caché | Consumido | Qué vuelve a correr | Qué quedó guardado |
| --- | --- | --- | --- | --- | --- |
| 1153 (guía 5) | `wf_38c52c6b-6cb` | 16 de 17 | 896,1 de 1365 | la cadena 3: el converge de EJ-N8.9, E2 y EJ-N8.17 | el repo de trabajo `scratchpad/sdd-1153/` y el volumen `guias-sdd-1153-db` |
| 1154 (guía 6) | `wf_9ccb8210-4cd` | 27 de 30 | 1985,4 de 2320 | lo que estaba en curso: U-N12.8, EJ-N12.I y lo que siga | el volumen `guias-ia-modelos`, que se borra al cerrar la fase |
| 1157 (ID-1, I3 a I5) | `wf_9e91b427-6a8` | 0 de 1 | 137,1 de 1100 | el constructor de I3, desde sus cambios en el árbol | los cambios de I3 sin commit en `RG/Integracion/ID-1-…`: compilados (turno 1403) y con el compose corrido (turno 1409), los dos con salida 0 |

**Turnos cerrados:** 1386, 1410 y 1411. **Bajado:** el compose `guias-id1-4b` (`down -v`) y los contenedores de la cadena de la 1153. No quedó nada encendido.

## Cómo se retoma

1. `puede_lanzar(<fase>)` en `t`, y el [PASE] de INFRA.
2. **La 1153:** `Workflow({scriptPath: "/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/wf-tandas.js", resumeFromRunId: "wf_38c52c6b-6cb", args: <el contenido de /vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/args-1153.json>})`.
3. **La 1154:** `Workflow({scriptPath: "/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/wf-tandas.js", resumeFromRunId: "wf_9ccb8210-4cd", args: <el contenido de /vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/args-1154.json>})`.
4. **La 1157:** `Workflow({scriptPath: "/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/wf-1157.js", resumeFromRunId: "wf_9e91b427-6a8"})`.
5. Cada una vuelve a `en_curso` con `scratchpad/en-curso-y-vigia.sh <fase> <run nuevo>`. El vigía del 85 % mide el run nuevo; lo consumido antes ya está asentado.

**Sin lanzar todavía:** la 1158, la 1159, la 1160, la 1328 y la 1350 (dependen de la 1153 y la 1154) y la 1163. Sus despachos y workflows están listos (`scratchpad/wf-*.js` y `args-*.json`). La 1328 y la 1163 cargan su estimado y sus horas al lanzarse.
