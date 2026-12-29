## Qué se publica

La versión 0.2.0 de las guías de estudio, escrita sobre el temario 2.2 (detalle en la entrada 0.2.0 del `CHANGELOG.md`):

- **Guía 1, EF Core ampliado.** Tres temas nuevos: T-N2.7.6 (SQL propio desde EF Core: consultas, funciones y procedimientos), T-N2.8.4 (tres estrategias para el esquema) y T-N2.8.5 (de una base existente a migraciones: la línea base). Los acompañan variantes nuevas de EJ-N2.17, dos filas nuevas en EJ-N2.15 y en el anexo de mapeos, y EJ-N2.19, nuevo, con su `SALIDA.md`. La lámina LG-01 pasa a la 2.2.2 y el póster LG-01E (mapeos de EF Core) entra en la carpeta de la guía. El glosario suma once términos.
- **Guía 6, embeddings.** Dos temas nuevos en U-N12.4: T-N12.4.4 (dos modelos y un almacén) y T-N12.4.5 (búsqueda híbrida con RRF), con EJ-N12.27, que corre sin modelo, con PostgreSQL y pgvector en contenedor y, si se quiere, con un modelo de embeddings local. La LG-06 pasa a la 2.3 y entra el póster LG-06E. Suma tres paquetes a `Directory.Packages.props` y nueve términos al glosario.
- **Guía 7, al día con UICascaron 0.2.0** (etiqueta `v0.2.0`, commit `252f9ca`). Con esa versión volvieron a correr EJ-N13.1, EJ-N13.3, EJ-N13.6, EJ-N13.10 y EJ-N13.14, cada uno con su sección nueva en `SALIDA.md`. La autenticación muestra en práctica el ingreso con la API del producto.

Lo que no se pudo correr se dice en cada guía y en el CHANGELOG como SIN VERIFICAR. El temario sigue en 98 unidades.

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`) ya están en el repositorio, en el mismo commit.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`031cf01`):

- los nueve verificadores del material, en verde;
- los 11 mensajes de commit nuevos, contra la lista de términos que no se publican, y sin equipos, direcciones, rutas ni claves;
- las 12 imágenes agregadas o cambiadas: todas láminas generadas, ninguna captura con datos;
- los 119 archivos agregados o cambiados, ninguno de más de 50 MB (el mayor tiene 15,7 MB);
- las ocho etiquetas, en local y en el repositorio, en el mismo commit;
- el README y el CHANGELOG coherentes con la versión 0.2.0 (temario 2.2), y la guía 7 entera contra la misma lista.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control y sin revisarlas antes («podés publicar sin que las revise»). Su revisión sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
