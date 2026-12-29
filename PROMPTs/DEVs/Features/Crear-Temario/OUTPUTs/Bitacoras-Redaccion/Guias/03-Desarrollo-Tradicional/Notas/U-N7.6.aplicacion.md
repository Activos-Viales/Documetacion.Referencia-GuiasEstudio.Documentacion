# U-N7.6: notas del aplicador (fase 1151, 2026-12-09)

Fuentes recotejadas antes de aplicar: `PTF` (`Final-Plan-Trabajo.md` @ `c775119`, igual en sus tres copias); `PA:L239`, `L279-L284`; PDF de EJ-N7.11, pp. 11-13; recortes de `mapa-simple.png`; CDE HC-3 y HC-9.

## Hallazgos
- **H1 aplicado.** Partes 1, 2 y 6 de T-N7.6.6: la búsqueda pasa a «el texto completo del Plan» (`grep -ic` en `PTF`: los seis términos, «mejora continua» y «retro», 0; «aprendid» 3: L784 y L1377, estudio de factibilidad; L809, tarea 10). Se nombra la tarea 10 y por qué no es análoga; el comentario lleva el ancla de `PTF`.
- **H2 aplicado.** T-N7.6.4: cita de `PTF:L1738-L1739` (modalidad y tutor); la analogía parcial dice «no la hace diaria ni le fija una modalidad; puede sumar al tutor»; el cierre de la parte 4 se matizó.
- **H3 aplicado.** Apertura: «seis piezas: cuatro eventos…».
- **H4 aplicado.** T-N7.6.1: el terminado (`PA:L239`, punto 4) pide el arranque desde cero en cada historia; lo que pasa al Encuentro 4 es la demostración desde otra computadora (`PTF:L806-L807`, tarea 10; HC-9). Quité «criterio». Por coherencia, las filas E4 de .1, .4 y .5 y la agenda dicen «en otra computadora».
- **H5 aplicado.** «criterio de esta guía, no una cuenta»; cuesta cerca del 5 % de 19 h (1/19 = 5,3 %), y se suma al ~15 % de continuidad.
- **H6 aplicado.** T-N7.6.1, parte 4: lo que el mapa hace bien (el ejemplo del paso 10 pone un Goal a la cabeza; «Dependencia mutua…») y el defecto del recuadro («¿Cómo se hará? → Plan de trabajo (Sprint Backlog)»). El Goal del mapa no se copia (dominio ajeno).
- **H7 rechazado.** Las preguntas identificadoras son las de `ART:L1011-L1013`, literales, y la carta 019 §1.2 no deja editar `ART`. Queda para la coordinación.
- **H8 aplicado.** «Qué no es: un registro de horas», con su par malo.
- **H9 aplicado.** «las horas 37–49 del cronograma»; «costo de continuidad» definido en la parte 2 y aclarado en la fila E7; fila E4 de T-N7.6.6: «C3: sólo con los Bloques 1 y 2 de la ampliación».
- **H10 aplicado.** `classDef opcional stroke-dasharray: 5 5;` y `class SP,SB,RE opcional;`. El render del mermaid no se probó: va con la captura de la 1165.
- **H11 aplicado.** «en las 12 y 13» (la frase «gate» está en la p. 13); HC-3 pasa a la línea de la consulta; «se cotejaron veinte frases» sale del texto.
- **H12 sin cambio.** El commit de `02-Mapa-Conceptual/` lo hace la presidencia.

Pendiente de corrida: ninguno.

## Caracteres (`wc -m`, con comentarios y ancla)
Antes → después: Apertura 3.687 → 3.789 · T-N7.6.1 13.461 → 14.168 · T-N7.6.2 8.721 → 8.721 · T-N7.6.3 8.732 → 8.731 · T-N7.6.4 9.039 → 9.892 · T-N7.6.5 8.712 → 8.836 · T-N7.6.6 7.306 → 7.877 · total 59.658 → 62.014 (+3,9 %; ninguna sección pasa del +10 %). Sólo se quitó la frase de H11. T-N7.6.2 a T-N7.6.6 quedan debajo de 11.000 (carta 026, línea 13): son de documentos y no traen código (decisión 8 del despacho). Ninguna pasa de 30.000.
