# LG-05E 1.5 · Guía 5, C: el SDD (Spec Kit) (pizarra)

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

Es la pizarra «C · SDD (Spec Kit)»: el ciclo de Spec Kit, de GitHub, desde la funcionalidad («quiero que el sistema haga esto») hasta la implementación y las pruebas, con lo que deja cada paso, y arriba el mapa de la estructura. Es el flujo de una persona con su agente, por funcionalidad (carta 028 §0.1). Quien pidió la pidió el 2026-12-09 («yo que vos, haria la lamina de "C, SDD (Spec Kit):" y me la mostras»), para ponerla al lado de la LG-05: los mismos pasos, la misma caja de artefacto y el mismo estilo (carta 028 §1, 09:23).

**La 1.1 corrige y suma; no rediseña** (carta 029, fase 1244). Corrige las tres observaciones de la verificación de la 1.0 (`BR/Guias/05-Desarrollo-Con-SDD/Notas/Rediseno/Verificacion.md`): converge no corre pruebas, las partes se cortan donde las corta el temario y la versión se fija con `--from …@v1.4.9`. Suma el id `T-N8.k.j` de cada concepto y una zona chica con el contraste SDLC ↔ SDD. El detalle, en el [control de cambios](#control-de-cambios).

**La 1.2 suma una columna: el árbol del proyecto** (carta 032, fase 1246). Quien pidió vio la 1.1 y pidió, a la derecha o a la izquierda, «un imagen que muestre la estructura toda junta de como quedaria el proyecto con sus carpetas, y ficheros, a modo de mapa concpetual», «con sus ficheros y partes». Va a la derecha del ciclo, de arriba abajo:
- el árbol de un proyecto con Spec Kit 1.4.9 y Claude Code: `.claude/skills/`, `.specify/` (la constitución, las plantillas, los scripts, el workflow y las opciones), `specs/NNN-…/` con sus ocho piezas, el código por capas (las seis de EJ-N1.11, la guía 1), las pruebas, la solución y `.gitignore`;
- cada archivo, con sus partes adentro: las secciones de su plantilla, con el nombre en inglés, como está;
- cada carpeta, archivo o parte, con la etiqueta del paso que lo produce (SK-0 a SK-9). Si un paso lo crea y otro lo completa, lleva los dos.

Cada nombre sale de un archivo abierto del clon de `v1.4.9`, y el verificador lo vuelve a abrir (control 16). La nota de fuentes es `BR/Guias/05-Desarrollo-Con-SDD/Notas/Rediseno/Lamina-LG-05E.v1-2.md`. El ciclo de la 1.1 no cambió.

**La 1.3 completa el árbol y ajusta dos notas; no rediseña** (carta 034 §2.1, fase 1251; `BR/Guias/05-Desarrollo-Con-SDD/Notas/Investigacion-SDD/Sintesis.md` §2):
- **el árbol suma los siete archivos que `specify init` deja en `.specify/` y que faltaban** (`Notas/Rediseno/Verificacion-3.md`): `memory/.constitution-template.json`, `scripts/bash/markdown_sections.py`, `workflows/workflow-registry.json`, `integrations/claude.manifest.json`, `integrations/speckit.manifest.json`, `integration.json` y `.gitignore`. Van uno por uno, con `integrations/` como carpeta. Con ellos, lo que el árbol pone con SK-0 es el inventario que afirman las pruebas de Spec Kit («Every file produced by specify init»): 21 archivos en `.specify/` y las 9 skills. El control 16g lo compara cada vez;
- **la nota «Lo que se parece y no es»** ya no dice que «estándar» es una convención apoyada en Böckeler, cuya frase habla del término «spec-driven development». Dice: «"Estándar" quiere decir aquí la herramienta abierta (MIT) que GitHub publicó el 2/9/2025 y mantiene con su personal y la comunidad; no es una norma de un organismo». Es la línea de `TR5` §2, abreviada: sale el final, «ni un consenso de la industria». **El título de la hoja no se tocó:** lo eligió quien pidió y está en pregunta (carta 034 §2.1);
- **la nota «Spec-first»** lleva la fecha de la fuente: «Böckeler (10/2025)».

La nota de fuentes pasa a ser `Notas/Rediseno/Lamina-LG-05E.v1-3.md`. El ciclo no cambió ni se movió.

**La LG-05 no se toca.** Queda como complementaria: «variante: el SDD del PO». Esta hoja la nombra sólo en una remisión («Otra variante del SDD: → LG-05 (complementaria)»).

- **Archivos:**
  - `LG-05E.def.json`: la definición, fuente única;
  - `LG-05E.svg`: generado;
  - `LG-05E-pantalla.png`: 3.400 × 7.763 px (1.3; en la 1.2, 7.649 de alto; en la 1.1, 2.400 de ancho), a escala 1:1;
  - `LG-05E.png`: impresión, 5.100 px de ancho (1,5×, como en la 1.1);
  - `recortes/`: lo que se miró al componer (`comp-*`; los de la 1.2, `comp-arbol-1` a `comp-arbol-3` y `comp-entera-1-2`); los de la 1.3, `comp-arbol-1-3-a` y `-b`, `comp-nota-estandar-1-3`, `comp-nota-specfirst-1-3`, `comp-pie-1-3` y `comp-entera-1-3`).
- **Fuentes:**
  - `BR/Guias/05-Desarrollo-Con-SDD/Notas/Rediseno/SpecKit.investigacion.md` (`SKI`): la §2 da los pasos, sus ids y lo que deja cada uno; la §3, las listas de las cajas; la §4, los agentes; la §5, proyectos existentes y cambios; la §6, quién orquesta; la §7, Böckeler y el curso;
  - Spec Kit 1.4.9 (etiqueta `v1.4.9`, commit `37ab63b`, 2026-12-08), releído para las citas literales de la hoja: `README.md`, `templates/*.md`, `templates/commands/*.md`, `docs/workflows/overview.md`;
  - la carta 028 §0 y §1, para el alcance: sin el puente a Scrum y sin el equipo;
  - (1.1) el trazado de la guía, `BR/Guias/05-Desarrollo-Con-SDD/Trazado.md` (`TR5`): la §2 da los ids `T-N8.k.j` y las dos partes; la §6, el tema de cada paso. El verificador lee la §2 cada vez que corre;
  - (1.1) el esquema SDLC ↔ SDD que mandó quien pidió (`CT/INPUTs/Equivalencia-Tracicional-Medologia-Tradicional-Vs-SDD.bmp`, leído y no tocado), del video «El fin del Vibe Coding: Crea software robusto con este método», canal MoureDev by Brais Moure, publicado el 2026-08-27. El título y el canal salen del oEmbed de YouTube; la fecha, del `publishDate` de la página. Procedencia: quien pidió, que vio el video (9/12 09:5x: «el autor plantea ese esquema en su canal»). Queda sin verificar el minuto en que aparece. La hoja arma su propia tabla y no reproduce la imagen;
  - (1.2) para el árbol, el clon de Spec Kit en `v1.4.9` (commit `37ab63b`): `templates/*-template.md` (las partes), `templates/commands/*.md` (qué escribe cada comando), `src/specify_cli/command_init.py`, `shared_infra.py`, `_init_options.py` e `integrations/claude/__init__.py` (lo que deja `specify init`), `docs/integrations/claude.md`, `docs/upgrade.md` y `workflows/speckit/workflow.yml`. Cada nodo de `arbol` lleva sus `fuentes` («`SK:ruta:línea`» y el texto buscado). El detalle, en la nota de fuentes;
  - (1.2) el esqueleto de la guía 1, `RG/Ejemplos/01-Clean/EJ-N1.11-Esqueleto/EJ-N1.11-Esqueleto.slnx`: las seis capas de `src/` y las cuatro de `tests/`. Va ILUSTRATIVO, con «Tramos» en lugar de «EJ-N1.11.Tramos».
  - (1.3) para los siete archivos, el mismo clon: `tests/integrations/test_integration_base_skills.py` (el inventario, `_expected_files` y `_SKILL_COMMANDS`) y `test_integration_claude.py`; `src/specify_cli/presets/_manager.py`, `markdown_sections.py`, `integration_state.py`, `integrations/manifest.py`, `workflows/catalog/_domain.py` y `workflows/engine.py`; `scripts/bash/common.sh`; `docs/presets/api.md` y `docs/overview/core.md`;
  - (1.3) para la línea de «estándar», la investigación de la fase 1250 (`BR/Guias/05-Desarrollo-Con-SDD/Notas/Investigacion-SDD/`, `IS`): el anuncio del blog de GitHub del 2/9/2025 (`IS/Fuentes.md`, I1-F01) y, del clon, `LICENSE` («MIT License / Copyright GitHub, Inc.») y `SUPPORT.md:14` («maintained by GitHub staff and the community») (I1-F02). La fecha de Böckeler, 15/10/2025, es la de I1-F03.
- **Molde:** la LG-05 2.0 (`LAM/LG-05-Desarrollo-Con-SDD/`), que sigue el mapa-simple (`LAM/LC-00-Conjunto/insumos/mapa-simple-referencia.png`).
- **Lo privado:** la hoja no nombra infraestructura propia. Para la IA local dice «servidor Ollama local».

Cada nodo de la definición lleva su `ancla` a la fuente, que no se dibuja.

## Molde

Lo que pide la carta 018 §1, con lo que cambia la carta 028 §3.6:

| # | Pide | Dónde |
| --- | --- | --- |
| 1 | La frase del arco | «Cómo una funcionalidad («quiero que el sistema haga esto») se vuelve una spec, la spec un plan y unas tareas, y las tareas un código que se contrasta con la spec hasta que converge: una persona con su agente, por funcionalidad.» Debajo, la pregunta de entrada, las dos partes y «Cómo se lee» |
| 2 | El mapa de la estructura, como zona propia (carta 028 §1) | En el lugar de la banda de producto de la LG-05. A la izquierda, seis capas en estratos, de arriba abajo: **quién orquesta** (con borde), la persona, el agente, los prompts estructurados y las skills, la memoria (la constitución) y los artefactos en el repo. A la derecha, la tabla «Las variantes, según quién orquesta»: Spec Kit (la persona), Spec Kit con un workflow (el CLI), Kiro (el producto) y BMAD 7.2.1 (la persona, con un agente guía) |
| 3 | Un descenso vertical por pasos | Un paso por comando de Spec Kit, **SK-0 a SK-9**, en el orden de `SKI` §2. A la izquierda, «Paso n: nombre · comando», el id, la parte y la «Pregunta que responde». En el centro, la caja gris monoespaciada de lo que deja. A la derecha, el ejemplo |
| 4 | Los conceptos, dentro de su paso | 19 conceptos con «qué es» y «No es:», cada uno con su id `T-N8.k.j` de `TR5` (1.1). También llevan id las capas (T-N8.0.5), las variantes (T-N8.0.6), las notas de BMAD (T-N8.1.1) y «Spec-first» (T-N8.1.2), las vueltas y el contraste SDLC ↔ SDD (T-N8.1.1) |
| 5 | Ramas | «¿Qué dice converge?»: «Converged» o «Tareas nuevas» |
| 6 | Notas al costado | «SIN VERIFICAR» (modelo local), «Sin "fuera de alcance"», «El motor» (AJ-4), «Lo que se parece y no es» (BMAD y «estándar») y «Spec-first» |
| 7 | Malo frente a bueno | En la constitución, en la spec y en quién pide las pruebas |
| 8 | Lo que contiene cada artefacto | Las secciones de las plantillas: `spec.md`, `plan.md`, `tasks.md` y `constitution.md`. Abajo, «Persona:» y «Agente:» |
| 9 | Los ciclos que se realimentan | V1: de converge a `tasks.md`, «implement y converge se repiten hasta "Converged"». V2: de converge a `spec.md`, «si cambia un requisito, primero la spec» |
| 9b | (1.1) El contraste SDLC ↔ SDD, zona chica debajo del mapa | Tabla propia de tres columnas (SDLC clásico, SDD moderno según el esquema, en Spec Kit 1.4.9) con las siete filas del esquema; nota «Lo que el esquema no dice» y la fuente. La fila de las pruebas dice que choca y que manda Spec Kit |
| 10 | Remisiones | → guía 4 (agentes, prompts y skills; memoria; BMAD), → guía 1 (arquitectura), → guía 2 (pruebas, E2E incluidas), → LG-05 (complementaria) y, desde la 1.5, → guía 8 (el equipo; hasta la 1.4, «guía aparte, A CONSTRUIR») |
| 11 | (1.2) El árbol del proyecto, como mapa (carta 032 §1) | Columna propia a la derecha. Carpeta en negrita mono, sin caja; archivo en caja gris con sus partes adentro, separadas por una línea fina; ramas finas sin flecha («está adentro de»); a la derecha de cada pieza, una pastilla con su SK, y en cada parte, su SK en gris. Abajo, la nota «Lo que no deja un archivo nuevo» (analyze, clarify y converge) |

El estilo es el de la LG-05, con la misma paleta y los mismos estilos copiados de `LG-05.def.json`: fondo blanco, tinta `#111111`, cajas `#EBEBEB`, notas `#F2F2F2`, líneas finas sin color, DejaVu Sans y DejaVu Sans Mono. Ningún texto mide menos de 22 px. El árbol (1.2) usa estilos propios, un poco más grandes porque tiene lugar: título de 34 px, nombres de 28 en mono negrita, partes de 24 en mono, glosas, lectura y etiquetas de 24.

## Zonas

Las columnas son las de la LG-05: izquierda, de 40 a 880; centro, de 920 a 1.400; carriles de las vueltas, en x 1.428 y 1.462; derecha, de 1.500 a 2.360. El mapa de la estructura usa dos columnas propias: de 40 a 1.220 y de 1.280 a 2.360. La zona de contraste (1.1), otras dos: de 40 a 1.560 (la tabla) y de 1.620 a 2.360 (la nota y la fuente).

**1.2:** el lienzo pasa a 3.400 px de ancho. El ciclo conserva sus 2.400 (`lienzo.ancho_ciclo`), con la cabecera incluida. Una línea vertical en x 2.410 lo separa del árbol, que va de 2.460 a 3.360. Sangría de 40 px por nivel, con la rama en x + 14. El pie y el rótulo van a lo ancho de todo el lienzo.

| Zona | y (px) | Qué muestra |
| --- | --- | --- |
| Cabecera | 40 – 492 | Título, arco, entrada, las dos partes con la versión fijada y «Cómo se lee» (1.2: suma «A la derecha, el árbol del proyecto…») |
| Mapa de la estructura | 492 – 1.324 | Las seis capas (T-N8.0.5), la tabla de variantes (T-N8.0.6), la nota sobre BMAD y «estándar» (T-N8.1.1), y las remisiones |
| Contraste SDLC ↔ SDD (1.1) | 1.324 – 1.861 | La tabla propia de siete filas, «Lo que el esquema no dice» y la fuente del esquema (T-N8.1.1) |
| Bajada | 1.861 – 1.956 | «Los pasos 0 y 1 se hacen una vez por proyecto: van sin flecha. Del paso 2 al 9, una vez por funcionalidad […]» |
| Paso 0 · SK-0 | 1.956 – 2.498 | `specify init`, con la versión fijada; `.specify/` |
| Paso 1 · SK-1 | 2.498 – 2.937 | `/speckit.constitution`; `constitution.md` |
| Paso 2 · SK-2 | 2.937 – 3.932 | `/speckit.specify`; la funcionalidad y `spec.md` |
| Paso 3 · SK-3 | 3.932 – 4.297 | `/speckit.clarify` (opcional); `spec.md` corregida |
| Paso 4 · SK-4 | 4.297 – 4.915 | `/speckit.plan`; `plan.md` y lo que lo acompaña |
| Paso 5 · SK-5 | 4.915 – 5.354 | `/speckit.checklist` (opcional); `checklists/*.md` |
| Paso 6 · SK-6 | 5.354 – 5.801 | `/speckit.tasks`; `tasks.md` |
| Paso 7 · SK-7 | 5.801 – 6.195 | `/speckit.analyze` (opcional); el informe |
| Paso 8 · SK-8 | 6.195 – 6.549 | `/speckit.implement`; el código. Cierra la parte 1 |
| Paso 9 · SK-9 | 6.549 – 7.471 | `/speckit.converge`, la parte 2: el veredicto, las dos vueltas, las pruebas desde la spec y el cambio de requisitos |
| (1.2) Árbol del proyecto, a la derecha | 40 – 7.539 (1.2: 6.769) | Título, «cómo se lee», 57 nodos con 27 partes (hasta y 7.267; en la 1.2, 49 nodos, hasta 6.498) y la nota «Lo que no deja un archivo nuevo» |
| Pie y rótulo | 7.585 – 7.763 (1.2: 7.471 – 7.649) | Fuentes (con el esquema SDLC ↔ SDD y, desde la 1.2, las del árbol) y glosas. El rótulo dice «LG-05E 1.5 · pizarra · 2026-12-12» |

Lo nuevo de la cabecera corre el ciclo 29 px hacia abajo. Aun así, la hoja mide lo mismo que la 1.1 (7.649 px): el pie, que ahora va a lo ancho del lienzo, ocupa menos renglones.

**1.3:** el árbol crece 770 px con los ocho nodos nuevos (los siete archivos y la carpeta `integrations/`) y pasa a ser la columna más larga: la hoja mide 7.763 px, 114 más. El ciclo termina donde terminaba, en y 7.471, y debajo le quedan 114 px en blanco. Las glosas nuevas se acortaron a un renglón para no alargarla más.

## Cobertura

Están los **10 pasos** de la tabla de `SKI` §2, cada uno una sola vez, en su orden y con su comando. Llevan «(opcional)» los tres que la tabla marca así (SK-3, SK-5 y SK-7). Los seis del mínimo del README son SK-1, SK-2, SK-4, SK-6, SK-8 y SK-9.

El verificador no copia la lista: la lee de la §2 de `SKI` cada vez que corre. Si la investigación cambia, la hoja da rojo hasta que se la ponga al día.

**Los ids de tema (1.1).** Los 19 conceptos llevan su id. La correspondencia sale de `TR5` §6 (el tema de cada paso) y de `RN8` §2 (lo que cubre cada tema): T-N8.0.5 (los dos de SK-0), T-N8.2.1 (constitución y «Constitution Check», que `RN8` §2 pone en T-N8.2.1), T-N8.0.1 («Se arranca de una funcionalidad»), T-N8.2.2 (los tres de la spec), T-N8.2.3, T-N8.3.1 (fases 0 y 1), T-N8.3.4 (checklist y analyze), T-N8.3.2 (los dos de tareas), T-N8.3.3, T-N8.4.4 (converge), T-N8.4.1 («Las pruebas salen de la spec») y T-N8.4.2 (el cambio de requisito). T-N8.0.4 es la caja de cada paso, con «Persona» y «Agente», y lo dice «Cómo se lee». **No están en la hoja** T-N8.0.3 (ubicarse) ni T-N8.4.3 (revisión y firma): ya lo registra `TR5` §6, y esta vuelta no rediseña. El verificador controla que cada concepto tenga id y que todo id esté en `TR5` §2, no que el id sea el justo (eso lo revisa una persona contra esta lista).

## Cómo se genera

Desde esta carpeta:

```bash
python3 Generadores/lg05e.py                    # LG-05E.def.json -> LG-05E.svg
# 1.2: el control 16 necesita el clon de Spec Kit en v1.4.9, fuera del repo (por ejemplo, en el scratchpad)
git clone --depth 1 --branch v1.4.9 https://github.com/github/spec-kit <clon>
LG05E_SPECKIT=<clon> LG05E_PRIVADOS="<términos,separados,por,comas>" python3 Generadores/verificar_lg05e.py   # sale con 1 si algo falla
timeout 120 taskset -c 23 inkscape LG-05E.svg --export-type=png --export-filename=LG-05E-pantalla.png --export-width=3400
timeout 180 taskset -c 23 inkscape LG-05E.svg --export-type=png --export-filename=LG-05E.png --export-width=5100
```

Otras variables del verificador, para las pruebas: `LG05E_RG` (el repo de las guías; por defecto, el hermano de este), `LG05E_NOTA` (la nota de fuentes) y `LG05E_TRAZADO`.

- **Toda corrección va en `LG-05E.def.json`.** Hay cabecera, mapa, bajada, pasos, vueltas y pie. Los pasos y sus tipos de elemento son los de la LG-05. El mapa tiene dos columnas (`a` y `b`) y un tipo nuevo, `capas`.
- **El generador** es `lg05.py` copiado y adaptado:
  - la banda de producto se reemplaza por el mapa (`zona_mapa` e `i_capas`). Las capas no llevan flechas: una no produce la siguiente;
  - la bajada es sólo texto. La cadena arranca en `bajada.entrada` (la funcionalidad), y el generador corta si no es así;
  - el id del tema es opcional, y el rótulo «Asistente:» se fija en `meta.rotulo_agente` («Agente»);
  - la sangría de un renglón se conserva con espacios duros;
  - `svg(ids_texto=True)` pone un id en cada renglón, para medir;
  - (1.1) la zona de contraste, `contraste` en la definición, se dibuja con la misma `zona_mapa`, con dos columnas propias, debajo del mapa. Si la definición no la trae, no se dibuja;
  - (1.2) el árbol, `arbol` en la definición, lo dibuja `zona_arbol`. Los nodos van en orden, con su `nivel`, y son `carpeta` o `archivo`. Cada uno trae su `sk` (lista), `fuentes`, y opcionalmente `glosa`, `marca` y `partes`. Las partes llevan `texto`, `detalle`, `sk` y `fuentes`, y `descriptiva` cuando el texto describe en castellano y no copia un título. Cada nodo se dibuja con `nodo_arbol` y su etiqueta con `etiqueta_sk`. Si un nodo salta un nivel, el generador corta («no tiene padre»). `marca_hijos` (src/ y tests/) no se dibuja: le dice al verificador que la marca vale para lo de adentro;
  - (1.2) el separador « · » de las glosas va con espacio duro antes, para que el renglón no empiece con «·».
- **Tiempos de render** (1.2): 2,3 s la de pantalla y 4,1 s la de impresión (en la 1.1, 1,6 y 2,9). No hubo «BLOQUEO: render». En la 1.3, 2,3 s y 4,2 s.

## Verificación

`verificar_lg05e.py` importa el generador y verifica la misma maquetación que se dibuja. Tiene dieciséis controles: los once de la LG-05, con el 1, el 2 y el 11 adaptados; el 12, de la 1.0; el 13, el 14 y el 15, de la 1.1; y el 16, de la 1.2. Del 3 al 10 también miran la columna del árbol: el 3 suma las pastillas y las cajas de archivo.
1. **Cobertura:** los pasos son los de `SKI` §2, en su orden y sin sobrantes. Cada uno nombra su comando y lleva «(opcional)» sólo si la tabla lo marca.
2. **Molde:** el de la LG-05, más el mapa: las seis capas, con quién orquesta primero, y las variantes de Spec Kit, Kiro y BMAD.
3. Texto dentro de su columna o caja, y dentro del lienzo.
4. Ningún bloque ni renglón pisa a otro.
5. Las flechas unen ids que existen y tocan sus cajas; ninguna atraviesa una caja ajena. La cadena arranca en la funcionalidad.
6. Contraste WCAG ≥ 4,5:1.
7. Ningún texto mide menos de 22 px.
8. Ninguna línea cruza un renglón.
9. Todo ejemplo sin fuente lleva «ILUSTRATIVO».
10. Lo privado: IP, rutas de máquina, URL y los términos de `LG05E_PRIVADOS`, que no se escriben en el archivo.
11. El rótulo de la LG-05E 1.3 (antes, los de la 1.1 y la 1.2), con fecha 2026-12-09.
12. **Sin puente a Scrum ni equipo** (carta 028 §0): ni Scrum, ni Sprint, ni Backlog, ni «historia elegida», ni épica, ni Product Goal. «Equipo» sólo aparece en la remisión a la guía 8 (hasta la 1.4, «la guía aparte»).
13. **(1.1) Ids de tema** (carta 029 §1.2): cada concepto lleva un id `T-N8.k.j`, y todo id que aparece en la hoja está en `TR5` §2, que se lee cada vez (`LG05E_TRAZADO` cambia la ruta, para las pruebas).
14. **(1.1) Lo que dice el temario** (carta 029 §1.1): la parte de cada paso es la de sus temas en `TR5` §2; ningún texto dice que converge verifica, valida, prueba o corre pruebas; si la hoja nombra `uv tool install specify-cli`, lleva `--from git+…@vX.Y.Z`.
15. **(1.1) El contraste SDLC ↔ SDD** (carta 029 §1.3): una tabla en la zona de contraste con las siete filas del esquema, la de las pruebas dice que choca y que converge no corre pruebas, y la fuente nombra el video, el canal y el año.
16. **(1.2) El árbol coincide con sus fuentes y con la nota de fuentes** (carta 032 §1 y §2.1):
    - **a. Las piezas.** Están las que pide la carta: `.specify/`, `memory/`, `constitution.md`, `templates/`, `scripts/`, la carpeta del agente, `specs/`, los ocho de la funcionalidad, `src/` con las seis capas de la guía 1 y `tests/`. `spec.md`, `plan.md` y `tasks.md` traen 5 partes o más, y `constitution.md`, 3 o más.
    - **b. Las citas.** Cada «`SK:ruta:línea`» abre en el clon (`LG05E_SPECKIT`), que tiene que estar en el commit `37ab63b`. Cada texto buscado está a ±5 líneas de la citada. Las «`RG:`» abren en el repo de las guías.
    - **c. Los nombres.** Cada nombre, y cada parte que copia un título, sale de lo que se abrió (por tramos: «/» y «·»; `<…>` vale por cualquier cosa). Si no sale de ahí, lleva «ILUSTRATIVO», propio o extendido desde `src/` o `tests/`. Lo que viene de la guía 1 lo lleva siempre.
    - **d. Las carpetas enteras.** Lo que se lista de una carpeta del clon está completo, ni más ni menos: `templates/` sin `vscode-settings.json`, que init no copia (`shared_infra.py:451`), `scripts/bash/` y los nueve comandos.
    - **e. Las etiquetas.** El SK de cada pieza es exactamente el de los comandos que cita (`templates/commands/x.md`, por la tabla de `SKI` §2), más SK-0 si cita el código de init. Las partes también suman el de su plantilla. Si una pieza no cita comandos, tiene que salir de una lista de carpeta o de la guía 1, y lleva la etiqueta de su carpeta.
    - **f. La nota.** `Lamina-LG-05E.v1-3.md` (en la 1.2, `…v1-2.md`) nombra cada archivo de origen y cada pieza, salvo las que se contrastan con una carpeta entera o con la guía 1. No cita archivos de Spec Kit que el árbol no use.
    - **g. (1.3) Lo que deja `specify init`** (carta 034 §2.1). Los archivos del árbol bajo `.specify/` que llevan SK-0 son, ni más ni menos, los del inventario de las pruebas de Spec Kit: `_expected_files`, en `tests/integrations/test_integration_base_skills.py:472`, con la integración y los scripts de `arbol.inventario` (`claude` y `sh`). Y las skills que nombra el árbol son las de `_SKILL_COMMANDS`. El verificador lee la lista del clon cada vez; no la copia. Hace falta porque el 16d compara con las carpetas del clon y no veía lo que init suma desde su código, como `markdown_sections.py` (`Verificacion-3.md`, nota 1).

**Resultado (1.3): verde** en los dieciséis controles: 171 formas, 737 renglones, 138 trazos, 146 bloques, 19 conceptos, 10 conexiones y el mismo contraste mínimo, 7,43:1. El árbol tiene 57 nodos y 27 partes, que salen de 36 archivos de origen; el inventario de init da 30 archivos (21 en `.specify/` y 9 skills), y el árbol los trae todos. Se corrió con 14 términos privados, **de una lista propia del ajustador,** que no tiene la de las vueltas anteriores: nombres de máquinas, de sesiones y de organizaciones. Los textos nuevos son nombres de archivos de Spec Kit y glosas.

**Prueba aislada del control 16g (R4, 1.3).** Trece roturas, de a una, en copias (`--def`). La 1.3 sin romper da verde.

| Qué se rompió | Qué dio |
| --- | --- |
| Se quitó cada uno de los siete archivos nuevos, de a uno (siete corridas) | 16g, rojo las siete veces, nombrando el que falta. En cinco, además, el 16f: la nota cita un archivo que el árbol ya no usa |
| Un archivo de más bajo `.specify/`, con SK-0 (`integration_state.py`) | 16g: «sobran», y 16d |
| Las skills sin `converge` · con una de más (`taskstoissues`) | 16g |
| Sin `arbol.inventario` · con `script: ps` · con la cita corrida a la línea 300 | 16g |

La primera corrida de «las skills sin `converge`» dio verde, y era la prueba la que estaba mal: el reemplazo buscaba un espacio común y el separador lleva un espacio duro, así que la copia no quedó rota. Repetida con la copia rota de verdad, da rojo.

**Lo que el 16g no ve (R2).** Compara con lo que las pruebas de Spec Kit afirman que deja init, leído y no ejecutado: si esas pruebas estuvieran atrasadas respecto del código, el árbol heredaría el atraso. Vale para una integración de skills con scripts `sh`; no mira las glosas ni lo que un comando posterior agregue en `.specify/` (eso sigue en el 16e, por la cita de cada pieza).

**Resultado (1.2): verde** en los dieciséis controles, con 14 términos privados pasados por la variable: 156 formas, 714 renglones, 129 trazos, 138 bloques, 19 conceptos, 10 conexiones y un contraste mínimo de 7,43:1 (el SK gris de las partes, sobre la caja gris). El árbol tiene 49 nodos y 27 partes, que salen de 25 archivos de origen. La definición 1.1, pasada por el verificador 1.2, da rojo en el 11 y el 16.

**Prueba aislada del control 16 (R4, 1.2).** Se rompió de a una cosa por vez, en copias (`--def`, `LG05E_NOTA` y `LG05E_SPECKIT`). La 1.2 sin romper da verde.

| Qué se rompió | Control que dio rojo |
| --- | --- |
| Una parte inventada en `spec.md` («Overview»), con una cita real · `Summary` buscando «## Overview» · un archivo inventado (`review.md`) con una cita real | 16 |
| `plan.md` con SK-6 · `specs/` con SK-10 | 16 |
| Sin `plan.md` · sin `src/` · sin `Tramos.Panel/` · sin `setup-tasks.sh` · `vscode-settings.json` en `templates/` | 16 |
| `src/` sin ILUSTRATIVO · `tramos/` sin ILUSTRATIVO | 16 |
| Governance citada en la línea 20 | 16 |
| La nota sin la fila de `.gitignore` · sin `templates/spec-template.md` · con una cita a `docs/quickstart.md`, que el árbol no usa | 16 |
| Sin el clon · un clon que no es `v1.4.9` | 16 |
| Un nodo que salta un nivel | el generador corta |
| Glosas a 20 px | 7 |
| Un término privado en una glosa | 10 |
| «equipo» en una glosa | 12 |
| Un nombre más ancho que la columna | 3, 4 y 16 |

La primera corrida de esta prueba dejó pasar tres roturas: la parte inventada, `plan.md` con SK-6 y `src/` sin la marca. La causa fue doble. La marca de `tramos/` valía para todo el árbol, y `plan.md` no citaba ningún comando que dijera su paso. Ahora la marca vale para el nodo (o para lo de adentro, con `marca_hijos`), y toda pieza tiene que citar el comando que la deja, o salir de una lista de carpeta y llevar la etiqueta de su carpeta. Con eso, las tres dan rojo.

**Lo que el control 16 no ve (R2).** No ve una pieza real que falte, si no está entre las que pide la carta ni sale de una carpeta listada entera. Tampoco ve un SK equivocado que cite, a propósito, un comando que menciona la pieza sin producirla. Eso lo revisa una persona contra la nota de fuentes. **1.3:** lo que deja init ya no entra en este hueco: lo cubre el 16g.

**Resultado (1.1): verde** en los quince controles, con 14 términos privados pasados por la variable: 80 formas, 475 renglones, 51 trazos, 86 bloques, 19 conceptos, 10 conexiones (8 de la cadena y 2 vueltas) y un contraste mínimo de 8,86:1. La definición 1.0, pasada por el verificador 1.1, da rojo en el 11, el 13, el 14 y el 15 (26 fallas): los controles nuevos ven lo que observó la verificación.

**Prueba aislada de cada control (R4).** Se rompió la definición de a una cosa por vez, en una copia (`--def`), y el verificador dio rojo cada vez:

| Qué se rompió | Control que dio rojo |
| --- | --- |
| Se quitó SK-5 | 1 |
| SK-3 sin «(opcional)» | 1 |
| SK-4 sin su comando | 1 |
| Se quitó la capa «El agente» | 2 |
| Se quitó la fila de Kiro | 2 |
| Las vueltas, quitadas | 2 |
| Una palabra más ancha que su caja | 3 y 4 |
| El gris del texto, a `#AAAAAA` | 6 |
| El cuerpo, a 18 px | 7 |
| Un texto en el eje central | 8 |
| Un ejemplo sin marca | 9 |
| Una IP en una cita | 10 |
| Un término privado en una nota | 10 |
| El rótulo con otra fecha | 11 |
| «Sprint» en un concepto | 12 |
| «equipo» en una nota | 12 |
| La funcionalidad fuera de la cadena | el generador corta: «la cadena tiene que arrancar en la funcionalidad» |

**Prueba aislada de los controles nuevos (1.1).** Trece roturas, de a una, en copias: rojo sólo en el control esperado las trece veces.

| Qué se rompió | Control que dio rojo |
| --- | --- |
| Clarify sin id · Clarify con T-N8.0.2 (retirado) · «T-N8.9.9» en el título de una nota | 13 |
| SK-8 en la parte 2 (el corte de la 1.0) · SK-9 en la parte 1 · «Converge verifica contra la spec» · la instalación sin `--from` | 14 |
| Sin la zona de contraste · sin la fila de mantenimiento · la fila de las pruebas sin el choque · la fuente sin el canal | 15 |
| «equipo» en la tabla de contraste | 12 |
| Una URL en la fuente del esquema | 10 |

**Medición del ancho estimado (R4, repetida para esta hoja; en la 1.1 y en la 1.2, otra vez, con los renglones nuevos).** Se comparó cada renglón de 6 caracteres o más con la caja que da `inkscape --query-all`:

| Tipografía | Renglones (1.1) | Real/estimado: mínimo | Mediana | Máximo |
| --- | --- | --- | --- | --- |
| Sans | 269 | 0,899 | 0,959 | 0,971 |
| Sans Bold | 107 | 0,921 | 0,957 | 0,977 |
| Mono | 68 | 0,918 | 0,953 | 0,968 |
| Mono Bold | 22 | 0,922 | 0,954 | 0,966 |

| Tipografía (1.2, sólo el árbol) | Renglones | Real/estimado: mínimo | Mediana | Máximo |
| --- | --- | --- | --- | --- |
| Sans | 80 | 0,902 | 0,960 | 0,967 |
| Sans Bold | 10 | 0,935 | 0,947 | 0,967 |
| Mono | 30 | 0,940 | 0,958 | 0,964 |
| Mono Bold | 48 | 0,922 | 0,956 | 0,966 |

En el ciclo de la 1.2, el máximo sigue en 0,977.

El estimador nunca se quedó corto: el control 3 no deja pasar un desborde real.

## Decisiones

| # | Qué | Decisión | Motivo |
| --- | --- | --- | --- |
| D1 | Qué es un paso | Un comando de Spec Kit, con el id de `SKI` (SK-0 a SK-9), y «Paso n» = SK-n | La carta pide el ciclo de Spec Kit «con lo que deja cada paso», y el verificador final controla los mismos pasos y los mismos ids. El temario nuevo de la guía 5 se escribe en paralelo: esta hoja no le inventa ids |
| D2 | La banda de producto | Sale. En su lugar va el mapa de la estructura | Carta 028 §0.1: sin el puente al descenso de Scrum. Carta 028 §1: el mapa, como zona propia |
| D3 | Las capas | En estratos, sin flechas, con quién orquesta arriba y con borde | Carta 028 §1 da las capas y «arriba, quién orquesta». Una flecha diría que una capa produce la otra |
| D4 | BMAD en el mapa | «La persona, con un agente guía», y la nota de que el orquestador desatendido (`bmad-loop`) es externo | `SKI` §6 corrige la hipótesis de la carta §1: en 7.2.1 no hay un agente que reparta el trabajo |
| D5 | La cadena | Arranca en la funcionalidad (paso 2) y sigue el orden documentado, opcionales incluidos. `.specify/` y la constitución, una vez por proyecto, van sin flecha | README: «Create a constitution once per project and repeat the remaining steps for each feature». La flecha es el orden del ciclo, no «esta caja produce aquella» |
| D6 | Las dos partes | **1.1:** Parte 1, el diseño: SK-0 a SK-8. Parte 2, las pruebas: SK-9, las pruebas desde la spec y las vueltas. (En la 1.0 el corte iba entre SK-7 y SK-8) | `TR5` §2: la parte 2 empieza en U-N8.4, con converge, e implement (T-N8.3.3) queda en la parte 1 (carta 029 §1.1) |
| D7 | Las pruebas | En la spec (escenarios, prueba independiente, SC), en tareas sólo si la spec las pide (1.1: converge no las corre, sólo contrasta). Sin un paso de E2E: remite a la guía 2 | `SKI` §3: «No hay un paso propio de E2E» |
| D8 | Ejemplos | Con fuente: los seis comandos del README y su ejemplo (un organizador de fotos), en monoespaciada y en inglés, como están. ILUSTRATIVOS: el caso vial (el alta de un tramo con su superficie) en cada paso | Carta 018 §1.2. Los ids FR-001, FR-002, T012, T013, T020 y F1 son inventados, con el formato de las plantillas |
| D9 | «Asistente» | Pasa a «Agente» en las cajas | Es la palabra de la capa del mapa y la de Spec Kit |
| D10 | El modelo local | Va en una nota SIN VERIFICAR, en el paso 0 | `SKI` §4: hace falta una corrida propia antes de prometerlo |
| D12 | (1.1) Converge | «Contrasta el código con la spec, el plan y las tareas»; «No es: una corrida de pruebas». Verificar es correr las pruebas, que son tareas si la spec las pidió | `templates/commands/converge.md` (v1.4.9): contrasta y agrega tareas; la palabra «test» no aparece. `RN8` §2 (T-N8.4.4) y §3 |
| D13 | (1.1) La versión | `uv tool install specify-cli --from git+<repo de Spec Kit>@v1.4.9`: la dirección va como marcador | `docs/installation.md:31` da la forma `--from git+https://…/spec-kit.git@vX.Y.Z`. El control 10 no deja URL en la hoja |
| D14 | (1.1) El contraste SDLC ↔ SDD | Zona chica propia, debajo del mapa y antes de los pasos; tabla propia, no la imagen. «Análisis de requisitos», que el esquema repite en dos cajas, va en una fila. «Cambios iniciados» va literal, como en la imagen. Donde choca (pruebas), manda Spec Kit | Carta 029 §1.3: es material de un tercero, se cita. En `TR5` la tabla vive en T-N8.1.1, junto a la B ↔ C |
| D11 | El equipo | Sólo una remisión: «Cómo trabaja un equipo con SDD: → guía 8» (hasta la 1.4, «→ guía aparte, A CONSTRUIR»). La «Parallel Team Strategy» de `tasks-template.md` no se dibuja | Carta 028 §0.2: va en una guía aparte |
| D15 | (1.2) Dónde va el árbol | A la derecha y de arriba abajo, en una columna de 900 px; el lienzo pasa de 2.400 a 3.400 px. El ciclo y su cabecera no se mueven de x | La carta deja elegir el lado. El árbol tiene unos 6.500 px de alto: a lo largo de toda la hoja se lee sin achicar la letra. A la izquierda habría corrido todo el ciclo de x, y la LG-05E dejaría de quedar a la par de la LG-05. Pantalla a 1:1 (3.400 px): ningún texto de la hoja baja de 22 px |
| D16 | (1.2) Qué agente | Claude Code: `.claude/skills/speckit-<comando>/SKILL.md`. La glosa nombra las carpetas de otros (`.github/skills/`, `.gemini/commands/`) | La carta pide «la carpeta de comandos o skills del agente», y hay que elegir una. `docs/integrations/claude.md:22` da la ruta exacta; `docs/upgrade.md:106` y `:383`, las otras |
| D17 | (1.2) Lo que no deja archivo | Analyze no va en el árbol: va en una nota al pie de la columna, con la cita «no file writes» (`analyze.md:177`). Clarify, implement y converge aparecen como partes de archivos que ya están (`Clarifications`, `[X]`, `Phase N: Convergence`) | Regla de las ausencias (carta 019 §6): la ausencia va con lo que se abrió y lo que dice. Todo paso de SK-0 a SK-9 aparece en el árbol o en la nota |
| D18 | (1.2) El código y las pruebas | `src/` con las seis capas de EJ-N1.11 (Domain, Application, Infrastructure, Contracts, WebAPI y Panel), `tests/` con sus cuatro proyectos y `Tramos.slnx`, todo ILUSTRATIVO y con SK-8. `tests/` dice «sólo si la spec las pide» | La carta dice «Api»; el esqueleto dice `WebAPI`, y va lo del esqueleto. Que la forma la fija `plan.md` sale de `plan-template.md:59-69` («Source Code»). Que las pruebas son opcionales, de `tasks-template.md:12` |
| D19 | (1.2) Los títulos en inglés | Las partes copian los títulos de las plantillas tal como están; el detalle va en castellano | Es lo que el lector ve en su repo. El verificador los busca literales en el clon |
| D20 | (1.3) Los siete archivos de `.specify/` | Uno por uno, sin agrupar, con `integrations/` como carpeta y `workflows/workflow-registry.json` como hermano de `workflows/speckit/`. Glosas de un renglón; los dos manifiestos, sin glosa propia: la lleva su carpeta | La carta 034 §2.1 deja agrupar «si no entran»: entran. Cuestan 114 px de alto. `markdown_sections.py` no está en `scripts/bash/` del clon: init lo suma desde su código (`shared_infra.py:604`), y por eso el árbol lo cita ahí y no en la lista de la carpeta |
| D21 | (1.3) La línea de «estándar» | Abreviada: sin «ni un consenso de la industria». El título no se toca | `Sintesis.md` §2 pide la línea «abreviada». El título lo eligió quien pidió y está en pregunta (carta 034 §2.1; `Sintesis.md` §5 avisa que el título y ese final se pisan): eso lo resuelve la presidencia con su respuesta. La fuente no va en la hoja (el control 10 no deja URL): está en el `ancla` de la nota y en el pie, como «el anuncio de Spec Kit en el blog de GitHub (2/9/2025)» |

**Lo que queda para la coordinación:**
- **Los ids de la guía.** Resuelto en la 1.1: cada concepto lleva su id de `TR5`. Quedan sin dibujar T-N8.0.3, T-N8.4.3, la matriz (T-N8.4.1) y dos de los tres niveles (T-N8.1.2), como ya registra `TR5` §6.
- **(1.2) El árbol no se corrió.** Sale de leer las plantillas, los comandos y el código de `specify init` en `v1.4.9`, no de un `specify init` real. Una corrida en contenedor, con turno, mostraría también lo que no se dibuja, como los manifiestos de `.specify/integrations/`. Queda para quien coordine si hace falta. **1.3:** los manifiestos y los otros cinco archivos ya se dibujan, tomados del inventario de las pruebas de Spec Kit; la corrida real sigue sin hacerse.
- **Las citas** de `KI` y `BB` pasaron por el extractor de la herramienta (`SKI` §0): la hoja sólo usa de ellas lo que también está en la nota («isn't very well defined yet», «spec-first only» y las tres fases de Kiro). Las de Spec Kit se releyeron en el repo. **1.3:** la hoja ya no usa «isn't very well defined yet»; `BB` se releyó entera en la fase 1250 (`IS/Fuentes.md`, I1-F03), y de ella quedan «spec-first only» y su fecha.

## Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-09 | constructor de la lámina (carta 028, §3.6) | Primera composición: el mapa de la estructura y los pasos SK-0 a SK-9 de Spec Kit 1.4.9, con generador y verificador copiados de la LG-05 2.0 y adaptados. Verificador de doce controles, en verde |
| 1.1 | 2026-12-09 | constructor de la lámina (carta 029, §2.1) | **Se corrige** (las tres observaciones de `Verificacion.md`): 1) converge: decía «converge verifica contra la spec» (paso 9); ahora contrasta el código con la spec, el plan y las tareas, agrega tareas y no corre pruebas; 2) las partes: el corte iba entre SK-7 y SK-8 («la construcción y las pruebas»); ahora la parte 1, el diseño, llega a SK-8 (implement), y la parte 2, las pruebas, empieza en SK-9 (converge), como `TR5` §2; 3) la versión: el paso 0 decía «la versión, fijada» sobre `uv tool install specify-cli`, que no la fija; ahora lleva `--from git+<repo de Spec Kit>@v1.4.9` (`docs/installation.md:31`). **Se suma:** el id `T-N8.k.j` de los 19 conceptos y de las capas, las variantes, las notas y las vueltas; la zona de contraste SDLC ↔ SDD, con la fuente; los controles 13, 14 y 15. La LG-05 no se tocó |
| 1.2 | 2026-12-09 | constructor de la lámina (carta 032, §2.1) | **Se suma** a la derecha la columna del árbol completo de un proyecto con Spec Kit 1.4.9 y Claude Code (49 nodos y 27 partes). Cada carpeta, archivo y parte lleva su etiqueta SK, y cada nombre sale de un archivo abierto del clon de `v1.4.9` o de EJ-N1.11 (ILUSTRATIVO). El lienzo pasa a 3.400 px; el ciclo no cambia de lugar, salvo 29 px hacia abajo por la frase nueva de «Cómo se lee». El pie suma las fuentes del árbol, y el rótulo dice 1.2. En el generador, `zona_arbol`, `nodo_arbol`, `etiqueta_sk` y `lienzo.ancho_ciclo`. En el verificador, el control 16 y las pastillas en el 3. Nota de fuentes: `Notas/Rediseno/Lamina-LG-05E.v1-2.md`. La LG-05 no se tocó: sus siete md5 son los de antes |
| 1.3 | 2026-12-09 | ajustador (carta 034, §2.1, fase 1251) | **Se suma** al árbol lo que faltaba de `specify init` en `.specify/`: siete archivos y la carpeta `integrations/` (57 nodos; eran 49). **Se cambia** la segunda línea de la nota «Lo que se parece y no es»: sale la de Böckeler y entra la de «estándar», con su fuente oficial en el `ancla` y en el pie. **Se fecha** «Spec-first» (10/2025). El verificador suma el 16g (el inventario de init) y lee la nota `Lamina-LG-05E.v1-3.md`; el generador no cambia más que su cabecera. El título, el ciclo y la LG-05 no se tocan. Lienzo: 3.400 × 7.763 px. Verde en los dieciséis; prueba aislada del 16g, trece roturas |
| 1.5 | 2026-12-12 | compositor de las marcas (D45) | En el mapa, «Se lee en:»: «Cómo trabaja un equipo con SDD: → guía aparte, A CONSTRUIR» pasa a «→ guía 8», la forma de las otras remisiones, porque la guía 8 (SDD en equipo) está publicada. En el verificador, el control 12 acepta «equipo» sólo en la remisión a la guía 8 (antes, a «la guía aparte»), y el rótulo nuevo, «LG-05E 1.5 · pizarra · 2026-12-12». La 1.4 (título de la guía 5, del armado) no tenía fila aquí. Verde en los dieciséis controles (con el clon de Spec Kit) y en el de las marcas; el alto no cambia |

## Fase 1163 (armado)

2026-12-10, armador (carta 037 §3.5; despacho 1163 §3). El rótulo pierde «borrador para la revisión de quien pidió» o «ajuste tras la aprobación de quien pidió», porque la lámina va a `RG/` y allí no va nada de la bitácora (carta 037, regla 1 de §2; despacho 1163 §4, V1). El verificador pide el rótulo nuevo. SVG y PNG regenerados con el generador de esta carpeta y `armado/laminas/render.sh`. **1.4. Decisión 13:** el título es «Guía 5 · C · SDD (Spec Kit)», y la nota del mapa dice qué es Spec Kit (abierta, la creó y la mantiene GitHub; no es una norma). `verificar_lg05e.py` da rojo con `LG05E_PRIVADOS` vacía (lo vio la presidencia al cerrar la 1251).
