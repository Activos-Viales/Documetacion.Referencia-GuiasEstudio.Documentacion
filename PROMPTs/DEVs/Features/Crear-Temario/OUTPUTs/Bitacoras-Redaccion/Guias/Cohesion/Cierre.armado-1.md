Método: armador del cierre (carta 037 §3.5), vuelta 1 · 2026-12-10 · Diff: `diffs/cierre-armador.diff`, bloque «Vuelta 1» (scripts, `RG/` y `Preliminar/`)

## Scripts (cambios)

- `armar.py`: H-1 entra en `traces` (D7, D22). Docstring: no llama a los otros dos.
- `laminas_rg.py`: poda todo «fuentes» y «fuente_de_contenido» (D14) y exige el mismo SVG.
- `temario.py`: «quien hizo el pedido» (D11). La mesa (D19) toma el texto de la guía (Capa-IA L8; SDD-En-Equipo L547). Quita los restos (`L…` sin sigla, «(, », «,;», «de :», «`REF` 5») y lo de la cohesión en T-N2.9.4 y T-N11.3.4.

## Lo que armó cada script

- **`armar.py`** (rc 0): 27 documentos, 8.187.508 caracteres, 10.282 remisiones, 0 sin destino y 0 ambiguas. 171 revisiones. Pierden más del 1 % 62 capítulos, con 0 de texto visible (D12). H-1 queda en `traces` del índice y de la parte 4. Cambian 15 archivos.
- **`laminas_rg.py`** (rc 0): 12 láminas. Todos los generadores reproducen el SVG, y v1/v2 de la definición y v1 del generador dan 0. Poda «fuentes» en LG-01 (1), LG-03 (1), LG-05E (85), LG-06, LG-07 y LG-MAP (1 cada una). Llegan los SVG y PNG nuevos de LG-01, 04, 06, 08, ENT y MAP (30 archivos).
- **`temario.py`** (rc 0): 171.706 caracteres. V1 0, restos 0, 6 reescrituras y 96 renglones cambiados. 6 ids sin destino: U-N13.8, T-N13.4.4 y T-N13.8.1 a 4 (D7, D17).
- **Presentación:** `presentacion_1163.py` da 0 cambios (idempotente). `recortes.py` rehízo los recortes 09, 15, 19, 23 y 24 (todos ok) y salieron idénticos byte a byte.
- **Preliminar, `armar.sh`** (rc 0): guía 1 con 287.542 caracteres (cambió su fuente), guía 2 con 106.984 y guía 3 con 94.216. 694 enlaces pasan a texto. **`--comprobar`** (rc 0) da la misma salida: rótulos 42/9/9, y 0 enlaces rotos, anclas de bitácora, hosts y comentarios.
- **CHANGELOG:** entrada «Antes de la revisión» (`#cl-0-1-0-revision`). Se corrigen «Lo que no entra» y la línea de I5. **README** §8: T-N13.4.4 y U-N13.8. Enlaces 46/101 sin rotos; V1 y V2 dan 0.

## Pruebas

- **`prueba_identidad.py`** (rc 1): 26 documentos, 0 distintos y 0 «<!-- etapa 6». El rc 1 son los 5 comentarios de las plantillas, como en la vuelta 0.
- **`comprobar.py`** (rc 1): 0 enlaces rotos y 0 anclas repetidas. V1 da 7: «quien pidió» del dominio en `Agentes.md` (2) y `Desarrollo-Con-SDD.md` (1), que D11 exceptúa, y 4 `Dockerfile:L…` en Entorno (L1768, L1769, L2266 y L2361), del aplicador de Entorno o del verificador. V2 da 3 en `Guion.md` (D13). 00-Temario y Marco dan 0.

## BLOQUEO

1. **LG-ENT:** quitar `meta/fuentes` cambia el SVG, porque el generador lo dibuja (`lgent.py`:L436): «Fuentes: el trazado del complemento de entorno (§1 a §6) y el temario 2.1.1, §5.8.1». El campo queda y la lámina sigue nombrando el trazado. Se arregla en `LAM/` (generador o definición), con el rol de láminas.
2. `prueba_identidad.py` todavía no exceptúa las plantillas.

`ART` no se tocó. Sin corridas pendientes ni commit.
