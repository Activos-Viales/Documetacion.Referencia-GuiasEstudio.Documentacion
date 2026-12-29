# Despacho de la fase 1234 (anexo de la carta 027) — las costuras de corrección de la guía 1

- La lista de trabajo es `G1/Notas/Pendientes-Presidencia-G1.md`, que leés entera; tu grupo toma las filas de sus capítulos. `G1` = `BR/Guias/01-Arquitectura-NET-Clean/`.
- **Esta fase corrige y no agrega.** Las pistas de las preguntas guía, las órdenes que faltan, el ajuste mecánico de fuentes y entorno y las siglas internas (carta 026 §2) son de la fase 1236, que viene después. No las hagas aquí.
- Los commits los hace la presidencia al cerrar: rama local `construccion/escritura`, sin push.

## Los grupos (en el orden de la guía; ≤ 300.000 caracteres cada uno)

| Grupo | Capítulos | Lo que no puede faltar |
| --- | --- | --- |
| G1 | U-N1.0, U-N1.9, U-N1.1 | Los tres `<!-- presidencia -->` de U-N1.0 y las líneas de EJ-N1.14, .15, .17, .21 y .22 contra el commit; EJ-N1.18 y su `SALIDA.md` |
| G2 | U-N1.10, U-N1.2, U-N1.3 | EJ-N1.22: «cuatro compilaciones» en `SALIDA.md`; U-N1.2: las anclas de la bitácora (`001`, `DET`, `N`), que salen del texto |
| G3 | U-N1.4, U-N1.5, U-N1.6, U-N1.7, U-N1.8 | La sonda de 22003 y del redondeo, después de la 1233; el ADR de EJ-N1.15 igual al del capítulo |
| G4 | U-N2.1, U-N2.7, U-N2.2, U-N2.3 | EJ-N2.15: `migrations add` de TPC con `LogTo`; EJ-N2.10 con `RN99990020` |
| G5 | U-N2.8, U-N2.4, U-N2.5, U-N2.6 | El digest de PostGIS, una sola vez, para toda la guía (lo usan G5 a G12) |
| G6 | U-N2.9, U-N3.1, U-N3.2 | EJ-N3.1 y EJ-N3.4: «Ext pendiente» (P-7, ver lista); las corridas de U-N3.1 y U-N3.2 |
| G7 | U-N4.1, U-N4.9 | **La corrida en navegador** de U-N4.9 y de EJ-N4.4, con `mcr.microsoft.com/playwright:v1.62.1-noble` y 2 CPU (la única imagen de navegador permitida); el menú que el texto da por incorrecto |
| G8 | U-N3.3, U-N3.4 | **El reenvío de la cookie a la API desde el circuito de Blazor** (aviso de U-N3.7): una corrida que lo pruebe; si falla, se corrige la forma en EJ-N3.9 y en la subcadena (EJ-N3.11, EJ-N3.14, EJ-N3.15, EJ-N4.12) y el texto. Lo coordina este grupo; los demás grupos no tocan esas carpetas |
| G9 | U-N3.5, U-N3.6, U-N3.7, U-N4.2 | U-N3.6: `tramos_qgis` fuera de `Bacheos` en la migración; U-N4.2: la forma del 422 con campo |
| G10 | U-N4.3 | EJ-N4.5, `NotifyValidationStateChanged`, la región viva fuera del `@if` |
| G11 | U-N4.4, U-N4.5, U-N4.6 | U-N4.4 L1843 (baja frente a borrado, con U-N2.5); `ultimo-tramo.js` de EJ-N4.18 |
| G12 | U-N4.10, U-N4.7, U-N4.8, H-1, Anexo-Mapeos | El viaje en navegador de EJ-N4.21 (con la imagen de Playwright); las `SALIDA.md` de lectura de EJ-N4.15 y EJ-N4.16; H-1: la marca de U-N4.5 L456 |

**Conflictos de carpeta:** sólo G8 toca la subcadena de identidad. Si otro grupo necesita cambiar un ejemplo de otro grupo, lo anota y no lo toca. Todo `docker run` va con `correr-con-turno.sh`.

**Al terminar no queda nada encendido:** cada ejecutor corre `docker ps --filter name=guias-` y frena lo que levantó. El volumen `guias-ia-modelos` no es de esta fase: no se toca.

## El barrido (al final)

Carta 027 §3, sobre los 39 archivos.
