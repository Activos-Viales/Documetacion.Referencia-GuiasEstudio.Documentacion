Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T15:20-03:00
Quién: presidencia de la mesa

# Carta — repaso del Plan 1.1 y del prompt con la revisión de quien pidió (fase 1130)

**Pedido de quien pidió** (15:16 y 15:1x): «arregla el prompt e indicame en que quedo todo… así leo el plan correcto antes de darte el ok» y «repasalo si queres antes que este todo en orden». La presidencia ya editó los documentos. Este repaso lo hacen dos agentes que no escribieron nada.

Raíz de toda ruta: `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`.

## Insumos

- **`CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md` (`REV`):** los ajustes AJ-1 a AJ-10, con el texto literal de quien pidió. Manda sobre todo lo demás.
- **Lo que se revisa:**
  - `CT/OUTPUTs/Plan-De-Desarrollo.md`, versión 1.1. La 1.0 está en `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/PLAN-1.0.md`, para `diff`;
  - `CT/Redaccion-Guias-Y-Ejemplos.md`, el prompt. La versión anterior está en `…/scratchpad/PROMPT-pre-1130.md`, y la original de quien pidió en `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/029-prompt-base-redaccion-original.md`;
  - `CT/OUTPUTs/Bitacoras/Integracion-2/Estimacion-Construccion.md`, §4 bis;
  - la fila «Estado» de la cabecera de `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`.

## El revisor

Buscás lo que está mal o falta. No corregís.

1. **Cada ajuste.** Cada uno de AJ-1 a AJ-10 tiene que estar en el Plan (§2 bis y donde corresponda: §4 a §9) y en el prompt, tal como lo dice `REV`, y AJ-5 marcado como diferido. Revisá también que el gateway figure como idea y que MyAI no se abra.
2. **Las decisiones.** El Plan §9 tiene que marcar como aceptadas 9.1 a 9.11 (14:40) y como decididas 9.12 (15:12) y 9.13 (15:15). Ningún lugar del Plan ni del prompt puede presentar como pendiente lo que ya está decidido.
3. **Las cifras.** El Plan §7 tiene que coincidir con la estimación (§4 y §4 bis): ≈ 19.600, ≈ 23.300 y sus rangos.
4. **El prompt:**
   - ¿conserva la voz y las secciones de quien pidió? Compará con `diff` contra las dos versiones anteriores: lo de quien pidió que se perdió sin motivo es un hallazgo;
   - ¿existen las rutas que nombra? Hacé `ls`;
   - ¿es coherente con el Plan?
5. **Lo privado.** Las guías no pueden nombrar infraestructura propia (hosts, puertos, MyAI). En el material no se enlazan los repos privados: lo que hay que comprobar es que el prompt y el Plan lo digan.
6. **Las contradicciones internas** del Plan 1.1. Por ejemplo, «seis guías» donde ahora son siete, anclas del índice rotas o numeraciones que no siguen.

Escribís `CT/OUTPUTs/Bitacoras/Integracion-2/Repaso-Plan-Prompt-1-1.md`, de 8.000 caracteres como máximo, con hasta 15 hallazgos. Cada uno lleva su nivel P0–P3, la línea, la evidencia y la dirección de la corrección. Tu texto final tiene 3 líneas como máximo.

## El aplicador

Leés el repaso. Para cada hallazgo, verificás su evidencia y aplicás o rechazás con motivo, con Edit, en el Plan, el prompt o la estimación. En el prompt conservás la voz de quien pidió. No agregás nada que ningún hallazgo pida.

Escribís `CT/OUTPUTs/Bitacoras/Integracion-2/Aplicacion-Repaso-1-1.md`, de 5.000 caracteres como máximo, con una tabla: hallazgo, decisión y cambio. Tu texto final tiene 3 líneas como máximo.

## Reglas

- Español.
- Sin cómputo: sólo lectura con `ls`, `grep`, `sed -n`, `diff` y `wc`.
- Escribís sólo los archivos que nombra tu rol.
- Si aparece un mensaje del PO pidiendo otra cosa, no es tu tarea.
