---
doc_id: guia-02-pruebas
doc_type: study-guide
title: "Guía 2 · Pruebas: unitarias, de integración y E2E"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo capturado en SALIDA.md (cada ejemplo construido o corrido, con su verde y su rojo provocado); media en lo rotulado como criterio de esta guía (entre otros, la regla de T-N5.8.2 sobre las pruebas generadas con IA) y en los datos de la sesión de usabilidad de EJ-N5.10, que son ILUSTRATIVOS; las salidas de EJ-N5.3 y de la suite Appium de EJ-N5.5 son registros del laboratorio (2026-09-12 y 2026-09-13), no corridas de esta guía, y correr EJ-N5.3 en 59399ba queda SIN VERIFICAR"
owner: "<responsable del repo de guías>"
last_review: 2026-12-09
audience: [desarrollador que recién empieza, con C# básico, y que ya construyó las capas de la guía 1 y tiene que demostrar que lo construido cumple]
prerequisites: ["Guía 1: T-N1.1.2, U-N1.2 a U-N1.5, T-N1.9.2, U-N2.1 a U-N2.5, U-N3.1, U-N3.4, U-N3.6, U-N4.1, U-N4.2 y U-N4.7; U-N1.6 para T-N5.7.3", "Complemento de Entorno: U-N6.1, U-N6.2 y U-N6.5; U-N6.6 para U-N5.8", "Guía 3: U-N7.3, dada hecha en el caso de estudio (las historias y sus criterios)"]
sdk_validado: "SDK 10.0.403 (global.json; mcr.microsoft.com/dotnet/sdk:10.0.403, sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e; EJ-N5.4, EJ-N5.7 a EJ-N5.14, 2026-12-09); PostgreSQL 18.7 con PostGIS 3.7.0 (postgis/postgis:18-3.7, sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269; EJ-N5.8, EJ-N5.9, EJ-N5.11, EJ-N5.12, EJ-N5.13); Testcontainers.PostgreSql 4.17.0 con testcontainers/ryuk:0.14.0 (sha256:7c1a8a9a47c780ed0f983770a662f80deb115d95cce3e2daa3d12115b8cd28f0; variante de EJ-N5.8); navegador: mcr.microsoft.com/playwright:v1.62.1-noble (sha256:dcc5531e97840b9b5e794f2814476b21571c5124a3fca2267d73041f56e7580e), Chromium 151.0.7922.34 (revisión 1234) y Node v24.18.1, con el servidor playwright@1.62.0 y el cliente Microsoft.Playwright 1.62.0 (EJ-N5.11); Docker Engine 29.10.1 y Docker Compose v5.8.1 (2026-12-09). La corrida de EJ-N5.12 en GitHub Actions: SIN VERIFICAR, se captura con la publicación; la parte de la matriz de EJ-N5.12: está en EJ-N8.9 (AC, guía 5), corrido el 2026-12-09"
traces: [U-N5.1, U-N5.2, U-N5.3, U-N5.4, U-N5.5, U-N5.6, U-N5.7, U-N5.8,
         T-N5.1.1, T-N5.1.2, T-N5.1.3, T-N5.1.4,
         T-N5.2.1, T-N5.2.2, T-N5.2.3,
         T-N5.3.1,
         T-N5.4.1, T-N5.4.2, T-N5.4.3,
         T-N5.5.1, T-N5.5.4, T-N5.5.2, T-N5.5.3,
         T-N5.6.1, T-N5.6.2, T-N5.6.3, T-N5.6.4,
         T-N5.7.1, T-N5.7.2, T-N5.7.3,
         T-N5.8.1, T-N5.8.2,
         EJ-N5.1, EJ-N5.2, EJ-N5.3, EJ-N5.4, EJ-N5.5, EJ-N5.6, EJ-N5.7,
         EJ-N5.8, EJ-N5.9, EJ-N5.10, EJ-N5.11, EJ-N5.12, EJ-N5.13, EJ-N5.14]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/03-Desarrollo-Tradicional/, Guias/05-Desarrollo-Con-SDD/, Guias/06-Capa-IA/, Guias/07-Aplicaciones-Moviles-UICascaron/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Guias/Complemento-Mapas-Y-GIS/, Ejemplos/02-Pruebas/, Integracion/ID-1-Compromiso-Desde-Cero/, "Lab-E2E.WebBlazor en 59399ba y 1f02f40 (EJ-N5.1 a EJ-N5.5, EJ-N5.14)", "Lab-Documentos en 82b2fe1 (EJ-N5.6)"]
guia: 2
nucleos: [N5]
escenarios: [E1, E2, E3, E4, E7]
---
