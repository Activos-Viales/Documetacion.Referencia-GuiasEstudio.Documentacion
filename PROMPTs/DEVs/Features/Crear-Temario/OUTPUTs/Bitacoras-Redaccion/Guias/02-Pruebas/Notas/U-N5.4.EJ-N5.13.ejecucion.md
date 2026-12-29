Método: ejecutor (carta 019 §2.2; despacho 1221, unidad 2)
Fecha-hora: 2026-12-09T15:1x-03:00
Quién: ejecutor de EJ-N5.13 y de la variante de T-N5.4.3 (fase 1221)

# U-N5.4 · EJ-N5.13 · Ejecución

| Ejemplo | Estado | Salida | Turnos |
|---|---|---|---|
| EJ-N5.13 (AC, compl.) | **corrido**: rojo 19/19 (`pruebas/sin-las-reglas.sql`), verde 19/19 | `RG/Ejemplos/02-Pruebas/EJ-N5.13-Casos-Bloques/SALIDA.md` | 1302 (2 arranques fallidos; 1.er rojo descartado), 1314 (rojo y verde finales) |
| Variante Testcontainers, T-N5.4.3 (P-3) | **corrida**: 1/1 verde, 50 s | `RG/Ejemplos/02-Pruebas/EJ-N5.8-PostGIS-Cuenta-App/SALIDA-Testcontainers.md` | 1309 |

**Para la escritura (parte 4 de T-N5.4.2):**
1. Cinco clases, una por caso: consulta (4 negativas 42501, capa sin la baja, incompleto marcado), técnico (6 negativas 42501, también `DISABLE TRIGGER`: «must be owner»), conviven (corrección firmada `tramos_tecnico`; la app no pisa la línea: 42501), provincia (3 casos 23514, QGIS y app), código repetido por QGIS (2 casos 23505).
2. La escritura de QGIS se simula con `tramos_tecnico` por SQL; las altas del técnico mandan autor `'qgis'` y la base lo reemplaza.
3. El código repetido desde la app lo frena el caso de uso (EJ-N3.15) antes de la base; el índice `IX_Tramos_Codigo` es sobre el código entero, no «dentro de la ruta».
4. Un rojo por el motivo equivocado no cuenta: el 1.er rojo dio 23502 (autor nulo) y 42704 (disparador borrado) en 3 pruebas; se corrigieron prueba y falla y se repitió desde cero. Está en `SALIDA.md`.
5. Tramo incompleto (C5, Bloque 2): entra por la capa (`"Incompleto"`).

**Para T-N5.4.3:** `Testcontainers.PostgreSql` 4.17.0 levantó `postgis/postgis:18-3.7` con los guiones de `db/`; el filtro corre la prueba `[Explicit]` («Explicit run»). Socket montado sólo en ese contenedor (`--rm`). `docker ps -a --filter label=org.testcontainers`: vacío antes; al terminar, sólo Ryuk (`0.14.0`, digest `7c1a8a9a…`); 10 s después, vacío. No hubo que frenar nada.

**Para la presidencia:**
1. `ConTestcontainers/BaseDeUnSoloUsoTests.cs` sigue diciendo «Compilada, sin corrida» (comentario y `[Explicit]`): no lo toqué después de correrlo; es un cambio de texto.
2. De EJ-N5.8 toqué `README.md` y una viñeta de `SALIDA.md` (remiten a `SALIDA-Testcontainers.md`). EJ-N5.13 entra en `Ejemplos.sln` y en el catálogo.
3. Con i9dev cargado (carga 28 de 24), el apagado del servidor temporal pasó de 60 s y otro arranque no llegó en 230 s. El override (fuera de `RG/`) lleva `PGCTLTIMEOUT=600` y `start_period` 600 s; el `compose.yaml` del repo, 180 s.

**Decisiones técnicas (se avisan):** tres variables propias (`ConnectionStrings__TramosPruebas`, `…Tecnico`, `…Consulta`); base como en EJ-N9.5, por ruta; la falla apaga el disparador, no lo borra; caché de NuGet y artefactos fuera de `RG/`.

**Encendido:** nada con `guias-g2b-bloques` ni `guias-g2b-tc`; sin volúmenes ni redes; `org.testcontainers` vacío. Turnos 1302, 1309 y 1314 terminados. `RG/` sin commit.
