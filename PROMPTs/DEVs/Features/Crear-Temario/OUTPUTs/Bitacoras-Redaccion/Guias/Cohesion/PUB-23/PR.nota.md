# PUB-23 · nota del integrador (pr) · publicación 0.3.0 (temario 2.2)

Sáb 19/12/2026. **FUSIONADO por el agente.**

- PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/3
- Merge: `027f66231be05bb1117240ca8fc1cfe9bb8ae7da` (merge_method merge; padres a46539e y 6806730), merged_at 2026-12-19T22:18:46Z.
- Visibilidad: public (private false), permissions.push true.
- Etiquetas subidas: ninguna. El barrido (punto 6) no anotó faltantes: las 8 (id1-i1..i5, id2c-i1..i3) ya en origin con el mismo SHA.

| Paso | Resultado |
|---|---|
| 1 Antes del push | public; origin/main = remoto = a46539e, ancestro de la rama; construccion/2.3 = 6806730; status vacío; sin PR abiertos |
| 2 Push | `construccion/2.3` creada en origin en 6806730; sin --tags ni --force |
| 3 PR | #3, cabeza 6806730; cuerpo en PR.cuerpo.md (qué se publica según CHANGELOG 0.3.0, el barrido, la autorización N203/N120) |
| 4 Fusión | relectura: head 68067304, mergeable true, clean; guarda pasó; PUT merge: merged true |
| 5 Después | GET PR: merged true, mismo sha; fetch a46539e..027f662; main local -> 027f662 con branch -f (HEAD sigue en construccion/2.3, sin cambiar de rama; git dejó main rastreando origin/main); DELETE ref 204, GET ref 404; rama local se queda |

**SHA citados en la guía 7.** Las 6 citas «revisión `h`» se reducen a tres distintas: 19fa5b9, 1f02f40 y 1f02f402054f… (forma larga). `git cat-file -e`: ninguna es objeto de este repo. Son revisiones de otros repos, como ya constaba en la publicación 0.2.0 (PUB-22). La guía 7 no cita revisiones de este repo, así que ningún SHA propio quedó fuera de main. Las revisiones de este repo (6 commits, cabeza 6806730) entraron sin aplastar, como segundo padre del merge.

Aviso a quien pidió: la publicación está hecha; su revisión sigue como aviso (N120).

Cierre: `status --porcelain | wc -l` = 0; `rev-parse --short HEAD` = 6806730.
