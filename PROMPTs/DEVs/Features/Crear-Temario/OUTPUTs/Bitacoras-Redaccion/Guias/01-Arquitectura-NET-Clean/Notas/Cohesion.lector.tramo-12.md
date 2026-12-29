# Cohesión · lector, guía 1, tramo 12 de 12 (fase 1163)

Leído: U-N4.10, U-N4.7, U-N4.8, H-1, Anexo-Mapeos; antes, TR §1-§2, PLAN §4.2, Aplicacion-Cruces, Pendientes-Presidencia-G1. Sin editar.

| Tipo | Lugar | Cita | Propuesta |
| --- | --- | --- | --- |
| REM | U-N4.8:L6, L214, L216 | «U-N13.1 a U-N13.8», «T-N13.8.1» | `grep -rn 'id="u-n13-8"\|id="t-n13-8-1"' BR/Guias/` da 0 (parte 2 de la guía 7 sin escribir). Sin enlace, «A CONSTRUIR», hasta su pasada |
| REM | U-N4.10:L283 | «es de EJ-N9.6 (U-N9.4), A CONSTRUIR» | U-N9.4:L14 y L496 ya lo corren: quitar «A CONSTRUIR» |
| REM | Anexo:L28 | fila 4, `ComplexProperty`, dueño T-N2.1.1 | `ComplexProperty`: 0 en U-N2.1, 5 en U-N2.7 (T-N2.7.4). Lo decide el crítico |
| REM | H-1:L8; Anexo:L15 | `](#cde-matriz)`, `#cde-tramo`, `#cde-cat-estado` | El destino es Caso-De-Estudio.md, y la carta §3.5 sólo nombra `#t-` y `#mr-`: el armador suma `#cde-` |
| PAR | U-N4.10:L8 y U-N4.7:L8 | el mismo párrafo de E1-E7 y C1-C5 | Los dos van al documento N4: una vez en su apertura, y cada capítulo remite |
| PAR | U-N4.10:L1134, L1163 | «el circuito real quedan afuera…»; «cuando se capture, con el navegador» | Contradice L10 y L683 (viaje capturado, §11). Alinear con «capturado aparte» |
| NE | U-N4.10:L17; U-N4.7:L20; U-N4.8:L25 | «(AC)», «(E\*)» | Las marcas no se explican: es la línea de la apertura (PEND 1236) |
| NE | U-N4.10:L15 | «(deuda del temario)» | Lenguaje de bitácora: «ninguna guía los enseña» |
| VOC | U-N4.10:L56, L366, L771, L1123; U-N4.7:L45, L172, L420, L526 | «que van al glosario común» | Es una instrucción interna (60 veces en la guía, con `grep -c`): quitarla o enlazar el glosario de `Anexos/` |
| VOC | H-1:L16 vs U-N4.10:L8 | «perfiles A, B y C… no las líneas A, B y C»; «tradicional B o SDD C» | La letra B tiene tres sentidos: usar el nombre del marco |
| VOC | U-N4.7:L14, L95, L104, L595 | «rechazo del Core» / «del servicio» / «servicio de tramos» | Un solo nombre |
| PAR | U-N4.7 T-N4.7.4; U-N4.10 T-N4.10.4 | 53.530 y 31.499 caracteres (awk) | Más de 30.000: subdividir la primera (errata 2.1.3) |

## PEND (Pendientes-Presidencia-G1)

- U-N4.10, el viaje en un navegador y `codigo: null`: **hecho** (L10, L374, L683-L698).
- U-N4.10, G12, paso 4 (`dist/`): **hecho** (L952). El paso 5 (el `rm`) está **vigente**: `grep -n 'rm -r' U-N4.10.md` da 0, y L964 sólo lo nombra.
- U-N4.7: H1 hecho (L759), H10 hecho (L965) y H12 hecho (el digest, L22). H9 (el comentario de `Requisitos.cs` en `RG/`) está **vigente** para la presidencia.
- U-N4.8, H3: **hecho** (`ls` muestra `SALIDA.md` en EJ-N4.15 y EJ-N4.16 de `RG/`).
- H-1, H1: **hecho** (U-N4.5:L519 enlaza `#h-1`). H7 (la guía del flujo QGIS) está **vigente** y va a la errata.
- Anexo: TPC con `LogTo` hecho (L43) y `ST_SRID` hecho (L51). El nombre del archivo está **vigente**: `Anexo-Mapeos.md` en `BR/`, `Anexo-Mapeos-EF-Core.md` en TR:L177 y L343. ComplexProperty en T-N2.1.1: **vigente** (fila REM).

## Los tres más graves

1. Las remisiones de U-N4.8 a U-N13.8 y T-N13.8.1, que no existen.
2. El dueño de la fila 4 del anexo (T-N2.1.1) no enseña `ComplexProperty`.
3. Las anclas `#cde-` cruzan de documento y la regla del armador no las nombra.
