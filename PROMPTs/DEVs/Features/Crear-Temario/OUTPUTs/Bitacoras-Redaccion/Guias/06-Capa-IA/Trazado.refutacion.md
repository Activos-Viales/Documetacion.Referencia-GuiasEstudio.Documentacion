| Campo | Valor |
| --- | --- |
| Tipo | refutación a ciegas |
| Fecha | 2026-12-08 |
| Pieza | G6 · `BR/Guias/06-Capa-IA/Trazado.md` (abreviado `TZ`); carta `EXP2/evidencia/012`, §3.2 |
| Leído | `TZ` entero; `ART` 2.1 §0 (siglas), §2.1, §4.1.1, §4.3.1–§4.3.2, §5.6.1, §6, T-N11.3.3; `PLAN` §4–§5; `PL` §3–§4 |

## Índice
1. Comprobaciones
2. Hallazgos
3. Lo que no se objeta

## 1. Comprobaciones

- **Cobertura** [E1: `grep -o 'U-N12\.[0-9]*\|T-N12\.[0-9]*\.[0-9]*\|EJ-N12\.[0-9I]*'` sobre `ART` y `TZ`, `sort -u`, `comm`]: nada de `ART` falta en `TZ`. Sólo en `TZ`: EJ-N12.3, .4, .6, .7, .10 y .17, que `ART` abrevia («EJ-N12.1, 12.3, 12.4», `ART:L1164`): no son inventados. El índice de `TZ` tiene 32 secciones, una vez cada tema (`TZ:L53-L101`); 9 unidades; 27 ejemplos (18 E, 1 Er, 8 AC), como `ART` §6 (`ART:L1419`, L1422). Alias y retirados, bien tratados (`TZ:L103`).
- **Largo:** 29.804 caracteres (`wc -m`), dentro del rango. Suma de largos y rango 146.000–274.000 recalculados: cierran.
- **Orden:** los prerrequisitos de `ART:L1161-L1169` se respetan; queda una remisión hacia adelante sin declarar (H-8).

## 2. Hallazgos

**H-1 · P1 · La lámina no se lee con sus preguntas.** Ancla: `TZ:L173-L208` frente a la carta 012 L71-L75 y `PLAN:L295` («como lo hace mapa-simple.bmp»). De las diez preguntas, sólo la 1, la 6 y la 7 están como texto en los 19 elementos; faltan los artefactos «mapa conversacional», «tabla de estados», «batería firmada», «ficha de riesgo» y toda la pregunta 10 (tabla de delta, U-N12.8): la integración no aparece en el dibujo. **Impacto:** quien pidió aprueba una lámina que no recorre la guía; la fase 1139 la dibuja así. **Dirección:** que los elementos sean las diez preguntas con su artefacto (fundir 3+8, 11+12, 17+18 para no pasar de 20) y que el boceto las ordene como recorrido, con U-N12.8 al cierre.

**H-2 · P2 · El orden de escritura contradice sus propias dependencias.** Ancla: `TZ:L271-L273` frente a `TZ:L129` y L163. T-N12.7.1 va en la tanda 1, pero su ficha es EJ-N12.24 y presenta `Plantilla-Ficha-De-Riesgo.md`, que la tanda 3 hace esperar a EJ-N12.22; T-N12.7.2 (tanda 1) cita el aviso del `README.md` de EJ-N12.25 (tanda 2); EJ-N12.23 mide «×3 por proveedor» (`TZ:L292`) con el adaptador de EJ-N12.25, en la misma tanda. **Impacto:** la etapa 2 escribe secciones sobre ejemplos que no existen. **Dirección:** T-N12.7.1 a la tanda 3 con EJ-N12.24; T-N12.7.2 detrás de EJ-N12.25; la corrida con modelo de EJ-N12.23 detrás de EJ-N12.25 (la parte sin modelo puede quedar en la 2).

**H-3 · P2 · Remisiones a la guía 1 que no cierran.** Ancla: `TZ:L140` usa U-N1.10 (`Program.cs`), pero no está en «qué hay que saber antes» (`TZ:L34`) ni en «escrito antes» (`TZ:L266`). `PLAN:L228-L229` pone a la guía 6 como usuaria de EF Core (N2, U-N2.7) y de controladores y DTO (AJ-8, U-N3.1); `TZ` §4 no los toma ni dice que no los usa. **Impacto:** V-COO encuentra cruces no recíprocos; T-N12.3.4 («la raíz de composición es el único archivo que nombra los adaptadores», `ART:L1185`) se escribe sin su prerrequisito. **Dirección:** sumar U-N1.10 a §1 y §8; para U-N2.7 y U-N3.1, remisión de una línea o descarte con motivo.

**H-4 · P2 · Afirmaciones con fuente sólo privada sin ancla pública definida.** Ancla: `TZ:L124` da como ancla pública el `SALIDA.md` de EJ-N12.26, pero EJ-N12.26 captura a 1280 y 390 px (`ART:L1224`) y T-N12.9.3 afirma una hoja inferior entre 561 y 991 px (`ART:L1204`, de `KAI-Chat`): esa franja no queda demostrada. El umbral de T-N12.6.3, «≥ 90 %» (`ART:L1194`), sólo cita `KAI-Verif`; `TZ:L128` no dice qué lo ancla en la guía. **Impacto:** viola la regla de `PLAN:L366` (ejemplo propio, fuente oficial, o criterio sin cita y SIN VERIFICAR) desde la etapa 0. **Dirección:** en §3, una columna o nota «ancla pública» por tema con fuente privada; para la hoja inferior, un tercer ancho en EJ-N12.26 (errata al expediente 0002 si cambia `ART`) o «criterio del material, SIN VERIFICAR»; el umbral, anclado en el `SALIDA.md` de EJ-N12.23 o como criterio del material.

**H-5 · P2 · El hallazgo 2 del trazado se resuelve agregando contenido a un tema fijo.** Ancla: `TZ:L287` propone una línea sobre cómo expone MCP una aplicación .NET en T-N12.5.2; `ART:L1190` fija ese tema sin MCP, y `ART:L1171` asigna MCP a U-N11.2 y T-N11.3.3, mientras `ART:L1048` dice que «es de N12». **Impacto:** es una contradicción de dueños de `ART` (P1 por `PLAN:L215` si queda en las dos guías) y la 2.1 es fija: lo agregado en el trazado no está en `ART`. **Dirección:** errata al expediente 0002 ahora, con la elección de un dueño; hasta entonces T-N12.5.2 queda como en `ART`.

**H-6 · P2 · EJ-N12.I sin base ni lugar coherente con el Plan.** Ancla: `TZ:L130` lo pone en `Ejemplos/06-Capa-IA/`, como `ART:L1422`, pero `PLAN:L355` lleva las integraciones a `Integracion/` y `PLAN:L378` enlaza estados de ID-1 «sin copias». `TZ` no dice desde qué etiqueta de ID-1 parte ni si copia la aplicación. **Impacto:** la etapa 2 puede duplicar la aplicación de la guía 1. **Dirección:** fijar la base (etiqueta de ID-1) y cómo se suma sin copiar; dejar la tensión `ART`/`PLAN` para V-COO en §9.

**H-7 · P3 · EJ-N12.10 en la apertura del capítulo.** Ancla: `TZ:L127`; `PL` §4 (L85-L98) no tiene bloque para fichas de ejemplo, y «workflow frente a agente» es de U-N11.2 (`ART:L1171`). **Impacto:** riesgo de explicar en la 6 lo que es de la 4. **Dirección:** ficha en la parte 4 de T-N12.5.2, con una línea que remita a U-N11.2.

**H-8 · P3 · Tercera remisión hacia adelante no declarada.** Ancla: `TZ:L105` declara dos; T-N12.9.2 enseña el estado «redactando (sólo con streaming)» y T-N12.9.1 el rótulo «Redactado con IA» (`ART:L1202-L1203`) antes de U-N12.3, donde se ve el streaming (`ART:L1182`). **Dirección:** declararla, como las otras dos.

**H-9 · P3 · Lo que el novato no entiende del índice.** Ancla: `TZ:L53-L101`, L290. El capítulo U-N12.9 aparece entre el 2 y el 3, y U-N12.5 empieza en T-N12.5.2, sin explicación para el lector (la nota de `TZ:L103` es para quien escribe); «Pares a ciegas y juez», «Contexto fijo y prefijo» y «Anillos de competencia» no los marcó V-NOV; T-N12.1.2 y T-N12.3.1 se titulan los dos con `IChatClient`. **Dirección:** en el índice del lector, la pregunta identificadora de `ART` debajo de cada sección, y una línea de lectura sobre la numeración.

**H-10 · P3 · Hermanas de la lámina no pedidas por el Plan.** Ancla: `TZ:L187` suma la LG-01 y la LG-04; `PLAN:L300` y la carta 012 L74 dicen sólo «la 6 a partir de la LD-01». **Impacto:** V-COO compara lo que se piden las hermanas; sin el pedido recíproco en G1 y G4, el cruce no cierra. **Dirección:** dejarlo como propuesta explícita para V-COO en §9, o limitarse a la LD-01.

## 3. Lo que no se objeta

Lo privado: el texto para la guía (títulos, lámina, frontmatter) no nombra hosts, conocimientos ni PushDispatch; los `KAI-…` y `V2` quedan en la columna de fuentes de quien escribe. Las plantillas nuevas (`TZ` §5) están declaradas como propuesta para quien pidió. El frontmatter tiene todos los campos de `PL` §3.

Sigue: aplicación · aplicador G6
