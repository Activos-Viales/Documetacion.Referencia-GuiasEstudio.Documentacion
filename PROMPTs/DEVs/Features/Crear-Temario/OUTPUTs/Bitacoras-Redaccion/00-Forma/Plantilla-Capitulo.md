| Campo | Valor |
| --- | --- |
| Tipo | plantilla (borrador) |
| Fecha | 2026-12-09 |
| Versión | 0.4 |
| Fase | 1136 (0a), carta `evidencia/001-carta-0a-marco-y-plantilla.md` del expediente 0002; 0.4, carta `evidencia/022-carta-plantilla-0-4-y-marco-0-3.md` |
| Autor | redactor de la plantilla del capítulo |
| Se ajusta en | el trazado (fase 1138), el piloto (fase 1141) y los §10 de los nueve trazados (0.4) |

# Plantilla del capítulo de las guías de estudio

## Resumen ejecutivo

Esta plantilla es la forma con que cada mesa de escritura redacta un capítulo de una guía de estudio. En cada guía, el capítulo es una unidad del temario (`U-…`) y cada sección es un tema (`T-…`) (`PLAN` §5.1). La plantilla fija el frontmatter de la guía, la apertura del capítulo, la forma de la sección con sus siete partes en orden fijo, las reglas de escritura y la lista de verificación de las compuertas G1 y G2, que la mesa aplica antes de pasar a la revisión. No trae contenido de ningún tema: sólo dice qué va en cada lugar, con qué pregunta se completa y de qué fuente sale la regla. Lo que es decisión de esta plantilla, y no de una fuente, va rotulado «criterio de esta plantilla» para que el trazado y el piloto lo confirmen o lo cambien.

## Índice

1. [Siglas y fuentes](#1-siglas-y-fuentes)
2. [Cómo se usa](#2-cómo-se-usa)
3. [El frontmatter de la guía](#3-el-frontmatter-de-la-guía)
4. [La apertura del capítulo](#4-la-apertura-del-capítulo)
5. [La sección: un tema](#5-la-sección-un-tema)
6. [Esqueleto en blanco para copiar](#6-esqueleto-en-blanco-para-copiar)
7. [Reglas de escritura](#7-reglas-de-escritura)
8. [Dos reglas de la revisión de quien pidió](#8-dos-reglas-de-la-revisión-de-quien-pidió)
9. [Lista de verificación G1 y G2](#9-lista-de-verificación-g1-y-g2)
10. [Lo que decide esta plantilla](#10-lo-que-decide-esta-plantilla)
11. [Formas especiales](#11-formas-especiales)

## 1. Siglas y fuentes

Raíz: `/vm_ext/workspaces/workspace-dev`; `CT/` es la carpeta `Crear-Temario/` de la feature.

| Sigla | Qué es |
| --- | --- |
| `ART` | `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, el temario 2.1.2, la versión fija con sus erratas (antes decía 2.0; `TR-G1`, `TR-G4`, `TR-G6`, `TR-MAP` §10) |
| `TR-…` | el `Trazado.md` de cada pieza, en `CT/OUTPUTs/Bitacoras-Redaccion/Guias/<pieza>/`: `TR-G1` a `TR-G7`, `TR-ENT` (complemento de Entorno) y `TR-MAP` (complemento de Mapas); su §10 pide los ajustes de la versión 0.4 |
| `ENM-F` | la enmienda F, `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-F-Guias-4-Y-6-Consola-Y-Proveedores.md` |
| `PLAN` | `CT/OUTPUTs/Plan-De-Desarrollo.md`, el Plan de Desarrollo 1.1 |
| `N10` | `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`, el método, la forma y la producción |
| `PRF` | el Profile `Study-Guide-Documentation.md` del PromptFramework |
| `REV` | `CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md`, los ajustes AJ-1 a AJ-10 de quien pidió |
| `DEV` | la devolución 0001 de quien pidió, citada por línea |
| `REST` | la guía de API REST de Lab-Documentos, que da el modelo del frontmatter |
| `ARQ` | `LAB/Lab-Documentos/Lab-Documentos/Guides/Dot-NET-Arquitectura-Guide/Dot-NET-Arquitectura-Guide.md`, la guía de arquitectura .NET, que da el modelo del frontmatter |
| `LAB` | el laboratorio de Lab-Documentos, raíz de la ruta de `ARQ` |
| `LAB/capturas` | las capturas del laboratorio de `ARQ`, citadas siempre con su revisión |
| `CONV`, `R2` | la convención del documento temático de Lab-Documentos y la ficha de relevamiento R2, citadas por `N10` §4 y §5.3 |
| `R-Dual-Audience` | la regla `Rule-Dual-Audience.md` del PromptFramework, citada por línea |

En la guía publicada, cada sigla citada va en una lista de fuentes al final del documento, con su ruta (piloto, M1). En el capítulo, las fuentes de cada sección van en su parte 7, nunca en un bloque aparte con `####`, y sólo las públicas; la lista del documento la arma la etapa 6 con ellas (carta 019 §5).

## 2. Cómo se usa

- **Dónde se escribe.** Cada mesa escribe sus capítulos en archivos propios dentro de `CT/OUTPUTs/Bitacoras-Redaccion/Guias/`, la carpeta de la pieza, junto a su `Trazado.md`: uno por capítulo, `<nn>-<Guia>/U-<NÚCLEO>.k.md` (en los complementos, que no tienen número, `Complemento-<Nombre>/U-<NÚCLEO>.k.md`), y el frontmatter de la guía en `<…>/00-Frontmatter.md` (criterio de esta plantilla; `TR-G2` §10, PL 7; `TR-G3`, `TR-G6`, `TR-G7`, `TR-ENT` y `TR-MAP` §10; carta 019 §1.2). Un capítulo partido va en un solo archivo (§11.1). Las notas de cada rol, en `<…>/Notas/U-<NÚCLEO>.k.<rol>.md`. Las mesas no editan el mismo archivo, y la etapa 6 arma el documento de la guía en `RG/Guias/<nn>-<Nombre>/<Nombre>.md` (`PLAN` §5.1; `ART` §3.3).
- **La guía 1 va en cuatro documentos.** La guía 1 se publica en cuatro documentos, uno por capa (N1 con U-N1.9 y U-N1.10; N2; N3; N4), con un índice común (decisión de la presidencia tras el piloto, por el largo medido); el frontmatter de cada parte, en §3.
- **Partes de una guía sin id** (las tres de la guía 1, `TR-G1` §2; las dos de la guía 5, «Parte 1 · El diseño» y «Parte 2 · Las pruebas»): van como separador sin nivel de título, una línea con el rótulo en negrita, para no cambiar los niveles ni las anclas; si la guía se parte en documentos, el rótulo es el título del documento (`TR-G1` §10, PL 2; `TR-G5` §10, PL-2).
- **Niveles de título.** En el documento de la guía, el capítulo va con `##` y la sección con `###`; las siete partes de la sección van con `####`. Criterio de esta plantilla: el ancla que se cita desde otra guía es siempre la del tema (`### T-…`), nunca la de una parte, porque las partes se repiten en cada tema y su ancla no es estable.
- **Marco de referencia.** Los escenarios E1 a E7, los contextos C1 a C5, los actores y el caso de estudio se definen una sola vez, en `RG/01-Marco-De-Referencia/`; el capítulo los usa por su id y no los redefine (`PRF`, «Enfoque»; `DEV:L281`).
- **De dónde sale el contenido.** De la ficha de la unidad y de sus temas en `ART` §5, y del núcleo que la desarrolla. La plantilla sólo da la forma.

## 3. El frontmatter de la guía

Hay uno solo por guía, no por capítulo (`PLAN` §5.1; `ART` §3.1, «Forma del material»). La guía 1 se publica en cuatro documentos, uno por capa (N1 con U-N1.9 y U-N1.10; N2; N3; N4), con un índice común (decisión de la presidencia tras el piloto, por el largo medido). **Guía partida:** cada documento parcial lleva su propio frontmatter, con `doc_id` `guia-01-<…>-parte-<n>`, `traces` sólo con sus ids y `related` a las otras partes; las remisiones entre partes van con ruta relativa y el ancla del tema dueño (§5.1), y la introducción de la guía queda en la parte 1 (`TR-G1` §10, PL 9; `ART:L226`, «Partición»). Lleva los campos de `REST` y `ARQ` que `N10` §5.3 relevó, más `traces`, `guia`, `nucleos` y `escenarios`; `sdk_validado` es obligatorio si la guía tiene ejemplos con código.

```yaml
---
doc_id: <id estable de la guía; lo fija el trazado>
doc_type: study-guide
title: <título de la guía>
version: <mayor.menor.parche, por ejemplo 0.1.0>
status: <borrador | vigente>
origin: ai-assisted
confidence: <qué es alta y qué es media; por ejemplo «alta en lo capturado; media en lo rotulado como criterio de esta guía»>
owner: <responsable del repo de guías; nunca el nombre de una persona ni de un host>
last_review: <AAAA-MM-DD>
audience: [<a quién le sirve, en el lenguaje del lector>]
prerequisites: ["<lo que hay que saber antes, con la guía que lo enseña>"]
sdk_validado: "<cada entorno que produjo una salida capturada, con su versión: el SDK de global.json, Python, Node.js, imágenes, motor de contenedores, Compose, navegador, emulador, QGIS, servidor Ollama local y modelo, asistente de código; con dos SDK, por ejemplo «SDK 10.0.400 (capturas L); SDK 10.0.403 (EJ-N1.1, 2026-12-08)»>"
traces: [<ids del temario que la guía cubre: U-…, T-…, EJ-…>]
related: [<otras guías, la carpeta de ejemplos y, si la guía depende de uno, el framework externo por commit, por ejemplo «UICascaron en e63fe48»>]
guia: <número de la guía, de 1 a 8; en los complementos, complemento-entorno o complemento-mapas>
nucleos: [<N1, N2, …>]
escenarios: [<E1, …, E7 que la guía toca>]
---
```

| Campo | Regla | Fuente |
| --- | --- | --- |
| `doc_id` a `related` | Los mismos que usan `REST` y `ARQ`; `title` y `sdk_validado` se conservan aunque la lista de R2 los omita | `N10` §5.3 |
| `sdk_validado` | Cada entorno usado, con versión fija; si las salidas se capturaron con dos SDK, se nombran los dos con lo que salió de cada uno: `"SDK 10.0.400 (capturas L); SDK 10.0.403 (EJ-N1.1, 2026-12-08)"` (piloto, M12). **Ampliado en 0.4:** nombra todo entorno que produjo una salida capturada, no sólo el SDK: Python y Node.js (guías 1, 4 y complemento de Mapas), el navegador de Playwright y la imagen del motor de base (guía 2), el motor de contenedores y Compose (complemento de Entorno), el servidor Ollama local y el modelo de cada corrida (guías 4 y 6), el asistente de código con su versión cuando la salida es una sesión con asistente (guía 5), el emulador y su WebView (guía 7) y QGIS LTR (complemento de Mapas). Nunca el nombre de un host. Si la guía no tiene código, el campo se conserva con «no aplica: la guía no tiene ejemplos con código» (criterio de esta plantilla, por la regla de no omitir; confirmado por `TR-G3` §10) | `PLAN` §5.1; `ART` §3.1; `TR-G1` §10, PL 6; `TR-G2` §10, PL 4; `TR-G4` §10, PL 1; `TR-G5` §10, PL-3; `TR-G6` §10, PL 3; `TR-G7` §10, PL 2; `TR-ENT` §10, PL 2; `TR-MAP` §10, PL 2 |
| `related` | Admite un framework externo por commit («UICascaron en `e63fe48`») | `TR-G7` §10, PL 2 |
| `traces` | Los ids del temario que la guía cubre. Qué se traza lo deja abierto la regla («según el marco de referencia que aplique el Profile»); esta plantilla propone los ids de `ART` y el trazado lo confirma | `R-Dual-Audience:L21`; criterio de esta plantilla |
| `guia`, `nucleos`, `escenarios` | Número de la guía, núcleos que la alimentan y escenarios que toca. Los complementos no tienen número: `guia: complemento-entorno` y `guia: complemento-mapas` | `PLAN` §5.1; `TR-ENT` §10, PL 1; `TR-MAP` §10, PL 1 |
| `nivel`, `ejemplos` | `N10` §5.3 los pensó para un documento por tema. Con un frontmatter por guía, van en la línea de cabecera de cada sección: el nivel es la «Marca PPS», que usa los criterios de `N10` §5.4, y los ejemplos van en «Ejemplos: …» | `ART` §3.1, «Marca PPS» y «Forma del material» |

## 4. La apertura del capítulo

Cada capítulo se lee solo y «abre con qué es, para quién es, qué deja y qué hay que saber antes» (`DEV:L280`; `PLAN` §5.1).

| Bloque | Pregunta que lo completa | Instrucción para quien escribe |
| --- | --- | --- |
| Título | — | `## U-<NÚCLEO>.k <título con el concepto>`, como en la ficha de unidad (`N10` §5.1) |
| Marca PPS | ¿Qué usa la PPS de esta unidad? | Uno de cuatro valores: esencial, complementario, opcional o sin fuente en el Plan (`ART` §3.1). Las guías 4, 5 y 6 van «sin fuente en el Plan» (`PLAN` §4.4). Las variantes de §5.1 (marca partida, condición, ruta C) valen también aquí |
| Qué es | ¿Qué problema del caso de estudio resuelve esta unidad? | Dos o tres frases, sin teoría: la teoría va en la parte 2 de cada tema. Si el título nombra un concepto que ningún tema del capítulo trata, una frase dice dónde se trata (piloto, M11). En la guía 2 el bloque se rotula «De qué va», como pide `ART:L957` (en la 2.1.2; el trazado la citó como L956); las demás guías conservan «Qué es» (`TR-G2` §10, PL 1) |
| Para quién | ¿Quién la necesita, y en qué escenario? | El lector por su rol, con los actores y escenarios del marco |
| Qué deja | ¿Qué va a poder hacer el lector al terminar, y cómo se comprueba? | Un verbo observable y su artefacto (`N10` §5.1); el punto de la definición de terminado que ejercita (`N10` §5.5) |
| Qué hay que saber antes | ¿Qué unidad tiene que haber leído? | Prerrequisitos por id, con la guía y el tema donde se aprenden, en una línea cada uno. Lo que ninguna unidad enseña se declara «se da por sabido» y se anota como deuda del temario (piloto, M10). **Prerrequisito invertido:** lo que el capítulo usa como dato antes de que otra guía lo enseñe se escribe «se da hecho en `Caso-De-Estudio.md`; se aprende en la guía 3, U-N7.3» (`TR-G2` §10, PL 6; `ART` §4.3.1) |
| Ejemplo base (optativo) | ¿Qué ejemplo usan todas las secciones del capítulo? | Sólo si un ejemplo atraviesa el capítulo entero (EJ-N11.9 en U-N11.4): se presenta aquí una vez, con los seis campos de la parte 4, y cada sección lo nombra por id (`TR-G4` §10, PL 5) |
| Temas | — | Lista de los temas del capítulo, cada uno con su enlace |

## 5. La sección: un tema

### 5.1 El título y la línea de cabecera

- **Título:** `### T-<NÚCLEO>.k.j <título>`, por ejemplo «T-N1.1.2 Solución, proyecto, referencia». El id da el ancla estable (`PLAN` §5.1). Criterio de esta plantilla: el ancla se escribe explícita en la línea anterior al título, con el id en minúsculas y guiones (`<a id="t-n1-1-2"></a>`; en el capítulo, `<a id="u-n1-1"></a>`), y las remisiones enlazan a ella, no al ancla automática del título, que depende del texto entero (SIN VERIFICAR por generador). Toda mención de otro T- o U- en prosa o en tabla va como enlace `[T-…](#t-…)`; dentro de los bloques de código, no (piloto, M7). **Enlace a otra guía:** va por el id del tema (o de la unidad) con el ancla de esta regla, marcado para la etapa 6, que pone la ruta entre documentos: `[T-N5.1.4](#t-n5-1-4)<!-- etapa 6 -->`. Ninguno se arma con un ancla inventada ni con la ruta de otro archivo de trabajo (carta 019 §5).
- **Línea de cabecera,** debajo del título y antes de la parte 1: «Marca PPS: … · Escenarios: … · Ejemplos: …» (`PLAN` §5.1). La marca toma uno de los cuatro valores de §4; los escenarios van por id (E1, E2…); los ejemplos van por id con su estado (E existente; E\* sin salida registrada; Er sólo en el remoto; Ext externo; Ext pendiente, externo que todavía no existe en su fuente y no cuenta como existente; AC A CONSTRUIR; `ART` §0, «Marcas»; `ART:L1410`; `TR-G7` §10, PL 3). Si el tema no tiene ejemplo, se escribe «Ejemplos: ninguno» y la parte 4 lo explica. Si un ejemplo tiene tramos con estados distintos, el estado va por tramo: «EJ-N1.1 (E: pasos con 10.0.403; falla con 10.0.400)» (piloto, M2).
- **Variantes de la marca** (todas con uno de los cuatro valores, más un paréntesis):
  - **Marca partida,** cuando `ART` da dos marcas a un tema o a una unidad: «Marca PPS: esencial (parte conceptual) · complementario (práctica)» (`TR-G2` §10, PL 2; `TR-G3` §10; `TR-MAP` §10, PL 3).
  - **Con condición:** «Marca PPS: opcional (condicionado: CI si se provee)» (`TR-ENT` §10, PL 5).
  - **Con la ruta C,** en las guías 4, 5 y 6: «Marca PPS: sin fuente en el Plan (ruta C: esencial)» (`TR-G5` §10, PL-1).
  - **Heredada:** si `ART` no da marca al tema, el tema lleva la de su unidad (`TR-G1` §10, PL 7).
- **Ejemplos que no son del tema:**
  - **De otra guía:** el id con su estado y la remisión: «EJ-N1.13 (E, guía 1: ver [T-N1.…](#t-n1-…)<!-- etapa 6 -->)» (`TR-G2` §10, PL 5).
  - **El mismo ejemplo en dos secciones:** se describe entero, con sus seis campos, en la primera; la segunda escribe «EJ-… (ver [T-…](#t-…))» y, en su parte 4, sólo lo que usa de él (`TR-ENT` §10, PL 4; `TR-G4` §10, PL 4).

### 5.2 Las siete partes, en orden fijo

Son las de `N10` §4, en su orden; el Profile da las partes 2 a 7 y `R-Dual-Audience` suma el resumen ejecutivo (`N10` §4).

| # | Parte | Pregunta guía que la completa | Instrucción para quien escribe |
| --- | --- | --- | --- |
| 1 | Resumen ejecutivo | ¿Qué podrá hacer el lector al terminar que antes no podía? | Abre con «Qué se aprende» y «Qué se necesita»; después, en prosa, de tres a seis frases: qué es, para qué sirve y a quién le sirve |
| 2 | Definición | ¿Qué necesidad nombra la pregunta, y qué concepto vecino no la responde? | Un bloque por concepto, repetido en el orden del tema y sin subtítulos (criterio de esta plantilla; §6 muestra dos): la pregunta identificadora en negrita como primera línea; la respuesta en una frase, en negrita; qué problema resuelve; **qué no es**, con el vecino que se confunde; el ancla de la fuente. La pregunta cumple las tres condiciones de `ART` §3.1: no contiene el término, discrimina y encadena. Los términos de apoyo (SDK, ensamblado, código de salida…) se definen en una frase la primera vez y van al glosario común, en `RG/Anexos/Glosario.md` (`PLAN` §5.3: «En `Anexos/` quedan el glosario y las listas»; `PLAN` §5.4; piloto, M9; el nombre del archivo es criterio de esta plantilla); los términos del caso están en el glosario del marco, `MR` §9. **Sección sin pregunta propia** (las que `ART` marca así, 23 de 191, `ART:L584`): la parte 2 se conserva y abre con «**Pregunta: la de [T-…](#t-…)**», seguida del bloque del concepto con su respuesta y su «qué no es»; no se inventa una pregunta (`TR-G2` §10, PL 3; `TR-G4` §10, PL 3). **Secciones de marco de la guía 4** (`ART` §5.4.1, seis preguntas en orden fijo): la 1 a la 3 (qué es, qué no es, cómo nombra los conceptos) en la parte 2; la 4 y la 5 (instalación con versión, ejemplo) en la parte 4; la 6 (cuándo conviene) en la parte 5 (`TR-G4` §10, PL 2) |
| 3 | Aplicación por escenario | ¿En qué escenario lo necesito, y qué cambia si trabajo con B o con C? | Tabla con las siete filas, de E1 a E7: qué aporta el tema y qué cambia por contexto, de C1 a C5 y CTX-EXISTENTE donde aplique (`ART` §2.2). La fila que no aplica se conserva con «No aplica:» y el motivo; las que no aplican pueden juntarse en una fila: «E3, E6 · No aplica: …» (piloto, M8: propuesta, no medida). Si hay diferencia en C1 entre el desarrollo tradicional (B) y SDD (C), va en un párrafo debajo |
| 4 | Ejemplos concretos | ¿Qué artefacto sale de este paso, y qué paso siguiente lo usa? | El paso del caso conducido que el tema toca. Cada ejemplo lleva: id, estado, qué demuestra, precondiciones, resultado esperado y dónde está (`N10` §4): la ruta en `RG/` (o A CONSTRUIR) y la revisión de cada captura, en una línea; nunca una ruta de la bitácora. La salida de trabajo de la bitácora se copia a `RG/…/SALIDA.md` antes de G2 (piloto, M3). Los archivos que el lector escribe a mano van completos en esta parte; lo que genera una plantilla (`dotnet new`) no se copia (piloto, M4). Si el ejemplo es de una integración, el incremento y su etiqueta de git (`PLAN` §5.6); mientras la integración no exista, la referencia va A CONSTRUIR y G2 la verifica en la etapa 4 (`ART` §3.3). **Ejemplo sin código** (una tabla, un proyecto QGIS, un documento): se muestra el archivo y lo que lo comprueba, una consulta o una salida; su carpeta lleva `README.md`, el archivo y `SALIDA.md`, sin `src/` ni `tests/` (`ART:L1406`); en un ejemplo de documento, su `SALIDA.md` es la revisión de un compañero contra la lista de verificación de su plantilla, con fecha (`TR-MAP` §10, PL 4; `TR-G3` §10). **Corrida con asistente o con modelo:** se dice que no es determinista y se registran herramienta, modelo, versión y fecha (`TR-G5` §10, PL-4; `ART` T-N12.6.1) |
| 5 | Preguntas guía | ¿Qué tengo que poder responder para producir este artefacto o juzgar uno ajeno? | Al menos dos de producción o evaluación (`N10` §5.2), y la de cierre: «¿Cuándo no aplica?» |
| 6 | Criterios de calidad | ¿Cómo distingo una versión buena de una pobre sin preguntarle al autor? | Un par malo frente a bueno, los antipatrones, y al final «Puntos clave», que cierra el cuerpo del tema |
| 7 | Anexo | ¿Qué pregunta guía cada campo de la plantilla? | La plantilla comentada del artefacto, con la pregunta de cada campo, y una lista de verificación. Si la plantilla es un archivo de la guía (`PLAN` §5.3), se remite a él y aquí se comenta. Si el artefacto no tiene archivo propio, se comenta su tabla aquí mismo (`TR-G6` §10, PL 6). Una plantilla que se comenta en dos temas lleva, en el que no completa un campo, la remisión al que lo completa (`TR-G7` §10, PL 5). Cierra con **Fuentes:** las públicas que citó la sección, con URL o ruta en `RG/` y fecha; nunca un bloque aparte con `####` (carta 019 §5) |

Las secciones densas cierran con sus preguntas guía (`N10` §4). Si una parte no aplica al tema, se conserva su título y se explica por qué en una o dos frases (§7).

## 6. Esqueleto en blanco para copiar

~~~markdown
<a id="u-<núcleo>-k"></a>
## U-<NÚCLEO>.k <Título de la unidad>

Marca PPS: <esencial | complementario | opcional | sin fuente en el Plan>

**Qué es.** <…>

**Para quién.** <…>

**Qué deja.** <verbo observable y artefacto>. Se comprueba con <punto de la definición de terminado>.

**Qué hay que saber antes.** <U-… (guía n, «título»)>

**Temas.** [T-<…> <título>](#t-<…>) · [T-<…> <título>](#t-<…>)

<a id="t-<núcleo>-k-j"></a>
### T-<NÚCLEO>.k.j <Título del tema>

Marca PPS: <…> · Escenarios: <E…> · Ejemplos: <EJ-… (estado)>

#### 1. Resumen ejecutivo

**Qué se aprende.** <…>

**Qué se necesita.** <…>

<De tres a seis frases.>

#### 2. Definición

**<Pregunta identificadora del concepto 1, sin el término>**

**Respuesta: <una frase>.**

<Qué problema resuelve.> **Qué no es:** <concepto vecino y por qué no responde la pregunta>. <Ancla.>

**<Pregunta identificadora del concepto 2, sin el término>**

**Respuesta: <una frase>.**

<Qué problema resuelve.> **Qué no es:** <…>. <Ancla.>

#### 3. Aplicación por escenario

| Escenario | Qué aporta el tema | Qué cambia por contexto (C1 a C5, CTX-EXISTENTE) |
| --- | --- | --- |
| E1 | <…> | <…> |
| E2 | <…> | <…> |
| E3 | <…> | <…> |
| E4 | <…> | <…> |
| E5 | <…> | <…> |
| E6 | <…> | <…> |
| E7 | <…> | <…> |

<En C1, B frente a C, si hay diferencia.>

#### 4. Ejemplos concretos

**EJ-<…> (<estado>).** Demuestra <…>. Precondiciones: <…>. Resultado esperado: <…>. Dónde: <ruta en RG/ (o A CONSTRUIR) y revisión de cada captura; nunca una ruta de la bitácora>.

<Archivos que el lector escribe a mano, completos; no lo que genera una plantilla.>

#### 5. Preguntas guía

- <Pregunta de producción.>
- <Pregunta de evaluación.>
- ¿Cuándo no aplica? <…>

#### 6. Criterios de calidad

| Malo | Bueno |
| --- | --- |
| <…> | <…> |

**Antipatrones.** <…>

**Puntos clave.**
- <…>

#### 7. Anexo

<Plantilla comentada del artefacto, o remisión al archivo de la guía.>

**Lista de verificación.**
- [ ] <…>

**Fuentes.** <sólo las públicas, con URL o ruta en RG/ y fecha>
~~~

## 7. Reglas de escritura

| Regla | Qué pide | Fuente |
| --- | --- | --- |
| La sección que no aplica se conserva y se explica | El orden es fijo y ninguna parte se omite; si no aplica, queda su título y una o dos frases con el motivo | `N10` §4; `ART` §3.1 |
| Un ejemplo remite al tema y no explica teoría | Teoría y ejemplo se enlazan por id; la teoría vive en la parte 2 | `PLAN` §5.5 (`DEV:L421`) |
| Lo existente se cita con ruta y revisión | Sin copiarlo. Lo que está sólo en el remoto va «Er» con su commit. Las fuentes privadas no se enlazan ni se nombran: su contenido se traslada con ejemplos propios. El ancla apunta a la línea que dice lo citado, y la cita conserva los calificativos de la fuente (p. ej., «públicos») | `PLAN` §5.5 y §5.7; piloto, M6 |
| No predecir la salida | Un código de error, un mensaje o un valor que no salió de una corrida del mismo caso no se escribe como resultado: se cita la captura con su caso, y lo propio va SIN VERIFICAR hasta correrlo | piloto, M5 (`REVI` H1) |
| Un agente por capítulo | Escribe las secciones del capítulo en una sola pasada (lee una vez sus fuentes); la revisión y la aplicación también van por capítulo | decisión de la presidencia |
| Las versiones van fijas y con fecha | Cada framework, biblioteca o herramienta, con su versión, su fuente oficial y la fecha de verificación; se fija la que usan los laboratorios y las guías de referencia, y la vigente entra sólo con una corrida que la pruebe; sin aquella, la vigente con su fecha, que confirma la corrida del piloto; lo no verificado va SIN VERIFICAR | `ART` §3.1, «Versiones» |
| Mermaid para los diagramas, salvo las láminas | Diagramas como código, válidos; la lámina de la guía es la excepción y va en PNG con su fuente editable | `N10` §4; `PLAN` §5.2 |
| Remisión entre guías en una o dos líneas | Cada tema tiene un solo dueño; lo que se toma de otra guía se resume en una o dos líneas y se remite a la sección dueña, sin volver a explicarlo | `PLAN` §5.1; `ART` §3.1 |
| ILUSTRATIVO | Ejemplo que no sale de una fuente ni de una ejecución: lleva la marca y su motivo, sin ruta ni salida; nunca se presenta como resultado | `N10` §6.1 y §6.2 |
| SIN VERIFICAR | Afirmación que no se pudo comprobar: lleva la marca y qué faltó | `N10` §6.1 |
| Opinión separada del hecho | Lo que es recomendación va rotulado «criterio de esta guía» | `N10` §6.1; `REST`, campo `confidence` |
| Lector novato | Español, prosa clara; cada sigla y cada término se explican en su primer uso, y el término entra al glosario común | carta §1.1; `N10` §4 |
| Material público | No se nombran hosts, servicios ni productos privados; los datos del caso son inventados y van ILUSTRATIVO; no se usan datos reales del organismo ni de sus sistemas. El sistema de referencia se nombra así, «el sistema de referencia», sin su nombre propio (carta 022 §1.2). Lo que los núcleos dicen «de la casa» pasa a la guía con la regla de traducción de `ENM-F` F-1: «los ejemplos de referencia fijan / usan / corrieron» y «servidor Ollama local» (`TR-G4` §10, PL 6) | carta §1.2; `PLAN` §5.7; `ENM-F` F-1 |
| El Plan de Trabajo de la PPS | Se cita como cualquier fuente, con el criterio de la calidad del material: se nombra, se cita textual cuando hace falta y lleva su ancla si le sirve al lector, aunque su repo sea privado (quien pidió, 2026-12-09 01:59: «si se filtra algo en los repos publicos de lo que son planes de trabajo no pasa nada - la cuestion es mantener la calidad del material teorico y practico»). Vale para `PA`, `PC`, `PM`, `PG` y `FPT`. `IDEA` se traslada con un ejemplo propio, y los conocimientos de `IA.Knowledge.Base` no se nombran (`PLAN` §5.7) | carta 019 §5 |
| Fuentes externas en borrador | Un framework externo que todavía cambia (UICascaron) se cita por commit y por concepto, no por API; toda firma de código va «en `<commit>`» | `TR-G7` §10, PL 4 (`REV:L55`) |
| El anexo de una guía no enseña | Un anexo que no es plantilla (`Anexo-Mapeos-EF-Core.md`) es de consulta: cada fila enlaza el ancla del tema dueño y no vuelve a explicarlo | `TR-G1` §10, PL 5; `ART` §4.1.1 |

## 8. Dos reglas de la revisión de quien pidió

**Toda interfaz usa el sistema de diseño V2** (`REV`, AJ-6; `PLAN` §5.5). Vale para el panel de la guía 1, la consola conversacional de la guía 6 y, donde aplique, la app de la guía 7. Los conocimientos de origen son privados: la guía describe el sistema de diseño con ejemplos propios y no los enlaza (`REV`, AJ-6).

**El modelo de IA se elige por configuración** (`REV`, AJ-4 y AJ-10; `PLAN` §5.5). Hay tres proveedores: el servidor Ollama local, que cada pasante monta por su cuenta; Gemini en su nivel gratuito; y Claude por su API. Ningún ejemplo usa una suscripción de consumo como motor (`PLAN` §5.5). La dirección del servidor sale de la configuración, y el texto dice «servidor Ollama local», un solo término (`ENM-F` §4, propuesta 4: «hogareño» queda permitido, pero no se usa; `TR-G6` §10, PL 5), sin nombrar ningún servidor propio. En el nivel gratuito de Gemini, Google puede usar lo que se le manda: sólo van datos inventados, y sus condiciones se verifican al escribir, con la fecha.

## 9. Lista de verificación G1 y G2

La mesa de escritura la aplica a cada tema antes de pasar a la revisión (`ART` §3.3, etapa 2: «G1 y G2, por tema»). Las casillas salen de `N10` §7.3.

**G1 · Forma**
- [ ] El frontmatter de la guía tiene todos los campos de §3, y `sdk_validado` si hay código.
- [ ] El capítulo abre con los bloques de §4, y su lista de temas, que es el índice del capítulo, enlaza cada tema.
- [ ] Cada tema tiene su título con id y su línea de cabecera.
- [ ] Están las siete partes, en orden, ninguna vacía; las que no aplican se explican. Las formas de §11 (cierre de un capítulo partido, tema alias, bloque de aplicación, ficha de hueco) siguen su propia forma.
- [ ] Ninguna pregunta identificadora contiene el término que identifica; la sección sin pregunta propia remite a la que comparte (§5.2, parte 2).
- [ ] Cada «qué no es» nombra al menos un concepto vecino que no responde la pregunta.
- [ ] La respuesta de cada pregunta produce un artefacto que nombra la pregunta siguiente.
- [ ] Los ids (U-, T-, EJ-, E, C) son los de `ART` y del marco.
- [ ] Los diagramas son mermaid válido, salvo la lámina.
- [ ] La parte 3 tiene las siete filas de escenario.

**G2 · Evidencia**
- [ ] Todo ejemplo existente tiene ruta y revisión, y su salida capturada; los Er, capturados desde su commit (`TR-G2` §10, PL 5).
- [ ] `sdk_validado` nombra el entorno de cada salida capturada.
- [ ] No queda ningún AC ni E\* puntual sin construir y capturar: cada uno tiene `SALIDA.md`. La referencia a una integración (ID-n) puede quedar A CONSTRUIR: G2 la verifica en la etapa 4.
- [ ] Todo ILUSTRATIVO está marcado, con su motivo y sin ruta.
- [ ] Toda afirmación tiene ancla o lleva SIN VERIFICAR.
- [ ] Toda versión va fija, con fuente oficial y fecha.
- [ ] No hay datos reales, secretos, hosts ni acceso a la infraestructura; el Plan de Trabajo de la PPS se cita con el criterio de calidad (§7), y no se nombran los conocimientos de `IA.Knowledge.Base` (`PLAN` §5.7).
- [ ] Lo escrito a mano está en la parte 4 o en `RG/…/SALIDA.md` (piloto, M14).

**Qué no detecta esta lista** (`N10` §7.3). G1 la pasa una plantilla llena de frases vacías, o una pregunta que cumple la letra de las tres condiciones y que el novato no sabe responder; por eso se combina con G3 (exactitud) y G4 (identificación con el concepto oculto). G2 la pasa un tema con anclas válidas que no sostienen lo que afirma; por eso se combina con G3. Quien escribe un tema no lo aprueba (`N10` §7.4).

## 10. Lo que decide esta plantilla

Son criterio de esta plantilla, sin fuente que los fije, y los confirman o cambian el trazado (1138) y el piloto (1141):
1. Los niveles de título (§2) y que se cite sólo el ancla del tema.
2. `traces` con los ids de `ART` (§3).
3. `sdk_validado` conservado con «no aplica» en una guía sin código (§3); confirmado por `TR-G3` §10.
4. La parte 3 con las siete filas siempre, para que dos mesas no escriban tablas distintas (§5.2). Las filas que no aplican por el mismo motivo se juntan con la forma de M8, también por rango («E3 a E6 · No aplica: …»), como piden `TR-G5` §10, PL-5 y `TR-G6` §10, PL 4; M8 sigue siendo propuesta, no medida.
5. «Ejemplos: ninguno» en la línea de cabecera cuando el tema no tiene ejemplo (§5.1).
6. La comprobación del aprendizaje dentro de «Qué deja» (§4), que toma `N10` §5.5 sin sumar un bloque.
7. El ancla explícita `<a id>` del capítulo y del tema (§5.1).
8. Un bloque por concepto en la parte 2 (§5.2).
9. El nombre de los archivos de trabajo y el del frontmatter (§2).

Quedan abiertos: el largo de un capítulo, los umbrales de G4 (`ART` §3.3, A CONSTRUIR) y la cantidad de «Puntos clave», que ninguna fuente fija. Del largo hay una sola medida, del piloto: T-N1.1.2 = 11.649 caracteres con código y trampa; el rango del trazado (4.000 a 8.000) sigue SIN MEDIR. No se fija un rango con una sola muestra (piloto, M13); por eso tampoco se fijan los 2.000 caracteres que `TR-G3` §10 propone para el bloque de aplicación (§11.3). El frontmatter de cada documento de la guía 1, que quedaba abierto, lo cierra la 0.4 (§3).

## 11. Formas especiales

Formas que no son un capítulo ni una sección comunes. Las pidieron los §10 de los trazados; no cambian el molde del piloto.

### 11.1 El capítulo partido

Una unidad que el orden de lectura parte en dos lugares del índice: apertura y cierre (U-N1.9), núcleo y cierre (U-N1.10), y las que se abren dentro de otra (U-N2.7 dentro de U-N2.1; `ART` §4.3.1; `TR-G1` §10, PL 1).
- **Un solo archivo de trabajo por unidad,** `U-<NÚCLEO>.k.md`, con los dos bloques en el orden de lectura; la etapa 6 los ubica en el índice.
- **Primer bloque:** el capítulo común, con su ancla `<a id="u-n1-9"></a>`, su apertura (§4) y sólo sus temas.
- **Segundo bloque:** `<a id="u-n1-9-cierre"></a>` y `## U-N1.9 (cierre) <título>` (o «(continuación)»), una línea «Viene de [U-N1.9](#u-n1-9); se lee después de [U-N1.5](#u-n1-5).» y sus temas, sin repetir la apertura. Su lista de temas va en la apertura del primer bloque.

### 11.2 El tema alias

Un tema que `ART` lista en una unidad pero cuyo dueño es otro (T-N4.8.1, T-N4.8.3): título con su id y su ancla, línea de cabecera y una o dos líneas que remiten al dueño. No lleva las siete partes (`TR-G1` §10, PL 3; `ART` §4.1.1, «Regla»).

### 11.3 El bloque de aplicación sin id

Un capítulo o bloque que aplica temas de otra guía y no es dueño de ninguno (el de pruebas de la guía 3; el de U-N8.4 en la guía 5; `ART` §4.1.1). Es una remisión ampliada:
- título sin `U-` ni `T-`, con un ancla propia (`<a id="g3-pruebas"></a>`);
- un resumen, la aplicación a la porción del caso y, por cada tema dueño, una o dos líneas con su enlace;
- sin las siete partes (`TR-G3` §10; `TR-G5` §10, PL-6).

### 11.4 La ficha de hueco

H-1 (guía de usuario por nivel) y H-2 (manual técnico) son fichas de hueco: no son unidad ni tema, y no cuentan como unidad (`ART:L852`, `L1311`). Van al final del capítulo dueño que fija el trazado, con esta forma (`TR-G1` §10, PL 4; `TR-ENT` §10, PL 6):

~~~markdown
<a id="h-2"></a>
### H-2 Manual técnico (ficha de hueco)

Marca PPS: <la de ART> · Escenarios: <E…> · Incremento: I5

**Qué falta.** <el entregable, en una o dos frases>. A CONSTRUIR.

**Qué hay que saber antes.** <U-… y T-… de ART, con enlace>

**Qué deja cuando se construya.** <el artefacto y dónde va en RG/>
~~~

Dos trazados piden cosas distintas: `TR-ENT` la quiere «sin `<a id>` de tema» y `TR-G1` no dice. Se elige un ancla `h-<n>`, que no es de tema: `ART` §4.5 y el incremento I5 nombran H-1 y H-2, y la remisión necesita un ancla estable; con `h-` no se confunde con un tema. Va con `###` porque es parte del capítulo dueño, y sin las siete partes.

### 11.5 Lo que pide la guía 8 (2.1.3)

Lo pide `TR8` §10 (PL-2 a PL-4), y entra con `ART` 2.1.3 (`CT/OUTPUTs/Bitacoras/Integracion-2/Errata-2-1-3.md` §1, «La forma»):
- **PL-2.** La línea de cabecera de una sección admite «Paso: EQ-n», como la de la guía 5 admite el paso de Spec Kit (`TR5` §10, PL-7).
- **PL-3.** Los rótulos fijos de `TR8` §3 (inferencia, convención de la guía, autopublicado, proveedor) valen como marcas, junto a ILUSTRATIVO.
- **PL-4.** El ejemplo que espera a la publicación lleva «A CONSTRUIR: se captura con la publicación» (EJ-N14.7).

## Control de cambios

| Versión | Fecha | Quién | Cambio |
| --- | --- | --- | --- |
| 0.1 | 2026-12-08 | Redactor de la plantilla (fase 1136) | Borrador inicial |
| 0.2 | 2026-12-08 | Aplicador (fase 1136) | Refutación 0a: suscripción (H2), ancla explícita (H3), esqueleto de la parte 3 y de la parte 2 (H7, H10), campos del ejemplo (H8), CTX-EXISTENTE (H9), integraciones A CONSTRUIR en G2 (H11), regla de versiones (H12), siglas, archivos de trabajo e índice en G1 (H15). Detalle en `Aplicacion-0a.md` |
| 0.3 | 2026-12-08 | Aplicador (fase 1141) | Molde del piloto (M1 a M14): siglas `ARQ`, `LAB`, `LAB/capturas` y lista de fuentes (M1), estado por tramo (M2), «Dónde» en `RG/` y código escrito a mano en la parte 4 (M3, M4), «No predecir la salida» (M5), ancla a la línea y calificativos (M6), remisiones como enlace (M7), filas «No aplica» juntas (M8), términos de apoyo y glosario (M9), «se da por sabido» (M10), concepto del título tratado en otro lado (M11), `sdk_validado` con dos SDK (M12), medida del largo sin rango (M13), casilla G2 (M14). Decisiones de la presidencia: un agente por capítulo (§7) y guía 1 en cuatro documentos con índice común (§2, §3). Detalle en `Piloto/Molde-Aplicado.md` |
| 0.4 | 2026-12-09 | Aplicador (carta 022); presidencia (regla del Plan, 02:1x) | Los §10 de los nueve trazados y la carta 019 §5, sin tocar el molde: `ART` 2.1.2 y sigla `TR-…` (§1); archivos de trabajo en `BR/Guias/` y complementos (§2); partes sin id (§2); frontmatter por parte de la guía 1, `guia: complemento-*`, `sdk_validado` ampliado y `related` por commit (§3); «De qué va», prerrequisito invertido y ejemplo base (§4); enlace a otra guía, Ext pendiente, variantes de la marca, ejemplo de otra guía o en dos secciones (§5.1); glosario en `RG/Anexos/Glosario.md`, como `PLAN` §5.3 y §5.4, sección sin pregunta propia y secciones de marco (§5.2); ejemplo sin código y corrida no determinista (parte 4); fuentes en la parte 7; Plan de Trabajo sin anclas, sistema de referencia sin nombre, `ENM-F` F-1, fuentes en borrador y anexo (§7); sin «hogareño» (§8); casillas (§9); formas especiales: capítulo partido, tema alias, bloque de aplicación y ficha de hueco (§11). Detalle en `Aplicacion-PL-0.4-MR-0.3.md` |
| 0.5 | 2026-12-10 | Aplicador de la errata (carta 037 §3.4; fase 1163) | Con `ART` 2.1.3: `guia` admite 8 (§3; `TR8` §10, PL-1) y §11.5 con PL-2 a PL-4 de la guía 8 |
