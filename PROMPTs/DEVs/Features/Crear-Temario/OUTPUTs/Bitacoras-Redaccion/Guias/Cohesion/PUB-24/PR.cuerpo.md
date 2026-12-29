## Qué se publica

La versión 0.4.0 de las guías de estudio, escrita sobre el temario 2.2 (detalle en la entrada 0.4.0 del `CHANGELOG.md`):

- **Guía 7, la parte 2.** La unidad U-N13.8, la integración: un toque crea el hallazgo y la API de la guía 1 lo recibe, con los temas T-N13.8.1 a T-N13.8.4 (este último, las evidencias pesadas), y el tema T-N13.4.4, cámara, audio y GPS. Todo con UICascaron 0.5.3 (etiqueta `v0.5.3`, commit `48fd43b`); lo que la 0.6.0 suma a la cámara no se corrió con esta guía.
- **Ejemplos.** EJ-N13.12, nuevo, en el navegador con el puente simulado (10 comprobaciones, 1 falla, explicada en su `SALIDA.md` §5); EJ-N13.13, nuevo y parcial: la foto con sus cinco fallas (13 comprobaciones, 0 fallas) y la ubicación A CONSTRUIR; EJ-N13.14, con una corrida nueva con la 0.5.3 (10 de 10); EJ-N13.11 es la app de la plantilla `UICascaron.Templates@0.5.3`.
- **Citas.** La guía cita los conocimientos de .NET MAUI y de Blazor WebAssembly de UICascaron (`KMAUI` y `KBWA`) en las unidades 1 a 4 y 7.
- **Remisiones.** Las que iban a la parte 2 sin enlace y con «A CONSTRUIR» pasan a enlace: en la guía 1, el complemento de mapas, el mapa conceptual y la lámina LG-07 (2.3).

Quedan A CONSTRUIR el audio, el video, la ubicación y el GPS, la vibración, las teselas sin señal, la cola reanudable de evidencias en la app y EJ-N13.15; quedan SIN VERIFICAR el paso del outbox a la API desde el teléfono y la foto enviada desde el teléfono. Cada guía y el CHANGELOG lo dicen.

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`cf3b4f4`):

- los nueve verificadores del material, en verde;
- los 2 mensajes de commit nuevos, contra la lista de términos que no se publican, y sin equipos, direcciones, rutas ni claves;
- las 7 imágenes agregadas o cambiadas, abiertas una por una: capturas de navegador y láminas, sin cuentas, notificaciones, redes ni datos del equipo;
- los 36 archivos agregados o cambiados, ninguno de más de 50 MB (el mayor tiene 5,35 MB);
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.4.0 (temario 2.2), y el texto nuevo de guías y ejemplos contra la misma lista: sólo enlaza repositorios públicos.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control y sin revisarlas antes. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
