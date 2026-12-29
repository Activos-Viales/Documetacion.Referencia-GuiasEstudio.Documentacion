Método: refutación de `Rediseno-N8.md` (carta 028 §3.4, fase 1237)
Fecha-hora: 2026-12-09T09:55-03:00
Quién: refutador

# Refutación del rediseño de la guía 5

Cotejé contra la carta §0 y §1, `SKI`, `EQI`, `ART` §3.2, §5.4 y §5.5, `TR5` §3, `PA` L239 y un clon propio de Spec Kit en `v1.4.9` (commit `37ab63b`); las rutas con línea son de ese clon. No abrí Kiro, BMAD ni las páginas de `EQI`.

**Se sostiene.** Arranca de una funcionalidad; los nueve comandos y su orden (`docs/reference/agentic-sdd.md:15`); los seis mínimos con converge (`README.md:105-121`); los ids nuevos dan 0 en `ART`; son 19 temas; el equipo y los dos niveles salen. Sin P0.

## Hallazgos

| N.º | Grado | Dónde | Qué falla | Arreglo |
| --- | --- | --- | --- | --- |
| 1 | P1 | §3.2, EJ-N8.9, EJ-N8.17 | «La constitución las pide» no tiene fuente. `templates/commands/tasks.md:148`: «Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach». Con la constitución sola, `tasks.md` puede salir sin pruebas | Pedirlas en la descripción de SK-2, o TDD en SK-6; que la corrida lo confirme |
| 2 | P1 | §3.4, §5 «Verificación», T-N8.4.4 | Converge no corre pruebas: `templates/commands/converge.md` no trae la palabra «test»; lee el código y agrega tareas | «Qué no es: no ejecuta pruebas». Verificar es correr las pruebas y llenar la matriz |
| 3 | P1 | §0 «no cambia la evaluación» | U-N8.0 se evalúa con EJ-N8.11, que sale, y con «una historia». U-N8.4 pide DoD 1 y 4: «demostrados ante un compañero» y «revisada» (`PA` L239); §5 deja al compañero sólo en B y T-N8.4.3 dice «firma la persona» | Evaluación de U-N8.0 sobre EJ-N8.18. DoD 1 y 4 siguen como exigencia del Plan al pasante, fuera del ciclo; corregir la fila |
| 4 | P1 | §2, última línea | «La ruta PPS no cambia» es falso: T-N8.0.2 era esencial y sale; T-N8.0.5 y T-N8.0.6 no tienen marca. Sin SK-0 no corre T-N8.2.2, que es esencial | T-N8.0.5 esencial, T-N8.0.6 opcional; los 19 siguen «sin fuente en el Plan» |
| 5 | P1 | §2 y §8, guía 4 | Quien pidió quiere «prompts estructurados» en la primera parte. El rediseño afirma que la guía 4 los enseña, pero ninguno de sus 17 temas lo hace (`ART` §5.4 y `TR4`: 0 apariciones). La capa remite a T-N11.3.1, que es la skill | §8: tema nuevo en la guía 4, o hueco declarado, con fila en §9 |
| 6 | P2 | §7, EJ-N8.5 | No se reproduce: sobre un proyecto existente es `specify init --here --force --integration <key>` (`docs/how-to/existing-projects.md:16`). `uv tool install specify-cli` trae la última; la fijada es `--from git+https://github.com/github/spec-kit.git@v1.4.9` (`docs/installation.md:31`). Faltan Python 3.11+, `uv` y la clave de integración del ejecutor | Sumarlo a EJ-N8.5 y a los prerrequisitos de T-N8.0.5 |
| 7 | P2 | §8, focos de §2 | Resto del puente: E7, «Del problema a las tareas del equipo» (`ART` §2.1), sigue como escenario de las cinco unidades, y el foco «C sobre B» de U-N8.0 no está en §9 | Foco «C · E1»; E7 sólo en EJ-N8.10 y EJ-N8.12 |
| 8 | P2 | T-N8.4.2, T-N8.3.3 | Resto del SDD del PO: el título conserva «arcos de vuelta», que §6 saca. «Modo que no escribe» es de `CURSO`; ninguna fuente dice que `/speckit.implement` sirva así | Título «Deriva: el cambio entra por la spec»; lo otro, SIN VERIFICAR hasta correrlo |
| 9 | P2 | §7 | Huecos sin declarar al salir EJ-N8.1 y EJ-N8.11: T-N8.0.3, T-N8.0.6 y T-N8.1.3 quedan sin ejemplo (`TR5` §3). Checklist (SK-5) no deja salida en EJ-N8.8. EJ-N8.7 «sigue igual», pero era la entrevista de `CURSO` | Declarar, o cubrir con EJ-N8.18 y con Ext; EJ-N8.8 suma el checklist; EJ-N8.7 se corre con SK-3 |
| 10 | P2 | §3.5 | La variante que nombró quien pidió («para crear pruebas e2e») queda SIN VERIFICAR, sin ejemplo ni quien la corra. EJ-N8.17 no dice qué pantalla de E1 usa | Un ejemplo AC propio, o corrida asignada en §10 |
| 11 | P3 | §5, §4, T-N8.1.2 | «Terminado ↔ constitución» es inferencia (`EQI` §4); F7 llama «definition of done» a las listas de cada paso. «Ausencia comprobada» vale para tres archivos, y `tasks-template.md` trae «Parallel Team Strategy». La guía aparte se nombra dos veces y la carta pide una línea; «lo decide el equipo» | Rotular la fila; acotar; una sola remisión; «quien mantiene el proyecto» |
| 12 | P3 | §1, T-N8.3.4, T-N8.4.1, T-N8.0.3 | La cita de `SKI` §6 no es literal: «Full SDD delivery cycle with specification and plan review gates» (`docs/workflows/overview.md:77`), y ese flujo corre specify, plan, tasks e implement, sin converge. Specify ya crea `checklists/requirements.md` (`agentic-sdd.md:55`), distinto de SK-5. Analyze ya cruza requisito con tarea: sirve de ancla a la matriz. T-N8.0.3 «=» conserva «porción» | Corregir la fila y los cuatro textos |

## Sin verificar por mí

Las citas de Kiro, BMAD, `BB` y F5 a F12; que el ciclo cierre con un modelo local.
