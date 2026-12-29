Rol: aplicador de los ejemplos del cierre (D26, D28) · 2026-12-10 · Diff: `diffs/cierre-ejemplos.diff` · Sin corridas, sin commit

## D26

- `EJ-N1.20/SALIDA.md` L7, L118 y L362: «en la fase 1324» no es salida literal (es la fecha y dos notas entre paréntesis): se quitó y quedan la fecha y la hora. No hizo falta marcador. `grep 'fase 1324'` en `RG/` y en `BR/` (sin `Notas/` ni `Cohesion/`): 0 copias en capítulos.

## D28

- **EJ-N9.8**, `SALIDA.md` L24: «`RN99990020` de EJ-N6.6» pasa a «`RN99990020`, con la línea de EJ-N6.6», y se dice que EJ-N6.6 guarda ahora esa línea como `RN99990040` y que este ejemplo conserva `RN99990020`. `tramo.geojson` no se tocó.
- **EJ-N2.18**: `README.md` L24 y `Casos.cs` L61-L63 dicen ahora que, con la proyección a `string`, `AsNoTracking()` no cambia nada, y que la trampa es leer el `Tramo` entero con seguimiento (SIN VERIFICAR, como U-N2.9 L1184). El código no cambia: sólo el comentario, que suma un renglón.
- **`04-Agentes/Comparacion.md`**: L104, en «Lo que no se comparó», nombra EJ-N11.17 (`09-Prompt-Estructurado/`), sin fila.
- EJ-N13.7 §4: no se tocó.

## Para el aplicador de la pieza

- **Guía 1**, `U-N2.9.md` L1009-L1010 copia el comentario viejo de `Casos.cs`. L1184 dice «El comentario de `LecturaAsync` vale para otra lectura»: el comentario nuevo ya lo dice.

## Fuera de D28 (no se tocó; para la presidencia)

- «`RN99990020` de EJ-N6.6» también figura en `EJ-N9.9/SALIDA.md` L19, en `EJ-N9.9/src/capas.sql` L1 y en `EJ-N9.4/src/editar-como-tecnico.py` L24. Esta última línea la copia `U-N9.3.md` L595 (y `RG/Guias/Complemento-Mapas-Y-GIS.md` L2522).
- `EJ-N9.8/src/teselas/generar.py` L14: «el tramo RN99990020 del caso». Es código que se corre; no se tocó.

BLOQUEO: ninguno.
