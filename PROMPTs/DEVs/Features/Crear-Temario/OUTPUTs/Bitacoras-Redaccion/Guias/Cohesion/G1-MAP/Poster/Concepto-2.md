# LG-01E · Concepto 2 · Los testigos de la calzada

2026-12-17 01:17 · `concepto-2`. Pieza §5.3; inventario: Carta §1. Propuesta.

## 1. Metáfora y por qué

Quien lee trabaja para un organismo vial: para saber qué hay bajo un camino se saca un **testigo** y se leen sus capas de arriba abajo. Cada fila del anexo es eso: arriba se escribe (caso vial y línea de C#), abajo queda lo que se leyó en el catálogo de PostgreSQL (M6). **Ley física** (recurso 4): lo que la base guarda está *bajo* la superficie; lo que sólo cambia el SQL de EF (filas 12 y 13) queda *pintado encima* y no tiene capa. Convención del oficio, con fuente oficial: las capas se rotulan desde arriba, «The top lift is identified as “A”, 2 nd lift as “B”, etc.» (Alberta Transportation, TLT-315, *Visual Inspection of Cores*, §3.2, https://alberta.ca/system/files/trans-tlt31594.pdf, abierta hoy). Prueba de estructura: siete tipos, siete figuras (§3). **Malentendido:** que la línea que pasa sobre un testigo lo incluya; aviso: «sólo el clavo marca» (adaptado).

## 2. Composición (A2 apaisado, 7016 × 4961, margen 60)

| Zona | Rectángulo (x, y, an, al) | Qué lleva |
| --- | --- | --- |
| Cabecera | 60, 60, 6896, 380 | Familia LG-01: suprarrótulo, «LG-01E · Guía 1 · Mapeos de EF Core», M1, sello del ejemplo; a la derecha «Cómo leer un testigo» (muestra con M6 y M4) |
| Entrada «Estoy acá» | 60, 480, 860, 4160 | Por fila de calzada: sus placas de necesidad y su planilla (n.º · ejemplo vial · caso) |
| Calzada A | 980, 480, 5976, 1360 | Relaciones (1, 2, 3) · Claves (8, 9) |
| Calzada B | 980, 1880, 5976, 1360 | Herencia (5, 6, 7) · Pintado sobre la calzada (12, 13) |
| Calzada C | 980, 3280, 5976, 1360 | Otra forma en la base (4, 10, 11) · **reserva R-tramo** (≈ 2235 × 1190, al final) |
| Pie | 60, 4680, 6896, 221 | Leyenda, 23505/23503 literales, M3, M7, nota 3, rótulo |

Cada calzada: placas de grupo (0–100), banda con las líneas de necesidad (100–170), testigos (170–1360). **Hallazgo de la composición:** con esta agrupación cada necesidad vive en una sola calzada (N1 = 2, 8, 9 en A; N2 = 5, 6, (7) y N4 = 12 en B; N3 = 4, 10, 11 en C), así que su placa queda a la altura de sus testigos.

Jerarquía: 1.º las tres calzadas de testigos; 2.º las placas de necesidad y sus líneas; 3.º la línea de C# y el sello del pie. Frase de los primeros segundos: «13 testigos: arriba la línea que se escribe, abajo lo que queda en la base; se entra por lo que se necesita».

## 3. Tabla de correspondencias

| Tipo | Figura | Forma mínima (sin medir) |
| --- | --- | --- |
| Caso (fila) | Testigo cilíndrico: tapa con n.º, ejemplo vial y caso; capa A = Configuración; capas B, C… = un objeto del catálogo cada una, con su fragmento literal y «Lxxx» | ≈ 950 × 630 px |
| Grupo por tipo de mapeo | Tramo de calzada con placa: «Relaciones» (T-N2.7.3), «Herencia: TPH, TPT y TPC» (T-N2.7.4), «Clave compuesta · Índice único» (casos literales), «guardar un tipo de C# con otra forma en la base» (N3 literal), «no dejan nada propio en la base: cambian el SQL que EF arma» (nota 5) | placa de un renglón |
| Necesidad (N1–N4) | Línea de demarcación de color y patrón que sale de su placa y clava una insignia en la tapa de cada testigo; la 7 lleva clavo hueco «donde no puede» | 1 línea, 1 insignia |
| Entrada por caso y por ejemplo vial (E1, E2) | Planilla de extracción por calzada | 1 renglón por testigo |
| Código 23505 / 23503 | Sello del pie: círculo lleno con dos barras iguales (23505) o con flecha cortada (23503); la 7, sello a trazos «se guarda» (L748) | 110 px |
| Matiz de dueño o nota (Δ1, Δ6, M5, notas 1, 2) | Banderín amarillo junto a su capa | 1 renglón |
| Lo no probado (nota 4) | Capa «sin ensayar», a trazos, en el pie | 1 renglón |
| Filas 12 y 13 | Pintura sobre la calzada: panel con borde de franjas, sin cilindro; la 12 con un testigo fino de una capa (`DadoDeBaja`) y el ojo de QGIS «ve 2» (L949); la 13 con un hueco a trazos «Nada: no es un mapeo de EF.» | panel 1135 |
| Dueño | Placa «→ T-N2.x.y» al pie, como la LG-01 | 1 renglón |
| *Previstos:* fila nueva | Testigo en R-tramo | forma mínima |
| *Previstos:* necesidad nueva | Línea con otro patrón (raya-punto) y su placa | 1 renglón libre por calzada |
| *Previstos:* mapeo fuera de las tablas (LG-01E 1.1) | Tramo nuevo en R-tramo; vista o función como capa | — |
| *Previstos:* fila a medio hacer | Testigo de contorno a trazos con franjas de obra | — |

Escala: capa < testigo < tramo (grupo) < calzada. Para crecer rige «Para sumar una fila» del anexo (Carta §1.8.3).

## 4. Ubicación del inventario

- **§1.1:** 13 testigos; seis partes cada uno: n.º (tapa), caso y ejemplo vial (tapa, literales), línea (capa A, mono, literal; partida sólo en `.` como en `src/`), base (capas B…: el texto de `ANX` cortado en sus objetos, en su orden y sin reescribir; las «Lxxx» en mono), dueño (placa). Fila 1: banderín «convención, no la regla del caso (→ T-N2.7.3)», adaptado (Δ1). Δ2-Δ5, Δ7: como `ANX`.
- **§1.2:** N1–N4 literales en la entrada; E1 y E2 en las planillas. Filas 1, 3 y 13 sin necesidad (Δ8).
- **§1.3:** literales en el pie; sello sólo en 2, 8, 9 (23505) y 5, 6 (23503).
- **§1.4:** nota 1 en 2 y 4; nota 2 en capa A de 6 y 7; nota 3 en el pie; nota 4 en 1 y 11; nota 5, placa del grupo.
- **§1.5:** fila 13 sin testigo; el filtro de la 12 en la pintura, no en una capa.
- **§1.6:** M1, M4, M6 en la cabecera; M2 bajo M1; M3, M7 en el pie; M5 en banderines de 4 y 10 (el de la 10 con letra no menor que la línea, Δ6).
- **§1.7:** sello del ejemplo: «cada fila compila, migra y corre» (adaptado), EJ-N2.15, «13 pruebas en verde y las 13 filas migradas».
- **Afuera (§1.8):** T-N2.7.6, estrategias, URL; R-tramo sin rótulo.

## 5. Cómo se busca

| Necesidad (del criterio 9) | Camino | Lo que se ve |
| --- | --- | --- |
| «que la base rechace un repetido» | placa N1 (A) → línea → 2, 8, 9 | sus tres líneas en capa A; capas `IX_Fichas_TramoId`, `PK_Valores`, `IX_Tramos_Codigo`; sello **23505** |
| «guardar un enum como texto» | N3 (C) → 10, o la planilla: «Estado del bacheo como texto» | `HasConversion<string>()`; capa `character varying(20)` (L851); banderín «Alternativa» |
| «herencia sin tabla base» | placa «Herencia» (B) → 7 | capa B «No hay tabla `Elementos`»; sello a trazos «se guarda» (L748) |
| «que no se vean los dados de baja» | N4 (B) → 12 | `HasQueryFilter(b => !b.DadoDeBaja)` en la pintura; capa `DadoDeBaja`; QGIS «ve 2» |

Por nombre del mapeo: tapa y planilla. Línea y base: arriba y abajo del mismo cilindro, sin flechas sobre texto.

## 6. Lenguaje gráfico (§3.6)

Testigo: rect, 2 elipses y juntas; una función. Fondo `#FAF7F0`, tinta `#1F2328`, capa A `#EEEEEE`/`#9E9E9E` (LG-01), capas `#E4DCCB`/`#D6CCB6`, calzada `#C9C6BF`; N1 `#B03A2E` continua, N2 `#6A3D9A` a trazos, N3 `#1D5F8A` doble, N4 `#A66A00` punteada; banderín `#FFF4C7`/`#C99700`. Gris y contraste (≥ 4,5; ≥ 3), sin medir: en el PNG. Letra: T0 180 · T1 96 · tapa 72 negrita · T3 60 · código 52 Mono · detalle 46 Condensed (mínimo: 11 pt × 300 / 72 = 45,8 → 46).

## 7. Boceto

```text
+--LG-01E · Guía 1 · Mapeos de EF Core---[sello EJ]------[Cómo leer un testigo]--+
|ESTOY ACÁ  | Relaciones·T-N2.7.3         | Clave compuesta·Índice único        |
|[N1 ━━━━]==|==━━━━━━━━━━━━━━━━━━━━━━━━━━━|━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━|
|1 Tramo y..|  (1)    (2)●N1   (3)        |  (8)●N1      (9)●N1                 |
|           | [B][C][B: IX_][B: Camp.]    | [B: PK_]    [B: IX_]                |
|           |  →T    (23505)  →T          | (23505)     (23505)                 |
|[N2 ╍╍][N4 ┄]| Herencia: TPH, TPT y TPC   | pintado sobre la calzada (12, 13)   |
|5 ...      |  (5)●  (6)●  (7)○           | [panel 12]  [panel 13]              |
|           | (23503)(23503)[se guarda]   |  |DadoDeBaja| QGIS ve 2   [hueco]   |
|[N3 ══]    | otra forma en la base: (4)● (10)● (11)● | ...R-tramo (sin rótulo)  |
+--leyenda · 23505 · 23503 · M3 · M7 · versiones · rótulo------------------------+
```

## 8. Riesgos de legibilidad

- **Código a un metro:** a 52 px la mayúscula mide 37,9 px = 3,2 mm (alto de `H` medido: 0,729 em), unos 11′ de arco a 1 m. NIST TN 1180 da de 6 a 10′ para reconocer letras (PDF abierto); el objetivo de 16 a 22′ [SIN VERIFICAR] pide acercarse a unos 70 cm. A 56 px no entran las calzadas (fila A: 6005 px contra 5976). Jurado: 52 px, o 56 px con la planilla al pie.
- Calzada A, a 16 px de su ancho; filas 7 y 13, ≈ 1100 de 1190 de alto: lo mide el compositor.
- Línea sobre 1 y 3: sólo el clavo afirma.

## 9. Recursos usados

1 idioma: testigo, calzada, demarcación · 2 una figura por tipo: §3 · 4 ley física: base abajo, pintura arriba · 7 recorrido: líneas N1–N4 · 12 corte: capas A, B… · 13 signo en cada lugar: insignia en la tapa · 16 obra: fila a medias · 17 lo ausente: «sin ensayar», hueco de la 13 · 19 aviso: «sólo el clavo» y la pintura · 20 nombre real: cada capa con su objeto · 21 fichas: pie · 22 procedencia: «» y «adaptado» · 23 segundo canal: patrones y sellos · 24 «Estoy acá»: entrada.
