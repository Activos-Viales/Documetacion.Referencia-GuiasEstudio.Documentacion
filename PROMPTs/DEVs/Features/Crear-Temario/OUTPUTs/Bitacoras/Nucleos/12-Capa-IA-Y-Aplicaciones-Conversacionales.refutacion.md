| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador N12 (carta `EXP/evidencia/027`) |
| Corrige | — |
| Secciones leídas | N12 entero (356 líneas); carta 026 §1–§4 (N12); folio 011 §2–§6; folio 002 §4–§5; N10 §4–§5; `DEV` L150–L230, L256, L274, L279, L301, L346–L380, L429–L431 y anexo B L554–L666; `ART` §0 y líneas citadas; N11 §1, U-N11.2 y §5; fuentes por línea (tabla de anclas) |

# Refutación de N12 — Capa de IA y aplicaciones conversacionales

## Índice

1. Hallazgos
2. Anclas verificadas
3. Lo que revisé y está bien

## 1. Hallazgos

### H-N12.1 · P1 · Dos guías dueñas de la escalera de agencia, el workflow, el multiagente y cinco ejemplos

- **Ancla [E2]:** U-N11.2: «el novel decide, para una tarea dada, si alcanza con una llamada con herramientas, un workflow o un agente, y si conviene un segundo agente» (`CT/OUTPUTs/Bitacoras/Nucleos/11-Agentes-Orquestacion-Skills-Memoria.md:L186`). La pregunta P3 de N11 es «¿Quién decide el próximo paso: el código o el modelo?» (N11:L150). N12 explica lo mismo: en T-N12.5.1, «¿Quién fija el camino: el código o el modelo?» (N12:L204), y en T-N12.5.4, «¿Uno o varios agentes (§9.8)?» (N12:L207). [E1] Las dos tablas de ejemplos asignan las mismas carpetas: `AIX/08`, `11`, `12`, `13` y `14` son EJ-N11.3 a EJ-N11.7 (N11:L265-L269) y EJ-N12.8, 11, 12, 13 y 14 (N12:L267-L273).
- **Impacto:** el folio 011 §4 nombra este caso como P1 («dos guías dueñas del mismo tema»), y `DEV:L279` lo prohíbe. §1.2 de N12 le da el concepto a N11, pero T-N12.5.1 no remite.
- **Dirección:** N12 conserva lo que pasa dentro de la aplicación: el caso de uso como herramienta, la aprobación sobre argumentos del código y el autor desde la identidad. La escalera, el workflow frente al agente, uno o varios agentes y MCP se nombran en una línea y remiten a U-N11.2 y T-N11.3.3. Los ejemplos 12, 13 y 14 se quitan de la tabla de N12 o quedan como «lectura, dueño N11». Para 08 y 11 se declara un solo dueño.

### H-N12.2 · P1 · OpenTelemetry nombrado sin versión ni fecha

- **Ancla [E2/E1]:** T-N12.7.3 dice «OpenTelemetry con contenido sensible apagado» (N12:L236), pero la tabla §4.0 (N12:L129-L138) no tiene fila para OpenTelemetry. La casa lo fija en `OpenTelemetry` 1.20.1, verificado el 2026-10-27 (`AIL` Anexo F; `AIX/Directory.Packages.props:L55`). En nuget.org, el 2026-12-08, la última estable es 1.21.0 [E1: `curl …/v3-flatcontainer/opentelemetry/index.json`].
- **Impacto:** viola la restricción 9 del folio 011 (L68). El folio 011 §4 lo clasifica como P1.
- **Dirección:** agregar a §4.0 la fila de OpenTelemetry, y revisar si T-N12.4.3 nombra el almacén vectorial (`Microsoft.Extensions.VectorData.Abstractions` y `CommunityToolkit.VectorData.InMemory`, que usan EJ-N12.6 y EJ-N12.7). Si lo nombra, también va con su versión.

### H-N12.3 · P2 · La versión que fija la guía queda sin decidir

- **Ancla [E2]:** K-N12.4 dice «se parte de lo que compila en la casa y la construcción re-verifica; si sube de versión mayor, vuelve a correr los ejemplos» (N12:L299). §4.0 muestra dos columnas (10.11.0 y 11.0.1).
- **Impacto:** quien redacte tiene que decidir entre una versión mayor y otra. Eso contradice la Q10 del folio 011 («sin volver a decidir»).
- **Dirección:** declarar una sola versión fija para la guía 6, con su fecha. La otra queda como señal de obsolescencia, con una condición y un responsable para el salto. Si se prefiere no decidirlo acá, va como pregunta con vencimiento.

### H-N12.4 · P2 · Una marca de V-NOV figura como tratada, pero sigue en el texto

- **Ancla [E1]:** §2 declara «(4) "k de M" → "salió bien 27 de 30 veces"» (N12:L86). Sin embargo, `grep -n 'k de M'` → L219: «una conducta se informa como «k de M»», sin glosa. Hay otros términos sin definir para el novato: «oro» (L59, L214, L221), «prefijo estable» (L185) y «RAG», que se usa antes de definirse (mermaid de §3 y «no es RAG» en T-N12.4.1, L190). Su definición llega recién en T-N12.4.3.
- **Impacto:** la pregunta identificadora de T-N12.6.1 («¿…sólo en estas M entradas?») no la entiende quien no conoce la notación (F7, `DEV:L117`).
- **Dirección:** aplicar la glosa en el primer uso, definir «conjunto de oro» y «prefijo estable», y mover la definición de RAG a su primera mención o remitir a ella.

### H-N12.5 · P2 · La batería que cita incluye una «prueba de sitio real» con datos reales

- **Ancla [E2]:** T-N12.6.3 cita `CDF` §13.1, L2568-L2581, y dentro de ese rango dice: «**Prueba de sitio real.** La batería […] corrida en el entorno que va a usar la gente (datos reales, volúmenes reales, permisos reales…)». El folio 011, restricción 8 (L67), dice: «Los ejemplos con IA no usan datos reales».
- **Impacto:** quien construya EJ-N12.23 siguiendo la fuente citada choca con una restricción dura. Si la aplica, es P0 en la construcción.
- **Dirección:** declarar en T-N12.6.3 que la prueba de sitio real se enseña como concepto y no se ejecuta en la guía. En su lugar, un entorno de prueba con datos inventados y marcados ILUSTRATIVO.

### H-N12.6 · P2 · El grafo de dependencias que se entrega está incompleto

- **Ancla [E2]:** U-N12.2 tiene como prerrequisito U-N7.3 (N12:L157). La metodología de U-N12.6 usa U-N5.6 y U-N8.4 (L224). §6 «Toma» nombra N6, N7 y N8 (L290). Pero la flecha que se propone para `ART` §4.2 es sólo `N1 & N3 & N4 & N5 & N11 --> N12` (L292).
- **Impacto:** la integración copiaría un grafo sin el prerrequisito duro N7 → N12. Es un orden de lectura que puede romper una dependencia.
- **Dirección:** sumar N7 como prerrequisito, y N6 y N8 como lectura con línea punteada, o quitar U-N7.3 de los prerrequisitos.

### H-N12.7 · P2 · Se pierde el estándar de la industria en la seguridad

- **Ancla [E2]:** el PO pide guías que sirvan «como si fuera una guia tutora, ya que se basa en estandares de la industria» (`DEV:L648`). La fuente formula el objetivo como «nombrar los riesgos OWASP que aplican y su control mínimo en código» (OA-S1, `AIL:L101`; [REF-160], [REF-162], `AIL:L326`). En cambio, U-N12.7 y T-N12.7.1 (N12:L229, L234) dicen «nombrar los riesgos», sin nombrar el estándar.
- **Impacto:** el tema queda sin el ancla de industria que la fuente ya trae, y quien redacte tiene que volver a buscarla.
- **Dirección:** nombrar el estándar en T-N12.7.1 con su versión, su URL oficial y su fecha, tomados de las referencias de `AIL`. Si no se verifica, va SIN VERIFICAR.

### H-N12.8 · P3 · Anclas corridas y un recuento inexacto

- **Ancla [E1]:**
  - `sed -n 19p AIL` → «related: [...]». La versión del SDK está en L18: `sdk_validado: ".NET SDK 10.0.403…"`.
  - `LE14` «vigente a 1f02f40» está en L5, no en L4 (`grep -n 1f02f40` → `14_Asistente.md:5`).
  - §1.1 dice «en los índices del Plan, una sola coincidencia». `grep -i` en `…PlanDeTrabajo.Documentacion/ia-db/indexes/*.md` → 6 coincidencias, todas «ia-db» o «README».
- **Impacto:** las afirmaciones se sostienen, pero el ancla no apunta donde dice.
- **Dirección:** corregir los números de línea y el recuento (por ejemplo, «sólo coincidencias del nombre de carpeta `ia-db`»).

### H-N12.9 · P3 · La propuesta n.º 6 de §9 figura como «adoptada», pero se adaptó

- **Ancla [E2]:** `DEV:L196` dice que la familia de construir agentes es «LangChain, Agents SDK y Semantic Kernel. […] Esta familia la retoma la guía 6». N12 retoma sólo `Microsoft.Extensions.AI` y MAF (L324).
- **Impacto:** es una adaptación, y le falta el motivo explícito: LangChain y el Agents SDK no son de .NET (`DEV:L202`).
- **Dirección:** cambiar la decisión a «Adaptada» y agregar ese motivo con su ancla.

### H-N12.10 · P3 · La sigla `LAB/` choca con `ART` §0

- **Ancla [E2]:** `ART:L51` define `LAB/` como `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`. N12 declara «Valen las de `ART` §0» (L29) y después usa `LAB/Lab-E2E.WebBlazor/…` (L37-L38) en el sentido de la carpeta `LAB/` del workspace.
- **Impacto:** las rutas de `LE14`, `LE15` y `LE@` se resuelven mal si se toma la sigla de `ART`.
- **Dirección:** escribir esas rutas desde la raíz, o declarar en §0 que `LAB/` es la carpeta del workspace.

### H-N12.11 · P3 · La cadena de preguntas no sigue el orden de las unidades

- **Ancla [E2]:** las preguntas 1 a 3 llevan a U-N12.1, U-N12.2 y U-N12.1 (N12:L108-L110). El mermaid pone el diseño conversacional antes de la capa en Clean, pero U-N12.2 tiene como prerrequisito U-N12.1 (L157).
- **Impacto:** el novato recorre las preguntas en un orden distinto al de lectura.
- **Dirección:** reordenar las preguntas 2 y 3, o declarar que la cadena es de decisión y no de lectura.

## 2. Anclas verificadas

| Ancla | Comando o cita | Resultado |
| --- | --- | --- |
| Rutas E de `AIX/01`–`17`, `DEMO`, `LD01` | `ls` de cada una | sostiene (17 + demo + LEEME) |
| Títulos de los README de `AIX/` | `head -1` | sostiene (§11.1) |
| `LE@` | `git status -sb` → `[detrás 18]`; `ls-tree origin/main` → 16 y 8; `ls` local → no existe | sostiene |
| Versiones de las fuentes | `AIL` `version: 1.2.0`; `CDF` 1.6.0; LD @ `19fa5b9`; KB @ `5ff3b68` | sostiene |
| Versiones de la casa | Anexo F y `Directory.Packages.props:L22-L47` (10.11.0, 1.26.0, 2.3.0, 5.5.0, 1.81.0) | sostiene |
| 7 URL de nuget.org (6 paquetes de §4.0 y opentelemetry) | `curl …/index.json` → 11.0.1, 1.29.0, 2.4.1, 11.0.1, 5.5.2, 1.83.0 | sostiene; OpenTelemetry → H-N12.2 |
| `AIL:L19` (SDK) | `sed -n 19p` | desplazada (L18) → H-N12.8 |
| `AIL:L26`, L82, L85, L98, L104, L131 | lectura literal | sostiene |
| `AIL:L198-L216` (P-1 a P-10) | lectura literal | sostiene |
| `AIL:L787`, L3100 (ADR-12, Blazor), L4777 (SK) | lectura literal | sostiene |
| `CDF:L794` | «lo que no está en el mapa no se construye ni se acepta» | sostiene |
| `CDF` §13.1 L2568-L2581 | lectura | sostiene; incluye sitio real → H-N12.5 |
| `CDF` L1596, L1614, L1883, L3792, L4093 | encabezados | sostiene |
| `KAI-Verif:L82`, L181, L220, L224 | lectura literal | sostiene |
| `KAI-Spec` §0 | la cita está en L23, dentro de §0 | sostiene |
| Avisos de borrador en `KAI-Build`, `Chat` y `Corpus` (L17-L22) | `sed -n 17,22p` | sostiene |
| `LE14:L16`, L18; `LE15` §4 L205-L214 | lectura literal | sostiene |
| `LE14` «L4» | `grep -n 1f02f40` → L5 | desplazada → H-N12.8 |
| `DEMO:L3`, L20, L22, L24, L183; `LD01:L7`, L9 | lectura literal | sostiene |
| `AIX/README.md:L9`, L37; contrato, punto 6 (L122) | lectura literal | sostiene |
| `ART:L113-L121`, L427-L430, L649, L693-L694 | lectura | sostiene |
| `IDEA:L78`, L92-L95; `NI:L81`; `PA:L239` (DoD 5) | lectura literal | sostiene |
| `FPT` sin IA | `grep -c` → 0 | sostiene; el recuento de índices es inexacto → H-N12.8 |
| `DEV:L156`, L164, L174, L179-L182, L196, L212, L223-L225, L256, L274, L279, L301, L348, L380, L429-L431, L644 | lectura por línea | sostiene; [MC] y PO bien atribuidos |
| Folio 011 L67, L68, L77, L80 | lectura | sostiene |

**Total:** 25 grupos (más de 60 anclas individuales). Sostienen 22. Hay 2 desplazadas y 1 con recuento inexacto.

## 3. Lo que revisé y está bien

1. **Ninguna propuesta [MC] se presenta como del PO.** §1.1 atribuye a quien pidió sólo `DEV:L156` y L644, y las cinco propuestas que asigna la carta 026 §4 están evaluadas en §9, con su motivo.
2. **No hay datos reales en los ejemplos.** El caso vial (T-12, km 3,2) está marcado ILUSTRATIVO, y los ejemplos de Movilidad Urbana se citan por ruta, sin copiarse (K-N12.2).
3. **El tamaño y los ids están en regla.** El documento tiene 36.404 caracteres, dentro del rango de 24.000 a 38.000, y `grep -c 'N12'` en `ART` → 0.

Sigue: aplicación · aplicador N12
