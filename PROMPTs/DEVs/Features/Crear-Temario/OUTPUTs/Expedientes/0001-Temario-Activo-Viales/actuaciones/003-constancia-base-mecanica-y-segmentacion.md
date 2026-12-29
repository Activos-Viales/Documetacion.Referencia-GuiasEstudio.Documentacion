| Fila | Valor |
| --- | --- |
| Tipo | constancia |
| Fecha | 2026-12-06 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Constancia — base mecánica, segmentación en núcleos y composición del panel por núcleo

## Índice

1. [Informes incorporados por cita](#1-informes-incorporados-por-cita)
2. [Lo que la presidencia toma de la segmentación](#2-lo-que-la-presidencia-toma-de-la-segmentación)
3. [Composición del panel por núcleo](#3-composición-del-panel-por-núcleo)
4. [Forma de la ronda por núcleo](#4-forma-de-la-ronda-por-núcleo)

## 1. Informes incorporados por cita

El registro del adoptante es `OUTPUTs/Bitacoras/` (folio 002, §7). Los informes viven ahí, sin editar, y este
folio los cita (`Expediente` §3.3). Corrida: workflow `wf_4b666fc7-cdd`, fase 1027 de INFRA, 2026-12-06 entre
12:20 y 12:38. Fueron 7 agentes sin errores; las cartas son las evidencias 003 a 009.

| Rol | Informe | Caracteres (`wc -m`) |
| --- | --- | --- |
| Relevador del proyecto (R1) | `OUTPUTs/Bitacoras/Relevamiento/R1-Proyecto-SigmaVial-Y-Plan.md` | 15.965 |
| Relevador de Lab-Documentos (R2) | `OUTPUTs/Bitacoras/Relevamiento/R2-Base-Documental-Lab-Documentos.md` | 15.993 |
| Relevador de Lab-E2E y Lab-Ideas (R3) | `OUTPUTs/Bitacoras/Relevamiento/R3-Lab-E2E-Y-Lab-Ideas.md` | 15.979 |
| Relevador de temarios (R4) | `OUTPUTs/Bitacoras/Relevamiento/R4-Temarios-De-Referencia.md` | 15.992 |
| Relevador del método y la forma (R5) | `OUTPUTs/Bitacoras/Relevamiento/R5-Metodo-Preguntas-Y-Forma.md` | 15.994 |
| Relevador de fuentes externas (R6) | `OUTPUTs/Bitacoras/Relevamiento/R6-Fuentes-Externas.md` | 15.986 |
| Segmentador | `OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` | 23.817 |

Ningún relevador asentó un BLOQUEO. La base mecánica da tres hechos:
- el Plan de Trabajo fija el stack: .NET 10, Clean, Blazor Interactive Server, Web API con OpenAPI, PostgreSQL con PostGIS, Leaflet con OpenStreetMap, QGIS y Docker (R1 §2);
- la base documental no tiene material de mapas y GIS, ni de metodologías tradicionales, ni de migraciones SQL versionadas (R2 §3; R3 §2);
- el sitio de SDD que nombra el pedido redirige a `agentfactory1.panaversity.org` y no cita fuentes primarias (R6 §1, H1 a H3).

## 2. Lo que la presidencia toma de la segmentación

La presidencia consolida sin juzgar (`Mesa-De-Expertos-A-Pedido` §2.1, paso 7). Toma lo siguiente:

1. **Los diez núcleos y NI**, tal como los propone `00-Nucleos-Y-Cohesion.md` §2. Los tres focos de F5 son visibles: A en N1 (con N2 y N3 como sus capas), B en N7 y C en N8. Los derivados de F6 también: N4, N5 y N9. N6 concreta el «etc.».
2. **El orden de la mesa** de §3: WF2a con N10, N1, N7, N8 y N2; WF2b con N3, N4, N5, N6 y N9.
   - N10 fija la forma común que consumen todos los núcleos, así que corre primero y solo.
   - Los otros núcleos de cada tanda corren en paralelo y a ciegas entre sí. Sus contradicciones se resuelven en la integración (F18).
3. **Las contradicciones K1 a K22** de §4, cada una con su núcleo responsable. Cada comisión las trata en su documento, con la resolución anclada o elevada.
4. **El marco de referencia** de §1 (escenarios E1–E7, contextos C1–C5 y actores) como vocabulario común de todos los núcleos (Profile Study-Guide, «Enfoque»).

## 3. Composición del panel por núcleo

La composición es la de F14, más dos voces ad hoc.

**Voces ad hoc.** El segmentador señala que F14 no tiene voz de GIS ni de IA o SDD (§5, riesgo 2). La señal está en el propio pedido: F6 nombra «Herrameintas de mapas como sistemas gis» y F5-C, «Spec-Driven Development». Por eso se convocan dos voces ad hoc con carta de mandato (`Mesa-De-Expertos-A-Pedido` §3.1, fila «Hacé una mesa de expertos en…»: «si el dominio no está en el catálogo, ad hoc con carta de mandato»):

| Código | Voz ad hoc | Núcleo | Mandato | Límite |
| --- | --- | --- | --- | --- |
| V-GIS | especialista en sistemas de información geográfica | N9 | Delimitar los conceptos de GIS y de mapas que el proyecto exige (R1 §2 y §3) y su nivel para noveles | Sólo con fuente: el Plan, `Temario-Manejo-Mapas` o documentación oficial con URL |
| V-SDD | especialista en desarrollo asistido por IA | N8 | Contrastar las tres versiones de SDD (K7) y fijar la que el temario adopta, con su fuente | Sólo con fuente: R6 o documentación primaria con URL |

No cambian el objetivo: son composición, que no se eleva.

**Forma de cada comisión.** Cada núcleo tiene una comisión constructora, integrada por las voces que le asigna `00-Nucleos-Y-Cohesion.md` §2 (más V-GIS en N9 y V-SDD en N8). Esa comisión es un solo agente que despliega las voces: en su documento, una sección registra el aporte de cada voz y sus desacuerdos.
- **Por qué:** escala. Una comisión por voz daría de 3 a 7 agentes por núcleo y 10 núcleos.
- **Lo que no se resigna:** la independencia está en el refutador, que es otro agente, trabaja a ciegas respecto de la comisión y llega último (§3.2, «Comisiones a ciegas y en paralelo; el refutador, último»).

Esta adaptación es de la presidencia y queda marcada como propia.

## 4. Forma de la ronda por núcleo

| Paso | Rol | Escribe | Carta |
| --- | --- | --- | --- |
| 1 | Comisión constructora | `Bitacoras/Nucleos/NN-<Nombre>.md` | evidencia 010 |
| 2 | Refutador, a ciegas respecto de la comisión | `Bitacoras/Nucleos/NN-<Nombre>.refutacion.md` | evidencia 011 |
| 3 | Aplicador, fuera del panel | Corrige `NN-<Nombre>.md` y escribe `NN-<Nombre>.aplicacion.md` | evidencia 012 |

Sigue: despachar la WF2a (fase 1028): primero N10, después N1, N7, N8 y N2 · presidencia · Despachos abiertos: los de la WF2a, con cartas 010 a 012 · Insumos: este folio y `00-Nucleos-Y-Cohesion.md` · Si la corrida se corta, se invalida sólo el núcleo cuya aplicación no llegó · Escaladas abiertas: ninguna
