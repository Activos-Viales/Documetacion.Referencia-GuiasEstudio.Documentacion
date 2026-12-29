Método: armador del cierre (carta 037 §3.5), vuelta 2 · 2026-12-10 · Diff: `diffs/cierre-armador.diff`, bloques «Vuelta 2»

## Scripts (cambios)

- `armar.py` `revisiones()`: la carpeta es la ruta que **precede** al hash, contada desde el hash anterior. Con «revisión `h`: `A/`, `B/`» toma las rutas que siguen hasta el «;» y usa la más nueva entre ellas. Un renglón que cubre `EXC_D10` (importado de `verificar/V5_hashes.py`) no se toca (R11/D10). Cambian el docstring y el resumen.
- D14, H-1 (D7 y D22), D19 y D11: ya estaban de la vuelta 1, así que no se repiten.

## Lo que armó cada script

- **`armar.py`** (rc 0): 27 documentos, 12 copias, 0 remisiones sin destino y 0 ambiguas. Cambia 159 revisiones y conserva 6 renglones por D10. Cambian 5 documentos: Clean-1 L229 (EJ-N2.14 `883da15`), L467 (`73a6603` de `Directory.Packages.props`, como en BR); EF-Core L1994, L2733 (`883da15` y `8c59f17`), L3508 y L3914 (EJ-N2.8 `264647b`), L4622 (EJ-N2.16 `aa7a889`), L5319 (`8c59f17`); API L664 (EJ-N3.3 `b2428a1`, EJ-N3.2 `264647b`); Pruebas L6719 (EJ-N1.11 `aa7a889`); Entorno L1031 (`79d501f`/`329bfb0`), L1208 (`329bfb0`), L1979 (`95c5fdd`/`73400dc`), L2557 (`95c5fdd`). Además, Pruebas trae un cambio de BR («trae la revisión» del Chromium).
- **`laminas_rg.py`** (rc 0): 12 láminas, y todos los generadores reproducen el SVG. v1/v2 def y v1 gen dan 0. No cambia ningún archivo de `RG/`, así que la presentación **no** se corrió.
- **`temario.py`** (rc 0): 171.706 caracteres, V1 0, restos 0, 6 reescrituras y 6 ids sin destino (D7, D17). `00-Temario/README.md` sale idéntico, con 0 «mesa de escritura», «inferencia de la mesa» y «quien pidió».
- **Preliminar, `armar.sh`** (rc 0): guía 1 con 287.542 caracteres, guía 2 con 106.984 y guía 3 con 94.216. Las tres salen idénticas byte a byte y pasan 694 enlaces a texto. **`--comprobar`** (rc 0): rótulos 42/9/9, y 0 enlaces rotos, anclas de bitácora, hosts y comentarios. Orden y láminas, iguales.
- **CHANGELOG:** una viñeta en «Antes de la revisión», sobre las revisiones de los ejemplos. El **README** no cambia, porque no describe revisiones.

## Pruebas

- **`prueba_identidad.py`** (rc 1): 26 documentos, 0 distintos (no se pierde texto visible) y 0 «<!-- etapa 6». El rc 1 son los 5 comentarios de las plantillas, como en las vueltas 0 y 1.
- **`comprobar.py`** (rc 1): 0 enlaces rotos y 0 anclas repetidas. V1 da 7: «quien pidió» en Agentes (2) y SDD (1), que D11 exceptúa, y 4 `Dockerfile:L…` en Entorno, de su aplicador. V2 da 3 en `Guion.md` (D13).
- Control propio, sin escribir nada: V5 VERDE (rojo 0, 9 por excepción D10, 0 excepciones sin cita), V4 VERDE (0 rotos) y V1 VERDE.

## BLOQUEO

1. **LG-ENT:** quitar `meta/fuentes` cambia el SVG, porque `lgent.py`:L437 dibuja «Fuentes: el trazado…». Se arregla en `LAM/`, con el rol de láminas.
2. `prueba_identidad.py` todavía no exceptúa las plantillas.

`ART` no se tocó. Sin corridas pendientes ni commit.
