| Campo | Valor |
| --- | --- |
| Ítem | ENM-C · enmienda de forma, caso y ruta |
| Fecha | 2026-12-08 |
| Autor | comisión constructora de ENM-C (carta `EXP/evidencia/026`, §4), un solo agente que despliega las voces de §2 |
| Corrige | `ART` 1.5: §1.4, §3.1 (forma), §3.3, §4.1, §4.3, §6 (encabezado), §7, §8 y las líneas «Documento de detalle» de §5; N10 §3.3, §4, §5.3, §5.4, §7.1, §7.4, §8.1 y §8.2 |
| Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas | índice (`grep -n '^#'`); §3.1, fila «Todo pedido que plantea un problema» (`KB-MESA:L257`); §3.3, filas L288, L290 y L292; `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md`, índice y §3.3 por la carta |
| Insumos leídos | carta 026; folio 011; `DEV` entero; `002` §3–§6; N10 §3.3, §4, §5, §7, §8; `ART` §0–§4.3, §5 (N1, N8), §6–§12; `NI` §1.3, §3.1, §5, §6; el Profile; el manifiesto de Lab-E2E |

Abreviaturas de la carta 026: `CT/`, `EXP/`, `DEV`, `ART`. Además: `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`; `NI` = `CT/OUTPUTs/Bitacoras/NI-Caso-De-Estudio.md`; `PRF` = `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`; `LE-DB` = `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md`; `LD/` = `LAB/Lab-Documentos/Lab-Documentos/`; `ARQ` = `LD/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`; `REST` = `LD/Guides/RestAPI/RestAPI-Guide.md`; `LAB-ARQ/` = `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/` (la sigla `LAB/` de `ART:L51`; aquí `LAB/` es la carpeta del workspace); `RG/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio/`; `KB-MESA` = `IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md`.

# ENM-C — Las guías, su documento y su lámina, el árbol, la integración en las dos líneas, la ruta de la PPS y la mesa de construcción

## Índice

0. Cabecera, título e índice
1. [Alcance](#1-alcance)
2. [Voces y desacuerdos](#2-voces-y-desacuerdos)
3. [Lo que cambia](#3-lo-que-cambia)
4. [Propuestas [MC] evaluadas](#4-propuestas-mc-evaluadas)
5. [Lo que no cambia y por qué](#5-lo-que-no-cambia-y-por-qué)
6. [Efecto sobre los documentos de detalle](#6-efecto-sobre-los-documentos-de-detalle)
7. [Fuentes](#7-fuentes)
8. [Lo que revisé y está bien](#8-lo-que-revisé-y-está-bien)
9. [Preguntas abiertas](#9-preguntas-abiertas)
10. [Control de cambios](#10-control-de-cambios)

## 1. Alcance

**De quien pidió (decisión):** las guías y su orden (`DEV:L150-L160`; L578, L581, L644, L646, L651) → C-1; destino y Profile (`DEV:L142`) y un documento autocontenido por guía (`DEV:L397`, L596) → C-2; una lámina por guía e imágenes por módulo (`DEV:L408`, L599–L639) → C-3; `Ejemplos.sln` y ejemplos por carpeta (`DEV:L596`) → C-5; cómo se escriben (`DEV:L266`, L584) → C-6; las guías como referencia ordenada por tema (`DEV:L81-L83`, L648) → C-7 y C-8; la PoC como vehículo (`DEV:L117-L119`) y la integración general para las dos líneas (`DEV:L569`) → C-9; las preguntas de consulta (`DEV:L83`) → C-11.

**De [MC] (propuesta):** las doce de §4, en C-1 a C-12.

**Fuera de ENM-C:** el contenido de N11 y N12 (guías 4 y 6), el comparativo de N1, la E2E y las pruebas por línea (ENM-A), y la unidad puente y el alcance de N8 (ENM-B). Esta enmienda les da su lugar en la forma, no el contenido.

## 2. Voces y desacuerdos

| Voz | Aporte |
| --- | --- |
| V-COO y V-PRO | Etapas, orden, aprobación, destino |
| V-EDM y V-EDL | Documento por guía, capítulo y sección, frontmatter |
| V-ACA | Marca PPS, rutas, preguntas de consulta |
| V-OPS | `Ejemplos.sln`, `global.json`, categorías, rutas cortas |
| UX | Láminas y entrada por pregunta |
| V-NOV | Marcas en D5, D6, C-7 y C-13 |

**Desacuerdos y cómo se cerraron:**

- **D1 · Partir la guía 1 ya o esperar (V-EDM frente a V-PRO).** Cierra a favor de medir (`DEV:L404`): la casa ya tiene guías de un documento de 544.232 y 397.165 caracteres, y `ARQ`, de 285.934 [E1: `wc -m` sobre `LD/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/*.md` y `ARQ`]. Decide el piloto.
- **D2 · «Completa dos veces» (V-OPS frente a V-EDM).** Costo de dos aplicaciones más ID-1 frente a comparación completa. Cierra en C-9: B se apoya en ID-1 más I0; la C es una integración nueva, ID-2C.
- **D3 · Marcas PPS con el corte T-22 (V-ACA frente a V-COO).** V-COO quería esperar a que se fije el plan. V-ACA: las marcas ya están ancladas al corte T-22 y `DEV:L86` dice que T-22 o T-24 «se decide al armarla». Cierra: las marcas siguen con «corte T-22» y son provisionales hasta que se arme la ruta (C-8).
- **D4 · PNG o SVG (UX frente a V-OPS).** Quien pidió escribió PNG (`DEV:L604-L635`). V-OPS prefería SVG por ser texto. Cierra: PNG en la guía, como pidió quien pidió, y la fuente editable al lado (C-3).
- **D5 · V-NOV marca un orden roto.** Con la guía 1 antes de la 3, el novato llega al caso de uso sin saber qué es una historia, pero el grafo dice N7 → N1 («historias, diccionario, matriz», `ART:L277`). Cierra en C-7: la guía 1 toma las historias del caso como dato del marco, y las nombra en una línea con remisión a la guía 3.
- **D6 · V-NOV no reemplaza a G4.** Por R2: un agente que finge ser novato conoce el término oculto y pasaría preguntas que un practicante no responde. G4 sigue con un lector humano (C-6).

## 3. Lo que cambia

Cada punto lleva lo que dice hoy `ART`, lo que decide quien pidió o lo que se adopta de [MC], y el texto para integrar. Ninguno crea unidades ni temas. Crea una integración, ID-2C, la línea C completa (C-9), A CONSTRUIR. Los IDs nuevos (`CON-n`, `RL-n`, `ID-2C`) no aparecen en `ART` ni en `NI` [E1: `grep -c` da 0]. Las guías se nombran «guía 1» a «guía 6», nunca «G1»: G1 a G5 son las compuertas (`ART:L237-L241`).

### C-1 · Las seis guías, dos complementos y el núcleo dueño (en `ART` §4.1)

**Hoy.** `ART` §4.1 ordena por focos A, B, C y derivados, y no nombra guías (`ART:L249`, mermaid L251–L268).

**Decide quien pidió.** Guía 1 de arquitectura .NET con los fundamentos; las demás usan .NET Clean como medio (`DEV:L150`); 2, pruebas; 3, tradicional; la última, SDD en dos partes (`DEV:L152`; L581); una guía de capa de IA (`DEV:L156`; L644); quizás una de agentes antes de la de SDD (`DEV:L158`). A la 01:02 quien pidió llama «guía 4» a la de agentes (`DEV:L651`) [E2]: la numeración de la tabla [MC] es la suya. El nombre dice SDD, no spec (`DEV:L160`; L646).

**Texto para integrar** (nueva subsección «4.1.1 Las guías y su núcleo dueño», a continuación del mermaid):

> | Guía | Núcleos dueños | Unidades | Qué hace |
> | --- | --- | --- | --- |
> | 1 · Arquitectura .NET Clean | N1, con N2, N3 y N4 como capas | 30 (9 + 6 + 7 + 8) | Fundamentos; abre con el comparativo (ENM-A) |
> | 2 · Pruebas: unitarias, de integración y E2E | N5 | 8 | Qué prueba lleva cada capa de la guía 1 |
> | 3 · Desarrollo tradicional | N7 | 7 | La 1 con las pruebas de la 2, por el mapa-simple |
> | 4 · Agentes, orquestación, skills y memoria | N11 | las de N11 | Los conceptos y los seis marcos; sirve a la 5 y a la 6 |
> | 5 · Desarrollo con SDD (parte 1, el diseño; parte 2, las pruebas) | N8, con la unidad puente (ENM-B) | 4 + las de ENM-B | La arquitectura de la 1, construida con SDD y con lo de la 4 |
> | 6 · Capa de IA y aplicaciones conversacionales | N12 | las de N12 | La IA dentro de la aplicación; usa la 1, la 2 y la 4 |
> | Complemento · Entorno, contenedores, Git y CI | N6 | 6 | Lo usan la 1 (base en contenedor), la 2 (CI), la 3 y la 5 |
> | Complemento · Mapas y GIS | N9 | 5 | Lo usan las guías 3 y 5 en el escenario del tramo (E3) |
> | — | N10 | — | No es guía: es el método; sus lectores son los autores |
>
> Las 60 unidades de N1 a N9 quedan con una sola guía dueña [E1: 30 + 8 + 7 + 4 + 6 + 5 = 60]. **Regla:** un tema tiene un solo lugar dueño; las demás guías lo nombran en una línea y remiten a su sección (`DEV:L279`). **Dueños de los temas con más de un lugar:** el comparativo Clean frente a vista/servicio/DAL, la guía 1 (ENM-A); el mapa en dos niveles, la unidad puente de la guía 5 (ENM-B; `DEV:L109`); tradicional frente a SDD, U-N8.1 (`ART:L612`), con `Comparacion.md` (EJ-N8.10) como su ejemplo medido. `03-Metodos-Y-Marcos/`, `Mapa-En-Dos-Niveles.md` y las láminas sólo resumen y remiten. Las guías 1, 3 y 5 son los focos A, B y C del pedido; la 2 sube N5 de derivado a guía. Si ENM-A o ENM-B mueven una unidad de borde (U-N5.6, U-N5.8, U-N8.4), rige su decisión y esta tabla se ajusta al integrar la 2.0.

### C-2 · Destino, un documento por guía y su frontmatter (en `ART` §3.1 y §8)

**Hoy.** «Plantilla del tema… con frontmatter YAML» por tema (`ART:L163`, L175); «un documento temático por tema T-…» (`ART:L884`, L886). N10: «Cada tema es un documento con frontmatter YAML» (`N10:L160`).

**Decide quien pidió.** Destino `RG/`, con el Profile aplicado (`DEV:L142`); un documento autocontenido por guía, con índice, «no delta» (`DEV:L397`; L596). Hoy `RG/` tiene sólo `README.md` (18 bytes, «# Guias-Y-Ejemplos») y `.gitignore`, del commit `b54d991 Initial commit` [E1: `ls -la`, `git log`, 2026-12-08].

**Se adopta de [MC]** (`DEV:L399-L406`): capítulo = unidad, sección = tema, frontmatter por guía.

**Compatibilidad con el Profile.** `PRF:L47` pide «Un documento por unidad temática del dominio, todos con la misma estructura interna». El capítulo es esa unidad, dentro del documento de la guía, y las secciones de tema cumplen la misma estructura (`PRF:L56`). No hace falta ficha de excepción.

**Texto para integrar** (`ART` §3.1, reemplaza la oración de L163 y el párrafo de L175):

> **Forma del material.** Cada guía es **un documento autocontenido** en `RG/Guias/<nn>-<Nombre>/<Nombre>.md`, con índice y frontmatter YAML único. Adentro, **el capítulo es la unidad** (`U-…`) y **la sección es el tema**. Su título lleva el id («T-N1.1.2 Solución, proyecto, referencia»), que da un ancla estable. Cada sección tiene las siete partes, en orden fijo, y abre con una línea de datos: «Marca PPS: … · Escenarios: … · Ejemplos: …». El frontmatter de la guía lleva los campos de `REST` y `ARQ` (N10 §5.3), más `traces`, `guia`, `nucleos` y `escenarios`. `sdk_validado` es obligatorio si la guía tiene ejemplos con código y lista cada entorno con que se capturó una salida: el SDK de `global.json` y, en la guía 4, el de Python, con versión fijada al construir. **Autocontenido sin duplicar:** lo que una guía toma de otra lo resume en una o dos líneas y remite a la sección dueña. **Partición:** si la guía 1 queda inmanejable, se parte en cuatro documentos autocontenidos, uno por capa; lo decide el piloto con el largo medido.

### C-3 · Una lámina por guía, imágenes por módulo y la excepción a mermaid

**Hoy.** «Mermaid en lugar de imágenes, salvo que no haya alternativa» (`N10:L174`); el Profile pide «Diagramas como código» (`PRF:L79`); el mapa-simple «se cita como fuente y no se reproduce» (`N10:L105`).

**Decide quien pidió.** Una lámina conceptual por guía, que «permite entender todo el conjunto de temas como lo hace mapa-simple.bmp», y una carpeta `Images` de PNG por módulo (`DEV:L408`; L604–L639).

**Se adopta de [MC]** (`DEV:L410-L417`), todo lo que sigue.

**El caso que funciona es LD-01.** `LD/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Laminas/` tiene `.def.json`, `.svg`, `.jpg` y `Generadores/` [E1: `ls`]. «Toda corrección se hace en el `.def.json`. El SVG nunca se edita a mano»; se verifican numeración, referencias, respuestas de 25 palabras o menos y solapes (`LEEME.md:L26-L29`) [E2]. Sólo cambia el formato: LD-01 exporta JPG; la guía, PNG.

**Texto para integrar** (`ART` §3.1, después de la plantilla):

> **Láminas.** Cada guía tiene una lámina conceptual en PNG (`Lamina-*.png`), que es su mapa conceptual visual y se diseña antes de escribir (`PRF:L23`). A su lado va su **fuente editable**, una definición de texto de la que se genera la imagen, como la LD-01 de Lab-Documentos. Su explicación va en texto en el documento. Las de las guías 1 y 2 comparten el stack; las de la 3 y la 5, el recorrido (la 5, con el mapa en dos niveles). La del conjunto va en `02-Mapa-Conceptual/`. **Excepción a mermaid:** las láminas; los diagramas chicos siguen en mermaid. Imágenes, en `Images/` de cada guía.

GitHub: «GitHub can display several common image formats, including PNG, JPG, GIF, PSD, and SVG» (https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files, 2026-12-08). No nombra BMP, pero dice «including»: que no lo muestre, SIN VERIFICAR. El mapa-simple pesa 25.145.382 bytes [E1: `ls -la CT/INPUTs/`].

### C-4 · El árbol del repo de guías (nuevo en `ART` §8)

**Hoy.** `ART` no tiene árbol (`ART:L886`).

**Se adopta el árbol [MC]** (`DEV:L296-L395`), que extiende el de quien pidió (`DEV:L599-L637`), con siete ajustes. Lo ajusta el trazado (`DEV:L294`):

1. **`README.md` dice «las tres rutas de lectura»** (`DEV:L298`), pero las rutas son cinco (`DEV:L254-L258`). Pasa a «las rutas de lectura (RL-1 a RL-5)», y suma `02-Mapa-Conceptual/Rutas-De-Lectura.md`, con la ruta de la PPS en detalle (C-7). Agregado de esta comisión.
2. **`01-Marco-De-Referencia/Caso-De-Estudio.md`** conserva los incrementos I0 a I7 como etapas del caso, sin horas; las horas y los hitos del corte T-22 pasan a la ruta de la PPS (C-9). Adapta el [MC], que pasa a la ruta los incrementos (`DEV:L86`): sin ellos el caso pierde lo que demuestra cada etapa y sus unidades (`ART:L857-L865`).
3. **La copia del mapa-simple** va en `02-Mapa-Conceptual/mapa-simple.png`, junto a `Mapa-Simple.md`, con su procedencia. **No** va «junto al original» (`DEV:L453`): `CT/INPUTs/` no se toca (`002`, §5, restricción 2).
4. **Cada lámina con su fuente** al lado; el generador, si lo hay, en `tools/laminas/` (agregado de esta comisión).
5. **Guía 5:** `05-Desarrollo-Con-SDD/`, no `04-Desarrollo-Con-SDD-Spec` (`DEV:L618`): esa carpeta es anterior a la guía 4 (L651) y a «es más bien SDD» (L646).
6. **`00-Temario/`** recibe el temario final cuando se publique. Antes hay que revisar sus rutas: cita repos del workspace que un pasante no ve desde GitHub (`DEV:L423`, L437).
7. **`Plantilla-Agente`** pasa de la carpeta de SDD de quien pidió (`DEV:L623`) a la guía 4, como propone el [MC] (`DEV:L416`): la 4 es dueña de los conceptos de agente (C-1).

**Lo que no va en el repo** (`DEV:L435-L437`, adoptado): las bitácoras, los expedientes y las versiones del temario quedan en el `.Documentacion`; los borradores de las mesas, en `CT/OUTPUTs/Bitacoras-Redaccion/`, que existe y está vacía [E1: `ls -A`]. Al repo de guías va sólo lo terminado. Si es público o privado lo decide quien pidió antes de publicar.

### C-5 · Los ejemplos y `Ejemplos.sln` (en `ART` §6, encabezado)

**Decide quien pidió.** Una `.sln` en `Ejemplos/` «para abrir todo de un tirón» y los ejemplos agrupados por carpetas, para verlos en Visual Studio desde Windows (`DEV:L596`).

**Se adopta de [MC]** (`DEV:L419-L433`), con marcas. **Texto para integrar** (`ART` §6, nuevo párrafo «Dónde viven», antes de la tabla):

> **Dónde viven.** Los puntuales, en `RG/Ejemplos/<nn>-<guía>/EJ-…/`, uno por carpeta, con `README.md`, `src/`, `tests/` y `SALIDA.md` (salida capturada y SDK); la integración y las PdC, en `RG/Integracion/`. `Ejemplos/Ejemplos.sln` abre todos los puntuales, con carpetas de solución iguales a las del disco y proyectos nombrados con el id del ejemplo. Los ejemplos sin código (una historia de N7, un proyecto QGIS, los de Python de la guía 4) entran como archivos de la solución. Las pruebas que piden base o navegador llevan categoría. La integración tiene una solución por aplicación: ID-1 e ID-2C (C-9). Un `global.json` y un `Directory.Packages.props` fijan SDK y paquetes. Teoría y ejemplo se enlazan por id: la línea de datos del tema y el catálogo `Ejemplos/README.md`. Los 64 existentes se citan con ruta y revisión, sin copiarlos.

**`capturas/` y `Conceptos-DI/` se citan, no se traen.** El [MC] los da como «lo que sólo está en el workspace» (`DEV:L423`). No es así: están en `LAB-ARQ/` y en origin/main de Lab-Documentos, 39 archivos [E1: `git ls-tree`, `19fa5b9`], y github.com/hdcm-dev/Lab-Documentos y las dos carpetas responden 200 sin sesión [E1: `curl`, 2026-12-08]: el repo es público.

Marcas: que Visual Studio no acepte dos proyectos con el mismo nombre (`DEV:L429`), SIN VERIFICAR. Rutas largas: MAX_PATH «is defined as 260 characters» y «you may hit this limitation if you are cloning a git repo that has long file names» (https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation, 2026-12-08).

### C-6 · La producción: etapas y mesas (reemplaza `ART` §3.3)

**Hoy.** `ART` §3.3 (L199–L243): roles y flujo G1 a G5 por tema; sin etapas ni mesas.

**Decide quien pidió.** Trazar todas las guías con los temarios; mesas especializadas que redactan cada capítulo; una mesa de revisión por capítulo; una mesa final que da «coherencia y cohesión e integración… pero que no pierdan la identidad los temas» (`DEV:L266`; L584).

**Antecedente verificado** (`DEV:L268`): el manifiesto de Lab-E2E registra «Escritura: 14 Opus», «Verificación adversarial: 14 Opus», «Integración, maestro y glosario», «Crítica» y «Corrección» (`LE-DB:L148-L153`) [E2]. Su consumo (`LE-DB:L154`) es de otro objeto y **no se traslada**: la estimación sale del piloto (R4).

**Texto para integrar** (`ART` §3.3, reemplaza «Roles» y suma «Etapas» antes del flujo, que se conserva como flujo **por tema dentro de las etapas 2 y 3**):

> **Etapas de la construcción** (la «segunda instancia» del pedido). Nada arranca sin el OK de quien pidió (`DEV:L471`).
>
> | Etapa | Qué hace | Qué deja | Compuertas |
> | --- | --- | --- | --- |
> | 0 · Trazado | Capítulos, unidades, ejemplos y fuentes de cada guía, desde los «Insumos» de cada núcleo; marco (`01-…`) y plantilla; borrador de lámina | Índice y tabla capítulo → unidades. **Lo aprueba quien pidió antes de escribir** | G1 y G3 sobre el marco |
> | 1 · Piloto | El paso 2 de la §8 1.5 (`ART:L906`), con su texto entero: T-N1.1.2 (U-N1.1) con EJ-N1.1; sin cómputo, T-N7.3.3; elige la presidencia, conduce V-COO. Donde dice «paso 4», «etapa 2»; «paso 5», «etapa 4» | Molde de capítulo y plantilla corregida; costo por capítulo; umbrales de G4; decisión sobre partir la guía 1 | G1 a G5 |
> | 2 · Escritura | Una mesa por guía (arquitectura .NET, pruebas, Scrum, agentes, SDD, capa de IA) y una por complemento (V-OPS; V-GIS). Cada mesa construye y captura los puntuales de sus capítulos, entre ellos los 62 AC y los 19 E\* (`ART:L884`). En el orden de las guías (§4.3); cada complemento, antes de la primera guía que lo usa | Capítulos en archivos de trabajo de `CT/OUTPUTs/Bitacoras-Redaccion/` (las mesas no editan el mismo archivo); puntuales con `SALIDA.md` | G1 y G2, por tema |
> | 3 · Revisión por capítulo | Otra mesa contrasta cada capítulo con sus fuentes y su código, y con el Profile | Capítulo corregido | G3 y G4, por tema |
> | 4 · Integración del caso | Mesa del caso (V-COO, V-NET, V-QA, V-OPS; V-SDD y V-AGT en ID-2C; V-GIS en ID-3), sobre capítulos revisados: I0 e ID-1 por incrementos, con D8 resuelta antes de integrar I1 e I2; ID-2C, `Comparacion.md` e ID-3; PdC-4 y PdC-2, luego PdC-3 y PdC-1, PdC-6 y, en el Bloque 1, PdC-5 (`ART:L909`) | `Integracion/`, con etiquetas y salidas | G2 con SDK fijo; G3 |
> | 5 · Piezas transversales | Mesa de V-EDM, V-ACA, UX y V-NOV: `02-…` (estoy acá, preguntas de consulta, rutas, mapa-simple, mapa en dos niveles, lámina del conjunto), `03-…` y `Anexos/` (glosario y listas). Resumen y remiten al dueño (C-1) | Piezas de `02-…`, `03-…` y `Anexos/` | G1 y G3 |
> | 6 · Cohesión final | Una mesa lee todo junto: vocabulario, remisiones, dueño único, hilo del caso, glosario, láminas, preguntas de consulta (C-11); arma los documentos en `RG/` | Guías integradas, mapa del conjunto, README | G5 por guía; verificación global (`PRF:L73`) |
>
> «Integración» nombra sólo la etapa 4 y los ID-n; la mesa final de `DEV:L266` es la «cohesión».
>
> ```mermaid
> flowchart LR
>   E0[0 Trazado y OK] --> E1[1 Piloto] --> E2[2 Escritura] --> E3[3 Revisión]
>   E3 --> E4[4 Integración del caso] --> E6[6 Cohesión final]
>   E3 --> E5[5 Piezas transversales] --> E6
> ```
>
> **Roles.** Los de F14, más V-AGT (guía 4) y V-CAI (guía 6) (folio 011, §6). **V-NOV** en cada mesa de escritura y de revisión: marca dónde se pierde el destinatario, sin decidir contenido, y **no reemplaza a G4**, que sigue con un lector humano (R2). Quien escribe un capítulo no lo revisa.
>
> **Costo.** Cada etapa se estima y se carga a INFRA antes de lanzarla (`DEV:L288`, L490). La de las etapas 2 a 6 sale del costo del piloto.

Sobre «las guías se escriben con el método que enseñan» (`DEV:L285`): se adopta el método, no el ejemplo (§4, fila 6).

### C-7 · Orden por tema, rutas de lectura y ruta de la PPS (reemplaza `ART` §4.3)

**Hoy.** «Orden global de estudio», anclado a T1–T10 y a horas del corte T-22 (`ART:L290-L331`). §10 deja L-5 abierta (`ART:L953`).

**Decide quien pidió:** las guías son referencia para consultar «ante un tema que traten»; la PPS tal vez use el 20 % (`DEV:L81-L83`). **De [MC]** (`DEV:L86`): orden por tema; el plan sólo da la ruta de la PPS.

**Texto para integrar** (`ART` §4.3, nuevo título «Orden de las guías y rutas de lectura»):

> **4.3.1 Orden de las guías, por tema.** 1 → 2 → 3 → 4 → 5 → 6. Cada guía se apoya en las anteriores. Dentro de cada guía, los capítulos siguen las dependencias de §4.2, no las horas del Plan. Una dependencia queda invertida: N7 alimenta a N1 con «historias, diccionario, matriz» (§4.2) y la guía 3 va después de la 1. Esos artefactos del caso están **dados** en `01-Marco-De-Referencia/Caso-De-Estudio.md`; la guía 1 los usa como dato y remite a la 3, que enseña a producirlos.
>
> **4.3.2 Rutas de lectura** (`DEV:L253-L258`):
>
> | Id | Para quién | Recorrido |
> | --- | --- | --- |
> | RL-1 | El novato | Entra por el caso y su problema (`Caso-De-Estudio.md`, `Estoy-Aca-Que-Aplico.md`), que dan las preguntas que se hace (`DEV:L117-L119`); 1, 2 y 3; después, 4 y 5 si va a trabajar con SDD |
> | RL-2 | Quien conoce el ciclo tradicional y pasa a SDD | 1, 2, 4 y 5 |
> | RL-3 | El grupo que integra IA en la aplicación | 1, 2, 4 y 6 |
> | RL-4 | La PPS | La que fija su plan, con las marcas PPS (4.3.3) |
> | RL-5 | Quien consulta un tema suelto | Por pregunta, desde `Preguntas-De-Consulta.md` y el mapa conceptual, a la sección dueña (C-11) |
>
> Los complementos se leen en el paso de cada ruta que los usa. El caso de estudio es el hilo de las guías 3 y 5 (§7).
>
> **4.3.3 Ruta de la PPS (corte T-22, provisional).** Es el contenido de esta sección en la 1.5, sin cambios (recorrido de las 60 h, comprobación «prerrequisito → tramo», ruta C, lo que va hasta las 200 h), ahora **como ruta de lectura de la PPS** y no como orden de las guías. Si se arma sobre T-24 o sobre lo que siga a la nota *ad honorem*, se rehace esta subsección y las guías no cambian (`DEV:L86`). En el repo: `02-Mapa-Conceptual/Rutas-De-Lectura.md`.

**V-NOV:** «tramo» es el tramo vial y el tramo de horas del Plan; en 4.3.3 la columna pasa a «Tramo de horas del Plan (corte T-22)». RL-1 entra por el caso: sin esa entrada, el novato empieza por las capas de Clean sin la cadena de preguntas de la PoC.

### C-8 · La marca PPS en lugar del nivel

**Hoy.** Columna «Nivel» (`ART:L423`); nivel por el alcance del Plan (`N10:L203-L213`); N8 «nivel: sin fuente» (`ART:L608`).

**Decide quien pidió** (`DEV:L81-L87`; regla 7 de la carta 026): cada guía va completa; «esencial», «complementario» y «opcional» son marcas de la ruta de la PPS, no niveles del tema.

**Texto para integrar** (`ART` §3.1, reemplaza el párrafo «Nivel» de L179; en §5, la columna «Nivel» pasa a «Marca PPS» con los mismos valores):

> **Marca PPS.** Cada unidad y cada tema llevan «Marca PPS: …» con uno de cuatro valores: **esencial**, **complementario**, **opcional** o **sin fuente en el Plan**. Los criterios son los de N10 §5.4, con sus anclas al corte T-22. Dice qué usa la PPS, **no** cuánto se desarrolla el tema: toda guía va completa. Las marcas son provisionales hasta que se arme la ruta RL-4 sobre el plan que rija. N8 pasa de «nivel: sin fuente» a «Marca PPS: sin fuente en el Plan», porque el Plan no nombra SDD; en la guía 5 va completo (respuesta a L-1). Lo mismo vale para N11 y N12, salvo que sus comisiones encuentren ancla en el Plan.

Cambian nombre y lectura; ningún valor.

### C-9 · El caso de estudio y la integración en las dos líneas (en `ART` §7)

**Hoy.** Columna conducida E1 → E2; ID-2 compara una porción, E1, con B y con C (`ART:L849`, L878); afuera, entre otras cosas, «IA, aplicación conversacional» porque «La idea los deja fuera de la versión» (`NI` §1.3).

**Decide quien pidió.** La PoC `Relevamiento-Tramos-Viales-V1` es el «vehículo» de la cadena de razonamiento del novato (`DEV:L117-L119`); pide un «ejemplo de itnegración general para las dos lineas» (`DEV:L569`, literal). **[MC]:** recorrerla completa dos veces, del problema al código Clean (`DEV:L138`).

**Lectura que menos agrega** (`KB-MESA:L257`): de tres aplicaciones (ID-1, B y C) o dos, se toma la de dos. ID-1 no basta como B: recorre E1 → E2 → E4 (`ART:L848`, `NI:L129`), compone puntuales de todos los núcleos (`NI:L113`, L131–L138) y etiqueta I1 a I5 (`DEV:L384`). Le faltan I0, «Del problema a la lista» (E7, `ART:L857`), y el proceso de la fila B.

**Texto para integrar** (`ART` §7, reemplaza el párrafo «La misma porción con B y con C» de L878 y ajusta el árbol de L845–L851):

> **La integración en las dos líneas.** El caso se recorre **completo dos veces**, del problema al código Clean del compromiso:
> - **Línea B, tradicional (hilo de la guía 3):** I0 por el método de N7 (historias, backlog, plan de pruebas) y, desde I1, el código de ID-1. `Integracion/ID-2-Misma-Porcion-B-Y-C/B-Tradicional/` guarda los artefactos del método y enlaza las etiquetas de git de ID-1, sin copiar código. **Adaptación declarada:** el árbol que aprobó quien pidió ponía el código en esa carpeta (`DEV:L386`, L596); se enlaza por `DEV:L425` (§9).
> - **Línea C, con SDD (hilo de la guía 5): ID-2C, A CONSTRUIR.** Aplicación propia en `C-Con-SDD/`, con el alcance del compromiso (E7 → E1 → E2 → E4) y los incrementos I0 a I5, con una etiqueta por incremento. El nivel de producto es el de B (EJ-N7.6); cada historia baja por el ciclo SDD (constitución, spec, Clarify, plan, tareas, código asistido, verificación), con la memoria, las skills y los subagentes de la guía 4. Se construye en la etapa 4 (§3.3); su costo sale del piloto.
> - **Comparación:** `Comparacion.md` (EJ-N8.10) compara paso a paso con el mapa en dos niveles. La medida sigue sobre la porción E1 (K-NI.1), con un solo eje cambiado y el orden de las corridas declarado (`NI` §5.2-§5.3).
>
> **Marca PPS:** la línea B, la de sus unidades; ID-2C, «sin fuente en el Plan» (IC). **La PoC** se llama en las guías «el caso de estudio» y se cita `IDEA`; su base la registra como «RelevamientoVial (V1, ejemplo integrador)» (`LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales.Documentacion/ia-db/README.md:L28`) [E2]: es el mismo objeto.
>
> **Incrementos.** I0 a I7 siguen como etapas del caso, con lo que demuestra cada uno y sus unidades. La columna «Hito (corte T-22)» pasa a la ruta de la PPS (4.3.3). ID-1 lleva una etiqueta de git por incremento, de I1 a I5, y cada capítulo enlaza el estado del código en su punto, sin copias (`DEV:L425`).
>
> **La IA en el caso.** La fila «IA, aplicación conversacional» de `NI` §1.3 cambia de motivo: sigue fuera del compromiso de ID-1, pero no del temario. Es el hilo de las guías 4 y 6 (el asistente de inspección), con datos inventados marcados ILUSTRATIVO (`DEV:L75`); contenido e ids, de N11 y N12.

### C-10 · El plan de construcción (reemplaza `ART` §8)

**Hoy.** «Plan de la segunda instancia (Q7)»: qué se produce, documentos de detalle, piezas del Profile y seis pasos (`ART:L882-L912`).

**Texto para integrar** (`ART` §8, nuevo título «Plan de la construcción (Q7)»; se conservan el párrafo de documentos de detalle, L886, y la condición de cómputo, L912; la fila del piloto, L906, pasa a la etapa 1; las remisiones de fuera de §8, en C-13):

> **Qué se produce, en `RG/`** (árbol de ENM-C, C-4): seis guías y dos complementos, cada uno con documento, lámina, plantillas e `Images/`; el marco (`01-…`); el mapa conceptual (`02-…`: mapa del conjunto, «estoy acá → qué aplico», preguntas de consulta, mapa-simple en PNG, mapa en dos niveles, rutas y lámina del conjunto); métodos y marcos (`03-…`); ejemplos con `Ejemplos.sln`; integración y PdC; anexos (glosario y listas); README y CHANGELOG.
>
> **Piezas del Profile** (`PRF:L45-L50`): marco → `01-…`; mapa conceptual → `02-…` y láminas; documentos por tema → capítulos; métodos y marcos → `03-…`; anexos → `Anexos/` y plantillas por guía; README.
>
> **Orden y compuertas:** etapas 0 a 6 de §3.3. Los seis pasos de la 1.5 quedan en ellas: 1, marco y plantilla → etapa 0; 2, piloto → etapa 1, con su texto; 3, calibrar G4 → salida de la etapa 1; 4, temas → etapas 2 y 3; 5, integración y PdC → etapa 4; 6, README y verificación global → etapa 6.
>
> **Destino del trabajo de las mesas:** `CT/OUTPUTs/Bitacoras-Redaccion/`. **Antes de publicar:** decidir si `RG/` es público o privado.

### C-11 · Preguntas de consulta: el criterio de aceptación del conjunto (nuevo en `ART` §8)

**Decide quien pidió:** las preguntas de `DEV:L83` (L648). **De [MC]:** su uso como criterio de aceptación (`DEV:L89`, L286). No se inventan preguntas.

**Texto para integrar:**

> **Preguntas-De-Consulta.** Cada pregunta real tiene un recorrido: una entrada en `02-Mapa-Conceptual/Preguntas-De-Consulta.md` que lleva, por ancla de id, a las secciones que la responden. La etapa 6 acepta el conjunto sólo si cada pregunta **del criterio** tiene su recorrido completo.
>
> **Criterio de aceptación: las preguntas de `DEV:L83`, literales.**
>
> | Id | Pregunta | Recorrido |
> | --- | --- | --- |
> | CON-1 | «¿Cómo diseño la capa de aplicación?» | Guía 1: U-N1.5, T-N1.5.1 y T-N1.5.2; antes, U-N1.2 |
> | CON-2 | «¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» | Guía 3: U-N7.4 (T-N7.4.2, T-N7.4.3) → guía 1: U-N1.4, U-N1.5 (T-N1.5.1), U-N1.2 (T-N1.2.1) y U-N1.6. Con SDD: guía 5, U-N8.3 |
>
> **Candidatas** (mismo instrumento, no entran en la aceptación): las de `DEV:L34`, literales, y una paráfrasis de `DEV:L125`.
>
> | Id | Pregunta | Recorrido |
> | --- | --- | --- |
> | CON-4 | «¿qué cambia con el uso de spec?» (`DEV:L34`) | Guía 5, U-N8.1 (dueña, C-1) |
> | CON-5 | «¿Cómo son los pasos?» (`DEV:L34`) | Guía 5, unidad puente (ENM-B) |
> | CON-6 | «¿Qué preguntas me hago para identificar qué paso debo aplicar?» (`DEV:L34`) | Unidad puente (ENM-B), «Pregunta para ubicarme» |
> | CON-7 | «¿Cómo construyo los agentes?» (`DEV:L34`) | Guía 4 (N11) |
> | CON-8 | PARÁFRASIS de «cómo se identifican las clases» (`DEV:L125`, descripción, no pregunta) | Guía 1: comparativo (ENM-A), U-N1.4 y U-N1.5 |
>
> **Qué conjunto malo lo pasaría (R2):** uno cuyos enlaces caen en secciones que sólo nombran el término. Por eso se combina con V-NOV y G4: siguiendo el recorrido, el lector responde con un artefacto del caso. Dos preguntas cubren poco: el criterio es necesario, no suficiente. Se amplía sólo con preguntas reales de tutores y pasantes, recogidas en la construcción (A CONSTRUIR).

El criterio se limita a L83 porque así lo fija la carta 026 §4. «¿En qué capa van?» se refiere a las clases de la pregunta anterior: va con ella. CON-3 queda retirado.

### C-12 · Reglas de N10 que cambian

| # | Regla hoy | Ancla | Pasa a ser | Origen |
| --- | --- | --- | --- | --- |
| R-N10.1 | «Cada tema es un documento con frontmatter YAML» | `N10:L160`, L199–L201 | Documento y frontmatter por guía; el tema es sección con id y línea de datos (C-2) | `DEV:L397`, L406 |
| R-N10.2 | «Mermaid en lugar de imágenes, salvo que no haya alternativa» | `N10:L174` | Láminas como excepción, con fuente editable (C-3) | `DEV:L417` |
| R-N10.3 | El mapa-simple «se cita como fuente y no se reproduce» | `N10:L105` | Copia PNG en `RG/02-Mapa-Conceptual/`; el original no se toca | `DEV:L313`, L453 |
| R-N10.4 | Nivel del tema | `N10:L203-L213` | Marca PPS, mismos criterios (C-8) | `DEV:L81-L87` |
| R-N10.5 | «un documento por tema» en lo que se produce | `N10:L306` | Las piezas del árbol (C-10) | `DEV:L397` |
| R-N10.6 | Temas «en el orden de estudio del mapa: N7 → N1 → …» | `N10:L313` | Orden de las guías (C-6, C-7) | `DEV:L449` |
| R-N10.7 | La unidad de revisión es el tema | `N10:L298-L300` | Mesas por capítulo; G1 a G4 por tema; G5 por guía (C-6) | `DEV:L266` |
| R-N10.8 | Roles de F14 | `N10:L244-L257` | Más V-AGT, V-CAI y V-NOV (C-6) | folio 011 §6; `DEV:L284` |
| R-N10.9 | El anexo del tema trae la plantilla comentada | `N10:L170` | La plantilla es archivo de su guía; la sección 7 la comenta y trae la lista | `DEV:L416` |

Siguen igual: la plantilla de siete secciones, las tres condiciones de la pregunta identificadora, las cuatro marcas de evidencia, G1 a G5 y su prueba R2 (§5).

### C-13 · Correcciones menores que la 2.0 arrastra

1. **Documentos de detalle mal rotulados.** Las líneas «Documento de detalle: … — A PRODUCIR» de §5 (`ART:L466`, L512, L553, L602, L636, L684, L728, L769, L811, L817) contradicen `ART:L886`, que los da producidos, 10 de 10. Hay 10 archivos [E1: `ls CT/ARTIFACTs/Temas/`, 2026-12-08]. Pasan a «producido».
2. **«Segunda instancia».** `DEV` dice «construcción». V-NOV marca que son dos nombres para lo mismo. En la 2.0: «la construcción (la segunda instancia del pedido)» la primera vez en §1.4 (`ART:L103-L105`), y «construcción» en todo lo demás.
3. **Ruta del Profile.** `/IA/IA.Prompts/…` no existe [E1: `ls IA/IA.Prompts` falla] (`DEV:L146`). El Profile cita su RuleSet con esa ruta vieja (`PRF:L17`); el archivo está en `IA/PROMPTs/IA.Prompts/PromptFramework/RuleSets/RuleSet-Study-Guide.md` [E1]. Va a K18; la fuente no se toca.
4. **«Tramo»** con dos sentidos (C-7).
5. **Remisiones a §8 fuera de §8.** `ART:L876` (deuda D8): «en el paso 5 de §8» pasa a «en la etapa 4 de §3.3». `ART:L928` (Q7): «La de §8, en ese orden y con esas compuertas» pasa a «La de §3.3 (etapas) y §8». En `ART:L906`, que va a la etapa 1, «paso 4» y «paso 5» pasan a «etapa 2» y «etapa 4».

## 4. Propuestas [MC] evaluadas

| # | Propuesta | Ancla | Decisión | Motivo |
| --- | --- | --- | --- | --- |
| 1 | Tabla de guías y por qué cierra | `DEV:L154`, L164–L176 | **Adoptada** | Coincide con L581 y L651; 60 unidades, un dueño (C-1) |
| 2 | N6 y N9 complementos; N10 método | `DEV:L246-L251` | **Adoptada** | Quien pidió ya tiene las dos carpetas (L627–L635); N10 no tiene unidades (`ART:L815`) |
| 3 | Rutas de lectura | `DEV:L253-L260` | **Adoptada** | Con ids RL-1 a RL-5; corrige «tres rutas» de L298 (C-4, C-7) |
| 4 | Tres consecuencias de L-5 | `DEV:L85-L89` | **Adaptada** | Lectura directa de L81–L83 (C-7, C-8, C-11); los incrementos quedan en el caso y sólo sus horas pasan a la ruta (C-4) |
| 5 | Integración completa dos veces | `DEV:L138` | **Adaptada** | Lectura que menos agrega (`KB-MESA:L257`): B es I0 más ID-1; C es ID-2C, A CONSTRUIR; la medida sigue en E1 (C-9) |
| 6 | Etapas y tres sumas | `DEV:L268-L288` | **Adaptada** | Etapas adoptadas, con mesas para los complementos, el caso y las piezas transversales, y G1 a G5 dentro de ellas. V-NOV, sin reemplazar G4. Preguntas de consulta, adoptadas. «Escribir con el método que enseñan»: se adopta el método (trazado con forma de spec, capítulos como tareas, revisión contra criterios); **se rechaza** como ejemplo de la guía 5: metería un segundo caso, y el conducido es uno (`N10:L103`) |
| 7 | El árbol del repo | `DEV:L296-L395` | **Adaptada** | Siete ajustes (C-4) |
| 8 | La teoría: capítulo, sección, frontmatter por guía, partición de la guía 1 | `DEV:L399-L406` | **Adoptada** | Cumple `PRF:L47` con el capítulo como unidad; la partición la decide el piloto (D1) |
| 9 | Las láminas y la excepción a mermaid | `DEV:L410-L417` | **Adoptada** | El caso que funciona es LD-01; se iguala salvo el formato de salida (C-3) |
| 10 | Los ejemplos y su presentación en Visual Studio | `DEV:L419-L433` | **Adaptada** | MAX_PATH verificado; nombres duplicados SIN VERIFICAR; `capturas/` y `Conceptos-DI/` se citan, porque están en un repo público (C-5) |
| 11 | Lo que no va en el repo | `DEV:L435-L437` | **Adoptada** | Coincide con L486 (C-4) |
| 12 | La copia en PNG del mapa-simple | `DEV:L453`, L415 | **Adaptada** | La copia va en `RG/` y no junto al original, porque `INPUTs/` es intocable; que GitHub no muestre el BMP queda SIN VERIFICAR (C-3, C-4) |

Doce evaluadas: seis adoptadas y seis adaptadas. Ninguna se presenta como decisión de quien pidió.

## 5. Lo que no cambia y por qué

- **Las 60 unidades de N1 a N9, sus 191 temas y los 126 ejemplos** (`ART:L249`, L411, L821): ENM-C cambia forma y lugar, no contenido; suma sólo la integración ID-2C (C-9).
- **La plantilla de siete secciones** (`ART:L163-L175`), que `DEV:L401` confirma, y **G1 a G5 con su prueba R2** (`ART:L233-L243`): cambia sólo la etapa en que corre cada compuerta.
- **Los criterios de la marca** (`N10:L205-L213`): cambia qué miden, no la tabla.
- **El caso:** E1 → E2, K-NI.1, los ejes fijos de `NI` §5.2 y las PdC (`ART:L841-L880`).
- **El piloto** T-N1.1.2, o T-N7.3.3 sin cómputo (`ART:L906`; `DEV:L273`, L448): su texto pasa a la etapa 1.
- **L-3 y L-4**, que responden el organismo y los tutores (`DEV:L478`), y **nada arranca sin OK** (`DEV:L471`): esta enmienda no escribió en `RG/`.

## 6. Efecto sobre los documentos de detalle

Los diez de `CT/ARTIFACTs/Temas/` tienen las mismas secciones [E1: `grep -n '^## [157]\.'`]. Quedan desactualizadas:

| Documento | Sección | Por qué |
| --- | --- | --- |
| Los diez | §1 «Propósito, alcance y lugar en el temario» | Falta la guía dueña (C-1) |
| 01 a 09 | §5 «Evaluación y nivel» | «Nivel» pasa a «Marca PPS» (C-8); el contenido no cambia |
| 01 a 09 | §7 «Insumos para la segunda instancia» | Orden y destino: capítulos de su guía, orden de las guías, `Bitacoras-Redaccion/` (C-6, C-10) |
| 07 y 08 | §1 y §7 | La integración en las dos líneas (C-9) |
| 10 | §3.1 (tabla del mapa, L68: «no se reproduce»), §3.2 (plantilla, mermaid), §3.5 (frontmatter), §3.7 (producción), §5.1 (nivel), §7.1 y §7.2 (qué se produce, orden) | R-N10.1 a R-N10.9 (C-12) |

No se reescriben en esta ronda: la 2.0 los declara «anteriores a la 2.0 en forma y ruta» y la etapa 0 los usa con esta tabla.

## 7. Fuentes

- `DEV`, `N10`, `ART`, `NI` (§1.3, §3.1, §5, §6), `PRF` y `KB-MESA` (L257, L288, L290, L292), por línea en cada punto; folio 011 §5–§7; `002` §3–§6.
- `LE-DB:L137-L154`; `LD/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/Laminas/LEEME.md:L26-L29`; `LD/Guides/Testing/Lab-E2E.WebBlazor-Guides/E2E-Guide/Mapa-Del-Conjunto.md:L4`; `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales.Documentacion/ia-db/README.md:L28`.
- Las dos URL de C-3 y C-5, consultadas el 2026-12-08.
- E1 del 2026-12-08: `ls`, `wc -m`, `git log`, `git ls-tree`, `grep -c` y `curl` sobre `RG/`, `CT/INPUTs/`, `CT/ARTIFACTs/Temas/`, `Bitacoras-Redaccion/`, `LD/`, `ART`, `NI` y github.com/hdcm-dev/Lab-Documentos.

**Versiones:** no se nombra ningún framework nuevo. Visual Studio y Python (guía 4): versión SIN VERIFICAR; se fijan en la construcción. .NET 10 LTS es la de T-N1.1.1 (`ART:L439`).

## 8. Lo que revisé y está bien

1. **La cuenta de unidades por guía cierra:** 30 + 8 + 7 + 4 + 6 + 5 = 60, igual que `ART:L249`. Ningún núcleo de N1 a N9 queda sin guía ni con dos.
2. **El piloto y su alternativa** (`ART:L906`) entran en la etapa 1 con su texto; sólo cambian sus remisiones a los pasos (C-13). `DEV:L273` elige el mismo tema.
3. **Las anclas de las marcas al Plan** (`N10:L209-L211`) siguen valiendo para la ruta de la PPS.

## 9. Preguntas abiertas

- **PA-1 · `B-Tradicional/`: enlace o copia** (C-9). El árbol que aprobó quien pidió pone ahí «historias, backlog, plan de pruebas y código» (`DEV:L386`, L596). Esta enmienda guarda los artefactos del método y enlaza las etiquetas de ID-1. **Recomendación:** enlazar, por «sin copias por incremento» (`DEV:L425`) y para no tener dos códigos de B. Decide quien pidió en la revisión de la 2.0.

## 10. Control de cambios

| Versión | Fecha | Quién | Qué |
| --- | --- | --- | --- |
| 1.0 | 2026-12-08 | comisión constructora (carta 026) | Comisión |
| 1.1 | 2026-12-08 | aplicador ENM-C (carta 028) | Hallazgos de la refutación: H-ENM-C.1, piloto a la etapa 1 y remisiones (C-6, C-10, C-13); H-ENM-C.2, etapas 4 y 5, puntuales en la 2, «cohesión» (C-6); H-ENM-C.3, B = I0 + ID-1 y PA-1 (C-9); H-ENM-C.4, ID-2C (§3, C-9); H-ENM-C.5, dueños (C-1, C-11); H-ENM-C.6, criterio L83 (C-11); H-ENM-C.7, se citan (C-5); H-ENM-C.8, RL-1 (C-7); H-ENM-C.9, anclas y rótulos (C-4, §4, §5, §7); H-ENM-C.10, mermaid y siglas, en parte |

Sigue: integración de la versión 2.0 (WF4b) · presidencia
