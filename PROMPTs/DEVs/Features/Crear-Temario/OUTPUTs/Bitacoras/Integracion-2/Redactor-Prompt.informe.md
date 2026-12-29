# Informe del redactor del prompt de construcción

Carta `EXP/evidencia/033`; folios 011 (§5, punto 6) y 012. Archivo editado: `CT/Redaccion-Guias-Y-Ejemplos.md`, 16.925 caracteres [E1: `len`]. Original en `EXP/evidencia/029`.

## 1. Observaciones de `DEV:L481-L488`

| Línea | Observación | Cómo quedó |
| --- | --- | --- |
| L481 | Contexto en una línea | Aplicada. Vuelven los insumos del prompt inicial (SigmaVial, Plan de Trabajo, Lab-Documentos, Lab-E2E, Lab-Ideas con `Relevamiento-Tramos-Viales-V1`, URLs del SDD). Se suman el temario 2.0, `ARTIFACTs/Temas/`, núcleos y enmiendas, el expediente 0001, el Plan de Desarrollo y el mapa-simple |
| L482 | Las solicitudes piden crear el temario | Aplicada. Nueva sección Objetivos. Etapas 0 a 6 de ENM-C C-6 con sus compuertas; preguntas de consulta como criterio (C-11); versión preliminar para pasantes (`DEV:L451`) |
| L483 | Ruta del mapa-simple | Aplicada. La vieja no existe [E1: `ls` falla]; va `…/Crear-Temario/INPUTs/mapa-simple.bmp` |
| L484 | Dos reglas cambian | Aplicada. Un documento autocontenido por guía, y las láminas como excepción a mermaid (C-2, C-3) |
| L485 | La mesa suma especialistas | Aplicada. V-AGT, V-CAI y V-NOV, que no reemplaza a G4 (C-6); expediente nuevo |
| L486 | Falta el destino | Aplicada. El repo de guías con el árbol del Plan; los borradores en `OUTPUTs/Bitacoras-Redaccion/`; público o privado antes de publicar |
| L487 | «No inventar» alcanza a los frameworks | Aplicada, con la regla de la casa del folio 012, punto 3 |
| L488 | Ultracode | No se cambia: pregunta 1 |

## 2. Lo que se conservó literal

- El título, la Invocación y el Overview.
- La línea de Contexto que apunta a la devolución.
- Las solicitudes «Realizar una revisión generalizada…», «Tener en cuenta que en principio…» y la de la mesa de expertos, con su lista de voces.
- La de métodos ágiles, que cambia sólo la ruta del mapa-simple.
- En Reglas: la de documentos jerárquicos, la descomposición conceptual con su ruta a `Bitacoras-Redaccion`, «No inventar información» y «Toda afirmación…».

Se reemplazaron:
- «Crear una guía de temas…», porque el temario ya está hecho (L482);
- «Crear la aplicación demo…», que queda como la integración del ID-1 al ID-3;
- «Los documentos los podes ir organizando…», por la regla de un documento por guía (L484);
- la ruta del Profile [E1: `/IA/IA.Prompts` no existe].

La comparación línea a línea contra 029 da exactamente esas cinco líneas cambiadas [E1].

## 3. Lo que se agregó

- **Objetivos:** las guías, los ejemplos con `Ejemplos.sln`, la integración del ID-1 al ID-3 con ID-2C y las PdC, y las piezas comunes.
- **Folio 012:**
  - un ejemplo compartido tiene un solo id y un solo tema dueño, sin alias (punto 1);
  - un escenario nuevo no entra sin quien pidió, y el piloto responde las preguntas abiertas de `ART` §10.1 (punto 2);
  - se fija la versión de la casa y la vigente entra con una corrida, en todas las guías (punto 3);
  - los ejemplos que están sólo en el remoto se citan con su commit y su marca (punto 4).
- **Reglas nuevas:** datos ILUSTRATIVO (L-2); los existentes se citan, no se copian; marcas PPS, no niveles; turno para el cómputo; nada se publica sin revisión. Una línea aclara que el caso ya está propuesto, para que la mesa no proponga otro.
- **El RuleSet vigente del Profile:** `IA/PROMPTs/…/RuleSets/RuleSet-Study-Guide.md` [E1] (ENM-C C-13.3).

No se copian el árbol ni la estimación: se remite al Plan.

## 4. Preguntas para quien pidió

1. **Invocación (`DEV:L488`).** ¿La construcción se lanza con `ultracode`, como el prompt inicial, o sin él? La línea quedó como la dejó.
2. **Remisión a un Plan no leído.** El prompt remite a `OUTPUTs/Plan-De-Desarrollo.md`, que se escribía en paralelo y no estaba en disco al redactar [E1: `ls OUTPUTs`]. La consistencia (WF4c) verifica que tenga el árbol, la estimación y el momento de la versión preliminar.
3. **`Knowledge-Migraciones-SQL-Versionadas-Esqueletos`.** Quedó en la mesa porque es texto literal de quien pidió. ¿Sigue haciendo falta para la construcción?

Sigue: consistencia (WF4c) · presidencia
