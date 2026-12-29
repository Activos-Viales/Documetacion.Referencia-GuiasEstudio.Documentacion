# LG-01E · Concepto 1 · «Las señales por necesidad»

`concepto-1`, jue 2026-12-17. Descubre: es propuesta. Inventario = Carta §1.

## 1. Metáfora: el tramo señalizado

Quien lee (M2) trabaja con caminos: lee una señal de lejos y sabe qué manda. Cada necesidad es un **pórtico verde de destino** sobre su ruta; cada caso, un **poste señalizado** al costado. Arriba de la calzada va lo que se escribe (la línea); abajo, en el **corte del terreno**, lo que queda en la base. Es la ley física del póster: el filtro de la fila 12 queda arriba (no está en la base) y la fila 13 no tiene corte (§1.5).

**Convención del oficio** (Anexo L, Decreto 779/95, texto del Decreto 196/2025, IF-2025-26417111-APN-SSTF#MEC, abierto en https://cira.org.ar/wp-content/uploads/anexo_7325448_3.pdf): 19 a) «El fondo de color verde se debe utilizar para destinos o itinerarios»; 10 a) «La orla es color rojo con símbolo negro sobre un círculo blanco»; 13 a) 1) «Cuadrado colocado con una diagonal en vertical … de color amarillo con una línea negra perimetral»; 7 a) 4) textos que dejan «comprender la totalidad del mensaje con un golpe de vista». Es estilo, no garantía de lectura.

**Prueba de estructura:** 9 tipos, 9 figuras (§3). **Malentendido previsible:** que la ruta sea un orden de lectura o que el rombo sea un consejo. Aviso en el «Cómo leer»: «Las rutas agrupan por necesidad; no son un orden» (adaptado).

## 2. Composición (A2 apaisado, 7016 × 4961, margen 60)

- **Cabecera** (alto ~440): suprarrótulo y título como la LG-01, «Guía 1 · Mapeos de EF Core»; M1 literal; a la derecha, «Cómo leer este póster» con la leyenda.
- **Columna «Estoy acá»** (x 60-1520): tablero verde de destinos E1/E2; los dos discos; M3; el mojón «Km 0 · EJ-N2.15»; la fila 13 abajo, fuera de la red.
- **Cuatro rutas** (x 1580-6956, ~1060 de alto cada una): ruta 1 = N1 (filas 2, 8, 9); ruta 2 = N2 (5, 6, 7); ruta 3 = N3 (4, 10, 11); ruta 4 = N4 (12) más «las otras» (1, 3) y la reserva. Rutas 1-3: postes de 1752; ruta 4: de 1300.

**Jerarquía:** 1) los cuatro pórticos verdes; 2) en cada poste, la línea gris y el disco rojo; 3) el corte con su mojón y el dueño. **En 30 s:** «13 casos de mapeo en cuatro rutas por lo que se necesita; cada señal, su línea arriba y lo que queda en la base abajo; la base rechaza con 23505 o 23503».

## 3. Tabla de correspondencias

| Tipo | Figura | Forma mínima |
| --- | --- | --- |
| Necesidad (N1-N4) | Pórtico verde con flechas hacia cada poste | 1 renglón, 150 px |
| Entrada por caso y por ejemplo vial (E1, E2) | Tablero de destinos: nombre, escudo, ejemplo | 2 renglones por fila |
| Caso | Poste: escudo con el nº de fila, caso, ejemplo vial | 160 px |
| Configuración | Placa de leyenda gris `#EEEEEE`, Mono | 1-3 renglones |
| Qué queda en la base | Corte del terreno bajo la calzada | 3-6 renglones |
| Rechazo (23505, 23503) | Disco blanco con orla roja y el código | Ø 200 |
| Aviso literal de la fila (7 «se guarda»; 11 acepta un polígono; 12 QGIS ve 2) | Rombo amarillo con borde negro | 150 px |
| «Lxxx» | Mojón (progresiva de `SALIDA.md`) | Mono 46 |
| Dueño | Placa «→ T-N…» | Mono 46 |
| Nota | Placa complementaria blanca bajo la leyenda | Condensed 46 |
| No es un mapeo (12, 13) | Banquina rayada, sin corte | — |
| **Previstos:** fila 14 «sin clave», vista o función (LG-01E 1.1) | Poste en corte a trazos con franjas de obra | 1 renglón |
| Necesidad nueva | Otro pórtico verde | 150 px |
| Entrada nueva | Renglón libre del tablero | 2 renglones |

**Escala:** mojón < placa < poste < pórtico; lo que llega a medias, obra; lo que no deja nada en la base, banquina.

## 4. Ubicación del inventario

| § | Dónde | Cómo |
| --- | --- | --- |
| 1.1 | Rutas 1-4 y banquina | 13 postes con sus seis partes, literales de `ANX`; renglones partidos en `.` como `src/` |
| 1.2 | Pórticos y tablero | N1-N4 literales, con «(y la 7, donde no puede)»; E1 y E2 literales en el título del tablero |
| 1.3 | Columna izquierda y cortes | Dos discos grandes, significado literal; en 2, 8, 9 (23505) y 5, 6 (23503). La 7, rombo «se guarda» |
| 1.4 | Placas | Nota 1 en 2 y 4; nota 2 en 6-7 (L1102, L1180); nota 3 en el pie; nota 4 en 1 y 11; nota 5 en la banquina |
| 1.5 | Ruta 4 y banquina | La 12 sólo con `DadoDeBaja` en el corte; la 13 sin corte, «no es un mapeo» |
| 1.6 | Cabecera y columna | M1, M4, M6, M7 en el «Cómo leer»; M2-M3 en la columna; M5 en 4 y 10 |
| 1.7 | Mojón Km 0 y pie | «cada fila compila, migra y corre» (adaptado); EF Core 10.0.12 · Npgsql 10.0.3 |
| Δ | Postes | Δ1 rombo «convención, no la regla del caso → T-N2.7.3» (adaptado de `P2`; lo decide el jurado); Δ6 «Alternativa…» en letra igual; Δ2 y Δ7 abiertos al jurado |

**Afuera:** §1.8 entero; la frase de EF Core 11 de la nota 2; las URL de `ANX` (al `LEEME`).

## 5. Cómo se busca

1. **Por necesidad:** «que la base rechace un repetido» → pórtico N1 → 2, 8, 9 con su línea y su disco 23505. «que no se vean los dados de baja» → N4 «ocultar filas sin borrarlas» → 12, con «QGIS ve 2».
2. **Por caso vial:** «guardar un enum como texto» → «Estado del bacheo como texto · 10» en el tablero, y bajo N3. «herencia sin tabla base» → ruta 2: «No hay tabla `Elementos`» abre en negrita el corte de la 7. Sin entrada nueva (Δ8).
3. **Por nombre:** tablero E1 o el poste.

**Línea frente a base:** la placa gris arriba y el corte abajo, unidos por el poste, siempre en la misma columna. Disco con 23505 o 23503 donde la base rechaza; rombo donde guarda.

## 6. Lenguaje gráfico (por código, §3.6)

Paleta: fondo `#FBFAF6`; tinta `#1F2328`; verde `#00704A` (blanco encima 6,15:1); rojo `#C8102E`; amarillo `#F2C200` (tinta 9,4:1); asfalto `#4A4A4A`; corte `#E6DFCF` (tinta 11,9:1); código `#EEEEEE` (13,6:1). Verde, rojo y asfalto dan gris 74: el segundo canal es la forma. El rombo sobre el corte da 1,27:1: lleva su línea negra.
Letra: mínimo 11 pt × 300 / 72 = 45,8 → 46 px; código 60 px (14,4 pt): 36,1 px por carácter con 0,602 em; el renglón más largo (44, fila 2) mide 1589 px. Pórtico 72 px, título 160 px.
Figuras: rectángulos, círculos, rombo, escudo de un trazado, flechas: una función por figura.

## 7. Boceto

```text
| Guía 1 · Mapeos de EF Core                        [Cómo leer · leyenda]   |
| ESTOY ACÁ        |===[N1 que la base rechace un repetido → 2·8·9]=======|
| [Destinos E1/E2] | (2)Uno a uno   (8)Clave comp.   (9)Índice único       |
|  1 Uno a muchos  | [HasOne(...)]  [HasKey(...)]    [HasIndex(...)]       |
|    Tramo y ...   |==calzada==============================================|
|  ... 13          | corte: IX_Fichas_TramoId (23505)  PK_Valores (23505)  |
| (23505)(23503)   |===[N2 referencia a algo que no existe → 5·6 (y la 7)]=|
| Km 0 · EJ-N2.15  |  ... (23503) (23503) <se guarda>                      |
| U-N2.1 ... U-N2.5|===[N3 ...]  ruta 3: 4 · 10 · 11 ======================|
| //13 no es un    |===[N4 → 12]==[las otras: 1 · 3]==[obra: reserva R1]===|
|   mapeo//        | 12: sólo DadoDeBaja <QGIS ve 2>                       |
| LG-01E · v1.0 · fecha · estado · ILUSTRATIVO                             |
```

## 8. Riesgos y reserva

- **13 líneas a un metro:** 60 px son 5,1 mm de cuerpo. El índice de 30 pies por pulgada (MUTCD) queda [SIN VERIFICAR]: la página no abrió. El compositor imprime un recorte a escala y lo lee a un metro.
- **Ancho:** 1752 menos relleno da 1672 px para 1589; no hay margen para subir de 60 px.
- **Alto:** la 11 (cinco renglones) y la 13 (seis en el corte) son los peores; se miden antes de fijar.
- **El rombo:** puede leerse como consejo; si el jurado lo juzga enseñanza, queda texto plano.
- **Reserva:** R1 «tramo en obra», 1300 × ~900, al final de la ruta 4; un renglón libre en el tablero y otro en la leyenda; la banquina se puede mover. Regla de entrada: «Para sumar una fila» de `ANX`.

## 9. Recursos usados (§1.2)

1 el idioma vial, en toda la pieza · 2 una figura por tipo, §3 · 3 el tamaño: el pórtico manda · 4 la calzada como divisoria entre línea y base · 7 cada ruta lleva su necesidad · 8 los postes en hilera · 9 la necesidad literal en el pórtico · 12 arriba lo que se escribe, abajo lo que queda (corte) · 14 «Cómo leer» como señalización · 16 R1 en obra · 17 la 7 «donde no puede» sin respuesta; ninguna necesidad para 1, 3, 13 · 19 aviso «no son un orden» · 20 nombre real en cada poste · 22 «adaptado» y «ILUSTRATIVO» · 23 forma además del color · 24 «Estoy acá» con el tablero.
