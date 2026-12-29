# LG-01E · Concepto 3: la planilla con índice de pestañas

Jue 2026-12-17 01:11 (-03) · `concepto-3` · propuesta (descubre). C§ = la carta. Va en `Poster/`, como pide el encargo (C§7 dice `Conceptos/`).

## 1. Metáfora y por qué

La **planilla de relevamiento de campo** en su carpeta con pestañas: renglones numerados y columnas con encabezado, como las que quien trabaja en un organismo vial llena tramo por tramo; las pestañas del borde dicen dónde buscar. Sale del oficio de quien lee, no de EF, y su forma es la de la tabla del anexo, con la búsqueda de «Cómo se lee».
- **Estructura:** tipos de pieza = caso, necesidad, código, nota, lo que no es un mapeo, marco y ejemplo. Cada uno tiene su figura (§3); una pestaña lleva sólo a las filas que el anexo nombra.
- **Malentendido previsible:** «el orden de los renglones es un orden de lectura». Aviso adaptado en «Cómo leer»: «el orden es el del anexo, no una secuencia».
- **Convención con su fuente:** filetes finos en lugar de franjas alternas. Tufte (https://www.edwardtufte.com/notebook/zebra-tables-and-lists/): «good typography can always organize a table, no stripes needed». A List Apart (https://alistapart.com/article/zebrastripingmoredataforthecase/): «zebra striping doesn't harm performance». No coinciden: es estilo, no garantía. La forma concreta de una planilla vial queda [SIN VERIFICAR].

## 2. Composición (A2 apaisado, 7016 × 4961, margen 60)

| Zona | Rectángulo (x, y, an, al) | Qué lleva |
| --- | --- | --- |
| A Cabecera | 60, 60, 6896, 420 | cabecera de la familia LG-01, M1, M2; «Cómo leer esta planilla» |
| B Encabezado de columnas | 60, 500, 6120, 110 | 6 encabezados literales y 2 adaptados; pestañas de cabeza E1 y E2 |
| C Renglones 1 a 11 | 60, 610, 6120, ~3000 | un renglón por caso |
| D Filete doble + renglones 12 y 13 | 60, ~3620, 6120, ~560 | «Dos filas que no son un mapeo» (nota 5) |
| R Reserva | 60, ~4190, 6120, 130 | renglón 14 vacío, a trazos |
| E Observaciones | 60, ~4340, 6120, 560 | notas 1, 2 y 4; sello EJ-N2.15; rótulo |
| F Índice de pestañas | 6200, 500, 756, 4400 | 7 pestañas + 1 vacía |

Las columnas de C y D (px), en el orden del anexo: **#** 160 · **Caso** 560 · **En el caso vial** 620 · **Configuración** 1960 · **Qué queda en la base** 1980 · **La base rechaza** 330 · **Dueño** 330 · **Índice** 180.

Jerarquía: 1) los 13 números y el C#, 2) las pestañas, 3) los sellos 23505 y 23503. Lo que se entiende en los primeros segundos: «una planilla de 13 casos: cada uno con su línea de C# y lo que deja en la base; las pestañas de la derecha te llevan por lo que necesitás».

## 3. Tabla de correspondencias

| Tipo | Figura | Forma mínima |
| --- | --- | --- |
| Caso (C§1.1) | renglón numerado: número en un círculo de 120 px y seis celdas | código y base en 1-2 renglones: ~200 px |
| Necesidad (C§1.2, N1-N4) | pestaña de color con la etiqueta «N1»…, el texto literal y «→ 2 · 8 · 9» en chips con la forma del número del renglón; la misma etiqueta va en la columna Índice del renglón | 680 × 300 |
| Entrada por caso o por ejemplo vial (E1, E2) | pestaña de cabeza sobre la columna | 560 × 90 |
| Código (C§1.3) | sello redondo en «La base rechaza», del color de su necesidad (23505 = filas de N1; 23503 = de N2), con el código como segundo canal; y su pestaña en F | círculo de 260 |
| «Donde no puede» (fila 7) | el mismo sello hueco, a trazos, con «se guarda (L748)» | círculo de 260 |
| Nota (C§1.4) | marca «obs. n» en la celda; texto en E | 1 renglón |
| No es un mapeo (C§1.5) | renglones bajo el filete doble; la celda de base rayada en gris, con su literal | — |
| Marco (C§1.6) | cabecera, «Cómo leer» | — |
| Ejemplo (C§1.7) | sello de respaldo en E | 900 × 300 |
| Δ que matiza (C§1.9) | marca «adaptado» en cursiva dentro de la celda | 1 renglón |
| **Previstos:** fila nueva | renglón 14 en R (reserva) | ~200 px |
| fila sin compilar | renglón «a lápiz», a trazos y gris («una fila sin compilar no se publica», ANX) | — |
| necesidad nueva | la pestaña vacía de F | 680 × 300 |
| vistas, funciones, SQL propio (LG-01E 1.1) | **hoja anexa**: una pestaña de hoja, en otro tono, que abre una segunda planilla | 680 × 300 |

Escala: renglón < hoja anexa < planilla; transversal = pestaña; a medio hacer = lápiz.

## 4. Dónde va el inventario

- **C§1.1:** los 13 renglones en C y D, con el texto literal de ANX y las «Lxxx» en la celda de base. El código se parte en un `.` (filas 1, 2 y 10 en 3 renglones; 3 y 11 en 2). Δ1: en la fila 1, «convención, no la regla del caso (→ T-N2.7.3)», adaptado. Δ6: la «Alternativa» de la fila 10, en el cuerpo de la celda. Δ2 y Δ7 («ver también»), el jurado. Los 9 dueños, en Dueño.
- **C§1.2:** N1 a N4 en F, literales; E1 y E2 en B. Para la entrada adaptada (Δ8), una pestaña gris con el borde de trazos de «adaptada»: «No hay tabla `Elementos`» → 7.
- **C§1.3:** sellos en las filas 2, 8, 9 (23505) y 5, 6 (23503); la 7, hueco. Las pestañas de los códigos van en F, con su significado literal.
- **C§1.4:** la nota 1 en las filas 2 y 4, la 2 en las 6 y 7, la 4 en la 1 y la 11, la 5 en el filete de D. La 3, sólo como versión en E (10.0.12 · 10.0.3).
- **C§1.5:** las filas 12 y 13 bajo el filete. Base de la 12: «el filtro no está en la base», «QGIS, ve 2»; de la 13: «Nada: no es un mapeo de EF.».
- **C§1.6:** M1 y M2 en A; M3 a M7 en «Cómo leer».
- **C§1.7:** el sello en E, «cada fila compila, migra y corre» (adaptado), y «13 pruebas en verde y las 13 filas migradas».
- **Afuera (C§1.8):** SQL propio, vistas y funciones (hoja anexa prevista), estrategias de esquema, URL (al `LEEME`), comandos y conexión; «Para sumar una fila», sólo como leyenda de R.

## 5. Cómo se busca (criterio 9)

- **Por necesidad:** la pestaña de F → sus chips «2 · 8 · 9» → el número grande del renglón → en la fila, la línea, la base y el sello: tres saltos.
  - «que la base rechace un repetido»: N1 → 2, 8, 9, con el sello 23505.
  - «guardar un enum como texto»: N3 → 10; el caso vial de esa fila dice «Estado del bacheo como texto».
  - «herencia sin tabla base»: la pestaña adaptada → 7, con el sello hueco «se guarda».
  - «que no se vean los dados de baja»: N4 → 12, «Baja lógica».
- **Por caso vial:** «En el caso vial», en T3.
- **Por nombre:** la columna «Caso».

Línea y base van **contiguas**, con una flecha corta «→ migración» (adaptado; no en la 13): el renglón es la relación dibujada (H1).

## 6. Lenguaje gráfico (dibujable por código)

- **Fondo y código:** fondo `#FAF7F0`; caja de código `#EEEEEE` con borde `#9E9E9E`, en DejaVu Sans Mono, como la LG-01; tinta `#1F2328` (13,6:1 sobre la caja).
- **Pestañas:** N1 `#9E2A22` (7,48:1 con blanco), N2 `#1D4F8C` (8,24), N3 `#2D6A4F` (6,39), N4 `#5B3A8C` (8,65), adaptada `#3B4150`. En gris, 76, 71, 85, 77 y 65: no se separan; el segundo canal es la etiqueta (y el trazo en la adaptada).
- **Escala:** T0 200 (título) · T1 120 (número) · T2 72 (código y chips) · T3 60 (caso vial) · T4 52 (base, Condensed) · T5 46 (mínimo: 11 pt × 300 / 72 = 45,8). Rectángulos, círculos y trazos; una función de renglón, 13 veces.

## 7. Boceto

```text
+ Guía 1 · Mapeos de EF Core (LG-01E) ......... [Cómo leer] +---------+
+-[por el caso]-[por el ejemplo vial]------------------------+ ÍNDICE  |
| #  | Caso | Caso vial | Configuración | Base | Rech.|Dueño |[N1]2·8·9|
| (1)| Uno a muchos | Tramo y.. | HasMany.. | ..(L242) | |T-N2.7.3|[N2]5·6(7)|
| (2)| Uno a uno | .. | .WithOne.. | ..(L320) |(23505)|.. |[N3]4·10·11|
| (7)| .. | .. | .. | ..(L748) |( se guarda )|..|[N4]12   |
|==== Dos filas que no son un mapeo ==================|[adapt.]7|
|(12)| Filtro global | .. | HasQueryFilter.. | ///// |   |[23505]  |
|(13)| Proyección a DTO | .. | Nada: no es un mapeo |   |[23503]  |
|(14)- - - fila libre - - - - - - - - - - - - - - - - - |[ vacía ]|
| Observaciones | sello EJ-N2.15 | rótulo                  |         |
+-------------------------------------------------------+---------+
```

## 8. Riesgos y reserva

- **Lectura a un metro:** con el código a 72 px (17,3 pt; mayúsculas de unos 4,4 mm), el trozo más largo, `.HasForeignKey<FichaDeTramo>(f => f.TramoId)`, mide 1907 px (medido con `hmtx`; a 64 px, 1695). Supuesto: si 10 pt se leen a 40 cm, a 1 m hacen falta ~25 pt; T4 y T5 piden acercarse. Las reglas de 7 y 10 mm por metro: [SIN VERIFICAR].
- **Alto:** C y D suman ~3560: poco margen; si no entra, baja T4, nunca el código. Lo mide el compositor.
- **Reserva:** R y la pestaña vacía de F; la hoja anexa va fuera del lienzo.

**Recursos (§1.2):**
- 1 idioma del lector: planilla y pestañas.
- 2 una figura por tipo: §3.
- 3 tamaño y peso: número y código.
- 9 pregunta literal: las pestañas N1-N4.
- 14 lo que no es pieza: el filete de D.
- 16 a medio hacer: renglón a lápiz.
- 17 lo ausente, declarado: sello hueco de la 7; §4.
- 19 aviso honesto: «no es una secuencia».
- 20 nombre real: encabezados literales.
- 21 fichas abajo: observaciones en E.
- 22 procedencia: «adaptado».
- 23 segundo canal: etiqueta y trazo.
- 24 «estoy acá»: pestañas de cabeza.
