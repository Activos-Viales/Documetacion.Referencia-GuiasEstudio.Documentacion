| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | refutador ENM-C (carta `EXP/evidencia/027`) |
| Corrige | — |
| Secciones leídas | ENM-C entero; carta 026 §1–§4 (ENM-C) y §5; folio 011 entero; folio 002 §4–§5; `DEV` L1–L10, L28–L40, L70–L180, L240–L490, L554–L667; `ART` §0 (L44–L53), §3.1 (L163–L179), §4.1, §5 (filas de N1, N7, N8), L821, §7 y §8 enteros, L928; `NI` §1.3, §3.1, §5; `N10`, `PRF`, `LE-DB` y `KB-MESA` en las líneas de §2 |

# Refutación de ENM-C — forma, caso y ruta

## Índice

1. [Hallazgos](#1-hallazgos)
2. [Anclas verificadas](#2-anclas-verificadas)
3. [Lo que revisé y está bien](#3-lo-que-revisé-y-está-bien)

## 1. Hallazgos

### H-ENM-C.1 · P1 · C-10 reemplaza `ART` §8 y deja colgadas las remisiones a sus pasos

- **Ancla (E2 y E3).** C-10 conserva sólo L886 y L912. Pero `ART:L876` dice: «Los resuelve el coordinador (V-COO) en el **paso 5 de §8**». `ART:L906`, que es la fila del paso 2, remite al «paso 4» y al «paso 5». `ART:L928` (Q7) dice: «La de §8, en ese orden y con esas compuertas». El propio ENM-C dice en C-6 «T-N7.3.3 (**paso 2 de §8, sin cambio**)» y en §5 «El piloto… (`ART:L906`)», pero C-10 borra esa fila. Es una contradicción interna.
- **Impacto.** La deuda D8 se queda sin dueño ni momento. El piloto pierde su texto de condición, la elección y la medida de PP-1 a PP-3. La 2.0 queda mitad nueva y mitad vieja (`KB-MESA:L288`).
- **Dirección.** Llevar la fila del paso 2 a la etapa 1 y reubicar D8 en una etapa. En §6, o en un apartado propio, listar las líneas de `ART` fuera de §8 que cambian (L876, L906, L928).

### H-ENM-C.2 · P1 · El plan de construcción no tiene etapa ni mesa para los ejemplos, la integración ni las piezas transversales

- **Ancla (E2).** El §8 actual produce «los 62 AC y los 19 E\* con salida capturada; las PdC» (`ART:L884`), y su paso 5 ordena la integración y las PdC (`ART:L909`). En ENM-C, la etapa 2 es «Una mesa por guía… y una por complemento», y la etapa 4 «arma los documentos». C-10 dice que «la integración de §7 va sobre capítulos revisados», sin decir en qué etapa. Tampoco tienen mesa `01-Marco-De-Referencia/`, `Estoy-Aca-Que-Aplico.md`, `Mapa-En-Dos-Niveles.md`, `03-Metodos-Y-Marcos/` y `Anexos/`.
- **Qué pidió quien pidió.** «construir esas guias con sus ejemplos y ejemplo integrador» (`DEV:L664`; L459).
- **Impacto.** La construcción no se puede lanzar sin volver a decidir quién construye 62 ejemplos, la línea C y tres integraciones, y cuándo (Q10). «Integración» nombra dos cosas: la etapa 4 y el ID-1 a ID-3 de §7. Es el mismo defecto que ENM-C corrigió con «tramo».
- **Dirección.** Agregar a la tabla de etapas la construcción y la captura de los ejemplos, la integración y las PdC (con el orden de L909) y las piezas transversales, cada una con su mesa y su compuerta. Renombrar una de las dos «integraciones».

### H-ENM-C.3 · P1 · «B es ID-1» descansa en un recorrido que las fuentes no dan, y cambia una carpeta que quien pidió aprobó

- **Ancla (E2 y E3).** ENM-C (C-9): «La línea B **es** ID-1, que ya recorre E7 → E1 → E2 → E4». Las fuentes dicen otra cosa:
  - `ART:L848` y `NI:L129` dan «ID-1 Compromiso desde cero · E1→E2→E4», sin E7.
  - ID-1 es una composición de puntuales de todos los núcleos (`NI:L113`, L131–L138), no una corrida del proceso B de `NI` §5.2.
  - Sus etiquetas van de I1 a I5 (`DEV:L384`). I0, «Del problema a la lista» (E7, `ART:L857`), queda afuera.
- **Lo que pidieron.** El [MC] pide recorrer «del problema al código Clean… con el mapa-simple» (`DEV:L138`). Quien pidió vio el árbol con `B-Tradicional/ ← … plan de pruebas y código` (`DEV:L386`) y contestó «la carpeta de ejempos y la de integración parece bien» (`DEV:L596`). ENM-C lo cambia a «sin copiar código» y no lo contrasta con el anexo B.
- **Impacto.** La línea B puede no ser un recorrido completo y comparable con C, que es justo lo que se adaptó para lograr. Y se cambia sin avisar algo que quien pidió aprobó.
- **Dirección.** Anclar la equivalencia, o declarar qué le falta a ID-1 para ser B: I0 por el método N7 y el proceso de la fila B. El cambio frente a L596 va declarado como adaptación, para que quien pidió lo vea en la revisión.

### H-ENM-C.4 · P2 · C-9 crea una aplicación C completa y §3 dice que no crea ejemplos

- **Ancla (E2).** ENM-C:L56 dice «Ninguno crea unidades, temas ni ejemplos». C-9 dice «Línea C… aplicación propia, `C-Con-SDD/`… cada historia del compromiso». Hoy ID-2 «es EJ-N1.16 con EJ-N8.10» (`NI:L143`), sobre la porción E1.
- **Impacto.** Hay una integración nueva, de un tamaño parecido al de ID-1, sin id, sin marca A CONSTRUIR, sin incrementos y sin costo.
- **Dirección.** Declararla como integración A CONSTRUIR, con su id, su alcance y su lugar en las etapas (ver H-ENM-C.2), y corregir L56.

### H-ENM-C.5 · P2 · Hay temas con dos o tres lugares dueños, contra la regla que el propio C-1 declara

- **Ancla (E2).** C-1 declara: «un tema tiene un solo lugar dueño» (`DEV:L279`). Sin embargo:
  - El comparativo con vista, servicio y DAL está en la guía 1 («abre con el comparativo») y en `03-Metodos-Y-Marcos/Clean-Frente-A-Vista-Servicio-DAL.md` (C-4 y C-10).
  - El mapa en dos niveles está en `02-Mapa-Conceptual/Mapa-En-Dos-Niveles.md`, en la unidad puente de la guía 5 y en la lámina de la 5.
  - Tradicional frente a SDD está en `03-…/Tradicional-Frente-A-SDD.md`, en U-N8.1 y en `Comparacion.md` (EJ-N8.10). CON-4 lleva a dos de ellos.
- **Impacto.** Dos mesas escriben lo mismo, o de manera distinta.
- **Dirección.** Nombrar al dueño de cada uno de los tres. Las otras piezas sólo remiten.

### H-ENM-C.6 · P2 · C-11 da por literal lo que no lo es y deja una decisión abierta

- **Ancla (E2).** CON-8 cita «¿cómo se identifican las clases?» como «literal de quien pidió» (`DEV:L125`). La línea dice «cómo se identifica la capa de aplicación, cómo se identifican las clases.»: es una descripción, no una pregunta. CON-3, «¿En qué capa van?», separada de CON-2, pierde a qué se refiere. ENM-C:L255 deja el alcance en condicional: «Si la carta se lee limitada a L83, pasan a “candidatas”». La carta 026 §4 dice «con las preguntas reales que ya dio quien pidió (`DEV:L83`) y sin inventar otras».
- **Impacto.** El criterio de aceptación queda sin decidir, y una paráfrasis pasa por cita.
- **Dirección.** Decidir: L83 como criterio, y L34 y L125 como candidatas marcadas, o un motivo para incluirlas. Marcar la paráfrasis y unir CON-2 con CON-3.

### H-ENM-C.7 · P2 · «Lo que sólo está en el workspace» se adoptó sin verificar, y es falso para las dos rutas

- **Ancla (E1).**
  - `ls -d LAB/capturas LAB/Conceptos-DI` devuelve «No existe el fichero o el directorio».
  - En `ART:L51`, `LAB/` es una sigla de `LD/Guides/Dot-NET-Arquitectura-Guide/Examples/Dot-NET-Arquitectura-Lab/`.
  - `git ls-tree -r --name-only origin/main -- …/capturas …/Conceptos-DI` en Lab-Documentos da 39 archivos, con el remoto `github.com/hdcm-dev/Lab-Documentos` (origin/main `19fa5b9`, 2026-11-27).
  - ENM-C usa además `LAB/` como raíz real (`LE-DB`, `LAB/Lab-Ideas…`).
- **Impacto.** Con la premisa del [MC] (`DEV:L423`) sin evaluar, se copiaría al repo de guías material que se puede citar, en contra de «Lo existente se cita, no se copia».
- **Dirección.** Verificar si Lab-Documentos es público (SIN VERIFICAR), decidir entre citar y traer, y escribir la ruta completa en lugar de la sigla.

### H-ENM-C.8 · P2 · La ruta del novato no arranca desde lo que sabe quien no conoce el mapa-simple

- **Ancla (E2).** Quien pidió: el novato «tiene que empezar a identificar qué preguntas hacerse para saber qué hacer» y la PoC es el vehículo (`DEV:L117-L119`). En ENM-C, RL-1 es «1, 2 y 3», y «El caso de estudio es el hilo de las guías 3 y 5» (C-7). El paso del problema a la lista (I0, E7) llega en la guía 3, la tercera. RL-1 no tiene un paso 0 por `01-Marco-De-Referencia/Caso-De-Estudio.md` ni por «estoy acá → qué aplico».
- **Impacto.** El novato empieza por las capas de Clean sin la cadena de preguntas que la PoC tenía que darle. D5 sólo lo resuelve para las historias.
- **Dirección.** Agregar a RL-1 una entrada por el caso y el problema, o declarar por qué no, con la marca de V-NOV.

### H-ENM-C.9 · P3 · Anclas corridas y decisiones mal rotuladas

- **Ancla (E1 y E2).**
  - «.NET 10 LTS es la de T-N1.1.1 (`ART:L438`)»: L438 es T-N1.0.2; T-N1.1.1 está en L439.
  - «191 temas (`ART:L249`)»: el 191 está en `ART:L411-L413`.
  - La propuesta 4 figura como «Adoptada», pero el [MC] dice que los incrementos «pasan a esa ruta» (`DEV:L86`) y ENM-C los deja en `Caso-De-Estudio.md` (C-4.2): es una adaptación.
  - Plantilla-Agente estaba en la carpeta de SDD de quien pidió (`DEV:L623`) y pasa a la guía 4 (`DEV:L416`), pero no figura entre los seis ajustes de C-4.
- **Dirección.** Corregir las líneas, cambiar el rótulo a «Adaptada» y declarar el traslado con su motivo.

### H-ENM-C.10 · P3 · Forma

- **Ancla (E4).** La carta 026 §2.13 pide mermaid donde aclare. No hay ninguno, y las etapas (C-6) y las rutas (C-7) lo admiten. `ARQ`, `REST` y `LAB/` se usan sin definirlos en las abreviaturas propias (L10), y el documento tiene que ser autocontenido.
- **Dirección.** Un diagrama de etapas y rutas, y las tres siglas en L10. Está a 39 caracteres del tope: compensar.

## 2. Anclas verificadas

| Ancla | Clase | Resultado |
| --- | --- | --- |
| `RG/`: `README.md` de 18 bytes, `.gitignore`, `b54d991 Initial commit` | E1 | Sostiene |
| `mapa-simple.bmp` de 25.145.382 bytes | E1 | Sostiene |
| `ART/Temas` con 10 archivos; `Bitacoras-Redaccion/` vacía | E1 | Sostiene |
| `IA/IA.Prompts` no existe; existe `RuleSet-Study-Guide.md`; `PRF:L17` con la ruta vieja | E1 y E2 | Sostiene |
| `wc -m` 544.232 / 397.165 / 285.934 | E1 | Sostiene |
| Unidades 9, 6, 7, 8, 8, 6, 7, 4 y 5 (suman 60) | E1 | Sostiene |
| `grep -c` CON-n y RL-n en `ART` dan 0 | E1 | Sostiene |
| `LD-01/Laminas`: def.json, svg, jpg y Generadores; `LEEME.md:L26-L29` | E1 y E2 | Sostiene |
| `LE-DB:L148-L154` | E2 | Sostiene |
| `Lab-Ideas…/README.md:L28`, «RelevamientoVial (V1, ejemplo integrador)» | E2 | Sostiene |
| `KB-MESA:L257`, «la que menos agrega» | E2 | Sostiene |
| `Mapa-Del-Conjunto.md:L4` | E2 | Sostiene |
| `PRF:L23, L47, L56, L73, L79` | E2 | Sostiene |
| `N10:L105, L160, L170, L174, L203-L213, L298-L300, L306, L313` | E2 | Sostiene |
| `ART:L163, L175, L179, L277, L423, L608, L815, L821` | E2 | Sostiene |
| `ART:L466` … `L817` «A PRODUCIR» frente a L886 | E2 | Sostiene |
| `DEV:L34, L83, L86, L117-L119, L138, L142, L150-L160, L254-L258, L266, L268, L298, L396-L437, L453, L596, L604-L639, L651` | E2 | Sostiene |
| docs.github.com (non-code files): «GitHub can display several common image formats, including PNG, JPG, GIF, PSD, and SVG». No nombra BMP | URL, 2026-12-08 | Sostiene |
| learn.microsoft.com MAX_PATH: «defined as 260 characters» y «cloning a git repo that has long file names»; en la 1607, registro más `longPathAware` | URL, 2026-12-08 | Sostiene |
| `ART:L438`, T-N1.1.1 | E2 | No sostiene (L439) |
| `ART:L249`, 191 temas | E2 | No sostiene (L411) |
| ID-1 «recorre E7 → E1 → E2 → E4» | E2 | No sostiene (`ART:L848`, `NI:L129`) |
| `LAB/capturas/` y `LAB/Conceptos-DI/` «sólo en el workspace» | E1 | No sostiene (en origin/main de Lab-Documentos) |

## 3. Lo que revisé y está bien

1. **Cobertura de lo que decide quien pidió.** Los ocho puntos de la carta 026 §4 para ENM-C (las guías, el destino y el Profile, el documento por guía, las láminas e `Images/`, `Ejemplos.sln`, las mesas, el orden por tema y la PoC) tienen cada uno su C-n. No falta ninguno sin declarar.
2. **Ninguna propuesta [MC] figura como decisión de quien pidió.** La numeración de las guías se apoya en el «esa guia 4» literal de la 01:02 (`DEV:L651`).
3. **Las restricciones.** `RG/` y `INPUTs/` no se tocaron: la copia en PNG va a `RG/`, no junto al original. Los ejemplos con IA llevan datos inventados ILUSTRATIVO. Las versiones que no se encontraron van SIN VERIFICAR.

Sigue: aplicación · aplicador ENM-C
