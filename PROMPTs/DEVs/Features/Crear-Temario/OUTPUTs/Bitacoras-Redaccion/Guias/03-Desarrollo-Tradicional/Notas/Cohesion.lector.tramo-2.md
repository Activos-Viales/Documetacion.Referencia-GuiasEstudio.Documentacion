# Cohesión · lector · guía 3, tramo 2 de 2 (1163)

Leído como el pasante: U-N7.5, U-N7.7, U-N7.6 y G3-Pruebas. Antes: `TR` §1, §2 y §4, `PLAN` §4.2, Aplicacion-Cruces, Pendientes-Presidencia-G3 y Costura.barrido §5. Sin editar.

| # | Tipo | archivo:L | Cita | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | NE (contradicción) | U-N7.5:L446; U-N7.7:L67 frente a U-N7.6:L98, L191, L541 | «1.º \| 1 a 9 (compromiso) \| Encuentro 3»; «HC-9 … va al período del Encuentro 4»; «No es este Encuentro» | Un solo criterio, el de U-N7.6:L108. Alinear la fila del 1.º y las filas E4 |
| 2 | PAR (contradicción) | U-N7.7:L459 frente a U-N7.6:L437-L442 | «empecé el bacheo por la capa de dominio»; «el bacheo en el dominio y en la aplicación … que A confirme» | Es la misma nota, la de B a las 41 h, en dos estados distintos: o un solo estado, o otra hora |
| 3 | VOC | U-N7.7:L10, L55; U-N7.6:L412, L483 | «registro de avance» / «nota de cierre», «La incidencia al día es el punto 6» | Un solo nombre, «registro de avance» (Plan, Anexo I); la incidencia es donde se escribe |
| 4 | VOC | U-N7.5:L403, L480; G3-Pruebas:L123 frente a U-N7.7:L80 y `MR` §5 | «etapas I0 a I7», «la etapa I4»; «incremento I1» | Usar el término del marco, «incremento I-n del caso», distinto de «n.º incremento del Plan» |
| 5 | VOC | U-N7.5:L29, L447 frente a U-N7.6:L69, L188, L538, L540, L648 | «Encuentro de ampliación 1»; «Ampliación 1» | Un solo nombre, al glosario |
| 6 | VOC | U-N7.7:L189, L366 | «en adelante SG» | «la Scrum Guide», como en U-N7.5:L54 y U-N7.6:L45 |
| 7 | NE | U-N7.7:L53, L78, L231-L250, L431; U-N7.6:L530, L580 | «Horas de la Fase 3», «section Fase 1» | Las fases del Plan no se definen en `MR` §9 ni en la guía: `grep 'Fase [1-4]'` en 00-Como-Leer y U-N7.1 a U-N7.4 sólo da U-N7.1:L200, y sin definir. Una línea en el primer uso, al glosario |
| 8 | NE | U-N7.5:L328, L374 | «estimada en Story Points» | Una glosa: unidad relativa de esfuerzo |
| 9 | NE | G3-Pruebas:L132 | «qué es TT-1» | «TT-1, el esqueleto (U-N7.4:L114)» |
| 10 | REP | U-N7.5:L431-L438 (el dueño es U-N5.6:L589-L594, T-N5.6.3) | los seis puntos, al pie de la letra | Nombres cortos, como en G3-Pruebas:L117-L124, y remitir (Cruces, R9) |
| 11 | PAR | U-N7.5:L454 y G3-Pruebas:L115-L126 | «aceptadas y no terminadas» | U-N7.5 lo dice en una línea y remite a 8.4 |
| 12 | PAR | U-N7.5:L78, L292, L425; U-N7.6:L77, L194, L297, L426, L544, L654 | «tabla B ↔ C de la guía 5 (U-N8.1)» | Ya está en el barrido §5. Dejar «C1: contraste en U-N8.1» |
| 13 | PEND (dec. 13) | U-N7.5:L78, L292 | «(SDD) estándar de la línea C»; «del SDD estándar» | Vigente: pasa a «SDD (Spec Kit)». Lo hace el aplicador (despacho §3) |
| 14 | PEND | U-N7.7:L94, L162, L366, L387, L533 | el enlace de mermaid 5 veces; «consultada el 2026-12-09» 3 veces (H11) | Vigente: la cita entera una vez, en T-N7.7.1, y en las demás «ver T-N7.7.1», como hace U-N7.6 |
| 15 | PEND | U-N7.6:L10 | «documentación y registro de avance al día» | Vigente: va la cita literal de U-N7.7:L10 |
| 16 | PEND | G3-Pruebas:L88; `02-Pruebas/Plantillas/Plantilla-Plan-De-Pruebas.md`:L19 | «historias del período» | Vigente en la plantilla, que es de la guía 2; la 8.3 ya dice «compromiso» |
| 17 | PEND (corrida) | G3-Pruebas:L33-L35, L113 | «no tienen vista en rojo … SIN VERIFICAR» | Vigente; ya figura en `Cohesion/Corridas-Pendientes.md`. No se toca aquí |

**REM: no hay ninguna rota.** Los cuatro capítulos tienen 60 ids `](#…)`. Para cada uno corrí `grep -rl 'id="<id>"' Guias/ 01-Marco-De-Referencia/`, y cada uno aparece en un solo archivo. En el cuerpo, sin los comentarios, de V1 sólo aparece la #13. ID-1 e I5 (la 1397) no aparecen. Las tres SIN VERIFICAR (macOS, `gantt` y TC-203 a TC-207) tienen su motivo.

**Los tres más graves**
1. #1: el pasante no puede saber si HC-9 entra en el Encuentro 3 o en el 4.
2. #2 y #3: la misma nota de cierre aparece con dos estados y tres nombres.
3. #7: «Fase n» se usa en el `gantt` y en las citas del Plan sin que nada la defina.
