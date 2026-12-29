# LG-06 2.0 · Revisión de la pizarra

Revisor de la carta `EXP2/evidencia/018`, §3, 2026-12-08. La revisión de la 1.0 está en `version-1.1/Revision.md`. `TR` = `BR/Guias/06-Capa-IA/Trazado.md`.

**Lo que se miró:** el molde (`LC/insumos/mapa-simple-referencia.png`); `LG-06-pantalla.png` (2400 × 8403), entera y en siete franjas de 1300 px al 100 %; `TR` §2, §4, §6 y §9; `ART` §5.6.1 (L1158-L1231) y L1058; `CDF` §3.1 y §7.1.

**El verificador:** verde en los once controles (9 unidades, 32 temas, 88 cajas, 453 renglones y 77 trazos), con los hosts, los productos propios y la base de conocimientos en `LG06_PRIVADOS`. Probé dos mutaciones sobre una copia fuera de la carpeta: renombrar T-N12.6.4 y recortar un texto clave. Las dos dieron **rojo**.

**Lo que pasa:**
- Están los 9 pasos en el orden de `TR` §2, con el nombre, la pregunta, el artefacto monoespaciado, el ejemplo, los 32 temas con su línea «qué es · no es» y las remisiones.
- La vuelta «se realimenta» va de la etapa 7 al paso 2, como en `CDF:L1605`.
- Las cifras tienen fuente: seis piezas, diez estados, trece ADR, `0.40.11`, `qwen3.5:4b`, LLM01 y LLM06, 27 ejemplos (`TR:L137`).
- No hay nada privado, ni en el SVG ni en el `LEEME.md`.
- Todo se lee al 100 %.

**¿Un novato entiende la guía entera?** Sí, en lo esencial. Al bajar, ve que primero se decide si hace falta un modelo, después se diseña la conversación y la consola, se habla con el modelo, se decide qué sabe y qué hace, se prueba, se asegura y se integra. Se traba en las siglas y los nombres de paquete sin explicar (H3).

## Hallazgos

| # | Nivel | Hallazgo | Evidencia | Corrección |
| --- | --- | --- | --- | --- |
| H1 | P2 | Dos cosas que el trazado da por SIN VERIFICAR se muestran como firmes. (a) Gemini por `M.E.AI.OpenAI`: `TR:L284` deja SIN VERIFICAR «el SDK .NET de OpenAI contra el endpoint compatible de Gemini». (b) La hoja inferior de 561 a 991 px: `TR:L133` y `L295` piden ponerla «como criterio del material, SIN VERIFICAR». El umbral, en cambio, sí lleva su nota (D7) | Paso 4, caja Gemini; paso 3, caja «Hoja inferior» | Una marca chica «SIN VERIFICAR» bajo Gemini, y «criterio del material · SIN VERIFICAR» en la hoja inferior. Corregir D6 del `LEEME.md` |
| H2 | P2 | Las remisiones no cubren la tabla de `TR` §4. Faltan: en el paso 1, U-N3.5 (secretos, para T-N12.1.3); en el 3, U-N4.1, U-N4.4 y U-N4.7 (T-N12.9.4 es accesibilidad); en el 4, U-N1.3 y U-N1.10 (la caja dice «la raíz de composición…»); en el 7, U-N5.6 (línea B); en el 9, Entorno U-N6.5 (de lectura). También falta la remisión hacia adelante (3) de `TR:L106`: «redactando (sólo con streaming)» → paso 4, T-N12.3.1 | `TR:L145-L154`; `LG-06.def.json`, bloques `etiquetas` | Sumar las etiquetas, sin explicarlas |
| H3 | P2 | Hay siglas y nombres sin explicar para el novato. `M.E.AI.OpenAI` es una abreviatura que no está en `ART`, que dice `Microsoft.Extensions.AI.OpenAI` (L1188). OllamaSharp y Anthropic no dicen que son paquetes. Quedan además «DoD 5» (paso 6), «I0 a I7» (paso 9), «LLM01 y LLM06» (paso 8) y «chip de contexto» (paso 3) | Pasos 3, 4, 6, 8 y 9; la leyenda | Nombre completo o «paquete:» en las cajas de proveedor. En la leyenda: DoD (las condiciones de terminado del proyecto), I0 a I7 (los incrementos del caso) y LLM01/LLM06 (inyección y agencia excesiva, en OWASP). Si no, reescribir en llano |
| H4 | P3 | El ejemplo del paso 4 se atribuye sólo al enunciado común (T-N11.6.1). Pero el objeto `{ tramo…, severidad: null }` no está en `ART:L1058`: es la salida estructurada de T-N12.3.2, la de EJ-N12.25 | Paso 4, columna derecha; `ART:L1186`, `L1227` | Marca: «la frase, T-N11.6.1; el objeto, ILUSTRATIVO (T-N12.3.2)» |
| H5 | P3 | Los pasos 8 y 9 no abren ninguna rama, y en el molde el concepto se abre (carta 018 §1.4). En el paso 8, la caja junta dos artefactos, la ficha y el ADR | Pasos 8 y 9 | Paso 8: rama «Inyección (LLM01)» / «Agencia excesiva (LLM06)», o «Ficha de riesgo» / «ADR». Paso 9: «agregada» / «modificada por la IA» / «por otro motivo» (`ART` T-N12.8.1) |
| H6 | P3 | El ejemplo del paso 2 cubre el anillo 1, el 2 y el de afuera, pero no el 3 («lo de al lado: orienta y deriva»), que el artefacto dibuja | Paso 2, columna derecha; `CDF` tabla 3.1 | Sumar una pregunta del anillo 3 marcada ILUSTRATIVO, o declarar en el `LEEME.md` por qué falta |
| H7 | P3 | La cobertura del verificador mira sólo los ids. Una definición con los 32 ids y los títulos o las líneas «qué es · no es» vacíos da verde (R2). Hoy la imagen las tiene todas | `verificar_lg06.py`, control 1 | Exigir en cada tema el título de `TR` §2 y una línea no vacía. T-N12.6.2 queda como excepción declarada, porque no tiene negación (`ART:L583`) |
| H8 | P3 | El rótulo y el `LEEME.md` dicen «temario 2.1», y el `ART` en disco está en la 2.1.1 (`ART:L4`) | Rótulo; `LEEME.md`, «Fuentes» | Citar la versión leída, o declarar que se usó la 2.1 |

**Lo que no es hallazgo:** que no esté el dibujo de la LD-01 con el puerto al centro (D1). La carta 018 fija el molde del mapa-simple, y el puerto sigue como artefacto del paso 1. Quien pidió lo ve en la revisión.
