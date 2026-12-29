# 1571 · Constructor de la búsqueda en memoria (etiqueta: memoria)

Lun 14/12/2026, 20:00 a 20:35 (-03). Rama `construccion/2.2` comprobada. Sin commit.

## Lo creado (en `RG/Ejemplos/06-Capa-IA/EJ-N12.27-Almacen-Y-Busqueda-Hibrida/`)
- `.slnx`; `corpus/manual-de-inspeccion.md` (ILUSTRATIVO; 23 fichas FL/DF/DS/EX/DR/BQ/SN/PR de nivel 1 y SV de nivel 2; tope 500 de `AIL` §8.8 → 24 fragmentos, PR-5 se parte); `oro/oro.v1.json` (12/12/6, escrito antes de correr, sha256 `8d205a02a123…`).
- `src/EJ-N12.27.Busqueda/`: Application (`IBuscadorDeFragmentos`, `FusionRrf`, `ListaPorTerminos`, `Evidencia`, `Medicion`) e Infrastructure (`RegistroDeFragmento`, `GeneradorGuionado` «NO calidad», `BuscadorEnMemoria`, `CorpusDelManual`, `OpcionesDeBusqueda`, `RaizDeBusqueda`). `src/EJ-N12.27.Buscar/Program.cs`: `--guion`, `--almacen`, `--fusion`, `--verificar`.
- `tests/`: 45 pruebas. `ContratoDelBuscador` es abstracta: el adaptador hereda para `BuscadorEnAlmacen`. La raíz deja `pgvector` como «No arranca» hasta que el adaptador lo sume (rama `default` del switch).
- No escribí README ni SALIDA.md (no estaban en mi parte).

## Versiones (`RG/Directory.Packages.props`, grupo nuevo tras Anthropic)
- `CommunityToolkit.VectorData.InMemory` 1.0.1 (nuget.org, 10/8/2026).
- `Microsoft.Extensions.VectorData.Abstractions` **10.8.2**: los .nuspec de InMemory 1.0.1 y PgVector 1.0.2 (api.nuget.org/v3-flatcontainer) piden `>= 10.8.2` en net10.0; la 10.8.2 se publicó el 7/8/2026. No sube a 11.

## Corrida
SDK `mcr.microsoft.com/dotnet/sdk:10.0.403` (`sha256:212fe4cb74627d5adf9817a4088906ae3edff1bd853bb27565d4b46731efe61e`, ya estaba en el host), 2 CPU, 4 GB, `--user 1000:1000`, `HOME=/tmp`, red propia `ej-n12-27-memoria`; el repo en sólo lectura y copiado dentro del contenedor. Con `correr-con-turno.sh … prioritario 2 4 1`.
- Turno 1930: error CS1061 (faltaba `using Microsoft.Extensions.Configuration` en una prueba). Una corrección.
- Turno 1932 (reintento): `dotnet test --filter "Category!=LLM&Category!=Almacen"` → `Passed! Failed: 0, Passed: 45`.
- Turno 1933: los dos rojos y el programa con `--guion --almacen memoria --fusion codigo --verificar` → `verificar: ok`, código 0. Medición del guion (NO calidad): fusión hit@3 0,67 contra 0,71 de términos y de coseno; la regla pareada no afirma nada; vacíos correctos 0/6.

## Rojos provocados (en la copia del contenedor; el repo no se tocó)
- Fusión cambiada por el promedio de puntajes: 5 en rojo, entre ellas `ElOrden_EsElCalculadoAMano`.
- Puesto desde 0: 2 en rojo, `ElPuesto_EmpiezaEn1` y `LaConstante_EsLaDeRrfYSeDeclara`.

## Limpieza
Red borrada; ningún contenedor ni volumen propio queda (el contenedor nuevo de la lista es de otro dueño). La caché de NuGet quedó en el scratch (`g6emb-tmp/memoria/nuget`). Sin claves; ningún proveedor con clave corrido.
