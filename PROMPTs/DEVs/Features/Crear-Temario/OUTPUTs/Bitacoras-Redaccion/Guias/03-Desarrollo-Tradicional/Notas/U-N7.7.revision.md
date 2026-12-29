# U-N7.7: notas de la mesa de revisión (fase 1151, 2026-12-09)

Voces: V-AGI (especialidad; no escribió), V-EDL y V-NOV. `FPT` @ `fbc6653` (repo `e8efd8c`).

**Contraste.**
- Plan: §2.5, tarea 4, §7 con la Figura 2, Anexos B, D.1, D.2, D.4, F e I. Las citas coinciden, salvo H2.
- Mapa: R5 L75 (`t10`) y ENM-B L209.
- `curl` 200 el 9/12: mermaid *Gantt* (178.463 B; página 12.4.1), las cuatro citas están; SEBoK *Milestone* y *Risk* (v. 2.15), las tres citas están; `SG` (34.943 B), la cita está y `grep -ic milestone` da 0.
- Salidas pegadas (verificaciones 2 a 5) iguales a `SALIDA.md`.
- Anclas `mr-*`, `cde-historias`, `t-n7-6-4` y `02-Mapa-Conceptual/mapa-simple.png` existen.
- El Plan se nombra sin repo ni ruta (carta 019 §5).
- **Sin P0.**
- «Con C» como celda C1, sin remisión a la guía 5: lo sostienen N7 §4 («con C no cambia nada») y la carta 026, l. 7.

**G1/G2:** pasan, salvo H1, H3 y H4. Que el mermaid sea válido queda SIN VERIFICAR: no hay render y esta fase no corre contenedores.

**G4 (V-AGI, lectura crítica):** hito y tarea se separan en los dos sentidos (el «qué no es», el anexo y el error 2). Hito y Review se separan en T-N7.6.5. No se aprueba ni se rechaza.

## Hallazgos

**H1 · P1 · T-N7.7.2, parte 4 («La comprobación de las horas», paso 5 y «tiene que dar 60»), parte 6 (fila 2) y lista (l. 357).** El programa de `SALIDA.md` suma una lista fija de ids (`f1…b0,b1,b2,rs,t9,t10`). Lo probé con python3 3.13.5, sobre copias:
- con los ids propios `c0` a `c2` → `KeyError: 'b0'`;
- con un plan válido de cuatro barras propias → «57», aunque `m3` cae a las 51;
- con `b1` `after t5b` (barras solapadas) → «60», aunque `mb` cae a las 42 y `m3` a las 48.

Falla con planes buenos y deja pasar uno malo.
→ Criterio: cada hito cae en la hora de su rótulo («· NN h») y `m4` cae en 60. El programa lo compara, o suma por sección sin «Otra porción». **Pendiente de corrida** (programa nuevo en `SALIDA.md`). Hasta entonces, la guía no manda a «dar 60» para otra porción.

**H2 · P2 · T-N7.7.3, parte 4, párrafo bajo el registro.** «a sus horas» (Anexo D.2) no es literal: `FPT:L1870` dice «(sus horas 37 a 39)».
→ Citar literal o sacar las comillas.

**H3 · P2 · T-N7.7.2, parte 4 («`after` dibuja la dependencia»); T-N7.7.3, parte 2 (el `after` «apunta») y puntos clave («se dibuja con `after`»).** La página de mermaid leída describe `after` sólo como inicio: «the start date of the task will be set according to the latest end date of any referenced task». «dependenc» aparece 0 veces y «arrow», sólo en el menú. En lo leído, nada sostiene que se dibuje una flecha, y el novato la va a buscar.
→ «La barra empieza donde termina el hito; la dependencia se ve por la posición y se escribe en la tabla».
Lo mismo en `README.md` y en la línea 98 del plan (`RG/`): para la presidencia.

**H4 · P2 · `SALIDA.md` de EJ-N7.10 (despacho, l. 31 y decisión 2).** Hay casillas de las listas sin verificación registrada:
- la hora en el rótulo de los contrastes 36 y 45 (la verificación 6 mira sólo los Encuentros);
- «Qué se comprueba» en cada hito;
- la fila D- de cada `after` a otra porción;
- el efecto, la mitigación y el hito de cada riesgo.

Tampoco registra la versión de Python, y la orden `< simular.py` del capítulo no es la registrada (carta 026, l. 11).
→ **Pendiente de corrida:** las verificaciones 10 a 12, con `python3 --version` y la orden del capítulo.

**H5 · P2 · T-N7.7.1, parte 5, pregunta 3.** «¿Qué hito te avisa primero…?» admite tres respuestas: 32 (R-2 se mira a las 32, 36 y 45 h), 39 (R-1, D-4) y 45 (la pista, fila E2).
→ «¿Qué contraste es propio de la porción B, y qué pasa si no se sostiene?», o una pista que acepte la serie.

**H6 · P3 · V-NOV.** Hay términos usados antes de explicarse, o que no se explican:
- «reserva» se usa en la parte 2 de T-N7.7.1 y se explica en la parte 4. El Anexo I del Plan la define así: «Horas de la Fase 3 sin tarea asignada de antemano, dos por practicante…».
- «esqueleto» y «patrón común contra la entidad de ejemplo» no se explican. Están en `MR` §5, I1.
- `gantt` y mermaid se usan en la apertura y en T-N7.7.1 antes de la parte 2 de T-N7.7.2.

→ Una frase en el primer uso, o la remisión a [§5](#mr-incrementos)<!-- etapa 6 -->. «Reserva», al glosario común.

**H7 · P3 · T-N7.7.1, parte 2, bloque 1.** La cita «Es un concepto de gestión de proyectos» está cortada. En `t10` sigue «PMBOK, PRINCE2, metodologías tradicionales».
→ Marcar el corte con […] o citarla entera, que enlaza con T-N7.1.1.

**H8 · P3 · T-N7.7.3, parte 2, bloque 2.** SEBoK atribuye la definición de riesgo a «DAU, 2003» (*Risk Management Guide for DoD Acquisition*), y habla de «program». El texto dice que la toma «de la gestión de riesgos de proyectos».
→ «(DAU, 2003)», como en las citas de hito (PMI, IEEE).

**H9 · P3 · T-N7.7.2, parte 3, E7.** «tarea 4 (horas 25 a 32)»: ese es el tramo de las tareas 3 y 4, y la tarea 4 tiene 2 h (`FPT:L633`).
→ «en la tarea 4, dentro de las horas 25 a 32».

**H10 · P3 · T-N7.7.3, parte 5, «¿Cuándo no aplica?».** La respuesta dice que lo común «no lleva una dependencia por cada compañero» y después que D-1 a D-3 «se escriben».
→ «Se escriben porque cierran fases comunes, aunque B no pueda hacer otra cosa; no aplica a lo que no espera a nadie».

**H11 · P3 · carta 026, l. 5 y 6.**
- El enlace completo de mermaid se repite en T-N7.7.3, parte 2.
- La fecha de consulta va en las tres «Fuentes».
- El capítulo no dice qué versión del Plan usa (corte T-22, `MR` L258: «sus horas valen sólo en ese corte»).

→ Nombrar el corte una vez, en la apertura («Datos»). Lo demás, como la presidencia lo aplique en la cohesión, porque `PL` §5.2 pide la fecha por sección.

Largo: no se suma texto (l. 12).
