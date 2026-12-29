# Viñeta del §5.5 (vineta)

- PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio.Documentacion/pull/5
- Merge: 75ea2663d36f0b439e3622c7f469ce5f7746358a (merge_method merge; commit 151387b)

Pasos:
1. Clon: status --porcelain = 14 al empezar. Worktree /vm/wt/av-doc-vineta-5-5 (no existía) en vineta/5-5 desde origin/main 2440d35.
2. L360 «-» -> «- Blazor Interactive Server frente a Blazor WebAssembly: dónde corre cada uno y cómo llega a los datos (EF Core en el servidor; desde el navegador, por la API).» con salto final. diff --stat: 1 archivo, 1+/1-.
3. Commit 151387b (Claude, Co-Authored-By), remite a Arquitectura-NET-Clean-4-Panel.md#t-n4-1-3.
4. GET del repo: public. Push de vineta/5-5 (el primer intento falló por variable del ayudante sin exportar; el segundo, bien). PR #5 creado; relectura: clean, cabeza 151387b. Fusión aceptada al primer intento.
5. PR merged true; DELETE de la rama 204, GET después 404; worktree remove y branch -D hechos; status --porcelain = 14 al terminar (antes de escribir esta nota, que la suma como no rastreada si la carpeta no lo estaba).
Credencial: git credential fill, por encabezado leído de stdin y ayudante con variable; nunca en argumento, archivo ni salida.
