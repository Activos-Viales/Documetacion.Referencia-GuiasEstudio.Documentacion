# Costura G6-c · revisión (fase 1328; U-N12.5 y U-N12.6)

**Veredicto: CONFORME**, con una corrección de forma hecha. La única corrida que falta (H4) está en BLOQUEO, con su turno.

## Remisiones
La lista no las pide para .5 ni .6. Cotejadas igual: todo `](#t-n…|u-n…)` tiene su ancla. Sólo faltan `#mr-escenarios`, `#mr-contextos` y `#mr-actores`, la convención del marco (29 archivos), que es del barrido. T-N12.5.1 y T-N12.5.4 aparecen como ids retirados (L104).

## Pendientes, contra la lista y la nota del ejecutor
| Pendiente | Comprobado |
| --- | --- |
| .5 H1, la salida de EJ-N12.10 | Hecho: 11/11, igual a `Notas/U-N12.5.EJ-N12.10.salida.md`. La ruta va en L1077 y en «Fuentes» |
| .5 H2, la orden con el montaje | Hecho: el bloque L47-L70 es igual a `SALIDA.md`, «Con la orden de `README.md`». Turno 1443 terminado, salida 0 |
| .5 H2, `curl` desde la máquina | Hecho: L1010 y L1784, sin SIN VERIFICAR. Turno 1459 terminado, salida 0 |
| .5 H4, las dos herramientas juntas | El código está hecho, y la corrida queda en BLOQUEO: el turno 1477 figura `cancelado` en `infra.turno`. El texto (L1924) y «Lo que no se corrió» de `SALIDA.md` lo dejan SIN VERIFICAR |
| .6 H3, la salida de EJ-N12.15 | Hecho: 37/37, igual a la nota de salida. La ruta va en L316 y en «Fuentes» |
| .6 H8 (`RG/`) y la red | Hecho: `guias-ia-publica`; se quitó «Pendiente» y su remisión; la plantilla dice «u oráculo» |
| .6 H2 y `ConModeloTests` de .5 | No hechos, porque piden modelo (decisión 2). Quedan SIN VERIFICAR con su motivo (.5 L1063 y L1922; .6 L773 y L1207) |

## Marcas de otra fase
No queda ningún «pendiente de corrida», «A CONSTRUIR», `etapa 6: pendiente` ni comentario a la presidencia.

## Código copiado frente a `RG/`
Por script, bloque por bloque. Los 19 bloques C# de .5 son iguales a los archivos de EJ-N12.22, `ClienteGuionado.cs` (100 líneas) incluido. En .6 son iguales 10 bloques de EJ-N12.23 y otro (L1150) que junta dos pruebas, cada una igual a la de `GarantiasTests.cs`. L277 es de Lab-Documentos.

## Bitácora en `RG/`
Busqué con `grep` fase, turno, presidencia, mesa, despacho, carta, ejecutor, BLOQUEO y `guias-1328` en los archivos que tocó G6-c. Sólo aparece `Conversacion.Turno`, código. No quedaron `bin/` ni `obj/` en EJ-N12.22, y `docker ps` no muestra nada de G6-c.

**Corrección hecha:** en `EJ-N12.22…/SALIDA.md`, «Qué se corrió», la hora de inicio pasó de «23:29» a «23:32» UTC. El turno 1443 empezó a las 20:32:43 (-03); 23:29 era la hora en que se pidió el turno.

## Para el barrido y la cohesión
- El catálogo `Ejemplos/README.md` no tiene filas EJ-N12, tampoco las de EJ-N12.10 y EJ-N12.15.
- El `<summary>` de `QuitarAprobacionesYaResueltas` (H12 de .5, 1154) no estaba en la lista y sigue sin tocar.
- La orden con modelo de EJ-N12.23 tiene una forma en el `README.md` (`dotnet run` directo) y otra en .6, L759 (`bash`, build, run). Las dos están SIN VERIFICAR: alinearlas.
- La corrida de H4 sigue pendiente y va a `Cohesion/Corridas-Pendientes.md`.
