# LG-06E · Concepto 2 · «El corte por capas»

2026-12-15. concepto-2, a ciegas. Inventario: Carta §1 (6.1-6.9, Δ1-Δ10); capítulo U-N12.4 (L516-L976).

## 1. Metáfora y por qué

**Un edificio en corte.** Quien lee dibuja su API como capas con la base abajo; la LG-06 también (paso 1, «Diagrama de capas con el puerto»). El corte le da cuerpo: pisos, acometidas, subsuelo, cimiento. Fuente: «el núcleo define su puerto, `IBuscadorDeFragmentos`, y no conoce el almacén; `IEmbeddingGenerator`, `VectorStoreCollection<TKey, TRecord>` y el conector quedan en Infrastructure» (L559).
**Ley física:** el núcleo apoya sólo en una **viga de transferencia** (el puerto); debajo se **recalza**: el cimiento cambia sin tocar los pisos. Apoyar = depender («Nothing in an inner circle can know anything at all about something in an outer circle», blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html, abierta hoy).
**Prueba:** cada tipo de Carta §1.10 tiene figura (§3); evidencia y fusión van en el núcleo (L795); las listas las arma el adaptador (L807-L808), y como `ListaPorTerminos` es de Application, su piso lo decide el jurado.
**Malentendido:** la LG-06 pone el dominio abajo. Aviso: «Arriba lo que pregunta; abajo lo que se cambia. Ningún piso conoce el de abajo: sólo su viga.»
**Convención** (estilo): «Lines are drawn thicker, and solid areas like walls are filled in with a poché» (smorgasbord.cdp.arch.columbia.edu/modules/13-arch-drawing/13-1_orthographic-drawing). Losas y viga gruesas con poché; locales finos.

## 2. Los dos caminos

Dos **pozos de igual alto**: **Indexar · al arrancar o por lote** (izquierda, doble línea ocre, baja) y **Preguntar · por pedido** (derecha, azul a trazos, baja y sube). **Un solo cuarto del generador** se apoya sobre los dos, con una puerta a cada pozo y el sello «el mismo modelo indexa y consulta» (Δ8). Se encuentran en el **depósito del subsuelo**: la etiqueta del fragmento (id · texto · vector) y la sonda de la pregunta, bajo una ✕ grande, «aquí se encuentran el vector de la pregunta y el del fragmento», rotulada «donde viven los vectores», no «la base» (Δ5). En Preguntar suben **dos cabinas a la par**, términos (letras) y coseno (ángulo); la de términos no usa la sonda; las dos pasan el **molinete del permiso** antes de cargar.

## 3. Correspondencias

| Tipo | Figura (forma mínima) |
| --- | --- |
| modelo | acometida con medidor desde afuera: embeddings redondo (izq.), chat cuadrado (der.) |
| cita | placa en la fachada (3 renglones) |
| camino | pozo rotulado |
| paso | local en el piso de su capa (560 × 200) |
| lugar | cimiento intercambiable bajo el zócalo (700 × 260) |
| encuentro | depósito con ✕ |
| criterio | renglón del **estudio de suelo** |
| nombre .NET | placa monoespaciada sobre su objeto |
| fórmula | inscripción en el muro de la fusión |
| garantía | sello redondo en su lugar |
| después | piso alto: contexto → chat |
| conducta | ensayo de carga, sin cifras |
| carril aparte | puerta lateral, «otro trámite» |
| corre / SIN VERIFICAR | medidor lleno / contorno a trazos |
| ILUSTRATIVO | ticket colgado de su cabina |
| «qué no es» | pieza tachada ✕ |
| *previstos* | otra lista: tercera cabina · otro lugar: cimiento en el lote · otro proveedor: medidor en la misma acometida · reordenador: local a trazos · a medio hacer: andamio |

Escala: local < piso < edificio; medidor < acometida; cimiento < subsuelo.

## 4. Composición A2 (7016 × 4961, margen 80)

Z1 cabecera (alto 520): título, LG-06E, «guía 6 · U-N12.4 · T-N12.4.3 a T-N12.4.5». Z2 fachada izquierda (1300): fuente, acometida de embeddings, placa de Anthropic. Z3 corte (4200 × 3500): núcleo, viga, Infrastructure, terreno, subsuelo, cimientos. Z4 fachada derecha (1300): chat, carril aparte, ensayo. Z5 fichas (640): leyenda, sello/ensayo, corre/SIN VERIFICAR, fuentes, fecha.
**30 segundos:** «dos modelos entran de afuera; dos pozos, indexar y preguntar, se encuentran donde viven los vectores; abajo, el cimiento se cambia sin tocar los pisos». Orden: pozos y ✕; acometidas; cimientos y estudio de suelo; fusión.

## 5. Inventario

- **6.1:** acometidas «da los vectores» (Ollama `qwen3-embedding:0.6b`) y «redacta»; placa «Anthropic does not offer its own embedding model.», con URL y 2026-12-14 (Δ3), que *nombra* a Voyage AI (SIN VERIFICAR, a trazos); «un modelo por función» entre las dos; caño del chat al generador, tachado.
- **6.2:** Indexar: fuente → taller de corte «fragmentos con id, por título con tope» → generador → depósito (4). Preguntar: pregunta por la viga → molinete → dos cabinas → evidencia → fusión por puesto → «los k primeros con su fuente» por el puerto (6).
- **6.3:** cuatro cimientos: «memoria, a mano · `BuscadorEnMemoria`» puesto, con «la respuesta del caso» (L557); `InMemory` «sólo para prototipos», con su «qué no es»; «la base que la aplicación ya tiene, con su conector»; «un motor dedicado» (Δ4). «Dónde deja de alcanzar no está medido», SIN VERIFICAR.
- **6.4:** estudio de suelo: Origen · Tamaño · Instancias · Híbrida · Permisos; Origen resaltado (L701).
- **6.5 (14):** puerto en la viga; generador en su cuarto; `Microsoft.Extensions.VectorData`, `VectorStore` y `VectorStoreCollection<TKey, TRecord>` en el zócalo; los tres atributos en la etiqueta (`[VectorStoreVector(Dimensiones, …)]` con la marca «recorte», `Dimensiones = 1024`, Δ1); `SearchAsync` en la cabina del coseno; `HybridSearchAsync` montacargas a trazos junto a los cimientos 3-4, «sólo si el conector la trae» (Δ2); conectores en sus cimientos; `IA__Embeddings__Modelo` en la llave de la acometida; `IA__Busqueda__Almacen` en la palanca de cambio.
- **6.6:** en el muro: «puntaje de un fragmento = suma, en cada lista, de 1/(60 + puesto), con el puesto desde 1», el 60 como «la constante de RRF» (Δ6); tachado: «No es promediar puntajes.»
- **6.7:** sellos en generador (1), acometida (2), zócalo (3), molinete (4), evidencia (5), caño cortado: la cabina de términos sigue (6), contexto (7).
- **6.8:** contexto `[Fuente: <id>]` → chat; ensayo («tasa de acierto en k», «rango recíproco medio», contra el azar y las palabras compartidas); puerta «El dato exacto se consulta»; corre / SIN VERIFICAR con Δ7.
- **6.9:** tickets «¿Qué dice el manual sobre la fisura FL-3?» (términos) y «grietas a lo largo de la calzada» (coseno), «lo que cada lista encuentra».
- **Preguntas literales:** L530 acometida, L538 subsuelo, L546 estudio, L733 pozo, L739 fusión, L749 evidencia, L755 caño cortado, L767 molinete.
- **Afuera:** cifras de calidad; nombres fuera del inventario; Δ9, Δ10; el `english` de la híbrida.

## 6. Lenguaje gráfico

Fondo `#FAF8F3`, tinta `#1F2328`. Indexar `#BF7A16` (gris 131; trazo 3,29:1), Preguntar `#173F73` (gris 57): 74 niveles calculados, a medir en el PNG, más trazo doble o a trazos. Embeddings `#2D6A4F` y chat `#6A3D9A` dan el mismo gris (85): se separan por el medidor, la fachada y el rótulo. Terreno `#D9CFBF` con poché (tinta encima 10,25:1); sellos verdes con blanco (6,39:1). Mínimo 11 pt × 300 / 72 = 45,8 → 46 px; cuerpo 58 (14 pt, de pie); pisos 92; título 183. Mono de 46 px: 27,7 px por carácter, así que el atributo entero mediría ≈ 2380 px y va recortado. Sólo primitivas: cabina y medidor, 3 a 5 cada uno.

## 7. Boceto

```text
 LG-06E · Embeddings y búsqueda vectorial en .NET          guía 6 · U-N12.4
 ┌fuente┐  ═ NÚCLEO ═ │evid.│fusión 1/(60+puesto)│k primeros▲ [contexto]→chat ◄□
 └──┬───┘ ▓▓▓▓ VIGA: IBuscadorDeFragmentos ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   puerta: dato exacto
 ○─acom.  ║INDEXAR║ INFRASTRUCTURE          ┆PREGUNTAR┆      ensayo de carga
 embeds ═►║ corte ║[generador·mismo modelo]◄┆▼  ▲T ▲C ┆
 placa    ╠═══▼═══╩═══ molinete permiso ════╩══▼══════╝ ── terreno ──
 ░░░░░ DEPÓSITO · donde viven los vectores ✕ ░░░░░░   estudio de suelo
 ░ zócalo VectorData ░ [memoria✓][InMemory][base+conector][motor][lote R2]
 FICHAS: leyenda · sello/ensayo · corre/SIN VERIFICAR · fuentes
```

## 8. Reserva

R1 «hueco libre del pozo» (tercer carril, unos 300); R2 «lote del subsuelo» (unos 760 × 300); un renglón libre en la leyenda; el ensayo, reubicable. Sin medir: las fija el compositor.

## 9. Riesgos

Rótulos sobre los pozos (van en las bandas); subsuelo atiborrado; placas mono largas; a 2400 px, 46 → 16 px (con zoom); la inversión pide aviso; acometida = línea con un codo.

## 10. Proyección (6 hojas, cuerpo ≥ 48)

El corte en gris, una zona encendida por hoja: 1 las acometidas y la cita; 2 Indexar; 3 Preguntar, molinete y cabinas; 4 la ✕; 5 la fusión, con el cálculo ILUSTRATIVO A = 1/61, B = 1/63 + 1/62; 6 los cimientos, el estudio y la viga.

## 11. LG-06 2.3

Sin cambios a `Diseno.md` §5; la remisión «→ LG-06E» bajo «RAG con citas», si el jurado la pide.

## Recursos usados

1 capas como obra · 2 §3 · 3 edificio, silueta mayor · 4 viga y recalce · 5 pozos de igual alto · 8 tickets · 12 subsuelo en corte · 13 sellos 6.7 · 14 estudio de suelo · 17 SIN VERIFICAR · 19 aviso de inversión · 20 placas .NET · 21 Z5 · 22 recorte/ILUSTRATIVO · 23 trazo de pozos y medidores
