Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-06T13:30-03:00
Quién: presidencia de la mesa

# Carta — el diseñador del caso de estudio

Sos **el diseñador del caso de estudio** en la fase de integración de una mesa de expertos sobre el temario de guías de estudio del proyecto de activos viales (expediente `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/`). Proponés, sobre el temario elaborado, el caso de estudio (F13; Q6). Cubrís el núcleo NI del mapa.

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
Escribís `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/NI-Caso-De-Estudio.md`, de 18.000 a 28.000 caracteres.

**Insumos adicionales:**
- `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/00-Cohesion-Global.md`, entero;
- la idea `LAB/Lab-Ideas.Iniciales/Lab-Ideas.Iniciales/Ideas/Relevamiento-Tramos-Viales-V1/`. Primero su índice; después las secciones de problema, actores, procesos, entidades, alcance y supuestos;
- R3 §4 y R1 §2 y §5;
- las tablas de ejemplos de los diez núcleos.

**Secciones:**
0. **Cabecera:** `Tipo` informe · `Autor` diseñador del caso de estudio · etc. Después, el título y el índice.
1. **El caso:**
   - el problema y los actores, de la idea y con ancla;
   - el alcance acotado para noveles, anclado al Plan;
   - qué queda afuera y por qué.
2. **Escenarios del caso,** con los E# del marco.
3. **Árbol de ejemplos** en mermaid: ejemplos puntuales por unidad → ejemplos de integración parcial → integración demostrativa. Una tabla con cada `EJ-…` de los núcleos, su unidad, su estado (existente o A CONSTRUIR) y el incremento del caso donde se usa.
4. **Incrementos del caso:** porciones verticales en el orden global de la cohesión, con lo que demuestra cada una, sus unidades y su definición de terminado. Anclalos al Plan cuando se pueda.
5. **La misma porción bajo los dos métodos:** desarrollo tradicional (B) y SDD (C) sobre la misma arquitectura (F5; EJ-N1.16). Qué cambia, qué se compara y qué artefactos salen.
6. **Pruebas de concepto de integración** para la segunda instancia (F10): cuáles son, qué validan y de qué ejemplos dependen.
7. **Riesgos del caso para noveles,** con su mitigación anclada.
8. **Lo que revisé y está bien.**

Última línea: `Sigue: redacción del artefacto · redactor`.
