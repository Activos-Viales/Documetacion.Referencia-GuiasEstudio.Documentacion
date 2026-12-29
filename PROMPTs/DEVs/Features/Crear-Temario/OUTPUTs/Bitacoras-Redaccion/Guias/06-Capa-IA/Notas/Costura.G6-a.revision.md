# Costura G6-a · revisión (fase 1328; 00-Como-Leer, U-N12.1 y U-N12.2)

**Veredicto: CONFORME**, con una corrección de forma. Dos corridas quedan en BLOQUEO con sus turnos, y el texto las da por no corridas.

## Remisiones
La lista no las pide. Cotejadas por script: todo `](#t-n…|u-n…)` tiene ancla. Faltan sólo `#mr-*` y `#cde-datos-ejemplo`, la convención del marco (barrido).

## Pendientes
| Pendiente | Comprobado |
| --- | --- |
| .1 H1 | Hecho. `RG/…/EJ-N12.2-SALIDA.md`, sin bitácora, citada en L1004 y en «Fuentes» (L1070) |
| .1 H2 | Hecho. `ConModeloTests.cs` sin `??`, con `Assert.Ignore`; `SALIDA.md`, paso 1: 18/18 y el salto con su motivo; README L24 y L61 |
| .1 H12 | BLOQUEO, turnos 1455 y 1480. L147 dice «así no se corrió» |
| .1 H3 | En parte; BLOQUEO, turno 1480. L1300 coincide con EJ-N12.25 (`SALIDA.md`, pasos 7 y 8; `compose.yaml` L42). La orden de L1519 dice «tampoco se corrió». **Ojo:** el paso 3 pide levantar `servidor-local` (`ollama`, `nginx`), fuera de la lista de imágenes de la carta 039. Otro turno no basta: hace falta decidirlo |
| .2 H4 y H5 | Hecho. Las 89 filas `X-nn` están en el mapa de `RG/`; README L4 y L6; el sha256 del mapa coincide con `SALIDA.md`; `73a6603` es el último commit de las páginas del panel |
| .2 `verificar.sh` | Hecho. Los tramos de L255, L493, L538, L785 y L805 están en `SALIDA.md`, línea por línea, y el bucle de fallas es igual |
| .2 H6 | Hecho. «La revisión de un compañero», con fecha y sin ids de bitácora |
| .2 I-20 (H7) | Hecho («otro dato de contacto») |
| 00-Como-Leer L127 | Hecho. Coincide con el README de EJ-N12.I, L5 y L13 (`95c5fdd`, `git archive`) |

## Marcas de otra fase
No quedan «A CONSTRUIR» ni marcas `etapa 6: pendiente` sin turno. Las de L147 y L1300 son BLOQUEO con turno, y el barrido las toma. Los demás `<!-- etapa 6 … -->` son fuentes.

## Código frente a `RG/`
Por script: los 29 bloques de U-N12.1 son iguales a EJ-N12.20, y `verificar.sh` en U-N12.2 es igual al archivo. Las salidas de U-N12.1 están en las `SALIDA*.md`, salvo el árbol (L28) y la orden con modelo (L1519, rotulada «no se corrió»).

## Bitácora en `RG/`
Busqué con `grep` fase, turno N, presidencia, mesa, despacho, carta, ejecutor, revisor, BLOQUEO, H*n*, números de fase, `guias-g6` y «etapa 6» en los 7 archivos que tocó G6-a: 0 resultados. Tampoco quedan `bin/`, `obj/` ni contenedores `guias-g6a-*`.

**Corrección hecha:** U-N12.1, L1300: «(`servidor-local/compose.yaml`), En» → «…). En».

## Para el barrido
- Corridas pendientes: .1 H12 (paso 2 con `curl` desde el host) y .1 H3 (paso 3 en la red del compose, con imágenes fuera de la lista).
- El catálogo `Ejemplos/README.md` no lista `EJ-N12.2-SALIDA.md`.
