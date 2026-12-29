# 1869 · texto · 17/12/2026 07:38 · HECHO

Inicio: `construccion/2.2`, HEAD `c0919ba`, status con 6 `M` (los de 1869/ejemplos). No toqué el repositorio público. Respaldo: g1ef-respaldo/1869/texto/.

**P1 (Revision-Texto), los tres aplicados**
- P1-1 EF1002: `U-N2.7.md:L1272` remite a T-N2.2.2 (`GeometriaTests.cs` L13-L15, comprobado: EF1002 con `ExecuteSqlRawAsync`); con `+` no avisa (EJ-N2.17 SALIDA L246); `FromSqlRaw` interpolado sigue SIN VERIFICAR. Antipatrón `L1412`.
- P1-2: `U-N2.8.md:L997`, paso 6 (L710-L716) antes y 8d (L936-L942) después de la reposición (8c, L867), comprobado en SALIDA.
- P1-3: `Glosario.md:L468`. Cita comprobada en *SQL Queries* (bajada hoy): «the column value is sent via a DbParameter, and is therefore safe».

**P2:** aplicados 3 (`U-N2.7:L1380`), 6 (`U-N2.8:L1121`, «la fila del historial»), 8 (`Glosario:L374`, «`INOUT` u `OUT`»), 9 (`U-N2.8:L1120` y `Tematrio:L772`, marcados como deducción que no se corrió). 7 ya lo resolvió 1869/ejemplos. No aplicados: 1 (largo, alarma de V7, no rojo; con lo sumado, T-N2.7.6 pasa de 28.347 a 29.008 caracteres en la fuente, por debajo de 30.000), 2 (forma (a)-(d) y «Fuentes»: es diseño del tema, y pasar a «**Fuentes.**» se come la fecha), 4 (CHANGELOG, fuera de mis fuentes) y 5 (numeración de la SALIDA de EJ-N2.15, del lado de los ejemplos).

**Ejemplos**
- «Para el texto» de 1869/Ejemplos.md, aplicado: `U-N2.7:L1380`, rojo 1 de 17 en paso 35, `SALIDA.md:L2324-L2328` (L2324 es la línea `Failed`; la nota decía L2325).
- Revision-Ejemplos P2-2: `U-N2.7:L1374`, nueve comprobaciones y una de control. Además «los dos `CALL` intercambiados» pasa a «D-EF sin transacción y D-EF-1 con ella», como dice SALIDA L247. P2-4: es igual al P1-2.
- Fuentes de T-N2.7.6 (`U-N2.7:L1448`): suma «Quinta corrida», L2244-L2361, 2026-12-17.

**Anclas a las SALIDA que cambiaron.** Los cambios de las tres SALIDA no movieron líneas (EJ-N2.15 sólo agrega al final y cambia L1872 en su lugar). Revisé `U-N2.8:L754` (L30), `L1055` (L776-L783) y `U-N2.7:L1374` (L247): siguen valiendo. `Anexo-Mapeos.md` y `Trazado.md` no cambian.

**Para la presidencia**
- CHANGELOG L10, que es público y no está entre mis fuentes. (a) Lo que no es cierto desde 1869: «Ninguna prueba de la fila 14 ve todavía que falte `ExcludeFromMigrations`». Va «la prueba de la función lo ve (EJ-N2.15, paso 35)». (b) P2-4: o se suman a SIN VERIFICAR la forma 2 de P-OUT y la causa de que el *scaffold* no lea el `CHECK`, o la lista no se presenta como cerrada.
- Hay que rearmar P2 y correr V1, V2 y V7.
