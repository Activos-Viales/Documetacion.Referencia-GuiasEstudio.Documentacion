<a id="u-n3-7"></a>
## U-N3.7 Lo que no hace falta todavía

Marca PPS: opcional · Escenarios: sin escenario propio · Ejemplos: EJ-N3.7 (Ext pendiente: todavía no está publicado en su fuente; se usa sólo su topología; ver [T-N3.3.2](#t-n3-3-2))

**Qué es.** Al terminar [U-N3.3](#u-n3-3) y [U-N3.4](#u-n3-4), la persona ingresa al panel, la API sabe quién llama y cada nivel hace sólo lo que le toca. Mientras se construye eso van a aparecer otros nombres: OAuth 2.0, OpenID Connect, API key, servidor de autenticación, servicio a servicio, mTLS, BFF y la autenticación en una app de teléfono. Esta unidad no enseña a construir ninguno. Es una tabla para reconocerlos: qué problema resuelve cada uno, con qué pieza de esta guía se confunde y qué tendría que pedir el Plan para que hiciera falta.

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), que ya leyó [U-N3.3](#u-n3-3) y [U-N3.4](#u-n3-4) y quiere ubicar esos nombres cuando los encuentra en la documentación de ASP.NET Core, en un tutorial o en otro proyecto. Es de lectura opcional: el compromiso de 60 h del Plan de Trabajo de la PPS no nombra ninguno de estos mecanismos<!-- etapa 6: PC:L178 --> y ninguna unidad de la guía la tiene como prerrequisito<!-- etapa 6: TR-G1 §1, L39-L40 -->. No tiene escenario propio: ninguno de los escenarios E1 a E7 del marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 -->) usa estos mecanismos, y E5, la carga sin señal, entra por la guía 7 (la fila de MAUI).

**Qué deja.** Completar, para los ocho mecanismos, la tabla «qué problema resuelve / por qué aquí no», con la frase del Plan que haría falta para pedir cada uno, y ubicar en ella la topología de EJ-N3.7. No tiene evaluación en el compromiso de la PPS: el lector se comprueba solo con las preguntas guía del final.

**Qué hay que saber antes.**
- [U-N3.3](#u-n3-3) (guía 1, «Autenticación»), sobre todo [T-N3.3.1](#t-n3-3-1), autenticación frente a autorización, y [T-N3.3.2](#t-n3-3-2), cookie y token Bearer.
- [U-N3.4](#u-n3-4) (guía 1, «Autorización por niveles»): los niveles 1 y 2 como políticas que decide el servidor.
- [U-N3.6](#u-n3-6) (guía 1, «Identidad en la trazabilidad»): el autor sale de la identidad, no del cuerpo del pedido.
- [T-N3.2.4](#t-n3-2-4) (guía 1, «Esquema Bearer en Scalar»): el token de prueba de la API.

**Temas.** Ninguno: la unidad es una sola tabla de reconocimiento, sin secciones (el temario no le asigna temas<!-- etapa 6: ART §5.1.4 -->).

**El criterio que ordena la tabla**

El Plan de Trabajo de la PPS pide, para la seguridad, dos cosas: que los usuarios del panel ingresen «con el sistema de identidad de la plataforma» y que la autorización se haga «en el servidor»<!-- etapa 6: PC:L232 -->; y el compromiso de 60 h entrega «niveles 1 y 2 y fecha y autor desde la aplicación»<!-- etapa 6: PC:L178 -->. Con eso alcanza para el caso: una aplicación (el panel y su API), dos niveles, y un autor que sale de la identidad de quien ingresó (`Caso-De-Estudio.md` §3.2, HC-7 y HC-8). Criterio de esta guía: un mecanismo de seguridad entra cuando el Plan plantea el problema que ese mecanismo resuelve. Por eso cada fila de la tabla termina con la frase que el Plan tendría que decir para pedirlo; si esa frase no está, el mecanismo sólo agrega piezas que hay que configurar, desplegar y probar.

Las palabras que usa la tabla, en una frase cada una:
- **Credencial:** lo que quien llama presenta para probar quién es: una contraseña, una cookie, un token, una clave o un certificado.
- **Token de acceso:** una credencial con vencimiento que un emisor entrega y que una API acepta sin volver a pedir la contraseña.
- **Emisor de tokens** (en OAuth, *authorization server*, servidor de autorización): el programa que comprueba quién es la persona o la aplicación y entrega los tokens.
- **Servidor de recursos** (*resource server*): la API que guarda los datos protegidos y acepta tokens; en el caso, la API del tramo.
- **Cliente:** el programa que llama a la API; en el caso, el panel.
- **Proveedor de identidad:** un servicio, propio o de otra organización, que guarda las cuentas y hace el ingreso por todas las aplicaciones que confían en él.
- **Ingreso único** (*single sign-on*, SSO): ingresar una vez y entrar a varias aplicaciones con la misma cuenta.
- **Certificado:** un archivo firmado que asocia una clave con un nombre; TLS, la capa que cifra HTTPS, lo usa para que una parte pruebe quién es.
- **Delegar:** dejar que un programa actúe en nombre de una persona sin darle la contraseña de esa persona.
- **MAUI** (.NET MAUI): el marco de .NET para escribir una app que se instala en el teléfono; lo enseña la guía 7.
- **ADR** (registro de decisión de arquitectura): un documento corto con una decisión, el problema que la pidió y la alternativa descartada ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->).

**El caso hoy, y dónde entraría cada mecanismo**

Las flechas llenas son lo que el caso construye; las punteadas, dónde aparecería cada mecanismo si el Plan lo pidiera.

```mermaid
flowchart LR
    N[Navegador] -- "cookie del ingreso" --> P["Panel<br/>Blazor Interactive Server"]
    P -- "la identidad de quien ingresó (U-N3.3)" --> A[API del tramo]
    A --> B[("PostgreSQL con PostGIS")]
    Q[QGIS] -- "cuenta propia de la base" --> B
    C["Celular, etapa 5<br/>(app en MAUI)"] -. "pide el token (OAuth 2.0)" .-> E["Emisor de tokens"]
    C -. "token de acceso" .-> A
    S["Otro sistema"] -. "API key, Client Credentials o mTLS" .-> A
    I["Proveedor de identidad externo"] -. "OpenID Connect" .-> P
    W["Panel que corre en el navegador"] -. "cookie de sesión" .-> F["BFF"]
    F -. "token de acceso" .-> A
```

En el caso, el panel pasa por la API: la misma negativa que recibe un usuario de nivel 1 llamando a la API la recibe en el panel (`Caso-De-Estudio.md` §3.2, HC-7). El técnico QGIS no usa la API: trabaja contra la base con su cuenta (`Caso-De-Estudio.md` §6, «Lo que la matriz no cubre»).

**La tabla de reconocimiento**

| Mecanismo | Qué problema resuelve | Qué no es (el vecino de esta guía) | Frase del Plan que haría falta | Por qué en el caso todavía no |
| --- | --- | --- | --- | --- |
| **OAuth 2.0** | Que una aplicación de terceros obtenga un acceso limitado a un servicio HTTP en nombre de una persona, sin recibir su contraseña: «enables a third-party application to obtain limited access to an HTTP service» (RFC 6749, «Abstract»). La guía de organización y estilo de API REST de Lab-Documentos, en su tema «Autenticación y autorización» (`TAUTH` en las fuentes), lo resume así: no es «un mecanismo de autenticación sino un marco de delegación de autorización» (`TAUTH`)<!-- etapa 6: TAUTH L84 --> | No es el ingreso del panel con usuario y contraseña ([U-N3.3](#u-n3-3)) ni los niveles de [U-N3.4](#u-n3-4): allí el servidor decide qué puede hacer una identidad propia; OAuth reparte el permiso de actuar en nombre de otro. Tampoco es «usar un token Bearer»: Bearer es la forma de mandar un token en la cabecera (RFC 6750, según `TAUTH`, L70), y el token de prueba de [T-N3.2.4](#t-n3-2-4) no sale de ningún flujo OAuth | Criterio de esta guía: «una aplicación de otra organización consulta o carga tramos en nombre de un usuario del organismo» | El Plan sólo nombra al panel y a la API, con usuarios del sistema de identidad de la plataforma<!-- etapa 6: PC:L232 -->. No hay una aplicación de terceros que necesite actuar en nombre de nadie |
| **OpenID Connect** (OIDC) | Que una aplicación acepte un ingreso que hizo otro servicio, a menudo de otra organización, y sepa así quién es la persona: es «a simple identity layer on top of the OAuth 2.0 protocol» que permite a los clientes «verify the identity of the End-User based on the authentication performed by an Authorization Server» (OpenID Connect Core 1.0, «Abstract») | No es OAuth 2.0 a secas: OAuth entrega un permiso para la API; OIDC agrega quién es la persona. No es el sistema de identidad de [T-N3.3.3](#t-n3-3-3): en esta guía las cuentas se guardan dentro de la propia aplicación (criterio de esta guía; qué sistema concreto usa está SIN VERIFICAR y lo trata [T-N3.3.3](#t-n3-3-3)) | Criterio de esta guía: «los usuarios ingresan con la cuenta que ya tienen en el organismo, la misma de sus otros sistemas» (ingreso único) | El Plan no lo pide: los usuarios del panel ingresan «con el sistema de identidad de la plataforma»<!-- etapa 6: PC:L232 -->, sin una cuenta de otra organización, y hay una sola aplicación. El nivel 4 se crea en el primer arranque, por datos iniciales (`Caso-De-Estudio.md` §6) |
| **API key** | Que una aplicación se identifique con una cadena que el servidor le entregó: «Identifica a la **aplicación** llamante, no al usuario final» (`TAUTH`)<!-- etapa 6: TAUTH L56 -->. Esa guía la recomienda «solo para acceso de servicio a servicio con permisos gruesos, con rotación prevista desde el diseño» (`TAUTH`)<!-- etapa 6: TAUTH L60 --> | No es la contraseña de una persona ni reemplaza el nivel: con una clave por aplicación, todas las altas llevarían el mismo autor, y HC-8 pide el nombre de cuenta de quien cargó ([U-N3.6](#u-n3-6)) | Criterio de esta guía: «otro sistema del organismo lee los tramos por la API», con permisos de lectura y sin persona detrás | En el compromiso no hay integraciones. QGIS, que es el otro programa que toca los datos, va contra la base con su cuenta y no por la API (`Caso-De-Estudio.md` §6) |
| **Servidor de autenticación independiente** | Sacar la emisión de tokens a un servicio propio, aparte de la aplicación, para que varias aplicaciones de la misma organización confíen en las mismas cuentas: es una decisión de despliegue propia, no un ingreso que hace otro. OAuth lo prevé: «The authorization server may be the same server as the resource server or a separate entity» (RFC 6749, §1.1) | No es separar el código en proyectos: en esta guía el ingreso vive dentro de la aplicación (criterio de esta guía; ver [T-N3.3.3](#t-n3-3-3)). Tampoco es OpenID Connect: aquí las cuentas siguen siendo del organismo, y el servicio lo levanta y lo opera el mismo equipo. Y no basta con poner el emisor en otro programa para tener un proveedor de identidad: ver «Dónde cae EJ-N3.7», más abajo | Criterio de esta guía: «el organismo levanta su propio servicio de cuentas, aparte del panel, para el panel y otras aplicaciones suyas» | Hay una sola aplicación. Un servicio más es una pieza más que levantar desde cero en otra computadora (E4, HC-9) y que tiene que estar en pie para que alguien pueda ingresar (criterio de esta guía) |
| **Servicio a servicio** (Client Credentials) | Que un programa sin persona detrás pida un token con sus propias credenciales, para recursos que le pertenecen: «using only its client credentials […] when the client is requesting access to the protected resources under its control» (RFC 6749, §4.4). «Client Credentials elimina al usuario del cuadro» (`TAUTH`)<!-- etapa 6: TAUTH L105 --> | No es el panel llamando a la API: el panel llama en nombre de la persona que ingresó. Si el panel usara una credencial propia de servicio, la API vería siempre al panel, y el nivel y el autor de cada pedido se perderían (HC-7 y HC-8) | Criterio de esta guía: «un proceso automático importa o exporta tramos todas las noches» | En el compromiso, toda escritura tiene una persona detrás, con su nivel y su nombre como autor (HC-7, HC-8); el Plan no prevé procesos sin persona |
| **mTLS** (TLS mutuo) | Que el servidor también compruebe el certificado del cliente, y así la identidad quede probada antes de que exista el pedido HTTP: «además de que el cliente verifique el certificado del servidor, el servidor verifica el del cliente» (`TAUTH`)<!-- etapa 6: TAUTH L113 --> | No es el HTTPS común, en el que sólo el servidor muestra su certificado. Tampoco identifica a una persona: identifica a un programa o a una máquina | Criterio de esta guía: «la contraparte exige certificados», o pocos servicios conocidos que se hablan entre sí. `TAUTH` (L115) lo ubica allí: «con un número acotado de servicios» y «cuando la contraparte lo exige» | No hay contraparte externa. El costo es operativo y «no es menor: emisión, distribución, rotación y revocación de certificados para cada cliente» (`TAUTH`)<!-- etapa 6: TAUTH L115 --> |
| **BFF** (*Backend for Frontend*) | Que una aplicación que corre en el navegador no guarde tokens: un componente del servidor se encarga de OAuth y de las llamadas a la API, y el navegador sólo lleva una cookie de sesión. La aplicación «relies on a backend component to handle all OAuth responsibilities and API interactions» (RFC 10017, §6.1) | No es, sin más, el «BFF» de diseño de APIs, que la guía de API REST de Lab-Documentos define como «una API diseñada para un cliente concreto» (`TEM-ARQ`, L140): mismo nombre, otro foco. El BFF de OAuth es una forma de ese patrón, centrada en dónde se guardan los tokens. Tampoco es un servidor más delante del panel | Criterio de esta guía: «el panel se escribe como aplicación que corre en el navegador», por ejemplo con Blazor WebAssembly o con React, y llama a una API que pide tokens | El panel es Blazor Interactive Server: su C# corre en el servidor y el navegador sólo mantiene la conexión<!-- etapa 6: PC:L231 -->. En el caso, el panel llama a la API desde el servidor con la cookie de quien ingresó ([U-N3.3](#u-n3-3)): la cookie queda en el navegador, la llamada sale del servidor y no hay token que esconder. La misma guía de API REST, en su tema «Consumo desde Blazor y MAUI» (`TEM-CONSUMO`), lo dice para ese modo cuando sí hay token: «El token de acceso nunca llega al navegador» (L123). Criterio de esta guía: el panel ya tiene la forma que el BFF busca |
| **Autenticación en MAUI** (app de teléfono) | Que una app instalada en el teléfono ingrese, guarde la sesión sin exponer tokens y siga cargando sin señal. La enseña la guía 7, en [T-N13.6.5](#t-n13-6-5)<!-- etapa 6 --> | No es el ingreso del panel ([U-N3.3](#u-n3-3)): la app es otro cliente, con su propio ciclo de entrega: el contenedor por la tienda y el contenido por el canal (ver [U-N13.1](#u-n13-1)<!-- etapa 6 -->) | El Plan ya la anuncia: el panel «no funciona sin conexión → la carga desde el celular (Etapa 5) necesitará otro cliente»<!-- etapa 6: PC:L231 --> | La carga desde el celular queda al final de la hoja de ruta del Plan<!-- etapa 6: PC:L177 -->, fuera de las 60 h<!-- etapa 6: PC:L178 -->. Es la primera fila que dejaría de ser opcional |

Cinco filas son de la misma familia, y conviene saberlo para no contarlas dos veces: OpenID Connect se apoya en OAuth 2.0; Client Credentials es uno de los flujos de OAuth 2.0 (RFC 6749, §4.4); el BFF es una forma de guardar del lado del servidor los tokens de OAuth; y la app de teléfono, en producción, ingresa con OAuth 2.0 (la guía 7 lo trata en [T-N13.6.5](#t-n13-6-5)<!-- etapa 6 -->). Si alguna vez entra una de ellas, lo más probable es que entre la familia.

**Dónde cae EJ-N3.7**

EJ-N3.7 es la solución `RestApiJwt` del laboratorio Lab-Documentos, con tres programas, cada uno en su proceso: `RestApiJwt.Auth`, que comprueba usuario y contraseña y emite los tokens; `RestApiJwt.Api`, la API de productos que los valida; y `RestApiJwt.Client`, una consola que pide el token, llama a la API y lo renueva cuando vence. [T-N3.3.2](#t-n3-3-2) toma de él el token, sus datos (*claims*) y el vencimiento; aquí sólo interesa su topología.

```mermaid
flowchart LR
    C["RestApiJwt.Client<br/>(consola)"] -- "usuario y contraseña" --> AU["RestApiJwt.Auth<br/>emite tokens"]
    AU -- "token de acceso y de renovación" --> C
    C -- "Authorization: Bearer" --> API["RestApiJwt.Api<br/>valida el token"]
    AU -. "la misma clave de firma, en la configuración de los dos" .- API
```

Por su forma, cae en la fila del servidor de autenticación independiente: el emisor está en otro programa que la API. Por su protocolo, no: el emisor expone sus propias direcciones (`/auth/token`, `/auth/refresh`, `/auth/revoke` y `/auth/validate`), no las de OAuth 2.0 ni las de OpenID Connect, y la API valida los tokens con la misma clave de firma que tiene el emisor en su configuración. Criterio de esta guía: es un ejemplo para ver el token por dentro, no un proveedor de identidad; un proveedor de verdad publica sus claves y sus direcciones para que cualquier API confíe en él sin compartir un secreto.

EJ-N3.7 es Ext pendiente: ruta y revisión A CONSTRUIR, al publicarse en el repositorio público del laboratorio. Hasta entonces, lo que esta unidad dice de sus tres programas y de la clave compartida queda SIN VERIFICAR para el lector.

**Preguntas guía**

- (Identificación) Elegí una fila y escribí el problema que resuelve sin nombrar el mecanismo; después, decí si el Plan plantea ese problema.
  *Pista:* la columna «Qué problema resuelve» de «La tabla de reconocimiento», más arriba, y para el Plan, «El criterio que ordena la tabla».
- ¿Qué problema resuelve cada uno, y qué frase del Plan haría falta para pedirlo? Si no podés escribir la frase, el mecanismo es sobreingeniería en este caso.
  *Pista:* las columnas «Frase del Plan que haría falta» y «Por qué en el caso todavía no» de la tabla, con el criterio del párrafo que la ordena.
- ¿Qué ejemplo existente usa uno de estos mecanismos? EJ-N3.7, sólo por su forma: decí en qué fila cae y por qué no es un proveedor de identidad.
  *Pista:* «Dónde cae EJ-N3.7», separando su forma de su protocolo, y la fila del servidor de autenticación independiente.
- ¿Qué pasa con el autor del alta (HC-8) si el panel llama a la API con una API key o con Client Credentials?
  *Pista:* la columna «Qué no es» de las filas API key y Servicio a servicio, y de dónde sale el autor en [U-N3.6](#u-n3-6).
- ¿Cuándo no aplica esta tabla? Cuando la frase aparece. Con la carga desde el celular (etapa 5 del Plan) o con un cliente que necesite tokens propios, el mecanismo deja de ser opcional, y la decisión va en un ADR, el registro de decisión de arquitectura ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->), con el problema observado y la alternativa descartada.
  *Pista:* la fila «Autenticación en MAUI» y el párrafo que sigue a la tabla, sobre las filas de la misma familia.

**Cómo se nota un mecanismo adoptado antes de tiempo**

| Malo | Bueno |
| --- | --- |
| El panel llama a la API con una API key o con una credencial propia de servicio «porque es más simple»: todas las altas quedan con el panel como autor (ILUSTRATIVO) | El panel llama con la identidad de la persona que ingresó ([U-N3.3](#u-n3-3)), y la API toma el autor de esa identidad ([U-N3.6](#u-n3-6)) |
| «Usamos OAuth» porque la API recibe un token Bearer | «La API acepta un token Bearer» y, si alguna vez lo emite un servidor OAuth, se dice cuál y con qué flujo |
| Levantar un proveedor de identidad propio para una aplicación con dos niveles (ILUSTRATIVO) | El sistema de identidad de la plataforma y los niveles como políticas ([U-N3.4](#u-n3-4)); un ADR cuando aparezca la frase del Plan |

**Antipatrones.** Elegir el mecanismo por el nombre y no por el problema; reemplazar la identidad de la persona por la de un programa; sumar un servicio de identidad que hay que levantar desde cero en E4 sin que el Plan lo pida (criterio de esta guía).

**Puntos clave.**
- Cada mecanismo resuelve un problema; si el Plan no lo plantea, sólo queda su costo.
- OAuth 2.0 delega permisos; OpenID Connect dice quién es la persona; Bearer es sólo la forma de mandar el token.
- Una API key o una credencial de servicio identifican a un programa, no a una persona: no sirven para el autor de HC-8.
- El panel en Interactive Server ya guarda la credencial del lado del servidor; el BFF hace falta cuando el cliente corre en el navegador.
- La autenticación en el teléfono es la primera que dejaría de ser opcional, y la enseña la guía 7.

**Fuentes.**
- IETF. (2012, octubre). *The OAuth 2.0 Authorization Framework* (RFC 6749). IETF. «Abstract», §1.1 y §4.4. https://www.rfc-editor.org/rfc/rfc6749.html, consultada el 2026-12-09.
- OpenID Foundation. (2023, 15 de diciembre). *OpenID Connect Core 1.0 incorporating errata set 2*. «Abstract». https://openid.net/specs/openid-connect-core-1_0.html, consultada el 2026-12-09.
- IETF. (2026, agosto). *OAuth 2.0 for Browser-Based Applications* (RFC 10017, BCP 212). §6.1, «Backend for Frontend (BFF)». https://www.rfc-editor.org/rfc/rfc10017.html, consultada el 2026-12-09.
- `TAUTH`, tema «Autenticación y autorización» de la guía de organización y estilo de API REST de Lab-Documentos (público), revisión `19fa5b9`: L56-L60, L70, L84, L105, L113-L115. https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/70-Seguridad-y-Robustez/Autenticacion-y-Autorizacion.md, consultada el 2026-12-09.
- `TEM-CONSUMO`, tema «Consumo desde Blazor y MAUI» de la misma guía (público), revisión `19fa5b9`: L112-L123. https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/80-Implementacion-en-NET/Consumo-desde-Blazor-y-MAUI.md, consultada el 2026-12-09.
- `TEM-ARQ`, tema «Arquitectura y REST» de la misma guía (público), revisión `19fa5b9`: L140. https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Arquitectura/Organizacion-Estilo-Rest-API/95-Transversales/Arquitectura-y-REST.md, consultada el 2026-12-09.
- `Caso-De-Estudio.md`, en `01-Marco-De-Referencia/` del repositorio de guías: §3.2 (HC-7, HC-8, HC-9) y §6.
- Plan de Trabajo de la PPS: el cuerpo (la hoja de ruta, el compromiso de 60 h y la seguridad), citado textual arriba.<!-- etapa 6: PC:L177, L178, L231, L232 -->
