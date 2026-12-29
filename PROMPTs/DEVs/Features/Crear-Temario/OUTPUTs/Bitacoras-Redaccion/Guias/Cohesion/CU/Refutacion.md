# CU · Refutación (dom 20/12/2026, origin/main)

Sin P0. Cinco P1, todos aplicados en la propuesta (queda en 7.494 caracteres).

| # | Clase | Hallazgo y evidencia | Corrección |
|---|---|---|---|
| 1 | no se lee solo | «la variante» sin nombrar; es la cadena de Metodologia-Prompting-SDD-Guide §12 | Nombrada en §1; el orden caso/historia pasa a §7 |
| 2 | choca | Marco §4 llama «actores» al practicante y al tutor; además omite al analista | T-N7.9.1: sólo usuarios de los ejemplos u otro sistema |
| 3 | fuente floja | «lo que el sistema comprueba es extensión» sin cita en Fuentes | Marcado como criterio propio, sin cita verificada |
| 4 | falta | Marco fila I0 y Estoy-Aca-Que-Aplico (línea 153) dicen «U-N7.1 a U-N7.7» | Sumados a §4, con la plantilla junto a Plantilla-Historia-De-Usuario.md |
| 5 | fuente floja | Fila CDD: dueño «complemento CDD (borrador)», que no está en origin/main | «fuera de main: la fila entra al publicarse» |

P2 (no aplicados): «lectura previa ✱» dependía de la construcción (quitado al pasar); los diagramas no dibujan el límite del sistema que T-N7.9.1 promete (falta un subgraph); el paso 2 del alta de tramo mezcla la forma (400) con el formato del código (regla de dominio, 422); la cita de U-N1.9 viene de N10 §5.4; U-N7.8 no está en main.

**Tabla de complementos, fila por fila.** Historia: 6 criterios de HC-2 = 1 + 5, sí. Reglas: §4.3 y T-N7.4.1 (línea 1823), sí. Tarea: HC-2-t2, sí. Clean: reparto dominio, caso de uso y base, sí. Pruebas: T-N5.6.1 y la plantilla tienen Precondiciones, sí. Panel: U-N4.2 «Flujo e inventario de estados», sí. Issue: «Casos de uso», una situación por línea, sí. Spec Kit: «Use Cases» (SDD-En-Equipo 716), sí. CDD: no está en main (P1 5).

Ya está: nada. «A CONSTRUIR» de HC-5 confirmado (Caso-De-Estudio línea 130, con EJ-N4.11).
