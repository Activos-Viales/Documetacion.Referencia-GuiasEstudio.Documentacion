# Largo: la redundancia entre capítulos (fase 1235, rol 2)

Sobre los 26 `U-N*.md` de la medida (1.754.455; U-N3.7 no se leyó) y el anexo. Código: SHA-1 por bloque y ventanas de 5 líneas. Prosa y tablas: ventanas de 15 palabras. Paráfrasis: TF-IDF sobre 1.644 párrafos de enseñanza (748.972), con muestra leída.

## 1. Veredicto

**Lo repetido entre capítulos no explica el largo.** Lo literal suma como mucho 45.000 (2,6 %) y lo parafraseado que pude detectar, 6.000 a 12.000. Lo que se repite, sección por sección, es el aparato: fuentes, versiones, procedencia y fórmulas del molde. El largo está en la parte 4 (680.560; 38,8 %) y en la parte 2 (370.963; 21,1 %: 217 bloques de concepto de 1.532 de media).

## 2. Lo literal

| Qué | Medida | Juicio |
| --- | --- | --- |
| Bloques de código idénticos (530 bloques; 410.916) | 5 hashes; 2.097 | Sobra: U-N1.6:249, :117 y :290 repiten U-N1.2:513, :582 y :503, del mismo EJ-N1.11 (1.555); U-N2.7:358 = U-N2.4:310 (333) |
| Código casi igual (5 líneas seguidas ya vistas) | 22.219 (17.865 entre capítulos); 5,4 % del código | Es la cadena, que crece: U-N3.2:206 trae 3.054 de U-N3.1:955; U-N2.7:608, 1.302 de U-N2.4:467. `ITramoRepository.cs` va 4 veces (U-N1.1:382, U-N1.3:115, U-N1.4:270, U-N1.5:286), en ejemplos distintos: M4 la sostiene. Decide el rol 3 |
| Órdenes en bloques (`docker run` 18, `dotnet ef` 22, `dotnet test` 20, `curl` 19…) | 122 órdenes; 9.171; copias exactas 577 | Sirve: cada una lleva la carpeta de su ejemplo |
| Citas «…» de 60 o más | 605; 65.578; copias 3.084 | Sirve: la más repetida es la definición de terminado en «Qué deja» (U-N2.1:10 y 5 más) |
| Prosa y tablas, 15 palabras seguidas ya vistas | 10.539 y 8.285 | Casi todo, fuentes y campos de ejemplo (§4) |

## 3. Los mismos conceptos

- Entre capítulos, con coseno ≥ 0,4: 42 párrafos (17.197); de 0,3 a 0,4: 79 (37.838). Leí 15 pares: repetían 3 de los 8 de arriba (U-N2.6:116 ← U-N2.2:248; U-N1.5:432 y U-N4.9:466 ← U-N1.2:536) y ninguno de los 7 de abajo. Estimo 6.000 a 12.000.
- Leí 14 bloques de cinco conceptos candidatos (inyección en U-N1.3 y U-N1.10; contexto en T-N2.1.1 y T-N2.7.1; unidad de trabajo en T-N1.5.2 y T-N2.1.3; migración en T-N2.3.1 y T-N2.8.1; `record` en U-N1.0, U-N1.1 y U-N1.4). Cada uno responde otra pregunta y remite al dueño por id: no sobra.
- Dentro del capítulo, ≥ 0,35: 88 párrafos (33.043). Lo más claro es la parte 2 repetida en la parte 4 de la misma sección (10; 4.223).

## 4. El aparato que se repite

| Qué | Medida | Juicio |
| --- | --- | --- |
| Bloque «Fuentes» de la parte 7 | 69.156 (3,9 %); 259 URL, 70 repetidas dentro del mismo capítulo (≈ 18.700) | Sobra la repetida: la segunda vez alcanza la sigla, como hace U-N4.1 (`MS-RM`) |
| Cita completa en línea, fuera de «Fuentes» | 186 URL (14.145) y 122 «consultada el…» (3.414) | Sobra: está otra vez en «Fuentes» |
| Versión y entorno (`10.0.403` 143 veces en 25 capítulos, la imagen, `Directory.Packages.props`) | 247 cláusulas; 35.178, y 31.393 después de la primera del capítulo | Sirve una vez por capítulo. La forma corta ya existe: «Las de EJ-N4.1; puerto 5082» (U-N4.1:286) |
| Procedencia de la corrida («corrida del 2026-12-09», «revisión pendiente: se fija con el commit…», digest) | 99 cláusulas; 10.632 | Sobra: es del `README.md` del ejemplo y de las notas |
| Parte 3: «En C1…» que dice que no hay diferencia | 47 de 84 párrafos; 9.424 | `PL` §5.2 pide el párrafo sólo si hay diferencia |
| Parte 3: filas «No aplica» | 151 filas (15.678); 47 secciones con 2 o más (109 filas; 10.363) | `PL` deja juntarlas en una fila: ≈ 5.000 |
| Salvedades (`SIN VERIFICAR` 186 veces; pendientes) | 522 cláusulas; 64.814 | No lo juzgo: es del practicante |
| Puntero a `SALIDA.md` | 461 menciones | Sirve: es M5 |

## 5. Lo que propongo quitar

≈ 85.000 a 105.000 (5 a 6 %), sin que el lector aprenda menos:
1. Fuentes repetidas en el capítulo y cita doble: ≈ 36.000. Pide ajustar la carta 019 §5.
2. Versión y entorno después de la primera del capítulo: 15.000 a 20.000.
3. Procedencia de la corrida: ≈ 10.600.
4. Fórmulas de la parte 3: hasta 14.400.
5. Paráfrasis entre capítulos: 6.000 a 12.000.
6. Código del mismo ejemplo: 1.900 seguros; hasta 12.000 con remisión (rol 3).

**Guías 2 a 7:** la fuente, entera una vez por capítulo y después por sigla; el entorno, una vez; la procedencia de la corrida, al `README.md`.

## 6. Lo que no pude medir

- La paráfrasis con otro vocabulario: TF-IDF no la ve.
- El §4 mide cláusulas enteras, que también enseñan: es un techo.
- La apertura mide 126.238 (4.855 por capítulo, contra 1.228 del piloto). No medí cuánto repite a sus secciones.

## 7. Un error probable en `Largo.medida.md`

Da 39.241 de comentarios HTML. Mi recuento sólo llega a 38.873 si cuenta como comentario dos tramos de U-N4.1 (24.227 desde :264 y 2.728 desde :119), que abre la marca literal `<!--Blazor:`. Los comentarios reales de una línea son ≈ 8.300 (`<!-- etapa 6 -->`: 5.344); 18 son notas a la presidencia (1.868).
