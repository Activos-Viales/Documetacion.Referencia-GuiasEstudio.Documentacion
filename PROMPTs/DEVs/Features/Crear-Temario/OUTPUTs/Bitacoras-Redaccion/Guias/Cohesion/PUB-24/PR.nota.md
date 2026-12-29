# PUB-24 · publicación 0.4.0 (pr) · 2026-12-20 11:26

**FUSIONADO.** PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/4 · merge `04ec1d875c8ff263fc8e11381af28fc5c161d089` (merge_method merge; padres 027f662 y cf3b4f4) · visibilidad: **pública** (private=false) · etiquetas subidas: ninguna (el barrido G5 anotó «Faltan en origin: ninguna»).

| Paso | Resultado |
|---|---|
| 1. Antes del push | API: private=false, visibility public, push=true. origin/main = main remota = 027f662. `rev-parse --short construccion/2.4` = cf3b4f4. PR abiertos: ninguno |
| 2. Push | `construccion/2.4 -> construccion/2.4` (rama nueva), ls-remote cf3b4f4. Credencial por ayudante desde variable de entorno |
| 3. PR | #4, de construccion/2.4 a main, head cf3b4f4. Cuerpo en PR.cuerpo.md, contrastado en memoria con la lista V2: 0 coincidencias en 32 términos |
| 4. Fusión | Relectura: head cf3b4f4, mergeable true, state clean, main remota 027f662: guarda pasada. PUT merge con sha: merged true |
| 5a. GET del PR | merged true, state closed, merge_commit_sha 04ec1d8 |
| 5b. fetch | origin/main 027f662..04ec1d8; `branch -f main origin/main` (la rama actual es construccion/2.4, no se cambió): main = 04ec1d8 |
| 5c. Rama remota | DELETE 204, GET luego 404; local construccion/2.4 se queda |
| 5d. SHAs citados | Los cinco primeros «revisión `h`» de la guía 7 son de repositorios públicos externos (Lab-Documentos `19fa5b9` ×3, Lab-E2E.WebBlazor `1f02f40` ×2), no de este repo: `cat-file -e` no aplica. Se comprobaron en su repo por API: 200 los dos. Los dos commits de la rama (f7d8c0c, cf3b4f4) son ancestros de origin/main |

Sin reintentos ni errores. Nada se escribió en el repo de las guías.

Cierre: `status --porcelain | wc -l` = 0 · `rev-parse --short HEAD` = cf3b4f4
