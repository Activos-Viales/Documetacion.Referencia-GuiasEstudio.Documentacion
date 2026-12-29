# Cadena, eslabón 2 (retrabajo de la 1202, carta 021): EJ-N2.7, primera parte

**Hecho** (SDK 10.0.403; turno 930, 05:02 UTC; recaptura con el panel y las validaciones: turno 967, 06:27 UTC, sobre la carpeta sin la segunda parte):
- `EJ-N2.7-Esquema-Desde-Diccionario/` = copia de EJ-N1.13 (sin bin ni obj, `EJ-N1.13.` → `EJ-N2.7.`) + `Zona` y `Ruta` en el mismo `Domain`; en Infrastructure, EF Core 10.0.12 sin proveedor, `TramosDbContext`, las tres configuraciones y los adaptadores `TramoRepository`, `ConsultaDeRutas : IConsultaDeRutas` (`ExisteAsync` y `DeLaZonaAsync` sin seguimiento) y `UnidadDeTrabajo` (`SaveChangesAsync`). Pruebas: + `ZonaYRutaTests` y `ModeloSinBaseTests`. 43/43 (24, 6, 11, 2); con la carta 024, 54/54 (33, 8, 11, 2). Falla: atributo de EF en `Tramo` → CS0234. Huella de Domain igual (hoy `8350c99d…`, `Skipping target "CoreCompile"`).
- Formatos de `CDE` §4.1 a §4.3 y datos de §3.1. Sin props anidados ni `.config/` propios.
- H10: 10 proyectos más en `Ejemplos.sln` (build 0/0, 85 pruebas) y una fila en el catálogo. H11: barrido de la carpeta, limpio.

**Para el eslabón 3 (EJ-N2.14, EJ-N2.15):**
- Copiar esta carpeta igual que el eslabón 1, pero el `sed` sólo sobre `.csproj` y `.slnx`: en `.cs` cambia comentarios que citan EJ-N1.13 (me pasó en `Tramo.cs` e `ITramoRepository.cs`).
- Contexto: `Tramos.Infrastructure.Persistence.TramosDbContext`, sólo con `DbContextOptions<TramosDbContext>`; para heredar falta un constructor protegido. FK en la sombra `TramoConfiguration.RutaCodigo` (string?, 6, Restrict); `Ruta.ZonaId` obligatoria (Restrict). Sin navegaciones.
- EJ-N2.14, 3.3 y 3.16 referencian el EJ-N2.7 viejo (`Domain.Red`, `DependencyInjection`): no compilan hasta que se rehagan.

**Para el eslabón 4 (segunda parte, en esta misma carpeta):**
- Lo viejo está en `f741df5` (`git show f741df5:Ejemplos/01-Clean/EJ-N2.7-Esquema-Desde-Diccionario/…`): Npgsql, `Relational` directo, `CK_Tramos_Superficie`, `DependencyInjection`, `Ruta.CambiarNombre`, el `Demo` y la migración. La migración se regenera.
- `AddInfrastructure` registra `IConsultaDeRutas` → `ConsultaDeRutas` e `IUnidadDeTrabajo` → `UnidadDeTrabajo`. Paquetes y `dotnet-ef`, de la raíz.
- `SALIDA.md` tiene sólo la primera parte; la segunda se suma debajo, con la orden como la correría el lector.

**Decisiones técnicas que se avisan:**
1. Borré la carpeta vieja (respaldo en `f741df5`): una carpeta es la solución en su paso, y la segunda parte sin proveedor no compila.
2. Los adaptadores van en la primera parte, sin correrlos: compilan sin proveedor, y el cap. 16 pide el código de la lectura.
3. `CK_Tramos_Superficie` espera la segunda parte: necesita `Relational`.

**Para la presidencia:**
- Orden: EJ-N2.14 copia la primera parte, y la segunda llega después a EJ-N2.7. Si EJ-N3.3 copia EJ-N2.14, no trae la migración: decidir de qué copia EJ-N3.3.
- `CodigoDeTramo` y `Superficie` ya citan el diccionario v1 (carta 024).
- Del host, sólo `docker run` con turno.
