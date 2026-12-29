## Qué se publica

La primera versión completa de las guías de estudio del temario 2.1:

- **Las ocho guías** (`Guias/01` a `Guias/08`): arquitectura .NET limpia, pruebas, desarrollo tradicional, agentes, desarrollo con SDD, la capa de IA, aplicaciones móviles y SDD en equipo.
- **Los dos complementos**: entorno con contenedores, Git y CI, y mapas y GIS.
- **El caso integrador** (`Integracion/`): ID-1, un compromiso desde cero; ID-2, la misma porción en las variantes B y C; ID-3, un tramo en el mapa; y las pruebas de concepto.
- **Los ejemplos** (`Ejemplos/`), con su solución, las capturas que las guías citan, el temario, el marco de referencia, el mapa conceptual, los métodos y marcos, los anexos y la presentación.

Se fusiona con un commit de merge, sin aplastar ni reordenar la historia: las guías citan revisiones por su SHA y esas revisiones tienen que quedar en `main`. Con la rama se suben las ocho etiquetas que el material cita (`id1-i1` a `id1-i5`, `id2c-i1` a `id2c-i3`). `id1-i1` apunta a un commit lateral, fuera de `main`, que la ID-1 cita a propósito.

## Qué se controló

El repositorio no tiene CI. El control es un barrido independiente sobre esta misma cabeza (`5593d63`):

- los nueve verificadores del material, en verde;
- los 57 mensajes de commit, contra la lista de términos que no se publican;
- las 143 capturas distintas, abiertas una por una, sin equipos, direcciones, rutas, personas, cuentas ni claves (sólo loopback, nombres de ejemplo y datos tapados);
- los 81 archivos de texto que los verificadores no leen, y los zip, kmz y qgs por dentro, sin datos;
- ningún archivo de más de 50 MB (el mayor tiene 14,7 MiB; los PNG suman 135,2 MiB);
- las ocho etiquetas, y el README y el CHANGELOG coherentes con la versión 0.1.0 (temario 2.1.3).

Un mensaje de commit nombra la sigla de una metodología que la presentación ya menciona, sin ninguna ruta. Se acepta como excepción escrita: reescribirlo cambiaría los SHA de los 39 commits que siguen, que las guías citan.

## Autorización

Quien pidió las guías autorizó publicarlas por PR automático, con el barrido como control y sin revisarlas antes («podés publicar sin que las revise»). La revisión de quien pidió sigue después, como aviso.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
