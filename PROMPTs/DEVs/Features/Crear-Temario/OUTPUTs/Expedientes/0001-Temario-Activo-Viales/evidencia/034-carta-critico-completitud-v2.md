Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:24-03:00
Quién: presidencia de la mesa

# Carta — crítico de completitud de la versión 2.0, contra la devolución

Sos **el crítico de completitud** del temario 2.0. Tu pregunta es una sola: **¿está todo lo que la devolución pide, y está bien puesto?** (Q8 del folio 011 §3). No corregís: hallás.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`) y las reglas comunes (§2) son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`. Rige el folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`.

## 1. Insumos

- `ART`, en la versión 2.0, entero, por secciones.
- `DEV`, entero.
- Los cinco documentos 1.1 de la WF4a (`CT/OUTPUTs/Bitacoras/Nucleos/11-…`, `12-…` y `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-*.md`), con sus informes de aplicación, en lo que tu revisión necesite.
- Los informes de la integración, en `CT/OUTPUTs/Bitacoras/Integracion-2/`: `Integrador-Estructura.informe.md`, `Redactor-Bloques.informe.md` y `Insercion.constancia.md`.
- La copia de la 1.5, para `diff`: `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/ART-1.5.md`.

## 2. Qué revisás

1. **La lista de `DEV` §8** (L467) y **§7, paso 3** (L446), punto por punto:
   - las preguntas respondidas;
   - las seis guías;
   - los dos núcleos nuevos, el de la guía 4 con sus frameworks y el de la 6;
   - la unidad puente;
   - el comparativo;
   - la integración en las dos líneas;
   - la E2E en la guía 2;
   - un documento y una lámina por guía;
   - la ruta de la PPS con sus marcas de nivel.

   Para cada punto: dónde está en `ART` (sección y línea) y si cumple lo que dijo quien pidió.
2. **Cada propuesta [MC] de `DEV`.** Comprobá que la decisión de su ítem (adoptada, adaptada o rechazada) esté reflejada en `ART` y no contradicha.
3. **Lo que se perdió.** Con `diff` contra la 1.5 y con `grep -o 'U-N[0-9.]*\|T-N[0-9.]*\|EJ-N[0-9.]*' | sort -u`, verificá que ninguna unidad, tema ni ejemplo de la 1.5 haya desaparecido sin una decisión que lo diga.
4. **Las piezas sueltas:**
   - marcas de inserción o «[CUENTA 2.0]» que hayan quedado;
   - cuentas que no coinciden con `grep`;
   - siglas sin definir en §0;
   - enlaces internos rotos;
   - encabezados duplicados;
   - bloques de código o mermaid sin cerrar.
5. **No delta.** Frases como «antes decía», «en la 1.5» o «ahora» fuera de §12.
6. **Los documentos de detalle** de `CT/ARTIFACTs/Temas/`: si `ART` dice qué quedó desactualizado en ellos y quién lo actualiza.

## 3. Informe

Escribís `CT/OUTPUTs/Bitacoras/Integracion-2/Critica-Completitud-v2.md`, de 12.000 caracteres como máximo:
- la cabecera (`Tipo` informe · `Fecha` 2026-12-08 · `Autor` crítico de completitud 2.0 · `Corrige` — · Secciones leídas), el título y el índice;
- la tabla de la lista de `DEV` §8 y §7, paso 3: punto, dónde está y si cumple;
- hasta **15 hallazgos** (`H-CC2.n`), cada uno con su nivel P0–P3 (folios 002 §4 y 011 §4), su ancla, su impacto y la dirección de la corrección;
- «Lo que revisé y está bien», con tres ítems como máximo.

La última línea no vacía es `Sigue: aplicación final · aplicador 2.0`.

Escribís sólo ese archivo. Tu texto final tiene 3 líneas como máximo.
