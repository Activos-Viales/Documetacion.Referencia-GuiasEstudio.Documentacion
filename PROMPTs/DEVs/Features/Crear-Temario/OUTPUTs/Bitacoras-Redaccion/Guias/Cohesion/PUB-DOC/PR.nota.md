# PR de la publicación (pr), 2026-12-14

**Estado: FUSIONADO por el agente (pr), con merge delegado.** PR: https://github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio.Documentacion/pull/3
Merge: `e9d8bc626beff02796cbbf2f7bb3e22ebae7c67a` (merge_method merge, sin squash).

1. **Antes del push** (GET del repo): visibilidad `public` (`private: false`). El main remoto estaba en `5610891`, igual que en el armado, así que no había avanzado. No había PR abiertos.
2. **Push** de `publicacion/2026-12-14` (`7e34ef9`): hecho, sin force. El PR #3 apunta a main y cita N203 (exp. 0002, act. 041), el barrido y la revisión PASA. Relectura antes del merge: `clean` y head `7e34ef9a…11df`, con la guarda escrita. PUT merge con el sha: merged true.
3. **Después:** el PR quedó `merged: true`. El main del clon avanzó por fast-forward a `e9d8bc6`. La rama remota se borró (DELETE 204, GET 404) y la local también (`git branch -d`).
4. **Respaldo privado** (`sincronizar.sh`): rc 0, «archivos 2265, 290.9 MB» y «OK main a8e6c32…, privado». El sha nuevo es `a8e6c320bd8d19295ec2ed3839b784e81d4dcd88` (origin/main igual). Esta nota entró en esa corrida antes de este renglón; el renglón llega con la sincronización siguiente.

Cambio publicado: 4 temarios nuevos, 3 entradas movidas a `INPUTs/TMP/` (R100), las carpetas anteriores retiradas y el README reescrito. Sin imágenes. La carpeta viva no se tocó: el armado se hizo en el clon `.publicacion`.
