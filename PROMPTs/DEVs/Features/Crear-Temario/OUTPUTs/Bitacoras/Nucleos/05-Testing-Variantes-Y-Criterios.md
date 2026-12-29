| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N5 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | Mapa de carga, fila «Sos una comisión» (L106); la carta (evidencia 010, en lugar de §5.2); §2.2, fila «Diseño de una norma o decisión» (L161); §3.2 (L265-L280); §3.3 (L282-L295); §4 (L323-L335). `Rule-Escalas-De-Juicio` §3.3. IA.Knowledge.Base @ 4947314 |
| Lo que cargué de ellas | Fuentes externas con autor o URL, sin cláusulas inventadas (L161). Un `C` sólo funda una pregunta (§3.2). El filtro «Una prueba que no se vio fallar no cierra» (L291) da un criterio de evaluación. Escala P0–P3 de `002` §4 |

# N5 — Testing con sus variantes y criterios

**Siglas.** La raíz es `/vm_ext/workspaces/workspace-dev`. Rigen las siglas de N10 (`CT/`, `001`, `002`, `P:`, `LD/`), más estas:
- `LE/` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/` (clon local en `59399ba`), y `LE@1f02f40` = la revisión que indexa su ia-db, leída con `git ls-tree` y `git show`;
- `TG/` = `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/`; `PAN` = `TG/Panorama-De-Pruebas-Automatizadas.md`; `E2G/` = `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/`;
- `TPL` y `TCS` = `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/Test-Plan.md` y `Test-Cases.md`;
- `PC`, `PA` y `PG` = `P:indexes/01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md` y `05_GLOSARIO-Y-REFERENCIAS.md`;
- `FPT` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md` (commit `fbc6653`), la fuente primaria que `PC` y `PA` resumen (`P:indexes/00_MASTER-INDEX.md`, «Fuente primaria»). Donde dice más que el índice, se cita `FPT`;
- `TUA` = `TG/Pruebas-Unitarias-Y-Arquitectura.md`;
- `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`.

Las citas a archivo y línea son [E2] salvo que se marque otra clase.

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

**Foco.** Derivado de F6: «se desgajan el testingcon sus variantes y creterios de desarrollo» (`001:L36`). El núcleo enseña a un novel a decidir qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo.

**Relación con los tres focos (F5).**
- **A (N1):** «Cada prueba responde una sola pregunta, con el sistema bajo prueba más chico que pueda responderla; la arquitectura decide qué tan chico puede ser» (`PAN:L1030`).
- **B (N7):** la prueba verifica el criterio «dado, cuando, entonces» (`PG:L69`) y la definición de terminado (`PA:L239`).
- **C (N8):** N8 pide a N5 «Los criterios de la spec como fuente de casos de prueba» (`CT/OUTPUTs/Bitacoras/Nucleos/08-Desarrollo-Asistido-IA-SDD.md:L391`).

**Capacidades que cubre** (R1 §3):
- ítem 10: unitarias e integración «contra PostgreSQL con PostGIS real» (`PC:L237`), aceptación y usabilidad (`PC:L344`);
- las métricas de calidad de la tarea 4: rendimiento, usabilidad y mantenibilidad (`FPT:L623-L625`);
- en parte, los ítems 1 (reglas «probadas sin base ni pantalla», `PC:L230`), 3 («cada caso de uso se expone y se prueba antes de su pantalla», `PC:L232`) y 13 (fecha y autor «sin suplantación, con prueba», `PA:L261`).

El ítem 16, «Prueba exploratoria», **no es de N5**. El Plan la define como «Programa mínimo, con tope de horas y en una rama que no se integra, para reducir un riesgo; aquí, importar un KMZ» (`PG:L70`). Es un estudio de factibilidad, no una técnica de prueba de software: N5 la nombra sólo como «qué no es» (T-N5.7.2).

**Escenarios, contextos y actores** (`00-Nucleos-Y-Cohesion.md` §1):
- **Escenarios:** E2 y E4, del mapa. La comisión suma E1, porque la usabilidad del Plan recorre el «alta de un tramo y un bacheo», y E3, porque pide probar que «la aplicación no pisa a QGIS» (`PC:L344`), caso que el Plan deja para los Bloques (`FPT:L754-L756`).
- **Contextos:** C1 (de dónde sale el caso), C3 (60 h o Bloques) y C5 («tramo incompleto»).
- **Actores:** el practicante B, «referente de pruebas» de la tarea 8 (`PC:L326`); el compañero que revisa (`PA:L239`); en la usabilidad, «un usuario de carga del organismo» (`FPT:L758-L759`).

**Fuera de alcance.** Se separa lo que la base no cubre de lo que el proyecto no necesita.
- **Lo que la base no cubre y el Plan no pide:** carga, mutación y contrato entre servicios. La base de pruebas declara que no cubre «pruebas de carga, de contrato entre servicios, de mutación, de seguridad ni de cobertura como métrica», porque «nada del laboratorio lo ejercita» (`TG/README.md:L53-L55`). En `FPT`, `grep -c -i` de «mutaci», «contrato entre» y «pruebas de carga» da 0 [E1, 2026-12-06].
- **Lo que la base no cubre y el Plan sí pide no queda fuera:** las pruebas de autorización y de suplantación de la tarea 8 (`PC:L344`), que son de seguridad (T-N5.2.3, T-N5.4.2), y las tres métricas de calidad de la tarea 4 (`FPT:L623-L625`), que van a T-N5.7.3 con material A CONSTRUIR.
- **La cobertura como meta:** «La métrica que conviene no seguir como objetivo es el porcentaje de cobertura total» (`TPL:L225`). No es un tema ausente: la cobertura de las reglas de negocio, de autorización y de trazabilidad entra como métrica de mantenibilidad (`FPT:L624-L625`, T-N5.7.3).

## 2. Voces de la comisión

Voces del mapa (`00-Nucleos-Y-Cohesion.md`, N5). Se descartan V-WEB, como hace el mapa, y V-EDM, V-EDL, V-REV, V-COO y V-PRO, porque la producción del material es de N10 §7.

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-QA | Niveles y pregunta de cada prueba (`PAN` §3, §7); Test Plan y Test Cases; «verla fallar una vez» | Que E2E quede fuera de lo esencial (desacuerdo 1) |
| V-NET | `WebApplicationFactory` (R6 §5); base real frente a dobles (`PAN:L606-L618`) | Que SQLite pase por «la base» (desacuerdo 2) |
| V-ACA | Nivel anclado a horas: la tarea 8 tiene 3 h en el corte T-22 (`PC:L326`; vigencia en §4) | Ocho unidades para 3 h. Se responde en §4: las unitarias y la integración van dentro de las tareas 6 y 7 |
| V-UX | La usabilidad breve como recorrido de E1 y E2 con usuarios | Que se reduzca a un script (desacuerdo 3) |
| V-AGI | Del criterio de aceptación al caso; la definición de terminado | Que la aceptación deba automatizarse (desacuerdo 4) |
| V-OPS | La prueba en el pipeline; la base en contenedor (`PC:L236`) | Un contenedor por prueba sin medir su costo (desacuerdo 2) |

**Desacuerdos y su resolución.**
1. **Nivel de E2E.** `grep -n -i 'playwright\|e2e\|extremo a extremo'` sobre `PC` y `PA` da 0 líneas [E1, 2026-12-06]. Por N10 §5.4, lo que el Plan no necesita «ni como prerrequisito» es opcional. **Resolución:** U-N5.5 va opcional. El método «del requerimiento al caso» entra en U-N5.6, porque no depende de la herramienta. V-QA asienta que E2E es la variante con más material existente.
2. **Aislamiento de la base real.** El Plan ya fija la base: «Docker: base, API y panel en contenedores levantados juntos» (`PC:L236`), y terminado pide que el sistema completo «levanta con contenedores desde cero» (`FPT:L1562`). La comisión había sumado una segunda candidata que nadie pidió: un contenedor por corrida con `Testcontainers.PostgreSql`, «new PostgreSqlBuilder("postgres:15.1").Build()» (https://dotnet.testcontainers.org/modules/postgres/, 2026-12-06), con la imagen `postgis/postgis` (https://github.com/postgis/docker-postgis, 2026-12-06). La imagen `postgres:15.1` es la del ejemplo de esa página, no la del proyecto, y la página no menciona PostGIS: la combinación queda SIN VERIFICAR.

   **Resolución:** se enseña el principio («base real, salvo que sea imposible», `PAN:L606`). La variante esencial es la base del compose del proyecto, la misma de E4. Testcontainers queda como opcional, declarado como agregado de esta comisión, sin una medición previa que condicione lo esencial.
3. **Usabilidad.** El Plan pide «usabilidad breve (alta de un tramo y un bacheo); revisión cruzada y registro de defectos» (`PC:L344`), y fija su forma: «una prueba de usabilidad guiada breve —una tarea: dar de alta un tramo y un bacheo— con un usuario de carga del organismo» (`FPT:L758-L759`; también `FPT:L1801`). **Resolución:** es una prueba con una persona. N5 fija el procedimiento y N4, los criterios del flujo.
4. **Aceptación automatizada.** El punto 1 de terminado pide «criterios de aceptación demostrados ante un compañero» (`PA:L239`) y no exige automatizarlos. Además, la tarea 8 pide «Ejecutar las pruebas de aceptación del criterio de cierre del compromiso, con cada prueba vinculada a su historia» (`FPT:L757`), y ese criterio de cierre «es la prueba de aceptación del plan» (`FPT:L1566-L1567`). N7 entrega a N5 «aceptación automatizada» (`07-Desarrollo-Tradicional-Scrum.md:L74`). **Resolución:** en lo esencial, la aceptación se demuestra por historia, se traza al caso y se ejecuta e informa al cierre del compromiso (T-N5.6.4). Automatizarla es opcional (U-N5.5), sobre la prueba completa. La diferencia queda declarada en §6.

## 3. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TD
  H["Criterio dado-cuando-entonces (N7)"] --> CP["Caso de prueba (TCS)"]
  SP["Criterio de la spec (N8)"] --> CP
  CP --> Q{"¿Qué pregunta responde<br/>y cuál es el SUT más chico?"}
  Q -->|regla sin base ni pantalla| U["Unitaria (N1)"]
  Q -->|caso de uso expuesto| IP["Integración en proceso (N3)"]
  Q -->|regla que vive en la base| IB["Integración contra PostGIS real (N2, N6)"]
  Q -->|promesa en pantalla| E["E2E o bUnit (N4) · opcional"]
  U & IP & IB & E --> R["¿Se vio fallar una vez?"]
  R --> DOD["Definición de terminado (PA:L239)"]
  DOD --> PL["Plan de pruebas: exclusiones, salida y métricas"]
  PL --> US["Usabilidad breve y registro de defectos"]
  US --> AC["Aceptación del compromiso: informe de aceptación y de usabilidad"]
  U & IP & IB --> CI["En verde en cada integración (pipeline)"]
```

**Cadena de preguntas.** Cada pregunta nombra una necesidad sin usar el término, y su respuesta da el artefacto de la siguiente (N10 §3.2).

| # | Pregunta identificadora | Concepto | Qué no es | Artefacto |
| --- | --- | --- | --- | --- |
| 1 | ¿Cómo sé, sin abrir la pantalla, que lo prometido sigue siendo cierto después de cada cambio? | Prueba automatizada | Una demostración o una revisión | La pregunta de la prueba (`PAN:L728`) |
| 2 | ¿Cuánto de lo real tiene que participar para responderla? | Nivel de prueba | Una escalera de calidad (`PAN` §3.1) | El nivel elegido |
| 3 | ¿Cómo verifico una regla del tramo sin base ni pantalla? | Unitaria | Una prueba con base, aunque sea SQLite | Una unitaria por regla |
| 4 | ¿Qué pongo en lugar de un colaborador que no quiero ejercitar? | Doble | «Solo unitarias con todo simulado» (`PAN` §3.2, ❌) | Un stub o un fake declarado |
| 5 | ¿Cómo entro como un cliente, pero sin red? | Integración en proceso | E2E (`PAN:L529`) | Prueba con `WebApplicationFactory` |
| 6 | ¿Cómo verifico lo que sólo la base sabe, como con qué cuenta se escribió, la fecha y el autor? | Integración contra base real | Integración contra SQLite (`PAN:L618`) | Prueba con la cuenta de la aplicación (compromiso); con las demás cuentas, en los Bloques (`FPT:L754-L756`) |
| 7 | ¿Cómo compruebo en cada cambio, sin una persona, que la pantalla sigue cumpliendo lo que promete? | E2E | La usabilidad (pregunta 11), que necesita una persona real; la prueba del componente aislado | Caso Playwright |
| 8 | ¿Cómo sé que mi prueba prueba algo? | Prueba vista en rojo | Una suite en verde | Evidencia de la falla provocada |
| 9 | ¿Cuándo puedo decir que una historia está hecha? | Definición de terminado | «Compila y pasa» | Los seis puntos cumplidos |
| 10 | ¿Qué decidimos no probar, y quién lo firmó? | Plan de pruebas | El conjunto de casos (`TPL:L42`) | `DOC-TESTPLAN` del proyecto |
| 11 | ¿Puede una persona dar de alta un tramo y un bacheo sin ayuda? | Usabilidad | Un script, o la «prueba exploratoria» del Plan | Registro de defectos |
| 12 | ¿Cómo muestro, al cerrar el compromiso, que cada historia cumple lo acordado? | Prueba de aceptación del compromiso | La demostración de una sola historia ante un compañero (terminado, punto 1) | Informe de pruebas de aceptación y de usabilidad (`FPT:L764`) |
| 13 | ¿Cómo sé que cada integración deja las pruebas en verde, sin depender de que alguien las corra a mano? | Pruebas en la integración continua | Una corrida en el equipo de quien integra | Pipeline en verde (`FPT:L625`: «con pruebas en verde en cada integración») |

## 4. Plan de unidades

Las fichas siguen N10 §5.1 y §5.2, y el nivel sale de la regla de N10 §5.4.

**Horas.** Las horas de esta sección son del corte T-22: después hubo un plan T-24 «sin horas por tarea» (`P:indexes/00_MASTER-INDEX.md:L13-L14`; K16, de NI). En ese corte, la tarea 8 tiene 3 h (`PC:L326`). Las tareas 6 y 7 suman «10 h por practicante (13 con la tarea 8)» (`PC:L56`). Las unitarias y la integración se practican dentro de las tareas 6 y 7, porque la definición de terminado las exige (`PA:L239`, puntos 2 y 3). Las horas por unidad no tienen fuente: las mide el piloto de N10 §8.2.

### U-N5.1 — Qué es una prueba y qué tipos hay

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E1, E2; C1 |
| Objetivo | Reescribe una afirmación como la pregunta de una prueba y elige su nivel con el SUT más chico |
| Prerrequisitos | U-N1.2 |
| Nivel | Esencial: prerrequisito de las «pruebas contra base real» del compromiso (`PC:L178`) |
| Evaluación | Clasifica cinco afirmaciones del caso del tramo por nivel y dice qué ve cada nivel que el otro no |

- **T-N5.1.1 La pregunta de la prueba.** Una prueba responde «una sola» pregunta (`PAN:L728`). «¿Funciona el alta?» abarca varias capas y hay que partirla (`PAN` §7.1, ⚠️). Qué no es: «¿Está bien la app?», que «no es una pregunta que una prueba pueda responder» (`PAN` §7.1, ❌).
- **T-N5.1.2 Los tres niveles.** Son «unitaria, integración y de extremo a extremo», las respuestas a «¿cuánto de lo real participa?» (`PAN:L466`). Microsoft define la unitaria como «a test that exercises individual software components or methods» (R6 §5, https://learn.microsoft.com/en-us/dotnet/core/testing/). Qué no es: una escalera de calidad (`PAN` §3.1).
- **T-N5.1.3 Pirámide y trofeo.** Pirámide de Cohn, resumida por Fowler; trofeo de Dodds. Las dos «coinciden en lo que importa: la de interfaz es la más cara y no puede ser la única» (`PAN` §3.2, L478 y siguientes). Las fuentes son [B: 1] y [B: 4] de `PAN` §10, consultadas por la guía el 2026-09-12. Esta comisión no las reabrió.
- **Preguntas.** Identificadoras: la 1 y la 2. Guías: ¿qué ve esta prueba que otra más barata no ve? ¿Cuál es el SUT más chico? Cierre: ¿cuándo no conviene automatizar?
- **Metodología.** B: parte del criterio de la historia. C: parte del criterio de la spec. En los dos casos, el novel lo reescribe como pregunta y lo ubica en el mapa de `TG/README.md:L24-L38`.
- **Ejemplos:** EJ-N5.1 y EJ-N5.7.

### U-N5.2 — Unitarias de reglas y dobles

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A (Domain y Application); E1, E2; C4 |
| Objetivo | Escribe la unitaria de una regla del tramo con preparar-actuar-verificar, y la ve fallar una vez |
| Prerrequisitos | U-N1.4 y U-N1.5: la unitaria abre en N1 (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L41`) |
| Nivel | Esencial: «regla en la capa de aplicación con pruebas unitarias» (`PA:L239`, punto 2); «Unitarias de reglas y autorización» (`PC:L344`) |
| Evaluación | Un caso que pasa y uno que falla, con la falla provocada registrada |

- **Material de la base.** `TUA` es la guía que la base dedica al tema. Su «Qué deja» (L5) promete «La definición operativa de «unidad»» y «el criterio para elegir el doble»: §3.1 («¿Qué se prueba de una regla?», L98) para T-N5.2.1 y §5.2 («¿Cómo se elige la clase de doble?», L246) para T-N5.2.2.
- **T-N5.2.1 Unitaria pura.** Entrada → salida, sin colaboradores (`PAN:L568`, fila Dominio). Resuelve una cosa: ubicar el error de la regla «en el lugar exacto» (`PAN` §3.1). Qué no es: una prueba con base o pantalla (`PC:L230`).
- **T-N5.2.2 Stub, fake y mock.** Clasificación de Meszaros, tal como la recoge Fowler ([B: 2] de `PAN` §10); el criterio para elegir la clase de doble, en `TUA` §5.2. Sirve para aislar la regla del repositorio. El repositorio como interfaz es «the only approach allowing the comprehensive and reliable stubbing/mocking of the data layer» (`PAN` §5.1, que cita a EF Core). Qué no es: un sustituto de la base para lo que vive en ella (U-N5.4).
- **T-N5.2.3 Unitarias de autorización.** El Plan las nombra (`PC:L344`), pero la base de pruebas no las trata: `grep -rli 'autoriz' TG/` da 0 archivos [E1]. Son A CONSTRUIR y dependen del modelo de niveles 1 a 4 de N3 (`PA:L249-L255`).
- **Preguntas.** Identificadoras: la 3, la 4 y la 8. Guías: si alguien rompiera la regla más importante del tramo, ¿qué prueba fallaría? (adaptada de `TPL:L233`). ¿Qué doble usé, y por qué no otro?
- **Metodología.** B: la regla sale del diccionario y de la historia. C: sale de la spec, y la unitaria se escribe antes que el código (U-N8.3). En los dos: escribir, ver en rojo, corregir.
- **Ejemplos:** EJ-N5.1, EJ-N5.5 y EJ-N5.7, con `TUA` como guía de lectura.

### U-N5.3 — Integración en proceso de la API

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A (adaptador de entrada); E1, E2 |
| Objetivo | Prueba un endpoint del tramo dentro del proceso y verifica el estado y el cuerpo |
| Prerrequisitos | U-N5.2; N3 |
| Nivel | Esencial: «expuesta en la API […] antes de construir la pantalla» (`PA:L239`, punto 3; `PC:L232`) |
| Evaluación | Un alta que da 201 y una inválida que da 400, cada una con su falla provocada, como «200 en vez de 201» (`PAN` §7.6) |

- **T-N5.3.1 `WebApplicationFactory`.** «Integration tests evaluate an app's components on a broader level than unit tests», con `WebApplicationFactory` y `TestServer` (R6 §5, https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests). Resuelve una cosa: comprobar que las piezas encajan (`PAN` §3.1). Qué no es: E2E, por el contraejemplo de `PAN:L529`.
- **Preguntas.** Identificadora: la 5. Guías: ¿qué entra por memoria y qué entraría por la red? ¿Qué base usa la fábrica, y qué no puede verificar con ella?
- **Metodología.** B y C sólo difieren en el origen del caso (U-N5.6).
- **Ejemplos:** EJ-N5.2, que corre sobre SQLite: sirve para el mecanismo, no para la base del proyecto.

### U-N5.4 — Integración contra PostgreSQL con PostGIS real

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A (Infrastructure); E2 y E4 en el compromiso, E3 en los Bloques; C3, C5 |
| Objetivo | Escribe en PostGIS con la cuenta de la aplicación y verifica fecha, autor y el rechazo de la suplantación |
| Prerrequisitos | U-N5.3; U-N2.2; N6 (base en contenedor) |
| Nivel | Esencial con la cuenta de la app: «Pruebas de escritura contra PostGIS real con las cuentas reales», compromiso con la cuenta de la app y Bloque 1 con las de técnico y consulta (`PA:L131`). Lo de técnico y consulta es complementario (`PA:L226`) |
| Evaluación | Fecha y autor, y suplantación en rojo y en verde, contra la base levantada desde cero |

- **T-N5.4.1 Por qué base real.** La integración va «contra PostgreSQL con PostGIS real, con la cuenta de cada vía, porque parte de las reglas viven en la base» (`PC:L237`). EF Core: «We recommend that developers have good test coverage of their application running against their actual production database system» (`PAN:L610`). Qué no es: probar contra SQLite, que «does not guarantee the same results» (`PAN:L618`).
- **T-N5.4.2 Los casos del Plan, partidos por alcance.** La tarea 8 enumera los casos (`PC:L344`), y el Plan los reparte: «En el compromiso, las de las escrituras del tramo y del bacheo con la cuenta de la aplicación, incluidos la fecha, el autor y el rechazo de la suplantación por esa vía; las demás, en los Bloques 1 y 2» (`FPT:L754-L756`).
  - **Esencial (compromiso):** escrituras del tramo y del bacheo con la cuenta de la aplicación, con fecha, autor y rechazo de la suplantación.
  - **Complementario (Bloques 1 y 2):** límites de la cuenta de técnico, «la aplicación no pisa a QGIS», geometría fuera de la provincia, código repetido, tramo incompleto y acceso de consulta. La geometría no entra antes: el primer incremento es «sin datos espaciales» (`FPT:L616`).
- **T-N5.4.3 Aislar la base.** El principio «base real, salvo que sea imposible» (`PAN:L606`). Variante esencial: la base del compose del proyecto (`PC:L236`), la misma que terminado levanta «con contenedores desde cero» (`FPT:L1562`). Variante opcional, agregada por esta comisión: Testcontainers con la imagen de PostGIS, combinación SIN VERIFICAR (§2, desacuerdo 2). La guía trata el aislamiento sobre SQLite (`PAN` §5.3). Su traslado a PostGIS es A CONSTRUIR.
- **Preguntas.** Identificadora: la 6. Guías: ¿qué regla vive en la base y no en el código? ¿Con qué cuenta escribe esta prueba, y qué cambiaría con otra?
- **Metodología.** B: los casos salen de la tarea 8. C: salen de la matriz de U-N8.4. La base se levanta como en E4 (N6).
- **Ejemplos:** EJ-N5.8 (esencial) y EJ-N5.13 (complementario), A CONSTRUIR. No hay prueba contra PostgreSQL en la base: los paquetes de `LE/tests/*/*.csproj` no incluyen Npgsql ni Testcontainers [E1: `grep -rhoi 'PackageReference Include="[^"]*"'`, 10 paquetes; R3 §2].

### U-N5.5 — Pruebas de la superficie: E2E y componentes

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado (N4); E1; C2 |
| Objetivo | Escribe un E2E de una promesa del alta del tramo, con localizadores accesibles |
| Prerrequisitos | U-N5.3; N4 |
| Nivel | Opcional: el Plan no la nombra (§2, desacuerdo 1) |
| Evaluación | Un caso que falla si la promesa no se cumple |

- **T-N5.5.1 E2E con Playwright.** «La E2E entra por donde entra la persona» (`PAN:L514`). Material: de `E2E-00` (`E2G/Beginner-Guide.md`) a `E2E-04` (`E2G/Del-Requerimiento-Al-Caso.md`) [E1: `grep -m1 '^doc_id'`].
- **T-N5.5.2 Componentes con bUnit.** «bUnit is a testing library for Blazor Components», sobre «xUnit, NUnit, MSTest and TUnit» (https://bunit.dev/, 2026-12-06). Qué no es: E2E, porque no abre un navegador (`PAN:L989`).
- **T-N5.5.3 Móvil (C2).** El ViewModel con dobles de la plataforma, y Appium (`TG/Pruebas-De-Interfaz-Por-Pantalla.md`). La carga móvil es la última etapa (R1 §2). Preguntas: identificadora, la 7 sobre la superficie móvil; guías, dos que la base ya formula: «¿Qué queda sin probar acá, y dónde se prueba?» (`TUA:L354`) y «¿Por qué no se puede referenciar el proyecto MAUI desde una prueba?» (`TUA:L368`).
- **Preguntas.** Identificadora: la 7. Guías: ¿qué promesa le hago a la persona en esta pantalla? ¿Qué ve cuando no pudo?
- **Metodología.** Superficie, promesa y estado, según `E2E-04`. En C, los criterios verificables de la spec de interfaz (`E2G/Template-SDD-Aplicado.md:L116`).
- **Ejemplos:** EJ-N5.3, EJ-N5.4, EJ-N5.5 y EJ-N5.11.

### U-N5.6 — Del criterio de aceptación al caso, y la definición de terminado

| Campo | Valor |
| --- | --- |
| Foco y escenarios | B y C; E2, E7; C1 |
| Objetivo | Traza un criterio «dado, cuando, entonces» a casos por nivel, verifica los seis puntos de terminado, y ejecuta e informa la prueba de aceptación del compromiso |
| Prerrequisitos | U-N7.3; U-N5.1 |
| Nivel | Esencial: la definición de terminado es de la tarea 4 del compromiso (`PC:L340`; `PA:L239`), y la prueba de aceptación del compromiso es de la tarea 8 (`FPT:L757`) |
| Evaluación | Matriz criterio → caso del alta del bacheo, demostrada ante un compañero; y la parte de aceptación del «informe de pruebas de aceptación y de usabilidad» (`FPT:L764`), con cada prueba vinculada a su historia |

- **T-N5.6.1 Criterio y caso.** El caso es «la verificación instrumentada» de la condición. Qué no es: el criterio de aceptación, que «pertenece al requisito» (`TCS:L42`). La trazabilidad va de `RF-` a `TC-` (`TCS:L106`).
- **T-N5.6.2 Del requerimiento al caso.** Las preguntas P1 a P5 de `E2G/Del-Requerimiento-Al-Caso.md:L242-L296`. La guía se declara «método propuesto» (L18). Lectura complementaria.
- **T-N5.6.3 Definición de terminado.** Los seis puntos de `PA:L239`, con *The Scrum Guide* como referencia [25] (`PG:L216`). Qué no es: «compila y pasa». Los puntos 4 a 6 piden revisión, arranque desde cero, fecha y autor, y documentación.
- **T-N5.6.4 Prueba de aceptación del compromiso.** La tarea 8 pide «Ejecutar las pruebas de aceptación del criterio de cierre del compromiso, con cada prueba vinculada a su historia» (`FPT:L757`), y ese criterio de cierre «es la prueba de aceptación del plan» (`FPT:L1566-L1567`). Su resultado va al «informe de pruebas de aceptación y de usabilidad» (`FPT:L764`). Qué no es: la demostración de una sola historia ante un compañero, que es el punto 1 de terminado (`PA:L239`). Automatizarla es opcional (§2, desacuerdo 4). El formato del informe es A CONSTRUIR.
- **Preguntas.** Identificadoras: la 9 y la 12. Guías: ¿qué caso falla si el criterio no se cumple? ¿Qué punto de terminado no puedo mostrar hoy? ¿Qué historia del compromiso no tiene su prueba de aceptación vinculada?
- **Metodología.** B: los criterios vienen de la historia (EJ-N7.7, `07-Desarrollo-Tradicional-Scrum.md:L323`). C: vienen de la spec (U-N8.4). Es la misma matriz con dos orígenes, y es la diferencia que el temario muestra en C1.
- **Ejemplos:** EJ-N5.6 y EJ-N5.9.

### U-N5.7 — Plan de pruebas, usabilidad breve y registro de defectos

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E1, E2, E4 |
| Objetivo | Redacta el plan de su porción, con exclusiones, criterio de salida y la forma verificable de las métricas. Conduce la usabilidad breve y registra los defectos |
| Prerrequisitos | U-N5.6; N4 |
| Nivel | Esencial: la usabilidad y el registro de defectos son de la tarea 8 (`PC:L344`), dentro de las 60 h (`PC:L326`, corte T-22); las métricas, de la tarea 4 (`FPT:L623-L625`) |
| Evaluación | Un plan de una página con exclusiones firmadas; un registro de defectos de una sesión; y la parte de usabilidad del «informe de pruebas de aceptación y de usabilidad» (`FPT:L764`) |

- **T-N5.7.1 Plan de pruebas.** Fija los niveles y «bajo qué criterios se entra y se sale» (`TPL:L30`). Resuelve el esfuerzo repartido «por familiaridad y no por riesgo» (`TPL:L34`). Qué no es: el conjunto de casos (`TPL:L42`). La regla para distinguirlos: «si el contenido cambia cuando se agrega un requisito, es un caso» (`TPL:L44`).
- **T-N5.7.2 Usabilidad breve.** Es «a research method in which researchers observe people attempting a realistic task», con facilitador, tareas y participante (https://www.nngroup.com/articles/usability-testing-101/, 2026-12-06). El Plan fija la tarea, el participante y su perfil: «una prueba de usabilidad guiada breve —una tarea: dar de alta un tramo y un bacheo— con un usuario de carga del organismo» (`FPT:L758-L759`; también `FPT:L1801`). Qué no es: un script, ni la «prueba exploratoria» (`PG:L70`). La cifra de participantes de NN/g no se traslada al proyecto: el número es el del Plan.
- **T-N5.7.3 Requisitos no funcionales verificables.** La tarea 4 pide «métricas de rendimiento, usabilidad y mantenibilidad» sin valores (`PC:L340`), y `FPT` da la magnitud de cada una (`FPT:L623-L625`):
  - rendimiento: «tiempo de respuesta de los listados»;
  - usabilidad: «una prueba guiada con un usuario del organismo, breve en el compromiso» (T-N5.7.2);
  - mantenibilidad: «dirección de dependencias entre capas y cobertura de pruebas de las reglas de negocio, de autorización y de trazabilidad», «con pruebas en verde en cada integración».

  Se enseña la forma verificable de cada una, sin fijar valores (K21). La guía de rendimiento y la de cobertura por regla son A CONSTRUIR: la base excluye la carga y la cobertura como métrica (`TG/README.md:L53-L55`). La cobertura entra por regla, no como meta de porcentaje total (`TPL:L225`). La dirección de dependencias tiene un ejemplo existente, la prueba de arquitectura de `LE@1f02f40` (EJ-N5.14); su nivel se resuelve en la integración con N1 (§6).
- **Preguntas.** Identificadoras: la 10 y la 11. Guías: «¿Qué se decidió deliberadamente no probar, y quién firmó esa decisión?» (`TPL:L232`). «¿El criterio de salida está escrito antes de la fase de prueba?» (`TPL:L234`).
- **Metodología.** B: el plan va en la tarea 4 y la ejecución en la 8. C: el plan sale de la spec (N8). La sesión de usabilidad es igual en B y en C.
- **Ejemplos:** EJ-N5.6, EJ-N5.10 y EJ-N5.14.

### U-N5.8 — La prueba en la integración continua y como verificación de la spec

| Campo | Valor |
| --- | --- |
| Foco y escenarios | C y derivado (N6); E4 |
| Objetivo | Corre las suites en el pipeline con la base en contenedor, y dice qué criterio de la spec cubre cada prueba |
| Prerrequisitos | U-N5.4; N6; U-N8.4 |
| Nivel | Complementario. Terminado pide «integrada, y el sistema levanta desde cero» (`PA:L239`, punto 4), sin nombrar un pipeline; la tarea 4 pide «pruebas en verde en cada integración» (`FPT:L625`), tampoco con pipeline. N6 fija si el pipeline es esencial |
| Evaluación | El pipeline en rojo por una prueba rota a propósito, y en verde después |

- **T-N5.8.1 Suites en el pipeline.** El ejemplo existente son los workflows de Lab-E2E (R3 §1.1). El dueño del pipeline es N6.
- **T-N5.8.2 Pruebas generadas con IA.** El temario SDD las incluye en «Testing asistido por IA» (`IN/Temario-SDD-En-Dot.NET.md:L434-L442`). Qué no es: una prueba que se acepta sin verla fallar. Aplicar acá el filtro L291 de `Mesa-De-Expertos-A-Pedido` es una analogía y criterio de esta comisión.
- **Preguntas.** Identificadora: la 13. Guías: ¿qué criterio de la spec no tiene prueba? ¿Esta prueba generada se vio en rojo?
- **Metodología.** B: el pipeline corre las suites de la porción en cada integración, con la base en contenedor (N6). C: además, cada criterio de la spec se traza a su prueba, en la matriz que comparte con EJ-N8.9, y la prueba generada se ve en rojo antes de aceptarse.
- **Ejemplos:** EJ-N5.12.

## 5. Tabla consolidada de ejemplos

Las rutas de los existentes se verificaron con `ls` o `git ls-tree` el 2026-12-06. Los ejemplos de Movilidad Urbana copian el patrón, no el dominio (K13).

| Id | Tema | Tipo | Estado | Ruta o descripción | Escenario | Aporte a Relevamiento-Tramos-Viales-V1 |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N5.1 | T-N5.2.1 | puntual | existente | `LE/tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs` | — | Molde de la unitaria del tramo |
| EJ-N5.2 | T-N5.3.1 | puntual | existente | `LE/tests/MovilidadUrbana.ApiWeb.Tests/ApiWebApplicationFactory.cs` y `LocalidadesTests.cs` (SQLite) | — | Molde de la integración en proceso |
| EJ-N5.3 | T-N5.5.1 | puntual | existente | `LE/tests/MovilidadUrbana.E2ETests/`; guías `E2E-00` a `E2E-04` en `E2G/` | — | Molde del E2E |
| EJ-N5.4 | T-N5.5.2 | puntual | existente sólo en `LE@1f02f40` | `tests/MovilidadUrbana.UnitTests/Componentes/*Tests.cs`, con `bunit` 2.15.2 (`git show`, csproj L12). No está en el clon (K17) | — | Molde de la prueba de componente |
| EJ-N5.5 | T-N5.5.3 | puntual | existente | `LE/tests/MovilidadUrbana.MAUI.Tests/TestEnvironment.cs` | — (C2) | Contraste para la captura sin conexión (K14) |
| EJ-N5.6 | T-N5.6.1, T-N5.7.1 | puntual | existente | `TPL` y `TCS` (plantillas) | — | Plan y casos del proyecto |
| EJ-N5.7 | T-N5.1.1, T-N5.2.1 | puntual | A CONSTRUIR | Unitarias de «sin ruta o código → incompleto» (`PA:L265`). N1 o N2 deciden en qué capa vive la regla | E1 | Regla del tramo probada |
| EJ-N5.8 | T-N5.4.1, T-N5.4.2, T-N5.4.3 | integración | A CONSTRUIR | PostGIS de la base del compose (E4) con la cuenta de la app: escrituras del tramo y del bacheo, fecha y autor, y rechazo de la suplantación (`FPT:L754-L756`). Testcontainers, opcional | E2, E4 | Escritura del tramo y del bacheo verificada |
| EJ-N5.9 | T-N5.6.1, T-N5.6.3, T-N5.6.4 | puntual | A CONSTRUIR | Matriz criterio → caso del alta del bacheo, lista de terminado e informe de la prueba de aceptación del compromiso (`FPT:L757`, `L764`), con datos sintéticos (K22) | E2 | Trazabilidad de la historia a la prueba |
| EJ-N5.10 | T-N5.7.2 | puntual | A CONSTRUIR | Guion de usabilidad guiada breve, una tarea (alta de tramo y de bacheo) con un usuario de carga del organismo (`FPT:L758-L759`), y formato del registro de defectos | E1, E2 | El flujo validado con una persona |
| EJ-N5.11 | T-N5.5.1 | puntual | A CONSTRUIR (opcional) | E2E Playwright del alta del tramo en el panel | E1 | Promesa de la pantalla |
| EJ-N5.12 | T-N5.8.1, T-N5.8.2 | integración | A CONSTRUIR | Pipeline con unitarias e integración contra PostGIS; comparte la matriz con EJ-N8.9 | E4 | Demostración desde cero en verde |
| EJ-N5.13 | T-N5.4.2 | puntual | A CONSTRUIR (complementario) | Casos de los Bloques 1 y 2: acceso de consulta, límites de la cuenta de técnico, QGIS, geometría fuera de la provincia y código repetido (`PA:L131`, `L226`; `FPT:L754-L756`) | E3 | QGIS y la aplicación conviven |
| EJ-N5.14 | T-N5.7.3 | puntual | existente sólo en `LE@1f02f40` | `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` (`git ls-tree`). No está en el clon (K17) | — | Molde de la métrica «dirección de dependencias entre capas» (`FPT:L624`) |

## 6. Dependencias

| Dirección | Núcleo | Qué | Frente al mapa §3 |
| --- | --- | --- | --- |
| Toma | N1 | Domain y Application probables; la unitaria abre en U-N1.5 | Igual |
| Toma | N1 | Prueba de arquitectura para la métrica «dirección de dependencias entre capas» (`FPT:L624`; EJ-N5.14) | **Diferencia declarada:** N1 la marca opcional porque «el Plan no la pide» (`01-Arquitectura-Clean-NET-Y-Dependencias.md:L227`), y `FPT:L624` la pide como métrica. Decide la integración |
| Toma | N2 | Esquema, semilla, cuentas y base real (`02-Persistencia-Y-Esquema-Versionado.md:L327`) | Igual |
| Toma | N3, N4, N9 | Endpoints y autorización; pantallas y flujo del alta; geometría y «fuera de la provincia» | Igual |
| Toma | N6 | Base en contenedor (la del compose, variante esencial de U-N5.4) y pipeline | Igual |
| Toma | N7 | Criterios y definición de terminado | **Diferencia declarada:** N7 entrega «aceptación automatizada» (L74); N5 la toma demostrada y trazada, con la automatización como opcional |
| Entrega | N8 | Unitarias e integración para la matriz criterio → prueba (`08-Desarrollo-Asistido-IA-SDD.md:L383`) | Igual |
| Entrega | NI | EJ-N5.8, EJ-N5.9 y EJ-N5.10 para el caso de estudio | Igual |

## 7. Contradicciones asignadas

**K17 — índices y clon de LE atrasados.** Medido el 2026-12-06 [E1]:
- el clon local (`59399ba`) tiene 7 suites en `LE/tests/` (`ls`);
- `LE@1f02f40` tiene 8, entre ellas `MovilidadUrbana.Asistente.Bateria`, y además `Componentes/` (bUnit) y `Arquitectura/ArquitecturaTests.cs` (`git ls-tree`);
- `TG/README.md:L8` ancla la guía al commit `946d023`, y `PAN:L989` dice que el laboratorio no usa bUnit;
- R3 cuenta 443 casos en UnitTests con `grep` sobre el índice, mientras que `TG/README.md:L26` dice 49.

**Resolución.** Cada ejemplo existente se cita como `ruta@commit`. El que está sólo en el remoto se marca así. Ningún recuento entra como hecho: la segunda instancia cuenta corriendo las pruebas, con la salida capturada (G2 de N10 §7.3). Actualizar el clon o la guía no es de esta corrida (`002` §5, restricción 3) [E4], y queda como insumo (§8).

**K20 — testing sin unidad en ningún temario** (R4 §5, L143). Los temarios traen listas de tipos (`IN/Temario-Stack-Dot-NET.md:L378-L385`; `IN/Temario-SDD-En-Dot.NET.md:L434-L442`; `IN/Temario-Web-API-Authentificacion.md:L627-L638`), sin criterio. **Resolución:** N5 construye sus unidades desde `TG/`, `E2G/`, `TPL`, `TCS` y el Plan. De los temarios toma lo que el Plan necesita: unitarias, integración, API, persistencia y dobles. La seguridad que el Plan pide entra aunque la base no la trate: las pruebas de autorización y de suplantación (`PC:L344`; T-N5.2.3, T-N5.4.2). Lo que no está en el Plan ni en la base queda como opcional o fuera, por ejemplo regresión con IA o Postman. La parte de UX de K20 es de N4.

**K21 — requisitos no funcionales sin valores.** Los valores son un producto de la tarea 4 (`PC:L340`): los fija el equipo del proyecto, no el temario. «Sin valores» no es «sin forma»: `FPT:L623-L625` da la magnitud de cada métrica. **Resolución:** el temario no inventa umbrales (F19; `002` §5) [E4]. T-N5.7.3 toma la magnitud de cada métrica y enseña su forma verificable, con «valor: lo fija la tarea 4». Si el tutor de la entidad fija valores, entran con su ancla.

## 8. Insumos para la segunda instancia

| Prioridad | Insumo | Por qué |
| --- | --- | --- |
| 1 | EJ-N5.8 sobre la base del compose, con los casos del compromiso (`FPT:L754-L756`) | Es esencial, no tiene ejemplo y depende de N2 y N6 |
| 2 | EJ-N5.7 y EJ-N5.9, con el informe de aceptación del compromiso | Son la entrada de la definición de terminado y de la aceptación de la tarea 8 |
| 3 | Guías de U-N5.1 a U-N5.4 con la plantilla de N10 §4, adaptando `PAN` y `TUA` al dominio vial | `PAN` ya usa la forma de pregunta con la respuesta primero |
| 4 | EJ-N5.10, la guía de U-N5.7 y las guías de las métricas de T-N5.7.3 | Son de las tareas 8 (3 h en el corte T-22) y 4 |
| 5 | Avisar la deriva de K17 al dueño de Lab-E2E y de Lab-Documentos | Las citas dependen de esa base |
| 6 | U-N5.5, U-N5.8, EJ-N5.11 a EJ-N5.13; la variante Testcontainers de T-N5.4.3 | Opcionales o complementarios |

## 9. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `001:L36`; `002` §1, §4, §5; `00-Nucleos-Y-Cohesion.md` §0, §1, N5, §3, §4, §5 | Foco, restricciones, marco, voces y filas K |
| `N10` §3.2, §4, §5, §6, §7.3 | Forma, nivel, marcas y compuertas |
| `PC:L56`, `L178`, `L230`, `L232`, `L236`, `L237`, `L326`, `L340`, `L344`; `PA:L131`, `L226`, `L239`, `L249-L255`, `L261`, `L265`; `PG:L69`, `L70`, `L216` | Capacidades, niveles, horas, casos de la tarea 8, terminado y prueba exploratoria |
| `FPT:L616`, `L623-L625`, `L754-L759`, `L764`, `L1562`, `L1566-L1567`, `L1801` (commit `fbc6653`); `P:indexes/00_MASTER-INDEX.md:L13-L14` | Métricas de calidad, partición compromiso/Bloques, aceptación del compromiso, usabilidad con un usuario de carga, entregable de la tarea 8, arranque desde cero; vigencia de las horas (T-22) |
| `TUA:L5`, `L98`, `L246`, `L354`, `L368` | Guía de unitarias y dobles; preguntas guía de T-N5.5.3 |
| `LE@1f02f40`: `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` (`git ls-tree`); `01-Arquitectura-Clean-NET-Y-Dependencias.md:L227` | EJ-N5.14 y la diferencia con N1 |
| `PAN:L466`, `L478`, `L514`, `L529`, `L568`, `L606-L618`, `L728`, `L989`, `L1030`, y §3.1, §5.1, §5.3, §7.1, §7.6, §10 (LD: último commit de `Guides/Testing`, `257d4aa`) | Niveles, dobles, base real, pregunta de la prueba, prueba vista en rojo |
| `TG/README.md:L8`, `L24-L38`, `L53-L55`; `E2G/` (`E2E-00` a `E2E-04`; `Del-Requerimiento-Al-Caso.md:L18`, `L242-L296`; `Template-SDD-Aplicado.md:L116`) | Mapa del conjunto, exclusiones, E2E, del requerimiento al caso |
| `TPL:L30`, `L34`, `L42`, `L44`, `L225`, `L232-L234`; `TCS:L42`, `L106` | Plan y casos de prueba |
| `LE/tests/` (`ls`, `59399ba`); `LE@1f02f40` (`git ls-tree`, `git show`) | Ejemplos existentes y K17 |
| R1 §2, §3; R3 §1.1, §2; R4 §5; R6 §5 (con sus URL de Microsoft Learn, 2026-12-06) | Relevamiento; unitaria e integración en .NET |
| `IN/Temario-Stack-Dot-NET.md:L378-L385`; `IN/Temario-SDD-En-Dot.NET.md:L434-L442`; `IN/Temario-Web-API-Authentificacion.md:L627-L638` | K20 |
| `Knowledge-Mesa-De-Expertos-A-Pedido.md:L291` (@ 4947314) | «Una prueba que no se vio fallar no cierra» |
| https://dotnet.testcontainers.org/modules/postgres/; https://github.com/postgis/docker-postgis; https://bunit.dev/; https://www.nngroup.com/articles/usability-testing-101/ (todas 2026-12-06) | Testcontainers sin PostGIS; imagen `postgis/postgis`; bUnit; usabilidad |

**Investigación propia.** Cero búsquedas y cuatro páginas abiertas por URL: una más que el tope, declarada. Las citas vienen del extractor de WebFetch: su literalidad queda SIN VERIFICAR.

## 10. Lo que revisé y está bien

1. **El Plan sostiene el núcleo.** Pone las pruebas contra base real en el compromiso (`PC:L178`) y enumera los casos de la tarea 8 (`PC:L344`). Las unidades esenciales salen de ahí, no de los temarios.
2. **La base ya trae el método de N10.** `PAN` usa pregunta, «Respuesta» primero y ✅/❌ (`PAN:L466`, `L529`). `TPL` y `TCS` tienen las siete secciones de la plantilla, de «Resumen ejecutivo» a «Anexo» [E1: `grep -n '^## '`].
3. **Las rutas de los ejemplos existentes están verificadas** en el clon o en `1f02f40` (diferencia en K17).

## 11. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N5 | Comisión: documento original |
| 1.1 | 2026-12-06 | aplicador N5 | Aplicación de la refutación (`05-Testing-Variantes-Y-Criterios.refutacion.md`); detalle en `05-Testing-Variantes-Y-Criterios.aplicacion.md` |

Hallazgos aplicados en 1.1:
- **H-N5.1** (P1): «Fuera de alcance» separa lo que la base no cubre de lo que el Plan no pide; seguridad (autorización y suplantación) y las tres métricas de `FPT:L623-L625` entran; la cobertura queda «no como meta». Cambian §1, T-N5.7.3, K20 y K21.
- **H-N5.2** (P1): la usabilidad se ancla en `FPT:L758-L759` (una tarea, un usuario de carga del organismo); la evaluación de U-N5.7 suma el informe de `FPT:L764`. Cambian §1 (actores), §2 (desacuerdo 3), T-N5.7.2 y EJ-N5.10.
- **H-N5.3** (P1): T-N5.4.2 se parte según `FPT:L754-L756` (compromiso esencial; Bloques complementario); cambian la pregunta 6, EJ-N5.8 y EJ-N5.13.
- **H-N5.4** (P2): nuevo T-N5.6.4, prueba de aceptación del compromiso y su informe (`FPT:L757`, `L1566-L1567`, `L764`); pregunta 12; desacuerdo 4 y EJ-N5.9.
- **H-N5.5** (P2): la pregunta 7 excluye a la persona real y pone la usabilidad en su «qué no es»; la 9 dice «historia».
- **H-N5.6** (P2): la base del compose es la variante esencial; Testcontainers, opcional y declarado como agregado; la medición sale de la prioridad 1 (§2, T-N5.4.3, §8).
- **H-N5.7** (P2): `TUA` se asigna a U-N5.2; EJ-N5.14 (prueba de arquitectura en `LE@1f02f40`) para la métrica de dependencias; diferencia con N1 declarada en §6.
- **H-N5.8** (P2): U-N5.8 con identificadora (pregunta 13) y metodología; T-N5.5.3 con preguntas.
- **H-N5.9** (P3): las horas se declaran del corte T-22 (§4, §2, §8).

Sigue: integración (WF3) · presidencia
