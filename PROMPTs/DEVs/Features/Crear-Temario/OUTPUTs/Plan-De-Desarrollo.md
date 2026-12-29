| Campo | Valor |
| --- | --- |
| Documento | Plan de Desarrollo de las guías de estudio del proyecto de activos viales |
| Versión | 1.1 |
| Fecha | 2026-12-08 |
| Estado | **APROBADO** por quien pidió el 2026-12-08 a las 15:35 («aprobado»), con su revisión del mismo día incorporada (§2 bis y §9). La ejecución es la tarea 189 de INFRA, fases 1133 a 1165 (`CT/OUTPUTs/Bitacoras/Integracion-2/Fases-Construccion.md`) |
| Autor | redactor del Plan (carta 032), aplicador de consistencia (carta 038) y presidencia de la mesa (versión 1.1, fase 1130), expediente 0001 |
| Origen | `DEV:L441` (el pedido), `DEV:L445` (paso 2 del orden propuesto) y `DEV:L468` (lo que se lee el mar 8/12) |
| Rigen | folio 011 (contrato de la versión 2.0), las cuatro decisiones de la presidencia del folio 012 y la revisión de quien pidió del 2026-12-08 (`REV`) |

**Siglas.** Raíz de toda ruta: `/vm_ext/workspaces/workspace-dev`.
- `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`.
- `DEV` = la devolución de quien pidió, `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md`.
- `ART` = el temario, `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`.
- `ENM-A`, `ENM-B` y `ENM-C` = las enmiendas 1.1, en `CT/OUTPUTs/Bitacoras/Enmiendas/`.
- `N11` y `N12` = los núcleos 1.1, en `CT/OUTPUTs/Bitacoras/Nucleos/`.
- `EST` = la estimación, `CT/OUTPUTs/Bitacoras/Integracion-2/Estimacion-Construccion.md`.
- `RG/` = el repo de guías, `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio/`.
- `REV` = el registro de la revisión de quien pidió, `CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md`: sus ajustes AJ-1 a AJ-10, con el texto literal.

**Hay dos archivos con el mismo nombre.** `DEV` (en `Mis-Devoluciones/`) es la devolución de quien pidió. Este documento (en `CT/OUTPUTs/`) es el plan de la mesa.

Las demás siglas están en §11.

# Plan de Desarrollo: la construcción de las guías de estudio, sus ejemplos y el ejemplo integrador

## Índice

1. [Para qué es este plan y cómo se lee](#1-para-qué-es-este-plan-y-cómo-se-lee)
2. [Lo que lo funda](#2-lo-que-lo-funda)
2 bis. [La revisión de quien pidió, del 8/12](#2-bis-la-revisión-de-quien-pidió-del-812)
3. [El diseño con SDD, con forma](#3-el-diseño-con-sdd-con-forma)
4. [Las guías](#4-las-guías)
5. [La forma](#5-la-forma)
6. [Cómo se construye](#6-cómo-se-construye)
7. [Estimación por etapa](#7-estimación-por-etapa)
8. [Riesgos y cómo se cubren](#8-riesgos-y-cómo-se-cubren)
9. [Lo que decidió quien pidió en su revisión](#9-lo-que-decidió-quien-pidió-en-su-revisión)
10. [Lo que no arranca antes del OK](#10-lo-que-no-arranca-antes-del-ok)
11. [Fuentes](#11-fuentes)

## 1. Para qué es este plan y cómo se lee

**Qué se construye.** Con el temario completo se construyen las guías, sus ejemplos y el ejemplo integrador (`DEV:L459`), en `RG/` y con el Profile `Study-Guide-Documentation.md` aplicado (`DEV:L142`). Son cuatro piezas:
- siete guías y dos complementos, cada uno con su documento y su lámina;
- los ejemplos puntuales, que se abren todos desde `Ejemplos.sln`;
- la integración del caso vial en las dos líneas, con las pruebas de concepto;
- las piezas que atan el conjunto: el marco, el mapa conceptual, las rutas, el glosario y las listas.

**Qué está decidido.** Lo que quien pidió escribió en `DEV` es decisión. Las propuestas [MC] pasaron por las cinco comisiones de la WF4a (N11, N12, ENM-A, ENM-B y ENM-C) y quedaron adoptadas, adaptadas o rechazadas, con motivo. Este plan usa ese resultado y no vuelve a decidirlo. El contenido (unidades, temas y ejemplos) es del temario 2.0: acá se remite a él y no se repite.

**Qué decidió quien pidió.** En su revisión del 2026-12-08 hizo tres cosas:
- aceptó las recomendaciones de §9 («me dejas unas propuestas, esta todas correctas», 14:40);
- decidió dos puntos más (§9.12 y §9.13);
- sumó diez ajustes al temario (§2 bis).

Le queda dar el OK. Con el OK, lo primero es la versión 2.1 del temario, que incorpora esos ajustes (§6.1).

**Cómo se lee.** §2, §2 bis y §3 dicen de dónde sale el plan; §4 y §5, qué queda en el repo; §6 y §7, cómo se construye y cuánto cuesta; §8, los riesgos. **Nada arranca antes del OK** (`DEV:L471`).

## 2. Lo que lo funda

| Qué | Cómo quedó | Ancla |
| --- | --- | --- |
| L-1 · Nivel del foco C | Completo en la guía. «Esencial», «complementario» y «opcional» son marcas de la ruta de la PPS | `DEV:L81-L83`, decisión; `DEV:L87`, [MC] adoptada (ENM-C, C-8); L474 |
| L-2 · Asistentes de IA | Sí, sin datos reales de SigmaVial ni del organismo | `DEV:L73-L75`, L475 |
| L-5 · Plan que ordena | Las guías se ordenan por tema; el plan de la PPS sólo da su ruta de lectura | `DEV:L81-L83`, decisión; `DEV:L86`, [MC] adoptada (ENM-C, C-7); L476 |
| Decisión 1 | Ejemplos neutrales al motor de contenedores | `DEV:L93`, L99 |
| Decisión 2 | Evaluación con la definición de terminado del Plan | `DEV:L93`, L99 |
| Decisión 3 | El corte T-22 como referencia; con L-5, sólo para la ruta de la PPS | `DEV:L93`, L86 |
| Decisión 4 | EF Core en los ejemplos, con el Knowledge de esqueletos SQL como contraste | `DEV:L93`, L548 |
| Decisión 5 | El panel consume la API, con prueba de arquitectura, .NET 10 LTS y Leaflet 1.9.4 | `DEV:L93`; folio 010 §2 |
| Decisión 6 | Tema piloto T-N1.1.2; T-N7.3.3 si no hay cómputo | `DEV:L93`, L273 |
| L-3 · Motor de contenedores del organismo | Propuesta: lo responde el organismo y no frena | `DEV:L478` |
| L-4 · Evaluación de los tutores | Propuesta: la responden los tutores y no frena | `DEV:L478` |

Las seis decisiones no tuvieron objeción (`DEV:L99`, L477) y quien pidió las confirmó en su revisión del 8/12 (§9.5).

**Las decisiones de la presidencia** (folio 012):
1. Los ejemplos que comparten N11 y N12 llevan un solo id, el de N12, y su tema es de N11 (§4.2).
2. El escenario E8 que propone N12 no entra en la 2.0: es una pregunta para el piloto.
3. Rige la regla de versiones de N11 (K-N11.2): se fija la versión con que corrieron los ejemplos existentes (en el material nunca se dice «de la casa») y la vigente entra con una corrida. La guía 6 aplica la misma regla.
4. EJ-N12.19 se marca «Er», con su commit `1f02f40`.

## 2 bis. La revisión de quien pidió, del 8/12

El texto literal de cada ajuste está en `REV`. AJ-1 a AJ-4 y AJ-6 a AJ-10 entran al temario en la versión 2.1, el primer paso después del OK (§6.1), y a la construcción. AJ-5 quedó diferido.

| Id | Qué pidió quien pidió | Dónde entra | Estado |
| --- | --- | --- | --- |
| AJ-1 | Dos secciones de Entity Framework, una de herramientas y prácticas de implementación como la migración, y una tercera de contraste con DAO tradicional y transacciones propagadas. Además, un anexo con tablas de consulta rápida de mapeos | Guía 1, N2: tres unidades (EF Core; herramientas y prácticas; contraste DAO), y el anexo de mapeos en la carpeta de la guía | Decidido |
| AJ-2 | Una guía de aplicaciones móviles con UICascaron, que explique MAUI y Blazor «siempre mediante el framework» | **Guía 7**, con el núcleo nuevo N13 (§4.1). El contenido es Blazor WebAssembly en `HybridWebView`, no Blazor Hybrid (consulta 40). Su ejemplo integrador es RelevamientoVial | Decidido. Depende de UICascaron (§6.3) |
| AJ-3 | La herencia en el mapeo de EF, con las tres estrategias | Guía 1, N2: un tema con TPH, TPT y TPC, más su fila en el anexo | Decidido |
| AJ-4 | No abrir la red propia: los pasantes montan su propio servicio local | La IA local se nombra «servidor Ollama local». Ninguna guía nombra infraestructura propia | Decidido |
| AJ-5 | Una guía de infraestructura (red Tailscale y montaje de las APIs de IA) | — | **Diferida** por quien pidió. No entra en la 2.1 |
| AJ-6 | El estilo de diseño de PushDispatch (botones, grillas, ABM, asistentes, filtros, orden, paginado, menú lateral, barra superior) y un apartado de integración de proyectos no .NET por bundles JS, útil para los mapas | Guía 1, N4: el sistema de diseño V2 y el ABM del panel, y una unidad de bundle JS que amplía U-N4.6 y sirve al mapa (U-N9.4) | Decidido |
| AJ-7 | La experiencia de integración conversacional en el diseño de interfaz | Guía 6, N12: la consola o el asistente conversacional dentro del panel, con el sistema de diseño V2. La guía 1 remite a esa sección | Decidido |
| AJ-8 | Las secciones de Blazor Interactive Server y de REST, «usando controladores segun los standares .net con dto mapeo» | Guía 1: las dos ya están (N4 y N3). Se suma un tema propio de DTO y su mapeo, y los controladores pasan a ser la forma principal, con Minimal APIs como contraste (§9.12) | Decidido |
| AJ-9 | Una sección de fundamentos del registro de servicios y la inyección de dependencias, con la estructura de `Program.cs` | Guía 1, N1: una unidad nueva, «El arranque de una aplicación .NET: el host, `Program.cs` y el contenedor de servicios», después de U-N1.1. U-N1.3 se queda con el porqué | Decidido |
| AJ-10 | Gemini con su nivel gratuito como tercer proveedor | Guía 6: el ejemplo de cambio de adaptador corre con el servidor Ollama local, con Gemini y con Claude por API, eligiendo por configuración y sólo con datos inventados (§9.13) | Decidido |

**Lo que quedó como idea, no como trabajo:**
- el gateway con clave de API para dar acceso a modelos a los pasantes, que quien pidió marcó como «sólo una idea» para el material, sin evaluación de INFRA;
- la guía de infraestructura (AJ-5).

MyAI no se abre.

**Cuidado con las fuentes de AJ-6 y AJ-7.** Los conocimientos de diseño y de capa de IA de `IA.Knowledge.Base`, y PushDispatch, son repos privados: el primero da 404 sin sesión (2026-12-08). La mesa los lee y traslada su contenido a las guías con ejemplos propios del caso vial, sin enlazarlos. Es posible porque esos conocimientos ya vienen escritos sin los nombres de los productos de origen.

## 3. El diseño con SDD, con forma

Es lo que quien pidió encargó con «de paso le damos forma (§2)» (`DEV:L441`). El contenido es de la unidad puente U-N8.0, que abre la guía 5 (ENM-B §3.2).

### 3.1 La respuesta a «¿Qué opinás?»

Quien pidió preguntó si el método del mapa-simple, preguntas y respuestas simples para ubicarse, sirve para diseñar con SDD (`DEV:L23`).

**La opinión de la mesa:** sí sirve, con una condición. El SDD no reemplaza el descenso del mapa-simple: lo continúa. El descenso de producto queda igual, del problema al Sprint, y lo que cambia es cómo se ejecuta cada porción.

**El fundamento** (ENM-B §2, §4 y §8):
- **El curso no tiene nada por encima de la funcionalidad.** Arranca en la constitución, «Before any one feature». En su texto no aparecen «epic», «user stor», «backlog» ni «sprint» (`curl` y `grep`, 2026-12-08). Ese nivel de producto lo pone el mapa-simple.
- **La casa ya tiene los dos niveles.** La spec es «suficiente para la próxima porción de trabajo» (`DOC-SDD:L48`), y la guía de SDD encadena visión, historias, backlog y plan de sprint (`MPS:L647-L656`).
- **La tabla [MC] queda con correcciones.** Verificar es parte de Build y equivale a la definición de terminado y a la revisión del compañero, no a la Sprint Review. Las tareas las genera el agente y la persona las revisa; equivalen a las tareas de la historia, no al Sprint Backlog. La spec no reemplaza a la historia: la vuelve verificable.
- **«La memoria» es la constitución, que escribe la persona.** `CLAUDE.md` dice «Who writes it: You» (`MEM`).

### 3.2 El mapa en dos niveles

```mermaid
flowchart TD
  subgraph PR["Nivel de producto · el mapa-simple · guía 3"]
    A[Problema] --> B[Visión y Product Goal] --> C[Épicas] --> D[Historias y Product Backlog] --> E[Sprint Planning]
  end
  subgraph PO["Nivel de porción · el ciclo SDD · guía 5"]
    K0[0 Constitución] --> K1[1 Research] --> K2[2 Specify] --> K3[3 Clarify] --> K4[4 Build: plan, tareas, implementar, verificar]
  end
  E -- cada historia elegida baja a una porción --> K1
  K4 -- caso que nadie previó: primero la spec --> K2
  K4 -- porción verificada --> D
```

La tabla completa, con la pregunta para ubicarse, el artefacto, la persona, la pieza del asistente y el equivalente en el mapa-simple, es de T-N8.0.2 y T-N8.0.4 (`ART` 2.0, «Unidades y temas»). En el repo la resumía `Mapa-En-Dos-Niveles.md` (EJ-N8.11), y la dibujaba la lámina de la guía 5.

**Actualización 2.1.3 (2026-12-10, fase 1163; `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`).** El mapa en dos niveles salió de la guía 5 por pedido de quien pidió (9/12): T-N8.0.2 se retiró, `Mapa-En-Dos-Niveles.md` (EJ-N8.11) sale del repo y los recorridos de CON-5 y CON-7 cambian (CON-5 → T-N8.1.3; CON-7 → guía 4, y remite T-N8.0.5). La guía 5 sigue el ciclo de Spec Kit desde una funcionalidad (`ART` 2.1.3 §5.5); la lectura de este mapa entra reducida, como hipótesis a contrastar, en T-N14.1.3 de la guía 8. El diagrama queda como se aprobó, como registro.

### 3.3 Las cuatro preguntas

| Pregunta (`DEV:L34`) | Tema dueño | Respuesta corta |
| --- | --- | --- |
| «¿Qué cambia con el uso de spec?» | T-N8.0.1 | El descenso no cambia. La spec es el artefacto del que sale el código y contra el que se verifica |
| «¿Cómo son los pasos?» | T-N8.0.2 | Constitución, Research, Specify, Clarify y Build, con la vuelta a la spec |
| «¿Qué preguntas me hago para identificar qué paso debo aplicar?» | T-N8.0.3 | ¿Qué artefacto de esta porción falta o no está aprobado? |
| «¿Cómo construyo los agentes?» | T-N8.0.4, que remite a la guía 4 | Con tres piezas (§3.4) |

Son también las preguntas de consulta candidatas CON-4 a CON-7 (ENM-C, C-11).

### 3.4 Cómo se construyen los agentes

Son tres piezas, de la más estable a la más puntual (`DEV:L62-L65`, adaptada en ENM-B §3.5 y N11 §1.1):
1. **La memoria del proyecto.** Es la constitución, `CLAUDE.md` o `AGENTS.md`. Su mecanismo es de T-N11.3.2, y su contenido SDD, de T-N8.2.1.
2. **Las skills.** Son un procedimiento repetible por fase: especificar, entrevistar en Clarify, verificar. Su dueño es T-N11.3.1. Se capturan después de hacer la fase a mano: «for the third time → Capture it as a skill» (`CC-EXT`).
3. **Los subagentes.** Son ayudantes con su propio contexto: el que investiga en Research y el que revisa en la verificación. Su dueño es T-N11.2.2.

La guía 4 los construye sobre la porción de N8 (U-N11.2 y U-N11.3), con sus tres plantillas. La guía 5 los usa paso por paso. Los agentes por capa siguen afuera (K19, la contradicción sobre el nivel de los agentes, que resolvió quien pidió en `DEV:L646`; `ART` 2.0 §4.6).

### 3.5 Paso a paso con la línea tradicional

| Paso | Tradicional (guía 3) | SDD (guía 5) |
| --- | --- | --- |
| Producto y Sprint | Problema → Sprint Backlog (U-N7.3 a U-N7.6) | El mismo |
| Reglas del proyecto | Definición de terminado (T-N7.5.3) | Constitución (T-N8.2.1) |
| Investigar | Análisis funcional y técnico | Research con subagentes, notas con fuente |
| Qué debe hacer | Historia con criterios (T-N7.3.4) | `spec.md`, que vuelve verificable la historia |
| Lo ambiguo | Refinamiento (T-N7.5.2) | Clarify: el asistente entrevista y la persona decide |
| Cómo | Análisis técnico | `plan.md`, aprobado antes del código |
| Tareas | Tareas de la historia (U-N7.4) | Las genera el agente y las revisa la persona |
| Implementar | Desarrollo del Sprint | El agente ejecuta y la persona confirma |
| Probar | Casos de la tarea 8 y de los criterios (U-N5.6, U-N5.7) | Matriz criterio → prueba, y cada prueba generada se ve en rojo (U-N5.8, U-N8.4) |
| Cerrar | Definición de terminado | La misma, más la verificación contra la spec |
| Volver | Backlog vivo | Primero la spec, después el código |
| Mejorar el cómo | Retrospectiva | Constitución o skill corregida |

Fuentes: ENM-B §3.2 y ENM-A, B5. Los capítulos de pruebas de las guías 3 y 5 aplican temas de la guía 2 y no son dueños de ninguno (`DEV:L403`).

**Actualización 2.1.1 (2026-12-08).** Errata E8 (`ART` 2.1.1, fase 1186; carta `CT/OUTPUTs/Expedientes/0002-Construccion-Guias/evidencia/016-carta-version-2-1-1.md`): en la fila «Reglas del proyecto», el dueño de la definición de terminado es T-N5.6.3 (guía 2); T-N7.5.3 es dueño del incremento y nombra el terminado en una línea (`CT/OUTPUTs/Bitacoras-Redaccion/Guias/Coordinacion-Trazados.md` §2, R9, y §3, punto 2). La tabla queda como se aprobó.

**El caso completo, dos veces** (ENM-C, C-9):
- **la línea B** es I0 más el código de ID-1;
- **la línea C** es ID-2C, una aplicación propia A CONSTRUIR, de I0 a I5 (2.1.3: ya no; lleva una `specs/NNN-…/` por funcionalidad y la constitución una vez, con `id2c-i1` a `id2c-i3` obligatorias, y `id2c-i4` e `id2c-i5` A CONSTRUIR en C, sin etiqueta; `ART` 2.1.3 §7);
- **`Comparacion.md`** (EJ-N8.10) las mide sobre la porción E1, con un solo eje cambiado.

## 4. Las guías

El detalle por unidad está en `ART` 2.0, secciones «Las guías y su núcleo dueño» y «Unidades y temas».

**Actualización por la versión 2.1 del temario (2026-12-08).** Donde este Plan remite a «`ART` 2.0», rige la 2.1 desde que la apruebe el jurado de la fase 1135: cambiaron las unidades, los dueños, las rutas de lectura, el catálogo de ejemplos y la ruta de la PPS. El texto aprobado no cambia (consistencia de la 2.1, H-CS21.11).

### 4.1 Siete guías y dos complementos

| Guía | Núcleos | Unidades | Qué hace |
| --- | --- | --- | --- |
| 1 · Arquitectura .NET Clean | N1, con N2, N3 y N4 como capas | 31 en la 2.0, más los de la 2.1 | Los fundamentos. Abre con el esquema vista, servicio y DAL y sus problemas (U-N1.9, ENM-A). Con la 2.1 suma el arranque de .NET y `Program.cs` (AJ-9), EF Core con sus prácticas, la herencia, el contraste DAO y el anexo de mapeos (AJ-1, AJ-3), controladores con DTO y su mapeo (AJ-8), y el sistema de diseño V2 con el ABM del panel y el bundle JS (AJ-6) |
| 2 · Pruebas | N5 | 8 | Qué prueba lleva cada capa (T-N5.1.4), con la E2E completa |
| 3 · Desarrollo tradicional | N7 | 7 | La guía 1, con las pruebas de la 2, por el mapa-simple |
| 4 · Agentes, orquestación, skills y memoria | N11 | 6 | Los siete conceptos, los seis marcos en dos familias y el ejemplo común. Sirve a la 5 y a la 6 |
| 5 · Desarrollo con SDD | N8, con U-N8.0 | 5 | Parte 1, el diseño (U-N8.0 a U-N8.3); parte 2, las pruebas (U-N8.4, con temas de la guía 2) |
| 6 · Capa de IA y aplicaciones conversacionales | N12 | 8 | La IA dentro de la aplicación de la guía 1: diseño conversacional, conocimiento, herramientas con aprobación, medición y operación. Usa la 1, la 2 y la 4, y de la 3, U-N7.3, prerrequisito de U-N12.2. Con la 2.1 suma la consola conversacional en el panel (AJ-7) y tres proveedores por configuración (AJ-10) |
| 7 · Aplicaciones móviles con UICascaron | N13, nuevo en la 2.1 | por definir en la 2.1 | La app de captura en campo con el framework UICascaron: contenedor MAUI, contenido Blazor WebAssembly en `HybridWebView`, OTA firmada con vuelta atrás, puente de capacidades, trabajo sin red con outbox, y cámara, audio y GPS. Los fundamentos de MAUI y Blazor entran «siempre mediante el framework» (AJ-2). Usa la 1, la 2 y el complemento de Mapas. Su ejemplo integrador es RelevamientoVial, citado por commit |
| Complemento · Entorno, contenedores, Git y CI | N6 | 6 | Lo usan las guías 1, 2, 3 y 5 |
| Complemento · Mapas y GIS | N9 | 5 | Lo usan las guías 3 y 5, en el tramo (E3) |

- **Las unidades suman 76,** según los documentos 1.1. `EST` supone unas 77, porque ENM-B 1.1 retiró U-N8.5. La cuenta exacta la da la 2.0.
- **N10 no es una guía:** es el método con que se escriben todas.
- **Los nombres.** Las guías se llaman «guía 1» a «guía 7», porque G1 a G5 son las compuertas. La 5 dice SDD, no spec (`DEV:L160`).

**Actualización por la versión 2.1 del temario (2026-12-08).** La 2.1 fija lo que la tabla dejaba por definir (`ART` §4.1.1): la guía 1 tiene 37 unidades (N1 11, N2 9, N3 7, N4 10); la 6, 9, con U-N12.9; la 7, 8 (U-N13.1 a U-N13.8), y usa la 1, la 2, el complemento de Mapas y, del de Entorno, contenedores, ramas y CI. Los dos complementos los usa también la 7. Las unidades suman 91. La tabla y la cuenta de arriba quedan como se aprobaron; para las cifras manda `ART` (H-CS21.5).

**Actualización 2.1.1 (2026-12-08).** Errata E1 (`ART` 2.1.1, fase 1186; carta `CT/OUTPUTs/Expedientes/0002-Construccion-Guias/evidencia/016-carta-version-2-1-1.md`): la fila del complemento de Mapas se lee «lo usa la guía 3 sólo en T-N7.3.2 (U-N9.1 y U-N9.2), y la 7 (U-N9.5)»; ni la 3 ni la 5 usan el escenario E3 (`ART` §4.1.1). La tabla queda como se aprobó.

**Actualización 2.1.3 (2026-12-10, fase 1163; `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`).** Son **ocho guías**: la 8, «SDD en equipo» (N14, 7 unidades), aprobada por quien pidió el 9/12 a las 13:50, va después de la 5 y usa la 5 y el complemento de Entorno. La 5 se titula «SDD (Spec Kit)» y se rediseña sobre Spec Kit 1.4.9 (sin el puente a Scrum). El complemento de Entorno lo usan también la 6 (U-N6.2, para T-N12.3.5) y la 8. Las unidades suman 98. Las cifras, en `ART` 2.1.3 §4.1.1.

### 4.2 Los temas dueños

Un tema tiene un solo lugar dueño. Los demás lo nombran en una línea y remiten (`DEV:L279`). Dos guías dueñas del mismo tema es un hallazgo P1 (folio 011 §4).

| Tema | Dueño | Lo usan |
| --- | --- | --- |
| Clean frente a vista, servicio y DAL | Guía 1, U-N1.9 | `03-Metodos-Y-Marcos/` (EJ-N1.18) |
| La prueba depende de la capa | Guía 2, T-N5.1.4 | Guías 1, 3 y 5 |
| Modelo, contexto, herramienta, agente, orquestación, skill, MCP y la memoria como mecanismo | Guía 4, T-N11.1.1 a T-N11.3.3 | Guías 5 y 6 |
| La constitución como artefacto SDD | Guía 5, T-N8.2.1 | Guía 4 |
| El mapa en dos niveles (2.1.3: sale; en su lugar, el mapa de la estructura SDD) | Guía 5, U-N8.0 | Mapa conceptual (`Mapa-De-La-Estructura-SDD.md`, EJ-N8.18) y lámina |
| El trabajo en equipo con SDD (2.1.3) | Guía 8, N14 | Guía 5 (una línea), complemento de Entorno |
| El prompt estructurado (2.1.3) | Guía 4, T-N11.3.4 | Guía 5 |
| Tradicional frente a SDD | Guía 5, U-N8.1, con EJ-N8.10 | `03-…` (EJ-N8.12) |
| La IA dentro de la aplicación | Guía 6 (N12 §1.2) | Guía 4 |
| Las suites que corren en cada integración | Guía 2, U-N5.8 | El pipeline, del complemento N6 |
| El arranque de .NET: host, `Program.cs`, registro de servicios (AJ-9) | Guía 1, unidad nueva de N1 | Todas las guías con código |
| EF Core, sus prácticas, la herencia y el anexo de mapeos (AJ-1, AJ-3) | Guía 1, N2 | Guías 2, 5, 6 y 7 |
| Controladores, DTO y mapeo (AJ-8) | Guía 1, N3 | Guías 5, 6 y 7 |
| El sistema de diseño V2 y el ABM del panel (AJ-6) | Guía 1, N4 | Guías 6 y 7 |
| Integración de proyectos no .NET por bundle JS (AJ-6) | Guía 1, N4 | Complemento de Mapas (Leaflet) y guía 7 |
| La consola conversacional en el panel (AJ-7) | Guía 6, N12 | Guía 1 (N4) remite |
| La app móvil con UICascaron (AJ-2) | Guía 7, N13 | — |

**Actualización por la versión 2.1 del temario (2026-12-08).** La 2.1 fija tres dueños más (`ART` §4.1.1; H-CS21.10):

| Tema | Dueño | Lo usan |
| --- | --- | --- |
| Cómo cruza un dato entre C# y un proyecto no .NET por bundle JS | Guía 1, U-N4.10 | Complemento de Mapas, dueño de qué capa cruza hacia el mapa (U-N9.4) |
| El servidor Ollama local y su montaje en un contenedor | Guía 6, T-N12.3.5 | Guía 4 remite |
| La captura sin conexión (U-N4.8) y la «auth en MAUI» (U-N3.7) | Guía 7, N13 (K-N13.1, K-N13.4) | Guía 1 remite |

**Los ejemplos compartidos** (folio 012, decisión 1). `AIX/08`, 11, 12, 13 y 14 llevan un solo id, el de N12: EJ-N12.8 y EJ-N12.11 a EJ-N12.14, como ya los usa N11 1.1. Lo que demuestran (agencia, herramienta, orquestación y MCP) es tema de N11, por `DEV:L164` y por H-N12.1, el hallazgo de la refutación de N12 que encontró dos guías dueñas de la agencia y de esos cinco ejemplos. Los EJ-N11.3 a EJ-N11.7 que nombra N12 1.1 son alias viejos que no se trasladan: donde N12 los nombra, dice «lo usa la guía 4 (T-N11.x)». Así queda resuelta K-N11.5.

### 4.3 Las rutas de lectura

| Id | Para quién | Recorrido |
| --- | --- | --- |
| RL-1 | El novato | Entra por el caso y su problema; sigue con 1, 2 y 3, y después 4 y 5 si trabaja con SDD |
| RL-2 | Quien pasa del ciclo tradicional a SDD | 1, 2, 4 y 5 |
| RL-3 | El grupo que integra IA | 1, 2, 4 y 6, más U-N7.3 de la guía 3 antes de U-N12.2, que la pide |
| RL-4 | La PPS | La que fija su plan, con las marcas PPS |
| RL-5 | Quien consulta un tema | Por pregunta, desde `Preguntas-De-Consulta.md` |
| RL-6 (propuesta para la 2.1) | La extensión móvil de la PPS: la app de captura | 1, 2, el complemento de Mapas y 7 |

Fuente: `DEV:L253-L258`, con los ids de ENM-C, C-7. La RL-6 sale de AJ-2: quien pidió dice que la extensión de la PPS «va a necesitar hacer una aplicación tipo como la de la PoC de relevamiento vial» (`REV`).

**Actualización por la versión 2.1 del temario (2026-12-08).** La 2.1 adopta RL-6 con el complemento de Entorno: «1, 2, los complementos de Entorno (U-N6.1 a U-N6.6, que piden U-N13.5 y U-N13.7) y de Mapas, y 7» (`ART` §4.3.2), por los prerrequisitos de esas dos unidades (`ART` §5.7.1). La fila de arriba queda como se aprobó (H-CS21.4).

**Actualización 2.1.1 (2026-12-08).** Errata E3 (`ART` 2.1.1, fase 1186; carta `CT/OUTPUTs/Expedientes/0002-Construccion-Guias/evidencia/016-carta-version-2-1-1.md`): RL-6 suma, como remisión de U-N13.8, U-N7.3 y U-N7.5 de la guía 3 (variante B) y U-N8.2 a U-N8.4 de la guía 5 (variante C). Errata E11: RL-1 lee U-N9.1 y U-N9.2 del complemento de Mapas en el paso de la guía 3, antes de U-N7.3; RL-2 no lo usa (`ART` §4.3.2).

**Dos dependencias invertidas** (veredicto de la 2.0, E-2): la guía 1 usa como dato las historias del caso y remite a la guía 3, que enseña a producirlas; lo mismo hace la guía 2 en U-N5.6. U-N5.8 se parte: la CI va en la guía 2, y la verificación contra la spec, en la parte 2 de la guía 5.

### 4.4 La ruta de la PPS y sus marcas

**La marca.** Cada unidad y cada tema llevan «Marca PPS», con uno de cuatro valores: esencial, complementario, opcional o sin fuente en el Plan. La marca dice qué usa la PPS, no cuánto se desarrolla el tema (ENM-C, C-8).

**Las marcas que cambian:**
- **Las guías 4, 5 y 6:** «sin fuente en el Plan», porque el Plan no nombra SDD, agentes ni IA (ENM-B §3.9; N11 §1.2; N12 §1.1). Si la PPS toma la línea C, se recomiendan U-N8.0, T-N8.2.2 y T-N8.4.1, con U-N11.1 a U-N11.3 antes de U-N8.0, que las pide; sus horas quedan SIN VERIFICAR, porque el Plan de Trabajo no nombra agentes (`ART` 2.0 §4.3.3, «Ruta C»).
- **U-N1.9:** esencial.
- **U-N5.5, la E2E:** opcional, y completa en la guía.
- **La unidad nueva de AJ-9** (el arranque de .NET: el host, `Program.cs` y el contenedor de servicios): esencial (`REV`, AJ-9).
- **La guía 7:** su marca se fija en la 2.1 contra el Plan de Trabajo, donde ya están E5 (relevamiento sin señal) y PdC-8 (captura sin conexión).

**Actualización por la versión 2.1 del temario (2026-12-08).** La 2.1 fija la marca de la guía 7: N13 entero, «opcional», en la ruta RL-6 (`ART` §4.3.3), coherente con E5 y PdC-8, que siguen en `X`, fuera del compromiso de 60 h (`ART` §7 y su tabla de incrementos) (H-CS21.5).

**La ruta.** Es el orden de la 1.5, ahora como ruta de lectura, anclada al corte T-22 y provisional. Si rige otro plan, se rehace la ruta y las guías no cambian (`DEV:L86`, [MC] adoptada por ENM-C, C-7). En el repo va en `Rutas-De-Lectura.md`, y su texto es el de `ART` 2.0, sección «Orden de las guías y rutas de lectura».

## 5. La forma

Los textos que se integran están en `ART` 2.0, secciones «Metodologías», «Catálogo consolidado de ejemplos» y «Plan de la construcción».

### 5.1 Un documento por guía

Quien pidió lo decidió así: autocontenido, con índice, «no delta» (`DEV:L397`, L596). La forma es la de ENM-C, C-2.
- **Dónde va:** `RG/Guias/<nn>-<Nombre>/<Nombre>.md`.
- **Capítulo y sección:** el capítulo es la unidad y la sección es el tema. El título lleva el id («T-N1.1.2 Solución, proyecto, referencia»), que da un ancla estable.
- **Las secciones:** cada una tiene las siete partes de N10 y abre con una línea: «Marca PPS: … · Escenarios: … · Ejemplos: …».
- **El frontmatter:** uno por guía, con los campos de N10 §5.3 más `traces`, `guia`, `nucleos` y `escenarios`. Si la guía tiene código, lleva `sdk_validado` con cada entorno usado: el SDK de `global.json` y, en la guía 4, Python.
- **El relato:** cada capítulo abre con qué es, para quién, qué deja y qué hay que saber antes (`DEV:L280`; ENM-A, B7).
- **Sin duplicar:** lo que una guía toma de otra lo resume en una o dos líneas y remite.
- **Sin choques:** las mesas escriben en `CT/OUTPUTs/Bitacoras-Redaccion/`, y la etapa 6 arma el documento (`DEV:L405`).
- **Cumple el Profile:** el capítulo es su «unidad temática» (`PRF:L47`).

### 5.2 La lámina, primero

Cada guía tiene una lámina que «permite entender todo el conjunto de temas como lo hace mapa-simple.bmp» (`DEV:L639`). La forma es la de ENM-C, C-3:
- **Va primero.** Su borrador entra en la etapa 0, y quien pidió lo aprueba antes de que se escriba la guía (`DEV:L411`).
- **En PNG, con su fuente editable al lado,** como la LD-01: «Toda corrección se hace en el `.def.json`» (`LD01:L26-L29`). El generador, si lo hay, va en `tools/laminas/`.
- **Con su explicación en texto,** dentro del documento.

**Las láminas hermanas comparten el dibujo:** la 1 y la 2, el stack; la 3 y la 5, el recorrido; la 6 parte de la LD-01 y le suma el puerto, los casos de uso y los anillos (N12 §8).

**Las otras piezas.** La lámina del conjunto va en `02-Mapa-Conceptual/`, y con la guía 7 son diez láminas. La del conjunto ya tiene un borrador, pedido por quien pidió el 8/12: está en `CT/OUTPUTs/Laminas/LC-00-Conjunto/`, y el trazado lo ajusta. Las imágenes van en `Images/`. Las láminas son la excepción a mermaid (R-N10.2).

### 5.3 Las plantillas, con su guía

| Guía | Plantillas |
| --- | --- |
| 1 | `Plantilla-ADR.md` |
| 2 | `Plantilla-Caso-De-Prueba.md` |
| 3 | `Plantilla-Historia-De-Usuario.md`, `Plantilla-Plan-De-Pruebas.md` |
| 4 | `Plantilla-CLAUDE.md`, `Plantilla-Agente.md`, `Plantilla-Skill.md` |
| 5 | `Plantilla-Spec.md`, `Plantilla-Plan.md`, `Plantilla-Tasks.md` |
| 7 | Las fija el trazado de la guía 7 |
| 8 | `requerimiento.yml`, `pull_request_template.md`, `CODEOWNERS` y `ruleset-rama-principal.json` (2.1.3; `TR8` §5) |

La guía 1 suma un anexo propio, `Anexo-Mapeos-EF-Core.md`: la tabla de consulta rápida de AJ-1, con una fila por caso (uno a uno, uno a muchos, muchos a muchos, objeto de valor, herencia TPH, TPT y TPC, clave compuesta, índice único, conversión, geometría y filtro global).

Sale de `DEV:L416`, y la plantilla del agente pasa a la guía 4 (ENM-C, C-4). En `Anexos/` quedan el glosario y las listas.

**Actualización 2.1.1 (2026-12-08).** Decisión P2 de quien pidió (2026-12-08, 20:41) (`ART` 2.1.1, fase 1186; carta `CT/OUTPUTs/Expedientes/0002-Construccion-Guias/evidencia/016-carta-version-2-1-1.md`): `Plantilla-Plan-De-Pruebas.md` pasa a la guía 2, la del tema dueño T-N5.7.1, que la comenta en su parte 7. La guía 2 queda con `Plantilla-Caso-De-Prueba.md` y `Plantilla-Plan-De-Pruebas.md`, y la 3 con `Plantilla-Historia-De-Usuario.md`; la 3 y la 7 usan la del plan de pruebas y remiten (`ART` §5.2.1). La tabla queda como se aprobó.

**Actualización 2.1.3 (2026-12-10, fase 1163; `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`).** Las tres plantillas de la guía 5 siguen, con el texto de Spec Kit y el aviso MIT al pie (carta 037, decisión 5). La guía 8 lleva las cuatro de la fila 8, en `Guias/08-SDD-En-Equipo/Plantillas/`.

### 5.4 El árbol tentativo del repo

Es el de `DEV:L296-L395`, con los ajustes de ENM-C, C-4. Lo ajusta el trazado.

**Actualización por la versión 2.1 del temario (2026-12-08).** La 2.1 adopta RL-6: `README.md` presenta las rutas RL-1 a RL-6 (`ART` §8, ajuste 1) (H-CS21.4).

```text
Documetacion.Referencia-GuiasEstudio/
├── README.md, CHANGELOG.md          ← contenido y rutas RL-1 a RL-5 (y RL-6, si la 2.1 la adopta)
├── global.json                      ← un SDK para todos los ejemplos
├── Directory.Packages.props         ← versiones fijas (folio 012, decisión 3)
├── .gitattributes, tools/laminas/
├── 00-Temario/                      ← el temario final, con rutas revisadas antes de publicar
├── 01-Marco-De-Referencia/          ← escenarios, contextos, actores, caso (I0 a I7, sin horas)
├── 02-Mapa-Conceptual/              ← mapa del conjunto, estoy acá, preguntas de consulta, rutas,
│                                      mapa-simple (.md y .png), mapa de la estructura SDD, lámina del conjunto
├── 03-Metodos-Y-Marcos/             ← Clean frente a vista/servicio/DAL; tradicional frente a SDD
├── Guias/
│   ├── 01-Arquitectura-NET-Clean/ … 08-SDD-En-Equipo/   ← documento, lámina y fuente, plantillas, Images/
│   │                                  (la 5 es 05-Desarrollo-Con-SDD; la 1 lleva además Anexo-Mapeos-EF-Core.md)
│   └── Complemento-Entorno-Contenedores-Git-CI/, Complemento-Mapas-Y-GIS/
├── Ejemplos/
│   ├── Ejemplos.sln, README.md      ← la solución y el catálogo
│   ├── 01-Clean/ … 08-SDD-En-Equipo/ ← un ejemplo por carpeta: README.md, src/, tests/, SALIDA.md
│   │   └── 04-Agentes/              ← 00-Comun/, 01-LangChain/ … 06-Agent-Skills/, Comparacion.md
│   └── Complementos/
├── Integracion/
│   ├── ID-1-Compromiso-Desde-Cero/  ← E1 → E2 → E4, una etiqueta por incremento
│   ├── ID-2-Misma-Porcion-B-Y-C/    ← B-Tradicional/, C-Con-SDD/ (ID-2C), Comparacion.md
│   ├── ID-3-Tramo-En-El-Mapa/
│   └── Pruebas-De-Concepto/
└── Anexos/                          ← glosario y listas de verificación
```

**Actualización 2.1.3 (2026-12-10, fase 1163; `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`).** En `02-Mapa-Conceptual/` sale `Mapa-En-Dos-Niveles.md` (EJ-N8.11) y entra `Mapa-De-La-Estructura-SDD.md` (EJ-N8.18). `Guias/` y `Ejemplos/` suman la guía 8 (`08-SDD-En-Equipo/`). `00-Temario/` lo arma la cohesión desde `ART` 2.1.3 (carta 037, decisión 7).

### 5.5 Los ejemplos

**Tres clases** (`DEV:L420`): los puntuales, en `Ejemplos/`; las integraciones, en `Integracion/`; las pruebas de concepto, junto a ellas. El catálogo completo es el de `ART` 2.0, sección «Catálogo consolidado de ejemplos».

**Reglas:**
- **Teoría y ejemplo se enlazan por id.** Un ejemplo no explica teoría: remite al tema (`DEV:L421`).
- **Lo existente se cita con ruta y revisión, sin copiarlo** (`DEV:L422`). `LAB/capturas/` y `LAB/Conceptos-DI/` también se citan, porque Lab-Documentos es público (ENM-C, C-5). Lo que está sólo en el remoto va «Er» con su commit; EJ-N12.19 queda en `LE@1f02f40` (folio 012, decisión 4).
- **Lo A CONSTRUIR se construye en `RG/`.** Cada ejemplo lleva `README.md`, `src/`, `tests/` y `SALIDA.md` con la salida y el SDK (`DEV:L424`). Los E\* se corren y se capturan antes de publicarse (G2).
- **Ningún ejemplo con IA usa datos reales** de SigmaVial ni del organismo: los datos son inventados y van ILUSTRATIVO (folio 011 §5, restricción 8).
- **El modelo de IA se elige por configuración:** el servidor Ollama local, Gemini en su nivel gratuito o Claude por su API (AJ-4, AJ-10). Ningún ejemplo usa una suscripción de consumo como motor. En el nivel gratuito de Gemini, Google puede usar lo que se le manda: sólo van datos inventados, y sus condiciones se verifican al escribir.
- **Toda interfaz usa el sistema de diseño V2** (AJ-6): el panel de la guía 1, la consola conversacional de la guía 6 y, donde aplique, la app de la guía 7.
- **La guía 7 cita UICascaron por commit,** nunca por la rama principal: hoy el framework está en `e63fe48` (consulta 40). Mientras RelevamientoVial no exista, los pasantes practican con la PoC mínima de `Demo/` y con la app de plantilla de la fase 537 de UICascaron.

**Actualización por la versión 2.1 del temario (2026-12-08).** **El ancla pública de lo que sólo tiene fuente privada** (`ART` §0, «Lo privado»; H-CS21.9). T-N4.3.4, T-N4.3.5, T-N4.4.x, T-N4.9.x, T-N4.10.x y U-N12.9 sólo tienen anclas en conocimientos privados, que el material no enlaza ni nombra (§5.7). En la guía, el ancla es el ejemplo propio con su `SALIDA.md` (EJ-N4.19 a EJ-N4.21, EJ-N12.26) o una fuente oficial pública. Lo que no tenga ninguna de las dos no se afirma como hecho: se demuestra con un ejemplo A CONSTRUIR o va como criterio del material, sin cita y SIN VERIFICAR. Rige desde la etapa 0.

**Para Windows y Visual Studio** (`DEV:L427-L433`; ENM-C, C-5):
- **Las carpetas de `Ejemplos.sln`** son iguales a las del disco.
- **Cada proyecto lleva el id del ejemplo en su nombre.** Que Visual Studio rechace nombres repetidos está SIN VERIFICAR, y la regla vale igual.
- **Lo que no es .NET entra como archivo de la solución,** como Python, QGIS o una historia. Python se corre desde la terminal, con `requirements.txt` fijado.
- **Las pruebas que piden base, navegador o modelo llevan categoría,** para correr las demás de un tirón (ENM-A, B6; N12 §8).
- **Las carpetas llevan nombres cortos.** MAX_PATH «is defined as 260 characters» (Microsoft Learn, 2026-12-08).
- **La integración lleva una solución por aplicación:** la de ID-1 y la de ID-2C.

### 5.6 La integración por incrementos

- **ID-1** crece de I1 a I5, con una etiqueta de git por incremento. Cada capítulo enlaza el estado del código en su punto, sin copias (`DEV:L425`).
- **La línea B** son los artefactos del método en `B-Tradicional/`, enlazados a las etiquetas de ID-1. El código se enlaza, no se copia: quien pidió aceptó §9.7 (a).
- **ID-2C** crece de I0 a I5 con sus propias etiquetas. **ID-3** recorre E1 → E3.
- **Actualización 2.1.3 (2026-12-10, fase 1163; `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`).** ID-2C ya no recorre «E7→E1→E2→E4» ni «I0 a I5»: lleva una `specs/NNN-…/` por funcionalidad y la constitución, una vez. Obligatorias: `id2c-i1` (EJ-N8.5, copia), `id2c-i2` (spec 001, HC-2 y HC-3, copia de EJ-N8.9) e `id2c-i3` (spec 002, HC-5 y HC-6). `id2c-i4` (spec 003: niveles y autor, HC-7 y HC-8 sobre el bacheo) e `id2c-i5` (spec 004, desde cero, HC-9) quedan A CONSTRUIR en C y no se etiquetan: no entraron en la ventana de la fase 1158, e `i5` va después de `i4`. HC-1 y HC-4, A CONSTRUIR en C. E7 queda sólo en B (despacho de la 1158, decisiones 1 y 2; `BR/Integracion/ID-2/Notas/ID-2.alcance.md` §1 y §3).
- **La deuda D8** se resuelve antes de integrar I1 e I2 (`ART` 2.0, «Caso de estudio»).

### 5.7 Lo que no va al repo, y público o privado

**Lo que no va al repo.** Las bitácoras, los expedientes y las versiones del temario quedan en el `.Documentacion`, y los borradores de las mesas, en `Bitacoras-Redaccion/`. Al repo va sólo lo terminado (`DEV:L435-L437`).

**Los dos repos son públicos.** Es un dato medido, no una pregunta:
- **Cómo se midió:** la API anónima de GitHub da 200 y `private: false` para github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio (`RG/`) y para github.com/Activos-Viales/Documetacion.Referencia-GuiasEstudio.Documentacion (presidencia, 2026-12-08 02:13, despacho del folio 013). Las dos páginas responden 200 sin sesión (`curl`, 2026-12-08 02:35).
- **Qué tiene `RG/`:** sólo `README.md` y `.gitignore`, del commit `b54d991`.
- **Qué tiene el `.Documentacion`:** nada de esta mesa está versionado. `PROMPTs/DEVs/` y `Mis-Devoluciones/` no tienen seguimiento (`git status`), y las bitácoras, los expedientes y la devolución traen rutas del workspace.
- **Qué implica:** «lo que no va al repo» de guías no quiere decir «privado». Lo que se versione en cualquiera de los dos queda público, y no puede llevar nada privado de los repos que cita.

Quien pidió aceptó la recomendación de §9.4. **Las fuentes privadas** (los conocimientos de `IA.Knowledge.Base` y PushDispatch) no se enlazan ni se nombran en el material: su contenido se traslada con ejemplos propios (§2 bis).

## 6. Cómo se construye

Quien pidió fijó el camino: trazar las guías desde los temarios, una mesa especializada por capítulo, revisión por capítulo, y una mesa final que dé «coherencia y cohesión e integración… pero que no pierdan la identidad los temas» (`DEV:L266`; L584). ENM-C, C-6, lo parte en siete etapas, y la revisión de quien pidió suma antes la 2.1 (§6.1). Las 0 a 3 son las de `DEV:L272-L276`, y su «Integración» se parte en tres: la 4, del caso; la 5, piezas transversales; y la 6, cohesión final.

### 6.1 Las etapas, su compuerta y quién la aprueba

G1 a G5 son las compuertas de forma, evidencia, exactitud, identificación y publicación (`ART` 2.0, «De producción y evaluación del material»).

| Etapa | Qué hace y qué deja | Compuerta | Quién aprueba |
| --- | --- | --- | --- |
| 2.1 · El temario con la revisión | Lleva AJ-1 a AJ-4 y AJ-6 a AJ-10 al temario con la mesa (AJ-5, diferido). Son cuatro ítems, cada uno con constructora, refutador y aplicador: ENM-D (guía 1: `Program.cs`, EF Core, herencia, DAO, anexo, controladores y DTO), ENM-E (guía 1: sistema de diseño V2 y bundle JS), ENM-F (guías 4 y 6: consola conversacional, tres proveedores, servidor Ollama local) y N13 (guía 7, con la consulta a UICascaron). Después, la integración a `ART` 2.1, la consistencia con este plan y con el prompt, y el jurado | El jurado de la 2.1 | La presidencia, con el jurado. **Quien pidió** la ve junto con el trazado |
| 0 · Trazado y borrador de las láminas | Capítulos, unidades, ejemplos y fuentes de cada guía; el marco y la plantilla; la base técnica del repo. Deja el índice de cada guía, la tabla capítulo → unidades y nueve láminas en borrador, más la de la guía 7 (§5.2) | G1 y G3 sobre el marco | **Quien pidió**, antes de escribir (`DEV:L272`, L447) |
| 1 · Piloto | T-N1.1.2 con EJ-N1.1 por todas las mesas; sin cómputo, T-N7.3.3. Deja el molde de capítulo, el costo real, los umbrales de G4, si se parte la guía 1, y las respuestas a la primera pregunta de PP-1, a PP-2 y a PP-4 (E8). La carga de T3, segunda pregunta de PP-1, se mide en la etapa 2, y PP-3, con PdC-6 en la 4 (`ART` 2.0 §3.3 y §10.1) | G1 a G5 | La presidencia asienta la medida y recalcula; **quien pidió** la ve con el pase de la etapa 2 |
| 2 · Escritura | Una mesa por guía y por complemento: capítulos en `Bitacoras-Redaccion/` y puntuales con `SALIDA.md`, también los E\* | G1 y G2, por tema | Pasa a la etapa 3; quien escribe no aprueba |
| 3 · Revisión por capítulo | Otra mesa contrasta con fuentes, código y Profile, y deja el capítulo corregido | G3 y G4, por tema | El revisor del foco (G3) y un lector humano novel (G4; propuesta: un practicante) |
| 4 · Integración del caso | ID-1, con D8 antes de I1 e I2; ID-2C, `Comparacion.md` e ID-3; PdC-4 y PdC-2, después PdC-3 y PdC-1, después PdC-6, y PdC-5 en el Bloque 1 | G2 con SDK fijo; G3 | La mesa del caso, con el coordinador (V-COO) |
| 5 · Piezas transversales | `02-…`, `03-…` y `Anexos/`, que resumen y remiten | G1 y G3 | La mesa de piezas |
| 6 · Cohesión final | Lee todo junto: vocabulario, remisiones, dueño único, hilo del caso, glosario y láminas. Arma las guías en `RG/`, con README y CHANGELOG | G5 por guía; verificación global (`PRF:L73`); preguntas de consulta | La mesa de cohesión; lo publicado, con §9.4 |
| Versión preliminar | Recorte de las guías 1 a 3 revisadas, marcado «preliminar», para la reunión de quien pidió con los pasantes (planificador 50 y 51) | Las de la etapa 3 | **Quien pidió** (`DEV:L451`) |

```mermaid
flowchart LR
  OK{{OK}} --> V21[2.1 Temario con la revisión] --> E0[0 Trazado y láminas] --> A0{{Aprobación de quien pidió}} --> E1[1 Piloto: mide y recalcula]
  E1 --> E2[2 Escritura] --> E3[3 Revisión]
  E3 --> E4[4 Caso] --> E6[6 Cohesión]
  E3 --> E5[5 Piezas] --> E6
  E3 -. guías 1 a 3 .-> PRE[Preliminar para los pasantes]
```

**V-NOV, el lector novato,** va en cada mesa de escritura y de revisión. Marca dónde se pierde el destinatario y no decide contenido (`DEV:L284`). **No reemplaza a G4:** un agente que finge ser novato conoce el término oculto (ENM-C, D6).

### 6.2 Las mesas y sus voces

Es una propuesta de este Plan, con ENM-C (C-6), N11 §2, las voces de N12 en la carta 026 §4 y los roles de F14. El trazado la confirma.

| Mesa | Etapa | Voces |
| --- | --- | --- |
| Trazado, por guía | 0 | La voz técnica de la guía, V-EDM, V-ACA, UX (lámina), V-NOV; coordina V-COO |
| Guía 1 | 2 | V-NET, V-WEB y V-UX (capas de N3 y N4), V-ACA, V-EDM, V-NOV |
| Guía 2 | 2 | V-QA, V-NET, V-ACA, V-EDM, V-NOV |
| Guía 3 | 2 | V-AGI, V-NET, V-QA, V-ACA, V-NOV |
| Guía 4 | 2 | **V-AGT**, V-SDD, V-NET, V-ACA, V-EDM, V-NOV |
| Guía 5 | 2 | V-SDD, **V-AGT**, V-AGI (puente), V-QA (parte 2), V-NOV |
| Guía 6 | 2 | **V-CAI**, V-NET, V-QA, V-UX, V-ACA, V-NOV (`DEV:L274`) |
| Guía 7 | 2 | **V-MOV** (MAUI y Blazor WebAssembly mediante UICascaron), V-WEB, V-UX, V-QA, V-NOV; consulta a la sesión UICascaron |
| Complementos | 2 | V-OPS (N6) y V-GIS (N9), cada una con V-NOV |
| Revisión | 3 | Un revisor del foco que no escribió (V-AGT en la 4, V-CAI en la 6, V-MOV en la 7), V-EDL, V-NOV |
| Caso | 4 | V-COO, V-NET, V-QA, V-OPS; V-SDD y **V-AGT** en ID-2C; V-GIS en ID-3 |
| Piezas | 5 | V-EDM, V-ACA, UX, V-NOV |
| Cohesión | 6 | V-EDM, V-EDL, V-PRO, V-ACA, V-NOV y un lector por guía |

**Clave de voces** (F14, en `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` §0 y N10 §7.1; `ART` 2.0 §3.3, «Roles»):
- **por foco:** V-NET, referente .NET; V-AGI, metodologías ágiles; V-QA, QA; V-OPS, devops; V-WEB, diseñador web; V-UX, experiencia y flujo de usuario; V-GIS, mapas y GIS, y V-SDD, SDD, las dos ad hoc;
- **del material:** V-ACA, contenidos académicos; V-EDM, editor de material bibliográfico (editor de desarrollo); V-EDL, editor de libros (corrector de estilo); V-REV, revisor técnico;
- **de la producción:** V-COO, coordinador (turnos, revisores y compuertas); V-PRO, productor (editor de producción: orden, maquetación, enlaces, publicación e índice);
- **de la 2.0** (folio 011 §6): V-AGT, agentes y frameworks de agentes; V-CAI, capa de IA y diseño conversacional; V-NOV, el lector novato;
- **de la 2.1** (propuesta): V-MOV, aplicaciones móviles con UICascaron (MAUI y Blazor WebAssembly).

### 6.3 Lo que se suma

**Las preguntas de consulta, como criterio de aceptación** (`DEV:L89`, L286; ENM-C, C-11). Cada pregunta real tiene una entrada en `Preguntas-De-Consulta.md` que lleva a las secciones que la responden, y la etapa 6 acepta sólo si cada pregunta del criterio tiene su recorrido completo.
- **El criterio** son las preguntas literales de `DEV:L83`: CON-1, «¿Cómo diseño la capa de aplicación?», y CON-2, «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?», con su recorrido de cinco pasos (ENM-A, A4).
- **Las candidatas** son CON-4 a CON-8. No hay CON-3: se unió a CON-2 y su id quedó retirado (`ENM-C:L277`, C-11).
- **El límite.** Un conjunto malo lo pasaría con enlaces a secciones que sólo nombran el término. Por eso se combina con G4. Es necesario y no suficiente, y se amplía con preguntas reales de tutores y pasantes.

**«Las guías se escriben con el método que enseñan»** (`DEV:L285`; ENM-C §4, fila 6). Se adopta el método:
- el trazado es la spec de cada guía, y lo aprueba quien pidió;
- los capítulos son las tareas, con G1 y G2 como cierre;
- la revisión es la verificación contra los criterios.

Se rechaza usar la construcción como ejemplo de la guía 5: metería un segundo caso, y el conducido es uno (`N10:L103`).

**El orden de las guías** (`DEV:L449`; `EST` §6):
- **Las etapas 2 y 3 van por guía,** de la 1 a la 7, y de cada complemento, la parte que una guía usa va antes de esa guía (`ART` 2.0 §3.3 y §4.2). N6 va por tramos: U-N6.1 a U-N6.3, antes de la guía 1; U-N6.4 y U-N6.5, que piden N1, N3 y N4, después de la 1 y antes de U-N5.4; U-N6.6, que pide N5, después de la 2. N9, antes de la 3.
- **Dentro de una guía,** los capítulos van en paralelo, y cada revisión sigue a su escritura.
- **La etapa 4.** ID-1 espera las guías 1 a 3 revisadas, e ID-2C, la 4 y la 5.
- **Actualización (2026-12-08, 18:1x, por el pedido de quien pidió de acortar):** las etapas 2 y 3 siguen el orden de los prerrequisitos de `ART` 2.1, y no el número de la guía. La 4 empieza con la 1 terminada, en paralelo con la 2; la 5 y la 6 esperan la 3 y la 4; la 7, la 2, el complemento de mapas y UICascaron (`CT/OUTPUTs/Bitacoras/Integracion-2/Fases-Construccion.md` §3).
- **Actualización 2.1.3 (2026-12-10, fase 1163; `CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md`).** La 5 espera la 4, no la 3: U-N7.3 a U-N7.5 pasan a recomendadas (`RN8` §8, en `BR/Guias/05-Desarrollo-Con-SDD/Notas/Rediseno/Rediseno-N8.md`). La 8 espera la 5 y el complemento de Entorno.
- **La guía 7 va última.** Depende de la fase 537 de UICascaron (T1-7: CI, paquetes 0.1.0, plantilla y app externa), de la 594 (T1-12, tokens y guía de estilo) si cubre estilo, y del cierre de RelevamientoVial, que todavía no tiene fases. La dependencia se carga en la base de INFRA cuando exista la fase de escritura de la guía 7 (consulta 40, respuesta de UICascaron).
- **La dependencia invertida.** N7 alimenta a N1 y la guía 3 va después de la 1. Por eso la guía 1 toma las historias del caso como dato y remite a la 3 (ENM-C, C-7).

- **Actualización 2.1.1 (2026-12-08).** Errata E7 (`ART` 2.1.1, fase 1186; carta `CT/OUTPUTs/Expedientes/0002-Construccion-Guias/evidencia/016-carta-version-2-1-1.md`): U-N6.4 y U-N6.5 piden N2, N3 y N4, como dice `ART` §4.2, que rige; el primer punto de esta lista dice «N1, N3 y N4» (`CT/OUTPUTs/Bitacoras-Redaccion/Guias/Coordinacion-Trazados.md` §2, O5). El orden no cambia: van después de la guía 1, que contiene N1 a N4.

**El expediente nuevo.** La construcción abre su expediente en `CT/OUTPUTs/Expedientes/`; la propuesta es «0002-Construccion-Guias», y el 0001 queda como antecedente.
- **Su primer folio** es el contrato: el OK y su alcance, las restricciones del folio 011 §5 que siguen, las decisiones de §9 y la estimación de §7.
- **Después,** una carta por etapa, asentada antes de despachar, y una constancia al cerrarla, con su consumo medido.
- **El costo.** Cada etapa se carga a INFRA antes de lanzarla (`DEV:L288`, L490).
- **Dónde se escribe.** El texto se escribe en `Bitacoras-Redaccion/`. El código se construye en `RG/`, en una rama local y sin push: la base técnica en la etapa 0, los puntuales en la 2 y la integración en la 4.
- **Qué es publicar.** Es el push a la rama principal del remoto, y `RG/` es público (§5.7). El código entra ahí recién cuando pasó G3 y la revisión de quien pidió: «Nada de la construcción se publica sin mi revisión» (`CT/Redaccion-Guias-Y-Ejemplos.md`, Reglas).
- **Las erratas del temario.** La 2.1, que sale de la revisión de quien pidió (§6.1), es la que queda fija: después, ninguna mesa edita `ART`. Un error del temario va como errata al expediente nuevo; la presidencia lo resuelve y sale una 2.x con su control de cambios. Lo que toque una decisión de quien pidió, como un escenario nuevo, pasa antes por él.

## 7. Estimación por etapa

La estimación es de la presidencia (`EST`), copiada sin cambiar las cifras.

**Cómo se lee:** sólo las etapas 0 y 1 son firmes. Desde la 2, todo se recalcula con lo que mida el piloto antes de pedir el pase (ENM-C, C-6), y cada etapa se carga a INFRA antes de lanzarla.

**La unidad es el ktok:** la salida deduplicada por mensaje, medida con `medir-transcripto.py`.

**Comparables medidos** (tarea 181, `infra.tarea_fase`, 2026-12-08):

| Trabajo | Fase | ktok | Unidad |
| --- | --- | --- | --- |
| Mesa por núcleo (constructora, refutador, aplicador), Opus | 1028 y 1030 | 718,0 + 727,2 por 10 núcleos | ~145 por documento de ~46.000 caracteres (~48 por agente) |
| Integración del artefacto, 7 agentes Opus | 1029 | 534,1 | ~535 por artefacto de ~127.000 caracteres |
| Documentos de traslado (redactor Sonnet, revisor Opus) | 1034 | 1.976,9 por 10 documentos (~401.000 caracteres) | ~200 por documento de 40.000 caracteres (inflado por reescrituras, folio 009 §4.1) |
| Núcleos nuevos y enmiendas, 15 agentes Opus, 3 con web | 1104 | 792,8 | ~159 por ítem |

Fuera de la tarea 181, el indexado de la casa da ~38 por escritor y ~27,5 por verificador de un índice (fase 507). **No hay comparable de un ejemplo de código construido:** esa cifra es SIN MEDIR, y la fija el piloto.

**El volumen que se supone:**
- unidades, que serán capítulos: ~77 (60 de la 1.5, más 6 de N11, 8 de N12, 1 de ENM-A y 2 de ENM-B);
- temas, que serán secciones: ~245 (191 de la 1.5, más los nuevos);
- largo por tema con las siete partes: ~6.000 caracteres (4.000 a 8.000, SIN MEDIR; los documentos de detalle actuales promedian ~2.100 por tema y son resúmenes);
- ejemplos A CONSTRUIR: ~84 (62 de la 1.5, más los nuevos), y 19 o más E\* para correr y capturar;
- integraciones: ID-1 (I0 a I5), ID-2C, ID-3 y las PdC.

**Las cuentas de la 2.0.** `ART` 2.0 cuenta 76 unidades, 243 temas y 80 ejemplos A CONSTRUIR (§5 y §6); `EST` supone ~77, ~245 y ~84. Son aproximaciones declaradas: las cifras de `EST` no cambian, y el piloto recalcula desde la etapa 2.

**Actualización por la versión 2.1 del temario (2026-12-08).** Cuentas de la 2.1 (H-CS21.7), medidas con `grep` sobre las filas `| U-` y `| T-` de `ART` §5, contra la copia de la 2.0 (`CT/OUTPUTs/Bitacoras/Integracion-21/ART-2.0.copia.md`): 91 unidades; 313 temas, 70 más (31 en las siete unidades de los AJ, 7 en unidades que ya estaban y 32 en N13); 97 A CONSTRUIR, 17 más, y 25 E\* (`ART` §6); la guía 1, con 37 unidades y 123 temas (tenía 92). Las unidades de los AJ traen 4,4 temas por capítulo, contra 3,2 en la 2.0 (243/76), y N13 tiene 8 capítulos, no ~7. Las cifras de `EST` y de la tabla no cambian: el piloto recalcula por tema, también las filas de los AJ y de la guía 7.

| Etapa | Qué cuesta | Central | Rango |
| --- | --- | --- | --- |
| 0 · Trazado y láminas | 8 trazados (6 guías y 2 complementos), con trazador, refutador y aplicador (~110 cada uno); marco y plantilla (~150); 9 láminas (~45 cada una, SIN MEDIR); base técnica del repo (~120) | 1.550 | 1.200 – 1.950 |
| 1 · Piloto | T-N1.1.2 por todas las mesas, con EJ-N1.1 corrido y capturado | 320 | 250 – 400 |
| 2 · Escritura, con sus puntuales | ~77 capítulos con su escritor y V-NOV (~43 cada uno), ~84 ejemplos A CONSTRUIR con código, pruebas, compilación y `SALIDA.md` (~37 cada uno) y los E\* capturados (~15 cada uno) | 6.700 | 4.600 – 9.000 |
| 3 · Revisión por capítulo | ~77 capítulos con revisor y aplicador (~42 cada uno) y la revisión del código de ~84 ejemplos (~18 cada uno) | 4.700 | 3.200 – 6.300 |
| 4 · Integración del caso | ID-1 (~1.100), ID-2C (~1.300), `Comparacion.md` (~100), ID-3 (~250), PdC (~480) | 3.230 | 2.200 – 4.500 |
| 5 · Piezas transversales | `02-…`, `03-…` y `Anexos/`: unas 9 piezas, cada una con su revisión | 700 | 500 – 1.000 |
| 6 · Cohesión final | 8 lectores (~70 cada uno), crítico, aplicador, README, CHANGELOG y verificación global | 860 | 700 – 1.200 |
| Versión preliminar (`DEV:L451`) | Recorte de las guías 1 a 3 revisadas | 100 | 80 – 150 |
| Hilo de la presidencia | ~8 % de lo anterior: cartas, folios, verificación y medición | 1.450 | 1.000 – 2.100 |
| **Total de la 2.0** | | **≈ 19.600** | **≈ 13.700 – 26.600** |
| 2.1 · El temario con la revisión | Cuatro ítems con constructora, refutador y aplicador (~160 cada uno, tres con web), integración a `ART` 2.1 (~350), consistencia y jurado (~150) y su hilo (~80) | 1.220 | 1.000 – 1.600 |
| Lo que suman AJ-1, AJ-3, AJ-6, AJ-7, AJ-8 y AJ-9 en las etapas 0 a 3 | ~7 capítulos nuevos (~85 cada uno, escritura y revisión) y ~12 ejemplos A CONSTRUIR (~55 cada uno) | 1.260 | 900 – 1.700 |
| La guía 7 en las etapas 0 a 3 (SIN MEDIR) | Trazado y lámina (~155), ~7 capítulos (~85 cada uno) y ~6 ejemplos de práctica con la plantilla de UICascaron (~55 cada uno), con su hilo | 1.200 | 800 – 1.700 |
| **Total con la revisión** | | **≈ 23.300** | **≈ 16.400 – 31.600** |

La primera instancia más esta noche suman ~6.500: la construcción cuesta unas tres veces eso, y con la revisión, entre tres y cuatro veces.

**Cómputo** (SIN MEDIR): ~0,15 CPU-h por ejemplo y ~0,5 CPU-h por incremento, unas 25 a 35 CPU-h en total. Corre con turno de INFRA y en contenedor: `dotnet` con el SDK de `global.json`, PostgreSQL con PostGIS, Python y, quizá, un modelo local, cuyos recursos están SIN VERIFICAR. El orden es el de §6.3.

## 8. Riesgos y cómo se cubren

| Riesgo | Señal | Cómo se cubre |
| --- | --- | --- |
| **Frameworks que cambian rápido** | MAF publicó una versión estable por semana (N11 §8). La casa fija `Microsoft.Agents.AI` 1.26.0, `Microsoft.SemanticKernel` 1.81.0 y `Microsoft.Extensions.AI` 10.11.0; NuGet da 1.29.0, 1.83.0 y 11.0.1 (K-N11.2, K-N12.4). NUnit 5.0.0 y Mvc.Testing 11.0.0 son saltos de versión mayor (P-ENM-A.3) | Folio 012, decisión 3: se fija la versión de la casa en `Directory.Packages.props`, y la vigente entra sólo con una corrida que la verifique. Cada sección vuelve a verificar su versión y anota la fecha. Las de la guía 4 están fijadas en `ART` 2.0 (§5.4.1, T-N11.5.1 a T-N11.5.3 y «Versiones», 2026-12-08): BMAD, con el instalador `bmad-method` 7.2.1 y la etiqueta `v7.2.1`; Agent OS, la etiqueta `v3.0.0`; la CLI `skills` 1.9.1, la que fija `bmad-method`, con 1.10.1 como vigente. Siguen SIN VERIFICAR que `v7.2.1` sea la etiqueta del módulo `skills/method` y la versión del estándar Agent Skills |
| **El largo de la guía 1** | 31 unidades en la 2.0, más las que sume la 2.1 (§2 bis). La casa ya tiene guías de un documento de 544.232, 397.165 y 285.934 caracteres (ENM-C, D1) | El piloto mide un capítulo y decide si se parte en cuatro documentos, uno por capa |
| **Repos públicos** | `RG/` y el `.Documentacion` son públicos, medido con la API (§5.7) | Datos ILUSTRATIVOS; lo existente se cita y no se copia. G5 suma un barrido antes de publicar (secretos, acceso a infraestructura, datos de terceros, repos privados nombrados). `00-Temario/` revisa sus rutas. Quien pidió aceptó §9.4 (a): con el mismo barrido se versiona el `.Documentacion`, y el barrido cubre también este Plan, el prompt y `REV`, que nombran fuentes privadas |
| **Ejemplos que necesitan cómputo** | 25 a 35 CPU-h SIN MEDIR; PostGIS; Python; modelo local SIN VERIFICAR para el Agents SDK (K-N11.4); la familia de organizar necesita un agente de código con suscripción | Turno de INFRA y contenedor. Sin cómputo, el piloto es T-N7.3.3. Donde no hay modelo local, la sección dice qué clave pide. Los ejemplos con suscripción se estudian por su `SALIDA.md` (`DEV:L222`) |
| **El costo** | ≈ 23.300 ktok con la revisión, con un rango de 16.400 a 31.600 (≈ 19.600, de 13.700 a 26.600, sin ella; §7), fuera del plan de INFRA (`DEV:L490`) | OK por etapas (§9.1), recálculo después del piloto y pase por etapa |
| **ENM-A** | P-ENM-A.1: ¿QGIS vuelve ajeno el esquema del tramo? P-ENM-A.3: las versiones. P-ENM-A.4: ¿cabe la apertura de U-N1.9 en las 32 h de T3? | P-ENM-A.1, en el piloto con N2. P-ENM-A.3, en `Directory.Packages.props` con una corrida. P-ENM-A.4, se mide con PP-1. P-ENM-A.2 quedó resuelta con §9.5: EF Core se sostiene |
| **ENM-B** | V-ACA pide hacer el ciclo a mano antes de capturarlo en skills; sin la guía 3, el nivel de producto se lee pero no se practica | El orden de N11 lo fija el trazado de la guía 4. La salvedad de la guía 3 queda declarada en U-N8.0 |
| **ENM-C** | PA-1; nombres repetidos en Visual Studio y BMP en GitHub, SIN VERIFICAR; umbrales de G4, A CONSTRUIR; marcas PPS provisionales | PA-1 quedó resuelta con §9.7 (a): se enlaza. Lo SIN VERIFICAR se comprueba en la etapa 0. Los umbrales salen del piloto. Las marcas se fijan al armar RL-4 |
| **UICascaron** | El framework está en 0.x, su guía en borrador, y RelevamientoVial todavía no existe (consulta 40) | La guía 7 va última, con dependencia en la base de INFRA. Se cita por commit. Mientras tanto, la PoC mínima y la plantilla de la fase 537 |
| **Fuentes privadas** | Los conocimientos de diseño y de capa de IA, y PushDispatch, no son públicos (`IA.Knowledge.Base` da 404 sin sesión) | Se traslada el contenido con ejemplos propios, sin enlazarlos ni nombrar PushDispatch. El barrido de G5 lo controla |
| **Gemini, nivel gratuito** | Google puede usar lo que se le manda | Sólo datos inventados; las condiciones vigentes se verifican al escribir la guía 6 |
| **N11 y N12** | Los insumos de LangGraph, SIN VERIFICAR; el 90 % de la medición no se traslada (K-N12.5); E8 | Lo SIN VERIFICAR no entra como hecho. El umbral vial lo firma quien acepta antes de correr. E8 va a la sección «Preguntas abiertas para el piloto» de `ART` 2.0 (folio 012, decisión 2) |

**Actualización por la versión 2.1 del temario (2026-12-08).** El riesgo del largo de la guía 1 crece: con la 2.1 tiene 37 unidades y 123 temas, contra 31 y 92 en la 2.0 (§7, cuentas de la 2.1). Se cubre igual: el piloto mide un capítulo y decide si se parte (H-CS21.7).

## 9. Lo que decidió quien pidió en su revisión

El 2026-12-08 a las 14:40, quien pidió respondió a la nota: «me dejas unas propuestas, esta todas correctas». **Rige la opción recomendada en cada punto, de 9.1 a 9.11.** Después decidió 9.12 (15:12) y 9.13 (15:15). Dio el OK a las 15:35 («aprobado»), que con 9.1 es por etapas: primero la 2.1 y el trazado.

| # | Qué decide | Opciones | Recomendada (y aceptada) | Motivo |
| --- | --- | --- | --- | --- |
| 9.1 | El OK para empezar | (a) Por etapas: ahora la 0 (con la 2.1 antes, §6.1); la 1, al aprobar el trazado; de la 2 a la 6, con la medida del piloto. (b) Todo junto. (c) Ajustar antes | (a) | `EST` es provisional desde la etapa 2, y cada etapa se carga a INFRA antes de lanzarla (ENM-C, C-6) |
| 9.2 | Cómo se lanza el prompt (`DEV:L488`) | (a) Un workflow por etapa, con su carta y su pase, desde el expediente nuevo. (b) Una sola corrida, como el prompt inicial con ultracode | (a) | La etapa 0 termina en la aprobación de quien pidió y el piloto recalcula: una corrida única no se detiene en esas compuertas (`DEV:L288`) |
| 9.3 | El «Agents SDK» (PN-1) | (a) El de OpenAI, con el Claude Agent SDK al lado como mención. (b) Sólo el de OpenAI. (c) Sólo el de Claude. (d) El de OpenAI, con una variante de EJ-N11.11 en el Claude Agent SDK | (a) | El dictado deja en duda el fabricante (`DEV:L654`). El de OpenAI es el que circula con ese nombre, y el de Claude une las dos familias (N11 §9, propuesta 3). En la 2.0 el Claude Agent SDK no es un séptimo marco ni tiene ejemplo, variante ni fila en `Comparacion.md` (`ART` 2.0, T-N11.4.2): la variante entra sólo si quien pidió la elige (d). No frena |
| 9.4 | `RG/` y el `.Documentacion`: si siguen públicos y qué se versiona | `RG/`: (a) público, con el barrido de G5 antes de cada publicación; (b) privado durante la construcción, y público al cerrar; (c) privado. `.Documentacion`: (a) versionar `PROMPTs/DEVs/`, `Mis-Devoluciones/` y las bitácoras con el mismo barrido; (b) versionarlos tal como están; (c) no versionarlos o pasar el repo a privado | `RG/` (a); `.Documentacion` (a) | Los dos son públicos, medido (§5.7). Las guías son de consulta para la PPS y para otros grupos (`DEV:L81-L83`), usan datos inventados, y Lab-Documentos, que citan, ya es público. Lo del `.Documentacion` hoy no tiene seguimiento y trae rutas del workspace |
| 9.5 | Las seis decisiones de §2 | Confirmarlas o cambiar alguna | Confirmarlas | No tuvieron objeción (`DEV:L99`). EF Core se sostiene (P-ENM-A.2): Microsoft pone el `DbContext` en Infrastructure y `ARQ` mapea con EF Core |
| 9.6 | L-3 y L-4 | Responderlas, si las sabe | Si no, siguen como propuesta | Las responden el organismo y los tutores, y no frenan (`DEV:L478`) |
| 9.7 | `B-Tradicional/`: enlazar o copiar el código (PA-1) | (a) Enlazar las etiquetas de ID-1. (b) Copiarlo, como el árbol de `DEV:L386` | (a) | «Sin copias por incremento» (`DEV:L425`), y así no hay dos códigos de la línea B |
| 9.8 | Los tres Knowledge `AI-Layer` en borrador (N12 §8; PN-2) | (a) La guía 6 los cita como criterio, con su aviso, y el asistente vial se propone como segundo sistema si pasa su medición. (b) Decidirlo ahora | (a) | Pasan a firmes sólo aplicados sobre un segundo sistema (L17-L22 de cada uno), y esa aplicación todavía no existe |
| 9.9 | `Knowledge-Migraciones-SQL-Versionadas-Esqueletos` en la mesa de construcción | (a) Conservarlo, como contraste de EF Core (decisión 4). (b) Sacarlo del prompt | (a) | Es texto literal de quien pidió (`CT/Redaccion-Guias-Y-Ejemplos.md`, Solicitudes; pregunta 3 de `CT/OUTPUTs/Bitacoras/Integracion-2/Redactor-Prompt.informe.md` §4), y la decisión 4 lo usa como contraste (§2) |
| 9.10 | «mapa-medio.png» (PN-3) | (a) Leerlo como el mapa-simple. (b) Aportar el archivo | (a) | No existe en el workspace (`ENM-B` §1); el dictado de las 23:28 nombra el mapa-simple (`DEV:L616`, L624). No frena |
| 9.11 | Semantic Kernel (PN-4) | (a) MAF, con la forma de SK al lado en EJ-N11.12. (b) Un ejemplo propio de SK | (a) | MAF es el «sucesor directo de Semantic Kernel y de AutoGen» y la casa deja SK «sólo si ya está» (`ART` 2.0 §10, PN-4; N11 §9, propuesta 4). Si quien pidió quiere (b), se agrega en EJ-N11.12. No frena |
| 9.12 | La forma principal de la API en la guía 1 (AJ-8) | (a) Controladores, con Minimal APIs como contraste en un tema. (b) Minimal APIs, como recomienda Microsoft para proyectos nuevos | (a), **decidida** a las 15:12 («si me parece bien») | Es el estándar de la casa y la forma de sus ejemplos (EJ-N3.1). El contraste dice tal cual qué recomienda Microsoft (`MS-APIS`) |
| 9.13 | Un tercer proveedor en el ejemplo de cambio de adaptador de la guía 6 (AJ-10) | (a) Gemini, nivel gratuito. (b) Sólo Ollama local y Claude | (a), **decidida** a las 15:15 («si») | Gratis para practicar con un modelo en la nube. Por su endpoint compatible con OpenAI entra por el mismo adaptador. Sólo con datos inventados |

**Actualización por la versión 2.1 del temario (2026-12-08).** En 9.8 (a), «La guía 6 los cita como criterio, con su aviso» se lee con §5.7 de este mismo Plan, donde las fuentes privadas «no se enlazan ni se nombran en el material», y con el prompt, en la voz de quien pidió: «se leen y su contenido se traslada a las guías con ejemplos propios del caso» (`CT/Redaccion-Guias-Y-Ejemplos.md:L44`; `REV`, destino de AJ-7). La guía 6 traslada su criterio sin citarlos ni nombrarlos. La otra mitad rige como se aceptó: el asistente vial se propone como segundo sistema si pasa su medición, fuera de las guías, como insumo para quien mantiene esos conocimientos (`ART` §10, PN-2). Es una lectura de la mesa, que se le avisa a quien pidió (H-CS21.2).

## 10. Lo que no arranca antes del OK

Antes del OK no arranca nada de la construcción (`DEV:L471`; folio 011 §5, restricción 7):
- ni el trazado, ni las láminas, ni el piloto, ni las mesas de escritura;
- nada se escribe en `RG/`, ni siquiera la base técnica;
- no hay cómputo ni turnos;
- no se abre el expediente nuevo, y `Bitacoras-Redaccion/` sigue vacía.

**Lo que ya se hizo antes del OK:**
- la consistencia entre el temario 2.0, este plan y el prompt (WF4c);
- la revisión de quien pidió, el 8/12;
- esta versión 1.1 del plan;
- el borrador de la lámina del conjunto, pedido por quien pidió.

La 2.1 del temario va **después** del OK, como primer paso (§6.1). La estimación queda lista para que INFRA ubique la construcción.

**El OK llegó el 2026-12-08 a las 15:35:** «aprobado». La construcción quedó cargada como la tarea 189 de INFRA, con 33 fases (de la 1133 a la 1165) y sus dependencias (`CT/OUTPUTs/Bitacoras/Integracion-2/Fases-Construccion.md`). Cada fase se lanza cuando INFRA le pone fecha, con su carta y su [PASE].

## 11. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `DEV`, por línea | Decisiones de quien pidió y propuestas [MC] |
| `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/actuaciones/010-…` y `011-…`; despacho del folio 012 | Sin vencimiento, contrato de la 2.0, restricciones, voces y las cuatro decisiones de la presidencia |
| `ENM-C`, entero | Guías, forma, árbol, ejemplos, etapas, mesas, rutas, marca PPS, preguntas de consulta, PA-1 |
| `ENM-A` §1, §3, §4 y §9 | U-N1.9, T-N5.1.4, E2E, pruebas por línea, versiones, P-ENM-A.1 a P-ENM-A.4 |
| `ENM-B` §1 a §4 | U-N8.0, mapa en dos niveles, alcance de N8, guía 5 en dos partes |
| `N11` §1, §2, §4, §5, §7 a §9 | Dueños de la guía 4, marcos, ejemplos, K-N11.2 a K-N11.5 |
| `N12` §1, §4, §5, §7 a §9 | Dueños de la guía 6, ejemplos, K-N12.4 y K-N12.5, los Knowledge en borrador |
| `ART` 1.5, §3.3, §7, §8 y §10.1 | Compuertas, piloto, caso, PP-1 a PP-3 |
| `EST` | §7, entera |
| `DOC-SDD` = `LAB/Lab-Documentos/Lab-Documentos/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/Spec-Driven-Development.md`; `MPS` = `…/Lab-Documentos/Guides/IA/SDD-Guide/Metodologia-Prompting-SDD-Guide.md` | Los dos niveles en la casa (vía ENM-B) |
| `MEM` = https://code.claude.com/docs/en/memory; `CC-EXT` = https://code.claude.com/docs/en/features-overview (2026-12-08, vía ENM-B) | Quién escribe la memoria; cuándo una skill |
| `PRF` = `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`; `LD01` = `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Laminas/LEEME.md`; `AIX/` = `…/Dot-Net-Integration-AI-Layer-Guide/Examples/` | Profile, láminas, ejemplos compartidos (vía ENM-C y N12) |
| `LE@1f02f40` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/` en `origin/main` | EJ-N12.19 «Er» |
| API anónima de GitHub (presidencia, 2026-12-08 02:13, folio 013), `curl` a las dos páginas, `git log` de `RG/` y `git status` del `.Documentacion` (2026-12-08) | `RG/` y el `.Documentacion` públicos; `RG/` con un solo commit; lo de la mesa sin seguimiento |
| `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md` §0 | Clave de voces de F14 |
| `REV` = `CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md` | Los ajustes AJ-1 a AJ-10, con el texto literal de quien pidió |
| Consulta 40 (`infra.consulta`) y su respuesta de UICascaron; `UICascaron-Framework/UICascaron/UICascaron/` (Developer-Guide, MAUI-Framework-Developer-Guide, 00 a 08, 99, `Demo/`) y `UICascaron-Framework/.github/profile/README.md` | La guía 7: estado, fundamentos, RelevamientoVial y las dependencias 537 y 594 |
| `IA/IA.Knowledge.Base/Knowledges/`, cada uno como `Knowledge-<nombre>.md`: `Template-HTML-Sistema-De-Diseno-V2`, `Template-HTML-Panel-De-Control`, `Template-HTML-Panel-De-Control-Recorridos`, `Template-Blazor-Interactive-Server-SDD-Default`, `Template-Blazor-Interactive-Server-Sistema-De-Diseno-V2`, `Template-Blazor-Interactive-Server-Sistema-De-Diseno-V2-Componentes`, `Template-Blazor-Interactive-Server-Panel-De-Control`, `Bundle-JS`, `AI-Layer-Chat-Console-Interface`, `AI-Layer-Console-Assistant-Building`, `AI-Layer-Conversational-Design` (privados) | AJ-6 y AJ-7 |
| `MS-APIS` (vía N3) | Minimal APIs y controladores, para el contraste de AJ-8 |
