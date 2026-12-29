# LG-05 2.2 · Guía 5, Desarrollo con SDD: la pizarra

## Índice

1. [Qué es](#qué-es)
2. [Molde](#molde)
3. [Zonas](#zonas)
4. [Cobertura](#cobertura)
5. [Cómo se genera](#cómo-se-genera)
6. [Verificación](#verificación)
7. [Decisiones](#decisiones)
8. [Control de cambios](#control-de-cambios)

## Qué es

Es una sola hoja que reúne **todos los capítulos y todos los temas** de la guía 5 como una pizarra, con el lenguaje del mapa-simple. Pide eso quien pidió el 2026-12-08 a las 20:41: «que queden como una pizarra que reúna […] todos los conceptos como hice con esa imagen» (carta 018). Reemplaza a la 1.1, que resumía la guía en ocho pasos y dos vueltas y está guardada en `version-1.1/`.

- **Archivos:**
  - `LG-05.def.json`: la definición, fuente única;
  - `LG-05.svg`: generado;
  - `LG-05-pantalla.png`: 2.400 × 8.999 px;
  - `LG-05.png`: impresión, 3.600 × 13.499 px;
  - `recortes/`: lo que se miró al componer (`comp-*`), al revisar (`rev-*`) y al aplicar (`apl-*`);
  - `Revision.md` y `Aplicacion.md`: la revisión de la 2.0 y su aplicación.
- **Fuentes:**
  - `BR/Guias/05-Desarrollo-Con-SDD/Trazado.md`, la §2 (capítulos y temas en orden de lectura), la §1 (prerrequisitos, que dan las remisiones «Antes:»), la §4 (remisiones), la §5 (campos de las plantillas, que dan la lista de cada caja), la §6 (concepto, preguntas y textos) y la §9 (lo SIN VERIFICAR);
  - `ART` §5.5.1 y §5.5.2, para el «qué es · qué no es» de cada tema, la tabla del mapa en dos niveles con las columnas «Persona», «Asistente» y «Mapa-simple», y el objetivo de cada unidad;
  - `CT/OUTPUTs/Bitacoras/Nucleos/08-Desarrollo-Asistido-IA-SDD.md` §4, para los niveles, los antipatrones y el ejemplo RF-TRA-01, que es ILUSTRATIVO.
- **Molde:** `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`, mirado con Read.
- **Lo privado:** la hoja no nombra infraestructura propia. Para la IA local dice «servidor Ollama local».

Cada nodo de la definición lleva su `ancla` a la fuente, que no se dibuja.

## Molde

Lo que pide la carta 018 §1 y dónde está en la hoja:

| # | Pide | Dónde |
| --- | --- | --- |
| 1 | Una frase arriba con el arco de la guía | «Cómo una historia elegida para el período baja a una spec, y de la spec al código verificado contra ella, sin que cambie el descenso del producto.» Sale de `ART` §5.5.1 y `ART:L1021`. Debajo va la pregunta de entrada del trazado §6 |
| 2 | Un descenso vertical por pasos | Un paso por capítulo, en el orden de la §2 del trazado (pasos 1 a 5). **A la izquierda**, «Paso n: nombre», el id, la parte y la «Pregunta que responde». **En el centro**, la caja gris monoespaciada del artefacto. La flecha une los artefactos de la porción, desde «notas de research»; el mapa, el ciclo y la constitución son lo que deja el capítulo y no llevan flecha de cadena (Aplicación H2). **A la derecha**, el ejemplo del caso vial |
| 3 | Todos los temas, dentro de su paso | Cada tema tiene el título, el id en chico, una línea de qué es y «No es:», sacados de `ART` |
| 4 | Ramas | «Los dos niveles» (Producto y Porción), «En qué difiere de sus vecinos» (tres), los tres niveles, Research y Specify, y defecto de implementación frente a defecto de spec |
| 5 | Notas al costado | «Lo que se parece y no es», «Lo que decide la persona no se delega», «Sin ejemplo y SIN VERIFICAR», «La falsa completitud», «Cuándo sobra el ciclo», entre otras |
| 6 | Malo frente a bueno | En la constitución, la spec (RF-TRA-01, de N8 §4.2), las tareas y la deriva (antipatrones de N8 §4.4) |
| 7 | Lo que contiene cada artefacto | Una lista en cada caja: `spec.md`, `plan.md` y `tasks.md`, con los campos del trazado §5. Abajo, «Persona:» y «Asistente:», de las columnas de `ART` §5.5.1 |
| 8 | Los ciclos que se realimentan | Dos flechas de vuelta a trazos que salen de «spec actualizada». Una va a `spec.md` (carril interior) y la otra a `CLAUDE.md o AGENTS.md` (carril exterior). Las rotula «↺ se realimenta: …» |
| 9 | Remisiones | Pastillas chicas: «Antes:» con los prerrequisitos de cada paso, «→ guía 4, T-N11.2.2 subagente», el bloque de la guía 2, «→ Entorno, U-N6.6» y, en la banda, «7 y 8, tareas y Product Backlog: → guía 3». No explican nada |

El estilo es el del mapa-simple:
- fondo blanco, tinta `#111111` y cajas `#EBEBEB`;
- notas en `#F2F2F2` y barras grises a la izquierda de las citas;
- líneas finas, sin color;
- DejaVu Sans y DejaVu Sans Mono.

Ningún texto mide menos de 22 px en la versión de pantalla.

## Zonas

El lienzo mide 2.400 × 8.999 px. Las columnas, en x:
- izquierda (paso y temas): 40 a 880;
- carril de la bajada: x 900, entre la izquierda y el centro;
- centro (artefactos): 920 a 1.400;
- carriles de las vueltas: x 1.428 y 1.462;
- derecha (ejemplos, notas y remisiones): 1.500 a 2.360.

| Zona | y (px) | Qué muestra |
| --- | --- | --- |
| Cabecera | 40 – 367 | Título, la frase del arco, la pregunta de entrada, las dos partes y «Cómo se lee», que distingue «Paso n» (capítulo) de las fases del ciclo |
| Banda de producto | 367 – 922 | «Nivel de producto (numeración de la guía 3)»: ocho cajas con número, artefacto y pregunta (1, 2, 3, 4, 5, 6, 9 y 10–11). La última, «10–11 · Sprint Goal y Sprint Backlog: la historia elegida», va con borde. Debajo, la bajada: «Cada historia elegida baja a una spec…», con la flecha que baja por el carril izquierdo hasta «notas de research», en el paso 3 |
| Paso 1 · U-N8.0 | 922 – 2.608 | El mapa de la porción; T-N8.0.1 a T-N8.0.4; la tabla «Cada paso del ciclo, en el mapa-simple» |
| Paso 2 · U-N8.1 | 2.608 – 4.002 | El ciclo adoptado; T-N8.1.1, T-N8.1.3 y T-N8.1.2, en orden de lectura |
| Paso 3 · U-N8.2 | 4.002 – 5.646 | `CLAUDE.md o AGENTS.md`, notas de research, `spec.md` y spec corregida; T-N8.2.1 a T-N8.2.3 |
| Paso 4 · U-N8.3 | 5.646 – 7.065 | `plan.md`, `tasks.md` y el código de la tarea; T-N8.3.1 a T-N8.3.3 |
| Paso 5 · U-N8.4 | 7.065 – 8.846 | La matriz criterio → prueba, el bloque de la guía 2 (sin id), la revisión contra la spec y la spec actualizada, con las dos vueltas; T-N8.4.1, T-N8.4.3 y T-N8.4.2, en orden de lectura |
| Pie y rótulo | 8.846 – 8.999 | Fuentes y glosas (Research, Specify, Clarify, Build, porción, SDD). El rótulo dice «LG-05 2.0 · pizarra · borrador para la revisión de quien pidió · 2026-12-08» |

## Cobertura

Está toda la §2 del trazado: **5 unidades y 16 temas**, cada uno una sola vez y dentro de su paso.

| Paso | Unidad | Temas |
| --- | --- | --- |
| 1 | U-N8.0 | T-N8.0.1, T-N8.0.2, T-N8.0.3, T-N8.0.4 |
| 2 | U-N8.1 | T-N8.1.1, T-N8.1.3, T-N8.1.2 |
| 3 | U-N8.2 | T-N8.2.1, T-N8.2.2, T-N8.2.3 |
| 4 | U-N8.3 | T-N8.3.1, T-N8.3.2, T-N8.3.3 |
| 5 | U-N8.4 | T-N8.4.1, el bloque de la guía 2 (sin id), T-N8.4.3, T-N8.4.2 |

El verificador no copia la lista: la saca de la §2 del trazado cada vez que corre. Si el trazado cambia, la hoja da rojo hasta que se la ponga al día.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg05.py                     # LG-05.def.json -> LG-05.svg
LG05_PRIVADOS="<términos,separados,por,comas>" python3 Generadores/verificar_lg05.py   # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-05.svg --export-type=png --export-filename=LG-05-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-05.svg --export-type=png --export-filename=LG-05.png --export-width=3600
```

- **Toda corrección va en `LG-05.def.json`.** Hay cabecera, banda, bajada, pasos, vueltas y pie. Cada paso tiene filas, y cada fila tres columnas: `izq`, `cen` y `der`. Cada columna es una pila de elementos de estos tipos:
  - `paso`, `tema` y `texto`;
  - `nota` y `rama`;
  - `malobueno` y `ejemplo`, con `marca` o `fuente`;
  - `artefacto`, con `lineas`, `persona` y `asistente`;
  - `remisiones` y `tabla`.
- **Cómo se arma.** El alto de cada fila es el de su columna más alta. La flecha central une los artefactos en el orden en que aparecen, salvo los que llevan `"cadena": false` (lo que deja el capítulo). La bajada sale de `desde` y, si tiene `hasta`, llega al primer artefacto de la cadena por el carril `carril_x`; el generador corta si `hasta` no es ese primero. Las vueltas se declaran en `vueltas`: de qué caja salen, a cuál llegan, por qué carril y a qué altura relativa.
- **El generador.** Usa sólo la biblioteca estándar. La tabla de anchos por carácter de DejaVu Sans y el margen del 3 % se copiaron sin cambios de `LC-00-Conjunto/Generadores/lc00.py`. La maquetación es nueva.
- **Tiempos de render:** 7,0 a 7,8 s la de pantalla y 7,9 a 10,6 s la de impresión al componer; 1,8 a 5,5 s y 3,2 a 7,5 s al aplicar la revisión. Todo dentro de los 60 s. No hubo «BLOQUEO: render».

## Verificación

`verificar_lg05.py` importa el generador y verifica la misma maquetación que se dibuja. Tiene once controles:
1. **Cobertura:** cada `U-N8.k` y cada `T-N8.k.j` de la §2 del trazado está en la definición como paso o como tema, dentro de su unidad. Los pasos siguen el orden del trazado, y no sobra ningún id.
2. **Molde:**
   - está la frase del arco;
   - cada paso tiene su «Paso n» con la pregunta, un artefacto en el centro y un ejemplo a la derecha;
   - hay ramas, notas, malo frente a bueno, remisiones y un artefacto con su lista;
   - hay una vuelta con «se realimenta».
3. Cada texto queda dentro de su columna o de su caja, y dentro del lienzo.
4. Ningún bloque pisa a otro y ningún renglón pisa a otro.
5. Las flechas de la cadena, de la banda y de las vueltas unen ids que existen, y sus extremos tocan las cajas. Desde la 2.0, ningún trazo de la cadena atraviesa una caja de artefacto que no sea uno de sus extremos.
6. Contraste WCAG ≥ 4,5:1, con la fórmula de LC-00 (W3C, WCAG 2.1).
7. Ningún texto mide menos de 22 px.
8. Ninguna línea cruza un renglón.
9. Todo ejemplo, y todo malo frente a bueno, sin fuente lleva «ILUSTRATIVO».
10. Lo privado: busca IP, rutas de máquina y URL, más los términos de `LG05_PRIVADOS`. Esa lista no se escribe en el archivo, igual que en LC-00.
11. El rótulo es el de la carta 018 §3.

**Resultado: verde** en los once controles, con 8 términos privados pasados por la variable:
- 110 formas, 540 renglones y 72 trazos;
- 18 conexiones (la bajada y la cadena desde «notas de research»; el mapa, el ciclo y la constitución no tienen flecha de cadena);
- contraste mínimo de 8,86:1.

**Prueba aislada de cada control (R4).** Se rompió la definición de a una cosa por vez, en una copia, y el verificador dio rojo cada vez:

| Qué se rompió | Control que dio rojo |
| --- | --- |
| Se quitó T-N8.2.3 | 1 |
| Se cambió un id por uno que no está en el trazado | 1, con dos fallas: el que falta y el que sobra |
| Un estilo, a 18 px | 7 |
| El gris del texto, a `#AAAAAA` | 6, con 2,32:1 |
| Una IP en una cita | 10 |
| Un ejemplo sin marca | 9 |
| Una palabra más ancha que su caja | 3, por la columna y por la caja |
| Las vueltas, quitadas | 2 |
| Un texto en el eje central | 8: la flecha lo cruza |
| La bajada sin `hasta`, por el eje central (la ruta anterior) | 5, tres veces: atraviesa A-MAPA, A-CICLO y A-CONST; y 8 |

**Medición del ancho estimado (R4, repetida para esta hoja).** Se comparó cada renglón de 6 caracteres o más con la caja que da `inkscape --query-all`:

| Tipografía | Renglones | Real/estimado: mínimo | Mediana | Máximo |
| --- | --- | --- | --- | --- |
| Sans | 316 | 0,907 | 0,958 | 0,976 |
| Sans Bold | 109 | 0,921 | 0,957 | 0,972 |
| Mono | 54 | 0,919 | 0,952 | 0,968 |
| Mono Bold | 28 | 0,935 | 0,955 | 0,964 |

El estimador nunca se quedó corto: el control 3 no deja pasar un desborde real.

## Decisiones

| # | Qué | Decisión | Motivo |
| --- | --- | --- | --- |
| D1 | «Funcionalidades descubiertas» en la banda (carta 014 §1 lo deja al compositor) | **Se mantiene la caja 5**, como en la 1.1 | La banda repite sin cortes los pasos 1 a 6 de la guía 3 y sólo salta al 9. Los pasos 7 y 8, tareas y Product Backlog, son los que la porción reemplaza o no toca |
| D2 | De dónde sale la rama SDD (carta 018 §2) | De la caja «10–11 · Sprint Goal y Sprint Backlog: la historia elegida», con «Cada historia elegida baja a una spec» (`ART:L1021`, §5.3.1). La flecha llega a «notas de research», la entrada del ciclo, por un carril propio | Lo fija la carta. Resuelve el cruce de la 1.1 (pastilla 9 frente a 11): ahora sale de la historia elegida, como en LG-03. El carril, de la Aplicación H2 |
| D3 | Paso = capítulo; fase = tramo del ciclo | Los pasos 1 a 5 son U-N8.0 a U-N8.4. Las fases del ciclo (0 a 4 y las vueltas) van como artefactos en el centro, y se llaman «fase» en la tabla, las ramas y los ejemplos (Aplicación H1) | La carta pide un paso por capítulo. Así el ciclo de la 1.1 sigue entero, como cadena de cajas grises con «Persona» y «Asistente» |
| D4 | El centro de U-N8.0 y de U-N8.1, y la constitución | «mapa de la porción» (objetivo y evaluación de U-N8.0, EJ-N8.11) y «ciclo adoptado» (T-N8.1.3, con el nivel elegido), con «lo deja el capítulo» y sin flecha de cadena. `CLAUDE.md o AGENTS.md`, «una por proyecto: vale para todas las porciones», también fuera de la cadena | Son lo que esos capítulos dejan, no lo que produce cada historia. La constitución, de `ART` §5.5.1, fila 0 (Aplicación H2) |
| D5 | El bloque de la guía 2 | Va entre T-N8.4.1 y T-N8.4.3, sin id, sólo con remisiones | Trazado §2: es un bloque de remisión junto a la matriz. La dueña es la guía 2 |
| D6 | Orden de lectura | T-N8.1.3 antes de T-N8.1.2, y T-N8.4.3 antes de T-N8.4.2 | Lo decide el trazado §2 |
| D7 | Los tres niveles | Sólo lo que dicen las fuentes: Böckeler (todos los enfoques que encontró son spec-first), la meta Spec-Anchored del equipo (terminado, punto 6) y Spec-as-Source como la de menos evidencia. La tabla de decisión va SIN VERIFICAR | No se inventan definiciones que no estén en `ART` ni en N8 |
| D8 | Ejemplos del caso | Con fuente: E1 y E2 (`ART` §2.1), RF-014 (EJ-N8.1) y las citas del curso. ILUSTRATIVOS: ubicar la porción, el plan sin aprobar, la pregunta de Clarify, `tasks.md` y la matriz de E1, la regla de la constitución y el cambio de E2 | Carta 018 §1.2 y carta 002, regla 1. Los ids CA-TRA-01-2 y CA-TRA-01-3 son inventados, sobre el patrón de RF-TRA-01 |
| D9 | Siglas en la hoja | En las fuentes visibles, «el curso de SDD» en lugar de `CURSO`. Glosas en el pie. B, C, L-2, C4 y «etapa 4», escritos en llano (Aplicación H7) | V-NOV: el novato no conoce las siglas del temario |
| D10 | Tamaño | 2.400 px de ancho y 8.899 de alto; la impresión, a 3.600 | Carta 018 §1: el tamaño es libre |
| D11 | Los ids de unidad en el centro de los pasos | No se repiten | Ya están en el «Paso n», debajo del nombre |
| D12 | La numeración de la banda | La de la guía 3 (Trazado G3 §6), declarada en el título; la última caja, «10–11» | El mapa-simple numera el Sprint en 8 a 10 (`ART` §5.5.1, tabla); la banda copia a LG-03 (Aplicación H6) |

**Lo que queda para la coordinación:**
- **El cruce con LC-00 sigue abierto** (trazado §9.3, cruce 3). LC-00 dibuja la guía 5 con seis pasos.
- **La banda repite el texto de la guía 3** (pastillas 1 a 6 y 9 del trazado G3 §6). Si la pizarra de LG-03 cambia una pregunta, hay que cambiarla también acá.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Primera composición desde el concepto del Trazado G5 §6, con la pastilla 5 sumada (D1). Verificador de once controles, en verde |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Revisión aplicada (H1 a H6): bajada al paso 1 con puente, «sale del Sprint Backlog», marca azul SDD, leyenda de diez símbolos y pie en dos renglones. Verificador de doce controles, en verde. Guardada en `version-1.1/` |
| 2.0 | 2026-12-08 | compositor, revisor y aplicador (carta 018, §3) | Pizarra: todos los capítulos y temas con el molde del mapa-simple, verificador con control de cobertura. Revisión aplicada (H1 a H8 y H10; H9 en parte): «fase» para el ciclo, bajada por carril hasta «notas de research» y mapa, ciclo y constitución fuera de la cadena, «qué no es» de T-N8.1.2 y guía de T-N8.2.1 según la fuente, ejemplo vial en el paso 2, numeración de la banda, siglas en llano, nota de OpenCode y caja de la spec actualizada. Verificador de once controles, el 5 ampliado, en verde. Detalle en `Aplicacion.md` |
| 2.2 | 2026-12-20 | armador de láminas (D113) | Cambio de nombre de la variante: el título dice «Guía 5 · Variante: SDD ágil · el mapa en dos niveles» (antes «SDD continuo»); el rótulo pasa a «LG-05 2.2 · pizarra · 2026-12-20». El verificador pide «Variante: SDD ágil» (control 1) y el rótulo nuevo. SVG regenerado con `Generadores/lg05.py` y PNG con `armado/laminas/render.sh`; verificador en verde |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`. **2.1. Decisión 6:** el título dice «Variante: SDD continuo»; es la lámina complementaria de la guía 5. El control 1 (cobertura) da rojo contra `TR5` 2.2 (faltan T-N8.0.5, T-N8.0.6, T-N8.3.4 y T-N8.4.4): la cobertura de la guía 5 es de la LG-05E. Queda para la presidencia.

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). D14: las anclas «ART §…» de la definición dicen «temario, U-N8.0», «temario, N8», etc. D15: la cobertura mide su alcance, «Variante: SDD continuo»: la §2 de `TR5` menos los «Nuevos» de la §3, que son de la LG-05E, y el título tiene que decirlo. D16: rojo «SIN LISTA». El SVG no cambia.

## Fase 1400 (D34: sin el trazado)

2026-12-10, armador de láminas del retrabajo. El pie cita «guía 5 (capítulos U-N8.0 a U-N8.4 y sus temas)» en lugar del trazado. Las 31 anclas: §6 → «guía 5, «La lámina de la guía», lámina complementaria»; §2, capítulo k → «guía 5, U-N8.k−1»; §5 → la plantilla publicada; lo que la guía no desarrolla (prerrequisitos y preguntas abiertas de la variante) lo dice así, sin atribuírselo a la guía. Cambia el SVG en el pie (mismo alto). El verificador suma un control: ni la definición (sus valores; una ruta a `Trazado.md` es metadato que el armado poda) ni el SVG citan el trazado. Fallas plantadas en copias, en rojo; con la lista vacía, rojo.

## Lam4 (D39: lo que falta en «Antes:»)

2026-12-12, compositor txt. U-N8.4 suma U-N5.5 en «Antes:» («→ guía 2, U-N5.2, U-N5.3 y U-N5.5»), como pide su fila del temario («U-N5.5, para la E2E (EJ-N8.17)»). El control 13 detecta también los faltantes: cada unidad de otra guía que la fila pide como prerrequisito directo tiene que estar en el «Antes:» del paso; no cuentan las U-N8.\* ni las que la fila nombra como «su prerrequisito» de otra (U-N11.1 en U-N8.0, función `de_otra`). Con la definición anterior, rojo «U-N8.4: la fila del temario pide U-N5.5 y el «Antes:» no la nombra»; con la nueva, verde. El lienzo sigue en 2400 × 8995.
