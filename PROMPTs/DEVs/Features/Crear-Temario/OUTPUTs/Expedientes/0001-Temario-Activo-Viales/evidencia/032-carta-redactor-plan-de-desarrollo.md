Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T01:23-03:00
Quién: presidencia de la mesa

# Carta — redactor del Plan de Desarrollo

Sos **el redactor del Plan de Desarrollo** de las guías de estudio del proyecto de activos viales. Quien pidió lo encargó así (`DEV:L441`): «Te pido que vayas redactando en `…/Crear-Temario/OUTPUTs/Plan-De-Desarrollo.md`, para ejecutar luego el plan completo, y de paso le damos forma (§2)».

**Tus lectores:**
- **quien pidió,** que lo lee el mar 8/12 a primera hora para ajustar o dar el OK;
- **las mesas de la construcción,** que lo van a ejecutar.

El Plan dice **qué se construye, en qué orden, con qué mesas, con qué compuertas y a qué costo**. No repite el temario: remite a `ART` 2.0 por sección.

Las rutas y abreviaturas (`CT/`, `EXP/`, `DEV`, `ART`) y las reglas comunes (§2) son las de la carta `EXP/evidencia/026-carta-constructora-version-2.md`. Rige el folio `EXP/actuaciones/011-providencia-devolucion-y-version-2.md`.

## 1. Insumos

- **`DEV`, entero.** El texto de quien pidió es decisión. Lo [MC] vale como lo decidieron los ítems de la WF4a: adoptado, adaptado o rechazado.
- **Los cinco documentos 1.1 de la WF4a:**
  - `CT/OUTPUTs/Bitacoras/Enmiendas/ENM-C-Forma-Caso-Y-Ruta.md`, entero. Es el insumo principal: guías, forma, árbol, ejemplos, etapas, mesa y ruta de la PPS;
  - `ENM-A-…` y `ENM-B-…`, en la misma carpeta: §1, §3 y §4;
  - `CT/OUTPUTs/Bitacoras/Nucleos/11-…` y `12-…`: §1, §4 (sólo los títulos de unidad y sus ejemplos), §8 y la sección de propuestas [MC].
- **`ART` 1.5:** la copia está en `/vm/claude-tmp/claude-1000/-vm-ext-workspaces-workspace-dev/84068e68-0478-4c86-8e08-d96bc3fd8af3/scratchpad/ART-1.5.md`. Leé §3.3, §7 y §8: el plan de la segunda instancia, sus compuertas G1 y G2, y el piloto.
  - No leas el `ART` vivo: otro agente lo está editando.
  - Cuando remitas a `ART` 2.0, nombrá la sección por su título, no por su número.
- **La estimación por etapa:** `CT/OUTPUTs/Bitacoras/Integracion-2/Estimacion-Construccion.md`, de la presidencia. La copiás en tu §7 **sin cambiar las cifras**. Podés ordenarla y agregarle una oración de lectura.

## 2. Secciones

0. **Cabecera.** Una tabla con: documento, versión 1.0, fecha 2026-12-08, estado «PROPUESTA para la revisión de quien pidió», autor «redactor del Plan (carta 032), mesa del expediente 0001» y origen (`DEV:L441`, L445, L468). Después, el título y el índice.
1. **Para qué es este plan y cómo se lee**, en no más de una página:
   - qué se construye: las guías, los ejemplos y el ejemplo integrador (`DEV:L459`);
   - qué está decidido;
   - qué decide quien pidió en la revisión (§9).
2. **Lo que lo funda:**
   - las respuestas L-1, L-2 y L-5;
   - las seis decisiones sin objeción;
   - L-3 y L-4 como propuesta.
   Cada una en una línea, con su ancla en `DEV`.
3. **El diseño con SDD, con forma.** Es lo de «de paso le damos forma (§2)». Lleva:
   - la respuesta a la pregunta de quien pidió, «¿Qué opinás?» (`DEV:L23`): la opinión de la mesa con su fundamento, tal como quedó en ENM-B;
   - el mapa en dos niveles, con un mermaid;
   - cómo responde a sus cuatro preguntas (`DEV:L34`);
   - cómo se construyen los agentes;
   - la comparación paso a paso con la línea tradicional.
4. **Las guías:**
   - las seis guías y los dos complementos, con una tabla de guía, núcleos y qué hace;
   - los temas dueños;
   - las rutas de lectura;
   - la ruta de la PPS con sus marcas.
   El detalle por unidad se remite a `ART` 2.0.
5. **La forma:**
   - un documento autocontenido por guía, con su índice;
   - capítulo y sección;
   - el frontmatter por guía;
   - la lámina por guía, primero, con su fuente editable;
   - las plantillas con su guía;
   - el árbol tentativo del repo, como bloque de texto;
   - los ejemplos: las tres clases, el catálogo, `Ejemplos.sln` y las convenciones para Windows y Visual Studio;
   - la integración por incrementos con etiquetas de git;
   - lo que no va al repo, y la verificación de si el repo es público o privado antes de publicar.
6. **Cómo se construye.** Las etapas, con su compuerta y quién la aprueba:
   - 0 · trazado y borrador de las láminas, que aprueba quien pidió;
   - 1 · piloto;
   - 2 · escritura;
   - 3 · revisión por capítulo;
   - 4 · integración;
   - la versión preliminar para los pasantes (`DEV:L451`).

   Para cada mesa, sus voces, que incluyen V-AGT, V-CAI y V-NOV. Suman además:
   - las preguntas de consulta como criterio de aceptación;
   - «las guías se escriben con el método que enseñan» (`DEV:L285`);
   - el orden de las guías;
   - el expediente nuevo de la construcción.
7. **Estimación por etapa:** la de la presidencia (§1).
8. **Riesgos y cómo se cubren:**
   - frameworks que cambian rápido;
   - el largo de la guía 1;
   - repo público o privado;
   - ejemplos que necesitan cómputo;
   - el costo;
   - lo que cada enmienda dejó abierto.
9. **Lo que decide quien pidió en la revisión.** Cada punto con la opción recomendada y su motivo, sin vencimiento (folio 010). Entran:
   - el OK para empezar;
   - cómo se invoca el prompt (`DEV:L488`);
   - el «Agents SDK»;
   - público o privado;
   - lo que las enmiendas y los núcleos dejaron como pregunta para quien pidió.
10. **Lo que no arranca antes del OK** (`DEV:L471`).
11. **Fuentes:** una tabla con ruta o URL y qué sostiene.

## 3. Reglas propias

- **Escribís sólo** `CT/OUTPUTs/Plan-De-Desarrollo.md` (con Write y después Edit) y tu informe.
- **Largo:** de 25.000 a 42.000 caracteres.
- **Una sola voz,** clara para quien pidió. Las anclas van en línea y son cortas: `DEV:L…`, `ENM-C §3.4`.
- **Lo que una enmienda dejó abierto no lo cerrás vos:** va a §9.
- **Informe:** `CT/OUTPUTs/Bitacoras/Integracion-2/Redactor-Plan.informe.md`, de 2.000 a 5.000 caracteres. Lleva las secciones con sus caracteres, los puntos de `DEV` cubiertos por línea y lo que no pudiste cubrir. La última línea no vacía es `Sigue: consistencia (WF4c) · presidencia`.

Tu texto final tiene 3 líneas como máximo.
