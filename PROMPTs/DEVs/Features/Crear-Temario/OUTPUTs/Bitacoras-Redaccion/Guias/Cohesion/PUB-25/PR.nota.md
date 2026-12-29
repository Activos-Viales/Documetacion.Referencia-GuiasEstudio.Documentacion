# PUB-25 · publicación 0.5.0 · pr

**FUSIONADO.** dom 20/12/2026 18:3x.

- PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/7
- Merge: `6b9b02833974bd37184567421e0039719f3a84f7` (merge_method «merge», padres 565c482 y 1c4fb38)
- Visibilidad: public (private false), push permitido
- Etiquetas subidas: ninguna (las 8 ya estaban en origin; sin --tags ni --force)

| Paso | Resultado |
|---|---|
| 1 Antes del push | repo public; main remoto 565c482 = origin/main local = main local; construccion/2.6 → 1c4fb38; status 0 |
| 2 Push | `git push origin construccion/2.6` → new branch, remoto 1c4fb38 |
| 3 PR | POST /pulls → #7, head 1c4fb38; cuerpo en PR.cuerpo.md (CHANGELOG 0.5.0, barrido G5, autorización N203/N120) |
| 4 Fusión | relectura: head 1c4fb38, mergeable true, mergeable_state clean; guarda pasó; PUT merge → merged true, sha 6b9b028 |
| 5a GET PR | merged true, merge_commit_sha 6b9b028 |
| 5b Local | fetch 565c482..6b9b028; `branch -f main origin/main` (rama actual construccion/2.6, no se cambió) → main 6b9b028 |
| 5c Rama remota | DELETE construccion/2.6 → 204; GET → 404; la local queda |
| 5d Contenido | CHANGELOG de origin/main abre con «## 0.5.0 · 2026-12-20 · temario 2.3»; README L80 «La versión vigente es la 0.5.0» |
| 5e PR #5 | comentario con el texto pedido y «PR #7» (issuecomment-7894986614); PATCH closed → 200; estado closed, merged false; rama complemento/cdd intacta (eaefdff) |

Credencial: `git credential fill` a variable de entorno; curl por encabezado desde sustitución de proceso, git con ayudante que lee la variable. Nada en argumentos, archivos ni salida.

Cierre:
- `git status --porcelain | wc -l` → 0
- `git rev-parse --short HEAD` → 1c4fb38
