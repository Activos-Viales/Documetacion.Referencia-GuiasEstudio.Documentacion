# Despacho de la fase 1152 (anexo de la carta 019)

- Pieza: 04-Agentes. TR = BR/Guias/04-Agentes/Trazado.md (TR-G4). La guía 4 se parte en dos fases (Integracion-2/Propuestas-Prerrequisitos-B.md, filas 7 y 8):
  - **esta, la 1152, «sin modelo»:** U-N11.1 (T-N11.1.1 con hueco), U-N11.2, U-N11.3 y U-N11.5, con EJ-N11.8, EJ-N11.9 y EJ-N11.13 a EJ-N11.15;
  - **la 1220, «con modelo»:** EJ-N11.10 a EJ-N11.12, el hueco de T-N11.1.1, U-N11.4, EJ-N11.16 y U-N11.6, sobre el servidor Ollama local de la G6-0.

  Aquí nada corre contra un modelo. Si un ejemplo de esta fase lo pide (EJ-N11.9 incluido), escribís BLOQUEO, y pasa a la 1220.
- Archivos: BR/Guias/04-Agentes/U-N11.k.md, uno por unidad. Notas en BR/Guias/04-Agentes/Notas/.
- Plantilla: PL 0.4 (fase 1216), con las reglas de la carta 019 §5. Lo que TR fija por parte (§3, «Por sección»):
  - parte 2: la pregunta identificadora de ART §5.4.1;
  - parte 3: E3 a E6 «No aplica: la guía 4 trabaja sin la aplicación»; en C1, el B frente a C de la «Metodología»;
  - parte 5: el reparto de las «Guías»;
  - en U-N11.5, las seis preguntas de marco, repartidas como propone TR §10.
- **La regla del largo:** las 13 líneas de la carta 026 §3 (EXP2/evidencia/026-carta-regla-del-largo.md), que leés entera. Rigen sobre la carta 019 donde choquen. Cada pregunta guía lleva su pista (línea 10), y cada paso que se manda reproducir, su orden (línea 11).
- DET = CT/ARTIFACTs/Temas/ (el documento de detalle del núcleo 11, si existe; si no, ART §5.4.1); N = CT/OUTPUTs/Bitacoras/Nucleos/11-Agentes-Orquestacion-Skills-Memoria.md (N11 1.1). DEV, ISDD, N11 y ART por línea son notas de trazado: no van como cita en la guía, que ancla en LD/ (Lab-Documentos, público, @ 19fa5b9) o en una URL oficial con fecha (PLAN §5.7; TR línea 12).
- **Fuentes:** AIX/, GIA/, AIL, CG-GEN y CG-MET están en Lab-Documentos, público (VIS, filas 10, 71, 72 y 76): se citan con su revisión. Lo que venga de un conocimiento de IA.Knowledge.Base no se nombra (PLAN §5.7). Para la IA se dice «servidor Ollama local» (ENM-F F-1).
- **De otras guías, ya escrito:** U-N1.0 y U-N1.5 (guía 1, BR/Guias/01-Arquitectura-NET-Clean/) y U-N6.2 (complemento de Entorno). T-N12.3.5 todavía no está escrita (la G6-0 espera la P-1). Esta fase no la necesita: la apertura de U-N11.4 que la remite es de la 1220. Las remisiones a U-N8.1, T-N8.2.1, T-N12.3.4 y T-N12.5.2 van por ancla (`#t-n12-3-5`…), con un resumen de una línea, sin escribir lo que no existe (TR §8).
- **Imágenes, traídas a i9dev el 9/12 con turno** (INFRA: runtime oficial de versión fija):
  - `python:3.13.18-slim`, `python@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7`;
  - `node:26.14.0-slim`, `node@sha256:0266f6c9d930c7e62881a56f737231ea23fc02b0e96703da0784a09032f71389` (P-NODE.1: Node 26 en la guía 4 y 22 en la guía 1, cada una en su carpeta);
  - `mcr.microsoft.com/dotnet/sdk:10.0.403`, si un ejemplo lo pide.

  No se trae ninguna otra imagen. Los paquetes van con versión exacta: bmad-method 7.2.1 (npm, etiqueta v7.2.1 de BMAD-METHOD), Agent OS v3.0.0 (etiqueta del repo público) y lo que pida EJ-N11.9, con su fecha. Todo `docker run` va con Gestion/herramientas/infra-db/correr-con-turno.sh.
- **Carpeta de ejemplos:** RG/Ejemplos/04-Agentes/, con carpetas sin id (TR §9) y el id en el README: 00-Comun/ (EJ-N11.9), 04-BMAD/ (EJ-N11.13), 05-Agent-OS/ (EJ-N11.14), 06-Agent-Skills/ (EJ-N11.15, una carpeta por skill: consultar y registrar) y 07-Skill-Del-Caso/ (EJ-N11.8). Los de AIX/ se citan por ruta y revisión, sin copiar.
- **Quién construye qué, y el orden:**
  - el ejecutor de U-N11.3 construye EJ-N11.8: una skill propia del caso que redacta una historia de usuario con «dado, cuando, entonces», ILUSTRATIVO (TR §9), con el formato de https://agentskills.io/specification;
  - el ejecutor de U-N11.5 construye primero EJ-N11.9 (00-Comun: datos ILUSTRATIVOS, enunciado y verificación, sin modelo) y después EJ-N11.13 a EJ-N11.15. Como T-N11.5.3 contrasta EJ-N11.8 con la especificación, el workflow hace que empiece cuando terminó el de U-N11.3;
  - los ejecutores de U-N11.1 y U-N11.2 no construyen: verifican la ruta y la revisión de los E (EJ-N12.8, EJ-N11.1, EJ-N12.11, EJ-N12.12) y corren sólo los que no tengan salida registrada y no pidan modelo.
- **Lo que pide suscripción** (una sesión de Claude Code, por ejemplo) no se corre como motor: se estudia por su SALIDA.md (TR §3, «Modelo»). EJ-N11.13 y EJ-N11.14 capturan la instalación y los archivos que generan, no una sesión.
- **El hueco de T-N11.1.1:** la lectura de la SALIDA.md de EJ-N11.12, que es de la 1220. El texto deja la línea de estado del ejemplo («A CONSTRUIR: se completa con su corrida») y no predice nada (M5; carta 026, línea 8).
- En RG/ no va nada de la bitácora (fases, turnos, sesiones, ids K-/P-/PN-). En SALIDA.md, la orden se escribe como la correría el lector, y el turno va en las notas. Ningún secreto ni clave en RG/.
- PN-1 (Agents SDK = el de OpenAI; Claude Agent SDK, sólo mención) y PN-4 tocan U-N11.4, de la 1220.
- La revisión aplica G4 como lectura crítica, con el umbral PROPUESTA (PP-2): no aprueba ni rechaza.
- Cotejo con TR §3 y §8 (presidencia, 9/12 08:1x). Ejemplos por capítulo:
  - U-N11.1: EJ-N12.8 (E, AIX/08, presenta T-N11.1.2); EJ-N11.12 (AC, sólo su SALIDA.md, en la 1220: hueco);
  - U-N11.2: EJ-N11.1 (E, texto de CG-GEN), EJ-N12.11 (E, AIX/11) y EJ-N12.12 (E, AIX/12);
  - U-N11.3: EJ-N11.2 (E, texto de CG-MET), EJ-N11.8 (AC, esta fase), EJ-N12.13 (E, AIX/13) y EJ-N11.15 nombrado en una línea;
  - U-N11.5: EJ-N11.13, EJ-N11.14 y EJ-N11.15 (AC, esta fase), EJ-N11.8 contrastado, y EJ-N11.9 (AC, esta fase, presentado en la 1220 en la apertura de U-N11.4).
- **Al terminar no queda nada encendido.** Cada ejecutor, antes de su texto final, corre `docker ps --filter name=guias-` y frena lo que haya levantado (`docker stop`, `docker compose down`). Su nota lo dice en una línea. Una base que necesita otra fase no queda prendida: la otra fase la levanta de nuevo desde el ejemplo.
