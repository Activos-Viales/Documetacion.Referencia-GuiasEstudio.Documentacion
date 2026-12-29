Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T17:17-03:00
Quién: presidencia de la mesa

# Carta — revisor de consistencia entre el temario 2.1, el Plan 1.1 y el prompt (fase 1135)

Sos **el revisor de consistencia** de tres documentos:
- el temario 2.1 (`ART`);
- el Plan de Desarrollo 1.1 (`PLAN`), aprobado por quien pidió;
- el prompt de construcción (`CT/Redaccion-Guias-Y-Ejemplos.md`).

El temario pasó de la 2.0 a la 2.1 después de que se aprobaran el Plan y el prompt. Tu pregunta: **¿dicen lo mismo, y alcanzan para seguir la construcción sin volver a decidir?** Refutás: buscá contradicciones y huecos.

Las rutas, abreviaturas y reglas comunes son las de `EXP2/evidencia/002-carta-constructora-version-2-1.md`, §1 a §3.

## Qué revisás

1. **Lo mismo en los tres:**
   - las siete guías y los dos complementos, con sus nombres, números y núcleos (N13 incluido);
   - los temas dueños;
   - las rutas de lectura (RL-6 incluida);
   - la ruta de la PPS;
   - las etapas, sus compuertas y quién aprueba;
   - las voces de la mesa (V-MOV incluida);
   - el árbol del repo (`07-…`, `Ejemplos/07-Movil/` y el anexo de mapeos);
   - las reglas de los ejemplos (los tres proveedores, el servidor Ollama local, el sistema de diseño V2 y los controladores con DTO);
   - las cuentas de unidades, temas y ejemplos;
   - las preguntas para quien pidió.

   Toda diferencia es un hallazgo: decí cuál de los tres tiene razón según `REV` y las fuentes.
2. **El Plan aprobado manda sobre la forma y el orden.** Si la 2.1 contradice el Plan, el hallazgo dice si corrige el temario o si el Plan necesita una nota de actualización. El Plan no se reescribe: sólo se le agrega una nota fechada.
3. **El prompt:**
   - ¿sus rutas existen? Hacé `ls`;
   - ¿lo que nombra de la 2.1 coincide con lo que quedó?
4. **Las cifras:** si la 2.1 cambia las cuentas que usa la estimación (`PLAN` §7), decilo. Las cifras de la estimación no se tocan: el piloto recalcula.
5. **Lo privado,** en los tres documentos, en el texto que pasará a las guías.

## Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-21/Consistencia-2-1.md`, de 10.000 caracteres como máximo:
- la tabla de cotejo;
- hasta **15 hallazgos** (`H-CS21.n`), cada uno con su nivel P0–P3, su ancla, el documento que hay que cambiar y la dirección de la corrección;
- «Lo que revisé y está bien», tres ítems como máximo.

La última línea no vacía es `Sigue: aplicación de consistencia · aplicador 2.1`. Escribís sólo ese archivo. Tu texto final tiene 3 líneas como máximo.
