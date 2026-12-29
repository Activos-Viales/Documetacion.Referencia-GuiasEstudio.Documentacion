Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:19-03:00
Quién: presidencia de la mesa

# Carta — comisión constructora de la versión 2.0 (núcleos nuevos y enmiendas)

Sos **la comisión constructora** del ítem que te nombra el despacho (`ÍTEM`). La mesa trabaja sobre el temario de guías de estudio del proyecto de activos viales. Sos un solo agente que despliega las voces del ítem: cada una aporta desde su oficio y deja sus objeciones. Trabajás a ciegas: no ves el trabajo de los otros ítems de la tanda.

Raíz de toda ruta: `/vm_ext/workspaces/workspace-dev`. Abreviaturas:
- `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`;
- `EXP/` = `CT/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/`;
- `DEV` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md`, la devolución de quien pidió (667 líneas);
- `ART` = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`, versión 1.5. Sus siglas de fuentes están en su §0.

## 1. Lo que leés antes de escribir

1. **`EXP/actuaciones/011-providencia-devolucion-y-version-2.md`, entero.** Es el contrato de esta ronda: objetivo, Q8 a Q10, P0–P3, las restricciones duras 1 a 9 y las voces V-AGT, V-CAI y V-NOV.
2. **`DEV`.** Lo leés entero una vez (Read en dos tramos: 1–463 y 464–667), porque toda la ronda sale de ahí.
   - **El texto de quien pidió es decisión.** Lo marcado **[MC]** es una propuesta de Mi-Claudia: la adoptás, la adaptás o la rechazás, con motivo y ancla.
   - Ante una duda sobre qué dijo quien pidió, manda el anexo B (L554–L667).
   - Citá `DEV` por línea: `DEV:L<n>`.
3. **`EXP/actuaciones/002-providencia-contrato-de-entrada.md` §3 a §6** (Q1–Q7, P0–P3, restricciones y convenciones).
4. **La forma de los núcleos:** `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`, secciones «4. Plantilla del tema» y «5. Forma de cada tema en el temario».
5. **En `ART`, lo que toca tu ítem:** primero `grep -n '^#'` y después por sección. Siempre leés §0 (anclas y marcas), §2 (escenarios E1–E7, contextos C1–C5 y actores) y §4.1 a §4.3.
6. **Lo propio de tu ítem** (§4 de esta carta).

## 2. Reglas comunes

1. **Ninguna afirmación sin ancla.** El ancla es `ruta/desde/la/raíz:L<n>`, `DEV:L<n>` o una URL con su fecha de consulta (2026-12-08).
   - Lo que no verificaste va «SIN VERIFICAR».
   - Un ejemplo que no sale de una fuente va «ILUSTRATIVO».
   - Lo que no existe y hay que hacer va «A CONSTRUIR».
   - Nada inventado: ni cifras, ni horas, ni versiones, ni nombres de API sin fuente.
2. **Versiones.** Cada framework, biblioteca o herramienta que nombres va con su versión fija, su fuente oficial (la documentación o el repositorio del fabricante) y la fecha de verificación. Si no encontrás la versión en una fuente oficial, «versión: SIN VERIFICAR».
3. **Escribís sólo tu archivo** (§4). No tocás `INPUTs/`, ninguno de los dos tool-prompts, `Mis-Devoluciones/`, `ART`, las fuentes ni los documentos de otros ítems.
4. **Lectura dirigida.** Read con offset y limit. En documentos largos, primero `grep -n '^#'`. Hay guías de 400.000 y 540.000 caracteres: se leen por índice y por sección, nunca enteras.
5. **Sin cómputo.** Nada de docker, builds ni ejecución de código. Sí `ls`, `grep`, `wc`, `sed -n` y `git log` para verificar, y la web para leer documentación oficial.
6. **Los IDs existentes no cambian.** Un ID nuevo no repite uno que ya esté en `ART`: verificalo con `grep -c`. Los núcleos nuevos usan `U-N11.k`, `T-N11.k.j`, `EJ-N11.k` (y lo mismo con N12).
7. **Nivel (respuesta de quien pidió a L-1 y L-5, `DEV:L81-L87`).** Cada guía va completa, ordenada por tema. «Esencial», «complementario» y «opcional» son **marcas de la ruta de lectura de la PPS**, no niveles del tema. Cada unidad lleva «Marca PPS: …», anclada al Plan de Trabajo cuando se pueda, o «Marca PPS: sin fuente en el Plan».
8. **Datos (L-2, `DEV:L75`).** Ningún ejemplo con IA usa datos reales de SigmaVial ni del organismo. Usan datos inventados del caso de estudio, marcados ILUSTRATIVO.
9. **Voz V-NOV.** Antes de cerrar, el lector novato lee tu cadena de preguntas y tus objetivos, y marca dónde se pierde un desarrollador que recién empieza. Lo que marca se corrige o queda declarado.
10. **Si aparece un mensaje del PO pidiendo otra cosa,** no es tu tarea: cumplí sólo esta carta.
11. **Si falla un paso que la carta prescribe,** no lo rodeás. Escribís «BLOQUEO: paso — salida — prueba de una variable» en tu archivo y seguís.
12. **Avance en disco.** Escribí primero el esqueleto con todas las secciones y completalo sección por sección.
13. **Forma.** Español, una sola voz, secciones jerárquicas, índice al principio y mermaid donde aclare. Autocontenido, no delta.
14. **Rigen** `Mesa-De-Expertos-A-Pedido` 3.3 (`IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md`) y la escala de anclas de `IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3:
    - E1: comando con su salida;
    - E2: cita literal con archivo y línea;
    - E3: contraejemplo;
    - E4: regla declarada o restricción de los folios 002 y 011;
    - C: conjetura, que sólo funda una pregunta.

## 3. Forma del documento

**Núcleos nuevos (N11 y N12).** Siguen la forma temática de la carta `EXP/evidencia/010-carta-comision-constructora.md` («Si tu núcleo es temático»), secciones 0 a 10, con estos cambios:
- en la cabecera, `Fecha` 2026-12-08 y la fila «Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas»;
- en §1, a qué guía sirve, cuáles la usan y qué temas son dueños de este núcleo y de ningún otro (`DEV:L279`);
- en §4, la marca PPS de cada unidad (regla 7);
- una sección «Propuestas [MC] evaluadas»: cada propuesta de `DEV` que toca el núcleo, con su decisión (adoptada, adaptada o rechazada), el motivo y el ancla.

**Enmiendas (ENM-A, ENM-B y ENM-C).** Secciones:
0. Cabecera, título e índice.
1. Alcance: qué puntos de `DEV` cubre, por línea.
2. Voces y desacuerdos.
3. **Lo que cambia**, punto por punto. Cada punto lleva qué dice hoy `ART` (con línea), qué decide quien pidió o qué se adopta de [MC] (con `DEV:L`), y el texto listo para integrar. Las unidades y los temas nuevos van con la forma de N10 §5.
4. Propuestas [MC] evaluadas: decisión, motivo y ancla.
5. Lo que no cambia y por qué.
6. Efecto sobre los documentos de detalle de `CT/ARTIFACTs/Temas/`: qué secciones quedan desactualizadas.
7. Fuentes.
8. Lo que revisé y está bien (hasta tres ítems).

La última línea no vacía es `Sigue: refutación · refutador <ÍTEM>`.

## 4. Los ítems

### N11 · Agentes, orquestación, skills y memoria, y los marcos para construir y para organizar agentes (guía 4)

- **Archivo:** `CT/OUTPUTs/Bitacoras/Nucleos/11-Agentes-Orquestacion-Skills-Memoria.md`, de 24.000 a 38.000 caracteres.
- **Voces:** V-AGT, V-SDD, la de .NET, la de contenidos académicos, la de editores y V-NOV.
- **Lo que decide quien pidió:**
  - **Los conceptos elementales:** agentes, orquestación, skills y memoria, en una guía que se antepone a la de SDD (`DEV:L158`, L646).
  - **Los seis frameworks** como unidades, con una sección por cada uno y después un ejemplo simple por cada uno, con una o dos tareas (`DEV:L184-L192`, L651–L661). El ejemplo es común, para contrastarlos entre sí.
  - **«SDD», no «spec»** (`DEV:L160`).
- **Propuestas [MC] que evaluás:**
  - el dueño único de modelo, contexto, herramienta, agente y memoria (`DEV:L164`);
  - las dos familias, las tres unidades y el mismo orden de preguntas por sección (`DEV:L194-L199`);
  - el «Agents SDK», con el OpenAI Agents SDK y el Claude Agent SDK al lado (`DEV:L200`);
  - Semantic Kernel y Microsoft Agent Framework (`DEV:L201`);
  - los ejemplos en Python (`DEV:L202`);
  - el asistente de inspección de tramos como ejemplo común, con `Comparacion.md`, `SALIDA.md`, modelo local y versión fija (`DEV:L210-L226`);
  - lo que ya hay en la casa (`DEV:L204-L208`). Verificalo vos.
- **Fuentes de la casa:**
  - `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/Claude-Guide/` (General-Guide y Metodologias-Guide, §3 y §6);
  - `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/SDD-Guide/`;
  - de `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/`: el capítulo 10 de `Dot-Net-Integration-AI-Layer-Guide.md`, por índice, y `Examples/12-*`, `13-*` y `14-*`;
  - el N8 (`CT/OUTPUTs/Bitacoras/Nucleos/08-Desarrollo-Asistido-IA-SDD.md`), §1.4 y §7.2 (K19).
- **Fuentes externas:** la documentación oficial de cada framework. Buscá la página del fabricante y su versión vigente al 2026-12-08, y anotá URL y fecha. Para BMAD Method y Agent OS no hay nada en la casa (`DEV:L208`): la fuente es su repositorio o su sitio oficial.
- **Ejemplos:**
  - los existentes, con su ruta verificada con `ls`;
  - los A CONSTRUIR, con su carpeta propuesta en el árbol de `DEV:L370-L378`;
  - la carpeta común, `00-Comun`.

### N12 · Capa de IA y aplicaciones conversacionales en .NET (guía 6)

- **Archivo:** `CT/OUTPUTs/Bitacoras/Nucleos/12-Capa-IA-Y-Aplicaciones-Conversacionales.md`, de 24.000 a 38.000 caracteres.
- **Voces:** V-CAI, la de .NET, QA, UX y flujo de usuario, la de contenidos académicos y V-NOV.
- **Lo que decide quien pidió:** una guía complementaria a la de arquitectura .NET que trate la capa de IA, combinada con aplicaciones conversacionales (`DEV:L156`, L644).
- **Propuestas [MC] que evaluás:**
  - qué hace la guía 6 (`DEV:L174`);
  - qué la separa de la de SDD (`DEV:L164`);
  - lo que ya hay para ella (`DEV:L178-L182`);
  - el asistente de N11 como semilla (`DEV:L225`);
  - su forma de probar, distinta de la guía 2 (`DEV:L180`).
- **Fuentes de la casa, todas por índice:**
  - `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/Dot-Net-Integration-AI-Layer-Guide/`:
    - `Dot-Net-Integration-AI-Layer-Guide.md` (544.000 caracteres);
    - `Conversational-Design-Framework-Guide.md` (397.000);
    - `Examples/README.md` y los README de los 17 ejemplos;
    - `Demos/MovilidadUrbana.Asistente/README.md`;
    - `Laminas/LEEME.md` (LD-01);
  - los ocho `IA/IA.Knowledge.Base/Knowledges/Knowledge-AI-Layer-*.md`, por sección;
  - `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/indexes/14_Asistente.md` y `15_Asistente-Medicion-Y-Verificacion.md`.
- **Aplicación al caso vial.** Esas guías «son generales y académicas; la guía 6 las aplica al caso vial» (`DEV:L179`). Las unidades se aplican al organismo vial del caso de estudio (`ART` §7), con datos inventados (regla 8). Los ejemplos de Lab-Documentos se citan por ruta y no se copian.
- **Marca PPS.** Si el Plan de Trabajo no nombra la IA en la aplicación, «Marca PPS: sin fuente en el Plan».

### ENM-A · Enmienda de N1 y N5: Clean frente a vista/servicio/DAL, la E2E y las pruebas por línea (guías 1 y 2)

- **Archivo:** `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-A-N1-N5-Comparativo-Y-Pruebas.md`, de 16.000 a 28.000 caracteres.
- **Voces:** la de .NET, QA, la de contenidos académicos y V-NOV.
- **Lo que decide quien pidió:**
  - el comparativo con el modelo vista, servicio y DAL, con sus modelos de persistencia, para recalcar las problemáticas y cómo estructurar el código en Clean (`DEV:L125`);
  - cómo se identifica la capa de aplicación y cómo se identifican las clases (`DEV:L125`);
  - la consulta «¿Cómo diseño la capa de aplicación? ¿Cómo traduzco el backlog funcional en clases C#? ¿En qué capa van?» (`DEV:L83`);
  - la guía 2: pruebas unitarias, de integración y E2E, con el mismo estilo de relato que Lab-E2E (`DEV:L152`).
- **Propuestas [MC] que evaluás:**
  - la forma del comparativo (`DEV:L127-L134`). Comprobá con `grep` que el N1 no lo tenga;
  - su lugar al abrir la guía 1 y en `03-Metodos-Y-Marcos/` (`DEV:L168`, L317);
  - la entrada de consulta que cruza U-N7.4 y U-N1.5 (`DEV:L88`);
  - para la guía 2, todo lo de `DEV:L228-L244`: la E2E completa en la guía y opcional en la PPS, la integración contra PostGIS, que la guía 3 cierre con sus pruebas, la copia vigente de la serie E2E y el hilo «la prueba depende de la capa»;
  - el CI en la guía 2 (`DEV:L248`).
- **Fuentes:**
  - los núcleos `01-…` y `05-…` de `CT/OUTPUTs/Bitacoras/Nucleos/`;
  - `ART` §5.1.1 y §5.4.2;
  - el Knowledge `Clean-Architecture-DataManager` y los `DataTier-DataBase-Layer*`, por sección;
  - de Microsoft, la página oficial sobre arquitecturas comunes de aplicaciones web (la arquitectura en N capas frente a Clean), con URL y fecha;
  - `LAB/Lab-Documentos/Lab-Documentos/Guides/Testing/`, verificando con `ls` las dos copias de la serie E2E.

### ENM-B · Enmienda de N7 y N8: la unidad puente del mapa-simple al SDD, y el alcance de N8 (guías 3 y 5)

- **Archivo:** `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-B-N7-N8-Puente-Y-Alcance.md`, de 18.000 a 30.000 caracteres.
- **Voces:** V-SDD, V-AGT, la de metodologías ágiles, la de contenidos académicos y V-NOV.
- **Lo que decide quien pidió:**
  - el SDD estándar con specs, con las nociones de agentes, skills y memoria, mediante Claude (`DEV:L21`);
  - un mapa como el mapa-simple para diseñar con SDD (`DEV:L32`), que responda sus cuatro preguntas (`DEV:L34`): ¿qué cambia con el uso de spec?, ¿cómo son los pasos?, ¿qué preguntas me hago para identificar qué paso aplicar?, ¿cómo construyo los agentes?;
  - una guía para quien viene del mapa-simple y tiene que diseñar con SDD (`DEV:L36`, L107);
  - la guía de SDD en dos partes: el diseño bajo la arquitectura Clean de la guía 1, y las specs para las pruebas E2E y unitarias (`DEV:L152`, L581);
  - «SDD», no «spec» (`DEV:L160`).
- **Propuestas [MC] que evaluás:**
  - el mapa en dos niveles, con su tabla de pasos (`DEV:L44-L67`). Contrastalo con el curso: abrí la URL de `DEV:L32` y anotá la fecha;
  - la unidad puente como apertura de la guía 5 (`DEV:L109`);
  - el ingreso de agentes, skills y memoria a N8 en forma práctica, con los conceptos dueños en la guía 4 (`DEV:L113`, L162);
  - el «hueco» del curso (`DEV:L42`). Verificalo vos;
  - la comparación paso a paso entre las dos líneas y el documento `Tradicional-Frente-A-SDD.md` (`DEV:L67`, L318).
- **Fuentes:**
  - los núcleos `07-…` y `08-…` (en el N8, §1.4 y §7);
  - `ART` §5.2.1 y §5.3.1;
  - la descripción textual del mapa-simple en `EXP/evidencia/002-mapa-simple-teselas.txt` y en el N7 (EJ-N7.1);
  - `LAB/Lab-Documentos/Lab-Documentos/Guides/IA/SDD-Guide/` y la Metodologias-Guide de Claude-Guide.
- **El ID de la unidad puente** lo fijás vos, sin repetir uno existente (regla 6).

### ENM-C · Enmienda de forma, caso y ruta: las guías, su documento y su lámina, el árbol, la integración en las dos líneas, la ruta de la PPS y la mesa de construcción

- **Archivo:** `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-C-Forma-Caso-Y-Ruta.md`, de 22.000 a 36.000 caracteres.
- **Voces:** coordinador y productor, editores de material y de libros, la de contenidos académicos, la de devops, UX y V-NOV.
- **Lo que decide quien pidió:**
  - **Las guías** (`DEV:L150-L160` y L578–L581):
    - una de arquitectura .NET con los fundamentos, y las demás que usan la arquitectura .NET Clean como medio;
    - la de pruebas;
    - la tradicional;
    - la de SDD, en dos partes;
    - una guía de capa de IA (`DEV:L156`);
    - quizás una de agentes antes de la de SDD (`DEV:L158`);
  - **el destino:** el repo `Documetacion.Referencia-GuiasEstudio`, al que se le aplica el Profile `Study-Guide-Documentation` (`DEV:L142`);
  - **la forma:** un documento autocontenido por guía, con índice (`DEV:L397`, L596);
  - **las láminas:** una lámina conceptual por guía y una carpeta de imágenes por módulo (`DEV:L408`, L599–L639);
  - **los ejemplos:** `Ejemplos.sln` y los ejemplos en carpetas (`DEV:L596`);
  - **cómo se escriben:** trazado, mesas por capítulo, revisión e integración, sin que los temas pierdan identidad (`DEV:L266`);
  - **el orden:** las guías como referencia ordenada por tema, más allá del plan acotado de la PPS (`DEV:L81-L83`);
  - **la PoC** como vehículo de la cadena de razonamiento (`DEV:L117-L119`).
- **Propuestas [MC] que evaluás:**
  - la tabla de guías y por qué cierra (`DEV:L154`, L164–L176);
  - N6 y N9 como complementos y N10 como método (`DEV:L246-L251`);
  - las rutas de lectura (`DEV:L253-L260`);
  - las tres consecuencias de la respuesta a L-5 (`DEV:L85-L89`);
  - la integración completa dos veces (`DEV:L138`);
  - las etapas y las tres sumas de la producción (`DEV:L268-L288`);
  - el árbol del repo (`DEV:L296-L395`);
  - cómo se organiza la teoría (`DEV:L399-L406`), incluidos el frontmatter por guía y la partición de la guía 1;
  - las láminas (`DEV:L410-L417`), incluida la excepción a mermaid;
  - los ejemplos (`DEV:L419-L433`);
  - lo que no va en el repo (`DEV:L435-L437`);
  - la copia en PNG del mapa-simple (`DEV:L453`, L415).
- **También decidís:**
  - qué reemplaza en `ART` a §3.3 (producción), §4.3 (orden), §7 (caso) y §8 (plan de la segunda instancia);
  - qué reglas de N10 cambian;
  - cómo se marcan las unidades en la ruta de la PPS;
  - el instrumento «Preguntas-De-Consulta» como criterio de aceptación del conjunto, con las preguntas reales que ya dio quien pidió (`DEV:L83`) y sin inventar otras.
- **Fuentes:**
  - el N10;
  - `CT/OUTPUTs/Bitacoras/NI-Caso-De-Estudio.md` y `CT/OUTPUTs/Bitacoras/00-Cohesion-Global.md`;
  - `ART` §3.3, §4, §6, §7 y §8;
  - el Profile, `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`;
  - el antecedente de Lab-E2E (`DEV:L268`), en `LAB/Lab-E2E.WebBlazor/Lab-E2E.WebBlazor.Documentacion/ia-db/README.md` y su manifiesto. Verificalo vos;
  - `ls` de `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio/`, sin escribir nada ahí.

## 5. Lo que devolvés

Tu texto final, de 5 líneas como máximo:
- la ruta del archivo;
- sus caracteres (`wc -m`);
- cuántas unidades, temas y ejemplos nuevos o cambiados;
- cuántas propuestas [MC] evaluaste y cómo quedaron;
- los BLOQUEOS, si hubo.
