# Despacho de la fase 1151 (anexo de la carta 019) — BORRADOR (carta 030)

- Pieza: 03-Desarrollo-Tradicional. TR = BR/Guias/03-Desarrollo-Tradicional/Trazado.md (TR-G3 1.2). Una sola fase y un solo documento (TR §7). La guía no tiene código: `sdk_validado` «no aplica» (PL §10, criterio 3).
- **Capítulos** (TR §2), uno por archivo en BR/Guias/03-Desarrollo-Tradicional/; notas en …/Notas/:
  - U-N7.1 (cap. 1), U-N7.2 (2), U-N7.3 (3), U-N7.4 (4), U-N7.5 (5), U-N7.7 (6) y U-N7.6 (7): `U-N7.k.md`, con las siete partes;
  - el capítulo 8, «Las pruebas en la línea tradicional», sin id: `G3-Pruebas.md`, ancla `g3-pruebas`, con la forma de PL §11.3 (resumen, aplicación a la porción y remisión; 8.1 a 8.4, unos 2.000 cada una);
  - el capítulo 0, «Cómo leer esta guía» (`00-Como-Leer.md`), y `00-Frontmatter.md` (TR §7): esta es la única y última fase de la pieza (carta 019 §3).
- **Orden** (TR §8; lo hace cumplir el workflow):
  1. al abrir, en paralelo: U-N7.1, U-N7.2, U-N7.3, U-N7.5, U-N7.6, U-N7.7 y U-N7.4 (la guía 1 ya está escrita: U-N1.2, U-N1.5 y U-N1.9 con T-N1.9.4, en BR/Guias/01-Arquitectura-NET-Clean/);
  2. las mesas de escritura de U-N7.3 y U-N7.5 empiezan cuando terminó el ejecutor de U-N7.2 (EJ-N7.6);
  3. el capítulo 8, cuando terminaron los ejecutores de U-N7.3 y U-N7.4 (usa EJ-N7.7 y EJ-N7.9) y con la guía 2 escrita (la 1149, de la que esta fase depende);
  4. el capítulo 0 y el frontmatter, al final;
  5. U-N7.3 va primera en la cola de revisión: la espera la guía 6 (U-N12.2).
- Plantilla: PL 0.4 (fase 1216), con la carta 019 §5. MR 0.3 ya trae «Encuentro», «período», «tarea n del Plan» y los roles de Scrum: se remiten.
- DET = CT/ARTIFACTs/Temas/07-Desarrollo-Tradicional-Scrum.md (T07); N = CT/OUTPUTs/Bitacoras/Nucleos/07-Desarrollo-Tradicional-Scrum.md (N7 1.1). Contenido de Scrum desde `SG` (https://scrumguides.org/scrum-guide.html, November 2020), no desde el mapa (K9).
- El caso dado: BR/01-Marco-De-Referencia/Caso-De-Estudio.md (CDE 0.2.0, HC-1 a HC-9), citado por id (CDE §7).
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera. Rigen sobre la carta 019 donde choquen. Cada pregunta guía lleva su pista (línea 10), y cada paso que se manda reproducir, su orden (línea 11; aquí, el paso de la plantilla o del documento del ejemplo).
- **Fuentes:**
  - el Plan de Trabajo (`PA`, `PC`, `PG`) se cita como cualquier fuente (carta 019 §5, 01:59): las horas de los Encuentros (16, 32, 51 y 60 h), los seis puntos del terminado (`PA:L239`) y `PC:L100`, `L151-L152` dejan de ser condicionales (TR §9.2);
  - `LD/` (Lab-Documentos, público, @ `19fa5b9`; último commit en Metodologia-Agiles, `82b2fe1`) y `SG` se citan con revisión y fecha;
  - `IDEA` es privado: no se nombra (EJ-N7.5 pasa a propio, abajo);
  - `TDS` no se versiona: T-N7.1.1 y T-N7.1.4 van con ancla pública o como «criterio de esta guía».
- **Los ejemplos** son documentos, no código (TR §3.1): cada AC lleva `README.md`, el documento y `SALIDA.md`, sin `src/` ni `tests/`, en RG/Ejemplos/03-Tradicional/<carpeta>/ (vacía hoy). Cada uno entra en Ejemplos/README.md; no van a Ejemplos.sln.
- **Quién construye qué:**
  - el ejecutor de U-N7.2: EJ-N7.6 (AC, `EJ-N7.6-Descenso-Vial/`, el descenso de la línea B sobre E1 → E2, con los pasos «Épica» e «Incremento» que usan U-N7.3 y U-N7.5) y EJ-N7.5 (AC chico, ≤ 25 ktok, `EJ-N7.5-Idea-Y-Descubrimiento/`, propio, desde CDE §1 y §3; errata 2.1.3 §2);
  - el ejecutor de U-N7.3: EJ-N7.7 (AC, `EJ-N7.7-Historias-Tramo-Bacheo/`), que copia palabra por palabra HC-1 a HC-9 (TR §8, punto 1), ILUSTRATIVO en los datos;
  - el de U-N7.4: EJ-N7.9 (AC, `EJ-N7.9-Tareas-Por-Capa/`), con las capas de U-N1.2 por remisión;
  - el de U-N7.5: EJ-N7.8 (AC, `EJ-N7.8-Backlog-Priorizado/`): compromiso, Bloques y horizonte;
  - el de U-N7.7: EJ-N7.10 (AC, `EJ-N7.10-Gantt-Encuentros/`), `gantt` en mermaid;
  - el de U-N7.1: los E (EJ-N7.1, .2, .3, .4 y .11), con ruta y `git rev-parse`, sin correr nada; además convierte `CT/INPUTs/mapa-simple.bmp` en `RG/02-Mapa-Conceptual/mapa-simple.png` con el PIL del host (11.1.0, medido), sin push (Propuestas-Prerrequisitos-C, fila 14 a). La 1160 completa la carpeta;
- **`SALIDA.md` sin ejecución:** registra la verificación del documento contra la lista de su plantilla, campo por campo, con fecha y quién la hizo (TR §10, propuesta a PL §5.2). Lo que necesite un render (el `gantt`) va SIN VERIFICAR hasta que se capture.
- **`Plantilla-Historia-De-Usuario.md`** (TR §5): la escribe la mesa de U-N7.3, como archivo de trabajo en BR/Guias/03-Desarrollo-Tradicional/; los campos de capítulos posteriores llevan «se completa en el capítulo n». `Plantilla-Plan-De-Pruebas.md` es de la guía 2 (2.1.1): el capítulo 8 la aplica y remite.
- **Los nombres de LC-00** (`OUTPUTs/Laminas/LC-00-Conjunto/LC-00.def.json` 2.0, literales; LC-00 no se toca): B1 «Problema / Necesidad», B2 «Visión del negocio», B3 «Product Goal», B4 «Épicas», B5 «Historias de usuario», B6 «Tareas técnicas», B7 «Product Backlog», B8 «Sprint Backlog». La guía usa los de LG-03 (TR §6); el capítulo 0 da la equivalencia en una línea. B8 contradice `SG` (el subconjunto es el período; el Sprint Backlog va al paso 11): rige LG-03.
- **La línea C cambió** (quien pidió, 9/12 09:1x-09:3x; carta 028; errata 2.1.3 §1; `RN8` §5 y §8): la guía 5 enseña el SDD estándar sin el puente al descenso de Scrum. Las líneas «Con C» de cada capítulo ya no dicen que la historia baja a una spec: contrastan B con C por la tabla B ↔ C y remiten a la guía 5 por id de unidad, marcado para la etapa 6. La explicación de la lámina (capítulo 0) no describe el elemento 20 de LG-03 como bajada.
- **Imágenes:** ninguna; la fase no corre contenedores. Si un ejecutor necesita uno, BLOQUEO; si corre, con Gestion/herramientas/infra-db/correr-con-turno.sh y prefijo `guias-`.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-/PP-).
- **Decisiones de quien pidió:** ninguna de P-1 a P-7 toca la guía 3. P-2 (QGIS) toca a la 1150: con respuesta o con su plan B, T-N7.3.2 remite U-N9.1 y U-N9.2 por id igual. P-5: G4 sigue PROPUESTA con o sin respuesta: el umbral sale de la 1162.
- La revisión aplica G4 como lectura crítica (PP-2): no aprueba ni rechaza. Voz V-AGI (TR §8). Mira los pares vecinos de TR §9.5: historia y tarea; Daily Scrum y Review; hito y tarea.
- **Al terminar no queda nada encendido:** cada ejecutor corre `docker ps --filter name=guias-`, frena lo suyo y lo dice en una línea.
- Cotejo con TR §3 y §8 (borrador, 9/12 10:3x). Ejemplos por capítulo:
  - cap. 1: T-N7.1.2, EJ-N7.11 (E); T-N7.1.3, EJ-N7.1 (E) y EJ-N7.4 (E); T-N7.1.1 y T-N7.1.4, ninguno;
  - cap. 2: EJ-N7.6 (AC) en las tres; EJ-N7.5 (AC, antes E) en T-N7.2.1; EJ-N7.2 (E) en T-N7.2.2;
  - cap. 3: EJ-N7.6 (paso «Épica»); EJ-N7.5; EJ-N7.3 (E) y EJ-N7.7 (AC); EJ-N7.7 en T-N7.3.4;
  - cap. 4: EJ-N7.9 (AC) en las tres;
  - cap. 5: EJ-N7.2 (E) y EJ-N7.8 (AC); EJ-N7.6 (paso «Incremento») en T-N7.5.3;
  - cap. 6: EJ-N7.10 (AC) en las tres;
  - cap. 7: EJ-N7.1 (E, con la corrección de K9) en T-N7.6.1 a T-N7.6.3; EJ-N7.11 (E) en las seis;
  - cap. 8: sin ejemplos propios; EJ-N7.7, EJ-N7.9 y EJ-N5.6 (E, de la guía 2).

  Deja: `Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/` (etapa 4) y 02-Mapa-Conceptual/ (1160).

## Decisiones de la presidencia (9/12 10:5x), que rigen sobre lo de arriba

1. **Los nombres** (`G3-Pruebas.md`, `00-Como-Leer.md`) se confirman. **La plantilla** queda en `BR/Guias/03-Desarrollo-Tradicional/Plantillas/` hasta la cohesión, que la lleva a `RG/Guias/03-…/`, como en la guía 2.
2. **La `SALIDA.md` de un ejemplo de documento** registra lo que se verificó: la estructura, los campos de la plantilla, las remisiones por id y el `grep` que lo muestra. Dice que no hay ejecución. El render del `gantt` queda SIN VERIFICAR y se captura al publicar (1165).
3. **«SAER»** se nombra como lo nombra el Plan de Trabajo, que quien pidió habilitó a citar (9/12 01:59), con la cita corta y sin repo ni ruta.
4. **LC-00 B8 frente a `SG`:** va a la errata de LC-00, que aplica la cohesión (1163).
5. **El rediseño de la guía 5 (aprobado por quien pidió a las 10:55):** las líneas «Con C» de la guía 3 quedan como contraste, sin bajada a spec ni puente. La guía 3 no promete nada a la guía 5 (`TR` §4 se ajusta en el texto). El elemento 20 de la LG-03, que la hacía hermana de la LG-05, se corrige en la fase 1325, no aquí. La dependencia 1153 ← 1151 ya salió de la base.
6. **Sin contenedores:** la presidencia avisa a INFRA que se libera la reserva de CPU.
7. **La previsión** sigue en 1.370; el vigía avisa al 85 % del tope.
8. **El largo:** la guía 3 es de documentos y no trae código, así que sus secciones pueden quedar debajo del rango de la carta 026, línea 13, por diseño. La nota de cierre lo dice y da la medida real.
9. **`B-Tradicional/`** la construye la 1158, dueña de ID-2 (revisión cruzada de la 1245).

10. **`mapa-simple.png`:** esta fase deja en `RG/02-Mapa-Conceptual/` la copia en PNG de `CT/INPUTs/mapa-simple.bmp`, convertida con PIL. `INPUTs/` se lee y no se toca.
