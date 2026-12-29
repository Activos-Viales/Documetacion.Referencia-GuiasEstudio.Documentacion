# Resumen del material (Presentación 001, fase 1247)

Lector del material, carta 033 §1.2. Nota de trabajo: las anclas (`ART:L…`, `PLAN:L…`) quedan acá y no van a los entregables. `ART` es la 2.1.2 con la errata 2.1.3 sin aplicar todavía (`Bitacoras/Integracion-2/Errata-2-1-3.md`); donde chocan, manda la errata. Estado medido el 9/12 a las 11:08 sobre `BR/Guias/*/` y `CT/OUTPUTs/Laminas/*/`.

## 1. El mapa del conjunto

- **Siete guías y dos complementos, 91 unidades,** más dos fichas de hueco (H-1 y H-2, A CONSTRUIR) (`ART:L327`, `ART:L358-L366`).
- **Tres focos:** A, la arquitectura Clean en .NET (guía 1); B, el desarrollo tradicional (guía 3); C, el SDD (guía 5). Los demás derivan de ellos: pruebas (2), agentes (4), IA en la aplicación (6), móvil (7), entorno y mapas (`ART:L327`).
- **Son guías de consulta,** «ante un tema que traten»; la PPS quizás use el 20 % (`ART:L417`). Se ordenan por tema: 1 → 2 → … → 7, y cada una se apoya en las anteriores (`ART:L421`).
- **Un tema, un solo dueño:** las demás guías lo nombran en una línea y remiten (`ART:L369`).
- **La pizarra del conjunto es LC-00:** las guías como ciudades unidas por las rutas de lectura, el caso como un tramo de camino y el método de preguntas (`Laminas/LC-00-Conjunto/LEEME.md:L3`).
- **El hilo es el caso de estudio** (`BR/01-Marco-De-Referencia/Caso-De-Estudio.md`): un organismo vial que necesita conocer el estado de sus caminos; incrementos I0 a I7 (`ART:L1450`, `ART:L1468-L1480`).

## 2. Una línea por pieza

| Pieza | Pregunta que abre (trazado §6) | Pizarra | Estado hoy |
| --- | --- | --- | --- |
| Guía 1 · Arquitectura .NET Clean | «¿Dónde va cada pieza del alta de un tramo, y quién puede depender de quién?» | LG-01 | **Escrita:** 37 capítulos, revisados y aplicados; quedan corridas de costura (fase 1324) |
| Guía 2 · Pruebas | «¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio?» | LG-02 | **Trazada** (escritura, fase 1149) |
| Guía 3 · Desarrollo tradicional | «¿Qué problema queremos resolver?» | LG-03 | **Trazada** (1151) |
| Guía 4 · Agentes, orquestación, skills y memoria | «¿Qué piezas hacen falta para que un asistente consulte un tramo y anote un bache por mí, y dónde pone esas piezas cada marco?» | LG-04 | **En escritura** (1152): 4 de 6 capítulos (faltan U-N11.4 y U-N11.6) |
| Guía 5 · Desarrollo con SDD | «Quiero que el sistema haga esto: ¿cómo lo llevo, con mi agente, a un código que cumple la spec?» | LG-05E 1.2 (LG-05, complementaria) | **Trazada de nuevo** sobre Spec Kit 1.4.9 (1237 y 1244); escritura, 1153 |
| Guía 6 · Capa de IA | «¿Hace falta un modelo?» | LG-06; la del ecosistema de IA local está en concepto | **En escritura:** 1 de 9 (U-N12.3, el ecosistema local con Compose); el resto, 1154 |
| Guía 7 · Móviles con UICascaron | «¿Cómo anota la cuadrilla un problema del camino sin señal, y cómo llega a la oficina sin perderse ni repetirse?» | LG-07 | **Trazada**; partida en 1155 y 1180, y la segunda espera al framework |
| Complemento · Entorno | «¿Cómo hago que el sistema que construimos tres personas levante igual en una computadora que nunca lo tuvo?» | LG-ENT | **En escritura:** 5 de 6 (falta U-N6.6, 1150) |
| Complemento · Mapas y GIS | «¿Sólo mostrar dónde está, o también gestionarlo por su ubicación?» | LG-MAP | **Trazada** (1150) |

Las pizarras de las guías son borradores 2.0 para que las revise quien pidió; la LG-05E va por la 1.2. Las preguntas salen de los trazados: G1 L349, G2 L152, G3 L154, G4 L157, G5 L219, G6 L177, G7 L144, Entorno L191 y Mapas L177.

**Lo que falta en las láminas.**
- **El ecosistema de IA local** tiene el concepto en `BR/Guias/06-Capa-IA/Notas/Lamina-Ecosistema.concepto.md`, con 12 elementos y su boceto. Todavía no está en la LG-06 (0 coincidencias en su `.def.json`): lo suma la fase 1325 (carta 035 §2).
- **La lámina del CDD no existe:** quien pidió la quiere planificada (carta 028, 09:23).

## 3. Las dos líneas de desarrollo y la serie de contraste

Las dos líneas construyen la misma arquitectura de la guía 1 (`ART:L238`).
- **B · tradicional (guía 3), con el lenguaje del mapa-simple:** problema → visión → Product Goal → épica → historia → tarea → backlog → Sprint → incremento → hito (`ART:L240`). Quien pidió: «el equipo no se va a salvar de tener que aplicar `mapa-simple` porque tiene que hacer las etapas de relevamiento de requerimiento, y planificar las tareas de desarrollos usando scrum» (carta 028 L40).
- **C · SDD estándar de la industria (guía 5, Spec Kit 1.4.9):** parte de una funcionalidad («quiero que el sistema haga esto») y pasa a la spec, el plan, las tareas, el código y las pruebas. Es una persona con su agente, por funcionalidad; arriba va el mapa de la estructura, que dice quién orquesta (errata 2.1.3 §1; `LG-05E/LEEME.md`). Quien pidió: «la idea es que el grupo aplique tecnicas de la industria en el desarrollo de software basado en SDD usando los spec - tanto para el diseño como para luego los testeos» (carta 028 L39). La guía 4 es su primera parte: agentes, skills y prompts estructurados.
- **Lo que queda igual en las dos:** el esqueleto, el entorno, el contrato, la definición de terminado y los datos sintéticos (`ART:L250`). Lo que cambia se ve en la tabla B ↔ C, que la errata rehace como contraste.
- **El equipo con SDD:** es una guía aparte, «SDD en equipo» (fase 1239, sin fecha), con su semilla en `05-…/Notas/Rediseno/Guia-Equipo.semilla.md`. Hoy no hay fuente que diga cómo se reparte el SDD entre varios.
- **La serie de contraste:**
  - LG-05E 1.2, el estándar, con el árbol del proyecto;
  - LG-05, «variante: el SDD de quien pidió», complementaria;
  - la del CDD, que todavía no existe.

  Las tres comparten los pasos, la caja de artefacto y el estilo, para ponerlas lado a lado (carta 028 §1).

## 4. Qué lee cada pasante y en qué orden

**Todos (RL-1 y RL-4).** Entran por el caso y siguen la ruta de la PPS, por tramos de horas del Plan en su corte T-22, que es provisional (`ART:L429`, `ART:L450-L457`):
1. **base:** C# (U-N1.0) y Git (U-N6.1);
2. **T1–T2:** guía 3, U-N7.1 a U-N7.3, con Mapas U-N9.1 y U-N9.2;
3. **T3:** guía 1, el comparativo, Clean, el arranque de .NET, los ADR y el diccionario;
4. **T4:** Scrum (U-N7.5 a U-N7.7) y pruebas (U-N5.1 y U-N5.6);
5. **T5:** Entorno (U-N6.2 y U-N6.3) y el esqueleto de punta a punta;
6. **T6–T7:** la persistencia, la API, la identidad, el panel, U-N6.4, U-N6.5 y U-N5.4;
7. **T8:** usabilidad (U-N4.7, U-N5.7);
8. **T9–T10:** la guía de instalación.

No hay fuente para fijar horas por unidad (`ART:L442`).

**Por porción.** Los incrementos del caso: A, tramo con superficie (I2); B, bacheo con catálogo (I3); C, niveles de acceso y autor sin suplantación (I4) (`ART:L1474-L1476`; porciones y referentes en `PC:L275-L277`).

**[INFERENCIA DEL LECTOR, a confirmar]** Cada referente reforzaría la pieza de su tema:
- A, contenedores → complemento Entorno;
- B, pruebas → guía 2;
- C, datos y seguridad → N2 y N3 de la guía 1.

**Si toman la línea C:** guía 4 (U-N11.1 a U-N11.3) y después guía 5. Para la PPS es «sin fuente en el Plan» (`ART:L477`), y la errata marca T-N8.0.5 como esencial. Las guías 6 (RL-3) y 7 (RL-6) quedan fuera del compromiso de 60 h: N13 es opcional, y N12, sin fuente en el Plan (`ART:L434`, `ART:L496-L497`).
