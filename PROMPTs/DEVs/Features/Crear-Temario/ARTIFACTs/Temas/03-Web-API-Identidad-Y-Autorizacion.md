# Web API REST, identidad y autorización

Foco A del temario (Arquitectura Clean en .NET: adaptador de entrada y seguridad de acceso), con relación a B y C · Versión 1.0 · 2026-12-06 · Origen: núcleo N3 v1.1 y entrada 5.1.3 del temario, expediente `0001-Temario-Activo-Viales`.

Para autores de la segunda instancia, docentes y estudiantes avanzados. Siglas: sección 8.

## Índice

1. [Propósito, alcance y lugar](#1-propósito-alcance-y-lugar-en-el-temario) · 2. [Mapa y cadena de preguntas](#2-mapa-conceptual-y-cadena-de-preguntas) · 3. [Unidades y temas](#3-unidades-y-temas) (U-N3.1 a U-N3.7) · 4. [Ejemplos](#4-ejemplos) · 5. [Evaluación y nivel](#5-evaluación-y-nivel) · 6. [Relación con otros temas](#6-relación-con-otros-temas) · 7. [Insumos](#7-insumos-para-la-segunda-instancia) · 8. [Fuentes y diferencias](#8-fuentes-y-diferencias-entre-el-núcleo-y-el-artefacto)

## 1. Propósito, alcance y lugar en el temario

**Foco.** El tema es el **adaptador de entrada** de la arquitectura del foco A: la guía de Microsoft ubica «Controllers, Custom Filters, Custom Middleware» en la capa de interfaz, que depende del Core (R6 §3.3) [E2 vía R6]. Su segundo eje es la seguridad de acceso: quién llama y qué puede hacer. Con B (N7), un endpoint es la tarea técnica que sale de una historia, y la definición de terminado exige la regla «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla» (`P:02_PLAN-ANEXOS.md:L239`, punto 3) [E2]; con C (N8), el contrato OpenAPI forma parte de la spec, «no como derivado» (`N8:L384`, citando `DOC-SDD:L115`) [E2].

**Capacidades y prerrequisitos.**

| Capacidad del proyecto | Ancla | Unidades |
| --- | --- | --- |
| 3. Web API con OpenAPI; «cada caso de uso se expone y se prueba antes de su pantalla» | `P:01_PLAN-CUERPO.md:L232` [E2] | U-N3.1, U-N3.2 |
| 4. Identidad y autorización en el servidor, cuentas separadas | `P:01_PLAN-CUERPO.md:L232` («usuarios del panel con el sistema de identidad de la plataforma y autorización en el servidor»); `P:02_PLAN-ANEXOS.md:L249-L255`, `L262` [E2] | U-N3.3, U-N3.4 |
| 11. Secretos fuera del repositorio (parte) | `P:02_PLAN-ANEXOS.md:L262` («Contraseñas fuera del repo») [E2] | U-N3.5 |
| 13. Trazabilidad: fecha y autor de toda escritura (parte: el autor) | `P:02_PLAN-ANEXOS.md:L261` [E2] | U-N3.6; la columna y su persistencia son de N2 (U-N2.5) |

Lo que toma de otros temas: sección 6.

**Escenarios, contextos y actores.** E1 (alta de tramo y consulta de sólo lectura): endpoint de alta y política de nivel 1 frente a 2. E2 (alta de bacheo): mismo patrón, segundo recurso. E3 (QGIS con cuenta propia): QGIS se integra «por datos: conexión directa a PostGIS» (`P:02_PLAN-ANEXOS.md:L259`) [E2]; su cuenta es de la base (N2) y no pasa por la API; este tema aporta sólo el concepto de cuenta separada y el autor. C1 (B o C): cambia de dónde sale el contrato (tarea en B, spec en C). C2 (cliente): Blazor Interactive Server usa la cookie de la plataforma; la captura MAUI sin conexión con sesión de 7 días (`IDEA:L108-L110`, `L196`) [E2] es Bloque 3 y queda fuera del caso de estudio o en `X` (`ART` §7). C3 (alcance): rige el nivel de la sección 3. Actores: usuarios de nivel 1 (consulta) a 4 (administrador) y técnico QGIS (`P:02_PLAN-ANEXOS.md:L249-L253`) [E2]; practicante C, «Acceso y trazabilidad» (`P:01_PLAN-CUERPO.md:L277`) [E2]; la cuenta de la aplicación como servicio (`P:02_PLAN-ANEXOS.md:L262`).

**Fuera del tema.** Pantalla de ingreso y flujo visual: N4. Cuentas y roles de la base: N2 (T-N2.2.2). Mecánica de `WebApplicationFactory` y de pruebas contra base real: N5. Secretos en contenedores y CI: N6. Servidores de autenticación propios o externos, OAuth 2.0 y OIDC completos, API Keys, servicio a servicio, mTLS, Zero Trust, multi-tenancy, BFF y autenticación en MAUI (`AUTH:L108-L150`, `L280-L458`, `L532-L541`, `L601-L623`): sólo como mapa opcional (U-N3.7).

**Decisión que condiciona el tema.** En los ejemplos del temario el panel **consume la API** por loopback, con su cookie (`PC:L232`; `ARQ:L2424`; `KB-PANEL:L149`); es decisión del temario para sus ejemplos: el ADR (`PC:L339`) sigue siendo del proyecto. En esa variante el esquema de la API es esencial y la «propagación de identidad» (`AUTH:L539`) sube de opcional a esencial, porque la identidad viaja con la cookie en loopback (`KB-PANEL:L210`) [E2]. Con la otra variante, cada tema vuelve al nivel que se indica.

## 2. Mapa conceptual y cadena de preguntas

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

## 3. Unidades y temas

Cada tema: qué es y qué no es, identificadora, guías, cierre y nivel; cada unidad: metodología (B parte de la historia; C, de la spec) y ejemplos. «Pregunta N» remite a §2. Las 5 y 8 son las del practicante C.

### U-N3.1 La API como adaptador de entrada: HTTP, REST y el endpoint

Foco A · E1, E2 · C1, C3. **Objetivo:** exponer un caso de uso como endpoint con los códigos correctos, sin la regla adentro. **Prerrequisitos:** U-N1.5, U-N1.3. **Nivel:** esencial (punto 3 de terminado, `P:02_PLAN-ANEXOS.md:L239`). **Evaluación:** punto 3; preguntas 1 y 3.

**T-N3.1.1 HTTP y REST** (esencial). Cliente y servidor, URL, verbos, códigos, JSON, recurso y el ABM como verbos (`REST` §1, `L169-L375`) [E2]: el idioma común de los clientes. No toda API sobre HTTP es REST en el sentido de la guía (recursos, verbos, códigos, representaciones, ausencia de estado; `REST` §1.7, `L322-L328`), «una definición práctica para empezar» (`L330`) [E2]. *Identificadora:* si el panel, una prueba y otro programa piden lo mismo, ¿qué idioma común usan? *Guías:* ¿qué verbo y ruta corresponden al alta, la modificación y la consulta del tramo? ¿Qué parte de la petición nombra el recurso y cuál la acción? *Cierre:* ¿cuándo una API sobre HTTP no es REST en el sentido de la guía?

**T-N3.1.2 Endpoint: Minimal APIs y controllers** (esencial). Microsoft recomienda Minimal APIs para proyectos nuevos y considera controllers si hacen falta extensiones de model binding, validación avanzada, application parts u OData (`MS-APIS`) [E2]. No es una decisión de capas: «Ninguno de los dos modelos dice nada sobre capas, dirección de dependencias ni modelo de dominio» (`TMIN:L38-L40`) [E2]. Los ejemplos existentes usan controllers, pero `JWT/` tiene **los dos modelos**: Minimal APIs en `RestApiJwt.Auth/Endpoints/AuthEndpoints.cs:L14-L17` y controller en `RestApiJwt.Api/Controllers/ProductsController.cs` [E1: `grep`]. El tema enseña la decisión con `TMIN` («mismo endpoint en los dos modelos», `TMIN:L216`); los A CONSTRUIR usan Minimal APIs y, si el ADR del proyecto fija controllers, se cambian sólo ellos. *Identificadora:* pregunta 1. *Guías:* ¿qué parte del código cambia si mañana el panel llama al mismo caso de uso? ¿Qué hace `ProductsController` además de recibir y responder, y qué iría al caso de uso? *Cierre:* ¿cuándo conviene un controller (`MS-APIS`)?

**T-N3.1.3 DTO, validación, códigos y ProblemDetails** (esencial). Contrato de entrada y salida separado de la entidad y respuesta de error estandarizada (`REST:L2613-L2845`; `STK:L284-L292`) [E2]. *Identificadora:* pregunta 3. *Guías:* ¿qué devuelve el alta si el tramo ya existe? ¿Qué campos del DTO de alta no son de la entidad? *Cierre:* ¿qué operación no merece endpoint propio?

**Metodología.** B: de la historia del alta del tramo (N7) a la tarea «exponer el alta»; el novel lee `ProductsController`, después escribe el endpoint del tramo. C: el endpoint se genera desde la spec y su contrato (N8, U-N8.3) y se verifica contra ella. Común: llamar con `curl` o un archivo `.http` (`TPRU` §«Archivos `.http`», `L169`) y anotar cada código. **Ejemplos:** EJ-N3.1 a EJ-N3.3.

### U-N3.2 El contrato: OpenAPI y su interfaz

Foco A, con C1 · E1, E2. **Objetivo:** publicar el documento OpenAPI, declarar en él la seguridad y probar una operación desde Scalar. **Prerrequisito:** U-N3.1. **Nivel:** esencial T-N3.2.1 a T-N3.2.3 («ASP.NET Core Web API documentada con OpenAPI», `P:01_PLAN-CUERPO.md:L232`); T-N3.2.4 sin fuente. **Evaluación:** el documento lista cada operación con sus códigos y una prueba verifica que existe.

**T-N3.2.1 OpenAPI nativo de .NET 10** (esencial). `AddOpenApi` y `MapOpenApi` (`REST:L2999`); el mismo par en `LE/src/MovilidadUrbana.ApiWeb/Program.cs:L24`, `L38` [E1]. No es Swagger UI ni Scalar. *Identificadora:* pregunta 2. *Guías:* ¿lista cada operación del tramo con sus códigos? ¿Qué prueba falla si deja de publicarse (EJ-N3.5)? *Cierre:* ¿cuándo el documento generado no alcanza y hace falta la spec?

**T-N3.2.2 Seguridad declarada en el documento** (esencial). El documento dice qué operaciones piden credencial y cuáles son públicas a propósito; él mismo se publica con `MapOpenApi().AllowAnonymous()` (`REST:L3025`) [E2]. La forma Bearer del esquema es T-N3.2.4. *Identificadora:* ¿cómo sabe quien llama, sin leer el código, que una operación pide credencial? *Guías:* ¿qué operaciones del tramo declaran seguridad y coincide con lo que la API exige (401 sin credencial)? *Cierre:* ¿qué queda público a propósito y cómo se marca (`[AllowAnonymous]`, `MS-POL`)?

**T-N3.2.3 El contrato en B y en C** (esencial). En B el documento sale del código; en C la spec lo contiene antes (`N8:L384`). *Identificadora:* ¿qué nace primero, el código o el contrato? *Guías:* ¿qué se rompe si el código cambia y el contrato no? En B, ¿de dónde se genera el documento? *Cierre:* ¿cuándo no aplica comparar spec y generado (en B no hay spec previa)?

**T-N3.2.4 Esquema Bearer y prueba con token en Scalar** (sin fuente). El transformer del esquema Bearer y la prueba con token (`REST` §8.3, §8.6, `L3040`, `L3210`). *Identificadora:* ¿cómo prueba alguien desde la interfaz una operación que pide token? *Guías:* ¿qué responde Scalar sin token y con token? ¿Qué transformer declara el esquema (`REST` §8.3)? *Cierre:* ¿qué queda del tema si la API no tiene clientes con token?

**Metodología.** B: generar y leer el documento. C: escribir primero la parte del contrato en la spec y compararla con el generado. **Ejemplos:** EJ-N3.4 a EJ-N3.6.

### U-N3.3 Autenticación: quién llama

Foco A y seguridad · E1, E2 · C2. **Objetivo:** explicar autenticación frente a autorización con 401 y 403 y configurar el ingreso del panel con el sistema de identidad de la plataforma. **Prerrequisito:** U-N3.1. **Nivel:** esencial el concepto y el ingreso («en el esqueleto, ingreso, separación de cuentas», `P:01_PLAN-CUERPO.md:L277`); el esquema JWT de la API, sin fuente (el Plan no nombra JWT). **Evaluación:** ante un compañero, una petición sin credencial (401) y otra con credencial válida (punto 1 de terminado).

**T-N3.3.1 Autenticación frente a autorización** (esencial). «¿Quién eres?» y «¿Qué puedes hacer?», con 401 y 403 (`REST` §2.2, `L413-L425`) [E2]. *Identificadora:* pregunta 4, discriminada de la 5. *Guías:* ¿qué código devuelve una petición sin credencial y cuál una con credencial sin permiso? ¿Reproduce el novel la tabla 401/403 de `REST:L2218` sobre el tramo? *Cierre:* ¿cuándo un rechazo es una regla de negocio, con 409 o 422 (`TAUTH:L46`)?

**T-N3.3.2 Credencial que viaja: cookie y token Bearer** (cookie esencial; Bearer sin fuente). Cookie de la plataforma en el panel: `LE/src/WebBlazor.Login/Program.cs:L21-L22` (`AddAuthentication(CookieAuthenticationDefaults…)`, `AddCookie`) [E1]. Token Bearer: qué es un JWT, claims, firma, vencimiento, refresh (`REST` §2.3-§2.9, `L443-L700`) y `AddJwtBearer` con sus parámetros de validación (`REST` §6.2-§6.5, `L1954-L2169`). Qué no es: un JWT no se revoca por sí mismo (`TAUTH` §«Por qué un JWT no se revoca», `L160`). *Identificadoras:* credencial: si HTTP no recuerda al cliente, ¿qué presenta en cada petición para que el servidor lo reconozca? Claims: ¿qué datos de la identidad viajan con la credencial para que la política decida? *Guías:* ¿qué pasa con un token vencido (`JWT/capturas/12-token-vencido.txt`)? ¿Dónde se configura la cookie del panel (`LE/src/WebBlazor.Login/Program.cs:L21-L22`)? *Cierre:* ¿cuándo no sirve un JWT: qué pasa si hay que revocarlo (`TAUTH:L160`)?

**T-N3.3.3 El sistema de identidad de la plataforma** (esencial). Lo pide el Plan para los usuarios del panel (`P:01_PLAN-CUERPO.md:L232`), con su referencia [8], «Microsoft Learn, autenticación y autorización en Blazor» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L199`) [E2]. **Que sea ASP.NET Core Identity es una interpretación SIN VERIFICAR:** el Plan no lo nombra [E1: `grep -c -i identity` da 0 en los seis índices de `P:` y en `FPT`], y `AUTH:L195`, `L217`, `L574` y `STK:L299` son ítems de un inventario de temas («- ASP.NET Core Identity.», «- Identity y administración de usuarios.»), no un requisito del Plan [E2]. **No hay ejemplo existente de Identity** [E1: `grep -rl` de `AddIdentity`, `AddDefaultIdentity`, `AddIdentityCore`, `IdentityDbContext` en los `.cs` de LD y LE da 0]: `LE/src/WebBlazor.Login/Services/IdentityService.cs` es una «Identidad de laboratorio: una sola credencial fija» (L7) y `JWT/src/RestApiJwt.Auth/Services/UserStore.cs` usa «SOLO la clase de hash, sin ASP.NET Core Identity completo» (L12-L13) [E2]. La página oficial de Identity (`AUTH:L734`) **no se abrió**: SIN VERIFICAR, la abre la segunda instancia antes de redactar. *Identificadora:* ¿quién guarda los usuarios del panel y verifica su contraseña, sin que el proyecto escriba ese código? *Guías:* ¿cómo se crea el primer administrador (`IDEA:L200`)? ¿Qué diferencia hay entre este sistema y la credencial fija de laboratorio de EJ-N3.8? *Cierre:* ¿qué cuentas no pasan por este sistema (el técnico QGIS entra por datos a la base, `P:02_PLAN-ANEXOS.md:L259`, N2)?

**Metodología.** B y C igual; la diferencia está en el contrato (U-N3.2). Actividad: reproducir la tabla de decisión 401/403 de `REST` §6.7 (`L2218`) sobre el ejemplo y luego sobre el tramo. **Ejemplos:** EJ-N3.7 a EJ-N3.9.

### U-N3.4 Autorización por niveles en el servidor

Foco A y seguridad · E1 (nivel 1), E2 (nivel 2). **Objetivo:** traducir los niveles 1 y 2 a políticas en el servidor, con su prueba negativa. **Prerrequisito:** U-N3.3. **Nivel:** esencial niveles 1 y 2 («Niveles 1 y 2 comprobados en el servidor», `P:01_PLAN-CUERPO.md:L277`); complementario cuentas de técnico y de consulta (`L277`, columna de ampliación: «cuentas de técnico y de consulta»); sin fuente niveles 3 («Previsto, sin funciones propias (Etapa 2)», `P:02_PLAN-ANEXOS.md:L251`) y 4 («Por datos iniciales y procedimiento; pantalla en ampliación; resto en Etapas 1 y 2», `L252`): ninguna de las dos líneas los ubica en un bloque, y los decide la integración (`N10` §5.4); opcional la autorización por recurso (el Plan no la pide); T-N3.4.5, sólo si el ADR del proyecto elige el panel en el mismo proceso. **Evaluación:** matriz nivel × operación con un 200 y un 403 por fila.

**T-N3.4.1 `[Authorize]`, roles y políticas** (esencial). Una política es un conjunto de requisitos; si hay varios, «all of the requirements must pass»; se aplica con `[Authorize(Policy = …)]` o `RequireAuthorization(…)` (`MS-POL`) [E2]. Ver `REST` §6.6 (`L2170`) y `TAUTH` (`L176-L206`). *Identificadora:* pregunta 5. *Guías:* ¿qué requisitos tiene la política de escritura, y se cumplen todos («all of the requirements must pass», `MS-POL`)? ¿Qué endpoint del tramo lleva la política y con qué nombre? *Cierre:* ¿cuándo basta `[Authorize]` sin nombre, que usa la política por defecto (`MS-POL`)?

**T-N3.4.2 Seguro por defecto** (esencial). La política de respaldo exige usuario autenticado en los endpoints sin metadatos y «protects newly added endpoints that don't specify authorization metadata»; por omisión es `null` y no exige nada (`MS-POL`) [E2]: es la trampa que el tema muestra. *Identificadora:* ¿qué protege un endpoint nuevo que nadie marcó? *Guías:* ¿qué pasa con un endpoint sin metadatos si la política de respaldo es `null`? ¿Qué endpoints quedan públicos a propósito y cómo se marcan? *Cierre:* ¿qué no cubre (archivos estáticos servidos antes del middleware de autorización, `MS-POL`)?

**T-N3.4.3 Niveles del organismo como políticas** (esencial niveles 1 y 2). Nivel 1 «Solo lectura»; nivel 2 «Alta y modificación» (`P:02_PLAN-ANEXOS.md:L249-L250`) [E2]. `ProductsController` ya tiene la forma: lectura para cualquier autenticado (`L22`) y escritura con política que exige rol (`L48`; `JWT/src/RestApiJwt.Api/Program.cs:L34-L35`) [E1]. Malo frente a bueno, con fuente: SIGMAVIAL «muestra acciones deshabilitadas que igual se ejecutan» (`P:02_PLAN-ANEXOS.md:L255`) [E2]; bueno: la API rechaza con 403 aunque la pantalla muestre el botón. *Identificadora:* ¿cómo se convierten «Solo lectura» y «Alta y modificación» en algo que el servidor compruebe? *Guías:* ¿tiene cada fila de la matriz un 200 y un 403 probados? ¿Qué pasa si la pantalla muestra el botón a un nivel 1 (`P:02_PLAN-ANEXOS.md:L255`)? *Cierre:* ¿qué niveles no entran en la matriz esencial (3 y 4, `L251-L252`)?

**T-N3.4.4 Autorización por recurso** (opcional). «¿esta reserva es tuya?» no se responde mirando el token (`TAUTH:L194`); `IAuthorizationService.AuthorizeAsync` con recurso (`MS-POL`) [E2]. El Plan no fija una regla de titularidad por registro: queda como concepto y su ejemplo es ILUSTRATIVO (EJ-N3.12). *Identificadora:* pregunta 6. *Guías:* ¿qué prueba usa el identificador de otro usuario (`TAUTH:L200`)? ¿Dónde se llama `AuthorizeAsync` con el recurso? *Cierre:* ¿cuándo no aplica (mientras el Plan no fije un dueño por registro)?

**T-N3.4.5 La misma política en el panel** (sólo si el ADR elige el panel en el mismo proceso). El Plan pide «Autorización siempre en el servidor [8]» (`P:02_PLAN-ANEXOS.md:L255`), y [8] es «Microsoft Learn, autenticación y autorización en Blazor» (`P:05_GLOSARIO-Y-REFERENCIAS.md:L199`) [E2]. Si el panel usa Application en el proceso, no pasa por los endpoints y las políticas de T-N3.4.3 no lo cubren: la misma política se aplica en el panel, en el componente con `@attribute [Authorize(Policy = "...")]` («Apply policies to Razor components», `MS-POL`) o en el caso de uso, con su prueba negativa. Si consume la API (variante de los ejemplos), lo cubre T-N3.4.3. **Frontera con N4:** N4 enseña sólo la vista por nivel; la autorización es de este tema (N4 §1.2 y §1.4: `CT/OUTPUTs/Bitacoras/Nucleos/04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md:L62`, `L77`) [E2]. *Identificadora:* si el panel llama al caso de uso sin pasar por la API, ¿quién comprueba el nivel? *Guías:* ¿qué componente o caso de uso lleva la política y cuál es su prueba negativa? ¿Es la misma política que protege la API? *Cierre:* ¿cuándo no aplica: si el panel consume la API, como en la variante de los ejemplos?

**Metodología.** B: la matriz de permisos es entregable de la tarea 4 y cada fila es un criterio de aceptación. C: la matriz va a la spec como requisito y la verificación la recorre (N8, U-N8.4). **Ejemplos:** EJ-N3.10 a EJ-N3.12.

### U-N3.5 Secretos y configuración

Seguridad · E1 a E4. **Objetivo:** sacar del repositorio la clave de firma y la cadena de conexión y leerlas con configuración tipada. **Prerrequisitos:** U-N1.3; U-N3.3 sólo para la clave de firma. **Nivel:** esencial la cadena de conexión («Contraseñas fuera del repo», `P:02_PLAN-ANEXOS.md:L262`); la clave de firma JWT y `JwtOptions`, sin fuente. **Evaluación:** un clon limpio no contiene secretos y la aplicación arranca con valores del entorno (punto 4 de terminado).

**T-N3.5.1 Qué es un secreto** (esencial; la parte de tokens, sin fuente). «Quien la conozca puede fabricar tokens válidos» (`REST` §11.3, `L4452`) [E2]; la cadena de conexión permite entrar a la base. *Identificadora:* ¿qué dato, si se filtra, permite fabricar tokens válidos o entrar a la base? *Guías:* ¿qué valores del proyecto son secretos: la clave de firma, la cadena de conexión? ¿Contiene alguno un clon limpio? *Cierre:* ¿qué valor de configuración no es secreto y puede quedar versionado?

**T-N3.5.2 Variables de entorno y Secret Manager** (esencial). Las variables de entorno evitan secretos en el código, pero «are commonly stored as plain, unencrypted text»; Secret Manager no cifra y es «for development purposes only»; el separador `__` sirve en todas las plataformas (`MS-SEC`) [E2]. *Identificadora:* pregunta 7. *Guías:* ¿dónde vive la clave en desarrollo y dónde en el contenedor? ¿Qué separador usa la variable de entorno para una sección anidada (`__`, `MS-SEC`)? *Cierre:* ¿cuándo no sirve Secret Manager: fuera de desarrollo («for development purposes only», `MS-SEC`)?

**T-N3.5.3 Opciones tipadas** (sin fuente, por ser JWT). `JwtOptions` (`REST` §5.3, `L1282`); `AUTH:L180-L190`. *Identificadora:* ¿cómo lee el código la clave sin saber de dónde viene? *Guías:* ¿qué pasa al arrancar si falta la clave o es corta (`ValidateOnStart`, `REST:L4456`)? ¿Qué sección de configuración enlaza la clase de opciones (`REST:L1272`)? *Cierre:* ¿qué valor no necesita una clase de opciones?

**Metodología.** B: la tarea «sacar los secretos del repositorio» lleva como criterio de aceptación la evaluación de esta unidad. C: el requisito «Contraseñas fuera del repo» (`P:02_PLAN-ANEXOS.md:L262`) va a la spec y la verificación revisa un clon limpio. Común: leer los dos ejemplos «malos» de los criterios de calidad y mover sus valores a Secret Manager en desarrollo (EJ-N3.14).

**Criterios de calidad.** Malo: la credencial fija en constantes de `LE/src/WebBlazor.Login/Services/IdentityService.cs` (L7, L18-L19) (EJ-N3.8) y la clave de firma en `appsettings.json` de Auth y de Api (L11 de cada uno), marcada `SOLO-DESARROLLO` (`REST:L4456`) (EJ-N3.13) [E1: `grep`]. Bueno: ningún valor secreto en el código ni en archivos de configuración versionados («Never store passwords or other sensitive data in source code or configuration files», `MS-SEC`) [E2].

**Ejemplos:** EJ-N3.13, EJ-N3.14; EJ-N3.8 como «malo». El paso a contenedores es de N6.

### U-N3.6 La identidad en la trazabilidad

Foco A y seguridad · E1, E2 (E3 en ampliación). **Objetivo:** tomar el autor de la identidad autenticada, nunca del cuerpo, y probar que no se puede suplantar. **Prerrequisitos:** U-N3.3, U-N3.4, U-N2.5. **Nivel:** esencial («fecha y autor por la aplicación en tramo y bacheo, con prueba contra la suplantación», `P:01_PLAN-CUERPO.md:L277`; punto 5 de terminado). **Evaluación:** una prueba con autor falso verifica que se graba el de la identidad.

**T-N3.6.1 Autor desde `ClaimsPrincipal`** (esencial). Autor = «persona, nombre de cuenta», «sin suplantación, con prueba» (`P:02_PLAN-ANEXOS.md:L261`) [E2]. Cómo se lee el claim en Application sin depender de ASP.NET Core es una abstracción que `AUTH:L569` llama «Abstracciones de identidad» [E2]; su forma concreta la fija N1 (A CONSTRUIR). *Identificadora:* pregunta 8. *Guías:* ¿de qué dato de la identidad sale el nombre de cuenta? ¿Qué prueba manda un autor falso y qué verifica? *Cierre:* ¿cuándo el autor no lo pone la aplicación: la edición desde QGIS, en ampliación («Fecha y autor por QGIS», `P:01_PLAN-CUERPO.md:L277`)?

**T-N3.6.2 Cuentas separadas** (esencial). App, técnico y consulta (`P:02_PLAN-ANEXOS.md:L262`); la cuenta de base es de N2 y el usuario de la aplicación es de este tema. Sin pregunta identificadora propia: cita la de T-N2.2.2, dueña, y la aplica a la identidad. *Guías:* ¿qué puede y qué no puede la cuenta de la aplicación (`P:02_PLAN-ANEXOS.md:L262`)? ¿Qué cuenta es de la base (N2) y cuál de la aplicación (este tema)? *Cierre:* ¿qué parte no enseña este tema: las cuentas y roles de la base (N2, T-N2.2.2)?

**Metodología.** B: «el autor es el de la identidad» es criterio de aceptación de la historia del alta del tramo (N7), y su prueba es la de la evaluación. C: la regla del Plan (`P:02_PLAN-ANEXOS.md:L261`) va a la spec como requisito y la verificación corre la prueba de suplantación. Actividad común: escribir la prueba de EJ-N3.15 con un autor falso en el cuerpo. **Ejemplo:** EJ-N3.15.

### U-N3.7 Lo que no hace falta todavía

Seguridad · sin escenario del Plan (se conserva y se explica, `N10` §4). **Objetivo:** reconocer por su nombre OAuth 2.0, OIDC, API Key, servidor de autenticación independiente, servicio a servicio, mTLS, BFF y autenticación en MAUI, y decir por qué no están en las 60 h. **Prerrequisitos:** U-N3.3, U-N3.4. **Nivel:** opcional; el compromiso de 60 h no los nombra (`P:01_PLAN-CUERPO.md:L178`) [E2]; excepción anotada: la captura móvil (`IDEA:L196`) es Bloque 3. **Evaluación:** tabla «qué problema resuelve / por qué aquí no». Fuentes: `AUTH:L67-L150`, `L207-L458`, `L494`, `L532-L541`, `L601-L623`; `TAUTH:L117`. *Identificadora:* ¿qué mecanismo resolvería un problema que el Plan no plantea? *Guías:* ¿qué problema resuelve cada uno y qué frase del Plan haría falta para pedirlo? ¿Qué ejemplo existente lo usa (EJ-N3.7, arquitectura B)? *Cierre:* ¿cuándo dejaría de ser opcional (captura móvil, clientes con token)? **Metodología:** B y C igual, sin práctica: una lámina con la tabla de la evaluación. Actividad: ubicar EJ-N3.7 en el mapa; su topología de tres proyectos (`RestApiJwt.Auth` como «Servicio de autenticación», `REST:L717-L725`) es la arquitectura B de `AUTH:L280` [E2]. **Ejemplo:** EJ-N3.7.

## 4. Ejemplos

Rutas verificadas con `ls` o `grep` el 2026-12-06 [E1]. Estados (`N10` §6; `ART` §0): E existente; E\* existente sin salida registrada, que cuenta como A CONSTRUIR hasta pasar la verificación de ejemplos (G2); AC A CONSTRUIR. «Sin versionar» es `??` en `git status` de LD. Cada entrada: tema, tipo, estado y escenario; ruta; aporte al caso (Relevamiento-Tramos-Viales-V1).

**Existentes.**
- **EJ-N3.1** (T-N3.1.2-3; puntual; E, salida capturada, sin versionar; E1): `JWT/src/RestApiJwt.Api/Controllers/ProductsController.cs`; `JWT/capturas/11-curl-flujos.txt`. Forma del ABM que replica el tramo.
- **EJ-N3.2** (T-N3.1.2; puntual; E\*; E1): `LE/src/MovilidadUrbana.ApiWeb/Controllers/LocalidadesController.cs`, sin autenticación [E1: no hay `AddAuthentication` en su `Program.cs`]. Contraste: API sin identidad.
- **EJ-N3.4** (T-N3.2.1-2, T-N3.2.4; puntual; E, salida capturada, sin versionar; E1): `JWT/capturas/13-openapi-scalar.txt`, `14-scalar.png`; el esquema que muestra es Bearer: esa parte tiene el nivel de T-N3.2.4 (sin fuente). Modelo del documento.
- **EJ-N3.5** (T-N3.2.1; puntual; E\*; E1): `LE/tests/MovilidadUrbana.ApiWeb.Tests/DocumentationTests.cs`. Prueba de que el contrato existe.
- **EJ-N3.7** (T-N3.3.2; U-N3.7; puntual; E, salida capturada, sin versionar; nivel: sin fuente): `JWT/src/RestApiJwt.Auth/`; `JWT/capturas/10-cliente-demo.txt`, `12-token-vencido.txt`. Su topología, tres proyectos con un «Servicio de autenticación» propio (`REST:L717-L725`), es la arquitectura B de `AUTH` §6 (`AUTH:L280`), opcional (U-N3.7): del ejemplo se toman sólo el token, los claims y el vencimiento. Token, vencimiento y renovación.
- **EJ-N3.8** (T-N3.3.2; U-N3.5 como «malo»; puntual; E\*, simplificación de laboratorio; E1): `LE/src/WebBlazor.Login/` y `LE/tests/WebBlazor.Login.E2ETests/LoginE2ETests.cs`. «Identidad de laboratorio: una sola credencial fija» en constantes (`LE/src/WebBlazor.Login/Services/IdentityService.cs:L7`, `L18-L19`) [E1]: no se copia, y es el «malo» de los criterios de calidad de U-N3.5. Ingreso por cookie en Blazor Server.
- **EJ-N3.10** (T-N3.4.1-3; puntual; E, salida capturada, sin versionar; E1): `ProductsController.cs:L22`, `L48`; `Program.cs:L34-L35`; 403 en `11-curl-flujos.txt` (4 líneas con `403`, `grep -c`). Lectura frente a escritura = nivel 1 frente a 2.
- **EJ-N3.13** (T-N3.5.2-3; puntual; E, sin versionar; clave de firma sin fuente): `REST` §4.6 (`L1076`) y §11.3 (`L4450`). Qué se simplifica y qué no.

**Compuerta.** `Guides/RestAPI/` está sin versionar (LD en `19fa5b9`, con `?? Guides/RestAPI/`) y LE local está en `59399ba` (2026-10-27) [E1]. Antes de presentar EJ-N3.1, 3.4, 3.7, 3.10 y 3.13 como existentes en el material, su ruta debe aparecer en `git ls-files` de LD; si no, se re-rotulan A CONSTRUIR. Lo de LE vale para `59399ba`.

**A CONSTRUIR** (qué demuestra; aporte al caso de estudio).
- **EJ-N3.3** (T-N3.1.2; puntual; E1): endpoints Minimal API de alta, modificación y consulta del tramo con superficie, que llaman al caso de uso de U-N1.5. Puerta de entrada del caso.
- **EJ-N3.6** (T-N3.2.3; puntual; E1, E2, E7): documento OpenAPI de tramo y bacheo con el esquema de seguridad; en C, escrito primero en la spec. Contrato compartido entre B y C.
- **EJ-N3.9** (T-N3.3.3; integración; E1): ingreso al panel con el sistema de identidad de la plataforma; primer arranque que crea el administrador (`IDEA:L200`). Ingreso del caso.
- **EJ-N3.11** (T-N3.4.2-3; integración; E1, E2): políticas de nivel 1 y 2 sobre los endpoints del tramo y del bacheo, con política de respaldo; matriz nivel × operación con 200 y 403. Núcleo del practicante C.
- **EJ-N3.12** (T-N3.4.4; puntual; nivel: opcional; E6): autorización por recurso: un analista de un proyecto no modifica tramos de otro. **ILUSTRATIVO:** el Plan no tiene esa regla y el nivel 3 está «Previsto, sin funciones propias (Etapa 2)» (`P:02_PLAN-ANEXOS.md:L251`); se construye sólo si el caso de estudio (`NI`) fija una regla con fuente. Variante del caso.
- **EJ-N3.14** (T-N3.5.2; puntual; E4): cadena de conexión a PostGIS y clave fuera del repo, con `dotnet user-secrets` en desarrollo y variables de entorno en el contenedor (con N6). Demostración en otra computadora.
- **EJ-N3.15** (T-N3.6.1; integración; E1, E2): alta de tramo con autor tomado de la identidad y prueba de suplantación (cuerpo con autor falso). Trazabilidad del caso.

**Lugar en el caso de estudio** (`ART` §7: incrementos de `NI` §4.2, corregidos por la resolución de la deuda D1) [E2].
- **I1, esqueleto de punta a punta (36 h):** U-N3.1 sobre la entidad de ejemplo → U-N3.3, el ingreso del panel, después de U-N4.1; U-N3.5 en su parte esencial (cadena de conexión). El ingreso va en el esqueleto: «en el esqueleto, ingreso, separación de cuentas y primer registro de fecha y autor» (`PC:L277`); el terminado de I1 dice «El panel consume la API por loopback» (`NI` §4.2, I1), lo que pide U-N3.1 en I1.
- **I2, porción A, tramo con superficie (39 h):** U-N3.1 sobre el tramo y U-N3.2.
- **I4, porción C, niveles 1 y 2 y autor sin suplantación (46–49 h):** U-N3.3 (401 frente a 403) → U-N3.4 → U-N3.6; U-N3.3 se completa con el 403, que llega con U-N3.4.
- **X, opcionales:** el escenario E6, el de EJ-N3.12. U-N3.7 no figura en ningún incremento: es opcional.
- **Integraciones parciales** del árbol del caso: EJ-N3.9, EJ-N3.11 y EJ-N3.15. **Pruebas de concepto** que tocan el tema: PdC-2, el panel pasa por la API, y PdC-3, autor sin suplantación; ninguna se presenta como ejecutada.
- **Orden en las tareas del Plan** (`ART` §4.3): en T4, la matriz de U-N3.4 como documento; en T5, U-N3.1 sobre la entidad de ejemplo → U-N3.3 y U-N3.5 en su parte esencial; en T6–T7, U-N3.1 sobre el tramo → U-N3.2 → U-N3.4 (niveles 1 y 2), que completa U-N3.3 con el 403, y U-N2.5 → U-N3.6.

## 5. Evaluación y nivel

**Criterio.** Esencial: lo pide el compromiso de 60 h, que incluye «niveles 1 y 2 y fecha y autor desde la aplicación; API y panel en contenedores» (`P:01_PLAN-CUERPO.md:L178`) [E2]. Complementario: Bloques 1 y 2 (`L179`). Opcional: no lo pide el Plan. Sin fuente: un tema que no se puede ubicar en esa tabla; lo decide la integración (`N10` §5.4) o, en lo que depende del panel, el ADR del proyecto.

**Niveles.** Están en la ficha de cada unidad y tema; los temas condicionados al panel o a la decisión de autenticación de la API se señalan allí.

**Evaluación.** Se ancla a la definición de terminado (`P:02_PLAN-ANEXOS.md:L239`; `N10` §5.5) más la prueba de identificación de `N10`: dada la pregunta, el novel nombra el concepto y su vecino. Puntos: U-N3.1 y 3.2, el 3; U-N3.3, el 1; U-N3.5, el 4; U-N3.6, el 5.

## 6. Relación con otros temas

Hermanos en `CT/ARTIFACTs/Temas/`. Filas: N3 §6, `COH` §2.1 y, para U-N1.7, `ART` §4.4 [E2].

| Dirección | Tema hermano | Qué |
| --- | --- | --- |
| Toma | `01-Arquitectura-Clean-NET-Y-Dependencias.md` | Casos de uso (U-N1.5), inyección (U-N1.3), estructura (U-N1.6) y el criterio del panel (U-N1.7) |
| Toma | `02-Persistencia-Y-Esquema-Versionado.md` | Esquema estable, columnas de autor (U-N2.5), cuentas de base (T-N2.2.2) |
| Toma | `07-Desarrollo-Tradicional-Scrum.md` | Historias y la matriz de permisos de la tarea 4 como criterios de aceptación (U-N7.3, U-N7.5) |
| Toma | `10-Metodo-Preguntas-Forma-Y-Produccion.md` | Plantilla y fichas |
| Entrega | `02-Persistencia-Y-Esquema-Versionado.md` | Identidad del autor para U-N2.5 (U-N3.6) |
| Entrega | `04-Interfaz-Blazor-UI-Y-Flujo-De-Usuario.md` | Endpoints, ingreso y políticas que la pantalla respeta (U-N4.3 por la API; U-N4.5) |
| Entrega | `05-Testing-Variantes-Y-Criterios.md` | Objeto a probar: 401, 403, suplantación, contrato (U-N5.3) |
| Entrega | `06-Entorno-Contenedores-Git-CICD.md` | API que levantar y secretos por entorno (U-N6.4, U-N6.5) |
| Entrega | `08-Desarrollo-Asistido-IA-SDD.md` | Contrato OpenAPI como parte de la spec (U-N8.2) |
| Entrega | `09-Mapas-Y-GIS.md` | Endpoint de sólo lectura de la capa (U-N9.4) |

## 7. Insumos para la segunda instancia

En orden de prioridad:
1. EJ-N3.11 (niveles 1 y 2 con prueba) y EJ-N3.15 (autor sin suplantación): son el compromiso del practicante C (`P:01_PLAN-CUERPO.md:L277`) y no tienen ejemplo.
2. EJ-N3.3 y EJ-N3.6 (endpoints y contrato del tramo): punto 3 de terminado; los consumen N4, N5 y N8.
3. Guía temática de U-N3.3 y U-N3.4 sobre `REST` y `TAUTH`, re-anclada al dominio vial: el material existe para otro dominio (productos, reservas) y se copia el patrón (`N10` §3.5).
4. EJ-N3.9 y EJ-N3.14: dependen del panel y de N6.
5. Verificar el versionado de `Guides/RestAPI/` (condición para citar como existente) y abrir la página oficial de Identity (`AUTH:L734`): la equivalencia queda SIN VERIFICAR hasta entonces (`COH` §7, P-12).
6. U-N3.7 como lámina de una página (opcional).

## 8. Fuentes y diferencias entre el núcleo y el artefacto

**Siglas.** Raíz `/vm_ext/workspaces/workspace-dev`. `P:` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo.Documentacion/ia-db/indexes/` (`PC` = `01_PLAN-CUERPO.md`, `PA` = `02_PLAN-ANEXOS.md`). `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`. `AUTH`, `STK` = `CT/INPUTs/Temario-Web-API-Authentificacion.md`, `Temario-Stack-Dot-NET.md`. `LD/` = `LAB/Lab-Documentos/Lab-Documentos/`; `LE/` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor/`. `REST` = `LD/Guides/RestAPI/RestAPI-Guide.md`; `JWT/` = `LD/Guides/RestAPI/Ejemplos/RestApiJwt/`. `TAUTH`, `TMIN`, `TPRU` = `LD/Guides/Arquitectura/Organizacion-Estilo-Rest-API/` con `70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md`, `80-Implementacion-en-NET/Minimal-APIs-y-Controllers.md` y `Pruebas-de-API.md`. `IDEA` = `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/Idea-Inicial-Ejemplo-Integrador.md`. `ARQ` = `LD/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`. `KB-PANEL` = `IA/IA.Knowledge.Base/Knowledges/Knowledge-Template-Blazor-Interactive-Server-Panel-De-Control.md`. `FPT` = `GROUPs/Activo-Viales/Documentacion-Institucional/Documentacion.Institucional-PlanDeTrabajo/Plan-De-Trabajo-Completo/Final-Plan-Trabajo.md`. `DOC-SDD` = `LD/Guides/Documentacion-Tecnica/Creacion-Guias-Tecnicas/95-Transversales/Spec-Driven-Development.md`. `N1`…`N10` = núcleos 1.1 en `CT/OUTPUTs/Bitacoras/Nucleos/`; `COH`, `NI` = `CT/OUTPUTs/Bitacoras/00-Cohesion-Global.md`, `…/NI-Caso-De-Estudio.md`; `ART` = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`. `MS-APIS` = https://learn.microsoft.com/en-us/aspnet/core/fundamentals/apis (actualizada 2026-12-03); `MS-POL` = https://learn.microsoft.com/en-us/aspnet/core/security/authorization/policies (actualizada 2026-12-02); `MS-SEC` = https://learn.microsoft.com/en-us/aspnet/core/security/app-secrets (actualizada 2026-12-04); las tres, consultadas el 2026-12-06. [E1] comando con su salida; [E2] cita con archivo y línea.

**Fuentes** (N3 §9) [E2].

| Fuente | Qué sostiene |
| --- | --- |
| `P:01_PLAN-CUERPO.md:L178-L179`, `L221`, `L232`, `L277`; `P:02_PLAN-ANEXOS.md:L239`, `L249-L255`, `L259`, `L261-L262`; `P:05_GLOSARIO-Y-REFERENCIAS.md:L199` | Niveles de alcance, API con OpenAPI e identidad de la plataforma, compromiso del practicante C; terminado, niveles, QGIS por datos, trazabilidad, cuentas y secretos; referencia [8] |
| `AUTH:L25-L206`, `L506-L600`, `L601-L640`, `L734`; `STK:L278-L304` | Inventario de temas, Identity, pruebas, lo avanzado |
| `REST` (L1-L15, L392-L700, L1282, L1954-L2405, L2613-L2845, L2999-L3250, L4450-L4490); `JWT/` (`src/`, `capturas/`) | Ejemplo principal con salidas capturadas |
| `TAUTH:L40-L46`, `L117`, `L160`, `L176-L206`; `TMIN:L38`, `L50-L56`, `L216`; `TPRU:L169` | Qué no son, autorización por recurso, decisión de modelo, `.http` |
| `LE/src/MovilidadUrbana.ApiWeb/Program.cs:L24`, `L38`; `LE/src/WebBlazor.Login/Program.cs:L21-L22`; `IdentityService.cs:L7`, `L18-L19`; `UserStore.cs:L12-L13`; `JWT/src/*/appsettings.json:L11` | OpenAPI, cookie, credencial fija, hash sin Identity, claves de ejemplo |
| `IDEA:L65`, `L108-L110`, `L196`, `L200` | Roles, sesión móvil, primer arranque |
| `MS-APIS`, `MS-POL`, `MS-SEC` | Minimal APIs; políticas, requisitos, fallback, componentes Razor; secretos |

La página oficial de ASP.NET Core Identity no se abrió: SIN VERIFICAR.

**Diferencias entre el núcleo y el artefacto** (rige el artefacto, posterior y verificado). 1. U-N3.5: el núcleo la daba esencial entera; el artefacto, sólo la cadena de conexión (clave de firma y `JwtOptions` sin fuente; U-N3.3 sólo para la clave de firma). 2. T-N3.4.5: el núcleo la condicionaba a una decisión pendiente; el artefacto, a que el ADR elija el panel en el mismo proceso. 3. Panel y API: el artefacto adopta, para los ejemplos, que el panel consume la API, con la propagación de identidad esencial. 4. T-N3.6.2: sin pregunta identificadora propia (cita la de T-N2.2.2). 5. Equivalencia con ASP.NET Core Identity: ya no depende de la decisión sobre el panel; queda SIN VERIFICAR hasta que la segunda instancia abra la página oficial. 6. Título de U-N3.7: el del artefacto («Lo que no hace falta todavía»).
