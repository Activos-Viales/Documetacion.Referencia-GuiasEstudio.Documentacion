Dos partes: las siglas nuevas para `ART` §0 y las filas nuevas para `ART` §11. Son las que usan `Bloque-N11.md`, `Bloque-N12.md`, `Bloque-PUENTE.md`, `Bloque-COMPARATIVO.md`, `Filas-N5.md` y `Bloque-CATALOGO.md`, tomadas del §0 o la cabecera de N11, N12, ENM-A, ENM-B, ENM-C y de la carta 026 [E2]. Ninguna estaba en `ART` 1.5 §0 [E1: `grep -c -F` de cada sigla sobre `ART` §0, L31-L66 de la 1.5, 2026-12-08]; `PAN` figuraba sólo entre las «Otras» de N5 y aquí se fija. Rutas comprobadas con `ls` el 2026-12-08 [E1]. Revisiones: Lab-Documentos @ `19fa5b9` (2026-11-27); IA.Knowledge.Base @ `5ff3b68` (2026-12-06) [E1: `git log -1`].

## Parte 1 · Siglas para `ART` §0

| Sigla | Ruta o significado |
| --- | --- |
| `DEV` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md`, la devolución de quien pidió (667 líneas); se cita por línea, `DEV:L<n>` |
| `011` | Folio 011 de `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/actuaciones/` (`011-providencia-devolucion-y-version-2.md`), contrato de la versión 2.0 |
| `N11`, `N12` | Documentos de núcleo, versión 1.1, en `CT/OUTPUTs/Bitacoras/Nucleos/`: `11-Agentes-Orquestacion-Skills-Memoria.md` y `12-Capa-IA-Y-Aplicaciones-Conversacionales.md`; se citan por sección |
| `ENM-A`, `ENM-B`, `ENM-C` | Enmiendas, versión 1.1, en `CT/OUTPUTs/Bitacoras/Enmiendas/`: `ENM-A-N1-N5-Comparativo-Y-Pruebas.md`, `ENM-B-N7-N8-Puente-Y-Alcance.md`, `ENM-C-Forma-Caso-Y-Ruta.md` |
| `R1` … `R6` | Fichas de relevamiento `CT/OUTPUTs/Bitacoras/Relevamiento/R1-*.md` a `R6-*.md` (R5: método, preguntas y forma, con el descenso del mapa-simple en §1) |
| `RG/` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio/`, el repo de guías (destino; ENM-C C-2). `Ejemplos/…`, `02-Mapa-Conceptual/…` y `03-Metodos-Y-Marcos/…` son carpetas de `RG/` |
| `GIA/`; `AIL`, `CDF` | `LD/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/`; `GIA/Dot-Net-Integration-AI-Layer-Guide.md` (1.2.0) y `GIA/Conversational-Design-Framework-Guide.md` (1.6.0) |
| `AIX/`, `DEMO`, `LD01` | `GIA/Examples/` (17 ejemplos numerados por carpeta); `GIA/Demos/MovilidadUrbana.Asistente/README.md`; `GIA/Laminas/LEEME.md` |
| `KAI-x` | `IA/IA.Knowledge.Base/Knowledges/Knowledge-AI-Layer-x.md`: `KAI-Spec` (Integration-Designing-Specification), `KAI-Conv` (Conversational-Design), `KAI-Test` (Testing-Strategy), `KAI-Verif` (Verification-And-Acceptance); N12 usa además `Build`, `Chat`, `Corpus` y `Metodo` |
| `LE14`, `LE15` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/indexes/14_Asistente.md` y `…/15_Asistente-Medicion-Y-Verificacion.md` («vigente a 1f02f40»). `LAB/` es aquí la carpeta de la raíz, no la sigla `LAB/` de esta tabla |
| `LE@1f02f40` | `LE/` en `origin/main` = `1f02f40`. El clon local está atrasado: lo que sólo existe allí se marca Er (el asistente de EJ-N12.19, como EJ-N1.8, EJ-N5.4 y EJ-N5.14) |
| `CG-GEN`, `CG-MET` | `LD/Guides/IA/Claude-Guide/General-Guide.md`; `LD/Guides/IA/Claude-Guide/Metodologias-Guide.md` |
| `SDD-PROMPT` = `MPS` | `LD/Guides/IA/SDD-Guide/Metodologia-Prompting-SDD-Guide.md` (N11 la llama `SDD-PROMPT`; ENM-B, `MPS`: es el mismo archivo) |
| `KB-SKILL` | `IA/IA.Knowledge.Base/Adapters/agent-skills/cargar-conocimiento/SKILL.md` |
| `MS` | https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures, abierta el 2026-12-08 (`updated_at: 2026-12-04`) |
| `KB-CADM`, `KB-DTN` | `IA/IA.Knowledge.Base/Knowledges/Knowledge-Clean-Architecture-DataManager.md`; `…/Knowledge-DataTier-DataBase-Layer-Acceso-NET.md` |
| `PAN`, `E2G/` | `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md`; `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/`, la copia vigente de la serie E2E (`LD/Guides/Testing/E2E-Guide/` es la vieja y no se cita) |
| `CURSO` | https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course (la URL de `DEV:L32`), consultada el 2026-12-08; sin versión, «current as of June 2026» |
| `CC-EXT`, `MEM` | https://code.claude.com/docs/en/features-overview y https://code.claude.com/docs/en/memory, consultadas el 2026-12-08 |
| `CTX-EXISTENTE` | Contexto de `AIL` §3.2 (L383): la capa de IA se agrega a una aplicación que ya existe |
| `P-n`, `OA-xn` | Principios P-1 a P-10 de `AIL` §1.2 (L196-L216) y objetivos de aprendizaje de `AIL` §0.1 (L72-L105), citados por su rótulo en N12 |

## Parte 2 · Filas para `ART` §11 (fuentes principales)

| Fuente | Qué sostiene |
| --- | --- |
| `DEV` (líneas citadas); `011` §3 a §6 | Decisiones de quien pidió para la 2.0, propuestas [MC] evaluadas, Q8 a Q10 y restricciones 5 a 9 |
| `N11`, `N12` (1.1); `ENM-A`, `ENM-B`, `ENM-C` (1.1), 2026-12-08 | Guías 4 y 6, el comparativo de la guía 1, los temas nuevos de N5, la unidad puente y la forma de la 2.0 |
| `CG-GEN` §1.1, §3, §4, §7.1; `CG-MET` §1, §3, §6; `SDD-PROMPT:L46-L62`, `L647-L656`; `KB-SKILL` | Modelo, contexto, mecanismos, memoria, agentes y skills en la casa; la cadena SDD de la casa (EJ-N8.15) |
| `AIL` §0–§15, Anexos A y F; `CDF` §3–§13, Anexos A y E; `AIX/` (17 carpetas); `DEMO`; `LD01`; `KAI-*` | Capa de IA, diseño conversacional, escalera de agencia, versiones de la casa (verificadas el 2026-10-27), ejemplos existentes de las guías 4 y 6 |
| `LE14`, `LE15`; `LE@1f02f40` | El asistente de Lab-E2E y su medición (EJ-N12.19, Er) |
| `ARQ` §2.4, §7.1, §7.2 g, §7.4–§7.6; `KB-CADM` §4, §7; `KB-DTN` §2.2; `PAN` §4.2, §4.3, §11; `E2G/` (`Beginner-Guide.md` §6–§8, `Mapa-Del-Conjunto.md`) | El comparativo vista/servicio/DAL, sus modelos de persistencia, la prueba por capa y la serie E2E vigente |
| `MS`, 2026-12-08 | El esquema N-Layer y la plantilla de un solo proyecto según Microsoft (fuente oficial) |
| `CURSO`, `CC-EXT`, `MEM`, 2026-12-08; R5 §1.2-§1.4 | El ciclo del nivel de porción, las piezas del asistente con fuente oficial y los pasos del mapa-simple (U-N8.0) |
| https://pypi.org/pypi/<paquete>/json, https://api.nuget.org/v3-flatcontainer/<paquete>/index.json, https://registry.npmjs.org/<paquete>, https://nodejs.org/dist/index.json, https://www.python.org/api/v2/downloads/release/, https://hub.docker.com/v2/repositories/ollama/ollama/tags, 2026-12-08 | Versiones vigentes y fechas de las guías 4 y 6 [E1, consultas de las comisiones] |
| https://openai.github.io/openai-agents-python/ (portada, *quickstart*, LiteLLM); https://buildermethods.com/agent-os; https://agentskills.io/specification, 2026-12-08 | Citas de los marcos de la guía 4 (páginas abiertas). Versión del módulo de BMAD, de Agent OS y de Agent Skills: SIN VERIFICAR (BLOQUEO de la API de GitHub, N11 §10) |
| https://genai.owasp.org/llm-top-10/, LLM01 y LLM06:2025, 2026-12-08 | Estándar de T-N12.7.1 (fuente oficial) |
| https://www.nuget.org/packages/Microsoft.Playwright.NUnit, `…/NUnit`, `…/Microsoft.AspNetCore.Mvc.Testing`, `…/bunit`, `…/Testcontainers.PostgreSql`, 2026-12-08 | Versiones de las herramientas de la guía 2 (ENM-A B8) |
