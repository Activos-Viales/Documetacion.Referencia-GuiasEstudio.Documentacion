<a id="u-n2-1"></a>
## U-N2.1 Modelo relacional, mapeo, confirmación, repositorio y consulta

Marca PPS: esencial

**Qué es.** Hasta acá el tramo vive en memoria: `Tramo.Crear` hace cumplir sus reglas, pero cuando el programa termina, el tramo desaparece. Esta unidad lleva el diccionario de datos del caso a tablas de una base, guarda el tramo como una fila sin que la clase `Tramo` se entere, y separa tres trabajos que se suelen mezclar: preparar una escritura, confirmarla y leer sin preparar nada. Qué es el contexto de EF Core y cómo sigue los cambios se enseña en la apertura de [U-N2.7](#u-n2-7), que se lee entre las dos partes de este capítulo.

**Para quién.** El practicante que construye la porción del tramo (E1) y después la del bacheo (E2), con el método tradicional o con SDD (C1), y que tiene que respetar la superficie del catálogo (C4). Es el perfil A del Plan de Trabajo (red, mapa y respaldo), pero lo necesitan los tres: el bacheo cuelga de la fila del tramo. Los ids de escenario (E1 a E7) y de contexto (C1 a C5) son los del marco de referencia ([escenarios](#mr-escenarios)<!-- etapa 6 --> y [contextos](#mr-contextos)<!-- etapa 6 -->).

**Qué deja.** Traducir el diccionario v1 a tablas, claves, relaciones y restricciones; escribir el repositorio del tramo y la consulta de sólo lectura de las rutas de una zona; y demostrar, con la huella del ensamblado, que Domain no se recompila al sumar EF Core. Se comprueba con el punto 3 de la definición de terminado del Plan de Trabajo de la PPS, «expuesta en la API y, si escribe, integración contra PostGIS antes de construir la pantalla»<!-- etapa 6: PA:L239 -->, en la parte que toca a la base, con el «rechazo de datos inválidos según el diccionario»<!-- etapa 6: PA:L206 -->, y con dos preguntas de identificación: repositorio frente a unidad de trabajo, y consulta sin seguimiento frente a consulta con seguimiento (el [temario de las guías](#mr-fuentes)<!-- etapa 6 -->)<!-- etapa 6: ART §5.1.3, ficha de U-N2.1 -->.

**Qué hay que saber antes.**
- [U-N1.3](#u-n1-3)<!-- etapa 6 --> (guía 1, el contenedor de dependencias y `Program.cs`): quién arma los objetos.
- [U-N1.4](#u-n1-4)<!-- etapa 6 --> (guía 1, el dominio): `Tramo`, `CodigoDeTramo`, `Superficie` y el puerto `ITramoRepository`; en especial [T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->, qué regla vive en la base.
- [U-N1.5](#u-n1-5)<!-- etapa 6 --> (guía 1, el caso de uso del alta, `AltaDeTramoHandler`).
- El diccionario de datos v1 y el conjunto de datos de ejemplo: se dan hechos en `Caso-De-Estudio.md` (§4 y §3.1). Esta unidad enseña a leer el diccionario y a traducirlo a esquema; escribir uno desde cero no lo enseña ningún tema (`Caso-De-Estudio.md` §7).
- Qué es una tabla, una fila y una columna de una base relacional: se da por sabido; ninguna unidad del temario lo enseña (deuda anotada para el temario).

**Ejemplo base: EJ-N2.7, zona, ruta y tramo desde el diccionario.** Atraviesa las cinco secciones; cada una lo nombra por id y usa una parte.
- **Estado:** AC, construido y con salida capturada en las dos partes.
- **Qué demuestra:** las tres entidades del diccionario modeladas en Domain y configuradas con EF Core en Infrastructure sin que Domain se entere; el repositorio que prepara, la unidad de trabajo que confirma y la consulta de sólo lectura; y, en la segunda parte, el esquema que resulta en PostgreSQL y lo que la base rechaza sola.
- **Precondiciones:** el SDK de `global.json` (10.0.403) o la imagen `mcr.microsoft.com/dotnet/sdk:10.0.403`; los paquetes de `Directory.Packages.props` de la raíz del repo (EF Core 10.0.12). Para la segunda parte, una base `postgis/postgis:18-3.7` y la herramienta `dotnet-ef` 10.0.12; cómo se instala el proveedor es de [T-N2.2.1](#t-n2-2-1) y cómo se genera y aplica la migración, de [T-N2.3.1](#t-n2-3-1).
- **Resultado esperado:** primera parte, sin base, 54 pruebas en verde (33 en Domain, 8 en Application, 11 en Infrastructure y 2 en WebAPI) y una falla provocada que no compila; segunda parte, con la base levantada, 67 en verde (36, 8, 21 y 2), de las cuales 7 van contra PostgreSQL.
- **Es una copia que crece:** la carpeta es la de EJ-N1.13 (el alta del tramo, [U-N1.5](#u-n1-5)<!-- etapa 6 -->) más el modelo y los adaptadores; la siguen EJ-N2.14 ([U-N2.7](#u-n2-7)) y EJ-N3.3 (guía 1, N3).
- **Dónde:** `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/` del repo de guías; salida en su `SALIDA.md`, primera parte (pasos 1 a 7, sin base) segunda parte (pasos 8 a 19, con PostgreSQL) y tercera parte (pasos 20 a 22, las sondas), revisión `aa7a889`, capturada el 2026-12-09 con el SDK 10.0.403.

```mermaid
flowchart LR
  D[Domain<br/>Zona, Ruta, Tramo<br/>ITramoRepository]
  A[Application<br/>AltaDeTramoHandler<br/>IConsultaDeRutas, IUnidadDeTrabajo] --> D
  I[Infrastructure<br/>TramosDbContext y configuraciones<br/>TramoRepository, ConsultaDeRutas, UnidadDeTrabajo] --> A
  I -.->|EF Core 10.0.12| B[(base)]
```

Las flechas son referencias de proyecto ([T-N1.1.2](#t-n1-1-2)<!-- etapa 6 -->): Infrastructure conoce a Application y a Domain; ninguno de los dos conoce a EF Core.

**Temas.** Primera parte: [T-N2.1.4 Del diccionario al esquema](#t-n2-1-4) · [T-N2.1.1 Mapeo desde afuera](#t-n2-1-1) · [T-N2.1.2 Repositorio como adaptador](#t-n2-1-2). Se lee la apertura de [U-N2.7](#u-n2-7) ([T-N2.7.1](#t-n2-7-1) y [T-N2.7.2](#t-n2-7-2)). Continuación: [T-N2.1.3 Confirmación y unidad de trabajo](#t-n2-1-3) · [T-N2.1.5 Consulta de sólo lectura](#t-n2-1-5).

<a id="t-n2-1-4"></a>
### T-N2.1.4 Del diccionario al esquema

Marca PPS: esencial (código único y tramo incompleto, complementarios) · Escenarios: E1, E2 · Ejemplos: EJ-N2.7 (AC, ejemplo base: el modelo, primera parte; el esquema en PostgreSQL, segunda parte, paso 12)

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer una fila del diccionario de datos y decidir qué tabla, qué clave, qué relación y qué restricción sale de ella, y a distinguir lo que la base rechaza sola de lo que rechaza el código.

**Qué se necesita.** El diccionario v1 (`Caso-De-Estudio.md` §4), las entidades de [U-N1.4](#u-n1-4)<!-- etapa 6 --> y la idea de tabla y fila.

El diccionario dice, para cada dato, su tipo, su largo, si es obligatorio y su regla. La base no lee ese documento: lee un esquema, un conjunto de tablas con columnas, claves y restricciones. Esta sección hace la traducción para zona, ruta y tramo, y muestra dónde queda cada regla. La traducción se escribe en C#, con la configuración de EF Core, y la base la recibe como SQL. Lo que la base comprueba sola es importante porque hay una vía que no pasa por la aplicación: QGIS escribe directo en la base (E3).

#### 2. Definición

Un ORM (*object-relational mapper*) es la biblioteca que traduce entre objetos de C# y filas de una base relacional; EF Core es el ORM de .NET que usan los ejemplos de esta guía, en la versión 10.0.12 (`Directory.Packages.props` de la raíz del repo de guías). SQL es el lenguaje con que se le habla a la base.

**¿Qué hay que decirle a la base para que guarde zonas, rutas y tramos y sepa cuál pertenece a cuál?**

**Respuesta: un esquema relacional: una tabla por entidad del diccionario, con su clave primaria, sus claves foráneas hacia la tabla de la que cuelga y las columnas con su tipo y su largo.**

Resuelve que cada fila se pueda identificar y que no quede una ruta sin zona. La **clave primaria** es la columna que identifica una fila: no se repite y no falta. La **clave foránea** es una columna que guarda la clave primaria de otra tabla; la base no acepta un valor que no exista allí. El Plan de Trabajo de la PPS pide un modelo con «Tramo al centro (ruta → zona; elementos cuelgan del tramo)» y «relaciones declaradas»<!-- etapa 6: PA:L260 -->. **Qué no es:** escribir el diccionario. El diccionario está dado y es el dato de entrada; el esquema es su traducción (`Caso-De-Estudio.md` §7). Tampoco es la entidad de Domain: `Tramo` dice qué es verdad de un tramo; el esquema, cómo se guarda (el temario de las guías)<!-- etapa 6: ART T-N1.4.1, «no es la fila de la tabla» -->.

**¿Qué valor inválido rechaza la base aunque nadie pase por la aplicación?**

**Respuesta: el que viola lo que la tabla declara: una clave repetida, una foránea que no existe, un `NOT NULL` vacío, un índice único, una restricción `CHECK`, o el tipo y el largo de la columna (`character varying(10)`, `integer`).**

Resuelve el «rechazo de datos inválidos según el diccionario» que pide el Plan de Trabajo de la PPS<!-- etapa 6: PA:L206 --> para la vía que no pasa por `Tramo.Crear`. Un **índice único** impide dos filas con el mismo valor en una columna: «Attempting to insert more than one entity with the same values for the index's column set will cause an exception to be thrown» ([Microsoft Learn, *Indexes*](https://learn.microsoft.com/en-us/ef/core/modeling/indexes)). Una **restricción `CHECK`** es una condición que toda fila tiene que cumplir: «any attempt to insert or modify data that violates the constraint will fail» (la misma página). **Qué no es:** la regla del dominio. En la v1 la base no comprueba el formato del código del tramo, que la ruta del tramo sean los seis primeros caracteres de su código ni las progresivas: esas viven sólo en el código (`Caso-De-Estudio.md` §8). Cuál regla va a la base, y por qué el código no es un invariante del tramo, se decide en [T-N1.4.3](#t-n1-4-3)<!-- etapa 6 -->.

**Del diccionario a la tabla.** Cada fila del diccionario da una columna; cada «Regla» y cada «Dónde se valida» dicen si la base tiene algo que hacer. La última columna copia, del diccionario, dónde más se valida cada dato:

| Diccionario (`Caso-De-Estudio.md` §4) | En el esquema | Cómo se declara en EF Core | Dónde más se valida (§4) |
| --- | --- | --- | --- |
| Zona · Número: entero, lo da el organismo | Clave primaria `Id` (`integer`), sin valor generado | `HasKey(z => z.Id)`; `ValueGeneratedNever()` | Dominio (mayor que cero) |
| Zona · Nombre: hasta 60, único | `character varying(60) NOT NULL`, índice único | `HasMaxLength(60)`; `HasIndex(z => z.Nombre).IsUnique()` | Dominio (obligatorio y largo) |
| Ruta · Código: exactamente 6, identifica | Clave primaria `Codigo`, `character varying(6)` | `HasKey(r => r.Codigo)`; `HasMaxLength(6)` | Dominio (formato) |
| Ruta · Zona: debe existir; una zona con rutas no se borra | Clave foránea `ZonaId` (`integer`) con `ON DELETE RESTRICT` | `HasOne<Zona>().WithMany().HasForeignKey(r => r.ZonaId)…OnDelete(DeleteBehavior.Restrict)` | Dominio (mayor que cero) |
| Tramo · Identificador: GUID que asigna el sistema | Clave primaria `Id` de tipo `uuid` | `HasKey(t => t.Id)`; `ValueGeneratedNever()` | Dominio (lo genera `Tramo.Crear`) |
| Tramo · Código: 10, no se repite, puede faltar | `character varying(10)`, admite nulo, índice único | `HasMaxLength(10)`, `IsRequired(false)`; `HasIndex(t => t.Codigo).IsUnique()` | Dominio (formato); caso de uso (obligatorio en el alta y no repetido) |
| Tramo · Ruta del tramo: sale del código, debe existir | Clave foránea `RutaCodigo` (`character varying(6)`), que la clase no tiene | Propiedad en la sombra (abajo) | Caso de uso (la ruta existe, HC-2) |
| Tramo · Superficie: valor del catálogo | `integer NOT NULL` con `CHECK` de los códigos 1 y 2 | `IsRequired()`; `HasCheckConstraint("CK_Tramos_Superficie", …)` | Contrato de la API; dominio |
| Tramo · Progresivas: decimal 9,3 | `numeric(9,3) NOT NULL` | `HasPrecision(9, 3)` | Contrato (obligatorias); dominio (no negativa, destino mayor que origen, rango y tres decimales). Qué hace la base con cuatro decimales o siete cifras enteras: SIN VERIFICAR (§8) |
| Tramo · Longitud: se calcula | Ninguna columna | No se configura: `LongitudKm` es una propiedad calculada de la clase | Dominio |

Una **propiedad en la sombra** (*shadow property*) existe en el modelo de EF Core y en la tabla, pero no en la clase: `Tramo` no tiene una propiedad `RutaCodigo`, y la columna la llena el repositorio desde el código del tramo ([T-N2.1.2](#t-n2-1-2)). Así la entidad no carga un dato que ya está dentro de su código.

```mermaid
erDiagram
  Zonas ||--o{ Rutas : "ZonaId (RESTRICT)"
  Rutas |o--o{ Tramos : "RutaCodigo, puede faltar (RESTRICT)"
  Zonas {
    integer Id PK
    varchar60 Nombre "único"
  }
  Rutas {
    varchar6 Codigo PK
    varchar100 Nombre
    integer ZonaId FK
  }
  Tramos {
    uuid Id PK
    varchar10 Codigo "único, puede faltar"
    integer Superficie "CHECK 1 o 2"
    numeric93 ProgresivaOrigenKm
    numeric93 ProgresivaDestinoKm
    varchar6 RutaCodigo FK
  }
```

El artefacto que deja esta sección es el esquema que muestra el diagrama. La pregunta siguiente es quién lo escribe y dónde, si la clase `Tramo` no puede saber nada de tablas ([T-N2.1.1](#t-n2-1-1)).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La tabla `Tramos` con su clave, su foránea a la ruta y la restricción de la superficie: la fila que deja el alta | C4: la superficie es la única columna con restricción de catálogo; C3: en I0 el esquema se dibuja sin código, en I2 se construye ([incrementos](#mr-incrementos))<!-- etapa 6: ART §7 --> |
| E2 | El bacheo cuelga de la fila del tramo con una foránea más (EJ-N2.14, [U-N2.7](#u-n2-7)) | El catálogo del estado del bacheo no tiene restricción en la base en la v1 (`Caso-De-Estudio.md` §4.4) |
| E3 | Lo que llega desde QGIS sólo pasa por lo que la tabla declara: foráneas, índice único, `CHECK` | C5: un tramo sin código (incompleto) entra, porque la columna admite nulo y la foránea es optativa |
| E4 | El esquema viaja como migración, no a mano: se genera desde esta configuración ([T-N2.3.1](#t-n2-3-1)) | — |
| E7 | El diagrama de entidades sale del diccionario antes de escribir código (criterio de esta guía) | C1: con B y con C, el mismo diccionario y el mismo esquema |
| E5, E6 · No aplica | E5 guarda en el teléfono, en otra base ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->); E6 es de la extensión `X` y no agrega tablas a la v1 | — |

En C1, con B, cada tabla y cada restricción se justifican con su fila del diccionario; con C, la tarea pide el esquema como evidencia, y el practicante lo lee antes de aprobarlo (el temario de las guías)<!-- etapa 6: ART §5.1.3, «Metodología» -->.

#### 4. Ejemplos concretos

**EJ-N2.7 (ejemplo base).** Esta sección usa el modelo de la primera parte y el SQL que la segunda parte genera desde él. Las zonas, rutas y tramos son los del conjunto de ejemplo del caso, ILUSTRATIVOS.

Lo nuevo en Domain son la zona y la ruta, con sus reglas en `Crear`, en el mismo proyecto que el tramo:

```csharp
// src/EJ-N2.7.Tramos.Domain/Zona.cs
namespace Tramos.Domain;

/// <summary>
/// Una zona de la provincia, que agrupa rutas. Del diccionario de datos v1 del caso de estudio:
/// el número lo da el organismo (mayor que cero) y el nombre es obligatorio, de hasta 60 caracteres.
/// </summary>
public class Zona
{
    public const int LargoMaximoDelNombre = 60;

    public int Id { get; private set; }

    public string Nombre { get; private set; } = "";

    // Constructor privado: una zona se crea con Crear, que comprueba el nombre.
    private Zona() { }

    public static Zona Crear(int id, string? nombre)
    {
        if (id <= 0)
            throw new DomainException("El número de zona tiene que ser positivo.");
        if (string.IsNullOrWhiteSpace(nombre))
            throw new DomainException("El nombre de la zona es obligatorio.");
        if (nombre.Trim().Length > LargoMaximoDelNombre)
            throw new DomainException($"El nombre de la zona no puede pasar de {LargoMaximoDelNombre} caracteres.");

        return new Zona { Id = id, Nombre = nombre.Trim() };
    }
}
```

```csharp
// src/EJ-N2.7.Tramos.Domain/Ruta.cs
namespace Tramos.Domain;

/// <summary>
/// Una ruta de la red: la identifica su código, el mismo que forma los seis primeros caracteres
/// del código de cada uno de sus tramos (RN9999 en RN99990020; ver CodigoDeTramo).
/// Pertenece a una zona. Del diccionario de datos v1 del caso de estudio.
/// </summary>
public class Ruta
{
    public const int LargoDelCodigo = 6;
    public const int LargoMaximoDelNombre = 100;
    private static readonly string[] Prefijos = ["RN", "RH", "RI"];

    public string Codigo { get; private set; } = "";

    public string Nombre { get; private set; } = "";

    /// <summary>La zona a la que pertenece. Es el dato del diccionario «ruta → zona».</summary>
    public int ZonaId { get; private set; }

    private Ruta() { }

    public static Ruta Crear(string? codigo, string? nombre, int zonaId)
    {
        var limpio = codigo?.Trim().ToUpperInvariant() ?? "";
        var formatoValido = limpio.Length == LargoDelCodigo
            && Prefijos.Contains(limpio[..2])
            && limpio[2..].All(char.IsAsciiDigit);
        if (!formatoValido)
            throw new DomainException(
                $"El código de ruta «{codigo}» no tiene el formato esperado: RN, RH o RI y cuatro dígitos (por ejemplo, RN9999).");
        if (string.IsNullOrWhiteSpace(nombre))
            throw new DomainException("El nombre de la ruta es obligatorio.");
        if (nombre.Trim().Length > LargoMaximoDelNombre)
            throw new DomainException($"El nombre de la ruta no puede pasar de {LargoMaximoDelNombre} caracteres.");
        if (zonaId <= 0)
            throw new DomainException("La ruta tiene que pertenecer a una zona.");

        return new Ruta { Codigo = limpio, Nombre = nombre.Trim(), ZonaId = zonaId };
    }

    /// <summary>
    /// Corrige el nombre, con la misma regla del alta. El código no cambia: identifica la ruta.
    /// </summary>
    public void CambiarNombre(string? nombre)
    {
        if (string.IsNullOrWhiteSpace(nombre))
            throw new DomainException("El nombre de la ruta es obligatorio.");
        if (nombre.Trim().Length > LargoMaximoDelNombre)
            throw new DomainException($"El nombre de la ruta no puede pasar de {LargoMaximoDelNombre} caracteres.");

        Nombre = nombre.Trim();
    }
}
```

`CambiarNombre` lo usa la falla provocada de [T-N2.1.5](#t-n2-1-5). `Tramo`, `CodigoDeTramo` y `Superficie` no cambian: son los de [U-N1.4](#u-n1-4)<!-- etapa 6 -->. La configuración de cada entidad, que es la traducción de esta sección, se muestra completa en [T-N2.1.1](#t-n2-1-1), donde se explica por qué vive en Infrastructure.

**Cómo queda el modelo sin base** (primera parte, paso 5). Una prueba aplica las tres configuraciones a un modelo vacío y lo imprime como lo describe EF Core. Sin proveedor de base no hay nombres de tabla ni tipos de columna, pero sí claves, foráneas e índices:

```text
  EntityType: Tramo
    Properties: 
      Id (no field, Guid) Required PK AfterSave:Throw
      Codigo (no field, CodigoDeTramo) Index MaxLength(10)
      ProgresivaDestinoKm (no field, decimal) Required
      ProgresivaOrigenKm (no field, decimal) Required
      RutaCodigo (no field, string) Shadow FK MaxLength(6)
      Superficie (no field, Superficie) Required
    Keys: 
      Id PK
    Foreign keys: 
      Tramo {'RutaCodigo'} -> Ruta {'Codigo'} Restrict
    Indexes: 
      Codigo Unique
```

`Shadow FK` es la propiedad en la sombra; `Codigo` no dice `Required`, porque puede faltar. La precisión 9,3 está configurada, pero esta impresión no la muestra (`SALIDA.md`, «Lo que sirve a quien escribe»).

**El esquema en PostgreSQL** (segunda parte, paso 12). Con el proveedor de PostgreSQL ([T-N2.2.1](#t-n2-2-1)), la misma configuración se vuelve SQL. Así lo imprime `dotnet ef migrations script`, la orden que lee la migración antes de aplicarla ([T-N2.3.1](#t-n2-3-1)):

```sql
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

CREATE INDEX "IX_Tramos_RutaCodigo" ON "Tramos" ("RutaCodigo");
```

Las tablas `Zonas` y `Rutas` y los otros dos índices, `IX_Rutas_ZonaId` y el único `IX_Zonas_Nombre`, salen igual (mismo paso): cuatro índices en total. Dos no los pidió la configuración: `IX_Tramos_RutaCodigo` e `IX_Rutas_ZonaId` son los que EF Core crea sobre cada clave foránea, «By convention, an index is created in each property (or set of properties) that are used as a foreign key» ([*Indexes*](https://learn.microsoft.com/en-us/ef/core/modeling/indexes)); no son únicos. La base rechaza sola, en el paso 17: una fila escrita por SQL, sin pasar por `Tramo.Crear` (como desde QGIS), con superficie 9 da `SqlState 23514`, restricción `CK_Tramos_Superficie`; la misma fila con superficie 2 entra. `23514` es el código de PostgreSQL para una restricción `CHECK` violada.

**Lo que la base no rechaza.** Ninguna corrida de EJ-N2.7 escribió por SQL un código mal formado ni una ruta que no coincide con el código. Según el diccionario, la base no los comprueba: una fila con código `RN99990050` y ruta `RH0001` entra (`Caso-De-Estudio.md` §8, deducido de leer el esquema; no hay corrida que lo muestre).

Dónde: `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`, `SALIDA.md`, pasos 5, 12 y 17, revisión `aa7a889`.

#### 5. Preguntas guía

- ¿De qué tabla cuelga el tramo y de cuál la ruta, y qué impide borrar una zona que tiene rutas?
  - *Pista:* la clave foránea, en [T-N2.1.4, parte 2](#t-n2-1-4) («Del diccionario a la tabla»), y el SQL del paso 12, en la parte 4.
- ¿Qué restricción impide una superficie fuera del catálogo, y qué vía la necesita si la aplicación ya la valida?
  - *Pista:* el segundo concepto de [T-N2.1.4, parte 2](#t-n2-1-4) («¿Qué valor inválido rechaza la base…?») y la fila E3 de la parte 3.
- Te dan una fila nueva del diccionario, «Fecha de alta» del tramo (`Caso-De-Estudio.md` §4.5): ¿qué columna, qué tipo y qué restricción pedís, y quién la llena?
  - *Pista:* la plantilla de la traducción, en [T-N2.1.4, parte 7](#t-n2-1-4), campo por campo; quién llena una columna que la clase no tiene, en la propiedad en la sombra de la parte 2.
- ¿Por qué `RutaCodigo` no es una propiedad de `Tramo`, y qué pieza tiene que llenarla?
  - *Pista:* la propiedad en la sombra, en [T-N2.1.4, parte 2](#t-n2-1-4), y el adaptador escrito a mano de [T-N2.1.2, parte 4](#t-n2-1-2).
- ¿Cuándo no aplica? Cuando el dato no se guarda en una base relacional, o cuando la tabla es de otro sistema y no la decide este proyecto: entonces el diccionario se compara con el esquema existente en lugar de generarlo (el modelo de persistencia aparte de [T-N2.1.1](#t-n2-1-1)).
  - *Pista:* la pregunta «¿Cuándo no aplica?» de [T-N2.1.1, parte 5](#t-n2-1-1), con el modelo de persistencia aparte.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «La base valida todo»: no se sabe qué regla queda sólo en el código | Una tabla que dice, regla por regla, si la comprueba el dominio, el caso de uso o la base (`Caso-De-Estudio.md` §4, columna «Dónde se valida») |
| La ruta del tramo como propiedad de `Tramo`, copiada del código | Una foránea en la sombra que llena el adaptador: un solo dato, en un solo lugar |
| Una columna `Longitud` que alguien tiene que mantener | La longitud calculada en la clase, sin columna |
| El código del tramo `NOT NULL` «porque el alta lo exige» | Admite nulo, porque un tramo incompleto llega desde QGIS ([I7](#mr-incrementos)); el alta lo exige en el caso de uso |

**Antipatrones.** Confiar en la base para lo que no declara; declarar en la base lo que el diccionario no dice; generar una clave para un dato que el organismo ya numera (el número de zona); usar el borrado en cascada donde el diccionario dice «no se puede borrar».

**Puntos clave.**
- Cada entidad del diccionario es una tabla; cada «pertenece a» es una clave foránea.
- La base es la segunda defensa: rechaza sólo lo que su esquema declara.
- Lo que el esquema no declara, por la vía de QGIS entra igual.
- La ruta del tramo es una propiedad en la sombra: está en la tabla, no en la clase.

#### 7. Anexo

Plantilla comentada de la traducción, una fila por dato del diccionario:

| Campo | Pregunta que lo completa |
| --- | --- |
| Tabla | ¿Qué entidad del diccionario es? |
| Columna y tipo | ¿Qué tipo y qué largo o precisión dice el diccionario? |
| Clave | ¿Este dato identifica la fila? ¿Lo genera el sistema o lo da el organismo? |
| Foránea | ¿De qué tabla cuelga? ¿Qué pasa si se borra la fila de la que cuelga? |
| Nulo | ¿Puede faltar en alguna vía (QGIS, tramo incompleto)? |
| Restricción | ¿La base tiene que rechazarlo aunque nadie pase por la aplicación? |
| Dónde más se valida | ¿Dominio, caso de uso o contrato? |

**Lista de verificación.**
- [ ] Cada entidad del diccionario tiene su tabla y su clave primaria.
- [ ] Cada «pertenece a» tiene su foránea y su comportamiento al borrar.
- [ ] Cada catálogo que la base debe proteger tiene su `CHECK`, con los códigos del catálogo.
- [ ] Lo que puede faltar en alguna vía admite nulo.
- [ ] El SQL generado se leyó antes de aplicarlo.

**Fuentes.** `Caso-De-Estudio.md` §3.1, §4, §7 y §8 (repo de guías, `01-Marco-De-Referencia/`); `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, pasos 5, 12 y 17, revisión `aa7a889`; [Microsoft Learn, *Indexes*](https://learn.microsoft.com/en-us/ef/core/modeling/indexes), consultado el 2026-12-09; `Directory.Packages.props` de la raíz del repo de guías (EF Core 10.0.12, nuget.org, 2026-12-08).

<a id="t-n2-1-1"></a>
### T-N2.1.1 Mapeo desde afuera

Marca PPS: esencial (Data Annotations, opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N2.7 (AC, ejemplo base: primera parte, pasos 5 y 6)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir la configuración de EF Core de una entidad en Infrastructure, de modo que la clase del dominio no cambie, y a reconocer el error que aparece cuando el mapeo se escribe dentro de la clase.

**Qué se necesita.** El esquema de [T-N2.1.4](#t-n2-1-4) y la regla de dependencia de [T-N1.2.1](#t-n1-2-1)<!-- etapa 6 -->: Domain no referencia a nadie.

`Tramo` no tiene atributos de base, no hereda de nada de EF Core y su proyecto no tiene paquetes. Sin embargo, EF Core lo guarda. Lo que lo permite es una clase aparte, en Infrastructure, que le describe a EF Core cómo es la tabla de `Tramo`. Esta sección muestra esa clase para las tres entidades, la clase que las reúne (el contexto) y la falla que aparece si se intenta escribir el mapeo en la entidad.

#### 2. Definición

**¿Cómo llega a ser una fila un objeto cuya clase no sabe nada de tablas?**

**Respuesta: con un mapeo declarado afuera: una configuración de EF Core, en Infrastructure, que dice qué tabla, qué columnas, qué clave y qué restricciones corresponden a la clase.**

Resuelve que Domain siga sin depender de la base: «EF Core guarda la Entity; pero el mapeo se declara afuera, y la Entity no se entera» (`ARQ`<!-- etapa 6: ARQ:L1731 -->). `ARQ` es la guía de arquitectura .NET del repositorio público [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (versión 2.5.0, revisión `19fa5b9`), y `LAB/` es la carpeta de su laboratorio, `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`. En EF Core se escribe con la API fluida (*Fluent API*), una cadena de llamadas como `builder.Property(t => t.Codigo).HasMaxLength(10)`, dentro de una clase que implementa `IEntityTypeConfiguration<T>`. **Qué no es:** un modelo de persistencia aparte, una segunda clase `TramoFila` con una propiedad por columna que se copia de y hacia `Tramo`. Ese modelo «casi nunca hace falta» y se justifica cuando una base heredada tiene nombres o estructuras que no conviene arrastrar al dominio (`ARQ`<!-- etapa 6: ARQ:L2238–L2240 -->). Tampoco es el repositorio, que usa el mapeo pero no lo declara ([T-N2.1.2](#t-n2-1-2)).

**¿Qué objeto reúne las configuraciones y sabe qué entidades guarda?**

**Respuesta: el contexto, una clase que hereda de `DbContext` y expone un `DbSet<T>` por entidad.**

Resuelve dónde se juntan las piezas: `TramosDbContext` lista `Zonas`, `Rutas` y `Tramos`, y en `OnModelCreating` aplica las configuraciones de su proyecto. **Qué no es:** la conexión a la base. El contexto no dice con qué base trabaja: lo decide quien lo registra, con las opciones que recibe; sin ellas no arma su modelo (paso 5, abajo). Qué es el contexto, cuánto vive y cómo sigue los cambios es de [T-N2.7.1](#t-n2-7-1) y [T-N2.7.2](#t-n2-7-2).

**¿Cómo se guarda un objeto de valor que en la base es una sola columna de texto?**

**Respuesta: con un conversor de valor, dos funciones que convierten al escribir y al leer.**

`CodigoDeTramo` es un objeto de valor ([U-N1.4](#u-n1-4)<!-- etapa 6 -->); la columna es un texto de 10. «Value converters allow property values to be converted when reading from or writing to the database» ([Microsoft Learn, *Value Conversions*](https://learn.microsoft.com/en-us/ef/core/modeling/value-conversions)). Un nulo no pasa por el conversor: «A `null` value will never be passed to a value converter» (la misma página); por eso un tramo incompleto queda con la columna vacía. **Qué no es:** una validación de entrada. El conversor de este ejemplo llama a `CodigoDeTramo.Crear` al leer, y eso tiene un límite (parte 4).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | `TramoConfiguration` guarda el tramo sin tocar `Tramo` | C4: la superficie se guarda como su código del catálogo (1 o 2) |
| E2 | El bacheo suma su propia configuración en el mismo contexto (EJ-N2.14, [U-N2.7](#u-n2-7)) | — |
| E3 | Las filas que escribe QGIS se leen con el mismo mapeo: el conversor del código las reconstruye | C5: una fila con un código mal formado hace fallar toda lectura que traiga su código (límite de la parte 4, medido en EJ-N2.7, `SALIDA.md`, paso 22) |
| E4 | La migración se calcula desde estas configuraciones ([T-N2.3.1](#t-n2-3-1)) | — |
| E7 | No hay mapeo sin código; en I0 alcanza con el esquema de [T-N2.1.4](#t-n2-1-4) | C3: en I0 sólo el esquema dibujado; la configuración se escribe desde I2 ([incrementos](#mr-incrementos))<!-- etapa 6: ART §7 --> |
| E5, E6 · No aplica | E5 usa otra base local con su propio mapeo ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->); E6 es de la extensión `X` | — |

En C1 no hay diferencia de contenido: con B o con C, el mapeo va en Infrastructure. Con C, la tarea trae como verificación que la huella de Domain no cambie (criterio de esta guía), la que en el laboratorio de origen dice «`Domain.dll` es el mismo archivo, byte por byte, antes y después de cambiar la base de datos» (`ARQ`<!-- etapa 6: ARQ:L1727 -->); se mide en [T-N2.1.2](#t-n2-1-2).

#### 4. Ejemplos concretos

**EJ-N2.7 (ejemplo base), primera parte.** Infrastructure suma el paquete `Microsoft.EntityFrameworkCore` (10.0.12, sin proveedor) y estos cuatro archivos, que se escriben a mano:

```csharp
// src/EJ-N2.7.Tramos.Infrastructure/Persistence/TramosDbContext.cs
using Microsoft.EntityFrameworkCore;
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence;

/// <summary>
/// El contexto de EF Core: las tres entidades del diccionario y dónde se lee su configuración.
/// No dice con qué base trabaja: eso lo decide quien lo registra (las opciones que recibe).
/// </summary>
public class TramosDbContext : DbContext
{
    public TramosDbContext(DbContextOptions<TramosDbContext> options) : base(options) { }

    public DbSet<Zona> Zonas => Set<Zona>();

    public DbSet<Ruta> Rutas => Set<Ruta>();

    public DbSet<Tramo> Tramos => Set<Tramo>();

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        // Lee todas las clases IEntityTypeConfiguration<T> de este proyecto (carpeta Configurations).
        modelBuilder.ApplyConfigurationsFromAssembly(typeof(TramosDbContext).Assembly);
    }
}
```

```csharp
// src/EJ-N2.7.Tramos.Infrastructure/Persistence/Configurations/ZonaConfiguration.cs
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence.Configurations;

/// <summary>Diccionario, fila «Zona»: clave Id; Nombre obligatorio, hasta 60 caracteres y único.</summary>
public class ZonaConfiguration : IEntityTypeConfiguration<Zona>
{
    public void Configure(EntityTypeBuilder<Zona> builder)
    {
        builder.HasKey(z => z.Id);

        // El número de zona lo da el organismo: la base no lo genera.
        builder.Property(z => z.Id).ValueGeneratedNever();

        builder.Property(z => z.Nombre)
            .IsRequired()
            .HasMaxLength(Zona.LargoMaximoDelNombre);

        builder.HasIndex(z => z.Nombre).IsUnique();
    }
}
```

```csharp
// src/EJ-N2.7.Tramos.Infrastructure/Persistence/Configurations/RutaConfiguration.cs
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence.Configurations;

/// <summary>
/// Diccionario, fila «Ruta»: clave Codigo (6 caracteres); Nombre obligatorio, hasta 100;
/// pertenece a una zona (ruta → zona), y una zona con rutas no se borra.
/// </summary>
public class RutaConfiguration : IEntityTypeConfiguration<Ruta>
{
    public void Configure(EntityTypeBuilder<Ruta> builder)
    {
        builder.HasKey(r => r.Codigo);

        builder.Property(r => r.Codigo)
            .HasMaxLength(Ruta.LargoDelCodigo)
            .ValueGeneratedNever();

        builder.Property(r => r.Nombre)
            .IsRequired()
            .HasMaxLength(Ruta.LargoMaximoDelNombre);

        builder.Property(r => r.ZonaId).IsRequired();

        // Uno a muchos sin navegaciones: la ruta guarda el número de su zona.
        builder.HasOne<Zona>()
            .WithMany()
            .HasForeignKey(r => r.ZonaId)
            .IsRequired()
            .OnDelete(DeleteBehavior.Restrict);
    }
}
```

```csharp
// src/EJ-N2.7.Tramos.Infrastructure/Persistence/Configurations/TramoConfiguration.cs
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence.Configurations;

/// <summary>
/// Diccionario, fila «Tramo»: clave Id; Codigo de 10 caracteres, único y que puede faltar (tramo
/// incompleto); Superficie obligatoria; progresivas en km con tres decimales; pertenece a una ruta
/// (tramo → ruta). La clase Tramo no cambia por nada de esto: el mapeo vive aquí, en Infrastructure.
/// </summary>
public class TramoConfiguration : IEntityTypeConfiguration<Tramo>
{
    /// <summary>
    /// La clave foránea hacia la ruta. Tramo no tiene esa propiedad: es una propiedad «en la
    /// sombra» (shadow), que existe en el modelo y no en la clase. Su valor sale del código.
    /// </summary>
    public const string RutaCodigo = "RutaCodigo";

    public void Configure(EntityTypeBuilder<Tramo> builder)
    {
        builder.HasKey(t => t.Id);
        builder.Property(t => t.Id).ValueGeneratedNever(); // lo genera Tramo.Crear

        // CodigoDeTramo es un objeto de valor: se guarda su texto y se reconstruye con Crear,
        // que vuelve a comprobar el formato. Si el valor es nulo (tramo incompleto), queda nulo.
        builder.Property(t => t.Codigo)
            .HasConversion(
                codigo => codigo!.Valor,
                valor => CodigoDeTramo.Crear(valor))
            .HasMaxLength(10)
            .IsRequired(false);

        // Dos tramos no comparten código. El caso de uso ya lo controla (el alta); el índice
        // único es la segunda defensa, la que vale también para lo que llega desde QGIS.
        builder.HasIndex(t => t.Codigo).IsUnique();

        // Obligatoria, y sólo con los valores del catálogo. La restricción vive en la tabla: también la
        // cumple una fila que llega por fuera de la aplicación (QGIS). El texto entre comillas es el
        // nombre de la columna en PostgreSQL.
        builder.Property(t => t.Superficie).IsRequired();
        var superficies = string.Join(", ", Enum.GetValues<Superficie>().Select(s => (int)s));
        builder.ToTable(tabla => tabla.HasCheckConstraint(
            "CK_Tramos_Superficie", $"\"Superficie\" IN ({superficies})"));

        builder.Property(t => t.ProgresivaOrigenKm).HasPrecision(9, 3);
        builder.Property(t => t.ProgresivaDestinoKm).HasPrecision(9, 3);

        // tramo → ruta. Puede faltar mientras el tramo esté incompleto.
        builder.Property<string?>(RutaCodigo).HasMaxLength(Ruta.LargoDelCodigo);
        builder.HasOne<Ruta>()
            .WithMany()
            .HasForeignKey(RutaCodigo)
            .IsRequired(false)
            .OnDelete(DeleteBehavior.Restrict);
    }
}
```

⚠ `builder.ToTable(…HasCheckConstraint…)` pide el paquete relacional, que llega con el proveedor de PostgreSQL ([T-N2.2.1](#t-n2-2-1)); `var superficies = …` es C# con LINQ y compila sin él, pero sin la segunda instrucción sobra. La primera parte del ejemplo se corrió sin ellas (`SALIDA.md`, «Qué se corrió»); si escribís el archivo antes de sumar el proveedor, dejá afuera las dos y conservá `IsRequired()`.

Resultado esperado (paso 5): las 11 pruebas de Infrastructure en verde. El modelo impreso tiene las tres entidades con sus claves, la foránea en la sombra y los dos índices únicos ([T-N2.1.4](#t-n2-1-4)), y el contexto real, sin proveedor, responde «No database provider has been configured for this DbContext». La prueba `Zona_ruta_y_tramo_estan_en_Domain_y_Domain_no_referencia_EF_Core` imprime lo único que referencia Domain: `System.Runtime, System.Memory, System.Linq, System.Collections`.

**La falla provocada: el mapeo dentro de la entidad** (paso 6). Se agrega a `Tramo` el atributo de EF Core que declara el índice único (es la forma con *Data Annotations*, atributos sobre la clase, que la documentación muestra junto a la fluida: `[Index(nameof(Url), IsUnique = true)]`, [*Indexes*](https://learn.microsoft.com/en-us/ef/core/modeling/indexes)):

```csharp
[Microsoft.EntityFrameworkCore.Index(nameof(Codigo), IsUnique = true)]
public class Tramo
```

El build de Domain sale con código 1:

```text
Tramo.cs(7,12): error CS0234: The type or namespace name 'EntityFrameworkCore' does not exist in the namespace 'Microsoft' (are you missing an assembly reference?)
```

Domain no tiene el paquete, y esa es la protección: para que el atributo compile habría que sumarle EF Core a Domain, y la regla de dependencia lo prohíbe. Las *Data Annotations* son opcionales para la PPS y en esta guía no se usan en Domain.

**Un límite del conversor.** El conversor de `Codigo` llama a `CodigoDeTramo.Crear` cada vez que lee una fila. Si alguien escribe por SQL, o desde QGIS, un código que no respeta el formato, esa fila entra (la base no comprueba el formato, [T-N2.1.4](#t-n2-1-4)), y la consulta que la lea falla por la `DomainException` de `Crear`. Se midió con una sonda que escribe por SQL un tramo con el código `RX12` (EJ-N2.7, `SALIDA.md`, paso 22). La base aceptó la fila. Contar los tramos y buscar otro tramo por su código anduvieron. Leer todos los tramos, con seguimiento o sin él, y proyectar sólo el código fallaron. El llamador ve la excepción del dominio tal cual, sin otra de EF Core que la envuelva:

```text
Leer todos los tramos, sin seguimiento: FALLA
  Tramos.Domain.DomainException: El código de tramo «RX12» no tiene el formato esperado: RN, RH o RI, cuatro dígitos de ruta y cuatro de orden (por ejemplo, RN99990020).
```

Una sola fila mal cargada basta para que falle la consulta entera, no sólo ese tramo. Llevar la regla del formato a la base lo decide el capítulo que integra QGIS (`Caso-De-Estudio.md` §8).

Dónde: `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`, `SALIDA.md`, pasos 5 y 6, revisión `aa7a889`.

#### 5. Preguntas guía

- ¿Dónde se escribe el mapeo del tramo, y qué clase lo lee para armar el modelo?
  - *Pista:* los dos primeros conceptos de [T-N2.1.1, parte 2](#t-n2-1-1) y los cuatro archivos de EJ-N2.7 en la parte 4.
- Si mañana la columna `Codigo` se llama `cod_tramo`, ¿qué archivo cambia y cuál no?
  - *Pista:* el primer concepto de [T-N2.1.1, parte 2](#t-n2-1-1) y la configuración del tramo en la parte 4.
- ¿Qué pasaría con la regla de dependencia si `Tramo` llevara un atributo de EF Core, y cómo lo ves en la salida?
  - *Pista:* [T-N2.1.1, parte 4](#t-n2-1-1), «La falla provocada: el mapeo dentro de la entidad» (paso 6).
- Una consulta de tramos falla por el formato del código (el límite de la parte 4): ¿por dónde pudo entrar esa fila, y por qué la base la aceptó?
  - *Pista:* [T-N2.1.1, parte 4](#t-n2-1-1), «Un límite del conversor», y «Lo que la base no rechaza», al final de [T-N2.1.4, parte 4](#t-n2-1-4).
- ¿Cuándo no aplica? Cuando la base es de otro sistema, con nombres y estructuras que no conviene llevar al dominio: ahí un modelo de persistencia aparte se justifica (`ARQ`<!-- etapa 6: ARQ:L2238–L2240 -->).
  - *Pista:* las «Fuentes» de [T-N2.1.1, parte 7](#t-n2-1-1), donde está `ARQ`.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| `[Key]`, `[MaxLength]` o `[Index]` en las clases de Domain | Una `IEntityTypeConfiguration<T>` por entidad, en Infrastructure |
| Una clase `TramoFila` copiada a mano de `Tramo`, sin una base heredada que la pida | La entidad mapeada directo desde afuera |
| El contexto con la cadena de conexión escrita adentro | El contexto recibe sus opciones; quien lo registra elige la base |
| Los largos escritos dos veces, un número en el dominio y otro en la configuración, sin relación | La configuración usa las constantes del dominio (`Zona.LargoMaximoDelNombre`, `Ruta.LargoDelCodigo`) |

El ejemplo base cumple esta fila a medias, y conviene verlo. `ZonaConfiguration` y `RutaConfiguration` usan las constantes; `TramoConfiguration` escribe `HasMaxLength(10)` porque `CodigoDeTramo` no expone su largo (lo compara con `10` adentro de `Crear`), y escribe `HasPrecision(9, 3)` aunque `Tramo` ya tiene `DecimalesDeLaProgresiva`. Es la mejora pendiente del ejemplo: una constante pública en `CodigoDeTramo` y la precisión tomada de `Tramo`. El código de la guía no se cambia aquí, porque lo siguen los ejemplos que crecen sobre él.

**Antipatrones.** Sumarle EF Core a Domain «para poder poner un atributo»; poner reglas de negocio en un conversor; dar por hecho que lo que el conversor reconstruye ya pasó por la aplicación.

**Puntos clave.**
- El mapeo vive en Infrastructure; la entidad no se entera.
- El contexto junta las configuraciones; no es la conexión.
- Un objeto de valor de una sola columna se guarda con un conversor.
- Un conversor que valida al leer convierte una fila mal cargada en una consulta que falla: la excepción del dominio llega al llamador tal cual (medido en EJ-N2.7, paso 22).

#### 7. Anexo

Plantilla comentada de una configuración:

```csharp
public class <Entidad>Configuration : IEntityTypeConfiguration<<Entidad>>
{
    public void Configure(EntityTypeBuilder<<Entidad>> builder)
    {
        // ¿Qué la identifica? ¿Lo genera el sistema, el dominio o el organismo?
        builder.HasKey(e => e.<Clave>);
        // ¿Qué largo, precisión y obligatoriedad dice el diccionario?
        builder.Property(e => e.<Dato>).HasMaxLength(<n>).IsRequired();
        // ¿Hay un objeto de valor? ¿Cómo se escribe y cómo se reconstruye?
        // ¿De qué cuelga? ¿Qué pasa al borrar lo de arriba?
        builder.HasOne<<Padre>>().WithMany().HasForeignKey(<fk>).OnDelete(DeleteBehavior.Restrict);
        // ¿Qué no se puede repetir?
        builder.HasIndex(e => e.<Dato>).IsUnique();
    }
}
```

**Lista de verificación.**
- [ ] Domain sigue sin paquetes (`dotnet list … package`).
- [ ] Cada entidad tiene su configuración y el contexto las aplica todas.
- [ ] Las constantes de largo salen del dominio.
- [ ] El build de Domain con un atributo de EF Core falla con `CS0234`.

**Fuentes.** `ARQ`<!-- etapa 6: ARQ:L1731; ARQ:L2238–L2240 -->, en [hdcm-dev/Lab-Documentos](https://github.com/hdcm-dev/Lab-Documentos), `Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md` (versión 2.5.0, revisión `19fa5b9`, consultado el 2026-12-09); `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, pasos 5 y 6, revisión `aa7a889`; [Microsoft Learn, *Value Conversions*](https://learn.microsoft.com/en-us/ef/core/modeling/value-conversions), consultado el 2026-12-09; [*Indexes*](https://learn.microsoft.com/en-us/ef/core/modeling/indexes); `Caso-De-Estudio.md` §8.

<a id="t-n2-1-2"></a>
### T-N2.1.2 Repositorio como adaptador

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N2.1 (E) · EJ-N2.7 (AC, ejemplo base: primera parte, pasos 1 a 3)

#### 1. Resumen ejecutivo

**Qué se aprende.** A escribir el adaptador del puerto `ITramoRepository` sobre EF Core y a demostrar, con la huella del ensamblado, que Domain no se volvió a compilar.

**Qué se necesita.** El puerto `ITramoRepository` ([T-N1.5.2](#t-n1-5-2)<!-- etapa 6 -->), el repositorio falso de las pruebas del alta ([T-N1.5.3](#t-n1-5-3)<!-- etapa 6 -->) y el contexto de [T-N2.1.1](#t-n2-1-1).

El alta del tramo ya funcionaba con un repositorio falso, que guardaba en una lista. Ahora hay que guardar en una base, y la pregunta es qué se toca. La respuesta de la arquitectura es: una clase nueva en Infrastructure y su registro; ni el dominio ni el caso de uso. Esta sección escribe esa clase y lo comprueba con un número que cambia si un archivo cambia en un solo byte.

#### 2. Definición

**¿Qué pieza cambio si el tramo pasa a guardarse en otro lado, y cuál no toco?**

**Respuesta: cambia el adaptador del repositorio, una clase de Infrastructure que implementa el puerto del dominio; Domain y Application no se tocan.**

Resuelve cambiar el almacenamiento «sin tocar Domain»: «Se reemplaza la implementación del Repository en Infrastructure y el registro en `Program.cs`; Domain no se recompila» (`ARQ`<!-- etapa 6: ARQ:L1715 -->). Un **adaptador** es la clase que cumple el contrato de un puerto con una tecnología concreta: `TramoRepository` cumple `ITramoRepository` con EF Core. **Qué no es:** quien decide reglas. El repositorio «habla de objetos del negocio como si estuvieran en una colección en memoria —se le agregan y se le piden Entities— y no decide ninguna regla» (`ARQ`<!-- etapa 6: ARQ:L1178 -->). Que el código no se repita es una regla del alta: el repositorio sólo contesta si existe. Tampoco es la entidad, que no cambia.

**¿Cómo sé, sin leer el código, que un proyecto no se volvió a compilar?**

**Respuesta: comparando la huella SHA-256 de su ensamblado antes y después, y buscando `Skipping target "CoreCompile"` en el build detallado.**

La huella SHA-256 es un número calculado a partir del contenido de un archivo: si coincide, el archivo es el mismo byte por byte (`ARQ` §5.3). `CoreCompile` es el paso de MSBuild que compila; «Skipping» dice que no hizo falta. **Qué no es:** una prueba que valga entre computadoras o entre versiones. La huella «depende del directorio de compilación y del parche exacto del compilador» (`ARQ` §5.3): sirve para comparar dentro de una misma copia del repo, con el mismo commit, no para comparar con la de esta guía.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo pasa del repositorio falso al de EF Core sin cambiar el caso de uso | — |
| E2 | El bacheo suma su repositorio con la misma forma | — |
| E3 | No aplica al repositorio: QGIS no pasa por la aplicación, escribe en la base | — |
| E4 | El mismo repositorio contra la base del contenedor; sólo cambia la configuración | — |
| E7 | La decisión de tener repositorio (o no) se registra como ADR ([U-N1.7](#u-n1-7)<!-- etapa 6 -->) | — |
| E5, E6 · No aplica | E5 guarda en el teléfono con su propio acceso a datos ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->); E6 es de la extensión `X` | — |

En C1, con B, el repositorio sale del diccionario y del puerto; con C, la tarea trae como verificación que la huella de Domain no cambie (criterio de esta guía; en el laboratorio, «`Domain.dll` es el mismo archivo, byte por byte, antes y después de cambiar la base de datos», `ARQ`<!-- etapa 6: ARQ:L1727 -->). **Equivalencia con Spring.** Quien viene de Spring Data JPA (4.2.0) reconoce el puerto: allí «The central interface in the Spring Data repository abstraction is `Repository`. It takes the domain class to manage as well as the identifier type of the domain class as type arguments» ([Spring Data JPA, *Core concepts*](https://docs.spring.io/spring-data/jpa/reference/repositories/core-concepts.html)). Aquí el puerto lo escribe el dominio, sin heredar de una interfaz de la biblioteca, y el adaptador se escribe a mano en Infrastructure.

#### 4. Ejemplos concretos

**EJ-N2.1 (E).** Demuestra que cambiar el almacenamiento de memoria a SQLite no recompila Domain. Precondiciones: el laboratorio de la guía de arquitectura .NET de Lab-Documentos (público), con su repositorio en memoria. Resultado registrado: `Skipping target "CoreCompile"` para `MyProject.Domain` y dos huellas iguales, `7ce966b2…150987a` antes y después de sumar EF Core con SQLite (`LAB/capturas/L16-compilar-con-efcore.txt`); el mismo `POST` y `GET` responden `201` y `200` con el mismo contrato (`L17-mismo-contrato.txt`). Dónde: `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/` de Lab-Documentos, revisión `203ebd7`, SDK 10.0.400 (imagen `mcr.microsoft.com/dotnet/sdk:10.0`), 2026-09-18; el texto, en `ARQ` §5.3. No se vuelve a correr.

**EJ-N2.7 (ejemplo base).** El mismo experimento sobre el tramo, con EF Core sin proveedor. El adaptador, escrito a mano:

```csharp
// src/EJ-N2.7.Tramos.Infrastructure/Persistence/Repositories/TramoRepository.cs
using Microsoft.EntityFrameworkCore;
using Tramos.Domain;
using Tramos.Infrastructure.Persistence.Configurations;

namespace Tramos.Infrastructure.Persistence.Repositories;

/// <summary>
/// El adaptador del puerto ITramoRepository (Domain) sobre EF Core. Reemplaza al repositorio
/// falso de las pruebas del alta sin que Domain ni Application cambien. No decide reglas:
/// sólo traduce entre el tramo y lo que se guarda.
/// </summary>
public class TramoRepository : ITramoRepository
{
    private readonly TramosDbContext _context;

    public TramoRepository(TramosDbContext context) => _context = context;

    public Task<Tramo?> GetByIdAsync(Guid id, CancellationToken ct = default) =>
        _context.Tramos.FirstOrDefaultAsync(t => t.Id == id, ct);

    public Task<bool> ExistsByCodigoAsync(CodigoDeTramo codigo, CancellationToken ct = default) =>
        _context.Tramos.AnyAsync(t => t.Codigo == codigo, ct);

    public async Task AddAsync(Tramo tramo, CancellationToken ct = default)
    {
        await _context.Tramos.AddAsync(tramo, ct);

        // La ruta del tramo sale de su código (RN99990020 → RN9999). La entidad no conoce la
        // columna de la clave foránea: la completa el adaptador.
        _context.Entry(tramo).Property(TramoConfiguration.RutaCodigo).CurrentValue = tramo.Codigo?.Ruta;

        // El repositorio prepara y no confirma: confirma el caso de uso, con IUnidadDeTrabajo.
    }
}
```

`AddAsync` no escribe en la base: deja el tramo preparado en el contexto. Quién confirma es la pregunta de [T-N2.1.3](#t-n2-1-3). El puerto `ITramoRepository` y el caso de uso no cambian: son los de [U-N1.4](#u-n1-4)<!-- etapa 6 --> y [U-N1.5](#u-n1-5)<!-- etapa 6 -->.

Resultado (pasos 1 a 3): el build de Domain solo da la huella `8350c99d…b0649e6`; el build de la solución entera, con EF Core en Infrastructure, imprime para Domain `Skipping target "CoreCompile" because all output files are up-to-date with respect to the input files.` y `sha256sum -c` responde `OK`. `dotnet list … package` dice de Domain «No packages were found for this framework», e Infrastructure referencia sólo Application y tiene un único paquete directo, `Microsoft.EntityFrameworkCore` 10.0.12. Las órdenes:

```bash
dotnet build src/EJ-N2.7.Tramos.Domain/EJ-N2.7.Tramos.Domain.csproj
sha256sum src/EJ-N2.7.Tramos.Domain/bin/Debug/net10.0/Tramos.Domain.dll > /tmp/huella-antes
dotnet build EJ-N2.7-Esquema-Desde-Diccionario.slnx -m:1 -v n > /tmp/build.log
grep -n 'CoreCompile:\|Skipping target "CoreCompile"\|Done Building Project.*(default targets)' /tmp/build.log
sha256sum -c /tmp/huella-antes
```

El `grep` busca tres cosas, porque «Skipping» solo no dice qué proyecto se saltó: cada `CoreCompile:` abre el paso de compilar de un proyecto, y la línea `Done Building Project` que sigue lo nombra. En la salida, el único `Skipping` está entre el primer `CoreCompile:` y el `Done Building Project` de `EJ-N2.7.Tramos.Domain.csproj`; los otros nueve proyectos sí compilan. `SALIDA.md` imprime la huella del paso 1; guardarla en un archivo es lo que permite el `sha256sum -c` del paso 2. La huella de tu corrida va a ser otra; lo que tiene que pasar es que las dos de tu copia coincidan.

Dónde: `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`, `SALIDA.md`, pasos 1 a 3, revisión `aa7a889`.

#### 5. Preguntas guía

- ¿Qué regla no puede vivir en el repositorio del tramo, y dónde vive?
  - *Pista:* el «Qué no es» del primer concepto de [T-N2.1.2, parte 2](#t-n2-1-2) y el comentario del adaptador en la parte 4; las reglas del tramo, en [U-N1.4](#u-n1-4)<!-- etapa 6 --> y [U-N1.5](#u-n1-5)<!-- etapa 6 -->.
- Te piden guardar los tramos en otro motor: ¿qué archivos tocás, qué archivos no, y cómo lo demostrás?
  - *Pista:* los dos conceptos de [T-N2.1.2, parte 2](#t-n2-1-2) y, en la parte 4, EJ-N2.1 y las órdenes de la huella de EJ-N2.7.
- ¿Por qué la huella de tu corrida no coincide con la de esta guía, y por qué eso no prueba nada?
  - *Pista:* el «Qué no es» del segundo concepto de [T-N2.1.2, parte 2](#t-n2-1-2) y el párrafo que sigue a las órdenes de la parte 4.
- ¿Quién llena `RutaCodigo`, y qué pasaría si nadie lo hiciera?
  - *Pista:* el adaptador de [T-N2.1.2, parte 4](#t-n2-1-2); qué pasa si falta, en la clave foránea de [T-N2.1.4, parte 2](#t-n2-1-4).
- ¿Cuándo no aplica? Cuando no hay reglas que proteger ni pruebas sin base que escribir: el repositorio «es opcional y se justifica por las pruebas y por aislar el dominio» (`ARQ`<!-- etapa 6: ARQ:L1799 -->); una consulta de sólo lectura puede ir directo al contexto ([T-N2.1.5](#t-n2-1-5)).
  - *Pista:* la consulta que va directo al contexto, en [T-N2.1.5, parte 4](#t-n2-1-5).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| El repositorio lanza «Ya existe un tramo con ese código» | El repositorio contesta `ExistsByCodigoAsync`; el caso de uso decide |
| «Cambié la base y Domain no cambió: lo miré en el editor» | Dos huellas iguales y `Skipping target "CoreCompile"` en la salida |
| El repositorio devuelve `IQueryable<Tramo>` y cada llamador arma su consulta | Métodos con nombre del negocio (`ExistsByCodigoAsync`) |
| El repositorio llama a `SaveChangesAsync` en cada `AddAsync` cuando el alta escribe varias cosas | Prepara; confirma el caso de uso ([T-N2.1.3](#t-n2-1-3)) |

**Antipatrones.** Un repositorio genérico que expone el contexto entero; reglas del dominio dentro del adaptador; comparar huellas entre computadoras.

**Puntos clave.**
- El puerto lo dicta el dominio; el adaptador lo cumple con EF Core.
- Cambiar el almacenamiento toca Infrastructure y el registro, nada más.
- La huella igual y `Skipping target "CoreCompile"` lo demuestran, dentro de la misma copia y el mismo commit.
- El repositorio prepara; no decide ni confirma.

#### 7. Anexo

Plantilla comentada de un adaptador de repositorio:

| Campo | Pregunta que lo completa |
| --- | --- |
| Interfaz que implementa | ¿Qué puerto del dominio cumple? |
| Dependencia | ¿Recibe el contexto por constructor, o lo crea él? (Lo recibe.) |
| Cada método | ¿Lo pide el puerto? ¿Lee, o prepara una escritura? |
| Datos en la sombra | ¿Hay columnas que la entidad no tiene y que el adaptador tiene que llenar? |
| Confirmación | ¿Confirma? Si el caso de uso puede escribir más de una cosa, no |

**Lista de verificación.**
- [ ] El adaptador está en Infrastructure e implementa el puerto del dominio.
- [ ] Ningún método decide una regla.
- [ ] La huella de Domain es la misma antes y después de sumar el adaptador.
- [ ] Las pruebas del alta siguen en verde con el repositorio falso.

**Fuentes.** `ARQ`<!-- etapa 6: ARQ:L1178 -->, `L1715`, `L1717`, `L1727`, `L1799` y §5.3, en [`ARQ`](https://github.com/hdcm-dev/Lab-Documentos) (revisión `19fa5b9`), con las capturas `L16-compilar-con-efcore.txt` y `L17-mismo-contrato.txt` de `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/capturas/` (revisión `203ebd7`); `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, pasos 1 a 3, revisión `aa7a889`; [Spring Data JPA, *Core concepts*](https://docs.spring.io/spring-data/jpa/reference/repositories/core-concepts.html), consultado el 2026-12-09.

<a id="u-n2-1-continuacion"></a>
## U-N2.1 (continuación) Modelo relacional, mapeo, confirmación, repositorio y consulta

Viene de [U-N2.1](#u-n2-1); se lee después de la apertura de [U-N2.7](#u-n2-7) ([T-N2.7.1](#t-n2-7-1), el contexto y su vida, y [T-N2.7.2](#t-n2-7-2), el seguimiento de cambios). Las dos secciones que siguen usan lo que esa apertura enseña: que el contexto anota cada entidad que entrega y su estado (`Added`, `Unchanged`, `Modified`, `Deleted` o `Detached`), y que ese registro decide qué SQL sale.

<a id="t-n2-1-3"></a>
### T-N2.1.3 Confirmación y unidad de trabajo

Marca PPS: esencial (transacciones explícitas, opcional) · Escenarios: E1, E2 · Ejemplos: EJ-N2.2 (E) · EJ-N2.3 (E) · EJ-N2.7 (AC, ejemplo base: el código, primera parte; el SQL del alta, segunda parte, paso 17)

#### 1. Resumen ejecutivo

**Qué se aprende.** A decidir en qué momento lo preparado en memoria pasa a la base, quién lo decide, y a reconocer el síntoma de no confirmar.

**Qué se necesita.** El repositorio de [T-N2.1.2](#t-n2-1-2), que prepara sin confirmar, y los estados de [T-N2.7.2](#t-n2-7-2). La salida con PostgreSQL se lee aquí y se reproduce después de [T-N2.2.1](#t-n2-2-1) y [T-N2.3.1](#t-n2-3-1), que instalan el proveedor y crean la base.

Que el repositorio haya «agregado» el tramo no quiere decir que el tramo esté en la base. Hasta que alguien confirma, lo único que existe es una anotación en el contexto. Esta sección muestra qué pasa cuando nadie confirma (la API dice que creó, y la lista sigue vacía), quién tiene que confirmar en el alta del tramo, y por qué una sola confirmación al final protege a las demás escrituras.

#### 2. Definición

**¿En qué momento lo que cambié en memoria pasa a la base?**

**Respuesta: cuando alguien llama a `SaveChangesAsync`: el contexto traduce a SQL todo lo que tiene anotado y lo manda junto.**

Resuelve el error de creer que `Add` guarda: «`Add` solo marca la Entity para insertar, y nada confirmó el cambio» (`ARQ` §5.5); «la escritura se confirma con `SaveChangesAsync`» (`ARQ`<!-- etapa 6: ARQ:L1799 -->). Por omisión, todo lo de una llamada va en una transacción: «all changes in a single call to `SaveChanges` are applied in a transaction. If any of the changes fail, then the transaction is rolled back and none of the changes are applied to the database» ([Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions)). Una **transacción** es un grupo de operaciones que la base aplica entero o no aplica. **Qué no es:** el repositorio, que prepara pero no confirma; ni el seguimiento de cambios, que anota pero no escribe ([T-N2.7.2](#t-n2-7-2)).

**¿Quién decide confirmar, si un alta puede escribir más de una cosa?**

**Respuesta: el caso de uso, a través de una unidad de trabajo: un puerto que confirma de una vez lo que los repositorios prepararon, cuando todas las reglas pasaron.**

Esta pregunta ya la respondió [T-N1.5.2](#t-n1-5-2)<!-- etapa 6 -->, con una unidad de trabajo falsa: aquí se repasa en una línea y se agrega lo nuevo, el adaptador sobre `SaveChangesAsync` y la transacción. La confirmación sube al caso de uso «cuando un Use Case modifica más de un Aggregate, o más de una instancia, que deben quedar guardados juntos; con una sola escritura, el Repository puede confirmar» (`ARQ`<!-- etapa 6: ARQ:L1530 -->); en el caso de estudio, el alta del tramo confirma en el caso de uso, con `IUnidadDeTrabajo`, y no el controlador de la API, desde EJ-N1.13. **Qué no es:** una transacción explícita. La unidad de trabajo junta los cambios y confirma una vez; la transacción explícita, `BeginTransactionAsync`, sirve para que varias confirmaciones, o una confirmación y una consulta, vayan juntas, y es opcional para la PPS. El contraste con un acceso a datos tradicional que le pasa la transacción a cada método es de [U-N2.9](#u-n2-9).

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | El alta del tramo confirma una vez, después de preguntar por la ruta y por el código | — |
| E2 | El alta del bacheo y el cambio de estado de su tramo se confirman juntos o no se confirman ([T-N1.5.4](#t-n1-5-4)<!-- etapa 6 -->, [U-N2.9](#u-n2-9)) | — |
| E3 | No aplica a la aplicación: QGIS confirma con su propia conexión | — |
| E4 | Sin cambios: la confirmación es la misma con cualquier base | — |
| E7 | Qué escrituras van juntas se decide en la historia, antes del código | C1 |
| E5, E6 · No aplica | E5 guarda localmente y envía después, con su propia transacción local ([T-N13.6.2](#t-n13-6-2)<!-- etapa 6 -->); E6 es de la extensión `X` | — |

En C1 no hay diferencia de contenido. Con B, el practicante anota quién confirma en cada caso de uso; con C, la especificación lo fija como restricción («el caso de uso confirma una vez»).

#### 4. Ejemplos concretos

**EJ-N2.2 (E).** Demuestra el síntoma de no confirmar. Precondiciones: el laboratorio de EJ-N2.1, con el repositorio que confirma en cada `AddAsync`. Se reemplaza `SaveChangesAsync` por `await Task.CompletedTask`. Resultado registrado: el `POST` responde `HTTP/1.1 201 Created` y el `GET` siguiente, `200 OK` con `[]`; con la línea restituida, el producto aparece (`LAB/capturas/L18-sin-savechanges.txt` y `L18-corregido-con-savechanges.txt`). La API dice que creó porque el caso de uso terminó sin errores; la base no se enteró. Dónde: Lab-Documentos, `…/Dot-NET-Arquitectura-Lab/capturas/`, revisión `203ebd7`, SDK 10.0.400, 2026-09-18; el texto, en `ARQ` §5.5.

**EJ-N2.3 (E).** Demuestra la confirmación en el caso de uso cuando el alta escribe varias cosas. Precondiciones: la variante `Pedidos` del laboratorio, con `Application/Common/IUnitOfWork.cs`. Resultado registrado: en cada rechazo (`DomainException`), los contadores no se mueven, «pedidos guardados: 1, confirmaciones: 1»; el escenario válido confirma una sola vez (`Variantes/capturas/V02-registrar-pedido.txt`). Dónde: Lab-Documentos, `…/Dot-NET-Arquitectura-Lab/Variantes/Pedidos/`, revisión `203ebd7`, SDK 10.0.400, 2026-09-19; el texto, en `ARQ` §4.10 y §4.11.

**EJ-N2.7 (ejemplo base).** El puerto, en Application, es el de EJ-N1.13, sin cambios ([T-N1.5.2](#t-n1-5-2)<!-- etapa 6 -->); se repite para leerlo al lado de su adaptador. Lo que se escribe a mano en esta sección es el adaptador, en Infrastructure:

```csharp
// src/EJ-N2.7.Tramos.Application/IUnidadDeTrabajo.cs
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

```csharp
// src/EJ-N2.7.Tramos.Infrastructure/Persistence/UnidadDeTrabajo.cs
using Tramos.Application;

namespace Tramos.Infrastructure.Persistence;

/// <summary>
/// El adaptador del puerto IUnidadDeTrabajo: confirma, en una sola llamada a SaveChangesAsync, todo lo que
/// los repositorios dejaron preparado en el mismo contexto. Quién lo llama, y cuándo, lo decide el caso de uso.
/// </summary>
public class UnidadDeTrabajo : IUnidadDeTrabajo
{
    private readonly TramosDbContext _context;

    public UnidadDeTrabajo(TramosDbContext context) => _context = context;

    public Task<int> ConfirmarAsync(CancellationToken ct = default) => _context.SaveChangesAsync(ct);
}
```

El caso de uso es el de EJ-N1.13 ([U-N1.5](#u-n1-5)<!-- etapa 6 -->), sin cambios; la confirmación es su última línea:

```csharp
// src/EJ-N2.7.Tramos.Application/AltaDeTramo/AltaDeTramoHandler.cs (fragmento)
if (!await _rutas.ExisteAsync(codigo.Ruta, ct))
    throw new DomainException($"La ruta {codigo.Ruta} no existe.");

if (await _repository.ExistsByCodigoAsync(codigo, ct))
    throw new DomainException($"Ya existe un tramo con el código {codigo}.");

var tramo = Tramo.Crear(codigo, command.Superficie, command.ProgresivaOrigenKm, command.ProgresivaDestinoKm);
await _repository.AddAsync(tramo, ct);

// Todas las reglas pasaron: el caso de uso confirma el alta, una sola vez.
await _unidadDeTrabajo.ConfirmarAsync(ct);
return tramo.Id;
```

Para que el repositorio y la unidad de trabajo compartan lo preparado, los dos reciben el mismo contexto: se registran con el mismo ciclo de vida, uno por pedido ([T-N2.7.1](#t-n2-7-1); el registro, `AddInfrastructure`, es de [T-N2.2.1](#t-n2-2-1)).

Resultado sin base (primera parte, paso 4): las 8 pruebas de Application en verde, con una unidad de trabajo falsa que cuenta confirmaciones; entre ellas, `El_alta_valida_guarda_el_tramo_confirma_una_vez_y_devuelve_su_id` y una por cada rechazo, que termina en «no guarda nada».

Resultado con PostgreSQL (segunda parte, paso 17, prueba `El_alta_con_el_caso_de_uso_pregunta_por_la_ruta_y_por_el_codigo_y_confirma_un_INSERT`): el caso de uso manda dos consultas y, al confirmar, un solo `INSERT`:

```text
SQL> SELECT EXISTS (
         SELECT 1
         FROM "Rutas" AS r
         WHERE r."Codigo" = @codigoDeRuta)
     @codigoDeRuta = 'RN9999'
SQL> SELECT EXISTS (
         SELECT 1
         FROM "Tramos" AS t
         WHERE t."Codigo" = @codigo)
     @codigo = 'RN99990030'
SQL> INSERT INTO "Tramos" ("Id", "Codigo", "ProgresivaDestinoKm", "ProgresivaOrigenKm", "RutaCodigo", "Superficie")
     VALUES (@p0, @p1, @p2, @p3, @p4, @p5);
     …
     @p4 = 'RN9999'
     @p5 = 2
Tramo RN99990030, estado después del alta: Unchanged; RutaCodigo = RN9999
```

`RutaCodigo` lo completó el adaptador; después de confirmar, el tramo queda `Unchanged`, porque la base ya tiene lo mismo que la memoria. Con la ruta `RN1234`, que no existe, sale sólo la primera consulta y `DomainException: La ruta RN1234 no existe.`, sin `INSERT` (mismo paso). Cómo responde la API a esa excepción (422) es de la guía 1, N3 (`Caso-De-Estudio.md`, HC-2).

**Transacción explícita (opcional).** Cuando dos confirmaciones tienen que quedar juntas, la documentación oficial muestra `await using var transaction = await context.Database.BeginTransactionAsync();` con `await transaction.CommitAsync();` al final, y advierte: «For most applications, this default behavior is sufficient. You should only manually control transactions if your application requirements deem it necessary» ([*Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions)). Ningún ejemplo de esta guía la corre: el alta del tramo confirma una vez y no la necesita.

Cómo se reproduce el paso 17, cuando ya están el proveedor ([T-N2.2.1](#t-n2-2-1)) y la migración ([T-N2.3.1](#t-n2-3-1)): desde la carpeta del ejemplo, adentro del contenedor del SDK (cómo se abren la base y el SDK está en `SALIDA.md`, «Segunda parte · Qué se corrió»):

```bash
dotnet build EJ-N2.7-Esquema-Desde-Diccionario.slnx
dotnet test tests/EJ-N2.7.Tramos.Infrastructure.Tests/EJ-N2.7.Tramos.Infrastructure.Tests.csproj --no-build --filter "Category=Base" --logger "console;verbosity=detailed"
```

Dónde: EJ-N2.7, `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`, `SALIDA.md`, pasos 4 y 17, revisión `aa7a889`.

#### 5. Preguntas guía

- ¿Qué pasa si nadie confirma, y por qué la API igual responde `201`?
  - *Pista:* EJ-N2.2, en [T-N2.1.3, parte 4](#t-n2-1-3), y el primer concepto de la parte 2.
- ¿Cuándo la confirmación sube del repositorio al caso de uso, y cómo lo sabés mirando la historia?
  - *Pista:* el segundo concepto de [T-N2.1.3, parte 2](#t-n2-1-3) y EJ-N2.3 en la parte 4.
- El alta del bacheo guarda el bacheo y cambia el estado del tramo, y la segunda escritura falla: ¿qué queda en la base si se confirmó una vez al final, y qué si se confirmó en cada repositorio?
  - *Pista:* el segundo concepto de [T-N2.1.3, parte 2](#t-n2-1-3); en la parte 4, EJ-N2.3 y «Transacción explícita (opcional)».
- ¿Por qué el repositorio y la unidad de trabajo tienen que recibir el mismo contexto?
  - *Pista:* el párrafo que sigue a `UnidadDeTrabajo`, en [T-N2.1.3, parte 4](#t-n2-1-3), y el primer concepto de [T-N2.7.1, parte 2](#t-n2-7-1).
- ¿Cuándo no aplica? Cuando el caso de uso hace una sola escritura y nadie más la compone: el repositorio puede confirmar, como en el laboratorio (`ARQ`<!-- etapa 6: ARQ:L1530 -->). Y una lectura no confirma nada ([T-N2.1.5](#t-n2-1-5)).
  - *Pista:* EJ-N2.2, en [T-N2.1.3, parte 4](#t-n2-1-3): el repositorio que confirma en cada `AddAsync`.

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| «El `POST` dio 201, se guardó» | «Dio 201 y el `GET` devolvió `[]`: nadie confirmó» |
| El controlador llama a `SaveChangesAsync` después del caso de uso | El caso de uso confirma con `IUnidadDeTrabajo`, una vez, al final |
| Cada repositorio confirma su parte de un alta de dos escrituras | Los repositorios preparan; una sola confirmación |
| `BeginTransactionAsync` en cada alta «por las dudas» | La transacción por omisión de `SaveChangesAsync`; la explícita, sólo si se necesita |

**Antipatrones.** Confirmar antes de que pasen todas las reglas; confirmar en un lugar que no conoce la regla (el controlador, el repositorio); creer que el estado `Added` es un dato guardado.

**Puntos clave.**
- `Add` marca; `SaveChangesAsync` escribe.
- Una llamada a `SaveChangesAsync` va entera o no va.
- En el caso de estudio confirma el caso de uso, con `IUnidadDeTrabajo`.
- La transacción explícita es opcional; el contraste con el DAO es de [U-N2.9](#u-n2-9).

#### 7. Anexo

Plantilla comentada de la decisión de confirmación, una fila por caso de uso:

| Campo | Pregunta que lo completa |
| --- | --- |
| Caso de uso | ¿Qué quiere hacer el usuario? |
| Escrituras | ¿Qué entidades agrega, cambia o borra? |
| ¿Van juntas? | ¿Qué queda mal en la base si una entra y la otra no? |
| Quién confirma | ¿El caso de uso (varias escrituras) o el repositorio (una sola)? |
| Transacción explícita | ¿Hay más de una confirmación, o una consulta que tenga que ver lo mismo? Si no, no |

**Lista de verificación.**
- [ ] Ningún repositorio que participe de un alta de varias escrituras llama a `SaveChangesAsync`.
- [ ] El caso de uso confirma una sola vez, después de todas sus reglas.
- [ ] Cada rechazo de las pruebas termina sin confirmar.
- [ ] El repositorio y la unidad de trabajo comparten el contexto.

**Fuentes.** `ARQ`<!-- etapa 6: ARQ:L1530 -->, `L1799`, §4.10, §4.11 y §5.5, en [`ARQ`](https://github.com/hdcm-dev/Lab-Documentos) (revisión `19fa5b9`), con las capturas `capturas/L18-sin-savechanges.txt`, `capturas/L18-corregido-con-savechanges.txt` y `Variantes/capturas/V02-registrar-pedido.txt` de `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/` (revisión `203ebd7`); `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, pasos 4 y 17, revisión `aa7a889`; [Microsoft Learn, *Transactions*](https://learn.microsoft.com/en-us/ef/core/saving/transactions), consultado el 2026-12-09; `Caso-De-Estudio.md`, HC-2.

<a id="t-n2-1-5"></a>
### T-N2.1.5 Consulta de sólo lectura

Marca PPS: esencial · Escenarios: E1, E2 · Ejemplos: EJ-N2.7 (AC, ejemplo base: el código, primera parte; la salida, segunda parte, paso 17)

#### 1. Resumen ejecutivo

**Qué se aprende.** A leer datos para mostrarlos sin que el contexto los anote para una escritura, y a reconocer qué pasa si alguien cambia lo que se leyó así.

**Qué se necesita.** El seguimiento de cambios de [T-N2.7.2](#t-n2-7-2) y la confirmación de [T-N2.1.3](#t-n2-1-3). La salida con PostgreSQL se lee aquí y se reproduce después de [T-N2.2.1](#t-n2-2-1) y [T-N2.3.1](#t-n2-3-1), que instalan el proveedor y crean la base.

La primera historia del caso es de consulta: «cuando pido las rutas de la zona 1, entonces veo `RN9999` y `RN9998`, y no veo `RH0001`» (`Caso-De-Estudio.md`, HC-1). Quien consulta no va a cambiar nada, y el Plan de Trabajo de la PPS incluye en el compromiso la «consulta de zonas y rutas iniciales»<!-- etapa 6: PC:L178 -->. Leer con seguimiento haría que el contexto guarde una copia de cada ruta para comparar después. Esta sección escribe la lectura sin seguimiento, la pone al lado de la lectura con seguimiento y muestra la falla: un cambio sobre lo leído así no se guarda, y nadie avisa.

#### 2. Definición

**¿Cómo leo las rutas de una zona sin que nada quede preparado para escribirse?**

**Respuesta: con una consulta sin seguimiento, `AsNoTracking()`: el contexto entrega las entidades y no las anota.**

Resuelve la lectura para mostrar: «No-tracking queries are useful when the results are used in a read-only scenario. They're generally quicker to execute because there's no need to set up the change tracking information» ([Microsoft Learn, *Tracking vs. No-Tracking Queries*](https://learn.microsoft.com/en-us/ef/core/querying/tracking)). **Qué no es:** la consulta con seguimiento, que es la que EF Core hace por omisión: «A tracking query means any changes to entity instances are persisted by `SaveChanges`» (la misma página). Tampoco es el endpoint que publica la consulta, que es de la guía 1, N3.

**¿Qué ve una lectura sin seguimiento de lo que agregué en memoria y todavía no confirmé?**

**Respuesta: nada: lee lo que está en la base.**

La documentación lo dice para los dos tipos de consulta: la sin seguimiento da «results based on what's in the database disregarding any local changes or added entities», y en la con seguimiento «Query results don't contain any entity which is added to the context but not yet saved to the database» (la misma página). **Qué no es:** una caché de lo que el usuario está cargando. EJ-N2.7 no corrió este caso: la cita es de la documentación.

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5) |
| --- | --- | --- |
| E1 | La consulta de rutas de una zona y la de tramos, para quien sólo consulta (nivel 1, definido en [T-N2.2.2](#t-n2-2-2)) | — |
| E2 | Antes de cargar el bacheo, el usuario elige el tramo de una lista leída sin seguimiento | — |
| E3 | Lo que QGIS escribió aparece en la próxima lectura, porque se lee de la base | C5: un tramo incompleto aparece sin código |
| E4 | Sin cambios | — |
| E7 | La historia de consulta (HC-1) se separa de las de alta desde el principio | C1 |
| E5, E6 · No aplica | E5 lee de la base local del teléfono ([T-N13.6.1](#t-n13-6-1)<!-- etapa 6 -->); E6 es de la extensión `X` | — |

En C1 no hay diferencia de contenido: con B o con C, la consulta es de sólo lectura. Con C, el criterio de HC-1 se vuelve una prueba con los datos del conjunto de ejemplo.

#### 4. Ejemplos concretos

**EJ-N2.7 (ejemplo base).** La consulta, escrita a mano en Infrastructure:

```csharp
// src/EJ-N2.7.Tramos.Infrastructure/Persistence/Consultas/ConsultaDeRutas.cs
using Microsoft.EntityFrameworkCore;
using Tramos.Application;
using Tramos.Domain;

namespace Tramos.Infrastructure.Persistence.Consultas;

/// <summary>
/// Consultas de sólo lectura sobre las rutas. Implementa el puerto IConsultaDeRutas que pide el alta
/// (¿existe la ruta?) y da las rutas de una zona. Lo que devuelve es para mostrar, no para cambiar:
/// por eso se lee sin seguimiento.
/// </summary>
public class ConsultaDeRutas : IConsultaDeRutas
{
    private readonly TramosDbContext _context;

    public ConsultaDeRutas(TramosDbContext context) => _context = context;

    /// <summary>¿Existe la ruta con este código? Lo pregunta el alta antes de crear el tramo.</summary>
    public Task<bool> ExisteAsync(string codigoDeRuta, CancellationToken ct = default) =>
        _context.Rutas.AnyAsync(r => r.Codigo == codigoDeRuta, ct);

    /// <summary>Las rutas de una zona, ordenadas por código.</summary>
    public async Task<IReadOnlyList<Ruta>> DeLaZonaAsync(int zonaId, CancellationToken ct = default) =>
        await _context.Rutas
            // AsNoTracking: el contexto entrega las rutas y no se las anota. No guarda una copia de los
            // valores originales ni las deja preparadas para un UPDATE: si después alguien cambia una de
            // estas rutas y llama a SaveChangesAsync, no se escribe nada.
            .AsNoTracking()
            .Where(r => r.ZonaId == zonaId)
            .OrderBy(r => r.Codigo)
            .ToListAsync(ct);
}
```

El puerto `IConsultaDeRutas` de Application declara sólo `ExisteAsync`, que es lo que el alta necesita; `DeLaZonaAsync` es de la clase y la usa, en este paso, sólo la prueba. `AnyAsync` no devuelve entidades, así que no hay nada que seguir.

Resultado (segunda parte, paso 17), con el conjunto de ejemplo sembrado en la base de pruebas:

```text
SQL> SELECT r."Codigo", r."Nombre", r."ZonaId"
Rutas de la zona 1: RN9998 «Ruta del puerto», RN9999 «Ruta de ejemplo»
Estado de cada ruta: Detached, Detached
Entidades que sigue el contexto: 0
¿La misma ruta, leída dos veces, es el mismo objeto? False
Cambié el nombre de RN9998 y SaveChangesAsync devolvió 0, con 0 comandos SQL
En la base, RN9998 sigue «Ruta del puerto»
```

(extracto de la salida de la prueba; la consulta completa termina en `WHERE r."ZonaId" = @zonaId ORDER BY r."Codigo"`). Cumple el criterio de HC-1: aparecen `RN9998` y `RN9999`, y no `RH0001`, que es de la zona 2.

**La falla provocada.** Las tres últimas líneas son la falla: se llamó a `CambiarNombre` sobre una ruta leída sin seguimiento y se confirmó. `SaveChangesAsync` devolvió 0, sin SQL y sin error. Nada avisa: el cambio se pierde en silencio.

**El contraste, en el mismo paso** (prueba `Contraste_leida_con_seguimiento_el_mismo_cambio_sale_en_un_UPDATE`), la misma lectura sin `AsNoTracking`:

| | Sin seguimiento (`AsNoTracking`) | Con seguimiento |
| --- | --- | --- |
| Estado de cada ruta | `Detached` | `Unchanged` |
| Entidades que sigue el contexto | 0 | 2 |
| Cambiar el nombre y confirmar | `SaveChangesAsync` devuelve 0, sin SQL | `Modified`; `UPDATE "Rutas" SET "Nombre" = @p0 WHERE "Codigo" = @p1`; devuelve 1 |

(`SALIDA.md`, «Segunda parte · Lo que sirve a quien escribe»). Por eso la regla de esta guía: lo que se lee para mostrar, sin seguimiento; lo que se lee para cambiar, con seguimiento, desde el repositorio (`TramoRepository.GetByIdAsync` no usa `AsNoTracking`, [T-N2.1.2](#t-n2-1-2)). El laboratorio hace lo mismo: `AsNoTracking()` «sirve a una Query, no a un Command que la modifica» (`ARQ` §5.5), y su captura V02 muestra «filas afectadas: 0» al cambiar un precio leído sin seguimiento (`Variantes/capturas/V02-registrar-pedido.txt`, revisión `203ebd7`).

Las pruebas con base corren contra PostgreSQL, con el proveedor de [T-N2.2.1](#t-n2-2-1) y la migración de [T-N2.3.1](#t-n2-3-1); cómo se levanta la base está en `SALIDA.md`, «Segunda parte · Qué se corrió».

La orden del paso 17, la misma de [T-N2.1.3](#t-n2-1-3), desde la carpeta del ejemplo:

```bash
dotnet build EJ-N2.7-Esquema-Desde-Diccionario.slnx
dotnet test tests/EJ-N2.7.Tramos.Infrastructure.Tests/EJ-N2.7.Tramos.Infrastructure.Tests.csproj --no-build --filter "Category=Base" --logger "console;verbosity=detailed"
```

Dónde: `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/`, `SALIDA.md`, paso 17, revisión `aa7a889`. El filtro de los tramos dados de baja se apoya en esta consulta y se enseña en [T-N2.5.2](#t-n2-5-2).

#### 5. Preguntas guía

- ¿Qué método del repositorio sólo lee, y cuál lee para cambiar? ¿Cuál lleva `AsNoTracking`?
  - *Pista:* la regla de esta guía, al final de [T-N2.1.5, parte 4](#t-n2-1-5), y `TramoRepository` en [T-N2.1.2, parte 4](#t-n2-1-2).
- ¿Qué devuelve la lectura si en la misma unidad agregué un tramo sin confirmar?
  - *Pista:* el segundo concepto de [T-N2.1.5, parte 2](#t-n2-1-5).
- Un usuario dice que corrigió el nombre de una ruta y «no se guardó, y no dio error»: ¿qué buscás primero en el código?
  - *Pista:* [T-N2.1.5, parte 4](#t-n2-1-5), «La falla provocada» y «El contraste».
- ¿Por qué dos lecturas sin seguimiento de la misma ruta dan dos objetos distintos, y cuándo te importa?
  - *Pista:* la línea «¿La misma ruta, leída dos veces, es el mismo objeto?» de la salida de [T-N2.1.5, parte 4](#t-n2-1-5) y la respuesta del primer concepto de la parte 2; cuándo importa, pensalo con la falla provocada de la parte 4.
- ¿Cuándo no aplica? Cuando lo leído se va a cambiar y confirmar en el mismo caso de uso: ahí se lee con seguimiento. Y cuando la consulta no devuelve entidades (un `AnyAsync`, una proyección a un DTO, [T-N2.7.5](#t-n2-7-5)): no hay nada que seguir.
  - *Pista:* la regla de esta guía, al final de [T-N2.1.5, parte 4](#t-n2-1-5), y la proyección de [T-N2.7.5, parte 2](#t-n2-7-5).

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| La pantalla de consulta lee con seguimiento «porque así anda» | La consulta de sólo lectura lleva `AsNoTracking()` |
| Se cambia una ruta leída sin seguimiento y se confía en `SaveChangesAsync` | Para cambiar, se lee con seguimiento desde el repositorio |
| «Se guardó: no dio error» | «`SaveChangesAsync` devolvió 1; con 0, no se escribió nada» |

**Antipatrones.** Mezclar en un mismo método la lectura para mostrar y la lectura para cambiar; ignorar el número que devuelve `SaveChangesAsync`; desactivar el seguimiento para todo el contexto sin saber qué casos de uso cambian datos.

**Puntos clave.**
- Por omisión, EF Core sigue lo que lee.
- `AsNoTracking()` es para mostrar: entrega `Detached` y no prepara escrituras.
- Un cambio sobre lo leído sin seguimiento se pierde sin error: `SaveChangesAsync` devuelve 0.
- La lectura sin seguimiento ve la base, no lo que hay en memoria sin confirmar.

#### 7. Anexo

Plantilla comentada de una consulta de sólo lectura:

```csharp
public async Task<IReadOnlyList<<Entidad>>> <Nombre>Async(<filtro>, CancellationToken ct = default) =>
    await _context.<Conjunto>
        .AsNoTracking()               // ¿Alguien va a cambiar lo que devuelvo? Si no, sin seguimiento.
        .Where(e => <condición>)      // ¿Qué pide la historia (HC-…)?
        .OrderBy(e => <orden>)        // ¿En qué orden lo espera quien consulta?
        .ToListAsync(ct);             // ¿Devuelvo entidades o un DTO (T-N2.7.5)?
```

**Lista de verificación.**
- [ ] Cada consulta para mostrar lleva `AsNoTracking()`.
- [ ] Ninguna lectura para cambiar lleva `AsNoTracking()`.
- [ ] La prueba de la consulta usa el conjunto de ejemplo y comprueba lo que no tiene que aparecer.
- [ ] Una prueba muestra que un cambio sobre lo leído sin seguimiento no se escribe.

**Fuentes.** [Microsoft Learn, *Tracking vs. No-Tracking Queries*](https://learn.microsoft.com/en-us/ef/core/querying/tracking), consultado el 2026-12-09; [`ARQ`](https://github.com/hdcm-dev/Lab-Documentos) §5.5 (revisión `19fa5b9`), con la captura `Variantes/capturas/V02-registrar-pedido.txt` de `Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/` (revisión `203ebd7`); `Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/SALIDA.md`, paso 17 y «Segunda parte · Lo que sirve a quien escribe», revisión `aa7a889`; `Caso-De-Estudio.md`, HC-1 y §3.1.
