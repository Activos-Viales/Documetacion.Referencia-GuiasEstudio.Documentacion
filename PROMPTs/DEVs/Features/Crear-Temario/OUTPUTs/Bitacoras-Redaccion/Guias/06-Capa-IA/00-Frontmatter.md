---
doc_id: guia-06-capa-ia
doc_type: study-guide
title: "Guía 6 · Capa de IA y aplicaciones conversacionales"
version: 0.2.0
status: borrador
origin: ai-assisted
confidence: "alta en lo capturado en SALIDA.md (cada ejemplo construido o corrido sin modelo, con su verde y su rojo provocado); media en lo rotulado como criterio de esta guía (entre otros, la hoja de compuerta de T-N12.1.1, armada con frecuencias estimadas) y en las conductas medidas con un solo modelo, que valen para la corrida de su rótulo; las corridas con modelo de los ejemplos de Lab-Documentos son registros de ese repositorio, cada uno con su fecha, no corridas de esta guía, y EJ-N12.2 registra la suya como «no medido»; los adaptadores de Gemini y de Claude se compilan sin correr: SIN VERIFICAR, hace falta la clave propia de cada pasante"
owner: "<responsable del repo de guías>"
last_review: 2026-12-19
audience: [practicante que va a sumar un asistente conversacional a una aplicación .NET que ya existe, con C# básico, y que ya construyó o leyó la aplicación de la guía 1]
prerequisites: ["Marco de referencia (01-Marco-De-Referencia: el caso, E1, E2, E4, C1, C2, CTX-EXISTENTE, los actores y las rutas de lectura)", "Guía 1: capas y regla de dependencia, inyección, dominio y caso de uso (U-N1.2 a U-N1.5), ADR (U-N1.7), Program.cs (U-N1.10), repositorio (U-N2.1), niveles, secretos y autor desde la identidad (U-N3.4 a U-N3.6), panel con el sistema de diseño V2 (U-N4.1, U-N4.2, U-N4.4, U-N4.7, U-N4.9)", "Guía 2: dobles (U-N5.2) e integración en proceso (U-N5.3)", "Guía 3: historias y criterios (U-N7.3), antes de U-N12.2", "Guía 4: modelo, contexto y herramienta (U-N11.1), agente (U-N11.2), MCP (T-N11.3.3) y el ejemplo común (T-N11.6.1)", "Complemento de Entorno: contenedores (U-N6.2); de lectura, Compose (U-N6.5)", "De lectura, sólo en la línea C: la matriz criterio → prueba de la guía 5 (U-N8.4)"]
sdk_validado: "SDK 10.0.403 (global.json; mcr.microsoft.com/dotnet/sdk:10.0.403, sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e; EJ-N12.20, EJ-N12.22, EJ-N12.23 y EJ-N12.26, y las pruebas sin modelo de EJ-N12.2, EJ-N12.5, EJ-N12.6, EJ-N12.7, EJ-N12.10 y EJ-N12.15, 2026-12-09); navegador mcr.microsoft.com/playwright:v1.62.1-noble (sha256:dcc5531e97840b9b5e794f2814476b21571c5124a3fca2267d73041f56e7580e; Chromium 151.0.7922.34, playwright-core 1.62.1) y bunit 2.15.2 (EJ-N12.26, 2026-12-09); servidor Ollama local 0.40.11 (ollama/ollama:0.40.11, sha256:dea72d1e22270fe095b68fdf756d2b489d615643c5a2eaebbc5f569181e322d8) con el modelo qwen3.5:4b (digest d8b0f5e9760c), detrás de nginx:1.27.5-alpine (sha256:65645c7bb6a0661892a8b03b89d0743208a18dd2f3f17a54ef4b76fb8e2f2a10), con Docker Engine 29.10.1 y Docker Compose v5.8.1 (EJ-N12.25, servidor-local, 2026-12-09); GNU bash 5.2.37, GNU Awk 5.2.1, GNU sed 4.9 y GNU grep 3.11 (EJ-N12.21, 2026-12-09). Gemini y Claude: SIN VERIFICAR"
traces: [U-N12.1, U-N12.2, U-N12.9, U-N12.3, U-N12.4, U-N12.5, U-N12.6, U-N12.7, U-N12.8,
         T-N12.1.1, T-N12.1.2, T-N12.1.3,
         T-N12.2.1, T-N12.2.2, T-N12.2.3, T-N12.2.4,
         T-N12.9.1, T-N12.9.2, T-N12.9.3, T-N12.9.4, T-N12.9.5,
         T-N12.3.1, T-N12.3.2, T-N12.3.3, T-N12.3.4, T-N12.3.5, T-N12.3.6,
         T-N12.4.1, T-N12.4.2, T-N12.4.3, T-N12.4.4, T-N12.4.5,
         T-N12.5.2, T-N12.5.3,
         T-N12.6.1, T-N12.6.2, T-N12.6.3, T-N12.6.4,
         T-N12.7.1, T-N12.7.2, T-N12.7.3, T-N12.7.4,
         T-N12.8.1, T-N12.8.2,
         EJ-N12.1, EJ-N12.2, EJ-N12.3, EJ-N12.4, EJ-N12.5, EJ-N12.6, EJ-N12.7, EJ-N12.8, EJ-N12.9,
         EJ-N12.10, EJ-N12.11, EJ-N12.12, EJ-N12.13, EJ-N12.14, EJ-N12.15, EJ-N12.16, EJ-N12.17, EJ-N12.18,
         EJ-N12.19, EJ-N12.20, EJ-N12.21, EJ-N12.22, EJ-N12.23, EJ-N12.24, EJ-N12.25, EJ-N12.26, EJ-N12.27, EJ-N12.I]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Guias/03-Desarrollo-Tradicional/, Guias/04-Agentes/, Guias/05-Desarrollo-Con-SDD/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Ejemplos/06-Capa-IA/, Ejemplos/01-Clean/, Integracion/ID-1-Compromiso-Desde-Cero/, "Lab-Documentos en 19fa5b9 (EJ-N12.1 a EJ-N12.18)", "Lab-E2E.WebBlazor en 1f02f40 (EJ-N12.19)"]
guia: 6
nucleos: [N12]
escenarios: [E1, E2, E4]
---
