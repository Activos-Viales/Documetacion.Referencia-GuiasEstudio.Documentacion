| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N1 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera (L1-L16); §2.2 (fila «Diseño de una norma o decisión»); §3.2 (convenciones que no se rompen); §3.3 (filtros de juicio). `Rule-Escalas-De-Juicio` §3.3 (clase de ancla) y §3.4 (reglas de anclaje). Base: IA.Knowledge.Base @ 4947314 (`git log -1`, 2026-12-06) |
| Lo que cargué de ellas | Clase «diseño de una norma o decisión»: las comisiones citan fuentes externas con autor o URL y no inventan cláusulas (§2.2); todo hallazgo declara su clase de ancla y un `C` sólo funda una pregunta (§3.2); un hallazgo heredado de un informe entra como `C` hasta abrir su fuente (`Escalas` §3.4, regla 4), por eso abrí la guía, el Plan y el código antes de citar; «caso que funciona antes que diseño» (§3.3): la guía de arquitectura de LD es el caso que funciona y el núcleo la adapta, no la reemplaza |

# N1 — Arquitectura Clean en .NET y gestión de dependencias

**Siglas de anclas.** Raíz `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`; `IN/` = `CT/INPUTs/`; `TAQ` = `IN/Temarios-Arquitectura-En-Dot-Net.md`; `TST` = `IN/Temario-Stack-Dot-NET.md`; `MAPA` = `CT/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md`; `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`; `001`, `002` = evidencia 001 y actuación 002 del expediente 0001; `P:` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/`; `S:` = `GROUPs/Activo-Viales/Documentacion-Relevamiento/Documentacion-Relevamiento.SigmaVial/Documentacion-Relevamiento.SigmaVial.Documentacion/ia-db/indexes/`; `LD/` = `LAB/Lab-Documentos/Lab-Documentos/` (HEAD `19fa5b9`); `ARQ` = `LD/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`; `LAB/` = `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`; `OEP/` = `LD/Guides/Arquitectura/Organizacion-Estilo-Patrones-Codigo/`; `LE/` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/` (clon local en `59399ba`). Clases de ancla entre corchetes: [E1] comando con salida, [E2] cita con archivo y línea, [E3] contraejemplo, [E4] regla o restricción del folio 002, [C] conjetura.

## Índice

1. [Propósito y alcance del núcleo](#1-propósito-y-alcance-del-núcleo)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas)
4. [Plan de unidades](#4-plan-de-unidades)
5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos)
6. [Dependencias](#6-dependencias)
7. [Contradicciones asignadas](#7-contradicciones-asignadas)
8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia)
9. [Fuentes](#9-fuentes)
10. [Lo que revisé y está bien](#10-lo-que-revisé-y-está-bien)
11. [Control de cambios](#11-control-de-cambios)

## 1. Propósito y alcance del núcleo

### 1.1 Foco y relación con los tres focos

N1 es el foco A de F5: «Arquitecturas de dependencias clean en .NET del estandar de microsoft» (`001:L29`) [E2]. Los focos B y C piden desarrollar «el estandar de arquitectura .NET» bajo cada metodología (`001:L31-L34`) [E2]: **N1 es el objeto común** que N7 (B) y N8 (C) construyen de dos maneras (MAPA §2, N1, «Por qué»). Por eso cada unidad trae una fila de metodología con B y con C (§4).

### 1.2 Capacidades del proyecto que cubre

| Capacidad (R1 §3) | Ancla en el Plan | Cobertura en N1 |
| --- | --- | --- |
| 1. C# sobre .NET 10 y arquitectura limpia, reglas «probadas sin base ni pantalla, compartidas por panel y API» | `P:01_PLAN-CUERPO.md:L229-L230` [E2] | Completa: U-N1.0 (C#) y U-N1.1 a U-N1.6 |
| 12. Modelado de dominio y ADR | `P:01_PLAN-CUERPO.md:L338-L339` [E2] | Parcial: Entity y regla (U-N1.4), ADR (U-N1.7); diccionario y catálogo van a N2 y N7 |
| 15. Licencias de código abierto | `P:01_PLAN-CUERPO.md:L221` («Sin excepciones») [E2] | Parcial: evaluar la licencia de un paquete (U-N1.7) |
| 10. Unitarias de las reglas | `P:01_PLAN-CUERPO.md:L237` [E2] | Abre acá (U-N1.5); el resto, N5 |

El Plan nombra la fuente de su arquitectura: la referencia [7] es «Microsoft Learn, arquitecturas web comunes, "Arquitectura limpia"» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L198`) [E2], y la T3 pide «Capas según [7] (dominio, aplicación, infraestructura, API, panel)» con ADR (`P:01_PLAN-CUERPO.md:L339`) [E2].

### 1.3 Escenarios, contextos y actores

- **Escenarios.** E1 (alta de tramo con superficie, consulta de sólo lectura) es el caso conducido del núcleo (`N10` §3.5); E2 (alta de bacheo) reusa la misma estructura; E7 recibe a N1 como objeto (MAPA §1.1).
- **Contextos.** C1 (B o C sobre la misma arquitectura); C2 (la misma capa `Application` para panel, API y un cliente futuro sin conexión); C3 (nivel, §4); C4 (la superficie, el único contexto que cambia el cálculo, es una regla de `Domain`).
- **Actores.** Lector: desarrollador «que recien comienza» (`001:L15`, F2) [E2], practicante de la Tecnicatura en Programación, perfiles A, B y C (MAPA §1.3). El organismo, por su parte, no tiene personal en .NET (`P:00_MASTER-INDEX.md:L91`): eso habla del organismo, no del nivel del lector. Evaluadores: tutores. Usuario de los ejemplos: perfil de carga.

### 1.4 Fuera del núcleo

EF Core y migraciones (N2); endpoints, OpenAPI e identidad (N3); componentes Blazor (N4); pruebas de integración y E2E (N5); contenedores y CI (N6); proceso, historias y Scrum (N7); el ciclo SDD (N8); geometría (N9). Microservicios, CQRS y Event-Driven entran sólo como «qué no es» y opcional (U-N1.8).

## 2. Voces de la comisión

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-NET | La secuencia de ARQ (referencia → regla de dependencia → DI → Domain → Application → estructura → criterio), que ya tiene laboratorio con salidas registradas (ARQ Anexo A, L2640) [E2]; la lectura de K1 por la referencia [7] del Plan | Que las pruebas de arquitectura se enseñen como esenciales si las capas son proyectos: el compilador ya hace cumplir la regla (ARQ §8.2, L2405) [E2] |
| V-ACA | Nivel por el Plan (`N10` §5.4); limitar el C# a lo que ARQ define en su primer uso (ARQ §0.2, L55) [E2]; la pregunta identificadora por concepto | Que N1 asuma «C# desde cero»: ARQ lo excluye (L51) [E2] y no hay otra guía en LD (R2 §3, fila «Plataforma .NET») |
| V-QA | La prueba de la regla sin base como criterio de evaluación (DoD punto 2, `P:02_PLAN-ANEXOS.md:L239`) [E2]; el contraste de Lab-E2E, donde una prueba suple al compilador | Que los ejemplos queden en «tienda de productos»: el caso conducido es el tramo (`N10` §3.5) [E4 por decisión de N10] |

**Desacuerdos y resolución.**
1. *Pruebas de arquitectura (V-NET contra V-QA).* Se resuelve con K2 (§7): las capas son proyectos, y la prueba de arquitectura queda como tema de contraste, nivel opcional. V-QA conserva el ejemplo de Lab-E2E como «qué no es».
2. *C# desde cero (V-ACA contra V-NET).* U-N1.1 enseña sólo el C# que la arquitectura usa; el resto del C# que el Plan exige (`P:01_PLAN-CUERPO.md:L229`) va en U-N1.0, dentro del núcleo, con material A CONSTRUIR (§8), porque MAPA asigna el C# a N1 («.NET, C#, inyección de dependencias y ciclos de vida», `MAPA:L94`) y «un fundamento que el Plan exige nunca va como opcional» (`N10:L213`) [E2]. Lo que V-ACA objetó se conserva: ARQ no enseña C# desde cero (L51), por eso el material no existe.
3. *Dominio del ejemplo (V-QA contra V-NET).* Los dos: ARQ queda como ejemplo existente del concepto, y el tramo como ejemplo A CONSTRUIR del caso conducido. Se copia el patrón, no el dominio (MAPA §5, riesgo 5).

## 3. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TD
  CS[C# que el proyecto exige] --> P
  P[Proyecto, solución, referencia] -->|la referencia es una flecha| RD[Regla de dependencia]
  RD -->|el centro no conoce el borde| INV[Inversión de dependencias: interfaz adentro]
  INV -->|alguien elige la implementación| CR[Composition root y contenedor DI]
  CR --> CV[Ciclo de vida: Singleton, Scoped, Transient]
  RD --> DOM[Domain: Entity, Value Object, regla]
  DOM --> APP[Application: caso de uso, handler, repositorio como puerto]
  DOM -.->|N2: parte de las reglas vive en la base| BD[Reglas en la base]
  APP -->|repositorio falso| UT[Prueba de la regla sin base ni pantalla]
  RD --> EST[Estructura física: proyectos, referencias permitidas]
  EST --> DEC[Criterio: escalera de opciones, ADR, evaluar un paquete]
  APP -.->|N2| INF[Infrastructure]
  APP -.->|N3, N4| BOR[API y panel]
```

**Cadena de preguntas**, de lo general a lo particular. Cada respuesta entrega el artefacto que la siguiente necesita (`N10` §3.2, condición 3).

| # | Pregunta que identifica | Concepto | Qué no es | Artefacto |
| --- | --- | --- | --- | --- |
| 1 | ¿Qué le permite a un proyecto usar los tipos de otro? | Referencia de proyecto | No es el `using`: sin referencia, el `using` no compila (ARQ §1.4; captura L03) | Solución con dos proyectos |
| 2 | ¿Hacia dónde puede apuntar esa flecha sin que el negocio dependa de la base? | Regla de dependencia | No es una ubicación en disco: los proyectos son hermanos (ARQ L260) | Diagrama de referencias |
| 3 | ¿Cómo guarda el dominio un tramo si no puede nombrar la base? | Inversión de dependencias | No es la inyección: es la decisión de dónde se declara la interfaz (ARQ L256-L257) | `ITramoRepository` adentro |
| 4 | ¿Quién decide qué implementación recibe cada interfaz? | Composition root | No es cualquier clase con `new`: es un solo lugar, cerca del arranque (ARQ L258) | `Program.cs` con los registros |
| 5 | ¿Cuánto dura lo que entrega el contenedor? | Ciclo de vida | No es una preferencia de estilo: un Scoped dentro de un Singleton rompe la sesión (ARQ L467) | Registro con su lifetime |
| 6 | ¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía? | Entity y regla de negocio | No es la fila de la tabla (ARQ §5.4); tampoco el único guardián de la regla: parte de las reglas vive en la base (`P:01_PLAN-CUERPO.md:L237`) | `Tramo` con una regla del diccionario |
| 7 | ¿Qué quiere hacer el usuario de carga? | Caso de uso (command y handler) | No es el endpoint ni la página | `AltaDeTramo` |
| 8 | ¿Cómo sé que la regla vale sin levantar base ni pantalla? | Prueba unitaria con repositorio falso | No es la prueba de integración (N5) | Prueba en verde |
| 9 | ¿Por qué la WebAPI puede usar tipos de `Domain` sin referenciarlo? | Transitividad de las referencias | No es una violación de la regla: en el laboratorio es deseado, y si un proyecto no debe ver lo que ven sus referencias, MSBuild permite desactivarla (ARQ §8.2, L2407) [E2] | Tabla de referencias permitidas, con lo que llega por transitividad |
| 10 | ¿Cuánta estructura necesita este problema, y dónde queda la decisión? | Escalera de opciones y ADR | No es «siempre cuatro proyectos» (ARQ §9.3) | ADR de la T3 |
| 11 | ¿Puedo sumar este paquete al proyecto? | Evaluación de una dependencia | No es «el más descargado»: la licencia puede impedirlo (ARQ L2724) | Ficha de la dependencia |

**Preguntas identificadoras de los conceptos de apoyo.** No encadenan con la serie anterior: cada una cuelga del paso que se indica. Cumplen las condiciones 1 y 2 de `N10` §3.2 (`N10:L88-L89`).

| Concepto | Cuelga de | Pregunta que identifica | Qué no es | Fuente |
| --- | --- | --- | --- | --- |
| LTS y `global.json` | 1 | ¿Con qué versión compila cada integrante del equipo, y hasta cuándo tiene soporte? | No es «la última versión» | ARQ L150, L2701, L2717 [E2] |
| Value Object | 6 | ¿Cómo se representa un dato que vale lo mismo que otro con los mismos datos? | No es una Entity: no tiene identidad | ARQ L548 [E2] |
| Business Rule | 6 | ¿Qué condición seguiría valiendo si el registro se llevara en papel? | No es una exigencia de la base, la pantalla o el protocolo | ARQ §3.2, L544 [E2] |
| Invariant | 6 | ¿Qué regla, si se rompe, hace que el objeto no deba existir? | No es una Precondition, que vale sólo antes de una acción (ARQ §3.7). Un tramo sin código existe en el proyecto como «tramo incompleto» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L83`) | ARQ L545 [E2] |
| Command frente a Query | 7 | ¿El pedido cambia algo o sólo pide datos? | No es CQRS (ARQ §4.8) | ARQ L1034, §4.7 [E2] |
| `Contracts` | 9 | ¿Cómo comparten tipos la API y un cliente .NET sin que el cliente referencie el backend? | No es el documento OpenAPI, que es el contrato de los clientes en otro lenguaje | ARQ §8.5, L2448 [E2] |
| Clean, Hexagonal y Onion | 2 | ¿Con qué otros nombres aparece en la bibliografía la regla de las dependencias hacia el centro? | No es la N-Layer clásica, donde probar la lógica exige una base | R6 §3.1, §3.2. Qué distingue a Hexagonal de Onion: SIN VERIFICAR, la fuente no lo dice |

## 4. Plan de unidades

Cada unidad usa la ficha de `N10` §5.1, y cada tema, la de §5.2: sus campos están en la tabla «Ficha de cada tema», al final de esta sección, que remite a los contenidos de la unidad, a la pregunta, a la metodología y a los ejemplos. El nivel sigue `N10` §5.4 (`N10:L209-L211`), con sus tres grados: esencial si lo necesita el compromiso de 60 h (`P:01_PLAN-CUERPO.md:L178`) o es fundamento que el Plan exige (C# y arquitectura limpia, `L229-L230`) [E2]; complementario si lo necesitan los Bloques 1 y 2; opcional si lo necesita el Bloque 3 o el Plan no lo necesita. El nivel se fija por tema, no sólo por unidad: dentro de una unidad esencial puede haber temas opcionales, y el novel puede saltearlos (MAPA §5, riesgo 7). La evaluación sigue `N10` §5.5: punto de la definición de terminado que ejercita (`P:02_PLAN-ANEXOS.md:L239`) y prueba de identificación.

**Metodología común (C1).** Con **B** (N7), el recorrido parte de una historia «dado, cuando, entonces» de la T2 (`P:01_PLAN-CUERPO.md:L338`) [E2], pasa por el caso de uso y la regla, y cierra con la prueba y el ADR de la T3. Con **C** (N8), el mismo caso de uso parte de una especificación; la tabla de referencias permitidas (ARQ §8.3) va como restricción escrita que el agente debe respetar, y la verificación es la misma: compilar y probar. Qué documento de SDD recibe esa restricción depende de la versión que fije N8 (K7); R6 H1 registra que Spec Kit tiene un paso `/speckit-constitution` [C, heredado de R6: funda la pregunta a N8, no una decisión].

### U-N1.0 El C# que el proyecto exige

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · E1 · C3 |
| Objetivo | Leer y escribir el C# que usan las unidades U-N1.1 a U-N1.5, con el inventario de `TST` §2.2 |
| Prerrequisitos | Ninguno dentro del temario |
| Nivel | Esencial: el Plan exige «C# sobre .NET 10» (`P:01_PLAN-CUERPO.md:L229`) y `N10` lo declara esencial aunque el compromiso no lo nombre (`N10:L209`, `L213`) [E2] |
| Evaluación | Prueba de identificación de `N10` §5.5 por concepto; el resto, A CONSTRUIR con el material |

- **T-N1.0.1 Inventario.** Programación orientada a objetos; clases, interfaces, estructuras y enumeraciones; genéricos y colecciones; delegados, eventos y lambdas; LINQ; `Task`, `async` y `await`; excepciones; métodos de extensión; records y patrones modernos (`TST` §2.2, L25-L34) [E2].
- **T-N1.0.2 Material.** A CONSTRUIR: ARQ deja fuera «la enseñanza de C# desde cero» (L51) [E2] y en LD «No hay guía dedicada sólo a la plataforma» (R2 §3, fila «Plataforma .NET»). Lo que ARQ define en su primer uso (L55) queda en T-N1.1.3.
- **Preguntas guía.** ¿Qué concepto de C# necesita la unidad que sigue? ¿Qué parte de este código es del lenguaje y qué parte es de la arquitectura?

### U-N1.1 Solución, proyecto, referencia y paquete en .NET 10

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · E1 · C3 |
| Objetivo | Crear una solución `.slnx` con dos proyectos, referenciar uno desde otro y explicar con la salida del compilador por qué el `using` solo no alcanza |
| Prerrequisitos | U-N1.0, al menos el C# básico (clase, método, propiedad, terminal) que ARQ supone (L55) |
| Nivel | Esencial (`P:01_PLAN-CUERPO.md:L229`) |
| Evaluación | Prueba de identificación de la pregunta 1; reproduce L02 y L03 |

- **T-N1.1.1 Versión de la plataforma.** Qué es: .NET 10, LTS, soporte hasta el 14-11-2028. Qué resuelve: fijar el SDK con `global.json` para que todos compilen igual (ARQ §1.2). Qué no es: «la última versión»; .NET 8 y 9 terminaron su soporte el 10-11-2026. Fuentes: `P:01_PLAN-CUERPO.md:L229`; ARQ L2717; https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core (2026-12-06) [E2]. Resuelve K3 (§7).
- **T-N1.1.2 Solución, proyecto, referencia, paquete.** Definiciones de ARQ §1.1; la referencia es una flecha con dirección (ARQ L166-L168) [E2]; un ciclo de referencias no compila: MSB4006 (`LAB/capturas/L04-ciclo-compilar.txt`) [E1, salida registrada].
- **T-N1.1.3 El C# que la arquitectura usa.** Interfaces, `record`, constructores privados, `async`/`await`, que ARQ define en su primer uso (L55) [E2]. El resto de `TST` §2.2 (L25-L34) va en U-N1.0.
- **Preguntas guía.** ¿Qué proyecto tiene que compilar primero, y por qué? ¿Cuándo no hace falta un segundo proyecto? (ARQ §9.1, E-A).

### U-N1.2 La regla de dependencia y la arquitectura Clean

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · E1, E2 · C1, C2 |
| Objetivo | Dibujar las referencias de la solución del tramo y señalar cuál violaría la regla, citando la fuente de la regla |
| Prerrequisitos | U-N1.1 |
| Nivel | Esencial (`P:01_PLAN-CUERPO.md:L230`, «Arquitectura limpia») |
| Evaluación | Dado un diagrama con una flecha hacia afuera, la identifica y explica qué se pierde (DoD punto 2) |

- **T-N1.2.1 Regla de dependencia.** «Las dependencias del código fuente apuntan solo hacia adentro» (ARQ L255, citando a Martin 2012) [E2]; en la guía de Microsoft, «dependencies flow toward the innermost circle» (R6 §3, URL de learn.microsoft.com, 2026-12-06) [E2 vía R6].
- **T-N1.2.2 Qué es el «estándar de Microsoft».** La arquitectura Clean del capítulo «Common web application architectures» del e-book de Microsoft, que el Plan cita como [7]; Microsoft la describe sin prescribirla (`OEP/30-Organizacion-Interna/README.md:L28`) [E2]. La regla de dependencia es la de Microsoft; **la partición en capas no**: Microsoft tiene un solo *Application Core* (R6 §3.3) y eShopOnWeb un proyecto `ApplicationCore` (R6 §3.5), mientras que el temario separa `Domain` y `Application`, como ARQ (§8.3, L2413-L2421) y como la T3 del Plan («dominio, aplicación», `P:01_PLAN-CUERPO.md:L339`) [E2]. Esa separación es una adaptación de ARQ y del Plan, y se declara así. Resuelve K1 (§7).

  | Microsoft [7] (R6 §3.3) | eShopOnWeb (R6 §3.5) | ARQ (§8.3) | Plan, T3 (L339) |
  | --- | --- | --- | --- |
  | Application Core: Entities, Aggregates, Interfaces, Domain Services, Specifications…; además, DTOs | `ApplicationCore` | `Domain` (Entities, Value Objects, interfaces de Repository) y `Application` (Use Cases, Handlers) | dominio, aplicación |
  | Infrastructure | `Infrastructure` | `Infrastructure` | infraestructura |
  | UI | `Web`, `PublicApi`, `BlazorAdmin`, `BlazorShared` | `WebAPI`, `Contracts`, clientes | API, panel |

- **T-N1.2.3 Clean, Hexagonal, Onion y N capas** (opcional). El e-book da Hexagonal y Ports-and-Adapters como sinónimos (R6 §3.1); qué no es: la N-Layer clásica, donde probar la lógica exige base (R6 §3.2). Detalle de origen en `OEP` (`TEM-CAPAS`, `OEP/README.md:L93`). El compromiso de 60 h no lo necesita (`P:01_PLAN-CUERPO.md:L178`).
- **T-N1.2.4 Qué se gana y qué se paga.** ARQ §2.6 (L469-L479) [E2].
- **Preguntas guía.** ¿Qué flecha agregarías para que `Domain` guarde un tramo, y por qué no se puede? ¿Cuándo no aplica la regla? (ARQ §9.2, escalón 1).

### U-N1.3 Inversión e inyección de dependencias

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · E1 · C2 |
| Objetivo | Declarar una interfaz en el centro, implementarla afuera y registrarla en el composition root con el ciclo de vida correcto, justificándolo |
| Prerrequisitos | U-N1.2 |
| Nivel | Esencial: el Plan exige arquitectura limpia (`P:01_PLAN-CUERPO.md:L230`), y la DI es el mecanismo con que se cablean sus implementaciones (ARQ L257; R6 §3.2) [E2] |
| Evaluación | Corrige un registro con lifetime equivocado y explica el síntoma |

- **T-N1.3.1 Inversión frente a inyección.** Dos conceptos (ARQ L256-L257) [E2]; `TAQ` §2.4 los pide distinguir (L128) [E2].
- **T-N1.3.2 Composition root.** «a (preferably) unique location…» (Seemann 2011, vía ARQ L258) [E2]; en el laboratorio, la WebAPI nombra `Infrastructure` sólo en `Program.cs` (ARQ §2.5, L437-L441) [E2]. Qué no es: un permiso para llamar a `Infrastructure` desde la UI (R6 §3.2, excepción admitida sólo para el cableado).
- **T-N1.3.3 Ciclos de vida y dependencia cautiva.** Tabla de ARQ L459-L467 [E2]. Microsoft: en desarrollo, el proveedor verifica que «Scoped services aren't injected into singletons» (https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview, URL canónica de la página; `ms.date` 2026-01-26, consultada 2026-12-06) [E2].
- **Preguntas guía.** ¿Qué pasa con el `DbContext` si el handler es Singleton? ¿Dónde vive el registro si hay dos puntos de entrada (panel y API)? Ver K-N1.a (§7).

### U-N1.4 Domain: lo que es verdad del tramo

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · E1, E2 · C4 |
| Objetivo | Escribir la Entity `Tramo` con una regla del diccionario del proyecto, decir qué protege, si vale siempre o sólo antes de una acción, y qué parte de la regla vive en la base |
| Prerrequisitos | U-N1.2; dominio de N7 (T2) |
| Nivel | Esencial (`P:01_PLAN-CUERPO.md:L178`, «tramo con superficie») |
| Evaluación | DoD punto 2; reconoce una Business Rule (ARQ §3.2) |

- **T-N1.4.1 Entity, Value Object, Business Rule, invariante.** ARQ §3.1 a §3.4 (setter privado, captura L10) [E2]. DDD táctico, no estratégico (`TAQ` §4.2).
- **T-N1.4.2 Una regla del dominio vial.** La regla sale del diccionario del proyecto: los datos se rechazan «según el diccionario» (`P:02_PLAN-ANEXOS.md:L206`), y el diccionario v1 lo escriben los practicantes en la T3 (`P:01_PLAN-CUERPO.md:L339`) [E2]; hasta entonces es A CONSTRUIR. Mientras no exista, el formato de SigmaVial sirve sólo como ejemplo ILUSTRATIVO: código de tramo «Ruta + 4 dígitos de orden, 10 caracteres» (`S:03_DOMINIO.md:L57`) y ruta «Código de 6 caracteres» (L52) [E2]. Es comportamiento de un sistema de referencia, no un requisito del proyecto (`Mesa` §3.3, «Comportamiento no es restricción»). Valores de ejemplo sintéticos, nunca de SigmaVial (K22; `N10` §3.4).
- **T-N1.4.3 Qué regla vive en la base, y por qué.** `Domain` no es el único guardián de la regla. La cuenta de técnico de QGIS da de alta tramos y cambia ruta y código escribiendo directo en la base (`P:05_GLOSARIO-Y-REFERENCIAS.md:L81`); un tramo dado de alta así «sin ruta o sin código» queda como «tramo incompleto» «hasta que se completa» (L83); y «parte de las reglas viven en la base» (`P:01_PLAN-CUERPO.md:L237`) [E2]. Por eso el código no es una Invariant del tramo (ARQ L545, §3.7). Qué reglas lleva la base lo enseña N2; la edición desde QGIS, N9.
- **T-N1.4.4 Rechazar: excepción o resultado.** ARQ §3.8. La variante de fábrica, `LAB/Variantes/FabricaYResultado/` [E1: `ls`], es opcional: el compromiso no la necesita (`P:01_PLAN-CUERPO.md:L178`).
- **Preguntas guía.** ¿Esta regla vale siempre o sólo antes de una acción? (ARQ §3.7). ¿Qué no es una regla de negocio? ¿Qué pasa con la regla cuando el tramo entra por QGIS y no por la aplicación?

### U-N1.5 Application: el caso de uso y su prueba

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · E1, E2 · C1 |
| Objetivo | Implementar `AltaDeTramo` con un repositorio como puerto y probar su regla sin base ni pantalla |
| Prerrequisitos | U-N1.3, U-N1.4; historia de N7 |
| Nivel | Esencial (`P:01_PLAN-CUERPO.md:L230`; DoD punto 2) |
| Evaluación | DoD punto 2: «regla en la capa de aplicación con pruebas unitarias» (`P:02_PLAN-ANEXOS.md:L239`) [E2]. Ver la prueba en rojo antes que en verde es criterio de esta comisión, no de la DoD |

- **T-N1.5.1 Caso de uso, command, query, handler.** ARQ §4.1 a §4.3 [E2]. Qué no es: CQRS (ARQ §4.8) ni MediatR (ARQ §4.9).
- **T-N1.5.2 Repositorio como puerto.** ARQ §4.4. La salvedad de dónde se declara la interfaz (ARQ L269, Martin 2017 frente a la guía) [E2] es opcional, porque el compromiso no la necesita (`P:01_PLAN-CUERPO.md:L178`); si se da, va como decisión, no como regla.
- **T-N1.5.3 Probar la regla sin base.** «con un Repository falso escrito en el proyecto de pruebas» (ARQ L1262) [E2]; capturas L11 y L12.
- **T-N1.5.4 Un caso de uso con dos entidades.** `RegistrarPedido` (ARQ §4.10) como modelo del alta de un bacheo sobre un tramo (E2).
- **Preguntas guía.** ¿Qué parte de la historia es la regla y qué parte es la pantalla? ¿Dónde se confirma la escritura? (ARQ §4.11).

### U-N1.6 Estructura física: proyectos, referencias y cómo se hacen cumplir

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · E1 · C2 |
| Objetivo | Armar el esqueleto de la T5 con un proyecto por capa y la tabla de referencias permitidas, y detectar una referencia prohibida |
| Prerrequisitos | U-N1.2 a U-N1.5 |
| Nivel | Esencial el esqueleto (T5, `P:01_PLAN-CUERPO.md:L341`); opcional la prueba de arquitectura (el Plan no la pide) |
| Evaluación | DoD punto 4 («el sistema levanta desde cero») en el esqueleto, junto con N6 |

- **T-N1.6.1 Árbol de la solución y referencias permitidas.** ARQ §8.1 y §8.3 (L2409-L2424) [E2]; captura L23.
- **T-N1.6.2 Carpetas frente a proyectos.** «Solo las referencias entre proyectos la hacen cumplir» (ARQ L2405) [E2]; transitividad (§8.2). Contraste: Lab-E2E pone capas como carpetas y las vigila con `ArquitecturaTests` (ADR 0003). Resuelve K2 (§7).
- **T-N1.6.3 `Contracts` y cliente remoto.** ARQ §8.5 y §6.3: `Contracts` aparece «cuando aparece el primer cliente .NET que consume la API» (L2448) [E2]. Nivel: sin fuente hasta K-N1.a (`N10:L213`). Si el panel consume la API, es un cliente remoto (ARQ L2420) y el tema pasa a esencial, porque el panel está en el compromiso; si el panel usa `Application` en el proceso, el único cliente remoto previsto es el móvil, que el Plan deja al final (K14), y el tema queda opcional.
- **Preguntas guía.** ¿Qué referencia del esqueleto sobra? ¿Qué cambia si mañana se suma una app de captura sin conexión (C2)?

### U-N1.7 Decidir y dejar constancia: escalera, ADR y dependencias externas

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A, con B · E1, E7 · C1, C3 |
| Objetivo | Escribir el ADR de la estructura del proyecto y la ficha de un paquete que se quiere sumar, con versión, licencia y vulnerabilidades |
| Prerrequisitos | U-N1.6 |
| Nivel | Esencial: ADR en la T3, a las 32 h (`P:02_PLAN-ANEXOS.md:L386`; `P:01_PLAN-CUERPO.md:L339`); versiones fijadas en la T5 (L341) |
| Evaluación | ADR revisado por un compañero (DoD punto 4); ficha de dependencia |

- **T-N1.7.1 Escalera de opciones.** ARQ §9.2 y §9.3 (L2473-L2490) [E2]: se sube un escalón «cuando aparece la señal, y no antes». Qué no es: sobreingeniería.
- **T-N1.7.2 ADR.** «Documento breve con una decisión de diseño propia, su contexto, alternativas y consecuencias; no abarca las decisiones fijadas por el organismo» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L65`) [E2]. Plantilla existente fuera del tema: `LD/Guides/Metodologia-Entorno-Desarrollo/Examples/N7-compuertas-y-gobierno/04-descongelamiento-controlado/ADR-plantilla-entorno.md` [E1: `find`]; ADR 0003 de Lab-E2E como modelo breve.
- **T-N1.7.3 Evaluar un paquete NuGet.** ARQ §9.4 y captura L24 [E1, salida registrada]. Caso que enseña: MediatR desde 13.0.0 y AutoMapper desde 15.0.0 pasan a RPL-1.5 o comercial (ARQ L2722-L2723) y la licencia comunitaria «No disponible para agencias de gobierno» (L2724) [E2]; el Plan exige código abierto «Sin excepciones» (`P:01_PLAN-CUERPO.md:L221`) [E2]. Central Package Management y paquetes privados (`TST` §4, L104-L119): opcional.
- **Preguntas guía.** ¿Qué decisión de esta solución no es nuestra y no va en un ADR? ¿Qué mirarías antes de agregar un paquete?

### U-N1.8 Estilos que el proyecto no necesita todavía

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · sin escenario propio: entran como «qué no es» de U-N1.2 y U-N1.5 |
| Objetivo | Reconocer Vertical Slice, Modular Monolith, CQRS, microservicios, Event-Driven y DDD estratégico, y decir qué señal los justificaría |
| Prerrequisitos | U-N1.7 |
| Nivel | Opcional: el Plan no los necesita, ni como prerrequisito (`N10` §5.4) |
| Evaluación | Ninguna en el compromiso |

- Contenidos: `TAQ` §3 (L150-L224) y §4.1 (L227); `LD/Guides/Dot-NET-Arquitectura-Guide/Microservicios-Guide.md` [E1: `ls`]. Sin ejemplo A CONSTRUIR.
- **Preguntas guía.** ¿Qué señal tendría que aparecer para subir a uno de estos estilos? ¿Qué capa de ese estilo sólo reenviaría hoy? Las dos salen del criterio de ARQ §9.3: se sube «cuando el escalón actual obliga a repetir una regla o a romper un contrato; es sobreingeniería cuando una capa solo reenvía» (L2488) [E2].

### Ficha de cada tema

Campos de `N10` §5.2 (`N10:L193-L197`) por remisión. Contenidos: las viñetas de la unidad (qué es, qué no es y fuente). Metodología: la común (C1, al principio de §4), salvo donde se indica. Preguntas: el número de la cadena (§3), «apoyo» si está en la tabla de conceptos de apoyo, y las preguntas guía de la unidad.

| Tema | Nivel | Pregunta identificadora | Metodología | Ejemplos |
| --- | --- | --- | --- | --- |
| T-N1.0.1, T-N1.0.2 | esencial | A CONSTRUIR con el material | común | A CONSTRUIR |
| T-N1.1.1 | esencial | apoyo: LTS y `global.json` | común | — |
| T-N1.1.2 | esencial | 1 | común | EJ-N1.1 |
| T-N1.1.3 | esencial | la de cada concepto de U-N1.0 | común | — |
| T-N1.2.1 | esencial | 2 | común | EJ-N1.11 |
| T-N1.2.2 | esencial | 2 (con la tabla de correspondencia) | común | EJ-N1.10 |
| T-N1.2.3 | opcional | apoyo: Clean, Hexagonal y Onion | común | — |
| T-N1.2.4 | esencial | 2 | común | — |
| T-N1.3.1 | esencial | 3 | común | EJ-N1.2 |
| T-N1.3.2 | esencial | 4 | común | EJ-N1.3, EJ-N1.7 |
| T-N1.3.3 | esencial | 5 | común | EJ-N1.14 |
| T-N1.4.1 | esencial | 6; apoyo: Value Object, Business Rule, Invariant | común | EJ-N1.4 |
| T-N1.4.2 | esencial | 6 | B: la regla sale de la historia y del diccionario; C: de la especificación | EJ-N1.12 |
| T-N1.4.3 | esencial | apoyo: Invariant | común, con N2 | EJ-N1.12 |
| T-N1.4.4 | esencial; la variante de fábrica, opcional | 6 | común | — |
| T-N1.5.1 | esencial | 7; apoyo: Command frente a Query | común | EJ-N1.13 |
| T-N1.5.2 | esencial; la salvedad Martin 2017, opcional | 3 | común | EJ-N1.13 |
| T-N1.5.3 | esencial | 8 | común | EJ-N1.5, EJ-N1.13 |
| T-N1.5.4 | esencial | 7 | común | EJ-N1.16 (propuesta a NI) |
| T-N1.6.1 | esencial | 9 | común | EJ-N1.6, EJ-N1.11 |
| T-N1.6.2 | esencial; la prueba de arquitectura, opcional | 9 | común | EJ-N1.8 |
| T-N1.6.3 | sin fuente hasta K-N1.a | apoyo: `Contracts` | común | — |
| T-N1.7.1 | esencial | 10 | común | — |
| T-N1.7.2 | esencial | 10 | B: ADR de la T3 | EJ-N1.15 |
| T-N1.7.3 | esencial; Central Package Management, opcional | 11 | común | EJ-N1.9 |
| U-N1.8 | opcional | las preguntas guía de la unidad | común | — |

## 5. Tabla consolidada de ejemplos

Estados de `N10` §6. Las rutas existentes se comprobaron con `ls` el 2026-12-06 [E1]. «Salida registrada» quiere decir que la guía de origen guardó la ejecución (`N10` §6.2); no se volvió a ejecutar nada. Aporte al caso: cómo alimenta el caso conducido Relevamiento-Tramos-Viales-V1 (E1 → E2).

| Id | Tema | Tipo | Estado | Ruta o descripción | Esc. | Aporte al caso |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N1.1 | T-N1.1.2 | puntual | existente, salida registrada | `LAB/capturas/L02-dos-proyectos.txt`, `L03-using-sin-referencia.txt`, `L04-ciclo-compilar.txt` | E1 | Concepto previo al esqueleto |
| EJ-N1.2 | T-N1.3.1 | puntual | existente sin salida registrada («Compilado sin captura», ARQ L299): A CONSTRUIR para G2 | `LAB/Conceptos-DI/Paso0`, `Paso1`, `Paso2` | — | DI aislada, antes del dominio |
| EJ-N1.3 | T-N1.3.2 | puntual | existente, `[Compilado: … l. 14–18]` (ARQ §2.5) | `LAB/MyProject/src/Backend/MyProject.WebAPI/Program.cs`; `…/MyProject.Infrastructure/DependencyInjection.cs` | E1 | Modelo del composition root |
| EJ-N1.4 | T-N1.4.1 | puntual | existente, salida registrada | `LAB/capturas/L09-domain.txt`, `L10-setter-privado.txt` | — | Modelo de la Entity |
| EJ-N1.5 | T-N1.5.3 | puntual | existente, salida registrada | `LAB/capturas/L11-tests.txt`, `L12-regresion.txt`; `LAB/MyProject/tests/Backend/` | — | Modelo de la prueba sin base |
| EJ-N1.6 | T-N1.6.1 | puntual | existente, salida registrada | `LAB/capturas/L23-estructura.txt` | — | Modelo del árbol |
| EJ-N1.7 | T-N1.3.2 | puntual | existente, código sin salida registrada | `LE/src/MovilidadUrbana.Web/Application/DependencyInjection.cs` («Lo invoca cada punto de composición: la web y la API», L7) | — | Insumo de K-N1.a |
| EJ-N1.8 | T-N1.6.2 | contraste | existente sólo en el remoto: `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` y `docs/adr/0003-capas.md` están en `1f02f40` (`git ls-tree`) y no en el árbol local (`ls`: no existe) [E1] | rutas bajo `LE/` | — | «Qué no es» de K2 |
| EJ-N1.9 | T-N1.7.3 | puntual | existente, salida registrada | `LAB/capturas/L24-evaluar-dependencia.txt` | — | Ficha de dependencia |
| EJ-N1.10 | T-N1.2.2 | referencia externa | archivado, .NET 8 (R6 §3.5) | https://github.com/dotnet-architecture/eShopOnWeb (consultado por R6, 2026-12-06) | — | Sólo lectura conceptual; no se copia (K3) |
| EJ-N1.11 | T-N1.6.1 | puntual | A CONSTRUIR | Esqueleto `Tramos.Domain`, `.Application`, `.Infrastructure`, `.WebAPI`, `.Panel` con la tabla de referencias de ARQ §8.3; demuestra la regla por compilación | E1 | Base de todo el caso |
| EJ-N1.12 | T-N1.4.2 | puntual | A CONSTRUIR | Entity `Tramo` con superficie y una regla del diccionario v1 (T3, `P:01_PLAN-CUERPO.md:L339`); mientras no exista, el código de 10 caracteres de `S:03_DOMINIO.md:L57` como ILUSTRATIVO; el estado «tramo incompleto» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L83`); datos sintéticos | E1, C4 | Fila del tramo que usa E2 |
| EJ-N1.13 | T-N1.5.3 | puntual | A CONSTRUIR | `AltaDeTramo` con `ITramoRepository` falso; la prueba de la regla en verde (DoD punto 2) y, como criterio de esta comisión, vista antes en rojo | E1 | DoD punto 2 |
| EJ-N1.14 | T-N1.3.3 | puntual | A CONSTRUIR, depende de K-N1.a | Registro de `AddApplication` con lifetimes justificados en el composition root que fije K-N1.a. Quién compone no se fija acá: ARQ no deja que ningún cliente referencie `Infrastructure` (L2421, L2424) [E2] | E1 | Una regla, registrada donde decida la integración |
| EJ-N1.15 | T-N1.7.2 | puntual | A CONSTRUIR | ADR «capas como proyectos» del caso, con la alternativa de ADR 0003 descartada | E1, E7 | Entregable de la T3 |
| EJ-N1.16 | U-N1.5 con N7 y N8 | integración | propuesta a NI, que decide qué ejemplos del caso de estudio se construyen (`N10:L240`) [E2] | `AltaDeBacheo` sobre un tramo, desarrollado una vez con B y otra con C, sobre el mismo esqueleto; demostraría F5 | E2, E7 | Integración demostrativa de los tres focos, si NI la adopta |

## 6. Dependencias

| Sentido | Con | Qué | Coherencia con MAPA §3 |
| --- | --- | --- | --- |
| Toma | N7 | Historias «dado, cuando, entonces» y modelo de dominio (T2) | Igual |
| Toma | N10 | Plantilla, fichas, nivel y marcas | Igual |
| Toma | N7 y la T3 | La regla del tramo, del diccionario v1 (`P:01_PLAN-CUERPO.md:L339`; `P:02_PLAN-ANEXOS.md:L206`) | Igual (N7 → N1, dominio) |
| Toma | `S:` directamente | El formato del código de ruta y de tramo (`S:03_DOMINIO.md:L52-L57`), sólo como ejemplo ILUSTRATIVO mientras no exista el diccionario | **Diferencia declarada:** N1 lo toma de la fuente y no espera a N7 para ilustrar la regla |
| Toma | N6 | Contenedor para que el esqueleto «levanta desde cero» (DoD punto 4) | **Diferencia declarada:** MAPA no traza N6 → N1; afecta sólo la evaluación de U-N1.6 |
| Entrega | N2 | Entities y puertos (`ITramoRepository`), lugar de `Infrastructure`; la pregunta de qué reglas viven en la base (`P:01_PLAN-CUERPO.md:L237`) | Igual |
| Entrega | N9 | El tramo incompleto que deja QGIS (`P:05_GLOSARIO-Y-REFERENCIAS.md:L81-L83`), como límite de la regla de `Domain` | **Diferencia declarada:** MAPA no traza N1 → N9 |
| Entrega | NI | EJ-N1.16, como propuesta | Igual (NI toma de todos) |
| Entrega | N3, N4 | Casos de uso y la regla de quién referencia a quién; K-N1.a | Igual |
| Entrega | N5 | Las unitarias de la regla abren en N1 (R6 §3.4) | Igual |
| Entrega | N8 | La arquitectura que C construye y la tabla de referencias como restricción | Igual |

## 7. Contradicciones asignadas

**K1. «Estándar de Microsoft».** Resuelta. Tres anclas independientes apuntan a la misma página: la referencia [7] del Plan (`P:05_GLOSARIO-Y-REFERENCIAS.md:L198`), `N-12` de OEP, «Verificado» (`OEP/99-Anexos/Referencias.md:L41`), y R6 §3.1 [E2]. La misma OEP dice que Microsoft las «describe en `N-12` sin prescribirlas» (`OEP/30-Organizacion-Interna/README.md:L28`) [E2]. No hay contradicción: hablan de dos cosas. El temario dice «la arquitectura Clean de la guía de Microsoft *Common web application architectures*, con la partición en capas de ARQ y del Plan», nunca «la norma de Microsoft» ni «tal como la describe»: Microsoft tiene un solo *Application Core* (R6 §3.3), y la separación entre `Domain` y `Application` es una adaptación declarada, con su tabla de correspondencia en T-N1.2.2. Confirma la lectura 2 de `002` §1.

**K2. Capas como carpetas o como proyectos.** Resuelta: **proyectos**. Fundamentos: la guía [7] del Plan organiza eShopOnWeb «into projects» (R6 §3) [E2 vía R6]; sólo las referencias entre proyectos hacen cumplir la regla (ARQ L2405) [E2]; el motivo de Lab-E2E para usar carpetas es una regla de su propio repositorio, «un proyecto por aplicación» (`LE/docs/adr/0003-capas.md:L16` en `1f02f40`, `git show`) [E1], que no rige acá. Lab-E2E queda como contraste (EJ-N1.8). Reversible: si la integración elige carpetas, la prueba de arquitectura pasa a esencial.

**K3. Versiones.** Resuelta: **.NET 10 LTS** para todo ejemplo, como fija el Plan (`P:01_PLAN-CUERPO.md:L229`); ARQ ya está validada con SDK 10.0.400 (ARQ L13) [E2]. Según la política oficial, .NET 10 tiene soporte hasta el 14-11-2028 y .NET 8 y 9 terminaron el 10-11-2026 (dotnet.microsoft.com, consultada 2026-12-06) [E2]: eShopOnWeb (.NET 8) se cita sólo como lectura conceptual. La documentación de Blazor en 11.0 (R6 H8) es asunto de N4; que learn.microsoft.com ofrezca la vista 10.0 queda SIN VERIFICAR.

**K-N1.a (nueva). ¿El panel usa `Application` en el proceso o consume la API?** El Plan dice reglas «compartidas por panel y API» (`P:01_PLAN-CUERPO.md:L230`) y «cada caso de uso se expone y se prueba antes de su pantalla» (L232) [E2]. ARQ admite el uso en el proceso sólo si el panel es «el único» cliente (L2424, nota 2) [E2]. Con API propia, esa condición no se cumple. **Elevada a la integración** con N3 y N4, porque decide dos núcleos que N1 no ve. EJ-N1.14 espera la decisión, sin fijar quién compone, y el nivel de T-N1.6.3 (`Contracts`) depende de ella.

**K-N1.b (hueco). C# desde cero.** El Plan lo exige (L229), ARQ lo excluye (L51) y LD no tiene guía (R2 §3). **Resuelta en el núcleo:** MAPA asigna el C# a N1 (`MAPA:L94`) y `N10` lo declara esencial (`N10:L209`, `L213`) [E2]. Va en U-N1.0, con el inventario de `TST` §2.2 y el material A CONSTRUIR. No se eleva.

## 8. Insumos para la segunda instancia

| Prioridad | Insumo | Deriva de |
| --- | --- | --- |
| 1 | Guía temática N1 con la plantilla de `N10` §4, sobre ARQ, cambiando el caso conducido por el tramo | U-N1.1 a U-N1.7 |
| 1 | Guía de C# con el inventario de `TST` §2.2 (A CONSTRUIR) | U-N1.0; K-N1.b |
| 1 | EJ-N1.11 a EJ-N1.13, con salida capturada y SDK fijo (G2) | E1 |
| 1 | Capturar la salida de `Conceptos-DI` (EJ-N1.2) | `N10` §6.2 |
| 2 | Actualizar el clon de Lab-E2E antes de citar EJ-N1.8 (relaciona K17) | §5 |
| 2 | EJ-N1.14 y EJ-N1.15, después de K-N1.a | §7 |
| 3 | Prueba de concepto EJ-N1.16 (B y C sobre el mismo esqueleto), con N7 y N8, si NI la adopta | F5 |

## 9. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `001:L15`, `L29-L34`; `002` §1 y §5 | Lector novel (F2), foco A, lectura 2 del «estándar», restricciones |
| `MAPA` §1-§5 (`MAPA:L94`, C# en N1); `N10` §3.2, §4, §5, §6 (`N10:L193-L197`, `L209-L213`, `L240`) | Marco, núcleo, forma, ficha de tema, nivel, marcas y decisión de NI |
| `P:01_PLAN-CUERPO.md:L178`, `L221`, `L229-L237`, `L338-L341` | Alcance, código abierto, stack, T2, T3, T5 |
| `P:02_PLAN-ANEXOS.md:L205`, `L206`, `L239`, `L386`; `P:05_GLOSARIO-Y-REFERENCIAS.md:L59`, `L65`, `L81`, `L83`, `L198` | E1, rechazo según el diccionario, definición de terminado, ADR, cuenta de técnico y tramo incompleto, referencia [7] |
| `S:03_DOMINIO.md:L52-L57` | Formato de ruta y de tramo, como ejemplo ILUSTRATIVO |
| ARQ (GUIA-NET-ARQ 2.5.0) y `LAB/`; en particular L150, L544-L548, L1034, L2407, L2413-L2424, L2448, L2488, L2701 | Contenidos y ejemplos existentes de U-N1.1 a U-N1.7; conceptos de apoyo; correspondencia de capas |
| `OEP/README.md:L93`; `OEP/30-Organizacion-Interna/README.md:L28`; `OEP/99-Anexos/Referencias.md:L41` | K1 |
| `LE/src/MovilidadUrbana.Web/Application/DependencyInjection.cs:L7`; `LE` @ `1f02f40` (ADR 0003, `ArquitecturaTests`) | K2, K-N1.a |
| `TAQ` §1-§5; `TST` §2-§4 | Inventario de temas de referencia |
| R1 §2, §3; R2 §3; R3 §2, §8; R4 §2, §3, §6; R6 §3 (§3.3 y §3.5: partición de Microsoft y de eShopOnWeb), §7 | Relevamiento |
| https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core (2026-12-06): «.NET 10 \| November 11, 2025 \| … \| LTS \| Active \| November 14, 2028» | K3 |
| https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview (URL canónica, 2026-12-06): «Scoped services aren't injected into singletons.» | T-N1.3.3 |

## 10. Lo que revisé y está bien

1. La lectura 2 de «del estandar de microsoft» que tomó `002` §1 tiene tres anclas que coinciden en la misma URL, una de ellas en el propio Plan (§7, K1).
2. ARQ cubre el núcleo casi entero, en la forma de preguntas que pide F7 («Respuesta:» tras cada título, L168, L439, L2405), con salidas registradas en `LAB/capturas/` y SDK fijo (L13).
3. El soporte de .NET 10 que da el Plan (`L229`, «hasta el 14/11/2028») coincide con ARQ (L2717) y con la política oficial consultada hoy.

## 11. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N1 | Comisión: documento original |
| 1.1 | 2026-12-06 | aplicador N1 | Aplicación de la refutación (`01-Arquitectura-Clean-NET-Y-Dependencias.refutacion.md`); detalle en `01-Arquitectura-Clean-NET-Y-Dependencias.aplicacion.md` |

Hallazgos aplicados en 1.1:
- **H-N1.1** (P1): la regla del tramo sale del diccionario (A CONSTRUIR); el formato de SigmaVial queda ILUSTRATIVO; nuevo T-N1.4.3, qué regla vive en la base (QGIS, tramo incompleto); el rechazo pasa a T-N1.4.4. Cambian el objetivo de U-N1.4, la pregunta 6, EJ-N1.12, §6 y el mapa conceptual.
- **H-N1.2** (P1): T-N1.2.2 y K1 declaran la partición `Domain`/`Application` como adaptación de ARQ y del Plan, con una tabla de correspondencia Microsoft → eShopOnWeb → ARQ → Plan.
- **H-N1.3** (P1): nueva U-N1.0, el C# que el proyecto exige; K-N1.b se resuelve en el núcleo y no se eleva (§2, §7, §8).
- **H-N1.4** (P2): el lector se ancla en `001:L15` y en MAPA §1.3.
- **H-N1.5** (P2): escala de nivel completa (esencial, complementario, opcional) y nivel por tema; T-N1.2.3, la salvedad de T-N1.5.2 y la variante de T-N1.4.4 pasan a opcional; T-N1.6.3 queda sin fuente hasta K-N1.a.
- **H-N1.6** (P2): preguntas identificadoras de los conceptos de apoyo (§3); la pregunta 9 se rehace en torno a la transitividad; U-N1.8 tiene preguntas guía.
- **H-N1.7** (P2): tabla «Ficha de cada tema» en §4, con remisiones.
- **H-N1.8** (P2): EJ-N1.14 no fija quién compone.
- **H-N1.9** (P2): EJ-N1.16 es una propuesta a NI; la evaluación de U-N1.5 se ancla en la DoD, y el rojo antes del verde queda como criterio de la comisión.
- **H-N1.10** (P2): el nivel de U-N1.3 se ancla en `P:01_PLAN-CUERPO.md:L230` y ARQ L257.
- **H-N1.11** (P3), en parte: URL canónica de la página de DI. La línea de `TAQ` se mantiene en L128, que es la correcta (`grep -n`).

Sigue: integración (WF3) · presidencia
