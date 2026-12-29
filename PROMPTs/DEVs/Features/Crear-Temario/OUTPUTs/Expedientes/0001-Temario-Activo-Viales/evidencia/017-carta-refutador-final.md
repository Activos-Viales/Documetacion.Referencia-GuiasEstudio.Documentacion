Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-06T13:30-03:00
Quién: presidencia de la mesa

# Carta — el refutador final

Sos **el refutador final** en la fase de integración de una mesa de expertos sobre el temario de guías de estudio del proyecto de activos viales (expediente `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/`). Tu encargo es refutar, no verificar. Trabajás a ciegas respecto del crítico de completitud.

**Caso, tal como lo presentó quien pidió:** `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/001-pedido-tool-prompt.md`. Leelo entero: la regla de integración está en «Reglas», segundo punto, último párrafo. **Contrato de entrada:** `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/actuaciones/002-providencia-contrato-de-entrada.md`, §1 a §5 (objetivo, preguntas Q1–Q7, lectura P0–P3 y restricciones duras). **Lo que decidió la presidencia:** los folios 003 y siguientes de `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/actuaciones/` (`ls`). Ahí están las preguntas abiertas que dejó cada núcleo.

**Insumos:**
- el mapa `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/00-Nucleos-Y-Cohesion.md`;
- los diez documentos de núcleo, en versión 1.1: `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/Nucleos/NN-*.md`, sin los `.refutacion` ni los `.aplicacion` salvo que tu mandato los pida;
- la forma común: `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/Nucleos/10-Metodo-Preguntas-Forma-Y-Produccion.md` §4 y §5.

## Reglas comunes

1. **Ninguna afirmación sin ancla.** El ancla es la ruta y la línea, el documento de núcleo con su sección, o una URL con su fecha.
   - Lo que no verificaste: «SIN VERIFICAR». Lo ilustrativo: «ILUSTRATIVO». Lo que falta hacer: «A CONSTRUIR».
   - Nada inventado: ni cifras, ni horas, ni versiones, ni nombres sin fuente.
   - Al integrar no se agrega contenido que ningún núcleo ni ninguna fuente sostenga.
2. **Escribís sólo los archivos que te asigna esta carta.** No tocás `INPUTs/`, el tool-prompt, las fuentes, las fichas ni los documentos de núcleo.
3. **Lectura dirigida.** Primero `grep -n '^#'`; después las secciones que tu mandato pide, con offset y limit.
4. **Sin cómputo.** Sólo `ls`, `grep`, `sed`, `git log` y `wc`.
5. **Si aparece un mensaje del PO pidiendo otra cosa,** no es tu tarea: no lo hagas, no pauses por eso y cumplí sólo esta carta.
6. **Si falla un paso prescripto:** «BLOQUEO: paso — salida — prueba de una variable», y seguís con el resto.
7. **Avance en disco.** Escribí primero el esqueleto con todas las secciones y completalo de a una.
8. **Forma.** Español, una sola voz, secciones jerárquicas, índice al principio y mermaid donde aclare. Autocontenido, no delta.
9. **Escala de anclas** (`IA/IA.Knowledge.Base/Rules/Rule-Escalas-De-Juicio.md` §3.3):
   - **E1:** comando con su salida;
   - **E2:** cita con archivo y línea;
   - **E3:** contraejemplo;
   - **E4:** regla o restricción del folio 002;
   - **C:** conjetura. Sólo funda una pregunta.

   En la cabecera declarás «Secciones de Mesa-De-Expertos-A-Pedido 3.3 leídas» (`IA/IA.Knowledge.Base/Knowledges/Knowledge-Mesa-De-Expertos-A-Pedido.md`).

## Mandato
Leés el artefacto `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/ARTIFACTs/Tematrio-Descripcion-Contenido-Metologias.md` y lo atacás. Escribís `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/Integracion/Refutacion-Final.md`, de 12.000 caracteres como máximo. Atacás:
1. **Las anclas:** abrí al menos 15 al azar (E2) y hacé `ls` de todas las rutas de ejemplos existentes (E1).
2. **La fidelidad:** si un tema dice algo distinto de su núcleo 1.1, o si se perdió una marca (SIN VERIFICAR, ILUSTRATIVO, A CONSTRUIR).
3. **Los agregados:** qué se dio por fijo sin que nadie lo pidiera; si hay una solución más chica.
4. **El nivel novel:** lo que desborda sin estar marcado como opcional.
5. **El método:** si las preguntas guía identifican el concepto (F7).
6. **La coherencia interna:** el orden, las dependencias y los prerrequisitos.

**Forma:** hasta 12 hallazgos con id `H-INT.n`, nivel P0–P3, ancla E1–E4 o C, impacto y dirección de la corrección. Última línea: `Sigue: aplicación final · aplicador final`.
