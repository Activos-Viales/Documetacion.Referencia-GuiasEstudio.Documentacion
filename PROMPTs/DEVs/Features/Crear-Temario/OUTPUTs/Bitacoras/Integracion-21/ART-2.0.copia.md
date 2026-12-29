| Campo | Valor |
| --- | --- |
| Documento | Temario de guías de estudio del proyecto de activos viales: descripción, contenidos y metodologías |
| Versión | 2.0 |
| Fecha | 2026-12-08 |
| Estado | APROBADO CON DEUDA (jurado de la versión 2.0, WF4c; la condición E-1 y las deudas E-2, E-3 y D-Q8 las aplicó la presidencia, folio 014). Revisado por quien pidió el 2026-12-08: aceptó las recomendaciones de §10 y sumó diez ajustes (AJ-1 a AJ-10, en `CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md`). Nueve entran en la **versión 2.1**, el primer paso después de su OK; AJ-5 (la guía de infraestructura) quedó **diferido** |
| Autor | redactor del artefacto (versión 1.0, carta `evidencia/015`), aplicador final (versión 1.1, carta `evidencia/018`) aplicador de la deuda (versión 1.2, carta `evidencia/023`), presidencia de la mesa (versiones 1.3 a 1.5, folios 008 a 010) e integración de la 2.0 (cartas 030 y 031, folio 012; aplicación final, carta 036) del expediente 0001 |
| Expediente | `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` |
| Audiencia | desarrolladores noveles: practicantes de la Tecnicatura en Programación, perfiles A, B y C |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice (`grep -n '^#'`), §2.1, §3.2 y §3.3 de `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md`; además `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3 |
| Insumos leídos | `001`; `002`; folios 003 a 006; `MAPA` §0–§1; `COH` y `NI` enteros; N1 a N9 §1, §3, §4 (y §5 para el catálogo); N10 §1, §3–§12; N8 §7.1. Para la versión 1.1: `CT/OUTPUTs/Bitacoras/Integracion/Critica-De-Completitud.md` y `Refutacion-Final.md` enteros; `COH` §2.1, §3, §4–§7; `NI` §4.2; `MAPA` §0 y §4; N1 §4 (U-N1.7, ficha de temas) y §5; N3 §0, §4 (U-N3.5) y §5; N4 §0 y §4; N5 §3 y §5; N6 §0 y §3.2; N9 §4 (U-N9.3, U-N9.4); N10 §2 y §7.1; las líneas del Plan, `ARQ` y el Profile citadas. Para la versión 1.2: `CT/OUTPUTs/Bitacoras/Integracion/Veredicto-Del-Jurado.md` §2 y §5, `Resolucion-Deuda-D1.analisis.md` y `Resolucion-Deuda-D1.refutacion.md`; la carta `evidencia/023`; y las líneas de `MSV`, `ESQ`, `EXC`, `P-README`, `PV-04`, `PC` y `NI` citadas en §1.2, §5.1.2 y §7. Para la versión 2.0: folios 010 a 012; `DEV` en las líneas citadas; `ENM-A`, `ENM-B` y `ENM-C` enteros; `N11` y `N12` §1, §6, §7 y «Propuestas [MC] evaluadas» |

# Temario de guías de estudio del proyecto de activos viales

## Índice

0. [Convención de anclas y marcas](#0-convención-de-anclas-y-marcas)
1. [Presentación](#1-presentación)
2. [Marco de referencia](#2-marco-de-referencia)
3. [Metodologías](#3-metodologías)
4. [Estructura del temario](#4-estructura-del-temario)
5. [Unidades y temas](#5-unidades-y-temas)
6. [Catálogo consolidado de ejemplos](#6-catálogo-consolidado-de-ejemplos)
7. [Caso de estudio](#7-caso-de-estudio)
8. [Plan de la construcción (Q7)](#8-plan-de-la-construcción-q7)
9. [Dictamen](#9-dictamen)
10. [Preguntas respondidas y abiertas](#10-preguntas-respondidas-y-abiertas)
11. [Trazabilidad y fuentes](#11-trazabilidad-y-fuentes)
12. [Control de cambios](#12-control-de-cambios)

## 0. Convención de anclas y marcas

Raíz de toda ruta: `/vm_ext/workspaces/workspace-dev`.

| Sigla | Ruta o significado |
| --- | --- |
| `CT/` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/` |
| `N1` … `N12` | Documentos de núcleo, versión 1.1, en `CT/OUTPUTs/Bitacoras/Nucleos/` (`01-Arquitectura-Clean-NET-Y-Dependencias.md` … `12-Capa-IA-Y-Aplicaciones-Conversacionales.md`); se citan por sección |
| `ENM-A`, `ENM-B`, `ENM-C` | Enmiendas 1.1 de la versión 2.0, en `CT/OUTPUTs/Bitacoras/Enmiendas/`: `ENM-A-N1-N5-Comparativo-Y-Pruebas.md`, `ENM-B-N7-N8-Puente-Y-Alcance.md` y `ENM-C-Forma-Caso-Y-Ruta.md`; se citan por punto (A1, B3, C-7…) |
| `DEV` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md`, la devolución 0001 de quien pidió; se cita por línea (`DEV:L<n>`). Lo marcado [MC] en ella es propuesta de Mi-Claudia, no decisión de quien pidió. Son [MC] las líneas L44 a L67 y las que empiezan con «>» antes de L554, salvo la nota de L7; desde L554 va el anexo B, el pedido de quien pidió (`DEV:L554`) [E1: `awk` sobre `DEV`, 2026-12-08]. Una cita a una línea [MC] que no lleva marca se lee «[MC] adoptada», por el ítem que la trata (`ENM-A`, `ENM-B`, `ENM-C`, `N11` o `N12`), cuyas «Propuestas [MC] evaluadas» dan la decisión y el motivo |
| `RG/`, `PRF` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio/`, el repo de guías (destino de la construcción); `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`, el Profile que se le aplica |
| `CURSO`, `MEM` | https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course, el curso de SDD del pedido (`DEV:L32`); https://code.claude.com/docs/en/memory. Consultadas el 2026-12-08 (`ENM-B` §0) |
| `MS` | https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures, abierta el 2026-12-08 (`ENM-A`, siglas) |
| `E2G/` | `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/`, la copia vigente de la serie E2E; `LD/Guides/Testing/E2E-Guide/` es la vieja y no se cita (`ENM-A` B4) |
| `MAPA`, `COH`, `NI` | `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md`, `…/00-Cohesion-Global.md`, `…/NI-Caso-De-Estudio.md` |
| `001`; `002` … `006` | Evidencia 001 (copia del tool-prompt) y actuaciones 002 a 006 de `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` |
| `PM`, `PC`, `PA` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/` `00_MASTER-INDEX.md`, `01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md` (en N6, `C:` y `A:`) |
| `FPT` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md`, fuente primaria de `PC` y `PA` |
| `S:` | `GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/` |
| `LD/`, `ARQ` | `LAB/Lab-Documentos/Lab-Documentos/`; `LD/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` |
| `LE/`, `MU/` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/`; `LE/src/MovilidadUrbana.Web/` |
| `IDEA` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md` |
| `KB-MESA`, `KB/` | `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md`; `IA/IA.Knowledge.Base/Knowledges/` |
| `KB-PANEL`; `MSV`, `ESQ` | `KB/Knowledge-Template-Blazor-Interactive-Server-Panel-De-Control.md`; `KB/Knowledge-Migraciones-SQL-Versionadas.md` (padre) y `KB/Knowledge-Migraciones-SQL-Versionadas-Esqueletos.md` (el que nombra el pedido) |
| `EXC`, `EFL` | `IA/IA.Knowledge.Base/Knowledges/Knowledge-Excepcion-A-Un-Conocimiento.md`; `IA/IA.Knowledge.Base/Knowledges/Knowledge-Versionado-Esquema-Base-De-Datos-EF-Layer.md` (la realización de EF Core) |
| `P-README`, `PV-04` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/README.md`; `…/ia-db/indexes/04_PROCEDENCIA-Y-VERSIONES.md` (vigencia del Plan, §1.2) |
| `LAB/` | `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/` (laboratorio de `ARQ`) |
| `IN/` y sus temarios | `CT/INPUTs/`. `TAQ` = `IN/Temarios-Arquitectura-En-Dot-Net.md`; `TST` y `STK` = `IN/Temario-Stack-Dot-NET.md`; `AUTH` = `IN/Temario-Web-API-Authentificacion.md`; `TDS` = `IN/Temario-Desarrollo-Software.md`; `ISDD` = `IN/Temario-SDD-En-Dot.NET.md`; `CONT` = `IN/Temario-Desarrollo-Contenedores.md`; `MAP` = `IN/Temario-Manejo-Mapas.md` |
| `REST`, `JWT/` | `LD/Guides/RestAPI/RestAPI-Guide.md`; `LD/Guides/RestAPI/Ejemplos/RestApiJwt/` |
| `DOC-UX`, `TPL`, `TCS` | `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md`; `…/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Plan.md` y `…/60-Desarrollo/Test-Cases.md` |
| `DOC-SDD`, `SDDG`, `TEM07` | `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/Spec-Driven-Development.md`; `LD/Guides/IA/SDD-Guide/Spec-Driven Development-SDD.md`; `LD/Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/TEM-07-Marco-SDD.md` |
| `SGD`; `EG`, `CE1`, `JG` | `LD/Guides/Metodologia-Agiles/Scrum-Guide/`; `SGD/Estudio-Guide.md`, `SGD/Caso-De-Estudio-1-Guide.md`, `SGD/ Metodologias-Agiles-Jira-Guide.md` (el nombre empieza con un espacio) |
| `GHF`, `N5X/`, `PV/` | `LD/Guides/GitFlow/Git-Flow-Guides/GitHubFlow-Practice-Guide/Guia-Practica-GitHubFlow.md`; `LD/Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/`; `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/` |
| `TUS` | Dos significados en los núcleos; aquí no se usa la sigla sola: N4 la usa para `LD/Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor` y N6, para la carpeta `LD/Guides/Media-File/Tus-Service/Demos/` |
| `LF-REF` | https://leafletjs.com/reference.html, referencia [19] del Plan (N9 §0) |
| Otras | Las que aparecen sólo dentro de un núcleo citado por sección (`GEN`, `CONV`, `PAN`, `TAUTH`, `MS-SEC`, etc.): en el §0 o la cabecera de ese núcleo. Fuente de esta tabla: el §0 o la cabecera de N1 a N10 [E1: `grep` de cada sigla, 2026-12-06] |
| `011` | Folio 011 de `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/actuaciones/` (`011-providencia-devolucion-y-version-2.md`), contrato de la versión 2.0 |
| `N11`, `N12` | Documentos de núcleo, versión 1.1, en `CT/OUTPUTs/Bitacoras/Nucleos/`: `11-Agentes-Orquestacion-Skills-Memoria.md` y `12-Capa-IA-Y-Aplicaciones-Conversacionales.md`; se citan por sección |
| `R1` … `R6` | Fichas de relevamiento `CT/OUTPUTs/Bitacoras/Relevamiento/R1-*.md` a `R6-*.md` (R5: método, preguntas y forma, con el descenso del mapa-simple en §1) |
| `GIA/`; `AIL`, `CDF` | `LD/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/`; `GIA/Dot-Net-Integration-AI-Layer-Guide.md` (1.2.0) y `GIA/Conversational-Design-Framework-Guide.md` (1.6.0) |
| `AIX/`, `DEMO`, `LD01` | `GIA/Examples/` (17 ejemplos numerados por carpeta); `GIA/Demos/MovilidadUrbana.Asistente/README.md`; `GIA/Laminas/LEEME.md` |
| `KAI-x` | `IA/IA.Knowledge.Base/Knowledges/Knowledge-AI-Layer-x.md`: `KAI-Spec` (Integration-Designing-Specification), `KAI-Conv` (Conversational-Design), `KAI-Test` (Testing-Strategy), `KAI-Verif` (Verification-And-Acceptance); N12 usa además `Build`, `Chat`, `Corpus` y `Metodo` |
| `LE14`, `LE15` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/indexes/14_Asistente.md` y `…/15_Asistente-Medicion-Y-Verificacion.md` («vigente a 1f02f40»). `LAB/` es aquí la carpeta de la raíz, no la sigla `LAB/` de esta tabla |
| `LE@1f02f40` | `LE/` en `origin/main` = `1f02f40`. El clon local está atrasado: lo que sólo existe allí se marca Er (el asistente de EJ-N12.19, como EJ-N1.8, EJ-N5.4 y EJ-N5.14) |
| `CG-GEN`, `CG-MET` | `LD/Guides/IA/Claude-Guide/General-Guide.md`; `LD/Guides/IA/Claude-Guide/Metodologias-Guide.md` |
| `SDD-PROMPT` = `MPS` | `LD/Guides/IA/SDD-Guide/Metodologia-Prompting-SDD-Guide.md` (N11 la llama `SDD-PROMPT`; ENM-B, `MPS`: es el mismo archivo) |
| `KB-SKILL` | `IA/IA.Knowledge.Base/Adapters/agent-skills/cargar-conocimiento/SKILL.md` |
| `KB-CADM`, `KB-DTN` | `IA/IA.Knowledge.Base/Knowledges/Knowledge-Clean-Architecture-DataManager.md`; `…/Knowledge-DataTier-DataBase-Layer-Acceso-NET.md` |
| `PAN` | `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md` (`E2G/`, más arriba) |
| `CC-EXT` | https://code.claude.com/docs/en/features-overview, consultada el 2026-12-08 (`MEM`, más arriba) |
| `CTX-EXISTENTE` | Contexto de `AIL` §3.2 (L383): la capa de IA se agrega a una aplicación que ya existe |
| `P-n`, `OA-xn` | Principios P-1 a P-10 de `AIL` §1.2 (L196-L216) y objetivos de aprendizaje de `AIL` §0.1 (L72-L105), citados por su rótulo en N12 |
| `PF/` | `IA/PROMPTs/IA.Prompts/PromptFramework/`, donde está el Profile `Profiles/Study-Guide-Documentation.md` [E1: `find`, 2026-12-08] |
| Siglas técnicas | MAF, Microsoft Agent Framework; SK, Semantic Kernel; MEAI o M.E.AI, Microsoft.Extensions.AI; MCP, Model Context Protocol: el protocolo con que un agente usa las herramientas y los datos de un servidor (T-N11.3.3) (`AIL:L109`). LLM, *Large Language Model*, modelo de lenguaje grande (`AIL:L4391`). RAG, *Retrieval-Augmented Generation*: recuperar fragmentos y responder con ellos (`AIL:L4395`; T-N12.4.3). OWASP, «The Open Source Foundation for Application Security» (https://owasp.org, 2026-12-08), autora de la lista de riesgos de T-N12.7.1 |

**Clases de ancla** (`IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3): [E1] comando con su salida; [E2] cita con archivo y línea, o documento de núcleo con su sección; [E3] contraejemplo; [E4] regla o restricción de los folios 002 y 011; [C] conjetura, que sólo funda una pregunta. Las mediciones [E1] de este documento son del 2026-12-06, con `ls`, `grep`, `sed` y `wc`; las que vienen de N11, N12 y las enmiendas, del 2026-12-08.

**Marcas** (N10 §6): **existente** (ruta verificada); **A CONSTRUIR** (lo produce la construcción, §1.4); **ILUSTRATIVO** (no sale de una fuente ni de una ejecución); **SIN VERIFICAR**. Estados de ejemplo: E existente; E\* sin salida registrada, que cuenta como A CONSTRUIR hasta pasar G2; Er sólo en el remoto; Ext externo; AC A CONSTRUIR. Toda marca de un núcleo se conserva.

**Regla de este documento.** Es la fase de integración del pedido (`001:L85`) [E4, F18]: no agrega contenido. Cada unidad, tema, pregunta y ejemplo remite a su núcleo o a la enmienda que lo cambió (`ENM-A`, `ENM-B`, `ENM-C`); cada decisión de integración, a `COH`, a `NI` o a `ENM-C`, que también ponen los rótulos `I0`…`I7`, `IC`, `X`, `ID-n`, `ID-2C`, `PdC-n`, `RL-n` y `CON-n`; cada decisión de quien pidió, a `DEV` por línea.

## 1. Presentación

### 1.1 Propósito y destinatarios

**Qué es.** Un temario para «estructurar guías de estudio y ejemplos de referencia conceptual de tecnologias para el desarrollo de un proyecto de activos viales» (`001:L15`) [E2]: decide qué se enseña, en qué orden y con qué método (`002` §2) [E4].

**Para quién.** Desarrolladores «que recien comienzan» (`001:L15`, F2) [E2]: practicantes de la Tecnicatura en Programación, perfiles A, B y C, que son los practicantes del Plan en su corte T-22 (`PC:L273-L277`, porciones A, B y C; vigencia en §1.2) [E2], en un organismo «Sin personal del organismo en .NET y PostgreSQL» (`PM:L91`) [E1: `sed -n 91p`].

**Qué entrega.** Unidades y temas con contenidos, preguntas, metodología, ejemplos, evaluación y marca PPS; metodologías; caso de estudio y plan de la construcción. Sus preguntas son Q1 a Q7 (`002` §3) y Q8 a Q10 (`011` §3), que vota el jurado (§9).

**Seis guías y dos complementos** (`DEV:L150-L160`; §4.1.1). El material se organiza en seis guías, cada una un documento autocontenido con su lámina, en el repo de guías `RG/` con el Profile `PRF` aplicado (`DEV:L142`, L397): 1, arquitectura .NET Clean; 2, pruebas; 3, desarrollo tradicional; 4, agentes, orquestación, skills y memoria; 5, desarrollo con SDD; 6, capa de IA y aplicaciones conversacionales. Entorno (N6) y mapas (N9) son complementos; N10 es el método. **Para qué sirven** (`DEV:L81-L83`) [E2]: son una referencia ordenada por tema, que un grupo consulta «ante un tema que traten»; la PPS usa una parte, por su ruta de lectura (§4.3.3), y otro grupo puede usar otra.

### 1.2 El proyecto de activos viales

El proyecto se define por dos documentos que nombra el pedido (`001:L19-L21`) [E2]:

- **El Plan de Trabajo** (`GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/README.md`): es el «plan de trabajo de una práctica profesional supervisada (PPS)» (README, L25) [E1: `sed -n`]. En su corte T-22 (ver «Vigencia del Plan», abajo), fija:
  - el compromiso: «Mínimo de **60 h por practicante**» y un techo de «Hasta **200 h**» (`PM:L44-L45`) [E1];
  - lo que se entrega con 60 h: relevamiento con geometría, catálogo v1, diseño y diccionario, tramo con superficie, bacheo, niveles 1 y 2 con fecha y autor, API y panel en contenedores con pruebas contra base real, documentación y defensa (`PC:L178`) [E2];
  - el stack: C# sobre .NET 10, arquitectura limpia, Blazor Interactive Server, ASP.NET Core Web API con OpenAPI, PostgreSQL con PostGIS, Leaflet con OpenStreetMap, QGIS integrado por los datos y Docker (`PC:L229-L237`) [E1: `sed -n '229,237p'`].

  **Vigencia del Plan.** Los documentos del Plan no son el último estado del trámite [E1: `sed -n` sobre cada línea, 2026-12-06]:
  1. Son «la foto del corte **T-22** (60/200 h)». Después hubo «un plan vertical T-24 (sólo en el repo compañero)» y luego «la vía PPS se cayó en favor de una nota *ad honorem* (2026-10-15)» (`P-README:L42-L44`).
  2. El Final T-22 no es el último estado del trámite («**No.** T-24 lo dejó desalineado y la vía PPS se cayó»); la nota *ad honorem* sí lo es («**Sí** (último documento producido)») (`PV-04:L134`, `PV-04:L137`).
  3. La fuente pide: «No hay que presentarlos como la decisión vigente sin aclarar lo de T-24 y la nota» (`PV-04:L139`).
  4. La nota toma «200 h como estimación propia»; «Fuera del marco PPS no rigen ni el mínimo de 60 h ni el tope» (`PV-04:L65`).
  5. Qué documento rige sigue abierto: «Abierto; decide el PO» (`PV-04:L156`).

  **Decisión** (quien pidió, respuesta a L-5, `DEV:L81-L83`; presidencia, folio 008). Las guías se ordenan **por tema**, no por el Plan (§4.3.1). El corte T-22 queda como **referencia de la ruta de lectura de la PPS y de sus marcas** (§4.3.3), porque es el único plan completo en el repositorio del proyecto (pasos 1 y 2). Las tareas T1 a T10 ordenan esa ruta y «esencial» se lee como prioridad de estudio de la PPS. Las horas y los hitos valen sólo en ese corte y llevan la marca «corte T-22». Si la ruta se arma sobre otro plan, se rehace la ruta y las guías no cambian (`DEV:L86`, [MC] adoptada en `ENM-C` C-7). Las citas textuales del Plan en este temario se conservan tal cual: su vigencia es la que dice este párrafo.
- **El relevamiento de SigmaVial** (`S:README.md`): el «relevamiento AS-IS por ingeniería inversa del sistema web SIGMAVIAL» (L3), sobre «IIS 10 + ASP.NET WebForms» y «sin API propia» (L31) [E1: `grep -n`]. Es **sistema de referencia**: su comportamiento es contraste, no requisito (T-N1.4.2), y sus datos no se copian: los ejemplos son sintéticos (N10 §3.5; K22).

La idea `Relevamiento-Tramos-Viales-V1` (`IDEA`) es la fuente temática de los ejemplos (`001:L40`, F8) [E2], no la fuente de alcance (`COH` §7, P-4).

### 1.3 Cómo se lee el temario

Primero el marco (§2) y las metodologías (§3); después la estructura, con las guías y las rutas de lectura (§4), y las fichas de unidades y temas (§5), agrupadas por guía y que remiten a su núcleo; luego ejemplos (§6), caso (§7), plan de la construcción (§8), dictamen (§9) y preguntas (§10). Un tema no se desarrolla aquí: es una ficha que la construcción convierte en una sección de su guía, con la plantilla de §3.1 (N10 §5; `ENM-C` C-2).

### 1.4 Qué es «la construcción»

**La construcción** (la segunda instancia del pedido) es la etapa en que se construye «el material bibliografico con sus ejemplos y pruebasd de concepto de itnegración» (`001:L53`) [E2], excluida de esta corrida (`002` §1, F10; §5) [E4]. Aquí no se redacta material ni se ejecuta nada: lo que falta va A CONSTRUIR o A PRODUCIR. Sus etapas, de 0 a 6, están en §3.3, y su plan, en §8. **Nada de la construcción arranca sin el OK de quien pidió** (`DEV:L471`; `011` §5, restricción 7) [E4].

## 2. Marco de referencia

El Profile pide escenarios, contextos y actores definidos una sola vez; un tema sin escenario ni contexto «sobra o está mal delimitado» (`MAPA` §1, que cita `PF/Profiles/Study-Guide-Documentation.md:L23-L35`) [E2]. Es el vocabulario común de todos los núcleos (`003` §2, punto 4) [E2].

### 2.1 Escenarios

| Id | Escenario | Núcleos |
| --- | --- | --- |
| E1 | Alta de un tramo con superficie y consulta de sólo lectura | N1 a N4; U-N1.9; N11 (sin la aplicación); N12 (la consulta por el asistente) |
| E2 | Alta de un activo (bacheo) con valores de catálogo | N2, N4, N5; U-N1.9; N11 (sin la aplicación); N12 (el registro, con aprobación) |
| E3 | Edición de geometría desde QGIS con cuenta propia | N9, N3 |
| E4 | Demostración en otra computadora, contenedores desde cero | N6, N5; N12 (U-N12.7) |
| E5 | Relevamiento sin señal: un toque crea el hallazgo | N4, N9, NI |
| E6 | Revisión en oficina: agrupamiento y tareas correctivas | N9, NI |
| E7 | Del problema a las tareas del equipo | N7, N8 (U-N8.0, con la porción E1); N11 |

Fuente: `MAPA` §1.1 [E2]; para U-N1.9, N11, U-N8.0 y N12, sus filas de §5.1.1, §5.4.1, §5.5.1 y §5.6.1 [E2]; su papel en el caso, en §7. El escenario conversacional propio (E8) no se adopta: es la pregunta PP-4 (§10.1). ESC-02 a ESC-08 de SigmaVial quedan como contexto de dominio (PROPUESTA DEL SEGMENTADOR).

### 2.2 Contextos

- **C1, método:** tradicional (B) o SDD (C), sobre la misma arquitectura.
- **C2, cliente:** web Blazor Server, que no funciona sin conexión, o captura MAUI sin conexión.
- **C3, alcance:** 60 h, Bloques 1 y 2, o Bloque 3.
- **C4, superficie del tramo:** el único contexto que cambia el cálculo (CTX-02).
- **C5, estado de carga del dato** (CTX-05).
- **CTX-EXISTENTE, aplicación que ya existe:** la capa de IA se agrega a una aplicación en marcha, la de la guía 1 (`AIL` §3.2, L383). Lo usa N12 en sus ocho unidades, con C1 y C2 (§5.6.1).

Fuente: `MAPA` §1.2 [E2]; CTX-EXISTENTE, `N12` §1.3 [E2].

### 2.3 Actores

Lector: el practicante, perfiles A, B y C. Evaluadores: los tutores. Usuarios de los ejemplos: consulta (nivel 1), carga (nivel 2), analista, administrador y técnico QGIS. Actores de la idea: planeamiento, revisión, cuadrilla, consulta y administración; en el caso entran planeamiento, consulta y administración, y la cuadrilla sólo en `X` (`NI` §1.1). Los roles RD-01 a 08 no son perfiles de seguridad. En la guía 6, el **inspector** es el usuario de consulta (nivel 1) o de carga (nivel 2) que habla con el asistente conversacional; el nombre es ILUSTRATIVO (§5.6.1). Fuente: `MAPA` §1.3 [E2]; el inspector, `N12` §4, U-N12.2 [E2]. IRI, PCI y TMDA no tienen expansión anclada y no se definen.

## 3. Metodologías

### 3.1 Didáctica: el método integrativo de preguntas y respuestas

**Origen.** Preguntas y respuestas que «deben servir para identificar el concepto», con el mapa-simple como «mejor ejemplo» (`001:L38`, F7) [E2].

**El patrón.** Cada concepto repite la misma secuencia: «pregunta y concepto, definición o negación, ejemplo, artefacto, flecha al siguiente» (R5 §2, citado en N10 §3.1). En el mapa: la pregunta «¿Qué valor concreto queremos entregar al finalizar este Sprint?», la negación «No es una lista de tareas.», un único caso conducido para todos los pasos, el par «Malo: Login, API, Base de datos» frente al bueno, y la flecha «Luego cada historia se transforma en tareas».

**Tres condiciones de una pregunta identificadora** (criterio de N10, §3.2) [E2]: (1) nombra una necesidad, no el término: «¿Qué es un repositorio?» no identifica nada (ILUSTRATIVO); (2) discrimina: un concepto vecino no la responde y el tema lo nombra en «qué no es»; (3) encadena: la respuesta produce el artefacto que la siguiente necesita.

**Qué integra el método** (N10 §3.6; sostenida en `COH` §7, P-2) [E2]: los conceptos entre sí, por la flecha; los temas en un único caso conducido, E1 → E2, con E3 a E7 como variaciones; y los focos B y C, cuya diferencia sobre la misma arquitectura muestra cada tema en el contexto C1.

```mermaid
flowchart LR
  P1[Pregunta del tema k] --> A1[Artefacto]
  A1 --> P2[Pregunta del tema k+1]
  P2 --> A2[Artefacto]
  C[Caso conducido E1 → E2] -.-> A1
  C -.-> A2
  C1{C1: B o C} -.-> A1
```

**Dos tipos de pregunta** (K11, N10 §3.5) [E2]: la **identificadora** abre cada concepto en la sección 2 de la plantilla; las **guías**, en la sección 5, sirven para producir o evaluar.

**Plantilla del tema** (N10 §4) [E2]. Siete secciones, en el orden de `CONV` y del Profile; el frontmatter es de la guía, no del tema (abajo, «Forma del material»):

| # | Sección | Qué lleva |
| --- | --- | --- |
| 1 | Resumen ejecutivo | Qué es, para qué sirve, a quién; abre con «Qué se aprende» y «Qué se necesita» |
| 2 | Definición | Por concepto: pregunta identificadora, respuesta en una frase, problema que resuelve, qué no es, ancla |
| 3 | Aplicación por escenario | E1 a E7 con lo que cambia por contexto; en C1, B frente a C |
| 4 | Ejemplos concretos | El paso del caso conducido, con las marcas de §0 |
| 5 | Preguntas guía | Producción y evaluación, más «¿cuándo no aplica?» |
| 6 | Criterios de calidad | Malo frente a bueno, antipatrones, «Puntos clave» |
| 7 | Anexo | Plantilla comentada del artefacto y lista de verificación |

El orden es fijo y ninguna sección se omite: si no aplica, se conserva y se explica. La sección 7 comenta la plantilla del artefacto, que es un archivo de su guía, y trae la lista de verificación (`DEV:L416`, [MC] adoptada; `ENM-C` C-12, R-N10.9).

**Forma del material** (`DEV:L397`, L596, decisión; `DEV:L399-L406`, [MC] adoptada; `ENM-C` C-2). Cada guía es **un documento autocontenido** en `RG/Guias/<nn>-<Nombre>/<Nombre>.md`, con índice y frontmatter YAML único. Adentro, **el capítulo es la unidad** (`U-…`) y **la sección es el tema**. Su título lleva el id («T-N1.1.2 Solución, proyecto, referencia»), que da un ancla estable. Cada sección tiene las siete partes, en orden fijo, y abre con una línea de datos: «Marca PPS: … · Escenarios: … · Ejemplos: …». El frontmatter de la guía lleva los campos de `REST` y `ARQ` (N10 §5.3), más `traces`, `guia`, `nucleos` y `escenarios`. `sdk_validado` es obligatorio si la guía tiene ejemplos con código y lista cada entorno con que se capturó una salida: el SDK de `global.json` y, en la guía 4, el de Python, con versión fijada al construir. **Autocontenido sin duplicar:** lo que una guía toma de otra lo resume en una o dos líneas y remite a la sección dueña. **Partición:** si la guía 1 queda inmanejable, se parte en cuatro documentos autocontenidos, uno por capa; lo decide el piloto con el largo medido. El Profile pide «Un documento por unidad temática del dominio, todos con la misma estructura interna» (`PRF:L47`): el capítulo es esa unidad, y no hace falta ficha de excepción.

**Láminas** (`DEV:L408`, L599–L639, decisión; `DEV:L410-L417`, [MC] adoptada; `ENM-C` C-3). Cada guía tiene una lámina conceptual en PNG (`Lamina-*.png`), que es su mapa conceptual visual y se diseña antes de escribir (`PRF:L23`). A su lado va su **fuente editable**, una definición de texto de la que se genera la imagen, como la LD-01 de Lab-Documentos (`LD/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Laminas/LEEME.md:L26-L29`: toda corrección se hace en el `.def.json`; el SVG no se edita a mano) [E2]. Su explicación va en texto en el documento. Las de las guías 1 y 2 comparten el stack; las de la 3 y la 5, el recorrido (la 5, con el mapa en dos niveles). La del conjunto va en `02-Mapa-Conceptual/`. **Excepción a mermaid:** las láminas; los diagramas chicos siguen en mermaid. Imágenes, en `Images/` de cada guía.

**Versiones** (`011` §5, restricción 9; `N11` §7, K-N11.2, regla que fija la presidencia para todas las guías, folio 012 §4) [E4]. Cada framework, biblioteca o herramienta va con su versión fija, su fuente oficial y la fecha de verificación; lo que no se verificó va SIN VERIFICAR. **Regla:** se fija la versión de la casa, la que usan los laboratorios y las guías de referencia; la versión vigente entra sólo con una corrida que la pruebe. Sin versión de la casa, se fija la vigente con su fecha, y la corrida del piloto la confirma. La guía 6 aplica la misma regla. Las herramientas que N1 a N9 nombran sin número en su fila (QGIS, NetTopologySuite, Npgsql, Docker Engine y Compose, GitHub Actions y Scalar) van con **versión: SIN VERIFICAR**; la mesa de la etapa 0 las fija con esta regla, con su fuente oficial y su fecha (veredicto de la 2.0, E-1). Las versiones se fijan en `global.json` y `Directory.Packages.props` (§6, «Dónde viven»).

**Ejemplo trabajado: el tramo.** ILUSTRATIVO (N10 §3.4). Pregunta: «¿Sobre qué unidad se ubica y se mide todo lo que hay en una ruta?». Respuesta: un segmento de ruta entre dos progresivas, la «unidad central» del dominio (`S:indexes/03_DOMINIO.md:L56`) [E2]. Qué no es: la ruta ni la zona (L51-L52). Caso: E1 (`PA:L205`). Malo: «Tramo 1, ruta 5»; bueno: «`RN99990020`, ruta `RN9999`, con progresivas de origen y de destino», valor sintético cuya no coincidencia con una ruta real queda SIN VERIFICAR. Artefacto: la fila del tramo, entrada de E2; flecha: «¿Qué cuelga de un tramo?».

**Marca PPS** (guías completas, de las que la PPS usa una parte: `DEV:L81-L83`, decisión de quien pidió; las marcas de la ruta: `DEV:L87`, [MC] adoptada, `ENM-C` C-8). Cada unidad y cada tema llevan «Marca PPS: …» con uno de cuatro valores: **esencial**, **complementario**, **opcional** o **sin fuente en el Plan**. Dice qué usa la PPS, **no** cuánto se desarrolla el tema: **toda guía va completa**. Las marcas son provisionales hasta que se arme la ruta RL-4 sobre el plan que rija (§4.3.3). En las tablas de §5, la columna «Marca PPS» lleva estos valores; donde una fila dice «sin fuente», se lee «sin fuente en el Plan». N8, N11 y N12 van enteros «sin fuente en el Plan», porque el Plan no nombra SDD, agentes ni IA en la aplicación (N8 §1.2; `N11` §1.2; `N12` §1.1) [E1 en cada núcleo]; en sus guías van completos (respuesta a L-1). **Criterios** (N10 §5.4, con sus anclas al corte T-22) [E2]: **esencial** si lo necesita el compromiso de 60 h (`PC:L178`) o es base exigida (C# y Git); **complementario** si lo necesitan los Bloques 1 y 2 (`PC:L179`), hasta 136 h, o 140 h en el perfil C (`PC:L57`, `L306`) [E1: `sed -n`]; **opcional** si es del Bloque 3 o el Plan no lo necesita (techo de 200 h, `PM:L45`); **sin fuente en el Plan** si la tabla no lo ubica. **Evaluación** (N10 §5.5): el punto de la definición de terminado (`PA:L239`) que ejercita, más una prueba de identificación [C: funda una pregunta al piloto]; si los tutores usan otro criterio, se reancla (L-4).

### 3.2 De desarrollo: tradicional (B) y SDD (C) sobre la misma arquitectura (A)

N1 es la arquitectura que B y C construyen de dos maneras (N1 §1.1; `001:L31-L34`) [E2]; SDD es «otro proceso para construir la misma arquitectura Clean» (N8 §1.1) [E2].
- **A · Clean en .NET.** La regla de dependencia es la de Microsoft, fuente [7] del Plan; la partición en `Domain` y `Application` es adaptación de `ARQ` y de la tarea 3, y se declara así (N1 §1.2; T-N1.2.2) [E2].
- **B · Tradicional.** Las disciplinas y marcos de `Temario-Desarrollo-Software.md`, que la frase del pedido cita (`002` §1, lectura 2) [E4], y el descenso del mapa: problema → visión → Product Goal → épica → historia → tarea → backlog → Sprint → incremento → hito (N7 §3.2) [E2].
- **C · SDD.** Sobre el mismo descenso de producto que B (U-N8.0, `ENM-B` §3.9), el ciclo del curso del pedido (constitución, Research, Specify, Clarify, Build) con los artefactos que comparte con Spec Kit (constitución, `spec.md`, `plan.md`, `tasks.md`); arcos de vuelta y siete propiedades de `DOC-SDD`, como su «criterio propio»; niveles de Böckeler (N8 §7.1, K7) [E2]. Que Spec Kit tenga Clarify: SIN VERIFICAR.

| Eje | B · tradicional (N7) | C · SDD (N8) |
| --- | --- | --- |
| Entrada | Historia «dado, cuando, entonces» de la tarea 2 (`PC:L338`) | La misma historia de T2, elegida para el período; después, la constitución y `spec.md` con IDs y criterios (`ENM-B` §3.9) |
| Paso intermedio | Tareas por capa en el orden de terminado (EJ-N7.9) | Clarify, `plan.md` y `tasks.md`, cada tarea con su criterio (EJ-N8.7, EJ-N8.8) |
| Construcción | Código escrito por el practicante | Código asistido, primero en un modo que no escribe (T-N8.3.3) |
| Verificación | Criterios demostrados ante un compañero; pruebas | Matriz criterio → prueba sin filas vacías (T-N8.4.1) |
| Revisión | Revisión del compañero (terminado, punto 4) | La misma, recorriendo los criterios de la spec (T-N8.4.3) |
| Fijo en los dos | Esqueleto EJ-N1.11, entorno U-N6.3, contrato EJ-N3.6, terminado `PA:L239`, datos sintéticos | ídem (`NI` §5.2) |

Cada unidad de §5 declara qué cambia con B y con C en su línea «Metodología». La integración en las dos líneas y la comparación de la misma porción están en §7.

### 3.3 De producción y evaluación del material

**Etapas de la construcción** (`DEV:L266`, L584, decisión: trazar todas las guías, mesas por capítulo, revisión por capítulo y una mesa final que da «coherencia y cohesión e integración… pero que no pierdan la identidad los temas»; `DEV:L268-L288`, [MC] adaptada; `ENM-C` C-6). Nada arranca sin el OK de quien pidió (`DEV:L471`).

| Etapa | Qué hace | Qué deja | Compuertas |
| --- | --- | --- | --- |
| 0 · Trazado | Capítulos, unidades, ejemplos y fuentes de cada guía, desde los «Insumos» de cada núcleo; marco (`01-…`) y plantilla; borrador de lámina | Índice y tabla capítulo → unidades. **Lo aprueba quien pidió antes de escribir** | G1 y G3 sobre el marco |
| 1 · Piloto | El tema **T-N1.1.2 Solución, proyecto, referencia** (U-N1.1) recorre el flujo completo de esta sección, con EJ-N1.1. Si no hay cómputo para repetir la salida de EJ-N1.1 con el SDK fijado (lo comprueba el coordinador al empezar), el piloto es **T-N7.3.3 Historia de usuario** (U-N7.3), con EJ-N7.3: es segundo porque no pide C# ni cómputo, no por la tabla de puntos. Mide G4 y responde la primera pregunta de PP-1, PP-2 y PP-4 de §10.1 (PP-4 por el folio 012, decisión 2); la carga de T3, segunda pregunta de PP-1, se mide en la etapa 2, y PP-3, con PdC-6 en la etapa 4. **Quién eligió:** la presidencia, en la resolución de la deuda D1 (folio 008); `DEV:L273` elige el mismo tema. **Quién lo conduce:** el coordinador (V-COO), que lleva «turnos, asignación de revisores y seguimiento de compuertas» (N10 §7.1) | Molde de capítulo y plantilla corregida; umbrales de G4 calibrados (A CONSTRUIR: los fija el piloto); costo por capítulo; decisión sobre partir la guía 1 | G1 a G5 |
| 2 · Escritura | Una mesa por guía (arquitectura .NET, pruebas, Scrum, agentes, SDD, capa de IA) y una por complemento (V-OPS; V-GIS). Cada mesa construye y captura los puntuales de sus capítulos, entre ellos los A CONSTRUIR y los E\* (80 A CONSTRUIR y 19 E\*, §6). En el orden de las guías (§4.3.1); de cada complemento, la parte que una guía usa va antes de esa guía: N6 por tramos (§4.2, §5.7.1), U-N6.1 a U-N6.3 antes de la guía 1, U-N6.4 y U-N6.5 después de la 1 y antes de U-N5.4, y U-N6.6, que pide N5, después de la 2 | Capítulos en archivos de trabajo de `CT/OUTPUTs/Bitacoras-Redaccion/` (las mesas no editan el mismo archivo); puntuales con `SALIDA.md` | G1 y G2, por tema |
| 3 · Revisión por capítulo | Otra mesa contrasta cada capítulo con sus fuentes y su código, y con el Profile | Capítulo corregido | G3 y G4, por tema |
| 4 · Integración del caso | Mesa del caso (V-COO, V-NET, V-QA, V-OPS; V-SDD y V-AGT en ID-2C; V-GIS en ID-3), sobre capítulos revisados: I0 e ID-1 por incrementos, con D8 resuelta antes de integrar I1 e I2; ID-2C, `Comparacion.md` e ID-3; PdC-4 y PdC-2, luego PdC-3 y PdC-1, PdC-6 y, en el Bloque 1, PdC-5 (`NI` §6) | `Integracion/`, con etiquetas y salidas | G2 con SDK fijo; G3 |
| 5 · Piezas transversales | Mesa de V-EDM, V-ACA, UX y V-NOV: `02-…` (estoy acá, preguntas de consulta, rutas, mapa-simple, mapa en dos niveles, lámina del conjunto), `03-…` y `Anexos/` (glosario y listas). Resumen y remiten al dueño (§4.1.1) | Piezas de `02-…`, `03-…` y `Anexos/` | G1 y G3 |
| 6 · Cohesión final | Una mesa lee todo junto: vocabulario, remisiones, dueño único, hilo del caso, glosario, láminas, preguntas de consulta (§8); arma los documentos en `RG/` | Guías integradas, mapa del conjunto, README | G5 por guía; verificación global contra el mapa (`PRF:L73`): huecos, solapamientos, contradicciones |

«Integración» nombra sólo la etapa 4 y los ID-n; la mesa final de `DEV:L266` es la «cohesión». Las guías se escriben con el método que enseñan en lo que hace a su proceso (trazado con forma de spec, capítulos como tareas, revisión contra criterios), pero la propia construcción **no** es ejemplo de la guía 5: metería un segundo caso, y el conducido es uno (`N10:L103`; `ENM-C` §4, fila 6).

```mermaid
flowchart LR
  E0[0 Trazado y OK] --> E1[1 Piloto] --> E2[2 Escritura] --> E3[3 Revisión]
  E3 --> E4[4 Integración del caso] --> E6[6 Cohesión final]
  E3 --> E5[5 Piezas transversales] --> E6
```

**Costo.** Cada etapa se estima y se carga a INFRA antes de lanzarla (`DEV:L288`, L490). La de las etapas 2 a 6 sale del costo del piloto. El consumo de un antecedente de otro objeto, como el manifiesto de Lab-E2E (`LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md:L148-L154`), no se traslada (R4).

**Roles.** Los de F14, más **V-AGT** (agentes y frameworks de agentes, guía 4) y **V-CAI** (capa de IA y diseño conversacional, guía 6) (`011` §6). **V-NOV**, el lector novato, en cada mesa de escritura y de revisión: marca dónde se pierde el destinatario, sin decidir contenido, y **no reemplaza a G4**, que sigue con un lector humano (R2). Quien escribe un capítulo no lo revisa. Los de F14 (con la correspondencia de la página editorial de O'Reilly, https://app.oreilly.com/authors/editorial.csp, consultada 2026-12-06; propuesta de N10 §7.1) [E2]:
- editor de material bibliográfico (V-EDM) = editor de desarrollo: plantilla, preguntas, nivel novel;
- editor de libros (V-EDL) = corrector de estilo: estilo y voz únicos;
- revisor técnico por foco: exactitud contra fuente o salida (V-NET, V-AGI, V-SDD, V-QA, V-GIS, V-WEB, V-UX y V-OPS). V-OPS, la voz devops de F14, revisa N6, que es la comisión en que intervino (N6 §2) [E2]; N10 §7.1 no la nombraba;
- especialista en contenidos académicos (V-ACA, F14): nivel novel anclado al Plan y objetivos con verbo observable (N10 §2; `MAPA` §0, «V-ACA va en todo núcleo temático») [E2];
- revisor novel (propuesta: un practicante): responde sin ayuda las preguntas identificadoras;
- coordinador (V-COO) = editor de desarrollo en la gestión: turnos, revisores, compuertas;
- productor (V-PRO) = editor de producción: orden, maquetación, enlaces, publicación e índice. Los códigos son los de `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` §0 (L42-L49) y N10 §7.1 [E2].

**Flujo por tema, dentro de las etapas 2 y 3** (N10 §7.2) [E2]:

```mermaid
flowchart TD
  P[Plan del tema: ficha de §5] --> B[Borrador con la plantilla de §3.1]
  B --> G1{G1 Forma}
  G1 -- falla --> B
  G1 --> E[Ejemplos: construir, ejecutar, capturar]
  E --> G2{G2 Evidencia}
  G2 -- falla --> E
  G2 --> T[Revisión técnica por foco]
  T --> G3{G3 Exactitud}
  G3 -- falla --> B
  G3 --> N[Lectura de un revisor novel]
  N --> G4{G4 Identificación}
  G4 -- falla --> B
  G4 --> D[Edición de desarrollo y de estilo]
  D --> G5{G5 Publicación}
  G5 -- falla --> D
  G5 --> PUB[Publicado e indexado]
  PUB -. hallazgos de lectores .-> B
```

**Criterios y compuertas** (N10 §7.3) [E2]. Cada una dice qué material malo la pasaría y con qué se combina:

| Compuerta | Qué verifica | Material malo que la pasaría | Se combina con |
| --- | --- | --- | --- |
| G1 Forma | Siete secciones, frontmatter, IDs, mermaid; las tres condiciones en cada pregunta | Frases vacías en la plantilla | G3, G4 |
| G2 Evidencia | Existentes con salida capturada y `sdk_validado`; ningún AC ni E\* publicado | Anclas que no sostienen lo afirmado | G3 |
| G3 Exactitud | Definiciones contra su fuente, ejemplos contra su salida | Un tema exacto que el novel no entiende | G4 |
| G4 Identificación | Con el concepto oculto, el novel nombra concepto y vecino | Preguntas que repiten el término | G1 |
| G5 Publicación | Estilo, enlaces, índice de la ia-db | Un tema sin las compuertas anteriores | G1 a G4 |

La vara son los cinco criterios del Profile: formativo, trazable, consistente, interconectado y verificable. **Umbrales de G4: A CONSTRUIR**, se miden en el piloto. Quien escribe un tema no lo aprueba (propuesta de N10 §7.4). G1 a G4 corren por tema; G5, por guía (`ENM-C` C-12, R-N10.7).

## 4. Estructura del temario

### 4.1 Los tres focos, sus derivados y las guías

Los tres focos de F5 quedan visibles: A en N1, con N2 y N3 como sus capas; B en N7; C en N8. Los derivados de F6 son N4, N5 y N9, y N6 concreta el «etc.». N11 es el fundamento de agentes que usan el foco C y la capa de IA (`N11` §1.1); N12, la IA dentro de la aplicación, es un derivado del foco A (`N12` §1.1) [E2]. N10 es la forma común y no tiene unidades (`003` §2; `COH` §1) [E2]. Hay **76 unidades**, más dos **fichas de hueco**, H-1 en N4 y H-2 en N6, que no cuentan como unidades porque su contenido está A CONSTRUIR (§5.1.5, §5.7.1).

```mermaid
flowchart TB
  F[Temario de activos viales] --> A[Foco A · Clean .NET]
  F --> B[Foco B · Tradicional]
  F --> C[Foco C · SDD]
  F --> D[Derivados F6]
  F -.forma.-> N10[N10 Método, forma y producción]
  A --> N1["N1 Clean y dependencias · 10 u."]
  A --> N2[N2 Persistencia versionada · 6 u.]
  A --> N3[N3 API e identidad · 7 u.]
  B --> N7[N7 Tradicional y Scrum · 7 u.]
  C --> N8["N8 SDD · 5 u."]
  N11["N11 Agentes, orquestación, skills y memoria · 6 u."] --> C
  A --> N12["N12 Capa de IA y conversación · 8 u."]
  N11 --> N12
  D --> N4[N4 Blazor, UI y flujo · 8 u.]
  D --> N5[N5 Testing · 8 u.]
  D --> N9[N9 Mapas y GIS · 5 u.]
  D --> N6[N6 Entorno, Git y CI · 6 u.]
  N1 & N2 & N3 & N4 & N5 & N6 & N7 & N8 & N9 --> NI[NI Caso de estudio]
```

#### 4.1.1 Las guías y su núcleo dueño

Lo decide quien pidió: una guía de arquitectura .NET con los fundamentos, y las demás usan .NET Clean como medio (`DEV:L150`); la de pruebas; la tradicional; la de SDD, en dos partes (`DEV:L152`, L581); una de capa de IA (`DEV:L156`, L644); una de agentes antes de la de SDD (`DEV:L158`), que quien pidió llama «guía 4» (`DEV:L651`) [E2]. El nombre dice SDD, no spec (`DEV:L160`, L646). La tabla y su cierre son [MC] adoptada (`DEV:L154`, L164–L176; `ENM-C` C-1). Las guías se nombran «guía 1» a «guía 6», nunca «G1»: G1 a G5 son las compuertas (§3.3).

| Guía | Núcleos dueños | Unidades | Qué hace |
| --- | --- | --- | --- |
| 1 · Arquitectura .NET Clean | N1, con N2, N3 y N4 como capas | 31 (N1 10, N2 6, N3 7, N4 8) | Fundamentos; abre con la apertura del comparativo Clean frente a vista/servicio/DAL (U-N1.9, `ENM-A` A1) |
| 2 · Pruebas: unitarias, de integración y E2E | N5 | 8 | Qué prueba lleva cada capa de la guía 1, con la E2E completa (`ENM-A` B1, B2) |
| 3 · Desarrollo tradicional | N7 | 7 | La 1 con las pruebas de la 2, por el mapa-simple |
| 4 · Agentes, orquestación, skills y memoria | N11 | 6 | Los conceptos y los seis marcos; sirve a la 5 y a la 6 |
| 5 · Desarrollo con SDD (parte 1, el diseño; parte 2, las pruebas) | N8, abierto por la unidad puente U-N8.0 (`ENM-B` §3.2) | 5 (U-N8.0 a U-N8.4) | La arquitectura de la 1, construida con SDD y con lo de la 4 |
| 6 · Capa de IA y aplicaciones conversacionales | N12 | 8 | La IA dentro de la aplicación; usa la 1, la 2 y la 4, con N3 y N4 (`N12` §9, propuesta 1), y de la 3, U-N7.3 (prerrequisito de U-N12.2) |
| Complemento · Entorno, contenedores, Git y CI | N6 | 6 | Lo usan la 1 (base en contenedor), la 2 (CI), la 3 y la 5 |
| Complemento · Mapas y GIS | N9 | 5 | Lo usan las guías 3 y 5 en el escenario del tramo (E3) |
| — | N10 | — | No es guía: es el método (§3.1, §3.3, §5.8); sus lectores son los autores |

Cada unidad tiene una sola guía dueña. **Regla:** un tema tiene un solo lugar dueño; las demás guías lo nombran en una línea y remiten a su sección (`DEV:L279`, [MC] adoptada). **Dueños de los temas con más de un lugar:**
- el comparativo Clean frente a vista/servicio/DAL, U-N1.9 en la guía 1 (`ENM-A` A1); «la prueba depende de la capa», T-N5.1.4 en la guía 2 (`ENM-A` B1);
- el mapa en dos niveles, la unidad puente U-N8.0 de la guía 5 (`ENM-B` §3.2; `DEV:L109`); tradicional frente a SDD, U-N8.1, con `Comparacion.md` (EJ-N8.10) como su ejemplo medido;
- modelo, contexto, herramienta, agente, orquestación, skill, memoria y MCP como concepto, N11 en la guía 4 (`DEV:L164`, [MC] adoptada; `N11` §1.1); la constitución como artefacto SDD sigue en T-N8.2.1, y N8 usa las piezas sin construirlas (`ENM-B` §3.5);
- la capa de IA dentro de la aplicación, N12 en la guía 6 (`N12` §1.2);
- qué suites corren en cada integración, U-N5.8 en la guía 2; el pipeline, N6 (`ENM-A` B6).

`03-Metodos-Y-Marcos/`, `Mapa-En-Dos-Niveles.md` y las láminas sólo resumen y remiten. Los capítulos de pruebas de las guías 3 y 5 aplican temas de la guía 2 y no son dueños de ninguno (`DEV:L403`, [MC] adoptada; `ENM-A` B5). Las guías 1, 3 y 5 son los focos A, B y C del pedido; la 2 sube N5 de derivado a guía.

### 4.2 Dependencias entre núcleos

Grafo corregido por la integración desde el §6 de cada núcleo (`COH` §2.2-§2.3) [E2]: doce flechas nuevas; **N6 se parte** (U-N6.1 a 6.3 antes de N2; U-N6.4 y 6.5 después de N3 y N4) y **N9 va en dos tramos**, porque la tarea 3 pide sus partes conceptuales.

```mermaid
flowchart LR
  N10[N10 forma] -.-> N7 & N1
  N7 -->|historias, diccionario, matriz| N1 & N2 & N3 & N4
  N6a[N6 · U-N6.1 a 6.3] -->|Git, base en contenedor| N2 & N9
  N1 -->|entidades, puertos, casos de uso| N2 & N3 & N9
  N2 -->|esquema, cuentas| N3 & N9
  N3 -->|endpoints, ingreso, autor| N4 & N9 & N2
  N4 -->|panel, interop| N9
  N2 & N3 & N4 --> N6b[N6 · U-N6.4 y 6.5]
  N1 & N2 & N3 & N4 & N9 & N6b -->|objeto a probar| N5
  N7 -->|aceptación, terminado| N5
  N1 & N7 & N5 & N3 & N6a -->|arquitectura, intención, verificación, contrato, ramas| N8
  N1 -->|caso de uso como herramienta| N11[N11]
  N11 -->|agente, subagente, skill, memoria| N8
  N1 & N3 & N4 & N5 & N7 & N11 --> N12[N12]
  N6b & N8 -.lectura.-> N12
  N5 & N6b & N8 & N9 & N7 --> NI[NI]
```

**Flechas de la 2.0** (`N11` §6; `N12` §6; `ENM-B` §3.1) [E2]. N1 → N11 sólo por T-N11.4.3, el caso de uso que envuelve una herramienta; N11 → N8, porque la unidad puente y los temas de N8 usan las piezas por su id (U-N11.2 y U-N11.3 son prerrequisito de U-N8.0); N1, N3, N4, N5, N7 y N11 → N12, y de lectura N6b (U-N6.5) y N8 (U-N8.4). Sin ciclo: que U-N8.1 se lea antes de U-N11.5 es recomendación de lectura, no prerrequisito. N11 y N12 no alimentan a `NI` (`N12` §7, K-N12.1).

### 4.3 Orden de las guías y rutas de lectura

Lo decide quien pidió: las guías son referencia para consultar «ante un tema que traten», y la PPS tal vez use el 20 % (`DEV:L81-L83`) [E2]. De [MC], adoptado (`DEV:L86`; `ENM-C` C-7): orden por tema; el plan de la PPS sólo da su ruta de lectura.

#### 4.3.1 Orden de las guías, por tema

1 → 2 → 3 → 4 → 5 → 6. Cada guía se apoya en las anteriores. Dentro de cada guía, los capítulos siguen las dependencias de §4.2, no las horas del Plan. Una dependencia queda invertida: N7 alimenta a N1 con «historias, diccionario, matriz» (§4.2) y la guía 3 va después de la 1. Esos artefactos del caso están **dados** en `01-Marco-De-Referencia/Caso-De-Estudio.md`; la guía 1 los usa como dato, los nombra en una línea y remite a la 3, que enseña a producirlos. En la guía 1, la apertura del comparativo (T-N1.9.1 y T-N1.9.2) va antes de U-N1.1, y su cierre (T-N1.9.3 y T-N1.9.4), después de U-N1.5 (`ENM-A`, §2, desacuerdo 1). En la guía 4, el ciclo se hace primero a mano y después se captura en skills y subagentes (`ENM-B` §2, objeción de V-ACA, que el orden de N11 resuelve). La misma inversión rige en la guía 2: U-N5.6 usa como dato las historias con criterios del caso y remite a U-N7.3. U-N5.8 se parte: la CI va en la guía 2, y la verificación de la spec, que pide U-N8.4, va en la parte 2 de la guía 5 (§5.5.2) (veredicto de la 2.0, E-2).

#### 4.3.2 Rutas de lectura

`DEV:L253-L258`, [MC] adoptada con ids (`ENM-C` C-7):

| Id | Para quién | Recorrido |
| --- | --- | --- |
| RL-1 | El novato | Entra por el caso y su problema (`Caso-De-Estudio.md`, `Estoy-Aca-Que-Aplico.md`), que dan las preguntas que se hace (`DEV:L117-L119`); 1, 2 y 3; después, 4 y 5 si va a trabajar con SDD |
| RL-2 | Quien conoce el ciclo tradicional y pasa a SDD | 1, 2, 4 y 5 |
| RL-3 | El grupo que integra IA en la aplicación | 1, 2, 4 y 6, más U-N7.3 de la guía 3 (historias y criterios) antes de U-N12.2, que la pide (§5.6.1) |
| RL-4 | La PPS | La que fija su plan, con las marcas PPS (4.3.3) |
| RL-5 | Quien consulta un tema suelto | Por pregunta, desde `Preguntas-De-Consulta.md` y el mapa conceptual, a la sección dueña (§8) |

Los complementos se leen en el paso de cada ruta que los usa. El caso de estudio es el hilo de las guías 3 y 5 (§7). RL-1 entra por el caso: sin esa entrada, el novato empieza por las capas de Clean sin la cadena de preguntas de la PoC. En el repo, las rutas están en `02-Mapa-Conceptual/Rutas-De-Lectura.md`.

#### 4.3.3 Ruta de la PPS (corte T-22, provisional)

Es la ruta de lectura RL-4, no el orden de las guías. Si se arma sobre T-24 o sobre lo que siga a la nota *ad honorem*, se rehace esta subsección y las guías no cambian (`DEV:L86`). Sus marcas son las de §3.1, «Marca PPS».

**Fundamento** (`COH` §3.1) [E2]. Ninguna fuente pedagógica fija la secuencia: la ruta se ancla a las tareas T1 a T10 del Plan y a sus hitos por horas (`PA:L384-L393`; `PC:L382-L389`). **No hay fuente para horas por unidad**: se fija orden y tramo, no duración.

**Corte T-22.** Tareas, tramos y horas de esta subsección son los del Plan en su corte T-22: «4 fases y 10 tareas»; después hubo un plan vertical T-24 con 6 fases y 12 tareas (`PM:L13-L14`, «Vigencia (leer antes de usar)») [E1: `sed -n 13,14p`]. «Tramo», en esta subsección, es el tramo de horas del Plan, no el tramo vial.

**Recorrido esencial, dentro de las 60 h** (`COH` §3.2, corregido por la aplicación final para que ningún prerrequisito quede en un tramo posterior) [E2]. La flecha indica orden; el punto y coma separa líneas que avanzan en paralelo.

| Tramo de horas del Plan (corte T-22) | Unidades, en orden |
| --- | --- |
| Base, en paralelo desde el inicio | U-N1.0 (C#); U-N6.1 (Git) |
| T1–T2, hasta 16 h | U-N7.1 (parte esencial) → U-N7.2 → U-N7.3; U-N9.1 → U-N9.2 (sin T-N9.2.5) |
| T3, hasta 32 h | T-N1.9.1 → T-N1.9.2 (apertura del comparativo) → U-N1.1 → U-N1.2 → U-N1.3 → U-N1.4, con U-N7.4 en paralelo; U-N1.7 en su parte de ADR (T-N1.7.1, T-N1.7.2), después de U-N1.2; U-N2.1 (diccionario al esquema); T-N9.3.5 y T-N9.4.5, con su base T-N9.3.1, T-N9.3.2, T-N9.4.1 y T-N9.4.3, sólo en su parte conceptual |
| T4 | U-N7.5 → U-N7.6 esencial (Sprint Goal, Daily Scrum, Review); U-N7.7; U-N5.1 → U-N5.6; forma de las métricas de T-N5.7.3; la matriz de U-N3.4 como documento (nivel × operación) |
| T5, primera integración a 36 h | U-N6.2 → U-N6.3; U-N1.5 con U-N5.2 → T-N1.9.3 → T-N1.9.4 (cierre del comparativo) → U-N3.1 sobre la entidad de ejemplo → U-N3.3 (ingreso del panel, `PC:L277`); U-N4.1 → U-N3.3; U-N1.6 con la prueba de arquitectura (K-I.2); T-N1.7.3 (ficha de paquete, versiones fijadas); U-N3.5 en su parte esencial (cadena de conexión) |
| T6–T7, hasta 51 h | U-N2.2 → U-N2.3 → U-N2.4; U-N3.1 sobre el tramo → U-N3.2 → U-N3.4 (niveles 1 y 2), que completa U-N3.3 con el 403 → U-N5.3; U-N2.5 (columnas de fecha y autor) → U-N3.6 → prueba de autor de U-N2.5; U-N4.2 → U-N4.3 (después de U-N3.1) → U-N4.5 (después de U-N3.4); U-N6.4 → U-N6.5 → U-N5.4 |
| T8, validada a 51 h | U-N4.7 (usabilidad del alta) → U-N5.7 |
| T9–T10, horas 52 a 60 | T-N6.5.4 (guía de instalación); fichas de hueco H-1 (guía de usuario por nivel, N4) y H-2 (manual técnico, N6), A CONSTRUIR |

Con la apertura del comparativo marcada esencial en T3, el tope de 32 h de T3 no se volvió a medir: SIN VERIFICAR (`ENM-A` A3; pregunta P-ENM-A.4, §10, junto a PP-1).

**Comprobación «prerrequisito → tramo».** Se cotejaron los prerrequisitos de las unidades esenciales de §5 con la tabla anterior. Las filas que, sin resolver, apuntarían hacia adelante y cómo se resuelven (hallazgo H-INT.1 de la refutación final; el historial, en §12):

| Unidad | Pide | Problema | Resolución | Ancla |
| --- | --- | --- | --- | --- |
| U-N1.7 (T3) | U-N1.6 (T5) | hacia adelante | Se parte como la parte N1: el ADR en T3, sobre U-N1.2; la ficha de paquete (T-N1.7.3), en T5, después de U-N1.6 | N1 §4, U-N1.7, Nivel: «ADR en la T3, a las 32 h; versiones fijadas en la T5» [E2] |
| U-N5.6 (T4) | U-N5.1 (T5) | hacia adelante | U-N5.1 pasa a T4; sólo pide U-N1.2 (T3) | §5.2.1 |
| U-N3.5 (T5) | U-N3.3 (T5) | hacia adelante | Se corrige el prerrequisito: U-N3.3 sólo lo pide la clave de firma, que es JWT y queda sin fuente; la parte esencial es la cadena de conexión («Contraseñas fuera del repo», `PA:L262`). La clave de firma va después de U-N3.1 → U-N3.3, en T5 | N3 §4, U-N3.5 [E2]; H-INT.3 |
| T-N9.3.1, T-N9.3.2 (T3) | T-N2.2.2, U-N6.2 | hacia adelante | En T3 se estudia sólo la parte conceptual que pide la tarea 3; esos prerrequisitos son de la práctica, complementaria | N9 §4, U-N9.3 y U-N9.4, Nivel [E2] |
| T-N9.4.1, T-N9.4.3 (T3) | U-N3.1, U-N4.6 | hacia adelante | Ídem: la construcción del mapa es complementaria | N9 §4, U-N9.4, Nivel [E2] |
| Matriz de U-N3.4 (T4) | U-N3.3 (T5) | hacia adelante | En T4 se escribe la matriz como documento de la tarea 4, que sólo pide U-N7.3 y U-N7.5; las políticas, en T6–T7 | `COH` §2.1, fila U-N3.4 [E2]; `PC:L340` |
| U-N2.5 ↔ U-N3.6 | uno al otro | ciclo | Se corta en tres pasos: columnas de fecha y autor (N2) → identidad del autor (N3) → prueba de autor por vía (U-N2.5) | `COH` §2.1, filas U-N2.5 y U-N3.6 [E2]; `COH` §5, S-1 |
| U-N5.4 | U-N6.5 | mismo tramo, sin orden | U-N6.5 antes de U-N5.4 | §5.2.1 |
| U-N5.7 | U-N4.7 | mismo tramo, sin orden | U-N4.7 antes de U-N5.7 | §5.2.1 |
| U-N1.6 (T5) | U-N6.5, para la evaluación (DoD 4) | evaluación hacia adelante | Se estudia en T5; su evaluación «levanta desde cero» se cierra en T6–T7, con U-N6.5. Queda declarado | `COH` §2.1, fila U-N1.6 [E2] |
| U-N3.3 (T5; I1 en §7) | U-N3.1; U-N4.1, para el ingreso del panel | §4.3 y §7 deben coincidir | U-N3.1 (entidad de ejemplo) y U-N3.3 (ingreso) a T5, con U-N4.1 antes; el 403, en T6–T7 con U-N3.4 (resolución de la deuda D1, folio 008) | `PC:L277`; N3 §4, U-N3.3, Nivel [E2]; deuda D1 |

**Ruta C.** Sus prerrequisitos son los de §5.5: U-N8.0 va después de U-N7.5 y de U-N11.2 y U-N11.3, con su prerrequisito U-N11.1. Ningún tramo de la tabla de arriba ubica U-N11.1 a U-N11.3, porque el Plan no nombra agentes: si la ruta toma C, entran antes de U-N8.0 y su costo en horas queda SIN VERIFICAR, como el de la apertura de U-N1.9 (P-ENM-A.4); U-N8.1 a U-N8.3, después de T5, porque piden U-N1.6, U-N5.2, U-N6.1 y U-N7.3 a U-N7.5; U-N8.4, en T6–T7, después de U-N3.2 y U-N5.3. Se aplica sobre la porción conducida de E1. L-1 está respondida (`DEV:L81-L83`): N8 va completo en la guía 5; si la ruta de la PPS toma C, se recomienda U-N8.0 y el núcleo de K-N8.1, T-N8.2.2 y T-N8.4.1 (`ENM-B` §3.9).

**Incrementos del caso con sus hitos** (corte T-22). Los incrementos I0 a I7 son etapas del caso (§7); sus hitos en horas son de esta ruta (`ENM-C` C-4, C-9):

| Inc. | Hito (corte T-22) |
| --- | --- |
| I0 | T1–T4, 16 y 32 h |
| I1 | 36 h |
| I2 | 39 h |
| I3 | 45 h |
| I4 | 46–49 h |
| I5 | 51–60 h |
| IC | según la ruta de la PPS |
| I6 | 92 h |
| I7 | 128 h; aceptación a 136 h |
| X | — |

**Lo que va hasta las 200 h** (`COH` §3.3) [E2]:
- **complementario (hasta 136 h):** U-N2.6; U-N2.5 desde QGIS; cuentas de técnico y consulta de U-N3.4; U-N4.4; U-N4.6; práctica de U-N9.3 y U-N9.4; T-N9.2.5; restauración de U-N6.5;
- **opcional:** U-N1.8; U-N3.7; U-N4.8; U-N5.5 (completa en la guía 2); U-N6.6 (condicionado); U-N9.5; Planning, Sprint Backlog y Retrospective de U-N7.6;
- **sin fuente en el Plan:** N8 entero; N11 y N12 enteros.
- **U-N5.8, partida** (K-I.4): su parte de CI tiene la marca de U-N6.6, opcional condicionado; su parte de verificación de la spec, la de N8, sin fuente en el Plan. Es la misma marca que figura en su fila de §5.2.1.

### 4.4 Decisiones de integración que cambian lo que dicen los núcleos

Las cinco contradicciones entre núcleos se resolvieron con ancla (`COH` §6) [E2]. Rigen sobre el texto de los núcleos en todo este documento:

- **K-I.1:** en los **ejemplos del temario** el panel **consume la API** por loopback, con su cookie (`PC:L232`; `ARQ:L2424`; `KB-PANEL:L149`). Es una decisión del temario para sus ejemplos, no del proyecto: la T3 pide «justificar la plataforma con fuentes oficiales y ADR» (`PC:L339`), y `PC:L230` sólo dice reglas «compartidas por panel y API» [E1: `sed -n`]. Por eso U-N1.7 enseña el criterio de `ARQ:L2424` como pregunta del ADR, con las dos variantes (panel en el mismo proceso o panel que consume la API), y lo que depende de esta elección vale **en la variante de los ejemplos**: `Contracts` (T-N1.6.3) y la propagación de identidad son esenciales allí; si el ADR del proyecto elige la otra variante, vuelven al nivel de su núcleo (sin fuente en N1). `COH` §6 ya lo dice: «El ADR de la T3 sigue siendo del proyecto: el temario enseña el criterio de `ARQ:L2424`».
- **K-I.2:** la prueba de arquitectura es **esencial**, en N5 (EJ-N5.14) y referida desde U-N1.6. El nivel es lectura de la métrica de mantenibilidad de la T4, «dirección de dependencias entre capas […] con pruebas en verde en cada integración» (`FPT:L623-L625`) [E1: `sed -n`]: el Plan pide una métrica, no una unidad. Las referencias entre proyectos hacen cumplir la regla al compilar, pero «no impiden que alguien agregue una referencia prohibida» (`COH` §6): eso lo detecta la prueba. Tema que la enseña: T-N5.7.3 (§5.2.1).
- **K-I.3:** la aceptación se **demuestra y se traza** (`PA:L239`; `PC:L344`); automatizarla es opcional.
- **K-I.4:** la CI es **opcional condicionada**; la base de las pruebas es la del **Compose** (`PC:L236`).
- **K-I.5:** .NET 10 LTS y Leaflet **1.9.4**, no la beta. La versión sale de `LF-REF`, que lista la 1.9.4 como estable (N9 §11, a; `COH` §6); el Plan sólo pide «versiones fijadas» (`PC:L341`) [E1: `sed -n 341p`].

Además, `NI` §5.1 (K-NI.1) reorienta EJ-N1.16: la porción comparada es **E1** («`AltaDeTramo` con B y con C; el bacheo, como extensión»).

### 4.5 Cobertura de las capacidades del proyecto

Las 16 capacidades que exige el proyecto, con la unidad que las cubre (`COH` §4, que toma R1 §3 y el §4 de cada núcleo) [E2]:

| # | Capacidad | Unidades | Estado |
| --- | --- | --- | --- |
| 1 | C# sobre .NET 10 y arquitectura limpia | U-N1.0 a U-N1.6; U-N6.3 | Cubierta |
| 2 | Blazor Interactive Server | U-N4.1 a U-N4.7 | Cubierta |
| 3 | Web API con OpenAPI, probada antes de su pantalla | U-N3.1, U-N3.2; U-N5.3 | Cubierta |
| 4 | Identidad y autorización en el servidor, cuentas separadas | U-N3.3, U-N3.4; U-N4.5 | Cubierta; equivalencia con ASP.NET Core Identity SIN VERIFICAR |
| 5 | PostgreSQL con PostGIS, esquema versionado, datos iniciales | U-N2.2 a U-N2.4 | Cubierta |
| 6 | Geometría, SRC único, KML/KMZ | U-N9.2; T-N2.2.3 | Cubierta; SRC «(dato a completar)» |
| 7 | QGIS conectado a PostGIS | U-N9.3 | Cubierta |
| 8 | Leaflet con OSM, aislado | U-N9.4; U-N1.3; U-N4.6 | Cubierta |
| 9 | Docker: base, API y panel juntos | U-N6.2, U-N6.4, U-N6.5 | Cubierta |
| 10 | Pruebas unitarias, de integración contra PostGIS, aceptación y usabilidad | U-N1.5; U-N5.1 a U-N5.4, U-N5.6, U-N5.7; U-N4.7 | Cubierta |
| 11 | Git: ramas cortas, revisión, secretos fuera | U-N6.1; U-N3.5 | Cubierta |
| 12 | Dominio y datos, ADR, historias | U-N7.2 a U-N7.4; U-N1.4, U-N1.7; U-N2.1, U-N2.4 | Cubierta |
| 13 | Trazabilidad desde panel, API y QGIS | U-N2.5; U-N3.6 | Cubierta |
| 14 | Respaldo y restauración | U-N2.6; U-N6.5 | Cubierta, complementaria |
| 15 | Documentación técnica y de usuario; licencias y avisos | T-N6.1.4, T-N6.5.4; U-N1.7; T-N9.4.6; fichas H-1 y H-2 | Parcial: guía de usuario (H-1) y manual técnico (H-2) con ficha A CONSTRUIR |
| 16 | Prueba exploratoria y estudio de factibilidad | T-N9.2.5; T-N9.4.5, U-N9.2, T-N9.3.5 | Cubierta |

### 4.6 Estado de las contradicciones y de las preguntas abiertas

**Contradicciones entre fuentes K1–K22** (`MAPA` §4). Cada una está tratada en el documento responsable que fija el mapa [E1: `grep -cE '\bKn\b'` sobre ese documento da 1 o más en las 22]:

| Responsable | Contradicciones | Dónde se ve en este temario |
| --- | --- | --- |
| N1 | K1 «estándar de Microsoft»; K2 capas como carpetas o proyectos; K3 versiones | T-N1.2.2; T-N1.6.2 y K-I.2; K-I.5 |
| N2 | K4 Knowledge de migraciones para SQL Server; K5 `EnsureCreated` y SQLite; K6 Knowledge no relevados | §5.1.3 y P-6; T-N2.3.3 |
| N3, N5 | K17 índices y clones atrasados | §6: estados Er y commit remoto |
| N4, N5 | K20 UX, flujo y testing sin unidad en los temarios | N4 y N5 existen como núcleos |
| N5 | K21 requisitos no funcionales sin valores | T-N5.7.3 |
| N6, N3, N8 | K19 nivel no declarado; multiagente y orquestación fuera de N8 | §3.1, «Marca PPS»; resuelta por quien pidió (`DEV:L646`): los conceptos y la construcción de las piezas, a N11 (guía 4); en N8, sólo su uso; los agentes por capa siguen fuera (§5.5.2; `ENM-B` §3.4; `N11` §7) |
| N7 | K8 «tradicionales»; K9 errores del mapa; K10 épica, historia e hito fuera de la Scrum Guide | §3.2 B; T-N7.5.2; T-N7.3.1 |
| N8 | K7 tres versiones de SDD | §3.2 C |
| N9 | K15 mapas: Plan, idea y SigmaVial | §5.7.2 |
| N10 | K11 lugar de la pregunta; K12 ejemplos sin cómputo; K13 otro dominio; K18 referencias rotas | §3.1; §3.3 (G2); §5.7.2; §9 |
| NI | K14 MAUI y tus; K16 corte T-22; K22 datos reales y stack de la Encuesta | §7 (`X`); §4.3, «Corte T-22»; §1.2 |

**Preguntas abiertas de los folios 005 §4 y 006 §5 y de los núcleos** (`COH` §7) [E2]:

| Id | Pregunta | Estado |
| --- | --- | --- |
| P-1 | ¿Los tutores evalúan con la definición de terminado? | Elevada: L-4 |
| P-2 | Lectura de «integrativa» | Resuelta: se sostiene (§3.1) |
| P-3 | El mismo caso con B y con C | Resuelta: espina del caso (§7) |
| P-4 | E5 y tus en el caso | Resuelta: fuera del caso esencial, en `X` |
| P-5 | U-N7.6 y el nivel de tres eventos | Resuelta: no se funde; tres partes opcionales |
| P-6 | ¿`ESQ` pide ficha de excepción? (H-N2.5) | **Resuelta por la presidencia** (deuda D6, folio 008): no usar `ESQ` como realización no pide ficha de excepción. `MSV` y `ESQ` no cumplen su condición de carga, así que no rigen la realización; tomar `EFL` aplica la regla del padre (§5.1.3) |
| P-7 | Quién enseña el diccionario v1 | Resuelta: N2, U-N2.1 |
| P-8 | ¿El panel muestra fecha y autor? | Resuelta: no se agrega, ninguna fuente lo pide |
| P-9 | Vigencia de los ID de N3 que cita N4 | Resuelta: siguen vigentes |
| P-10 | ¿El asistente de C corre en el entorno fijado? | Resuelta: sí, U-N6.3 |
| P-11 | SRC, funciones de PostGIS, EJ-N9.6 y EJ-N9.7 | Resuelta: SRC ILUSTRATIVO; funciones A CONSTRUIR; no se funden |
| P-12 | Equivalencia con ASP.NET Core Identity | SIN VERIFICAR; se verifica en la construcción |
| P-13 | Motor en Windows y digest | Motor elevado (L-3); digest opcional |
| P-14 | Fase del producto, autor desde QGIS, T-24, SAER | Resuelta en parte: el autor desde QGIS es pregunta del ADR (U-N1.7); T-24, con L-5 respondida: sólo cambia la ruta de la PPS (§4.3.3); SAER SIN VERIFICAR |
| P-15 | Nivel de C y asistentes en el marco del trabajo (PPS o nota *ad honorem*) | Respondidas por quien pidió: L-1 y L-2 (§10) |
| P-16 | Referencias rotas (K18) y stack de la Encuesta (K22) | K18 al dictamen como observación; K22: el stack no se da por decidido |

## 5. Unidades y temas

Las subsecciones van agrupadas por guía (§4.1.1): guía 1 (5.1), guía 2 (5.2), guía 3 (5.3), guía 4 (5.4), guía 5 (5.5), guía 6 (5.6), complementos (5.7) y N10 (5.8). Cada núcleo trae los campos de N10 §5.1 y §5.2, condensados: una tabla de **unidades** (foco y escenarios, objetivo, prerrequisitos, marca PPS, evaluación como punto de la definición de terminado `PA:L239`, «DoD n», y ejemplos) y una de **temas** (qué es · qué no es, pregunta identificadora y marca PPS si difiere). La columna «Marca PPS» lleva los valores de §3.1; toda unidad va completa en su guía, sea cual sea su marca. El ancla [E2] de cada fila es el §4 del núcleo, o el punto de la enmienda que la cambió, con sus fuentes y sus preguntas guía completas. Las preguntas identificadoras son criterio de cada comisión y las pone a prueba el piloto.

**Documentos de detalle por núcleo.** La línea «Documento de detalle» de cada núcleo dice su estado. Los diez de N1 a N10 están producidos en `CT/ARTIFACTs/Temas/` (folio 009) [E1: `ls`, 2026-12-08, 10 archivos], pero son anteriores a la versión 2.0 en forma y ruta: en todos falta la guía dueña en §1, y en 01 a 09 «Nivel» se lee «Marca PPS» en §5 y §7 cambia de orden y destino (`ENM-C` §6). Cada línea lista sus secciones desactualizadas. **Quedan congelados como insumo:** nadie los reescribe; la mesa de la etapa 0 de §3.3 aplica esa lista al trazar cada guía. N11 y N12 no tienen documento de detalle: su insumo para la etapa 0 son los documentos de núcleo `N11` y `N12` 1.1 (§0).

**Faltas declaradas de las fichas** (medidas el 2026-12-06 con `grep` sobre las 191 filas de temas de N1 a N9; en los 52 temas de N11, N12, U-N1.9, U-N8.0 y las dos filas nuevas de N5, 2 llevan «sin pregunta propia» y 3 no traen la negación en su contenido (T-N11.6.1, T-N11.6.3 y T-N12.6.2), medido el 2026-12-08 con `grep` sobre sus filas) [E1]:
- **Sin pregunta propia: 23 de 191.** No traen una pregunta que sea sólo suya: comparten la de otro tema o la cadena de su núcleo (así lo hace N1 en su «Ficha de cada tema»). Llevan la marca «sin pregunta propia», que G1 detecta; la construcción la escribe o justifica que el tema se funda con su vecino. Cuatro temas de N4 tienen la pregunta propia copiada de su núcleo, y T-N3.6.2 y T-N9.3.2 citan a su dueña (abajo).
- **Sin «qué no es»: 57 de 191.** La negación es la condición 2 de §3.1. Ocho filas la toman del núcleo (seis de N4, de su columna «Qué no es», y dos de N6, de su §3.2), y T-N1.6.2 la trae en su frase corregida (K-I.2). En las otras 57 la ficha queda sin negación: la construcción la toma del §4 del núcleo o la construye (A CONSTRUIR), y G1 la exige.
- **Sin contexto.** Las tablas de N7 no tienen columna de escenario ni de contexto (todo N7 es E7 sobre el caso E1 → E2), y en N4, N5, N6 y N9 la columna «Esc.» trae el contexto sólo donde el núcleo lo dio. Donde falta, el documento del tema lo completa en la sección 3 de la plantilla («Aplicación por escenario») o lo marca A CONSTRUIR; un tema sin escenario ni contexto «sobra o está mal delimitado» (§2).
- **Cuentas por vía.** T-N2.2.2, T-N3.6.2 y T-N9.3.2 responden la misma pregunta. Dueño: **T-N2.2.2**, por el criterio de `COH` §5 (el dueño es el núcleo cuya unidad produce el artefacto que el Plan pide, aquí las cuentas de la base); los otros dos lo citan y lo aplican a la identidad (N3) y a QGIS (N9).

### 5.1 Guía 1 · Arquitectura .NET Clean

#### 5.1.1 U-N1.9 — Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases (comparativo)

**Propósito.** Comparar Clean con el modelo vista/servicio/DAL, «con sus modelos de persistencia, para recalcar las problematicas y como estructurar el codigo en la arquitectura clean» (`DEV:L125`; dictado literal, `DEV:L567`); decir cómo se identifica la capa de aplicación y sus clases, y responder la consulta «¿Cómo diseño la capa de aplicación? ¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» (`DEV:L83`; `DEV:L648`) (ENM-A §1, D1 a D3) [E2]. Es una unidad de N1, la guía 1, y es **dueña única** del comparativo (`DEV:L279`, [MC] adoptada): `03-Metodos-Y-Marcos/` lo resume (EJ-N1.18) y remite. **Se parte, como U-N1.7:** la **apertura** (T-N1.9.1, T-N1.9.2) abre la guía 1 con un código ya escrito, EJ-N1.17, que el novato lee y anota sin escribirlo; el **cierre** (T-N1.9.3, T-N1.9.4) va después de U-N1.5 (ENM-A §2, desacuerdo 1). El número no indica el lugar. El esquema clásico no se caricaturiza: con una aplicación y pocas reglas «es una arquitectura legítima» (`ARQ:L531`). El modelo de persistencia que se enseña es el de `ARQ` §7.2 g, con EF Core en los ejemplos; DataManager, sólo como contraste (es para SQL Server sin ORM, `KB-CADM:L7`). EF Core sigue como decisión avisada y abierta (`DEV:L95`, `L97`, `L99`): pregunta P-ENM-A.2. Si el esquema compartido con QGIS vuelve el caso un esquema ajeno (E-C de `ARQ:L76`) es conjetura [C]: pregunta P-ENM-A.1. Los términos «DAL», «BLL», «capa», «ORM» y «página» se definen en su primer uso; «Entity», «DTO» y «puerto» se postergan al cierre (ENM-A §2).

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N1.9 Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases | A, con B y C · E1, E2 · C1, C2 | Apertura: leer el alta de un tramo ya escrita en el esquema clásico (EJ-N1.17) y anotar en ese código qué línea obliga a levantar la base para comprobar la regla y qué cambio de la tabla llega a la pantalla. Cierre: escribir el alta en los dos esquemas, diciendo en qué capa de Clean va cada clase y qué pregunta la ubicó | Apertura: U-N1.0. Cierre: la apertura, U-N1.4 y U-N1.5. De la guía 3 sólo se remite, en una línea, a U-N7.4 (`DEV:L402`) | Apertura: esencial, por N10 §5.4 («Un fundamento que el Plan exige nunca va como opcional», N10 §5.4, L213), base del cierre. Cierre: esencial (`PC:L230`; `PA:L239`, punto 2) | DoD 2. Identificación: dada una clase del esquema clásico (por ejemplo, `TramoService.Guardar` de EJ-N1.17, nombre ILUSTRATIVO), decir a qué pieza de Clean pasa y con qué pregunta la ubicó | EJ-N1.19; EJ-N1.17, 1.18 (AC) |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N1.9.1 El esquema conocido y su modelo de persistencia | Tres capas, UI, BLL (*Business Logic Layer*) y DAL (*Data Access Layer*): «users make requests through the UI layer, which interacts only with the BLL. The BLL, in turn, can call the DAL» (`MS`). En .NET: página → servicio → acceso a datos, con «clases planas en `Models/`, un servicio por concepto y DTOs para lo que viaja» (`ARQ:L2272`); la plantilla de un solo proyecto reparte lo mismo en carpetas «Models, Views, and Controllers, as well as additional folders for Data and Services» (`MS`). **Modelos de persistencia:** la clase de `Models/` que mapea el ORM (dueño: U-N2.1) (`ARQ:L2278`), o el modelo por tabla de una capa a mano, «Una propiedad por columna, mismo nombre SQL» (`KB-DTN:L94`) · no es un error en sí (`ARQ:L531`) | ¿Quién depende de quién cuando la página guarda un tramo? | esencial (N10 §5.4; base del cierre) |
| T-N1.9.2 Las cuatro problemáticas | **P1**, la lógica depende de la base: «is dependent on data access implementation details (and often on the existence of a database)» (`MS`). **P2**, comprobar la regla exige base: «Testing business logic in such an architecture is often difficult, requiring a test database» (`MS`); qué prueba lleva cada capa es de T-N5.1.4. **P3**, la tabla llega a la pantalla: «cualquier campo nuevo de la tabla llega al cliente sin que nadie lo haya decidido» (`ARQ:L2346`; `KB-CADM:L249`). **P4**, la regla repartida: «Business logic is scattered between the Models and Services folders» (`MS`); en la vista, «Solo se alcanzan por la interfaz» (`PAN:L594`) · no son problemas de siempre: aparecen con su señal (`ARQ:L2352`); la escalera es de T-N1.7.1 | ¿Qué hay que levantar para comprobar la regla del tramo, y a quién alcanza un cambio de columna? | esencial (N10 §5.4; base del cierre) |
| T-N1.9.3 Las preguntas que ubican cada pieza | Cada clase responde una pregunta y cambia por un motivo; «Cuando dos de ellas cambiarían siempre juntas y por el mismo motivo, sobra una» (`ARQ:L2111`). Tabla de abajo · no es una clase por capa y por concepto siempre (`ARQ` §7.6) | ¿Por qué motivo cambiaría esta clase: porque cambia el negocio, lo que quiere hacer el usuario, la pantalla, el contrato o la tabla? | esencial (`PC:L230`; DoD 2) |
| T-N1.9.4 Del backlog a las clases: el alta del tramo en los dos esquemas | La capa de aplicación es donde vive lo que el usuario quiere hacer: un caso de uso por intención de la historia (T-N1.5.1). Traducción de `ARQ` §7.4: el `Add(...)` del servicio pasa a Handler; la clase de `Models/`, a Entity sólo si tiene reglas; el `DbContext` inyectado, a Repository «Solo si hace falta una interfaz propia» (`ARQ:L2277-L2280`). *Transaction Script* frente a *Domain Model* (`ARQ:L2352`) · no es mover archivos a carpetas: «una carpeta no restringe nada» (`ARQ:L423`) | «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» (`DEV:L83`, literal) | esencial (DoD 2; tarea 6 vía U-N7.4) |

**Las preguntas de T-N1.9.3.** Las tres primeras son de [MC] (`DEV:L131-L133`), adoptadas; las otras tres, de `ARQ` §7.1.

| Pregunta | Pieza | Capa | Ancla |
| --- | --- | --- | --- |
| ¿Qué quiere hacer el usuario? | Caso de uso: Command y Handler | Application | N1 §3, n.º 7; `ARQ` §7.1 |
| ¿Qué regla vale siempre, se guarde como se guarde? | Entity y su regla | Domain | `ARQ` §7.1 |
| ¿Con qué se guarda o se consulta? | Implementación del puerto (repositorio) | Infrastructure | `MS`; `ARQ` §2.4 |
| ¿Qué se le promete al consumidor de la API? | Request y Response | WebAPI y `Contracts` | `ARQ` §7.1; se enseña en N3 |
| ¿Qué necesita mostrar o editar esta pantalla? | ViewModel o form model | Cliente (panel) | `ARQ` §7.1; se enseña en N4 |
| ¿Qué forma tiene la tabla? | Configuración de EF Core con la Fluent API; un modelo de persistencia aparte sólo con esquema ajeno (E-C) | Infrastructure | `ARQ:L2238-L2240` |

**Metodología** (ENM-A A1): con B, de la historia del alta al caso de uso (cómo se llega a la tarea técnica es de U-N7.4, `DEV:L402`), con la tabla de T-N1.9.3 como lista de verificación de cada clase; con C, la misma tabla entra como restricción de la constitución y de `plan.md` (`DEV:L52`). La verificación es la misma: la prueba de la regla corre sin base. **Guías:** ¿qué línea del alta clásica dejaría de compilar si sacaras la referencia a la capa de datos?; ¿qué campo de la tabla aparece hoy en la pantalla sin que nadie lo haya decidido?; cierre: ¿cuándo conviene quedarse en el esquema clásico? (remite a T-N1.7.1).

**Ejemplos** (ENM-A A1): EJ-N1.19, existente con salida registrada, `LAB/capturas/L06-todo-junto.txt` y `L07-separado.txt`: el mismo código compila mezclado y falla al separarlo, «la regla deja de ser una intención y pasa a ser un error de compilación» (`ARQ:L415`). EJ-N1.17, A CONSTRUIR, **contraste**: `AltaDeTramo` con `Pages/`, `Services/`, `Data/` y `Models/`, la clase de la tabla de punta a punta; la prueba de la regla necesita base y su salida se captura para compararla con la de EJ-N1.13 (nombres y datos ILUSTRATIVOS). EJ-N1.18, A CONSTRUIR (documento): la tabla «historia → clase → capa → pregunta» y la traducción de nombres entre EJ-N1.17 y EJ-N1.11 a 1.13.

**Orden** (ENM-A A3): la apertura va primero en la guía 1, antes de U-N1.1; el cierre, después de U-N1.5 con U-N5.2. En la ruta de la PPS, que el tope de 32 h de T3 resista la apertura esencial queda SIN VERIFICAR (P-ENM-A.4, con PP-1). **El recorrido de la consulta** de `DEV:L83` (ENM-A A4, para `Preguntas-De-Consulta`): U-N7.4 (T-N7.4.2, T-N7.4.3) → T-N1.9.3 → T-N1.9.4 → U-N1.5 y U-N1.4 → T-N5.1.4.

#### 5.1.2 N1 — Arquitectura Clean en .NET y gestión de dependencias

**Propósito.** El foco A: «Arquitecturas de dependencias clean en .NET del estandar de microsoft» (`001:L29`). Es el objeto común que B y C construyen de dos maneras (N1 §1.1) [E2]. Fuera: EF Core (N2), endpoints (N3), Blazor (N4), contenedores (N6), proceso (N7, N8), geometría (N9).

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N1.0 El C# que el proyecto exige | A · E1 · C3 | Leer y escribir el C# de U-N1.1 a U-N1.5 | — | esencial (`PC:L229`) | identificación; resto A CONSTRUIR | AC |
| U-N1.1 Solución, proyecto, referencia y paquete | A · E1 · C3 | Crear una solución con dos proyectos y explicar por qué el `using` solo no alcanza | U-N1.0 | esencial | reproduce L02 y L03 | EJ-N1.1 |
| U-N1.2 Regla de dependencia y Clean | A · E1, E2 · C1, C2 | Dibujar las referencias del tramo y señalar la que viola la regla | U-N1.1 | esencial (`PC:L230`) | DoD 2 | EJ-N1.11 (AC); EJ-N1.10 sólo como lectura conceptual (Ext, archivado, .NET 8; no se copia) |
| U-N1.3 Inversión e inyección | A · E1 · C2 | Interfaz en el centro, implementación afuera, registro con su ciclo de vida | U-N1.2 | esencial | corrige un lifetime equivocado | EJ-N1.2, 1.3, 1.7, 1.14 |
| U-N1.4 Domain: lo que es verdad del tramo | A · E1, E2 · C4 | Escribir `Tramo` con una regla del diccionario y decir qué parte vive en la base | U-N1.2; T2 de N7 | esencial (`PC:L178`) | DoD 2 | EJ-N1.4, 1.12 |
| U-N1.5 Application: caso de uso y prueba | A · E1, E2 · C1 | `AltaDeTramo` con repositorio como puerto y su regla probada sin base | U-N1.3, U-N1.4; historia de N7 | esencial | DoD 2 | EJ-N1.5, 1.13, 1.16 |
| U-N1.6 Estructura física | A · E1 · C2 | Esqueleto de la T5, un proyecto por capa, y detectar una referencia prohibida | U-N1.2 a U-N1.5 | esencial; prueba de arquitectura esencial por K-I.2 | DoD 4, con N6 | EJ-N1.6, 1.8, 1.11 |
| U-N1.7 Escalera, ADR y dependencias | A con B · E1, E7 · C1, C3 | ADR de la estructura y ficha de un paquete (versión, licencia, vulnerabilidades) | ADR: U-N1.2; ficha de paquete: U-N1.6 (§4.3) | esencial (ADR en la T3, a 32 h, `PA:L386`; versiones fijadas en la T5, `PC:L341`) | ADR revisado (DoD 4) | EJ-N1.9, 1.15 |
| U-N1.8 Estilos que no hacen falta todavía | A · sin escenario propio | Reconocer Vertical Slice, Modular Monolith, CQRS, microservicios, Event-Driven y DDD estratégico | U-N1.7 | opcional | ninguna en el compromiso | — |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N1.0.1 Inventario | POO, genéricos, LINQ, `async`/`await`, records (`TST` §2.2) | sin pregunta propia: A CONSTRUIR con el material | esencial |
| T-N1.0.2 Material | A CONSTRUIR: `ARQ` excluye C# desde cero | sin pregunta propia: A CONSTRUIR con el material | esencial |
| T-N1.1.1 Versión de la plataforma | .NET 10 LTS, soporte hasta el 14-11-2028, `global.json` · no es «la última» | ¿Con qué versión compila cada integrante, y hasta cuándo tiene soporte? | esencial |
| T-N1.1.2 Solución, proyecto, referencia | La referencia es una flecha con dirección · no es el `using` | ¿Qué le permite a un proyecto usar los tipos de otro? | esencial |
| T-N1.1.3 El C# de la arquitectura | Interfaces, `record`, constructores privados | sin pregunta propia: usa la de cada concepto de U-N1.0 | esencial |
| T-N1.2.1 Regla de dependencia | Las dependencias apuntan sólo hacia adentro · no es una ubicación en disco | ¿Hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base? | esencial |
| T-N1.2.2 El «estándar de Microsoft» | La regla es de Microsoft; la partición `Domain`/`Application` es adaptación de `ARQ` y de la T3 | sin pregunta propia: comparte la de T-N1.2.1 (n.º 2 de N1 §3), con la tabla de correspondencia. Es el foco A del pedido: la construcción le escribe una propia o justifica la fusión | esencial |
| T-N1.2.3 Clean, Hexagonal, Onion | Sinónimos en la bibliografía (Hexagonal, Ports-and-Adapters, Onion; `MS`, «Clean architecture») · no es N-Layer: el esquema y sus problemas son de T-N1.9.1 y T-N1.9.2 (`ENM-A` A2); qué distingue Hexagonal de Onion: SIN VERIFICAR | ¿Con qué otros nombres aparece la regla de las dependencias hacia el centro? | opcional |
| T-N1.2.4 Qué se gana y qué se paga | `ARQ` §2.6 | sin pregunta propia: comparte la de T-N1.2.1 | esencial |
| T-N1.3.1 Inversión frente a inyección | Dos conceptos · la inversión decide dónde se declara la interfaz | ¿Cómo guarda el dominio un tramo si no puede nombrar la base? | esencial |
| T-N1.3.2 Composition root | Un solo lugar cerca del arranque · no es permiso para llamar a `Infrastructure` desde la UI | ¿Quién decide qué implementación recibe cada interfaz? | esencial |
| T-N1.3.3 Ciclos de vida | Singleton, Scoped, Transient; dependencia cautiva | ¿Cuánto dura lo que entrega el contenedor? | esencial |
| T-N1.4.1 Entity, Value Object, regla, invariante | DDD táctico · no es la fila de la tabla | ¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía? | esencial |
| T-N1.4.2 Una regla del dominio vial | Sale del diccionario v1 (A CONSTRUIR en T3); el formato de SigmaVial sólo como ILUSTRATIVO | sin pregunta propia: comparte la de T-N1.4.1 (n.º 6 de N1 §3) | esencial |
| T-N1.4.3 Qué regla vive en la base | QGIS escribe directo: el código no es invariante del tramo («tramo incompleto») | ¿Qué regla, si se rompe, hace que el objeto no deba existir? | esencial |
| T-N1.4.4 Excepción o resultado | `ARQ` §3.8 | sin pregunta propia: comparte la de T-N1.4.1 | esencial; variante de fábrica opcional |
| T-N1.5.1 Caso de uso, command, query, handler | · no es CQRS ni MediatR | ¿Qué quiere hacer el usuario de carga? | esencial |
| T-N1.5.2 Repositorio como puerto | La salvedad de Martin 2017 va como decisión, no como regla | sin pregunta propia: comparte la de T-N1.3.1 (n.º 3 de N1 §3) | esencial; salvedad opcional |
| T-N1.5.3 Probar la regla sin base | Repositorio falso en el proyecto de pruebas · no es integración | ¿Cómo sé que la regla vale sin levantar base ni pantalla? | esencial |
| T-N1.5.4 Caso de uso con dos entidades | `RegistrarPedido` como modelo del bacheo sobre un tramo | sin pregunta propia: comparte la de T-N1.5.1 (n.º 7 de N1 §3) | esencial |
| T-N1.6.1 Árbol y referencias permitidas | `ARQ` §8.1 y §8.3; transitividad | ¿Por qué la WebAPI puede usar tipos de `Domain` sin referenciarlo? | esencial |
| T-N1.6.2 Carpetas frente a proyectos | Las referencias entre proyectos hacen cumplir la regla al compilar, las carpetas no («Solo las referencias entre proyectos la hacen cumplir», `ARQ` L2405, vía N1 §4) · no impiden que alguien agregue una referencia prohibida: eso lo detecta la prueba de arquitectura (K-I.2, T-N5.7.3) | sin pregunta propia: comparte la de T-N1.6.1 (n.º 9 de N1 §3) | esencial; la prueba de arquitectura, esencial por K-I.2 |
| T-N1.6.3 `Contracts` y cliente remoto | Tipos compartidos con un cliente .NET · no es el documento OpenAPI | ¿Cómo comparten tipos la API y un cliente .NET sin referenciar el backend? | esencial en la variante de los ejemplos (K-I.1); en N1, sin fuente; el ADR del proyecto lo fija |
| T-N1.7.1 Escalera de opciones | Se sube un escalón cuando aparece la señal · no es sobreingeniería | ¿Cuánta estructura necesita este problema, y dónde queda la decisión? | esencial |
| T-N1.7.2 ADR | Decisión propia, contexto, alternativas, consecuencias (`P:05`, L65). Caso para el ADR de la T3: ¿el panel usa `Application` en el mismo proceso o consume la API? Criterio: `ARQ:L2424`, con las dos variantes (K-I.1) | sin pregunta propia: comparte la de T-N1.7.1 (n.º 10 de N1 §3) | esencial |
| T-N1.7.3 Evaluar un paquete NuGet | Licencia: MediatR «desde 13.0.0 RPL-1.5 o comercial» y AutoMapper «desde 15.0.0 RPL-1.5 o comercial» (`ARQ:L2722-L2723`); la licencia comunitaria «No disponible para agencias de gobierno» (`ARQ:L2724`) [E1: `sed -n`], y ése es el motivo para el organismo. Si RPL-1.5 es una licencia abierta: SIN VERIFICAR. El Plan pide código abierto «Sin excepciones» para «lenguaje, marco de trabajo y librería de mapa» (`PC:L221`), no para todo paquete · no es «el más descargado» | ¿Puedo sumar este paquete al proyecto? | esencial; Central Package Management opcional |

**Guías** (N1 §4): ¿qué flecha agregarías para que `Domain` guarde un tramo, y por qué no se puede?; ¿qué pasa con el `DbContext` si el handler es Singleton?; cierre: ¿cuándo no hace falta un segundo proyecto? **Metodología:** con B, de la historia al caso de uso, la prueba y el ADR; con C, desde una spec con la tabla de referencias como restricción; la verificación es la misma.

**Documento de detalle:** `ARTIFACTs/Temas/01-Arquitectura-Clean-NET-Y-Dependencias.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 (guía dueña), §1.2, §2, §2.1, §3 (falta U-N1.9; U-N1.2 por T-N1.2.3), §4.1, §4.2, §5 («Nivel» se lee «Marca PPS»), §6, §7 (orden y destino) y §8 (`ENM-A` §6; `ENM-C` §6).

#### 5.1.3 N2 — Persistencia y evolución versionada del esquema

**Propósito.** Dónde vive el dato y cómo cambia su estructura sin perder la cuenta; la capa Infrastructure de Microsoft (N2 §1.1) [E2]. La realización es la de EF Core (`EFL`); `Migraciones-SQL-Versionadas-Esqueletos` (`ESQ`, SQL Server), el conocimiento que nombró quien pidió (`001`, F13), se usa **sólo como contraste**. **P-6, resuelta por la presidencia (deuda D6, folio 008): no usar `ESQ` como realización no pide ficha de excepción** [E2]:
1. `MSV` se carga en un proyecto «con persistencia SQL Server por procedimientos almacenados y DataManager» (`MSV:L7`).
2. `ESQ` se carga «después de haber cargado el padre» (`ESQ:L7`).
3. El Plan fija «PostgreSQL con PostGIS» (`PC:L233`).
4. Rigen «las piezas de la base cuya `Condicion-de-carga` cumple la tarea», y la ficha nace al «Dejar de seguir un documento que rige» (`EXC:L92-L93`).
5. El padre manda cargar **una** realización según el ADR de persistencia: «No se cargan los dos» (`MSV:L31-L35`).

`MSV` y `ESQ` no cumplen su condición de carga, así que no rigen la realización. Que los ejemplos del temario tomen `EFL` aplica la regla del padre, no se aparta de ella. Como con K-I.1, es una decisión del temario para sus ejemplos: el ADR de persistencia del proyecto sigue siendo del proyecto. F13 se cumple porque la mesa leyó `ESQ` y el temario lo usa como contraste (N2 §7.1). Orden: U-N2.1 → U-N2.2 → U-N2.3 → {U-N2.4 → U-N2.5; U-N2.6}.

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N2.1 Modelo relacional, mapeo, confirmación, repositorio y consulta | A · E1, E2 · C1, C4 | Traducir el diccionario a tablas y restricciones; repositorio del tramo con consulta de sólo lectura; Domain no se recompila | U-N1.3, U-N1.4; diccionario v1 (T3) | esencial | DoD 3; rechazo según el diccionario (`PA:L206`) | EJ-N2.1–2.3, 2.7 |
| U-N2.2 PostgreSQL con PostGIS desde .NET | A · E1, E3, E4 · C3 | Conectar, nombrar la cuenta de cada vía y declarar una geometría | U-N2.1; U-N6.2 | esencial; cuentas Técnico y Consulta y geometría, complementarios | DoD 3; tabla vía × permiso | EJ-N2.6, 2.10 |
| U-N2.3 Evolución versionada del esquema | A · E1, E4 · C1, C3, C4 | Generar, leer y aplicar una migración; explicar por qué no se crea el esquema desde el modelo | U-N2.2; U-N6.1 | esencial (`PC:L343`) | DoD 4 | EJ-N2.4, 2.5, 2.7, 2.8, 2.13 |
| U-N2.4 Catálogo y semilla repetible | A · E2, E4 · C5 | Cargar el catálogo v1 y los datos iniciales dentro de las migraciones | U-N2.3; catálogo (T2) | esencial | aplicar dos veces no duplica | EJ-N2.9 |
| U-N2.5 Trazabilidad y baja lógica | A · E1, E2, E3 · C5 | Diseñar fecha, autor y baja lógica, con una prueba por vía | U-N2.2, U-N2.3; U-N3.6 sólo para la prueba de autor (corte del ciclo, §4.3) | autor desde la app esencial; desde QGIS y baja lógica, complementarios | DoD 5 | EJ-N2.11 |
| U-N2.6 Respaldo y restauración | A · E4 · C3 | Respaldar y restaurar en un contenedor limpio con permisos intactos | U-N2.2, U-N2.3; N6 | complementario | `PA:L228` | EJ-N2.12 |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N2.1.4 Del diccionario al esquema (va primero) | Tablas, claves, restricciones · no es escribir el diccionario; índices en EF Core 10: SIN VERIFICAR | ¿Qué tablas, claves y relaciones salen del diccionario, y qué valor rechaza la base sola? | esencial; código único e incompleto, complementarios |
| T-N2.1.1 Mapeo desde afuera | La entidad no se entera · no es un modelo de persistencia aparte | ¿Cómo una entidad que no sabe de tablas llega a ser una fila? | esencial; Data Annotations opcional |
| T-N2.1.2 Repositorio como adaptador | Cambiar el almacenamiento sin tocar Domain · no decide reglas | ¿Qué pieza cambio si el tramo se guarda en otro lado, y cuál no toco? | esencial |
| T-N2.1.3 Confirmación y unidad de trabajo | `SaveChangesAsync` · el repositorio prepara pero no confirma | ¿En qué momento lo que cambié en memoria pasa a la base? | esencial; transacciones explícitas opcional |
| T-N2.1.5 Consulta de sólo lectura | `AsNoTracking()` · no es la consulta con seguimiento ni el endpoint | ¿Cómo leo las rutas de una zona sin que nada quede preparado para escribirse? | esencial |
| T-N2.2.1 Proveedor de PostgreSQL | `Npgsql.EntityFrameworkCore.PostgreSQL` · no es PostGIS | ¿Qué paquete cambio para que el mismo modelo se guarde en el motor del organismo? | esencial |
| T-N2.2.2 Cuentas de base por vía | App no toca geometría ni estructura · no es la autorización de la aplicación | ¿Con qué identidad escribe cada vía y qué no le dejo hacer? Dueña de esta pregunta: T-N3.6.2 y T-N9.3.2 la citan (§5) | App esencial; Técnico y Consulta complementarios |
| T-N2.2.3 Geometría persistida | NetTopologySuite y `UseNetTopologySuite` · no es el SRC (N9) | ¿Qué hace falta para que la base guarde y mida la línea del tramo? | complementario |
| T-N2.3.1 Migración, instantánea, actualización local | Leer antes de aplicar · no es crear desde el modelo | ¿Cómo se entera la base de que agregué la superficie al tramo? | esencial |
| T-N2.3.2 Historial, script idempotente y *bundle* | Qué falta aplicar · no es la versión de la base | ¿Qué le falta a esta base, si no sé cuál fue su última migración? | complementario (fase SIN VERIFICAR) |
| T-N2.3.3 Lo que no se hace | `EnsureCreated` impide migrar; no migrar al arrancar | ¿Por qué una base creada desde el modelo ya no se puede migrar? | esencial; compuerta de cambios pendientes complementaria |
| T-N2.3.4 La base que dice su versión | Número de esquema; contraste con `ESQ` §5.1 | ¿Cómo sabe el programa, al arrancar, que la base está en la versión que espera? | opcional |
| T-N2.4.1 Semilla dentro de la migración | Operaciones de datos en la migración · no es `UseSeeding` ni datos de prueba | ¿Cómo arranco una base nueva con lo mínimo para trabajar, siempre igual? | esencial |
| T-N2.4.2 Catálogo cerrado con código estable | · no es el catálogo definitivo | ¿Qué valores puede tomar el tipo de bacheo, y quién impide los demás? | esencial |
| T-N2.4.3 Datos iniciales de la red | ≥ 1 ruta con tramos; formato del SAER SIN VERIFICAR; en la guía, sintéticos | ¿Con qué red mínima arranca el sistema para poder cargar un tramo? | esencial |
| T-N2.5.1 Fecha y autor | Por panel, API o QGIS, sin suplantación · no es historial de valores; mecanismo: lo decide el ADR de T3 | ¿Quién cambió este tramo y cuándo, aunque haya sido desde QGIS? | app esencial; QGIS complementario |
| T-N2.5.2 Baja lógica | `HasQueryFilter` · no es el borrado; QGIS queda fuera del filtro | ¿Cómo retiro un activo sin perder que existió? | complementario |
| T-N2.6.1 Volcado lógico | · no es una migración | ¿Cómo vuelvo a tener la base de ayer si hoy se rompe? | complementario |
| T-N2.6.2 Restauración | Las cuentas deben existir antes · no es el volcado | ¿Qué tiene que existir en el contenedor limpio antes de cargar el volcado? | complementario |

**Metodología** (N2 §4): con B, cada migración cita su fila del diccionario; con C, la tarea verifica «migraciones aplicadas sobre base vacía» y el novel lee lo generado antes de aprobar. **Guías:** ¿qué busco en la migración antes de aceptarla?; ¿qué pasa si aplico dos veces la semilla?; cierre: ¿cuándo no hace falta un repositorio?

**Documento de detalle:** `ARTIFACTs/Temas/02-Persistencia-Y-Esquema-Versionado.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 (guía dueña), §5 («Nivel» se lee «Marca PPS») y §7 (orden y destino) (`ENM-C` §6).

#### 5.1.4 N3 — Web API REST, identidad y autorización

**Propósito.** El adaptador de entrada del foco A, más la seguridad de acceso: quién llama y qué puede hacer (N3 §1.1) [E2]. Con B, un endpoint es la tarea que sale de una historia; con C, el contrato OpenAPI forma parte de la spec.

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N3.1 La API como adaptador de entrada | A · E1, E2 · C1, C3 | Exponer un caso de uso como endpoint con los códigos correctos, sin la regla adentro | U-N1.5, U-N1.3 | esencial (DoD 3) | DoD 3 | EJ-N3.1–3.3 |
| U-N3.2 El contrato: OpenAPI | A con C1 · E1, E2 | Publicar el documento, declarar la seguridad y probar desde Scalar | U-N3.1 | esencial (`PC:L232`); T-N3.2.4 sin fuente | el documento lista cada operación | EJ-N3.4 (su esquema Bearer tiene el nivel de T-N3.2.4: sin fuente hasta K-N1.a), 3.5, 3.6 |
| U-N3.3 Autenticación | A y seguridad · E1, E2 · C2 | Distinguir 401 de 403 y configurar el ingreso del panel | U-N3.1 | esencial; JWT de la API sin fuente | 401 y 200 ante un compañero (DoD 1) | EJ-N3.7 (nivel: sin fuente hasta K-N1.a); EJ-N3.8 (simplificación de laboratorio, «malo»); EJ-N3.9 |
| U-N3.4 Autorización por niveles | A y seguridad · E1, E2 | Niveles 1 y 2 como políticas en el servidor, con prueba negativa | U-N3.3 | esencial niveles 1 y 2; cuentas de técnico y consulta complementarias; niveles 3 y 4 sin fuente; por recurso opcional | matriz nivel × operación con 200 y 403 | EJ-N3.10–3.12 |
| U-N3.5 Secretos y configuración | Seguridad · E1 a E4 | Sacar clave y cadena de conexión del repositorio y leerlas tipadas | U-N1.3; U-N3.3 sólo para la clave de firma (§4.3) | esencial la cadena de conexión («Contraseñas fuera del repo», `PA:L262`); la clave de firma JWT y `JwtOptions`, sin fuente hasta K-N1.a | clon limpio sin secretos (DoD 4) | EJ-N3.14 (esencial: la cadena de conexión, AC); EJ-N3.13 (clave de firma, sin fuente); EJ-N3.8 como «malo» |
| U-N3.6 Identidad en la trazabilidad | A y seguridad · E1, E2 (E3 en ampliación) | Autor tomado de la identidad, nunca del cuerpo, con prueba de suplantación | U-N3.3, U-N3.4; U-N2.5 | esencial (DoD 5) | autor falso en el cuerpo | EJ-N3.15 |
| U-N3.7 Lo que no hace falta todavía | Seguridad · sin escenario | Reconocer OAuth 2.0, OIDC, API Key, mTLS, BFF, auth en MAUI y por qué no están en 60 h | U-N3.3, U-N3.4 | opcional | tabla «qué resuelve / por qué aquí no» | EJ-N3.7 (topología) |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N3.1.1 HTTP y REST | Verbos, códigos, recurso; «definición práctica para empezar» | Si el panel, una prueba y otro programa piden lo mismo, ¿qué idioma común usan? | esencial |
| T-N3.1.2 Endpoint: Minimal APIs y controllers | Microsoft recomienda Minimal APIs para proyectos nuevos · no es una decisión de capas | ¿Cómo usa otro programa un caso de uso sin pasar por la pantalla? | esencial |
| T-N3.1.3 DTO, validación, ProblemDetails | Contrato separado de la entidad · no es una excepción sin capturar | ¿Qué le dice la API a quien llama cuando no pudo hacer lo pedido? | esencial |
| T-N3.2.1 OpenAPI nativo de .NET 10 | `AddOpenApi`, `MapOpenApi` · no es Swagger UI ni Scalar | ¿Cómo sabe quien llama qué operaciones hay y qué mandar, sin leer el código? | esencial |
| T-N3.2.2 Seguridad declarada | Qué pide credencial y qué es público a propósito | ¿Cómo sabe quien llama, sin leer el código, que una operación pide credencial? | esencial |
| T-N3.2.3 El contrato en B y en C | En B sale del código; en C la spec lo contiene antes | ¿Qué nace primero, el código o el contrato? | esencial |
| T-N3.2.4 Esquema Bearer en Scalar | Transformer y prueba con token | ¿Cómo prueba alguien desde la interfaz una operación que pide token? | sin fuente (K-N1.a) |
| T-N3.3.1 Autenticación frente a autorización | «¿Quién eres?» y «¿Qué puedes hacer?», 401 y 403 | Si HTTP no recuerda al cliente, ¿cómo sabe el servidor quién llama? | esencial |
| T-N3.3.2 Cookie y token Bearer | Cookie del panel; JWT, claims, vencimiento · un JWT no se revoca solo | Si HTTP no recuerda al cliente, ¿qué presenta en cada petición? | cookie esencial; Bearer sin fuente |
| T-N3.3.3 Sistema de identidad de la plataforma | Lo pide el Plan con su referencia [8]; que sea ASP.NET Core Identity: SIN VERIFICAR (`COH` §7, P-12) | ¿Quién guarda los usuarios del panel y verifica su contraseña sin que el proyecto escriba ese código? | esencial |
| T-N3.4.1 `[Authorize]`, roles y políticas | Todos los requisitos deben pasar · no es validación de negocio (409/422) | ¿Puede esta identidad hacer esta operación? | esencial |
| T-N3.4.2 Seguro por defecto | Política de respaldo; por omisión es `null` | ¿Qué protege un endpoint nuevo que nadie marcó? | esencial |
| T-N3.4.3 Niveles como políticas | Nivel 1 sólo lectura; nivel 2 alta y modificación · no es ocultar un botón | ¿Cómo se convierten «Solo lectura» y «Alta y modificación» en algo que el servidor compruebe? | esencial |
| T-N3.4.4 Autorización por recurso | `AuthorizeAsync` con recurso; ejemplo ILUSTRATIVO | ¿Este registro está dentro de lo que este usuario puede tocar? | opcional |
| T-N3.4.5 La misma política en el panel | Con K-I.1 lo cubre T-N3.4.3 | Si el panel llama al caso de uso sin la API, ¿quién comprueba el nivel? | sólo si el ADR del proyecto elige el panel en el mismo proceso (K-I.1) |
| T-N3.5.1 Qué es un secreto | Permite entrar a la base (esencial) o fabricar tokens (JWT, sin fuente) | ¿Qué dato, si se filtra, permite fabricar tokens válidos o entrar a la base? | esencial; la parte de tokens, sin fuente |
| T-N3.5.2 Variables de entorno y Secret Manager | Separador `__`; Secret Manager sólo en desarrollo · no es `appsettings.json` versionado | ¿Dónde vive la clave de firma o la contraseña para que no quede en el repositorio? | esencial |
| T-N3.5.3 Opciones tipadas | `JwtOptions`, `ValidateOnStart` | ¿Cómo lee el código la clave sin saber de dónde viene? | sin fuente hasta K-N1.a (JWT) |
| T-N3.6.1 Autor desde `ClaimsPrincipal` | «sin suplantación, con prueba»; la abstracción concreta A CONSTRUIR · no es un campo del cliente | ¿Quién escribió este tramo, sin que nadie pueda firmar por otro? | esencial |
| T-N3.6.2 Cuentas separadas | App, técnico y consulta; la cuenta de base es de N2 | sin pregunta propia: cita la de T-N2.2.2, dueña, y la aplica a la identidad | esencial |

**Metodología** (N3 §4): con B, de la historia a la tarea «exponer el alta», con la matriz de permisos de la tarea 4 como criterios; con C, endpoint y contrato desde la spec. Actividad: llamar con `curl` o `.http` y anotar cada código. **Guías:** ¿qué devuelve el alta si el tramo ya existe?; ¿tiene cada fila de la matriz un 200 y un 403?; cierre: ¿cuándo un rechazo es regla de negocio? En la variante de los ejemplos (K-I.1) la identidad del panel viaja con la cookie en loopback; el token Bearer sigue «sin fuente».

**Documento de detalle:** `ARTIFACTs/Temas/03-Web-API-Identidad-Y-Autorizacion.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 (guía dueña), §5 («Nivel» se lee «Marca PPS») y §7 (orden y destino) (`ENM-C` §6).

#### 5.1.5 N4 — Interfaz Blazor, diseño UI y flujo de usuario

**Propósito.** «diseño ui y flujo de usuario» (`001:L36`): el panel web y el recorrido del usuario en él; las reglas viven en el centro y la pantalla no las establece (N4 §1.1) [E2]. En la variante de los ejemplos (K-I.1), el panel consume la API.

| Unidad | Esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N4.1 Página Interactive Server | E1, E2 · C2 | Página con ruta que muestra y actualiza datos; qué pasa si se corta el circuito | U-N1.0, U-N1.3 | esencial | DoD 4 | EJ-N4.1, 4.2, 4.4 |
| U-N4.2 Flujo e inventario de estados | E1, E2 · C5 | Flujo `FLU-` del alta del tramo en mermaid, con ramas de error, y su tabla de estados | U-N7.3; U-N4.1 | esencial (F6) | DoD 1 | EJ-N4.3, 4.9, 4.10 |
| U-N4.3 Formularios, validación y ABM | E1, E2 | Alta y modificación que invocan el caso de uso y muestran el rechazo del Core | U-N4.1, U-N4.2; U-N1.5, U-N2.1, U-N3.1 | esencial | DoD 2 y 3 | EJ-N4.5, 4.11, 4.12 |
| U-N4.4 Asistentes, diálogos, estilos | E2 | Asistente y diálogo como componentes compartidos con tokens CSS | U-N4.1 | complementario | DoD 4 | EJ-N4.6, 4.7, 4.13 |
| U-N4.5 Ingreso y vista por nivel | E1 | Mostrar u ocultar acciones por nivel y explicar por qué eso no protege nada | U-N3.3, U-N3.4; U-N4.3 | esencial | DoD 1 con `PA:L207` | EJ-N4.8, 4.12 |
| U-N4.6 Interop con JavaScript | puente a N9 | Invocar un módulo JS aislado desde C# y liberar su referencia | U-N4.1 | complementario | DoD 4 | EJ-N4.18 |
| U-N4.7 Usabilidad breve y accesibilidad | E1, E2 | Conducir la prueba de una tarea con un usuario de carga y registrar si la completa sin ayuda | U-N4.2, U-N4.3 | prueba y tasa de éxito esenciales; heurísticas, tiempo, accesibilidad complementarios; SUS opcional | registro | EJ-N4.14 |
| U-N4.8 Captura sin conexión (C2) | E5 · C2 | Por qué el panel no sirve sin señal; pantalla de un toque con deshacer | U-N4.1, U-N4.2 | opcional (etapa 5) | sólo identificación | EJ-N4.15–4.17 |
| **H-1 Guía de usuario por nivel** (ficha de hueco; no cuenta como unidad) | E1, E2 | Entregable de la T9: A CONSTRUIR | U-N4.2 (flujos `FLU-`), U-N4.5 (vista por nivel) | esencial (`PC:L345`) | A CONSTRUIR | A CONSTRUIR, en I5 |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N4.1.1 Modo de render y circuito | Conexión en tiempo real llamada circuito · no es WebAssembly ni anda sin conexión | ¿Dónde se ejecuta el C# de la pantalla y qué la mantiene conectada al navegador? |
| T-N4.1.2 Componentes Razor | Parámetros, eventos, binding · no es la página: sin `@page` no hay ruta | ¿Qué pieza reutilizable recibe datos por parámetro y avisa por evento? |
| T-N4.2.1 Flujo de usuario | Pasos, decisiones y ramas de error (`DOC-UX:L38`) · no es el catálogo de pantallas | ¿Qué pasos, decisiones y errores atraviesa el usuario de carga para dar de alta un tramo? |
| T-N4.2.2 Inventario de estados | Seis mínimos de `DOC-UX`; `SurfaceState` no tiene «sin permiso» · no es el mockup | ¿Qué ve la persona mientras espera, si no hay datos o si algo falla? |
| T-N4.2.3 Microcopy de error | Qué pasó y qué hacer · no es el código del error | ¿Qué le dice la pantalla a la persona cuando la operación falló, para que sepa qué pasó y qué hacer? |
| T-N4.3.1 Formularios y validaciones | `EditForm` · no es la regla de negocio | ¿Cómo se carga y se corrige un dato sin que la pantalla decida la regla? |
| T-N4.3.2 Grilla y filtro | Paginación: sin ejemplo en `MU` · no es el formulario: muestra y filtra; no carga ni corrige | ¿Cómo muestra la pantalla muchos tramos a la vez y deja encontrar uno? |
| T-N4.3.3 Dónde vive la regla | En el centro, compartida por panel y API · no es la validación del formulario, que sólo anticipa lo que el Core decide | ¿Dónde se escribe la regla del catálogo del bacheo para que la cumplan panel y API? |
| T-N4.4.1 Asistente de pasos | Para actos divisibles · no es una página por paso sin estado común | ¿Cómo se parte un acto divisible en pasos que comparten lo cargado? |
| T-N4.4.2 Diálogo de confirmación | `ConfirmAsync` · no es el aviso de reconexión | ¿Cómo se pide una decisión antes de un acto que no se deshace? |
| T-N4.4.3 Sistema de diseño | Las decisiones, aparte del código · no es un catálogo de componentes «sin una línea sobre cuándo usar cada uno» (`DOC-UX:L413`) | ¿Dónde quedan escritas las decisiones de aspecto y de uso de cada componente? |
| T-N4.4.4 CSS aislado, variables, adaptable | `Tokens.css` como fuente única · no son valores sueltos | ¿Cómo se da estilo a un componente sin que se filtre a los demás y sin repetir valores? |
| T-N4.4.5 Biblioteca de clases Razor | A CONSTRUIR (EJ-N4.13) · no es `Components/Shared/` de una web | ¿Cómo usan el mismo `Dialog` y `Wizard` dos aplicaciones sin copiarlos? |
| T-N4.5.1 Ingreso y ruta protegida | `AuthorizeRouteView` · no es la autenticación del servidor | ¿Qué ve quien llega a una página protegida sin haber ingresado? |
| T-N4.5.2 Vista por nivel | Estado «sin permiso» · no es la autorización | ¿Cómo refleja la pantalla lo que el servidor ya permite a cada nivel? |
| T-N4.6.1 Módulo JS aislado | `IJSObjectReference` e `IAsyncDisposable` · no es DOM a mano ni función global | ¿Cómo uso desde C# una biblioteca escrita en JavaScript? |
| T-N4.7.1 Heurísticas de Nielsen | Sin reclutar usuarios · no es la prueba con usuario | ¿Con qué lista revisa un especialista una pantalla sin reclutar usuarios? |
| T-N4.7.2 Tasa de éxito de tarea | Completan sin ayuda · no es la opinión de quien revisa | ¿Cómo se comprueba, observando a un usuario real, si completa el alta sin ayuda? |
| T-N4.7.3 Tiempo en tarea y SUS | Comparan versiones · no es la tasa de éxito: mide eficiencia, no eficacia | ¿Cómo se sabe si la versión nueva se usa más rápido que la anterior? |
| T-N4.7.4 Accesibilidad verificable | WCAG 2.2, criterios 2.1.1 y 3.3.1 · no es la accesibilidad declarativa, «indistinguible de no haber escrito nada» (`DOC-UX:L409`) | ¿Cómo se escribe un requisito de accesibilidad que una prueba pueda hacer fallar? |
| T-N4.8.1 Blazor Hybrid | Componentes en app nativa · no es el panel en el teléfono | ¿Cómo corren componentes Razor en el teléfono, sin servidor ni navegador? |
| T-N4.8.2 MVVM en MAUI | `BindingContext` y ViewModel · no es un componente Razor | ¿Dónde vive el estado de una pantalla MAUI? |
| T-N4.8.3 Captura de un toque | «Un toque crea el hallazgo» · no es un formulario de alta | ¿Cómo se registra un hallazgo sin señal y sin detenerse? |

**Metodología** (N4 §4): con B, del criterio al flujo y a la página; con C, flujo y estados son la entrada del agente. Actividad: el `FLU` del alta contra `FLU-03` (patrón, no dominio). **Guías:** las de `DOC-UX:L381-L389`; ¿qué ve un usuario de consulta, y qué pasa si llama a la API? H-1 se asigna a N4 (§9), con ficha de hueco en la tabla de unidades. Los textos copiados de N4 en T-N4.2.3, T-N4.3.2, T-N4.3.3, T-N4.4.1, T-N4.4.3, T-N4.4.4, T-N4.7.3 y T-N4.7.4 salen de sus columnas «Qué no es» y «Pregunta identificadora» (N4 §4) [E2].

**Documento de detalle:** `ARTIFACTs/Temas/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 (guía dueña), §5 («Nivel» se lee «Marca PPS») y §7 (orden y destino) (`ENM-C` §6).

### 5.2 Guía 2 · Pruebas: unitarias, de integración y E2E

#### 5.2.1 N5 — Testing con sus variantes y criterios

**Propósito.** Decidir qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo (N5 §1) [E2]. Las horas de N5 son del corte T-22 (L-5).

| Unidad | Esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N5.1 Qué es una prueba y sus tipos | E1, E2 · C1 | Reescribir una afirmación como la pregunta de una prueba y elegir el nivel | U-N1.2 | esencial | clasifica cinco afirmaciones | EJ-N5.1, 5.7 |
| U-N5.2 Unitarias y dobles | E1, E2 · C4 | Unitaria de una regla del tramo, vista fallar una vez | U-N1.4, U-N1.5 | esencial (DoD 2) | un caso en verde y uno en rojo | EJ-N5.1, 5.5, 5.7 |
| U-N5.3 Integración en proceso de la API | E1, E2 | Probar un endpoint dentro del proceso | U-N5.2; U-N3.1, U-N3.4 | esencial (DoD 3) | 201 y 400 con falla provocada | EJ-N5.2 |
| U-N5.4 Integración contra PostGIS real | E2, E4; E3 en Bloques · C3, C5 | Escribir con la cuenta de la app y verificar fecha, autor y suplantación | U-N5.3; U-N2.2–U-N2.4; U-N6.5 | esencial con la cuenta de la app; otras cuentas complementarias | contra la base desde cero | EJ-N5.8, 5.13 |
| U-N5.5 E2E y componentes | E1 · C2 | Un E2E de una promesa del alta, con localizadores accesibles | U-N5.3; N4 | opcional (el Plan no nombra E2E, `N5:L77`); la unidad va completa en la guía 2 (`DEV:L239`, [MC] adoptada; `ENM-A` B2) | falla si la promesa no se cumple | EJ-N5.3–5.5, 5.11 |
| U-N5.6 Del criterio al caso; terminado | E2, E7 · C1 | Trazar el criterio a casos, verificar terminado y ejecutar la aceptación del compromiso | U-N7.3; U-N5.1 | esencial | matriz criterio → caso e informe de aceptación | EJ-N5.6, 5.9 |
| U-N5.7 Plan, usabilidad y defectos | E1, E2, E4 | Plan con exclusiones y criterio de salida; usabilidad breve y registro de defectos | U-N5.6; U-N4.7 | esencial | plan de una página y registro | EJ-N5.6, 5.10, 5.14 |
| U-N5.8 Prueba en CI y como verificación de la spec | E4 | Suites en el pipeline y criterio de la spec por prueba | U-N5.4; N6 (CI); U-N8.4 sólo para la parte de spec | partida por K-I.4: la parte de CI, opcional condicionada (U-N6.6); la de spec, sin fuente (N8). N5 la daba complementaria | pipeline en rojo y en verde | EJ-N5.12 |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N5.1.1 La pregunta de la prueba | Una sola pregunta por prueba | ¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio? |
| T-N5.1.2 Los tres niveles | Unitaria, integración, E2E · no es una escalera de calidad | ¿Cuánto de lo real tiene que participar para responderla? |
| T-N5.1.3 Pirámide y trofeo | La de interfaz es la más cara y no la única | sin pregunta propia: usa las de T-N5.1.1 y 5.1.2 |
| T-N5.2.1 Unitaria pura | Entrada → salida · no usa base ni SQLite | ¿Cómo verifico una regla del tramo sin base ni pantalla? |
| T-N5.2.2 Stub, fake y mock | Meszaros vía Fowler · no sustituye la base para lo que vive en ella | ¿Qué pongo en lugar de un colaborador que no quiero ejercitar? |
| T-N5.2.3 Unitarias de autorización | A CONSTRUIR: la base de pruebas no las trata | sin pregunta propia: usa las n.º 3 y 8 de N5 §3 |
| T-N5.3.1 `WebApplicationFactory` | Integración en proceso · no es E2E | ¿Cómo entro como un cliente, pero sin red? |
| T-N5.4.1 Por qué base real | Parte de las reglas viven en la base · no es SQLite | ¿Cómo verifico lo que sólo la base sabe? |
| T-N5.4.2 Casos del Plan por alcance | Tramo y bacheo con la cuenta de la app (esencial); técnico, QGIS, provincia, código repetido (complementario) | sin pregunta propia: comparte la de T-N5.4.1 |
| T-N5.4.3 Aislar la base | La base del Compose (esencial, K-I.4); Testcontainers.PostgreSql 4.17.0 (NuGet, consultado el 2026-12-08), opcional; con una imagen de PostGIS: SIN VERIFICAR (la página no lo menciona). Lab-E2E no trae proveedor de PostgreSQL: la integración contra PostGIS se construye (EJ-N5.8; `ENM-A` B3) | sin pregunta propia: comparte la de T-N5.4.1 |
| T-N5.5.1 E2E con Playwright | Entra por donde entra la persona | ¿Cómo compruebo en cada cambio, sin una persona, que la pantalla cumple? |
| T-N5.5.2 Componentes con bUnit | · no abre un navegador | sin pregunta propia: comparte la de T-N5.5.1 |
| T-N5.5.3 Móvil (C2) | ViewModel con dobles; Appium | sin pregunta propia: la de T-N5.5.1, sobre la superficie móvil |
| T-N5.6.1 Criterio y caso | El caso instrumenta la condición · el criterio pertenece al requisito | sin pregunta propia: usa las n.º 9 y 12 de N5 §3, que son de T-N5.6.3 y T-N5.6.4 |
| T-N5.6.2 Del requerimiento al caso | Preguntas P1 a P5; «método propuesto» | sin pregunta propia (complementaria) |
| T-N5.6.3 Definición de terminado | Seis puntos de `PA:L239` · no es «compila y pasa» | ¿Cuándo puedo decir que una historia está hecha? |
| T-N5.6.4 Aceptación del compromiso | Cada prueba vinculada a su historia · no es la demo de una historia | ¿Cómo muestro, al cerrar el compromiso, que cada historia cumple lo acordado? |
| T-N5.7.1 Plan de pruebas | Niveles, entrada y salida · no es el conjunto de casos | ¿Qué decidimos no probar, y quién lo firmó? |
| T-N5.7.2 Usabilidad breve | Una tarea con un usuario de carga · no es un script | ¿Puede una persona dar de alta un tramo y un bacheo sin ayuda? |
| T-N5.7.3 Requisitos no funcionales | Forma verificable de rendimiento, usabilidad y mantenibilidad, sin valores (K21); guías de rendimiento y cobertura A CONSTRUIR. **Prueba de arquitectura** (esencial por K-I.2, como lectura de la métrica de mantenibilidad de `FPT:L623-L625`): una prueba que falla cuando alguien agrega una referencia prohibida entre capas; EJ-N5.14 (Er, `LE@1f02f40`) es su molde, y la versión local en .NET 10 queda A CONSTRUIR (PdC-4, §7) | sin pregunta propia: comparte la de T-N5.7.1; la de la prueba de arquitectura, A CONSTRUIR |
| T-N5.8.1 Suites en el pipeline | El dueño del pipeline es N6 | ¿Cómo sé que cada integración deja las pruebas en verde sin correrlas a mano? |
| T-N5.8.2 Pruebas generadas con IA | · no se aceptan sin verlas fallar | sin pregunta propia: comparte la de T-N5.8.1 |
| T-N5.1.4 La prueba depende de la capa | Elegir la prueba sin levantar más de lo que su pregunta pide (`PAN:L1030`). La regla de dependencia decide qué prueba es posible: dominio, unitaria pura sin dobles; aplicación, unitaria con dobles del repositorio o integración; infraestructura, integración contra el motor real; superficie, E2E (`PAN:L572-L577`). «Cada prueba responde una sola pregunta, con el sistema bajo prueba más chico que pueda responderla; la arquitectura decide qué tan chico puede ser» (`PAN:L1030`). En el caso: las reglas, unitarias; el caso de uso expuesto, integración en proceso; la regla que vive en la base, PostGIS real; la promesa de la pantalla, bUnit o E2E (`DEV:L233-L236`) · no es una preferencia del equipo: en el esquema clásico la misma regla sólo se alcanza con «un doble de la DAL, o una base de prueba» (`PAN:L592`); este tema es dueño de esa explicación y T-N1.9.2 la nombra en una línea. Prerrequisitos propios: U-N1.3, U-N1.5 y T-N1.9.2. Ejemplo: la misma regla del tramo, probada en EJ-N1.17 (necesita base) y en EJ-N1.13 (sin base), con las dos salidas capturadas. Marca PPS: esencial (`PC:L230`; `PC:L237`) | ¿Cuál es la capa más adentro donde puedo responder la pregunta de esta prueba? |
| T-N5.5.4 Escribir y estabilizar un caso E2E en Blazor Server | La prueba de pantalla que falla sin que nadie haya tocado el código. Localizadores como contrato con la interfaz, aserciones que esperan, datos sembrados, esperar la interactividad y aislar el estado que vive en el servidor (`E2G/Beginner-Guide.md`, §6.1–§6.4 y §7.1–§7.3, L623–L836); el circuito y su corte son de U-N4.1, a la que remite; el catálogo de intermitencias (§7.6, L986). Serie de la guía 2: `E2E-00` a `E2E-04`, de la copia vigente `E2G/` · no es reintentar hasta que pase, ni probar una regla de dominio por la pantalla, que va «Abajo, no acá» (`E2G/Mapa-Del-Conjunto.md:L94`). Ejemplos: EJ-N5.3 (existente) y EJ-N5.11 (AC, opcional). Marca PPS: opcional | ¿Por qué esta prueba pasa una vez y falla otra sin que nadie haya tocado el código? |

**Metodología** (N5 §4): los casos salen de la historia y la tarea 8 (B) o de la spec y la matriz de U-N8.4 (C); en los dos, escribir, ver en rojo, corregir. **Guías:** si alguien rompiera la regla más importante del tramo, ¿qué prueba fallaría?; ¿con qué cuenta escribe esta prueba?; cierre: ¿cuándo no conviene automatizar?

**Las pruebas por línea** (`DEV:L242-L244`, [MC] adaptada; `ENM-A` B5). Los capítulos de pruebas de las guías 3 y 5 **aplican** temas de la guía 2 y no son dueños de ninguno (`DEV:L403` y `DEV:L279`, [MC] adoptadas):

| | Guía 3, tradicional (B) | Guía 5, parte 2, SDD (C) |
| --- | --- | --- |
| De dónde sale el caso | Tarea 8 del Plan y criterios de la historia (U-N5.6, U-N5.7) | Matriz criterio → prueba de la spec (U-N5.8, U-N8.4) |
| Qué prueba lleva cada clase | T-N5.1.4 | T-N5.1.4 |
| Ver la prueba en rojo | Antes de darla por buena | Además, toda prueba generada con IA, antes de aceptarla (T-N5.8.2) |
| Cierre | Definición de terminado (T-N5.6.3) | La misma, más la verificación contra la spec |

**U-N5.8 en la guía 2** (`DEV:L248`, L431, [MC] adaptadas; `ENM-A` B6). La guía 2 es dueña de qué suites corren en cada integración y cómo se separan: las que piden base o navegador llevan una categoría, por criterio de la comisión (que Lab-E2E lo haga así queda SIN VERIFICAR). El pipeline es del complemento de N6. Molde para atar una suite al merge: `E2G/Beginner-Guide.md` §8.4 (L1296). La marca no cambia (K-I.4).

**Estilo de relato** (`DEV:L152`, L581, decisión: «con el mismo estilo de relato» que Lab-E2E; `ENM-A` B7). Cada capítulo de la guía 2 abre con «De qué va», «Para quién» y «Qué deja», como los 11 documentos de `E2G/` y los tres de `Test-Guide/`; el tema conserva la sección 1 de la plantilla (§3.1). La serie E2E de la guía es `E2G/`, de `E2E-00` (`Beginner-Guide.md`) a `E2E-04` (`Del-Requerimiento-Al-Caso.md`); «del requerimiento al caso» sigue en T-N5.6.2.

**Versiones de las herramientas** (`ENM-A` B8; regla de §3.1, «Versiones»):

| Herramienta | Versión en el laboratorio | Versión oficial y fecha |
| --- | --- | --- |
| Microsoft.Playwright.NUnit | 1.62.0 (`LE/tests`, `59399ba`) | 1.65.2, «Last updated 12/1/2026» (https://www.nuget.org/packages/Microsoft.Playwright.NUnit, 2026-12-08) |
| NUnit | 4.3.2 (ídem) | 5.0.0, «Last updated 9/27/2026» (https://www.nuget.org/packages/NUnit, 2026-12-08): salto de versión mayor |
| Microsoft.AspNetCore.Mvc.Testing | 10.0.11 (ídem) | 11.0.0, «Last updated 11/10/2026»; la más alta de la línea 10.0 es 10.0.15 (https://www.nuget.org/packages/Microsoft.AspNetCore.Mvc.Testing, 2026-12-08): salto de versión mayor |
| bunit | 2.15.2 (`LE@1f02f40`, vía N5 §5) | 2.15.2, «Last updated 11/10/2026» (https://www.nuget.org/packages/bunit, 2026-12-08) |
| Testcontainers.PostgreSql | no está | 4.17.0, «Last updated 11/16/2026» (NuGet, 2026-12-08) |
| EF Core, PostgreSQL y PostGIS | — | La fija N2: «EF Core 10: SIN VERIFICAR» (§5.1.3); PostgreSQL y PostGIS, SIN VERIFICAR |

Los dos saltos de versión mayor son pregunta P-ENM-A.3 (§10).

**Documento de detalle:** `ARTIFACTs/Temas/05-Testing-Variantes-Y-Criterios.md` — producido (folio 009); anterior a la 2.0: desactualizadas las siglas (advertencia de la copia vieja), §1 (guía dueña), §2, §3 (U-N5.1, U-N5.5, U-N5.8), §4.2, §5 («Nivel» se lee «Marca PPS»), §6 y §7 (orden y destino) (`ENM-A` §6; `ENM-C` §6).

### 5.3 Guía 3 · Desarrollo tradicional

#### 5.3.1 N7 — Desarrollo tradicional: disciplinas, Scrum y del problema a la tarea

**Propósito.** Descender de un problema a las tareas del equipo, que es el recorrido del mapa-simple (N7 §1.1) [E2]. Todas las unidades son del foco B, escenario E7, sobre el caso E1 → E2. Entrega a N1 historias y tareas por capa; es el contraste de N8 y le entrega el nivel de producto del mapa en dos niveles: el descenso de EJ-N7.6 es la primera mitad de U-N8.0 (`ENM-B` §3.3). Ninguna unidad, tema ni pregunta de N7 cambia con la guía 5 (`DEV:L67`). Corrección de integración: N7 §1 dice que entrega a N5 «aceptación automatizada»; rige «demostrada y trazada» (K-I.3).

| Unidad | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- |
| U-N7.1 Disciplinas, marcos y «tradicional» | Decir qué disciplina estudia cada parte del problema; distinguir disciplina de marco | — | Negocio, Producto y Proyectos esenciales; Sistemas y Procesos opcionales; T-N7.1.2–7.1.4 complementarios | identificación | EJ-N7.1, 7.4, 7.11 |
| U-N7.2 Del problema al Product Goal | Redactar problema, visión y Product Goal de la etapa base | U-N7.1 | esencial (tarea 1) | DoD 6 | EJ-N7.2, 7.5, 7.6 |
| U-N7.3 Épicas, descubrimiento e historias | Descomponer una épica en historias con criterios «dado, cuando, entonces» y corregir una mal escrita | U-N7.2 | esencial (tarea 2, `PC:L338`) | DoD 1 | EJ-N7.3, 7.5, 7.7 |
| U-N7.4 De la historia a la tarea técnica | Tareas por capa que forman una porción vertical, en el orden de terminado | U-N7.3; capas (`PC:L339`), en paralelo con U-N1.2 | esencial (tarea 6) | DoD 2 y 3 | EJ-N7.9 |
| U-N7.5 Backlog, priorización e incrementos | Ordenar en compromiso, Bloques 1 y 2, Bloque 3 y horizonte | U-N7.3, U-N7.4 | esencial (tarea 4); DoR opcional | lista de T4 y los seis puntos sobre un ítem | EJ-N7.2, 7.8 |
| U-N7.6 El Sprint | Separar porqué, qué y cómo; reconocer Daily Scrum y Review en la rutina y los Encuentros | U-N7.5 | Goal, Daily y Review esenciales; Planning, Sprint Backlog y Retrospective opcionales (`COH` §7, P-5) | identificación; DoD 6 | EJ-N7.1, 7.11 |
| U-N7.7 Hitos, dependencias y riesgos por horas | Ubicar la porción en los Encuentros y distinguir hito de tarea | U-N7.5 | esencial | DoD 6 | EJ-N7.10 |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N7.1.1 Seis disciplinas | Dimensiones de un mismo problema · no son un orden de trabajo | ¿Quién estudia cómo convertir las necesidades de una organización en soluciones? |
| T-N7.1.2 Disciplina no es marco | Scrum organiza, no dice cómo investigar | ¿Qué dice cómo organizar el trabajo, pero no cómo investigar el problema? |
| T-N7.1.3 Tradicional frente a Scrum | Definir todo al inicio frente a conocimiento progresivo; contraste, no juicio | ¿Qué forma de trabajo intenta definir al inicio todos los requisitos, las etapas y el cronograma? |
| T-N7.1.4 Seis etapas del recorrido | Del problema a la mejora continua; pueden solaparse · no es una disciplina | ¿En qué tramo del recorrido estamos, del problema a la mejora continua? |
| T-N7.2.1 Problema | «Reemplazar el SAER por un sistema web propio…» (`PC:L100`) · no es la solución | ¿Qué problema queremos resolver? |
| T-N7.2.2 Visión | Si sirve para cualquier producto, es vaga | ¿Qué producto imaginamos para resolverlo? |
| T-N7.2.3 Product Goal | «Iniciar el módulo de red vial e inventario» · no es toda la visión | ¿Cuál es el gran objetivo del producto en esta etapa? |
| T-N7.3.1 Épica | Capacidad que no cabe en un período; no está en la Scrum Guide | ¿Qué grandes capacidades necesita el producto? |
| T-N7.3.2 Descubrir funcionalidades | La entrevista de T1 · no es copiar los «Quiero…» de la idea | ¿Cómo sabemos qué necesita cada rol del sistema? |
| T-N7.3.3 Historia de usuario | Requisito desde quien usa · no es una tarea ni una tecnología | ¿Qué puede hacer un usuario concreto? |
| T-N7.3.4 Criterio de aceptación | «dado, cuando, entonces»; entrada de N5 · no es la definición de terminado | ¿Cómo sabe un compañero que la historia está cumplida? |
| T-N7.4.1 Análisis funcional y técnico | Ocurren en paralelo · no es una fase posterior | ¿Qué análisis corre mientras se escriben las historias? |
| T-N7.4.2 Tarea técnica | Sub-task de una historia · no es el trabajo técnico sin historia | ¿Qué trabajo de implementación hace falta? |
| T-N7.4.3 Porción vertical | Atraviesa todas las capas · no es repartir capas entre personas | ¿Qué unidad de trabajo atraviesa todas las capas y entrega una funcionalidad? |
| T-N7.5.1 Product Backlog | Lista ordenada y emergente · no es un plan completo | ¿Qué trabajo conocido existe para hacer evolucionar el producto? |
| T-N7.5.2 Refinamiento | Actividad continua · no es un evento al final (K9) | ¿Qué actividad continua agrega detalle, orden y tamaño a los ítems? |
| T-N7.5.3 Incremento y terminado | Nace cuando un ítem cumple la definición de terminado | ¿Qué versión demostrable sale de este período? |
| T-N7.6.1 Sprint Planning (opcional) | Porqué, qué y cómo · no es sólo seleccionar | ¿Por qué es valioso este Sprint, qué se hará y cómo? |
| T-N7.6.2 Sprint Goal | Un solo objetivo · «No es una lista de tareas» | ¿Qué valor concreto queremos entregar al finalizar este Sprint? |
| T-N7.6.3 Sprint Backlog (opcional) | Goal, ítems y plan · no está separado del Goal | ¿Qué plan reúne el porqué, el qué y el cómo de este Sprint? |
| T-N7.6.4 Daily Scrum | En el Plan: apertura y cierre de sesión y seguimiento de ≤ 30 min cada 8 h | ¿Cómo vamos hacia el objetivo del período y qué hay que ajustar? |
| T-N7.6.5 Sprint Review | En el Plan: el Encuentro 3 · no es el Daily Scrum | ¿Qué resultado dio el período y qué se adapta? |
| T-N7.6.6 Retrospective (opcional) | Mira la forma de trabajar; sin análogo en el Plan | ¿Cómo trabajamos mejor el próximo período? |
| T-N7.7.1 Hito | «No es trabajo.» «No tiene duración.» | ¿Qué punto de control indica que se alcanzó un objetivo significativo? |
| T-N7.7.2 Plan por horas | Encuentros a 16, 32, 51 y 60 h · no es un calendario | ¿En qué unidad fija el proyecto sus puntos de control? |
| T-N7.7.3 Dependencias y riesgos | Se declaran y se vigilan · no son tareas | ¿Qué tiene que pasar antes para que mi porción avance, y qué podría impedirlo? |

**Metodología** (N7 §4): con B, clasificar entregables de T1–T4, corregir historias malas, escribir las del tramo y un `gantt`; con C, la historia sigue en el nivel de producto; cada historia elegida baja a una spec de porción, y sus criterios, a la matriz criterio → prueba (U-N8.0). La historia es la intención y la spec la vuelve verificable (N8 §2; `ENM-B` §3.3). El capítulo de pruebas de la guía 3 aplica la guía 2 (§5.2.1, «Las pruebas por línea»). **Guías:** ¿el actor es un rol o un componente?; ¿mi Goal es un resultado o una lista?; cierre: el Sprint no aplica en un plan por horas. Que la Scrum Guide no nombre la DoR queda SIN VERIFICAR (U-N7.5).

**Documento de detalle:** `ARTIFACTs/Temas/07-Desarrollo-Tradicional-Scrum.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 y §1.1 (guía dueña, la integración en las dos líneas y el nivel de producto de U-N8.0), §4 (EJ-N7.1), §5 («Nivel» se lee «Marca PPS»), §6 (relación con N8) y §7 (orden, destino e integración en las dos líneas) (`ENM-B` §6; `ENM-C` §6).

### 5.4 Guía 4 · Agentes, orquestación, skills y memoria

#### 5.4.1 N11 — Agentes, orquestación, skills y memoria, y los marcos para construir y para organizar agentes

**Propósito.** El fundamento de la **guía 4**, que quien pidió antepone a la de SDD (`DEV:L646`; `DEV:L158`) [E2]: qué ve el modelo, qué es una herramienta, un agente, un subagente, la orquestación, una skill y la memoria, y los seis marcos del dictado de la 01:02, en dos familias (N11 §1.1, §4) [E2]. No es un foco nuevo: es derivado y lo usan el foco C (guía 5, N8) y la guía 6 (N12). **Sirve a** la guía 5 (memoria, skills y subagentes en el ciclo SDD, `DEV:L21`, `DEV:L62-L65`) y a la guía 6 (`DEV:L164`, [MC] adoptada). **La usan** las rutas 1-2-4-5 y 1-2-4-6 (`DEV:L253-L256`). **Dueño único** (`DEV:L279`, [MC] adoptada) de modelo y contexto, herramienta, agente y subagente, orquestación, skill, el servidor MCP como concepto, la memoria y el archivo de memoria del proyecto como mecanismo, y los seis marcos; N8 sigue dueño del contenido de la constitución (T-N8.2.1) y N12, de cómo una aplicación .NET expone sus herramientas (N11 §1.1, §2) [E2]. En la guía 4, **herramienta** es la función que el modelo pide y el código ejecuta; al programa que ejecuta al modelo se lo llama **agente de código** (K-N11.1; `CG-GEN:L89`, `AIL:L807`). Escenarios E1 y E2 sin la aplicación (asistente de consola con datos inventados, ILUSTRATIVOS) y E7 (N11 §1.3). Fuera: la capa de IA dentro de la aplicación (N12), el ciclo SDD (N8), fundamentos de modelos de lenguaje, los doce agentes por capa de `ISDD:L333-L345` y LangGraph como ejemplo propio (N11 §1.4). **Marca PPS: sin fuente en el Plan** en las seis unidades y en todos sus temas: el Plan no nombra agentes [E1 en N11 §1.2]; la guía va completa (`DEV:L81-L83`, decisión; las marcas, `DEV:L87`, [MC] adoptada). Si la PPS usa la línea C, U-N11.2 y U-N11.3, con su prerrequisito U-N11.1, van antes de U-N8.0, la unidad puente (§4.2; §4.3.3, «Ruta C»).

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N11.1 Modelo, contexto y herramienta | derivado · E1, E2 | Dada una corrida de un asistente, listar qué entró al contexto y qué herramienta pidió el modelo, y distinguir qué ejecutó el modelo y qué el código | U-N1.0 (C#); ninguno de IA | sin fuente en el Plan | identificación (N10 §5.5) con P1 y P2; la corrida marcada, ante un compañero (DoD 1) | EJ-N12.8; EJ-N11.12 (AC) |
| U-N11.2 Agente, subagente y orquestación | derivado · E2, E7 | Decidir, para una tarea, si alcanza una llamada con herramientas, un workflow o un agente, y si conviene un segundo agente, y justificarlo | U-N11.1 | sin fuente en el Plan | decisión de escalón con su motivo para el registro del bache, revisada por un compañero (DoD 4) | EJ-N11.1, EJ-N12.11, 12.12 |
| U-N11.3 Skills y memoria | derivado · E7 | Escribir un `SKILL.md` válido y un archivo de memoria del proyecto, y elegir el mecanismo que corresponde a un comportamiento | U-N11.2 | sin fuente en el Plan | un `SKILL.md` que cumple la especificación de Agent Skills y el archivo de memoria, en el repositorio (DoD 6) | EJ-N11.2, 11.8, EJ-N12.13; EJ-N11.15 (AC) |
| U-N11.4 Frameworks para construir agentes con código | derivado · E1, E2 | Ejecutar o leer el asistente de inspección en los tres marcos y señalar en cada uno dónde se definen el agente, las herramientas y la memoria | U-N11.1 a U-N11.3; U-N1.5 para T-N11.4.3; Python básico, prerrequisito externo: no hay unidad de Python en el temario | sin fuente en el Plan | en un marco a elección, marcar agente, herramientas y memoria ante un compañero (DoD 1); el bache registrado guarda fecha y autor (DoD 5) | EJ-N12.14; EJ-N11.9 a 11.12 (AC) |
| U-N11.5 Marcos para organizar agentes de desarrollo | derivado · E7 | Reconocer en un repositorio los archivos que deja cada marco y decir qué pieza del ciclo SDD de N8 ocupa cada uno | U-N11.3; U-N8.1, recomendada (no es prerrequisito duro) | sin fuente en el Plan | la lista de archivos de un marco y la pieza del ciclo de N8 que ocupa cada uno, al día con el repositorio (DoD 6) | EJ-N11.8; EJ-N11.13 a 11.15 (AC) |
| U-N11.6 El ejemplo común y el contraste | derivado · E1, E2, E7 | Completar una fila de `Comparacion.md` para un marco que no estudió, a partir de su ejemplo | U-N11.4, U-N11.5 | sin fuente en el Plan | la fila y una frase de cuándo conviene, ante un compañero (DoD 1) | EJ-N11.9, 11.16 (AC) |

La apertura de U-N11.4 separa **las dos familias** (`DEV:L195-L197`): «para construir agentes, con código: el agente vive dentro de la aplicación»; «para organizar a los agentes que desarrollan: el agente trabaja sobre el proyecto». Su pregunta: ¿el agente va a vivir dentro de mi aplicación o va a trabajar sobre mi proyecto? (P9). Las secciones de marcos siguen un orden fijo de seis preguntas (`DEV:L199`, más el «qué no es» de N10 §4): qué es y quién lo mantiene; qué resuelve y qué no es; cómo nombra los siete conceptos; cómo se instala, con versión fija, fuente oficial y fecha; su ejemplo; cuándo conviene y cuándo no.

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N11.1.1 Modelo y contexto | El modelo «interpreta, razona y decide con el texto que tiene en contexto» (`CG-GEN:L88`); cada archivo cargado ocupa contexto (`CG-GEN` §4.7); separa modelo, programa que lo ejecuta y manejo (`CG-GEN:L81-L91`) · no es la memoria, que es una de las fuentes del contexto | Cuando le escribo a un asistente en un chat, ¿qué texto tiene delante el modelo al responder, y qué queda afuera aunque exista en el disco? |
| T-N11.1.2 Herramienta | «el modelo pide, la aplicación ejecuta» (`AIL:L807`) · no es la skill ni «la herramienta» de `CG-GEN:L89`, que aquí es el agente de código | ¿Cómo hace el modelo algo que el texto solo no hace, como leer una base o guardar un dato? |
| T-N11.2.1 Agente | El escalón en que «el modelo dirige el bucle»; en el workflow el «camino [es] fijo en código» (`AIL:L808-L809`); rol, instrucciones, contexto, herramientas, memoria de trabajo y criterios de finalización (`ISDD:L307-L331`) · no es un asistente que sólo responde texto (escalón 0) | ¿Quién decide el próximo paso: el código o el modelo? |
| T-N11.2.2 Agente definido y subagente | El efímero «nace con una carta escrita en ese momento y desaparece al terminar»; el definido es «un archivo markdown con encabezado YAML» (`CG-GEN:L446-L451`); con Claude, el que investiga en Research y el que revisa (`DEV:L65`) · no es un rol escrito dentro del mismo prompt, que comparte el contexto | ¿Cuándo conviene que otro agente haga una parte, con su propio contexto? |
| T-N11.2.3 Orquestación | Quién reparte, en qué orden y quién decide: centralizada o no, secuencial o paralela, jerárquica (`ISDD:L361-L368`); en MAF, «sequential, concurrent, handoff, group-chat, and Magentic» (`AIL:L4887`); la persona como «puente decisional» (`SDD-PROMPT:L60-L62`) · más agentes no es mejor: EJ-N12.12 mide si hace falta un segundo | Si hay varios agentes o pasos, ¿quién reparte, en qué orden y quién decide al final? |
| T-N11.3.1 Skill | «Una carpeta con un `SKILL.md` (encabezado YAML con `name` y `description`, más instrucciones)»; la descripción está siempre en contexto y el cuerpo entra al usarse (`CG-MET:L92-L94`); responde al «cómo» (`CG-MET:L39`) · no es una herramienta: no se ejecuta, se lee (`DEV:L220`) | ¿Cómo se escribe una vez un procedimiento que el agente sigue cada vez que la tarea lo pide? |
| T-N11.3.2 Memoria | La de la conversación (en MAF, `AgentSession`, `AIL:L2125`) y la persistente, «archivos markdown que el agente escribe y lee» (`CG-GEN:L243-L245`), más `CLAUDE.md`, que se carga en cada sesión (`CG-GEN:L216`); en el OpenAI Agents SDK, *Sessions* · no es la constitución como artefacto SDD (T-N8.2.1) | ¿Qué tiene que recordar el agente entre un mensaje y otro, y entre una sesión y otra? |
| T-N11.3.3 Elegir el mecanismo | Regla en el prompt, memoria, `CLAUDE.md`, hook, skill, agente definido, servidor MCP o plugin (`CG-GEN:L207-L235`); «El agente es el *quién*, la skill el *cómo* y el MCP el *de dónde*» (`CG-MET:L242`). El servidor MCP como concepto es de este tema (EJ-N12.13); cómo lo expone una aplicación .NET es de N12 · no es «ponerlo todo en el prompt» | Para fijar un comportamiento, ¿regla, memoria, `CLAUDE.md`, hook, skill, agente o servidor MCP? |
| T-N11.4.1 LangChain (con LangGraph) | Composición de piezas; LangGraph, «a low-level orchestration framework and runtime for building, managing, and deploying long-running, stateful agents» (`AIL:L2190`); sin LangGraph oficial para .NET (`AIL:L2192`). Versión fija: `langchain` 1.5.2, `langgraph` 1.2.25 (PyPI, 2026-12-08) · no es LangGraph, ni un producto de .NET, ni el Agents SDK | ¿Cómo armo el agente combinando piezas intercambiables (modelo, herramientas, memoria) y, si el proceso es largo y con estado, cómo lo orquesto? |
| T-N11.4.2 Agents SDK | El OpenAI Agents SDK, «with very few abstractions»: agentes, *handoffs*, *guardrails*, *sessions*, *tracing* (página oficial, 2026-12-08); al lado, en una mención, el Claude Agent SDK, el motor de un agente de código como biblioteca ([MC] adaptada, `DEV:L200`; `N11` §9, propuesta 3): no es un séptimo marco, no tiene ejemplo propio ni variante de EJ-N11.11 ni fila en `Comparacion.md` mientras PN-1 (§10) siga abierta. Versión fija: `openai-agents` 0.26.2; `claude-agent-sdk` 0.2.190 (PyPI, 2026-12-08). Fabricante adoptado por propuesta (K-N11.3) · no es la API de OpenAI a secas; el Claude Agent SDK no es un marco para escribir el bucle propio | ¿Cómo escribo mi propio bucle de agente con pocas piezas, y hago que un agente le pase el trabajo a otro? |
| T-N11.4.3 Semantic Kernel y su sucesor, MAF | Quien pidió nombró Semantic Kernel (SK), con su ejemplo (`DEV:L187`, L192); el ejemplo común va en MAF (Microsoft Agent Framework), con SK al lado en EJ-N11.12 ([MC] adoptada, `DEV:L201`; `N11` §9, propuesta 4; pregunta PN-4, §10). MAF, «sucesor directo de Semantic Kernel y de AutoGen» (`AIL:L2115`); «SK sólo si ya está» (`AIL:L2333`). Versión fija, la de la casa: `Microsoft.Agents.AI` 1.26.0 y `Microsoft.SemanticKernel` 1.81.0, con `Microsoft.Extensions.AI` 10.11.0 (`AIL:L4760`, `L4771-L4777`); vigentes en NuGet, 1.29.0 y 1.83.0 (2026-12-08) · MAF no es Microsoft.Extensions.AI, sobre la que se construye | ¿Cómo armo el agente en .NET? |
| T-N11.5.1 BMAD Method | Instalador `bmad-method` 7.2.1 (npm, 2026-12-08), «A thin wrapper around the skills CLI», que instala módulos «as agent skills»; el repositorio del método, https://github.com/bmad-code-org/BMAD-METHOD, tiene como última etiqueta `v7.2.1`, igual al instalador [E1: `git ls-remote --tags`, 2026-12-08]; que esa etiqueta sea la del módulo `skills/method`: SIN VERIFICAR · no es un agente de código: son roles y flujos que un agente de código carga | ¿Cómo reparto el desarrollo entre roles de agentes, como un equipo? |
| T-N11.5.2 Agent OS | «a lightweight system for defining and managing your coding standards in AI-powered development» (https://buildermethods.com/agent-os, 2026-12-08); versión: `v3.0.0`, la última etiqueta de https://github.com/buildermethods/agent-os [E1: `git ls-remote --tags`, 2026-12-08]; misión, tareas y estructura de archivos SIN VERIFICAR · no es la constitución de N8 ni `CLAUDE.md`, que no descubre estándares ni da forma a una spec | ¿Cómo descubro y documento los estándares de código que el proyecto ya sigue, y hago que cada spec nueva salga alineada con ellos? |
| T-N11.5.3 Agent Skills (estándar) | «A skill is a directory containing, at minimum, a `SKILL.md` file»; `name` («Max 64 characters. Lowercase letters, numbers, and hyphens only») y `description` («Max 1024 characters») (https://agentskills.io/specification, 2026-12-08); versión SIN VERIFICAR. BMAD 7 se instala con este formato: las dos filas no son independientes · no es una función ejecutable | ¿Cómo empaqueto una capacidad para que la usen distintos agentes de código? |
| T-N11.6.1 El enunciado común | Dos tareas con datos inventados (ILUSTRATIVOS): «¿Qué defectos abiertos tiene el tramo T-12?» y «Anotá un bache en el km 3,2 del mismo tramo»; la verificación son las dos respuestas y el registro guardado (`DEV:L210-L214`, adaptado). Ningún dato de SigmaVial ni del organismo (`011` §5, restricción 8) | sin pregunta propia: el enunciado de P10 a P16 |
| T-N11.6.2 La tabla de contraste | Una fila por marco; columnas agente, herramienta, orquestación, memoria, skill, archivos que deja, «se apoya en», versión y cuándo conviene (`DEV:L221`, más dos columnas) · no es elegir por popularidad | Con el mismo enunciado, ¿dónde pone cada marco el agente, la herramienta, la orquestación, la memoria y la skill? |
| T-N11.6.3 Herramienta frente a skill en el mismo caso | Registrar es una función que el agente llama en la familia de construir, e instrucciones que el agente lee en Agent Skills (`DEV:L220`) | sin pregunta propia: usa P2 y P6 sobre un caso |

**Metodología** (N11 §4): los conceptos son iguales con B y con C. Con C, el novel define en `.claude/agents/` el revisor de la porción de N8 y escribe las skills de especificar y de verificar de N8 (`DEV:L54`, `DEV:L59`); con B, el mismo análisis decide que no hace falta agente y la skill redacta una historia de N7. Los marcos se leen contra `00-Comun/` y su `SALIDA.md`; los que piden suscripción se estudian sin correrlos (`DEV:L222`). Plantillas de la guía 4: `Plantilla-CLAUDE.md`, `Plantilla-Agente.md` y `Plantilla-Skill.md` (`DEV:L339`, `DEV:L416`, [MC] adoptada). **Guías:** ¿qué pasa si la herramienta devuelve más datos de los necesarios?; «Si alcanza una función, no se usa un agente» (`AIL:L2125`); ¿cuándo no conviene una skill? (cuando el comportamiento debe valer siempre: hook, `CG-GEN:L233`); cierre: ¿qué columna de `Comparacion.md` queda vacía en cada marco, y por qué?

**Versiones** (N11 §4.4, consultadas el 2026-12-08). **Regla (K-N11.2, rige también en la guía 6):** se fija la versión de la casa; la vigente entra sólo con una corrida que la verifique. Sin versión de la casa, se fija la vigente con su fecha, y la corrida del piloto la confirma (así van Python, Node, `langchain`, `openai-agents` y `claude-agent-sdk`). Entorno de los ejemplos: Python 3.13.18; `langchain-ollama` 1.2.0; servidor Ollama 0.40.11, la de la casa, con `qwen3.5:4b` (`AIX/11-Agente-Con-Aprobacion/README.md:L85`), y 0.40.21 como vigente candidata, pendiente de corrida (etiqueta `v0.40.21` de https://github.com/ollama/ollama, `git ls-remote`, 2026-12-08); Node 26.14.0 LTS; CLI `skills` 1.9.1, la que fija `bmad-method` 7.2.1 en sus dependencias, y 1.10.1 como vigente (`npm view skills`, registry.npmjs.org, 2026-12-08) [E1]; Claude Code `@anthropic-ai/claude-code` 2.1.332 (`stable`) [E1: PyPI, NuGet, npm, nodejs.org, python.org y Docker Hub]. **Modelo local:** MAF con `OllamaSharp` 5.5.0 (`AIL:L4764`); LangChain con `langchain-ollama`, que se confirma en el piloto; el Agents SDK con Ollama queda SIN VERIFICAR y la alternativa es la clave `OPENAI_API_KEY` (K-N11.4; `DEV:L223`).

**Documento de la guía:** el de la guía 4 en `RG/Guias/` (ENM-C C-2), con sus ejemplos en `Ejemplos/04-Agentes/` — A CONSTRUIR.

### 5.5 Guía 5 · Desarrollo con SDD

#### 5.5.1 U-N8.0 — Del mapa-simple al SDD: el mapa en dos niveles (unidad puente)

**Propósito.** Abrir la guía 5 para quien viene del mapa-simple: un mapa que responda qué cambia con SDD, cómo son los pasos, qué preguntas me hago y cómo construyo los agentes (`DEV:L34`, `DEV:L36`, `DEV:L107`; [MC] de `DEV:L109`, adoptada) (ENM-B §3.2, §4) [E2]. Es la primera de las cinco unidades de N8: U-N8.0 → U-N8.1 → U-N8.2 → U-N8.3 → U-N8.4 (ENM-B §3.1). El descenso de producto no cambia; cambia cómo se ejecuta cada porción. El nivel de producto es el de N7 (guía 3) y las piezas del asistente se construyen en la guía 4 (N11): aquí sólo se dice qué pieza actúa en cada paso y se remite (ENM-B §3.5). La guía 5 va en dos partes: **parte 1, el diseño**, U-N8.0 a U-N8.3, sobre la arquitectura de N1; **parte 2, las pruebas**, U-N8.4, dueña de la matriz criterio → prueba, U-N5.8 en su parte de verificación de la spec y, aplicadas a esa matriz y remitidas a la guía 2, U-N5.2, U-N5.3, U-N5.4 y U-N5.5; U-N5.6 y U-N5.7 entran como contraste con la línea B (ENM-B §3.7; `DEV:L152`, `L581`, `L618`). El método se llama SDD; la spec es su artefacto (`DEV:L160`; ENM-B §3.8).

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N8.0 Del mapa-simple al SDD: el mapa en dos niveles | C sobre B · E7, con la porción E1 · C1 | Ubicar una porción del caso vial en el mapa en dos niveles: nombrar el paso en que está, el artefacto que le falta y qué pieza del asistente actúa, y decir qué paso del mapa-simple le corresponde | U-N7.3, U-N7.4, U-N7.5 y, en lo esencial, U-N7.6 (guía 3); U-N11.2 y U-N11.3 (guía 4). Para quien no leyó la guía 3, la unidad abre con un resumen del nivel de producto, una línea por paso de R5 §1.2, y remite a U-N7.3 a U-N7.6 | sin fuente en el Plan (el Plan no nombra SDD: N8 §1.2) | identificación: dado un artefacto del caso (una historia, una spec, un `tasks.md`), nombrar el paso y el vecino que no es; DoD 6 sobre el mapa de la porción (EJ-N8.11) | EJ-N7.1; EJ-N8.10, 8.11, 8.12 (AC); EJ-N8.15 |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Ruta PPS si toma C |
| --- | --- | --- | --- |
| T-N8.0.1 Qué cambia con el SDD | El descenso de producto no cambia; la spec pasa a ser el artefacto del que se deriva el código y contra el que se lo verifica (`DOC-SDD:L32`; `CURSO`: «the spec is the source of truth, and code is a build output») · no es abandonar Scrum ni la historia, y no es cascada: es una spec «suficiente para la próxima porción de trabajo» (`DOC-SDD:L48`) | Si ya sé bajar de un problema a las tareas, ¿qué cambia cuando una porción se construye con SDD? | esencial |
| T-N8.0.2 El mapa en dos niveles | **Producto:** igual que el mapa-simple, del problema al Sprint (N7 §3.2). **Porción:** el ciclo del curso, constitución y cuatro fases (`CURSO`), con sus artefactos. La porción es la de T-N7.4.3, «una funcionalidad que atraviesa todas las capas» (`PC:L255`); en la línea C cada porción sale de una historia elegida para el período (decisión de ENM-B). Lleva la tabla de abajo · no son dos procesos que se eligen; no es bajar de producto a código de una vez | ¿Qué mapa me deja ubicar una porción a la vez en el descenso del producto y en el ciclo de su spec? | esencial |
| T-N8.0.3 Ubicarse: qué paso aplico | El artefacto que falta decide el paso (columna «Artefacto» de la tabla) · no es la identificadora de cada paso, que es de su tema | ¿Qué artefacto de esta porción todavía no existe, o no está aprobado? | esencial |
| T-N8.0.4 Quién hace qué en cada paso | Qué decide la persona y qué pieza del asistente actúa en cada paso. Los conceptos y la construcción de las piezas son de la guía 4: subagente (T-N11.2.2), skill (T-N11.3.1) y memoria (T-N11.3.2) · no es delegar la decisión (`DOC-SDD:L56`) | En este paso, ¿qué decisión no puede delegar la persona? | esencial |

**El mapa en dos niveles** (ENM-B §3.2; la columna «Mapa-simple» usa sólo lo que el mapa tiene, R5 §1.2-§1.4; las correcciones a la tabla [MC] de `DEV:L44-L67` están en ENM-B §4, fila 1):

| Paso | Pregunta para ubicarse | Artefacto | Persona | Asistente (pieza) | Mapa-simple (B) |
| --- | --- | --- | --- | --- | --- |
| Producto | ¿Qué problema, visión, Goal, épicas e historias? | Los de N7 §3.2 | Todo | — (nivel de la guía 3) | Pasos 1 a 7 |
| Sprint | ¿Qué historias entran en este período? | Sprint Goal y Sprint Backlog | Todo | — | Pasos 8 a 10 |
| 0 · Constitución: las reglas que valen para todas las porciones | ¿Qué es siempre cierto en este proyecto? | `CLAUDE.md` o `AGENTS.md` | La escribe y la cura | La lee al empezar cada sesión: memoria del proyecto (T-N11.3.2) | No está en el mapa; lo más cercano es la definición de terminado (T-N7.5.3) |
| 1 · Research (investigar) | ¿Qué existe, qué opciones hay y qué no sé? | Notas de una página, con fuente | Decide qué se investiga | Subagentes, ayudantes con su propio contexto que devuelven un resumen (`CC-EXT`; T-N11.2.2): «each research one area in their own context window» (`CURSO`) | Análisis funcional y técnico (R5 §1.4) |
| 2 · Specify (especificar) | ¿Qué debe hacer y por qué, sin decir cómo? | `spec.md`: objetivo, escenarios, requisitos, casos borde, fuera de alcance y criterios (`CURSO`) | La firma | Redacta con una skill de especificar (T-N11.3.1) | Historias de usuario (R5 §1.3); los criterios los suma la guía 3 (T-N7.3.4) |
| 3 · Clarify (aclarar) | ¿Qué quedó ambiguo o sin decir? | La spec corregida | Responde y decide | Entrevista: «have it interview you» (`CURSO`) | Refinamiento del ítem (T-N7.5.2) |
| 4 · Build: plan | ¿Cómo se hace con nuestro stack y nuestras capas? | `plan.md` | Lo aprueba antes del código | Propone el enfoque: «plan first. Have the agent propose the approach, and review it before any code» (`CURSO`, fase 4) | Análisis técnico de la historia |
| 4 · Build: tareas | ¿En qué orden, y qué criterio cierra cada paso? | La lista de tareas | Revisa el orden y el criterio de cada una | La genera: «The agent maintains its own task list; you supervise it» (`CURSO`) | Tareas de la historia (U-N7.4) |
| 4 · Build: implementar | ¿Cómo hago esta tarea sin decidir lo que la spec no dice? | El código de la tarea | Confirma cada paso | Ejecuta | Desarrollo del Sprint |
| 4 · Build: verificar | ¿Hace lo que la spec pide? | Matriz criterio → prueba; revisión contra la spec | Revisa y firma | Corre las pruebas; un subagente revisor puede preparar la matriz (T-N11.2.2) | No está en el mapa: la definición de terminado y la revisión del compañero (`PA:L239`) |
| ↺ · Volver | ¿El código descubrió un caso que nadie previó? | Primero la spec, después el código | Decide | Actualiza lo que se le pide | Backlog vivo: spec corregida o ítem nuevo |
| ↺ · Mejorar el cómo | ¿Qué regla o procedimiento repetimos mal? | Constitución o skill corregida | Decide | — | Retrospective |

Verificar equivale a la definición de terminado y a la revisión del compañero, no a la Sprint Review; `tasks.md`, a las tareas de la historia, no al Sprint Backlog; la spec no reemplaza a la historia, la vuelve verificable (ENM-B §2, desacuerdo 3).

**Metodología** (ENM-B §3.2): con B, la porción E1 de la guía 3 (EJ-N7.6, EJ-N7.9) y el descenso que la produce; con C, el mismo descenso y la porción por el ciclo SDD, recorriendo la tabla sobre E1 y marcando en cada fila quién firma; actividad: ubicar cinco artefactos del caso en el mapa (EJ-N8.11). Con B, T-N8.0.3 y T-N8.0.4 no aplican: el mapa-simple ubica por su pregunta. **Guías:** ¿qué artefacto nuevo aparece entre la historia y el código?; ¿qué historia del backlog es la porción, y qué criterio suyo pasa a la spec?; ¿qué artefacto aprobó una persona y cuál produjo el asistente sin aprobación?; ¿el código descubrió un caso que la spec no prevé? Entonces se vuelve a Specify (dueño: T-N8.4.2); cierre: en un cambio que se dice en una frase, «just ask for it. Skip the plan» (`CURSO`). Sin la guía 3, el nivel de producto se lee pero no se practica (declarado en ENM-B §2.1).

**Ejemplos de la unidad** (ENM-B §3.10): EJ-N8.11, A CONSTRUIR, `02-Mapa-Conceptual/Mapa-En-Dos-Niveles.md` (`DEV:L314`) con la lámina de la guía 5 (`DEV:L343`, `L412`): el descenso vial de EJ-N7.6 en el nivel de producto y la porción E1 en el de porción. EJ-N8.12, A CONSTRUIR, `03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md` (`DEV:L318`): la tabla de arriba, con ancla por fila. EJ-N8.15, existente (texto), `MPS:L647-L656`: la cadena SDD de la casa, de la visión a las historias, el backlog y el plan de sprint, en otro proyecto (se cita el patrón). EJ-N8.10 suma T-N8.0.2 y T-N8.0.4: además de la porción con B y con C, la misma porción E1 con C, a mano y con las piezas de la guía 4; es ILUSTRATIVA (muestra el recorrido, no mide el aporte), con datos inventados del caso (`DEV:L75`). Las skills y los subagentes de ejemplo son de N11: EJ-N8.10 los usa y no los vuelve a construir.

**Documento de la guía:** `RG/Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md` (`DEV:L341-L342`; ENM-B §3.8), capítulo de apertura — A CONSTRUIR.

#### 5.5.2 N8 — Desarrollo asistido por IA con Spec-Driven Development

**Propósito.** Otro proceso para construir la misma arquitectura Clean (N8 §1.1) [E2]: el SDD estándar, con specs, y las nociones de agentes, skills y memoria «mediante Claude» (`DEV:L21`, respuesta a L-1). N8 tiene cinco unidades, en este orden: U-N8.0, la unidad puente (§5.5.1) → U-N8.1 → U-N8.2 → U-N8.3 → U-N8.4 (`ENM-B` §3.1). **Las cinco van completas** (`DEV:L81-L83`). **Marca PPS: sin fuente en el Plan** (el Plan no nombra SDD [E1 en N8 §1.2]). Si la ruta de la PPS toma C, se recomienda U-N8.0 y el núcleo de K-N8.1, la spec de E1 (T-N8.2.2) y la verificación contra la spec (T-N8.4.1) (`ENM-B` §3.9). La columna «Ruta PPS si toma C» de la tabla de temas lleva esa recomendación con las marcas de §3.1.

**La guía 5 en dos partes** (`DEV:L152`, L581, L618, decisión; `ENM-B` §3.7). **Parte 1, el diseño:** U-N8.0 a U-N8.3, sobre la arquitectura de N1. **Parte 2, las pruebas:** U-N8.4, dueña de la matriz criterio → prueba; U-N5.8, en su parte de verificación de la spec; y, aplicadas a esa matriz y remitidas a su sección de la guía 2, U-N5.2 (unitarias), U-N5.3 y U-N5.4 (integración) y U-N5.5 (E2E). U-N5.6 y U-N5.7, del criterio de la historia al caso, entran como contraste con la línea B.

**Nombres** (`DEV:L160`, L646, decisión; `ENM-B` §3.8). El método es SDD; la spec es su artefacto. Los títulos, las carpetas y los documentos dicen SDD: `Guias/05-Desarrollo-Con-SDD/Desarrollo-Con-SDD.md` (`DEV:L341-L342`). «Spec» se usa sólo para el artefacto (`spec.md`) y en los nombres propios de los niveles (Spec-First, Spec-Anchored).

**Las piezas del asistente se usan aquí y se construyen en la guía 4** (`DEV:L279`, L416, [MC] adoptadas; `ENM-B` §3.5). N8 no tiene una unidad de piezas: en cada paso nombra qué pieza actúa (T-N8.0.4), la usa en su tema (T-N8.2.1, T-N8.2.2, T-N8.4.3) y remite por id a T-N11.2.2 (subagente), T-N11.3.1 (skill) y T-N11.3.2 (memoria). En N8, «memoria del proyecto» es la constitución, que escribe la persona; el mecanismo y la memoria que escribe el agente son de la guía 4 (`ENM-B` §2, desacuerdo 1).

**Fuera de N8** (`ENM-B` §3.4):

| Fuera | Motivo y ancla |
| --- | --- |
| Los conceptos de modelo, contexto, herramienta, agente, orquestación, skill y memoria, y la construcción de las piezas | Son de la guía 4 (N11), dueña única (`DEV:L164`, L279, L416, [MC] adoptadas). N8 los usa en forma práctica (T-N8.0.4, T-N8.2.2, T-N8.4.3) y remite |
| Agentes especializados por capa y sistemas multiagente como proceso de construcción (`ISDD:L305-L391`, `L499-L510`) | K19, resuelta así: los conceptos y la construcción de las piezas, a N11; en N8, sólo el uso de las tres piezas prácticas del ciclo, la memoria del proyecto, una skill por fase repetible y dos subagentes, el que investiga y el que revisa. Los agentes por capa siguen fuera (N8 §7.2) |
| La capa de IA dentro de la aplicación | Es la guía 6 (`DEV:L174`) |

| Unidad | Foco · esc. | Objetivo | Prerreq. | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- |
| U-N8.1 Qué es SDD y por qué existe | C · E7 · C1 | Explicar en qué difiere SDD del pedido suelto, de la cascada y de la doc generada, y elegir el nivel de spec | U-N7.3, U-N7.4, U-N7.5; U-N1.2 | identificación (P1) | EJ-N8.1, 8.4 |
| U-N8.2 Constitución y especificación | C · E7, E1 · C1, C4 | Escribir la constitución, especificar E1 en `spec.md` y correr Clarify | U-N8.1; U-N7.3; U-N1.2, U-N1.6 | DoD 1 en su parte escrita | EJ-N8.1, 8.2, 8.5–8.7 |
| U-N8.3 Del plan al código sobre Clean | C sobre A · E1, E2 · C1 | Derivar `plan.md` y `tasks.md`, ordenar por capa e implementar una tarea con un asistente | U-N8.2; U-N1.4–U-N1.6; U-N5.2; U-N6.1 | DoD 2 y 3 | EJ-N8.1, 8.8, 8.10 |
| U-N8.4 Verificar contra la spec | C con N5 · E1, E2, E7 · C1 | Matriz criterio → prueba, defecto de implementación o de spec, actualizar la spec | U-N8.3; U-N5.2, U-N5.3; U-N3.2 | DoD 1, 4 y 6 | EJ-N8.3, 8.9, 8.10 |

Los prerrequisitos de N5, N6 y N3 que N8 dejó «A CONSTRUIR» los fija `COH` §2.1 [E2].

| Tema | Contenido: qué es · qué no es | Pregunta identificadora | Ruta PPS si toma C |
| --- | --- | --- | --- |
| T-N8.1.1 SDD y sus vecinos | La spec es el artefacto primario · no es cascada, ni prompt suelto, ni el fin de la revisión | ¿Qué artefacto, escrito antes del código, fija qué debe hacer el sistema y por qué? | opcional |
| T-N8.1.2 Los tres niveles | Spec-First, Spec-Anchored, Spec-as-Source; la tabla de decisión de `SDDG` es SIN VERIFICAR; sin ejemplo (hueco) | ¿Cuánto tiene que vivir esta spec después de la tarea? | opcional |
| T-N8.1.3 El ciclo adoptado | Constitución y fases del curso, con arcos de vuelta · no es cascada | ¿En qué orden se producen los artefactos, y por dónde vuelve el trabajo? | opcional |
| T-N8.2.1 Constitución | `CLAUDE.md` o `AGENTS.md`, citando el Plan. Como mecanismo es el archivo de memoria del proyecto, que escribe la persona (`MEM`) y es de la guía 4 (T-N11.3.2); aquí se trata su contenido como artefacto SDD. Lo que se necesita a veces va a una skill (T-N11.3.1) · no es la spec de una funcionalidad. Guía: ¿esta regla vale para todas las porciones, o sólo para una fase? (`ENM-B` §3.6) | ¿Qué reglas tiene que respetar el asistente en toda sesión, sin que se las repitan? | opcional |
| T-N8.2.2 Research y Specify | El qué y el porqué, nunca el cómo; siete propiedades («criterio propio» de `DOC-SDD`); Research con subagentes que investigan un área cada uno; en claude.ai, sin subagentes, un documento de hallazgos; las secciones de `spec.md` se anclan a `CURSO` (`ENM-B` §3.6) · Research no es la tarea 1 | ¿Qué hay que averiguar antes de especificar?; ¿qué debe hacer el sistema, y por qué, sin decir cómo? | **esencial** la spec de E1; `RFC 2119`, opcional |
| T-N8.2.3 Clarify | La IA pregunta, antes del plan · no es revisión del código | ¿Qué quedó sin decidir en la spec, y quién lo detecta antes de construir? | opcional |
| T-N8.3.1 Plan | El enfoque técnico con nuestro stack · no repite la spec | ¿Cómo se aborda esta spec con nuestro stack y nuestras capas? | opcional |
| T-N8.3.2 Tareas | Lista ordenada, cada una con su criterio; orden regla → API → pantalla. En Claude Code y OpenCode la lista la genera el agente: «The agent maintains its own task list; you supervise it» (`CURSO`); el novel la revisa contra el plan y contra ese orden, y EJ-N8.8 la deja escrita para estudiarla (`ENM-B` §3.6) | ¿En qué orden se construye, y qué criterio cierra cada paso? | opcional |
| T-N8.3.3 Implementar con un asistente | Primero en modo que no escribe; herramientas condicionadas a L-2 · no es delegar la decisión | ¿Cómo se ejecuta una tarea sin que el asistente decida lo que la spec no dice? | opcional |
| T-N8.4.1 Verificación de conformidad | Un caso por criterio; matriz sin filas vacías · no es juzgar si el código es bueno | ¿Cómo sé que lo que produjo el asistente hace lo que la spec pide? | **esencial**; contrato OpenAPI en el pipeline, opcional |
| T-N8.4.2 Deriva y arcos de vuelta | Ningún cambio de comportamiento entra por el código | ¿Qué pasa con la spec cuando el código descubre un caso que nadie previó? | opcional |
| T-N8.4.3 Revisión humana y firma | Recorrer los criterios. Un subagente revisor puede preparar la matriz y marcar criterios sin prueba (T-N11.2.2); la firma sigue siendo de la persona (`ENM-B` §3.6) · no es leer el diff | ¿Quién responde por lo que entra, y contra qué lo revisa? | opcional |

**Metodología** (N8 §4): con B, la historia y la tarea sin asistente; con C, `spec.md`, Clarify, `plan.md`, `tasks.md`, la tarea asistida y la matriz; contraste lado a lado (EJ-N8.10). EJ-N8.10 compara además la misma porción E1 con C, a mano y con las piezas de la guía 4, para que lo único que cambie sea el uso de las piezas; es ilustrativa: muestra el recorrido, no mide el aporte, y usa datos inventados del caso, ILUSTRATIVOS (L-2, `DEV:L75`). Las skills y los subagentes de ejemplo son de N11: EJ-N8.10 los usa y no los vuelve a construir (`ENM-B` §3.10). **Guías:** ¿un agente sin conocimiento previo podría implementar esto sin preguntar?; ¿está escrito lo que no debe hacer?; cierre: en cambios triviales sobra. La spec de ejemplo de N8 §4.2 es ILUSTRATIVA.

**Documento de detalle:** `ARTIFACTs/Temas/08-Desarrollo-Asistido-IA-SDD.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 (guía dueña e integración en las dos líneas), §1.4 (fuera), §1.5 (orden), §2 (el mapa y la cadena no tienen el puente), §3.0 (nivel), §3.2 (T-N8.2.1 y T-N8.2.2), §3.3 (T-N8.3.2), §3.4 (T-N8.4.3), §4.1 (ejemplos) y §7 (orden y destino); le falta una sección para U-N8.0 (`ENM-B` §6; `ENM-C` §6).

### 5.6 Guía 6 · Capa de IA y aplicaciones conversacionales

#### 5.6.1 N12 — Capa de IA y aplicaciones conversacionales en .NET

**Propósito.** El núcleo de la **guía 6**: «otra guía, complementaria a la de arquitectura .NET, que trate la capa de IA (*IA Layer*), que va combinada con aplicaciones conversacionales» (`DEV:L156`; dictado, `DEV:L644`) [E2]. Es un derivado del foco A: la IA **dentro** de la aplicación Clean de la guía 1; en la guía 5 la IA ayuda a construir, acá es parte del software (`DEV:L164`, [MC] adoptada; N12 §1.1). **La usan** la ruta «1, 2, 4 y 6» (`DEV:L256`) y el «segundo grupo que necesite desarrollar integración con IA» (`DEV:L83`). **Dueño único** (`DEV:L279`, [MC] adoptada) de: dónde vive la llamada al modelo en Clean (puerto propio, `IChatClient`, adaptador); «¿hace falta un modelo?» y el diseño para respuestas que pueden estar mal; el diseño conversacional; la escalera de conocimiento en la aplicación; el caso de uso como herramienta, la aprobación y el autor desde la identidad **en la aplicación**; medir una conducta no determinista; los riesgos, la telemetría y el costo de la capa (N12 §1.2). Remite a N11 (modelo, contexto, herramienta, agente, orquestación, MCP, skill, memoria y los marcos), N1, N3, N4, N5 y N6. **Escenarios:** E1 (la consulta, ahora por el asistente) y E2 (el registro, con aprobación) (N12 §1.3). **Contextos, en las ocho unidades:** C1, C2 y CTX-EXISTENTE, la capa que se agrega a una aplicación que ya existe (`AIL` §3.2, L383; `DEMO:L3`). **Actores:** los de §2.3, consulta (nivel 1) y carga (nivel 2). **Fuera:** el compromiso del caso, que deja la IA como capacidad futura (`IDEA:L92-L93`; `NI:L81`): la guía enseña sobre la aplicación de la guía 1, fuera de I0–I7, y N12 no alimenta a `NI` (K-N12.1); frameworks que no son .NET y su comparación (N11); entrenar modelos; datos reales de SigmaVial o del organismo (`011`, restricción 8). **Marca PPS: sin fuente en el Plan** en las ocho unidades y en todos sus temas [E1 en N12 §1.1: `grep -c` en `FPT` da 0]; la guía va completa (`DEV:L81-L83`, decisión; las marcas, `DEV:L87`, [MC] adoptada). Lo vial es ILUSTRATIVO; los ejemplos de `AIX/` usan Movilidad Urbana y son referencia sobre otro caso (K-N12.2). Modelo local con Ollama (`DEV:L223`; `AIL:L131`); todo ejemplo corre también sin modelo, con cliente guionado (`AIX/README.md:L37`). La guía 6 supone leída la 4 (declarado en N12 §2).

| Unidad | Foco · esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N12.1 ¿Hace falta un modelo, y dónde vive la capa de IA? | derivado de A · E1, E2 | Decidir si un pedido necesita un modelo y ubicar cada pieza en Domain, Application, Infrastructure/AI o Presentation, con el puerto en Application | U-N1.2, U-N1.3, U-N1.5; modelo y contexto de N11 | sin fuente en el Plan | DoD 2 (la regla sigue en Application, probada sin modelo); identificación | EJ-N12.2, 12.18; EJ-N12.20 (AC) |
| U-N12.2 Diseño conversacional: frontera, vocabulario y forma | derivado de A · E1, E2 | Armar, antes del código, el mapa de anillos, el glosario con sinónimos, el catálogo de destinos y la batería inicial del asistente vial | U-N12.1; U-N4.2; U-N7.3 | sin fuente en el Plan | DoD 1 en su parte escrita | EJ-N12.19 (Er); EJ-N12.21 (AC) |
| U-N12.3 Hablar con el modelo desde .NET | derivado de A · E2 | Consumir un modelo con `IChatClient`, obtener salida estructurada con campos anulables y pasarla por las reglas antes de guardar | U-N12.1; U-N1.4 | sin fuente en el Plan | DoD 2 | EJ-N12.1, 12.3, 12.4; EJ-N12.20 (AC) |
| U-N12.4 ¿Qué sabe el modelo? La escalera de conocimiento | derivado de A · E1 | Para una pregunta, elegir entre consultar el dato, contexto fijo, prefijo estable o recuperación con citas, y justificar el salto | U-N12.3; U-N2.1 | sin fuente en el Plan | identificación del escalón y su vecino | EJ-N12.5 a 12.7 |
| U-N12.5 ¿Qué puede hacer el modelo? Herramientas, aprobación y agencia | derivado de A · E1, E2 | Exponer un caso de uso de la guía 1 como herramienta de sólo lectura, sumar una de escritura con aprobación armada por el código y aplicar el escalón de agencia elegido con N11 | U-N12.3, U-N12.4; U-N11.1, U-N11.2; U-N3.4, U-N3.6 | sin fuente en el Plan | DoD 2 y DoD 5 («fecha y autor en toda escritura», `PA:L239`): el autor sale de la identidad, nunca del modelo | EJ-N12.9, 12.10; EJ-N12.22 (AC); de lectura, dueño N11: EJ-N12.8, 12.11 a 12.14 |
| U-N12.6 Probar y medir una capa de IA | derivado de A · E1, E2 | Separar lo que se prueba sin modelo en cada build de lo que se mide contra el modelo, y armar una batería con oro, no respondibles y criterio firmado antes de correr | U-N5.2, U-N5.3; U-N12.2 | sin fuente en el Plan | DoD 1 y 2 | EJ-N12.15, 12.19 (Er); EJ-N12.23 (AC) |
| U-N12.7 Asegurar, operar y decidir | derivado de A · E1, E2, E4 | Nombrar los riesgos OWASP de un escenario con su control mínimo en código (OA-S1, `AIL:L101`), configurar la telemetría sin datos sensibles y registrar una decisión de la capa como ADR | U-N12.5; U-N3.5; U-N1.7 | sin fuente en el Plan | ADR revisado; ficha de riesgo de `AIL` Anexo A.11 (L3999) | EJ-N12.16, 12.17; EJ-N12.24 (AC) |
| U-N12.8 Integración: el asistente de inspección dentro de la aplicación vial | derivado de A · E1, E2 | Sumar a la aplicación de la guía 1 el asistente de la guía 4, con diseño, herramientas, aprobación, batería y tabla de delta | U-N12.1 a U-N12.7; el ejemplo común de N11 (T-N11.6.1) | sin fuente en el Plan | DoD 1, 2 y 5; tabla de delta (OA-A6, `AIL:L95`) | EJ-N12.I (AC) |

U-N12.5 no repite N11: la escalera de agencia (P-7, `AIL:L210`), workflow frente a agente, uno o varios agentes y MCP (`AIL` §9.6–§9.9) son de U-N11.2 y T-N11.3.3; acá se aplica el escalón elegido.

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N12.1.1 ¿Hace falta un modelo? | Valor, tipos de error, umbral y qué ve la persona si la respuesta está mal (`AIL` §3.4–§3.5, L436-L479; `CDF` §8.4, L1883) · no es «agregar un chat» | ¿Qué gana el usuario con un modelo que no le dé una pantalla? |
| T-N12.1.2 Puerto propio e `IChatClient` | El núcleo depende de interfaces propias; el modelo, detrás de un adaptador (P-1, P-2, `AIL:L198-L200`; §5.3–§5.4, L1019-L1159) · no es llamar al modelo desde el controlador | ¿Qué capa define el contrato con el modelo, y cuál lo implementa? |
| T-N12.1.3 Configuración por variable | Endpoint y modelo por entorno, nada en el repo (OA-O2, `AIL:L98`; §6.5, L1339) · no es un secreto en `appsettings.json` | ¿Dónde se elige el modelo sin recompilar? |
| T-N12.2.1 Flujo de las etapas 0 a 7 del CDF | Ocho etapas con entregable y compuerta firmada; la etapa 7 vuelve a la 2 (`CDF` §7.1–§7.2, L1596-L1640, donde se llaman E0 a E7; aquí se dicen «etapa 0» a «etapa 7» del CDF para no confundirlas con los escenarios E1–E7 de §2.1) · no es una reunión | ¿En qué etapa estoy, y qué entregable la cierra? |
| T-N12.2.2 Anillos de competencia | Operar, entender el dominio, lo de al lado, afuera (`CDF` §3.1, L790-L826; `LE14` §2.1, L35-L46) · no es una lista de temas | ¿Qué preguntas contesta el asistente, cuáles deriva y cuáles rechaza? |
| T-N12.2.3 Vocabulario y destinos | Glosario y sinónimos del inexperto; catálogo cerrado de pantallas (`CDF` §4, L964; §5, L1130; §11–§12, L2279-L2436) · no es el diccionario de datos de N7 | ¿Con qué palabras pregunta el inspector, y a qué pantalla lo lleva la respuesta? |
| T-N12.2.4 El código elige, el modelo redacta | El código decide intención, cifras y destino; sin modelo, plantilla (`CDF` §6, L1285; `LE14:L12-L18`; `KAI-Conv` §0) · no es dejar que el modelo decida qué contestar | ¿Qué parte de la respuesta puede cambiar entre corridas? |
| T-N12.3.1 `IChatClient` | La interfaz de .NET para hablar con cualquier modelo, con mensajes, historial y streaming (`AIL` §6.1–§6.2, L1244-L1261) · no es el SDK de un proveedor | ¿Qué tipo de .NET me deja cambiar de modelo sin tocar el caso de uso? |
| T-N12.3.2 Salida estructurada | Objeto con esquema; lo que puede faltar es anulable (OA-D2, `AIL:L82`; §6.3, L1262) · no es confiar en el JSON | ¿Cómo convierto una frase en una propuesta de observación? |
| T-N12.3.3 La salida es una propuesta | Las reglas viven en el código; una salida inválida es un camino normal (P-8, `AIL:L212`) · no es validar en el prompt | ¿Quién decide si lo propuesto se guarda? |
| T-N12.4.1 El dato exacto se consulta | Una cifra va por un caso de uso, nunca por parecido (P-4, `AIL:L204`; §7.1, L1479) · no es RAG | ¿La calcula una consulta o la redacta un texto? |
| T-N12.4.2 Contexto fijo y prefijo | Instrucciones y datos chicos en el pedido; un corpus entero con un comienzo idéntico que el servidor reutiliza (`AIL` §4.2, L790-L843; §7.2–§7.3, L1510-L1541; `AIL:L1519`) · no es entrenar | ¿Entra todo lo necesario en el pedido? |
| T-N12.4.3 RAG con citas | Embedding: texto convertido en vector para buscar por parecido; RAG: recuperar fragmentos y validar en código cada cita (`AIL` §8.1, L1670; §8.4, L1714; P-5, L206) · no es buscar cifras | ¿De qué fragmento sale esta respuesta? |
| T-N12.5.2 Caso de uso como herramienta | El modelo pide; la aplicación ejecuta un caso de uso con la sesión puesta por el código (OA-D5, `AIL:L85`; §9.3–§9.4, L1875-L1894) · no es darle el repositorio al modelo | ¿Qué caso de uso existente responde esto? |
| T-N12.5.3 Aprobación humana | Toda escritura pide aprobación sobre argumentos que arma el código (P-6, `AIL:L208`; §9.5, L1895; OA-S4, L104) · no es un «¿seguro?» con el texto del modelo | ¿Qué ve la persona antes de que se guarde? |
| T-N12.6.1 Garantía y conducta | Una garantía se prueba en cada build sin modelo; una conducta «se informa como k de M, con el rótulo de la corrida (modelo, servidor, fecha)» (P-10, `AIL:L216`; §11.1, L2374), por ejemplo 27 de 30 (ILUSTRATIVO) · no es «el test pasó, el asistente funciona» | ¿Lo que afirmo vale en cada corrida o sólo en las entradas que probé? |
| T-N12.6.2 Cliente guionado y contrato | Doble de `IChatClient` con guion fijo; contrato: esquema, salida malformada, valor fuera de catálogo (`AIL` §11.2–§11.3, L2391-L2404; `KAI-Test` §0). Aplica la guía 2 | ¿Cómo pruebo el cableado sin servidor? |
| T-N12.6.3 Batería, oro y aceptación | Preguntas cerradas con respuesta esperada, ×3 (`CDF` §13.1, L2568-L2581; su «prueba de sitio real» se enseña sin ejecutarla, con datos ILUSTRATIVOS); oro con no respondibles (`AIL` §11.7, L2447); umbral de origen: «cada una de las tres corridas ≥ 90 %, y ninguna pregunta con dato inventado» (`KAI-Verif:L220`), que «es el umbral del proyecto para seguir, no una afirmación sobre la población» (`KAI-Verif:L224`) y no se traslada sin medir (K-N12.5); opcional: el intervalo de la tasa (`AIL` §11.4) · no es comparar palabra por palabra | ¿Contra qué preguntas, fijadas antes, acepto el asistente? |
| T-N12.6.4 Pares a ciegas y juez | La redactada no puede ser peor que la plantilla, comparada a ciegas; deciden reglas deterministas y el juez por modelo se registra (`LE15` §4.1, L205-L214); el juez tiene sesgos (`AIL` §11.6, L2434) · no es que un modelo apruebe a otro | ¿La redacción del modelo mejora o empeora la respuesta fija? |
| T-N12.7.1 Inyección y agencia excesiva | Instrucciones escondidas en un texto que llega a la aplicación; permisos de más (`AIL` §12.2–§12.3, L2585-L2609; §12.7, L2658). OWASP Top 10 LLM 2025, LLM01 y LLM06 (https://genai.owasp.org/llm-top-10/, 2026-12-08) · no se arregla en el prompt: se controla en el código | ¿Qué texto que no escribió la aplicación llega al modelo? |
| T-N12.7.2 Datos hacia el modelo | Qué datos llegan a qué modelo y dónde corre (`AIL` §12.4, L2610; P-3); en la guía, sólo inventados · no es anonimizar después | ¿Qué dato sale de la aplicación cuando pregunto? |
| T-N12.7.3 Telemetría y costo | OpenTelemetry con contenido sensible apagado por ambiente; latencia y costo (`AIL` §13.1–§13.3, L2740-L2782; P-9, L214) · no es loguear el prompt | ¿Qué veo de una llamada sin ver lo que dijo la persona? |
| T-N12.7.4 Decisiones de la capa | Trece ADR con alternativas, consecuencias y cuándo dejan de valer (`AIL` §14, L2944-L3135; OA-A1, L90) · no es la ADR de estructura de N1 | ¿Qué decisión tiene que sobrevivir al cambio de modelo? |
| T-N12.8.1 Tabla de delta | Cada pieza tocada: agregada, modificada por la IA o por otro motivo (`AIL` §15.1, L3143; `DEMO:L183`) · no es reescribir los casos de uso | ¿Qué cambió en la aplicación para que entre el asistente? |
| T-N12.8.2 De la guía 4 a la 6 | Lo que se suma al ejemplo común: anillos, destinos, aprobación, autor desde la identidad, batería, telemetría · no repite N11 | ¿Qué le falta al asistente de la guía 4 para vivir en la aplicación? |

Los ids T-N12.5.1 y T-N12.5.4 no existen: N12 los retiró en su versión 1.1 y su contenido es de N11 (U-N11.2 y T-N11.3.3).

**Metodología** (N12 §4): con B, la historia «como inspector quiero preguntar por el estado de un tramo» (ILUSTRATIVO), una fila del mapa por intención y la batería desde los criterios de la historia (U-N5.6); con C, la spec de la capa (`KAI-Spec` §0), el mapa y la batería como criterios de la spec, «lo que no está en el mapa no se construye ni se acepta» (`CDF:L794`), la elección del escalón en `plan.md` y la batería desde la matriz criterio → prueba (U-N8.4). En los dos, primero la prueba sin modelo de la regla y después el adaptador. La semilla de N11 crece: la consulta del tramo T-12 como herramienta de lectura y el registro del bache como herramienta con aprobación, donde el código resuelve el tramo y lo muestra en el pedido (ILUSTRATIVO; `DEV:L210-L212`). Dos diseños de agencia válidos (K-N12.3): Lab-E2E lleva a la pantalla y la persona confirma (`LE14:L16`); la demo escribe con aprobación (`DEMO:L24`); el ejemplo vial registra con aprobación porque lo pide su tarea. **Guías:** ¿qué ve la persona si la respuesta está mal?; ¿qué dice el asistente cuando no sabe?; ¿qué modelo malo pasaría esta batería? (uno que sólo acierta el anillo 1, si faltan «afuera» y «no sé»; por eso «manda la cobertura de celdas», `KAI-Verif:L181`); cierre: ¿qué decisión deja de valer al cambiar de modelo? «Asistente» se dice «asistente conversacional» en su primer uso, para no confundirlo con el formulario por pasos de U-N4.4 (K-N12.6).

**Versiones** (N12 §4.0; `AIL` Anexo F, L4747-L4790, verificado el 2026-10-27). **Regla (la de K-N11.2, que rige también en la guía 4):** se fija la versión de la casa; la vigente entra sólo con una corrida que la verifique, la de la mesa de escritura de capa de IA (`DEV:L274`), tras volver a correr los ejemplos citados. Casa → nuget.org al 2026-12-08 [E1]: .NET SDK 10.0.403 (`AIL:L18`); `Microsoft.Extensions.AI` 10.11.0 → 11.0.1 (salto mayor, K-N12.4); `Microsoft.Agents.AI` 1.26.0 → 1.29.0; `ModelContextProtocol` 2.3.0 → 2.4.1; `Microsoft.Extensions.AI.Evaluation` 10.11.0 → 11.0.1; `OllamaSharp` 5.5.0 → 5.5.2; `OpenTelemetry` 1.20.1 → 1.21.0; `Microsoft.SemanticKernel` 1.81.0 → 1.83.0, sólo para migración (dueño N11). Servidor Ollama: 0.40.11, la de la casa (`AIX/11-Agente-Con-Aprobacion/README.md:L85`), con 0.40.21 como vigente candidata, la misma que la guía 4; modelo del laboratorio `qwen3.5:4b` (`AIL` §11.6).

**Documento de la guía:** el de la guía 6 en `RG/Guias/` (ENM-C C-2), con la lámina de arquitectura conversacional «como la LD-01» (`DEV:L348`; `LD01:L5-L9`) y sus ejemplos en `Ejemplos/06-Capa-IA/` (`DEV:L380`) — A CONSTRUIR.

### 5.7 Complementos de las guías

#### 5.7.1 N6 — Entorno reproducible, contenedores, Git y CI

**Propósito.** El «etc.» de F6 y el piso común de los tres focos: «el mismo repositorio, en otra computadora, da el mismo sistema», es decir, el mismo SDK y las mismas etiquetas de imagen, no la misma imagen byte a byte (N6 §1.1) [E2]. U-N6.1 a U-N6.3 van antes de N2; U-N6.4 y U-N6.5, después de N3 y N4 (`COH` §2.3). Lo que excede al proyecto (CD, SBOM, Kubernetes, GitFlow con ramas de versión) no tiene unidad.

| Unidad | Esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N6.1 Git y ramas cortas | E7, E4 · C1 | Integrar un cambio con rama de ≤ 8 h y PR aprobado, sin secretos, con licencia, autores y avisos | terminal y editor | esencial (`PC:L341`) | DoD 4 | EJ-N6.1–6.3 |
| U-N6.2 Contenedores, imágenes, volúmenes | E4, E1 · C3 | PostGIS en contenedor con volumen; borrarlo y recrearlo sin perder datos | U-N6.1 | esencial | DoD 3 | EJ-N6.4–6.6 |
| U-N6.3 Entorno fijado | E4 | Declarar SDK, etiquetas y fin de línea; un clon ajeno compila igual | U-N6.1, U-N6.2 | esencial `global.json`, etiquetas, `.gitattributes`; opcional `.editorconfig`, devcontainer y digest | DoD 4 en otra máquina | EJ-N6.7, 6.8, 6.16, 6.17 |
| U-N6.4 Imagen de la aplicación | E1, E2, E4 | Dockerfile multi-stage de la API o del panel | U-N6.3; N1, N3, N4 | esencial | DoD 4; prueba de humo A CONSTRUIR | EJ-N6.9, 6.10 |
| U-N6.5 El sistema desde cero con Compose | E4 | Clonar en otra computadora y levantar PostGIS, API y panel en orden con la guía de instalación | U-N6.2, U-N6.4; N2 | esencial; restauración y respaldo probado complementarios | cláusula `PA:L205`; DoD 4 | EJ-N6.11, 6.12 |
| U-N6.6 Integración continua | E7 · C1 | Leer y modificar un workflow que compila y prueba en cada PR | U-N6.1, U-N6.5; N5 | opcional condicionado («CI si se provee») | PR en rojo antes del merge | EJ-N6.2, 6.13–6.15 |
| **H-2 Manual técnico** (ficha de hueco; no cuenta como unidad) | E4 | Entregable de la T9: A CONSTRUIR | U-N6.5, junto a la guía de instalación (T-N6.5.4) | esencial (`PC:L345`; `PA:L392`) | A CONSTRUIR | A CONSTRUIR, en I5 |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N6.1.1 Repositorio, commit, historia | Registro de cambios con autor · no es un respaldo | ¿Cómo trabajan tres personas sobre el mismo código, sabiendo quién cambió qué? |
| T-N6.1.2 GitHub flow | Rama ≤ 8 h y ≤ 7 días, PR revisado · no es GitFlow | ¿Cómo entra mi cambio a la línea común sin romperla y con otro que lo mire? |
| T-N6.1.3 Secretos y `.gitignore` | Fuera aun con repo privado · no es un archivo de configuración versionado con la clave «de prueba» (N6 §3.2, fila 3) | ¿Dónde va la contraseña de la base si el repositorio no puede tenerla? |
| T-N6.1.4 Licencia, autoría, avisos | Licencia OSI y avisos de terceros | ¿Cómo sabe quien recibe el sistema de quién es cada parte y bajo qué licencia? |
| T-N6.2.1 Contenedor frente a VM | Proceso aislado; imágenes inmutables · no es una VM | ¿Cómo hago que la base corra igual en dos equipos sin instalarla? |
| T-N6.2.2 Imagen de PostGIS | Basada en la oficial de postgres; versión: SIN VERIFICAR | ¿De dónde saco un PostgreSQL que ya trae PostGIS? |
| T-N6.2.3 Volumen y bind mount | El volumen sobrevive al contenedor · no es la capa escribible del contenedor, que se pierde con él (N6 §3.2, fila 5) | ¿Qué pasa con los datos cuando borro el contenedor y lo recreo? |
| T-N6.2.4 El motor | Docker Engine y Compose, Apache 2.0; Docker Desktop no en el organismo; Windows: L-3 | ¿Qué programa ejecuta los contenedores y con qué licencia? |
| T-N6.3.1 Capas del entorno | Seis capas; bastan las 1 a 4 | ¿Qué partes del entorno tienen que coincidir para que el código dé lo mismo? |
| T-N6.3.2 `global.json`, `.gitattributes` | «mismo SDK» · no es «misma imagen» | ¿Cómo sé que los tres compilamos con el mismo SDK? |
| T-N6.3.3 Devcontainer (opcional) | Definido por `devcontainer.json` · no lo resuelve todo | ¿Puedo tener las herramientas dentro de un contenedor que define el repo? |
| T-N6.3.4 Etiqueta y digest (opcional) | El digest no se mueve | ¿Una etiqueta con versión garantiza que la imagen no cambió? |
| T-N6.4.1 Dockerfile multi-stage | SDK para compilar, runtime para correr · no es copiar `bin` | ¿Cómo empaqueto la API para que corra donde no hay SDK? |
| T-N6.4.2 Configuración por variables | Contraejemplo: clave en claro en `compose.yaml` | ¿Cómo le llega a la API la cadena de conexión en un contenedor? |
| T-N6.5.1 `compose.yaml` | Base, API y panel juntos · no es Kubernetes | ¿Cómo levanto base, API y panel con un solo comando en otra computadora? |
| T-N6.5.2 Arranque ordenado | `service_healthy` · no es `depends_on` solo | ¿Cómo evito que la API arranque antes de que la base acepte conexiones? |
| T-N6.5.3 Respaldo y restauración | Procedimiento de N2 (S-10) | ¿Cómo sé que un respaldo sirve antes de necesitarlo? |
| T-N6.5.4 Guía de instalación | Tarea 9 · no es la guía de usuario | ¿Qué necesita leer alguien del organismo para instalar sin los practicantes? |
| T-N6.6.1 Qué es CI | Integración verificada por construcción automatizada · no es CD | ¿Quién comprueba cada cambio sin depender de que alguien corra las pruebas? |
| T-N6.6.2 Anatomía de un workflow | GitHub Actions es supuesto de la comisión: el Plan no nombra plataforma | ¿Dónde está escrito qué corre la CI y cuándo? |

**Metodología** (N6 §4): B y C iguales salvo en U-N6.1 (historia → rama y PR; en C se versionan spec, plan y tareas) y U-N6.3 (el asistente corre en el entorno fijado, `COH` §7, P-10). Ensayo de E4 entre pares. **Guías:** ¿qué archivo no debería estar en el repositorio?; ¿cómo sé que la base está lista y no sólo corriendo?; cierre: la prueba exploratoria vive en una rama sin integrar. H-2 se asigna a N6 (§9), con ficha de hueco en la tabla de unidades; su revisor técnico es V-OPS (§3.3).

**Documento de detalle:** `ARTIFACTs/Temas/06-Entorno-Contenedores-Git-CICD.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 (guía dueña: complemento), §5 («Nivel» se lee «Marca PPS») y §7 (orden y destino) (`ENM-C` §6).

#### 5.7.2 N9 — Mapas y GIS

**Propósito.** La geometría del tramo: se guarda en PostGIS, se edita en QGIS, se muestra en Leaflet y se intercambia en KML o KMZ; el mapa va «aislado en un componente» (N9 §1.1) [E2]. Voz ad hoc V-GIS (`003` §3). No hay ningún ejemplo existente: todo es A CONSTRUIR (`006` §3).

| Unidad | Esc. | Objetivo | Prerreq. | Marca PPS | Evaluación | Ejemplos |
| --- | --- | --- | --- | --- | --- | --- |
| U-N9.1 Mapas, APIs de mapas y GIS | E1, E3 | Clasificar Leaflet, OSM, QGIS, PostGIS y el visor de SigmaVial como servicio de mapas o GIS | glosario de dominio | esencial (relevamiento con geometría) | DoD 1 | EJ-N9.1 |
| U-N9.2 Geometría, progresiva, SRC, KML/KMZ | E1, E2, E3 | Describir la geometría, declarar el SRC y explicar por qué el largo va en referencia métrica | U-N9.1 | esencial; T-N9.2.5 complementario (importación opcional) | ficha del tramo sintético | EJ-N9.2, 9.3, 9.10 |
| U-N9.3 PostGIS y QGIS por los datos | E3 | Conectar QGIS con cuentas de técnico y consulta, editar y comprobar autor y capa sin bajas | U-N9.2; para la práctica, además, T-N2.2.2, 2.2.3 y U-N6.2 | esencial T-N9.3.1, 3.2, 3.5 en su parte conceptual (T3); práctica complementaria | pruebas 4, 5, 6, 9, 11 del Anexo B | EJ-N9.4, 9.5 |
| U-N9.4 Leaflet con OSM en el panel | E1, E2 | Mostrar la capa publicada, ocultar un tipo y explicar el componente reemplazable | para la construcción: T-N9.3.3; U-N3.1; U-N4.6; U-N1.3 | esencial T-N9.4.1, 4.3, 4.5 en su parte conceptual (T3); construcción complementaria | pruebas 7 y 3 del Anexo B | EJ-N9.6, 9.7 |
| U-N9.5 Mapa en el campo y proximidad | E5, E6 | Por qué el mapa sin señal necesita teselas propias; aviso y agrupamiento por radio | U-N9.2, U-N9.4; U-N4.8 | opcional | informe Leaflet frente a Mapsui | EJ-N9.8, 9.9 |

| Tema | Contenido: qué es · qué no es | Pregunta identificadora |
| --- | --- | --- |
| T-N9.1.1 API de mapas | Funciones geográficas sin infraestructura cartográfica · no es GIS | ¿Qué uso para dibujar los tramos sobre un fondo de calles en el navegador? |
| T-N9.1.2 GIS / SIG | Administrar y analizar información espacial · no es el visualizador | ¿Con qué cruzo la red con las escuelas de un departamento? |
| T-N9.1.3 Piezas en el esquema de capas | Leaflet, API .NET, PostGIS, QGIS | ¿Qué pieza del proyecto cubre cada capa del esquema? |
| T-N9.2.1 Geometría y tipo por capa | Un tipo de geometría por capa · no es la progresiva | ¿Qué cambia en la base si se suma un tipo de elemento? |
| T-N9.2.2 Progresiva frente a geometría | Dato de negocio frente a dato cartográfico; la regla va al diccionario | ¿Cuál manda si la progresiva y el dibujo no coinciden? |
| T-N9.2.3 SRC | Uno solo; el del proyecto es «(dato a completar)»: parámetro ILUSTRATIVO (`COH` §7, P-11) | ¿Por qué el largo de mi tramo dio 0,02? (cifra ILUSTRATIVA) |
| T-N9.2.4 KML y KMZ | Estándar OGC sobre WGS84; el SAER exporta KMZ · no es GeoJSON | ¿En qué archivo llega la red del sistema viejo? |
| T-N9.2.5 Leer el KMZ desde código | Prueba exploratoria en rama que no se integra | ¿Cuánto costaría que el sistema lea el KMZ en vez de pegar la línea en QGIS? |
| T-N9.3.1 Integración por datos | Conexión directa a PostGIS · no es un plugin | ¿Cómo hace QGIS para ver los tramos sin que nadie programe nada? |
| T-N9.3.2 Cuentas y permisos | Técnico edita geometría; la app no. En T3 se lee sólo lo que pide la sección C del estudio; el diseño de las cuentas es de T-N2.2.2, dueña | sin pregunta propia: cita la de T-N2.2.2 y la aplica a QGIS |
| T-N9.3.3 Capa publicada | Sin bajas, con claves de cruce · no es la tabla con bajas | ¿Qué abre quien sólo consulta, para ver lo mismo que el mapa? |
| T-N9.3.4 Reglas espaciales en la base | Fuera de la provincia, tramo incompleto; funciones de PostGIS: A CONSTRUIR | ¿Quién frena una geometría fuera de la provincia si QGIS escribe directo? |
| T-N9.3.5 Google Earth → KMZ → QGIS | Sección C del estudio de factibilidad · no es importar al sistema | ¿Cómo llega hoy a QGIS una línea dibujada en Google Earth? |
| T-N9.4.1 Leaflet y fondo OSM | Control de capas de serie · no es un GIS | ¿Qué pone el fondo de calles y qué pone el sistema? |
| T-N9.4.2 Capa GeoJSON y control de tipos | Opciones `filter` y `style`; Leaflet 1.9.4 (K-I.5) | ¿Cómo oculto los bacheos sin pedir otra vez los datos? |
| T-N9.4.3 Mapa como componente aislado | La regla de dependencia de N1 en la interfaz | ¿Qué toco si mañana se cambia Leaflet por MapLibre? |
| T-N9.4.4 Coloreo por un dato | Etapa 2 | ¿Puedo pintar los tramos según su estado en la etapa base? (opcional) |
| T-N9.4.5 Leaflet frente a MapLibre | Sección A del estudio · no es el componente aislado | ¿En qué caso convendría cambiar Leaflet por MapLibre GL JS? |
| T-N9.4.6 Condiciones de uso del fondo | Atribución visible y política de teselas | ¿Qué tengo que mostrar para usar el fondo de OpenStreetMap? |
| T-N9.4.7 De la capa en C# a la librería | Por la interop de N4 | ¿Cómo llega la capa que entrega la API a la librería del navegador? |
| T-N9.5.1 Teselas sin conexión | Política de OSM citada por la idea; la página no la abrió la comisión | ¿Por qué el mapa de la oficina no anda en el camino sin señal? |
| T-N9.5.2 Mapsui y el descarte de ArcGIS | MIT, sin conexión | ¿Con qué biblioteca .NET muestro el mapa en el teléfono sin atarme a un proveedor? |
| T-N9.5.3 Proximidad | 300 m y 50 m: supuestos a calibrar, no normas | ¿Qué dos observaciones son el mismo bache? |

**Metodología** (N9 §4): las pruebas del Anexo B como criterios de aceptación (B) o como criterios de la spec (C); lectura de `MAP` con el dominio reemplazado (K13). **Guías:** ¿qué SRC usa el organismo y quién lo confirma?; ¿por qué una baja no aparece en el mapa?; cierre: ¿cuándo no vale la pena aislar? **Criterio:** una geometría sin SRC o un largo sin unidad no pasan la revisión.

**Documento de detalle:** `ARTIFACTs/Temas/09-Mapas-Y-GIS.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 (guía dueña: complemento), §5 («Nivel» se lee «Marca PPS») y §7 (orden y destino) (`ENM-C` §6).

### 5.8 Transversal · N10 — Método didáctico, forma y producción

N10 fija cómo se enseña y cómo se produce; no tiene unidades (N10 §1; `005` §3) [E2]. No es guía: es el método, y sus lectores son los autores (§4.1.1). Su contenido está en §3.1, §3.3 y §8. Eleva K18: rutas rotas en el pedido, el Profile e `INPUTs/`; el temario cita la ruta real (N10 §9).

**Reglas de N10 que rigen con las guías** (`ENM-C` C-12). Sobre el texto de N10 rigen estas nueve; siguen igual la plantilla de siete secciones, las tres condiciones de la pregunta identificadora, las cuatro marcas de evidencia y G1 a G5 con su prueba R2:

| # | Regla en N10 | Ancla | Rige | Origen |
| --- | --- | --- | --- | --- |
| R-N10.1 | «Cada tema es un documento con frontmatter YAML» | `N10:L160`, L199–L201 | Documento y frontmatter por guía; el tema es sección con id y línea de datos (§3.1) | `DEV:L397`, L406 |
| R-N10.2 | «Mermaid en lugar de imágenes, salvo que no haya alternativa» | `N10:L174` | Láminas como excepción, con fuente editable (§3.1) | `DEV:L417` |
| R-N10.3 | El mapa-simple «se cita como fuente y no se reproduce» | `N10:L105` | Copia PNG en `RG/02-Mapa-Conceptual/`; el original no se toca | `DEV:L313`, L453 |
| R-N10.4 | Nivel del tema | `N10:L203-L213` | Marca PPS, mismos criterios (§3.1) | `DEV:L81-L83`, decisión; `DEV:L87`, [MC] adoptada |
| R-N10.5 | «un documento por tema» en lo que se produce | `N10:L306` | Las piezas del árbol (§8) | `DEV:L397` |
| R-N10.6 | Temas «en el orden de estudio del mapa: N7 → N1 → …» | `N10:L313` | Orden de las guías (§4.3.1, §3.3) | `DEV:L449` |
| R-N10.7 | La unidad de revisión es el tema | `N10:L298-L300` | Mesas por capítulo; G1 a G4 por tema; G5 por guía (§3.3) | `DEV:L266` |
| R-N10.8 | Roles de F14 | `N10:L244-L257` | Más V-AGT, V-CAI y V-NOV (§3.3) | `011` §6; `DEV:L284` |
| R-N10.9 | El anexo del tema trae la plantilla comentada | `N10:L170` | La plantilla es archivo de su guía; la sección 7 la comenta y trae la lista | `DEV:L416`, [MC] adoptada |

**Documento de detalle:** `ARTIFACTs/Temas/10-Metodo-Preguntas-Forma-Y-Produccion.md` — producido (folio 009); anterior a la 2.0: desactualizadas §1 (lugar en el temario), §3.1 (tabla del mapa: «no se reproduce»), §3.2 (plantilla, mermaid), §3.5 (frontmatter), §3.7 (producción), §5.1 (nivel), §7.1 y §7.2 (qué se produce, orden), por R-N10.1 a R-N10.9 (`ENM-C` §6). Su marco y su plantilla son insumo de la etapa 0 de §3.3.

## 6. Catálogo consolidado de ejemplos

**Dónde viven** (`DEV:L596`, decisión; `DEV:L419-L433`, [MC] adaptada; `ENM-C` C-5). Los puntuales, en `RG/Ejemplos/<nn>-<guía>/EJ-…/`, uno por carpeta, con `README.md`, `src/`, `tests/` y `SALIDA.md` (salida capturada y SDK); la integración y las PdC, en `RG/Integracion/`. `Ejemplos/Ejemplos.sln` abre todos los puntuales, con carpetas de solución iguales a las del disco y proyectos nombrados con el id del ejemplo. Los ejemplos sin código (una historia de N7, un proyecto QGIS, los de Python de la guía 4) entran como archivos de la solución. Las pruebas que piden base o navegador llevan categoría. La integración tiene una solución por aplicación: ID-1 e ID-2C (§7). Un `global.json` y un `Directory.Packages.props` fijan SDK y paquetes (§3.1, «Versiones»). Teoría y ejemplo se enlazan por id: la línea de datos del tema y el catálogo `Ejemplos/README.md`. Los existentes se citan con ruta y revisión, sin copiarlos; `capturas/` y `Conceptos-DI/` también se citan, porque están en origin/main de Lab-Documentos, repo público [E1 en `ENM-C` C-5]. Que Visual Studio no acepte dos proyectos con el mismo nombre (`DEV:L429`) queda SIN VERIFICAR. Rutas largas: MAX_PATH «is defined as 260 characters» (https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation, 2026-12-08).

**Un solo id por ejemplo** (folio 012 §4, puntos 1 y 4). Los ejemplos de Lab-Documentos que usan N11 y N12 (`AIX/08`, `11`, `12`, `13` y `14`) tienen un solo id, el de N12: EJ-N12.8 y EJ-N12.11 a EJ-N12.14. El tema dueño de lo que demuestran (agencia, herramienta, orquestación, MCP) es de N11 (`DEV:L164`, [MC] adoptada), y la guía 6 los aplica. Por eso los ids EJ-N11.3 a EJ-N11.7 quedan retirados y no se reusan. Los A CONSTRUIR de N11 son, por marco (`N11` §5): EJ-N11.9 `00-Comun/`; EJ-N11.10 LangChain; EJ-N11.11 Agents SDK; EJ-N11.12 MAF, con SK al lado; EJ-N11.13 BMAD; EJ-N11.14 Agent OS; EJ-N11.15 Agent Skills; EJ-N11.16 `Comparacion.md`. EJ-N12.19, que sólo está en origin/main de Lab-E2E, se marca Er con su commit, `LE@1f02f40`, como los demás Er.

**Cuenta.** 168 ejemplos `EJ-…`: 64 existentes (E), 19 existentes sin salida registrada (E\*), 4 sólo en el remoto (Er), 1 externos (Ext) y 80 A CONSTRUIR [E1: recuento sobre `NI` §3.2 para N1 a N9, que da unidad e incremento de cada uno, y sobre el §5 de N11, N12 y las enmiendas; la descripción está en el §5 de cada núcleo]. Siglas de §0. De los existentes, **83 tienen ruta local** y **5 no**: los Er (sólo en el commit remoto `1f02f40` de `LE`) y los Ext (URL). Las rutas de EJ-N3.7, EJ-N4.18 y EJ-N6.9 se comprobaron con `ls` el 2026-12-06 [E1]; la de EJ-N3.7 se corrigió (`JWT/RestApiJwt.Auth` no existe; existe `JWT/src/RestApiJwt.Auth/`).

**Existentes, con su ruta** (de N1 §5 a N8 §5, y las enmiendas) [E2]:

| Núcleo | Ejemplos |
| --- | --- |
| N1 | 1.1, 1.4–1.6, 1.9 E `LAB/capturas/` (L02–L04, L09–L12, L23, L24); 1.19 E `LAB/capturas/` (L06, L07) (`ENM-A` §3.3); 1.2 E\* `LAB/Conceptos-DI/`; 1.3 E `LAB/MyProject/…/Program.cs`; 1.7 E\* `MU/Application/DependencyInjection.cs`; 1.8 Er `LE@1f02f40`, **contraste** («qué no es» de K2); 1.10 Ext https://github.com/dotnet-architecture/eShopOnWeb, **archivado, .NET 8: sólo lectura conceptual; no se copia** (K3; N1 §5) |
| N2 | 2.1, 2.2 E `ARQ` §5.3–§5.5 y capturas L16–L18; 2.3 E `LAB/Variantes/Pedidos/`; 2.4 E `MU/Infrastructure/Persistence/DatabaseInitializer.cs` (contraste); 2.5 E `…/Patrones-de-Acceso-a-Datos.md:L162`; 2.6 E\* `…/Pruebas-de-API.md:L263` |
| N3 | 3.1, 3.10 E `JWT/src/RestApiJwt.Api/Controllers/ProductsController.cs` y `JWT/capturas/`; 3.4 E `JWT/capturas/13-openapi-scalar.txt` (su esquema Bearer: sin fuente hasta K-N1.a); 3.7 E `JWT/src/RestApiJwt.Auth/` y `JWT/capturas/` (**nivel: sin fuente hasta K-N1.a**); 3.2 E\* `LE/src/MovilidadUrbana.ApiWeb/`; 3.5 E\* `…ApiWeb.Tests/DocumentationTests.cs`; 3.8 E\* `LE/src/WebBlazor.Login/` (malo); 3.13 E `REST` §4.6, §11.3 |
| N4 (E\*) | 4.1 `LE/src/WebBlazor.HolaMundo/`; 4.2–4.7 `MU/Components/` y `MU/wwwroot/css/`; 4.8 `LE/src/WebBlazor.Login/`; 4.9 `DOC-UX:L197-L232`; 4.15 `LE/src/MovilidadUrbana.MAUI/Pages/`; 4.16 `LD/Concepts/Framework-Concept/Demo/`; 4.18 `LD/Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor` |
| N5 | 5.1, 5.2, 5.3, 5.5 E `LE/tests/` (unitarias, `ApiWebApplicationFactory` sobre SQLite, E2E, MAUI); 5.4, 5.14 Er `LE@1f02f40`; 5.6 E `TPL`, `TCS` |
| N6 | 6.1 E `GHF`; 6.2 E `PV/.github/workflows/verificar.yml`; 6.4, 6.5, 6.7, 6.16, 6.17 E `N5X/`; 6.8 E `LE/.devcontainer/` (contraejemplo); 6.9 E\* `LD/Guides/Media-File/Tus-Service/Demos/Dockerfile`; 6.13 E `LE/.github/workflows/ci.yml`; 6.14 E `LD/Guides/GitFlow/…/ci.yml` |
| N7 | 7.1 E `CT/INPUTs/mapa-simple.bmp` (lo cita U-N8.0, T-N8.0.2; `ENM-B` §3.3); 7.2 E `EG`; 7.3 E `CE1`; 7.4 E `JG:L240-L252`; 7.5 E `IDEA:L220-L283`; 7.11 E `SGD/2020-Scrum-Guide-US.pdf` (coincidencia con la Scrum Guide: SIN VERIFICAR) |
| N8 | 8.1, 8.2 E `DOC-SDD:L125-L229`, `L408-L478`; 8.3 E `TEM07:L189-L205`; 8.4 E `LD/…/MovilidadUrbana-Mini-Demo/` (contraejemplo); 8.15 E (texto) `LD/Guides/IA/SDD-Guide/Metodologia-Prompting-SDD-Guide.md:L647-L656`, cadena SDD de la casa de la visión al plan de sprint, de otro proyecto: se cita el patrón (`ENM-B` §3.10) |
| N9 | ninguno |
| N11 | 11.1 E (texto) `CG-GEN:L461-L476`, agente definido `verificador-evidencia`; 11.2 E (texto) `CG-MET:L99-L114`, skill `guia-de-estudio`; 11.8 E `KB-SKILL`, «un skill con el formato de Agent Skills» (`IA/IA.Knowledge.Base/README.md:L178`). Las cinco carpetas de `AIX/` que usa la guía 4 llevan el id de N12 (fila siguiente) |
| N12 | 12.1 a 12.17 E `AIX/<nn>-…/`, el número es el de su carpeta: 12.1 `01-Chat-Y-Streaming`, 12.2 `02-Cambio-De-Adaptador`, 12.3 `03-Salida-Estructurada`, 12.4 `04-Normalizacion-Contra-Catalogo`, 12.5 `05-Contexto-Completo-Con-Prefijo`, 12.6 `06-Embeddings-Y-Busqueda-Semantica`, 12.7 `07-RAG-Con-Citas`, 12.9 `09-Caso-De-Uso-Como-Herramienta`, 12.10 `10-Workflow-Y-Contraejemplo`, 12.15 `15-Pruebas-Y-Evaluacion`, 12.16 `16-Inyeccion-Indirecta`, 12.17 `17-Observabilidad-Y-Pipeline`; y los cinco que usa la guía 4, con su tema dueño en N11: 12.8 `08-Primera-Herramienta-Solo-Lectura` (T-N11.1.2), 12.11 `11-Agente-Con-Aprobacion` (T-N11.2.1, T-N11.3.2), 12.12 `12-Uno-O-Varios-Agentes` (T-N11.2.3), 12.13 `13-Servidor-Y-Cliente-MCP` (T-N11.3.3), 12.14 `14-Anotaciones-SK-vs-MEAI` (T-N11.4.3; sólo para quien migra). Corren con `--fake` (`AIX/README.md:L37`); usan Movilidad Urbana, no el caso vial (K-N12.2). 12.18 E `GIA/Demos/MovilidadUrbana.Asistente/` (integración demostrativa). 12.19 **Er** `LE@1f02f40`: `src/MovilidadUrbana.Web/Application/Asistente/` y `tests/MovilidadUrbana.Asistente.Bateria/`, documentados en `LE14` y `LE15`; ausente en el clon local |

**A CONSTRUIR** (80): EJ-N1.11 a 1.18; EJ-N2.7 a 2.13 y 2.I; EJ-N3.3, 3.6, 3.9, 3.11, 3.12 (ILUSTRATIVO, opcional), 3.14, 3.15; EJ-N4.10 a 4.14 y 4.17; EJ-N5.7 a 5.13; EJ-N6.3, 6.6, 6.10 a 6.12, 6.15; EJ-N7.6 a 7.10; EJ-N8.5 a 8.12; EJ-N9.1 a 9.10 y 9.I; EJ-N11.9 a 11.16, en `Ejemplos/04-Agentes/` (`00-Comun/` y los seis marcos, más `Comparacion.md`); EJ-N12.20 a 12.24 y EJ-N12.I, en `Ejemplos/06-Capa-IA/`. EJ-N8.13 y EJ-N8.14 no se usan (`ENM-B`, control de cambios). Los Er se citan desde el commit remoto que da el núcleo (K17; `NI` §7).

## 7. Caso de estudio

**El caso** (`NI` §1) [E2]. Un organismo vial «tiene que conocer el estado de sus caminos y puentes para planificar su mantenimiento» (`IDEA:L21-L22`). El alcance es el compromiso de 60 h, partido en «tres incrementos (1.º sin datos espaciales = compromiso; 2.º y 3.º = Bloques 1 y 2)» (`PC:L340`). Quedan afuera del compromiso, o en `X`, la captura sin conexión, tus, revisión, IA y datos reales (`NI` §1.3). Columna conducida: **E1 → E2**. **La PoC** `Relevamiento-Tramos-Viales-V1` es el «vehículo» de la cadena de razonamiento del novato (`DEV:L117-L119`) [E2]; en las guías se llama «el caso de estudio» y se cita `IDEA`. Su base la registra como «RelevamientoVial (V1, ejemplo integrador)» (`LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales.Documentacion/ia-db/README.md:L28`) [E2]: es el mismo objeto (`ENM-C` C-9).

**La IA en el caso** (`ENM-C` C-9; `N12` §7, K-N12.1). La IA sigue fuera del compromiso de ID-1, pero no del temario: es el hilo de las guías 4 y 6 (el asistente de inspección), sobre la aplicación de la guía 1 y fuera de I0–I7, con datos inventados marcados ILUSTRATIVO (`DEV:L75`). Contenido e ids, de N11 y N12.

**Árbol** (`NI` §3.1; `ENM-C` C-9). El caso ordena los ejemplos de los núcleos (168) en puntuales, integraciones parciales y tres integraciones demostrativas (PROPUESTA DEL DISEÑADOR), y suma una integración propia, ID-2C, la línea C completa (A CONSTRUIR):

```mermaid
flowchart LR
  P[Puntuales por unidad] --> I[Integración parcial · EJ-N7.6, EJ-N2.I, EJ-N3.9/3.11/3.15, EJ-N4.10–4.14, EJ-N5.8, EJ-N6.11, EJ-N9.I]
  I --> D1[ID-1 Compromiso desde cero · E1→E2→E4]
  D1 --> D2B[ID-2, línea B · I0 + etiquetas de ID-1]
  D2C[ID-2C, línea C con SDD · E7→E1→E2→E4 · A CONSTRUIR] --> CMP[Comparacion.md · EJ-N8.10 · porción E1]
  D2B --> CMP
  D1 --> D3[ID-3 Tramo en el mapa · E1→E3]
```

**Incrementos** (`NI` §4.2; rótulos de NI) [E2]. I0 a I7 son etapas del caso, con lo que demuestra cada uno y sus unidades. Sus hitos en horas del corte T-22 son de la ruta de la PPS (§4.3.3). ID-1 lleva una etiqueta de git por incremento, de I1 a I5, y cada capítulo enlaza el estado del código en su punto, sin copias (`DEV:L425`, [MC] adoptada).

| Inc. | Qué demuestra | Unidades (`NI` §4.2, corregidas por la resolución D1) |
| --- | --- | --- |
| I0 | Del problema a la lista, sin código (E7) | U-N1.0 (C#) y U-N6.1, desde el inicio; U-N7.1 a U-N7.5, U-N7.7 y lo esencial de U-N7.6; U-N9.1, U-N9.2; U-N1.1 a U-N1.4 en lo conceptual y U-N1.7 en su parte de ADR (T-N1.7.1, T-N1.7.2); U-N2.1 |
| I1 | Esqueleto de punta a punta, sin geometría; prueba de dirección de dependencias en verde | U-N1.1, U-N1.3, U-N1.5 (entidad de ejemplo), U-N1.6; T-N1.7.3 (ficha de paquete, versiones fijadas); U-N5.1, U-N5.2 (entidad de ejemplo); U-N6.2, U-N6.3; U-N4.1 (entidad de ejemplo); U-N3.1 (entidad de ejemplo) → U-N3.3 (ingreso del panel, después de U-N4.1); U-N3.5 en su parte esencial (cadena de conexión) |
| I2 | Porción A: tramo con superficie (E1) | U-N1.4, U-N1.5 (tramo); U-N2.1 a U-N2.3; U-N3.1 (tramo), U-N3.2; U-N5.2 (tramo), U-N5.3 en su parte de alta en proceso (201 y 400), sin la matriz de niveles; U-N4.1 (tramo) a U-N4.3 |
| I3 | Porción B: bacheo con catálogo (E2) | U-N2.1, U-N2.4; U-N4.3; U-N7.3 |
| I4 | Porción C: niveles 1 y 2, autor sin suplantación | U-N3.3 (401 frente a 403) → U-N3.4 → U-N3.6; U-N2.5; U-N4.5; U-N5.3 (matriz nivel × operación, 200 y 403); U-N6.4 → U-N6.5 → U-N5.4 |
| I5 | Cierre desde cero (E4) | U-N6.5 (desde cero, en otra computadora, `PA:L205`); U-N5.6; U-N4.7 → U-N5.7; U-N2.2 a U-N2.4 vía EJ-N2.I; fichas H-1 y H-2, A CONSTRUIR |
| IC | Ruta C sobre E1 (porción de ID-2C) | U-N11.1 a U-N11.3 (guía 4); después, U-N8.0 a U-N8.4 (`ENM-B` §3.9; §4.3.3, ruta C) |
| I6 | Bloque 1: geometría, mapa, QGIS con autor | U-N2.2 (geometría), U-N2.5 (baja lógica), U-N2.6; U-N9.3, U-N9.4; U-N4.4, U-N4.6; U-N5.4; U-N6.5 (restauración); orden: U-N9.3 → U-N4.6 → U-N9.4 |
| I7 | Bloque 2: tramo incompleto, KMZ en QGIS | U-N9.2 (T-N9.2.4, T-N9.2.5); U-N5.4 |
| X | E5, E6, E2E, biblioteca Razor, digest, CI condicionada | opcionales (`COH` §7, P-4) |

El terminado de cada incremento está en `NI` §4.2. **U-N3.3, resuelta (deuda D1, folio 008).** El ingreso va en el esqueleto: «en el esqueleto, ingreso, separación de cuentas y primer registro de fecha y autor» (`PC:L277`), línea en la que N3 §4 ancla el nivel de U-N3.3 [E2]. Y el terminado de I1 dice «El panel consume la API por loopback» (`NI` §4.2, I1) [E2], lo que pide U-N3.1 en I1. Por eso I1 suma U-N3.1 sobre la entidad de ejemplo, antes de U-N3.3, y U-N4.1 va antes de U-N3.3, que configura el ingreso del panel (§5.1.4). En I4, U-N3.3 se completa con el 403, que llega con U-N3.4. §4.3 se alinea en T5. La decisión descansa en esas dos anclas, no en la suma de puntos del análisis (`CT/OUTPUTs/Bitacoras/Integracion/Resolucion-Deuda-D1.analisis.md` §2, corregido por la refutación, H-D1.2, H-D1.7 y H-D1.10).

**Las demás unidades que apuntaban a un incremento posterior** se corrigieron con el mismo criterio: U-N1.0 entra en I0, desde el inicio; U-N1.7 se parte (el ADR en I0; T-N1.7.3, en I1, después de U-N1.6); U-N5.3 se parte (en I2, el alta en proceso con 201 y 400, que pide U-N3.1; en I4, la matriz nivel × operación con 200 y 403, que pide U-N3.4; `COH:L111`, «Endpoints y autorización»); U-N6.4 y U-N6.5 pasan de I5 a I4, antes de U-N5.4, e I5 conserva U-N6.5 para el cierre desde cero; en I6 se declara el orden U-N9.3 → U-N4.6 → U-N9.4. Las unidades que se repiten en I1 e I2 llevan rótulo: entidad de ejemplo (`PC:L341`) y tramo (`PC:L386`).

**Queda abierto, sin decidir:**
- el terminado de I1 pide los puntos 2, 4 y 5 de la definición de terminado (`NI` §4.2, I1). El 4 incluye que «el sistema levanta desde cero» y el 5, «fecha y autor en toda escritura» (`PA:L239`), y sus unidades (U-N6.5; U-N2.5 y U-N3.6) están en I4. Es terminado sin unidad, no prerrequisito hacia adelante;
- I2 lleva U-N4.1 a U-N4.3, que son pantalla, como `NI` §4.2, pero el hito dice «39 h: A integra el tramo en modelo y base, sin pantalla» (`PC:L386`). La resolución de la deuda D1 no lo cubre.

**Dueño de los dos puntos (deuda D8, folio 008).** Los resuelve el coordinador (V-COO) en la etapa 4 de §3.3, antes de integrar I1 e I2, con ancla en el Plan: el esqueleto lleva el «primer registro de fecha y autor» (`PC:L277`) y el hito de 39 h dice «sin pantalla» (`PC:L386`). Hasta entonces, §7 queda como está y la diferencia sigue declarada.

**La integración en las dos líneas** (`DEV:L569`, decisión: un «ejemplo de itnegración general para las dos lineas»; `DEV:L138`, [MC] adaptada por la lectura que menos agrega, `KB-MESA:L257`; `ENM-C` C-9). El caso se recorre **completo dos veces**, del problema al código Clean del compromiso:
- **Línea B, tradicional (hilo de la guía 3):** I0 por el método de N7 (historias, backlog, plan de pruebas) y, desde I1, el código de ID-1. `Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/` guarda los artefactos del método y enlaza las etiquetas de git de ID-1, sin copiar código. Adaptación declarada: el árbol que aprobó quien pidió ponía el código en esa carpeta (`DEV:L386`, L596); se enlaza por `DEV:L425`, [MC] adaptada (pregunta PA-1, §10).
- **Línea C, con SDD (hilo de la guía 5): ID-2C, A CONSTRUIR.** Aplicación propia en `C-Con-SDD/`, con el alcance del compromiso (E7 → E1 → E2 → E4) y los incrementos I0 a I5, con una etiqueta por incremento. El nivel de producto es el de B (EJ-N7.6); cada historia baja por el ciclo SDD (constitución, spec, Clarify, plan, tareas, código asistido, verificación), con la memoria, las skills y los subagentes de la guía 4. Se construye en la etapa 4 (§3.3); su costo sale del piloto. **Marca PPS:** la línea B, la de sus unidades; ID-2C, «sin fuente en el Plan» (IC).
- **Comparación:** `Comparacion.md` (EJ-N8.10) compara paso a paso con el mapa en dos niveles. La medida sigue sobre la porción E1, como sigue.

**La misma porción con B y con C** (`NI` §5). Se compara **E1** (K-NI.1); E2 entra como cambio por la spec. Sólo cambia el método: esqueleto, entorno, intención, contrato, terminado y datos quedan fijos (`NI` §5.2). El criterio de cambiar un solo eje lo toma `NI` por analogía del filtro de peritaje de `KB-MESA:L290`, escrito para contradicciones entre observadores; que sirva para comparar dos métodos didácticos es [C] y lo pone a prueba el piloto (§10.1). La tabla diferencial (EJ-N8.10) compara artefactos, tiempos declarados y defectos, y declara el orden de las corridas, porque medir sólo tiempo favorecería a la segunda [C, `NI` §5.3].

**Pruebas de concepto** (`NI` §6): PdC-1 desde cero, PdC-2 el panel pasa por la API, PdC-3 autor sin suplantación, PdC-4 dirección de dependencias, PdC-5 tramo en el mapa, PdC-6 dos métodos, PdC-7 CI condicionada, PdC-8 captura sin conexión. Ninguna se presenta como ejecutada. Detalle: `CT/OUTPUTs/Bitacoras/NI-Caso-De-Estudio.md`.

## 8. Plan de la construcción (Q7)

Resumen. **El detalle está en `CT/OUTPUTs/Plan-De-Desarrollo.md`** (`011` §2): etapas, mesas, costos por etapa y orden de lanzamiento. Esta sección no lo repite. Nada arranca sin el OK de quien pidió (`DEV:L471`).

**Qué se produce, en `RG/`** (`ENM-C` C-10, con el árbol de C-4): seis guías y dos complementos, cada uno con documento, lámina, plantillas e `Images/`; el marco (`01-…`); el mapa conceptual (`02-…`: mapa del conjunto, «estoy acá → qué aplico», preguntas de consulta, mapa-simple en PNG, mapa en dos niveles, rutas y lámina del conjunto); métodos y marcos (`03-…`); ejemplos con `Ejemplos.sln` (§6); integración y PdC (§7); anexos (glosario y listas); README y CHANGELOG. Los puntuales A CONSTRUIR y los E\* se capturan con su salida (80 A CONSTRUIR y 19 E\*, §6); H-1 y H-2, con sus fichas de hueco (§9).

**Árbol del repo de guías** (`DEV:L296-L395`, [MC] adaptada, que extiende el de quien pidió, `DEV:L599-L637`; `ENM-C` C-4). Lo ajusta el trazado (`DEV:L294`). Rige con siete ajustes:
1. `README.md` presenta las rutas de lectura RL-1 a RL-5 (§4.3.2), no «tres rutas», y `02-Mapa-Conceptual/Rutas-De-Lectura.md` trae la ruta de la PPS en detalle.
2. `01-Marco-De-Referencia/Caso-De-Estudio.md` conserva los incrementos I0 a I7 como etapas del caso, sin horas; las horas y los hitos pasan a la ruta de la PPS.
3. La copia del mapa-simple va en `02-Mapa-Conceptual/mapa-simple.png`, junto a `Mapa-Simple.md`, con su procedencia; no junto al original, porque `CT/INPUTs/` no se toca (`002` §5, restricción 2). El original pesa 25.145.382 bytes [E1 en `ENM-C` C-3]; que GitHub no muestre el BMP queda SIN VERIFICAR.
4. Cada lámina, con su fuente al lado; el generador, si lo hay, en `tools/laminas/`.
5. La guía 5 va en `05-Desarrollo-Con-SDD/`.
6. `00-Temario/` recibe el temario final cuando se publique, con sus rutas revisadas: cita repos del workspace que un pasante no ve desde GitHub (`DEV:L423`, L437).
7. Las plantillas de `CLAUDE.md`, agente y skill van en la guía 4, dueña de esos conceptos (`DEV:L416`, [MC] adoptada). **Es un cambio al árbol de quien pidió,** que ponía «Plantilla-Spec.md , Plantilla-Agente, etc.» en la guía de SDD (`DEV:L623`). Motivo: la guía 4 es la dueña de agente, skill y memoria (`DEV:L646`; `DEV:L279`, [MC] adoptada).

**Lo que no va en el repo** (`DEV:L435-L437`, [MC] adoptada). Las bitácoras, los expedientes y las versiones del temario quedan en el `.Documentacion`; los borradores de las mesas, en `CT/OUTPUTs/Bitacoras-Redaccion/`. Al repo de guías va sólo lo terminado. **Visibilidad, medida:** `RG/` (github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio) y el `.Documentacion` son **públicos**: la API anónima de GitHub da 200 y `private: false` en los dos (presidencia, 2026-12-08 02:13, despacho del folio 013) [E1]. Lo que no va al repo de guías no es por eso privado: `PROMPTs/DEVs/` y `Mis-Devoluciones/` aún no tienen seguimiento en el `.Documentacion` (`git status`) y traen rutas del workspace. Qué se versiona ahí, y si `RG/` sigue público, lo decide quien pidió (`Plan-De-Desarrollo.md` §9.4).

**Documentos de detalle por núcleo (F16): producidos, 10 de 12** (N1 a N10; N11 y N12 no tienen, §5, «Documentos de detalle por núcleo»), en `ARTIFACTs/Temas/`, con los nombres de «Documento de detalle» de §5 [E1: `ls ARTIFACTs/Temas` da 10 archivos, de 37.245 a 41.966 caracteres]. Los escribió el redactor por tema (carta `evidencia/020`) y los verificó y corrigió un revisor de fidelidad (carta `evidencia/025`). El detalle está en el folio 009. **No son las guías:** son anteriores a la 2.0 en forma y ruta, y quedan congelados como insumo: la mesa de la etapa 0 aplica la lista de secciones desactualizadas de cada línea de §5.

**Piezas del Profile Study-Guide** (`PRF`, L45-L50) [E1: `sed -n 43,50p`], y dónde van en `RG/` (`ENM-C` C-10):

| Pieza | Dónde va | Estado en este temario |
| --- | --- | --- |
| Marco de referencia | `01-…` | Presente: §2 |
| Mapa conceptual «estoy acá → qué aplico» | `02-…` y las láminas | Parcial: §2.1 cruza escenario con núcleo; las rutas, en §4.3.2. Las tablas de entrada por escenario, por contexto y por artefacto: A PRODUCIR (etapa 5) |
| Documentos por tema | Capítulos y secciones de cada guía (§3.1) | Las fichas de §5. Las guías: A PRODUCIR (etapas 2 y 3) |
| Métodos y marcos | `03-…` | Presente: §3.2 |
| Anexos: plantillas, listas, glosario | `Anexos/` y plantillas por guía | Plantilla del tema en §3.1; siglas en §0. Glosario y listas de verificación: A PRODUCIR (etapa 5) |
| README con ruta de lectura | README de `RG/` | A PRODUCIR (etapa 6); las rutas, en §4.3.2 |

El frontmatter YAML que pide §3.1 es de cada guía. No lo llevan ni este temario ni los documentos de detalle por núcleo.

**Orden y compuertas:**

Las etapas 0 a 6 de §3.3, con sus compuertas. Los seis pasos de N10 §8.2 quedan en ellas: marco y plantilla → etapa 0; piloto → etapa 1; calibrar G4 y corregir la plantilla → salida de la etapa 1; temas → etapas 2 y 3, en el orden de las guías (§4.3.1); integración y PdC → etapa 4; README y verificación global contra el mapa → etapa 6.

**Preguntas-De-Consulta: el criterio de aceptación del conjunto** (`DEV:L83`, decisión; `DEV:L89`, L286, [MC] adoptada; `ENM-C` C-11). Cada pregunta real tiene un recorrido: una entrada en `02-Mapa-Conceptual/Preguntas-De-Consulta.md` que lleva, por ancla de id, a las secciones que la responden. La etapa 6 acepta el conjunto sólo si cada pregunta **del criterio** tiene su recorrido completo. No se inventan preguntas.

**Criterio de aceptación: las preguntas de `DEV:L83`, literales.**

| Id | Pregunta | Recorrido |
| --- | --- | --- |
| CON-1 | «¿Cómo diseño la capa de aplicación?» | Guía 1: U-N1.5, T-N1.5.1 y T-N1.5.2; antes, U-N1.2 |
| CON-2 | «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» | Guía 3: U-N7.4 (T-N7.4.2, T-N7.4.3) → guía 1: T-N1.9.3 (qué pregunta ubica cada clase), T-N1.9.4 (la historia del alta traducida a clases), U-N1.5 (T-N1.5.1) y U-N1.4, U-N1.2 (T-N1.2.1) y U-N1.6 → guía 2: T-N5.1.4 (qué prueba lleva cada clase) (`ENM-A` A4). Con SDD: guía 5, U-N8.3 |

«¿En qué capa van?» se refiere a las clases de la pregunta anterior: va con ella. Por eso no hay CON-3: se unió a CON-2 y su id quedó retirado (`ENM-C:L277`, C-11).

**Candidatas** (mismo instrumento; no entran en la aceptación): las de `DEV:L34`, literales, y una paráfrasis de `DEV:L125`.

| Id | Pregunta | Recorrido |
| --- | --- | --- |
| CON-4 | «¿qué cambia con el uso de spec?» (`DEV:L34`) | Guía 5, U-N8.1 (dueña); el puente, T-N8.0.1 |
| CON-5 | «¿Cómo son los pasos?» (`DEV:L34`) | Guía 5, unidad puente, T-N8.0.2 |
| CON-6 | «¿Qué preguntas me hago para identificar qué paso debo aplicar?» (`DEV:L34`) | Unidad puente, T-N8.0.3 («Pregunta para ubicarme») |
| CON-7 | «¿Cómo construyo los agentes?» (`DEV:L34`) | Guía 4 (N11); desde la 5, T-N8.0.4 remite |
| CON-8 | PARÁFRASIS de «cómo se identifican las clases» (`DEV:L125`, descripción, no pregunta) | Guía 1: comparativo (U-N1.9), U-N1.4 y U-N1.5 |

**Qué conjunto malo lo pasaría (R2):** uno cuyos enlaces caen en secciones que sólo nombran el término. Por eso se combina con V-NOV y G4: siguiendo el recorrido, el lector responde con un artefacto del caso. Dos preguntas cubren poco: el criterio es necesario, no suficiente. Se amplía sólo con preguntas reales de tutores y pasantes, recogidas en la construcción (A CONSTRUIR).

**Roles:** los de §3.3. **Condición previa:** la construcción ejecuta ejemplos y necesita el cómputo que esta corrida no tiene (`002` §5, restricción 4) [E4]. **Costo:** cada etapa se estima y se carga a INFRA antes de lanzarla (§3.3; `Plan-De-Desarrollo.md`).

## 9. Dictamen

**Dictamen de la versión 2.0.** Lo votó el jurado de la WF4c (fase 1106; `CT/OUTPUTs/Bitacoras/Integracion-2/Veredicto-v2.md`): **APROBADO CON DEUDA**, con la condición E-1, que la presidencia aplicó en §3.1 («Versiones»). Las deudas E-2 (§4.3.1 y la fila de U-N5.8) y E-3 (la fila IC de §7) también están aplicadas, y con ellas Q1 y Q6 pasan de PARCIAL a RESPONDIDA, como dice el veredicto (§4). El dictamen de las versiones 1.x está en el folio 008 §3.

| Q | Voto | Lo que falta, y quién lo hace |
| --- | --- | --- |
| Q1 · Unidades, orden y dependencias | RESPONDIDA, con E-2 aplicada | — |
| Q2 · Contenidos al nivel novel | PARCIAL | D2: 60 temas sin «qué no es»; la construcción, etapa 2, G1 |
| Q3 · Metodologías | RESPONDIDA | — |
| Q4 · Ejemplos | RESPONDIDA | Los 80 A CONSTRUIR, etapas 2 a 4, G2 |
| Q5 · Preguntas | PARCIAL | D3: 25 de 243 temas sin pregunta propia; la construcción |
| Q6 · Caso | RESPONDIDA, con E-3 aplicada | D8, el coordinador (V-COO), etapa 4 |
| Q7 · Construcción | RESPONDIDA | — |
| Q8 · La devolución, entera | RESPONDIDA | — |
| Q9 · Guías 4 y 6 con fuentes y versiones | RESPONDIDA | — |
| Q10 · Plan y prompt, coherentes | RESPONDIDA | Las preguntas de §10, que decide quien pidió |

**Asientos que siguen rigiendo.** Los que el dictamen 1.x dejó y que otras secciones citan:

**Huecos H-1 y H-2.** Dos huecos P1 (`COH` §4): **H-1, guía de usuario por nivel** (`PC:L345`), y **H-2, manual técnico** (`PC:L345`; `PA:L392`). Se adopta la PROPUESTA DEL DISEÑADOR (`NI` §4.2, I5): H-1 con dueño N4, porque sus insumos son los flujos `FLU-` y la vista por nivel, y H-2 con dueño N6, junto a T-N6.5.4. Cada uno tiene una **ficha de hueco** en la tabla de unidades de su núcleo, con marca esencial, prerrequisitos y el resto A CONSTRUIR en I5, sin contenido nuevo en esta corrida.

**Correcciones de texto de los núcleos** (no se tocan; rigen sobre su texto):
- N7 §1: «aceptación automatizada» se lee «aceptación demostrada y trazada» (K-I.3).
- EJ-N1.16 (N1 §5): «`AltaDeBacheo` sobre un tramo» se lee «`AltaDeTramo` con B y con C; el bacheo, como extensión» (K-NI.1).
- N1 §4, T-N1.6.2 y T-N1.6.3: la prueba de arquitectura es esencial (K-I.2); `Contracts` es esencial en la variante de los ejemplos (K-I.1), y el ADR del proyecto decide la del proyecto.
- N1 §4, T-N1.7.3: «el Plan exige código abierto» se lee con su alcance, «lenguaje, marco de trabajo y librería de mapa» (`PC:L221`).
- N3 §4, U-N3.5: el prerrequisito U-N3.3 vale sólo para la clave de firma, sin fuente.

**Resuelta por la presidencia:** P-6 (deuda D6, folio 008): no usar `ESQ` como realización no pide ficha de excepción, porque `MSV` y `ESQ` no cumplen su condición de carga y no rigen la realización (§4.6; §5.1.3). **Aviso sobre `ESQ`:** el conocimiento `Migraciones-SQL-Versionadas-Esqueletos`, que quien pidió nombró para la mesa (F13), se usa en este temario **sólo como contraste**: es para SQL Server y el Plan fija PostgreSQL (§5.1.3; K4).

**Observación (K18):** las rutas rotas del pedido y de `INPUTs/` que lista N10 §9 se presentan a quien pidió; las fuentes no se corrigen. Se suma una: `/IA/IA.Prompts/…` no existe (`DEV:L146`); el Profile cita su RuleSet con esa ruta vieja (`PRF:L17`), y el archivo está en `IA/PROMPTs/IA.Prompts/PromptFramework/RuleSets/RuleSet-Study-Guide.md` [E1 en `ENM-C` C-13]. La fuente no se toca.

## 10. Preguntas respondidas y abiertas

El estado de las preguntas a quien pidió, después de su devolución 0001 (`DEV:L473-L478`) [E2].

**Sin vencimiento** (quien pidió, 2026-12-07; folio 010). Ninguna pregunta de esta sección rige por vencimiento: las abiertas, nuevas o no, quedan como **propuesta** hasta que quien pidió o quien corresponda responda, y así está escrito el texto del temario.

**Lo que se decide sobre la construcción** está en `CT/OUTPUTs/Plan-De-Desarrollo.md` §9 y no se repite acá: el OK y su alcance (9.1), cómo se lanza el prompt (9.2), si `RG/` sigue público y qué se versiona del `.Documentacion` (9.4), y si sigue haciendo falta `Knowledge-Migraciones-SQL-Versionadas-Esqueletos` en la mesa (9.9). Las preguntas de esta sección que el Plan también lleva tienen allí su opción recomendada.

**Respondidas por quien pidió:**

| Id | Pregunta | Respuesta | Ancla | Dónde se aplica |
| --- | --- | --- | --- | --- |
| L-1 | ¿Qué nivel tiene el foco C, que el pedido hace principal y el Plan no nombra? | SDD estándar, con specs, y las nociones de agentes, skills y memoria, «mediante Claude». Completo en la guía; las marcas, sólo en la ruta de la PPS | `DEV:L21`; `DEV:L81-L83`, decisión; `DEV:L87`, [MC] adoptada | §3.1 («Marca PPS»); §4.1.1; §5.4; §5.5 |
| L-2 | ¿El marco del trabajo (PPS o nota *ad honorem*) permite usar asistentes de IA, y con qué datos? | Sí: «Es un tema que hay que introducir en las currículas». Sin datos reales de SigmaVial ni del organismo: los ejemplos con IA usan datos inventados del caso, ILUSTRATIVOS | `DEV:L73-L75`; `011` §5, restricción 8 | §4.1.1 (guías 4 y 6); §7 («La IA en el caso») |
| L-5 | ¿Con qué plan se ordena el temario? | Las guías son referencia ordenada por tema; el plan de la PPS sólo da su ruta de lectura. T-22 o T-24 se decide al armar esa ruta | `DEV:L81-L83`; [MC] adoptada, `DEV:L86` | §1.2; §4.3 |

**Como propuesta, sin objeción** (`DEV:L99`: al 2026-12-08, 01:09, quien pidió no objetó ninguna; las ve de nuevo en la revisión de la mañana; `DEV:L97`, [MC]: «Quedan abiertas»):

| Id | Pregunta o decisión | Recomendación, como está escrita | Quién responde |
| --- | --- | --- | --- |
| L-3 | ¿Qué motor de contenedores usa una estación Windows del organismo? | Ejemplos neutrales al motor; el organismo fija el motor. La licencia de Podman sigue SIN VERIFICAR | El organismo (`DEV:L478`) |
| L-4 | ¿Los tutores evalúan con la definición de terminado? | La evaluación de cada unidad se ancla a `PA:L239`; si usan otro criterio, se reancla | Los tutores (`DEV:L478`) |
| D-1 a D-6 | Las seis decisiones avisadas (folio 010 §2): motor de contenedores (L-3); evaluación con la definición de terminado (L-4); el corte T-22 como referencia de la ruta de la PPS; EF Core en los ejemplos, con `ESQ` como contraste y sin ficha de excepción; el panel que consume la API, con la prueba de arquitectura esencial, la aceptación demostrada y trazada, la CI opcional, .NET 10 LTS y Leaflet 1.9.4; el tema piloto T-N1.1.2 (T-N7.3.3 sin cómputo) | Como están escritas en §4.4, §5.1.3, §3.3 y §4.3.3 | Quien pidió, en la revisión (`DEV:L99`) |

**Nuevas, para quien pidió** (de las enmiendas, de N11 y N12 y del folio 012; sin vencimiento):

| Id | Pregunta | Recomendación | Quién decide |
| --- | --- | --- | --- |
| P-ENM-A.1 [C] | QGIS escribe directo en las tablas (§5.1.2, T-N1.4.3). ¿Eso vuelve al esquema del tramo un esquema ajeno (E-C de `ARQ:L76`) y obliga a un modelo de persistencia aparte? | Ninguna: es conjetura | El piloto y N2, después de la revisión de P-ENM-A.2 |
| P-ENM-A.2 | ¿EF Core en los ejemplos? Es una de las seis decisiones avisadas | Mantenerla: `MS` pone en Infrastructure «the Entity Framework (EF) DbContext», y `ARQ` §7.2 g mapea la Entity con EF Core (`ARQ:L2238-L2240`) | Quien pidió, en la revisión (`DEV:L99`) |
| P-ENM-A.3 | NUnit 5.0.0 y Microsoft.AspNetCore.Mvc.Testing 11.0.0 son saltos de versión mayor frente al laboratorio (4.3.2 y 10.0.11) (§5.2.1, «Versiones») | Con la regla de §3.1, la versión de la casa; para Mvc.Testing, la línea 10.0 (10.0.15 en NuGet), coherente con .NET 10; que 11.0.0 pida .NET 11: SIN VERIFICAR. Para NUnit, decidir con una prueba de la serie corrida sobre la 5.0.0 | La construcción, en `Directory.Packages.props` |
| P-ENM-A.4 | ¿Cabe la apertura de U-N1.9, marcada esencial, en el tope de 32 h de T3? | Volver a medir las horas de T3 antes de fijar la fila (§4.3.3) | La construcción, con PP-1 |
| PA-1 | `B-Tradicional/`: ¿enlace o copia? El árbol que aprobó quien pidió pone ahí «historias, backlog, plan de pruebas y código» (`DEV:L386`, L596) | Enlazar las etiquetas de ID-1, por «sin copias por incremento» (`DEV:L425`, [MC]) y para no tener dos códigos de B (§7) | Quien pidió, en la revisión de la 2.0 |
| PN-1 | «Agents SDK» del dictado de la 01:02: el fabricante no es seguro (`DEV:L654`) | El OpenAI Agents SDK, con el Claude Agent SDK al lado como puente entre familias (`N11` §9, propuesta 3; K-N11.3). Si era otro, se cambia; no frena | Quien pidió, en la revisión |
| PN-2 | Tres Knowledge de capa de IA (`KAI-Build`, `KAI-Chat` y `KAI-Corpus`) siguen como borrador hasta aceptarse aplicados sobre un segundo sistema. ¿El asistente vial de la guía 6 es ese segundo sistema? | La guía los cita como criterio sin esa aceptación (`N12` §8) | Quien pidió |
| PN-3 | «mapa-medio.png», que nombran los dictados de las 20:55 y las 21:03 (`DEV:L560`, L565), no existe en el workspace [E1 en `ENM-B` §1] | Leerlo como el mapa-simple, que nombra el dictado de las 23:28 (`DEV:L616`, L624) | Quien pidió (folio 012 §3, punto 5) |
| PN-4 | Quien pidió nombró Semantic Kernel con «un ejemplo simple por cada uno» (`DEV:L187`, L192; dictado, `DEV:L655`, L661). La guía 4 lo trata con su sucesor, MAF, y el ejemplo común va en MAF con la forma de SK al lado (T-N11.4.3, EJ-N11.12): ¿alcanza, o SK lleva su ejemplo propio? | MAF con SK al lado ([MC], `DEV:L201`, adoptada en `N11` §9, propuesta 4): MAF es el «sucesor directo de Semantic Kernel y de AutoGen» (`AIL:L2115`) y la casa deja SK «sólo si ya está» (`AIL:L2333`). Si quien pidió quiere el ejemplo propio de SK, se agrega en EJ-N11.12; no frena | Quien pidió, en la revisión |

### 10.1 Preguntas abiertas para el piloto

Son conjeturas [C]: no deciden nada en este temario, sólo fundan una pregunta que el piloto (etapa 1 de §3.3) responde con medida.

**Reparto** (§3.3, etapa 1): el piloto responde la primera pregunta de PP-1, PP-2 y PP-4 (folio 012, decisión 2); la segunda de PP-1, la carga de T3, se mide en la etapa 2; PP-3, con PdC-6, en la etapa 4.

| Id | Pregunta | Por qué | Origen |
| --- | --- | --- | --- |
| PP-1 | ¿Qué parte de U-N1.0 (C#) trae ya el practicante? ¿Cabe el tramo T3 en un novel? | En T3, hasta las 32 h, se suman U-N1.1 a U-N1.4, U-N7.4, el ADR de U-N1.7, U-N2.1 y cuatro temas de N9, con el C# esencial en paralelo. `PC:L229` fija el lenguaje, no que se enseñe C#, y `ARQ` excluye C# desde cero (T-N1.0.2) | Refutación final, H-INT.12 |
| PP-2 | ¿La prueba de identificación sirve como evaluación de cada unidad, y con qué umbral de G4? | §3.1 la propone como [C]; los umbrales de G4 están A CONSTRUIR (§3.3) | N10 §5.5 y §7.3 |
| PP-3 | ¿Cambiar un solo eje, el método, alcanza para comparar B y C? | El criterio viene por analogía de un filtro de peritaje (§7) | `NI` §5.2-§5.3 |
| PP-4 | ¿Hace falta un escenario conversacional propio, «E8 · Consulta y registro conversacional del estado de un tramo»? | `N12` lo propone; la guía 6 trabaja sobre E1 y E2 (`N12` §1.3) y §2.1 no tiene escenario conversacional. No se adopta en esta versión (folio 012 §4, punto 2) | `N12` §1.3 y §7, K-N12.1 |

## 11. Trazabilidad y fuentes

**Cómo se hizo.** Una mesa de expertos a pedido (`KB-MESA` 3.3), con expediente en `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` y registro en `CT/OUTPUTs/Bitacoras/` (`002` §7):

| Fase | Qué | Registro |
| --- | --- | --- |
| Contrato de entrada | Enunciado, Q1–Q7, P0–P3, restricciones | `002` |
| WF1 (fase 1027) | Seis relevadores y el segmentador | `Bitacoras/Relevamiento/`; `MAPA`; `003`, `004` |
| WF2a (1028) | N10, N1, N7, N8, N2: comisión, refutador, aplicador; 54 hallazgos, ningún P0 | `Bitacoras/Nucleos/`; `005` |
| WF2b (1030) | N3, N4, N5, N6, N9; 54 hallazgos, ningún P0 | `Bitacoras/Nucleos/`; `006` |
| WF3 (1029) | Cohesión, caso, artefacto 1.0; crítica de completitud (11 hallazgos) y refutación final (12); aplicación final, artefacto 1.1; veredicto del jurado, aprobado con deuda D1 a D7; resolución de la deuda D1 (decisor y refutador) y de D6 y H-PRES.1 (presidencia), aplicadas en el artefacto 1.2; sigue el veredicto complementario | `COH`; `NI`; `Bitacoras/Integracion/` (`Critica-De-Completitud.md`, `Refutacion-Final.md`, `Aplicacion-Final.md`, `Veredicto-Del-Jurado.md`, `Resolucion-Deuda-D1.analisis.md`, `Resolucion-Deuda-D1.refutacion.md`, `Resolucion-Deuda-D1-D6.aplicacion.md`); `evidencia/013`–`023` |
| Devolución 0001 | Respuestas a L-1, L-2 y L-5 y mejoras de quien pidió; contrato de la versión 2.0 | `DEV`; `011` |
| WF4a (1104) | N11, N12, `ENM-A`, `ENM-B` y `ENM-C`: comisión, refutador y aplicador por ítem; ningún P0 | `Bitacoras/Nucleos/` (11 y 12); `Bitacoras/Enmiendas/`; `012`; `evidencia/026`–`028` |
| WF4b (1105) | Integración de la 2.0 (estructura y bloques de unidades nuevas), crítica de completitud contra la devolución, refutación y aplicación final; en paralelo, el Plan de Desarrollo y el prompt de construcción | `Bitacoras/Integracion-2/`; `evidencia/030`–`036` |

Las voces de F14 se repartieron por núcleo, con dos ad hoc: V-GIS en N9 y V-SDD en N8 (`003` §3). En la 2.0 se suman V-AGT (N11, `ENM-B`), V-CAI (N12) y V-NOV (todos) (`011` §6).

**Fuentes principales:**

| Fuente | Qué sostiene |
| --- | --- |
| `001`; `002` §1–§5 | Pedido, objetivo, Q1–Q7, restricciones |
| Plan de Trabajo (`PM`, `PC`, `PA`, `FPT`) | Alcance, stack, tareas, hitos, terminado, nivel |
| SigmaVial (`S:`) | Referencia de dominio, como contraste |
| `LD/`, `LE/`, `IDEA`, `CT/INPUTs/` | Ejemplos existentes, fuente temática, temarios y mapa-simple (tabla siguiente) |
| `IA/IA.Knowledge.Base/` | Mesa, Escalas, migraciones, panel Blazor |
| Páginas web, consultadas el 2026-12-06 y citadas con URL en cada núcleo | Microsoft Learn, Scrum Guide, Spec Kit, Böckeler, Docker, WCAG 2.2, O'Reilly, Npgsql, PostgreSQL, Leaflet |
| Páginas web y registros de paquetes, consultados el 2026-12-08 y citados con URL en N11, N12 y las enmiendas | `MS`, `CURSO`, `MEM`, NuGet (§5.2.1), docs.github.com (formatos de imagen), MAX_PATH de Microsoft Learn (§6), los repositorios de los fabricantes de N11 y N12 |
| `DEV` | Las decisiones de quien pidió de la 2.0: guías, destino, forma, láminas, ejemplos, etapas, rutas y respuestas a L-1, L-2 y L-5 |
| `MAPA`, N1–N12, `ENM-A`, `ENM-B`, `ENM-C`, `COH`, `NI` | Todo lo integrado aquí |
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

**Temarios de `CT/INPUTs/` y núcleos que los usan** (F12). Los ocho que nombra el pedido (`001`, «Contexto» y «Solicitudes»), con los núcleos cuyo documento 1.1 los cita [E1: `grep -l` del nombre de archivo sobre N1 a N10, 2026-12-06, y sobre N11 y N12, 2026-12-08; N12 no cita ninguno]:

| Temario | Sigla | Núcleos que lo citan |
| --- | --- | --- |
| `Temario-Desarrollo-Software.md` | `TDS` | N7 |
| `Temarios-Arquitectura-En-Dot-Net.md` | `TAQ` | N1 |
| `Temario-Stack-Dot-NET.md` | `TST`, `STK` | N1, N2, N3, N4, N5, N9 |
| `Temario-Web-API-Authentificacion.md` | `AUTH` | N3, N5 |
| `Temario-SDD-En-Dot.NET.md` | `ISDD` | N2, N5, N8, N10, N11 |
| `Temario-Desarrollo-Contenedores.md` | `CONT` | N6 |
| `Temario-Manejo-Mapas.md` | `MAP` | N9, N10 |
| `Unidades-Tematicas.md` | — | N4 |

El mapa-simple (`CT/INPUTs/mapa-simple.bmp`) es el caso que funciona del método (§3.1) y el ejemplo EJ-N7.1.

## 12. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | redactor del artefacto (WF3) | Primera versión: integración de los diez núcleos 1.1, la cohesión global y el caso de estudio |
| 1.1 | 2026-12-06 | aplicador final (WF3, carta `evidencia/018`) | Aplicación de la crítica de completitud (H-01 a H-11) y de la refutación final (H-INT.1 a H-INT.12); detalle en `CT/OUTPUTs/Bitacoras/Integracion/Aplicacion-Final.md`. Cambios: §4.3 sin prerrequisitos hacia adelante, con tabla de comprobación, ciclo U-N2.5 ↔ U-N3.6 cortado, Ruta C completa y marca «corte T-22»; K-I.1 acotada a la variante de los ejemplos y enseñada como pregunta del ADR; K-I.2 con su tema (T-N5.7.3) y T-N1.6.2 corregido; JWT y `JwtOptions` sin fuente en U-N3.5, con las marcas de EJ-N3.4 y EJ-N3.7 restituidas; rutas de §6 completas y Q4 con 60 locales y 4 sin ruta local; 23 temas marcados «sin pregunta propia» y dueña de las cuentas por vía; P-6 pendiente de la presidencia y `ESQ` sólo como contraste; T-N1.7.3 con la licencia literal; anclas de 136 h, Leaflet 1.9.4 y `KB-MESA:L290` corregidas; U-N5.8 con un solo nivel; fichas de hueco H-1 (N4) y H-2 (N6); siglas completas en §0; nuevas §4.5 (cobertura) y §4.6 (estado de K1–K22 y P-1 a P-16); unidades por incremento en §7; piezas del Profile y documentos por tema A PRODUCIR en §8; V-OPS y V-ACA en §3.3; temarios de `INPUTs/` por núcleo en §11; §10.1, preguntas para el piloto |
| 1.2 | 2026-12-06 | aplicador de la deuda (carta `evidencia/023`) | Aplicación de la deuda D1 y D6 del veredicto y del agregado H-PRES.1 de la presidencia; detalle en `CT/OUTPUTs/Bitacoras/Integracion/Resolucion-Deuda-D1-D6.aplicacion.md`. **D1-a:** U-N3.3 en I1 con U-N3.1 sobre la entidad de ejemplo y U-N4.1 antes; el 403, en I4 con U-N3.4; §4.3 alineado en T5 y T6–T7, con dos filas de la comprobación corregidas y una nueva; §7 con I0, I1, I2, I4, I5 e I6 corregidos (U-N1.0, U-N1.7, U-N5.3 partida, U-N6.4 y U-N6.5 a I4, orden de I6), encabezado y nota de §7 reescritos y dos puntos abiertos declarados. **D1-b:** piloto T-N1.1.2 y, sin cómputo, T-N7.3.3; responde la primera pregunta de PP-1 y PP-2 (§8, paso 2). **D6:** P-6 resuelta sin ficha (§4.6, §5.1.2, §9). **H-PRES.1:** «Vigencia del Plan» en §1.2, perfiles en el corte T-22 (§1.1), L-5 con tres planes, L-2 y P-15 con el marco del trabajo. Siglas nuevas en §0: `EXC`, `EFL`, `P-README`, `PV-04`. Q6 y Q7 ya no remiten al jurado. Sin cambio en las 60 unidades, los 191 temas ni los 126 ejemplos |
| 1.3 | 2026-12-06 | presidencia de la mesa (folio 008) | Cierre de la deuda: estado APROBADO CON DEUDA según `CT/OUTPUTs/Bitacoras/Integracion/Veredicto-Complementario.md`; dueño de la deuda D8 en §7 (terminado de I1 y pantalla de I2: V-COO, paso 5 de §8). Sin otros cambios |
| 1.4 | 2026-12-06 | presidencia de la mesa (folio 009) | §8: los diez documentos de detalle por núcleo figuran producidos en `ARTIFACTs/Temas/` y se distinguen de los documentos temáticos de la segunda instancia, que siguen A PRODUCIR. Sin otros cambios |
| 1.5 | 2026-12-07 | presidencia de la mesa (folio 010) | Pedido de quien pidió: L-1 a L-5 y las seis decisiones avisadas quedan sin vencimiento hasta su devolución. Cambian el estado, el párrafo y la última columna de §10 (L-3, L-4 y L-5). Sin otros cambios |
| 2.0 | 2026-12-08 | presidencia de la mesa (reordenamiento B0 de §5 por guía, folio 012 §5), integrador de estructura (carta `evidencia/030`), redactor de bloques (carta `evidencia/031`) y aplicador final (carta `evidencia/036`) | Devolución 0001 de quien pidió (folio 011), con los cinco documentos 1.1 de la WF4a y las decisiones de la presidencia del folio 012 §4. Detalle en `CT/OUTPUTs/Bitacoras/Integracion-2/Integrador-Estructura.informe.md` y `Redactor-Bloques.informe.md`. **Estructura:** §5 agrupado por guía; seis guías y dos complementos con su núcleo dueño (§4.1.1); un documento autocontenido por guía, láminas y regla de versiones (§3.1); marca PPS en lugar del nivel (§3.1, §5); etapas 0 a 6 de la construcción (§3.3); orden por tema, rutas RL-1 a RL-5 y ruta de la PPS con los hitos (§4.3); flechas de N11 y N12 (§4.2); integración en las dos líneas con ID-2C (§7); plan de la construcción, árbol y Preguntas-De-Consulta (§8); dictamen a votar (§9); preguntas respondidas y abiertas (§10). **Enmiendas:** `ENM-A` (T-N1.2.3, U-N5.5, T-N5.4.3, pruebas por línea, CI, relato y versiones de la guía 2), `ENM-B` (N7, N8 en dos partes, alcance, piezas, nombres, cuatro temas de N8) y `ENM-C` (C-1 a C-13). **Bloques nuevos:** el comparativo U-N1.9, N11, la unidad puente U-N8.0, N12, las filas nuevas de N5 y del catálogo y las siglas, de la carta 031. Errata de la 1.4: los diez documentos de detalle figuran producidos, con sus secciones desactualizadas. **Inserción** de los bloques y cuentas por la presidencia: `CT/OUTPUTs/Bitacoras/Integracion-2/Insercion.constancia.md`. **Aplicación final: 20 hallazgos aplicados** (17 enteros y 3 en parte) de la crítica de completitud (H-CC2.1 a H-CC2.11) y de la refutación (H-RF2.1 a H-RF2.9); detalle en `CT/OUTPUTs/Bitacoras/Integracion-2/Aplicacion-Final-v2.md`. **Consistencia** con el Plan y el prompt (carta 038): §3.3 (N6 por tramos, reparto de PP-4, códigos de voces), §8 (`RG/` público, CON-3), §10 y §10.1; detalle en `CT/OUTPUTs/Bitacoras/Integracion-2/Aplicacion-Consistencia.md`. **Jurado:** APROBADO CON DEUDA (`CT/OUTPUTs/Bitacoras/Integracion-2/Veredicto-v2.md`). **Resolución de la presidencia** (folio 014): E-1 en §3.1 («Versiones»), E-2 en §4.3.1 y en la fila de U-N5.8, E-3 en la fila IC de §7; estado y dictamen en la cabecera y en §9 |

Sigue: revisión de quien pidió y su OK para la construcción · quien pidió
