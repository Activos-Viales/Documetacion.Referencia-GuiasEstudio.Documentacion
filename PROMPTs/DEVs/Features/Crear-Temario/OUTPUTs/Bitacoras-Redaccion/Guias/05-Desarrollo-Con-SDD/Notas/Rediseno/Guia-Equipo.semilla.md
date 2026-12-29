Método: semilla para la fase de la guía aparte (carta 028 §0.2 y §3.3)
Fecha-hora: 2026-12-09T09:43-03:00
Quién: rediseñador

# Guía aparte, «SDD en equipo»: semilla

Es lo que recibe la mesa de esa guía, que no es de la fase 1237. `EQI` es `Equipo.investigacion.md` (F1 a F12) y `SKI`, `SpecKit.investigacion.md`: las citas salen de esas dos notas.

## 1. Las tres preguntas de quien pidió

Literal: «como hace un equipo de desarrollo para coordinar tareas y getionarlas, relevar requerimientos, e introducir nuevos requerimientos - me da a que el sdd tracional es para hombre-maquina - y no equipo».

1. ¿Cómo se coordinan y gestionan las tareas?
2. ¿Cómo se relevan los requerimientos?
3. ¿Cómo entra un requerimiento nuevo?

## 2. Su hipótesis

Cada spec se asigna como un issue a un desarrollador distinto, que la desarrolla con su agente (carta 028 §0.3):

- **A favor, con fuente.** Una rama por spec, la revisión del equipo después de `spec.md` y de `plan.md`, y un PR al final (F6). «Team members should be responsible for specifying, planning, and building with their AI» (F9).
- **Matiz, con fuente.** Lo que Spec Kit reparte es la historia dentro de una spec: «Developer A: User Story 1» (F2). Su extensión opcional pasa a issues las tareas, no las specs (`SKI` §8). La gestión queda afuera: «Creating GitHub issues is provider-specific project management, not part of the provider-neutral Spec-Driven Development lifecycle».
- **Otra posición.** La spec va dentro del elemento de trabajo, porque el archivo del repo «goes stale the moment the plan changes» (F11, parte interesada). En BMAD, «the ticket that serves as the spec at each level» (`SKI` §6).
- **Lo que se leyó, no lo que existe.** En las once fuentes que leyó la 1237 (F1 a F11) ninguna lo dice con esas palabras. Pero la búsqueda fue estrecha (dos consultas, sin ángulo de equipo), y no alcanza para afirmar que no exista: Asana (F10) describe specs independientes para partes de un trabajo mayor, y la búsqueda de Mi-Claudia de las 10:3x trajo más (§7). **La 1239 investiga amplio antes de concluir** (quien pidió, 9/12 10:3x).

## 3. Lo que trajo la investigación

| Pregunta | Dicen las fuentes | Inferencia |
| --- | --- | --- |
| ¿Es de una persona con su máquina? | En buena parte sí: «Your primary role is to steer» (F5); el relevamiento se da por hecho (F7). Al equipo le deja artefactos versionados y revisados (F1, F6). Backlog, sprint y asignación no aparecen en `README.md`, F1 ni F2 | — |
| Coordinar y gestionar | Tareas agrupadas por historia y marca `[P]` (F2). «Document task assignments explicitly in tasks.md or your project management system» (F6) | Tablero y asignación en el gestor |
| Relevar | No releva: parte de «an idea—often vague and incomplete» (F1). El backlog no necesita specs detalladas (F9) | — |
| Requerimiento nuevo | Spec nueva o spec revisada (F3); primero `spec.md`, después plan y tareas (F6) | Quién decide que entra: el PO, en el backlog |
| Con Scrum | Sólo F9 lo trata, y dice que la spec la escribe el equipo durante el sprint | «Scrum decide qué y cuándo; SDD, cómo»; constitución = definición de terminado |

## 4. Lo que sale de la guía 5 y llega acá

- **T-N8.0.2, «El mapa en dos niveles»:** su tabla, con las filas Producto y Sprint y la columna «Mapa-simple (B)»; la frase «una historia del Sprint es la porción»; EJ-N8.11 (`Mapa-En-Dos-Niveles.md`); y la banda de producto de la lámina. El texto queda en `Trazado-2.1.md`.
- **Las equivalencias de `ART` §5.5.1:** verificar equivale a la definición de terminado; `tasks.md`, a las tareas de la historia; la spec vuelve verificable a la historia.
- **Su estado:** la lectura «SDD trabaja debajo de Scrum» fue retirada por opinión sin fuente (carta 028 §0.4): entra como hipótesis a contrastar. La experiencia de quien pidió con su SDD y su CDD es contexto, no fuente.

## 5. El alcance que suma quien pidió

9/12: «en la segunda guia podes introducir como conformar los PR, sumar metodologias de gestin de las issues / pero busca referencias del standar de la industria».

- **El PR:** tamaño, descripción, vínculo con la spec o el issue, revisión y criterios para aprobar. Ya hay: el PR al final y la revisión por etapas (F6); las specs «created in branches, and merged» (F1); el costo de revisar (F7, F10).
- **Los issues:** plantillas, etiquetas, tableros, asignación y estados. Ya hay: F6 y la extensión de Spec Kit.
- **Falta buscar (SIN VERIFICAR hasta abrirlo):** la documentación oficial de GitHub sobre pull requests (plantillas, vínculo con issues, revisiones, reglas de rama) y sobre Issues y Projects (formularios, etiquetas, campos, asignación a una persona o a un agente); una guía de revisión de código de la industria; un estudio sobre el tamaño del PR; y mediciones independientes de equipos, que `EQI` no encontró.
- **Consultas para empezar:** `github docs pull request template link issue`; `github issues assign to coding agent`; `code review small pull requests study`; `spec-driven development team case study`.

## 6. Advertencias

- El costo es la revisión: «spec review became a new blocker» (F10); el riesgo, «mini-waterfall behavior» (F9).
- La rama por funcionalidad es hoy una extensión opcional (F4).
- La tabla de `EQI` §4 no se probó con un equipo. SIN VERIFICAR: la fecha de F10 y que F5 no hable de equipos.

## 7. Fuentes que sumó Mi-Claudia (9/12 10:3x, a pedido de quien pidió)

Quien pidió preguntó por qué no aparecían fuentes de equipos. Mi-Claudia hizo una búsqueda rápida y **sólo vio los resúmenes: la mesa de la 1239 las lee y las verifica antes de citarlas.** Algunas ya están en `EQI` (F6, F10).
- Microsoft Learn, «Scale spec-driven development for team collaboration» (= F6): una rama por spec; el PR lleva `spec.md`, `plan.md` y `tasks.md` con el código; la revisión contra la spec; la constitución compartida.
- Microsoft developer blog (10/6/2026), «AI-native engineering»: https://developer.microsoft.com/blog/spec-driven-development-ai-native-engineering/. Partir los requerimientos grandes en varias specs chicas, revisadas por el equipo.
- Asana, «Spec-driven development: The Good Parts» (= F10): specs independientes para partes de un trabajo mayor. Es lo más cercano a «una spec por persona».
- dev.to (AWS Builders), «how to do team development with Kiro spec (spec division, external implementation)»: https://dev.to/aws-builders/aws-how-to-do-team-development-with-kiro-spec-spec-division-external-implementation-1aan
- Kiro, best practices de specs: https://kiro.dev/docs/specs/best-practices/. Specs versionadas, revisables en PR, compartidas por submódulos.
- Spec Kit, el catálogo de extensiones (integraciones comunitarias con GitHub Issues) y «How Spec Kit Develops Spec Kit: An Agentic SDLC»: https://github.github.com/spec-kit/guides/agentic-sdlc.html
- InfoQ, «Enterprise spec-driven development»: https://www.infoq.com/articles/enterprise-spec-driven-development. Una crítica: herramientas de la persona que complican lo interfuncional.
- Académico: arXiv 2602.00180 (https://arxiv.org/abs/2602.00180), sobre el costo de mantener las specs al día en un equipo.
- Libro: Manning, «Spec-Driven Development», capítulo 4 (vista previa).
- Las de proveedores (Aviator, SuperSpec, Augment) son promocionales, y se pesan así.
