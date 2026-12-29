# El largo: código y tablas (lector §1.3, fase 1235)

**Método.** Un script partió los 27 capítulos `G1/U-N*.md` (1.774.967 caracteres hoy) en bloques y tablas, y comparó cada bloque con `RG/Ejemplos/01-Clean/` (2.103 archivos fuente y 35 `SALIDA.md`). Leí el contexto de cada bloque grande de U-N3.2, U-N4.4 y U-N2.7 (313.350); el resto es muestreo por script.

**Resultado.** El largo no viene del código ni de las tablas: lo que sobra en ellos es ≈ 1,6 % de la guía.

## 1. Código: 411.962 en 531 bloques

| Clase | Bloques | Caracteres |
| --- | --- | --- |
| Archivo entero (≥ 90 % del archivo de `RG/`) | 138 | 229.931 |
| Parte de un archivo | 67 | 40.213 |
| Salida capturada | 168 | 79.505 |
| Órdenes, diagramas, plantillas | 158 | 62.313 |

- **Va entero porque se escribe a mano (M4).** En los tres capítulos, cada archivo se anuncia así: U-N3.2:104 y :933 («Lo escribe el lector a mano»), U-N4.4:160, :950 y :1190. Enteros: U-N3.2, 10 (37.994); U-N4.4, 18 (28.794); U-N2.7, 4 (6.346).
- **Casi no se reimprime.** Líneas ya impresas antes, en corridas de 5 o más: 8.825 (3,3 % del código fuente): 1.893 en el mismo capítulo y 6.932 de capítulos anteriores. Se cruza con el lector de redundancia: no sumarlo dos veces.
- **La parte con remisión ya se usa.** U-N3.2:1532 muestra un `diff` de 558 en lugar de `ApiConBase.cs` (5.442). Contraejemplo: U-N3.2:206 pega `TramosController.cs` entero (3.978) aunque :204 dice «cambian sólo los atributos»; frente a EJ-N3.16 son 10 líneas nuevas (940).
- **Lo que sobra.** Tramos de 8 o más líneas seguidas, dentro de un archivo entero, sin ningún identificador que la prosa del capítulo nombre: 16.255 (7 % de lo entero). Por tipo: pruebas 8.042, CSS 4.712, Razor 2.784, C# 717. Casos:
  - U-N3.2:1115, `Firma.cs` (4.400; 2.456 sin mención): recorre el JSON; el tema enseña qué compara la firma, y eso lo dice su comentario;
  - U-N4.9:1306, `panel.css` (10.683; 2.746);
  - U-N4.9:1588, `HojaTests.cs` (3.486; 1.697);
  - U-N4.4:1090, `Wizard.razor.css` (1.552; 1.025).
- **El indicador es sensible:** con corridas de 4 líneas da 37.570; con 15, 3.886.
- Nueve archivos enteros de 4.000 o más suman 60.237. La mediana de un archivo entero es 1.417.

## 2. Salidas: no sobran

79.505 en 168 bloques, con mediana 392. Sólo dos pasan de 2.000: U-N2.1:461 (2.800) y U-N3.2:1203 (2.715). Las 34 `SALIDA.md` citadas miden 1.189.250: se pega el 6,7 % (U-N2.7, 7 %; U-N3.2, 9 %; U-N4.4, 13 %). Ningún capítulo pega una `SALIDA.md` entera.

## 3. Tablas: 227.434 en 315

- **El 73 % lo pide `PL` §5.2:** «Escenario» (89 tablas, 81.517), «Malo | Bueno» (91; 52.181) y la plantilla del anexo (71; 31.705). En la muestra leída (U-N3.2:73-80, :628-633, :647-654) no repiten la prosa.
- **Filas «No aplica»:** 151 filas, 15.829, en las 89 secciones. Dicen por qué el tema no toca un escenario. Con una línea por sección se quitan ≈ 13.000 y se pierde el motivo.
- **Lista de verificación** (394 casillas, 30.729): 148 casillas (11.223) comparten la mitad o más de sus palabras con una fila «Bueno» o un punto clave de su sección. De 10 al azar, 6 repiten de verdad: ≈ 6.700. Es repetición de diseño (el criterio pasa a casilla): no propongo quitarla.

## 4. Frente a `MOD`

`MOD` mide 11.816: código 1.443 y tablas 1.614. La guía lleva por sección 4.629 de código (3,2 veces) y 2.555 de tablas (1,6 veces). De los 8.056 que una sección media le lleva a `MOD`, 3.186 son código, 941 tablas y 3.929 prosa. El código de más es el que M4 pide: `MOD` casi no tiene archivos a mano.

## 5. Propuesta

| Qué | Quitar | Confianza |
| --- | --- | --- |
| Tramos de archivos enteros que la prosa no nombra: la parte, y la ruta en `RG/` | 16.000 (4.000 a 38.000) | Media |
| Filas «No aplica» en una línea | 13.000 | Baja: se aprende algo menos |
| **Total** | **≈ 29.000 (1,6 %); de 17.000 a 51.000** | |

Para las guías 2 a 7, como borrador para la síntesis:
- El archivo que el lector escribe y el tema enseña va entero, una sola vez.
- El archivo que viene del paso anterior va como `diff`, con su ruta en `RG/` (como U-N3.2:1532).
- Del archivo de apoyo (ayudante de prueba, hoja CSS) de más de ≈ 4.000 va la parte que la prosa nombra, con su ruta. El umbral sale de los nueve casos de §1 y está sin probar.
- Las salidas, como hoy.

## 6. Lo que no medí

- Si el pasante teclea el archivo o lo copia de `RG/`: de eso depende que M4 exija el archivo entero.
- «Sin mención» es un indicador léxico: nombrar no es explicar, y se puede explicar sin nombrar.
- Los capítulos de la 1147 y la 1214. Cuando existan, archivos como el controlador de EJ-N3.16 pueden quedar impresos dos veces.
- Los 24 capítulos del muestreo no los leí enteros.
- Mi recuento de tablas (toda línea que empieza con `|`) da 227.434; `Largo.medida.md` da 218.273 sobre un total 6.300 menor.
