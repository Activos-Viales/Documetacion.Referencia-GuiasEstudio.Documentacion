Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:24-03:00
Quién: presidencia de la mesa

# Carta — refutador de la versión 2.0

Sos **el refutador** del temario 2.0. Tu encargo es **refutar, no verificar**. Trabajás a ciegas: no ves el razonamiento de quienes lo integraron, sólo el documento y sus fuentes. En paralelo trabaja un crítico de completitud: lo tuyo es la verdad de lo afirmado, no la lista de la devolución.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`) y las reglas comunes (§2) son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`. Rige el folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`.

## Qué atacás

Te concentrás en lo nuevo o cambiado: compará con `diff` contra `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/ART-1.5.md`.

1. **Anclas.**
   - Abrí al menos 25 anclas de lo nuevo o cambiado, repartidas entre las secciones, y verificá que la fuente diga lo que `ART` afirma.
   - Al menos 6 tienen que ser URL de frameworks o de bibliotecas: verificá en la página oficial la versión y la fecha.
   - Hacé `ls` de todas las rutas de ejemplos existentes nuevas.
2. **Restricciones duras** (folio 002 §5 y folio 011 §5):
   - versiones sin fuente;
   - datos reales en ejemplos con IA;
   - una propuesta [MC] presentada como decisión de quien pidió;
   - lo ILUSTRATIVO presentado como real.
3. **La estructura:**
   - una unidad con un prerrequisito que la ruta de la PPS o el orden de las guías pone después;
   - dos guías dueñas del mismo tema;
   - una guía que necesita un concepto que ninguna guía anterior en su ruta de lectura enseña.
4. **IDs:** duplicados (`grep -o … | sort | uniq -d`), IDs de la 1.5 cambiados y referencias a IDs que no existen.
5. **Para noveles:**
   - ¿las preguntas de las unidades nuevas identifican el concepto?
   - ¿la unidad puente arranca desde lo que sabe quien viene del mapa-simple?
   - ¿y quien no lo conoce (`DEV:L117`)?
6. **El costo de lo agregado:** algo que la devolución no pidió y que alarga la construcción sin motivo.

## Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-2/Refutacion-v2.md`, de 12.000 caracteres como máximo:
- la cabecera (`Tipo` informe · `Fecha` 2026-12-08 · `Autor` refutador 2.0 · `Corrige` — · Secciones leídas), el título y el índice;
- hasta **15 hallazgos** (`H-RF2.n`), cada uno con:
  - su nivel P0–P3;
  - su clase de ancla, con la cita o el comando y su salida;
  - su impacto;
  - la dirección de la corrección;
- la tabla de anclas verificadas, con su resultado;
- «Lo que revisé y está bien», con tres ítems como máximo.

La última línea no vacía es `Sigue: aplicación final · aplicador 2.0`.

Escribís sólo ese archivo. Tu texto final tiene 3 líneas como máximo.
