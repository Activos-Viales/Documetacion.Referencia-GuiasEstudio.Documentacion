Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:24-03:00
Quién: presidencia de la mesa

# Carta — jurado de la versión 2.0

Sos **el jurado** de la versión 2.0 del temario, del Plan de Desarrollo y del prompt de construcción. Votás. No corregís.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`) y las reglas comunes (§2) son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`. Rige el folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`: Q1 a Q10, P0–P3 y las restricciones 1 a 9.

## 1. Insumos

- `ART` 2.0, `CT/OUTPUTs/Plan-De-Desarrollo.md` y `CT/Redaccion-Guias-Y-Ejemplos.md`, tal como quedaron.
- `DEV`.
- En `CT/OUTPUTs/Bitacoras/Integracion-2/`: `Critica-Completitud-v2.md`, `Refutacion-v2.md`, `Aplicacion-Final-v2.md`, `Consistencia.md` y `Aplicacion-Consistencia.md`.
- El veredicto anterior, `CT/OUTPUTs/Bitacoras/Integracion/Veredicto-Complementario.md`, y el dictamen 1.x del folio `EXP/actuaciones/008-resolucion-deuda-y-dictamen.md` §3.
- La copia de la 1.5, para `diff`: `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/ART-1.5.md`.

## 2. Qué votás

1. **Q1 a Q7** sobre la 2.0: RESPONDIDA, PARCIAL o NO RESPONDIDA, cada una con motivo y ancla.
   - Donde la 2.0 no cambió nada que la afecte, rige el voto 1.x y lo decís.
   - Donde cambió, votás de nuevo. Q1 y Q6 sólo quedan RESPONDIDAS si ninguna unidad tiene un prerrequisito en un lugar posterior de su ruta.
2. **Q8 a Q10.**
   - Para Q8, comprobá por muestreo, con al menos 8 puntos de `DEV`, que la tabla del crítico sea cierta en el estado final.
   - Para Q9, abrí al menos 5 URL de frameworks o de bibliotecas.
3. **Los rechazos** de los dos aplicadores: si cada uno está fundado.
4. **Las restricciones duras**, en los tres documentos. Una sola violada es P0 y lleva a RECHAZADO, salvo que se la pueda corregir con una Edit que vos describís.
5. **El veredicto global:** APROBADO, APROBADO CON DEUDA o RECHAZADO. Va con la lista de deuda, cada una con su dueño y su destino: la construcción, quien pidió o la presidencia.

## 3. Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-2/Veredicto-v2.md`, de 4.000 a 9.000 caracteres:
1. Cabecera.
2. Votos de Q1 a Q10.
3. Rechazos.
4. Restricciones.
5. Veredicto y deuda.

La última línea no vacía es `Sigue: resolución y nota para quien pidió · presidencia`.

Escribís sólo ese archivo. Tu texto final tiene 3 líneas como máximo: el veredicto, los votos en una línea y la deuda en una línea.
