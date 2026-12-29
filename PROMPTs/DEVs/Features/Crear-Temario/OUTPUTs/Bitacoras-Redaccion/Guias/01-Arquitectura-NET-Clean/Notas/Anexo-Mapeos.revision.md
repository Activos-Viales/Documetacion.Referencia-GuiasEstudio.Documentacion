Método: mesa de revisión (carta 019 §2.4), fase 1145 · 2026-12-09 · voces: revisor EF Core que no escribió, V-EDL, V-NOV

# Anexo de mapeos · revisión

**Cotejo.** Contrasté todas las líneas citadas de `SALIDA.md` (revisión `8c59f17`, confirmada con `git log`) y los 13 `Filas/*.cs`. Las citas dicen lo que el anexo afirma, salvo en H1. Los 8 dueños existen en `ART` (T-N2.4.2, `ART:L738`). `SER:L200` en `82b2fe1` es el párrafo «Proyectando en la consulta», y Lab-Documentos figura como público en `VIS:L10`. La cita de EF Core 11 la abrí hoy y es literal.

## Hallazgos

1. **P0 · salida predicha** · `Anexo-Mapeos.md:L44`. «`dotnet ef migrations add` genera la migración sin error (paso 6)» se dice de TPT y de TPC. El paso 6 sólo corrió `FallaTptConObjetoDeValorContext` (`SALIDA.md:L1188`), así que lo de TPC nunca se corrió. Además, «nada avisa» no está medido: la falla no registra el log de EF (no hay `LogTo` en `Fallas/` ni en `FilaContext.cs`), y la corrida sólo muestra que no hubo excepción. **Dirección:** «con TPT, `migrations add` termina sin aviso; con TPC no se probó (SIN VERIFICAR)», y cambiar «nada avisa» por «no lanza ninguna excepción». Si no, pendiente de corrida: TPC con `migrations add` y con log. La presidencia: `SALIDA.md:L63` y el despacho repiten la generalización.
2. **P2 · ancla huérfana** · L16 y L28-L30. El 23503 se define con `L505`, pero ninguna fila lo usa, y la fila 7 nombra «una inspección» que nunca se presentó. El contraste que enseña la tabla queda oculto: TPH y TPT rechazan (L505, L629) y TPC guarda (L748). **Dirección:** en las filas 5 y 6, «la inspección de un elemento que no existe: 23503 (L505 / L629)», y que la fila 7 diga «en cambio, se guarda».
3. **P2 · caso de estudio** · L27, L33 y L42. El anexo contradice `Caso-De-Estudio.md` sin decirlo:
   - La fila 10 guarda el estado como texto (`Reparado`). El catálogo del caso (`#cde-cat-estado`) dice que los ejemplos guardan el código, EJ-N2.14 guarda el enum como número (`BacheoConfiguration.cs:L20`), y el dueño se llama «Catálogo cerrado con código estable».
   - La fila 4 y la nota 1 dicen inicio y fin, mientras que el diccionario (`#cde-tramo`) y la cadena dicen origen y destino (`ProgresivaOrigenKm`).

   **Dirección:** una línea en «Cómo se lee» que remita al caso por id. En la fila 10: «alternativa: el caso guarda el código ([T-N2.4.2]…)».
4. **P2 · rastros de la bitácora** · L34, L38, L42 y L52. Aparecen «P-11», «`REV`, AJ-8 b» y «el temario dejaba SIN VERIFICAR». El despacho no admite ids de bitácora en `RG/`, y al lector le hablan de un proceso que no conoce. **Dirección:** sacar P-11, pasar L38 a las notas y reescribir la nota 1 como un hecho para el lector («con esta configuración, EF crea…»).
5. **P2 · decisión vigente** · L52. Dice «Qué SRC usa el caso sigue abierto». La presidencia ya fijó guardar en EPSG:4326 y medir en EPSG:5348, los dos ILUSTRATIVOS (despacho 1145), y «SRC» no se explica (V-NOV). Sobre la línea con SRID 0: no se leyó con qué SRID quedó [SIN VERIFICAR, de memoria: PostGIS le asignaría el de la columna]. **Dirección:** «se guarda en 4326 y se mide en 5348, ILUSTRATIVOS: ver [T-N2.2.3] y EJ-N2.10». Leer `ST_SRID` queda como corrida pendiente.
6. **P2 · fila 11 incompleta** · L34. `UseNetTopologySuite()` no compila sin el paquete `Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite` (`Directory.Packages.props:L22`), y quien copie la fila no lo sabe. Además, «al registrar el contexto» no coincide con el ejemplo, que lo pone en `OnConfiguring` (`Fila11Geometria.cs:L24`). **Dirección:** nombrar el paquete con su versión y escribir «al configurar el proveedor».
7. **P3 · EF Core 11** · L48. La página dice «is currently in development» y pide .NET 11, y «these features» son los tipos complejos y las columnas JSON. Al novato le puede parecer que actualizar ya resuelve el problema. **Dirección:** agregar «(en desarrollo; pide .NET 11)».
8. **P3 · versión sin fuente** · L50. La «combinación vigente» 10.0.16/10.0.4 no tiene ni fuente oficial ni fecha (`PL` §7, versiones). Además, Relational está en `L30`, fuera de `L19-L22`. **Dirección:** nuget.org con su fecha, y el ancla `L19-L22, L30`.
9. **P3 · fila 13** · L36. Dice que el SQL «pide sólo las columnas del DTO», pero pide `Codigo` y calcula la resta en la base (L994), y la entidad entera trae `CostoInternoPorKm` (L991). **Dirección:** decirlo: eso es lo que el DTO evita publicar.
10. **P3 · `SALIDA.md`, para la presidencia** · `SALIDA.md:L1239` y L1429. En el paso 7, `-- filas` sale vacío, y el paso 8 compara `/tmp/anexo-a.txt` con `/tmp/anexo-b.txt` sin mostrar cómo se crearon (la redirección no se ve). La nota 3 se apoya en ese paso. **Dirección:** mostrar la redirección. El aplicador no edita `RG/`.
11. **P3 · nombre del archivo** · L1. El `README.md` de EJ-N2.15 (L3), `ART` §6, `TR` §5 y `PL` §7 dicen `Anexo-Mapeos-EF-Core.md`, y el despacho dice `Anexo-Mapeos.md`. **Dirección:** queda para la cohesión, sin cambios aquí.
12. **P3 · V-NOV y G4** · L10. La búsqueda por caso supone que el lector ya sabe cómo se llama lo que busca. **Dirección (opcional):** una línea de entrada por necesidad, por ejemplo «que la base rechace un repetido: filas 2, 8 y 9».

## G1 y G2 (`PL` §9)

- **G1:** el anexo sigue la forma especial de «el anexo no enseña» (`PL` §7), así que las siete partes, la parte 3 y las preguntas no aplican, como ya declara la escritura. Los ids coinciden con `ART`, los enlaces llevan `<!-- etapa 6 -->` y el ancla es explícita. El frontmatter le toca a la última fase de la pieza.
- **G2:** EJ-N2.15 es AC, tiene `SALIDA.md` y su revisión. El entorno está declarado (SDK, imagen con digest y `dotnet-ef`). Las versiones están fijas, salvo H8. Los ILUSTRATIVOS están marcados. No hay fuentes privadas, hosts ni datos reales. Las afirmaciones están ancladas, salvo H1 y H5.
- **G4** (lectura crítica, umbral PROPUESTA, PP-2; no aprueba ni rechaza): la tabla de consulta no tiene un concepto oculto; sólo H12 roza G4.
