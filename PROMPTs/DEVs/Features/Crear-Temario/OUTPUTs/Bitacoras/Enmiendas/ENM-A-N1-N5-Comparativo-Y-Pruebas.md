| Campo | Valor |
| --- | --- |
| Tipo | enmienda (comisión constructora) |
| Fecha | 2026-12-08 |
| Ítem | ENM-A |
| Autor | comisión constructora ENM-A (carta `EXP/evidencia/026`) |
| Corrige | `ART` 1.5: §4.3, §5.1.1 (N1), §5.4.2 (N5) y §6; núcleos N1 y N5 (versión 1.1) |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | rigen por la carta 026, regla 14; escala de anclas de `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3 (E1 a E4 y C) |
| Insumos leídos | folio 011 entero; `DEV` entero; folio 002 §3–§6; N10 §4–§5; `ART` §0, §2, §4.1–§4.3, §5.1.1, §5.4.2, §6; N1 §3–§5; N5 §1–§5, §8; R6 §3; las secciones de §7 |

**Siglas** (además de las de `ART` §0 y de la carta 026). Raíz: `/vm_ext/workspaces/workspace-dev`.
- `MS` = https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures, abierta el 2026-12-08 (la página declara `updated_at: 2026-12-04`).
- `KB-CADM`, `KB-DTN`, `KB-DT` = `IA/IA.Knowledge.Base/Knowledges/Knowledge-Clean-Architecture-DataManager.md`, `…/Knowledge-DataTier-DataBase-Layer-Acceso-NET.md` y `…/Knowledge-DataTier-DataBase-Layer.md`.
- `PAN` = `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/Panorama-De-Pruebas-Automatizadas.md`.
- `E2G/` = `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/` (copia **vigente**); `E2G-VIEJA/` = `LD/Guides/Testing/E2E-Guide/` (copia vieja).
- `LE-IDX07` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/indexes/07_Documentacion-Y-Guias.md`.
- `N1`, `N5` = los núcleos 1.1 en `CT/OUTPUTs/Bitacoras/Nucleos/`.

# ENM-A — Enmienda de N1 y N5: Clean frente a vista/servicio/DAL, la E2E y las pruebas por línea

## Índice

0. [Cabecera, título e índice](#enm-a--enmienda-de-n1-y-n5-clean-frente-a-vistaserviciodal-la-e2e-y-las-pruebas-por-línea)
1. [Alcance](#1-alcance)
2. [Voces y desacuerdos](#2-voces-y-desacuerdos)
3. [Lo que cambia](#3-lo-que-cambia)
4. [Propuestas [MC] evaluadas](#4-propuestas-mc-evaluadas)
5. [Lo que no cambia y por qué](#5-lo-que-no-cambia-y-por-qué)
6. [Efecto sobre los documentos de detalle](#6-efecto-sobre-los-documentos-de-detalle)
7. [Fuentes](#7-fuentes)
8. [Lo que revisé y está bien](#8-lo-que-revisé-y-está-bien)
9. [Preguntas abiertas](#9-preguntas-abiertas)
10. [Control de cambios](#10-control-de-cambios)

## 1. Alcance

**Lo que decide quien pidió** (E4 por el folio 011 §1: «El texto de quien pidió es decisión»):

| # | Decisión | Ancla | Dónde se aplica |
| --- | --- | --- | --- |
| D1 | Un comparativo de Clean con el modelo vista/servicio/DAL, «con sus modelos de persistencia, para recalcar las problematicas y como estructurar el codigo en la arquitectura clean» | `DEV:L125`; dictado literal `DEV:L567` | §3.1, cambios A1 a A3 |
| D2 | Cómo se identifica la capa de aplicación y cómo se identifican las clases | `DEV:L125`; `DEV:L567` | §3.1, A1 (T-N1.9.3 y T-N1.9.4) |
| D3 | La consulta puntual «¿Cómo diseño la capa de aplicación? ¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» | `DEV:L83`; literal `DEV:L648` | §3.1, A1 (T-N1.9.4) y A4 |
| D4 | La guía 2: pruebas unitarias, de integración y E2E, «con el mismo estilo de relato» que Lab-E2E | `DEV:L152`; literal `DEV:L581` | §3.2, B1 a B6 |
| D5 | Cada guía completa; «esencial», «complementario» y «opcional» son marcas de la ruta de la PPS | `DEV:L81-L83`; carta 026, regla 7 | En toda unidad tocada («Marca PPS») |

**Propuestas [MC] que evalúo** (§4): `DEV:L127-L134`, L168, L317, L88, L228–L244 (seis propuestas), L248 y L431.

**Fuera de este ítem.** Árbol, láminas, frontmatter, `Ejemplos.sln` y «Preguntas-De-Consulta» son de ENM-C; la parte 2 de la guía 5 y la unidad puente, de ENM-B. Aquí va sólo lo que aportan N1 y N5.

## 2. Voces y desacuerdos

| Voz | Aporta | Objeción que deja |
| --- | --- | --- |
| V-NET (.NET) | El esquema clásico según Microsoft (`MS`, «Traditional "N-Layer" architecture applications»); la tabla de objetos y preguntas de `ARQ` §7.1; los modelos de persistencia en las dos variantes de la casa (`ARQ` §7.2 g; `KB-CADM` §4) | Que el comparativo no caricaturice el esquema clásico: `ARQ` lo declara legítimo en el escenario E-A (`ARQ:L531`, `L2352`) |
| V-QA | «La prueba depende de la capa» (`PAN` §4.2, §4.3); la serie E2E vigente; la integración contra PostGIS como hueco a construir | Que la E2E vuelva a quedar recortada en la guía por ser opcional en el Plan |
| V-ACA (contenidos académicos) | Dónde va cada tema para que tenga un solo dueño (`DEV:L279`); orden de apertura y de cierre | Abrir la guía 1 con un esquema que el novato tampoco conoce (`DEV:L117`) |
| V-NOV (lector novato) | Marca dónde se pierde | No decide contenido |

**Desacuerdos y su resolución.**
1. **Dónde abre el comparativo.** V-ACA: el novato tampoco conoce el esquema en capas (`DEV:L117`). V-NET: es lo primero que ve, porque una plantilla nueva de ASP.NET Core «starts out as a simple "all-in-one" monolith», con carpetas «Models, Views, and Controllers, as well as additional folders for Data and Services» (`MS`) [E2]. **Resolución:** U-N1.9 se parte, como U-N1.7 (`ART:L432`): la apertura (T-N1.9.1, T-N1.9.2) abre la guía con un código ya escrito, EJ-N1.17, que el novato lee y anota sin escribirlo; la escritura y la reescritura van al cierre (T-N1.9.3, T-N1.9.4), después de U-N1.5.
2. **Nivel de la E2E.** El N5 la dejó opcional porque el Plan no la nombra (`N5:L77`). **Resolución:** por D5 es marca PPS, y la unidad se completa en la guía (B2).
3. **Qué modelo de persistencia se enseña.** Microsoft pone en el Core las «Entities (business model classes that are persisted)» (`MS`); `ARQ` mapea la Entity desde Infrastructure y deja el modelo aparte sólo para una base heredada, E-C (`ARQ:L2238-L2240`); la variante DataManager separa siempre `<Tabla>Model` (`KB-CADM:L180`), pero es para SQL Server sin ORM, y el Plan fija PostgreSQL (`PC:L233`). **Resolución:** se enseña `ARQ` §7.2 g, coherente con EF Core en los ejemplos; DataManager, como contraste. EF Core es una decisión **avisada y abierta**: no tuvo objeción (`DEV:L99`, [MC]), pero quien pidió escribió «Tampoco deberían tener vencimiento» (`DEV:L95`) y [MC] agrega «Quedan abiertas» (`DEV:L97`); la ve en la revisión de la mañana (`DEV:L99`). Va a P-ENM-A.2 (§9). Si el esquema compartido con QGIS (`ART:L451`) vuelve el caso E-C es conjetura [C]: P-ENM-A.1, atada a esa misma revisión.
4. **Dueño del CI.** **Resolución:** la guía 2 es dueña de qué suites corren (U-N5.8); el pipeline sigue en N6 (`ART:L723`). Ver M10.

**Marcas de V-NOV y qué se hizo con cada una.**

| # | Dónde se pierde | Qué se hizo |
| --- | --- | --- |
| NOV-1 | «DAL», «BLL» y «capa» sin definir en la apertura | T-N1.9.1 define cada sigla en su primer uso; «capa» es separación lógica («Layers represent logical separation», `MS`) |
| NOV-2 | «Transaction Script» y «puerto» en la apertura | Fowler va al cierre (T-N1.9.4); «puerto», recién después de U-N1.3 |
| NOV-3 | «Capa de aplicación» antes de definirla | T-N1.9.4 abre con la respuesta en una frase y remite a T-N1.5.1 |
| NOV-4 | «SUT», «doble», «categoría» en la guía 2 | Se definen en T-N5.1.4 y en U-N5.8; «SUT» se escribe «sistema bajo prueba» |
| NOV-5 | Dos copias de la guía E2E: ¿cuál leo? | Sólo se cita `E2G/` (B4) |
| NOV-6 | «Reconocer las problemáticas» no es observable | El objetivo de U-N1.9 pide señalar la línea que obliga a levantar la base |
| NOV-7 | «ORM», «DTO», «Entity», «doble» y «probar la regla» en la apertura | «ORM» y «página» se definen en una frase al primer uso y remiten a su dueño (U-N2.1, `ART:L481`; U-N4.1, `ART:L646`). «Entity» (U-N1.4) y «DTO» (N3) se postergan al cierre. «Doble» y cómo se prueba cada capa salen de la apertura: son de T-N5.1.4. La apertura dice «comprobar la regla» |

## 3. Lo que cambia

```mermaid
flowchart LR
  A1["U-N1.9 apertura<br/>esquema clásico y sus problemas"] --> N12["U-N1.1 … U-N1.5"]
  N12 --> A1c["U-N1.9 cierre<br/>preguntas que ubican cada clase;<br/>del backlog a las clases"]
  A1 -.->|«probar exige base»| B1["T-N5.1.4<br/>la prueba depende de la capa"]
  A1c --> B1
  B1 --> U["unitaria (U-N5.2)"] & IP["integración en proceso (U-N5.3)"] & IB["PostGIS real (U-N5.4)"] & E["E2E completa (U-N5.5)"]
  U & IP & IB & E --> CI["suites en CI (U-N5.8)"]
  B1 --> L3["capítulo de pruebas de la guía 3"] & L5["parte 2 de la guía 5"]
```

### 3.1 Guía 1 (N1)

**Lo que dice hoy `ART`.** El N1 no tiene el comparativo: `grep -c` de «DAL» y de «MVC» da 0 en `ART` y 0 en `N1` [E1, 2026-12-08]. El esquema en capas sólo es el «qué no es» de T-N1.2.3, opcional (`ART:L444`; `N1:L169`). La pregunta n.º 7 existe (`N1:L97`). La consulta de `DEV:L83` no tiene recorrido.

#### A1. Unidad nueva U-N1.9 (forma de N10 §5.1 y §5.2)

`grep -c` de `U-N1.9`, `T-N1.9` y `EJ-N1.17` a `EJ-N1.19` en `ART` da 0 [E1]. El número no indica el lugar (desacuerdo 1).

| Campo | Valor |
| --- | --- |
| Id y título | U-N1.9 Del esquema vista, servicio y DAL a Clean: problemas, preguntas y clases |
| Foco y escenarios | A, con B y C · E1, E2 · C1, C2 |
| Objetivo | Apertura: leer el alta de un tramo ya escrita en el esquema clásico (EJ-N1.17) y anotar en ese código qué línea obliga a levantar la base para comprobar la regla y qué cambio de la tabla llega a la pantalla. Cierre: escribir el alta en los dos esquemas, diciendo en qué capa de Clean va cada clase y qué pregunta la ubicó |
| Prerrequisitos | Apertura (T-N1.9.1, T-N1.9.2): U-N1.0. Cierre (T-N1.9.3, T-N1.9.4): la apertura, U-N1.4 y U-N1.5. De la guía 3 sólo se remite, en una línea, a U-N7.4 (de la historia a la tarea técnica, `ART:L566`; `DEV:L402`); el recorrido que cruza las guías es la entrada de consulta A4 |
| Marca PPS | Apertura: esencial, por N10 §5.4: «Un fundamento que el Plan exige nunca va como opcional: si sin él no se puede hacer lo esencial, es esencial» (`CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md:L213`); es la base material del cierre. Cierre: esencial, porque el Plan pide «reglas de negocio escritas una vez en el centro, probadas sin base ni pantalla» (`PC:L230`) y la definición de terminado, «regla en la capa de aplicación con pruebas unitarias» (`PA:L239`, punto 2) [E1: `sed -n`, 2026-12-08] |
| Evaluación | DoD punto 2. Prueba de identificación: dada una clase del esquema clásico (por ejemplo, `TramoService.Guardar` de EJ-N1.17, nombre ILUSTRATIVO, que recibe la clase de la tabla), el novel dice a qué pieza de Clean pasa y con qué pregunta la ubicó |

| Tema | Contenidos: qué es · qué problema resuelve · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N1.9.1 El esquema conocido y su modelo de persistencia | **Qué es:** tres capas, UI, BLL (*Business Logic Layer*, la lógica) y DAL (*Data Access Layer*, el acceso a datos): «users make requests through the UI layer, which interacts only with the BLL. The BLL, in turn, can call the DAL» (`MS`, «Traditional "N-Layer"…»). En .NET: página → servicio → acceso a datos, con «clases planas en `Models/`, un servicio por concepto y DTOs para lo que viaja» (`ARQ:L2272`, §7.4). La plantilla de un solo proyecto reparte lo mismo en carpetas, «Models, Views, and Controllers, as well as additional folders for Data and Services», y la lógica «should reside in services and classes within the Models folder» (`MS`, «All-in-one applications»); N-Layer separa esas carpetas en proyectos, uno por capa (`MS`, mismo apartado y «Traditional "N-Layer"…»). **Modelos de persistencia:** la clase de `Models/` que mapea el ORM, el programa que traduce clases a tablas (dueño: U-N2.1, `ART:L481`) (`ARQ:L2278`), o el modelo por tabla de una capa a mano, «Una propiedad por columna, mismo nombre SQL», con el gestor concreto inyectado en el servicio (`KB-DTN` §2.2, `KB-DTN:L176`). **Qué no es:** un error en sí; con una aplicación y pocas reglas «es una arquitectura legítima» (`ARQ:L531`) | ¿Quién depende de quién cuando la página guarda un tramo? | esencial (N10 §5.4; base del cierre) |
| T-N1.9.2 Las cuatro problemáticas | **P1, la lógica depende de la base:** la BLL «is dependent on data access implementation details (and often on the existence of a database)» (`MS`, «Traditional "N-Layer"…»). **P2, comprobar la regla exige base:** «Testing business logic in such an architecture is often difficult, requiring a test database» (`MS`, ídem); qué prueba lleva cada capa es de T-N5.1.4 (guía 2). **P3, la tabla llega a la pantalla:** «cualquier campo nuevo de la tabla llega al cliente sin que nadie lo haya decidido» (`ARQ:L2346`); el antipatrón de usar el modelo de persistencia como contrato de la API (`KB-CADM:L249`). **P4, la regla repartida:** en la plantilla de un solo proyecto, «Business logic is scattered between the Models and Services folders» (`MS`, «All-in-one applications»): es el mismo esquema antes de partirse en proyectos (T-N1.9.1); en la vista, «Solo se alcanzan por la interfaz» (`PAN:L594`). **Qué no es:** problemas de siempre: aparecen con su señal (`ARQ:L2352`); la escalera es de T-N1.7.1 | ¿Qué hay que levantar para comprobar la regla del tramo, y a quién alcanza un cambio de columna? | esencial (N10 §5.4; base del cierre) |
| T-N1.9.3 Las preguntas que ubican cada pieza | **Qué es:** cada clase responde una pregunta y cambia por un motivo; «Cuando dos de ellas cambiarían siempre juntas y por el mismo motivo, sobra una» (`ARQ:L2111`). La tabla de abajo responde D2. **Qué no es:** una clase por capa y por concepto siempre (`ARQ` §7.6) | ¿Por qué motivo cambiaría esta clase: porque cambia el negocio, lo que quiere hacer el usuario, la pantalla, el contrato o la tabla? | esencial (`PC:L230`; DoD 2) |
| T-N1.9.4 Del backlog a las clases: el alta del tramo en los dos esquemas | **Qué es:** la respuesta a D3. La capa de aplicación es donde vive lo que el usuario quiere hacer: un caso de uso por intención de la historia (T-N1.5.1). Traducción de `ARQ` §7.4: el `Add(...)` del servicio pasa a Handler; la clase de `Models/`, a Entity sólo si tiene reglas; el `DbContext` inyectado, a Repository «Solo si hace falta una interfaz propia» (`ARQ:L2277-L2280`). Se nombra *Transaction Script* frente a *Domain Model* (`ARQ:L2352`). **Qué no es:** mover archivos a carpetas: «una carpeta no restringe nada» (`ARQ:L423`) | «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» (`DEV:L83`, literal) | esencial (DoD 2; tarea 6 vía U-N7.4) |

**La tabla de T-N1.9.3.** Las tres primeras preguntas son de [MC] (`DEV:L131-L133`), adoptadas; las otras tres vienen de `ARQ` §7.1.

| Pregunta | Pieza | Capa | Ancla |
| --- | --- | --- | --- |
| ¿Qué quiere hacer el usuario? | Caso de uso: Command y Handler | Application | `N1:L97`; `ARQ` §7.1, fila Command / Query |
| ¿Qué regla vale siempre, se guarde como se guarde? | Entity y su regla | Domain | `ARQ` §7.1, «¿Qué es verdad en el negocio?» |
| ¿Con qué se guarda o se consulta? | Implementación del puerto (repositorio) | Infrastructure | «The Infrastructure project typically includes data access implementations» (`MS`); `ARQ` §2.4 |
| ¿Qué se le promete al consumidor de la API? | Request y Response | WebAPI y `Contracts` | `ARQ` §7.1, fila Response DTO; se ubica aquí y se enseña en N3, su dueño |
| ¿Qué necesita mostrar o editar esta pantalla? | ViewModel o form model | Cliente (panel) | `ARQ` §7.1; se ubica aquí y se enseña en N4, su dueño |
| ¿Qué forma tiene la tabla? | Configuración de EF Core con la Fluent API; un modelo de persistencia aparte sólo con esquema ajeno (E-C) | Infrastructure | `ARQ:L2238-L2240` |

**Preguntas guía** (N10 §5.2, al menos dos): ¿Qué línea del alta clásica dejaría de compilar si sacaras la referencia a la capa de datos? ¿Qué campo de la tabla aparece hoy en la pantalla sin que nadie lo haya decidido? Cierre: ¿cuándo conviene quedarse en el esquema clásico? (remite a T-N1.7.1).

**Preguntas abiertas que tocan esta unidad:** P-ENM-A.1 (esquema compartido con QGIS) y P-ENM-A.2 (EF Core), en §9.

**Metodología.** Con B: de la historia del alta al caso de uso (cómo se llega de la historia a la tarea técnica es de U-N7.4, guía 3, y aquí se remite en una línea, `DEV:L402`), con la tabla de T-N1.9.3 como lista de verificación de cada clase. Con C: la misma tabla entra como restricción de la constitución y de `plan.md` (las capas de `CLAUDE.md`, `DEV:L52`; «desde una spec con la tabla de referencias como restricción», `ART:L464`). La verificación es la misma: la prueba de la regla corre sin base.

**Ejemplos.**

| Id | Tema | Estado | Ruta o descripción | Esc. |
| --- | --- | --- | --- | --- |
| EJ-N1.19 | T-N1.9.1, T-N1.9.2 | existente, salida registrada | `LAB/capturas/L06-todo-junto.txt` y `L07-separado.txt` [E1: `ls`, 2026-12-08]: el mismo código compila mezclado en un proyecto y falla al separarlo; «la regla deja de ser una intención y pasa a ser un error de compilación» (`ARQ:L415`) | — |
| EJ-N1.17 | T-N1.9.1, T-N1.9.2 (se lee y se anota); T-N1.9.4 (se escribe y se traduce); T-N5.1.4 | A CONSTRUIR, **contraste** | `AltaDeTramo` con `Pages/`, `Services/`, `Data/` y `Models/`: la clase de la tabla de punta a punta; la prueba de la regla necesita base, y su salida se captura para compararla con la de EJ-N1.13. Nombres de clase y datos, ILUSTRATIVOS | E1 |
| EJ-N1.18 | T-N1.9.3, T-N1.9.4 | A CONSTRUIR (documento) | Tabla «historia → clase → capa → pregunta» y la traducción de nombres entre EJ-N1.17 y EJ-N1.11 a 1.13; la resume `03-Metodos-Y-Marcos/` (M2) | E1 |

#### A2. T-N1.2.3 remite al dueño

Hoy: «Sinónimos en la bibliografía · no es N-Layer» (`ART:L444`). Texto para integrar en su columna de contenido: «Sinónimos en la bibliografía (Hexagonal, Ports-and-Adapters, Onion; `MS`, «Clean architecture») · no es N-Layer: el esquema y sus problemas son de T-N1.9.1 y T-N1.9.2». Así el esquema en capas tiene un solo dueño (`DEV:L279`).

#### A3. Orden (`ART` §4.3, fila T3, `ART:L302`)

Texto para integrar: «T3, hasta 32 h: **T-N1.9.1 → T-N1.9.2 (apertura)** → U-N1.1 → U-N1.2 → …», y en la fila T5 (`ART:L304`), después de «U-N1.5 con U-N5.2»: «→ **T-N1.9.3 → T-N1.9.4 (cierre)**». Las horas son del corte T-22 y valen sólo en la ruta de la PPS (D5). Con la apertura marcada esencial, el tope de 32 h de T3 no se volvió a medir: SIN VERIFICAR; se suma a la pregunta PP-1 de `ART` (`ART:L961`), que ya duda de que T3 quepa en un novel (P-ENM-A.4, §9).

#### A4. El recorrido de la consulta (para la entrada de `Preguntas-De-Consulta`, pieza de ENM-C)

1. U-N7.4, T-N7.4.2 y T-N7.4.3 (guía 3): de la historia a las tareas técnicas por capa.
2. T-N1.9.3 (guía 1): qué pregunta ubica cada clase y su capa.
3. T-N1.9.4 (guía 1): la historia del alta traducida a clases.
4. U-N1.5 y U-N1.4 (guía 1): el caso de uso y la regla, probada sin base.
5. T-N5.1.4 (guía 2): qué prueba lleva cada clase.

### 3.2 Guía 2 (N5)

**Lo que dice hoy `ART`.** U-N5.5 es opcional, con tres temas (`ART:L696`, `L713-L715`). El hilo capa → prueba es sólo un diagrama del núcleo (`N5` §3). `ART` no nombra la serie E2E (`grep -c 'E2E-Guide'` da 0) [E1].

#### B1. Tema nuevo T-N5.1.4 (en U-N5.1, `ART:L692`)

`grep -c 'T-N5.1.4'` en `ART` da 0 [E1].

| Tema | Contenidos: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N5.1.4 La prueba depende de la capa | **Qué problema resuelve:** elegir la prueba sin levantar más de lo que su pregunta pide (`PAN:L1030`). **Qué es:** la regla de dependencia decide qué prueba es posible: dominio, unitaria pura sin dobles; aplicación, unitaria con dobles del repositorio o integración; infraestructura, integración contra el motor real; superficie, E2E (`PAN:L572-L577`). Criterio: «Cada prueba responde una sola pregunta, con el sistema bajo prueba más chico que pueda responderla; la arquitectura decide qué tan chico puede ser» (`PAN:L1030`). En el caso: las reglas, unitarias; el caso de uso expuesto, integración en proceso; la regla que vive en la base, PostGIS real; la promesa de la pantalla, bUnit o E2E (`DEV:L233-L236`, adoptado). **Qué no es:** una preferencia del equipo. En el esquema clásico, la misma regla sólo se alcanza con «un doble de la DAL, o una base de prueba» (`PAN:L592`); este tema es el dueño de esa explicación, y T-N1.9.2 la nombra en una línea | ¿Cuál es la capa más adentro donde puedo responder la pregunta de esta prueba? | esencial (`PC:L230`; `PC:L237`) |

- **Prerrequisitos.** U-N5.1 sigue con U-N1.2 (`ART:L692`); T-N5.1.4 suma los suyos: U-N1.3 y U-N1.5 (el repositorio como puerto) y T-N1.9.2 (el contraste).
- **Preguntas guía.** ¿Qué hay que levantar para correr esta prueba, y hace falta para lo que pregunta? Si la regla viviera en el servicio clásico de EJ-N1.17, ¿qué prueba la alcanzaría?
- **Metodología.** Con B y con C, la tabla de B5. Actividad: clasificar las pruebas de EJ-N1.13 y de EJ-N1.17 por la capa que tocan y por lo que levantan.
- **Ejemplos.** No se crea uno nuevo: la misma regla del tramo, probada en EJ-N1.17 (necesita base) y en EJ-N1.13 (unitaria sin base), con las dos salidas capturadas. Texto para la descripción de EJ-N1.13 (`CT/OUTPUTs/Bitacoras/Nucleos/01-Arquitectura-Clean-NET-Y-Dependencias.md:L314`): «…; su salida se captura junto con la de EJ-N1.17 para comparar qué hubo que levantar (T-N5.1.4)».

#### B2. U-N5.5 completa en la guía

Hoy: «Nivel: opcional» (`ART:L696`). Cambia a **«Marca PPS: opcional (el Plan no nombra E2E, `N5:L77`)»**, y la unidad se escribe entera en la guía 2 (D5; `DEV:L239`). Se suma un tema, con la serie vigente como material:

| Tema | Contenidos: qué es · qué no es | Pregunta identificadora | Marca PPS |
| --- | --- | --- | --- |
| T-N5.5.4 Escribir y estabilizar un caso E2E en Blazor Server | **Qué problema resuelve:** la prueba de pantalla que falla sin que nadie haya tocado el código (§7.6, L986). **Qué es:** localizadores como contrato con la interfaz, aserciones que esperan, datos sembrados, esperar la interactividad y aislar el estado que vive en el servidor (`E2G/Beginner-Guide.md`, §6.1–§6.4 y §7.1–§7.3, L623–L836); el circuito y su corte son de U-N4.1 (`ART:L646`), a la que remite; el catálogo de intermitencias (§7.6, L986). **Qué no es:** reintentar hasta que pase, ni probar una regla de dominio por la pantalla, que va «Abajo, no acá» (`E2G/Mapa-Del-Conjunto.md:L94`). `grep -c 'T-N5.5.4'` en `ART` da 0 [E1] | ¿Por qué esta prueba pasa una vez y falla otra sin que nadie haya tocado el código? | opcional |

- **Preguntas guía.** ¿Qué espera esta aserción, y qué pasa si la página todavía no es interactiva (§7.2)? ¿Qué dato sembró esta prueba y qué otra prueba lo puede tocar (§6.4, §7.3)?
- **Metodología.** Con B: seguir `E2E-00` sobre el alta del tramo y clasificar cada falla con el catálogo de §7.6. Con C: además, la prueba generada con IA se ve en rojo antes de aceptarla (T-N5.8.2).
- **Ejemplos.** EJ-N5.3, existente: `LE/tests/MovilidadUrbana.E2ETests/` y la serie `E2E-00` a `E2E-04`; EJ-N5.11, A CONSTRUIR (opcional): E2E del alta del tramo en el panel (`CT/OUTPUTs/Bitacoras/Nucleos/05-Testing-Variantes-Y-Criterios.md:L277`, `L285`).

Serie en la guía 2: `E2E-00` (`Beginner-Guide.md`) a `E2E-04` (`Del-Requerimiento-Al-Caso.md`) [E1: `grep -m1 '^doc_id'`, 2026-12-08]. «Del requerimiento al caso» sigue en T-N5.6.2 (`N5:L224`).

#### B3. Integración contra PostGIS real

U-N5.4 sigue esencial (`ART:L695`) y EJ-N5.8, A CONSTRUIR (`ART:L837`). Hueco confirmado: Lab-E2E sólo trae `Microsoft.EntityFrameworkCore.Sqlite` 10.0.11 y ningún proveedor de PostgreSQL [E1: `grep` de `PackageReference` en `LE/tests/*/*.csproj`, `59399ba`, 2026-12-08]. Texto para T-N5.4.3: «Testcontainers.PostgreSql 4.17.0 (NuGet, consultado el 2026-12-08); con una imagen de PostGIS: SIN VERIFICAR (la página no lo menciona)».

#### B4. La copia vigente de la serie E2E

Verificado [E1: `ls` y `grep -c`, 2026-12-08]: `E2G/` tiene 11 documentos; `E2G-VIEJA/`, sólo `Beginner-Guide.md` y `Quick-Guide-ABM.md`, con los nombres viejos (`PruebaE2E`: 20 veces frente a 1; `ServidorDeLaAplicacion`: 23 frente a 1). Lo registra `LE-IDX07:L15`: «La de `Guides/Testing/E2E-Guide/` es la vieja». Texto para `ART` §0: «`E2G/` = `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/`, la copia vigente; `LD/Guides/Testing/E2E-Guide/` es la vieja y no se cita».

#### B5. Las pruebas por línea: guía 3 y guía 5

Los capítulos de pruebas de las guías 3 y 5 **aplican** temas de la guía 2 y no son dueños de ninguno (`DEV:L403`; `DEV:L279`). Texto para integrar en la metodología de N5 (`ART:L726`):

| | Guía 3, tradicional (B) | Guía 5, parte 2, SDD (C) |
| --- | --- | --- |
| De dónde sale el caso | Tarea 8 del Plan y criterios de la historia (U-N5.6, U-N5.7) | Matriz criterio → prueba de la spec (U-N5.8, U-N8.4) |
| Qué prueba lleva cada clase | T-N5.1.4 | T-N5.1.4 |
| Ver la prueba en rojo | Antes de darla por buena | Además, toda prueba generada con IA, antes de aceptarla (T-N5.8.2) |
| Cierre | Definición de terminado (T-N5.6.3) | La misma, más la verificación contra la spec |

La parte 2 de la guía 5 es de ENM-B; aquí sólo lo que pone N5.

#### B6. U-N5.8, el CI en la guía 2

U-N5.8 sigue partida por K-I.4, con la misma marca (`ART:L699`, `ART:L331`). Texto para su metodología: «La guía 2 es dueña de qué suites corren en cada integración y cómo se separan: las que piden base o navegador llevan una categoría (`DEV:L431`, [MC], evaluada en M11). El pipeline es del complemento de N6. Molde para atar una suite al merge: `E2G/Beginner-Guide.md` §8.4 (L1296)».

#### B7. El estilo de relato de la guía 2

Cada capítulo (unidad, `DEV:L401`) de la guía 2 abre con «De qué va», «Para quién» y «Qué deja», como los 11 documentos de `E2G/` y los tres de `Test-Guide/` [E1: `grep -c`, 2026-12-08]. El tema conserva la sección 1 de N10 §4. Para las seis guías decide ENM-C.

#### B8. Versiones de las herramientas de la guía 2

| Herramienta | Versión en el laboratorio | Versión oficial y fecha |
| --- | --- | --- |
| Microsoft.Playwright.NUnit | 1.62.0 (`LE/tests`, `59399ba`) | 1.65.2, «Last updated 12/1/2026» (https://www.nuget.org/packages/Microsoft.Playwright.NUnit, 2026-12-08) |
| NUnit | 4.3.2 (ídem) | 5.0.0, «Last updated 9/27/2026» (https://www.nuget.org/packages/NUnit, 2026-12-08): **salto de versión mayor** |
| Microsoft.AspNetCore.Mvc.Testing | 10.0.11 (ídem) | 11.0.0, «Last updated 11/10/2026»; la más alta de la línea 10.0 es 10.0.15 (https://www.nuget.org/packages/Microsoft.AspNetCore.Mvc.Testing, 2026-12-08). El stack es .NET 10 (`ART:L85`): **salto de versión mayor** |
| bunit | 2.15.2 (`LE@1f02f40`, vía `N5` §5) | 2.15.2, «Last updated 11/10/2026» (https://www.nuget.org/packages/bunit, 2026-12-08) |
| Testcontainers.PostgreSql | no está | 4.17.0, «Last updated 11/16/2026» (NuGet, 2026-12-08) |
| EF Core, PostgreSQL y PostGIS | — | La versión es de N2: hoy «EF Core 10: SIN VERIFICAR» (`ART:L490`); PostgreSQL y PostGIS: versión SIN VERIFICAR, la fija N2 |

La versión de la guía la fija la construcción en `Directory.Packages.props` (ENM-C). Los dos saltos de versión mayor son una decisión de esa construcción: P-ENM-A.3 (§9).

### 3.3 Catálogo y cuentas (`ART` §6, `ART:L821`)

Suma de este ítem: 3 ejemplos, **2 A CONSTRUIR** (EJ-N1.17 y EJ-N1.18) y **1 existente** (EJ-N1.19). Con eso, de 126 ejemplos y 62 A CONSTRUIR (`ART:L821`) se pasa a 129 y 64, antes de las sumas de N11, N12, ENM-B y ENM-C. En la fila N1 de existentes (`ART:L827`) se agrega «1.19 E `LAB/capturas/` (L06, L07)». En la lista A CONSTRUIR (`ART:L837`): «EJ-N1.11 a 1.18»; la de N5 no cambia. Unidades: de 60 a **61** (U-N1.9). Temas: de 191 a **197** (T-N1.9.1 a T-N1.9.4, T-N5.1.4 y T-N5.5.4).

## 4. Propuestas [MC] evaluadas

Ninguna se presenta como decisión de quien pidió (folio 011 §4, P0).

| # | Propuesta [MC] | Ancla | Decisión | Motivo |
| --- | --- | --- | --- | --- |
| M1 | Forma del comparativo: problemas del esquema conocido, tres preguntas, el alta en los dos esquemas | `DEV:L127-L134` | **Adaptada** | Verificado: el N1 no lo tiene (§3.1). Se adoptan sus cuatro problemas y tres preguntas, con fuente. Se suman las preguntas de `ARQ` §7.1 para contrato, pantalla y tabla (D1 pide «sus modelos de persistencia») y el límite E-A (`ARQ:L531`); se parte por NOV-1 |
| M2 | Que abra la guía 1 y esté en `03-Metodos-Y-Marcos/` | `DEV:L168`, `L317` | **Adaptada** | Dueño: U-N1.9 (`DEV:L279`). La pieza de `03-Metodos-Y-Marcos/` resume (EJ-N1.18) y remite. Abre la guía sólo la apertura |
| M3 | Entrada de consulta que cruza U-N7.4 y U-N1.5 | `DEV:L88` | **Adaptada** | Ampliada a cinco pasos (A4); la pieza es de ENM-C |
| M4 | E2E completa en la guía, opcional en la PPS | `DEV:L239` | **Adoptada** | D5 sobre U-N5.5, más T-N5.5.4 (B2) |
| M5 | La integración contra PostGIS hay que construirla | `DEV:L240` | **Adoptada** | Verificado (B3); EJ-N5.8 ya era A CONSTRUIR y esencial |
| M6 | Que la guía 3 cierre con sus pruebas | `DEV:L242-L244` | **Adaptada** | Los capítulos aplican temas de la guía 2 y no son dueños (`DEV:L403`); tabla B5 |
| M7 | Usar la copia vigente de la serie E2E | `DEV:L231` | **Adoptada** | Verificado (B4) |
| M8 | El hilo «la prueba depende de la capa» | `DEV:L232-L236` | **Adoptada** | Pasa a tema dueño, T-N5.1.4; las dos salidas se capturan en EJ-N1.17 y EJ-N1.13 |
| M9 | La serie E2E como molde de relato | `DEV:L229-L230` | **Adaptada** | Para la guía 2 (D4); para las seis, ENM-C (B7) |
| M10 | El CI en la guía 2 y en las guías 3 y 5 | `DEV:L248` | **Adaptada** | Suites en la guía 2; pipeline en N6 (`ART:L723`); marca sin cambio (B6) |
| M11 | Las pruebas que piden una base o un navegador llevan una categoría, para correr de un tirón las demás | `DEV:L431` (bloque [MC] de `DEV:L427`) | **Adaptada** | Se adopta para la guía 2 como regla de qué suites corren (B6), por criterio de esta comisión: la fuente que la atribuye a Lab-E2E queda SIN VERIFICAR (`grep -i categor` en `E2G/` da 0 [E1, 2026-12-08]). La solución `Ejemplos.sln` y su forma son de ENM-C |

Resultado: 11 evaluadas; 4 adoptadas (M4, M5, M7, M8), 7 adaptadas (M1, M2, M3, M6, M9, M10, M11), ninguna rechazada.

## 5. Lo que no cambia y por qué

- **Los IDs y las preguntas existentes.** T-N1.5.1 conserva «¿Qué quiere hacer el usuario de carga?» (`ART:L453`); T-N1.9.3 la cita (carta 026, regla 6).
- **U-N1.8 y T-N1.2.3 siguen opcionales en la ruta de la PPS:** lo esencial es identificar las clases, no los estilos ni los sinónimos.
- **EF Core en los ejemplos,** como base de esta enmienda, mientras siga abierta (`DEV:L93`, `L95`, `L97`; P-ENM-A.2). Si cambia, cambian T-N1.9.1, la última fila de T-N1.9.3 y P-ENM-A.1. DataManager es para SQL Server (`KB-CADM:L7`): sólo contraste.
- **U-N5.4 y EJ-N5.8 siguen esenciales; Testcontainers, opcional** (`N5:L78-L80`).
- **U-N5.8 sigue partida por K-I.4** (`ART:L331`): `DEV:L248` cambia dónde se enseña, no la marca.
- **T-N5.6.2 sigue dueño de «del requerimiento al caso»** (`N5:L224`), y la prueba de arquitectura sigue esencial por K-I.2 (`ART:L722`).

## 6. Efecto sobre los documentos de detalle

| Documento | Secciones desactualizadas | Por |
| --- | --- | --- |
| `CT/ARTIFACTs/Temas/01-Arquitectura-Clean-NET-Y-Dependencias.md` | §1.2, §2, §2.1, §3 (falta U-N1.9; U-N1.2 por T-N1.2.3), §4.1, §4.2, §5, §6, §7, §8 | A1 a A4 |
| `CT/ARTIFACTs/Temas/05-Testing-Variantes-Y-Criterios.md` | siglas (advertencia de la copia vieja), §2, §3 (U-N5.1, U-N5.5, U-N5.8), §4.2, §5, §6, §7 | B1, B2, B4 a B7 |

Se rehacen desde `ART` 2.0; esta enmienda no los edita (carta 026, regla 3).

## 7. Fuentes

- **Oficiales (E2):** `MS`, abierta el 2026-12-08; https://www.nuget.org/packages/Microsoft.Playwright.NUnit, https://www.nuget.org/packages/Testcontainers.PostgreSql, https://www.nuget.org/packages/NUnit, https://www.nuget.org/packages/Microsoft.AspNetCore.Mvc.Testing y https://www.nuget.org/packages/bunit, abiertas el 2026-12-08.
- **De la casa (E2):** `ARQ` §2.3, §7.1, §7.2 g, §7.4–§7.6, §9.2, con las líneas citadas en §3; `PAN` §4.2, §4.3 y §11, segunda fuente de P2, independiente de `MS`; `KB-CADM` §4 y §7; `KB-DTN` §2 y §3.4; `KB-DT` §2.3 y §3.9; `E2G/Beginner-Guide.md` §6–§8 y `E2G/Mapa-Del-Conjunto.md`; `LE-IDX07:L15`.
- **Del proyecto (E1, `sed -n`, 2026-12-08):** `PC:L230`, `L233`, `L237`; `PA:L239`.
- **Del temario (E2):** `N1` §3–§5; `N5` §1–§5; `ART` §4.3, §5.1.1, §5.4.2, §6; R6 §3.
- **Reglas (E4):** folios 002 y 011; carta 026.
- **Banco de consultas (R5).** `MS` la habría encontrado «Microsoft Learn common web application architectures N-Layer BLL DAL»; ya estaba en R6 §3.1. La serie E2E la trajo quien pidió (`DEV:L152`); la habría encontrado `ls LD/Guides/Testing/`.

## 8. Lo que revisé y está bien

1. **El N1 ya tenía la base del comparativo:** la pregunta n.º 7, la tabla de T-N1.2.2 con Microsoft, eShopOnWeb, `ARQ` y el Plan (`N1:L161-L167`) y el «qué no es» de N-Layer (`N1:L169`). U-N1.9 se apoya en ellos sin repetirlos.
2. **El N5 ya citaba la copia vigente** (`N5:L14`). `grep` de `Testing/E2E-Guide` sin `WebBlazor-Guides` en los núcleos y en `ARTIFACTs/` da 0 líneas [E1, 2026-12-08].
3. **La resolución del N5 sobre Testcontainers resiste:** la página oficial del paquete no menciona PostGIS.

## 9. Preguntas abiertas

| # | Pregunta | Quién decide | Recomendación que sostiene la evidencia |
| --- | --- | --- | --- |
| P-ENM-A.1 [C] | QGIS escribe directo en las tablas (`ART:L451`). ¿Eso vuelve al esquema del tramo un esquema ajeno (E-C de `ARQ:L76`) y obliga a un modelo de persistencia aparte? | El piloto y N2, después de la revisión de la mañana (P-ENM-A.2) | Ninguna: es conjetura; no se decide aquí |
| P-ENM-A.2 | ¿EF Core en los ejemplos? Avisada sin objeción (`DEV:L99`), pero abierta: «Tampoco deberían tener vencimiento» (`DEV:L95`); «Quedan abiertas» (`DEV:L97`, [MC]) | Quien pidió, en la revisión de la mañana (`DEV:L99`) | Mantenerla: `MS` pone en Infrastructure «the Entity Framework (EF) DbContext», y `ARQ` §7.2 g mapea la Entity con EF Core (`ARQ:L2238-L2240`) |
| P-ENM-A.3 | NUnit 5.0.0 y Microsoft.AspNetCore.Mvc.Testing 11.0.0 son saltos de versión mayor frente al laboratorio (4.3.2 y 10.0.11) (B8) | La construcción, en `Directory.Packages.props` (ENM-C) | Para Mvc.Testing, la línea 10.0 (10.0.15 en NuGet), coherente con .NET 10 (`ART:L85`); que 11.0.0 pida .NET 11: SIN VERIFICAR. Para NUnit, decidir con una prueba de la serie corrida sobre la 5.0.0 |
| P-ENM-A.4 | ¿Cabe la apertura de U-N1.9, ahora esencial, en el tope de 32 h de T3? | La integración, con PP-1 (`ART:L961`) | Volver a medir las horas de T3 antes de fijar la fila (A3) |

## 10. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | comisión constructora ENM-A (carta `EXP/evidencia/026`) | Comisión |
| 1.1 | 2026-12-08 | aplicador ENM-A (carta `EXP/evidencia/028`) | Aplicación de la refutación, los once hallazgos: H-ENM-A.1 y .2 (§2, NOV-7; §3.1 A1), .3 (§3.1 A1 y A3), .4 (§2, §5), .5 (§3.2 B6; §4 M11), .6 (§3.2 B8), .7 (§3.2 B1 y B2), .8 (§3.1 T-N1.9.1 y T-N1.9.2), .9 (§3.2 B3; §3.3), .10 (§3.1 A1), .11 (§3.1, §3.2 B1 y B2, §3.3: sin EJ-N5.15, 129 ejemplos y 64 A CONSTRUIR). Se agrega §9. Detalle en `ENM-A-N1-N5-Comparativo-Y-Pruebas.aplicacion.md` |

Sigue: integración de la versión 2.0 (WF4b) · presidencia
