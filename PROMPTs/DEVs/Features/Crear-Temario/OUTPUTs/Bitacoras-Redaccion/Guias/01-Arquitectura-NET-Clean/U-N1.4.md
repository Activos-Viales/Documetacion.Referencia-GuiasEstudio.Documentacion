<a id="u-n1-4"></a>
## U-N1.4 Domain: lo que es verdad del tramo

Marca PPS: esencial (Plan de Trabajo de la PPS, cuerpo<!-- etapa 6: 01_PLAN-CUERPO.md:L178 -->: el compromiso incluye el «tramo con superficie»); la variante que rechaza devolviendo un resultado, opcional

**Qué es.** Un tramo del caso de estudio puede llegar por el panel, por la API o, en los Bloques 1 y 2, escrito directo en la base desde QGIS. Esta unidad decide qué tiene que ser cierto de un tramo llegue por donde llegue, lo escribe una sola vez en el proyecto `Domain`, la clase `Tramo`, con las reglas del diccionario de datos v1, y separa lo que esa clase puede garantizar de lo que sólo puede garantizar la base.

**Para quién.** El practicante que escribe el centro del alta del tramo (E1) y deja la fila que usa el alta del bacheo (E2). Los contextos que cambian algo aquí son dos: C4, la superficie, porque el tramo no existe sin ella, y C5, el estado de carga del dato (por ejemplo, el tramo incompleto, que existe sin código) ([T-N1.4.3](#t-n1-4-3)).

**Qué deja.** Escribir la entidad `Tramo` y el código de tramo con las reglas del diccionario v1, ver en verde sus pruebas sin base y ver fallar al compilar el atajo que las saltearía; y decir, para cada regla del tramo, si es invariante, si es del caso de uso o si la sostiene la base. Se comprueba con el punto 2 de la definición de terminado del Plan de Trabajo de la PPS, «regla en la capa de aplicación con pruebas unitarias» (anexos<!-- etapa 6: 02_PLAN-ANEXOS.md:L239 -->): aquí se cumple para las reglas del dominio, porque `Domain` es la parte de esa capa que no depende de nada, y [U-N1.5](#u-n1-5) lo completa con la del caso de uso. Y con la pregunta de identificación: dada una regla del diccionario, decir dónde vive y por qué.

**Qué hay que saber antes.**
- [U-N1.2](#u-n1-2) (guía 1, «Regla de dependencia y Clean»): `Domain` está en el centro y no referencia a nadie.
- [T-N1.1.3](#t-n1-1-3) (guía 1, «El C# de la arquitectura»): `record`, constructor privado, propiedades con `private set`.
- El diccionario de datos v1 y las historias del caso: se dan hechos en `Caso-De-Estudio.md` (§3 y §4); a traducir el diccionario a tablas se aprende en [T-N2.1.4](#t-n2-1-4)<!-- etapa 6 -->, y a escribir historias, en la guía 3, [U-N7.3](#u-n7-3)<!-- etapa 6 -->.
- Qué es una excepción de C# y un bloque `try`/`catch`: lo enseña [T-N1.0.2](#t-n1-0-2) (guía 1, «El C# que el proyecto exige»); lo usa [T-N1.4.4](#t-n1-4-4).
- Correr `dotnet test` y leer su resumen: se da por sabido. Escribir una prueba unitaria no se pide aquí: las pruebas vienen en la carpeta del ejemplo, y se enseñan en [T-N1.5.3](#t-n1-5-3) y en la guía 2, [U-N5.2](#u-n5-2)<!-- etapa 6 -->.

**Ejemplo base.** **EJ-N1.12 (AC, con `SALIDA.md`).** Demuestra una entidad con sus reglas adentro: `Tramo` sólo se crea con `Tramo.Crear`, que rechaza lo que no puede existir, nadie de afuera puede cambiar sus datos, y el código de tramo es un objeto de valor que valida su formato. Precondiciones: la carpeta de EJ-N1.11, el esqueleto de [U-N1.2](#u-n1-2), y el SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`. Resultado esperado: 25 pruebas en verde (21 de `Domain`) y la falla provocada que no compila, con `CS0200` y `CS1729`. Dónde: `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/` del repositorio de guías, con `README.md` y `SALIDA.md` (corrido el 2026-12-09 con el SDK 10.0.403; revisión `aa7a889`). Las cuatro secciones lo usan: el código completo está en la parte 4 de [T-N1.4.1](#t-n1-4-1).

**Temas.** [T-N1.4.1 Entity, Value Object, regla, invariante](#t-n1-4-1) · [T-N1.4.2 Una regla del dominio vial](#t-n1-4-2) · [T-N1.4.3 Qué regla vive en la base](#t-n1-4-3) · [T-N1.4.4 Excepción o resultado](#t-n1-4-4)

<a id="t-n1-4-1"></a>
### T-N1.4.1 Entity, Value Object, regla, invariante

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.12 (AC, con `SALIDA.md`; ejemplo base del capítulo), EJ-N1.4 (E: capturas con el SDK 10.0.400)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir la clase `Tramo` de modo que ningún código de afuera pueda crear un tramo imposible ni cambiarle los datos sin pasar por sus reglas, y a distinguir la entidad, el objeto de valor y la regla de negocio.

**Qué se necesita.** La carpeta de EJ-N1.11, C# básico y [T-N1.1.3](#t-n1-1-3).

En el esquema que ya conocés, la regla «el destino va después del origen» suele estar en la pantalla, y otra pantalla o un proceso por lotes la puede saltear. Aquí la regla vive en la clase del tramo: el constructor es privado, el único camino para crear un tramo es un método que valida, y las propiedades se leen desde afuera pero sólo se cambian desde adentro. Así, el compilador impide el atajo antes de que el programa corra. Esta sección presenta los cuatro conceptos con que la bibliografía nombra estas piezas y los muestra en el código del caso.

#### 2. Definición

Los nombres de los patrones (*Entity*, *Value Object*, *Business Rule*) vienen de la bibliografía en inglés; la guía los usa en castellano y da el original la primera vez. *Entity* y *Value Object* vienen de DDD (*Domain-Driven Design*, diseño guiado por el dominio), de Evans (guía de arquitectura .NET de Lab-Documentos, en adelante `ARQ`)<!-- etapa 6: ARQ L543 y L548 -->; *Business Rule*, de Martin, *Clean Architecture* (2017) (`ARQ` §3.2)<!-- etapa 6: ARQ L560 -->. De DDD se usan aquí sólo esos patrones de clases, y no la división de un sistema grande en partes (que DDD separe las dos cosas como «táctica» y «estratégica» no se verificó en una fuente abierta: SIN VERIFICAR).

**¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía?**

**Respuesta: en toda vía que pase por la aplicación (el panel, la API, un lote o las pruebas), lo que hace cumplir la entidad `Tramo`, un objeto del negocio con identidad propia y con los métodos que aplican sus reglas.**

Resuelve que la regla se escriba una vez y valga para el panel, la API, las pruebas y cualquier programa que use `Domain`. La identidad es el `Id`: el tramo sigue siendo el mismo aunque cambie su superficie. La guía de arquitectura .NET de Lab-Documentos lo define así: «Objeto del negocio con **identidad** propia (un `Id`) que se conserva aunque cambien sus datos, y con **comportamiento**: métodos que aplican las reglas» (`ARQ`)<!-- etapa 6: ARQ L543 -->. **Qué no es:** la fila de la tabla. La base guarda el tramo, pero cómo se guarda se declara afuera, en `Infrastructure`, y la entidad no se entera (`ARQ` §5.4, `L1731`; se ve en [T-N2.1.1](#t-n2-1-1)<!-- etapa 6 -->). Tampoco es el único guardián de las reglas: lo que entra a la base sin pasar por la entidad es de [T-N1.4.3](#t-n1-4-3).

**¿Cómo se representa un dato que vale lo mismo que otro con los mismos datos?**

**Respuesta: con un objeto de valor (*Value Object*), que no tiene identidad y se compara por su contenido.**

Resuelve que el código de tramo `RN99990020` sea un tipo con su regla de formato y no un `string` suelto que cualquiera arma mal. Dos `CodigoDeTramo` con el mismo texto son el mismo código: en C#, un `record` compara «los datos miembro a miembro en lugar de la referencia» (`ARQ`)<!-- etapa 6: ARQ L548 -->. **Qué no es:** una entidad, porque no tiene `Id` ni vida propia; y tampoco el `enum` `Superficie`, que enumera un conjunto cerrado pero no lleva comportamiento: la misma fuente separa el `enum` («es vocabulario, no comportamiento») del objeto de valor (`ARQ`)<!-- etapa 6: ARQ L548 -->.

**¿Qué condición seguiría valiendo si el registro de los tramos se llevara en papel?**

**Respuesta: una regla de negocio (*Business Rule*), que el negocio impone por sus propias razones.**

Resuelve qué va en `Domain` y qué no. Es la «prueba del papel»: en una planilla en papel, nadie anotaría un tramo que termina antes de empezar (`ARQ` §3.2)<!-- etapa 6: ARQ L560 -->. **Qué no es:** una restricción técnica. El largo de una columna o que el número llegue como número en el JSON son reales y hay que cumplirlas, pero las impone la tecnología, y van en la capa de esa tecnología (`ARQ` §3.2, tabla de cuatro preguntas). Si una restricción técnica se repite en `Domain` a propósito, se dice y se da el motivo: es el caso del tope de las progresivas ([T-N1.4.2](#t-n1-4-2)). JSON es el formato de texto en que viajan los datos de un pedido a la API.

**¿Qué regla de negocio se escribe en el método que crea el objeto, y no en el de una acción?**

**Respuesta: una invariante (*Invariant*), la regla de negocio que, si se rompe, deja un objeto que no debería existir.**

Resuelve dónde se escribe la regla: en el método que crea el objeto y en cada método que cambia el dato. La guía de arquitectura pide tres condiciones a la vez: vale toda la vida del objeto, se verifica mirando ese objeto solo y, si se rompe, el objeto no debería existir (`ARQ`)<!-- etapa 6: ARQ L545 -->. **Qué no es:** una precondición (*Precondition*), que vale sólo antes de una acción y va en el método de esa acción (`ARQ` §3.7)<!-- etapa 6: ARQ L783 -->. Cuáles reglas del tramo son invariantes y cuál no, en [T-N1.4.3](#t-n1-4-3).

Dos términos de apoyo. **Método de fábrica** (*Factory Method*): un método `static` que es el único camino para crear la clase desde afuera, como `Tramo.Crear` (`ARQ`)<!-- etapa 6: ARQ L547 -->. **Setter privado**: `{ get; private set; }`, la propiedad se lee desde cualquier lado y se cambia sólo desde adentro de la clase (`ARQ`)<!-- etapa 6: ARQ L550 -->.

```mermaid
classDiagram
  class Tramo {
    +Guid Id
    +CodigoDeTramo? Codigo
    +Superficie Superficie
    +decimal ProgresivaOrigenKm
    +decimal ProgresivaDestinoKm
    +decimal LongitudKm
    +bool EstaIncompleto
    +Crear(codigo, superficie, origen, destino)$ Tramo
  }
  class CodigoDeTramo {
    <<record>>
    +string Valor
    +string Ruta
    +Crear(valor)$ CodigoDeTramo
  }
  class Superficie {
    <<enumeration>>
    Pavimentada = 1
    NoPavimentada = 2
  }
  Tramo --> CodigoDeTramo : puede faltar
  Tramo --> Superficie
```

El artefacto que deja la sección, `Tramo` con sus reglas, es el que usa la pregunta siguiente: ¿qué regla del diccionario del caso escribe, y cómo se lee del diccionario al código? ([T-N1.4.2](#t-n1-4-2)).

#### 3. Aplicación por escenario

Los escenarios (E1 a E7) y los contextos (C1 a C5) de estas tablas son los del marco de referencia: [escenarios](#mr-escenarios) y [contextos](#mr-contextos).

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | `Tramo.Crear` es lo que hace verdadero el alta: un tramo con superficie y progresivas en orden, o ninguno | C4: la superficie es obligatoria; sin elegirla, `Crear` rechaza |
| E2 | El bacheo cuelga de un tramo que ya pasó por estas reglas; el bacheo es otra entidad, con las suyas (EJ-N2.14, en [T-N2.7.3](#t-n2-7-3)<!-- etapa 6 -->) | — |
| E3 | Lo que QGIS escribe directo en la base no pasa por `Tramo.Crear`: es la razón de [T-N1.4.3](#t-n1-4-3) | C5: el tramo sin código existe, incompleto |
| E4 | Las reglas se prueban sin base: en otra computadora, `dotnet test` las corre igual, con el SDK de `global.json` | — |
| E5, E6 · No aplica | Fuera del compromiso: no agregan reglas al tramo | — |
| E7 | Las reglas del tramo salen del diccionario y de los criterios de la historia HC-2, antes de escribir código | — |

En C1 no cambia el resultado: con B, la regla sale de la historia y del diccionario; con C, de la especificación; la entidad es la misma.

#### 4. Ejemplos concretos

**EJ-N1.12 (AC, con `SALIDA.md`).** Los seis campos están en la apertura del capítulo, como ejemplo base. Se parte de una copia de la carpeta de EJ-N1.11 (cinco proyectos de capa, el panel y las pruebas por capa) con el prefijo cambiado a `EJ-N1.12`, y se suman archivos en `src/EJ-N1.12.Tramos.Domain/` y dos de pruebas, `TramoTests.cs` y `CodigoDeTramoTests.cs`, en `tests/EJ-N1.12.Tramos.Domain.Tests/`. Los de `Domain` son los que se escriben a mano, completos:

```csharp
// src/EJ-N1.12.Tramos.Domain/Superficie.cs
namespace Tramos.Domain;

/// <summary>
/// El tipo de superficie del tramo. Es el dato del tramo que cambia el cálculo (contexto C4).
/// Son los valores del catálogo v1 del caso de estudio (ILUSTRATIVOS: el organismo todavía no dio los suyos).
/// </summary>
public enum Superficie
{
    // Empieza en 1 a propósito: el 0 es el valor por omisión de un enum, y aquí quiere decir
    // «nadie eligió la superficie».
    Pavimentada = 1,
    NoPavimentada = 2,
}
```

```csharp
// src/EJ-N1.12.Tramos.Domain/DomainException.cs
namespace Tramos.Domain;

/// <summary>Se lanza cuando una operación violaría una regla del tramo.</summary>
public class DomainException : Exception
{
    public DomainException(string message) : base(message) { }
}
```

```csharp
// src/EJ-N1.12.Tramos.Domain/CodigoDeTramo.cs
namespace Tramos.Domain;

/// <summary>
/// El código de un tramo: la ruta (prefijo de dos letras y cuatro dígitos) y cuatro dígitos de
/// orden, diez caracteres en total. Por ejemplo, RN99990020 es el tramo 0020 de la ruta RN9999.
/// Es el formato del diccionario de datos v1 del caso de estudio.
/// Es un objeto de valor: no tiene identidad propia, y dos códigos con el mismo texto son iguales.
/// </summary>
public sealed record CodigoDeTramo
{
    private static readonly string[] Prefijos = ["RN", "RH", "RI"];

    public string Valor { get; }

    /// <summary>La ruta a la que pertenece el tramo: los seis primeros caracteres del código.</summary>
    public string Ruta => Valor[..6];

    // Constructor privado: un código sólo se obtiene con Crear, que comprueba el formato.
    private CodigoDeTramo(string valor) => Valor = valor;

    public static CodigoDeTramo Crear(string? valor)
    {
        if (string.IsNullOrWhiteSpace(valor))
            throw new DomainException("El código de tramo es obligatorio.");

        var limpio = valor.Trim().ToUpperInvariant();
        var formatoValido = limpio.Length == 10
            && Prefijos.Contains(limpio[..2])
            && limpio[2..].All(char.IsAsciiDigit);

        if (!formatoValido)
            throw new DomainException(
                $"El código de tramo «{valor}» no tiene el formato esperado: RN, RH o RI, "
                + "cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).");

        return new CodigoDeTramo(limpio);
    }

    public override string ToString() => Valor;
}
```

```csharp
// src/EJ-N1.12.Tramos.Domain/Tramo.cs
namespace Tramos.Domain;

/// <summary>
/// Un segmento de una ruta entre dos progresivas: la unidad central del caso.
/// Es una entidad: la identifica su Id, no sus datos.
/// </summary>
public class Tramo
{
    public Guid Id { get; private set; }

    /// <summary>
    /// Puede faltar. Un tramo cargado desde QGIS sin código existe igual y queda «incompleto»
    /// hasta que alguien lo completa: por eso el código no es una invariante del tramo.
    /// Que el alta desde la aplicación lo exija es una regla del caso de uso (EJ-N1.13).
    /// </summary>
    public CodigoDeTramo? Codigo { get; private set; }

    public Superficie Superficie { get; private set; }

    /// <summary>Progresiva de origen, en kilómetros desde el inicio de la ruta.</summary>
    public decimal ProgresivaOrigenKm { get; private set; }

    /// <summary>Progresiva de destino, en kilómetros desde el inicio de la ruta.</summary>
    public decimal ProgresivaDestinoKm { get; private set; }

    public decimal LongitudKm => ProgresivaDestinoKm - ProgresivaOrigenKm;

    public bool EstaIncompleto => Codigo is null;

    /// <summary>
    /// La progresiva más grande que admite el diccionario de datos v1: precisión 9,3, es decir, hasta
    /// 999.999,999 km. La columna de la base tiene la misma precisión.
    /// </summary>
    public const decimal ProgresivaMaximaKm = 999_999.999m;

    /// <summary>Los decimales de una progresiva: tres, que en kilómetros son un metro (diccionario de datos v1).</summary>
    public const int DecimalesDeLaProgresiva = 3;

    // Constructor privado: la única forma de crear un tramo es Crear, que hace cumplir las reglas.
    private Tramo() { }

    /// <summary>
    /// Crea un tramo. Las reglas de este método son las que, si se rompen, hacen que el tramo
    /// no deba existir en ninguna pantalla ni en ninguna vía de carga.
    /// </summary>
    public static Tramo Crear(
        CodigoDeTramo? codigo,
        Superficie superficie,
        decimal progresivaOrigenKm,
        decimal progresivaDestinoKm)
    {
        if (!Enum.IsDefined(superficie))
            throw new DomainException("La superficie del tramo es obligatoria: pavimentada o no pavimentada.");
        if (progresivaOrigenKm < 0)
            throw new DomainException("La progresiva de origen no puede ser negativa.");
        RevisarPrecision(progresivaOrigenKm, "de origen");
        RevisarPrecision(progresivaDestinoKm, "de destino");
        if (progresivaDestinoKm <= progresivaOrigenKm)
            throw new DomainException("La progresiva de destino tiene que ser mayor que la de origen.");

        return new Tramo
        {
            Id = Guid.NewGuid(),
            Codigo = codigo,
            Superficie = superficie,
            ProgresivaOrigenKm = progresivaOrigenKm,
            ProgresivaDestinoKm = progresivaDestinoKm,
        };
    }

    /// <summary>
    /// La precisión 9,3 del diccionario. Sin esta regla, la base guarda 12.3456 como 12.346 sin avisar,
    /// y rechaza 1000000 con un error que la API devuelve como 500.
    /// </summary>
    private static void RevisarPrecision(decimal progresivaKm, string cual)
    {
        if (progresivaKm > ProgresivaMaximaKm)
            throw new DomainException($"La progresiva {cual} no puede pasar de 999999.999 km.");
        if (decimal.Round(progresivaKm, DecimalesDeLaProgresiva) != progresivaKm)
            throw new DomainException($"La progresiva {cual} admite hasta tres decimales: un metro.");
    }
}
```

El puerto, `src/EJ-N1.12.Tramos.Domain/ITramoRepository.cs`, es la interfaz de tres métodos que se leyó en [T-N1.1.3, parte 4](#t-n1-1-3) (`GetByIdAsync`, `ExistsByCodigoAsync` y `AddAsync`). `ITramoRepository` está en esta carpeta porque `Domain` la declara; por qué se declara en el centro se explica en [T-N1.3.1](#t-n1-3-1), y cómo la usa el alta, en [T-N1.5.2](#t-n1-5-2). Cómo se lee cada regla desde el diccionario está en [T-N1.4.2](#t-n1-4-2). Las pruebas (`TramoTests.cs` y `CodigoDeTramoTests.cs`, veinte casos) se copian de la carpeta del ejemplo.

Sobre el comentario de `RevisarPrecision`: los tres decimales son una regla del negocio (el diccionario mide las progresivas con resolución de un metro, y eso valdría en una planilla en papel). El tope de 999.999,999 km, en cambio, sale del tipo de la columna; el caso lo repite en el dominio para que la API responda 422 con el motivo y no 500 (**criterio de esta guía**; [T-N1.4.2](#t-n1-4-2)). Lo que el comentario dice de la base lo mide la sonda del final de `EJ-N1.12-Entidad-Tramo/SALIDA.md`, sobre una copia de EJ-N3.3 sin la regla: la API responde 500 a `1000000` y 201 a `12.3456`, y la base guarda el tramo con destino `12.346`. El tipo de la columna, solo, da esto (paso S5):

```text
 progresiva_km 
---------------
        12.346
    999999.999
(2 rows)

INSERT 0 2
ERROR:  22003: numeric field overflow
DETAIL:  A field with precision 9, scale 3 must round to an absolute value less than 10^6.
```

Con la regla, los dos pedidos responden 422 y no se escribe nada (`EJ-N3.3-Endpoints-Tramo/SALIDA.md`, paso 6).

Con el SDK instalado, desde la carpeta del ejemplo: `dotnet test EJ-N1.12-Entidad-Tramo.slnx`. Sin instalarlo, desde la raíz del repositorio de guías se abre un contenedor con la imagen fijada, y adentro se escriben las mismas órdenes (las opciones de `docker run` se explican en [U-N6.2](#u-n6-2), la unidad dueña):

```bash
docker run --rm -it -v "$PWD":/repo -w /repo/Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo \
  --user "$(id -u):$(id -g)" -e HOME=/tmp -e DOTNET_NOLOGO=1 -e DOTNET_CLI_TELEMETRY_OPTOUT=1 \
  mcr.microsoft.com/dotnet/sdk:10.0.403 bash
```

Resultado capturado: `dotnet build` da 0 avisos y 0 errores, y `dotnet test` da 25 pruebas en verde, 21 de ellas en `Domain` (las veinte del tramo y la de la capa, que comprueba que `Domain` sigue sin referenciar a nadie): `Passed!  - Failed:     0, Passed:    21, Skipped:     0, Total:    21` (`SALIDA.md`, paso 2).

**La falla provocada.** Para ver que el atajo no existe, se escribe en el proyecto de pruebas un archivo que intenta los dos:

```csharp
// tests/EJ-N1.12.Tramos.Domain.Tests/Intento.cs — se borra después de compilar
namespace Tramos.Domain.Tests;

// Falla provocada: dos atajos que las reglas del tramo no dejan tomar.
public static class Intento
{
    public static void AcortarDesdeAfuera(Tramo tramo) => tramo.ProgresivaDestinoKm = 1m;

    public static Tramo CrearSinReglas() => new Tramo();
}
```

`dotnet build tests/EJ-N1.12.Tramos.Domain.Tests/EJ-N1.12.Tramos.Domain.Tests.csproj` sale con código 1 y dos errores del compilador (`SALIDA.md`, paso 4; fragmento, con la ruta del archivo recortada):

```text
Intento.cs(6,59): error CS0200: Property or indexer 'Tramo.ProgresivaDestinoKm' cannot be assigned to -- it is read only
Intento.cs(8,49): error CS1729: 'Tramo' does not contain a constructor that takes 0 arguments
```

Cómo leerla: desde otro proyecto, el `private set` se informa como «read only» y el constructor privado como «no hay constructor sin argumentos». Los códigos son los medidos, `CS0200` y `CS1729`, no otros que uno podría esperar por la palabra «privado». Después, `rm tests/EJ-N1.12.Tramos.Domain.Tests/Intento.cs` y `dotnet test` vuelve a dar 25 en verde (paso 5).

**EJ-N1.4 (E).** Demuestra lo mismo en otro dominio, el `Producto` del laboratorio de la guía de arquitectura: `L09` compila `Domain` solo, sin dependencias (`Build succeeded.`, 0 errores), y `L10` intenta `producto.Precio = -1m` desde `Application` y falla con `error CS0200: Property or indexer 'Producto.Precio' cannot be assigned to -- it is read only`. Precondiciones: el laboratorio de Lab-Documentos y la imagen `mcr.microsoft.com/dotnet/sdk:10.0` (SDK 10.0.400, digest `sha256:e1ffd2a9…a64c`; la etiqueta se mueve, el digest no). Resultado esperado: el de las capturas. Sirve para ver que el error no es del caso vial: es lo que hace el compilador con cualquier setter privado. Dónde: `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/L09-domain.txt` y `L10-setter-privado.txt`, en el repositorio público Lab-Documentos (https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9` (las capturas no cambian desde `203ebd7`; corridas el 2026-09-18 con el SDK 10.0.400, no con el 10.0.403 de las guías).

#### 5. Preguntas guía

- ¿Qué línea de `Tramo` tendrías que cambiar para que otro proyecto pudiera crear un tramo con el destino antes del origen, y qué error del compilador dejaría de aparecer?
  - *Pista:* [T-N1.4.1, parte 4](#t-n1-4-1): el `Tramo` de EJ-N1.12 y «La falla provocada», con los dos errores del compilador.
- Te pasan una clase con todas sus propiedades `{ get; set; }` y las validaciones en el formulario: ¿qué entrada al sistema las saltea, y qué le cambiarías primero?
  - *Pista:* [T-N1.4.1, parte 2](#t-n1-4-1), el bloque «¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía?», y la primera fila de la parte 6.
- ¿Por qué `CodigoDeTramo` es un `record` y `Tramo` no?
  - *Pista:* [T-N1.4.1, parte 2](#t-n1-4-1): los bloques de la entidad y del objeto de valor, y cómo se compara cada uno.
- ¿Cuándo no aplica? Cuando la clase no tiene ninguna regla que proteger: un catálogo de valores con código y nombre. Ahí no hay invariante, y una clase con propiedades públicas es honesta (`ARQ` §3.5).
  - *Pista:* [T-N1.4.1, parte 2](#t-n1-4-1), el bloque de la invariante y sus tres condiciones.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `public decimal ProgresivaDestinoKm { get; set; }` y la validación en la pantalla | `private set` y la validación en `Tramo.Crear`, único camino para crear |
| El código del tramo como `string` que se valida en cada lugar que lo usa | `CodigoDeTramo`, un objeto de valor que valida una vez al crearse |
| `Superficie` que empieza en 0, y un tramo «pavimentado» que nadie eligió | El `enum` empieza en 1 y `Enum.IsDefined` rechaza el 0 (prueba `Crear_sin_elegir_la_superficie_se_rechaza`) |

**Antipatrones.** La entidad como bolsa de datos con las reglas repartidas en los handlers; validar en el caso de uso y dejar la entidad abierta, con la regla repetida en cada caso de uso (`ARQ` §3.4); quitar el `set` del todo para «endurecer» la propiedad, que deja de guardarse con EF Core (`ARQ` §3.4, captura `V07`).

**Puntos clave.**
- La entidad es lo que es verdad del tramo en toda vía que pase por la aplicación: identidad más reglas. Lo que escribe QGIS, en [T-N1.4.3](#t-n1-4-3).
- El objeto de valor no tiene identidad: se compara por su contenido.
- La regla de negocio pasa la prueba del papel; la invariante, además, vale siempre y se verifica al crear.
- El compilador protege la regla: `CS0200` y `CS1729` son la prueba.

#### 7. Anexo

Plantilla comentada de una entidad con reglas:

```csharp
public class <Entidad>
{
    // ¿Qué la identifica aunque cambien todos sus datos?
    public Guid Id { get; private set; }

    // ¿Qué datos tiene? ¿Puede faltar alguno sin que deje de existir? (si puede, es anulable)
    public <Tipo> <Dato> { get; private set; }

    // ¿Hay algún camino para crearla que no pase por las reglas? (debe responderse «no»)
    private <Entidad>() { }

    // ¿Qué tiene que ser cierto para que exista? Cada «si no…» es un rechazo.
    public static <Entidad> Crear(/* … */) { /* validar, después crear */ }
}
```

**Lista de verificación.**
- [ ] El constructor es privado y hay un solo método de fábrica.
- [ ] Ninguna propiedad tiene `set` público.
- [ ] Cada regla pasa la prueba del papel; las técnicas no están en `Domain`.
- [ ] La falla provocada no compila, y las pruebas sin base están en verde.

**Fuentes.**
- Lab-Documentos (repositorio público, https://github.com/hdcm-dev/Lab-Documentos), revisión `19fa5b9`: [`Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md) (`ARQ`), §3.1 a §3.5, §3.7 y §5.4; las capturas `L09` y `L10` de `Examples/Dot-NET-Arquitectura-Lab/capturas/` y `V07` de `Examples/Dot-NET-Arquitectura-Lab/Variantes/capturas/` (SDK 10.0.400, digest `sha256:e1ffd2a9…a64c`).
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/` (`README.md` y `SALIDA.md`, 2026-12-09) y `01-Marco-De-Referencia/Caso-De-Estudio.md`.

<a id="t-n1-4-2"></a>
### T-N1.4.2 Una regla del dominio vial

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N1.12 (ver [T-N1.4.1](#t-n1-4-1))

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer una fila del diccionario de datos v1 y decir qué parte es regla del dominio, qué parte es del caso de uso y qué parte de la base, y a encontrar cada una en el código de `Tramo` y `CodigoDeTramo`.

**Qué se necesita.** [T-N1.4.1](#t-n1-4-1) y la tabla del tramo del diccionario (`Caso-De-Estudio.md` §4.3).

Las reglas del tramo no se inventan en el código: salen del diccionario, que el Plan de Trabajo de la PPS pide como entregable («diccionario v1», cuerpo<!-- etapa 6: 01_PLAN-CUERPO.md:L339 -->) y contra el cual se rechazan los datos («rechazo de datos inválidos según el diccionario», anexos<!-- etapa 6: 02_PLAN-ANEXOS.md:L206 -->, en la fila del bacheo, que vale igual para el tramo). En el caso de estudio el diccionario v1 está dado. Su última columna dice dónde valida cada regla el código de la guía 1, y esta sección recorre esa columna para el tramo: el formato del código, el orden y la precisión de las progresivas, y la superficie.

#### 2. Definición

**Pregunta: la de [T-N1.4.1](#t-n1-4-1)**, «¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía?», aplicada a una fila del diccionario.

**Respuesta: la parte de la fila que el diccionario asigna al dominio, escrita en `Tramo.Crear` o en `CodigoDeTramo.Crear`.**

Resuelve el paso del documento al código: cada regla con un dueño. **Qué no es:** el formato que usa el sistema de referencia del dominio. Que un sistema existente codifique sus tramos de cierta forma es comportamiento de ese sistema, no un requisito del caso; los prefijos `RH` y `RI` se tomaron de allí, sin otro sentido (`Caso-De-Estudio.md` §8). Tampoco es la validación de la forma del pedido en la API: que falte un campo o que la superficie no sea una palabra del catálogo lo rechaza el contrato, con 400, y no llega al dominio ([T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->).

Un término de apoyo: **precisión 9,3**, un número de hasta 9 dígitos, 3 de ellos decimales; en kilómetros, hasta 999.999,999 km con resolución de un metro (`Caso-De-Estudio.md` §4, «Precisiones»). Las dos mitades tienen dueños distintos. Los tres decimales son del negocio: la progresiva se mide al metro, y eso pasa la prueba del papel. El tope de 999.999,999 km sale del tipo de la columna, una razón técnica que [T-N1.4.1](#t-n1-4-1) deja fuera de `Domain`; el caso lo repite en el dominio para que la API responda 422 con el motivo y no 500 (el 422 de `1000000` está corrido en EJ-N3.3, `SALIDA.md`, paso 6). **Criterio de esta guía**, declarado como la excepción a lo que dice la parte 5 sobre las restricciones técnicas. Por eso las progresivas son `decimal` y no `double`: Microsoft recomienda `decimal` cuando la precisión «is determined by the number of digits to the right of the decimal point», y avisa que 0.1 se representa exacto en `decimal` y en ningún `double` ([Microsoft Learn, *Floating-point numeric types*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/floating-point-numeric-types)).

**Del diccionario al código, fila por fila** (tramo, `Caso-De-Estudio.md` §4.3):

| Dato del diccionario | Regla | Dónde la valida el código | En EJ-N1.12 |
| --- | --- | --- | --- |
| Código | Diez caracteres: `RN`, `RH` o `RI`, cuatro dígitos de ruta y cuatro de orden; sin espacios y en mayúsculas | Dominio (formato) | `CodigoDeTramo.Crear`: `Trim().ToUpperInvariant()`, largo 10, prefijo de la lista, dígitos |
| Código | Obligatorio en el alta desde la aplicación; no se repite | Caso de uso; la base (único) | No está aquí: es de [U-N1.5](#u-n1-5) (EJ-N1.13) y de la base |
| Ruta del tramo | Los 6 primeros caracteres del código; la ruta tiene que existir | Caso de uso; la base (clave foránea) | `CodigoDeTramo.Ruta`; que exista, en [U-N1.5](#u-n1-5) |
| Superficie | Un valor del catálogo | Contrato (400); dominio; la base | `Enum.IsDefined(superficie)` en `Tramo.Crear` |
| Progresiva de origen | No negativa; precisión 9,3 | Contrato (obligatoria); dominio | `progresivaOrigenKm < 0`; `RevisarPrecision` |
| Progresiva de destino | Mayor que la de origen; precisión 9,3 | Contrato (obligatoria); dominio | `progresivaDestinoKm <= progresivaOrigenKm`; `RevisarPrecision` |
| Longitud | Destino menos origen; no se carga | Dominio | `LongitudKm`, sin `set` |

La segunda fila es la que más confunde: el código es obligatorio en el alta, pero el tramo puede existir sin él. Por qué, en [T-N1.4.3](#t-n1-4-3).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | Los criterios de la historia HC-2 que rechazan `RX12` y el destino menor que el origen salen de estas reglas | C4: la superficie fuera del catálogo se rechaza |
| E2 | El bacheo valida su progresiva contra las del tramo: por eso las del tramo tienen que estar bien | El área y la progresiva del bacheo tienen su propia fila del diccionario (§4.4), con reglas en su entidad |
| E3 | El técnico que escribe en QGIS no pasa por estas reglas: la base sólo sostiene las que tiene ([T-N1.4.3](#t-n1-4-3)) | C5: datos parciales |
| E4 | Las pruebas de las reglas corren sin base, en cualquier computadora | — |
| E5, E6 · No aplica | Fuera del compromiso | — |
| E7 | Leer el diccionario antes de escribir código: la columna «Dónde se valida» reparte el trabajo por capa | — |

En C1, con B la regla sale de la historia y del diccionario; con C, de la especificación, que cita el diccionario. El código y las pruebas son los mismos.

#### 4. Ejemplos concretos

**EJ-N1.12 (ver [T-N1.4.1](#t-n1-4-1)).** De este ejemplo se usan las pruebas de las reglas del diccionario. Corren sin base, con un filtro por nombre (`SALIDA.md`, paso 3):

```bash
dotnet test tests/EJ-N1.12.Tramos.Domain.Tests/EJ-N1.12.Tramos.Domain.Tests.csproj --no-build \
  --filter "FullyQualifiedName~fuera_de_rango|FullyQualifiedName~decimales|FullyQualifiedName~ceros|FullyQualifiedName~mas_grande|FullyQualifiedName~otro_formato" \
  --logger "console;verbosity=normal"
```

Salida capturada (las líneas de resultado, en el orden en que salieron):

```text
  Passed Un_codigo_con_otro_formato_se_rechaza("RN9999002") [3 ms]
  Passed Un_codigo_con_otro_formato_se_rechaza("RX99990020") [< 1 ms]
  Passed Un_codigo_con_otro_formato_se_rechaza("RN9999002A") [< 1 ms]
  Passed Un_codigo_con_otro_formato_se_rechaza("RX12") [< 1 ms]
  Passed Un_codigo_con_otro_formato_se_rechaza("RP99990020") [< 1 ms]
  Passed Un_codigo_con_otro_formato_se_rechaza("RN999A0020") [< 1 ms]
  Passed Un_codigo_con_otro_formato_se_rechaza("") [< 1 ms]
  Passed Crear_con_ceros_de_mas_a_la_derecha_se_acepta [1 ms]
  Passed Crear_con_la_progresiva_mas_grande_y_tres_decimales_se_acepta [< 1 ms]
  Passed Crear_con_mas_de_tres_decimales_se_rechaza("0","12.3456") [< 1 ms]
  Passed Crear_con_mas_de_tres_decimales_se_rechaza("0.0005","12.5") [< 1 ms]
  Passed Crear_con_una_progresiva_fuera_de_rango_se_rechaza("0","1000000") [< 1 ms]
  Passed Crear_con_una_progresiva_fuera_de_rango_se_rechaza("1000000","1000001") [< 1 ms]

Test Run Successful.
Total tests: 13
```

Cómo leerla: cada línea es un valor del diccionario puesto a prueba. `RX12` es el inválido que da el diccionario; `RP99990020` y `RN999A0020` rompen la parte de la ruta; `1000000` pasa del tope 999999.999; `12.3456` y `0.0005` tienen cuatro decimales. Las dos aceptadas muestran el borde: `999999.999` con origen `12.345`, y `12.5000`, que como `decimal` vale lo mismo que `12.5` y pasa, porque `RevisarPrecision` compara el valor con su redondeo a tres decimales. Dónde: `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/SALIDA.md`, paso 3, en el repositorio de guías (revisión `aa7a889`).

#### 5. Preguntas guía

- Tomá la fila «Progresiva de destino» del diccionario: ¿qué línea de `Tramo.Crear` la cumple, y qué prueba la vería fallar si la borrás?
  - *Pista:* la tabla «Del diccionario al código», en [T-N1.4.2, parte 2](#t-n1-4-2), y la salida del paso 3 en la parte 4.
- Un compañero valida el formato del código en el controlador: ¿qué vía de entrada queda sin la regla, y dónde la moverías?
  - *Pista:* el primer bloque de [T-N1.4.1, parte 2](#t-n1-4-1) (las vías que pasan por la aplicación) y el «Qué no es» de [T-N1.4.2, parte 2](#t-n1-4-2).
- ¿Por qué `rn99990020` se acepta y se guarda `RN99990020`, pero la superficie no se pasa a mayúsculas? (`Caso-De-Estudio.md` §4; el 400 de `pavimentada` está corrido en EJ-N3.3, `SALIDA.md`, paso 6)
  - *Pista:* las filas «Código» y «Superficie» de la tabla de [T-N1.4.2, parte 2](#t-n1-4-2): qué hace cada una con lo que llega y quién rechaza.
- ¿Cuándo no aplica? Cuando el dato no tiene regla de negocio, sólo una restricción técnica (el largo de una columna): esa va en la configuración de la base, no en `Domain` ([T-N2.1.4](#t-n2-1-4)<!-- etapa 6 -->). La excepción declarada es el tope de las progresivas, que el caso repite en el dominio para responder 422 (parte 2).
  - *Pista:* el bloque de la regla de negocio («prueba del papel») de [T-N1.4.1, parte 2](#t-n1-4-1), y la precisión 9,3 de [T-N1.4.2, parte 2](#t-n1-4-2).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El código tiene 10 caracteres» en un `[MaxLength(10)]` del contrato y nada más | El formato completo en `CodigoDeTramo.Crear`; el largo de la columna, además, en la base |
| Progresivas `double`, y un tramo de 12,3456 km que la base redondea sin avisar | `decimal`; los tres decimales del diccionario, comprobados en el dominio, y el tope del tipo repetido allí para responder 422 (criterio de esta guía) |
| Una regla en el código que el diccionario no tiene | Cada regla del código remite a una fila del diccionario; si falta la fila, se pide antes de escribirla |

**Antipatrones.** Copiar el formato del sistema de referencia como si fuera requisito; poner en el dominio lo que el diccionario asigna al caso de uso (que el código no se repita pide mirar los demás tramos); probar sólo el valor válido y no los inválidos que da el diccionario.

**Puntos clave.**
- La columna «Dónde se valida» del diccionario reparte cada regla entre dominio, caso de uso, contrato y base.
- El dominio valida lo que puede saber mirando el tramo solo: formato, orden, precisión, superficie.
- Lo que pide mirar otros datos (código repetido, ruta existente) es del caso de uso.

#### 7. Anexo

Plantilla comentada para pasar una fila del diccionario al código:

| Campo | Pregunta que lo completa |
| --- | --- |
| Dato | ¿Qué dato del diccionario es, y de qué entidad? |
| Regla | ¿Qué dice la fila, con un valor válido y uno inválido? |
| Dueño | ¿Se sabe mirando la entidad sola (dominio), mirando otros datos (caso de uso) o es la forma del pedido (contrato)? |
| Línea | ¿En qué método y en qué línea queda escrita? |
| Prueba | ¿Qué prueba usa el valor inválido del diccionario y la ve rechazar? |

**Lista de verificación.**
- [ ] Cada regla del dominio tiene su fila en el diccionario.
- [ ] El valor inválido de cada fila tiene una prueba que lo rechaza.
- [ ] Lo que pide consultar otros datos no está en la entidad.

**Fuentes.**
- Microsoft Learn, [*Floating-point numeric types*](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/floating-point-numeric-types), consultado el 2026-12-09.
- Repositorio de guías: `01-Marco-De-Referencia/Caso-De-Estudio.md` §4.3 y §8; `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/SALIDA.md` y `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/SALIDA.md`, paso 6 (2026-12-09).

<a id="t-n1-4-3"></a>
### T-N1.4.3 Qué regla vive en la base

Marca PPS: esencial · Escenarios: E1, E2, E3 · Ejemplos: EJ-N1.12 (ver [T-N1.4.1](#t-n1-4-1)); EJ-N2.7 (AC, guía 1: ver [T-N2.1.4](#t-n2-1-4)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir qué reglas del tramo son invariantes, por qué el código no lo es, y qué parte de las reglas sostiene la base para lo que no pasa por la aplicación.

**Qué se necesita.** [T-N1.4.1](#t-n1-4-1) y [T-N1.4.2](#t-n1-4-2).

En el proyecto, la aplicación no es la única que escribe tramos. El Plan de Trabajo de la PPS da al técnico una cuenta propia de la base con la que, desde QGIS, «da de alta tramos y cambia la geometría y, en tramos, ruta y código» (glosario<!-- etapa 6: 05_GLOSARIO-Y-REFERENCIAS.md:L81 -->), y define el «tramo incompleto»: el «dado de alta desde QGIS sin ruta o sin código; la base lo marca así hasta que se completa»<!-- etapa 6: 05_GLOSARIO-Y-REFERENCIAS.md:L83 -->. En el caso, la ruta sale del código (`Caso-De-Estudio.md` §4.3): por eso `EstaIncompleto` mira sólo el código. Una fila de QGIS con código y sin ruta, o con una ruta que no es la de su código, es un límite de la v1 (`Caso-De-Estudio.md` §8), y en la v1 la base no marca nada: la marca es de los Bloques 1 y 2 ([T-N9.3.4](#t-n9-3-4)<!-- etapa 6 -->). Por eso el mismo Plan pide pruebas contra la base real, «porque parte de las reglas viven en la base» (cuerpo<!-- etapa 6: 01_PLAN-CUERPO.md:L237 -->). Esta sección saca dos consecuencias: el código no es invariante del tramo, y una regla del dominio no protege lo que entra por otra puerta.

#### 2. Definición

**¿Qué regla, si se rompe, hace que el objeto no deba existir?**

**Respuesta: la invariante; en el tramo, las progresivas en orden y con sus tres decimales, y una superficie elegida (el tope de las progresivas lo comprueba `Tramo.Crear`, pero es del tipo, [T-N1.4.2](#t-n1-4-2)); el código no, porque un tramo sin código existe, incompleto.**

Resuelve qué va en `Tramo.Crear` y qué no. Si el tramo sin código existe en el proyecto, exigir el código al crearlo bloquearía un caso legítimo, el tramo que llega desde QGIS. La regla «si hay código, tiene el formato» sí es invariante, y la cumple `CodigoDeTramo.Crear`; la regla «el alta desde la aplicación trae código» es del caso de uso. Es la misma separación que hace la guía de arquitectura con el producto que puede no tener precio todavía: «si hay precio, es mayor a cero» es invariante, y «no se vende sin precio» es la precondición de vender (`ARQ` §3.7, tabla, `L783`). **Qué no es:** una regla obligatoria del alta. Obligatorio en un formulario no quiere decir invariante: el código es obligatorio en el alta y opcional en el tramo (`Caso-De-Estudio.md` §4.3, fila «Código»).

**¿Quién frena una fila que entra a la tabla sin pasar por la aplicación?**

**Respuesta: sólo la base, con las restricciones que tenga declaradas: valores admitidos (`CHECK`), índices únicos y claves foráneas.**

Términos de apoyo: **SQL**, el lenguaje con que se escriben y leen las filas de una base; **`CHECK`**, la restricción que limita los valores de una columna; **índice único**, el que impide dos filas con el mismo valor; **clave foránea**, la columna que tiene que apuntar a una fila que existe en otra tabla; **migración**, el archivo que crea o cambia las tablas, generado desde el código; **`SqlState`**, el código de cinco caracteres con que PostgreSQL informa un error. Se aprenden en [T-N2.1.4](#t-n2-1-4)<!-- etapa 6 -->.

Resuelve qué pasa con el tramo que escribe QGIS. **Qué no es:** la entidad. `Tramo.Crear` sólo frena lo que pasa por `Tramo.Crear`, y una fila escrita con SQL no pasa. Tampoco es «todas las reglas del diccionario»: en la versión 1 del caso, la base comprueba que el código no se repita, que la superficie esté en el catálogo, que la ruta exista y los largos, pero no el formato del código, que la ruta sea la de su código, ni las progresivas (`Caso-De-Estudio.md` §8, «Las reglas que no viven en la base»); de las progresivas, el tipo de la columna sólo frena los dígitos enteros de más (abajo). Llevar esas reglas a la base lo decide el capítulo que integra QGIS, en los Bloques 1 y 2 ([T-N9.3.4](#t-n9-3-4)<!-- etapa 6 -->, del complemento de Mapas).

```mermaid
flowchart LR
  P["Panel o API"] --> CU["Caso de uso del alta<br/>(código obligatorio, no repetido, ruta existe)"]
  CU --> D["Tramo.Crear<br/>(invariantes: progresivas, superficie)"]
  D --> B[("Base<br/>CHECK superficie · código único · FK ruta")]
  Q["QGIS, cuenta de técnico"] -->|SQL directo| B
```

Las dos vías llegan a la base; sólo la de arriba pasa por el dominio.

Un dato de la base que conviene conocer: la columna de una progresiva es `numeric(9,3)`. Según la documentación de PostgreSQL, si un valor trae más decimales que la columna, «the system will round the value to the specified number of fractional digits», y si los dígitos enteros pasan de la precisión menos la escala, «an error is raised» ([PostgreSQL 18, *Numeric Types*](https://www.postgresql.org/docs/18/datatype-numeric.html)). Esto no es lo que pone la precisión en el dominio: los tres decimales están allí porque el diccionario mide al metro, y el tope, porque el caso quiere responder 422 y no 500 ([T-N1.4.2](#t-n1-4-2), criterio de esta guía). Lo que muestra es que, para una fila escrita por QGIS, la base redondea los decimales de más sin avisar y rechaza los enteros de más; el comportamiento sale de la documentación (`Caso-De-Estudio.md` §8), y la sonda de `EJ-N1.12-Entidad-Tramo/SALIDA.md` lo confirma: `12.3456` vuelve como `12.346`, y `1000000` da el error `22003` (paso S5).

El artefacto que deja la sección, la tabla de reglas por vía (parte 7), es el que usa la pregunta siguiente: cuando el dominio rechaza, ¿cómo se lo dice a quien lo llamó? ([T-N1.4.4](#t-n1-4-4)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta por la aplicación pasa por el caso de uso, el dominio y la base: tres defensas para el código | C4: la superficie la frenan el dominio y la base |
| E2 | El bacheo pide que su tramo exista (clave foránea); su área y su progresiva no las comprueba la base en la v1 | — |
| E3 | La cuenta de técnico escribe directo: sólo valen las restricciones de la base | C5: el tramo incompleto es un estado legítimo, no un error |
| E4 | Las restricciones viajan en la migración: en otra computadora, la base se crea con las mismas | — |
| E5, E6 · No aplica | Fuera del compromiso | — |
| E7 | Antes de codificar, decidir qué regla lleva la base, porque QGIS la necesita | — |

#### 4. Ejemplos concretos

**EJ-N1.12 (ver [T-N1.4.1](#t-n1-4-1)).** Usa de él dos líneas de `Tramo`, `CodigoDeTramo? Codigo` y `EstaIncompleto => Codigo is null`, y la prueba `Crear_sin_codigo_da_un_tramo_incompleto`, que crea un tramo con `Tramo.Crear(null, Superficie.NoPavimentada, 0m, 3m)` y comprueba que queda incompleto. Está entre las 21 pruebas en verde de `Domain` (`SALIDA.md`, paso 2).

**EJ-N2.7 (AC, guía 1: ver [T-N2.1.4](#t-n2-1-4)<!-- etapa 6 -->).** Demuestra qué restricciones tiene la base del tramo y que frena una fila escrita con SQL sin pasar por `Tramo.Crear`. Precondiciones: la base PostgreSQL con PostGIS del complemento de Entorno y la primera migración, que se enseñan en los capítulos de EF Core. Resultado esperado: el de su `SALIDA.md`. De ella se usan dos cosas. El SQL de la tabla que genera la migración (paso 12; fragmento: falta el índice `IX_Tramos_RutaCodigo`, que no es una regla):

```text
CREATE TABLE "Tramos" (
    "Id" uuid NOT NULL,
    "Codigo" character varying(10),
    "Superficie" integer NOT NULL,
    "ProgresivaOrigenKm" numeric(9,3) NOT NULL,
    "ProgresivaDestinoKm" numeric(9,3) NOT NULL,
    "RutaCodigo" character varying(6),
    CONSTRAINT "PK_Tramos" PRIMARY KEY ("Id"),
    CONSTRAINT "CK_Tramos_Superficie" CHECK ("Superficie" IN (1, 2)),
    CONSTRAINT "FK_Tramos_Rutas_RutaCodigo" FOREIGN KEY ("RutaCodigo") REFERENCES "Rutas" ("Codigo") ON DELETE RESTRICT
);

CREATE UNIQUE INDEX "IX_Tramos_Codigo" ON "Tramos" ("Codigo");
```

Cómo leerlo: `Codigo` y `RutaCodigo` admiten nulo, como el tramo incompleto; la superficie tiene su `CHECK`; el código, su índice único; la ruta, su clave foránea. Sobre las progresivas no hay ninguna restricción declarada, y lo que hace el tipo `numeric(9,3)` cambia según la regla: el orden no lo frena; un valor con más dígitos enteros lo rechaza con error, y uno con más decimales lo redondea sin avisar (documentación de PostgreSQL, parte 2; medido en la sonda de EJ-N1.12, paso S5). Y la falla provocada (paso 17): una fila con superficie 9 escrita con SQL, como lo haría QGIS, la rechaza la base:

```text
Superficie 9: SqlState 23514, restricción CK_Tramos_Superficie: new row for relation "Tramos" violates check constraint "CK_Tramos_Superficie"
```

Dónde: `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, segunda parte, pasos 12 y 17, en el repositorio de guías (corrido el 2026-12-09 con `postgis/postgis:18-3.7` y el SDK 10.0.403; revisión `aa7a889`). Una fila escrita por SQL con el destino antes del origen no se corrió: por el script, la base no tiene con qué rechazarla, y `Caso-De-Estudio.md` §8 lo declara como límite de la v1 (SIN VERIFICAR como corrida).

#### 5. Preguntas guía

- ¿Qué regla del tramo frenaría la base si el técnico escribe desde QGIS un tramo con superficie 9? ¿Y uno con el destino antes del origen?
  - *Pista:* [T-N1.4.3, parte 4](#t-n1-4-3): el SQL de EJ-N2.7 y su falla provocada; y la tabla de reglas por vía de la parte 7.
- Te proponen exigir el código en `Tramo.Crear` «para que nunca falte»: ¿qué vía deja de poder cargar un tramo, y qué dice el Plan de Trabajo de ese tramo?
  - *Pista:* la apertura de [T-N1.4.3](#t-n1-4-3), con el tramo incompleto del Plan, y el primer bloque de su parte 2.
- ¿Qué tendría que cambiar en la migración para que la base también sostenga el orden de las progresivas, y qué capítulo lo decide?
  - *Pista:* [T-N1.4.3, parte 2](#t-n1-4-3): los términos de apoyo (`CHECK`, migración) y el final del bloque «¿Quién frena una fila que entra a la tabla sin pasar por la aplicación?».
- ¿Cuándo no aplica? Cuando sólo la aplicación escribe en la base: entonces la base no es una segunda puerta, y sus restricciones son un respaldo, no la única defensa.
  - *Pista:* [T-N1.4.3, parte 2](#t-n1-4-3), el bloque «¿Quién frena una fila…?» y el diagrama de las dos vías.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El código es obligatorio» en `Tramo.Crear`, y QGIS no puede cargar un tramo incompleto | El código, anulable en el tramo; obligatorio sólo en el caso de uso del alta |
| «La regla está en el dominio, así que está garantizada» | «Está garantizada para lo que pasa por `Tramo.Crear`; para lo que escribe QGIS, sólo lo que tiene la base» |
| Las reglas de la base sin una lista | La lista de lo que la base sí y no comprueba, como en `Caso-De-Estudio.md` §8 |

**Antipatrones.** Tratar como invariante todo lo obligatorio de un formulario; creer que el dominio protege una tabla que otro programa escribe; esconder el tramo incompleto con un código inventado, que ocupa el índice único y parece completo.

**Puntos clave.**
- La invariante decide si el objeto puede existir; el código del tramo no la cumple, porque el tramo incompleto existe.
- Lo que entra por SQL sólo lo frena la base, y la base sólo frena lo que tiene declarado.
- En la v1, la base no comprueba el formato del código, ni el orden ni los decimales de las progresivas: es un límite declarado.

#### 7. Anexo

Plantilla comentada de la tabla de reglas por vía, una fila por regla del diccionario:

| Regla | ¿Invariante? | Dominio | Caso de uso | Base | ¿La frena si entra por QGIS? |
| --- | --- | --- | --- | --- | --- |
| ¿Qué dice la fila? | ¿Vale siempre, mirando el objeto solo? | ¿En qué método? | ¿Pide mirar otros datos? | ¿Qué restricción la declara? | Sólo si la columna «Base» no está vacía |

Completada para el tramo con lo que muestran EJ-N1.12 y el script de EJ-N2.7: superficie (sí · `Tramo.Crear` · — · `CK_Tramos_Superficie` · sí); progresivas en orden (sí · `Tramo.Crear` · — · ninguna · no); decimales de las progresivas (sí · `Tramo.Crear` · — · el tipo `numeric(9,3)` redondea sin avisar · no, la fila entra redondeada); tope de las progresivas (no, es del tipo; el dominio lo repite por criterio · `Tramo.Crear` · — · el tipo `numeric(9,3)`, con error · sí, con el error 22003, medido en la sonda de EJ-N1.12); formato del código (sí, si hay código · `CodigoDeTramo.Crear` · — · ninguna · no); código no repetido (no · — · alta · `IX_Tramos_Codigo` · sí); la ruta existe (no · — · alta · `FK_Tramos_Rutas_RutaCodigo` · sí).

**Lista de verificación.**
- [ ] Cada regla tiene su fila y su respuesta a «¿la frena si entra por QGIS?».
- [ ] Lo que la base no comprueba está declarado como límite.
- [ ] El tramo incompleto se puede crear y se reconoce (`EstaIncompleto`).

**Fuentes.**
- PostgreSQL, [*Numeric Types*](https://www.postgresql.org/docs/18/datatype-numeric.html), versión 18, consultado el 2026-12-09.
- Lab-Documentos, revisión `19fa5b9`: [`ARQ`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md) §3.7.
- Repositorio de guías: `01-Marco-De-Referencia/Caso-De-Estudio.md` §4.3 y §8; `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/SALIDA.md` y `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md` (2026-12-09).

<a id="t-n1-4-4"></a>
### T-N1.4.4 Excepción o resultado

Marca PPS: esencial; la variante que devuelve un resultado, opcional · Escenarios: E1, E2 · Ejemplos: EJ-N1.12 (ver [T-N1.4.1](#t-n1-4-1)); EJ-N3.3 (AC, guía 1: ver [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->)

#### 1. Resumen ejecutivo

**Qué se aprende.** A elegir cómo dice el dominio «no»: lanzando una excepción o devolviendo un resultado, con cuatro preguntas para decidir.

**Qué se necesita.** [T-N1.4.1](#t-n1-4-1). Qué es una excepción de C# y un bloque `try`/`catch` lo enseña [T-N1.0.2](#t-n1-0-2), como dice la apertura del capítulo; el inventario de [T-N1.0.1](#t-n1-0-1) registra dónde aparecen.

Cuando `Tramo.Crear` recibe un destino antes del origen tiene que avisarle a quien lo llamó. En los ejemplos de la guía lanza una `DomainException`, el caso de uso la deja pasar y el controlador de la API la traduce a una respuesta 422. La otra forma es que `Crear` devuelva un valor que diga «rechazado, por tal motivo», y que quien llama lo lea. Las dos son legítimas; esta sección da el criterio para elegir y muestra lo que cuesta cada una, medido en el laboratorio de la guía de arquitectura.

#### 2. Definición

**Pregunta: la de [T-N1.4.1](#t-n1-4-1)**, «¿Qué es verdad de un tramo en cualquier pantalla y en cualquier vía?», del lado de lo que no lo es: cómo se rechaza.

**Respuesta: el rechazo se lanza si señala algo que no debería pasar, y se devuelve como resultado si es esperable por la entrada que llega de afuera; es el punto de partida de la guía de arquitectura, construido sobre Fowler, y lo que decide es la cuenta de sus cuatro preguntas.**

Resuelve quién se entera del rechazo y cómo. La guía de arquitectura lo dice así: «si el rechazo es esperable por la entrada que llega, se devuelve como valor; si señala un defecto de programación del llamador, se lanza» (`ARQ` §3.8)<!-- etapa 6: ARQ L858 -->, y cita a Fowler: «if a failure is expected behavior, then you shouldn't be using exceptions», con la salvedad de que la excepción sigue siendo apropiada para datos «that you expect to have already been validated earlier in processing». **Qué no es:** la respuesta HTTP. El 422 o el 400 los elige el borde, la API, cuando traduce el rechazo ([T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->); el dominio no sabe de HTTP. Tampoco es una notificación (*Notification*), el objeto que junta todos los motivos de una vez: un resultado con un solo motivo se queda corto en un alta de cinco campos (`ARQ` §3.8)<!-- etapa 6: ARQ L906 -->.

Las cuatro preguntas de la guía de arquitectura (`ARQ` §3.8), aplicadas al alta del tramo:

| # | Pregunta | En el alta del tramo |
| --- | --- | --- |
| 1 | ¿El rechazo es esperable por la entrada que llega de afuera? | Sí: lo que se carga en el panel o en la API puede venir mal |
| 2 | ¿La persona necesita ver todos los motivos a la vez? | En un formulario, convendría; hoy el dominio informa el primero que encuentra |
| 3 | ¿El llamador hace algo distinto según el motivo? | No: la historia HC-2 pide que el sistema rechace y «dice cuál es el formato esperado», y ninguna historia pide un camino distinto por motivo |
| 4 | ¿El motivo cruza un borde sin texto de presentación? | No: lo que la HC-2 pide mostrar es el motivo en palabras, para quien carga |

La guía de arquitectura dice que dos o más síes inclinan al resultado y que, sin razones fuertes, la excepción «es menos ceremonia y está bien». El alta del tramo da un sí claro y uno a medias; el controlador de EJ-N3.3, que traduce toda `DomainException` a 422, es la consecuencia de la decisión, no su razón. **Criterio de esta guía:** los ejemplos lanzan, porque hay un rechazo por pedido y nadie ramifica por el motivo; si el panel tuviera que mostrar todos los motivos juntos (pregunta 2), el cambio sería a una notificación, no a un resultado de un solo motivo.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta rechazada llega al panel o a quien llama a la API como 422 con el mensaje del dominio | C4: «La superficie del tramo es obligatoria…» es uno de esos mensajes |
| E2 | El bacheo rechaza igual, con `DomainException` (EJ-N2.14) | — |
| E3 | No aplica: lo que escribe QGIS no pasa por el dominio; el rechazo, si lo hay, es un error de la base | — |
| E4, E5, E6 · No aplica | No cambian cómo se rechaza | — |
| E7 | Decidir, antes de codificar, si un formulario necesita todos los motivos a la vez | — |

En C1 no hay diferencia: la forma del rechazo la fija la arquitectura, no el método.

#### 4. Ejemplos concretos

**EJ-N1.12 (ver [T-N1.4.1](#t-n1-4-1)).** Usa la forma que lanza: cada regla de `Tramo.Crear` y de `CodigoDeTramo.Crear` termina en `throw new DomainException(…)`, y las pruebas lo comprueban con `Assert.Throws<DomainException>` (por ejemplo, `Crear_con_el_destino_antes_del_origen_se_rechaza`, en verde, `SALIDA.md`, paso 2). La forma que devuelve un resultado no está construida en la cadena de ejemplos del caso.

**EJ-N3.3 (AC, guía 1: ver [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->).** Muestra adónde llega la excepción: el controlador la captura y responde 422 con un `ProblemDetails` (el formato estándar de una respuesta de error HTTP en ASP.NET Core; se ve en [T-N3.1.3](#t-n3-1-3)<!-- etapa 6 -->), el `Message` en `detail`. Su `SALIDA.md`, paso 6, captura el 422 para el formato (`RX12`), las progresivas al revés, `1000000` y `12.3456`, que salen de `Tramo.Crear` y `CodigoDeTramo.Crear` sin cambios. Dónde: `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/SALIDA.md`, en el repositorio de guías (revisión `b2428a1`).

**La variante que devuelve un resultado (opcional).** El laboratorio de la guía de arquitectura compila el mismo `Producto` de las dos maneras y mide el par (`Variantes/FabricaYResultado/`). Precondiciones: Lab-Documentos y la imagen `mcr.microsoft.com/dotnet/sdk:10.0` (SDK 10.0.400, digest `sha256:e1ffd2a9…a64c`). La captura `V06-rechazos.txt` muestra, para el mismo pedido:

```text
   Create("", 3500) por excepción: DomainException: El nombre es obligatorio.
   Create("", 3500) por resultado: Aplicado = False, Codigo = NOMBRE_REQUERIDO
```

y el costo de un millón de rechazos en Release (la compilación optimizada, la que se publica):

```text
   por excepción:    4,559.2 ms     296.0 bytes por rechazo
   por resultado:       30.8 ms       0.0 bytes por rechazo
   factor: 148x a favor del resultado
   un millón de altas VÁLIDAS:      764.2 ms contra      848.1 ms
```

Cómo leerla: el resultado es mucho más barato cuando se rechaza en masa, y cuesta del mismo orden cuando todo es válido. La guía de arquitectura saca la consecuencia para una API: «en una API con un rechazo por petición, 4,6 µs no deciden nada y la elección es de diseño» (`ARQ`)<!-- etapa 6: ARQ L904 -->. La misma captura muestra el costo del otro lado: «El resultado se puede ignorar; la excepción no». Una línea que descarta el resultado compila sin avisos, y el rechazo por excepción sin `try`/`catch` corta el programa. Dónde: `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/Variantes/FabricaYResultado/` y `Variantes/capturas/V06-rechazos.txt`, repositorio público Lab-Documentos, revisión `19fa5b9` (corrida el 2026-09-21, SDK 10.0.400).

El artefacto que deja la sección, la decisión escrita con las cuatro respuestas, es el que usa la pregunta siguiente: ¿quién llama a `Tramo.Crear` en el alta, y qué pide antes de llamarlo? ([U-N1.5](#u-n1-5)).

#### 5. Preguntas guía

- Si el panel tuviera que mostrar a la vez «código mal formado» y «destino antes del origen», ¿qué cambiarías en `Tramo.Crear`, y por qué un resultado con un solo código no alcanza?
  - *Pista:* [T-N1.4.4, parte 2](#t-n1-4-4): la pregunta 2 de la tabla y el «Criterio de esta guía» que la sigue.
- Leé un `catch (Exception)` que devuelve 500 para todo: ¿qué rechazo del dominio queda disfrazado de error del servidor?
  - *Pista:* [T-N1.4.4, parte 4](#t-n1-4-4): EJ-N3.3, adónde llega la excepción y qué responde el controlador; y el «Qué no es» de la parte 2.
- ¿Qué pasa con un resultado de rechazo que nadie lee, y con una excepción que nadie captura?
  - *Pista:* [T-N1.4.4, parte 4](#t-n1-4-4), el «Cómo leerla» de la variante que devuelve un resultado.
- ¿Cuándo no aplica? Cuando la entrada ya llega validada y un rechazo sería un error de programación: ahí se lanza sin discutir (`ARQ` §3.8).
  - *Pista:* [T-N1.4.4, parte 2](#t-n1-4-4): la cita de Fowler y su salvedad.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `throw new Exception("error")` para una regla del tramo | `DomainException` con un mensaje que entiende quien carga |
| Un resultado de rechazo que el llamador descarta sin mirar | Si se devuelve, el llamador lo lee siempre; si no hay garantía, se lanza |
| El dominio devuelve «422» | El dominio dice qué regla se rompió; el borde elige el código HTTP |

**Antipatrones.** Mezclar las dos formas en una misma entidad sin criterio; usar excepciones para la lógica de control dentro de un lote grande, donde el costo medido sí pesa; capturar la excepción de dominio en el caso de uso para «arreglarla» en silencio.

**Puntos clave.**
- Se lanza lo que no debería pasar; se devuelve lo esperable que el llamador va a tratar.
- Los ejemplos lanzan `DomainException`, y la API la traduce a 422.
- Un resultado se puede ignorar; una excepción, no.
- Para mostrar todos los motivos juntos hace falta una notificación, no un resultado de un motivo.

#### 7. Anexo

Las cuatro preguntas, como plantilla para decidir en otra entidad:

| Pregunta | Sí / No | Comentario |
| --- | --- | --- |
| ¿El rechazo es esperable por la entrada de afuera? | | ¿Quién carga el dato, y puede equivocarse? |
| ¿Hacen falta todos los motivos a la vez? | | Si sí, notificación |
| ¿El llamador ramifica según el motivo? | | ¿Qué hace distinto con cada uno? |
| ¿El motivo cruza un borde sin texto? | | ¿Viaja un código o un mensaje? |
| Decisión | | Dos o más síes: resultado; si no, excepción (`ARQ` §3.8) |

**Lista de verificación.**
- [ ] Cada regla rechaza con un tipo propio del dominio, no con `Exception`.
- [ ] La decisión está escrita, con las cuatro respuestas.
- [ ] El borde traduce el rechazo a HTTP; el dominio no conoce códigos HTTP.

**Fuentes.**
- Lab-Documentos, revisión `19fa5b9`: [`ARQ`](https://github.com/hdcm-dev/Lab-Documentos/blob/19fa5b9/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md) §3.8 y `Examples/Dot-NET-Arquitectura-Lab/Variantes/capturas/V06-rechazos.txt`.
- Fowler, M. (2014). [*Replacing Throwing Exceptions with Notification in Validations*](https://martinfowler.com/articles/replaceThrowWithNotification.html), citado en `ARQ` §3.8.
- Repositorio de guías: `Ejemplos/01-Clean/EJ-N1.12-Entidad-Tramo/SALIDA.md` y `Ejemplos/01-Clean/EJ-N3.3-Endpoints-Tramo/SALIDA.md` (2026-12-09).
