| Campo | Valor |
| --- | --- |
| Tipo | refutación a ciegas del trazado |
| Fecha | 2026-12-08 |
| Pieza | G4 · Guía 4 · Agentes (N11, `ART` 2.1 §5.4) |
| Carta | `EXP2/evidencia/012-carta-trazado-de-las-guias.md` §3.2 |
| Leído | `Trazado.md` entero (`T`); `ART` 2.1 §0, §4.2, §4.3.2, §5.4.1, §5.6.1 (L1171-L1208), §5.8.1 (U-N6.2), §6; `PLAN` §3.4, §4.4, §5.3 a §5.5, §6.3; `PL` §3; `N11` §3.2; `REV` AJ-4, AJ-10; `LC-00.def.json` (bloque G4) |

**Cobertura** [E1: `grep -o 'U-N…\|T-N…\|EJ-N…'` sobre `ART` L1022-L1064 y sobre `T`, `comm -23` vacío]: las 6 unidades, los 17 temas y los 16 ejemplos (EJ-N11.1, 11.2, 11.8 a 11.16; EJ-N12.8, 12.11 a 12.14) están, y cada ejemplo se «presenta» una sola vez. Lo que sobra en `T` son remisiones; una de ellas no existe (H1). Largo: 29.969 caracteres (`wc -m`), dentro del tope.

## Hallazgos

**H1 · P1 · Remisión a un id retirado.** Ancla: `T` L125 y L254 («T-N12.5.4»). `ART` L1208: «Los ids T-N12.5.1 y T-N12.5.4 no existen: N12 los retiró en su versión 1.1 y su contenido es de N11 (U-N11.2 y T-N11.3.3)». Impacto: la guía pondría un ancla rota (`#t-n12-5-4`) y la remisión recíproca que pide V-COO no cierra; viola «nada que no esté en `ART`». Dirección: remitir a T-N12.5.2 (caso de uso como herramienta, `ART` L1190) o a U-N12.5; si nadie en N12 trata «cómo una app .NET expone sus herramientas por MCP», declararlo en §9 como hueco del temario (errata a EXP2), sin inventar el tema.

**H2 · P1 · Un capítulo depende de uno posterior.** Ancla: `T` L101 («EJ-N11.9 … la apertura del capítulo lo usa como base de los tres; se presenta en T-N11.6.1») y L103. El enunciado común es la base de U-N11.4 y U-N11.5 («Los marcos se leen contra `00-Comun/` y su `SALIDA.md`», `ART` L1059), pero su descripción con los seis campos queda en el capítulo 6. Impacto: el lector de los capítulos 4 y 5 corre o lee seis ejemplos sin el enunciado ni la verificación que los mide. Dirección: presentar EJ-N11.9 en la apertura de U-N11.4 (o en la apertura de la guía, que ya lo anuncia en dos líneas); T-N11.6.1 lo usa por id. Ajustar §8, que ya lo escribe primero.

**H3 · P1 · El proveedor del Agents SDK no está entre los del Plan.** Ancla: `T` L124 («Tres proveedores … T-N11.4.2 (alternativa de la clave)») y L282 (`OPENAI_API_KEY`). T-N12.3.4 son Ollama, Gemini y Claude (`ART` L1185); `PLAN` L362: «El modelo de IA se elige por configuración: el servidor Ollama local, Gemini en su nivel gratuito o Claude por su API (AJ-4, AJ-10)». La clave de OpenAI es un cuarto proveedor. Impacto: la remisión promete una alternativa que no sirve al Agents SDK, y el cruce `ART` («o una clave de API del proveedor», L1059) frente a `PLAN` §5.5 no está declarado. Dirección: corregir la fila de §4 y llevar el cruce a §9 para quien pidió: o excepción declarada para EJ-N11.11, o Gemini por su endpoint compatible con OpenAI, SIN VERIFICAR hasta el piloto.

**H4 · P2 · Las rutas que leen la 4 sin la 6 no pueden correr los ejemplos.** Ancla: `T` L41, L234 y L255. RL-1 y RL-2 leen 4 y 5, no 6 (`ART` L44-L45); el montaje del servidor es T-N12.3.5 (guía 6), y el trazado deja «sólo una nota … sin enseñarlo». Además suma U-N6.2 como prerrequisito, que `ART` no pone (filas U-N11.x; §4.2 no tiene flecha N6 → N11). Impacto: prerrequisito fuera de `ART` en la ficha y en el frontmatter, y un lector de RL-2 sin camino para ejecutar. Dirección: en la apertura de U-N11.4, la vía «leer la `SALIDA.md`», que la evaluación ya admite («Ejecutar o leer», fila U-N11.4); U-N6.2 como «para ejecutar», no como prerrequisito, y llevarlo a §10 o a errata.

**H5 · P2 · La lámina promete una grilla que la tabla no tiene.** Ancla: `T` L173 («una columna por concepto»), L194 («una columna por pieza»), L204-L205 y L175. Las columnas de T-N11.6.2 (L152) no tienen modelo y contexto, subagente ni MCP; L173 habla de «siete conceptos» y los elementos 4 a 11 dibujan ocho piezas. Además se pide coincidir con `G4-MON` («Ejemplo común: el asistente de inspección de tramos», `LC-00.def.json`), pero ningún elemento lleva ese texto. Impacto: el lector busca en `Comparacion.md` una columna MCP que no existe; la lámina hermana del conjunto no coincide. Dirección: el elemento 17 nombra las columnas reales; contar las piezas igual en L173 y en el boceto; sumar el texto de `G4-MON` al elemento 3.

**H6 · P2 · La primera corrida del novato es la de un marco del capítulo 4.** Ancla: `T` L98 (EJ-N11.12 en T-N11.1.1) y L100 (EJ-N11.15 nombrado en T-N11.3.1). Impacto: en la primera sección, antes de saber qué es agente, herramienta o MAF, el lector lee la salida de un agente MAF en C#. Dirección: en T-N11.1.1 mostrar la corrida marcada sin código ni nombre de marco, con remisión explícita «se arma en T-N11.4.3»; o declarar en §9 que la elección es de `ART` (fila U-N11.1) y que el piloto mide si se entiende.

**H7 · P2 · `traces` con puntos suspensivos.** Ancla: `T` L236. `PL` §3: «`traces`: los ids del temario que la guía cubre». Con «…», un `grep` de cobertura (V-COO, G5) no ve U-N11.2 a 11.5, 15 temas ni 12 ejemplos. Dirección: la lista explícita de los 6 + 17 + 16 ids.

**H8 · P3 · Nombres de carpeta en dos convenciones.** Ancla: `T` L218, L100 y L287. La guía va a `RG/Guias/04-Agentes-Orquestacion-Skills-Memoria/Agentes-Orquestacion-Skills-Memoria.md`, cuando `PLAN` L373 pide «nombres cortos» (MAX_PATH) y el resto usa `04-Agentes`. EJ-N11.8 lleva el id en la carpeta y las otras seis no; no está en el árbol de `PLAN` L343. L287 atribuye `00-Comun/ … 06-Agent-Skills/` a `ART` §6, pero los nombres son de `PLAN` §5.4. Dirección: una convención, `04-Agentes` y carpetas sin id, con el id en el README y en el proyecto; ancla corregida a `PLAN` §5.4.

**H9 · P3 · El índice confunde al novato.** Ancla: `T` L67-L75 y L90. V-NOV marcó la confusión entre «Agents SDK» y «Agent Skills», pero el índice no dice el fabricante («cada sección dice el fabricante»: el índice sigue sin decirlo). Suman «Agent OS» y MAF sin expandir, y «Frameworks» (U-N11.4) frente a «Marcos» (U-N11.5). Dirección: sin tocar los títulos de `ART`, la línea de qué responde cada capítulo nombra los fabricantes (OpenAI; Builder Methods; estándar abierto), expande MAF y aclara que las dos familias son marcos.

**H10 · P3 · `Plantilla-CLAUDE.md` sin contrastar con la fuente oficial ya citada.** Ancla: `T` L150. Las secciones van «SIN VERIFICAR contra una fuente oficial», pero `MEM` (https://code.claude.com/docs/en/memory, `ART` §0) es oficial y está en la lista de fuentes del capítulo (L100). `PLAN` L157 nombra «`CLAUDE.md` o `AGENTS.md`», y la plantilla no dice nada de `AGENTS.md`. Dirección: que quien escriba contraste las secciones con `MEM`, y una línea sobre `AGENTS.md` (remisión a T-N8.2.1).

## Lo que resiste

- El orden de las unidades respeta los prerrequisitos de `ART` (U-N11.4 y U-N11.5 no dependen entre sí) y la guía arranca con la 1 terminada (`PLAN` §6.3).
- En el texto para la guía no hay nada privado: no aparecen MyAI, hosts ni «de la casa» (`grep`), se dice «servidor Ollama local» y `ISDD` y `DEV` quedan como notas de trazado.
- Las tres plantillas son las de `PLAN` §5.3, y los textos de `G4-PREG` y de `G4-MARCOS-1` y `-2` coinciden con los del conjunto.

Sigue: aplicación · aplicador G4
