# PUB-241 · publicación 0.4.1 (pr) · 2026-12-20 17:2x

**FUSIONADO.** PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/6 · merge `565c482501f1a56f2819c17ea25dffae3ebd38af` (merge_method merge; padres 04ec1d8 y d40d88d) · visibilidad: **pública** (private=false) · etiquetas subidas: ninguna (el barrido G5 anotó «Faltan en origin: ninguna»).

| Paso | Resultado |
|---|---|
| 1. Antes del push | API: private=false, visibility public, push=true. origin/main = main remota = 04ec1d8. `rev-parse --short construccion/2.5` = d40d88d. PR abiertos: #5 (complemento/cdd), toca sólo Guias/Complemento-CDD/Complemento-CDD.md: sin archivos en común con los 10 de esta rama |
| 2. Push | `construccion/2.5 -> construccion/2.5` (rama nueva), ls-remote d40d88d. Credencial por ayudante desde variable de entorno; sin --tags ni --force |
| 3. PR | #6, de construccion/2.5 a main, head d40d88d. Cuerpo en PR.cuerpo.md, contrastado en memoria con la lista V2: 0 coincidencias en sus 5 expresiones; sin términos de bitácora |
| 4. Fusión | Relectura: head d40d88d, mergeable true, state clean: guarda pasada. PUT merge con sha: merged true, sin reintentos |
| 5a. GET del PR | merged true, state closed, merge_commit_sha 565c482 |
| 5b. fetch | origin/main 04ec1d8..565c482; `branch -f main origin/main` (la rama actual es construccion/2.5, no se cambió): main = 565c482. d40d88d es ancestro de origin/main |
| 5c. Rama remota | DELETE 204, GET luego 404; local construccion/2.5 se queda |
| 5d. Contenido en main | CHANGELOG: primera entrada «## 0.4.1 · 2026-12-20 · temario 2.2». README L78: «La versión vigente es la 0.4.1» |

Sin errores. Nada se escribió en el repo de las guías.

Cierre: `status --porcelain | wc -l` = 0 · `rev-parse --short HEAD` = d40d88d
