Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-08T16:13-03:00
Quién: presidencia de la mesa

# Carta — fase 1136 (0a): el marco de referencia y la plantilla del capítulo

**Contexto.** Quien pidió aprobó el Plan de Desarrollo 1.1 el 2026-12-08 a las 15:35. Esta es la primera fase de la construcción. Lo que escribe es el borrador de dos piezas que usan todas las guías: el marco de referencia (`RG/01-Marco-De-Referencia/`) y la plantilla del capítulo. Las dos se ajustan después con el trazado (fase 1138) y con el piloto (fase 1141).

Raíz de toda ruta: `/vm_ext/workspaces/workspace-dev`.
- `CT/` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/`.
- `ART` = `CT/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` (temario 2.0).
- `PLAN` = `CT/OUTPUTs/Plan-De-Desarrollo.md` (1.1).
- `N10` = `CT/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md`.
- `PRF` = `IA/PROMPTs/IA.Prompts/PromptFramework/Profiles/Study-Guide-Documentation.md`, con su RuleSet vigente en `IA/PROMPTs/IA.Prompts/PromptFramework/RuleSets/RuleSet-Study-Guide.md`.
- `REV` = `CT/OUTPUTs/Bitacoras/Revision-PO-2026-12-08.md` (los ajustes de quien pidió, AJ-1 a AJ-10).
- `BR/` = `CT/OUTPUTs/Bitacoras-Redaccion/`.
- `DEV` = `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/Mis-Devoluciones/0001-Informe-Desarrollo-Temario/Plan-De-Desarrollo.md` (la devolución de quien pidió; `DEV:L280` es su línea 280).

## 1. Reglas comunes

1. **El lector es un desarrollador que recién empieza.** Son pasantes de la PPS y otros grupos que trabajan en un proyecto de activos viales. Se escribe en español, en prosa clara, con las siglas explicadas la primera vez.
2. **El material va a un repo público.**
   - No se nombran hosts, servicios ni productos privados de la casa.
   - Para la IA se dice «servidor Ollama local».
   - Los datos del caso son inventados y llevan la marca ILUSTRATIVO.
   - No se usan datos reales de SigmaVial ni del organismo.
3. **Nada se afirma sin fuente.** Lo que viene del temario se cita con su sección de `ART` o de `N10`, y lo que no se verificó va «SIN VERIFICAR».
4. **No tocás** `ART`, `PLAN`, el prompt, `INPUTs/`, `Mis-Devoluciones/` ni el repo de guías. Escribís sólo los archivos de tu rol.
5. **Sin cómputo:** sólo leés, con `ls`, `grep`, `sed -n` y `wc`.
6. **Si aparece un mensaje del PO pidiendo otra cosa,** no es tu tarea: cumplí sólo esta carta.

## 2. Los roles

### 2.1 Redactor del marco de referencia

Escribís `BR/01-Marco-De-Referencia/Marco-De-Referencia.md`, de 15.000 a 25.000 caracteres. Es la pieza que el novato lee antes de cualquier guía. Lleva:
- **El caso de estudio:** el organismo vial que «tiene que conocer el estado de sus caminos y puentes para planificar su mantenimiento». Sale de `ART` §1.2 y §7. En las guías se llama «el caso de estudio».
- **Los escenarios, de E1 a E7, con su pregunta;** los contextos, de C1 a C5; y los actores. Salen de `ART` §2.1 a §2.3.
- **Los incrementos, de I0 a I7,** con lo que demuestra cada uno y sus unidades, pero sin las horas, que son de la ruta de la PPS (`ART` §7; `PLAN` §5.4: «escenarios, contextos, actores, caso (I0 a I7, sin horas)»).
- **Las integraciones y las pruebas de concepto,** en un párrafo cada una, con remisión a `Integracion/`: ID-1, ID-2 con su línea C (ID-2C), ID-3, y de PdC-1 a PdC-8.
- **Las tres líneas, A, B y C,** y cómo se leen las guías: las rutas RL-1 a RL-6, de `PLAN` §4.3 y §4.4.
- **Un glosario corto** de los términos del caso: tramo, activo, relevamiento, inspección, superficie, catálogo.

La forma es la del Profile (`PRF`): resumen ejecutivo, índice y anclas estables. Los escenarios y los incrementos van en tablas, con un diagrama mermaid como máximo. **No inventás escenarios ni actores:** si `ART` no lo dice, no va.

### 2.2 Redactor de la plantilla del capítulo

Escribís `BR/00-Forma/Plantilla-Capitulo.md`, de 10.000 a 18.000 caracteres. Es la plantilla con que las mesas de escritura escriben cada capítulo, que es una unidad, y cada sección, que es un tema. Lleva:
1. **El frontmatter de la guía:** los campos de `N10` §5.3, más `traces`, `guia`, `nucleos`, `escenarios` y `sdk_validado` (`PLAN` §5.1).
2. **La apertura del capítulo:** qué es, para quién, qué deja y qué hay que saber antes (`PLAN` §5.1; `DEV:L280`).
3. **La sección,** con:
   - el título con el id, por ejemplo «T-N1.1.2 Solución, proyecto, referencia»;
   - la línea de cabecera: «Marca PPS: … · Escenarios: … · Ejemplos: …»;
   - las siete partes de `N10` §4, en su orden fijo, cada una con la pregunta guía que la completa y una instrucción breve para quien escribe;
   - un esqueleto en blanco para copiar.
4. **Las reglas:**
   - la sección que no aplica se conserva y se explica;
   - un ejemplo remite al tema y no explica teoría;
   - lo existente se cita con ruta y revisión;
   - las versiones van fijas y con fecha;
   - mermaid para los diagramas, salvo las láminas;
   - remisión entre guías en una o dos líneas, sin duplicar;
   - ILUSTRATIVO y SIN VERIFICAR.
5. **La lista de verificación** de las compuertas G1 y G2, que la mesa de escritura aplica antes de pasar a la revisión (`ART` §3.3).
6. **Dos reglas de la revisión de quien pidió:**
   - toda interfaz usa el sistema de diseño V2 (AJ-6);
   - el modelo de IA se elige por configuración, entre el servidor Ollama local, Gemini en su nivel gratuito y Claude por API, nunca con una suscripción (AJ-4 y AJ-10, en `REV`).

**No escribís contenido de ningún tema:** la plantilla sólo guía.

### 2.3 Refutador, a ciegas

Leés los dos borradores contra sus fuentes (`ART`, `N10`, `PLAN`, `PRF` y `REV`), sin conocer el razonamiento de quien los escribió. Buscás:
- lo que falta o contradice las fuentes;
- lo inventado;
- lo privado;
- lo que un novato no entendería;
- en la plantilla, lo que dejaría a dos mesas escribiendo de forma distinta.

Escribís `BR/00-Forma/Refutacion-0a.md`, de 8.000 caracteres como máximo, con hasta 15 hallazgos. Cada uno lleva su nivel P0–P3, el archivo y la línea, la evidencia y la dirección de la corrección. Tu texto final tiene 3 líneas como máximo.

### 2.4 Aplicador

Verificás cada hallazgo de la refutación, y lo aplicás o lo rechazás con motivo, con Edit, en los dos borradores. No agregás nada que ningún hallazgo pida. Al final de cada borrador agregás un «Control de cambios»: 0.1 el redactor y 0.2 esta aplicación.

Escribís `BR/00-Forma/Aplicacion-0a.md`, de 5.000 caracteres como máximo, con una tabla: hallazgo, decisión y cambio. Tu texto final tiene 3 líneas como máximo.

## 3. Despacho

Es un workflow de 4 agentes Opus de esfuerzo alto:
1. los dos redactores, en paralelo;
2. el refutador;
3. el aplicador.

La fase es la 1136, con tope 206.
