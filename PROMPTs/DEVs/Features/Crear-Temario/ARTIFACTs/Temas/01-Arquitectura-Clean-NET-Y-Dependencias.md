# Arquitectura Clean en .NET y gestión de dependencias

**Foco del temario:** A · Arquitectura Clean en .NET, el objeto común que el desarrollo tradicional (B) y el asistido por IA con SDD (C) construyen de dos maneras.

**Versión** 1.0 · **Fecha** 2026-12-06 · **Origen:** núcleo N1 (`OUTPUTs/Bitacoras/Nucleos/01-Arquitectura-Clean-NET-Y-Dependencias.md`), expediente `0001-Temario-Activo-Viales`; entrada de N1 en `ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` (`ART`) §5.1.1.

## Índice

1. Propósito, alcance y lugar · 2. Mapa y cadena de preguntas · 3. Unidades y temas · 4. Ejemplos · 5. Evaluación y nivel · 6. Relación con otros temas · 7. Insumos para la segunda instancia · 8. Fuentes y diferencias

**Convenciones.** [E1] comando con salida, [E2] cita con archivo y línea, [C] conjetura (sólo funda una pregunta). Marcas: existente (con ruta), A CONSTRUIR, ILUSTRATIVO, SIN VERIFICAR. Siglas en 8.

## 1. Propósito, alcance y lugar en el temario

### 1.1 Foco y propósito

Es el foco A del pedido: «Arquitecturas de dependencias clean en .NET del estandar de microsoft» (`001:L29`) [E2]. B y C lo desarrollan «bajo cada metodología» (`001:L31-L34`) [E2]: B con historias y tareas; C con especificación, plan y tareas. Este tema es **el objeto común** que el desarrollo tradicional (B) y el asistido con SDD (C) construyen de dos maneras (`MAPA` §2, N1, «Por qué»); por eso cada unidad trae su metodología con B y con C (sección 3).

Enseña a un desarrollador «que recien comienza» (`001:L15`) [E2] la regla de dependencia, `Domain` y `Application` con una regla vial probada sin base ni pantalla, el esqueleto físico y la constancia de las decisiones.

| Capacidad del proyecto (R1 §3) | Ancla en el Plan | Cobertura en este tema |
| --- | --- | --- |
| 1. C# sobre .NET 10 y arquitectura limpia, reglas «probadas sin base ni pantalla, compartidas por panel y API» | `P:01_PLAN-CUERPO.md:L229-L230` [E2] | Completa: U-N1.0 (C#) y U-N1.1 a U-N1.6 |
| 12. Modelado de dominio y ADR | `P:01_PLAN-CUERPO.md:L338-L339` [E2] | Parcial: Entity y regla (U-N1.4), ADR (U-N1.7); diccionario y catálogo van a persistencia y a desarrollo tradicional |
| 15. Licencias de código abierto | `P:01_PLAN-CUERPO.md:L221` («Sin excepciones») [E2] | Parcial: evaluar la licencia de un paquete (U-N1.7) |
| 10. Unitarias de las reglas | `P:01_PLAN-CUERPO.md:L237` [E2] | Abre acá (U-N1.5); el resto, en testing |

La T3 pide «Capas según [7] (dominio, aplicación, infraestructura, API, panel)» con ADR; [7] es «Microsoft Learn, arquitecturas web comunes, "Arquitectura limpia"» (`L339`; `P:05_GLOSARIO-Y-REFERENCIAS.md:L198`) [E2].

### 1.2 Escenarios, contextos, actores y prerrequisitos

- **Escenarios.** E1 (alta de tramo con superficie, consulta de sólo lectura) es el caso conducido (`N10` §3.5); E2 (alta de bacheo) reutiliza la estructura; E7 recibe este tema como objeto (`MAPA` §1.1).
- **Contextos.** C1: B o C sobre la misma arquitectura. C2: la misma capa `Application` para panel, API y un cliente futuro sin conexión. C3: el nivel (sección 5). C4: la superficie, único contexto que cambia el cálculo, es una regla de `Domain`.
- **Actores.** Lector: practicante de la Tecnicatura en Programación, perfiles A, B y C (`MAPA` §1.3). El organismo no tiene personal en .NET (`P:00_MASTER-INDEX.md:L91`): eso habla del organismo, no del nivel del lector. Evaluadores: tutores. Usuario de los ejemplos: perfil de carga.
- **Prerrequisitos de otros temas.** Dominio e historias de la T2 (desarrollo tradicional), para U-N1.4 y U-N1.5; un contenedor para que el esqueleto «levante desde cero» (entorno), sólo para evaluar U-N1.6.
- **Incrementos** (`ART` §7). I0: U-N1.0; U-N1.1 a U-N1.4, conceptual; ADR de U-N1.7 (T-N1.7.1, T-N1.7.2). I1 (36 h): U-N1.1, U-N1.3, U-N1.5 (entidad de ejemplo); U-N1.6 con la prueba de dependencias en verde; T-N1.7.3 tras U-N1.6. I2 (39 h): U-N1.4, U-N1.5 (tramo). Las unidades que se repiten en I1 e I2 llevan rótulo: entidad de ejemplo (`P:01_PLAN-CUERPO.md:L341`) y tramo (`L386`).
- **Piloto** de la segunda instancia: T-N1.1.2 con EJ-N1.1; sin cómputo para repetir su salida, T-N7.3.3 (`ART` §8, paso 2).
- **Fuera:** EF Core y migraciones (persistencia); endpoints, OpenAPI e identidad (Web API); componentes Blazor (interfaz); pruebas de integración y E2E (testing); contenedores y CI (entorno); proceso, historias y Scrum (desarrollo tradicional); el ciclo SDD; geometría (mapas). Microservicios, CQRS y Event-Driven entran sólo como «qué no es» y opcional (U-N1.8).

## 2. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TD
  CS[C# que el proyecto exige] --> P
  P[Proyecto, solución, referencia] -->|la referencia es una flecha| RD[Regla de dependencia]
  RD -->|el centro no conoce el borde| INV[Inversión de dependencias: interfaz adentro]
  INV -->|alguien elige la implementación| CR[Composition root y contenedor DI]
  CR --> CV[Ciclo de vida: Singleton, Scoped, Transient]
  RD --> DOM[Domain: Entity, Value Object, regla]
  DOM --> APP[Application: caso de uso, handler, repositorio como puerto]
  DOM -.->|persistencia: parte de las reglas vive en la base| BD[Reglas en la base]
  APP -->|repositorio falso| UT[Prueba de la regla sin base ni pantalla]
  RD --> EST[Estructura física: proyectos, referencias permitidas]
  EST --> DEC[Criterio: escalera de opciones, ADR, evaluar un paquete]
  APP -.->|persistencia| INF[Infrastructure]
  APP -.->|Web API, interfaz| BOR[API y panel]
```

### 2.1 Cadena de preguntas

De lo general a lo particular. Cada respuesta entrega el artefacto que la siguiente necesita (`N10` §3.2, condición 3).

| # | Pregunta que identifica | Concepto | Qué no es | Artefacto |
| --- | --- | --- | --- | --- |
| 1 | ¿Qué le permite a un proyecto usar los tipos de otro? | Referencia de proyecto | No es el `using`: sin referencia, el `using` no compila (ARQ §1.4; captura L03) | Solución con dos proyectos |
| 2 | ¿Hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base? | Regla de dependencia | No es una ubicación en disco: los proyectos son hermanos (ARQ L260) | Diagrama de referencias |
| 3 | ¿Cómo guarda el dominio un tramo si no puede nombrar la base? | Inversión de dependencias | No es la inyección: es la decisión de dónde se declara la interfaz (ARQ L256-L257) | `ITramoRepository` adentro |
| 4 | ¿Quién decide qué implementación recibe cada interfaz? | Composition root | No es cualquier clase con `new`: es un solo lugar, cerca del arranque (ARQ L258) | `Program.cs` con los registros |
| 5 | ¿Cuánto dura lo que entrega el contenedor? | Ciclo de vida | No es una preferencia de estilo: un Scoped dentro de un Singleton rompe la sesión (ARQ L467) | Registro con su lifetime |
| 6 | ¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía? | Entity y regla de negocio | No es la fila de la tabla (ARQ §5.4); tampoco el único guardián de la regla: parte de las reglas vive en la base (`P:01_PLAN-CUERPO.md:L237`) | `Tramo` con una regla del diccionario |
| 7 | ¿Qué quiere hacer el usuario de carga? | Caso de uso (command y handler) | No es el endpoint ni la página | `AltaDeTramo` |
| 8 | ¿Cómo sé que la regla vale sin levantar base ni pantalla? | Prueba unitaria con repositorio falso | No es la prueba de integración (testing) | Prueba en verde |
| 9 | ¿Por qué la WebAPI puede usar tipos de `Domain` sin referenciarlo? | Transitividad de las referencias | No es una violación de la regla: en el laboratorio es deseado, y si un proyecto no debe ver lo que ven sus referencias, MSBuild permite desactivarla (ARQ §8.2, L2407) [E2] | Tabla de referencias permitidas, con lo que llega por transitividad |
| 10 | ¿Cuánta estructura necesita este problema, y dónde queda la decisión? | Escalera de opciones y ADR | No es «siempre cuatro proyectos» (ARQ §9.3) | ADR de la T3 |
| 11 | ¿Puedo sumar este paquete al proyecto? | Evaluación de una dependencia | No es «el más descargado»: la licencia puede impedirlo (ARQ L2724) | Ficha de la dependencia |

### 2.2 Preguntas de los conceptos de apoyo

No encadenan con la serie anterior: cada una cuelga del paso que se indica. Cumplen las condiciones 1 y 2 de `N10` §3.2 (`N10:L88-L89`).

| Concepto | Cuelga de | Pregunta que identifica | Qué no es | Fuente |
| --- | --- | --- | --- | --- |
| LTS y `global.json` | 1 | ¿Con qué versión compila cada integrante del equipo, y hasta cuándo tiene soporte? | No es «la última versión» | ARQ L150, L2701, L2717 [E2] |
| Value Object | 6 | ¿Cómo se representa un dato que vale lo mismo que otro con los mismos datos? | No es una Entity: no tiene identidad | ARQ L548 [E2] |
| Business Rule | 6 | ¿Qué condición seguiría valiendo si el registro se llevara en papel? | No es una exigencia de la base, la pantalla o el protocolo | ARQ §3.2, L544 [E2] |
| Invariant | 6 | ¿Qué regla, si se rompe, hace que el objeto no deba existir? | No es una Precondition, que vale sólo antes de una acción (ARQ §3.7). Un tramo sin código existe en el proyecto como «tramo incompleto» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L83`) | ARQ L545 [E2] |
| Command frente a Query | 7 | ¿El pedido cambia algo o sólo pide datos? | No es CQRS (ARQ §4.8) | ARQ L1034, §4.7 [E2] |
| `Contracts` | 9 | ¿Cómo comparten tipos la API y un cliente .NET sin que el cliente referencie el backend? | No es el documento OpenAPI, que es el contrato de los clientes en otro lenguaje | ARQ §8.5, L2448 [E2] |
| Clean, Hexagonal y Onion | 2 | ¿Con qué otros nombres aparece en la bibliografía la regla de las dependencias hacia el centro? | No es la N-Layer clásica, donde probar la lógica exige una base | R6 §3.1, §3.2. Qué distingue a Hexagonal de Onion: SIN VERIFICAR, la fuente no lo dice |

## 3. Unidades y temas

Cada unidad usa la ficha de `N10` §5.1 y cada tema la de §5.2: nivel, pregunta («n.º» remite a 2.1), contenido (qué es, qué no es y fuente), metodología (la común, salvo donde se indica) y ejemplos (sección 4); «sin pregunta propia»: comparte la de otro tema. El nivel se fija por tema, no sólo por unidad: dentro de una unidad esencial puede haber temas opcionales, y el novel puede saltearlos (`MAPA` §5, riesgo 7). La evaluación sigue `N10` §5.5 (sección 5).

**Metodología común (C1).** Con **B**, el recorrido parte de una historia «dado, cuando, entonces» de la T2 (`P:01_PLAN-CUERPO.md:L338`) [E2], pasa por el caso de uso y la regla, y cierra con la prueba y el ADR de la T3. Con **C**, el mismo caso de uso parte de una especificación; la tabla de referencias permitidas (ARQ §8.3) va como restricción escrita que el agente debe respetar, y la verificación es la misma: compilar y probar. Qué documento de SDD recibe esa restricción depende de la versión que fije el tema de SDD; R6 registra que Spec Kit tiene un paso `/speckit-constitution` [C, heredado de R6: funda la pregunta al tema de SDD, no una decisión].

### U-N1.0 El C# que el proyecto exige

**Foco:** A · E1 · C3. **Objetivo:** leer y escribir el C# de U-N1.1 a U-N1.5, con el inventario de `TST` §2.2. **Prerrequisitos:** ninguno dentro del temario. **Nivel:** esencial: el Plan exige «C# sobre .NET 10» (`P:01_PLAN-CUERPO.md:L229`) y `N10` lo declara esencial aunque el compromiso no lo nombre (`N10:L209`, `L213`): «un fundamento que el Plan exige nunca va como opcional»; el mapa asigna el C# a este núcleo («.NET, C#, inyección de dependencias y ciclos de vida», `MAPA:L94`) [E2]. **Evaluación:** prueba de identificación de `N10` §5.5 por concepto; el resto, A CONSTRUIR con el material.

- **T-N1.0.1 Inventario** (esencial; sin pregunta propia: A CONSTRUIR con el material; ejemplos A CONSTRUIR). POO; clases, interfaces, estructuras y enumeraciones; genéricos y colecciones; delegados, eventos y lambdas; LINQ; `Task`, `async`/`await`; excepciones; métodos de extensión; records y patrones modernos (`TST` §2.2, L25-L34) [E2].
- **T-N1.0.2 Material** (esencial; sin pregunta propia). A CONSTRUIR: ARQ deja fuera «la enseñanza de C# desde cero» (L51) [E2] y en el repositorio de guías «No hay guía dedicada sólo a la plataforma» (R2 §3, fila «Plataforma .NET»). Lo que ARQ define en su primer uso (L55) queda en T-N1.1.3.
- **Guías.** ¿Qué concepto de C# necesita la unidad que sigue? ¿Qué parte de este código es del lenguaje y cuál, de la arquitectura?

### U-N1.1 Solución, proyecto, referencia y paquete en .NET 10

**Foco:** A · E1 · C3. **Objetivo:** crear una solución `.slnx` con dos proyectos, referenciar uno desde otro y explicar con la salida del compilador por qué el `using` solo no alcanza. **Prerrequisitos:** U-N1.0, al menos el C# básico (clase, método, propiedad, terminal) que ARQ supone (L55). **Nivel:** esencial (`P:01_PLAN-CUERPO.md:L229`). **Evaluación:** prueba de identificación de la pregunta 1; reproduce las capturas L02 y L03.

- **T-N1.1.1 Versión de la plataforma** (esencial). .NET 10 LTS, soporte hasta el 14-11-2028; `global.json` fija el SDK para que todos compilen igual (ARQ §1.2). No es «la última»: .NET 8 y 9 terminaron su soporte el 10-11-2026. Fuentes: `P:01_PLAN-CUERPO.md:L229`; ARQ L2717 y L13 (validada con SDK 10.0.400); página de soporte de dotnet.microsoft.com (2026-12-06) [E2]. Todo ejemplo usa .NET 10 LTS; eShopOnWeb (.NET 8) se cita sólo como lectura conceptual. La documentación de Blazor en 11.0 (R6) es asunto del tema de interfaz; que learn.microsoft.com ofrezca la vista 10.0 queda SIN VERIFICAR.
- **T-N1.1.2 Solución, proyecto, referencia, paquete** (esencial; n.º 1). Definiciones de ARQ §1.1; la referencia es una flecha con dirección (ARQ L166-L168) [E2], no el `using`. Un ciclo no compila: MSB4006 (`LAB/capturas/L04-ciclo-compilar.txt`) [E1, salida registrada]. EJ-N1.1.
- **T-N1.1.3 El C# de la arquitectura** (esencial; sin pregunta propia: usa la de cada concepto de U-N1.0). Interfaces, `record`, constructores privados, `async`/`await`, definidos en su primer uso por ARQ (L55) [E2]; el resto de `TST` §2.2 va en U-N1.0.
- **Guías.** ¿Qué proyecto compila primero, y por qué? ¿Cuándo no hace falta un segundo proyecto? (ARQ §9.1, E-A).

### U-N1.2 La regla de dependencia y la arquitectura Clean

**Foco:** A · E1, E2 · C1, C2. **Objetivo:** dibujar las referencias de la solución del tramo y señalar cuál violaría la regla, citando su fuente. **Prerrequisitos:** U-N1.1. **Nivel:** esencial (`P:01_PLAN-CUERPO.md:L230`, «Arquitectura limpia»). **Evaluación:** dado un diagrama con una flecha hacia afuera, la identifica y explica qué se pierde (definición de terminado, punto 2).

- **T-N1.2.1 Regla de dependencia** (esencial; n.º 2). «Las dependencias del código fuente apuntan solo hacia adentro» (ARQ L255, citando a Martin 2012) [E2]; en la guía de Microsoft, «dependencies flow toward the innermost circle» (R6 §3, URL de learn.microsoft.com, 2026-12-06) [E2 vía R6]. EJ-N1.11.
- **T-N1.2.2 El «estándar de Microsoft»** (esencial; sin pregunta propia: comparte la n.º 2; la segunda instancia le escribe una o justifica la fusión). Es la arquitectura Clean del capítulo «Common web application architectures» del e-book de Microsoft, que el Plan cita como [7] y que Microsoft describe sin prescribir (`OEP/30-Organizacion-Interna/README.md:L28`) [E2]. La regla de dependencia es la de Microsoft; **la partición en capas no**: Microsoft tiene un solo *Application Core* (R6 §3.3) y eShopOnWeb un proyecto `ApplicationCore` (R6 §3.5), mientras el temario separa `Domain` y `Application`, como ARQ (§8.3, L2413-L2421) y la T3 («dominio, aplicación», `P:01_PLAN-CUERPO.md:L339`) [E2]; es una adaptación declarada. Tres anclas independientes apuntan a la misma página: la referencia [7] del Plan (`P:05_GLOSARIO-Y-REFERENCIAS.md:L198`), `N-12` de OEP, «Verificado» (`OEP/99-Anexos/Referencias.md:L41`), y R6 §3.1 [E2]. Que Microsoft la describa sin prescribirla no las contradice: hablan de dos cosas. Se dice «la arquitectura Clean de la guía de Microsoft *Common web application architectures*, con la partición en capas de ARQ y del Plan», nunca «la norma de Microsoft» ni «tal como la describe». Correspondencia:

  | Microsoft [7] (R6 §3.3) | eShopOnWeb (R6 §3.5) | ARQ (§8.3) | Plan, T3 (L339) |
  | --- | --- | --- | --- |
  | Application Core: Entities, Aggregates, Interfaces, Domain Services, Specifications…; además, DTOs | `ApplicationCore` | `Domain` (Entities, Value Objects, interfaces de Repository) y `Application` (Use Cases, Handlers) | dominio, aplicación |
  | Infrastructure | `Infrastructure` | `Infrastructure` | infraestructura |
  | UI | `Web`, `PublicApi`, `BlazorAdmin`, `BlazorShared` | `WebAPI`, `Contracts`, clientes | API, panel |

  EJ-N1.10.
- **T-N1.2.3 Clean, Hexagonal, Onion y N capas** (opcional: el compromiso de 60 h no lo necesita, `P:01_PLAN-CUERPO.md:L178`; ¿con qué otros nombres aparece la regla de las dependencias hacia el centro?). El e-book da Hexagonal y Ports-and-Adapters como sinónimos (R6 §3.1); no es la N-Layer clásica, donde probar la lógica exige base (R6 §3.2). Qué distingue a Hexagonal de Onion: SIN VERIFICAR, la fuente no lo dice. Detalle de origen en OEP (`TEM-CAPAS`, `OEP/README.md:L93`).
- **T-N1.2.4 Qué se gana y qué se paga** (esencial; sin pregunta propia: n.º 2). ARQ §2.6 (L469-L479) [E2].
- **Guías.** ¿Qué flecha agregarías para que `Domain` guarde un tramo, y por qué no se puede? ¿Cuándo no aplica la regla? (ARQ §9.2, escalón 1).

### U-N1.3 Inversión e inyección de dependencias

**Foco:** A · E1 · C2. **Objetivo:** declarar una interfaz en el centro, implementarla afuera y registrarla en el composition root con el ciclo de vida correcto, justificándolo. **Prerrequisitos:** U-N1.2. **Nivel:** esencial: el Plan exige arquitectura limpia (`P:01_PLAN-CUERPO.md:L230`) y la DI cablea sus implementaciones (ARQ L257; R6 §3.2) [E2]. **Evaluación:** corrige un registro con lifetime equivocado y explica el síntoma.

- **T-N1.3.1 Inversión frente a inyección** (esencial; n.º 3). Dos conceptos (ARQ L256-L257), que `TAQ` §2.4, L128, pide distinguir [E2]. EJ-N1.2.
- **T-N1.3.2 Composition root** (esencial; n.º 4). «a (preferably) unique location…» (Seemann 2011, vía ARQ L258) [E2]; en el laboratorio, la WebAPI nombra `Infrastructure` sólo en `Program.cs` (ARQ §2.5, L437-L441) [E2]. No es un permiso para llamar a `Infrastructure` desde la UI (R6 §3.2: excepción admitida sólo para el cableado). EJ-N1.3, EJ-N1.7.
- **T-N1.3.3 Ciclos de vida y dependencia cautiva** (esencial; n.º 5). Singleton, Scoped y Transient: tabla de ARQ L459-L467 [E2]; Microsoft: el proveedor verifica en desarrollo que «Scoped services aren't injected into singletons» (página de DI, `ms.date` 2026-01-26) [E2]. EJ-N1.14.
- **Guías.** ¿Qué pasa con el `DbContext` si el handler es Singleton? ¿Dónde vive el registro si hay dos puntos de entrada (panel y API)? Ver K-I.1 en la sección 6.

### U-N1.4 Domain: lo que es verdad del tramo

**Foco:** A · E1, E2 · C4. **Objetivo:** escribir la Entity `Tramo` con una regla del diccionario, decir qué protege, si vale siempre o sólo antes de una acción, y qué parte vive en la base. **Prerrequisitos:** U-N1.2; dominio de la T2. **Nivel:** esencial (`P:01_PLAN-CUERPO.md:L178`, «tramo con superficie»). **Evaluación:** punto 2 de la definición de terminado; reconoce una Business Rule (ARQ §3.2).

- **T-N1.4.1 Entity, Value Object, Business Rule, invariante** (esencial; n.º 6 y apoyos de 2.2). ARQ §3.1 a §3.4 (setter privado, captura L10) [E2]. DDD táctico, no estratégico (`TAQ` §4.2). EJ-N1.4.
- **T-N1.4.2 Una regla del dominio vial** (esencial; sin pregunta propia: comparte la n.º 6). La regla sale del diccionario: los datos se rechazan «según el diccionario» (`P:02_PLAN-ANEXOS.md:L206`) y el diccionario v1 lo escriben los practicantes en la T3 (`P:01_PLAN-CUERPO.md:L339`) [E2]; hasta entonces, A CONSTRUIR. Mientras no exista, el formato de SigmaVial sirve sólo como ILUSTRATIVO: código de tramo «Ruta + 4 dígitos de orden, 10 caracteres» (`S:03_DOMINIO.md:L57`) y ruta «Código de 6 caracteres» (L52) [E2]. Es comportamiento de un sistema de referencia, no un requisito del proyecto (`KB-MESA` §3.3, «Comportamiento no es restricción»). Valores de ejemplo sintéticos, nunca de SigmaVial (`N10` §3.4). Metodología: con B, la regla sale de la historia y del diccionario; con C, de la especificación. EJ-N1.12.
- **T-N1.4.3 Qué regla vive en la base, y por qué** (esencial; ¿qué regla, si se rompe, hace que el objeto no deba existir?). `Domain` no es el único guardián: la cuenta de técnico de QGIS da de alta tramos y cambia ruta y código escribiendo directo en la base (`P:05_GLOSARIO-Y-REFERENCIAS.md:L81`); un tramo así «sin ruta o sin código» queda como «tramo incompleto» «hasta que se completa» (L83); «parte de las reglas viven en la base» (`P:01_PLAN-CUERPO.md:L237`) [E2]. Por eso el código no es una Invariant del tramo (ARQ L545, §3.7). Persistencia enseña qué reglas lleva la base; mapas, la edición desde QGIS. Metodología: la común, con persistencia. EJ-N1.12.
- **T-N1.4.4 Rechazar: excepción o resultado** (esencial; la variante de fábrica, opcional; sin pregunta propia: comparte la n.º 6). ARQ §3.8. La variante de fábrica, `LAB/Variantes/FabricaYResultado/` [E1: `ls`], es opcional: el compromiso no la necesita (`P:01_PLAN-CUERPO.md:L178`).
- **Guías.** ¿Esta regla vale siempre o sólo antes de una acción? (ARQ §3.7). ¿Qué no es una regla de negocio? ¿Qué pasa con la regla cuando el tramo entra por QGIS?

### U-N1.5 Application: el caso de uso y su prueba

**Foco:** A · E1, E2 · C1. **Objetivo:** implementar `AltaDeTramo` con un repositorio como puerto y probar su regla sin base ni pantalla. **Prerrequisitos:** U-N1.3, U-N1.4; historia de la T2. **Nivel:** esencial (`P:01_PLAN-CUERPO.md:L230`). **Evaluación:** punto 2 de la definición de terminado, «regla en la capa de aplicación con pruebas unitarias» (`P:02_PLAN-ANEXOS.md:L239`) [E2]; verla en rojo antes que en verde es criterio de esta comisión.

- **T-N1.5.1 Caso de uso, command, query, handler** (esencial; n.º 7, apoyo Command/Query). ARQ §4.1 a §4.3 [E2]. No es CQRS (§4.8) ni MediatR (§4.9). EJ-N1.13.
- **T-N1.5.2 Repositorio como puerto** (esencial; la salvedad de Martin 2017, opcional; sin pregunta propia: comparte la n.º 3). ARQ §4.4. La salvedad de dónde se declara la interfaz (ARQ L269, Martin 2017 frente a la guía) [E2] es opcional, porque el compromiso no la necesita (`P:01_PLAN-CUERPO.md:L178`); si se da, va como decisión, no como regla. EJ-N1.13.
- **T-N1.5.3 Probar la regla sin base** (esencial; n.º 8). «con un Repository falso escrito en el proyecto de pruebas» (ARQ L1262) [E2]; capturas L11 y L12. No es la prueba de integración (testing). EJ-N1.5, EJ-N1.13.
- **T-N1.5.4 Un caso de uso con dos entidades** (esencial; sin pregunta propia: n.º 7). `RegistrarPedido` (ARQ §4.10) como modelo del alta de un bacheo (E2). EJ-N1.16.
- **Guías.** ¿Qué parte de la historia es la regla y cuál la pantalla? ¿Dónde se confirma la escritura? (ARQ §4.11).

### U-N1.6 Estructura física: proyectos, referencias y cómo se hacen cumplir

**Foco:** A · E1 · C2. **Objetivo:** armar el esqueleto de la T5 con un proyecto por capa y la tabla de referencias permitidas, y detectar una referencia prohibida. **Prerrequisitos:** U-N1.2 a U-N1.5. **Nivel:** esencial el esqueleto (T5, `P:01_PLAN-CUERPO.md:L341`) y esencial la prueba de arquitectura (sección 5). **Evaluación:** punto 4 de la definición de terminado («el sistema levanta desde cero»), con el tema de entorno.

- **T-N1.6.1 Árbol de la solución y referencias permitidas** (esencial; n.º 9). ARQ §8.1 y §8.3 (L2409-L2424) [E2]; captura L23; transitividad. EJ-N1.6, EJ-N1.11.
- **T-N1.6.2 Carpetas frente a proyectos** (esencial; la prueba de arquitectura, esencial; sin pregunta propia: comparte la n.º 9). Las referencias entre proyectos hacen cumplir la regla al compilar, las carpetas no: «Solo las referencias entre proyectos la hacen cumplir» (ARQ L2405) [E2]; pero no impiden agregar una referencia prohibida: eso lo detecta la prueba de arquitectura (T-N5.7.3). La guía [7] organiza eShopOnWeb «into projects» (R6 §3) [E2 vía R6]. Contraste: Lab-E2E usa carpetas vigiladas con `ArquitecturaTests`, por su regla «un proyecto por aplicación» (`LE/docs/adr/0003-capas.md:L16` en `1f02f40`) [E1], que no rige acá. EJ-N1.8.
- **T-N1.6.3 `Contracts` y cliente remoto** (esencial en la variante de los ejemplos, K-I.1; en N1, sin fuente; el ADR del proyecto fija la suya; pregunta de `Contracts` en 2.2). ARQ §8.5 y §6.3: `Contracts` aparece «cuando aparece el primer cliente .NET que consume la API» (L2448) [E2]. En esa variante el panel consume la API (sección 6) y es un cliente remoto (ARQ L2420).
- **Guías.** ¿Qué referencia del esqueleto sobra? ¿Qué cambia si mañana se suma una app de captura sin conexión (C2)?

### U-N1.7 Decidir y dejar constancia: escalera, ADR y dependencias externas

**Foco:** A, con B · E1, E7 · C1, C3. **Objetivo:** escribir el ADR de la estructura y la ficha de un paquete que se quiere sumar, con versión, licencia y vulnerabilidades. **Prerrequisitos:** ADR: U-N1.2; ficha de paquete: U-N1.6. **Nivel:** esencial: ADR en la T3, a las 32 h (`P:02_PLAN-ANEXOS.md:L386`; `P:01_PLAN-CUERPO.md:L339`); versiones fijadas en la T5 (L341). **Evaluación:** ADR revisado por un compañero (punto 4); ficha de dependencia.

- **T-N1.7.1 Escalera de opciones** (esencial; n.º 10). ARQ §9.2 y §9.3 (L2473-L2490) [E2]: se sube un escalón «cuando aparece la señal, y no antes». No es sobreingeniería.
- **T-N1.7.2 ADR** (esencial; sin pregunta propia: comparte la n.º 10). «Documento breve con una decisión de diseño propia, su contexto, alternativas y consecuencias; no abarca las decisiones fijadas por el organismo» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L65`) [E2]. Caso para el ADR de la T3: ¿el panel usa `Application` en el mismo proceso o consume la API? El criterio es ARQ L2424, con las dos variantes (K-I.1); decide el ADR del proyecto. Plantilla existente fuera del tema: `LD/Guides/Metodologia-Entorno-Desarrollo/Examples/N7-compuertas-y-gobierno/04-descongelamiento-controlado/ADR-plantilla-entorno.md` [E1: `find`]; ADR 0003 de Lab-E2E como modelo breve. Metodología: con B, es el ADR de la T3. EJ-N1.15.
- **T-N1.7.3 Evaluar un paquete NuGet** (esencial; Central Package Management, opcional; n.º 11). ARQ §9.4 y captura L24 [E1, salida registrada]. No es «el más descargado». Caso que enseña: MediatR desde 13.0.0 y AutoMapper desde 15.0.0 pasan a RPL-1.5 o comercial (ARQ L2722-L2723); la comunitaria es «No disponible para agencias de gobierno» (L2724) [E1: `sed -n`], motivo para el organismo. Si RPL-1.5 es licencia abierta: SIN VERIFICAR. El Plan pide código abierto «Sin excepciones» para «lenguaje, marco de trabajo y librería de mapa» (`P:01_PLAN-CUERPO.md:L221`) [E2], no para todo paquete. Central Package Management y paquetes privados (`TST` §4, L104-L119): opcional. EJ-N1.9.
- **Guías.** ¿Qué decisión no es nuestra y no va en un ADR? ¿Qué mirarías antes de agregar un paquete?

### U-N1.8 Estilos que el proyecto no necesita todavía

**Foco:** A · sin escenario propio (entran como «qué no es» de U-N1.2 y U-N1.5). **Objetivo:** reconocer Vertical Slice, Modular Monolith, CQRS, microservicios, Event-Driven y DDD estratégico, y decir qué señal los justificaría. **Prerrequisitos:** U-N1.7. **Nivel:** opcional: el Plan no los necesita, ni como prerrequisito (`N10` §5.4). **Evaluación:** ninguna en el compromiso.

- Contenidos: `TAQ` §3 (L150-L224) y §4.1 (L227); `LD/Guides/Dot-NET-Arquitectura-Guide/Microservicios-Guide.md` [E1: `ls`]. Sin ejemplo A CONSTRUIR.
- **Guías.** ¿Qué señal tendría que aparecer para subir a uno de estos estilos? ¿Qué capa de ese estilo sólo reenviaría hoy? Las dos salen del criterio de ARQ §9.3: se sube «cuando el escalón actual obliga a repetir una regla o a romper un contrato; es sobreingeniería cuando una capa solo reenvía» (L2488) [E2].

## 4. Ejemplos

Estados de `N10` §6. Rutas comprobadas con `ls` el 2026-12-06 [E1]. «Salida registrada» quiere decir que la guía de origen guardó la ejecución (`N10` §6.2); no se reejecutó nada. Un existente sin salida cuenta como A CONSTRUIR hasta capturarla con SDK fijo en contenedor (G2); lo ILUSTRATIVO nunca es resultado. «Aporte al caso»: cómo alimenta el caso conducido Relevamiento-Tramos-Viales-V1 (E1 → E2).

### 4.1 Existentes

| Id | Tema | Tipo | Estado y ruta | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- |
| EJ-N1.1 | T-N1.1.2 | puntual | salida registrada: `LAB/capturas/L02-dos-proyectos.txt`, `L03-using-sin-referencia.txt`, `L04-ciclo-compilar.txt` | E1 | Concepto previo al esqueleto |
| EJ-N1.2 | T-N1.3.1 | puntual | sin salida registrada («Compilado sin captura», ARQ L299), A CONSTRUIR para G2: `LAB/Conceptos-DI/Paso0`, `Paso1`, `Paso2` | — | DI aislada, antes del dominio |
| EJ-N1.3 | T-N1.3.2 | puntual | `[Compilado: … l. 14–18]` (ARQ §2.5): `LAB/MyProject/src/Backend/MyProject.WebAPI/Program.cs`; `…/MyProject.Infrastructure/DependencyInjection.cs` | E1 | Modelo del composition root |
| EJ-N1.4 | T-N1.4.1 | puntual | salida registrada: `LAB/capturas/L09-domain.txt`, `L10-setter-privado.txt` | — | Modelo de la Entity |
| EJ-N1.5 | T-N1.5.3 | puntual | salida registrada: `LAB/capturas/L11-tests.txt`, `L12-regresion.txt`; `LAB/MyProject/tests/Backend/` | — | Modelo de la prueba sin base |
| EJ-N1.6 | T-N1.6.1 | puntual | salida registrada: `LAB/capturas/L23-estructura.txt` | — | Modelo del árbol |
| EJ-N1.7 | T-N1.3.2 | puntual | código sin salida registrada: `LE/src/MovilidadUrbana.Web/Application/DependencyInjection.cs` («Lo invoca cada punto de composición: la web y la API», L7) | — | Insumo de la decisión K-I.1 (sección 6) |
| EJ-N1.8 | T-N1.6.2 | contraste | sólo en el remoto: `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` y `docs/adr/0003-capas.md` bajo `LE/`, en `1f02f40` (`git ls-tree`), no en el árbol local (`ls`) [E1] | — | «Qué no es» de las capas como carpetas |
| EJ-N1.9 | T-N1.7.3 | puntual | salida registrada: `LAB/capturas/L24-evaluar-dependencia.txt` | — | Ficha de dependencia |
| EJ-N1.10 | T-N1.2.2 (U-N1.2) | referencia externa | archivado, .NET 8 (R6 §3.5): https://github.com/dotnet-architecture/eShopOnWeb (consultado por R6, 2026-12-06) | — | Sólo lectura conceptual; no se copia |

### 4.2 A CONSTRUIR

| Id | Tema | Tipo | Qué demuestra | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- |
| EJ-N1.11 | T-N1.6.1 (U-N1.2) | puntual | La regla por compilación: esqueleto `Tramos.Domain`, `.Application`, `.Infrastructure`, `.WebAPI`, `.Panel` con la tabla de referencias de ARQ §8.3 | E1 | Base de todo el caso |
| EJ-N1.12 | T-N1.4.2 | puntual | Entity `Tramo` con superficie y una regla del diccionario v1 (T3, `P:01_PLAN-CUERPO.md:L339`); mientras no exista, el código de 10 caracteres de `S:03_DOMINIO.md:L57` como ILUSTRATIVO; el estado «tramo incompleto» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L83`); datos sintéticos | E1, C4 | Fila del tramo que usa E2 |
| EJ-N1.13 | T-N1.5.3 | puntual | `AltaDeTramo` con `ITramoRepository` falso; la prueba de la regla en verde (punto 2 de la definición de terminado) y, como criterio de esta comisión, vista antes en rojo | E1 | Punto 2 de la definición de terminado |
| EJ-N1.14 | T-N1.3.3 | puntual | `AddApplication` con lifetimes justificados en el composition root; ningún cliente referencia `Infrastructure` (ARQ L2421, L2424) [E2]. Desbloqueado en la variante de los ejemplos (K-I.1) | E1 | Una regla, registrada donde decide K-I.1 |
| EJ-N1.15 | T-N1.7.2 | puntual | ADR «capas como proyectos» del caso, con la alternativa de ADR 0003 descartada | E1, E7 | Entregable de la T3 |
| EJ-N1.16 | U-N1.5 con desarrollo tradicional y SDD | integración | `AltaDeTramo` con B y con C sobre el mismo esqueleto; el bacheo, como extensión (K-NI.1); E2 entra como cambio por la spec. Demostraría F5 | E1, E7 | Integración demostrativa ID-2, con EJ-N8.10 (`ART` §7) |
## 5. Evaluación y nivel

**Nivel.** Mide lo que el proyecto necesita, no la dificultad. *Esencial:* lo necesita el compromiso de 60 h (`P:01_PLAN-CUERPO.md:L178`) o es fundamento que el Plan exige (`L229-L230`) [E2]; *complementario:* lo necesitan los Bloques 1 y 2; *opcional:* el Bloque 3, o el Plan no lo necesita. Todas las unidades son esenciales salvo U-N1.8; son opcionales T-N1.2.3, la variante de fábrica de T-N1.4.4, la salvedad de Martin 2017 de T-N1.5.2 y Central Package Management. La prueba de arquitectura es esencial: la T4 mide la mantenibilidad por la «dirección de dependencias entre capas […] con pruebas en verde» (`FPT:L623-L625`) [E2]; donde el índice del Plan y la fuente primaria difieren, manda la primaria.

**Evaluación.** Se ancla a la definición de terminado: «1) criterios de aceptación demostrados ante un compañero; 2) regla en la capa de aplicación con pruebas unitarias; …» (`P:02_PLAN-ANEXOS.md:L239`) [E2]; que los tutores evalúen con ella es pregunta abierta del piloto. U-N1.2, U-N1.4 y U-N1.5 ejercitan el punto 2; U-N1.6 y U-N1.7, el punto 4; el resto, la identificación y el ejercicio de su ficha. Se suma la **prueba de identificación**: dada la pregunta identificadora, el novel nombra el concepto y su vecino (criterio de esta comisión [C], funda una pregunta al piloto).

## 6. Relación con otros temas

Hermanos en `ARTIFACTs/Temas/`. La última columna compara con el mapa de dependencias (`MAPA` §3).

| Sentido | Con | Qué | Frente al mapa |
| --- | --- | --- | --- |
| Toma | `07-Desarrollo-Tradicional-Scrum.md` | Historias «dado, cuando, entonces», modelo de dominio (T2) y la regla del tramo, del diccionario v1 (`P:01_PLAN-CUERPO.md:L339`; `P:02_PLAN-ANEXOS.md:L206`) | Igual |
| Toma | `10-Metodo-Preguntas-Forma-Y-Produccion.md` | Plantilla, fichas, nivel y marcas | Igual |
| Toma | SigmaVial (`S:`), directamente | El formato del código de ruta y de tramo (`S:03_DOMINIO.md:L52-L57`), sólo ILUSTRATIVO mientras no exista el diccionario | **Diferencia declarada:** se toma de la fuente, sin esperar al tema de desarrollo tradicional |
| Toma | `06-Entorno-Contenedores-Git-CICD.md` | Contenedor para que el esqueleto «levante desde cero» (punto 4) | **Diferencia declarada:** el mapa no traza esta flecha; afecta sólo la evaluación de U-N1.6 |
| Toma | `05-Testing-Variantes-Y-Criterios.md` | La prueba de arquitectura (T-N5.7.3; K-I.2) | — |
| Entrega | `02-Persistencia-Y-Esquema-Versionado.md` | Entities y puertos (`ITramoRepository`), lugar de `Infrastructure`; la pregunta de qué reglas viven en la base (`P:01_PLAN-CUERPO.md:L237`) | Igual |
| Entrega | `09-Mapas-Y-GIS.md` | El tramo incompleto que deja QGIS (`P:05_GLOSARIO-Y-REFERENCIAS.md:L81-L83`), como límite de la regla de `Domain`; el puerto para aislar el mapa | **Diferencia declarada:** el mapa no traza esta flecha |
| Entrega | `03-Web-API-Identidad-Y-Autorizacion.md`, `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` | Casos de uso, inyección y la regla de quién referencia a quién; K-I.1 | Igual |
| Entrega | `05-Testing-Variantes-Y-Criterios.md` | Las unitarias de la regla abren aquí (R6 §3.4) | Igual |
| Entrega | `08-Desarrollo-Asistido-IA-SDD.md` | La arquitectura que C construye y la tabla de referencias como restricción | Igual |
| Entrega | caso de estudio (`ART` §7) | EJ-N1.16, en ID-2 | Igual |

**K-I.1 (`ART` §4.4): en los ejemplos del temario el panel consume la API** por loopback, con su cookie; decisión del temario, no del proyecto. El Plan dice reglas «compartidas por panel y API» (`P:01_PLAN-CUERPO.md:L230`) y «cada caso de uso se expone y se prueba antes de su pantalla» (L232); la T3 pide «justificar la plataforma con fuentes oficiales y ADR» (L339). ARQ admite el uso en el proceso sólo si el panel es «el único» cliente (L2424, nota 2); con API propia, esa condición no se cumple (`KB-PANEL:L149`) [E2]. En esa variante `Contracts` (T-N1.6.3) es esencial y EJ-N1.14 se desbloquea; si el ADR de la T3 elige el panel en el proceso, vuelven al nivel del núcleo.

## 7. Insumos para la segunda instancia

1. **Prioridad 1.** Guía temática de U-N1.1 a U-N1.7 con la plantilla de `N10` §4, sobre ARQ, cambiando el caso conducido por el tramo; ARQ ya está en la forma de preguntas que pide F7 («Respuesta:» tras cada título, L168, L439, L2405), con salidas registradas en `LAB/capturas/` y SDK fijo (L13); guía de C# con el inventario de `TST` §2.2 (A CONSTRUIR); EJ-N1.11 a EJ-N1.13 con salida capturada y SDK fijo en contenedor; capturar la salida de `Conceptos-DI` (EJ-N1.2).
2. **Prioridad 1.** Escribir la pregunta propia de T-N1.2.2 y de los demás temas «sin pregunta propia» (o justificar la fusión); completar el «qué no es» donde falte.
3. **Prioridad 2.** Actualizar el clon de Lab-E2E antes de citar EJ-N1.8; construir EJ-N1.14 y EJ-N1.15; verificar si RPL-1.5 es licencia abierta (SIN VERIFICAR).
4. **Prioridad 3.** EJ-N1.16 (ID-2, PdC-6).

## 8. Fuentes y diferencias entre el núcleo y el artefacto

**Siglas.** Raíz `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. `P:` = índices del Plan de Trabajo (`GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/`); `S:` = índices de SigmaVial (`GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/indexes/`); `LD/` = `LAB/Lab-Documentos/Lab-Documentos/` (HEAD `19fa5b9`); `ARQ` = `LD/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` y `LAB/` = su laboratorio, `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`; `OEP/` = `LD/Guides/Arquitectura/Organizacion-Estilo-Patrones-Codigo/`; `LE/` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/` (clon local en `59399ba`); `TAQ`, `TST` = `CT/INPUTs/Temarios-Arquitectura-En-Dot-Net.md` y `CT/INPUTs/Temario-Stack-Dot-NET.md`; `001` = evidencia 001 del expediente; `MAPA` = `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md`; `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`; `FPT` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md`, fuente primaria del Plan; `KB/` = `IA/IA.Knowledge.Base/Knowledges/`; `KB-PANEL` = `KB/Knowledge-Template-Blazor-Interactive-Server-Panel-De-Control.md`; `KB-MESA` = `KB/Knowledge-Mesa-De-Expertos-A-Pedido.md`; `R1`, `R2`, `R6` = relevamientos de la mesa.

| Fuente | Qué sostiene |
| --- | --- |
| `001:L15`, `L29-L34` | Lector novel (F2), foco A |
| `MAPA` §1-§5 (`MAPA:L94`, C# en este núcleo); `N10` §3.2, §4, §5, §6 (`N10:L88-L89`, `L209-L213`) | Marco, forma, ficha de tema, nivel y marcas |
| `P:01_PLAN-CUERPO.md:L178`, `L221`, `L229-L237`, `L338-L341`, `L386` | Alcance, código abierto, stack, T2, T3, T5, incrementos |
| `P:02_PLAN-ANEXOS.md:L206`, `L239`, `L386`; `P:05_GLOSARIO-Y-REFERENCIAS.md:L65`, `L81`, `L83`, `L198`; `P:00_MASTER-INDEX.md:L91` | Rechazo según el diccionario, definición de terminado, ADR, cuenta de técnico y tramo incompleto, referencia [7], organismo |
| `FPT:L623-L625` | Prueba de arquitectura esencial (K-I.2) |
| `S:03_DOMINIO.md:L52-L57` | Formato de ruta y de tramo, como ejemplo ILUSTRATIVO |
| ARQ (GUIA-NET-ARQ 2.5.0) y `LAB/`; en particular L13, L150, L544-L548, L1034, L2405-L2424, L2448, L2488, L2701-L2724 | Contenidos y ejemplos existentes de U-N1.1 a U-N1.7; conceptos de apoyo; correspondencia de capas |
| `OEP/README.md:L93`; `OEP/30-Organizacion-Interna/README.md:L28`; `OEP/99-Anexos/Referencias.md:L41` | El «estándar de Microsoft» (T-N1.2.2) |
| `LE/src/MovilidadUrbana.Web/Application/DependencyInjection.cs:L7`; `LE` @ `1f02f40` (ADR 0003, `ArquitecturaTests`) | Carpetas frente a proyectos; K-I.1 |
| `TAQ` §1-§5; `TST` §2-§4 | Inventario de temas de referencia |
| R1 §3; R2 §3; R6 §3 (§3.3 y §3.5: partición de Microsoft y de eShopOnWeb) | Relevamiento |
| https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core (2026-12-06): «.NET 10 \| November 11, 2025 \| … \| LTS \| Active \| November 14, 2028» | T-N1.1.1. El soporte que da el Plan (`L229`, «hasta el 14/11/2028») coincide con ARQ (L2717) y con esta página |
| https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview (URL canónica, 2026-12-06): «Scoped services aren't injected into singletons.» | T-N1.3.3 |

**Diferencias entre el núcleo y el artefacto** (manda el artefacto, posterior y verificado): (1) prueba de arquitectura: opcional → esencial (K-I.2); (2) T-N1.6.3: sin fuente → esencial en la variante de los ejemplos (K-I.1); (3) EJ-N1.14: bloqueado → desbloqueado en esa variante; (4) U-N1.7: U-N1.6 → U-N1.2 (ADR) y U-N1.6 (ficha); (5) EJ-N1.10 en T-N1.2.2; (6) «sin pregunta propia» del artefacto donde el núcleo daba número, con la compartida; T-N1.2.3 y T-N1.4.3, con la pregunta del artefacto; (7) EJ-N1.16: `AltaDeTramo` (E1), no el bacheo (K-NI.1).
