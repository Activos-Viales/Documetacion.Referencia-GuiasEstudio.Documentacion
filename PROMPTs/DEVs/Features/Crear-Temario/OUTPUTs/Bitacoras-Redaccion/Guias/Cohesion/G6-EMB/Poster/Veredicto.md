# LG-06E · Veredicto y especificación

2026-12-15 13:55 · `jurado`. Las «L» son líneas del capítulo (`U-N12.4.md`). C1 = la tabla y su plan de consulta · C2 = el corte por capas · C3 = dos servicios, una trocha.

## 1. Puntajes

| Criterio | C1 | C2 | C3 |
| --- | --- | --- | --- |
| 1 Cobertura | 5 · todo ubicado | 4 · pisos sin fuente | 4 · Voyage como acometida |
| 2 30 segundos | 4 · horquilla | 3 · corte denso | 4 · ojal, carteles largos |
| 3 Legible | 4 · gris sin medir | 4 · rótulos sobre pozos | 3 · doce carteles |
| 4 Fiel | 4 · nueve preguntas | 4 · eje no temporal | 5 · figura 8.1 entera |
| 5 Valor | 4 · su oficio, aviso | 3 · pide rótulos | 3 · mundo ajeno |
| 6 SVG | 5 · cajas y grilla | 4 · poché y cabinas | 4 · ruteo de líneas |
| 7 Nada privado | 5 · cero de 26 | 5 · cero de 26 | 5 · cero de 26 |
| 8 Extensibilidad | 5 · figura y rectángulo | 5 · cimiento y lote | 4 · franjas, dos tipos |
| 9 Los dos caminos | 5 · se tocan en `vector` | 4 · ✕ en subsuelo | 5 · vectores enfrentados |

El 7: lista en memoria (26 términos).

## 2. Elección

**Elección: C1.** Suma 41, contra 36 y 37; en los que no se injertan (5, 2, 8 y 9), 18 contra 15 y 16. Su figura está en la fuente: cada fragmento «es una fila» (L588, elemento 26).

**Injertos** (vueltos a mirar contra el inventario):
1. C3, criterio 2, regla y zona: todo corre de izquierda a derecha, como la figura 8.1 (la pregunta baja al borde derecho de la tabla); y la entrada «viene de la LG-06» en el título, sin la escalera.
2. C3 y C2, criterio 4, regla: «al arrancar o por lote» y «por pedido» bajo cada camino (figura 8.1, no 6.x), y L352 en «se mide».
3. C2, criterio 3, regla: gris y contraste calculados (§4.2) y medidos en el PNG.
4. C3, criterio 5, zona y regla: «la respuesta del caso» en la fila de la memoria (L557), el aviso de Δ5 y la trocha, traducida: la dimensión es de la columna `vector` (R2 y R3).

**Decisiones abiertas.**
- Letra mínima: 11 pt × 300 / 72 = 45,8 → **46 px**; cuerpo, 14 pt = 58 px. Con la altura de x de DejaVu (0,547 em, medida en la fuente), 46 px subtienden 0,2° a 0,61 m; 92, a 1,22; 124, a 1,65. Y 0,2° es el borde de la lectura fluida: «The fluent range extends […] from approximately 0.2° to 2°» (Legge y Bigelow, *Journal of Vision* 11(5):8, 2011, journalofvision.org/content/11/5/8; leído el 2026-12-15 en la copia de legge.dl8.umn.edu; una sola fuente). Títulos de zona y servicios, en T2 o más (de pie); pasos, en T3; detalle, en T4 y T5.
- `BuscadorEnMemoria` entra (6.3.1); el resto de «fuera del inventario», Δ9, Δ10 y el `english` de la híbrida, no.
- La cita: la primera oración, la URL y la fecha 2026-12-14 (Δ3); el verbo, «nombra».
- El cálculo ILUSTRATIVO de L745 entra, sin decimales. Diez preguntas (fila 14); L340 y L346, no, por densidad.
- Cuatro ecos de SQL en gris Mono (`INSERT`, `WHERE`, `TOP k`, `SELECT`): figura, no nombres.
- El paso 4 de Indexar («almacén») es la zona C2 (Δ5). Estado del rótulo: «en revisión»; al aprobarse, «vigente».
- **LG-06 2.3:** sin cambios: lo compuesto sigue `Diseno.md` §5. Se pide la remisión «→ LG-06E» en el paso 5, si entra sin cambiar su alto; si no, va al `LEEME`.

**Rechazos.**
- C1, los dos índices de la tabla: en memoria hay «recorrido lineal» (L552). Van chips: «lee `texto`», «compara `vector`».
- C1, «motor» para los cuatro lugares (sólo 6.3.4 lo es); el corchete de `HybridSearchAsync` (encierra la evidencia) y el marco del puerto (afirma qué contiene): van chips.
- C2, los pasos por piso: la fuente no da capa para «fuente» ni «permiso».
- C3, Voyage AI como acometida (la página sólo lo nombra, L534); las franjas para SIN VERIFICAR y «a medio hacer» (dos tipos, una figura); la escalera de la LG-06 como zona.

## 3. Correspondencias y formas

modelo → servicio (caja pizarra con enchufe) · cita → cartel colgado del servicio · camino → trazo grueso con punta · paso → `op` (rectángulo redondeado blanco, borde de 6 px del color de su camino, T3) · lugar → fila de la lista · encuentro → la tabla, con dos glifos de vector enfrentados · criterio → casilla · nombre de .NET → `chip` (placa Mono T5: lo que va entre acentos graves) · fórmula → panel de la fusión · garantía → escudo · lo de después → `op` fino · medición → ficha punteada · carril aparte → cartel gris con flecha fina · corre → sello lleno · SIN VERIFICAR → sello rayado · ILUSTRATIVO → `ilu` (etiqueta amarilla, cursiva T5) · «qué no es» → `noes` (✕ y gris) · pregunta → `preg` (`-- ` + cursiva verde, Condensed T5).

**Previstos:** otra lista = tercera rama (`R-PLAN`) · otro lugar = fila (`R-LUGAR`) · reordenador = operador entre fusión y k · otro proveedor = otro servicio · a medio hacer = operador a trazos. Gramática: chip < fila < operador < tabla.

## 4. Especificación del póster

**4.1 Lienzo y letra.** 7016 × 4961 px, 300 ppp, margen 80, fondo `#FAF8F3`. PNG de impresión de 7016 y de pantalla de 2400 × 1697 (46 px → 16: con zoom). DejaVu Sans, Condensed y Mono. T0 200 · T1 124 · T2 92 · T3 72 · T4 58 · T5 46 = **mínimo absoluto**. Se ajusta: rectángulos ±10 % y el alto de cada caja. No se ajusta: letra bajo 46, orden de zonas, títulos de zona y servicios bajo T2. Anchos de carácter: sin medir.

**4.2 Paleta** (contraste calculado; se mide en el PNG). Tinta `#1F2328` (14,9). Indexar `#1D3F6E` (9,95; gris 58), continuo. Preguntar `#B5560A` (4,60; gris 106, a 48 del azul), a rayas 40/24. Tabla `#EDEBE6` con borde `#3A3A3A` (tinta 13,3). Chip `#E4E6EA` (tinta 12,6). Servicio `#3B4150` (blanco 10,2). Escudo `#1F2328` (blanco 15,8), con número. Pregunta `#2D6A4F` (6,0; 5,4 en la tabla), con `-- ` y cursiva. «No es» y carril `#5A6170` (5,9), con ✕. ILUSTRATIVO `#FFF4C7`, borde `#9A7400` (tinta 14,3), con rótulo. SIN VERIFICAR: rayas `#E3A33B`, borde a trazos, texto en tinta.

**4.3 Zonas y pasillos** (x · y).

| Zona | Rectángulo | Subzonas |
| --- | --- | --- |
| A · B · E | y 80-440 · 480-1120 · 4700-4881 | B1 cita 80-2250 · B2 embeddings 2370-3770 · B3 regla 3890-5580 · B4 chat 5700-6936 |
| P1 · P2 | y 1120-1180 · x 1800-1960 | los brazos · la flecha a la tabla |
| C1 Indexar | 80-1800 · 1180-3660 | nombre arriba, hasta x 1280; tres `op` en escalera hasta (1800, 3100) |
| C2 | 1960-4180 · 1180-3660 | lugares 1960-3300 · 1480-2360 · criterios 3360-4180 · 1480-2360 · registro 2450-3290 · aviso 3320-3460 |
| barra | 4180-4300 · 2500-3620 | el permiso |
| C3 Preguntar | 4320-6936 · 1180-3660 | carril 4320-4940 · 1200-1420 · pregunta 4320-4940 · 1480-1780 · nombre 5140-6440 · 1180-1740 · rótulo de la barra 4420-4900 y panel 5100-6440 · 1800-2440 · ramas 4360-5160 (coseno y 2500-2860, términos y 2880-3240) · evidencia 5240-5640 · 2500-3620 · fusión 5720-6240 y k 6320-6936 · 2640-3300 · subida 6480-6936 · 1180-2640 |
| D fichas | 80-6936 · 3720-4660 | D1 80-2480 · D2 2540-3980 · D3 4040-5380 · D4 5440-6936 |

Jerarquía: la tabla con un camino por lado; el servicio con dos brazos; las dos ramas y la fusión.

**Reserva:** `R-PLAN` 4360-5160 · 3260-3620 (tercera rama) · `R-LUGAR` 1960-3300 · 2190-2360 (quinta fila) · el último renglón de la leyenda · reubicable: D2.

**4.4 Elementos** (formas en §3; «ad.» = adaptada; «·» separa piezas).

| # | Texto exacto | Fuente | Zona | Forma |
| --- | --- | --- | --- | --- |
| 1 a 3 | Embeddings y búsqueda vectorial en .NET · ¿Qué sabe el modelo? La escalera de conocimiento · guía 6 (Capa de IA) · U-N12.4 · T-N12.4.3 a T-N12.4.5 · viene de la LG-06, paso 5: RAG con citas (fragmentos) (ad.) | pedido, la unidad, LG-06 | A | T0 · T4 · píldora T5 |
| 4, 5 | Anthropic does not offer its own embedding model. · `https://platform.claude.com/docs/en/build-with-claude/embeddings` · consultada el 2026-12-14 · La página nombra a Voyage AI · SIN VERIFICAR (pide clave) | 6.1.3, Δ3, L534 | B1 | cartel, cursiva T4; chip; T5, sello rayado |
| 6 a 8 | Modelo de embeddings · da los vectores · `IEmbeddingGenerator<string, Embedding<float>>` · `IA__Embeddings__Modelo` · en los ejemplos: `qwen3-embedding:0.6b`, servidor Ollama local | 6.1.2, 6.5.1, .13 | B2 | servicio T2 · T3; chips; T5, sello lleno |
| 9 | el mismo modelo (una vez por brazo) | 6.7.1 | B, sobre P1 | T4 |
| 10 | un modelo por función · pueden ser de dos proveedores · No es: pedirle los vectores al modelo de chat | 6.1.4 | B3 | T3 · T5 · noes T4 |
| 11 | Modelo de chat · redacta | 6.1.1 | B4 | servicio T2 · T3 |
| 12, 13 | Indexar · al arrancar o por lote; Preguntar · por pedido | 6.2; fig. 8.1 | C1, C3 | T1 · T4 |
| 14 | Diez preguntas: la línea en negrita del capítulo, entera. L530 (B2) · L334 (C1) · L538 (C2) · L546 (criterios) · L733 (C3) · L767 (con 25) · L755 (en 28) · L749 (en 30) · L739 (panel) · L352 (D2) | capítulo | la dicha | preg |
| 15, 16 | fuente · fragmentos con id, por título con tope · vector de cada fragmento; en P2, el eco `INSERT` | 6.2 | C1 | tres op: 15a, b, c; Mono gris T5 |
| 17, 18 | Donde viven los vectores · `IA__Busqueda__Almacen` = `memoria` o `pgvector` | Δ5, 6.5.14 | C2; cabecera de lugares | T1; chips |
| 19 | memoria, a mano · `BuscadorEnMemoria` · la respuesta del caso | 6.3.1, L557 | fila 1 | T4, chip, tilde |
| 20 | en un almacén: `Microsoft.Extensions.VectorData` · `VectorStore` | 6.5.2, .3 | sobre las filas 2 a 4 | T5, chips |
| 21 | `CommunityToolkit.VectorData.InMemory` · sólo para prototipos · No es «memoria, a mano» | 6.3.2, 6.5.10 | fila 2 | chip, T5, noes |
| 22, 23 | la base que la aplicación ya tiene, con su conector · `CommunityToolkit.VectorData.PgVector`; un motor dedicado | 6.3.3, 6.5.11, 6.3.4 (Δ4) | filas 3 y 4 | T4, chip |
| 24 | Origen · Tamaño · Instancias · Híbrida · Permisos; bajo Origen: Sale de la aplicación y cambia con el despliegue: memoria | 6.4, L701 | criterios | cinco casillas T3, Origen tildada; T5 |
| 25 | permiso antes · `WHERE` · lee `nivel` | 6.2, L586 | rótulo de la barra | T3, chips |
| 26 | `VectorStoreCollection<TKey, TRecord>` · en un almacén; sobre las columnas: `[VectorStoreKey]` · `[VectorStoreData]` · `[VectorStoreVector(Dimensiones, …)]` · recorte · `Dimensiones = 1024`; cabecera: clave · texto · nivel · vector; tres filas sin datos, con un glifo de 8 celdas en `vector`; pie: Cada fragmento es una fila con su clave, su texto, su nivel y su vector | 6.5.4 a .7 (Δ1), L588 | registro | pestaña, chips, grilla T4, T5 |
| 27 | lista por coseno · compara `vector` · `SearchAsync` · aquí se encuentran el vector de la pregunta y el del fragmento (ad.) · grietas a lo largo de la calzada · ILUSTRATIVO | 6.2, 6.5.8, 6.9.2 | rama | op, chips, T5, ilu |
| 28 | lista por términos · lee `texto` · ¿Qué dice el manual sobre la fisura FL-3? · ILUSTRATIVO | 6.2, 6.9.1 | rama, del tamaño de 27 | op, chip, ilu |
| 29 | pregunta; dentro, debajo: `IBuscadorDeFragmentos` · el núcleo define su puerto y no conoce el almacén | 6.2, 6.5.12, L559 | C3 | op; chip, T5 |
| 30, 31 | evidencia; fusión por puesto y, debajo, `HybridSearchAsync` · sólo si el conector la trae | 6.2, 6.5.9 (Δ2) | C3 | op alto; op, chip a trazos, T5 |
| 32, 33 | puntaje de un fragmento = suma, en cada lista, de 1/(60 + puesto), con el puesto desde 1 · 60 = la constante de RRF · No es promediar puntajes. · A = 1/61 · B = 1/63 + 1/62 · B queda delante de A · ILUSTRATIVO | 6.6, Δ6, L745 | panel | T4 · T5 · noes · ilu |
| 34, 35 | los k primeros con su fuente · `TOP k`; en la subida: contexto · `[Fuente: <id>]` · el ejemplo sólo recupera | 6.2, 6.8.1, L788 | C3 | op; op fino, chip, T5 |
| 36 | El dato exacto se consulta · T-N12.4.1 · `SELECT` | 6.8.3 | carril | cartel gris T4 |
| 37, 38 | Lo que fija el código · se prueban sin modelo · R1 el mismo modelo indexa y consulta · R2 cambiar de modelo obliga a reindexar · R3 la dimensión se comprueba al arrancar · R4 el permiso va antes de puntuar · R5 sin evidencia, vacío · R6 sin modelo de embeddings, sólo términos · R7 la cita se valida en código, y «No sé» es un camino previsto | 6.7 | D1 | T2 · T5; siete renglones T4 con escudo; cada escudo, además, en su lugar: R1 en 6 · R2 y R3 en la cabecera `vector` · R4 en la barra · R5 en 30 · R6 en 28 · R7 en 11 |
| 39 | Lo que se mide · tasa de acierto en k · rango recíproco medio (MRR) · contra líneas base: el azar y la búsqueda por palabras compartidas | 6.8.2 | D2 | T2; tres renglones T4 |
| 40, 41 | corre: las pruebas sin modelo · el servidor Ollama local · SIN VERIFICAR: los proveedores con clave (Voyage AI) · los vectores del modelo en el almacén · la fusión del conector con el modelo · los tiempos · el umbral de coseno (sin calibrar) · dónde deja de alcanzar la memoria | 6.8.4, Δ7 | D3 | sellos; T4 y seis renglones T5 |
| 42 | La tabla es la forma de los datos, no una base: los vectores pueden vivir en memoria | Δ5; ad. | aviso | T4 |

**4.5 Conexiones.** Ningún texto cruza una línea y las líneas no se cruzan. K1 Indexar: 15a → 15b → 15c → borde izquierdo del registro; azul, 14 px. K2 Preguntar: de la base de 29 baja recto (x ≈ 4330) al borde derecho de la barra; de ahí a 27 y a 28, a 30, a 31 y a 34; ocre, 14 px. K3 brazos: del pie de 6, por P1, al tope de 15c (x ≈ 1650) y al de 27 (x ≈ 5010); pizarra, 8 px. K4 encuentro: glifo azul en la celda `vector` de la primera fila y glifo ocre en el borde izquierdo de 27, a igual altura, con la barra en medio. K5 después: del tope de 34 sube a 35 y a 11; tinta, 4 px. K6: hilo de la cita a 6. K7: flecha gris fina, del tope de 29 a 36.

**4.6 Leyenda, siglas y rótulo.** Leyenda (D4, T5): azul continuo = indexar · ocre a rayas = preguntar · caja redondeada = un paso · placa gris = nombre de .NET · escudo = lo fija el código · borde punteado = se mide · sello lleno = corre · sello rayado = SIN VERIFICAR · verde con `--` = pregunta de la guía · amarillo = ILUSTRATIVO · ✕ = no es · gris Mono = eco de SQL. Siglas: RAG = recuperar fragmentos y responder con ellos (de la LG-06) · RRF = *Reciprocal Rank Fusion*, fusión por rango recíproco (L729) · MRR = rango recíproco medio (L356) · k = los k primeros. Rótulo (E, T5): «LG-06E 1.0 · póster · A2 apaisado · 2026-12-15 · en revisión · datos ILUSTRATIVOS, sin cifras de calidad». La figura 8.1, en el `LEEME`.

**4.7 Controles,** además de los de la carta (caja, letra ≥ 46, contraste, y lo privado con `LG06E_PRIVADOS`); cada uno, con su rojo plantado. 1. Las cuentas de 6.1 a 6.9 (2 y 1 · 4 + 6 · 4 · 5 · 14 · 1 · 7 · 4 · 2), con los 14 nombres de 6.5 una vez cada uno. 2. Cada `preg` y la cita, iguales a su línea del capítulo, leída de la fuente; sin «recomienda». 3. Los dos caminos: K1 termina en el borde izquierdo del registro y K2 toca la barra, en el derecho; un solo servicio de embeddings, con dos brazos; los dos glifos, a igual altura; 28 mide lo que 27. 4. Δ5: los chips de 20, 21, 22 y 26 no tocan la fila 1; el aviso 42 está. 5. Sin cifras de calidad: ni «%» ni decimales fuera de `qwen3-embedding:0.6b`. 6. `R-PLAN` y `R-LUGAR`, vacíos. 7. El 60, nunca junto a «k»; ecos de SQL, sólo los cuatro; cada sigla usada, en la lista.

## 5. Especificación de la proyección

Seis hojas de 1920 × 1080, margen 80, con la paleta y las figuras del póster. Título 72 px, cuerpo 44, mínimo 40. Cada hoja: idea (su título): textos de §4.4, por número · figuras. Pie, a 40 px: «LG-06E · hoja n de 6 · 2026-12-15 · datos ILUSTRATIVOS». Su verificador: letra ≥ 40, textos, literales y lo privado.

1. Dos modelos: 10; 11; de 6, el servicio; de 4, la cita, la URL y la fecha · dos servicios y el cartel.
2. Indexar llena la tabla: «Indexar · al arrancar o por lote»; los tres pasos de 15; 17; la cabecera de 26 · K1 y el registro.
3. Dónde viven, y cómo se elige: los nombres de 19, 22 y 23; «`InMemory`: sólo para prototipos»; 24; 42 · lista y casillas.
4. Preguntar llega a la misma tabla, con el mismo modelo: «Preguntar · por pedido»; los nombres de 29, 25, 27, 28, 30, 31 y 34; 9; de 27, «aquí se encuentran…» · K2, la barra y K4.
5. Se fusiona por puesto: 32, 33 y los ejemplos de 27 y 28 · las dos ramas y el panel.
6. Lo que fija el código y lo que se mide: 37; de 39, el título y los dos nombres; de 41, el primer renglón · escudos y borde punteado.
