# T25 · revision · publicación 0.7.0 (temario 2.5)

2026-12-21 19:50. Rama `construccion/2.8` · HEAD `532e643` · status: 18 modificados y 4 nuevos (EJ-N7.11 ×2, Plantilla-ADR.md, Plantilla-Traspaso.md). Sin correcciones mías.

## P0 (1)
1. **«En `id1-i3` a `id1-i5` el README describe I2» es falso para `id1-i5`.** `git ls-tree`: README de i3 = i4 (`048fea70`, «I0, I1 e I2»); el de i5 es otro (`0f8517fa`, «I0 a I4… I5»). El ejemplo lo dice bien (D2: i3 e i4; D3: dos frases viejas en i5), pero lo contradicen: `Guias/03-Desarrollo-Tradicional/Desarrollo-Tradicional.md` L4184, L4229 (además «declara dos»: son tres), L4250 y L4350 («en `id1-i5` el README describe I2»); `Plantilla-Traspaso.md` L59; y la LG-03, paso 9 (`LG-03.def.json` y el PNG). **Corrección:** en las fuentes del armado, «`id1-i3` e `id1-i4` describen I2; en `id1-i5` quedan dos frases viejas», «declara tres», y regenerar la lámina.

## P1 (5)
2. **El temario publicado sigue en 2.4.** `00-Temario/README.md` L3 dice «Versión 2.4» y no tiene U-N7.8, T-N7.8.1–3 ni T-N1.7.4 (0 apariciones; no figura en el status). El CHANGELOG dice «temario 2.5» y las láminas se verifican contra el 2.5: no es la misma cuenta. **Corrección:** correr el generador del temario después del armado (361 temas, N7 con 8 unidades).
3. **`README.md` L81:** «La versión vigente es la 0.6.0 … sobre el temario 2.4». **Corrección:** 0.7.0, `#cl-0-7-0`, temario 2.5 y lo que suma.
4. **EJ-N7.11 repetido:** ya es la Scrum Guide en PDF (E) en la guía 3 (L369, L402, L463, L3336, L3384) y ahora también el traspaso (L128, L4195…). **Corrección:** renumerar el traspaso (EJ-N7.12) en carpeta, guía, plantilla, rutas, temario, lámina y CHANGELOG, de una vez.
5. **RL-4 no lleva al tema esencial.** T-N7.8.1 es esencial «con la tarea 9», pero `02-Mapa-Conceptual/Rutas-De-Lectura.md` L143 y L171 (T9–T10) no citan U-N7.8 ni la plantilla. **Corrección:** sumar T-N7.8.1 y `Plantilla-Traspaso.md` a la fila T9.
6. **La arista de escribir no tiene pregunta de consulta.** `Preguntas-De-Consulta.md` suma sólo CON-16 (recibir); «¿Qué le dejo al grupo que sigue?» está en la guía (L128, L4168) y no en el mapa. **Corrección:** una CON-17 hacia T-N7.8.1 → plantilla → ejemplo.

## P2 (3) y P3 (1)
7. `Desarrollo-Tradicional.md` L128 y L134: «fuera de la lámina», «no tiene paso en la lámina»; la LG-03 2.3 ya tiene el paso 9. Decir «fuera del eje de la lámina».
8. `Arquitectura-NET-Clean-1-Clean-Y-Arranque.md` L5 y L10: sigue en 0.1.0 y 2026-12-10 con un tema nuevo; la guía 3 pasó a 0.7.0.
9. `02-Mapa-Conceptual/README.md` L42: «RL-1 a RL-6» (venía de antes; ahora son ocho).
10. P3 · RL-8 no dice que se rehace si rige otro plan, como RL-4 (propuesta, §1).

## Lo que dio bien
- **Piezas:** U-N7.8 y sus tres temas con su marca (L4163, L4195, L4312, L4412); T-N1.7.4 complementario; `Plantilla-ADR.md` con el mismo cuerpo que la de EJ-N12.24; plantilla con siete partes; RL-8 con los cinco tramos aprobados; línea del marco (L168) sin choque. Nada de más.
- **Ejemplo:** las cinco etiquetas con su commit, pruebas (5; 138+53; 176+67; 186, 90 y 8; 96 de 96 y 309), fechas, la corrida de las 04:54, HC-9.1 parcial y D1–D3, comprobados con `git show`. Sólo roles, sin nombres.
- **RL-8 frente a RL-4:** mismos cortes (16, 24, 32, 51, 60); no choca.
- **Láminas:** LG-03 (paso 9) y LG-01 (paso 12), abiertas: legibles.
- **Público:** 0 coincidencias de las cinco clases de términos privados y 0 palabras de bitácora en 2.808 renglones agregados.
