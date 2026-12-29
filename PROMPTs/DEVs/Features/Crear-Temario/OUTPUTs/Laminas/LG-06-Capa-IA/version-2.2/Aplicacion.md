# LG-06 2.0 · Aplicación de la revisión

Aplicador de la carta `EXP2/evidencia/018`, §3, 2026-12-08. Sobre `Revision.md` (H1 a H8). La aplicación de la 1.1 está en `version-1.1/Aplicacion.md`. `TR` = `BR/Guias/06-Capa-IA/Trazado.md`. Todo cambio va en `LG-06.def.json`, salvo H7 (verificador) y el `LEEME.md`.

## Hallazgos

| # | Decisión | Qué se hizo |
| --- | --- | --- |
| H1 | Aplicado | Hoja inferior: «criterio del material · SIN VERIFICAR» (`TR:L133`, `L295`). Caja de Gemini: «SIN VERIFICAR en .NET» (`TR:L284`, `ART:L1188`), y lo mismo en la nota de paquetes. D6 del `LEEME.md` corregida |
| H2 | Aplicado | Remisiones según la tabla de `TR` §4, fila por fila: paso 1, U-N3.5 (secretos); paso 3, U-N4.1 · U-N4.4 · U-N4.7, U-N3.1 junto al alta y «→ paso 4, T-N12.3.1 (streaming)» (`TR:L106`, la (3)); paso 4, U-N1.3 · U-N1.10; paso 7, U-N5.6 (línea B); paso 9, Entorno U-N6.5 (de lectura). Por la misma tabla, también: paso 6, U-N1.5 (caso de uso → T-N12.5.2); paso 8, U-N3.6 (autor → U-N12.7); paso 9, U-N2.1 (repositorio → U-N12.8). Sin explicarlas |
| H3 | Aplicado | Cajas de proveedor: «paquete OllamaSharp», «cliente de OpenAI» y «paquete Anthropic». La nota «Proveedor · modelo · adaptador» suma los nombres completos, con `Microsoft.Extensions.AI.OpenAI` (`ART:L1188`). En la caja no entra sin cortarse letra por letra, por eso va en la nota. Leyenda: LLM01 y LLM06 (dentro de OWASP), DoD n (definición de terminado, `ART:L579`), I0 a I7 (etapas del caso, `ART:L1468`) y chip de contexto (`ART:L1215`) |
| H4 | Aplicado | Marca del ejemplo del paso 4: «la frase, del enunciado común de la guía 4 (T-N11.6.1); el objeto, la salida estructurada de T-N12.3.2 (EJ-N12.25)». D5 lo dice |
| H5 | Aplicado | Paso 8: rama «Inyección (LLM01)» / «Agencia excesiva (LLM06)», con su línea de `ART` T-N12.7.1. Paso 9: «Agregada» / «Modificada por la IA» / «Modificada por otro motivo» (`ART:L1203`), con el pie «cada pieza tocada cae en una». Se eligió la rama de los riesgos en el 8 porque abre el concepto; ficha y ADR siguen en la misma caja, como artefacto doble |
| H6 | Aplicado | Ejemplo del paso 2: «¿Cómo pido viáticos para la inspección?» → anillo 3: orienta y deriva al área que los lleva, sin inventar el trámite. ILUSTRATIVO, sigue `CDF` tabla 3.1 (L802) |
| H7 | Aplicado | Control 1: cada tema con el título de `TR` §2 (sin acentos graves) y una línea de 20 caracteres o más con «· no …»; T-N12.6.2, excepción declarada (`ART:L583`). Mutaciones en una copia fuera de la carpeta: título de T-N12.6.4, línea vacía en T-N12.4.3 y sin negación en T-N12.3.2 dan **rojo**; la excepción, verde |
| H8 | Aplicado | Rótulo y `LEEME.md`: «temario 2.1.1 (§5.6.1, sin cambios en N12 respecto de la 2.1)». `Aplicacion-2-1-1.md` no nombra N12 ni §5.6 (`grep`, 0 resultados). El rótulo de la carta sigue exacto |

Ninguno rechazado.

## Resultado

- `python3 Generadores/lg06.py`: 2400 × 8744 px, 96 cajas, 493 renglones y 98 trazos.
- `verificar_lg06.py`, con los términos privados en `LG06_PRIVADOS`: **verde** en los once controles.
- Render con la regla 5: pantalla 2400 px en 1,8 s; impresión 3600 px (3600 × 13116) en 3,2 s. Sin BLOQUEO.
- Se miró con Read la imagen reducida y los recortes `recortes/apl-01` a `apl-05` (pasos 3 y 4, paso 4, pasos 8 y 9, leyenda y rótulo, ejemplo del paso 2): no hay textos cortados ni encimados, y se lee al 100 %.
- Lo privado: `grep` sin resultados sobre la definición, el SVG, los generadores y el `LEEME.md`.
- `LEEME.md`: archivos, fuentes, molde (filas 4 y 9), verificación, D5, D6, D8, render y la fila 2.0 del aplicador en «Control de cambios».

**Queda para quien pidió:** lo que la revisión dejó como no hallazgo (D1, sin el dibujo de la LD-01) y lo de `TR` §9 (PP-4 puede cambiar el paso 9).
