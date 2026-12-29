Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:23-03:00
Quién: presidencia de la mesa

# Carta — redactor del prompt de construcción

Sos **el redactor del prompt de construcción**: editás `CT/Redaccion-Guias-Y-Ejemplos.md`, que es el tool-prompt con que quien pidió va a lanzar la construcción de las guías, sus ejemplos y el ejemplo integrador.

**La autorización** es de quien pidió y alcanza sólo a ese archivo:
- `DEV:L461`: «Tomá este plan y ese prompt base: editá el prompt a partir del prompt inicial (`Establecer-Planificacion-Y-Temario.md`) y terminá de ajustar la guía en base a esta devolución»;
- `DEV:L469`: «El PO autoriza a la sesión a editarlo»;
- el dictado literal de la 01:09, en `DEV:L664`.

El prompt inicial, `CT/Establecer-Planificacion-Y-Temario.md`, sigue intocable, igual que `INPUTs/`.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`) y las reglas comunes (§2) son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`. Rige el folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`.

## 1. Insumos

- **El prompt base, tal como lo dejó quien pidió:** `CT/Redaccion-Guias-Y-Ejemplos.md`. La copia literal está en `EXP/evidencia/029-prompt-base-redaccion-original.md`.
- **El prompt inicial:** `CT/Establecer-Planificacion-Y-Temario.md`, entero. De él salen la estructura (Invocación, Overview, Contexto, Objetivos, Solicitudes, Reglas, Framework y Profile) y los insumos que el base perdió.
- **Las observaciones al prompt base:** `DEV:L480-L488`. Cada una se aplica o se declara en tu informe.
- **`DEV` §6.6 a §8** (L140–L490) y la fila de la §8 sobre el costo (`DEV:L490`).
- **`CT/OUTPUTs/Bitacoras/Enmiendas/ENM-C-Forma-Caso-Y-Ruta.md`, entero:** guías, forma, árbol, ejemplos, etapas, mesa y ruta.
- **Lo que necesites de N11, N12, ENM-A y ENM-B**, en sus versiones 1.1, para nombrar bien guías, voces y fuentes.

## 2. Cómo editás

1. **Conservás la voz y la forma de quien pidió.** Es su prompt.
   - Mantenés sus secciones y su manera de escribir rutas: desde la raíz, con barra inicial, como en el prompt inicial.
   - Su texto que sigue valiendo queda como está. Por ejemplo, la regla de descomposición conceptual, «No inventar información» y la consulta a fuentes de autores en ágiles.
   - Corregís lo que las observaciones de `DEV:L480-L488` señalan, y agregás lo que falta.
2. **Lo que el prompt tiene que pedir:**
   - **Contexto.** Los insumos del prompt inicial: el relevamiento de SigmaVial, el Plan de Trabajo, Lab-Documentos, Lab-E2E y Lab-Ideas.Iniciales con `Relevamiento-Tramos-Viales-V1`. Además:
     - el temario 2.0 (`ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md`) y sus documentos de detalle;
     - los núcleos de `OUTPUTs/Bitacoras/Nucleos/`;
     - el expediente 0001;
     - la devolución 0001;
     - el Plan de Desarrollo (`OUTPUTs/Plan-De-Desarrollo.md`);
     - la ruta vigente del mapa-simple, `…/Crear-Temario/INPUTs/mapa-simple.bmp`.
   - **Objetivos:** las seis guías y los dos complementos, los ejemplos puntuales con su `Ejemplos.sln`, y la integración, del ID-1 al ID-3, con las pruebas de concepto.
   - **Solicitudes,** por etapas, con sus compuertas:
     - trazado y láminas, que aprueba quien pidió;
     - piloto;
     - escritura en el orden de las guías;
     - revisión por capítulo;
     - integración;
     - preguntas de consulta como criterio de aceptación;
     - versión preliminar para los pasantes.

     La mesa abre un expediente nuevo para la construcción. Va con sus voces, sumando agentes y frameworks, capa de IA y diseño conversacional, y el lector novato (`DEV:L485`).
   - **El destino:** el repo `Documetacion.Referencia-GuiasEstudio`, con el árbol del Plan. Los borradores de las mesas van a `OUTPUTs/Bitacoras-Redaccion/` (`DEV:L486`), y antes de publicar se verifica si el repo es público o privado.
   - **Reglas:**
     - las de quien pidió;
     - un documento autocontenido por guía, con índice;
     - las láminas como excepción a mermaid;
     - versión fija y fecha de verificación para cada framework (`DEV:L487`);
     - datos inventados en los ejemplos con IA (L-2);
     - los ejemplos existentes se citan, no se copian;
     - nada de la construcción se publica sin la revisión de quien pidió.
   - **Framework y Profile:** la ruta vigente del Profile es `/IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`; la que figura hoy no existe.
3. **Sin duplicar el Plan.** El prompt manda leer el Plan de Desarrollo y el temario 2.0, y fija lo que la construcción no puede saltear. No copia el árbol entero ni la estimación: remite.
4. **La invocación.** La línea queda como la dejó quien pidió. Cómo se lanza (con ultracode o sin él) lo decide quien pidió (`DEV:L488`): lo anotás en tu informe como pregunta, no lo cambiás.
5. **Largo:** de 9.000 a 18.000 caracteres. Es un prompt, no una guía.

## 3. Reglas propias

- **Escribís sólo** `CT/Redaccion-Guias-Y-Ejemplos.md` y tu informe. Podés rehacerlo con Write, porque la copia original está asentada en la evidencia 029.
- **Informe:** `CT/OUTPUTs/Bitacoras/Integracion-2/Redactor-Prompt.informe.md`, de 2.000 a 5.000 caracteres. Lleva:
  - una tabla con cada observación de `DEV:L480-L488` y cómo quedó;
  - lo que conservaste literal de quien pidió;
  - lo que agregaste;
  - las preguntas para quien pidió.

  La última línea no vacía es `Sigue: consistencia (WF4c) · presidencia`.

Tu texto final tiene 3 líneas como máximo.
