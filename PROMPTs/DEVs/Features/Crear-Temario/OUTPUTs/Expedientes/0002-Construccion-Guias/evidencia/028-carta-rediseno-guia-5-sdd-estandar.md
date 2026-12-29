Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T09:2x-03:00
Quién: presidencia de la mesa

# Carta — el rediseño de la guía 5 sobre el SDD estándar de la industria (fase 1237)

**Qué es.** Quien pidió (el PO) pide rediseñar la guía 5, y lo que arrastre del temario, sobre el SDD estándar de la industria, con Spec Kit de GitHub como referencia. Lo que el temario 2.1 llama «criterio propio» de la línea C (el SDD de Lab-Documentos, `DOC-SDD`) es **el SDD del PO, no el estándar**. Va como errata 2.1.3 «por pedido del PO» y tiene que estar antes de la escritura de la guía 5 (fase 1153, hoy 18:45).

## 0. Corrección de quien pidió (9/12 09:3x, literal por Mi-Claudia; asentada a las 09:31). **Manda sobre todo lo que sigue.**

«si es así, "El SDD estándar, tal como lo plantea Spec Kit, es un flujo entre un desarrollador y su agente, por funcionalidad." la guia lo trata así, si qures armar esto "SDD se encaja dentro de un proceso" podes armar otra guia con la adaptación - sino vas desdibujar el concepto del sdd estandar / […] desconozco como se trabaja hoy en la industria con SDD y que ellos proponen para el desarrollo de equipo. hasta donde vi el SDD es como que fue pensado para un desarrollador contra maquina. […] ahora el SDD propone los spec - un espec puede ser asignado como issue a un desarrollador y otro spec puede ser asignado y desarrollado por otro desarrollador, capaz que la cosa va por ahí, vas a tener que buscar referencias para mejorar el material»

Así queda:
1. **La guía 5 enseña el SDD estándar puro:** un desarrollador con su agente, por funcionalidad, para el diseño y para las pruebas. **Sin el puente al descenso de Scrum,** que desdibuja el concepto. Siguen el mapa de la estructura (quién orquesta y las variantes) y la tabla de equivalencias con la línea B, como **contraste, no como integración**.
2. **Cómo trabaja un equipo con SDD va en una guía aparte** («la adaptación»), basada en referencias de la industria y académicas. Es alcance nuevo, con su propia fase, que no es esta. La guía 5 la nombra en una línea.
3. **La hipótesis de quien pidió** para esa guía: cada spec se asigna como un issue a un desarrollador distinto, que la desarrolla con su agente.
4. La lectura de Mi-Claudia sobre el equipo (§1, «SDD trabaja debajo de Scrum»; «los dos niveles de U-N8.0 siguen sirviendo») **queda retirada**: era una opinión sin fuente. La experiencia de quien pidió con su SDD y su CDD (agentes de IA que ejecutan Scrum) es contexto, no fuente.

5. **Un insumo de quien pidió (09:5x):** «pasale esto […] a la mesa que esta esutdiando el SDD: `CT/INPUTs/Equivalencia-Tracicional-Medologia-Tradicional-Vs-SDD.bmp`, el autor plantea ese esquema en su canal `https://www.youtube.com/watch?v=5HaOxAAA5qI`». Es un esquema del SDLC clásico frente al SDD moderno (lectura de Mi-Claudia, a confirmar mirando la imagen con Read):
   - planificación y estándares ↔ constitución del proyecto;
   - análisis de requisitos ↔ especificación (spec);
   - diseño ↔ plan técnico;
   - desglose de trabajo ↔ tareas;
   - implementación ↔ implementación con IA y revisión;
   - pruebas y QA ↔ validación contra la spec;
   - mantenimiento ↔ cambios iniciados en la spec.

   **Lo usan el rediseñador, para la tabla de equivalencias (compara con el SDLC por fases, no con Scrum: la mesa decide cómo la combina con la de B ↔ C), y la lámina.** Es material de un tercero: se cita con el canal y el video, verificando autor y fecha (la página del video, si se puede abrir). La guía arma su propia tabla y no reproduce la imagen. `INPUTs/` es de quien pidió: se lee y no se toca.

## 1. Lo que dijo quien pidió (literal, por Mi-Claudia, 9/12 09:1x a 09:2x)

- «mi idea es ir por este lado "Spec Kit y el curso arrancan de una funcionalidad: «quiero que el sistema haga esto», y de ahí sale la spec." y no por la visión de scrum»
- «hay dos lineas de desarrollo, como la tracional basada en scrum como la lamina que te pase, que en realidad reune muchas metologias en un solo cuerpo metodologico y el SDD standar, le digo standar porque el que seguramente encontraste en mis documentacion es el que arme yo»
- «cuando inicie en el tema, simplemente se me ocurrio tomar ese mapa que te pase y agregarle un orquestado con agentes y reglas, a eso le llame SDD y hice una versión evolucionada llamandole CDD»
- «como este es un grupo de desarrolles en formación, mi intensión ahora era basarme en lo academico y la industria, tomar el metodo tradicional condensado en ese mapa que te pase, como cuerpo base metologica para que ellos lo sigan, pero que les quede el equivalente en SDD bajo el estandar de la industria de hoy. mencionaste github (Spec Kit, de GitHub. De ahí salen los artefactos: la constitución, spec.md, plan.md y tasks.md) es intersante eso»
- «por eso vi necesario mencionar skill, agentes, prompts estructurados como primera parte o como guia complementaria»
- «es lamina del sdd dejamela como complementaria, me encanto, me sirve para mi propio SDD […] dejala continua - esta buena para mostrar varianes de SDD / yo que vos, haria la lamina de "C, SDD estándar de la industria:" y me la mostras, a ver como queda»
- «este concepto despues se aplica en diferentes ambitos como puede ser el desarrollo de un proyecto o para crear pruebas e3e - en cambio el mio esta solo enfocado a creación de proyectos»
- «la idea es que el grupo aplique tecnicas de la industria en el desarrollo de software basado en SDD usando los spec - tanto para el diseño como para luego los testeos»
- «el equipo no se va a salvar de tener que aplicar `mapa-simple` porque tiene que hacer las etapas de relevamiento de requerimiento, y planificar las tareas de desarrollos usando scrum»
- «quiero entender el sdd tradicional, porque no entiendo hasta ahora como funciona realmente, como hace un equipo de desarrollo para coordinar tareas y getionarlas, relevar requerimientos, e introducir nuevos requerimientos - me da a que el sdd tracional es para hombre-maquina - y no equipo / que opinas?»
- 09:23: «lo lindo de haberme hecho la lamina de mi SDD y si me planificas la del CDD tambien es que puedo hacer constraste para mostrarles a ellos y conversar de los temas». La lámina nueva tiene que poder ponerse al lado de la LG-05: la misma estructura de pasos, la misma caja de artefacto y el mismo estilo.

- Antes de las 09:25: «en SDD standard, prima mucho el tema de como construir los agentes, si hay un agente orquestador, - es como un mundo para el que viene desde afuera que necesita entender, como que tiene que haber un mapa de la estructura».
  - **Es un mapa de la estructura**, al principio de la guía 5 y en la lámina nueva, con sus capas: la persona; el agente o los agentes; los prompts estructurados y las skills que los guían; la memoria o constitución; los artefactos en el repo (`spec.md`, `plan.md`, `tasks.md` y el código); y, arriba, quién orquesta.
  - **Las variantes según quién orquesta** (propuesta de Mi-Claudia, a verificar):
    - en Spec Kit orquesta la persona, que corre los comandos con un agente del editor;
    - en Kiro, el flujo requisitos → diseño → tareas viene en el IDE;
    - en BMAD, un agente orquestador reparte el trabajo entre agentes con rol (analista, PM, arquitecto, SM, dev y QA). BMAD además toca la pregunta del equipo, y el temario ya lo fija en la guía 4 (bmad-method 7.2.1).

**La lectura de Mi-Claudia** (insumo, no decisión; el criterio es de la mesa):
- B y C son dos líneas;
- el SDD y el CDD del PO salen de la base de la guía 5;
- la guía 4 es la primera parte;
- una tabla de equivalencias B ↔ C;
- los specs sirven para el diseño y para las pruebas, E2E incluidas;
- Spec Kit es un flujo de una persona con su agente, por funcionalidad. En un equipo va encajado: Scrum decide qué y cuándo; SDD decide cómo se construye y se prueba cada historia; la coordinación pasa por el repo (spec, plan y tasks en su rama, revisados en un PR); un requerimiento nuevo es una spec nueva o un cambio de la que existe.

**Esa lectura es una hipótesis:** la mesa la confirma o la corrige con fuentes.

## 2. Rutas y siglas

Las de la carta 019. Además:
- `TR5` = `BR/Guias/05-Desarrollo-Con-SDD/Trazado.md`;
- `N8` = `CT/OUTPUTs/Bitacoras/Nucleos/08-Desarrollo-Asistido-IA-SDD.md`;
- `ART` §3.2 (L236-L250: las líneas B y C y su tabla) y §5.5 (L1068 en adelante: la guía 5);
- `LG5` = `OUTPUTs/Laminas/LG-05-Desarrollo-Con-SDD/` (`LEEME.md`, `LG-05.def.json` y `Generadores/lg05.py` con `verificar_lg05.py`);
- la carta 018 (`EXP2/evidencia/018-carta-laminas-como-pizarra.md`), que fija las láminas como pizarra;
- el molde, `OUTPUTs/Laminas/LC-00-Conjunto/insumos/mapa-simple-referencia.png`;
- `TR4` = `BR/Guias/04-Agentes/Trazado.md`, la guía 4, que es la primera parte;
- `TR2` = `BR/Guias/02-Pruebas/Trazado.md`, las pruebas.

Las notas van en `BR/Guias/05-Desarrollo-Con-SDD/Notas/Rediseno/`.

## 3. Los roles

1. **Investigador de Spec Kit (web; fuentes primarias, con fecha y revisión).** Lee el repositorio y la documentación oficial de Spec Kit en GitHub:
   - la versión vigente y su etiqueta;
   - el ciclo y sus comandos (constitución, specify, clarify, plan, tasks, analyze, implement y los que haya), uno por uno, con qué artefacto deja cada uno;
   - las plantillas de `spec.md`, `plan.md` y `tasks.md`: qué secciones traen, y si la spec trae escenarios de aceptación;
   - qué agentes soporta y si alguno corre con un modelo local;
   - qué dice de proyectos existentes y de cambios a una spec.

   Investiga también **quién orquesta** en Spec Kit, en Kiro y en BMAD (7.2.1, el de la guía 4), con sus fuentes, para el mapa de la estructura (§1).

   Lee también el artículo de Birgitta Böckeler sobre los niveles (spec-first, spec-anchored, spec-as-source), el curso de Panaversity que cita `ART` (`CURSO`) y, como contraste, una o dos herramientas más de SDD (por ejemplo, Kiro). Cada afirmación lleva su URL y su fecha; lo que no pueda abrir, SIN VERIFICAR. Escribe `Notas/Rediseno/SpecKit.investigacion.md`, de 9.000 caracteres como máximo.
2. **Investigador del SDD en equipo (web).** Su nota alimenta la guía aparte (§0.2), no la guía 5. Responde con fuentes la pregunta de quien pidió, y prueba su hipótesis (§0.3: cada spec como un issue para un desarrollador distinto; con qué herramientas, por ejemplo issues de GitHub asignados a una persona o a un agente): cómo coordina y gestiona tareas un equipo que usa SDD, cómo releva requerimientos, cómo entra uno nuevo, y si el SDD estándar es de una persona con su máquina y no de un equipo. Busca:
   - lo que digan Spec Kit, GitHub (blog y documentación), Böckeler y Thoughtworks;
   - experiencias publicadas de equipos;
   - cómo se combina con Scrum (el elemento del backlog y la spec; la rama y el PR; la definición de terminado y la constitución).

   Distingue lo que dicen las fuentes de lo que es inferencia. Escribe `Notas/Rediseno/Equipo.investigacion.md`, de 7.000 caracteres como máximo, con una respuesta corta al principio.
3. **Rediseñador (después de los dos investigadores).** Lee las dos notas, `ART` §3.2 y §5.5, `TR5`, `N8` §1 a §4, `TR4` §1 y §2 y `TR2` §1 y §2. Propone el temario nuevo de la guía 5 en `Notas/Rediseno/Rediseno-N8.md`, de 14.000 caracteres como máximo:
   - **el mapa de la estructura** (§1), al principio de la guía: las capas y las variantes según quién orquesta, con remisión a la guía 4, que construye los agentes;
   - las unidades y los temas, con su pregunta identificadora y su «qué es · qué no es». La guía arranca de una funcionalidad («quiero que el sistema haga esto») y sigue el ciclo estándar; la guía 4 es la primera parte (prompts estructurados, skills y agentes), y Spec Kit se muestra como eso empaquetado por paso;
   - la parte 2: los specs para las pruebas, E2E incluidas;
   - **nada del equipo dentro de la guía 5** (§0): una línea que remite a la guía aparte, A CONSTRUIR, y nada más;
   - la tabla de equivalencias B ↔ C, como contraste, sin puente al descenso de Scrum;
   - el lugar del SDD del PO: sale de la base, y queda como variante en la lámina complementaria (LG-05), sin enseñarse como estándar;
   - los ejemplos, con su estado (E, E\*, AC) y quién los corre. El motor de un agente con suscripción es una herramienta del pasante, nunca el motor de una aplicación (AJ-4);
   - qué arrastra: `ART` §3.2 (la línea C y su tabla), la guía 4 como primera parte, la guía 2 (pruebas desde la spec), la integración ID-2C (fase 1158), la variante C de U-N13.8 (guía 7) y las láminas;
   - las filas de la errata 2.1.3, con el cambio y su origen.

   Conserva lo que el temario ya tiene y sirve (la matriz criterio → prueba, la revisión): no rediseña lo que no hace falta. **Los dos niveles de U-N8.0 (el descenso de producto de B arriba y SDD abajo) son el puente que §0 saca:** salen de la guía 5 y van a la semilla de la guía aparte.

   Escribe además `Notas/Rediseno/Guia-Equipo.semilla.md`, de 5.000 caracteres como máximo, para la fase de la guía aparte:
   - las tres preguntas de quien pidió (cómo se coordinan y gestionan las tareas, cómo se relevan los requerimientos, cómo entra uno nuevo);
   - su hipótesis (§0.3);
   - lo que trajo `Equipo.investigacion.md`, separando las fuentes de la inferencia;
   - lo que sale de la guía 5 (los dos niveles de U-N8.0).
   - el alcance que suma quien pidió (09:3x): «en la segunda guia podes introducir como conformar los PR, sumar metodologias de gestin de las issues / pero busca referencias del standar de la industria». Es decir: cómo se arma un PR (tamaño, descripción, vínculo con la spec o el issue, revisión y criterios para aprobar) y cómo se gestionan los issues (plantillas, etiquetas, tableros, asignación y estados), con las fuentes que haya encontrado la investigación del equipo y las que falten buscar. **Sólo de GitHub** (quien pidió, 09:4x: «basate en github no mas - no gastes recursos en gitlab»).
4. **Refutador.** Contrasta `Rediseno-N8.md` con:
   - lo que dijo quien pidió (§0 y §1): ¿arranca de una funcionalidad? ¿es el estándar puro, de un desarrollador con su agente, y no el SDD del PO? ¿quedó afuera el puente a Scrum y al equipo?;
   - las fuentes de las dos investigaciones;
   - el Plan de Trabajo (las marcas PPS y la definición de terminado de `ART` §5.5).

   Busca afirmaciones sin fuente, ejemplos que no se pueden correr y huecos de cobertura. Escribe `Notas/Rediseno/Rediseno.refutacion.md`, de 5.000 caracteres como máximo, con hasta 12 hallazgos (P0 a P3).
5. **Aplicador.** Aplica o rechaza cada hallazgo en `Rediseno-N8.md`, con su motivo, y suma las filas de la errata a `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §1. Escribe `Notas/Rediseno/Rediseno.aplicacion.md`, de 3.000 caracteres como máximo.
6. **Constructor de la lámina (después del investigador de Spec Kit, en paralelo con el rediseño).** Hace la lámina «C · SDD estándar de la industria» como pizarra, en `OUTPUTs/Laminas/LG-05E-SDD-Estandar/`:
   - con la misma estructura de pasos, la misma caja de artefacto y el mismo estilo que la LG-05, para ponerlas lado a lado. Copia `lg05.py` y `verificar_lg05.py` a su carpeta, adaptados, y nunca edita `LG5/`;
   - lleva **el mapa de la estructura** (§1) como una zona propia;
   - el contenido es el ciclo de Spec Kit, desde la funcionalidad hasta la implementación y las pruebas, con lo que deja cada paso, con los textos de la investigación.

   Genera el SVG y los PNG, los verifica con el verificador y escribe `LEEME.md` como el de la LG-05. **La LG-05 no se toca:** queda como complementaria, «variante: el SDD del PO» (§1).
7. **Retrazador (después del aplicador).** Rehace `TR5` con el temario de `Rediseno-N8.md`, con las secciones y la forma de los trazados (§1 a §10). Antes copia el actual a `BR/Guias/05-Desarrollo-Con-SDD/Trazado-2.1.md`. La §6 nombra la LG-05E como lámina de la guía y la LG-05 como complementaria. Escribe `Notas/Rediseno/Trazado.aplicacion.md`, de 3.000 caracteres como máximo.
8. **Verificador (al final).** Comprueba:
   - que el `TR5` nuevo cubre cada tema de `Rediseno-N8.md`;
   - que la LG-05E nombra los mismos pasos que la investigación, con sus ids;
   - que nada del SDD del PO quedó como estándar, y que la guía 5 no trae el puente a Scrum ni el equipo (§0);
   - que en la lámina y en el trazado no se nombra infraestructura propia.

   Corrige lo que sea de forma. Escribe `Notas/Rediseno/Verificacion.md`, de 3.000 caracteres como máximo, con el veredicto CONFORME u OBSERVADA.

Nadie toca `ART`: la errata la aplica la cohesión. Cada rol termina con un texto de 3 líneas como máximo.
