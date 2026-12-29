# G6-EMB · Refutación del diseño

Sáb 2026-12-12 15:17 (-03). El diseño no se tocó.

**Qué se leyó.** `Diseno.md` y `Fuentes.md` enteros. `AIL` de `origin/main` de Lab-Documentos (`9572a63`; la §8.8 entró en `20553d2`, 1.3.0; no hizo falta buscar PR): L1638-L1835 y L3034-L3047. `U4` (`U-N12.4.md`), `00-Como-Leer.md` §0.3, el temario, `VIS` (`Visibilidad-Fuentes.md`), la LG-06 y EJ-N12.25; `Ejemplos/06-Capa-IA/README.md` no existe (el índice es `Ejemplos/README.md`). En la web, hoy: Anthropic, Qdrant, `QdrantCollection.cs` de CommunityToolkit/AI (`main`), nuget.org y Docker Hub.

**Resultado: 0 P0, 9 P1, 7 P2.** Resiste en fidelidad, ids y lo privado; no en el ejemplo (§4) ni en el póster (§6).

## Lo que resistió

- **Fidelidad.** Las líneas de `AIL` citadas dicen lo que el diseño dice (L1672, L1678, L1755-L1765, L1830, L3037-L3043, L4449). La cita de Anthropic es literal (platform.claude.com/docs/en/build-with-claude/embeddings): «Anthropic does not offer its own embedding model. One embeddings provider with a wide variety of models and capabilities is Voyage AI by MongoDB», y «you should assess a variety of embeddings vendors». «Nombra» es el verbo; Voyage queda SIN VERIFICAR.
- **Ids y cuentas.** T-N12.4.4, T-N12.4.5 y EJ-N12.27 están libres en `RG/` y en las bitácoras. El temario da 98 unidades, 342 temas y 33 en la guía 6; la LG-06 está en 2.2, con «33 temas · 27 ejemplos».
- **Público y privado.** Ningún proyecto ni repositorio privado nombrado; Lab-Documentos es público (`VIS`, tabla). EJ-N12.25 trae el perfil `descarga` y su gateway pasa `/api/`.

## P1

1. **El conector no está justificado (punto 5).** La tabla de §4 sigue en [F?] con `Fuentes.md` ya escrito, y la regla «Qdrant, si [F?2] y [F?6] lo confirman» se cumple en la letra y no en el fondo. La híbrida del conector de Qdrant es un filtro por palabra sin orden (`Match { Text = keyword }`, `QdrantCollection.cs` L706) más `Fusion.Rrf` por omisión (L717), y Qdrant dice «k is a constant (set to 2 by default)» y «zero-based rank positions» (qdrant.tech/documentation/concepts/hybrid-queries). Es lo contrario de T-N12.4.5: 1/(60 + puesto) y una lista que «ordena, no filtra». El de pgvector usa `RrfConstant = 60` (`Fuentes.md` §5). La ventaja «no toca Npgsql» cae: `CommunityToolkit.VectorData.PgVector` 1.0.2 pide `Npgsql >= 10.0.3`, la fijada en `RG/`. `Fuentes.md` sólo vio etiquetas pg17; existen `pgvector/pgvector:0.8.7-pg18-bookworm` (2026-11-12, 165 MB comprimida) y `1.0.0-pg18`, y `RG/` usa `postgis/postgis:18-3.7`. La imagen `qdrant/qdrant:v1.20.3` pesa 74 MB (amd64).
2. **El criterio «híbrida en el conector» no se ejercita (5).** La nativa «sólo se nombra», y el contrato corre sobre `InMemory`, que no la trae. Falta decir sobre qué arma `BuscadorEnAlmacen` la lista por términos: con una copia en memoria el almacén es decorado; desde el almacén hace falta `IsFullTextIndexed` y `HybridSearchAsync`.
3. **La dimensión (5).** El registro lleva la dimensión en el atributo (1024) y `GeneradorGuionado` da «vectores escritos a mano». Falta decir cómo conviven (relleno, o un generador estable como el `--fake` de `AIL`, L1781) y qué pasa con la colección entre el guion y el modelo.
4. **Pendientes sin cerrar (1).** `Fuentes.md` no resuelve [F?3] (BM25), [F?4] (Gemini) ni [F?8]: su §7 verifica tres modelos de Ollama y no `qwen3-embedding:0.6b`, el que usa el diseño. [F?1] y [F?7], a medias. «El reordenador con modelo» no tiene fuente en `AIL` ni en `Fuentes.md`: se saca o se cita.
5. **El ejemplo contradice el criterio que enseña (2).** 24 fragmentos que salen de la aplicación piden memoria según ADR-05 (L3039); el bloque 3 de T-N12.4.4 dice «no es elegir por la tecnología que se quiere probar», y §4 elige Qdrant porque «muestra el motor dedicado». Falta la declaración que `AIL` sí hace (L1795).
6. **La medición (2).** El «bueno» de T-N12.4.5 es «la fusión sólo si gana» y R5 dice que con 24 fragmentos no se afirma: el ejemplo no puede aplicar la regla del tema. Falta atarla a las dos líneas base y a la regla pareada de T-N12.4.3 (`U4:L356`; `AIL` L1729). El oro trae no respondibles y el ejemplo sólo recupera: RRF siempre devuelve k. La regla de evidencia de `AIL` (L1761) no está ubicada.
7. **La ficha y la evaluación (2).** La ficha vive en la parte 7 de T-N12.4.3 (`U4:L488-L502`) y ya tiene «Modelo de embeddings», «Almacén» y «Consulta»: las tres filas nuevas las duplican, y §7 no lista esa parte. El objetivo de la unidad crece y su evaluación sigue en «identificación del escalón y su vecino».
8. **`VIS` (3).** No registra las fuentes nuevas (CommunityToolkit/AI, OllamaSharp, Qdrant, pgvector, Anthropic, Voyage, el artículo de RRF), y §7 no lo pide. El cierre de la cohesión registró todo lo externo (`VIS`, notas).
9. **El póster (6).** Al inventario le falta el «en .NET» del título: `IEmbeddingGenerator<string, Embedding<float>>`, `Microsoft.Extensions.VectorData`, `VectorStoreCollection`, los atributos, `SearchAsync` y los conectores. Faltan la fórmula, el puerto propio, la configuración, la cita de Anthropic con URL y fecha, y «cambiar de modelo obliga a reindexar». El pedido no se entiende solo: `AIL` sin expandir, una ruta relativa, «el capítulo» sin nombre, sin id, medidas ni criterio de aceptación, y sin la relación entre la «lámina para la guía 6» y el paso 5 de la LG-06.

## P2

1. **Voyage (2).** D2 se aparta de `00-Como-Leer.md` §0.3 (los adaptadores de Gemini y Claude se compilan, con categoría propia): decir por qué. Ese párrafo necesita su línea de embeddings. `IA__Embeddings__Proveedor` y `__Clave`, con un solo proveedor, no las lee nadie, y `Busqueda__*` queda fuera de `IA__`.
2. **Lo que `AIL` trae y nadie ubica (7).** Las dos maneras de cargar el embedding (L1696); el sentido del puntaje con un conector real (L1711); el antipatrón de `Microsoft.SemanticKernel.Connectors.*` (L1831); la fragmentación por título con tope (L1759), que el corpus usa y nadie enseña; la instrucción de consulta de `qwen3-embedding` (L1785).
3. **Dos numeraciones (1).** Las filas nuevas citan «§8.8» de 1.3.0 junto a filas con § de `19fa5b9`. `AIL` tiene anclas estables (§0.7; `#c8-8`): citarlas, o sacar los § de las filas.
4. **R3.** 16.383 no es un tope: es 10.922 × 1,5 (alto del SVG; `render.sh` exporta a 3.600 de ancho).
5. **Rótulos (4).** LC-00 dice «temario 2.1» y el README raíz, «2.1.3» (L89): no están en §7. Las filas no llevan la marca «(2.2, nuevo)», como T-N12.3.6.
6. **El carril aparte (2).** «La búsqueda no encuentra un código» tiene que bifurcar: un código que es dato (RN99990020) va a T-N12.4.1.
7. **Detalle.** El puesto empieza en 1 (artículo de RRF, `Fuentes.md` §6): decirlo en la prueba. `Fuentes.md` no lista `Microsoft.Extensions.VectorData.Abstractions` 10.11.1 (2026-11-20).

## Pedido al diseñador

Cerrar §4 con `Fuentes.md` y el P1.1 (pgvector en pg18, o Qdrant sólo para la lista por coseno); resolver P1.2 a P1.7; sumar `VIS` a §7; rehacer el inventario y el pedido del póster.
