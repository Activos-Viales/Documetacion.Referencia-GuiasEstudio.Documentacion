| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | segmentador |
| Corrige | — |

# Núcleos conceptuales y cohesión del temario de activos viales

## Índice

0. [Convención de anclas y voces](#0-convención-de-anclas-y-voces)
1. [Marco de referencia instanciado al proyecto](#1-marco-de-referencia-instanciado-al-proyecto)
2. [Propuesta de núcleos conceptuales](#2-propuesta-de-núcleos-conceptuales)
3. [Grafo de cohesión, dependencias y orden](#3-grafo-de-cohesión-dependencias-y-orden)
4. [Contradicciones y huecos entre fuentes](#4-contradicciones-y-huecos-entre-fuentes)
5. [Riesgos para la mesa](#5-riesgos-para-la-mesa)
6. [Lo que revisé y está bien](#6-lo-que-revisé-y-está-bien)

## 0. Convención de anclas y voces

Raíz `/vm_ext/workspaces/workspace-dev`. Prefijos:

| Prefijo | Ruta |
| --- | --- |
| `R1`…`R6` § | fichas `CT/OUTPUTs/Bitacoras/Relevamiento/R1-*.md` a `R6-*.md` |
| `CT/` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/` |
| `IN/` | `CT/INPUTs/` |
| `001`, `002` | `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/001-pedido-tool-prompt.md` y `…/actuaciones/002-providencia-contrato-de-entrada.md` |
| `LD/` | `LAB/Lab-Documentos/Lab-Documentos/` |
| `IDX/` | `LAB/Lab-Documentos/Lab-Documentos.Documentacion/ia-db/indexes/` |
| `LE/` | `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/` |
| `IDEA/` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/` |
| `P:`, `S:` | `ia-db/` del Plan de Trabajo y de SigmaVial, como en R1 |
| `KB/` | `IA/IA.Knowledge.Base/Knowledges/` |
| `PF/` | `IA/PROMPTs/IA.Prompts/PromptFramework/` |

**Voces de la mesa** (lista F14 de `002` §1):

| Código | Voz | Código | Voz |
| --- | --- | --- | --- |
| V-NET | referente .NET | V-UX | experiencia y flujo de usuario |
| V-AGI | metodologías ágiles | V-EDM | editor de material bibliográfico |
| V-ACA | contenidos académicos | V-EDL | editor de libros |
| V-OPS | devops | V-REV | revisor |
| V-QA | QA | V-COO | coordinador |
| V-WEB | diseñador web | V-PRO | productor |

PROPUESTA DEL SEGMENTADOR: V-ACA va en todo núcleo temático. Motivo: cada uno fija contenidos para noveles (F2), y ningún temario declara nivel (R4 §6).

## 1. Marco de referencia instanciado al proyecto

El Profile pide escenarios, contextos y actores definidos una vez. Un tema sin escenario ni contexto «sobra o está mal delimitado» (R5 §4; `PF/Profiles/Study-Guide-Documentation.md:L23-L35`).

### 1.1 Escenarios

| Id | Escenario | Ancla | Núcleos |
| --- | --- | --- | --- |
| E1 | Alta de un tramo con superficie y consulta de sólo lectura | R1 §5 | N1–N4 |
| E2 | Alta de un activo (bacheo) con valores de catálogo | R1 §5, §2 | N2, N4, N5 |
| E3 | Edición de geometría desde QGIS con cuenta propia | R1 §5 | N9, N3 |
| E4 | Demostración en otra computadora, contenedores desde cero | R1 §5 | N6, N5 |
| E5 | Relevamiento sin señal: un toque crea el hallazgo | R3 §4.4 | N4, N9, NI |
| E6 | Revisión en oficina: agrupamiento y tareas correctivas | R3 §4.4 | N9, NI |
| E7 | Del problema a las tareas del equipo | R5 §1 | N7, N8 |

PROPUESTA DEL SEGMENTADOR: ESC-02 a ESC-08 de SigmaVial (R1 §5) quedan como contexto de dominio, no como escenarios. Motivo: el Plan acota a «red vial e inventario» y deja fuera HDM-4 y la certificación (R1 §2). ESC-01 coincide con E1 y E2.

### 1.2 Contextos

- **C1, método:** tradicional (B) o SDD (C), sobre la misma arquitectura (F5; Q3).
- **C2, cliente:** web Blazor Server, que no funciona sin conexión (R1 §2), o captura MAUI sin conexión (R3 §4.5).
- **C3, alcance:** 60 h, Bloques 1 y 2, o Bloque 3 (R1 §2).
- **C4, superficie del tramo:** es el único contexto que cambia el cálculo (CTX-02, R1 §5).
- **C5, estado de carga del dato** (CTX-05).

### 1.3 Actores

- **Lector:** practicante de la Tecnicatura en Programación, perfiles A, B y C. El organismo no tiene personal en .NET ni en PostgreSQL (R1 §2, §5).
- **Evaluadores:** tutores de la facultad y de la entidad (R1 §2).
- **Usuarios de los ejemplos:** consulta, carga, analista, administrador y técnico QGIS (R1 §5).
- **Actores de la idea:** planeamiento, revisión, cuadrilla, consulta y administración (R3 §4.2).
- **Roles RD-01 a 08:** no son perfiles de seguridad (R1 §5).

El glosario está en R1 §4. IRI, PCI y TMDA no tienen expansión anclada (R1 §4), así que no se definen sin fuente.

## 2. Propuesta de núcleos conceptuales

Diez núcleos para la mesa por núcleo, más NI. Focos: A en N1 (N2 y N3 son sus capas), B en N7, C en N8. Derivados de F6: N4 (UI y flujo de usuario), N5 (testing), N9 (mapas y GIS); el «etc.» se concreta en N6. N10 es transversal. «Descarta» da las voces no convocadas y su motivo.

### N1 — Arquitectura Clean en .NET y gestión de dependencias · foco A

- **Ideas:**
  - .NET, C#, inyección de dependencias y ciclos de vida (R4 §2; R2 §3).
  - Clean, Hexagonal, Onion, SOLID y DDD (R4 §2, §3).
  - Dependencias hacia el centro, *composition root* y tipos por capa (R6 §3.1–§3.3).
  - Reglas «probadas sin base ni pantalla» (R1 §3); pruebas de arquitectura (R3 §2); ADR de la T3 (R1 §2).
- **Por qué:** la DI hace cumplir la regla de dependencias (R6 §3.2). B y C desarrollan la misma arquitectura (F5), así que N1 es el objeto común de N7 y N8.
- **Voces:** V-NET, V-ACA, V-QA (unitarias del Core, R6 §3.4). Descarta V-WEB y V-UX (sin interfaz), V-OPS (sin despliegue), V-AGI (proceso en N7), y editores, coordinador y productor (van a N10 y NI).
- **Fuentes:** `IN/Temarios-Arquitectura-En-Dot-Net.md:L3-L148`, `L272-L338`; `IN/Temario-Stack-Dot-NET.md:L12-L103`; `LD/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` §2; `IDX/03_Organizacion-Codigo-NET.md:L22-L25`; learn.microsoft.com (R6 §3); `P:indexes/01_PLAN-CUERPO.md:L229-L237`.
- **Ejemplos:** `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`; `LE/src/*/Application/DependencyInjection.cs`; eShopOnWeb, archivado (R6 §3.5).
- **Preguntas:** Q1, Q2, Q4, Q5.

### N2 — Persistencia y evolución versionada del esquema · foco A (Infrastructure, R6 §3.3)

- **Ideas:**
  - EF Core y migraciones (R4 §2; R6 §5).
  - PostgreSQL con PostGIS, que es decisión fija del organismo (R1 §2).
  - Estructura versionada, semilla repetible, respaldo y restauración (R1 §3).
  - Baja lógica, y fecha y autor de cada escritura (R1 §3, §4).
  - El tramo como eje del modelo (R1 §1).
  - El Knowledge de migraciones (F13).
- **Por qué:** realiza en Infrastructure las entidades y los puertos de N1. El esquema y la semilla condicionan N5 (base real) y N6 (demostración).
- **Voces:** V-NET, V-ACA, V-QA, V-OPS (respaldo). Descarta V-WEB, V-UX y V-AGI, porque no tocan el dato.
- **Fuentes:** `KB/Knowledge-Migraciones-SQL-Versionadas-Esqueletos.md` §0, §1, §5.1, §6 y §7; su padre, `KB/Knowledge-Migraciones-SQL-Versionadas.md:L1-L36`: el esqueleto «no se lee solo» (`…Esqueletos.md:L25`); `IN/Temario-Stack-Dot-NET.md:L123-L174`; `IN/Temario-SDD-En-Dot.NET.md:L91-L121`; `P:indexes/01_PLAN-CUERPO.md:L233`, `L343`.
- **Ejemplos:** EF con SQLite y sin migraciones: el laboratorio de N1 y `Localidad` en LE (R2 §3; R3 §2); migraciones y SQL: **a construir**, porque no hay `.sql` (R2 §3).
- **Preguntas:** Q1, Q2, Q4, Q5.

### N3 — Web API REST, identidad y autorización · foco A (adaptador de entrada) y seguridad

- **Ideas:**
  - Web API con OpenAPI: «cada caso de uso se expone y se prueba antes de su pantalla» (R1 §3).
  - Autorización en el servidor, niveles 1 a 4 y cuenta de técnico, secretos fuera del repositorio (R1 §2, §3).
  - JWT, cookie, OAuth 2.0 y OIDC (R4 §1.3); Controllers frente a Minimal APIs (R4 §5).
- **Por qué:** la API expone los casos de uso del Core (R6 §3.3) y la identidad decide quién los invoca. Las dos atraviesan juntas el panel y QGIS (E3).
- **Voces:** V-NET, V-ACA, V-QA (`WebApplicationFactory`, R6 §5), V-OPS (secretos). Descarta V-WEB y V-UX, porque el ingreso visual va a N4, y V-AGI.
- **Fuentes:** `IN/Temario-Web-API-Authentificacion.md:L25-L206`, `L506-L600`; `IN/Temario-Stack-Dot-NET.md:L278-L304`; `LD/Guides/RestAPI/RestAPI-Guide.md:L17-L47`; `LD/Guides/Arquitectura/Organizacion-Estilo-Rest-API/`.
- **Ejemplos:** `LD/Guides/RestAPI/Ejemplos/RestApiJwt/`, sin versionar (R2 §0); `LE/src/MovilidadUrbana.ApiWeb` y `LE/src/WebBlazor.Login`; autorización por niveles: **a construir** (R3 §2).
- **Preguntas:** Q1, Q2, Q4, Q5.

### N4 — Interfaz Blazor, diseño UI y flujo de usuario · derivado

- **Ideas:**
  - Blazor Interactive Server (R1 §3).
  - ABM, modales, asistentes, ingreso y JavaScript (R4 §1.8, §5).
  - El marco UX/UI (R2 §3) y `SurfaceState` (R3 §2).
  - Los recorridos de SigmaVial, como contraste (R1 §1).
  - La captura de un toque con deshacer (R3 §4.4).
  - MAUI sin conexión (R3 §4.5).
- **Por qué:** diseño y flujo se deciden sobre la misma pieza, el cliente. El flujo fija las pantallas, y las pantallas consumen N3.
- **PROPUESTA DEL SEGMENTADOR:** MAUI va como subtema condicionado a C2, porque el Plan deja lo móvil para el final y no declara framework (R1 §2).
- **Voces:** V-WEB, V-UX, V-NET, V-ACA, V-QA (E2E). Descarta V-OPS y V-AGI.
- **Fuentes:** `IN/Temario-Stack-Dot-NET.md:L175-L277`; `IN/Unidades-Tematicas.md:L13-L20`; `LD/Guides/UX-UI-Design/UX-UI-Guide/`; `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/UX-UI-y-Flujo-de-Usuario.md`; `S:indexes/02_INVENTARIO-Y-NAVEGACION.md:L274-L279`, `L339-L343`; `IDEA/Idea-Inicial-Ejemplo-Integrador.md:L101-L176`.
- **Ejemplos:** `LE/src/WebBlazor.HolaMundo`, `WebBlazor.Login`, `MovilidadUrbana.Web` y `MovilidadUrbana.MAUI`; `LD/Concepts/Framework-Concept/Demo/`.
- **Preguntas:** Q1, Q2, Q4, Q5.

### N5 — Testing con sus variantes y criterios · derivado

- **Ideas:**
  - Unitarias, integración con `WebApplicationFactory` y contra PostGIS real, E2E con Playwright, bUnit y Appium (R3 §1.2; R6 §5; R1 §3).
  - Aceptación con «dado, cuando, entonces», usabilidad y prueba exploratoria (R1 §3).
  - Definición de terminado (R1 §2); `DOC-TESTPLAN` (R2 §3).
  - Requisitos no funcionales sin valores (R1 §7).
- **Por qué:** el criterio de calidad une las variantes, y cada variante prueba una capa de N1 a N4 o de N9.
- **Voces:** V-QA, V-NET, V-ACA, V-UX (usabilidad), V-AGI (terminado), V-OPS (CI). Descarta V-WEB.
- **Fuentes:** `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/` (`E2E-00` a `E2E-04` y `Test-Guide/`); `IN/Temario-Stack-Dot-NET.md:L376-L385`; `IN/Temario-SDD-En-Dot.NET.md:L425-L441`; `P:indexes/01_PLAN-CUERPO.md:L237`, `L344`; R6 §5.
- **Ejemplos:** `LE/tests/`: ocho suites con 533 casos (R3 §1.1); `…/E2E-Guide/Template-SDD-Aplicado.md`; integración contra PostGIS: **a construir**.
- **Preguntas:** Q1, Q2, Q3 (criterios), Q4, Q5.

### N6 — Entorno reproducible, contenedores, Git y CI/CD · derivado («etc.» de F6; lo exige el Plan, R1 §3)

- **Ideas:**
  - Base, API y panel en Docker; la demostración desde cero (R1 §3, §5).
  - Devcontainer (R2 §2).
  - Ramas cortas, revisión entre pares, secretos fuera del repositorio y rutina asincrónica (R1 §2, §3).
  - GitFlow y Actions (R2 §2); Kubernetes y Helm (R4 §1.5).
- **Por qué:** la reproducibilidad es condición de E4 y de la integración contra base real. Git y CI forman el ciclo que comparten B y C.
- **Voces:** V-OPS, V-NET, V-QA, V-ACA. Descarta V-WEB, V-UX y V-AGI.
- **Fuentes:** `IN/Temario-Desarrollo-Contenedores.md:L3-L178`, `L229-L258`, `L292-L320`; `LD/Guides/Metodologia-Entorno-Desarrollo/` §8; `LD/Guides/GitFlow/`; `P:indexes/02_PLAN-ANEXOS.md:L205`, `L279-L282`.
- **Ejemplos:** `LD/Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/`; `LD/Guides/Media-File/Tus-Service/Demos/compose.yaml`; `LE/.devcontainer/`; el conjunto de PostGIS, API y panel: **a construir**.
- **Preguntas:** Q1, Q2, Q4, Q5.

### N7 — Desarrollo tradicional: disciplinas, Scrum y del problema a la tarea · foco B

- **Ideas:**
  - Las disciplinas de `Temario-Desarrollo-Software` (R5 §3).
  - El descenso problema → visión → Product Goal → épicas → historias → tareas → backlog → Sprint (R5 §1.2, §1.3).
  - La Scrum Guide, y épica, historia e hito, que vienen de fuera de ella (R6 §4).
  - Tradicional frente a Scrum (R5 §1.4).
  - Del Plan: incrementos, porciones verticales, terminado e hitos por horas (R1 §2).
  - Las historias «Quiero…» de la idea (R3 §4.4).
- **Por qué:** es una cadena de dependencias: cada paso produce el artefacto que consume el siguiente (R5 §1.3), aplicado sobre la arquitectura de N1 (F5-B).
- **Voces:** V-AGI, V-ACA, V-NET (tareas técnicas), V-UX (descubrir funcionalidades con usuarios, R5 §1.2), V-COO (hitos). Descarta V-WEB y V-OPS.
- **Fuentes:** `IN/Temario-Desarrollo-Software.md:L10-L160`; teselas del mapa (R5 §0); Scrum Guide, Agile Alliance y SEBoK (R6 §4); `LD/Guides/Metodologia-Agiles/Scrum-Guide/`; `P:indexes/01_PLAN-CUERPO.md:L255`, `L338-L341`, `L382-L403`; `IDEA/Idea-Inicial-Ejemplo-Integrador.md:L220-L305`.
- **Ejemplos:** `IN/mapa-simple.bmp`, como forma; «Ruta 99, km 100 al 110» (`IDEA/…:L285-L305`); el backlog vial: **a construir**.
- **Preguntas:** Q1, Q2, Q3 (tradicional), Q4, Q5.

### N8 — Desarrollo asistido por IA con Spec-Driven Development · foco C

- **Ideas:**
  - La constitución y las fases Research, Specify, Clarify y Build; `spec.md`, `plan.md` y `tasks.md`; los tres niveles (R6 §1.3, §1.4).
  - Las herramientas: claude.ai, Claude Code y OpenCode (R6 §1.5).
  - Spec Kit (R6, H1).
  - `SDD-Guide`, `DOC-SDD`, `TEM-07` y `Claude-Guide` (R2 §2, §3).
  - Agentes y verificación (R4 §1.2).
- **Por qué:** F5-C pide la misma arquitectura de N1 bajo otro proceso. La spec y su verificación forman el par de la historia y del criterio de aceptación de N7 y N5.
- **PROPUESTA DEL SEGMENTADOR:** la capa de IA dentro de la aplicación (R2 §2) queda como frontera. No es desarrollo asistido, y la idea la deja fuera de versión (R3 §4.6).
- **Voces:** V-NET, V-AGI (contraste), V-ACA, V-QA (verificar contra la spec). Descarta V-WEB, V-UX y V-OPS.
- **Fuentes:** `https://agentfactory1.panaversity.org/docs/spec-driven-development-crash-course` (R6 §1); `https://github.com/github/spec-kit`; `IN/Temario-SDD-En-Dot.NET.md:L196-L546`; `LD/Guides/IA/SDD-Guide/`; `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/Spec-Driven-Development.md`.
- **Ejemplos:** `LD/Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/Examples/MovilidadUrbana-Mini-Demo/`; `LD/Guides/IA/IA-Model/Examples/`; un flujo spec-driven sobre una porción vial: **a construir** (R3 §2).
- **Preguntas:** Q1, Q2, Q3 (SDD), Q4, Q5.

### N9 — Mapas y GIS · derivado

- **Ideas:**
  - API de mapas frente a GIS (R4 §1.7).
  - Leaflet con OpenStreetMap, de sólo consulta y aislado (R1 §3).
  - PostGIS, sistema de referencia único y KML/KMZ (R1 §2, §3).
  - QGIS sobre PostGIS y la progresiva (R1 §3, §4).
  - Mapa sin señal, avisos por cercanía y 50 m (R3 §4.4).
  - Mapsui como alternativa; el visor ArcGIS de SigmaVial (R3 §4.5; R1 §1).
- **Por qué:** todo gira sobre una sola entidad. La geometría del tramo se guarda en PostGIS, se edita en QGIS, se muestra en Leaflet y se intercambia en KML o KMZ.
- **Voces:** V-NET, V-WEB (visor), V-UX (mapa en la captura), V-ACA, V-QA. Descarta V-AGI y V-OPS.
- **Fuentes:** `IN/Temario-Manejo-Mapas.md:L8-L117`; `P:indexes/01_PLAN-CUERPO.md:L234-L235`; `P:indexes/02_PLAN-ANEXOS.md:L220-L222`, `L260`; `S:indexes/00_MASTER-INDEX.md:L33-L37`; `IDEA/Idea-Inicial-Ejemplo-Integrador.md:L130-L153`, `L197`.
- **Ejemplos:** no hay ninguno en LD ni en LE (R2 §3; R3 §2), así que todo queda **a construir**.
- **Preguntas:** Q1, Q2, Q4, Q5.

### N10 — Método didáctico de preguntas, forma y producción · transversal (F7, F17, F20)

- **PROPUESTA DEL SEGMENTADOR:** que sea núcleo y no anexo. Q3 pide una metodología didáctica y otra de producción y evaluación, y Q7 pide un plan; ningún núcleo temático los cubre.
- **Ideas:**
  - El patrón del mapa: pregunta que identifica, respuesta, qué no es, caso único, malo frente a bueno, artefacto y flecha (R5 §2).
  - El documento temático del Profile y sus tensiones con el mapa (R5 §4, §5).
  - Las convenciones de LD (R2 §4).
  - La audiencia novel (R4 §6).
- **Por qué:** fija la forma común, y todo núcleo la consume para responder Q5.
- **Voces:** V-ACA, V-EDM, V-EDL, V-REV, V-COO, V-PRO, V-AGI. Descarta V-NET, V-OPS, V-QA, V-WEB y V-UX, porque no deciden la forma didáctica.
- **Fuentes:** R5 §1 a §5; `PF/Profiles/Study-Guide-Documentation.md:L23-L73`; `PF/RuleSets/RuleSet-Study-Guide.md:L13-L23`; `LD/Guides/RestAPI/RestAPI-Guide.md:L45-L47`, `L144-L167`.
- **Ejemplos:** `IN/mapa-simple.bmp`; el capítulo para principiantes de `RestAPI-Guide`; el patrón «Respuesta:» de `GUIA-NET-ARQ` (R2 §4).
- **Preguntas:** Q3, Q5, Q7.

### NI — Caso de estudio e integración (WF3)

- **Ideas:**
  - La idea `Relevamiento-Tramos-Viales-V1` (R3 §4).
  - El alcance y los escenarios del Plan (R1 §2, §5).
  - SigmaVial como material de estudio (R1 §1).
  - Los ejemplos puntuales y la integración, que la idea no declara (R3 §4.7).
  - La consolidación de los núcleos.
- **Voces:** todas, conducidas por V-PRO, V-COO, V-REV, V-EDM, V-EDL, V-ACA y V-NET.
- **Fuentes:** `IDEA/` completa; `P:indexes/01_PLAN-CUERPO.md:L152-L179`; `S:indexes/03_DOMINIO.md:L377-L413`; `CT/OUTPUTs/Bitacoras/Nucleos/*`.
- **Preguntas:** Q6, Q7 y Q1 (orden global).

## 3. Grafo de cohesión, dependencias y orden

Una flecha X → Y quiere decir que Y necesita algo de X.

```mermaid
flowchart LR
  N10[N10 Método y forma] -. forma .-> N1 & N7 & N8 & N9
  N7[N7 Tradicional · B] -->|historias, dominio| N1[N1 Clean · A]
  N1 -->|entidades, puertos| N2[N2 Persistencia]
  N1 -->|casos de uso| N3[N3 API e identidad]
  N2 -->|esquema| N3
  N3 -->|endpoints, ingreso| N4[N4 UI y flujo]
  N7 -->|flujos, historias| N4
  N2 -->|geometría PostGIS| N9[N9 Mapas y GIS]
  N4 -->|panel, captura| N9
  N1 & N2 & N3 & N4 & N9 -->|objeto a probar| N5[N5 Testing]
  N7 -->|aceptación, terminado| N5
  N2 & N3 & N4 -->|servicios| N6[N6 Entorno y CI]
  N6 -->|base real| N5
  N1 -->|arquitectura| N8[N8 SDD · C]
  N7 -->|contraste de proceso| N8
  N5 -->|verificación| N8
  N5 & N6 & N8 & N9 --> NI[NI Integración]
```

| Núcleo | Qué necesita | De quién |
| --- | --- | --- |
| N1 | Casos de uso y dominio para la capa Application | N7 |
| N2 | Entidades e interfaces de repositorio | N1 |
| N3 | Casos de uso y esquema estable | N1, N2 |
| N4 | Endpoints, ingreso, historias y recorridos | N3, N7 |
| N5 | Las capas a probar, la aceptación y la base en contenedor | N1–N4, N9, N7, N6 |
| N6 | Base, API y panel para levantar | N2, N3, N4 |
| N7 | Sólo la forma | N10 |
| N8 | Arquitectura, contraste de proceso y verificación | N1, N7, N5 |
| N9 | Geometría en PostGIS y el panel del visor | N2, N4 |
| N10 | Nada: es la raíz de la forma | — |
| NI | Todos | N1–N10 |

**Orden de estudio sugerido.** PROPUESTA DEL SEGMENTADOR, anclada al orden de tareas T1 a T10 del Plan (R1 §2), porque ninguna ficha trae una fuente pedagógica de secuencia:
N7 (T1–T2) → N1 (T3) → N6 (T5) → N2, N3, N4 (T6–T7) → N9 → N5 (abre con N1, porque las unitarias del Core van con la arquitectura, R6 §3.4; cierra en T8) → N8 (la misma porción bajo SDD) → NI.

**Orden para la mesa.** PROPUESTA DEL SEGMENTADOR, porque `002` §9 no lo fija:
- WF2a: N10, N1, N7, N8 y N2. Van primero la forma y los tres focos.
- WF2b: N3, N4, N5, N6 y N9.

## 4. Contradicciones y huecos entre fuentes

| Id | Contradicción o hueco | Anclas | Núcleo |
| --- | --- | --- | --- |
| K1 | «Estándar de Microsoft»: LD dice que Clean no lo es; R6 halla el nombre de un e-book, no una norma | `001:L29`; R2 §3; R6 §3.1, H5 | N1 |
| K2 | En LE las capas son carpetas; en eShopOnWeb son proyectos | R3 §2, §6; R6 §3.5 | N1 |
| K3 | Versiones: el Plan usa .NET 10, la documentación de Blazor va por la 11.0 y eShopOnWeb está en .NET 8 | R1 §2; R6, H8 | N1 |
| K4 | El Knowledge de migraciones pedido es para SQL Server y `sqlcmd` (`KB/…Esqueletos.md:L50`; padre `L5`, `L32`), pero el Plan fija PostgreSQL. La alternativa para EF que nombra el padre no fue relevada (padre `L33-L35`) | F13; R1 §2 | N2 |
| K5 | Los ejemplos usan `EnsureCreated` y SQLite, pero el Plan pide estructura versionada en PostGIS | R2 §3; R3 §2; R1 §3 | N2 |
| K6 | Ninguna ficha relevó los Knowledge de migraciones; sólo los verifiqué por encabezados | este informe | N2 |
| K7 | SDD tiene tres versiones: panaversity, con cuatro fases y sin fuentes; Spec Kit, con spec → plan → tasks; y el material de LD, importado | R6, H1 y H2; R2 §6 | N8 |
| K8 | «Tradicionales»: el temario mezcla Scrum y disciplinas; el mapa usa «tradicional» como contraste; no hay guía tradicional y el Plan no nombra marco | `002` §1; R5 §1.4; R2 §3; R1 §7 | N7 |
| K9 | En el mapa falta el paso 6, el 4 está repetido, el «backlog vivo» se contradice y el Sprint Backlog no sigue la Scrum Guide | R5 §7 | N7 |
| K10 | Épica, historia e hito no están en la Scrum Guide, y cada uno tiene una sola fuente | R6 §4.2, H6 | N7 |
| K11 | En el mapa la pregunta encabeza; en el Profile va cuarta o al cierre | R5 §5 | N10 |
| K12 | Los ejemplos deben ser «obtenidos en la ejecución», pero la corrida es sin cómputo | R5 §5; `002` §5 | N10, NI |
| K13 | Los modelos usan otro dominio: reclamos municipales | R4 §4; R5 §5 | N10, N9 |
| K14 | La idea prevé MAUI sin conexión y tus; el Plan deja lo móvil al final; la idea no cita el Plan ni SigmaVial | R3 §4.5, §5; R1 §2 | NI, N4 |
| K15 | Mapas: Plan con Leaflet y QGIS; idea con mapa sin conexión y Mapsui; SigmaVial con ArcGIS; sin material | R1 §1–§3; R3 §4.5; R2 §3 | N9 |
| K16 | El Plan está en el corte T-22, con marcas «⚠ T-24» | R1 §7 | NI |
| K17 | Índice de LD y clon de LE atrasados; `Guides/RestAPI/` sin versionar | R2 §0, §6; R3 §8 | N3, N5 |
| K18 | Hay referencias rotas en `INPUTs/`, en el Profile y en el RuleSet | R4 §4; R5 §7 | N10 |
| K19 | No hay nivel declarado, y aparecen Kubernetes, mTLS y multiagente para noveles con 60 h | R4 §6; R1 §2 | N6, N3, N8 |
| K20 | UX, flujo de usuario y testing no tienen unidad en ningún temario | R4 §5 | N4, N5 |
| K21 | Los requisitos no funcionales no tienen valores | R1 §7 | N5 |
| K22 | Datos de SigmaVial reales: no se transcriben; stack de la Encuesta pendiente del PO | R1 §7; R3 §8 | NI |

## 5. Riesgos para la mesa

1. **Rellenar con conocimiento general** en N9, migraciones PostgreSQL y autorización por niveles. Se evita con «a construir», «SIN VERIFICAR» y URL con fecha (`002` §5).
2. **F14 no tiene voz de GIS ni de IA o SDD,** y el panel no se eleva (`002` §9). N8 y N9 se anclan a R6, a `Temario-Manejo-Mapas` o al Plan; el refutador ataca lo que no tenga ancla.
3. **Tomar los índices como verdad.** R2 y R3 se apoyan en índices y en un clon atrasado: abrir la guía o el código antes de citar.
4. **Presentar como real un ejemplo ilustrativo** (K12): usar las marcas de LD (R2 §4).
5. **Arrastrar el dominio de reclamos o datos reales de SigmaVial** (K13, K22): se copia el patrón, no el contenido.
6. **Elegir sin declararlo** el ciclo SDD, la versión de .NET o el motor de migraciones (K3, K4, K7). Cada elección va con su fuente.
7. **Desbordar el nivel novel** (K19): lo avanzado va como opcional, anclado a las 60 h.

## 6. Lo que revisé y está bien

1. Los tres focos y los cuatro derivados de F6 tienen núcleo propio (N1, N7, N8; N4, N5, N9), y cada núcleo convoca voces de F14.
2. `KB/Knowledge-Migraciones-SQL-Versionadas-Esqueletos.md` existe y declara «SQL Server 2019+, `sqlcmd`» (L50). El padre (`L28-L36`) lo presenta como una de dos realizaciones; la otra es para EF. Lo comprobé con `grep` y `sed` el 2026-12-06.
3. Las líneas del pedido citadas coinciden con R5 y R3: F6 en `001:L36`, F7 en `L38` y la idea en `L40`.

Sigue: mesa por núcleo (WF2) · presidencia
