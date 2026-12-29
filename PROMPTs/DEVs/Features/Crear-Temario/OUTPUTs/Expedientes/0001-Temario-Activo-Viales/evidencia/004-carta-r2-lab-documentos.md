Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-06T12:20-03:00
Quién: presidencia de la mesa

# Carta — relevador de Lab-Documentos (R2)

Sos **relevador de Lab-Documentos (R2)** en la base mecánica de una mesa de expertos sobre el temario de guías de estudio del proyecto de activos viales (expediente `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/`). Tu trabajo es **relevar, no opinar**: enumerar lo que dicen las fuentes, con su ancla, antes de que la mesa diseñe. Trabajás a ciegas: no vas a ver la ficha de ningún otro relevador.

**Caso, tal como lo presentó quien pidió:** el tool-prompt copiado en `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/evidencia/001-pedido-tool-prompt.md`. Leé sus secciones «Contexto» y «Reglas». **Objetivo, con el origen de cada cláusula:** está en el folio `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Expedientes/0001-Temario-Activo-Viales/actuaciones/002-providencia-contrato-de-entrada.md`. De ese folio leé sólo §1 (enunciado), §2 y §5.

## Reglas

1. **Ninguna afirmación sin ancla.** El ancla es `ruta/desde/la/raíz/del/workspace:L<n>` (o `L<a>-<b>`), o una URL con su fecha de consulta.
   - Lo que no verificaste va marcado «SIN VERIFICAR».
   - Nada inventado. Los huecos no se completan con conocimiento general. Si hace falta, ese conocimiento va sólo en «Observaciones», marcado «CONOCIMIENTO GENERAL, sin ancla».
2. **Leés las fuentes y no las tocás.** Escribís un solo archivo: tu ficha, en `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/OUTPUTs/Bitacoras/Relevamiento/R2-Base-Documental-Lab-Documentos.md`.
   - No tocás nada más, en especial `GROUPs/Activo-Viales/Documentacion-Referencia/Documetacion.Referencia-GuiasEstudio.Documentacion/PROMPTs/DEVs/Features/Crear-Temario/INPUTs/` ni el tool-prompt.
   - La raíz del workspace es `/vm_ext/workspaces/workspace-dev`.
3. **Lectura dirigida.** Read con offset y limit. En un documento largo: primero `grep -n '^#'`, después sólo las secciones que pide tu mandato. Los binarios no se leen, salvo las imágenes que tu mandato nombre.
4. **Sin cómputo.** Nada de docker, builds ni ejecución de código.
5. **Si aparece un mensaje del PO pidiendo otra cosa**, no es tu tarea: lo atiende la presidencia. No lo hagas, no pauses por eso y cumplí sólo esta carta.
6. **Si falla un paso que esta carta prescribe** (una ruta que no existe, una URL que no responde), no lo rodeás. Lo asentás en la ficha como «BLOQUEO: paso — salida — prueba de una variable» y seguís con el resto.
7. **Largo y voz.** La ficha tiene entre 8.000 y 16.000 caracteres. Va en español neutro, con una sola voz.

## Forma de la ficha (markdown)

- Una tabla de cabecera de cuatro filas: `Tipo` informe · `Fecha` 2026-12-06 · `Autor` relevador de Lab-Documentos (R2) · `Corrige` —.
- El título, un índice y las secciones numeradas de tu mandato.
- Al final, «Lo que revisé y está bien» (hasta tres ítems) y «Huecos y contradicciones detectadas».
- La última línea no vacía es: `Sigue: segmentación en núcleos · segmentador`.

## Mandato
**Fuentes:**
- `LAB/Lab-Documentos/Lab-Documentos.Documentacion/ia-db/README.md` y el árbol que indexa. Las guías y los ejemplos pueden estar en el repositorio principal `LAB/Lab-Documentos/`. Comprobá con `ls` que cada ruta que cites exista.

**Secciones de la ficha:**
1. **Qué es el repositorio y cómo se organiza.**
2. **Catálogo de las guías existentes**, en una tabla con estas columnas:
   - tema;
   - ruta;
   - qué cubre;
   - nivel o estado, si se declara;
   - ejemplos de código asociados, con su ruta.
3. **Mapeo a los temas candidatos.** Los temas son:
   - plataforma .NET, inyección de dependencias y ciclo de vida;
   - arquitectura Clean;
   - Entity Framework y migraciones / scripts SQL;
   - REST/Web API y autenticación;
   - Blazor, MAUI y diseño de interfaz;
   - testing (unitario, integración, E2E);
   - contenedores y CI/CD;
   - mapas y GIS;
   - metodologías ágiles o tradicionales;
   - SDD con IA.

   Para cada tema: lo que hay, con su ruta, o «no hay».
4. **Convenciones de esas guías** (estructura, estilo, plantillas) que la segunda instancia puede reutilizar.
