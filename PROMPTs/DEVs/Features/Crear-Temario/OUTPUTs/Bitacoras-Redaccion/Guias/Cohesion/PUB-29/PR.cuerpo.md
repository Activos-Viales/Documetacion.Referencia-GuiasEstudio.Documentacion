## Qué se publica

La versión 0.7.2 de las guías de estudio, sobre el temario 2.5 (detalle en la entrada 0.7.2 del `CHANGELOG.md`). Suma la Presentación 002, para un grupo que recibe un sistema hecho; las guías y el temario no cambian.

- **Presentación 002, el guion** (`Presentaciones/Presentacion-002/Guion.md`), para un grupo que hereda el sistema del caso en la etiqueta `id1-i5`. Repite las cinco primeras partes de la 001, con sus láminas, adaptadas a quien recibe, y cambia las dos últimas: «Lo que reciben» (el sistema levantado en vivo con PdC-1 desde la etiqueta, 96 de 96; la aceptación, con 304 en verde, 5 ignoradas y 0 en rojo; los defectos declarados D1 a D3, una pieza de I6 y la firma de recibido, con la salida de PdC-9 por si falla en vivo) y «El tablero que heredan» (leído antes de cambiarlo, armado con el instructivo y el plan de la 001, y el traspaso propio). Con su `README.md`. En la 001, la frase del traspaso enlaza a la 002.
- **Presentación 002, las láminas:** tres nuevas, con el mismo generador y verificador de la 001: la portada, «Lo que reciben» y «El tablero que heredan». Las de las partes 1 a 5 son las de la 001, por ruta relativa; el orden de proyección está en `Laminas/LEEME.md`. Las láminas de la 001 no cambian.
- **README:** la versión vigente pasa a 0.7.2, el árbol suma `Presentacion-002/` y la fila de la guía 3 cuenta U-N7.1 a U-N7.8 (8).

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`41dddc7`):

- los nueve verificadores del material, en verde;
- el mensaje del commit nuevo, contra la lista de términos que no se publican;
- las 3 imágenes nuevas, abiertas una por una: sin equipos, direcciones, rutas, personas, claves ni servicios privados;
- los 21 archivos agregados o cambiados, ninguno grande (el mayor, 0,29 MB);
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.7.2 (temario 2.5);
- todas las líneas agregadas contra la misma lista: sin nombres de personas (el guion usa roles), sin valores de claves y sin repositorios nuevos fuera de los públicos; las guías y el temario, sin cambios.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
