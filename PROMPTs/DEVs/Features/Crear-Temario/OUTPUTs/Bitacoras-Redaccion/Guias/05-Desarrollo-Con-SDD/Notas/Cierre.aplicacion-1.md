Método: aplicador de la pieza 05 en el cierre de la cohesión (carta 037 §3.3; D1 a D31), vuelta 1 · 2026-12-10 · Diff: `Notas/diffs/cierre-aplicador.diff` · Copia: `Notas/antes-cierre/U-N8.0.md`

# Cierre: aplicación en la guía 5

## Lista y qué se hizo

| Hallazgo | Estado | Motivo |
| --- | --- | --- |
| Relevamiento (`Cierre.relevamiento.md` §4; `V*.json`) | Sin filas | 05 tiene 0 rojos. Lo que V1 ve en la carpeta es de otros: `LG-05.def.json` (anclas, D14, armador) y `Desarrollo-Con-SDD.md`:L1527, FR-015, del dominio (D11, exceptuado) |
| D27, U-N8.0 L175 | Aplicado | «el prompt estructurado suelto, T-N11.3.4, A CONSTRUIR» pasa a «[T-N11.3.4](#t-n11-3-4)<!-- etapa 6 -->, prompt estructurado», con la misma forma que T-N11.3.1 en la celda. El ancla existe: `04-Agentes/U-N11.3.md`:L715-L716, «T-N11.3.4 El prompt estructurado» (título de D22) |
| D28 a D30 | No aplica | Ninguna nombra la guía 5 (son ejemplos, glosario y guía 7) |
| Filas «hecho, 1398» de `Corridas-Pendientes.md` | Ninguna | `grep -n 'U-N8\|EJ-N8'` da L30 a L32, y ninguna dice «hecho, 1398»: piden un modelo o las toma la 1165 |
| Resto de `Corridas-1398.revision.md` | No aplica | D31. De la guía 5 sólo nombra U-N8.0 L175 (L66), que es D27 |
| Fuentes «No abiertas» (`Cierre.vis.md`) | Ninguna | La sección dice «Ninguna»: no hay cita que pase a SIN VERIFICAR por este motivo |

No hubo corridas: no se sumó ninguna fila «pendiente, 1399».

## Porcentaje por capítulo (caracteres, `difflib` contra `antes-cierre/`)

| Capítulo | Fuera de D3…D30 | D27 (aparte) |
| --- | --- | --- |
| U-N8.0 | 0 % | 0,107 % (70 de 65.512) |
| U-N8.1 a U-N8.4, 00-Frontmatter, Plantillas | 0 % (sin tocar, sin copia) | — |

Ninguno pasa el 2 %.

## Excepciones de V5

Ninguna. La edición no toca revisiones, y V5 no da rojos en la guía 5. Las 12 citas de la carpeta (Spec Kit `37ab63b` y `5b9138e`; `Desarrollo-Con-SDD.md` L218 a L2764 y las tres plantillas, L5) están en `externas_sin_verificar` de `V5.json`, no en `rojos`: no se cambian por R11.

## R2 y R6

- R2: la única ancla nueva es el comentario `<!-- etapa 6 -->` de la celda, igual que sus vecinas, y el armado lo quita de `RG/`.
- R6: no se tocó ningún «quien pidió». El de L1527 es del dominio (FR-015).

Sin commit ni push. No se tocaron `RG/`, `ART` ni los archivos protegidos.
