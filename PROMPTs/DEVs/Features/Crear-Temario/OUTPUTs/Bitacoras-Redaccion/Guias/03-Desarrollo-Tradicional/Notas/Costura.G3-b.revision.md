# Costura G3-b · revisión (fase 1328, 2026-12-09)

U-N7.6, U-N7.7 y G3-Pruebas, contra `Pendientes-Presidencia-G3.md` («Para la 1328»), los `*.aplicacion.md` y `Costura.G3-b.ejecutor.md`. Sin cómputo: `grep`, `cmp`, `diff` y `python3` en el host, sobre una copia en el scratchpad.

**Veredicto: CONFORME.**

**Remisiones.** La lista no pide ninguna en este grupo. Todo `](#…)` de los tres capítulos tiene su ancla en la pieza (44 anclas) o lleva `<!-- etapa 6 -->`.

| Pendiente | Comprobación | Resultado |
| --- | --- | --- |
| U-N7.7 H1 y H4 | Rehíce la salida completa de `SALIDA.md` (verificaciones 0 a 12 y la 5b) desde sus propias órdenes, en una copia | Igual línea por línea, salvo las dos horas |
| Programa nuevo | Prueba aislada propia: reserva de `0s` → `m3` 49 y `m4` 58 MAL; ids renombrados → hitos bien y «suma: no se calcula» | Hace lo que dice el capítulo |
| Copia en el capítulo | Las 12 líneas del tramo de la parte 4 de T-N7.7.2 están en `SALIDA.md`; los dos `gantt` son iguales a los del plan (`cmp`); los bloques de las verificaciones 2, 3 y 4 coinciden | Igual |
| U-N7.7 H3 en `RG/` | Las l. 78 y 98 del plan, `README.md` del ejemplo y la fila de `Ejemplos/README.md`: «se ve por la posición, no por una flecha». No queda «dibuja la dependencia» ni «dibujada con» en `RG/` ni en la pieza | Hecho |
| U-N7.6 | Aplicación: «Pendiente de corrida: ninguno». El render del mermaid va a la 1165 (decisión 3) | Nada que hacer |
| G3-Pruebas: ver fallar TC-203 a TC-207 | No hecho, con motivo: el ejemplo es EJ-N5.9, de la guía 2 (carta 039 §1). El texto (8.1 y l. 113) lo deja SIN VERIFICAR con su motivo | Con motivo |

**Marcas de otra fase.** No quedan «pendiente de corrida», «A CONSTRUIR» ni comentarios a la presidencia. Los `SIN VERIFICAR` que quedan tienen su motivo: el dibujo de los `gantt` (1165) y el rojo de TC-203 a TC-207.

**`RG/` sin bitácora.** Con el `grep` de la verificación 9, más FPT, presidencia, fase y hosts, sobre los cuatro archivos cambiados: nada. **Corrección de forma (una línea):** `SALIDA.md` de EJ-N7.10, l. 10, decía «el ejecutor de las costuras de la guía 3», que es vocabulario de esta bitácora. Ahora dice «quien verificó el documento, con asistencia de IA.», como las otras `SALIDA.md` de `03-Tradicional`. La salida registrada no cambia, porque la 9 no lee `SALIDA.md`.

**Riesgo, para la presidencia y el barrido de la guía 3.** La corrida de TC-203, TC-205, TC-206 y TC-207 no tiene dueño. `Pendientes-Presidencia-G2.md` no la recoge (`grep TC-20[3-7]`: 0), y tampoco las notas de costura de la guía 2. `Cohesion/Corridas-Pendientes.md` todavía no existe. Propongo que el barrido de esta pieza la asiente allí (carta 039 §3) y que se avise a G2-c, que es quien tiene EJ-N5.9. Si se corre, cambian a «sí» las filas HC-2.3 a HC-2.5 de la tabla de 8.1 y el párrafo de 8.4.

`docker ps --filter name=guias-`: no hay nada de G3-b. Los que corren son de otros grupos.
