# Base técnica del repo de guías — informe del constructor (fase 1137, etapa 0)

Carta: `EXP2/evidencia/013-carta-base-tecnica.md` §1. Rama local `construccion/base-tecnica` en `RG/`, desde `main` (`b54d991`), sin push.

## 1. Los archivos y su fuente

| Archivo | Contenido | Fuente |
| --- | --- | --- |
| `global.json` | SDK `10.0.403`, `rollForward: latestFeature`, sin preliminares | `ART:L1226` (§5.6.1: «.NET SDK 10.0.403»); `ART:L643` (T-N1.1.1). `ART` no fija `rollForward` para 10.0.403: va `latestFeature`, el de la carta, declarado. La PoC de la guía 7 usa 10.0.400 con `latestPatch` (`ART:L1288`): un solo `global.json` para la 6 y la 7 era SIN VERIFICAR y queda medido abajo para el SDK, no para MAUI |
| `Directory.Packages.props` | `ManagePackageVersionsCentrally` y 22 `PackageVersion`, un grupo por sección con su comentario y fecha | `ART:L229` (regla); `ART:L779-L786` (EF Core 10.0.12, Npgsql y NTS 10.0.3, Mapperly 4.3.1); `ART:L958-L967` (Playwright.NUnit 1.62.0, NUnit 4.3.2, Mvc.Testing 10.0.11, bunit 2.15.2, Testcontainers 4.17.0); `ART:L1061` (OllamaSharp 5.5.0); `ART:L1226` (MEAI, MEAI.OpenAI y Evaluation 10.11.0, Agents.AI 1.26.0, MCP 2.3.0, OpenTelemetry 1.20.1, SemanticKernel 1.81.0, Anthropic 13.18.0 candidata); `ART:L1288` (Maui.Controls 10.0.20, WebAssembly 10.0.11, EF Core Sqlite 10.0.11) |
| `Ejemplos/Ejemplos.sln` | Sin proyectos; 9 carpetas de solución, `00-Comun` anidada en `04-Agentes`; CRLF y BOM | `PLAN:L341-L343`, `PLAN:L369`; nombres 02, 03 y 05 de `DEV:L368-L379` |
| `Ejemplos/<carpeta>/.gitkeep` | Las mismas 9 carpetas en disco | `PLAN:L369` |
| `Ejemplos/README.md` | Título, índice, cómo se abre, cómo se corre, carpetas y la tabla vacía del catálogo | `PLAN:L341`; `DEV:L421` |
| `.gitattributes` | `* text=auto`; `*.sln text eol=crlf`; `*.cs text diff=csharp` (nativo); `*.sh eol=lf`; `*.cmd`, `*.bat`, `*.ps1` con CRLF; `*.png` y otros binarios | `PLAN:L330`; `ART:L1319` (T-N6.3.2) |
| `tools/laminas/.gitkeep` | La carpeta | `PLAN:L330` |
| `Ejemplos/SALIDA-base-tecnica.md` | La salida, la evidencia (G2) | Carta §1 |

**Preguntas abiertas, con la versión de referencia y el comentario «pregunta abierta, la resuelve el piloto»:** P-ENM-D.1 (`ART:L1632`), P-ENM-A.3 (`ART:L1630`) y P-NODE.1 (`ART:L1634`, como comentario: Node no es NuGet). **Lo que no es `PackageVersion`:** `dotnet-ef` 10.0.12 va a un manifiesto de herramientas, A CONSTRUIR. Python, `langchain-ollama` y Ollama van como comentario. **Fuera de alcance:** Scalar, NTS directo, QGIS, Docker y Actions siguen SIN VERIFICAR (`ART:L229`, E-1). Fijarlos pide fuente oficial, y la carta no lo autoriza.

**Decisión declarada:** `Microsoft.EntityFrameworkCore.Sqlite` va en 10.0.11 (`ART:L1288`), no en la 10.0.12 del laboratorio (`ART:L783`, columna de referencia). El conflicto queda comentado.

## 2. El commit

`e822ddf3040ae3f21bdec1bfbed4ee60621da9a0`, autor `Claude <noreply@anthropic.com>`, 16 archivos y 351 líneas, con `Co-Authored-By`. Es un solo commit, con la salida adentro. `git ls-files --eol`: la solución queda `i/lf w/crlf`. Antes del commit, un grep no encontró rutas del workspace, hosts, PushDispatch ni MyAI.

## 3. El turno

**Turno 858,** perfil prioritario, 2 CPU y 4 GB, activo al pedirlo, sin cola. Cerrado como «terminado». Duró **77 s**, de 19:11:14 a 19:12:31 (-03:00), y 44 s fueron del restore. Corrió un solo contenedor, sin reintento.

## 4. Resultado de la sonda

- `dotnet --version` desde `/tmp/rg`: **10.0.403**.
- `dotnet sln … list`: «No projects found in the solution.», rc 0. `dotnet build`: **0 errores**. El aviso «Unable to find a project to restore!» es el esperado sin proyectos. El aviso de workloads no afecta.
- **Las 22 versiones existen:** ninguna da NU1101 ni NU1102, y las 22 están en la caché.
- **El restore falla, rc 1, con NU1605:** `bunit` 2.15.2 pide `Microsoft.AspNetCore.Components.WebAssembly` ≥ 10.0.13, y la guía 7 fija 10.0.11 (`ART:L958-L967` contra `ART:L1288`).
  - Sólo falla un proyecto que referencie los dos paquetes. Los de la guía 2 traen la 10.0.13 de forma transitiva.
  - No cambié la versión, porque `ART` la fija. Lo anoté en `Directory.Packages.props` como pregunta abierta para el piloto.
  - El comentario se agregó después de la corrida y no cambia ninguna versión.
- **SALIDA:** se omitieron las tres líneas del lanzador (host y carga). Este informe guarda sus datos.

Sigue: revisión · revisor de la base técnica
