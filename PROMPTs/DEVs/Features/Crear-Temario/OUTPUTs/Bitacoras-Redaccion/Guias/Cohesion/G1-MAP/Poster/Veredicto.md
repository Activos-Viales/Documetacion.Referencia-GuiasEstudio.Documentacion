# LG-01E · Veredicto y especificación

Jue 2026-12-17 01:36 (-03) · `jurado`. C1 = las señales · C2 = los testigos · C3 = la planilla. `ANX` Lnn = línea del anexo en `origin/main` (`02be85b`); § = la carta; «ad.» = adaptado. «Medido» = anchos `hmtx` de DejaVu, 3 % de margen.

## 1. Puntajes

| Criterio | C1 | C2 | C3 |
| --- | --- | --- | --- |
| 1 Cobertura | 5 · todo §1 ubicado | 5 · seis partes, capas | 5 · es la tabla |
| 2 30 segundos | 4 · cuatro pórticos mandan | 3 · líneas sobre testigos | 5 · tabla con pestañas |
| 3 Legible | 3 · bandas no entran | 3 · código a 52 | 4 · 72 px, alto justo |
| 4 Fiel | 4 · reordena por necesidad | 4 · agrupa por dueño | 5 · forma del anexo |
| 5 Valor | 5 · señales ya conocidas | 4 · testigo pide leyenda | 3 · copia la tabla |
| 6 SVG | 4 · nueve figuras simples | 3 · ruteo y elipses | 5 · una función, trece |
| 7 Privado | 5 · cero de 26 | 5 · cero de 26 | 5 · cero de 26 |
| 8 Extensibilidad | 3 · R1 chico, último | 4 · R-tramo 2235 × 1190 | 3 · reserva 130 < 200 |
| 9 10 segundos | 5 · la necesidad encabeza | 4 · línea y clavo | 4 · tres saltos |

El 7: lista en memoria. El 3 de C1: medido (4.8).

## 2. Elección

**C1.** En los que no se injertan (5, 2, 8 y 9) suma 17, contra 15 y 15. En total, 38, 35 y 39: C3 gana por el 3, el 4 y el 6, que se injertan.

**Injertos** (vueltos a mirar contra §1):
1. C3, criterios 2 y 4, zona y regla: el tablero en el orden 1 → 13 del anexo; las dos frases de «Cómo se lee» (`ANX` L10) titulan las dos entradas.
2. C3, criterio 6, regla: una función de poste, trece veces, en el orden de las columnas del anexo.
3. C3, criterio 3, regla: el código al mayor cuerpo que entra medido; contraste calculado (4.2).
4. C2, criterio 8, zona: la reserva al pie de una columna, con lugar para un poste entero (R1).
5. C2, criterio 1, regla: la nota, en el poste que cambia, con su «Lxxx».

**Decisiones** (con su fuente):
- **Carriles en columna,** con el pórtico arriba: las bandas de C1 no entran (4.8).
- **Código a 64 px.** La altura de x de la Mono (0,547 em, medida) da 2,96 mm: 0,17° a 1 m. «a consensus value for the critical print size for normally sighted readers is 0.2° x-height» (Legge y Bigelow, 2011, https://pmc.ncbi.nlm.nih.gov/articles/PMC3428264/): a 1 m se lee, y de corrido a 85 cm. Los 75 px del 0,2° no entran: 72 ya piden 7248 de ancho contra 6776. Tampoco se llega a «Main text: at least 25 pt … (easily read from one to two metres)» (https://wiki.ubc.ca/Science:Science_Writing_Resources/Communicating_in_the_STEM_Disciplines/Poster_Presentations/Font_size): va al `LEEME`.
- **Δ1:** placa en el poste 1 (`P2` L2555). **Δ2:** dueño T-N2.1.1 y «ver también T-N2.7.4» (`P2` L2803). **Δ7:** dueño T-N3.1.5 y «ver también T-N2.7.5» (`P2` L2997). **Δ6:** la «Alternativa», al cuerpo del código. **Δ8:** sin necesidades nuevas: «enum como texto» sale por el panel C y por la celda 10; «herencia sin tabla base», por la celda 7.
- **El rombo queda,** con un solo sentido: «lo que la base deja pasar» (7, 11 y 12). Las «Lxxx», en su lugar del texto.

**Rechazos:**
- C1: N4 y «las otras» en una calzada (la posición afirma, §1.2); un mojón por «Lxxx» (36 figuras); la 12 «sin corte» (tiene `DadoDeBaja`).
- C2: la base cortada en capas y las líneas sobre testigos ajenos (afirman); el orden por tipo de mapeo (el 2 del criterio 9).
- C3: la pestaña «No hay tabla `Elementos`» → 7 (una necesidad que `ANX` no tiene); la flecha «→ migración» (enseña).
- De todos: EF Core 11 y las URL (§1.8).

## 3. Correspondencias

Una figura por tipo: necesidad = panel verde, sobre su carril · entrada por caso o por ejemplo vial = celda del tablero · filas sin necesidad (1 y 3) = panel blanco · caso = poste (tarjeta con escudo de 120) · configuración = placa gris, sobre la calzada · qué queda en la base = corte del terreno, bajo la calzada · rechazo = disco blanco de 210 con orla roja de 22 y el código · lo que la base deja pasar = rombo amarillo de 330 de diagonal, borde negro · «Lxxx» = Mono entre paréntesis · dueño = placa «→ T-N…» · nota = placa blanca con barra · no es un mapeo = rayado (marco de 40 en el 13, que no lleva calzada ni corte; barra en la nota del 12) · ejemplo = mojón · marco = cabecera, leyenda y pie.

**Previstos:** fila nueva, vista o función = poste en obra, en R1 · necesidad nueva = otro panel verde sobre R1 · entrada nueva = celda libre. Escala: «Lxxx» < placa < poste < carril < pórtico.

## 4. Especificación

**4.1 Lienzo y letra.** 7016 × 4961 px, 300 ppp, margen 60, fondo `#FBFAF6`. PNG de 7016 y de 2400 × 1697 (46 px → 16: con zoom). DejaVu Sans, Condensed y Mono. T0 140 título (Sans Bold) · T1 76 necesidad y número del escudo (Condensed Bold) · T2 64 caso (Sans Bold), **código (Mono)** y «Alternativa» · T3 52 ejemplo vial, base, M1 y filas del panel (Condensed) · T5 46 = **mínimo absoluto** (11 pt × 300 / 72 = 45,8): notas, tablero, fichas, ids y Mono dentro de la base. Interlínea 1,3. Se ajusta: rectángulos ±10 %, el alto natural, el código de 60 a 66 con apartamiento. No se ajusta: letra bajo 46, código bajo 60, orden de zonas, un código partido fuera de un `.`.

**4.2 Paleta** (razón calculada; se mide en el PNG). Tinta `#1F2328` (15,1). Panel `#00704A` (blanco 6,15). Orla `#C8102E` (5,88). Rombo `#F2C200` (tinta 9,4; en el corte 1,27: borde tinta de 8). Asfalto `#4A4A4A` (6,7). Carril `#E3E1DC`. Corte `#E6DFCF` (tinta 11,9). Código `#EEEEEE` (13,6). Tarjeta y nota `#FFFFFF`. Borde de toda caja `#6B6B6B` (4,08 en el carril; el `#9E9E9E` de la LG-01 da 2,05). Rayado y viga `#5A6170` (5,95). Obra `#E3A33B`. Verde, orla y asfalto dan gris 74: el segundo canal es la forma (panel, aro, franja) y el texto.

**4.3 Zonas** (x · y; entre paréntesis, el alto natural medido).

| Zona | Rectángulo | Qué lleva |
| --- | --- | --- |
| A1 título | 60-2560 · 60-545 | suprarrótulo, título, M1, M3 |
| A2 tablero | 2620-6956 · 60-545 | título de 70 y 5 × 3 celdas de 867 × 130 |
| P pórtico | 60-6956 · 575-935 | viga de 60 y cuatro paneles, del ancho de su carril |
| Carril A | 60-1912 · 965-3048 | postes 2, 8, 9 (884, 566, 553) |
| Banquina | 60-1912 · 3128-4040 | poste 13 (912), en su marco rayado |
| **R1 «tramo en obra»** | 60-1912 · 4080-4771 | vacío, a trazos, con franjas |
| Carril B | 1952-3608 · 965-3859 | 5, 6, 7 (693, 1082, 1039) |
| S-B fichas | 1952-3608 · 3939-4771 | M2, M7, mojón |
| Carril C | 3648-5460 · 965-3751 | 4, 10, 11 (709, 831, 1166) |
| Carril D | 5500-6956 · 965-1818 y 1858-3801 | 12 (853) · panel blanco (110) · 1, 3 (1036, 717) |
| S «Cómo leer este póster» | 3648-6956 · 3881-4771 | leyenda en dos columnas y M5 |
| Pie | 60-6956 · 4801-4901 | rótulo |

Pasillos de 40; el poste mide el carril menos 32. Jerarquía: el pórtico; los escudos y el código; el corte con su sello.

**4.4 Elementos.** Las trece filas, literales de `ANX` L25-L37 (§1.1). «⏎» = corte de renglón. Poste, de arriba abajo: cabeza de 150 (escudo, **Caso**, «En el caso vial»; a la derecha, el dueño) · placa gris · calzada de 36 · corte, con el sello a la derecha · notas. Sellos: disco 23505 en 2, 8 y 9 · disco 23503 en 5 y 6 · rombo «se guarda» en 7, «acepta otro tipo» en 11 y «QGIS, ve 2» en 12.

| # | Caso · «En el caso vial» · dueño | Configuración | Qué queda en la base |
| --- | --- | --- | --- |
| 1 | Uno a muchos · Tramo y sus bacheos · T-N2.7.3 | `HasMany(t => t.Bacheos)`⏎`.WithOne(b => b.Tramo)`⏎`.HasForeignKey(b => b.TramoId)` | Columna `TramoId` en `Bacheos`, con la clave foránea `FK_Bacheos_Tramos_TramoId … ON DELETE CASCADE` (L242) y el índice `IX_Bacheos_TramoId` (L247) |
| 2 | Uno a uno · Tramo y su ficha de superficie · T-N2.7.3 | `HasOne(t => t.Ficha)`⏎`.WithOne(f => f.Tramo)`⏎`.HasForeignKey<FichaDeTramo>(f => f.TramoId)` | Clave foránea en `Fichas` y **índice único** `IX_Fichas_TramoId`: una segunda ficha para el mismo tramo la rechaza la base, 23505 (L297-L320) |
| 3 | Muchos a muchos · Tramos y campañas · T-N2.7.3 | `HasMany(t => t.Campanias)`⏎`.WithMany(c => c.Tramos)` | Tabla de unión `CampaniaTramo`, con `CampaniasId` y `TramosId` y la clave primaria de las dos (L360-L367). En el código no hay clase para ella: EF la arma sola (L385) |
| 4 | Objeto de valor · Progresiva de inicio y fin · T-N2.1.1 | `ComplexProperty(t => t.Progresiva)` | Columnas `Progresiva_InicioKm` y `Progresiva_FinKm`, `numeric(9,3)`, en la tabla del dueño, `Tramos` (L415-L416) |
| 5 | Herencia TPH · Elementos en una tabla · T-N2.7.4 | Por omisión; `HasDiscriminator<string>("Tipo")` con un valor por tipo | Una sola tabla, `Elementos`, con el discriminador `Tipo` (L471). La progresiva puede ir como objeto de valor (L473). La inspección de un elemento que no existe la rechaza la base: 23503 (L505) |
| 6 | Herencia TPT · Una tabla por tipo · T-N2.7.4 | `UseTptMappingStrategy()`. Con EF Core 10, la progresiva va en columnas propias, no con `ComplexProperty` (nota 2) | `Elementos` y una tabla por tipo; cada una con clave foránea de su `Id` a `Elementos` (L566, L574). La inspección de un elemento que no existe: 23503 (L629) |
| 7 | Herencia TPC · Una tabla por tipo concreto · T-N2.7.4 | `UseTpcMappingStrategy()`. Con EF Core 10, ídem fila 6 (nota 2) | No hay tabla `Elementos`: cada tipo tiene todas sus columnas, y leer la jerarquía es un `UNION ALL` (L734-L742). No hay clave foránea posible hacia la jerarquía: la inspección de un elemento que no existe, que en las filas 5 y 6 la base rechaza, en cambio **se guarda** (L747-L748) |
| 8 | Clave compuesta · Valor de catálogo por catálogo y código · T-N2.1.4 | `HasKey(v => new { v.Catalogo, v.Codigo })` | Clave primaria `PK_Valores` de dos columnas (L780): el mismo código en dos catálogos se guarda; repetido en el mismo, 23505 (L783-L785) |
| 9 | Índice único · Código del tramo · T-N2.1.4 | `HasIndex(t => t.Codigo).IsUnique()` | Índice único `IX_Tramos_Codigo` (L818): el código repetido, 23505 (L822) |
| 10 | Conversión · Estado del bacheo como texto · T-N2.4.2 | `Property(b => b.Estado)`⏎`.HasConversion<string>()`⏎`.HasMaxLength(20)` | Columna `Estado` de texto, `character varying(20)` (L851); la base guarda `Reparado`, y la consulta filtra por ese texto (L858-L862). Alternativa: el caso guarda el código del catálogo, no el texto (ver el dueño) |
| 11 | Geometría · Línea del tramo · T-N2.2.3 | `UseNpgsql(…, o => o.UseNetTopologySuite())` al configurar el proveedor (pide el paquete `Npgsql.EntityFrameworkCore.PostgreSQL.NetTopologySuite` 10.0.3, `Directory.Packages.props:L22`), y `HasColumnType("geometry(LineString, 4326)")`; SRID ILUSTRATIVO (nota 4) | La migración crea la extensión `postgis` (L890). `Linea` es `geometry(LineString,4326)`; una propiedad sin tipo declarado queda `geometry` y acepta otro tipo, un polígono (L894-L906) |
| 12 | Filtro global · Baja lógica · T-N2.5.2 | `HasQueryFilter(b => !b.DadoDeBaja)` | Sólo la columna `DadoDeBaja`: el filtro no está en la base, sino en el SQL de cada consulta de EF (L944). Con el filtro, 1 bacheo; sin él, 2; quien lee la tabla directo, como QGIS, ve 2 (L948-L949) |
| 13 | Proyección a DTO · Tramo que devuelve la API · T-N3.1.5 | `Select(t => new TramoResponse(…))` | Nada: no es un mapeo de EF. Leer la entidad entera trae también `CostoInternoPorKm` (L991); la proyección pide sólo `Codigo` y calcula la longitud en la base, como resta de las dos progresivas (L994), y no queda ninguna entidad seguida (L997). Lo que el DTO evita publicar es ese costo interno |

En la 11, cada línea de código va a 64 en su renglón; el paquete y el archivo, en Mono 46.

**Notas en el poste** (§1.4; T5; los cortes, con «[…]»): 1 · nota 4, L51 «La fila 1 muestra … para verlo.», y «`ON DELETE CASCADE` quedó por convención: no es la regla del caso (→ T-N2.7.3)» (ad., Δ1). 2 · nota 1, L41 «Con esta configuración … (fila 2).» 4 · nota 1, L41 «Las columnas de la progresiva … regla general de nombres.»; junto al dueño, «ver también T-N2.7.4» (ad.). 6 · nota 2, L43 «Al configurar no salta ninguna excepción» y L44 entera. 7 · nota 2, L45 entera. 11 · nota 4, L51 «La fila 11 guarda … queda con 4326» y «Así, quien se olvida … en la columna tipada.» 12 · nota 5, L53 «no dejan nada propio en la base: cambian el SQL que EF arma». 13 · nota 5, L53 entera; junto al dueño, «ver también T-N2.7.5» (ad.).

**Lo demás:**
- A1: «Guías de estudio · Activos viales» (T5) y «Guía 1 · Mapeos de EF Core» (T0), como la LG-01 · M1: L6, de «Una tabla para buscar» a «su dueño» (T3) · M3: L19 sin enlaces (T5).
- A2: título, L10 «Se busca la fila por el caso, o por el ejemplo del caso vial que se parece al propio.» (T3; §1.2). Celdas 1 a 13 (T5): escudo de 90 · **«En el caso vial»** / «Caso» · la letra de su carril, ad. (la 13, «banquina»); la 8 sigue en el segundo renglón. Dos celdas libres, a trazos.
- P: viga, L10 «Si se busca por lo que se necesita:» (T3, blanco). Paneles A a D (§1.2; T1 / T3; la letra en un cuadro blanco; ▼ hacia el carril): «que la base rechace un repetido» / «filas 2, 8 y 9» · «que rechace una referencia a algo que no existe» / «filas 5 y 6 (y la 7, donde no puede)» · «guardar un tipo de C# con otra forma en la base» / «filas 4, 10 y 11» · «ocultar filas sin borrarlas» / «fila 12».
- Panel blanco del carril D: «por el caso» / «filas 1 y 3» (ad.; borde tinta; T2 / T3).
- S-B (T5): M2, L8 entera · M7, L13 entera · mojón (§1.7), L57: «EJ-N2.15 (AC: construido y corrido el 2026-12-09).», «Demuestra que cada fila compila, migra y corre» y «13 pruebas en verde y las 13 filas migradas».
- S (T5): M5, L15 sin enlaces, y la leyenda.

**4.5 Conexiones.** Sin flechas. La necesidad llega a sus filas por el carril: dos bordes de asfalto de 8, del panel a una barra de fin de 16 bajo el último poste. El D se corta bajo el 12 y nace otra vez en el panel blanco. La banquina queda a 80 de la barra del A. Ningún texto cruza una línea.

**4.6 Leyenda, siglas y rótulo.** Una muestra por figura, las de un renglón de a dos: panel verde, «lo que se necesita» (L10) · panel blanco, «filas que se buscan por el caso» (ad.) · escudo, «número de fila del anexo» (ad.) · placa gris, L11 entera · calzada y corte, L12 entera · dueño, «el tema que la explica, su dueño» (L6) · disco, L17, de «**23505**, un valor repetido» a «(`SALIDA.md:L505`)» (§1.3) · rombo, «lo que la base deja pasar» (ad.) · rayado, «filas que no son un mapeo» (L53) · en obra, «Una fila sin compilar no se publica.» (L86) · «ad. = adaptado; lo demás es literal del anexo» · aviso, «Los carriles agrupan por necesidad; no son un orden.» (ad.) · un renglón libre. Las siglas no se definen (M7). Rótulo: «LG-01E · Guía 1 · Mapeos de EF Core · versión 1.0 · <fecha de `date`> · en revisión» · «La guía fija EF Core 10.0.12 con Npgsql 10.0.3» (L49) · M4, L14, primera oración.

**4.7 Controles** (además de los de §7; con rojo plantado y aviso de los que no corrieron):
1. Cada renglón de código es subcadena de su línea de `ANX`; del segundo en adelante empieza con `.`.
2. Las 36 «Lxxx» de la tabla y las 2 de los códigos, contadas en la fuente.
3. Por posición: cada poste en el carril de su necesidad; 1 y 3, bajo el panel blanco; el 13, fuera de todo carril y sin calzada ni corte; la letra de cada celda, la del carril de su poste.
4. Sellos, sólo los de 4.4; ningún `HasQueryFilter` bajo una calzada.
5. Trece dueños, 9 ids distintos; «4326» con «ILUSTRATIVO» en su poste; «CASCADE» con su placa; la «Alternativa», a 64 o más.
6. R1 vacío; toda figura dibujada está en la leyenda; cuentas 13 · 4 · 2 · 9.

Se mira: el PNG entero y por carril; los 30 s; los 10 s con las cuatro necesidades; el poste 2, impreso a escala y leído a 1 m.

**4.8 Reserva y ajuste.** R1 mide 1852 × 691: entra un poste como el 8 (566). Suman dos celdas libres, un renglón de la leyenda y S-B, reubicable. Medido: las bandas de C1 piden 3603 px más 600 de pórticos y las notas, contra 4240; las columnas llegan a 4040 de 4771 (A, con la banquina). Holgura: R1 (mínimo, 480), 180 px en S-B y unos 30 en S. Si no entra, en orden y declarado: la base a 48; M2, su primera oración; R1 a 480; después, bloqueo con opciones medidas.
