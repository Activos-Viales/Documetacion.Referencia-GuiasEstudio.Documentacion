# G6-EMB: verificación de fuentes (embeddings y búsqueda vectorial en .NET)

Consultadas el 2026-12-12 (15:00 a 15:40, -03). Sólo documentación; no se corrió nada.

## 1. Anthropic: sin modelo propio de embeddings

- https://platform.claude.com/docs/en/build-with-claude/embeddings (docs.anthropic.com redirige acá con un 301): «Anthropic does not offer its own embedding model. One embeddings provider with a wide variety of models and capabilities is Voyage AI by MongoDB.»
- Matiz: no es una recomendación exclusiva: «you should assess a variety of embeddings vendors». Dentro de Voyage: «the recommended models are: voyage-4-large [...] voyage-4-lite [...] voyage-4».

## 2. Voyage AI: modelos vigentes y acceso desde .NET

- Modelos de texto, generación actual (https://docs.voyageai.com/docs/embeddings): `voyage-4-large`, `voyage-4`, `voyage-4-lite`, `voyage-code-4` (contexto 32.000; dimensión por defecto 1024; también 256, 512, 2048), `voyage-finance-2` (1024), `voyage-law-2` (16.000; 1024).
- Discrepancia sobre `voyage-4-nano` (pesos abiertos, Apache 2.0): Anthropic dice «2048 (default), 256, 512, 1024» y Voyage, dimensión por defecto 1024.: SIN VERIFICAR.
- Clientes oficiales (https://www.mongodb.com/docs/voyageai/api-and-clients/): «Python client: official client for ease of use.» y «TypeScript client: official client for TypeScript and JavaScript applications.» La página no nombra C# ni .NET. **SDK oficial para .NET: no encontrado.** Desde .NET queda la API HTTP: `POST https://ai.mongodb.com/v1/embeddings` con claves de Atlas (página de Anthropic) o `POST https://api.voyageai.com/v1/embeddings` (página de Voyage).
- Ejecución: SIN VERIFICAR (pide clave).

## 3. Microsoft.Extensions.AI 10.11.0 e `IEmbeddingGenerator`

- Versión fijada: `Directory.Packages.props` del repositorio de las guías, grupo «Guias 4 y 6 - capa de IA»: `Microsoft.Extensions.AI` 10.11.0 y `OllamaSharp` 5.5.0.
- https://learn.microsoft.com/en-us/dotnet/api/microsoft.extensions.ai.iembeddinggenerator-2 (página para «Microsoft.Extensions.AI.Abstractions v10.11.0»): «public interface IEmbeddingGenerator<in TInput,TEmbedding> : IDisposable, Microsoft.Extensions.AI.IEmbeddingGenerator where TEmbedding : Embedding»; método `GenerateAsync(IEnumerable<TInput>, EmbeddingGenerationOptions, CancellationToken)`.
- https://learn.microsoft.com/en-us/dotnet/ai/iembeddinggenerator: «an `Embedding<float>` exposes a `ReadOnlyMemory<float> Vector { get; }` property».
- nuget.org, `Microsoft.Extensions.AI.Abstractions` 10.11.0: 14/10/2026; la última estable es 11.1.0 (8/12/2026), un salto de versión mayor.
- OllamaSharp 5.5.0 (https://www.nuget.org/packages/OllamaSharp/5.5.0): publicada el 30/9/2026; README: «OllamaSharp is the first full implementation of their `IChatClient` and `IEmbeddingGenerator`». En el código de la etiqueta 5.5.0 (https://raw.githubusercontent.com/awaescher/OllamaSharp/5.5.0/src/OllamaSharp/OllamaApiClient.cs): «public class OllamaApiClient : IOllamaApiClient, IChatClient, IEmbeddingGenerator<string, Embedding<float>>». La última versión es 5.5.2 (5/11/2026).

## 4. Microsoft.Extensions.VectorData.Abstractions

- nuget.org: 10.11.0 (14/10/2026); la última estable es 11.1.0 (8/12/2026); no hay prerelease más nueva.
- El registro (https://learn.microsoft.com/en-us/dotnet/ai/vector-stores/vector-search, 2026-04-08): atributos `[VectorStoreKey]`, `[VectorStoreData(IsIndexed = true)]`, `[VectorStoreData(IsFullTextIndexed = true)]` y `[VectorStoreVector(1536)]` sobre `ReadOnlyMemory<float>`.
- La colección (https://learn.microsoft.com/en-us/dotnet/ai/vector-stores/overview, 2026-12-03): «All providers implement the same VectorStore and VectorStoreCollection<TKey,TRecord> abstract classes».
- La búsqueda por vector: «The SearchAsync method performs a similarity search» (vector-search).
- La búsqueda híbrida: «Only providers for these databases implement the IKeywordHybridSearchable<TRecord> interface.» El método: `HybridSearchAsync<TInput>(TInput, ICollection<String>, Int32, HybridSearchOptions<TRecord>, CancellationToken)` (página del API, v10.11.0). Pide un campo con `IsFullTextIndexed`; `AdditionalProperty` elige cuál, si hay varios. Semantic Kernel (2026-07-27): «Sparse vector based hybrid search is not currently supported.»
- Quién la implementa: no hay tabla de Microsoft; se comprobó en el código (sección 5).

## 5. Conectores

Repositorio de origen (projectUrl en nuget.org): https://github.com/CommunityToolkit/AI, rama main en el commit 7e5a53ff76 (2026-12-08).
- **Memoria**: `CommunityToolkit.VectorData.InMemory` 1.0.1, estable (10/8/2026). `MEVD/src/InMemory/InMemoryCollection.cs`: «public class InMemoryCollection<TKey, TRecord> : VectorStoreCollection<TKey, TRecord>». **Sin búsqueda híbrida.**
- **Qdrant**: `CommunityToolkit.VectorData.Qdrant` 1.0.1, estable (12/10/2026). `QdrantCollection.cs`: «public class QdrantCollection<TKey, TRecord> : VectorStoreCollection<TKey, TRecord>, IKeywordHybridSearchable<TRecord>»; la fusión es `Fusion = Fusion.Rrf`. En el código, la rama de términos es un filtro `Match { Text = keyword }`, sin orden por relevancia. Imagen: `qdrant/qdrant:v1.20.3` (Docker Hub, 2026-12-01, amd64).
- **PostgreSQL con pgvector**: `CommunityToolkit.VectorData.PgVector` 1.0.2, estable (29/10/2026). `PostgresCollection.cs`: «... VectorStoreCollection<TKey, TRecord>, IKeywordHybridSearchable<TRecord>»; `PostgresSqlBuilder.cs`: «combines vector similarity search with full-text keyword search using RRF», con `const int RrfConstant = 60;`. Imágenes: `pgvector/pgvector:0.8.1-pg17` (2026-02-13) y `pgvector/pgvector:1.0.0-pg17` (2026-12-08). La 1.0.0 es mayor y tiene 4 días (CHANGELOG: «1.0.0 (2026-12-08)»).
- La tabla de Microsoft pone para PostgreSQL `Pgvector`/`Pgvector.EntityFrameworkCore`, no este conector.

## 6. RRF

- Origen: Cormack, Clarke y Büttcher, «Reciprocal Rank Fusion outperforms Condorcet and individual rank learning methods», SIGIR 2009, DOI 10.1145/1571941.1572114. PDF del autor: https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf. Fórmula: RRFscore(d ∈ D) = Σ_{r∈R} 1/(k + r(d)), «where k = 60 was fixed during a pilot investigation and not altered during subsequent validation». Rangos desde 1 («a permutation on 1..|D|»).
- La usan los motores:
  - Azure AI Search (https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking, 2026-11-17): «RRF is used when two or more queries execute in parallel, such as hybrid queries»; «`1/(rank + k)` [...] such as 60».
  - Qdrant (https://qdrant.tech/documentation/concepts/hybrid-queries/): «k is a constant (set to 2 by default)» y «Qdrant uses zero-based rank positions». Es otra constante y otra base de rango que las del artículo (R4: no trasladar k=60). Se fija con `"rrf": {"k": 60}` (v1.16.0+).
  - El conector de PostgreSQL usa k = 60 (sección 5).

## 7. Ollama: endpoint y modelos

- Endpoint (https://docs.ollama.com/api/embed): `POST /api/embed`, «Creates vector embeddings representing the input text»; campos `model`, `input` (texto o arreglo), `truncate` (por defecto true) y `dimensions`; la respuesta trae `embeddings`.
- Tres modelos con etiqueta fija (tamaños de las páginas /tags; dimensión de la tarjeta del autor):

| Etiqueta | Tamaño | Contexto | Dimensión (fuente) |
|---|---|---|---|
| `nomic-embed-text:v1.5` | 274MB | 2K | 768: «nomic-embed-text-v1.5 \| 8192 \| 768» (huggingface.co/nomic-ai/nomic-embed-text-v1.5); prefijos `search_query:`/`search_document:` |
| `embeddinggemma:300m` | 622MB (`300m-qat-q8_0`: 338MB) | 2K | «Output embedding dimension size of 768, with smaller options available (512, 256, or 128)» (huggingface.co/google/embeddinggemma-300m); «requires Ollama v0.11.10 or later» |
| `bge-m3:567m` | 1.2GB | 8K | «\| 1024 \| 8192 \| multilingual» (huggingface.co/BAAI/bge-m3) |

- Velocidad en el Ryzen 5 con 16 GB: SIN VERIFICAR (no se midió). Servidor de la guía: 0.40.11 (≥ 0.11.10).

## Tabla de versiones

| Paquete o imagen | Versión | Estable o prerelease | Fuente |
|---|---|---|---|
| Microsoft.Extensions.AI(.Abstractions) | 10.11.0 (fijada); 11.1.0 la última | estable | nuget.org, 2026-12-12 |
| OllamaSharp | 5.5.0 (fijada); 5.5.2 la última | estable | nuget.org/packages/OllamaSharp/5.5.0 |
| Microsoft.Extensions.VectorData.Abstractions | 10.11.0; 11.1.0 la última | estable | nuget.org |
| CommunityToolkit.VectorData.InMemory | 1.0.1 | estable | nuget.org |
| CommunityToolkit.VectorData.Qdrant | 1.0.1 | estable | nuget.org |
| CommunityToolkit.VectorData.PgVector | 1.0.2 | estable | nuget.org |
| Microsoft.SemanticKernel.Connectors.PgVector | 1.74.0-preview | prerelease, deprecado | nuget.org (búsqueda) |
| qdrant/qdrant | v1.20.3 | estable | hub.docker.com |
| pgvector/pgvector | 0.8.1-pg17 / 1.0.0-pg17 | estables (1.0.0 del 2026-12-08) | hub.docker.com; CHANGELOG de pgvector |
| ollama/ollama | 0.40.22 (última); 0.40.11 (guía) | estable | hub.docker.com |
| SDK de Voyage para .NET | no encontrado | — | mongodb.com/docs/voyageai/api-and-clients |
