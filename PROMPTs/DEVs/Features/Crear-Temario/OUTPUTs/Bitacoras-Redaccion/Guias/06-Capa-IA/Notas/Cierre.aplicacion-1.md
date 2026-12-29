Método: aplicador de la pieza 06-Capa-IA, cierre de la cohesión (carta 037 §3.3), vuelta 1 · 2026-12-10 · Copia previa: `Notas/antes-cierre/U-N12.9.md` · Diff: `Notas/diffs/cierre-aplicador.diff`

# Cierre, vuelta 1: lo aplicado

| Hallazgo | Capítulo | Qué | Motivo |
| --- | --- | --- | --- |
| V5 L4511 | U-N12.9:L1864 | APLICADO: `e22d41d` → `00047e9` | R11/D10: `git show` de `…/EJ-N4.20.Componentes/wwwroot/componentes.css` da igual (`cmp`) en las dos |
| V5 L2680 | U-N12.9:L33 | Queda (excepción) | Distinta: ver abajo. D27 no da texto para la guía 6 |
| V5 L5468 | U-N12.9:L2821 | Queda (excepción) | Distinta: ver abajo |
| V5 L11844 | U-N12.8:L269 | Queda (excepción) | Distinta: ver abajo |
| D25 | U-N12.9:L32 | APLICADO: «compilación sin avisos» → 0 errores y 2 `NU1903` (`Microsoft.Extensions.Validation` 10.0.13, GHSA-rqwp-67g9-2w53, proyecto de pruebas) y que la guía no cambia la versión fijada | `SALIDA.md` de EJ-N12.26, paso A2 y L84-L99 |
| D27-D30 | — | Nada para la guía 6 | D27 nombra guías 1, 2, 5 y Entorno; `grep -n -i 'sin avisos\|0 avisos\|NU1903'` en `06-Capa-IA/*.md`: sólo L32 de U-N12.9 |
| «hecho, 1398» | — | Ninguna fila | Las de G6 dicen «retrabajo del motor» o «1397» |
| «No abiertas» | — | Ninguna | `Cierre.vis.md`: «Ninguna» |
| R2, R6 | — | Sin casos | V1 da 0 para la pieza (`Cierre.relevamiento.md` §4) |

Corridas: ninguna nueva. Sin commit.

## Excepciones de V5

Comprobado en RG con `git diff --stat` y `cmp <(git show <rev>:<ruta>) …` contra la última de la carpeta.
- **`Guias/06-Capa-IA/Capa-IA.md`:L2680 (U-N12.9:L33)**, «está copiado de EJ-N4.20 en el commit `e22d41d`». Dice de dónde salió la copia. EJ-N12.26 no existía en `e22d41d`; citar `bb0be81` falsearía el origen. La carpeta EJ-N4.20 difiere de `00047e9` (`SALIDA.md`, +379); su `src/` es igual.
- **`Capa-IA.md`:L5468 (U-N12.9:L2821)**, «`Ejemplos/01-Clean/EJ-N4.20-ABM-Tramos/`, en el commit `e22d41d`». La ruta es la carpeta, y difiere de `00047e9` por `SALIDA.md`.
- **`Capa-IA.md`:L11844 (U-N12.8:L269)**, «frente al de EJ-N6.10 en `95c5fdd`». `EJ-N6.10/api/Dockerfile` difiere de `fa24733` (suma `ARG PREFIJO`, L10), y el `diff` que copia el capítulo sale de `95c5fdd`. EJ-N12.I no existía en `95c5fdd`.

## Porcentajes (caracteres, contra `antes-cierre/`)

- U-N12.9: 0,004 % por D10 (7 de 186.500). Aparte, D25: 0,111 % (207). Total 0,117 %.
- U-N12.8, U-N12.1 a U-N12.7, 00-*: 0 %, sin tocar.

## Fuera de la consigna (no aplicado)

U-N12.9:L33 dice «las corridas del 2026-12-09». La `SALIDA.md` fecha la A el 2026-12-10, porque la 1397 la volvió a correr (G6-5). Ninguna decisión se lo da a esta pieza: va a la presidencia.
