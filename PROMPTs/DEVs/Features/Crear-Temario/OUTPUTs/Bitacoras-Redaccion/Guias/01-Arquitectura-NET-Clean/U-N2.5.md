<a id="u-n2-5"></a>
## U-N2.5 Trazabilidad y baja lógica

Marca PPS: esencial (fecha y autor desde la aplicación: el compromiso del Plan de Trabajo de la PPS pide «fecha y autor por la vía de la aplicación en tramo y bacheo, con la prueba contra la suplantación por esa vía», Anexo A.3, porción C) · complementario (fecha y autor desde QGIS, que el Plan pone en el Bloque 1: «fecha y autor por la vía de QGIS», Anexo A.3; y la baja lógica, también del Bloque 1: «Bajas lógicas del tramo y de los elementos», Anexo A.3)

**Qué es.** El organismo quiere saber quién dio de alta cada tramo, quién lo cambió por última vez y cuándo, sin que nadie pueda firmar a nombre de otro; y quiere retirar un tramo sin perder que existió. Las dos cosas tienen un problema en común: al tramo no sólo le escribe la aplicación, también le escribe QGIS, directo en la base. Este capítulo enseña dónde tiene que vivir cada regla para que la cumplan las dos vías, y cómo se prueba una vía por vez. La identidad de la persona que usa la aplicación, de donde sale el autor, no se trata aquí: es de [U-N3.6](#u-n3-6)<!-- etapa 6 -->, en la parte 3 de esta guía.

**Para quién.** El practicante del perfil C del Plan (acceso y trazabilidad), que escribe la fecha y el autor de toda escritura (escenarios E1 y E2: el alta del tramo y la del bacheo), y el del perfil A (red, mapa y respaldo), que retira tramos y deja que el técnico los corrija desde QGIS con su propia cuenta (E3). Sirve en el compromiso para la vía de la aplicación y en los Bloques para QGIS (contexto C3), y vale también para filas cargadas a medias (contexto C5). Los escenarios (E1 a E7) y los contextos (C1 a C5) son los del marco de referencia: [escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->.

**Qué deja.** Diseñar las columnas de fecha y autor y la marca de baja de una tabla, escribir la regla que las protege donde la cumplan las dos vías, y mostrar con una prueba por vía, contra una base PostgreSQL real, que se cumplen. Se comprueba reproduciendo los pasos 3, 7 y 8 de EJ-N2.11 contra su `SALIDA.md`, y con el punto 5 de la definición de terminado del Plan (Anexo B): «Toda escritura que produce queda con fecha y autor».

**Qué hay que saber antes.**
- [U-N2.2](#u-n2-2) (esta guía, «PostgreSQL con PostGIS desde .NET»), sobre todo [T-N2.2.2](#t-n2-2-2): qué es una cuenta de la base y un permiso, y por qué cada vía entra con la suya.
- [U-N2.3](#u-n2-3) (esta guía, «Evolución versionada del esquema»): generar una migración, leer su SQL antes de aplicarla y editarla a mano con un comentario.
- [T-N2.1.1](#t-n2-1-1) (esta guía): la propiedad en la sombra y el conversor de valor del código; [T-N2.1.5](#t-n2-1-5): la consulta de sólo lectura.
- [T-N2.8.3](#t-n2-8-3) (esta guía): leer el SQL que manda EF Core; las pruebas de este capítulo lo imprimen.
- [U-N3.6](#u-n3-6)<!-- etapa 6 --> (guía 1, parte 3, «Identidad en la trazabilidad»), sólo para la prueba de que un autor que llega en el cuerpo del pedido no cuenta: este capítulo deja el lugar donde entra la identidad, y esa prueba se escribe cuando la identidad exista. Es el corte del ciclo entre las dos unidades: primero las columnas de fecha y autor (aquí), después la identidad (U-N3.6), y al final la prueba de autor por vía (aquí).
- La historia HC-8 («Fecha y autor sin suplantación»), HC-4 (modificar un tramo) y los datos del caso se dan hechos en `Caso-De-Estudio.md` (§3.2, §3.1 y §4.5).

**Ejemplo base: EJ-N2.11, fecha, autor y baja lógica del tramo.** Atraviesa el capítulo: [T-N2.5.1](#t-n2-5-1) usa su trazabilidad y [T-N2.5.2](#t-n2-5-2) su baja.
- **Estado:** AC, construido y corrido el 2026-12-09, con `SALIDA.md`. La prueba de autor con identidad (un autor en el cuerpo del pedido que no cuenta) está en EJ-N3.15 ([U-N3.6](#u-n3-6)<!-- etapa 6 -->); la cita [T-N2.5.1](#t-n2-5-1), parte 4.
- **Qué demuestra:** que la fecha la pone la base, venga de donde venga la escritura; que el autor de la aplicación sale de la identidad y que una cuenta que no es la de la aplicación firma con su nombre aunque la fila traiga otro; que el alta no se reescribe; que un tramo dado de baja desaparece de las consultas de EF Core y sigue en la base, donde QGIS lo ve; y que ninguna vía puede borrar.
- **Precondiciones:** las de EJ-N2.7: la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403` (el SDK de `global.json`), la herramienta local `dotnet-ef` 10.0.12 y una base `postgis/postgis:18-3.7` en un contenedor; dos variables de entorno, nunca en el repositorio: `ConnectionStrings__Tramos` (la aplicación y `dotnet ef`) y `ConnectionStrings__TramosPruebas` (las pruebas, con una cuenta que pueda crear bases y roles).
- **Resultado esperado:** sin base, 65 pruebas en verde (40 en Domain, 8 en Application, 15 en Infrastructure y 2 en WebAPI); con base, 85, porque se suman las 20 de la categoría `Base` (7 heredadas de EJ-N2.7 y 13 de la trazabilidad); sin la variable de las pruebas, esas 20 quedan ignoradas, no fallan.
- **Es una copia que crece:** la carpeta es la de EJ-N2.7 completo, el ejemplo base de [U-N2.1](#u-n2-1) (modelo, proveedor y migración `Inicial`), más la migración `Trazabilidad`. No trae la línea del tramo de EJ-N2.10.
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja/` del repositorio de guías, con `README.md` y `SALIDA.md` (pasos 0 a 14), corrida del 2026-12-09 con el SDK 10.0.403 y `postgis/postgis:18-3.7` (PostgreSQL 18 con PostGIS 3.7; digest `sha256:d15ce49573815bae77db4299ef43571efe5cb334eb9002a761492b6ce3f21269`, en `SALIDA.md`, «Qué se corrió»); revisión `aa7a889`.

```mermaid
flowchart LR
  P[Persona en el panel o la API] -->|identidad| A[Aplicación<br/>IAutorActual + AutorInterceptor<br/>filtro de la baja]
  A -->|cuenta app_tramos<br/>rol tramos_aplicacion| B[(Tabla Tramos<br/>disparador de la trazabilidad<br/>sin DELETE para nadie)]
  Q[Técnico en QGIS] -->|su cuenta, carla_qgis<br/>rol tramos_qgis| B
```

Las dos flechas llegan a la misma tabla, y sólo una pasa por el código de la aplicación. Por eso lo que tiene que valer para las dos (la fecha, el autor de quien no es la aplicación, el alta que no se reescribe, que nadie borre) está en la base, y lo que es de la aplicación (de qué persona es el autor, qué consultas no ven lo retirado) está en Infrastructure.

**Temas.** [T-N2.5.1 Fecha y autor](#t-n2-5-1) · [T-N2.5.2 Baja lógica](#t-n2-5-2)

<a id="t-n2-5-1"></a>
### T-N2.5.1 Fecha y autor

Marca PPS: esencial (desde la aplicación) · complementario (desde QGIS) · Escenarios: E1, E2, E3 · Ejemplos: EJ-N2.11 (AC: trazabilidad por las dos vías, corrida el 2026-12-09, con `SALIDA.md`; ver la apertura); EJ-N3.15 (E: ver [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->; la parte 4 cita su prueba de autor con identidad)

#### 1. Resumen ejecutivo

**Qué se aprende.** A guardar quién dio de alta y quién modificó por última vez cada tramo, y cuándo, de modo que ni la aplicación ni QGIS puedan poner una fecha a gusto ni firmar a nombre de otro, y a probarlo con una prueba por vía.

**Qué se necesita.** El modelo y la migración `Inicial` de EJ-N2.7 ([U-N2.1](#u-n2-1)), las cuentas por vía de [T-N2.2.2](#t-n2-2-2), saber generar y editar una migración ([U-N2.3](#u-n2-3)) y una base PostgreSQL en un contenedor.

El Plan de Trabajo de la PPS lo pide en su Anexo C («Trazabilidad»): «Toda alta o modificación de datos del negocio —zona, ruta, tramo, elementos y catálogos— queda con la fecha y el autor de su creación y de su última modificación, venga del panel, de la interfaz de programación o de QGIS»; «La fecha la pone el servidor»; «Nadie puede registrar una escritura a nombre de otra persona ni alterar la fecha y el autor de creación, y una prueba automatizada lo demuestra»; y «No se guardan los valores anteriores». Son cuatro datos por fila, y una sola dificultad: QGIS escribe en la tabla sin pasar por la aplicación, así que una regla escrita sólo en C# no lo alcanza. El Plan lo dice al hablar de las pruebas: «parte de las reglas que protegen el dato viven en la base» (§2.4, «Tecnología y arquitectura propuestas»). Esta sección reparte el trabajo: la base pone la fecha, protege el alta y firma a quien no es la aplicación; la aplicación pone el autor que le da la identidad. Cómo se reparte en el proyecto lo decide el ADR de la tarea 3 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->); EJ-N2.11 muestra una forma, medida.

#### 2. Definición

**¿Quién cambió este tramo y cuándo, aunque haya sido desde QGIS?**

**Respuesta: lo dicen cuatro columnas de la fila, la fecha y el autor del alta y de la última modificación, que llena alguien en quien no hace falta confiar.**

Resuelve poder responder, mirando la fila, quién cargó el tramo y quién lo tocó por última vez. Las cuatro columnas son la **trazabilidad** del tramo. El autor es el nombre de la cuenta de la persona (`ana.carga`), no su nombre real; el caso lo trata como dato personal: «no va en las capas publicadas y sólo se muestra con sesión» (`Caso-De-Estudio.md` §4.5). **Qué no es:** un historial de valores. La fila dice quién la cambió por última vez, no qué decía antes: el Plan dice «No se guardan los valores anteriores». Saber qué superficie tenía el tramo la semana pasada pediría otra tabla, con una fila por cambio, y no se construye. Tampoco es el registro del SQL de [T-N2.8.3](#t-n2-8-3), que muestra lo que mandó la aplicación y no lo que hizo QGIS.

**¿Qué fecha vale, la del que escribe o la del que guarda?**

**Respuesta: la del reloj de la base, `now()`, que la base pone en cada alta y en cada modificación, aunque la fila traiga otra.**

Resuelve que nadie pueda fechar un cambio a gusto, ni por error (el reloj de una computadora atrasada) ni a propósito. `now()` es la hora del comienzo de la transacción: la documentación lo describe como «Current date and time (start of current transaction)» ([*Date/Time Functions and Operators*](https://www.postgresql.org/docs/18/functions-datetime.html), PostgreSQL 18). Y en EF Core, «all changes in a single call to `SaveChanges` are applied in a transaction» ([*Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions)). Por eso los tramos que se guardan en un mismo `SaveChanges` comparten el instante: se deduce de las dos páginas, no se midió. El Plan dice «La fecha la pone el servidor»; en EJ-N2.11 ese servidor es el de la base, porque es el único que ven las dos vías (criterio de esta guía: el servidor de la aplicación no ve las escrituras de QGIS). **Qué no es:** el valor por defecto de la columna. `DEFAULT (now())` sólo actúa cuando la fila llega sin ese dato: si QGIS manda `2000-01-01`, el valor por defecto no se usa. Lo que pisa la fecha que mandaron es otra pieza, la siguiente.

**¿Qué pieza corrige cada fila que entra en una tabla antes de guardarla, venga del programa que venga?**

**Respuesta: un disparador (*trigger*), una función que la base ejecuta sola antes de guardar cada fila que se inserta o se modifica, y que puede cambiar la fila antes de guardarla.**

Resuelve llevar la regla al único lugar por donde pasan las dos vías. La documentación de PostgreSQL lo dice para los disparadores de fila que corren antes (`BEFORE`): «Returning a row value different from the original value of `NEW` alters the row that will be inserted or updated» ([*Trigger Functions*](https://www.postgresql.org/docs/18/plpgsql-trigger.html), PostgreSQL 18, la que corre el ejemplo). `NEW` es la fila que está por guardarse y `OLD`, la que estaba. **Qué no es:** un interceptor de EF Core (abajo). El interceptor sólo ve lo que pasa por `SaveChanges` de la aplicación; el disparador ve también el `INSERT` que manda QGIS. Y no es una restricción `CHECK` ([T-N2.1.4](#t-n2-1-4)): la restricción rechaza una fila, y el disparador la corrige.

**¿Cómo sabe la base si el autor que llega es de confiar, si la aplicación firma por muchas personas con una sola cuenta?**

**Respuesta: por el rol de la cuenta con que se abrió la sesión: si pertenece al rol de la aplicación, la base guarda el autor que manda; si no, guarda el nombre de esa cuenta.**

Resuelve la mitad de «sin suplantación» que puede resolver la base. Todas las personas que usan el panel escriben con la cuenta de la aplicación ([T-N2.2.2](#t-n2-2-2)), así que la base no las distingue: tiene que creerle a la aplicación, que toma el autor de la identidad. Al técnico de QGIS, en cambio, la base lo conoce por su cuenta y no necesita creerle nada. En PostgreSQL, un **rol** es un usuario o un grupo de usuarios; `pg_has_role(usuario, rol, 'MEMBER')` responde si el usuario pertenece al rol, y `MEMBER` «denotes direct or indirect membership in the role»; `session_user` «Returns the session user's name», la cuenta con que se abrió la conexión ([*System Information Functions*](https://www.postgresql.org/docs/18/functions-info.html), PostgreSQL 18). **Qué no es:** la autorización de la aplicación (los niveles 1 y 2, [U-N3.4](#u-n3-4)<!-- etapa 6 -->), que la base no ve. Tampoco es `current_user`, que la misma página describe como el usuario «of the current execution context» y que puede cambiar dentro de una sesión; si en este caso daría lo mismo, no se corrió: SIN VERIFICAR.

**¿Cómo consigue la aplicación que toda escritura lleve el autor sin que cada caso de uso tenga que acordarse?**

**Respuesta: con un interceptor de EF Core que, antes de cada `SaveChanges`, escribe el autor en los tramos que se dan de alta o se modifican, y lo toma de un puerto que da la identidad (`IAutorActual`).**

Un **interceptor** es una clase que EF Core llama en momentos fijos de su trabajo: «EF Core interceptors enable interception, modification, and/or suppression of EF Core operations. This includes … higher-level operations, such as calls to SaveChanges» ([*Interceptors*](https://learn.microsoft.com/en-us/ef/core/logging-events-diagnostics/interceptors)). Resuelve que el autor no dependa de la memoria de quien escribe un caso de uso nuevo. El puerto `IAutorActual` está en Application, como `IUnidadDeTrabajo` ([T-N2.1.3](#t-n2-1-3)): Infrastructure lo usa, y quien conoce la identidad lo implementa. **Qué no es:** un campo del pedido ni una propiedad de `Tramo`. Si el autor viniera en el cuerpo del pedido, cualquiera podría firmar por otro; eso lo prueba EJ-N3.15, con la identidad de [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 --> (la parte 4 lo cita). Tampoco alcanza a toda escritura de la aplicación, sólo a la que pasa por `SaveChanges`: `ExecuteUpdate` guarda «without using EF's traditional change tracking and `SaveChanges()` method» ([*ExecuteUpdate and ExecuteDelete*](https://learn.microsoft.com/en-us/ef/core/saving/execute-insert-update-delete)), y lo mismo pasa con el SQL propio. Como la cuenta de la aplicación está en `tramos_aplicacion`, el disparador tampoco le pone autor a ese `UPDATE`, y la fila queda firmada por el autor anterior, sin error; la fecha sí cambia, porque la pone la base. Lo mide la prueba `Limite_ExecuteUpdate_no_pasa_por_el_interceptor_y_queda_el_autor_anterior` (parte 4). Cómo se cubre esa escritura es una decisión del ADR de la tarea 3 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->). Y `Tramo` no tiene las cuatro columnas: son propiedades en la sombra ([T-N2.1.1](#t-n2-1-1)), porque quién escribió no es una regla del tramo sino un dato de la persistencia. Quien viene de Spring conoce la misma idea en Spring Data: «`@CreatedBy` and `@LastModifiedBy` to capture the user who created or modified the entity», con una interfaz `AuditorAware<T>` «to tell the infrastructure who the current user or system interacting with the application is» ([*Auditing*](https://docs.spring.io/spring-data/jpa/reference/auditing.html), Spring Data JPA 4.2.0); `IAutorActual` cumple el papel de `AuditorAware`.

El artefacto que deja esta sección, la tabla del tramo con sus cuatro columnas protegidas, es el que usa la pregunta siguiente: si ninguna vía puede borrar una fila, ¿cómo se retira un tramo? ([T-N2.5.2](#t-n2-5-2)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta y la corrección del tramo (HC-2 y HC-4) dejan el autor de la identidad y la fecha de la base | C3: es la parte esencial, la del compromiso; su prueba es contra la base real ([U-N5.4](#u-n5-4)<!-- etapa 6 -->, guía 2) |
| E2 | El bacheo lleva las mismas cuatro columnas (HC-8, último criterio): la misma receta sobre su tabla | Ningún ejemplo de esta guía la aplica al bacheo; la integración ID-1 sí, desde el incremento I4: las cuatro columnas en el bacheo y su lectura por la API, con su salida (`SALIDA-I4.md`) |
| E3 | El técnico corrige desde QGIS con su cuenta, y la base firma con ella aunque la fila traiga otro autor | C3: complementario, de los Bloques; QGIS se conecta en [U-N9.3](#u-n9-3)<!-- etapa 6 -->. C5: una fila que QGIS carga a medias también recibe fecha y autor |
| E4 | Los roles, los permisos y el disparador viajan en la migración: toda base que se actualiza los tiene, también la de otra computadora | Las cuentas con contraseña no viajan: las crea quien administra la base, y tienen que existir antes de restaurar un volcado ([U-N2.6](#u-n2-6)) |
| E5, E6 · No aplica | E5 es de la guía 7 y E6 no tiene base propia en la guía 1 | — |
| E7 | Elegir dónde vive la regla (la base, la aplicación o las dos) es una decisión de arquitectura: va al ADR de la tarea 3 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->), que sigue abierto en [U-N1.7](#u-n1-7)<!-- etapa 6 --> | — |

En C1: con el desarrollo tradicional (B), la regla sale de la historia HC-8 y del ADR; con SDD (C), la especificación trae los casos «dado, cuando, entonces» de HC-8, y la guía 2 los convierte en pruebas contra la base. El mecanismo y las pruebas son los mismos.

#### 4. Ejemplos concretos

**EJ-N2.11, la trazabilidad (AC; ver la apertura).** Precondiciones: las de la apertura, y la base migrada con `Inicial` y `Trazabilidad`. Las cuentas `app_tramos` (en el rol `tramos_aplicacion`) y `carla_qgis` (en el rol `tramos_qgis`), su clave y los autores `ana.carga` y `beto.carga` son ILUSTRATIVOS: los crea la preparación de las pruebas. La vía QGIS se prueba con SQL directo y la cuenta `carla_qgis`, como lo mandaría QGIS al guardar una capa; QGIS mismo no se corrió.

**Cómo se corre** (los pasos 3, 7 y 8 que pide «Qué deja», con las órdenes de `SALIDA.md`: «Qué se corrió» y la línea `$` de cada paso). Los dos contenedores, desde la raíz del repositorio de guías; la base deja los datos en memoria (se borran al pararla), y el usuario y la clave son ILUSTRATIVOS (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
# la base: sin puertos publicados y con los datos en memoria (se borran al pararla)
docker run -d --rm --name ej-n2-11-pg -e POSTGRES_PASSWORD=guias \
  --tmpfs /var/lib/postgresql postgis/postgis:18-3.7

# el SDK, en la red de la base: la ve en localhost:5432
docker run --rm -it --network container:ej-n2-11-pg -v "$PWD":/repo \
  -w /repo/Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  -e "ConnectionStrings__Tramos=Host=localhost;Port=5432;Database=tramos;Username=postgres;Password=guias" \
  -e "ConnectionStrings__TramosPruebas=Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias" \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash

# al terminar
docker stop ej-n2-11-pg
```

En el contenedor del SDK, en la carpeta del ejemplo. `SALIDA.md` muestra las órdenes sin las comillas del filtro y del registrador; se escriben con ellas:

```bash
dotnet tool restore
dotnet build
# paso 3: el SQL de Trazabilidad, leído antes de aplicarlo
dotnet ef migrations script Inicial Trazabilidad --project src/EJ-N2.11.Tramos.Infrastructure \
  --startup-project src/EJ-N2.11.Tramos.WebAPI --no-build
# paso 7: las pruebas de Infrastructure que no piden base, con su salida
dotnet test tests/EJ-N2.11.Tramos.Infrastructure.Tests --no-build --filter "FullyQualifiedName~Migracion" \
  --logger "console;verbosity=detailed" -nologo
# paso 8: las pruebas de la trazabilidad, con base y con su salida
dotnet test tests/EJ-N2.11.Tramos.Infrastructure.Tests --no-build --filter "FullyQualifiedName~TrazabilidadTests" \
  --logger "console;verbosity=detailed" -nologo
```

La base `tramos` de las precondiciones se crea y se migra con `dotnet ef database update --project src/EJ-N2.11.Tramos.Infrastructure --startup-project src/EJ-N2.11.Tramos.WebAPI` (paso 5, orden del `README.md` del ejemplo); las pruebas del paso 8 no la usan: cada una crea y borra `tramos_pruebas`.

**1. Las columnas, en la configuración del tramo.** Lo que se suma a `TramoConfiguration.cs` de EJ-N2.7, en `src/EJ-N2.11.Tramos.Infrastructure/Persistence/Configurations/`:

```csharp
// Trazabilidad: fecha y autor del alta y de la última modificación, en propiedades en la sombra (Tramo no
// las tiene). Las fechas las genera la base: EF Core no las manda en el INSERT ni en el UPDATE, y las lee
// de vuelta (RETURNING). Los autores los manda la aplicación (AutorInterceptor) y la base los controla.
builder.Property<DateTimeOffset>(ColumnasDeTrazabilidad.FechaDeAlta)
    .HasDefaultValueSql("now()")
    .ValueGeneratedOnAdd();
builder.Property<DateTimeOffset>(ColumnasDeTrazabilidad.FechaDeModificacion)
    .HasDefaultValueSql("now()")
    .ValueGeneratedOnAddOrUpdate();
builder.Property<string>(ColumnasDeTrazabilidad.AutorDelAlta)
    .HasMaxLength(ColumnasDeTrazabilidad.LargoDelAutor)
    .IsRequired();
builder.Property<string>(ColumnasDeTrazabilidad.AutorDeLaModificacion)
    .HasMaxLength(ColumnasDeTrazabilidad.LargoDelAutor)
    .IsRequired();
```

`ValueGeneratedOnAdd` y `ValueGeneratedOnAddOrUpdate` le dicen a EF Core que esas columnas las llena la base: no las manda y, después de guardar, las lee, con un `RETURNING` al final del `INSERT` o del `UPDATE`, que hace que la base devuelva esas columnas de la fila guardada. Los nombres, en una clase propia:

```csharp
// src/EJ-N2.11.Tramos.Infrastructure/Persistence/Trazabilidad/ColumnasDeTrazabilidad.cs
namespace Tramos.Infrastructure.Persistence.Trazabilidad;

/// <summary>
/// Las cuatro columnas de la trazabilidad del tramo. Son propiedades «en la sombra»: existen en el modelo y en
/// la tabla, pero no en la clase Tramo. No se guardan los valores anteriores: es la última modificación.
/// </summary>
public static class ColumnasDeTrazabilidad
{
    public const string FechaDeAlta = "FechaDeAlta";
    public const string AutorDelAlta = "AutorDelAlta";
    public const string FechaDeModificacion = "FechaDeModificacion";
    public const string AutorDeLaModificacion = "AutorDeLaModificacion";

    /// <summary>El largo del nombre de cuenta que se guarda como autor.</summary>
    public const int LargoDelAutor = 100;

    /// <summary>El rol de la base al que pertenece la cuenta de la aplicación. Lo crea la migración Trazabilidad.</summary>
    public const string RolDeLaAplicacion = "tramos_aplicacion";
}
```

Los comentarios de los archivos están acortados aquí; el texto completo está en la carpeta.

**2. El autor de la aplicación.** El puerto, en Application, y el interceptor que lo usa, en Infrastructure:

```csharp
// src/EJ-N2.11.Tramos.Application/IAutorActual.cs
namespace Tramos.Application;

/// <summary>
/// Quién está escribiendo: el nombre de cuenta de la persona. Lo implementa quien conoce la identidad
/// (en la API, la del usuario autenticado). El autor sale de la identidad, nunca del cuerpo del pedido.
/// </summary>
public interface IAutorActual
{
    /// <summary>El nombre de la cuenta. Si no hay identidad, lanza: sin autor no se escribe.</summary>
    string NombreDeCuenta { get; }
}
```

```csharp
// src/EJ-N2.11.Tramos.Infrastructure/Persistence/Trazabilidad/AutorInterceptor.cs
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Diagnostics;
using Tramos.Application;
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence.Trazabilidad;

/// <summary>Antes de cada SaveChanges, anota el autor en los tramos que se dan de alta o se modifican.</summary>
public class AutorInterceptor : SaveChangesInterceptor
{
    private readonly IAutorActual _autor;

    public AutorInterceptor(IAutorActual autor) => _autor = autor;

    public override InterceptionResult<int> SavingChanges(DbContextEventData eventData, InterceptionResult<int> result)
    {
        AnotarAutor(eventData.Context);
        return result;
    }

    public override ValueTask<InterceptionResult<int>> SavingChangesAsync(
        DbContextEventData eventData, InterceptionResult<int> result, CancellationToken cancellationToken = default)
    {
        AnotarAutor(eventData.Context);
        return ValueTask.FromResult(result);
    }

    private void AnotarAutor(DbContext? context)
    {
        if (context is null)
            return;

        foreach (var entrada in context.ChangeTracker.Entries<Tramo>())
        {
            if (entrada.State == EntityState.Added)
            {
                entrada.Property(ColumnasDeTrazabilidad.AutorDelAlta).CurrentValue = _autor.NombreDeCuenta;
                entrada.Property(ColumnasDeTrazabilidad.AutorDeLaModificacion).CurrentValue = _autor.NombreDeCuenta;
            }
            else if (entrada.State == EntityState.Modified)
            {
                entrada.Property(ColumnasDeTrazabilidad.AutorDeLaModificacion).CurrentValue = _autor.NombreDeCuenta;
            }
        }
    }
}
```

El interceptor lee los estados `Added` y `Modified` del seguimiento de cambios ([T-N2.7.2](#t-n2-7-2)). Mientras no exista la identidad, el autor es uno que no inventa nada:

```csharp
// src/EJ-N2.11.Tramos.Infrastructure/Persistence/Trazabilidad/SinAutor.cs
using Tramos.Application;

namespace Tramos.Infrastructure.Persistence.Trazabilidad;

/// <summary>El autor cuando todavía nadie dijo quién escribe: no inventa uno, lanza.</summary>
public class SinAutor : IAutorActual
{
    public string NombreDeCuenta => throw new InvalidOperationException(
        "No hay autor: falta registrar IAutorActual con la identidad de quien escribe. Sin autor no se escribe.");
}
```

Y en `DependencyInjection.cs` de Infrastructure, el contexto lleva el interceptor, y `SinAutor` queda registrado sólo si nadie registró otro (`TryAddScoped`):

```csharp
services.AddDbContext<TramosDbContext>((proveedor, opciones) => opciones
    .UseNpgsql(cadenaDeConexion ?? throw new InvalidOperationException(
        "Falta la cadena de conexión «Tramos» (variable de entorno ConnectionStrings__Tramos)."))
    .AddInterceptors(proveedor.GetRequiredService<AutorInterceptor>()));

services.TryAddScoped<IAutorActual, SinAutor>();
services.AddScoped<AutorInterceptor>();
```

**3. Lo que EF Core no genera, escrito a mano en la migración.** `dotnet ef migrations add Trazabilidad` generó las cinco columnas ([U-N2.3](#u-n2-3)); al final de `Up` se sumó este SQL con `migrationBuilder.Sql` (el `.Designer.cs` y la instantánea no se tocan). Es el que la herramienta muestra al leer la migración antes de aplicarla (`SALIDA.md`, paso 3):

```sql
ALTER TABLE "Tramos" ALTER COLUMN "AutorDelAlta" DROP DEFAULT,
                     ALTER COLUMN "AutorDeLaModificacion" DROP DEFAULT;

DO $$
BEGIN
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'tramos_aplicacion') THEN
    CREATE ROLE tramos_aplicacion NOLOGIN;
  END IF;
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'tramos_qgis') THEN
    CREATE ROLE tramos_qgis NOLOGIN;
  END IF;
END $$;

GRANT SELECT ON "Zonas", "Rutas" TO tramos_aplicacion, tramos_qgis;
GRANT SELECT, INSERT, UPDATE ON "Tramos" TO tramos_aplicacion, tramos_qgis;

CREATE FUNCTION tramos_trazabilidad() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF TG_OP = 'INSERT' THEN
    NEW."FechaDeAlta" := now();
  ELSE
    NEW."FechaDeAlta" := OLD."FechaDeAlta";
    NEW."AutorDelAlta" := OLD."AutorDelAlta";
  END IF;
  NEW."FechaDeModificacion" := now();
  IF NOT pg_has_role(session_user, 'tramos_aplicacion', 'MEMBER') THEN
    IF TG_OP = 'INSERT' THEN
      NEW."AutorDelAlta" := session_user;
    END IF;
    NEW."AutorDeLaModificacion" := session_user;
  END IF;
  RETURN NEW;
END $$;

CREATE TRIGGER "TR_Tramos_Trazabilidad" BEFORE INSERT OR UPDATE ON "Tramos"
  FOR EACH ROW EXECUTE FUNCTION tramos_trazabilidad();
```

Leído por partes: `DO $$ … $$` corre un bloque de código una sola vez, al aplicar la migración, y aquí crea los roles sólo si no existen; los roles `NOLOGIN` son grupos, no cuentas (las cuentas de cada persona o programa se suman a uno de ellos); ninguno de los dos tiene `DELETE` ([T-N2.5.2](#t-n2-5-2)); la función está escrita en `plpgsql`, el lenguaje de procedimientos de PostgreSQL, donde `:=` asigna un valor y `TG_OP` es la «operation for which the trigger was fired» ([*Trigger Functions*](https://www.postgresql.org/docs/18/plpgsql-trigger.html)), aquí `'INSERT'` o `'UPDATE'`; el disparador pone las dos fechas con el reloj de la base, en una modificación repone la fecha y el autor del alta que ya estaban, y a quien no es la aplicación le pone su propio nombre. Al principio de `Down`, lo que lo deshace: `DROP TRIGGER`, `DROP FUNCTION` y `REVOKE`, y después borra las cinco columnas; los roles quedan, porque son del servidor y pueden servir a otras bases. El SQL que genera `dotnet ef migrations script Trazabilidad Inicial` trae eso mismo, más el `DELETE` de la fila de `Trazabilidad` en el historial, y ningún `DROP ROLE` (`SALIDA.md`, paso 12); aplicarlo sobre una base no se corrió: SIN VERIFICAR.

⚠ **Los permisos de la tabla entera son una simplificación.** `GRANT SELECT, INSERT, UPDATE ON "Tramos"` les da a las dos vías todas las columnas. EJ-N2.11 no trae la línea del tramo, y para mostrar la trazabilidad alcanza; pero contradice lo que enseña [T-N2.2.2](#t-n2-2-2), los permisos por columna, y la tabla de cuentas del Plan, que a la cuenta de técnico le niega «Modificar otros datos» (Anexo C, «Qué puede hacer cada cuenta»). Con este permiso, la cuenta de QGIS podría cambiar la superficie o deshacer una baja; no se midió: SIN VERIFICAR. Cuando el ejemplo se junte con la línea de EJ-N2.10, rigen los permisos por columna de [T-N2.2.2](#t-n2-2-2).

⚠ **Trampa: el valor por defecto `''` de los autores.** La migración generada agrega los autores con `NOT NULL DEFAULT ''`, para que las filas que ya existían reciban la columna obligatoria. Si se deja, una fila sin autor entra con autor vacío: en una corrida anterior al `DROP DEFAULT`, la prueba `Falla_sin_autor_no_se_escribe` quedó en rojo con `Expected: <Npgsql.PostgresException> But was: null` (`SALIDA.md`, «Lo que sirve a quien escribe»). Por eso el SQL a mano empieza quitándolo. Las filas que ya existían antes de la migración quedarían con autor vacío, porque la columna se agrega con ese valor por defecto: se deduce del código generado, no se midió (SIN VERIFICAR). Es un dato que no se puede inventar.

**4. Las pruebas, una por vía.** Doce pruebas con base, en `tests/EJ-N2.11.Tramos.Infrastructure.Tests/ConBase/TrazabilidadTests.cs`, con la categoría `Base`. Cada una crea la base, la migra con la cuenta de administración y crea las dos cuentas de login. Ésta es la preparación, la parte de la clase que no es una prueba (sin los `using`):

```csharp
[Category("Base")]
[NonParallelizable]
public class TrazabilidadTests
{
    private const string CuentaDeLaAplicacion = "app_tramos";
    private const string CuentaDeQgis = "carla_qgis";
    private const string ClaveDePrueba = "guias"; // ILUSTRATIVA, sólo para el contenedor de prueba

    private string _administrador = "";
    private string _aplicacion = "";
    private string _qgis = "";
    private readonly RegistroDeSql _sql = new();

    [OneTimeSetUp]
    public void LeerLaConexion()
    {
        _administrador = Environment.GetEnvironmentVariable(BaseMigradaTests.Variable) ?? "";
        if (_administrador == "")
            Assert.Ignore($"Sin base: falta la variable {BaseMigradaTests.Variable}.");
        _aplicacion = ConCuenta(CuentaDeLaAplicacion);
        _qgis = ConCuenta(CuentaDeQgis);
    }

    private string ConCuenta(string cuenta) =>
        new NpgsqlConnectionStringBuilder(_administrador) { Username = cuenta, Password = ClaveDePrueba }.ConnectionString;

    /// <summary>Un contexto de la aplicación: su cuenta de base y el autor que da la identidad.</summary>
    private TramosDbContext DeLaAplicacion(IAutorActual autor) =>
        new(new DbContextOptionsBuilder<TramosDbContext>()
            .UseNpgsql(_aplicacion)
            .LogTo(_sql.Filtro, _sql.Registrar)
            .AddInterceptors(new AutorInterceptor(autor))
            .Options);

    private TramosDbContext DeLaAplicacion(string autor) => DeLaAplicacion(new AutorFijo(autor));

    [SetUp]
    public async Task BaseMigradaConCuentasAsync()
    {
        _sql.Mostrar = false;
        // Las conexiones que quedaron abiertas en el pool, con otra cuenta, no dejarían borrar la base.
        NpgsqlConnection.ClearAllPools();
        await using (var db = new TramosDbContext(new DbContextOptionsBuilder<TramosDbContext>()
                         .UseNpgsql(_administrador).Options))
        {
            await db.Database.EnsureDeletedAsync();
            await db.Database.MigrateAsync();
            db.Zonas.AddRange(Zona.Crear(1, "Zona Norte"), Zona.Crear(2, "Zona Sur"));
            db.Rutas.AddRange(
                Ruta.Crear("RN9999", "Ruta de ejemplo", 1),
                Ruta.Crear("RN9998", "Ruta del puerto", 1),
                Ruta.Crear("RH0001", "Ruta del sur", 2));
            await db.SaveChangesAsync();
        }
        await EjecutarAsync(_administrador, $"""
            DO $$
            BEGIN
              IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = '{CuentaDeLaAplicacion}') THEN
                CREATE ROLE {CuentaDeLaAplicacion} LOGIN PASSWORD '{ClaveDePrueba}' IN ROLE tramos_aplicacion;
              END IF;
              IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = '{CuentaDeQgis}') THEN
                CREATE ROLE {CuentaDeQgis} LOGIN PASSWORD '{ClaveDePrueba}' IN ROLE tramos_qgis;
              END IF;
            END $$;
            """);
        _sql.Mostrar = true;
        _sql.Limpiar();
    }

    [TearDown]
    public void CerrarLasConexiones() => NpgsqlConnection.ClearAllPools();
```

Las tres cadenas salen de una sola variable, la de administración: `ConCuenta` copia esa cadena y le cambia el usuario y la clave. `CREATE ROLE … LOGIN … IN ROLE` crea una cuenta que puede abrir sesión y la suma al rol que creó la migración; es lo que en el proyecto hace quien administra la base, una vez, con una clave que no va al repositorio. `RegistroDeSql` y `AutorFijo` son ayudantes de las pruebas: el primero imprime el SQL que manda EF Core ([T-N2.8.3](#t-n2-8-3)), y el segundo es un `IAutorActual` que devuelve el nombre que se le da.

Ésta es la prueba de la vía QGIS, entera:

```csharp
[Test]
public async Task Alta_desde_QGIS_firma_con_la_cuenta_de_la_persona_aunque_la_fila_traiga_otro_autor()
{
    var id = Guid.NewGuid();
    // Como lo guardaría QGIS, con la cuenta de la persona; la fila trae otro autor y otra fecha, y no trae la baja.
    await EjecutarAsync(_qgis, $"""
        INSERT INTO "Tramos" ("Id", "Codigo", "Superficie", "ProgresivaOrigenKm", "ProgresivaDestinoKm", "RutaCodigo",
                              "FechaDeAlta", "AutorDelAlta", "AutorDeLaModificacion")
        VALUES ('{id}', 'RN99990030', 2, 12.5, 20, 'RN9999', '2000-01-01T00:00:00Z', 'ana.carga', 'ana.carga')
        """);

    var fila = await TrazaAsync(id);
    Linea($"QGIS mandó «ana.carga» y 2000-01-01; en la base: {fila}");
    Assert.That(fila.AutorDelAlta, Is.EqualTo(CuentaDeQgis));
    Assert.That(fila.AutorDeLaModificacion, Is.EqualTo(CuentaDeQgis));
    Assert.That(fila.FechaDeAlta.Year, Is.Not.EqualTo(2000));
    Assert.That(fila.DadoDeBaja, Is.False);
}
```

`EjecutarAsync`, `TrazaAsync` y `Linea` son ayudantes del mismo archivo: mandan SQL con una cuenta, leen las cuatro columnas de una fila e imprimen una línea. Lo que salió (`SALIDA.md`, paso 8), por vía. Es un extracto: se omiten las consultas previas al alta y los valores de los parámetros `@p0` a `@p7`, y los dos rótulos `--` son agregados:

```text
-- la aplicación, con el caso de uso del alta y el autor «ana.carga»
SQL> INSERT INTO "Tramos" ("Id", "AutorDeLaModificacion", "AutorDelAlta", "Codigo", "ProgresivaDestinoKm", "ProgresivaOrigenKm", "RutaCodigo", "Superficie")
     VALUES (@p0, @p1, @p2, @p3, @p4, @p5, @p6, @p7)
     RETURNING "DadoDeBaja", "FechaDeAlta", "FechaDeModificacion";
En la base: RN99990020 · alta 2026-12-09T10:04:19.0084090+00:00 por ana.carga · modificación 2026-12-09T10:04:19.0084090+00:00 por ana.carga · baja = False
Reloj de la base antes del alta: 2026-12-09T10:04:18.7705650+00:00; después: 2026-12-09T10:04:19.0190640+00:00

-- QGIS, con la cuenta carla_qgis
QGIS mandó «ana.carga» y 2000-01-01; en la base: RN99990030 · alta 2026-12-09T10:04:19.1505760+00:00 por carla_qgis · modificación 2026-12-09T10:04:19.1505760+00:00 por carla_qgis · baja = False
```

El `INSERT` de la aplicación no nombra ninguna fecha y las lee de vuelta con `RETURNING`; la fecha de alta quedó entre las dos lecturas del reloj de la base, y en el alta las dos fechas son iguales. QGIS mandó otro autor y una fecha del año 2000, y la base guardó su cuenta y su reloj. Las otras pruebas de la trazabilidad, con su línea de salida:

| Prueba | Qué muestra | Salida (`SALIDA.md`, paso 8) |
| --- | --- | --- |
| `La_fecha_la_pone_la_base_aunque_quien_escribe_mande_otra` | La cuenta de la aplicación, por SQL, manda `2000-01-01` en las dos fechas | `Mandó 2000-01-01; en la base: RN99990020 · alta 2026-12-09T10:04:19.8895290+00:00 por ana.carga …` |
| `Corregir_desde_la_aplicacion_cambia_la_ultima_modificacion_y_no_toca_el_alta` | HC-4: `beto.carga` corrige con `Tramo.Corregir`; el `UPDATE` sólo nombra lo que cambió y el autor | `Después de la corrección: RN99990020 · alta …19.4394910… por ana.carga · modificación …19.4449500… por beto.carga` |
| `La_aplicacion_no_pisa_a_QGIS_ni_QGIS_a_la_aplicacion` | Cada vía corrige un tramo de la otra; QGIS intenta además cambiar el autor del alta | `Cargado por QGIS, corregido por la aplicación: … alta … por carla_qgis · modificación … por beto.carga`; `Cargado por la aplicación, corregido por QGIS: … alta … por ana.carga · modificación … por carla_qgis` |
| `Para_la_base_es_la_aplicacion_quien_esta_en_el_rol_tramos_aplicacion` | Quién es «la aplicación» para el disparador, y los permisos de la tabla | `app_tramos · superusuario = false · ¿es la aplicación? true`; `carla_qgis · … false`; `postgres · superusuario = true · ¿es la aplicación? true`; `tramos_aplicacion · INSERT, SELECT, UPDATE` |

`Tramo.Corregir`, la operación de HC-4, se suma al dominio en este ejemplo, con las mismas reglas del alta y sus dos pruebas sin base en `CorreccionYBajaTests.cs`:

```csharp
// Se suma a src/EJ-N2.11.Tramos.Domain/Tramo.cs
/// <summary>
/// Corrige la superficie y las progresivas (historia HC-4), con las mismas reglas que el alta. No guarda los
/// valores anteriores: quién corrigió y cuándo lo anota la persistencia, no el tramo.
/// </summary>
public void Corregir(Superficie superficie, decimal progresivaOrigenKm, decimal progresivaDestinoKm)
{
    if (DadoDeBaja)
        throw new DomainException("Un tramo dado de baja no se corrige.");
    RevisarSuperficieYProgresivas(superficie, progresivaOrigenKm, progresivaDestinoKm);

    Superficie = superficie;
    ProgresivaOrigenKm = progresivaOrigenKm;
    ProgresivaDestinoKm = progresivaDestinoKm;
}
```

`RevisarSuperficieYProgresivas` son las reglas que ya usaba `Crear`, sacadas a un método privado para que las dos operaciones las compartan.

**Las fallas provocadas** (`SALIDA.md`, paso 8; ninguna cambia un archivo):

```text
Sin identidad: InvalidOperationException: No hay autor: falta registrar IAutorActual con la identidad de quien escribe. Sin autor no se escribe.
Comandos SQL enviados: 0
La cuenta de la aplicación, sin autor: SqlState 23502, columna AutorDeLaModificacion: null value in column "AutorDeLaModificacion" of relation "Tramos" violates not-null constraint
Sin el disparador, QGIS mandó «ana.carga» y 2000-01-01; en la base: RN99990030 · alta 2000-01-01T00:00:00.0000000+00:00 por ana.carga · modificación 2026-12-09T10:04:19.7321030+00:00 por ana.carga · baja = False
```

La primera es la aplicación sin identidad: falla antes de mandar nada a la base. La segunda, la cuenta de la aplicación por SQL sin autor: la base la rechaza con 23502, el código de PostgreSQL para un nulo en una columna obligatoria. La tercera apaga el disparador dentro de la prueba (`ALTER TABLE "Tramos" DISABLE TRIGGER …`, y lo vuelve a prender al terminar): QGIS firma como `ana.carga` y elige la fecha del alta. Es la prueba de que la regla vive en el disparador y no en otra parte. La fecha de modificación de esa fila no es del año 2000 porque QGIS no la mandó y la columna tomó su valor por defecto.

⚠ **El superusuario cuenta como la aplicación.** `postgres` es superusuario, y para `pg_has_role` pertenece a todos los roles: el disparador le cree el autor que mande. En EJ-N2.7 y en los ejemplos anteriores, la aplicación y las pruebas entran como `postgres` ([T-N2.2.2](#t-n2-2-2), «Una advertencia sobre los ejemplos»); con esa cuenta, cualquiera que tenga la cadena de conexión firma por otro. La aplicación del proyecto entra con una cuenta del rol `tramos_aplicacion`, nunca como superusuario. Y el superusuario no es el único riesgo: quien tenga la cadena de `app_tramos` también firma por cualquiera, porque la base le cree a esa cuenta. Esa cadena es un secreto; el Plan lo dice para todas las cuentas: «Las contraseñas no se guardan en el repositorio» (Anexo C, «Qué puede hacer cada cuenta»). Dónde va la cadena lo muestra [T-N2.2.2](#t-n2-2-2).

**Un límite que la base no cubre.** La base no valida el formato del código del tramo, sólo su largo y que no se repita (`Caso-De-Estudio.md` §8). QGIS puede guardar `RX12`, y la aplicación, que al leer reconstruye el código con su conversor y vuelve a comprobar el formato ([T-N2.1.1](#t-n2-1-1)), falla en la consulta entera, no sólo en esa fila (prueba `Limite_un_codigo_mal_formado_que_entro_por_QGIS_hace_fallar_la_consulta_de_la_aplicacion`, `SALIDA.md`, paso 8):

```text
Leer todos los tramos: DomainException: El código de tramo «RX12» no tiene el formato esperado: RN, RH o RI, cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).
```

Una fila mal formada que entró por QGIS rompe la lectura de la aplicación. Llevar la regla del formato a la base lo decide el capítulo que integra QGIS en los Bloques ([U-N9.3](#u-n9-3)<!-- etapa 6 -->, complemento de Mapas); hasta entonces, es un límite declarado.

**La prueba de autor con identidad, en EJ-N3.15.** EJ-N2.11 prueba la vía de la aplicación con un autor fijo (`AutorFijo`, una implementación de `IAutorActual` de las pruebas), porque en esta unidad nadie dice todavía qué persona escribe. La prueba de que un pedido que trae otro autor en el cuerpo guarda el de la identidad (HC-8, segundo criterio) está en EJ-N3.15, el ejemplo de [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 --> (`Ejemplos/01-Clean/EJ-N3.15-Autor-Sin-Suplantacion/`, revisión `aa7a889`): suma a la API el ingreso y los niveles de EJ-N3.11 ([U-N3.3](#u-n3-3) y [U-N3.4](#u-n3-4)<!-- etapa 6 -->) y un adaptador, `AutorDeLaSesion`, que implementa este mismo `IAutorActual` con el nombre de la persona autenticada; el interceptor y el disparador son los de esta sección, sin cambios. EJ-N2.11 no la repite. Son dos pruebas de `tests/EJ-N3.15.Tramos.WebAPI.Tests/Api/AutorSinSuplantacionTests.cs`, con la categoría `Base`: `El_alta_guarda_el_autor_de_la_sesion_y_no_el_del_cuerpo` y `Cada_cuenta_de_carga_firma_con_su_nombre`. La cuenta `operador` manda un alta con tres autores ajenos en el cuerpo; la API responde 201, y la fila, leída en la base, queda firmada por `operador` (`SALIDA.md` de EJ-N3.15, paso 6, recortado):

La salida está en [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->, parte 4, y en la `SALIDA.md` de EJ-N3.15: un `POST` que trae otro autor en el cuerpo responde 201, la fila queda firmada por la cuenta de la sesión, y las dos pruebas pasan.

Para correrlas, levantá la base y el contenedor del SDK con las dos órdenes `docker run` de [T-N3.6.1](#t-n3-6-1)<!-- etapa 6 -->, parte 4 («Cómo se corre»); el SDK queda abierto en la carpeta del ejemplo. Dentro, compilá, dale a las pruebas su base y corré las dos (`SALIDA.md`: «Contenedores» y pasos 1, 5 y 6):

```bash
dotnet tool restore
dotnet build EJ-N3.15-Autor-Sin-Suplantacion.slnx
export ConnectionStrings__TramosPruebas="Host=localhost;Port=5432;Database=tramos_pruebas;Username=postgres;Password=guias"
dotnet test tests/EJ-N3.15.Tramos.WebAPI.Tests --no-build \
  --filter "FullyQualifiedName~AutorSinSuplantacionTests|FullyQualifiedName~AutorDeLaSesionTests" \
  --logger "console;verbosity=normal"
```

La falla provocada es la del paso 7 de esa `SALIDA.md`: si la API toma el autor del cuerpo, la misma alta responde 201 y la fila queda firmada `consulta`, una cuenta que ni siquiera puede dar de alta; las dos pruebas se ponen en rojo, y también la que revisa que el contrato no tenga campo de autor (`Ni_el_pedido_de_alta_ni_el_Command_tienen_un_campo_de_autor`). Una diferencia con lo que midió EJ-N2.11: en EJ-N3.15 la aplicación entra como `postgres`, que para el disparador cuenta como la aplicación (el aviso del superusuario, arriba). La prueba muestra entonces lo que hace la aplicación; lo que hace la base con la cuenta `app_tramos` es lo que midió EJ-N2.11.

**Límite: una escritura sin `SaveChanges`.** La prueba `Limite_ExecuteUpdate_no_pasa_por_el_interceptor_y_queda_el_autor_anterior` (EJ-N2.11, `TrazabilidadTests.cs`) da de alta un tramo como `ana.carga` y lo corrige como `beto.carga`, con la cuenta de la aplicación, pero con `ExecuteUpdate` en lugar de cargar el tramo y confirmar:

```csharp
var filas = await db.Tramos.Where(t => t.Id == id)
    .ExecuteUpdateAsync(s => s.SetProperty(t => t.Superficie, Superficie.NoPavimentada));
```

La salida (`SALIDA.md`, paso 13, extracto):

```text
Después del alta:            RN99990020 · alta 2026-12-09T13:02:54.3735940+00:00 por ana.carga · modificación 2026-12-09T13:02:54.3735940+00:00 por ana.carga · baja = False
SQL> UPDATE "Tramos" AS t
     SET "Superficie" = @p
     WHERE NOT (t."DadoDeBaja") AND t."Id" = @id
ExecuteUpdate devolvió 1
Después de ExecuteUpdate:    RN99990020 · alta 2026-12-09T13:02:54.3735940+00:00 por ana.carga · modificación 2026-12-09T13:02:54.4580510+00:00 por ana.carga · baja = False
```

EF Core manda un `UPDATE` directo, sin pasar por `SaveChanges`, así que el interceptor no anota a `beto.carga`; el disparador no le pone autor a la cuenta de la aplicación, y la fila queda firmada por `ana.carga`, sin error. La fecha de modificación sí cambia: la pone la base. El filtro de la baja también llega a ese `UPDATE` (`WHERE NOT (t."DadoDeBaja")`): un tramo dado de baja no se toca así.


#### 5. Preguntas guía

- ¿Qué fecha vale, la del cliente o la del servidor? Y si el servidor de la aplicación y el de la base no tienen la misma hora, ¿cuál elegís, y qué vía no ve la otra?
  - *Pista:* el segundo bloque de [T-N2.5.1, parte 2](#t-n2-5-1) y la prueba de QGIS de la parte 4 (paso 8).
- ¿Qué prueba muestra que nadie firma por otro? Nombrá una por vía, y la falla provocada que demuestra que la regla está donde decís.
  - *Pista:* «4. Las pruebas, una por vía» y «Las fallas provocadas», en [T-N2.5.1, parte 4](#t-n2-5-1) (paso 8).
- Te pasan una base donde la aplicación se conecta como `postgres`. ¿Qué garantiza todavía la trazabilidad, y qué no?
  - *Pista:* el aviso ⚠ «El superusuario cuenta como la aplicación», en [T-N2.5.1, parte 4](#t-n2-5-1), y la fila de administración del anexo (parte 7).
- Un compañero agrega un caso de uso nuevo que modifica tramos. ¿Qué tiene que hacer para que lleve el autor? ¿Y si escribe con SQL propio, sin `SaveChanges`?
  - *Pista:* el último bloque de [T-N2.5.1, parte 2](#t-n2-5-1) (el interceptor) y «Límite: una escritura sin `SaveChanges`» en la parte 4 (paso 13).
- ¿Cuándo no aplica? Cuando a la tabla le escribe una sola vía, la aplicación: entonces la regla puede vivir sólo en el interceptor, y el disparador no aporta. Y cuando lo que se necesita es saber qué decía antes cada dato: eso es un historial, que esta sección no construye.
  - *Pista:* el primer bloque de [T-N2.5.1, parte 2](#t-n2-5-1), la parte 3 y los puntos clave de la parte 6.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La fecha la manda el panel con `DateTime.Now` | La pone la base con `now()`, y la prueba manda una fecha falsa y comprueba que no quedó |
| El autor llega en el cuerpo del pedido «para que QGIS también lo mande» | La aplicación lo toma de la identidad; a QGIS lo firma la base con su cuenta |
| «El interceptor pone el autor, alcanza» | El interceptor cubre lo que la aplicación guarda con `SaveChanges`; el disparador cubre a todos, y una prueba lo apaga para mostrar qué pasa sin él |
| Las pruebas de la trazabilidad corren como `postgres` | Corren con una cuenta por vía, y una prueba dice quién cuenta como la aplicación |
| El autor vacío pasa como válido | Sin autor no se escribe: falla antes del SQL y, en un alta por SQL, con 23502 |

**Antipatrones.** Guardar los valores anteriores en la misma fila «por las dudas» (es otro artefacto, un historial); dejar el `DEFAULT ''` que pone la migración generada; poner las columnas de la trazabilidad como propiedades públicas de `Tramo`, que cualquier caso de uso podría pisar; confiar en una regla de la aplicación para datos que QGIS escribe directo.

**Puntos clave.**
- La trazabilidad son cuatro columnas: fecha y autor del alta y de la última modificación; no es un historial.
- La fecha es la del reloj de la base, la del comienzo de la transacción; el alta no se reescribe nunca.
- La aplicación firma con el autor de la identidad en cada `SaveChanges`, y la base sólo le cree a la cuenta del rol de la aplicación; a cualquier otra cuenta la firma con su nombre.
- `ExecuteUpdate` y el SQL propio no pasan por el interceptor: cómo llevan el autor lo decide el ADR.
- Lo que tiene que valer para QGIS vive en la base, en un disparador que viaja en la migración.
- Una prueba por vía, contra la base real, con su falla provocada.

#### 7. Anexo

La tabla de trazabilidad por vía, el artefacto de esta sección. No tiene archivo propio en la guía; se completa una por tabla que lleve trazabilidad. Ésta es la del tramo, con lo que midió EJ-N2.11:

| Vía (cuenta, rol) | Quién pone la fecha | Quién pone el autor | ¿Puede cambiar el alta? | ¿Puede borrar? | ¿Puede revertir la baja? | Prueba que lo muestra |
| --- | --- | --- | --- | --- | --- | --- |
| Aplicación (`app_tramos`, `tramos_aplicacion`) | La base (`now()`) | La aplicación, desde `IAutorActual` en cada `SaveChanges`; la base lo acepta. Con `ExecuteUpdate`, queda el anterior | No: el disparador lo repone | No: 42501 | Desde el dominio, no; por SQL con su cuenta, sí, por permiso (no medido) | `Alta_desde_la_aplicacion…`, `Corregir_desde_la_aplicacion…`, `Limite_ExecuteUpdate…` |
| QGIS (`carla_qgis`, `tramos_qgis`) | La base (`now()`) | La base: `session_user` | No: el disparador lo repone | No: sin `DELETE` (no medido con esta cuenta) | Sí, por permiso de tabla entera (no medido) | `Alta_desde_QGIS…`, `La_aplicacion_no_pisa_a_QGIS…` |
| Administración (superusuario) | La base, mientras el disparador esté prendido | La que mande: cuenta como la aplicación | Sí: puede apagar el disparador | Sí, por ser superusuario (no medido) | Sí, por ser superusuario (no medido) | `Para_la_base_es_la_aplicacion…`, `Falla_sin_el_disparador…` |

| Columna | Pregunta que la completa |
| --- | --- |
| Vía | ¿Qué programas escriben en esta tabla, y con qué cuenta de la base entra cada uno? |
| Quién pone la fecha | ¿Qué reloj ven todas las vías? |
| Quién pone el autor | ¿La base conoce a la persona por su cuenta, o tiene que creerle a un programa que firma por muchas? |
| ¿Puede cambiar el alta? | ¿Qué pieza repone la fecha y el autor del alta en una modificación? |
| ¿Puede borrar? | ¿La baja es lógica, y el permiso lo impide? ([T-N2.5.2](#t-n2-5-2)) |
| ¿Puede revertir la baja? | ¿Qué permiso por columna le impide volver la marca a falso? ([T-N2.2.2](#t-n2-2-2)) |
| Prueba que lo muestra | ¿Qué prueba, con qué cuenta, falla si la regla se rompe? |

**Lista de verificación.**
- [ ] Las cuatro columnas existen y son propiedades en la sombra; los autores no tienen valor por defecto.
- [ ] El `INSERT` y el `UPDATE` de la aplicación no nombran las fechas (se ve en el SQL registrado).
- [ ] Hay una prueba por vía, cada una con su cuenta, y ninguna corre como superusuario.
- [ ] Una prueba apaga el disparador y muestra lo que pasa sin él.
- [ ] Sin identidad, la aplicación no escribe; en un alta por SQL, la base devuelve 23502.
- [ ] Ninguna escritura de la tabla usa `ExecuteUpdate` ni SQL propio, o el ADR dice cómo lleva el autor.
- [ ] La migración trae roles, permisos y disparador, y su `Down` deshace el disparador, la función y los permisos (los roles quedan).
- [ ] El autor no se muestra sin sesión ni va en una capa publicada.

**Fuentes.**
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja/` (`README.md` y `SALIDA.md`, 2026-12-09; revisión `aa7a889`).
- Documentación de PostgreSQL 18, [*Trigger Functions*](https://www.postgresql.org/docs/18/plpgsql-trigger.html), [*System Information Functions*](https://www.postgresql.org/docs/18/functions-info.html) y [*Date/Time Functions and Operators*](https://www.postgresql.org/docs/18/functions-datetime.html), consultadas el 2026-12-09.
- Microsoft Learn, [*Interceptors - EF Core*](https://learn.microsoft.com/en-us/ef/core/logging-events-diagnostics/interceptors) (`updated_at` 2026-10-16), [*ExecuteUpdate and ExecuteDelete - EF Core*](https://learn.microsoft.com/en-us/ef/core/saving/execute-insert-update-delete) (`updated_at` 2026-06-24) y [*Transactions - EF Core*](https://learn.microsoft.com/en-us/ef/core/saving/transactions) (`updated_at` 2026-08-31), consultadas el 2026-12-09.
- Plan de Trabajo de la PPS: §2.4, Anexo A.3, Anexo B («Definición de terminado», punto 5) y Anexo C («Trazabilidad» y «Qué puede hacer cada cuenta»).
- Spring Data JPA 4.2.0, [*Auditing*](https://docs.spring.io/spring-data/jpa/reference/auditing.html), consultada el 2026-12-09.

<a id="t-n2-5-2"></a>
### T-N2.5.2 Baja lógica

Marca PPS: complementario · Escenarios: E1, E2, E3 · Ejemplos: EJ-N2.11 (AC: la baja del tramo, corrida el 2026-12-09, con `SALIDA.md`; ver la apertura)

#### 1. Resumen ejecutivo

**Qué se aprende.** A retirar un tramo sin borrarlo: que deje de aparecer en las consultas de la aplicación, que siga en la base y que ninguna vía pueda borrarlo de verdad.

**Qué se necesita.** La trazabilidad de [T-N2.5.1](#t-n2-5-1), con sus roles y permisos; la consulta de sólo lectura de [T-N2.1.5](#t-n2-1-5).

Un tramo puede dejar de existir en el camino (se lo absorbe otra ruta, se lo cargó por error), pero el organismo tiene que poder decir que existió, quién lo cargó y quién lo retiró. El Plan de Trabajo de la PPS define la baja lógica como «Marca de inactividad de un registro, que lo conserva en la base en lugar de borrarlo» (Anexo I, Glosario), y en el criterio de cierre de la etapa base pide demostrarla así, para un elemento del inventario: «Da de baja lógica un elemento, que deja de verse en las consultas y en el mapa pero se conserva en la base» (Anexo B). Para el tramo vale lo mismo. Esta sección hace dos partes: la marca y el permiso que impide borrar, en la base; y el filtro que la saca de las consultas, en la aplicación. Lo tercero, el mapa, no se resuelve con el filtro, porque QGIS no lo ve.

#### 2. Definición

**¿Cómo retiro un activo sin perder que existió?**

**Respuesta: con una baja lógica, una marca en la fila (`DadoDeBaja`) que la retira del uso y la deja en la base, y sin permiso de borrar para ninguna vía.**

Resuelve retirar sin perder: la fila conserva sus datos y su trazabilidad, y la modificación que la dio de baja queda firmada como cualquier otra ([T-N2.5.1](#t-n2-5-1)). Dar de baja es una decisión del negocio, por eso la marca y el método `DarDeBaja` están en `Tramo` (Domain); cómo se esconden los retirados al consultar es de Infrastructure. **Qué no es:** el borrado. Un `DELETE` saca la fila de la tabla, y con ella todo lo que decía; la cuenta de la aplicación, que según el Plan no puede «borrar físicamente registros de red e inventario» (Anexo C, «Qué puede hacer cada cuenta»), no tiene ese permiso. Tampoco es un estado del tramo que el usuario cambia y vuelve a cambiar: en EJ-N2.11 la baja no tiene vuelta atrás en el dominio. Quién puede dar de baja (qué nivel) no lo fija la versión del caso (`Caso-De-Estudio.md` §6): esta sección no construye su endpoint.

**¿Cómo consigo que ninguna consulta de la aplicación tenga que acordarse de saltear los retirados?**

**Respuesta: con un filtro global de EF Core, `HasQueryFilter`, que agrega la condición a toda consulta sobre la entidad y que una consulta puede apagar con `IgnoreQueryFilters`.**

Microsoft lo describe para este caso: «Global query filters can be used to filter out soft-deleted rows by default, while still allowing you to access them in specific places by disabling the filter for a specific query», y «Filters may be disabled for individual LINQ queries by using the IgnoreQueryFilters operator» ([*Global Query Filters*](https://learn.microsoft.com/en-us/ef/core/querying/filters)). *Soft deletion* es el nombre en inglés de la baja lógica. Resuelve el olvido: con el filtro, una consulta nueva ya nace sin los retirados. **Qué no es:** una regla de la base. El filtro vive en el modelo de EF Core y aparece como un `WHERE` en el SQL que arma EF; en la base no queda nada (el anexo de mapeos, fila 12, lo midió con el bacheo de EJ-N2.15). Quien lee la tabla sin EF Core, como QGIS, ve todas las filas. Tampoco es una consulta de sólo lectura ([T-N2.1.5](#t-n2-1-5)): `AsNoTracking` cambia el seguimiento, no qué filas vuelven.

El artefacto que deja esta sección, la lista de qué consultas usan el filtro y cuáles lo apagan, es el que usa la pregunta de la capa publicada: ¿qué abre en QGIS quien sólo consulta, para ver lo mismo que la aplicación? ([T-N9.3.3](#t-n9-3-3)<!-- etapa 6 -->).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Un tramo dado de baja no aparece en la consulta de tramos ni se encuentra por su id; su código sigue ocupado | C3: la baja del tramo es del Bloque 1 (porción A, tarea 6: «En el Bloque 1: la baja lógica») |
| E2 | Las bajas de los activos (porción B, tarea 6: «En el Bloque 1: las bajas lógicas»): el bacheo lleva la misma marca y el mismo filtro | El filtro del bacheo se midió en EJ-N2.15 (anexo de mapeos, fila 12); su trazabilidad está en la integración ID-1, desde el incremento I4, con su salida (`SALIDA-I4.md`) |
| E3 | QGIS ve las filas dadas de baja con su marca, porque lee la tabla sin EF Core | Lo que «desaparece del mapa» lo resuelve la capa publicada, sin bajas ([T-N9.3.3](#t-n9-3-3)<!-- etapa 6 -->) |
| E4 | La marca, su valor por defecto y la falta de `DELETE` viajan en la migración | — |
| E5, E6 · No aplica | E5 y E6 no tienen base propia en la guía 1 | — |
| E7 | Dónde vive la baja (la marca y el permiso en la base, el filtro en la aplicación) es una decisión de arquitectura: va al ADR de la tarea 3 ([T-N1.7.2](#t-n1-7-2)<!-- etapa 6 -->), que sigue abierto en [U-N1.7](#u-n1-7)<!-- etapa 6 --> | — |

En C1: con B, la regla sale de la historia de la baja, que el caso deja para los Bloques (`Caso-De-Estudio.md` §8); con C, la especificación trae el caso «deja de verse en las consultas y en el mapa pero se conserva en la base» y la guía 2 lo convierte en prueba.

#### 4. Ejemplos concretos

**EJ-N2.11, la baja (AC; ver la apertura).** Precondiciones: las de [T-N2.5.1](#t-n2-5-1). Lo que se suma a EJ-N2.7, en tres lugares.

En el dominio, la marca y el método (`src/EJ-N2.11.Tramos.Domain/Tramo.cs`):

```csharp
/// <summary>
/// Baja lógica: el tramo se retira sin borrarlo. Deja de aparecer en las consultas de la aplicación, pero la fila
/// queda en la base y se sabe que existió. Es una decisión del negocio, y por eso vive aquí; cómo se filtran los
/// dados de baja al consultar es de Infrastructure.
/// </summary>
public bool DadoDeBaja { get; private set; }

/// <summary>Retira el tramo sin borrarlo. Uno dado de baja no se da de baja otra vez.</summary>
public void DarDeBaja()
{
    if (DadoDeBaja)
        throw new DomainException("El tramo ya está dado de baja.");
    DadoDeBaja = true;
}
```

En la configuración del tramo, el valor por defecto (para las filas que llegan sin la marca, como un alta desde QGIS) y el filtro:

```csharp
builder.Property(t => t.DadoDeBaja).HasDefaultValue(false);
builder.HasQueryFilter(t => !t.DadoDeBaja);
```

Y en el repositorio, la pregunta del alta por el código apaga el filtro:

```csharp
// Un tramo dado de baja sigue ocupando su código: el índice único de la base lo cuenta. Por eso esta pregunta
// apaga el filtro de la baja lógica; sin IgnoreQueryFilters, el alta no lo vería y la base respondería 23505.
public Task<bool> ExistsByCodigoAsync(CodigoDeTramo codigo, CancellationToken ct = default) =>
    _context.Tramos.IgnoreQueryFilters().AnyAsync(t => t.Codigo == codigo, ct);
```

**El SQL con el filtro y sin él**, impreso por una prueba sin base (`SALIDA.md`, paso 7):

```text
db.Tramos:
SELECT t."Id", t."AutorDeLaModificacion", t."AutorDelAlta", t."Codigo", t."DadoDeBaja", t."FechaDeAlta", t."FechaDeModificacion", t."ProgresivaDestinoKm", t."ProgresivaOrigenKm", t."RutaCodigo", t."Superficie"
FROM "Tramos" AS t
WHERE NOT (t."DadoDeBaja")
db.Tramos.IgnoreQueryFilters():
SELECT t."Id", t."AutorDeLaModificacion", t."AutorDelAlta", t."Codigo", t."DadoDeBaja", t."FechaDeAlta", t."FechaDeModificacion", t."ProgresivaDestinoKm", t."ProgresivaOrigenKm", t."RutaCodigo", t."Superficie"
FROM "Tramos" AS t
```

**La baja contra la base** (prueba `Baja_logica_desaparece_de_las_consultas_de_EF_y_queda_en_la_base`, `SALIDA.md`, paso 8). Se dan de alta `RN99990020` y `RN99990030`, y `beto.carga` da de baja el segundo. Es un extracto: se omiten la lectura previa a la baja y las líneas `SQL>` de las tres consultas:

```text
SQL> UPDATE "Tramos" SET "AutorDeLaModificacion" = @p0, "DadoDeBaja" = @p1
     WHERE "Id" = @p2
     RETURNING "FechaDeModificacion";
     @p2 = 9670184e-a3a9-405f-ba85-dc69f7f5c0e3
     @p0 = 'beto.carga'
     @p1 = True
Las consultas de la aplicación:
  db.Tramos: RN99990020
  GetByIdAsync del dado de baja: null
  db.Tramos.IgnoreQueryFilters(): RN99990020 (baja = False), RN99990030 (baja = True)
Lo que lee QGIS, por SQL y sin la aplicación:
  RN99990020 · DadoDeBaja = false · modificó ana.carga
  RN99990030 · DadoDeBaja = true · modificó beto.carga
```

La baja es un `UPDATE`, firmado por quien la hizo. El filtro alcanza también a `GetByIdAsync`, que devuelve `null`: para la aplicación, el tramo no existe. QGIS ve los dos.

**Falla provocada: la aplicación intenta borrar** (prueba `Falla_la_cuenta_de_la_aplicacion_no_puede_borrar_un_tramo_42501`, con `db.Tramos.Remove(tramo)`):

```text
DELETE con la cuenta de la aplicación: SqlState 42501: permission denied for table Tramos
Filas en Tramos después del intento: 1
```

42501 es «permiso insuficiente» ([T-N2.2.2](#t-n2-2-2)). Con esto la celda «Borrar filas» de la cuenta de la aplicación en la tabla vía × permiso de [T-N2.2.2](#t-n2-2-2), que allí quedó SIN VERIFICAR, tiene una medida en este ejemplo. Con la cuenta de QGIS no se intentó.

⚠ **Trampa: el código de un tramo dado de baja sigue ocupado** (prueba `El_codigo_de_un_tramo_dado_de_baja_sigue_ocupado`). El índice único del código está en la base, y la base no sabe del filtro. Si el alta preguntara con el filtro puesto, no vería al retirado y llegaría a la base:

```text
¿Existe RN99990020? Con el filtro: False; con IgnoreQueryFilters: True
El alta: DomainException: Ya existe un tramo con el código RN99990020.
Sin preguntar: SqlState 23505, IX_Tramos_Codigo: duplicate key value violates unique constraint "IX_Tramos_Codigo"
```

Con `IgnoreQueryFilters`, el caso de uso rechaza el alta con una excepción del dominio, sin escribir; sin preguntar, la base responde 23505, el código de PostgreSQL para una clave repetida, una excepción que el caso de uso no espera. Qué respondería la API en ese caso no se corrió: SIN VERIFICAR. Toda pregunta de unicidad tiene que ver también lo retirado.

#### 5. Preguntas guía

- ¿Qué consulta todavía ve el tramo dado de baja, y por qué? Nombrá una de la aplicación y una de afuera.
  - *Pista:* el segundo bloque de [T-N2.5.2, parte 2](#t-n2-5-2), «La baja contra la base» (parte 4, paso 8) y el anexo de [T-N2.5.1](#t-n2-5-1) para QGIS.
- ¿Qué cuenta no puede borrar físicamente, y con qué salida lo mostrás?
  - *Pista:* «Falla provocada: la aplicación intenta borrar», en [T-N2.5.2, parte 4](#t-n2-5-2), y la columna «¿Puede borrar?» del anexo de [T-N2.5.1](#t-n2-5-1).
- Agregás una consulta «tramos de una ruta»: ¿tenés que acordarte de la baja? ¿Y en una que pregunta si un código está libre?
  - *Pista:* la lista de consultas del anexo de [T-N2.5.2](#t-n2-5-2) (parte 7) y el comentario de `IgnoreQueryFilters` en la parte 4.
- Un tramo se dio de baja por error. ¿Qué le falta a EJ-N2.11 para volver atrás, y quién debería poder hacerlo?
  - *Pista:* la guía no construye la vuelta atrás: se razona con el dominio de «EJ-N2.11, la baja» ([T-N2.5.2, parte 4](#t-n2-5-2)) y la columna «¿Puede revertir la baja?» del anexo de [T-N2.5.1](#t-n2-5-1).
- ¿Cuándo no aplica? Cuando el dato no tiene valor después de retirado y la ley o el organismo no piden conservarlo (un borrador, una fila de prueba): ahí el borrado es más simple. Y cuando la tabla la leen sobre todo otras herramientas sin EF Core: el filtro no las alcanza, y hace falta otra pieza en la base, como la capa publicada.
  - *Pista:* el primer bloque de [T-N2.5.2, parte 2](#t-n2-5-2) y la parte 3.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| Cada consulta escribe `Where(t => !t.DadoDeBaja)` a mano | Un filtro global, y `IgnoreQueryFilters` sólo donde se necesita ver lo retirado |
| «Con el filtro, el tramo desaparece del mapa» | El filtro es de EF Core; el mapa de QGIS necesita la capa publicada |
| La cuenta de la aplicación puede borrar, «pero el código no lo hace» | La cuenta no tiene `DELETE`, y una prueba recibe 42501 |
| El alta pregunta por el código con el filtro puesto | Pregunta con `IgnoreQueryFilters`: el código del retirado sigue ocupado |

**Antipatrones.** Usar `DELETE` y una tabla de «borrados» aparte; creer que el filtro protege la base; olvidar las preguntas de unicidad; esconder la baja en la API sin marcarla en la base.

**Puntos clave.**
- La baja lógica es una marca en la fila y un permiso que impide borrar.
- El filtro global saca lo retirado de toda consulta de EF Core; `IgnoreQueryFilters` lo apaga en una.
- El filtro no está en la base: QGIS y cualquier SQL directo ven todo.
- Lo retirado sigue contando para la unicidad.

#### 7. Anexo

La lista de consultas de la entidad con baja lógica, el artefacto de esta sección, comentada con las del tramo en EJ-N2.11. No tiene archivo propio en la guía.

| Consulta | ¿Usa el filtro? | Por qué |
| --- | --- | --- |
| `GetByIdAsync` (corregir, dar de baja) | Sí | Lo retirado no se corrige ni se vuelve a dar de baja |
| Consulta de tramos (lectura) | Sí | El Plan: «deja de verse en las consultas» |
| `ExistsByCodigoAsync` (alta) | No: `IgnoreQueryFilters` | El código del retirado sigue ocupado en la base |
| Lectura desde QGIS | No existe el filtro | Lee la tabla; la capa publicada es de [T-N9.3.3](#t-n9-3-3)<!-- etapa 6 --> |

| Columna | Pregunta que la completa |
| --- | --- |
| Consulta | ¿Qué método o qué herramienta lee la tabla? |
| ¿Usa el filtro? | ¿Pasa por EF Core, y apaga el filtro? |
| Por qué | ¿Qué fallaría si viera, o si no viera, lo retirado? |

**Lista de verificación.**
- [ ] La marca está en la entidad y el filtro en la configuración, con valor por defecto para las filas que llegan sin ella.
- [ ] Ninguna vía tiene `DELETE` sobre la tabla, y una prueba recibe 42501.
- [ ] Toda pregunta de unicidad usa `IgnoreQueryFilters`.
- [ ] Una prueba muestra lo que ve la aplicación y lo que ve una lectura directa de la tabla.
- [ ] La baja deja fecha y autor de la modificación ([T-N2.5.1](#t-n2-5-1)).

**Fuentes.**
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N2.11-Fecha-Autor-Baja/` (`SALIDA.md`, pasos 7 y 8, 2026-12-09; revisión `aa7a889`).
- Microsoft Learn, [*Global Query Filters - EF Core*](https://learn.microsoft.com/en-us/ef/core/querying/filters) (`updated_at` 2026-06-24), consultada el 2026-12-09.
- Plan de Trabajo de la PPS: tarea 6 (porciones A y B), Anexo B (criterio de cierre de la etapa base), Anexo C («Qué puede hacer cada cuenta») y Anexo I (Glosario).
