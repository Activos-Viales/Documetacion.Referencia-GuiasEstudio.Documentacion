| Fila | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | diseñador del caso de estudio |
| Corrige | — · **Errata 2.1.3** (2026-12-10, fase 1163; `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §2): §5.1, §5.2 (Intención y Proceso), §5.3 y §5.4, marcadas «errata 2.1.3» |
| Secciones leídas | Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas: índice y §3.3 (`KB-MESA:L282-L295`). Además: `001`; `002` §1–§5; folios 003–006; `MAPA` §1–§4; `COH` entero; `IDEA` §1–§5 y Decisiones; R1 §2, §5; R3 §4, §5; §5 de N1 a N9; N10 §3.4–§3.6, §5.4–§6, §7.3, §8; N8 §4.0, §7.1; N7 §3.2; las líneas del Plan citadas |

# Caso de estudio del temario de activos viales (NI)

## Índice

0. [Convención de anclas](#0-convención-de-anclas)
1. [El caso](#1-el-caso)
2. [Escenarios del caso](#2-escenarios-del-caso)
3. [Árbol de ejemplos](#3-árbol-de-ejemplos)
4. [Incrementos del caso](#4-incrementos-del-caso)
5. [La misma porción bajo los dos métodos](#5-la-misma-porción-bajo-los-dos-métodos)
6. [Pruebas de concepto de integración](#6-pruebas-de-concepto-de-integración)
7. [Riesgos del caso para noveles](#7-riesgos-del-caso-para-noveles)
8. [Lo que revisé y está bien](#8-lo-que-revisé-y-está-bien)

## 0. Convención de anclas

Raíz: `/vm_ext/workspaces/workspace-dev`.

| Sigla | Ruta |
| --- | --- |
| `CT/` | `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/` |
| `N1` … `N10` | Documentos de núcleo 1.1 en `CT/OUTPUTs/Bitacoras/Nucleos/`, citados por sección |
| `MAPA`, `COH` | `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md`, `…/00-Cohesion-Global.md` |
| `R1`, `R3` | `CT/OUTPUTs/Bitacoras/Relevamiento/R1-Proyecto-SigmaVial-Y-Plan.md`, `…/R3-Lab-E2E-Y-Lab-Ideas.md` |
| `001`; `002` … `006` | Evidencia 001 y actuaciones 002 a 006 de `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/` |
| `PM`, `PC`, `PA` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/` `00_MASTER-INDEX.md`, `01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md` |
| `IDEA` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md` |
| `KB-MESA` | `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md` |

Clases de `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3: [E1] comando con salida (2026-12-06, con `grep`, `sed` y `wc`); [E2] cita con archivo y línea, o núcleo con sección; [E3] contraejemplo; [E4] restricción del folio 002; [C] conjetura, que sólo funda una pregunta.

**Regla de este informe.** El pedido manda «proponer en base al Temario elaborado un caso de estudio» (`001:L64`) y usar la idea para «ejemplos puntuales y de integración demostrativa» (`001:L40`) [E2]; la integración no agrega contenido (`001:L85`) [E4]. Por eso el caso **no crea ejemplos**: ordena los 126 `EJ-…` de los núcleos. Lo que agrega son rótulos (`I0`…`I7`, `IC`, `X`, `ID-n`, `PdC-n`) y ubicaciones, marcadas **PROPUESTA DEL DISEÑADOR**.

## 1. El caso

### 1.1 Problema y actores, según la idea

**Problema.** Un organismo vial «tiene que conocer el estado de sus caminos y puentes para planificar su mantenimiento» (`IDEA:L21-L22`), y «lo relevado tiene que llegar a planeamiento completo, ubicado en el mapa y con su evidencia, para que se pueda valorar y convertir en tareas de reparación» (`IDEA:L28-L29`) [E2]. La forma actual y la magnitud de un distrito de 1.700 km son supuestos de la idea (`IDEA:L34-L46`); el caso no los usa como dato.

**Actores de la idea** (`IDEA:L61-L67`) [E2] y su lugar en el caso:
- **Planeamiento** (`L61`): entra como usuario de carga del Plan (`PA:L206`).
- **Consulta** (`L64`): entra como nivel 1 (`PA:L207`).
- **Administración** (`L65`): entra por el primer arranque que crea el administrador (`IDEA:L200`; EJ-N3.9).
- **Cuadrilla de inspección** (`L63`): sólo en la extensión `X` (E5).
- **Responsable de revisión** (`L62`), **cuadrilla de mantenimiento** y **relevador automático** (`L66-L67`): fuera (§1.3).

Se suman los actores del Plan: practicantes A, B y C (`PC:L275-L277`), tutores (R1 §2) y técnico QGIS (`PA:L220`) [E2].

### 1.2 Alcance acotado para noveles, anclado al Plan

La idea es **fuente temática, no de alcance** (`COH` §7, P-4) [E2]. El alcance es el compromiso de 60 h: «relevamiento (incluida la geometría); catálogo v1; diseño, diccionario e informe preliminar de factibilidad; consulta de zonas y rutas iniciales y tramo con superficie; bacheo o daño de pavimento sobre el patrón común; niveles 1 y 2 y fecha y autor desde la aplicación; API y panel en contenedores con pruebas contra base real; documentación, traspaso y defensa» (`PC:L178`) [E2]. El Plan lo parte en «tres incrementos (1.º sin datos espaciales = compromiso; 2.º y 3.º = Bloques 1 y 2)» (`PC:L340`) [E2], y el caso adopta esa partición.

**Qué toma el caso de la idea:** sólo lo que coincide con el Plan.

| Idea | Ancla | En el caso | Ancla del Plan |
| --- | --- | --- | --- |
| Catálogo de rutas y tramos con progresiva | `IDEA:L73` | Zona, ruta y tramo con superficie (E1) | `PA:L205` |
| Catálogo cerrado con código estable | `IDEA:L78` | Catálogo v1 que rechaza lo inválido (E2) | `PA:L206` |
| Cuentas con su rol | `IDEA:L65` | Niveles 1 y 2 en el servidor | `PA:L207` |
| Origen de cada observación | `IDEA:L76` | Fecha y autor sin suplantación | `PA:L208`, `L261` |
| Leaflet con OpenStreetMap | `IDEA:L197` | Mapa del 2.º incremento | `PC:L399` |
| Blazor Interactive Server y PostgreSQL | `IDEA:L193-L194` | Panel y base del esqueleto | `PC:L231`, `L236` |

La correspondencia es **parcial**: en la idea, «bache» clasifica una observación de relevamiento; en el Plan, «bacheo o daño de pavimento» es un tipo de elemento de inventario (`PM:L88`). N7 lo advierte en EJ-N7.5: «trata de relevamiento y no de inventario (K14)» (N7 §5) [E2].

### 1.3 Qué queda afuera y por qué

| Afuera | Idea | Motivo |
| --- | --- | --- |
| Captura MAUI sin conexión, SQLite local, ingreso con bloqueo del teléfono | `L89`, `L195-L196` | La carga móvil es la etapa 5, la última (`PM:L95-L97`); Blazor Server «no funciona sin conexión» (`PC:L231`). Pasa a `X` (P-4) |
| Depósito de evidencias con tus | `L90`, `L198` | No está en el stack del Plan (`PC:L229-L237`, R1 §2) |
| Proyectos, cuadrillas, zonas de interés, conversación, revisión, tareas correctivas | `L74-L81`, `L101-L176` | No están en el compromiso (`PC:L178`) ni en los Bloques 1 y 2 (`PC:L399`, `L401`) |
| IA, aplicación conversacional, trazas, relevador automático | `L92-L95` | La idea los deja fuera de la versión |
| devcontainer e IIS | `L199` | El Plan fija Docker (`PC:L236`); EJ-N6.8 es contraejemplo (N6 §5) |
| ESC-02 a ESC-08 de SigmaVial; HDM-4 | — | Contexto de dominio (`MAPA` §1.1); fuera del sistema (`PM:L87`) |
| Datos reales de SigmaVial o del organismo | — | K22; datos «realistas pero sintéticos» (N10 §3.5) |

```mermaid
flowchart LR
  IDEA[Idea RTV-V1 · fuente temática] -->|tramo, catálogo, roles, autoría, mapa| CASO[Caso NI]
  PLAN[Plan · compromiso PC:L178] -->|alcance e incrementos| CASO
  IDEA -.->|captura sin conexión, tus, revisión| X[X opcional o afuera]
```

## 2. Escenarios del caso

Son los E# del marco (`MAPA` §1.1). Hay **una sola columna conducida**, E1 → E2: «el alta del tramo con superficie entrega la fila que usa el alta del bacheo», y los demás escenarios son «variaciones de ese mismo caso» (N10 §3.5) [E2].

| Id | Escenario | Papel | Incr. | Ancla |
| --- | --- | --- | --- | --- |
| E7 | Del problema a las tareas | Abre el caso | I0 | `PC:L338-L340` |
| E1 | Alta de tramo con superficie, consulta de sólo lectura | Columna conducida; porción comparada B/C | I2, IC | `PA:L205` |
| E2 | Alta de bacheo con catálogo | Usa la fila de E1 | I3 | `PA:L206` |
| E4 | Contenedores desde cero en otra computadora | Cierre del compromiso | I5 | `PA:L205`; `PC:L236` |
| E3 | Geometría desde QGIS con cuenta propia | Variación de los Bloques 1 y 2 | I6, I7 | `PA:L220-L222` |
| E5 | Relevamiento sin señal | Extensión opcional | X | `IDEA:L113-L129`; P-4 |
| E6 | Revisión con agrupamiento | Extensión opcional | X | `IDEA:L168-L170` |

Contextos (`MAPA` §1.2): C1 en IC; C3 en la partición I2–I5 frente a I6–I7; C4 en E1; C5 en el «tramo incompleto» de I7 (`PC:L401`); C2 sólo en `X`.

## 3. Árbol de ejemplos

### 3.1 Árbol

Los nodos `ID-1` a `ID-3` son PROPUESTA DEL DISEÑADOR: composiciones nombradas de `EJ-…` existentes, no ejemplos nuevos.

```mermaid
flowchart LR
  subgraph P[Puntuales por unidad]
    P7[N7] & P1[N1] & P2[N2] & P3[N3] & P4[N4] & P5[N5] & P6[N6] & P9[N9] & P8[N8]
  end
  subgraph I[Integración parcial]
    I76[EJ-N7.6 descenso]
    I2I[EJ-N2.I migrar y sembrar]
    I3[EJ-N3.9, 3.11, 3.15]
    I4[EJ-N4.10–4.12, 4.14]
    I5[EJ-N5.8, EJ-N6.11]
    I9[EJ-N9.4, 9.5, 9.I]
  end
  subgraph D[Integración demostrativa]
    D1[ID-1 Compromiso desde cero · E1→E2→E4]
    D2[ID-2 Misma porción con B y C]
    D3[ID-3 Tramo en el mapa · E1→E3]
  end
  P7 --> I76 --> D1
  P1 & P2 & P6 --> I2I --> D1
  P3 --> I3 --> D1
  P4 --> I4 --> D1
  P5 & P6 --> I5 --> D1
  P2 & P9 & P4 --> I9 --> D3
  P8 & I76 --> D2
  D1 --> D2 & D3
```

`ID-2` es EJ-N1.16 con EJ-N8.10; `ID-3` es EJ-N9.I con su base. Ambos parten de `ID-1`.

### 3.2 Tabla de ejemplos

Una fila por `EJ-…` [E1: `grep -c '^| EJ-'` da 16, 14, 15, 18, 14, 17, 11, 10 y 11 en N1 a N9, y 0 en N10: 126]. La unidad sale del tema que declara el §5 del núcleo. **Estado:** E, existente; E\*, existente sin salida registrada, que cuenta como A CONSTRUIR hasta pasar G2 (N10 §6.2); Er, sólo en el remoto (K17); Ext, externo; AC, A CONSTRUIR. **Incremento:** §4; `X`, opcional; `R`, lectura de referencia.

| EJ | Unidad | Estado | Incr. |
| --- | --- | --- | --- |
| EJ-N1.1 | U-N1.1 | E | I1 |
| EJ-N1.2 | U-N1.3 | E\* | I1 |
| EJ-N1.3 | U-N1.3 | E | I1 |
| EJ-N1.4 | U-N1.4 | E | I2 |
| EJ-N1.5 | U-N1.5 | E | I2 |
| EJ-N1.6 | U-N1.6 | E | I1 |
| EJ-N1.7 | U-N1.3 | E\* | I1 |
| EJ-N1.8 | U-N1.6 | Er | I1 |
| EJ-N1.9 | U-N1.7 | E | I0 |
| EJ-N1.10 | U-N1.2 | Ext | R |
| EJ-N1.11 | U-N1.6 | AC | I1 |
| EJ-N1.12 | U-N1.4 | AC | I2 |
| EJ-N1.13 | U-N1.5 | AC | I2 |
| EJ-N1.14 | U-N1.3 | AC | I1 |
| EJ-N1.15 | U-N1.7 | AC | I0 |
| EJ-N1.16 | U-N1.5 | AC | IC |
| EJ-N2.1 | U-N2.1 | E | I2 |
| EJ-N2.2 | U-N2.1 | E | I2 |
| EJ-N2.3 | U-N2.1 | E | I3 |
| EJ-N2.4 | U-N2.3 | E | I2 |
| EJ-N2.5 | U-N2.3 | E | I2 |
| EJ-N2.6 | U-N2.2 | E\* | I2 |
| EJ-N2.7 | U-N2.1, U-N2.3 | AC | I2 |
| EJ-N2.8 | U-N2.3 | AC | I2 |
| EJ-N2.9 | U-N2.4 | AC | I3 |
| EJ-N2.10 | U-N2.2 | AC | I6 |
| EJ-N2.11 | U-N2.5 | AC | I4 (baja lógica en I6) |
| EJ-N2.12 | U-N2.6 | AC | I6 |
| EJ-N2.13 | U-N2.3 | AC | I2 |
| EJ-N2.I | U-N2.2–U-N2.6 | AC | I5 |
| EJ-N3.1 | U-N3.1 | E | I2 |
| EJ-N3.2 | U-N3.1 | E\* | I2 |
| EJ-N3.3 | U-N3.1 | AC | I2 |
| EJ-N3.4 | U-N3.2 | E | I2 |
| EJ-N3.5 | U-N3.2 | E\* | I2 |
| EJ-N3.6 | U-N3.2 | AC | I2, IC |
| EJ-N3.7 | U-N3.3 | E | I4 (contraste) |
| EJ-N3.8 | U-N3.3 | E\* | I4 |
| EJ-N3.9 | U-N3.3 | AC | I1 |
| EJ-N3.10 | U-N3.4 | E | I4 |
| EJ-N3.11 | U-N3.4 | AC | I4 |
| EJ-N3.12 | U-N3.4 | AC | X |
| EJ-N3.13 | U-N3.5 | E | I1 |
| EJ-N3.14 | U-N3.5 | AC | I1 |
| EJ-N3.15 | U-N3.6 | AC | I4 |
| EJ-N4.1 | U-N4.1 | E\* | I2 |
| EJ-N4.2 | U-N4.1 | E\* | I1 |
| EJ-N4.3 | U-N4.2 | E\* | I2 |
| EJ-N4.4 | U-N4.1 | E\* | I2 |
| EJ-N4.5 | U-N4.3 | E\* | I2 |
| EJ-N4.6 | U-N4.4 | E\* | I6 |
| EJ-N4.7 | U-N4.4 | E\* | I6 |
| EJ-N4.8 | U-N4.5 | E\* | I4 |
| EJ-N4.9 | U-N4.2 | E\* | I2 |
| EJ-N4.10 | U-N4.2 | AC | I2 |
| EJ-N4.11 | U-N4.3 | AC | I3 |
| EJ-N4.12 | U-N4.3, U-N4.5 | AC | I4 |
| EJ-N4.13 | U-N4.4 | AC | X |
| EJ-N4.14 | U-N4.7 | AC | I5 |
| EJ-N4.15 | U-N4.8 | E\* | X |
| EJ-N4.16 | U-N4.8 | E\* | X |
| EJ-N4.17 | U-N4.8 | AC | X |
| EJ-N4.18 | U-N4.6 | E\* | I6 |
| EJ-N5.1 | U-N5.2 | E | I2 |
| EJ-N5.2 | U-N5.3 | E | I2 |
| EJ-N5.3 | U-N5.5 | E | X |
| EJ-N5.4 | U-N5.5 | Er | X |
| EJ-N5.5 | U-N5.5 | E | X |
| EJ-N5.6 | U-N5.6, U-N5.7 | E | I5 |
| EJ-N5.7 | U-N5.1, U-N5.2 | AC | I2 |
| EJ-N5.8 | U-N5.4 | AC | I4 |
| EJ-N5.9 | U-N5.6 | AC | I5 |
| EJ-N5.10 | U-N5.7 | AC | I5 |
| EJ-N5.11 | U-N5.5 | AC | X |
| EJ-N5.12 | U-N5.8 | AC | X (condicionado) |
| EJ-N5.13 | U-N5.4 | AC | I6, I7 |
| EJ-N5.14 | U-N5.7 | Er | I1 |
| EJ-N6.1 | U-N6.1 | E | I0 |
| EJ-N6.2 | U-N6.1 | E | I0 |
| EJ-N6.3 | U-N6.1 | AC | I1 |
| EJ-N6.4 | U-N6.2 | E | I1 |
| EJ-N6.5 | U-N6.2 | E | I1 |
| EJ-N6.6 | U-N6.2 | AC | I1 |
| EJ-N6.7 | U-N6.3 | E | I1 |
| EJ-N6.8 | U-N6.3 | E | R (contraejemplo) |
| EJ-N6.9 | U-N6.4, U-N6.5 | E\* | I5 |
| EJ-N6.10 | U-N6.4 | AC | I5 |
| EJ-N6.11 | U-N6.5 | AC | I5 |
| EJ-N6.12 | U-N6.5 | AC | I6 |
| EJ-N6.13 | U-N6.6 | E | X (condicionado) |
| EJ-N6.14 | U-N6.6 | E | X (condicionado) |
| EJ-N6.15 | U-N6.6 | AC | X (condicionado) |
| EJ-N6.16 | U-N6.3 | E | X |
| EJ-N6.17 | U-N6.3 | E | I1 |
| EJ-N7.1 | U-N7.1, U-N7.6 | E | I0 |
| EJ-N7.2 | U-N7.2, U-N7.5 | E | I0 |
| EJ-N7.3 | U-N7.3 | E | I0 |
| EJ-N7.4 | U-N7.1 | E | I0 |
| EJ-N7.5 | U-N7.3 | E | I0 |
| EJ-N7.6 | U-N7.2–U-N7.5 | AC | I0 |
| EJ-N7.7 | U-N7.3 | AC | I0 (lo consumen I2 e I3) |
| EJ-N7.8 | U-N7.5 | AC | I0 |
| EJ-N7.9 | U-N7.4 | AC | I0 (lo consume I2) |
| EJ-N7.10 | U-N7.7 | AC | I0 |
| EJ-N7.11 | U-N7.1, U-N7.6 | E | I0 |
| EJ-N8.1 | U-N8.1–U-N8.3 | E | IC |
| EJ-N8.2 | U-N8.2 | E | IC |
| EJ-N8.3 | U-N8.4 | E | IC (opcional) |
| EJ-N8.4 | U-N8.1 | E | IC (contraejemplo) |
| EJ-N8.5 | U-N8.2 | AC | IC |
| EJ-N8.6 | U-N8.2 | AC | IC |
| EJ-N8.7 | U-N8.2 | AC | IC |
| EJ-N8.8 | U-N8.3 | AC | IC |
| EJ-N8.9 | U-N8.4 | AC | IC |
| EJ-N8.10 | U-N8.3, U-N8.4 | AC | IC |
| EJ-N9.1 | U-N9.1 | AC | I0 |
| EJ-N9.2 | U-N9.2 | AC | I0 |
| EJ-N9.3 | U-N9.2 | AC | I7 |
| EJ-N9.4 | U-N9.3 | AC | I6 |
| EJ-N9.5 | U-N9.3 | AC | I6 |
| EJ-N9.6 | U-N9.4 | AC | I6 |
| EJ-N9.7 | U-N9.4 | AC | I6 |
| EJ-N9.8 | U-N9.5 | AC | X |
| EJ-N9.9 | U-N9.5 | AC | X |
| EJ-N9.10 | U-N9.2 | AC | I7 |
| EJ-N9.I | U-N9.2–U-N9.4 | AC | I6 |

**Criterio.** Cada ejemplo va al primer incremento cuyo tramo contiene su unidad (`COH` §3.2, §3.3) [E2]; lo complementario va a I6 o I7 y lo opcional a `X`. Tres excepciones: EJ-N3.9 va a I1, porque el esqueleto de C incluye «ingreso, separación de cuentas y primer registro de fecha y autor» (`PC:L277`); EJ-N5.14 va a I1, porque K-I.2 hace esencial la prueba de arquitectura (`COH` §6); EJ-N1.16 se reorienta a E1 (§5.1).

## 4. Incrementos del caso

### 4.1 Fundamento

- **Porciones verticales:** «cada practicante, una funcionalidad que atraviesa todas las capas» (`PC:L255`); «cada caso de uso en todas las capas, API probada antes que la pantalla» (`PC:L342`) [E2].
- **Orden:** el de `COH` §3.2, anclado a T1–T10 y a los hitos por horas (`PC:L382-L389`) [E2].
- **Terminado:** la definición del Plan: «1) criterios de aceptación demostrados ante un compañero; 2) regla en la capa de aplicación con pruebas unitarias; 3) expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla; 4) revisada […], integrada, y el sistema levanta desde cero; 5) fecha y autor en toda escritura; 6) documentación y registro de avance al día» (`PA:L239`) [E2]. Si los tutores evalúan con otro criterio, se reancla (`COH` §8, L-4). En la segunda instancia, además, sus `EJ-…` pasan G2 (N10 §7.3).

```mermaid
flowchart LR
  I0[I0 Problema a lista · T1–T4] --> I1[I1 Esqueleto · 36 h]
  I1 --> I2[I2 A · tramo E1 · 39 h] --> I3[I3 B · bacheo E2 · 45 h]
  I2 & I3 --> I4[I4 C · acceso y autor · 46–49 h]
  I4 --> I5[I5 Cierre E4 · 51–60 h]
  I2 --> IC[IC Ruta C · según L-1]
  I5 --> I6[I6 Bloque 1 · 92 h] --> I7[I7 Bloque 2 · 128/136 h]
  I5 -.-> X[X opcional]
```

### 4.2 Los incrementos

**I0 · Del problema a la lista** (T1–T4; Encuentros 1 y 2, a las 16 y 32 h, `PC:L382-L384`).
- Demuestra: del problema a historias, diseño y lista, sin código (E7). No es una porción vertical: es su preparación.
- Unidades: U-N7.1 a U-N7.5, U-N7.7 y lo esencial de U-N7.6; U-N9.1, U-N9.2; U-N1.1 a U-N1.4 en lo conceptual y U-N1.7; U-N2.1 (diccionario v1, `COH` §7, P-7); U-N6.1 desde el inicio.
- Terminado: las entregas de T1 a T4, de la minuta y el glosario a la matriz de permisos (`PA:L384-L387`) [E2]; punto 6.

**I1 · Esqueleto de punta a punta** (T5; primera integración a las 36 h, `PC:L385`).
- Demuestra: capas como proyectos, regla de dependencia comprobada, PostGIS en contenedor, versiones fijadas, secretos fuera e ingreso. El Plan pide una «entidad de ejemplo de punta a punta sin geometría (p. ej. catálogo de tipos de superficie)» (`PC:L341`) [E2].
- Unidades: U-N1.1, U-N1.3, U-N1.5, U-N1.6; U-N5.1, U-N5.2; U-N6.2, U-N6.3; U-N3.3, U-N3.5; U-N4.1.
- Terminado: puntos 2, 4 y 5 sobre la entidad de ejemplo; prueba de dirección de dependencias en verde (K-I.2). El panel consume la API por loopback (K-I.1, `COH` §6).

**I2 · Porción A: tramo con superficie** (E1; «39 h: A integra el tramo en modelo y base, sin pantalla», `PC:L386`).
- Demuestra: un caso de uso de Domain a panel, con la API antes que la pantalla (`PC:L232`).
- Unidades: U-N1.4, U-N1.5; U-N2.1 a U-N2.3; U-N3.1, U-N3.2; U-N5.2, U-N5.3; U-N4.1 a U-N4.3.
- Terminado: puntos 1 a 4 sobre alta, modificación y consulta del tramo (`PC:L275`).

**I3 · Porción B: bacheo con catálogo** (E2; «45 h: B integra el bacheo», `PC:L386`).
- Demuestra: la segunda porción reusa la fila de E1 y el patrón común (`PC:L276`).
- Unidades: U-N2.1, U-N2.4; U-N4.3; U-N7.3 (historias ya escritas en I0).
- Terminado: puntos 1 a 4, con rechazo de inválidos según el diccionario (`PA:L206`).

**I4 · Porción C: acceso y trazabilidad** (46–49 h, `PC:L386`; `PC:L277`).
- Demuestra: niveles 1 y 2 en el servidor; autor tomado de la identidad, sin suplantación, en tramo y bacheo.
- Unidades: U-N3.3, U-N3.4, U-N3.6; U-N2.5; U-N4.5; U-N5.4.
- Terminado: punto 5 y las cláusulas «Usuario de consulta ve todo y no modifica, ni por panel ni por API» y «prueba de que nadie registra desde la app a nombre de otro» (`PA:L207-L208`) [E2].

**I5 · Cierre del compromiso** (E4; Encuentro 3 a las 51 h, T9 y T10 hasta las 60 h, `PC:L387-L389`).
- Demuestra: el sistema «desde otra computadora, […] con contenedores desde cero» (`PA:L205`) y cada escritura contra PostGIS real (`PA:L209`) [E2].
- Unidades: U-N6.4, U-N6.5; U-N5.6, U-N5.7; U-N4.7; U-N2.2 a U-N2.4 vía EJ-N2.I.
- Terminado: los seis puntos y las cinco cláusulas del cierre (`PA:L205-L209`).
- **H-1 y H-2** (`COH` §4): la guía de usuario por nivel y el manual técnico (`PC:L345`) no tienen unidad. PROPUESTA DEL DISEÑADOR, sin contenido nuevo: van a I5 como A CONSTRUIR; H-1 con dueño N4, porque sus insumos son los flujos `FLU-` y la vista por nivel (`COH` §4); H-2 con dueño N6, junto a la guía de instalación T-N6.5.4. Decide el dictamen.

**IC · Ruta C sobre E1.** Sigue a I2, porque N8 toma arquitectura, intención y verificación (`COH` §3.2) [E2]. Detalle en §5. Nivel: sin fuente hasta L-1.

**I6 · Segundo incremento, Bloque 1** (hasta 92 h; «68 h: geometría integrada», `PC:L399`).
- Demuestra: E1 → E3, el tramo con geometría, en el mapa y editado desde QGIS con autor.
- Unidades: U-N2.2 (geometría), U-N2.5 (baja lógica), U-N2.6; U-N9.3, U-N9.4; U-N4.4, U-N4.6; U-N5.4; U-N6.5 (restauración).
- Terminado: «Ampliación 1 (92 h): bajas lógicas, señal horizontal, mapa, respaldo, edición desde QGIS con autor, cuenta de consulta» (`PC:L399`) [E2]. Leaflet 1.9.4 (K-I.5).

**I7 · Tercer incremento, Bloque 2** (hasta 128 h; aceptación a las 136 h, `PC:L401-L402`).
- Demuestra: «tramo incompleto y ruta y código desde QGIS» y el KMZ en QGIS (`PC:L401`); la prueba exploratoria del KMZ en una rama que no se integra (`PC:L342`) [E2].
- Unidades: U-N9.2 (T-N9.2.4, T-N9.2.5); U-N5.4.
- Terminado: «Etapa base validada por el tutor de la entidad» (`PC:L402`) [E2].

**X · Opcional.** E5 y E6, el E2E, la biblioteca Razor compartida, el digest y la CI condicionada (K-I.4). Si se toman, el contenedor es de N6 (`COH` §7, P-4).

## 5. La misma porción bajo los dos métodos

El pedido nombra dos focos de proceso sobre el «estandar de arquitectura .NET» (`001:L31-L34`) [E4, F5]. La integración adoptó EJ-N1.16 «como espina del caso» (`COH` §7, P-3) [E2].

### 5.1 Qué porción: K-NI.1

**Contradicción.** EJ-N1.16 dice «`AltaDeBacheo` sobre un tramo», o sea E2 (N1 §5); EJ-N8.10, «La porción E1 → E2» (N8 §5); `COH` §3.2 aplica la ruta C «sobre la porción conducida de E1», y la opción recomendada de L-1 hace esencial «la spec de E1» (`COH` §8) [E2].

**Resolución: se compara E1.** E2 entra como extensión: «el cambio de E2 que entra por la spec» (EJ-N8.9, N8 §5) [E2]. **Errata 2.1.3:** ese cambio es la consulta del tramo por su código (FR-021), que E2 necesita (`RG/Ejemplos/05-SDD/EJ-N8.9-Converge-Y-Matriz-E1/SALIDA.md` §8); el bacheo (HC-5, HC-6) es la spec 002 de `id2c-i3` y queda fuera de la comparación. Motivo: E1 tiene el núcleo mínimo propuesto (T-N8.2.2 y T-N8.4.1, N8 §4.0) y abre la columna conducida (N10 §3.5); así la comparación cabe si quien pidió elige la opción (a) de L-1. EJ-N1.16 se lee «`AltaDeTramo` con B y con C; el bacheo, como extensión». El dictamen corrige su descripción; esta carta no toca núcleos.

### 5.2 Qué queda fijo y qué cambia

Cambia un solo eje, el método, como pide el filtro «El peritaje cambia una sola variable»: «se declaran los ejes que el experimento deja fijos» (`KB-MESA:L290`) [E2].

| Eje | B · tradicional (N7) | C · SDD (N8) | ¿Fijo? |
| --- | --- | --- | --- |
| Esqueleto | EJ-N1.11 | El mismo | Sí |
| Entorno | U-N6.3 | El mismo (`COH` §7, P-10) | Sí |
| Intención | `PA:L205` en historias (EJ-N7.7) | La frase de HC-2 (`Caso-De-Estudio.md` §3.2), no una historia de B, en la spec (EJ-N8.6) (errata 2.1.3; `TR5` §1 y §3) | La funcionalidad, sí; el texto, no (errata 2.1.3) |
| Contrato | EJ-N3.6 | EJ-N3.6, escrito primero en la spec | El contrato sí; cuándo se escribe, no |
| Terminado | `PA:L239` | `PA:L239` | Sí |
| Datos | Sintéticos (K22) | Sintéticos, ninguno real en el asistente (L-2) | Sí |
| **Proceso** | Historia → tareas por capa (EJ-N7.9) → código → pruebas → revisión | constitution → specify → clarify → plan → checklist → tasks → analyze → implement → converge (Spec Kit 1.4.9; EJ-N8.5 a EJ-N8.9), y la revisión firmada (T-N8.4.3) (errata 2.1.3) | **Cambia** |

El ciclo de C es el del pedido, con los cuatro artefactos que comparten el curso y Spec Kit (N8 §7.1) [E2]. **Errata 2.1.3:** desde el rediseño de la guía 5 es el de Spec Kit 1.4.9, de specify a converge (`TR5` §6).

```mermaid
flowchart TB
  PL[Plan · PA:L205] --> H[B · historias EJ-N7.7] --> T[B · tareas EJ-N7.9]
  PL --> S[C · constitución y spec EJ-N8.5, 8.6] --> CL[C · Clarify EJ-N8.7] --> PT[C · plan y tareas EJ-N8.8]
  T & PT --> E[Mismo esqueleto EJ-N1.11 y entorno U-N6.3]
  E --> V[B · pruebas y revisión]
  E --> VC[C · verificación EJ-N8.9]
  V & VC --> DIF[Tabla diferencial EJ-N8.10]
```

### 5.3 Qué se compara

EJ-N8.10 compara «artefactos, tiempos declarados y defectos» (N8 §5) [E2]. ¿Qué comparación mala pasaría? Una que mida **sólo el tiempo**: si la misma persona hace B y después C, la segunda vez conoce el dominio y C parece más rápida por el orden [C]. Por eso el tiempo se lee con los defectos que encuentran la matriz criterio → prueba (EJ-N8.9) y la revisión, y el orden de las corridas se declara como un eje más. Aislar el orden pediría otra pareja de corridas en orden inverso: es [C] y queda como pregunta al piloto (N10 §8.2). **Errata 2.1.3:** la premisa «la misma persona hace B y después C» no rige: B (fase 1156) y C (fase 1153) son fases distintas, con agentes distintos. El orden se declara como fue, con la compuerta de que C no leyó a B (`BR/Integracion/ID-2/Notas/ID-2.alcance.md` §2).

### 5.4 Qué artefactos salen

- **B:** historias con criterios, tareas por capa, ítem de la lista y PR revisado (EJ-N7.7 a EJ-N7.9; EJ-N6.3).
- **C:** constitución, `spec.md`, registro de Clarify, `plan.md`, `tasks.md`, matriz criterio → prueba y revisión firmada (EJ-N8.5 a EJ-N8.9; T-N8.4.3); además, el checklist, el informe de analyze y la salida de converge (errata 2.1.3; `TR5` §5).
- **Común:** la porción en el mismo esqueleto, las pruebas en verde y la tabla diferencial (EJ-N1.16, EJ-N8.10).

**Nivel.** IC depende de L-1. Si no hay respuesta, queda con «nivel: sin fuente» y el dictamen lo presenta pendiente (`COH` §8) [E2].

## 6. Pruebas de concepto de integración

El pedido deja para la segunda instancia «el material bibliografico con sus ejemplos y pruebasd de concepto de itnegración» (`001:L53`) [E4, F10], y esta corrida no ejecuta (`002` §5, restricción 4) [E4]. Cada PdC compone ejemplos ya listados y valida una afirmación del Plan que ningún puntual prueba solo. La última columna responde qué la pasaría sin validar (R2) y con qué se combina.

| PdC | Valida | Depende de | Incr. | La pasaría sin validar · se combina con |
| --- | --- | --- | --- | --- |
| PdC-1 Desde cero | Cláusula de `PA:L205`; punto 4 | EJ-N6.6, 6.10, 6.11, EJ-N2.I, EJ-N3.14 | I5 | Un `compose` con imagen o volumen ya cargados · clon limpio (EJ-N6.11) y semilla en las migraciones (EJ-N2.I) |
| PdC-2 El panel pasa por la API | K-I.1 (`COH` §6) | EJ-N1.14, EJ-N3.9, 3.11, EJ-N4.12 | I1, I4 | Un panel que muestra «sin permiso» pero llama a `Application` en proceso · el 403 de la API para la misma operación (EJ-N3.11) |
| PdC-3 Autor sin suplantación | `PA:L208`, `L261` | EJ-N2.11, EJ-N3.15, EJ-N5.8 | I4 | Una prueba de columna no vacía · el cuerpo con autor falso (EJ-N3.15); QGIS en I6 (EJ-N9.4) |
| PdC-4 Dirección de dependencias | K-I.2 | EJ-N1.11, EJ-N5.14, EJ-N1.8 | I1 | Una prueba que nunca se vio fallar · una referencia prohibida en rojo («Una prueba que no se vio fallar no cierra», `KB-MESA:L291`) |
| PdC-5 Tramo en el mapa | EJ-N9.I | EJ-N2.10, EJ-N9.4 a 9.7, 9.I, EJ-N5.13 | I6 | Una capa cargada a mano · la baja lógica, que saca el tramo del mapa y lo conserva en la base (`PA:L219`) |
| PdC-6 Dos métodos | F5 (§5) | EJ-N1.16, EJ-N7.7, 7.9, EJ-N8.5 a 8.10 | IC | Una tabla que sólo mide tiempo · defectos y orden declarado (§5.3) |
| PdC-7 CI (condicionada) | K-I.4 | EJ-N6.15, EJ-N5.12 | X | Un pipeline que compila sin integración · PdC-1 |
| PdC-8 Captura sin conexión | E5, si se adopta (P-4) | EJ-N4.17, EJ-N9.8, EJ-N5.5 | X | Una captura probada con red · la red simulada que nombra la idea (`IDEA:L206`) |

**Condición:** salida capturada y versionada, con SDK fijo en contenedor: la compuerta G2 (N10 §6.2, punto 2) [E2]. Ninguna PdC se presenta como ejecutada.

**Orden:** PdC-4 y PdC-2 fijan el esqueleto; PdC-3 y PdC-1 cierran el compromiso; PdC-6 va sobre un compromiso estable y PdC-5 en el Bloque 1. La integración va «sobre temas ya publicados» (N10 §8.2, punto 5) [E2].

## 7. Riesgos del caso para noveles

| # | Riesgo | Mitigación | Ancla |
| --- | --- | --- | --- |
| 1 | La idea no cabe en 60 h | Alcance del compromiso; el resto a `X` o afuera | `PC:L178`; P-4 |
| 2 | Confundir relevamiento con inventario | Cada guía declara la correspondencia parcial (§1.2) | `PM:L88`; EJ-N7.5; K14 |
| 3 | Tomar lo ilustrativo o lo E\* por resultado | Cuatro marcas; E\* no pasa G2 sin salida | N10 §6; K12 |
| 4 | Copiar datos reales | Datos sintéticos; ninguno en el asistente | K22; L-2 |
| 5 | Copiar el dominio de los modelos | Se copia el patrón | K13; N10 §3.5 |
| 6 | Versiones mezcladas (.NET 8, beta de Leaflet) | .NET 10 y Leaflet 1.9.4; lo de SDK 8.0, como concepto | K-I.5; N6 §5 |
| 7 | Ejemplos que el clon no tiene (EJ-N1.8, EJ-N5.4, EJ-N5.14) | Citarlos desde el commit remoto que da el núcleo | K17; N1 §5; N5 §5 |
| 8 | C desborda las 60 h | IC con nivel pendiente y núcleo mínimo | L-1; N8 §4.0 |
| 9 | Comparación B/C sesgada por el orden | §5.3 | `KB-MESA:L290` |
| 10 | El motor de contenedores de Windows | Ejemplos neutrales al motor | L-3 |
| 11 | Plan en corte T-22 | Marca «corte T-22» en las anclas que cambien | L-5; K16 |
| 12 | Empezar por la pantalla | API probada antes; PdC-2 lo verifica | `PC:L232`; `PA:L239`, punto 3 |

## 8. Lo que revisé y está bien

1. Los 126 ejemplos tienen incremento: la tabla de §3.2 tiene una fila por cada `EJ-…` contado [E1: `grep -c`].
2. El Plan parte el trabajo como el caso: `PC:L340` da los tres incrementos y `PC:L386`, los hitos de 39 h (A) y 45 h (B) [E1: `sed -n`].
3. Las cinco cláusulas del cierre están en `PA:L205-L209`, la baja lógica en `PA:L219` y la definición de terminado en `PA:L239` [E1: `sed -n`].
4. Las anclas de la idea que cita R3 coinciden: problema en `IDEA:L28`, actores en `L61-L67`, tecnologías en `L193-L200`, supuestos en `L181` [E1: `grep -n`].
5. Los dos filtros citados están en `KB-MESA:L290` y `L291` [E1: `grep -n`].
6. Las preguntas que la integración pasó al caso están tratadas: P-3 en §5; P-4 en §1.3 y `X`; H-1 y H-2 en I5; L-1 a L-5 se respetan sin decidirlos.

Sigue: redacción del artefacto · redactor
