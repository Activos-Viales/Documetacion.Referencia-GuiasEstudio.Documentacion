# Armado b (2026-12-14)

**Remoto:** visibilidad public; main = e9d8bc626beff02796cbbf2f7bb3e22ebae7c67a (merge del PR #3; es el esperado).

**Clon de publicación:** limpio y en main; fetch sin novedades; rama `publicacion/2026-12-14-b` desde origin/main.

**Diff contra origin/main:**
- A `PROMPTs/DEVs/Features/Crear-Temario/INPUTs/Temario-Stack-Dot-NET.md`: copia exacta (cmp sin diferencias, también contra el blob del commit).
- M `README.md`: L7-9. Se suma el stack .NET y las tres carpetas pasan a enlaces relativos con ruta completa; las tres existen en el árbol.

**Barrido:** control-rg (8 clases) y patrones de V3_secretos sobre los dos archivos completos, con todas las coincidencias de cada renglón.
- Temario L328, clase bitácora: aceptado por D60.
- README L7, L8, L9, clase bitácora (2 por renglón): PROMPTs dentro de las rutas de las carpetas del repo; aceptados.
- V3: 0 hallazgos. No hay otros avisos.
- Corrida: el primer intento dio error porque control-rg pide como primer argumento un archivo con la lista; se corrigió con una lista de los dos archivos y el reintento salió bien. Prueba con falla plantada (bitácora, secreto y token): las tres se detectaron.

**Commit:** fdb3ee386c31e6f0ac3864a1d96a811192381212, «Repone el temario de partida del stack .NET y completa las rutas del README». Sin push.
