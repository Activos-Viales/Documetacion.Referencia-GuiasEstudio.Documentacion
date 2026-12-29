Método: carta de despacho (Expediente §3.7), asentada antes de despachar
Fecha-hora: 2026-12-09T01:55-03:00
Quién: presidencia de la mesa

# Carta — la plantilla 0.4 y el marco 0.3 (antes de la guía 1)

**Qué es.** El barrido de prerrequisitos (`CT/OUTPUTs/Bitacoras/Integracion-2/Prerrequisitos-Escritura.md`, fila 4) encontró que la plantilla (`PL` 0.3) no tiene las formas que piden las §10 de los nueve trazados, y que al marco (`MR` 0.2) le faltan piezas. Las mesas de escritura las necesitan desde la 1144. Esta fase las suma. **Corrige y asienta, no rediseña:** el molde del piloto (M1 a M14) no se toca.

Las rutas son las de la carta 019. `MR` = `BR/01-Marco-De-Referencia/Marco-De-Referencia.md`.

## 1. Lo que se aplica

1. **En `PL`,** las formas que piden las §10 de los trazados (`BR/Guias/*/Trazado.md` §10, «Ajustes al marco y a la plantilla»), entre otras:
   - el capítulo partido en dos lugares del índice (apertura y cierre, núcleo y cierre, continuación), y cómo se escribe en un solo archivo;
   - la ficha de hueco;
   - `guia: complemento-*` en el frontmatter;
   - la sección sin pregunta propia;
   - `sdk_validado` ampliado.

   Cada forma lleva su ancla al trazado que la pide. Si dos trazados piden cosas distintas, se elige una y se dice por qué. Se suman también las reglas de la carta 019 §5: el Plan de Trabajo de la PPS sin anclas ni rutas, las fuentes en la parte 7 y los enlaces a otra guía por id. La versión pasa a 0.4, con su fila en el control de cambios.
2. **En `MR`:**
   - el `doc_id` del marco;
   - el glosario del caso, completo con los términos que usan los trazados, o la remisión a donde vive;
   - RL-6, que deja de figurar como «propuesta», porque la 2.1.1 la fijó;
   - la redacción de las erratas E1 y E2, que su §8 deja para la próxima versión;
   - una línea que remita a `Caso-De-Estudio.md` (fase 1212);
   - la contradicción de L224 con `ART` 2.1.1 (hallazgo 11 de `Notas/Caso.refutacion.md`): el diccionario y la matriz los enseña la guía 1, no la 3;
   - el nombre propio del sistema de referencia: donde `MR` lo nombra, pasa a «el sistema de referencia». Su relevamiento está en un repo que `VIS` no lista, y antes de publicar decide quien pidió.

   La versión pasa a 0.3.
3. **La ruta de `Glosario.md`:** `PL` y `PLAN` se contradicen. Rige `PLAN`, aprobado por quien pidió, y `PL` se alinea.

No se toca: `ART`, los trazados, el molde del piloto, las láminas, ni lo que está escribiendo la 1212 (`Caso-De-Estudio.md`).

## 2. Los roles

- **Aplicador (un agente).** Lee las §10 de los nueve trazados, `PL`, `MR`, `PLAN` §5.1 y §5.4 y la carta 019. Aplica con Edit y escribe `BR/00-Forma/Aplicacion-PL-0.4-MR-0.3.md`, de 4.000 caracteres como máximo, con cada cambio, su ancla y lo que se eligió cuando había dos pedidos. Su texto final tiene 3 líneas como máximo.
- **Verificador (un agente).** Comprueba cada pedido de las §10 contra `PL` 0.4 y `MR` 0.3, y que el molde no haya cambiado. Corrige lo que sea de forma, y escribe `BR/00-Forma/Verificacion-PL-0.4-MR-0.3.md`, de 2.500 caracteres como máximo, con el veredicto CONFORME u OBSERVADA. Su texto final tiene 3 líneas como máximo.
