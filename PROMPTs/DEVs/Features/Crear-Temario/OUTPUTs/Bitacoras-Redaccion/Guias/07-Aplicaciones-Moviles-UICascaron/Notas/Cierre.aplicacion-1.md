Método: aplicador de la pieza 07 (carta 037 §3.3; consigna del cierre, vuelta 1) · 2026-12-10 · Fuentes: `Decisiones-Presidencia.md` D27 a D30, `Corridas-Pendientes.md`, `Corridas-1398.revision.md` y `.g7.md`, `Cierre.vis.md`, `armado/verificar/salida/V*.json`

# Cierre de la cohesión, guía 7: aplicación 1

## Lo que se aplicó
- **D30, aplicado en U-N13.7** (T-N13.7.1, parte 4). L82: el «Resultado esperado» pasa a ser el de la corrida del 2026-12-09 y remite al rojo de hoy. Después de L100, un párrafo nuevo, «La compuerta en rojo por una dependencia», con los tres puntos de D30: el rojo es real y lo da una dependencia (`Microsoft.Extensions.Validation` 10.0.11 y `Microsoft.Bcl.Cryptography` 10.0.2, transitivos; `SALIDA.md` de EJ-N13.10 §8.2 y §7.2); `NuGetAudit=false` es un desvío declarado y temporal, sólo para ver el resto; el arreglo es subir esas dependencias, y le toca a UICascaron. L212 (Fuentes) suma §7.2 y §8.2. No se dio ninguna orden nueva para pasar la variable con `contenedor.sh`, porque no se corrió.
- Diff: `Notas/diffs/cierre-aplicador.diff`. Copia previa: `Notas/antes-cierre/U-N13.7.md`.

## Lo que se revisó sin cambios
- **Hallazgos del relevamiento:** ninguno. `V1.json` a `V9.json` no dan ningún rojo de la guía 7. En V5, la única cita de la guía es «no son revisiones» (L940).
- **Filas «hecho, 1398»:** G7-2 (U-N13.1 L371, U-N13.4 L324, U-N13.5 L311 y L315, U-N13.7 L23 y L100) y G7-9 (U-N13.7 L68, L198 y L330). Los capítulos ya dicen lo que dan §7 y §8 de EJ-N13.10 y §9 de EJ-N13.1. No hay nada que cambiar.
- **D27, D28 y D29:** a la guía 7 sólo le toca de D28 «el capítulo remite a la nueva» (EJ-N13.7 §4). U-N13.4 L324 ya remite a EJ-N13.1 §9.
- **Fuentes «No abiertas» (`Cierre.vis.md`):** ninguna. No hay nada que marcar SIN VERIFICAR.
- **R2:** las anclas de la pieza ya son `<!-- etapa 6: … -->` (L4 de los siete capítulos, y U-N13.1 L46 y L127). **R6:** no hay ningún «quien pidió». **R11/D10:** no se agregó ni se cambió ninguna revisión.

## No aplicado
- Las dos fallas de UICascaron que nombra D30 (el volumen `fc-nuget` de root y `dotnet new` con `contenedor.sh`) van a la lista para el PO, que no es de este rol. Los capítulos ya las cuentan.
- La caché de BuildKit (g7 en `Corridas-1398.revision.md`) no está en D27 a D30, así que no se aplica.
- El «0 Advertencia(s)» de la corrida del 2026-12-09 en U-N13.1 no se cambia: es la salida de ese día. D27 limita el «0 avisos» a EJ-N4.19.
- No se agregó ninguna corrida a `Corridas-Pendientes.md`: D30 no la pide.

## Excepciones de V5
Ninguna: ninguna cita de la pieza conserva una revisión vieja por R11.

## Porcentajes (contra `antes-cierre/`)
| Capítulo | Cambio sin D30 | Cambio por D30 (aparte) |
| --- | --- | --- |
| U-N13.7 | 0 % | 1.138 de 65.921 caracteres, 1,73 % |
| U-N13.1 a U-N13.6, plantillas | 0 % (sin tocar) | — |

No hay ningún BLOQUEO. No se hizo commit ni se tocó `RG/`.
