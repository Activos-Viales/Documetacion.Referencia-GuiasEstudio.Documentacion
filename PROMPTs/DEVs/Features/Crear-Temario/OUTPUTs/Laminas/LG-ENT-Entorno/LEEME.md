# LG-ENT · Entorno, contenedores, Git y CI — pizarra del complemento de entorno

## Índice

1. [Qué es](#qué-es)
2. [El molde](#el-molde)
3. [Zonas](#zonas)
4. [Cobertura](#cobertura)
5. [Cómo se genera](#cómo-se-genera)
6. [Verificación](#verificación)
7. [Decisiones](#decisiones)
8. [Control de cambios](#control-de-cambios)

## Qué es

Una pizarra que reúne **todos los capítulos y todos los temas** del complemento de entorno en una sola hoja, con el lenguaje del mapa-simple. Responde, de arriba abajo, a la pregunta que abre el complemento: «¿Cómo levanta el sistema en una computadora que nunca lo tuvo?». Es un **borrador para la revisión de quien pidió** (versión 2.0, 2026-12-08; fase 1187, carta `EXP2/evidencia/018-carta-laminas-como-pizarra.md`).

- **Archivos:** `LG-ENT.def.json` (la definición, fuente única), `LG-ENT.svg` (generado), `LG-ENT-pantalla.png` (2.400 px de ancho), `LG-ENT.png` (impresión, 3.600 px de ancho), `Generadores/lgent.py` y `Generadores/verificar_lgent.py`, `recortes/` (los detalles mirados al componer, `c01` a `c05`), `recortes-revision/` (`r01` a `r07`), `recortes-aplicacion/` (`a01`, `a02` y `a05`), `Revision.md` y `Aplicacion.md`.
- **La 1.1** (la lámina-resumen de la fase 1139, de 11 preguntas) está entera en `version-1.1/`: definición, SVG, PNG, LEEME, revisión, aplicación, generadores y recortes de su revisión.
- **Fuentes:** `CT/OUTPUTs/Bitacoras-Redaccion/Guias/Complemento-Entorno/Trazado.md`, §1 a §6, y `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` 2.1.1, §5.8.1 (la 2.1.1 no cambió la §5.8.1) (la línea «qué es · qué no es» de cada tema y la tabla de unidades). Los dos ejemplos marcados «existente» salen de `LAB/Lab-Documentos/Lab-Documentos/Guides/Metodologia-Entorno-Desarrollo/Examples/N5-entornos-en-contenedores/README.md`, L11 a L16 (EJ-N6.7 es E5-3; EJ-N6.16 es E5-2; EJ-N6.17 es E5-6; EJ-N6.5 es E5-4).
- **Lo privado:** no nombra hosts, servicios ni productos propios.

## El molde

El de `LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`, punto por punto de la carta 018 §1:

| # | Lo que pide la carta | Dónde está en la pizarra |
| --- | --- | --- |
| 1 | Una frase arriba con el arco | «Cómo se pasa de un repositorio que comparten tres personas a un sistema que otra persona levanta desde cero…», sobre el título, como en el mapa-simple |
| 2 | Descenso vertical por pasos | Seis pasos, uno por capítulo (U-N6.1 a U-N6.6), en el orden de la §2 del trazado y en sus tres partes. Izquierda: «Paso n: nombre», su ficha (unidad, marca PPS, escenarios, ejemplos) y la pregunta identificadora con la barra gris. Centro: el artefacto, en caja gris monoespaciada, con la flecha al siguiente. Derecha: el ejemplo del caso vial entre comillas, con su marca |
| 3 | Todos los temas dentro de su paso | Los 20 temas, con el id en chico arriba, el título en negrita y la línea «qué es · qué no es» de `ART` §5.8.1 |
| 4 | Ramas donde el concepto se abre | Paso 1 y paso 3: B frente a C (`ART:L1331`); paso 2: volumen nombrado frente a bind mount; paso 4: etapa de compilación frente a etapa de ejecución; paso 6: qué decide la guía 2 y qué decide este complemento (`Trazado` §4) |
| 5 | Notas al costado con «qué no es» | «Lo que no tiene unidad» y «Escenarios» en la cabecera; «Un contenedor no es una VM»; «Las capas 1 a 4» (T-N6.3.1, `GEN:L288-L300`); «Mismo SDK no es misma imagen» (elemento 16 del concepto, con EJ-N6.16); H-2, «No es tema ni unidad: es una ficha de hueco»; el contraste de EJ-N6.2 |
| 6 | Malo frente a bueno | T-N6.1.3, T-N6.2.3, T-N6.3.4, T-N6.4.1, T-N6.4.2 y T-N6.5.2: los seis temas donde `ART` da el «no es» o el contraejemplo |
| 7 | Lo que contiene un artefacto | Cada caja central lleva su lista: el repositorio (historia, rama y PR, `.gitignore`, `.env.example`, licencia y los cinco campos de los avisos, `Trazado` §5), `compose.yaml` (servicio, etiqueta, volumen, `.env`, `healthcheck`, `depends_on`), la guía de instalación (antes, pasos, comprobación de E4, respaldo, avisos), el workflow (`on`, `jobs`, `runs-on`, `steps`) |
| 8 | Ciclos que se realimentan | La vuelta punteada del workflow de CI (paso 6) al repositorio (paso 1), con «se realimenta»: un PR en rojo no se integra y vuelve a su rama (evaluación de U-N6.6, «PR en rojo antes del merge») |
| 9 | Remisiones como etiquetas chicas | «→ guía n, …» para lo que este complemento toma de otras guías y «← la piden: …» para las que lo piden (`Trazado` §4), sin explicarlas |

**Estilo:** fondo blanco, texto negro (`#141414`) y gris (`#4A4A4A`), cajas gris claro (`#EDEDED`), líneas finas, DejaVu Sans y DejaVu Sans Mono. El cuerpo nunca baja de 22 px en la versión de pantalla (el verificador lo controla). Los títulos de paso van a 36 px, los de tema a 26, el cuerpo a 23 y las etiquetas, los ids y el monoespaciado a 22.

## Zonas

Lienzo de 2.400 × 8.268 px (pantalla). Columnas fijas: izquierda 40–960, centro 1000–1480, derecha 1540–2330; el carril de la vuelta va en x = 2368. El alto de cada banda es el de su columna más larga más 50 px.

| Zona | y (px) | Qué muestra |
| --- | --- | --- |
| Cabecera | 44–590 | Arco, título, subtítulo, pregunta que abre y tesis (izquierda); notas «Lo que no tiene unidad» y «Escenarios» (derecha) |
| Parte 1 | 590–4299 | Pasos 1 a 3 (U-N6.1 a U-N6.3): antes de la guía 1 |
| Parte 2 | 4299–6793 | Pasos 4 y 5 (U-N6.4, U-N6.5 con H-2) y la **Llegada**: la caja más grande, «Otra computadora: sistema desde cero (E4)», con la cláusula que la comprueba y lo que el lector tiene al llegar |
| Parte 3 | 6793–7655 | Paso 6 (U-N6.6), punteado por opcional, y la salida de la vuelta |
| Pie | 7655–8228 | Quién llega al complemento (RL-1 a RL-6, `Trazado` §1), «Cómo se lee» (nueve símbolos, con los códigos de la ficha) y el rótulo |

## Cobertura

El verificador lee la §2 del trazado en cada corrida y saca los ids de sus renglones de índice: **27** (U-N6.1 a U-N6.6, los 20 temas T-N6.k.j y H-2). Cada uno tiene que estar en la definición como id (paso, tema o nota) y dibujado como texto. Si falta uno, da rojo. Con la definición 2.0: los 27 están.

**Prueba aislada del control (R4)**, sobre copias de la definición fuera de la carpeta (variable `LGENT_DEF`):

| Falla sembrada | Resultado esperado | Resultado |
| --- | --- | --- |
| Se quita T-N6.2.4 | rojo en cobertura | `1 cobertura ROJO (2)`: «no está en la definición» y «no está dibujado»; salida 1 |
| Se agrega un término privado a un tema | rojo en privado | `9 privado ROJO`; salida 1 |
| Se agrega al repositorio un renglón monoespaciado de 60 caracteres | rojo en texto en caja | `3 texto en caja ROJO (1)` y `4 superposiciones ROJO (1)`; salida 1 |

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lgent.py                 # LG-ENT.def.json -> LG-ENT.svg
python3 Generadores/verificar_lgent.py       # sale con 1 si algo falla
timeout 60 taskset -c 23 inkscape LG-ENT.svg --export-type=png --export-filename=LG-ENT-pantalla.png --export-width=2400
timeout 60 taskset -c 23 inkscape LG-ENT.svg --export-type=png --export-filename=LG-ENT.png --export-width=3600
```

- Toda corrección va en `LG-ENT.def.json`: `meta` (arco, título, pregunta, tesis, rótulo), `notas_cabecera`, `partes` → `pasos` (pregunta, ficha, `artefactos`, `temas` con `es` y, si corresponde, `malo` y `bueno`, `guias`, `ramas`, `ejemplo` con su `marca`, `notas`, `remisiones`), el `destino` de la parte 2, el `ciclo`, `entrantes` y `leyenda`.
- La maquetación es automática: cada columna se apila hacia abajo y la banda toma el alto de la más larga. Las flechas del centro se encadenan solas de un artefacto al siguiente; la vuelta sale del artefacto que nombra `ciclo.de` y entra al de `ciclo.a`.
- El generador usa sólo la biblioteca estándar. Para partir renglones usa la tabla de anchos de DejaVu Sans (Book, Bold, Mono) de `LC-00-Conjunto/Generadores/lc00.py`, copiada sin cambios, con su margen del 3 %.
- **Render:** 2,40 s la de pantalla y 4,63 s la de impresión en la composición; 6,50 s y 11,72 s en la aplicación, con `timeout 60 taskset -c 23`. La de impresión entra en los 60 s, así que se entregan las dos.

## Verificación

`verificar_lgent.py` importa el generador y usa la misma maquetación que dibuja. Nueve controles:

1. **Cobertura** (el de la carta 018 §3): los ids de la §2 del trazado, en la definición y en el dibujo.
2. **Molde:** cada paso con pregunta, artefacto, temas con su línea y ejemplo con marca; cada «malo» con su «bueno»; la vuelta «se realimenta»; el rótulo exacto de la carta.
3. **Texto dentro de su caja.**
4. **Superposiciones:** ni cajas ni renglones se pisan, salvo una caja dentro de su madre.
5. **Conexiones:** cada flecha sale de una caja que existe y llega a otra, y sus extremos las tocan.
6. **Líneas:** ningún trazo cruza un renglón ni una caja ajena.
7. **Tamaño:** ningún texto bajo 22 px.
8. **Contraste** WCAG 2.1 de 4,5:1 o más contra su fondo (la fórmula y el umbral son los que cita `LC-00-Conjunto/LEEME.md`, «Fórmula de contraste»).
9. **Lo privado:** IP, rutas de máquina, URL y los términos de la variable `LGENT_PRIVADOS` (o `LC00_PRIVADOS`), separados por comas; la lista no se escribe en el archivo, igual que en LC-00.

**Resultado de la 2.0: verde** en los nueve controles, con la lista de privados cargada (11 términos). Son 162 formas, 383 renglones, 33 trazos y 17 conexiones.

**Lo que no se midió:** la relación entre el ancho estimado y el real (la medición R4 de LC-00) no se repitió para esta pizarra, porque la regla de render de la carta sólo autoriza exportar a PNG. El control 3 usa el estimador de LC-00, que allí nunca se quedó corto (máximo 0,969 real/estimado en Book y 0,952 en Mono); acá se miraron los recortes `c01` a `c05`, `r01` a `r07` y `a01`, `a02` y `a05` y ningún texto se sale de su caja a la vista. Queda [SIN MEDIR] para esta lámina.

## Decisiones

1. **Un solo descenso, no tres franjas lado a lado.** La 1.1 iba de izquierda a derecha en tres franjas; la pizarra baja como el mapa-simple, y las tres partes de la guía son cortes horizontales con su título («Parte 1 · Antes de la guía 1…»).
2. **El destino E4 va al final de la parte 2,** no al pie: es donde llega la cadena (compose.yaml → guía de instalación → otra computadora). El paso 6 empieza una cadena aparte, punteada, porque es opcional y se lee con la guía 2 (`Trazado` §2 y §6).
3. **La vuelta va del workflow al repositorio** y corre por un carril propio a la derecha, para no cruzar texto. Es la única vuelta: el ensayo de E4 entre pares queda como pregunta guía del paso 5, sin flecha, porque `ART` no dice qué se corrige si el ensayo falla.
4. **H-2 es una nota, no un tema:** el trazado la define como ficha de hueco («no es tema ni unidad»), y así la muestra.
5. **Ejemplos.** Los de los pasos 1, 2, 4, 5 y 6 son ILUSTRATIVOS, con datos inventados del caso (catálogo de tipos de activo, tramos, bacheo). El del paso 3 es EJ-N6.7, que existe, y lo dice. El malo del T-N6.3.4 cita EJ-N6.16 (la etiqueta «fija» `sdk:8.0.425` apunta hoy a otro contenido) y no la republicación de `postgis/postgis:18-3.7`, que el trazado deja ILUSTRATIVA hasta que la mesa la capture.
6. **Versiones.** Docker Engine 29.10.1 y Compose v5.8.1 van con «las confirma el piloto», y la imagen de PostGIS como «candidata, SIN VERIFICAR», como en la tabla de versiones de `Trazado` §3. `sdk:10.0.404` y `aspnet:10.0.15` se nombran como lo que usa EJ-N6.9, no como el SDK del repositorio.
7. **Remisiones de entrada.** La carta pide remisiones a otras guías; se suman también las de entrada («← la piden») en los pasos 1, 2, 3, 5 y 6, todas las de `Trazado` §4, «Lo que otras guías toman de esta», y las rutas de lectura en el pie, RL-1, RL-2 y RL-3 por separado, porque el complemento se lee mandado desde otras guías (`Trazado` §1 y §4). El paso 4 no tiene ninguna.
8. **P3, P4 y la rama SDD de la lámina 5** no tocan a esta lámina. **P5** (el artefacto igual en todas): la caja central gris monoespaciada.
9. **Tamaño:** el cuerpo a 23 px y los ids a 22, por encima del mínimo de 22; el ancho de pantalla, 2.400, y el de impresión, 3.600.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | compositor (carta 014, §3.1) | Lámina-resumen de 16 elementos en tres franjas (en `version-1.1/`) |
| 1.1 | 2026-12-08 | aplicador (carta 014, §3.3) | Aplicación de la revisión H1 a H7 (en `version-1.1/`) |
| 2.0 (composición) | 2026-12-08 | compositor (carta 018, §3) | Rehecha como **pizarra**, con el molde del mapa-simple: seis pasos con sus 20 temas, H-2, ramas, notas, malo frente a bueno, contenido de los artefactos, la vuelta «se realimenta», remisiones y la llegada E4. Generador y verificador nuevos; el verificador suma el control de cobertura contra la §2 del trazado y queda en verde |
| 2.0 (aplicación) | 2026-12-08 | aplicador (carta 018, §3) | Revisión H1 a H8, las ocho aplicadas (`Aplicacion.md`): la nota del SDK cita EJ-N6.16 y EJ-N6.17 pasa a T-N6.3.2; «archivo versionado» en T-N6.4.2; EJ-N6.7 con el bit de ejecución; L-3 explicada y los códigos de la ficha en «Cómo se lee» (símbolo nuevo `ficha` en el generador); nota «Las capas 1 a 4»; remisiones de entrada de los pasos 1, 2 y 3 y RL-1 a RL-3 por separado; «8 h de trabajo y 7 días corridos»; temario 2.1.1 y recortes. Verificador en verde |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`.

## Cierre de la cohesión (armado de las láminas, vuelta 1)

2026-12-10, armador (carta 037 §3.5; `Cohesion/Decisiones-Presidencia.md`). D14: T-N6.2.2 dice «Versión fija: postgis/postgis:18-3.7», como el capítulo, sin «la mesa de escritura». D16: rojo «SIN LISTA». SVG y PNG regenerados.

## Fase 1400 (D34: sin el trazado)

2026-12-10, armador de láminas del retrabajo. El pie decía «Fuentes: el trazado del complemento de entorno (§1 a §6)…», que el lector no tiene. Ahora cita el complemento publicado: «el complemento de entorno (capítulos U-N6.1 a U-N6.6 y sus temas) y el temario 2.1.1, §5.8.1». La clave pasa de `meta.fuentes` a `meta.pie_fuentes` (`lgent.py` la dibuja): «fuentes» es el metadato que el armado poda, y éste se dibuja. Cambia el SVG en ese pie (mismo alto); PNG con `armado/laminas/render.sh`. El verificador suma un control: ni la definición (sus valores; una ruta a `Trazado.md` es metadato que el armado poda) ni el SVG citan el trazado. Fallas plantadas en copias, en rojo; con la lista vacía, rojo.
