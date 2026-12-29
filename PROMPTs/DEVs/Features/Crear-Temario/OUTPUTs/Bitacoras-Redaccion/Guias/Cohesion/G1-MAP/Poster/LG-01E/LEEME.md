# LG-01E 1.4 · Guía 1: Mapeos de EF Core (póster)

## Índice

1. [Qué es](#qué-es)
2. [Archivos](#archivos)
3. [Fuentes del contenido](#fuentes-del-contenido)
4. [Zonas](#zonas)
5. [Cómo se genera](#cómo-se-genera)
6. [Verificación](#verificación)
7. [Apartamientos](#apartamientos)
8. [Pruebas de 30 y de 10 segundos](#pruebas-de-30-y-de-10-segundos)
9. [Control de cambios](#control-de-cambios)

## Qué es

Es el póster de consulta rápida del anexo «Mapeos de EF Core» de la guía 1: los 13 casos de su tabla, cada uno con
su línea de configuración, lo que queda en la base y su tema dueño. Sirve para buscar, no para enseñar: cada caso
remite a su dueño, como el anexo. La metáfora es la del concepto elegido (C1, las señales, con injertos de C2 y C3,
`Veredicto.md` §2): **un pórtico de autopista** con cuatro paneles verdes (lo que se necesita, literal de «Cómo se
lee»), un carril por panel y, en cada carril, un **poste** por caso. Cada poste apila escudo con el número, caso,
ejemplo vial y dueño; la placa gris con la configuración; la calzada; el **corte del terreno** con lo que queda en
la base y su sello (disco con el código de rechazo, o rombo amarillo con lo que la base deja pasar), y las notas.
Las filas 1 y 3, que ninguna necesidad agrupa, cuelgan del panel blanco «por el caso», y en el tablero llevan esa
marca; la 13, que no es un mapeo, va en el marco rayado rotulado «Filas que no son un mapeo (L53)», fuera de todo carril. Arriba a la derecha, el tablero 1 → 13 lleva por caso o por
ejemplo vial a la letra del carril.

Es una lámina de extensión de la guía 1, al lado de la LG-01 (la pizarra), como la LG-05E y la LG-06E. Desde la 1.4
tiene una hoja compañera, la **HC-01E** «Lo que se mapea fuera de las tablas» (A3, `../HC-01E/`), con los postes
completos de las filas 14 y 15: sus celdas del tablero llevan la marca «E → HC-01E».

Formato: A2 apaisado, 7016 × 4961 px a 300 ppp, margen 60, fondo `#FBFAF6`. Letra mínima 46 px (11 pt × 300 / 72 =
45,8); en el PNG de pantalla (factor 0,342) son unos 16 px: se lee con zoom. Código a 64 px (62 en tres postes).
DejaVu Sans, Condensed y Mono.

## Archivos

| Archivo | Qué es |
| --- | --- |
| `LG-01E.def.json` | La definición, fuente única: lienzo, niveles, paleta, zonas, pórtico, carriles, los 13 casos (configuración en piezas con su unión, base, sello, notas), fichas, reserva, leyenda y rótulo. La procedencia va sólo en las claves `fuentes` |
| `Generadores/lg01e.py` | El generador: lee la definición y escribe el SVG con la biblioteca estándar. Se publica en `tools/laminas/LG-01E/` |
| `Generadores/verificar_lg01e.py` | El verificador (33 controles); importa el generador. No se publica |
| `LG-01E.svg` | El dibujo. Nunca se edita a mano |
| `LG-01E.png` · `LG-01E-pantalla.png` | Impresión, 7016 × 4961; pantalla, 2400 × 1697 |
| `recortes/comp-*.png` | Nueve recortes de 2400 × 1700 del PNG de impresión (grilla 3 × 3), para mirar |
| `recortes/ext-12-*.png` | 1.2: la leyenda con su título único y la reserva, que sigue vacía |
| `recortes/ext-14-*.png` | 1.4: las celdas 14 y 15 con la remisión a la HC-01E, y el rótulo |

## Fuentes del contenido

- **Anexo** (`Guias/01-Arquitectura-NET-Clean/Anexo-Mapeos-EF-Core.md`, `origin/main` `02be85b`, 98 líneas): la
  tabla (L25-L37), «Qué es» (L6), «Para quién» (L8), «Cómo se lee» (L10-L15), los códigos (L17), «Qué hay que
  saber antes» (L19), las notas (L41-L53), el ejemplo (L57) y «Para sumar una fila» (L86). La definición se armó
  tomando cada literal del anexo con un guion que comprueba la subcadena, y el verificador lo repite (controles 1 y
  19).
- **Inventario:** `Poster/Contrato.md` → `Poster/Carta.md` §1 (1.1 a 1.9). El control 1 compara los 13 casos contra
  la tabla de §1.1, que es literal del anexo.
- **Temas dueños** (`Arquitectura-NET-Clean-2-Persistencia-EF-Core.md`): la placa del poste 1 (Δ1) adapta T-N2.7.3,
  L2555 («la convención no es la regla del caso»); los «ver también» de las filas 4 (T-N2.7.4) y 13 (T-N2.7.5) son
  decisiones del veredicto (Δ2, Δ7).
- **Ejemplo** EJ-N2.15: el mojón (L57 del anexo); las «Lxxx» son las líneas de su `SALIDA.md` que cita el anexo.
- Lo adaptado lleva «(ad.)»; lo demás es literal. Los nombres son ILUSTRATIVOS (M4, en el rótulo) y el SRID 4326
  va con «ILUSTRATIVO» en su poste.

## Zonas

Medidas del maquetado (x · y), contra la especificación (`Veredicto.md` §4.3).

| Zona | Especificado | Hecho | Qué lleva |
| --- | --- | --- | --- |
| A1 título | 60-2560 · 60-545 | 60-2560 · 60-533 | suprarrótulo, título, M1, M3 |
| A2 tablero | 2620-6956 · 60-545 | 2620-6956 · 60-532 | L10 (primera oración) y 5 × 3 celdas de 867 × 130 (13 y dos libres) |
| P pórtico | 60-6956 · 575-935 | 60-6956 · 575-911 | viga de 60 y cuatro paneles del ancho de su carril |
| Carril A | 60-1912 · 965-3048 | 60-1912 · 941-3083 | postes 2, 8, 9 (877, 569, 569) |
| Banquina | 60-1912 · 3128-4040 | 60-1912 · 3163-4074 | poste 13 (830) en su marco rayado de 40 |
| R1 «tramo en obra» | 60-1912 · 4080-4771 | 60-1912 · 4114-4771 (657 de alto) | vacío, a trazos, con franjas |
| Carril B | 1952-3608 · 965-3859 | 1952-3608 · 941-3902 | 5, 6, 7 (751, 1063, 1018) |
| S-B fichas | 1952-3608 · 3939-4771 | 1952-3608 · 3942-4742 | M2, M7, mojón |
| Carril C | 3648-5460 · 965-3751 | 3648-5460 · 941-3913 | 4, 10, 11 (715, 830, 1298) |
| Carril D | 5500-6956 · 965-1818 y 1858-3801 | 941-1825 · panel blanco 1865-2040 · 2070-3812 | 12 (836) · «por el caso» · 1, 3 (1017, 637) |
| S «Cómo leer este póster» | 3648-6956 · 3881-4771 | 1.2: 3648-6956 · 3875-4692, un solo título y las tres columnas bajo él | leyenda en tres columnas y M5 |
| Pie | 60-6956 · 4801-4901 | igual | rótulo |

## Cómo se genera

```bash
cd G1-MAP/Poster/LG-01E
python3 Generadores/lg01e.py                       # escribe LG-01E.svg
timeout 60 taskset -c 21 inkscape LG-01E.svg --export-type=png --export-filename=LG-01E-pantalla.png --export-width=2400
timeout 60 taskset -c 21 inkscape LG-01E.svg --export-type=png --export-filename=LG-01E.png --export-width=7016
git -C <clon de las guías> show origin/main:Guias/01-Arquitectura-NET-Clean/Anexo-Mapeos-EF-Core.md > /ruta/temporal/anexo.md
LG01E_PRIVADOS=<lista en memoria> python3 Generadores/verificar_lg01e.py --anexo /ruta/temporal/anexo.md --png LG-01E.png
```

El método es el de `armado/laminas/render.sh` (un núcleo, tope de tiempo), con su propia orden porque la tabla de
`render.sh` no tiene la LG-01E. Tiempos medidos: pantalla 0,7 s, impresión 2,4 s. La lista privada se arma en
memoria desde el bloque V2 del despacho 1163, como `verificar_todas.py` lo hace para `LG05E_PRIVADOS`, y nunca se
escribe.

Anchos de carácter: la tabla `hmtx` de DejaVu (Sans, Condensed y Mono, con negrita), la misma de la LG-06E, con un
margen del 3 %; el avance de la Mono se volvió a leer del TTF instalado (1233/2048 = 0,602 em).

## Verificación

`verificar_lg01e.py`: **VERDE · 33 controles** con el `--anexo` de `c0919ba` (el 33, sumado en la 1.4: las celdas 14 y 15 remiten a la HC-01E, «→ HC-01E» dentro de la celda; visto en rojo contra la definición de la 1.3, «celda 14 no remite a HC-01E; celda 15 …»; el 22 mira la letra y el 33 la remisión). Con el anexo de `origin/main` `6b9b028`, el 19 da rojo en la 1.3 y en la 1.4 por igual: la línea 11 del anexo cambió («Configuración» muestra la configuración esencial…) y la leyenda no se tocó en la 1.4 (sólo se mueven las celdas). Historia: **32 controles** (21 de la 1.0; 8 sumados en la 1.1, del 22 al 29, cada uno visto en rojo contra la 1.0, `../Aplicacion.md`; el 30, sumado en la 1.2 y visto en rojo contra la 1.1; el 31 y el 32, sumados en la 1.3 y vistos en rojo contra la 1.2, `../Aplicacion-1.1.md`; el `--anexo` es el de 15 filas, `c0919ba`) (con `--anexo` y `--png`). Los controles, en su docstring: inventario
literal contra el contrato; código entero, de 60 a 66 px y subcadena de su celda; las «Lxxx»; necesidades y
posiciones (cada poste en el carril de su necesidad, 1 y 3 bajo el panel blanco, letras del tablero); 23505 y 23503
sólo donde van; la 13 y el filtro de la 12 fuera de la base; dueños; texto en su caja; zonas; superposiciones;
letra mínima; ningún texto cruza una línea ni una figura ajena; contraste (mínimo 5,95:1); privado; lo publicable;
leyenda; cuentas, rótulo y marcas; reserva; literales contra el anexo; anchos; gris. Cuentas que repite: 13 casos ·
4 necesidades · 2 códigos · 8 dueños (9 ids con los «ver también») · 39 «Lxxx» (36 de la columna de la base, L22 de
la configuración de la fila 11 y las dos de los códigos). Sin `--anexo` el 19 dice «no corrió»; sin `--png`, la
parte medida del 21.

**Rojo plantado:** una falla por control en una copia en memoria de la definición (el 12, con una línea plantada en
el maquetado; el 14, con la lista vacía; el 21, con un color de la paleta que no es el del PNG): los 21 se vieron en
rojo y, sin plantar, verde. **Lista vacía:** `ROJO: 1 controles en rojo (14)`.

**Lo publicable,** probado con las funciones de `armado/laminas_rg.py` en una copia en el scratchpad: ninguna clave
sospechosa, sin palabras de la bitácora (V1, V2 y la jerga) en la definición podada ni en el generador público, y el
generador público, con la definición sin `fuentes`, escribe un SVG idéntico byte a byte.

**Gris:** panel, orla y asfalto dan 74 los tres (calculado); el segundo canal es la forma (panel, aro, franja) y el
texto. Medido en el PNG: el panel (0, 112, 74) y el corte (230, 223, 207) son los de la paleta.

## Apartamientos

La especificación (`Veredicto.md` §4) es una hipótesis de medidas; se midió con el maquetado. Con las medidas de la
especificación las columnas pasaban la hoja: C terminaba en 4363, B en 4306 y la leyenda en 5389.

| # | Especificado | Hecho | Motivo |
| --- | --- | --- | --- |
| A1 | Código a 64 | 64; 62 en los postes 2, 11 y 12 | Sus renglones más largos (45, 43 y 34 caracteres) no entran a 64 en el ancho del poste, y un código no se parte fuera de un `.` (4.1 admite de 60 a 66) |
| A2 | Base (corte) en T3 52 | 48 (nivel `Tb`) | Primera medida de 4.8; con 52, la columna C y la leyenda no entraban sobre 4771 |
| A3 | Cabeza del poste de 150 | 146 a 164: caso y ejemplo vial con interlínea 1,15 | Con 1,3 la cabeza medía 183; los «ver también» de 4 y 13 van en un renglón bajo el dueño |
| A4 | Pórtico 575-935; carriles desde 965 | Paneles al alto natural (276): pórtico 575-911, carriles desde 941 | 24 px más para las columnas, sin cambiar el orden de zonas |
| A5 | Rectángulos de carriles, banquina, R1 y S-B de 4.3 | Los de la tabla de zonas: cada carril crece hasta su alto natural, con postes desde 16 bajo su borde y la barra de fin a 16 | Alto natural medido (C pide 2972 y tenía 2786: +6,7 %, dentro del ±10 %); el verificador controla el tope de 4771 y el mínimo de R1 (657 ≥ 480) |
| A6 | Leyenda en dos columnas | Tres columnas, cada una desde el pie del carril que tiene encima (la tercera, bajo D, desde 3852); M5 en el flujo; muestra de 130 y 6 entre renglones | En dos columnas, con M5 al pie, la leyenda terminaba en 5096 |
| A7 | Leyenda de 4.6 (sin nota ni mojón) | Suma «Nota del anexo que cambia esa fila (ad.)» y «El ejemplo que la respalda (L55)»; los textos generales sin muestra | Toda figura dibujada va en la leyenda (control 16, lección H2 de la LG-06E); el renglón libre se usó en una |
| A8 | Disco de 210 «con el código» | 210, orla de 22, código en T5 negrita | A 52 el código (163 px, calculado) no entra en el interior del disco (166) con su curva |
| A9 | Rombo de 330 | 330, texto T5 normal | En negrita, «acepta otro tipo» pedía 360 |
| A10 | Escudo de 120 | 130 × 120 en el poste; 70 × 94 en el tablero | «11» y «13» a 76 no entraban en 110 |
| A11 | «Trece dueños, 9 ids distintos» (4.7; Carta §1.1 «9 temas dueños») | 8 dueños distintos contados; 9 ids con T-N2.7.5 («ver también») | La lista de la Carta nombra 8 temas (7 de la parte 2 y T-N3.1.5): la cuenta se repite en la fuente, no se copia |
| A12 | Rótulo «… · en revisión» | Sin estado en el dibujo; «en revisión» en la definición y aquí | Lección de la LG-06E 1.1: la lámina se publica con la guía y allí no va el estado de trabajo |
| A13 | Celda 8: «sigue en el segundo renglón» | «Valor de catálogo por catálogo» / «y código · Clave compuesta» y la letra | Así entra en 130 de alto |
| A14 | «Alternativa» a T2 64 | Condensed 64, «Alternativa:» en negrita | 4.1 no fija la familia; en Sans pedía un renglón más |
| A15 | Prosa de la configuración (filas 5, 6, 7 y 11) sin nivel | Condensed 52 con su código en Mono 52; en la 11, paquete y archivo en Mono 46 (4.4); la puntuación de unión («.» y «;») cierra el renglón del código | El literal de la celda se reconstruye con su unión (control 1) |
| A16 | 36 «Lxxx» de la tabla | 37 (36 de la base y L22 de la configuración de la 11) más las 2 de los códigos | Contadas en la fuente |
| A17 | «Alternativa» de la 10 a 64, en la placa (Veredicto Δ6) | 1.1: en su placa bajo el corte, como la de `CASCADE` de la 1, en Condensed 46 | H9: en el anexo va en «Qué queda en la base» y la placa es lo compilado; a 64 la columna C empujaba la leyenda 27 px fuera de la zona S |
| A18 | Revisión H3 a: la celda 13 dice «no es un mapeo» | 1.1: la celda 13 lleva sólo el rayado (110 × 54) y el marco rayado su rótulo literal | «no es un mapeo» (343 px a 46) con «Proyección a DTO» (378) no entra en los 753 px de la celda |
| A19 | Nota 2 de las filas 6 y 7 (revisión H2 a: la oración de la condición) | 1.1: etiqueta «nota 2 · con `ComplexProperty` (ad.)» (H2 c) en las dos | Con la oración, la columna B pasaba la zona S-B en 60 px |

## Pruebas de 30 y de 10 segundos

**30 segundos** (PNG entero): primero, el pórtico verde con las cuatro necesidades y sus letras A a D sobre cuatro
carriles; segundo, las columnas de postes, con el escudo y el código gris arriba y el corte beige con discos rojos y
rombos amarillos abajo; tercero, el tablero 1 → 13 arriba a la derecha y la banquina rayada de la 13, aparte.

**10 segundos** (pantalla con zoom, cuatro necesidades del inventario):

| Necesidad | Dónde fue la vista | Llegó al caso, la línea y la base |
| --- | --- | --- |
| «que la base rechace un repetido» | Panel A → carril A → poste 2 (y 8, 9), disco 23505 | unos 3 s |
| «que no se vean los dados de baja» | Panel D «ocultar filas sin borrarlas» → poste 12, `HasQueryFilter`, rombo «QGIS, ve 2» | unos 3 s |
| «guardar un enum como texto» | Panel C «guardar un tipo de C# con otra forma» → 4, 10, 11; o celda 10 «Estado del bacheo como texto · C» | unos 6 s |
| «herencia sin tabla base» | No hay panel; tablero, tres celdas «Herencia» → la 7, «Una tabla por tipo concreto · B» → poste 7, «No hay tabla `Elementos`» y rombo «se guarda» | unos 10 s, el límite: pide reconocer TPC o leer las tres herencias |
| 1.2 · «leer el resultado de una función de la base» | Pórtico A a D y tablero 1 → 13: ninguno la nombra | **no llega**: las filas 14 y 15 no están dibujadas (X1) |
| 1.2 · «usar una función de la base dentro de una consulta LINQ» | Ídem | **no llega** (X1) |
| 1.3 · «mi clase de lectura sin clave: ¿qué pongo para que la migración no le cree una tabla?» | Celda 14 «Bacheos de un tramo que […] · Entidad sin clave · E», o reserva: panel E → cabeza 14 → «→ T-N2.7.6» | unos 6 s **hasta el dueño**; la respuesta (`ExcludeFromMigrations`) está en el tema, no en el póster (forma mínima) |
| 1.3 · «llamé al método mapeado fuera de una consulta y lanzó `NotSupportedException`» | Panel E → cabeza 15 «Función mapeada» → «→ T-N2.7.6» | unos 6 s hasta el dueño; ídem |
| 1.4 · las cuatro de arriba (1.2 y 1.3) | Celda 15 «Área bacheada de un […] · Función mapeada · E → HC-01E» o celda 14 «Entidad sin clave · E → HC-01E» → HC-01E, panel E → su poste | unos 6 s **hasta la línea**: ahora la configuración, la base y la consulta que la usa están en la hoja (`../HC-01E/LEEME.md`) |

## Control de cambios

| Versión | Fecha | Qué |
| --- | --- | --- |
| 1.0 | 2026-12-17 | Primera versión, desde la especificación del veredicto (C1 con injertos de C2 y C3); 21 controles con su rojo plantado; estado «en revisión» (no se dibuja, A12) |
| 1.1 | 2026-12-17 | Aplicación de la revisión (H1 a H12; H13 a la presidencia): marca «por el caso» en las celdas 1 y 3 y en el panel blanco; la 13 con su rayado y el marco con su rótulo; nota 2 con su condición; sin puntuación de la prosa pegada al código; muestras distintas (dueño, panel blanco, mojón); reserva «Lugar para una fila nueva (ad.)»; rombo «Lo que la base no impide (ad.)»; «Alternativa» bajo el corte; título repetido en la tercera columna de la leyenda; espacio de la prosa antes del código; 8 controles nuevos (22 a 29). La 1.0, entera en `version-1.0/` |
| 1.2 | 2026-12-17 | **Corrección pedida sobre la 1.1:** el título «Cómo leer este póster» aparecía dos veces (primera y tercera columna); queda uno solo, sobre la leyenda entera, y las tres columnas empiezan bajo él (control 30: un título y nada de la leyenda a su altura; rojo contra la 1.1 «títulos de la leyenda: 2» y «ley-duenio-5 empieza a la altura del título», verde en la 1.2; los 29 anteriores, verdes). **Extensión «lo que se mapea fuera de las tablas» (T-N2.7.6, filas 14 y 15 del anexo, EJ-N2.15 y EJ-N2.17 «D con EF»): inventariada y medida, no dibujada**: la reserva no alcanza (`../Inventario-1.2.md` §2 y §3, con las opciones). La 1.1, entera en `version-1.1/` |
| 1.3 | 2026-12-17 | Aplicación de `../Revision-1.1.md` (la «1.1» del pedido): las filas 14 y 15 del anexo de `c0919ba` entran **en obra**, en la reserva y en su forma mínima (§3.3.4): panel E «leer lo que calcula la base, con una función» (literal de L10) en un renglón, su carril y las dos cabezas (escudo, caso, ejemplo vial y dueño), sin configuración ni corte; celdas 14 y 15 del tablero con la letra E (el ejemplo, cortado con «[…]»). Citas del anexo corridas: L53 → L55, L55 → L57, L86 → L88; el mojón dice «17 pruebas en verde, las 15 filas y 2 de la función» (L59). Controles 31 (filas del anexo = dibujadas + en obra; mojón) y 32 (cada «(Lnn)» resuelta), vistos en rojo contra la 1.2; el 4, el 9, el 18 y el 22 admiten la obra declarada. Lo aprobado no se movió: el PNG difiere de la 1.2 sólo en las celdas 14 y 15, la reserva, el mojón, tres dígitos de cita y el rótulo. La 1.2, entera, en `version-1.2/` |
| 1.4 | 2026-12-21 | **Hoja compañera** (opción 1 de `../Inventario-1.2.md` §3): las celdas 14 y 15 del tablero remiten a la HC-01E con la marca «E → HC-01E» (la letra del panel en obra y la hoja, en la caja blanca de las marcas), en lugar de la letra sola; el rótulo dice 1.4. Nada más se mueve: la diferencia de píxeles contra la 1.3 está sólo en las dos celdas (5760-6921 · 468-527) y en el texto del rótulo. Control 33 (rojo contra la 1.3). La 1.3, entera, en `version-1.3/` |
| 1.4 | 2026-12-21 | **Aplicación de `../Revision-HC-01E.md` (`../Aplicacion-HC-01E.md`): sin cambio de dibujo.** El pedido limita el cambio del A2 a las celdas 14 y 15, así que quedan para una 1.5, a decidir por quien pidió: la remisión «→ HC-01E» en las cabezas 14 y 15 de la zona E (hallazgo 1; sin medir), la leyenda con el texto nuevo de L11 del anexo de `origin/main` (hallazgo 5: el 19 sigue en rojo con ese anexo, declarado) y un renglón que diga qué es la HC-01E (hallazgo 7). Corregido este LEEME: el verificador tiene 33 controles, no 30 |
| 1.5 | 2026-12-21 | **Lo que dejó la hoja compañera** (Revision-HC-01E.md, hallazgos 1, 5, 7 y 9; la 1.4 entera en `version-1.4/`) | (P1) Las cabezas 14 y 15 del panel E remiten a la hoja: «→ HC-01E» bajo el dueño, dentro de la cabeza (control 34). (5 y 7) La leyenda trae la L11 del anexo publicado (031cf01), con un corte «[…]» y sin la ruta, que da el mojón: el texto entero desbordaba la zona S en 100 px y con el corte entra; un renglón nombra la hoja (control 35; el 19, verde contra el anexo de origin/main). (9) «(anexo L10)» y «(anexo L6)» (control 36); el 19 y el 32 aceptan el prefijo. Rojo visto contra la 1.4: definición 1.4, 19, 35 y 36; generador 1.4 con la definición 1.5, 34. Verde en los 36 con la lista y con --png; con la lista vacía, rojo (14). Render: pantalla 0,7 s, impresión 2,4 s. Recortes `recortes/v15-*.png`. Queda: (L55), (L57) y (L88) siguen sin el prefijo; la revisión sólo nombró L10 y L6 |
**Apartamientos de la 1.3**

| # | Pedido | Hecho | Motivo y medida |
| --- | --- | --- | --- |
| Y1 | Los postes 14 y 15 completos | Forma mínima: sólo las cabezas, en obra | La reserva mide 1852 × 657; los postes completos piden ≈ 2241 y el de la fila 14 necesita un ancho de 2050 o más para el `FromSql(…)` entero a 60 (Revision-1.1 H3); el detalle queda en T-N2.7.6, o en una hoja compañera si la presidencia la decide |
| Y2 | El panel E como los del pórtico (T1, letra 110, renglón de filas) | Letra 76, necesidad a 64 en un renglón y sin renglón de filas | Con T1 la necesidad va en dos renglones (1718 px, caben 1682) y el panel mide 205: con las dos cabezas (209 + 149) y el carril no entra; así, la obra termina en 4729, dentro de la reserva (4771). Los números van en los escudos de abajo |
| Y3 | Celdas 14 y 15 con el ejemplo vial entero | Cortado con «[…]» y el caso solo en el segundo renglón | El resto del ejemplo con el caso pide 900 px o más y la celda deja 681; entero en la cabeza de la reserva |

**Apartamientos de la 1.2**

| # | Pedido | Hecho | Motivo y medida |
| --- | --- | --- | --- |
| X1 | Sumar las filas 14 y 15 en la reserva, sin mover lo aprobado | No se dibujan; inventario literal y definición de los dos casos listos (`../Inventario-1.2.md`, `../Inventario-1.2.casos.json`) | R1 mide 1852 × 657 y estaba pensada para una fila; los dos postes con el panel E piden ≈ 2241 completos (faltan 1584) y ≈ 1684 en su forma mínima (faltan 1027). Ningún corrimiento de bloques reubicables alcanza (fichas y mojón fuera: postes de 1175 y 835 en 657; banquina fuera: R1 de 1608 contra 1684). Regla de extensión, 6: se informa con opciones medidas |
| X2 | Celdas 14 y 15 del tablero | Siguen libres | Sin su carril, la celda remitiría a una letra que no está en el pórtico |
| X3 | Recortes `ext-11-*` | `ext-12-*` | La vigente era la 1.1 y la nueva es la 1.2 |
| X4 | Leyenda: un título sobre la leyenda entera | La tercera columna pierde su arranque bajo D (3852) y empieza bajo el título; el pie de la leyenda queda en 4692 (antes 4749) | Medido con el maquetado; dentro de la zona S |
