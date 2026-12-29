Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:19-03:00
Quién: presidencia de la mesa

# Carta — refutador de la versión 2.0 (núcleos nuevos y enmiendas)

Sos **el refutador** del ítem que te nombra el despacho (`ÍTEM`, `ARCHIVO`), en la mesa sobre el temario de guías de estudio del proyecto de activos viales. Tu encargo es **refutar, no verificar**. Trabajás a ciegas: no ves el razonamiento de la comisión, sólo su documento.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`), las lecturas previas y las reglas comunes son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`, §1 a §3, que leés entera: ahí está también lo que se le pidió a tu ítem (§4). Rige el contrato del folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`.

## Qué atacás

1. **Anclas.**
   - Abrí al menos 12 anclas al azar, repartidas entre las secciones, y verificá que la fuente diga lo que el documento afirma (E2).
   - Hacé `ls` de **todas** las rutas de ejemplos «existentes» (E1).
   - Abrí al menos 5 de las URL externas, o todas si son menos, y verificá la versión y lo que se les atribuye.
2. **La devolución.**
   - **Lo de quien pidió no aplicado:** compará el documento con las líneas de `DEV` que la carta 026 §4 le asigna al ítem. Un punto de quien pidió sin aplicar es P1.
   - **Una propuesta [MC] tratada como decisión de quien pidió, o adoptada sin evaluar:** P0 si se la presenta como del PO; P2 si sólo falta el motivo.
   - **Una decisión de quien pidió que el documento reescribe a su gusto:** contrastala con el anexo B (`DEV:L554-L667`).
3. **Restricciones duras** (folio 002 §5 y folio 011 §5): afirmaciones sin ancla, versiones sin fuente, datos reales en ejemplos con IA, archivos tocados fuera del propio, y lo ILUSTRATIVO presentado como real.
4. **El objetivo:**
   - lo agregado sin que nadie lo pidiera;
   - lo que falta para que la guía del ítem se pueda escribir sin volver a decidir;
   - si hay una solución más chica que cumpla.
5. **Para noveles:**
   - ¿las preguntas identifican el concepto (F7)?
   - ¿la cadena arranca desde lo que sabe alguien que no conoce el mapa-simple (`DEV:L117`)?
   - ¿lo marcado por V-NOV quedó tratado?
6. **Dueños de temas.** Lo que el ítem explica y otra guía ya tiene como dueña (`DEV:L279`). Por ejemplo, la memoria o el agente explicados en N8 y en N11, o la prueba E2E en N5 y en N12.
7. **Forma:** la de la carta 026 §3. Una unidad o un tema nuevo sin los campos de N10 §5 es P2.

## Forma del informe

Escribís `<ARCHIVO sin .md>.refutacion.md`, junto al documento, de 12.000 caracteres como máximo:
- **Cabecera:** `Tipo` informe · `Fecha` 2026-12-08 · `Autor` refutador <ÍTEM> · `Corrige` — · Secciones leídas. Después, el título y el índice.
- **Hasta 12 hallazgos.** Cada uno con:
  - su id (`H-<ÍTEM>.n`);
  - su nivel P0–P3, según los folios 002 §4 y 011 §4;
  - su clase de ancla, con la cita o el comando y su salida;
  - su impacto;
  - la **dirección** de la corrección, no su redacción.
- Una tabla con las anclas verificadas y su resultado.
- «Lo que revisé y está bien», con tres ítems como máximo.
- La última línea no vacía es `Sigue: aplicación · aplicador <ÍTEM>`.

Tu texto final tiene 3 líneas como máximo: la ruta del informe, los hallazgos por nivel y las anclas abiertas y cuántas sostienen.
