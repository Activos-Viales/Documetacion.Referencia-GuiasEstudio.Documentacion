# LG-03 2.3 · Guía 3 · Desarrollo tradicional — la pizarra

| Campo | Valor |
| --- | --- |
| Versión | 2.1 · pizarra · ajuste tras la aprobación de quien pidió (2026-12-09, 10:55); la 2.0 era el borrador para su revisión |
| Fecha | 2026-12-08; 2.1, 2026-12-09 (fase 1325, carta `EXP2/evidencia/035` §2.3) |
| Fase y carta | 1187 (0d-bis); `EXP2/evidencia/018-carta-laminas-como-pizarra.md` §3, compositor |
| Fuentes | `BR/Guias/03-Desarrollo-Tradicional/Trazado.md` §2 (capítulos y temas), §4 (remisiones), §6 (las 15 pastillas), §9.1 y §9.2; `ART` 2.1.1 §5.3.1 (temas: «qué es · qué no es»); molde: `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png` |
| Versión anterior | `version-2.0/` (definición, SVG, generadores y LEEME de la 2.0); `version-1.1/` (la lámina del recorrido de la fase 1139, con su revisión y su aplicación) |

## Índice

1. Qué es · 2. El molde · 3. Zonas · 4. Cobertura · 5. Cómo se genera · 6. Verificación · 7. Decisiones · Control de cambios

## 1. Qué es

Una pizarra que reúne **todos los capítulos y todos los temas** de la guía 3 con el lenguaje del mapa-simple: un descenso vertical por pasos, un paso por capítulo, del problema del organismo a las tareas del equipo y al período que entrega y se realimenta. Sin límite de tamaño: 2.400 × 6.842 px en pantalla y 3.600 × 10.263 px en impresión.

## 2. El molde

Lo que se tomó del mapa-simple, punto por punto de la carta 018 §1:

| # | Mapa-simple | En LG-03 2.0 |
| --- | --- | --- |
| 1 | Frase del arco arriba | Bajo el título: «Cómo se desciende desde un problema del organismo hasta las tareas que implementa el equipo…» |
| 2 | Descenso por pasos: izquierda «Paso n» y pregunta; centro el artefacto en caja gris monoespaciada con flecha; derecha el ejemplo entre comillas | Ocho pasos, uno por capítulo (1 a 8 de la §2 del trazado). Flecha continua del paso 1 al 7 por el eje central. Cada pastilla lleva bajo su nombre, en gris, su pregunta del trazado §6 |
| 3 | Todos los temas, con su línea | Los 26 temas con su título, su id en gris y la línea «qué es · qué no es» de `ART` §5.3.1; el capítulo 8, con sus cuatro secciones sin id |
| 4 | Ramas | Derecha: tradicional frente a Scrum (T-N7.1.3) y los dos análisis en paralelo (T-N7.4.1): del funcional salen las historias y del técnico, las tareas técnicas; los dos terminan en el Product Backlog |
| 5 | Notas al costado con «qué no es» | Disciplina no es marco; Fuera de la Scrum Guide; El backlog está vivo; El hito («No es trabajo · No tiene duración»); El Sprint no aplica en un plan por horas |
| 6 | Malo frente a bueno | Problema (solución o dolor), visión (vaga), actor (rol o componente), porción vertical, Product Backlog, Sprint Goal (resultado o lista) |
| 7 | Lo que contiene un artefacto | Listas dentro de la caja: disciplinas, historia (Como…/CA-n), tareas por capa, backlog (Compromiso, Bloques, Horizonte), plan por horas, Planning (porqué, qué, cómo), plan de pruebas |
| 8 | Ciclo que se realimenta | Lazo a trazos desde la placa de la Retrospective (paso 7) al Product Backlog (paso 5), rotulado «se realimenta ↑» |
| 9 | Remisiones | Etiquetas chicas «→ guía n, id», las de la §4 del trazado, sin explicarlas |

Estilo: fondo blanco, texto negro, cajas `#EEEEEE`, líneas finas, DejaVu Sans y DejaVu Sans Mono. Cuerpo de 22 px como mínimo en pantalla (el verificador lo exige a todo texto).

## 3. Zonas

Coordenadas en px de pantalla (x0–x1).

| Zona | x | Qué lleva |
| --- | --- | --- |
| Cabecera | 40–1550 y 1600–2360 | Título, subtítulo («Lo dibujado a trazos es opcional para la PPS»), arco; a la derecha «Cómo leer esta pizarra (capítulo 0)», con período, Encuentro y terminado en una línea cada uno |
| Izquierda | 40–1000 | «Paso n: capítulo», id de la unidad, pregunta del capítulo y su glosa (de la §2 del trazado), los temas y sus remisiones |
| Lazo | 1022 | El lazo «se realimenta», a trazos, con su rótulo vertical en la franja del paso 6 |
| Centro | 1050–1550 | Cajas de 500 px: los artefactos, con las 15 pastillas del concepto (trazado §6) con su texto exacto y en orden |
| Derecha | 1600–2360 | Ejemplos con barra de cita y ILUSTRATIVO, ramas, notas, malo frente a bueno, la nota «Con C (guía 5): otra línea, como contraste», sin flecha (2.1; en la 2.0 era la bajada a trazos desde la pastilla 11), y remisiones |
| Pie | derecha | Rótulo: «LG-03 2.0 · pizarra · borrador para la revisión de quien pidió · 2026-12-08» |

Los pasos y sus artefactos centrales:

| Paso | Capítulo | Centro |
| --- | --- | --- |
| 1 | U-N7.1 | Disciplinas (esencial / opcional; Software remite a las guías 1, 2 y entorno) |
| 2 | U-N7.2 | Pastillas 1 a 3: Problema → Visión → Product Goal |
| 3 | U-N7.3 | Pastillas 4 a 6: Épicas → Funcionalidades descubiertas → Historia con criterios |
| 4 | U-N7.4 | Pastilla 7, Tareas por capa: una porción vertical (los dos análisis, a la derecha) |
| 5 | U-N7.5 | Pastilla 8: Product Backlog · refinamiento continuo |
| 6 | U-N7.7 | Plan por horas (gantt), de costado y fuera del eje, con los Encuentros como rombos y «Review: el Encuentro 3»; el eje pasa del backlog al período |
| 7 | U-N7.6 | Pastillas 9 a 15, la 11 a trazos; placa de la Retrospective a trazos y lazo |
| 8 | Pruebas (sin id) | Plan de pruebas de la línea |

## 4. Cobertura

- Unidades: 8 de 8. Temas: 29 de 29 (2.3: U-N7.8 y sus tres temas, del temario 2.5; control 16). Capítulo 8: sus cuatro secciones. Pastillas del concepto: 15 de 15.
- El verificador saca los ids de la §2 del trazado (33: 7 U y 26 T) y exige que cada uno esté en la definición **y** se dibuje. La línea de cada tema se compara con la fila de `ART` §5.3.1; hay dos adaptaciones declaradas en la definición (`adaptado`): T-N7.2.1 dice «el sistema actual» en lugar del nombre del sistema del organismo (trazado §9.2) y T-N7.5.2 no dibuja la sigla interna «(K9)».

## 5. Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg03.py                     # LG-03.def.json -> LG-03.svg
LG03_PRIVADOS=<términos separados por comas> python3 Generadores/verificar_lg03.py --trazado <Trazado.md de la guía 3>
timeout 60 taskset -c 23 inkscape LG-03.svg --export-type=png --export-filename=LG-03-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-03.svg --export-type=png --export-filename=LG-03.png --export-width=3600
```

- `LG-03.def.json` es la fuente: toda corrección va ahí. El SVG nunca se edita a mano.
- `lg03.py` es nuevo en la 2.0 (biblioteca estándar). Conserva de LC-00 la tabla de anchos de DejaVu y el método (definición → generador → SVG → PNG); la maquetación es de flujo: cada paso es una franja de tres columnas y su alto es el de la más larga.
- Render medido el 2026-12-08: 4,3 s en pantalla y 7,8 s en impresión, dentro de los 60 s; no hubo BLOQUEO. Tras la aplicación: 1,4 s y 2,5 s.
- La lista de lo privado no se escribe en el repositorio: va en la variable `LG03_PRIVADOS`. Sin ella el control sale rojo («SIN LISTA»).

## 6. Verificación

`verificar_lg03.py` usa la misma maquetación que dibuja y tiene trece controles (catorce desde la 2.1): cobertura (nuevo, carta 018), fidelidad contra `ART`, pastillas contra el trazado §6, molde (paso, pregunta, artefacto, ejemplo entre comillas, lazo, rótulo), texto dentro de su caja, textos y cajas sin pisarse, ninguna línea sobre un texto, conexiones a artefactos que existen, 22 px como mínimo, contraste WCAG de 4,5:1, lo privado, el ancho del lienzo y, desde la aplicación, las preguntas: cada pastilla lleva la pregunta del trazado §6, exacta, dibujada entera dentro de su caja.

**Resultado de la 2.0: verde** en los doce, con 360 renglones, 44 cajas y 56 líneas (22 conexiones). **Tras la aplicación: verde en los trece,** con 394 renglones, 42 cajas y 54 líneas (19 conexiones).

**Prueba aislada del verificador (R4).** Doce definiciones, cada una con una falla sembrada, y la definición sin cambios:

| Falla sembrada | Control que la marcó |
| --- | --- |
| Ninguna | ninguno: verde |
| Falta T-N7.6.4 | cobertura |
| U-N7.7 cambiada por un id que no existe | cobertura |
| Línea de T-N7.3.1 inventada | fidelidad |
| Pastilla 5 «Funcionalidades» | pastillas |
| Cajas de 300 px | caja (15) |
| Cuerpo a 18 px | tamaño |
| Rótulo del lazo corrido sobre el separador | líneas |
| URL en el rótulo | molde y privado |
| Lazo a un artefacto que no existe | molde y conexiones (antes de esta prueba, el generador se caía: se corrigió) |
| Gris del texto `#AAAAAA` | contraste |
| El nombre del sistema del organismo en un ejemplo, sin comillas | privado y molde |
| Sin `LG03_PRIVADOS` | privado («SIN LISTA») |
| Falta la pregunta de la pastilla 9 (aplicación) | preguntas |
| Pastilla 10 con la pregunta de `ART` («este Sprint») y no la del §6 (aplicación) | preguntas |
| Gantt de costado colgado de un nodo que no existe (aplicación) | conexiones |

**2.1: control 14, sin puente.** No hay bajada de una pastilla a la caja de C, ni un texto que diga que la historia «baja a una spec». **Verde en los catorce,** con 396 renglones, 42 cajas y 53 líneas (18 conexiones). Prueba aislada, con copias de la definición fuera de la carpeta: sin cambios, verde; con la bajada de vuelta (`alinear_con`), rojo; con el texto de la 2.0, rojo; la definición 2.0 entera, rojo en los dos. Las tres con salida 1.

Qué modelo malo pasaría la cobertura sola (R2): uno que escribiera los ids sin contenido. Por eso van juntos la fidelidad contra `ART` y la mirada del PNG, entero y en recortes (`recortes/cmp-*.png`).

## 7. Decisiones

| # | Qué se hizo | Motivo |
| --- | --- | --- |
| D1 | Un paso por capítulo (8), no por pastilla (15) | Carta 018 §1.2: «Cada capítulo (unidad) es un paso». Las 15 pastillas siguen en el eje central, con su texto exacto, repartidas en sus capítulos |
| D2 | El paso 6 es U-N7.7 y el 7 es U-N7.6 | Orden de la §2 del trazado: el Sprint usa los Encuentros. La glosa del paso 6 lo dice |
| D3 | La pastilla 13 vive en el Sprint, con «→ paso 8»; el paso 8 tiene su propia caja, «Plan de pruebas de la línea» | Así la cadena 9 a 15 queda entera (P5); el plan de pruebas es lo que deja el capítulo 8 (trazado §1) |
| D4 | La pastilla 14, Incremento, va en el paso 7 y no en el 5 | Nace al final del período. T-N7.5.3 lo avisa con una línea: «Su caja aparece en el paso 7» |
| D5 | Banda de disciplinas sin etapas | P4 de quien pidió. T-N7.1.4 queda como tema, con su línea |
| D6 | Disciplinas: Negocio, Producto y Proyectos esenciales; Sistemas y Procesos opcionales; Software remite | `ART` U-N7.1 y el trazado §3: «Ingeniería de Software no se marca aquí (sus prácticas son de N1, N5 y N6)» |
| D7 | Los Encuentros del gantt sin número | `ART` da las horas (16, 32, 51 y 60 h) y dice que la Review es «el Encuentro 3», pero no numera los otros. Las horas siguen **condicionales** (trazado §9.2): si el marco no cita el Plan de Trabajo, pasan a datos del marco como ILUSTRATIVO |
| D8 | Problema y Product Goal sin ILUSTRATIVO, con la etiqueta «según el Plan de Trabajo» | Salen de `ART` §5.3.1, que cita el Plan; también son condicionales (§9.2). El nombre del sistema del organismo no se dibuja |
| D9 | Ejemplos viales sobre E1 (alta de tramo) y E2 (bacheo) y marcados ILUSTRATIVO | Escenarios del trazado §1. Las ramas tradicional/Scrum, «El backlog está vivo» y el malo/bueno del backlog adaptan EJ-N7.1 (el mapa-simple) sin su dominio de reclamos (K13) |
| D10 | «Malo: Login, API, Base de datos» se dibuja | La carta 018 §1.6 pide malo frente a bueno donde `ART` da el criterio (Sprint Goal: «No es una lista de tareas»). En la 1.1 iba sólo al capítulo 0 por el tope de 20 elementos, que la 2.0 ya no tiene |
| D11 | **2.1:** el elemento 20 deja de ser una bajada. Es una nota con borde lleno, sin flecha y sin alinearse con la pastilla 11: «Con C (guía 5): otra línea, como contraste · El SDD (Spec Kit) parte de una funcionalidad, con un desarrollador y su agente. No baja de la historia elegida ni sigue este recorrido», con la remisión «→ guía 5, T-N8.1.1 (tabla B frente a C)». En la 2.0, la bajada a trazos salía de la pastilla 11 con «Cada historia elegida baja a una spec» | Despacho de la 1151, decisión 5: con el rediseño de la guía 5 (aprobado a las 10:55), las líneas «Con C» de la guía 3 quedan como contraste, sin bajada a spec ni puente, y la LG-03 deja de ser hermana de la LG-05. `TR5` §4, fila «Guía 3»: «Sólo como contraste, en la tabla B ↔ C … Ninguna sección la pide», dueña T-N8.1.1; `TR5` §1: la guía 5 «arranca de una funcionalidad en una frase … y no de una historia que baja de un Sprint». El trazado de la guía 3, §6, elemento 20, todavía dice la bajada: lo ajusta su texto (`TR` §4) |
| D12 | La pastilla 11 conserva «(a trazos: opcionales)» y además va a trazos | P5: el artefacto se muestra igual en todas las láminas |
| D13 | Lazo por la izquierda del eje, con rótulo vertical | A la derecha, la bajada a SDD de la 2.0 lo cruzaba; en la 2.1 ya no hay bajada, y el lazo queda donde estaba. El rótulo va en la franja del paso 6, donde la columna izquierda deja lugar |
| D14 | Ids de los temas a 22 px en gris (`#555555`), no más chicos | «En chico» frente a un título de 26 px, sin bajar del mínimo de 22 px |
| D15 | La pregunta de cada pastilla es la del trazado §6, no la de `ART` columna 3 bajo cada tema | El §6 define «los quince pasos, pregunta y pastilla» y es el lenguaje común con LC-00 y LG-05; las de `ART` dicen «Sprint» donde el §6 dice «período (Sprint)». Aplicación, H1 |
| D16 | La rama de los análisis queda sólo a la derecha | En el eje decía que los análisis van después de la historia; `ART:L1005` y el mapa-simple dicen que corren en paralelo. Aplicación, H3 |
| D17 | El gantt va de costado, a trazos desde el eje | El hito no es trabajo (trazado §6, elemento 18; mapa-simple). La hora del Encuentro 3 no se dibuja: `ART` no numera los Encuentros (D7). Aplicación, H4 y H6 |

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 2.0 | 2026-12-08 | compositor (carta 018 §3) | Rehecha como pizarra con el molde del mapa-simple: ocho pasos, 7 unidades, 26 temas, 15 pastillas, ramas, notas, malo frente a bueno, lazo «se realimenta» y remisiones. Generador y verificador nuevos (control de cobertura). La 1.1 pasa a `version-1.1/` |
| 2.0 | 2026-12-08 | aplicador (carta 018 §3) | Aplicados H1 a H6 de `Revision.md` (detalle en `Aplicacion.md`): preguntas del §6 en las 15 pastillas, malo frente a bueno del problema, rama de los análisis sólo a la derecha y sin ILUSTRATIVO, «Review: el Encuentro 3» en el gantt, remisión sin explicar y gantt de costado. Verificador con el control 13 (preguntas). Verde en los trece |
| 2.1 | 2026-12-09 | constructor (carta `EXP2/evidencia/035` §2.3, fase 1325) | El elemento 20 pasa de bajada a nota de contraste (D11), sin flecha y sin promesa a la guía 5; rótulo 2.1. En el generador, la caja `sdd` sin `alinear_con` va con borde lleno y sin `BAJA-SDD`; en el verificador, el control 14. Verde en los catorce; el alto no cambia (6.842 px). Renders: 4,0 s los dos. Recorte `recortes/a13-contraste-c.png` |
| 2.3 | 2026-12-21 | láminas del temario 2.5 | Suma el paso 9, U-N7.8 «El traspaso: entregar y recibir un sistema», fuera del eje como el 8 (`fuera_del_eje`): sus tres temas con la línea exacta del temario (T-N7.8.1 esencial; T-N7.8.2 y T-N7.8.3 complementarios), dos cajas («TRASPASO.md» con sus siete partes y «Recibido: levantado y verificado»), el ejemplo de `id1-i5` (EJ-N7.14) con sus tres defectos declarados (HC-9 en I5; el README de la integración que describe I2 en `id1-i3` e `id1-i4`; dos frases viejas en `id1-i5`), malo frente a bueno, la nota «Las dos puntas» y remisiones a la plantilla, a la RL-8, a T-N1.7.4, a T-N14.6.4 y a U-N1.9. Un renglón en «Cómo leer» (los pasos 8 y 9 fuera del eje). Extensión por la regla de §3.3: el paso es una figura que ya existía y el lienzo es de flujo; lo aprobado no se mueve. Verificador: control 16 (temario), con `--temario`. Verde en los 16; rojo con el temario 2.4 (4 fallas), con la definición 2.2 (5) y con la lista vacía. Alto 6.842 → 7.727 px; render 1,4 y 2,6 s. Recorte `recortes/a23-paso9-traspaso.png`. La 2.2 queda en `version-2.2/` (definición, SVG, generadores y LEEME) |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`. **2.2. Nota 4 de la 1325:** la nota 20 dice qué es C («C es el desarrollo con SDD de la guía 5, con Spec Kit…»); el control 14 lo exige (falla plantada: sin «C es», rojo). Decisión 13: sin «SDD estándar».

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). D14: la definición pierde `fuentes.trazado`; el verificador recibe el trazado con `--trazado` y da rojo sin él o si la ruta vuelve a la definición. El comentario de `lg03.py` deja de citar el despacho. El SVG no cambia.

## Fase 1400 (D34: sin el trazado)

2026-12-10, armador de láminas del retrabajo. Las cuatro «fuente» del paso 8 («trazado §4», «§5», «§2 y §9.4.1») citan la sección publicada: «guía 3, «Las pruebas en la línea tradicional», 8.1» a «8.4»; el «adaptado» de T-N7.2.1 cita «(guía 3, T-N7.2.1)». No se dibujan: el SVG queda igual. El verificador suma un control: ni la definición (sus valores; una ruta a `Trazado.md` es metadato que el armado poda) ni el SVG citan el trazado. Fallas plantadas en copias, en rojo; con la lista vacía, rojo.
