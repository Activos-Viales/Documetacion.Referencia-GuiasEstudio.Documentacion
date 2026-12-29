# Respuesta: ¿está «El harness: reglas, skills y permisos para que el agente no improvise» en la guía de agentes?

Vie 11/12/2026, 20:28 (-03). Crítico independiente de `Lector-Guias.md` y `Lector-Embebido.md` (los dos estaban). Pregunta del PO de las 20:13. Guías leídas en la rama `construccion/escritura`, commit `68cd591`; Lab-Documentos y la base de conocimientos, en `origin/main` (`ed622b1` del 9/12).

`A` = `Guias/04-Agentes/Agentes.md` · `G5` = `Guias/05-Desarrollo-Con-SDD/` · `G6` = `Guias/06-Capa-IA/Capa-IA.md` · `G8` = `Guias/08-SDD-En-Equipo/SDD-En-Equipo.md` · `GL` = `Anexos/Glosario.md` · `TM` = `00-Temario/README.md` · `CG-GEN` = guía general de Claude de Lab-Documentos · `HC` = `Harness-Concepts.md`.

**Veredicto: EN PARTE, en las dos lecturas de «embedded».**

- **Lectura 1, incorporado a la guía 4.** Reglas, memoria, skills, hooks y la elección entre ellos están enseñados en U-N11.3 y en T-N11.6.3. Los **permisos no**: es la única pieza del título del PO que la guía no enseña. La guía lo llama «agente de código»; *harness* se define una sola vez.
- **Lectura 2, el harness de un agente embebido en la aplicación.** Lo que hace que el agente no improvise dentro de la app está enseñado con ejemplos corridos, repartido entre la guía 6 y la guía 4. No está como «harness»: faltan el Harness Agent de Microsoft Agent Framework, las skills dentro de un agente embebido, los permisos del Agent SDK de Claude y el aislamiento del proceso.

## 1. Tabla final por pieza

«Respaldo» dice con qué se sostiene lo enseñado: **corrido** (ejemplo construido y corrido), **forma** (se verificó el archivo, no que un agente lo siga) o **texto** (definición, cita y decisión ilustrativa). Lo agregué porque «enseñado» lo pasa también un tema sin nada corrido, y en la lectura 1 eso es lo que hay: ningún mecanismo del agente de código se corrió con un agente real.

### Lectura 1: el agente de código (H1 a H6)

| Pieza | Nivel final | Respaldo | Evidencia |
| --- | --- | --- | --- |
| H1 Qué es y qué hace él y no el modelo | ENSEÑADO, con el nombre «agente de código» | texto, diagrama y pregunta | A:L120-L124 («el programa que ejecuta al modelo; en esta guía se llama agente de código»; «carga archivos, corre herramientas, aplica configuración»), pregunta en A:L221; GL:L25 |
| H1 La palabra *harness* | MENCIONADO | — | Definida una vez, A:L1713. Aparece otras dos veces con otro sentido: A:L1894 (*Local harness* de VS Code) y A:L2259 (LangChain, «a highly configurable harness», con la aclaración de que no es el agente de código). GL no tiene la entrada |
| H1 «Controla los permisos» | AUSENTE | — | La definición de A:L124 no lo dice; HC L36 sí |
| H2 `CLAUDE.md` / `AGENTS.md` | ENSEÑADO | texto; el archivo del caso es ILUSTRATIVO («que un agente lo siga tal cual queda SIN VERIFICAR», A:L1597) | A:L1562-L1568, L1597-L1630, plantilla L1671-L1690; prioridad entre los dos, L1682 |
| H2 «Es contexto, no configuración» | ENSEÑADO | cita oficial | A:L1568 («They aren't enforced configuration») |
| H2 Regla en el prompt | ENSEÑADO | texto | A:L1713, L1770 |
| H2 Memoria | ENSEÑADO | texto | T-N11.3.2, A:L1536-L1590 |
| H2 `~/.claude/CLAUDE.md` del usuario | MENCIONADO | — | A:L1771 |
| H2 Reglas por carpeta o por ruta | AUSENTE (confirmado) | — | Busqué además `copilot-instructions`, `.instructions.md`, `applyTo`, `.cursor`, `subdirector`, `anidad`, `nested` en todas las guías, el temario, el marco y los anexos: nada sobre el agente |
| H3 Qué es una skill | ENSEÑADO | forma (EJ-N11.8 y EJ-N11.15 pasan el verificador; «que un agente la siga: SIN VERIFICAR», A:L4747) | T-N11.3.1, A:L1169-L1179; T-N11.5.3 |
| H3 Cuándo se cargan | ENSEÑADO | cita de la especificación | A:L1183-L1189 |
| H3 Quién las garantiza | ENSEÑADO | texto y contraste con corridas | A:L1767 («El agente decide cargarla»), L1818, L4669, L4785 («Una skill es contexto: el agente puede no seguirla»); `LG-04.def.json`:L536-L543 |
| H3 Skill precargada en un agente | MENCIONADO | — | A:L1743-L1747 |
| H3 Corren con los permisos del agente | MENCIONADO | salida de la CLI | A:L3629, L4147, L4266, L4788 |
| H4 Herramientas de un subagente (`tools`) | ENSEÑADO | texto (EJ-N11.1 se lee, no se corre), con el revisor del caso, pregunta, plantilla y lista | A:L824, L837, L850, L858-L859, L871, L874, L890, L910, L924 |
| H4 `allowed-tools` de una skill | MENCIONADO | — | A:L1484, L1512 |
| H4 Modos de permiso | **MENCIONADO** (el lector decía AUSENTE) | — | Sólo el modo de plan, y sólo en la lámina complementaria de la guía 5: `G5/LG-05.def.json`:L1031-L1033 y `LG-05.svg`:L603, «Shift+Tab into plan mode puts Claude in read-only», bajo «El modo que no escribe, en Claude Code». El cuerpo de la guía 5 no lo explica (L2393 habla de Spec Kit; TM:L381, «SIN VERIFICAR en Spec Kit») |
| H4 Reglas allow/ask/deny en `settings.json` | AUSENTE (confirmado) | — | `settings.json` sólo en A:L1721, por el hook |
| H4 Aprobación de comandos y escrituras por el agente de código | AUSENTE (confirmado) | — | La aprobación de A:L335, L591, L601-L664 y L968 es la de la aplicación (lectura 2). La «confirmación» de A:L4037 es un paso del texto de una skill: la sigue el modelo |
| H4 Sandbox | AUSENTE (confirmado) | — | Ninguna aparición sobre el agente en ninguna guía |
| H4 Riesgo de saltear permisos | AUSENTE (confirmado) | — | Busqué `bypass`, `dangerously`, `yolo`, `auto-accept`: nada |
| H5 Hook | ENSEÑADO como concepto | texto: no hay un `settings.json` con un hook escrito ni corrido | A:L1719-L1721, L1766, L1796; GL:L242 |
| H5 Mecánico frente a criterio | ENSEÑADO, **con un error** | texto | A:L1705, L1818. A:L1823 dice «Hook: lo único que se cumple aunque el modelo decida otra cosa»: ver §2, C7 |
| H6 Cómo se combinan | ENSEÑADO | texto, diagrama y tabla del caso (ILUSTRATIVO) | A:L1709-L1747, L1763-L1771; `LG-04.def.json`:L498-L509; el contraste, T-N11.6.3, A:L4647-L4690 |
| H6 Ejercicio | ENSEÑADO | preguntas y plantilla | A:L1792-L1803, L1829-L1845 |
| H6 Los permisos en la combinación | AUSENTE | — | Ni el diagrama (A:L1731-L1745), ni la tabla, ni la lista (A:L1840-L1845) preguntan qué puede hacer el agente sin preguntar |

### Lectura 2: el agente embebido en la aplicación (H7)

| Pieza | Nivel final | Respaldo | Evidencia |
| --- | --- | --- | --- |
| La aplicación es el harness cuando el asistente vive adentro | MENCIONADO (un puente, no un tema) | — | A:L124: «Claude Code es de este tipo, y también lo es tu aplicación cuando el asistente vive dentro de ella (U-N11.4)» |
| Instrucciones del agente | ENSEÑADO | corrido | G6:L5582; A:L2642, L2960 |
| Reglas en el código de la herramienta, no en el prompt | ENSEÑADO | corrido en tres marcos (EJ-N11.10 a EJ-N11.12) | A:L2571; T-N11.6.3, A:L4647-L4690 y L4751-L4757; G6:L8693 |
| Garantía del código frente a conducta del modelo | **ENSEÑADO** (el lector lo daba por faltante) | corrido: EJ-N12.23, 38 pruebas sin modelo | G6 T-N12.6.1, L9448-L9470; G6:L8922 y L9017 (pedidos que el código rechaza solo); A:L4677 |
| Aprobación de la persona | ENSEÑADO en .NET | corrido, con falla provocada | G6 T-N12.5.3, L8700-L8718, L9282; A:L601-L664 (EJ-N12.11, con MAF). En LangChain, el Agents SDK y SK no hay (G6:L12109) |
| Herramientas mínimas | ENSEÑADO | corrido | G6:L8098, L8736; G6 T-N12.7.1, L10692-L10718 (agencia excesiva, OWASP LLM06, EJ-N12.24); A:L2632 (EJ-N11.11: «quien sólo consulta no tenga con qué escribir») |
| Tope del bucle | ENSEÑADO en G6, MENCIONADO en la guía 4 | corrido | G6:L8922, L8935; A:L2273, L2802 |
| Controles de entrada y salida | ENSEÑADO como código propio; AUSENTE como pieza de un SDK | corrido | G6:L8736 (texto ajeno: sin escritura); A:L2648 (los *guardrails* «no se definieron») |
| Skills en un agente embebido | AUSENTE (confirmado) | — | A:L2274, L2645, L2965: «No hay» en los tres marcos |
| Harness Agent de MAF (`Microsoft.Agents.AI.Harness`) | AUSENTE (confirmado) | — | Ni en las guías ni en la guía de capa de IA publicada; sólo en su bitácora N4 (L572, L603) |
| Agent SDK de Claude | MENCIONADO | — | A:L2634 («se menciona y no tiene ejemplo»); TM:L335; `LG-04.def.json`:L587 |
| Hooks o middleware del SDK que deciden | AUSENTE como mecanismo | — | A:L3114 presenta el eslabón («como un *middleware*»), que observa y no decide |
| Permisos y aislamiento del proceso (archivos, shell, red) | AUSENTE (confirmado) | — | G6:L6600 aísla al servidor de modelos, no al agente |

**Nivel de H7 por guía:** G6, PARCIAL; **guía 4, PARCIAL** (el lector decía MENCIONADO); guía de capa de IA de Lab-Documentos, PARCIAL.

## 2. Correcciones a los lectores

Once. Ninguna cambia el veredicto; tres cambian un nivel (C4, C8, C9).

**A `Lector-Guias.md`**

- **C1.** «*harness* … la única aparición en la guía». Son tres líneas: A:L1713 (la definición), L1894 (VS Code) y L2259 (LangChain). Sólo la primera lo define.
- **C2.** H1 no cita A:L124, que extiende la definición a la aplicación con el asistente adentro. Es el puente a la lectura 2.
- **C3.** «Quién las garantiza … LG:L429». Esa línea de la lámina dice cuándo entra la skill al contexto, no quién la garantiza. La evidencia es A:L1767, L1818, L4669, L4785 y `LG-04.def.json`:L536-L543.
- **C4.** «Modos de permiso: AUSENTE». Pasa a MENCIONADO: el modo de plan está en la lámina LG-05 de la guía 5 (`LG-05.def.json`:L1031-L1033). No es enseñanza.
- **C5.** «`tools` … dentro de EJ-N11.1, no como permiso» se queda corto. Además del ejemplo leído hay un revisor del caso (A:L837, L850), una pregunta guía (L858-L859), la fila de malo y bueno (L871), la plantilla (L890, L910) y la lista (L924). Un detalle para la 2.2: el verificador de EJ-N11.1 tiene `tools: Read, Grep, Glob, Bash`, y la guía dice que «no tiene una herramienta para editar archivos» (A:L824). Con `Bash` puede escribir igual: `tools` saca la herramienta de edición, no garantiza que no se escriba.
- **C6.** La propuesta de «una regla `deny` es lo directo» para «no escribir nunca en la base de producción» es más fuerte de lo que sostiene la fuente oficial. La página de permisos de Claude Code dice que una regla `deny` de Bash «doesn't match the same program by path or inside `sh -c`» y que el sandbox «isn't a security boundary» (https://code.claude.com/docs/en/permissions, abierta hoy). Para una base, la garantía directa es que el agente no tenga la credencial y que la cuenta no pueda escribir, y eso las guías ya lo corrieron: `Integracion/Pruebas-De-Concepto/PdC-5-Tramo-En-El-Mapa/SALIDA.md`:L12 y L316-L317 («permission denied for table Tramos»). El permiso y el hook son capas del lado del agente, no la única.
- **C7.** El «error de fondo» de A:L1823 está bien visto y es más amplio. Lo contradicen CG-GEN L744 y HC L98, la página oficial («If a tool is denied at any level, no other level can allow it»; «PreToolUse hook decisions don't bypass permission rules») y **las propias guías**: G8 T-N14.6.4, L4917, enseña el ruleset como «una regla sobre la rama por defecto, que GitHub hace cumplir», que también se cumple aunque el modelo decida otra cosa. Uno de los ejercicios de A:L1792 es justamente «nunca hacer push a `main`».

**A `Lector-Embebido.md`**

- **C8.** §1, fila de hooks, y §3, punto 5: «falta la frontera entre lo que se garantiza y lo que queda al criterio del modelo, en la app». No falta. Es T-N12.6.1 «Garantía y conducta» de la guía 6 (L9448-L9470, con EJ-N12.23) y es la regla de fondo de T-N11.6.3 de la guía 4 (A:L4677: «En un programa propio, lo que debe valer siempre lo hace cumplir el código de la herramienta; en un agente de código, un hook»). Falta el mecanismo del SDK (middleware de MAF, filtros de SK, hooks del Agent SDK), no el criterio.
- **C9.** «G4 (U-N11.4): MENCIONADO». Es PARCIAL: U-N11.4 y T-N11.6.3 enseñan con tres ejemplos corridos que la regla la hace cumplir el código de la herramienta, y T-N11.2.1 trae la aprobación con MAF.
- **C10.** La fila de privilegio mínimo no cita T-N12.7.1 (G6:L10692-L10718), que es donde se enseña con nombre, «agencia excesiva», y con ejemplo propio, EJ-N12.24. La fila de controles de entrada dice AUSENTE «como pieza de SDK»: como código propio está enseñado (G6:L8736).
- **C11.** «G4:L2632 … MENCIONADO (reparto, no permiso)». Es ENSEÑADO por reparto: la definición está («para que quien sólo consulta no tenga con qué escribir») y EJ-N11.11 lo corre. No es permiso por identidad del usuario; eso está en G6:L8098.

**Lo que comprobé y quedó como estaba.** Todas las citas marcadas ENSEÑADO de los dos lectores existen y dicen lo que la nota dice, salvo la de C3. Las citas de CG-GEN (L223, L477-L478, L616, L632, L637, L640-L642, L744, L769, L1020, L1024) y de HC (L36, L98, L103, L133, L273) están en `origin/main`. De las páginas oficiales abrí tres: la del Harness de MAF y la de permisos del Agent SDK confirman las citas del lector; la de permisos de Claude Code es nueva (§4). No abrí Semantic Kernel ni LangChain: siguen SIN VERIFICAR.

## 3. Respuesta al PO

> En parte, en las dos lecturas.
>
> 1) Incorporado a la guía 4: sí están las reglas, la memoria, las skills y los hooks, y cómo elegir entre ellos. Es la unidad «Skills y memoria» (U-N11.3): temas Skill, Memoria (con el CLAUDE.md) y «Elegir el mecanismo», más el contraste entre herramienta y skill del final (T-N11.6.3). La guía lo llama «agente de código»; la palabra «harness» se define una sola vez. No están los permisos: modos, reglas de permitir, preguntar y denegar, aprobación de comandos, sandbox y el riesgo de saltearlos. Tampoco las reglas por carpeta.
>
> 2) El harness de un agente embebido en la aplicación: en parte, y repartido. La guía 6 (U-N12.5, «Garantía y conducta» y «Agencia excesiva») y la guía 4 (U-N11.4) enseñan, con ejemplos corridos, instrucciones, reglas en el código de la herramienta, aprobación de la persona, herramientas mínimas y tope de vueltas. Faltan el Harness Agent de Microsoft Agent Framework, las skills dentro de un agente embebido, los permisos del Agent SDK de Claude (hoy sólo se lo nombra) y el aislamiento del proceso.
>
> Lo que falta puede ir a la 2.2 como dos temas nuevos de la guía 4, sin unidades nuevas.

## 4. Propuesta para la 2.2

Es una propuesta: descubre, no decide. Sigue la forma de los embeddings en la guía 6 (temas nuevos dentro de unidades que ya existen; el temario sigue en 98 unidades y la lámina general no cambia). Los ids exactos los fija el diseño.

**Tema nuevo 1, en la guía 4, U-N11.3, después de T-N11.3.3: «Permisos: qué puede hacer el agente de código sin preguntar».**

- Contenido: qué decide el agente de código y no el modelo (H1); los modos de permiso; las reglas de permitir, preguntar y denegar y su orden («Rules are evaluated in order: deny, then ask, then allow»); dónde se escriben y cómo se combinan entre niveles; el sandbox como capa aparte («OS-level enforcement»; «isn't a security boundary»); el riesgo de saltear permisos («Only use this mode in isolated environments like containers or VMs»); `tools`, `disallowedTools` y `permissionMode` del agente definido; las reglas por carpeta y por ruta, como término de apoyo. Fuente: https://code.claude.com/docs/en/permissions (abierta hoy), CG-GEN §8.1 y §9.2, y HC §2 a §4.
- Ejemplo del caso (construido, sin modelo): «No escribir nunca en la base de producción», en tres capas que se prueban por separado. La cuenta de consulta, que ya está corrida en PdC-5; un `settings.json` del repositorio del caso con sus reglas; y el guion de un hook al que se le pasa a mano el pedido de una herramienta y devuelve el rechazo. Lo que no se puede correr sin suscripción (que el agente respete el archivo en una sesión) queda SIN VERIFICAR, como hoy la skill.
- Correcciones que arrastra en T-N11.3.3: A:L1823 («Hook: lo único…»), la fila de producción de A:L1766, una rama de permisos en el diagrama de A:L1732, un punto en la lista de A:L1842, la entrada «Harness» en el glosario y la lámina LG-04 (P8). También el detalle de `Bash` de C5.

**Tema nuevo 2, en la guía 4, U-N11.4, después de T-N11.4.3: «El harness embebido: cuando el marco trae las reglas, las skills y la aprobación».**

- Contenido: el Harness Agent de MAF («the runtime scaffolding that turns a language model into an agent … applies approval policies», https://learn.microsoft.com/en-us/agent-framework/concepts/harness, actualizada el 1/11/2026): `AsHarnessAgent`, `HarnessInstructions` antes de `ChatOptions.Instructions`, y lo que viene encendido («Standing approvals and auto-approval rules are enabled by default»; «Agent Skills | Enabled by default in .NET and Go»). Al lado, en texto, el Agent SDK de Claude: los seis pasos de evaluación y su aviso, «`allowed_tools` does not constrain `bypassPermissions`» (https://code.claude.com/docs/en/agent-sdk/permissions). Y `needs_approval` del Agents SDK, para cerrar lo que A:L2648 deja abierto. Semantic Kernel y LangChain, sólo si el diseño abre sus páginas.
- Ejemplo del caso (construido y corrido contra el servidor Ollama local; las pruebas, sin modelo): el asistente de inspección de EJ-N11.12 armado con el Harness Agent. `registrar_bacheo` pide aprobación, la skill `registrar-bacheo` de EJ-N11.15 se carga dentro del agente, y una falla provocada muestra qué pasa al apagar la aprobación automática. Cierra el SIN VERIFICAR de A:L4747 («que un agente la siga») por el lado embebido. El ejemplo del Agent SDK de Claude pide clave: queda en texto.
- En la guía 6 no hay tema nuevo: dos remisiones, desde T-N12.5.3 y T-N12.7.1, al tema nuevo.

**Dependencias y riesgos.**

- La guía de capa de IA de Lab-Documentos no tiene el Harness Agent (sólo su bitácora N4). Con los embeddings, la fuente fue una sección nueva de esa guía, escrita por su sesión. Acá hay dos caminos: que esa sesión sume la sección (costo aparte, no incluido abajo) o que el tema se escriba desde las páginas oficiales y el ejemplo propio.
- El paquete `Microsoft.Agents.AI.Harness` no está en el `Directory.Packages.props` de los ejemplos. La versión se fija y se mide en el diseño; ninguna cifra de comportamiento por omisión se da por buena sin la corrida.
- Las páginas de Claude Code cambian seguido (traen números de versión en el texto): toda cita va con fecha de consulta.

**Fases y estimados** (miles de tokens). Anclados en lo medido para la ampliación de la guía 6: diseño 140, escritura y ejemplo 320, cohesión y armado 120, revisión 80. Son dos temas, como allá, pero con dos ejemplos en lugar de uno; por eso la escritura va en dos fases. El reparto de la escritura es un estimado mío, no una medida: se corrige al cerrar la primera fase.

| Fase | Qué | Estimado | Ancla |
| --- | --- | --- | --- |
| 1 | Diseño de los dos temas: ids, preguntas, fuentes abiertas y versión del paquete | 140 | el diseño de la guía 6 |
| 2 | Escritura del tema de permisos, su ejemplo sin modelo y las correcciones de T-N11.3.3 | 220 | dos tercios de la escritura de la guía 6: un tema y un ejemplo chico |
| 3 | Escritura del tema del harness embebido y su ejemplo corrido | 320 | la escritura de la guía 6: un ejemplo con paquete nuevo |
| 4 | Cohesión y armado: temario, glosario, LG-04, remisiones de la guía 6 | 120 | igual |
| 5 | Revisión | 80 | igual |
| | **Total** | **880** | |

**Variante corta:** sólo el tema 1 (fases 1 reducida, 2, 4 y 5). Cubre lo que le falta al título del PO en la lectura 1 y deja el embebido para después. Sin medida propia; del orden de la mitad.

**Para la 2.1 del martes 15/12, si la sesión dueña lo quiere tomar como errata:** A:L1823 afirma algo que las guías mismas contradicen (C7). Alcanza con sacar «lo único». Es una línea; el resto espera a la 2.2.
