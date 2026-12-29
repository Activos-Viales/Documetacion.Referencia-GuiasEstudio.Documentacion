---
doc_id: guia-05-desarrollo-con-sdd
doc_type: study-guide
title: "SDD (Spec Kit)"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo citado de Spec Kit v1.4.9 (etiqueta y commit 37ab63b) y en lo capturado en SALIDA.md (EJ-N8.5 a EJ-N8.9 y EJ-N8.17, cada sesión con el agente copiada, no redactada); media en lo rotulado como criterio de esta guía y en las equivalencias entre B y C (EJ-N8.12), que son analogías; los datos del caso y las respuestas del practicante para clarify son ILUSTRATIVOS. Una corrida con un agente no es determinista: otra corrida con la misma consigna puede dar otro texto. SIN VERIFICAR: el ciclo con un modelo local (ningún ejemplo lo corre), la tabla de decisión de niveles de T-N8.1.2, el minuto del video del esquema SDLC ↔ SDD, si la constitución sola alcanza para que aparezcan tareas de prueba, si el gancho de una extensión puede correr pruebas, la versión de Python con que se armó la matriz de EJ-N8.9 y la causa de la corrida anómala anotada en U-N8.4. EJ-N8.10, la comparación de la integración ID-2, se escribió con lo registrado en sus piezas: es un contraste y no mide cuál línea conviene"
owner: "<responsable del repo de guías>"
last_review: 2026-12-10
audience: [practicante que ya construyó la arquitectura de la guía 1, leyó la guía 4 y va a construir una funcionalidad del caso con un agente de código]
prerequisites: ["Guía 1: U-N1.2, U-N1.4 a U-N1.6, U-N3.2", "Guía 2: U-N5.2, U-N5.3; U-N5.5 para la prueba E2E (EJ-N8.17)", "Guía 4: U-N11.1 a U-N11.3", "Complemento de Entorno: U-N6.1", "Para instalar Spec Kit (T-N8.0.5): Python 3.11+, uv, git y la clave de integración del agente", "Recomendadas para U-N8.1, no requisito: guía 3, U-N7.3 a U-N7.5"]
sdk_validado: "Spec Kit (specify-cli) 1.4.9, etiqueta v1.4.9, commit 37ab63b4bd3040d66dbdabfe212007500bf34b9d, instalado con uv 0.13.13 y git 2.47.3 sobre Python 3.13.18 (python:3.13.18-slim, sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7; EJ-N8.5); agente de código: Claude Code 2.1.310 con el modelo claude-opus-5-5, sin interfaz interactiva (claude -p), en todas las sesiones de EJ-N8.5 a EJ-N8.9 y en la parte b de EJ-N8.17; SDK 10.0.403 (global.json; mcr.microsoft.com/dotnet/sdk:10.0.403, sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e; EJ-N8.9, EJ-N8.17); runtime mcr.microsoft.com/dotnet/aspnet:10.0.14 (sha256:1a48394b6f29d3a32c79d9edecd4abda0ecbe8776d567dbfc4590ed6979c740c; EJ-N8.17); base postgis/postgis:18-3.7 (sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269; EJ-N8.9, EJ-N8.17); navegador mcr.microsoft.com/playwright:v1.62.1-noble (sha256:dcc5531e97840b9b5e794f2814476b21571c5124a3fca2267d73041f56e7580e) con el servidor playwright@1.62.0 y el cliente Microsoft.Playwright.NUnit 1.62.0 (EJ-N8.17); Docker Engine 29.10.1 y Docker Compose v5.8.1 (EJ-N8.17); todo el 2026-12-09"
traces: [U-N8.0, U-N8.1, U-N8.2, U-N8.3, U-N8.4,
         T-N8.0.1, T-N8.0.5, T-N8.0.6, T-N8.0.4, T-N8.0.3,
         T-N8.1.1, T-N8.1.3, T-N8.1.2,
         T-N8.2.1, T-N8.2.2, T-N8.2.3,
         T-N8.3.1, T-N8.3.2, T-N8.3.4, T-N8.3.3,
         T-N8.4.4, T-N8.4.1, T-N8.4.3, T-N8.4.2,
         EJ-N8.4, EJ-N8.5, EJ-N8.6, EJ-N8.7, EJ-N8.8, EJ-N8.9, EJ-N8.10,
         EJ-N8.12, EJ-N8.16, EJ-N8.17, EJ-N8.18]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Guias/04-Agentes/, Guias/08-SDD-En-Equipo/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Ejemplos/05-SDD/, Ejemplos/01-Clean/EJ-N1.11-Esqueleto/, Ejemplos/02-Pruebas/EJ-N5.11-E2E-Alta-Tramo/, 02-Mapa-Conceptual/Mapa-De-La-Estructura-SDD.md, 03-Metodos-Y-Marcos/Tradicional-Frente-A-SDD.md, "Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md (EJ-N8.10)", "Spec Kit en v1.4.9 (github/spec-kit, 37ab63b; EJ-N8.16)", "Lab-Documentos en 4510b22 (EJ-N8.4) y 82b2fe1 (T-N8.1.2)"]
guia: 5
nucleos: [N8]
escenarios: [E1, E2]
---
