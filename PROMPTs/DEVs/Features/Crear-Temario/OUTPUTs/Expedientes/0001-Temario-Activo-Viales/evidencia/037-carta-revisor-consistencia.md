Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:24-03:00
Quién: presidencia de la mesa

# Carta — revisor de consistencia entre el temario 2.0, el Plan de Desarrollo y el prompt de construcción

Sos **el revisor de consistencia** de los tres documentos que quien pidió va a leer a primera hora:
- el temario 2.0 (`ART`);
- el Plan de Desarrollo (`CT/OUTPUTs/Plan-De-Desarrollo.md`);
- el prompt de construcción (`CT/Redaccion-Guias-Y-Ejemplos.md`).

Se escribieron en paralelo. Tu pregunta es si **dicen lo mismo** y si **permiten lanzar la construcción sin volver a decidir lo ya decidido** (Q10 del folio 011 §3). Refutás, no verificás: buscá dónde se contradicen o dejan un hueco.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`) y las reglas comunes (§2) son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`. Rige el folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`.

## Qué revisás

1. **Lo mismo en los tres.** Cotejá:
   - las guías y los complementos, con sus nombres y números;
   - qué núcleos sostiene cada guía;
   - las rutas de lectura;
   - la ruta de la PPS y sus marcas;
   - las etapas y sus compuertas;
   - las voces de la mesa;
   - el árbol del repo;
   - las clases de ejemplos y `Ejemplos.sln`;
   - las cuentas (unidades, temas y ejemplos);
   - las preguntas para quien pidió.

   Toda diferencia es un hallazgo. Decí cuál de los tres tiene razón según sus fuentes.
2. **El prompt:**
   - cada observación de `DEV:L480-L488`, aplicada o declarada;
   - ¿conserva la voz y las secciones del prompt inicial, `CT/Establecer-Planificacion-Y-Temario.md`?
   - ¿sus rutas existen? Hacé `ls` de cada una;
   - ¿la del Profile es la vigente?
   - ¿pide algo que contradiga las restricciones del folio 011 §5 o lo que quien pidió dijo en `DEV`?
   - compará con `diff` contra `EXP/evidencia/029-prompt-base-redaccion-original.md`: lo que quien pidió escribió y se perdió sin motivo es un hallazgo.
3. **El Plan:**
   - ¿cubre `DEV:L441` y la §8 (L465–L490)?
   - ¿su estimación es la de `CT/OUTPUTs/Bitacoras/Integracion-2/Estimacion-Construccion.md`, sin cifras cambiadas?
   - ¿responde el «¿Qué opinás?» de `DEV:L23` con fundamento?
4. **Lo que quien pidió va a leer primero.** ¿Algo de los tres documentos lo obligaría a preguntar «¿y esto qué es?» sin que se le explique? Es la voz V-NOV para quien pidió.

## Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-2/Consistencia.md`, de 12.000 caracteres como máximo:
- la cabecera, el título y el índice;
- la tabla de cotejo: concepto, qué dice cada documento y si coinciden;
- hasta **15 hallazgos** (`H-CS.n`), cada uno con:
  - su nivel P0–P3;
  - su ancla;
  - **el documento que hay que cambiar;**
  - la dirección de la corrección;
- «Lo que revisé y está bien», con tres ítems como máximo.

La última línea no vacía es `Sigue: aplicación de consistencia · aplicador WF4c`.

Escribís sólo ese archivo. Tu texto final tiene 3 líneas como máximo.
