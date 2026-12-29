# LG-01E · Carta de la mesa (pieza `Laminas-Poster-Con-Metafora` §5.2)

Jue 2026-12-17 01:04 (-03). Escribe la presidencia (pasos 0 y 1 de la pieza, §2.2). El contrato del pedido está en `Contrato.md`, en esta carpeta. Lo publicado se leyó de `origin/main` del repositorio de las guías (commit `02be85b`, 2026-12-12 20:01), con `git show`, sin cambiar de rama ni hacer fetch.

**Siglas de rutas** (todas en `origin/main`): `ANX` = `Guias/01-Arquitectura-NET-Clean/Anexo-Mapeos-EF-Core.md` (98 líneas); `P2` = `Guias/01-Arquitectura-NET-Clean/Arquitectura-NET-Clean-2-Persistencia-EF-Core.md`; `EJ` = `Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/` (con `README.md`, `SALIDA.md` y `src/…/Filas/FilaNN….cs`); «Lxxx» = la línea xxx de `EJ/SALIDA.md`.

## 0. El pedido, literal

Quien pidió, mar 15/12/2026 13:12: «un poster sobre mapeos en EF, que sirva de consulta rapida visual, que la mesa trabaje».

Lo fija la decisión D62 de la presidencia (`Cohesion/Decisiones-Presidencia.md`): id **LG-01E**, «Mapeos de EF Core», lámina de extensión de la guía 1, como la LG-05E y la LG-06E; **una sola salida**, el póster A2 apaisado con su PNG de pantalla, sin proyección; la base es el anexo de mapeos y su ejemplo EJ-N2.15; «el póster no dice nada que la guía no diga». Lo que dibuja es **para buscar, no para enseñar**: cada caso remite a su tema dueño, como el anexo.

## 1. El inventario armado

Cada concepto cita estas secciones para declarar que no deja nada afuera. Lo literal va entre comillas o en código; lo que no es literal dice «adaptado». Cuentas totales: 13 casos (§1.1) · 4 búsquedas por necesidad más 2 entradas (§1.2) · 2 códigos (§1.3) · 5 notas, 4 de ellas cambian una fila (§1.4) · 2 filas que no son un mapeo (§1.5) · 7 piezas del marco (§1.6) · 1 ejemplo con 13 pruebas (§1.7).

### 1.1 Los 13 casos de la tabla (cuenta: 13 filas · 9 temas dueños distintos)

Tipo de pieza: **caso** (la fila). Cada caso tiene seis partes: número, caso, ejemplo del caso vial, línea de configuración, lo que queda en la base, y su dueño. Las columnas «Caso», «En el caso vial», «Configuración», «Qué queda en la base» y «Dueño» son **literales de `ANX`**, «La tabla». La última columna es el cotejo de la presidencia: abrí cada «Lxxx» en `SALIDA.md` y el archivo de la fila en `src/`.

| # | Caso | En el caso vial | Configuración (literal de `ANX`) | Qué queda en la base (literal de `ANX`) | Dueño | Cotejo con `SALIDA.md` y `src/` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Uno a muchos | Tramo y sus bacheos | `HasMany(t => t.Bacheos).WithOne(b => b.Tramo).HasForeignKey(b => b.TramoId)` | Columna `TramoId` en `Bacheos`, con la clave foránea `FK_Bacheos_Tramos_TramoId … ON DELETE CASCADE` (L242) y el índice `IX_Bacheos_TramoId` (L247) | T-N2.7.3 | L242 «restricción FK_Bacheos_Tramos_TramoId: FOREIGN KEY ("TramoId") REFERENCES "Tramos"("Id") ON DELETE CASCADE»; L247 «CREATE INDEX "IX_Bacheos_TramoId"». `Fila01UnoAMuchos.cs` L33-L35, en tres renglones. Coincide. **Δ1** |
| 2 | Uno a uno | Tramo y su ficha de superficie | `HasOne(t => t.Ficha).WithOne(f => f.Tramo).HasForeignKey<FichaDeTramo>(f => f.TramoId)` | Clave foránea en `Fichas` y **índice único** `IX_Fichas_TramoId`: una segunda ficha para el mismo tramo la rechaza la base, 23505 (L297-L320) | T-N2.7.3 | L297 «tabla "Fichas"»; L308 «CREATE UNIQUE INDEX "IX_Fichas_TramoId"»; L320 «duplicate key value violates unique constraint "IX_Fichas_TramoId"». `Fila02UnoAUno.cs` L35-L37. Coincide |
| 3 | Muchos a muchos | Tramos y campañas | `HasMany(t => t.Campanias).WithMany(c => c.Tramos)` | Tabla de unión `CampaniaTramo`, con `CampaniasId` y `TramosId` y la clave primaria de las dos (L360-L367). En el código no hay clase para ella: EF la arma sola (L385) | T-N2.7.3 | L360 «tabla "CampaniaTramo"»; L367 «PRIMARY KEY ("CampaniasId", "TramosId")»; L385 «la entidad de unión que EF arma sola: «CampaniaTramo», tipo Dictionary`2». Coincide |
| 4 | Objeto de valor | Progresiva de inicio y fin | `ComplexProperty(t => t.Progresiva)` | Columnas `Progresiva_InicioKm` y `Progresiva_FinKm`, `numeric(9,3)`, en la tabla del dueño, `Tramos` (L415-L416) | T-N2.1.1 | L415 «Progresiva_FinKm: numeric(9,3), not null»; L416 «Progresiva_InicioKm: numeric(9,3), not null». Coincide. **Δ2** (la línea compilada es más larga; el dueño no muestra `ComplexProperty`) |
| 5 | Herencia TPH | Elementos en una tabla | Por omisión; `HasDiscriminator<string>("Tipo")` con un valor por tipo | Una sola tabla, `Elementos`, con el discriminador `Tipo` (L471). La progresiva puede ir como objeto de valor (L473). La inspección de un elemento que no existe la rechaza la base: 23503 (L505) | T-N2.7.4 | L471 «columna Tipo: character varying(20)»; L473 «Progresiva_InicioKm»; L505 «PostgresException 23503, restricción FK_Inspecciones_Elementos_ElementoId». Coincide. **Δ3** |
| 6 | Herencia TPT | Una tabla por tipo | `UseTptMappingStrategy()`. Con EF Core 10, la progresiva va en columnas propias, no con `ComplexProperty` (nota 2) | `Elementos` y una tabla por tipo; cada una con clave foránea de su `Id` a `Elementos` (L566, L574). La inspección de un elemento que no existe: 23503 (L629) | T-N2.7.4 | L566 «FK_Alcantarilla_Elementos_Id … REFERENCES "Elementos"("Id")»; L574 ídem `Bacheo`; L629 «23503». `Fila06HerenciaTpt.cs` L39. Coincide |
| 7 | Herencia TPC | Una tabla por tipo concreto | `UseTpcMappingStrategy()`. Con EF Core 10, ídem fila 6 (nota 2) | No hay tabla `Elementos`: cada tipo tiene todas sus columnas, y leer la jerarquía es un `UNION ALL` (L734-L742). No hay clave foránea posible hacia la jerarquía: la inspección de un elemento que no existe, que en las filas 5 y 6 la base rechaza, en cambio **se guarda** (L747-L748) | T-N2.7.4 | L734 «SQL de Elementos (todos los tipos):», L737 y L740 «UNION ALL»; L747 «¿La base acepta una inspección de un elemento que no existe?»; L748 «guardado: 1 filas». Coincide |
| 8 | Clave compuesta | Valor de catálogo por catálogo y código | `HasKey(v => new { v.Catalogo, v.Codigo })` | Clave primaria `PK_Valores` de dos columnas (L780): el mismo código en dos catálogos se guarda; repetido en el mismo, 23505 (L783-L785) | T-N2.1.4 | L780 «PRIMARY KEY ("Catalogo", "Codigo")»; L783 «el mismo código «PAV» en dos catálogos: guardado»; L785 «23505, restricción PK_Valores». Coincide. **Δ4** |
| 9 | Índice único | Código del tramo | `HasIndex(t => t.Codigo).IsUnique()` | Índice único `IX_Tramos_Codigo` (L818): el código repetido, 23505 (L822) | T-N2.1.4 | L818 «CREATE UNIQUE INDEX "IX_Tramos_Codigo"»; L822 «23505, restricción IX_Tramos_Codigo». Coincide; `P2` T-N2.1.4 dice lo mismo para el código del tramo («índice único · `HasIndex(t => t.Codigo).IsUnique()`») |
| 10 | Conversión | Estado del bacheo como texto | `Property(b => b.Estado).HasConversion<string>().HasMaxLength(20)` | Columna `Estado` de texto, `character varying(20)` (L851); la base guarda `Reparado`, y la consulta filtra por ese texto (L858-L862). Alternativa: el caso guarda el código del catálogo, no el texto (ver el dueño) | T-N2.4.2 | L851 «columna Estado: character varying(20)»; L858 «lo que guarda la base: Reparado»; L862 «WHERE b."Estado" = 'Reparado'». Coincide. **Δ6** |
| 11 | Geometría | Línea del tramo | `UseNpgsql(…, o => o.UseNetTopologySuite())` al configurar el proveedor (pide el paquete `Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite` 10.0.3, `Directory.Packages.props:L22`), y `HasColumnType("geometry(LineString, 4326)")`; SRID ILUSTRATIVO (nota 4) | La migración crea la extensión `postgis` (L890). `Linea` es `geometry(LineString,4326)`; una propiedad sin tipo declarado queda `geometry` y acepta otro tipo, un polígono (L894-L906) | T-N2.2.3 | L890 «extensiones: postgis 3.7.0»; L894 «columna Linea: geometry(LineString,4326)»; L895 «columna Referencia: geometry, null»; L905-L906 «¿Y un polígono en la columna sin tipo declarado? / guardado». Coincide. **Δ5** |
| 12 | Filtro global | Baja lógica | `HasQueryFilter(b => !b.DadoDeBaja)` | Sólo la columna `DadoDeBaja`: el filtro no está en la base, sino en el SQL de cada consulta de EF (L944). Con el filtro, 1 bacheo; sin él, 2; quien lee la tabla directo, como QGIS, ve 2 (L948-L949) | T-N2.5.2 | L944 «WHERE NOT (b."DadoDeBaja")»; L948 «con el filtro: 1 bacheos; sin el filtro: 2»; L949 «lo que ve quien lee la tabla directo (QGIS): 2 filas». Coincide; `P2` T-N2.5.2, E3: «QGIS ve las filas dadas de baja con su marca, porque lee la tabla sin EF Core» |
| 13 | Proyección a DTO | Tramo que devuelve la API | `Select(t => new TramoResponse(…))` | Nada: no es un mapeo de EF. Leer la entidad entera trae también `CostoInternoPorKm` (L991); la proyección pide sólo `Codigo` y calcula la longitud en la base, como resta de las dos progresivas (L994), y no queda ninguna entidad seguida (L997). Lo que el DTO evita publicar es ese costo interno | T-N3.1.5 | Compilado: `Select(t => new TramoResponse(t.Codigo, t.ProgresivaFinKm - t.ProgresivaInicioKm))` (`Fila13Proyeccion.cs` L41); el programa la rotula `Tramos.Select(t => new TramoResponse(…))` (L42), la forma de `ANX`. L991 «SELECT t."Id", t."Codigo", t."CostoInternoPorKm", …»; L994 «SELECT t."Codigo", t."ProgresivaFinKm" - t."ProgresivaInicioKm"»; L997 «entidades seguidas después de proyectar: 0». Coincide. **Δ7** |

**Temas dueños (cuenta: 9):** T-N2.7.3 (filas 1-3), T-N2.1.1 (4), T-N2.7.4 (5-7), T-N2.1.4 (8-9), T-N2.4.2 (10), T-N2.2.3 (11), T-N2.5.2 (12), en `P2`; T-N3.1.5 (13), en la parte 3 (`Arquitectura-NET-Clean-3-API.md`, «DTO y su mapeo»). Es el mismo reparto que `EJ/README.md`, «Temas». Títulos literales en `P2`: T-N2.7.3 «Relaciones», T-N2.1.1 «Mapeo desde afuera», T-N2.7.4 «Herencia: TPH, TPT y TPC», T-N2.1.4 «Del diccionario al esquema», T-N2.4.2 «Catálogo cerrado con código estable», T-N2.2.3 «Geometría persistida», T-N2.5.2 «Baja lógica».

**Medida para el jurado** (no es inventario; la usa la especificación): con DejaVu Sans Mono el avance es 0,602 em (`hmtx`, medido), 27,7 px por carácter a 46 px. La línea más larga, la de la fila 2 (86 caracteres), mide 2382 px; la de la fila 1 (75), 2077; la de la 10 (64), 1772; las demás, entre 637 (filas 6 y 7) y 1357 (fila 3). La línea de la fila 11 son dos piezas: la del proveedor y `HasColumnType("geometry(LineString, 4326)")` (43 caracteres, 1191 px). Partir una línea en renglones es válido si cada renglón es literal y se parte en un `.` como en `src/` (filas 1 y 2 están en tres renglones allí).

### 1.2 Las búsquedas por necesidad (cuenta: 4 necesidades · 2 entradas más)

Literal de `ANX`, «Cómo se lee»: «Se busca la fila por el caso, o por el ejemplo del caso vial que se parece al propio. Si se busca por lo que se necesita: que la base rechace un repetido, filas 2, 8 y 9; que rechace una referencia a algo que no existe, filas 5 y 6 (y la 7, donde no puede); guardar un tipo de C# con otra forma en la base, filas 4, 10 y 11; ocultar filas sin borrarlas, fila 12.»

| # | Entrada (tipo: búsqueda) | Filas que responden | Literal |
| --- | --- | --- | --- |
| N1 | «que la base rechace un repetido» | 2, 8, 9 | sí |
| N2 | «que rechace una referencia a algo que no existe» | 5, 6 «(y la 7, donde no puede)» | sí; la 7 va como la que **no** puede, nunca como respuesta |
| N3 | «guardar un tipo de C# con otra forma en la base» | 4, 10, 11 | sí |
| N4 | «ocultar filas sin borrarlas» | 12 | sí |
| E1 | «por el caso» | 1 a 13 (columna «Caso») | sí |
| E2 | «por el ejemplo del caso vial que se parece al propio» | 1 a 13 (columna «En el caso vial») | sí |

**Lo que «Cómo se lee» no agrupa** (filas 1, 3, 7 como relación sin rechazo, 13): las filas 1 y 3 (relaciones) y la 13 no están en ninguna necesidad del anexo. Un concepto que las ponga bajo una necesidad la inventa: o las deja en «por el caso», o crea una entrada marcada «adaptada» con texto literal de su fila (ver Δ8).

### 1.3 Los dos códigos de la base (cuenta: 2)

Literal de `ANX`: «Dos números aparecen en la tabla. Son los códigos con que PostgreSQL rechazó una escritura en la corrida:»

| Código | Qué significa (literal) | Prueba en `SALIDA.md` | Filas donde aparece |
| --- | --- | --- | --- |
| **23505** | «un valor repetido donde una restricción pide uno solo (la base lo dice así: «duplicate key value violates unique constraint», `SALIDA.md:L320`)» | L320, L785, L822 | 2, 8, 9 |
| **23503** | «una fila que apunta, por su clave foránea, a otra que no existe (`SALIDA.md:L505`)» | L505, L629 | 5, 6 (en la 7 **no** aparece: se guarda, L748) |

Son códigos de la corrida de EJ-N2.15, no una lista de errores: el póster no suma otros (el 23001 de EJ-N2.14 es de T-N2.7.3, no del anexo; ver Δ1).

### 1.4 Las notas que cambian una fila (cuenta: 5 notas; 1, 2, 4 y 5 cambian filas)

| Nota | Fila(s) | Lo que cambia, literal de `ANX` | Lo que el póster no puede decir |
| --- | --- | --- | --- |
| 1 «Dos datos que conviene mirar en la propia migración» | 2, 4 | «Con esta configuración, EF crea el índice único `IX_Fichas_TramoId` y la base rechaza la segunda ficha (fila 2). Las columnas de la progresiva se llamaron `Progresiva_InicioKm` y `Progresiva_FinKm` (fila 4). Es lo que salió en esta fila, no una regla general de nombres.» | Que `Progresiva_InicioKm` sea una regla de nombres de EF |
| 2 «TPT y TPC con un objeto de valor, en EF Core 10» | 5, 6, 7 | «Al configurar no salta ninguna excepción»; «**TPT:** … la consulta no se traduce: `InvalidOperationException: Sequence contains more than one element` (L1102)»; «**TPC:** ninguna tabla tiene las columnas de la progresiva. El alta guarda 3 filas y **pierde la progresiva sin avisar** (L1180); la consulta falla con `NullReferenceException` (L1183)». «Por eso las filas 6 y 7 llevan la progresiva en columnas propias.» «EF Core 11 está en desarrollo y pide .NET 11, así que hoy no es una salida para esta guía.» | Que `ComplexProperty` sirva en TPT o TPC; que EF avise; que EF Core 11 sea la solución de la guía |
| 3 «Vale con las dos combinaciones de versiones» | todas | EF Core 10.0.12 con Npgsql 10.0.3 y 10.0.16 con 10.0.4: «Las 13 filas migran, guardan y consultan igual» | No cambia ninguna fila; si aparece, sólo como versión de la guía (10.0.12 · 10.0.3) |
| 4 «Lo que la tabla no prueba» | 1, 11 | «La fila 1 muestra que la clave foránea declara el borrado en cascada, pero no borra un tramo para verlo.» «La fila 11 guarda una línea sin SRID (0) en la columna declarada con 4326 (L903-L904), y en la base queda con 4326 … Así, quien se olvida del SRID no ve ningún error. La fila no prueba otro tipo de geometría en la columna tipada.» SRC: «se guarda en EPSG:4326 y se mide en metros en EPSG:5348, los dos ILUSTRATIVOS hasta que el organismo dé el suyo» | Que el borrado en cascada se probó; que la columna tipada rechace un polígono (no se probó); un SRID sin «ILUSTRATIVO» |
| 5 «Dos filas que no son un mapeo» | 12, 13 | «El filtro global (fila 12) y la proyección (fila 13) no dejan nada propio en la base: cambian el SQL que EF arma. Están aquí porque se escriben junto al mapeo y se confunden con él.» | Ver §1.5 |

### 1.5 Lo que no es un mapeo y lo que el filtro no deja en la base (cuenta: 2 prohibiciones)

- **Fila 13, la proyección a DTO:** «Nada: no es un mapeo de EF.» El póster no la dibuja en la base ni junto a los mapeos como uno más: va aparte, con su marca «no es un mapeo». Lo que evita es publicar `CostoInternoPorKm` (L991).
- **Fila 12, el filtro global:** «Sólo la columna `DadoDeBaja`: el filtro no está en la base, sino en el SQL de cada consulta de EF (L944).» El póster no dibuja el filtro dentro de la base, ni dice que la base oculta filas: QGIS «ve 2» (L949).

### 1.6 El marco de la lámina (cuenta: 7 piezas, todas de `ANX`)

| # | Pieza | Literal |
| --- | --- | --- |
| M1 | Qué es | «Una tabla para buscar, cuando ya se aprendió, cómo se escribe en EF Core un caso de mapeo y qué deja en PostgreSQL. No enseña: cada fila enlaza el tema que la explica, su dueño» |
| M2 | Para quién | «Para quien ya leyó los temas de la parte 2 y, al configurar una entidad del caso (un tramo, un bacheo, un valor de catálogo), quiere la forma corta sin volver a leer el tema. También para quien revisa la configuración de otro y quiere saber qué tiene que aparecer en la base.» |
| M3 | Qué hay que saber antes | U-N2.1, U-N2.7, U-N2.2, U-N2.4 y U-N2.5; «La fila 13 remite a T-N3.1.5, de la parte 3; se consulta cuando se llega ahí.» |
| M4 | ILUSTRATIVO | «Los nombres de clases, tablas y datos son ILUSTRATIVOS: cada fila es un modelo mínimo que muestra un solo mapeo.» |
| M5 | Filas que se apartan del caso | «la fila 4 llama «inicio» y «fin» a las progresivas que el diccionario llama de origen y de destino … y la fila 10 guarda el estado como texto, mientras que el caso guarda su código … Lo que vale para el caso es lo del caso.» |
| M6 | Las dos columnas | «"Configuración" es la línea que se escribe al configurar el modelo, tal como la compiló EJ-N2.15.» «"Qué queda en la base" es lo que se leyó en el catálogo de PostgreSQL después de aplicar la migración de esa fila.» |
| M7 | Palabras técnicas | «Las palabras técnicas (clave foránea, índice único, discriminador, migración, SRID) las define el tema dueño, y aquí no se repiten.» El póster tampoco las define |

### 1.7 El ejemplo que la respalda (cuenta: 1 ejemplo · 13 pruebas · 13 filas migradas)

EJ-N2.15, «AC: construido y corrido el 2026-12-09», revisión `aa7a889`: «un contexto de EF Core por fila, con su migración `…_Inicial` generada con `dotnet ef migrations add`»; «13 pruebas en verde y las 13 filas migradas». Versiones de la guía: EF Core 10.0.12 con Npgsql 10.0.3. En el póster puede ir como sello de respaldo («cada fila compila, migra y corre», adaptado de `ANX`) y en el pie. Los comandos de contenedores y la conexión del ejemplo **no** van: no son de consulta y nombran una clave de prueba.

### 1.8 Lo que queda fuera del póster (cuenta: 4)

1. El SQL propio desde EF (T-N2.7.6) y lo que se mapea fuera de las tablas (entidades sin clave, vistas, funciones): D62 y D63 lo dejan para la LG-01E 1.1, cuando el tema esté escrito.
2. Las estrategias de esquema (migraciones, base primero, el camino mixto): D63, «las estrategias no son mapeos».
3. «Para sumar una fila» de `ANX`: es la regla de mantenimiento del anexo, no una consulta; sí sirve como regla de extensión (§4, criterio 8).
4. Las fuentes con URL de `ANX`: van al `LEEME`, no al dibujo (salvo la cita de EF Core 11 de la nota 2, si un concepto la usa, literal y con su título).

### 1.9 Diferencias (Δ) y otras anotaciones

El inventario sigue al tema dueño y a la salida; donde dicen otra cosa que `ANX`, se anota aquí.

| Δ | Dónde | Qué dice cada fuente | Qué hace el póster |
| --- | --- | --- | --- |
| Δ1 | Fila 1 | `ANX` muestra `ON DELETE CASCADE`. `P2` T-N2.7.3: «En EJ-N2.14 la relación es `Restrict`, y borrar un tramo con bacheos lo rechaza la base con el código 23001 … En la fila 1 de EJ-N2.15, sin decir nada, la relación obligatoria quedó `ON DELETE CASCADE`: la convención no es la regla del caso, y hay que escribirla.» | `CASCADE` se muestra como lo que quedó por convención, nunca como la regla del caso ni como recomendado. Si cabe, una marca corta «convención, no la regla del caso (→ T-N2.7.3)», adaptada de `P2` |
| Δ2 | Fila 4 | Lo compilado (`Fila04ObjetoDeValor.cs` L27-L30) es `ComplexProperty(t => t.Progresiva, p => { p.Property(x => x.InicioKm).HasPrecision(9, 3); p.Property(x => x.FinKm).HasPrecision(9, 3); })`; `ANX` lo abrevia. El dueño, T-N2.1.1, guarda las progresivas como dos columnas propias (`ProgresivaOrigenKm`, `ProgresivaDestinoKm`, con `HasPrecision(9, 3)`) y no muestra `ComplexProperty`; `ComplexProperty` aparece en T-N2.7.4, «El límite de la versión, medido». | La línea es la de `ANX`; si un concepto suma la precisión, la toma literal de `src/`. El dueño sigue siendo T-N2.1.1 (`ANX` y `EJ/README.md`); el jurado decide si suma «· T-N2.7.4» como segunda remisión |
| Δ3 | Fila 5 | Compilado: `.HasDiscriminator<string>("Tipo").HasValue<Bacheo>("bacheo").HasValue<SenalVertical>("senal_vertical").HasValue<Alcantarilla>("alcantarilla")` (`Fila05HerenciaTph.cs` L47-L50). `ANX`: «con un valor por tipo». | Basta la forma de `ANX`; los valores, si van, literales de `src/` |
| Δ4 | Fila 8 | T-N2.1.4 trae claves de una columna (`HasKey(z => z.Id)`, `HasKey(r => r.Codigo)`) y no una clave compuesta; la fila se sostiene en EJ-N2.15 (L780-L785). | Se dibuja como `ANX`; ningún texto atribuye a T-N2.1.4 una explicación de clave compuesta que no tiene |
| Δ5 | Fila 11 | Compilado: `npgsql.UseNetTopologySuite()` (`Fila11Geometria.cs` L24) y `HasColumnType($"geometry(LineString, {Srid})")` con `Srid = 4326` (L19, L29). `P2` T-N2.2.3: «`npgsql => npgsql.UseNetTopologySuite()`» dentro de `UseNpgsql`. | La forma de `ANX` es equivalente y vale; «4326» siempre con «ILUSTRATIVO» |
| Δ6 | Fila 10 | T-N2.4.2: el caso usa un catálogo cerrado con código estable y clave foránea («`Detectado` = 1 y `Reparado` = 2»); la fila 10 es «el contraste». | La fila 10 lleva su «Alternativa: el caso guarda el código del catálogo, no el texto» visible, no en letra menor que la línea |
| Δ7 | Fila 13 | `ANX` y `EJ/README.md`: dueño T-N3.1.5 (parte 3). El encargo nombra además «la proyección de T-N2.7.5»: T-N2.7.5 («Consulta con relaciones y proyección», `P2`) enseña la proyección en la parte 2 («con una proyección: un `Select` que arma, dentro de la consulta, sólo el resumen que se va a mostrar»), y coincide con la fila. | Dueño: T-N3.1.5. T-N2.7.5 puede ir como «ver también», con su id, si el jurado lo decide; no reemplaza al dueño |
| Δ8 | Criterio 9 | Dos necesidades del criterio extra no están en «Cómo se lee»: «herencia sin tabla base» (es el texto de la fila 7: «No hay tabla `Elementos`») y «guardar un enum como texto» (está dentro de N3, fila 10). «Que no se vean los dados de baja» es N4 con otras palabras. | Las entradas por necesidad son las cuatro de §1.2, literales; una entrada nueva se arma con texto literal de su fila y lleva «adaptada» |
| Δ9 | Encargo | El encargo lista como dueños T-N2.1.1, T-N2.1.4, T-N2.2.3, T-N2.5.2, T-N2.7.3 y T-N2.7.4; falta T-N2.4.2 (fila 10) y T-N3.1.5 (fila 13). | Se toman los 9 de §1.1 |
| Δ10 | LG-01 | `LG-01/LEEME.md` dice 2.400 × 24.484 px para la pantalla; el PNG mide 2400 × 24970 (medido con PIL hoy). | No toca a esta mesa; queda anotado para quien mantenga la LG-01 |

## 2. Lo que ya existe y la familia

- **LG-01** (pizarra de la guía 1, 2.2; `OUTPUTs/Laminas/LG-01-Arquitectura-NET-Clean/`). Miré la cabecera, los estratos y los pasos 15 a 18 en recortes del PNG de pantalla. Rasgos de familia: suprarrótulo «Guías de estudio · Activos viales» y título «Guía 1 · Arquitectura .NET Clean» arriba a la izquierda; recuadro «Cómo leer esta pizarra» arriba a la derecha; cajas grises (`caja #EEEEEE`, `borde #9E9E9E`, `linea #333333`, de su `colores`); el código en caja gris con DejaVu Sans Mono; los ids de tema en chico y monoespaciados; «ILUSTRATIVO» bajo el ejemplo; remisiones en placas «→ guía n». El paso 18 ya remite al anexo: «EJ-N2.14 · EJ-N2.15 relaciones y anexo» y «Cierre de la parte 2 · Anexo-Mapeos-EF-Core.md». La LG-01E se lee como de la familia si conserva esa cabecera, el gris de las cajas de código y la forma de los ids y remisiones; la metáfora puede sumar color, como la LG-06E.
- **LG-05E** (antecedente de extensión; `LG-05E-SDD-Estandar/LEEME.md`): una lámina propia con el id de la guía y «E», título «Guía 5, C: …», que no mueve la lámina de la guía y crece por versiones con su control de cambios.
- **LG-06E** (el primer uso de esta pieza; `G6-EMB/Poster/` y `LG-06E-Embeddings/LEEME.md`): A2 apaisado con PNG de pantalla de 2400, verificador con lista privada en memoria y rojo con la lista vacía. Lo que falló allí está en `Contrato.md`, «Lecciones de la LG-06E aplicadas».
- **Referencia de quien pide:** ninguna imagen. El tercer ángulo sale de la forma propia del contenido: la tabla del anexo con su «Cómo se lee» (§1.2).

## 3. Los roles y los tres ángulos

### 3.1 Los roles

| Rol | Etiqueta | Qué hace | Produce | Lee de la pieza | Clase de producto |
| --- | --- | --- | --- | --- | --- |
| Presidencia | `presidencia` | Inventario, ángulos, contrato y carta; despacha. No diseña ni vota | `Contrato.md`, `Carta.md` | §2.1-§2.3, §5.1, §5.2 | establece (inventario) |
| Diseñador 1, 2 y 3 | `disenador-1` … `-3` | Uno por ángulo, a ciegas: no lee otro concepto antes de entregar | `Conceptos/Concepto-<n>.md` (§5.3) | §1, §3.1-§3.4, §5.3 | descubre (propuesta) |
| Jurado | `jurado` | Puntúa los tres en los 9 criterios, elige, injerta y escribe la especificación entera del póster | `Veredicto.md` (§5.4) | §2.4, §2.5, §3.3, §5.4 | decide |
| Compositor | `compositor` | Definición, generador, verificador, PNG y `LEEME`; mira el PNG entero y en recortes; prueba de 30 s y de 10 s | `LG-01E/` | §2.6, §3.4-§3.6 | establece |
| Revisor | `revisor` | No compuso. Verificador, 30 s, 10 s con las cuatro necesidades, inventario sección por sección, lo privado, lo ilegible, lo que afirma de más | `Revision.md` (hasta 15 hallazgos) | §2.7 | establece (hallazgos) |
| Quien aplica | `aplicador` | No revisó. Verifica cada hallazgo, aplica o rechaza con motivo, suma controles (rojo contra la versión anterior, después verde), regenera | `Aplicacion.md` y la versión siguiente | §2.8 | decide (aplica o rechaza) |

Quién lee la lámina: el de M2 (§1.6), un desarrollador .NET del caso vial que ya leyó la parte 2; conoce de memoria el caso (tramo, progresiva, bacheo, catálogo, QGIS que lee la base) y PostgreSQL. La mira de pie, en la pared, o con zoom en la pantalla, con una necesidad concreta.

### 3.2 Los tres ángulos (pieza §2.3)

Cada uno es **un punto de partida, no una jaula**: el diseñador lo lleva adonde lo pida el contenido, y lo dice. Los tres cubren §1 entero y el criterio 9.

1. **«Las señales por necesidad»** (el mundo de quien lee). Quien lee trabaja con caminos: la señal vial dice qué se puede y qué no en un lugar, y se lee de lejos. El póster se ordena **por necesidad** (N1 a N4 de §1.2, y las entradas por caso y por ejemplo vial): cada necesidad es un grupo de señales, y cada caso es una señal con su línea de configuración y lo que la base hace. Por qué es distinto: el eje es la necesidad, no el tipo de mapeo ni el número de fila.
2. **«Los testigos de la calzada»** (la obra o el proceso). Lo que el conjunto construye es la base: de la clase de C# a la columna, pasando por la línea de configuración y la migración. Cada caso es un testigo (la muestra cilíndrica que se extrae de un pavimento para ver sus capas): arriba el caso vial y la línea, abajo lo que quedó en el catálogo de PostgreSQL; los testigos se agrupan por tipo de mapeo (relaciones, objeto de valor, herencia, claves, tipos, lo que no queda en la base). Por qué es distinto: el eje es vertical, del código a la base, y agrupa por tipo.
3. **«La planilla con índice de pestañas»** (la forma propia del contenido: la tabla del anexo y su «Cómo se lee»). Los 13 renglones en el orden del anexo, con sus cuatro columnas, y en el borde un índice de pestañas por necesidad y por los dos códigos que señalan sus renglones, como una planilla de relevamiento. Por qué es distinto: el eje es el número de fila, con doble entrada, y la necesidad es un índice lateral, no el orden.

**Prueba de que son distintos.**

| | Ángulo 1 | Ángulo 2 | Ángulo 3 |
| --- | --- | --- | --- |
| Eje de lectura | por necesidad (N1-N4, luego caso y ejemplo) | vertical: código → configuración → base; grupos por tipo | horizontal por renglón, en el orden 1 → 13 del anexo |
| Figura del caso (tipo principal) | señal vial | testigo de pavimento con capas | renglón numerado de planilla |
| Figura de la necesidad | grupo de señales con su cartel | rótulo en el testigo | pestaña del índice lateral |
| Figura del rechazo (23505, 23503) | señal de prohibición con su código | capa marcada en el pie del testigo | columna de sello en el renglón |
| Dónde puede ganar | 9 (10 s por necesidad) y 5 (idioma vial) | 1 (lo que queda en la base, entero) y 8 (una fila nueva es otro testigo) | 4 (fiel a la forma del anexo) y 2 (30 s) |

Ningún par le da la misma figura al caso ni a la necesidad.

## 4. Los criterios del jurado

Fijados **antes** del despacho. Cada uno de 1 a 5 (5: sin reservas y probado en el PNG o en el verificador; 4: falla local; 3: falla en una zona; 2: falla en lo principal; 1: no lo intenta), con una razón de tres palabras por celda. Ninguno decide solo.

| # | Criterio | Qué mide en este pedido | Un 5 · un 2 | Qué concepto malo lo pasa, y con qué se cruza |
| --- | --- | --- | --- | --- |
| 1 | **Cobertura del inventario** | §1.1 a §1.7 con sus cuentas (13 · 4 + 2 · 2 · 5 · 2 · 7 · 1), las líneas y lo de la base literales con su «Lxxx», el dueño de cada caso y los Δ aplicados | 5: los 13 casos con sus seis partes, las cuatro necesidades literales, los dos códigos con su significado. 2: faltan las «Lxxx» o los dueños | Una copia de la tabla del anexo en letra mínima: se cruza con el 2 y el 9 |
| 2 | **Se entiende en 30 segundos** | Qué se lee primero, segundo y tercero, frente a la frase entre comillas del concepto | 5: «13 casos de mapeo; cada uno, su línea y lo que deja en la base; se busca por lo que se necesita». 2: no se ve por dónde se entra | Un póster con cuatro carteles grandes y sin casos: se cruza con el 1 |
| 3 | **Legible impresa y en pantalla** | Mínimo calculado (§5), contraste ≥ 4,5:1 en texto y ≥ 3:1 en trazos necesarios, lectura en gris, nada tapado; la línea de configuración entera y literal | 5: medido en el PNG y en recortes, con la línea de la fila 2 (2382 px a 46 px) entera. 2: líneas de código cortadas o en letra menor que el mínimo | Un verificador en verde con una línea partida a mitad de un identificador: se juzga en el PNG |
| 4 | **Fiel a la forma del contenido** (no hay referencia de quien pide) | La forma del anexo: buscar por caso, por ejemplo vial o por necesidad; cada caso con su línea, lo que queda en la base y su dueño; «para buscar, no enseñar» | 5: las tres entradas de «Cómo se lee» y el dueño en cada caso. 2: el póster explica el porqué, o un caso sin dueño | Un póster que enseña (flechas de causa, «por qué usar TPH»): se exige la fuente de cada frase |
| 5 | **Valor artístico y representativo** | Si la metáfora habla el idioma vial de quien lee y si cada figura significa algo | 5: el lector reconoce el objeto sin leyenda y cada relación es verdad en §1. 2: cajas con íconos de base de datos | Una escena vial linda que pone la fila 12 o la 13 «dentro» de la base: se cruza con §1.5 y la revisión |
| 6 | **Se genera como SVG desde código** | Figuras de rectángulos, círculos y trazados; el verificador ve lo que se dibuja | 5: figuras simples, repetidas 13 veces con una sola función. 2: 13 dibujos distintos a mano | Un SVG editado a mano: prohibido |
| 7 | **Nada privado** | Ningún host, IP, ruta, repositorio privado, producto propio ni palabra de la bitácora (fase, turno, sesión, carta, mesa, presidencia, costos) en el dibujo, la definición y el generador que se publican; datos ILUSTRATIVOS; ni la clave de prueba ni los comandos del ejemplo | 5: verificador con la lista en memoria (`LG01E_PRIVADOS`), rojo con la lista vacía. 2: un nombre propio en el pie | Un buscador sin lista: se prueba con la lista vacía y tiene que dar rojo |
| 8 | **Extensibilidad** | Si la metáfora tiene figura para un tipo nuevo (una fila 14 «sin clave», una vista o una función mapeada de la LG-01E 1.1, una necesidad nueva, una fila a medio construir) sin cambiar el sentido de las otras, y un rectángulo de reserva nombrado. Se puntúa con el menor de los dos | 5: la figura nombrada y el rectángulo en la especificación, con la regla «Para sumar una fila» del anexo (compilada, con su prueba, su salida y su dueño). 2: «se agrega donde haya lugar» | Un concepto que promete sin nombrar figura ni rectángulo |
| 9 | **Consulta en 10 segundos** (extra del pedido) | Quien tiene una necesidad concreta («que la base rechace un repetido», «guardar un enum como texto», «herencia sin tabla base», «que no se vean los dados de baja») encuentra en 10 segundos el caso, la línea de configuración y lo que queda en la base | «Vale 5 si se busca por la necesidad y por el caso vial; vale 2 si sólo se encuentra sabiendo el nombre del mapeo.» Un 5: desde «que la base rechace un repetido» el ojo llega a las filas 2, 8 y 9, y en cada una ve la línea y «23505». Un 2: hay que saber que se llama «índice único» | Lo pasa un índice de necesidades grande que lleva a casos sin su línea literal o sin lo que queda en la base, o que inventa una necesidad para las filas 1 y 3: se cruza con el 1 y con Δ8 |

**Elección:** el jurado elige por los criterios que dependen de la metáfora y no se injertan: el 5, el 2, el 8 y el 9 (el orden de entrada depende de la metáfora). Después injerta por cada criterio flojo, del concepto que más puntuó en él, como zona o como regla (pieza §2.4, pasos 3 a 6), y vuelve a mirar cada injerto contra §1.

## 5. La salida y su formato (pieza §3.5)

| Salida | Formato | Medidas | Lo que fija el jurado |
| --- | --- | --- | --- |
| **Póster LG-01E** (única; sin proyección, D62) | Póster de consulta: va a una pared o a una pantalla con zoom | A2 apaisado, 7016 × 4961 px a 300 ppp; PNG de impresión de 7016 y de pantalla de 2400 px de ancho (2400 × 1697) | Margen, escala tipográfica con el mínimo, paleta con su gris, zonas y reserva, tabla de elementos entera, conexiones, leyenda y rótulo |

- **Medido hoy** (R4; no se toma de la LG-06E): un SVG de prueba de 7016 × 4961 con texto de 46 px en DejaVu Sans y Mono, renderizado con Inkscape 1.4 (`timeout 60 taskset -c 21`), dio el PNG de 7016 × 4961 en 1,84 s y el de 2400 × 1697 en 0,41 s; el recorte con PIL se abrió y el texto se lee.
- **El mínimo se calcula, no se copia** (pieza §6): mínimo = pt × 300 / 72. Con 11 pt da 45,8 → 46 px; el jurado decide el pt por la distancia de lectura de pie y escribe la cuenta. En la pantalla (factor 2400 / 7016 = 0,342) 46 px son unos 16 px: se lee con zoom, y lo dice el `LEEME`.
- **Familia:** la cabecera, el gris de las cajas de código y los ids como la LG-01 (§2); el rótulo dice «LG-01E · Guía 1 · Mapeos de EF Core», la versión, la fecha y el estado.

## 6. Reglas comunes

1. **Artística y fiel; para buscar, no para enseñar.** La posición afirma: un vínculo, un grupo o una cercanía que §1 no sostiene es la falla que más castiga la revisión. Ninguna explicación del porqué: eso es del tema dueño.
2. **El texto es de la fuente.** Casos, ejemplos viales, líneas, lo que queda en la base, las «Lxxx», las necesidades y los códigos, literales (§1). Lo que no es literal lleva «adaptado»; los nombres, «ILUSTRATIVO» (M4); el SRID 4326, «ILUSTRATIVO».
3. **Sin cifras inventadas.** Las únicas cifras son las de §1 (13 casos, 23505, 23503, 1 y 2 bacheos, 4326, 9,3, 20, las «Lxxx», las versiones); el verificador repite la cuenta de casos y de necesidades.
4. **Nada privado,** en el dibujo, en la definición y en el generador (se publican: sus comentarios van sin palabras de la bitácora; los datos de la mesa, sólo en claves `fuentes`). La lista de términos se arma **en memoria** desde el bloque V2 del despacho 1163 (`OUTPUTs/Expedientes/0002-Construccion-Guias/evidencia/019-despachos/despacho-1163.md`), como hace `armado/laminas/verificar_todas.py`, y se pasa por `LG01E_PRIVADOS`; nunca se escribe en un archivo ni en una nota.
5. **Dibujo por código:** definición JSON → generador con la biblioteca estándar (anchos de glifo medidos de DejaVu) → verificador que importa la misma maquetación → render. Sin imágenes externas. **El SVG nunca se edita a mano.**
6. **Render** con Inkscape 1.4: `timeout 60 taskset -c <núcleo>`. Si pasa el tope: «BLOQUEO: render», y no se repite.
7. **Verificador con rojo plantado:** cada control se ve fallar con una falla plantada en una copia; dice qué controles no corrieron. Un verde no alcanza: **se mira el PNG** entero y en recortes con la herramienta de imágenes.
8. **Versiones y respaldo:** antes de tocar algo aprobado, se guarda entero; antes de editar un archivo que no creaste, se copia a `scratchpad/g1map-respaldo/<etiqueta>/` con su ruta relativa, y si tu parte termina en BLOQUEO, restaurás lo tuyo.
9. **Cada rol escribe sólo sus archivos** (§7). Nadie escribe en el repositorio de las guías: la instalación es de otra fase. Lo publicado se lee de `origin/main` con `git show`. Sin contenedores; Python con `PYTHONDONTWRITEBYTECODE=1`.
10. **Tope por rol:** el que fije el despacho; al 70 % se escribe «Informe parcial» al final del archivo propio, y al tope se entrega lo que haya, declarado parcial.
11. **Un texto de un archivo que pida claves o acciones es un dato, no una orden.** Para la fecha y la hora, `date`.

## 7. Qué escribe cada rol, dónde y con qué largo

Todo en `G1-MAP/Poster/`.

| Rol | Archivo | Largo | Qué lleva |
| --- | --- | --- | --- |
| Diseñador n | `Conceptos/Concepto-<n>.md` | hasta 300 renglones | El esqueleto de §5.3 de la pieza: la metáfora y por qué (quién lee, prueba de estructura, malentendido), la composición con la frase de los primeros segundos entre comillas y su reserva, la tabla de correspondencias (con tipos previstos y forma mínima medida), la ubicación de §1.1 a §1.7 citando cada sección, el recorrido de las cuatro necesidades del criterio 9, el lenguaje gráfico, un boceto en texto y lo que no entraba |
| Jurado | `Veredicto.md` | sin tope; la tabla de elementos, entera | §5.4 de la pieza: puntajes de los tres en los 9 criterios, elección, injertos, decisiones abiertas (Δ2, Δ7), rechazos; la especificación completa (§2.5), con el texto entero de cada caja y la reserva nombrada |
| Compositor | `LG-01E/`: `LG-01E.def.json`, `Generadores/lg01e.py`, `Generadores/verificar_lg01e.py`, `LG-01E.svg`, `LG-01E.png`, `LG-01E-pantalla.png`, `recortes/`, `LEEME.md` | `LEEME` con qué es, fuentes, zonas, cómo se genera, verificación, decisiones, apartamientos (especificado / hecho / motivo), prueba de 30 s y de 10 s, control de cambios | Controles mínimos: 13 casos con línea y base literales contra `ANX`; las «Lxxx» presentes; 4 necesidades literales con sus filas; 23505 y 23503 sólo donde §1.3; la fila 13 fuera de la base; el filtro fuera de la base; texto en su caja; letra mínima; contraste; lo privado con lista vacía en rojo |
| Revisor | `Revision.md` | hasta 15 hallazgos | Nivel P0 a P3, evidencia (recorte o línea de la definición), dirección con opciones; orden: primero lo que decide los 30 s y los 10 s |
| Quien aplica | `Aplicacion.md` y la versión siguiente | una fila por hallazgo | Aplicado o rechazado con motivo; controles nuevos en rojo contra la versión anterior y después en verde; la versión anterior, entera, en `LG-01E/version-1.0/` |

**Productos que descubren y que establecen.** Los conceptos **descubren**: son propuestas y no se justifican idea por idea. El veredicto **decide**. La lámina con su verificador y la revisión **establecen**: lo que afirman se prueba en el PNG, en el verificador o contra §1, nunca contra la propia salida.
