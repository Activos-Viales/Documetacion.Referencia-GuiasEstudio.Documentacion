# PUB-28 · publicación 0.7.1 (pr) · 2026-12-22 13:29

**FUSIONADO.** PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/10 · merge `35fbbdb92d2c215f92fe70fd6f6bbe40e1476058` (merge_method merge; padres 00d90e9 y 62ce813) · visibilidad: **pública** (private=false) · etiquetas subidas: ninguna (las 8 citadas ya estaban en origin, barrido G5 fila 6).

| Paso | Resultado |
|---|---|
| 1. Antes del push | API: private=false, visibility public, push=true. origin/main = main remota = 00d90e9. `rev-parse --short construccion/2.9` = 62ce813. PR abiertos: ninguno |
| 2. Push | `construccion/2.9 -> construccion/2.9` (rama nueva), ls-remote 62ce813. Credencial por ayudante desde variable de entorno; sin --tags ni --force |
| 3. PR | #10, de construccion/2.9 a main, head 62ce813. Cuerpo en PR.cuerpo.md, contrastado en memoria con la lista V2: 0 coincidencias en 32 expresiones |
| 4. Fusión | Relectura: head 62ce813, mergeable true, state clean, main remota 00d90e9: guarda pasada. PUT merge con sha: merged true |
| 5a. GET del PR | merged true, state closed, merge_commit_sha 35fbbdb |
| 5b. fetch | origin/main 00d90e9..35fbbdb; `branch -f main origin/main` (la rama actual es construccion/2.9, no se cambió): main = 35fbbdb |
| 5c. Rama remota | DELETE 204, GET luego 404; local construccion/2.9 se queda (62ce813) |
| 5d. Versión en origin/main | CHANGELOG arriba: «## 0.7.1 · 2026-12-22 · temario 2.5»; README línea 81: «La versión vigente es la 0.7.1 … sobre el temario 2.5» |

Nada de la bitácora entró al repo de las guías (sin commits nuevos de esta etapa). La nota a quien pidió va como aviso.

Cierre:
- status --porcelain | wc -l: 0
- rev-parse --short HEAD: 62ce813
