| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | revisor de consistencia (carta `EXP/evidencia/037`) |
| Corrige | — (propone cambios a `ART` 2.0, `PLAN` 1.0 y `PROMPT`) |
| Leído | cartas 037 y 026 §2; folio 011; `ART` §0–§4, §6–§8 y §10; `PLAN`, `PROMPT`, `INI`, `EST` y `029`; `DEV` L15–L493; los informes de la aplicación final y del redactor del prompt |

**Siglas:** las de la carta 026, más `PLAN` = `CT/OUTPUTs/Plan-De-Desarrollo.md`, `PROMPT` = `CT/Redaccion-Guias-Y-Ejemplos.md`, `INI` = `CT/Establecer-Planificacion-Y-Temario.md`, `EST` = `CT/OUTPUTs/Bitacoras/Integracion-2/Estimacion-Construccion.md` y `029` = `EXP/evidencia/029-prompt-base-redaccion-original.md`.

# Consistencia entre el temario 2.0, el Plan de Desarrollo y el prompt de construcción

## Índice

1. [Tabla de cotejo](#1-tabla-de-cotejo)
2. [Hallazgos](#2-hallazgos)
3. [El prompt: observaciones, rutas y diff](#3-el-prompt-observaciones-rutas-y-diff)
4. [Lo que revisé y está bien](#4-lo-que-revisé-y-está-bien)

## 1. Tabla de cotejo

| Concepto | `ART` | `PLAN` | `PROMPT` | ¿Coinciden? |
| --- | --- | --- | --- | --- |
| Guías y complementos | Seis más dos (L329) | Igual (§4.1) | Igual (L48) | Sí |
| Núcleos y unidades por guía | 31, 8, 7, 6, 5, 8, 6 y 5, que suman 76 | Igual; aclara las ~77 de `EST` (L170) | Sin cifras | Sí, salvo la guía 6 (H-CS.5) |
| Rutas de lectura | RL-1 a RL-5; RL-3 con U-N7.3 (L396) | RL-3 sin U-N7.3 (L197) | Remite al README | No (H-CS.5) |
| Ruta y marca PPS | Decisión en L81–L83 y [MC] en L87 (L212); la ruta C con U-N11.1 a U-N11.3 (L441) | Ancla única `DEV:L81-L87` (L56); la ruta C sin N11 (L208) | Regla sin origen (L124) | No (H-CS.4 y H-CS.6) |
| Etapas y compuertas | 0 a 6, con G1 a G5 (§3.3) | 0 a 6, más la versión preliminar (§6.1) | 0 a 6, más la versión preliminar (L57–L71) | Sí, salvo el orden de N6 (H-CS.1) y el piloto (H-CS.11) |
| Voces | F14, más V-AGT, V-CAI y V-NOV (§3.3) | Por mesa (§6.2), con códigos sin definir | L81–L83 | Sí (H-CS.13) |
| Árbol | §8, con siete ajustes | §5.4, con esos ajustes | «El árbol del Plan» (L85) | Sí |
| Ejemplos y `Ejemplos.sln` | Tres clases (§6) | §5.5 | L49–L50 y L120 | Sí; falta dónde vive el código antes de revisarlo (H-CS.3) |
| Cuentas | 76 unidades, 243 temas, 168 ejemplos, de ellos 80 A CONSTRUIR y 19 E\* (L1186) | 76 unidades; ~245 temas; ~84 A CONSTRUIR (L419) | — | Las unidades sí; los ejemplos no (H-CS.12) |
| Preguntas para quien pidió | §10: L-1 a L-5, D-1 a D-6, P-ENM-A.1 a 4, PA-1, PN-1 a PN-4, PP-1 a PP-4 | §9: de 9.1 a 9.8 | Ninguna (el redactor dejó 3) | No (H-CS.8) |
| Público o privado | «Quien pidió decide» (L1273) | «Hoy es público», falta confirmarlo (L315) | «Se verifica» (L85) | No: ya está medido (H-CS.2) |

## 2. Hallazgos

**H-CS.1 · P1 · N6 entero antes de la guía 1 rompe una dependencia.**
- **Ancla:**
  - `PLAN:L385` dice «N6 antes de la 1».
  - `ART:L1079` dice «U-N6.4 y U-N6.5, después de N3 y N4», y en `ART:L1086` U-N6.4 pide N1, N3 y N4.
  - `PROMPT:L61` y `ART:L240` dan una regla general: «cada complemento antes de la primera guía que lo usa».
- **Cambia:** `PLAN` §6.3; una frase en `PROMPT:L61` y otra en `ART:L240`.
- **Dirección:** N6 va en dos tramos, como en `ART` §4.2:
  - U-N6.1 a U-N6.3, antes de la guía 1;
  - U-N6.4 y U-N6.5, después de la guía 1 y antes de U-N5.4.

  La regla pasa a decir «la parte del complemento que esa guía usa». Tiene razón `ART`.

**H-CS.2 · P1 · Los dos repos ya son públicos, pero los tres documentos lo tratan como algo pendiente y nadie nombra el `.Documentacion`.**
- **Ancla:**
  - La presidencia lo midió a las 02:13, con la API anónima: los dos repos dan `private: false` (despacho del folio 013).
  - `ART:L1273`, `PLAN:L312-L318` («Falta confirmarlo…») y §9.4, y `PROMPT:L85`.
- **Cambia:** `PLAN` §5.7 y §9.4, y una línea en `ART:L1273` y otra en `PROMPT:L85`.
- **Dirección:**
  - Que los dos repos son públicos va como dato, con su fecha y su método, no como pregunta.
  - La 9.4 suma qué se versiona del `.Documentacion`: `PROMPTs/DEVs/`, `Mis-Devoluciones/` y las bitácoras, que traen rutas del workspace. Hoy no tienen seguimiento.
  - «Lo que no va al repo» no quiere decir «privado».

**H-CS.3 · P1 · El código entra en `RG/` antes de la revisión, y eso contradice al prompt.**
- **Ancla:**
  - `PLAN:L394`: «El código va directo a `RG/`: la base técnica en la etapa 0, los puntuales en la 2».
  - `PROMPT:L85`: «Al repo de guías va sólo el material terminado».
  - `PROMPT:L128`: «Nada… se publica sin mi revisión».
  - `RG/` es público (H-CS.2).
- **Cambia:** `PLAN` §6.3, y `PROMPT:L85` y L120.
- **Dirección:**
  - Definir qué es publicar: el push a la rama principal del remoto.
  - Definir dónde vive el código hasta la etapa 3: en una rama de trabajo o en local, sin push. Entra a la rama principal recién cuando pasa G3 y la revisión de quien pidió.

**H-CS.4 · P1 · El Plan junta en una sola ancla la decisión y la propuesta [MC], que `ART` ya separó.**
- **Ancla:**
  - `PLAN:L56` cita `DEV:L81-L87` (L-1), y `PLAN:L58`, `DEV:L81-L86` (L-5).
  - En `DEV`, L81–L83 es texto de quien pidió y L85–L89 es un bloque [MC].
  - `ART:L212` y §10 lo corrigieron por H-CC2.1. `grep -c 'DEV:L81-L87'` da 0 en `ART` y 1 en `PLAN` [E1].
  - `PROMPT:L124` y L69 dicen en primera persona dos propuestas: la marca PPS ([MC] L87) y el criterio de las preguntas de consulta ([MC] L89).
- **Cambia:** `PLAN` §2, y `PROMPT:L124` y L69.
- **Dirección:**
  - En `PLAN`, como en `ART`: «L81–L83, decisión; L86 y L87, [MC] adoptada (`ENM-C` C-7 y C-8)».
  - En `PROMPT`, un paréntesis con el origen («propuesta de la mesa, `ENM-C` C-8, confirmada por la presidencia»).

**H-CS.5 · P2 · En el Plan, RL-3 y la guía 6 no traen U-N7.3.**
- **Ancla:** `ART:L396` y la fila de la guía 6 en §4.1.1, que aplicó H-RF2.1 después de que se escribiera el Plan; `PLAN:L197` («1, 2, 4 y 6») y L166.
- **Cambia:** `PLAN` §4.1 y §4.3.
- **Dirección:** sumar «U-N7.3 antes de U-N12.2». Tiene razón `ART`.

**H-CS.6 · P2 · La ruta C de la PPS, en el Plan, no tiene los prerrequisitos de la guía 4.**
- **Ancla:** `PLAN:L208` recomienda «U-N8.0, T-N8.2.2 y T-N8.4.1»; `ART:L441` pone U-N11.1 a U-N11.3 antes de U-N8.0, con sus horas SIN VERIFICAR (H-RF2.3).
- **Cambia:** `PLAN` §4.4.
- **Dirección:** sumar U-N11.1 a U-N11.3 antes de U-N8.0, con sus horas SIN VERIFICAR.

**H-CS.7 · P2 · El Plan quedó atrás de la aplicación final en las versiones y en el Agents SDK.**
- **Ancla:**
  - `PLAN:L443` dice «BMAD, Agent OS y Agent Skills están SIN VERIFICAR».
  - `ART:L919-L920` ya los fija, con su fecha: BMAD v7.2.1, Agent OS v3.0.0 y `skills` 1.9.1.
  - `PLAN:L461` pone el Claude Agent SDK «como variante opcional».
  - `ART:L917`: el Claude Agent SDK no es un séptimo marco y no tiene «ni variante de EJ-N11.11» mientras PN-1 siga abierta.
- **Cambia:** `PLAN` §8 y §9.3.
- **Dirección:**
  - Las versiones, las de `ART`, con su fecha. Sólo sigue SIN VERIFICAR que la etiqueta sea la del módulo `skills/method`.
  - En la 9.3, el Claude Agent SDK va como mención, y hay variante sólo si quien pidió la elige.

**H-CS.8 · P2 · Hay tres listas de preguntas para quien pidió, y no coinciden.**
- **Ancla:**
  - `PLAN:L48` dice que §9 trae lo que preguntan las enmiendas y los núcleos, pero faltan PN-3 y PN-4 (`ART:L1371-L1372`).
  - La pregunta 3 del redactor del prompt no está en ninguno de los tres: «¿sigue haciendo falta `Knowledge-Migraciones-SQL-Versionadas-Esqueletos`?» (`PROMPT:L79`).
  - `ART` §10 no remite a 9.1, 9.2 ni 9.4.
- **Cambia:** `PLAN` §9 y una línea de `ART` §10.
- **Dirección:**
  - `PLAN` §9 suma PN-3, PN-4 y la pregunta del Knowledge.
  - `ART` §10 remite a `PLAN` §9 para el OK, el lanzamiento y el público o privado.

**H-CS.9 · P2 · El prompt perdió «completa y operativa» y achica ID-2C.**
- **Ancla:**
  - `029:L27`: «la mesa debe diseñar la aplicación y el servicio completa y operativa». Se reemplazó sin dar motivo para esa frase.
  - `PROMPT:L50`: «el ID-2, la misma porción…».
  - `ART` §7: ID-2C es una «aplicación propia» que crece de I0 a I5.
- **Cambia:** `PROMPT:L50` y L67.
- **Dirección:** recuperar «completa y operativa», y decir que ID-2C es una aplicación propia, de I0 a I5, que se compara sobre la porción E1.

**H-CS.10 · P2 · Ninguno dice cómo se corrige el temario durante la construcción.**
- **Ancla:**
  - `PROMPT:L79` conserva «trabajar en el temario», literal de `INI:L61`, y `PROMPT:L122` dice que los ids no cambian.
  - `PLAN:L263` habla de «el temario final».
  - Ni `PLAN` §6.3 ni `ART` §8 traen una regla.
- **Cambia:** `PLAN` §6.3, y una nota debajo de `PROMPT:L79`, como la de L83.
- **Dirección:**
  - La 2.0 queda fija y ninguna mesa edita `ART`.
  - Un error del temario va como errata al expediente 0002; la presidencia lo resuelve, y sale una 2.x con su control de cambios.

**H-CS.11 · P3 · Hay tres versiones de qué preguntas responde el piloto.**
- **Ancla:**
  - `ART:L239`: la etapa 1 responde la primera pregunta de PP-1 y PP-2; la carga de T3 se mide en la etapa 2, y PP-3, en la 4.
  - `PLAN:L332` dice «PP-1, PP-2 y E8», y E8 es PP-4.
  - `PROMPT:L60`: «las preguntas abiertas».
- **Cambia:** `PLAN` §6.1, `PROMPT:L60` y una línea de `ART` §10.1.
- **Dirección:** el reparto de `ART:L239`, más PP-4.

**H-CS.12 · P3 · La cuenta de ejemplos A CONSTRUIR no se concilia.**
- **Ancla:**
  - `ART:L1186`, L1204 y L240 dicen 80; `PLAN:L419`, ~84, de `EST` §3.
  - Los temas son 243 [E1] contra ~245.
- **Cambia:** `PLAN` §7.
- **Dirección:** una línea como la de L170: «`ART` cuenta 80 y 243; `EST` supone ~84 y ~245». Las cifras de `EST` no cambian.

**H-CS.13 · P3 · V-NOV: siglas que quien pidió no tiene cómo leer.**
- **Ancla:**
  - `PLAN:L368` usa V-EDL y V-PRO, que no están definidas en `ART` ni en `PLAN` (`grep -c` da 0 en `ART`).
  - `PLAN` cita H-N12.1 (L189) y K19 (L127) sin decir qué son.
  - De CON-2 se salta a CON-4: CON-3 se retiró en `ENM-C:L277`, y ni `ART` ni `PLAN` lo dicen.
- **Cambia:** `PLAN` §6.2 y §4.2; `ART` §8.
- **Dirección:** una clave de voces (código y rol de F14), y una línea que diga «CON-3 se unió a CON-2».

**H-CS.14 · P3 · El prompt describe mal dos insumos y no nombra el método.**
- **Ancla:**
  - `PROMPT:L34` dice «uno por núcleo», y son 10 de 12 [E1: `ls`].
  - `PROMPT:L35` dice que «cada núcleo cierra» con sus Insumos, y N10 no los tiene [E1: `grep -l`, 11 de 12].
  - El método de preguntas y respuestas de `INI:L35` no aparece en `PROMPT`.
- **Cambia:** `PROMPT:L34-L35` y Reglas.
- **Dirección:**
  - Decir «N1 a N10» en L34 y «N1 a N9, N11 y N12» en L35.
  - Sumar una regla: «cada sección abre con su pregunta identificadora (temario §3.1)».

## 3. El prompt: observaciones, rutas y diff

- **Las observaciones de `DEV:L480-L488`:** las ocho están aplicadas o declaradas; la de L488 va a `PLAN` §9.2 [E2: lo cotejé con `PROMPT`].
- **Las secciones:** conserva las de `INI`: Contexto, Objetivos, Solicitudes, Reglas y Framework con su Profile [E1: `grep '^#'`].
- **Las rutas:** las 25 existen [E1: `test -e`]. La del Profile es la vigente, y existe el RuleSet que cita. El Profile, en su L17, cita el RuleSet con la ruta vieja, como avisa L140.
- **Las restricciones:** no contradice el folio 011 §5 ni `DEV`.
- **El diff contra `029`:** cambiaron cinco líneas, y cuatro tienen motivo (`Redactor-Prompt.informe` §2). La pérdida sin motivo es la de H-CS.9.

## 4. Lo que revisé y está bien

1. **`PLAN` §7 es igual a `EST`, cifra por cifra:** los comparables, el volumen, las nueve filas, el total de ≈ 19.600 (con su rango de 13.700 a 26.600) y el cómputo.
2. **`PLAN` §3.1 responde el «¿Qué opinás?» de `DEV:L23`.** Con fundamento anclado; cubre `DEV:L441`, L445–L453 y L459–L490.
3. **Coinciden en los tres** las guías, el árbol, las clases de ejemplos y las etapas 0 a 6, y `Bitacoras-Redaccion/` está vacía, como dice `PLAN` §10 [E1: `ls -A`].

Sigue: aplicación de consistencia · aplicador WF4c
