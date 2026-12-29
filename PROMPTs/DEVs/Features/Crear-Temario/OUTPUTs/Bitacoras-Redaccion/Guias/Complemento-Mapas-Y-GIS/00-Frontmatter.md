---
doc_id: complemento-mapas-y-gis
doc_type: study-guide
title: "Complemento · Mapas y GIS: la geometría del tramo, QGIS, PostGIS y el mapa del panel"
version: 0.1.0
status: borrador
origin: ai-assisted
confidence: "alta en lo capturado en SALIDA.md y en lo citado del Plan de Trabajo; media en lo rotulado como criterio de esta guía y en lo que cada capítulo deja SIN VERIFICAR"
owner: "<responsable del repo de guías>"
last_review: 2026-12-09
audience: [practicante que ubica, corrige o muestra los tramos en un mapa]
prerequisites: ["Glosario del caso y siglas del marco (01-Marco-De-Referencia, §2, §3, §7 y §9)", "Guía 1: U-N1.3, T-N1.4.3, T-N1.7.2, T-N2.2.2, T-N2.2.3, T-N2.5.1, T-N2.5.2, U-N3.1, U-N4.6, U-N4.8, U-N4.10", "Complemento de Entorno: U-N6.1 y U-N6.2 (T-N6.2.2)", "Leer SQL simple y Python simple"]
sdk_validado: "SDK 10.0.403 (global.json; mcr.microsoft.com/dotnet/sdk:10.0.403, sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e); PostgreSQL 18.7 con PostGIS 3.7.0 (postgis/postgis:18-3.7, sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269); QGIS 3.44.16 LTR, sin pantalla (qgis/qgis:3.44.16-noble, sha256:6d433106ecc274c1adf1269529377036b11e66b58083972f030e3f362edb284c; GDAL 3.8.4); Node.js 22.23.5 (node:22-alpine por digest, sha256:1314fb30ec37592d5845e5a160d522c0e680972aa534549940b8d73bde88481a, el de la costura EJ-N4.21); Leaflet 1.9.4; Playwright 1.62.1 con Chromium 151.0.7922.34 (mcr.microsoft.com/playwright:v1.62.1-noble, sha256:dcc5531e97840b9b5e794f2814476b21571c5124a3fca2267d73041f56e7580e); Docker Engine 29.10.1 y Docker Compose v5.8.1 (2026-12-09). QGIS de escritorio con pantalla: SIN VERIFICAR (los pasos de escritorio van descritos; lo corrido es el guion PyQGIS sin pantalla)"
traces: [U-N9.1, U-N9.2, U-N9.3, U-N9.4, U-N9.5,
         T-N9.1.1, T-N9.1.2, T-N9.1.3,
         T-N9.2.1, T-N9.2.2, T-N9.2.3, T-N9.2.4, T-N9.2.5,
         T-N9.3.1, T-N9.3.2, T-N9.3.3, T-N9.3.4, T-N9.3.5,
         T-N9.4.1, T-N9.4.2, T-N9.4.3, T-N9.4.4, T-N9.4.5, T-N9.4.6, T-N9.4.7,
         T-N9.5.1, T-N9.5.2, T-N9.5.3,
         EJ-N9.1, EJ-N9.2, EJ-N9.3, EJ-N9.4, EJ-N9.5, EJ-N9.6, EJ-N9.7, EJ-N9.8, EJ-N9.9, EJ-N9.10,
         EJ-N9.I]
related: [Guias/01-Arquitectura-NET-Clean/, Guias/02-Pruebas/, Guias/Complemento-Entorno-Contenedores-Git-CI/, Guias/07-Aplicaciones-Moviles-UICascaron/, Ejemplos/Complementos/Mapas/, Integracion/ID-3-Tramo-En-El-Mapa/]
guia: complemento-mapas
nucleos: [N9]
escenarios: [E1, E2, E3, E5, E6, E7]
---
