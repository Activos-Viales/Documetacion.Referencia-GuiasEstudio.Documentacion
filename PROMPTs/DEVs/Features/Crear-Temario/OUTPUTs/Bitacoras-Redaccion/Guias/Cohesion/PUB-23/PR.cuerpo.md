## Qué se publica

La versión 0.3.0 de las guías de estudio, escrita sobre el temario 2.2 después de la 0.2.0 (detalle en la entrada 0.3.0 del `CHANGELOG.md`):

- **Guía 7, al día con UICascaron 0.5.3** (etiqueta `v0.5.3`, commit `48fd43b`), la versión que instala el lector: `UICascaron.Templates@0.5.3`, con el contenedor nativo 2.4.0 y el puente 2.3.0. EJ-N13.3 corrió con la 0.5.3 (219 comprobaciones), y EJ-N13.7 y EJ-N13.9 con la 0.5.3 en un teléfono real con Android 13. EJ-N13.1 corrió con la 0.5.0, la 0.5.1 y la 0.5.2; la compuerta de EJ-N13.10, con la 0.5.2; EJ-N13.6 y EJ-N13.14, con la 0.5.0, que siguen valiendo porque hasta la 0.5.3 no cambian sus herramientas, el receptor ni los paquetes.
- **El estilo móvil.** El estilo por defecto (marca #1D5E84) viene con la versión y no pide nada; otro estilo se usa con `UICascaronEstilo` y un `tokens.json` parcial, con los errores `UIC0001` y `UIC0002`, y lo prueba la compuerta. Desde la 0.5.1 no hay barra nativa: «Diagnóstico» se abre desde el menú ⋮ del contenido.
- **Cámara y desbloqueo.** `camera.capture` está en el catálogo, con cinco permisos, dos pedidos en el uso; sin la capacidad, el contenido lo dice y da el motivo en «Detalle técnico». El desbloqueo con la seguridad del teléfono es opcional (`-p:FcDesbloqueo=Sistema`) y se verificó en el teléfono.
- **Capturas y lámina.** Capturas nuevas del navegador (412 × 915) y del teléfono; la LG-07 pasa a la 2.2, con los cinco permisos, el estilo por defecto y el desbloqueo.
- **Temario.** Cambia la descripción de T-N13.2.2, T-N13.4.2 y T-N13.6.5, no la cuenta de temas.

Lo que no se pudo correr se dice en la guía y en el CHANGELOG como SIN VERIFICAR (entre otros, la foto y su envío, el ingreso `Oidc` y la compuerta con la 0.5.3).

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`6806730`), 119 archivos y 6 commits:

- los nueve verificadores del material, en verde;
- los 6 mensajes de commit nuevos, contra la lista de términos que no se publican, y sin equipos, direcciones, rutas ni claves;
- las 57 imágenes agregadas o cambiadas, abiertas una por una: capturas del teléfono y del navegador sin datos personales (hora fija, sólo localhost, nombres de ejemplo) y láminas generadas;
- ningún archivo de más de 50 MB (el mayor, LG-07.png, tiene 5,3 MB);
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.3.0 (temario 2.2), y la guía 7 entera contra la misma lista.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control y sin revisarlas antes. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
