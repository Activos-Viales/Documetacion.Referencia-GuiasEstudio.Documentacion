Método: armador del cierre (carta 037 §3.5), vuelta 0 · Fecha: 2026-12-10 · Scripts sin cambios · RG partió limpio en `3990f2f` · Diff: `diffs/cierre-armador.diff`

## Lo que armó cada script

- **`armar.py`** (rc 0): 27 documentos, 8.186.454 caracteres, 10.289 remisiones; 12 copias (plantillas); 171 revisiones reescritas. Hay 5 remisiones que no resuelven, todas a `u-n13-8`; 0 ambiguas. Se pierde más del 1 % en 61 de 114 capítulos, con una pérdida visible de 0 (D12). Cambian 12 documentos de `Guias/` (+1.071 −146).
- **`laminas_rg.py`** (rc 0): 12 láminas; en todas, el generador reproduce el SVG; «v1 def», «v2 def» y «v1 gen» dan 0. No cambia ningún PNG, SVG ni `.def.json`. Cambian `tools/laminas/LG-03/lg03.py`:L322 y `LG-06/lg06.py`:L331 (ver BLOQUEO 1).
- **`temario.py`** (rc 0): 171.509 caracteres. Hay 6 ids sin destino (U-N13.8, T-N13.4.4 y T-N13.8.1 a 4), V1 da 3 (las 3 de «quien pidió»: L148, L333 y L336) y quedan 6 siglas. Cambian 2 filas (enlaces a T-N2.9.4 y T-N11.3.4).
- **Presentación:** no la corrí, porque ninguna lámina cambió.
- **Preliminar, `armar.sh`** (rc 0): Guía 1 con 287.427 caracteres, Guía 2 con 106.984 y Guía 3 con 94.216. Pasaron 696 enlaces a texto. **`--comprobar`** (rc 0) da la misma salida: rótulos 42/9/9, 0 enlaces rotos, 0 anclas de bitácora, 0 hosts y 0 comentarios; orden y láminas iguales.

## Pruebas

- **`prueba_identidad.py`** (rc 1): compara 26 documentos y no hay **ninguno distinto**; no se perdió texto visible. Quedan 0 «<!-- etapa 6» y 8 marcas Blazor (6 en BR U-N4.1). Da rc 1 porque cuenta 5 archivos «con comentarios», que son las plantillas `02-Pruebas/` (2), `07-…/` (2) y `08-…/Plantillas/pull_request_template.md`. Son instrucciones de la plantilla (`Armado.md`:L41).
- **`comprobar.py`** (rc 1): 5 enlaces rotos (los de `u-n13-8`, D17) y 0 anclas repetidas. V1 da 67 en 5 archivos: Marco 41 (D1), Entorno 20 anclas `GEN:L…` (2 llegan en este armado), «quien pidió» en Agentes 2, SDD 1 y Temario 3 (D11). V2 da 3 en `Guion.md` (D13).

## BLOQUEO y lo que el relevamiento debe medir

1. **Regresión en `RG/tools/laminas/`.** `generador_publico` (`laminas_rg.py`:L101-L113) poda sólo «(…carta|fase|LAM/…)» y «carta NNN». Por eso vuelven a `RG/` «despacho de la 1151, decisión 5» (lg03) y «la nota 1 del verificador de la 1325» (lg06), que en `3990f2f` no estaban. «v1 gen» no los ve, porque `v1patrones` pide «fase NNNN», y `comprobar.py` tampoco. La compuerta deja pasar «despacho de la NNNN» (R2). Queda armado así (vuelta 0).
2. **D19 sin aplicar.** `00-Temario/README.md`:L416 sigue con «la mesa de escritura» y L584 con «inferencia de la mesa»; el V1 de `temario.py` no las cuenta.
3. **`armar.py`**: su docstring (L9 y L14) dice que llama a `laminas_rg.py` y a `temario.py`, pero no los llama; los corrí en orden (la tabla de anclas lee el temario previo, L546).
4. **`prueba_identidad.py`** sale con rc 1 por las plantillas. No las exceptúa.

Sin corridas pendientes ni commit.
