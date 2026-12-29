# 1571 · Adaptador del almacén (etiqueta: adaptador)

Lun 14/12/2026, 20:10 a 20:31 (-03). Rama `construccion/2.2` comprobada. Sin commit. **Regla R0** (Conector.md).

## Lo sumado (`RG/Ejemplos/06-Capa-IA/EJ-N12.27-…/`)
- `BuscadorEnAlmacen`: con `codigo`, coseno por `SearchAsync` con `Filter = Nivel <= nivel` y `FusionRrf`; el índice por términos sale de `GetAsync(filtro)` (texto guardado, sin vector; no hizo falta el corpus). Pide vectores sólo de lo nuevo o cambiado y borra lo que ya no está. Con `conector`, `HybridSearchAsync` sobre `Texto`; sin `IKeywordHybridSearchable`, no arranca, antes de pedir vectores. A la híbrida se le exige la evidencia de las dos listas.
- `RegistroDeFragmento.Desde/AFragmento`: `Texto` guarda título y cuerpo (`Indexable`), porque la híbrida mira un solo campo y «FL-3» está en el título.
- Raíz: `pgvector` con `PostgresVectorStore` y colección `NombreDeColeccion(modelo)`. Program.cs: el uso nombra `pgvector` y `conector`.
- `almacen/compose.yaml`: `pgvector/pgvector:0.8.7-pg18-bookworm`, `127.0.0.1:${ALMACEN_PUERTO:-}:5432` (sin variable, puerto libre), `ALMACEN_CLAVE` obligatoria, volumen `datos`.
- Pruebas: `ContratoEnAlmacenTests` (contrato sobre InMemory), conector sobre InMemory falla al arrancar, persistencia, ida y vuelta del registro, palabras clave; `AlmacenPgVectorTests` (`Almacen`): filtro por nivel, FL-3 por la híbrida, dimensión 768 rechazada por el adaptador y por la columna.
- `Directory.Packages.props`: `CommunityToolkit.VectorData.PgVector` **1.0.2** (trae Npgsql >= 10.0.3).

## Corridas (SDK 10.0.403 `sha256:212fe4cb…efe61e`, 2 CPU/4 GB, `--user`, `HOME=/tmp`; repo en sólo lectura y copiado)
- T1937: CS1503 (`ICollection<string>` en la híbrida). Una corrección: `string[]`.
- T1939 (reintento): 54/55; mi prueba de persistencia contaba la llamada de la pregunta. Corregida la prueba, no el código.
- Almacén, T1938 (1 CPU/1 GB, override con etiquetas, sin puertos, tmpfs), `pgvector@sha256:38681dc6…e39782`.
- T1940, `Almacen` + programa: `híbrida del conector: FL-3 0.032266 · DS-1 0.016393` (= 1/63+1/61); `--fusion codigo` y `conector`: `verificar: ok`, código 0. Con el guion (NO calidad), t01 da `FL-1, FL-3, DF-2` en el código y `FL-3, FL-1, FL-5` en el conector: no son iguales.
- T1941, totales: sin modelo `Passed 55/55`; `Almacen` `Passed 3/3`.

## Lo que queda
- SIN VERIFICAR: Voyage AI y todo proveedor con clave; la corrida con `qwen3-embedding:0.6b` (otra parte).
- Para SALIDA.md/README: el conector junta las palabras en `plainto_tsquery` (todas a la vez) con `english`; no se cambió el idioma: el efecto se declara.
- README y SALIDA.md no son de esta parte.

## Limpieza
`compose down -v`, red propia borrada, turnos 1937–1941 cerrados (terminado). Antes y después: sin contenedores, volúmenes ni redes nuevas. Clave y env borrados. Respaldo en `g6emb-respaldo/adaptador/`.
