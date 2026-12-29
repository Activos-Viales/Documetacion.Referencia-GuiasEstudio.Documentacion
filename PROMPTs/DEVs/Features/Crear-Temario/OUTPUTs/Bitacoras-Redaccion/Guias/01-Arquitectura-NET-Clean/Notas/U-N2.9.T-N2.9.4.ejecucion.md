# U-N2.9 · T-N2.9.4 · ejecución (1398, grupo tn294, 2026-12-10)

**Ejemplo:** EJ-N2.18, AC, `RG/Ejemplos/01-Clean/EJ-N2.18-Niveles-De-Aislamiento/` (consola; `global.json` y `Directory.Packages.props` de `RG/`, sin paquetes nuevos).

**Estado: hecho, en verde a la primera.** Sin correcciones ni reintentos. `SALIDA.md` en la carpeta: órdenes, salida completa, falla provocada, imágenes con digest, fecha (08:48:57-08:51:17 UTC); sin bitácora.

**Qué mide** (dos `DbContext`, `BeginTransactionAsync(IsolationLevel)`, nivel leído en la base):
- `lectura-rc`: «Regular» y luego «Malo» (no repetible); `lectura-rr`: «Regular» las dos veces.
- `cupo-rc`/`cupo-rr`: *write skew*, 12 m² con cupo 10.
- `cupo-ser`: B falla en el `COMMIT` (no en el `INSERT`) con SQLSTATE 40001; el reintento lee 8 m² y no registra. Repetido: igual.

**Para la mesa (no es mío escribirlo):**
- El 40001 de `CommitAsync` llega como `PostgresException`, sin `DbUpdateException`.
- Lecturas con `AsNoTracking`: con seguimiento EF esconde la lectura no repetible.
- U-N2.9 L654 («ninguna unidad del temario enseña los niveles») queda vieja con T-N2.9.4; no la toqué.

**Fuentes abiertas y leídas (van a la parte 7):**
- PostgreSQL 18, *13.2 Transaction Isolation* (https://www.postgresql.org/docs/18/transaction-iso.html): «sees only data committed before the query began» (13.2.1); «only sees data committed before the transaction began» (13.2.2); «(which always return with an SQLSTATE value of '40001')» (13.2.3); tabla 13.1.
- EF Core, *Transactions* (https://learn.microsoft.com/en-us/ef/core/saving/transactions), sin `IsolationLevel`.
- API `BeginTransactionAsync(…, IsolationLevel, …)` (https://learn.microsoft.com/en-us/dotnet/api/microsoft.entityframeworkcore.relationaldatabasefacadeextensions.begintransactionasync?view=efcore-10.0): «Asynchronously starts a new transaction with a given IsolationLevel».

**Turno:** 1525, `prioritario` 2 CPU / 4 GB, en i9dev, `pedir_turno_perfil` (dos `docker run`), sin cola, cerrado `terminado` ~08:51 UTC; etiquetas del turno en `guias-1398-tn294-pg` y `guias-1398-tn294-sdk`. Sin puertos (rango 18700-18799 sin usar), volúmenes ni redes. Borré `bin/`, `obj/`.

**Corridas-Pendientes:** tabla vacía; sumé la fila T-N2.9.4, «hecho, 1398».

`docker ps --filter name=guias-` (al cerrar): `guias-id1-cero-db-1 Up 38 seconds (health: starting)`. Es de otro grupo; no queda nada mío.
