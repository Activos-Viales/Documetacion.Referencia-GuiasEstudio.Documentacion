## Qué se publica

La versión 0.4.1 de las guías de estudio, sobre el temario 2.2 (detalle en la entrada 0.4.1 del `CHANGELOG.md`). Cambia sólo la Presentación 001; las guías no cambian.

- **Guion.** Sigue con la misma agenda, los mismos bloques y los mismos minutos, y dice lo que hoy trae el material: la guía 7 tiene sus dos partes escritas, y la parte 2 (U-N13.8) es la integración con la API de la guía 1; lo que UICascaron todavía no ofrece va con «A CONSTRUIR». Nombra lo que la 0.2.0 sumó a la guía 1 en su parte de persistencia (el SQL propio desde EF Core, las tres estrategias para el esquema y la línea base) y a la guía 6 (dos modelos y un almacén, y la búsqueda híbrida). El reparto del SDD entre varias personas remite a la guía 8.
- **Los dos planes.** Remiten a la guía 8 para las specs que tocan el mismo código, en lugar de darlo por «A CONSTRUIR».
- **Láminas.** La portada ya no nombra una versión del temario. El LEEME dice que la pizarra de la guía 6 trae el ecosistema de IA local y que su recorte queda «A CONSTRUIR». Los recortes de las pizarras que cambiaron (LG-01, LG-06 y LG-07) se volvieron a generar y no cambian.
- **README y CHANGELOG.** El README da la 0.4.1 como versión vigente; el CHANGELOG suma su entrada.

Es un commit con 10 archivos, todos en `Presentaciones/Presentacion-001/`, más el `README.md` y el `CHANGELOG.md`.

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`d40d88d`):

- los nueve verificadores del material, en verde;
- el mensaje del commit, contra la lista de términos que no se publican, y sin equipos, direcciones, rutas ni claves;
- la imagen cambiada (la portada), abierta: sin versión del temario, sin cuentas, rutas, personas ni datos del equipo;
- los 10 archivos, ninguno de más de 50 MB (el mayor tiene 0,13 MB);
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el diff entero: nada fuera de la presentación, el README y el CHANGELOG; el texto agregado, contra la misma lista, sin enlaces externos nuevos;
- el README y el CHANGELOG coherentes con la versión 0.4.1.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control. Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
