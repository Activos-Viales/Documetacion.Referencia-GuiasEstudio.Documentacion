# PUB-27 · Publicación 0.7.0 · nota del integrador (pr)

**FUSIONADO** · 2026-12-21 20:10

- PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/9
- SHA del merge: `00d90e93f2cca0933b3246a738ca05e7fd9ad946` (merge_method «merge»; padres 532e643 y 6b3486c)
- Visibilidad: public (`private: false`), `permissions.push: true`
- Etiquetas subidas: ninguna (las 8 citadas ya estaban en origin, según el barrido G5)

| Paso | Resultado |
| --- | --- |
| 1. Antes del push | GET del repo: public. origin/main remoto = local = 532e643. `rev-parse --short construccion/2.8` = 6b3486c |
| 2. Push | `git push origin construccion/2.8`: rama nueva; sin --tags ni --force |
| 3. PR | POST /pulls: n.º 9, cabeza 6b3486c. Cuerpo en PUB-27/PR.cuerpo.md (qué se publica según el CHANGELOG 0.7.0, qué controla el barrido, autorización de quien pidió, línea de Claude Code) |
| 4. Fusión | Relectura: head 6b3486c, mergeable true, mergeable_state clean; guarda pasada; PUT /merge con sha: merged true |
| 5a. GET del PR | merged true, state closed, merge_commit_sha 00d90e9 |
| 5b. Local | fetch: origin/main 532e643..00d90e9; `branch -f main origin/main` (la actual es construccion/2.8, no se cambió de rama): main = 00d90e9 |
| 5c. Rama remota | DELETE ref: 204; GET siguiente: 404; la local construccion/2.8 queda |
| 5d. Contenido | CHANGELOG de origin/main abre con «## 0.7.0 · 2026-12-21 · temario 2.5»; README línea 81: «La versión vigente es la 0.7.0» |

Guarda usada en lugar de la CI: barrido G5 (PUB-27/Barrido-G5.md, PASA sobre 6b3486c) y autorización N203 y N120 (actuación 041).

Cierre:
- `git status --porcelain | wc -l`: 0
- `git rev-parse --short HEAD`: 6b3486c
