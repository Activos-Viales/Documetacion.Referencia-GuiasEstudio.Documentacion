# PR de publicación · guías 0.6.0

**Estado: FUSIONADO.** 2026-12-21 19:20-19:22 -0300.

- PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio/pull/8 (construccion/2.7 → main), título «Guías de estudio 0.6.0: Interactive Server frente a WebAssembly y la hoja compañera de los mapeos». Cuerpo: `PR.cuerpo.md` (0 términos de la lista privada V2, 0 de fases, mesas o sesiones).
- Merge: `532e643e0d3379e5f0e55a0e64026fd2cf2bdbaa` (merge_method merge; padres 6b9b028 y 4aeeb59), merged_at 2026-12-21T22:21:24Z.
- Visibilidad: `public` (private false), por GET del repositorio.
- Etiquetas subidas: ninguna (las 8 que cita el material ya estaban en origin; sin --tags ni --force).

## Pasos

1. Antes del push: visibilidad public; `ls-remote` main = origin/main = 6b9b028; construccion/2.7 = 4aeeb59; árbol limpio. PASA.
2. Push de construccion/2.7 con ayudante de credencial desde variable de entorno: rama nueva en origin en 4aeeb59. PASA.
3. POST del PR: número 8, head 4aeeb59. PASA.
4. Relectura: head 4aeeb59, mergeable true, mergeable_state clean; guarda superada; PUT merge: «Pull Request successfully merged». PASA.
5. Después: GET del PR, merged true y sha 532e643; fetch, main local avanzado con `branch -f` (la rama actual es construccion/2.7, no se cambió) y main = origin/main = 532e643; DELETE de la rama remota 204 y GET 404, fetch --prune; la local se queda. CHANGELOG de origin/main abre con «## 0.6.0 · 2026-12-21 · temario 2.4»; README L80: «La versión vigente es la 0.6.0». PASA.

Guarda usada (repo sin CI): barrido G5 PASA sobre 4aeeb59 y autorización N203 y N120 (actuación 041), citada en el cuerpo.

`git status --porcelain | wc -l`: 0
`git rev-parse --short HEAD`: 4aeeb59
