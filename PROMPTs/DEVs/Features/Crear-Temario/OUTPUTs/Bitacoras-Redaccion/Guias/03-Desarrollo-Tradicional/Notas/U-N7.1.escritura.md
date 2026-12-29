# U-N7.1: notas de la mesa de escritura (fase 1151, 2026-12-09)

**Largo** (`wc -m`, por bloque): apertura 2.581 · T-N7.1.1 12.515 · T-N7.1.2 9.081 · T-N7.1.3 11.579 · T-N7.1.4 9.006 · total 44.762. T-N7.1.2 y T-N7.1.4 quedan bajo 11.000 (carta 026, l. 13): guía de documentos, sin código (decisión 8). Ninguna pasa de 30.000 ni tiene cinco definiciones.

**Evidencia nueva (E1, 2026-12-09):**
- EJ-N7.11 contra `SG`: `pdftotext` 25.03.0 del PDF (`d13496f`, en `82b2fe1`) frente a la página (`curl` 200, 34.943 bytes), por palabras: ratio 0,9668; difieren sólo índice, licencia, números de página y «onemonth». Las cinco frases citadas están en los dos. Cierra el SIN VERIFICAR de `TR` §9.1 para el texto.
- Ausencias en `SG` (página entera, sin mayúsculas): *waterfall*, *traditional*, *discipline*, *business analy*, *requirement*, *user stor*, *milestone*: 0. Control: *Product Owner* 23, *Sprint Review* 10.
- R1: se abrieron `SG`, IIBA (cita del BABOK, 200) y PMI (403: no se cita). Sin búsquedas web.

**Lo que `PL` no resolvió:**
- `TDS` no se versiona: las seis disciplinas, sus descripciones y las seis etapas van «criterio de esta guía». Sólo Análisis de Negocio tiene ancla oficial (IIBA). La tabla de etapas conserva las disciplinas de `TDS:L122-L144`, con glosa de Lean y DevOps.
- La revisión del PNG del mapa (`RG/02-Mapa-Conceptual/`, sin commit): comentario `etapa 6` en tres lugares; la pone la presidencia.
- EJ-N7.1 se cita como fuente en T-N7.1.2 y T-N7.1.4 (hito; «en paralelo», «se realimenta»), sin sumarlo a su cabecera, que fija el despacho. Si la revisión lo pide, va «EJ-N7.1 (ver T-N7.1.3)».
- La pregunta de T-N7.1.4 (`ART`) dice «tramo del recorrido»: lleva una línea que lo separa del tramo de ruta.

**V-NOV marcó y quedó:**
- «tradicional» con dos sentidos: los separa T-N7.1.3 (bloque 1, criterios y preguntas);
- «Encuentro» antes de definirse: glosa en T-N7.1.1;
- *Big Design Up Front*, *change request*, *sprint*, *backlog* y *lean*: glosados en su primer uso;
- las citas de `SG` en inglés llevan su traducción, que es nuestra, no la oficial.

**Decisiones técnicas (se avisan):**
- Marca partida en T-N7.1.1 (`TR` §10), con Software «se marca en las guías que enseñan sus prácticas».
- La línea «Con C» va sólo en T-N7.1.1 (carta 026, l. 7): contraste sin bajada, «no releva ni prioriza» (`Rediseno-N8` §2 y §5), remitida a U-N8.1 para la etapa 6.
- El Plan se cita textual (tareas 1 a 4, plataforma, incrementos, fases, Encuentros, ampliación) con su ancla en comentario; no va en «Fuentes», que lista sólo lo público.
- Parte 4 de T-N7.1.1 resuelve dos filas de cinco entregables, para no dar la evaluación de identificación.
- Se agregó la tabla «El caso con las dos miradas» (T-N7.1.3), como criterio de esta guía.
- No se escribió nada en `RG/`; no se corrió nada.
