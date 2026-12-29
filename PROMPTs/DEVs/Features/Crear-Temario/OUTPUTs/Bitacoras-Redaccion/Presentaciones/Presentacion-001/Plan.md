# Plan de la Presentación 001 (para que lo vea quien pidió antes de desarrollarla)

Presidencia de la mesa de Activo-Viales, 9/12/2026. Lo pidió quien pidió hacia las 10:3x, por Mi-Claudia. **No se desarrolla hasta que lo vea.** Se hace después de las tareas en curso de la construcción, en fases que fecha INFRA.

## 1. La reunión

- **Dos horas con los pasantes.** Primero, contarles todo el material; después, hablar del proyecto que tienen que desarrollar.
- **El público:** programadores noveles, con C# básico y quizás algo de Java Spring y de React. Sus máquinas: Ryzen 5, 16 GB y Radeon.
- **La agenda tentativa,** por bloques (la ajusta el guion):

| Tiempo | Bloque | Láminas |
| --- | --- | --- |
| 0:00-0:10 | Qué es el material y para qué sirve | Portada; LC-00, recortada |
| 0:10-0:25 | El mapa del conjunto y las rutas: qué lee cada uno y en qué orden | LC-00; una lámina nueva de rutas |
| 0:25-1:05 | Una línea por pieza: guías 1 a 7, Entorno y Mapas | Un recorte de cada pizarra |
| 1:05-1:20 | Las dos líneas de desarrollo: la tradicional (mapa-simple) y SDD con Spec Kit, con la serie de contraste (LG-05E, LG-05 y la del CDD) | Mapa-simple; LG-05E; LG-05 |
| 1:20-1:30 | El entorno, con la IA local (guía 6) | La lámina del ecosistema de IA local |
| 1:30-1:40 | Pausa | — |
| 1:40-1:55 | El proyecto, según el Plan de Trabajo de la PPS: alcance, incrementos, definición de terminado y entregables | Una lámina nueva del proyecto |
| 1:55-2:00 | Cómo siguen: los dos planes de ejecución en Jira y el circuito de fallas y dudas | Una lámina nueva que compara los dos planes |

## 2. Los entregables

En `RG/Presentaciones/Presentacion-001/`, la carpeta que creó quien pidió:
1. **`Guion.md`, para quien expone** (quien pidió, 10:3x: «yo con eso me junto con los pibes y con ese material me apoyo para contarles y mostrales todo el material y trabajo que tienen que hacer»). Por bloque dice qué mostrar (la lámina, por nombre), qué decir, en frases que se pueden leer en voz alta, y cuánto tiempo lleva. Trae la agenda arriba.
2. **`Plan-Ejecucion-Tradicional.md`:** Scrum según el mapa-simple. Lleva épicas, historias con sus criterios, sprints y tareas del proyecto, y un **`Plan-Ejecucion-Tradicional.csv`** para importarlo en Jira.
3. **`Plan-Ejecucion-SDD.md`** (los dos planes son lo que se muestra en la parte del trabajo que tienen que hacer): SDD con Spec Kit. Las funcionalidades como specs, con su plan y sus tareas, llevadas a Jira, y su **`Plan-Ejecucion-SDD.csv`**. Los dos planes salen del mismo proyecto y del mismo alcance, para compararlos, con una tabla al final.
4. **`Laminas/`, para proyectar:** se eligen de las que existen (LC-00, las pizarras y la serie SDD), recortadas para proyectar, más tres nuevas: las rutas, el proyecto y la comparación de los dos planes. Cada una en PNG con su `.def.json` y su generador, como las demás.

Los CSV siguen el formato que documenta Atlassian para importar a Jira: el tipo de issue, el resumen, la épica o el padre, el sprint y los puntos.

## 3. Lo que hay que revisar

- **El Plan de Trabajo de la PPS:** el alcance, los incrementos, la definición de terminado y los entregables. Quien pidió aclaró que los planes de trabajo pueden quedar a la vista en lo público.
- **El material:** el temario 2.1 con la errata 2.1.3, los trazados, los capítulos escritos y las pizarras.
- **Jira:** cómo se importan y se administran las épicas, las historias, las subtareas y los sprints, con la documentación oficial de Atlassian y la regla de evidencia (carta 019 §6).

## 4. Cómo se hace (fases para INFRA)

| Fase | Qué hace | ktok | Reloj |
| --- | --- | --- | --- |
| **P1 · Insumos** | Un lector del Plan de Trabajo y del material (el resumen del proyecto) y un investigador de Jira, con las fuentes de Atlassian | ≈ 150 | ≈ 45 min |
| **P2 · Los dos planes** | Un planificador tradicional y uno SDD, en paralelo, sobre el mismo resumen, con sus CSV, y un comparador | ≈ 220 | ≈ 1 h |
| **P3 · Guion y láminas** | El guionista, y el constructor de láminas (recortes y tres nuevas) | ≈ 260 | ≈ 1,25 h |
| **P4 · Revisión** | Un revisor (la evidencia, la fidelidad al Plan de Trabajo, los tiempos de la charla, la importación de los CSV, que se prueba con su formato) y el aplicador | ≈ 120 | ≈ 45 min |

**En total, ≈ 750 k y unas 3,75 h.** No hay cómputo, salvo el render de las láminas.

## 5. Preguntas para quien pidió

1. **¿Cuándo es la reunión?** Con una fecha, INFRA ubica las fases antes; sin fecha, van después de la cohesión (1163).
2. **¿Jira Cloud o Data Center?** Cambia el importador. Si no se sabe, se hace para Jira Cloud, el más común, y se dice.
3. **¿El «me gustó tu plan» incluye el plan de la investigación del SDD?** Si es así, la pido a INFRA ya: alimenta la guía 5 de esta noche.
