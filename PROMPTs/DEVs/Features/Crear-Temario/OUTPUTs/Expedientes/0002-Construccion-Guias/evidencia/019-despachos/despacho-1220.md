# Despacho de la fase 1220 (anexo de la carta 019) — G4-b, la guía 4 con modelo

- Pieza: 04-Agentes. TR = BR/Guias/04-Agentes/Trazado.md (TR-G4). Es la segunda parte de la guía 4: la 1152 escribió U-N11.1 (con el hueco de T-N11.1.1), U-N11.2, U-N11.3 y U-N11.5, con EJ-N11.8, EJ-N11.9 y EJ-N11.13 a EJ-N11.15. Leé su despacho (019-despachos/despacho-1152.md), que vale aquí en todo lo que este no cambie.
- **Lo que hace esta fase, en tres unidades:**
  1. **«U-N11.4»** (frameworks para construir agentes con código), con EJ-N11.10 (LangChain, Python), EJ-N11.11 (Agents SDK, Python) y EJ-N11.12 (Agent Framework, C#, con SK al lado). La apertura presenta EJ-N11.9 (00-Comun, de la 1152). EJ-N12.14 (E, AIX/14) se cita.
  2. **«U-N11.6 con EJ-N11.16»:** el ejemplo común y el contraste. EJ-N11.16 (`04-Agentes/Comparacion.md`) sale de las seis `SALIDA.md`: EJ-N11.10 a EJ-N11.12 de esta fase, y EJ-N11.13 a EJ-N11.15 de la 1152.
  3. **«El hueco de T-N11.1.1 en U-N11.1»:** la lectura de la `SALIDA.md` de EJ-N11.12 como corrida marcada, sin código ni nombre de marco, con «se arma en T-N11.4.3» (TR §3). La mesa reemplaza sólo ese bloque de U-N11.1, con Edit, sin tocar el resto: es una excepción a la regla 2 de la carta 019.

  **El orden lo hace cumplir el workflow:** la unidad 2 y la 3 empiezan cuando terminó el ejecutor de la unidad 1. Sus ejecutores no corren el modelo: leen las `SALIDA.md`.
- **El servidor Ollama local es el de la G6-0** (fase 1219): RG/Ejemplos/06-Capa-IA/EJ-N12.25-Tres-Proveedores/servidor-local/. Leé su `README.md` y su `SALIDA.md`, y la sección T-N12.3.5 (BR/Guias/06-Capa-IA/U-N12.3.md), a la que la apertura de U-N11.4 remite por ancla (`#t-n12-3-5`) sin repetirla.
  - Se levanta con su compose, con un solo turno: `select * from infra.pedir_turno_perfil('prioritario','workspace-dev-9d',189,4,8,now()+interval '90 minutes','1220 G4-b modelo')`, después `docker compose -p guias-ia up -d` desde esa carpeta, y al final `docker compose -p guias-ia down` (**sin `-v`: el volumen `guias-ia-modelos` con `qwen3.5:4b` queda para la 1154**) e `infra.cerrar_turno(<id>)`.
  - El modelo ya está descargado; no se descarga otro.
  - La API está en `http://127.0.0.1:11435`: la nativa en `/api/…` y la compatible en `/v1/…`.
- **Lo que midió la G6-0 y hay que respetar:**
  - genera a 4,2 a 4,4 tokens por segundo en CPU y atiende **un pedido por vez**;
  - **sin limitar el razonamiento, `qwen3.5:4b` gasta todos los tokens en pensar y devuelve el contenido vacío.** Cada ejemplo lo limita (por la API nativa, sin pensamiento; por `/v1`, el esfuerzo de razonamiento bajo o nulo que acepte) y lo dice en su `README.md`;
  - las llamadas a herramientas funcionan (`finish_reason: tool_calls`).

  Por eso los tres ejemplos de la unidad 1 corren **en serie**, en la misma sesión del compose, con prompts cortos y un tope de tokens. Las salidas largas se recortan en `SALIDA.md`, con «…».
- **Proveedores:** sin claves. La P-4 (Gemini y Claude) no tiene respuesta, así que todo corre contra el servidor Ollama local. EJ-N11.11 usa el Agents SDK contra el `/v1` local, con `OpenAIChatCompletionsModel` y `set_tracing_disabled()` (`Propuestas-Prerrequisitos-B.md`, fila de EJ-N11.11). Si no anda, `SALIDA.md` queda SIN VERIFICAR con BLOQUEO, sin pedir una clave. PN-1: el Claude Agent SDK sólo se menciona. PN-4: MAF con la forma de SK al lado.
- **Imágenes** (todas en i9dev): `python:3.13.18-slim` (`sha256:168d3a5d…`), `mcr.microsoft.com/dotnet/sdk:10.0.403`, y las del compose (`ollama/ollama:0.40.11` y `nginx:1.27.5-alpine`). No se trae ninguna otra.
  - **Paquetes,** con versión exacta: los de ART §5.4.1, «Versiones» (langchain, langgraph, langchain-ollama 1.2.0, openai-agents; Microsoft.Agents.AI, Microsoft.SemanticKernel y Microsoft.Extensions.AI). Si una no existe, la estable vigente con su fecha. Los paquetes de NuGet van a RG/Directory.Packages.props.
  - **Los contenedores** de los ejemplos llegan al gateway por la red del compose o por el host (`host.docker.internal` con `--add-host`), no por una dirección fija.
- **Carpetas:** RG/Ejemplos/04-Agentes/01-LangChain/, 02-Agents-SDK/, 03-Agent-Framework/ y Comparacion.md, sin id en el nombre (TR §9). El id va en el README y en el proyecto C#.
- **La regla del largo:** las 13 líneas de la carta 026 §3. Cada pregunta guía lleva su pista, y cada paso que se manda reproducir, su orden.
- **Al terminar no queda nada encendido:** cada ejecutor corre `docker ps --filter name=guias-` y frena lo suyo. El volumen del modelo queda.
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-/PN-/AJ-). En SALIDA.md, la orden se escribe como la correría el lector, y el turno va en las notas. Para la IA se dice «servidor Ollama local» o «tu ecosistema de IA local».
- La revisión aplica G4 como lectura crítica (PP-2).
- Cotejo con TR §3 y §8 (presidencia, 9/12 09:3x):
  - U-N11.4: EJ-N11.10, EJ-N11.11 y EJ-N11.12 (AC, esta fase), EJ-N12.14 (E) y EJ-N11.9 (AC, de la 1152, presentado en la apertura);
  - U-N11.6: EJ-N11.9 por id, EJ-N11.16 (AC, esta fase) y EJ-N11.10 a EJ-N11.12 frente a EJ-N11.15;
  - U-N11.1: el hueco de T-N11.1.1 con la `SALIDA.md` de EJ-N11.12.

  TR §8 pide U-N11.4 y U-N11.5 antes de EJ-N11.16 y U-N11.6: U-N11.5 es de la 1152, de la que esta fase depende.

**Aviso de la presidencia (9/12 11:22), tras cerrar la 1152 (commit `23a8c99`):** EJ-N11.14 (Agent OS) queda en la etiqueta `v3.0.0` que fija el trazado. Su instalador lee `profiles/<perfil>/standards/`, y el perfil por defecto no trae estándares (tampoco en `main`, `e892e61`): la instalación no copia ninguno. **No es una falla del ejemplo:** el texto cuenta lo que hace la herramienta tal como salió de la corrida (los estándares los escribe el equipo). En `Comparacion.md` (EJ-N11.16) se dice así, y no como «no funciona».
