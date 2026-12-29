| Fila | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | integrador de cohesión |
| Corrige | — |
| Secciones leídas | Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas: índice, §2.1 y §3.3. Además: `001`; `002` §1–§5; folios 003–006; `MAPA` §1–§4; R1 §2, §3, §7; R3 §8. De cada núcleo 1.1: §1.2, el mermaid de §3 (sus referencias a otros núcleos, con `grep`; la cadena de preguntas entera sólo en N1), títulos y nivel de §4, §6, §7, preguntas abiertas y control de cambios. `MSV:L7`, `L28-L36`; `ESQ:L7`; `EXC` §0 y §3 |

# Cohesión global del temario de activos viales: modelo integrado de los diez núcleos

## Índice

0. [Convención de anclas](#0-convención-de-anclas)
1. [Modelo completo](#1-modelo-completo)
2. [Dependencias entre unidades de distintos núcleos](#2-dependencias-entre-unidades-de-distintos-núcleos)
3. [Orden global de estudio (Q1)](#3-orden-global-de-estudio-q1)
4. [Matriz de cobertura](#4-matriz-de-cobertura)
5. [Solapamientos](#5-solapamientos)
6. [Contradicciones entre núcleos](#6-contradicciones-entre-núcleos)
7. [Preguntas abiertas de los núcleos y de los folios de ronda](#7-preguntas-abiertas-de-los-núcleos-y-de-los-folios-de-ronda)
8. [Lote para quien pidió](#8-lote-para-quien-pidió)
9. [Lo que revisé y está bien](#9-lo-que-revisé-y-está-bien)

## 0. Convención de anclas

Raíz: `/vm_ext/workspaces/workspace-dev`. Siglas:

| Sigla | Ruta |
| --- | --- |
| `CT/` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/` |
| `N1` … `N10` | Los documentos de núcleo 1.1 en `CT/OUTPUTs/Bitacoras/Nucleos/` (`01-Arquitectura-Clean-NET-Y-Dependencias.md` … `10-Metodo-Preguntas-Forma-Y-Produccion.md`); se citan por sección |
| `MAPA` | `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` (segmentador) |
| `R1`, `R3` | `CT/OUTPUTs/Bitacoras/Relevamiento/R1-Proyecto-SigmaVial-Y-Plan.md`, `…/R3-Lab-E2E-Y-Lab-Ideas.md` |
| `001`; `002` … `006` | Evidencia 001 y actuaciones 002 a 006 de `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` |
| `PM`, `PC`, `PA` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/` `00_MASTER-INDEX.md`, `01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md` |
| `FPT` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md`, fuente primaria de `PC` y `PA` |
| `ARQ` | `LAB/Lab-Documentos/Lab-Documentos/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` |
| `KB/` | `IA/IA.Knowledge.Base/Knowledges/`; `KB-PANEL` = `KB/Knowledge-Template-Blazor-Interactive-Server-Panel-De-Control.md`; `MSV` = `KB/Knowledge-Migraciones-SQL-Versionadas.md`; `ESQ` = `KB/Knowledge-Migraciones-SQL-Versionadas-Esqueletos.md`; `EXC` = `KB/Knowledge-Excepcion-A-Un-Conocimiento.md` |

Clases de ancla de `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3: [E1] comando con salida; [E2] cita con archivo y línea, o documento de núcleo con sección; [E3] contraejemplo; [E4] restricción del folio 002; [C] conjetura, que sólo funda una pregunta. Todas las mediciones [E1] son del 2026-12-06, con `grep`, `sed`, `ls`, `tail` y `wc`.

**Regla de la integración.** «Una vez abordados los distintos núcleos conceptuales, realiza una fase de integración en la que se consoliden sus resultados, se resuelvan dependencias o contradicciones entre ellos y se reconstruya el modelo completo» (`001:L85`) [E4, F18]. Este informe no agrega contenido: cada unidad, tema y ejemplo que nombra está en un núcleo, y cada decisión lleva su ancla.

## 1. Modelo completo

**Qué se integra.** Diez núcleos y el núcleo de integración NI (`003` §2, punto 1). Los tres focos de F5 quedan visibles: A en N1, con N2 y N3 como sus capas; B en N7; C en N8. Los derivados de F6 son N4, N5 y N9, y N6 concreta el «etc.». N10 es la forma común y no tiene unidades (`005` §3). Hay **60 unidades** en total [E1: `grep -cE '^### (4\.[0-9] )?U-N[0-9]\.[0-9]'` sobre los nueve núcleos temáticos da 9, 6, 7, 8, 8, 6, 7, 4 y 5].

**Dos diferencias con los folios de ronda**, que son de registro y no de contenido:
- N1 tiene 9 unidades y el folio 005 §3 cuenta 8. La novena es U-N1.0, «El C# que el proyecto exige», que agregó la aplicación (N1 §11, H-N1.3).
- N6 tiene 6 unidades y el folio 006 §3 cuenta 7. U-N6.7 se retiró en la aplicación (N6 §12, H-N6.11).

```mermaid
flowchart TB
  F[Temario de activos viales] --> A[Foco A · Clean .NET]
  F --> B[Foco B · Tradicional]
  F --> C[Foco C · SDD]
  F --> D[Derivados F6]
  F -.forma.-> N10[N10 Método, forma y producción]
  A --> N1[N1 Clean y dependencias]
  A --> N2[N2 Persistencia versionada]
  A --> N3[N3 API e identidad]
  B --> N7[N7 Tradicional y Scrum]
  C --> N8[N8 SDD]
  D --> N4[N4 Blazor, UI y flujo]
  D --> N5[N5 Testing]
  D --> N9[N9 Mapas y GIS]
  D --> N6[N6 Entorno, Git y CI]
  N1 --- U1["U-N1.0 C# · 1.1 Solución · 1.2 Regla de dependencia · 1.3 Inversión e inyección · 1.4 Domain · 1.5 Caso de uso · 1.6 Estructura física · 1.7 ADR · 1.8 Estilos"]
  N2 --- U2["U-N2.1 Modelo y repositorio · 2.2 PostGIS · 2.3 Esquema versionado · 2.4 Catálogo y semilla · 2.5 Trazabilidad · 2.6 Respaldo"]
  N3 --- U3["U-N3.1 Endpoint · 3.2 OpenAPI · 3.3 Autenticación · 3.4 Niveles · 3.5 Secretos · 3.6 Autor · 3.7 Lo que no hace falta"]
  N7 --- U7["U-N7.1 Disciplinas · 7.2 Product Goal · 7.3 Historias · 7.4 Tareas · 7.5 Backlog · 7.6 Sprint · 7.7 Hitos y riesgos"]
  N8 --- U8["U-N8.1 Qué es SDD · 8.2 Constitución y spec · 8.3 Del plan al código · 8.4 Verificar contra la spec"]
  N4 --- U4["U-N4.1 Página Blazor · 4.2 Flujo · 4.3 Formularios · 4.4 Asistentes · 4.5 Vista por nivel · 4.6 Interop · 4.7 Usabilidad · 4.8 Sin conexión"]
  N5 --- U5["U-N5.1 Tipos · 5.2 Unitarias · 5.3 Integración API · 5.4 PostGIS real · 5.5 E2E · 5.6 Aceptación · 5.7 Plan y defectos · 5.8 CI y spec"]
  N9 --- U9["U-N9.1 Mapas y GIS · 9.2 Geometría y KMZ · 9.3 PostGIS y QGIS · 9.4 Leaflet · 9.5 Campo"]
  N6 --- U6["U-N6.1 Git · 6.2 Contenedores · 6.3 Entorno fijado · 6.4 Imagen de la app · 6.5 Sistema con Compose · 6.6 CI"]
  N1 & N2 & N3 & N4 & N5 & N6 & N7 & N8 & N9 --> NI[NI Caso de estudio e integración]
```

**El objeto común.** N1 es la arquitectura que B y C construyen de dos maneras (N1 §1.1; `001:L31-L34`) [E2]: N7 la conduce con historias y tareas, N8 con spec, plan y tareas. Los derivados los atraviesan los tres focos (`001:L36`, «A partir de estos tres puntos se desgajan») [E2].

## 2. Dependencias entre unidades de distintos núcleos

### 2.1 Tabla de dependencias

Se leen las tablas «Dependencias» (§6) de los nueve núcleos temáticos. Una fila por unidad que necesita algo de otro núcleo; la última columna compara con el grafo de `MAPA` §3. **Ancla de cada fila:** el §6 del núcleo de la unidad que necesita [E2]. Excepciones: U-N5.7 y U-N9.2 vienen del §6 del núcleo que entrega (N4 y N1); U-N2.2 consta también en N6 §6, y el contrato de U-N8.2, en N3 §6.

| Unidad | Qué necesita | De qué unidad | Frente a `MAPA` §3 |
| --- | --- | --- | --- |
| U-N1.4, U-N1.5 | Historias «dado, cuando, entonces» y la regla del tramo del diccionario v1 | U-N7.3; diccionario de la T3 (ver §7, P-7) | Igual (N7 → N1) |
| U-N1.6 | Arranque desde cero para el punto 4 de terminado | U-N6.5 | **Nueva:** el mapa no traza N6 → N1 |
| U-N7.4 | Los nombres de las capas | U-N1.2 (en paralelo) | **Nueva:** se estudia junto con N1, sin cambiar el orden |
| U-N2.1 | Entities, puertos y composition root | U-N1.3, U-N1.4 | Igual |
| U-N2.1, U-N2.4 | Diccionario (T3) y catálogo (T2) | U-N7.3 y el diccionario (§7, P-7) | **Nueva:** N7 → N2 |
| U-N2.2, U-N2.3 | PostgreSQL en contenedor y Git | U-N6.1, U-N6.2 | **Invertida:** el mapa traza sólo N2 → N6 |
| U-N2.5 | Identidad del autor | U-N3.6 | **Nueva:** N3 → N2 |
| U-N3.1, U-N3.3 | Casos de uso, inyección y estructura | U-N1.3, U-N1.5, U-N1.6 | Igual |
| U-N3.6 | Columnas de autor y cuentas de base | U-N2.5, T-N2.2.2 | Igual |
| U-N3.4 | Matriz de permisos e historias como criterios | U-N7.3, U-N7.5 (tarea 4) | **Nueva:** N7 → N3 |
| U-N4.1 | C# e inyección | U-N1.0, U-N1.3 | Igual |
| U-N4.2 | Historias y recorridos | U-N7.3 | Igual |
| U-N4.3 | Casos de uso expuestos y probados, y escritura en base | U-N1.5, U-N2.1, U-N3.1 | Igual; por la API (§6, K-I.1) |
| U-N4.5 | Ingreso y autorización por niveles | U-N3.3, U-N3.4 | Igual |
| U-N9.3 | Geometría persistida, cuentas por vía y estructura versionada | T-N2.2.3, T-N2.2.2, U-N2.3 | Igual |
| U-N9.4 | Panel e interop de JavaScript | U-N4.1, U-N4.6 | Igual |
| U-N9.4 | Endpoint de sólo lectura de la capa | U-N3.1 | **Nueva:** N3 → N9 |
| U-N9.4 | Puerto y adaptador para aislar el mapa | U-N1.3 | **Nueva:** N1 → N9 |
| U-N9.3 | PostGIS en contenedor | U-N6.2 | **Nueva:** N6 → N9 |
| U-N9.2 | El tramo incompleto que deja QGIS como límite de la regla | U-N1.4 | **Nueva:** N1 → N9 |
| U-N5.2 | Domain y Application | U-N1.4, U-N1.5 | Igual |
| U-N5.3 | Endpoints y autorización | U-N3.1, U-N3.4 | Igual |
| U-N5.4 | Esquema, semilla, cuentas y base en contenedor | U-N2.3, U-N2.4, U-N6.5 | Igual |
| U-N5.6 | Criterios y definición de terminado | U-N7.3, U-N7.5 | Igual |
| U-N5.7 | Guion de usabilidad | U-N4.7 | Igual |
| U-N6.1 | Historias y tareas que se vuelven ramas | U-N7.4, U-N8.3 | **Nueva:** N7 → N6 y N8 → N6 |
| U-N6.4, U-N6.5 | Esquema y semilla, API y panel | U-N2.3, U-N2.4, U-N3.1, U-N4.1 | Igual |
| U-N8.2 | Capas y puertos; la historia como intención | U-N1.2, U-N1.3, U-N7.3 | Igual |
| U-N8.2 | El contrato OpenAPI como parte de la spec | U-N3.2 | **Nueva:** N3 → N8 |
| U-N8.3 | Ramas de 8 h o menos | U-N6.1 | **Nueva:** N6 → N8 |
| U-N8.4 | Unitarias e integración para la matriz criterio → prueba | U-N5.2, U-N5.3 | Igual |
| Todas | Plantilla, fichas, nivel y marcas | N10 §4 y §5 | Igual |

### 2.2 Grafo corregido entre núcleos

```mermaid
flowchart LR
  N10[N10 forma] -.-> N7 & N1
  N7 -->|historias, diccionario, matriz| N1 & N2 & N3 & N4
  N6a[N6 · U-N6.1 a 6.3] -->|Git, base en contenedor| N2 & N9
  N1 -->|entidades, puertos, casos de uso| N2 & N3 & N9
  N2 -->|esquema, cuentas| N3 & N9
  N3 -->|endpoints, ingreso, autor| N4 & N9 & N2
  N4 -->|panel, interop| N9
  N2 & N3 & N4 --> N6b[N6 · U-N6.4 y 6.5]
  N1 & N2 & N3 & N4 & N9 & N6b -->|objeto a probar| N5
  N7 -->|aceptación, terminado| N5
  N1 & N7 & N5 & N3 & N6a -->|arquitectura, intención, verificación, contrato, ramas| N8
  N5 & N6b & N8 & N9 & N7 --> NI[NI]
```

### 2.3 Diferencias con el mapa del segmentador

1. **Doce flechas nuevas** (las marcadas «Nueva» en §2.1), todas declaradas por los propios núcleos en su §6. Ninguna invierte el orden de estudio salvo la siguiente.
2. **N6 se parte.** U-N6.1 a U-N6.3 van antes de N2 (tarea 5) y U-N6.4 y U-N6.5 después de N3 y N4. Lo declaran a la vez N1, N2 y N6 (N6 §6) [E2], y resuelve el ciclo N2 → N6 → N2.
3. **N9 no va entero después de N4.** Sus partes conceptuales esenciales (U-N9.1, U-N9.2, T-N9.3.5, T-N9.4.5) las pide la T3 para el estudio de factibilidad (N9 §4; `FPT:L593-L596`), y la práctica con el mapa es del 2.º y 3.er incremento (`PC:L340`) [E2].
4. **Los ejemplos de N8 en el mapa** citan una carpeta vacía y una demo «sin SDD» (N8 §7.3, K-N8.3). N8 ya lo resolvió en su §5; el mapa no se corrige porque no es un archivo de esta carta.

## 3. Orden global de estudio (Q1)

### 3.1 Fundamento

- **Ninguna fuente pedagógica fija la secuencia.** El segmentador ancló el orden a las tareas T1 a T10 del Plan (`MAPA` §3; R1 §2) [E2]. Se mantiene ese ancla.
- **Tareas e hitos por horas** (`PA:L384-L393`; `PC:L382-L389`) [E2]:
  - T1 y T2 cierran en el Encuentro 1, a las 16 h;
  - T3 (arquitectura, ADR, diccionario v1 e informe preliminar) cierra en el Encuentro 2, a las 32 h;
  - T5 tiene la primera integración a las 36 h;
  - T8 se valida en el Encuentro 3, a las 51 h;
  - la fase 4 ocupa las horas 52 a 60 (`PM:L47`), con T9 y T10, y T10 es el Encuentro 4.
- **El nivel decide en qué tramo de horas cae cada unidad** (`N10` §5.4) [E2]:
  - **esencial:** el compromiso de 60 h (`PC:L178`);
  - **complementario:** los Bloques 1 y 2, hasta las 136 h (`PC:L179`);
  - **opcional:** el Bloque 3 o lo que el Plan no necesita, hasta el techo de 200 h (`PM:L45`).
- **Lo que no se puede anclar:** las horas de cada unidad. El Plan da horas por fase (16, 8, 27 y 9; `PM:L47`) y por encuentro, no por tema. El recorrido de §3.2 fija **orden y tramo**, no duración.

### 3.2 Recorrido esencial, dentro de las 60 h

| Tramo del Plan | Unidades, en orden | Por qué ahí |
| --- | --- | --- |
| Base, en paralelo desde el inicio | U-N1.0 (C#); U-N6.1 (Git) | Esenciales como capacidades de base (`N10` §5.4); prerrequisito de la T5 |
| T1–T2, hasta las 16 h | U-N7.1 (parte esencial), U-N7.2, U-N7.3; U-N9.1, U-N9.2 (sin T-N9.2.5) | Relevamiento con geometría, glosario, dominio, catálogo e historias (`PA:L384-L385`) |
| T3, hasta las 32 h | U-N1.1 → U-N1.2 → U-N1.3 → U-N1.4, con U-N7.4 en paralelo; U-N1.7 (ADR); U-N2.1 (del diccionario al esquema); T-N9.3.5 y T-N9.4.5 (factibilidad A y C), con su base T-N9.3.1, T-N9.3.2, T-N9.4.1 y T-N9.4.3 | ADR a las 32 h (N1 §4, U-N1.7); secciones del estudio (N9 §4) |
| T4 | U-N7.5; U-N7.7; U-N7.6 en su parte esencial (Sprint Goal, Daily Scrum, Review); U-N5.6; la forma de las métricas de T-N5.7.3; la matriz de U-N3.4 | Lista priorizada, terminado, riesgos, métricas y matriz de permisos (`PC:L340`) |
| T5, primera integración a las 36 h | U-N6.2, U-N6.3; U-N1.5 con U-N5.1 y U-N5.2; U-N1.6 con la prueba de arquitectura (§6, K-I.2); U-N3.5 | Esqueleto, versiones fijadas, secretos fuera (`PC:L341`) |
| T6–T7, hasta las 51 h | U-N2.2 → U-N2.3 → U-N2.4 → U-N2.5 (vía aplicación); U-N3.1 → U-N3.2 → U-N3.3 → U-N3.4 (niveles 1 y 2) → U-N3.6; U-N5.3, U-N5.4; U-N4.1 → U-N4.2 → U-N4.3 → U-N4.5; U-N6.4, U-N6.5 | Porciones verticales con la API antes de la pantalla (`PC:L232`; `PA:L239`, punto 3) |
| T8, validada a las 51 h | U-N5.7; U-N4.7 (la prueba de usabilidad del alta) | Pruebas, aceptación, usabilidad breve y defectos (`PC:L344`) |
| T9–T10, horas 52 a 60 | T-N6.5.4 (guía de instalación); la documentación de usuario es hueco (§4, H-1) | Manual, guía, avisos de terceros y defensa (`PA:L392-L393`) |

**Ruta C, por la misma porción.** N8 se estudia después de U-N1.5, U-N5.2 y U-N7.3, porque toma la arquitectura, la intención y la verificación (N8 §6). Se aplica sobre la porción conducida de E1 (`N10` §3.6, punto 3). **Si N8 entra en las 60 h es una fila de alcance**, y va al lote (§8, L-1).

### 3.3 Lo que va a las 200 h

| Tramo | Unidades o temas | Ancla del nivel |
| --- | --- | --- |
| Complementario (Bloques 1 y 2, hasta las 136 h) | U-N2.6; U-N2.5 desde QGIS; U-N3.4 (cuentas de técnico y de consulta); U-N4.4; U-N4.6; la práctica de U-N9.3 y U-N9.4; T-N9.2.5 (prueba exploratoria del KMZ); la restauración en contenedor de U-N6.5 | §4 de cada núcleo, fila «Nivel» |
| Opcional (Bloque 3, o sin necesidad en el Plan, hasta las 200 h) | U-N1.8; U-N3.7; U-N4.8; U-N5.5; U-N6.6 (opcional condicionado); U-N9.5; Sprint Planning, Sprint Backlog y Retrospective de U-N7.6 (§7, P-5) | §4 de cada núcleo; `N10` §5.4 |
| Sin fuente hasta que se decida | Las cuatro unidades de N8 fuera del núcleo mínimo | N8 §4.0; §8, L-1 |

U-N5.8 se parte: su parte de CI sigue el nivel de U-N6.6, y su parte de verificación de la spec sigue a N8 (§6, K-I.4).

## 4. Matriz de cobertura

Las 16 capacidades son las de R1 §3, con sus anclas en el Plan [E2]. La cobertura sale del §1.2 y del §4 de cada núcleo.

| # | Capacidad que exige el proyecto | Unidad o unidades que la cubren | Estado |
| --- | --- | --- | --- |
| 1 | C# sobre .NET 10 y arquitectura limpia | U-N1.0 a U-N1.6; versiones fijadas en U-N6.3 | Cubierta |
| 2 | Blazor Interactive Server | U-N4.1 a U-N4.7 | Cubierta |
| 3 | Web API con OpenAPI; el caso de uso se expone y se prueba antes de su pantalla | U-N3.1, U-N3.2; U-N5.3 | Cubierta |
| 4 | Identidad y autorización en el servidor, con cuentas separadas | U-N3.3, U-N3.4; vista por nivel en U-N4.5 | Cubierta. La equivalencia con ASP.NET Core Identity va SIN VERIFICAR (§7, P-12) |
| 5 | PostgreSQL con PostGIS, estructura versionada y datos iniciales repetibles | U-N2.2, U-N2.3, U-N2.4 | Cubierta |
| 6 | Geometría, SRC único y KML/KMZ | U-N9.2; T-N2.2.3 | Cubierta. El SRC es «(dato a completar)» del organismo (N9 §6) |
| 7 | QGIS conectado a PostGIS | U-N9.3 | Cubierta |
| 8 | Leaflet con OpenStreetMap, aislado | U-N9.4; el puerto de U-N1.3; la interop de U-N4.6 | Cubierta |
| 9 | Docker: base, API y panel juntos | U-N6.2, U-N6.4, U-N6.5 | Cubierta |
| 10 | Pruebas unitarias y de integración contra PostGIS real; aceptación y usabilidad | U-N1.5; U-N5.1 a U-N5.4, U-N5.6, U-N5.7; U-N4.7 | Cubierta |
| 11 | Git: ramas cortas, revisión por un compañero, secretos fuera | U-N6.1; U-N3.5 | Cubierta |
| 12 | Modelado de dominio y datos, ADR, historias «dado, cuando, entonces» | U-N7.2 a U-N7.4; U-N1.4, U-N1.7; U-N2.1, U-N2.4 | Cubierta, con la asignación del diccionario de §7, P-7 |
| 13 | Trazabilidad de escritura desde panel, API y QGIS | U-N2.5; U-N3.6 | Cubierta (dueño en §5, S-1) |
| 14 | Respaldo y restauración | U-N2.6; la restauración en contenedor de U-N6.5 | Cubierta (complementaria) |
| 15 | Documentación técnica y de usuario; licencias y avisos de terceros | T-N6.1.4 y T-N6.5.4 (licencia, avisos y guía de instalación); U-N1.7 (licencia de un paquete); T-N9.4.6 (condiciones del fondo de mapa) | **Parcial:** huecos H-1 y H-2 |
| 16 | Prueba exploratoria y estudio de factibilidad | T-N9.2.5 (KMZ); secciones A, B y C del estudio en T-N9.4.5, U-N9.2 y T-N9.3.5 | Cubierta |

**Huecos** (P1 por `002` §4: «un tema que el proyecto necesita y falta») [E4]:
- **H-1. Guía de usuario por nivel** (`PC:L345`). Ninguna unidad la trata y el mapa no la asigna [E1, N4 §1.2]. Su insumo existe: los flujos `FLU-` y la vista por nivel (N4 §6). No se crea unidad, porque ningún núcleo trae su contenido. Queda A CONSTRUIR en la segunda instancia, salvo que el diseñador del caso le proponga dueño.
- **H-2. Manual técnico de la T9** (`PA:L392`). U-N6.5 cubre sólo la guía de instalación (T-N6.5.4) [E1: `grep -c -i manual` coincide sólo en N7, con otro sentido]. Mismo tratamiento que H-1.

Los dos van al dictamen como huecos P1. No son preguntas para quien pidió: el Plan ya dice que hacen falta.

## 5. Solapamientos

**Criterio.** El dueño es el núcleo cuya unidad produce el artefacto que el Plan pide; los demás lo citan y no lo vuelven a enseñar (`N10` §3.2, condición 3: cada respuesta entrega el artefacto que la siguiente necesita).

| Id | Tema | Núcleos | Dueño | Motivo, con ancla |
| --- | --- | --- | --- | --- |
| S-1 | Fecha y autor de cada escritura | N2 (U-N2.5), N3 (U-N3.6) | **N2** el registro; N3 la identidad | Trazabilidad «por panel, API o QGIS» (`PA:L261`), y QGIS abre las tablas directamente (`PC:L233`) [E2]: la base es el único punto común |
| S-2 | Unitarias de las reglas | N1 (U-N1.5), N5 (U-N5.2) | **N5**; N1 abre la primera | N1 §1.2; `MAPA` §3 (R6 §3.4) [E2] |
| S-3 | Usabilidad breve del alta | N4 (U-N4.7), N5 (U-N5.7) | **N4** el guion; N5 lo planifica y registra defectos | N4 §6; `PC:L344` [E2] |
| S-4 | Licencias | N1 (U-N1.7), N6 (T-N6.1.4, T-N6.5.4), N9 (T-N9.4.6) | **N6** licencia y avisos del repositorio; N1 la de un paquete; N9 la del fondo de mapa | T5 y T9 (N6 §7, K-N6.d) [E2]. Confirma la asignación que K-N6.d elevó |
| S-5 | Git, ramas y revisión | N6, N7 (U-N7.4), N8 (U-N8.3) | **N6** (U-N6.1) | `PC:L341`; `PA:L280`; N6 §6 [E2] |
| S-6 | Integración continua | N5 (U-N5.8), N6 (U-N6.6) | **N6** el pipeline; N5 qué pruebas corren | N6 §6 [E2]; nivel en §6, K-I.4 |
| S-7 | Base de las pruebas en contenedor | N5 (U-N5.4), N6 (U-N6.2, U-N6.5) | **N6** | `PC:L236` [E2]; N5 §4 |
| S-8 | Secretos fuera del repositorio | N3 (U-N3.5), N6 (U-N6.1) | **N3** | `PA:L262`; N3 §4 [E2] |
| S-9 | Versiones fijadas y `global.json` | N1 (pregunta de apoyo de §3), N6 (U-N6.3) | **N6** | T5, «versiones fijadas» (`PC:L341`); N6 §4 [E2] |
| S-10 | Respaldo y restauración | N2 (U-N2.6), N6 (U-N6.5) | **N2** | N6 sólo prueba la restauración en contenedor limpio, complementaria (N6 §4) [E2] |
| S-11 | Geometría en la base | N2 (T-N2.2.3), N9 (U-N9.2, U-N9.3) | **N9** concepto, SRC y funciones; N2 mapeo y migración | N9 §6 [E2] |
| S-12 | Interop con JavaScript | N4 (U-N4.6), N9 (U-N9.4) | **N4** la general; N9 el componente de mapa | N9 §6, T-N9.4.7 [E2] |
| S-13 | Captura sin conexión | N4 (U-N4.8), N9 (U-N9.5), N3 (U-N3.7) | **N4** el cliente; N9 el mapa en el campo | Opcionales por la etapa 5 (`PM:L95-L97`) [E2]; para el caso, §7, P-4 |
| S-14 | Criterio de aceptación | N7 (U-N7.3), N5 (U-N5.6), N8 (U-N8.2) | **N7** lo escribe; N5 lo vuelve caso; N8 lo usa en la spec | `PC:L338`; §6 de N7, N5 y N8 [E2] |
| S-15 | Definición de terminado | N7 (U-N7.5), N5 (U-N5.6) | **N7**; N5 la verifica | *The Scrum Guide* [25] en `PA:L239` [E2] |

Ningún tema queda sin dueño ni se enseña dos veces. Los quince casos tienen la misma raíz: la frontera entre quien produce un artefacto y quien lo consume.

## 6. Contradicciones entre núcleos

Las cinco se resuelven con ancla; ninguna se eleva.

**K-I.1 · ¿El panel usa `Application` en el proceso o consume la API?** (K-N1.a, elevada por N1, N3 y N4.)
- **Hechos.** El Plan dice reglas «compartidas por panel y API» (`PC:L230`) y «cada caso de uso se expone y se prueba antes de su pantalla» (`PC:L232`) [E2]. `ARQ` admite el cliente en el mismo proceso «Solo si […] es el único. La señal para dejar de hacerlo es la aparición de un cliente remoto» (`ARQ:L2424`) [E2]. El panel del Knowledge «llama a `/api/v1` por `HttpClient` **en loopback**, así atraviesa el pipeline […] en vez de saltárselo» (`KB-PANEL:L149`) [E2].
- **Resolución: el panel consume la API**, en el mismo host y por loopback. Dos fuentes independientes lo sostienen: el proyecto tiene API desde el principio, así que no se cumple la condición «es el único» de `ARQ`; y el Knowledge del panel elige esa vía para que la autorización no se saltee. Concuerda con el orden del Plan: la pantalla consume lo que ya se expuso y se probó.
- **Consecuencias.** El esquema de la API pasa a esencial para el panel (N3 §7). La identidad del panel viaja con la cookie en loopback (`KB-PANEL:L210`) [E2], así que la «propagación de identidad» de N3 sube de opcional a esencial en esa forma. `Contracts` (T-N1.6.3) es esencial. EJ-N1.14 queda desbloqueado. El ADR de la T3 sigue siendo del proyecto: el temario enseña el criterio de `ARQ:L2424`.

**K-I.2 · Nivel de la prueba de arquitectura: N1 la marca opcional; N5 la toma.**
- **Hechos.** N1 la hace opcional porque «el Plan no la pide» (N1 §4, U-N1.6). N5 cita la fuente primaria: la T4 define la métrica de mantenibilidad como «dirección de dependencias entre capas […] con pruebas en verde en cada integración» (`FPT:L623-L625`) [E2].
- **Resolución: esencial,** en N5 (EJ-N5.14) y referida desde U-N1.6. Donde el índice (`PC`) y la fuente primaria (`FPT`) difieren, manda la primaria (N5 §0, sigla `FPT`).
- **Motivo de fondo.** Las referencias entre proyectos de K2 no impiden que alguien agregue una referencia prohibida, y la métrica pide una prueba que lo detecte.

**K-I.3 · Aceptación: «automatizada» (N7) o «demostrada y trazada» (N5).**
- **Hechos.** N7 entrega a N5 «aceptación automatizada» (N7 §1, L74). La definición de terminado dice «criterios de aceptación demostrados ante un compañero» (`PA:L239`, punto 1), y la T8, «aceptación vinculada a historias» (`PC:L344`) [E2].
- **Resolución: rige N5,** porque el Plan pide demostración y vínculo, no automatización; la automatización queda opcional. La frase de N7 §1 se corrige en el dictamen (esta carta no toca núcleos).

**K-I.4 · Nivel de la CI y vía de la base de las pruebas** (K-N6.e).
- **Resolución.** La CI es **opcional condicionada** en N6 y en N5, porque el Plan dice «CI si se provee» y deja el entorno de CI «a confirmar», con «pruebas locales» (N6 §4, U-N6.6: `A:L352`, `A:L466`) [E2]. «Pruebas en verde en cada integración» (`FPT:L625`) se cumple con pruebas locales antes de integrar.
- **Base de las pruebas.** Es la de **Compose**, porque el Plan fija «base, API y panel en contenedores levantados juntos» (`PC:L236`) [E2]; N5 ya reconoce que Testcontainers era «una segunda candidata que nadie pidió» (N5 §2). Testcontainers queda opcional.

**K-I.5 · Versiones** (K3 frente a N9 §11, a).
- **Resolución.** .NET 10 LTS en todo ejemplo (N1 §7, K3). Para Leaflet, la **1.9.4**: es la que `LF-REF` lista como estable, y la otra es la 2.0.0-beta.6 (N9 §11, a). El Plan pide versiones fijadas (`PC:L341`) [E2], y una beta no lo es para un novel.

## 7. Preguntas abiertas de los núcleos y de los folios de ronda

Son las de `005` §4 y `006` §5 y las de las secciones de preguntas de cada núcleo.

| Id | Pregunta (origen) | Decisión | Ancla |
| --- | --- | --- | --- |
| P-1 | ¿Los tutores evalúan con la definición de terminado? (N10 §12.1) | Se eleva | §8, L-4 |
| P-2 | ¿Se sostiene la lectura de «integrativa»? (N10 §12.2) | **Se sostiene.** Las tres cosas que integra salen de la misma línea del pedido y de F5 | `001:L38`; `001:L31-L34`; N10 §3.6 [E2] |
| P-3 | El mismo caso con B y con C sobre un esqueleto (EJ-N1.16) | **Se adopta** como espina del caso. Pasa al diseñador del caso | F5 (`002` §1) [E4]; N10 §3.6, punto 3; EJ-N8.10 (N8 §6) |
| P-4 | ¿El caso incluye E5, la captura sin conexión, y el depósito con tus? (K14; N4 §7.1; N9 §7.3) | **El caso esencial va sin E5;** E5 y tus quedan como extensión opcional. Si se incluyen, el contenedor es de N6 | La carga móvil es la etapa 5, la última (`PM:L95-L97`); la idea es fuente temática y no de alcance (`001:L40`) [E2] |
| P-5 | ¿U-N7.6 cabe en U-N7.5 y U-N7.7? ¿Qué nivel tienen Sprint Planning, Sprint Backlog y Retrospective? (PA-N7.1; K8.4) | **No se funde,** porque U-N7.6 conserva la secuencia del caso que funciona (N7 §7, K9). Esas tres partes son **opcionales**: F7 fija la forma, no el nivel | `N10` §5.4; el Plan no tiene análogo [E1, N7 §4: `grep -c 'retrospec'` da 0] |
| P-6 | ¿No usar `ESQ` como realización pide la ficha de excepción? (H-N2.5) | **No pide ficha: cumple la regla del padre** (desarrollo abajo) | `MSV:L28-L36`; `EXC:L92-L93` [E2] |
| P-7 | ¿Qué núcleo enseña a escribir el diccionario v1? (N2 §8.6) | **N2,** en U-N2.1, junto con T-N2.1.4; N7 aporta el glosario (T1) y el catálogo (T2) | Capacidad 12 agrupa «diccionario, diagrama de entidades, catálogo» (`PC:L338-L339`) y U-N2.4 ya es el catálogo [E2] |
| P-8 | ¿El panel muestra fecha y autor? (N4 §11.1) | **No se agrega:** ninguna fuente lo pide | F19 [E4]; `PA:L261` pide registrarlos, no mostrarlos |
| P-9 | ¿Siguen vigentes los ID de N3 que cita N4? (N4 §11.2) | **Sí:** U-N3.1, U-N3.3, U-N3.4 y U-N3.6 tienen en N3 1.1 el mismo tema que N4 les atribuye | [E1] `grep -n '^### U-N3'` sobre N3 |
| P-10 | ¿El asistente de C corre en el entorno fijado? (N6 §11.1) | **Sí:** U-N8.3 usa el entorno de U-N6.3 | «Versiones fijadas» de la T5 (`PC:L341`) [E2] |
| P-11 | SRC, funciones de PostGIS y fusión de EJ-N9.6 y EJ-N9.7 (N9 §11, b a d) | SRC como parámetro ILUSTRATIVO (N9 §6). Funciones: A CONSTRUIR en la segunda instancia, con la referencia oficial. Los ejemplos **no se funden**: EJ-N9.7 muestra el aislamiento | `PA:L260`; `PC:L234`; la propuesta de fusión es [C] |
| P-12 | Equivalencia con ASP.NET Core Identity (N3) | **SIN VERIFICAR;** se verifica en la segunda instancia, abriendo la página oficial | N3 §8, insumo 5; ya no depende de K-N1.a (§6) |
| P-13 | Motor en Windows y digest (K-N6.c; N6 §11.2 y 3) | El digest sigue opcional hasta que se confirme el destino. El motor se eleva | `A:L466` (N6 §7); §8, L-3 |
| P-14 | Fase del producto, autor desde QGIS, Plan T-24 y SAER (N2 §8.1, 2, 4 y 5) | T-N2.3.4 sigue opcional. El autor desde QGIS lo decide el ADR de la T3, y el temario lo enseña como pregunta de ADR (U-N1.7). El SAER queda SIN VERIFICAR para la segunda instancia. El T-24 se eleva | N2 §4.5 y §8; §8, L-5 |
| P-15 | Nivel de C y uso de asistentes en la PPS (K-N8.1, K-N8.2) | Se elevan | §8, L-1 y L-2 |
| P-16 | Referencias rotas (K18) y stack de la Encuesta (K22) | K18 pasa al dictamen como observación, con la tabla de N10 §9. K22: el temario no da por decidido ese stack | `002` §5 [E4]; R3 §8 |

**P-6, desarrollo.**
1. El padre dice que un producto carga el contrato más «**una**» de las dos realizaciones «según su ADR de persistencia», y que «No se cargan los dos» (`MSV:L31-L35`) [E2].
2. `MSV` se carga con «persistencia SQL Server por procedimientos almacenados y DataManager» (`MSV:L7`). `ESQ` se carga «después de haber cargado el padre» (`ESQ:L7`) [E2].
3. El Plan fija PostgreSQL (`PC:L233`) [E2].
4. `EXC` define lo que rige como «las piezas de la base cuya `Condicion-de-carga` cumple la tarea» (`EXC:L92`), y la excepción sólo nace cuando se deja de seguir un documento que rige (`EXC:L93`) [E2].

`MSV` y `ESQ` no cumplen su condición de carga en este proyecto, así que no rigen la realización. Tomar `EFL` (`KB/Knowledge-Versionado-Esquema-Base-De-Datos-EF-Layer.md`, la otra realización) es aplicar la regla del padre, no apartarse de ella. F13 se cumple porque la mesa leyó `ESQ` y lo usa como contraste (N2 §7.1).

## 8. Lote para quien pidió

Sólo lo que el árbol no contesta.

**L-1 · Alcance: ¿qué nivel tiene el foco C?** El pedido hace de C un foco principal (F5), pero el Plan no nombra SDD [E1, N8 §1.2]. Opciones:
- **(a) recomendada:** el núcleo mínimo de C (la spec de E1, T-N8.2.2, y la verificación contra la spec, T-N8.4.1) es esencial como ruta alternativa de la porción conducida, y el resto de N8 es opcional (N8 §4.0);
- (b) todo N8 opcional, dentro de las 200 h;
- (c) todo N8 esencial.

SI NO RESPONDÉS: no se asienta, porque es una fila de alcance. N8 queda en el temario con «nivel: sin fuente» y el dictamen la presenta pendiente.

**L-2 · ¿La PPS permite usar asistentes de IA, y con qué datos?** (K-N8.2.) Ninguna fuente lo dice, y el «código abierto, sin excepciones» abarca lenguaje, marco y librería de mapa, no las herramientas (`PC:L221`, citado en N8 §7.3). Recomendada: se permiten, sin datos reales de SigmaVial (`S:README.md:L72`, citado en R1 §7) ni del organismo; confirman los tutores.

SI NO RESPONDÉS: no se asienta, porque es autoridad y alcance. Las actividades de C usan sólo datos ILUSTRATIVOS.

**L-3 · ¿Qué motor de contenedores usa una estación Windows del organismo?** (K-N6.c.) El Plan excluye Docker Desktop en el organismo y deja el entorno «a confirmar» (N6 §7: `A:L422-L423`, `A:L466`). Recomendada: los ejemplos son neutrales al motor (Compose y la línea de comandos) y el organismo fija el motor.

SI NO RESPONDÉS: rige la recomendada. La licencia de Podman sigue SIN VERIFICAR.

**L-4 · ¿Los tutores evalúan con la definición de terminado?** (N10 §12.1.) `PA:L239` define cuándo una tarea está terminada, no con qué evalúan. Recomendada: la evaluación de cada unidad (`N10` §5.5) se ancla a la definición de terminado, y si los tutores usan otro criterio, se reancla.

SI NO RESPONDÉS: rige la definición de terminado.

**L-5 · ¿Se trabaja con el Plan en su corte T-22 o se da acceso al T-24?** (K16; N2 §8.4.) El T-24 vive en otro repositorio y varios anexos llevan «⚠ T-24» (R1 §7). Recomendada: T-22, con la marca «corte T-22» en las anclas afectadas.

SI NO RESPONDÉS: rige T-22 con la marca.

## 9. Lo que revisé y está bien

1. Los diez núcleos terminan en «Sigue: integración (WF3) · presidencia» [E1: `tail -1` sobre los diez, una sola línea distinta con cuenta 10]. Ninguna aplicación quedó a medias.
2. `MSV:L28-L36` dice lo que N2 §7.1 le atribuye: «una de las dos realizaciones de igual rango» y «No se cargan los dos» [E1: `sed -n '28,36p'`].
3. La nota ² de `ARQ` está en la línea que cita N1 (`ARQ:L2424`) [E1: `sed -n '2418,2428p'`].

Sigue: caso de estudio · diseñador del caso
