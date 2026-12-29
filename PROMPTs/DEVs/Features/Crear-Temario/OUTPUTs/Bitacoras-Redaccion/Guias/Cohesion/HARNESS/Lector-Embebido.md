# Lector de lo embebido: H7, el harness de un agente que corre dentro de la aplicación

Pregunta del PO (vie 11/12/2026 20:13): «El harness: reglas, skills y permisos para que el agente no improvise», ¿está en la guía de agentes, *embedded*? Esta hoja responde la lectura 2: el agente **embebido en la app**. Relevado el vie 11/12/2026 a las 20:20 (-03). G4 = `Guias/04-Agentes/Agentes.md`; G6 = `Guias/06-Capa-IA/Capa-IA.md`; AIL = Lab-Documentos `origin/main` `ed622b1` (2026-12-09), guía de la capa de IA.

**Búsqueda.** grep -i en G4, G6 y AIL de: harness, arnés, aprob, approval, human-in-the-loop, permis, sandbox, guardrail, skill, hook, bypass, allowed, AGENTS.md, CLAUDE.md, Agent SDK, needs_approval, FunctionInvocationFilter, MaximumIterations, mínimo privilegio, AsHarnessAgent, SkillsProvider, canUseTool, settingSources; también en las fuentes `U-N11.*` y `U-N12.*`.

## 1. Qué de H7 enseña cada guía

| Pieza de H7 | G6 | G4 (U-N11.2 y U-N11.4) | AIL |
| --- | --- | --- | --- |
| Instrucciones del agente | ENSEÑADO. G6:L5582 `new ChatOptions { Instructions = …}` | ENSEÑADO. G4:L2960 «Las instrucciones del agente **no** van como un mensaje»; G4:L2642 `Agent(name=…, instructions=…)` | ENSEÑADO (§9.7, L1964: «Resuelve instrucciones propias») |
| Reglas en el código y no en el prompt | ENSEÑADO. G6:L8693 «El nivel del usuario decide qué herramientas se ofrecen, y el caso de uso lo vuelve a mirar» | ENSEÑADO. G4:L2571 «Las reglas del dato y la identidad van en el código de la herramienta, no en las instrucciones del modelo» | ENSEÑADO (P-6, L208) |
| Aprobación de herramientas (human-in-the-loop) | ENSEÑADO, con ejemplo y falla provocada. G6:L8718 `ApprovalRequiredAIFunction` «does not enforce…»; G6:L9282 «escribir sin aprobación» da 9 pruebas en rojo | ENSEÑADO con MAF. G4:L601 «EJ-N12.11 (E). Un agente con aprobación»; G4:L652 `servidor.Responder(d.Id, d.Aprobar)`. En LangChain, Agents SDK y SK: AUSENTE (G6:L12109: el grep en los tres ejemplos «no encontró ningún archivo») | ENSEÑADO (§9.5, L1897: `ToolApprovalRequestContent`, `CreateResponse`) |
| Herramientas permitidas según quién pide (privilegio mínimo) | ENSEÑADO. G6:L8098 «La de escritura sólo va si el usuario…»; G6:L8736 sin escritura si entró texto ajeno (P-6) | MENCIONADO. G4:L2632 `recepcion` sólo consulta y `registrador` sólo escribe (reparto, no permiso) | ENSEÑADO (P-6, L208, «con el mínimo privilegio») |
| Límites del bucle | ENSEÑADO. G6:L8935 `MaximumIterationsPerRequest = 3`; G6:L8922 «Tope de vueltas» | MENCIONADO. G4:L2273 «`recursion_limit` pone un tope»; G4:L2802 `max_turns=6` | ENSEÑADO (L1870 «Cortar el bucle»: es «una garantía del código») |
| Controles de entrada y salida (guardrails) | AUSENTE como pieza de SDK | MENCIONADO. G4:L2648 «los controles (*guardrails*) no se definieron» | AUSENTE |
| Skills en un agente embebido | AUSENTE | AUSENTE. G4:L2274, L2645 y L2965: «Skill … No hay» en LangChain, Agents SDK y MAF/SK | AUSENTE |
| Permisos y sandbox del proceso (archivos, shell, red) | AUSENTE (G6:L6600 aísla al servidor de modelos, no al agente) | AUSENTE | AUSENTE |
| Harness Agent de MAF (`Microsoft.Agents.AI.Harness`) | AUSENTE. «harness» sólo aparece por el *harness* de VS Code (G6:L7017) | AUSENTE. «harness» aparece una vez, citando a LangChain (G4:L2259: «aquí la palabra nombra la función que arma el bucle, no el agente de código de T-N11.3.3») | AUSENTE. «arnés» sólo como arnés de evaluación (L3578); está en la bitácora N4 (L572, L603), no en la guía |
| Agent SDK de Claude (harness de Claude Code embebido) | AUSENTE | MENCIONADO. G4:L2634 «Build production AI agents with Claude Code as a library … en esta guía se menciona y no tiene ejemplo» | AUSENTE |
| Hooks o middleware que deciden mecánicamente | AUSENTE como mecanismo del SDK. El eslabón `RegistroDeLlamadas` (G4:L3114) observa y no decide | AUSENTE | AUSENTE |

**Nivel de H7, por guía.** G6: PARCIAL. Enseña instrucciones, aprobación, privilegio mínimo y tope del bucle con M.E.AI pura; faltan skills, permisos del proceso, hooks y harness. G4 (U-N11.4): MENCIONADO. Instrucciones y topes de cada marco; la aprobación con MAF está en U-N11.2 (EJ-N12.11), no en U-N11.4; el Claude Agent SDK, sin ejemplo. AIL: PARCIAL, con la misma cobertura que G6, que la toma de ahí.

## 2. Qué trae hoy cada harness embebible (fuente oficial)

**MAF, Harness Agent.** https://learn.microsoft.com/en-us/agent-framework/concepts/harness (updated_at 2026-11-01). «An *agent harness* … is the runtime scaffolding that turns a language model into an agent … applies approval policies». La matriz trae tope de iteraciones, compactación, todos, modos plan/execute, memoria de archivos, «Tool approval | Standing approvals and auto-approval rules are enabled by default», «Agent Skills | Enabled by default in .NET and Go; opt-in … in Python», agentes en segundo plano, shell y *looping*. En .NET: `chatClient.AsHarnessAgent(new HarnessAgentOptions { HarnessInstructions = …, ChatOptions = new ChatOptions { Instructions = … } })`; se apaga cada pieza con `DisableAgentSkillsProvider`, `DisableToolAutoApproval`…. En Python: «`create_harness_agent` is released. Background agents, file access, and looping remain experimental».

**MAF, aprobación.** https://learn.microsoft.com/en-us/agent-framework/agents/tools/tool-approval (updated_at 2026-12-04). «When agents require any user input, for example to approve a function call, this is referred to as a human-in-the-loop pattern». Con el Harness: «Setting `DisableToolAutoApproval = true` … doesn't remove the approval requirement from an `ApprovalRequiredAIFunction`», y «Approval-response binding … remain enabled by default; their separate opt-outs are `DisableApprovalResponseBinding` and …». Confirma la bitácora N4 (L82, L603).

**MAF, skills.** https://learn.microsoft.com/en-us/agent-framework/agents/skills (updated_at 2026-12-04). «Agent Skills are portable packages of instructions, scripts, and resources…». Se cargan en cuatro etapas (anunciar, `load_skill`, `read_skill_resource`, `run_skill_script`), y «All three skill tools require approval by default».

**Claude Agent SDK, permisos.** https://code.claude.com/docs/en/agent-sdk/permissions (sin fecha). Orden de evaluación: «1. Hooks · 2. Deny rules · 3. Ask rules · 4. Permission mode · 5. Allow rules · 6. canUseTool callback». Modos: `default`, `dontAsk`, `acceptEdits`, `bypassPermissions`, `plan` y `auto`. Sobre el riesgo: «**`allowed_tools` does not constrain `bypassPermissions`**» y «Use with extreme caution. Claude has full system access in this mode».

**Claude Agent SDK, reglas, skills y hooks.** https://code.claude.com/docs/en/agent-sdk/claude-code-features (sin fecha). «Omitting `settingSources` is equivalent to `["user", "project", "local"]`». Con `"project"` se cargan CLAUDE.md y `.claude/rules/*.md`. De las skills: «skills load on demand … If you also pass a `tools` list, include `"Skill"`». De los hooks: «Run deterministic logic on tool calls (audit, block, transform) | Hooks».

**OpenAI Agents SDK.** https://openai.github.io/openai-agents-python/human_in_the_loop/ (sin fecha). «Set `needs_approval` to `True` to always require approval or provide an async function that decides per call». Se decide con «`state.approve(...)` or `state.reject(...)`» y se retoma con «`Runner.run(agent, state)`».

**Semantic Kernel y LangChain.** No se abrieron páginas: los filtros de invocación de SK y el *middleware* de human-in-the-loop de LangChain quedan SIN VERIFICAR.

## 3. Lo que no está en ninguna guía (candidato a la 2.2)

1. El **Harness Agent de MAF**: `AsHarnessAgent`, `HarnessInstructions` frente a `ChatOptions.Instructions`, y lo que trae encendido por omisión. Ninguna guía lo nombra; AIL tampoco.
2. **Skills dentro de un agente embebido**: `SkillsProvider` de MAF, `load_skill` y `run_skill_script`, y su aprobación por omisión. Las tres guías dicen «No hay».
3. **Aprobación que vive en el harness**: aprobaciones permanentes (*standing*), reglas de autoaprobación y *approval-response binding*. G6 enseña la aprobación de cada llamada; el binding queda en la bitácora N4.
4. **Permisos del Agent SDK de Claude**: los seis pasos, los modos, `allowedTools`/`disallowedTools`, `canUseTool`, el riesgo de `bypassPermissions` y `settingSources` para CLAUDE.md, reglas y skills. G4:L2634 sólo lo menciona.
5. **Hooks o middleware que deciden mecánicamente** (`PreToolUse` deny, middleware de MAF, filtros de SK): falta la frontera entre lo que se garantiza y lo que queda al criterio del modelo, en la app.
6. **Sandbox del proceso del agente** (archivos, shell, red, aislamiento por inquilino).
7. **`needs_approval` del Agents SDK** y los guardrails, que G4:L2648 nombra y no usa.

**Base de esta hoja.** §1, grep sobre los archivos (B3); §2, páginas oficiales abiertas hoy, con cita literal; §3, cruce de las dos. No se corrió ningún ejemplo.
