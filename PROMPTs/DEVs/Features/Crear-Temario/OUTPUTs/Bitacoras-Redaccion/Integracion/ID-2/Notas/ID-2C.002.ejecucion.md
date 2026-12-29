# ID-2C · 002 (id2c-i3) · Ejecución (constructor de C, 1158, punto 3)

9/12 21:11 a 22:31. E2 por la spec: `specs/002-alta-bacheo/`, HC-5 y HC-6 en cinco historias. **Cerró: converge 1 vuelta, «Converged».**

## Qué se hizo

- Frase y respuestas de clarify (3 vueltas), escritas antes (21:11, 21:17, 21:19). Sesiones según d. 13 de la 1153: `claude -p --setting-sources project,local --strict-mcp-config`, Claude Code 2.1.310, `claude-opus-5-5`.
- Tiempos del agente: specify 144 s; clarify 138+112+61; plan 494; checklist ∥ tasks 88 ∥ 328; analyze 147; implement 1 ~340 (cortada); implement 2 2.074 (186 vueltas); converge 89. Reloj: 80 min, con 20 de cola y ~6 perdidos.
- **Turno 1483:** 20 min en cola (carga 28 de 24), cancelado 21:37. Implement 1 se lanzó sin dotnet y se cortó a las 21:43, sin marcar tareas: el agente anterior de esta fase terminó y su proceso se fue con él. Lo retomé.
- **Turno 1486** (prioritario 2/4, tarea 189): activo 21:49:02, cerrado 22:29:27. Compose `guias-id2c`: db + sdk; `dotnet` del agente por un envoltorio `docker exec`. Consigna nueva, `sk8b`, escrita antes: «seguí desde los cambios».
- Mi corrida aparte, desde limpio: **246 en verde, 0 avisos**. Quickstart reducido con `api` y `panel` (puertos 8380 y 8381): 8 escenarios y el panel dan lo esperado. Matriz: 38 CA, 0 vacías, 110 métodos.
- Copia a `C-Con-SDD/` (`git archive`, `diff -rq`: igual) + `SALIDA-I3.md` + `sesiones/002-alta-bacheo/` (rutas y usuario cambiados por marcadores). Secretos y hosts: nada nuevo.

## Defectos y desvíos

- analyze: D1 CRITICAL (falta la tarea del registro de avance) y otros, **no aplicados** (consigna del agente anterior). Converge no los ve.
- implement: subió a 300 s un timeout en 2 fixtures de la 001 (DROP/CREATE DATABASE de 20 y 16 s con el host cargado); sin TDD en Domain y Application; 2 arreglos fuera de tareas; `api.md` 0/38; informe en inglés; T002, T079 y T080 sin marcar.
- Converge: área > `decimal.MaxValue` da 400, no 422 (FR-004).
- Visto por mí: 201 da `4.25` y GET `4.250`.
- El agente corrió `ps aux` en el host. No está en `--allowedTools` y Claude Code lo aceptó igual (`source: config`, `subcommandResults`). Supongo que lo tomó como orden de sólo lectura: es una deducción, no lo verifiqué. **Para la presidencia:** revisar `--allowedTools`.

## Para la presidencia

- **i4 e i5: A CONSTRUIR.** i3 cerró a las 22:30, después de las 21:25 de la regla del alcance §3. La ventana de la base cerraba a las 22:10: la fase la pasó.
- `id2c-i3` puede etiquetarse: el etiquetador toma `C-Con-SDD/`.
- `correr-i2.sh` montaba el repo de trabajo y ya no sirve: para la corrida de i2, la carpeta en `id2c-i2`, extraída con `git archive`.

## Al terminar

`docker ps -a` y `docker volume ls` con `name=guias-id2`: 0 y 0. Borré las imágenes `guias-id2c-api` y `-panel`. **Borré el repo de trabajo:** soy el último constructor de C (d. 5). Quedan `scratchpad/id2c-1158-aux/` (jsonl y registros) y `-consignas/`. Sin commit ni etiqueta en `RG/`.
