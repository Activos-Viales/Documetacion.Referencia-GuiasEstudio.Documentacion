# LG-04 · Guía 4 · Agentes, orquestación, skills y memoria — la pizarra de la guía (2.0)

## Índice

1. [Qué es](#qué-es)
2. [El molde: el mapa-simple](#el-molde-el-mapa-simple)
3. [Zonas](#zonas)
4. [Cobertura](#cobertura)
5. [Cómo se genera](#cómo-se-genera)
6. [Verificación](#verificación)
7. [Decisiones y apartamientos](#decisiones-y-apartamientos)
8. [Control de cambios](#control-de-cambios)

## Qué es

Una sola hoja que reúne **todos los capítulos y todos los temas** de la guía 4, como una pizarra. Se lee de arriba abajo. Arriba están el arco de la guía y la pregunta que abre el recorrido, con el ejemplo común. Después vienen seis pasos, uno por capítulo, y la grilla de `Comparacion.md`. Es un **borrador para la revisión de quien pidió** (2.0, 2026-12-08). Reemplaza a la lámina 1.1, que era un resumen de diez preguntas y está en `version-1.1/`.

- **Archivos:**
  - `LG-04.def.json` es la definición y la fuente única;
  - `LG-04.svg` es el SVG generado;
  - `LG-04-pantalla.png` mide 2.400 × 7.680 px;
  - `LG-04.png`, el de impresión, mide 3.600 × 11.520 px;
  - `Generadores/lg04.py` es el compositor y `Generadores/verificar_lg04.py`, el verificador.
- **Fuentes del contenido:**
  - `BR/Guias/04-Agentes/Trazado.md`, que da el índice y las preguntas (§2), los ejemplos por capítulo (§3), las remisiones (§4), los campos de las plantillas (§5) y el concepto de la lámina con sus 18 elementos (§6);
  - `ART` 2.1, §5.4.1, que da el «qué es · qué no es» de cada tema, los objetivos, la «Metodología», las «Guías» y las versiones;
  - el bloque G4 de `LC/LC-00.def.json`, porque la pregunta 9, los marcos y el ejemplo común se copian textuales.
- **Lo que no sale de una fuente** va marcado ILUSTRATIVO: los nombres de las funciones y de la skill del caso, y la corrida del paso 2.

## El molde: el mapa-simple

La pizarra copia el lenguaje de `LC/insumos/mapa-simple-referencia.png` (carta 018, §1):

| Rasgo del mapa-simple | Cómo está en la LG-04 |
| --- | --- |
| Una frase arriba que dice el arco | «cómo se pasa de un modelo que sólo escribe texto a un asistente que consulta un tramo y anota un bache, y cómo lo arma o lo organiza cada marco». Debajo va la pregunta de apertura del trazado (§6, elemento 2) |
| Un descenso vertical por pasos | «Paso 1» a «Paso 6», uno por capítulo, en el orden del trazado (§2) |
| A la izquierda, el paso y su pregunta | «Paso n: nombre», el id de la unidad en chico, siempre en el renglón de abajo, y la pregunta identificadora del capítulo (trazado §2) |
| En el centro, el artefacto en una caja gris monoespaciada, con flecha al siguiente | Las diez preguntas del concepto, cada una en su caja: título del artefacto, «Pn · pregunta» y lo que contiene. Las flechas bajan de P1 a P10 |
| A la derecha, el ejemplo del caso | «En el caso»: la pregunta del tramo T-12, la firma de la herramienta, la decisión de escalón, la skill del caso y el registro del bache en las dos familias |
| Los temas dentro de su paso | Los 17 temas, cada uno con su título, su id en chico, una línea de qué es y otra de qué no es (`ART` §5.4.1) |
| Ramas donde el concepto se abre | La pregunta 9 abre los pasos 4 y 5 en dos ramas, una por familia, que vuelven a juntarse en el paso 6 |
| Notas al costado con «qué no es» | La nota «Dos palabras que no se confunden» (herramienta frente a agente de código) y el «No es…» en cursiva de cada tema |
| Malo frente a bueno | Seis pares, en los pasos 2, 3, 4 y 6 |
| Lo que contiene un artefacto, en una lista | Cada caja gris lista sus campos o sus piezas, como el Product Backlog del mapa-simple |
| Ciclos que se realimentan | Dos flechas punteadas de vuelta a la «Lista del contexto», con «se realimenta» |
| Remisiones como etiquetas chicas | «→ guía n, U-…» en etiquetas con borde fino, sin explicar |

**El estilo:**
- fondo blanco, texto negro y cajas gris claro (`#efefef`), con líneas finas;
- el único color es el gris de lo secundario (`#4a4a4a`);
- DejaVu Sans para el texto y DejaVu Sans Mono para los artefactos;
- el cuerpo mide 24 px y nada baja de 22 px en la versión de pantalla.

## Zonas

1. **Cabecera.**
   - Arriba, la línea superior, el título (elemento 1), el arco y la pregunta de apertura (elemento 2).
   - A la izquierda, la nota de la apertura, la marca PPS y lo que hay que saber antes.
   - A la derecha, el ejemplo común con sus dos tareas (elemento 3, ILUSTRATIVO) y la leyenda.
2. **Paso 1 · U-N11.1.**
   - Temas: T-N11.1.1 (elemento 4) y T-N11.1.2 (elemento 5).
   - Cajas: P1 «Lista del contexto» y P2 «Firma de una herramienta».
   - Pregunta guía de T-N11.1.2.
3. **Paso 2 · U-N11.2.**
   - Temas: T-N11.2.1 a T-N11.2.3 (elementos 6, 7 y 8).
   - Cajas: P3 «Decisión de escalón», con la escalera (elemento 12); P4 «Ficha de agente»; P5 «Esquema de coordinación».
   - El bucle del agente vuelve a P1.
4. **Paso 3 · U-N11.3.**
   - Temas: T-N11.3.1 a T-N11.3.3 (elementos 9, 10 y 11).
   - Cajas: P6 `SKILL.md`, P7 `CLAUDE.md` y P8 «Decisión de mecanismo».
   - La memoria vuelve a P1.
5. **La bifurcación.**
   - A la izquierda, la pregunta 9 textual de LC-00 (elemento 13).
   - En el centro, P9 «Familia elegida».
   - A la derecha, las seis preguntas con que se lee cada marco (`ART` §5.4.1).
   - Debajo, dos ramas:
     - **Paso 4 · U-N11.4, construir** (elemento 14): T-N11.4.1 a T-N11.4.3, la caja «Familia: construir», el caso en los tres marcos (ILUSTRATIVO), las carpetas de ejemplos, malo frente a bueno sobre el motor y las remisiones de entorno y modelo;
     - **Paso 5 · U-N11.5, organizar** (elemento 15): T-N11.5.1 a T-N11.5.3, con la flecha de BMAD a Agent Skills (elemento 16), la caja «Familia: organizar», el caso con E7 y las dos skills (ILUSTRATIVO) y las carpetas.
6. **Paso 6 · U-N11.6.**
   - Temas: T-N11.6.1 a T-N11.6.3.
   - Caja: P10 `Comparacion.md`.
   - El registro del bache en las dos familias y la pregunta de cierre.
   - Debajo, la grilla (elemento 17): seis filas por nueve columnas, más la del marco. Las celdas que ya fija `ART` §5.4.1 van escritas; las demás, punteadas.
7. **Pie.** Las salidas a las guías 5 y 6 (elemento 18) y el rótulo.

## Cobertura

El verificador lee la §2 del trazado y saca sus 25 ids:
- las 6 unidades U-N11.1 a U-N11.6;
- los 17 temas T-N11.1.1 a T-N11.6.3;
- U-N1.5 y U-N8.1, que aparecen en el diagrama como prerrequisitos.

Cada id tiene que estar en la definición. Además, cada U-N11.k y T-N11.k.j tiene que ser un paso o un tema dibujado y estar escrito en la lámina. Si falta uno, da rojo; se probó quitando T-N11.5.2 (ver Verificación). U-N1.5 y U-N8.1 están como remisiones (T-N11.4.3 y paso 5).

Los ejemplos de cada capítulo van por id en una línea chica, según la tabla de capítulos del trazado (§3):
- **N11:** EJ-N11.1, 11.2 y 11.8 a 11.16;
- **N12:** EJ-N12.8 y 12.11 a 12.14.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg04.py                     # LG-04.def.json -> LG-04.svg
LG04_PRIVADOS="<lista>" python3 Generadores/verificar_lg04.py   # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-04.svg --export-type=png --export-filename=LG-04-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-04.svg --export-type=png --export-filename=LG-04.png --export-width=3600
```

- **Toda corrección va en `LG-04.def.json`.**
  - Los textos, los estilos (familia, peso, px y color), los colores y la geometría de las columnas y las ramas están ahí.
  - La definición tiene `cabecera`, `bandas` y `salidas`. Las bandas son de dos tipos: `paso` (temas, artefactos y bloques de la derecha) y `bifurcacion` (la pregunta, P9 y dos ramas).
  - Los bloques de la derecha son de estos tipos: `ejemplo`, `nota`, `malobueno`, `guia`, `texto`, `remision`, `carpeta` y `leyenda`.
- **El compositor es nuevo** porque el molde cambió: la 1.1 era una hoja A3 de zonas fijas.
  - Conserva el método de LC-00: definición en JSON, Python con la biblioteca estándar y SVG que no se edita.
  - La tabla de anchos de DejaVu y el estimador son los de `lc00.py`, copiados sin cambios.
  - La maquetación es en flujo: cada columna apila sus bloques y la banda toma el alto mayor.
  - Las flechas se calculan después, desde las cajas ya ubicadas.
- **El SVG está en unidades de pantalla** (2.400 de ancho). El PNG de impresión es la misma hoja a 1,5×.
- **Renders** del 2026-12-08: 1,48 s la pantalla y 2,56 s la impresión, dentro de los 60 s. No hubo bloqueo. Con otra medición corriendo en el mismo núcleo, subieron a 5,2 s y 8,5 s. Tras la aplicación (2.0 aplicada): 1,58 s y 2,76 s.

## Verificación

`verificar_lg04.py` importa el compositor y usa la misma maquetación. Tiene diez controles:

1. **Cobertura:** los 25 ids de la §2 del trazado (ver Cobertura).
2. **Inventario:** 32 entradas:
   - los 18 elementos del concepto con su texto exacto;
   - las diez preguntas con su artefacto;
   - los seis «Paso n:»;
   - «se realimenta»;
   - «Malo:» y «Bueno:»;
   - el rótulo.
3. **Texto dentro de su caja.**
4. **Superposiciones:** ninguna caja pisa a una hermana y cada hija queda dentro de su madre.
5. **Conexiones:** cada flecha va a cajas que existen y sus extremos las tocan.
6. **Contraste WCAG** de 4,5:1 o más contra el fondo real de cada renglón.
7. **Ningún texto bajo 22 px.**
8. **Cruces:** ninguna línea cruza un texto, y ninguna flecha atraviesa una caja que no sea su origen o su destino. Esta segunda mitad es nueva: la sumé cuando la bifurcación cruzaba la nota de las seis preguntas.
9. **Coincidencia con LC-00:**
   - BIF, RAMA-I y RAMA-D son iguales a G4-PREG, G4-MARCOS-1 y G4-MARCOS-2;
   - MON contiene G4-MON.
10. **Lo privado:**
    - siempre busca direcciones IP, URL y rutas de máquina;
    - también busca, en la lámina y en la definición, los términos de la variable `LG04_PRIVADOS`;
    - la lista no se escribe en el archivo, porque va a un repositorio público.

**Resultado de la 2.0: verde en los diez.** Son 177 cajas, 389 renglones, 100 trazos (15 flechas), 25 ids y 32 entradas. **Tras la aplicación: verde en los diez**, con 179 cajas, 437 renglones, 87 trazos (15 flechas), 25 ids y 32 entradas. Se corrió con la lista de la carta: hosts, MyAI, PushDispatch, la base de conocimientos y «de la casa».

**Prueba aislada del verificador.** Sembré una falla por vez en una copia fuera de la carpeta. Todas dieron rojo en su control:

| Falla sembrada | Control que dio rojo |
| --- | --- |
| Se quitó T-N11.5.2 | cobertura (3) |
| La bifurcación cruza la nota | cruces (3) |
| La letra chica baja a 20 px | tamaño (61) |
| Una palabra no entra en P1 | caja (1) |
| El gris secundario pasa a `#9a9a9a` | contraste (118) |
| Cambia el texto de la rama derecha | inventario (1) y coincidencia con LC-00 (1) |
| Se agrega «Ollama» como término privado | privado (1) |

**El estimador de ancho** se volvió a medir en esta lámina (R4), sobre el PNG de pantalla con `magick -trim`:
- con el renglón más largo de cada estilo, la relación entre lo real y lo estimado quedó entre 0,946 y 0,970;
- con los 40 renglones más largos de cuerpo, rama, pregunta de caja y monoespaciado, recortados justo al renglón, quedó entre 0,962 y 0,970.

El estimador sobrestima de 3 a 5 %, así que lo que verifica como dentro de su caja entra. Las primeras mediciones dieron valores por encima de 1, pero el recorte tomaba también el id que sigue al título del tema o el borde de la caja. Recortado justo al renglón, no apareció ninguno.

## Decisiones y apartamientos

| # | Qué | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| D1 | Formato | 2.400 px de ancho con el alto que hace falta (7.680). La impresión va a 3.600 px | Carta 018, §1. Reemplaza el A3 y la paleta de LC-00 de la carta 014 (§2, reglas 1 y 2). El único lazo de familia con LC-00 que queda son los textos textuales del bloque G4 |
| D2 | La pregunta del artefacto | Va dentro de la caja gris, debajo del título, como en la caja «Sprint Goal / ¿Qué queremos lograr?» del mapa-simple | Fuera de la caja, la flecha que baja de un artefacto al siguiente cruzaba la pregunta |
| D3 | Las diez preguntas por paso | P1 y P2 en el paso 1; P3 a P5 en el 2; P6 a P8 en el 3; P9 en la bifurcación y P10 en el 6 | La tabla de capítulos del trazado (§3) reparte así las preguntas de `N11` §3.2. Las P11 a P15 de `N11` no están en el concepto de la lámina. En su lugar, cada rama tiene una caja con el objetivo de su unidad (`ART` §5.4.1) |
| D4 | Pasos 4 y 5 como ramas | Salen de P9 y vuelven a juntarse sobre P10 | El trazado (§2, diagrama) dice que U-N11.4 y U-N11.5 no dependen entre sí y que las dos llevan a U-N11.6. La pregunta 9 es la bifurcación del concepto (elemento 13) |
| D5 | Los 18 elementos | Siguen todos, textuales, pero dentro del paso que les corresponde. Los elementos 4 a 11 son la primera línea de cada tema; la escalera (12) es la lista de P3; la grilla (17), el pie del paso 6 | La 1.1 los dibujaba como una fila de ocho piezas. La pizarra los pone donde se estudian |
| D6 | El contenido de las cajas | P1, FAM-C y FAM-O salen del objetivo de la unidad (`ART`); P4, P6 y P7, de los campos de las plantillas (trazado §5); P5 y P8, del tema (`ART` T-N11.2.3 y T-N11.3.3); P3, de la escalera y de la evaluación de U-N11.2 («decisión de escalón con su motivo») | Nada inventado. La lista de secciones de `CLAUDE.md` es criterio del trazado, y el trazado lo declara así |
| D7 | Los ejemplos de la derecha | La firma `consultar_defectos`, la skill `registrar-defecto`, la llamada `registrar_defecto(...)`, la decisión de escalón del paso 2 y los casos de los pasos 4 y 5 van marcadas ILUSTRATIVO | `ART` y el trazado no dan esos nombres. El caso (tramo T-12, bache en el km 3,2) sí está en `ART` T-N11.6.1 |
| D8 | «se realimenta» | Dos ciclos punteados vuelven a la «Lista del contexto». Uno es el bucle del agente, desde P3. El otro es la memoria que entra a la sesión siguiente, desde P7 | El primero sale de `ART` T-N11.2.1 («el modelo dirige el bucle») y del elemento 5. El segundo, de `ART` T-N11.1.1 («la memoria, que es una de las fuentes del contexto») y T-N11.3.2 («CLAUDE.md, que se carga en cada sesión»). El dibujo del ciclo es criterio del compositor |
| D9 | Malo frente a bueno | Seis pares, cada uno con su fuente en `ART` §5.4.1: (1) «Si alcanza una función, no se usa un agente»; (2) «más agentes no es mejor»; (3) «no es ponerlo todo en el prompt», con «el agente es el quién, la skill el cómo y el MCP el de dónde»; (4) «¿cuándo no conviene una skill?», cuya respuesta es el hook; (5) la suscripción nunca es el motor; (6) «no es elegir por popularidad» | La carta los pide «donde `ART` o el trazado dan el criterio». Donde no lo dan (pasos 1 y 5), no se inventó un par. En el paso 1 va la pregunta guía de T-N11.1.2 |
| D10 | Las versiones | Van en la línea de cada marco: `langchain` 1.5.2, `openai-agents` 0.26.2, `Microsoft.Agents.AI` 1.26.0, `bmad-method` 7.2.1 y Agent OS v3.0.0. Agent Skills dice «Versión: SIN VERIFICAR» | Son las de `ART` §5.4.1, que las fija con fecha. La lámina no agrega ninguna |
| D11 | La grilla | Las filas dicen «Agents SDK» y «MAF». Las de construir son blancas; las de organizar, grises. Desde la 2.0 aplicada, las celdas que `ART` §5.4.1 ya da van escritas: versión (las seis), orquestación (LangGraph; handoffs; los cinco patrones de MAF), memoria (Sessions; `AgentSession`), «se apoya en» (Microsoft.Extensions.AI; el CLI skills) y skill (`SKILL.md` en BMAD y Agent Skills). Las demás tienen un trazo punteado de «por completar» | Igual que la 1.1 (D7 y D8 de `version-1.1/LEEME.md`) en filas y colores; las celdas escritas, por H2 de `Revision.md`. Las columnas son las del elemento 17 |
| D12 | P3 y P4 de quien pidió | No se aplican. La guía 4 no tiene stack ni es la lámina 3 | Carta 018, §2 |
| D13 | P5 de quien pidió | Todo artefacto, y también las carpetas de ejemplos, va en la misma caja gris monoespaciada | Carta 018, §2 |
| D14 | Lo privado | El ejemplo común no nombra a ningún organismo. T-N11.6.1 dice «Ningún dato real del organismo» | `ART` T-N11.6.1 y la carta 018, §2. El verificador lo comprueba |
| D15 | La arista BMAD → Agent Skills (elemento 16) | Va dentro de la rama de organizar, como en la 1.1: una flecha de T-N11.5.1 a T-N11.5.3 y la línea «↓ BMAD 7 se instala como skills (T-N11.5.3)» | `ART` T-N11.5.3: «BMAD 7 se instala con este formato» |
| D16 | Hermanas | No tiene (trazado §6) | — |

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Lámina A3 desde el concepto del trazado (§6). Está en `version-1.1/` |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Aplicación de la revisión de la 1.0. Está en `version-1.1/`, con su `Revision.md` y su `Aplicacion.md` |

| 2.0 | 2026-12-08 | compositor y aplicador (carta 018, §3) | Pizarra: todos los capítulos y temas con el molde del mapa-simple. El aplicador aplicó H1 a H9 de `Revision.md` (casos de los pasos 4 y 5, celdas de la grilla, decisión de escalón del paso 2, orden de T-N11.3.3, los siete conceptos, siglas en la leyenda, arco, remisiones cortas, id de la unidad debajo del título) y rechazó H10. Detalle en `Aplicacion.md` |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`.

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). El paso 3 suma T-N11.3.4 «El prompt estructurado» y EJ-N11.17 (errata 2.1.3), con el texto de U-N11.3. D16: rojo «SIN LISTA» con `LG04_PRIVADOS` vacía. SVG y PNG regenerados.
