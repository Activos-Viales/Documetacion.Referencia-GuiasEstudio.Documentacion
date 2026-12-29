Método: aplicador de la pieza 03 en el cierre de la cohesión, vuelta 1 (carta 037 §3.3; D10, D27 a D30) · Fecha: 2026-12-10 · Fuentes: `V5.json`, `Corridas-Pendientes.md`, `Corridas-1398.revision.md`, `Cierre.vis.md`, `git show` de EJ-N5.9

# Cierre: aplicación, vuelta 1

## Hallazgos
1. **V5, las 4 citas de `8c097dc` (EJ-N5.9).** Aplicado: pasan a `00047e9`. `git diff 8c097dc 00047e9` cambia `Informe-De-Aceptacion.md`, `Definicion-De-Terminado.md` y `SALIDA.md`, así que se alineó el texto (D27) y se comprobó cada afirmación contra `00047e9`:
   - U-N7.5:L454 (RG L2698): la conclusión «aceptadas y no terminadas» sigue igual.
   - G3-Pruebas:L48 (RG L4060): la corrida del informe pasa a 2026-12-10. Las filas «todo» de HC-5 siguen.
   - G3-Pruebas:L75 (RG L4087): las suites leídas no incluyen ninguna del panel.
   - G3-Pruebas:L134 (RG L4146): el paso 5 sigue siendo la falla C, y la tabla de 8.4 coincide con la definición de terminado.
   - Hubo que alinear un punto: en `00047e9` la prueba de la API de TC-201 dice «parte: no mira lo consultado», y la que cubre todo es la nueva de EJ-N5.9 (`TC201_…`), que la `SALIDA.md` no muestra en rojo (no hay `Failed TC201`). Por eso:
     - en 8.1, HC-2.1 dice «TC-201, con una prueba nueva de EJ-N5.9» y «no; la de la guía 1 (EJ-N3.3) sí, pero cubre una parte»;
     - en 8.4, la guía 1 cubre HC-2.2 y HC-2.6, y la prueba nueva de TC-201 «todavía no» se vio fallar: el criterio se cumple para cinco de los seis.
   No se suma una fila a `Corridas-Pendientes.md`: con este cambio el texto es exacto, y ver fallar TC-201 ya está en G2-5 («queda, 1398»).
2. **D10 (R11).** Aplicado: las 4 citas quedan en la última revisión de la carpeta.
3. **D27 a D30.** No nombran capítulos de la guía 3. Con `grep -n 'NU1903\|0 avisos\|sin avisos'` en los capítulos no hay coincidencias. No aplica.
4. **Filas «hecho, 1398».** La única de la pieza es la de G3-Pruebas L113 y la tabla 8.1 (`Corridas-Pendientes.md`:L74). El capítulo ya dice «sí» en HC-2.3 a HC-2.5 y tiene la falla D en 8.4. No hay nada que aplicar.
5. **`Cierre.vis.md`, «No abiertas».** No hay ninguna, así que ninguna cita pasa a SIN VERIFICAR.
6. **R6.** `grep -n -i 'quien pidió'` en U-*, 00-*, G3-Pruebas y Plantillas/ no da coincidencias. No aplica.
7. **V1, `LG-03.def.json`:L5.** Rechazado para este rol: es del armador (D14).

## Excepciones de V5
Ninguna: no se conserva ninguna revisión vieja.

## Cambio por capítulo (contra `Notas/antes-cierre/`)
| Capítulo | Caracteres cambiados | % | Bajo D27 |
| --- | --- | --- | --- |
| U-N7.5 | 10 de 57.149 | 0,02 % | sí (cita) |
| G3-Pruebas | 180 de 19.879 | 0,91 % | sí (cita y alineación de TC-201) |
| Resto (00-*, U-N7.1 a 7.4, 7.6, 7.7, Plantillas) | 0 | 0 % | — |

Ninguno pasa del 2 %, y no hay BLOQUEO. El diff está en `Notas/diffs/cierre-aplicador.diff`. No se tocaron `RG/` ni `ART`, y no hubo commit.
