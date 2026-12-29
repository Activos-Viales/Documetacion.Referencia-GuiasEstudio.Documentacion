---
doc_id: complemento-entorno-contenedores-git-ci
doc_type: study-guide
title: "Complemento · Entorno, contenedores, Git y CI"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo capturado con salida; media en lo rotulado como criterio de esta guía y en la plataforma de CI, que es supuesto"
owner: "<responsable del repo de guías>"
last_review: 2026-12-09
audience: [practicantes que trabajan en equipo y tienen que levantar el sistema en otra computadora]
prerequisites: ["terminal y editor", "guía 1 (U-N1.6, U-N2.2, U-N2.4, U-N2.6, U-N3.1, U-N4.1) para la parte 2", "guía 2 (U-N5.4) para la parte 3"]
sdk_validado: "SDK 10.0.403 (global.json; mcr.microsoft.com/dotnet/sdk:10.0.403, sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e; git 2.43.0 de esa imagen en EJ-N6.3); runtime ASP.NET Core 10.0.14 (mcr.microsoft.com/dotnet/aspnet:10.0.14, sha256:1a48394b6f29d3a32c79d9edecd4abda0ecbe8776d567dbfc4590ed6979c740c); PostgreSQL 18.7 con PostGIS 3.7.0 (postgis/postgis:18-3.7, sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269); Docker Engine 29.10.1 y Docker Compose v5.8.1 (2026-12-09). La corrida de EJ-N6.15 en GitHub Actions (ubuntu-latest) y el pull request de EJ-N6.3: SIN VERIFICAR, se capturan con la publicación; Docker Desktop y Windows: SIN VERIFICAR"
traces: [U-N6.1, U-N6.2, U-N6.3, U-N6.4, U-N6.5, U-N6.6,
         T-N6.1.1, T-N6.1.2, T-N6.1.3, T-N6.1.4, T-N6.2.1, T-N6.2.2, T-N6.2.3, T-N6.2.4,
         T-N6.3.1, T-N6.3.2, T-N6.3.3, T-N6.3.4, T-N6.4.1, T-N6.4.2,
         T-N6.5.1, T-N6.5.2, T-N6.5.3, T-N6.5.4, T-N6.6.1, T-N6.6.2,
         EJ-N6.1, EJ-N6.3, EJ-N6.4, EJ-N6.5, EJ-N6.6, EJ-N6.7, EJ-N6.8, EJ-N6.9,
         EJ-N6.10, EJ-N6.11, EJ-N6.12, EJ-N6.13, EJ-N6.14, EJ-N6.15, EJ-N6.16, EJ-N6.17,
         H-2]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Guias/Complemento-Mapas-Y-GIS/, Ejemplos/Complementos/Entorno/, Integracion/ID-1-Compromiso-Desde-Cero/]
guia: complemento-entorno
nucleos: [N6]
escenarios: [E1, E2, E4, E7]
---
