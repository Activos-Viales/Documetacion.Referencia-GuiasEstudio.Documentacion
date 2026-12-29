# Cadena, eslabón 1 (retrabajo de la 1202, carta 021): EJ-N1.11 → 1.12 → 1.13

**Hecho** (sin commit; SDK 10.0.403; turnos 925 a 927, 04:52 a 04:54 UTC; recaptura con el panel y las validaciones de la carta 024: turno 967, 06:26 a 06:27 UTC):
- **EJ-N1.11:** cinco proyectos (Domain, Application, Infrastructure, Contracts, WebAPI), el panel (Panel → Contracts, como en `f741df5`) y cuatro de pruebas, una por capa (Domain, Application, Infrastructure, WebAPI; esta cubre Contracts y `/capas`). 5/5. Fallas: CS0234, MSB4006 y Domain→Contracts, que compila y la prueba de Domain pone en rojo.
- **EJ-N1.12** = copia + Tramo, CodigoDeTramo, Superficie, DomainException, ITramoRepository (Domain), y la precisión 9,3 de las progresivas. 25/25. Falla: CS0200 y CS1729.
- **EJ-N1.13** = copia + AltaDeTramo, `IConsultaDeRutas` (H4) e `IUnidadDeTrabajo` (H7) en Application. El handler confirma una vez. 32/32. Rojo 1/8 sin la regla del código repetido.
- **Raíz (H9):** Test.Sdk 17.14.0, NUnit3TestAdapter 5.0.0 (las del laboratorio; vigentes 18.13.0 y 6.4.0) y Relational 10.0.12, con URL de nuget.org y fecha. `.config/dotnet-tools.json` con dotnet-ef 10.0.12. Sin props anidados en 1.11 a 1.13.
- **H10:** los 27 proyectos en `Ejemplos.sln` (build 0/0, 42 pruebas) y tres filas en el catálogo. **H11:** barrido de mis carpetas limpio. Datos de `CDE` (HC-2, §3.1).

**Para el eslabón 2:**
- Copiar `EJ-N1.13-Alta-De-Tramo/` sin bin ni obj, renombrar `EJ-N1.13.` → `EJ-N2.7.` en carpetas, archivos y contenido, y rehacer el `.slnx`.
- Infrastructure implementa `ITramoRepository` (prepara), `IConsultaDeRutas` (`Rutas.AnyAsync`) e `IUnidadDeTrabajo` (`SaveChangesAsync`). Zona y Ruta van en el mismo `Domain`.
- La API (EJ-N3.3) ya no confirma: `DomainException` → 422 cubre la ruta inexistente.
- Las pruebas de capa filtran `Tramos.*`, y la de Domain sólo admite `System.*`: EF en Domain la pone en rojo.
- Paquetes y `dotnet-ef`, de la raíz. Al rehacer EJ-N2.7, 2.14, 2.15 y 3.16 se borran sus `Directory.Packages.props` y `.config/` viejos: hoy duplican filas de la raíz (NU1506 si se compilan; no lo medí).

**Decisiones técnicas que se avisan:**
1. El panel volvió a la cadena (carta 024): va sin cambios en cada paso, de 1.11 a 3.16, y los ejemplos del panel de N4 crecen desde 3.16.
2. La falla sin ciclo es Domain→Contracts, y la detecta una prueba por reflexión (sin paquete nuevo). Límite: sólo ve los ensamblados que el código usa.
3. `ITramoRepository` sigue en Domain, como en el laboratorio; los puertos nuevos van en Application.
4. Datos de prueba del conjunto de `CDE` (RN99990020 de 0 a 12,5; alta RN99990040; RN1234 inexistente).

**Para la presidencia:**
- El `Directory.Packages.props` de la raíz conserva ids P-ENM-D.1, P-ENM-A.3, P-NODE.1 y la palabra «piloto» (H11), de la base técnica. No los toqué.
- `CDE` HC-2 dice que el sexto criterio está A CONSTRUIR: ahora EJ-N1.13 lo cumple sin base.
- Del host sólo hice `docker run` con turno.
