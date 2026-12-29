# U-N2.7 · ejecución (fase 1145, ola 1 de N2; caps. 15 y 18)

**Nada que correr.** Los dos ejemplos del capítulo (`TR` §3, filas 15 y 18) son de la cadena (despacho 1145: «EJ-N2.7, EJ-N2.14 y EJ-N2.15 son de la cadena»; no se reconstruyen) y ya tienen `SALIDA.md` corrida y en commit. Por §2.2 de la carta 019, un E con salida registrada no se vuelve a correr. Sin turnos, sin contenedores y sin volúmenes en esta fase.

Repo `RG/` en la rama `construccion/escritura`, `git rev-parse HEAD` = `883da154856d08a94bf0050c8223217beecfb762`. Las dos carpetas están limpias en `git status` (medido el 2026-12-09).

| Ejemplo | Cap. | Estado | `SALIDA.md` | Commit de la carpeta | Turno de la corrida |
| --- | --- | --- | --- | --- | --- |
| EJ-N2.14 (estados; relación tramo–bacheos) | 15 y 18 | E de la cadena | `RG/Ejemplos/01-Clean/EJ-N2.14-Seguimiento-Y-Relaciones/SALIDA.md` (2026-12-09 03:28, SDK 10.0.403, PostGIS 18-3.7 `sha256:d15ce495…3f21269`) | `883da15` | 967 (con panel y validaciones, carta 024; `Cadena.3.md`) |
| EJ-N2.15 (anexo de mapeos; herencia TPH, TPT, TPC) | 18 y Anexo | E de la cadena | `RG/Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/SALIDA.md` (2026-12-09 02:14, mismo SDK y digest) | `8c59f17` | 933 base y 934 SDK (`Cadena.3.md`) |

**Lo que la escritura toma de cada salida:**
- EJ-N2.14, paso 4: 8 pruebas `[Category("Base")]` con los estados (Detached → Added → Unchanged con un INSERT; Deleted con DELETE; dos cambios en un solo UPDATE), `Include` con JOIN, la proyección sin seguimiento y tres fallas provocadas (olvidar el `Add`: `SaveChanges` da 0; sin `Include` la navegación queda en null; borrar un tramo con bacheos lo rechaza la base, 23001). Sin la variable de conexión, las 8 quedan `Skipped`.
- EJ-N2.15, «Lo que sirve a quien escribe»: filas 1 (uno a muchos), 5, 6 y 7 (TPH, TPT, TPC) y la falla de T-N2.7.4: con EF Core 10, TPT y TPC con objeto de valor se configuran, migran y guardan sin error; la consulta falla (TPT: `InvalidOperationException: Sequence contains more than one element`; TPC: `NullReferenceException`), y TPC pierde la progresiva sin avisar. Lo medido manda sobre el temario (despacho).

**Fuente de la fila 15 (no es ejemplo a correr):** `DependencyInjection.cs:L13` de EJ-N1.3, en `LAB/Lab-Documentos/Lab-Documentos/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/MyProject/src/Backend/MyProject.Infrastructure/DependencyInjection.cs` (repo público según `VIS`), revisión del repo `19fa5b9b4edd788e3c94485f5fa160e2df16af5d`, último commit del archivo `203ebd7`. La línea 13 es `services.AddDbContext<AppDbContext>(options => options.UseSqlite(connectionString));` (el contexto Scoped por defecto).

**Para la escritura:** EJ-N2.14 es copia de la primera parte de EJ-N2.7 (sin proveedor en Infrastructure, `EnsureCreated`, sin migración); la migración y `AddInfrastructure` llegan con EJ-N3.3. EJ-N1.20 (pide el cierre de U-N2.7) es de la ola 3: «se construye en la ola 3».
