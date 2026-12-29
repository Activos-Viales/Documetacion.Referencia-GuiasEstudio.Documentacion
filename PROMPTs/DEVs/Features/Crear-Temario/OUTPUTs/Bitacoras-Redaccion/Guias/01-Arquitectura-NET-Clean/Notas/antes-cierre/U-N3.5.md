<a id="u-n3-5"></a>
## U-N3.5 Secretos y configuración

Marca PPS: esencial (la cadena de conexión: «Contraseñas fuera del repo»<!-- etapa 6: PA:L262 -->) · la clave de firma del token Bearer y su clase de opciones, sin fuente en el Plan

**Qué es.** Desde [U-N3.3](#u-n3-3), la API del caso necesita para arrancar valores que no pueden estar en el repositorio: la contraseña de la base, que viaja dentro de la cadena de conexión; la clave del primer administrador; y las claves con que se cifra la cookie de la sesión. Hasta ahora llegaban como variables de entorno que alguien escribía a mano en cada corrida. Esta unidad decide cuáles de esos valores son secretos, dónde viven en la computadora de desarrollo y dónde fuera de ella, cómo los lee el código sin saber de dónde vienen y cómo se comprueba que un clon del repositorio no trae ninguno. La clave de firma de un token, la otra forma de la credencial ([T-N3.3.2](#t-n3-3-2)), entra como contraste, sin fuente en el Plan.

**Para quién.** El practicante de cualquier perfil, y sobre todo el del perfil C (acceso y trazabilidad), que configura la API del esqueleto. Sirve a las porciones del tramo (E1) y del bacheo (E2), que corren sobre la misma API; a la cuenta propia del técnico (E3), cuya contraseña es otro secreto; y a la demostración en otra computadora (E4), donde el clon llega sin secretos. Los escenarios E1 a E7 y los contextos C1 a C5 están definidos en el marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Sacar del repositorio los secretos de la API del caso, guardarlos en Secret Manager en desarrollo y pasarlos por variables de entorno fuera de él, leer la cadena de conexión con una clase de opciones validada al arrancar, y demostrar con la API corriendo que en «otra computadora» no arranca hasta que le llega la cadena, y entonces sí. Se comprueba con un clon limpio sin secretos que arranca con los valores del entorno, que es el punto 4 de la definición de terminado del Plan de Trabajo de la PPS: «revisada (…), integrada, y el sistema levanta desde cero»<!-- etapa 6: PA:L239 -->. Aquí, con las dos pruebas de los secretos de EJ-N3.14 en verde y los pasos 7.4 y 7.5 de su `SALIDA.md` repetidos ante un compañero (sus órdenes, en [T-N3.5.2, parte 4](#t-n3-5-2)).

**Qué hay que saber antes.**
- [T-N1.10.6](#t-n1-10-6)<!-- etapa 6 --> (guía 1, configuración y opciones): de dónde saca el arranque sus valores, en qué orden de prioridad y qué es el entorno (`Development`, `Production`). Esta unidad parte de ahí.
- [U-N1.3](#u-n1-3)<!-- etapa 6 --> (guía 1, ciclos de vida): las opciones se registran en el contenedor como cualquier servicio.
- [U-N3.3](#u-n3-3) (guía 1, autenticación): la API, las cuentas y la cookie de EJ-N3.9, de la que este ejemplo es copia; y el anillo de claves de la sesión.
- [T-N3.2.4](#t-n3-2-4) (guía 1, el token de prueba): la clave de firma que usa el token de EJ-N3.6.
- [T-N6.1.3](#t-n6-1-3)<!-- etapa 6 --> (complemento de Entorno, secretos y `.gitignore`): qué no entra al repositorio, qué es una variable de entorno y por qué una clave que entró queda en la historia. Esta unidad no lo repite.

**Ejemplo base: EJ-N3.14 (AC, construido).** Atraviesa las tres secciones; cada una lo nombra y usa una parte.
- **Qué demuestra:** dónde viven la contraseña de la base y la clave del primer administrador para que no queden en el repositorio. En desarrollo, en Secret Manager, fuera de la carpeta del proyecto; en un contenedor o en otra computadora, en variables de entorno. El código no sabe de dónde vienen. Si la cadena de conexión no llegó por ningún lado, la API no arranca y el mensaje dice dónde va (medido sin la clave del primer administrador en la configuración; con ella y sin la cadena, ver [T-N3.5.3](#t-n3-5-3), parte 4). Una prueba revisa que ningún archivo de configuración versionado tenga un secreto.
- **Precondiciones:** la carpeta de EJ-N3.9 ([U-N3.3](#u-n3-3)), de la que es copia; el SDK de .NET 10 (`mcr.microsoft.com/dotnet/sdk:10.0.403`) y, para las pruebas con base y los pasos 7.2 a 7.5, `postgis/postgis:18-3.7` (digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, leído con `docker image inspect` el 2026-12-09). Las claves de la corrida se inventaron antes de empezar (la de la base, con `openssl rand`) y se guardaron fuera del repositorio: no aparecen en ninguna captura.
- **Qué suma:** el `UserSecretsId` de la API; la cadena de conexión como clase de opciones (`OpcionesDeLaBase`), validada al arrancar; dos pruebas, una que comprueba que sin la cadena la API no arranca y otra que revisa los `appsettings*.json` de `src/`; y una fábrica de la API para las pruebas que no abren la base. El panel no cambia.
- **Paquetes:** ninguno nuevo. Microsoft Learn ubica la validación en un paquete propio: «The `ValidateDataAnnotations` extension method is defined in the Microsoft.Extensions.Options.DataAnnotations NuGet package» ([Microsoft Learn, *Options pattern - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/options), actualizada el 2026-12-02; en adelante, *Options pattern*). En la API de EJ-N3.14 no hubo que agregarlo: la compilación no pidió ningún paquete (`SALIDA.md`, «Qué se corrió»). Que ese paquete, Secret Manager y las opciones lleguen con el marco de ASP.NET Core que ya usa la API es la lectura de esa medida, no una cita: SIN VERIFICAR.
- **Resultado esperado, medido:** 124 pruebas en verde sin base y 173 con base; tres fallas provocadas: una cadena de conexión en `appsettings.Development.json` (la prueba se pone en rojo y nombra la clave), la misma API fuera de desarrollo y la misma API en «otra computadora» (en las dos, no arranca y dice dónde va la cadena; en ninguna de las dos llegó la clave del primer administrador). Repetidas en la misma máquina después de guardar los secretos (paso 7.1), 3 de las 5 pruebas sin base de la API quedan en rojo ([T-N3.5.3](#t-n3-5-3), parte 4).
- **Dónde:** `Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo/`, con su `README.md` y su `SALIDA.md` (corrida del 2026-12-09), en la revisión `aa7a889`.

**Temas.** [T-N3.5.1 Qué es un secreto](#t-n3-5-1) · [T-N3.5.2 Variables de entorno y Secret Manager](#t-n3-5-2) · [T-N3.5.3 Opciones tipadas](#t-n3-5-3)

<a id="t-n3-5-1"></a>
### T-N3.5.1 Qué es un secreto

Marca PPS: esencial · la parte de los tokens, sin fuente en el Plan · Escenarios: E1, E2, E3, E4, E7 · Ejemplos: EJ-N3.14 (AC, construido; ver la apertura); EJ-N3.8 (E, el «malo»; ver [T-N3.3.2](#t-n3-3-2)); EJ-N3.13 (Ext pendiente; sin fuente en el Plan)

#### 1. Resumen ejecutivo

**Qué se aprende.** A reconocer, entre los valores que la aplicación necesita para arrancar, cuáles son secretos, y a comprobar que el repositorio no trae ninguno.

**Qué se necesita.** [T-N1.10.6](#t-n1-10-6)<!-- etapa 6 --> (la configuración y sus fuentes) y [U-N3.3](#u-n3-3) (las cuentas y la cookie de EJ-N3.9).

La API del caso no arranca sólo con su código: necesita la dirección de la base y su contraseña, el usuario y la clave del primer administrador, la carpeta donde guarda las claves de la sesión. Todos son configuración, y todos cambian de una computadora a otra. Pero no todos se pueden publicar. La diferencia no está en cuánto cambian, sino en qué gana quien los lee. Esta sección da la pregunta que separa unos de otros, el inventario de los secretos del caso y la prueba que convierte «contraseñas fuera del repo» en algo que se comprueba.

#### 2. Definición

**¿Qué dato, si se filtra, permite fabricar tokens válidos o entrar a la base?**

**Respuesta: un secreto: un valor que le da a quien lo conoce un acceso que el sistema reserva para otros.**

Resuelve qué valores no pueden viajar con el código. Microsoft lo dice sin matices: «Never store passwords or other sensitive data in source code or configuration files» ([Microsoft Learn, *Safe storage of app secrets in development*](https://learn.microsoft.com/en-us/aspnet/core/security/app-secrets?view=aspnetcore-10.0), actualizada el 2026-12-04; en adelante, *App secrets*). En el caso hay cuatro, y cada uno abre algo distinto:
- **La contraseña de la base,** dentro de la cadena de conexión (el texto con el servidor, la base, el usuario y la contraseña con que la API se conecta). Quien la tiene entra a la base directamente, sin pasar por la API ni por sus niveles.
- **La clave del primer administrador.** Quien la tiene ingresa al panel con esa cuenta.
- **El anillo de claves de la sesión** ([T-N3.3.2](#t-n3-3-2)). Con él se cifra la cookie; quien lo tiene puede fabricar una cookie que la API acepte. Lo dice el comentario de `Program.cs` de EJ-N3.9 y EJ-N3.14 («quien tiene las claves puede fabricar una sesión»): es criterio del ejemplo, que se sigue de cómo funciona la cookie, y no se midió fabricando una.
- **La clave de firma de un token** (sin fuente en el Plan: el panel del caso no usa tokens). En EJ-N3.6 la prueba firma sus propios tokens con la clave que conoce, y la API los acepta; un token firmado con otra clave da 401, «The signature key was not found» ([T-N3.3.2](#t-n3-3-2), parte 4). Eso es «fabricar tokens válidos»: no hace falta robar un token, alcanza con la clave.

**Qué no es:** cualquier valor que cambia entre computadoras. La dirección de la API que usa el panel (`Api:Direccion`), los niveles de registro, el nombre de usuario del administrador o el `UserSecretsId` del proyecto cambian o configuran, pero leerlos no le da acceso a nadie: pueden ir en `appsettings.json`, versionado. Tampoco es lo mismo que una clave débil: una clave larga y aleatoria sigue siendo un secreto, y una clave fácil de recordar ni siquiera sirve como clave de firma: «human-memorizable passwords MUST NOT be directly used as the key to a keyed-MAC algorithm such as "HS256"» ([RFC 8725, *JSON Web Token Best Current Practices*, §3.5](https://www.rfc-editor.org/rfc/rfc8725.html#section-3.5), febrero de 2020). HS256 es el algoritmo de firma con clave compartida que usa el token de prueba de EJ-N3.6.

**¿Cómo se comprueba que lo que baja otra computadora no trae ninguno de esos valores?**

**Respuesta: revisando el clon limpio con una prueba que falla si algún archivo de configuración versionado tiene un secreto, y buscando las claves reales en la carpeta.**

Un **clon limpio** es el repositorio tal como lo baja una computadora que nunca lo tuvo: sólo lo que está en sus commits, sin los archivos que cada uno genera o guarda en su máquina. Resuelve que el criterio del Plan de Trabajo de la PPS, «Contraseñas fuera del repo»<!-- etapa 6: PA:L262 -->, sea algo que se comprueba y no una promesa: en EJ-N3.14, la prueba `Ningun_appsettings_de_src_tiene_secretos` recorre los `appsettings*.json` de `src/`, los aplana con «:» entre secciones, como los lee la configuración, y falla si una clave nombra `ConnectionStrings`, `Clave`, `Password` o `Secret`, o si un valor contiene `Password=` (su código está en [T-N3.5.2](#t-n3-5-2), donde se la ve fallar). **Qué no es:** un buscador de secretos completo. La prueba mira sólo los archivos de configuración de `src/`; una constante en el código C#, como la de EJ-N3.8, no la ve (lectura del código de la prueba). Por eso la revisión se completa buscando cada clave real en la carpeta (paso 7.1 de EJ-N3.14). Tampoco es `.gitignore`: `.gitignore` evita que un archivo entre, y no dice nada de lo que ya está escrito en un archivo que sí entra ([T-N6.1.3](#t-n6-1-3)<!-- etapa 6 -->).

Términos de apoyo: secreto, cadena de conexión, clon limpio, anillo de claves (ya definido en [T-N3.3.2](#t-n3-3-2)), clave de firma.

El artefacto de esta sección es el inventario de los secretos del caso: qué valor, qué acceso da y quién lo genera. La pregunta siguiente lo usa: ¿dónde vive cada uno, si no es en el repositorio? ([T-N3.5.2](#t-n3-5-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La API del alta del tramo necesita la contraseña de la base y el anillo de claves; el panel sólo necesita la dirección de la API y la ruta del anillo, que no son secretas | C2: panel web; los secretos están en el servidor, nunca en el navegador |
| E2 | El alta del bacheo corre sobre la misma API: no suma secretos | — |
| E3 | La cuenta propia del técnico en la base ([T-N2.2.2](#t-n2-2-2)<!-- etapa 6 -->) tiene su contraseña: es un secreto de la misma clase, que tampoco entra al repositorio | C3: Bloques 1 y 2 |
| E4 | En otra computadora, el clon no trae ningún secreto: quien demuestra los pone en su máquina antes de arrancar ([T-N3.5.2](#t-n3-5-2)) | C3: el compromiso |
| E5, E6 | No aplica: son extensiones opcionales y no agregan secretos a la API del compromiso. La credencial en una app MAUI es de la guía 7 ([T-N13.6.5](#t-n13-6-5)<!-- etapa 6 -->) | — |
| E7 | Antes de escribir código, el inventario de secretos entra como criterio de la tarea o de la especificación | C1: ver el párrafo siguiente |

En C1 cambia dónde se escribe el criterio, no el inventario. Con el desarrollo tradicional (B), la tarea «sacar los secretos del repositorio» lleva como criterio de aceptación la evaluación de esta unidad, un clon limpio sin secretos que arranca. Con SDD (C), el requisito «Contraseñas fuera del repo» va a la especificación, y la verificación revisa un clon limpio que levanta desde cero, el punto 4 de la definición de terminado (criterio de esta guía)<!-- etapa 6: PA:L239 -->.

#### 4. Ejemplos concretos

**EJ-N3.14 (AC; ver la apertura).** Lo que usa esta sección: el inventario y la búsqueda de las claves. El inventario está en el `README.md` del ejemplo y se copia tal cual:

| Valor | ¿Secreto? | Dónde vive |
| --- | --- | --- |
| `ConnectionStrings:Tramos` (lleva la contraseña de la base) | sí | Secret Manager en desarrollo; `ConnectionStrings__Tramos` en el contenedor |
| `AdministradorInicial:Clave` | sí | Secret Manager en desarrollo; `AdministradorInicial__Clave` en el contenedor |
| el contenido del directorio de claves de la sesión (quien lo tiene puede fabricar una sesión) | sí | fuera del repositorio; su ruta, `Sesion__DirectorioDeClaves`, no es secreta |
| `AdministradorInicial:Usuario`, `Api:Direccion`, los niveles de registro | no | pueden ir en `appsettings.json` |

Después de guardar las claves en Secret Manager (paso 7.1, que se ve entero en [T-N3.5.2](#t-n3-5-2)), se buscó cada clave real en la carpeta del ejemplo. `grep` devuelve 1 cuando no encuentra nada:

```text
$ find . -name secrets.json
rc=0 (ninguno en la carpeta del ejemplo)
$ grep -rlF "$CLAVE_BASE" . ; grep -rlF "$CLAVE_ADMIN" .
rc=1 y 1 (1 = ningún archivo de la carpeta tiene la clave)
```

Las claves de la corrida se inventaron antes de empezar, la de la base con `openssl rand -base64 18` (`SALIDA.md`, «Qué se corrió»). No son ILUSTRATIVAS ni se muestran: son secretos de esa corrida y se tapan en toda la salida.

**EJ-N3.8 (E, el «malo»; ver [T-N3.3.2](#t-n3-3-2)).** Lo que usa esta sección: dónde está la credencial. En el laboratorio público [Lab-E2E.WebBlazor, en `1f02f40`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/tree/1f02f402054f8b256489e875e10879852dcfc16d), el usuario y la clave admitidos son dos constantes del código; su salida, en `Ejemplos/01-Clean/EJ-N3.8-Credencial-Fija-De-Laboratorio/SALIDA.md`, paso 1:

```text
$ grep -n Admitido src/WebBlazor.Login/Services/IdentityService.cs
18:    private const string IdentificadorAdmitido = "admin";
19:    private const string SecretoAdmitido = "admin";
30:        if (!string.Equals(identificador, IdentificadorAdmitido, StringComparison.Ordinal)
31:            || !string.Equals(secreto, SecretoAdmitido, StringComparison.Ordinal))
[rc=0]
```

Es un laboratorio, y lo dice: una sola credencial fija para mostrar el ingreso. Como modelo para el caso es el «malo»: quien lee el repositorio público ingresa. Y la prueba de EJ-N3.14 no lo detectaría, porque no lee código C#: hace falta la búsqueda del paso 7.1 o la revisión de un compañero.

**EJ-N3.13 (Ext pendiente; nivel: sin fuente en el Plan; ruta y revisión: A CONSTRUIR, al publicarse).** Todavía no está publicado en el repositorio público del laboratorio Lab-Documentos, así que nada de lo que sigue se puede comprobar hoy: queda SIN VERIFICAR para el lector hasta que se publique. Tal como se lo describe aquí, es la misma solución `RestApiJwt` de EJ-N3.7 ([T-N3.3.2](#t-n3-3-2)): un servicio que emite tokens y una API que los valida, con la clave de firma en el `appsettings.json` de cada uno, marcada con el prefijo `SOLO-DESARROLLO-…` para que nadie la tome por buena. Se cita para ver qué se simplifica en un laboratorio y qué no: la clave queda en un archivo versionado, pero con una marca que avisa, y las dos aplicaciones se niegan a arrancar si falta o es corta ([T-N3.5.3](#t-n3-5-3)). En el caso, la marca no alcanza: la clave sale del archivo.

#### 5. Preguntas guía

- ¿Qué valores de la configuración de la API del caso son secretos, y qué acceso da cada uno? *Pista:* la parte 2, primer bloque, y el inventario de la parte 4.
- Si un compañero pregunta si `Api:Direccion` o el `UserSecretsId` pueden ir al repositorio, ¿qué le pregunta usted al valor para decidir? *Pista:* el «qué no es» del primer bloque.
- ¿Trae algún secreto un clon limpio de su repositorio? ¿Con qué lo comprobó, y qué parte del repositorio no cubre esa comprobación? *Pista:* el segundo bloque de la parte 2 y lo que la prueba no ve de EJ-N3.8.
- ¿Por qué tener la clave de firma alcanza para hacerse pasar por cualquiera, sin robar ningún token? *Pista:* el último punto de la lista de la parte 2 y la salida de EJ-N3.6 en [T-N3.3.2](#t-n3-3-2).
- ¿Cuándo no aplica? Un valor de configuración que no da acceso a nada (una dirección, un nivel de registro, un nombre) no es secreto y puede quedar versionado. *Pista:* la última fila del inventario.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La credencial como constante en el código (EJ-N3.8) o la cadena de conexión con su contraseña en `appsettings.json` | Ningún valor secreto en el código ni en archivos de configuración versionados; el archivo trae sólo lo que no da acceso |
| «Contraseñas fuera del repo» como promesa del equipo | Una prueba que falla si un archivo de configuración versionado tiene un secreto, más la búsqueda de cada clave real en la carpeta |
| Tratar como secreto todo lo que cambia entre computadoras, y esconder la dirección de la API | Separar con una pregunta: ¿qué gana quien lo lee? |
| Una clave de firma fácil de recordar, «porque es de desarrollo» | Una clave aleatoria, generada con una herramienta, distinta en cada máquina |

**Antipatrones.** El valor «de prueba» que se versiona porque «total es local»: termina siendo la clave de todos, y queda en la historia ([T-N6.1.3](#t-n6-1-3)<!-- etapa 6 -->). La misma contraseña en desarrollo y en el servidor: «Production secrets shouldn't be used for development or test» (*App secrets*). Confiar en que el repositorio es privado: el Plan pide las dos cosas, y una no reemplaza a la otra ([T-N6.1.3](#t-n6-1-3)<!-- etapa 6 -->).

**Puntos clave.**
- Secreto es lo que da acceso a quien lo lee, no lo que cambia entre máquinas.
- En el caso hay cuatro: la contraseña de la base, la clave del primer administrador, el anillo de claves de la sesión y, sin fuente en el Plan, la clave de firma de un token.
- Un clon limpio sin secretos se comprueba con una prueba y con una búsqueda; ninguna de las dos sola alcanza.

#### 7. Anexo

**Plantilla comentada: el inventario de secretos.** No tiene archivo propio en la guía; va en el `README.md` del repositorio, como en EJ-N3.14.

| Campo | Pregunta que lo completa |
| --- | --- |
| Valor | ¿Qué clave de la configuración es, escrita con «:» como la lee el código? |
| ¿Secreto? | Si alguien lo lee en el repositorio, ¿qué puede hacer que antes no podía? Si la respuesta es «nada», no es secreto |
| Qué acceso da | ¿A qué entra, o qué fabrica, quien lo tiene: la base, una cuenta, una sesión, un token? |
| Quién lo genera | ¿Lo inventa cada integrante en su máquina, o lo entrega quien administra el servidor? |
| Dónde vive | ¿Dónde está en desarrollo y dónde fuera de él? Lo completa [T-N3.5.2](#t-n3-5-2) |

**Lista de verificación.**
- [ ] Cada valor de los `appsettings*.json` y de las variables que pide el `README.md` está en el inventario, con su respuesta a «¿secreto?».
- [ ] Ningún secreto está en el código ni en un archivo de configuración versionado.
- [ ] La prueba de la configuración versionada está en verde, y la búsqueda de cada clave real en la carpeta no encuentra nada.
- [ ] Ninguna clave de firma es una palabra que se pueda recordar.

**Fuentes.** [Microsoft Learn, *Safe storage of app secrets in development*](https://learn.microsoft.com/en-us/aspnet/core/security/app-secrets?view=aspnetcore-10.0) (actualizada el 2026-12-04; consultada el 2026-12-09); [RFC 8725, *JSON Web Token Best Current Practices*, §3.5](https://www.rfc-editor.org/rfc/rfc8725.html#section-3.5) (consultada el 2026-12-09); [Lab-E2E.WebBlazor, en `1f02f40`](https://github.com/hdcm-dev/Lab-E2E.WebBlazor/tree/1f02f402054f8b256489e875e10879852dcfc16d) (EJ-N3.8); `Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo/README.md` y `SALIDA.md`, `Ejemplos/01-Clean/EJ-N3.8-Credencial-Fija-De-Laboratorio/SALIDA.md` y `Ejemplos/01-Clean/EJ-N3.6-Contrato-OpenAPI/SALIDA.md` (2026-12-09).

<a id="t-n3-5-2"></a>
### T-N3.5.2 Variables de entorno y Secret Manager

Marca PPS: esencial · Escenarios: E1, E2, E4 · Ejemplos: EJ-N3.14 (AC, construido; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A guardar los secretos de la API en Secret Manager mientras se desarrolla, a pasarlos por variables de entorno fuera de la máquina de desarrollo, y a ver qué pasa cuando no llegan.

**Qué se necesita.** El inventario de [T-N3.5.1](#t-n3-5-1); el orden de las fuentes de la configuración y el entorno, de [T-N1.10.6](#t-n1-10-6)<!-- etapa 6 -->; una terminal.

Si el secreto no puede estar en el repositorio, tiene que estar en la computadora donde corre la aplicación, y la aplicación tiene que encontrarlo sin que nadie cambie el código. .NET ofrece dos lugares: Secret Manager, una herramienta de desarrollo que guarda los valores en la carpeta del usuario, y las variables de entorno del proceso, que existen en cualquier computadora y en cualquier contenedor. Esta sección muestra los dos con EJ-N3.14, mide que Secret Manager sólo se lee en desarrollo, y repite lo que le pasa a quien clona el repositorio en otra computadora: la API no arranca hasta que le llega la cadena por variable de entorno.

#### 2. Definición

**¿Dónde vive la clave de firma o la contraseña de la base para que no quede en el repositorio?**

**Respuesta: fuera del árbol del proyecto, en el entorno de quien corre la aplicación: en Secret Manager mientras se desarrolla, y en variables de entorno en un contenedor o en el servidor.**

Resuelve que el mismo código corra en todas las computadoras con valores que no viajan con él. «Environment variables are used to avoid storage of app secrets in code or in local configuration files» (*App secrets*). La configuración de .NET junta esas fuentes con las demás, y la de más prioridad gana ([T-N1.10.6](#t-n1-10-6)<!-- etapa 6 -->): el código pide `ConnectionStrings:Tramos` y no sabe cuál de las fuentes se lo dio. **Qué no es:** `appsettings.json` ni `appsettings.Development.json`. Los dos están en la carpeta del proyecto y se versionan: «Never store secrets in a configuration file such as *appsettings.json*, which might get checked in to a source code repository» (*App secrets*). El nombre «Development» no los saca del repositorio. Tampoco es un archivo `.env` versionado: el `.env` local, que git ignora, es de [T-N6.1.3](#t-n6-1-3)<!-- etapa 6 -->.

```mermaid
flowchart LR
  SM["Secret Manager<br/>secrets.json en la carpeta del usuario<br/>(sólo en Development)"] --> CFG["Configuración<br/>ConnectionStrings:Tramos"]
  ENV["Variable de entorno<br/>ConnectionStrings__Tramos<br/>(cualquier entorno)"] --> CFG
  APP["appsettings*.json<br/>(versionados: sin secretos)"] --> CFG
  CFG --> OPC["OpcionesDeLaBase<br/>validada al arrancar"]
  CFG --> INF["AddInfrastructure<br/>(el contexto de la base)"]
```

El diagrama dice que hay tres orígenes posibles y un solo destino. Si la cadena está en dos fuentes, gana la de más prioridad: la variable de entorno pisa lo que dice Secret Manager, y Secret Manager pisa lo que dicen los `appsettings*.json` ([T-N1.10.6](#t-n1-10-6)<!-- etapa 6 -->). En EJ-N3.14, los archivos versionados no la traen nunca.

**¿Dónde guarda el practicante, en su computadora, los valores que la API necesita mientras desarrolla, sin crear ningún archivo dentro del proyecto?**

**Respuesta: en Secret Manager (`dotnet user-secrets`), que los guarda en un archivo JSON de la carpeta del usuario, en una subcarpeta con el nombre del `UserSecretsId` del proyecto.**

Resuelve tener los secretos a mano al desarrollar sin que estén en el árbol del proyecto: «App secrets are stored in a separate location from the project tree» (*App secrets*). En Linux y macOS, el archivo es `~/.microsoft/usersecrets/<user_secrets_id>/secrets.json`; en Windows, `%APPDATA%\Microsoft\UserSecrets\<user_secrets_id>\secrets.json` (*App secrets*). La orden `dotnet user-secrets init` agrega al `.csproj` el elemento `UserSecretsId`, cuyo texto «is arbitrary, but is unique to the project» (*App secrets*): no es secreto, es el nombre de la carpeta, y se versiona. ASP.NET Core lee ese archivo solo, sin código: `WebApplication.CreateBuilder` «calls the `AddUserSecrets` method when the `EnvironmentName` property is `Development`» (*App secrets*). Medido en EJ-N3.14: con los valores guardados, la API arranca en `Development` (paso 7.3) y no arranca en `Production` en la misma máquina (paso 7.4); y `dotnet ef`, que toma la configuración del proyecto de arranque (`--startup-project`), también los encuentra, sin variable de entorno (paso 7.2). Esa orden no fijó `ASPNETCORE_ENVIRONMENT`; por qué lee igual Secret Manager, si la cita dice «sólo en `Development`», no lo explica la página de EF sobre la creación del contexto en tiempo de diseño: se midió, y el porqué queda SIN VERIFICAR. **Qué no es:** un almacén seguro. «Secret Manager doesn't encrypt the stored secrets and shouldn't be treated as a trusted store. It's for development purposes only» (*App secrets*). Medido: el archivo queda con permisos sólo del usuario (`-rw-------`, paso 7.1), y nada más lo protege.

**¿Cómo le llega un secreto a la API en una computadora donde nadie corrió `dotnet user-secrets`, como un contenedor o el servidor?**

**Respuesta: como una variable de entorno del proceso, con dos guiones bajos donde la clave tiene dos puntos: `ConnectionStrings__Tramos`.**

Resuelve que el valor llegue en cualquier entorno, también en `Production`, sin archivos. La sección anidada se escribe con `__` porque el `:` no anda en todas las terminales: «All platforms support the double underscore (`__`) syntax and automatically replace it with a colon (`:`)» (*App secrets*). Y la variable manda sobre lo anterior: «Environment variables override configuration values for all previously specified configuration sources» (*App secrets*). Medido en EJ-N3.14: en «otra computadora», sin Secret Manager, la API no arranca; con `ConnectionStrings__Tramos` en el entorno, arranca en `Production` y responde igual que en desarrollo (paso 7.5). **Qué no es:** un lugar cifrado. «Environment variables are commonly stored as plain, unencrypted text. If the machine or process is compromised, environment variables are accessible to untrusted parties» (*App secrets*). Tampoco es el almacén de producción que Microsoft recomienda: «Production secrets should be accessed through a controlled means like Azure Key Vault» (*App secrets*). El caso no lo usa. El Plan de Trabajo de la PPS pide código abierto: «Sin excepciones: lenguaje, marco de trabajo y librería de mapa»<!-- etapa 6: PC:L221 -->. Un almacén de secretos de nube no es ninguna de las tres cosas; que quede fuera del compromiso es criterio de esta guía, no una regla del Plan. Cómo pasan las variables a los contenedores, con `compose.yaml`, es del complemento de Entorno ([U-N6.5](#u-n6-5)<!-- etapa 6 -->).

**Si viene de Spring.** Spring Boot resuelve lo mismo con su configuración externa: «Spring Boot lets you externalize your configuration so that you can work with the same application code in different environments. You can use a variety of external configuration sources including Java properties files, YAML files, environment variables, and command-line arguments» ([Spring Boot 4.2.0, *Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html); en adelante, *Externalized Configuration*). `application.properties` ocupa el lugar de `appsettings.json`, y la variable de entorno reemplaza los puntos por guiones bajos: «`SPRING_CONFIG_NAME` instead of `spring.config.name`» (misma página).

Términos de apoyo: Secret Manager, `UserSecretsId`, entorno (`ASPNETCORE_ENVIRONMENT`, ya en [T-N1.10.6](#t-n1-10-6)<!-- etapa 6 -->), variable de entorno (ya en [T-N6.1.3](#t-n6-1-3)<!-- etapa 6 -->).

El artefacto de esta sección es la API del caso con sus secretos fuera del repositorio: en Secret Manager en desarrollo y en variables de entorno fuera de él. La pregunta siguiente lo usa: ¿cómo los lee el código sin saber de cuál de los dos vinieron, y cómo se entera a tiempo de que falta uno? ([T-N3.5.3](#t-n3-5-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | En desarrollo, la API del alta del tramo lee la contraseña de la base desde Secret Manager; el panel no guarda secretos propios | C2: panel web; la ruta del anillo de claves llega por variable de entorno al panel y a la API |
| E2 | El alta del bacheo usa la misma API y los mismos valores | — |
| E3 | No aplica a la API: el técnico se conecta desde QGIS con su cuenta; dónde guarda QGIS esa contraseña no lo mide esta guía (SIN VERIFICAR) | — |
| E4 | En otra computadora no hay Secret Manager: los secretos llegan por variables de entorno, y si falta la cadena, la API no arranca y dice dónde va | C3: el compromiso; el paso a contenedores es de [U-N6.5](#u-n6-5)<!-- etapa 6 --> |
| E5 a E7 | No aplica: no hay API que arranque (E5 y E6 son extensiones opcionales; E7 es la planificación, que usa el inventario de [T-N3.5.1](#t-n3-5-1)) | — |

En C1 no cambia el lugar de los secretos: con B o con C, el código y las órdenes son los mismos. Con C, la especificación nombra las variables que la aplicación espera, sin sus valores (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N3.14 (AC; ver la apertura).** Lo que usa esta sección: el `UserSecretsId`, los secretos en Secret Manager, la prueba de la configuración versionada y los tres arranques (desarrollo, fuera de desarrollo, otra computadora). Todo, desde la carpeta del ejemplo, con la contraseña de la base inventada una vez y guardada fuera del repositorio. Las órdenes son las del `README.md` del ejemplo:

```bash
CLAVE_BASE=$(openssl rand -base64 18)        # una por máquina; no se escribe en ningún archivo del repositorio

dotnet user-secrets set "ConnectionStrings:Tramos" "Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=$CLAVE_BASE" --project src/EJ-N3.14.Tramos.WebAPI
dotnet user-secrets set "AdministradorInicial:Usuario" admin --project src/EJ-N3.14.Tramos.WebAPI
dotnet user-secrets set "AdministradorInicial:Clave" '…' --project src/EJ-N3.14.Tramos.WebAPI   # mayúscula, minúscula, dígito y un signo
dotnet user-secrets list --project src/EJ-N3.14.Tramos.WebAPI

dotnet ef database update --context TramosDbContext --project src/EJ-N3.14.Tramos.Infrastructure --startup-project src/EJ-N3.14.Tramos.WebAPI
dotnet ef database update --context CuentasDbContext --project src/EJ-N3.14.Tramos.Infrastructure --startup-project src/EJ-N3.14.Tramos.WebAPI

Sesion__DirectorioDeClaves=~/claves-tramos dotnet run --project src/EJ-N3.14.Tramos.WebAPI --launch-profile http
```

La base corre en un contenedor con la misma contraseña (`-e POSTGRES_PASSWORD="$CLAVE_BASE"`), como en EJ-N3.9, y el SDK en otro, en la misma red y abierto en la carpeta del ejemplo. Las dos órdenes, desde la raíz del repositorio de guías, copiadas de «Qué se corrió» de `SALIDA.md`; las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña. Si ya generaste la `CLAVE_BASE` arriba, no repitas su primera línea: una clave nueva no abre la base que se creó con la anterior.

```bash
CLAVE_BASE=$(openssl rand -base64 18)     # fuera del repositorio
docker run -d --rm --name ej-n3-14-pg -e POSTGRES_PASSWORD="$CLAVE_BASE" \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

docker run --rm -it --network container:ej-n3-14-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e CLAVE_BASE="$CLAVE_BASE" -e CLAVE_ADMIN='…' \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

docker stop ej-n3-14-pg   # al terminar
```

La contraseña del administrador se escribe donde va `'…'`: la elige quien corre el ejemplo.

En las capturas de los pasos 1 a 7.1, las líneas que empiezan con `$` muestran cada orden sin sus comillas, como las registra `SALIDA.md`; para correrlas, las órdenes con comillas son las del bloque del `README.md`, el primero de esta parte. Los pasos 7.3 a 7.5 se volvieron a tomar con las órdenes escritas tal como se corren, con sus comillas (`SALIDA.md`, corrida 2).

*Paso 1: `dotnet user-secrets init`.* Una sola vez por proyecto. Lo que cambió en el `.csproj` de la API (la herramienta escribe la línea; no se copia a mano):

```text
== 1. dotnet user-secrets init (10:58:26 UTC)
$ dotnet user-secrets init --project src/EJ-N3.14.Tramos.WebAPI
An issue was encountered verifying workloads. For more information, run "dotnet workload update".
Set UserSecretsId to '67b3051b-a8ed-4c55-952e-2cc0f03bbc24' for MSBuild project '/repo/Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo/src/EJ-N3.14.Tramos.WebAPI/EJ-N3.14.Tramos.WebAPI.csproj'.
rc=0
$ diff (el .csproj antes y después)
1c1
< <Project Sdk="Microsoft.NET.Sdk.Web">
---
> ﻿<Project Sdk="Microsoft.NET.Sdk.Web">
30a31
>     <UserSecretsId>67b3051b-a8ed-4c55-952e-2cc0f03bbc24</UserSecretsId>
```

El primer cambio no se ve: la herramienta agregó al principio del archivo la marca BOM, un carácter invisible (`SALIDA.md`, paso 1). La compilación del paso 2 da 0 avisos y 0 errores. Dos líneas que aparecen en varias capturas, empezando por la de arriba, son ruido del contenedor y no del ejemplo (`SALIDA.md`): «An issue was encountered verifying workloads», del SDK, y, en los pasos 7.4 y 7.5, el aviso de Data Protection de que el directorio de claves `/tmp/claves` no persiste fuera del contenedor.

*Paso 7.1: los secretos en Secret Manager.* `list` muestra los valores; en la captura, las dos claves están tapadas. En `ls -l`, el dueño y el grupo del archivo se reemplazaron por «usuario grupo». Con `HOME=/tmp` dentro del contenedor, la carpeta del usuario es `/tmp`:

```text
== 7.1 Los secretos en Secret Manager (10:59:23 UTC)
$ dotnet user-secrets set "ConnectionStrings:Tramos" "Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=$CLAVE_BASE" --project src/EJ-N3.14.Tramos.WebAPI
Successfully saved ConnectionStrings:Tramos to the secret store.
rc=0
$ dotnet user-secrets set "AdministradorInicial:Usuario" admin --project src/EJ-N3.14.Tramos.WebAPI
Successfully saved AdministradorInicial:Usuario to the secret store.
rc=0
$ dotnet user-secrets set "AdministradorInicial:Clave" "$CLAVE_ADMIN" --project src/EJ-N3.14.Tramos.WebAPI
Successfully saved AdministradorInicial:Clave to the secret store.
rc=0
$ dotnet user-secrets list --project src/EJ-N3.14.Tramos.WebAPI
ConnectionStrings:Tramos = Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=‹clave de la base, tapada›
AdministradorInicial:Usuario = admin
AdministradorInicial:Clave = ‹clave del administrador, tapada›
rc=0
$ ls -l ~/.microsoft/usersecrets/67b3051b-a8ed-4c55-952e-2cc0f03bbc24/
total 4
-rw------- 1 usuario grupo 238 Dec  9 10:59 secrets.json
$ find . -name secrets.json
rc=0 (ninguno en la carpeta del ejemplo)
$ grep -rlF "$CLAVE_BASE" . ; grep -rlF "$CLAVE_ADMIN" .
rc=1 y 1 (1 = ningún archivo de la carpeta tiene la clave)
```

*Paso 7.2: las migraciones, con la cadena de Secret Manager.* De cada orden, la orden y sus últimas líneas:

```text
(dotnet tool restore: rc=0)
$ dotnet ef database update --context TramosDbContext --project src/EJ-N3.14.Tramos.Infrastructure --startup-project src/EJ-N3.14.Tramos.WebAPI
Done.
rc=0
$ dotnet ef database update --context CuentasDbContext --project src/EJ-N3.14.Tramos.Infrastructure --startup-project src/EJ-N3.14.Tramos.WebAPI
Applying migration '20261209104149_Cuentas'.
Done.
rc=0
```

*Paso 7.3: la API en desarrollo.* La orden fija el entorno y la dirección, y no pasa la cadena: la toma de Secret Manager. Las tres respuestas, y del registro de la API, la cuenta creada en el primer arranque y el entorno:

```text
$ ASPNETCORE_ENVIRONMENT=Development ASPNETCORE_URLS=http://localhost:5071 Sesion__DirectorioDeClaves=/tmp/claves dotnet run --project src/EJ-N3.14.Tramos.WebAPI --no-launch-profile &
$ curl -i http://localhost:5071/api/cuentas/sesion
HTTP/1.1 401 Unauthorized
Content-Type: application/problem+json; charset=utf-8
Date: Wed, 09 Dec 2026 13:21:14 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"type":"https://tools.ietf.org/html/rfc9110#section-15.5.2","title":"Unauthorized","status":401,"traceId":"00-9c577a89d18452c714e948e7040a945b-ae1ccc5bd2d2b977-00"}
$ curl -i -c /tmp/frasco -H "Content-Type: application/json" -d "{\"usuario\":\"admin\",\"clave\":\"$CLAVE_ADMIN\"}" http://localhost:5071/api/cuentas/ingreso
HTTP/1.1 204 No Content
Date: Wed, 09 Dec 2026 13:21:15 GMT
Server: Kestrel
Cache-Control: no-cache,no-store
Expires: Thu, 01 Jan 1970 00:00:00 GMT
Pragma: no-cache
Set-Cookie: .Tramos.Sesion=‹tapada›; path=/; samesite=lax; httponly

$ curl -i -b /tmp/frasco http://localhost:5071/api/cuentas/sesion
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
Date: Wed, 09 Dec 2026 13:21:15 GMT
Server: Kestrel
Transfer-Encoding: chunked

{"usuario":"admin"}
```

```text
info: Tramos.Cuentas[0]
      Se creó la primera cuenta, «admin».
info: Microsoft.Hosting.Lifetime[0]
      Hosting environment: Development
```

*Paso 7.4, falla provocada: la misma máquina, fuera de desarrollo.* Los valores siguen guardados en Secret Manager; sólo cambia el entorno. Las primeras líneas del registro:

```text
$ ASPNETCORE_ENVIRONMENT=Production ASPNETCORE_URLS=http://localhost:5071 Sesion__DirectorioDeClaves=/tmp/claves dotnet run --project src/EJ-N3.14.Tramos.WebAPI --no-launch-profile > /tmp/api74.log 2>&1
rc=134
--- registro (primeras 20 líneas)
warn: Microsoft.AspNetCore.DataProtection.Repositories.FileSystemXmlRepository[60]
      Storing keys in a directory '/tmp/claves' that may not be persisted outside of the container. Protected data will be unavailable when container is destroyed. For more information go to https://aka.ms/aspnet/dataprotectionwarning
fail: Microsoft.Extensions.Hosting.Internal.Host[11]
      Hosting failed to start
      Microsoft.Extensions.Options.OptionsValidationException: DataAnnotation validation failed for 'OpcionesDeLaBase' members: 'Tramos' with the error: 'Falta la cadena de conexión «Tramos». En desarrollo: dotnet user-secrets set "ConnectionStrings:Tramos" "…" --project src/EJ-N3.14.Tramos.WebAPI. En un contenedor o en el servidor: la variable de entorno ConnectionStrings__Tramos.'.
```

*Paso 7.5, falla provocada y arreglo: otra computadora.* La «otra computadora» es el mismo contenedor con otra carpeta de usuario, donde Secret Manager no tiene nada: lo que ve quien clona el repositorio. Primero en `Development`, sin nada (las primeras líneas del registro):

```text
$ HOME=/tmp/otra-computadora ASPNETCORE_ENVIRONMENT=Development ASPNETCORE_URLS=http://localhost:5071 Sesion__DirectorioDeClaves=/tmp/claves dotnet run --project src/EJ-N3.14.Tramos.WebAPI --no-launch-profile > /tmp/api75a.log 2>&1
rc=134
--- registro (primeras 12 líneas)
An issue was encountered verifying workloads. For more information, run "dotnet workload update".
warn: Microsoft.AspNetCore.DataProtection.Repositories.FileSystemXmlRepository[60]
      Storing keys in a directory '/tmp/claves' that may not be persisted outside of the container. Protected data will be unavailable when container is destroyed. For more information go to https://aka.ms/aspnet/dataprotectionwarning
fail: Microsoft.Extensions.Hosting.Internal.Host[11]
      Hosting failed to start
      Microsoft.Extensions.Options.OptionsValidationException: DataAnnotation validation failed for 'OpcionesDeLaBase' members: 'Tramos' with the error: 'Falta la cadena de conexión «Tramos». En desarrollo: dotnet user-secrets set "ConnectionStrings:Tramos" "…" --project src/EJ-N3.14.Tramos.WebAPI. En un contenedor o en el servidor: la variable de entorno ConnectionStrings__Tramos.'.
```

Después, en `Production`, con la cadena como variable de entorno. Son los mismos tres pedidos del paso 7.3, y sus respuestas sólo cambian en `Date`, en el `traceId` del 401 y en la cookie, tapada: de cada pedido se copia aquí la línea de estado, y el cuerpo del último. La salida entera está en `SALIDA.md`, paso 7.5:

```text
$ HOME=/tmp/otra-computadora ASPNETCORE_ENVIRONMENT=Production ASPNETCORE_URLS=http://localhost:5071 Sesion__DirectorioDeClaves=/tmp/claves ConnectionStrings__Tramos="Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=$CLAVE_BASE" dotnet run --project src/EJ-N3.14.Tramos.WebAPI --no-launch-profile &
$ curl -i http://localhost:5071/api/cuentas/sesion
HTTP/1.1 401 Unauthorized
$ curl -i -c /tmp/frasco2 -H "Content-Type: application/json" -d "{\"usuario\":\"admin\",\"clave\":\"$CLAVE_ADMIN\"}" http://localhost:5071/api/cuentas/ingreso
HTTP/1.1 204 No Content
$ curl -i -b /tmp/frasco2 http://localhost:5071/api/cuentas/sesion
HTTP/1.1 200 OK
{"usuario":"admin"}
```

```text
info: Microsoft.Hosting.Lifetime[0]
      Hosting environment: Production
```

`admin` ya existía en la base desde el paso 7.3, por eso aquí no se pasó su clave inicial (`SALIDA.md`, paso 7.5). El mismo `Program.cs`, sin cambios, leyó la cadena de Secret Manager en 7.3 y de la variable de entorno en 7.5.

*La prueba de la configuración versionada,* `tests/EJ-N3.14.Tramos.WebAPI.Tests/Secretos/ConfiguracionVersionadaTests.cs`, se escribe a mano y va completa:

```csharp
using System.Text.Json;

namespace Tramos.WebAPI.Tests.Secretos;

/// <summary>
/// Lo que entra al repositorio no tiene secretos: ninguna cadena de conexión, clave o contraseña en los archivos de
/// configuración de src/. Es lo que vería quien clona el repositorio en otra computadora. No pide base.
/// </summary>
public class ConfiguracionVersionadaTests
{
    // Las palabras que delatan un secreto en el nombre de una clave de la configuración.
    private static readonly string[] NombresDeSecreto = ["ConnectionStrings", "Clave", "Password", "Secret"];

    [Test]
    public void Ningun_appsettings_de_src_tiene_secretos()
    {
        var archivos = ArchivosDeConfiguracion().ToList();
        var hallazgos = new List<string>();

        foreach (var archivo in archivos)
        {
            using var json = JsonDocument.Parse(File.ReadAllText(archivo.FullName));
            foreach (var (clave, valor) in Aplanar(json.RootElement, ""))
            {
                var nombreDelata = NombresDeSecreto.Any(n => clave.Contains(n, StringComparison.OrdinalIgnoreCase));
                var valorDelata = valor.Contains("Password=", StringComparison.OrdinalIgnoreCase);
                if (nombreDelata || valorDelata)
                    hallazgos.Add($"{Path.GetRelativePath(Raiz().FullName, archivo.FullName)}: {clave}");
            }
        }

        TestContext.Out.WriteLine($"Archivos revisados: {archivos.Count}");
        foreach (var archivo in archivos)
            TestContext.Out.WriteLine($"  {Path.GetRelativePath(Raiz().FullName, archivo.FullName)}");
        foreach (var hallazgo in hallazgos)
            TestContext.Out.WriteLine($"Secreto en la configuración versionada: {hallazgo}");

        Assert.That(archivos, Is.Not.Empty, "no se encontró ningún appsettings en src/");
        Assert.That(hallazgos, Is.Empty);
    }

    /// <summary>Cada valor del JSON con su clave completa, con «:» entre secciones, como la lee la configuración.</summary>
    private static IEnumerable<(string Clave, string Valor)> Aplanar(JsonElement elemento, string prefijo)
    {
        if (elemento.ValueKind == JsonValueKind.Object)
        {
            foreach (var propiedad in elemento.EnumerateObject())
            {
                var clave = prefijo == "" ? propiedad.Name : $"{prefijo}:{propiedad.Name}";
                foreach (var par in Aplanar(propiedad.Value, clave))
                    yield return par;
            }
        }
        else
        {
            yield return (prefijo, elemento.ToString());
        }
    }

    /// <summary>Los appsettings*.json de los proyectos de src/, sin bin ni obj.</summary>
    private static IEnumerable<FileInfo> ArchivosDeConfiguracion() =>
        new DirectoryInfo(Path.Combine(Raiz().FullName, "src"))
            .GetFiles("appsettings*.json", SearchOption.AllDirectories)
            .Where(f => !f.FullName.Contains($"{Path.DirectorySeparatorChar}bin{Path.DirectorySeparatorChar}")
                     && !f.FullName.Contains($"{Path.DirectorySeparatorChar}obj{Path.DirectorySeparatorChar}"))
            .OrderBy(f => f.FullName, StringComparer.Ordinal);

    /// <summary>La carpeta del ejemplo: la primera, subiendo desde la de la prueba, que tiene src/.</summary>
    private static DirectoryInfo Raiz()
    {
        var carpeta = new DirectoryInfo(TestContext.CurrentContext.TestDirectory);
        while (carpeta is not null && !Directory.Exists(Path.Combine(carpeta.FullName, "src")))
            carpeta = carpeta.Parent;
        return carpeta ?? throw new DirectoryNotFoundException("No se encontró src/ subiendo desde la carpeta de la prueba.");
    }
}
```

*Paso 6, falla provocada: una cadena de conexión en `appsettings.Development.json`.* La contraseña `guias` es ILUSTRATIVA y se puso a propósito para la falla; no es la de la corrida. El `diff` muestra el archivo cambiado (todas las líneas aparecen como cambiadas; lo que se agregó son las tres de `ConnectionStrings`), la prueba en rojo nombra el archivo y la clave, y `cp` lo deshace. De la salida de la prueba se copia desde «Archivos revisados» hasta la línea «Failed», y el resumen; donde va «(…)», `SALIDA.md` trae el mensaje del `Assert`, la traza y otra vez la lista de archivos y el hallazgo:

```text
== 6. Falla provocada: una cadena de conexión en appsettings.Development.json (10:59:19 UTC)
$ diff -u (el original) src/EJ-N3.14.Tramos.WebAPI/appsettings.Development.json
--- /tmp/dev.json	2026-12-09 10:59:19.994815006 +0000
+++ src/EJ-N3.14.Tramos.WebAPI/appsettings.Development.json	2026-12-09 10:59:19.994815006 +0000
@@ -1,8 +1,11 @@
-{
-  "Logging": {
-    "LogLevel": {
-      "Default": "Information",
-      "Microsoft.AspNetCore": "Warning"
-    }
-  }
-}
+{
+  "ConnectionStrings": {
+    "Tramos": "Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias"
+  },
+  "Logging": {
+    "LogLevel": {
+      "Default": "Information",
+      "Microsoft.AspNetCore": "Warning"
+    }
+  }
+}
$ dotnet test tests/EJ-N3.14.Tramos.WebAPI.Tests --filter "FullyQualifiedName~ConfiguracionVersionada" --logger "console;verbosity=detailed"
Archivos revisados: 4
  src/EJ-N3.14.Tramos.Panel/appsettings.Development.json
  src/EJ-N3.14.Tramos.Panel/appsettings.json
  src/EJ-N3.14.Tramos.WebAPI/appsettings.Development.json
  src/EJ-N3.14.Tramos.WebAPI/appsettings.json
Secreto en la configuración versionada: src/EJ-N3.14.Tramos.WebAPI/appsettings.Development.json: ConnectionStrings:Tramos
NUnit Adapter 5.0.0.0: Test execution complete
  Failed Ningun_appsettings_de_src_tiene_secretos [28 ms]
(…)
Test Run Failed.
Total tests: 1
     Failed: 1
 Total time: 0.6508 Seconds
rc=1
$ cp (el original) src/EJ-N3.14.Tramos.WebAPI/appsettings.Development.json   # se deshace
```

**Lo que no se midió.** El paso a contenedores con `compose.yaml` y los secretos de Docker (del complemento de Entorno), Azure Key Vault u otro almacén de producción, y Secret Manager en Windows.

#### 5. Preguntas guía

- ¿Dónde está, en su computadora, el archivo de Secret Manager de su API, y qué lo protege? *Pista:* el segundo bloque de la parte 2 y el `ls -l` del paso 7.1.
- Si la API arranca en su máquina y no en la de un compañero que acaba de clonar, ¿qué le falta al compañero, y qué orden lo resuelve sin tocar el código? *Pista:* el paso 7.5 de EJ-N3.14.
- ¿Por qué la misma API, con los valores guardados en Secret Manager, no arranca si `ASPNETCORE_ENVIRONMENT` vale `Production`? *Pista:* la cita de `AddUserSecrets` y el paso 7.4.
- ¿Cómo se escribe como variable de entorno la clave `AdministradorInicial:Clave`? *Pista:* el tercer bloque de la parte 2.
- ¿Cuándo no aplica? Secret Manager no sirve fuera de desarrollo: en un contenedor o en el servidor, los secretos llegan por variables de entorno (o por un almacén de producción, que el caso no usa). *Pista:* el «qué no es» del segundo bloque.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La cadena de conexión en `appsettings.Development.json` «porque es de desarrollo» (paso 6: la prueba la detecta) | La cadena en Secret Manager en desarrollo y en una variable de entorno fuera de él; los archivos versionados no la traen |
| Un `Program.cs` que lee distinto según la máquina (`if` por entorno para buscar la clave) | El mismo `Program.cs` en todas las máquinas: cambia la fuente, no el código (pasos 7.3 y 7.5) |
| Usar Secret Manager en el servidor, o copiar `secrets.json` al contenedor | Variables de entorno en el contenedor; Secret Manager, sólo en la máquina de quien desarrolla |
| `ConnectionStrings:Tramos` como nombre de variable en Bash | `ConnectionStrings__Tramos` |

**Antipatrones.** Escribir el código para que dependa de dónde guarda Secret Manager: «Don't write code that depends on the location or format of data saved with Secret Manager» (*App secrets*). Imprimir la cadena de conexión en el registro «para ver si llegó»: el registro también se copia y se comparte. Pasarse un `secrets.json` entre integrantes para «ahorrar pasos»: cada uno genera su propia contraseña de desarrollo. Los dos, criterio de esta guía.

**Puntos clave.**
- En desarrollo, Secret Manager: fuera del proyecto, sin cifrar, sólo en `Development`.
- Fuera de desarrollo, variables de entorno, con `__` en lugar de `:`.
- El código pide la misma clave en todos lados; la configuración decide de dónde sale.
- Lo versionado no trae secretos, y una prueba lo comprueba.

#### 7. Anexo

**Plantilla comentada: las órdenes de los secretos de un proyecto.** Van en el `README.md` del repositorio, en «Cómo se corre», como en EJ-N3.14.

| Orden | Pregunta que la completa |
| --- | --- |
| `dotnet user-secrets init --project <proyecto>` | ¿Qué proyecto lee los secretos? Se corre una vez; el `UserSecretsId` que escribe se versiona |
| `dotnet user-secrets set "<Seccion>:<Clave>" "<valor>" --project <proyecto>` | ¿Qué clave del inventario de [T-N3.5.1](#t-n3-5-1) es, y de dónde saca cada integrante su valor? |
| `dotnet user-secrets list --project <proyecto>` | ¿Están todos los que pide el inventario? |
| `<Seccion>__<Clave>=<valor>` en el entorno del proceso | ¿Qué variable necesita la aplicación fuera de desarrollo? Se documenta el nombre, nunca el valor |

**Lista de verificación.**
- [ ] El `README.md` nombra cada secreto y la orden que lo guarda en desarrollo, sin su valor.
- [ ] Ningún `appsettings*.json` versionado trae un secreto, y la prueba de la configuración versionada lo comprueba.
- [ ] La aplicación arranca en otra computadora sólo con variables de entorno, sin tocar el código.
- [ ] Nadie usa Secret Manager fuera de su máquina de desarrollo.

**Fuentes.** [*App secrets*](https://learn.microsoft.com/en-us/aspnet/core/security/app-secrets?view=aspnetcore-10.0) (ver [T-N3.5.1](#t-n3-5-1)); [Spring Boot 4.2.0, *Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html) (consultada el 2026-12-09); `Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo/README.md` y `SALIDA.md` (2026-12-09).

<a id="t-n3-5-3"></a>
### T-N3.5.3 Opciones tipadas

Marca PPS: la cadena de conexión, esencial<!-- etapa 6: PA:L262 -->; la clase de opciones de la clave de firma, sin fuente en el Plan · Escenarios: E1, E2, E4 · Ejemplos: EJ-N3.14 (AC, construido; ver la apertura); EJ-N3.13 (Ext pendiente; sin fuente en el Plan; ver [T-N3.5.1](#t-n3-5-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer un grupo de valores de la configuración como una clase, a validarlo al arrancar, y a escribir el mensaje que le dice a quien levanta la aplicación dónde va el valor que falta.

**Qué se necesita.** [T-N3.5.2](#t-n3-5-2) (de dónde sale la cadena) y la registración de servicios de [U-N1.3](#u-n1-3)<!-- etapa 6 -->.

Con los secretos fuera del repositorio aparece un problema nuevo: en una computadora recién clonada falta un valor, y la aplicación tiene que decirlo. Si nadie lo valida, el error sale tarde y lejos, la primera vez que algo usa ese valor. El patrón de opciones reúne los valores de una sección en una clase; su validación al arrancar hace que la aplicación no arranque sin ellos y diga qué falta. Esta sección lo muestra con la cadena de conexión de EJ-N3.14, la parte esencial. La clase de opciones de una clave de firma (`JwtOptions`, en EJ-N3.13) es la misma idea, sin fuente en el Plan.

#### 2. Definición

**¿Cómo lee el código la clave sin saber de dónde viene?**

**Respuesta: con una clase de opciones: una clase con una propiedad por cada clave de una sección de la configuración, que el contenedor completa al arrancar.**

Resuelve dos cosas. El código pide la sección por su nombre y recibe un objeto, sin saber si el valor salió de Secret Manager o de una variable de entorno. Y los valores de una misma sección viajan juntos y con su tipo: «The options pattern uses classes to provide strongly typed access to groups of related settings» ([*Options pattern*](https://learn.microsoft.com/en-us/dotnet/core/extensions/options)). La clase se registra con `AddOptions<T>()` y se enlaza a su sección; quien la necesita la recibe como `IOptions<T>`, que «can later be provided through dependency injection» (*Options pattern*). En EJ-N3.14 la clase es `OpcionesDeLaBase`, con una sola propiedad, `Tramos`, enlazada a la sección `ConnectionStrings`, la misma que lee `GetConnectionString`. La enlaza `BindConfiguration(OpcionesDeLaBase.Seccion)`, que toma la sección por su nombre; la página citada muestra la forma equivalente, `.Bind(builder.Configuration.GetSection(…))`, y `BindConfiguration` no figura en ella: que hace lo mismo está medido en EJ-N3.14 (pasos 5, 7.3 y 7.4), no citado. **Qué no es:** leer `builder.Configuration["ConnectionStrings:Tramos"]` en cada lugar que lo necesita. Eso también lee sin saber de qué fuente salió el valor ([T-N3.5.2](#t-n3-5-2)); lo que no da es lo que suma la clase: el tipo, el grupo de valores que viajan juntos y la validación. Es un texto suelto, que nadie valida y que se escribe distinto en cada archivo. Tampoco es una constante: la clase no guarda el valor, lo recibe (EJ-N3.8, [T-N3.5.1](#t-n3-5-1)).

Una aclaración sobre el ejemplo. En EJ-N3.14, la clase sirve para validar: nadie pide `IOptions<OpcionesDeLaBase>`, y `AddInfrastructure` sigue recibiendo la cadena con `GetConnectionString("Tramos")`, la misma clave. Es el cambio más chico sobre EJ-N3.9 (criterio del ejemplo). Si mañana una clase necesita la cadena, la pide por `IOptions<OpcionesDeLaBase>` y no lee la configuración.

**¿Cuándo se entera quien levanta la API de que falta un valor obligatorio: al arrancar, o recién cuando un pedido lo necesita?**

**Respuesta: al arrancar, si la clase de opciones se valida con sus atributos (`ValidateDataAnnotations`) y esa validación se pide en el arranque (`ValidateOnStart`).**

Resuelve que la falta se vea en el lugar y el momento en que se puede arreglar. `[Required]` es un atributo de `System.ComponentModel.DataAnnotations` que marca una propiedad como obligatoria; `ValidateDataAnnotations` hace que las opciones se validen con esos atributos (*Options pattern*). Pero por omisión la validación ocurre recién cuando alguien pide las opciones: «The validation occurs at runtime, but you can configure it to occur at startup by instead chaining a call to `ValidateOnStart`» (*Options pattern*). Medido en EJ-N3.14: sin la cadena, el arranque se corta con `OptionsValidationException` y el mensaje que escribió el ejemplo en el atributo, que dice dónde va el valor en desarrollo y fuera de él (pasos 5, 7.4 y 7.5). El proceso termina con el código 134 (pasos 7.4 y 7.5); que sea porque la excepción no se captura y aborta el proceso es la lectura que hace `SALIDA.md` («Lo que sirve a quien escribe»), sin medida ni fuente: SIN VERIFICAR. **Qué no es:** la validación de los datos de un pedido, que responde 400 o 422 ([T-N3.1.3](#t-n3-1-3)): aquí no hay pedido, la API ni siquiera escucha. Tampoco es un `try`/`catch` alrededor de la base. En general, sin `ValidateOnStart` la validación espera a que alguien pida las opciones (la cita de arriba). En EJ-N3.14 nadie pide `IOptions<OpcionesDeLaBase>`, así que sin esa línea la clase no se validaría nunca, y la falta de la cadena saldría por otro lado: según el comentario de `AddInfrastructure`, la primera vez que algo pide el contexto de la base, con otro mensaje. No se midió: SIN VERIFICAR.

**Si viene de Spring.** Es la idea de las propiedades tipadas: «Spring Boot provides an alternative method of working with properties that lets strongly typed beans govern and validate the configuration of your application» ([*Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html), «Type-safe Configuration Properties»). `OpcionesDeLaBase` ocupa el lugar de esa clase anotada con `@ConfigurationProperties`, y `[Required]` el de las anotaciones de validación: «Spring Boot attempts to validate `@ConfigurationProperties` classes whenever they are annotated with Spring's `@Validated` annotation» (misma página, «@ConfigurationProperties Validation»). La página no dice si una falla de esa validación impide arrancar, como `ValidateOnStart`: SIN VERIFICAR.

Términos de apoyo: patrón de opciones, `IOptions<T>`, Data Annotations, validación al arrancar.

El artefacto de esta sección es una API que no arranca sin sus secretos y que los recibe de donde estén. Lo usa la demostración en otra computadora ([U-N6.5](#u-n6-5)<!-- etapa 6 -->): la primera señal de que falta un valor es el mensaje del arranque.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La API del alta del tramo no arranca sin la cadena de conexión, y dice dónde va | C2: el panel no cambia en EJ-N3.14 |
| E2 | Igual que E1: misma API | — |
| E4 | En otra computadora, el mensaje del arranque es la instrucción: qué variable falta y con qué nombre | C3: el compromiso |
| E3, E5 a E7 | No aplica: no hay una aplicación .NET del caso que arranque con secretos propios (E3 trabaja desde QGIS; E5 y E6 son extensiones; E7 es planificación) | — |

En C1 no hay diferencia de código. Con C, la especificación puede nombrar qué valores son obligatorios al arrancar, y la clase de opciones los hace cumplir (criterio de esta guía).

#### 4. Ejemplos concretos

**EJ-N3.14 (AC; ver la apertura).** Lo que usa esta sección: la clase de opciones, su registro en `Program.cs`, la prueba del arranque sin secreto y la fábrica de la API para las pruebas que no abren la base.

La clase, `src/EJ-N3.14.Tramos.WebAPI/Configuracion/OpcionesDeLaBase.cs`, completa:

```csharp
using System.ComponentModel.DataAnnotations;

namespace Tramos.WebAPI.Configuracion;

/// <summary>
/// La cadena de conexión, leída como una clase. Program.cs pide que se valide al arrancar: si el secreto no llegó por
/// ningún lado, la API no arranca y el mensaje dice dónde va. El código no sabe de dónde viene el valor: en
/// desarrollo, de Secret Manager; en un contenedor o en el servidor, de una variable de entorno.
/// </summary>
public sealed class OpcionesDeLaBase
{
    /// <summary>La sección de la configuración: «ConnectionStrings», la misma que lee GetConnectionString.</summary>
    public const string Seccion = "ConnectionStrings";

    /// <summary>La cadena de la base del caso. Lleva la contraseña: es un secreto.</summary>
    [Required(ErrorMessage = "Falta la cadena de conexión «Tramos». En desarrollo: "
        + "dotnet user-secrets set \"ConnectionStrings:Tramos\" \"…\" --project src/EJ-N3.14.Tramos.WebAPI. "
        + "En un contenedor o en el servidor: la variable de entorno ConnectionStrings__Tramos.")]
    public string? Tramos { get; set; }
}
```

En `src/EJ-N3.14.Tramos.WebAPI/Program.cs`, el bloque de las líneas 12 a 26. Lo que se suma son las líneas 19 a 26; además, el comentario de las líneas 15 y 16 deja de decir de dónde llega la cadena en desarrollo, y la línea 8 agrega `using Tramos.WebAPI.Configuracion;`. Lo demás del archivo es el de EJ-N3.9, en [U-N3.3](#u-n3-3):

```csharp
// Primera mitad: registrar en el contenedor lo que la aplicación usa.
var builder = WebApplication.CreateBuilder(args);

// La base: la cadena de conexión «Tramos» sale de la configuración, nunca del repositorio. Program.cs no nombra el
// motor: lo elige AddInfrastructure.
builder.Services.AddInfrastructure(builder.Configuration.GetConnectionString("Tramos"));

// La cadena lleva la contraseña de la base: es un secreto. En desarrollo la guarda Secret Manager (dotnet user-secrets,
// en la carpeta del usuario y fuera del proyecto); en un contenedor o en el servidor llega por la variable de entorno
// ConnectionStrings__Tramos. Si no llegó por ningún lado, la API no arranca y dice qué falta (ValidateOnStart), en
// lugar de fallar en el primer pedido que toque la base.
builder.Services.AddOptions<OpcionesDeLaBase>()
    .BindConfiguration(OpcionesDeLaBase.Seccion)
    .ValidateDataAnnotations()
    .ValidateOnStart();
```

La prueba del arranque sin secreto, `tests/EJ-N3.14.Tramos.WebAPI.Tests/Secretos/ArranqueSinSecretoTests.cs`, completa. La cadena vacía tapa la que hubiera en Secret Manager o en una variable de entorno de la máquina; lo que hace falta para que la prueba dé lo mismo en cualquier computadora se ve después del código:

```csharp
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.Extensions.Options;

namespace Tramos.WebAPI.Tests.Secretos;

/// <summary>
/// Sin la cadena de conexión, la API no arranca, y el mensaje dice dónde va. No pide base: falla antes de abrirla.
/// </summary>
public class ArranqueSinSecretoTests
{
    [Test]
    public void Sin_la_cadena_de_conexion_la_API_no_arranca_y_dice_donde_va()
    {
        // Vacía a propósito: tapa lo que hubiera en Secret Manager o en una variable de entorno de esta máquina.
        using var fabrica = new WebApplicationFactory<Program>().WithWebHostBuilder(web =>
            web.UseSetting("ConnectionStrings:Tramos", ""));

        var error = Assert.Catch(() => fabrica.CreateClient());

        // El error de la validación puede venir envuelto: se busca en la cadena de excepciones internas.
        var validacion = Cadena(error).OfType<OptionsValidationException>().FirstOrDefault();
        TestContext.Out.WriteLine($"{validacion?.GetType().Name}: {validacion?.Message}");

        Assert.That(validacion, Is.Not.Null, "se esperaba la validación de las opciones al arrancar");
        Assert.That(validacion!.OptionsType.Name, Is.EqualTo("OpcionesDeLaBase"));
        Assert.That(validacion.Message, Does.Contain("dotnet user-secrets set"));
        Assert.That(validacion.Message, Does.Contain("ConnectionStrings__Tramos"));
    }

    private static IEnumerable<Exception> Cadena(Exception? error)
    {
        for (; error is not null; error = error.InnerException)
            yield return error;
    }
}
```

**Lo que la cadena vacía no tapa.** La prueba arranca la API con `WebApplicationFactory`, y «If the SUT's environment isn't set, the environment defaults to `Development`» ([Microsoft Learn, *Integration tests in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests?view=aspnetcore-10.0), actualizada el 2026-12-03). En `Development` se lee Secret Manager ([T-N3.5.2](#t-n3-5-2)), y ahí el paso 7.1 guarda también `AdministradorInicial`, que la prueba no tapa. Con esa clave, `PrimerAdministrador` consulta la base (`cuentas.Users.Any()`), y lo hace en `Program.cs` antes de `app.Run()`. Los pasos 3 y 5 corrieron sin nada guardado en Secret Manager; repetidos después del paso 7.1, con el mismo `HOME`, dan otra cosa: 3 de las 5 pruebas sin base de la API quedan en rojo, y las tres fallan dentro de `PrimerAdministrador.CrearSiFaltaAsync`, antes de que se validen las opciones. Esta prueba no encuentra el error de la validación («The ConnectionString property has not been initialized», con la cadena vacía), y dos de las que usan `ApiSinBase` no encuentran la base («Name or service not known», `Host=sin-base`) (`SALIDA.md`, paso 7.1b). La prueba da lo mismo en cualquier computadora sólo mientras Secret Manager no tenga `AdministradorInicial`.

Desde que la API valida la cadena al arrancar, las pruebas que no abren la base tampoco arrancan sin ella. `tests/EJ-N3.14.Tramos.WebAPI.Tests/ApiSinBase.cs` les da una que no apunta a ninguna base y no tiene contraseña:

```csharp
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;

namespace Tramos.WebAPI.Tests;

/// <summary>
/// La API dentro del proceso de la prueba, para las pruebas que no abren la base. Desde que la API valida la cadena
/// de conexión al arrancar, sin cadena no arranca: estas pruebas le dan una que apunta a ninguna base. No es un
/// secreto: no tiene contraseña y nadie la abre.
/// </summary>
internal static class ApiSinBase
{
    public const string CadenaSinBase = "Host=sin-base";

    public static WebApplicationFactory<Program> Fabrica() =>
        new WebApplicationFactory<Program>().WithWebHostBuilder(web =>
            web.UseSetting("ConnectionStrings:Tramos", CadenaSinBase));
}
```

Y las pruebas sin base de EJ-N3.9 que creaban la API cambian una línea cada una (`SuperficieTests.cs` y `DocumentoDeLaSesionTests.cs`):

```diff
-        await using var fabrica = new WebApplicationFactory<Program>();
+        await using var fabrica = ApiSinBase.Fabrica();
```

*Paso 5: lo que imprimen las dos pruebas de los secretos.* La orden y, de la prueba del arranque, el error del host:

```text
$ dotnet test tests/EJ-N3.14.Tramos.WebAPI.Tests --no-build --filter "FullyQualifiedName~Tramos.WebAPI.Tests.Secretos" --logger "console;verbosity=detailed"
fail: Microsoft.Extensions.Hosting.Internal.Host[11]
      Hosting failed to start
      Microsoft.Extensions.Options.OptionsValidationException: DataAnnotation validation failed for 'OpcionesDeLaBase' members: 'Tramos' with the error: 'Falta la cadena de conexión «Tramos». En desarrollo: dotnet user-secrets set "ConnectionStrings:Tramos" "…" --project src/EJ-N3.14.Tramos.WebAPI. En un contenedor o en el servidor: la variable de entorno ConnectionStrings__Tramos.'.
```

De la prueba de la configuración versionada, los archivos revisados, y el resumen de las dos:

```text
Archivos revisados: 4
  src/EJ-N3.14.Tramos.Panel/appsettings.Development.json
  src/EJ-N3.14.Tramos.Panel/appsettings.json
  src/EJ-N3.14.Tramos.WebAPI/appsettings.Development.json
  src/EJ-N3.14.Tramos.WebAPI/appsettings.json
Test Run Successful.
Total tests: 2
     Passed: 2
 Total time: 0.7702 Seconds
rc=0
```

Los pasos 7.4 y 7.5, con la API arrancada fuera de desarrollo y en «otra computadora», están en [T-N3.5.2](#t-n3-5-2): el mismo mensaje, ahora en el registro de la API.

**EJ-N3.13 (Ext pendiente; sin fuente en el Plan; ver [T-N3.5.1](#t-n3-5-1)).** Lo que usa esta sección, tal como se lo describe y SIN VERIFICAR hasta que se publique: su clase `JwtOptions` lleva el emisor, la audiencia, la clave de firma y la vida del token, con `[Required]` y, en la clave, `[MinLength(32)]`; y se registra con `AddOptions<JwtOptions>().Bind(…).ValidateDataAnnotations().ValidateOnStart()`, de modo que si falta la clave o es corta, el servicio no arranca. Es la misma forma que `OpcionesDeLaBase`, con una regla más sobre el largo de la clave.

#### 5. Preguntas guía

- ¿Qué valores de su API son obligatorios para arrancar, y cuáles pueden faltar sin que nada se rompa? *Pista:* `AdministradorInicial` en EJ-N3.14 no se valida: si ya hay cuentas, no hace falta (el comentario de `PrimerAdministrador.cs`).
- ¿Qué le dice el mensaje de su validación a quien acaba de clonar el repositorio? ¿Le alcanza para arrancar sin preguntarle a nadie? *Pista:* el `ErrorMessage` de `OpcionesDeLaBase` y el paso 7.5.
- ¿Por qué la prueba del arranque sin secreto pone la cadena vacía en lugar de no ponerla? *Pista:* el comentario de la prueba y el orden de las fuentes de [T-N3.5.2](#t-n3-5-2).
- ¿Qué cambia para las pruebas que no abren la base cuando la API empieza a validar al arrancar? *Pista:* `ApiSinBase.cs`.
- ¿Cuándo no aplica? Un valor optativo, o uno que tiene un valor por omisión razonable, no necesita una clase validada al arrancar; se lee donde se usa. *Pista:* `AdministradorInicial`.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `builder.Configuration["ConnectionStrings:Tramos"]` repetido en varios archivos, sin validar | Una clase de opciones por sección, registrada una vez |
| Validar sólo cuando alguien pide las opciones («The validation occurs at runtime», *Options pattern*): la API arranca sin el valor, y la falta aparece lejos, la primera vez que algo lo usa | `ValidateOnStart`: no arranca, y el error está en el arranque |
| Un mensaje «Value cannot be null» | Un mensaje que dice qué falta y dónde va, en desarrollo y fuera de él (el `ErrorMessage` de EJ-N3.14) |
| El valor del secreto en el mensaje de error o en el registro | El nombre de la clave, nunca su valor |

**Antipatrones.** Criterio de esta guía: validar todo al arrancar, también lo optativo, hace que la aplicación deje de arrancar por un valor que nadie necesitaba; escribir el valor por omisión del secreto en la clase (`public string? Tramos { get; set; } = "Host=…;Password=…";`) vuelve a meter el secreto en el código; y atrapar la excepción del arranque para «arrancar igual» devuelve el error al primer pedido.

**Puntos clave.**
- La clase de opciones reúne una sección, con tipo, sin saber de dónde viene.
- `ValidateDataAnnotations` valida; `ValidateOnStart` lo adelanta al arranque.
- El mensaje del atributo es la primera documentación que lee quien clona.

#### 7. Anexo

**Plantilla comentada: una clase de opciones.** No tiene archivo propio en la guía; se comenta aquí sobre la forma de `OpcionesDeLaBase`.

```csharp
using System.ComponentModel.DataAnnotations;

namespace <Proyecto>.Configuracion;                 // ¿Qué proyecto la lee? El que arranca la aplicación.

public sealed class <Nombre>Opciones                 // ¿Qué grupo de valores reúne? Uno por sección.
{
    public const string Seccion = "<Seccion>";       // ¿Cómo se llama la sección en la configuración?

    [Required(ErrorMessage = "<qué falta y dónde va, en desarrollo y fuera de él>")]
    public string? <Clave> { get; set; }             // ¿Es obligatoria para arrancar? Si no, sin [Required].
}

// En Program.cs:
// builder.Services.AddOptions<<Nombre>Opciones>()
//     .BindConfiguration(<Nombre>Opciones.Seccion)
//     .ValidateDataAnnotations()                     // ¿Se validan los atributos?
//     .ValidateOnStart();                            // ¿Se valida antes de escuchar el primer pedido?
```

**Lista de verificación.**
- [ ] Cada valor obligatorio para arrancar está en una clase de opciones con `[Required]` y un mensaje que dice dónde va.
- [ ] La clase se registra con `ValidateDataAnnotations` y `ValidateOnStart`.
- [ ] Una prueba comprueba que sin el valor la aplicación no arranca, con la cadena vacía para no depender de lo que la máquina tenga en Secret Manager o en su entorno; y se corrió también en una máquina con los secretos de desarrollo guardados.
- [ ] Ni la clase, ni el mensaje, ni el registro tienen el valor de un secreto.

**Fuentes.** [Microsoft Learn, *Options pattern - .NET*](https://learn.microsoft.com/en-us/dotnet/core/extensions/options) (actualizada el 2026-12-02; consultada el 2026-12-09); [Microsoft Learn, *Integration tests in ASP.NET Core*](https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests?view=aspnetcore-10.0) (actualizada el 2026-12-03; consultada el 2026-12-09); [*Externalized Configuration*](https://docs.spring.io/spring-boot/4.2/reference/features/external-config.html) (ver [T-N3.5.2](#t-n3-5-2)); `Ejemplos/01-Clean/EJ-N3.14-Secretos-Fuera-Del-Repo/SALIDA.md` (2026-12-09).
