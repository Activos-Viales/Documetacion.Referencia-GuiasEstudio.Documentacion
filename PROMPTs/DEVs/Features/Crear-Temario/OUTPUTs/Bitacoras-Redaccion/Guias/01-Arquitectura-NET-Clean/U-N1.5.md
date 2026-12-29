<a id="u-n1-5"></a>
## U-N1.5 Application: caso de uso y prueba

Marca PPS: esencial (la salvedad de Martin 2017, en T-N1.5.2, opcional)

**Qué es.** La persona de carga quiere dar de alta un tramo (historia HC-2 del caso de estudio). [U-N1.4](#u-n1-4) dejó el `Tramo` con las reglas que valen siempre. Falta el lugar donde vive la intención, «dar de alta», con las reglas que necesitan preguntar afuera del tramo: si la ruta existe y si el código está libre. Falta también una manera de comprobar esas reglas sin levantar la base ni la pantalla. Esta unidad enseña las dos cosas, y después repite la intención con dos entidades, el bacheo sobre un tramo (HC-5). La prueba aparece aquí sólo para mostrar **que** la regla se prueba sin base. **Cómo** se escribe una prueba unitaria y cómo se elige un doble, lo enseña la guía 2, en [U-N5.2](#u-n5-2)<!-- etapa 6 -->.

**Para quién.** El practicante que construye la porción A del compromiso, el tramo con superficie (escenario E1, etapa I2), y después la porción del bacheo con catálogo (E2, etapa I3). Lo hace como persona de carga, con el método tradicional (B) o con SDD (C): el resultado es el mismo (contexto C1). También quien llega con la pregunta «¿Cómo diseño la capa de aplicación?» (CON-1), que entra por aquí.

**Qué deja.** Escribir el caso de uso `AltaDeTramo`, con su command, su handler y sus puertos, y siete pruebas que lo ejercitan sin base; ver una de ellas en rojo al quitar una regla y en verde al reponerla. Se comprueba de dos maneras. Una es reproducir los pasos 2 a 4 de la salida de EJ-N1.13. La otra es el punto 2 de la definición de terminado del Plan de Trabajo de la PPS: «regla en la capa de aplicación con pruebas unitarias»<!-- etapa 6: PA:L239 -->. Ver la prueba en rojo antes que en verde no lo pide esa definición: es criterio de esta guía.

**Qué hay que saber antes.**
- [U-N1.3](#u-n1-3) (esta guía, «Inversión e inyección de dependencias»): la interfaz se declara adentro, la implementación vive afuera y la clase recibe lo que necesita por su constructor.
- [U-N1.4](#u-n1-4) (esta guía, «Domain»): `Tramo`, `CodigoDeTramo`, `Superficie` y `DomainException`, de EJ-N1.12.
- [U-N1.0](#u-n1-0) (esta guía): `record`, `async`/`await` y `Task`.
- Las historias HC-2 y HC-5, con sus criterios: se dan hechas en `Caso-De-Estudio.md` §3.2. Cómo se escriben se aprende en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.
- Correr una orden en una terminal y abrir un contenedor con el SDK: [T-N1.1.2](#t-n1-1-2) y el complemento de Entorno, [U-N6.2](#u-n6-2)<!-- etapa 6 -->.

**Temas.** [T-N1.5.1 Caso de uso, command, query, handler](#t-n1-5-1) · [T-N1.5.2 Repositorio como puerto](#t-n1-5-2) · [T-N1.5.3 Probar la regla sin base](#t-n1-5-3) · [T-N1.5.4 Caso de uso con dos entidades](#t-n1-5-4)

<a id="t-n1-5-1"></a>
### T-N1.5.1 Caso de uso, command, query, handler

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (AC; construido y corrido el 2026-12-09, con `SALIDA.md`)

#### 1. Resumen ejecutivo

**Qué se aprende.** A poner lo que el usuario quiere hacer en clases propias de `Application`: un command con los datos del pedido y un handler con los pasos. Y a decidir qué regla va en el handler y cuál en la entidad.

**Qué se necesita.** [U-N1.3](#u-n1-3), [U-N1.4](#u-n1-4) y la historia HC-2 de `Caso-De-Estudio.md`.

Hasta aquí el tramo sabe qué es verdad de sí mismo: que la progresiva de destino es mayor que la de origen, por ejemplo. Pero nadie dice todavía qué pasa cuando alguien **pide** un alta: dónde se arma el tramo, a quién se le pregunta si la ruta existe, cuándo queda guardado. Si eso se escribe en el endpoint de la API, el panel tiene que repetirlo, y al revés. Esta sección le da a esa intención una clase propia en `Application`, que la API y el panel llaman por igual. El resultado, `AltaDeTramo`, es lo que usan las tres secciones siguientes.

#### 2. Definición

`Application` es el proyecto `Tramos.Application` del esqueleto ([U-N1.2](#u-n1-2), EJ-N1.11). Referencia sólo a `Domain`, y una prueba lo comprueba en cada corrida (`ReferenciasDeApplicationTests`).

**¿Qué quiere hacer el usuario de carga?**

**Respuesta: un caso de uso, una intención concreta del usuario escrita como una unidad de código que orquesta los pasos y les deja las reglas del tramo a las entidades.**

Resuelve dónde vive el «dar de alta un tramo»: en un solo lugar, el mismo para la API y para el panel. Eso pide el Plan de Trabajo de la PPS: «reglas de negocio escritas una vez en el centro, probadas sin base ni pantalla, compartidas por panel y API»<!-- etapa 6: PC:L230 -->. El laboratorio de la guía de arquitectura lo define como «Una intención concreta del usuario o del sistema […] implementada como una unidad de código. Orquesta: obtiene *Entities*, les pide que apliquen sus reglas y guarda el resultado» (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`, §4.1)<!-- etapa 6: ARQ:L1033 -->. Martin le da su lugar en el círculo de los casos de uso: «The software in this layer contains application specific business rules» ([Martin, 2012](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)). **Qué no es:** el endpoint ni la página. Ellos reciben el pedido y llaman al caso de uso, pero no deciden nada: el controlador «traduce entre contrato y mensajes, y delega en los handlers» (`ARQ` §5.1, L1610; [U-N3.1](#u-n3-1)<!-- etapa 6 -->). Tampoco es la entidad. `Tramo.Crear` dice qué es verdad de **todo** tramo, venga de donde venga; el caso de uso dice qué hace falta para **este** pedido.

**¿El pedido cambia algo, o sólo pide datos?**

**Respuesta: si cambia algo es un command; si sólo pide datos, una query. Los dos son mensajes: un `record` con los datos del pedido y nada más.**

Resuelve separar el *qué* se pide del *cómo* se hace. Un `record` es un tipo de C# pensado para llevar datos: se compara por sus valores y no se modifica después de creado ([U-N1.0](#u-n1-0)). El command se nombra con verbo y sustantivo, `AltaDeTramoCommand`, y «Lleva **solo lo que decide quien pide**»: no trae el `Id`, que lo pone `Tramo.Crear` (`ARQ` §4.3)<!-- etapa 6: ARQ L1127 -->. La query del caso es `ObtenerTramoPorIdQuery`, de EJ-N3.16, y se ve en [T-N3.1.5](#t-n3-1-5)<!-- etapa 6 -->. **Qué no es:** CQRS. Usar mensajes command y query sobre el mismo modelo no es separar un modelo de escritura de otro de lectura: «Llamar CQRS a eso induce a creer que se adoptó un patrón que no se adoptó» (`ARQ` §4.8)<!-- etapa 6: ARQ L1359 -->.

**¿Qué clase recibe ese mensaje y ejecuta sus pasos, y con qué ayuda?**

**Respuesta: el handler, que recibe sus dependencias por el constructor y tiene un único método público, `Handle`.**

Resuelve quién hace el trabajo: el handler busca, pregunta, delega en las entidades, guarda y devuelve. Lo crea el contenedor de dependencias, no quien pide ([U-N1.10](#u-n1-10)). **Qué no es:** un servicio con muchas operaciones. «un Handler es un método del servicio convertido en clase» (`ARQ` §4.3)<!-- etapa 6: ARQ L1156 -->. Tampoco necesita una biblioteca mediadora como MediatR: «Un handler es una clase que el contenedor de dependencias inyecta; una biblioteca mediadora es opcional» (`ARQ` §4.9)<!-- etapa 6: ARQ L1369 -->.

**Qué regla va en el handler.** El laboratorio dice que el handler «No decide reglas; orquesta» (`ARQ` §4.1). Pero hay reglas que el tramo no puede verificar solo, porque piden datos que no tiene: ¿existe la ruta `RN9999`?, ¿hay otro tramo con este código? Esas son del alta, y van en el handler, que pregunta por un puerto ([T-N1.5.2](#t-n1-5-2)). El laboratorio lo hace igual con su extensión 2a, «La única regla que el *Use Case* decide: la que necesita un identificador de afuera» (`ARQ` §4.10)<!-- etapa 6: ARQ L1505 -->. Las reglas que sólo piden los datos del tramo (progresivas, superficie, precisión) siguen en `Tramo.Crear`. Hay un caso fino: el código del tramo. Desde la aplicación es obligatorio, pero un tramo cargado desde QGIS puede no tenerlo y existe igual, «incompleto» ([T-N1.4.3](#t-n1-4-3)). Por eso `Tramo.Crear` acepta un código nulo y es el alta la que lo exige, llamando a `CodigoDeTramo.Crear`.

```mermaid
flowchart LR
  P["API o panel"] -->|"arma el command"| C["AltaDeTramoCommand<br/>(datos)"]
  C --> H["AltaDeTramoHandler<br/>(pasos)"]
  H -->|"Crear: reglas del tramo"| T["Tramo<br/>(Domain)"]
  H -->|"¿existe la ruta?"| R1["IConsultaDeRutas"]
  H -->|"¿código libre? guardar"| R2["ITramoRepository"]
  H -->|"confirmar una vez"| U["IUnidadDeTrabajo"]
```

El artefacto que deja esta sección es un handler que pregunta, guarda y confirma, y no sabe qué base hay detrás. Eso abre la pregunta siguiente, que es la de [T-N1.3.1](#t-n1-3-1): ¿cómo guarda el dominio un tramo si no puede nombrar la base? ([T-N1.5.2](#t-n1-5-2)).

#### 3. Aplicación por escenario

Los escenarios (E1 a E7) y los contextos (C1 a C5) de estas tablas son los del marco de referencia: [escenarios](#mr-escenarios) y [contextos](#mr-contextos).

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | `AltaDeTramo` es el alta del tramo con superficie: HC-2 entera, salvo la consulta | C4: la superficie entra en el command y la valida `Tramo.Crear`. C5: desde la aplicación el código es obligatorio; el tramo incompleto sólo llega desde QGIS |
| E2 | El alta del bacheo es otro caso de uso con la misma forma, sobre un tramo que ya existe ([T-N1.5.4](#t-n1-5-4)) | — |
| E3 | QGIS escribe directo en la base y **no pasa por el caso de uso**: sus reglas no lo alcanzan. Por eso parte de las reglas vive también en la base ([T-N1.4.3](#t-n1-4-3)) | C5: el tramo incompleto |
| E4 | El caso de uso viaja en el repositorio y sus pruebas corren en otra computadora sin base | — |
| E5, E6 | No aplica: son de la extensión opcional y no tienen caso de uso en el compromiso | — |
| E7 | Cada historia «dado, cuando, entonces» se vuelve un caso de uso, y cada criterio, una regla del alta o de la entidad | C1, abajo |

En C1, la arquitectura y el resultado son los mismos. Con B, el practicante parte la historia en tareas por capa y escribe el command y el handler. Con C, la historia se vuelve una especificación con criterios, y el código lo propone un asistente. El caso de uso tiene que quedar igual de delgado en los dos (el temario de las guías)<!-- etapa 6: ART §3.2 -->. La comparación es EJ-N1.16 ([T-N1.5.4](#t-n1-5-4)).

#### 4. Ejemplos concretos

**EJ-N1.13 (AC; construido y corrido el 2026-12-09).** Demuestra el caso de uso `AltaDeTramo`. Recibe un command, pregunta por puertos si la ruta existe y si el código está libre, crea el tramo con sus reglas, lo guarda y confirma una sola vez. Precondiciones: Docker con la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`, o el SDK que fija `global.json` (10.0.403); red para el primer restore; el repositorio de guías clonado. Resultado esperado: compila con 0 avisos y 0 errores, y las 32 pruebas de la solución pasan. Dónde: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`, con `README.md` y `SALIDA.md` (corrida del 2026-12-09, 03:27)<!-- etapa 6: sumar la revisión publicada del repositorio de guías (fase 1165) -->. Los datos son los del conjunto de ejemplo del caso: las rutas `RN9999`, `RN9998` y `RH0001` existen, `RN1234` no. Son ILUSTRATIVO.

La carpeta es la solución completa en este paso: una copia de EJ-N1.12 a la que se suma el alta, sólo en `Application` y en sus pruebas. Los dos archivos de esta sección se escriben a mano:

```csharp
// src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoCommand.cs
using Tramos.Domain;

namespace Tramos.Application.AltaDeTramo;

/// <summary>Lo que la persona de carga quiere hacer: dar de alta un tramo, con estos datos.</summary>
public record AltaDeTramoCommand(
    string Codigo,
    Superficie Superficie,
    decimal ProgresivaOrigenKm,
    decimal ProgresivaDestinoKm);
```

```csharp
// src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs
using Tramos.Domain;

namespace Tramos.Application.AltaDeTramo;

/// <summary>
/// El caso de uso del alta de un tramo desde la aplicación (escenario E1).
/// Las reglas que hacen que un tramo pueda existir están en Tramo.Crear; aquí van las del alta.
/// </summary>
public class AltaDeTramoHandler
{
    private readonly ITramoRepository _repository;
    private readonly IConsultaDeRutas _rutas;
    private readonly IUnidadDeTrabajo _unidadDeTrabajo;

    public AltaDeTramoHandler(ITramoRepository repository, IConsultaDeRutas rutas, IUnidadDeTrabajo unidadDeTrabajo)
    {
        _repository = repository;
        _rutas = rutas;
        _unidadDeTrabajo = unidadDeTrabajo;
    }

    public async Task<Guid> Handle(AltaDeTramoCommand command, CancellationToken ct = default)
    {
        // Desde la aplicación el código es obligatorio: un tramo incompleto sólo llega desde QGIS.
        var codigo = CodigoDeTramo.Crear(command.Codigo);

        // Regla del alta: el tramo pertenece a una ruta que ya existe. Se le pregunta al puerto, no a la base.
        if (!await _rutas.ExisteAsync(codigo.Ruta, ct))
            throw new DomainException($"La ruta {codigo.Ruta} no existe.");

        // Regla del alta: dos tramos no comparten código. Se le pregunta al puerto, no a la base.
        if (await _repository.ExistsByCodigoAsync(codigo, ct))
            throw new DomainException($"Ya existe un tramo con el código {codigo}.");

        var tramo = Tramo.Crear(codigo, command.Superficie, command.ProgresivaOrigenKm, command.ProgresivaDestinoKm);
        await _repository.AddAsync(tramo, ct);

        // Todas las reglas pasaron: el caso de uso confirma el alta, una sola vez.
        await _unidadDeTrabajo.ConfirmarAsync(ct);
        return tramo.Id;
    }
}
```

`CancellationToken` es el aviso con el que quien llama puede cancelar una espera larga; el handler sólo lo pasa a los puertos. Los tres puertos se escriben en [T-N1.5.2](#t-n1-5-2) y las pruebas, en [T-N1.5.3](#t-n1-5-3). Para correrlo, desde la raíz del repositorio de guías se abre el contenedor y adentro se compila y se prueba (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
dotnet build EJ-N1.13-Alta-De-Tramo.slnx
dotnet test EJ-N1.13-Alta-De-Tramo.slnx --no-build
```

La salida capturada (`SALIDA.md`, pasos 1 y 2): el build termina con `Build succeeded.`, `0 Warning(s)` y `0 Error(s)`. Las pruebas pasan por proyecto: `Passed: 8` en `Tramos.Application.Tests.dll`, `21` en Domain, `1` en Infrastructure y `2` en WebAPI, con código de salida 0. Las duraciones en milisegundos cambian de una computadora a otra.

**Qué pasa cuando la regla no está en el caso de uso.** EJ-N3.3, la API del capítulo de [U-N3.1](#u-n3-1)<!-- etapa 6 -->, lo provocó: quitó del caso de uso la pregunta por la ruta. La ruta que no existe llegó a la base, que la rechazó con `23503` (clave foránea), y la API respondió **500** en lugar de **422** (`Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/SALIDA.md`, paso 8, 2026-12-09). Con la regla en el alta, la misma ruta da 422, como el código repetido (paso 6). Son códigos de respuesta HTTP, que U-N3.1 enseña: 422 dice que el pedido se entendió pero no cumple una regla; 500, que el servidor falló por dentro.

#### 5. Preguntas guía

- En HC-2, ¿qué parte es la regla y qué parte es la pantalla? Marcá cada criterio: ¿lo decide `Tramo.Crear`, el alta o el formulario?
  - *Pista:* [T-N1.5.1, parte 2](#t-n1-5-1), el párrafo «Qué regla va en el handler», y la tabla «Del diccionario al código» de [T-N1.4.2](#t-n1-4-2). Los criterios de HC-2 están en `Caso-De-Estudio.md` §3.2.
- ¿Qué datos lleva `AltaDeTramoCommand` y cuáles no? ¿Por qué no lleva el `Id`?
  - *Pista:* [T-N1.5.1, parte 2](#t-n1-5-1), el bloque «¿El pedido cambia algo, o sólo pide datos?», y el command de la parte 4.
- Te pasan un handler con un `if (command.ProgresivaDestinoKm <= command.ProgresivaOrigenKm)`: ¿dónde debería estar esa regla, y qué se rompe si queda ahí?
  - *Pista:* la segunda fila de [T-N1.5.1, parte 6](#t-n1-5-1), y el bloque de la invariante en [T-N1.4.1, parte 2](#t-n1-4-1).
- ¿Cuándo no aplica? Cuando la operación es una lectura o escritura directa, sin reglas ni orquestación: «el handler solo reenvía la llamada al Repository, y una capa que solo reenvía es costo sin beneficio» (`ARQ` §4.12)<!-- etapa 6: ARQ L1584 -->.
  - *Pista:* [T-N1.5.1, parte 2](#t-n1-5-1), el bloque del handler, y la señal «Una capa sólo reenvía» de [T-N1.7.1, parte 4](#t-n1-7-1).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El controlador pregunta si la ruta existe y después llama al repositorio | El controlador arma el command y llama al handler; la pregunta está en el alta, y el panel la recibe igual |
| `if (destino <= origen) throw …` dentro del handler | El handler llama a `Tramo.Crear`, que hace cumplir la regla; otro caso de uso que cree tramos la recibe sin copiarla (`ARQ` §4.3, contraejemplo) |
| `AltaDeTramoCommand` con `Id` y `FechaDeAlta` | Sólo lo que decide quien pide; el `Id` lo pone `Tramo.Crear` |
| «Usamos CQRS» porque hay clases `…Command` | «Casos de uso con mensajes command y query sobre un mismo modelo» |

**Antipatrones.** El handler que sólo reenvía al repositorio. La regla del tramo copiada en el handler. El handler que guarda antes de terminar de preguntar, y deja algo a medias si la regla siguiente falla. Sumar MediatR «porque los casos de uso lo llevan».

**Puntos clave.**
- Un caso de uso por intención: el command lleva los datos, el handler los pasos.
- El handler decide sólo las reglas que piden algo de afuera del tramo; las del tramo, en `Tramo.Crear`.
- La API y el panel llaman al mismo caso de uso: la regla está escrita una vez.

#### 7. Anexo

Plantilla comentada de un caso de uso, para el próximo pedido de la historia:

```csharp
// ¿Qué pide quien pide, y con qué datos? Verbo + sustantivo + Command; sin Id ni datos que pone el sistema.
public record <Intencion>Command(<datos que decide quien pide>);

public class <Intencion>Handler
{
    // ¿Qué necesita preguntar o guardar afuera? Un puerto por necesidad, recibido por constructor.
    public <Intencion>Handler(<puertos>) { … }

    public async Task<<resultado>> Handle(<Intencion>Command command, CancellationToken ct = default)
    {
        // 1. ¿Qué reglas piden datos de afuera? Preguntar al puerto y lanzar DomainException si no se cumplen.
        // 2. ¿Qué entidad se crea o se cambia? Que lo haga su método, con sus reglas.
        // 3. ¿Qué queda guardado? Prepararlo en el repositorio.
        // 4. Confirmar una vez, al final.
        // 5. ¿Qué necesita saber quien hizo el pedido? Devolverlo.
    }
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Nombre | ¿Qué verbo de la historia es? (`Alta`, `Registrar`, `Corregir`) |
| Datos del command | ¿Qué decide quien pide, y qué pone el sistema? |
| Puertos del handler | ¿Qué tiene que preguntar o guardar el alta que la entidad no sabe? |
| Reglas del handler | ¿Qué criterio de la historia necesita un dato de afuera? |
| Resultado | ¿Qué necesita quien hizo el pedido para el paso siguiente? (el `Id`, para consultarlo) |

**Lista de verificación.**
- [ ] El command es un `record` sin dependencias ni lógica.
- [ ] El handler tiene un solo método público, `Handle`, y recibe todo por constructor.
- [ ] Ninguna regla que sólo usa datos del tramo está en el handler.
- [ ] Si una regla rechaza, no se guardó ni se confirmó nada.
- [ ] `Application` sigue referenciando sólo a `Domain`.

**Fuentes.** [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos) (repositorio público, consultado el 2026-12-09), revisión `19fa5b9`: `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (`ARQ`), §4.1, §4.3, §4.8, §4.9, §4.10, §4.12 y §5.1. Martin, R. C., [*The Clean Architecture*](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) (2012), consultado el 2026-12-09. Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA.md` y `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/SALIDA.md`, 2026-12-09; `01-Marco-De-Referencia/Caso-De-Estudio.md`, HC-2.

<a id="t-n1-5-2"></a>
### T-N1.5.2 Repositorio como puerto

Marca PPS: esencial (el repositorio como puerto) · opcional (la salvedad de Martin 2017) · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (ver [T-N1.5.1](#t-n1-5-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A darle al caso de uso lo que necesita de afuera (guardar, buscar, preguntar, confirmar) por interfaces escritas con palabras del caso, sin nombrar la base. Y a decidir en qué proyecto se declara cada una.

**Qué se necesita.** [T-N1.3.1](#t-n1-3-1) (la interfaz adentro, la implementación afuera) y [T-N1.5.1](#t-n1-5-1).

El handler de `AltaDeTramo` tiene que guardar el tramo, saber si su código ya está usado, saber si la ruta existe y confirmar el alta. Las cuatro cosas pasan en una base PostgreSQL, pero `Application` no puede nombrarla: si lo hiciera, la regla del alta dependería de la base y no se podría probar sin ella. Esta sección muestra los tres puertos de EJ-N1.13. Cada uno es una interfaz chica, con métodos que se leen como el caso: `ExistsByCodigoAsync`, `ExisteAsync`, `ConfirmarAsync`. Quién la implementa queda para después: la base real llega en la guía 1, parte 2 ([U-N2.1](#u-n2-1)<!-- etapa 6 -->), y los dobles de prueba, en [T-N1.5.3](#t-n1-5-3).

#### 2. Definición

**Pregunta: la de [T-N1.3.1](#t-n1-3-1)**, «¿Cómo guarda el dominio un tramo si no puede nombrar la base?».

**Respuesta: por un puerto, una interfaz que dice con palabras del caso qué hace falta guardar o preguntar, declarada del lado de adentro; su implementación, el adaptador, vive afuera, en `Infrastructure`.**

Resuelve que el caso de uso use la base sin depender de ella: la flecha del código apunta hacia adentro aunque la llamada vaya hacia afuera ([T-N1.3.1](#t-n1-3-1)). Los nombres *puerto* y *adaptador* vienen de la arquitectura hexagonal, «puertos y adaptadores», uno de los nombres de la regla de dependencia ([T-N1.2.3](#t-n1-2-3)). El repositorio es el puerto de guardar y buscar entidades. Fowler lo define así: «Mediates between the domain and data mapping layers using a collection-like interface for accessing domain objects» ([Fowler, *Repository*](https://martinfowler.com/eaaCatalog/repository.html)). Se le agregan y se le piden tramos, como a una lista. Puede responder la pregunta que una regla necesita, pero no decide: «Puede responder una pregunta que una regla necesita (¿existe otro producto con este nombre?), pero la decisión la toma el *Use Case* o la *Entity*» (`ARQ` §4.4)<!-- etapa 6: ARQ L1187 -->. **Qué no es:**
- **Una tabla ni un DAO.** El objeto de acceso a datos habla de filas y de SQL; el repositorio, de objetos del caso: recibe y devuelve `Tramo` (`ARQ` §4.4)<!-- etapa 6: ARQ L1184 -->.
- **Un servicio.** «El servicio **hace** cosas […]; el *Repository* **guarda y encuentra**» (`ARQ` §4.4)<!-- etapa 6: ARQ L1194 -->.
- **Uno por tabla.** Hay uno por raíz de agregado, no uno por tabla. Un **agregado** es un grupo de entidades que se modifica como una unidad, con una entidad raíz que es la única que se referencia desde afuera (`ARQ` §4.1); el ejemplo, con el bacheo, está en [T-N1.5.4](#t-n1-5-4).

**No todo puerto es un repositorio.** El alta necesita saber si la ruta existe, y no necesita traer la ruta entera. `IConsultaDeRutas` es un **puerto de consulta**, de una sola pregunta, `ExisteAsync`. Como el repositorio, responde lo que una regla necesita y no decide (`ARQ` §4.4)<!-- etapa 6: ARQ L1187 -->: la decisión, «la ruta no existe», la toma el alta. Se declara en `Application` por criterio de esta guía (la salvedad, abajo). No es lo que el laboratorio llama «Interfaz de servicio técnico», una capacidad técnica que no es del negocio, como confirmar los cambios (`ARQ` §4.1)<!-- etapa 6: ARQ L1039 -->: de las tres interfaces de EJ-N1.13, esa es `IUnidadDeTrabajo`.

**¿Dónde se confirma la escritura?** (pregunta guía de la unidad; `ARQ` §4.11)

**Respuesta: en el caso de uso, una sola vez y al final, por la unidad de trabajo; el repositorio prepara el alta y no la confirma.**

Resuelve que un alta rechazada no deje nada a medias. La unidad de trabajo «Maintains a list of objects affected by a business transaction and coordinates the writing out of changes» ([Fowler, *Unit of Work*](https://martinfowler.com/eaaCatalog/unitOfWork.html)). En EJ-N1.13 es `IUnidadDeTrabajo`, con un método, `ConfirmarAsync`. El handler lo llama después de que pasaron todas las reglas. Si una regla lanza antes, no se confirmó nada, y las pruebas lo comprueban ([T-N1.5.3](#t-n1-5-3)). **Qué no es:** el `AddAsync` del repositorio. En el proyecto principal del laboratorio, el repositorio confirma en cada `AddAsync`, y eso alcanza «con una sola escritura» (`ARQ` §4.11)<!-- etapa 6: ARQ L1530 -->. El caso eligió que confirme siempre el caso de uso: cuando el alta crezca, con el autor ([U-N3.6](#u-n3-6)<!-- etapa 6 -->) o con el bacheo, la regla ya está en su lugar. Tampoco es el controlador: él no conoce la base y no confirma ([U-N3.1](#u-n3-1)<!-- etapa 6 -->). Y no es la transacción de la base: la unidad de trabajo decide cuándo se escribe todo junto, y la base garantiza que esa escritura quede entera o no quede. El contraste con un DAO que propaga la transacción es de [U-N2.9](#u-n2-9)<!-- etapa 6 -->.

**La salvedad (opcional): ¿en qué proyecto se declara cada puerto?** La guía de arquitectura declara la interfaz del repositorio en `Domain`, «a sabiendas». La razón es que la interfaz la declara quien la necesita, y aquí quien necesita no saber cómo se guarda es el dominio (`ARQ` §2.1)<!-- etapa 6: ARQ L269 -->. Según esa misma guía, Martin las ubica en el círculo de los casos de uso; la cita es de *Clean Architecture* (2017), sin texto literal: SIN VERIFICAR. Lo que no cambia con la elección es el grafo de referencias: `Domain` sin ninguna y `Application → Domain`. «la regla de dependencia no desempata acá» (`ARQ`)<!-- etapa 6: ARQ L269 -->. EJ-N1.13 usa las dos ubicaciones, con este criterio de esta guía:
- `ITramoRepository` va en `Domain`, como en el laboratorio, porque guarda y busca la entidad del dominio.
- `IConsultaDeRutas` y `IUnidadDeTrabajo` van en `Application`, porque sólo el alta las necesita.

Es una decisión, no una regla: si el equipo elige otra, la deja en un ADR, el registro de una decisión de arquitectura ([T-N1.7.2](#t-n1-7-2)).

**Si ya viste Spring.** Spring Data también parte de una interfaz de repositorio por entidad. Su objetivo declarado es «to significantly reduce the amount of boilerplate code required to implement data access layers for various persistence stores» ([Spring Data Commons 4.2.0, *Working with Spring Data Repositories*](https://docs.spring.io/spring-data/commons/reference/repositories.html)). La idea del puerto es la misma. En los ejemplos de esta guía, la implementación se escribe a mano, en `Infrastructure`, con EF Core (EJ-N2.7).

El artefacto que deja esta sección son tres interfaces que no nombran ninguna base. Eso hace posible la pregunta siguiente: ¿cómo sé que la regla vale sin levantar base ni pantalla? ([T-N1.5.3](#t-n1-5-3)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo usa `ITramoRepository`, `IConsultaDeRutas` e `IUnidadDeTrabajo` | C4: no cambia; la superficie es un dato del tramo, no del puerto |
| E2 | El alta del bacheo busca el tramo por el mismo `ITramoRepository` ([T-N1.5.4](#t-n1-5-4)) | — |
| E3 | QGIS no usa los puertos: escribe en la base. La base es la segunda defensa (clave foránea, índice único) | C5: el tramo incompleto entra por ahí |
| E4 | Al levantar desde cero, los puertos los implementa `Infrastructure` contra PostgreSQL; las pruebas sin base no cambian | — |
| E5, E6 | No aplica: no tienen caso de uso en el compromiso | — |
| E7 | La lista de puertos sale de leer la historia: cada «dado que existe…» es una pregunta a un puerto | — |

En C1 no hay diferencia de contenido. Con C, la especificación nombra los puertos como restricción del plan, y quien revisa comprueba que el código generado no nombre la base desde `Application`.

#### 4. Ejemplos concretos

**EJ-N1.13** (ver [T-N1.5.1](#t-n1-5-1)). De él, esta sección usa los tres puertos. `ITramoRepository` ya estaba en `Domain` desde EJ-N1.12; los otros dos se escriben a mano en `Application`.

`ITramoRepository` (`src/EJ-N1.13.Tramos.Domain/ITramoRepository.cs`) es la misma interfaz de tres métodos que se leyó en [T-N1.1.3, parte 4](#t-n1-1-3). Los otros dos puertos:

```csharp
// src/EJ-N1.13.Tramos.Application/IConsultaDeRutas.cs
namespace Tramos.Application;

/// <summary>
/// Lo que el alta necesita saber de las rutas, dicho sin nombrar la base: es un puerto de Application.
/// La implementación vive en Infrastructure; en las pruebas, una consulta falsa.
/// </summary>
public interface IConsultaDeRutas
{
    /// <summary>¿Existe la ruta con este código (por ejemplo, RN9999)?</summary>
    Task<bool> ExisteAsync(string codigoDeRuta, CancellationToken ct = default);
}
```

```csharp
// src/EJ-N1.13.Tramos.Application/IUnidadDeTrabajo.cs
namespace Tramos.Application;

/// <summary>
/// Confirma, todos juntos, los cambios que el caso de uso dejó preparados. El repositorio prepara y no confirma:
/// el caso de uso confirma una vez, al final, cuando todas sus reglas pasaron.
/// Devuelve la cantidad de filas escritas, como DbContext.SaveChangesAsync.
/// </summary>
public interface IUnidadDeTrabajo
{
    Task<int> ConfirmarAsync(CancellationToken ct = default);
}
```

`IUnidadDeTrabajo` devuelve un `int` porque copia la firma de `SaveChangesAsync` de EF Core, como `IUnitOfWork` en el laboratorio (`ARQ` §4.11). Así, cuando llegue la base, el adaptador sólo pasa la llamada. El `.csproj` de `Application` sigue con una sola referencia, `<ProjectReference Include="..\EJ-N1.13.Tramos.Domain\EJ-N1.13.Tramos.Domain.csproj" />`. La prueba `Application_solo_depende_de_Domain` lo confirma en cada corrida: es una de las 8 de `Tramos.Application.Tests` en la salida del paso 2. Los adaptadores reales los escribe EJ-N2.7: `TramoRepository`, `ConsultaDeRutas` y `UnidadDeTrabajo`, que llama a `SaveChangesAsync` ([U-N2.1](#u-n2-1)<!-- etapa 6 -->). Su salida es de ese capítulo y no se repite aquí.

#### 5. Preguntas guía

- Leé HC-2: ¿qué criterio necesita preguntarle algo a la base? Para cada uno, ¿qué método de qué puerto lo responde?
  - *Pista:* los dos puertos de [T-N1.5.2, parte 4](#t-n1-5-2) y el handler de [T-N1.5.1, parte 4](#t-n1-5-1).
- ¿Por qué `IConsultaDeRutas` tiene `ExisteAsync` y no `GetByCodigoAsync`? ¿Qué cambiaría si el alta necesitara el nombre de la ruta?
  - *Pista:* [T-N1.5.2, parte 2](#t-n1-5-2), el párrafo «No todo puerto es un repositorio».
- Te pasan un `ITramoRepository` con un método `EjecutarSql(string sql)`: ¿qué pregunta de la tabla de [T-N1.5.2](#t-n1-5-2) deja de cumplir?
  - *Pista:* la plantilla de un puerto, en [T-N1.5.2, parte 7](#t-n1-5-2), y la primera fila de la parte 6.
- ¿Cuándo no aplica? Cuando no hay regla que proteger de la base, una lectura directa por ejemplo: un puerto que sólo reenvía es costo sin beneficio (`ARQ` §4.12). Y la salvedad no aplica si el equipo no viene del libro de 2017: basta con la ubicación elegida y su ADR.
  - *Pista:* [T-N1.5.2, parte 2](#t-n1-5-2), «La salvedad (opcional)» y su cierre sobre el ADR.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `Task<DataTable> BuscarTramos(string sql)` | `Task<bool> ExistsByCodigoAsync(CodigoDeTramo codigo, …)`: palabras del caso, objetos del caso |
| `AddAsync` llama a `SaveChangesAsync`, y el handler suma otra escritura después | El repositorio prepara; el caso de uso confirma una vez, al final |
| `Application` referencia el paquete de EF Core «para usar el contexto» | `Application` declara `IUnidadDeTrabajo`; EF Core queda en `Infrastructure` |
| Un repositorio por tabla, también para lo que no es raíz | Uno por raíz de agregado; para una pregunta suelta, un puerto de consulta |

**Antipatrones.** Un repositorio «genérico» con veinte métodos que el caso no usa. El puerto que devuelve tipos de EF Core (`IQueryable`, `DbSet`). La implementación con `new` dentro del handler, que vuelve a atar el alta a la base. Cambiar de proyecto una interfaz sin dejar el motivo en un ADR.

**Puntos clave.**
- El caso de uso pide lo de afuera por puertos con palabras del caso.
- El repositorio guarda y encuentra entidades; no decide reglas ni confirma.
- Confirma el caso de uso, una vez, al final.
- Dónde se declara el puerto es una decisión con su ADR; la regla de dependencia no la desempata.

#### 7. Anexo

Plantilla comentada de un puerto:

```csharp
// ¿Quién lo necesita? Ese proyecto lo declara: Domain si guarda o busca la entidad; Application si sólo lo usa un caso de uso.
public interface I<Nombre>
{
    // ¿Qué pregunta o acción del caso responde? Un método por necesidad, con nombre del caso.
    // ¿Qué tipos recibe y devuelve? Del dominio o de C#, nunca de la base.
    Task<<resultado>> <Accion>Async(<datos del caso>, CancellationToken ct = default);
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Proyecto donde se declara | ¿Quién lo necesita? |
| Nombre del método | ¿Qué dice la historia? («existe», «agregar», «confirmar») |
| Tipos | ¿Puede compilarse sin ningún paquete de base? |
| Implementación | ¿Dónde vive el adaptador real, y dónde el doble de prueba? |

**Lista de verificación.**
- [ ] Ninguna interfaz de `Domain` o de `Application` nombra un tipo de EF Core ni de Npgsql.
- [ ] Cada método responde una necesidad del caso de uso que existe hoy.
- [ ] El repositorio no confirma; el caso de uso confirma una vez.
- [ ] La ubicación de cada puerto está explicada (ADR o criterio declarado).

**Fuentes.** Fowler, M., [*Repository*](https://martinfowler.com/eaaCatalog/repository.html) y [*Unit of Work*](https://martinfowler.com/eaaCatalog/unitOfWork.html), catálogo de *Patterns of Enterprise Application Architecture*, consultados el 2026-12-09. Spring Data Commons 4.2.0, [*Working with Spring Data Repositories*](https://docs.spring.io/spring-data/commons/reference/repositories.html), consultado el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`: `ARQ` §2.1 (L269), §4.1, §4.4, §4.11 y §4.12. Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/`, 2026-12-09.

<a id="t-n1-5-3"></a>
### T-N1.5.3 Probar la regla sin base

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.13 (ver [T-N1.5.1](#t-n1-5-1)) · EJ-N1.5 (E: SDK 10.0.400)

#### 1. Resumen ejecutivo

**Qué se aprende.** A comprobar en milisegundos, sin base ni pantalla, que las reglas del alta rechazan lo que tienen que rechazar y no guardan nada. Y a ver la prueba fallar antes de creerle.

**Qué se necesita.** [T-N1.5.1](#t-n1-5-1), [T-N1.5.2](#t-n1-5-2) y el contenedor del SDK de [T-N1.5.1](#t-n1-5-1), parte 4.

Si para saber si «dos tramos no comparten código» hay que levantar PostgreSQL, la API y el panel, nadie lo comprueba después de cada cambio. Como el handler recibe sus puertos por constructor, una prueba puede pasarle versiones en memoria: una lista en lugar de la tabla, un contador en lugar de la confirmación. Esta sección muestra esas versiones y las siete pruebas del alta de EJ-N1.13. Muestra también la prueba que se puso en rojo a propósito, y la misma idea en el laboratorio de la guía de arquitectura (EJ-N1.5). Cómo se escribe en general una prueba unitaria, y cómo se elige un doble, es de la guía 2 ([U-N5.2](#u-n5-2)<!-- etapa 6 -->).

#### 2. Definición

Una **prueba unitaria** es un método marcado como prueba, `[Test]` en NUnit, que ejecuta una porción de código y verifica el resultado con `Assert`. NUnit es la biblioteca de pruebas que usan los ejemplos de esta guía. El laboratorio usa otra, xUnit, que marca la prueba con `[Fact]`; la idea es la misma (`ARQ` §4.6). Un **proyecto de pruebas** es un proyecto aparte, que referencia al proyecto que prueba y se corre con `dotnet test`. Los ejemplos de esta guía llevan uno por proyecto probado: es criterio de esta guía.

**¿Cómo sé que la regla vale sin levantar base ni pantalla?**

**Respuesta: con una prueba unitaria que le pasa al handler, por su constructor, dobles en memoria de sus puertos, escritos en el proyecto de pruebas.**

Así lo resume el laboratorio: «con un Repository falso escrito en el proyecto de pruebas, que el handler recibe igual que recibiría el real» (`ARQ` §4.6)<!-- etapa 6: ARQ L1262 -->. Un **doble de prueba** es una clase que implementa el mismo puerto y que la prueba controla (su dueño es [T-N5.2.2](#t-n5-2-2), en la guía 2): `FakeTramoRepository` guarda en una lista; `FakeConsultaDeRutas` responde con las rutas que se le dan; `FakeUnidadDeTrabajo` cuenta cuántas veces se confirmó. Microsoft usa *fake* como el nombre general de estos objetos. Si la prueba no los mira, son *stubs*; si la prueba afirma sobre ellos, como cuando cuenta confirmaciones, son *mocks*. Advierte también que la literatura usa los tres términos de manera despareja ([Microsoft Learn, *Best practices for writing unit tests*](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices), «Unit testing terminology»). Elegir entre ellos es de [U-N5.2](#u-n5-2)<!-- etapa 6 -->. Resuelve dos cosas. La regla se comprueba en cada cambio. Y la prueba cumple el punto 2 de la definición de terminado: «regla en la capa de aplicación con pruebas unitarias» (Plan de Trabajo de la PPS<!-- etapa 6: PA:L239 -->). **Qué no es:** una prueba de integración. La de integración corre contra PostgreSQL con PostGIS real y existe porque parte de las reglas vive en la base (Plan de Trabajo de la PPS<!-- etapa 6: PC:L237 -->; guía 2, [U-N5.4](#u-n5-4)<!-- etapa 6 -->). Microsoft separa las dos: las dependencias de infraestructura «make the tests slow and brittle and should be reserved for integration tests» (misma página, «Avoid infrastructure dependencies»). Tampoco es una prueba con una base en memoria. El doble no simula una base: responde sólo lo que la regla pregunta.

**Una prueba en verde vale si se la vio fallar.** El laboratorio lo dice así: «Una prueba en verde vale solo si se la vio fallar» (`ARQ` §4.6)<!-- etapa 6: ARQ L1317 -->. EJ-N1.13 lo hace: se quita la regla del handler, se ve la prueba en rojo y se repone. Es criterio de esta guía, no de la definición de terminado.

El artefacto que deja esta sección es un alta con sus reglas probadas, en verde y vista en rojo. Es lo que pide el cierre de [U-N1.9](#u-n1-9-cierre), el capítulo siguiente: comparar este alta con la del esquema clásico, donde probar la misma regla necesita la base ([T-N1.9.4](#t-n1-9-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Cada criterio de HC-2 que depende del alta tiene su prueba sin base | C4: el alta con superficie pavimentada es el caso feliz |
| E2 | El alta del bacheo se prueba igual, con un `FakeTramoRepository` que ya tiene el tramo ([T-N1.5.4](#t-n1-5-4)) | — |
| E3 | No aplica a esta prueba: lo que QGIS escribe no pasa por el handler. Se prueba contra la base, en la guía 2 | C5: el tramo incompleto |
| E4 | `dotnet test` corre en una computadora sin base y da lo mismo | — |
| E5, E6 | No aplica: no tienen caso de uso en el compromiso | — |
| E7 | Cada criterio «dado, cuando, entonces» de la historia se vuelve una prueba con su nombre | C1, abajo |

En C1 cambia quién escribe la prueba primero. Con B, el practicante la escribe a partir del criterio. Con C, el criterio de la especificación pide la prueba y el asistente la propone. En los dos casos, alguien tiene que verla fallar.

#### 4. Ejemplos concretos

**EJ-N1.13** (ver [T-N1.5.1](#t-n1-5-1)). Esta sección usa el proyecto `tests/EJ-N1.13.Tramos.Application.Tests/`, que se escribe a mano. El `.csproj` toma las versiones del `Directory.Packages.props` de la raíz del repositorio (NUnit 4.3.2, Microsoft.NET.Test.Sdk 17.14.0, NUnit3TestAdapter 5.0.0) y referencia sólo a `Application`:

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0</TargetFramework>
    <RootNamespace>Tramos.Application.Tests</RootNamespace>
    <AssemblyName>Tramos.Application.Tests</AssemblyName>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
    <IsPackable>false</IsPackable>
    <IsTestProject>true</IsTestProject>
  </PropertyGroup>

  <!-- Las versiones salen del Directory.Packages.props de la raíz del repo. -->
  <ItemGroup>
    <PackageReference Include="Microsoft.NET.Test.Sdk" />
    <PackageReference Include="NUnit" />
    <PackageReference Include="NUnit3TestAdapter" />
  </ItemGroup>

  <ItemGroup>
    <Using Include="NUnit.Framework" />
  </ItemGroup>

  <ItemGroup>
    <ProjectReference Include="..\..\src\EJ-N1.13.Tramos.Application\EJ-N1.13.Tramos.Application.csproj" />
  </ItemGroup>

</Project>
```

Los tres dobles, en el proyecto de pruebas y no en `Infrastructure`:

```csharp
// tests/EJ-N1.13.Tramos.Application.Tests/FakeTramoRepository.cs
using Tramos.Domain;

namespace Tramos.Application.Tests;

/// <summary>
/// Doble de prueba del puerto: guarda los tramos en una lista, en memoria.
/// Vive en el proyecto de pruebas, no en Infrastructure: no hay base que levantar.
/// </summary>
public class FakeTramoRepository : ITramoRepository
{
    public List<Tramo> Guardados { get; } = new();

    public Task<Tramo?> GetByIdAsync(Guid id, CancellationToken ct = default) =>
        Task.FromResult(Guardados.FirstOrDefault(t => t.Id == id));

    public Task<bool> ExistsByCodigoAsync(CodigoDeTramo codigo, CancellationToken ct = default) =>
        Task.FromResult(Guardados.Any(t => t.Codigo == codigo));

    public Task AddAsync(Tramo tramo, CancellationToken ct = default)
    {
        Guardados.Add(tramo);
        return Task.CompletedTask;
    }
}
```

```csharp
// tests/EJ-N1.13.Tramos.Application.Tests/FakeConsultaDeRutas.cs
namespace Tramos.Application.Tests;

/// <summary>Doble de prueba del puerto de rutas: las rutas que existen son las de una lista, en memoria.</summary>
public class FakeConsultaDeRutas : IConsultaDeRutas
{
    private readonly HashSet<string> _existentes;

    public FakeConsultaDeRutas(params string[] existentes) => _existentes = new HashSet<string>(existentes);

    public Task<bool> ExisteAsync(string codigoDeRuta, CancellationToken ct = default) =>
        Task.FromResult(_existentes.Contains(codigoDeRuta));
}
```

```csharp
// tests/EJ-N1.13.Tramos.Application.Tests/FakeUnidadDeTrabajo.cs
namespace Tramos.Application.Tests;

/// <summary>Doble de prueba de la unidad de trabajo: cuenta cuántas veces se confirmó.</summary>
public class FakeUnidadDeTrabajo : IUnidadDeTrabajo
{
    public int Confirmaciones { get; private set; }

    public Task<int> ConfirmarAsync(CancellationToken ct = default)
    {
        Confirmaciones++;
        return Task.FromResult(1);
    }
}
```

Las siete pruebas del alta. `[SetUp]` arma, antes de cada prueba, un handler nuevo con dobles vacíos: la prueba hace a mano el trabajo del contenedor.

```csharp
// tests/EJ-N1.13.Tramos.Application.Tests/AltaDeTramoHandlerTests.cs
using Tramos.Application.AltaDeTramo;
using Tramos.Domain;

namespace Tramos.Application.Tests;

// Datos del conjunto de ejemplo del caso y de su historia del alta (ILUSTRATIVO): existen las rutas
// RN9999, RN9998 y RH0001; RN1234 no existe.
public class AltaDeTramoHandlerTests
{
    private FakeTramoRepository _repository = null!;
    private FakeUnidadDeTrabajo _unidadDeTrabajo = null!;
    private AltaDeTramoHandler _handler = null!;

    [SetUp]
    public void PrepararSinBase()
    {
        _repository = new FakeTramoRepository();
        _unidadDeTrabajo = new FakeUnidadDeTrabajo();
        _handler = new AltaDeTramoHandler(_repository, new FakeConsultaDeRutas("RN9999", "RN9998", "RH0001"), _unidadDeTrabajo);
    }

    [Test]
    public async Task El_alta_valida_guarda_el_tramo_confirma_una_vez_y_devuelve_su_id()
    {
        var id = await _handler.Handle(new AltaDeTramoCommand("RN99990040", Superficie.Pavimentada, 20m, 31.5m));

        Assert.That(_repository.Guardados, Has.Count.EqualTo(1));
        Assert.That(_repository.Guardados[0].Id, Is.EqualTo(id));
        Assert.That(_unidadDeTrabajo.Confirmaciones, Is.EqualTo(1));
    }

    [Test]
    public async Task El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada()
    {
        await _handler.Handle(new AltaDeTramoCommand("RN99990040", Superficie.Pavimentada, 20m, 31.5m));

        var error = Assert.ThrowsAsync<DomainException>(
            () => _handler.Handle(new AltaDeTramoCommand("RN99990040", Superficie.NoPavimentada, 31.5m, 40m)));

        Assert.That(error!.Message, Does.Contain("Ya existe"));
        Assert.That(_repository.Guardados, Has.Count.EqualTo(1));
        Assert.That(_unidadDeTrabajo.Confirmaciones, Is.EqualTo(1));
    }

    [Test]
    public void El_alta_en_una_ruta_que_no_existe_se_rechaza_y_no_guarda_nada()
    {
        var error = Assert.ThrowsAsync<DomainException>(
            () => _handler.Handle(new AltaDeTramoCommand("RN12340010", Superficie.Pavimentada, 0m, 3m)));

        Assert.That(error!.Message, Does.Contain("RN1234 no existe"));
        Assert.That(_repository.Guardados, Is.Empty);
        Assert.That(_unidadDeTrabajo.Confirmaciones, Is.Zero);
    }

    [Test]
    public void El_alta_sin_codigo_se_rechaza_y_no_guarda_nada()
    {
        Assert.ThrowsAsync<DomainException>(
            () => _handler.Handle(new AltaDeTramoCommand("", Superficie.Pavimentada, 0m, 3m)));

        Assert.That(_repository.Guardados, Is.Empty);
        Assert.That(_unidadDeTrabajo.Confirmaciones, Is.Zero);
    }

    [Test]
    public void El_alta_con_el_destino_antes_del_origen_se_rechaza_y_no_guarda_nada()
    {
        Assert.ThrowsAsync<DomainException>(
            () => _handler.Handle(new AltaDeTramoCommand("RN99990030", Superficie.Pavimentada, 20m, 12.5m)));

        Assert.That(_repository.Guardados, Is.Empty);
        Assert.That(_unidadDeTrabajo.Confirmaciones, Is.Zero);
    }

    [Test]
    public void El_alta_con_una_progresiva_fuera_de_rango_se_rechaza_y_no_guarda_nada()
    {
        // 1000000 no entra en la precisión 9,3 del diccionario: la base no lo guardaría.
        var error = Assert.ThrowsAsync<DomainException>(
            () => _handler.Handle(new AltaDeTramoCommand("RN99990040", Superficie.Pavimentada, 0m, 1_000_000m)));

        Assert.That(error!.Message, Does.Contain("no puede pasar de 999999.999 km"));
        Assert.That(_repository.Guardados, Is.Empty);
        Assert.That(_unidadDeTrabajo.Confirmaciones, Is.Zero);
    }

    [Test]
    public void El_alta_con_mas_de_tres_decimales_se_rechaza_y_no_guarda_nada()
    {
        // 12.3456 tiene un decimal de más: la base lo redondearía a 12.346 sin avisar.
        var error = Assert.ThrowsAsync<DomainException>(
            () => _handler.Handle(new AltaDeTramoCommand("RN99990040", Superficie.Pavimentada, 0m, 12.3456m)));

        Assert.That(error!.Message, Does.Contain("hasta tres decimales"));
        Assert.That(_repository.Guardados, Is.Empty);
        Assert.That(_unidadDeTrabajo.Confirmaciones, Is.Zero);
    }
}
```

Cada nombre de prueba dice el escenario y lo que se espera, y cada prueba de rechazo comprueba dos cosas: que lanzó `DomainException` y que no se guardó ni se confirmó nada. La primera es el alta válida. La segunda a la cuarta son reglas del alta: el código repetido, la ruta y el código obligatorio. Las otras tres son de `Tramo.Crear`, vistas desde el alta. Dos detalles de C#. `Assert.ThrowsAsync` de NUnit espera ella misma a que el handler termine y devuelve la excepción que atrapó; por eso las pruebas de rechazo no llevan `await` y pueden ser `void`. El signo `!` le dice al compilador «esto no es nulo, me hago cargo»: en `null!`, porque `[SetUp]` llena los campos antes de cada prueba; en `error!`, porque si no hubo excepción la prueba ya falló en el `ThrowsAsync`. Resultado esperado: `Passed: 8` en `Tramos.Application.Tests.dll`, las siete del alta y la de la capa (`SALIDA.md`, paso 2).

**La falla provocada** (`SALIDA.md`, pasos 3 y 4). Se guarda una copia del handler, para reponerlo después, y se borra del handler la regla del código repetido: el comentario y las tres líneas que lo siguen.

```bash
cp src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs /tmp/AltaDeTramoHandler.cs
sed -i '/Regla del alta: dos tramos no comparten código/,+3d' src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs
dotnet test tests/EJ-N1.13.Tramos.Application.Tests/EJ-N1.13.Tramos.Application.Tests.csproj
```

Salida capturada, con el código de salida 1:

```text
  Failed El_alta_con_un_codigo_que_ya_existe_se_rechaza_y_no_guarda_nada [73 ms]
  Error Message:
     Assert.That(caughtException, expression)
  Expected: <Tramos.Domain.DomainException>
  But was:  null
...
Failed!  - Failed:     1, Passed:     7, Skipped:     0, Total:     8, Duration: 94 ms - Tramos.Application.Tests.dll (net10.0)
```

Cómo leerla: falla una sola prueba, la que depende de la regla que se quitó. El mensaje dice qué se esperaba (`DomainException`) y qué pasó: ninguna excepción, `null`. Las otras siete siguen en verde, porque cada una responde una sola pregunta. En este paso se corrió sólo el proyecto de pruebas de `Application`. Se repone el archivo desde la copia, y `dotnet test EJ-N1.13-Alta-De-Tramo.slnx` vuelve a dar las 32 en verde (pasos 3 y 4):

```bash
cp /tmp/AltaDeTramoHandler.cs src/EJ-N1.13.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs
dotnet test EJ-N1.13-Alta-De-Tramo.slnx
```

**EJ-N1.5 (E: SDK 10.0.400).** Demuestra lo mismo en el laboratorio de la guía de arquitectura, con xUnit y otro dominio, productos. Allí la regla que se rompe es de la entidad. Precondiciones: las del laboratorio (imagen `mcr.microsoft.com/dotnet/sdk:10.0`, que dio el SDK 10.0.400). No se volvió a correr: tiene salida registrada. Resultado registrado:
- `L11-tests.txt`: `Passed: 3` en `MyProject.Domain.Tests.dll` y `Passed: 2` en `MyProject.Application.Tests.dll`, código de salida 0.
- `L12-regresion.txt`: se borran de `Producto.Create` las dos líneas que validan el precio. Fallan `ProductoTests.Create_con_precio_negativo_lanza_DomainException` y `CrearProductoHandlerTests.Handle_con_precio_negativo_no_guarda_nada`, una por proyecto, con `Assert.Throws() Failure: No exception was thrown`, y el código de salida es 1.

La segunda muestra algo que EJ-N1.13 no muestra. La prueba del handler también falla cuando la regla que se quita es de la entidad, porque el handler delega en ella. Dónde: Lab-Documentos (repositorio público), `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L11-tests.txt` y `L12-regresion.txt`, revisión `203ebd7`; el código, en `…/MyProject/tests/Backend/`.

#### 5. Preguntas guía

- Antes de correr el paso 3, anotá: si se quita la regla de la ruta en lugar de la del código, ¿qué prueba falla, con qué mensaje, y cuántas siguen en verde? (la forma de la pregunta es la de `ARQ` §4.6).
  - *Pista:* la guía corrió sólo la falla del código repetido: la de la ruta se responde con la corrida de EJ-N1.13, con las órdenes del paso 3 de [T-N1.5.3, parte 4](#t-n1-5-3) aplicadas a la regla de la ruta. Para anticiparla, las siete pruebas de esa parte.
- ¿Por qué la prueba del código repetido afirma que `Confirmaciones` sigue en 1 y no en 0?
  - *Pista:* la prueba del código repetido, en [T-N1.5.3, parte 4](#t-n1-5-3): qué hace antes del alta que se rechaza.
- Te pasan una prueba de un caso de uso que necesita una cadena de conexión para correr: ¿qué es, y qué le falta para ser la de esta sección?
  - *Pista:* [T-N1.5.3, parte 2](#t-n1-5-3), el bloque «¿Cómo sé que la regla vale sin levantar base ni pantalla?» y su «Qué no es».
- ¿Cuándo no aplica? Cuando la regla vive en la base, como la clave foránea o el índice único, o cuando la escritura viene de QGIS sin pasar por el handler. Eso se prueba contra PostgreSQL real, en la guía 2 ([U-N5.4](#u-n5-4)<!-- etapa 6 -->).
  - *Pista:* [T-N1.4.3, parte 2](#t-n1-4-3), el bloque «¿Quién frena una fila que entra a la tabla sin pasar por la aplicación?».

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `Prueba1()`, que afirma sólo que no hubo excepción | `El_alta_en_una_ruta_que_no_existe_se_rechaza_y_no_guarda_nada`: escenario y resultado en el nombre, y la garantía de no guardar comprobada |
| El doble vive en `Infrastructure` «para reusarlo» | El doble vive en el proyecto de pruebas: `Infrastructure` no lo necesita |
| La prueba se escribió, dio verde y nunca se la vio fallar | Se quitó la regla, falló sólo esa prueba con el mensaje esperado, y se repuso |
| Una prueba que da de alta, consulta y modifica | Una pregunta por prueba: si falla, se sabe qué regla se rompió |

**Antipatrones.** Usar una base en memoria y llamarlo prueba sin base. Dobles con lógica propia que la prueba no controla. Afirmar el texto completo del mensaje, que cambia con una coma (EJ-N1.13 afirma un fragmento, `Does.Contain`). Creer que con estas pruebas ya están probadas las defensas de la base: la clave foránea y el índice único. La carrera de dos altas con el mismo código la frena el índice único, y en EJ-N3.3 quedó sin medir.

**Puntos clave.**
- El handler recibe puertos; la prueba le pasa dobles en memoria.
- Cada prueba de rechazo afirma dos cosas: la excepción y que no se guardó nada.
- Una prueba en verde vale si se la vio en rojo.
- Lo que vive en la base se prueba contra la base, no aquí.

#### 7. Anexo

Plantilla comentada de una prueba de una regla del alta:

```csharp
[Test]
// ¿Qué criterio de la historia prueba? <Escenario>_<resultado esperado>, en palabras del caso.
public void <Escenario>_se_rechaza_y_no_guarda_nada()
{
    // ¿Qué dato rompe la regla, y sólo esa? Los demás datos, válidos.
    var error = Assert.ThrowsAsync<DomainException>(
        () => _handler.Handle(new <Intencion>Command(<datos>)));

    // ¿Qué fragmento del mensaje identifica la regla?
    Assert.That(error!.Message, Does.Contain("<fragmento>"));
    // ¿Se cumplió la garantía mínima? Nada guardado, nada confirmado.
    Assert.That(_repository.Guardados, Is.Empty);
    Assert.That(_unidadDeTrabajo.Confirmaciones, Is.Zero);
}
```

| Campo | Pregunta que lo completa |
| --- | --- |
| Nombre | ¿Qué criterio «dado, cuando, entonces» es? |
| Datos del command | ¿Qué dato rompe esta regla y ninguna otra? |
| Fragmento del mensaje | ¿Qué palabra distingue esta regla de las otras? |
| Garantía mínima | ¿Qué no debe haber pasado si la regla rechazó? |

**Lista de verificación.**
- [ ] Cada regla del alta tiene su prueba, con nombre en palabras del caso.
- [ ] Las pruebas corren con `dotnet test` sin base, sin red después del restore y sin la API.
- [ ] Vi fallar al menos una, quitando su regla, y la vi volver al verde.
- [ ] Los dobles están en el proyecto de pruebas.

**Fuentes.** Microsoft Learn, [*Best practices for writing unit tests*](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices), consultado el 2026-12-09. [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos): `ARQ` §4.6 (revisión `19fa5b9`) y capturas `L11-tests.txt` y `L12-regresion.txt` (revisión `203ebd7`, SDK 10.0.400). Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.13-Alta-De-Tramo/SALIDA.md`, 2026-12-09, SDK 10.0.403.

<a id="t-n1-5-4"></a>
### T-N1.5.4 Caso de uso con dos entidades

Marca PPS: esencial · Escenarios: E2, E1 · Ejemplos: EJ-N1.16 (AC, integración ID-2)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir un caso de uso que toca dos entidades, el alta de un bacheo sobre un tramo que ya existe, y a repartir sus reglas entre el caso de uso y cada entidad.

**Qué se necesita.** [T-N1.5.1](#t-n1-5-1) a [T-N1.5.3](#t-n1-5-3) y la historia HC-5 de `Caso-De-Estudio.md`.

El alta del tramo creaba una sola entidad. El alta de un bacheo (escenario E2) usa dos: busca un tramo que ya existe y crea el bacheo sobre él. Aparecen preguntas nuevas: si el tramo no existe, ¿quién lo dice?; que el bacheo quede dentro del tramo, ¿es regla del bacheo o del alta?; ¿cuántas veces se confirma? Esta sección las responde con el modelo del laboratorio, `RegistrarPedido`, que registra un pedido con varios productos y está compilado y capturado. Después lo traslada al bacheo. El caso de uso del bacheo está construido en EJ-N4.11 ([U-N4.3](#u-n4-3)<!-- etapa 6 -->), con su salida; aquí va como fragmento ILUSTRATIVO, en la forma de esta unidad.

#### 2. Definición

**Pregunta: la de [T-N1.5.1](#t-n1-5-1)**, «¿Qué quiere hacer el usuario de carga?», ahora con HC-5: registrar un bacheo sobre un tramo que ya existe.

**Respuesta: un caso de uso que busca por su puerto la entidad que ya existe, le pide a la nueva que se cree con sus reglas, guarda y confirma una sola vez.**

Resuelve que la intención siga siendo una sola, aunque toque dos entidades. Martin lo dice de los casos de uso: «These use cases orchestrate the flow of data to and from the entities» ([Martin, 2012](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)). El reparto de reglas es el de [T-N1.5.1](#t-n1-5-1):
- **Que el tramo exista** es del caso de uso. Sólo él recibe un identificador que puede no existir, como en la extensión 2a de `RegistrarPedido` (`ARQ` §4.10)<!-- etapa 6: ARQ L1505 -->.
- **Que el bacheo esté entre las progresivas del tramo** es del bacheo. Necesita los datos del tramo, y por eso `Bacheo.Crear` recibe el tramo, no su `Id` (EJ-N2.14).
- **Que el área sea mayor que cero** es del bacheo, con sus propios datos.

**Qué no es:**
- **Dos casos de uso encadenados por la pantalla**, «buscar tramo» y después «crear bacheo». Si el tramo se borra en el medio, nadie lo nota, y la regla queda en el formulario.
- **Un repositorio por entidad tocada.** Hay uno por raíz de agregado ([T-N1.5.2](#t-n1-5-2) define el agregado). En el laboratorio, `Pedido` es la raíz y sus `ItemPedido` no tienen repositorio propio (`ARQ` §4.1 y §4.4). En el caso, el bacheo tiene identidad y estado propios, se consulta y se marca reparado (HC-6): es su propia raíz, y cuelga del tramo por su `TramoId`.

El artefacto que deja esta sección es la forma del alta del bacheo, con cada regla en su dueño. La usará EJ-N1.16 al sumar el bacheo como extensión, después de comparar el método tradicional con SDD sobre el alta del tramo.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El tramo es la entidad que se busca; su alta ya está ([T-N1.5.1](#t-n1-5-1)) | — |
| E2 | Es el alta del bacheo con catálogo: HC-5. El estado inicial, «detectado», lo pone `Bacheo.Crear`, no quien pide | — |
| E3 | No aplica: la geometría desde QGIS no pasa por este caso de uso | — |
| E4 | Igual que en el alta del tramo: las pruebas del caso de uso corren sin base | — |
| E5, E6 | No aplica en el compromiso. En la extensión, el hallazgo del camino es otro caso de uso | C2: cliente sin conexión, sólo en la extensión |
| E7 | La historia nombra dos sustantivos (tramo, bacheo) y un verbo (registrar): dos entidades y un caso de uso | C1, abajo |

En C1, EJ-N1.16 compara las dos líneas sobre la porción E1, el alta del tramo, con B y con C. El bacheo entra como extensión: es el cambio que llega después por la especificación.

#### 4. Ejemplos concretos

**EJ-N1.16 (AC, integración).** Demuestra la misma porción construida con el método tradicional (B) y con SDD (C): `AltaDeTramo` con B y con C, y el bacheo como extensión. Precondiciones: la cadena de ejemplos hasta el alta del tramo, y las guías 3 y 5 para los dos métodos. Resultado esperado: dos implementaciones con la misma arquitectura y el mismo resultado, comparadas en `Comparacion.md`. Dónde: [`Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md`](../../Integracion/ID-2-Misma-Porcion-B-Y-C/Comparacion.md) del repositorio de guías, con las dos implementaciones en `B-Tradicional/` y `C-Con-SDD/`. Esta guía no repite la salida.

**El modelo: `RegistrarPedido`** (Lab-Documentos, `ARQ` §4.10, compilado). El handler busca cada producto por su repositorio, delega las reglas en las entidades, guarda el pedido y confirma una vez:

```csharp
// Variantes/Pedidos/Application/Pedidos/Commands/RegistrarPedido/RegistrarPedidoHandler.cs, l. 19-34
public async Task<PedidoRegistrado> Handle(RegistrarPedidoCommand command, CancellationToken ct = default)
{
    var pedido = Pedido.Create(_reloj.GetUtcNow().UtcDateTime);

    foreach (var item in command.Items)                                    // pasos 2 y 3
    {
        var producto = await _productos.GetByIdAsync(item.ProductoId, ct)
            ?? throw new DomainException($"No existe el producto {item.ProductoId}."); // 2a
        pedido.AgregarItem(producto, item.Cantidad);                       // 3a y 3b, en Domain
    }

    pedido.Confirmar();                                                    // 4a, en Domain
    _pedidos.Add(pedido);
    await _unitOfWork.SaveChangesAsync(ct);                                // una sola confirmación
    return new PedidoRegistrado(pedido.Id, pedido.Total);                  // paso 5
}
```

Salida registrada (`Variantes/capturas/V02-registrar-pedido.txt`, revisión `203ebd7`), sus dos primeras escenas:

```text
Escenario principal: registrado, total 21000
   pedidos guardados: 1, confirmaciones: 1
2a producto inexistente: DomainException: No existe el producto 00000000-0000-0000-0000-000000000000.
   pedidos guardados: 1, confirmaciones: 1
```

Cómo leerla: el rechazo 2a no mueve los contadores. Es la garantía mínima del enunciado, «si el pedido se rechaza, no se guarda nada» (`ARQ` §4.10). Las otras tres extensiones (3a, 3b y 4a) terminan igual, en la misma captura.

**El traslado al bacheo** (ILUSTRATIVO, no compilado). El caso de uso construido es `AltaDeBacheoHandler`, en EJ-N4.11 ([U-N4.3](#u-n4-3)<!-- etapa 6 -->), con su salida; este fragmento muestra sólo el traslado de la forma. Usa `ITramoRepository.GetByIdAsync` y `Bacheo.Crear(tramo, progresivaKm, areaM2)`, que existen en EJ-N2.14 ([U-N2.7](#u-n2-7)<!-- etapa 6 -->). El puerto `IBacheoRepository` no está en EJ-N2.14, donde el bacheo se guarda por el contexto de EF Core, sin repositorio propio; lo suma EJ-N4.11. Este fragmento queda SIN VERIFICAR: lo que corre es el caso de uso de EJ-N4.11, que busca el tramo por su código.

```csharp
// ILUSTRATIVO, no compilado: la forma del alta del bacheo, trasladada de RegistrarPedido.
public record AltaDeBacheoCommand(Guid TramoId, decimal ProgresivaKm, decimal AreaM2);

public async Task<Guid> Handle(AltaDeBacheoCommand command, CancellationToken ct = default)
{
    var tramo = await _tramos.GetByIdAsync(command.TramoId, ct)
        ?? throw new DomainException("El tramo no existe.");                    // regla del alta (como 2a)
    var bacheo = Bacheo.Crear(tramo, command.ProgresivaKm, command.AreaM2);     // reglas del bacheo
    await _bacheos.AddAsync(bacheo, ct);                                        // IBacheoRepository: el de EJ-N4.11
    await _unidadDeTrabajo.ConfirmarAsync(ct);                                  // una sola confirmación
    return bacheo.Id;
}
```

#### 5. Preguntas guía

- En HC-5, ¿qué criterio decide el caso de uso, cuál `Bacheo.Crear` y cuál ninguno de los dos, porque es de la pantalla?
  - *Pista:* [T-N1.5.4, parte 2](#t-n1-5-4), el reparto de reglas en tres puntos. Los criterios de HC-5 están en `Caso-De-Estudio.md` §3.2.
- ¿Por qué `Bacheo.Crear` recibe el `Tramo` y no su `Id`? ¿Qué regla no podría hacer cumplir con el `Id` solo?
  - *Pista:* [T-N1.5.4, parte 2](#t-n1-5-4), el segundo punto del reparto, y la plantilla de la parte 7.
- Si el alta registrara tres bacheos de una vez y el tercero estuviera fuera del tramo, ¿cuántos quedan guardados? ¿Qué línea lo decide?
  - *Pista:* [T-N1.5.4, parte 4](#t-n1-5-4): `RegistrarPedido` y el «Cómo leerla» de su salida.
- ¿Cuándo no aplica? Cuando la segunda entidad no se busca ni se cambia, sólo se nombra por su `Id` y la base hace cumplir que exista. Entonces es un caso de uso de una entidad, y la existencia la prueba la base, contra PostgreSQL ([U-N5.4](#u-n5-4)<!-- etapa 6 -->).
  - *Pista:* el primer punto del reparto de [T-N1.5.4, parte 2](#t-n1-5-4), y lo que frena la base en [T-N1.4.3, parte 2](#t-n1-4-3).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El formulario busca el tramo, y si lo encuentra llama a «crear bacheo» | Un caso de uso busca el tramo y crea el bacheo; la pantalla sólo arma el command |
| El handler compara la progresiva del bacheo con la del tramo | `Bacheo.Crear` recibe el tramo y hace cumplir la regla |
| Dos confirmaciones, una por entidad | Una sola, al final |
| `IItemDeAlgoRepository` para una parte que no existe fuera de su raíz | Un repositorio por raíz de agregado |

**Antipatrones.** Un caso de uso por entidad, que obliga a la pantalla a orquestar. La regla «dentro del tramo» escrita en el handler o en el formulario. Buscar la segunda entidad dentro de la primera, con el repositorio pasado como argumento a la entidad.

**Puntos clave.**
- Una intención, un caso de uso, aunque toque dos entidades.
- La existencia de lo que llega por identificador es del caso de uso; lo que pide datos de las dos entidades, de la que se crea.
- Se confirma una vez, al final.

#### 7. Anexo

La plantilla del caso de uso es la de [T-N1.5.1](#t-n1-5-1), parte 7. Con dos entidades se le suman tres campos:

| Campo | Pregunta que lo completa |
| --- | --- |
| Entidad que se busca | ¿Qué llega por identificador y puede no existir? Esa regla es del caso de uso |
| Entidad que se crea | ¿Qué datos de la otra necesita para sus reglas? Se los pasa la entidad, no el `Id` |
| Raíces de agregado | ¿Cuál se guarda por su propio repositorio, y cuál viaja dentro de otra? |

**Lista de verificación.**
- [ ] Cada criterio de HC-5 tiene un dueño: el caso de uso, `Bacheo.Crear` o la pantalla.
- [ ] El rechazo por tramo inexistente no guarda ni confirma nada.
- [ ] Hay una sola confirmación.
- [ ] Lo que no se compiló está marcado ILUSTRATIVO.

**Fuentes.** [Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos): `ARQ` §4.1, §4.4 y §4.10 (revisión `19fa5b9`); captura `Variantes/capturas/V02-registrar-pedido.txt` (revisión `203ebd7`, SDK 10.0.400). Martin, [*The Clean Architecture*](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) (2012). Repositorio de guías: `01-Marco-De-Referencia/Caso-De-Estudio.md`, HC-5 y HC-6; `Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/` (`Bacheo.Crear`).
