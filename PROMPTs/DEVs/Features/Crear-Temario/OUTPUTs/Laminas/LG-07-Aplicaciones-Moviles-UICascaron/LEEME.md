# LG-07 2.1 · Aplicaciones móviles con UICascaron — la pizarra de la guía 7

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

Una **pizarra** que reúne en una sola hoja **todos los capítulos y todos los temas** de la guía 7, con el lenguaje del mapa-simple: un descenso vertical por pasos, de la pregunta que abre («¿Cómo anota la cuadrilla un problema sin señal?») al hallazgo que recibe la API de la guía 1. Rehace la lámina 1.1, que era un resumen del recorrido, según el pedido de quien pidió del 2026-12-08 a las 20:41 (carta `EXP2/evidencia/018-carta-laminas-como-pizarra.md`, fase 1187). Es un **borrador para la revisión de quien pidió**.

- **Archivos:** `LG-07.def.json` (la definición, fuente única), `LG-07.svg` (generado), `LG-07-pantalla.png` (2400 px de ancho), `LG-07.png` (impresión, 3600 px de ancho), `Generadores/lg07.py`, `Generadores/verificar_lg07.py`, `recortes/` (lo que se miró: `comp-` al componer, `rev-` al revisar y `apl-` al aplicar), `Revision.md` y `Aplicacion.md`. `version-1.1/` guarda todo lo de la 1.1 (definición, SVG, PNG, generadores, recortes, `LEEME.md`, `Revision.md` y `Aplicacion.md`).
- **Fuentes:**
  - `BR/Guias/07-Aplicaciones-Moviles-UICascaron/Trazado.md`: §1 (la ficha: para quién, qué deja, qué hay que saber antes, rutas, metodologías B y C), §2 (el índice: las 8 unidades, sus 32 temas y la pregunta de cada capítulo), §4 (las remisiones), §5 (las dos plantillas) y §6 (el concepto: la pregunta que abre, el artefacto de cada pregunta y los 18 elementos con su texto exacto).
  - `ART` 2.1.1, §5.7.1 (L1232-L1295): la línea «qué es · qué no es» de cada tema, los criterios de la metodología B («como agente quiero registrar un bache sin señal», «sin cámara, el botón no aparece», «sin señal queda pendiente», «al volver se envía una vez», todos ILUSTRATIVOS en `ART`).
  - UICascaron en `e63fe48` (repo público): `Demo/src/UICascaron.Content/declaracion-del-contenido.json` (la caja del paso 4, literal), `Demo/src/UICascaron.Shell/MauiProgram.cs:L24-L52` (la caja del paso 2) y `MAUI-Framework-Developer-Guide.md:L1346-L1348` (`MFG`: qué hace cada clase de acción, la rama del paso 6), leídos con `git show e63fe48:…` el 2026-12-08.
  - El molde: `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`.
- **Método:** el de LC-00. La definición va en JSON; `Generadores/lg07.py`, sólo con la biblioteca estándar, escribe el SVG; Inkscape lo pasa a PNG; `Generadores/verificar_lg07.py` lo verifica. El SVG nunca se edita a mano.
- **Alcance:** nada privado. Ni hosts, ni servicios propios, ni la base de conocimientos. UICascaron sí se nombra.

## El molde: el mapa-simple

Cómo cumple la pizarra cada punto de la carta 018 §1:

| # | Lo que pide el molde | Dónde está en LG-07 |
| --- | --- | --- |
| 1 | Una frase arriba con el arco de la guía | «cómo se desciende desde un panel que no anda sin red hasta un toque que deja el hallazgo en la API de la guía 1: …», el recorrido de los títulos de la §2; debajo, la pregunta que abre (§6), «qué deja» (§1), «Antes de esta guía» y las siglas |
| 2 | Un descenso por pasos: a la izquierda «Paso n» y su pregunta; al centro el artefacto, en caja gris monoespaciada, con flecha al siguiente; a la derecha un ejemplo del caso | Los 8 capítulos son los pasos 1 a 8, en el orden de la §2. La pregunta es la del capítulo (§2, en cursiva). El artefacto es el de la pregunta en el concepto (§6). Los ejemplos van entre comillas y con la marca ILUSTRATIVO, salvo la cita de la idea del caso del paso 8, que va «de la fuente» |
| 3 | Todos los temas del capítulo, con el id en chico y una línea de qué es o qué no es | Los 32 temas, con viñeta, el título en negrita, el id a 18 px y una línea sacada de `ART` §5.7.1 (columna «qué es · qué no es») |
| 4 | Ramas donde el concepto se abre | Paso 1: «Aquí la app se abre en dos»: por «Tienda», el contenedor nativo (→ paso 2); por «Canal firmado», el contenido (→ pasos 3 y 5). Paso 5: «Al verificar el índice»: firma mal, ROJO; firma bien, VERDE, a staging (T-N13.5.2 y T-N13.5.1). Paso 6: «Cada acción tiene su clase»: SoloLocal, Encolable y SoloEnLinea, con lo que hace cada una (T-N13.6.4; `MFG:L1346-L1348`) |
| 5 | Notas al costado con «qué no es» | Tres «contenedores» y arranque en frío (paso 2); Blazor Hybrid: no es esto (paso 3); predicado de compatibilidad (paso 4); semilla y staging (paso 5); carta muerta y «¿en nombre de quién?» (paso 6). Caja gris clara de borde punteado |
| 6 | Malo frente a bueno | En los ocho pasos (el del paso 2, con el criterio de U-N13.2: «distingue lo que registra el contenedor de lo que registra el contenido», `ART:L1287`), con el criterio de `ART` (por ejemplo, «Malo: Blazor Hybrid… no se puede bajar sin reinstalar · Bueno: Blazor WebAssembly en un HybridWebView») |
| 7 | Lo que contiene un artefacto, en una lista dentro de su caja | Cada caja central lleva su lista; las dos plantillas de la guía (trazado §5) van como notas con sus campos en los pasos 4 y 5 |
| 8 | Los ciclos que se realimentan | Tres vueltas: «Sin “Listo”, vuelve a la anterior» (paso 5), «sin respuesta: otra pasada cada 30 s, con espera exponencial» (paso 6) y, en punteado, del paso 7 al 5: «se realimenta: lo que salió roto no se baja de versión; se corrige hacia adelante, pasa otra vez la compuerta y sale por el canal firmado del paso 5 (T-N13.5.3)». Cada rótulo de vuelta va junto a su flecha: la flecha sale del rótulo |
| 9 | Remisiones como etiquetas chicas | Etiquetas redondeadas a 18 px («→ guía 1, U-N1.10», «→ Entorno, U-N6.2 y U-N6.3»…), tomadas de la ficha (§1) y de las remisiones (§4), todas las de la §4 que tocan a la 7 |

**Estilo:** fondo blanco, texto negro, cajas gris claro (`#EEEEEE`), líneas finas, DejaVu Sans y DejaVu Sans Mono. El único color son el rojo y el verde de «Malo» y «Bueno». Cuerpo de 22 px como mínimo en la versión de pantalla (23 px los títulos de tema y los ejemplos, 24 px las preguntas, 31 px los pasos); ids, marcas y etiquetas a 18 px.

## Zonas

Lienzo de 2400 × 6523 px (la versión de pantalla es 1:1). Columnas: izquierda 40–880 (paso, pregunta y temas), centro 925–1465 (artefacto, ramas, vueltas y la API), derecha 1525–2360 (ejemplo, malo y bueno, notas y remisiones). El alto de cada paso es el de su columna más alta.

| Zona | Alto (y) | Qué muestra |
| --- | --- | --- |
| Cabecera | 40–743 | Título, la frase del arco, la pregunta que abre, qué deja, «Antes de esta guía» y las siglas de la pizarra (E5, PdC-8, RL, PR, runner, Diagnóstico). A la derecha, «El teléfono en dos capas»: el contenido con el HybridWebView, el puente, el contenedor con base local y outbox, «Canal firmado» que entra por arriba, «Tienda» por abajo y la API de la guía 1 a la derecha |
| Paso 1 · U-N13.1 | 743–1322 | Por qué otro cliente; la tabla «por tienda / por el canal» y la rama |
| Paso 2 · U-N13.2 | 1322–2001 | El contenedor nativo; `MauiProgram` y los permisos del manifiesto |
| Paso 3 · U-N13.3 | 2001–2783 | El contenido; la versión activa servida al HybridWebView |
| Paso 4 · U-N13.4 | 2783–3470 | El puente; la declaración del contenido en `e63fe48`, literal |
| Paso 5 · U-N13.5 | 3470–4222 | Actualizar sin tienda; el índice firmado, la rama rojo y verde, y la vuelta atrás |
| Paso 6 · U-N13.6 | 4222–5028 | Sin red y con cuenta; la fila en el outbox, la rama de las tres clases de acción y el reintento |
| Paso 7 · U-N13.7 | 5028–5650 | Probar la app; la compuerta con el rojo provocado y la vuelta que se realimenta |
| Paso 8 · U-N13.8 | 5650–6308 | Integración; el hallazgo con su autor, la API de la guía 1 y su base |
| Pie | 6308–6483 | La metodología B y C, la leyenda y el rótulo |

## Cobertura

Las 8 unidades (U-N13.1 a U-N13.8) y los 32 temas de la §2 del trazado están en la definición y se dibujan, en el orden de la §2, con T-N13.5.4 antes de T-N13.5.2. Los 18 elementos del concepto (§6) se dibujan con su texto exacto. El verificador lee del trazado mismo, no de una copia, tanto los ids de la §2 como los 18 elementos de la §6.

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg07.py              # LG-07.def.json -> LG-07.svg
LG07_PRIVADOS=<términos separados por comas> python3 Generadores/verificar_lg07.py    # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-07.svg --export-type=png --export-filename=LG-07-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-07.svg --export-type=png --export-filename=LG-07.png --export-width=3600
```

- Toda corrección va en `LG-07.def.json`: `arco` (con `siglas`) y `vista` (la cabecera), `pasos` (uno por capítulo, con `temas`, `artefacto`, `rama` —`texto`, `disposicion` «columnas» o «lista» y `opciones` con `titulo`, `texto`, `flecha` y `a`—, `vuelta`, `realimenta`, `orden_centro`, `ejemplo`, `malo_bueno`, `notas` y `remisiones`), `pie`, `concepto` (la copia de los 18 elementos, que el verificador compara con la §6), `columnas`, `tipografia` y `paleta`.
- El alto es automático: cada columna se apila y el paso toma el alto de la más alta.
- La medida del texto es la de LC-00: la tabla de anchos de DejaVu, copiada de `LC/Generadores/lc00.py`, con su margen del 3 %.
- En la aplicación de la revisión, los renders tardaron 1,5 s (pantalla) y 2,5 s (impresión), dentro de los 60 s.

## Verificación

`verificar_lg07.py` importa el generador y usa su misma maquetación. Once controles:

1. **Cobertura:** cada id de unidad y de tema de la §2 del trazado está en la definición y en el dibujo, en el orden de la §2. Si falta uno, rojo.
2. Los 18 elementos del concepto se leen de la §6 del trazado, la definición los copia igual y se dibujan con su texto exacto.
3. Ningún renglón se sale de su caja o de su ancho.
4. Todo queda dentro del lienzo, entre márgenes.
5. No hay superposiciones entre cajas y bloques de texto.
6. Las conexiones van a elementos que existen.
7. Nada privado (hosts, servicios propios, la base de conocimientos, direcciones IP), en la definición y en el dibujo.
8. Cuerpo de 22 px como mínimo; ids, marcas y etiquetas de 18 px.
9. El rótulo exacto de la carta 018 §3.
10. Todo ejemplo sin fuente lleva ILUSTRATIVO.
11. Fondo blanco y sólo DejaVu Sans y DejaVu Sans Mono.

Resultado: **VERDE**, 227 cajas, 493 renglones, 20 conexiones; cobertura 8 de 8 unidades y 32 de 32 temas.

**Prueba de que da rojo** (2026-12-08, sobre copias de la definición en un directorio temporal): sin T-N13.6.3, rojo por cobertura y orden; sin el paso U-N13.7, rojo (12 fallas); con un host en un tema, rojo por privado; con un renglón monoespaciado de 60 caracteres, rojo por desborde (310 px); con el elemento 12 cambiado, rojo por concepto; con el cuerpo a 20 px, rojo por tamaño; con otro rótulo, rojo; con la columna derecha encima del centro, rojo por superposición. Sin cambios, verde.

**Prueba del control 2** (aplicación de la revisión, 2026-12-08, sobre copias en un directorio temporal): con «Outbox: espera la señal» cambiado por «Outbox: espera señal» en toda la definición, **rojo** (2 fallas: la lista no es la de la §6, y no se dibuja el elemento 11); con sólo el elemento 12 de `concepto` cambiado, rojo (1 falla); sin cambios, verde. Antes de la aplicación, el primer caso daba verde, porque el control leía los elementos de la definición.

## Decisiones y apartamientos

| # | Concepto o carta | Qué se hizo | Motivo |
| --- | --- | --- | --- |
| D1 | El método de LC-00 parte de `lc00.py` copiado y adaptado (carta 014 §2.1) | Se copió la tabla de anchos y la medida de texto; la maquetación es nueva | La pizarra es un descenso vertical de alto libre, no la grilla A2 de LC-00. Sigue el método: definición, generador, verificador y SVG que no se toca |
| D2 | La 1.1 era A3 apaisado con el teléfono como figura central | El teléfono en dos capas queda como figura de la cabecera, a la derecha; el cuerpo es el descenso | El molde pide el descenso por pasos, y el «qué se ve primero» del trazado (§6) se sigue viendo primero, arriba |
| D3 | La pregunta de cada paso | Se usa la del capítulo en la §2 (en cursiva), no la versión corta de §6 | La §2 es la que lee el novato al abrir el capítulo; la de §6 queda en el artefacto, que es lo que deja |
| D4 | El paso 7 y la realimentación | La vuelta punteada sale de la compuerta (paso 7) y entra al índice firmado (paso 5), con el rótulo «lo que salió roto no se baja de versión; se corrige hacia adelante, pasa otra vez la compuerta y sale por el canal firmado del paso 5 (T-N13.5.3)» | El ciclo es de la guía: no hay «bajar de versión» (T-N13.5.3, `ART:L1273`) y la plantilla de publicación lleva «corrección hacia adelante o retirada» y el commit de origen (trazado §5). La palabra «se realimenta» la pide la carta 018 §1.8 |
| D5 | El artefacto del paso 4 | La declaración real de `e63fe48`: `compatibleConPuente ">=1.1.0 <2.0.0"`, `requires` vacío y las cuatro capacidades en `optional` | En `HEAD` el rango es `>=1.4.0`; la guía cita `e63fe48` (`ART` §0) |
| D6 | El artefacto del paso 6 | Los campos de la fila (clave, dueño, estado) salen de T-N13.6.2 y T-N13.6.3; el formato de la caja es de la pizarra | `ART` no da el esquema de la tabla |
| D7 | Los ejemplos | Todos ILUSTRATIVOS, salvo la cita de la idea del caso del paso 8 (`IDEA:L119-L120`, vía `ART`), que lleva «de la fuente» | La carta pide ILUSTRATIVO cuando el ejemplo no sale de una fuente. Los criterios de la metodología B ya son ILUSTRATIVOS en `ART` |
| D8 | La API | Bloque gris más oscuro con «API de la guía 1» y «WebAPI · Web API REST con OpenAPI», en la cabecera y al pie del paso 8 | Se conserva la decisión A2 de la 1.1, cotejada con LG-01 y LG-02 |
| D9 | El tamaño | 2400 px de ancho y 6329 de alto; la impresión, a 3600 px | Carta 018 §1. Sin límite de alto |
| D10 | Las plantillas de la guía (trazado §5) | Como notas con sus campos, en los pasos 4 y 5 | Son «lo que contiene» un artefacto de la guía (molde, punto 7) |
| D11 | Metodologías B y C | En el pie, con sus remisiones; en los pasos 1, 4 y 6, la etiqueta «→ guía 3, U-N7.3 (con B)» | Trazado §1, «Por variante de metodología» |
| D12 | Las ramas de los pasos 5 y 6 | En el 5, los rótulos de la flecha van dentro de la caja («Firma mal: ROJO», «Firma bien: VERDE»), y «Bajar no es aplicar…» (elemento 8) pasa a la caja VERDE; en el 6, las tres clases van en lista, con un tronco | En 540 px, «firma mal» y «firma bien» se leían como una sola frase; «SoloEnLinea» no entra en una columna de un tercio. Lo que hace cada clase sale de `MFG:L1346-L1348`, la fuente de T-N13.6.4 en `e63fe48` |
| D13 | Las siglas | Van en la cabecera, bajo «Antes de esta guía», y no en la leyenda del pie | El novato encuentra RL-6 en la cabecera y E5 en el paso 8: la glosa tiene que estar antes. Ocupa la franja que quedaba vacía. Fuentes: `ART:L167` (E5), `L1500` (PdC-8), `L429-L434` (RL), `L130` (PPS), T-N13.2.3 (Diagnóstico) |
| D14 | El código de las cajas | Paso 4: la declaración literal de `e63fe48`, con `"capabilities"` y el `rango` de cada entrada, partida en renglones; paso 2: con `var s = builder.Services;` | Lo que la caja dice «(e63fe48)» tiene que ser literal |

## Control de cambios

| Versión | Fecha | Quién | Qué cambió |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor de LG-07 | Primera composición desde el concepto del trazado (§6) |
| 1.1 | 2026-12-08 | aplicador de LG-07 | Aplica H1 a H5 de la revisión 1.1 y rechaza H6 (en `version-1.1/`) |
| 2.0 | 2026-12-08 | compositor, revisor y aplicador de LG-07 (fase 1187, carta 018) | Rehecha como pizarra: los 8 capítulos como pasos y los 32 temas. La aplicación toma los 9 hallazgos de `Revision.md` (ver `Aplicacion.md`): el control 2 lee los 18 elementos del trazado; remisiones U-N4.10, U-N4.9 y T-N5.7.1; la realimentación con ancla; ramas en los pasos 5 y 6; un arco que dice el descenso; código literal; las siglas; malo y bueno en el paso 2; conectores y rótulos de vuelta junto a su flecha |
| 2.1 | 2026-12-12 | compositor de las marcas (D45) | La definición suma `excepciones_a_construir`: T-N13.8.4 nombra EJ-N4.18, que tiene salida, pero lo que su marca deja a construir es la respuesta a la pregunta U-2 a UICascaron. Rótulo «LG-07 2.1 · pizarra · 2026-12-12», también en el verificador. El dibujo no cambia salvo el rótulo |
| 2.2 | 2026-12-19 | aplicador de texto B de la guía 7 (fase 1956; D96 y D97) | UICascaron 0.5.3: las líneas de T-N13.2.2 (cinco permisos, la cámara pedida en el uso, el estilo por defecto reemplazable), T-N13.4.2 (camera.capture en el catálogo; si falta, la pantalla la oculta o la explica) y T-N13.6.5 (el desbloqueo sólo con FcDesbloqueo=Sistema; por defecto no se ofrece), pares de las filas del temario aprobadas por el PO (#722). Rótulo 2.2, también en el verificador. Verde en los once controles, con la lista de términos privados. Alto: 6.530 px (antes 6.523). Renders: pantalla 1,4 s e impresión 2,4 s |
| 2.3 | 2026-12-20 | aplicador de texto B de la guía 7, parte 2 (fase 1180; D101) | UICascaron 0.5.3, parte 2: las líneas de T-N13.4.4 (la foto existe, opcional, corrida con el puente simulado en EJ-N13.13; audio, video, ubicación y GPS, vibración y teselas sin señal, A CONSTRUIR) y de T-N13.8.4 (el outbox reintenta fotos enteras, sin tus; la cola reanudable en la app, A CONSTRUIR), en lugar de las preguntas U-1 y U-2, ya respondidas; el motivo de `excepciones_a_construir` dice lo mismo. Rótulo 2.3, también en el verificador. Verde en los once controles, con la lista de términos privados. Alto: 6.586 px (antes 6.530). Renders con `armado/laminas/render.sh`: pantalla 1,7 s e impresión 2,4 s |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`.

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). D16: el control 7 lee `LG07_PRIVADOS` y da rojo «SIN LISTA» si está vacía.
