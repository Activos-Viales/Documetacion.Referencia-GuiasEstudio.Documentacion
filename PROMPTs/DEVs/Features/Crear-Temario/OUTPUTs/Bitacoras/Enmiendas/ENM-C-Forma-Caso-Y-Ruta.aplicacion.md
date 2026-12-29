| Campo | Valor |
| --- | --- |
| Tipo | informe |
| Fecha | 2026-12-08 |
| Autor | aplicador ENM-C (carta `EXP/evidencia/028`) |
| Corrige | — |
| Secciones leídas | carta 028 entera; carta 026 §1–§3, §4 (ENM-C) y §5; folio 011 §2–§7; ENM-C 1.0 entero; su refutación entera; `ART` L44–L53, L199–L243, L249, L411–L413, L438–L439, L612, L821, L840–L930; `NI` L113, L129–L143; `DEV` L34, L83, L86, L117–L119, L125, L138, L296–L330, L380–L390, L416, L423, L425, L459, L569, L596, L618–L625, L664 |

# Aplicación de la refutación de ENM-C

## 1. Hallazgos

| Hallazgo | Verificación de la evidencia | Decisión | Cambio (sección) | Comprobación posterior |
| --- | --- | --- | --- | --- |
| H-ENM-C.1 · P1 · C-10 deja colgadas las remisiones a §8 | E2: `ART:L876` «paso 5 de §8»; L906 es la fila del piloto; L928 «La de §8, en ese orden». Sostiene | Aplicar | La fila del piloto pasa entera a la etapa 1, con «paso 4» → «etapa 2» y «paso 5» → «etapa 4» (C-6). Los seis pasos de la 1.5 quedan repartidos en las etapas (C-10). C-13.5 reescribe L876 (D8 en la etapa 4), L906 y L928. §5 y §8.2, ajustados | `grep -c 'paso 2 de §8, sin cambio'` = 0; D8 aparece en la etapa 4 y en C-13 |
| H-ENM-C.2 · P1 · Sin etapa ni mesa para ejemplos, integración y piezas transversales | E2: `ART:L884` (62 AC, 19 E\*), L909 (orden de PdC); `DEV:L459`, L664. Sostiene | Aplicar | Etapa 2: cada mesa construye y captura sus puntuales. Etapa 4 nueva, integración del caso: I0, ID-1, D8, ID-2C, `Comparacion.md`, ID-3 y las PdC en el orden de L909. Etapa 5 nueva, piezas transversales. El marco va en la etapa 0. La mesa final pasa a «cohesión», y «integración» queda para la etapa 4 y los ID-n (C-6, C-10, C-11) | La tabla tiene las etapas 0 a 6; `L909` = 1; `etapa 4 acepta` = 0 |
| H-ENM-C.3 · P1 · «B es ID-1» sin ancla, y cambia una carpeta aprobada | E2: `ART:L848` y `NI:L129` dan E1→E2→E4; `NI:L113` (composición); `DEV:L384` (I1–I5), L386 («plan de pruebas y código»), L596 («parece bien»). Sostiene | Aplicar, y la parte que decide quien pidió va a preguntas | La línea B pasa a ser I0 por el método de N7 más ID-1, con lo que le falta a ID-1 declarado (C-9). El cambio frente a L596 se declara como adaptación y va a PA-1 (§9), con recomendación. D2 y la propuesta 5, ajustadas | `grep -c '**es** ID-1'` = 0 |
| H-ENM-C.4 · P2 · Una aplicación C completa no declarada | E2: ENM-C L56 «Ninguno crea… ejemplos»; `NI:L143` (ID-2 = EJ-N1.16 + EJ-N8.10). Sostiene | Aplicar | La línea C pasa a ser **ID-2C, A CONSTRUIR**: alcance del compromiso, I0 a I5 con etiquetas, etapa 4 y costo del piloto (C-9). Se corrigen L56 (§3), C-5 y §5. El id es nuevo [E1: `grep -c ID-2C` = 0 en `ART` y `NI`] | `ID-2C` aparece 9 veces; la frase vieja de L56, 0 veces |
| H-ENM-C.5 · P2 · Temas con dos o tres lugares dueños | E2: C-1 y C-4 (comparativo), C-3, C-7 y C-11 (mapa en dos niveles), CON-4 (tradicional frente a SDD). Folio 011 §4: es P1 en la lectura P0–P3. Sostiene | Aplicar | Se nombran los dueños: el comparativo, la guía 1 (ENM-A); el mapa en dos niveles, la unidad puente (ENM-B; `DEV:L109`); tradicional frente a SDD, U-N8.1 (`ART:L612`), con EJ-N8.10 como ejemplo medido. `03-…`, `Mapa-En-Dos-Niveles.md` y las láminas sólo remiten (C-1). Los recorridos de CON-4 a CON-6 van al dueño (C-11) | `Dueños de los temas` = 1 |
| H-ENM-C.6 · P2 · Paráfrasis como cita y criterio sin decidir | E2: `DEV:L125` es una descripción; en `DEV:L83`, «¿En qué capa van?» sigue a la pregunta de las clases; carta 026 §4 dice «(`DEV:L83`)». Sostiene | Aplicar | El criterio son las preguntas de L83: CON-1 y CON-2, que suma «¿En qué capa van?». Las de L34 quedan como candidatas literales, y CON-8, como PARÁFRASIS. CON-3 se retira. Se borra el condicional (C-11) | `literal de quien pidió` = 0 |
| H-ENM-C.7 · P2 · «Sólo en el workspace», adoptado sin verificar | E1: `ls -d LAB/capturas LAB/Conceptos-DI` → no existe; `ART:L51` (sigla); `git ls-tree` en origin/main `19fa5b9` = 39 archivos. Visibilidad: `curl` anónimo a github.com/hdcm-dev/Lab-Documentos y a las dos carpetas → 200; a un repo inexistente → 404 (2026-12-08) | Aplicar | Se citan con ruta y revisión, no se traen, porque el repo es público. La sigla de `ART` pasa a `LAB-ARQ/`, con su ruta completa (L10). La propuesta 10 pasa a «Adaptada» (C-5, §4) | `LAB/capturas` = 0 |
| H-ENM-C.8 · P2 · RL-1 no arranca por el caso | E2: `DEV:L117-L119`; RL-1 era «1, 2 y 3». Sostiene | Aplicar | RL-1 entra por `Caso-De-Estudio.md` y `Estoy-Aca-Que-Aplico.md`, y la nota V-NOV lo explica (C-7) | `Entra por el caso` = 1 |
| H-ENM-C.9 · P3 · Anclas corridas y rótulos | E2: `ART:L438` es T-N1.0.2 y T-N1.1.1 está en L439; los 191 temas están en L411 (L249 sí da las 60 unidades); `DEV:L86`; `DEV:L623` frente a L416. Sostiene | Aplicar | L439 (§7); L411 junto a L249 (§5). La propuesta 4 pasa a «Adaptada» y C-4.2 da el motivo. El ajuste 7 de C-4 declara `Plantilla-Agente`. Recuento: seis adoptadas y seis adaptadas | `ART:L438` = 0; 6 filas «Adoptada» y 6 «Adaptada» |
| H-ENM-C.10 · P3 · Forma: sin mermaid, siglas sin definir, tope | E4: carta 026 §2.13; `ARQ` y `REST` no estaban en L10. Sostiene | Aplicar en parte | Un mermaid de etapas (C-6); `ARQ`, `REST` y `LAB-ARQ/` definidas en L10. La compensación del tope se aplica en parte: se compactaron C-3, C-5, §4 (fila 6) y §7 | ```` ```mermaid```` = 1; `ARQ` = 1; `wc -m` = 40.920 |

## 2. Lo que no se aplicó y por qué

- **El tope de 36.000 caracteres (carta 026 §4).** El documento cierra en 40.920. Los hallazgos P1 y P2 piden contenido nuevo (etapas 4 y 5, ID-2C, dueños, candidatas), y la carta 028 pide además las secciones 9 y 10. Llegar al tope habría exigido quitar contenido que ningún hallazgo señala. La presidencia decide si lo exige en WF4b.

## 3. Preguntas abiertas

- **PA-1 · `B-Tradicional/`: enlazar o copiar el código** (§9 del documento). Recomendación: enlazar las etiquetas de ID-1 (`DEV:L425`). Decide quien pidió.

## 4. Observaciones del proceso

- Las secciones 5 a 10 del documento se reescribieron con un script de Python sobre el mismo archivo, no con Edit. El cambio quedó dentro del archivo autorizado; lo demás se hizo con Edit.
- No se ejecutó código de los ejemplos ni se escribió en `RG/`, `ART`, `DEV`, `INPUTs/` ni en la refutación.

Sigue: integración de la versión 2.0 (WF4b) · presidencia
