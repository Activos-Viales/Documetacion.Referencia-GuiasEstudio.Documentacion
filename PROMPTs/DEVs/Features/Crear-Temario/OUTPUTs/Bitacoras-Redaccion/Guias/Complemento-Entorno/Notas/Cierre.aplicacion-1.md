Método: aplicador de la pieza, cierre de la cohesión, vuelta 1 (carta 037 §3.3; D1-D31) · 2026-12-10 · Copias: `Notas/antes-cierre/` (U-N6.1, 6.2, 6.3, 6.5) · Diff: `Notas/diffs/cierre-aplicador.diff`

# Cierre, vuelta 1: Complemento-Entorno

| Hallazgo (renglones de `antes-cierre/`) | Resultado |
| --- | --- |
| V1, 16 `GEN:L…` en 13 renglones (R2) | Aplicado: `(`GEN:Lnnnn`)` pasa a `<!-- etapa 6: GEN:Lnnnn -->`, en prosa, fuera de bloques. U-N6.2 L48, L193, L388; U-N6.3 L35, L128, L134 ×2, L317, L323 ×2, L351, L420, L426 ×2, L469, L479. Queda 0 `(`GEN:L` a la vista |
| D9, pistas U-N6.1 a U-N6.3 | Aplicado: una `*Pista:*` por pregunta, con la forma de U-N6.4 a 6.6 (parte, bloque, fila). 16 + 17 + 13 = 46 |
| D27, U-N6.2 L642 | Aplicado: «§5, etapa 0 (2026-12-09)» pasa a «§8, etapa 0 (2026-12-10; la etapa 0 de §5 da lo mismo)». Las dos dan Engine 29.10.1 y Compose v5.8.1 (`EJ-N6.6/SALIDA.md` L70-L72 y L517-L519) |
| D27, U-N6.5 L23 | Aplicado, según `SALIDA-I5.md`:L3: 96 de 96, las 309 pruebas en verde, el informe sale con 1 por HC-7.3 sin caso y HC-8.3, HC-9.1 y RNF-M.1 parciales (D23) |
| D10, `95c5fdd` (U-N6.4:L24, U-N6.5:L27) | Sin cambio: difieren de `HEAD` (`git diff --stat 95c5fdd HEAD`: los Dockerfiles y `.dockerignore` de EJ-N6.10; `compose.yaml`, `.env.example`, `db/` y `README.md` de ID-1). Ver excepciones |
| Corridas-Pendientes «hecho, 1398»: ENT-C1 | Ya alineado: U-N6.2 usa `RN99990040`/`Pavimentada` (L269, L277, L464) y remite a §8 (L279, L311, L451, L484) |
| ENT-C2 | Ya alineado: el `ci.yml` de U-N6.6 (L395-L405) es igual al de `RG/` (sin `paths` en `pull_request`) |
| D28-D30 | No son de esta pieza |
| `Cierre.vis.md`, «No abiertas» | Nada que aplicar: la sección dice «Ninguna» |
| R6 | `grep 'quien pidió\|del PO'` en U-* y 00-*: 0 |

## Porcentaje por capítulo (contra `antes-cierre/`, difflib por carácter)

| Capítulo | Base | Fuera de exclusiones (R2) | D9 | D27 |
| --- | --- | --- | --- | --- |
| U-N6.1 | 49.688 | 0,00 % | 2,87 % | — |
| U-N6.2 | 51.571 | 0,10 % | 2,52 % | 0,06 % |
| U-N6.3 | 41.461 | 0,53 % | 2,62 % | — |
| U-N6.5 | 107.949 | 0,00 % | — | 0,13 % |

Ninguno pasa el 2 % fuera de lo exceptuado. U-N6.4, U-N6.6 y 00-Frontmatter: sin cambios.

## Excepciones de V5

| Archivo | Línea | Cita | Por qué |
| --- | --- | --- | --- |
| U-N6.4.md | 24 | «se transcriben como están en la revisión `95c5fdd`» (EJ-N6.10) | R11/D10: `api/` y `panel/` `Dockerfile` y `.dockerignore` cambiaron en `73400dc` (`PREFIJO`) |
| U-N6.5.md | 27 | «en la revisión `95c5fdd`» (ID-1) | R11/D10: la carpeta de ID-1 cambió (91 archivos hasta `HEAD`); el capítulo transcribe esa revisión |
| U-N6.2.md | 311, 484 | «revisión `329bfb0`» (EJ-N6.6) | Fecha la corrida del 2026-12-09; EJ-N6.6 cambió en la 1398 (§8), que se cita aparte |

Sin corridas nuevas: no se sumó ninguna fila a `Corridas-Pendientes.md`. Sin commit.
