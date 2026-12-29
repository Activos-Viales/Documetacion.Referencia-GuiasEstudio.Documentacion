# Testing con sus variantes y criterios

**Foco del temario:** derivado del foco F6 («se desgajan el testingcon sus variantes y creterios de desarrollo», `001:L36`); núcleo N5, sección 5.4.2 del temario de guías de estudio del proyecto de activos viales.

| Campo | Valor |
| --- | --- |
| Versión | 1.0 |
| Fecha | 2026-12-06 |
| Origen | Núcleo N5 (`CT/OUTPUTs/Bitacoras/Nucleos/05-Testing-Variantes-Y-Criterios.md`, v1.1) y temario §5.4.2; expediente `0001-Temario-Activo-Viales` |
| Lectores | Autores de la segunda instancia, docentes y estudiantes avanzados |

## Índice

1. [Propósito y alcance](#1-propósito-alcance-y-lugar-en-el-temario) · 2. [Mapa y cadena de preguntas](#2-mapa-conceptual-y-cadena-de-preguntas) · 3. [Unidades y temas](#3-unidades-y-temas) · 4. [Ejemplos](#4-ejemplos) · 5. [Evaluación y nivel](#5-evaluación-y-nivel) · 6. [Relación con otros temas](#6-relación-con-otros-temas) · 7. [Insumos](#7-insumos-para-la-segunda-instancia) · 8. [Fuentes](#8-fuentes)

**Siglas.** La raíz es `/vm_ext/workspaces/workspace-dev`. `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`; `NUC/` = `CT/OUTPUTs/Bitacoras/Nucleos/` (los núcleos, que no son los documentos hermanos de §6); `IN/` = `CT/INPUTs/`; `001` y `002` = la evidencia 001 y la actuación 002 del expediente; R1 a R6 = los relevamientos de `CT/OUTPUTs/Bitacoras/Relevamiento/`. `LD/` = `LAB/Lab-Documentos/Lab-Documentos/`; `P:` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/`. `LE/` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/`; `LE@1f02f40` = la revisión que indexa su base de conocimiento (`git ls-tree`, `git show`). `TG/` = `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/Test-Guide/`; `PAN` = `TG/Panorama-De-Pruebas-Automatizadas.md`; `TUA` = `TG/Pruebas-Unitarias-Y-Arquitectura.md`; `E2G/` = `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/`; `TPL` y `TCS` = `Test-Plan.md` y `Test-Cases.md` de `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/60-Desarrollo/`. `PC`, `PA`, `PG` = `P:indexes/01_PLAN-CUERPO.md`, `02_PLAN-ANEXOS.md`, `05_GLOSARIO-Y-REFERENCIAS.md` del Plan de Trabajo; `FPT` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md` (commit `fbc6653`), la fuente primaria que `PC` y `PA` resumen (`P:indexes/00_MASTER-INDEX.md`, «Fuente primaria»); donde dice más que el índice, se cita `FPT`. `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`. SUT = sistema bajo prueba.

**Marcas.** SIN VERIFICAR, ILUSTRATIVO y A CONSTRUIR, del núcleo. Las citas a archivo y línea son [E2] salvo que se marque otra clase; [E1] = medido.

## 1. Propósito, alcance y lugar en el temario

**Propósito.** Enseña a un novel a decidir qué probar, con qué tipo de prueba y cuándo una prueba demuestra algo.

**Relación con los tres focos.** **A (N1):** «Cada prueba responde una sola pregunta, con el sistema bajo prueba más chico que pueda responderla; la arquitectura decide qué tan chico puede ser» (`PAN:L1030`). **B (N7):** la prueba verifica el criterio «dado, cuando, entonces» (`PG:L69`) y la definición de terminado (`PA:L239`). **C (N8):** N8 pide a este tema «Los criterios de la spec como fuente de casos de prueba» (`NUC/08-Desarrollo-Asistido-IA-SDD.md:L391`).

**Capacidades del Plan que cubre** (R1 §3). Ítem 10: unitarias e integración «contra PostgreSQL con PostGIS real» (`PC:L237`), aceptación y usabilidad (`PC:L344`); las métricas de calidad de la tarea 4: rendimiento, usabilidad y mantenibilidad (`FPT:L623-L625`); y en parte los ítems 1 (reglas «probadas sin base ni pantalla», `PC:L230`), 3 («cada caso de uso se expone y se prueba antes de su pantalla», `PC:L232`) y 13 (fecha y autor «sin suplantación, con prueba», `PA:L261`). El ítem 16, «Prueba exploratoria», **no es de este tema**: el Plan la define como «Programa mínimo, con tope de horas y en una rama que no se integra, para reducir un riesgo; aquí, importar un KMZ» (`PG:L70`), un estudio de factibilidad; se nombra sólo como «qué no es» (T-N5.7.2).

**Escenarios, contextos y actores.** Escenarios E2 y E4 del mapa del temario (alta de un activo y bacheo; demostración en otra computadora, con contenedores desde cero); se suman E1, porque la usabilidad del Plan recorre el «alta de un tramo y un bacheo», y E3, porque se pide probar que «la aplicación no pisa a QGIS» (`PC:L344`), caso que el Plan deja para los Bloques (`FPT:L754-L756`); U-N5.6 usa E7. Contextos: C1 (de dónde sale el caso), C3 (60 h o Bloques), C5 («tramo incompleto»); C2 (móvil) y C4 en unidades puntuales. Actores: el practicante B, «referente de pruebas» de la tarea 8 (`PC:L326`); el compañero que revisa (`PA:L239`); en la usabilidad, «un usuario de carga del organismo» (`FPT:L758-L759`).

**Fuera de alcance.** Se separa lo que la base no cubre de lo que el proyecto no necesita.
- **Lo que la base no cubre y el Plan no pide:** carga, mutación y contrato entre servicios. La base declara que no cubre «pruebas de carga, de contrato entre servicios, de mutación, de seguridad ni de cobertura como métrica», porque «nada del laboratorio lo ejercita» (`TG/README.md:L53-L55`). En `FPT`, `grep -c -i` de «mutaci», «contrato entre» y «pruebas de carga» da 0 [E1, 2026-12-06].
- **Lo que la base no cubre y el Plan sí pide no queda fuera:** las pruebas de autorización y de suplantación de la tarea 8 (`PC:L344`), que son de seguridad (T-N5.2.3, T-N5.4.2), y las tres métricas de calidad de la tarea 4 (`FPT:L623-L625`), que van a T-N5.7.3 con material A CONSTRUIR.
- **La cobertura como meta:** «La métrica que conviene no seguir como objetivo es el porcentaje de cobertura total» (`TPL:L225`). No es un tema ausente: la cobertura de las reglas de negocio, de autorización y de trazabilidad entra como métrica de mantenibilidad (`FPT:L624-L625`, T-N5.7.3).
- **De los temarios de entrada** (`IN/Temario-Stack-Dot-NET.md:L378-L385`; `IN/Temario-SDD-En-Dot.NET.md:L434-L442`; `IN/Temario-Web-API-Authentificacion.md:L627-L638`), que traen listas de tipos sin criterio, se toma lo que el Plan necesita: unitarias, integración, API, persistencia y dobles. Lo que no está en el Plan ni en la base queda como opcional o fuera, por ejemplo regresión con IA o Postman. La parte de UX es de N4.

**Vigencia de las horas.** Son las del corte T-22 del Plan; después hubo un plan T-24 «sin horas por tarea» (`P:indexes/00_MASTER-INDEX.md:L13-L14`). En ese corte, la tarea 8 tiene 3 h (`PC:L326`) y las tareas 6 y 7 suman «10 h por practicante (13 con la tarea 8)» (`PC:L56`). Las unitarias y la integración se practican dentro de las tareas 6 y 7, porque la definición de terminado las exige (`PA:L239`, puntos 2 y 3). Las horas por unidad no tienen fuente: las mide el piloto de N10 §8.2.

**Lugar en el caso de estudio** (temario §7; incrementos del corte T-22: si rige T-24, se rehacen). I1, esqueleto (36 h): U-N5.1 y U-N5.2 sobre la entidad de ejemplo, con la prueba de dirección de dependencias en verde. I2, porción A (39 h): U-N5.2 sobre el tramo y U-N5.3 en su parte de alta en proceso (201 y 400), sin la matriz de niveles. I4, porción C (46–49 h): U-N5.3 en la matriz nivel × operación (200 y 403), y U-N6.4 → U-N6.5 → U-N5.4. I5, cierre desde cero (51–60 h): U-N5.6 y U-N4.7 → U-N5.7. I6 e I7, Bloques 1 y 2: U-N5.4 con las demás cuentas. En X, opcionales: E2E y CI condicionada. La prueba de dirección de dependencias es la PdC-4.

## 2. Mapa conceptual y cadena de preguntas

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

La prueba de arquitectura (T-N5.7.3) no tiene pregunta en esta cadena; su pregunta es A CONSTRUIR.

## 3. Unidades y temas

Fichas según N10 §5.1 y §5.2; cada tema: qué es, qué resuelve, qué no es, pregunta (de §2) con guías y ejemplos. Metodología común: B toma el caso de la historia y la tarea 8, C de la spec; en los dos, escribir la prueba, verla en rojo, corregir.

### U-N5.1 — Qué es una prueba y qué tipos hay

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E1, E2; C1 |
| Objetivo | Reescribe una afirmación como la pregunta de una prueba y elige su nivel con el SUT más chico |
| Prerrequisitos | U-N1.2 |
| Nivel | Esencial: prerrequisito de las «pruebas contra base real» del compromiso (`PC:L178`) |
| Evaluación | Clasifica cinco afirmaciones del caso del tramo por nivel y dice qué ve cada nivel que el otro no |

**T-N5.1.1 La pregunta de la prueba.** Una prueba responde «una sola» pregunta (`PAN:L728`); «¿Funciona el alta?» abarca varias capas y hay que partirla (`PAN` §7.1, ⚠️). No es «¿Está bien la app?», que «no es una pregunta que una prueba pueda responder» (`PAN` §7.1, ❌). Pregunta 1. Guías: ¿qué ve esta prueba que otra más barata no ve?; ¿cuál es el SUT más chico?; cierre: ¿cuándo no conviene automatizar? Ejemplos: EJ-N5.1, EJ-N5.7.

**T-N5.1.2 Los tres niveles.** «Unitaria, integración y de extremo a extremo», las respuestas a «¿cuánto de lo real participa?» (`PAN:L466`). Microsoft define la unitaria como «a test that exercises individual software components or methods», una prueba que ejercita componentes o métodos individuales (R6 §5, https://learn.microsoft.com/en-us/dotnet/core/testing/). No es una escalera de calidad (`PAN` §3.1). Pregunta 2. Ejemplos: EJ-N5.1, EJ-N5.7.

**T-N5.1.3 Pirámide y trofeo.** Pirámide de Cohn (resumida por Fowler) y trofeo de Dodds «coinciden en lo que importa: la de interfaz es la más cara y no puede ser la única» (`PAN` §3.2, L478 y ss.; [B: 1] y [B: 4] de `PAN` §10, consultadas por la guía el 2026-09-12 y no reabiertas). Sin pregunta propia: usa las de T-N5.1.1 y T-N5.1.2.

**Metodología.** B: parte del criterio de la historia. C: parte del criterio de la spec. En los dos casos, el novel lo reescribe como pregunta y lo ubica en el mapa de `TG/README.md:L24-L38`.

### U-N5.2 — Unitarias de reglas y dobles

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A (Domain y Application); E1, E2; C4 |
| Objetivo | Escribe la unitaria de una regla del tramo con preparar-actuar-verificar, y la ve fallar una vez |
| Prerrequisitos | U-N1.4 y U-N1.5: la unitaria abre en N1 (`NUC/01-Arquitectura-Clean-NET-Y-Dependencias.md:L41`) |
| Nivel | Esencial: «regla en la capa de aplicación con pruebas unitarias» (`PA:L239`, punto 2); «Unitarias de reglas y autorización» (`PC:L344`) |
| Evaluación | Un caso que pasa y uno que falla, con la falla provocada registrada |

**Material de la base.** `TUA` es la guía que la base dedica al tema. Su «Qué deja» (L5) promete «La definición operativa de «unidad»» y «el criterio para elegir el doble»: §3.1 («¿Qué se prueba de una regla?», L98) para T-N5.2.1 y §5.2 («¿Cómo se elige la clase de doble?», L246) para T-N5.2.2.

**T-N5.2.1 Unitaria pura.** Entrada → salida, sin colaboradores (`PAN:L568`, fila Dominio); ubica el error de la regla «en el lugar exacto» (`PAN` §3.1). No es una prueba con base o pantalla (`PC:L230`). Preguntas 3 y 8. Guía: si alguien rompiera la regla más importante del tramo, ¿qué prueba fallaría? (adaptada de `TPL:L233`). Ejemplos: EJ-N5.1, EJ-N5.7.

**T-N5.2.2 Stub, fake y mock.** Clasificación de Meszaros, recogida por Fowler ([B: 2] de `PAN` §10); criterio para elegir la clase de doble en `TUA` §5.2. Sirve para aislar la regla del repositorio. El repositorio como interfaz es «the only approach allowing the comprehensive and reliable stubbing/mocking of the data layer», el único enfoque que permite sustituir la capa de datos de forma completa y fiable (`PAN` §5.1, que cita a EF Core). No sustituye la base para lo que vive en ella (U-N5.4). Pregunta 4. Guía: ¿qué doble usé, y por qué no otro? Ejemplos: EJ-N5.1, EJ-N5.5, con `TUA` como guía de lectura.

**T-N5.2.3 Unitarias de autorización.** El Plan las nombra (`PC:L344`), pero la base no las trata: `grep -rli 'autoriz' TG/` da 0 archivos [E1]. A CONSTRUIR; dependen del modelo de niveles 1 a 4 de N3 (`PA:L249-L255`). Sin pregunta propia: usa la 3 y la 8.

**Metodología.** B: la regla sale del diccionario y de la historia. C: sale de la spec, y la unitaria se escribe antes que el código (U-N8.3).

### U-N5.3 — Integración en proceso de la API

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A (adaptador de entrada); E1, E2 |
| Objetivo | Prueba un endpoint del tramo dentro del proceso y verifica el estado y el cuerpo |
| Prerrequisitos | U-N5.2; U-N3.1, U-N3.4 |
| Nivel | Esencial: «expuesta en la API […] antes de construir la pantalla» (`PA:L239`, punto 3; `PC:L232`) |
| Evaluación | Un alta que da 201 y una inválida que da 400, cada una con su falla provocada, como «200 en vez de 201» (`PAN` §7.6) |

La unidad se parte en dos pasos: el alta en proceso (201 y 400, pide U-N3.1) y la matriz nivel × operación (200 y 403, pide U-N3.4).

**T-N5.3.1 `WebApplicationFactory`.** «Integration tests evaluate an app's components on a broader level than unit tests»: evalúan los componentes a un nivel más amplio que la unitaria, con `WebApplicationFactory` y `TestServer` (R6 §5, https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests). Resuelve una cosa: comprobar que las piezas encajan (`PAN` §3.1). No es E2E, por el contraejemplo de `PAN:L529`. Pregunta 5. Guías: ¿qué entra por memoria y qué entraría por la red?; ¿qué base usa la fábrica, y qué no puede verificar con ella? Ejemplos: EJ-N5.2 (sobre SQLite: sirve para el mecanismo, no para la base del proyecto).

**Metodología.** B y C sólo difieren en el origen del caso (U-N5.6).

### U-N5.4 — Integración contra PostgreSQL con PostGIS real

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A (Infrastructure); E2 y E4 en el compromiso, E3 en los Bloques; C3, C5 |
| Objetivo | Escribe en PostGIS con la cuenta de la aplicación y verifica fecha, autor y el rechazo de la suplantación |
| Prerrequisitos | U-N5.3; U-N2.2 a U-N2.4; U-N6.5 (base en contenedor) |
| Nivel | Esencial con la cuenta de la app: «Pruebas de escritura contra PostGIS real con las cuentas reales», compromiso con la cuenta de la app y Bloque 1 con las de técnico y consulta (`PA:L131`). Lo de técnico y consulta es complementario (`PA:L226`) |
| Evaluación | Fecha y autor, y suplantación en rojo y en verde, contra la base levantada desde cero |

**T-N5.4.1 Por qué base real.** La integración va «contra PostgreSQL con PostGIS real, con la cuenta de cada vía, porque parte de las reglas viven en la base» (`PC:L237`). EF Core: «We recommend that developers have good test coverage of their application running against their actual production database system» (`PAN:L610`), es decir, buena cobertura contra el motor real de producción. No es probar contra SQLite, que «does not guarantee the same results» (`PAN:L618`): no garantiza los mismos resultados. Pregunta 6. Guías: ¿qué regla vive en la base y no en el código?; ¿con qué cuenta escribe esta prueba, y qué cambiaría con otra? Ejemplos: EJ-N5.8.

**T-N5.4.2 Los casos del Plan, partidos por alcance.** La tarea 8 los enumera (`PC:L344`); el Plan los reparte: «En el compromiso, las de las escrituras del tramo y del bacheo con la cuenta de la aplicación, incluidos la fecha, el autor y el rechazo de la suplantación por esa vía; las demás, en los Bloques 1 y 2» (`FPT:L754-L756`). *Esencial:* esas escrituras con fecha, autor y rechazo de la suplantación. *Complementario:* límites de la cuenta de técnico, «la aplicación no pisa a QGIS», geometría fuera de la provincia, código repetido, tramo incompleto y acceso de consulta; la geometría no entra antes porque el primer incremento es «sin datos espaciales» (`FPT:L616`). Sin pregunta propia: comparte la de T-N5.4.1. Ejemplos: EJ-N5.8, EJ-N5.13.

**T-N5.4.3 Aislar la base.** Principio: «base real, salvo que sea imposible» (`PAN:L606`). *Variante esencial:* la base del Compose del proyecto (`PC:L236`: «base, API y panel en contenedores levantados juntos»), la misma que terminado levanta «con contenedores desde cero» (`FPT:L1562`). *Variante opcional, agregada por la comisión que armó el temario:* un contenedor por corrida con `Testcontainers.PostgreSql` (https://dotnet.testcontainers.org/modules/postgres/, 2026-12-06) y la imagen `postgis/postgis` (https://github.com/postgis/docker-postgis, 2026-12-06). La imagen `postgres:15.1` es la del ejemplo de esa página, no la del proyecto, y la página no menciona PostGIS: la combinación queda SIN VERIFICAR, sin una medición previa que condicione lo esencial. `PAN` §5.3 lo trata sobre SQLite; su traslado a PostGIS es A CONSTRUIR. Sin pregunta propia: comparte la de T-N5.4.1.

**Metodología.** B: los casos salen de la tarea 8. C: de la matriz de U-N8.4. La base se levanta como en E4 (N6). En el laboratorio no hay prueba contra PostgreSQL: `LE/tests/*/*.csproj` no incluye Npgsql ni Testcontainers [E1: 10 paquetes; R3 §2].

### U-N5.5 — Pruebas de la superficie: E2E y componentes

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado (N4); E1; C2 |
| Objetivo | Escribe un E2E de una promesa del alta del tramo, con localizadores accesibles |
| Prerrequisitos | U-N5.3; N4 |
| Nivel | Opcional: el Plan no nombra E2E (`grep -n -i 'playwright\|e2e\|extremo a extremo'` sobre `PC` y `PA` da 0 líneas [E1, 2026-12-06]) |
| Evaluación | Un caso que falla si la promesa no se cumple |


**T-N5.5.1 E2E con Playwright.** «La E2E entra por donde entra la persona» (`PAN:L514`). Material: de `E2E-00` (`E2G/Beginner-Guide.md`) a `E2E-04` (`E2G/Del-Requerimiento-Al-Caso.md`) [E1: `grep -m1 '^doc_id'`]. Pregunta 7. Guías: ¿qué promesa le hago a la persona en esta pantalla?; ¿qué ve cuando no pudo? Ejemplos: EJ-N5.3, EJ-N5.11.

**T-N5.5.2 Componentes con bUnit.** «bUnit is a testing library for Blazor Components», sobre «xUnit, NUnit, MSTest and TUnit»: una biblioteca de pruebas para componentes Blazor (https://bunit.dev/, 2026-12-06). No es E2E, porque no abre un navegador (`PAN:L989`). Sin pregunta propia: comparte la de T-N5.5.1. Ejemplos: EJ-N5.4.

**T-N5.5.3 Móvil (C2).** El ViewModel con dobles de la plataforma, y Appium (`TG/Pruebas-De-Interfaz-Por-Pantalla.md`). La carga móvil es la última etapa (R1 §2). Sin pregunta propia: la de T-N5.5.1 (la 7), sobre la superficie móvil. Guías, dos que la base ya formula: «¿Qué queda sin probar acá, y dónde se prueba?» (`TUA:L354`) y «¿Por qué no se puede referenciar el proyecto MAUI desde una prueba?» (`TUA:L368`). Ejemplos: EJ-N5.5.

**Metodología.** Superficie, promesa y estado (`E2E-04`). En C, criterios verificables de la spec de interfaz (`E2G/Template-SDD-Aplicado.md:L116`).

### U-N5.6 — Del criterio de aceptación al caso, y la definición de terminado

| Campo | Valor |
| --- | --- |
| Foco y escenarios | B y C; E2, E7; C1 |
| Objetivo | Traza un criterio «dado, cuando, entonces» a casos por nivel, verifica los seis puntos de terminado, y ejecuta e informa la prueba de aceptación del compromiso |
| Prerrequisitos | U-N7.3; U-N5.1 |
| Nivel | Esencial: terminado es de la tarea 4 (`PC:L340`; `PA:L239`); la aceptación del compromiso, de la tarea 8 (`FPT:L757`) |
| Evaluación | Matriz criterio → caso del alta del bacheo, demostrada ante un compañero; y la parte de aceptación del «informe de pruebas de aceptación y de usabilidad» (`FPT:L764`), con cada prueba vinculada a su historia |

**T-N5.6.1 Criterio y caso.** El caso es «la verificación instrumentada» de la condición; no es el criterio de aceptación, que «pertenece al requisito» (`TCS:L42`). La trazabilidad va de `RF-` a `TC-` (`TCS:L106`). Sin pregunta propia: usa la 9 y la 12. Ejemplos: EJ-N5.6, EJ-N5.9.

**T-N5.6.2 Del requerimiento al caso.** Preguntas P1 a P5 de `E2G/Del-Requerimiento-Al-Caso.md:L242-L296` («método propuesto», L18). Entra aquí y no en U-N5.5 porque no depende de la herramienta. Complementaria, sin pregunta propia.

**T-N5.6.3 Definición de terminado.** Los seis puntos de `PA:L239`, con *The Scrum Guide* como referencia [25] (`PG:L216`). No es «compila y pasa». Los puntos 4 a 6 piden revisión, arranque desde cero, fecha y autor, y documentación. Pregunta 9. Guías: ¿qué caso falla si el criterio no se cumple?; ¿qué punto de terminado no puedo mostrar hoy? Ejemplos: EJ-N5.9.

**T-N5.6.4 Prueba de aceptación del compromiso.** La tarea 8 pide «Ejecutar las pruebas de aceptación del criterio de cierre del compromiso, con cada prueba vinculada a su historia» (`FPT:L757`), y ese criterio «es la prueba de aceptación del plan» (`FPT:L1566-L1567`); el resultado va al informe (`FPT:L764`). Se demuestra por historia, se traza y se informa al cierre; automatizarla es opcional (U-N5.5). No es la demostración de una sola historia ante un compañero, que es el punto 1 de terminado (`PA:L239`). Pregunta 12. Guía: ¿qué historia del compromiso no tiene su prueba de aceptación vinculada? El formato del informe es A CONSTRUIR. Ejemplos: EJ-N5.9.

**Metodología.** B: los criterios vienen de la historia (EJ-N7.7, `NUC/07-Desarrollo-Tradicional-Scrum.md:L323`). C: de la spec (U-N8.4). Es la misma matriz con dos orígenes, la diferencia que el temario muestra en C1.

### U-N5.7 — Plan de pruebas, usabilidad breve y registro de defectos

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Derivado; E1, E2, E4 |
| Objetivo | Redacta el plan de su porción, con exclusiones, criterio de salida y la forma verificable de las métricas. Conduce la usabilidad breve y registra los defectos |
| Prerrequisitos | U-N5.6; U-N4.7 |
| Nivel | Esencial: usabilidad y defectos son de la tarea 8 (`PC:L344`), dentro de las 60 h (3 h, `PC:L326`, corte T-22); las métricas, de la tarea 4 (`FPT:L623-L625`) |
| Evaluación | Un plan de una página con exclusiones firmadas; un registro de defectos de una sesión; y la parte de usabilidad del «informe de pruebas de aceptación y de usabilidad» (`FPT:L764`) |

**T-N5.7.1 Plan de pruebas.** Fija los niveles y «bajo qué criterios se entra y se sale» (`TPL:L30`); resuelve el esfuerzo repartido «por familiaridad y no por riesgo» (`TPL:L34`). No es el conjunto de casos (`TPL:L42`): «si el contenido cambia cuando se agrega un requisito, es un caso» (`TPL:L44`). Pregunta 10. Guías: «¿Qué se decidió deliberadamente no probar, y quién firmó esa decisión?» (`TPL:L232`); «¿El criterio de salida está escrito antes de la fase de prueba?» (`TPL:L234`). Ejemplos: EJ-N5.6.

**T-N5.7.2 Usabilidad breve.** Es «a research method in which researchers observe people attempting a realistic task», con facilitador, tareas y participante: un método en que se observa a personas intentando una tarea realista (https://www.nngroup.com/articles/usability-testing-101/, 2026-12-06). El Plan fija tarea, participante y perfil: «una prueba de usabilidad guiada breve —una tarea: dar de alta un tramo y un bacheo— con un usuario de carga del organismo» (`FPT:L758-L759`; `FPT:L1801`). Prueba con una persona: este tema fija el procedimiento y N4 los criterios del flujo. No es un script ni la «prueba exploratoria» (`PG:L70`). La cifra de participantes de NN/g no se traslada al proyecto: el número es el del Plan. Pregunta 11. Ejemplos: EJ-N5.10.

**T-N5.7.3 Requisitos no funcionales verificables.** La tarea 4 pide «métricas de rendimiento, usabilidad y mantenibilidad» sin valores (`PC:L340`); `FPT:L623-L625` da la magnitud de cada una:
- rendimiento: «tiempo de respuesta de los listados»;
- usabilidad: «una prueba guiada con un usuario del organismo, breve en el compromiso» (T-N5.7.2);
- mantenibilidad: «dirección de dependencias entre capas y cobertura de pruebas de las reglas de negocio, de autorización y de trazabilidad», «con pruebas en verde en cada integración».

Se enseña la forma verificable de cada una, sin fijar valores, con «valor: lo fija la tarea 4»: los valores son un producto de esa tarea y los fija el equipo del proyecto, no el temario. Si el tutor de la entidad fija valores, entran con su ancla. La guía de rendimiento y la de cobertura por regla son A CONSTRUIR: la base excluye la carga y la cobertura como métrica (`TG/README.md:L53-L55`). La cobertura entra por regla, no como meta de porcentaje total (`TPL:L225`). Sin pregunta propia: comparte la de T-N5.7.1.

*Prueba de arquitectura (esencial).* Falla cuando alguien agrega una referencia prohibida entre capas: el Plan pide una métrica, no una unidad, y esa es su lectura. Las referencias entre proyectos no impiden agregar una referencia prohibida; eso lo detecta la prueba. Molde: EJ-N5.14 (existente sólo en `LE@1f02f40`); la versión local en .NET 10 es A CONSTRUIR (PdC-4 del caso de estudio). N1 la refiere desde U-N1.6. Sin pregunta propia: su pregunta es A CONSTRUIR. Ejemplos: EJ-N5.14.

**Metodología.** B: el plan va en la tarea 4 y la ejecución en la 8. C: el plan sale de la spec (N8). La sesión de usabilidad es igual en B y en C.

### U-N5.8 — La prueba en la integración continua y como verificación de la spec

| Campo | Valor |
| --- | --- |
| Foco y escenarios | C y derivado (N6); E4 |
| Objetivo | Corre las suites en el pipeline con la base en contenedor, y dice qué criterio de la spec cubre cada prueba |
| Prerrequisitos | U-N5.4; N6; U-N8.4 |
| Nivel | Partida (el núcleo la daba complementaria): la parte de CI es opcional condicionada, con el nivel de U-N6.6, porque el Plan dice «CI si se provee» y deja el entorno de CI «a confirmar», con «pruebas locales» (N6 §4, U-N6.6); «pruebas en verde en cada integración» (`FPT:L625`) se cumple con pruebas locales antes de integrar. La parte de verificación de la spec sigue el nivel de N8, sin fuente |
| Evaluación | El pipeline en rojo por una prueba rota a propósito, y en verde después |

**T-N5.8.1 Suites en el pipeline.** Correr las suites de la porción en cada integración, con la base en contenedor (ejemplo: workflows de Lab-E2E, R3 §1.1). El dueño del pipeline es N6; este tema define qué pruebas corren. Pregunta 13. Guía: ¿qué criterio de la spec no tiene prueba? Ejemplos: EJ-N5.12.

**T-N5.8.2 Pruebas generadas con IA.** El temario SDD las incluye en «Testing asistido por IA» (`IN/Temario-SDD-En-Dot.NET.md:L434-L442`). No es una prueba que se acepta sin verla fallar; aplicar el filtro «Una prueba que no se vio fallar no cierra» (`Knowledge-Mesa-De-Expertos-A-Pedido.md:L291`) es analogía y criterio de la comisión que armó el temario. Sin pregunta propia: comparte la de T-N5.8.1. Guía: ¿esta prueba generada se vio en rojo? Ejemplos: EJ-N5.12.

**Metodología.** B: el pipeline corre las suites de la porción en cada integración, con la base en contenedor (N6). C: además, cada criterio de la spec se traza a su prueba, en la matriz que comparte con EJ-N8.9, y la prueba generada se ve en rojo antes de aceptarse.

## 4. Ejemplos

Las rutas de los existentes se verificaron con `ls` o `git ls-tree` el 2026-12-06. Los ejemplos de Movilidad Urbana copian el patrón, no el dominio. «Er» marca un ejemplo existente sólo en `LE@1f02f40`.

### 4.1 Existentes

| Id | Tema | Ruta | Aporte al caso de estudio |
| --- | --- | --- | --- |
| EJ-N5.1 | T-N5.2.1 | `LE/tests/MovilidadUrbana.UnitTests/LocalidadRulesTests.cs` | Molde de la unitaria del tramo |
| EJ-N5.2 | T-N5.3.1 | `LE/tests/MovilidadUrbana.ApiWeb.Tests/ApiWebApplicationFactory.cs` y `LocalidadesTests.cs` (SQLite) | Molde de la integración en proceso |
| EJ-N5.3 | T-N5.5.1 | `LE/tests/MovilidadUrbana.E2ETests/`; guías `E2E-00` a `E2E-04` en `E2G/` | Molde del E2E |
| EJ-N5.4 | T-N5.5.2 | Er: `tests/MovilidadUrbana.UnitTests/Componentes/*Tests.cs`, con `bunit` 2.15.2 (`git show`, csproj L12); no está en el clon | Molde de la prueba de componente |
| EJ-N5.5 | T-N5.5.3 | `LE/tests/MovilidadUrbana.MAUI.Tests/TestEnvironment.cs` (C2) | Contraste para la captura sin conexión |
| EJ-N5.6 | T-N5.6.1, T-N5.7.1 | `TPL` y `TCS` (plantillas) | Plan y casos del proyecto |
| EJ-N5.14 | T-N5.7.3 | Er: `tests/MovilidadUrbana.UnitTests/Arquitectura/ArquitecturaTests.cs` (`git ls-tree`); no está en el clon | Molde de la métrica «dirección de dependencias entre capas» (`FPT:L624`) |

### 4.2 A CONSTRUIR

| Id | Tema | Qué demuestra | Incremento en el caso de estudio · Esc. |
| --- | --- | --- | --- |
| EJ-N5.7 | T-N5.1.1, T-N5.2.1 | Unitarias de «sin ruta o código → incompleto» (`PA:L265`); N1 o N2 deciden en qué capa vive la regla | Regla del tramo probada · E1 |
| EJ-N5.8 | T-N5.4.1 a T-N5.4.3 | PostGIS de la base del Compose con la cuenta de la app: escrituras del tramo y del bacheo, fecha y autor, rechazo de la suplantación (`FPT:L754-L756`); Testcontainers, opcional | Escritura del tramo y del bacheo verificada · E2, E4 |
| EJ-N5.9 | T-N5.6.1, T-N5.6.3, T-N5.6.4 | Matriz criterio → caso del alta del bacheo, lista de terminado e informe de aceptación (`FPT:L757`, `L764`), con datos sintéticos | Trazabilidad de la historia a la prueba · E2 |
| EJ-N5.10 | T-N5.7.2 | Guion de usabilidad guiada breve con un usuario de carga (`FPT:L758-L759`) y formato del registro de defectos | El flujo validado con una persona · E1, E2 |
| EJ-N5.11 (opcional) | T-N5.5.1 | E2E Playwright del alta del tramo en el panel | Promesa de la pantalla · E1 |
| EJ-N5.12 | T-N5.8.1, T-N5.8.2 | Pipeline con unitarias e integración contra PostGIS; comparte la matriz con EJ-N8.9 | Demostración desde cero en verde · E4 |
| EJ-N5.13 (complementario) | T-N5.4.2 | Casos de los Bloques 1 y 2: consulta, cuenta de técnico, QGIS, geometría fuera de la provincia, código repetido (`PA:L131`, `L226`; `FPT:L754-L756`) | QGIS y la aplicación conviven · E3 |

## 5. Evaluación y nivel

**Nivel** (N10 §5.4; mide lo que el proyecto necesita, no la dificultad). *Esencial:* U-N5.1, U-N5.2, U-N5.3, U-N5.6, U-N5.7 y U-N5.4 con la cuenta de la app. *Complementario:* U-N5.4 con las demás cuentas (Bloques 1 y 2). *Opcional:* U-N5.5 y, de U-N5.8, la parte de CI (condicionada); la de verificación de la spec, con el nivel de N8, sin fuente.

**Evaluación.** Se ancla a la definición de terminado (`PA:L239`): U-N5.2 ejercita el punto 2; U-N5.3 y U-N5.4, el 3; U-N5.6, el 1 y la aceptación del compromiso; U-N5.7 y U-N5.8, el arranque desde cero y la verificación en cada integración. Prueba de identificación: dada la pregunta, el novel nombra el concepto y su vecino.

## 6. Relación con otros temas

Documentos hermanos en `CT/ARTIFACTs/Temas/`.
- **Toma de N1** (`01-Arquitectura-Clean-NET-Y-Dependencias.md`): Domain y Application probables; la unitaria abre en U-N1.5. La prueba de arquitectura (`FPT:L624`; EJ-N5.14) es esencial aquí y se refiere desde U-N1.6.
- **Toma de N2** (`02-Persistencia-Y-Esquema-Versionado.md`): esquema, semilla, cuentas y base real (`NUC/02-Persistencia-Y-Esquema-Versionado.md:L327`).
- **Toma de N3** (`03-Web-API-Identidad-Y-Autorizacion.md`): U-N3.1 (alta en proceso) y U-N3.4 (matriz nivel × operación).
- **Toma de N4** (`04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md`): pantallas y flujo del alta; guion de usabilidad (U-N4.7), que este tema planifica y del que registra los defectos.
- **Toma de N6** (`06-Entorno-Contenedores-Git-CICD.md`): base en contenedor (la del Compose) y pipeline, que es de N6.
- **Toma de N7** (`07-Desarrollo-Tradicional-Scrum.md`): criterios y terminado (U-N7.3, U-N7.5); la aceptación se toma demostrada y trazada, con la automatización opcional.
- **Toma de N9** (`09-Mapas-Y-GIS.md`): geometría y «fuera de la provincia» (Bloques).
- **Entrega a N8** (`08-Desarrollo-Asistido-IA-SDD.md`): unitarias e integración para la matriz criterio → prueba (`NUC/08-Desarrollo-Asistido-IA-SDD.md:L383`; U-N8.4 pide U-N5.2 y U-N5.3). **Al caso de estudio** (temario §7): EJ-N5.8, EJ-N5.9 y EJ-N5.10.

## 7. Insumos para la segunda instancia

| Prioridad | Insumo | Por qué |
| --- | --- | --- |
| 1 | EJ-N5.8 sobre la base del Compose, con los casos del compromiso (`FPT:L754-L756`) | Es esencial, no tiene ejemplo y depende de N2 y N6 |
| 2 | EJ-N5.7 y EJ-N5.9, con el informe de aceptación del compromiso | Son la entrada de la definición de terminado y de la aceptación de la tarea 8 |
| 3 | Guías de U-N5.1 a U-N5.4 con la plantilla de N10 §4, adaptando `PAN` y `TUA` al dominio vial | `PAN` ya usa la forma de pregunta con la respuesta primero |
| 4 | EJ-N5.10, la guía de U-N5.7 y las guías de las métricas de T-N5.7.3, con la versión local en .NET 10 de la prueba de arquitectura | Son de las tareas 8 (3 h en el corte T-22) y 4 |
| 5 | Avisar la deriva del clon al dueño de Lab-E2E y de Lab-Documentos | Las citas dependen de esa base |
| 6 | U-N5.5, U-N5.8, EJ-N5.11 a EJ-N5.13; la variante Testcontainers de T-N5.4.3 | Opcionales o complementarios |

**La deriva** [E1, 2026-12-06]: el clon local (`59399ba`) tiene 7 suites en `LE/tests/` (`ls`); `LE@1f02f40` tiene 8, entre ellas `MovilidadUrbana.Asistente.Bateria`, y además `Componentes/` (bUnit) y `Arquitectura/ArquitecturaTests.cs` (`git ls-tree`); `TG/README.md:L8` ancla la guía al commit `946d023`, y `PAN:L989` dice que el laboratorio no usa bUnit; R3 cuenta 443 casos en UnitTests con `grep` sobre el índice, mientras que `TG/README.md:L26` dice 49. Por eso cada ejemplo existente se cita como `ruta@commit`, el que está sólo en el remoto se marca «Er», y ningún recuento entra como hecho: la segunda instancia cuenta corriendo las pruebas, con la salida capturada (G2 de N10 §7.3). Actualizar el clon o la guía no es de esta corrida.

## 8. Fuentes

Fuentes por familia (las líneas están citadas en el texto):
- **Temario y forma:** `001:L36`; `002`; temario §4.4 y §5.4.2; `N10` §3.2 a §7.3.
- **Plan:** `PC`, `PA`, `PG`, `P:indexes/00_MASTER-INDEX.md` y `FPT` (`fbc6653`), con las líneas citadas.
- **Base de pruebas y ejemplos:** `PAN` (`Guides/Testing` en `257d4aa`), `TUA`, `TG/README.md`, `E2G/`, `TPL`, `TCS`, `LE/tests/` (`59399ba`), `LE@1f02f40`.
- **Relevamiento y entradas:** R1, R3, R4, R6 §5 (Microsoft Learn, 2026-12-06); `IN/Temario-Stack-Dot-NET.md:L378-L385`, `IN/Temario-SDD-En-Dot.NET.md:L434-L442` e `IN/Temario-Web-API-Authentificacion.md:L627-L638`.
- **Otras:** `Knowledge-Mesa-De-Expertos-A-Pedido.md:L291` (@ 4947314) y las URL citadas en el texto (2026-12-06), cuya literalidad, tomada de un extractor, queda SIN VERIFICAR.

### Diferencias entre el núcleo y el artefacto

Manda el artefacto, posterior y verificado.
1. **Prueba de arquitectura.** N1 la marcaba opcional; N5 cita `FPT:L623-L625`, que la pide como métrica. Resolución: esencial, en T-N5.7.3.
2. **Aceptación.** N7 entregaba «aceptación automatizada»; el Plan pide demostración y vínculo (`PA:L239`; `PC:L344`). Resolución: se demuestra y se traza; automatizar, opcional.
3. **Otras.** El artefacto parte U-N5.8, fija la base del Compose (`PC:L236`), fija los prerrequisitos de U-N5.3 y U-N5.4, deja T-N5.6.1 y T-N5.7.3 sin pregunta propia y marca las horas como del corte T-22.
