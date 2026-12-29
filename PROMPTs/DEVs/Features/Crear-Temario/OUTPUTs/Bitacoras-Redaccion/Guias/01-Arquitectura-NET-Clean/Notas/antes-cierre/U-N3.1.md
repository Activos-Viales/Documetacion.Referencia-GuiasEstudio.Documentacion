<a id="u-n3-1"></a>
## U-N3.1 La API como adaptador de entrada

Marca PPS: esencial (DoD 3) · [T-N3.1.4](#t-n3-1-4), opcional

**Qué es.** Hasta aquí, el alta de un tramo sólo la puede pedir un programa que tenga el caso de uso en su propio código: la prueba unitaria de [U-N1.5](#u-n1-5)<!-- etapa 6 -->. El panel, una prueba de integración o la app de la cuadrilla no comparten ese código: llegan por la red. Esta unidad pone una puerta HTTP delante del caso de uso, la API, que traduce lo que llega al Command, llama al caso de uso y traduce el resultado a una respuesta, sin decidir ninguna regla. También decide qué campos del tramo salen por esa puerta. El contrato publicado de la API (OpenAPI) se trata en [U-N3.2](#u-n3-2), y quién puede llamar, en [U-N3.3](#u-n3-3) y [U-N3.4](#u-n3-4).

**Para quién.** El practicante que construye la porción del tramo (E1) y después la del bacheo (E2), en el compromiso de la PPS (C3); con el desarrollo tradicional o con SDD (C1), porque la API es la misma. Lo necesita también quien escribe el panel ([U-N4.3](#u-n4-3)<!-- etapa 6 -->) y quien prueba la API ([U-N5.3](#u-n5-3)<!-- etapa 6 -->, guía 2). E1 a E7 son los escenarios del caso; C1 a C5, los contextos que cambian la respuesta, e I0 a I7, los incrementos en que se construye; los define el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 -->, [contextos](#mr-contextos)<!-- etapa 6 --> e [incrementos](#mr-incrementos)<!-- etapa 6 -->).

**Qué deja.** Exponer el alta y la consulta del tramo con un controlador que responde 201, 200, 400, 404 y 422 según el caso, sin la regla adentro, y publicar un contrato de salida propio, distinto de la entidad. Se comprueba con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»<!-- etapa 6: PA:L239 -->, con las pruebas de la API de EJ-N3.3 y EJ-N3.16 en verde, y respondiendo la pregunta identificadora de [T-N3.1.2](#t-n3-1-2) y la de [T-N3.1.3](#t-n3-1-3).

**Qué hay que saber antes.**
- [U-N1.5](#u-n1-5)<!-- etapa 6 --> (guía 1, el caso de uso con su Command y su prueba sin base): el controlador lo llama tal cual.
- [U-N1.3](#u-n1-3)<!-- etapa 6 --> (guía 1, la inyección de dependencias): el controlador recibe el caso de uso por su constructor.
- [U-N1.10](#u-n1-10)<!-- etapa 6 --> (guía 1, `Program.cs` y el contenedor de servicios): las dos mitades del arranque, donde se registran los controladores.
- [U-N2.7](#u-n2-7)<!-- etapa 6 --> y [U-N2.3](#u-n2-3)<!-- etapa 6 --> (guía 1, el modelo y las migraciones): el ejemplo trae la base del tramo ya migrada; aquí sólo se usa.
- Levantar PostgreSQL en un contenedor ([U-N6.2](#u-n6-2)<!-- etapa 6 -->, complemento de Entorno), para las pruebas con base.
- Las historias HC-2 y HC-3 y el diccionario del tramo: se dan hechos en `Caso-De-Estudio.md` (§3.2 y §4.3); las historias se aprenden a escribir en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.

**Temas.** [T-N3.1.1 HTTP y REST](#t-n3-1-1) · [T-N3.1.2 Endpoint con controladores](#t-n3-1-2) · [T-N3.1.3 Validación, códigos y ProblemDetails](#t-n3-1-3) · [T-N3.1.4 Minimal APIs: lo que Microsoft recomienda para proyectos nuevos](#t-n3-1-4) · [T-N3.1.5 DTO y su mapeo](#t-n3-1-5)

<a id="t-n3-1-1"></a>
### T-N3.1.1 HTTP y REST

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: ninguno propio; usa los pedidos capturados de EJ-N3.3 (ver [T-N3.1.2](#t-n3-1-2))

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer y a escribir un pedido HTTP a la API del tramo: qué parte nombra la cosa, qué parte dice qué hacer con ella, qué viaja en el cuerpo y qué dice el número de la respuesta.

**Qué se necesita.** Haber usado alguna vez una página web, y saber qué es un objeto con propiedades en C# ([U-N1.0](#u-n1-0)<!-- etapa 6 -->).

El panel, una prueba y otro programa le van a pedir lo mismo al servidor: «guardá este tramo», «dame aquel». Si cada uno lo pidiera a su manera, el servidor necesitaría una puerta por cliente. HTTP es el idioma que ya hablan todos, y REST es una forma de usarlo para que la API se lea igual de una operación a la otra. Esta sección da las palabras que usan las cuatro siguientes. No enseña a diseñar una API grande: da una definición práctica para empezar, y dice qué no cubre.

#### 2. Definición

**Si el panel, una prueba y otro programa piden lo mismo, ¿qué idioma común usan?**

**Respuesta: HTTP, un protocolo de pedido y respuesta: el cliente manda un pedido a una dirección y el servidor contesta con un número y, a veces, un cuerpo.**

Resuelve que clientes escritos en lenguajes distintos (C# en las pruebas, el navegador en el panel, la app móvil de la guía 7) usen la misma puerta. **Qué no es:** una llamada a un método de C#. El cliente no conoce `AltaDeTramoHandler` ni sus tipos: sólo conoce la dirección, el verbo y el texto que manda. Si cambia el nombre de una clase de C#, el cliente no se entera; si cambia la dirección, deja de funcionar.

**¿Qué parte del pedido nombra la cosa sobre la que se actúa?**

**Respuesta: el recurso, identificado por su dirección (URI): `/api/tramos` es la colección de tramos y `/api/tramos/{id}` es un tramo.**

«The target of an HTTP request is called a "resource"» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-3.1), §3.1). **Qué no es:** una tabla de la base. El recurso «tramo» de la API no tiene por qué tener las mismas columnas que la tabla `Tramos`; qué campos muestra lo decide [T-N3.1.5](#t-n3-1-5). Tampoco es una acción: `/api/crearTramo` mezcla el recurso con lo que se quiere hacer, y esa parte la dice el verbo.

**¿Qué parte del pedido dice qué hacer con el recurso?**

**Respuesta: el verbo (en HTTP, el método): `GET` pide una representación y `POST` le entrega datos al recurso para que los procese.**

«The GET method requests transfer of a current selected representation for the target resource» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.1), §9.3.1); «The POST method requests that the target resource process the representation enclosed in the request according to the resource's own specific semantics» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.3), §9.3.3). El ABM del tramo queda así: alta, `POST /api/tramos`; consulta, `GET /api/tramos/{id}`; modificación, `PUT /api/tramos/{id}` (A CONSTRUIR: la historia HC-4 del caso la pide, y ningún ejemplo de esta guía construye todavía la operación de cambio del tramo); baja, `DELETE`, que en esta versión no existe. Dos propiedades que conviene saber desde ahora: un método es **seguro** si sólo lee («essentially read-only», [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.1), §9.2.1), como `GET`; y es **idempotente** si repetirlo deja el servidor igual que hacerlo una vez: «PUT, DELETE, and safe request methods are idempotent» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), §9.2.2). `POST` no es ninguna de las dos: dos altas iguales no son una. **Qué no es:** un detalle de estilo. Si la consulta se hiciera con `POST`, un navegador o un intermediario no sabría que puede repetirla sin riesgo.

**¿Qué le dice el servidor al cliente, en un número, sobre lo que pasó?**

**Respuesta: el código de estado: los 2xx dicen que salió bien, los 4xx que el pedido tiene un problema del cliente y los 5xx que falló el servidor.**

Resuelve que el cliente decida qué hacer sin leer un texto: un 201 es «creado», un 404 es «no está», un 500 es «no es culpa tuya». **Qué no es:** el mensaje de error. El número es lo estable; la explicación en palabras viaja en el cuerpo y se trata en [T-N3.1.3](#t-n3-1-3).

**¿En qué forma viajan los datos del tramo dentro del pedido y de la respuesta?**

**Respuesta: en una representación de texto; en esta API, JSON, que el encabezado `Content-Type: application/json` anuncia.**

JSON (*JavaScript Object Notation*) escribe un objeto como pares nombre y valor entre llaves: `{"codigo":"RN99990040","superficie":"Pavimentada"}`. ASP.NET Core convierte el JSON en un objeto de C# al entrar y un objeto en JSON al salir; esa conversión se llama **serialización**. **Qué no es:** el objeto de C#. En el JSON no hay tipos de C#: sólo texto, número, verdadero o falso, objeto, lista y `null`. Por eso un enum de C# puede salir como número (`"superficie":1`), un caso que [T-N3.1.5](#t-n3-1-5) mide.

**¿Qué hace que una API sobre HTTP se lea igual de una operación a la otra?**

**Respuesta: el estilo REST, que pide una interfaz uniforme (recursos con dirección, verbos con su significado, códigos y representaciones) y pedidos sin estado guardado en el servidor.**

Lo definió Roy Fielding: «The central feature that distinguishes the REST architectural style from other network-based styles is its emphasis on a uniform interface between components», y la comunicación sin estado exige que «each request from client to server must contain all of the information necessary to understand the request» ([Fielding, 2000, cap. 5](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)). Para este capítulo es **una definición práctica para empezar** (criterio de esta guía): recursos con dirección, verbos con su significado y códigos correctos. **Qué no es:** cualquier API que use HTTP. Una API que manda todo por `POST /api/ejecutar` con el nombre de la operación en el cuerpo usa HTTP y no es REST en este sentido. Fielding pide más (por ejemplo, que las respuestas lleven enlaces a las acciones siguientes); esta guía no lo construye.

Términos de apoyo: protocolo, URI, cuerpo, encabezado, serialización, método seguro, idempotente.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Las palabras para leer el alta y la consulta del tramo: `POST /api/tramos`, `GET /api/tramos/{id}`, 201, 200, 404 | C3: en I1 se usa sobre la entidad de ejemplo; en I2, sobre el tramo ([incrementos](#mr-incrementos))<!-- etapa 6: ART §7 --> |
| E2 | El bacheo es otro recurso, con sus propios verbos; el vocabulario no cambia | Ninguno |
| E3, E6 | No aplica: el técnico corrige la geometría desde QGIS contra la base (E3), y la revisión en oficina (E6) no tiene API propia en esta guía | — |
| E4 | En otra computadora, la API se llama igual: cambia la dirección del servidor, no los verbos ni los códigos | La dirección sale de la configuración |
| E5 | La app de la cuadrilla habla el mismo idioma con la misma API (U-N13.8, A CONSTRUIR, guía 7) | C2: cliente MAUI sin conexión, que manda cuando vuelve la red |
| E7 | Al partir una historia en tareas, «exponer el alta» ya se puede escribir con verbo, recurso y códigos | C1: ver abajo |

En C1 el vocabulario es el mismo. Con B, el verbo y la dirección salen de la tarea que nace de la historia HC-2; con C, la especificación los fija antes de escribir el código, y el contrato OpenAPI los publica ([U-N3.2](#u-n3-2)).

#### 4. Ejemplos concretos

Este tema no tiene un ejemplo propio: los pedidos de EJ-N3.3, que se describe entero en [T-N3.1.2](#t-n3-1-2), sirven para leer las cinco partes. Uno capturado, tal como lo imprimió la prueba (`>` es lo que manda el cliente y `<` lo que contesta el servidor):

```text
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 201 Created
< Location: http://localhost/api/tramos/339a4822-24d6-4f86-b615-bbc4c239e758
```

Cómo se lee: `POST` es el verbo; `/api/tramos`, el recurso (la colección); la segunda línea, el cuerpo en JSON; `201 Created`, el código; `Location`, un encabezado de la respuesta con la dirección del tramo nuevo, como pide la norma: «The primary resource created by the request is identified by either a Location header field in the response or, if no Location header field is received, by the target URI» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.2), §15.3.2). El identificador cambia en cada corrida. Dónde: `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/SALIDA.md`, paso 6 (revisión `b2428a1`).

Ejercicio, sin código: en la misma salida, el `DELETE /api/tramos/{id}` responde `405 Method Not Allowed` con el encabezado `Allow: GET`. Buscá en [T-N3.1.3](#t-n3-1-3) por qué la norma obliga a mandar ese encabezado.

#### 5. Preguntas guía

- ¿Qué verbo y qué dirección corresponden al alta, a la modificación y a la consulta del tramo?
  *Pista:* la tercera pregunta de la [parte 2](#t-n3-1-1), en el párrafo que arma el ABM del tramo.
- En un pedido capturado, ¿qué parte nombra el recurso y cuál la acción? ¿Dónde está el dato que manda el usuario?
  *Pista:* el pedido de EJ-N3.3 y su «Cómo se lee», en la [parte 4](#t-n3-1-1); el dato, en la cuarta pregunta de la parte 2.
- Te proponen `GET /api/tramos/borrar/7`: ¿qué propiedad de `GET` rompe, y qué puede pasar si un programa repite ese pedido?
  *Pista:* las dos propiedades que cierran la tercera pregunta de la [parte 2](#t-n3-1-1).
- ¿Cuándo no aplica? Cuando los dos lados son el mismo programa: si el panel corriera en el mismo proceso que el caso de uso y lo llamara directo, no haría falta HTTP entre ellos (la variante de [T-N1.6.3](#t-n1-6-3)<!-- etapa 6 -->). Y una API que llama operaciones por nombre (`POST /ejecutar`) usa HTTP sin ser REST en el sentido de esta guía.
  *Pista:* el «Qué no es» de la primera pregunta de la [parte 2](#t-n3-1-1) y la última pregunta, la del estilo REST.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `POST /api/crearTramo` y `POST /api/buscarTramo` | `POST /api/tramos` y `GET /api/tramos/{id}`: el recurso en la dirección, la acción en el verbo |
| La consulta responde 200 con `{"error":"no existe"}` | La consulta responde 404 |
| El alta responde 200 y el cliente no sabe dónde quedó el tramo | El alta responde 201 con `Location` |

**Antipatrones.** Verbos en la dirección; un 200 para todo con el resultado escrito en el cuerpo; usar `GET` para algo que cambia datos; diseñar las direcciones a partir de las tablas en lugar de lo que el cliente necesita.

**Puntos clave.**
- HTTP es el idioma común: dirección, verbo, encabezados, cuerpo y código.
- La dirección nombra el recurso; el verbo dice qué hacer.
- `GET` es seguro; `PUT` y `DELETE` son idempotentes; `POST` no es ninguna de las dos cosas.
- El código de estado es lo que el cliente usa para decidir.

#### 7. Anexo

Plantilla comentada de una fila de la tabla de operaciones de un recurso, la que el practicante arma antes de escribir el controlador:

| Campo | Pregunta que lo completa |
| --- | --- |
| Operación | ¿Qué quiere hacer el usuario, con las palabras de la historia? |
| Verbo | ¿Lee (`GET`), crea (`POST`), reemplaza (`PUT`) o borra (`DELETE`)? |
| Dirección | ¿Qué recurso nombra, sin verbos? |
| Cuerpo de entrada | ¿Qué datos decide quien llama? ([T-N3.1.5](#t-n3-1-5)) |
| Respuestas | ¿Qué código sale cuando va bien, y cuál por cada forma de fallar? ([T-N3.1.3](#t-n3-1-3)) |
| Historia | ¿Qué criterio de aceptación la pide? |

**Lista de verificación.**
- [ ] Ninguna dirección lleva un verbo.
- [ ] Toda operación que sólo lee usa `GET`.
- [ ] Cada operación tiene al menos una respuesta de éxito y una de falla, con su código.
- [ ] Cada fila nombra la historia que la pide.

**Fuentes.** IETF, *RFC 9110, HTTP Semantics* (2022), §3.1, §9.2.1, §9.2.2, §9.3.1, §9.3.3 y §15.3.2, https://www.rfc-editor.org/rfc/rfc9110.html, consultada el 2026-12-09. Fielding, R. T. (2000), *Architectural Styles and the Design of Network-based Software Architectures*, cap. 5, https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm, consultada el 2026-12-09. EJ-N3.3, `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/SALIDA.md`, revisión `b2428a1`.

<a id="t-n3-1-2"></a>
### T-N3.1.2 Endpoint con controladores

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.3 (AC, construido); EJ-N3.2 (E\*: código existente, salida capturada); EJ-N3.1 (Ext pendiente: todavía no está publicado en su fuente; ver la parte 4); EJ-N1.20 (AC, construido; de [U-N1.10](#u-n1-10)<!-- etapa 6 -->: ver la parte 4)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir la puerta HTTP del alta y la consulta del tramo como un controlador de ASP.NET Core que traduce, llama al caso de uso y responde, y a reconocer lo que no le toca hacer.

**Qué se necesita.** El caso de uso del alta ([U-N1.5](#u-n1-5)<!-- etapa 6 -->), la inyección por constructor ([U-N1.3](#u-n1-3)<!-- etapa 6 -->), las dos mitades de `Program.cs` ([U-N1.10](#u-n1-10)<!-- etapa 6 -->) y el vocabulario de [T-N3.1.1](#t-n3-1-1).

El caso de uso ya sabe dar de alta un tramo: valida, guarda y confirma. Lo que falta es que alguien de afuera pueda pedírselo. Un controlador es la clase que recibe ese pedido. Su trabajo es corto y siempre el mismo: pasar el pedido a las palabras del caso de uso, llamarlo y pasar el resultado a las palabras de HTTP. Si el controlador empieza a decidir reglas, la regla queda atada a HTTP y el panel o la prueba unitaria ya no la ven. Esta guía usa controladores por criterio propio; Microsoft recomienda otra forma para proyectos nuevos, y [T-N3.1.4](#t-n3-1-4) dice cuál y por qué no se eligió aquí.

#### 2. Definición

**¿Cómo usa otro programa un caso de uso sin pasar por la pantalla?**

**Respuesta: llamando a un endpoint, una dirección con un verbo que la API atiende; en esta guía, una acción de un controlador.**

Resuelve que el caso de uso tenga una entrada que no es la pantalla. **Qué no es:** el caso de uso. `AltaDeTramoHandler` vive en Application y no sabe que existe HTTP; el endpoint vive en la WebAPI y no sabe ninguna regla del tramo. Tampoco es la página del panel, que es otra entrada al mismo caso de uso (N4). Y no es HTTP: el protocolo de [T-N3.1.1](#t-n3-1-1) es el idioma en que se habla; el endpoint es una puerta concreta en ese idioma, una dirección con su verbo y la acción que la atiende. Es el adaptador de entrada de Clean: traduce de afuera hacia adentro (tabla de [T-N1.9.3](#t-n1-9-3)<!-- etapa 6 -->).

**¿Qué clase agrupa los endpoints de un recurso y cómo los encuentra la aplicación?**

**Respuesta: el controlador, una clase que deriva de `ControllerBase`; `AddControllers()` la registra y `MapControllers()` conecta sus acciones con sus direcciones.**

«*Controllers* in a web API are classes that derive from ControllerBase. Controllers are activated and disposed on a per request basis» ([Microsoft Learn, *Create web APIs with ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/web-api/?view=aspnetcore-10.0)): el contenedor crea uno nuevo por pedido y le pasa lo que pide su constructor. Cada método público con `[HttpPost]` o `[HttpGet]` es una **acción**. `[ApiController]` suma comportamientos propios de una API; el que más importa aquí es la respuesta 400 automática cuando el pedido no cumple el contrato de entrada ([T-N3.1.3](#t-n3-1-3)). **Qué no es:** un controlador de MVC que devuelve páginas: «`Controller` derives from ControllerBase and adds support for views, so it's for handling web pages, not web API requests» (misma página). Y no es una decisión de capas: «Ninguno de los dos modelos dice nada sobre capas, dirección de dependencias ni modelo de dominio» (*Minimal APIs y controllers*, de Lab-Documentos, en adelante `TMIN`<!-- etapa 6: TMIN:L40 -->).

Si conocés Spring, el papel es el de una clase con `@RestController`: en Spring MVC, «`@Controller` and `@RestController` components use annotations to express request mappings, request input, exception handling, and more» ([Spring Framework 7.1.0, *Annotated Controllers*](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller.html)). Los atributos `[HttpPost]` y `[Route]` cumplen la función de sus anotaciones de mapeo.

**¿Quién confirma el alta en la base: el que recibe el pedido o el que aplica las reglas?**

**Respuesta: el caso de uso, con `IUnidadDeTrabajo`, una sola vez y después de todas sus reglas; el controlador no conoce la base.**

Resuelve que el alta quede entera o no quede, la llame quien la llame. **Qué no es:** un paso del controlador. Si el controlador llamara a `SaveChanges`, la prueba sin base de [U-N1.5](#u-n1-5)<!-- etapa 6 --> ya no probaría lo que pasa de verdad, y el panel tendría que repetir esa línea.

```mermaid
flowchart LR
  CL["Cliente<br/>(panel, prueba, otro programa)"] -->|"POST /api/tramos + JSON"| CT["TramosController<br/>(WebAPI)"]
  CT -->|"AltaDeTramoCommand"| UC["AltaDeTramoHandler<br/>(Application)"]
  UC -->|"reglas"| DO["Tramo, CodigoDeTramo<br/>(Domain)"]
  UC -->|"guardar y confirmar"| IN["Repositorio y unidad de trabajo<br/>(Infrastructure)"]
  UC -->|"Id o DomainException"| CT
  CT -->|"201, 400 o 422"| CL
```

El artefacto que deja este tema, una acción que llama al caso de uso, nombra la pregunta siguiente: cuando el caso de uso dice que no, ¿qué le contesta la API a quien llamó? ([T-N3.1.3](#t-n3-1-3)).

Términos de apoyo: endpoint, controlador, acción, adaptador de entrada.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | `TramosController`: el alta (`POST /api/tramos`) y la consulta (`GET /api/tramos/{id}`) del tramo | C3: en I1, un controlador sobre la entidad de ejemplo; en I2, sobre el tramo. C4: la superficie llega como palabra del catálogo |
| E2 | El bacheo lleva su propio controlador con la misma forma; en los ejemplos de este capítulo todavía no tiene endpoint | Ninguno |
| E3, E6 | No aplica: QGIS escribe contra la base sin pasar por la API (E3), y E6 no tiene API en esta guía | — |
| E4 | `Program.cs` no nombra el motor ni la cadena de conexión: en otra computadora sólo cambia la variable `ConnectionStrings__Tramos` | Se trata en [U-N3.5](#u-n3-5) |
| E5 | La app de la cuadrilla manda el hallazgo a un endpoint de esta API (U-N13.8, A CONSTRUIR, guía 7) | C2: cliente MAUI |
| E7 | La tarea «exponer el alta» de la historia HC-2 es exactamente una acción y su prueba | C1: ver abajo |

En C1: con B, el practicante parte de la historia HC-2, escribe la tarea «exponer el alta» y lee primero un controlador existente (EJ-N3.2) antes de escribir el del tramo; con C, el endpoint se genera desde la especificación y su contrato ([U-N8.3](#u-n8-3)<!-- etapa 6 -->, guía 5) y se verifica contra ella. El controlador que resulta es el mismo.

#### 4. Ejemplos concretos

**EJ-N3.3 (AC, construido).** Demuestra que un controlador expone el alta y la consulta del tramo sin ninguna regla: traduce el pedido al Command, llama al caso de uso y traduce el resultado a un código; y que sin `app.MapControllers()` todo compila y nada responde. Precondiciones: el SDK de `global.json` (10.0.403), o Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; un PostgreSQL para las pruebas con base (la corrida usó `postgis/postgis:18-3.7`); la variable `ConnectionStrings__TramosPruebas` para las pruebas. Es la solución completa de este paso de la cadena: el esqueleto con su panel, el tramo, el bacheo, el alta, las dos migraciones (`Inicial` y `Bacheos`) y, como novedad, la API. De dónde sale cada parte: la carpeta une EJ-N2.14 (el bacheo y su relación con el tramo) con lo que sumó la segunda parte de EJ-N2.7 (`AddInfrastructure` con el proveedor de PostgreSQL, la restricción de catálogo de la superficie, `Ruta.cs` y `TramoConfiguration.cs` como quedaron ahí, y la migración `Inicial`, sin cambios). Como `Inicial` no tiene la tabla del bacheo, este paso suma una segunda migración, `Bacheos`, generada con la imagen del SDK y sin base (la cadena de conexión tiene que estar puesta, aunque nadie la abre):

```bash
dotnet ef migrations add Bacheos --project src/EJ-N3.3.Tramos.Infrastructure \
  --startup-project src/EJ-N3.3.Tramos.WebAPI --output-dir Persistence/Migrations
```

Los datos (zonas 1 y 2, rutas `RN9999`, `RN9998` y `RH0001`, el tramo `RN99990040`) son los del conjunto de ejemplo del caso: ILUSTRATIVO. Resultado esperado: compila con 0 avisos y 0 errores; las 15 pruebas de la API, en verde, con 201, 200, 400, 404, 405 y 422 según el pedido. Dónde: `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/` y su `SALIDA.md` (revisión `b2428a1`; SDK 10.0.403, 2026-12-09).

Los tres archivos que se escriben a mano en este paso. El contrato de entrada, en el proyecto `Contracts` (lo que decide cada atributo se explica en [T-N3.1.3](#t-n3-1-3)):

```csharp
// src/EJ-N3.3.Tramos.Contracts/AltaDeTramoRequest.cs
using System.ComponentModel.DataAnnotations;

namespace Tramos.Contracts;

/// <summary>
/// Lo que manda quien pide el alta de un tramo (el cuerpo JSON del POST). Es el contrato de entrada, separado
/// de la entidad: Tramo no se puede armar desde afuera (su constructor es privado) y no todo lo que tiene lo
/// decide quien llama (el Id lo pone el sistema).
/// Los atributos controlan la forma del pedido, no las reglas del tramo: si falta una progresiva o la superficie
/// no es una palabra del catálogo, la API responde 400 sin llegar al caso de uso. El código no lleva [Required]:
/// el diccionario de datos lo hace obligatorio en el alta, y eso lo decide el caso de uso (422), como su formato,
/// que su ruta exista, el rango y los decimales de las progresivas o que la de destino sea mayor que la de origen.
/// </summary>
public record AltaDeTramoRequest(
    string? Codigo,
    [Required, AllowedValues("Pavimentada", "NoPavimentada")] string? Superficie,
    [Required] decimal? ProgresivaOrigenKm,
    [Required] decimal? ProgresivaDestinoKm);
```

El controlador, en la WebAPI:

```csharp
// src/EJ-N3.3.Tramos.WebAPI/Controllers/TramosController.cs
using Microsoft.AspNetCore.Mvc;
using Tramos.Application.AltaDeTramo;
using Tramos.Contracts;
using Tramos.Domain;

namespace Tramos.WebAPI.Controllers;

/// <summary>
/// La puerta de entrada HTTP del tramo. No decide ninguna regla ni confirma nada: traduce el pedido al Command,
/// llama al caso de uso (que valida y confirma) y traduce el resultado a un código HTTP.
/// </summary>
[ApiController]                 // valida el cuerpo antes de entrar a la acción: si no cumple, 400 automático
[Route("api/tramos")]
public class TramosController : ControllerBase
{
    private readonly AltaDeTramoHandler _alta;
    private readonly ITramoRepository _repositorio;

    // El contenedor arma el controlador en cada pedido y le pasa lo que pide su constructor.
    public TramosController(AltaDeTramoHandler alta, ITramoRepository repositorio)
    {
        _alta = alta;
        _repositorio = repositorio;
    }

    /// <summary>POST /api/tramos: el alta. 201 con la ubicación del tramo nuevo; 400 si el pedido está mal
    /// formado; 422 si una regla del tramo o del alta lo rechaza.</summary>
    [HttpPost]
    public async Task<IActionResult> Alta(AltaDeTramoRequest request, CancellationToken ct)
    {
        // Traducir el contrato al Command. Los ! son seguros: [ApiController] ya rechazó el pedido si faltaba la
        // superficie o una progresiva. El código puede faltar: el caso de uso lo exige y responde 422.
        var command = new AltaDeTramoCommand(
            request.Codigo ?? "",
            Enum.Parse<Superficie>(request.Superficie!),
            request.ProgresivaOrigenKm!.Value,
            request.ProgresivaDestinoKm!.Value);

        Guid id;
        try
        {
            id = await _alta.Handle(command, ct);   // el caso de uso valida, guarda y confirma
        }
        catch (DomainException ex)
        {
            // Una regla rechazó el pedido: no es un error del servidor, y quien llama tiene que saber por qué.
            return Problem(
                title: "El tramo no cumple una regla del alta.",
                detail: ex.Message,
                statusCode: StatusCodes.Status422UnprocessableEntity);
        }

        return CreatedAtAction(nameof(ObtenerPorId), new { id }, null);
    }

    /// <summary>GET /api/tramos/{id}: la consulta. 200 con el tramo; 404 si no existe.</summary>
    [HttpGet("{id:guid}")]
    public async Task<IActionResult> ObtenerPorId(Guid id, CancellationToken ct)
    {
        var tramo = await _repositorio.GetByIdAsync(id, ct);

        // Devuelve la entidad tal cual: es el atajo que T-N3.1.5 revisa con EJ-N3.16 (DTO y su mapeo).
        return tramo is null ? NotFound() : Ok(tramo);
    }
}
```

El arranque, con las dos mitades de [U-N1.10](#u-n1-10)<!-- etapa 6 -->:

```csharp
// src/EJ-N3.3.Tramos.WebAPI/Program.cs
using Tramos.Application.AltaDeTramo;
using Tramos.Infrastructure;

// Primera mitad: registrar en el contenedor lo que la aplicación usa.
var builder = WebApplication.CreateBuilder(args);

// La base: la cadena de conexión «Tramos» sale de la configuración (en desarrollo, de la variable de entorno
// ConnectionStrings__Tramos; nunca del repositorio). Program.cs no nombra el motor: lo elige AddInfrastructure.
builder.Services.AddInfrastructure(builder.Configuration.GetConnectionString("Tramos"));

builder.Services.AddControllers();                 // los controladores, con su validación
builder.Services.AddProblemDetails();              // los errores, en formato ProblemDetails
builder.Services.AddScoped<AltaDeTramoHandler>();  // el caso de uso del alta, tal cual

// Segunda mitad: armar el pipeline que recorre cada pedido.
var app = builder.Build();

app.UseExceptionHandler();   // una excepción que nadie capturó sale como 500, en ProblemDetails y sin detalles internos
app.UseStatusCodePages();    // un 404 o un 405 sin cuerpo también sale en ProblemDetails

// Las capas que la WebAPI alcanza por sus referencias. Domain no está referenciado
// directamente: llega a través de Application, porque las referencias son transitivas.
app.MapGet("/capas", () => new[]
{
    Tramos.Domain.Capa.Nombre,
    Tramos.Application.Capa.Nombre,
    Tramos.Infrastructure.Capa.Nombre,
    Tramos.Contracts.Capa.Nombre,
});

app.MapControllers();        // sin esta línea, ningún controlador recibe pedidos

app.Run();
```

Cómo se lee el controlador, en orden: `[Route("api/tramos")]` fija el recurso; `[HttpPost]` y `[HttpGet("{id:guid}")]`, los verbos (`{id:guid}` sólo acepta un identificador con forma de GUID, el identificador único que el sistema le asigna a cada tramo, según el diccionario; qué responde con otro texto en esa posición no se midió). La acción `Alta` hace tres cosas y nada más: arma el Command, llama a `Handle` y elige la respuesta. `CreatedAtAction` arma el 201 con `Location` apuntando a `ObtenerPorId`. El controlador recibe `AltaDeTramoHandler` por su constructor, y el handler, a su vez, el repositorio, la consulta de rutas y la unidad de trabajo, que es la que confirma ([U-N1.3](#u-n1-3)<!-- etapa 6 -->). La consulta lee con el repositorio y devuelve la entidad: es un atajo a propósito, que [T-N3.1.5](#t-n3-1-5) corrige.

Las órdenes. Primero los dos contenedores, desde la raíz del repositorio (`SALIDA.md`, «Qué se corrió»); las que siguen al primer bloque se escriben adentro del segundo (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n3-3-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n3-3-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# al terminar
docker stop ej-n3-3-pg
```

Adentro del SDK, desde la carpeta del ejemplo:

```bash
dotnet build EJ-N3.3-Endpoints-Tramo.slnx
dotnet test EJ-N3.3-Endpoints-Tramo.slnx --filter "Category!=Base"     # sin base: 72 pruebas
export ConnectionStrings__TramosPruebas="Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias"
dotnet test tests/EJ-N3.3.Tramos.WebAPI.Tests/EJ-N3.3.Tramos.WebAPI.Tests.csproj \
  --filter "Category=Base" --logger "console;verbosity=detailed"      # la API, con cada pedido y su respuesta
```

La clave `guias` es la del contenedor de prueba: ILUSTRATIVO, y nunca va en el repositorio de un proyecto real ([U-N3.5](#u-n3-5)). Las pruebas de la API levantan el programa dentro del proceso, con `WebApplicationFactory` (paquete `Microsoft.AspNetCore.Mvc.Testing` 10.0.11), y cada una imprime el pedido y la respuesta: la herramienta se enseña en [U-N5.3](#u-n5-3)<!-- etapa 6 --> (guía 2). Resultado medido: `dotnet build` con 0 avisos y 0 errores; sin base, 72 pruebas en verde; la API, 15 de 15 (paso 6 de `SALIDA.md`). El primer pedido y su consulta:

```text
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 201 Created
< Location: http://localhost/api/tramos/339a4822-24d6-4f86-b615-bbc4c239e758

> GET /api/tramos/339a4822-24d6-4f86-b615-bbc4c239e758
< 200 OK
< Content-Type: application/json; charset=utf-8
< {"id":"339a4822-24d6-4f86-b615-bbc4c239e758","codigo":{"valor":"RN99990040","ruta":"RN9999"},"superficie":1,"progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500,"longitudKm":11.500,"estaIncompleto":false}
```

**Fuera de las pruebas, con `curl`.** La API también se levanta sola y se llama desde la consola, como lo haría otro programa. Dentro del contenedor del SDK, con la solución compilada y la base de la aplicación migrada (`dotnet ef database update --project src/EJ-N3.3.Tramos.Infrastructure --startup-project src/EJ-N3.3.Tramos.WebAPI --no-build`, paso 5 de `SALIDA.md`):

```bash
( cd src/EJ-N3.3.Tramos.WebAPI/bin/Debug/net10.0 && dotnet Tramos.WebAPI.dll --urls http://127.0.0.1:5080 > /tmp/api.log 2>&1 ) &
curl -s -i -X POST http://127.0.0.1:5080/api/tramos -H 'Content-Type: application/json' \
  -d '{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}'
```

La primera línea levanta la API en segundo plano y deja su registro en `/tmp/api.log`; `-i` hace que `curl` muestre el código y los encabezados además del cuerpo. Anotá el código de cada pedido. La base de la aplicación nace vacía y el alta pide que la ruta exista, así que antes del pedido se cargan una zona y una ruta, con `psql` desde el contenedor de la base (en la consola del host; los datos son los que siembran las pruebas, ILUSTRATIVOS):

```bash
docker exec ej-n3-3-pg psql -U postgres -d tramos -c "INSERT INTO \"Zonas\" (\"Id\", \"Nombre\") VALUES (1, 'Zona Norte'); INSERT INTO \"Rutas\" (\"Codigo\", \"Nombre\", \"ZonaId\") VALUES ('RN9999', 'Ruta de ejemplo', 1);"
```

Lo que respondió el alta, y la consulta de la dirección que devolvió en `Location` (`curl -s -i` con esa dirección; paso 11 de `SALIDA.md`, sin la línea `Date:`):

```text
HTTP/1.1 201 Created
Content-Length: 0
Server: Kestrel
Location: http://127.0.0.1:5080/api/tramos/b66c6cb6-0380-4d93-95b7-fad8b2f6fde8

HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
Server: Kestrel
Transfer-Encoding: chunked

{"id":"b66c6cb6-0380-4d93-95b7-fad8b2f6fde8","codigo":{"valor":"RN99990040","ruta":"RN9999"},"superficie":1,"progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500,"longitudKm":11.500,"estaIncompleto":false}
```

El 201 no trae cuerpo: lo que se creó se lee en la dirección de `Location`. El registro de la API muestra el `INSERT` en `Tramos`. Sin la zona y la ruta cargadas, el alta no se guarda: el caso de uso responde 422 porque la ruta no existe (lo mide EJ-N1.20, paso 6, más abajo).

**La falla provocada: `Program.cs` sin `app.MapControllers()`.** Se borra esa línea y se corren las pruebas de la API. El programa compila sin avisos y arranca, pero ningún controlador recibe pedidos: 14 de las 15 pruebas quedan en rojo, cada pedido a `/api/tramos` da 404, y pasa sólo la que esperaba un 404 (el Id inexistente). La salida dice `Expected: Created` y `But was: NotFound`, y la orden sale con código 1 (`SALIDA.md`, paso 7). El compilador no lo detecta: lo detectan las pruebas.

⚠ **Trampa:** un 404 en todos los pedidos no quiere decir que el tramo no exista; primero mirá si la aplicación mapeó los controladores. La prueba que espera un 404 pasa igual con la línea borrada, así que una sola prueba de «no encontrado» no alcanza para saber que la API está viva.

**EJ-N3.2 (E\*: código existente, salida capturada).** Demuestra una API con controladores, existente y pública, que publica el ABM completo de localidades (alta, consulta, modificación y baja) y no tiene autenticación: es el contraste de la API del tramo, que la guía protege después ([U-N3.3](#u-n3-3)). Precondiciones: Docker y conexión para el restore; el código del repositorio público `hdcm-dev/Lab-E2E.WebBlazor`, carpeta `src/MovilidadUrbana.ApiWeb/`, con sus propias versiones de paquetes (EF Core Sqlite 10.0.11, `Microsoft.AspNetCore.OpenApi` 10.0.11 y `Scalar.AspNetCore` 2.17.3). Resultado esperado: 200, 201 con `Location`, 400, 404, 200 en `PUT`, 204 en `DELETE` y 404 al borrar otra vez; ninguna coincidencia de `Authentication`, `Authorization` ni `Authorize` en `Program.cs` ni en los controladores. Dónde: el código, `src/MovilidadUrbana.ApiWeb/` en la revisión `1f02f40` del repositorio de origen (`LocalidadesController.cs:L11-L77`; `Program.cs:L22` y `L45`, `AddControllers()` y `MapControllers()`); la salida, `Ejemplos/01-Clean/EJ-N3.2-Localidades-Sin-Identidad/SALIDA.md`, revisión `264647b` del repo de guías (SDK 10.0.403, 2026-12-09; la carpeta no copia el código: lo monta en sólo lectura). Qué mirar al leerlo: `LocalidadesController` recibe `LocalidadRequest`, llama a un servicio y responde con `LocalidadDto`; las reglas están en el servicio y en el dominio, no en el controlador. Para leer, no para copiar: en la modificación el controlador consulta él mismo el repositorio para saber si la localidad existe (`L60`), una decisión que en el tramo es del caso de uso. Y la regla de negocio rota (la localidad repetida) responde 400, no 422: es la diferencia que discute [T-N3.1.3](#t-n3-1-3).

**EJ-N3.1 (Ext pendiente; ruta y revisión: A CONSTRUIR, al publicarse).** Un controlador con el ABM de productos y sus capturas con `curl`, todavía sin publicar en el repositorio público del laboratorio: el lector no lo puede abrir, y queda SIN VERIFICAR hasta que se publique. Este tema no depende de él: la forma del ABM la muestra EJ-N3.2, y la respuesta 403, [U-N3.4](#u-n3-4).

**EJ-N1.20 (AC, construido; de [U-N1.10](#u-n1-10)<!-- etapa 6 -->).** Demuestra qué hace cada línea del `Program.cs` de la API del tramo, en qué mitad va ([T-N1.10.2](#t-n1-10-2)<!-- etapa 6 -->) y si su lugar importa; y que nada de eso es una opinión: cada línea que el comentario discute se borró o se movió, y se corrió. Se lee al cerrar el capítulo, después de [T-N3.1.5](#t-n3-1-5), porque es la carpeta completa de EJ-N3.16, el último paso de la cadena del tramo, todavía sin identidad ([U-N3.3](#u-n3-3)): su `Program.cs` ya registra la consulta por Id. Lo único nuevo son los comentarios. Sin ellos, el archivo es el de EJ-N3.16 línea por línea, y por eso lo que se aprende acá vale para EJ-N3.16. Precondiciones: las de EJ-N3.3. Resultado esperado: compila con 0 avisos y 0 errores; los mismos números que EJ-N3.16, 74 pruebas en verde sin base y 112 con base; y cada cambio provocado da lo que dice su comentario. Dónde: `Ejemplos/01-Clean/EJ-N1.20-Program-Comentado/` y su `SALIDA.md` (SDK 10.0.403 y `postgis/postgis:18-3.7`, 2026-12-09).

Antes de leer los comentarios, escribí vos el `Program.cs` que pide [U-N1.10](#u-n1-10)<!-- etapa 6 -->: partí del de EJ-N3.3 que está más arriba, sumale la línea de la consulta por Id de [T-N3.1.5](#t-n3-1-5) y anotá al lado de cada línea en qué mitad va y qué pasa si se borra o se mueve. Lo comprobás sin adivinar: el código, con el `diff` de más abajo, poniendo tu archivo en lugar del segundo (sin salida, si es igual); tus respuestas, con la tabla de lo que se provocó. Después compará con el archivo comentado, que está entero en `Ejemplos/01-Clean/EJ-N1.20-Program-Comentado/src/EJ-N1.20.Tramos.WebAPI/Program.cs`, en el repositorio de guías. Es el `Program.cs` de EJ-N3.16 con un comentario por línea, en tres partes: los `using`, con lo que trae cada capa; los registros en `builder.Services`, todos antes de `builder.Build()`; y la tubería de `app`, en su orden. Qué hace cada línea, y por qué en esa mitad, es de [T-N1.10.2](#t-n1-10-2)<!-- etapa 6 -->.

El comentario de `AddControllers()` separa dos cosas: los controladores son las clases que derivan de `ControllerBase` (parte 2), y el 400 automático lo pone el atributo: «The `[ApiController]` attribute makes model validation errors automatically trigger an HTTP 400 response» (el atributo `[ApiController]` hace que los errores de validación del modelo disparen solos una respuesta 400; Microsoft Learn, *Create web APIs with ASP.NET Core*).

Las órdenes, desde la raíz del repositorio. Primero los dos contenedores: la base, con los datos en memoria, y el SDK, que la ve en `localhost:5432` (las órdenes que siguen se escriben adentro del segundo):

```bash
docker run -d --rm --name ej-n1-20-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

docker run --rm -it --network container:ej-n1-20-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N1.20-Program-Comentado \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Adentro, compilar, comprobar que los comentarios no cambiaron el código, correr las pruebas, migrar la base de la aplicación y levantar la API (pasos 1 a 6 de `SALIDA.md`):

```bash
dotnet tool restore
dotnet build EJ-N1.20-Program-Comentado.slnx
diff <(sed -e 's@[[:space:]]*//.*$@@' -e '/^[[:space:]]*$/d' ../EJ-N3.16-DTO-Y-Mapeo/src/EJ-N3.16.Tramos.WebAPI/Program.cs) \
     <(sed -e 's@[[:space:]]*//.*$@@' -e '/^[[:space:]]*$/d' src/EJ-N1.20.Tramos.WebAPI/Program.cs)   # sin salida: iguales
dotnet test EJ-N1.20-Program-Comentado.slnx --no-build --filter "Category!=Base"   # sin base: 74
dotnet test EJ-N1.20-Program-Comentado.slnx --no-build                              # con base: 112
dotnet ef database update --project src/EJ-N1.20.Tramos.Infrastructure \
  --startup-project src/EJ-N1.20.Tramos.WebAPI --no-build
( cd src/EJ-N1.20.Tramos.WebAPI/bin/Debug/net10.0 && dotnet Tramos.WebAPI.dll --environment Development --urls http://localhost:5071 > /tmp/api.log 2>&1 ) &
# antes del primer curl, esperá a que /tmp/api.log diga «Now listening on» (en la corrida, 1 s)
curl -s -i http://localhost:5071/capas
curl -s -i -X POST http://localhost:5071/api/tramos -H 'Content-Type: application/json' \
  -d '{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}'
curl -s -i http://localhost:5071/api/tramos/00000000-0000-0000-0000-000000000000
curl -s -i -X DELETE http://localhost:5071/api/tramos/00000000-0000-0000-0000-000000000000
curl -s -i http://localhost:5071/no-existe
kill %1; cat /tmp/api.log                                                           # detener la API y leer su registro
```

El `diff` usa `sed` para quitar de cada archivo lo que sigue a `//` y las líneas vacías, y `<(…)` le pasa cada resultado como si fuera un archivo: sin salida y con código 0, quiere decir que lo que queda es igual. La API se levanta desde su salida compilada, y no con `dotnet run`, para poder detenerla entre un caso y otro; `5071` es el puerto del perfil `http` de su `launchSettings.json`. Si pegás el bloque entero, el primer `curl` puede salir antes de que la API escuche y no dice nada: por eso la espera. `GET /capas` responde 200 con `["Domain","Application","Infrastructure","Contracts"]`. El alta a mano contra esa base responde 422, «La ruta RN9999 no existe.», porque la base de la aplicación está migrada y vacía: el 201 lo muestran las pruebas, que siembran su propia base (paso 4). El Id vacío da 404; el `DELETE`, 405 con `Allow: GET`, y `/no-existe`, 404: los tres con `application/problem+json`.

En los registros hay líneas que no son del ejemplo. `warn: … Overriding HTTP_PORTS '8080'` sale porque el contenedor del SDK trae el puerto 8080 configurado y la orden pasa `--urls`. El `fail: … An error occurred using the connection to database 'tramos'` de `dotnet ef database update` es la herramienta, que prueba la base antes de crearla. Y `dotnet tool restore` avisa «A newer version of tool 'dotnet-ef' is available (version '11.0.1')»: no se actualiza, porque el ejemplo fija `dotnet-ef` 10.0.12 en `.config/dotnet-tools.json`, como todas las versiones de la guía.

**Lo que se provocó.** Cada caso cambia una sola cosa (una línea, con `sed`, o la variable de la cadena), levanta la API y hace los pedidos; los pasos 8, 12 y 13 corren además las 23 pruebas de la API. Después se repone el archivo. Ordenados por el momento en que el error se ve:

| Paso | Cambio | Compila | Arranca | Qué pasa |
| --- | --- | --- | --- | --- |
| 9 | `AddScoped<AltaDeTramoHandler>()` después de `builder.Build()` | sí | no | «The service collection cannot be modified because it is read-only», en la línea movida |
| 10 | sin `AddProblemDetails()` | sí | no | el error sale de `app.Run()`: `UseExceptionHandler()` no tiene con qué responder |
| 8 | sin `AddScoped<AltaDeTramoHandler>()` | sí | sí | toda acción de `TramosController` responde 500, la consulta también; un verbo que no existe sigue en 405; 20 de 23 pruebas en rojo |
| 7 | sin la variable `ConnectionStrings__Tramos` | sí | sí | `/capas` 200; el alta, 500, y el registro dice «Falta la cadena de conexión «Tramos»» |
| 12 | sin `MapControllers()` | sí | sí | `/capas` 200; todo `/api/tramos`, 404; 20 de 23 en rojo |
| 11 | sin `UseStatusCodePages()` | sí | sí | el 404 de una dirección que no existe y el 405 salen sin cuerpo; el 404 de un tramo que no existe no cambia |
| 13 | `MapControllers()` justo después de `builder.Build()` | sí | sí | nada: 23 de 23 en verde, y los errores salen igual |

Ninguna falla la ve el compilador. Dos las ve el arranque, y las otras cuatro, recién un pedido o una prueba. El paso 13 no es una falla: es el orden que no importa.

Para reproducir el paso 8, guardá antes una copia del archivo (`cp src/EJ-N1.20.Tramos.WebAPI/Program.cs /tmp/Program.cs`). Después:

```bash
sed -i '/^builder.Services.AddScoped<AltaDeTramoHandler>();/d' src/EJ-N1.20.Tramos.WebAPI/Program.cs
diff /tmp/Program.cs src/EJ-N1.20.Tramos.WebAPI/Program.cs          # muestra la línea borrada
dotnet build src/EJ-N1.20.Tramos.WebAPI
( cd src/EJ-N1.20.Tramos.WebAPI/bin/Debug/net10.0 && dotnet Tramos.WebAPI.dll --environment Development --urls http://localhost:5071 > /tmp/api.log 2>&1 ) &
# esperá a que /tmp/api.log diga «Now listening on»
curl -s -i -X POST http://localhost:5071/api/tramos -H 'Content-Type: application/json' \
  -d '{"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}'
kill %1; cat /tmp/api.log
dotnet test tests/EJ-N1.20.Tramos.WebAPI.Tests
cp /tmp/Program.cs src/EJ-N1.20.Tramos.WebAPI/Program.cs          # repone la línea
```

Los otros casos son la misma secuencia con otro `sed`, salvo el 7, que en lugar del `sed` quita la variable de la cadena del entorno antes de levantar la API (`unset ConnectionStrings__Tramos`; `printenv ConnectionStrings__Tramos` sale con código 1 si ya no está); cada uno está en su paso de `SALIDA.md`. El 500 no muestra detalles; el detalle queda en el registro de la API (paso 8):

```text
HTTP/1.1 500 Internal Server Error
Content-Type: application/problem+json; charset=utf-8
Server: Kestrel
Cache-Control: no-cache,no-store
Expires: -1
Pragma: no-cache
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.6.1","title":"An error occurred while processing your request.","status":500,"traceId":"00-5a732374839b7d1eb966b9f056db1f3c-cfe5e1cf3f4be567-00"}

info: Microsoft.Hosting.Lifetime[0]
      Application started. Press Ctrl+C to shut down.
info: Microsoft.Hosting.Lifetime[0]
      Hosting environment: Development
fail: Microsoft.AspNetCore.Diagnostics.ExceptionHandlerMiddleware[1]
      An unhandled exception has occurred while executing the request.
      System.InvalidOperationException: Unable to resolve service for type 'Tramos.Application.AltaDeTramo.AltaDeTramoHandler' while attempting to activate 'Tramos.WebAPI.Controllers.TramosController'.

Failed!  - Failed:    20, Passed:     3, Skipped:     0, Total:    23, Duration: 2 s - Tramos.WebAPI.Tests.dll (net10.0)
```

Pasan sólo las dos pruebas sin base y la del 405. Hasta el pedido al que le falta un dato, que con la API sana da 400 sin llegar a la acción, da 500 (`Falta_un_dato_400_sin_llegar_a_la_accion`, `Expected: BadRequest`, `But was: InternalServerError`): el contenedor no pudo armar `TramosController`, que pide el alta, la consulta por Id y la consulta de tramos en su constructor, y sin controlador no hay acción ni revisión del pedido. Lo que no llega al controlador sigue respondiendo: `/capas`, y el `DELETE`, que no tiene acción y da 405.

**Por qué arranca, si en EJ-N1.22 no arrancaba.** En [T-N1.10.7](#t-n1-10-7)<!-- etapa 6 -->, EJ-N1.22 no arranca en Development cuando falta un servicio: la revisión del arranque recorre los servicios registrados. Acá también corre en Development, y arranca. Es el mismo caso que la página con `[Inject]` de EJ-N1.7 en esa sección, ahora con un controlador. Microsoft lo dice para los controladores: «By default, ASP.NET Core doesn't register controllers as services in the DI container» (por defecto, ASP.NET Core no registra los controladores como servicios en el contenedor). El controlador se crea pedido por pedido (la cita de la parte 2) y recién entonces se le busca lo que pide su constructor, así que el arranque no tiene nada que revisar.

**Por qué el lugar de `MapControllers()` no importa.** Microsoft lo explica: «Apps typically don't need to call `UseRouting` or `UseEndpoints`. WebApplicationBuilder configures a middleware pipeline that wraps middleware added in `Program.cs` with `UseRouting` and `UseEndpoints`» (las aplicaciones no suelen llamar a `UseRouting` ni a `UseEndpoints`: `WebApplicationBuilder` envuelve los middleware de `Program.cs` entre esos dos) ([Microsoft Learn, *Routing in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/routing?view=aspnetcore-10.0)). Los endpoints se ejecutan al final del recorrido, escriba donde se escriba el `Map…`: eso midió el paso 13. El orden entre los `Use…`, en cambio, sí cuenta: con la identidad, invertir `UseAuthentication()` y `UseAuthorization()` cambia la respuesta (EJ-N1.22, en [T-N1.10.2](#t-n1-10-2)<!-- etapa 6 -->).

⚠ **Trampa:** si toda la API responde 500, incluso un pedido mal formado que tendría que dar 400, no busques el error en la regla del alta: leé el registro. «Unable to resolve service … while attempting to activate …Controller» dice que falta un registro en la primera mitad, y no que el caso de uso esté mal. Y que la aplicación haya arrancado en Development no lo descarta.

#### 5. Preguntas guía

- ¿Qué parte del código cambia si mañana el panel llama al mismo caso de uso? ¿Y si lo llama la app de la cuadrilla?
  *Pista:* la primera pregunta de la [parte 2](#t-n3-1-2) y su «Qué no es»; y la fila E5 de la parte 3.
- En `LocalidadesController` (EJ-N3.2), ¿qué hace la acción de modificación además de recibir y responder, y qué de eso iría al caso de uso?
  *Pista:* EJ-N3.2, en la [parte 4](#t-n3-1-2): lo que dice «Para leer, no para copiar».
- Te pasan un controlador con un `if` que compara la progresiva de origen con la de destino. ¿Dónde tendría que estar esa comparación, y qué prueba dejaría de verla si se queda en el controlador?
  *Pista:* el «Qué no es» de la primera pregunta de la [parte 2](#t-n3-1-2) y la tercera pregunta, con la prueba sin base de [U-N1.5](#u-n1-5)<!-- etapa 6 -->.
- Sin correr nada: si se borra `builder.Services.AddScoped<AltaDeTramoHandler>()`, ¿quién se queja, cuándo y de qué? (la respuesta medida está en EJ-N1.20, en la parte 4, y por qué difiere de EJ-N1.22, en el párrafo que los compara).
  *Pista:* «Lo que se provocó», en EJ-N1.20, [parte 4](#t-n3-1-2), y el párrafo «Por qué arranca, si en EJ-N1.22 no arrancaba».
- ¿Cuándo no aplica? Cuando no hay otro programa que llame: si el único cliente es una página en el mismo proceso, el caso de uso se llama directo ([T-N1.6.3](#t-n1-6-3)<!-- etapa 6 -->). Y la forma con controladores no aplica cuando el proyecto elige Minimal APIs ([T-N3.1.4](#t-n3-1-4)): el criterio de esta sección (traducir, llamar, responder) vale igual.
  *Pista:* [T-N1.6.3](#t-n1-6-3)<!-- etapa 6 --> para el cliente en el mismo proceso, y la tabla de [T-N3.1.4, parte 2](#t-n3-1-4) para la otra forma.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La acción valida el código del tramo con una expresión regular y después llama al caso de uso | La acción arma el Command y llama; el formato lo valida `CodigoDeTramo.Crear`, en el dominio |
| El controlador recibe el `DbContext`, agrega el tramo y llama a `SaveChanges` | El controlador recibe el caso de uso; el caso de uso confirma con `IUnidadDeTrabajo` |
| `return Ok()` después del alta | `return CreatedAtAction(...)`: 201 con `Location` |
| «Las pruebas de la API pasan»: corrió sólo la del 404 | Las 15 pruebas, cada una con su pedido y su respuesta |

**Antipatrones.** Reglas del negocio en la acción; confirmar en el controlador; un controlador que habla con la base «porque es más corto»; una acción por cada variante de pedido en lugar de un recurso con verbos; dar por viva una API porque responde algo.

**Puntos clave.**
- Un endpoint es una dirección con un verbo; en esta guía, una acción de un controlador.
- El controlador traduce, llama y responde. No decide reglas ni confirma.
- `AddControllers()` registra los controladores; `MapControllers()` los conecta. Sin la segunda, todo compila y todo da 404.
- La misma regla vale si el cliente es el panel, una prueba o la app: por eso vive en el caso de uso.

#### 7. Anexo

Plantilla comentada de una acción:

```csharp
[HttpPost]                                   // ¿Qué verbo pide la operación (T-N3.1.1)?
public async Task<IActionResult> Alta(       // ¿Con qué nombre del negocio se la reconoce?
    AltaDeTramoRequest request,              // ¿Qué contrato de entrada recibe (T-N3.1.5)?
    CancellationToken ct)                    // ¿Se corta el trabajo si el cliente abandona el pedido?
{
    var command = /* … */;                   // ¿Qué Command arma, y qué dato pone el sistema y no el cliente?
    // ¿Qué caso de uso llama, y qué excepción de regla puede devolver?
    // ¿Qué código responde en cada caso (T-N3.1.3)?
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Verbo y ruta | ¿Qué recurso y qué acción, sin verbos en la dirección? |
| Parámetros | ¿Qué viene del cuerpo, qué de la ruta y qué del servicio? |
| Command | ¿Qué decide el usuario y qué pone el sistema? |
| Llamada | ¿Qué caso de uso, uno solo? |
| Respuestas | ¿Qué código por cada desenlace? |

**Lista de verificación.**
- [ ] La acción no tiene ningún `if` sobre datos del negocio.
- [ ] El controlador no recibe ni el `DbContext` ni la unidad de trabajo.
- [ ] `Program.cs` tiene `AddControllers()` y `MapControllers()`.
- [ ] El alta responde 201 con `Location`, y una prueba lo afirma.
- [ ] Hay una prueba por código de respuesta, con el pedido y la respuesta impresos.

**Fuentes.** Microsoft Learn, *Create web APIs with ASP.NET Core* (ASP.NET Core 10.0, actualizada el 2026-12-02), https://learn.microsoft.com/en-us/aspnet/core/web-api/?view=aspnetcore-10.0, consultada el 2026-12-09. Spring, *Annotated Controllers*, Spring Framework 7.1.0, https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller.html, consultada el 2026-12-09. `TMIN`, *Minimal APIs y controllers*, Lab-Documentos (público), revisión `19fa5b9`, L38-L40, https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Minimal-APIs-y-Controllers.md, consultada el 2026-12-09. Lab-E2E.WebBlazor (público), revisión `1f02f40`, `src/MovilidadUrbana.ApiWeb/`, https://github.com/hdcm-dev/Lab-E2E.WebBlazor/tree/1f02f40/src/MovilidadUrbana.ApiWeb, consultada el 2026-12-09. Microsoft Learn, *Dependency injection into controllers in ASP.NET Core* (ASP.NET Core 10.0, actualizada el 2026-12-02), «Controllers as services», https://learn.microsoft.com/en-us/aspnet/core/mvc/controllers/dependency-injection?view=aspnetcore-10.0, consultada el 2026-12-09. Microsoft Learn, *Routing in ASP.NET Core* (ASP.NET Core 10.0, actualizada el 2026-12-03), https://learn.microsoft.com/en-us/aspnet/core/fundamentals/routing?view=aspnetcore-10.0, consultada el 2026-12-09. EJ-N3.3, `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/`, revisión `b2428a1`; EJ-N3.2, `Ejemplos/01-Clean/EJ-N3.2-Localidades-Sin-Identidad/SALIDA.md`, revisión `264647b`; EJ-N1.20, `Ejemplos/01-Clean/EJ-N1.20-Program-Comentado/SALIDA.md`.

<a id="t-n3-1-3"></a>
### T-N3.1.3 Validación, códigos y ProblemDetails

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N3.3 (ver [T-N3.1.2](#t-n3-1-2)); EJ-N3.2 (ver [T-N3.1.2](#t-n3-1-2))

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir el código de cada rechazo del alta del tramo (400, 422, 404, 405 o 500), a saber quién lo produce, y a leer el cuerpo de error estándar que acompaña cada uno.

**Qué se necesita.** El controlador de [T-N3.1.2](#t-n3-1-2) y las reglas del tramo del diccionario (`Caso-De-Estudio.md`, §4.3).

Un alta puede fallar de varias maneras, y quien llama necesita saber cuál: no es lo mismo «tu JSON está roto» que «ese código ya existe» o «se cayó el servidor». La API lo dice con dos cosas: un código, que el programa usa para decidir, y un cuerpo con forma estándar, ProblemDetails, que explica a una persona qué pasó. Esta sección reparte los rechazos del tramo en dos familias: los de forma, que el contrato de entrada frena antes de llegar al caso de uso (400), y los de regla, que el dominio o el caso de uso devuelven (422). Todo lo que se afirma salió de una corrida.

#### 2. Definición

**¿Qué le dice la API a quien llama cuando no pudo hacer lo pedido?**

**Respuesta: un código de estado 4xx o 5xx con un cuerpo ProblemDetails, un objeto JSON con `type`, `title`, `status` y, a veces, `detail` y `errors`.**

ProblemDetails es la norma RFC 9457: «This document defines a "problem detail" to carry machine-readable details of errors in HTTP response content to avoid the need to define new error response formats for HTTP APIs» ([RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html), que reemplaza a la RFC 7807). Se reconoce por el encabezado `Content-Type: application/problem+json`. En ASP.NET Core, `AddProblemDetails()` registra el servicio que lo arma, y con `UseExceptionHandler()` y `UseStatusCodePages()` se genera «a problem details response for all HTTP client and server error responses that don't have body content yet» ([Microsoft Learn, *Handle errors in ASP.NET Core APIs*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/error-handling-api?view=aspnetcore-10.0)). **Qué no es:** el código de estado solo, que es de [T-N3.1.1](#t-n3-1-1). El número dice qué clase de falla fue y es lo que usa el programa; ProblemDetails es el cuerpo que viaja con él y explica cuál fue. Tampoco es una excepción sin capturar. Una excepción que se escapa llega al cliente como 500 y no le dice qué hacer; el rechazo de una regla es una respuesta prevista, con su código y su explicación.

**¿Qué código corresponde a un pedido que el servidor no puede ni leer, porque le falta un dato o tiene una forma que no se esperaba?**

**Respuesta: 400 (Bad Request), que en un controlador con `[ApiController]` sale solo, antes de entrar a la acción, cuando el contrato de entrada no se cumple.**

«The 400 (Bad Request) status code indicates that the server cannot or will not process the request due to something that is perceived to be a client error (e.g., malformed request syntax …)» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.1), §15.5.1). En ASP.NET Core, «The `[ApiController]` attribute makes model validation errors automatically trigger an HTTP 400 response», y «The default response type for an HTTP 400 response is ValidationProblemDetails» ([Microsoft Learn, *Create web APIs with ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/web-api/?view=aspnetcore-10.0)), que suma `errors`, un error por campo. El **enlace de modelo** (*model binding*) es el paso que convierte el JSON en el `AltaDeTramoRequest`; la **validación de modelo** revisa sus atributos (`[Required]`, `[AllowedValues]`). **Qué no es:** una regla del negocio. Que falte la superficie es un problema de forma; que el código ya exista, no.

**¿Qué código corresponde a un pedido bien formado que rompe una regla del tramo o del alta?**

**Respuesta: 422 (Unprocessable Content): el servidor entendió el pedido, pero no puede cumplirlo.**

«The 422 (Unprocessable Content) status code indicates that the server understands the content type of the request content …, and the syntax of the request content is correct, but it was unable to process the contained instructions» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.21), §15.5.21). Es el mismo código que la RFC 4918 llamaba «422 Unprocessable Entity» ([RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html#section-11.2), §11.2): dos nombres para un solo número. ASP.NET Core todavía lo escribe con ese nombre (`Status422UnprocessableEntity`, y así aparece en las respuestas de la parte 4). En EJ-N3.3, el controlador captura la `DomainException` que lanzan el dominio y el caso de uso y la traduce con `Problem(statusCode: 422)`. **Qué no es:** un 409 (Conflict) por obligación. Para el código repetido, 409 también es defendible; este ejemplo usa 422 para todas las reglas porque el caso de uso lanza la misma excepción para todas, y distinguir la colisión pediría otra (decisión del ejemplo, `README.md`, decisión 3). Tampoco es un 403: 403 es «identificado, sin permiso» ([U-N3.4](#u-n3-4)), no «dato inválido».

**¿Qué responde la API cuando lo que se pide no existe, o el verbo no existe para esa dirección?**

**Respuesta: 404 si el recurso no está, y 405 si la dirección existe pero no admite ese verbo, con el encabezado `Allow`.**

«The 404 (Not Found) status code indicates that the origin server did not find a current representation for the target resource or is not willing to disclose that one exists» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.5), §15.5.5). Para el 405, «The origin server MUST generate an Allow header field in a 405 response containing a list of the target resource's currently supported methods» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.6), §15.5.6): ASP.NET Core lo hace solo. **Qué no es:** un 200 con un cuerpo vacío o con `null`.

**¿Qué pasa cuando falla algo que ninguna regla previó?**

**Respuesta: 500 (Internal Server Error), con un ProblemDetails genérico que no muestra nada interno; el detalle va al registro del servidor.**

«The 500 (Internal Server Error) status code indicates that the server encountered an unexpected condition that prevented it from fulfilling the request» ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.1), §15.6.1). Microsoft advierte: «Don't share detailed exception information publicly when the app runs in production» ([*Handle errors in ASP.NET Core APIs*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/error-handling-api?view=aspnetcore-10.0)). **Qué no es:** la forma de rechazar una regla. Si una regla del alta llega a 500, es que nadie la preguntó antes: la base la frenó, y eso es una falla del caso de uso (la falla provocada de la parte 4).

```mermaid
flowchart TD
  P["POST /api/tramos"] --> J{"¿El JSON se lee y cumple<br/>el contrato de entrada?"}
  J -->|no| E400["400 · ValidationProblemDetails<br/>(lo arma ASP.NET Core)"]
  J -->|sí| A["Acción del controlador → caso de uso"]
  A --> R{"¿Pasan las reglas del dominio<br/>y del alta?"}
  R -->|no| E422["422 · ProblemDetails<br/>(lo arma el controlador)"]
  R -->|sí| OK["201 Created + Location"]
  A -.->|"excepción no prevista"| E500["500 · ProblemDetails genérico<br/>(UseExceptionHandler)"]
```

El artefacto que deja este tema, la tabla de rechazos con su código, es el que usa la pregunta siguiente para quien llama sin leer el código: ¿cómo se publica esa tabla? ([U-N3.2](#u-n3-2)).

Términos de apoyo: ProblemDetails, enlace de modelo, validación de modelo, `ValidationProblemDetails`.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La tabla de rechazos del alta del tramo: 400 por forma, 422 por regla, 404 por Id, 405 por verbo | C4: la superficie fuera del catálogo es de forma (400); C5: un tramo sin código desde la app es una regla del alta (422) |
| E2 | «Qué pasa cuando un dato no respeta el diccionario» (pregunta de E2) se responde con la misma división 400 / 422 | El bacheo no tiene alta por la API todavía; si se suma, necesita las mismas reglas de precisión en el dominio |
| E3, E6 | No aplica: no pasan por la API | — |
| E4 | En `Production`, un 500 no muestra nada interno; el registro sí | El ambiente sale de la configuración |
| E5 | La app de la cuadrilla decide si reintenta por el código: un 5xx puede reintentarse, un 422 no, porque el mismo dato va a volver a romper la misma regla (criterio de esta guía) | C2: sin conexión, el reintento espera la red |
| E7 | Cada criterio de rechazo de HC-2 se convierte en una fila con su código | C1: ver abajo |

En C1: con B, la tabla de rechazos sale de los criterios de aceptación de HC-2 y se prueba uno por uno; con C, la especificación declara las respuestas de cada operación y el contrato las publica ([U-N3.2](#u-n3-2)); la prueba es la misma.

#### 4. Ejemplos concretos

**EJ-N3.3 (ver [T-N3.1.2](#t-n3-1-2)).** De él se usan aquí los rechazos medidos (paso 6 de `SALIDA.md`) y una falla provocada (paso 8). La tabla, contra el diccionario del tramo:

| Pedido | Código | Quién lo decide |
| --- | --- | --- |
| Falta `progresivaDestinoKm` | 400 | el contrato de entrada (`[Required]`) |
| `"superficie":"Ripio"`, o `"pavimentada"` en minúscula | 400 | el contrato de entrada (`[AllowedValues]`, que compara la palabra exacta) |
| JSON cortado | 400 | el enlace de modelo, antes de la acción |
| Código vacío, o sin el campo `codigo` | 422 | el caso de uso: el diccionario lo hace obligatorio en el alta |
| Código `RX12` | 422 | el dominio, `CodigoDeTramo.Crear` |
| Destino menor que el origen | 422 | el dominio, `Tramo.Crear` |
| Progresiva `1000000` o `12.3456` | 422 | el dominio: precisión 9,3 del diccionario |
| Progresiva de origen negativa (`-0.5`) | 422, SIN VERIFICAR por la API | el dominio, `Tramo.Crear` (`Tramo.cs:L54-L55`): su prueba del dominio (`TramoTests.cs:L37`) está entre las 45 en verde del paso 3; por la API no se pidió |
| Código repetido | 422 | el caso de uso |
| Ruta que no existe (`RN12340010`) | 422 | el caso de uso, por un puerto de Application |
| Id que no existe | 404 | la acción (`NotFound()`) |
| `DELETE /api/tramos/{id}` | 405, con `Allow: GET` | ASP.NET Core: el verbo no existe para esa dirección |

Un 400 y un 422, tal como salieron:

```text
> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20}
< 400 Bad Request
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.5.1","title":"One or more validation errors occurred.","status":400,"errors":{"ProgresivaDestinoKm":["The ProgresivaDestinoKm field is required."]},"traceId":"00-1640e4303216d3d0560e8361c4350d0d-34dce35c52fc42bd-00"}

> POST /api/tramos
> {"codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20,"progresivaDestinoKm":31.5}
< 422 Unprocessable Entity
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc4918#section-11.2","title":"El tramo no cumple una regla del alta.","status":422,"detail":"Ya existe un tramo con el código RN99990040.","traceId":"00-5158c50e6bb77756e39bf23952bda7f2-b75b4e5838fcb057-00"}
```

Cómo se leen: el 400 lo arma ASP.NET Core, en inglés, con `errors` por campo; el 422 lo arma el controlador, con un `title` fijo y el mensaje de la regla en `detail`. El `type` del 422 apunta a la RFC 4918 (WebDAV), donde nació ese código; hoy lo define la RFC 9110, §15.5.21, y así lo devolvió ASP.NET Core 10 en esta corrida. `traceId` identifica el pedido en el registro y cambia en cada corrida.

**Por qué el código vacío da 422 y no 400.** El contrato de entrada no le pone `[Required]` al código, a propósito: el diccionario dice que es obligatorio «en el alta desde la aplicación», pero no en el tramo (un tramo incompleto puede llegar desde QGIS), así que esa regla es del caso de uso y responde 422 con «El código de tramo es obligatorio.». Con `[Required]` en el contrato, el mismo pedido respondería 400 sin llegar al caso de uso, como cualquier otro campo obligatorio del contrato: es lo que dice la regla de `[ApiController]` (parte 2), y lo midió una falla provocada más, con el atributo puesto (EJ-N3.3, paso 12 de `SALIDA.md`): los dos pedidos, el código vacío y el que no trae el campo, responden 400 con `"errors":{"Codigo":["The Codigo field is required."]}`, en inglés, y el mensaje del caso de uso ya no sale. `[Required]` rechaza también la cadena vacía.

**La falla provocada: el caso de uso sin la pregunta por la ruta.** Se borran las dos líneas que preguntan si la ruta existe y se pide el alta de `RN12340010`, cuya ruta `RN1234` no existe. Sin esa pregunta, el `INSERT` llega a la base, la base lo rechaza por la clave foránea y nadie traduce esa excepción:

```text
> POST /api/tramos
> {"codigo":"RN12340010","superficie":"Pavimentada","progresivaOrigenKm":0,"progresivaDestinoKm":5}
< 500 Internal Server Error
< Content-Type: application/problem+json; charset=utf-8
< {"type":"https://tools.ietf.org/html/rfc9110#section-15.6.1","title":"An error occurred while processing your request.","status":500,"traceId":"00-60794e941261ce34c8c25530988dd500-3275f3a654761ce8-00"}
```

El cliente no sabe qué pasó; el registro de la API, sí. La salida de la prueba no muestra ese registro, así que el paso 8 repite la falla con la API levantada a mano contra la base de la aplicación, que no tiene ninguna ruta cargada, y otro pedido: `curl` con el alta de `RN99990040`, que también responde 500. Su registro dice `23503: insert or update on table "Tramos" violates foreign key constraint "FK_Tramos_Rutas_RutaCodigo"`. Con la pregunta en su lugar, el mismo pedido da 422 con «La ruta RN1234 no existe.» (paso 6). La clave foránea queda como segunda defensa.

⚠ **Trampa:** las reglas tienen orden. El alta pregunta por la ruta antes de crear el `Tramo`, así que un pedido con una ruta inexistente **y** una progresiva inválida responde sólo por la ruta; el cliente que corrige ese dato recibe el segundo rechazo en el pedido siguiente. Deducido del código (`AltaDeTramoHandler.cs:L28-L35`: primero la ruta, después el código repetido y recién al final `Tramo.Crear`); un pedido con los dos errores no se capturó: SIN VERIFICAR.

**Lo que este ejemplo no mide.** Dos altas del mismo código que llegan a la vez pueden pasar las dos la pregunta del caso de uso; la base rechaza una por el índice único. Qué responde la API en ese caso no se provocó: queda SIN VERIFICAR, como límite del ejemplo.

**EJ-N3.2 (ver [T-N3.1.2](#t-n3-1-2)): dos 400 con dos formas.** En la API de localidades, el error que arma la aplicación no es un ProblemDetails completo: `Content-Type: application/json`, título en castellano, `errors` por campo, sin `type` ni `traceId`. Y la regla de negocio rota, la localidad repetida, también da 400:

```text
HTTP/1.1 400 Bad Request
Content-Type: application/json; charset=utf-8
{"title":"La solicitud tiene datos inválidos.","status":400,"errors":{"nombre":["Ya existe una localidad con ese nombre en la provincia."]}}
```

El cuerpo que no es JSON, en cambio, lo frena el enlace de modelo antes del controlador, con la forma estándar (`type` de la RFC 9110, `title` en inglés, `traceId`). Un cliente de esa API tiene que entender dos formas para el mismo código. Y la provincia fuera del catálogo pasa sin error: la regla del ejemplo sólo pide que no esté vacía (`SALIDA.md`, paso 5). Dónde: `Ejemplos/01-Clean/EJ-N3.2-Localidades-Sin-Identidad/SALIDA.md`, pasos 5 a 7, revisión `264647b`.

#### 5. Preguntas guía

- ¿Qué devuelve el alta si el tramo ya existe? ¿Y si dos altas del mismo código llegan a la vez?
  *Pista:* la tabla de rechazos de EJ-N3.3, en la [parte 4](#t-n3-1-3); la segunda mitad, en «Lo que este ejemplo no mide», que la deja SIN VERIFICAR.
- Para cada fila del diccionario del tramo, ¿quién la valida (contrato, dominio, caso de uso o base) y qué código responde?
  *Pista:* la tabla de EJ-N3.3 contra el diccionario, al comienzo de la [parte 4](#t-n3-1-3), y la plantilla de la parte 7.
- Te llega un 500 en una prueba de alta. ¿Qué mirás primero: el cuerpo de la respuesta o el registro de la API? ¿Por qué?
  *Pista:* la quinta pregunta de la [parte 2](#t-n3-1-3), la falla provocada de EJ-N3.3 en la parte 4 y la última «Trampa» de [T-N3.1.2, parte 4](#t-n3-1-2).
- ¿Por qué un cliente no tendría que decidir nada leyendo el texto de `detail`?
  *Pista:* la primera pregunta de la [parte 2](#t-n3-1-3) y los «Antipatrones» de la parte 6.
- ¿Cuándo un rechazo es regla de negocio?
  *Pista:* la segunda y la tercera pregunta de la [parte 2](#t-n3-1-3), y «Por qué el código vacío da 422 y no 400», en la parte 4.
- ¿Cuándo no aplica? Una operación que no puede fallar por el pedido (una consulta sin parámetros) no necesita tabla de rechazos; igual responde 500 si falla el servidor.
  *Pista:* la quinta pregunta de la [parte 2](#t-n3-1-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El código repetido responde 500 porque lo frenó el índice único de la base | El caso de uso lo pregunta y responde 422; la base es la segunda defensa |
| Toda falla responde 400 «Bad Request» | 400 por forma, 422 por regla, 404 por Id, 405 por verbo |
| El 500 muestra la traza y el SQL al cliente | El 500 es genérico; el detalle está en el registro |
| El cliente compara el texto «Ya existe un tramo…» para saber qué pasó | El cliente decide por el código; el texto es para una persona |
| `[Required]` en el código del contrato «por las dudas» | El código obligatorio en el alta es regla del caso de uso: 422 |

**Antipatrones.** Usar el `Message` de la excepción como contrato: «es prosa, cambia cuando alguien corrige una redacción y el cliente no puede ramificar con ella» (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`<!-- etapa 6: ARQ:L2176 -->); dejar que la base sea la única que valide; dos formas de error en la misma API; un 200 con un campo `error`.

**Puntos clave.**
- 400: el pedido no tiene la forma del contrato; lo frena `[ApiController]` antes de la acción.
- 422: el pedido se entiende, pero rompe una regla; lo traduce el controlador desde la excepción del dominio o del caso de uso.
- 404 y 405 los da el marco; el 405 lleva `Allow`.
- Un 500 en una regla es una pregunta que faltó en el caso de uso.
- ProblemDetails (RFC 9457) es una sola forma para todos los errores.

#### 7. Anexo

Plantilla comentada de la tabla de rechazos de una operación (se completa antes de escribir las pruebas; [U-N3.2](#u-n3-2) la publica y [U-N5.3](#u-n5-3)<!-- etapa 6 --> la prueba):

| Campo | Pregunta que lo completa |
| --- | --- |
| Pedido | ¿Qué dato, o qué combinación, provoca el rechazo? |
| Regla | ¿Qué fila del diccionario, o qué criterio de la historia, lo pide? |
| Quién lo decide | ¿El contrato de entrada, el dominio, el caso de uso o la base? |
| Código | ¿400, 404, 405, 422 o, si es la base, cuál debería ser en su lugar? |
| Cuerpo | ¿`errors` por campo o `detail`? ¿Qué `title`? |
| Prueba | ¿Qué prueba lo provoca y qué afirma? |

**Lista de verificación.**
- [ ] Cada regla del diccionario tiene su fila, con quién la decide.
- [ ] Ninguna regla del alta llega a la base sin que el caso de uso la haya preguntado.
- [ ] Todos los errores salen con `application/problem+json`.
- [ ] En `Production`, el 500 no muestra datos internos.
- [ ] Hay una prueba por fila, que imprime el pedido y la respuesta.

**Fuentes.** IETF, *RFC 9457, Problem Details for HTTP APIs* (2023), https://www.rfc-editor.org/rfc/rfc9457.html, consultada el 2026-12-09. IETF, *RFC 9110*, §15.5.1, §15.5.5, §15.5.6, §15.5.21 y §15.6.1. Microsoft Learn, *Handle errors in ASP.NET Core APIs* (ASP.NET Core 10.0, actualizada el 2026-12-03), https://learn.microsoft.com/en-us/aspnet/core/fundamentals/error-handling-api?view=aspnetcore-10.0, consultada el 2026-12-09. Microsoft Learn, *Create web APIs with ASP.NET Core*. `ARQ`, *Guía de arquitectura .NET*, Lab-Documentos (público), revisión `19fa5b9`, §7.2 d (L2165-L2176), https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md, consultada el 2026-12-09. EJ-N3.3, `SALIDA.md`, pasos 6 y 8, revisión `b2428a1`; EJ-N3.2, `SALIDA.md`, pasos 5 a 7.

<a id="t-n3-1-4"></a>
### T-N3.1.4 Minimal APIs: lo que Microsoft recomienda para proyectos nuevos

Marca PPS: opcional (alcanza con reconocerla para leer código ajeno) · Escenarios: E1 · Ejemplos: ninguno propio; usa `GET /capas` de EJ-N3.3 (ver [T-N3.1.2](#t-n3-1-2))

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer la otra forma de escribir endpoints en ASP.NET Core, la que Microsoft recomienda para proyectos nuevos, y a explicar por qué esta guía usa controladores.

**Qué se necesita.** [T-N3.1.2](#t-n3-1-2).

ASP.NET Core tiene dos formas de escribir una API: con controladores, como en esta guía, y con Minimal APIs, donde cada endpoint es una línea en `Program.cs` (o en un archivo que la agrupa) con una función. Microsoft recomienda la segunda para proyectos nuevos. Esta guía usa controladores por criterio propio: es la forma estándar de .NET con controladores, DTO y mapeo, la de los ejemplos existentes que el lector va a leer, y Microsoft la admite para casos como éste. Un proyecto registra esa elección en un ADR ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->). Las dos responden lo mismo en la red; lo que cambia es dónde se declara cada cosa. El lector va a encontrar las dos en código ajeno: esta sección le da lo necesario para leer la que no usa.

#### 2. Definición

**¿Qué recomienda Microsoft para una API nueva, y por qué esta guía elige otra forma?**

**Respuesta: Minimal APIs, endpoints declarados con `app.MapGet`, `app.MapPost` y una función; esta guía elige controladores por criterio propio, en un caso que Microsoft admite.**

La recomendación es explícita: «For new projects, we recommend using Minimal APIs as they provide a simplified, high-performance approach for building APIs with minimal code and configuration» ([Microsoft Learn, *APIs overview*](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/apis?view=aspnetcore-10.0)). La misma página dice cuándo considerar controladores: «Consider controller-based APIs if you need: Model binding extensibility (IModelBinderProvider, IModelBinder); Advanced validation features (IModelValidator); Application parts or the application model; OData support», y agrega: «Most of these features can be implemented in Minimal APIs with custom solutions, but controllers provide them out of the box». Además, presenta los controladores como alternativa que «may be preferred for: Large applications with complex business logic; Teams familiar with the MVC pattern; Applications requiring specific MVC features». Esta guía no necesita ninguna de las cuatro capacidades de la primera lista: elige controladores por la segunda, porque es la forma que esta guía fijó y la que usan los ejemplos existentes que el lector va a leer (EJ-N3.2). **Qué no es:** «la forma vieja» ni un error. Tampoco es una decisión de capas: con cualquiera de las dos, el endpoint traduce y llama al caso de uso; meter la regla en la función de un `MapPost` es el mismo error que meterla en una acción (`TMIN`<!-- etapa 6: TMIN:L40 -->).

| | Controlador (esta guía) | Minimal API |
| --- | --- | --- |
| Dónde vive el endpoint | Una acción en una clase que deriva de `ControllerBase` | Una función pasada a `MapGet`, `MapPost`, … |
| Cómo se registra | `AddControllers()` y `MapControllers()` | La línea `Map…` es el registro |
| De dónde salen las dependencias | El constructor del controlador | Los parámetros de la función |
| 400 automático por el contrato | `[ApiController]`; el cuerpo es un `ValidationProblemDetails` | No por los mismos atributos; se resuelve de otra forma, y el cuerpo del 400 es un `HttpValidationProblemDetails` (`TMIN`<!-- etapa 6: TMIN:L276 -->; SIN VERIFICAR en esta guía: no se corrió) |
| Qué responde en la red | Lo mismo: códigos, encabezados y JSON | Lo mismo |

La última fila la afirma `TMIN`, que muestra el alta de una reserva en las dos formas: «Las dos respuestas son idénticas en el cable. Lo que difiere es dónde se declara el contrato: en el tipo de retorno o en los atributos. Y difiere el tipo concreto del cuerpo del `400`: `HttpValidationProblemDetails` en el primer caso, `ValidationProblemDetails` en el segundo» (`TMIN`<!-- etapa 6: TMIN:L276 -->; el primer caso es la Minimal API y el segundo, el controlador). La fila del 400 automático sale de esa cita y no se probó en una corrida de esta guía: queda marcada.

Términos de apoyo: Minimal API, función lambda (una función sin nombre escrita en el lugar, `() => …`).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Leer una API del tramo escrita por otro con Minimal APIs, y reconocer que hace lo mismo | C3: no cambia el alcance |
| E2 a E7 | No aplica de forma propia: la elección de forma no cambia ningún escenario; vale lo de E1 | — |

En C1 no hay diferencia: con B o con C la forma la fija la decisión del proyecto (un ADR, [T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->), no el método.

#### 4. Ejemplos concretos

Este tema no tiene un ejemplo propio. El `Program.cs` de EJ-N3.3 ([T-N3.1.2](#t-n3-1-2)) ya tiene las dos formas, una al lado de la otra: el alta y la consulta del tramo van por el controlador, y `GET /capas`, que lista las capas que la WebAPI alcanza por sus referencias, es un endpoint mínimo:

```csharp
// del Program.cs de EJ-N3.3: un endpoint mínimo, sin controlador
app.MapGet("/capas", () => new[]
{
    Tramos.Domain.Capa.Nombre,
    Tramos.Application.Capa.Nombre,
    Tramos.Infrastructure.Capa.Nombre,
    Tramos.Contracts.Capa.Nombre,
});
```

`MapGet` dice el verbo y la dirección; la función dice qué devolver, y ASP.NET Core la convierte en JSON con 200. No hay clase ni atributos. Resultado medido: la prueba `Capas_responde_las_cuatro_capas_que_alcanza_la_WebAPI` pide `/capas` y espera `Domain`, `Application`, `Infrastructure` y `Contracts`; está en verde en el paso 3 de `SALIDA.md` (2 de 2 pruebas de la WebAPI sin base). Dónde: `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/src/EJ-N3.3.Tramos.WebAPI/Program.cs` y `tests/EJ-N3.3.Tramos.WebAPI.Tests/SuperficieTests.cs` (revisión `b2428a1`).

Para ver el mismo alta en las dos formas, con los tres desenlaces (creado, inválido y conflicto), leé `TMIN`, «El mismo endpoint en los dos modelos» (`TMIN`<!-- etapa 6: TMIN:L216-L276 -->): es un ejemplo sintético, del dominio de reserva de salas, que no se corrió en esta guía.

La forma mínima en un ejemplo de autenticación queda A CONSTRUIR.

#### 5. Preguntas guía

- Leé `TMIN`<!-- etapa 6: TMIN:L216-L276 --> y anotá, renglón por renglón, qué cambia entre las dos formas y qué queda igual.
  *Pista:* el último párrafo de la [parte 4](#t-n3-1-4), que dice qué mirar en `TMIN`, y la tabla de la parte 2.
- Si el alta del tramo se escribiera con `app.MapPost`, ¿de dónde sacaría la función el `AltaDeTramoHandler`?
  *Pista:* la fila «De dónde salen las dependencias» de la tabla de la [parte 2](#t-n3-1-4), y `GET /capas` en la parte 4.
- ¿Cuándo elegirías Minimal APIs aquí?
  *Pista:* la recomendación de Microsoft y la página que dice cuándo considerar controladores, en la [parte 2](#t-n3-1-4).
- ¿Cuándo no aplica? Cuando el proyecto ya fijó controladores en su ADR, como esta guía: reconocer la otra forma alcanza, y mezclar las dos para los endpoints del negocio sólo agrega una segunda manera de leer el mismo código. `/capas`, que no es del negocio, es la excepción que se ve en EJ-N3.3.
  *Pista:* el párrafo de C1 de la [parte 3](#t-n3-1-4) y `GET /capas`, en la parte 4.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «Minimal APIs no escala: el `Program.cs` creció a cuatrocientas líneas» | Lo que no escala es el dominio adentro de los endpoints (`TMIN`<!-- etapa 6: TMIN:L40 -->); los endpoints se agrupan fuera de `Program.cs` |
| «Microsoft dice que los controladores están obsoletos» | Microsoft recomienda Minimal APIs para proyectos nuevos y admite controladores para ciertos casos (cita literal) |
| Cambiar de forma a mitad del proyecto sin registrar la decisión | La forma queda en un ADR, con el motivo |

**Antipatrones.** Atribuirle a Microsoft razones que no dio; elegir por moda sin leer la lista de capacidades; creer que la forma decide la arquitectura.

**Puntos clave.**
- Microsoft recomienda Minimal APIs para proyectos nuevos.
- Esta guía usa controladores por criterio propio, en un caso que Microsoft admite.
- Las dos formas responden igual en la red.
- Ninguna de las dos dice nada sobre capas.

#### 7. Anexo

Plantilla comentada de la decisión, para el ADR del proyecto ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->; la plantilla es `Plantilla-ADR.md` de la guía):

| Campo | Pregunta que lo completa |
| --- | --- |
| Decisión | ¿Controladores o Minimal APIs para los endpoints del negocio? |
| Contexto | ¿Hace falta alguna de las cuatro capacidades de la lista de Microsoft? ¿Qué conoce el equipo? |
| Alternativa descartada | ¿Qué se pierde y qué se gana con la otra? |
| Consecuencias | ¿Qué ejemplos y qué plantillas siguen esta forma? |

**Lista de verificación.**
- [ ] La decisión cita la recomendación de Microsoft tal cual, con su fecha.
- [ ] La forma elegida es la misma en todos los endpoints del negocio.
- [ ] Ningún endpoint, en ninguna de las dos formas, tiene una regla del negocio.

**Fuentes.** Microsoft Learn, *APIs overview* (ASP.NET Core 10.0, actualizada el 2026-12-03), https://learn.microsoft.com/en-us/aspnet/core/fundamentals/apis?view=aspnetcore-10.0, consultada el 2026-12-09. `TMIN`, L38-L40 y L216-L276. EJ-N3.3, `Program.cs` y `SALIDA.md`, paso 3, revisión `b2428a1`.

<a id="t-n3-1-5"></a>
### T-N3.1.5 DTO y su mapeo

Marca PPS: esencial (la API expone el caso de uso, punto 3 de la definición de terminado del Plan de Trabajo<!-- etapa 6: PA:L239 -->) · Escenarios: E1, E2 · Ejemplos: EJ-N3.16 (AC, construido); EJ-N3.3 (ver [T-N3.1.2](#t-n3-1-2))

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir, campo por campo, qué publica la API del tramo, a escribir ese contrato separado de la entidad, a copiarlo a mano o proyectarlo en la consulta, y a probar que no se cuela nada.

**Qué se necesita.** [T-N3.1.2](#t-n3-1-2) y [T-N3.1.3](#t-n3-1-3); la entidad `Tramo` ([U-N1.4](#u-n1-4)<!-- etapa 6 -->); la proyección con `Select` ([T-N2.7.5](#t-n2-7-5)<!-- etapa 6 -->); la historia HC-3 (`Caso-De-Estudio.md`, §3.2).

La consulta de EJ-N3.3 devuelve la entidad tal cual, y sale con siete campos: entre ellos, la longitud y el estado de incompleto, que nadie decidió publicar, y la superficie como un número. El día que alguien agregue un campo interno a la entidad, va a salir también, sin que nadie lo note. La solución es un contrato de salida propio, el Response, con los campos que pide la historia y ninguno más, y un lugar donde alguien escribe esa copia. Esta sección cierra la API del capítulo: entra un Request, sale un Response, y la entidad no cruza la puerta.

#### 2. Definición

**¿Qué campos publica la API del tramo, y quién decidió cada uno?**

**Respuesta: los del contrato de salida, `TramoResponse`, un tipo propio de la API con los campos que pide la historia HC-3; cada campo está porque alguien lo decidió.**

HC-3 dice qué ve quien consulta un tramo: «su identificador, su código, su superficie como palabra del catálogo y sus dos progresivas, y nada más» (`Caso-De-Estudio.md`, §3.2). El contrato es la promesa: «exactamente los campos del contrato, y ninguno más» (`ARQ` §7.2 d)<!-- etapa 6: ARQ L2167 -->; agregar un campo es fácil, y quitarlo rompe a cada cliente que lo usaba. **Qué no es:** la entidad. «Devolver la Entity: cualquier campo nuevo de la tabla (un costo interno) llega al cliente sin que nadie lo decida» (`ARQ`<!-- etapa 6: ARQ:L2175 -->). Tampoco es el modelo de persistencia ([T-N2.1.1](#t-n2-1-1)<!-- etapa 6 -->) ni el Command ([T-N1.5.1](#t-n1-5-1)<!-- etapa 6 -->), que es la intención interna del caso de uso.

**¿Qué objetos sólo llevan datos de un lado al otro, sin comportamiento, y dónde vive cada uno?**

**Respuesta: los DTO (*Data Transfer Object*): el Request y el Response, en el proyecto `Contracts`; el modelo de lectura, en Application.**

En sentido estricto, el DTO cruza un límite de proceso: el Request es «el contrato HTTP público y el único de los dos que es un DTO en el sentido de Fowler», frente al Command, que no sale del proceso (`ARQ`<!-- etapa 6: ARQ:L1155 -->). En sentido amplio, se llama `Dto` también al modelo de lectura que devuelve una consulta de Application, para que el controlador no reciba la entidad (`ARQ`<!-- etapa 6: ARQ:L1036 -->, que lo rotula «criterio de esta guía»). Así queda la cadena del tramo, medida en EJ-N3.16:

```mermaid
flowchart LR
  RQ["AltaDeTramoRequest<br/>(Contracts)"] -->|"controlador: ACommand"| CM["AltaDeTramoCommand<br/>(Application)"]
  CM --> EN["Tramo<br/>(Domain)"]
  EN -->|"TramoDto.From"| RD["TramoDto<br/>(Application)"]
  RD -->|"controlador: AResponse"| RS["TramoResponse<br/>(Contracts)"]
```

**Qué no es:** un objeto de pantalla. Lo que necesita mostrar o editar el panel es su propio modelo, en el cliente (tabla de [T-N1.9.3](#t-n1-9-3)<!-- etapa 6 -->; N4).

**¿Dónde se escribe la copia de un objeto al otro, y de qué maneras?**

**Respuesta: en el mapeo, que tiene tres formas: a mano, con un generador de código, o proyectando en la consulta; esta guía usa la primera y la tercera.**

Las tres, según `SER` (*Serialización y modelos*, de Lab-Documentos)<!-- etapa 6: SER L194-L200 -->: **a mano**, con un método `static` (`TramoDto.From`), «explícito, sin dependencias, verificable leyendo»; **con un generador** que escribe el código al compilar, donde «un campo no mapeado es un error de compilación»; y **proyectando**, con un `Select` que arma el modelo de lectura en la consulta y que «imposibilita el error de devolver la entidad: nunca existió una instancia de la entidad». La recomendación: «Esta guía recomienda mapeo a mano o proyección en la consulta», porque «el mapeo a mano es el lugar donde alguien decide, campo por campo, qué se publica. Un mapeador que copia por convención de nombres publica lo que la entidad tenga» (`SER`<!-- etapa 6: SER:L202 -->). AutoMapper, una biblioteca que copia por convención de nombres, se nombra sólo en [T-N1.7.3](#t-n1-7-3)<!-- etapa 6 -->, por su licencia. **Qué no es:** un lugar para reglas. Si el mapeo decide algo del negocio (por ejemplo, poner una superficie por omisión), esa regla queda fuera del dominio y ninguna prueba del caso de uso la ve.

**¿Cómo se sabe, sin mirar el código, que la respuesta no publica nada de más?**

**Respuesta: con una prueba que compara el nombre y el tipo JSON de cada campo publicado contra la lista decidida, y se pone en rojo si sobra, falta o cambia de forma.**

**Qué no es:** una prueba que compara sólo los nombres. El modelo de lectura tiene los mismos nombres que el contrato, pero su superficie es el enum de C#, que sale como número: una prueba de nombres lo dejaría pasar (lo mide la parte 4).

El artefacto que deja este tema, el contrato de salida con su prueba, es el que usa la pregunta siguiente: ¿cómo sabe quien llama qué operaciones hay y qué recibe, sin leer el código? ([U-N3.2](#u-n3-2)).

Términos de apoyo: DTO, contrato de entrada, contrato de salida, modelo de lectura, mapeo, proyección.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | `TramoResponse` con los cinco campos de HC-3, y la lista de tramos de una ruta | C4: la superficie sale como palabra del catálogo, no como número. C5: el código puede venir `null` si el tramo llegó incompleto desde QGIS |
| E2 | El bacheo tendrá su propio Response; la regla de decidir campo por campo es la misma | El área y la progresiva, con la precisión del diccionario |
| E3 | Lo que corrige el técnico en QGIS (la geometría) no sale por esta API hasta que un contrato lo decida | — |
| E4, E6 | No aplica: el contrato no cambia al levantar en otra computadora (E4), y E6 no tiene API en esta guía | — |
| E5 | La app de la cuadrilla genera su cliente desde el contrato: un campo que se cuela pasa a ser parte de la app | C2: cliente MAUI |
| E7 | «¿Qué historia pide este campo?» es la pregunta que arma el Response | C1: ver abajo |

En C1: con B, el practicante anota qué historia pide cada campo del Response, desde HC-3; con C, la prueba del contrato de EJ-N3.16 es la compuerta: no se integra un cambio que la ponga en rojo.

#### 4. Ejemplos concretos

**EJ-N3.16 (AC, construido).** Demuestra que la API publica un contrato propio y no la entidad: entra un `AltaDeTramoRequest`, sale un `TramoResponse`, y en el medio nadie de afuera ve `Tramo`; con las dos formas recomendadas de mapear (a mano y proyectando) y una prueba que es la compuerta del contrato. Precondiciones: las de EJ-N3.3 ([T-N3.1.2](#t-n3-1-2)); es su continuación, una copia que suma el contrato de salida. Datos: los del conjunto de ejemplo del caso, ILUSTRATIVO. Resultado esperado: la compuerta en verde con el contrato; en rojo con el modelo de lectura sin traducir, con la entidad, y con un campo nuevo en la entidad; en verde otra vez cuando vuelve el contrato. Dónde: `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/` y su `SALIDA.md` (revisión `b2428a1`; SDK 10.0.403, 2026-12-09).

Los archivos que se escriben a mano en este paso. El contrato de salida:

```csharp
// src/EJ-N3.16.Tramos.Contracts/TramoResponse.cs
namespace Tramos.Contracts;

/// <summary>
/// Lo que la API publica de un tramo. Cada campo está porque lo pide la historia HC-3 del caso de estudio
/// («su identificador, su código, su superficie como palabra del catálogo y sus dos progresivas, y nada más»):
/// - Id: para pedir ese tramo otra vez (la ubicación que devuelve el alta lo usa);
/// - Codigo: el que la persona de carga lee en la lista; falta (null) si el tramo llegó incompleto desde QGIS;
/// - Superficie: la palabra del catálogo, no el número con que se guarda;
/// - ProgresivaOrigenKm y ProgresivaDestinoKm: dónde empieza y dónde termina el tramo en la ruta.
/// Lo que no está aquí no sale, aunque la entidad lo tenga.
/// </summary>
public record TramoResponse(
    Guid Id,
    string? Codigo,
    string Superficie,
    decimal ProgresivaOrigenKm,
    decimal ProgresivaDestinoKm);
```

El modelo de lectura, con el mapeo a mano:

```csharp
// src/EJ-N3.16.Tramos.Application/Lectura/TramoDto.cs
using Tramos.Domain;

namespace Tramos.Application.Lectura;

/// <summary>
/// El modelo de lectura del tramo: lo que devuelven las consultas de Application, para que el controlador no
/// reciba la entidad. Se llama «Dto» en el sentido amplio; el contrato público es TramoResponse.
/// </summary>
public record TramoDto(
    Guid Id,
    string? Codigo,
    Superficie Superficie,
    decimal ProgresivaOrigenKm,
    decimal ProgresivaDestinoKm)
{
    /// <summary>El mapeo a mano: una copia campo a campo, que se lee entera y que alguien escribió.</summary>
    public static TramoDto From(Tramo tramo) =>
        new(tramo.Id, tramo.Codigo?.Valor, tramo.Superficie, tramo.ProgresivaOrigenKm, tramo.ProgresivaDestinoKm);
}
```

La consulta por Id, en Application, que lee con el repositorio y entrega el modelo de lectura:

```csharp
// src/EJ-N3.16.Tramos.Application/Lectura/ObtenerTramoPorId.cs
using Tramos.Domain;

namespace Tramos.Application.Lectura;

/// <summary>La Query: pide un tramo por su Id, sin cambiar nada.</summary>
public record ObtenerTramoPorIdQuery(Guid Id);

/// <summary>
/// La consulta por Id. Lee la entidad con el repositorio de siempre y la convierte, a mano, en el modelo de
/// lectura: la entidad no sale de Application.
/// </summary>
public class ObtenerTramoPorIdHandler
{
    private readonly ITramoRepository _repository;

    public ObtenerTramoPorIdHandler(ITramoRepository repository) => _repository = repository;

    public async Task<TramoDto?> Handle(ObtenerTramoPorIdQuery query, CancellationToken ct = default)
    {
        var tramo = await _repository.GetByIdAsync(query.Id, ct);
        return tramo is null ? null : TramoDto.From(tramo);
    }
}
```

El puerto de la lista de los tramos de una ruta, en Application:

```csharp
// src/EJ-N3.16.Tramos.Application/Lectura/IConsultaDeTramos.cs
namespace Tramos.Application.Lectura;

/// <summary>
/// El puerto de la consulta de los tramos de una ruta. Devuelve ya el modelo de lectura: quien lo implementa
/// puede armarlo en la consulta misma (proyección), sin cargar entidades.
/// </summary>
public interface IConsultaDeTramos
{
    Task<IReadOnlyList<TramoDto>> DeLaRutaAsync(string ruta, CancellationToken ct = default);
}
```

La lista, proyectada en la consulta, en Infrastructure:

```csharp
// src/EJ-N3.16.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeTramos.cs
using Microsoft.EntityFrameworkCore;
using Tramos.Application.Lectura;
using Tramos.Infrastructure.Persistence.Configurations;

namespace Tramos.Infrastructure.Persistence.Consultas;

/// <summary>
/// Los tramos de una ruta, proyectados: el Select arma el modelo de lectura en la consulta, así que la base
/// devuelve sólo esas columnas y ninguna entidad llega a existir (no hay nada que seguir ni que devolver por error).
/// </summary>
public class ConsultaDeTramos : IConsultaDeTramos
{
    private readonly TramosDbContext _context;

    public ConsultaDeTramos(TramosDbContext context) => _context = context;

    public async Task<IReadOnlyList<TramoDto>> DeLaRutaAsync(string ruta, CancellationToken ct = default)
    {
        // El diccionario de datos: los códigos se guardan sin espacios y en mayúsculas, así que se buscan igual.
        // Sin esta línea, «rn9999» da una lista vacía aunque el alta lo haya aceptado y guardado como RN9999.
        var codigo = ruta.Trim().ToUpperInvariant();

        return await _context.Tramos
            .Where(t => EF.Property<string?>(t, TramoConfiguration.RutaCodigo) == codigo)
            .OrderBy(t => t.ProgresivaOrigenKm)
            .Select(t => new TramoDto(
                t.Id,
                t.Codigo == null ? null : t.Codigo.Valor,
                t.Superficie,
                t.ProgresivaOrigenKm,
                t.ProgresivaDestinoKm))
            .ToListAsync(ct);
    }
}
```

Y el controlador, que ahora hace las dos traducciones de los bordes:

```csharp
// src/EJ-N3.16.Tramos.WebAPI/Controllers/TramosController.cs
using Microsoft.AspNetCore.Mvc;
using Tramos.Application.AltaDeTramo;
using Tramos.Application.Lectura;
using Tramos.Contracts;
using Tramos.Domain;

namespace Tramos.WebAPI.Controllers;

/// <summary>
/// El controlador del tramo con su contrato: entra un AltaDeTramoRequest, sale un TramoResponse, y en el medio
/// nadie ve la entidad. Cada traducción está escrita a mano, en un solo lugar.
/// </summary>
[ApiController]
[Route("api/tramos")]
public class TramosController : ControllerBase
{
    private readonly AltaDeTramoHandler _alta;
    private readonly ObtenerTramoPorIdHandler _obtener;
    private readonly IConsultaDeTramos _consulta;

    public TramosController(AltaDeTramoHandler alta, ObtenerTramoPorIdHandler obtener, IConsultaDeTramos consulta)
    {
        _alta = alta;
        _obtener = obtener;
        _consulta = consulta;
    }

    /// <summary>POST /api/tramos: el alta, como en EJ-N3.3. El caso de uso valida, guarda y confirma.</summary>
    [HttpPost]
    public async Task<IActionResult> Alta(AltaDeTramoRequest request, CancellationToken ct)
    {
        Guid id;
        try
        {
            id = await _alta.Handle(ACommand(request), ct);
        }
        catch (DomainException ex)
        {
            return Problem(
                title: "El tramo no cumple una regla del alta.",
                detail: ex.Message,
                statusCode: StatusCodes.Status422UnprocessableEntity);
        }

        return CreatedAtAction(nameof(ObtenerPorId), new { id }, null);
    }

    /// <summary>GET /api/tramos/{id}: un tramo. La entidad se convierte en Application (TramoDto.From) y aquí, en Response.</summary>
    [HttpGet("{id:guid}")]
    public async Task<ActionResult<TramoResponse>> ObtenerPorId(Guid id, CancellationToken ct)
    {
        var tramo = await _obtener.Handle(new ObtenerTramoPorIdQuery(id), ct);
        return tramo is null ? NotFound() : Ok(AResponse(tramo));
    }

    /// <summary>GET /api/tramos?ruta=RN9999: los tramos de una ruta, proyectados en la consulta.</summary>
    [HttpGet]
    public async Task<ActionResult<IReadOnlyList<TramoResponse>>> DeLaRuta([FromQuery] string ruta, CancellationToken ct)
    {
        var tramos = await _consulta.DeLaRutaAsync(ruta, ct);
        return Ok(tramos.Select(AResponse).ToList());
    }

    // Entrada: del contrato al Command. Quien llama decide estos cuatro datos; el Id lo pone el sistema.
    // El código puede faltar: el caso de uso lo exige y responde 422.
    private static AltaDeTramoCommand ACommand(AltaDeTramoRequest request) => new(
        request.Codigo ?? "",
        Enum.Parse<Superficie>(request.Superficie!),
        request.ProgresivaOrigenKm!.Value,
        request.ProgresivaDestinoKm!.Value);

    // Salida: del modelo de lectura al contrato. Aquí se decide, campo por campo, qué se publica.
    private static TramoResponse AResponse(TramoDto tramo) => new(
        tramo.Id,
        tramo.Codigo,
        tramo.Superficie.ToString(),
        tramo.ProgresivaOrigenKm,
        tramo.ProgresivaDestinoKm);
}
```

Las dos piezas nuevas se registran en el contenedor: en cada archivo se suma un `using`, junto a los otros, y una línea; lo demás queda como en EJ-N3.3. La consulta por Id, en `Program.cs`, debajo del registro del alta:

```csharp
// src/EJ-N3.16.Tramos.WebAPI/Program.cs
using Tramos.Application.Lectura;
// …
builder.Services.AddScoped<ObtenerTramoPorIdHandler>(); // la consulta por Id, que devuelve el modelo de lectura
```

Y el adaptador de la lista, en `AddInfrastructure`, debajo del de `IUnidadDeTrabajo`:

```csharp
// src/EJ-N3.16.Tramos.Infrastructure/DependencyInjection.cs
using Tramos.Application.Lectura;
// …
        services.AddScoped<IConsultaDeTramos, ConsultaDeTramos>();
```

Las pruebas nuevas están en la carpeta del ejemplo. La compuerta del contrato, el corazón de la prueba (`tests/EJ-N3.16.Tramos.WebAPI.Tests/Api/ContratoDelTramoTests.cs`), es una lista y una comparación:

```csharp
// Cada campo como sale en el JSON (camelCase, lo que hace ASP.NET Core por omisión) y su tipo JSON.
private static readonly string[] CamposDecididos =
[
    "id: String",
    "codigo: String",
    "superficie: String",
    "progresivaOrigenKm: Number",
    "progresivaDestinoKm: Number",
];

// … en la prueba, después del alta y la consulta:
Assert.That(Forma(documento.RootElement), Is.EquivalentTo(CamposDecididos));

/// <summary>Los campos de un objeto JSON, cada uno con su tipo: «nombre: tipo».</summary>
private static string[] Forma(JsonElement objeto) =>
    objeto.EnumerateObject().Select(p => $"{p.Name}: {p.Value.ValueKind}").ToArray();
```

Resultado medido. Con el contrato, la consulta por Id da 200 con cinco campos (paso 4):

```text
< {"id":"59b307d7-8d02-4669-b44d-c76033591357","codigo":"RN99990040","superficie":"Pavimentada","progresivaOrigenKm":20.000,"progresivaDestinoKm":31.500}
```

`GET /api/tramos?ruta=RN9999` devuelve `RN99990020` y `RN99990030`, en orden de progresiva; `?ruta=RH0001`, `[]`; sin `ruta`, 400. Las cuatro pruebas de la compuerta, en verde; todo el ejemplo, 112 pruebas en verde con base (paso 11).

**Las fallas provocadas** (pasos 6 a 9), cada una con un cambio de una línea en el controlador o en la entidad:

| Paso | Qué se cambió | Lo que dijo la compuerta |
| --- | --- | --- |
| 6 | La consulta devuelve `TramoDto` sin traducirlo a `TramoResponse` | en rojo: `Missing (1): < "superficie: String" >`, `Extra (1): < "superficie: Number" >`. Los nombres son los mismos; el tipo, no |
| 7 | La consulta devuelve la entidad, como en EJ-N3.3 | en rojo: `Missing (2): < "codigo: String", "superficie: String" >`, `Extra (4): < "codigo: Object", "estaIncompleto: False", "longitudKm: Number", "superficie: Number" >` |
| 8 | Además, un campo nuevo en `Tramo`: `public decimal CostoInternoPorKm => 1250000m;` | en rojo, y el campo nuevo aparece en `Extra (5)`: `"costoInternoPorKm: Number"` |
| 9 | El mismo campo nuevo, con el controlador del contrato otra vez | en verde: la respuesta tiene los mismos cinco campos y el costo no llega |

El paso 8 responde con una corrida la pregunta «¿qué llega al cliente si agrego un campo a la entidad?»: con la entidad, llega; con el contrato, no. `estaIncompleto: False` es el tipo JSON de un booleano en `false`. El campo nuevo es una propiedad calculada, sin columna: no hizo falta una migración.

**Las dos lecturas, en SQL** (paso 5, con el registro de EF Core). La consulta por Id carga la entidad entera, con las seis columnas de la tabla, y el contexto la sigue; la lista proyectada pide sólo cinco columnas, sin `RutaCodigo` en el `SELECT`, y el contexto no sigue ninguna entidad:

```text
SQL> SELECT t."Id", t."Codigo", t."Superficie", t."ProgresivaOrigenKm", t."ProgresivaDestinoKm"
     FROM "Tramos" AS t
     WHERE t."RutaCodigo" = @codigo
```

El SQL pide sólo la columna `Codigo`, un texto; el `.Valor` que usa la proyección se arma después, en memoria, a partir de ese texto. Eso se deduce del SQL de esta corrida (EF Core 10.0.12 y Npgsql 10.0.3), no de la documentación de EF Core.

**La ruta de la consulta, como la guarda el alta** (paso 10). `?ruta=rn9999` y `?ruta=%20RN9999%20` dan los mismos dos tramos, porque la consulta pasa la ruta a mayúsculas y sin espacios, como dice el diccionario; sin esa línea, `rn9999` y ` RN9999 ` dan una lista vacía aunque los tramos existan: un 200 con `[]`, sin error ni aviso, porque la base compara el texto tal cual (falla provocada, paso 12 de la `SALIDA.md` de EJ-N3.16).

**Lo que la compuerta no ve.** Un campo con el mismo nombre, el mismo tipo JSON y otro significado (metros donde decía kilómetros) pasa. Y fija `"codigo: String"`, aunque `TramoResponse.Codigo` es `string?`: un tramo incompleto, que llegó sin código desde QGIS (C5), saldría con `"codigo": null`, de tipo `Null`, y la pondría en rojo sin que el contrato esté roto. Las pruebas de la compuerta consultan tramos con código, así que ese caso no se corrió (deducido del tipo: SIN VERIFICAR); un proyecto que lo necesite acepta los dos tipos para ese campo. Para eso hace falta el contrato publicado, con su descripción ([U-N3.2](#u-n3-2), EJ-N3.6), o una respuesta de ejemplo completa. La variante con un generador de mapeos es opcional y no se construyó: no hay salida que mostrar.

#### 5. Preguntas guía

- ¿Qué llega al cliente si agrego una columna a la tabla, o una propiedad a la entidad? ¿Cómo lo comprobás sin leer el código?
  *Pista:* el paso 8 de las fallas provocadas, al final de la [parte 4](#t-n3-1-5), y la cuarta pregunta de la parte 2.
- ¿Qué campo del Request decide el usuario y cuál pone el sistema?
  *Pista:* la segunda pregunta de la [parte 2](#t-n3-1-5) y `AltaDeTramoRequest`, en [T-N3.1.2, parte 4](#t-n3-1-2).
- Para cada campo de `TramoResponse`, ¿qué historia lo pide? Si un campo no tiene historia, ¿qué hacés?
  *Pista:* la primera pregunta de la [parte 2](#t-n3-1-5), con la cita de HC-3, y el párrafo de C1 de la parte 3.
- ¿Por qué la compuerta compara el tipo además del nombre? Dá el caso que lo muestra.
  *Pista:* el «Qué no es» de la cuarta pregunta de la [parte 2](#t-n3-1-5) y las fallas provocadas de la parte 4.
- ¿Cuándo proyectarías en la consulta y cuándo cargarías la entidad para copiarla?
  *Pista:* la tercera pregunta de la [parte 2](#t-n3-1-5) y «Las dos lecturas, en SQL», en la parte 4.
- ¿Cuándo no aplica? Cuando no hay un cliente fuera del proceso que dependa del contrato: un guion interno que lee y escribe la misma tabla no necesita un Response propio. Y no hace falta un modelo de lectura en Application si la consulta proyecta directo en Infrastructure y nadie más la usa: es criterio de esta guía mantenerlo, para que el controlador nunca reciba la entidad.
  *Pista:* la primera y la segunda pregunta de la [parte 2](#t-n3-1-5).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `return Ok(tramo);` con la entidad | `return Ok(AResponse(tramo));` con el contrato |
| La superficie sale como `1` | Sale como `"Pavimentada"`, la palabra del catálogo: un enum como número obliga al consumidor a mantener una tabla de equivalencias, y reordenarlo es «un cambio rompiente invisible» (`SER`<!-- etapa 6: SER:L113 -->) |
| El Request trae `Id` y `LongitudKm` | El Request trae sólo lo que decide quien llama; el Id lo pone el sistema y la longitud se calcula |
| Un mapeador automático copia todo lo que coincide por nombre | Una copia escrita a mano, o un `Select` en la consulta |
| La prueba del contrato compara sólo nombres | Compara nombre y tipo JSON |
| El mapeo pone `Superficie = Pavimentada` si viene vacía | El mapeo sólo copia; la falta de superficie la frena el contrato (400) |

**Antipatrones.** Devolver la entidad; pedir en la entrada lo que el usuario no decide (`ARQ`<!-- etapa 6: ARQ:L2157 -->); un mapeador que «publica lo que la entidad tenga» (`SER`<!-- etapa 6: SER:L202 -->); una regla en el mapeo; recibir el Command como cuerpo HTTP, que ata el contrato público al caso de uso interno (`ARQ`<!-- etapa 6: ARQ:L2163 -->).

**Puntos clave.**
- La API publica un contrato propio: entra un Request, sale un Response.
- Cada campo del Response tiene una historia que lo pide.
- Se mapea a mano o proyectando; el mapeo copia, no decide.
- Una prueba que compara nombre y tipo de cada campo es la compuerta del contrato.

#### 7. Anexo

Plantilla comentada del contrato de salida:

```csharp
/// ¿Qué historia pide este contrato, y con qué criterio de aceptación?
public record TramoResponse(
    Guid Id,                     // ¿Para qué lo necesita quien llama? (volver a pedirlo)
    string? Codigo,              // ¿Puede faltar? ¿En qué caso del diccionario?
    string Superficie,           // ¿Sale la palabra del catálogo o el número con que se guarda?
    decimal ProgresivaOrigenKm,  // ¿En qué unidad, y con qué precisión?
    decimal ProgresivaDestinoKm);
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Cada propiedad | ¿Qué historia la pide? Si ninguna, no va |
| Tipo | ¿Cómo sale en JSON: texto, número, booleano, objeto? |
| Nulable | ¿Hay un caso del diccionario en que falte? |
| El mapeo | ¿Dónde está la copia escrita a mano, o el `Select` que lo arma? |
| La prueba | ¿Qué lista de «nombre: tipo» afirma? |

**Lista de verificación.**
- [ ] Ninguna acción devuelve una entidad del dominio.
- [ ] Cada campo del Response nombra su historia.
- [ ] Los enums salen como palabra del catálogo.
- [ ] El mapeo no tiene ningún `if` del negocio.
- [ ] La prueba del contrato compara nombre y tipo, y se pone en rojo con un campo nuevo en la entidad.

**Fuentes.** `ARQ`, L1036, L1155, L2157, L2163 y §7.2 d (L2165-L2176). `SER`, *Serialización y modelos*, Lab-Documentos (público), revisión `19fa5b9`, L113 y L194-L202, https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Serializacion-y-Modelos.md, consultada el 2026-12-09. EJ-N3.16, `Ejemplos/01-Clean/EJ-N3.16-DTO-Y-Mapeo/` y su `SALIDA.md`, pasos 4 a 12, revisión `b2428a1`. `Caso-De-Estudio.md`, §3.2 (HC-3) y §4.3, en `01-Marco-De-Referencia/`.
