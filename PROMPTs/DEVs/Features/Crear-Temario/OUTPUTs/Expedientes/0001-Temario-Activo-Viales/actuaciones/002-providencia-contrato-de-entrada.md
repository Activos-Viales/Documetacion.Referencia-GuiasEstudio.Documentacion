| Fila | Valor |
| --- | --- |
| Tipo | providencia |
| Fecha | 2026-12-06 |
| Autor | presidencia de la mesa |
| Corrige | — |

# Providencia — contrato de entrada, enunciado y despacho verificado

Norma aplicada: `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md` versión 3.3
(IA.Knowledge.Base @ 4947314), §5.1. Secciones leídas por la presidencia: cabecera, §0, §2.1, §2.2, §2.3,
§3.1, §3.2, §3.3, §5.1, §5.2, §5.3; `Expediente` §1, §2 y §3.1 a §3.7.

## Índice

1. [Enunciado](#1-enunciado)
2. [Clase, objeto y objetivo](#2-clase-objeto-y-objetivo)
3. [Preguntas del caso](#3-preguntas-del-caso)
4. [Lectura P0–P3](#4-lectura-p0p3)
5. [Restricciones duras, decisiones cerradas y fuera de alcance](#5-restricciones-duras-decisiones-cerradas-y-fuera-de-alcance)
6. [Convenciones que rigen](#6-convenciones-que-rigen)
7. [Medios, expediente, quién aplica y presupuesto](#7-medios-expediente-quién-aplica-y-presupuesto)
8. [Despacho verificado](#8-despacho-verificado)
9. [Plan de la mesa por núcleos](#9-plan-de-la-mesa-por-núcleos)

## 1. Enunciado

Cada frase es del tool-prompt (evidencia 001). La cita entre corchetes indica su sección en el archivo.

| # | Frase de quien pidió (literal o acotada con «…») | Función | Sujeto | Origen |
| --- | --- | --- | --- | --- |
| F1 | «construir un temario que sirva para estructurar guías de estudio y ejemplos de referencia conceptual de tecnologias para el desarrollo de un proyecto de activos viales» [Contexto] | **incógnita** principal | El temario | Pedido |
| F2 | «debe estar enfocado a desarrolladores que recien comienzan» [Contexto] | **requisito** (audiencia) | Todo el temario | Pedido |
| F3 | El proyecto se define por los `ia-db/README.md` de SigmaVial (relevamiento de un sistema de referencia) y del Plan de Trabajo [Contexto] | **dato** | Dominio y alcance | Pedido; lo que dicen se verifica en el relevamiento |
| F4 | Bagaje documental: `ia-db/README.md` de Lab-Documentos y de Lab-E2E.WebBlazor [Contexto] | **dato** | Ejemplos existentes | Pedido |
| F5 | «Los puntos importantes se deben estructurar en tres focos principales»: (A) «Arquitecturas de dependencias clean en .NET del estandar de microsoft»; (B) «Desarrollo de software tradicional con metologias traccionales» (`INPUTs/Temario-Desarrollo-Software.md`) «aplciadas en desarrollo del estandar de arquitectura .NET»; (C) «Desarrollo de software asistidos por IA, usando Spec-Driven Development (SDD)» (agentfactory.panaversity.org) «y desarrollo del estandar de arquitectura .NET bajo esta metologias» [Contexto] | **requisito** (estructura) | Organización del temario | Pedido |
| F6 | «A partir de estos tres puntos se desgajan el testingcon sus variantes y creterios de desarrollo, diseño ui y flujo de usuario, etc. Herrameintas de mapas como sistemas gis, etc.» [Contexto] | **requisito** para lo nombrado (testing, diseño UI, flujo de usuario, mapas/GIS); **deseable** para el «etc.» | Temas derivados | Pedido |
| F7 | «metologia integrativa basada en la conceptualización basada en preguntas y respuesta explciativas, estas pregutnas deben servir para identificar el concepto. El mejor ejemplos esta dado en el tema de metodlogias agiles con: `mapa-simple.bmp`» [Contexto] | **requisito** (método didáctico); el mapa es el **caso que funciona** | Forma de cada tema | Pedido |
| F8 | `Lab-Ideas.Iniciales/.../ia-db/README.md`: ideas para ejemplos; «`Relevamiento-Tramos-Viales-V1` que se piensa usar como referencia para construir ejemplos puntuales y de integración demostrativa» [Contexto] | **dato** y **requisito** (fuente temática de los ejemplos) | Ejemplos y caso de estudio | Pedido |
| F9 | «Iniciar un debate tal que permita elaborar una un temario con las tecnologías … y describir los contenidos de cada uno de estos temas, ejemplos que son los que se deben acompañar» [Objetivos] | **incógnita** | Temario, contenidos y ejemplos | Pedido |
| F10 | «ir desarrollando el temario con su plan de temas por unidad o grupos, las metologias a utilizar y los ejemplos a utilizar de tal forma que sirva de base en una segunda instancia construir el material bibliografico con sus ejemplos y pruebasd de concepto de itnegración» [Solicitudes] | **requisito**; la «segunda instancia» es **exclusión** de esta corrida | Plan del temario | Pedido |
| F11 | «El documento de salida debe ser `…/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`» [Solicitudes] | **requisito** | Entregable | Pedido |
| F12 | Temarios de referencia en `INPUTs/` (siete archivos nombrados) [Solicitudes] | **dato** | Inventario de temas | Pedido |
| F13 | «Crea una mesa de expertos basado en los conocimientos» Mesa-De-Expertos-A-Pedido y Migraciones-SQL-Versionadas-Esqueletos, «revisar lo detallado en la sección de contexto, trabajar en el temario, y proponer en base al Temario elaborado un caso de estudio» [Solicitudes] | **requisito** | Forma de trabajo y caso de estudio | Pedido |
| F14 | Composición: «referentes en .NET, Metodologias agiles, especialistas en conteneidos académicos, devops, QAs, Diseñadores web, especialistas en experiencia de usuario y flujo de usuario, Editores de material bibliografico y editores de libros, revisores, coordinadores y productores» [Solicitudes] | **requisito** (composición del panel) | Panel | Pedido |
| F15 | «La mesa debería abrir los expedientes si se requiere tal seguimiento» [Solicitudes] | **requisito** condicional | Registro | Pedido; la condición de `Expediente` §1 se cumple (ver §8, D9) |
| F16 | «Los documentos los podes ir organizando por el temario como un documento, y luego los diferentes documetnos por tema especifico» [Solicitudes] | **deseable** (organización de salida) | Entregables | Pedido |
| F17 | Documentos con secciones jerárquicas, definiciones, explicaciones, ejemplos, mermaid cuando haga falta; autocontenidos, no delta; con índices [Reglas] | **requisito** | Toda pieza escrita | Pedido |
| F18 | Descomposición por núcleos conceptuales, un markdown por núcleo, documento de cohesión global, fase de integración, bitácoras retomables [Reglas] | **requisito** | Método de trabajo | Pedido |
| F19 | «No inventar información.» «Toda afirmación debe estar respaldada por evidencia verificable.» [Reglas] | **restricción dura** | Toda afirmación | Pedido |
| F20 | Aplicar el Profile `Study-Guide-Documentation.md` [Framework] | **requisito** (forma) | Toda pieza | Pedido |

**Frases con dos lecturas** (se toma la que menos agrega, declarada):

| Frase | Lectura 1 | Lectura 2 | Se toma |
| --- | --- | --- | --- |
| Ruta de bitácoras `/GROUPs/Activo-Viales/Guias-Y-Ejemplos/Guias-Y-Ejemplos.Documentacion/PROMPTs/Crear-Temario-Guias-Ejemplos/OUTPUTs/Bitacoras` (no existe, D7) | Crear ese árbol y ese repositorio | Usar `OUTPUTs/Bitacoras/` de la carpeta de este prompt, que existe vacía (la creó el PO el 6/12 a las 09:22) | **2**: no suma repositorio ni carpeta nueva |
| Ruta del Profile `/IA/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md` (no existe, D8) | Buscar o crear otro | El mismo archivo en `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/` | **2**: es el único con ese nombre |
| «metologias traccionales» (F5-B) | Sólo métodos secuenciales (cascada) | Las disciplinas y marcos de `Temario-Desarrollo-Software.md`, el documento que la misma frase cita | **2**: es la que ancla en el documento citado; el refutador la ataca si el documento no la sostiene |
| «del estandar de microsoft» (F5-A) | Una norma formal | La guía de arquitectura publicada por Microsoft (Clean Architecture en su documentación de ASP.NET Core) | **2**, con la fuente citada por el relevamiento; si no se encuentra, la comisión lo declara |
| «Debe ser autocontenida y no delta» | El temario sólo | Cada documento escrito | **2**: la regla dice «Los documentos» |

**Agregados** que esta providencia hace y marca como propios: ninguno al objetivo. Las rutas de trabajo
internas (`Bitacoras/Relevamiento/`, `Bitacoras/Nucleos/`, `ARTIFACTs/Temas/`) son organización de la salida
que F16 y F18 permiten; no se despachan como condición.

## 2. Clase, objeto y objetivo

**CLASE DE OBJETO:** diseño de una norma o decisión. El temario decide qué se enseña, en qué orden y con qué
método. **Clase descartada:** corpus documental existente. Las fuentes son insumo y no se auditan.

**OBJETO:** el tool-prompt (evidencia 001) y sus fuentes, en las bases de §8 (D1–D6).

**OBJETIVO:** Producir el temario de guías de estudio para desarrolladores noveles [F2] del proyecto de activos
viales [F1, F3]:
- estructurado en los tres focos [F5], de los que se desgajan testing, diseño UI, flujo de usuario y mapas/GIS [F6];
- con plan de temas por unidad o grupo, contenidos, metodologías y ejemplos de cada tema [F9, F10];
- apoyado en la base documental existente [F4, F12] y en la idea Relevamiento-Tramos-Viales-V1 [F8];
- con el método de preguntas y respuestas del mapa-simple como forma de cada tema [F7];
- con un caso de estudio propuesto sobre el temario [F13];
- entregado en `ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` [F11], con documentos por tema [F16];
- trabajado por núcleos con cohesión, integración y bitácoras [F18];
- sin afirmaciones sin evidencia [F19] y con la forma del Profile Study-Guide [F17, F20];
- dejando la base de la segunda instancia sin ejecutarla [F10].

## 3. Preguntas del caso

El dictamen final responde cada una por separado.

- **Q1.** ¿Qué unidades o grupos componen el temario, en qué orden y con qué dependencias, organizados por los tres focos y sus derivados?
- **Q2.** ¿Qué contenidos describe cada tema, al nivel de un desarrollador novel?
- **Q3.** ¿Qué metodologías se usan?
  - de desarrollo: tradicional y SDD sobre la misma arquitectura .NET;
  - didáctica: preguntas y respuestas;
  - de producción y evaluación del material.
- **Q4.** ¿Qué ejemplos acompañan cada tema? Los existentes van con su ruta en la base documental; los que faltan, marcados «a construir».
- **Q5.** ¿Qué preguntas guía identifican cada concepto, a la manera del mapa-simple?
- **Q6.** ¿Qué caso de estudio se propone sobre el temario, y cómo se descompone en ejemplos puntuales y en una integración demostrativa?
- **Q7.** ¿Qué queda para la segunda instancia (material bibliográfico, ejemplos y pruebas de concepto de integración) y con qué plan de producción y evaluación?

## 4. Lectura P0–P3

| Nivel | Para este caso |
| --- | --- |
| P0 | Viola una restricción dura: una afirmación inventada o sin evidencia, la estructura en tres focos rota, o una salida en un archivo del PO. También lo que hace imposible el objetivo |
| P1 | Haría salir la segunda instancia con retrabajo, o con lecturas divergentes entre autores: un tema sin contenido delimitado, un ejemplo sin ruta o mal asignado, un orden que rompe una dependencia, un nivel inadecuado para noveles, o un tema que el proyecto necesita y falta |
| P2 | Pérdida acotada: un hueco menor, una redundancia entre núcleos, una pregunta guía débil |
| P3 | Claridad y redacción |

## 5. Restricciones duras, decisiones cerradas y fuera de alcance

**RESTRICCIONES DURAS** (E4 desde este folio):
1. No inventar. Cada afirmación lleva un ancla verificable: ruta desde la raíz del workspace y línea, o una URL con su fecha de consulta. Lo que no se verificó se marca «SIN VERIFICAR».
2. Los archivos del PO no se tocan: el tool-prompt e `INPUTs/`. Las salidas van a `ARTIFACTs/` y `OUTPUTs/`.
3. Las fuentes (Lab-*, SigmaVial, Plan de Trabajo, IA.Knowledge.Base) no se modifican.
4. Sin cómputo: ni builds, ni docker, ni ejecución de ejemplos (condición del pase de INFRA, tarea 181).

**DECISIONES CERRADAS:**
- las rutas de salida de §1;
- el Profile `Study-Guide-Documentation`, con su RuleSet;
- las convenciones de §6.

**FUERA DE ALCANCE:**
- redactar el material bibliográfico, escribir el código de los ejemplos y armar las pruebas de concepto (segunda instancia, F10);
- evaluar la calidad de las fuentes más allá de su uso como insumo.

## 6. Convenciones que rigen

Barrido: `grep '^| \[' IA/IA.Knowledge.Base/Knowledges/Index-Knowledge.md | cut -d'|' -f4,12`. Da 68 filas, todas
«Vigente», en IA.Knowledge.Base @ 4947314.

**De procedimiento:**
- `Mesa-De-Expertos-A-Pedido` 3.3, nombrada por el PO;
- `Expediente`;
- `Escalas-De-Juicio`;
- `Cadena-De-Consecuencias`, antes de recomendar;
- `Excepcion-A-Un-Conocimiento`, si una comisión propone no seguir una convención.

**De contenido**, porque su Tema toca lo que el temario enseña:
- `Migraciones-SQL-Versionadas-Esqueletos` 2.1, nombrada por el PO, y `Migraciones-SQL-Versionadas`;
- `Clean-Architecture-DataManager`, `DataTier-DataBase-Layer` y `DataTier-DataBase-Layer-Acceso-NET`;
- `Versionado-Esquema-Base-De-Datos-EF-Layer` y `Versionado-Paquetes-NuGet`;
- `Template-Blazor-Interactive-Server-*` (4) y `Media-File-Service-*` (5): carga de fotos de un relevamiento;
- `Release-Y-Despliegue-Versionado`, `Parametros-De-Sistema` y `Juicio-De-Interfaces-En-Navegador-Real`;
- `Redaccion-Idea-Inicial`, `Deduccion-De-Reglas-De-Negocio` y `DocsAsCode-Designing-Specification`.

Su lectura es por sección, cuando una comisión la necesita.

**Descartes:**
- `AI-Layer-*` (8): tratan de cómo construir asistentes de IA dentro de un producto, no de cómo desarrollar con IA. El foco C usa SDD como método. Si el temario incluye integrar IA en la app, la comisión lo vuelve a convocar.
- Las de gestión de la casa: turnos, red móvil, WhatsApp, memoria de Claude, valoración de recursos, entorno del agente, conformación de PR y alta de repositorios. No tocan el objeto.

## 7. Medios, expediente, quién aplica y presupuesto

| Campo | Valor |
| --- | --- |
| MEDIOS | Lectura de archivos con ancla (ruta y línea); `git` para las bases; WebFetch y WebSearch para las fuentes externas (SDD de agentfactory, Microsoft Learn, Scrum Guide); el mapa-simple, por sus teselas PNG (evidencia 002). **Sin observar:** la ejecución de los ejemplos, porque no hay cómputo |
| EXPEDIENTE | `OUTPUTs/Expedientes/0001-Temario-Activo-Viales/`. La carpeta padre de los expedientes (`P`) es `OUTPUTs/Expedientes/`, declarada aquí (`Expediente` §3.1) |
| REGISTRO DE TRABAJO | `OUTPUTs/Bitacoras/` (F18, lectura 2). Es el registro del adoptante: los informes viven ahí y este expediente los cita por ruta (y por `ruta@commit` cuando se versionen) en folios `constancia`, sin copiarlos (`Expediente` §3.3) |
| QUIÉN APLICA | Quien convoca (la sesión workspace-dev-9d), por medio de roles «aplicador» que no integran el panel que construyó ni el que refutó |
| PRESUPUESTO | Una ronda por núcleo (constructora, refutador y aplicador) y una ronda de integración. Hasta 12 hallazgos por refutador. Fases de INFRA: 1027 (relevamiento), 1028 y 1030 (núcleos) y 1029 (integración) |

## 8. Despacho verificado

| # | Dato | Comando | Salida |
| --- | --- | --- | --- |
| D1 | Base del repositorio del caso | `git -C GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion rev-parse --short HEAD` | `5610891` (la carpeta `PROMPTs/DEVs/` sin versionar: `??`) |
| D2 | SigmaVial | `git -C …/Documentacion-Relevamiento.SigmaVial.Documentacion rev-parse --short HEAD`; `wc -l ia-db/README.md` | `dfed9fb`, limpio; 113 líneas |
| D3 | Plan de Trabajo | ídem en `Documentacion.Institucional-PlanDeTrabajo.Documentacion` | `25bfaac`, 4 cambios sin versionar; README 108 líneas |
| D4 | Lab-Documentos | ídem en `LAB/Lab-Documentos/Lab-Documentos.Documentacion` | `0143ab2`, limpio; README 120 líneas |
| D5 | Lab-E2E.WebBlazor | ídem en `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion` | `c63b571`, 30 cambios sin versionar; README 169 líneas |
| D6 | Lab-Ideas.Iniciales | ídem en `.Documentacion` y en el principal | `2aae690` (2 cambios) y `96b74a8` (limpio); README 141 líneas |
| D7 | Ruta de bitácoras del pedido | `ls GROUPs/Activo-Viales/` | No existe `Guias-Y-Ejemplos/`. Existe `…/Crear-Temario/OUTPUTs/Bitacoras/`, vacía |
| D8 | Profile del pedido | `find IA -iname '*Study-Guide*'` | `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md` y `…/RuleSets/RuleSet-Study-Guide.md` |
| D9 | Condición de expediente | `Expediente` §1 | Rama 1: el caso atraviesa más de una corrida (fases 1027 a 1030 y la segunda instancia de F10) y más de un repositorio (GROUPs y LAB). Rama 2: entra material externo que funda decisiones (la imagen del PO y las fuentes web) |
| D10 | Conocimientos nombrados | `grep -m1 '^\*\*Versión'` | Mesa-De-Expertos-A-Pedido 3.3; Migraciones-SQL-Versionadas-Esqueletos 2.1 |
| D11 | Mapa-simple | `file INPUTs/mapa-simple.bmp` | BMP 2732×3068, 24 bits; idéntico (`cmp`) al de `Crear-Temario-Guias-Ejemplos/INPUTs/` |
| D12 | Temario-Integral-Temas.md | `cat` | Nombra `Web-API-Authentificacion.md`, `Manejo-Mapas.md`, `Stack-Dot-NET.md` y `SDD-En-Dot.ENT.md`, que no existen con esos nombres: los archivos llevan el prefijo `Temario-`. Va al relevamiento de temarios como dato |

## 9. Plan de la mesa por núcleos

| Fase | Workflow | Roles | Salida |
| --- | --- | --- | --- |
| 1027 | WF1, base mecánica y segmentación | 6 relevadores a ciegas y el segmentador | `Bitacoras/Relevamiento/R1–R6`; `Bitacoras/00-Nucleos-Y-Cohesion.md` (propuesta de núcleos, borrador de cohesión y marco de referencia) |
| 1028 y 1030 | WF2a y WF2b, mesa por núcleo | Comisión constructora con las voces de F14 que el núcleo pide, refutador y aplicador | `Bitacoras/Nucleos/NN-*.md` y sus informes |
| 1029 | WF3, integración | Cohesión, caso de estudio, redactor del artefacto, crítico de completitud y refutador final; jurado del veredicto | `ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, `ARTIFACTs/Temas/`, cohesión global y resolución |

**Sobre el panel:** la composición la fija quien pidió (F14), así que no se somete a voto. Cada núcleo convoca
las voces de F14 cuyo dominio toca y declara las que descarta, con su motivo. Ver `Mesa-De-Expertos-A-Pedido`
§3.1: la composición no se eleva.

Sigue: despachar la base mecánica (WF1, fase 1027) · presidencia · Despachos abiertos: R1 a R6 y el segmentador, cuyas cartas están en `evidencia/003` a `evidencia/009` · Insumos: los de §8 · Si la corrida se corta, se invalida sólo lo que no llegó a `Bitacoras/Relevamiento/` · Escaladas abiertas: ninguna
