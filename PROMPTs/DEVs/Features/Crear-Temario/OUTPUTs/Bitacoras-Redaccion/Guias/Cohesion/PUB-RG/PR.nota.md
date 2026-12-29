# PR de las guías (pr) · sáb 12/12/2026 20:02 -03

**FUSIONADO.** PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/1 · merge `02be85b0244204b2d5c26ebb6643bed857e995cc` (merge_method «merge»).

**Visibilidad:** pública (`private: false`, `visibility: public`); main sin protección, permiso push y admin.

**Etiquetas subidas (8):** id1-i1 → fd95a76 (commit lateral, D55), id1-i2 → 09991a8, id1-i3 → f8b1f82, id1-i4 → 987e043, id1-i5 → e06c32b, id2c-i1 → 13ee442, id2c-i2 → af27cb3, id2c-i3 → 025baa0. Una por una; leídas después en la API con el mismo SHA.

| Paso | Resultado |
|---|---|
| 1 · GET del repo | público; main remota `b54d991` = origin/main local; origin/main es ancestro de la rama; 0 PR abiertos |
| Barrido | NO PASA resuelto en D55 (7630ca0 excepción escrita, id1-i1 se sube, peso en D54); cabeza auditada `5593d63` = construccion/escritura |
| 2 · Push | rama nueva en origin y 8 etiquetas, sin --tags ni --force; credencial por ayudante desde variable de entorno |
| 3 · PR | #1, de construccion/escritura a main; cuerpo en `PR.cuerpo.md`, cruzado con la lista V2 en memoria: 0 coincidencias |
| 4 · Fusión | relectura final: open, head `5593d63…`, mergeable true, clean; guarda explícita pasó; PUT merge con sha → merged true |
| 5 · Después | GET del PR: merged true, merge_commit_sha `02be85b`; fetch; main local `branch -f` a `02be85b` (no estaba en uso; checkout sigue en construccion/escritura); DELETE de la rama remota 204 y GET 404; rama local se queda |
| Revisiones | Arquitectura-NET-Clean-1, cinco primeras «revisión»: 883da15, aa7a889, 264647b y b2428a1 en origin/main; 19fa5b9 es de Lab-Documentos (el texto lo dice), no de este repo. En todo Guias/ e Integracion/: 29 SHA distintos, 18 en origin/main, 0 locales fuera de main, 11 de repos externos |

Sin CI en el repo: la guarda de corridas no aplica; la reemplazan el barrido y la autorización N203/N120 (actuación 041), citada en el cuerpo. Aviso a quien pidió: queda a cargo de quien preside.

`git status --porcelain | wc -l` → 0 · `git rev-parse --short HEAD` → 5593d63
