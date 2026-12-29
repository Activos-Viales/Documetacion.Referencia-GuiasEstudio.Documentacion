| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-06 |
| Autor | comisión constructora N3 |
| Corrige | — |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | cabecera y §0 («Mapa de carga», L91); §3.2 (convenciones que no se rompen); §3.3 (filtros de juicio). `Rule-Escalas-De-Juicio` §3.3 (clases de ancla, L105-L126). Base: IA.Knowledge.Base @ 4947314 (`git log -1`, 2026-12-06) |
| Lo que cargué de ellas | Comisión a ciegas respecto de su tanda; clase de ancla en todo hallazgo y un `C` sólo funda una pregunta; lo heredado de otro informe es `C` hasta abrirlo; «comportamiento no es restricción»: lo que un ejemplo hace no obliga al temario |
| Forma aplicada | `N10` §4 (plantilla del tema) y §5 (fichas de unidad y de tema, nivel y evaluación), leídas el 2026-12-06 |

# N3 — Web API REST, identidad y autorización

## Índice

0. [Convención de anclas](#0-convención-de-anclas)
1. [Propósito y alcance del núcleo](#1-propósito-y-alcance-del-núcleo)
2. [Voces de la comisión](#2-voces-de-la-comisión)
3. [Mapa conceptual y cadena de preguntas](#3-mapa-conceptual-y-cadena-de-preguntas)
4. [Plan de unidades](#4-plan-de-unidades)
5. [Tabla consolidada de ejemplos](#5-tabla-consolidada-de-ejemplos)
6. [Dependencias](#6-dependencias)
7. [Contradicciones asignadas (K#)](#7-contradicciones-asignadas-k)
8. [Insumos para la segunda instancia](#8-insumos-para-la-segunda-instancia)
9. [Fuentes](#9-fuentes)
10. [Lo que revisé y está bien](#10-lo-que-revisé-y-está-bien)
11. [Control de cambios](#11-control-de-cambios)

## 0. Convención de anclas

Raíz `/vm_ext/workspaces/workspace-dev`. Los prefijos de `00-Nucleos-Y-Cohesion.md` §0 rigen (`CT/`, `IN/`, `LD/`, `LE/`, `R1`…`R6`). Se suman:

| Sigla | Ruta o URL |
| --- | --- |
| `P:` | `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/` |
| `AUTH` | `IN/Temario-Web-API-Authentificacion.md` |
| `STK` | `IN/Temario-Stack-Dot-NET.md` |
| `REST` | `LD/Guides/RestAPI/RestAPI-Guide.md` (`GUIA-RESTAPI-JWT` 1.0.0 borrador) |
| `JWT/` | `LD/Guides/RestAPI/Ejemplos/RestApiJwt/` |
| `TAUTH` | `LD/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md` |
| `TMIN` | `LD/Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Minimal-APIs-y-Controllers.md` |
| `TPRU` | ídem, `80-Implementacion-en-NET/Pruebas-de-API.md` |
| `IDEA` | `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md` |
| `N10`, `N1`, `N2`, `N8` | `CT/OUTPUTs/Bitacoras/Nucleos/10-…`, `01-…`, `02-…`, `08-…` |
| `MS-APIS` | https://learn.microsoft.com/en-us/aspnet/core/fundamentals/apis (consultada 2026-12-06; actualizada 2026-12-03) |
| `MS-POL` | https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies (consultada 2026-12-06; actualizada 2026-12-02) |
| `MS-SEC` | https://learn.microsoft.com/en-us/aspnet/core/security/app-secrets (consultada 2026-12-06; actualizada 2026-12-04) |

Estado de los árboles, comprobado el 2026-12-06 [E1]: LD en `19fa5b9` con `?? Guides/RestAPI/` en `git status` (sin versionar, K17); LE en `59399ba` (2026-10-27).

## 1. Propósito y alcance del núcleo

### 1.1 Foco y relación con los tres focos (F5)

N3 es el **adaptador de entrada** de la arquitectura del foco A: la guía de Microsoft ubica los «Controllers, Custom Filters, Custom Middleware» en la capa UI, que depende del Core (R6 §3.3) [E2 vía R6, URL con fecha]. Su segundo eje es la seguridad de acceso: quién llama y qué puede hacer.

- **Con el foco B** (N7): un endpoint es la tarea técnica que sale de una historia, y la definición de terminado del Plan exige la regla «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla» (`P:02_PLAN-ANEXOS.md:L239`, punto 3) [E2].
- **Con el foco C** (N8): N8 declara que el contrato OpenAPI forma parte de la spec, «no como derivado» (`N8:L384`, citando `DOC-SDD:L115`) [E2 sobre N8; la cita de DOC-SDD es de N8].

### 1.2 Capacidades del proyecto que cubre (R1 §3)

| Capacidad (R1 §3) | Ancla primaria | Cobertura en N3 |
| --- | --- | --- |
| 3. Web API con OpenAPI; «cada caso de uso se expone y se prueba antes de su pantalla» | `P:01_PLAN-CUERPO.md:L232` [E2] | U-N3.1, U-N3.2 |
| 4. Identidad y autorización en el servidor, cuentas separadas | `P:01_PLAN-CUERPO.md:L232` («usuarios del panel con el sistema de identidad de la plataforma y autorización en el servidor»); `P:02_PLAN-ANEXOS.md:L249-L255`, `L262` [E2] | U-N3.3, U-N3.4 |
| 11. Secretos fuera del repositorio (parte) | `P:02_PLAN-ANEXOS.md:L262` («Contraseñas fuera del repo») [E2] | U-N3.5 |
| 13. Trazabilidad: fecha y autor de toda escritura (parte: el autor) | `P:02_PLAN-ANEXOS.md:L261` [E2] | U-N3.6; la columna y su persistencia son de N2 (U-N2.5) |

### 1.3 Escenarios, contextos y actores

- **E1** (alta de tramo y consulta de sólo lectura): el endpoint de alta y la política de nivel 1 frente a nivel 2. **E2** (alta de bacheo): mismo patrón, segundo recurso. **E3** (QGIS con cuenta propia): QGIS se integra «por datos: conexión directa a PostGIS» (`P:02_PLAN-ANEXOS.md:L259`) [E2], así que su cuenta es de la base (N2) y no pasa por la API; N3 aporta sólo el concepto de cuenta separada y el autor.
- **C1** (B o C): cambia de dónde sale el contrato (tarea en B, spec en C). **C2** (cliente): Blazor Interactive Server usa la cookie de la plataforma; la captura MAUI sin conexión con sesión de 7 días (`IDEA:L108-L110`, `L196`) [E2] es Bloque 3 o NI (K14). **C3** (alcance): rige el nivel de §4.
- **Actores:** usuarios de nivel 1 (consulta) a 4 (administrador) y técnico QGIS (`P:02_PLAN-ANEXOS.md:L249-L253`) [E2]; practicante C, «Acceso y trazabilidad» (`P:01_PLAN-CUERPO.md:L277`) [E2]; la cuenta de la aplicación como servicio (`P:02_PLAN-ANEXOS.md:L262`).

### 1.4 Qué queda fuera

- Pantalla de ingreso y flujo visual: N4. Cuentas y roles de la base: N2 (T-N2.2.2). Mecánica de `WebApplicationFactory` y de pruebas contra base real: N5. Secretos en contenedores y CI: N6.
- Servidores de autenticación propios o externos, OAuth 2.0 y OIDC completos, API Keys, servicio a servicio, mTLS, Zero Trust, multi-tenancy, BFF y autenticación en MAUI (`AUTH:L108-L150`, `L280-L458`, `L532-L541`, `L601-L623`): sólo como mapa opcional (U-N3.7, K19).

## 2. Voces de la comisión

| Voz | Qué aportó | Qué objetó |
| --- | --- | --- |
| V-NET | El contrato oficial: «For new projects, we recommend using Minimal APIs» (`MS-APIS`) [E2]; la política como «a set of one or more authorization requirements» (`MS-POL`) [E2]; el ejemplo `JWT/` | Que el temario enseñe sólo controllers porque los ejemplos existentes los usan |
| V-ACA | La escalera para noveles: HTTP y REST antes que tokens, con `REST` §1 y §2, «el modelo más cercano al pedido» según R2 §4; los niveles anclados a las 60 h | Meter OAuth, OIDC y tres arquitecturas de autenticación (`AUTH` §5 a §7) en un temario de 60 h |
| V-QA | Toda regla de acceso con su prueba negativa: `AUTH:L634-L636` («Pruebas de roles y políticas», «de acceso no autorizado», «con WebApplicationFactory») y la prueba contra la suplantación del Plan (`P:01_PLAN-CUERPO.md:L277`) [E2] | Dar por enseñada una política con sólo el camino feliz: «Un endpoint que carga por identificador y devuelve sin comprobar titularidad pasa cualquier prueba del camino feliz» (`TAUTH:L200`) [E2] |
| V-OPS | Secretos: «Never store passwords or other sensitive data in source code or configuration files» y Secret Manager «for development purposes only» (`MS-SEC`) [E2] | Proponer un almacén de secretos de nube: el Plan exige código abierto «sin excepciones» (R1 §2; `P:01_PLAN-CUERPO.md:L221`) |

**Desacuerdos y resolución.**

1. **Minimal APIs o controllers (V-NET contra V-ACA).** V-ACA prefería controllers porque los dos ejemplos de API existentes exponen sus recursos con controllers: `LocalidadesController` en `LE/src/MovilidadUrbana.ApiWeb/Controllers/` (EJ-N3.2, sin salida registrada) y `ProductsController` en `JWT/` (EJ-N3.1, con salidas capturadas) [E1: `ls`]. Se resolvió con lo que ya hay: `JWT/` tiene **los dos modelos** en una sola solución, Minimal APIs en `RestApiJwt.Auth/Endpoints/AuthEndpoints.cs:L14-L17` (`MapGroup`, `MapPost`) y controller en `RestApiJwt.Api/Controllers/ProductsController.cs` [E1: `grep`]. El tema enseña la decisión con `TMIN` y su «mismo endpoint en los dos modelos» (`TMIN:L216`). Los ejemplos A CONSTRUIR del caso usan Minimal APIs, por la recomendación oficial [E2]. Condición de revisión: si el ADR del proyecto (tarea T3, R1 §2) o la integración con N1 fija controllers, se cambian sólo los A CONSTRUIR.
2. **Cookie o token (V-NET contra V-ACA).** El Plan pide el «sistema de identidad de la plataforma» para los usuarios del panel (`P:01_PLAN-CUERPO.md:L232`), y su referencia [8] es «Microsoft Learn, autenticación y autorización en Blazor» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L199`) [E2]. El Plan no nombra JWT [E1: `grep -n JWT` en `P:01_PLAN-CUERPO.md` y `P:02_PLAN-ANEXOS.md`, ver §10]. Resolución: el concepto (credencial que se presenta en cada petición) es esencial y se enseña con sus dos formas existentes; qué esquema protege la API depende de K-N1.a (§7) y queda con «nivel: sin fuente hasta K-N1.a» (`N10` §5.4), como resuelve N1 el mismo condicional (`N1:L232`), hasta que la integración decida.
3. **Alcance avanzado (V-ACA contra V-NET).** Se acepta la objeción de V-ACA: lo que el Plan no pide va a U-N3.7, opcional (K19).

## 3. Mapa conceptual y cadena de preguntas

```mermaid
flowchart TD
  CU[Caso de uso · N1] -->|lo expone| EP[Endpoint HTTP]
  EP --> CT[Contrato OpenAPI]
  EP --> ST[Códigos de estado y ProblemDetails]
  CL[Cliente: panel, prueba, Scalar] -->|presenta| CR[Credencial: cookie o token]
  CR -->|autenticación| ID[Identidad: ClaimsPrincipal]
  ID -->|autorización| PO[Política por nivel]
  PO -->|falla sin identidad| E401[401]
  PO -->|falla con identidad| E403[403]
  PO -->|pasa| EP
  ID -->|autor| TR[Fecha y autor · N2]
  SE[Secretos fuera del repo] -.->|clave, cadena de conexión| CR
  PO -->|prueba negativa| PR[Pruebas · N5]
```

**Cadena de preguntas identificadoras** (forma de `N10` §3.2: nombra la necesidad, discrimina un vecino y encadena):

| # | Pregunta que identifica | Concepto | Qué no es | Entrega al siguiente |
| --- | --- | --- | --- | --- |
| 1 | ¿Cómo usa otro programa un caso de uso sin pasar por la pantalla? | Endpoint de la Web API | No es el caso de uso (Application) ni la página Blazor | Una operación con ruta y verbo |
| 2 | ¿Cómo sabe quien llama qué operaciones hay y qué mandar, sin leer el código? | Documento OpenAPI | No es Scalar, que es la interfaz sobre el documento (`REST:L3165`) | El contrato |
| 3 | ¿Qué le dice la API a quien llama cuando no pudo hacer lo pedido? | Código de estado y ProblemDetails | No es una excepción sin capturar | Respuestas que una prueba puede afirmar |
| 4 | Si HTTP no recuerda al cliente, ¿cómo sabe el servidor quién llama? | Autenticación con credencial presentada (`REST:L392`) | No es autorización: «¿Quién eres?» frente a «¿Qué puedes hacer?» (`REST:L419`) | Una identidad con claims |
| 5 | ¿Puede esta identidad hacer esta operación? | Autorización por política | No es validación de negocio, que da 409 o 422 y no 403 (`TAUTH:L46`); no es ocultar un botón (`P:02_PLAN-ANEXOS.md:L255`) | 401, 403 o paso |
| 6 | ¿Este registro está dentro de lo que este usuario puede tocar? | Autorización por recurso | No se responde «mirando el token» (`TAUTH:L194`) | Comprobación dentro de la operación |
| 7 | ¿Dónde vive la clave de firma o la contraseña de la base para que no quede en el repositorio? | Secreto y configuración | No es `appsettings.json` versionado (`MS-SEC`) | Configuración por entorno |
| 8 | ¿Quién escribió este tramo, sin que nadie pueda firmar por otro? | Autor desde la identidad | No es un campo que manda el cliente | Fecha y autor (N2) |

La pregunta 1 abre con el caso que N1 entrega; la 8 cierra en N2. Las preguntas 5 y 8 son las del practicante C.

## 4. Plan de unidades

Nivel según `N10` §5.4: esencial si lo pide el compromiso de 60 h, que incluye «niveles 1 y 2 y fecha y autor desde la aplicación; API y panel en contenedores» (`P:01_PLAN-CUERPO.md:L178`) [E2]; complementario si lo piden los Bloques 1 y 2 (`L179`); opcional si no lo pide el Plan. La evaluación se ancla a la definición de terminado (`P:02_PLAN-ANEXOS.md:L239`; `N10` §5.5), más la prueba de identificación de `N10`. Un tema que no se puede ubicar en esa tabla va con «nivel: sin fuente» y lo decide la integración (`N10` §5.4); si depende de K-N1.a, «sin fuente hasta K-N1.a».

Cada unidad cierra con sus **preguntas por tema**, en la forma de la ficha de tema de `N10` §5.2: la identificadora de cada concepto (las de §3 se citan por número), al menos dos guías de producción o evaluación y la de cierre, «¿cuándo no aplica?» (`N10` §4, sección 5).

### U-N3.1 La API como adaptador de entrada: HTTP, REST y el endpoint

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A · E1, E2 · C1, C3 |
| Objetivo | Exponer un caso de uso existente como endpoint que responde los códigos correctos, y explicar por qué el endpoint no contiene la regla |
| Prerrequisitos | U-N1.5 (caso de uso y su prueba); U-N1.3 (inyección) |
| Nivel | Esencial: punto 3 de la definición de terminado (`P:02_PLAN-ANEXOS.md:L239`) |
| Evaluación | Punto 3 de terminado; prueba de identificación de las preguntas 1 y 3 |

- **T-N3.1.1 HTTP y REST.** Qué es: cliente y servidor, URL, verbos, códigos, JSON, recurso, y el ABM como mapa a verbos (`REST` §1, `L169-L375`) [E2]. Qué resuelve: el idioma común entre panel, pruebas y otros clientes. Qué no es: no cualquier API sobre HTTP es REST en el sentido de la guía, que pide recursos, verbos, códigos, representaciones y ausencia de estado (`REST` §1.7, `L322-L328`) y aclara que es «una definición práctica para empezar» (`L330`) [E2].
- **T-N3.1.2 Endpoint: Minimal APIs y controllers.** Qué es: los dos modelos de ASP.NET Core; Microsoft recomienda Minimal APIs para proyectos nuevos y considera controllers si hacen falta extensiones de model binding, validación avanzada, application parts u OData (`MS-APIS`) [E2]. Qué no es: no es una decisión de arquitectura de capas : «Ninguno de los dos modelos dice nada sobre capas, dirección de dependencias ni modelo de dominio» (`TMIN` §«Qué NO es esta decisión», `L38-L40`) [E2]. Resolución en §2, desacuerdo 1.
- **T-N3.1.3 DTO, validación, códigos y ProblemDetails.** Qué es: el contrato de entrada y salida separado de la entidad, y la respuesta de error estandarizada (`REST` §7.4-§7.6, `L2613-L2845`; `STK:L284-L292`) [E2].
- **Preguntas por tema.**

| Tema | Identificadora | Guías de producción o evaluación | Cierre: ¿cuándo no aplica? |
| --- | --- | --- | --- |
| T-N3.1.1 | Si el panel, una prueba y otro programa piden lo mismo al servidor, ¿qué idioma común usan? | ¿Qué verbo y qué ruta corresponden al alta, la modificación y la consulta del tramo? ¿Qué parte de la petición nombra el recurso y cuál la acción? | ¿Cuándo una API sobre HTTP no es REST en el sentido de la guía (`REST:L322-L328`)? |
| T-N3.1.2 | Pregunta 1 de §3 | ¿Qué parte del código cambia si mañana el panel llama al mismo caso de uso? ¿Qué hace `ProductsController` además de recibir y responder, y qué de eso iría al caso de uso? | ¿Cuándo conviene un controller en lugar de Minimal APIs (`MS-APIS`)? |
| T-N3.1.3 | Pregunta 3 de §3 | ¿Qué devuelve el alta si el tramo ya existe? ¿Qué campos del DTO de alta no son de la entidad? | ¿Qué operación no merece endpoint propio? |
- **Metodología.** B: de la historia del alta del tramo (N7) a la tarea «exponer el alta»; el novel lee `ProductsController`, después escribe el endpoint del tramo. C: el endpoint se genera desde la spec y su contrato (N8, U-N8.3) y se verifica contra ella. Actividad común: llamar al endpoint con `curl` o un archivo `.http` (`TPRU` §«Archivos `.http`», `L169`) y anotar cada código.
- **Ejemplos.** EJ-N3.1, EJ-N3.2, EJ-N3.3 (§5).

### U-N3.2 El contrato: OpenAPI y su interfaz

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A, con C1 · E1, E2 |
| Objetivo | Publicar el documento OpenAPI de la API, declarar en él la seguridad y probar una operación desde Scalar |
| Prerrequisitos | U-N3.1 |
| Nivel | Esencial T-N3.2.1 a T-N3.2.3: «ASP.NET Core Web API documentada con OpenAPI» (`P:01_PLAN-CUERPO.md:L232`). T-N3.2.4 (esquema Bearer): sin fuente hasta K-N1.a (§7) |
| Evaluación | El documento lista cada operación con sus códigos; una prueba verifica que el documento existe |

- **T-N3.2.1 OpenAPI nativo de .NET 10.** `AddOpenApi` y `MapOpenApi` (`REST` §8.2, `L2999`); el mismo par en `LE/src/MovilidadUrbana.ApiWeb/Program.cs:L24`, `L38` [E1: `grep`]. Qué no es: no es Swagger UI ni Scalar.
- **T-N3.2.2 Seguridad declarada en el documento.** El documento dice qué operaciones piden credencial y cuáles son públicas a propósito; el documento mismo se publica con `MapOpenApi().AllowAnonymous()` (`REST:L3025`) [E2]. El esquema que se declara es el que fije K-N1.a; su forma Bearer es T-N3.2.4.
- **T-N3.2.3 El contrato en B y en C.** En B el documento sale del código; en C la spec lo contiene antes del código (`N8:L384`).
- **T-N3.2.4 Esquema Bearer y prueba con token en Scalar.** El transformer del esquema Bearer y la prueba con token (`REST` §8.3, §8.6, `L3040`, `L3210`). Nivel: sin fuente hasta K-N1.a, como T-N3.3.2.
- **Metodología.** B: generar y leer el documento. C: escribir primero la parte del contrato en la spec y comparar con el generado.
- **Preguntas por tema.**

| Tema | Identificadora | Guías de producción o evaluación | Cierre: ¿cuándo no aplica? |
| --- | --- | --- | --- |
| T-N3.2.1 | Pregunta 2 de §3 | ¿Lista el documento cada operación del tramo con sus códigos? ¿Qué prueba falla si el documento deja de publicarse (EJ-N3.5)? | ¿Cuándo el documento generado no alcanza como contrato y hace falta la spec (C, T-N3.2.3)? |
| T-N3.2.2 | ¿Cómo sabe quien llama, sin leer el código, que una operación pide credencial? | ¿Qué operaciones del tramo declaran seguridad y cuáles no? ¿Coincide lo declarado con lo que la API exige (401 sin credencial)? | ¿Qué operación queda pública a propósito, y cómo se marca (`[AllowAnonymous]`, `MS-POL`)? |
| T-N3.2.3 | ¿Qué nace primero, el código o el contrato? | En B, ¿de dónde se genera el documento? ¿Qué se rompe si el código cambia y el contrato no? | ¿Cuándo no aplica comparar spec y generado (en B no hay spec previa)? |
| T-N3.2.4 | ¿Cómo prueba alguien desde la interfaz una operación que pide token? | ¿Qué responde Scalar sin token y con token? ¿Qué transformer declara el esquema (`REST` §8.3)? | ¿Qué queda de este tema si K-N1.a deja la API sin clientes con token? |

- **Ejemplos.** EJ-N3.4, EJ-N3.5, EJ-N3.6.

### U-N3.3 Autenticación: quién llama

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A y seguridad · E1, E2 · C2 |
| Objetivo | Explicar la diferencia entre autenticación y autorización con 401 y 403, y configurar el ingreso del panel con el sistema de identidad de la plataforma |
| Prerrequisitos | U-N3.1 |
| Nivel | Esencial el concepto y el ingreso («en el esqueleto, ingreso, separación de cuentas», `P:01_PLAN-CUERPO.md:L277`); el esquema JWT de la API, sin fuente hasta K-N1.a (`N10` §5.4: el Plan no nombra JWT, §10) |
| Evaluación | Demostrar ante un compañero una petición sin credencial (401) y otra con credencial válida (punto 1 de terminado) |

- **T-N3.3.1 Autenticación frente a autorización.** «¿Quién eres?» y «¿Qué puedes hacer?», con 401 y 403 (`REST` §2.2, `L413-L425`) [E2].
- **T-N3.3.2 La credencial que viaja: cookie y token Bearer.** Cookie de la plataforma en el panel: `LE/src/WebBlazor.Login/Program.cs:L21-L22` (`AddAuthentication(CookieAuthenticationDefaults…)`, `AddCookie`) [E1]. Token Bearer: qué es un JWT, claims, firma, vencimiento, refresh (`REST` §2.3-§2.9, `L443-L700`) y `AddJwtBearer` con sus parámetros de validación (`REST` §6.2-§6.5, `L1954-L2169`). Qué no es: un JWT no se revoca por sí mismo (`TAUTH` §«Por qué un JWT no se revoca», `L160`). Nivel: la cookie del panel es esencial (ingreso, `L277`); el token Bearer, sin fuente hasta K-N1.a.
- **T-N3.3.3 El sistema de identidad de la plataforma.** Lo pide el Plan para los usuarios del panel (`P:01_PLAN-CUERPO.md:L232`), con su referencia [8], «Microsoft Learn, autenticación y autorización en Blazor» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L199`) [E2]. **Que ese sistema sea ASP.NET Core Identity es una interpretación SIN VERIFICAR:** el Plan no lo nombra [E1: `grep -c -i identity` da 0 en los seis índices de `P:` y en `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md`], y `AUTH:L195`, `L217`, `L574` y `STK:L299` son ítems de un inventario de temas («- ASP.NET Core Identity.», «- Identity y administración de usuarios.»), no un requisito del Plan [E2]. La equivalencia se decide en la integración junto con K-N1.a (§7). **No hay ejemplo existente de Identity** [E1: `grep -rl` de `AddIdentity`, `AddDefaultIdentity`, `AddIdentityCore` o `IdentityDbContext` en los `.cs` de LD y LE da 0 archivos]: `LE/src/WebBlazor.Login/Services/IdentityService.cs` es una «Identidad de laboratorio: una sola credencial fija» (L7), y `JWT/src/RestApiJwt.Auth/Services/UserStore.cs` usa «SOLO la clase de hash, sin ASP.NET Core Identity completo» (L12-L13) [E2]. La página oficial de Identity para .NET 10 está citada en `AUTH:L734` y **no se abrió**: su contenido queda SIN VERIFICAR, y lo abre la segunda instancia antes de redactar.
- **Metodología.** B y C igual; la diferencia está en el contrato (U-N3.2). Actividad: reproducir la tabla de decisión 401/403 de `REST` §6.7 (`L2218`) sobre el ejemplo y luego sobre el tramo.
- **Preguntas por tema.**

| Tema | Identificadora | Guías de producción o evaluación | Cierre: ¿cuándo no aplica? |
| --- | --- | --- | --- |
| T-N3.3.1 | Pregunta 4 de §3, discriminada de la 5 | ¿Qué código devuelve una petición sin credencial y cuál una con credencial sin permiso? ¿Reproduce el novel la tabla 401/403 de `REST:L2218` sobre el tramo? | ¿Cuándo un rechazo no es de autorización sino una regla de negocio, con 409 o 422 (`TAUTH:L46`)? |
| T-N3.3.2 | Credencial: si HTTP no recuerda al cliente, ¿qué presenta en cada petición para que el servidor lo reconozca? Claims: ¿qué datos de la identidad viajan con la credencial para que la política decida? | ¿Qué pasa con un token vencido (`JWT/capturas/12-token-vencido.txt`)? ¿Dónde se configura la cookie del panel (`LE/src/WebBlazor.Login/Program.cs:L21-L22`)? | ¿Cuándo no sirve un JWT: qué pasa si hay que revocarlo (`TAUTH:L160`)? |
| T-N3.3.3 | ¿Quién guarda los usuarios del panel y verifica su contraseña, sin que el proyecto escriba ese código? | ¿Cómo se crea el primer administrador (`IDEA:L200`)? ¿Qué diferencia hay entre este sistema y la credencial fija de laboratorio de EJ-N3.8? | ¿Qué cuentas no pasan por este sistema: el técnico QGIS entra por datos a la base (`P:02_PLAN-ANEXOS.md:L259`, N2)? |

- **Ejemplos.** EJ-N3.7, EJ-N3.8, EJ-N3.9.

### U-N3.4 Autorización por niveles en el servidor

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A y seguridad · E1 (nivel 1), E2 (nivel 2) |
| Objetivo | Traducir los niveles 1 y 2 del organismo a políticas aplicadas en el servidor, con su prueba negativa |
| Prerrequisitos | U-N3.3 |
| Nivel | Esencial niveles 1 y 2 («Niveles 1 y 2 comprobados en el servidor», `P:01_PLAN-CUERPO.md:L277`). Complementario las cuentas de técnico y de consulta (`L277`, columna de ampliación: «cuentas de técnico y de consulta»). Sin fuente el nivel 3 («Previsto, sin funciones propias (Etapa 2)», `P:02_PLAN-ANEXOS.md:L251`) y el nivel 4 («Por datos iniciales y procedimiento; pantalla en ampliación; resto en Etapas 1 y 2», `L252`): ninguna de las dos líneas los ubica en un bloque, y los decide la integración (`N10` §5.4). Opcional la autorización por recurso (T-N3.4.4): el Plan no la pide (`N10` §5.4). T-N3.4.5 (la política en el panel): esencial si K-N1.a decide que el panel usa Application en el proceso; condicionado a K-N1.a |
| Evaluación | Matriz nivel × operación con un 200 y un 403 probados por fila |

- **T-N3.4.1 `[Authorize]`, roles y políticas.** Una política es un conjunto de requisitos que el framework evalúa; si tiene varios, «all of the requirements must pass» (`MS-POL`) [E2]. Se aplica con `[Authorize(Policy = …)]` o `RequireAuthorization(…)` (`MS-POL`) [E2]. `REST` §6.6 (`L2170`); `TAUTH` §«Autorización» (`L176-L206`).
- **T-N3.4.2 Seguro por defecto.** La política de respaldo (fallback) exige usuario autenticado en los endpoints sin metadatos y «protects newly added endpoints that don't specify authorization metadata» (`MS-POL`) [E2]. Por omisión es `null` y no exige nada (`MS-POL`) [E2]: es la trampa que el tema muestra.
- **T-N3.4.3 Niveles del organismo como políticas.** Nivel 1 «Solo lectura»; nivel 2 «Alta y modificación» (`P:02_PLAN-ANEXOS.md:L249-L250`) [E2]. `ProductsController` ya tiene la forma: lectura para cualquier autenticado (`L22`) y escritura con política que exige rol (`L48`; `JWT/src/RestApiJwt.Api/Program.cs:L34-L35`) [E1: `grep`]. Malo frente a bueno, con fuente: SIGMAVIAL «muestra acciones deshabilitadas que igual se ejecutan» (`P:02_PLAN-ANEXOS.md:L255`) [E2]; bueno: la API rechaza con 403 aunque la pantalla muestre el botón.
- **T-N3.4.4 Autorización por recurso (opcional).** «¿esta reserva es tuya?» no se responde mirando el token (`TAUTH:L194`) [E2]; `IAuthorizationService.AuthorizeAsync` con recurso (`MS-POL`) [E2]. El Plan no fija una regla de titularidad por registro, así que el tema queda como concepto y su ejemplo es ILUSTRATIVO (EJ-N3.12).
- **T-N3.4.5 La misma política en el panel.** El Plan pide «Autorización siempre en el servidor [8]» (`P:02_PLAN-ANEXOS.md:L255`), y [8] es «Microsoft Learn, autenticación y autorización en Blazor» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L199`) [E2]. Si K-N1.a decide que el panel usa Application en el proceso, el panel no pasa por los endpoints y las políticas de T-N3.4.3 no lo cubren: la misma política se aplica en el panel, en el componente con `@attribute [Authorize(Policy = "...")]` («Apply policies to Razor components», `MS-POL`) o en el caso de uso, con su prueba negativa. Si el panel consume la API, lo cubre T-N3.4.3. **Frontera con N4:** N4 enseña sólo la vista por nivel; la autorización es de N3 (`CT/OUTPUTs/Bitacoras/Nucleos/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md:L58`, `L70`) [E2].
- **Metodología.** B: la matriz de permisos es entregable de la tarea 4 (R1 §2) y cada fila es un criterio de aceptación. C: la matriz va a la spec como requisito y la verificación la recorre (N8, U-N8.4).
- **Preguntas por tema.**

| Tema | Identificadora | Guías de producción o evaluación | Cierre: ¿cuándo no aplica? |
| --- | --- | --- | --- |
| T-N3.4.1 | Pregunta 5 de §3 | ¿Qué requisitos tiene la política de escritura, y se cumplen todos («all of the requirements must pass», `MS-POL`)? ¿Qué endpoint del tramo lleva la política y con qué nombre? | ¿Cuándo basta `[Authorize]` sin nombre, que usa la política por defecto (`MS-POL`)? |
| T-N3.4.2 | Política de respaldo: ¿qué protege un endpoint nuevo que nadie marcó? | ¿Qué pasa con un endpoint sin metadatos si la política de respaldo es `null` (`MS-POL`)? ¿Qué endpoints quedan públicos a propósito y cómo se marcan? | ¿Qué no cubre: los archivos estáticos servidos antes del middleware de autorización (`MS-POL`)? |
| T-N3.4.3 | ¿Cómo se convierten «Solo lectura» y «Alta y modificación» en algo que el servidor compruebe? | ¿Tiene cada fila de la matriz un 200 y un 403 probados? ¿Qué pasa si la pantalla muestra el botón a un nivel 1 (`P:02_PLAN-ANEXOS.md:L255`)? | ¿Qué niveles no entran en la matriz esencial (3 y 4, `L251-L252`)? |
| T-N3.4.4 | Pregunta 6 de §3 | ¿Qué prueba usa el identificador de otro usuario (`TAUTH:L200`)? ¿Dónde se llama `AuthorizeAsync` con el recurso? | ¿Cuándo no aplica: mientras el Plan no fije un dueño por registro? |
| T-N3.4.5 | Si el panel llama al caso de uso sin pasar por la API, ¿quién comprueba el nivel? | ¿Qué componente o caso de uso lleva la política, y cuál es su prueba negativa? ¿Es la misma política que protege la API? | ¿Cuándo no aplica: si K-N1.a decide que el panel consume la API? |

- **Ejemplos.** EJ-N3.10, EJ-N3.11, EJ-N3.12.

### U-N3.5 Secretos y configuración

| Campo | Valor |
| --- | --- |
| Foco y escenarios | Seguridad · E1 a E4 |
| Objetivo | Sacar del repositorio la clave de firma y la cadena de conexión, y leerlas con configuración tipada |
| Prerrequisitos | U-N3.3; U-N1.3 |
| Nivel | Esencial: «Contraseñas fuera del repo» (`P:02_PLAN-ANEXOS.md:L262`) |
| Evaluación | Un clon limpio no contiene secretos y la aplicación arranca con los valores del entorno (punto 4 de terminado: «el sistema levanta desde cero») |

- **T-N3.5.1 Qué es un secreto.** «Quien la conozca puede fabricar tokens válidos» (`REST` §11.3, `L4452`) [E2].
- **T-N3.5.2 Variables de entorno y Secret Manager.** Las variables de entorno evitan guardar secretos en el código, pero «are commonly stored as plain, unencrypted text»; Secret Manager no cifra y es «for development purposes only» (`MS-SEC`) [E2]. El separador `__` sirve en todas las plataformas (`MS-SEC`) [E2].
- **T-N3.5.3 Opciones tipadas.** `JwtOptions` (`REST` §5.3, `L1282`); `AUTH:L180-L190`.
- **Metodología.** B: la tarea «sacar los secretos del repositorio» lleva como criterio de aceptación la evaluación de esta unidad. C: el requisito «Contraseñas fuera del repo» (`P:02_PLAN-ANEXOS.md:L262`) va a la spec y la verificación revisa un clon limpio. Actividad común: leer los dos ejemplos «malos» de los criterios de calidad y mover sus valores a Secret Manager en desarrollo (EJ-N3.14).
- **Criterios de calidad.** Malo: la credencial fija en constantes de `LE/src/WebBlazor.Login/Services/IdentityService.cs` (L7, L18-L19) (EJ-N3.8) y la clave de firma en `appsettings.json` de Auth y de Api (L11 de cada uno), marcada `SOLO-DESARROLLO` (`REST:L4456`) (EJ-N3.13) [E1: `grep`]. Bueno: ningún valor secreto en el código ni en archivos de configuración versionados («Never store passwords or other sensitive data in source code or configuration files», `MS-SEC`) [E2].
- **Preguntas por tema.**

| Tema | Identificadora | Guías de producción o evaluación | Cierre: ¿cuándo no aplica? |
| --- | --- | --- | --- |
| T-N3.5.1 | ¿Qué dato, si se filtra, permite fabricar tokens válidos o entrar a la base? | ¿Qué valores del proyecto son secretos: la clave de firma, la cadena de conexión? ¿Contiene alguno un clon limpio? | ¿Qué valor de configuración no es secreto y puede quedar versionado? |
| T-N3.5.2 | Pregunta 7 de §3 | ¿Dónde vive la clave en desarrollo y dónde en el contenedor? ¿Qué separador usa la variable de entorno para una sección anidada (`__`, `MS-SEC`)? | ¿Cuándo no sirve Secret Manager: fuera de desarrollo («for development purposes only», `MS-SEC`)? |
| T-N3.5.3 | ¿Cómo lee el código la clave sin saber de dónde viene? | ¿Qué pasa al arrancar si falta la clave o es corta (`ValidateOnStart`, `REST:L4456`)? ¿Qué sección de configuración enlaza la clase de opciones (`REST:L1272`)? | ¿Qué valor no necesita una clase de opciones? |

- **Ejemplos.** EJ-N3.13, EJ-N3.14; EJ-N3.8 como «malo». El paso a contenedores es de N6.

### U-N3.6 La identidad en la trazabilidad

| Campo | Valor |
| --- | --- |
| Foco y escenarios | A y seguridad · E1, E2 (E3 en ampliación) |
| Objetivo | Tomar el autor de la identidad autenticada, nunca del cuerpo de la petición, y probar que no se puede suplantar |
| Prerrequisitos | U-N3.3, U-N3.4; U-N2.5 (columnas de trazabilidad) |
| Nivel | Esencial: «fecha y autor por la aplicación en tramo y bacheo, con prueba contra la suplantación» (`P:01_PLAN-CUERPO.md:L277`); punto 5 de terminado |
| Evaluación | Una prueba envía un autor falso en el cuerpo y verifica que se graba el de la identidad |

- **T-N3.6.1 Autor desde `ClaimsPrincipal`.** La regla del Plan: autor = «persona, nombre de cuenta», «sin suplantación, con prueba» (`P:02_PLAN-ANEXOS.md:L261`) [E2]. Cómo se lee el claim en Application sin depender de ASP.NET Core es una abstracción que `AUTH:L569` llama «Abstracciones de identidad» [E2]; su forma concreta la fija N1 (A CONSTRUIR).
- **T-N3.6.2 Cuentas separadas.** App, técnico y consulta (`P:02_PLAN-ANEXOS.md:L262`); la cuenta de base es N2, el usuario de la aplicación es N3.
- **Metodología.** B: «el autor es el de la identidad» es criterio de aceptación de la historia del alta del tramo (N7), y su prueba es la de la evaluación. C: la regla del Plan (`P:02_PLAN-ANEXOS.md:L261`) va a la spec como requisito y la verificación corre la prueba de suplantación. Actividad común: escribir la prueba de EJ-N3.15 con un autor falso en el cuerpo.
- **Preguntas por tema.**

| Tema | Identificadora | Guías de producción o evaluación | Cierre: ¿cuándo no aplica? |
| --- | --- | --- | --- |
| T-N3.6.1 | Pregunta 8 de §3 | ¿De qué dato de la identidad sale el nombre de cuenta? ¿Qué prueba manda un autor falso y qué verifica? | ¿Cuándo el autor no lo pone la aplicación: la edición desde QGIS, en ampliación («Fecha y autor por QGIS», `P:01_PLAN-CUERPO.md:L277`)? |
| T-N3.6.2 | Cuentas separadas: ¿por qué la aplicación, el técnico y la consulta no entran con la misma cuenta? | ¿Qué puede y qué no puede la cuenta de la aplicación (`P:02_PLAN-ANEXOS.md:L262`)? ¿Qué cuenta es de la base (N2) y cuál de la aplicación (N3)? | ¿Qué parte no enseña N3: las cuentas y roles de la base (N2, T-N2.2.2)? |

- **Ejemplos.** EJ-N3.15.

### U-N3.7 Mapa de lo que el proyecto no necesita todavía

| Campo | Valor |
| --- | --- |
| Foco | Seguridad · sin escenario del Plan (se conserva y se explica, `N10` §4) |
| Objetivo | Reconocer por su nombre OAuth 2.0, OIDC, API Key, servidor de autenticación independiente, servicio a servicio, mTLS, BFF y autenticación en MAUI, y decir por qué no están en las 60 h |
| Prerrequisitos | U-N3.3, U-N3.4 |
| Nivel | Opcional: el Plan no los pide (§7, K19). Excepción anotada: la captura móvil (`IDEA:L196`) es Bloque 3 y NI (K14) |
| Evaluación | Una tabla «qué problema resuelve / por qué aquí no» |

- Fuentes: `AUTH:L67-L150`, `L207-L458`, `L494`, `L532-L541`, `L601-L623`; `TAUTH:L117`.
- **Metodología.** B y C igual, sin práctica: una lámina con la tabla de la evaluación. Actividad: ubicar EJ-N3.7 en el mapa; su topología de tres proyectos, con `RestApiJwt.Auth` como «Servicio de autenticación» (`REST:L717-L725`), es la arquitectura B de `AUTH` §6 (`AUTH:L280`) [E2].
- **Preguntas guía.** Identificadora: ¿qué mecanismo resolvería un problema que el Plan no plantea? Guías: ¿qué problema resuelve cada uno, y qué frase del Plan haría falta para pedirlo? ¿Qué ejemplo existente lo usa (EJ-N3.7, arquitectura B)? Cierre: ¿cuándo dejaría de ser opcional, por ejemplo con la captura móvil (K14) o con K-N1.a?
- **Ejemplos.** EJ-N3.7, sólo por su topología.

## 5. Tabla consolidada de ejemplos

Estados según `N10` §6. Rutas verificadas con `ls` o `grep` el 2026-12-06 [E1].

| Id | Tema | Tipo | Estado | Ruta o descripción | Esc. | Aporte al caso (Relevamiento-Tramos-Viales-V1) |
| --- | --- | --- | --- | --- | --- | --- |
| EJ-N3.1 | T-N3.1.2-3 | puntual | existente, salida capturada, sin versionar (K17) | `JWT/src/RestApiJwt.Api/Controllers/ProductsController.cs`; `JWT/capturas/11-curl-flujos.txt` | E1 | Forma del ABM que replica el tramo |
| EJ-N3.2 | T-N3.1.2 | puntual | existente, sin salida registrada (cuenta como A CONSTRUIR para G2) | `LE/src/MovilidadUrbana.ApiWeb/Controllers/LocalidadesController.cs`, sin autenticación [E1: no hay `AddAuthentication` en su `Program.cs`] | E1 | Contraste: API sin identidad |
| EJ-N3.3 | T-N3.1.2 | puntual | A CONSTRUIR | Endpoints Minimal API de alta, modificación y consulta del tramo con superficie, que llaman al caso de uso de U-N1.5 | E1 | Puerta de entrada del caso |
| EJ-N3.4 | T-N3.2.1-2, T-N3.2.4 | puntual | existente, salida capturada, sin versionar | `JWT/capturas/13-openapi-scalar.txt`, `14-scalar.png`; el esquema que muestra es Bearer: esa parte tiene el nivel de T-N3.2.4 (sin fuente hasta K-N1.a) | E1 | Modelo del documento |
| EJ-N3.5 | T-N3.2.1 | puntual | existente, sin salida registrada | `LE/tests/MovilidadUrbana.ApiWeb.Tests/DocumentationTests.cs` | E1 | Prueba de que el contrato existe |
| EJ-N3.6 | T-N3.2.3 | puntual | A CONSTRUIR | Documento OpenAPI de tramo y bacheo con el esquema de seguridad; en C, escrito primero en la spec | E1, E2, E7 | Contrato compartido B/C |
| EJ-N3.7 | T-N3.3.2 | puntual | existente, salida capturada, sin versionar; nivel: sin fuente hasta K-N1.a | `JWT/src/RestApiJwt.Auth/`; `JWT/capturas/10-cliente-demo.txt`, `12-token-vencido.txt`. Su topología, tres proyectos con un «Servicio de autenticación» propio (`REST:L717-L725`), es la arquitectura B de `AUTH` §6 (`AUTH:L280`), opcional (U-N3.7): del ejemplo se toman sólo el token, los claims y el vencimiento | — | Token, vencimiento y renovación |
| EJ-N3.8 | T-N3.3.2; U-N3.5 como «malo» | puntual | existente, sin salida registrada; simplificación de laboratorio | `LE/src/WebBlazor.Login/` y `LE/tests/WebBlazor.Login.E2ETests/LoginE2ETests.cs`. «Identidad de laboratorio: una sola credencial fija» en constantes (`LE/src/WebBlazor.Login/Services/IdentityService.cs:L7`, `L18-L19`) [E1]: no se copia, y es el «malo» de los criterios de calidad de U-N3.5 | E1 | Ingreso por cookie en Blazor Server |
| EJ-N3.9 | T-N3.3.3 | integración | A CONSTRUIR | Ingreso al panel con el sistema de identidad de la plataforma; primer arranque que crea el administrador (`IDEA:L200`) | E1 | Ingreso del caso |
| EJ-N3.10 | T-N3.4.1-3 | puntual | existente, salida capturada, sin versionar | `ProductsController.cs:L22`, `L48`; `Program.cs:L34-L35`; 403 en `11-curl-flujos.txt` (4 líneas con `403`, `grep -c`) | E1 | Lectura frente a escritura = nivel 1 frente a 2 |
| EJ-N3.11 | T-N3.4.2-3 | integración | A CONSTRUIR | Políticas de nivel 1 y 2 sobre los endpoints del tramo y del bacheo, con política de respaldo; matriz nivel × operación con 200 y 403 | E1, E2 | Núcleo del practicante C |
| EJ-N3.12 | T-N3.4.4 | puntual | A CONSTRUIR; nivel: opcional | Autorización por recurso: un analista de un proyecto no modifica tramos de otro (ILUSTRATIVO: el Plan no tiene esa regla y el nivel 3 está «Previsto, sin funciones propias (Etapa 2)», `P:02_PLAN-ANEXOS.md:L251`; se construye sólo si NI fija una regla con fuente) | E6 | Variante del caso |
| EJ-N3.13 | T-N3.5.2-3 | puntual | existente, sin versionar | `REST` §4.6 (`L1076`) y §11.3 (`L4450`) | — | Qué se simplifica y qué no |
| EJ-N3.14 | T-N3.5.2 | puntual | A CONSTRUIR | Cadena de conexión a PostGIS y clave fuera del repo, con `dotnet user-secrets` en desarrollo y variables de entorno en el contenedor (con N6) | E4 | Demostración en otra computadora |
| EJ-N3.15 | T-N3.6.1 | integración | A CONSTRUIR | Alta de tramo con autor tomado de la identidad y prueba de suplantación (cuerpo con autor falso) | E1, E2 | Trazabilidad del caso |

## 6. Dependencias

| Dirección | Núcleo | Qué | Coherencia con el mapa §3 |
| --- | --- | --- | --- |
| Toma | N1 | Casos de uso (U-N1.5), inyección (U-N1.3), estructura (U-N1.6) y la decisión K-N1.a | Igual (N1 → N3) |
| Toma | N2 | Esquema estable, columnas de autor (U-N2.5), cuentas de base (T-N2.2.2) | Igual (N2 → N3) |
| Toma | N10 | Plantilla y fichas | Igual |
| Entrega | N4 | Endpoints, ingreso y políticas que la pantalla respeta | Igual (N3 → N4) |
| Entrega | N5 | Objeto a probar: 401, 403, suplantación, contrato | Igual (N3 → N5) |
| Entrega | N6 | API que levantar y secretos por entorno | Igual (N3 → N6) |
| Entrega | N8 | Contrato OpenAPI como parte de la spec | **Diferencia declarada** por N8 (`N8:L384`); N3 la acepta: no cambia el orden de estudio |
| Toma | N7 | Historias y la matriz de permisos como criterios de aceptación | **Diferencia declarada**: el mapa no trae N7 → N3; la tarea 4 produce la matriz (R1 §2) |

## 7. Contradicciones asignadas (K#)

**K17 — índice de LD y clon de LE atrasados; `Guides/RestAPI/` sin versionar.** E1: `git status` en LD da `?? Guides/RestAPI/`; LE local en `59399ba`. **Resuelta en el núcleo, con condición:** N3 cita sólo lo que abrió en el árbol (no los índices), y marca «sin versionar» los ejemplos de `JWT/` y `REST`. Compuerta para la segunda instancia: antes de presentar EJ-N3.1, 4, 7, 10 y 13 como existentes en el material, su ruta debe aparecer en `git ls-files` de LD; si no, se re-rotulan A CONSTRUIR. Lo de LE vale para `59399ba`. N5 comparte K17 y aplica la misma regla.

**K19 — temas que exceden a un novel (en N3: mTLS, Zero Trust, token exchange, arquitecturas B y C de autenticación).** Ningún temario declara nivel (R4 §6) y el compromiso de 60 h no los nombra (`P:01_PLAN-CUERPO.md:L178`) [E2]. **Resuelta en el núcleo:** van a U-N3.7, opcional, como mapa sin práctica (`N10` §5.4, «opcional»).

**K-N1.a — ¿el panel usa Application en el proceso o consume la API?** Elevada por N1 a la integración con N3 y N4. Lo que N3 aporta: si el panel usa Application en el proceso, la API sólo tiene clientes de prueba y Scalar, y su esquema puede ser cualquiera que el panel no use; si el panel consume la API, el esquema de la API pasa a esencial y hay que propagar la identidad del panel a la API (`AUTH:L539`, «Propagación de identidad», hoy opcional). Si el panel usa Application en el proceso, la política de los niveles 1 y 2 se aplica también en el panel (T-N3.4.5). **Sigue elevada.** Quedan con nivel condicionado: T-N3.3.2 (JWT), T-N3.2.4, EJ-N3.7 y EJ-N3.9 («sin fuente hasta K-N1.a»), y T-N3.4.5. Con ella se eleva también la equivalencia «sistema de identidad de la plataforma = ASP.NET Core Identity», hoy SIN VERIFICAR (T-N3.3.3).

**K-N3.a (nueva) — Minimal APIs o controllers.** Resuelta en §2, desacuerdo 1 [E2: `MS-APIS`], reversible y barata: afecta sólo a A CONSTRUIR.

## 8. Insumos para la segunda instancia

| Prioridad | Insumo | Motivo |
| --- | --- | --- |
| 1 | EJ-N3.11 (niveles 1 y 2 con prueba) y EJ-N3.15 (autor sin suplantación) | Son el compromiso del practicante C (`P:01_PLAN-CUERPO.md:L277`) y no tienen ejemplo |
| 2 | EJ-N3.3 y EJ-N3.6 (endpoints y contrato del tramo) | Punto 3 de terminado; lo consumen N4, N5 y N8 |
| 3 | Guía temática U-N3.3/U-N3.4 sobre `REST` y `TAUTH`, re-anclada al dominio vial | El material existe para otro dominio (productos, reservas): se copia el patrón (`N10` §3.5, K13) |
| 4 | EJ-N3.9 e EJ-N3.14 | Dependen de K-N1.a y de N6 |
| 5 | Verificar el versionado de `Guides/RestAPI/` (K17) y abrir la página oficial de Identity (`AUTH:L734`) | Condiciones para citar como existente; la equivalencia con Identity la decide la integración (K-N1.a) |
| 6 | U-N3.7 como lámina de una página | Opcional |

## 9. Fuentes

| Fuente | Qué sostiene |
| --- | --- |
| `P:01_PLAN-CUERPO.md:L178-L179`, `L221`, `L232`, `L277` | Niveles de alcance, código abierto, API con OpenAPI e identidad de la plataforma, compromiso del practicante C |
| `P:02_PLAN-ANEXOS.md:L239`, `L249-L255`, `L259`, `L261-L262` | Definición de terminado, niveles, QGIS por datos, trazabilidad, cuentas y secretos |
| `P:05_GLOSARIO-Y-REFERENCIAS.md:L199` | Referencia [8] del Plan |
| `AUTH:L25-L206`, `L506-L600`, `L601-L640`, `L734`; `STK:L278-L304` | Inventario de temas, Identity, pruebas, lo avanzado |
| `REST` (L1-L15, L392-L700, L1282, L1954-L2405, L2613-L2845, L2999-L3250, L4450-L4490); `JWT/` (`src/`, `capturas/`) | Ejemplo principal con salidas capturadas |
| `TAUTH:L40-L46`, `L117`, `L160`, `L176-L206`; `TMIN:L38`, `L50-L56`, `L216`; `TPRU:L169` | Qué no son, autorización por recurso, decisión de modelo, `.http` |
| `LE/src/MovilidadUrbana.ApiWeb/Program.cs:L24`, `L38`; `LE/src/WebBlazor.Login/Program.cs:L21-L22`; `LE/tests/…` | OpenAPI, cookie, pruebas existentes |
| `LE/src/WebBlazor.Login/Services/IdentityService.cs:L7`, `L18-L19`; `JWT/src/RestApiJwt.Auth/Services/UserStore.cs:L12-L13`; `JWT/src/*/appsettings.json:L11` | Credencial fija de laboratorio, hash sin Identity, claves de ejemplo en configuración |
| `CT/OUTPUTs/Bitacoras/Nucleos/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md:L58`, `L70`; `N1:L232` | Frontera con N4; rótulo «sin fuente hasta K-N1.a» |
| `IDEA:L65`, `L108-L110`, `L196`, `L200` | Roles, sesión móvil, primer arranque |
| `MS-APIS`, `MS-POL`, `MS-SEC` (páginas oficiales abiertas el 2026-12-06) | Recomendación de Minimal APIs; políticas, requisitos, fallback; secretos |
| R1 §2-§5; R2 §2-§6; R3 §1-§2, §8; R4 §1.3, §5-§6; R6 §3.3; `N1:L343`; `N8:L384` | Relevamiento y vecinos |

**Investigación propia.** Tres páginas oficiales abiertas, sin búsquedas: las URL salían de las fuentes. La de ASP.NET Core Identity no se abrió: SIN VERIFICAR. En la versión 1.1, `MS-POL` se volvió a abrir el 2026-12-06 (actualizada el 2026-12-02) para la sección «Apply policies to Razor components» y la de archivos estáticos que T-N3.4.2 cita.

## 10. Lo que revisé y está bien

1. El Plan nombra la API con OpenAPI y la autorización en el servidor, y no nombra JWT [E1: `grep -c JWT` da 0 en `P:01_PLAN-CUERPO.md` y en `P:02_PLAN-ANEXOS.md`, 2026-12-06]: la decisión de esquema no está tomada en la fuente y K-N1.a es el lugar correcto para tomarla.
2. `JWT/` contiene los dos modelos de endpoint y una política de escritura que exige rol [E1: `grep` en `AuthEndpoints.cs:L14-L17`, `ProductsController.cs:L22`, `L48`, `Program.cs:L34-L35`]: el puente hacia los niveles 1 y 2 existe sin código nuevo.
3. `MovilidadUrbana.ApiWeb` usa `AddOpenApi`/`MapOpenApi` y no registra autenticación [E1: `grep`], como dice R3 §2.

## 11. Control de cambios

| Versión | Fecha | Autor | Cambio |
| --- | --- | --- | --- |
| 1.0 | 2026-12-06 | comisión constructora N3 | Comisión: documento inicial |
| 1.1 | 2026-12-06 | aplicador N3 | Aplicación de la refutación (`03-Web-API-Identidad-Y-Autorizacion.refutacion.md`), once hallazgos aplicados: H-N3.1, T-N3.4.5, la política en el panel, con su frontera con N4; H-N3.2, la equivalencia con Identity queda SIN VERIFICAR y se declara que no hay ejemplo existente (T-N3.3.3, §7); H-N3.3, niveles según `N10` §5.4 (JWT sin fuente hasta K-N1.a; recurso, opcional; U-N3.3, U-N3.4, §2, EJ-N3.7, EJ-N3.12); H-N3.4, T-N3.2.2 partido en seguridad declarada (esencial) y T-N3.2.4, el esquema Bearer; H-N3.5, preguntas por tema en las siete unidades y metodología de U-N3.5 a U-N3.7; H-N3.6, topología de EJ-N3.7 como arquitectura B; H-N3.7, EJ-N3.8 como simplificación de laboratorio y «malo» de U-N3.5; H-N3.8, T-N3.4.4 y EJ-N3.12 opcionales; H-N3.9, niveles 3 y 4 anclados a `L251-L252`, sin fuente; H-N3.10, `TAUTH:L200`; H-N3.11, premisa de V-ACA reformulada. Informe: `03-Web-API-Identidad-Y-Autorizacion.aplicacion.md` |

Sigue: integración (WF3) · presidencia
