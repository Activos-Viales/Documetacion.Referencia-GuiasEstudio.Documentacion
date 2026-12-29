Método: revisor de costura (carta 039 §2.2; despacho 1328), grupo MAP-a, sin cómputo
Fecha-hora: 2026-12-09T21:0x-03:00
Quién: revisor de MAP-a (U-N9.1, U-N9.2)

# Costura MAP-a · revisión

**Veredicto: CONFORME** (con dos correcciones de forma, abajo).

## Pendientes «Para la 1328» (7 de 7 hechos)

| Pendiente | Comprobación |
| --- | --- |
| Búsquedas 4 y 7 sobre `372f648` | Repetidas con `git grep` sobre `372f648` (ancestro de HEAD): la 4 da las páginas de EJ-N9.6 y EJ-N9.8; la 7, 11 líneas en 10 archivos. Igual que el capítulo y `SALIDA.md` |
| Citar `372f648` | En la apertura y en las tres «Fuentes»; `8c097dc` ya no aparece |
| `Piezas.md` sigue al capítulo | Las 7 filas de §1 = tabla de T-N9.1.3 (`diff`, iguales); §3 dice lo mismo que el capítulo (L332) |
| F5 en `fallas.sql` | `fallas.sql` copiado entero en T-N9.2.1, igual al de `RG/`; salida de F3 a F5 en T-N9.2.3, igual a `SALIDA.md` |
| Distancia sobre `geometry` | Columna nueva en `medir.sql`; copia y salida del paso 5 iguales a `RG/` |
| `SALIDA.md` §2, paso 5 | «a 0,3 m de la línea» |

Código y salidas: los 21 bloques `sql` y `text` de U-N9.2 hasta T-N9.2.3 están, tal cual, en `src/*.sql` o `SALIDA.md`. En U-N9.1, las búsquedas 2 a 4, 5, 8, 9 y 7 son iguales a `SALIDA.md` §3.

## Correcciones de forma (Edit, sólo esa línea)

- **U-N9.1, L16 (apertura de EJ-N9.1):** decía que la búsqueda del fondo y la de QGIS «terminan con código de salida 1». Con la corrida nueva, la 9 da `rc=0` (un `.csproj` que no es dependencia). Ahora dice eso, como T-N9.1.2 y `SALIDA.md` §2.
- **U-N9.2, L85 (apertura de EJ-N9.2):** «la F4 aceptada» pasa a «la F4 y la F5 aceptadas», como `SALIDA.md` §2.

## Marcas y remisiones

- No quedan «A CONSTRUIR», «pendiente de corrida» ni comentarios a la presidencia. Los `<!-- etapa 6 … -->` son las marcas de trazabilidad de la pieza y no se tocaron.
- Remisiones `#u-n9-…`/`#t-n9-…`: todas existen. EJ-N9.6 está en U-N9.4 y EJ-N9.8 en U-N9.5, como dice T-N9.1.1.
- `RG/` (EJ-N9.1 y EJ-N9.2): `grep` sin presidencia, bitácora, hallazgos, fases ni SIN VERIFICAR.

## Para el barrido y la cohesión

- **U-N9.2 tiene dos SIN VERIFICAR, no uno** como dice la nota del ejecutor: L750 (los nombres de los menús de QGIS) y L945 (qué hace el «Pegar» de escritorio con la altura). Ninguno estaba en la lista. Los dos piden QGIS con interfaz: van a `Cohesion/Corridas-Pendientes.md`.
- La variante de la búsqueda 9 restringida a dependencias, que propuso el ejecutor, es para la cohesión.
- `Piezas.md` §3 dice «cálculo de rutas»; T-N9.1.3 L332, «cálculo de recorridos». Es de vocabulario y no lo toqué.
