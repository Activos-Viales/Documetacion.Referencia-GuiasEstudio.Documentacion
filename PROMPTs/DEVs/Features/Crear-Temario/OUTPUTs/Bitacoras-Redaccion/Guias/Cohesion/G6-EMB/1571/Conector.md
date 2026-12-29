# 1571 · Conector: prueba aislada (Diseno.md §4)

**Regla que rige: R0.** El conector 1.0.2 y su híbrida andan con `pgvector/pgvector:0.8.7-pg18-bookworm`, con filtro y sin él. No hizo falta reemplazo.

## Qué se corrió (lun 14/12/2026, i9dev, 20:02–20:17)
- Almacén: `pgvector/pgvector:0.8.7-pg18-bookworm` (`sha256:38681dc6eaf5…e39782`, creada 2026-11-12; PostgreSQL 18.7), turno 1926, 1 CPU y 1 GB, red propia `ej-n12-27-conector`, sin puertos al host, datos en tmpfs (sin volumen).
- SDK: `mcr.microsoft.com/dotnet/sdk:10.0.403` (`sha256:212fe4cb7462…e61e`), turno 1927 por `correr-con-turno.sh` (14 min en cola), 2 CPU y 4 GB, `--user`, `HOME=/tmp`: `dotnet restore` y `dotnet run`.
- csproj: `CommunityToolkit.VectorData.PgVector` [1.0.2] y `Microsoft.Extensions.VectorData.Abstractions` [10.8.2] (la menor que pide el nuspec de 1.0.2). Registro: `Clave` int, `Texto` (`IsFullTextIndexed`), `Nivel` (`IsIndexed`), vector de 1024 (coseno, HNSW), seis registros sintéticos sin modelo.
- Uso medido (muestreo de docker stats, ralo): SDK, pico 0,44 CPU y 96 MiB; almacén, 0,3 % CPU y 71 MiB.

Salida (corta):
```
conector: 1.0.2   abstracciones: 10.8.2+0c62cc32…   PostgresCollection`2 hibrida=True   escritos: 6
SearchAsync nivel==1: 1, 2, 3 (sólo nivel 1)
HybridSearchAsync [FL-3] nivel==1: 3 0.032266 · 1 0.016393 · 2 0.016129
HybridSearchAsync [FL-3] sin filtro: 3 0.031778 · 1 0.016393 · 4 0.016129 · 2 · 5 · 6
esperado desde 1: 1/63+1/61=0.032266 1/65+1/61=0.031778 · desde 0: 0.032796 0.032292
indice: ... USING gin (to_tsvector('english'::regconfig, "Texto"))
FIN OK
```

## Las tres respuestas
Código: repo CommunityToolkit/AI, `MEVD/src/PgVector/`, en `e3b9e68abe` (el commit del nuspec de 1.0.2); los cuatro archivos son idénticos en `7e5a53ff76` (Fuentes.md).
1. **¿Acepta el filtro?** Sí. `PostgresCollection.cs:409` recibe `HybridSearchOptions<TRecord>` y `:430` pasa `options.Filter`; `PostgresSqlBuilder.cs:738` y `:753` lo aplican a las dos listas. Salida: con `Nivel == 1` no aparece ningún nivel 2.
2. **¿Puesto desde 1?** Sí. `PostgresSqlBuilder.cs:691` `const int RrfConstant = 60;`; `:734` y `:749` usan `RANK () OVER (...)` (SQL empieza en 1); `:764-765` `1.0 / ($3 + rank)`. Salida: 0.032266 = 1/63+1/61 (desde 0 daría 0.032796).
3. **¿Qué idioma?** `english` por omisión: `PostgresConstants.cs:28` `DefaultFullTextSearchLanguage = "english"`, `PostgresSqlBuilder.cs:729`, y el índice creado lo confirma. Se cambia con `WithFullTextSearchLanguage` (`PostgresPropertyExtensions.cs:31`) sobre la definición del registro, no con el atributo. Para un corpus en español hay que pasar `"spanish"` o declarar el efecto.

## Limpieza
Almacén detenido (`--rm`), red borrada, turnos 1926 y 1927 cerrados como terminados. No queda nada encendido ni creado por esta parte (los contenedores y redes nuevos en el host son de otros). Quedan las imágenes de arriba.
