# LG-03 2.0 · Revisión (pizarra)

Fase 1187 (0d-bis), carta 018 §3, revisor. 2026-12-08. La revisión de la 1.1 está en `version-1.1/Revision.md`.

## Lo que se corrió y se miró

- `verificar_lg03.py` con `LG03_PRIVADOS` (hosts, MyAI, PushDispatch, IA.Knowledge.Base, el sistema del organismo): **VERDE en los 12 controles**. Salida: 33 ids, 30 temas, 15 pastillas, 360 textos, 44 cajas y 56 líneas.
- `grep` en la definición y el SVG: nada privado y ninguna URL salvo el espacio de nombres del SVG.
- La imagen se miró entera (`LG-03-pantalla.png`, 2.400 × 6.317) y por recortes: `recortes/rev-paso7-centro-derecha.png`, `recortes/rev-paso4-ramas.png` y `recortes/rev-impresion-paso3-izq.png`. Se comparó con `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`.
- **Legible:** el cuerpo es de 22 px o más en pantalla y no hay textos pisados. **Cobertura:** 7 de 7 unidades, 26 de 26 temas y las 4 secciones del capítulo 8.

## ¿Lo entiende un novato que la recorre de arriba abajo?

**En lo grueso, sí.** La frase del arco, «Cómo leer esta pizarra» y los ocho pasos con su caja central cuentan la guía entera, del problema a la realimentación. Se pierde en tres lugares:
- las preguntas de cada artefacto no están (H1);
- el ejemplo del problema se lee como una solución (H2);
- la rama de los análisis está dibujada en un orden que contradice su texto (H3).

## Hallazgos

**H1 · P1 · Faltan las preguntas de cada artefacto.**
- Evidencia: `grep -c` en `LG-03.def.json` da 0 para «¿Qué problema queremos resolver?», «¿Qué producto imaginamos…», «¿Cuál es el gran objetivo…», «¿Qué grandes capacidades…», «¿Qué subconjunto…», «¿Qué valor concreto…», «¿Cómo vamos hacia…» y «¿Qué resultado dio…».
  - El trazado §6 define «los quince pasos, pregunta y pastilla». Su pregunta de entrada es «¿Qué problema queremos resolver?», y no está.
  - `ART` §5.3.1 trae una tercera columna con la pregunta de cada tema (`ART:L998`, `L999`, `L1005`, `L1014`, `L1015`).
  - El mapa-simple pone una pregunta junto a cada artefacto: «Paso 1: Problema · ¿Qué problema queremos resolver?».
  - Según el §6 del trazado, los pasos comunes preguntan lo mismo en LC-00 y en LG-05. Sin estas preguntas, la pizarra pierde ese lenguaje común.
  - R2: el control «pastillas» compara sólo el texto del artefacto. Una lámina sin ninguna pregunta lo pasa.
- Dirección: poner la pregunta de `ART` (columna 3) bajo cada tema, o la del §6 junto a cada pastilla, en gris y a 22 px. Sumar al verificador un control que compare las 15 preguntas contra el §6.

**H2 · P2 · El problema se lee como una solución.**
- Evidencia (paso 2):
  - a la izquierda, «Problema T-N7.2.1: «Reemplazar el sistema actual por un sistema web propio…» · no es la solución»;
  - a la derecha, «El problema, según el Plan de Trabajo: «Reemplazar…»».
  - El texto sale literal de `ART:L998`, pero el novato lee una solución con la etiqueta de problema, junto a la advertencia «no es la solución».
  - El mapa-simple da un dolor como problema: «Los reclamos llegan por teléfono y se pierden». La propia pizarra ya tiene uno en el paso 1: «por qué hoy se pierden los datos de los tramos».
- Dirección: conservar la línea de `ART` y sumar a la derecha un malo frente a bueno, con su ILUSTRATIVO:
  - «Lo que pide el Plan (una solución)»;
  - «El problema (un dolor): se pierden los datos de los tramos».

**H3 · P2 · La rama de los análisis contradice su texto.**
- Evidencia (`recortes/rev-paso4-ramas.png`):
  - en el centro, Historia con criterios → [Análisis funcional | Análisis técnico] → Tareas por capa. Dice que los dos análisis vienen después de la historia y que ambos dan tareas;
  - el texto dice «Ocurren en paralelo · no es una fase posterior» y «Mientras se escriben las historias…» (`ART:L1005`);
  - en el mapa-simple, del análisis funcional salen las historias y del técnico, las tareas técnicas.
  - Además, las dos cajas explicativas de la derecha llevan ILUSTRATIVO, cuando no son ejemplos: explican un concepto.
- Dirección:
  - abrir la rama a la altura de Funcionalidades → Historia: el funcional alimenta la historia y el técnico, las tareas, con un rótulo «en paralelo»;
  - sacar el ILUSTRATIVO de las cajas que no son ejemplo, o dejar una sola de las dos ramas dibujadas.

**H4 · P3 · El Encuentro 3 no se ubica en el gantt.**
- Evidencia: en el paso 6, los rombos no llevan número (D7). En el paso 7 se lee «Sprint Review · Encuentro 3» y «En la Review (Encuentro 3)», y el novato no sabe cuál de las cuatro horas es.
- Dirección: si `ART` ancla la hora del Encuentro 3, numerar ese rombo. Si no, poner en la caja del gantt la nota «la Review es el Encuentro 3 (`ART:L1015`)», sin inventar la hora.

**H5 · P3 · Una remisión se explica.**
- Evidencia (paso 4): «→ complemento de entorno, U-N6.1: cada tarea viaja en una rama corta con revisión». La carta 018 §1.9 pide etiquetas «sin explicarlas».
- Dirección: dejar «→ complemento de entorno, U-N6.1». Si la idea se quiere mostrar, que vaya como nota aparte.

**H6 · P3 · El plan por horas parece un artefacto de la cadena.**
- Evidencia: la flecha continua baja Product Backlog → Plan por horas (gantt) → Período (Sprint). El riel del trazado (§6, elemento 18) y el mapa-simple, con sus Milestones al costado del eje, tratan los hitos como algo que no es trabajo.
- Dirección: dejar el gantt en el paso 6 y conectarlo a trazos o de costado, y que la flecha del eje pase del backlog al período.

## Lo que no tiene hallazgo

- **Lo privado:** limpio. El nombre del sistema del organismo se reemplazó, como se declara.
- **Lo inventado:** los ejemplos llevan ILUSTRATIVO, y los que no lo llevan citan el Plan (D8, condicional).
- **Molde:** arco, pasos con pregunta, caja monoespaciada, ejemplos entre comillas, notas «qué no es», malo frente a bueno, listas en cajas, lazo «se realimenta» y remisiones.
- **Lo que decidió quien pidió:** P4 (disciplinas sin etapas), P5 (las pastillas en la caja central) y la bajada SDD desde la pastilla 11, todo cumplido.
