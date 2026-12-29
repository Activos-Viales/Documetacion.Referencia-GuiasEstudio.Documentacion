| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | refutador N7 |
| Corrige | — |
| Secciones leídas | Carta 011; `001` entero; `002` §1–§5; folio 003; `00-Nucleos-Y-Cohesion.md` §0, §1, §2 (N7), §3, §4 (K8–K10), §5; R1 §2–§3, §7; R5 §0–§1, §7; R6 §4; N10 §3.2, §4, §5 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | §0 (fila «Sos el refutador», L107), §2.1 paso 6 (L148: refutar por evidencia, por aplicación y al objetivo; agregados y solución más chica), §3.3 (filtros «Caso que funciona antes que diseño» y «Comportamiento no es restricción»). De `Rule-Escalas-De-Juicio.md`: §3.3 (C sólo funda una pregunta) |

# Refutación de N7 — Desarrollo tradicional: disciplinas, Scrum y del problema a la tarea

## Índice

1. [Alcance y método](#1-alcance-y-método)
2. [Hallazgos](#2-hallazgos)
3. [Anclas verificadas](#3-anclas-verificadas)
4. [Lo que revisé y está bien](#4-lo-que-revisé-y-está-bien)

## 1. Alcance y método

Objeto: `CT/OUTPUTs/Bitacoras/Nucleos/07-Desarrollo-Tradicional-Scrum.md` (en adelante `N7`), leído entero. Rigen los prefijos de `00-Nucleos-Y-Cohesion.md` §0 y de `N7` §0 (`PC`, `PA`, `PG`, `TDS`, `EG`, `CE1`, `GJ`, `JG`, `MD`, `IDI`, `SG`). Abrí 21 anclas (§3), hice `ls` de todas las rutas existentes y abrí la tesela `t21`. `SG` se consultó con WebFetch el 2026-12-06. Es un extractor, así que una ausencia vale C. Lectura P0–P3: `002` §4.

```mermaid
flowchart LR
  P[Rutina del Plan PA:L279-L282] -->|N7 la iguala a| RR[Review y Retro: opcional]
  P -->|SG: Daily Scrum| DS[Daily Scrum: ausente en N7]
  E3[Encuentro 3 PC:L387] -->|SG: inspect the outcome| RV[Review]
```

## 2. Hallazgos

### H-N7.1 · P1 · E2 + E3 — La rutina del Plan es un Daily Scrum, no una Review ni una Retrospective, y el Daily Scrum falta

- **Cita.** `N7:L227` equipara Review y Retrospective con la «reunión de ≤ 30 min cada 8 h (`PA:L282`)». El Plan pide además, en cada sesión, «dejar en la incidencia qué hizo, qué falta, qué necesita» (`PA:L279`). `SG`: «The Daily Scrum is a 15-minute event for the Developers of the Scrum Team.» y «The purpose of the Daily Scrum is to inspect progress toward the Sprint Goal and adapt the Sprint Backlog as necessary» (WebFetch, 2026-12-06).
- **E1.** `grep -n -i 'daily' N7` no devuelve nada. La Review sí tiene su análogo en el compromiso: el Encuentro 3, «compromiso validado» (`PC:L387`).
- **Contraejemplo (E3).** El novel sigue la rutina esencial del Plan, pero `N7` se la presenta dentro de una unidad opcional (`N7:L220`) y le pone el nombre de otro evento.
- **Impacto.** El evento que el compromiso sí usa queda opcional y mal nombrado. Además, el desacuerdo 1 (`N7:L84`) y la elevación de K8 parten de que «el Plan no los pide».
- **Dirección.** Sumar el Daily Scrum y mapearlo a la rutina de `PA:L279-L282`. Mapear la Review a los Encuentros. Volver a nivelar U-N7.6 con N10 §5.4, porque lo que el compromiso usa es esencial.

### H-N7.2 · P1 · E4 (F7; N10 §5.2) — Faltan preguntas identificadoras por concepto

- **Cita.** N10 §5.2 pide «la identificadora de cada concepto y al menos dos guías». En `N7`, las preguntas van por unidad:
  - U-N7.4 da una sola identificadora para tres temas (`N7:L194`);
  - U-N7.7, una para hito, plan por horas y dependencias (`N7:L246`);
  - U-N7.5 no da ninguna para Refinamiento (`N7:L211`);
  - U-N7.6 remite a «los pasos 8 a 10 del mapa» sin escribirlas (`N7:L229`), y Review y Retrospective quedan sin pregunta;
  - la cadena de §3.2 salta de Product Backlog a Incremento y omite Sprint, Planning, Goal y Sprint Backlog, que son el núcleo del caso que funciona (R5 §1.2).
- **Impacto.** La segunda instancia inventa las preguntas, y cada autor las lee distinto (F7, Q5).
- **Dirección.** Una identificadora con su «qué no es» por cada tema T-N7.x.y. Completar §3.2 con los pasos del Sprint.

### H-N7.3 · P2 · E2 — La pregunta del paso 10 del mapa reintroduce K9

- **Cita.** `t21` (abierta): «¿Cuál es el trabajo comprometido para cumplir el Sprint Goal?». Esa pregunta deja el Goal fuera del Sprint Backlog. `SG` y la resolución de K9 (`N7:L303`, `L308`) lo ponen dentro. El paso 8 del mapa tampoco pregunta el «why» de `SG` (R5 §1.2).
- **Impacto.** U-N7.6 adopta las preguntas «de los pasos 8 a 10» sin corregirlas, y eso contradice su propia resolución.
- **Dirección.** Las preguntas que se toman del mapa se ajustan a `SG`, igual que el contenido.

### H-N7.4 · P2 · E2 — La premisa «el Plan cita la Scrum Guide sólo para la definición de terminado y el incremento» es falsa

- **Cita.** `N7:L84` cita `PG:L43-L44`. Pero `PG:L216` lista cuatro citas de [25]: «An. B L1566 · D.2 L1785 · An. I L2347, L2363». Y `PA:L304` cita [25] para «historias de los bloques sólo listadas».
- **Impacto.** El nivel del Sprint (K8, punto 4) se decide sobre una premisa incompleta. R1 §7 (L158) arrastra el mismo error.
- **Dirección.** Citar las cuatro apariciones e incluir la de historias listadas, que es refinamiento, en U-N7.5.

### H-N7.5 · P2 · E2 — «Tarea técnica» con un ancla que dice otra cosa

- **Cita.** T-N7.4.2 (`N7:L191`) define la tarea como «el trabajo de implementación que pide una historia» y cita `GJ:L66-L68`. Esas líneas tratan de Epic y Story. La de Task está en `GJ:L70`, «Trabajo que no tiene valor directo para el usuario final», y lo que descompone una Story es la «Sub-task» (`GJ:L72`). El mapa también separa el «Análisis Técnico», que da «Trabajo Técnico» (R5 §1.3).
- **Impacto.** El vocabulario diverge del ejemplo existente EJ-N7.2 / `GJ`, y U-N7.3 (`N7:L177`) usa «trabajo técnico» en el otro sentido.
- **Dirección.** Distinguir la tarea de una historia del trabajo técnico sin historia, y corregir el ancla.

### H-N7.6 · P2 · E2 — Épica: el «qué no es» contradice a la fuente, y no todos los objetivos son épicas

- **Cita.** `N7:L117` dice que una épica no es «Una historia». La fuente que `N7` adopta (`N7:L171`) dice: «An epic is a large user story…».
- **Cita.** Los siete objetivos de producto se leen como épicas (`N7:L117`). Pero el 2 es «Fecha y autor automáticos» (`PC:L159`), el 5 son «Contenedores, respaldo…» (`PC:L162`) y el 7 es un «Estudio de factibilidad» (`PC:L164`). Ninguno es una «capacidad funcional» (`EG:L70`).
- **Impacto.** El novel aprende que un requisito transversal o un estudio es una épica.
- **Dirección.** El «qué no es» pasa a ser «una historia que cabe en un período». Sólo los objetivos funcionales son épicas, y el resto se rotula.

### H-N7.7 · P2 · E2 + E4 (N10 §5.4) — Nivel incoherente en U-N7.1

- **Cita.** T-N7.1.1, «Seis disciplinas», es esencial, y la única justificación es Análisis de Negocio (`N7:L132`). Ingeniería de Sistemas y de Procesos no sostienen ninguna tarea del compromiso.
- **Cita.** En cambio, Gestión de Producto («Visión del producto», «Product Goal», «Priorización del Product Backlog», `TDS:L49-L56`) y Dirección de Proyectos («Hitos», «Dependencias», «Riesgos», `TDS:L65-L68`) sostienen U-N7.2, U-N7.5 y U-N7.7, que son esenciales.
- **Impacto.** El novel carga lo abstracto como esencial en la primera unidad, y lo que usa queda como complementario (F2).
- **Dirección.** Nivelar por disciplina con N10 §5.4.

### H-N7.8 · P2 · E2 — El ciclo de seis etapas de `TDS` §4 no se enseña, y su cita cambia de sujeto

- **Cita.** `N7:L136` atribuye «pueden solaparse y retroalimentarse» a «las dimensiones», y agrega «No son etapas en cascada». `TDS:L146` dice: «las etapas pueden solaparse y retroalimentarse». Las seis etapas (`TDS:L122-L142`, de la identificación a la evolución) son lo más parecido a un ciclo «tradicional» que tiene la fuente que el pedido cita para F5-B.
- **Impacto.** La lectura 2 de `002` («disciplinas y marcos de TDS») se toma sin su columna de proceso.
- **Dirección.** Citar literal y ubicar el descenso de §3.2 sobre las seis etapas.

### H-N7.9 · P2 · E2 — Faltan las responsabilidades de Scrum, y la exclusión no está declarada

- **Cita.** `SG`: «Scrum defines three specific accountabilities within the Scrum Team: the Developers, the Product Owner, and the Scrum Master.» No aparecen en `N7` (E1: `grep -i 'Product Owner\|Scrum Master'`, sin resultados) ni en §1.4. El Plan tiene un análogo: los tutores aprueban la lista priorizada (`PA:L387`).
- **Dirección.** Mapearlas a los actores de `00` §1.3, o declararlas fuera, con su motivo.

### H-N7.10 · P3 · E2 — K9: el refinamiento como evento

- **Cita.** `t21` (abierta) pone «Backlog Refinement» después de «Sprint Retrospective», como un paso más. `SG` dice: «This is an ongoing activity». `N7` no lo trata (§7, K9).
- **Dirección.** Sumarlo a los defectos del mapa que se corrigen contra `SG`.

### H-N7.11 · P3 · C — ¿Hay una solución más chica?

- **Pregunta.** Son siete unidades y 21 temas para un foco que el Plan no organiza con un marco (R1 §7). U-N7.6 casi entera es opcional. ¿Cabe en U-N7.5 y U-N7.7 sin perder lo esencial?
- **Ancla.** Es una conjetura: no funda corrección.

## 3. Anclas verificadas

| Ancla de `N7` | Comprobación | Resultado |
| --- | --- | --- |
| `PC:L100`, `L151`, `L152` | `sed -n` | Coincide |
| `PC:L338` («dado, cuando, entonces») | `sed -n` | Coincide |
| `PC:L340` (tarea 4) | `sed -n` | Coincide. Omite métricas y matriz de permisos, que no son de N7 |
| `PC:L382-L389` (16, 32, 51, 60 h) | `sed -n` | Coincide: son los extremos de los rangos |
| `PC:L399` (68 h) | `sed -n` | Coincide |
| `PC:L158-L164` como épicas | `sed -n` | Parcial (H-N7.6) |
| `PA:L239`, puntos 1 a 6 | `sed -n` | Coincide |
| `PA:L387` (tutores) | `sed -n` | Coincide |
| `PA:L282` como Review y Retrospective | `sed -n` y `SG` | Mal mapeado (H-N7.1) |
| `PG:L43-L44` «sólo» | `grep '\[25\]'` | Falla (H-N7.4) |
| `PG:L46`, `L67`, `L69` | `sed -n` | Coincide |
| `TDS:L39`, `L100`, `L158` | `sed -n` | Coincide |
| `TDS:L146` | `sed -n` | Cambia el sujeto (H-N7.8) |
| `EG:L64`, `L70`, `L148`, `L257`, `L363` | `sed -n` | Coincide |
| `CE1:L39-L41`, `L56`, `L66-L67` | `sed -n` | Coincide |
| `GJ:L66-L68` como tarea técnica | `grep -n '^\*\*Task'` → L70 | Falla (H-N7.5) |
| `JG:L240-L252`, `MD:L41` | `sed -n` | Coincide |
| `IDI:L11`, `L285` («ilustrativo») | `sed -n` | Coincide |
| `t21` 670,742; 133,268-310; 588,328-361 | Tesela abierta | Coincide |
| `SG`: «purposefully incomplete», «deemed ready for selection», «an Increment is born» | WebFetch, 2026-12-06 | Coincide. Tampoco aparecen DoR ni «velocity» (C) |
| Rutas existentes: `IN/mapa-simple.bmp`, `EG`, `CE1`, `GJ`, `JG` (con espacio inicial), `MD`, `IDI`, `SGD/2020-Scrum-Guide-US.pdf`, seis teselas | `ls` | Todas existen. `git log -1 -- Guides/Metodologia-Agiles/`: `82b2fe1 2026-09-28`; `git status`, limpio |

## 4. Lo que revisé y está bien

1. **Lo ILUSTRATIVO está marcado.** Lo ilustrativo de la idea va rotulado como tal (`IDI:L285`), y los ejemplos que faltan van «A CONSTRUIR». No vi nada ilustrativo presentado como real, ni cifras u horas sin ancla.
2. **K10 queda tratada.** Épica, historia e hito van como prácticas complementarias, con sus fuentes y las ausencias declaradas C.
3. **La resolución de K8 se sostiene en la fuente.** La lectura 2 de `002` tiene apoyo en `TDS:L2` y `L4`.

Sigue: aplicación · aplicador N7
