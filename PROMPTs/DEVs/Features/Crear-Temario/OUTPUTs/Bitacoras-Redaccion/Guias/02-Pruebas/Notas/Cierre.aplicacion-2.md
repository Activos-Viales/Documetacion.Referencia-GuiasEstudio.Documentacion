Método: aplicador de 02-Pruebas, cierre de la cohesión (carta 037 §3.3), vuelta 2 · 2026-12-10 · Copia previa: `Notas/antes-cierre/U-N5.5.md` (nueva; la de U-N5.4 es de la vuelta 1 y no se tocó) · Diff: `Notas/diffs/cierre-aplicador.diff`, sección «vuelta 2», agregada al final

## Hallazgos

1. **V1 `Pruebas.md`:L3782** («su Chromium es la revisión que pide la 1.62.0, la 1234»). **Aplicado** en el origen, U-N5.5 L169. En la vuelta 1 quedó sin aplicar, porque el relevamiento (§4) se lo daba a controles; esta consigna se lo da a la pieza. Queda así: «La imagen es la de la 1.62.1, y trae la revisión 1234 de Chromium, la que pide la 1.62.0 (`SALIDA.md`, paso 1).» Control del dato: `Ejemplos/02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/SALIDA.md` L12 dice «la revisión que pide (1234) es la que trae la imagen (paso 1)», y en L94, L95 y L101 aparecen `chromium-1234`, `chromium_headless_shell-1234` y `"revision": "1234"`. EJ-N5.3 `SALIDA.md` L11 dice lo mismo. El `SALIDA.md` del párrafo es el de EJ-N5.11, y la cita al paso 1 sigue siendo correcta. No se agregó nada nuevo: es el arreglo que pide la verificación (`Cohesion/Cierre.verificacion-1.md` L23).
2. **Otras apariciones:** `grep 'la 1234'` en los capítulos y en `Plantillas/` da 0 después del cambio.
3. **R2, R6 y R11:** el cambio no toca anclas, ni «quien pidió», ni revisiones.

## Excepciones de V5

Ninguna. Esta pieza no conserva ninguna revisión vieja por R11.

## Porcentaje por capítulo (contra `antes-cierre/`)

| Capítulo | Cambio | Fuera de las decisiones exceptuadas |
| --- | --- | --- |
| U-N5.5 | 0,048 % (42 de 88.051 caracteres, `difflib`) | 0,048 %, por debajo del 2 % |
| U-N5.4 | 0,029 %, de la vuelta 1, todo D27; sin cambio en esta vuelta | 0 % |
| U-N5.1 a U-N5.3, U-N5.6 a U-N5.8, 00-Frontmatter, Plantillas | 0 % | 0 % |

`RG/` no se tocó: la línea L3782 cambia en el próximo armado. Sin filas nuevas en `Corridas-Pendientes.md`. No se tocaron `ART` ni los protegidos. Sin commit.
