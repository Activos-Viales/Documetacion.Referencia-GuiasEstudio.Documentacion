# Largo: la refutación (fase 1235, rol 4)

Leí las tres notas, `Largo.medida.md`, `PL` y `MOL`, y volví a medir en los 27 `U-N*.md` (1.774.940). P = practicante, R = redundancia, C = código.

## 1. Caen

- **P, archivos enteros de U-N4.9 (−15.900).** `HojaTests` (:1645) lee `panel.css`, y el texto pega su salida («68 clases usadas; 75 definidas», :1685) y la de las siete pruebas (:650-659). Con la hoja o las pruebas a medias, el lector no obtiene esa salida. `RG/` es una rama local: se publica en la 1165. Rompe M4.
- **P, código que no escribo (−6.900).** U-N4.9:102: «Se escriben a mano ocho archivos: el proyecto del panel y sus `using` comunes…». U-N2.5:294 va «sin los `using`»: es un hueco de M4.
- **P, código repetido (−5.292).** Con `diff`: `Tramos.cs` de EJ-N1.22 (U-N1.10:1423) trae 39 líneas nuevas y dispersas (1.948 de 3.692); `AltaDeTramo.cs` (:1066) es el de la v1 partido por capas, que es lo que enseña la v3.
- **P, ocho tablas de la parte 3 (−6.000).** No son casi iguales: similitud entre pares, 0,10 a 0,41, y ninguna de sus 29 filas que aplican repite una anterior. Rompe G1.
- **C, «No aplica» en una línea (−13.000), y R, juntarlas (−5.000).** `PL` §5.2 pide el motivo. 93 de las 152 filas ya juntan escenarios, y ninguna tabla tiene dos con el mismo motivo.
- **R, procedencia de la corrida (−10.600).** `PL` §5.2, parte 4, pide «la revisión de cada captura, en una línea». 195 ya llevan hash; las 38 «revisión pendiente» (1.025) se cierran con el commit.
- **R, cita en línea (−14.145).** De 186 URL, 165 (12.785) son el destino de un enlace `[texto](url)`, que el lector no ve: quitarlas no acorta lo que lee y le saca el clic. Y 38 de 180 no están en el «Fuentes» de su sección.
- **R, código del mismo ejemplo (−1.900 a −12.000).** U-N1.6 muestra de EJ-N1.11 sólo lo que usa (`PL` §5.1), y es otro capítulo, que se lee solo.

## 2. Se sostienen en parte

- **P, habla del proceso (−4.600).** SIN VERIFICAR va en cada afirmación (M5; G2): sin el suyo, U-N4.9:788 da los 992 px por medidos. Se achica con la corrida en navegador que P pide. Sale lo repetido (:23 y :788).
- **P y R, «Fuentes».** La lista por capítulo contradice `PL` §5.2, parte 7; `MOD` es anterior a esa regla. Vale la sigla desde la segunda mención del capítulo (70 URL; ≈ 18.700 según R).
- **P, colas «consultada el…» (−3.400).** La fecha la piden `PL` §7 y G2: sale sólo donde «Fuentes» ya la trae. `<!-- etapa 6 -->` no se ve.
- **P, «Marca PPS» (−2.800).** La línea y el estado por tramo son de `PL` §5.1. Sobra la cita del Plan en U-N2.5:4 (461).
- **R, párrafo «En C1» (−9.424).** De 50 con la fórmula (11.520), 41 siguen con lo que cambia con SDD. Sale la fórmula: 2.300 a 3.700.
- **R, versión y entorno (−15.000 a −20.000).** De 99 líneas con `10.0.403` fuera del código, 74 están en «Precondiciones», «Dónde» o «Fuentes», que `PL` pide. Vale la forma corta dentro del capítulo. La cifra es un techo (R §6).
- **R, paráfrasis (−6.000 a −12.000).** Sale de 15 pares: floja.
- **C, tramos que la prosa no nombra (−16.000).** El indicador va de 3.886 a 37.570 según el umbral. Vale como regla de las guías 2 a 7 si `RG/` está publicado y el texto manda copiar el archivo; como poda de la guía 1, no.

## 3. Lo que queda

- **No se suman:** «Fuentes» está en P y R; «No aplica» y el código repetido, en los tres; `panel.css`, en P y C.
- **Sobrevive ≈ 30.000 a 55.000 (1,7 a 3,1 %; estimado):** siglas en «Fuentes», fórmula de C1, forma corta del entorno y paráfrasis. La sección media queda en ≈ 19.400.
- **La medida trae un ruido de ese tamaño:** 51.620 (2,9 %) son marcado que no se ve al publicar (40.002, destinos de enlace).
- **Lo que falta, suma:** la parte 5 tiene 416 preguntas; P halló 46 de 59 sin pista.

El largo está en la parte 4 (665.389) y la parte 2 (370.963): archivos enteros por M4 y un bloque por concepto. Ninguna propuesta lo baja sin cambiar `PL`.

**No medí:** los caracteres de las 70 URL repetidas, la paráfrasis, ni si el pasante teclea o copia de `RG/`.
