# G6-EMB · Diseño de la ampliación de la guía 6: embeddings y búsqueda vectorial en .NET

Fase 1570 (D42). **Versión 2**, sáb 2026-12-12 15:26: la síntesis aplicó la refutación (`Refutacion.md`: 0 P0, 9 P1, 7 P2) y cerró los «[F?]» con `Fuentes.md`. La versión 1 quedó en `Diseno.v1.md`. La §8 lista lo que decide la presidencia, y la §9, qué se aplicó y con qué evidencia.

**Qué se leyó.** `AIL` = `Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Dot-Net-Integration-AI-Layer-Guide.md` de Lab-Documentos (repositorio público), versión 1.3.0, revisión `9572a63` (la §8.8 entró en `20553d2`, 2026-12-12 10:17). El clon local está en una revisión anterior, sin la §8.8 nueva: la síntesis bajó el archivo de `9572a63` del repositorio público y abrió cada línea que este diseño cita. De la guía 6: `U-N12.4.md` (`U4`), `00-Como-Leer.md` §0.3 y §0.4, el temario, `Visibilidad-Fuentes.md` (`VIS`) y la LG-06. `RG/` es el repositorio de las guías; se leyó y no se tocó.

## 1. La brecha

**Lo que la guía 6 ya enseña (T-N12.4.3, `U4:L320-L513`).**
- El embedding y su contrato `IEmbeddingGenerator<string, Embedding<float>>`, con un modelo dedicado que no es el de chat; «se indexa y se consulta con el mismo modelo» (`U4:L338`).
- Recuperar k fragmentos y armar el contexto con `[Fuente: <id>]` (`U4:L340-L344`); la cita validada en código, «una garantía, no una tasa» (`U4:L346-L350`).
- Medir la recuperación sola, con tasa de acierto en k y MRR frente a dos líneas base (`U4:L352-L356`).
- Dos ejemplos de referencia: EJ-N12.6 (coseno a mano, sin almacén) y EJ-N12.7 (índice en memoria con generador).
- La ficha de la recuperación (parte 7, `U4:L488-L502`) ya tiene las filas «Modelo de embeddings», «Almacén» y «Consulta», que ningún tema desarrolla, y la tabla de los ADR manda «ADR-05 Almacén vectorial» a T-N12.4.3, que no lo trata.

**Lo que no enseña:** quién da los vectores cuando el proveedor del chat no los ofrece; `Microsoft.Extensions.VectorData`; memoria o almacén; la búsqueda híbrida y RRF.

**Lo que trae `AIL` 1.3.0.**

| Qué | Dónde | Nuevo en 1.3.0 |
| --- | --- | --- |
| Un proveedor puede no tener embeddings: «Anthropic does not offer its own embedding model»; nombra a Voyage AI y pide evaluar varios. «Un modelo por función»; en la nube, dos destinos de los datos | §8.1, L1678; REF-234 | sí |
| `VectorStore`, `VectorStoreCollection<TKey, TRecord>`, los tres atributos, las dos maneras de cargar el embedding, el sentido del puntaje, los conectores `CommunityToolkit.VectorData.*`, `InMemory` sólo para prototipos, híbrida sólo donde la base la soporta | §8.3, L1694-L1713 | no (la guía 6 no lo usó) |
| Vectores en memoria, a mano, en producción: cinco decisiones (fragmentos por título con tope; filtro por rol antes; términos y coseno por RRF, 1/(k + puesto) con k = 60, y qué cuenta como evidencia; caché por SHA-256 de modelo y texto; sólo términos si no hay modelo) y lo que cuesta | §8.8, L1755-L1765 (ancla `c8-8`) | sí |
| ADR-05: alternativa (e) y cinco criterios para elegir entre memoria y almacén (origen, tamaño, instancias, híbrida, permisos) | §14.6, L3037-L3043 | sí |

**Lo que `AIL` no trae.** Un ejemplo de híbrida ni de conector real: hace falta un ejemplo propio (§4).

## 2. Las filas del temario

Ids libres: `T-N12.4.4`, `T-N12.4.5` y `EJ-N12.27` (comprobado por el diseño y por la refutación). Las unidades siguen en 98; los temas pasan de 342 a 344, y los de la guía 6, de 33 a 35.

Filas nuevas, después de L421, con la marca de fila nueva que ya usa T-N12.3.6 (L418):

```markdown
| [T-N12.4.4](../Guias/06-Capa-IA/Capa-IA.md#t-n12-4-4) Dos modelos y un almacén (2.2, nuevo) | Un modelo por función: el de chat redacta y el de embeddings da los vectores, a veces de otro proveedor; los vectores viven en memoria, a mano, o en un almacén detrás de `Microsoft.Extensions.VectorData` y su conector (`AIL` 1.3.0: §8.1, §8.3 y §8.8, ancla `c8-8`; ADR-05) · no es pedirle los vectores al modelo de chat | ¿Qué modelo da los vectores, y dónde quedan guardados? |
| [T-N12.4.5](../Guias/06-Capa-IA/Capa-IA.md#t-n12-4-5) Búsqueda híbrida con RRF (2.2, nuevo) | Dos listas, una por términos y otra por coseno, fusionadas por puesto: cada fragmento suma 1/(60 + puesto) en cada lista, con el puesto contado desde 1; sin modelo de embeddings queda la de términos (`AIL` 1.3.0: §8.8, ancla `c8-8`) · no es promediar puntajes | ¿Qué fragmento se le escapa a la búsqueda por parecido, y cuál a la búsqueda por palabras? |
```

Las filas dicen la versión de `AIL` porque la §8.8 de 1.3.0 no es la §8.8 de la revisión `19fa5b9` que citan las filas viejas (allí es «Aplicación por escenario»); el ancla `c8-8` no cambia de lugar.

Fila de U-N12.4 (L398), tres celdas. **Objetivo:** al actual se le suma «; para la recuperación, decir qué modelo da los vectores, dónde se guardan y cómo se busca». **Evaluación:** «identificación del escalón y su vecino; en el de recuperación, la ficha con el modelo, el almacén y la búsqueda» (decisión D7). **Ejemplos:** «EJ-N12.5 a 12.7; EJ-N12.27 (AC)». La cabecera del temario pasa a 2.2.

## 3. Cada tema

Los dos siguen las siete partes de `00-Como-Leer.md` §0.4: cada bloque de la definición abre con una pregunta sin el término, y la última pregunta guía es «¿Cuándo no aplica?». Cabecera: «Marca PPS: sin fuente en el Plan · Escenarios: E1 · Ejemplos: EJ-N12.27 (AC)»; T-N12.4.4 suma EJ-N12.7 (E). Citan `AIL` 1.3.0 en `9572a63`, y lo dicen en sus fuentes (R2).

### T-N12.4.4 Dos modelos y un almacén

- **1. Resumen.** Separar los dos papeles (redactar y vectorizar) y decidir dónde viven los vectores. Pide la ficha de la recuperación de T-N12.4.3 y Docker.
- **2. Definición,** tres bloques:
  1. «¿Quién convierte el texto en números cuando el proveedor que redacta no ofrece ese servicio?» → un modelo por función, a veces de dos proveedores (`AIL` L1674 y L1678). La cita de Anthropic va literal, con su URL y la fecha de consulta: «Anthropic does not offer its own embedding model. One embeddings provider with a wide variety of models and capabilities is Voyage AI by MongoDB», y a continuación «you should assess a variety of embeddings vendors» (`Fuentes.md` §1). El verbo es «nombra», no «recomienda». Qué no es: pedirle vectores al modelo de chat. Con embeddings en la nube, fragmentos y preguntas salen hacia un segundo servicio (remite a T-N12.7.2).
  2. «¿Dónde quedan los vectores entre una pregunta y la siguiente, y qué pasa al reiniciar?» → en la memoria del proceso, con código propio, o en un almacén: `VectorStore`, `VectorStoreCollection<TKey, TRecord>` y sus tres atributos (L1694). De las dos maneras de cargar el embedding (L1696) se enseña la que precalcula y guarda `ReadOnlyMemory<float>` con el texto en una propiedad aparte; la otra, con el generador dentro del almacén, se nombra con su costo (no se puede leer de vuelta el texto). El puntaje se lee según la función declarada: con `CosineSimilarity`, más alto es más parecido, y una distancia invierte el sentido (L1711). Qué no es: el conector `InMemory`, de prototipos, no es «en memoria a mano» (L1755), y la biblioteca no reemplaza a EF Core (L1694).
  3. «¿Con qué criterios elegís entre la memoria y una base?» → los cinco de ADR-05 (L3039-L3043), con «deja de valer si» (L3047). Qué no es: elegir por la tecnología que se quiere probar. El tema lo aplica sobre su propio ejemplo: 24 fragmentos que salen de la aplicación dan memoria, y el ejemplo lo declara (§4).
- **Se enseña,** con código: el registro con atributos, la dimensión comprobada al arrancar, el cambio de almacén sin tocar el núcleo, «cambiarlo obliga a reindexar» (L3045), que el ejemplo resuelve con una colección por modelo, y la tabla de criterios. El corpus se parte por título con tope (L1759): se dice en una línea y se remite a la fila «Fragmentación» de la ficha.
- **Sólo se nombra:** Voyage AI; `Microsoft.Extensions.DataIngestion`; `CommunityToolkit.VectorData.SqliteVec` (preview, L1713) y `.Qdrant`; `DistributedCachingEmbeddingGenerator` (L1762); Testcontainers; la instrucción de consulta de `qwen3-embedding` (L1785). No se nombran, por falta de fuente abierta: los embeddings de Gemini y de otros proveedores.
- **3. Escenarios.** E1, con el manual de inspección hipotético. CTX-EXISTENTE: la decisión parte del origen del corpus. C1: va al `plan.md` o a la nota técnica.
- **5 y 6.** Preguntas: qué pasa con el índice si cambia el proveedor del chat (nada) y si cambia el modelo de embeddings (se reindexa); 200 fragmentos que salen del código frente a 50.000 que cargan las personas. Malo/bueno: «el modelo de chat para todo» frente a «un modelo por función, cada uno con su variable»; e instalar `Microsoft.SemanticKernel.Connectors.*` «porque lo dice un tutorial» frente a `CommunityToolkit.VectorData.*` (L1831).
- **7. Anexo.** La tabla de los cinco criterios llena para el caso, con su «deja de valer si». La ficha no se duplica: vive en la parte 7 de T-N12.4.3 y allí se amplían dos filas (§7).

### T-N12.4.5 Búsqueda híbrida con RRF

- **1. Resumen.** Combinar una lista por términos con una por coseno, fusionarlas por puesto y decir de la fusión sólo lo que se garantiza o se pudo medir. Pide T-N12.4.4.
- **2. Definición,** cinco bloques:
  1. «¿Qué hacés cuando la pregunta trae un código que el parecido de significado no distingue, o un sinónimo que la coincidencia de palabras no encuentra?» → dos búsquedas sobre los mismos fragmentos. Qué no es: pegar dos resultados; ni un filtro: la lista por términos ordena, no filtra ni cuenta, y un código que es un dato va por el caso de uso (T-N12.4.1).
  2. «¿Cómo juntás dos listas cuyas puntuaciones no están en la misma escala?» → por puesto: cada lista suma 1/(60 + puesto), con el puesto contado desde 1 (L1761; el artículo de Cormack, Clarke y Büttcher, SIGIR 2009: «k = 60 was fixed during a pilot investigation», `Fuentes.md` §6). Qué no es: promediar puntajes; ni suponer que todo motor usa 60: la constante se declara y se lee en la documentación del motor (Qdrant: «k is a constant (set to 2 by default)», con puestos desde cero). En el texto, «k» queda para los k primeros, y el 60 se llama «la constante de RRF».
  3. «¿Qué devuelve la búsqueda cuando nada del corpus contesta?» → la fusión siempre tiene un primer puesto: antes de fusionar se exige evidencia. «Es evidencia lo que pasa un umbral de coseno o lo que comparte términos» (L1761); sin evidencia, la búsqueda devuelve vacío y el «No sé» es el camino previsto de T-N12.4.3. Qué no es: un umbral sobre el puntaje fusionado, que es ordinal.
  4. «¿Qué contesta la búsqueda si el servicio que da los vectores no responde?» → sigue por términos (L1763, L1830). Qué no es: fallar.
  5. «¿En qué momento se aplica el permiso de quien pregunta?» → antes de puntuar, en las dos listas (L1760; en un almacén, en el `Filter`, L3043). Qué no es: filtrar los k primeros.
- **Se enseña:** la lista por términos (su normalización, como criterio de la guía), la evidencia, la fusión y la medición. **Sólo se nombra:** la híbrida del conector (`IKeywordHybridSearchable<TRecord>` y `HybridSearchAsync`, que piden un campo con `IsFullTextIndexed`; `Fuentes.md` §4) y la caché por hash de modelo y texto (L1762). **Salen del diseño** por falta de fuente: BM25 y el reordenador con modelo.
- **La medición** continúa la de T-N12.4.3 y no inventa una regla: términos, coseno y fusión contra el mismo conjunto de oro, con tasa de acierto en k y MRR, frente al azar; la lista por términos es la línea base léxica de T-N12.4.3, ahora parte de la búsqueda. Una ventaja se afirma sólo con la regla pareada, sobre las mismas preguntas (`AIL` L1729). Se desagrega por tipo de pregunta (de término y de significado). Las no respondibles se cuentan aparte, como vacíos correctos, y nunca solas: una búsqueda que siempre devuelve vacío las acierta todas.
- **3 a 7.** E1: «¿Qué dice el manual sobre la fisura FL-3?» (ILUSTRATIVO) la gana la lista por términos; «grietas a lo largo de la calzada», la del coseno. Malo/bueno: «híbrida porque es mejor» frente a «se adopta por lo que garantiza (el código exacto entra en los k primeros; sin modelo sigue por términos), y de la calidad se dice lo que la regla pareada permite: si no alcanza, "no se pudo afirmar"». Parte 7: la planilla de las tres mediciones. La ficha amplía su fila «Consulta» en T-N12.4.3 (§7).

### Lo que se mantiene

- **El dato exacto se consulta (T-N12.4.1).** «¿Qué bacheos tiene RN99990020?» sigue yendo por el caso de uso.
- **Las citas validadas en código (T-N12.4.3).** La fusión cambia qué se recupera, no la regla: `Validar` recibe los ids de la lista fusionada de esa pregunta. EJ-N12.27 no genera respuestas.
- **El puerto propio (T-N12.1.2).** El núcleo define `IBuscadorDeFragmentos`; `IEmbeddingGenerator`, `VectorStoreCollection` y el conector quedan en Infrastructure, armados en una raíz como la de EJ-N12.25. Una prueba de arquitectura lo fija.
- **La configuración por variable (T-N12.1.3),** toda bajo el prefijo `IA__` que ya usa la guía: `IA__Embeddings__Endpoint` e `IA__Embeddings__Modelo`; `IA__Busqueda__Almacen` (`memoria` o `pgvector`), `IA__Busqueda__Cadena`, `IA__Busqueda__Fusion` (`codigo` o `conector`) e `IA__Busqueda__UmbralCoseno`. Sin modelo configurado, sólo términos. No hay `Proveedor` ni `Clave` de embeddings: con un solo proveedor que corre, nadie las leería.
- **Garantía y conducta (T-N12.6.1).** La fusión, la evidencia y el filtro previo son garantías, con pruebas sin modelo; qué lista acierta más se mide.

### SIN VERIFICAR

- **Voyage AI:** su ejecución (pide clave); la dimensión por omisión de `voyage-4-nano` (Anthropic y Voyage dicen cosas distintas); un SDK oficial para .NET no se encontró (`Fuentes.md` §2).
- **La híbrida del conector de PostgreSQL:** si `HybridSearchOptions<TRecord>` acepta el filtro, si cuenta el puesto desde 1 y con qué configuración de idioma busca. Lo resuelve la prueba aislada de la 1571 (§4).
- **La lista completa de conectores:** `Fuentes.md` abrió tres (`InMemory`, `Qdrant`, `PgVector`) y Microsoft no publica una tabla de cuáles traen híbrida.
- **Tiempos:** la velocidad del modelo de embeddings en la máquina del lector y la CPU del almacén no se midieron.
- **Dónde deja de alcanzar la memoria** (`AIL`: «no está medido», L1765), el umbral de coseno (sin calibrar) y toda cifra de calidad que la guía no corra.

## 4. El ejemplo

**EJ-N12.27 (AC)**, en `Ejemplos/06-Capa-IA/EJ-N12.27-Almacen-Y-Busqueda-Hibrida/`. Sólo recupera, sin modelo de chat: responder con citas sigue siendo EJ-N12.7.

```text
EJ-N12.27-Almacen-Y-Busqueda-Hibrida.slnx · README.md · SALIDA.md
corpus/manual-de-inspeccion.md   ILUSTRATIVO: unos 24 fragmentos por título con tope, con códigos (FL-3) y nivel
oro/oro.v1.json                  30 preguntas fijadas antes de correr: 12 de término, 12 de significado, 6 no respondibles
almacen/compose.yaml             PostgreSQL con pgvector, etiqueta fija
src/EJ-N12.27.Busqueda/          Application: IBuscadorDeFragmentos, FusionRrf, ListaPorTerminos, Evidencia, Medicion
                                 Infrastructure: RegistroDeFragmento, GeneradorGuionado, BuscadorEnMemoria,
                                 BuscadorEnAlmacen, RaizDeBusqueda
src/EJ-N12.27.Buscar/Program.cs  --guion o con modelo · --almacen · --fusion · --verificar
tests/EJ-N12.27.Busqueda.Tests/  las pruebas
```

**La declaración que abre el README** (como `AIL` L1795 hace con RAG): por los cinco criterios, este corpus (24 fragmentos que salen de la aplicación y cambian con el despliegue) va a memoria, y `BuscadorEnMemoria` es la respuesta del caso. El almacén está para mostrar el cambio de adaptador sin tocar el núcleo y qué cambia cuando el criterio se da vuelta (lo cargan las personas, crece, hay varias instancias); no porque el caso lo pida.

**Paquetes, con versión fija en `RG/Directory.Packages.props`.** Ya fijados: `Microsoft.Extensions.AI` 10.11.0 y `OllamaSharp` 5.5.0. Nuevos: `Microsoft.Extensions.VectorData.Abstractions` (10.11.0 en `AIL` y en `Fuentes.md` §4; la refutación vio 10.11.1 en nuget.org: se fija la menor de la serie 10 que pida el conector, sin subir a 11), `CommunityToolkit.VectorData.InMemory` 1.0.1 y `CommunityToolkit.VectorData.PgVector` 1.0.2, estables (`Fuentes.md` §5).

**El conector: PostgreSQL con pgvector.**

| Criterio | Qdrant | PostgreSQL con pgvector |
| --- | --- | --- |
| Híbrida en el conector | `IKeywordHybridSearchable<TRecord>`; la rama de términos es un filtro (`Match { Text = keyword }`), sin orden, y la fusión es la del motor: constante 2 por omisión y puestos desde cero | `IKeywordHybridSearchable<TRecord>`; texto completo más coseno «using RRF», con `const int RrfConstant = 60` |
| Paquete | `CommunityToolkit.VectorData.Qdrant` 1.0.1, estable | `CommunityToolkit.VectorData.PgVector` 1.0.2, estable |
| Imagen | `qdrant/qdrant:v1.20.3` (74 MB) | `pgvector/pgvector:0.8.7-pg18-bookworm` (2026-11-12, 165 MB comprimida); la `1.0.0` es mayor y tiene cuatro días |
| Choque con `RG/` | un cliente nuevo | pide `Npgsql >= 10.0.3`, la serie que `RG/` ya fija |
| Afinidad con el caso | otro motor | PostgreSQL 18, el motor de la guía 1, en otra imagen |

Fuentes: `Fuentes.md` §5 y §6; las etiquetas de PostgreSQL 18, los tamaños y la dependencia de Npgsql, de la refutación (Docker Hub y nuget.org, 12/12). Gana pgvector porque su fusión usa la constante que el tema enseña, y la de Qdrant es lo contrario del tema (un filtro, con otra constante); además no suma un motor ni un cliente. No se elige por mostrar una tecnología.

**Regla de reemplazo, en orden.** La 1571 empieza por una **prueba aislada** del conector: restaurar, levantar la imagen, crear la colección, escribir, `SearchAsync` con filtro y `HybridSearchAsync`. (1) Si el conector 1.0.2 no anda con la 0.8.7, se prueba `1.0.0-pg18` y se anota su antigüedad. (2) Si la híbrida del conector falla o no acepta el filtro, el conector da la lista por coseno, la fusión queda en el código (`AIL` L3042) y la híbrida del conector queda nombrada y SIN VERIFICAR. (3) Si el conector no corre, Qdrant sólo para la lista por coseno. (4) Si nada corre, el almacén real queda «A CONSTRUIR» y los temas no esperan.

**Sobre qué arma cada buscador sus dos listas.**
- `BuscadorEnMemoria`: todo en el proceso. `ListaPorTerminos`, el coseno a mano, `Evidencia` y `FusionRrf`. Es donde la regla del tema (60, puesto desde 1) es una garantía con prueba.
- `BuscadorEnAlmacen`, con `IA__Busqueda__Fusion=codigo` (por omisión): el almacén guarda los vectores, el texto y el nivel, y da la lista por coseno con `SearchAsync` y el nivel en el `Filter`. La lista por términos sale de un índice en el proceso, armado al arrancar con el texto que el almacén guarda: lo caro (los vectores) persiste, y lo barato se rehace. Si la abstracción no deja listar sin vector, el índice se arma desde el corpus y el README lo dice. Anda con cualquier conector, `InMemory` incluido: el contrato común corre así.
- `BuscadorEnAlmacen`, con `IA__Busqueda__Fusion=conector`: `HybridSearchAsync` sobre el campo `Texto`, que lleva `IsFullTextIndexed`. Si la colección no implementa `IKeywordHybridSearchable<TRecord>` (`InMemory`), falla al arrancar con un mensaje: no degrada en silencio. Sólo corre en la categoría `Almacen`. Su orden puede no coincidir con el del código (el motor ordena el texto completo con su propia función): `SALIDA.md` muestra los dos órdenes, y no se afirma que sean iguales.

**La dimensión y la colección.** `RegistroDeFragmento.Dimensiones = 1024` va en el atributo. `GeneradorGuionado` es un generador estable de 1024 dimensiones, como el `--fake` de `AIL` (L1781): el vector sale del texto por una regla fija, más una tabla corta de sinónimos del guion para que «grietas a lo largo» quede cerca de la fisura longitudinal. Rotulado «NO calidad». Al arrancar se pide un vector de prueba y se compara su largo con la constante: si difiere, no arranca. La colección se llama por modelo y dimensión (`fragmentos_guion_1024`, `fragmentos_qwen3_embedding_0_6b_1024`): los vectores del guion y los del modelo nunca comparten colección, y cambiar de modelo es otra colección, o sea, reindexar.

**Pruebas sin modelo** (`dotnet test --filter "Category!=LLM&Category!=Almacen"`, SDK 10.0.403):
- La fusión, con dos listas dadas y el orden esperado calculado a mano, con el puesto desde 1; una prueba falla si se la cambia por un promedio, y otra, si el puesto empieza en 0.
- Un fragmento que sólo está en la lista por términos entra en los k fusionados; el generador que falla deja la búsqueda por términos.
- Sin evidencia en ninguna lista, la búsqueda devuelve vacío; ningún fragmento sin evidencia entra en la fusión.
- El fragmento de nivel 2 nunca se puntúa para el nivel 1, y la dimensión distinta se rechaza al arrancar.
- El mismo contrato pasa con `BuscadorEnMemoria` y con `BuscadorEnAlmacen` sobre `InMemory` (fusión en el código); pedir la fusión del conector sobre `InMemory` falla al arrancar; el núcleo no referencia `VectorData`.

**Pruebas de la categoría `Almacen`,** contra `almacen/compose.yaml`: el filtro por nivel en `SearchAsync`; un fragmento que sólo coincide por término (FL-3) entra con la híbrida del conector; la dimensión distinta se rechaza. Garantías, no calidad.

**Corrida opcional con el servidor Ollama local.** Con el `servidor-local` de EJ-N12.25: `MODELO=qwen3-embedding:0.6b docker compose --profile descarga up descarga` (su gateway ya pasa `/api/`), y después el programa con `IA__Embeddings__Endpoint` e `IA__Embeddings__Modelo`. Es el modelo que EJ-N12.6 y EJ-N12.7 ya piden. Dimensión 1024 (`AIL` L1672); 639 MB, contexto de 32K y digest `ac6da0dfba84` (ollama.com/library/qwen3-embedding/tags, abierta el 12/12; el mismo digest que `AIL` L4858). Sin la instrucción de consulta, y se declara. Como el ejemplo no usa chat, no hay recarga de modelos. Si no baja, el reemplazo verificado es `bge-m3:567m` (1024 dimensiones, 1,2 GB; `Fuentes.md` §7).

**SALIDA.md,** con la forma de la de EJ-N12.25 (qué se corrió, con imagen, SDK y fecha), paso por paso:
1. Las pruebas sin modelo.
2. El programa con el guion y `--verificar`.
3. La falla provocada (el generador caído: sólo términos) y el almacén real: levantar, indexar y buscar con las dos fusiones, con la etiqueta y el digest de la imagen.
4. La corrida con el modelo de embeddings: su rótulo (modelo, digest, Ollama 0.40.11, fecha), las tres mediciones por tipo de pregunta con la regla pareada, y los vacíos correctos. De una corrida: lo que no se puede afirmar se escribe así. El umbral de coseno va «sin calibrar», con los cosenos del mejor fragmento de las respondibles y de las no respondibles a la vista.
5. «Lo que no se corrió»: Voyage AI y todo proveedor con clave.

## 5. La LG-06

Cambia el **paso 5** (U-N12.4) y el rótulo; la lámina está en 2.2 y pasa a 2.3. Es la «lámina de la guía 6» del pedido: no hay una lámina nueva de la guía, sino la LG-06 extendida con la regla de extensión de la pieza (§3.3: absorber sin mover lo aprobado).
- **Izquierda:** dos temas más, con la línea «qué es · no es» de §2.
- **Centro:** el último peldaño de la escalera, «RAG con citas (fragmentos)», abre una rama de tres preguntas: «¿quién da los vectores?» (modelo de embeddings, no el de chat), «¿dónde quedan?» (memoria a mano | almacén con conector) y «¿cómo se busca?» (términos + coseno → fusión por puesto). Debajo, el artefacto que ya existe: «Ficha de la recuperación», con tres filas ampliadas.
- **Derecha:** un ejemplo ILUSTRATIVO («la fisura FL-3» → términos; «grietas a lo largo» → coseno) y un malo/bueno (promediar puntajes / fusionar por puesto).
- **Rótulo y verificador:** «9 capítulos · 35 temas · 28 ejemplos»; `verificar_lg06.py` pasa de 33 a 35 y acepta como nuevos sólo T-N12.4.4 y T-N12.4.5. El `LEEME.md` suma la 2.3.

## 6. El inventario del póster

Id propuesto: **LG-06E** «Embeddings y búsqueda vectorial en .NET» (la segunda lámina de la guía 6, como LG-05E lo es de la 5). Los nombres van literales. La presidencia de la 1572 lo coteja con el capítulo ya escrito antes de despachar, y cada concepto cita estas secciones para declarar que no deja nada afuera.

**6.1 Los dos modelos (2).**

| Pieza | Nombre literal | Nota |
| --- | --- | --- |
| Modelo de chat | «redacta» | puede ser de otro proveedor |
| Modelo de embeddings | «da los vectores» | el mismo al indexar y al consultar |
| Cita | «Anthropic does not offer its own embedding model.» | platform.claude.com/docs/en/build-with-claude/embeddings, consultada el 2026-12-12; nombra a Voyage AI (SIN VERIFICAR) |

**6.2 Los dos caminos (2), que se juntan en el almacén.**

| Camino | Pasos, en orden | Cuenta |
| --- | --- | --- |
| Indexar | fuente → fragmentos con id, por título con tope → vector de cada fragmento → almacén | 4 |
| Preguntar | pregunta → permiso antes → lista por términos y lista por coseno → evidencia → fusión por puesto → los k primeros con su fuente | 6 |

**6.3 Dónde viven los vectores (4):** memoria, a mano · `InMemory`, de prototipos · la base que ya existe, con su conector · un motor dedicado.

**6.4 Los cinco criterios (5),** de memoria a almacén: Origen · Tamaño · Instancias · Híbrida · Permisos.

**6.5 Las piezas de .NET (14 nombres).**

| Tipo | Nombre literal |
| --- | --- |
| Contrato del generador | `IEmbeddingGenerator<string, Embedding<float>>` |
| Biblioteca del almacén | `Microsoft.Extensions.VectorData` |
| Clases | `VectorStore` · `VectorStoreCollection<TKey, TRecord>` |
| Atributos (3) | `[VectorStoreKey]` · `[VectorStoreData]` · `[VectorStoreVector(1024)]` |
| Búsqueda | `SearchAsync` · `HybridSearchAsync` (sólo donde la base la soporta) |
| Conectores | `CommunityToolkit.VectorData.InMemory` · `CommunityToolkit.VectorData.PgVector` |
| Puerto propio | `IBuscadorDeFragmentos` (el núcleo no conoce el almacén) |
| Configuración | `IA__Embeddings__Modelo` · `IA__Busqueda__Almacen` |

**6.6 La fórmula (1):** puntaje de un fragmento = suma, en cada lista, de 1/(60 + puesto), con el puesto desde 1. «No es promediar puntajes.»

**6.7 Las reglas que fija el código (7):** el mismo modelo indexa y consulta · cambiar de modelo obliga a reindexar · la dimensión se comprueba al arrancar · el permiso va antes de puntuar · sin evidencia, vacío · sin modelo de embeddings, sólo términos · la cita se valida en código, y «No sé» es un camino previsto.

**6.8 Después y alrededor (4):** el contexto con su fuente y el modelo de chat · medir la recuperación sola (tasa de acierto en k y MRR, contra líneas base) · el carril aparte: el dato exacto se consulta · lo que corre (pruebas sin modelo; servidor Ollama local) y lo SIN VERIFICAR (proveedores con clave).

**6.9 Los dos ejemplos (2), ILUSTRATIVOS:** «la fisura FL-3» la encuentra la lista por términos; «grietas a lo largo de la calzada», la del coseno.

El pedido listo para pegar está al final de `Plan-De-Fases.md`.

## 7. La cohesión

- **Marco de referencia:** sin cambios.
- **Glosario,** entradas nuevas: almacén vectorial; búsqueda híbrida; búsqueda por términos; conector (de un almacén vectorial); fusión por rango recíproco (RRF); modelo de embeddings; similitud coseno. «RAG» y «Fragmento» no tienen entrada: conviene sumarlas, con dueño en T-N12.4.3.
- **Rutas de lectura:** RL-3 no cambia. `Preguntas-De-Consulta.md` suma «¿Dónde guardo los vectores?» → T-N12.4.4, y «La búsqueda no encuentra un código», que se bifurca: si el código es un dato (RN99990020), T-N12.4.1; si está dentro de un texto (FL-3 en el manual), T-N12.4.5.
- **Presentación 001:** la agenda no cambia; la versión de proyección del póster entra sólo si el PO la quiere.
- **Dentro de la guía 6:**
  - La apertura de U-N12.4 («Temas», «Qué deja» con cuatro ejemplos y la evaluación de D7) y el cierre de la parte 2 de T-N12.4.3, que hoy salta a U-N12.5 (`U4:L358`).
  - **La parte 7 de T-N12.4.3** (`U4:L488-L509`): la ficha no gana filas; se amplían tres. «Modelo de embeddings» suma «¿De qué proveedor es, y adónde viajan los fragmentos y las preguntas?»; «Almacén», «¿Memoria a mano o almacén con conector, y por cuál de los cinco criterios?»; «Consulta», «¿Una lista o dos? Si son dos, ¿cómo se fusionan y qué queda sin modelo de embeddings?». La lista de verificación suma «Sin modelo de embeddings la búsqueda sigue por términos, y hay una prueba».
  - La tabla de los ADR: ADR-05 → T-N12.4.4.
  - `00-Como-Leer.md` §0.3: `AIL` 1.3.0 en `9572a63` para los temas nuevos, y una línea de embeddings en «Tres proveedores, uno que corre»: los vectores los da el servidor Ollama local; Voyage AI se nombra, sin adaptador (D2).
  - Las cuentas del trazado, `Ejemplos/README.md` y `Directory.Packages.props`.
- **`VIS`:** registra lo externo que entra, con URL y fecha: CommunityToolkit/AI (`7e5a53ff76`), OllamaSharp (5.5.0), pgvector (imagen y CHANGELOG), Qdrant (documentación de la híbrida), Anthropic, Voyage AI, el artículo de RRF (DOI 10.1145/1571941.1572114), las páginas de Microsoft Learn, nuget.org y la biblioteca de Ollama; y la revisión nueva de Lab-Documentos.
- **Rótulos fuera de la guía 6,** que quedan viejos cuando el temario pase a 2.2: LC-00 dice «temario 2.1» y el README raíz, «2.1.3» (L89). Son de la 2.2 entera (D8).
- **CHANGELOG, 2.2:** «**Guía 6:** dos temas nuevos en U-N12.4, T-N12.4.4 (dos modelos y un almacén) y T-N12.4.5 (búsqueda híbrida con RRF), con EJ-N12.27, que corre sin modelo, con un almacén PostgreSQL con pgvector en contenedor y, opcional, contra el servidor Ollama local con un modelo de embeddings. La LG-06 los suma en su paso 5, y el glosario, siete términos. El temario sigue en 98 unidades y pasa a 344 temas.»

## 8. Riesgos y decisiones para la presidencia

- **D1. Ids y títulos:** T-N12.4.4 «Dos modelos y un almacén», T-N12.4.5 «Búsqueda híbrida con RRF», EJ-N12.27; el póster, LG-06E.
- **D2. Voyage AI, sólo nombrado.** Se aparta de `00-Como-Leer.md` §0.3, donde los adaptadores de Gemini y de Claude se compilan con categoría propia, por una razón: para Voyage no se encontró un SDK oficial de .NET (`Fuentes.md` §2), y el adaptador sería un cliente HTTP escrito a mano contra un contrato que la guía no puede correr.
- **D3. El conector: PostgreSQL con pgvector,** con la regla de reemplazo de §4.
- **D4. La ficha no gana filas:** se amplían tres de las que ya tiene, en T-N12.4.3. No hay ADR nuevo.
- **D5. El almacén real,** por compose y categoría `Almacen`. `RG/` ya fija `Testcontainers.PostgreSql` 4.17.0 para otra guía; acá sólo se nombra, para que el lector vea el almacén levantado.
- **D6. La versión del material** para el temario 2.2 (hoy 0.1.0).
- **D7. La evaluación de U-N12.4** suma la ficha, porque el objetivo creció. Toca una celda de la unidad; no hay unidad nueva.
- **D8. LC-00 y el README raíz** dicen «temario 2.1» y «2.1.3». D42 dice que LC-00 no cambia: su contenido no cambia, su rótulo sí, cuando salga la 2.2 entera.
- **D9. El verbo de D42:** «recomienda Voyage AI» pasa a «nombra a Voyage AI y pide evaluar varios», por la cita.
- **R1. El caso real de §8.8** se cita como lo dice `AIL`, «un caso real, anonimizado»; el corpus del ejemplo es inventado.
- **R2. Dos revisiones de `AIL` en la misma guía:** los temas viejos citan `19fa5b9` y los nuevos, `9572a63`, donde las §8.8 a §8.12 viejas pasaron a §8.9 a §8.13. No se reancla lo viejo; cada tema nuevo dice su revisión y las filas del temario dicen «1.3.0» y el ancla.
- **R3. El alto de la LG-06.** Mide 10.922 px a 2.400 de ancho; el PNG de impresión, a 3.600, da 16.383 (× 1,5): no es un tope. El tope conocido es el del recorte, 32.000 px (pieza, §3.5): quedan unos 10.400 px de alto a 2.400 antes de tocarlo. Se mide al componer.
- **R4. El costo de la 1571:** primero la prueba aislada del conector, después la híbrida en memoria con sus pruebas y por último el adaptador del almacén. Si el conector se traba, se aplica la regla de reemplazo y los temas no esperan.
- **R5. Con 30 preguntas no se va a poder afirmar una ventaja chica:** el ejemplo informa una corrida y lo dice. La lista por términos en castellano (tildes, plurales, palabras vacías) es criterio de la guía, y el texto completo del motor puede dar otro orden.

**Los «[F?]» de la versión 1, cerrados.**

| Pendiente | Cómo queda |
| --- | --- |
| [F?1] lista de conectores | Tres abiertos en el código (`Fuentes.md` §5); la lista completa, SIN VERIFICAR |
| [F?2] quién trae la híbrida | `Qdrant` y `PgVector` sí, `InMemory` no; `HybridSearchAsync` e `IsFullTextIndexed` (`Fuentes.md` §4 y §5). El filtro en sus opciones, SIN VERIFICAR: `Fuentes.md` no lo abrió |
| [F?3] BM25 | Sin fuente en `Fuentes.md`: sale del tema |
| [F?4] embeddings de Gemini | Sin fuente en `Fuentes.md`: no se nombran |
| [F?5] la cita de Anthropic | Literal, con URL (`Fuentes.md` §1); «nombra», no «recomienda» |
| [F?6] el paquete del conector | `CommunityToolkit.VectorData.PgVector` 1.0.2, estable (`Fuentes.md` §5) |
| [F?7] la imagen | `pgvector/pgvector:0.8.7-pg18-bookworm`, 165 MB (refutación, Docker Hub); digest y CPU, al bajarla en la 1571 |
| [F?8] `qwen3-embedding:0.6b` | 639 MB, digest `ac6da0dfba84` (ollama.com, abierta por la síntesis; coincide con `AIL` L4858) |

## 9. Qué se aplicó de la refutación

Los nueve P1 se aplicaron; ninguno se rechazó. Los siete P2 también.

| Hallazgo | Qué cambió | Evidencia que abrió la síntesis |
| --- | --- | --- |
| P1.1 el conector | §4: pgvector en PostgreSQL 18, tabla cerrada, regla de reemplazo | `Fuentes.md` §5 y §6 (`RrfConstant = 60`; Qdrant, 2 y puestos desde cero); `RG/` usa `postgis/postgis:18-3.7` y fija Npgsql 10.0.3 |
| P1.2 la híbrida no se ejercitaba | §4: dos fusiones declaradas en `BuscadorEnAlmacen`, y de dónde sale cada lista | `Fuentes.md` §4 y §5 (`InMemory`, sin híbrida) |
| P1.3 la dimensión | §4: generador estable de 1024, comprobación al arrancar, una colección por modelo | `AIL` L1781 y L3045 |
| P1.4 pendientes | La tabla de arriba; BM25, Gemini y el reordenador salen | `Fuentes.md` entero; ollama.com para [F?8] |
| P1.5 el ejemplo contra su criterio | §4: la declaración del README; §3: el tema la usa | `AIL` L1795 y L3039 |
| P1.6 la medición | §3: la medición atada a T-N12.4.3 y a la regla pareada; el bloque de la evidencia; los vacíos correctos | `AIL` L1729 y L1761; `U4:L352-L356` |
| P1.7 la ficha y la evaluación | §3 y §7: tres filas ampliadas en T-N12.4.3; D7 | `U4:L488-L502` |
| P1.8 `VIS` | §7 | `VIS`, tabla y notas |
| P1.9 el póster | §6: inventario en tablas con cuentas, id y piezas de .NET; el pedido, en `Plan-De-Fases.md` | La pieza, §2.2 (paso 0), §3.5 y §5.1 |
| P2.1 Voyage y variables | D2 con su motivo; línea en §0.3; todo bajo `IA__`, sin `Proveedor` ni `Clave` | `00-Como-Leer.md` §0.3; EJ-N12.25 (`IA__Proveedor`, `IA__Endpoint`, `IA__Modelo`, `IA__Clave`) |
| P2.2 lo que `AIL` trae | §3: las dos cargas, el sentido del puntaje, el antipatrón, la fragmentación y la instrucción de consulta | `AIL` L1696, L1711, L1831, L1759, L1785 |
| P2.3 dos numeraciones | §2: «1.3.0» y el ancla `c8-8` en las filas | `AIL` L1752 |
| P2.4 el alto | R3 rehecho | `LEEME.md` de la LG-06 (10.922 px) y `render.sh` (3.600) |
| P2.5 rótulos | §2 (marca «2.2, nuevo») y D8 | Temario L418; `LC-00.def.json` |
| P2.6 el carril aparte | §7: la pregunta se bifurca | — |
| P2.7 detalle | El puesto desde 1 en la fila, el tema y la prueba; la versión de las abstracciones | `Fuentes.md` §6 |
