| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | relevador de Lab-Documentos (R2) |
| Corrige | — |

# R2 — Base documental de Lab-Documentos

## Índice

0. Abreviaturas y estado del árbol
1. Qué es el repositorio y cómo se organiza
2. Catálogo de las guías existentes
3. Mapeo a los temas candidatos
4. Convenciones reutilizables
5. Lo que revisé y está bien
6. Huecos y contradicciones detectadas

## 0. Abreviaturas y estado del árbol

Las anclas son ruta desde la raíz del workspace (`/vm_ext/workspaces/workspace-dev`) y línea. Abreviaturas:

- `IDX/` = `LAB/Lab-Documentos/Lab-Documentos.Documentacion/ia-db/indexes/`
- `R/` = `LAB/Lab-Documentos/Lab-Documentos/` (repositorio principal)
- `README-IDX` = `LAB/Lab-Documentos/Lab-Documentos.Documentacion/ia-db/README.md`

El índice declara corte en `34929f2` (2026-11-15) (`README-IDX:L48`, `L119`). El árbol que revisé (sólo `ls`, `git log`, `git status`) está en `19fa5b9` (2026-11-27, PR #81), 8 commits después. Cambios desde el corte:

- Entraron `R/Guides/Media-File/Tus-Service/` (PR #81) y dos guías en `R/Guides/IA/Claude-Guide/` (PR #78).
- Los conocimientos K1–K8 de la capa de IA salieron del repo (commit `be986aa`, 2026-11-19); queda un `README.md` puntero. El índice los sigue describiendo (`IDX/09_IA-Layer-DotNet.md:L168`).
- Sin versionar (`git status`): `R/Guides/RestAPI/` y `R/Concepts/Framework-Concept/Docs/` (adonde se movieron los capítulos 00–08 y 99, borrados de la raíz de esa carpeta).

«Según IDX» es lo tomado de los índices; «comprobado», lo visto en el árbol.

## 1. Qué es el repositorio y cómo se organiza

**Qué es.** Un «corpus de guías de estudio» en Markdown, en español, sobre ingeniería de software con ejemplos .NET, producido con asistencia de agentes a partir de prompts versionados en el repo hermano `Lab-Documentos.Documentacion` (`README-IDX:L49-58`; `IDX/00_MASTER-INDEX.md:L16-20`). No es una aplicación. Varias guías traen laboratorios o demos ejecutables en contenedor, y hay compuerta de documentación propia (`docs-guard`).

**Volumen (según IDX, corte `34929f2`).** 1 757 archivos, 483 `.md`, 164 013 líneas de Markdown, 455 diagramas, 590 `.cs`, 28 `.razor` (`IDX/00_MASTER-INDEX.md:L24-26`). Stack: .NET 10, ASP.NET Core, Blazor, EF Core, MAUI (`L33-42`).

**Organización.**

- `R/Guides/` agrupa por categoría. Comprobado: `Arquitectura`, `Despliegue`, `Documentacion-Tecnica`, `Dot-NET-Arquitectura-Guide`, `GitFlow`, `IA`, `Media-File`, `Metodologia-Agiles`, `Metodologia-Entorno-Desarrollo`, `Otros`, `RestAPI`, `Testing`, `UX-UI-Design` y `README.md` (índice por categoría). El índice sólo conoce once (`IDX/00_MASTER-INDEX.md:L46-64`).
- `R/Concepts/Framework-Concept/`: guía conceptual con demo MAUI (`IDX/00_MASTER-INDEX.md:L66-70`).
- Base para IA: `README-IDX` y 14 índices `00`–`14` (`README-IDX:L3-8`).
- Los ejemplos viven dentro de cada guía; las suites E2E, en el repo hermano `LAB/Lab-E2E.WebBlazor` (existe; `IDX/07_Testing-E2E.md:L264`).

## 2. Catálogo de las guías existentes

Rutas relativas a `R/`. Estado: el declarado en frontmatter o cabecera, según IDX salvo «comprobado».

| Tema | Ruta | Qué cubre | Nivel o estado | Ejemplos asociados |
| --- | --- | --- | --- | --- |
| Documentación técnica (guía madre) | `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/` | 28 tipos de documento en 7 familias; series de ágiles, arquitectura, UX y SDD (`IDX/01_Documentacion-Tecnica.md:L38-55`, `L99-112`) | `vigente`, revisada 2026-07-18; sin versión | Ninguno ejecutable |
| Sistema documentador SDEI | `Guides/Documentacion-Tecnica/Sistema-De-Documentacion-E-Integracion/` | Cuerpo `SDEI`, `TEM-01`…`TEM-07` (incluye `TEM-07-Marco-SDD.md`), libro DocsAsCode (`IDX/12_Sistema-Documentador-SDEI.md:L1-10`, `L79`) | `2.0.0-borrador.2` | `Examples/MovilidadUrbana-Mini-Demo/` (comprobado) |
| Informe de solución | `Guides/Despliegue/Documentacion-Informe-Despliegue/` | Informe de arquitectura y despliegue, con plantilla (`IDX/02_Informe-de-Solucion.md:L1-12`) | `vigente`, 2026-07-21 | Sin código |
| Organización, estilo y patrones .NET | `Guides/Arquitectura/Organizacion-Estilo-Patrones-Codigo/` | Servicios, soluciones, capas, nomenclatura, estilo, patrones de endpoint y de datos (`IDX/03_Organizacion-Codigo-NET.md:L39-83`) | `vigente`, 2026-07; sin versión | Sólo fragmentos ilustrativos (`IDX/03…:L284`) |
| Estilo de REST API | `Guides/Arquitectura/Organizacion-Estilo-Rest-API/` | Recursos, versionado, seguridad, OpenAPI, implementación .NET (`IDX/04_Diseno-REST-API.md:L1-12`) | `vigente`, 2026-07-20 | Bloques en los `.md` y plantillas (`IDX/04…:L262-282`) |
| REST con JWT para principiantes | `Guides/RestAPI/RestAPI-Guide.md` (comprobado; fuera de IDX) | HTTP, REST, JWT desde cero y ejemplo de tres servicios (`R/Guides/RestAPI/RestAPI-Guide.md:L17-44`) | `GUIA-RESTAPI-JWT` 1.0.0 `borrador`, 2026-11-24 (`L1-15`) | `Guides/RestAPI/Ejemplos/RestApiJwt/` (`Auth`, `Api`, `Client`, `capturas/`; comprobado) |
| Arquitectura .NET por capas | `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` | Clean con vocabulario DDD, DI, EF Core, API, clientes; anexos A–E (`IDX/05_Arquitectura-NET-y-Laboratorio.md:L55-83`) | `GUIA-NET-ARQ` 2.5.0 `vigente`, para quien se inicia (`R/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md:L1-12`) | `Examples/Dot-NET-Arquitectura-Lab/` con `MyProject/`, `Variantes/`, `Conceptos-DI/`, `capturas/`, `lab.sh` (comprobado) |
| Guía interactiva, microservicios, archivos | `Guides/Dot-NET-Arquitectura-Guide/` (`Interactive-Activities/`, `Microservicios-Guide.md`, `Manejo-Archivos-Guide.md`) | Taller «La Estancia»; microservicios; archivos y video (`IDX/05…:L21-33`) | Interactiva 0.4.0 en construcción; las otras sin frontmatter | `Interactive-Activities/LaEstancia/` |
| Subas reanudables con tus | `Guides/Media-File/Tus-Service/Tus-Net-Service-Devel-Guide.md` (comprobado; fuera de IDX) | Protocolo tus, servidor, clientes, contenedor, producción; 9 secciones (`R/Guides/Media-File/Tus-Service/Tus-Net-Service-Devel-Guide.md:L1-60`) | Sin frontmatter; para quien programa C# (`L3-6`) | `Demos/` con `TusDemo.Web`, `TusDemo.ClienteConsola`, `Dockerfile`, `compose.yaml`, `scripts/probar.sh` (comprobado) |
| Entorno reproducible | `Guides/Metodologia-Entorno-Desarrollo/Metodologia-Entorno-Desarrollo-Guide.md` | Codificación, toolchain, dependencias, contenedores, procedencia, compuertas (`IDX/06_Metodologia-Entorno-Desarrollo.md:L29-50`) | `GUIA-ENT-DEV` 1.1.0 `vigente` | `Examples/N0…N8`, `A-plantillas` (comprobado; `IDX/06…:L169-189`) |
| E2E y pruebas | `Guides/Testing/Lab-E2E.WebBlazor-Guides/` (vigente); `Guides/Testing/E2E-Guide/` (vieja) | E2E con Playwright, método superficie-promesa-estado, `Test-Guide` (`IDX/07_Testing-E2E.md:L47-100`) | `E2E-00`…`E2E-04` vigentes (`L52-58`) | Código fuera del repo, en `LAB/Lab-E2E.WebBlazor` (`IDX/07…:L262-275`) |
| Ramas, Actions, DevOps | `Guides/GitFlow/`, `Guides/Despliegue/GitHub-Action-Guide/`, `Guides/Despliegue/DevOps-Guide/` | `main` + `release/x.y`, GitFlow y GitHub Flow, Actions, DORA, NuGet (`IDX/08_Ramas-CI-CD-y-DevOps.md:L26-46`) | `GF-GUIA`, `GHA-00` vigentes; DevOps importado (`L48-65`) | `Estandares-Modelo-Ramas-Guide/Anexos/workflows/*.yml` (`IDX/08…:L50-56`) |
| Capa de IA en .NET y diseño conversacional | `Guides/IA/Dot-Net-Integration-AI-Layer-Guide/` | `IChatClient`, RAG, herramientas, MCP, pruebas (`IDX/09…:L31-46`) | Libro .NET 1.2.0; conversacional 1.6.0 | `Examples/01…17`, `Demos/MovilidadUrbana.Asistente/` (comprobado; `IDX/09…:L202-236`) |
| Modelos de IA, SDD, agentes | `Guides/IA/IA-Model/`, `SDD-Guide/`, `references/` | Modelos `IAM-`, SDD en tres niveles, prompting Claude-Copilot, perfiles `AG-xx` (`IDX/10_IA-Modelos-SDD-Agentes.md:L30-75`) | `IA-Model` generada 2026-11-07; SDD importado, «Activo» 1.0 (`L61`) | `IA-Model/Examples/` (comprobado) |
| Claude Code | `Guides/IA/Claude-Guide/` (comprobado; fuera de IDX) | Reglas, memoria, skills, MCP, metodologías de conocimiento (`R/Guides/IA/Claude-Guide/General-Guide.md:L1-10`) | Sin frontmatter | Ninguno |
| Ágiles y UX/UI/DX | `Guides/Metodologia-Agiles/Scrum-Guide/`; `Guides/UX-UI-Design/UX-UI-Guide/` | Scrum y Jira; marco UX/UI/DX (`IDX/11_Agiles-UX-y-Seguridad.md:L27-47`, `L153-196`) | Importados, abril 2026, sin `doc_id` | Backlogs en `Estudio-Guide.md` (`IDX/11…:L238-249`) |
| Framework Concept (MAUI híbrida OTA) | `Concepts/Framework-Concept/` | App MAUI con Blazor WASM firmado y offline (`IDX/13_Framework-Concept.md:L1-9`, `L65-94`) | v1.0.0 `borrador` (comprobado, `Developer-Guide.md:L1-12`) | `Demo/` con contenedor y CI `fw-ok` (comprobado; `IDX/13…:L154-200`) |

## 3. Mapeo a los temas candidatos

| Tema | Lo que hay (rutas bajo `R/`) |
| --- | --- |
| Plataforma .NET, DI y ciclo de vida | Hay, repartido. DI y composition root: `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` §2 y `Examples/Dot-NET-Arquitectura-Lab/Conceptos-DI/` (`IDX/05…:L209`). Tabla de los tres ciclos de vida (Singleton, Scoped, Transient): `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md:L459-463` (comprobado). SDK, `.slnx`, `Program.cs`: `Guides/RestAPI/RestAPI-Guide.md` §4. No hay guía dedicada sólo a la plataforma. |
| Arquitectura Clean | Hay: `Guides/Dot-NET-Arquitectura-Guide/` (guía y laboratorio L00–L24) y `Guides/Arquitectura/Organizacion-Estilo-Patrones-Codigo/` (`FAM-INT`, `TEM-CAPAS`). El corpus advierte: «Clean Architecture no es estándar de Microsoft»; `dotnet new` no genera ninguno de esos modelos (`IDX/03_Organizacion-Codigo-NET.md:L22-25`). |
| EF y migraciones / scripts SQL | Parcial. EF Core con SQLite en el laboratorio (`IDX/05…:L205`). Migraciones sólo como texto: `dotnet ef migrations add` y cuándo aplicarlas en `Guides/Arquitectura/Organizacion-Estilo-Patrones-Codigo/60-Patrones-de-Codigo/Patrones-de-Acceso-a-Datos.md:L162-164`; riesgo de `Database.Migrate()` en producción en `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/50-Operativa/Deployment-Guide.md:L200`, `L331`. Los ejemplos de IA usan `EnsureCreated` (`Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Examples/_Comun/MovilidadUrbana.Persistencia/DatabaseInitializer.cs`). Archivos `.sql` en `Guides/` y `Concepts/`: no hay (`find`). Sin guía de migraciones ni de scripts SQL. |
| REST/Web API y autenticación | Hay, el tema mejor cubierto: `Guides/RestAPI/RestAPI-Guide.md` (principiantes, JWT, 3 servicios); `Guides/Arquitectura/Organizacion-Estilo-Rest-API/` (`70-Seguridad-y-Robustez/`, `80-Implementacion-en-NET/`); OIDC + PKCE en `Concepts/Framework-Concept/` (`IDX/13…:L82`). |
| Blazor, MAUI y diseño de interfaz | Blazor: `Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/` (enfocada en probarlo) y la página `Guides/Media-File/Tus-Service/Demos/src/TusDemo.Web/Components/Pages/Home.razor`. MAUI: `Concepts/Framework-Concept/` y `Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Pruebas-De-Interfaz-Por-Pantalla.md`. Diseño: `Guides/UX-UI-Design/UX-UI-Guide/` y `95-Transversales/UX-UI-y-Flujo-de-Usuario.md` de la guía madre (`IDX/01…:L53`). Sin guía de iniciación a Blazor ni a MAUI. |
| Testing | Hay: E2E y método en `Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/`; `Test-Guide/` con unitarias, integración de API con `WebApplicationFactory` y MAUI con Appium (`IDX/07…:L76-81`, `L262-275`); `DOC-TESTPLAN` y `DOC-TESTCASES` en la guía madre (`IDX/01…:L52`). Las suites están fuera del repo. |
| Contenedores y CI/CD | Hay: `Guides/Metodologia-Entorno-Desarrollo/` §8 y `Examples/N5-entornos-en-contenedores/`; `Guides/Despliegue/GitHub-Action-Guide/`; `Guides/GitFlow/Estandares-Modelo-Ramas-Guide/`; `Dockerfile` y `compose.yaml` en `Guides/Media-File/Tus-Service/Demos/`; `Concepts/Framework-Concept/Demo/`. |
| Mapas y GIS | No hay. Un `grep` de GIS, Leaflet, OpenLayers, MapLibre, PostGIS, GeoJSON y NetTopologySuite en `Guides/` y `Concepts/` da una sola coincidencia: GeoJSON como formato recomendado por una guía de industria (`Guides/Arquitectura/Organizacion-Estilo-Rest-API/90-Guias-de-la-Industria/Zalando-y-otras.md:L125`). |
| Metodologías ágiles o tradicionales | Ágiles: hay (`Guides/Metodologia-Agiles/Scrum-Guide/`; serie `80-Metodos-Agiles/` de la guía madre, `IDX/01…:L51`). Tradicionales: no hay guía; sólo el ciclo en cascada como contraste (`Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/80-Metodos-Agiles/Manifiesto-y-Documentacion.md:L41`). |
| SDD con IA | Hay: `Guides/IA/SDD-Guide/` (`References.md` lista URL de `agentfactory.panaversity.org`, `IDX/10…:L61-64`); `Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/Spec-Driven-Development.md` (`DOC-SDD`); `…/Sistema-De-Documentacion-E-Integracion/TEM-07-Marco-SDD.md`; `Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/Template-SDD-Aplicado.md`. Lo importado es de abril de 2026. |

## 4. Convenciones reutilizables

- **Frontmatter YAML**: `doc_id`, `doc_type`, `version`, `status`, `origin`, `confidence`, `owner`, `last_review`, `audience`, `prerequisites`, `related` (comprobado en `R/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md:L1-12` y `R/Guides/RestAPI/RestAPI-Guide.md:L1-15`). Norma en `R/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/00-Marco-de-Referencia/Convenciones.md:L40`.
- **Documento temático**: resumen ejecutivo, definición (qué es, qué no es), aplicación por escenario y contexto, ejemplos, preguntas guía, criterios de calidad y antipatrones, anexo con plantilla (`IDX/01_Documentacion-Tecnica.md:L114-122`). Igual en Framework Concept (`IDX/13…:L92`).
- **Guía larga**: `00-Marco → 01-Mapa → NN-Familia → 99-Anexos`; los `doc_id` son únicos sólo dentro de cada guía (`README-IDX:L60-62`, `L98-99`).
- **Capítulo para principiantes** (el modelo más cercano al pedido): «Qué se aprende» y «Qué se necesita» al abrir, «Puntos clave» al cerrar, fragmentos rotulados `[Compilado: ruta, l. x–y]`, `[Capturado: …]`, `[Fragmento ilustrativo: motivo]`, «Criterio de esta guía», «No verificado» (`R/Guides/RestAPI/RestAPI-Guide.md:L45-47`, `L144-167`). `GUIA-NET-ARQ` pone «Respuesta:» en negrita primero y cierra con «¿cuándo no aplica?» (`IDX/05…:L80`): es la forma de pregunta y respuesta que pide el caso.
- **Marcas de evidencia**, distintas por guía: `[E]/[V]/[F]/[C]` en E2E (`IDX/07…:L38`), `NO VERIFICADO`/`NO EJECUTADO` en IA (`IDX/09…:L28-29`).
- **Laboratorios**: pasos numerados con salida literal versionada y SDK fijo en contenedor (`IDX/05…:L196-218`).

## 5. Lo que revisé y está bien

1. Las rutas marcadas «comprobado» existen en el árbol actual (`ls`).
2. La ausencia de GIS y de `.sql` está comprobada con `grep` y `find` en el árbol.

## 6. Huecos y contradicciones detectadas

- **Índice atrasado frente al árbol.** Faltan `Guides/Media-File/`, `Guides/RestAPI/`, `Guides/IA/Claude-Guide/` (IDX la trata como nota suelta, `IDX/10…:L26`) y `Framework-Concept/Docs/`; sobran K1–K8. 
- **Árbol con cambios sin versionar** (`Guides/RestAPI/`, `Framework-Concept/Docs/`): no verifiqué si es un movimiento en curso; confirmar antes de citar esas rutas.
- **Cobertura ausente o parcial:** EF, migraciones y SQL; mapas y GIS; metodologías tradicionales; iniciación a Blazor y MAUI.
- **«Estándar de Microsoft» y Clean:** el corpus dice que no lo es (`IDX/03…:L22-25`), lo que choca con la frase del pedido.
- **Enlaces rotos:** el índice mide cientos entre guías (76, 57, 39; `IDX/00_MASTER-INDEX.md:L197`); no los comprobé. `Guides/Testing/E2E-Guide/` es copia vieja (`IDX/07…:L52-58`).
- **Material importado** (SDD, Scrum, UX, DevOps) sin `doc_id` ni prompt: no darlo por vigente sin mirar fecha (`IDX/00_MASTER-INDEX.md:L203`).
- **SIN VERIFICAR:** no leí ninguna guía completa. El catálogo se apoya en los índices, que `README-IDX:L97` declara «no fuente de verdad», y en comprobaciones puntuales (encabezados, `grep`). Lo marcado «según IDX» queda sin verificar contra su fuente. No leí `LAB/Lab-E2E.WebBlazor`.

Sigue: segmentación en núcleos · segmentador
