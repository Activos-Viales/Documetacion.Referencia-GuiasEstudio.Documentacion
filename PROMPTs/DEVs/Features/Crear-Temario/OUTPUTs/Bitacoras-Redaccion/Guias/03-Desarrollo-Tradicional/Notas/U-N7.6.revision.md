# U-N7.6: notas de la mesa de revisión (fase 1151, 2026-12-09)

Voces: V-AGI (especialidad; no escribió), V-EDL y V-NOV. `PTF` = `Final-Plan-Trabajo.md` (`ARTIFACs/` de la feature 01 del repo del Plan), @ `c775119`; no es `FPT`.

**Contraste.**
- `SG`: HTML (200, 34.943 bytes) y PDF de EJ-N7.11 (`pdftotext` por página). 19 citas iguales en los dos. Las páginas del texto valen, salvo H11.
- Plan: las citas coinciden con `PA`/`PC`/`PG` y con `PTF`.
- HC-1 a HC-9 coinciden con CDE §3.2.
- Las anclas `mr-*` y `cde-historias` existen.
- EJ-N7.1: mapa visto en recortes.
- Ninguna fuente privada nombrada (VIS), ninguna salida predicha, ningún AC: **sin P0**.
- Las líneas «Con C» son contraste, no bajada (`RN8` §5: «Lo que C no trae: Backlog, Sprint, asignación y eventos»).
- El largo vale por la decisión 8.

**G1/G2:** pasan, salvo H3, H7, H8 y H12.

**G4 (V-AGI, lectura crítica, PP-2):** Daily y Review se separan en los dos sentidos (dos «qué no es», más la pregunta 2 de T-N7.6.4), y hito y Review también (T-N7.6.5, bloque 2). No se aprueba ni se rechaza.

## Hallazgos

**H1 · P2 · T-N7.6.6, partes 1, 2 («Sin análogo») y 6.** La parte 1 generaliza («El Plan de Trabajo no tiene un análogo») con una búsqueda que sólo miró los índices. Además, el texto nombra «los seis índices», que el lector no tiene, y el comentario lleva `ia-db/indexes/`. Busqué en `PTF`:
- `retrospec`, `sprint`, `daily`, `planning`, `scrum master` y `product owner`: 0 apariciones;
- «lecciones aprendidas»: 1 (`PTF:L809`, tarea 10: exponer ante el organismo y la facultad «los logros, las dificultades y las lecciones aprendidas»).

→ Decir que se buscó en el texto del Plan. Nombrar la tarea 10 como el candidato más cercano y decir por qué no es análogo: es una exposición final ante terceros, no una mejora del equipo para el período siguiente. Igualar la parte 1 con la 2, y en el comentario poner el ancla de `PTF`, no el grep.

**H2 · P2 · T-N7.6.4, bloque 2 de la parte 2, y la parte 4.** «el Plan no la hace diaria ni presencial» es falso. `PTF:L1738-L1739` dice que el seguimiento va «presencial, por videollamada o por escrito en el repositorio, con el tutor de la facultad cuando la facultad lo disponga». `PA:L282` lo resume y pierde ese dato. → Decir que el Plan no la hace diaria ni le fija la modalidad, y que puede sumar al tutor. Matizar «Ninguna de las dos piezas es un informe al tutor»: la diferencia con `SG` (el evento es de los Developers) queda como parte de la analogía parcial.

**H3 · P2 · Apertura, «Qué es».** «cinco piezas…: tres eventos que planifican, siguen y revisan» deja afuera la Retrospective, y el capítulo trae seis temas. → «seis piezas: cuatro eventos (planifican, siguen, revisan y mejoran la forma de trabajar), un objetivo y un plan».

**H4 · P2 · T-N7.6.1, línea de HC-9 (tras la agenda).** El texto dice que es «criterio de esta guía» porque «el Encuentro 3 no nombra el arranque desde cero». Pero el terminado ya exige, en cada historia, que «el sistema levanta desde cero» (`PA:L239`, punto 4). Lo que pasa al Encuentro 4 es la demostración «desde otra computadora» (`PTF:L806-L807`, tarea 10). Un novato concluiría que el arranque desde cero espera al Encuentro 4. → Anclar en la tarea 10, distinguir las dos cosas y quitar «criterio».

**H5 · P3 · T-N7.6.6, parte 4, último párrafo.** «proporcional a un período de 19 h» no está calculado: `SG` da 3 h por mes, y 1 h es el 5 % del período, que se suma al ~15 % de continuidad. → Dejarlo como criterio, sin «proporcional», y decir lo que cuesta.

**H6 · P3 · EJ-N7.1 (T-N7.6.1, parte 4, segundo párrafo; T-N7.6.3).** Dos cosas que el capítulo no dice:
- el ejemplo del paso 10 ya pone «Sprint Goal: Registrar reclamos ciudadanos» a la cabeza del Sprint Backlog, y el mapa trae «Dependencia mutua entre Sprint Goals y Sprint Backlog»;
- el defecto más claro es el del recuadro, que llama Sprint Backlog sólo al cómo: «¿Cómo se hará? → Plan de trabajo (Sprint Backlog)».

→ Sumar lo primero a «lo que el mapa hace bien» y lo segundo como prueba de la corrección.

**H7 · P3 · G1, casilla 5 (T-N7.6.1 a T-N7.6.3).** Las preguntas identificadoras contienen «Sprint», que es parte del término. Son las de `ART:L1011-L1013`, literales. → No se tocan. Se anota para la coordinación.

**H8 · P3 · T-N7.6.4, «Qué no es: un trámite».** Un trámite no es un concepto vecino (G1, casilla 6). → Nombrar uno: el registro de horas, o el informe de avance al tutor.

**H9 · P3 · V-NOV.** Hay términos que confunden:
- «las porciones del tramo 37–49 h» (T-N7.6.3, parte 4): aquí «tramo» y «porción» ya tienen sentido propio → «las horas 37–49 del cronograma»;
- «continuidad» (T-N7.6.4, parte 3) no se define;
- «C3», sola en la fila E4 de T-N7.6.6, no dice nada.

**H10 · P3 · El mermaid de la apertura.** El pie dice «a trazos es opcional», pero SB y su flecha SB→DS van llenos, y `TR` §0 (UX) pide a trazos el Planning, el Sprint Backlog y la Retrospective. → `classDef opcional stroke-dasharray: 5 5;` y `class SP,SB,RE opcional;`.

**H11 · P3 · Precisión.**
- T-N7.6.5, parte 4: el párrafo del Increment que dice que no se presenta lo que no está terminado, y la cita «gate», están en la p. 13, no en la 12 → «en las 12 y 13».
- La agenda de la Review pone HC-3, que es una consulta, bajo «alta y modificación».
- «(se cotejaron veinte frases…)», en EJ-N7.11, es historia del ejemplo: va a las notas (carta 026, línea 8).

**H12 · P3 · G2, casilla 1: EJ-N7.1 sin revisión.** `02-Mapa-Conceptual/` está sin commit (`??`). → Lo cierra la presidencia con el commit. El aplicador no cambia nada.
