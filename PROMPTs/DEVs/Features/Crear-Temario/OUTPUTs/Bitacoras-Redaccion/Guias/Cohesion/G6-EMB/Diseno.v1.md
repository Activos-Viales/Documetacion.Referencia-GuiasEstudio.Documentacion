# G6-EMB · Diseño de la ampliación de la guía 6: embeddings y búsqueda vectorial en .NET

Fase 1570 (D42), sáb 2026-12-12 15:00. Es una propuesta; lo marcado «[F?n]» lo resuelve `Fuentes.md`, y la §8 lista lo que decide la presidencia.

**Qué se leyó.** `AIL` = `Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Dot-Net-Integration-AI-Layer-Guide.md` de Lab-Documentos, en `origin/main` (`9572a63`): la §8.x nueva ya está fusionada, versión 1.3.0, commit `20553d2` (2026-12-12 10:17); no hubo PR que buscar. Rangos: capítulo 8 (L1638-L1832), ADR-05 (L3034-L3047) y las filas citadas de los anexos D y F. De la guía 6: `U-N12.4.md` entero (`U4`), `00-Como-Leer.md` §0.3 y §0.4, el temario (L392-L421), `Visibilidad-Fuentes.md`, la LG-06 (`LEEME.md` y el paso 5 de la definición) y la guía armada por grep. `RG/` es el repositorio de las guías.

## 1. La brecha

**Lo que la guía 6 ya enseña (T-N12.4.3, `U4:L320-L513`).**
- El embedding y su contrato `IEmbeddingGenerator<string, Embedding<float>>`, con un modelo dedicado que no es el de chat; «se indexa y se consulta con el mismo modelo» (`U4:L338`).
- Recuperar k fragmentos y armar el contexto con `[Fuente: <id>]` (`U4:L340-L344`); la cita validada en código, «una garantía, no una tasa» (`U4:L346-L350`, `Validar` en `U4:L390-L404`).
- Medir la recuperación sola, con tasa de acierto en k y MRR frente a dos líneas base (`U4:L352-L356`).
- Dos ejemplos de referencia: EJ-N12.6 (coseno a mano, sin almacén) y EJ-N12.7 (índice en memoria con generador) (`U4:L373-L375`).
- La ficha de la recuperación tiene una fila «Almacén» (`U4:L498`) que ningún tema desarrolla, y la tabla de los ADR manda «ADR-05 Almacén vectorial» a T-N12.4.3 (`RG/Guias/06-Capa-IA/Capa-IA.md:L11556`), que no lo trata.

**Lo que no enseña:** quién da los vectores cuando el proveedor del chat no los ofrece; `Microsoft.Extensions.VectorData` (sólo aparece en las fuentes de T-N12.4.2, `U4:L317`); memoria o almacén; la búsqueda híbrida y RRF (ninguna aparición en `Capa-IA.md`).

**Lo que trae `AIL` 1.3.0 (`20553d2`).**

| Qué | Dónde | Nuevo en 1.3.0 |
| --- | --- | --- |
| Un proveedor puede no tener embeddings: «Anthropic does not offer its own embedding model»; nombra a Voyage AI y pide evaluar varios. «Un modelo por función»; en la nube, dos destinos de los datos | §8.1, L1678; REF-234 (L4449) | sí |
| `VectorStore`, `VectorStoreCollection<TKey, TRecord>`, los tres atributos, los conectores `CommunityToolkit.VectorData.*`, `InMemory` sólo para prototipos, híbrida sólo donde la base la soporta | §8.3, L1692-L1713 | no (la guía 6 no lo usó) |
| Vectores en memoria, a mano, en producción: cinco decisiones (fragmentos por título con tope; filtro por rol antes; términos y coseno por RRF, 1/(k + puesto) con k = 60; caché por SHA-256 de modelo y texto; sólo términos si no hay modelo) y lo que cuesta | §8.8, L1753-L1765 | sí |
| ADR-05: alternativa (e) y cinco criterios para elegir entre memoria y almacén (origen, tamaño, instancias, híbrida, permisos) | §14.6, L3037-L3043 | sí |

**Lo que `AIL` no trae.** Un ejemplo de híbrida o de conector real: 06 y 07 no cambian desde `acfb9bd` (2026-11-02), y `git grep` sobre `origin/main` no encuentra RRF, Qdrant, pgvector ni Testcontainers en `Examples/` ni en `Demos/`. Hace falta un ejemplo propio (§4).

## 2. Las filas del temario

Ids libres: `T-N12.4.4` y `T-N12.4.5` (grep en `RG/`: sólo existen T-N12.4.1 a T-N12.4.3) y `EJ-N12.27` (el mayor es EJ-N12.26). Las unidades siguen en 98 (98 ids `U-N` distintos en el temario); los temas pasan de 342 a 344, y los de la guía 6, de 33 a 35.

Filas nuevas, después de L421, en el formato de la tabla (L404):

```markdown
| [T-N12.4.4](../Guias/06-Capa-IA/Capa-IA.md#t-n12-4-4) Dos modelos y un almacén | Un modelo por función: el de chat redacta y el de embeddings da los vectores, a veces de otro proveedor; los vectores viven en memoria, a mano, o en un almacén detrás de `Microsoft.Extensions.VectorData` y su conector (§8.1, §8.3, §8.8; ADR-05) · no es pedirle los vectores al modelo de chat | ¿Qué modelo da los vectores, y dónde quedan guardados? |
| [T-N12.4.5](../Guias/06-Capa-IA/Capa-IA.md#t-n12-4-5) Búsqueda híbrida con RRF | Dos listas, una por términos y otra por coseno, fusionadas por puesto: cada fragmento suma 1/(60 + puesto) en cada lista; sin modelo de embeddings queda la de términos (§8.8) · no es promediar puntajes | ¿Qué fragmento se le escapa a la búsqueda por parecido, y cuál a la búsqueda por palabras? |
```

Fila de U-N12.4 (L398), dos celdas. **Objetivo:** al actual se le suma «; para la recuperación, decir qué modelo da los vectores, dónde se guardan y cómo se busca». **Ejemplos:** «EJ-N12.5 a 12.7; EJ-N12.27 (AC)». Lo demás no cambia. La cabecera del temario pasa a 2.2.

## 3. Cada tema

Los dos siguen las siete partes de `00-Como-Leer.md` §0.4: cada bloque de la definición abre con una pregunta sin el término, y la última pregunta guía es «¿Cuándo no aplica?». Cabecera: «Marca PPS: sin fuente en el Plan · Escenarios: E1 · Ejemplos: EJ-N12.27 (AC)»; T-N12.4.4 suma EJ-N12.7 (E). Citan `AIL` 1.3.0 en `20553d2` (§8, R2).

### T-N12.4.4 Dos modelos y un almacén

- **1. Resumen.** Separar los dos papeles (redactar y vectorizar) y decidir dónde viven los vectores. Pide la ficha de la recuperación de T-N12.4.3 y Docker.
- **2. Definición,** tres bloques:
  1. «¿Quién convierte el texto en números cuando el proveedor que redacta no ofrece ese servicio?» → un modelo por función, a veces de dos proveedores (`AIL` L1674 y L1678, con la cita literal de REF-234). Qué no es: pedirle vectores al modelo de chat. Con embeddings en la nube, fragmentos y preguntas salen hacia un segundo servicio (remite a T-N12.7.2).
  2. «¿Dónde quedan los vectores entre una pregunta y la siguiente, y qué pasa al reiniciar?» → en la memoria del proceso, con código propio, o en un almacén: `VectorStore`, `VectorStoreCollection<TKey, TRecord>` y sus tres atributos (L1692-L1711). Qué no es: el conector `InMemory`, de prototipos, no es «en memoria a mano» (L1755), y la biblioteca no reemplaza a EF Core (L1694).
  3. «¿Con qué criterios elegís entre la memoria y una base?» → los cinco de ADR-05 (L3039-L3043), con «deja de valer si». Qué no es: elegir por la tecnología que se quiere probar.
- **Se enseña,** con código: el registro con atributos, la dimensión comprobada al arrancar, el cambio de almacén sin tocar el núcleo y la tabla de criterios. **Sólo se nombra:** Voyage AI y los embeddings de otros proveedores, `Microsoft.Extensions.DataIngestion`, `SqliteVec`, `DistributedCachingEmbeddingGenerator` (L1762), Testcontainers y los conectores que no se usan [F?1].
- **3. Escenarios.** E1, con el manual de inspección hipotético. CTX-EXISTENTE: la decisión parte del origen del corpus. C1: va al `plan.md` o a la nota técnica.
- **5 y 6.** Preguntas: qué pasa con el índice si cambia el proveedor del chat; 200 fragmentos que salen del código frente a 50.000 que cargan las personas. Malo/bueno: «el modelo de chat para todo» frente a «un modelo por función, cada uno con su variable».
- **7. Anexo.** La ficha de la recuperación gana dos filas: «Proveedor de embeddings» y «Memoria o almacén».

### T-N12.4.5 Búsqueda híbrida con RRF

- **1. Resumen.** Combinar una lista por términos con una por coseno, fusionarlas por puesto y medir si la fusión ayuda. Pide T-N12.4.4.
- **2. Definición,** cuatro bloques:
  1. «¿Qué hacés cuando la pregunta trae un código que el parecido de significado no distingue, o un sinónimo que la coincidencia de palabras no encuentra?» → dos búsquedas sobre los mismos fragmentos. Qué no es: pegar dos resultados.
  2. «¿Cómo juntás dos listas cuyas puntuaciones no están en la misma escala?» → por puesto: cada lista suma 1/(60 + puesto) (L1761, REF-110). Qué no es: promediar puntajes. En el texto, «k» queda para los k primeros, y el 60 se llama «la constante de RRF».
  3. «¿Qué contesta la búsqueda si el servicio que da los vectores no responde?» → sigue por términos (L1763, L1830). Qué no es: fallar.
  4. «¿En qué momento se aplica el permiso de quien pregunta?» → antes de puntuar, en las dos listas (L1760). Qué no es: filtrar los k primeros.
- **Se enseña:** la lista por términos (su normalización, como criterio de la guía), la fusión y la medición de términos, coseno y fusión contra el mismo oro. **Sólo se nombra:** la híbrida nativa del conector (`IKeywordHybridSearchable` [F?2]), BM25 [F?3], el reordenador con modelo y la caché por hash de modelo y texto (L1762).
- **3 a 7.** E1: «¿Qué dice el manual sobre la fisura FL-3?» (ILUSTRATIVO) la gana la lista por términos; «grietas a lo largo de la calzada», la del coseno. Malo/bueno: «híbrida porque es mejor» frente a «las tres mediciones, y la fusión sólo si gana». La ficha suma la fila «Búsqueda».

### Lo que se mantiene

- **El dato exacto se consulta (T-N12.4.1).** La lista por términos ordena, no filtra ni cuenta: «¿qué bacheos tiene RN99990020?» sigue yendo por el caso de uso. Va en el «qué no es» del bloque 1 de T-N12.4.5.
- **Las citas validadas en código (T-N12.4.3).** La fusión cambia qué se recupera, no la regla: `Validar` recibe los ids de la lista fusionada de esa pregunta. EJ-N12.27 no genera respuestas.
- **El puerto propio (T-N12.1.2).** El núcleo define `IBuscadorDeFragmentos`; `IEmbeddingGenerator`, `VectorStoreCollection` y el conector quedan en Infrastructure, armados en una raíz como la de EJ-N12.25. Una prueba de arquitectura lo fija.
- **La configuración por variable (T-N12.1.3).** Con el prefijo `IA__` que ya usa la guía: `IA__Embeddings__Proveedor`, `__Endpoint`, `__Modelo` y `__Clave`, y `Busqueda__Almacen` con `Busqueda__Endpoint`. Sin modelo configurado, sólo términos.
- **Garantía y conducta (T-N12.6.1).** La fusión y el filtro previo son garantías, con pruebas sin modelo; qué lista acierta más se mide.

### SIN VERIFICAR

Voyage AI (pide clave: se nombra, sin adaptador ni corrida); los embeddings de Gemini y de otros proveedores [F?4]; el verbo sobre Voyage (D42 dice «recomienda», `AIL` dice «nombra»: manda la cita literal [F?5]); dónde deja de alcanzar la memoria (`AIL`: «no está medido», L1765); y toda cifra de calidad que la guía no corra.

## 4. El ejemplo

No alcanza con citar Lab-Documentos (§1). **EJ-N12.27 (AC)**, en `Ejemplos/06-Capa-IA/EJ-N12.27-Almacen-Y-Busqueda-Hibrida/`. Sólo recupera, sin modelo de chat: responder con citas sigue siendo EJ-N12.7.

```text
EJ-N12.27-Almacen-Y-Busqueda-Hibrida.slnx · README.md · SALIDA.md
corpus/manual-de-inspeccion.md   ILUSTRATIVO: unos 24 fragmentos por título, con códigos (FL-3) y nivel
oro/oro.v1.json                  preguntas de significado, de término exacto y no respondibles
almacen/compose.yaml             el conector real, con etiqueta fija
src/EJ-N12.27.Busqueda/          Application: IBuscadorDeFragmentos, FusionRrf, ListaPorTerminos, Medicion
                                 Infrastructure: BuscadorEnMemoria, BuscadorEnAlmacen, RaizDeBusqueda
src/EJ-N12.27.Buscar/Program.cs  --guion o con modelo · --almacen · --verificar
tests/EJ-N12.27.Busqueda.Tests/  GeneradorGuionado.cs y las pruebas
```

**Paquetes, con versión fija en `RG/Directory.Packages.props`.** Ya fijados: `Microsoft.Extensions.AI` 10.11.0 y `OllamaSharp` 5.5.0. Nuevos aquí, a verificar con una restauración: `Microsoft.Extensions.VectorData.Abstractions` 10.11.0 y `CommunityToolkit.VectorData.InMemory` 1.0.1 (las de `AIL`, L4790-L4791). Sin referencia: el paquete del conector [F?6].

**Pruebas sin modelo** (`dotnet test --filter "Category!=LLM&Category!=Almacen"`, SDK 10.0.403):
- `GeneradorGuionado`, un `IEmbeddingGenerator` con vectores escritos a mano por texto: prueba el cableado, «NO calidad».
- La fusión, con dos listas dadas y el orden esperado calculado a mano; una prueba falla si se la cambia por un promedio.
- Un fragmento que sólo está en la lista por términos entra en los k fusionados; el generador que falla deja la búsqueda por términos.
- El fragmento de nivel 2 nunca se puntúa para el nivel 1, y la dimensión distinta se rechaza al arrancar.
- El mismo contrato pasa con `BuscadorEnMemoria` y con `BuscadorEnAlmacen` sobre `InMemory`, y el núcleo no referencia `VectorData`.

**Un conector real, en contenedor** (categoría `Almacen`, contra `almacen/compose.yaml`). Criterios y candidatos:

| Criterio | Qdrant | PostgreSQL con pgvector |
| --- | --- | --- |
| Híbrida en el conector | [F?2] | [F?2] |
| Paquete `CommunityToolkit.VectorData.*`: nombre, versión, GA o preview | [F?6] | [F?6] |
| Imagen con etiqueta fija, tamaño y CPU sola | [F?7] | [F?7] |
| Choque con lo fijado en `RG/` | su cliente, a ver en [F?6] | Npgsql: `RG/` fija 10.0.3 [F?6] |
| Afinidad con el caso | motor dedicado: ADR-05 (b) | la base de la guía 1; si su imagen trae pgvector, [F?7] |

Propuesta: **Qdrant**, si [F?2] y [F?6] lo confirman (muestra el motor dedicado y no toca Npgsql); si no, pgvector. Si ningún conector GA trae híbrida, el conector da la lista por coseno y la fusión queda en el código (`AIL` L3042).

**Corrida opcional con el servidor Ollama local.** Con el `servidor-local` de EJ-N12.25: `MODELO=qwen3-embedding:0.6b docker compose --profile descarga up descarga` (su gateway ya pasa `/api/`), y después el programa con `IA__Embeddings__Endpoint` e `IA__Embeddings__Modelo`. Como el ejemplo no usa chat, no hay recarga con `OLLAMA_MAX_LOADED_MODELS=1`. Dimensión 1024 (`AIL` L1672); el peso de la descarga, [F?8].

**SALIDA.md,** con la forma de la de EJ-N12.25 (qué se corrió, con imagen, SDK y fecha), paso por paso:
1. Las pruebas sin modelo.
2. El programa con el guion y `--verificar`.
3. La falla provocada (el generador caído: sólo términos) y el almacén real: levantar, indexar y buscar, con la etiqueta de la imagen.
4. La corrida con el modelo de embeddings: su rótulo (modelo, digest, Ollama 0.40.11, fecha) y las tres mediciones, de una corrida.
5. «Lo que no se corrió»: Voyage AI y todo proveedor con clave.

## 5. La LG-06

Cambia el **paso 5** (U-N12.4) y el rótulo; la lámina está en 2.2 y pasa a 2.3.
- **Izquierda:** dos temas más, con la línea «qué es · no es» de §2.
- **Centro:** el último peldaño de la escalera, «RAG con citas (fragmentos)», abre una rama de tres preguntas: «¿quién da los vectores?» (modelo de embeddings, no el de chat), «¿dónde quedan?» (memoria a mano | almacén con conector) y «¿cómo se busca?» (términos + coseno → fusión por puesto). Debajo, un segundo artefacto: «Ficha de la recuperación».
- **Derecha:** un ejemplo ILUSTRATIVO («la fisura FL-3» → términos; «grietas a lo largo» → coseno) y un malo/bueno (promediar puntajes / fusionar por puesto).
- **Rótulo y verificador:** «9 capítulos · 35 temas · 28 ejemplos»; `verificar_lg06.py` pasa de 33 a 35 y acepta como nuevos sólo T-N12.4.4 y T-N12.4.5. El `LEEME.md` suma la 2.3.

## 6. El inventario del póster

Conceptos que tiene que mostrar:
1. Dos modelos, chat y embeddings, a veces de dos proveedores.
2. El embedding: texto → vector; el mismo modelo indexa y consulta.
3. La ingesta: fuente → fragmentos con id → vectores → almacén.
4. Dónde viven los vectores: memoria a mano, `InMemory` de prototipo, la base que ya existe o un motor dedicado.
5. Los cinco criterios para elegir.
6. La consulta: pregunta → permiso antes → lista por términos y lista por coseno → fusión por puesto → los k primeros con su fuente.
7. La degradación: sin modelo de embeddings, sólo términos.
8. Después de recuperar: contexto con fuente, modelo de chat, cita validada en código y «No sé».
9. Medir la recuperación sola.
10. El carril aparte: el dato exacto se consulta.
11. Lo que corre (pruebas sin modelo, servidor Ollama local) y lo SIN VERIFICAR.

**Pedido para la fase 1572:**

> **Póster «Embeddings y búsqueda vectorial en .NET».** Tres salidas: póster A2, lámina para la guía 6 y versión de proyección.
> **Quién lo lee:** un desarrollador .NET que ya conectó su aplicación a un modelo de chat y nunca armó una recuperación; lo mira de pie o proyectado, sin la guía abierta.
> **Qué tiene que entender de un vistazo:** que hay dos modelos y no uno; que el texto recorre dos caminos, al indexar y al preguntar, que se juntan en el almacén; que buscar bien combina palabras y parecido; y que el código decide antes (el permiso) y después (la cita).
> **Inventario:** los once conceptos de `Cohesion/G6-EMB/Diseno.md` §6, con los nombres de los dos temas como queden escritos; nada que no esté en el capítulo.
> **Referencia de contenido, no de dibujo:** la figura 8.1 de `AIL` 1.3.0 (ingesta y consulta) y el paso 5 de la LG-06.
> **Límites:** sin proyectos ni repositorios privados; los proveedores con clave, SIN VERIFICAR; los datos, ILUSTRATIVOS; ninguna cifra de calidad.

## 7. La cohesión

- **Marco de referencia:** sin cambios.
- **Glosario,** entradas nuevas: almacén vectorial; búsqueda híbrida; búsqueda por términos; conector (de un almacén vectorial); fusión por rango recíproco (RRF); modelo de embeddings; similitud coseno. «RAG» y «Fragmento» no tienen entrada: conviene sumarlas, con dueño en T-N12.4.3.
- **Rutas de lectura:** RL-3 no cambia. `Preguntas-De-Consulta.md` suma «¿Dónde guardo los vectores?» → T-N12.4.4 y «La búsqueda no encuentra un código» → T-N12.4.5.
- **Presentación 001:** la agenda no cambia; la versión de proyección del póster entra sólo si el PO la quiere.
- **Dentro de la guía 6:**
  - La apertura de U-N12.4 («Temas» y «Qué deja»: cuatro ejemplos) y el cierre de la parte 2 de T-N12.4.3, que hoy salta a U-N12.5 (`U4:L358`).
  - La tabla de los ADR: ADR-05 → T-N12.4.4.
  - `00-Como-Leer.md` §0.3: `AIL` 1.3.0 en `20553d2` para los temas nuevos.
  - Las cuentas del trazado, `Ejemplos/README.md` y `Directory.Packages.props`.
- **CHANGELOG, 2.2:** «**Guía 6:** dos temas nuevos en U-N12.4, T-N12.4.4 (dos modelos y un almacén) y T-N12.4.5 (búsqueda híbrida con RRF), con EJ-N12.27, que corre sin modelo y, opcional, contra el servidor Ollama local con un modelo de embeddings. La LG-06 los suma en su paso 5, y el glosario, siete términos. El temario sigue en 98 unidades y pasa a 344 temas.»

## 8. Riesgos y decisiones para la presidencia

- **D1. Ids y títulos:** T-N12.4.4 «Dos modelos y un almacén», T-N12.4.5 «Búsqueda híbrida con RRF», EJ-N12.27.
- **D2. Voyage AI:** sólo nombrado; un adaptador que compila y no corre cuesta más y no enseña más.
- **D3. El conector:** Qdrant, pendiente de [F?2], [F?6] y [F?7], con la regla de reemplazo de §4.
- **D4. Ficha, no ADR nuevo:** «memoria o almacén» va en la parte 7.
- **D5. El almacén real,** por compose y categoría `Almacen`; Testcontainers sólo se nombra.
- **D6. La versión del material** para el temario 2.2 (hoy 0.1.0).
- **R1. El caso real de §8.8** se cita como lo dice `AIL`, «un caso real, anonimizado»; el corpus del ejemplo es inventado.
- **R2. Dos revisiones de `AIL` en la misma guía:** los temas viejos citan `19fa5b9` con sus líneas, y los nuevos, `20553d2`, donde las §8.8 a §8.12 pasaron a §8.9 a §8.13. Propuesta: no reanclar lo viejo y decir la revisión en cada tema nuevo.
- **R3. El alto de la LG-06:** el PNG de impresión mide 16.383 px, que parece un tope; se mide antes de sumarle alto.
- **R4. El costo de la 1571** (320): primero la híbrida en memoria con sus pruebas, después el conector; si se traba, queda «A CONSTRUIR» y los temas no esperan.
- **R5. La lista por términos en castellano** (tildes, plurales, palabras vacías) es criterio de la guía, y la híbrida del conector puede dar otro orden. Con 24 fragmentos no se afirma que la fusión gane: se informa una corrida.

**Pendientes de `Fuentes.md`:**
- [F?1] La lista vigente de conectores.
- [F?2] Qué conectores traen la híbrida, y con qué interfaz y opciones (filtro incluido).
- [F?3] BM25, como nombre de la búsqueda por términos.
- [F?4] Los embeddings de Gemini y sus condiciones.
- [F?5] La cita literal de Anthropic sobre Voyage AI.
- [F?6] El paquete del conector: nombre, versión y estado.
- [F?7] La imagen: etiqueta fija, tamaño y CPU.
- [F?8] El peso y el digest de `qwen3-embedding:0.6b`.
