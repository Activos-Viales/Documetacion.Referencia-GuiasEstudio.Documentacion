# Anexo de mapeos · ejecución (fase 1145, ejecutor)

El capítulo no tiene nada que correr: pide sólo EJ-N2.15, que es de la cadena (despacho 1145: «no se reconstruyen») y ya tiene su salida registrada. Sin turno, sin contenedores, sin volúmenes.

| Ejemplo | Estado | SALIDA.md | Revisión |
| --- | --- | --- | --- |
| EJ-N2.15 (cadena, AC) | corrido y registrado; no se vuelve a correr | `RG/Ejemplos/01-Clean/EJ-N2.15-Anexo-Mapeos/SALIDA.md` (corrida 2026-12-09 02:14:56 a 02:15:35, sdk:10.0.403 y postgis/postgis:18-3.7, digest `sha256:d15ce495…f21269`) | último commit de la carpeta `8c59f1705a4caa032a88613324b2449b1e4d1db6`; HEAD de `construccion/escritura` `883da15`; árbol de la carpeta `33d9763b`; sin cambios locales |

**Vigencia de la salida.** Después de `8c59f17` sólo cambió `Directory.Packages.props` de la raíz, y sólo en comentarios: las versiones (EF Core 10.0.12, Npgsql 10.0.3) son las mismas. La salida sigue valiendo.

**Cotejo de las 13 filas con `ART` §5.1.3.** Las 13 filas de la tabla del anexo (caso y caso vial) tienen su contexto, su migración `…_Inicial` y su paso en la salida (§4), en el mismo orden; la 13, proyección a DTO, es la de `REV` AJ-8 (b). Ninguna fila queda sin compilar: las 13 compilan, migran y corren con las dos combinaciones de P-ENM-D.1 (pasos 7 y 8).

**Lo que la escritura puede tomar de la salida** (medido, no predicho):
- Uno a uno: el índice único existe (`IX_Fichas_TramoId`, 23505). Resuelve el SIN VERIFICAR de `ART` y de `TR` §9.
- Objeto de valor: columnas `Progresiva_InicioKm` y `Progresiva_FinKm`, `numeric(9,3)`. Resuelve el otro SIN VERIFICAR.
- TPT y TPC con `ComplexProperty`: configuran, migran y guardan sin error; la consulta falla, y TPC pierde la progresiva sin avisar (paso 5; despacho, T-N2.7.4).
- Las dos combinaciones de versiones: sólo cambia la versión en el historial de migraciones (paso 8).

**Lo que no muestra (no se afirma en el anexo):** la fila 11 no lee con qué SRID quedó una línea guardada con SRID 0, ni prueba otro tipo en la columna tipada; la fila 1 no prueba el borrado en cascada (sólo que la FK lo declara).

**Aviso a la presidencia.** El despacho nombra el archivo `Anexo-Mapeos.md`; `ART` §6 y `TR` §5 lo llaman `Anexo-Mapeos-EF-Core.md`. Rige el despacho; el nombre publicado queda para la cohesión.
