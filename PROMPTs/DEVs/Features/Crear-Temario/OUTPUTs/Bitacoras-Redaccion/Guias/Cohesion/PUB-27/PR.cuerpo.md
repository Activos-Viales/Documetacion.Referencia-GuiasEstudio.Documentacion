## Qué se publica

La versión 0.7.0 de las guías de estudio, escrita sobre el temario 2.5, para un grupo que recibe un sistema hecho por otro (detalle en la entrada 0.7.0 del `CHANGELOG.md`):

- **Guía 3, U-N7.8 «El traspaso: entregar y recibir un sistema».** Una unidad nueva, el capítulo 9, que se lee después de U-N7.7: qué lleva el informe de traspaso y cómo se llena, cómo se recibe un sistema levantándolo desde su etiqueta, y su plantilla `TRASPASO.md` en siete partes.
- **Ejemplo EJ-N7.14.** Un traspaso lleno con esa plantilla sobre la etiqueta `id1-i5`: cada dato con su ruta y su etiqueta, con roles ilustrativos (sin nombres de personas) y sus defectos declarados.
- **Guía 1, T-N1.7.4 «Leer un ADR heredado y aceptarlo o reemplazarlo»,** con la plantilla de ADR.
- **Mapa conceptual.** La ruta de lectura RL-8 «Recibo un sistema hecho» y su línea en el marco; dos preguntas de consulta, CON-16 y CON-17 («¿Qué le dejo al grupo que sigue?»).
- **Temario 2.5:** 102 unidades y 361 temas (antes, 101 y 357). **Glosario:** entregar y recibir un sistema, etiqueta y traspaso.
- **Láminas.** La LG-03 suma el paso 9, el traspaso; la LG-01 suma T-N1.7.4. En la Presentación 001, los dos recortes de la LG-03 (láminas 08 y 13) siguen a la lámina nueva.

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`6b3486c`), con veredicto PASA:

- los nueve verificadores del material, en verde;
- el mensaje del commit nuevo, contra la lista de términos que no se publican, y sin equipos, direcciones, rutas ni claves;
- las 6 imágenes agregadas o cambiadas, abiertas una por una: láminas sin capturas de teléfono, cuentas, direcciones ni servicios privados;
- los 27 archivos agregados o cambiados, ninguno de más de 50 MB (el mayor tiene 15,0 MB);
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.7.0 (temario 2.5), y el diff entero contra la misma lista: sólo enlaza repositorios públicos y el ejemplo de traspaso usa roles, con las claves nombradas por su variable y sin valores.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control y sin revisarlas antes. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
