# 03-Metodos-Y-Marcos/README.md · aplicación (fase 1160, unidad 3)

Fecha: 2026-12-09, 20:58. Sin cómputo. Con Edit sobre `BR/Piezas/03-Metodos-Y-Marcos/README.md`.

**Hallazgos.**
1. **P2, «CON-2 empieza aquí»: aplicado.** Comprobado contra `ART` L1546 (CON-2 abre en U-N7.4, guía 3) y L1557 (CON-8 por U-N1.9). Ahora: «CON-2 pasa por aquí»: llega desde [U-N7.4], pasa por el cierre del capítulo y sigue en [U-N1.5]; la paráfrasis CON-8 entra por la apertura. Los dos ids pasan el `grep`.
2. **P3, la cadena de Spec Kit: aplicado.** Se agregó «No todos son obligatorios: clarify, checklist y analyze son revisiones optativas ([T-N8.1.3])». Comprobado contra la respuesta de T-N8.1.3 (U-N8.1 L242).
3. **P3, el criterio de elección: aplicado.** En §3: «El criterio lo da [T-N8.0.3]: depende del tamaño del cambio; el trabajo de construcción grande se especifica, y el cambio chico puede quedarse en un issue y un PR». Es la respuesta de T-N8.0.3 (U-N8.0, línea 19 del tema), sin un criterio nuevo. Por eso «issue» y «PR» se sumaron a la lista de términos del final; los dos tienen entrada en el glosario.
4. **P3, la guía de SDD en equipo: aplicado** como comentario: `<!-- etapa 6: la guía de SDD en equipo entra en la cohesión; remitir aquí -->`. Sin número de fase, porque el archivo va a `RG/`. El texto visible no la nombra (despacho: no entra en esta fase).
5. **P3, `ej-n8-12.sh`: pendiente de la presidencia; no se tocó la tabla.** Estado medido a las 20:58 en `RG/` (rama `construccion/escritura`): `?? 03-Metodos-Y-Marcos/ej-n8-12.sh` y `M Tradicional-Frente-A-SDD.SALIDA.md`. Si el guion entra con el commit de la 1153, §4 suma la fila «`ej-n8-12.sh` · el guion que comprueba las anclas de EJ-N8.12 · T-N8.1.1». No se agrega antes porque nombraría un archivo que hoy no está en el repositorio.

**Comprobaciones.** Los 17 ids del archivo pasan `grep '^#\{2,3\} <id>' BR/Guias/*/U-*.md`. Barrido sin comentarios: no hay K-, P-, AJ-, fases, turnos, hosts ni `ART` L…. La marca «guía 5 sin aprobar» sigue (no consta el cierre de la 1240).

**Caracteres finales** (`wc -m`): 8.173 en total (antes, 7.637). Cabecera 563; índice 269; §1 las tres líneas 3.263; §2 Clean frente al esquema clásico 1.873; §3 tradicional frente a SDD 1.561; §4 qué hay en la carpeta 644.
