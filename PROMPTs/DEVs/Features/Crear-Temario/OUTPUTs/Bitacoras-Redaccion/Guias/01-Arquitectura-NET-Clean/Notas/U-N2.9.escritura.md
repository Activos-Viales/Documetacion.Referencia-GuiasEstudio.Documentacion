# U-N2.9 · escritura (fase 1145, carta 019 §2.3; PL 0.4)

**Caracteres (`wc -m`):** apertura 7.186; T-N2.9.1 15.971; T-N2.9.2 15.170; T-N2.9.3 17.945; total 56.272 (trazado: 18.000, SIN MEDIR; 3,1×, por el código a mano completo y siete salidas literales, M4 y M5). Voces: V-NET, V-EDM, V-ACA, V-NOV (`TR` §1).

**Lo que PL no resolvió:**
1. El separador «Sección 3 · Contraste» (sección de N2 sin id): PL §2 sólo prevé las partes; seguí `TR` §10, PL 2 (rótulo en negrita, primera línea del archivo). La etapa 6 decide si queda.
2. Un concepto que comparte la pregunta del tema (C-1, «usar EF no alcanza»): le di su propia pregunta, sin el término, en vez de la forma «Pregunta: la de …».
3. Revisión de un ejemplo sin commit: escribí «revisión: SIN FIJAR (el ejemplo todavía no tiene commit)». La presidencia la reemplaza al commitear `RG/`.

**V-NOV marcó:** «¿qué es propagar?» (definido en la primera frase de la parte 2 de T-N2.9.2, como pide `ENM-D` §2, V-NOV 2); «¿por qué queda a medias si no abrí nada?» (bloque nuevo, *autocommit*, con la cita de PostgreSQL); «lote», «materializar», `NpgsqlDataSource`, 23505, procedimiento almacenado, atomicidad: definidos en su primer uso, para el glosario común. SQL básico: declarado «se da por sabido» (deuda del temario).

**Decisiones técnicas que se avisan:**
1. El «cambio de estado del tramo» es completarlo (incompleto → completo), como decidió el ejecutor: la apertura lo explica y marca ILUSTRATIVA la historia, que es de I7 (`Caso-De-Estudio.md` §8).
2. B-1 se enseña con lo medido más la fuente oficial: Npgsql, *Basic Usage*, «it isn't necessary to pass the NpgsqlTransaction…» y «for maximum portability it's recommended…» (https://www.npgsql.org/doc/basic-usage.html, 2026-12-09). Otro proveedor: SIN VERIFICAR.
3. *Autocommit* y atomicidad, con PostgreSQL 18, *Transactions* (https://www.postgresql.org/docs/18/tutorial-transactions.html, 2026-12-09), citas abiertas. La advertencia de `AutoTransactionBehavior.Never` y «share both…» salen de `MS-TX`, abierta el 2026-12-09.
4. Fuentes privadas (`KB-CADM`, `KB-DTN`, `KB-DT`): trasladadas sin nombrarlas. La tensión del servicio se ancla en el `using Npgsql;` del ejemplo; la fila 3 dice sólo «la forma vino de un acceso a datos sobre SQL Server».
5. Las salidas de C y C-1 con código repetido van acortadas con `[…]` y `(…)`, con aviso y remisión a `SALIDA.md`; ningún valor es predicho.
6. `PLAN`, decisión 4, se cita en la parte 2 de T-N2.9.3 como ancla, no en Fuentes (no es pública).
7. La tensión del servicio queda declarada como criterio de esta guía, sin elegir una salida.

**Para la presidencia:** revisión de EJ-N2.17 SIN FIJAR (tres secciones); digest de PostGIS SIN VERIFICAR (no lo cita el capítulo).
