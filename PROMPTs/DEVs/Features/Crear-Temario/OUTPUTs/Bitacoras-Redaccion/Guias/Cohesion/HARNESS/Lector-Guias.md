# Lector de guías: el harness en la guía 4 (H1 a H6)

Vie 11/12/2026 20:30. Pregunta del PO (20:13) sobre «El harness: reglas, skills y permisos para que el agente no improvise». Cubre H1 a H6 (agente de código del desarrollador); H7 (embebido) es de otro lector.
`A` = `Guias/04-Agentes/Agentes.md`; `GL` = `Anexos/Glosario.md`; `LG` = `LG-04.def.json`; `TM` = `00-Temario/README.md`; CG-GEN y HC (`Harness-Concepts.md`) en `origin/main`.

**Veredicto corto:** la guía enseña reglas, memoria, skills y hooks, y también cómo se elige entre ellos. **Los permisos del agente de código no se enseñan.** La palabra *harness* aparece una sola vez, como aclaración entre paréntesis.

## H1 · Qué es el harness (agente de código)

| Nivel | Dónde | Cita |
| --- | --- | --- |
| ENSEÑADO (con el nombre «agente de código») | A:L120-L140 | «el programa que ejecuta al modelo; en esta guía se llama agente de código» (con un diagrama y la pregunta guía de L221) |
| | A:L124 | el programa «carga archivos, corre herramientas, aplica configuración» (CG-GEN L89) |
| | GL:L25 | «Agente de código: el programa que ejecuta al modelo: lee el repositorio, escribe archivos y corre órdenes» |
| *harness*: MENCIONADO | A:L1713 | «*harness* es el agente de código, el programa que ejecuta al modelo» (la única aparición en la guía) |

Falta «controla los permisos» (definición de HC L36); el glosario no tiene «harness».

## H2 · Reglas

| Pieza | Nivel | Dónde | Cita |
| --- | --- | --- | --- |
| `CLAUDE.md` / `AGENTS.md` | ENSEÑADO | A:L1564; ejemplo L1597-L1630; plantilla L1671-L1690 | «`CLAUDE.md` en Claude Code (o `AGENTS.md`, la forma que leen otros agentes de código)» |
| Prioridad entre `AGENTS.md` y `CLAUDE.md` | ENSEÑADO | A:L1682 | «con los dos, lee sólo el `CLAUDE.md`» |
| «Es contexto, no configuración» | ENSEÑADO | A:L1568 | «They aren't enforced configuration» |
| Regla en el prompt | ENSEÑADO | A:L1713, L1770 | «En esta tarea, no tocar el proyecto del panel … Regla en el prompt» |
| Memoria automática | ENSEÑADO | A:L1536-L1590 (T-N11.3.2) | «la que escribe el agente y la que escribe la persona» |
| `~/.claude/CLAUDE.md` del usuario | MENCIONADO | A:L1771 | «va en su `~/.claude/CLAUDE.md`» |
| Reglas por carpeta o por ruta | AUSENTE | — | — |

Para afirmar el AUSENTE busqué en A, LG, TM, GL y las guías 5 y 8: `rules/`, `paths:`, `CLAUDE.local`, `subcarpeta`, `@ruta`, `import`, `precedencia`. No hay ningún resultado sobre el agente. En CG-GEN sí están: `.claude/rules/*.md` en L632, y la carga de los `CLAUDE.md` de las subcarpetas y los `@ruta` en L640-L642.

## H3 · Skills

| Pieza | Nivel | Dónde | Cita |
| --- | --- | --- | --- |
| Qué es | ENSEÑADO | A:L1169-L1191; EJ-N11.8; T-N11.5.3 | «una carpeta con un archivo `SKILL.md` que tiene un encabezado YAML con `name` y `description`» |
| Cuándo se cargan | ENSEÑADO | A:L1185-L1187 | «primero sólo el nombre y la descripción, después el cuerpo y, al final, los archivos de apoyo» |
| Quién las garantiza | ENSEÑADO | A:L1767; LG:L429 | «El agente decide cargarla» |
| Skill precargada en un agente | MENCIONADO | A:L1743 | «Agente definido (con sus skills precargadas)» |
| Las skills corren con los permisos del agente | MENCIONADO | A:L3629, L4266, L4788 | «they run with full agent permissions» |

En CG-GEN L223, la skill precargada la garantiza «el harness». La guía no dice que precargarla cambia quién garantiza.

## H4 · Permisos

| Pieza | Nivel | Dónde | Cita |
| --- | --- | --- | --- |
| Herramientas de un subagente (`tools`) | ENSEÑADO (dentro de EJ-N11.1, no como permiso) | A:L811, L824 | «`tools` limita las herramientas … Si el campo falta, el subagente "Inherits every tool"» |
| Subagente con «permisos propios» | MENCIONADO | A:L761 | «cuando necesita instrucciones o permisos propios» |
| `allowed-tools` de una skill | MENCIONADO | A:L1484, L1512 | «¿Qué herramientas puede usar sin pedir permiso? … "Experimental"» |
| Modos de permiso | AUSENTE | — | — |
| Reglas allow/ask/deny en `settings.json` | AUSENTE | — | — |
| Aprobación de comandos y escrituras por el agente de código | AUSENTE | — | — |
| Sandbox | AUSENTE | — | — |
| Riesgo de saltear permisos | AUSENTE | — | — |

Busqué en A: `permis`, `permission`, `modo de`, `mode`, `bypass`, `dangerously`, `skip-permissions`, `permissionMode`, `acceptEdits`, `disallowedTools`, `sandbox`, `allow`, `deny`, `settings.json`, `settings.local`, `aprob`, `approval`, `confirm`, `autoriz`. `settings.json` sólo en L1721 (el hook). La «aprobación» de A (L335, L591, L601-L664 con EJ-N12.11, L968) es la de **dentro de la aplicación** (MAF, `AIL` §9.5): sirve a H7. La «confirmación» de L4031-L4047 es un paso del texto de la skill `registrar-bacheo`: la sigue el modelo, el harness no la garantiza. En LG, TM y GL no hay permisos del agente (GL L54 es la autorización de ASP.NET).

Lo de las otras guías tampoco es el permiso del harness: guía 8 L2594 («not permission to run an agent») y L4774 (la cuenta de GitHub); el Complemento L4226 (`permissions` del token de la CI); guía 6 L7017 (*Copilot harness* y *Local harness* de VS Code, sólo para BYOK).

## H5 · Hooks y lo que se garantiza mecánicamente

| Pieza | Nivel | Dónde | Cita |
| --- | --- | --- | --- |
| Hook | ENSEÑADO (el concepto, una decisión del caso y preguntas) | A:L1719-L1721; L1766; L1796; GL:L242 | «una orden que el agente de código ejecuta solo, cada vez que ocurre un evento configurado, sin pasar por la decisión del modelo» |
| Mecánico frente a criterio | ENSEÑADO | A:L1705, L1818 | «¿alcanza con que el modelo lo sepa, o tiene que cumplirse aunque el modelo no lo haga?» |
| `PreToolUse` | MENCIONADO | A:L1721 | «use a PreToolUse hook» |
| Un `settings.json` con un hook escrito o corrido | AUSENTE | — | Busqué `"hooks"`, `PreToolUse` en bloques de código y `matcher`. La tabla del caso (L1761) es «ILUSTRATIVO» |

**Error de fondo:** A:L1823 dice «Hook: lo único que se cumple aunque el modelo decida otra cosa». CG-GEN L744 dice «Permisos y hooks (`settings.json`) se ejecutan siempre», y HC L98, «lo que sí se hace cumplir es el **permiso**». La guía deja afuera los permisos justo en la frase que define «para que no improvise».

## H6 · Cómo se combinan, con un ejemplo del caso

| Nivel | Dónde | Cita |
| --- | --- | --- |
| ENSEÑADO | A:L1709-L1747 (los ocho mecanismos y un diagrama de decisión) | «se elige por dos ejes, el alcance (cuándo se carga) y quién garantiza que se cumpla, y casi siempre se combinan varios» |
| ENSEÑADO (el caso, ILUSTRATIVO) | A:L1763-L1771 | «No escribir nunca en la base de producción … Hook (y una línea en el `CLAUDE.md`)» |
| ENSEÑADO (el contraste) | A:L4657-L4686 (T-N11.6.3) | «si la regla tiene que valer siempre, se suma un hook» |
| ENSEÑADO (lámina) | LG:L500-L542 | «¿Regla, memoria, skill, agente o MCP?» |

Falta la fila de permisos: en L1766, «no escribir en producción» va a un hook, cuando una regla `deny` es lo directo. Ni el diagrama ni la lista de control (L1836-L1843) preguntan qué puede hacer el agente sin preguntar.

## Lo que enseñan CG-GEN y Harness-Concepts que la guía 4 no trae

1. **El permiso como garantía mecánica**: CG-GEN L744 y L769 («mecanismos duros»); HC en la definición (L36), el middleware de autorización (L71), el código (L133: «lo decide el harness, no el modelo») y el turno 6 (L273: «Según el modo de permisos, el harness le pregunta al usuario antes de escribir»).
2. **«Un documento no amplía permisos»** (HC L103, L475). Una regla en `AGENTS.md` no garantiza nada (HC L466-L476, con una pregunta y su respuesta).
3. **El mapa de configuración y su precedencia** (CG-GEN §8.1, L608-L642): `settings.json` con «permisos, hooks, modelo, plugins»; `settings.local.json`; el orden administrado > línea de comandos > local > proyecto > usuario; las listas de permisos, que «se combinan entre niveles»; `CLAUDE.local.md`; `.claude/rules/*.md` «acotadas por rutas»; los `CLAUDE.md` de las subcarpetas y los `@ruta`.
4. **Campos del agente definido que tocan permisos** (CG-GEN L477-L478): `disallowedTools`, `permissionMode`, `hooks`, `isolation`, `maxTurns`, `skills`. La guía usa sólo `tools`.
5. **La skill precargada la garantiza el harness** (CG-GEN L223).
6. **Seguridad**: un `.mcp.json` clonado «queda pendiente de aprobación hasta que el usuario confía en la carpeta» (CG-GEN L1024), y lo que devuelve una herramienta «es dato, no instrucción» (CG-GEN L1020).
7. **El harness en veinte líneas de C#** (HC §3, L108-L160) y **la misma tarea en tres harnesses** (Claude Code, Codex CLI, opencode; HC §5, L321-L386). La guía 4 compara prompts entre agentes (L1884-L1894), no harnesses.
8. **El subagente con sus propios permisos**, que carga los `CLAUDE.md` y no ve las skills ya invocadas (HC L412-L415).

**Propuesta para la 2.2** (descubre, no decide): un tema de permisos junto a T-N11.3.3 (modos, allow/ask/deny, aprobación, sandbox, riesgo de saltearlos); corregir A:L1823 a «hook o permiso»; una fila de permisos en la tabla de L1763; la entrada «Harness» en el glosario.
