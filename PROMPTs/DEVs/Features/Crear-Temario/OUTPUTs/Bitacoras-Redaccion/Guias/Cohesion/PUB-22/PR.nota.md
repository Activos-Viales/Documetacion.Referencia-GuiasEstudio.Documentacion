# PUB-22 · nota del integrador (pr) · publicación 0.2.0 (temario 2.2)

Sáb 19/12/2026, 09:0x. **FUSIONADO por el agente.**

- PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/2
- Merge: `a46539e67f333f516cc8705b1028424390c10e8a` (merge_method merge; padres 02be85b y 031cf01), merged_at 2026-12-19T12:06:25Z.
- Visibilidad: public (private false), permissions.push true.
- Etiquetas subidas: ninguna. El barrido (punto 5) no anotó faltantes; comprobado: las 8 (id1-i1..i5, id2c-i1..i3) en origin con el mismo commit que en local.

| Paso | Resultado |
|---|---|
| 1 Antes del push | public; origin/main = remoto = 02be85b, ancestro de la rama; construccion/2.2 = 031cf01; status vacío |
| 2 Push | `construccion/2.2` creada en origin en 031cf01; sin --tags ni --force |
| 3 PR | #2, sin otros PR abiertos; cabeza 031cf01; cuerpo en PR.cuerpo.md (qué se publica según CHANGELOG 0.2.0, el barrido, la autorización N203/N120) |
| 4 Fusión | nota con el enlace antes de fusionar; relectura: head 031cf016, mergeable true, clean; guarda pasó; PUT merge: merged true |
| 5 Después | GET PR: merged true, mismo sha; fetch 02be85b..a46539e; main local -> a46539e con branch -f (HEAD sigue en construccion/2.2, sin cambiar de rama); DELETE ref 204, GET ref 404; rama local se queda |

**SHA citados (git cat-file -e + ancestro de origin/main).** Los «revisión `h`» de las guías mezclan revisiones de este repo y de otros (Lab-Documentos, el repositorio de origen, AIL):
- Guía 1: los 5 primeros propios (af1043c, b2428a1, 264647b, 00047e9, aa7a889) en origin/main. Entre los 5 primeros citados sin filtrar, 82b2fe1 y 1f02f40 son de otros repos (Lab-Documentos y el de origen): no son objetos de este, como corresponde.
- Guía 6: sus 3 propios (af1043c, 95c5fdd, fa24733) en origin/main; 19fa5b9, 9572a63 y 1f02f40 son de otros repos.
- Guía 7: no cita revisiones de este repo; sus 3 (19fa5b9, 1f02f40 corto y largo) son de otros repos.
Ningún SHA propio citado quedó fuera de main.

Aviso a quien pidió: la publicación está hecha; su revisión sigue como aviso (N120).

Cierre: `status --porcelain | wc -l` = 0; `rev-parse --short HEAD` = 031cf01.
